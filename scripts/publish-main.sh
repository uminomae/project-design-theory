#!/usr/bin/env bash
# main へ送る前に、一緒に公開される変更を見る。見たら印を置き、.githooks/pre-push がその印で push を通す。
#
#   bash scripts/publish-main.sh [送る枝や commit。既定は develop] [--seen]
#
# develop には、ほかのセッションが「main には送っていない（pjdhiro が決める）」と記録した変更が入っていることがある。
# develop:main をそのまま送ると、それも一緒に公開される（2026-11-09 に同じ誤りが続いた。docs/rules/corrections-k.md「繰り返し」の表）。
# 出るもの：origin/main との差のうち、サイトに出るファイルに触る commit・変わるファイル・記録の「main には送っていない」の行。
#
# 印（2026-11-10・#111）：
#   - 置き場は worktree ごと（git rev-parse --git-dir の下）。別の worktree のセッションが置いた印では通らない。
#   - 中身は「送る commit の番号・置いた時刻」。pre-push は、push する commit と番号が合い、置いてから 30 分以内のときだけ通す。
#   - 今の main の先頭より後に書かれた記録に「main には送っていない」の行があるときは、印を置かずに 1 で終わる。
#     その行が自分の送る変更のことでないと確かめたうえで送るなら、--seen を付けてもう一度走らせる。
# 仕組みで止まらないもの：git push --no-verify、GitHub の上での操作（ウェブの merge・gh pr merge・gh api）。docs/PUBLISH-CHECK.md。
# git の通信（fetch）があるので、サンドボックスの外で走らせる。
set -u
ref=develop
seen=0
for a in "$@"; do
  case "$a" in
    --seen) seen=1 ;;
    -*) echo "知らない引数：$a" >&2; exit 2 ;;
    *) ref="$a" ;;
  esac
done
common="$(cd "$(git rev-parse --git-common-dir)" && pwd)"
gitdir="$(cd "$(git rev-parse --git-dir)" && pwd)"
stamp="$gitdir/PUBLISH_MAIN_CHECKED"
# テストのときだけ：PUBLISH_MAIN_NO_FETCH=1 で fetch を飛ばし、PUBLISH_MAIN_SESSION_DIR で記録の置き場を替える
if [ "${PUBLISH_MAIN_NO_FETCH:-}" != 1 ]; then
  git fetch -q origin main || { echo "origin/main を取れない（サンドボックスの外で走らせる）" >&2; exit 1; }
fi
sha="$(git rev-parse --verify "$ref^{commit}")" || exit 1
# .github/workflows/pages.yml が出すもの（pd の wiki は pd/wiki を pd/quartz で組む）
PATHS=(pd/index.html pd/src pd/content pd/assets pd/reader pd/ai-collab pd/translations pd/redirects pd/wiki pd/quartz pd/robots.txt pd/pages.json pd/schema pd/llms.txt pd/llms-full.txt pd/sitemap.xml pd/favicon.ico as ks cs blog)
echo "## main に出る commit（origin/main..$ref のうち、サイトに出るファイルに触るもの）"
git log --no-merges --format='%h %ad %s' --date=format:'%m-%d %H:%M' origin/main.."$sha" -- "${PATHS[@]}" | cut -c1-150
echo
echo "## 変わるファイル（今の main と比べて。main で戻した変更は上の一覧に出ないので、実際に出る差はこちらで見る）"
git diff --stat origin/main "$sha" -- "${PATHS[@]}" | tail -40
echo

# 記録の「main には送っていない」。名前の日付でなく、書かれた時刻で分ける（前の日の名前の記録に書き足した分も出す）。
#   新しい：今の main の先頭の時刻より後に書かれた記録。まだ送られていない変更のことでありうる。
#   古い　：それより前に書かれ、直近 3 日のうちに書かれた記録。そのあと main が進んでいるので、古い知らせかもしれない。
dir="${PUBLISH_MAIN_SESSION_DIR:-$(dirname "$common")/.cache/session}"
main_time="$(git log -1 --format=%ct origin/main)"
now="$(date +%s)"
pat='main (に|へ)(は)?(まだ)?(送っていない|送らない|送らなかった)'
fresh=""
old=""
for f in "$dir"/log-*.md; do
  [ -e "$f" ] || continue
  m="$(stat -f %m "$f" 2>/dev/null || stat -c %Y "$f")"
  [ $((now - m)) -le $((3 * 86400)) ] || continue
  hits="$(grep -n -E "$pat" "$f" | head -3 | cut -c1-200)"
  [ -n "$hits" ] || continue
  block="$(basename "$f")"$'\n'"$(printf '%s\n' "$hits" | sed 's/^/    /')"
  if [ "$m" -gt "$main_time" ]; then fresh+="$block"$'\n'; else old+="$(basename "$f")"$'\n'; fi
done
echo "## 記録の「main には送っていない」：今の main の先頭（$(git log -1 --format='%h %ad' --date=format:'%m-%d %H:%M' origin/main)）より後に書かれた記録"
if [ -n "$fresh" ]; then printf '%s' "$fresh"; else echo "（無し）"; fi
echo
if [ -n "$old" ]; then
  echo "## それより前に書かれた記録（直近 3 日。そのあと main が進んでいるので、古い知らせかもしれない）"
  printf '%s' "$old" | sed 's/^/    /'
  echo
