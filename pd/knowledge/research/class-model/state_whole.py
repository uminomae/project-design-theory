#!/usr/bin/env python3
"""state_whole.json から、部品を一つに包む状態遷移図（STATE-whole.html）を作る。

    python3 pd/knowledge/research/class-model/state_whole.py

引いた文が本文に無ければ、作らずに止まる。"""
import json
from html import escape as h

from state_table import CSS, HERE, box, txt
from check_state_parts import missing

BLUE, RED, GRAY = "#1f5fa8", "#a23b2a", "#4d5a6b"
W, H, BW, BH = 1040, 800, 170, 68
AT = {"回": (60, 330), "揺": (330, 170), "抱": (610, 170), "変": (800, 330), "守": (440, 500)}   # 箱の左上
# 矢印の道と、言葉の置き場（x, y, 揃え）。言葉は一行ずつ
ROUTE = {
    "回回": ("M80,398 c-6,40 56,40 50,4", GRAY, 60, 446, "start", ["小さいずれは、", "気づかずに直す"]),
    "回揺": ("M170,330 C174,262 236,216 326,212", BLUE, 208, 272, "start", ["大きいずれが、", "門を越えて届く"]),
    "回揺引": ("M105,330 C108,200 200,184 326,186", BLUE, 100, 176, "start", ["引かれて、", "自分から行く"]),
    "揺回": ("M345,238 C342,292 280,304 226,327", BLUE, 340, 284, "start", ["笑って、", "ほどける"]),
    "回守": ("M190,398 C220,500 320,536 436,536", RED, 262, 534, "end", ["気づかないまま、", "守る"]),
    "守守": ("M480,568 c-6,40 56,40 50,4", GRAY, 560, 600, "start", ["圧が強いと、固まる"]),
    "守揺": ("M470,500 C440,420 412,330 410,242", BLUE, 414, 398, "end", ["はがれる・", "ほどける"]),
    "揺守": ("M450,238 C462,320 490,420 510,496", RED, 484, 300, "start", ["支えが", "足りない"]),
    "揺抱": ("M500,204 H606", BLUE, 553, 190, "middle", ["支えがある"]),
    "抱守": ("M680,238 C670,340 620,430 566,496", RED, 652, 420, "start", ["圧が耐性を", "超える"]),
    "抱変": ("M780,204 C850,210 885,260 888,326", BLUE, 872, 222, "start", ["少しずつ落ちる", "（いつかは", "決められない）"]),
    "変守": ("M900,398 C880,500 760,536 614,536", RED, 830, 520, "start", ["強い圧で、", "手前に戻る"]),
    "変回": ("M800,376 H234", BLUE, 325, 368, "middle", ["それが、ふつうになる"]),
    "回変": ("M230,350 H796", BLUE, 325, 342, "middle", ["気づくと、もう落ちている"]),
    "変揺": ("M840,330 C800,290 600,300 484,242", BLUE, 720, 288, "middle", ["次のものが見えて、また揺れる"]),
}


def frame(height, label, p):
    return (f"<div class='wrap'><svg viewBox='0 0 {W} {height}' role='img' aria-label='{h(label)}' font-family='Hiragino Sans, Noto Sans JP, sans-serif'>"
            "<defs><marker id='b' viewBox='0 0 10 10' refX='8' refY='5' markerWidth='7' markerHeight='7' orient='auto'><path d='M0,0 L10,5 L0,10 z' fill='context-stroke'/></marker></defs>"
            + "".join(p) + "</svg></div>")


FILL = {"守": "#fbeeea", "変": "#e9f4e4", "抱": "#fff8e0"}


def between(d, name):
    """二人の輪。左の揺れが右へ移り、右がどう受けるかが、左への支えか圧になる。"""
    y = {"揺": 70, "抱": 190, "守": 310}
    p = []
    for x, who in ((20, "いま揺れている人"), (700, "そばにいる人")):
        p += [f"<rect x='{x}' y='10' width='320' height='390' rx='26' fill='#f6faf4' stroke='#7a9a6b' stroke-width='2'/>", txt(x + 160, 44, who, 15, "#3f6430", 700)]
        bx = x + 110 if x < 500 else x + 40
        side = bx - 14 if x < 500 else bx + BW + 14           # 守りへの道は、外側を通す
        edge = bx if x < 500 else bx + BW
        bend = side - 56 if x < 500 else side + 56
        p += [f"<path d='M{bx + 85},{y['揺'] + BH} V{y['抱'] - 4}' stroke='{BLUE}' stroke-width='2.2' fill='none' marker-end='url(#b)'/>",
              f"<path d='M{edge},{y['揺'] + 34} C{bend},{y['揺'] + 60} {bend},{y['守']} {edge + (-4 if x < 500 else 4)},{y['守'] + 34}' stroke='{RED}' stroke-width='2.2' fill='none' marker-end='url(#b)'/>"]
        p += [box(bx, y[k], BW, BH, name[k], FILL.get(k, "#eef4fb")) for k in y]
    for m in d["between"]:
        yy = y[m["row"]] + 34
        a, b = (304, 734) if m["dir"] == "→" else (736, 306)
        col = {"揺": "#6a4c9c", "抱": BLUE, "守": RED}[m["row"]]
        p += [f"<path d='M{a},{yy} H{b}' stroke='{col}' stroke-width='3' stroke-dasharray='7 5' marker-end='url(#b)'/>", txt(520, yy - 12, m["say"], 15, col, 700)]
    return frame(412, "二人の状態が、互いを動かす図", p)


