#!/usr/bin/env python3
"""読み物の共有画像（og:image・1200×630）を、ページの種類ごとの決まった形で描く（2026-12-28）。

決まりの正本は docs/rules/writing.md §6 の 9。シリーズ「私の常識を疑ってみる」は、題と、その記事の図（docs/rules/joushiki.md 6）。
形は六つ：概念ページはクラスの箱、map は分かれる線、やり方は番号のある一本の線、
アダプタは間の部品、テストは確かめる項目の並び、読み物の自作ライブラリは一か所の拡大、記録は足あと。ai-collab/ のノートは、ここでなく docs/rules/ai-collab.md §4-1。
build-reader-lp.py が、ページを組むたびに head() を呼ぶ。雛形に og:image が書いてあるページは、専用の画像を持つものとして触らない。
画像に入れる字は、UML の印（概念ページ）か、題・副題・手順の数（ほか）から取る。字が変わったときだけ描き直す（rsvg-convert が要る）。
描いた字は knowledge/research/site-about/share-ogp.json に控える。どれも手で書かない。

使い方：python3 -I pd/scripts/share_ogp.py --all（描き方を変えたあと、控えにある全部を描き直す）
"""
import html
import json
import math
import re
import subprocess
import sys
import tempfile
from pathlib import Path

PD = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PD / "scripts"))
import joushiki_markup  # noqa: E402
import uml_class_marks  # noqa: E402

SITE = "https://uminomae.github.io/project-design-theory/"
DIR = "assets/ogp/"
WORDS = PD / "knowledge/research/site-about/share-ogp.json"
CONCEPTS = PD / "knowledge/research/concept-pages/concept-pages.json"
INK, MUTE, WHITE = "#1f2a44", "#5b6475", "#ffffff"
NAVY, NAVY_SOFT, NAVY_FACE = "#2e3a6e", "#b9c0da", "#eef0f7"
GOLD, GOLD_SOFT, GOLD_FACE = "#8a7040", "#dccba3", "#faf3e2"
CORAL, CORAL_SOFT, CORAL_FACE = "#b04050", "#e6bcc2", "#fcf0f1"
GREY_FACE = "#f0f2f5"
GREEN, GREEN_SOFT, GREEN_FACE = "#3f7355", "#b5d0bf", "#eef6f0"
TEAL, TEAL_SOFT, TEAL_FACE = "#2f7484", "#acd0d8", "#ebf5f7"
VIOLET, VIOLET_SOFT, VIOLET_FACE = "#6a5488", "#cfc3e0", "#f5f1fa"
ALT = {"map": "二つの群を、分かれる線がつなぐ図", "proc": "二つの群を、一本の線が渡る図", "adapter": "形の違う二つの口を、間の部品がつなぐ図",
       "test": "確かめる項目が、一本の線に並ぶ図", "own-lib": "等高線の一か所を、拡大して見る図",
       "log": "二つの群を、足あとが渡っていく図"}
ALT_EN = {"map": "Two groups joined by branching lines", "proc": "A single line crossing two groups", "adapter": "A part in the middle joining two openings of different shapes",
          "test": "Items to check, lined up on one line", "own-lib": "One spot of a contour map, seen enlarged", "log": "Footprints crossing two groups"}
em, esc = uml_class_marks.ems, html.escape
# 字体（2026-12-29）。読む字（題・副題・概念名・性質の名・働きの名）は明朝、札の字（番号・脚）はゴシック。サイトの --serif-jp と --sans の使い分けに合わせる。
# サイトの Noto Serif JP は手元の Mac に無いので、ヒラギノ明朝で描く。題は、幅 240px のカードでも横の線が消えない W6 にする
TITLE = 'font-family="Hiragino Mincho ProN" font-weight="600"'
READ = 'font-family="Hiragino Mincho ProN" font-weight="300"'
LABEL = 'font-family="Hiragino Sans" font-weight="300"'


# ---- 字 ----

