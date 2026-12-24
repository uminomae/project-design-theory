#!/usr/bin/env bash
# scripts/check-leftovers.py の試し（型 K の K2・2026-12-24）。仮の repo で題や中身を直し、直し残しを知らせるか・無いときに黙るかを見る。
# 使い方：bash scripts/test-check-leftovers.sh   （全部通れば 0 で終わる）
set -u
TOOL="$(cd "$(dirname "$0")" && pwd)/check-leftovers.py"
T="$(mktemp -d "${TMPDIR:-/tmp}/leftovers.XXXXXX")"
cd "$T" || exit 1
git init -q . && git config user.email test && git config user.name t && git config core.hooksPath /dev/null
mkdir -p pd/reader
page() {  # $1：題、$2：章題、$3：要約、$4：本文の頭
  printf '<head><title>%s | サイト</title></head>\n<div id="llm-summary">%s</div>\n<h1>%s</h1>\n<h2 class="sec-h2">%s</h2>\n' "$1" "$3" "$1" "$2"
  for i in 1 2 3 4; do printf '<p>%s、この段は確かめのための長めの文です。その %s。</p>\n' "$4" "$i"; done
}
page "前の題はこの長さです" "前の章題はこの長さです" "要約" "はじめの中身" > pd/reader/a.html
echo '<p><a href="a.html">前の題はこの長さです</a></p>' > pd/reader/b.html
printf '### A\n[a](https://x/reader/a.html)\n' > pd/llms.txt; : > pd/llms-full.txt
git add -A && git commit -qm base
fail=0
want() {  # $1：期待する終了コード、$2：出力に要る語（空なら見ない）、$3：説明
  local out rc; git add -A; out="$(python3 -I "$TOOL")"; rc=$?
  if [ $rc -eq "$1" ] && { [ -z "$2" ] || printf '%s' "$out" | grep -qF "$2"; }; then echo "  ok   $3"; else echo "  NG   $3（終了コード $rc）"; printf '%s\n' "$out"; fail=1; fi
  git reset -q; git checkout-index -fa
}
want 0 "" "変更が無ければ黙る"
page "新しい題に替えました" "前の章題はこの長さです" "新しい要約" "はじめの中身" > pd/reader/a.html
want 3 "pd/reader/b.html" "題を変え、ほかのページに前の題が残る"
page "新しい題に替えました" "前の章題はこの長さです" "要約" "はじめの中身" > pd/reader/a.html
want 3 "要約も llms も前のまま" "題を変え、要約が前のまま"
page "前の題はこの長さです" "前の章題はこの長さです" "要約" "組み直した中身" > pd/reader/a.html
want 3 "LLM 向けがどれも前のまま" "中身を組み直し、LLM 向けが前のまま"
page "新しい題に替えました" "前の章題はこの長さです" "新しい要約" "はじめの中身" > pd/reader/a.html
sed -i.bak 's/前の題はこの長さです/新しい題に替えました/' pd/reader/b.html && mv pd/reader/b.html.bak "$T/b.bak"
want 0 "" "全部そろえて直せば黙る"
page "足したページの題です" "足した章題はこの長さです" "" "足した中身" > pd/reader/c.html; git add -A
if python3 -I "$TOOL" --range HEAD "$(git write-tree)" --table | grep -q 'pd/reader/c.html'; then echo "  ok   足したページも表に出る"; else echo "  NG   足したページが表に出ない"; fail=1; fi
exit $fail
