#!/bin/bash
# 手元の確認用サーバーを起動する。並びは scripts/serve.py を見る。
#   bash scripts/serve.sh [port|auto]
# 番号の決め方：引数 → 環境変数 PORT（アプリの preview_start が空き番号を入れる）→
#   本体の checkout なら 3001、worktree なら auto（3010 から空いている番号を取る）。
# 本体の checkout は launchd（com.uminomae.project-design-theory）が 3001 で常駐させ、取り込み済みの全体を見る所にしている。
# worktree の確かめは、その 3001 の http://localhost:3001/w/<worktree のフォルダー名>/ で見る（docs/rules/git.md・2026-12-24）。
# worktree でこれを立てる必要はふだん無い。立てると、3001 の同じページへ送るだけのサーバーになる（3001 が止まっているときだけ、自分で配る）。
set -u
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
if [ "$(git -C "$ROOT" rev-parse --git-dir 2>/dev/null)" = "$(git -C "$ROOT" rev-parse --git-common-dir 2>/dev/null)" ]; then
  default_port=3001
else
  default_port=auto
fi
PORT="${1:-${PORT:-$default_port}}"
QUARTZ="$ROOT/pd/quartz"

build_wiki() {
  echo "wiki: build"
  (cd "$QUARTZ" && npx quartz build --directory ../wiki --output ../wiki-out >/dev/null 2>&1) \
    && echo "wiki: done" || echo "wiki: build failed"
}

if [ -d "$QUARTZ/node_modules" ] && command -v npx >/dev/null; then
  (
    build_wiki
    if command -v fswatch >/dev/null; then
      fswatch -o -l 2 "$ROOT/pd/wiki" | while read -r _; do build_wiki; done
    fi
  ) &
  trap 'kill 0' EXIT
else
  echo "wiki: pd/quartz/node_modules が無いので /wiki/ は作らない（cd pd/quartz && npm ci で入る）"
fi

python3 "$ROOT/scripts/serve.py" "$PORT"
