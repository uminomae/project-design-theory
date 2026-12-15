# CLAUDE.md

プロジェクトデザイン論のサイトと、その論拠を置く repo。構築中。方針は `docs/BUILD-PLAN.md`。
対話する人間の固有名詞は **pjdhiro**。

## 置き場

| 場所 | 中身 |
|---|---|
| `pd/` | プロジェクトデザイン論（今までの project-design から複製）。サイト・読み物・knowledge・wiki |
| `cs/`・`as/`・`ks/` | 創造とは・意識とは・欠損駆動思考（今までの creation-space・awareness-space・kesson-space から複製） |
| 根の `docs/`・`scripts/`・`.githooks/`・`.github/` | この repo 全体の方針・規約・公開前の点検・公開の手順。進行中の大きな作業の計画（`docs/cs-review/`＝創造とはの全体レビュー）も置く |
| `redirects/` | 今までの URL（`uminomae.github.io/project-design/` ほか）を今の場所へ送る転送ページの雛形。同じ名前の公開 repo に置いて出す |

今までの四つの repo は `-archive` を付けて非公開にし、開いていた Issue はこの repo に移した（ラベル pd・as・ks・cs）。移した Issue の中の `pd#N` などは今までの repo の番号で、`#N` はこの repo の番号。

公開は `.github/workflows/pages.yml`。`pd/` はサイトのファイルと wiki だけを根に、`as/`・`ks/`・`cs/` はディレクトリごと `/as/` などに出す。

原典の PDF（`cs/knowledge/raw/`・`as/knowledge/raw/`・`pd/knowledge/raw/`・`cs/evidence/**/*.pdf`。台帳の `manifest.md` だけは入れる）と、サイトで使わない素材（`cs/resources/`）は git に入れず、手元だけに置く。大きくなりそうなものは、入れる前に `.gitignore` を考える。

## 絶対原則

- **この repo は公開**。入れる前に `docs/PUBLISH-CHECK.md` の点検を通す。迷うものは入れずに pjdhiro に確かめる。
- **今までの repo（project-design・creation-space・kesson-space・awareness-space）は、中身をここに複製して移し、ここで更新する**（`pd/`・`cs/`・`as/`・`ks/`）。今までの repo は四つとも更新しない。調査結果を新しく書くときは、一次ソースで照合し直し、通ったものを書く（pjdhiro 2026-11-07・`docs/BUILD-PLAN.md`）。
- **チャットは Claude との作業で、repo に残すものとは別**。commit の文・規約・記録・Issue には、何を直したかと、決めた見方や決まりを一般にした一行だけを書く。pjdhiro の発言の原文と、それが出た場面は写さない。原文が要るときは、git に入らない `dialogues/`・`.cache/session/` にだけ置く（2026-11-28）。commit の文は `.githooks/commit-msg` が止める。
- **公開ページに引く pjdhiro の言葉（カードなど）は、pjdhiro が出すと決めた言葉**。趣旨を残す。誤字・脱字は直してよい。Claude の推測を混ぜない。趣旨が変わりうる直しは pjdhiro に確かめる。
- **取り消せない操作、価値判断を伴う操作は pjdhiro の明示的承認なしに実行しない**。
- **しっくり感の判定・理論の採否・公開判定は pjdhiro が行う**。

## 規約の持ち込み

今までの repo の規約（調べ方・執筆・品質の検査）は、見直してから一つずつ入れる。入れるまでは、この CLAUDE.md と**根の** `docs/` にあるものだけが規約。`pd/`・`cs/`・`as/`・`ks/` の下の `docs/`・`transform/` は今までの repo の運用の記録で、規約ではない。例外は、根の規約が名指しで指すもの（今は `pd/docs/DESIGN-RULES.md`・`DESIGN-RULES-LDD.md`）。見直しの記録は `docs/RULES-REVIEW.md`。

ハーネス（`.claude/` の設定・hooks・skills・agents ほか）は 2026-11-07 に一つずつ読んで分けた。要るものは `.claude/` に入れ、迷うものは名前だけを `docs/harness-pending/` に置いた。要るときに中身を写すか、新しく書く（pjdhiro 2026-11-07）。

## 対話・執筆の前に読む

始めに読む範囲は、作業の種類で決める（2026-12-10。調べ・対話・執筆で要る文脈は違い、対話でいちばん要るのは判断基準）。対話と公開文の執筆では、二つの正本（`stance.md`・`corrections.md`）の全文を読む。芯だけで始めない（2026-11-19。芯だけで始めると、それまでの議論が読めていない返事になったため）。途中で作業の種類が変わったら、そこで変わった先の行を読む。残りは、その作業をするときに読む。

