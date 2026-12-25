#!/usr/bin/env bash
# サイトの検査をまとめて走らせる。手元でも CI（.github/workflows/check.yml）でも同じものを使う。
#
#   bash scripts/check.sh
#
# 一つでも落ちたら 1 で終わる。機械で白黒がつき、公開するサイトが壊れていないかを見るものだけを入れる。
# 何を入れ、何を手で回し、何をまだ作っていないかは docs/TESTING.md。候補を挙げるだけの点検（言い訳の地の文・
# 帰属の監査）は人が判断するものなので、ここには入れない。
set -u

ROOT=$(git rev-parse --show-toplevel)
cd "$ROOT" || exit 2

failed=()
run() {
  local name=$1; shift
  echo "== $name"
  if "$@"; then echo "   ok"; else echo "   失敗：$name"; failed+=("$name"); fi
}

# 今までの四つの repo（転送だけ・非公開のアーカイブ）を前提にした参照。公開ファイルの GitHub・raw・api・Pages の URL、
# 今の repo の GitHub で git に無いファイル（原典の PDF など）へのリンク、repo 名の決め打ち、スクリプトの兄弟の並び。
# 記録（knowledge・docs・wiki ほか）は経緯として残すので見ない。中身は scripts/check-old-repo-refs.mjs。
run "今までの repo を前提にした参照" node scripts/check-old-repo-refs.mjs
run "pd：repo をまたぐ URL" bash -c 'cd pd && bash scripts/check-cross-repo-urls.sh'
run "pd：読み物の内部アンカー" bash -c 'cd pd && node scripts/reader-anchor-check.mjs'
# リンクのカードの絵が、行き先の og:image と同じか（pd/scripts/linkcard_thumbs.py・2026-12-11）
run "pd：リンクのカードの絵が行き先の og と同じ" python3 -I pd/scripts/linkcard_thumbs.py --check
# 章を指すリンクのカードは、題を「ページ名：章名」に、URL の行を #アンカー まで書く（2026-12-11）
run "pd：章を指すカードの題と URL の行" python3 -I pd/scripts/linkcard_thumbs.py --check-titles
# 「進化的な愛」の対訳の冒頭の一覧「引いている文献の訳」が、訳の本文のリンク・訳のページからの戻りのリンクと、
# 同じページを同じ順で指しているか（#175。一覧は手で書くので、足し忘れて 15 本ずれた・2026-11-25・付箋 i20261125055644z8c）。
run "pd：進化的な愛の引いている文献の訳の一覧" python3 -I pd/scripts/cited-translations-check.py
# Love駆動開発の版番号（1.xxx）が、正本とテンプレートに触れた commit の数と合うか。1.500 に届いたら、2.x にするかを
# pjdhiro に諮る知らせも出す（pd/scripts/reader_version.py・docs/rules/decisions.md・pjdhiro 2026-11-13）。
# 毎回読む芯（docs/rules/core.md）と CLAUDE.md が字数の上限の中か。芯は上限を超えたら、足す前に削る
# （規約の見直しの決めたこと 3・手順 4 で上限を決めた・2026-12-16）。
run "規約：芯と CLAUDE.md の字数の上限" python3 -I scripts/check-core-size.py
run "pd：読み物の版番号" python3 -I pd/scripts/reader_version.py --check
run "目標の段：学問の地図と誤解の台帳の表が TSV と合う（RELEASE-STAGES 3.2・3.3）" python3 -I scripts/release-maps.py --check
run "blog：一覧のカードが記事の頭の meta と合う" python3 -I scripts/blog-index.py --check
# 対話の形の読み物で、pjdhiro の発言の引用カードの直前が見出し・畳みの題・組む道具の印になっていないか（文脈なしの発言・型 R・2026-11-10）。
run "pd：引用カードの前の文脈" node scripts/check-quote-context.mjs
# pjdhiro の言葉の出どころの印（<!--出どころ:…-->）の書き方が決まりどおりか。印の無い新しいカードを止めるのは pre-commit（差分で見る・型 H・2026-12-10）。
run "pd：pjdhiro の言葉の出どころの印の書き方" python3 -I scripts/check-voice-source.py --all
# ページごとの決まりのファイル（writing-rules.json）が読めて、正本の頭の印と、指している文書があるか（docs/rules/structure.md・2026-12-11）。
run "読み物：ページごとの決まりのファイル（writing-rules.json）" python3 -I scripts/check-writing-rules.py
# サイトの JavaScript（pd/src）の構文。文の中の一重引用符（gorilla's など）が、一重引用符の文字列を閉じて
# モジュールごと読めなくなり、HOME の言語の切り替えが止まった（2026-11-29・site-data.mjs）。
# デザインフローの図：JSON が正本の md（pd/knowledge/research/home-flow-map/DESIGN-FLOW.md）と合うか、静的な写し（HOME・概論・図の独立ページ）が JSON と合うか（2026-12-09）
run "pd：デザインフローの図の JSON が正本の md と合う" python3 -I pd/scripts/build-design-flow-json.py --check
run "pd：デザインフローの図の静的な写し" node pd/scripts/build-design-flow-static.mjs --check
# 心の現状分析手法の、見方を骨格に重ねた図（SVG）が design-flow.json と合うか（2026-12-12）
run "pd：心の現状分析手法の見方の図が骨格と合う" python3 -I pd/scripts/build-psyche-asis-views-svg.py --check
run "pd：サーバーのたとえの図が正本と合う" python3 -I pd/scripts/build-design-flow-server-svg.py --check
run "pd：自他と認知の円に重ねた図が三つの正本と合う" python3 -I pd/scripts/build-design-flow-circle-svg.py --check
run "pd：心の現状分析手法を自他と認知の円に重ねた図が正本と合う" python3 -I pd/scripts/build-design-flow-circle-svg.py pd/src/content/psyche-asis-circle.json --check
# HOME の木（章のカード・棚・探索ログの窓）が pd/reader/ の独立ページを全部指しているか（工事中も含む。pjdhiro 2026-12-10）
# サイト内検索の索引（pd/src/content/search-index.json と本文の索引 pd/src/content/search-body/*.json）が今の読み物と合うか。
# 無くなったページの本文の索引が残っていても止める。作るのは build-reader-lp.py の終わり（2026-12-10）
run "pd：サイト内検索の索引（題・見出し・本文）が今のページと合う" python3 -I pd/scripts/build-search-index.py --check
# 記事を束ねるガイドページ（ai-collab/shelf-ai-collab.html・-en）のカードが、記事の HTML と正本 JSON（ai-collab-articles.json）から組んだものと合うか。
# 記事を直してガイドページを作り直し忘れると止める（2026-12-13）
# ページの部品表（pd/pages.json）と印の値の schema（pd/schema/page-marks.json）が、今のページと設計図書の表から作ったものと合うか。
# 読み物は build-reader-lp.py の終わりで作り直す。手書きのページ（cs・as・ks・HOME）を直したら手で回す（2026-12-18）
run "pd：ページの部品表と印の値の schema が今のページと合う" python3 -I scripts/build-pages-json.py --check
# 小窓で出すページの概要（pd/src/content/page-summaries.json）が、今のページから作ったものと合うか（2026-12-22・#253）
run "pd：ページの概要（小窓で出す所）の JSON が今のページと合う" python3 -I pd/scripts/build-page-summaries.py --check
run "pd：AI 協働のやり方のガイドページのカードが、記事と合う" python3 -I pd/scripts/article_cards_markup.py --check
run "英語版のあるページに JA/EN があり、head の hreflang の alternate と合う（DESIGN-RULES §17a）" python3 -I scripts/check-lang-toggle.py
run "pd：HOME の木が独立ページを網羅" python3 -I pd/scripts/home-coverage-check.py
run "pd：src の JavaScript の構文" bash -c 'git ls-files -z "pd/src/*.js" "pd/src/*.mjs" | xargs -0 -n1 node --check'
run "pd：wiki の孤立ページ・不在の出典・旧用語" bash -c 'cd pd && node scripts/wiki-lint.mjs --check --quiet'
run "pd：wiki が読めない原典を出典にしていない" bash -c 'cd pd && node scripts/wiki-access-lint.mjs'
# 出典が compiled 日より後に変わった wiki のページの数。止めずに知らせるだけ（2026-11-10。一覧は pd/wiki/health/freshness-report.md）。
run "pd：wiki の古いページ（知らせるだけ）" node pd/scripts/wiki-stale-check.mjs --count
# cs の台帳で読める原典なのに、wiki の出典ページが無いものの数。止めずに知らせるだけ（2026-11-10。今までの wiki-gen-check）。
run "pd：wiki の出典ページが無い原典（知らせるだけ）" node pd/scripts/wiki-gen-check.mjs --count
# 調査の記録（cs・as の evidence）が「wiki の頁のここが誤り」と書いたのに、その頁がそのあと変わっていないものの数。
# 正本が変わらないと wiki の古いページには出ないので、別に数える。止めずに知らせるだけ（2026-11-10・#111）。
run "cs・as：記録が書いた wiki の誤りの残り（知らせるだけ）" node scripts/check-evidence-wiki-notes.mjs --count
# 公開のページと記録について、今は当たりがあるので、落とさずに数を知らせる三つ（2026-11-10・#111）：
# 読み物と入口の本文の今までの repo の名前・公開の調査の記録の作業の節・読み物の表の横送り。
# 当たりが 0 になったものは、--strict <名前> を付けて「止める」に上げる（名前は names・sections・tables）。
# 記録の作業の節は 2026-11-10 に 0 になったので、止める（--strict sections）。今までの repo の名前は 2026-12-16 に止めるに上げた。
# 工事中（noindex）のページを llms.txt・llms-full.txt の「工事中」の節に並べたか、その節の外の一覧に置いていないか。
# noindex は検索エンジンに出さないためだけのもので、LLM には工事中と分かる節で読ませる（writing.md §6-7・2026-12-09）。
run "llms：工事中（noindex）のページの節" node scripts/llms-drafts.mjs --check
# sitemap（pd・cs・ks・as）が公開する全ページを持つか（noindex のページも前準備として入れる）。新しいページの漏れ・
# もう無いページ・最終更新の日付とのずれ・入れるか外すかの決まっていない公開の html を止める（pjdhiro 2026-12-10）。
run "sitemap：公開する全ページ" node scripts/build-sitemaps.mjs --check
run "pd・cs・as・ks・blog：公開の HTML のナレッジタイプの印と帯の行（DESIGN-page-kinds.md §4・§5・§10.2）" python3 -I scripts/check-page-kinds.py
# 帯の文責のモデル名を commit の trailer から数え、帯と照らす。数を知らせるだけ（DESIGN-page-kinds.md §10.1）。
# 食い違ったら、生成のページは帯を作る道具（build-reader-lp.py など）を回し直し、手書きの帯の四枚だけ --fix で直す
run "pd・cs：帯の文責のモデル名（知らせるだけ）" python3 -I scripts/count-band-models.py
# 公開の HTML に、埋まらなかった帯の印（MODEL・STATUS・SOURCE・LAST-REVIEW）と、生の Markdown のリンクが残っていないか（2026-12-18）
run "公開の HTML に帯の印と生の Markdown のリンクが残っていない" python3 -I scripts/check-html-residue.py
# 頭の部品（右上の 探す・Claude・☰・JA/EN）が、置くと決めたページに全部あるか（DESIGN-RULES §17a・2026-12-18）
run "頭の部品が全ページにある" python3 -I scripts/check-site-bar.py
run "pd：概念ページの UML の印と、印から描いた定義の図（DESIGN-page-kinds.md §8.5・やり方のページは §8.6）" python3 -I scripts/check-uml-marks.py
run "pd：公開の HTML の JSON-LD（docs/seo-pages.md）" python3 -I scripts/check-jsonld.py
run "pd：用語集が今の概念ページと合う（build-glossary.py）" python3 -I pd/scripts/build-glossary.py --check
# 今までの repo の名前は 2026-12-16 に 0 になったので、止める（--strict names・規約の見直しの手順 5）。表の横送りは知らせるだけ。
run "公開のページと記録（作業の節と、今までの repo の名前と、Issue・探索の記録を読者に指すものと、読み物の印と noindex の食い違いは止める。表の横送りは知らせるだけ）" node scripts/check-public-notices.mjs --strict sections,names,workrefs,stage
# ChatGPT のレビューの答えがあるのに、レビューの台帳（pd/content/reviews.json）にその版か後の版の行が無い読み物の数。
# 手元の .cache/chatgpt-review/box だけを見るので、GitHub Actions では見ない。止めずに知らせるだけ（型 K の K0・規約の見直しの手順 5・2026-12-16）。
run "pd：レビューの答えがあるのに台帳に無い読み物（知らせるだけ）" python3 -I scripts/check-review-ledger.py --count
# 読み物の「ざっくりいうと」が一段落 140 字・五段落（ふだんは三段落）を超えるページの数。止めずに知らせるだけ（writing.md §5-16・2026-11-27）。0 になったら止めるに上げる。
run "pd：ざっくりいうとの長さ（知らせるだけ）" python3 -I pd/scripts/gist-length-check.py --count
# 概念ページの穴（必ず置く部品が無い・部分的）の数と、穴の表の auto が古いページ・食い違いの数。止めずに知らせるだけ
# （docs/rules/concept-pages.md・#248・2026-12-07。穴は別のセッションで埋めていくので、0 になるまで止めない）。
run "pd：概念ページの穴（知らせるだけ）" python3 -I pd/scripts/concept-pages-audit.py --count
run "as：テスト" bash -c 'cd as && node --test tests/*.test.mjs'
run "ks：config の整合" bash -c 'cd ks && node tests/config-consistency.test.js'
run "ks：config の export" bash -c 'cd ks && node --experimental-vm-modules tests/config-exports.test.js'
run "ks：devlog の移動と深いリンク" bash -c 'cd ks && node tests/devlog-navigation.test.js && node tests/offcanvas-deeplink.test.js'
run "ks：devlog の日英" bash -c 'cd ks && node scripts/validate-devlog-i18n.mjs'
# 創造とはの、分野ごとの照合の記録（cs/evidence/evidence-Dxx-*.md）。見るものは docs/cs-review/README.md「記録の品質の点検」。
run "cs：照合の記録" node scripts/check-cs-evidence.mjs
# 創造の5段階の「現在の定義」のページ（日英）が、正本 cs/knowledge/schema/five-stages.md から生成し直されているか。
# 英語の写し（five-stages.en.md）が、正本の今の抜き出しを訳したものか（頭のハッシュで見る・2026-11-10）。
run "cs：現在の定義のページと英語の写し" python3 -I cs/scripts/build-five-stages.py --check
# 創造とはの原典の台帳と記録の突き合わせ：記録が本文照合済とした原典が、台帳で読めない状態のままになっていないか。
# 台帳の行で列がずれているもの。今は当たりがあるので、止めずに数を知らせる（2026-11-10・#111。直ったら --strict に上げる）。
run "cs：原典の台帳と記録の突き合わせ（知らせるだけ）" node scripts/check-cs-ledger.mjs --count
# 意識とはの、領域ごとの照合の記録（as/evidence/evidence-Axx-*.md）と原典の台帳。見るものは docs/as-review/README.md「記録の品質の点検」。
run "as：照合の記録と台帳" node scripts/check-as-evidence.mjs
run "道具：原典を探す find-source（書誌の読み取り・分類・突き合わせ）" python3 -I scripts/test_find_source.py
# 読み物の正本の「出典：」の行で、原典へのリンク（DOI か読んだ写し）が無い出典。一件でもあれば止める（pjdhiro 2026-11-11
# 「原典への参照リンクはマナーとして義務に」・docs/rules/sources.md §10）。
run "pd：読み物の出典に原典へのリンク" node scripts/check-source-links.mjs --strict all,wiki
# 読み物に、本文を確かめていない出典（未照合・上げた人の分からない写しだけで読んだもの）を載せていないか。
# 載せるのは原典の本文で確かめたものだけ（docs/rules/sources.md §3-3・§5-8）。照合の状態は手元の記録に置く。
# 頼む文が「未照合は状態と理由を添えて」と書いていて、読み物に三冊を載せた（2026-12-05・society-stages）。
unverified_in_reader() {
  local hits
  hits=$(git grep -n -I -E '未照合|上げた人の分からない写し' -- 'pd/knowledge/research/*/READER-*.md' 'pd/reader/*.html' 'pd/ai-collab/*.html')
  [ -z "$hits" ] || { echo "$hits" | cut -c1-200; echo "   本文を確かめていない出典は読み物に載せない。その論を外すか、正規の写しで読んでから載せる（sources.md §3-3）"; return 1; }
}
run "pd：読み物に本文を確かめていない出典が無い" unverified_in_reader

