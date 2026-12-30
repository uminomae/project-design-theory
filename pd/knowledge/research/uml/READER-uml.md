# UML とは

<div class="reader-lead glow-card" id="uml-gist"><span class="reader-lead__label">ざっくりいうと</span>
<p>このページは、pjdhiro の依頼で Claude が仕様を調べ、OMG が仕様を出している UML という、システムを図に描くための言語を解説しています。</p>
<p>問い：UML とは、何を決める、どんな言語なのでしょうか。</p>
<p>今のところの答え：システムをモデルとして描くために、語と記号の組と、その意味と描き方を決めた言語です。</p>
<p>骨格：一旦の定義を先に置き、言われ方と語の来歴、切り出されたわけと陰に隠れる事柄を見て、五段階、このサイトの中で何を描くか、発達の段階へと進みます。</p>
</div>

このサイトに UML の要素と印を当てた結果は、次のページにあります。

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="site-uml.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">このサイトを、UML につなぐ</span><span class="reader-linkcard__sub">このサイトを論の概念のモデルと読み、UML 2.5.1 の要素と標準の印を公開ページに当てた結果。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/site-uml.html</span></span>
</a>
</div>

<p class="reader-summary__title">概要</p>

<p class="reader-lead"><span class="reader-lead__label">問い</span>UML とは、何を決める、どんな言語なのでしょうか。</p>

<div class="reader-lead"><span class="reader-lead__label">今の答え</span>
<p>Unified Modeling Language の略で、OMG（Object Management Group）が仕様を出している、システムをモデルとして描くための言語です。</p>
<p>仕様は、この言語を三つの部分で決めています。モデルの語とその組み合わせ方（抽象構文）・一つずつの語の意味（意味論）・人が読む記号と図の描き方（記法）です。目的は、ソフトウェアのシステムの分析・設計・実装や、業務の流れを描く道具を、設計する人と開発する人に渡すことです。</p>
</div>

<!--UML:class UML-->
<!--UML:caller プロジェクトデザイン-->
<!--UML:caller サイト-->
<!--UML:wip プロパティ | 名の無い線 1 本-->
<!--UML:wip メソッド | 確認待ち-->
<!--UML:op モデルを描く | システムをモデルとして描く-->
<!--UML:attr 三つの部分 | 抽象構文・意味論・記法-->
<!--UML:attr 目的 | 分析・設計・実装の道具-->
<!--UML:individual モデルの言語 | システムをモデルとして描く言語の一つ-->
<!--UML:assoc 素朴なテスト駆動開発 | 線がルールに合うかを確かめる、テストになる | アダプタ:project-tdd-->
<!--FIGURE:uml-definition-->

<details><summary>要点 — 定義・このページの視点・効く条件</summary>

🚧 工事中

</details>

## UML を、一旦どう定義するか

<!--CP:definition-->
<!--OPEN-->

<div><p>このサイトでは、UML を、システムをモデルとして描くために、語・意味・記号を決めた共通の言語と一旦定義します。このサイトが借りるのは、その中の、論の概念を描くクラス図の要素と、サイトの組み立て（ファイルと使われ方）を描く要素と、標準の印です。</p></div>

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

## UML の陰に隠れる細かな事柄

<!--CP:shadow-details-->
<!--OPEN-->

