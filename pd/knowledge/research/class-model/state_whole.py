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
    "回揺": ("M150,330 C160,250 230,205 326,204", BLUE, 180, 206, "end", ["大きいずれが、", "門を越えて届く"]),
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
        path, col, x, y, an, lines = ROUTE[m["from"] + m["to"]]
        dash = " stroke-dasharray='7 5'" if m.get("read") else ""
        p.append(f"<path d='{path}' fill='none' stroke='{col}' stroke-width='2.2'{dash} marker-end='url(#b)'/>")
    for m in d["moves"]:
        path, col, x, y, an, lines = ROUTE[m["from"] + m["to"]]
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
    assert {m["from"] + m["to"] for m in d["moves"]} == set(ROUTE)
    pairs = [x["src"] for k in ("moves", "wraps", "cases") for x in d[k]]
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
    rows += "".join(f"<tr><th>例：{h(c['name'])}</th><td>五つの状態への当てはめ＊</td><td>{src(c)}</td></tr>" for c in d["cases"])
    (HERE / "STATE-whole.html").write_text(
        "<!DOCTYPE html><html lang='ja'><meta charset='utf-8'><meta name='viewport' content='width=device-width,initial-scale=1'><meta name='robots' content='noindex'>"
        f"<title>全体を包む状態遷移図（試作）</title><style>{CSS}</style><h1>全体を包む状態遷移図（試作）</h1>"
        "<p>守りと不安、受容、やり方の見直し、負債、集団の変化を、一つの動きの別々の現れとして見る。人にも、チームにも、プロジェクトにも当てられるかを試すための図で、人を判定する図ではない。</p>"
        "<p>五つの状態と、この包み方は、Claude の案。<b class='r'>＊と破線</b>は、元の文がその場面のことだけを書いていて、全体の動きに広げたのが Claude の読み。どの矢印も「移りうる」で、必ず移るとは書いていない。箱は区切りでなく、目印。青は動いていく矢印、赤は守りへ向かう矢印。守りは悪い状態ではない。</p>"
        + diagram(d) +
        "<h2>同じ一枚に、何が入るか</h2><p>当てはめは、どれも Claude の読み。似ていると見ているだけで、同じ法則だとは言っていない。元の話に無い所は「空」のまま残した。</p>"
        "<div class='wrap'><table><thead><tr><th>題材 ＼ 状態</th>" + "".join(f"<th>{h(s[1])}<small>{h(s[2])}</small></th>" for s in d["states"]) + f"</tr></thead><tbody>{cases}</tbody></table></div>"
        f"<h2>出どころ</h2><div class='wrap'><table class='l'><thead><tr><th>所</th><th>中身</th><th>元の文</th></tr></thead><tbody>{rows}</tbody></table></div></html>\n", encoding="utf-8")
    print(f"状態 {len(name)}、遷移 {len(d['moves'])}、例 {len(d['cases'])}、照らした文 {len(pairs)}、見つからない 0")


if __name__ == "__main__":
    main()
