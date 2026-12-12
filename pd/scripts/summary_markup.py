"""読み物のまとめを、正本の JSON から組む（2026-12-12・心の現状分析手法から）。

- 正本：knowledge/research/<page>/<page>-summary.json（ここだけを直す）
- 印 <!--SUMMARY:<page>:page--> ：まとめのページの本文。一枚ずつのカード（section.sm-slide）を縦に並べ、
  src/summary-slides.js が「スライドで見る」で一枚ずつ画面いっぱいに出す。中ほどは story の図を
  フローの上の位置 → 見方どうしの関係 の順につなぎ、終わりに解説へのリンクカード（more）を置く。
  部品は読み物の共通のもの（reader-lead・glow-card・reader-linkcard・図の拡大の fig-zoom と fig-zoom-modal）を使う。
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
    """対処のリンク。リンク先の本文から切り出した抜粋（excerpt）を、リンクの後に添える"""
    return "".join(f'<li><a href="{l["href"]}">{l["name"]}</a><br>{l["excerpt"]}</li>' for l in d["response"]["links"])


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

<p>{r["title"]}（<a href="#{r["anchor"]}">関連リンクの章</a>）。{r["lead"]}</p>
<ul>
{_links(d)}
</ul>

</details>

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="{d["summary"]}">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">心の現状分析手法（まとめ）</span><span class="reader-linkcard__sub">このページの要点を、図をつないで一枚ずつにまとめたページ。スライドとしても見られます</span></span>
</a>
</div>
'''


def _lead(label, text, head=None):
    """リード（.reader-lead）。head は大きな一行（.reader-lead__question）。箇条は .reader-lead__list"""
    h = f'<span class="reader-lead__question">{head}</span>' if head else ""
    tag = "div" if "<ul" in text else "p"
    return f'<{tag} class="reader-lead"><span class="reader-lead__label">{label}</span>{h}{text}</{tag}>'


def _page(d):
    """部品は読み物の共通のもの（reader-lead・glow-card・reader-linkcard・fig-zoom）を使い、見せ方だけを summary-slides が足す"""
    ex = d["explain"]
    out = ['<div class="sm-bar"><button type="button" class="fig-zoom" data-sm-start>スライドで見る</button></div>', "",
           '<div class="sm-deck" data-sm-deck>', ""]
    out += [f'<section class="sm-slide glow-card" aria-label="問いと今の答え">'
            + _lead("問い", "", d["question"]) + _lead("今の答え", d["answer"]) + "</section>", ""]
    # 図を、全体の中の位置 → 見方どうしの関係 の順に、プレゼンのようにつなぐ
    for i, st in enumerate(d["story"], 1):
        out += [f'<section class="sm-slide sm-slide--fig glow-card" aria-label="{st["title"]}">'
                + _lead(f'図 {i} / {len(d["story"])}', st["lead"], st["title"]),
                "", f'<!--FIGURE:{st["figure"]}-->', "", "</section>", ""]
    care = "".join(f"<li>{c}</li>" for c in d["care"]["items"])
    out += [f'<section class="sm-slide glow-card" aria-label="{d["care"]["title"]}">'
            + _lead("注意", f'<ul class="reader-lead__list">{care}</ul>', d["care"]["title"]) + _lead("読み違えやすいところ", d["care"]["misread"]) + "</section>", ""]
    r = d["response"]
    out += [f'<section class="sm-slide glow-card" aria-label="{r["title"]}">'
            + _lead("対処", f'{r["lead"]}<ul class="reader-lead__list">{_links(d)}</ul>', r["title"]) + "</section>", ""]
    m = d["more"]
    out += [f'<section class="sm-slide glow-card" aria-label="{m["title"]}">' + _lead("解説", m["lead"], m["title"])
            + f'<div class="reader-linkcards"><a class="reader-linkcard glow-link" href="{ex}">'
            f'<span class="reader-linkcard__body"><span class="reader-linkcard__title">{m["label"]}</span>'
            f'<span class="reader-linkcard__url">{m["url"]}</span></span></a></div></section>', ""]
    out += ["</div>", ""]
    return "\n".join(out)


def expand(md):
    files = []

    def rep(m):
        p, d = _data(m.group(1))
        files.append(p)
        return _page(d) if m.group(2) == "page" else _embed(d)

    return MARK_RE.sub(rep, md), files
