#!/usr/bin/env bash
# 心の状態を判定するときに、手順と引き先のプロンプト（docs/tools/state-judge-prompt.md）を渡す（2026-12-28）。
# 言葉の印象だけで値を決め、repo の定義を引かない誤りを止めるため。
# - UserPromptSubmit：発言が、心の状態の判定の話なら、プロンプトの全文を文脈に入れる。
# - Stop：締めの返事に判定の表があるのに、恐れと囚われの引き先（state-judge-refs.py）を出した記録が無ければ、一度だけ続けさせる。
#   分かるのは開いたかどうかまで。正しく読めたかは見ない。
# settings.json への登録は pjdhiro が行う。登録するまでは動かない。
# 試し：bash scripts/test-state-judge-hook.sh
ROOT="${CLAUDE_PROJECT_DIR:-$(cd "$(dirname "$0")/.." && pwd)}"
HOOK_PAYLOAD="$(cat)" python3 -I - "$ROOT/docs/tools/state-judge-prompt.md" <<'PY'
import json, os, re, sys
from pathlib import Path

try:
    p = json.loads(os.environ.get("HOOK_PAYLOAD") or "{}")
except ValueError:
    sys.exit(0)
doc = Path(sys.argv[1])
event = p.get("hook_event_name", "")
VALUES = ("恐れ", "囚われ", "耐性", "圧", "支え")
NAMES = r"いつも通り|揺れている|守っている|抱えている|変わっている"

if event == "UserPromptSubmit":
    t = p.get("prompt") or ""
    about = re.search(r"状態遷移|心の状態|状態(を|の|が)?(判定|読)|囚われ|とらわれ", t)
    act = re.search(r"判定|テスト|読み?直|読んで|当てはめ|当てて|分析|検討|見直", t)
    if not (about and act) or not doc.is_file():
        sys.exit(0)
    text = doc.read_text(encoding="utf-8")
    if len(text) > 9500:
        text = "心の状態を判定する前に、docs/tools/state-judge-prompt.md を Read で終わりまで読み、それに従う。"
    print(json.dumps({"hookSpecificOutput": {"hookEventName": event, "additionalContext":
        "心の状態の判定に当たるときだけ、次の手順に従う。\n\n" + text}}, ensure_ascii=False))
elif event == "Stop":
    if p.get("stop_hook_active"):
        sys.exit(0)
    msg = p.get("last_assistant_message") or ""
    rows = [x for x in msg.splitlines() if x.lstrip().startswith("|")]
    if sum(v in msg for v in VALUES) < 3 or not any(re.search(NAMES, x) for x in rows):
        sys.exit(0)
    opened = set()
    try:
        lines = Path(p.get("transcript_path") or "").read_text(encoding="utf-8", errors="replace").splitlines()
    except OSError:
        sys.exit(0)
    for line in lines:
        try:
            e = json.loads(line)
        except ValueError:
            continue
        if e.get("subtype") == "compact_boundary":
            opened.clear()   # 要約で、読んだ中身が落ちた
        content = (e.get("message") or {}).get("content") if e.get("type") == "assistant" else None
        for b in content if isinstance(content, list) else []:
            if b.get("type") == "tool_use":
                c = str((b.get("input") or {}).get("command", ""))
                if "state-judge-refs.py" in c:
                    opened |= {v for v in VALUES if v in c}
    miss = [v for v in ("恐れ", "囚われ") if v not in opened]
    if miss:
        print(json.dumps({"decision": "block", "reason":
            f"心の状態の判定に見えるが、{'・'.join(miss)} の引き先を出した記録が無い。docs/tools/state-judge-prompt.md に従い、"
            "python3 -I scripts/state-judge-refs.py <値> で引き先を読んでから、判定を見直して書き直す。"
            "判定ではなく、前の判定の説明だけなら、そう一行添えて終わってよい。"}, ensure_ascii=False))
PY