<div><p>UML の仕様は、次の部品からできています。</p><div class="tablefit ks-stack"><table><tr><th>部品</th><th>何か</th><th>出典</th></tr><tr><td>抽象構文（メタモデル）</td><td>UML の語と、その属性・関係・組み合わせの決まり。MOF に基づくメタモデルで正式に定める。UML は、自分の一部を使って自分を定義している</td><td><a href="https://www.omg.org/spec/UML/2.5.1/PDF">§1（1 頁）・§6.2（12 頁）</a></td></tr><tr><td>意味（semantics）</td><td>一つずつの語が計算機の上でどう実現されるかを、技術に依らずに説明したもの</td><td><a href="https://www.omg.org/spec/UML/2.5.1/PDF">§1（1 頁）</a></td></tr><tr><td>記法（notation）</td><td>人が読む記号と、それを組み合わせて、システムの面ごとに違う種類の図を描く決まり</td><td><a href="https://www.omg.org/spec/UML/2.5.1/PDF">§1（1 頁）</a></td></tr><tr><td>モデルの要素の三つの区分</td><td>分類子（Classifier）・出来事（Event）・振る舞い（Behavior）。描くシステムの中の一つずつのものについて述べるための区分</td><td><a href="https://www.omg.org/spec/UML/2.5.1/PDF">§6.3.1（12 頁）</a></td></tr><tr><td>プロファイル（Profile）</td><td>元のメタモデルに限った拡張を加えて、特定の環境や分野に合わせる仕組み</td><td><a href="https://www.omg.org/spec/UML/2.5.1/PDF">§12.4.7.1（278 頁）</a></td></tr><tr><td>標準の印（Standard Profile）</td><td>仕様が前もって決めた印（stereotype）の組。たとえば、ファイル（Artifact）に付ける印に «Document»・<wbr>«Executable»・<wbr>«File»・<wbr>«Library»・<wbr>«Script»・<wbr>«Source» がある</td><td><a href="https://www.omg.org/spec/UML/20161101/StandardProfile.xmi">StandardProfile.xmi</a>・<a href="https://www.omg.org/spec/UML/2.5.1/PDF">§22.3 表 22.1（680–682 頁）</a></td></tr><tr><td>適合の五つの型</td><td>道具が仕様に合っているかを見る五つの見方。抽象構文・具象構文・モデルの交換・図の交換・意味</td><td><a href="https://www.omg.org/spec/UML/2.5.1/PDF">§2（3 頁）</a></td></tr></table></div><p>要素ごとの定義と、仕様が書く広げ方・標準の印を、下に置きます。</p></div>
<!--UML:attr 広げ方 | プロファイルと標準の印-->

### 要素ごとの定義

<div><p>UML の要素のうち、サイトの組み立てを描くときによく使うものです。定義の文は、仕様の機械で読める正本（UML.xmi）の各要素の説明から引きました。PDF の本文にも同じ文があります。</p><div class="tablefit ks-stack"><table><tr><th>要素</th><th>定義（原文）</th><th>短く</th></tr><tr><td><code>Artifact</code></td><td>An artifact is the specification of a physical piece of information that is used or produced by a software development process, or by deployment and operation of a system. Examples of artifacts include model files, source files, scripts, and binary executable files…（<a href="https://www.omg.org/spec/UML/20161101/UML.xmi">UML.xmi</a>）</td><td>作る過程や動かす中で、使われる・作られる物理的な情報のかたまり。ファイルなど</td></tr><tr><td><code>Manifestation</code></td><td>A manifestation is the concrete physical rendering of one or more model elements by an artifact.（<a href="https://www.omg.org/spec/UML/20161101/UML.xmi">UML.xmi</a>）</td><td>モデルの要素（設計の上の物）を、ファイルとして具体にしたもの</td></tr><tr><td><code>Deployment</code></td><td>A deployment is the allocation of an artifact or artifact instance to a deployment target.（<a href="https://www.omg.org/spec/UML/20161101/UML.xmi">UML.xmi</a>）</td><td>ファイルを置き先に割り当てること</td></tr><tr><td><code>Node</code></td><td>A Node is computational resource upon which artifacts may be deployed for execution.（<a href="https://www.omg.org/spec/UML/20161101/UML.xmi">UML.xmi</a>）</td><td>ファイルを置いて動かす計算の資源</td></tr><tr><td><code>UseCase</code></td><td>A UseCase specifies a set of actions performed by its subjects, which yields an observable result that is of value for one or more Actors or other stakeholders of each subject.（<a href="https://www.omg.org/spec/UML/20161101/UML.xmi">UML.xmi</a>）</td><td>システムがする一連の動きで、使う人に価値のある、見える結果を出すもの</td></tr><tr><td><code>Actor</code></td><td>An Actor specifies a role played by a user or any other system that interacts with the subject.（<a href="https://www.omg.org/spec/UML/20161101/UML.xmi">UML.xmi</a>）</td><td>システムとやり取りする人やほかのシステムの役</td></tr><tr><td><code>Package</code></td><td>A package is used to group elements, and provides a namespace for the grouped elements.（<a href="https://www.omg.org/spec/UML/20161101/UML.xmi">UML.xmi</a>）</td><td>要素を束ね、束ねた要素に名前の空間を与える</td></tr><tr><td><code>Dependency</code></td><td>A Dependency is a Relationship that signifies that a single model Element or a set of model Elements requires other model Elements for their specification or implementation.（<a href="https://www.omg.org/spec/UML/20161101/UML.xmi">UML.xmi</a>）</td><td>ある要素が、定めや作りのために、ほかの要素を要る関係</td></tr><tr><td><code>Usage</code></td><td>A Usage is a Dependency in which the client Element requires the supplier Element (or set of Elements) for its full implementation or operation.（<a href="https://www.omg.org/spec/UML/20161101/UML.xmi">UML.xmi</a>）</td><td>Dependency のうち、動く・働くために相手を要るもの</td></tr><tr><td><code>Abstraction</code></td><td>An Abstraction is a Relationship that relates two Elements or sets of Elements that represent the same concept at different levels of abstraction or from different viewpoints.（<a href="https://www.omg.org/spec/UML/20161101/UML.xmi">UML.xmi</a>）</td><td>同じ概念を、違う抽象の段か違う視点で表す二つを結ぶ関係</td></tr></table></div></div>

