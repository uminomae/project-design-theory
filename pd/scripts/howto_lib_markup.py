"""概念ページ（クラス）のやり方（メソッド）を、正本の JSON から組む（2026-12-28）。

- 正本：knowledge/research/pjdhiro-howto-lib/pjdhiro-howto-lib.json（ここだけを直す）。id は「ページの名.やり方の名」
- 印 <!--HOWTO:id--> と <!--HOWTO:id|見せる字--> は、どの読み物の原稿にも書ける。もとのページの一件を、小窓
  （reader-peek.js の data-peek-remote）で開くリンクになる。JSON に無い id なら、組み立てを止める。
- 印 <!--HOWTO-ITEM:id--> は、もとのページの章「やり方」に置く一件の中身（<details id="howto-<名>">）。
  クラスの印（UML:class）を持つページでは、同じ名の <!--UML:op 名--> を一緒に置く（クラス図の操作の区画になる）。
- 印 <!--HOWTO-DO:id--> は、することの箇条だけ。束ねるページ（listening-mind）や、よその章「やり方」が、同じ中身を写さずに埋め込むため。
- JSON の "steps": true は、順に進む手順。もとのページで開いて見せ、HOWTO-DO でも番号で出す（ほかは畳み・点の箇条）。
"""
import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "knowledge/research/pjdhiro-howto-lib/pjdhiro-howto-lib.json"
MARK = re.compile(r"<!--HOWTO(-ITEM|-DO)?:([a-z0-9-]+)\.([a-z0-9-]+)(?:\|([^>|]+))?-->")
OP = re.compile(r"<!--UML:op ([^|>]+?) *-->")  # 中身（|）の付いた op は、JSON に無いメソッド（設計書 §8.5「メソッドの決め方」）


def _e(s):
    return html.escape(s, quote=True)


def _list(i, tag):
    return f"<{tag}>" + "".join(f"<li>{_e(x)}</li>" for x in i["do"]) + f"</{tag}>"


def look(i):
    """助けになる図表への行。小窓の中では、reader-peek.js がもとの図表に置き換える（data-peek-look）"""
    if not i.get("look"):
        return ""
    page, tid = i["look"]["to"].split(".html#")
    src = ROOT / f"knowledge/research/{page}/READER-{page}.md"
    n = src.read_text(encoding="utf-8").count(f'id="{tid}"') if src.exists() else 0
    if n != 1:
        raise SystemExit(f"HOWTO：look の行き先 {i['look']['to']} の id が、原稿に {n} 個ある（一つだけ要る）")
    note = f'<p>{_e(i["look"]["note"])}</p>' if i["look"].get("note") else ""  # 図の読み方の一行（図の上に出す）
    return note + f'<p><a href="{i["look"]["to"]}" data-peek-remote data-peek-look data-peek-title="{_e(i["look"]["title"])}">図表：{_e(i["look"]["title"])}</a></p>'


def expand(md):
    """印を置き換える。戻り値は (md, 日付を取るファイルの並び)。リンクだけのページは、JSON の日付を取らない。"""
    if "<!--HOWTO" not in md:
        return md, []
    data = {i["id"]: i for i in json.loads(DATA.read_text(encoding="utf-8"))["items"]}
    marks = MARK.findall(md)
    if len(marks) != md.count("<!--HOWTO"):
        raise SystemExit("HOWTO：書式に合わない印がある")
    for _, page, name, _ in marks:
        if f"{page}.{name}" not in data:
            raise SystemExit(f"HOWTO：pjdhiro-howto-lib.json に無い id {page}.{name}")
    own = [f"{p}.{n}" for kind, p, n, _ in marks if kind == "-ITEM"]
    if own:
        page = own[0].split(".")[0]
        want = [i for i in data if i.split(".")[0] == page]
        if own != want:
            raise SystemExit(f"HOWTO：ページの並びと JSON が合わない\n  JSON：{want}\n  ページ：{own}")
        if "<!--UML:class " in md and OP.findall(md) != [data[i]["name"] for i in own]:
            raise SystemExit(f"HOWTO：{page} の <!--UML:op 名--> が、JSON の名前と合わない")

    def rep(m):
        kind, page, name, label = m.groups()
        i = data[f"{page}.{name}"]
        if kind == "-DO":
            return _list(i, "ol" if i.get("steps") else "ul")
        if kind == "-ITEM":
            return (f'<details class="ps-sub" id="howto-{name}" data-peek{" open" if i.get("steps") else ""}><summary>{_e(i["name"])}</summary>{_list(i, "ol")}'
                    f'<p><strong>手に残るもの</strong><br>{_e(i["keep"])}</p>{look(i)}</details>')
        return f'<a href="{page}.html#howto-{name}" data-peek-remote>{_e(label or i["name"])}</a>'

    return MARK.sub(rep, md), [DATA] if any(k for k, *_ in marks) else []
