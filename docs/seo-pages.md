# 検索の入口の水準と、満たしているページ

検索や AI から来た人が最初に着くページ（検索の入口）を、HOME と同じ水準にそろえるための表（pjdhiro 2026-12-03・付箋 i20261203062425rp3。#229・#228）。水準は、今 HOME・Love駆動開発・プロジェクトデザイン概論がしていることを物差しにした。ページを足す・直したら、同じ作業でこの表の列と行を直す。

- 列はページ。入口に足すページは、右に列を足す。
- 行は物差しの項目。新しく決めたことや、点検で見つかったことは、下に行を足す（決めた日と、出所の Issue・付箋を添える）。
- 印：○ 満たす／△ 一部だけ／× まだ／— 当たらない（理由を書く）。最後に見た日を列の見出しに書く。
- **SEO を済ませたら、同じ commit で台帳に記録する**（2026-12-14）。あるページの検索に出る所（題・説明文・og・twitter・robots・hreflang・JSON-LD・機械向けの要約・llms の行・章の h2）を、検索の入口として整える意図で直したら、`python3 scripts/page-ledger.py seo <ページ> --note "<何をしたか>"` で `docs/page-ledger-seo.tsv` に日と版を足す（台帳 `docs/page-ledger.md` も作り直される。作り直した台帳も同じ commit に入れる）。日本語版と英語版はページごとに一行ずつ。本文の直しのついでに説明文を合わせただけのもの・検索から外したもの・20 ページを超えるサイト全体の様式の直しは記録しない。12-14 より前の行は git の履歴から拾ったもの
- 目的は順位でなく、人と AI が、どのページでも食い違わない一つの説明を読み取れること（#228）。キーワードの足し算・字数合わせ・順位の追跡はしない。名の呼び方は、論の付かない「プロジェクトデザイン」を前に出し、「プロジェクトデザイン論」は論そのものを指す所（本文・用語の名）に残す（pjdhiro 2026-12-13・付箋 i20261213030041gaz）。直すのは名と構造だけで、語は足さない。順位は検索エンジンが決めるので、目安として Search Console の検索パフォーマンスで「プロジェクトデザイン」の平均掲載順位を見るだけにする。

## 1. 物差しと、ページごとの状態

