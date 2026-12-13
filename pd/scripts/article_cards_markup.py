#!/usr/bin/env python3
"""記事を束ねるガイドページの、カードの一覧を組む（「AI 協働のやり方」・2026-12-13）。

正本は二つに分ける。手で二重に書かない。
- どの記事を並べるかと、カテゴリ：pd/knowledge/research/reader-shelves/ai-collab-articles.json
- 記事の題・説明・日付・絵：記事の HTML そのもの（h1・meta description・article:published_time・
  article:modified_time・og:image）。記事を作り直せば、ガイドページを作り直したときにカードも揃う。

- expand(html, out_name)：build-reader-lp.py が本文に差し込む。印は二つ。
  <!--ARTICLE-CARDS-->：絞り込み・並べ替え・語の検索の操作（JS で出す）と、カードの一覧（静的なリンク。JS なしでも読める）。
  <!--ARTICLE-CATEGORIES-->：カテゴリの一覧。各行は、そのカテゴリで絞った状態の URL（?cat=…）へのリンク。
- python3 -I pd/scripts/article_cards_markup.py --check：公開の HTML のカードが、今の記事の HTML と正本 JSON から
  組んだものと同じかを見る。記事を直してガイドページを作り直し忘れたら 1 で終わる（check.sh が呼ぶ）。

操作の状態（カテゴリ・並べ替え・語）は URL のクエリ（cat・sort・q）に載せる。読むのは pd/src/article-cards.js。
"""
from __future__ import annotations

import html
import json
import re
import sys
from pathlib import Path

PD = Path(__file__).resolve().parents[1]
READER = PD / "reader"
DATA = PD / "knowledge/research/reader-shelves/ai-collab-articles.json"
SITE = "https://uminomae.github.io/project-design-theory/"

# ガイドページ → 言語
SHELVES = {
    "shelf-ai-collab.html": "ja",
    "shelf-ai-collab-en.html": "en",
}

START = "<!--ac-shelf:start-->"
END = "<!--ac-shelf:end-->"

LABELS = {
    "ja": {
        "controls": "記事を絞る・並べ替える",
        "search": "語で探す",
        "search_ph": "題と説明から探す",
        "cats": "カテゴリ",
        "all": "すべて",
        "sort": "並べ替え",
        "sort_new": "新しい順",
        "sort_old": "古い順",
        "sort_updated": "更新の新しい順",
        "sort_title": "題の順",
        "count": "{n} 本",
        "reset": "条件を消す",
        "copy": "この状態のリンクをコピー",
        "empty": "条件に合う記事はありません。",
        "published": "公開",
        "modified": "更新",
        "list": "記事の一覧",
        "count_cat": "（{n} 本）",
    },
    "en": {
        "controls": "Filter and sort the articles",
        "search": "Search",
        "search_ph": "Search titles and descriptions",
        "cats": "Category",
        "all": "All",
        "sort": "Sort",
        "sort_new": "Newest first",
        "sort_old": "Oldest first",
        "sort_updated": "Recently updated",
        "sort_title": "By title",
        "count": "Articles: {n}",
        "reset": "Clear",
        "copy": "Copy a link to this view",
        "empty": "No article matches.",
        "published": "Published",
        "modified": "Updated",
        "list": "Articles",
        "count_cat": " ({n})",
    },
}

H1 = re.compile(r'<header class="reader-hero">\s*<h1[^>]*>(.*?)</h1>', re.S)
DESC = re.compile(r'<meta name="description" content="([^"]*)"')
PUB = re.compile(r'<meta property="article:published_time" content="([^"]*)"')
MOD = re.compile(r'<meta property="article:modified_time" content="([^"]*)"')
OG = re.compile(r'<meta property="og:image" content="([^"]+)"')
OG_ALT = re.compile(r'<meta property="og:image:alt" content="([^"]*)"')


