#!/usr/bin/env python3
"""「プロジェクトのデザインパターン：ステート」の図を描く（二枚と、「する」「なってしまう」の二段の図を、二つの事例で広い版・狭い版の四枚）。

  python3 -I pd/scripts/build-project-pattern-state-svg.py          描き直す
  python3 -I pd/scripts/build-project-pattern-state-svg.py --check  今の SVG と食い違えば 1

使う所：idea は project-pattern-state、melos と二段の図は psyche-asis-loop（正本は pd/knowledge/research/psyche-asis-loop/READER-psyche-asis-loop.md）。場面と状態（SCENES）は、正本のメロスの表と
同じ語にする。どちらかを直したら、もう片方も直す。色で状態の良し悪しを付けない。幅 640 で字は 19 以上。
二段の図（CORE）の語は、正本の「する」と「なってしまう」の表・フリーレンの表と同じにする。広い版は幅 860 で字は 16 以上、狭い版は幅 430 で字は 13 以上。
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
    ys = [425 - 55 * i for i in range(5)]  # 折れ線が右肩上がりになるように、いつも通りを下に置く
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


# 二段の図。does：（すること, ギャップの埋まり 0〜1, 破線にするか）。moves：（原因, 出来事, 移り方）。
# hold：守りたいものごとの、囚われの強さ 0〜1。goals：（列, 目標・成果, 着き方）。links：（u か d, 元の列, 先の列, 添え書き）。
CORE = {
    "melos-two": dict(
        title="メロス：する、なってしまう、囚われの強さ",
        times=["朝の道", "川の前", "峠の下", "夢のあと", "夕日の中", "刑場"],
        states=["いつも通り", "揺れている", "守っている", "揺れている", "抱えている", "変わっている"],
        does=[("歩く", .05, 0), ("泳ぐ", .35, 0), ("止まる", .2, 1), ("水を飲む", .38, 0), ("走る", .64, 0), ("着く", .78, 0)],
        moves=[("圧", "橋が流される", "一気に"), ("圧が耐性を超える", "力が尽きる", "一気に"), ("耐性が戻る", "眠りと、一口の水", "気づくと"),
               ("気づくこと・支え", "待つ人を思い出す", "気づくと"), ("引かれること", "大きいもののため", "気づくと")],
        goals=[(5, "信実を見せる", "一度は投げ出した")], hold=[[.25, .4, .9, .65, .45, .15]],
        links=[("d", 1, 1, ""), ("u", 2, 2, ""), ("u", 4, 4, ""), ("u", 5, 5, "")]),
    "frieren-two": dict(  # アニメの第 1・2 話だけ。先の話の場面は足さない（筋を明かさないため）
        title="フリーレン：する、なってしまう、囚われの強さ",
        times=["旅の終わり", "葬儀", "涙のあと", "旅立ち", "弟子を連れる"],
        states=["いつも通り", "守っている", "揺れている", "抱えている", "変わっている"],
        does=[("旅を終える", .1, 0), ("見送る", .16, 0), ("口に出す", .22, 0), ("旅に出る", .38, 0), ("連れていく", .58, 0)],
        moves=[("圧", "先立たれる", "気づくと"), ("気づくこと", "涙から気づく", "気づくと"), ("引かれること", "人間を知りたい", ""), ("支え", "弟子を託される", "")],
        goals=[(4, "人間を知る", "まだ途中")], hold=[[.62, .62, .5, .4, .28]],
        links=[("d", 0, 1, "おくれて涙になる"), ("u", 2, 2, ""), ("u", 3, 3, ""), ("u", 4, 4, "")]),
}
NUM = "①②③④⑤"
RUST, PALE = "#a04a2a", "#eef2f7"


def core(name, narrow):
    """上の段に「する」、下の段に「なってしまう」、その下に囚われの強さ。横は場面の順"""
    c = CORE[name]
    n, w = len(c["states"]), 430 if narrow else 860
    left, right = (42, 42) if narrow else (74, 74)
    step = (w - left - right) / (n - 1)
    xs = [round(left + step * i) for i in range(n)]
    f, small = (14, 13) if narrow else (17, 16)
    pw, ph = (min(66, int(step) - 9), 40) if narrow else (108, 34)
    key = f"{name}{'-n' if narrow else ''}"
    top = lambda v: round(250 - v * 118)
    low = lambda v: round((424 if narrow else 444) + v * 104)
    sy, end = 330, (548 if narrow else 568)
    b = [f'<rect x="0" y="282" width="{w}" height="{end - 282}" fill="{PALE}"/>']
    b.append(text(8, 20, "する　上ほど、ギャップが埋まる", f, INK, True, "start"))
    for col, goal, how in c["goals"]:
        bw, y = (106 if narrow else 184), top(c["does"][col][1]) - ph // 2
        bx = min(xs[col], w - bw / 2 - 4)
        b.append(f'<rect x="{bx - bw / 2:.0f}" y="34" width="{bw}" height="50" rx="8" fill="{WHITE}" stroke="{MID}" stroke-width="2" stroke-dasharray="6 5"/>')
        b += [text(round(bx), 55, "目標・成果" if narrow else "目標・成果（To-Be）", small, INK, True), text(round(bx), 76, goal, small, MID)]
        b.append(path(f"M{xs[col]},86 V{y - 3}", RUST if how != "届く" else MID, 2.5, "", f"pps-{key}{'-r' if how != '届く' else ''}"))
        b.append(text(xs[col] - 8, round((86 + y) / 2) + 5, how, small, RUST if how != "届く" else MID, True, "end"))
    b.append(path("M" + " L".join(f"{x},{top(d[1])}" for x, d in zip(xs, c["does"])), NAVY, 4))
    for kind, a, z, note in c["links"]:
        if kind == "u":
            b.append(path(f"M{xs[a]},{sy - ph // 2} V{top(c['does'][z][1]) + ph // 2 + 3}", MID, 2, "", f"pps-{key}"))
        else:
            y = top(c["does"][a][1]) + ph // 2
            b.append(path(f"M{xs[a]},{y} L{xs[z]},{sy - ph // 2 - 3}", MID, 2, "6 5", f"pps-{key}"))
            if note:
                rows = [note[:4], note[4:]] if narrow else [note]  # 狭い版は、左の箱に隠れないように二行にする
                side, dy, end_at = (20, -12 - 16 * (len(rows) - 1), "start") if a == 0 else (-14, 16, "end")  # 一列めからの線は、左に見出しがあるので右に書く
                b += [text(round((xs[a] + xs[z]) / 2) + side, round((y + sy) / 2) + dy + 16 * i, s, small, MID, True, end_at) for i, s in enumerate(rows)]

    def pill(x, y, s, stroke, rx, dash=""):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        out = [f'<rect x="{x - pw / 2:.0f}" y="{y - ph // 2}" width="{pw}" height="{ph}" rx="{rx}" fill="{WHITE}" stroke="{stroke}" stroke-width="2.5"{d}/>']
        if narrow and len(s) > 3:
            k = len(s) - 2
            return out + [text(x, y - 3, s[:k], 13, INK, True), text(x, y + 13, s[k:], 13, INK, True)]
        return out + [text(x, y + 6, s, f if narrow else 16, INK, True)]

    for x, (s, v, dash) in zip(xs, c["does"]):
        b += pill(x, top(v), s, MID if dash else NAVY, 8, "6 5" if dash else "")
    b.append(text(6, top(c["does"][0][1]) - ph // 2 - 8, "現状" if narrow else "現状（As-Is）", small, INK, True, "start"))
    for i, (cause, what, how) in enumerate(c["moves"]):
        width = {"一気に": 6, "気づくと": 2.5}.get(how, 2.5)
        b.append(path(f"M{xs[i] + pw / 2:.0f},{sy} H{xs[i + 1] - pw / 2 - (3 if how != '一気に' else 5):.0f}", RUST, width, "5 4" if how == "気づくと" else "", f"pps-{key}-r"))
        mx = round((xs[i] + xs[i + 1]) / 2)
        if narrow:
            b.append(text(mx, sy + 38, NUM[i], 15, RUST, True))
        else:
            b += [text(mx, sy + 40, NUM[i] + cause, 16, RUST, True), text(mx, sy + 61, what, 16, MID)]
    for x, s in zip(xs, c["states"]):
        b += pill(x, sy, s, RUST, 17)
    lx = xs[0] + 10 if any(k == "u" and a == 0 for k, a, *_ in c["links"]) else 8  # 一列めの矢印をよける
    b.append(text(lx, 302, "なってしまう", f if not narrow else 13, INK, True, "start"))
    b.append(text(8, 396 if narrow else 424, "囚われ　下ほど強い" if narrow else "囚われの強さ　下ほど強い", f, INK, True, "start"))
    for k, vals in enumerate(c["hold"]):
        b.append(path("M" + " L".join(f"{x},{low(v)}" for x, v in zip(xs, vals)), (RUST, NAVY)[k], 3.5, ("", "9 5")[k]))
        for x, v in zip(xs, vals):
            b.append(f'<circle cx="{x}" cy="{low(v)}" r="6" fill="{RUST}"/>' if k == 0 else f'<rect x="{x - 6}" y="{low(v) - 6}" width="12" height="12" fill="{NAVY}"/>')
    b.append(path(f"M4,{end} H{w - 6}", MID, 2, "", f"pps-{key}"))
    b += [text(x, end + 22, s, 13 if narrow else 16, MID) for x, s in zip(xs, c["times"])]
    out = svg(key, w, end + 34, c["title"], b)
    # 矢じりは、線の太さで大きさが変わらない形にして、錆色の版を足す
    m = lambda i, col: (f'<marker id="pps-{i}" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="12" markerHeight="12" markerUnits="userSpaceOnUse" orient="auto">'
                        f'<path d="M0,0 L10,5 L0,10 z" fill="{col}"/></marker>')
    return out[:out.index("<defs>")] + "<defs>" + m(key, MID) + m(key + "-r", RUST) + out[out.index("</defs>"):]


if __name__ == "__main__":
    JOBS = [("idea", idea), ("melos", melos)]
    for key in CORE:
        JOBS += [(key, lambda k=key: core(k, False)), (key + "-narrow", lambda k=key: core(k, True))]
    bad = []
    for name, draw in JOBS:
        f, s = OUT / f"project-pattern-state-{name}.svg", draw()
        if "--check" in sys.argv:
            if not f.exists() or f.read_text(encoding="utf-8") != s:
                bad.append(f.name)
        else:
            f.write_text(s, encoding="utf-8")
    if bad:
        print("正本と食い違う：" + "・".join(bad))
        sys.exit(1)
    print("ステートの図は合っている" if "--check" in sys.argv else "ステートの図を書いた")
