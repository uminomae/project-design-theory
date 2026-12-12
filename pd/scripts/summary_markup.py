"""読み物のまとめを、正本の JSON から組む（2026-12-12・心の現状分析手法から）。

- 正本：knowledge/research/<page>/<page>-summary.json（ここだけを直す）
- 印 <!--SUMMARY:<page>:page--> ：まとめのページの本文。一枚ずつのカード（section.sm-slide）を縦に並べ、
  src/summary-slides.js が「スライドで見る」で一枚ずつ画面いっぱいに出す。
- 印 <!--SUMMARY:<page>:embed--> ：解説のページの冒頭。図・問い・今の答え・要点の畳み（着眼点・読み違えやすいところ・注意・対処）を、
  同じ JSON から組む。解説のページに同じ中身を手で書かない。
- 図は concept-figures.json の一件を <!--FIGURE:id--> で指し、concept_pages_markup が差し込む（この関数はその前に呼ぶ）。
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MARK_RE = re.compile(r"<!--SUMMARY:([a-z0-9-]+):(page|embed)-->")


def _data(page):
    p = ROOT / f"knowledge/research/{page}/{page}-summary.json"
    return p, json.loads(p.read_text(encoding="utf-8"))


def _links(d):
    return "・".join(f'<a href="{href}">{name}</a>' for href, name in d["response"]["links"])


def _embed(d):
    views = "\n".join(
        f'<li>{v["name"]}：{v["line"]}（<a href="#{v["anchor"]}">章へ</a>）</li>' for v in d["views"])
    rows = "\n".join(f'<tr><td>{v["name"]}</td><td>{v["point"]}</td></tr>' for v in d["views"])
    care = "\n".join(f"<li>{c}</li>" for c in d["care"]["items"])
    r = d["response"]
    return f'''<!--FIGURE:{d["figure"]}-->

<p class="reader-lead"><span class="reader-lead__label">問い</span>{d["question"]}</p>

<div class="reader-lead"><span class="reader-lead__label">今の答え</span>
{d["answer"]}
<ol>
{views}
</ol>
</div>

<details><summary>要点 — {"・".join(v["name"] for v in d["views"])}・読み違えやすいところ・注意・対処</summary>

<div class="tablefit cols-2">
<table>
<thead><tr><th>見方</th><th>着眼点</th></tr></thead>
<tbody>
{rows}
<tr><td>読み違えやすいところ</td><td>{d["care"]["misread"]}</td></tr>
</tbody>
</table>
</div>

<p><strong>{d["care"]["title"]}</strong></p>
<ul>
{care}
</ul>

<p>{r["title"]}（<a href="#{r["anchor"]}">関連リンクの章</a>）：{_links(d)}</p>

</details>

<p class="sm-to-summary">このページの要点を一枚ずつにまとめた<a href="{d["summary"]}">まとめのページ</a>もあります（スライドとしても見られます）。</p>
'''


def _page(d):
    ex = d["explain"]
    out = ['<div class="sm-bar"><button type="button" class="sm-start" data-sm-start>スライドで見る</button>'
           f'<a class="sm-explain" href="{ex}">解説のページへ</a></div>', "",
           '<div class="sm-deck" data-sm-deck>', ""]
    names = "".join(f'<li><span class="sm-n">{v["n"]}</span>{v["name"]}</li>' for v in d["views"])
    out += [f'<section class="sm-slide glow-card" aria-label="問いと今の答え">'
            f'<p class="sm-label">問い</p><p class="sm-q">{d["question"]}</p>'
            f'<p class="sm-label">今の答え</p><p class="sm-a">{d["answer"]}</p>'
            f'<ol class="sm-names">{names}</ol></section>', ""]
    out += ['<section class="sm-slide sm-slide--fig glow-card" aria-label="図">', "",
            f'<!--FIGURE:{d["figure"]}-->', "", "</section>", ""]
    for v in d["views"]:
        out += [f'<section class="sm-slide glow-card" aria-label="{v["n"]} {v["name"]}">'
                f'<p class="sm-head"><span class="sm-n">{v["n"]}</span>{v["name"]}<span class="sm-uses">{v["uses"]}</span></p>'
                f'<p class="sm-line">{v["line"]}</p>'
                f'<details class="sm-more"><summary>着眼点</summary><p>{v["point"]}</p></details>'
                f'<p class="sm-go"><a href="{ex}#{v["anchor"]}">解説の章へ</a></p></section>', ""]
    care = "".join(f"<li>{c}</li>" for c in d["care"]["items"])
    out += [f'<section class="sm-slide glow-card" aria-label="{d["care"]["title"]}">'
            f'<p class="sm-head">{d["care"]["title"]}</p><ul class="sm-list">{care}</ul>'
            f'<details class="sm-more"><summary>読み違えやすいところ</summary><p>{d["care"]["misread"]}</p></details></section>', ""]
    r = d["response"]
    links = "".join(f'<li><a href="{h}">{n}</a></li>' for h, n in r["links"])
    out += [f'<section class="sm-slide glow-card" aria-label="{r["title"]}">'
            f'<p class="sm-head">{r["title"]}</p><p class="sm-line">{r["lead"]}</p><ul class="sm-list">{links}</ul>'
            f'<p class="sm-go"><a href="{ex}#{r["anchor"]}">解説の関連リンクの章へ</a></p></section>', ""]
    out += ["</div>", ""]
    return "\n".join(out)


def expand(md):
    files = []

    def rep(m):
        p, d = _data(m.group(1))
        files.append(p)
        return _page(d) if m.group(2) == "page" else _embed(d)

    return MARK_RE.sub(rep, md), files