def load() -> dict:
    data = json.loads(DATA.read_text(encoding="utf-8"))
    ids = [c["id"] for c in data["categories"]]
    if len(ids) != len(set(ids)):
        sys.exit(f"ERROR: カテゴリの id が重なっている（{DATA.name}）")
    for a in data["articles"]:
        for c in a["categories"]:
            if c not in ids:
                sys.exit(f"ERROR: 記事 {a['ja']} のカテゴリ {c} が categories に無い（{DATA.name}）")
    return data


def article(name: str) -> dict:
    path = READER / name
    if not path.exists():
        sys.exit(f"ERROR: カードの記事 {name} が無い（{DATA.name}）。記事を先に作る")
    text = path.read_text(encoding="utf-8")

    def need(rx, what):
        m = rx.search(text)
        if not m or not m.group(1).strip():
            sys.exit(f"ERROR: カードの記事 {name} に {what} が無い")
        return m.group(1)

    title = need(H1, "題（reader-hero の h1）")
    title = re.sub(r'\s*<span class="reader-version".*?</span>', "", title, flags=re.S)
    title = html.unescape(re.sub(r"<[^>]+>", "", title)).strip()
    pub = need(PUB, "article:published_time")
    mod = MOD.search(text)
    mod = mod.group(1) if mod and re.fullmatch(r"\d{4}-\d{2}-\d{2}", mod.group(1)) else pub
    img = OG.search(text)
    alt = OG_ALT.search(text)
    return {
        "href": name,
        "title": title,
        "desc": html.unescape(need(DESC, "meta description")),
        "published": pub,
        "modified": mod,
        "image": img.group(1)[len(SITE):] if img and img.group(1).startswith(SITE) else None,
        "alt": html.unescape(alt.group(1)) if alt else title,
    }


def items(lang: str, data: dict) -> list[dict]:
    out = []
    for a in data["articles"]:
        it = article(a[lang])
        it["cats"] = a["categories"]
        out.append(it)
    # 静的な並びは「新しい順」（JS の既定と同じ）。同じ日なら題の順
    out.sort(key=lambda it: it["title"])
    out.sort(key=lambda it: it["published"], reverse=True)
    return out


def e(s: str) -> str:
    return html.escape(s, quote=True)


def cards_html(lang: str) -> str:
    data = load()
    L = LABELS[lang]
    cats = {c["id"]: c[lang] for c in data["categories"]}
    its = items(lang, data)
    cat_buttons = "".join(
        f'<button type="button" class="ac-chip" data-ac-cat="{e(c["id"])}" aria-pressed="false">{e(c[lang])}</button>'
        for c in data["categories"]
    )
    controls = (
        f'<form class="ac-controls" role="search" aria-label="{e(L["controls"])}" data-ac-controls hidden>'
        f'<label class="ac-search"><span class="ac-label">{e(L["search"])}</span>'
        f'<input type="search" name="q" placeholder="{e(L["search_ph"])}" autocomplete="off" data-ac-q></label>'
        f'<div class="ac-cats" role="group" aria-label="{e(L["cats"])}"><span class="ac-label">{e(L["cats"])}</span>'
        f'<button type="button" class="ac-chip" data-ac-cat="" aria-pressed="true">{e(L["all"])}</button>{cat_buttons}</div>'
        f'<label class="ac-sort"><span class="ac-label">{e(L["sort"])}</span><select name="sort" data-ac-sort>'
        f'<option value="new">{e(L["sort_new"])}</option><option value="old">{e(L["sort_old"])}</option>'
        f'<option value="updated">{e(L["sort_updated"])}</option><option value="title">{e(L["sort_title"])}</option>'
        f"</select></label>"
        f'<p class="ac-status"><span data-ac-count data-ac-count-tpl="{e(L["count"])}">{e(L["count"].format(n=len(its)))}</span>'
        f'<button type="button" class="ac-textbtn" data-ac-reset>{e(L["reset"])}</button>'
        f'<button type="button" class="ac-textbtn" data-ac-copy>{e(L["copy"])}</button></p>'
        f"</form>"
    )
    lis = []
    for it in its:
        thumb = (
            f'<img class="ac-card__thumb" src="../{e(it["image"])}" alt="{e(it["alt"])}" loading="lazy" width="1200" height="630">'
            if it["image"] else ""
        )
        chips = "".join(f'<span class="ac-card__cat">{e(cats[c])}</span>' for c in it["cats"])
        dates = f'{e(L["published"])} <time datetime="{e(it["published"])}">{e(it["published"])}</time>'
        if it["modified"] != it["published"]:
            dates += f' ・ {e(L["modified"])} <time datetime="{e(it["modified"])}">{e(it["modified"])}</time>'
        lis.append(
            f'<li class="ac-item" data-cats="{e(" ".join(it["cats"]))}" data-published="{e(it["published"])}" '
            f'data-modified="{e(it["modified"])}">'
            f'<a class="ac-card" href="{e(it["href"])}">{thumb}'
            f'<span class="ac-card__body"><span class="ac-card__cats">{chips}</span>'
            f'<span class="ac-card__title">{e(it["title"])}</span>'
            f'<span class="ac-card__desc">{e(it["desc"])}</span>'
            f'<span class="ac-card__date">{dates}</span></span></a></li>'
        )
    return (
        f'{START}<div class="ac-shelf" data-ac-shelf>{controls}'
        f'<ul class="ac-cards" aria-label="{e(L["list"])}" data-ac-cards>{"".join(lis)}</ul>'
        f'<p class="ac-empty" data-ac-empty hidden>{e(L["empty"])}</p></div>{END}'
    )


