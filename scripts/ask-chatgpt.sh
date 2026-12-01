#!/usr/bin/env bash
# ChatGPT（サブスク）にレビューを頼み、回答を受け取る。使い方は docs/tools/chatgpt-review.md
#   bash scripts/ask-chatgpt.sh <話題> <依頼の md>    頼む。同じ話題なら、前の会話の続きになる
#   bash scripts/ask-chatgpt.sh --box                 置き場を出す
# ChatGPT.app に入っている Codex を呼ぶ。API の鍵は使わない。読めるのはこの repo だけで、何も書かせない。
set -euo pipefail

die() { echo "ask-chatgpt: $*" >&2; exit 1; }

codex="${CODEX_BIN:-/Applications/ChatGPT.app/Contents/Resources/codex-cli/CodexCLI.app/Contents/MacOS/codex}"
here="$(git rev-parse --show-toplevel)"
main="$(cd "$(git rev-parse --git-common-dir)/.." && pwd -P)"
box="$main/.cache/chatgpt-review/box"

if [ "${1:-}" = "--box" ]; then echo "$box"; exit 0; fi
[ $# -eq 2 ] || { sed -n '2,5p' "$0" >&2; exit 2; }
topic="$1"; request="$2"
[[ "$topic" =~ ^[0-9a-z][0-9a-z-]*$ ]] || die "話題は小文字の英数字と - で書く：$topic"
[ -s "$request" ] || die "依頼が空か、無い：$request"
[ -x "$codex" ] || die "ChatGPT.app の Codex が無い：$codex"

# 従量課金に落ちないように、鍵を外し、ChatGPT のログインでなければ止める
unset OPENAI_API_KEY CODEX_API_KEY OPENAI_BASE_URL
export GIT_CONFIG_GLOBAL=/dev/null # 読ませない ~/.gitconfig で git が止まらないように
"$codex" login status 2>&1 | grep -qx 'Logged in using ChatGPT' \
  || die "ChatGPT のログインを確かめられない（Claude のサンドボックスの中では動かない。外で回す）"

dir="$box/$topic"; mkdir -p "$dir"
lock="$dir/.running"
mkdir "$lock" 2>/dev/null || die "同じ話題を頼んでいる途中：${lock}（動いていなければ、この空のディレクトリを消す）"
trap 'rmdir "$lock"' EXIT

last="$(find "$dir" -name '[0-9][0-9]-request.md' | sort | tail -1)"
n=1; [ -z "$last" ] || { b="$(basename "$last")"; n=$((10#${b%%-*} + 1)); }
[ "$n" -le 99 ] || die "往復が 99 を超えた。話題の名前を変える"
num="$(printf '%02d' "$n")"
cp "$request" "$dir/$num-request.md"

# モデルと推論の深さは、アプリの設定に合わせる。設定の残り（MCP・プラグイン）は読まない
conf="${CODEX_HOME:-$HOME/.codex}/config.toml"
opts=()
for k in model model_reasoning_effort; do
  [ -r "$conf" ] || break
  v="$(sed -n "s/^$k *= *\"\([^\"]*\)\".*/\1/p" "$conf" 2>/dev/null | head -1)"
  if [ -n "$v" ]; then opts+=(-c "$k=\"$v\""); fi
done
# git を使わせるために、開発ツールの置き場も読ませる。main の外の worktree なら、そこも足す
fs="{\":minimal\"=\"read\",\"/Library/Developer\"=\"read\",\"$main\"=\"read\",\"$main/.cache\"=\"none\",\"$main/dialogues\"=\"none\",\"$main/.local-books\"=\"none\""
case "$here/" in "$main"/*) ;; *) fs="$fs,\"$here\"=\"read\"" ;; esac
for d in .cache dialogues .local-books; do
  if [ "$here" != "$main" ] && [ -e "$here/$d" ]; then fs="$fs,\"$here/$d\"=\"none\""; fi
done
fs="$fs}"

args=(exec -C "$here" --ignore-user-config --disable apps --disable plugins
  ${opts[@]+"${opts[@]}"}
  -c "permissions.review.filesystem=$fs" -c 'default_permissions="review"'
  -c 'web_search="live"')
[ ! -s "$dir/thread" ] || args+=(resume "$(cat "$dir/thread")")
tmp="$dir/.$num-reply.part"
if ! "$codex" "${args[@]}" --json -o "$tmp" - < "$dir/$num-request.md" > "$dir/$num-log.jsonl" 2> "$dir/$num-err.log"; then
  tail -5 "$dir/$num-err.log" >&2
  grep -E '"type":"(error|turn.failed)"' "$dir/$num-log.jsonl" | tail -2 >&2 || true
  die "失敗した。記録：$dir/$num-log.jsonl（利用の上限なら、戻るのを待って同じ話題で頼み直す）"
fi
[ -s "$tmp" ] || die "回答が空。記録：$dir/$num-log.jsonl"
id="$(/usr/bin/grep -m1 '"thread.started"' "$dir/$num-log.jsonl" | /usr/bin/grep -oE '[0-9a-f]{8}(-[0-9a-f]{4}){3}-[0-9a-f]{12}' | head -1 || true)"
if [ -n "$id" ]; then echo "$id" > "$dir/thread"; else echo "ask-chatgpt: 会話の番号を取れなかった。続きは、前に控えた番号があればそれ、無ければ新しい会話になる" >&2; fi
mv "$tmp" "$dir/$num-reply.md"
echo "回答：$dir/$num-reply.md"
