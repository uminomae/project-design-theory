#!/usr/bin/env bash
# ChatGPT（サブスク）にレビューを頼み、回答を受け取る。使い方は docs/tools/chatgpt-review.md
#   bash scripts/ask-chatgpt.sh [選ぶもの] <話題> <依頼の md>    頼む。同じ話題なら、前の会話の続きになる
#     --commit <commit>   読ませる版（無ければ HEAD）。git に入っているものだけを書き出して読ませる
#     --model <名前>・--effort <深さ>   無ければ、アプリの設定に合わせる
#     --dry-run           送らずに、書き出しと設定だけを見る
#   bash scripts/ask-chatgpt.sh --box                 置き場を出す
# ChatGPT.app に入っている Codex を呼ぶ。API の鍵は使わない。読めるのは書き出した版だけで、何も書かせない。
set -euo pipefail

die() { echo "ask-chatgpt: $*" >&2; exit 1; }

codex="${CODEX_BIN:-/Applications/ChatGPT.app/Contents/Resources/codex-cli/CodexCLI.app/Contents/MacOS/codex}"
main="$(cd "$(git rev-parse --git-common-dir)/.." && pwd -P)"
box="$main/.cache/chatgpt-review/box"

if [ "${1:-}" = "--box" ]; then echo "$box"; exit 0; fi
usage() { sed -n '2,7p' "$0" >&2; exit 2; }
ref=""; model=""; effort=""; dry=""
while [ $# -gt 0 ]; do
  case "$1" in
    --commit|--model|--effort)
      [ $# -ge 2 ] && [ -n "$2" ] || usage
      case "$1" in --commit) ref="$2" ;; --model) model="$2" ;; --effort) effort="$2" ;; esac
      shift 2 ;;
    --dry-run) dry=1; shift ;;
    --*) usage ;;
    *) break ;;
  esac
done
[ $# -eq 2 ] || usage
topic="$1"; request="$2"
[[ "$topic" =~ ^[0-9a-z][0-9a-z-]*$ ]] || die "話題は小文字の英数字と - で書く：$topic"
[ -s "$request" ] || die "依頼が空か、無い：$request"
for v in "$model" "$effort"; do [[ -z "$v" || "$v" =~ ^[0-9a-z][0-9a-z.-]*$ ]] || die "モデルと深さは小文字の英数字と . と - で書く：$v"; done
[ -x "$codex" ] || die "ChatGPT.app の Codex が無い：$codex"

# 環境変数は要るものだけを渡す（従量課金の鍵や、呼ぶ側の token を渡さない）。ChatGPT のログインでなければ止める
clean=(env -i "HOME=$HOME" "PATH=/usr/bin:/bin:/usr/sbin:/sbin" "USER=${USER:-}" "LANG=${LANG:-ja_JP.UTF-8}" "TMPDIR=${TMPDIR:-/tmp}")
[ -z "${CODEX_HOME:-}" ] || clean+=("CODEX_HOME=$CODEX_HOME")
if [ -z "$dry" ]; then
  "${clean[@]}" "$codex" login status 2>&1 | grep -qx 'Logged in using ChatGPT' \
    || die "ChatGPT のログインを確かめられない（Claude のサンドボックスの中では動かない。外で回す）"
fi

dir="$box/$topic"
# 同じ話題の続きは、始めと同じ版・モデル・深さで頼む（途中で変わると、何を見た回答か分からなくなる）
meta="$dir/meta"
val() { sed -n "s/^$1=//p" "$meta" | head -1; }
if [ -n "$ref" ]; then
  v="$(git rev-parse --verify -q "$ref^{commit}")" || die "commit が無い：$ref"
  ref="$v"
fi
if [ -s "$meta" ]; then
  for k in commit model effort; do
    case "$k" in commit) v="$ref" ;; model) v="$model" ;; effort) v="$effort" ;; esac
    [ -z "$v" ] || [ "$v" = "$(val "$k")" ] || die "この話題の $k は $(val "$k")。変えるなら、話題の名前を変える"
  done
  ref="$(val commit)"; model="$(val model)"; effort="$(val effort)"
else
  [ ! -s "$dir/thread" ] || die "この話題は、版を控える前に始めた会話。話題の名前を変える"
  [ -n "$ref" ] || ref="$(git rev-parse HEAD)"
  # 設定からは、この二つだけを読む（MCP・プラグインは読まない）
  conf="${CODEX_HOME:-$HOME/.codex}/config.toml"
  for k in model model_reasoning_effort; do
    [ -r "$conf" ] || break
    v="$(sed -n "s/^$k *= *\"\([^\"]*\)\".*/\1/p" "$conf" 2>/dev/null | head -1)"
    case "$k" in model) model="${model:-$v}" ;; *) effort="${effort:-$v}" ;; esac
  done
  [ -n "$model" ] && [ -n "$effort" ] || die "モデルと深さが決まらない。--model と --effort で書く"
