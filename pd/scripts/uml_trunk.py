"""論の幹のモデル（trunk.json）から、活動図と根拠の表を作り、根拠が本文に残っているかを確かめる（設計書 DESIGN-page-kinds.md §8.10・2026-12-23）。

ページごとの印（uml_class_marks ほか）は「このページは何か」を書く。ページをまたぐ流れと、専用のページが無い部品
（自分・環境）は書けないので、別の一つのファイルに書く。ページの印は読みも変えもしない。

- 部品と線ごとに、固さ（本文・読み・仮）と、根拠（ページ・章の id・その章にある言い回し）を持つ。
- 描き方は UML 2.5.1 にあるものだけを使う（§8.11）：区画＝ActivityPartition、動き＝Action、もの＝CentralBufferNode、
  線＝InformationFlow（«flow» の破線。順や条件は言わない）か ControlFlow（区画の中の段の並び。実線）、見方と添え＝Comment。
  固さは線の形で分けず、宣言したステレオタイプ（site-about/uml-profile.json）の名で示す。色は補いで、色だけで意味を分けない。
- 図の位置は、段の並び（置き方）から計算する。座標は手で書かない。
- 検査：根拠の章と言い回しが公開の HTML にあるか・線の端の部品があるか・読みと仮に「読みの分」があるか・
  図と表が古くないか・番号が抜けていないか・図の語が、語・箱・線に重ならないか・
  « » の語が UML のキーワードか宣言したステレオタイプで、宣言した相手にだけ付いているか・線の両端が UML の決まりに合うか。

使い方：python3 -I pd/scripts/uml_trunk.py          図（trunk.svg）と表（TRUNK.md）を書く
        python3 -I pd/scripts/uml_trunk.py --check  確かめるだけ（合わなければ 1 で終わる）
自動の検査（scripts/check-uml-marks.py。check.sh から回る）は、problems() を呼ぶ。
"""
import html
import json
import re
import sys
from pathlib import Path
from urllib.parse import quote

REPO = Path(__file__).resolve().parent.parent.parent
DIR = REPO / "pd/knowledge/research/uml-trunk"
READER = REPO / "pd/reader"
SITE = "https://uminomae.github.io/project-design-theory/reader/"
FIRM = ("本文", "読み", "仮")
COLOR = {"本文": "currentColor", "読み": "var(--read,#b3420e)", "仮": "var(--tent,#6b3fa0)"}
DASH = ' stroke-dasharray="6 4"'  # UML が破線と決めている線（InformationFlow・注釈のつなぎ）にだけ使う
PROFILE = REPO / "pd/knowledge/research/site-about/uml-profile.json"
KEYWORDS = {"flow", "external"}  # この図で使う UML 2.5.1 のキーワード（附属書 C）
METACLASS = {"区画": "ActivityPartition", "動き": "Action", "もの": "CentralBufferNode"}
EDGE = {"情報の流れ": "InformationFlow", "制御の流れ": "ControlFlow"}
WHOLE = "全体"
CIRCLED = "①②③④⑤⑥⑦⑧⑨⑩⑪⑫⑬⑭⑮⑯⑰⑱⑲⑳"


def num(e):
    n = e.get("番号")
    return CIRCLED[n - 1] if n else ""


def label(e):
    return " ".join(x for x in (num(e), e.get("名", "")) if x)


def tag(e, *words):
    """« » の中身。UML のキーワードと、見せるステレオタイプ（本文は見せない）を並べる"""
    words = [*words, *([e["固さ"]] if e.get("固さ", "本文") != "本文" else [])]
    return "«" + ", ".join(words) + "»" if words else ""


def edge_tag(e):
    return tag(e, *(["flow"] if e["種"] == "情報の流れ" else []))


# ---- 検査 ----

