#!/usr/bin/env bash
# .claude/hooks/stop-quick-check.sh の試し（2026-12-18）。
# 1. 二度目（stop_hook_active）は止めない  2. 触ったファイルの無い repo では何もしない
# 3. 今の作業ツリーで通る（検査が通る前提）  4. 構文の壊れた .sh を置くと 2 で止める
cd "$(git rev-parse --show-toplevel)" || exit 1
hook=.claude/hooks/stop-quick-check.sh
ng=0
ok() { if [ "$2" = "$3" ]; then echo "ok   $1"; else echo "NG   $1（期待 $3・実際 $2）"; ng=1; fi; }

echo '{"stop_hook_active": true}' | bash "$hook" >/dev/null 2>&1; ok "二度目は止めない" $? 0

tmp="$(mktemp -d "${TMPDIR:-/tmp}/stopcheck.XXXXXX")" || exit 1
[ -d "$tmp" ] || exit 1
git -C "$tmp" init -q || exit 1
echo '{}' | CLAUDE_PROJECT_DIR="$tmp" bash "$hook" >/dev/null 2>&1; ok "触ったファイルが無ければ何もしない" $? 0
rm -rf "$tmp"

echo '{}' | CLAUDE_PROJECT_DIR="$PWD" bash "$hook" >/dev/null 2>&1; ok "今の作業ツリーで通る" $? 0

bad=scripts/__stop-check-broken.sh
printf 'if then\n' > "$bad"
echo '{}' | CLAUDE_PROJECT_DIR="$PWD" bash "$hook" >/dev/null 2>"$bad.err"; code=$?
ok "壊れた .sh で止める" $code 2
grep -q "構文 $bad" "$bad.err" && echo "ok   止めた理由に名前が出る" || { echo "NG   止めた理由に名前が出ない"; ng=1; }
rm -f "$bad" "$bad.err"
exit $ng
