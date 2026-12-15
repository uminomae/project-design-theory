#!/usr/bin/env bash
# .claude/hooks/guard-reply-language.sh の試し（型 Q・2026-12-16）。偽の会話の記録を作り、わざと英語の文を置いて止まるかを見る。
# 使い方：bash scripts/test-guard-reply-language.sh   （全部通れば 0 で終わる）
set -u
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
HOOK="$ROOT/.claude/hooks/guard-reply-language.sh"
T="$(mktemp -d "${TMPDIR:-/tmp}/guard-lang.XXXXXX")"
fail=0

# $1：記録の名前、$2 以降：assistant の文（最後の user の行のあとに並ぶ）
mk() {
  local name="$1"; shift
  python3 -I - "$T/$name.jsonl" "$@" <<'PY'
import json, sys
path, texts = sys.argv[1], sys.argv[2:]
rows = [
  {"type": "user", "message": {"role": "user", "content": "前の発言"}},
  {"type": "assistant", "message": {"content": [{"type": "text", "text": "Old English line that was already answered by a tool result."}]}},
  {"type": "user", "message": {"role": "user", "content": [{"type": "tool_result", "content": "ok"}]}},
]
for t in texts:
  rows.append({"type": "assistant", "message": {"content": [{"type": "text", "text": t}]}})
rows.append({"type": "assistant", "message": {"content": [{"type": "tool_use", "name": "Bash", "input": {}}]}})
open(path, "w").write("\n".join(json.dumps(r, ensure_ascii=False) for r in rows) + "\n")
PY
}

# $1：期待（block/pass）、$2：event、$3：記録、$4：説明、$5：stop_hook_active（任意）
expect() {
  local want="$1" event="$2" tr="$3" what="$4" active="${5:-false}"
  local payload out rc got
  payload=$(printf '{"hook_event_name":"%s","tool_name":"Bash","transcript_path":"%s","stop_hook_active":%s}' "$event" "$T/$tr.jsonl" "$active")
  out=$(printf '%s' "$payload" | bash "$HOOK" 2>&1); rc=$?
  if [ $rc -eq 2 ] || printf '%s' "$out" | grep -q '"decision": "block"'; then got=block; else got=pass; fi
  if [ "$got" = "$want" ]; then echo "  ok   $what（$got）"; else echo "  NG   $what：期待 $want・結果 $got：$out"; fail=1; fi
}

mk en_progress "Now let me check the hook file and run the tests."
mk ja_progress "hook のファイルを見て、試しを回します。"
mk ja_with_code "\`git merge --ff-only develop\` を回して、\`scripts/check.sh\` で確かめます。"
mk ja_with_codeblock $'次を回します。\n```bash\ngit log --oneline -3 develop and more english words here\n```'
mk ru_progress "Сейчас проверю файл и запущу тесты."
mk mixed_en_line $'hook を書きました。\nAll checks passed and the branch is ready to merge.'
mk short_ok "OK"
mk kanji_only_en "Let me read 規約 now."
mk path_only "docs/rules/stance.md docs/rules/corrections.md"
mk empty

echo "## PreToolUse（途中経過）"
expect block PreToolUse en_progress "英語の途中経過"
expect pass  PreToolUse ja_progress "日本語の途中経過"
expect pass  PreToolUse ja_with_code "コードを含む日本語"
expect pass  PreToolUse ja_with_codeblock "コードの塊の中の英語"
expect block PreToolUse ru_progress "ロシア語の途中経過"
expect block PreToolUse mixed_en_line "日本語の中の英語の一行"
expect pass  PreToolUse short_ok "短い札（OK）"
expect block PreToolUse kanji_only_en "漢字が混じるだけの英語"
expect pass  PreToolUse path_only "パスだけ"
expect pass  PreToolUse empty "文が無い（前の道具の結果より前の英語は見ない）"
echo "## Stop（締めの返事）"
expect block Stop en_progress "英語の締め"
expect pass  Stop ja_progress "日本語の締め"
expect pass  Stop en_progress "書き直しのあと（stop_hook_active）は止めない" true

# last_assistant_message（Stop に直に渡る締めの返事）。記録に文が無くても見る
lam() {  # $1：期待、$2：文、$3：説明
  local payload out got=pass
  payload=$(python3 -I -c 'import json,sys; print(json.dumps({"hook_event_name":"Stop","stop_hook_active":False,"transcript_path":sys.argv[1],"last_assistant_message":sys.argv[2]}))' "$T/empty.jsonl" "$2")
  out=$(printf '%s' "$payload" | bash "$HOOK" 2>&1)
  printf '%s' "$out" | grep -q '"decision": "block"' && got=block
  if [ "$got" = "$1" ]; then echo "  ok   $3（$got）"; else echo "  NG   $3：期待 $1・結果 $got：$out"; fail=1; fi
}
lam block "All done. The hooks are committed and pushed to develop." "記録に無い英語の締め（last_assistant_message）"
lam pass  "hook を develop に入れました。原文：\"the whole of the mechanical power\" は引用です。" "日本語の締めと英語の引用"

rm -rf "$T"
[ $fail -eq 0 ] && echo "全部通った" || echo "落ちたものがある"
exit $fail