**読みに行くのをためらわない。** 分けて置いたもの（`stance-unit-circle.md`・`stance-euler.md`・`stance-julia.md`・`stance-theories.md`・`corrections-examples.md`・`corrections-rg.md`・`corrections-k.md` ほか）も、少しでも関わりそうなら開く。判断を仰ぐ前・案を出す前・公開文を書く前・pjdhiro の言葉の読みに迷ったときは、関わる節を必ず開く。トークンの節約を、判断の精度より先にしない（2026-11-19。読みに行く手間より、判断の精度を保つことを先にする）。

| いつ | 読むもの |
|---|---|
| 対話（判断を仰ぐ・案を出す・pjdhiro の言葉を読む）と、公開文を書く・直す | `docs/rules/stance.md` の全文：pjdhiro の見方と判断の仕方（各項目と、その下の段の補い。決めた見方を一般にした行で、発言の原文と場面は書かない）。迷ったら、pjdhiro ならどう判断するかをここで確かめる。`docs/rules/corrections.md` の全文：Claude が繰り返す誤りの型。自分の案がどの型に当たるかを見て、「書く前の確認」を読む。どちらも一度の Read に入りきらないので、`offset`・`limit` で分けて終わりまで読む。芯（`stance-core.md`・`corrections-core.md`）は `scripts/rules-core.py` が正本から作る目次で、手で直さない。芯だけで済ませない |
| 調べる・照合する（調べの記録を書くのも） | `docs/rules/stance.md` の §2（判断の仕方）から終わりまでと、`docs/rules/corrections.md` の全文。§1（世界の見方）は、調べる題材に少しでも関わるなら全部読む。あわせて `docs/rules/sources.md`（下の「調べる・引用する」の行） |
| 手を動かす作業だけ（git、生成・検査、画面、本文の意味を変えない機械的な直し） | 芯（`docs/rules/stance-core.md`・`docs/rules/corrections-core.md`）と、下の行の `corrections-k.md` の K0 とその作業の節。判断を仰ぐ・案を出す・本文を書く話になったら、そこで一つ目の行の全文を読む |
| 公開文を書く・直す | `docs/rules/writing.md`：公開文の書き方。`docs/rules/corrections-examples.md`：当たりそうな型の行だけ。`docs/rules/corrections-rg.md`：型 R・G の確認のうち、当たる節だけ（pjdhiro に手作業を頼むときは R5）。main に出す前に念入りに見るときは `docs/rules/review.md`：レビューの手順 |
| 公開ページを作る・直す（commit の前と main に送る前。必ず） | `.claude/skills/public-page-review/SKILL.md`：これまで公開ページで起きた誤りから溜めた点検の表。§1・§2 は毎回、残りは触ったものの節。直しや指摘があったら、同じ作業で表に足す。通したら `bash scripts/public-page-review.sh --done`（無いと pre-commit が止める）（pjdhiro 2026-11-10） |
| 手を動かす作業（git の取り込み・push、生成・検査、画面、調べと記録）を始める | `docs/rules/corrections-k.md`：型 K の確認のうち、K0 と、その作業の節だけ。worktree で始めるときは、取り込みを回す前に K1 を読む |
| 題材の束に少しでも関わる（`stance.md` の「【移した束】」の行。2026-12-01 に分けた） | その文書の全部。`docs/rules/stance-unit-circle.md`：単位円の図（HOME の流れの図、公開の円の図を正本にした読み方、段階を図に並べる話）。`docs/rules/stance-euler.md`：複素数・オイラーの等式と、思考・推論・能力（複素平面・四元数・回転・ゼロとイチ・美・演繹力、読み物「オイラーの等式が、たたんだもの」、#204〜#206）。`docs/rules/stance-julia.md`：ジュリア集合の漸化式（読み物 julia-potential、意思決定、起業家の歩み、円の雲の「私」、渦と雲） |
| 既存の理論・東洋思想・五段階の語を扱う | `docs/rules/stance-theories.md`：理論との距離 |
| 調べる・引用する | `docs/rules/sources.md`：調べ方と原典の照合 |
| wiki を作り直す・ページを足す | `.claude/skills/wiki-compile/SKILL.md`：作り直しは週に一度、別のセッションにまとめて出す（「週の作り直し」）。正本を直して wiki の知らせが出ても、その作業では作り直さない（pjdhiro 2026-11-24） |
| 評価・達成度合い・リリース文を扱う | `docs/RELEASE-STAGES.md` の §0：評価の考え方（目的から始め、基準を探し、評価できるかを調べ、できそうなものだけを公開する）と、軸ごとのいまの状態。状態を変えたら、同じ作業で §0 を直す（2026-11-27。セッションのたびに説明し直さなくて済むように） |
| 外の能力の枠組み・報告・スキルの一覧（公的な能力の枠組み・WEF の仕事の未来・O*NET など）や、他者の企画・仕様に、このサイトのページを当てる（当てた表を作る・当て直す・判定を直す） | 判定を始める前に、LLM 向けの入口を開く：README の「この repo を知識として使うとき」・`pd/llms.txt` の冒頭・読み物「Claude から LLM への申し送り」（正本 `pd/knowledge/research/reading-directions/READER-reading-directions.md`）の全文。あわせて `docs/rules/review.md` の⑦と、`docs/rules/corrections.md` の型 H の「外の尺度・枠組み・報告や、他者の企画・仕様に…当てるとき」の確認。判定は対話と同じに、`stance.md`・`corrections.md` の全文も読む。このサイトは、学習や検索で得られる平均（スローガンのような一般の説明）を省き、その力がなぜ・どこから・どう身につくか、できない人がなぜできないかを書いている。項目の名前の語が無いことを当たらないの根拠にせず、前の判定も引き継がず、今の公開ページの全部（`pd/reader/*.html`）から探す（2026-12-15） |
| note など、repo の外に出す記事を作る | `docs/rules/outside-articles.md`：お題・手元の動画と静止画・repo の三つから中身を推し量り、repo を scan して材料帳に並べ、そこから選んで書く。下書きと対話は repo に入れず、投稿は pjdhiro（2026-12-15） |
| ChatGPT にレビューを頼む・回答を受け取る | `docs/tools/chatgpt-review.md`：`scripts/ask-chatgpt.sh` での頼み方と、置き場（2026-12-01） |
| 特定のページ・Issue を触る | `docs/rules/decisions.md`：そのページ・Issue の行だけ（Love駆動開発の読み物は、終わりの「読み物の組み立て」の節も） |
| 概念ページ（概念・言葉を定義する独立ページ）を作る・直す・穴を埋める | `docs/rules/concept-pages.md`：部品の並べ方・必ず置く範囲・渦の前の段階の二章・該当無し・図の印と頼む文・作る手順と穴を埋める手順。部品の正本は `pd/knowledge/research/concept-pages/` の JSON（2026-12-07・#248） |
| 図（フロー図・インフォグラフィック・円の図）を作る・置く・頼む、図表に読み方・解説を添える | `docs/rules/figures.md`：図表の読み方・解説は題の近くの i の印から小窓で開く決まり（§5・2026-12-15）と、同じことを平面図・たとえ・単位円の三回で示す決まりと、段階の特徴から図のレベル感を見る判定の問いと対比表（試し・2026-12-12） |
| 読み物の部・章・節を立てる・組み直す、目次を触る、やり方の紹介のページ（Love駆動開発・心の現状分析手法）を作る・直す | `docs/rules/structure.md`：部・束・章・節・小節・畳みの使い分けと、目次に節を出す長い章の物差し、開くか閉じるかの置き場（2026-12-07）。やり方の紹介のページの「LLM への申し送り事項」の畳みの決まり（2026-12-13） |
| 検索の入口（HOME・Love駆動開発・概論・創造とは）の題・説明・機械向けの写し・見出しを触る、入口を足す | `docs/seo-pages.md`：HOME の水準の物差しと、ページごとに満たしているかの表。直したら同じ作業で表を直す（pjdhiro 2026-12-03） |
| ページの公開・レビュー・しっくり感・SEO の状態を見る、SEO を済ませたと記録する | `docs/page-ledger.md`：ページごとの版・main の版・状態・検索・AI のレビュー・しっくり感・SEO を一つに並べた台帳（生成物）。SEO を済ませたら `python3 scripts/page-ledger.py seo <ページ>` で `docs/page-ledger-seo.tsv` に日と版を足す。見る前とセッションの終わりに `python3 scripts/page-ledger.py` で作り直す（2026-12-14）。Astra（ChatGPT）のレビューを記録したとき・pjdhiro のしっくり感を確かめたとき・SEO を済ませたときは、同じ commit で必ず作り直す。pjdhiro のしっくり感を待つページは `docs/page-ledger-shikkuri.md` に足す（2026-12-14） |
| HOME を作る・直す | `pd/index.html` の `<head>` のコメント「HOME の組み立ての決まり」が正本：部品（章題・ガイド文・リンクのカード・棚・頭の部品・右下の top・目次）ごとの受け持ち。HOME を開けば必ず目に入る所に置き、ここには写さない（pjdhiro 2026-11-30） |
| 検索に出すページを公開した・Google Search Console を触る | `docs/tools/search-console.md`：Claude が pjdhiro の Chrome で URL 検査を回し、インデックス登録をリクエストしてよい。サインインと設定の変更は pjdhiro がする（2026-12-13） |
| note の下書きを作る | `docs/tools/note-draft.md`：Claude が pjdhiro の Chrome で note に下書きを作り保存してよい。公開・サインイン・設定は pjdhiro がする。中身は公開している材料だけ（2026-12-13） |
| 司令塔のセッションの始め・「付箋帳」「違和感帳」と言われた | `docs/tools/fusen-cho.md`：手元の指示を付箋のように置く帳面（アーティファクト）の読み方・返事の書き方・しまい方。2026-11-17 に違和感帳（`docs/tools/iwakan-cho.md`・読むだけで残す）から移った |