def nest(d, name):
    """集団の輪の中に、一人ひとりの輪が入る。"""
    group = {"回": "いつもの決まり", "揺": "張りつめる", "守": "気まずさを避ける", "抱": "口に出せる", "変": "新しい水準へ"}
    p = [f"<rect x='8' y='8' width='{W - 16}' height='404' rx='34' fill='#f6faf4' stroke='#7a9a6b' stroke-width='2'/>", txt(34, 40, "チーム・組織の輪", 15, "#3f6430", 700, "start")]
    for i, k in enumerate(name):
        x = 30 + i * 200
        p += [box(x, 58, 180, 60, name[k], FILL.get(k, "#eef4fb")), txt(x + 90, 138, group[k], 13, GRAY)]
    for i in range(3):
        x = 90 + i * 310
        p += [f"<rect x='{x}' y='258' width='240' height='132' rx='22' fill='#fff' stroke='#1b2430' stroke-width='1.6'/>", txt(x + 120, 284, "一人の輪", 14, "#1b2430", 700)]
        for j, k in enumerate(name):
            p += [f"<circle cx='{x + 32 + j * 44}' cy='326' r='17' fill='{FILL.get(k, '#eef4fb')}' stroke='#1b2430' stroke-width='1.4'/>", txt(x + 32 + j * 44, 331, k, 14, weight=700)]
        p.append(txt(x + 120, 372, "速さも、いまいる所も、違う", 12.5, GRAY))
    up, down = (next(m for m in d["nest"] if m["dir"] == k) for k in ("up", "down"))
    p += [f"<path d='M300,252 V158' stroke='{BLUE}' stroke-width='3' stroke-dasharray='7 5' marker-end='url(#b)'/>", txt(314, 210, up["say"], 15, BLUE, 700, "start"),
          f"<path d='M640,154 V250' stroke='{RED}' stroke-width='3' stroke-dasharray='7 5' marker-end='url(#b)'/>", txt(654, 210, down["say"], 15, RED, 700, "start")]
    return frame(420, "集団の輪の中に、一人の輪が入っている図", p)


def things(d, name):
    """物（情報・体・お金・時間）が、見え方を通って、どの状態に効くか。"""
    p = [f"<rect x='372' y='10' width='150' height='470' rx='24' fill='#eceaf4' stroke='#6d6396' stroke-width='2'/>"]
    p += [txt(447, 36 + i * 20, l, 14, "#463d6e", 700) for i, l in enumerate(["何の印に", "見えるか"])] + [txt(447, 468, "（遅い層）", 12.5, "#463d6e")]
    last = {}
    for i, m in enumerate(d["things"]):
        y = 92 + i * 62
        col = {"揺": "#6a4c9c", "抱": BLUE, "守": RED}[m["to"]] if m["case"] != "食事と休息" else BLUE
        dash = " stroke-dasharray='7 5'" if m.get("read") else ""
        p += [f"<rect x='20' y='{y - 23}' width='330' height='46' rx='12' fill='#fff' stroke='#1b2430' stroke-width='1.4'/>",
              txt(38, y + 5, m["what"], 14, "#1b2430", 700, "start"), txt(92, y + 5, m["case"], 14, anchor="start"),
              f"<path d='M352,{y} H846' stroke='{col}' stroke-width='2.4'{dash} marker-end='url(#b)'/>", txt(686, y - 8, m["say"], 13.5, col, 600)]
        last.setdefault(m["to"], []).append(y)
    p += [box(850, ys[0] - 12, BW, 86, name[k], FILL.get(k, "#eef4fb")) for k, ys in last.items()]
    p += ["<path d='M935,506 H185 V436' fill='none' stroke='#3f6430' stroke-width='2.4' marker-end='url(#b)'/>", txt(560, 530, "状態から物へ：いまの状態で、出せるものが変わる。人が加わると、使えるものが増える", 14, "#3f6430", 600)]
    return frame(542, "物が、見え方を通って、状態に効く図", p)


