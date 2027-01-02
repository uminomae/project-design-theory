#!/usr/bin/env python3
"""概念ページ「心の状態遷移」の図（pd/assets/img/concept-state-loop-*.svg）を作る。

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

# 英語版の図（-en.svg）の字。日本語の一行を英語の一行に当てる。字を直すときは、両方を直す（訳は Claude・2026-12-29）
EN = {
    "いつも通り": "As usual", "揺れている": "Shaken", "抱えている": "Holding", "守っている": "Protecting", "変わっている": "Changing",
    # five（字の置き場が狭いので、一行を短くする）
    "圧が迫る": "pressure presses close", "支えがある": "there is support", "圧が耐性": "beyond", "を超える": "tolerance",
    "ほどける": "comes undone", "圧が強まる": "pressure grows", "囚われがゆるむ": "the grip loosens",
    "状態の名前と、その間の道": "The names of the states, and the paths between them",
    # between
    "いま揺れている人": "Person shaken now", "そばにいる人": "Person nearby", "揺れが移る": "shaking passes", "支えになる": "becomes support",
    "圧になる": "becomes pressure", "二人の状態が、互いを動かす": "The states of two people move each other",
    # whole
    "場　人・関係・環境・仕事": "The field: people, relations, environment, work", "気づいている": "noticed", "気づいていない": "not noticed",
    "恐れが止め、欠けが引く": "fear holds back, lack pulls", "変わるほうへ": "toward changing", "守るほうへ": "toward protecting",
    "小さいずれは、": "a small gap is corrected", "気づかずに直す": "without being noticed", "大きいずれが、": "a large gap", "門を越えて届く": "crosses the gate",
    "引かれて、": "drawn, goes", "自分から行く": "willingly", "笑って、": "laughing,", "気づかないまま、": "protecting", "守る": "without noticing",
    "圧が強いと、固まる": "hardens under strong pressure", "はがれる・": "peels off,", "支えが": "not enough", "足りない": "support",
    "圧が耐性を": "pressure goes", "超える": "beyond tolerance", "少しずつ落ちる": "falls little by little", "（いつかは": "(when cannot", "決められない）": "be decided)",
    "気づくと、もう落ちている": "on noticing, has already fallen", "それが、ふつうになる": "that becomes ordinary", "次のものが見えて、また揺れる": "sees the next thing, and is shaken again",
    "強い圧で、": "under strong pressure,", "手前に戻る": "goes back a step",
    "場から：圧、支え、知らせ。　場へ：したことが戻り、次のずれになる。": "From the field: pressure, support, news.  To the field: what was done goes back, and becomes the next gap.",
    "遅い層　育ち・守っている穴・残してきたもの・耐性": "The slow layer: upbringing, the hole being protected, what has been left behind, tolerance",
    "年の単位で、ゆっくり動く。上の輪が何度も回るうちに、少しずつ変わる。": "It moves slowly, over years. As the ring above turns many times, it changes little by little.",
    "何が脅威に見え、どう守るかを決める": "decides what looks like a threat, and how to protect", "輪が回るうちに、変わる": "changes as the ring turns",
    "場と遅い層に包まれた、五つの状態の全体の図": "The whole: five states, wrapped in the field and the slow layer",
}


def english(svg, name):
    if name == "five":
        svg = svg.replace(">守りが<", ">comes<").replace(">ほどける<", ">undone<")
        svg = re.sub(r">圧が耐性<(/\w+><\w+[^>]*)>に収まる<", r">within<\1>tolerance<", svg)
        svg = re.sub(r'x="434"([^>]*)font-size="17"', r'x="440"\1font-size="16"', svg)  # 英語の字が箱に触れないように
    svg = re.sub(r">([^<>]*[ぁ-んァ-ヶ一-龠][^<>]*)<", lambda m: ">" + EN[m.group(1)] + "<", svg)
    svg = re.sub(r'aria-label="([^"]*)"', lambda m: f'aria-label="{EN[m.group(1)]}"', svg)
    return svg.replace('id="sl-', 'id="sle-').replace("url(#sl-", "url(#sle-")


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
    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-label="{title}" font-family="{FONT}"><defs>{defs}</defs>{body}</svg>\n')
    (OUT / f"concept-state-loop-{name}.svg").write_text(svg, encoding="utf-8")
    (OUT / f"concept-state-loop-{name}-en.svg").write_text(english(svg, name), encoding="utf-8")


def five():
    """囚われがゆるむ動き（変わっている）は、箱でなく太い矢印で描く"""
    p = [arrow("M172,56 H384"), label(278, 44, ["圧が迫る"], "middle"),
         arrow("M400,102 L336,166"), label(352, 120, ["圧が耐性", "に収まる"], "end"),
         arrow("M442,102 V296"), label(434, 192, ["圧が耐性", "を超える"], "end"),
         arrow("M508,298 V104"), label(518, 200, ["守りが", "ほどける"]),
         arrow("M330,234 L396,296"), label(350, 284, ["圧が強まる"], "end"),
         f'<path d="M236,166 L148,108" fill="none" stroke="{NAVY}" stroke-width="6" stroke-dasharray="12 6" marker-end="url(#M{NAVY[1:]})"/>',
         f'<text x="176" y="164" text-anchor="end" font-size="20" font-weight="700" fill="{NAVY}">変わっている</text>', label(176, 188, ["囚われがゆるむ"], "end", NAVY),
         box(20, 40, "いつも通り"), box(390, 40, "揺れている"), box(205, 170, "抱えている"), box(390, 300, "守っている")]
    write("five", 600, 372, "状態の名前と、その間の道", "".join(p))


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
    body = body.replace("回っている", "いつも通り")
    write("whole", sw.W, sw.H, "場と遅い層に包まれた、五つの状態の全体の図", body)


if __name__ == "__main__":
    five()
    between()
    whole()
    print("concept-state-loop-five・between・whole（英語は -en）を書いた")
