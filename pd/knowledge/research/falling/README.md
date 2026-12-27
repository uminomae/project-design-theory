# Falling とは

正本は `READER-falling.md`。生成は `pd/scripts/build-reader-lp.py`（ひな形 `pd/scripts/reader-falling-template.html`）→ `pd/reader/falling.html`。工事中（noindex・`creativeWorkStatus: Draft`）。

## 起点

Falling（引かれてなってしまうこと）の話は、HOME・概論・Love駆動開発・自他と認知の円のページなどに分かれていた。はじめは関わるページを案内する独立ページとして作った（2026-12-05）。同じ日に、ガイドでなく定義と図の部品として扱うと決まり（pjdhiro・判断のページ）、ほかのページへのカード（Love駆動開発・Love と駆動源を見るページ・申し送り）を外した。棚の一項として、HOME の Falling の節の棚の先頭と、Love と駆動源を見るページに置く。

2026-12-07 に、概念ページの様式（`docs/rules/concept-pages.md`・#248）に合わせて作り直した。冒頭は、案内のページの行（`stance.md` 1-4）の例外として、ざっくりいうと・問い・今の答えを置く（pjdhiro 2026-12-07）。

## 言い方の出所

Falling の説明は、次の文から取り、言い換えない。

- HOME の Falling の節：`pd/src/content/site-data.mjs` の `section.falling.body`
- 概論の三つの視点の段：`pd/knowledge/research/susumekata/READER-susumekata.md` の `#三つの視点と二つの順番`（一旦の定義の一文はここから）

二つの文が変わったら、このページの定義の一文と、今の答え・細かな事柄の章も合わせる。ほかに写した所：

- Love駆動開発の冒頭（体験のカードと、なぜ過去とは違うものになろうとするのか、の問いの段）→ なぜ切り出されたのかの章
- 自他と認知の円の図のページ（Falling と Doing の違いの、問いの形のカード・能動と受動の一対の読み）→ 隣の語の章
- `docs/rules/stance-unit-circle.md` の Falling の行（名を Becoming にしない理由・題の「引かれて」と「なってしまう」の受け持ち・私が起こしているようにも思えること）と、`docs/rules/decisions.md` の「Falling の日本語の題」「HOME の三つ目の基底 Falling」の行 → 来歴・隣の語・細かな事柄の章

## 置いているもの

- 概念ページの部品（`pd/knowledge/research/concept-pages/concept-page-format.json`）の順に章を並べ、部品の見出しの直後に `<!--CP:…-->` を置いた。研究の語でないので、「これまでどう言われてきたか」には研究を挙げず、「落ちる」と言うふだんの言い方を国語辞典から並べる（2026-12-26）。選ぶのは、本人がいつの間にかそうなることを言うもの。五段階で見る章は、当てはめを保留にした。
- 段階の受け取られ方の表は `mind-state-words.json` の `falling`（`<!--WORD-TABLE:falling-->`）。
- 図を入れる所は `<!--FIGURE:falling-faces-->`（頼む文は `concept-figures.json`。status は none）。
- 一旦の定義のあとに、それを図で示した「能動・受動と Falling を、自他と認知の円に置く（試し）」（`self-stage-circle.html`）のカードを残し、終わりの「関連」に Love駆動開発のカードを置く。概論・HOME へはこのページから張らず、向こうからこのページへ張る（`stance.md` 1-4）。

`grep -il falling pd/reader/*.html` で出るほかのページ（このサイトについて・科研費の審査区分の地図・英語の版）は、Falling を扱うページでなく、名前に触れているだけなので入れていない。
