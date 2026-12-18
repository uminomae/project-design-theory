#!/usr/bin/env bash
# SessionStart（startup）：始めの手順を回し、出力をセッションに渡す（2026-12-18・芯 7 の「始め」）。
# 1. bash scripts/session-digest.sh（その日と前の日の記録の要点）
# 2. worktree なら bash scripts/sync-develop.sh（develop に揃える。fetch があるので、hook がサンドボックスの外で動くことに頼る）
# 手順を文で書いても、始めに回し忘れる・組んだ呼び出しで回すことがあったので、仕組みに移した（記事の勧め：手順は文でなく仕組みへ）。
# 出力が大きいと知らせが切られるので、digest は 7,000 字までにし、続きは手で回すよう添える。
# いつも 0 で終わる（始めを止めない）。揃わなかったときは、そう書いて手で回すよう添える。
# 試し：bash scripts/test-session-start.sh

cd "${CLAUDE_PROJECT_DIR:-.}" 2>/dev/null || exit 0
cat >/dev/null 2>&1 || true

echo "== 始めの手順（.claude/hooks/session-start.sh が回した）"
digest="$(bash scripts/session-digest.sh 2>&1)"
if [ "${#digest}" -gt 7000 ]; then
  printf '%s\n' "${digest:0:7000}"
  echo "…（7,000 字で切った。続きは bash scripts/session-digest.sh を単独で回す）"
else
  printf '%s\n' "$digest"
fi

gitdir="$(git rev-parse --git-dir 2>/dev/null)"
common="$(git rev-parse --git-common-dir 2>/dev/null)"
if [ -n "$gitdir" ] && [ "$(cd "$gitdir" && pwd -P)" != "$(cd "$common" && pwd -P)" ]; then
  echo
  echo "== develop に揃える（scripts/sync-develop.sh）"
  out="$(bash scripts/sync-develop.sh 2>&1)"; code=$?
  printf '%s\n' "$out" | tail -n 20
  if [ "$code" -ne 0 ]; then
    echo "揃わなかった（終了コード $code）。原因を見てから、bash scripts/sync-develop.sh を単独の呼び出しで回し直す。"
  fi
fi
exit 0
