# DITA とは

<div class="reader-lead glow-card" id="dita-gist"><span class="reader-lead__label">ざっくりいうと</span>
<p>このページは、pjdhiro の依頼で Claude が原典を調べ、OASIS が仕様を出している DITA という、技術文書を型のある部品に分けて書く仕組みを解説しています。</p>
<p>問い：DITA とは、何を決める、どんな仕組みなのでしょうか。</p>
<p>今のところの答え：技術文書を、型を持つ小さな部品に分けて書き、束ねて使い回すための仕組みです。</p>
<p>骨格：一旦の定義を先に置き、言われ方と語の来歴、切り出されたわけと陰に隠れる事柄を見て、五段階、このサイトの中で何を描くか、発達の段階へと進みます。</p>
</div>

このサイトのページに DITA の型を当てた結果は、次のページにあります。

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="site-dita.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">このサイトを、DITA につなぐ</span><span class="reader-linkcard__sub">このサイトの公開ページを DITA 1.3 の型で読み、一枚ずつに主の型を当てた結果。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/site-dita.html</span></span>
</a>
</div>

<p class="reader-summary__title">概要</p>

<p class="reader-lead"><span class="reader-lead__label">問い</span>DITA とは、何を決める、どんな仕組みなのでしょうか。</p>

<div class="reader-lead"><span class="reader-lead__label">今の答え</span>
<p>OASIS が仕様を出している、XML で技術文書を書くための仕組みです。主題ごとにまとまった情報（topic）を、concept・reference・task などの型に分けて書き、map で束ね、使い回します。既にある型から、新しい型を派生させることもできます。</p>
</div>

<!--UML:class DITA-->
<!--UML:caller サイト-->
<!--UML:wip プロパティ | 名の無い線 1 本-->
<!--UML:wip メソッド | 確認待ち-->
<!--UML:attr 書く形 | XML で書く-->
<!--UML:attr 単位 | 型を持つ topic-->
<!--UML:op 束ねて使い回す | map で束ねて使い回す-->
<!--UML:op 型を派生させる | 既にある型から派生させる-->
<!--UML:individual 文書の仕組み | XML で技術文書を書く仕組みの一つ-->
<!--FIGURE:dita-definition-->

<details><summary>要点 — 定義・このページの視点・効く条件</summary>

🚧 工事中

</details>

## DITA を、一旦どう定義するか

<!--CP:definition-->
<!--OPEN-->

<div><p>このページでは、DITA を、技術文書を型を持つ topic に分けて XML で書き、map で束ねて使い回すための仕組み、と一旦置きます。仕様の定義と、部品の表を短くしたものです。</p></div>

## DITA は、どう言われてきたか

<!--CP:sayings-->
<!--OPEN-->

<div><p>仕様（DITA 1.3）は、DITA を次のように定義します。</p><blockquote>"The Darwin Information Typing Architecture (DITA) is an XML-based architecture for authoring, producing, and delivering topic-oriented, information-typed content that can be reused and single-sourced in a variety of ways."（<a href="https://docs.oasis-open.org/dita/dita/v1.3/errata02/os/complete/part3-all-inclusive/archSpec/base/introduction-to-dita.html">§2.1</a>）</blockquote><p>主題ごとにまとまり、情報の型を持つ中身を、書き、作り、届けるための、XML による仕組みで、その中身はいろいろな形で使い回せ、一つの原稿からいくつもの出力を作れる、という定義です（日本語は Claude の訳）。</p><p>🚧 仕様の外での言われ方は工事中</p></div>
<!--UML:attr 出力 | 一つの原稿から多くの出力-->

## DITA という語は、どこから来たか

<!--CP:origin-->
<!--OPEN-->

<div><p>DITA は Darwin Information Typing Architecture の略です（<a href="https://docs.oasis-open.org/dita/dita/v1.3/errata02/os/complete/part3-all-inclusive/archSpec/base/introduction-to-dita.html">§2.1</a>）。仕様は標準化の団体 OASIS が出していて、このページが読んだのは DITA 1.3（errata02）です。</p><p>🚧 名の由来と、1.3 より前の版の来歴は工事中</p></div>