fi

# LLM に伝えること（pjdhiro 2026-12-20・main へ送る前のレビューで毎回見る）。
# 出る差で、読み物の題・説明文が変わったのに、LLM 向けの所（機械可読要約・申し送りの畳み・llms）が一緒に変わっていないものを出す。
# 機械で見られるのは「一緒に変わったか」だけ。中身が伝わるかは、下の問いで読んで確かめる。
echo "## LLM に伝えること（出る差で変わる読み物ごと。○ 一緒に変わる・— 変わらない）"
llm_out="$(python3 - "$sha" <<'PY'
import re, subprocess, sys
sha = sys.argv[1]
def show(ref, path):
    r = subprocess.run(["git", "show", f"{ref}:{path}"], capture_output=True, text=True)
    return r.stdout if r.returncode == 0 else ""
files = subprocess.run(["git", "diff", "--name-only", "origin/main", sha, "--",
                        "pd/reader/*.html", "pd/ai-collab/*.html", "pd/index.html"],
                       capture_output=True, text=True).stdout.split()
def head(t):
    t = t.split("</head>", 1)[0]  # 図（SVG）の中の <title> を拾わない
    return re.findall(r'<title>.*?</title>|<meta (?:name="description"|property="og:(?:title|description)")[^>]*>', t, re.S)
def block(t, pat):
    m = re.search(pat, t, re.S)
    return m.group(0) if m else ""
SUM = r'id="llm-summary".*?</div>|LLM READER ORIENTATION.*?-->'
HO = r'<details id="llm-handover".*?</details>'
AI = r'<details[^>]*>\s*<summary[^>]*>(?:(?!</summary>).)*(?:AI がこのページを使うとき|When an AI uses this page).*?</details>'
llms_old = show("origin/main", "pd/llms.txt") + show("origin/main", "pd/llms-full.txt")
llms_new = show(sha, "pd/llms.txt") + show(sha, "pd/llms-full.txt")
def llms_block(t, name):
    # ページの項（### か #### の見出しから次の見出しまで）と、問いの節の行（- **…）のうち、そのページを指すもの
    secs = re.split(r"\n(?=#)", t)
    items = [x for x in secs if re.match(r"#{3,4} ", x) and "/" + name in x]
    faq = [l for l in t.split("\n") if l.startswith("- **") and "/" + name in l]
    return items + faq
flag = 0
for f in files:
    o, n = show("origin/main", f), show(sha, f)
    if o == n:
        continue
    mk = lambda c: "○" if c else "—"
    h = head(o) != head(n)
    sm = block(o, SUM) != block(n, SUM)
    ho = block(o, HO) != block(n, HO)
    ai = block(o, AI) != block(n, AI)
    name = f.split("/")[-1]
    ll = llms_block(llms_old, name) != llms_block(llms_new, name)
    warn = ""
    if h and not (sm or ll):
        warn = "  ← 題・説明文が変わるのに、LLM 向けが変わらない"
        flag = 1
    print(f"  {f}  題と説明文 {mk(h)}・要約 {mk(sm)}・申し送り {mk(ho)}・AI の節 {mk(ai)}・llms {mk(ll)}{warn}")
if not files:
    print("  （読み物の変わる差は無し）")
print("FLAG" if flag else "")
PY
)"
printf '%s\n' "$llm_out" | grep -v '^FLAG$' | grep -v '^$'
echo "  問い：直しで変わった見方・読み手・位置づけ・使い方が、LLM 向けの所（頭の LLM 向けの案内・機械可読要約・"
echo "  「LLM への申し送り事項」の畳み・巻末の「AI がこのページを使うとき」・llms の行と問いの節）に入っているか。"
echo "  いつ使うか・してはいけない使い方・何を返すかまで、文脈ゼロの LLM が読んで分かるか。開いて読む（docs/rules/structure.md「やり方の紹介のページ」）。"
printf '%s\n' "$llm_out" | grep -q '^FLAG$' && echo "  ← の付いたページは、送る前に LLM 向けの所を直すか、直さなくてよい理由を報告に書く。" >&2
echo

echo "公開の判断を待っている別のセッションの変更が入っていれば、そのまま送らない。自分の commit だけを origin/main に載せた枝を"
echo "bash scripts/pick-to-main.sh <枝> <commit>... で作り（worktree で枝を切り替えない）、その枝でもう一度これを走らせる"
echo "（docs/rules/decisions.md・2026-11-09）。迷えば pjdhiro に聞く。"
if [ -n "$fresh" ] && [ "$seen" -ne 1 ]; then
  rm -f "$stamp"
  echo
  echo "見た印は置いていない：上の記録に「main には送っていない」がある。" >&2
  echo "その行が、いま送る変更（上の commit の一覧）のことでないと確かめたら：bash scripts/publish-main.sh $ref --seen" >&2
  exit 1
fi
echo "$sha $now" > "$stamp"
echo "見た印を置いた（${sha:0:7}・この worktree だけ・30 分のあいだ）。送るなら：git push origin $ref:main"
