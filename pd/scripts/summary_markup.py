"""読み物のまとめを、正本の JSON から組む（2026-12-12・心の現状分析手法から）。

- 正本：knowledge/research/<page>/<page>.json（解説のページの側に置く。まとめはそれを借りる）
- 印 <!--SUMMARY:<page>:page--> ：まとめのページの本文。一枚ずつのカード（section.sm-slide）を縦に並べる
  （スライドで一枚ずつ見せる切り替えは、ページを送るのと変わらないので置かない）。中ほどは story の図を
  見方どうしの関係 → フローの上の位置 の順につなぐ。table があれば、after の図の次に表の一枚（表の中身は別の JSON を JS が描く）と解説の章へのリンクを置く。冒頭の一枚に、何のページかと詳しくは解説のページにあることの短い文と解説へのリンクカード（more）を置く。
  部品は読み物の共通のもの（reader-lead・glow-card・reader-linkcard・図の拡大の fig-zoom と fig-zoom-modal）を使う。
- 印 <!--SUMMARY:<page>:embed--> ：解説のページの冒頭。図（説明と章へのリンクは図の中）・要点の畳み（着眼点・注意・対処）を、
  同じ JSON から組む。解説のページに同じ中身を手で書かない。対処は、解説の章の一文目の抜粋と章へのリンクだけ（リンクと抜粋は章が正本）。まとめには置かない。
- 印 <!--SUMMARY:<page>:card--> ：解説のページの巻末の関連リンクに置く、まとめへのリンクカード。
- 図は concept-figures.json の一件を <!--FIGURE:id--> で指し、concept_pages_markup が差し込む（この関数はその前に呼ぶ）。
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MARK_RE = re.compile(r"<!--SUMMARY:([a-z0-9-]+):(page|embed|card)-->")


def _data(page):
    p = ROOT / f"knowledge/research/{page}/{page}.json"
    return p, json.loads(p.read_text(encoding="utf-8"))


def _card(d):
    """まとめへのリンクカード。解説のページの巻末の関連リンクに置く（2026-12-13）"""
    return f'''<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="{d["summary"]}">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">心の現状分析手法（まとめ）</span><span class="reader-linkcard__sub">このページの内容をコンパクトにまとめたもの</span></span>
</a>
</div>'''


def _embed(d):
    # 解説のページの冒頭は、問い・今の答えを置かない（図と要点の畳みで足りる・2026-12-13）。まとめのページは問い・今の答えのまま
    rows = "\n".join(f'<tr><td>{v["name"]}</td><td>{v["point"]}</td></tr>' for v in d["views"])
    care = "\n".join(f"<li>{c}</li>" for c in d["care"]["items"])
    r = d["response"]
    return f'''<!--FIGURE:{d["figure"]}-->

<details><summary>要点 — {"・".join(v["name"] for v in d["views"])}・注意・対処</summary>

<div class="tablefit cols-2">
<table>
<thead><tr><th>見方</th><th>着眼点</th></tr></thead>
<tbody>
{rows}
</tbody>
</table>
</div>

<p><strong>{d["care"]["title"]}</strong></p>
<ul>
{care}
</ul>

<p><strong>{r["title"]}</strong></p>
<p>{r["lead"]}<a href="#{r["anchor"]}">対処の章</a>で、役に立つページを紹介します。</p>

</details>

'''


def _lead(label, text, head=None):
    """リード（.reader-lead）。head は大きな一行（.reader-lead__question）。箇条は .reader-lead__list"""
    lb = f'<span class="reader-lead__label">{label}</span>' if label else ""
    h = f'<span class="reader-lead__question">{head}</span>' if head else ""
    tag = "div" if "<ul" in text else "p"
    return f'<{tag} class="reader-lead">{lb}{h}{text}</{tag}>'


def _table(t, ex):
    """図のあとに置く表の一枚（2026-12-19・心の現状分析手法のエニアグラムの 81 升）。
    表の中身は data-ennea-grid の JSON（src/content/enneagram-81.json）を src/enneagram-grid.js が描く。解説のページと同じ正本で、ここに写さない。
    表のあとに、解説の当たる章へのリンクカードを一つ置く"""
    k = t["link"]
    return (f'<section class="sm-slide glow-card" id="{t["id"]}" aria-label="{t["title"]}">'
            + _lead(t["label"], t["lead"], t["title"]) + "\n\n"
            + f'<div class="ennea-grid" data-ennea-grid="{t["grid"]}"><noscript><p><a href="{t["fallback"]}">'
            f'81 升の表は、エニアグラムとはのページにもあります。</a></p></noscript></div>\n\n'
            f'<div class="reader-linkcards"><a class="reader-linkcard glow-link" href="{ex}#{k["anchor"]}">'
            f'<span class="reader-linkcard__body"><span class="reader-linkcard__title">{k["label"]}</span>'
            f'<span class="reader-linkcard__sub">{k["sub"]}</span>'
            f'<span class="reader-linkcard__url">{k["url"]}</span></span></a></div>\n</section>')


def _page(d):
    """部品は読み物の共通のもの（reader-lead・glow-card・reader-linkcard・fig-zoom）を使い、並べ方だけを summary-slides.css が足す"""
    ex = d["explain"]
    out = ['<div class="sm-deck">', ""]
    # 冒頭の一枚：札と見出しは置かず、何のページかと詳しくは解説のページにあることを短く示し、解説へのリンクカードを置く（more。2026-12-13）
    m = d["more"]
    out += [f'<section class="sm-slide glow-card" aria-label="{m["aria"]}">' + _lead(None, m["lead"])
            + f'<div class="reader-linkcards"><a class="reader-linkcard glow-link" href="{ex}">'
            f'<span class="reader-linkcard__body"><span class="reader-linkcard__title">{m["label"]}</span>'
            f'<span class="reader-linkcard__url">{m["url"]}</span></span></a></div></section>', ""]
    # 問い・今の答えの一枚は置かない（解説のページの概要と同じく、図から入る・2026-12-13）
    # 図を、見方どうしの関係 → フローの上の位置 の順に、プレゼンのようにつなぐ（story の順）
    for i, st in enumerate(d["story"], 1):
        out += [f'<section class="sm-slide sm-slide--fig glow-card" aria-label="{st["title"]}">'
                + _lead(f'図 {i} / {len(d["story"])}', st["lead"], st["title"]),
                "", f'<!--FIGURE:{st["figure"]}-->', "", "</section>", ""]
        t = d.get("table")
        if t and t["after"] == st["figure"]:
            out += [_table(t, ex), ""]
    care = "".join(f"<li>{c}</li>" for c in d["care"]["items"])
    out += [f'<section class="sm-slide glow-card" aria-label="{d["care"]["title"]}">'
            + _lead("注意", f'<ul class="reader-lead__list">{care}</ul>', d["care"]["title"]) + "</section>", ""]
    out += ["</div>", ""]
    return "\n".join(out)


def expand(md):
    files = []

    def rep(m):
        p, d = _data(m.group(1))
        files.append(p)
        return {"page": _page, "embed": _embed, "card": _card}[m.group(2)](d)

    return MARK_RE.sub(rep, md), files
