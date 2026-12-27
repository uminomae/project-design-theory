#!/usr/bin/env python3
"""「プロジェクトのデザインパターン：ファサード」の図を五枚描く。

  python3 -I pd/scripts/build-project-pattern-facade-svg.py          描き直す
  python3 -I pd/scripts/build-project-pattern-facade-svg.py --check  今の SVG と食い違えば 1

正本：pd/knowledge/research/project-pattern-facade/READER-project-pattern-facade.md。夏祭りの例の丸と線（LINES・TREE）は、
正本の例の表・文と同じ語にする。どちらかを直したら、もう片方も直す。色は pd/src/styles/tokens.css の値だけを使う。
スマートフォンの幅で読めるように、幅 640 で字は 19 以上にする。
"""
import sys
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / "assets/img"
INK, MID, MUTE, GOLD, NAVY, CORAL, WHITE = "#0f172a", "#334155", "#94a3b8", "#8a7040", "#2e3a6e", "#b04050", "#ffffff"
FONT = "Hiragino Kaku Gothic ProN, Noto Sans JP, Meiryo, sans-serif"


def text(x, y, s, size=20, fill=INK, bold=False, anchor="middle"):
    w = ' font-weight="700"' if bold else ""
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" text-anchor="{anchor}"{w}>{s}</text>'


def line(x1, y1, x2, y2, stroke=MID, width=2.5, dash=""):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{stroke}" stroke-width="{width}"{d}/>'


def circle(x, y, r, fill=WHITE, stroke=NAVY, width=2.5):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{width}"/>'


def rect(x, y, w, h, fill=WHITE, stroke=NAVY, width=2, rx=8, dash=""):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{width}"{d}/>'


def svg(w, h, label, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="{FONT}" role="img" aria-label="{label}">\n'
            + rect(0, 0, w, h, WHITE, "none", 0, 0) + "\n" + "\n".join(body) + "\n</svg>\n")


