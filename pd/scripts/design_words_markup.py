"""デザインの似た言葉（デザインルール・パターン・方法論・論・理論・知識）の表と、小窓のリンクを、正本の JSON から組む（2026-12-25）。

- 正本：knowledge/research/design-words/design-words.json（ここだけを直す）
- 印 <!--DESIGN-WORDS--> は、言葉ごとの表（#dw-table。行は #dw-<id>）に置き換える。
- 印 <!--DESIGN-WORDS-SOURCES--> は、出典の一行に置き換える。
- 印 <!--DW:id--> と <!--DW:id|見せる字--> は、どの読み物の原稿にも書ける。表を小窓（reader-peek.js の data-peek-remote）で開き、
  その言葉の行に印を付けるリンクになる。JSON に無い id なら、組み立てを止める。
"""
import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "knowledge/research/design-words/design-words.json"
PAGE = "design-words.html"
TABLE, SOURCES = "<!--DESIGN-WORDS-->", "<!--DESIGN-WORDS-SOURCES-->"
LINK_RE = re.compile(r"<!--DW:([a-z-]+)(?:\|([^>|]+))?-->")


def _e(s):
    return html.escape(s, quote=True)


def _rich(s):
    """文の中の [字](行き先) だけをリンクにする"""
    return re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2">\1</a>', _e(s))


def _origin(w, refs):
    o = w["origin"]
    if o.get("ref"):
        r = refs[o["ref"]]
        return f'{_e(o["text"])}（<a href="{_e(r["url"])}">{_e(r["who"])}</a>、{_e(o["p"])}）'
    return f'{_e(o["text"])}（<a href="{_e(o["see"])}">{_e(o["who"])}</a>）'


def table(data):
    rows = "".join(
        f'<tr id="dw-{w["id"]}"><td>{_e(w["name"])}</td><td>{_origin(w, data["refs"])}</td><td>{_rich(w["here"])}</td></tr>'
        for w in data["words"])
    return ('<div class="tablefit ks-stack" id="dw-table" data-peek-title="似た言葉の使い分け"><table><thead><tr><th>言葉</th><th>もとの意味</th>'
            f'<th>このサイトでの受け取り方</th></tr></thead><tbody>{rows}</tbody></table></div>')


def sources(data):
    def one(r):
        return f'{_e(r["cite"])}「<a href="{_e(r["url"])}">{_e(r["title"])}</a>」<i>{_e(r["venue"])}</i>（{_e(r["checked"])}）'
    return "出典：" + "／".join(one(r) for r in data["refs"].values())


def link(data, wid, label):
    w = next((x for x in data["words"] if x["id"] == wid), None)
    if w is None:
        raise SystemExit(f"DW：design-words.json に無い id {wid}")
    return f'<a href="{PAGE}#dw-table" data-peek-remote data-peek-mark="dw-{wid}">{_e(label or w["name"])}</a>'


def expand(md):
    """印を置き換える。戻り値は (md, 日付を取るファイルの並び)。小窓のリンクだけのページは、JSON の日付を取らない。"""
    own = TABLE in md or SOURCES in md
    if not own and not LINK_RE.search(md):
        return md, []
    data = json.loads(DATA.read_text(encoding="utf-8"))
    md = md.replace(TABLE, table(data)).replace(SOURCES, sources(data))
    return LINK_RE.sub(lambda m: link(data, m.group(1), m.group(2)), md), [DATA] if own else []