def categories_html(lang: str) -> str:
    data = load()
    L = LABELS[lang]
    rows = []
    for c in data["categories"]:
        n = sum(1 for a in data["articles"] if c["id"] in a["categories"])
        rows.append(
            f'<li><a href="?cat={e(c["id"])}" data-ac-catlink="{e(c["id"])}">{e(c[lang])}</a>'
            f'{e(L["count_cat"].format(n=n))}：{e(c[lang + "_desc"])}</li>'
            if lang == "ja" else
            f'<li><a href="?cat={e(c["id"])}" data-ac-catlink="{e(c["id"])}">{e(c[lang])}</a>'
            f'{e(L["count_cat"].format(n=n))}: {e(c[lang + "_desc"])}</li>'
        )
    return f'<ul class="ac-catlist">{"".join(rows)}</ul>'


def sources(out_name: str) -> list[Path]:
    """最終更新日を取る正本：JSON と、並べた記事の HTML。"""
    data = load()
    lang = SHELVES[out_name]
    return [DATA] + [READER / a[lang] for a in data["articles"]]


def expand(html_body: str, out_name: str) -> str:
    if "<!--ARTICLE-CARDS-->" not in html_body and "<!--ARTICLE-CATEGORIES-->" not in html_body:
        return html_body
    if out_name not in SHELVES:
        sys.exit(f"ERROR: カードの印があるが、{out_name} が article_cards_markup.SHELVES に無い")
    lang = SHELVES[out_name]
    html_body = html_body.replace("<!--ARTICLE-CARDS-->", cards_html(lang), 1)
    html_body = html_body.replace("<!--ARTICLE-CATEGORIES-->", categories_html(lang), 1)
    return html_body


def check() -> int:
    bad = 0
    for name, lang in SHELVES.items():
        path = READER / name
        if not path.exists():
            print(f"NG: {name} が無い")
            bad += 1
            continue
        text = path.read_text(encoding="utf-8")
        m = re.search(re.escape(START) + ".*?" + re.escape(END), text, re.S)
        if not m:
            print(f"NG: {name} にカードの一覧が無い")
            bad += 1
        elif m.group(0) != cards_html(lang):
            print(f"NG: {name} のカードが、記事の HTML・{DATA.name} と食い違う。python3 pd/scripts/build-reader-lp.py で作り直す")
            bad += 1
        if categories_html(lang) not in text:
            print(f"NG: {name} のカテゴリの一覧が、{DATA.name} と食い違う")
            bad += 1
    return 1 if bad else 0


if __name__ == "__main__":
    if "--check" in sys.argv:
        sys.exit(check())
    print(cards_html(sys.argv[1] if len(sys.argv) > 1 else "ja"))
