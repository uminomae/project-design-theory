# DITA とは

<div class="reader-lead glow-card" id="dita-gist"><span class="reader-lead__label">ざっくりいうと</span>
<p>同じ説明を、マニュアルにも、ヘルプにも、ウェブにも載せたいとき、文書を一枚ずつ書き直すと、どこかで中身がずれます。DITA は、技術文書を、型を持つ小さな部品に分けて書き、組み合わせて使い回すための仕組みです。</p>
<p>このサイトも、一枚のページの中身がどんな形で書かれているかを見るのに、DITA の型を借りています。その当てはめは「<a href="site-dita.html">DITA で見る：一枚の中身の型</a>」にあります。ここでは、DITA という語そのものを見ます。</p>
<p>🚧 まだ部品の多くが工事中のページです。</p>
</div>

<p class="reader-summary__title">概要</p>

<p class="reader-lead"><span class="reader-lead__label">問い</span>DITA とは、何を決める、どんな仕組みなのでしょうか。</p>

<div class="reader-lead"><span class="reader-lead__label">今の答え</span>
<p>OASIS が仕様を出している、XML で技術文書を書くための仕組みです。主題ごとにまとまった情報（topic）を、concept・reference・task などの型に分けて書き、map で束ね、使い回します。既にある型から、新しい型を派生させることもできます。</p>
</div>

<!--UML:class DITA-->
<!--UML:attr 書く形 | XML で書く-->
<!--UML:attr 単位 | 型を持つ topic-->
<!--UML:attr 束ね方 | map で束ねて使い回す-->
<!--UML:attr 型の広げ方 | 既にある型から派生させる-->
<!--UML:general 文書の仕組み | XML で技術文書を書く-->
<!--FIGURE:dita-definition-->

<details><summary>要点 — 定義・このページの視点・効く条件</summary>

🚧 工事中

</details>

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

<div><p>DITA は、次の部品を想定しています。</p><div class="tablefit ks-stack"><table><tr><th>部品</th><th>何か</th><th>出典</th></tr><tr><td>topic</td><td>題を持つ情報の単位で、それだけで分かり、いくつもの場で使える。本文は任意。一つの主題か一つの問いに答えるくらいの短さにする</td><td><a href="https://docs.oasis-open.org/dita/dita/v1.3/errata02/os/complete/part3-all-inclusive/archSpec/base/topicdefined.html">§2.2.1.1</a></td></tr><tr><td>情報の型（information type）</td><td>topic の型（concept・reference・task など）を見分け、違う種類の情報をはっきり区別する</td><td><a href="https://docs.oasis-open.org/dita/dita/v1.3/errata02/os/complete/part3-all-inclusive/archSpec/base/information-typing.html">§2.2.1.4</a></td></tr><tr><td>map</td><td>topic とほかの資源を、構造のある集まりにまとめる文書。階層と topic どうしの関係を決める</td><td><a href="https://docs.oasis-open.org/dita/dita/v1.3/errata02/os/complete/part3-all-inclusive/archSpec/base/definition-of-ditamaps.html">§2.2.2.1</a></td></tr><tr><td>特殊化（specialization）</td><td>既にある型から、新しい要素の型や属性を、はっきり形式に沿って派生させる仕組み。派生した型は、元の型の意味と既定の処理を受け継ぐ</td><td><a href="https://docs.oasis-open.org/dita/dita/v1.3/errata02/os/complete/part3-all-inclusive/archSpec/base/specialization.html">§2.5.3</a>・<a href="https://docs.oasis-open.org/dita/dita/v1.3/errata02/os/complete/part3-all-inclusive/archSpec/base/specialization-overview.html">§2.5.3.1</a></td></tr><tr><td>使い回し（conref・keys）</td><td>conref は中身を使い回す仕組みで、ほかの所の中身を引き込める。keys は鍵を間に挟んで参照する仕組みで、鍵は参照より前に定義しなくてよい</td><td><a href="https://docs.oasis-open.org/dita/dita/v1.3/errata02/os/complete/part3-all-inclusive/archSpec/base/conref.html">§2.4.2</a>・<a href="https://docs.oasis-open.org/dita/dita/v1.3/errata02/os/complete/part3-all-inclusive/archSpec/base/keys-core-concepts.html">§2.3.4.1</a></td></tr><tr><td>条件つきの処理</td><td>@audience（読み手）などの属性で要素に条件を付け、処理のときに、出す・出さない・印を付けるを決める。どれをするかは、条件つきの処理のプロファイルが指定する</td><td><a href="https://docs.oasis-open.org/dita/dita/v1.3/errata02/os/complete/part3-all-inclusive/archSpec/base/condproc.html">§2.4.3</a>・<a href="https://docs.oasis-open.org/dita/dita/v1.3/errata02/os/complete/part3-all-inclusive/archSpec/base/conditional-processing-attributes.html">§2.2.4.2.1</a></td></tr><tr><td>subject scheme</td><td>属性に入れてよい値と、主題の定義を決める map</td><td><a href="https://docs.oasis-open.org/dita/dita/v1.3/errata02/os/complete/part3-all-inclusive/archSpec/base/subject-scheme-maps-and-usage.html">§2.2.3</a></td></tr><tr><td>言語（@xml:lang）</td><td>要素の中身の言語と、（任意で）地域を示す</td><td><a href="https://docs.oasis-open.org/dita/dita/v1.3/errata02/os/complete/part3-all-inclusive/archSpec/base/xmllang.html">§2.4.6.1</a></td></tr></table></div><p>日本語は Claude の訳です。</p></div>
<!--UML:attr 部品 | topic・情報の型・map・特殊化-->

