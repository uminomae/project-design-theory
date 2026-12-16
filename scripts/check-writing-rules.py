#!/usr/bin/env python3
"""ページごとの決まりのファイル（writing-rules.json）を見る。

決まりは docs/rules/structure.md「ページごとの決まり（writing-rules.json）」（2026-12-11）。
見るのは四つ：
  1. JSON として読める
  2. containers が並び、どの入れ物にも id・selector・rules（一つ以上）がある。id は重ならない
  3. 同じフォルダの正本 READER-*.md の頭（最初の 10 行）に <!--文章の決まり：…writing-rules.json…--> の印がある
  4. 決まりの中で指している文書（*.md・*.json）が repo にある（パスで書いたものはそのパス、名前だけのものは docs/rules/ か repo の根）
一つでも外れたら 1 で終わる。
"""
import json
import os
import subprocess
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def git_known(root, *specs):
    """git が追うファイルと、まだ add していない新しいファイル（.gitignore で無視されたものは入れない）の絶対の道。"""
    r = subprocess.run(["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard", "--", *specs],
                       cwd=root, capture_output=True, check=True)
    return {os.path.normpath(os.path.join(root, f)) for f in r.stdout.decode("utf-8").split("\0") if f}
SEARCH = ["pd/knowledge", "cs/knowledge", "as/knowledge", "ks/knowledge"]
REF = re.compile(r"[\w./-]+\.(?:md|json)\b")


def exists(ref: str) -> bool:
    if "/" in ref:
        return (ROOT / ref).exists()
    return (ROOT / "docs/rules" / ref).exists() or (ROOT / ref).exists()


def check(path: Path) -> list[str]:
    rel = path.relative_to(ROOT)
    errs = []
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except Exception as e:  # noqa: BLE001
        return [f"{rel}: JSON として読めない（{e}）"]
    cons = data.get("containers")
    if not isinstance(cons, list) or not cons:
        errs.append(f"{rel}: containers が無い")
        cons = []
    seen = set()
    for i, c in enumerate(cons):
        cid = c.get("id") if isinstance(c, dict) else None
        if not cid:
            errs.append(f"{rel}: {i} 番めの入れ物に id が無い")
            continue
        if cid in seen:
            errs.append(f"{rel}: id {cid} が重なっている")
        seen.add(cid)
        if not c.get("selector"):
            errs.append(f"{rel}: {cid} に selector が無い")
        rules = c.get("rules")
        if not isinstance(rules, list) or not rules:
            errs.append(f"{rel}: {cid} に決まり（rules）が無い")
    readers = sorted(path.parent.glob("READER-*.md"))
    if not readers:
        errs.append(f"{rel}: 同じフォルダに正本 READER-*.md が無い")
    for r in readers:
        head = "\n".join(r.read_text(encoding="utf-8").splitlines()[:10])
        if not re.search(r"<!--文章の決まり：[^>]*writing-rules\.json", head):
            errs.append(f"{r.relative_to(ROOT)}: 頭に <!--文章の決まり：…writing-rules.json…--> の印が無い")
    text = json.dumps(data, ensure_ascii=False)
    for ref in sorted(set(REF.findall(text))):
        if ref == "writing-rules.json" or ref.startswith("READER-"):
            continue
        if not exists(ref):
            errs.append(f"{rel}: 指している {ref} が見つからない")
    return errs


def main() -> int:
    files = []
    for d in SEARCH:
        files += sorted((ROOT / d).rglob("writing-rules.json")) if (ROOT / d).exists() else []
    known = git_known(ROOT, "*writing-rules.json")
    files = [f for f in files if os.path.normpath(str(f)) in known]
    errs = []
    for f in files:
        errs += check(f)
    for e in errs:
        print("   " + e)
    print(f"   writing-rules.json：{len(files)} 件・外れ {len(errs)}")
    return 1 if errs else 0


if __name__ == "__main__":
    sys.exit(main())
