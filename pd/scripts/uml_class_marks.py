"""概念ページの UML の印から、その概念の Class の図（クラス図の SVG）を描く（試し・枝 claude/uml-model・2026-12-17）。

概念ページを一つの Class と見て、正本 md に置いた印から、定義の図を機械で描く。手で図を頼む代わりに、印が図の正本になる。
印は一行の HTML の注で、組み立て（concept_pages_markup）がページから消す。

- <!--UML:class 名前-->：このページが形にする Class（«manifest»）。ページに一つ。
  <!--UML:class 名前 | abstract-->：一般の語そのものを形にする（標準ライブラリのページ）。名を斜体にし {abstract} を添える。
- <!--UML:general 一般の語 | 読み-->：Generalization。この Class は、何の一種か。
- <!--UML:attr 名 | 中身 | 種類-->：属性。種類（任意）は «» に入れて添える（たとえば、教科書の事実・模式図の約束・たとえ）。
- <!--UML:assoc 相手 | 中身-->：Association。サイトの論の、ほかの Class とのつながり。
- <!--UML:distinct 相手 | 中身-->：取り違えやすい隣の語との区別（«区別» はこのサイトの印の案で、UML の標準の印ではない）。
- <!--UML:constraint 文-->：Constraint。図では { } に入れて注の箱に並べる。
- <!--UML:genset 集合の名 | 下位1・下位2・… | 強める下位-->：GeneralizationSet。下位の分け方。既定は {incomplete, overlapping}
  （分類には収まらない所が必ず出る・分けた数を前もって決めない）。
- <!--UML:instance 名 | 枠=値・枠=値 | 種類-->：InstanceSpecification。この Class の実例。図では下の段に、名に下線を引いて並べる。
- 部品の印 <!--CP:five-stages--> と <!--CP:stage-reception--> があれば、サイト共通の二つの «interface» を実現する、と描く。
  印のすぐ下が「🚧」なら工事中、「該当無し」なら該当無し、最初の文が保留を言うなら保留と、箱の下に添える（実現の線は、どれでも描く）。

使い方：python3 -I pd/scripts/uml_class_marks.py pd/knowledge/research/<page>/READER-<page>.md <出力の svg>
"""
import html
import re
import sys
from pathlib import Path

MARK = re.compile(r"<!--UML:([a-z]+) (.*?)-->")
# 印の近い形（2026-12-18）：<!-- と UML のあいだの空白・小文字の uml・全角のコロン・種類の大文字・種類のあとの空白の欠け。
# 決まりの形（MARK）に合わないと、組み立ては黙って印を捨てるので、見つけたら止める
NEAR = re.compile(r"<!--\s*uml\s*[:：]\s*[^\s>]*", re.I)
STRICT_HEAD = re.compile(r"<!--UML:[a-z]+ ")
# 種類ごとの、| で区切る欄の数の最小と最大（設計書 §8.5 の印の一覧。scripts/check-uml-marks.py もここを引く）
FIELDS = {"class": (1, 2), "general": (1, 2), "attr": (2, 3), "assoc": (1, 2), "distinct": (1, 2),
          "constraint": (1, 1), "genset": (2, 3), "instance": (2, 3),
          "operations": (1, 1),  # やり方のページの印（§8.6）
          "interface": (1, 1), "tests": (1, 2), "instances": (1, 2), "slot": (1, 1)}  # アダプタ・テストコード・記録（§8.7）
INTERFACES = [("five-stages", "創造の5段階"), ("stage-reception", "段階の受け取られ方")]

INK = "#0f172a"
MID = "#334155"
MUTE = "#94a3b8"
NAVY = "#2e3a6e"
FONT = "Hiragino Kaku Gothic ProN, Noto Sans JP, Meiryo, sans-serif"


def near_marks(md):
    """決まりの形に合わない、近い形の印を返す（見本の文字の並び）。全角の ｜ で区切った欄も、一つの欄にまとまってしまうので返す。"""
    out = []
    for x in NEAR.finditer(md):
        if not STRICT_HEAD.match(md, x.start()):
            out.append(md[x.start():x.start() + 40].split("\n")[0])
    for body in re.findall(r"<!--UML:(.*?)-->", md, re.S):
        if "｜" in body:
            out.append(f"<!--UML:{body[:40]}-->（全角の ｜ で区切っている）")
    return out


