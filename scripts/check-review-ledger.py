#!/usr/bin/env python3
"""ChatGPT のレビューの答えがあるのに、レビューの台帳（pd/content/reviews.json）に行が無い読み物を知らせる。

型 K の K0（2026-12-12）：レビューを受けて直したのに、`pd/scripts/review_log.py add` を回さず、台帳と
頭の注意書きの最終レビューの行に記録が無いまま終わった。確認の文では止まらないので、check.sh で知らせる
（docs/rules-rework/PLAN.md の手順 5・2026-12-16）。

見るもの：本体の checkout の `.cache/chatgpt-review/box/<話題>/`（git に入らない。手元だけ）のうち、
答え（`NN-reply.md`）があり、話題の名前から読み物（`pd/reader/<名前>.html`）が引けるもの。
話題の名前は、終わりの `-astra`・`-sol`・`-2`・`-w1214`・`-diff-w1214`・`-a`〜`-c` を外して読み物の名前にする。
台帳のそのページに、頼んだ版（meta の commit）か、それより後の版の行（ai・ai-diff・shikkuri のどれでも）があれば足りている。
無ければ、そのページと話題を並べる。答えを読んだうえで直さないと決めたものも並ぶので、止めずに知らせるだけ。

使い方：
  python3 -I scripts/check-review-ledger.py           数と一覧を出す（止めない）
  python3 -I scripts/check-review-ledger.py --count   数だけ
  python3 -I scripts/check-review-ledger.py --strict  当たりがあれば 1 で終わる
box が無い所（GitHub Actions など）では、何も見ずに 0 で終わる。
"""
from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LEDGER = ROOT / "pd/content/reviews.json"


def git(*args: str) -> subprocess.CompletedProcess:
    return subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True)


def box_dir() -> Path:
    common = git("rev-parse", "--path-format=absolute", "--git-common-dir").stdout.strip()
    main = Path(common).parent if common else ROOT
    return main / ".cache/chatgpt-review/box"


def page_of(topic: str) -> str:
    s = re.sub(r"-(?:astra|sol)(?:-\d+)?$", "", topic)
    s = re.sub(r"-(?:diff-)?w\d{4}$", "", s)
    s = re.sub(r"-diff$", "", s)
    s = re.sub(r"-[a-c]$", "", s)
    return s + ".html"


def later_or_same(box_commit: str, row_commit: str) -> bool:
    if not row_commit:
        return False
    if row_commit.startswith(box_commit) or box_commit.startswith(row_commit):
        return True
    return git("merge-base", "--is-ancestor", box_commit, row_commit).returncode == 0


def main() -> int:
    args = set(sys.argv[1:])
    box = box_dir()
    if not box.is_dir():
        print("   レビューの答えの置き場（.cache/chatgpt-review/box）が無いので見ない")
        return 0
    pages = json.loads(LEDGER.read_text(encoding="utf-8"))["pages"]
    missing = []
    for d in sorted(p for p in box.iterdir() if p.is_dir()):
        meta = d / "meta"
        if not meta.is_file():
            continue
        if not any(f.stat().st_size > 0 for f in d.glob("*-reply.md")):
            continue
        m = re.search(r"commit=([0-9a-f]+)", meta.read_text(encoding="utf-8"))
        if not m:
            continue
        page = page_of(d.name)
        if not (ROOT / "pd/reader" / page).is_file():
            continue
        rows = pages.get(page, [])
        if any(later_or_same(m.group(1), r.get("commit", "")) for r in rows):
            continue
        missing.append((page, d.name, m.group(1)[:9], len(rows)))

    head = f"   レビューの答えがあるのに、台帳にその版か後の版の行が無い読み物：{len(missing)} 件"
    if "--count" in args:
        print(head + ("" if missing else "　無し"))
    else:
        print(head + ("" if missing else "　無し"))
        for page, topic, c, n in missing:
            print(f"     {page}　話題 {topic}（頼んだ版 {c}・台帳の行 {n}）")
        if missing:
            print("   直しを入れたなら：python3 -I pd/scripts/review_log.py add <ページ> --ai \"ChatGPT（<meta のモデル>）\" --commit <meta の commit>")
    return 1 if ("--strict" in args and missing) else 0


if __name__ == "__main__":
    sys.exit(main())
