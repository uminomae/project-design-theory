#!/usr/bin/env python3
"""「プロジェクトのデザインパターン：ステート」（やり方）の図を四枚描き、正本の印の間に入れる。

  python3 -I pd/scripts/build-project-pattern-state-howto-svg.py          描き直す
  python3 -I pd/scripts/build-project-pattern-state-howto-svg.py --check  正本の図と食い違えば 1

入れる所：正本の <!--psh-fig:名--> と <!--/psh-fig--> の間。手順の名・章の名は、正本と同じ語にする。
形は「AI に OJT」の冒頭の図にそろえる（幅 450・字 13・細い線・紺を基本に、中心の一つだけ赤・2026-12-31）。
色で状態の良し悪しを付けない。赤は、その図がいちばん見せたい一点にだけ使う。
"""
import re
import sys
from pathlib import Path

SRC = Path(__file__).resolve().parents[1] / "knowledge/research/project-pattern-state-howto/READER-project-pattern-state-howto.md"
LINE = 'stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"'
FAINT = 'stroke="var(--ink)" stroke-opacity=".35" stroke-width="1.6" fill="none"'
RED = 'style="stroke:var(--coral)" stroke-width="2" fill="none"'


def t(x, y, s, size=13, anchor="middle", color="", bold=False):
    f = f' style="fill:var(--{color})"' if color else ' fill="var(--ink)"'
    w = ' font-weight="700"' if bold else ""
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}"{f}{w}>{s}</text>'


def box(x, y, w, h, s="", color="navy", size=12, dash=False):
    d = ' stroke-dasharray="4 4"' if dash else ""
    r = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" style="fill:var(--white);stroke:var(--{color})" stroke-width="1.5"{d}/>'
    return r + (t(x + w / 2, y + h / 2 + 4.5, s, size) if s else "")


def dot(x, y, r=13, color="navy", dash=False, s=""):
    d = ' stroke-dasharray="4 4"' if dash else ""
    return (f'<circle cx="{x}" cy="{y}" r="{r}" style="fill:var(--white);stroke:var(--{color})" stroke-width="1.5"{d}/>'
            + (t(x, y + 4.5, s, 12) if s else ""))


def go(x1, y1, x2, y2, style=LINE, dash=False, head=True):
    """二点を結ぶ線。head なら、終わりに矢じりを描く"""
    n = ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5
    ux, uy = (x2 - x1) / n, (y2 - y1) / n
    a, b = (x2 - 7 * ux - 4 * uy, y2 - 7 * uy + 4 * ux), (x2 - 7 * ux + 4 * uy, y2 - 7 * uy - 4 * ux)
    tip = f'<path d="M{a[0]:.1f} {a[1]:.1f}L{x2} {y2}L{b[0]:.1f} {b[1]:.1f}" {style}/>' if head else ""
    d = ' stroke-dasharray="4 4"' if dash else ""
    return f'<path d="M{x1} {y1}L{x2} {y2}" {style}{d}/>' + tip


def svg(h, label, b):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" class="fig-compact fig-w30" viewBox="0 0 450 {h}" role="img" aria-label="{label}">'
            + "".join(b) + "</svg>")


def what():
    b = [t(225, 18, "同じ頼み「これ、お願いできる？」"), go(225, 28, 225, 48),
         box(115, 54, 220, 86), t(225, 76, "同じ人"), box(150, 88, 150, 36, "いまの状態", dash=True),
         t(6, 76, "変わらない", 12, "start"), t(6, 92, "持ち主", 12, "start"),
         go(190, 126, 92, 184, FAINT, True, False), go(260, 126, 358, 184, FAINT, True, False),
         box(16, 188, 150, 66), t(91, 212, "余裕がある"), t(91, 238, "「いいよ」", 12),
         box(284, 188, 150, 66), t(359, 212, "余裕が無い"), t(359, 238, "「今日は無理」", 12),
         go(174, 210, 276, 210, RED), go(276, 234, 174, 234, RED), t(225, 200, "移る", 13, color="coral", bold=True),
         t(225, 284, "状態ごとに、応じ方が違う", 13)]
    return svg(296, "同じ頼み「これ、お願いできる？」が、同じ人に届く。人の中には、いまの状態が入る所がある。余裕がある時は「いいよ」、余裕が無い時は「今日は無理」と返る。二つの状態の間を、行ったり来たり移る", b)


STEPS = [("集める", "状態の種類を並べる"), ("指さす", "いまを、一文で書く"), ("絞る", "何で決まるかを選ぶ"), ("置く", "今と、ありたい姿"),
         ("掘る", "間を埋めるもの"), ("描く", "丸と矢印と、応じ方"), ("通す", "一つの話で確かめる")]