def diagram(d):
    p = [f"<rect x='8' y='44' width='{W - 16}' height='600' rx='34' fill='#f6faf4' stroke='#7a9a6b' stroke-width='2'/>",
         txt(34, 74, "場　人・関係・環境・仕事", 15, "#3f6430", 700, "start"),
         "<path d='M30,456 H1010' stroke='#8d99a8' stroke-width='1.5' stroke-dasharray='3 7'/>",
         txt(1006, 448, "気づいている", 12.5, GRAY, 400, "end"), txt(1006, 474, "気づいていない", 12.5, GRAY, 400, "end"),
         # 動かす力
         txt(520, 112, "恐れが止め、欠けが引く", 15, "#6a4c9c", 700),
         "<path d='M640,107 H800' stroke='#6a4c9c' stroke-width='3' marker-end='url(#b)'/><path d='M400,107 H240' stroke='#6a4c9c' stroke-width='3' marker-end='url(#b)'/>",
         txt(812, 112, "変わるほうへ", 12.5, "#6a4c9c", 400, "start"), txt(228, 112, "守るほうへ", 12.5, "#6a4c9c", 400, "end")]
    for m in d["moves"]:
        path, col, x, y, an, lines = ROUTE[m["from"] + m["to"] + m.get("way", "")]
        dash = " stroke-dasharray='7 5'" if m.get("read") else ""
        p.append(f"<path d='{path}' fill='none' stroke='{col}' stroke-width='2.2'{dash} marker-end='url(#b)'/>")
    for m in d["moves"]:
        path, col, x, y, an, lines = ROUTE[m["from"] + m["to"] + m.get("way", "")]
        assert "".join(lines) == m["say"], m["say"]
        p += [txt(x, y + i * 17, l, 13, col, 400, an) for i, l in enumerate(lines)]
    fills = {"守": "#fbeeea", "変": "#e9f4e4", "抱": "#fff8e0"}
    for k, name, _ in d["states"]:
        p.append(box(*AT[k], BW, BH, name, fills.get(k, "#eef4fb")))
    p += [txt(34, 630, "場から：圧、支え、知らせ。　場へ：したことが戻り、次のずれになる。", 13, "#3f6430", 400, "start"),
          "<rect x='8' y='700' width='1024' height='84' rx='20' fill='#eceaf4' stroke='#6d6396' stroke-width='2'/>",
          txt(34, 730, "遅い層　育ち・守っている穴・残してきたもの・耐性", 15, "#463d6e", 700, "start"),
          txt(34, 760, "年の単位で、ゆっくり動く。上の輪が何度も回るうちに、少しずつ変わる。", 13, "#463d6e", 400, "start"),
          "<path d='M400,696 V650' stroke='#6d6396' stroke-width='2.5' marker-end='url(#b)'/><path d='M700,648 V694' stroke='#6d6396' stroke-width='2.5' stroke-dasharray='7 5' marker-end='url(#b)'/>",
          txt(388, 678, "何が脅威に見え、どう守るかを決める", 13, "#463d6e", 400, "end"), txt(714, 678, "輪が回るうちに、変わる", 13, "#463d6e", 400, "start")]
    return (f"<div class='wrap'><svg viewBox='0 0 {W} {H}' role='img' aria-label='場と遅い層に包まれた、五つの状態の遷移図' font-family='Hiragino Sans, Noto Sans JP, sans-serif'>"
            "<defs><marker id='b' viewBox='0 0 10 10' refX='8' refY='5' markerWidth='7' markerHeight='7' orient='auto'><path d='M0,0 L10,5 L0,10 z' fill='context-stroke'/></marker></defs>"
            + "".join(p) + "</svg></div>")


