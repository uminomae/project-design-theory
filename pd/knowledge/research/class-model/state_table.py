#!/usr/bin/env python3
"""state_table.json から、状態遷移の図と表（STATE-table.html）を作る。

    python3 pd/knowledge/research/class-model/state_table.py

引いた文が本文に無ければ、作らずに止まる。書かれていない升は「空」と出す。"""
import json
import sys
from html import escape as h
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from check_state_parts import missing  # noqa: E402

CSS = """body{font:16px/1.7 "Hiragino Sans","Noto Sans JP",sans-serif;color:#1b2430;background:#fff;margin:0 auto;padding:24px 16px 48px;max-width:1080px}
h1{font-size:1.5rem;line-height:1.4;margin:0 0 8px}h2{font-size:1.2rem;margin:40px 0 8px}h3{font-size:1.02rem;margin:28px 0 8px}table.l th:first-child{width:9em}table.l{min-width:640px}p{margin:8px 0}
.wrap{overflow-x:auto}svg{display:block;min-width:860px;width:100%;height:auto}
table{border-collapse:collapse;min-width:860px;width:100%;table-layout:fixed;font-size:.82rem;line-height:1.55}
th,td{border:1px solid #c3cbd6;padding:8px;vertical-align:top;text-align:left}thead th{background:#eef2f7}tbody th{background:#f7f9fc}
th small{font-weight:400;display:block;color:#4d5a6b}td.e{background:repeating-linear-gradient(45deg,#fff,#fff 6px,#f3f4f6 6px,#f3f4f6 12px);color:#6b7685;text-align:center;vertical-align:middle}
.m+.m{margin-top:8px;padding-top:8px;border-top:1px dashed #c3cbd6}.m b{display:block}.r{color:#8a4b00}
details{color:#4d5a6b}summary{cursor:pointer}"""


def move_text(m, names):
    to = "まま" if m["to"] == m["from"] else f"→ {names[m['to']]}" if m["to"] else "→ 行き先は空"
    return to + ("＊" if m.get("read") else "")


def table(mc):
    names = {s[0]: s[1] for s in mc["states"]}
    out = ["<div class='wrap'><table><thead><tr><th>いまの状態 ＼ きっかけ</th>" + "".join(f"<th>{h(e[1])}</th>" for e in mc["events"]) + "</tr></thead><tbody>"]
    empty = 0
    for s in mc["states"]:
        row = f"<tr><th>{h(s[1])}<small>{h(s[2])}</small></th>"
        for e in mc["events"]:
            ms = [m for m in mc["moves"] if (m["from"], m["on"]) == (s[0], e[0])]
            empty += not ms
            row += "<td class='e'>空</td>" if not ms else "<td>" + "".join(
                f"<div class='m'><b{' class=r' if m.get('read') else ''}>{h(move_text(m, names))}</b>{h(m['if'])}"
                f"<details><summary>出どころ</summary>{h(m['src'][0])}「{h(m['src'][1])}」</details></div>" for m in ms) + "</td>"
        out.append(row + "</tr>")
    n = len(mc["states"]) * len(mc["events"])
    return "".join(out) + f"</tbody></table></div><p>升 {n} のうち、書かれているもの {n - empty}、空 {empty}。</p>", n, empty