# 読み物の地の文で、人の気持ちや傾向を「〜のは、自然なことです」「〜のは当然です」と言い切っていないか（型 E）。
# 型 E の例に「自然です」があったのに、正解を求める読み手を責めない言い方を探して、一般に言い切る一文を足した
# （2026-12-14・AI 壁打ちを調査に使う。docs/rules/records/corrections-repeats.md）。見立てとして書くなら「〜ことはあります」などにする。
natural_assertion() {
  local hits
  hits=$(git grep -n -I -E 'のは、?(自然|当然)(なこと|のこと)?です' -- 'pd/knowledge/research/*/READER-*.md' 'pd/reader/*.html' 'pd/ai-collab/*.html' 'cs/reader/*.html' 'pd/index.html')
  [ -z "$hits" ] || { echo "$hits" | cut -c1-200; echo "   人の気持ちや傾向を「自然」「当然」と言い切らない。見立ての形で書く（corrections.md の型 E）"; return 1; }
}
run "pd：読み物の地の文で、人の気持ちを「〜のは、自然なことです」と言い切っていない" natural_assertion

# 円の上の点 i を、Falling の来る所・Falling の極として書いていないか。Falling の線は「円の上から」来る線として言う。
# 点の意味は軸の定め方で変わる（stance-unit-circle.md の円の上の点の行）。2026-12-03 に −1、2026-12-09 に i を外した。
# 外したことを書き留める stance-unit-circle.md そのものは見ない（2026-12-10。手元の git grep -P はこの行を拾わず、CI だけが落ちていた）。
i_as_falling() {
  local hits
  hits=$(git grep -n -I -P '(?<![A-Za-z0-9−\-])i(?![A-Za-z0-9])[^。\n]{0,20}Falling|Falling[^。\n]{0,30}(?<![A-Za-z0-9−\-])i(?![A-Za-z0-9])(?! *[A-Za-z])' -- 'pd/*.md' 'pd/*.html' 'pd/*.js' 'pd/*.json' 'docs/rules/*.md' ':!docs/rules/corrections-repeats.md' ':!docs/rules/records/*' ':!docs/rules/stance-unit-circle.md' ':!pd/src/content/page-summaries.json')
  [ -z "$hits" ] || { echo "$hits" | cut -c1-200; echo "   i を Falling の来る所として書かない。「円の上から」と言う（stance-unit-circle.md）"; return 1; }
}
run "pd：円の上の i を Falling に当てていない" i_as_falling