def section(page, sid):
    """公開の HTML の、その id の章の文字。無ければ None"""
    f = READER / f"{page}.html"
    if not f.exists():
        return None
    s = re.sub(r"<(script|style)\b.*?</\1>", "", f.read_text(encoding="utf-8"), flags=re.S)
    m = re.search(r'<(\w+)[^>]*\bid="' + re.escape(sid) + r'"[^>]*>', s)
    if not m:
        return None
    rest = s[m.end():]
    if m.group(1) == "details":  # 章の枠：自分の見出しは飛ばす
        h = re.search(r"</summary>", rest)
        head, rest = (rest[:h.end()], rest[h.end():]) if h else ("", rest)
    else:
        head = ""
    end = re.search(r'<h[23]\b|<details class="sec"', rest)
    body = head + (rest[:end.start()] if end else rest)
    return re.sub(r"\s+", "", html.unescape(re.sub(r"<[^>]*>", "", body)))


def check(t):
    errs = []
    ids = [p["id"] for p in t["部品"]]
    everything = ids + [v["id"] for v in t["見方"]]
    for i in {x for x in everything if everything.count(x) > 1}:
        errs.append(f"id「{i}」が二つある")
    numbered = [x["番号"] for x in [t["全体"], *t["見方"], *t["線"]] if x.get("番号")]
    for n in {x for x in numbered if numbered.count(x) > 1}:
        errs.append(f"番号 {n} が二つある")
    for n in sorted(set(range(1, max(numbered) + 1)) - set(numbered)):
        errs.append(f"番号 {n} が抜けている（線か見方が消えた。わざと外したなら、番号を詰める）")
    placed = [i for row in t["置き方"]["段"] for i in row]
    lanes = {p["id"] for p in t["部品"] if p["種類"] == "区画"}
    for i in everything:
        if i not in lanes and placed.count(i) != 1:
            errs.append(f"「{i}」が、置き方の段に {placed.count(i)} 回ある（一回だけ置く）")
    for i in placed:
        if i not in everything:
            errs.append(f"置き方の段の「{i}」は、部品にも見方にも無い")
    for p in t["部品"]:
        if p.get("中") and p["中"] not in lanes:
            errs.append(f"部品「{p['名']}」の中「{p['中']}」という区画が無い")
        # 区画の中の部品は、区画か線の根拠で支える。区画と、区画の外の部品は、自分の根拠を持つ
        if not p.get("中") and not p.get("根拠"):
            errs.append(f"部品「{p['名']}」に根拠が無い")
    inside = {p["id"]: p.get("中", p["id"]) for p in t["部品"]}
    used = set()  # 区画をまたぐ線の、両端の区画
    for e in t["線"]:
        ends = {inside.get(e["から"]), inside.get(e["へ"])}
        used |= ends if len(ends) == 2 else set()
        for k in ("から", "へ"):
            if e[k] not in ids:
                errs.append(f"線 {label(e)} の{k}「{e[k]}」という部品が無い")
    kinds = {p["id"]: p["種類"] for p in t["部品"]}
    for p in t["部品"]:
        if p["種類"] not in METACLASS:
            errs.append(f"部品「{p['名']}」の種類は {'・'.join(METACLASS)} のどれか")
    for e in t["線"]:
        name = f"線 {label(e)}（{e['から']} → {e['へ']}）"
        if e.get("種") not in EDGE:
            errs.append(f"{name}：種は {'・'.join(EDGE)} のどれか")
        elif e["種"] == "制御の流れ" and any(kinds.get(e[k]) != "動き" for k in ("から", "へ")):
            errs.append(f"{name}：制御の流れは、動きと動きのあいだだけ（UML 2.5.1 §15.2.4・§15.7.9）")
        elif e["種"] == "情報の流れ" and not e.get("運ぶもの"):
            errs.append(f"{name}：情報の流れに「運ぶもの」が無い（UML 2.5.1 §20.2.1 の conveyed [1..*]）")
    declared = {x["名"]: x["拡張するもの"] for x in json.loads(PROFILE.read_text(encoding="utf-8"))["ステレオタイプ"]}
    for x, meta in [(t["全体"], "Activity"), *((v, "Comment") for v in t["見方"]), *((e, EDGE.get(e.get("種"))) for e in t["線"])]:
        if meta and meta not in declared.get(x.get("固さ"), []):
            errs.append(f"{label(x)}：«{x.get('固さ')}» を {meta} に付けることが、uml-profile.json に宣言されていない")
    for v in t["見方"]:
        for i in v["かかる所"]:
            if i != WHOLE and i not in ids:
                errs.append(f"見方「{v['名']}」のかかる所「{i}」という部品が無い")
    for i in sorted(lanes - used):
        errs.append(f"区画「{i}」と、ほかの区画をつなぐ線が一本も無い")
    for x in [t["全体"], *t["部品"], *t["見方"], *t["線"]]:
        name = label(x) or f"{x.get('から')} → {x.get('へ')}"
        if "種類" not in x:
            if x.get("固さ") not in FIRM:
                errs.append(f"{name}：固さは {'・'.join(FIRM)} のどれか")
            elif x["固さ"] != "本文" and not x.get("読みの分"):
                errs.append(f"{name}：{x['固さ']}なのに「読みの分」が無い")
            if not x.get("根拠"):
                errs.append(f"{name}：根拠が無い")
        if x.get("page") and not (READER / f"{x['page']}.html").exists():
            errs.append(f"{name}：ページ {x['page']}.html が無い")
        for g in x.get("根拠", []):
            body = section(g["page"], g["章"])
            if body is None:
                errs.append(f"{name}：根拠の章が無い（{g['page']}.html#{g['章']}）")
            elif re.sub(r"\s+", "", g["語"]) not in body:
                errs.append(f"{name}：章に言い回しが無い（{g['page']}.html#{g['章']}「{g['語']}」）")
    return errs


