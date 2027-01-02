"""デザインの似た言葉（デザインルール・パターン・方法論・論・理論・知識）の表と、小窓のリンクを、正本の JSON から組む（2026-12-25）。

- 正本：knowledge/research/design-words/design-words.json（ここだけを直す）
- 印 <!--DESIGN-WORDS--> は、言葉ごとの表（#dw-table。行は #dw-<id>）に置き換える。
- 印 <!--DESIGN-WORDS-SOURCES--> は、出典の一行に置き換える。
- 印 <!--DW:id--> と <!--DW:id|見せる字--> は、どの読み物の原稿にも書ける。表を小窓（reader-peek.js の data-peek-remote）で開き、
  その言葉の行に印を付けるリンクになる。JSON に無い id なら、組み立てを止める。
- 英語版は、印の名の後ろに -EN を付ける（DESIGN-WORDS-EN・DESIGN-WORDS-SOURCES-EN・DW-EN:id）。中身は design-words-en.json（日本語の正本の訳）。
"""
import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "knowledge/research/design-words/design-words.json"
DATA_EN = DATA.with_name("design-words-en.json")
# 言語ごとに、正本・ページ・印と、枠に付ける決まった字
LANGS = {
    "ja": {"data": DATA, "page": "design-words.html", "table": "<!--DESIGN-WORDS-->", "sources": "<!--DESIGN-WORDS-SOURCES-->",
           "link": re.compile(r"<!--DW:([a-z-]+)(?:\|([^>|]+))?-->"),
           "title": "似た言葉の使い分け", "heads": ("言葉", "もとの意味", "このサイトで選ぶとき"),
           "origin": '{text}（<a href="{url}">{who}</a>、{p}）', "see": '{text}（<a href="{url}">{who}</a>）',
           "lead": "出典：", "sep": "／", "ref": '{cite}「<a href="{url}">{title}</a>」<i>{venue}</i>（{checked}）'},
    "en": {"data": DATA_EN, "page": "design-words-en.html", "table": "<!--DESIGN-WORDS-EN-->", "sources": "<!--DESIGN-WORDS-SOURCES-EN-->",
           "link": re.compile(r"<!--DW-EN:([a-z-]+)(?:\|([^>|]+))?-->"),
           "title": "Telling similar words apart", "heads": ("Word", "Original meaning", "When this site chooses it"),
           "origin": '{text} (<a href="{url}">{who}</a>, {p})', "see": '{text} (<a href="{url}">{who}</a>)',
           "lead": "Sources: ", "sep": " / ", "ref": '{cite}, “<a href="{url}">{title}</a>”, <i>{venue}</i> ({checked})'},
}


def _e(s):
    return html.escape(s, quote=True)


def _rich(s):
    """文の中の [字](行き先) だけをリンクにする"""
    return re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2">\1</a>', _e(s))


def _origin(w, refs, L):
    o = w["origin"]
    if o.get("ref"):
        r = refs[o["ref"]]
        return L["origin"].format(text=_e(o["text"]), url=_e(r["url"]), who=_e(r["who"]), p=_e(o["p"]))
    return L["see"].format(text=_e(o["text"]), url=_e(o["see"]), who=_e(o["who"]))


def table(data, L=LANGS["ja"]):
    rows = "".join(
        f'<tr id="dw-{w["id"]}"><td>{_e(w["name"])}</td><td>{_origin(w, data["refs"], L)}</td><td>{_rich(w["use"])}</td></tr>'
        for w in data["words"])
    heads = "".join(f"<th>{h}</th>" for h in L["heads"])
    return (f'<div class="tablefit ks-stack" id="dw-table" data-peek-title="{L["title"]}"><table><thead><tr>{heads}'
            f'</tr></thead><tbody>{rows}</tbody></table></div>')


def sources(data, L=LANGS["ja"]):
    return L["lead"] + L["sep"].join(
        L["ref"].format(**{k: _e(r[k]) for k in ("cite", "url", "title", "venue", "checked")}) for r in data["refs"].values())


def link(data, wid, label, L=LANGS["ja"]):
    w = next((x for x in data["words"] if x["id"] == wid), None)
    if w is None:
        raise SystemExit(f"DW：{L['data'].name} に無い id {wid}")
    return f'<a href="{L["page"]}#dw-table" data-peek-remote data-peek-mark="dw-{wid}">{_e(label or w["name"])}</a>'


def expand(md):
    """印を置き換える。戻り値は (md, 日付を取るファイルの並び)。小窓のリンクだけのページは、JSON の日付を取らない。"""
    files = []
    for L in LANGS.values():
        own = L["table"] in md or L["sources"] in md
        if not own and not L["link"].search(md):
            continue
        data = json.loads(L["data"].read_text(encoding="utf-8"))
        md = md.replace(L["table"], table(data, L)).replace(L["sources"], sources(data, L))
        md = L["link"].sub(lambda m: link(data, m.group(1), m.group(2), L), md)
        files += [L["data"]] if own else []
    return md, files
