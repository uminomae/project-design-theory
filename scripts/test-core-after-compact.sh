#!/usr/bin/env bash
# .claude/hooks/core-after-compact.sh の試し（2026-12-16）。芯の全文が入るか、大きすぎるときに Read を促すかを見る。
# 使い方：bash scripts/test-core-after-compact.sh   （全部通れば 0 で終わる）
set -u
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
HOOK="$ROOT/.claude/hooks/core-after-compact.sh"
T="$(mktemp -d "${TMPDIR:-/tmp}/core-compact.XXXXXX")"
mkdir -p "$T/docs/rules"
fail=0
check() {  # $1：説明、$2：出力に含むはずの語
  local out
  out=$(echo '{"hook_event_name":"SessionStart","source":"compact"}' | CLAUDE_PROJECT_DIR="$T" bash "$HOOK")
  if printf '%s' "$out" | python3 -I -c 'import json,sys; d=json.load(sys.stdin); sys.exit(0 if sys.argv[1] in d["hookSpecificOutput"]["additionalContext"] else 1)' "$2"; then
    echo "  ok   $1"; else echo "  NG   $1：$out"; fail=1; fi
}
cp "$ROOT/docs/rules/core.md" "$T/docs/rules/core.md"
check "今の芯の全文が入る" "$(sed -n '1p' "$ROOT/docs/rules/core.md")"
python3 -I -c "open('$T/docs/rules/core.md','w').write('あ'*11000)"
check "知らせに収まらない芯は Read を促す" "Read で終わりまで"
rm -rf "$T"
[ $fail -eq 0 ] && echo "全部通った" || echo "落ちたものがある"
exit $fail