| 項目 | HOME の水準（満たす形） | HOME `pd/index.html`（12-13） | Love駆動開発 `pd/reader/love-driven-dev.html`（12-14） | 概論 `pd/reader/susumekata.html`（12-13。2026-12-13 に随時更新中にして検索に出した。12-10 から外していた） | 創造とは `cs/index.html`（12-03） | 五段階の定義 `cs/reader/five-stages.html`・`-en`（12-03） |
|---|---|---|---|---|---|---|
| 題（title） | 単独で何のページか分かる。名 — 副題（問い・見方） \| サイト名 | ○ | ○ | ○ 「プロジェクトデザイン論の入口 — 概論 \| pjdhiro」（12-13。「プロジェクトデザイン論」の語はこのページで受ける。h1 は「プロジェクトデザイン概論」のまま） | ○ 「創造とは — 物事が生まれるとき、どんな構造と過程をたどるのか \| pjdhiro」（12-03。英語も同じ形） | ○ |
| description | 一つだけ。日本語。冒頭に問い。見える本文と同じことを言う | ○（英語の二つ目は 11-30 に外した） | ○ | ○ | ○（12-03 に英語の二つ目を外した） | ○ |
| canonical | 自分の URL | ○ | ○ | ○ | ○ | ○ |
| og:title・description・type・url・locale | そろっている | ○ | ○ | ○ | ○ | ○ |
| og:site_name | ある。pd のページは「Project Design - pjdhiro」（12-05） | ○ Project Design - pjdhiro | ○ Project Design - pjdhiro | ○ Project Design - pjdhiro | ○ 創造とは（12-03） | ○ 創造とは／What Is Creation |
| twitter:card・title・description | そろっている | ○（12-05 に summary_large_image） | ○（12-14 に日英へ description。og:description と同じ文） | ○ | ○（12-03 に description） | ○（12-03 に title・description） |
| 共有画像（og:image） | ページに横 1200px 以上の画像があれば 1200×630 に切って使う（`writing.md` §6-9）。無ければ置かない（HOME は例外） | ○ `pd/assets/ogp/home.jpg`（スライダーを入れる前の頭を背景の上で撮ったもの。alt は日本語。12-05） | ○ summary_large_image | — 画像なし | — 背景は WebGL で画像なし | — 画像なし |
| article:modified_time | 記事のページは、画面の最終更新と同じ日 | — サイトの頭 | ○ | ○ | — サイトの頭 | ○（12-03） |
| JSON-LD | 種類がページの役に合う（ページの種類ごとの型は `pd/reader/site-architecture.html` の「IT のシステムにたとえると」の表。HOME は WebSite・CollectionPage と用語、どの種類も、公開の HTML の種類の印（pd-page-kind）から決まり、`scripts/check-page-kinds.py` が見る。目次は CollectionPage、ほかは Article。2026-12-15）。名は題とそろえ、説明は見える本文と食い違わない。記事は creativeWorkStatus を帯と noindex にそろえる | ○ WebSite（名＝サイト名）・CollectionPage（12-15）・DefinedTerm ほか | ○ Article（やり方の紹介。12-15）・DefinedTerm・Published | ○ Article・Breadcrumb・Published（12-13） | ○ WebSite（名を「創造とは」に）・DefinedTerm・五段の DefinedTermSet（12-03） | ○ Article・Breadcrumb・Published（12-03） |
| 見える h1 | 一つ。題と同じ名 | ○ | ○ | ○ | ○ | ○ |
| 見える h2（章） | 章題が h2 で、目次になる。空の見出し・作業の札（英字のラベル）を置かない | ○ | ○ 章題が summary の中の h2（12-12・日英。12-14 に公開で確かめた） | ○ 章題が summary の中の h2（12-12） | ○ 「創造の5段階モデル」「30 分野の記録」。空の h3 を外した（12-03） | ○ |
| JS なしで読める本文 | 芯の定義・問い・主な行き先が、静的な HTML の見える文にある。JS で描く図は、同じ図の静的な写し（SVG の a・title・desc）を先に置く（12-09） | ○ デザインフローの図を静的な SVG の写しで置いた（12-09） | ○ | ○ 小窓の図（#ps-flow）も静的な写し（12-09） | ○ 五段の一文の定義と定義のページへのリンクを静的に置き、JS がタイムラインに置き換える（12-03） | ○ |
| 隠した要約 | 置かない。置くなら、見える本文と同じことだけ | △ `#seo-content-summary` がある（12-10 に、見える本文と食い違う所をそろえた） | △ `#llm-summary`（決めで変えない・#228） | △ `#llm-summary` | ○ `#seo-content-summary` を外した（12-03） | ○ |
| noscript | JS の要る部品があるページは、代わりの行き先を置く。行き先は JS の要らないもの。静的な写しを置いた部品には要らない | ○ デザインフローの図の noscript（「図は JavaScript で描いています。」）は、写しを置いて外した（12-09） | — 本文が静的 | — 本文が静的 | ○ 30 分野は md へ（`generate-static-nav.mjs`） | — 本文が静的 |
| robots・noindex | 工事中＝noindex、随時更新中＝検索に出す（`writing.md` §6-7）。帯・JSON-LD・llms の節とそろう。noindex は検索エンジンに出さないためだけのもの（2026-12-09）。sitemap は noindex でも入るので、そろえる相手ではない（2026-12-10） | ○ 出す | ○ 出す | ○ 出す（随時更新中・ベータ版。12-13） | ○ 出す | ○ 出す |
| 検索の対象 | 検索に出すのは HOME・Love駆動開発・概論（12-13 に足した）・cs・ks・as と、§3 で検索に出すとした読み物（心の現状分析手法・AI 協働の三つ・AI 協働のやり方のガイド・AI協働の進め方・創造的思考とはと 2032 年に求められるスキルの案内の英語版〔12-14〕・エフェクチュエーションを実際にやるときの、細かな知識〔12-15〕）だけ。pd のほかのページは noindex（`data-scope="search-out"`。`decisions.md`・2026-12-10）。検索に出すかは noindex だけで決め、sitemap では決めない | ○ 出す（知の窓 `?knowledge=` は JS で noindex） | ○ 出す | ○ 出す（12-13） | ○ 出す | ○ 出す |
| sitemap | 公開する全ページが、その場所の sitemap に入る。noindex（工事中・検索の対象の外）のページも入れる。noindex を外した途端に検索で働くようにする前準備で、LLM も sitemap から全ページを辿れる（pjdhiro 2026-12-10）。生成は `scripts/build-sitemaps.mjs`（手で足さない。漏れは check.sh が止める）。lastmod は各ページの最終更新（article:modified_time）、持たないページは中身が変わったときだけ | ○ `pd/sitemap.xml` | ○ 日英 | ○ noindex のまま入る | ○ `cs/sitemap.xml` | ○ 日英 |
| llms.txt・llms-full.txt | 検索に出すページは入り、説明は meta と食い違わない。noindex（工事中）のページも、LLM が読めるように「工事中（下書き・検索には出さない）」の別の節に入れる（`scripts/llms-drafts.mjs`・2026-12-09）。検索に出す節の一覧には置かない | ○ | ○ | ○ 読み物の節（12-13 に工事中の節から移した） | ○ `cs/llms.txt`・`pd/llms.txt` の Related | ○ |
| hreflang | 英語版が別の URL にあるときだけ、ja・en・x-default | — 英語は同じ URL（`?lang=en`）で canonical が HOME | ○ ja・en・x-default | — 英語版なし | — HOME と同じ | ○ ja・en・x-default（12-03 に x-default） |
| 入口どうしのリンク | 四つの入口から、ほかの入口と定義の着地へ、静的な `<a href>` で行ける | ○ | ○ | ○ | ○ 定義のページへの素のリンク（12-03）・Love駆動開発・HOME | ○ |
| 書き手の断り | AI が書いていることが見える所にある（読み物は文責の行にモデル。`writing.md` §6-8） | ○ 頭のラベル（人と AI の両方が読むサイトであることも、同じ一行に書く。12-05） | ○ 文責の行（モデル）と最終レビュー（まだ受けていない）（12-04・頭の注意書きの四行の決まり） | ○ 文責の行と最終レビュー | ○ 頭の一行（HOME と同じ形） | ○ |