def fold(s: str, room: float, split: bool = True) -> "list[str] | None":
    """幅 room（字の数）に入らなければ二行に折る。句読点・括弧・助詞の後ろを先に選ぶ。二行にも入らなければ None。
    split が偽なら、カタカナの語の途中でしか折れないときも None。"""
    if em(s) <= room:
        return [s]

    def kata(c: str) -> bool:
        return "ァ" <= c <= "ー"

    def word(c: str) -> bool:
        return c.isascii() and c != " "
    ok = [i for i in range(1, len(s)) if em(s[:i]) <= room and em(s[i:]) <= room
          and s[i] not in "、。）」：・ーをにはがのとで" and not (word(s[i - 1]) and word(s[i]))]
    ok = [i for i in ok if not (kata(s[i - 1]) and kata(s[i]))] or (ok if split else [])
    if not ok:
        return None

    def cost(i: int) -> float:
        end = s[i - 1]
        return (0 if end in "、）」：・ " else 2 if end in "をにはがのとで" else 5) + abs(em(s[:i]) - em(s[i:])) / 6
    i = min(ok, key=cost)
    return [s[:i].strip(), s[i:].strip()]


def heading(page: str, title: str, sub: str, face: str) -> "tuple[str, float, float]":
    """左上の題と副題と脚。戻り値は、絵・字の下の端・字の右の端。"""
    # 語の途中で折るより、字を小さくするほうを先に選ぶ
    for size, split in [(z, False) for z in (64, 58, 52, 46, 40)] + [(z, True) for z in (64, 58, 52, 46, 40)] + [(z, False) for z in (36, 32)]:  # 36・32 は、英語の長い題だけ
        lines = fold(title, 1040 / size, split)
        if lines:
            break
    else:
        sys.exit(f"ERROR: 共有画像の題が二行に収まらない（{page}）：{title}")
    small, subs = 28, []
    for small in (28, 25, 22) if sub else ():
        subs = fold(sub, 1040 / small) or []
        if subs:
            break
    y = 132 if len(lines) == 1 else 112
    out = [f'<text x="80" y="{y + i * size * 1.2:.0f}" font-size="{size}" {TITLE} fill="{INK}">{esc(s)}</text>'
           for i, s in enumerate(lines)]
    y += (len(lines) - 1) * size * 1.2
    if subs:
        y += 54
        out += [f'<text x="82" y="{y + i * small * 1.4:.0f}" font-size="{small}" {READ} fill="{MUTE}">{esc(s)}</text>' for i, s in enumerate(subs)]
        y += (len(subs) - 1) * small * 1.4
    out.append(f'<text x="82" y="595" font-size="22" {LABEL} fill="{MUTE}">Project Design - pjdhiro</text>')
    right = max([80 + em(s) * size for s in lines] + [82 + em(s) * small for s in subs])
    # 字の縁に地の色を敷き、等高線と重なっても読めるようにする
    return (f'<g stroke="{face}" stroke-width="9" stroke-linejoin="round" paint-order="stroke">{"".join(out)}</g>', y, right)


# ---- 絵 ----

def hills(color: str, cx: float, cy: float, sizes: "list[int]", turn: float, wide: float) -> str:
    """等高線の群。"""
    out = []
    for r in sizes:
        pts = []
        for u in range(90):
            a = u * math.pi / 45
            w = 1 + 0.10 * math.sin(3 * a + turn) + 0.05 * math.sin(2 * a + turn * 2)
            pts.append(f"{cx + r * wide * w * math.cos(a):.1f} {cy + r * w * math.sin(a):.1f}")
        out.append(f'<path d="M{"L".join(pts)}Z" fill="{WHITE}" fill-opacity=".5" stroke="{color}" stroke-width="2"/>')
    return "".join(out)


def line(d: str, color: str, width: float) -> str:
    return f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}"/>'


def dot(x: float, y: float, r: int, color: str) -> str:
    return f'<circle cx="{x:.1f}" cy="{y}" r="{r}" fill="{WHITE}" stroke="{color}" stroke-width="4"/>'


