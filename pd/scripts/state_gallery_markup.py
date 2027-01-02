"""雛形の印 <!--STATE-GALLERY--> を、作品のカードの一覧に替える（2027-01-02・#304）。
正本は knowledge/research/state-figure/gallery/<id>.json（一作一ファイル）。並びは ORDER。図の値だけを content/state-gallery/<id>.json に写し、
ページの JS（src/reader-state-gallery.js）が、カードが画面に近づいたときに読んで描く。題・範囲・参照は、JS なしで読めるよう HTML に置く。
"""
import html
import json
from pathlib import Path

MARK = "<!--STATE-GALLERY-->"
ROOT = Path(__file__).resolve().parents[1]
DIR = ROOT / "knowledge/research/state-figure/gallery"
OUT = ROOT / "content/state-gallery"
ORDER = ["slamdunk", "dokidoki-precure", "kiminitodoke", "aquarion", "bocchi", "kimetsu"]


def load():
    """正本を並びの順に読む。並びと実物の食い違いは、ここで止める"""
    there = {f.stem for f in DIR.glob("*.json")}
    if there != set(ORDER):
        raise SystemExit(f"ERROR: ギャラリーの並び（ORDER）とファイルが合わない：{sorted(there ^ set(ORDER))}")
    works = []
    for name in ORDER:
        w = json.loads((DIR / f"{name}.json").read_text(encoding="utf-8"))
        works.append((name, w))
    return works


def paths():
    """日付の材料"""
    return [DIR / f"{n}.json" for n in ORDER]


def cases(w):
    """現実の場面の例（作った話）。図のどの場面に当たるかは、場面の名で示す。状態の名は、図を描くときに JS が足す"""
    e = html.escape
    if not w.get("例"):
        return ""
    scenes = w["読み"]["場面"]
    items = "".join(
        f'<li><p class="sg-at"><b>{e(x["場"])}</b>'
        + " → ".join(f'<span data-scene="{n}">{e(scenes[n - 1]["名"])}</span>' for n in x["場面"])
        + f'</p><p>{e(x["文"])}</p></li>' for x in w["例"])
    return f'<details class="sg-cases"><summary>現実の場面なら</summary><ul>{items}</ul></details>\n'


def card(name, w):
    e = html.escape
    d = w["読み"]
    film = w["映画化"]
    links = "".join(f'<li><a href="{e(r["url"])}" target="_blank" rel="noopener">{e(r["名"])}</a></li>' for r in w["参照"])
    return (f'<article class="sg-card" id="{name}" data-src="../content/state-gallery/{name}.json">\n'
            f'<header><h2>{e(w["作品"])}</h2><p class="sg-who">{e(d["人"])}</p><p class="sg-range">{e(w["範囲"])}の内容に触れます</p></header>\n'
            f'<div class="sg-fig"></div>\n'
            f'<p class="sg-states"></p>\n'
            f'{cases(w)}'
            f'<div class="sg-src"><b>参照</b><ul>{links}</ul></div>\n'
            f'<div class="sg-src"><b>映画化</b><ul><li><a href="{e(film["url"])}" target="_blank" rel="noopener">{e(film["名"])}</a></li></ul></div>\n'
            f'</article>')


def fill(page):
    if MARK not in page:
        return page
    works = load()
    OUT.mkdir(parents=True, exist_ok=True)
    for f in OUT.glob("*.json"):
        if f.stem not in ORDER:
            f.unlink()
    for name, w in works:
        (OUT / f"{name}.json").write_text(json.dumps(w["読み"], ensure_ascii=False, separators=(",", ":")) + "\n", encoding="utf-8")
    return page.replace(MARK, "\n".join(card(n, w) for n, w in works), 1)
