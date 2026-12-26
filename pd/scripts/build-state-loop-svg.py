#!/usr/bin/env python3
"""概念ページ「状態の輪とは」の図（pd/assets/img/concept-state-loop-*.svg）を作る。

    python3 pd/scripts/build-state-loop-svg.py

全体の図のもとは pd/knowledge/research/class-model/state_whole.json。色で良し悪しを付けない（守りも白い箱）。"""
import json
import re
import sys
from pathlib import Path

PD = Path(__file__).resolve().parents[1]
MODEL = PD / "knowledge/research/class-model"
OUT = PD / "assets/img"
INK, MID, MUTE, GOLD, NAVY = "#0f172a", "#334155", "#94a3b8", "#8a7040", "#2e3a6e"
FONT = "Hiragino Kaku Gothic ProN, Noto Sans JP, Meiryo, sans-serif"


def box(x, y, s, w=150, h=60):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" fill="#ffffff" stroke="{INK}" stroke-width="2"/>'
            f'<text x="{x + w / 2:g}" y="{y + h / 2 + 7:g}" text-anchor="middle" font-size="20" font-weight="700" fill="{INK}">{s}</text>')


def arrow(d, col=MID, dash=False):
    dashes = ' stroke-dasharray="7 5"' if dash else ""
    return f'<path d="{d}" fill="none" stroke="{col}" stroke-width="2.6"{dashes} marker-end="url(#M{col[1:]})"/>'


def label(x, y, lines, anchor="start", col=MID):
    return "".join(f'<text x="{x}" y="{y + i * 20}" text-anchor="{anchor}" font-size="17" fill="{col}">{l}</text>' for i, l in enumerate(lines))


def write(name, w, h, title, body):
    pid = "sl-" + name                                   # 一ページに何枚も埋めるので、印の id を図ごとに分ける
    cols = sorted(set(re.findall(r"url\(#M([0-9a-f]{6})\)", body)))
    defs = "".join(f'<marker id="{pid}-{c}" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#{c}"/></marker>' for c in cols)
    body = re.sub(r"url\(#M([0-9a-f]{6})\)", rf"url(#{pid}-\1)", body)
    (OUT / f"concept-state-loop-{name}.svg").write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-label="{title}" font-family="{FONT}"><defs>{defs}</defs>{body}</svg>\n', encoding="utf-8")


def five():
    p = [arrow("M172,56 H384"), label(278, 44, ["ずれが届く"], "middle"),
         arrow("M400,102 L336,166"), label(352, 128, ["支えがある"], "end"),
         arrow("M442,102 V296"), label(434, 192, ["支えが", "足りない"], "end"),
         arrow("M508,298 V104"), label(518, 206, ["ほどける"]),
         arrow("M336,234 L400,296"), label(356, 284, ["圧が強い"], "end"),
         arrow("M224,234 L160,296"), label(206, 282, ["少しずつ", "落ちる"]),
         arrow("M94,298 V104"), label(104, 196, ["ふつうに", "なる"]),
         box(20, 40, "回っている"), box(390, 40, "揺れている"), box(205, 170, "抱えている"), box(390, 300, "守っている"), box(20, 300, "変わっている")]
    write("five", 600, 380, "五つの状態と、その間の道", "".join(p))


def melos():
    """『走れメロス』のメロスが通った道だけを、five() と同じ置き方で描く。"""
    p = [arrow("M172,56 H384"), label(278, 26, ["① 橋が流され、", "山賊に遭う"], "middle"),
         arrow("M400,102 L336,166"), label(352, 118, ["④ 待つ友を", "思う"], "end"),
         arrow("M442,102 V296"), label(434, 192, ["② 力", "尽きる"], "end"),
         arrow("M508,298 V104"), label(518, 196, ["③ 水を", "一口飲む"]),
         arrow("M224,234 L160,296"), label(206, 270, ["⑤ 信じられて", "いるから走る"]),
         box(20, 40, "回っている"), box(390, 40, "揺れている"), box(205, 170, "抱えている"), box(390, 300, "守っている"), box(20, 300, "変わっている")]
    write("melos", 600, 380, "メロスが通った道", "".join(p))