## 2. 三つの手本で違う所

- 題の形：HOME は「名 — 副題 \| pjdhiro」。今は「プロジェクトデザインとは — 進め方そのものを構想し、設計する探索ノートと素朴体験論 \| pjdhiro」（12-13 に副題から「論」を外し、何を探っているかを書いた。同じ日に、検索の候補に出る唯一の問いの形「とは」を題の頭に入れた）。検索の一覧では題の頭が先に読まれるので「プロジェクトデザイン」から始め、誰のサイトかは最後尾の pjdhiro とサイト名（og:site_name・WebSite の名）で示す（pjdhiro 2026-12-05。12-04 の「名 \| pjdhiro — 副題」から改めた）。読み物の題の後ろの名は、日本語のページは「名 \| プロジェクトデザイン」、英語のページは「名 \| Project Design」にそろえた（12-13。区切りも半角の「 \| 」に）。例外は概論で、「プロジェクトデザイン論の入口 — 概論 \| pjdhiro」（12-13。同じカタカナの語を題に重ねないため、後ろの名は pjdhiro）。検索の語は、HOME が「プロジェクトデザイン」を、概論が「プロジェクトデザイン論」を受ける（HOME の JSON-LD の用語「プロジェクトデザイン論」の url は概論）。機械向けのサイトの名（JSON-LD の isPartOf）は「Project Design - pjdhiro」、ページの下の HOME へのリンクの字は「プロジェクトデザイン」（12-13）。
- 機械向けの要約：HOME は置かず、本文そのものが静的な文。Love駆動開発と概論は `#llm-summary`（見えない層）を持つ。#228 で `#llm-summary` は変えないと決めてあるので、読み物はこのまま、サイトの頭は置かない形を水準にした。
- 共有画像：HOME と Love駆動開発。HOME は大きな画像が無いが、例外として頭を撮った画像を置いた（12-05）。概論と創造とはは、ページに大きな画像が無いので置かない（`writing.md` §6-9）。
- og:site_name：pd のページは「Project Design - pjdhiro」（12-05 に「Project Design」から「pjdhiro — Project Design」に、同じ日に HOME の頭の見える順にそろえて今の形に直した。誰のサイトかをシェアのカードと検索の一覧でも見せるため）、cs のページは「創造とは」。サイトごとの名にそろえている。
- 見出し：HOME と創造とはは章が h2。Love駆動開発と概論は、畳んだ章の summary の中に章題を h2 で置く（12-12。見た目は変えない。#228・#229 の残りはこれで解けた）。

## 3. 入口から見える、ほかのページ

入口の列には入れないが、入口から辿る所。直したら、ここも見る。

