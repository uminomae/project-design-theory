#!/usr/bin/env bash
# scripts/state-judge-hook.sh の試し（2026-12-28）。使い方：bash scripts/test-state-judge-hook.sh（全部通れば 0）
set -u
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
HOOK="$ROOT/scripts/state-judge-hook.sh"
T="$(mktemp -d "${TMPDIR:-/tmp}/state-judge.XXXXXX")"
fail=0
check() {  # $1：説明、$2：出力に含むはずの語（空なら、出力なし）、$3：入力
  local out; out=$(printf '%s' "$3" | CLAUDE_PROJECT_DIR="$ROOT" bash "$HOOK" 2>&1)
  if { [ -z "$2" ] && [ -z "$out" ]; } || { [ -n "$2" ] && [[ "$out" == *"$2"* ]]; }; then echo "  ok   $1"
  else echo "  NG   $1：${out:0:200}"; fail=1; fi
}
J='恐れ・囚われ・耐性を見た。\n| 場面 | 状態 |\n| 川 | 揺れている |'
: > "$T/none.jsonl"
echo '{"type":"assistant","message":{"content":[{"type":"tool_use","name":"Bash","input":{"command":"for v in 恐れ 囚われ; do python3 -I scripts/state-judge-refs.py $v; done"}}]}}' > "$T/read.jsonl"
{ cat "$T/read.jsonl"; echo '{"type":"system","subtype":"compact_boundary"}'; } > "$T/compact.jsonl"
stop() { printf '{"hook_event_name":"Stop","stop_hook_active":%s,"transcript_path":"%s","last_assistant_message":"%s"}' "$1" "$2" "$3"; }
check "判定の頼みに、プロンプトの全文を渡す" "出す前に見ること" '{"hook_event_name":"UserPromptSubmit","prompt":"山月記の心の状態を判定して"}'
check "関係の無い発言には、何も渡さない" "" '{"hook_event_name":"UserPromptSubmit","prompt":"リンクの色を直して"}'
check "git の状態の話には、何も渡さない" "" '{"hook_event_name":"UserPromptSubmit","prompt":"いまの git の状態を見て"}'
check "引き先を出していない判定は、続けさせる" '"decision": "block"' "$(stop false "$T/none.jsonl" "$J")"
check "引き先を出した判定は、止めない" "" "$(stop false "$T/read.jsonl" "$J")"
check "要約のあとは、読み直させる" '"decision": "block"' "$(stop false "$T/compact.jsonl" "$J")"
check "続けさせたあとは、止めない" "" "$(stop true "$T/none.jsonl" "$J")"
check "判定の表が無い返事は、止めない" "" "$(stop false "$T/none.jsonl" "恐れ・囚われ・耐性の話だけ")"
python3 -I "$ROOT/scripts/state-judge-refs.py" --check || fail=1
rm -r "$T"
[ $fail -eq 0 ] && echo "全部通った" || echo "落ちたものがある"
exit $fail