### 拡張の考え

<div><p>UML は、プロファイルと印（stereotype）で、特定の場や分野に合わせて広げられます。</p><ul><li>プロファイルは、元のメタモデルに限った拡張を定め、特定の場や分野に合わせるもの：<span>"A profile defines limited extensions to a reference metamodel with the purpose of adapting the metamodel to a specific platform or domain."</span>（<a href="https://www.omg.org/spec/UML/20161101/UML.xmi">UML.xmi</a>）</li><li>印（stereotype）は、既にある語をどう広げてよいかを定め、分野の語や書き方を使えるようにするもの：<span>"A stereotype defines how an existing metaclass may be extended, and enables the use of platform or domain specific terminology or notation in place of, or in addition to, the ones used for the extended metaclass."</span>（<a href="https://www.omg.org/spec/UML/20161101/UML.xmi">UML.xmi</a>）</li><li>仕様は、前もって決めた印の組（Standard Profile）を持ち、対応する道具は、その全部を扱わなければならない：<span>"The Standard Profile specifies a set of predefined standard stereotypes. A conforming tool shall support all of the stereotypes in the Standard Profile."</span>（<a href="https://www.omg.org/spec/UML/2.5.1/PDF">§22.1（679 頁）</a>）</li></ul></div>

### 標準の印

<div><p>Standard Profile が前もって決めている印のうち、ファイルと関係に付くものです。</p><div class="tablefit ks-stack"><table><tr><th>印</th><th>付く語</th><th>定義（原文）</th><th>短く</th></tr><tr><td><code>«File»</code></td><td>Artifact</td><td>A physical file in the context of the system developed.（<a href="https://www.omg.org/spec/UML/2.5.1/PDF">§22.3 表 22.1（680–682 頁）</a>）</td><td>作るシステムの中の、物理的なファイル</td></tr><tr><td><code>«Document»</code></td><td>Artifact</td><td>A human-readable file. Subclass of «File».（<a href="https://www.omg.org/spec/UML/2.5.1/PDF">§22.3 表 22.1（680–682 頁）</a>）</td><td>人が読むファイル</td></tr><tr><td><code>«Script»</code></td><td>Artifact</td><td>A script file that can be interpreted by a computer system. Subclass of «File».（<a href="https://www.omg.org/spec/UML/2.5.1/PDF">§22.3 表 22.1（680–682 頁）</a>）</td><td>計算機が解釈して動かすファイル</td></tr><tr><td><code>«Derive»</code></td><td>Abstraction</td><td>Specifies a derivation relationship among model elements that are usually, but not necessarily, of the same type. A derived dependency specifies that the client may be computed from the supplier. …（<a href="https://www.omg.org/spec/UML/2.5.1/PDF">§22.3 表 22.1（680–682 頁）</a>）</td><td>相手から計算で作れる、という関係。ふつうは同じ型の要素どうしだが、そうでなくてもよい</td></tr><tr><td><code>«Refine»</code></td><td>Abstraction</td><td>Specifies a refinement relationship between model elements at different semantic levels, such as analysis and design. … The mapping may or may not be computable…（<a href="https://www.omg.org/spec/UML/2.5.1/PDF">§22.3 表 22.1（680–682 頁）</a>）</td><td>違う意味の段で書いた要素どうしの関係。計算で作れるとは限らない</td></tr><tr><td><code>«Trace»</code></td><td>Abstraction</td><td>Specifies a trace relationship between model elements or sets of model elements that represent the same concept in different models. … it is rarely computable and is usually informal.（<a href="https://www.omg.org/spec/UML/2.5.1/PDF">§22.3 表 22.1（680–682 頁）</a>）</td><td>同じ概念を別のモデルで表した関係。ふつうは形式ばらない。計算で作れることはまれ</td></tr></table></div><p>Usage に付く標準の印は、次の五つです（<a href="https://www.omg.org/spec/UML/2.5.1/PDF">§22.3 表 22.1（680–682 頁）</a>）。</p><ul><li>«Call»：ある操作が、別の操作を呼ぶ。</li><li>«Send»：ある操作が、信号を送る。</li><li>«Create»：あるクラスが、別のクラスの実例を作る。</li><li>«Instantiate»：あるクラスの操作が、別のクラスの実例を作る。</li><li>«Responsibility»：ある要素が、ほかの要素との関係で負う約束や務め。</li></ul></div>