def check_near(md):
    near = near_marks(md)
    if near:
        raise ValueError("UML の印の形が決まりと違う（<!--UML:種類 中身-->・種類は小文字・欄は半角の | で区切る）：" + "・".join(near))


def parse(md):
    check_near(md)
    m = {"class": None, "general": [], "attr": [], "assoc": [], "distinct": [], "constraint": [], "genset": [], "instance": []}
    for kind, body in MARK.findall(md):
        if kind not in m:
            raise ValueError(f"<!--UML:{kind} …--> は知らない印")
        parts = [x.strip() for x in body.split("|")]
        lo = FIELDS[kind][0]
        if len(parts) < lo or not all(parts[:lo]):
            raise ValueError(f"<!--UML:{kind} {body.strip()[:40]}--> の欄が足りない（| で区切る欄が {lo} つは要る）")
        if kind == "class":
            if m["class"]:
                raise ValueError("<!--UML:class …--> がページに二つある")
            m["class"] = parts[0]
            m["abstract"] = len(parts) > 1 and parts[1] == "abstract"
        elif kind == "constraint":
            m["constraint"].append(parts[0])
        elif kind == "attr":
            m["attr"].append((parts[0], parts[1] if len(parts) > 1 else "", parts[2] if len(parts) > 2 else ""))
        elif kind == "instance":
            m["instance"].append((parts[0], [x.strip() for x in parts[1].split("・")] if len(parts) > 1 else [], parts[2] if len(parts) > 2 else ""))
        elif kind == "genset":
            m["genset"].append((parts[0], [x.strip() for x in parts[1].split("・")], parts[2] if len(parts) > 2 else ""))
        else:
            m[kind].append((parts[0], parts[1] if len(parts) > 1 else ""))
    m["interfaces"] = [(ja, state(md, cid)) for cid, ja in INTERFACES if f"<!--CP:{cid}-->" in md]
    if not m["class"]:
        raise ValueError("<!--UML:class …--> が無い")
    return m


def state(md, cid):
    """部品の印のすぐ下の段から、章の状態を読む：工事中（🚧）・該当無し・中身あり（空の文字列）"""
    rest = md.split(f"<!--CP:{cid}-->", 1)[1]
    for ln in rest.splitlines():
        ln = ln.strip()
        if not ln or ln.startswith("<!--"):
            continue
        if ln.startswith("🚧"):
            return "工事中"
        if ln.startswith("該当無し"):
            return "該当無し"
        if "保留" in ln.split("。")[0]:  # 材料を置き、当てはめを保留している（最初の文で言う）
            return "保留"
        return ""
    return ""


def esc(s):
    return html.escape(s, quote=True)


def text(x, y, s, size=22, anchor="middle", weight=None, fill=INK):
    w = f' font-weight="{weight}"' if weight else ""
    return f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}" fill="{fill}"{w}>{esc(s)}</text>'