## なぜ、DITA という語が切り出されたのか

<!--CP:why-cut-out-->
<!--OPEN-->

<div><p>仕様は、DITA を、情報の型分け・意味を表す印・部品に分けること・使い回し・やり取りといった求めに応えるよう設計した、と書きます（<a href="https://docs.oasis-open.org/dita/dita/v1.3/errata02/os/complete/part3-all-inclusive/archSpec/base/basic-concepts.html">§2.1.2</a>）。一つの原稿から、いくつもの形の出力を作ることも挙げています。</p><p>既にある型から、新しい文書の型と、新しい情報の分野を作れるようにも設計されています（<a href="https://docs.oasis-open.org/dita/dita/v1.3/errata02/os/complete/part3-all-inclusive/archSpec/base/introduction-to-dita.html">§2.1</a>）。仕様の全体は、主題ごとの情報を書いて整理するための文書の型の組と、型を組み合わせる・広げる・絞るための仕組みを決めています（<a href="https://docs.oasis-open.org/dita/dita/v1.3/errata02/os/complete/part3-all-inclusive/introduction/dita-release-overview.html">§1</a>）。</p></div>
<!--UML:attr 作られた目的 | 型分け・部品化・使い回し-->

## DITA の陰に隠れる細かな事柄

<!--CP:shadow-details-->
<!--OPEN-->

<div><p>DITA は、次の部品を想定しています。</p><div class="tablefit ks-stack"><table><tr><th>部品</th><th>何か</th><th>出典</th></tr><tr><td>topic</td><td>題を持つ情報の単位で、それだけで分かり、いくつもの場で使える。本文は任意。一つの主題か一つの問いに答えるくらいの短さにする</td><td><a href="https://docs.oasis-open.org/dita/dita/v1.3/errata02/os/complete/part3-all-inclusive/archSpec/base/topicdefined.html">§2.2.1.1</a></td></tr><tr><td>情報の型（information type）</td><td>topic の型（concept・reference・task など）を見分け、違う種類の情報をはっきり区別する</td><td><a href="https://docs.oasis-open.org/dita/dita/v1.3/errata02/os/complete/part3-all-inclusive/archSpec/base/information-typing.html">§2.2.1.4</a></td></tr><tr><td>map</td><td>topic とほかの資源を、構造のある集まりにまとめる文書。階層と topic どうしの関係を決める</td><td><a href="https://docs.oasis-open.org/dita/dita/v1.3/errata02/os/complete/part3-all-inclusive/archSpec/base/definition-of-ditamaps.html">§2.2.2.1</a></td></tr><tr><td>特殊化（specialization）</td><td>既にある型から、新しい要素の型や属性を、形式に沿って派生させる仕組み（下の「型を足す決まり」）</td><td><a href="https://docs.oasis-open.org/dita/dita/v1.3/errata02/os/complete/part3-all-inclusive/archSpec/base/specialization.html">§2.5.3</a>・<a href="https://docs.oasis-open.org/dita/dita/v1.3/errata02/os/complete/part3-all-inclusive/archSpec/base/specialization-overview.html">§2.5.3.1</a></td></tr><tr><td>使い回し（conref・keys）</td><td>conref は中身を使い回す仕組みで、ほかの所の中身を引き込める。keys は鍵を間に挟んで参照する仕組みで、鍵は参照より前に定義しなくてよい</td><td><a href="https://docs.oasis-open.org/dita/dita/v1.3/errata02/os/complete/part3-all-inclusive/archSpec/base/conref.html">§2.4.2</a>・<a href="https://docs.oasis-open.org/dita/dita/v1.3/errata02/os/complete/part3-all-inclusive/archSpec/base/keys-core-concepts.html">§2.3.4.1</a></td></tr><tr><td>条件つきの処理</td><td>@audience（読み手）などの属性で要素に条件を付け、処理のときに、出す・出さない・印を付けるを決める。どれをするかは、条件つきの処理のプロファイルが指定する</td><td><a href="https://docs.oasis-open.org/dita/dita/v1.3/errata02/os/complete/part3-all-inclusive/archSpec/base/condproc.html">§2.4.3</a>・<a href="https://docs.oasis-open.org/dita/dita/v1.3/errata02/os/complete/part3-all-inclusive/archSpec/base/conditional-processing-attributes.html">§2.2.4.2.1</a></td></tr><tr><td>subject scheme</td><td>属性に入れてよい値と、主題の定義を決める map</td><td><a href="https://docs.oasis-open.org/dita/dita/v1.3/errata02/os/complete/part3-all-inclusive/archSpec/base/subject-scheme-maps-and-usage.html">§2.2.3</a></td></tr><tr><td>言語（@xml:lang）</td><td>要素の中身の言語と、（任意で）地域を示す</td><td><a href="https://docs.oasis-open.org/dita/dita/v1.3/errata02/os/complete/part3-all-inclusive/archSpec/base/xmllang.html">§2.4.6.1</a></td></tr></table></div><p>型ごとの定義と、仕様が書く型の足し方を、下に置きます。日本語は Claude の訳です。</p></div>
<!--UML:attr 部品 | topic・情報の型・map・特殊化-->

