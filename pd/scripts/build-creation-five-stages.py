#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""創造の五段階の図の日本語版（Ver.1.4）を、Ver.1.3 の絵から作る。

絵は変えない。束の説明と版の番号の字だけを消して書き直す。束の字は cs/knowledge/schema/five-stages.md の一文に合わせる。
英語版は、このあと build-creation-five-stages-en.py で作る。
出力: assets/img/creation-five-stages-v1-4.jpg・assets/ogp/creation-framework.jpg（1200×630）
使い方: python3 scripts/build-creation-five-stages.py（macOS のヒラギノ角ゴシックを使う）
"""
import importlib.util
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "assets/img/creation-five-stages-v1-3.jpg"
OUT = ROOT / "assets/img/creation-five-stages-v1-4.jpg"
OGP = ROOT / "assets/ogp/creation-framework.jpg"
FONT = "/System/Library/Fonts/ヒラギノ角ゴシック W6.ttc"
BUNDLE = ["場が揺らぎ、同じ時代に現れた、", "いくつもの渦の集まり。", "影響し合い、新しい形として", "残ると、次の場になる。"]


def main():
    spec = importlib.util.spec_from_file_location("five_en", Path(__file__).with_name("build-creation-five-stages-en.py"))
    en = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(en)
    assert "".join(BUNDLE)[:-1] in (ROOT.parent / "cs/knowledge/schema/five-stages.md").read_text(encoding="utf-8"), "束の一文が正本と違う"
    img = Image.open(SRC).convert("RGB")
    en.erase(img, (1704, 262, 2000, 360, True))
    en.erase(img, (1850, 26, 2002, 72, False))
    d = ImageDraw.Draw(img)
    for i, t in enumerate(BUNDLE):
        en.put(d, (1711, 288 + i * 29), t, ImageFont.truetype(FONT, 21), en.WHITE, "ls", 325)
    en.put(d, (1995, 61), "Ver.1.4", ImageFont.truetype(FONT, 36), en.DARK, "rs", 160)
    img.save(OUT, quality=92)
    img.crop((0, 0, img.width, 1118)).resize((1200, 630), Image.LANCZOS).save(OGP, quality=88)
    print(OUT, OGP)


if __name__ == "__main__":
    main()
