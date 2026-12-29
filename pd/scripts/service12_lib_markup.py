"""サービス設計12箇条の、小さなやり方のライブラリを、正本の JSON から組む（2026-12-28）。

- 正本：knowledge/research/pjdhiro-service12-lib/pjdhiro-service12-lib.json（ここだけを直す）
- 印 <!--S12:id--> と <!--S12:id|見せる字--> は、どの読み物の原稿にも書ける。解説のページ（service12-lib.html）の
  その一件を、小窓（reader-peek.js の data-peek-remote）で開くリンクになる。JSON に無い id なら、組み立てを止める。
- 解説のページだけの印：<!--S12-INDEX--> は早見の表、<!--S12-ITEM:id--> は一件の中身（小窓に写る <div id="s12-<id>"> と、写らない「もとにした見方」の畳み）。
  JSON の全件が、ページに一度ずつ、見出しの名と同じ名で並んでいるかを見る。違えば止める。
- 「使っている条」は、条のページの原稿（READER-service-design-12-<番号>.md）の印から数える。手で書かない。
"""
import html
import json
import re
from pathlib import Path

import howto_lib_markup  # 助けになる図表への行（look）は同じ形

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "knowledge/research/pjdhiro-service12-lib/pjdhiro-service12-lib.json"
ARTICLES = ROOT / "knowledge/research/service-design-12"
PAGE = "service12-lib.html"
INDEX = "<!--S12-INDEX-->"
LINK_RE = re.compile(r"<!--S12:([a-z0-9-]+)(?:\|([^>|]+))?-->")
ITEM_RE = re.compile(r"<!--S12-ITEM:([a-z0-9-]+)-->")
HEAD_RE = re.compile(r"^### (.+)\n(?:(?!^#).*\n)*?<!--S12-ITEM:([a-z0-9-]+)-->", re.M)


def _e(s):
    return html.escape(s, quote=True)


def _rich(s):
    """文の中の [字](行き先) だけをリンクにする。章を指すもの（#…）は、その章を小窓で開く"""
    return re.sub(r"\[([^\]]+)\]\(([^)]+)\)",
                  lambda m: f'<a href="{m[2]}"{" data-peek-remote" if "#" in m[2] else ""}>{m[1]}</a>', _e(s))


def _find(data, iid):
    x = next((i for i in data["items"] if i["id"] == iid), None)
    if x is None:
        raise SystemExit(f"S12：pjdhiro-service12-lib.json に無い id {iid}")
    return x


def link(data, iid, label=None):
    return f'<a href="{PAGE}#s12-{iid}" data-peek-remote>{_e(label or _find(data, iid)["name"])}</a>'


def used():
    """id → 使っている条の番号"""
    out = {}
    for f in ARTICLES.glob("READER-service-design-12-*.md"):
        n = int(re.search(r"-12-(\d+)\.md$", f.name).group(1))
        for iid, _ in LINK_RE.findall(f.read_text(encoding="utf-8")):
            out.setdefault(iid, set()).add(n)
    return out


def index(data):
    by = used()
    rows = "".join(
        f'<tr><td>{link(data, i["id"])}</td><td>{_e(i["when"])}</td><td>'
        + ("・".join(f'<a href="service-design-12-{n}.html">第{n}条</a>' for n in sorted(by.get(i["id"], ()))) or "—")
        + "</td></tr>" for i in data["items"])
    return ('<div class="tablefit cols-3 ks-stack"><table><thead><tr><th>小さなやり方</th><th>呼ぶとき</th><th>使っている条</th></tr></thead>'
            f"<tbody>{rows}</tbody></table></div>")


def item(i):
    """小窓に写るのは <div id> の中だけ。することと手に残るものに絞る。もとにした見方と図は外の畳みに置き、
    小窓の下の帯から、同じ小窓で開く（data-peek-more。このページの概要は出さない・2026-12-29）"""
    tag = "ol" if i.get("ordered", True) else "ul"
    do = "".join(f"<li>{_rich(x)}</li>" for x in i["do"])
    return (f'<div id="s12-{i["id"]}" data-peek-title="{_e(i["name"])}" data-peek-more="#s12-{i["id"]}-basis"><{tag}>{do}</{tag}>'
            f"<p><strong>手に残るもの</strong><br>{_rich(i['keep'])}</p></div>"
            f'<details class="ps-sub" id="s12-{i["id"]}-basis" data-peek data-peek-more="" data-peek-title="もとにした見方：{_e(i["name"])}"><summary>もとにした見方</summary><p>{_rich(i["basis"])}</p>{howto_lib_markup.look(i)}</details>')


def expand(md):
    """印を置き換える。戻り値は (md, 日付を取るファイルの並び)。リンクだけのページは、JSON の日付を取らない。"""
    own = INDEX in md or ITEM_RE.search(md)
    if not own and not LINK_RE.search(md):
        return md, []
    data = json.loads(DATA.read_text(encoding="utf-8"))
    if own:
        want = [(i["name"], i["id"]) for i in data["items"]]
        have = [(h.strip(), iid) for h, iid in HEAD_RE.findall(md)]
        if want != have:
            raise SystemExit(f"S12：解説のページの見出しと JSON が合わない\n  JSON：{want}\n  ページ：{have}")
        md = md.replace(INDEX, index(data))
        md = ITEM_RE.sub(lambda m: item(_find(data, m.group(1))), md)
    return LINK_RE.sub(lambda m: link(data, m.group(1), m.group(2)), md), [DATA] if own else []