### 型ごとの定義

<div><p>仕様が持つ topic の型のうち、主なものです。topic のほかの型は、元の型から特殊化するか、元の型に制約を掛けて作られています。map は topic ではなく、topic を束ねる文書です。</p><div class="tablefit ks-stack"><table><tr><th>型</th><th>元</th><th>持つ部分</th><th>定義（原文）</th><th>短く</th></tr><tr><td><code>topic</code></td><td>すべての型の元</td><td>題・短い説明・本文・関連リンク・入れ子の topic</td><td>&quot;The element type &lt;topic&gt; is the base topic type from which all other topic types are specialized.&quot;（<a href="https://docs.oasis-open.org/dita/dita/v1.3/errata02/os/complete/part3-all-inclusive/archSpec/base/generictopics.html">§2.2.1.5</a>）</td><td>型の訓練を受けていない書き手が書くときか、特殊化した型が合わないときだけ使う、と仕様は書く</td></tr><tr><td><code>concept</code></td><td>topic</td><td>本文（conbody）。段落・一覧・表・図などを置き、そのあとに section と example を並べられる。section か example を一つ置いたら、あとは section と example だけ。この二つは入れ子にできない</td><td>&quot;Concept topics are specialized from topic.&quot;／本文は &quot;The &lt;conbody&gt; element holds the main body-level elements of the concept topic.&quot;（<a href="https://docs.oasis-open.org/dita/dita/v1.3/errata02/os/complete/part3-all-inclusive/archSpec/technicalContent/dita-concept-topic.html">§2.7.1.1</a>）</td><td>理解のための背景の説明</td></tr><tr><td><code>reference</code></td><td>topic</td><td>本文（refbody）。表・属性の一覧（properties）・構文（refsyn）・節・例だけ</td><td>&quot;Reference topics limit the body to tables (both simple and complex), property lists, syntax sections, generic sections, and examples.&quot;（<a href="https://docs.oasis-open.org/dita/dita/v1.3/errata02/os/complete/part3-all-inclusive/archSpec/technicalContent/dita-reference-topic.html">§2.7.1.2</a>）</td><td>引いて使うためのデータ</td></tr><tr><td><code>general task</code></td><td>topic</td><td>本文（taskbody）。前提・場面・手順（steps／順の無い手順／形の緩い手順 steps-informal）・結果・例・後に続くこと。前提・場面・節は、順も数も自由。結果は一つまでで、例の前に置く</td><td>&quot;It provides a less-strict content model for task-oriented information than was available previously.&quot;（<a href="https://docs.oasis-open.org/dita/dita/v1.3/errata02/os/complete/part3-all-inclusive/archSpec/technicalContent/dita-generic-task-topic.html">§2.7.1.3</a>）</td><td>やり方・手順。strict task の土台</td></tr><tr><td><code>task（strict）</code></td><td>general task に、制約（strict taskbody）を掛けたもの。特殊化ではない</td><td>手順（steps）は一つ以上の step を持ち、各 step は命令（cmd）を持つ</td><td>&quot;The strict task-document type supports the development of instructions for the completion of a procedure.&quot;／&quot;The strict-task document type is built using the general-task information type combined with the strict taskbody constraint.&quot;（<a href="https://docs.oasis-open.org/dita/dita/v1.3/errata02/os/complete/part3-all-inclusive/archSpec/technicalContent/dita-task-topic.html">§2.7.1.4</a>）</td><td>順の決まった手順</td></tr><tr><td><code>troubleshooting</code></td><td>（この節は元の型を書かない）</td><td>状態（condition）→ 解き方の組（troubleSolution：原因 cause と手当て remedy）</td><td>&quot;The troubleshooting topic type provides markup for corrective action information such as troubleshooting and alarm clearing.&quot;（<a href="https://docs.oasis-open.org/dita/dita/v1.3/errata02/os/complete/part3-all-inclusive/archSpec/technicalContent/dita-troubleshooting-topic.html">§2.7.1.6</a>）</td><td>困りごとの状態・原因・手当て</td></tr><tr><td><code>glossentry</code></td><td>（この節は元の型を書かない）</td><td>語（glossterm）と定義（glossdef）</td><td>&quot;Each glossary entry &lt;glossentry&gt; topic defines a single sense of one term.&quot;（<a href="https://docs.oasis-open.org/dita/dita/v1.3/errata02/os/complete/part3-all-inclusive/archSpec/technicalContent/dita-glossary-topic.html">§2.7.1.7</a>）</td><td>一つの語の一つの意味</td></tr><tr><td><code>glossgroup</code></td><td>concept</td><td>glossentry をいくつか一つのファイルに入れる</td><td>&quot;The glossary group topic is a specialization of concept.&quot;（<a href="https://docs.oasis-open.org/dita/dita/v1.3/errata02/os/complete/part3-all-inclusive/archSpec/technicalContent/dita-glossarygroup-topic.html">§2.7.1.8</a>）</td><td>用語集の束</td></tr><tr><td><code>map</code></td><td>（topic ではない）</td><td>topicref の入れ子・題だけの見出し topichead・関係の表 reltable</td><td>&quot;DITA maps are documents that organize topics and other resources into structured collections of information.&quot;（<a href="https://docs.oasis-open.org/dita/dita/v1.3/errata02/os/complete/part3-all-inclusive/archSpec/base/definition-of-ditamaps.html">§2.2.2.1</a>）</td><td>topic を並べ、階層と関係を持たせる</td></tr></table></div><p>日本語は Claude の訳です。</p></div>

