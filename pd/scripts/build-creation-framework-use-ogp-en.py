#!/usr/bin/env python3
"""やり方のページの英語版の共有画像（1200×630）を、英語の三つの手順の図から作る。

入力: assets/img/creation-framework-use-steps-en.svg　出力: assets/ogp/creation-framework-use-en.jpg
使い方: python3 scripts/build-creation-framework-use-ogp-en.py（rsvg-convert と Pillow を使う）
"""
import io
import subprocess
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
png = subprocess.run(["rsvg-convert", "-w", "1200", str(ROOT / "assets/img/creation-framework-use-steps-en.svg")],
                     check=True, capture_output=True).stdout
canvas = Image.new("RGB", (1200, 630), "white")
canvas.paste(Image.open(io.BytesIO(png)).convert("RGB"), (0, 55))
canvas.save(ROOT / "assets/ogp/creation-framework-use-en.jpg", quality=90)
