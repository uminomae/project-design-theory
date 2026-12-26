#!/usr/bin/env bash
# check-text-volume.py の試し：長い段落の多いページと文だけの章を拾い、表・畳みで組んだページと英語版を通すか
set -u
cd "$(dirname "$0")/.." || exit 1
tmp="$(mktemp -d "${TMPDIR:-/tmp}/text-volume.XXXXXX")" || exit 1
trap 'rm -f "$tmp"/READER-*.md; rmdir "$tmp"' EXIT
long="$(printf 'あ%.0s' $(seq 1 150))"
over="$(printf 'あ%.0s' $(seq 1 290))"
short="$(printf 'あ%.0s' $(seq 1 60))"
fail=0
expect() { # 名 期待する番号 ファイル
  python3 -I scripts/check-text-volume.py "$3" >/dev/null 2>&1; got=$?
  if [ "$got" = "$2" ]; then echo "ok   $1"; else echo "NG   $1（期待 $2・実際 $got）"; fail=1; fi
}
{ echo '## 章'; for _ in 1 2 3 4 5; do printf '\n%s\n' "$long"; done; printf '\n- 箇条\n'; } > "$tmp/READER-long.md"
{ echo '## 章'; for _ in $(seq 1 11); do printf '\n%s\n' "$short"; done; } > "$tmp/READER-plain.md"
{ echo '## 章'; printf '\n%s\n\n<details><summary>詳しく</summary>\n' "$short"; for _ in 1 2 3 4 5 6; do printf '\n%s\n' "$long"; done; printf '\n</details>\n'; } > "$tmp/READER-fold.md"
{ echo '## 出典'; for _ in 1 2 3 4 5 6; do printf '\n%s\n' "$long"; done; } > "$tmp/READER-sources.md"
{ echo '## 章'; printf '\n%s\n\n%s\n' "$short" "$over"; } > "$tmp/READER-over.md"
{ echo '## 章'; printf '\n%s\n\n%s\n' "$short" "$long"; } > "$tmp/READER-one.md"
cp "$tmp/READER-long.md" "$tmp/READER-long-en.md"
expect "長い段落の多いページを拾う" 3 "$tmp/READER-long.md"
expect "上限を超える段落は一本でも拾う" 3 "$tmp/READER-over.md"
expect "目安を少し超える段落が一本なら通す" 0 "$tmp/READER-one.md"
expect "文だけの章を拾う" 3 "$tmp/READER-plain.md"
expect "畳みの中は数えない" 0 "$tmp/READER-fold.md"
expect "出典の章は見ない" 0 "$tmp/READER-sources.md"
expect "英語版は見ない" 0 "$tmp/READER-long-en.md"
expect "無いファイルは回せないと返す" 1 "$tmp/READER-none.md"
exit $fail
