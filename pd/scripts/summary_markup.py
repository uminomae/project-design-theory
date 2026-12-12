"""読み物のまとめを、正本の JSON から組む（2026-12-12・心の現状分析手法から）。

- 正本：knowledge/research/<page>/<page>-summary.json（ここだけを直す）
- 印 <!--SUMMARY:<page>:page--> ：まとめのページの本文。一枚ずつのカード（section.sm-slide）を縦に並べ、
  src/summary-slides.js が「スライドで見る」で一枚ずつ画面いっぱいに出す。中ほどは story の図を
  全体（プロジェクトデザインのフロー）→ かかる所 → 関係 の順につなぎ、終わりに解説へのカードのリンク（more）を置く。
- 印 <!--SUMMARY:<page>:embed--> ：解説のページの冒頭。図（説明と章へのリンクは図の中）・問い・今の答え・要点の畳み（着眼点・読み違えやすいところ・注意・対処）を、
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


DF_SOURCE = ROOT / "knowledge/research/design-flow/READER-design-flow.md"
DF_RE = re.compile(r"<!--design-flow:static-->([\s\S]*?)<!--/design-flow:static-->")


def _design_flow(files):
    """プロジェクトデザインのフローの静的な写しを、独立ページの正本から借りる（同じ reader/ の高さ。食い違いは check.sh が止める）"""
    files.append(DF_SOURCE)
    m = DF_RE.search(DF_SOURCE.read_text(encoding="utf-8"))
    if not m:
        raise ValueError(f"{DF_SOURCE} に <!--design-flow:static--> の写しが無い")
    return f'<div class="df-page" data-design-flow data-design-flow-rendered="ja">{m.group(1)}</div>'


def _embed(d):
    rows = "\n".join(f'<tr><td>{v["name"]}</td><td>{v["point"]}</td></tr>' for v in d["views"])
    care = "\n".join(f"<li>{c}</li>" for c in d["care"]["items"])
    r = d["response"]
    return f'''<!--FIGURE:{d["figure"]}-->

<p class="reader-lead"><span class="reader-lead__label">問い</span>{d["question"]}</p>

<p class="reader-lead"><span class="reader-lead__label">今の答え</span>{d["answer"]}図の番号の箱から、それぞれの見方の章に移れます。</p>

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

<p class="sm-to-summary">このページの要点を、図をつないでまとめた<a href="{d["summary"]}">まとめのページ</a>もあります（スライドとしても見られます）。</p>
'''


def _page(d, files):
    ex = d["explain"]
    out = ['<div class="sm-bar"><button type="button" class="sm-start" data-sm-start>スライドで見る</button>'
           f'<a class="sm-explain" href="{ex}">解説のページへ</a></div>', "",
           '<div class="sm-deck" data-sm-deck>', ""]
    out += [f'<section class="sm-slide glow-card" aria-label="問いと今の答え">'
            f'<p class="sm-label">問い</p><p class="sm-q">{d["question"]}</p>'
            f'<p class="sm-label">今の答え</p><p class="sm-a">{d["answer"]}</p></section>', ""]
    # 三つの図を、全体 → かかる所 → 関係の順に、プレゼンのようにつなぐ
    for i, st in enumerate(d["story"], 1):
        body = _design_flow(files) if st["kind"] == "design-flow" else f'<!--FIGURE:{st["figure"]}-->'
        out += [f'<section class="sm-slide sm-slide--fig glow-card" aria-label="{st["title"]}">'
                f'<p class="sm-step">図 {i} / {len(d["story"])}</p><p class="sm-head">{st["title"]}</p>'
                f'<p class="sm-lead">{st["lead"]}</p>', "", body, "", "</section>", ""]
    care = "".join(f"<li>{c}</li>" for c in d["care"]["items"])
    out += [f'<section class="sm-slide glow-card" aria-label="{d["care"]["title"]}">'
            f'<p class="sm-head">{d["care"]["title"]}</p><ul class="sm-list">{care}</ul>'
            f'<p class="sm-label">読み違えやすいところ</p><p class="sm-line">{d["care"]["misread"]}</p></section>', ""]
    r = d["response"]
    links = "".join(f'<li><a href="{h}">{n}</a></li>' for h, n in r["links"])
    out += [f'<section class="sm-slide glow-card" aria-label="{r["title"]}">'
            f'<p class="sm-head">{r["title"]}</p><p class="sm-line">{r["lead"]}</p><ul class="sm-list">{links}</ul></section>', ""]
    m = d["more"]
    out += [f'<section class="sm-slide sm-slide--more glow-card" aria-label="{m["title"]}">'
            f'<p class="sm-head">{m["title"]}</p><p class="sm-line">{m["lead"]}</p>'
            f'<a class="sm-card-link" href="{ex}"><span class="sm-card-link__label">{m["label"]}</span>'
            f'<span class="sm-card-link__go">解説のページを開く →</span></a></section>', ""]
    out += ["</div>", ""]
    return "\n".join(out)


def expand(md):
    files = []

    def rep(m):
        p, d = _data(m.group(1))
        files.append(p)
        return _page(d, files) if m.group(2) == "page" else _embed(d)

    return MARK_RE.sub(rep, md), files