def box(x, y, w, h, fill="#ffffff", stroke=MID, sw=2, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{d}/>'


def line(pts, marker=None, dash=None, stroke=MID):
    """折れ線。矢印の先は marker でなく path で描く（小窓・拡大は写しから id を外すので、marker は消える）"""
    import math
    d = f' stroke-dasharray="{dash}"' if dash else ""
    (x1, y1), (x2, y2) = pts[-2], pts[-1]
    a = math.atan2(y2 - y1, x2 - x1)
    L, Wd = 16, 8
    bx, by = x2 - L * math.cos(a), y2 - L * math.sin(a)
    px, py = -math.sin(a) * Wd, math.cos(a) * Wd
    pts2 = list(pts)
    if marker == "tri":
        pts2[-1] = (round(bx, 1), round(by, 1))  # 白抜きの三角の中に線を入れない
    p = " ".join(f"{x},{y}" for x, y in pts2)
    out = f'<polyline points="{p}" fill="none" stroke="{stroke}" stroke-width="2"{d}/>'
    tip = f"{x2},{y2}"
    l1 = f"{bx + px:.1f},{by + py:.1f}"
    r1 = f"{bx - px:.1f},{by - py:.1f}"
    if marker == "tri":
        out += f'<path d="M{tip} L{l1} L{r1} Z" fill="#ffffff" stroke="{stroke}" stroke-width="2"/>'
    elif marker == "open":
        out += f'<path d="M{l1} L{tip} L{r1}" fill="none" stroke="{stroke}" stroke-width="2"/>'
    return out


def draw(m):
    W = 1200
    out = []
    # 中央：一般の語 → Class
    cx, cw = 600, 380
    top = 30
    if m["general"]:
        g, gread = m["general"][0]
        out.append(box(cx - 130, top, 260, 60))
        out.append(text(cx, top + 25, "（一般の語）", 16, fill=MID))
        out.append(text(cx, top + 48, g, 22))
        gy = top + 60
        top += 160  # 一般の語の箱と Class の箱のあいだに、「このページ」の箱を置く間（判断 j6・2026-12-18）
    else:
        top += 80  # Class の箱の上に「このページ」の箱を置く間（判断 j6・2026-12-18）
    attrs = m["attr"]
    ch = 66 + 34 * max(1, len(attrs)) + 12
    longest = max([len(m["class"]) * 26 + 36] + [(len(a) + len(v) + 1) * 19 + 36 + ((len(k) + 2) * 14 + 24 if k else 0) for a, v, k in attrs])
    cw = min(max(380, longest), 600)
    nleft = len(m["assoc"]) + len(m["distinct"])
    if nleft > 5:  # 左の列が長いときは、クラスの箱を列の中ほどへ下げて、線を広げる
        top = max(top, 40 + nleft * 60 / 2 - ch / 2)
    out.append(box(cx - cw / 2, top, cw, ch, fill="#eef0f7", stroke=NAVY, sw=3))
    # «manifest» は箱の頭に書かず、「このページ」から Class への点線の矢に付ける（判断 j6・2026-12-18。下の右の列で描く）
    if m.get("abstract"):
        out.append(text(cx, top + 22, "{abstract}", 14, fill=MID))
        out.append(f'<text x="{cx}" y="{top + 54}" font-size="26" text-anchor="middle" font-weight="700" font-style="italic" fill="{INK}">{esc(m["class"])}</text>')
    else:
        out.append(text(cx, top + 44, m["class"], 26, weight="700"))
    # このページ（成果物）が Class を形にする：「このページ」の箱から、箱の上の辺へ «manifest» の点線の矢（判断 j6・2026-12-18）。
    # 置くのは Class の箱の左上。上の一般の語の箱と汎化の矢より左、左の列からの線より右で、どの図でも空いている
    px = cx - cw / 2
    out.append(box(px, top - 78, 150, 38, stroke=MID))
    out.append(text(px + 75, top - 53, "このページ", 16))
    out.append(line([(px + 75, top - 40), (px + 75, top)], marker="open", dash="6 5"))
    out.append(text(px + 85, top - 16, "«manifest»", 14, anchor="start", fill=MID))
    out.append(f'<line x1="{cx - cw / 2}" y1="{top + 68}" x2="{cx + cw / 2}" y2="{top + 68}" stroke="{NAVY}" stroke-width="2"/>')
    for i, (a, v, k) in enumerate(attrs):
        ay = top + 98 + 34 * i
        out.append(text(cx - cw / 2 + 18, ay, f"{a}：{v}", 19, anchor="start"))
        if k:
            out.append(text(cx + cw / 2 - 14, ay, f"«{k}»", 14, anchor="end", fill=MID))
    if m["general"]:
        out.append(line([(cx, top), (cx, gy)], marker="tri"))
        # 読みの文は矢印の右に置く。右の実現の線に届くなら、その手前で折り返す
        room = (max(890, cx + cw / 2 + 15) - 12 - (cx + 16)) if m["interfaces"] else (W - 20 - (cx + 16))
        n = max(8, int(room // 16))
        rows = [gread[i:i + n] for i in range(0, len(gread), n)]
        for i, r in enumerate(rows):
            out.append(text(cx + 16, gy + 58 - 10 * (len(rows) - 1) + 20 * i, r, 16, anchor="start", fill=MID))
    cls_top, cls_bot = top, top + ch
    cls_mid = top + ch / 2

    # 左：つながり（assoc）と区別（distinct）
    ly = 40
    left = [(n, v, "assoc") for n, v in m["assoc"]] + [(n, v, "distinct") for n, v in m["distinct"]]
    tight = len(left) > 5  # 多いときは箱を詰める
    bh, step = (50, 60) if tight else (66, 92)
    for n, v, k in left:
        out.append(box(20, ly, 250, bh))
        out.append(text(145, ly + (22 if tight else 28), n, 18 if tight else 20))
        out.append(text(145, ly + (42 if tight else 52), ("«区別» " if k == "distinct" else "") + v, 14 if tight else 15, fill=MID))
        ey = min(max(ly + bh / 2, cls_top + 14), cls_bot - 14)
        if k == "assoc":
            out.append(line([(270, ly + bh / 2), (cx - cw / 2, ey)]))
        else:
            out.append(line([(cx - cw / 2, ey), (270, ly + bh / 2)], marker="open", dash="8 6"))
        ly += step

    # 右：二つの interface と、制約の注
    ry = 40
    elbow = max(890, cx + cw / 2 + 15)
    ix = max(930, elbow + 40)
    iw = 1180 - ix
    icx = ix + iw // 2
    for ja, st in m["interfaces"]:
        out.append(box(ix, ry, iw, 56, stroke=MUTE if st == "該当無し" else MID))
        out.append(text(icx, ry + 22, "«interface»", 14, fill=MID))
        out.append(text(icx, ry + 45, ja, 19, fill=MID if st == "該当無し" else INK))
        out.append(line([(cx + cw / 2, cls_top + 24), (elbow, cls_top + 24), (elbow, ry + 28), (ix, ry + 28)], marker="tri", dash="8 6"))
        if st:
            out.append(text(ix + iw - 8, ry + 76, ("🚧 " if st == "工事中" else "") + st, 14, anchor="end", fill=MID))
            ry += 20
        ry += 80
    if m["interfaces"]:
        out.append(text(elbow + 8, ry - 8, "実現", 14, anchor="start", fill=MID))
    # 中央の箱が広いか、制約の文が右の注の箱（幅 360）に収まらないときは、注を図の下の段に置く
    wide = cx + cw / 2 + 30 > 820 or any((len(c) + 2) * 17 + 32 > 360 for c in m["constraint"])
    if m["constraint"] and not wide:
        ny = ry + 10
        nh = 24 + 32 * len(m["constraint"])
        out.append(box(820, ny, 360, nh, stroke=MUTE))
        for i, c in enumerate(m["constraint"]):
            out.append(text(836, ny + 34 + 32 * i, "{" + c + "}", 17, anchor="start"))
        out.append(line([(cx + cw / 2, cls_bot - 20), (820, ny + nh / 2)], dash="3 4", stroke=MUTE))
        bottom = ny + nh
    else:
        bottom = cls_bot

    # 下：下位の分け方（GeneralizationSet）
    y = max(cls_bot + 70, ly + 50, bottom + 60)
    for name, subs, strong in m["genset"]:
        per = 4  # 一段に四つまで。多ければ折り返し、左の背骨でつなぐ
        rows = [subs[i:i + per] for i in range(0, len(subs), per)]
        bw = 240 if len(subs) <= 4 else 260
        gap = 30
        hub0 = y - 34
        out.append(line([(cx, hub0), (cx, cls_bot)], marker="tri"))
        out.append(text(cx + 12, hub0 - 8, "{incomplete, overlapping} " + name, 16, anchor="start", fill=MID))
        spine = 12
        for r, row in enumerate(rows):
            n = len(row)
            total = n * bw + (n - 1) * gap
            x0 = cx - total / 2
            hub = y - 34
            xs = [x0 + i * (bw + gap) + bw / 2 for i in range(n)]
            a = min(xs + [cx]) if r == 0 else spine
            if len(rows) > 1 and r == 0:
                a = spine
            out.append(f'<line x1="{a}" y1="{hub}" x2="{max(xs + [cx])}" y2="{hub}" stroke="{MID}" stroke-width="2"/>')
            if r > 0:
                out.append(f'<line x1="{spine}" y1="{hub0}" x2="{spine}" y2="{hub}" stroke="{MID}" stroke-width="2"/>')
            for i, sub in enumerate(row):
                bx = x0 + i * (bw + gap)
                out.append(f'<line x1="{bx + bw / 2}" y1="{hub}" x2="{bx + bw / 2}" y2="{y}" stroke="{MID}" stroke-width="2"/>')
                hi = sub == strong
                out.append(box(bx, y, bw, 56, fill="#eef0f7" if hi else "#ffffff", stroke=NAVY if hi else MID, sw=3 if hi else 2))
                out.append(text(bx + bw / 2, y + 35, sub, 17, weight="700" if hi else None))
            y += 100
        y -= 20
    # 下：実例（InstanceSpecification）
    if m["instance"]:
        n = len(m["instance"])
        bw = 330
        gap = 40
        total = n * bw + (n - 1) * gap
        x0 = cx - total / 2
        y = max(y, cls_bot + 60)  # 実例の線は描かないので、間は字の一行ぶん
        # 実例の名は「名 : Class」に下線を引いて書く。«instanceOf» の印と線は描かない（判断 j2・2026-12-18。下線の記法で足りる）
        out.append(text(x0, y - 14, "実例", 16, anchor="start", fill=MID))
        maxh = 0
        for i, (name, slots, k) in enumerate(m["instance"]):
            bx = x0 + i * (bw + gap)
            bh = 52 + 30 * len(slots) + (22 if k else 0)
            maxh = max(maxh, bh)
            out.append(box(bx, y, bw, bh))
            label = f"{name} : {m['class']}"
            out.append(text(bx + bw / 2, y + 32, label, 19))
            tw = len(label) * 17
            out.append(f'<line x1="{bx + bw / 2 - tw / 2:.0f}" y1="{y + 38}" x2="{bx + bw / 2 + tw / 2:.0f}" y2="{y + 38}" stroke="{INK}" stroke-width="1.5"/>')
            for j, sl in enumerate(slots):
                out.append(text(bx + 18, y + 70 + 30 * j, sl.replace("=", " = "), 17, anchor="start"))
            if k:
                out.append(text(bx + bw - 14, y + bh - 12, f"«{k}»", 14, anchor="end", fill=MID))
        y += maxh + 30
    if m["constraint"] and wide:
        nh = 24 + 32 * len(m["constraint"])
        y += 10
        out.append(box(20, y, 1160, nh, stroke=MUTE))
        for i, c in enumerate(m["constraint"]):
            out.append(text(36, y + 34 + 32 * i, "{" + c + "}", 17, anchor="start"))
        out.append(line([(cx + cw / 2, cls_bot - 20), (1192, cls_bot - 20), (1192, y + nh / 2), (1180, y + nh / 2)], dash="3 4", stroke=MUTE))
        y += nh + 20
    H = int(max(y, bottom + 30, ly + 10))
    head = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" font-family="{FONT}" role="img">\n'
            '<!-- pd/scripts/uml_class_marks.py が、正本 md の UML の印から作る。手で直さない。 -->\n')
    return head + f'<rect width="{W}" height="{H}" fill="#ffffff"/>\n' + "\n".join(out) + "\n</svg>\n"


def build(md_path, svg_path):
    md = Path(md_path).read_text(encoding="utf-8")
    svg = draw(parse(md))
    p = Path(svg_path)
    if not p.exists() or p.read_text(encoding="utf-8") != svg:
        p.write_text(svg, encoding="utf-8")
    return svg


if __name__ == "__main__":
    build(sys.argv[1], sys.argv[2])
