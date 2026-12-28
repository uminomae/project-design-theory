#!/usr/bin/env python3
"""心の現状分析手法の、五つの見方をデザインフローの骨格に重ねた図（SVG・日英）を作る。

  python3 -I pd/scripts/build-psyche-asis-views-svg.py          # 図を書き直す
  python3 -I pd/scripts/build-psyche-asis-views-svg.py --check  # 図が骨格・この script と食い違えば 1 で終わる（scripts/check.sh）

骨格（形・矢印・リンクでない文字）は pd/src/content/design-flow.json（正本は DESIGN-FLOW.md）から取る。
骨格が変わったら、この script を回し直す。重ねる物（見方の帯・番号・現状分析への太い矢印・狙いと対処）は下の表に書く。
図の件は concept-figures.json の psyche-asis-views（2026-12-12）。
読み方：処理はすべて自分の中で起きる。2・3・4 には抱持（わからなさに耐える）が要る。相手との関わりは環境の側に置く。見方は手順でなく、縦の帯がその見方のかかる所。対処は作業（構想する〜実行する）にかかる。
"""
import html
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src/content/design-flow.json"
OUT = {"ja": ROOT / "assets/img/concept-psyche-asis-views.svg",
       "en": ROOT / "assets/img/concept-psyche-asis-views-en.svg"}

BE, DO, VW, AC, INK = "#4a7bd0", "#c9692c", "#1f8a5b", "#b0367a", "#1f2937"
FONT = '"Noto Sans JP","Hiragino Sans","Yu Gothic",system-ui,sans-serif'

# 骨格の高さ：入力・処理・出力の三つの円の組の上と下
TOP = {"in": 172, "proc": 282, "out": 402}
BOTTOM = {"in": 258, "proc": 378, "out": 498}

# 見方の帯：番号・x・どこからどこまでかかるか
BANDS = [
    ("1", 352, "in", "proc"),    # 初期化する：基準に整え、入ってくる変化と処理をそこからのずれとして見る
    ("4", 376, "proc", "proc"),  # 要因に分ける：分析の芯
    ("3", 400, "proc", "out"),   # 照らし合わせる：処理から出力まで
    ("5", 424, "proc", "out"),   # 力動で見る：処理から出力まで
]

T = {
    "ja": {
        "title": "心の現状分析手法の五つの見方を、デザインフローの骨格に置いた図",
        "desc": ("自分の枠の中で、入力・処理・出力の頭・心・身体の円の右に、見方ごとの縦の帯が並ぶ。1 初期化するは入力から処理まで、"
                 "4 要因に分けるは処理、3 照らし合わせると 5 力動で見るは処理から出力までにかかる。2 溶け込むは、自分と外部・環境の境の、"
                 "入力の矢印の上にあり、相手は環境の側にいる。見方の帯から作業の箱の「現状を分析する」へ太い矢印が向かう。"
                 "構想する〜実行するを点線で囲み、その右に対処（対処の章）を添える。対処は出力の手前の、作業にかかる。"),
        "heading": "この図は、プロジェクトデザインのフローの上で、このページがどこに当たるかを示します",
        "self_note": "処理はすべて自分の中。相手との関わりは環境の側",
        "other": "相手",
        "page": "このページ",
        "resp": ["対処", "（対処の章）"],
        "legend": [
            ("1", "初期化する — 止観。見る側の心を基準の状態に整える"),
            ("2", "溶け込む — 自他の境を薄くする（相手を見るときだけ）"),
            ("3", "照らし合わせる — エニアグラム・自我の発達段階"),
            ("4", "要因に分ける — 穴・耐性（内）／圧（外）"),
            ("5", "力動で見る — 因子の組み合わせ"),
        ],
        "legend_note": ["自分の心を見るとき（自己分析）は、2 を外した四つ。"],
        "hold": ["抱持が要る", "わからなさに耐える"],
        "size": 11,
    },
    "en": {
        "title": "The five views of the method, placed on the skeleton of the design flow",
        "desc": ("Inside the Self frame, vertical bands stand to the right of the head-heart-body circles for input, processing and output. "
                 "1 initialize covers input to processing, 4 split into factors covers processing, and 3 match and 5 look at the dynamics cover processing to output. "
                 "2 merge sits on the input arrow at the border between the Self and the environment, where the other person is. "
                 "A thick arrow runs from the bands to Analyze in the work box. A dashed line around Envision to Execute is marked Responses "
                 "(related links): responses apply to the work, before the output."),
        "heading": "This figure shows where this page sits on the project design flow",
        "self_note": "All processing happens inside the Self; dealings with others belong to the environment",
        "other": "Other",
        "page": "This page",
        "resp": ["Responses", "(related links)"],
        "legend": [
            ("1", "Initialize — shikan; settle the observer's mind to a baseline"),
            ("2", "Merge — thin the self–other border (only for another person)"),
            ("3", "Match — Enneagram, developmental stages"),
            ("4", "Split into factors — holes, tolerance (inner) / pressure (outer)"),
            ("5", "Look at the dynamics — factors in combination"),
        ],
        "legend_note": ["To look at your own mind, use the four without 2."],
        "hold": ["Holding:", "bear not knowing"],
        "size": 10,
    },
}


