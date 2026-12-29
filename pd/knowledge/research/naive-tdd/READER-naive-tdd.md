# 素朴なテスト駆動開発のやり方

<!-- 工事中（2026-12-29）。reader/naive-tdd.html に組み立てる（noindex）。種類はやり方（proc）。ほかのやり方から呼び出すための、小さなページ。クラス「素朴なテスト駆動開発」は、このページが形にする。ここに書くのは、することと、だれが行うかだけ。定義・そう呼ぶわけ・三つの名前の比べ・弱い所は、アダプタ（project-tdd.html）に置き、ここに写さない。LLM と作るときの手順は test-driven-development.html の章「やり方」に置く。 -->

<div class="reader-lead glow-card" id="ntd-gist"><span class="reader-lead__label">ざっくりいうと</span>
<p>このページは、pjdhiro の依頼で Claude が、素朴なテスト駆動開発ですることと、だれが行うかを書いています。</p>
<p>問い：どうなれば合っているかを先に書けないものは、どう進めて作ればよいのでしょうか。</p>
<p>今のところの答え：一つ決めて、人が見て確かめ、分かったことで次を決めます。</p>
<p>骨格：三つの手順から始め、だれが行うかと、どこで使うかを見ます。</p>
</div>

<p class="reader-summary__title">概要</p>

<p class="reader-lead"><span class="reader-lead__label">問い</span>お知らせの題や、目次の言葉のように、どうなれば合っているかを先に書けないものがあります。何を、どの順ですれば、確かめながら作れるのでしょうか。</p>

<div class="reader-lead"><span class="reader-lead__label">今の答え</span>
<p>始める前に、作る者と、見て判断する者を決めます。作る者が一つ決めるたびに、判断する者が見て、合うか合わないかを答えます。その答えで、同じものを直すか、次の一つへ進むかを決めます。</p>
<p>素朴なテスト駆動開発の定義と、そう呼ぶわけは「<a href="project-tdd.html#ptd-definition">テスト駆動開発を、素朴なテスト駆動開発につなぐ</a>」にあります。</p>
</div>

<!--UML:operations 素朴なテスト駆動開発 | 作る者、判断する者 | このページ-->

<!--FIGURE:naive-tdd-uml-->

## 三つの手順

<!--OPEN-->

<!--UML:flow 決めるものが、まだ残っている-->

<a id="ntd-steps"></a>町内のお知らせに題を付ける場面を、例にします。例は Claude が作りました。始める前に、だれが、何を見て判断するかを、一文で書いておきます。例では「初めて読む人が、自分に関わる知らせかどうかを見る」です。

### 1　一つ決める — 小さく、一つだけ

<!--UML:out 決めたもの一つ-->

作る者が、一つだけ決めます。例なら、題を一つ書きます。本文や絵は、まだ決めません。

確かめる問いは、次の一つです。

- 合わなかったとき、どこを直せばよいかが分かる小ささか。

### 2　見て確かめる — 合うか、合わないか

<!--UML:out 判断する者の答え-->

判断する者が、決めたものを見て、合う・合わない・まだ分からない、のどれかを答えます。わけが言えれば、一言添えます。例なら「だれに向けた知らせか、分からない」です。

確かめる問いは、次の二つです。

- 始める前に決めた人が、見ているか。
- わけを言えないとき、言えないままにしてあるか。無理に作った理由になっていないか。

### 3　分かったことで、次を決める — 直すか、進むか

<!--UML:out 次に決めること-->

合わなければ、同じものを選び直します。合えば、次の一つへ進みます。例なら、題に「犬を飼っている人へ」と足して、もう一度見てもらいます。まだ分からないときは、置いておいて、ほかの一つを先に決めてもかまいません。

確かめる問いは、次の二つです。

- 答えから分かったことを、次に決めることに使っているか。
- 決めるものは、まだ残っているか。無ければ、終わる。

## だれが行うか

<!--OPEN-->

<a id="ntd-who"></a>役は二つです。

<div class="tablefit ks-stack">

| 役 | すること | 入るもの | たとえば |
|---|---|---|---|
| 作る者 | 一つ決める。答えを受けて、次を決める | 知能を持つもの。人でも、AI でもよい | プロジェクトデザイナー、エージェント など |
| 判断する者 | 見て、合うか合わないかを答える | 人 | プロジェクトデザイナー、読者 など |

</div>

判断する者が人なのは、人の判断をテストにするやり方だからです。一人が、二つの役を兼ねることもあります。そのとき起きやすいことは「[弱い所](project-tdd.html#弱い所)」にあります。

読者が判断するときは、使ってみて、迷った所を知らせてもらいます。

## どこで使うか

<!--OPEN-->

<a id="ntd-where"></a>このサイトでは、次の二つのページで使っています。

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="project-pattern-facade.html#ppf-tdd">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">プロジェクトのデザインパターン：ファサード：一つずつ確かめながら進める</span><span class="reader-linkcard__sub">入口の言葉を、一つずつ確かめながら見つけるとき。必ず使うものではありません。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/project-pattern-facade.html#ppf-tdd</span></span>
</a>
<a class="reader-linkcard glow-link" href="test-driven-development.html#tdd-howto">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">テスト駆動開発とは：やり方</span><span class="reader-linkcard__sub">LLM に作ってもらい、人が見て確かめるときの手順です。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/test-driven-development.html#tdd-howto</span></span>
</a>
</div>

## このページについて

<!--OPEN-->

このページの文責は Claude です。作る者を人や AI のような知能を持つものに限ることと、プロジェクトデザイナー・エージェント・読者を例に挙げることは、pjdhiro の見方をもとにしています。<!--出どころ:発言 2026-12-29-->役を二つに分けること、確かめる問い、お知らせの例は、Claude の案です。この手順の効き目を測った記録は、まだありません。
