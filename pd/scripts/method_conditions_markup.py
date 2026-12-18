"""プロジェクト手法の適用条件（#245）の一件ずつの枠を、正本の JSON から組む。

- 正本：knowledge/research/method-conditions/method-conditions.json（ここだけを直す）
- 印：読み物の正本 MD の <!--METHOD-CONDITIONS--> を、全件の枠（HTML）に置き換える。
- 枠は <article id="md-<id>">。ほかのページは method-conditions.html#md-<id> を data-peek-remote の小窓で呼ぶ。
  小窓は組んだ HTML を読みにいくので、枠は JS でなく、ここで静的に組む。
- 括り（group）と種類（kind）は、このページが置いた括りで、論文の分け方ではない。枠の中でもそう読める形で出す。
- 項目に k があれば、その行に id="md-<id>-<k>" を付ける（terms は md-<id>-terms）。ほかのページは一行だけを小窓で呼べる。
- 印 <!--METHOD-INDEX--> は、手法の名で一件へ飛ぶ一覧（括りの順）に置き換える。
- 印 <!--METHOD-LINES:cpm,royce,…--> は、ほかの読み物（method-stages）に、括りごとの「名前（小窓のリンク）：一行の要約（gist）」の
  並びを差し込む。一行は JSON の gist だけから引き、読み物の側に手法の事実を書かない（stance 2-4・2026-12-06）。
"""
import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "knowledge/research/method-conditions/method-conditions.json"
MARK = "<!--METHOD-CONDITIONS-->"
INDEX = "<!--METHOD-INDEX-->"  # 手法の名で飛ぶ一覧
LINES_RE = re.compile(r"<!--METHOD-LINES:([a-z0-9,]+)-->")


def _e(s):
    return html.escape(s, quote=True)


def _idattr(m, x):
    """k の付いた項目は、小窓で一行だけ呼べるように id と題を付ける"""
    if not x.get("k"):
        return ""
    return f' id="md-{m["id"]}-{x["k"]}" data-peek-title="{_e(_title(m))}"'


def _title(m):
    """一行だけの小窓の題：手法の名と、原典の書き手と年（原典の無い件は、行の頁の括弧に書き手がある）"""
    o = m["origin"]
    return f'{m["name"]}（{o["who"]}、{m["year"]} 年）' if o.get("ref") else m["name"]


def _pt(m, x):
    p = x.get("p", "")
    return f'<li{_idattr(m, x)}>{_e(x["t"])}' + (f'<span class="mc-page">（{_e(p)}）</span>' if p else "") + "</li>"


def _list(m, title, items):
    if not items:
        return ""
    return f'<p class="mc-h">{title}</p>\n<ul class="mc-list">\n' + "\n".join(_pt(m, x) for x in items) + "\n</ul>"


def _ref_link(r):
    url = f'https://doi.org/{r["doi"]}' if r.get("doi") else r["copy"]
    return f'<a href="{_e(url)}">{_e(r["cite"])}</a>'


def _ref_full(r):
    return (f'{_ref_link(r)}「{_e(r["title"])}」<i>{_e(r["venue"])}</i>'
            f'（<a href="{_e(r["copy"])}">{_e(r["copy_label"])}</a>の本文で確認）')