def case():
    """一つの事例の動き：箱が、その時の現状。矢印が、次のコマまでに変わったもの（ページ psyche-asis-loop）。"""
    def frame(x, y, state, *scenes):
        h = 44 + 26 * len(scenes)
        return box(x, y, "", 160, h) + "".join(label(x + 80, y + 30 + k * 26, [f'<tspan font-weight="700" fill="{INK}">{c}</tspan>'], "middle") for k, c in enumerate(scenes)) + label(x + 80, y + h - 14, [state], "middle", GOLD)
    p = [arrow("M182,65 H414"), label(298, 53, ["① 圧がかかる"], "middle"),
         arrow("M424,120 L362,196"), label(372, 140, ["④ 信じる友が", "支えになる"], "end"),
         arrow("M476,120 V348"), label(466, 300, ["② 圧が耐性", "を超える"], "end"),
         arrow("M546,350 V122"), label(556, 230, ["③ 耐性が", "戻る"]),
         arrow("M240,272 L172,348"), label(188, 290, ["⑤ 守るものが", "変わる"], "end"),
         frame(20, 30, "回っている", "歌って歩く"), frame(418, 20, "揺れている", "橋の前で泣く", "夢から覚める"), frame(219, 200, "抱えている", "つらいまま走る"),
         frame(418, 352, "守っている", "投げ出す"), frame(20, 352, "変わっている", "友に打ち明ける")]
    write("case", 640, 440, "一つの事例の動き", "".join(p))


def between():
    y = {"揺れている": 70, "抱えている": 185, "守っている": 300}
    p = []
    for x, who in ((10, "いま揺れている人"), (390, "そばにいる人")):
        p.append(f'<rect x="{x}" y="10" width="200" height="370" rx="22" fill="none" stroke="{MUTE}" stroke-width="2"/>' + label(x + 100, 46, [who], "middle", INK))
        left = x < 300
        bx = x + 40 if left else x + 10
        edge, bend = (bx, bx - 34) if left else (bx + 150, bx + 184)
        p += [arrow(f"M{bx + 75},130 V181"), arrow(f"M{edge},104 C{bend},120 {bend},310 {edge + (-3 if left else 3)},330")]
        p += [box(bx, yy, s) for s, yy in y.items()]
    p += [arrow("M204,100 H396", INK, True), label(300, 88, ["揺れが移る"], "middle", INK),
          arrow("M396,215 H204", NAVY), label(300, 203, ["支えになる"], "middle", NAVY),
          arrow("M396,330 H204", GOLD), label(300, 318, ["圧になる"], "middle", GOLD)]
    write("between", 600, 392, "二人の状態が、互いを動かす", "".join(p))


def whole():
    sys.path.insert(0, str(MODEL))
    import state_whole as sw
    svg = re.search(r"<svg.*</svg>", sw.diagram(json.loads((MODEL / "state_whole.json").read_text(encoding="utf-8"))), re.S).group(0)
    body = re.sub(r"^<svg[^>]*>|<defs>.*?</defs>|</svg>$", "", svg, flags=re.S).replace("'", '"')
    for a, b in {sw.BLUE: NAVY, sw.RED: GOLD, "#fbeeea": "#ffffff", "#e9f4e4": "#ffffff", "#fff8e0": "#ffffff", "#eef4fb": "#ffffff"}.items():
        body = body.replace(a, b)
    body = re.sub(r'<path [^>]*>', lambda m: m.group(0).replace("url(#b)", "url(#M" + re.search(r'stroke="#([0-9a-f]{6})"', m.group(0)).group(1) + ")"), body)
    write("whole", sw.W, sw.H, "場と遅い層に包まれた、五つの状態の全体の図", body)


if __name__ == "__main__":
    five()
    melos()
    case()
    between()
    whole()
    print("concept-state-loop-five・melos・case・between・whole を書いた")
