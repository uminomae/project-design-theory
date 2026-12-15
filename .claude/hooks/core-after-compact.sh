#!/usr/bin/env bash
# SessionStart（compact）：自動の要約から再開したとき、毎回読む芯（docs/rules/core.md）を文脈に入れ直す（2026-12-16）。
# 調べ（docs/rules-rework/PLAN.md の手順 1）で、読んだ規約が自動の要約で文脈から落ち、再開した直後に再発した例があった。
# 芯が hook の知らせの大きさ（約 10,000 字）を超えるときは、全文の代わりに Read で読み直すよう知らせる。
# 試し：bash scripts/test-core-after-compact.sh

ROOT="${CLAUDE_PROJECT_DIR:-$(cd "$(dirname "$0")/../.." && pwd)}"
python3 -I - "$ROOT/docs/rules/core.md" <<'PY'
import json, sys
from pathlib import Path

core = Path(sys.argv[1])
if not core.is_file():
    sys.exit(0)
text = core.read_text(encoding="utf-8")
head = "自動の要約から再開しました。要約で落ちた規約の芯（docs/rules/core.md）を入れ直します。返事は日本語で書きます。\n\n"
if len(text) <= 9500:
    ctx = head + text
else:
    ctx = (head + f"芯は {len(text):,} 字あり、この知らせに収まらないので、作業を続ける前に "
           "docs/rules/core.md を Read で終わりまで読んでください。")
print(json.dumps({"hookSpecificOutput": {"hookEventName": "SessionStart", "additionalContext": ctx}}, ensure_ascii=False))
PY
