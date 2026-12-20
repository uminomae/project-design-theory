# 記号情報処理とは

<!--組み立ての決まり：記号情報処理とはと感情処理とは（symbolic-processing・emotional-processing）は対の概念ページで、構造を似たものにそろえる。どちらも入力から出力までの総論のガイドで、ファサードの関数のような位置付け：各段から各論の概念ページ（モジュール）を呼び出し、各論はここに書かない。二つを包む広い意味の情報処理は、情報処理とは（information-processing）が受け持ち、信号は信号とは（signal）が受け持つ。片方の章立てを変えたら、もう片方も見る（2026-12-20 に、対を情報処理とはから記号情報処理とはへ組み替えた。decisions.md の情報処理とはの行）-->

<div class="reader-lead glow-card" id="sp-gist"><span class="reader-lead__label">ざっくりいうと</span>
<p>このページは、pjdhiro の依頼で Claude がまとめた、感情処理と対になる、記号情報処理の概念ページです。</p>
<p>問い：このサイトでいう記号情報処理とは、何を受けて、何をして、何を渡すことでしょうか。</p>
<p>今のところの答え：記号情報処理は、広い意味の情報処理のうち、言葉・数・図のような記号の面を主に見た側面です。pjdhiro の流れ図では、メッセージを受けて、解読し、解釈し、符号化して、メッセージを渡します。</p>
<p>骨格：一旦の定義と、このサイトの中での意味から始めます。ほかの章は工事中です。</p>
</div>

対になる感情処理と、二つを包む情報処理は、次のページにあります。

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="emotional-processing.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">感情処理とは</span><span class="reader-linkcard__sub">感情処理が、何を受けて、何をして、何を渡すかを、入力から出力まで通して見る。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/emotional-processing.html</span></span>
</a>
<a class="reader-linkcard glow-link" href="information-processing.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">情報処理とは</span><span class="reader-linkcard__sub">信号を受けて、解き、ほかの形に変えて渡す処理を、二つの側面を包んで見る。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/information-processing.html</span></span>
</a>
</div>

<p class="reader-summary__title">概要</p>

<p class="reader-lead"><span class="reader-lead__label">問い</span>このサイトでいう記号情報処理とは、何を受けて、何をして、何を渡すことでしょうか。</p>

<div class="reader-lead"><span class="reader-lead__label">今の答え</span>
<p>記号情報処理は、広い意味の情報処理のうち、言葉・数・図のような記号の面を主に見た側面です。pjdhiro の流れ図では、入力はメッセージで、処理は解読・解釈・符号化で、出力はメッセージです（<a href="#sp-definition">一旦の定義</a>）。</p>
</div>

<!--UML:class 記号情報処理-->
<!--UML:general 情報処理 | 記号の面を主に見た側面-->
<!--UML:attr 主に見る面 | 記号（言葉・数・図）-->
<!--UML:attr 入力 | メッセージ-->
<!--UML:attr 処理 | 解読・解釈・符号化-->
<!--UML:attr 出力 | メッセージ-->

<!--FIGURE:symbolic-processing-definition-->

<details><summary>要点 — 定義・このページの視点・効く条件</summary>

<div class="tablefit cols-2">

| 項目 | 中身 |
|---|---|
| このページの定義 | 広い意味の情報処理のうち、記号（言葉・数・図）の面を主に見た側面。メッセージを受けて、解読・解釈・符号化をして、メッセージを渡す |
| このページの視点 | 入力から出力までの総論として、対の「感情処理とは」と同じ作りで見る |
| 対になるもの | 心の情報を主に見た感情処理（「[感情処理とは](emotional-processing.html)」）。二つは並んで動く |
| 効く条件 | 🚧 工事中 |

</div>

</details>

## 記号情報処理は、これまでどう言われてきたか

<!--CP:sayings-->
<!--OPEN-->

🚧 工事中

## 記号情報処理という語は、どこから来たか

<!--CP:origin-->
<!--OPEN-->

🚧 工事中

## なぜ、記号情報処理という語が切り出されたのか

<!--CP:why-cut-out-->
<!--OPEN-->

🚧 工事中

## 記号情報処理の陰に隠れる細かな事柄

<!--CP:shadow-details-->
<!--OPEN-->

🚧 工事中

## 記号情報処理を、一旦どう定義するか：入力から出力まで

<!--CP:definition-->
<!--OPEN-->

<a id="sp-definition"></a>このページは、記号情報処理を、一旦次のように置きます。

**記号情報処理は、広い意味の情報処理のうち、言葉・数・図のような記号の面を主に見た側面です。**

このサイトでは、記号を、視覚や聴覚の情報を伝える信号を、脳が記号として解釈したもの、というイメージで見ます（「[信号とは](signal.html#sg-definition)」）。<!--出どころ:発言 2026-12-20-->

広い意味の情報処理は、身体の中を流れる信号の処理です（「[情報処理とは](information-processing.html#ip-definition)」）。そこには、記号情報処理と感情処理の二つの側面があります。二つを大まかな枠として扱うことは、「[情報処理とは](information-processing.html#ip-definition)」にあります。

入力から出力までの流れは、pjdhiro が作った流れ図の左の列にあります。入力はメッセージです。処理の段には、解読・解釈・符号化が縦に並びます。出力はメッセージです。図とその読み方は、概念ページ「[感情処理とは](emotional-processing.html#ep-flow)」の節「情報処理と、並んで動く」にあります。図の左の列の名は「Information Processing」で、このページの記号情報処理に当たります。図の語は、描かれたときのままにしています。

🚧 各段の各論のページは工事中

## 創造の5段階にあてはめると

<!--CP:five-stages-->
<!--OPEN-->

🚧 工事中

## このサイトの中で、記号情報処理は何を指すか

<!--CP:in-this-site-->
<!--OPEN-->

<a id="sp-site"></a>pjdhiro は、プロジェクトのコミュニケーションを、言葉や情報の側面と、感情の側面に分けて見ています。言葉や記号で情報を伝え、理解することは、情報科学を中心に、論理学や社会学でも詳しく扱われてきた、と pjdhiro は見ています。<!--出どころ:発言 2026-12-17-->その見方は、「[感情処理とは](emotional-processing.html#ep-why)」の「なぜ、感情処理という語が切り出されたのか」にあります。このページの記号情報処理は、その言葉や情報の側面に当たります。

二つは、並んで動き、互いに頼り合っています。対になる感情処理は「[感情処理とは](emotional-processing.html)」が受け持ちます。

記号情報処理に何度も現れる型は、読み物「[情報処理のデザインパターン](information-processing-patterns.html)」で並べます。

<!--UML:assoc 感情処理 | 並んで動き、互いに頼り合う-->
<!--UML:assoc 情報処理のデザインパターン | 型を並べる-->

🚧 ほかは工事中

## 発達の段階によって、どう受け取られうるか

<!--CP:stage-reception-->
<!--OPEN-->

🚧 工事中

## 保持論点

<!--CP:open-questions-->
<!--OPEN-->

- 思考とはを、記号情報処理の大きな括りに入れられるのか。
- 記号情報処理と感情処理は、どこで分けられ、どこで分けられないのか。

## このページの作り方

<!--CP:how-made-->

🚧 工事中

## 出典

<!--CP:sources-->

🚧 工事中