def steps():
    b, pitch = [], 150
    kinds = [(4, 34, "余裕がある"), (92, 34, "迷っている"), (4, 70, "急いでいる"), (92, 70, "余裕が無い")]
    ring = [(26, 88), (88, 44), (150, 88)]
    for n, (name, note) in enumerate(STEPS):
        ox, oy = 6 + 232 * (n % 2), pitch * (n // 2)
        b.append(t(ox, oy + 18, f"{n + 1}　{name}：{note}", 13, "start"))
        if n < 2:
            for x, y, s in kinds:
                b.append(box(ox + x, oy + y, 80, 27, s, "coral" if n and s == "余裕が無い" else "navy"))
            if n:
                b.append(t(ox + 88, oy + 118, "「いま、余裕が無い」", 12))
        elif n == 2:
            for k, (s, v) in enumerate((("残り時間", 30), ("疲れ", 86))):
                y = oy + 52 + 34 * k
                b += [t(ox + 4, y + 4.5, s, 12, "start"), f'<path d="M{ox + 66} {y}H{ox + 174}" {FAINT}/>', dot(ox + 66 + v, y, 7)]
        elif n < 5:
            b += [go(ox + 38, oy + 87, ox + 136, oy + 49, FAINT, True, False), dot(ox + 24, oy + 92, 15, s="今"), dot(ox + 150, oy + 44, 15, dash=True, s="先")]
            if n == 3:
                b.append(t(ox + 112, oy + 92, "差と、時間", 12, "start"))
            else:
                b += [box(ox + 38, oy + 54, 48, 25, "資源", "coral"), box(ox + 88, oy + 72, 48, 25, "機会", "coral")]
        else:
            p = [(ox + x, oy + y) for x, y in ring]
            st = RED if n == 6 else LINE
            b += [go(p[0][0] + 12, p[0][1] - 9, p[1][0] - 13, p[1][1] + 10, st), go(p[1][0] + 13, p[1][1] + 10, p[2][0] - 12, p[2][1] - 9, st)]
            b += [dot(x, y) for x, y in p]
            if n == 5:
                b += [t(p[0][0], p[0][1] + 28, "応じ方", 12), t(p[2][0], p[2][1] + 28, "応じ方", 12), t(p[1][0] + 18, p[1][1] - 4, "応じ方", 12, "start")]
            else:
                b.append(t(p[1][0], p[0][1] + 28, "合わない所を直す", 12))
        if n % 2 == 0:
            b.append(go(200, oy + 66, 230, oy + 66))
        elif n < 6:
            b.append(f'<path d="M326 {oy + 126}V{oy + 134}H94V{oy + 146}M90 {oy + 140}L94 {oy + 146}L98 {oy + 140}" {LINE}/>')
    b += [box(238, 488, 206, 60, "", "navy", dash=True), t(341, 513, "応じ方が、また合わなくなったら", 12), t(341, 533, "前の手順へ戻る", 12)]
    return svg(576, "七つの手順を、小さな絵でたどる。1 集める。余裕がある、迷っているなど、状態の種類を並べる。2 指さす。「いま、余裕が無い」と一文で書く。3 絞る。残り時間と疲れのように、何で決まるかを選ぶ。"
               "4 置く。今の姿と、ありたい姿を置き、差と時間を見る。5 掘る。間を埋める、資源と機会を挙げる。6 描く。丸と矢印で描き、応じ方を添える。7 通す。一つの話をたどり、合わない所を直す。応じ方がまた合わなくなったら、前の手順へ戻る", b)


def turn():
    b = [t(90, 18, "降りる（設計できる）"), t(360, 18, "戻る（設計できる）"),
         box(6, 34, 150, 32, "その手前にも置く"), go(90, 70, 112, 92), box(46, 98, 150, 32, "手前に置く"), go(140, 134, 176, 170),
         box(130, 176, 190, 66, "", "coral"), t(225, 200, "状態の移り変わり", 13, color="coral", bold=True), t(225, 224, "動かせない。待って、見る", 12),
         go(274, 170, 310, 134), box(254, 98, 150, 32, "状態を見て、応じる"), go(338, 92, 360, 70), box(294, 34, 150, 32, "置いたものを生かす"),
         t(225, 264, "折り返す", 13)]
    return svg(274, "左は降りる道。移ってほしい状態の手前に置き、その手前にも置く。ここは設計できる。底は、状態の移り変わり。動かせないので、待って、見る。右は戻る道。いまの状態を見て応じ、置いたものを生かす。ここも設計できる", b)


PAGE = [("why", "なぜ、状態に分けるのか", "人と、いまの状態を分ける"), ("constraint", "設計の制約条件", "動かせない所を知る"), ("steps", "手順", "七つの進め方"),
        ("melos", "事例『走れメロス』", "人の心に当てる"), ("ux", "事例 サービスと、画面", "心のほかに当てる"), ("made", "できた時の話", "手順の出どころ"),
        ("limits", "足りない場面", "使わないほうがよい時"), ("where", "どこで使うか", "次に読むページ")]


def page():
    b = [t(16, 16, "章", 13, "start"), t(268, 16, "分かること", 13, "start")]
    for i, (a, name, sub) in enumerate(PAGE):
        y = 28 + 52 * i
        if i:
            b.append(go(125, y - 15, 125, y - 3))
        b += [f'<a href="#psh-{a}">' + box(6, y, 238, 36, name, "coral" if a == "constraint" else "navy", 13) + "</a>", t(268, y + 23, sub, 13, "start")]
    return svg(28 + 52 * len(PAGE) - 8, "このページの地図。" + "、".join(n for _, n, _ in PAGE) + "、の順に進む", b)


if __name__ == "__main__":
    old = new = SRC.read_text(encoding="utf-8")
    for name, draw in (("what", what), ("page", page), ("turn", turn), ("steps", steps)):
        new, n = re.subn(rf"(<!--psh-fig:{name}-->).*?(<!--/psh-fig-->)", lambda m: m[1] + draw() + m[2], new, flags=re.S)
        if n != 1:
            sys.exit(f"正本に印 psh-fig:{name} が一つでない（{n}）")
    if "--check" in sys.argv:
        if new != old:
            sys.exit("正本の図が、道具と食い違う")
        print("ステートのやり方の図は合っている")
    else:
        SRC.write_text(new, encoding="utf-8")
        print("ステートのやり方の図を書いた")
