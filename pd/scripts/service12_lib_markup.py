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
        m = re.search(r"-12-(\d+)\.md$", f.name)
        if not m:  # 英語版（-en.md）は数えない
            continue
        n = int(m.group(1))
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


# 英語版（2026-12-29）。中身は pjdhiro-service12-lib-en.json。印は <!--S12-INDEX-EN-->・<!--S12-ITEM-EN:id-->・<!--S12-EN:id-->
DATA_EN = DATA.with_name("pjdhiro-service12-lib-en.json")
EN_RE = re.compile(r"<!--S12(-INDEX|-ITEM)?-EN(?::([a-z0-9-]+))?(?:\|([^>|]+))?-->")


def _rich_en(s, ja):
    """英語版のページがまだ無いリンクは、日本語の JSON の同じ順のリンクへ張り、(in Japanese) を添える"""
    pat = r"\[([^\]]+)\]\(([^)]+)\)([”\"]?)"
    to = [m[1] for m in re.findall(pat, ja)]
    if len(to) != len(re.findall(pat, s)):
        raise SystemExit("S12：英語の JSON のリンクの数が日本語と違う：" + s[:60])
    it = iter(to)

    def one(m):
        j, u = next(it), m[2]
        live = (ROOT / "reader" / u.split("#")[0]).exists()
        u = u if live else j
        return f'<a href="{u}"{" data-peek-remote" if "#" in u else ""}>{m[1]}</a>{m[3]}{"" if live else " (in Japanese)"}'
    return re.sub(pat, one, html.escape(s, quote=False))


def _expand_en(md):
    data = json.loads(DATA_EN.read_text(encoding="utf-8"))
    ja = json.loads(DATA.read_text(encoding="utf-8"))["items"]
    if [(i["id"], len(i["do"])) for i in ja] != [(i["id"], len(i["do"])) for i in data["items"]]:
        raise SystemExit("S12：英語の JSON が日本語とそろっていない（id か、することの数）")
    by = used()

    def a(iid, label=None):
        return f'<a href="service12-lib-en.html#s12-{iid}" data-peek-remote>{_e(label or _find(data, iid)["name"])}</a>'

    def art(n):
        if (ARTICLES / f"READER-service-design-12-{n}-en.md").exists():
            return f'<a href="service-design-12-{n}-en.html">Article {n}</a>'
        return f'<a href="service-design-12-{n}.html" hreflang="ja">Article {n}</a> (in Japanese)'

    def rep(m):
        kind, iid, label = m.groups()
        if kind == "-INDEX":
            rows = "".join(f'<tr><td>{a(i["id"])}</td><td>{_e(i["when"])}</td><td>'
                           + (", ".join(art(n) for n in sorted(by.get(i["id"], ()))) or "—") + "</td></tr>" for i in data["items"])
            return ('<div class="tablefit cols-3 ks-stack"><table><thead><tr><th>Small method</th><th>When to call it</th>'
                    f"<th>Articles that use it</th></tr></thead><tbody>{rows}</tbody></table></div>")
        i = _find(data, iid)
        if not kind:
            return a(iid, label)
        j, k = next(x for x in ja if x["id"] == iid), i.get("look")
        fig = ""
        if k:
            to, ja_to = k["to"], j["look"]["to"]
            live = (ROOT / "reader" / to.split("#")[0]).exists()
            fig = (f'<p>{_e(k["note"])}</p><p><a href="{to if live else ja_to}" data-peek-remote data-peek-look data-peek-title="{_e(k["title"])}">'
                   f'Figure: {_e(k["title"])}</a>{"" if live else " (in Japanese)"}</p>')
        tag = "ol" if j.get("ordered", True) else "ul"
        do = "".join(f"<li>{_rich_en(x, y)}</li>" for x, y in zip(i["do"], j["do"]))
        return (f'<div id="s12-{iid}" data-peek-title="{_e(i["name"])}" data-peek-more="#s12-{iid}-basis"><{tag}>{do}</{tag}>'
                f'<p><strong>What you will have in hand</strong><br>{_rich_en(i["keep"], j["keep"])}</p></div>'
                f'<details class="ps-sub" id="s12-{iid}-basis" data-peek data-peek-more="" data-peek-title="The view it is based on: {_e(i["name"])}">'
                f'<summary>The view it is based on</summary><p>{_rich_en(i["basis"], j["basis"])}</p>{fig}</details>')

    items = "<!--S12-ITEM-EN:" in md
    if items and re.findall(r"^### (.+)\n\s*<!--S12-ITEM-EN:([a-z0-9-]+)-->", md, re.M) != [(i["name"], i["id"]) for i in data["items"]]:
        raise SystemExit("S12：英語の解説のページの見出しと JSON が合わない")
    return EN_RE.sub(rep, md), [DATA_EN] if items else []


def expand(md):
    """印を置き換える。戻り値は (md, 日付を取るファイルの並び)。リンクだけのページは、JSON の日付を取らない。"""
    if EN_RE.search(md):
        return _expand_en(md)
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
