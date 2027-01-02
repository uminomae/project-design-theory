#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""創造の五段階の図（Ver.1.4）の英語版を作る。

日本語の図 assets/img/creation-five-stages-v1-4.jpg（build-creation-five-stages.py が作る）は変えない。絵を写し、字だけを消して英語で書き直す。
英語の字は cs/knowledge/schema/five-stages.en.md の表に合わせる。
出力: assets/img/creation-five-stages-v1-4-en.jpg・assets/ogp/creation-framework-en.jpg（1200×630）
使い方: python3 scripts/build-creation-five-stages-en.py（macOS の Avenir Next を使う）
"""
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "assets/img/creation-five-stages-v1-4.jpg"
OUT = ROOT / "assets/img/creation-five-stages-v1-4-en.jpg"
OGP = ROOT / "assets/ogp/creation-framework-en.jpg"
FONT = "/System/Library/Fonts/Avenir Next.ttc"
FACE = {"bold": 0, "demi": 2, "medium": 5}

DARK, GREY, WHITE = (28, 28, 30), (72, 70, 68), (250, 250, 248)
COLS, ROWS = [612, 864, 1117, 1370], [757, 815, 874, 933, 992, 1051, 1109]

# (x0, y0, x1, y1, 字は明るいか)
ERASE = [(520, 15, 1480, 145, False), (60, 180, 335, 365, True), (450, 185, 800, 360, False),
         (835, 180, 1175, 365, False), (1272, 185, 1575, 328, False), (1272, 328, 1628, 360, False), (1704, 185, 2030, 382, True),
         (630, 1115, 1350, 1148, False)]
ERASE += [(COLS[c] + 4, ROWS[r] + 5, COLS[c + 1] - 4, ROWS[r + 1] - 5, False) for r in range(6) for c in range(3) if r or c]

STAGES = [
    (76, "1  Field", WHITE, WHITE, ["A stable state, like the sea", "before waves rise.", "A starting point in theory."]),
    (455, "2  Wave", DARK, GREY, ["Differences arise in the field", "and rise as a sway. The situation", "changes; the differences part", "and face each other."]),
    (850, "3  Edge", DARK, GREY, ["The border where different", "things meet and collide.", "New relations and rules", "arise there."]),
    (1281, "4  Vortex", DARK, GREY, ["Rises as one whole. The two", "remain distinguishable, yet", "it is as if they were one."]),
    (1710, "5  Bundle", WHITE, WHITE, ["Several vortices that appear in", "the same era as the field sways.", "When they affect one another", "and remain as a new form,", "it becomes the next field."]),
]
TABLE = [["", "Structure", "Process"], ["Field", "Nothing (hard to perceive)", "Drifting"],
         ["Wave", "Sway, opposition", "Separation"], ["Edge", "Border, relation", "Meeting, collision"],
         ["Vortex", "Individual, rising", "Embracing"], ["Bundle", "Direction", "Gathering"]]


def font(face, size):
    return ImageFont.truetype(FONT, size, index=FACE[face])


def erase(img, box):
    """字の画素だけを覆いにし、まわりの色をなじませて埋める。"""
    x0, y0, x1, y1, light = box
    pad = 24
    area = (max(0, x0 - pad), max(0, y0 - pad), min(img.width, x1 + pad), min(img.height, y1 + pad))
    crop = img.crop(area)
    big, small = ImageFilter.MaxFilter(23), ImageFilter.MinFilter(23)
    base = crop.filter(small).filter(big) if light else crop.filter(big).filter(small)
    diff = ImageChops.difference(crop.convert("L"), base.convert("L"))
    inside = Image.new("L", crop.size, 0)
    inside.paste(255, (x0 - area[0], y0 - area[1], x1 - area[0], y1 - area[1]))
    mask = ImageChops.multiply(diff.point(lambda v: 255 if v > 9 else 0).filter(ImageFilter.MaxFilter(7)), inside)
    out = Image.composite(base, crop, mask)
    for rad, times in ((24, 40), (8, 30), (4, 40), (2, 60), (1, 80)):
        for _ in range(times):
            out = Image.composite(out.filter(ImageFilter.BoxBlur(rad)), crop, mask)
    img.paste(out, area[:2])


def put(d, xy, text, f, fill, anchor, width):
    w = d.textlength(text, font=f)
    if w > width:
        raise SystemExit(f"字が枠からはみ出す: {text!r} {w:.0f} > {width}")
    d.text(xy, text, font=f, fill=fill, anchor=anchor)


def main():
    img = Image.open(SRC).convert("RGB")
    for box in ERASE:
        erase(img, box)
    d = ImageDraw.Draw(img)
    put(d, (1000, 76), "Five Stages of Creation: Structure and Process", font("bold", 50), DARK, "mm", 1250)
    limits = [330, 380, 400, 390, 325]
    for (x, head, c1, c2, lines), lim in zip(STAGES, limits):
        put(d, (x, 230), head, font("bold", 46), c1, "ls", lim)
        for i, t in enumerate(lines):
            # 五行になる束は、渦の絵に重ならないように字を小さくする
            size, step = (21, 25) if len(lines) > 4 else (23, 27)
            put(d, (x, 277 + i * step), t, font("demi", size), c2, "ls", lim)
    for r, row in enumerate(TABLE):
        for c, t in enumerate(row):
            if t:
                mid = ((COLS[c] + COLS[c + 1]) / 2, (ROWS[r] + ROWS[r + 1]) / 2)
                put(d, mid, t, font("bold", 24 if len(t) < 20 else 18), DARK, "mm", COLS[c + 1] - COLS[c] - 10)
    put(d, (990, 1132), "The five stages look like steps, and they also look as if they happen at the same time.",
        font("demi", 20), GREY, "mm", 1000)
    img.save(OUT, quality=90)
    # 日本語版の共有画像と同じく、下の注の行を落として 1200×630 にする
    img.crop((0, 0, img.width, 1118)).resize((1200, 630), Image.LANCZOS).save(OGP, quality=88)
    print(OUT, OGP)


if __name__ == "__main__":
    main()
