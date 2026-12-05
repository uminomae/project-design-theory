# Falling とは

正本は `READER-falling.md`。生成は `pd/scripts/build-reader-lp.py`（ひな形 `pd/scripts/reader-falling-template.html`）→ `pd/reader/falling.html`。工事中（noindex・`creativeWorkStatus: Draft`）。

## 起点

Falling（引かれてなってしまうこと）の話は、HOME・概論・Love駆動開発・発達の円のページなどに分かれていて、まとめて案内するページが無かった。関わるページを案内する独立ページとして作った（2026-12-05）。中身は短い導入と、関わるページへのリンクで、論は足していない。

## 言い方の出所

Falling の説明は、次の文から取り、言い換えない。

- HOME の Falling の節：`pd/src/content/site-data.mjs` の `section.falling.body`
- 概論の三つの視点の段：`pd/knowledge/research/susumekata/READER-susumekata.md` の `#三つの視点と二つの順番`

二つの文が変わったら、このページの「今の答え」と「ざっくりいうと」も合わせる。

## 案内しているページ

| 章 | ページ |
|---|---|
| 定義を読む | HOME の Falling の節（`../index.html#direction`）・概論の三つの視点の段（`susumekata.html#三つの視点と二つの順番`） |
| 図で見る | 能動・受動と Falling を、発達の円に置く（試し）（`self-stage-circle.html`）・発達段階とは（`developmental-stages.html`） |
| 駆動源として読む | Love駆動開発と呼びたいもの β（`love-driven-dev.html`）・Love と駆動源を見るページ（`shelf-love.html`） |
| AI に読ませるとき | Claude から LLM への申し送り（`reading-directions.html`） |

`grep -il falling pd/reader/*.html` で出るほかのページ（このサイトについて・科研費の審査区分の地図・英語の版）は、Falling を扱うページでなく、名前に触れているだけなので入れていない。
