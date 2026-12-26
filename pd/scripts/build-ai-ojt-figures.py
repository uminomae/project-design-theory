#!/usr/bin/env python3
"""ノート「AI に OJT」の 1・2 章の図を、JSON から描く。

  python3 -I pd/scripts/build-ai-ojt-figures.py          描き直す（build-reader-lp.py が組み立ての頭で呼ぶ）
  python3 -I pd/scripts/build-ai-ojt-figures.py --check  今の SVG と食い違えば 1

正本：pd/knowledge/research/ai-ojt/figures.json。図の字・数を直すときは JSON を直す。
色は pd/src/styles/tokens.css の値だけを使う。スマートフォンの幅で読めるように、幅 640 で字は 21 以上にする。
"""
import json
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
INK, MID, MUTE, NAVY, CORAL, WHITE = "#0f172a", "#334155", "#94a3b8", "#2e3a6e", "#b04050", "#ffffff"
FONT = "Hiragino Kaku Gothic ProN, Noto Sans JP, Meiryo, sans-serif"


def text(x, y, s, size=22, fill=INK, bold=False, anchor="middle"):
    w = ' font-weight="700"' if bold else ""
    return f'<text x="{x:g}" y="{y:g}" font-size="{size}" fill="{fill}" text-anchor="{anchor}"{w}>{s}</text>'


def line(x1, y1, x2, y2, stroke=MUTE, width=1.5):
    return f'<line x1="{x1:g}" y1="{y1:g}" x2="{x2:g}" y2="{y2:g}" stroke="{stroke}" stroke-width="{width}"/>'


def circle(x, y, r, fill, stroke, width=2.5):
    return f'<circle cx="{x:g}" cy="{y:g}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{width}"/>'


def svg(w, h, label, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" class="fig-compact fig-w30" viewBox="0 0 {w} {h}" font-family="{FONT}" '
            f'aria-label="{label}" role="img">\n' + "\n".join(body) + "\n</svg>\n")


def wells(d):
    """同じ形の二つの井戸と、共通に見た三つの所"""
    b = []

    def dip(r):  # 中心に近いほど深い
        return 118 / (1 + (r / 34) ** 2)
    for i, s in enumerate(d["sides"]):
        cx, top, col = 165 + 310 * i, 92, (NAVY, CORAL)[i]
        b.append(text(cx, 36, s["title"], 25, col, True))
        for r in (135, 100, 68, 40, 18):  # くぼみの等高線
            b.append(f'<ellipse cx="{cx}" cy="{top + dip(r):.1f}" rx="{r}" ry="{r * .24:.1f}" fill="none" stroke="{MUTE}" stroke-width="1.5"/>')
        for k in range(8):  # 中心へ落ちる線
            a = math.pi * (k + .5) / 4
            pts = " ".join(f"{cx + r * math.cos(a):.1f},{top + dip(r) + r * .24 * math.sin(a):.1f}" for r in range(135, 4, -9))
            b.append(f'<polyline points="{pts}" fill="none" stroke="{MUTE}" stroke-width="1"/>')
        b.append(circle(cx, top + dip(0) - 6, 15, col, WHITE, 2))
        b.append(text(cx, top + dip(0) + 42, s["center"], 23, INK, True))
        ox, oy = cx + 100 * math.cos(-.7), top + dip(100) + 24 * math.sin(-.7)
        b.append(circle(ox, oy, 8, WHITE, col))
        b.append(text(cx + 60, 72, s["around"], 21, MID))
    b.append(line(20, 285, 620, 285))
    b.append(text(320, 322, d["shared_title"], 23, INK, True))
    for k, t in enumerate(d["shared"]):
        b.append(text(320, 364 + 38 * k, t, 23, MID))
    names = "と".join(f"「{s['title']}」" for s in d["sides"])
    return svg(640, 464, f"{names}を、同じ形のくぼみとして並べた図。{d['shared_title']}：" + "、".join(d["shared"]) + "。", b)


def words(d):
    """言葉ごとに、1 万字あたりの回数が二つの日でどう動いたか"""
    x0, x1, y0, step = 185, 480, 130, 50
    rate = lambda n, side: n / d[side]["chars"] * 1e4
    px = lambda v: x0 + (x1 - x0) * v / d["axis_max"]
    end = y0 + step * (len(d["rows"]) - 1)
    b = [text(20, 32, d["unit"], 23, INK, True, "start"),
         circle(30, 66, 8, WHITE, MID), text(48, 74, d["from"]["label"], 21, MID, False, "start"),
         circle(200, 66, 9, MID, MID), text(218, 74, d["to"]["label"], 21, MID, False, "start")]
    for v in range(0, d["axis_max"] + 1, 6):
        b += [line(px(v), 100, px(v), end + 26, "#dbe2ea", 1), text(px(v), end + 54, str(v), 21, MID)]
    for i, r in enumerate(d["rows"]):
        y, f, t = y0 + step * i, rate(r["from"], "from"), rate(r["to"], "to")
        up = t / f > 1.1
        col = CORAL if up else MUTE
        b.append(f'<g><title>{r["word"]}：{f:.1f} 回 → {t:.1f} 回</title>')
        b += [text(x0 - 18, y + 8, r["word"], 22, INK, up, "end"), line(px(f), y, px(t), y, col, 3),
              circle(px(f), y, 8, WHITE, col), circle(px(t), y, 9, col, WHITE, 2)]
        b.append(text(628, y + 8, f"{f:.1f} → {t:.1f}", 21, INK if up else MID, up, "end"))
        b.append("</g>")
    label = "、".join(f"{r['word']} {rate(r['from'], 'from'):.1f} から {rate(r['to'], 'to'):.1f}" for r in d["rows"])
    return svg(640, end + 74, f"{d['unit']}。{d['from']['label']}から{d['to']['label']}へ。{label}。", b)


def main():
    data = json.loads((ROOT / "knowledge/research/ai-ojt/figures.json").read_text(encoding="utf-8"))
    bad = 0
    for key, draw in (("wells", wells), ("words", words)):
        p, new = ROOT / "assets/img" / data[key]["out"], draw(data[key])
        if p.exists() and p.read_text(encoding="utf-8") == new:
            print(f"SAME: {p.name}")
        elif "--check" in sys.argv:
            print(f"食い違う：{p.name}。python3 -I pd/scripts/build-ai-ojt-figures.py で描き直す")
            bad = 1
        else:
            p.write_text(new, encoding="utf-8")
            print(f"OK: {p.name}")
    return bad


if __name__ == "__main__":
    sys.exit(main())
