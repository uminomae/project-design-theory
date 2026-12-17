# UML とは

<div class="reader-lead glow-card" id="uml-gist"><span class="reader-lead__label">ざっくりいうと</span>
<p>ソフトウェアの設計を人に見せるとき、描く人ごとに記号が違うと、図を読み合えません。UML は、システムを図に描くための、決まった語と記号の組です。</p>
<p>このサイトも、ファイルがどう作られ、どう使われ、ページどうしがどうつながるかを描くのに、UML の要素と印を借りています。その当てはめは「<a href="site-uml.html">UML で見る：ファイルと使われ方</a>」にあります。ここでは、UML という語そのものを見ます。</p>
<p>🚧 まだ部品の多くが工事中のページです。</p>
</div>

<p class="reader-summary__title">概要</p>

<p class="reader-lead"><span class="reader-lead__label">問い</span>UML とは、何を決める、どんな言語なのでしょうか。</p>

<div class="reader-lead"><span class="reader-lead__label">今の答え</span>
<p>Unified Modeling Language の略で、OMG（Object Management Group）が仕様を出している、システムをモデルとして描くための言語です。</p>
<p>仕様は、この言語を三つの部分で決めています。モデルの語とその組み合わせ方（抽象構文）・一つずつの語の意味（意味論）・人が読む記号と図の描き方（記法）です。目的は、ソフトウェアのシステムの分析・設計・実装や、業務の流れを描く道具を、設計する人と開発する人に渡すことです。</p>
</div>

<!--UML:class UML-->
<!--UML:attr 描くもの | システムのモデル-->
<!--UML:attr 三つの部分 | 抽象構文・意味論・記法-->
<!--UML:attr 目的 | 分析・設計・実装の道具-->
<!--UML:general モデルの言語 | システムをモデルとして描く-->
<!--FIGURE:uml-definition-->

<details><summary>要点 — 定義・このページの視点・効く条件</summary>

🚧 工事中

</details>

## UML は、どう言われてきたか

<!--CP:sayings-->
<!--OPEN-->

🚧 工事中

## UML という語は、どこから来たか

<!--CP:origin-->
<!--OPEN-->

<div><p>UML は Unified Modeling Language の略です。仕様は OMG（Object Management Group）が出していて、このサイトが借りているのは 2.5.1 版です（<a href="https://www.omg.org/spec/UML/2.5.1/About-UML">OMG の UML 2.5.1 のページ</a>）。</p><p>仕様の冒頭によると、最初の版（UML 1）は、三つのオブジェクト指向の方法（Booch・OMT・OOSE）から出ました：<span>"The initial versions of UML (UML 1) originated with three leading object-oriented methods (Booch, OMT, and OOSE)"</span>（<a href="https://www.omg.org/spec/UML/2.5.1/PDF">§1（1 頁）</a>）。第 2 版では、抽象構文と意味の定義を精密にし、言語を部品に分け、大きなシステムを描けるようにしました（<a href="https://www.omg.org/spec/UML/2.5.1/PDF">§1（1 頁）</a>）。</p><p>2.5 版では、読みやすくするために仕様を大きく書き直し、それまで別の文書だった基盤の部分（UML Infrastructure）を外して、仕様を一つの文書にしました。メタモデルそのものは、いくつかの例外を除いて 2.4.1 版のままです（<a href="https://www.omg.org/spec/UML/2.5.1/PDF">§6.1（11 頁）</a>）。</p></div>
<!--UML:attr 出どころ | Booch・OMT・OOSE-->
<!--UML:attr 借りる版 | 2.5.1 版-->

## なぜ、UML という語が切り出されたのか

<!--CP:why-cut-out-->
<!--OPEN-->

<div><p>仕様は、UML の主な目的の一つに、図を描く道具どうしでモデルをやり取りできるようにすることを挙げています。道具の間でモデルの中身を意味のある形で交わすには、意味と構文の取り決めが要る、という理由です：<span>"to enable meaningful exchange of model information between tools, agreement on semantics and syntax is required."</span>（<a href="https://www.omg.org/spec/UML/2.5.1/PDF">§1（1 頁）</a>）</p><p>UML 1 が三つの方法から出たことと合わせると、方法ごとに語と記号が分かれていた場が、一つの取り決めを要したのかもしれません。仕様は、それより前の経緯を書いていません。</p></div>
<!--UML:attr 狙い | 道具どうしのモデルの交換-->
<!--UML:constraint 切り出しの経緯を仕様が書いたと読まない-->

## UML の陰に隠れる細かな事柄

<!--CP:shadow-details-->
<!--OPEN-->