# ---- 図 ----

W, X0, X1, C0, C1 = 520, 62, 458, 72, 412
LEFT, RIGHT = 34, 490
NAME = 36  # 区画の名の箱の幅（右の端に置く）


def width(s, size):
    k = sum(1 for c in s if ord(c) <= 0x2000)  # 小数を一字ずつ足さない（uml_class_marks.ems と同じわけ）
    return (len(s) - k) * size + k * size * .58


def wrap(s, size, w):
    out = [""]
    for c in s:
        if width(out[-1] + c, size) > w:
            out.append("")
        out[-1] += c
    return out


def esc(s):
    return html.escape(s, quote=True)


def draw(t):
    """SVG の文字列と、語の重なりの一覧を返す"""
    parts = {p["id"]: p for p in t["部品"]}
    views = {v["id"]: v for v in t["見方"]}
    route, side = t["置き方"].get("通り道", {}), t["置き方"].get("語の側", {})
    way_of = lambda e: route.get(str(e.get("番号")))
    lane_of = {i: p.get("中", i) for i, p in parts.items()}
    under = {lane_of[e["から"]] for e in t["線"] if way_of(e) == "下"}
    named = [{e["から"], e["へ"]} for e in t["線"] if label(e) and not way_of(e)]
    chain = [{e["から"], e["へ"]} for e in t["線"] if not way_of(e)]  # まっすぐ結ぶ線
    # 段を区画ごとに束ねる。見方の段は、かかる部品の区画に入る
    groups = []
    for row in t["置き方"]["段"]:
        first = row[0]
        lane = lane_of[first] if first in parts else lane_of[next(i for i in views[first]["かかる所"] if i != WHOLE)]
        if groups and groups[-1][0] == lane:
            groups[-1][1].append(row)
        else:
            groups.append((lane, [row]))

    box, band, note, y = {}, {}, {}, 48
    for lane, rows in groups:
        extra = parts[lane].get("添え")
        if parts[lane]["種類"] != "区画":
            box[lane] = band[lane] = (C0, y, 180, 46)
            if extra:
                note[lane] = (C0 + 204, y, 180, 46)
            y += 46 + 72
            continue
        top, y = y, y + 16
        for row in rows:
            h = 42 if row[0] not in views else 46 if any(tag(views[i]) for i in row) else 32
            gap = 100 if any(n <= set(row) for n in named) else 20  # 横の線に番号や名があれば、あいだを空ける
            w = (C1 - C0 - gap * (len(row) - 1)) / len(row)
            for k, i in enumerate(row):
                box[i] = (C0 + k * (w + gap), y, t["置き方"].get("幅", {}).get(i, w), h)
            y += h + 16
            if any(len(n & set(row)) == 1 and n <= set(row) | set(below) for n in chain for below in rows[rows.index(row) + 1:][:1]):
                y += 14  # 次の段へ矢印が通る
        if lane in under:
            y += 48
        if extra:
            note[lane] = (C0, y, min(width(extra, 13) + 28, C1 - C0), 30)
            y += 42
        y = max(y, top + 92)
        box[lane] = band[lane] = (X0, top, X1 - X0, y - top)
        y += 72
    y -= 48
    bar = {}
    for v in t["見方"]:
        if WHOLE in v["かかる所"]:
            bar[v["id"]] = (X0, y, X1 - X0, 34)
            y += 46
    H = y + 12

    o, texts, lines, boxes = [], [], [], [(i, b) for i, b in box.items() if parts.get(i, {}).get("種類") != "区画"]
    boxes += [(i + "（全体）", b) for i, b in bar.items()] + [(i + "（添え）", b) for i, b in note.items()]
    boxes += [(i + "（区画の名）", (b[0] + b[2] - NAME, b[1], NAME, b[3])) for i, b in band.items() if parts[i]["種類"] == "区画"]

    def text(x, y, s, size=16, anchor="start", bold=False, firm="本文", free=True):
        if not s:
            return ""
        w = width(s, size)
        x0 = x - {"start": 0, "middle": w / 2, "end": w}[anchor]
        if free:
            texts.append((s, (x0, y - size * .85, w, size)))
        if x0 < 0 or x0 + w > W:
            texts.append((s + "（図の外へ出る）", None))
        weight = ' font-weight="700"' if bold else ""
        return (f'<text x="{x:g}" y="{y:g}" font-size="{size}" text-anchor="{anchor}"'
                f'{weight} stroke="none" style="fill:{COLOR[firm]}">{esc(s)}</text>')

    def two(x, y, e, anchor):  # 線の語：上の行に « »、下の行に番号と名
        return text(x, y - 7, edge_tag(e), 13, anchor, firm=e["固さ"]) + text(x, y + 11, label(e), 16, anchor, firm=e["固さ"])

    def link(x, body):
        return f'<a href="{SITE}{x["page"]}.html" target="_blank" rel="noopener">{body}</a>' if x.get("page") else body

    def rect(b, r=0):
        return f'<rect x="{b[0]:g}" y="{b[1]:g}" width="{b[2]:g}" height="{b[3]:g}" rx="{r}" style="fill:var(--box,#fff)"/>'

    def comment(b, rows, firm="本文"):  # 注釈（Comment）：右上の角を折った四角
        x, y, w, h = b
        x1, y1 = x + w, y + h
        size = 14
        for s in rows:
            while width(s, size) > w - 16 and size > 13:
                size -= 1
            if width(s, size) > w - 6:
                texts.append((s + "（注釈に入らない）", None))
        step = size + 4
        y0 = y + h / 2 - step * (len(rows) - 1) / 2 + size * .36
        return (f'<path d="M{x:g} {y:g}H{x1 - 10:g}L{x1:g} {y + 10:g}V{y1:g}H{x:g}Z" style="fill:var(--box,#fff);stroke:{COLOR[firm]}"/>'
                f'<path d="M{x1 - 10:g} {y:g}V{y + 10:g}H{x1:g}" style="stroke:{COLOR[firm]}"/>'
                + "".join(text(x + w / 2, y0 + k * step, s, size, "middle", firm=firm, free=False) for k, s in enumerate(rows)))

    def anchor_line(d, firm="本文"):  # 注釈と、付いている相手のつなぎ（矢じりは無い）
        return f'<path d="{d}"{DASH} style="stroke:{COLOR[firm]}"/>'

    o.append(f'<rect x="6" y="6" width="{W - 12}" height="{H - 12:g}" rx="10"/>')
    whole = t["全体"]
    o.append(link(whole, text(18, 30, " ".join(x for x in (tag(whole), label(whole)) if x), 15, firm=whole["固さ"])))
    for lane, _ in groups:
        p, b = parts[lane], band[lane]
        if p["種類"] != "区画":
            continue
        x1, y1 = b[0] + b[2], b[1] + b[3]
        o.append(f'<path d="M{b[0]} {b[1]:g}H{x1}M{b[0]} {y1:g}H{x1}"/>')  # 区画：平行な二本の線と、端の名の箱
        o.append(f'<rect x="{x1 - NAME}" y="{b[1]:g}" width="{NAME}" height="{b[3]:g}"/>')
        rows, cy = ([(13, "«external»", 12)] if p.get("外") else []) + [(29 if p.get("外") else 24, p["名"], 16)], b[1] + b[3] / 2
        for dx, s, size in rows:
            x = x1 - NAME + dx
            if width(s, size) > b[3] - 4:
                texts.append((s + "（区画の名の箱に入らない）", None))
            o.append(f'<text x="{x:g}" y="{cy:g}" font-size="{size}" text-anchor="middle" transform="rotate(-90 {x:g} {cy:g})"'
                     f' stroke="none" style="fill:currentColor">{esc(s)}</text>')

    for v in t["見方"]:
        for i in v["かかる所"]:
            if i == WHOLE:
                q = bar[v["id"]]
                o.append(anchor_line(f"M{W / 2:g} {q[1] + q[3]:g}V{H - 6:g}", v["固さ"]))
                continue
            a, b = box[v["id"]], box[i]
            ax = min(max(b[0] + b[2] / 2, a[0]), a[0] + a[2])
            bx = min(max(ax, b[0]), b[0] + b[2])
            above = a[1] < b[1]  # 注釈が、相手の上の段にある
            ay, by = (a[1] + a[3], b[1]) if above else (a[1], b[1] + b[3])
            if ax != bx:  # 隣の列：角と角を斜めに結ぶ
                ay, bx = ay + (0 if above else 10), b[0] + b[2] - (10 if ax > bx else -10)
            o.append(anchor_line(f"M{ax:g} {ay:g}L{bx:g} {by:g}", v["固さ"]))

    mid = lambda b: (b[0] + b[2] / 2, b[1] + b[3] / 2)
    for e in t["線"]:
        a, b, f = box[e["から"]], box[e["へ"]], e["固さ"]
        way = way_of(e)
        la, lb = lane_of[e["から"]], lane_of[e["へ"]]
        if way in ("左", "右"):
            x = LEFT if way == "左" else RIGHT
            edge = (lambda q: q[0]) if way == "左" else (lambda q: q[0] + q[2])
            y0, y1 = mid(a)[1], mid(b)[1]
            d = f"M{edge(a):g} {y0:g}H{x}V{y1:g}H{edge(b):g}"
            up = band[min(la, lb, key=lambda i: band[i][1])]  # 上の区画のすぐ下のすき間に語を置く
            o.append(two(x + 8 if way == "左" else x - 8, up[1] + up[3] + 36, e, "start" if way == "左" else "end"))
        elif way in ("内", "内の外"):  # 区画の中で、部品の右を回って上へ戻る
            out = way == "内の外"
            x = C1 - 8 if out else a[0] + a[2] + 20
            y0, y1 = a[1] + a[3] * (.75 if out else .3), mid(b)[1]
            d = f"M{a[0] + a[2]:g} {y0:g}H{x:g}V{y1:g}H{b[0] + b[2]:g}"
            head, _, tail = label(e).partition("・")  # 狭いので、・で二行に分ける
            rows = [(edge_tag(e), 13), (head, 16)] + ([("・" + tail, 16)] if tail else [])
            top = (y0 + y1) / 2 - 9 * len(rows) + 14
            o += [text(x + (-8 if out else 8), top + 18 * k, s, size, "end" if out else "start", firm=f) for k, (s, size) in enumerate(rows)]
        elif way == "下":
            low = max(a[1] + a[3], b[1] + b[3])
            d = f"M{mid(a)[0]:g} {a[1] + a[3]:g}V{low + 18:g}H{mid(b)[0]:g}V{b[1] + b[3]:g}"
            o.append(two((mid(a)[0] + mid(b)[0]) / 2, low + 42, e, "middle"))
        elif la == lb and a[0] == b[0]:  # 同じ区画の、上下に並ぶ部品
            x = mid(a)[0]
            y0, y1 = (a[1] + a[3], b[1]) if a[1] < b[1] else (a[1], b[1] + b[3])
            d = f"M{x:g} {y0:g}V{y1:g}"
            o.append(two(x + 8, (y0 + y1) / 2, e, "start"))
        elif la == lb:
            yy = mid(a)[1]
            x0, x1 = (a[0] + a[2], b[0]) if a[0] < b[0] else (a[0], b[0] + b[2])
            d = f"M{x0:g} {yy:g}H{x1:g}"
            o.append(text((x0 + x1) / 2, yy - 7, edge_tag(e), 13, "middle", firm=f))
            o.append(text((x0 + x1) / 2, yy + 20, label(e), 16, "middle", firm=f))
        else:  # 上下に隣り合う区画：狭いほうの部品の真ん中を通す
            x = mid(min(a, b, key=lambda q: q[2]))[0]
            down = a[1] < b[1]
            y0, y1 = (a[1] + a[3], b[1]) if down else (a[1], b[1] + b[3])
            d = f"M{x:g} {y0:g}V{y1:g}"
            p, q = (band[la], band[lb]) if down else (band[lb], band[la])
            left = side.get(str(e.get("番号"))) == "左"
            o.append(two(x - 8 if left else x + 8, (p[1] + p[3] + q[1]) / 2, e, "end" if left else "start"))
        px = py = None  # 線の一区切りずつを、語との重なりを見るために持つ
        for c, v in re.findall(r"([MHV])([-\d. ]+)", d):
            v = [float(n) for n in v.split()]
            nx, ny = v if c == "M" else (v[0], py) if c == "H" else (px, v[0])
            if c != "M":
                lines.append((label(e) or f"{e['から']} → {e['へ']}", (min(px, nx), min(py, ny), abs(nx - px), abs(ny - py))))
            px, py = nx, ny
        dash = DASH if e["種"] == "情報の流れ" else ""
        o.append(f'<path d="{d}"{dash} style="stroke:{COLOR[f]}" marker-end="url(#tk-{FIRM.index(f)})"/>')

    for i, b in box.items():
        if i in views:
            v = views[i]
            o.append(link(v, comment(b, [x for x in (tag(v), label(v)) if x], v["固さ"])))
        elif parts[i]["種類"] != "区画":
            x, size = parts[i], 16
            while width(x["名"], size) > b[2] - 8 and size > 13:
                size -= 1
            if width(x["名"], size) > b[2] - 4:
                texts.append((x["名"] + "（箱に入らない）", None))
            cx, cy = mid(b)
            o.append(link(x, rect(b, 14 if x["種類"] == "動き" else 0) + text(cx, cy + size * .36, x["名"], size, "middle", free=False)))
    for i, b in note.items():
        o.append(comment(b, wrap(parts[i]["添え"], 13, b[2] - 20)))
        if parts[i]["種類"] != "区画":
            o.append(anchor_line(f"M{box[i][0] + box[i][2]:g} {mid(b)[1]:g}H{b[0]:g}"))
    for i, b in bar.items():
        v = views[i]
        o.append(link(v, comment(b, [" ".join(x for x in (tag(v), label(v)) if x) + "（全体を横断する見方）"], v["固さ"])))

    def hit(p, q):
        return p[0] < q[0] + q[2] and q[0] < p[0] + p[2] and p[1] < q[1] + q[3] and q[1] < p[1] + p[3]
    bad = [s for s, b in texts if b is None]
    real = [(s, b) for s, b in texts if b]
    for k, (s, b) in enumerate(real):
        bad += [f"「{s}」と「{s2}」が重なる" for s2, b2 in real[k + 1:] if hit(b, b2)]
        bad += [f"「{s}」と箱 {i} が重なる" for i, b2 in boxes if hit(b, b2)]
        bad += [f"「{s}」と線「{i}」が重なる" for i, b2 in lines if hit(b, b2)]

    for i, b in note.items():
        bad += [f"線「{n}」が注釈 {i}（添え）の裏を通る" for n, b2 in lines if hit(b2, b)]

    # 矢じりは開いた形（ActivityEdge は §15.2.4、InformationFlow は Dependency と同じ §7.7.4）
    heads = "".join(f'<marker id="tk-{k}" viewBox="0 0 12 12" refX="10" refY="6" markerWidth="8" markerHeight="8" orient="auto">'
                    f'<path d="M1 1L10 6L1 11" fill="none" stroke-width="1.6" style="stroke:{COLOR[f]}"/></marker>' for k, f in enumerate(FIRM))
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H:g}" role="img" aria-label="{esc(t["見せる一点"])}" '
           f'fill="none" stroke="currentColor" stroke-width="1.6" font-family="sans-serif">\n<defs>{heads}</defs>\n'
           + "\n".join(x for x in o if x) + "\n</svg>\n")
    known = KEYWORDS | {x["名"] for x in json.loads(PROFILE.read_text(encoding="utf-8"))["ステレオタイプ"]}
    words = {w.strip() for g in re.findall("«([^»]*)»", svg) for w in g.split(",")}
    bad += [f"«{w}» は、UML のキーワードでも、宣言したステレオタイプでもない" for w in sorted(words - known)]
    return svg, bad