def diagram(mc):
    """状態を左から右へ並べ、上に進む矢印、下に戻る矢印、箱の下にとどまる理由を描く。"""
    st, ev = mc["states"], {e[0]: e[1] for e in mc["events"]}
    W, bw, y, bh = 1040, 150, 230, 64
    gap = (W - 40 - bw * len(st)) / (len(st) - 1)
    x = {s[0]: 20 + i * (bw + gap) for i, s in enumerate(st)}
    order = [s[0] for s in st]
    groups = {}
    for m in mc["moves"]:
        groups.setdefault((m["from"], m["to"]), []).append(m)
    o = []

    def text(cx, cy, lines, color="#1b2430", anchor="middle"):
        for i, l in enumerate(lines):
            o.append(f"<text x='{cx:.0f}' y='{cy + i * 17:.0f}' font-size='12.5' text-anchor='{anchor}' fill='{color}' paint-order='stroke' stroke='#fff' stroke-width='4'>{h(l)}</text>")

    def label(ms):
        """きっかけを一行、条件［ ］を次の行から。"""
        return [p for m in ms for p in [("＊" if m.get("read") else "") + short(ev[m["on"]])] + (wrap(f"［{m['if']}］") if m["if"] else [])]

    def short(s):
        return {"外からの刺激で、守りがはがれる": "外からの刺激", "共感・休息など、支えが来る": "支えが来る", "起きたことを、起きたこととして見られる": "現実を見られる",
                "人の良さを信じる気持ちが強まり、恐れが減る": "恐れが減る", "きっかけが書かれていない": "きっかけは空", "そのまま時が過ぎる": "時が過ぎる", "手がかりを渡されていない": "手がかりが無い", "同じずれが、直してもまた出る": "同じずれがまた出る", "つなぐ先が無くて止まる": "つなげずに止まる", "先に決めた条件に当たる": "決めた条件に当たる", "いつ移るかは、決められない": "いつかは空"}.get(s, s)

    up = down = 0
    for (a, b), ms in sorted(groups.items(), key=lambda g: abs(order.index(g[0][0]) - order.index(g[0][1])) if g[0][1] else 0):
        read = all(m.get("read") for m in ms)
        dash = " stroke-dasharray='6 5'" if read else ""
        cx = x[a] + bw / 2
        if a == b:
            o.append(f"<path d='M{cx - 22:.0f},{y + bh} c-4,34 48,34 44,3' fill='none' stroke='#6b7685' stroke-width='1.6'{dash} marker-end='url(#a)'/>")
            text(cx, y + bh + 46, label(ms), "#4d5a6b")
        elif b is None:
            first = a == order[0]
            nx, tx, an = (x[a] + 24, x[a], "start") if first else (x[a] + bw - 24, x[a] + bw, "end")
            lines = label(ms) + ["行き先は空"]
            o.append(f"<path d='M{nx:.0f},{y} v-50' fill='none' stroke='#6b7685' stroke-width='1.6' stroke-dasharray='2 5' marker-end='url(#a)'/>")
            text(tx, y - 62 - 17 * (len(lines) - 1), lines, "#4d5a6b", an)
        else:
            fwd = order.index(b) > order.index(a)
            span = abs(order.index(b) - order.index(a))
            sx, ex = (x[a] + bw - 18 - (span - 1) * 40, x[b] + 18 + (span - 1) * 40) if fwd else (x[a] + 14, x[b] + bw - 14)
            lines = label(ms)
            if fwd:
                top = y - 46 - (span - 1) * 85
                o.append(f"<path d='M{sx:.0f},{y} C{sx:.0f},{top} {ex:.0f},{top} {ex:.0f},{y - 3}' fill='none' stroke='#1f5fa8' stroke-width='2'{dash} marker-end='url(#a)'/>")
                peak = y - (y - top) * .75
                text((sx + ex) / 2, peak - 8 - 17 * (len(lines) - 1), lines, "#174a84")
            else:
                low = y + bh + 46
                o.append(f"<path d='M{sx:.0f},{y + bh} C{sx:.0f},{low} {ex:.0f},{low} {ex:.0f},{y + bh + 3}' fill='none' stroke='#a23b2a' stroke-width='2'{dash} marker-end='url(#a)'/>")
                text((sx + ex) / 2, y + bh + 56, lines, "#8a2f20")
    for s in st:
        o.append(f"<rect x='{x[s[0]]:.0f}' y='{y}' width='{bw}' height='{bh}' rx='14' fill='#eef4fb' stroke='#1b2430' stroke-width='1.6'/>"
                 f"<text x='{x[s[0]] + bw / 2:.0f}' y='{y + 38}' text-anchor='middle' font-size='16' font-weight='700' fill='#1b2430'>{h(s[1])}</text>")
    return (f"<div class='wrap'><svg viewBox='0 0 {W} 420' role='img' aria-label='{h(mc['title'])}の状態遷移図' font-family='Hiragino Sans, Noto Sans JP, sans-serif'>"
            "<defs><marker id='a' viewBox='0 0 10 10' refX='8' refY='5' markerWidth='7' markerHeight='7' orient='auto-start-reverse'><path d='M0,0 L10,5 L0,10 z' fill='context-stroke'/></marker></defs>"
            + "".join(o) + "</svg></div>")


