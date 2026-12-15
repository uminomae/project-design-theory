#!/usr/bin/env bash
# .claude/hooks/guard-large-output.sh の試し（型 K の K4・2026-12-16）。わざと大きなファイルを cat で読む呼び出しを渡し、止まるかを見る。
# 使い方：bash scripts/test-guard-large-output.sh   （全部通れば 0 で終わる）
set -u
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
HOOK="$ROOT/.claude/hooks/guard-large-output.sh"
T="$(mktemp -d "${TMPDIR:-/tmp}/guard-out.XXXXXX")"
head -c 40000 /dev/zero | tr '\0' 'a' > "$T/big.md"
head -c 20000 /dev/zero | tr '\0' 'a' > "$T/half.md"
echo small > "$T/small.md"
fail=0

pre() {  # $1：期待、$2：コマンド、$3：説明
  local payload rc
  payload=$(python3 -I -c 'import json,sys; print(json.dumps({"hook_event_name":"PreToolUse","tool_name":"Bash","cwd":sys.argv[1],"tool_input":{"command":sys.argv[2]}}))' "$T" "$2")
  printf '%s' "$payload" | bash "$HOOK" >/dev/null 2>&1; rc=$?
  local got=pass; [ $rc -eq 2 ] && got=block
  if [ "$got" = "$1" ]; then echo "  ok   $3（$got）"; else echo "  NG   $3：期待 $1・結果 $got"; fail=1; fi
}
post() {  # $1：期待（notice/none）、$2：出力の字数、$3：説明
  local out got=none
  out=$(python3 -I -c 'import json,sys; print(json.dumps({"hook_event_name":"PostToolUse","tool_name":"Bash","tool_response":{"stdout":"a"*int(sys.argv[1]),"stderr":""}}))' "$2" | bash "$HOOK")
  printf '%s' "$out" | grep -q 'additionalContext' && got=notice
  if [ "$got" = "$1" ]; then echo "  ok   $3（$got）"; else echo "  NG   $3：期待 $1・結果 $got"; fail=1; fi
}

echo "## PreToolUse（cat で読む前）"
pre block "cat big.md" "40KB のファイルを cat"
pre block "cat half.md half.md" "20KB を二つ cat（合わせて 40KB）"
pre block "cd $T && cat big.md; echo done" "組んだ呼び出しの中の cat"
pre pass  "cat small.md" "小さなファイル"
pre pass  "cat big.md | grep x" "パイプで絞る"
pre pass  "cat big.md > out.md" "リダイレクト"
pre pass  "grep -n x big.md" "cat でない"
echo "## PostToolUse（出たあと）"
post notice 40000 "40,000 字の出力"
post none 5000 "5,000 字の出力"

rm -rf "$T"
[ $fail -eq 0 ] && echo "全部通った" || echo "落ちたものがある"
exit $fail
