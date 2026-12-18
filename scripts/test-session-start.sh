#!/usr/bin/env bash
# .claude/hooks/session-start.sh の試し（2026-12-18）。いつも 0 で終わり、要点の見出しを出すか。
# worktree で回すと sync-develop.sh も回る（サンドボックスの中では fetch が通らず「揃わなかった」と出るのは正しい動き）。
cd "$(git rev-parse --show-toplevel)" || exit 1
out="$(echo '{"source":"startup"}' | CLAUDE_PROJECT_DIR="$PWD" bash .claude/hooks/session-start.sh 2>&1)"; code=$?
ng=0
[ "$code" = 0 ] && echo "ok   0 で終わる" || { echo "NG   終了コード $code"; ng=1; }
printf '%s' "$out" | grep -q '^== 始めの手順' && echo "ok   見出しを出す" || { echo "NG   見出しが無い"; ng=1; }
[ "${#out}" -lt 12000 ] && echo "ok   出力は 12,000 字未満（${#out} 字）" || { echo "NG   出力が大きい（${#out} 字）"; ng=1; }
exit $ng