# ---- 根拠の表 ----

def table(t):
    name = {p["id"]: p["名"] for p in t["部品"]} | {WHOLE: "全体"}
    rows = []
    for x in [t["全体"], *t["見方"], *t["線"]]:
        if "から" in x:
            what = f"{name[x['から']]} → {name[x['へ']]}" + (f"：{x['名']}" if x.get("名") else "")
            what += f"<br>{EDGE[x['種']]}" + (f"（運ぶもの：{x['運ぶもの']}）" if x.get("運ぶもの") else "")
        elif "かかる所" in x:
            what = f"{x['名']} ― {'／'.join(name[i] for i in x['かかる所'])}<br>Comment"
        else:
            what = x["名"] + "<br>Activity"
        src = "<br>".join(f"[{g['page']}#{g['章']}]({SITE}{g['page']}.html#{quote(g['章'])})「{g['語']}」" for g in x["根拠"])
        rows.append((x.get("番号") or 99, f"| {num(x)} | {what} | {x['固さ']} | {src} | {x.get('読みの分', '')} |"))
    rows.sort(key=lambda r: r[0])
    return ("# 論の幹：線と根拠の表\n\n"
            "`trunk.json` から `pd/scripts/uml_trunk.py` が作る。手で直さない。\n\n"
            f"状態：{t['状態']}\n\n見せる一点：{t['見せる一点']}\n\n![論の幹の活動図](trunk.svg)\n\n"
            "| 番号 | 線・見方（UML の要素） | 固さ（ステレオタイプ） | 根拠（本文の章と言い回し） | Claude の読みの分 |\n|---|---|---|---|---|\n"
            + "\n".join(r for _, r in rows) + "\n")