# 公開するページ・データ・読み物の正本に、文字化け（U+FFFD）が無いか。scripts/ の中の検査の文字は除く。
# 今までの project-design の ci.yml の文字化けの検査の考え方を継いだ（docs/TESTING.md）。
mojibake() {
  local hits
  hits=$(git grep -l -I $'\xef\xbf\xbd' -- '*.html' '*.json' '*.js' '*.css' 'pd/content/' 'pd/wiki/' 'pd/knowledge/' 'as/assets/' 'ks/content/' ':!*/scripts/*')
  [ -z "$hits" ] || { echo "$hits"; return 1; }
}
run "公開するファイルの文字化け" mojibake

# 道具の呼び出しの文字（Claude がファイルを書く道具の閉じタグなど）が、本文の終わりに紛れていないか。
# 読み物の正本と精読ノートに残り、公開ページまで出ていた（2026-11-10・#111）。git に入っている文字のファイルを全部見る。
# この検査自身と、検査の説明を書く docs/TESTING.md は除く。
tool_residue() {
  local hits
  hits=$(git grep -n -I --untracked -E '</?(antml:)?(invoke|parameter|function_calls)[ >]|</content>|<parameter name=' -- . ':!scripts/check.sh' ':!docs/TESTING.md')
  [ -z "$hits" ] || { echo "$hits" | cut -c1-200; echo "   道具の呼び出しの文字が残っている。その行を消す（正本なら、消したあと生成し直す）"; return 1; }
}
run "道具の呼び出しの文字の紛れ込み" tool_residue