### 型を足す決まり

<div><p>新しい型は、既にある型から特殊化して足します。仕様は、足し方を次のように決めています。</p><ul><li>足した型は「is a」の関係で、元の型の意味と既定の処理を受け継ぐ。task から足した型は、今も task（<a href="https://docs.oasis-open.org/dita/dita/v1.3/errata02/os/complete/part3-all-inclusive/archSpec/base/specialization-overview.html">§2.5.3.1</a>）。</li><li>足した要素の中身の決まりは、元と同じか、元より含むものが少ない。属性も元と同じか、その一部（<a href="https://docs.oasis-open.org/dita/dita/v1.3/errata02/os/complete/part3-all-inclusive/archSpec/base/specialization-rules-elements.html">§2.5.3.4</a>）。ここから、このサイトでは、元の型に無い場所は作らず、元の型の中の場所に意味の名を付け直す、と読みます。</li><li>要素を減らすだけなら、特殊化でなく制約（constraint）を使う（<a href="https://docs.oasis-open.org/dita/dita/v1.3/errata02/os/complete/part3-all-inclusive/archSpec/base/specialization-overview.html">§2.5.3.1</a>）。</li><li>既にある型が中身に合うなら、その型を、そのまま使うか、特殊化の元として使う。既にある型を一つも使わなくてもよい（<a href="https://docs.oasis-open.org/dita/dita/v1.3/errata02/os/complete/part3-all-inclusive/archSpec/base/information-typing.html">§2.2.1.4</a>）。</li></ul></div>