def main():
    d = json.loads((HERE / "state_whole.json").read_text(encoding="utf-8"))
    name = {s[0]: s[1] for s in d["states"]}
    assert {m["from"] + m["to"] + m.get("way", "") for m in d["moves"]} == set(ROUTE)
    pairs = [x["src"] for k in ("moves", "wraps", "between", "things", "things_notes", "nest", "cases") for x in d[k]]
    bad = missing(pairs)
    if bad:
        raise SystemExit("本文に無い文：\n" + "\n".join(bad))

    def src(x):
        return f"{h(x['src'][0])}「{h(x['src'][1])}」"

    def star(x):
        return "＊" if x.get("read") else ""
    cases = "".join(f"<tr><th>{h(c['name'])}</th>" + "".join(f"<td>{h(c['in'][k])}</td>" if k in c["in"] else "<td class='e'>空</td>" for k in name) + "</tr>" for c in d["cases"])
    rows = "".join(f"<tr><th>{h(name[m['from']])} → {h(name[m['to']])}</th><td>{h(m['say'])}{star(m)}</td><td>{src(m)}</td></tr>" for m in d["moves"])
    rows += "".join(f"<tr><th>{h(w['name'])}</th><td>{h(w['say'])}{star(w)}</td><td>{src(w)}</td></tr>" for w in d["wraps"])
    rows += "".join(f"<tr><th>人と人</th><td>{h(name[m['row']])} {m['dir']} {h(m['say'])}{star(m)}</td><td>{src(m)}</td></tr>" for m in d["between"])
    rows += "".join(f"<tr><th>一人と集団</th><td>{h(m['say'])}{star(m)}</td><td>{src(m)}</td></tr>" for m in d["nest"])
    rows += "".join(f"<tr><th>物：{h(m['what'])}</th><td>{h(m['case'])} → {h(name[m['to']])}。{h(m['say'])}{star(m)}</td><td>{src(m)}</td></tr>" for m in d["things"])
    rows += "".join(f"<tr><th>物：{h(m['name'])}</th><td>{h(m['say'])}{star(m)}</td><td>{src(m)}</td></tr>" for m in d["things_notes"])
    rows += "".join(f"<tr><th>例：{h(c['name'])}</th><td>五つの状態への当てはめ＊</td><td>{src(c)}</td></tr>" for c in d["cases"])
    (HERE / "STATE-whole.html").write_text(
        "<!DOCTYPE html><html lang='ja'><meta charset='utf-8'><meta name='viewport' content='width=device-width,initial-scale=1'><meta name='robots' content='noindex'>"
        f"<title>全体を包む状態遷移図（試作）</title><style>{CSS}</style><h1>全体を包む状態遷移図（試作）</h1>"
        "<p>守りと不安、受容、やり方の見直し、負債、集団の変化を、一つの動きの別々の現れとして見る。人にも、チームにも、プロジェクトにも当てられるかを試すための図で、人を判定する図ではない。</p>"
        "<p>五つの状態と、この包み方は、Claude の案。<b class='r'>＊と破線</b>は、元の文がその場面のことだけを書いていて、全体の動きに広げたのが Claude の読み。どの矢印も「移りうる」で、必ず移るとは書いていない。箱は区切りでなく、目印。青は動いていく矢印、赤は守りへ向かう矢印。守りは悪い状態ではない。</p>"
        "<h2>1　全体</h2>" + diagram(d) +
        "<h2>2　人と人：場は、ほかの人の輪でできている</h2><p>一人の揺れは、そばにいる人に移る。移った揺れを抱えられれば、相手の支えになる。守りに回れば、相手には圧になる。1 の図の「支え」と「圧」の一部は、外の条件でなく、そばにいる人がいまどの状態にいるかから来る。場をほかの人の輪と見ることは、このサイトの見方。矢印ごとの当てはめは Claude の読み。</p>" + between(d, name) +
        "<h2>3　一人と集団：輪の中に、輪がある</h2><p>チームや組織にも、同じ五つを当ててみた。集団の輪は一人ひとりの輪の足し算ではなく、決まりやふるまいとして残る。同じ形がくり返すという仮説と、一人と集団は似ているのでなく補い合うという論の、両方がある。ここでは決めずに、両方を出どころに並べた。</p>" + nest(d, name) +
        "<h2>4　物の場：時間・お金・体・情報</h2><p>物は、状態をじかには決めない。揺れの大きさ、抱えられるか、閉じるかに効く。同じ物でも、何の印に見えるかで効き方が変わる。使うと減る入れ物のようには描かない。矢印の置き場は Claude の読み。</p>" + things(d, name) +
        "<h2>5　同じ一枚に、何が入るか</h2><p>当てはめは、どれも Claude の読み。似ていると見ているだけで、同じ法則だとは言っていない。元の話に無い所は「空」のまま残した。</p>"
        "<div class='wrap'><table><thead><tr><th>題材 ＼ 状態</th>" + "".join(f"<th>{h(s[1])}<small>{h(s[2])}</small></th>" for s in d["states"]) + f"</tr></thead><tbody>{cases}</tbody></table></div>"
        f"<h2>出どころ</h2><div class='wrap'><table class='l'><thead><tr><th>所</th><th>中身</th><th>元の文</th></tr></thead><tbody>{rows}</tbody></table></div></html>\n", encoding="utf-8")
    print(f"状態 {len(name)}、遷移 {len(d['moves'])}、例 {len(d['cases'])}、照らした文 {len(pairs)}、見つからない 0")


if __name__ == "__main__":
    main()