def draw_map(bottom: float, right: float) -> str:
    """二つの群を、分かれる線がつなぐ。題が長いときは、線の上の端を題の下まで下げる。"""
    top = max(200, bottom + 58) if right > 760 or bottom > 190 else 200

    def y(v: float) -> float:
        return round(top + (v - 200) * (520 - top) / 320, 1)
    out = [hills(GOLD_SOFT, 300, 430, [210, 165, 120, 75, 34], .6, 1.35),
           hills(GOLD_SOFT, 890, 300 + (top - 200) / 2, [330, 275, 220, 165, 110, 55], 2.1, 1.2)]
    out += [line(d, GOLD, 4) for d in (
        f"M-20 {y(470)}H200C330 {y(470)} 330 {y(380)} 460 {y(380)}H560C700 {y(380)} 690 {y(200)} 830 {y(200)}H1220",
        f"M330 {y(420)}C430 {y(480)} 480 {y(520)} 600 {y(520)}H1220", f"M930 {y(200)}V{y(520)}",
        f"M700 {y(290)}H930C1010 {y(290)} 1010 {y(370)} 1090 {y(370)}H1220")]
    out += [dot(x, y(v), 14, GOLD) for x, v in ((120, 470), (330, 420), (510, 380), (700, 290), (830, 200), (1060, 200),
                                               (930, 290), (1110, 370), (700, 520), (930, 520))]
    return "".join(out)


WAY = [((130, 500), (270, 500), (260, 400), (400, 400)), ((400, 400), (540, 400), (560, 480), (690, 470)),
       ((690, 470), (820, 460), (830, 340), (930, 340)), ((930, 340), (1030, 340), (1040, 420), (1220, 400))]


def draw_proc(bottom: float, steps: int) -> str:
    """二つの群を、一本の線が渡る。手順の数だけ番号を置く。番号の手順が無いページは、小さな丸を六つ。"""
    flat = min(1.0, (500 - max(340, bottom + 85)) / 160)

    def y(v: float) -> float:
        return round(500 - (500 - v) * flat, 1)
    pts = [tuple((1 - u) ** 3 * p[0][i] + 3 * (1 - u) ** 2 * u * p[1][i] + 3 * (1 - u) * u * u * p[2][i] + u ** 3 * p[3][i] for i in (0, 1))
           for p in WAY for u in (j / 100 for j in range(100))]
    out = [hills(CORAL_SOFT, 90, 500, [230, 185, 140, 95, 50], .6, 1.25), hills(CORAL_SOFT, 1110, 350, [300, 250, 200, 150, 100, 50], 2.1, 1.05),
           line(f"M-20 {y(500)}H130" + "".join(f"L{a:.1f} {y(b)}" for a, b in pts) + f"L1220 {y(400)}", CORAL, 4.5)]
    n = steps or 6
    for i in range(n):
        x, v = min(pts, key=lambda q: abs(q[0] - (130 + i * 910 / (n - 1))))
        out.append(dot(x, y(v), 36 if steps else 16, CORAL))
        if steps:
            out.append(f'<text x="{x:.1f}" y="{y(v) + 14}" text-anchor="middle" font-size="40" {LABEL} fill="{INK}">{i + 1}</text>')
    return "".join(out)


def draw_adapter() -> str:
    """形の違う二つの口（紺・金茶）を、間の部品がつなぐ。"""
    part = 'stroke-width="4.5" stroke-linejoin="round"'
    return "".join([
        hills(NAVY_SOFT, 210, 440, [230, 185, 140, 95, 50], .6, 1.25), hills(GOLD_SOFT, 1000, 420, [250, 205, 160, 115, 70, 30], 2.1, 1.1),
        line("M-20 430H420", NAVY, 6), line("M800 430H1220", GOLD, 6),
        f'<path d="M420 360h50v35a35 35 0 0 1 0 70v35h-50z" fill="{WHITE}" stroke="{NAVY}" {part}/>',
        f'<path d="M800 360h-50v40h-40v60h40v40h50z" fill="{WHITE}" stroke="{GOLD}" {part}/>',
        f'<path d="M530 360h150v40h-34v60h34v40H530v-35a35 35 0 0 0 0-70z" fill="{INK}" stroke="{INK}" {part}/>'])