## 創造の5段階にあてはめると

<!--CP:five-stages-->
<!--OPEN-->

<a id="dita-five"></a>当てはめは、保留にしています。縁になりそうな二つ（向かい合って、どちらも残ったまま、一つを立ち上がらせるもの）は、候補が一つ残っています。

- 残っている候補は、一つだけで読めるように書くことと、束ねて一つの流れにすることです。[小さな部品（topic）と、束ねる文書（map）](#型ごとの定義)の二つに、それぞれ当たります。向かい合っているとは読めそうですが、書く人や読む人に何が起きるのかを書いた記述を、仕様の中には見つけられませんでした。
- 外した候補は、型にはまった文書と、自由に書いた文書です。仕様はこの二つを比べていないので、Claude が持ち込んだ組になります。

書いたものが長くなりすぎたときの手がかりは、削ることのほかに、それだけで読める一つを、先に切り出してみることにもあるのかもしれません。

## このサイトの中で、DITA は何を描くか

<!--CP:in-this-site-->
<!--OPEN-->

<div><p>このサイトは、公開の HTML の一枚を、型を持つ topic をいくつか束ねて一枚に出したもの、と見て、各ページに一つ、主の型を当てています。XML に書き換えはしません。元の型から特殊化して足した型の定義と、一枚ずつのページへの当てはめは「<a href="site-dita.html">このサイトを、DITA につなぐ</a>」にあります。</p></div>
<!--UML:assoc このサイトを、DITA につなぐ | 一枚の中身の型を当てる-->

## やり方

<!--OPEN-->

- **束ねて使い回す**：map で束ねて使い回す。
- **型を派生させる**：既にある型から派生させる。

どの順で何をするかは、🚧 工事中です。

## 発達の段階によって、どう受け取られうるか

<!--CP:stage-reception-->
<!--OPEN-->

DITAという語は、心の発達の段階によって、違う向きで受け取られうると推測できます。「DITA のように分けて書こう」という同じ一言が、自由を縛る型にも、守れば安心な様式にも、読む人の道を増やす工夫にも聞こえうる、ということです。下の表は、段階ごとの原典の記述と、そこからの推測を一対にしたものです。

<!--WORD-TABLE:dita-->

## 保持論点

<!--CP:open-questions-->
<!--OPEN-->

🚧 工事中

## このページについて

<!--CP:how-made-->

<div><p>名・作られた目的・部品は、OASIS の DITA 1.3（errata02・part3 all-inclusive）の仕様の、表の出典の欄に挙げた節の本文を開いて照らしました（2026-12-17）。型ごとの定義と型を足す決まりは、アダプタ「<a href="site-dita.html">このサイトを、DITA につなぐ</a>」から移し、2026-12-18 に各節の本文で照らし直しました。日本語は Claude の訳です。文責は Claude です。</p></div>

## 出典

<!--CP:sources-->

<div><ul><li>OASIS. Darwin Information Typing Architecture (DITA) Version 1.3, Errata 02, Part 3: All-Inclusive Edition. <a href="https://docs.oasis-open.org/dita/dita/v1.3/errata02/os/complete/part3-all-inclusive/introduction/dita-release-overview.html">§1</a>・<a href="https://docs.oasis-open.org/dita/dita/v1.3/errata02/os/complete/part3-all-inclusive/archSpec/base/introduction-to-dita.html">§2.1</a>・<a href="https://docs.oasis-open.org/dita/dita/v1.3/errata02/os/complete/part3-all-inclusive/archSpec/base/basic-concepts.html">§2.1.2</a>（ほかの節は部品の表・型ごとの定義・型を足す決まりの出典の欄。2026-12-17・12-18 に読んだ）</li></ul></div>
