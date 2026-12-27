#!/usr/bin/env python3
"""「プロジェクトのデザインパターン：ステート」の図を二枚描く。

  python3 -I pd/scripts/build-project-pattern-state-svg.py          描き直す
  python3 -I pd/scripts/build-project-pattern-state-svg.py --check  今の SVG と食い違えば 1

正本：pd/knowledge/research/project-pattern-state/READER-project-pattern-state.md。場面と状態（SCENES）は、正本のメロスの表と
同じ語にする。どちらかを直したら、もう片方も直す。色で状態の良し悪しを付けない。幅 640 で字は 19 以上。
"""
import sys
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / "assets/img"
INK, MID, MUTE, GOLD, NAVY, WHITE = "#0f172a", "#334155", "#94a3b8", "#8a7040", "#2e3a6e", "#ffffff"
FONT = "Hiragino Kaku Gothic ProN, Noto Sans JP, Meiryo, sans-serif"
STATES = ["いつも通り", "揺れている", "守っている", "抱えている", "変わっている"]
SCENES = [("朝の道", 0), ("川の前", 1), ("峠の下", 2), ("夢のあと", 1), ("夕日の中", 3), ("刑場", 4)]


def text(x, y, s, size=20, fill=INK, bold=False, anchor="middle"):
    w = ' font-weight="700"' if bold else ""
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" text-anchor="{anchor}"{w}>{s}</text>'


def rect(x, y, w, h, stroke=NAVY, width=2, dash=""):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="{WHITE}" stroke="{stroke}" stroke-width="{width}"{d}/>'


def path(d, stroke=MID, width=2.5, dash="", arrow=""):
    e = (f' stroke-dasharray="{dash}"' if dash else "") + (f' marker-end="url(#{arrow})"' if arrow else "")
    return f'<path d="{d}" fill="none" stroke="{stroke}" stroke-width="{width}"{e}/>'


def svg(name, w, h, label, body):
    mark = (f'<defs><marker id="pps-{name}" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">'
            f'<path d="M0,0 L10,5 L0,10 z" fill="{MID}"/></marker></defs>')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="{FONT}" role="img" aria-label="{label}">\n{mark}\n'
            f'<rect width="{w}" height="{h}" fill="{WHITE}"/>\n' + "\n".join(body) + "\n</svg>\n")


def idea():
    """人は同じまま、枠に入る状態が入れ替わり、同じ問いへの応じ方が変わる"""
    b = [text(320, 32, "同じ問い「間に合うか」", 22, INK, True), path("M320,44 V80", arrow="pps-idea"),
         rect(170, 86, 300, 134, NAVY, 2.5), text(320, 120, "メロス（人は同じ）", 22, NAVY, True),
         rect(200, 140, 240, 58, GOLD, 2, "7 5"), text(320, 176, "いまの状態", 20, GOLD)]
    cards = [(110, "いつも通り", ["「ゆっくり", "歩こう」"]), (320, "守っている", ["「おくれて", "行くだろう」"]), (530, "抱えている", ["「まだ陽は", "沈まぬ」"])]
    for x, state, words in cards:
        b.append(path(f"M320,200 C320,250 {x},240 {x},282", GOLD, 2, "7 5"))
        b.append(rect(x - 95, 284, 190, 128, INK))
        b.append(text(x, 318, state, 21, INK, True))
        b += [text(x, 354 + 30 * i, s, 20, MID) for i, s in enumerate(words)]
    b.append(text(320, 448, "枠に入るのは、このどれか（ほかの状態もある）", 19, MID))
    return svg("idea", 640, 470, "人と、いまの状態を分ける", b)


def melos():
    """日は沈む一方なのに、応じ方は一度戻る"""
    xs = [175 + 83 * i for i in range(6)]
    ys = [205 + 55 * i for i in range(5)]
    b = [text(12, 34, "日", 20, GOLD, True, "start"), path("M140,128 H632", GOLD, 2)]
    for i, x in enumerate(xs):
        b.append(f'<circle cx="{x}" cy="{26 + 19 * i}" r="13" fill="{WHITE}" stroke="{GOLD}" stroke-width="2.5"/>')
    b.append(text(12, 134, "地平線", 19, GOLD, False, "start"))
    for y, s in zip(ys, STATES):
        b += [text(12, y + 7, s, 20, INK, True, "start"), path(f"M140,{y} H632", MUTE, 1, "3 5")]
    pts = [(x, ys[k]) for x, (_, k) in zip(xs, SCENES)]
    for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
        n = ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5
        ux, uy = (x2 - x1) / n, (y2 - y1) / n
        b.append(path(f"M{x1 + ux * 12:.0f},{y1 + uy * 12:.0f} L{x2 - ux * 14:.0f},{y2 - uy * 14:.0f}", arrow="pps-melos"))
    b += [f'<circle cx="{x}" cy="{y}" r="10" fill="{NAVY}"/>' for x, y in pts]
    b += [text(x, 474, s, 19, MID) for x, (s, _) in zip(xs, SCENES)]
    return svg("melos", 640, 500, "日は沈む一方で、応じ方は一度戻る", b)


if __name__ == "__main__":
    bad = []
    for name, draw in (("idea", idea), ("melos", melos)):
        f, s = OUT / f"project-pattern-state-{name}.svg", draw()
        if "--check" in sys.argv:
            if not f.exists() or f.read_text(encoding="utf-8") != s:
                bad.append(f.name)
        else:
            f.write_text(s, encoding="utf-8")
    if bad:
        print("正本と食い違う：" + "・".join(bad))
        sys.exit(1)
    print("ステートの図は合っている" if "--check" in sys.argv else "ステートの図を二枚書いた")
