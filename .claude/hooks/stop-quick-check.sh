#!/usr/bin/env bash
# Stop：終わる前に、速い検査を回す（2026-12-18・芯 7）。触ったファイルが無ければ何もしない。
# check.sh の全部は手元で一分を超える（読み物の版番号が大半）ので、数秒で済むものだけを選んだ。全部は CI と skill publish が回す。
# - 触ったファイル：作業ツリーの変更と、origin/develop にまだ無い commit が触ったもの。
# - いつも：芯の字数・公開の HTML の残り・JSON-LD・ナレッジタイプの印と帯・発言の出どころの印・今までの repo への参照・公開の注記。
# - 触ったものだけ：*.sh は bash -n、*.js・*.mjs は node --check、*.json は読めるか、*.py は構文。
# 落ちたら終了コード 2 で、出力の終わりを stderr に返す（Claude は終わらずに直す）。
# 二度目（stop_hook_active）は止めない（輪にしない）。落ちたのが自分の直しと関わらない検査なら、直さずにそう伝えてよい。
# 試し：bash scripts/test-stop-quick-check.sh

input="$(cat 2>/dev/null)"
if printf '%s' "$input" | grep -q '"stop_hook_active"[[:space:]]*:[[:space:]]*true'; then
  exit 0
fi
cd "${CLAUDE_PROJECT_DIR:-.}" 2>/dev/null || exit 0
git rev-parse --git-dir >/dev/null 2>&1 || exit 0

changed="$( { git status --porcelain 2>/dev/null | sed -E 's/^...//; s/.* -> //'; \
  git diff --name-only origin/develop...HEAD 2>/dev/null; } | sed 's/^"//; s/"$//' | sort -u | grep -v '^$')"
[ -z "$changed" ] && exit 0

log="$(mktemp "${TMPDIR:-/tmp}/stop-check.XXXXXX")"
fail=""
run() { # 名前 コマンド…
  local name="$1"; shift
  if ! "$@" >>"$log" 2>&1; then fail="${fail}${name}
"; fi
}

run "芯の字数" python3 -I scripts/check-core-size.py
run "公開の HTML の残り" python3 -I scripts/check-html-residue.py
run "JSON-LD" python3 -I scripts/check-jsonld.py
run "ナレッジタイプの印と帯" python3 -I scripts/check-page-kinds.py
run "発言の出どころの印" python3 -I scripts/check-voice-source.py --all
run "今までの repo への参照" node scripts/check-old-repo-refs.mjs
run "公開の注記" node scripts/check-public-notices.mjs --strict sections,names,workrefs,stage

while IFS= read -r f; do
  [ -f "$f" ] || continue
  case "$f" in
    *.sh|.githooks/*) run "構文 $f" bash -n "$f" ;;
    *.js|*.mjs) run "構文 $f" node --check "$f" ;;
    *.json) run "JSON $f" python3 -I -c 'import json,sys;json.load(open(sys.argv[1]))' "$f" ;;
    *.py) run "構文 $f" python3 -I -c 'import ast,sys;ast.parse(open(sys.argv[1]).read())' "$f" ;;
  esac
done <<EOF
$changed
EOF

if [ -n "$fail" ]; then
  {
    echo "終わる前の速い検査（.claude/hooks/stop-quick-check.sh）が落ちた："
    printf '%s' "$fail" | sed 's/^/  - /'
    echo "出力の終わり："
    tail -n 40 "$log"
    echo "直してから終わる。自分の直しと関わらない検査なら、直さずにそう伝える。"
  } >&2
  rm -f "$log"
  exit 2
fi
rm -f "$log"
echo "stop-quick-check: ok" >/dev/null
exit 0