def svg(height, label, parts):
    return (f"<div class='wrap'><svg viewBox='0 0 1040 {height}' role='img' aria-label='{h(label)}' font-family='Hiragino Sans, Noto Sans JP, sans-serif'>"
            "<defs><marker id='b' viewBox='0 0 10 10' refX='8' refY='5' markerWidth='7' markerHeight='7' orient='auto'><path d='M0,0 L10,5 L0,10 z' fill='context-stroke'/></marker></defs>"
            + "".join(parts) + "</svg></div>")


def txt(x, y, s, size=12.5, color="#1b2430", weight=400, anchor="middle"):
    return f"<text x='{x:.0f}' y='{y:.0f}' text-anchor='{anchor}' font-size='{size}' font-weight='{weight}' fill='{color}' paint-order='stroke' stroke='#fff' stroke-width='4'>{h(s)}</text>"


def box(x, y, w, bh, s, fill="#eef4fb", extra=""):
    return f"<rect x='{x:.0f}' y='{y}' width='{w}' height='{bh}' rx='14' fill='{fill}' stroke='#1b2430' stroke-width='1.6'{extra}/>" + (
        f"<text x='{x + w / 2:.0f}' y='{y + bh / 2 + 6:.0f}' text-anchor='middle' font-size='16' font-weight='700' fill='#1b2430'>{h(s)}</text>")


def links(data):
    """A と B のつながり：重なり（同じ時に、どこにいるか）と、動かし合い。"""
    A, B = data["machines"][:2]
    na, nb = ({s[0]: s[1] for s in m["states"]} for m in (A, B))
    bw, gap = 150, 62.5
    bx = {s[0]: 20 + i * (bw + gap) for i, s in enumerate(B["states"])}
    ax = {}
    for s in A["states"]:                       # A の箱は、重なる B の箱の真上に、その幅で置く
        xs = [bx[o["b"]] for o in data["overlap"] if o["a"] == s[0]]
        ax[s[0]] = (min(xs), max(xs) - min(xs) + bw)
    p = [txt(20, 20, "A　守りと不安", 14, "#4d5a6b", 700, "start"), txt(20, 292, "B　受容", 14, "#4d5a6b", 700, "start")]
    for o in data["overlap"]:
        c = bx[o["b"]] + bw / 2
        if o["a"]:
            dash = " stroke-dasharray='6 5'" if o.get("read") else ""
            p.append(f"<path d='M{c:.0f},96 V120 M{c:.0f},166 V196' stroke='#6a4c9c' stroke-width='3'{dash}/>")
        else:
            p.append(box(bx[o["b"]], 32, bw, 64, "空", "#f7f7f8", " stroke-dasharray='3 5'"))
        for i, l in enumerate(wrap(("＊" if o.get("read") else "") + o["say"], 11)):
            p.append(txt(c, 138 + i * 17, l, color="#53378a" if o["a"] else "#6b7685"))
    p += [box(x, 32, w, 64, na[k]) for k, (x, w) in ax.items()] + [box(x, 196, bw, 64, nb[k], "#f3f8ef") for k, x in bx.items()]
    fig1 = svg(306, "守りと不安の状態と、受容の状態の重なり", p)

    p = []
    for d, y0, x1, x2, col in (("AB", 24, 206, 830, "#1f5fa8"), ("BA", 24 + 58 * sum(m["dir"] == "AB" for m in data["drive"]) + 14, 830, 206, "#4b7a2b")):
        for i, m in enumerate([m for m in data["drive"] if m["dir"] == d]):
            y = y0 + i * 58 + 26
            dash = " stroke-dasharray='6 5'" if m.get("read") else ""
            p.append(f"<path d='M{x1},{y} H{x2}' stroke='{col}' stroke-width='2'{dash} marker-end='url(#b)'/>")
            p.append(txt(518, y - 8, f"{'＊' if m.get('read') else ''}{m['when']}　⇒　{m['then']}", 14, col, 600))
            p.append(txt(518, y + 17, m["who"], 11.5, "#4d5a6b"))
    H = 58 * len(data["drive"]) + 50
    p += [box(20, 16, 180, H - 32, "A　守りと不安"), box(840, 16, 180, H - 32, "B　受容", "#f3f8ef")]
    fig2 = svg(H, "守りと不安と、受容が、互いを動かす", p)

    def src(o):
        return f"<details open><summary>出どころ</summary>{h(o['src'][0])}「{h(o['src'][1])}」</details>" if o["src"] else ""
    rows = "".join(f"<tr><th>重なる</th><td>{h(nb[o['b']])} ＝ {h(na[o['a']]) if o['a'] else '空'}{'＊' if o.get('read') else ''}<br>{h(o['say'])}</td><td>{h(o['who'])}{src(o)}</td></tr>" for o in data["overlap"])
    rows += "".join(f"<tr><th>{'A が B を動かす' if m['dir'] == 'AB' else 'B が A を動かす'}</th><td>{h(m['when'])} ⇒ {h(m['then'])}{'＊' if m.get('read') else ''}</td><td>{h(m['who'])}{src(m)}</td></tr>" for m in data["drive"])
    return ("<h2>A と B のつながり</h2><p>二つは、順に並ぶのでなく、重なって動く。A は一人のその場の状態、B は一つの出来事についての状態なので、同じ人の中で、出来事の数だけ B がある（この持ち方は Claude の読み）。</p>"
            "<h3>1　どこで重なるか</h3>" + fig1 + "<h3>2　互いを、どう動かすか</h3>" + fig2 +
            "<p>守りがゆるむと受け容れやすくなり、受け容れると守りが要らなくなる。どちらが先かは論者で違うが、輪として見れば、どちらからでも入れる（輪と見るのは Claude の読み）。反対向きの輪もある。不安が高いままだと否認に戻り、守りが固いほど受け容れにくい。</p>"
            f"<h3>出どころ</h3><div class='wrap'><table class='l'><thead><tr><th>つながり</th><th>中身</th><th>誰の見方か・元の文</th></tr></thead><tbody>{rows}</tbody></table></div>")