| ページ | 状態（12-03・波間の渦は 12-09） |
|---|---|
| 調査の経緯 `cs/reader/research-history.html` | 随時更新中で検索に出す。Article の JSON-LD・twitter・article:modified_time を足し（12-03）、帯を「随時更新中（ベータ版）」の形にした |
| 創造の駆動源は何？ `cs/reader/creative-drivers.html` | 工事中で noindex。JSON-LD は Draft。帯を「🚧 工事中です。」の形にした（12-03）。`cs/llms.txt`・`cs/llms-full.txt` の工事中の節に入れた（12-09） |
| 波間の渦 `cs/reader/wave-vortex.html` | 工事中で noindex（12-09）。HOME の探索ログの一枚で、探索ログは検索に出さないため。帯を「🚧 工事中です。」、JSON-LD を Draft にし、`cs/sitemap.xml` と、`cs/llms.txt`・`cs/llms-full.txt` の検索に出す節から外した（llms は同じ日に工事中の節へ入れ直した）。12-03 には随時更新中で検索に出していた |
| プロジェクトデザインのフロー `pd/reader/design-flow.html` | 工事中で noindex（12-09 に作った。検索に出すかは pjdhiro が決める）。HOME のデザインフローの図を一枚だけ置き、図の説明とリンクの一覧を静的に並べる。題・description・Article と Breadcrumb の JSON-LD（Draft）・共有画像 `pd/assets/ogp/design-flow.png`（1200×630。図を描いたもの）。llms の工事中の節に入る。sitemap には入れていない |
| 心の現状分析手法 `pd/reader/psyche-asis.html` | 検索に出す（日英。英語版は 12-12 に noindex を外し、ja・en・x-default の hreflang で結んだ）。12-12 に物差しで照らした：説明文を冒頭に問いの短い形にし、プロジェクトデザインの現状分析・人間関係のスキル（PMBOK 第 7 版 2.2.4.4）の位置づけを本文の広がりと説明文にそろえた。twitter:description・JSON-LD の image と keywords を足した。章題を summary の中の h2 にした（同じ日に全部の読み物へ広げた）。隠した要約 `#llm-summary` は読み物の決めのまま（#228）。12-13 に巻末の節「AI がこのページを使うとき」（`#pa-ai`。いつ使うか・一つに丸めない・何を返すか・本人の言葉と AI の説明の分け方・受け持ちの地図）を日英に足し、`#llm-summary` は同じことだけを写した。まとめのページの要約からは、その節を指す |
| 私というアプリを、読めるようにした一年 `pd/reader/love-trajectory.html` | 検索に出す（12-13 に工事中から随時更新中にした。AI 協働に関心のある人の入口の一つ）。題は「私というアプリを、読めるようにした一年 — AI と、自分のやり方を言葉にする \| プロジェクトデザイン」（副題は検索・シェア・JSON-LD の名だけ。見える h1 は副題なし）。JSON-LD は Published。llms の読み物の節に入れた |
| Vibe to Code と並べて見る、pjdhiro のやり方 `pd/reader/vibe-to-code.html` | 検索に出す（12-13 に工事中から随時更新中にした。AI 協働の入口の一つ）。題は今のまま、後ろの名を「 \| プロジェクトデザイン」に。JSON-LD は Published。llms の読み物の節に入れた。HOME の木からは外したまま |
| AI 壁打ちを調査に使う `pd/reader/ai-kabeuchi.html`（英語版 `ai-kabeuchi-en.html`） | 検索に出す（12-13 に新しく作った。分類「AI 協働のやり方」の単発の記事の一本め）。狙う語は「ai 壁打ち やり方」（Google トレンドと検索の候補・2026-12-13）。12-14 に題を「AI 壁打ちで群盲象を評す：一面ずつの論を重ねて、全体の形を見る」にし、本文を組み直した（AI 壁打ちの枠の中で概念の語と組む題。keywords と about に群盲象を評す・洞察を足した）。同じ日に、題の頭を使い道にして「AI 壁打ちを調査に使う — 群盲象を評す：一面ずつの論を重ねて、全体の形を見る」にした（群盲象を評すは、調査に使うことの中の一つの構え）。題は「〜 \| プロジェクトデザイン」、og:site_name は Project Design - pjdhiro。JSON-LD は Published。ja・en・x-default の hreflang で結んだ。sitemap・llms.txt・llms-full.txt に入れた。HOME の棚の群「AI 協働のやり方」に置いた。12-13 に twitter:description を足した（description と同じ文）。共有画像は、ページに大きな画像が無いので置かない。 |
| 創造的思考とは `pd/reader/creative-thinking-en.html`・2032 年に求められるスキルと、このサイトの読み物 `pd/reader/wef-2027-skills-en.html`（英語版） | 英語版だけ検索に出す（12-14。pjdhiro が決めた。英語では「future of jobs report」が探されている）。日本語版は工事中で noindex のまま。帯を「Updated over time (beta)」、JSON-LD を Published にし、llms.txt・llms-full.txt の読み物の節に英語の項を置いた。ja・en・x-default の hreflang で結ぶ |
| AI 壁打ちで自己分析 `pd/reader/ai-kabeuchi-self.html`（英語版 `ai-kabeuchi-self-en.html`） | 検索に出す（12-14 に新しく作った。ノート集のカテゴリ AI 壁打ちの二本め。同じ日に題を「AI 壁打ちで自己分析：AI の平凡な読みを、自分を読む見本にする」にした）。狙う語は「ai 壁打ち 自己分析」「chatgpt 壁打ち 自己分析」（検索の候補の下位の語・2026-12-14）。題は「〜 \| プロジェクトデザイン」、og:site_name は Project Design - pjdhiro。JSON-LD は Published。ja・en・x-default の hreflang で結んだ。sitemap・llms.txt・llms-full.txt に入れた。HOME の棚はノート集の子に置いた。twitter:description は description と同じ文。共有画像は置かない。 |
| AI協働の進め方 `pd/reader/ai-collab.html`（英語版 `ai-collab-en.html`） | 検索に出す（12-14 に新しく作った。Love駆動開発の巻末の節 `#ldd-collab` から、サイト全体に当たる所を分けた。分類「AI 協働のやり方」の正本で、ガイドの棚の先頭）。題は「AI協働の進め方：pjdhiro と Claude が、このサイトを書くやり方 \| プロジェクトデザイン」。やり方の紹介のページ（LLM への申し送り事項の畳み）。JSON-LD は Article・Published。og:image は無い。ja・en・x-default の hreflang。llms.txt・llms-full.txt・sitemap に置いた。ほかのページの「AI協働の進め方」へのリンクは、ここを指す（Love駆動開発の `#ldd-collab` は短い案内とリンクを残し、古いリンクを切らない） |
| AI協働のやり方 ノート集（ガイド。12-14 に題を改めた） `pd/reader/shelf-ai-collab.html`（英語版 `shelf-ai-collab-en.html`） | 検索に出す（12-13 に新しく作った。分類「AI 協働のやり方」の記事を束ねる）。題は「AI 協働のやり方：AI 壁打ちほか、調べること・知ることに AI を使うノートの一覧 \| プロジェクトデザイン」。ノート（書き直し続けるので記事と呼ばない）は note のようなカードで、既定は更新の新しい順に並べ、カテゴリ・並べ替え・語で絞った状態を URL のクエリ（`cat`・`sort`・`q`）に載せる。カードは JS なしでも静的なリンクとして読める。カードの題・説明・日付は記事の HTML から生成し（`pd/scripts/article_cards_markup.py`）、食い違いは check.sh が止める。JSON-LD は CollectionPage・Published。og:image は無い（記事も無い）。ja・en・x-default の hreflang。llms.txt に置いた |
| Claude から LLM への申し送り `pd/reader/reading-directions.html` | 検索に出す（12-13 に工事中から随時更新中にした。AI 協働の入口の一つ）。題は今のまま、後ろの名を「 \| プロジェクトデザイン」に。JSON-LD は Published。llms の読み物の節に入れた |
| エフェクチュエーションを実際にやるときの、細かな知識 `pd/reader/psyche-effectuation.html` | 検索に出す（12-15 に工事中から随時更新中にした。pjdhiro がボタンで選んだ。日本語だけ）。題は「エフェクチュエーションを実際にやるときの、細かな知識 \| プロジェクトデザイン」（12-15 に、主題を実際にやるときの細かな知識に絞って改めた）。種類はガイド。説明文を冒頭に問いの形にし、og・twitter・JSON-LD をそろえた。JSON-LD はやり方の紹介なので Article・Published にし、author・contributor の説明が説明文の写しになっていたのを、ほかの読み物と同じ形に直した。llms の工事中の節から読み物の節へ移した。共有画像は、ページに大きな画像が無いので置かない |
| このサイトについて `pd/reader/about.html` | 工事中で noindex のまま（12-13。道案内で、検索から着く先としては中身が薄いため。上の三つから辿れる） |
| 原典の台帳 `cs/sources.html` | noindex。入口から素のリンクがある。canonical・description は無い |