**規約の見直し中（2026-12-15〜・`docs/rules-rework/PLAN.md`）**：新しい指摘は正本に足さず、`docs/rules-rework/INBOX.md` に一行で溜める（下の段の「足す」は、見直しが終わるまで止める）。大きな判定や書き直し（多くの行の判定・章の組み直しなど）は、始める前に物差しの案と迷う例を出して pjdhiro に決めてもらい、決まるまで repo の表や本文を直さない。

新しい指摘を受けたら、同じセッションで stance.md か corrections.md（正本）に足し、芯は commit のときに pre-commit が作り直す（手で回すなら `python3 -I scripts/rules-core.py`。食い違いは check.sh が止める）。足すときは、まず既にある行に溶かせるかを見る。正本の行には、日付・番号と、決めた見方や決まりを一般にした一行だけを書く。発言の原文と場面は写さない。読みに迷ったときのために原文を残すなら、本体の checkout の手元の `dialogues/rules-history/`（git に入らない。2026-11-28 に `stance-history.md`・`corrections-history.md` をここへ移した）の同じ節に足す。ページや Issue ごとの判定は decisions.md に、見方として一般化できる一行だけを stance.md に書く。代表例（corrections-examples.md）は型ごとに一、二件に保ち、足すなら入れ替える。

## セッションの終わりに