def wrap(s, n=13):
    out = []
    while s:
        k = n
        while k < len(s) and (s[k] in "］、。／" or len(s) - k < 2):    # 行の頭に閉じ括弧や読点を置かない
            k += 1
        out.append(s[:k])
        s = s[k:]
    return out


def main():
    data = json.loads((HERE / "state_table.json").read_text(encoding="utf-8"))
    for mc in data["machines"]:
        st, ev = {s[0] for s in mc["states"]}, {e[0] for e in mc["events"]}
        assert all(m["from"] in st and m["on"] in ev and (m["to"] is None or m["to"] in st) for m in mc["moves"]), mc["id"]
    pairs = [m["src"] for mc in data["machines"] for m in mc["moves"]]
    pairs += [o["src"] for o in data["overlap"] + data["drive"] if o["src"]]
    bad = missing(pairs)
    if bad:
        raise SystemExit("本文に無い文：\n" + "\n".join(bad))
    body = []
    for mc in data["machines"]:
        t, n, empty = table(mc)
        print(f"{mc['id']}：遷移 {len(mc['moves'])}、升 {n}、空 {empty}")
        body.append(f"<h2>{h(mc['id'])}　{h(mc['title'])}</h2>{diagram(mc)}{t}")
        if mc["id"] == "B":
            body.append(links(data))
    (HERE / "STATE-table.html").write_text(
        "<!DOCTYPE html><html lang='ja'><meta charset='utf-8'><meta name='viewport' content='width=device-width,initial-scale=1'><meta name='robots' content='noindex'>"
        f"<title>状態遷移表（試作）</title><style>{CSS}</style><h1>状態遷移表（試作）</h1>"
        "<p>このサイトのページに書かれている移り変わりだけを、状態遷移表に置いたもの。書かれていない升は「空」のまま残した。人を判定する表ではない。</p>"
        "<p><b class='r'>＊と破線</b>は、行き先や置き場所が Claude の読み。青は進む向き、赤は戻る向き、灰はとどまる。［ ］は条件。どの矢印も「移りうる」で、必ず移るとは書かれていない。</p>"
        + "".join(body) + "</html>\n", encoding="utf-8")
    print(f"照らした文 {len(pairs)}、見つからない 0")


if __name__ == "__main__":
    main()