def entry(m, data):
    refs = data["refs"]
    o = m["origin"]
    has_origin = bool(o.get("ref"))
    grp = data["page_groups"][m["group"]]
    kind = data["kinds"][m["kind"]]
    used = []
    if has_origin:
        used.append(o["ref"])
    for s in m["studies"]:
        if s["ref"] not in used:
            used.append(s["ref"])
    src = "論文" if not has_origin else "原典"
    out = [
        f'<article class="mc-entry" id="md-{m["id"]}" data-peek-title="{_e(m["name"])}"'
        f' data-year="{m["year"]}" data-group="{m["group"]}" data-kind="{m["kind"]}">',
        f'<h3 class="mc-name">{_e(m["name"])}' + (f' <span class="mc-en">{_e(m["en"])}</span>' if m.get("en") else "") + '</h3>',
        f'<p class="mc-gist">{_e(m["gist"])}</p>',
    ]
    if has_origin:
        r = refs[o["ref"]]
        year = r["cite"].rsplit("(", 1)[-1].rstrip(")")
        out.append(f'<p class="mc-origin">原典：{_e(o["who"])}、{_e(year)} 年（{_ref_link(r)}）。{_e(o.get("note", ""))}</p>')
    else:
        out.append(f'<p class="mc-origin">{_e(o["note"])}</p>')
    # 語の由来と歴史を書いた概念ページがあれば、注の後に一行で呼ぶ（see: {"href", "label"}・2026-12-18）
    if m.get("see"):
        out.append(f'<p class="mc-origin">語の由来と歴史は、<a href="{_e(m["see"]["href"])}">{_e(m["see"]["label"])}</a>で見ています。</p>')
    if m.get("terms"):
        out.append(f'<p class="mc-h">{src}の呼び名と分け方</p>\n<p class="mc-terms" id="md-{m["id"]}-terms"'
                   f' data-peek-title="{_e(_title(m))}">{_e(m["terms"])}</p>')
    out.append(_list(m, f"{src}が書く、合う場と条件", m["conditions"]))
    out.append(_list(m, f"{src}が書く利点", m["benefits"]))
    out.append(_list(m, f"{src}が書く限界", m["limits"]))
    # 使われた事例・普及の記録・使っている割合は、条件と分けて置く（2026-12-06・外のレビュー）
    out.append(_list(m, f"{src}が書く、使われた事例と広がり", m.get("uses", [])))
    studies = [s for s in m["studies"] if not (has_origin and s["ref"] == o["ref"])]
    out.append('<p class="mc-h">その後の論文</p>')
    if studies:
        out.append('<ul class="mc-list mc-studies">')
        for s in studies:
            pts = "".join((f'<br><span{_idattr(m, x)}>' if x.get("k") else "<br>") + _e(x["t"])
                          + (f'<span class="mc-page">（{_e(x["p"])}）</span>' if x.get("p") else "")
                          + ("</span>" if x.get("k") else "")
                          for x in s["points"])
            out.append(f'<li><span class="mc-role">{_e(s["role"])}</span>{_ref_link(refs[s["ref"]])}{pts}</li>')
        out.append("</ul>")
    else:
        out.append('<p class="mc-empty">🚧 工事中</p>')
    out.append(f'<p class="mc-group">このページの括り：{_e(grp)}・{_e(kind)}</p>')
    out.append('<details class="mc-src"><summary>出典</summary>\n<p>出典：'
               + "／".join(_ref_full(refs[k]) for k in used) + "</p>\n</details>")
    out.append("</article>")
    return "\n".join(x for x in out if x)


def page_md(data):
    return '<div class="mc-list-wrap" id="mc-entries">\n' + "\n\n".join(entry(m, data) for m in data["methods"]) + "\n</div>"


def index_md(data):
    """手法の名で一件へ直に飛ぶ一覧。JS が無くても飛べる。括りの順に並べる"""
    out = ['<nav class="mc-index" id="mc-index" aria-label="手法の名で飛ぶ">', '<p class="mc-tools__label">手法の名で飛ぶ</p>', "<ul>"]
    for g, label in data["page_groups"].items():
        ms = [m for m in data["methods"] if m["group"] == g]
        if not ms:
            continue
        out.append(f'<li class="mc-index__group"><span class="mc-index__label">{_e(label)}</span><span class="mc-index__links">'
                   + "".join(f'<a href="#md-{m["id"]}">{_e(m["name"])}</a>' for m in ms) + "</span></li>")
    out += ["</ul>", "</nav>"]
    return "\n".join(out)


def lines_md(data, ids):
    """ほかの読み物に差し込む、括りごとの「名前（小窓）：一行」の並び（MD）。括りの順は page_groups の順"""
    by = {m["id"]: m for m in data["methods"]}
    missing = [i for i in ids if i not in by]
    if missing:
        raise SystemExit(f"METHOD-LINES：JSON に無い id {missing}")
    out = []
    for g, label in data["page_groups"].items():
        ms = [by[i] for i in ids if by[i]["group"] == g]
        if not ms:
            continue
        out.append(f"### {label}\n")
        out += [f'- **<a href="method-conditions.html#md-{m["id"]}" data-peek-remote>{_e(m["name"])}</a>**：{_e(m["gist"])}'
                for m in ms]
        out.append("")
    return "\n".join(out).rstrip() + "\n"


def expand(md):
    """印を置き換える。戻り値は (md, 日付を取るファイルの並び)。"""
    if MARK not in md and INDEX not in md and not LINES_RE.search(md):
        return md, []
    data = json.loads(DATA.read_text(encoding="utf-8"))
    md = LINES_RE.sub(lambda mo: lines_md(data, mo.group(1).split(",")), md)
    md = md.replace(INDEX, index_md(data))
    return md.replace(MARK, page_md(data)), [DATA]