<div><div class="tablefit ks-stack"><table><tr><th>部品</th><th>何か</th><th>出典</th></tr><tr><td>抽象構文（メタモデル）</td><td>UML の語と、その属性・関係・組み合わせの決まり。MOF に基づくメタモデルで正式に定める。UML は、自分の一部を使って自分を定義している</td><td><a href="https://www.omg.org/spec/UML/2.5.1/PDF">§1（1 頁）・§6.2（12 頁）</a></td></tr><tr><td>意味（semantics）</td><td>一つずつの語が計算機の上でどう実現されるかを、技術に依らずに説明したもの</td><td><a href="https://www.omg.org/spec/UML/2.5.1/PDF">§1（1 頁）</a></td></tr><tr><td>記法（notation）</td><td>人が読む記号と、それを組み合わせて、システムの面ごとに違う種類の図を描く決まり</td><td><a href="https://www.omg.org/spec/UML/2.5.1/PDF">§1（1 頁）</a></td></tr><tr><td>モデルの要素の三つの区分</td><td>分類子（Classifier）・出来事（Event）・振る舞い（Behavior）。描くシステムの中の一つずつのものについて述べるための区分</td><td><a href="https://www.omg.org/spec/UML/2.5.1/PDF">§6.3.1（12 頁）</a></td></tr><tr><td>プロファイル（Profile）</td><td>元のメタモデルに限った拡張を加えて、特定の環境や分野に合わせる仕組み</td><td><a href="https://www.omg.org/spec/UML/2.5.1/PDF">§12.4.7.1（278 頁）</a></td></tr><tr><td>標準の印（Standard Profile）</td><td>仕様が前もって決めた印（stereotype）の組。たとえば、ファイル（Artifact）に付ける印に «Document»・<wbr>«Executable»・<wbr>«File»・<wbr>«Library»・<wbr>«Script»・<wbr>«Source» がある</td><td><a href="https://www.omg.org/spec/UML/20161101/StandardProfile.xmi">StandardProfile.xmi</a>・<a href="https://www.omg.org/spec/UML/2.5.1/PDF">§22.3 表 22.1（680–682 頁）</a></td></tr><tr><td>適合の五つの型</td><td>道具が仕様に合っているかを見る五つの見方。抽象構文・具象構文・モデルの交換・図の交換・意味</td><td><a href="https://www.omg.org/spec/UML/2.5.1/PDF">§2（3 頁）</a></td></tr></table></div></div>
<!--UML:attr 広げ方 | プロファイルと標準の印-->

## UML を、一旦どう定義するか

<!--CP:definition-->
<!--OPEN-->

<div><p>このサイトでは、UML を、システムをモデルとして描くために、語・意味・記号を決めた共通の言語と一旦定義します。このサイトが借りるのは、その中の、ファイルとその使われ方を描く要素と、標準の印です。</p></div>

## 創造の5段階にあてはめると

<!--CP:five-stages-->
<!--OPEN-->

🚧 工事中

## このサイトの中で、UML は何を描くか

<!--CP:in-this-site-->
<!--OPEN-->

<div><p>このサイトは、論の概念を UML のクラスで描いています。一つの概念が一つのクラスで、概念ページがそれを形にします。あわせて、サイトと repo を、文書を作って公開するシステムと見て、ファイルの関係・使われ方・ページどうしの関係の三つの面も描いています。repo はシステムを作る場所、公開サイトは動いているシステムです。使う人（Actor）は、読み手・LLM・pjdhiro・Claude です。使う要素と印、一枚ずつのページへの当てはめは「<a href="site-uml.html">UML で見る：ファイルと使われ方</a>」にあります。</p></div>
<!--UML:assoc UML で見る | 論の概念と、ファイルと使われ方を描く-->

## 発達の段階によって、どう受け取られうるか

<!--CP:stage-reception-->
<!--OPEN-->

🚧 工事中

## 保持論点

<!--CP:open-questions-->
<!--OPEN-->

🚧 工事中

## このページの作り方

<!--CP:how-made-->

<div><p>仕様の本文は、OMG が出している 2.5.1 版の PDF（OMG Document Number: formal/2017-12-05）を手元に置いて照らしました。頁は、仕様に刷られた番号です。標準の印の組は、機械で読める版（StandardProfile.xmi）でも照らしました。文責は Claude です。</p></div>

## 出典

<!--CP:sources-->

<div><ul><li>Object Management Group. Unified Modeling Language, Version 2.5.1. <a href="https://www.omg.org/spec/UML/2.5.1/About-UML">https://www.omg.org/spec/UML/2.5.1/About-UML</a></li><li>Object Management Group (2017). OMG Unified Modeling Language (OMG UML), Version 2.5.1. OMG Document Number: formal/2017-12-05. <a href="https://www.omg.org/spec/UML/2.5.1/PDF">https://www.omg.org/spec/UML/2.5.1/PDF</a></li><li>Object Management Group. UML StandardProfile（機械で読める版）. <a href="https://www.omg.org/spec/UML/20161101/StandardProfile.xmi">https://www.omg.org/spec/UML/20161101/StandardProfile.xmi</a></li></ul></div>
