#!/usr/bin/env python3
"""ChatGPT・Fable のレビューを受けたのに、レビューの台帳（pd/content/reviews.json）に行が無い読み物を知らせる。

型 K の K0（2026-12-12）：レビューを受けて直したのに、`pd/scripts/review_log.py add` を回さず、台帳と
頭の注意書きの最終レビューの行に記録が無いまま終わった。確認の文では止まらないので、check.sh で知らせる
（docs/rules-rework/PLAN.md の手順 5・2026-12-16）。

見るもの（どちらも本体の checkout の `.cache/`。git に入らない。手元だけ）：
- ChatGPT：`chatgpt-review/box/<話題>/` のうち、答え（`NN-reply.md`）があり、話題の名前から読み物
  （`pd/reader/<名前>.html` か `pd/ai-collab/<名前>.html`）が引けるもの。話題の名前は、終わりの `-20270101`・`-astra`・
  `-sol`・`-2`・`-w1214`・`-diff-w1214`・`-a`〜`-c` を外して読み物の名前にする。
- Fable：`fable-review/asked.tsv`（日付・ページ・見せる commit）。Fable はエージェントで頼むので、答えの決まった置き場が無い。
  頼む前に `--asked-fable` で一行足しておく（2027-01-01）。
台帳のそのページに、頼んだ版（meta の commit）か、それより後の版の行（ai・ai-diff・shikkuri のどれでも）があれば足りている。
無ければ、そのページと話題を並べる。答えを読んだうえで直さないと決めたものも並ぶので、止めずに知らせるだけ。

使い方：
  python3 -I scripts/check-review-ledger.py           数と一覧を出す（止めない）
  python3 -I scripts/check-review-ledger.py --count   数だけ
  python3 -I scripts/check-review-ledger.py --strict  当たりがあれば 1 で終わる
  python3 -I scripts/check-review-ledger.py --asked-fable <ページ>.html [--commit SHA]
                                                      Fable に頼む前に、頼んだことを残す（commit は無ければ HEAD）
どちらの置き場も無い所（GitHub Actions など）では、何も見ずに 0 で終わる。
"""
from __future__ import annotations

import json
import re
import subprocess
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LEDGER = ROOT / "pd/content/reviews.json"
PAGE_DIRS = ("pd/reader", "pd/ai-collab")


def git(*args: str) -> subprocess.CompletedProcess:
    return subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True)


def cache_dir() -> Path:
    common = git("rev-parse", "--path-format=absolute", "--git-common-dir").stdout.strip()
    main = Path(common).parent if common else ROOT
    return main / ".cache"


def page_of(topic: str) -> str:
    s = re.sub(r"-20\d{6}$", "", topic)
    s = re.sub(r"-(?:astra|sol)(?:-\d+)?$", "", s)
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


def is_page(name: str) -> bool:
    return any((ROOT / d / name).is_file() for d in PAGE_DIRS)


def chatgpt_asked(box: Path) -> list[tuple[str, str, str]]:
    """答えのある話題：(ページ, 見出し, 頼んだ commit)。"""
    found = []
    for d in sorted(p for p in box.iterdir() if p.is_dir()) if box.is_dir() else []:
        meta = d / "meta"
        if not meta.is_file() or not any(f.stat().st_size > 0 for f in d.glob("*-reply.md")):
            continue
        m = re.search(r"commit=([0-9a-f]+)", meta.read_text(encoding="utf-8"))
        if m and is_page(page_of(d.name)):
            found.append((page_of(d.name), f"話題 {d.name}", m.group(1)))
    return found


def fable_asked(log: Path) -> list[tuple[str, str, str]]:
    found = []
    for line in log.read_text(encoding="utf-8").splitlines() if log.is_file() else []:
        day, page, commit = line.split("\t")
        if is_page(page):
            found.append((page, f"Fable {day}", commit))
    return found


def add_fable(log: Path, argv: list[str]) -> int:
    page = argv[0] if argv else ""
    if not is_page(page) or argv[1:2] not in ([], ["--commit"]) or len(argv) not in (1, 3):
        print("使い方：--asked-fable <ページ>.html [--commit SHA]（ページは " + "・".join(PAGE_DIRS) + " の中の名前）", file=sys.stderr)
        return 2
    sha = git("rev-parse", "--verify", "-q", (argv[2] if len(argv) == 3 else "HEAD") + "^{commit}").stdout.strip()
    if not sha:
        print(f"commit が無い：{argv[2]}", file=sys.stderr)
        return 2
    log.parent.mkdir(parents=True, exist_ok=True)
    with log.open("a", encoding="utf-8") as f:
        f.write(f"{date.today().isoformat()}\t{page}\t{sha}\n")
    print(f"残した：{page}（見せる版 {sha[:9]}）。直しを入れたら、同じ commit で台帳に足す：")
    print(f'  python3 -I pd/scripts/review_log.py add {page} --ai "Claude Fable 5.2" --commit {sha[:9]}')
    return 0


def main() -> int:
    argv = sys.argv[1:]
    cache = cache_dir()
    box, log = cache / "chatgpt-review/box", cache / "fable-review/asked.tsv"
    if argv[:1] == ["--asked-fable"]:
        return add_fable(log, argv[1:])
    if not box.is_dir() and not log.is_file():
        print("   レビューの記録の置き場（.cache/chatgpt-review/box・.cache/fable-review/asked.tsv）が無いので見ない")
        return 0
    pages = json.loads(LEDGER.read_text(encoding="utf-8"))["pages"]
    missing = []
    for page, label, commit in chatgpt_asked(box) + fable_asked(log):
        rows = pages.get(page, [])
        if not any(later_or_same(commit, r.get("commit", "")) for r in rows):
            missing.append((page, label, commit[:9], len(rows)))

    print(f"   レビューを頼んだのに、台帳にその版か後の版の行が無い読み物：{len(missing)} 件" + ("" if missing else "　無し"))
    if "--count" not in argv:
        for page, label, c, n in missing:
            print(f"     {page}　{label}（頼んだ版 {c}・台帳の行 {n}）")
        if missing:
            print("   直しを入れたなら：python3 -I pd/scripts/review_log.py add <ページ> --ai \"<モデルの正式名称>\" --commit <頼んだ版>")
    return 1 if ("--strict" in argv and missing) else 0


if __name__ == "__main__":
    sys.exit(main())