## 創造の5段階にあてはめると

<!--CP:five-stages-->
<!--OPEN-->

<a id="uml-five"></a>当てはめは、保留にしています。縁になりそうな二つ（向かい合って、どちらも残ったまま、一つを立ち上がらせるもの）を探しましたが、出典の書いている範囲では、決められませんでした。

- 残っている候補は、UML のもとになった三つの方法です。仕様は、最初の版がこの三つから出たと書いています。別々の方法が、どうぶつかり、どうまとまったのかが分かれば、当てられるかもしれません。仕様は、その経緯を書いていません。
- 外した候補は、図を描く人と、図を読む人です。二人のあいだで起きることは、図というもの全部に言えて、UML を立ち上がらせたものとは言いにくいためです。

図の描き方をそろえようとして、うまくまとまらないときの手がかりは、どの描き方が正しいかを決めることのほかに、別々の描き方が、それぞれ何を見えるようにしていたかを、先に並べてみることにもあるのかもしれません。

## このサイトの中で、UML は何を描くか

<!--CP:in-this-site-->
<!--OPEN-->

<div><p>このサイトは、論の概念を UML のクラスで描いています。一つの概念が一つのクラスで、概念ページがそれを形にします。あわせて、サイトと repo を、文書を作って公開するシステムと見て、ファイルの関係・使われ方・ページどうしの関係の三つの面も描いています。repo はシステムを作る場所、公開サイトは動いているシステムです。使う人（Actor）は、読み手・LLM・pjdhiro・Claude です。使う要素と印、一枚ずつのページへの当てはめは「<a href="site-uml.html">このサイトを、UML につなぐ</a>」にあります。</p></div>
<!--UML:assoc このサイトを、UML につなぐ | 論の概念と、ファイルと使われ方を描く-->

## やり方

<!--OPEN-->

- **モデルを描く**：システムをモデルとして描く。

どの順で何をするかは、🚧 工事中です。

## 発達の段階によって、どう受け取られうるか

<!--CP:stage-reception-->
<!--OPEN-->

UMLという語は、心の発達の段階によって、違う向きで受け取られうると推測できます。「UML で描いておいて」という同じ一言が、面倒な決まりの押し付けにも、正しい記法の試験にも、話し合うための下書きの頼みにも聞こえうる、ということです。下の表は、段階ごとの原典の記述と、そこからの推測を一対にしたものです。

<!--WORD-TABLE:uml-->

## 保持論点

<!--CP:open-questions-->
<!--OPEN-->

🚧 工事中

## このページについて

<!--CP:how-made-->

<div><p>仕様の本文は、OMG が出している 2.5.1 版の PDF（OMG Document Number: formal/2017-12-05）を手元に置いて照らしました。頁は、仕様に刷られた番号です。標準の印の組は、機械で読める版（StandardProfile.xmi）でも照らしました。要素ごとの定義・拡張の考え・標準の印は、アダプタ「<a href="site-uml.html">このサイトを、UML につなぐ</a>」から移し、2026-12-18 に PDF の本文で一文ずつ照らし直しました。文責は Claude です。</p></div>

## 出典

<!--CP:sources-->

<div><ul><li>Object Management Group. Unified Modeling Language, Version 2.5.1. <a href="https://www.omg.org/spec/UML/2.5.1/About-UML">https://www.omg.org/spec/UML/2.5.1/About-UML</a></li><li>Object Management Group (2017). OMG Unified Modeling Language (OMG UML), Version 2.5.1. OMG Document Number: formal/2017-12-05. <a href="https://www.omg.org/spec/UML/2.5.1/PDF">https://www.omg.org/spec/UML/2.5.1/PDF</a></li><li>Object Management Group. UML（機械で読める版）. <a href="https://www.omg.org/spec/UML/20161101/UML.xmi">https://www.omg.org/spec/UML/20161101/UML.xmi</a></li><li>Object Management Group. UML StandardProfile（機械で読める版）. <a href="https://www.omg.org/spec/UML/20161101/StandardProfile.xmi">https://www.omg.org/spec/UML/20161101/StandardProfile.xmi</a></li></ul></div>
