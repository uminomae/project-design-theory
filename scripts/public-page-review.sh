#!/usr/bin/env bash
# 公開ページの点検（.claude/skills/public-page-review/SKILL.md）を通したかの印。
#
#   bash scripts/public-page-review.sh          commit しようとしている公開ページと、見る節を出す
#   bash scripts/public-page-review.sh --done   表を通したあとに走らせ、今の index に印を置く（同じ index で check.sh が通っていること）
#
# .githooks/pre-commit が、公開ページを含む commit を、今の index と同じ印が無ければ止める。
# 印は worktree ごと（git rev-parse --git-dir の下）で、中身は index の tree の番号と置いた時刻。
# 印を置いたあとに git add で中身を変えると、番号が合わなくなり、もう一度通す。60 分を超えた印も通さない。
# 印は「走らせた」ことしか確かめられない。表を読まずに --done を走らせない（docs/PUBLISH-CHECK.md と同じ考え）。
# 経緯：pjdhiro 2026-11-10「公開ページを作る際に、必ずチェックしたい」「hook も足して」。
set -u
mode=list
case "${1:-}" in
  --done) mode=done ;;
  --staged-public) mode=names ;;   # pre-commit が使う：公開ページの名前だけ
  "") ;;
  *) echo "知らない引数：$1" >&2; exit 2 ;;
esac
gitdir="$(cd "$(git rev-parse --git-dir)" && pwd)"
stamp="$gitdir/PUBLIC_PAGE_REVIEWED"

# サイトに出るもの（.github/workflows/pages.yml）と、読み物の正本。道具・テスト・wiki の作業の頁は外す
public_files() {
  git diff --cached --name-only --diff-filter=ACMRD -z \
    | tr '\0' '\n' \
    | grep -E '^(pd/(index\.html|404\.html|src/|content/|assets/|reader/|ai-collab/|joushiki/|translations/|wiki/|robots\.txt|llms\.txt|llms-full\.txt|sitemap\.xml)|pd/knowledge/research/[^/]+/READER-[^/]*\.md$|as/|ks/|cs/|blog/)' \
    | grep -v -E '(^|/)(scripts|tests|node_modules)/|^pd/wiki/(log\.md|health/)|\.test\.[a-z]+$|(^|/)package(-lock)?\.json$'
}

files="$(public_files)"
if [ "$mode" = names ]; then
  printf '%s' "$files"
  exit 0
fi
if [ -z "$files" ]; then
  echo "commit しようとしている中に、公開ページは無い。"
  [ "$mode" = done ] && rm -f "$stamp"
  exit 0
fi

if [ "$mode" = done ]; then
  tree="$(git write-tree)" || exit 1
  # check.sh が、この index のまま通っていることを求める（pjdhiro 2026-12-14・corrections-k.md K1）
  check_stamp="$gitdir/CHECK_PASSED"
  if [ ! -f "$check_stamp" ]; then
    echo "止めた：この index で bash scripts/check.sh が通った印が無い。git add のあとに check.sh を回し、通ってから --done を走らせる。" >&2
    exit 1
  fi
  read -r passed_tree passed_at < "$check_stamp"
  if [ "$passed_tree" != "$tree" ]; then
    echo "止めた：check.sh が通ったあとに、index の中身が変わった（通った：${passed_tree:0:7}・今：${tree:0:7}）。もう一度 check.sh を回す。" >&2
    exit 1
  fi
  if [ $(( $(date +%s) - passed_at )) -gt 3600 ]; then
    echo "止めた：check.sh が通ってから 60 分を超えた。もう一度 check.sh を回す。" >&2
    exit 1
  fi
  echo "$tree $(date +%s)" > "$stamp"
  echo "印を置いた（index ${tree:0:7}）。このまま commit できる。git add で中身を変えたら、もう一度通す。"
  exit 0
fi

echo "## commit しようとしている公開ページ"
printf '%s\n' "$files" | sed 's/^/  /'
echo
echo "## 見る所（docs/rules/page-review/ の、当たる見出しだけ）"
echo "  always.md  §1 機械・§2 載せてはいけないもの：毎回"
has() { printf '%s\n' "$files" | grep -q -E "$1"; }
if has '^pd/(reader|ai-collab|joushiki|translations)/|READER-.*\.md$|^pd/wiki/|\.md$|\.html$'; then echo "  content.md §3 中身：文を書いた・直したとき"; fi
if has '\.html$|\.md$|\.pdf$'; then echo "  links.md   §4 リンクと行き先"; fi
if has '\.(html|css|js|mjs|glsl|frag|vert)$|/src/'; then echo "  screen.md  §5 画面（その worktree の確かめ用サーバーを PC とスマートフォンの幅で開く）"; fi
if has '^pd/(index\.html|reader/|ai-collab/|joushiki/|translations/|llms|sitemap)|index\.html$'; then echo "  outside.md §6 ページの外側（meta・要約・noindex・日付・LLM に伝えることが入っているか）"; fi
echo
# 直し残し（題・章題・中身を直したのに、LLM 向けの所やほかのページが前のまま）。知らせるだけで止めない
left="$(python3 -I "$(dirname "$0")/check-leftovers.py")"
case $? in
  0) echo "直し残しの知らせ：無し（scripts/check-leftovers.py）" ;;
  3) printf '%s\n' "$left"; echo "  ← 開いて見て、直すか、残すわけを commit の前に決める" ;;
  *) echo "直し残しの検査を回せなかった：python3 scripts/check-leftovers.py を単独で回して見る" >&2 ;;
esac
# HOME の棚と、その親のページ（目次）の中身がそろっているか。知らせるだけで止めない（2026-12-25）
toc="$(python3 -I "$(dirname "$0")/check-home-toc.py")"
case $? in
  0) printf '%s\n' "$toc" ;;
  3) printf '%s\n' "$toc"; echo "  ← 両方を開いて見て、目次に足すか、並べないわけを commit の前に決める" ;;
  *) echo "HOME と目次の突き合わせを回せなかった：python3 scripts/check-home-toc.py を単独で回して見る" >&2 ;;
esac
# 開いた本文の量（長い段落・文だけの章）。知らせるだけで止めない（structure.md「文章量を減らす手順」・2026-12-26）
volume="$(python3 -I "$(dirname "$0")/check-text-volume.py")"
case $? in
  0) echo "本文の量の知らせ：無し（scripts/check-text-volume.py）" ;;
  3) echo "## 開いた本文が多い読み物（content.md の 3-69）"; printf '%s\n' "$volume"; echo "  ← 表・箇条・畳み・i の小窓に移せる所が無いかを見る。筋が通るなら残してよい" ;;
  *) echo "本文の量の検査を回せなかった：python3 -I scripts/check-text-volume.py を単独で回して見る" >&2 ;;
esac
echo
echo "表を通し、当たったものを直してから：bash scripts/public-page-review.sh --done"