def two_hills(color: str) -> str:
    return hills(color, 210, 440, [230, 185, 140, 95, 50], .6, 1.25) + hills(color, 1000, 400, [270, 220, 170, 120, 70, 30], 2.1, 1.1)


def draw_test() -> str:
    """確かめる項目が、線に並ぶ。最後の一つは、まだ確かめていない。"""
    out = [two_hills(GREEN_SOFT), line("M-20 430H1220", GREEN, 4)]
    for x in (250, 480, 710, 940):
        out.append(f'<rect x="{x - 48}" y="382" width="96" height="96" rx="8" fill="{WHITE}" stroke="{GREEN}" stroke-width="4.5"/>')
        if x < 940:
            out.append(f'<path d="M{x - 24} 431l17 18 32-38" fill="none" stroke="{GREEN}" stroke-width="6.5" stroke-linecap="round" stroke-linejoin="round"/>')
    return "".join(out)


def draw_reading() -> str:
    """等高線の一か所を、拡大して見る。"""
    ring = 'cx="720" cy="415" r="135"'
    return "".join([
        two_hills(TEAL_SOFT), f'<clipPath id="lens"><circle {ring}/></clipPath><circle {ring} fill="{WHITE}"/>',
        f'<g clip-path="url(#lens)">{hills(TEAL, 730, 420, [330, 270, 215, 165, 115, 70, 30], 2.1, 1.1)}</g>',
        f'<circle {ring} fill="none" stroke="{TEAL}" stroke-width="5"/>',
        f'<path d="M816 511l86 80" stroke="{TEAL}" stroke-width="10.5" stroke-linecap="round"/>'])


def draw_log() -> str:
    """歩いてきた足あとが、二つの群を渡る。"""
    out = [two_hills(VIOLET_SOFT)]
    for i in range(11):
        turn = i / 10 * math.pi * 1.3
        x, y = 110 + i * 98, 470 - 70 * math.sin(turn) + (24 if i % 2 else -24)
        out.append(f'<g transform="translate({x} {y:.0f}) rotate({78 - 20 * math.cos(turn):.0f})" fill="{VIOLET}">'
                   '<ellipse cx="0" cy="-12" rx="13" ry="20"/><ellipse cx="1" cy="21" rx="9" ry="11"/></g>')
    return "".join(out)


def grid(names: "list[str]", wide: float, high: float, top: float) -> "tuple[float, int]":
    """名の並びを、幅 wide・高さ high の欄に列で収める。いちばん大きい字と、そのときの列の数（同じなら少ない列）。"""
    best = (0.0, 1)
    for cols in (1, 2, 3):
        rows = math.ceil(len(names) / cols)
        size = min(top, high / rows / 1.5, (wide / cols - (24 if cols > 1 else 0)) / max(map(em, names)))
        if size > best[0] + .5:
            best = (size, cols)
    return best


def cells(names: "list[str]", x: float, y: float, wide: float, high: float, top: float) -> str:
    """欄の中に、上から下・左から右の順で名を書く。"""
    size, cols = grid(names, wide, high, top)
    rows = math.ceil(len(names) / cols)
    step = high / rows
    return "".join(f'<text x="{x + i // rows * wide / cols:.0f}" y="{y + (i % rows + .5) * step + size * .36:.0f}" '
                   f'font-size="{size:.0f}" {READ} fill="{NAVY}">{esc(s)}</text>' for i, s in enumerate(names))