BG_OP = 0.35  # 骨格（デザインフロー）の濃さ


def esc(s):
    return html.escape(str(s), quote=True)


def text(x, y, s, body, anchor="start", weight=None, fill=INK, op=None):
    out = []
    for i, line in enumerate(str(body).split("<br>")):
        attrs = [f'x="{x}"', f'y="{y + i * (s + 2)}"', f'font-size="{s}"', f'fill="{fill}"']
        if anchor != "start":
            attrs.append(f'text-anchor="{anchor}"')
        if weight:
            attrs.append(f'font-weight="{weight}"')
        if op is not None:
            attrs.append(f'opacity="{op}"')
        out.append(f"<text {' '.join(attrs)}>{esc(line)}</text>")
    return out


def badge(cx, cy, n, r=9):
    return [f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{VW}"/>',
            f'<text x="{cx}" y="{cy + 4}" font-size="11" font-weight="700" fill="#ffffff" text-anchor="middle">{n}</text>']


def build(lang):
    d = json.loads(SRC.read_text(encoding="utf-8"))
    t = T[lang]
    vb = d["viewBox"]
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{" ".join(map(str, vb))}" width="{vb[2]}" height="{vb[3]}" role="img" aria-labelledby="t d">',
         f'<title id="t">{esc(t["title"])}</title>',
         f'<desc id="d">{esc(t["desc"])}</desc>',
         f'<style>text{{font-family:{FONT}}}</style>',
         f'<rect width="{vb[2]}" height="{vb[3]}" fill="#ffffff"/>',
         '<defs>'
         f'<marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0L10,5L0,10z" fill="{DO}"/></marker>'
         f'<marker id="ahp" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="3.6" markerHeight="3.6" orient="auto"><path d="M0,0L10,5L0,10z" fill="{AC}"/></marker>'
         '</defs>']
    # 図の題：この図が何を示すか（図だけで分かるように、図の中に置く。pjdhiro 2026-12-12）
    o += text(18, 26, 14, t["heading"], weight=700, fill=INK)
    # 骨格は背景として薄く敷き、五つの見方を前に出す（pjdhiro 2026-12-12）
    o.append(f'<g opacity="{BG_OP}">')
    # 骨格の形
    for s in d["shapes"]:
        st = f'fill="{BE}" fill-opacity="0.07" stroke="{BE}" stroke-opacity="0.85" stroke-width="1.5"'
        if s["t"] == "circle":
            o.append(f'<circle cx="{s["cx"]}" cy="{s["cy"]}" r="{s["r"]}" {st}/>')
        else:
            o.append(f'<rect x="{s["x"]}" y="{s["y"]}" width="{s["w"]}" height="{s["h"]}" rx="{s.get("rx", 0)}" {st}/>')
    o.append("</g>")
    # 見方の帯（骨格の矢印より下に敷く）
    for n, x, a, b in BANDS:
        y0, y1 = TOP[a], BOTTOM[b]
        o.append(f'<rect x="{x - 7}" y="{y0}" width="14" height="{y1 - y0}" rx="7" fill="{VW}" fill-opacity="0.16" stroke="{VW}" stroke-width="1.2"/>')
        o += badge(x, y0 - 2, n)
    # 2 溶け込む：自分と環境の境の、入力の矢印の上
    o.append(f'<rect x="507" y="160" width="14" height="52" rx="7" fill="{VW}" fill-opacity="0.16" stroke="{VW}" stroke-width="1.2"/>')
    o += badge(514, 158, "2")
    # 作業の箱の中の段の位置は骨格から取る（骨格を動かしても、重ねた枠がずれない。2026-12-25）
    steps = [s["y"] for s in d["shapes"] if s["t"] == "rect" and s["x"] == 602]
    ya, yb, ye4 = steps[0], steps[1], steps[-1] + 32
    # 対処がかかる作業の段（構想する〜実行する）
    o.append(f'<rect x="598" y="{yb - 6}" width="104" height="{ye4 - yb + 8}" rx="8" fill="none" stroke="{VW}" stroke-width="1.6" stroke-dasharray="5 3"/>')
    # 骨格の矢印と文字（背景として薄く）
    o.append(f'<g opacity="{BG_OP}">')
    for a in d["arrows"]:
        o.append(f'<path d="{esc(a["d"])}" fill="none" stroke="{DO}" stroke-width="{a.get("w", 1.5)}" marker-end="url(#ah)"/>')
    # 骨格の文字（リンク・見本・Love の札は外す）
    for x in d["texts"]:
        if x.get("href") or x.get("role") == "sample" or x["ja"] in ("Love の場合＝", "＝サイトのページ（押すと開く）"):
            continue
        en = lang == "en"
        o += text(x.get("xEn", x["x"]) if en else x["x"], x["y"],
                  x.get("sEn", x.get("s", 11)) if en else x.get("s", 11),
                  x["en"] if en else x["ja"], x.get("a", "start"), x.get("w"), op=x.get("o"))
    o.append("</g>")
    # 自分の枠の読み方と、相手
    o += text(26, 78, 10, t["self_note"], fill=AC, weight=600)
    o += text(828, 214, 12 if lang == "ja" else 10, t["other"], "middle", 700, fill=VW)
    # 現状を分析する：囲みと太い矢印
    o.append(f'<rect x="599" y="{ya - 3}" width="102" height="38" rx="8" fill="none" stroke="{AC}" stroke-width="2.5"/>')
    o.append(f'<path d="M444 {ya + 16} H590" fill="none" stroke="{AC}" stroke-width="5" marker-end="url(#ahp)"/>')
    o += text(517, ya + 7, 11, t["page"], "middle", 700, fill=AC)
    # 対処：作業の段（点線の囲み）の右の、出力の手前に添える
    o.append(f'<path d="M703 {yb + 19} H724" stroke="{VW}" stroke-width="1.6" stroke-dasharray="3 2"/>')
    o += text(728, yb + 17, 10 if lang == "ja" else 9, "<br>".join(t["resp"]), weight=700, fill=VW)
    # 見方の凡例（自分の枠の下の空き）
    y = 528
    for n, body in t["legend"]:
        o += badge(36, y - 4, n, 8)
        o += text(50, y, t["size"], body)
        y += 17
    # 2・3・4 を括る：抱持（わからなさに耐える）が要る見方（2026-12-12）
    ys, ye = 528 + 17 - 13, 528 + 17 * 3 + 4
    o.append(f'<path d="M398 {ys} H404 V{ye} H398" fill="none" stroke="{AC}" stroke-width="1.6"/>')
    o += text(410, (ys + ye) // 2 - 3, 10, "<br>".join(t["hold"]), weight=700, fill=AC)
    for line in t["legend_note"]:
        o += text(26, y + 2, 10, line, fill=AC, weight=600)
        y += 14
    o.append("</svg>")
    return "\n".join(o) + "\n"


def main():
    bad = False
    for lang, path in OUT.items():
        out = build(lang)
        if "--check" in sys.argv:
            if not path.exists() or path.read_text(encoding="utf-8") != out:
                print(f"{path.name} が骨格（design-flow.json）か script と食い違う：python3 -I pd/scripts/build-psyche-asis-views-svg.py で作り直す")
                bad = True
            else:
                print(f"OK: {path.name}")
            continue
        path.write_text(out, encoding="utf-8")
        print(f"WROTE: {path.relative_to(ROOT.parent)}")
    if bad:
        sys.exit(1)


if __name__ == "__main__":
    main()
