#!/usr/bin/env python3
"""読み物の、開いた本文の量を数えて知らせる（止めない）。

決まりは docs/rules/structure.md「文章量を減らす手順」。一段落は 140 字を目安に、長くて 280 字（pjdhiro 2026-12-26）。
開いた本文は、章（##）の中の、畳み（details）・表・箇条・カード・引用・図の外にある段落。
字数は、タグとリンクの行き先を外し、空白を除いて数える。作り方・出典の章は見ない。
英語版（-en.md）は、字の数え方が合わないので見ない。

知らせるのは三つ：
- 長すぎる段落：LIMIT 字を超える段落が一本でもある
- 長めの段落が多い：目安の LONG 字を超える段落が、開いた段落の SHARE 以上で、かつ MIN_LONG 本以上ある
- 文だけの章：開いた地の文が PLAIN 字を超えるのに、表・箇条・畳み・図が一つも無い（小見出しだけでは足りない）

使い方：
  python3 -I scripts/check-text-volume.py              commit しようとしている正本（READER-*.md）
  python3 -I scripts/check-text-volume.py ファイル…    そのファイル
  python3 -I scripts/check-text-volume.py --all        全部の正本（数のまとめだけ）
終わりの番号：0 知らせ無し・3 知らせあり・1 回せなかった
"""
from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LONG, LIMIT, SHARE, MIN_LONG, PLAIN = 140, 280, 0.4, 5, 600
SKIP = re.compile(r"出典|作り方|集め方|参考文献|文責|このページについて|保持論点")


def count(text: str) -> int:
    text = re.sub(r"\]\([^)]*\)", "", text)
    text = re.sub(r"<[^>]+>", "", text)
    return len(re.sub(r"[\s\[\]*`]", "", text))


def drop_details(text: str) -> str:
    """入れ子の畳みも外す。"""
    out, depth, pos = [], 0, 0
    for m in re.finditer(r"<details\b[^>]*>|</details>", text):
        if depth == 0:
            out.append(text[pos:m.start()])
        depth = depth + 1 if m.group().startswith("<details") else max(0, depth - 1)
        pos = m.end()
    if depth == 0:
        out.append(text[pos:])
    return "\n\n".join(out)


def measure(source: str) -> dict:
    source = re.sub(r"<!--(?!FIGURE).*?-->", "", source, flags=re.S)
    parts = re.split(r"(?m)^## +(.+)$", source)
    paras, plain, folds, chapters = [], [], 0, 0
    for title, body in zip(parts[1::2], parts[2::2]):
        if SKIP.search(title):
            continue
        chapters += 1
        n_folds = len(re.findall(r"<details\b", body))
        folds += n_folds
        body = drop_details(body)
        helps = n_folds or re.search(r"(?m)^\s*(\||[-*] |\d+\. )|<(table|ul|ol|figure|svg|img)\b|<!--FIGURE", body)
        body = re.sub(r"<!--.*?-->", "", body, flags=re.S)
        here = []
        for block in re.split(r"\n\s*\n", body):
            block = block.strip()
            if not block or re.match(r"#|\||>|[-*] |\d+\. |<(?!a id|strong|em|b>|span)", block):
                continue
            n = count(block)
            if n:
                here.append(n)
        paras += here
        if sum(here) > PLAIN and not helps:
            plain.append((title.strip(), sum(here)))
    long = [n for n in paras if n > LONG]
    return {"chapters": chapters, "paras": len(paras), "chars": sum(paras), "long": len(long), "over": sum(n > LIMIT for n in paras),
            "max": max(paras, default=0), "folds": folds, "plain": plain,
            "too_long": len(long) >= MIN_LONG and len(long) >= len(paras) * SHARE}


def staged() -> list[str]:
    r = subprocess.run(["git", "diff", "--cached", "--name-only", "--diff-filter=ACMR", "-z"],
                       cwd=ROOT, capture_output=True, check=True)
    return [f for f in r.stdout.decode().split("\0") if re.search(r"/READER-[^/]*\.md$", f)]


def main(argv: list[str]) -> int:
    everything = argv == ["--all"]
    if everything:
        files = sorted(str(p.relative_to(ROOT)) for p in ROOT.glob("*/knowledge/research/*/READER-*.md"))
    else:
        files = argv or staged()
    files = [f for f in files if not f.endswith("-en.md")]
    hits = 0
    for name in files:
        m = measure((ROOT / name).read_text(encoding="utf-8"))
        if not (m["over"] or m["too_long"] or m["plain"]):
            continue
        hits += 1
        if everything:
            continue
        print(f"  {name}：開いた地の文 {m['chars']} 字・{m['paras']} 段落・畳み {m['folds']}")
        if m["over"]:
            print(f"    上限の {LIMIT} 字を超える段落が {m['over']} 本（いちばん長いものは {m['max']} 字）")
        if m["too_long"]:
            print(f"    目安の {LONG} 字を超える段落が {m['long']} 本（いちばん長いものは {m['max']} 字）")
        for title, n in m["plain"]:
            print(f"    文だけの章（{n} 字。表・箇条・畳み・図が無い）：{title}")
    if everything:
        print(f"正本 {len(files)} 枚のうち、知らせの当たるもの {hits} 枚")
    return 3 if hits else 0


if __name__ == "__main__":
    try:
        sys.exit(main(sys.argv[1:]))
    except (OSError, subprocess.CalledProcessError, UnicodeDecodeError) as e:
        print(e, file=sys.stderr)
        sys.exit(1)