def draw_concept(name: str, attrs: "list[str]", ops: "list[str]") -> str:
    """クラスの箱。上の段に概念名、中の段に性質の名の全部、下の段に働きの名の全部（働きが無ければ二段）。"""
    x, y, w, h, room, pad = 130, 45, 940, 505, 850, 14
    acts = [f"{s}()" for s in ops]

    def split(head: int) -> "tuple[float, int]":
        """性質と働きの欄の分け方。戻り値は、小さいほうの字の大きさと、働きの欄の高さ。"""
        body = h - head
        if not acts:
            return grid(attrs, room, body - pad * 2, 52)[0], 0
        return max((min(grid(attrs, room, body - b - pad * 2, 52)[0], grid(acts, room, b - pad * 2, 46)[0]), -b) for b in range(80, 241, 10))
    # 名が多いクラスは、概念名の段を低くして、性質と働きの字を読める大きさに保つ
    head = next((v for v in (220, 170) if split(v)[0] >= 40), 123)
    foot = abs(split(head)[1])
    lines = [name]
    cuts = [i + 1 for i, c in enumerate(name[:-1]) if c == "・"]
    if em(name) > 14 and cuts:
        i = min(cuts, key=lambda c: abs(em(name[:c]) - em(name[c:])))
        lines = [name[:i], name[i:]]
    size = min([head * (.59 if len(lines) == 1 else .345)] + [room / em(s) for s in lines])
    out = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{NAVY_FACE}" stroke="{NAVY}" stroke-width="3"/>',
           line(f"M{x} {y + head}H{x + w}", NAVY, 3)]
    out += [f'<text x="600" y="{y + head / 2 + (i - (len(lines) - 1) / 2) * size * 1.2 + size * .36:.0f}" text-anchor="middle" '
            f'font-size="{size:.0f}" {TITLE} fill="{NAVY}">{esc(s)}</text>' for i, s in enumerate(lines)]
    out.append(cells(attrs, x + 45, y + head + pad, room, h - head - foot - pad * 2, 52))
    if acts:
        out += [line(f"M{x} {y + h - foot}H{x + w}", NAVY, 3), cells(acts, x + 45, y + h - foot + pad, room, foot - pad * 2, 46)]
    out.append(f'<text x="600" y="600" text-anchor="middle" font-size="22" {LABEL} fill="{MUTE}">Project Design - pjdhiro</text>')
    return "".join(out)


