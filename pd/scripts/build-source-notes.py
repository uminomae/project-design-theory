#!/usr/bin/env python3
"""出所の小窓の JSON（pd/src/content/source-notes.json）を、正本の md の表から作る（2026-12-21）。

  python3 -I pd/scripts/build-source-notes.py          # md から JSON を書き直す
  python3 -I pd/scripts/build-source-notes.py --check  # JSON が md と食い違えば 1 で終わる（scripts/check.sh）

読み物のあちこちにある「段階の呼び名は、読み物「自我の発達段階とは」の表によります。」のような、
ほかのページの表を指す一文から、その表を小窓で開く（DESIGN-RULES §16 の「出所の小窓」）。
表の正本は、指されるページの正本 md の表のまま。この script が表を読んで JSON にし、
pd/src/source-note.js が小窓に描く。JSON を手で直さない。

足すとき：下の NOTES に一行足す（鍵・正本 md・表の頭の行・行き先の章・小窓の題）。
本文の側は <a href="行き先.html#章" data-source-note="鍵">ページ名</a> と書く。
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "src/content/source-notes.json"

# 鍵 → 正本 md・表の頭の行（その表を探す目印）・行き先（サイトの根 pd/ から）・小窓の題
NOTES = {
    "stage-names": {
        "md": ROOT / "knowledge/research/developmental-stages/READER-developmental-stages.md",
        "head": "| 段階（番号）・大人の割合 | 見方（要約・Claude） |",
        "href": "reader/developmental-stages.html#発達の段階は一般にどう分けられているか",
        "page": "自我の発達段階とは",
        "title": "段階の呼び名（クック＝グロイターの九つの段階）",
        "lead_sentences": 2,
    },
}

ABOUT = ("出所の小窓の中身。正本は各 note の md の表で、この JSON は pd/scripts/build-source-notes.py が作る"
         "（手で直さない）。描くのは pd/src/source-note.js。呼び方：本文に "
         "<a href=\"行き先.html#章\" data-source-note=\"鍵\">ページ名</a>。"
         "cells の一つの行は {s: 太字の語, t: 文, label: 札, en: 英語の呼び名} の空でないものだけを持つ。")

SPAN_EN = re.compile(r'<span class="en">(.*?)</span>')
STRONG = re.compile(r'\*\*(.+?)\*\*')
LINK = re.compile(r'\[([^\]]+)\]\(([^)]+)\)')


def parse_line(raw):
    """表の升の一行を {s, t, label, en} にする。"""
    line = raw.strip()
    out = {}
    m = SPAN_EN.search(line)
    if m:
        out["en"] = m.group(1).strip()
        line = SPAN_EN.sub("", line).strip()
    m = STRONG.match(line)
    if m:
        out["s"] = m.group(1).strip()
        line = line[m.end():].strip()
    elif "：" in line and len(line.split("：", 1)[0]) <= 8:
        label, line = line.split("：", 1)
        out["label"] = label.strip()
        line = line.strip()
    if line:
        out["t"] = line
    return out


def parse_cell(raw):
    return [parse_line(x) for x in raw.split("<br>") if x.strip()]


def split_row(line):
    return [c.strip() for c in line.strip().strip("|").split("|")]


def build_note(key, spec):
    lines = spec["md"].read_text(encoding="utf-8").splitlines()
    try:
        i = next(n for n, l in enumerate(lines) if l.strip() == spec["head"])
    except StopIteration:
        sys.exit(f"{key}: 表の頭の行が {spec['md'].relative_to(ROOT)} に無い：{spec['head']}")
    columns = split_row(lines[i])
    rows = []
    for l in lines[i + 2:]:
        if not l.strip().startswith("|"):
            break
        cells = split_row(l)
        if len(cells) != len(columns):
            sys.exit(f"{key}: 列の数が頭の行と違う行：{l[:60]}")
        rows.append([parse_cell(c) for c in cells])
    # 小窓の頭の一文：表の前の段の、始めの数文
    lead = ""
    for l in reversed(lines[:i]):
        t = l.strip()
        if not t or t.startswith("<div") or t.startswith("<!--"):
            continue
        sents = [s + "。" for s in t.split("。") if s.strip()]
        lead = LINK.sub(r"\1", "".join(sents[: spec["lead_sentences"]]))
        break
    # 出典：表の後の最初の「出典：」の行の、始めの文献（題とリンク）
    cite = None
    for l in lines[i:]:
        if l.startswith("出典："):
            m = re.match(r"出典：(.+?)\[\*?(.+?)\*?\]\((https?://[^)]+)\)", l)
            if m:
                cite = {"text": (m.group(1) + m.group(2)).strip(), "url": m.group(3)}
            break
    note = {"title": spec["title"], "page": spec["page"], "href": spec["href"],
            "source": str(spec["md"].relative_to(ROOT.parent)), "lead": lead,
            "columns": columns, "rows": rows}
    if cite:
        note["cite"] = cite
    return note


def build():
    return {"about": ABOUT, "notes": {k: build_note(k, v) for k, v in NOTES.items()}}


def main():
    text = json.dumps(build(), ensure_ascii=False, indent=1) + "\n"
    if "--check" in sys.argv:
        if not OUT.exists() or OUT.read_text(encoding="utf-8") != text:
            print(f"{OUT.relative_to(ROOT.parent)} が正本の md と合わない。python3 -I pd/scripts/build-source-notes.py で作り直す")
            return 1
        return 0
    OUT.write_text(text, encoding="utf-8")
    print(f"書いた：{OUT.relative_to(ROOT.parent)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
