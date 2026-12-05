"""プロジェクト手法の適用条件（#245）の一件ずつの枠を、正本の JSON から組む。

- 正本：knowledge/research/method-conditions/method-conditions.json（ここだけを直す）
- 印：読み物の正本 MD の <!--METHOD-CONDITIONS--> を、全件の枠（HTML）に置き換える。
- 枠は <article id="md-<id>">。ほかのページは method-conditions.html#md-<id> を data-peek-remote の小窓で呼ぶ。
  小窓は組んだ HTML を読みにいくので、枠は JS でなく、ここで静的に組む。
- 括り（group）と種類（kind）は、このページが置いた括りで、論文の分け方ではない。枠の中でもそう読める形で出す。
"""
import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "knowledge/research/method-conditions/method-conditions.json"
MARK = "<!--METHOD-CONDITIONS-->"


def _e(s):
    return html.escape(s, quote=True)


def _pt(x):
    p = x.get("p", "")
    return f'<li>{_e(x["t"])}' + (f'<span class="mc-page">（{_e(p)}）</span>' if p else "") + "</li>"


def _list(title, items):
    if not items:
        return ""
    return f'<p class="mc-h">{title}</p>\n<ul class="mc-list">\n' + "\n".join(_pt(x) for x in items) + "\n</ul>"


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
    ]
    if has_origin:
        r = refs[o["ref"]]
        year = r["cite"].rsplit("(", 1)[-1].rstrip(")")
        out.append(f'<p class="mc-origin">原典：{_e(o["who"])}、{_e(year)} 年（{_ref_link(r)}）。{_e(o.get("note", ""))}</p>')
    else:
        out.append(f'<p class="mc-origin">{_e(o["note"])}</p>')
    if m.get("terms"):
        out.append(f'<p class="mc-terms"><span class="mc-label">{src}の呼び名と分け方</span>{_e(m["terms"])}</p>')
    out.append(_list(f"{src}が書く、合う場と条件", m["conditions"]))
    out.append(_list(f"{src}が書く利点", m["benefits"]))
    out.append(_list(f"{src}が書く限り", m["limits"]))
    studies = [s for s in m["studies"] if not (has_origin and s["ref"] == o["ref"])]
    out.append('<p class="mc-h">その後の論文</p>')
    if studies:
        out.append('<ul class="mc-list mc-studies">')
        for s in studies:
            pts = "".join(f'<br>{_e(x["t"])}' + (f'<span class="mc-page">（{_e(x["p"])}）</span>' if x.get("p") else "")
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


def expand(md):
    """印を全件の枠に置き換える。戻り値は (md, 日付を取るファイルの並び)。"""
    if MARK not in md:
        return md, []
    data = json.loads(DATA.read_text(encoding="utf-8"))
    return md.replace(MARK, page_md(data)), [DATA]