def draw_joushiki(page: str, title: str, total: "int | str", *ons: int) -> str:
    """シリーズの名と題の下に、記事の図（くぼみの図か、全体の中の数を見せる点の図。二つを比べる点の図なら左右に）を置く。数や説明の字は入れない。"""
    size, lines = next(((z, x) for z in (78, 70, 62) for x in [fold(title, 1040 / z, False) or fold(title, 1040 / z)] if x), (0, []))
    if not lines:
        sys.exit(f"ERROR: 共有画像の題が二行に収まらない（{page}）：{title}")
    out = [f'<text x="80" y="104" font-size="30" letter-spacing="5" fill="{GOLD}">私の常識を疑ってみる</text>',
           line("M80 134H1120", GOLD_SOFT, 2)]
    y = 234
    out += [f'<text x="76" y="{y + i * size * 1.25:.0f}" font-size="{size}" fill="{NAVY}">{esc(s)}</text>' for i, s in enumerate(lines)]
    top = y + (len(lines) - 1) * size * 1.25 + 66
    font = '<g font-family="Hiragino Mincho ProN, Noto Serif JP, serif">'
    if total == "well":
        out.append(f'<g transform="translate(250 {top - 34:.0f}) scale(2.2)"><path d="{joushiki_markup.WELL}" fill="none" stroke="{NAVY_SOFT}" stroke-width="1.6"/>'
                   f'<ellipse cx="160" cy="30" rx="58" ry="9" fill="none" stroke="{GOLD}" stroke-dasharray="3 3"/><circle cx="160" cy="80" r="9" fill="{NAVY}"/>'
                   f'<circle cx="102" cy="30" r="4" fill="{GOLD}"/><circle cx="196" cy="37" r="4" fill="{GOLD}"/></g>')
        return f'{font}{"".join(out)}</g>'
    cols = 20 if len(ons) > 1 else 25 if total % 25 == 0 else 26
    rows = -(-total // cols)
    step = min(1040 / (cols * len(ons) + 2 * (len(ons) - 1)), (590 - top) / rows)
    out += [f'<circle cx="{80 + step * (g * (cols + 2) + i % cols + .5):.1f}" cy="{top + step * (i // cols + .5):.1f}" r="{step * .3:.1f}" '
            f'fill="{NAVY if i < on else NAVY_SOFT}"/>' for g, on in enumerate(ons) for i in range(total)]
    return f'{font}{"".join(out)}</g>'


def svg(page: str, word: list) -> str:
    kind, *rest = word
    if kind == "concept":
        face, body = WHITE, draw_concept(*rest)
    elif kind == "joushiki":
        face, body = WHITE, draw_joushiki(page, *rest)
    else:
        title, sub, steps = rest
        face = {"map": GOLD_FACE, "proc": CORAL_FACE, "adapter": GREY_FACE, "test": GREEN_FACE, "own-lib": TEAL_FACE, "log": VIOLET_FACE}[kind]
        text, bottom, right = heading(page, title, sub, face)
        body = {"map": lambda: draw_map(bottom, right), "proc": lambda: draw_proc(bottom, steps), "adapter": draw_adapter,
                "test": draw_test, "own-lib": draw_reading, "log": draw_log}[kind]() + text
    return ('<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="630" viewBox="0 0 1200 630" '
            f'font-family="Hiragino Sans, Hiragino Kaku Gothic ProN, sans-serif"><rect width="1200" height="630" fill="{face}"/>{body}</svg>')


def draw(page: str, word: list) -> None:
    out = PD / DIR / f"{page}.png"
    with tempfile.NamedTemporaryFile("w", suffix=".svg", encoding="utf-8") as tmp:
        tmp.write(svg(page, word))
        tmp.flush()
        try:
            subprocess.run(["rsvg-convert", "-w", "1200", "-h", "630", "-o", str(out), tmp.name], check=True)
        except FileNotFoundError:
            sys.exit("ERROR: 共有画像を作る rsvg-convert が無い（brew install librsvg）")
    print(f"共有画像：{out.relative_to(PD.parent)}")


# ---- 組み立てから呼ぶ所 ----

def words() -> dict:
    return json.loads(WORDS.read_text(encoding="utf-8")) if WORDS.exists() else {}


def word_of(page_html: str, md: str, page: str) -> "list | None":
    """画像に入れる字。[種類, …]。対象でないページは None。"""
    english = '<html lang="en"' in page_html
    if not english and '<html lang="ja"' not in page_html:
        return None

    def text(s: str) -> str:
        return html.unescape(re.sub(r"<[^>]+>", "", s)).strip()
    title = re.search(r'<meta property="og:title" content="([^"]*)"', page_html)
    if '<meta name="pd-joushiki-categories"' in page_html:  # シリーズ「私の常識を疑ってみる」の記事。くぼみの図を先に見る。どちらの図も無ければ描かない
        if title and "<!--JO-WELL:" in md:
            return ["joushiki", html.unescape(title.group(1)).partition(" — ")[0].strip(), "well"]
        m = re.search(r"<!--JO-DOTS:\s*(\d+)\s*\|\s*(\d+)\s*\|[^|]*\|(?:\s*(\d+)\s*\|)?", md)
        return ["joushiki", html.unescape(title.group(1)).partition(" — ")[0].strip(), *(int(x) for x in m.groups() if x)] if m and title else None
    concept = page in {Path(p["html"]).stem for p in json.loads(CONCEPTS.read_text(encoding="utf-8"))["pages"] if p["type"] == "concept" and p["html"]}
    if english and title and re.match(r"(What (Is|Are)|Definition of)\b", title.group(1), re.I):
        return None  # 概念ページの箱は UML の印から描く。印は日本語版だけにある
    # 台帳では読み物でも、標準ライブラリで題が「〇〇とは」「〇〇の定義」のページは、同じ箱にする
    if concept or (title and re.search(r"とは$|の定義$", title.group(1)) and '<meta name="pd-knowledge-type" content="std-lib">' in page_html):
        m = uml_class_marks.parse(md)
        attrs = [a[0] for a in m["attr"]]
        return ["concept", m["class"], attrs, [o[0] for o in m["op"]]] if m["class"] and attrs else None  # 定義の箱が工事中なら、まだ描かない
    kind = re.search(r'<meta name="pd-knowledge-type" content="(map|proc|adapter|test|own-lib|log)">', page_html)
    if not kind or not title:
        return None
    if kind.group(1) == "own-lib" and re.search(r"とは( — |$)|の定義( — |$)", title.group(1)):
        return None  # 概念ページの台帳に入るまで描かない
    main, _, sub = html.unescape(title.group(1)).partition(" — ")
    if not sub:
        m = re.search(r'<p class="reader-subtitle">(.*?)</p>', page_html, re.S)
        sub = text(m.group(1)) if m else ""
    steps = 0
    if kind.group(1) == "proc":
        steps = sum(bool(re.match(r"[0-9０-９]+[\s.．]", text(h))) for h in re.findall(r"<h[23]\b[^>]*>(.*?)</h[23]>", page_html, re.S))
    return [kind.group(1), main.strip(), sub.strip(), steps if 3 <= steps <= 7 else 0]


def head(page_html: str, md: str, out: Path) -> str:
    """専用の画像の無いページなら、画像を今の字にそろえ、head に共有画像の印を入れて返す。"""
    if out.parent.name not in ("reader", "joushiki") or '<meta property="og:image"' in page_html:
        return page_html
    page, word = out.stem, word_of(page_html, md, out.stem)
    if not word:
        return page_html
    known = words()
    if known.get(page) != word or not (PD / DIR / f"{page}.png").exists():
        draw(page, word)
        known[page] = word
        WORDS.write_text("{\n" + ",\n".join(f"{json.dumps(k)}: {json.dumps(v, ensure_ascii=False)}" for k, v in sorted(known.items())) + "\n}\n",
                         encoding="utf-8")
    if word[0] == "joushiki":
        alt = f"題「{word[1]}」と、動かない中心がつくるくぼみの図" if word[-1] == "well" else f"題「{word[1]}」と、{word[2]} の点のうち {' と '.join(map(str, word[3:]))} が濃い図"
    elif word[0] == "concept":
        alt = f"「{word[1]}」のクラスの箱。性質の名は、{'・'.join(word[2])}" + (f"。働きの名は、{'・'.join(word[3])}" if word[3] else "")
    elif '<html lang="en"' in page_html:
        alt = f"{word[1]}. {ALT_EN[word[0]]}"
    else:
        alt = f"「{word[1]}」。{ALT[word[0]]}"
    url = f"{SITE}{DIR}{page}.png"
    tags = "".join(f"    <meta {t}>\n" for t in (
        f'property="og:image" content="{url}"', 'property="og:image:width" content="1200"', 'property="og:image:height" content="630"',
        f'property="og:image:alt" content="{esc(alt)}"', 'name="twitter:card" content="summary_large_image"',
        f'name="twitter:image" content="{url}"'))
    page_html = re.sub(r'[ \t]*<meta name="twitter:(?:image|card)"[^>]*>\n', "", page_html)
    site = re.search(r'[ \t]*<meta property="og:site_name"[^>]*>\n', page_html)
    if not site:
        sys.exit(f"ERROR: 共有画像の印を入れる所（og:site_name）が雛形に無い（{page}）")
    return page_html[:site.end()] + tags + page_html[site.end():]


if __name__ == "__main__":
    if sys.argv[1:] != ["--all"]:
        sys.exit(__doc__)
    for k, v in words().items():
        draw(k, v)
