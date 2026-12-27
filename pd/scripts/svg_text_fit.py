#!/usr/bin/env python3
"""道具が描く UML の図で、字が箱からはみ出すか、字どうしが重なっていないかを測る（2026-12-25）。

図を描く道具は種類ごとに分かれていて、長い名が来るたびに、道具ごとに同じはみ出しをくり返した。
道具の側の折り方でなく、出来た図を測る。使う所は二つ：
- 組み立て（concept_pages_markup.py）：図を書く前に must_fit を呼び、当たれば止まる。
- 検査（scripts/check-uml-marks.py・check.sh）：置いてある uml-*.svg と concept-*-definition.svg の全部。
当たったら、名を短くするか、「### N　短い名 — 補い」のように補いをダッシュの後ろへ移す。それでも入らなければ、描く道具の箱か折り方を直す。

字の幅は見積もり（全角 1 字・半角 0.55 字）。手で描いた図は、箱の外に字を置くものがあるので対象にしない。
手で見るとき：python3 -I pd/scripts/svg_text_fit.py <図.svg> …
"""
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

SLACK = 2  # 見積もりの誤差として見逃す幅
MOVE = re.compile(r"\s*(?:translate\(\s*(-?[\d.]+)[ ,]*(-?[\d.]+)?\s*\))?\s*(?:scale\(\s*([\d.]+)\s*\))?\s*")


def _ems(s):
    half = sum(1 for c in s if ord(c) < 0x2E80)
    return len(s) - half + half * 0.55


def _num(v, default=0.0):
    m = re.match(r"-?[\d.]+", v or "")
    return float(m[0]) if m else default


def _read(svg):
    """四角の並び [(左, 上, 幅, 高さ)] と、字の並び [(字, 左, 上, 幅, 高さ)]"""
    rects, texts = [], []

    def walk(n, dx, dy, k, fs, anchor):
        tag = n.tag.split("}")[-1]
        if tag in ("defs", "style", "title", "desc", "marker"):
            return
        if n.get("transform"):
            m = MOVE.fullmatch(n.get("transform"))
            if not m:
                raise ValueError(f"測れない transform がある：{n.get('transform')}")
            dx, dy, k = dx + k * float(m[1] or 0), dy + k * float(m[2] or 0), k * float(m[3] or 1)
        fs, anchor = _num(n.get("font-size"), fs), n.get("text-anchor", anchor)
        x, y = _num(n.get("x")) * k + dx, _num(n.get("y")) * k + dy
        # 押せる範囲を広げる透明な帯（uml-link__hit）は、見える箱ではないので数えない
        if tag == "rect" and "%" not in (n.get("width") or "") and "uml-link__hit" not in (n.get("class") or ""):
            rects.append((x, y, _num(n.get("width")) * k, _num(n.get("height")) * k))
        if tag == "text":
            s = "".join(n.itertext()).strip()
            if s and not any(c.get("x") or c.get("dy") for c in n):
                w = _ems(s) * fs * k
                left = x - w / 2 if anchor == "middle" else x - w if anchor == "end" else x
                texts.append((s, left, y - fs * k * 0.8, w, fs * k))
            return
        for c in n:
            walk(c, dx, dy, k, fs, anchor)
    walk(ET.fromstring(svg), 0, 0, 1, 16, "start")
    return rects, texts


def faults(svg):
    """はみ出しと重なりを、読める文で返す。無ければ空"""
    rects, texts = _read(svg)
    out = []
    for s, x, y, w, h in texts:
        cx, cy = x + w / 2, y + h / 2
        box = [r for r in rects if r[0] <= cx <= r[0] + r[2] and r[1] <= cy <= r[1] + r[3]]
        if not box:
            continue
        bx, by, bw, bh = min(box, key=lambda r: r[2] * r[3])  # 字の真ん中が入る、いちばん小さい箱
        over = max(bx - x, x + w - bx - bw)
        if over > SLACK:
            out.append(f"「{s}」が箱の横に {over:.0f} はみ出す")
        if y < by - SLACK or y + h > by + bh + SLACK:
            out.append(f"「{s}」が箱の縦にはみ出す")
    for i, (s, x, y, w, h) in enumerate(texts):
        for t, x2, y2, w2, h2 in texts[i + 1:]:
            if min(x + w, x2 + w2) - max(x, x2) > 4 and min(y + h, y2 + h2) - max(y, y2) > min(h, h2) * 0.25:
                out.append(f"「{s}」と「{t}」が重なる")
    return out


def must_fit(svg, name):
    """組み立てで図を書く前に通す。当たれば止め、無ければ svg をそのまま返す"""
    bad = faults(svg)
    if bad:
        raise ValueError(f"{name}：図の字が収まらない（直し方は svg_text_fit.py の頭）：" + "／".join(bad))
    return svg


if __name__ == "__main__":
    hit = 0
    for p in sys.argv[1:]:
        for f in faults(Path(p).read_text(encoding="utf-8")):
            hit = 1
            print(f"{p}：{f}")
    sys.exit(hit)
