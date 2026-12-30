# プロジェクトデザインのテスト駆動開発の目次

<!-- 工事中（2026-12-29）。目次（ファサード）。自分では論じず、行き先だけを持つ。中身は test-driven-development（クラス）・project-tdd（アダプタ）・naive-tdd（やり方）が持つ。章へのリンクは reader-branch で一段下げ、上にページの題を出す -->

<div class="reader-lead glow-card" id="tdg-gist"><span class="reader-lead__label">ざっくりいうと</span>
<p>このページは、pjdhiro の依頼で Claude が、テスト駆動開発を扱うページを並べ、どこから読むかを案内しています。</p>
<p>骨格：語の意味、このサイトの言葉とのつながり、やってみるための手順と例、使っているページの順に進みます。</p>
</div>

<p class="reader-summary__title">概要</p>

<p class="reader-lead"><span class="reader-lead__label">問い</span>どうなれば出来上がりかを、作る前には書けないものがあります。そういうものを、確かめながら作りたいとき、どのページから読めばよいのでしょうか。</p>

## 語を知る

<!--OPEN-->

- 言葉の意味と、種類を知りたい：[テスト駆動開発とは](test-driven-development.html)（工事中）。語の来歴と、そこでいうテストの中身、三つの種類を解説しています。

## このサイトの言葉につなぐ

<!--OPEN-->

- 正解を先に書けないものも、テスト駆動開発と呼べるのかを知りたい：[テスト駆動開発を、「素朴なテスト駆動開発」につなぐ](project-tdd.html)（工事中）。人の判断がテストになる進め方に名前を付け、弱い所も書いています。

## やってみる

<!--OPEN-->

- どう進めるのかを知りたい：[「素朴なテスト駆動開発」のやり方](naive-tdd.html)（工事中）。一つ決め、見て確かめ、次を決める、三つの手順です。

<div class="reader-branch"><b>「素朴なテスト駆動開発」のやり方</b><a href="naive-tdd.html#ntd-case">事例 — 「推敲」の故事を、手順でたどる</a><span>詩の一字を決めかねた話を、三つの手順に当てる</span></div>

- LLM に作ってもらいながら確かめたい：「テスト駆動開発とは」の中の章に、手順があります。

<div class="reader-branch"><b>テスト駆動開発とは</b><a href="test-driven-development.html#tdd-howto">やり方</a><span>LLM との対話で作るときの手順</span></div>

## 「進め方・手法」を使うページ

<!--OPEN-->

- 込み入ったものの入口を作る：[プロジェクトのデザインパターン：ファサード](project-pattern-facade.html)（工事中）。

<div class="reader-branch"><b>プロジェクトのデザインパターン：ファサード</b><a href="project-pattern-facade.html#ppf-tdd">一つずつ確かめながら進める</a><span>六つの手順を、「素朴なテスト駆動開発」で進めるとき</span></div>

- 「進め方」そのものを作り、作り直す：[プロジェクトデザインフローの作り方](asis-tobe-loops.html)。
- 作り方の全体を見る：[プロジェクトデザインの方法の目次](design-rules.html)（工事中）。