## 4. 記録

| 日付 | したこと |
|---|---|
| 2026-12-03 | 表を作った。創造とはの入口を物差しで照らして直した（上の表の「12-03」）。判断：題に問いを足す（A）・波間の渦は随時更新中にそろえて検索に残す・入口の一息の答えは置かない（今のまま） |
| 2026-12-05 | HOME に共有画像（`pd/assets/ogp/home.jpg`）を置き、twitter:card を summary_large_image にした。og:site_name を pd のページ全部で「pjdhiro — Project Design」にした（判断のページで pjdhiro が選んだ）。同じ日に、検索の一覧のサイト名が「GitHub Pages documentation」と出ていたため、サイト名を「Project Design - pjdhiro」に改め、HOME の WebSite の名・ドメインの根（uminomae.github.io）の WebSite の名・og:site_name もそろえた。HOME の題を「プロジェクトデザイン — … \| pjdhiro」にし、見えない h1 の名を「プロジェクトデザイン」にした |
| 2026-12-09 | HOME の探索ログのカードが指す読み物 8 枚を、検索に出さないことにした（AI の答えの記録で、確かめきれていないため。`docs/rules/decisions.md` の探索ログの検索の行）。5 枚はもとから工事中・noindex だった。残りの 3 枚（愛は、重力に似ていないか・なぜ 3 と 7 だけが特別なのか・波間の渦）を工事中・noindex・JSON-LD の Draft に戻し、`pd/sitemap.xml`・`pd/llms.txt`・`pd/llms-full.txt`・`cs/sitemap.xml`・`cs/llms.txt`・`cs/llms-full.txt`・HOME の JSON-LD と `#seo-content-summary` から外した |
| 2026-12-09 | noindex は検索エンジンに出さないためだけのものとし、LLM には読ませることにした。工事中・noindex の公開ページ（pd 105 枚・cs 2 枚）を、`pd/llms.txt`・`pd/llms-full.txt`・`cs/llms.txt`・`cs/llms-full.txt` の終わりの「工事中（下書き・検索には出さない）」の節に入れた。節は `scripts/llms-drafts.mjs` が題と meta description から作り、check.sh が古さと、検索に出す節の一覧に置いたものを止める。sitemap・HOME の JSON-LD・`#seo-content-summary` には今までどおり入れない。上の行の探索ログ 8 枚も、この節で読める |
| 2026-12-09 | HOME のデザインフローの図（JS で描く）を、検索エンジンと AI が読めるようにした。`pd/scripts/build-design-flow-static.mjs` が正本の `pd/src/content/design-flow.json` から日本語の図を静的な SVG（リンクの a・title・desc 付き）で描き、HOME・概論の小窓（#ps-flow）・図の独立ページ（`pd/reader/design-flow.html`・工事中）の印のあいだに入れる。JSON か描く JS を入れる commit では pre-commit が作り直し、食い違えば check.sh が止める。JS は英語のときと、小窓に写されて id が外れたときだけ描き直す。物差しの「JS なしで読める本文」に、JS で描く図は静的な写しを先に置く、を足した。独立ページには共有画像（図を描いたもの）を置き、Facebook などで図がカードに出るようにした |
| 2026-12-09 | デザインフローの図を、Google の画像検索に出せるようにした。図は SVG を直に描いていて、画像検索は画像のファイルとして拾わないため、図の画像（`pd/assets/ogp/design-flow.png`）を `pd/sitemap.xml` の HOME の行に画像として載せ（画像の sitemap）、HOME の JSON-LD に ImageObject（名と説明）を足した。HOME の og:image は home.jpg のまま。出るかどうかと、出るまでの日数は Google が決める |
| 2026-12-09 | 図の題を「デザインのフロー」「デザインフロー」から「プロジェクトデザインのフロー」に改めた。HOME の見出し・JSON-LD の ImageObject・図の title と desc・図の独立ページの題と meta と JSON-LD・llms の行・概論と Love駆動開発の小窓の題をそろえた |
| 2026-12-10 | 検索の対象を HOME・Love駆動開発・cs・ks・as に絞った。pd のほかの 45 の URL（知の窓 6・心理的安全性とは 日英・自己実現とは・メタ認知とは・恐れから…・to-james・breath-filter・原典の訳 28・blog 4）を `pd/sitemap.xml` から外し、noindex（`data-scope="search-out"`。工事中とは分け、llms の節は今のまま）を付けた |
| 2026-12-10 | sitemap は公開する全ページを持つことにした（pjdhiro）。noindex のページが sitemap にあるのは、noindex を外した途端に検索で働くようにする前準備として意図したもので、検索の範囲は noindex が決める。四つの sitemap を `scripts/build-sitemaps.mjs` が公開する全ページから作るようにし（読み物・訳・blog・HOME の知の窓・cs・ks・as のページ。転送・しまったもの・道具・雛形は外す）、check.sh で漏れと日付のずれを止める。URL は 19 から 176 になった。`pd/robots.txt` に cs・ks・as の sitemap を、四つの llms.txt に sitemap の行を足した |
| 2026-12-10 | HOME の定義の章のガイド文（`overview.p2`・日英）と head の決まりから、三つのフロー（思考・経験・心理）の語を外し、枠の中の動きをプロジェクトデザインのフローの図にまとめている、の一文にした。JSON-LD の概論の説明は概論の meta と同じ文に、概論の章の一覧（JSON-LD・`#seo-content-summary`・noscript）は今の章（「このサイトの、どこに何があるか」を最後の一章）にそろえた。表の印は変えていない |
| 2026-12-10 | HOME の機械向けの写し（`#seo-content-summary`・JSON-LD・noscript・llms）を、今の画面の文にそろえた。「このサイトについて」の段を今のガイド文に、参考文献の段の題を今のカードの書き方にした。ダッシュを括弧に直し、持ち主のページの数（分野・問・層・問題系）を写すのをやめた。表の「隠した要約」の HOME の欄が「置いていない」になっていたのを、今の形に直した |
| 2026-12-12 | 心の現状分析手法を物差しで照らして直した（§3 の行）。読み物の章題を h2 で残す印 `<!--SEC-H2-->` を `build-reader-lp.py` に足した（付けたページだけ。summary の中に h2 を置き、見た目は変えない）。Love駆動開発ほかの読み物の章の h2（#228 の残り）は、印を付ければ同じ形で直せる |
| 2026-12-12 | 読み物の章題を、印なしで全部 summary の中の h2 にした（`build-reader-lp.py` の fold_sections。見た目は変えない。#228・#229 の「章が h2 でない」の残りは、これで解ける）。心の現状分析手法の英語版を日本語版の今の版に合わせて作り直し、検索に出した |
| 2026-12-13 | AI の知識ベースとして使えることを、人と機械の両方に一つの言い方で書いた（付箋 i20261212180005qto・判断のページ）。用途の一文（URL と GitHub の Markdown の原稿を、Claude の Projects・ChatGPT のプロジェクト・Gemini の Gems・AI エージェントに知識ベース（コンテキスト・AI ハーネス）として読み込ませる）を、HOME の「このサイトについて」と写し（`#seo-content-summary`・AboutPage の JSON-LD・noscript・`site-data.mjs` の日英。400 字に収めるため HOME だけ短い形）、about の「AI に読ませて使う」と meta・og・JSON-LD・`#llm-summary`、llms.txt・llms-full.txt の頭、README の節に置いた。about・llms・README には、思考のフレーム（設定と辞書）・推論のレンズの一文と、文脈の語（人間関係のスキル（PMBOK 第 7 版）に当たる現状分析・自己分析とメタ認知・一事例）と、raw の URL の形を添えた。Love駆動開発・概論の `#llm-summary` には用途の一文と about への案内だけを足した（見える本文には無い。about を指す）。正本の行の形は変えない。語は足し算でなく、同じ説明の中で中身を言う語として入れた |
| 2026-12-13 | 検索の語の重みを「プロジェクトデザイン論」から「プロジェクトデザイン」へ移した（pjdhiro が判断のページで選んだ。付箋 i20261213030041gaz）。HOME の題の副題から「論」を外し、JSON-LD に用語「プロジェクトデザイン」を一つ目に足した（説明は description と同じ文）。読み物の題の後ろの名（23 ページと雛形）を「 \| プロジェクトデザイン」に、下の HOME へのリンクの字（330 か所）を「プロジェクトデザイン」に、JSON-LD の isPartOf の名（316 ページ）を HOME の名「Project Design - pjdhiro」にした。題から後ろの名を切る正規表現（`linkcard_thumbs.py`・`release-maps.py`・`llms-drafts.mjs`）も新しい名を切る。概論を随時更新中にして検索に出した（noindex を外し、帯と JSON-LD を Published に、llms の読み物の節へ移した）。本文の「プロジェクトデザイン論を作ること」など、論そのものを指す所は変えない |
| 2026-12-13 | 「プロジェクトデザイン論」の語は概論で受けることにした（pjdhiro・付箋 i20261213030041gaz）。概論の題・og・twitter・JSON-LD の名を「プロジェクトデザイン論の入口 — 概論」に（題の後ろは「 \| pjdhiro」。カタカナの語を三回重ねないため）、記事の主題（about）の一つ目に「プロジェクトデザイン論」を置き、HOME の用語「プロジェクトデザイン論」の url を概論にした。題から後ろの名を切る正規表現は「pjdhiro」も切る |
| 2026-12-13 | AI 協働に関心のある人へ届けるために、AI 協働を書いた読み物を三つ検索に出した（pjdhiro が判断のページで選んだ。付箋 i202612130346146r7）。私というアプリを、読めるようにした一年（題に副題「AI と、自分のやり方を言葉にする」を足した）・Vibe to Code と並べて見る、pjdhiro のやり方・Claude から LLM への申し送りを、工事中から随時更新中（ベータ版）にし、noindex を外し、JSON-LD を Published に、題の後ろの名を「 \| プロジェクトデザイン」に、llms の工事中の節から読み物の節へ移した。このサイトについては出さない。Love駆動開発（日英）の説明文（meta・og・JSON-LD の Article・llms）の終わりに、pjdhiro と AI（Claude）の協働で書き、二人の判断の差を集めながら進めている、の一文を足した。狙う語は目安で、順位は追わない |
| 2026-12-13 | HOME を「プロジェクトデザイン」と、よく組み合わされる語の入口にした（pjdhiro が判断のページで選んだ。付箋 i20261213105515gic）。検索の候補（サジェスト）では、続く一般の問いは「とは」だけで、「やり方」「方法」「例」「スキル」は出なかった。題の頭を「プロジェクトデザインとは」にした（副題は今のまま）。description（og・twitter・JSON-LD の用語「プロジェクトデザイン」も同じ文）を、冒頭の問いのあとに定義の形の一文を置き、HOME にもうある流れの図・事例・スキルの読み物を言う文にした。見える画面には部品を足さない（流れの図がもう進め方の答え）。FAQPage の JSON-LD に、とは・どう進めるか・例・スキル・語のほかの使われ方（PDM・大学の科目など。概論を指す）の五つの問いを足し、答えは画面と概論にある中身だけにした。`#seo-content-summary` に同じことを一段足した。「スキル」は pjdhiro が足すと決めた語で、棚の読み物（人間関係のスキルほか）を言う文として入れた |
| 2026-12-13 | AI 協働のやり方の単発の記事の一本め「AI 壁打ちのやり方の一例」を日英で作り、検索に出した（付箋 i202612131122006wb・判断のページ）。語は Google トレンド（日本・過去 12 か月）と検索の候補から並べ、pjdhiro が「ai 壁打ち やり方」を選んだ。上の §3 の表に行を足した。 |
| 2026-12-13 | 「AI 協働のやり方」の記事を束ねるガイドページ（`pd/reader/shelf-ai-collab.html`・英語版）を作り、検索に出すページに足した（§3）。記事 ai-kabeuchi の関連するページから、カテゴリで絞った状態の URL でつないだ |
| 2026-12-14 | Love駆動開発の巻末の節「AI協働の進め方」から、サイト全体に当たる所を独立のページ `pd/reader/ai-collab.html`（英語版も）に分け、検索に出すページに足した（§3。pjdhiro がボタンで選んだ）。ほかのページのリンクを付け替え、ガイドの棚の先頭に置いた |
| 2026-12-14 | ノート集のカテゴリ AI 壁打ちの二本め「AI 壁打ちで自己分析する一例」を日英で作り、検索に出した（付箋 i20261213180400sde・判断のページ）。狙う語は、量の多い語でなく、AI 壁打ちの枠の中の下位の語（「ai 壁打ち 自己分析」）にした（pjdhiro）。 |
| 2026-12-14 | AI 壁打ちの二本のノートの題を、AI 壁打ち＋概念の形にした（付箋 i20261213180400sde・pjdhiro がボタンで選んだ）。「AI 壁打ちで群盲象を評す：一面ずつの論を重ねて、全体の形を見る」と「AI 壁打ちで自己分析：AI の平凡な読みを、自分を読む見本にする」。狙う枠は AI 壁打ちのまま。題・description・og・twitter・JSON-LD・llms・HOME の棚をそろえた。 |
| 2026-12-14 | 調べもののノートの題の頭を、使い道の「AI 壁打ちを調査に使う」にし、群盲象を評すをそのあとに置いた（群盲象を評すは、調査に使うことの中の一つの構え・題の形は pjdhiro が示した）。題・og・twitter・JSON-LD・llms・HOME の棚・ノート集のカード・互いの案内をそろえた。 |
| 2026-12-14 | Love駆動開発（日英）に、現場で効く力を探す人の語を出した（付箋 i20261214055848txu・pjdhiro が判断のページのボタンで選んだ）。Google トレンド（日本・世界、過去 12 か月）では、心理的安全性・傾聴が大きく横ばい、現場力は小さいが伸び、英語は emotional intelligence・active listening・soft skills・psychological safety の順。本文にもうある語（心理的安全性・積極的傾聴・システム思考・自己認識・仕事の未来レポート）を JSON-LD の keywords と `#llm-summary` に出し、description・og・JSON-LD の Article・llms の終わりに WEF の中核スキルとの重なりの一文を足し、章の見出しに「世界経済フォーラム」を入れた。ソフトスキル・ヒューマンスキルは pjdhiro が入れると決め、本文の WEF の人を中心にしたスキルの段に、それと重なる所の多い領域だという一文を足して受けた。現場力・非認知能力は本文に無いので入れていない。 |
| 2026-12-14 | 表の「見える h2（章）」の行を、Love駆動開発と概論とも ○ に直した。12-12 の直し（章題を summary の中の h2 で置く）が日英の公開ページに出ているのを確かめた（Love駆動開発 45・英語版 55・概論 7）。行だけが古いままだった |
| 2026-12-14 | Love駆動開発（日英）に twitter:description を足した（og:description と同じ文）。物差しの行はこれで、変えないと決めた隠した要約のほかは ○ になった |
| 2026-12-14 | ページごとに SEO を済ませた日と版を、台帳 `docs/page-ledger.md`（材料 `docs/page-ledger-seo.tsv`・`scripts/page-ledger.py seo`）に残すことにした。この表は物差しと入口ごとの照らし、台帳はページごとの済んだ日と版 |
| 2026-12-15 | 何をつくるかと、何を観るか（`pd/reader/psyche-effectuation.html`）を、工事中から随時更新中（ベータ版）にして検索に出した（pjdhiro がボタンで選んだ。付箋 i20261214081022ew4）。§3 に行を足した |
| 2026-12-15 | エフェクチュエーションを実際にやるときの、細かな知識を物差しで照らした。題・h1・og・twitter・JSON-LD の名はそろっていた。説明文（meta・og・twitter・JSON-LD・機械向けの要約・llms）を、本文に足した二つの節（原則の外に置かれた動機・予測して計画するやり方へ移るとき）にそろえた。§1・§3 に残っていた前の題を直した |