def steps():
    """六つの手順：差が出て、丸が付き、線になり、名前が付き、描き直され、ツリーになるまで"""
    b = []
    dots = [(50, 50), (140, 30), (235, 55), (45, 130), (145, 145), (240, 135)]
    links = [(0, 1), (1, 2), (0, 3), (1, 4), (2, 5), (4, 5)]
    hub = (145, 90)
    noise = [(20, 30), (95, 75), (190, 80), (270, 95), (20, 90), (95, 160), (195, 165), (275, 20), (100, 15), (190, 20), (15, 165), (275, 165)]
    titles = ["1　コントラストを強める", "2　指し示す", "3　つなぐ", "4　名付ける", "5　くり返す", "6　持ち上げる"]
    notes = ["ノイズを減らし、差を出す", "それは何かを、一つずつ", "関係を線で", "線に、関係の名前を", "隠れていた丸を足す", "しっくりくるものを上へ"]
    for n in range(6):
        i = n - 1  # 0 が「指し示す」。1 番目（-1）は、薄い丸の中で六つだけが濃く見える
        ox, oy = 15 + (n % 2) * 315, 15 + (n // 2) * 270
        b.append(rect(ox, oy, 295, 255, WHITE, MUTE, 1.5, 12))
        b.append(text(ox + 16, oy + 34, titles[n], 20 if n == 0 else 24, NAVY, True, "start"))
        b.append(text(ox + 16, oy + 62, notes[n], 19, MID, False, "start"))
        px, py = ox + 3, oy + 72
        if i < 0:
            for d in noise:
                b.append(circle(px + d[0], py + d[1], 9, WHITE, "#dbe2ea", 1.5))
            for d in dots:
                b.append(circle(px + d[0], py + d[1], 13, MUTE, MUTE))
        elif i < 4:
            use = [] if i == 0 else links if i < 3 else [(0, 3), (2, 5)]
            for a, c in use:
                b.append(line(px + dots[a][0], py + dots[a][1], px + dots[c][0], py + dots[c][1]))
            if i == 3:
                for d in dots:
                    b.append(line(px + hub[0], py + hub[1], px + d[0], py + d[1]))
            if i == 2:
                for a, c in use:
                    mx, my = px + (dots[a][0] + dots[c][0]) / 2, py + (dots[a][1] + dots[c][1]) / 2
                    b.append(rect(mx - 17, my - 7, 34, 14, GOLD, WHITE, 2, 7))
            for d in dots:
                b.append(circle(px + d[0], py + d[1], 17))
            if i == 3:
                b.append(circle(px + hub[0], py + hub[1], 22, CORAL, CORAL))
        else:
            for hx, kids in ((75, (35, 110)), (215, (180, 250))):
                for k in kids:
                    b.append(line(px + hx, py + 45, px + k, py + 135))
                b.append(circle(px + hx, py + 45, 24, NAVY, NAVY))
                for k in kids:
                    b.append(circle(px + k, py + 135, 17))
            b.append(line(px + 127, py + 135, px + 163, py + 135, CORAL, 3, "6 5"))
            b.append(text(px + 145, py + 172, "横の線は、リンクで残す", 19, CORAL))
    b.append(rect(15, 825, 610, 60, WHITE, CORAL, 2, 12, "8 6"))
    b.append(text(320, 863, "使った人が迷ったら、2 か 3 へ戻る", 24, CORAL, True))
    return svg(640, 900, "六つの手順の見取り図。一、ノイズを減らし、周囲との差を出して、コントラストを強める。二、重要なことを一つずつ指し示し、丸を付ける。三、関係を線で結ぶ。四、線に関係の名前を付ける。五、くり返して、隠れていた丸を足す。六、しっくりくるものを上へ持ち上げ、横の線はリンクで残す。使った人が迷ったら、二か三へ戻る。", b)


NODES = {"日程": (130, 230), "お金": (510, 230), "当日の判断": (320, 565), "会場": (320, 80), "許可": (62, 52), "係の食事": (570, 58),
         "近所": (130, 445), "協力店": (510, 445), "係の表": (320, 762)}
HUBS = ("日程", "お金", "当日の判断")
LINES = [("日程", "決まると、予約できる", "会場"), ("日程", "決まると、申し込める", "許可"), ("日程", "決まると、知らせる", "近所"),
         ("お金", "ここから、集まる", "協力店"), ("お金", "先に払う", "会場"), ("お金", "先に払う", "係の食事"),
         ("当日の判断", "雨なら、組み替える", "係の表"), ("当日の判断", "雨なら、連絡する", "協力店"), ("当日の判断", "苦情なら、応じる", "近所")]


def network():
    """夏祭りの線の図：九本の線が、三つの丸に集まる"""
    b = [line(*NODES[a], *NODES[c]) for a, _, c in LINES]
    for a, name, c in LINES:
        mx, my = (NODES[a][0] + NODES[c][0]) / 2, (NODES[a][1] + NODES[c][1]) / 2
        if a == "当日の判断" and c == "係の表":
            my += 8
        parts = name.split("、")
        w = max(len(p) for p in parts) * 19 + 8
        b.append(rect(mx - w / 2, my - 12 * len(parts) - 1, w, 24 * len(parts) + 2, WHITE, "none", 0, 4))
        for k, p in enumerate(parts):
            b.append(text(mx, my - 12 * len(parts) + 19 + 24 * k, p, 19, GOLD))
    for n, (x, y) in NODES.items():
        if n in HUBS:
            b.append(circle(x, y, 56, NAVY, NAVY))
            parts = ["当日の", "判断"] if n == "当日の判断" else [n]
            for k, p in enumerate(parts):
                b.append(text(x, y + 9 - 14 * (len(parts) - 1) + 28 * k, p, 26 if len(parts) == 1 else 24, WHITE, True))
        else:
            b.append(rect(x - (len(n) * 11 + 14), y - 24, len(n) * 22 + 28, 48, WHITE, NAVY, 2.5, 24))
            b.append(text(x, y + 8, n, 22))
    b += [text(320, 300, "三本ずつ、", 22, NAVY, True), text(320, 332, "線が集まる三つ", 22, NAVY, True)]
    return svg(640, 800, "夏祭りの線の図。日程・お金・当日の判断の三つに、線が三本ずつ集まる。" + "".join(f"{a}から{c}へ「{n}」。" for a, n, c in LINES), b)


TREE = [("日程を決める", [("許可", ""), ("会場", "お金を回す"), ("近所", "当日に判断する")]),
        ("お金を回す", [("係の食事", ""), ("協力店", "当日に判断する")]), ("当日に判断する", [("係の表", "")])]


def tree():
    """夏祭りの入口のツリー：三つの言葉が上に並び、横の線はリンクで残る"""
    b = [line(320, 62, 320, 90), line(110, 90, 530, 90)]
    for i, (h, kids) in enumerate(TREE):
        x = 110 + 210 * i
        b.append(line(x, 90, x, 118))
        y = 200
        for k, link in kids:
            hh = 84 if link else 48
            b += [line(x - 84, 166, x - 84, y + 24), line(x - 84, y + 24, x - 66, y + 24)]
            b.append(rect(x - 66, y, 162, hh, WHITE, NAVY, 2))
            b.append(text(x + 15, y + 32, k, 22))
            if link:
                b.append(rect(x - 60, y + 44, 150, 32, WHITE, CORAL, 1.5, 6, "5 4"))
                b.append(text(x + 15, y + 67, "→" + link, 17 if len(link) > 6 else 19, CORAL))
            y += hh + 16
        b.append(rect(x - 97, 118, 194, 50, NAVY, NAVY))
        b.append(text(x, 151, h, 23, WHITE, True))
    b += [rect(220, 14, 200, 48, WHITE, NAVY, 2), text(320, 46, "夏祭り", 23, NAVY, True)]
    b += [rect(330, 440, 24, 18, WHITE, CORAL, 1.5, 4, "5 4"), text(364, 457, "横の線（リンクで残す）", 19, CORAL, False, "start")]
    return svg(640, 490, "夏祭りの入口のツリー。" + "".join(f"「{h}」の下に、" + "、".join(k + (f"（{l}へのリンク）" if l else "") for k, l in ks) + "。" for h, ks in TREE), b)


SHEET = [("日程を決める", "日を動かす話が出たとき", "会場の予約表・許可の書類", ["お金を回す（会場：先に払う）", "当日に判断する（近所：苦情なら応じる）"]),
         ("お金を回す", "集めるとき、払うとき", "出納帳・協力店の名簿", ["当日に判断する（協力店：雨なら連絡する）"]),
         ("当日に判断する", "雨が降りそうなとき、苦情が来たとき", "係の表・去年の責任者", [])]


def sheet():
    """入口の一枚：五つのことが、どこに書いてあるか"""
    def badge(n, y):
        return [circle(38, y, 14, GOLD, GOLD), text(38, y + 7, str(n), 19, WHITE, True)]
    b = [text(72, 50, "夏祭りの引き継ぎ — どこから見るか", 24, NAVY, True, "start")]
    y = 74
    for i, (h, when, to, links) in enumerate(SHEET):
        hh = 128 + 32 * len(links)
        b.append(rect(66, y, 560, hh, WHITE, NAVY, 2, 10))
        b.append(text(84, y + 38, h, 25, NAVY, True, "start"))
        b.append(text(84, y + 74, "開くとき：" + when, 19, INK, False, "start"))
        b.append(text(84, y + 106, "行き先：" + to, 19, INK, False, "start"))
        for k, l in enumerate(links):
            b.append(text(84, y + 138 + 32 * k, "→ " + l, 19, CORAL, False, "start"))
        if i == 0:
            for n, dy in ((1, 30), (2, 67), (3, 99), (4, 131)):
                b += badge(n, y + dy)
        y += hh + 14
    b.append(rect(66, y, 560, 52, WHITE, MUTE, 2, 10))
    b.append(text(84, y + 34, "資料の一覧（全部）", 21, MID, True, "start"))
    b += badge(5, y + 26)
    return svg(640, y + 68, "入口の一枚の例。一、入口の言葉。二、どんなときに開くか。三、行き先。四、横のリンク。五、資料の全部の一覧。「日程を決める」「お金を回す」「当日に判断する」の三つの欄が並ぶ。", b)


def forms():
    """一枚で見渡す四つの形：並べ方の違い"""
    b = []
    for i, (t, s) in enumerate([("WBS", "作るもので分ける"), ("ガントチャート", "時間で並べる"), ("マインドマップ", "連想を広げる"), ("コンセプトマップ", "関係に名前を付ける")]):
        ox, oy = 15 + (i % 2) * 315, 15 + (i // 2) * 300
        b.append(rect(ox, oy, 295, 285, WHITE, MUTE, 1.5, 12))
        b.append(text(ox + 147, oy + 36, t, 24, NAVY, True))
        b.append(text(ox + 147, oy + 66, s, 20, MID))
        if i == 0:
            b += [line(ox + 147, oy + 120, ox + 147, oy + 140), line(ox + 55, oy + 140, ox + 239, oy + 140), rect(ox + 107, oy + 86, 80, 34, NAVY, NAVY, 2, 5)]
            for x, n in ((55, 2), (147, 1), (239, 2)):
                b.append(line(ox + x, oy + 140, ox + x, oy + 160 + 42 * n))
                b.append(rect(ox + x - 36, oy + 158, 72, 30, WHITE, NAVY, 2, 5))
                for k in range(n):
                    b.append(rect(ox + x - 26, oy + 202 + 38 * k, 52, 26, WHITE, NAVY, 1.5, 5))
        elif i == 1:
            for k in range(5):
                b.append(line(ox + 40 + 54 * k, oy + 92, ox + 40 + 54 * k, oy + 240, MUTE, 1))
            for k, (x, w) in enumerate(((40, 80), (94, 90), (148, 70), (190, 66))):
                b.append(rect(ox + x, oy + 102 + 34 * k, w, 22, NAVY, NAVY, 0, 4))
            b += [line(ox + 40, oy + 246, ox + 252, oy + 246, MID, 2.5), f'<path d="M{ox + 250},{oy + 239} l12,7 l-12,7 z" fill="{MID}"/>', text(ox + 147, oy + 272, "時間", 19, MID)]
        elif i == 2:
            cx, cy = ox + 147, oy + 178
            for dx, dy, kids in ((-78, -52, ((-34, -22), (-38, 14))), (78, -52, ((34, -22), (38, 14))), (-78, 48, ((-36, 2), (-14, 36))), (78, 48, ((36, 2), (14, 36)))):
                b.append(f'<path d="M{cx},{cy} Q{cx + dx * .3},{cy + dy} {cx + dx},{cy + dy}" fill="none" stroke="{NAVY}" stroke-width="6"/>')
                for kx, ky in kids:
                    b.append(line(cx + dx, cy + dy, cx + dx + kx, cy + dy + ky, NAVY, 2.5))
            b.append(circle(cx, cy, 30, NAVY, NAVY))
        else:
            ps = [(147, 108), (62, 180), (232, 180), (62, 252), (232, 252)]
            for a, c, dash in ((0, 1, ""), (0, 2, ""), (1, 3, ""), (2, 4, ""), (3, 4, "6 5")):
                (x1, y1), (x2, y2) = ps[a], ps[c]
                b.append(line(ox + x1, oy + y1, ox + x2, oy + y2, CORAL if dash else MID, 2.5, dash))
                b.append(rect(ox + (x1 + x2) / 2 - 20, oy + (y1 + y2) / 2 - 8, 40, 16, GOLD, WHITE, 2, 8))
            for x, y in ps:
                b.append(circle(ox + x, oy + y, 20))
    return svg(640, 615, "一枚で見渡す四つの形。WBS は、作るもので分けたツリー。ガントチャートは、時間の軸に並ぶ棒。マインドマップは、中心から外へ広がる枝。コンセプトマップは、丸を線で結び、線に名前を付けた図。", b)


FIGS = {"steps": steps, "network": network, "tree": tree, "sheet": sheet, "forms": forms}
check, bad = "--check" in sys.argv, []
for name, draw in FIGS.items():
    path, new = OUT / f"project-pattern-facade-{name}.svg", draw()
    if check:
        if not path.exists() or path.read_text(encoding="utf-8") != new:
            bad.append(path.name)
    else:
        path.write_text(new, encoding="utf-8")
if bad:
    sys.exit("今の図と違う：" + "・".join(bad) + "。python3 -I pd/scripts/build-project-pattern-facade-svg.py で描き直す")
