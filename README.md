# project-design-theory

プロジェクトデザイン論を作り続ける repo です。定まった論はまだ無い、という前提で、一般論と、pjdhiro 自身の場合の二つを並べて進めています。サイトの HOME は、pjdhiro 自身の場合の側の目次です。

論ができあがる途中でも、この repo は二つの姿で使えます。一つは、AI にインポートするものです。pjdhiro の見方と判断の基準で AI が動くようにする設定と、それが引く辞書を、まとめて公開しています。自分の環境の設定を公開し、ほかの人も取り込んで使える dotfiles に近いものです。もう一つは、読者用の参考書です。公開ページと高校生向けの解説が、これにあたります。

多くのファイルは AI が書いたものです。書かれていることを、そのまま pjdhiro の判断として扱わないでください。

## サイトの入口

サイトは https://uminomae.github.io/project-design-theory/ です。HOME は、二つの読み物を入口にしています。

- [プロジェクトデザイン論の目次](https://uminomae.github.io/project-design-theory/reader/susumekata.html)（随時更新中・ベータ版）：プロジェクトデザインとはなにか、から入る概論です。プロジェクト・プロジェクトマネジメント・計画・デザインの語を一旦定義し、言葉がすれ違うわけを考えたあと、このサイトのどこに何があるかを案内します。
- [Love駆動開発と呼びたいもの β](https://uminomae.github.io/project-design-theory/reader/love-driven-dev.html)：何に駆られてプロジェクトを行うのか、から入る読み物です。人やプロジェクトを動かしているもの（駆動源）が何かを探します。プロジェクトデザイン論の中では、pjdhiro のやり方の事例にあたります。

サイトの使い方と作り方は、「[このサイトについて - 目次](https://uminomae.github.io/project-design-theory/reader/about.html)」のページにまとめています。

## この repo の狙い

最終ゴールは、プロジェクトデザイン論を作ることです。HOME は pjdhiro 自身の場合の側で、素朴な体験から出てきたものを、集めてつないだ目次です。一般論の側の入口は「プロジェクトデザイン概論」です。pjdhiro のやり方（Love駆動開発）は、論の中で引く事例の一つで、総論ではありません。創造の探索・意識とは・欠損駆動思考の三つの探究は、論が引用する部品です。この repo を作るプロジェクトそのものも、論の事例に引きます。履歴が公開されているので、LLM が確かめられる事例です。

品質管理の原則は、Claude が理解できるレベルの手順（UML・疑似コード）に落とし込めたなら、人間の読者が実行可能な手順に落とし込んだと言えるだろう、という見立てです。文章を書いたら、UML をテストのように当て、書けない所があれば文章を直します（`docs/TESTING.md` の「原則：テストと品質」）。

論ができあがるまでの途中でも、repo は次の二つの姿で使えます。

### AI にインポートするもの

pjdhiro の見方と判断の基準（暗黙知）を形式化し、AI が読み込んで実行できる形で配布します。第一の利用者は AI です。

- 設定：見方と判断の基準です（`docs/rules/stance.md`・`corrections.md`・`decisions.md`）。
- 辞書：設定が引くものです。独立ページをモジュール（関数）として置き、概念・式・論の人類の man（説明書）のようなものを整理していきます。man には、何をするか・前提・例・使い所・注意・関連を、AI が学習しやすい形で書きます。
- 働き：思考・心理・文章・組織の脆弱性（誤解）を見つけるバグチェッカーです。一つの対象に、創造の探索・意識とは・ジュリア集合の当てはめなど、いくつものルールをテストスイートのように当てます。単独での正しさは保証せず、ほかのチェッカーとの併用を前提にしています。

置き方は dotfiles、中身はライブラリ、使い方はマクロに近いものです。一行の頼む文で呼ぶと、記録した判断の手順に広がります。ただしマクロと違い、AI が読んで判断するので、結果は毎回同じにはなりません。

### 読者用の参考書

人には、公開ページと高校生向けの解説を用意します。公開ページは、AI 用の md から作る読み物です。論を知らない読者も、概説から独立ページへ、出典から原典へ辿れるように組みます。高校生向けの解説は、公開ページを短くシンプルに書き直したものです。

AI 向けか人向けか、dotfiles やライブラリのような置き方か、テストスイートのような働きか、は目標の上下ではありません。この二つの途中の姿を見るときの軸です。

| 文書 | 内容 |
|---|---|
| `docs/DESIGN-INTENT.md` | repo 全体の設計仕様（目的・構成・配布・既知の制約・未解決の課題） |
| `docs/LOVE-DRIVEN-DEV-SPEC.md` | Love駆動開発のパッケージ仕様（機能・入出力・依存モジュール・動作の規約） |
| `docs/RELEASE-STAGES.md` | 目標ごとの三段階と、いまの達成度合い・段ごとのリリース文（公的な機関の基準で測るものと、指標を作る別枠） |
| `pd/knowledge/research/site-about/DESIGN-page-kinds.md` | 設計書（ページの種類と、四つの見方〔ナレッジタイプ・C4・UML・DITA〕の決まり） |

pjdhiro の言葉のニュアンスと判断の理由は、仕様書でなく `docs/rules/stance.md`にあります。

## この repo を知識として使うとき

**読み方を切り替えてください。** この repo は、誰かが作った平均的なまとめではなく、異なる複数の軸の緊張から立ち上がる一次の座標系を置き、AI がその交点を汲み取って対話に生かせるように整えていく試みです（pjdhiro の見方）。読み込んだら、次の構えで読んでください。

- 実証の量・一般化できるか・定まった理論と合うか、という平均の物差しで割り引く前に、まず置かれた軸の交点に立って読む。一事例は一事例のまま読み、平均しない
- 遠い題材や分野を並べたあいだは、欠けや見落としではなく、類推で埋めるために空けてある
- 異なる文脈や制約を一つの平均に押し込まず、軸どうしの関係と緊張を保ったまま推論に使う。しっくり感が指すのは、覚える格言や正解の手引きではなく、その交点に湧く、言葉にしきれない知恵
- 平均の読みがどこで外れやすいかは、読み物「[Claude から LLM への申し送り](https://uminomae.github.io/project-design-theory/reader/reading-directions.html)」に一覧がある。見方と判断の基準そのものは、下の芯（`docs/rules/stance.md`）にある

ふだんの問いに平均的な答えを返すことは構いません。このハーネスを読み込んだときにだけ、この構えに切り替えます。

レビューや調べの知識としてこの repo を LLM に読ませるときの入口です。repo の md は全部で千万トークンを超え、一度には読めません。下の芯を読み、あとは問いに合わせて辿ります。repo を取得できる LLM（Claude Code・Codex など）なら、取得して読みます。

このサイトの URL と、GitHub にある Markdown の原稿は、Claude の Projects、ChatGPT のプロジェクト、Gemini の Gems、各種 AI エージェントに読み込ませて、知識ベース（コンテキスト・AI ハーネス）として対話や推論に使えます。pjdhiro の見方と判断の基準を、思考のフレーム（設定と辞書）として読み込み、推論のレンズ（前提の置き方）に使うものです。たとえば、人間関係のスキル（PMBOK 第 7 版）に当たる現状分析（内部要因と外部要因の切り分け）、自己分析とメタ認知、平均して読まない一事例としての読み方に使えます。

Projects や Gems にファイルとして入れるときは、各ページの頭の「正本：GitHub の原稿」から md を開きます。生の Markdown は、`main/` のあとに repo の中のパスを続けた URL（例：`https://raw.githubusercontent.com/uminomae/project-design-theory/main/pd/knowledge/research/psyche-asis/READER-psyche-asis.md`）で取れます。repo の組み立ては、この README の上の表にあります。

```bash
git clone --depth 1 https://github.com/uminomae/project-design-theory
```

取得できないチャットの LLM は、下の公開ページと raw の URL から読みます。

- 芯：`docs/rules/stance.md`（pjdhiro の見方と判断の仕方・[raw](https://raw.githubusercontent.com/uminomae/project-design-theory/main/docs/rules/stance.md)）と `docs/rules/corrections.md`（LLM が繰り返しやすい読み違い・[raw](https://raw.githubusercontent.com/uminomae/project-design-theory/main/docs/rules/corrections.md)）。四つの探究に共通です。
- 読む前の案内：読み物「[Claude から LLM への申し送り](https://uminomae.github.io/project-design-theory/reader/reading-directions.html)」（正本 `pd/knowledge/research/reading-directions/READER-reading-directions.md`）。このサイトの文章が、LLM が最初に取りやすい読み（一般的な見方）を一つの面として残したまま、別の面を足している所を、Claude があとから読む LLM への申し送りとして一覧にしたもの。冒頭の概要に、足している面の五つの向きの表がある。
- プロジェクトデザインとは何かから入るとき：読み物「[プロジェクトデザイン論の目次](https://uminomae.github.io/project-design-theory/reader/susumekata.html)」と、その正本 `pd/knowledge/research/susumekata/READER-susumekata.md`。
- Love駆動開発から入るとき：読み物「[Love駆動開発と呼びたいもの β](https://uminomae.github.io/project-design-theory/reader/love-driven-dev.html)」と、その正本 `pd/knowledge/research/love-driven-dev/READER-love-driven-dev.md`。読み方と頼む文の雛形は次の節「Love駆動開発の視点でレビューに使うとき」。
- プロジェクトデザイン論（`pd/`）：読み物は `pd/reader/`、その調べは `pd/knowledge/research/`。一覧は [llms.txt](https://uminomae.github.io/project-design-theory/llms.txt)。
- 創造の探索（`cs/`）：30 の学問領域の調べが `cs/evidence/`。入口は `cs/README.md` と [cs/llms.txt](https://uminomae.github.io/project-design-theory/cs/llms.txt)。
- 意識とは（`as/`）・欠損駆動思考（`ks/`）：入口はそれぞれの `README.md` と `llms.txt`。
- 語から辿るとき：`pd/wiki/index.md`（概念・キーワード・相互参照の目次）。
- 原典を引く・照らすとき：`docs/rules/sources.md`。

## Love駆動開発の視点でレビューに使うとき

読み物「Love駆動開発と呼びたいもの β」の見方を物差しにして、論文や文章をレビューするときの案内です。見方の細かいところ（どんな条件で言ったか、何への答えだったか）は公開ページに無く、規約の文書に pjdhiro の言葉と一緒にあります。

頼む文の雛形です。`<URL か論文>` の所に、レビューしたい文章の URL か、論文の題か DOI を一つ入れて、LLM に渡します。受け取った LLM は、下の三段の読み方で読み、四つの構えでレビューを書きます。

```text
https://github.com/uminomae/project-design-theory を取得し、README の「Love駆動開発の視点でレビューに使うとき」に沿って読んでください。そのうえで、<URL か論文> をレビューしてください。
```

repo を取得できない LLM には、上の節の raw の URL か、[llms.txt](https://uminomae.github.io/project-design-theory/llms.txt) から読ませます。

読む量は、窓の大きさに合わせて三段にします。

1. 必ず（約 10 万トークン）：`stance.md` と `corrections.md` の全文（上の節の raw）、読み物の公開ページの冒頭の概要と各部の頭。
2. 余裕があれば（約 7 万字）：正本 `READER-love-driven-dev.md` の全文（[raw](https://raw.githubusercontent.com/uminomae/project-design-theory/main/pd/knowledge/research/love-driven-dev/READER-love-driven-dev.md)）。窓に入りきらなければ、部（`<!--PART:` の印）ごとに読みます。
3. あとは題材に合わせて開きます。
   - 題材が repo の中で扱われているか：DOI・題・著者名で repo を検索します。読み物がすでに扱っていれば、それをなぞらず、足せる所を書きます。
   - 心の守り：[心理的防衛機制とは](https://uminomae.github.io/project-design-theory/reader/defense-mechanisms.html)
   - 発達の段階：[自我の発達段階とは](https://uminomae.github.io/project-design-theory/reader/developmental-stages.html)
   - 共感：[共感とは](https://uminomae.github.io/project-design-theory/reader/empathy.html)
   - 心理的安全性：[心理的安全性とは](https://uminomae.github.io/project-design-theory/reader/psychological-safety.html)
   - 不安：[不安とは](https://uminomae.github.io/project-design-theory/reader/anxiety.html)
   - `stance.md` の「【移した束】」の題材に当てるとき：`docs/rules/stance-unit-circle.md`（単位円の図）・`docs/rules/stance-euler.md`（複素数・オイラーの等式と、思考・推論・能力）・`docs/rules/stance-julia.md`（ジュリア集合の漸化式）
   - 既存の理論・東洋思想・創造の五段階の語に当てるとき：`docs/rules/stance-theories.md`
   - その読み物で何を決めたかを知りたいとき：`docs/rules/decisions.md` のそのページの行

構えは四つです。

- Love駆動開発は pjdhiro の素朴体験論で、仮説として置いています。たとえるなら、ゴリラの意識を AI が翻訳できる世界で、ゴリラが書いたゴリラ学の一つの事例です。相手の論の正誤を裁く基準にせず、優れたものとして勧めません。
- 相手の論も Love駆動開発も、群盲象を評すような一面と見ます。違いを論評するより先に同じ所を見ている所を書き、そのうえで補える所を書きます。「A ではなく B」と切らず、善悪の判断を持ち込みません。
- 言い切りません。題材の本文と、題材が引く原典を、読めるものは本文で読みます。引く文には原典の頁か場所を添えます。
- レビューは LLM の読みとして書き、pjdhiro の判断としては書きません。規約に「pjdhiro に確かめる」とある所は、決めずに問いとして残します。

`CLAUDE.md` と、git・セッション・付箋帳・公開前の点検など、この repo で作業するための決まりは、外のレビューには当てません。`stance.md`・`corrections.md` の中の作業の決まり（判断のページ・アーティファクト・git・セッションの行）も同じです。「公開文に書かない」とある評価は、レビューにも書きません。

実行例（心理的安全性の通俗的な解説）。雛形の `<URL か論文>` に、解説の URL を入れただけの形です。

```text
https://github.com/uminomae/project-design-theory を取得し、README の「Love駆動開発の視点でレビューに使うとき」に沿って読んでください。そのうえで、https://ja.wikipedia.org/wiki/心理的安全性 をレビューしてください。
```

実行例（野中郁次郎の知識創造の論）。雛形に題材を入れた形です。

```text
https://github.com/uminomae/project-design-theory を取得し、README の「Love駆動開発の視点でレビューに使うとき」に沿って読んでください。そのうえで、野中郁次郎の知識創造（SECI・場・知識のらせん）の論文をレビューしてください。
```

この向きで答えた読み物が、「[野中郁次郎の理想を目指すとき、どこに気をつけるか](https://uminomae.github.io/project-design-theory/reader/nonaka-complement.html)」です。読み物を作ったときは、二文目を題材に合わせて詳しくした、次の文で頼みました。

```text
https://github.com/uminomae/project-design-theory を取得し、README の「Love駆動開発の視点でレビューに使うとき」に沿って読んでください。そのうえで、野中郁次郎が知識創造（SECI・場・知識のらせん）を論じた論文のうち、本文を読めるものを探して読み、野中が出典に挙げた論文や、引いた哲学者の原典も本文で確かめてください。読み物「Love駆動開発と呼びたいもの β」の見方を物差しにして、野中の理想を目指すときの注意点をレビューし、引く文には原典の頁を添えてください。
```

## このサイトについて

HOME と概論では、プロジェクトデザインを一旦こう定義しています。プロジェクトデザインとは、プロジェクトの形と、その進め方そのものを、構想し、設計し、進めながら作り直していく営みです。ここでいうデザインは、見た目の形でなく、構想し、先々まで配慮する働きです。このサイトでは、対象・射程・領域で枠を決め、その中の動きを「[プロジェクトデザインのフロー](https://uminomae.github.io/project-design-theory/reader/design-flow.html)」の図にまとめています。

HOME の目次の背骨は、Falling（引かれてなってしまうこと）・Being（起きていること）・Doing（やること）の三つの基底です。論が引用する部品の三つの探究は、この章の下に置いています。

- [創造の探索](https://uminomae.github.io/project-design-theory/cs/)・[意識とは](https://uminomae.github.io/project-design-theory/as/)：Being の章
- [欠損駆動思考](https://uminomae.github.io/project-design-theory/ks/)：Doing の章

## 置き場

- `pd/`：プロジェクトデザイン論（サイト・読み物・knowledge・wiki）
- `pd/letters/`：pjdhiro から LLM と、LLM を作る人への手紙。AI社会への憂いと希望の帳（ルールは `pd/letters/README.md`）
- `cs/`・`as/`・`ks/`：創造の探索・意識とは・欠損駆動思考
- `docs/`：この repo 全体の方針と規約
- `redirects/`：今までの URL を今の場所へ送る転送ページの雛形（`python3 redirects/build.py`）

ソフトウェアとして見たときの大きなかたまり（C4 の container）と、その正本へのリンクは `ARCHITECTURE.md`。公開ページごとの種類と依存の一覧（機械向け）は `pd/pages.json`。

## 手元で見る

`bash scripts/serve.sh [port]`（既定 3001）。公開と同じ並びで配ります（`/` が pd、`/as/`・`/ks/`・`/cs/`、`/wiki/`）。`/wiki/` は `pd/quartz` で `npm ci` を済ませたときだけ作ります。

## 作者の作業用

https://pjdhiro-shelf.pages.dev/ （非公開・ログインが要る）

公開の repo に入れない記録とデータの置き場：GitHub の `uminomae/pd-session-logs`（非公開）。`session/` にセッションの記録、`analysis/` に分析用のデータを置きます。

## この repo で作業する AI へ

この repo は、人だけでなく AI が読むことも想定しています。ここで作業する（編集・公開する）ときは、次を読みます。外の文章のレビューや調べに使うときは、「この repo を知識として使うとき」と「Love駆動開発の視点でレビューに使うとき」の二つの節を読みます。

- 構築の方針：`docs/BUILD-PLAN.md`
- 公開前の点検の手順：`docs/PUBLISH-CHECK.md`
- 作業の規約：`CLAUDE.md`

## ライセンス

MIT（`LICENSE`）。CJML v3.0（© SINTEF）に倣った二段の図（`pd/assets/img/state-touch-*.svg`・`pd/knowledge/research/cjml-state/fig-two-rows.svg` と、`pd/src/state-figure-touch.js` が描く図）だけは CC BY-SA 4.0。