## DITA を、一旦どう定義するか

<!--CP:definition-->
<!--OPEN-->

<div><p>このページでは、DITA を、技術文書を型を持つ topic に分けて XML で書き、map で束ねて使い回すための仕組み、と一旦置きます。仕様の定義と、部品の表を短くしたものです。</p></div>

## 創造の5段階にあてはめると

<!--CP:five-stages-->
<!--OPEN-->

🚧 工事中

## このサイトの中で、DITA は何を描くか

<!--CP:in-this-site-->
<!--OPEN-->

<div><p>このサイトは、公開の HTML の一枚を、型を持つ topic をいくつか束ねて一枚に出したもの、と見て、各ページに一つ、主の型を当てています。XML に書き換えはしません。元の型から特殊化して足した型の定義と、一枚ずつのページへの当てはめは「<a href="site-dita.html">DITA で見る：一枚の中身の型</a>」にあります。</p></div>
<!--UML:assoc DITA で見る | 一枚の中身の型を当てる-->
<!--UML:constraint ページを XML に書き換えると読まない-->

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

<div><p>名・作られた目的・部品は、OASIS の DITA 1.3（errata02・part3 all-inclusive）の仕様の、表の出典の欄に挙げた節の本文を開いて照らしました（2026-12-17）。日本語は Claude の訳です。文責は Claude です。</p></div>

## 出典

<!--CP:sources-->

<div><ul><li>OASIS. Darwin Information Typing Architecture (DITA) Version 1.3, Errata 02, Part 3: All-Inclusive Edition. <a href="https://docs.oasis-open.org/dita/dita/v1.3/errata02/os/complete/part3-all-inclusive/introduction/dita-release-overview.html">§1</a>・<a href="https://docs.oasis-open.org/dita/dita/v1.3/errata02/os/complete/part3-all-inclusive/archSpec/base/introduction-to-dita.html">§2.1</a>・<a href="https://docs.oasis-open.org/dita/dita/v1.3/errata02/os/complete/part3-all-inclusive/archSpec/base/basic-concepts.html">§2.1.2</a>（ほかの節は部品の表の出典の欄。2026-12-17 に読んだ）</li></ul></div>