セッションを区切るのは、pjdhiro が区切ると言ったときか、話題が変わって新しいセッションのほうがよいとき（コンテキストの使用量で区切る決まりは 2026-12-14 に外した）。区切るとき・閉じる前は、`docs/rules/session.md` の「セッションの終わりに」の六つの手順を開いて、そのとおりに行う（stance・corrections に写す・`## ずれ`・記録・アーティファクトを消す・伝える）。wiki の作り直しは区切るたびでなく週に一度（`.claude/skills/wiki-compile/SKILL.md`）。

## セッションの記録

- 本体の checkout の `.cache/session/` に `log-YYYYMMDD-<話題>.md` を書く。書き方・置き方・写し方は `docs/rules/session.md` の「セッションの記録」。
- 作業を始める前に `bash scripts/session-digest.sh` で、その日と前の日の記録の要点を読む。worktree で始めるときは、続けて `bash scripts/sync-develop.sh` を単独で回して develop に揃える（パイプ・`&&` と組まない。`corrections-k.md` の K1）。
- 司令塔のセッションは付箋帳を見張る（`docs/tools/fusen-cho.md`）。

## Git

個人の文章管理で、git は履歴のため。細部（3001 での確かめ・main への送り方・戻し入れ・check.sh）は `docs/rules/git.md`。git を触る前に開く。

- 編集したら `develop` に最速で統合する。プルリクエストは使わない。段取りを説明して pjdhiro の手を止めない。
- 確かめは http://localhost:3001/ をブラウザで見るのが基本。
- 公開は、確かめが済んだら `develop` をそのまま `main` へ送る。送る前に `bash scripts/check.sh` と `bash scripts/publish-main.sh develop`。
- commit の末尾：`Co-Authored-By: Claude <noreply@anthropic.com>`
