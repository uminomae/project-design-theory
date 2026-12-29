#!/usr/bin/env python3
"""記事を束ねるガイドページの、カードの一覧を組む（「AI 協働のやり方」・2026-12-13）。

正本は二つに分ける。手で二重に書かない。
- どの記事を並べるかと、カテゴリの名の一覧：pd/knowledge/research/reader-shelves/<組>-articles.json
- 記事ごとのカテゴリ：日本語版の記事の HTML の <meta name="pd-<組>-categories">（空白で区切り、いくつでも。2026-12-19）
- 組は二つ：ai-collab（AI協働のノート）と joushiki（「私の常識を疑ってみる」・2026-12-29）。joushiki は絵の代わりに、
  枝でたどれるページの名をカードに出し、これから書く問い（JSON の coming）をリンク無しで並べる
- 記事の題・説明・日付・絵：記事の HTML そのもの（h1・meta description・article:published_time・
  article:modified_time・og:image）。記事を作り直せば、ガイドページを作り直したときにカードも揃う。

- expand(html, out_name)：build-reader-lp.py が本文に差し込む。印は一つ。
  <!--ARTICLE-CARDS-->：絞り込み・並べ替え・語の検索の操作（JS で出す）と、カードの一覧（静的なリンク。JS なしでも読める）。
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
sys.path.insert(0, str(PD / "scripts"))
import joushiki_markup  # noqa: E402
SITE = "https://uminomae.github.io/project-design-theory/"

# ガイドページ → (組, 言語)
SHELVES = {
    "shelf-ai-collab.html": ("ai-collab", "ja"),
    "shelf-ai-collab-en.html": ("ai-collab", "en"),
    "shelf-joushiki.html": ("joushiki", "ja"),
}


def folder(group: str) -> Path:
    """組の記事と目次の置き場（ai-collab は 2026-12-18 に reader/ から移した）。"""
    return PD / group


def data_path(group: str) -> Path:
    return PD / f"knowledge/research/reader-shelves/{group}-articles.json"


START = "<!--ac-shelf:start-->"
END = "<!--ac-shelf:end-->"

LABELS = {
    "ja": {
        "controls": "ノートを絞る・並べ替える",
        "search": "語で探す",
        "search_ph": "題と説明から探す",
        "cats": "カテゴリ",
        "all": "すべて",
        "sort": "並べ替え",
        "sort_new": "公開の新しい順",
        "sort_old": "公開の古い順",
        "sort_updated": "更新の新しい順",
        "sort_title": "題の順",
        "count": "{n} 件",
        "reset": "条件を消す",
        "copy": "この状態のリンクをコピー",
        "empty": "条件に合うノートはありません。",
        "published": "公開",
        "modified": "更新",
        "list": "ノートの一覧",
    },
    "en": {
        "controls": "Filter and sort the notes",
        "search": "Search",
        "search_ph": "Search titles and descriptions",
        "cats": "Category",
        "all": "All",
        "sort": "Sort",
        "sort_new": "Newest published",
        "sort_old": "Oldest published",
        "sort_updated": "Recently updated",
        "sort_title": "By title",
        "count": "Notes: {n}",
        "reset": "Clear",
        "copy": "Copy a link to this view",
        "empty": "No note matches.",
        "published": "Published",
        "modified": "Updated",
        "list": "Notes",
    },
}

# 組ごとに替える言葉（無いものは LABELS のまま）
GROUP_LABELS = {
    "joushiki": {
        "controls": "問いを絞る・並べ替える",
        "search_ph": "本文の言葉から探す",
        "empty": "条件に合う問いはありません。",
        "list": "問いの一覧",
        "trail": "たどれるページ",
        "coming": "🚧 工事中",
    },
}

H1 = re.compile(r'<header class="reader-hero"[^>]*>\s*(?:<p class="jo-series">.*?</p>\s*)?<h1[^>]*>(.*?)</h1>', re.S)
DESC = re.compile(r'<meta name="description" content="([^"]*)"')
PUB = re.compile(r'<meta property="article:published_time" content="([^"]*)"')
MOD = re.compile(r'<meta property="article:modified_time" content="([^"]*)"')
OG = re.compile(r'<meta property="og:image" content="([^"]+)"')
OG_ALT = re.compile(r'<meta property="og:image:alt" content="([^"]*)"')


def load(group: str) -> dict:
    path = data_path(group)
    data = json.loads(path.read_text(encoding="utf-8"))
    ids = [c["id"] for c in data["categories"]]
    if len(ids) != len(set(ids)):
        sys.exit(f"ERROR: カテゴリの id が重なっている（{path.name}）")
    for a in data["articles"]:
        a["categories"] = page_categories(group, a["ja"])
        for c in a["categories"]:
            if c not in ids:
                sys.exit(f"ERROR: 記事 {a['ja']} のカテゴリ {c} が categories に無い（{path.name}）")
    for a in data.get("coming", []):
        if not a["categories"] or not set(a["categories"]) <= set(ids):
            sys.exit(f"ERROR: これから書く問い「{a['title']}」のカテゴリが、空か categories に無い（{path.name}）")
    return data


def page_categories(group: str, name: str) -> list[str]:
    """記事のカテゴリは、日本語版の記事の head の印から読む（タグのように複数持てる・2026-12-19）。"""
    path = folder(group) / name
    m = (re.search(rf'<meta name="pd-{group}-categories" content="([^"]*)"', path.read_text(encoding="utf-8"))
         if path.exists() else None)
    cats = m.group(1).split() if m else []
    if not cats:
        sys.exit(f"ERROR: 記事 {name} に <meta name=\"pd-{group}-categories\"> が無いか空")
    if len(cats) != len(set(cats)):
        sys.exit(f"ERROR: 記事 {name} のカテゴリが重なっている")
    return cats


def article(group: str, name: str) -> dict:
    path = folder(group) / name
    if not path.exists():
        sys.exit(f"ERROR: カードの記事 {name} が無い（{data_path(group).name}）。記事を先に作る")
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
        # 枝でたどれるページの名（枝の一つめの行き先だけ。同じページへの枝が二つあっても一度だけ）
        "trail": list(dict.fromkeys(p for q, _, p, _ in joushiki_markup.branches(text) if q)),
    }


def items(group: str, lang: str, data: dict) -> list[dict]:
    out = []
    for a in data["articles"]:
        if not a.get(lang):  # その言語の版が無い記事は、その言語のガイドに並べない（2026-12-17・このサイトの歩みは日本語だけ）
            continue
        it = article(group, a[lang])
        it["cats"] = a["categories"]
        if group == "joushiki":  # 目次には絵を置かない（共有画像は題のくり返しになり、一件が大きくなる・DESIGN-RULES §16a）
            it["image"] = None
        out.append(it)
    # 静的な並びは「更新の新しい順」（JS の既定と同じ。ノートは書き直し続けるため）。
    # 更新は日付だけなので、同じ日なら公開の新しい順、それも同じなら題の順（2026-12-19・同じ日の中が題の順で、新しい順に見えなかった）
    out.sort(key=lambda it: it["title"])
    out.sort(key=lambda it: it["published"], reverse=True)
    out.sort(key=lambda it: it["modified"], reverse=True)
    return out


def e(s: str) -> str:
    return html.escape(s, quote=True)


def cards_html(out_name: str) -> str:
    group, lang = SHELVES[out_name]
    data = load(group)
    L = LABELS[lang] | GROUP_LABELS.get(group, {})
    coming = data.get("coming", [])
    cats = {c["id"]: c[lang] for c in data["categories"]}
    its = items(group, lang, data)
    cat_buttons = "".join(
        f'<button type="button" class="ac-chip" data-ac-cat="{e(c["id"])}" aria-pressed="false">{e(c[lang])}</button>'
        for c in data["categories"]
        # その言語の棚に記事の無いカテゴリは、ボタンを出さない（英語版の無い記事だけのカテゴリ・2026-12-18）
        if any(c["id"] in it["cats"] for it in its) or any(c["id"] in a["categories"] for a in coming)
    )
    controls = (
        f'<form class="ac-controls" role="search" aria-label="{e(L["controls"])}" data-ac-controls hidden>'
        f'<label class="ac-search"><span class="ac-label">{e(L["search"])}</span>'
        f'<input type="search" name="q" placeholder="{e(L["search_ph"])}" autocomplete="off" data-ac-q></label>'
        f'<div class="ac-cats" role="group" aria-label="{e(L["cats"])}"><span class="ac-label">{e(L["cats"])}</span>'
        f'<button type="button" class="ac-chip" data-ac-cat="" aria-pressed="true">{e(L["all"])}</button>{cat_buttons}</div>'
        f'<label class="ac-sort"><span class="ac-label">{e(L["sort"])}</span><select name="sort" data-ac-sort>'
        f'<option value="updated">{e(L["sort_updated"])}</option><option value="new">{e(L["sort_new"])}</option>'
        f'<option value="old">{e(L["sort_old"])}</option><option value="title">{e(L["sort_title"])}</option>'
        f"</select></label>"
        f'<p class="ac-status"><span data-ac-count data-ac-count-tpl="{e(L["count"])}">{e(L["count"].format(n=len(its) + len(coming)))}</span>'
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
        trail = f'<span class="ac-card__trail"><b>{e(L["trail"])}</b>{e("・".join(it["trail"]))}</span>' if it["trail"] else ""
        dates = f'{e(L["published"])} <time datetime="{e(it["published"])}">{e(it["published"])}</time>'
        if it["modified"] != it["published"]:
            dates = f'{e(L["modified"])} <time datetime="{e(it["modified"])}">{e(it["modified"])}</time> ・ ' + dates
        lis.append(
            f'<li class="ac-item" data-cats="{e(" ".join(it["cats"]))}" data-published="{e(it["published"])}" '
            f'data-modified="{e(it["modified"])}">'
            f'<a class="ac-card" href="{e(it["href"])}">{thumb}'
            f'<span class="ac-card__body"><span class="ac-card__cats">{chips}</span>'
            f'<span class="ac-card__title">{e(it["title"])}</span>'
            f'<span class="ac-card__desc">{e(it["desc"])}</span>{trail}'
            f'<span class="ac-card__date">{dates}</span></span></a></li>'
        )
    for a in coming:  # これから書く問い。日付が無いので、どの並べ替えでも終わりに置く（article-cards.js）
        chips = "".join(f'<span class="ac-card__cat">{e(cats[c])}</span>' for c in a["categories"])
        lis.append(
            f'<li class="ac-item ac-item--coming" data-cats="{e(" ".join(a["categories"]))}" data-published="" data-modified="">'
            f'<div class="ac-card"><span class="ac-card__body"><span class="ac-card__cats">{chips}</span>'
            f'<span class="ac-card__title">{e(a["title"])}</span><span class="ac-card__desc">{e(a["desc"])}</span>'
            f'<span class="ac-card__date">{e(L["coming"])}</span></span></div></li>'
        )
    return (
        f'{START}<div class="ac-shelf" data-ac-shelf{" data-ac-fulltext" if group == "joushiki" else ""}>{controls}'
        f'<ul class="ac-cards" aria-label="{e(L["list"])}" data-ac-cards>{"".join(lis)}</ul>'
        f'<p class="ac-empty" data-ac-empty hidden>{e(L["empty"])}</p></div>{END}'
    )


def sources(out_name: str) -> list[Path]:
    """最終更新日を取る正本：JSON と、並べた記事の HTML。"""
    group, lang = SHELVES[out_name]
    return [data_path(group)] + [folder(group) / a[lang] for a in load(group)["articles"] if a.get(lang)]


def expand(html_body: str, out_name: str) -> str:
    if "<!--ARTICLE-CARDS-->" not in html_body:
        return html_body
    if out_name not in SHELVES:
        sys.exit(f"ERROR: カードの印があるが、{out_name} が article_cards_markup.SHELVES に無い")
    return html_body.replace("<!--ARTICLE-CARDS-->", cards_html(out_name), 1)


def check() -> int:
    bad = joushiki_markup.check()  # 枝の抜粋が、行き先の今の文にあるか
    for name, (group, _) in SHELVES.items():
        path = folder(group) / name
        if not path.exists():
            print(f"NG: {name} が無い")
            bad += 1
            continue
        text = path.read_text(encoding="utf-8")
        m = re.search(re.escape(START) + ".*?" + re.escape(END), text, re.S)
        if not m:
            print(f"NG: {name} にカードの一覧が無い")
            bad += 1
        elif m.group(0) != cards_html(name):
            print(f"NG: {name} のカードが、記事の HTML・{data_path(group).name} と食い違う。python3 pd/scripts/build-reader-lp.py で作り直す")
            bad += 1
    return 1 if bad else 0


if __name__ == "__main__":
    if "--check" in sys.argv:
        sys.exit(check())
    print(cards_html(sys.argv[1] if len(sys.argv) > 1 else "shelf-ai-collab.html"))