# 心の脆弱性スキャンの物差しが、読み物の今の版から作られているか（注意だけ。落とさない）。
# 読み物は直すたびに版が上がり、物差しに関わらない直しも多いので、落とすと止まりすぎる（docs/tools/kokoro-scan/README.md）。
scan_ruler_reader=$(sed -n 's/^読み物の版: *//p' docs/tools/kokoro-scan/ruler.md 2>/dev/null | head -1)
current_reader=$(grep -o 'data-reader-version="[0-9.]*"' pd/reader/love-driven-dev.html 2>/dev/null | head -1 | grep -o '[0-9.]*')
if [ -n "$scan_ruler_reader" ] && [ -n "$current_reader" ] && [ "$scan_ruler_reader" != "$current_reader" ]; then
  echo "== 心の脆弱性スキャンの物差し（注意）"
  echo "   物差しは読み物 ver. $scan_ruler_reader から、読み物の今の版は ver. $current_reader。物差しに関わる直しなら、docs/tools/kokoro-scan/README.md の手順で作り直す"
fi

echo
check_stamp="$(cd "$(git rev-parse --git-dir)" && pwd)/CHECK_PASSED"
if [ ${#failed[@]} -gt 0 ]; then
  rm -f "$check_stamp"
  echo "落ちた検査：${failed[*]}"
  exit 1
fi
# 通った印：今の index の tree の番号と時刻。scripts/public-page-review.sh --done が同じ番号を求める
# （check.sh の失敗を | tail で隠して commit が進んだ繰り返しを、仕組みで止める。corrections-k.md K1・pjdhiro 2026-12-14）
if tree_now="$(git write-tree 2>/dev/null)"; then
  echo "$tree_now $(date +%s)" > "$check_stamp"
fi
echo "すべて通った"