def load():
    return json.loads((DIR / "trunk.json").read_text(encoding="utf-8"))


def problems(t, write=False):
    """合わないものの一覧。write なら、図と表を書いてから、残った合わないものを返す"""
    errs = check(t)
    if errs:  # 部品の欠けたモデルから図は描けない
        return errs
    svg, bad = draw(t)
    errs = [f"図：{b}" for b in bad]
    for f, s in {"trunk.svg": svg, "TRUNK.md": table(t)}.items():
        if write:
            (DIR / f).write_text(s, encoding="utf-8")
        elif not (DIR / f).exists() or (DIR / f).read_text(encoding="utf-8") != s:
            errs.append(f"{f} が古い（python3 -I pd/scripts/uml_trunk.py で作り直す）")
    return errs


def main(argv):
    t = load()
    errs = problems(t, write="--check" not in argv)
    if errs:
        print("ERROR: 論の幹\n- " + "\n- ".join(errs))
        return 1
    n = {f: sum(x["固さ"] == f for x in [t["全体"], *t["見方"], *t["線"]]) for f in FIRM}
    print(f"OK：論の幹　部品 {len(t['部品'])}・線 {len(t['線'])}・見方 {len(t['見方'])}（" + "・".join(f"{k} {v}" for k, v in n.items()) + "）")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