fi

# 読ませるものは、その版の git に入っているファイルだけ。repo の外に書き出し、そこだけを許す。
# 読ませないものを並べる形だと、ほかの worktree の .cache・dialogues や、手元の原典 PDF が漏れる
exports="${CHATGPT_EXPORT_DIR:-$HOME/Library/Caches/pdt-chatgpt-review}"
mkdir -p "$exports"; exports="$(cd "$exports" && pwd -P)"
case "$exports/" in "$main"/*) die "書き出す場所を repo の中に置かない：$exports" ;; esac
tree="$exports/$ref"
if [ ! -d "$tree" ]; then
  part="$(mktemp -d "$exports/.part.XXXXXX")"
  if ! git -C "$main" archive "$ref" | tar -xf - -C "$part"; then rm -rf "$part"; die "書き出しに失敗した：$ref"; fi
  # 同じ版を並べて送ると、書き出しが重なる。mv は先にできた $tree の中へ入れてしまうので、rename(2) で置き換え、
  # 先に置かれていたら（空でないディレクトリなので失敗する）自分の分を捨てて、そちらを使う
  if ! /usr/bin/perl -e 'rename($ARGV[0], $ARGV[1]) or exit 1' "$part" "$tree"; then
    rm -rf "$part"
    [ -d "$tree" ] || die "書き出しを置けなかった：$tree"
  fi
fi
# 計算に使う python のために、開発ツールの置き場も読ませる。
# /tmp と /var/tmp は :minimal のままだと読み書きでき、ほかのセッションの scratchpad が見えるので止める
fs="{\":minimal\"=\"read\",\"/Library/Developer\"=\"read\",\"$tree\"=\"read\",\"/private/tmp\"=\"none\",\"/private/var/tmp\"=\"none\"}"
perms=(-c "permissions.review.filesystem=$fs" -c 'default_permissions="review"')
if [ -n "$dry" ]; then
  printf '送っていない\ncommit=%s\nmodel=%s\neffort=%s\n読める所=%s\n' "$ref" "$model" "$effort" "$tree"
  exit 0
fi

mkdir -p "$dir"
lock="$dir/.running"
mkdir "$lock" 2>/dev/null || die "同じ話題を頼んでいる途中：${lock}（動いていなければ、この空のディレクトリを消す）"
trap 'rmdir "$lock"' EXIT

last="$(find "$dir" -name '[0-9][0-9]-request.md' | sort | tail -1)"
n=1; [ -z "$last" ] || { b="$(basename "$last")"; n=$((10#${b%%-*} + 1)); }
[ "$n" -le 99 ] || die "往復が 99 を超えた。話題の名前を変える"
num="$(printf '%02d' "$n")"
cp "$request" "$dir/$num-request.md"
[ -s "$meta" ] || printf 'commit=%s\nmodel=%s\neffort=%s\n' "$ref" "$model" "$effort" > "$meta"

args=(exec -C "$tree" --skip-git-repo-check --ignore-user-config --disable apps --disable plugins
  -c "model=\"$model\"" -c "model_reasoning_effort=\"$effort\""
  "${perms[@]}"
  -c 'web_search="live"')
[ ! -s "$dir/thread" ] || args+=(resume "$(cat "$dir/thread")")
tmp="$dir/.$num-reply.part"
if ! "${clean[@]}" "$codex" "${args[@]}" --json -o "$tmp" - < "$dir/$num-request.md" > "$dir/$num-log.jsonl" 2> "$dir/$num-err.log"; then
  tail -5 "$dir/$num-err.log" >&2
  grep -E '"type":"(error|turn.failed)"' "$dir/$num-log.jsonl" | tail -2 >&2 || true
  die "失敗した。記録：$dir/$num-log.jsonl（利用の上限なら、戻るのを待って同じ話題で頼み直す）"
fi
[ -s "$tmp" ] || die "回答が空。記録：$dir/$num-log.jsonl"
id="$(/usr/bin/grep -m1 '"thread.started"' "$dir/$num-log.jsonl" | /usr/bin/grep -oE '[0-9a-f]{8}(-[0-9a-f]{4}){3}-[0-9a-f]{12}' | head -1 || true)"
if [ -n "$id" ]; then echo "$id" > "$dir/thread"; else echo "ask-chatgpt: 会話の番号を取れなかった。続きは、前に控えた番号があればそれ、無ければ新しい会話になる" >&2; fi
mv "$tmp" "$dir/$num-reply.md"
echo "回答：$dir/$num-reply.md"
