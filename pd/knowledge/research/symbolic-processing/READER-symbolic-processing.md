# 記号情報処理とは

<!--組み立ての決まり：記号情報処理とはと感情処理とは（symbolic-processing・emotional-processing）は対の概念ページで、構造を似たものにそろえる。どちらも入力から出力までの総論のガイドで、ファサードの関数のような位置付け：各段から各論の概念ページ（モジュール）を呼び出し、各論はここに書かない。二つを包む広い意味の情報処理は、情報処理とは（information-processing）が受け持ち、信号は信号とは（signal）が受け持つ。片方の章立てを変えたら、もう片方も見る（2026-12-20 に、対を情報処理とはから記号情報処理とはへ組み替えた。decisions.md の情報処理とはの行）-->

<div class="reader-lead glow-card" id="sp-gist"><span class="reader-lead__label">ざっくりいうと</span>
<p>このページは、pjdhiro の依頼で Claude が、感情処理と対になる「記号情報処理」という概念を解説しています。</p>
<p>問い：このサイトでいう記号情報処理とは、何を受けて、何をして、何を渡すことでしょうか。</p>
<p>今のところの答え：言葉・数・図のような記号の面を主に見た情報処理で、メッセージを受けて、解読し、解釈し、符号化して、メッセージを渡します。</p>
<p>骨格：一旦の定義と、このサイトの中での意味から始めます。</p>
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
<!--UML:op 解読する | メッセージの記号を読み解く-->
<!--UML:op 解釈する | 読み解いた記号の意味を受け取る-->
<!--UML:op 符号化する | 伝えることを、メッセージの記号にする-->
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

## 記号情報処理を、一旦どう定義するか：入力から出力まで

<!--CP:definition-->
<!--OPEN-->

<a id="sp-definition"></a>このページは、記号情報処理を、一旦次のように置きます。

**記号情報処理は、広い意味の情報処理のうち、言葉・数・図のような記号の面を主に見た側面です。**

このサイトでは、pjdhiro の見方に沿って、記号を、視覚や聴覚の情報を伝える信号を、脳が記号として解釈したもの、というイメージで見ます（「[信号とは](signal.html#sg-definition)」）。<!--出どころ:発言 2026-12-20-->

広い意味の情報処理は、身体の中を流れる信号の処理です（「[情報処理とは](information-processing.html#ip-definition)」）。そこには、記号情報処理と感情処理の二つの側面があります。二つを大まかな枠として扱うことは、「[情報処理とは](information-processing.html#ip-definition)」にあります。

入力から出力までの流れは、pjdhiro が作った流れ図の左の列にあります。入力はメッセージです。処理の段には、解読・解釈・符号化が縦に並びます。出力はメッセージです。図とその読み方は、概念ページ「[感情処理とは](emotional-processing.html#ep-flow)」の節「記号情報処理と、並んで動く」にあります。図の左の列が、このページの記号情報処理です。

🚧 各段の各論のページは工事中

## 記号情報処理は、これまでどう言われてきたか

<!--CP:sayings-->
<!--OPEN-->

<a id="sp-sayings"></a>記号を処理することは、分野ごとに違う所を見て論じられてきました。ここでは、計算機と人の知能の研究、認知科学、放送の研究の三つを見ます。

**計算機と人の知能の研究：記号の並びを作り、変える系。** アレン・ニューウェルとハーバート・サイモンは、1976 年の論文で、物理記号系を定めました。記号は、物理の上の決まった形で、並んで記号の構造を作ります。系は、記号の構造を作り、変え、写し、壊す過程を持ちます。二人は、この系を、人の記号の系に限らないものとして置きました。そのうえで、人の記号的なふるまいは、人がこの系の性質を持つから生じる、という仮説を立てました。

**認知科学：形だけの操作に、意味はどこから来るか。** スティーヴァン・ハルナッドは、1990 年の論文で、記号の系を、任意の物理の印を、意味でなく形に基づく規則で操作するもの、と整理しました。そして、その印の意味が、読む人の頭の中の意味に頼らずに、どうすれば系の中に備わるのかを問いました。中国語だけの辞書から中国語を学ぼうとすることに似ている、とたとえています。答えの候補として、記号を、感覚から得た、記号でない表象に根づかせることを挙げました。

**放送の研究：符号化と解読は、そろうとは限らない。** スチュアート・ホールは、1973 年の論文で、テレビの伝え合いを、作り手の符号化と、受け手の解読の二つの時点で見ました。符号化と解読の符号は、完全に対称とは限りません。どのくらい理解し、どのくらい誤解するかは、その対称さの度合いによる、とホールは書いています。受け手が解読する立場を、ホールは四つ挙げています。支配的な符号、放送の専門家の符号、支配的な定義を認めながら自分の場の例外を交ぜる「交渉された」符号、別の枠で読み替える対抗の符号です。

<!--UML:genset 分野ごとの言い方 | 計算機と人の知能の研究・認知科学・放送の研究・このサイトの一旦の定義 | このサイトの一旦の定義-->

このサイトの一旦の定義の「解読・解釈・符号化」は、ホールの符号化と解読に語が近いものです。ホールが見たのは、作り手と受け手という別の人どうしのあいだです。このサイトの定義は、一人が受けて渡すまでを見ています。ハルナッドが問うた、記号と感覚のつながりは、このサイトでは、脳が視覚や聴覚の信号を記号として解釈する、というイメージで置いています。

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

## やり方

<!--OPEN-->

- **解読する**：メッセージの記号を読み解く。
- **解釈する**：読み解いた記号の意味を受け取る。
- **符号化する**：伝えることを、メッセージの記号にする。

どの順で何をするかは、🚧 工事中です。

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

「これまでどう言われてきたか」の章の出典です。訳は Claude です。

- Newell, A., & Simon, H. A. (1976). [Computer science as empirical inquiry: Symbols and search](https://doi.org/10.1145/360018.360022). *Communications of the ACM* 19(3), 113–126.（出版社の PDF の写しで本文照合済。物理記号系の定めと、人の記号の系に限らないことは p.116、人の記号的なふるまいの仮説は p.119）
- Harnad, S. (1990). [The symbol grounding problem](https://doi.org/10.1016/0167-2789%2890%2990087-6). *Physica D* 42, 335–346.（[arXiv の著者の稿](https://arxiv.org/html/cs/9906002)で本文照合済。頁の番号の無い版。中国語の辞書のたとえと答えの候補は要旨、記号の系の整理は「What is a symbol system?」の節）
- Hall, S. (1973). [Encoding and decoding in the television discourse](https://epapers.bham.ac.uk/2962/). Centre for Contemporary Cultural Studies, University of Birmingham.（バーミンガム大学の機関リポジトリの PDF で本文照合済。符号の対称さと理解・誤解は p.4、四つの立場は pp.16–18）

🚧 ほかの章の出典は工事中
