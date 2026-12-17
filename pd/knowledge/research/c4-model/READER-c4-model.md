# C4 モデルとは

<div class="reader-lead glow-card" id="c4m-gist"><span class="reader-lead__label">ざっくりいうと</span>
<p>ソフトウェアの作りを図にすると、箱と線が並ぶだけの、読み方の分からない図になりがちです。C4 モデルは、それを避けるために、作りを細かさの違う段に分けて、段ごとに図を描く方法です。</p>
<p>このサイトも、ページがどこに置かれ、何に入り、どこで動くかを描くのに、この方法を借りています。その当てはめは「<a href="site-c4.html">C4 で見る：何が何に入り、どこで動くか</a>」にあります。ここでは、C4 モデルという語そのものを見ます。</p>
<p>🚧 まだ部品の多くが工事中のページです。</p>
</div>

<p class="reader-summary__title">概要</p>

<p class="reader-lead"><span class="reader-lead__label">問い</span>C4 モデルとは、何を描く、どんな方法なのでしょうか。</p>

<div class="reader-lead"><span class="reader-lead__label">今の答え</span>
<p>Simon Brown が作った、ソフトウェアの設計（アーキテクチャ）を図にする方法です。作りを software system・container・component・code の段に分け、段ごとに図を描きます。決まった記号は求めず、図ごとに題と凡例を付けることなどを勧めます。</p>
</div>

<!--UML:class C4 モデル-->
<!--UML:attr 段の分け方 | system・container・component・code-->
<!--UML:attr 描き方 | 段ごとに図を描く-->
<!--UML:attr 記号 | 決まった記号を求めない-->
<!--UML:general 設計の図の描き方 | ソフトウェアの設計を図にする方法-->
<!--FIGURE:c4-model-definition-->

<details><summary>要点 — 定義・このページの視点・効く条件</summary>

🚧 工事中

</details>

## C4 モデルは、どう言われてきたか

<!--CP:sayings-->
<!--OPEN-->

<div><p>公式のサイト（c4model.com）は、作った本人が書いています（<a href="https://c4model.com/">c4model.com</a>）。そのトップページは、C4 モデルを次のように紹介します。</p><blockquote>"The C4 model is an easy to learn, developer friendly approach to software architecture diagramming"（<a href="https://c4model.com/">c4model.com</a>）</blockquote><p>学びやすく、開発者に向いた、ソフトウェアの設計の図の描き方、という紹介です（日本語は Claude の訳）。</p><p>🚧 公式のサイトの外での言われ方は工事中</p></div>

## C4 モデルという語は、どこから来たか

<!--CP:origin-->
<!--OPEN-->

<div><p>C4 モデルを作ったのは、ソフトウェアの設計者の Simon Brown です（<a href="https://c4model.com/faq">/faq</a>）。名の C4 は、中心になる四つの図、(system) context・containers・components・code から来ています（<a href="https://c4model.com/diagrams">/diagrams</a>）。</p><p>公式のサイトの問いと答えのページは、正確な日付は決めにくいとしたうえで、根は 2006〜2009 年ごろにさかのぼり、C4 の名を初めて使ったのは 2011 年の初めだと書きます。四つめの段は、初めは classes と呼ばれ、2015〜2016 年に code へ改められました（<a href="https://c4model.com/faq">/faq</a>）。</p></div>

## なぜ、C4 モデルという語が切り出されたのか

<!--CP:why-cut-out-->
<!--OPEN-->

<div><p>C4 モデルは、ソフトウェア開発のチームが、設計を言い表し、伝えるのを助けるために作られました（<a href="https://c4model.com/introduction">/introduction</a>）。</p><p>公式のサイトの導入のページは、開発者が描く図によくある問題を挙げています。たとえば、記号（色分けや形）が説明されていない、抽象の段が混ざっている、といった問題です。C4 モデルの狙いは、設計の図の成熟の度合いを上げることだ、と書きます。そのやり方を、コードの地図（maps of your code）を細かさの違う段で作ること、と言い表しています（<a href="https://c4model.com/introduction">/introduction</a>）。</p></div>
<!--UML:attr 狙い | 設計の図の成熟の度合いを上げる-->

## C4 モデルの陰に隠れる細かな事柄

<!--CP:shadow-details-->
<!--OPEN-->

<div><p>C4 モデルは、次の部品を想定しています。</p><div class="tablefit ks-stack"><table><tr><th>部品</th><th>何か</th><th>出典</th></tr><tr><td>段になった抽象</td><td>software system → container → component → code。人（person）が software system を使う</td><td><a href="https://c4model.com/abstractions">/abstractions</a></td></tr><tr><td>段になった図</td><td>四つの段に合わせた四つの図。名の C4 は context・containers・components・code から</td><td><a href="https://c4model.com/diagrams">/diagrams</a></td></tr><tr><td>補う図</td><td>system landscape・dynamic・deployment の三つ</td><td><a href="https://c4model.com/diagrams">/diagrams</a></td></tr><tr><td>記号によらない</td><td>決まった記号を求めない。ただし、図ごとに題と凡例を付け、要素の型を明示し、線は一方向の関係にし、container と component には技術を書く、を勧める</td><td><a href="https://c4model.com/diagrams/notation">/diagrams/notation</a></td></tr><tr><td>抽象を先に置く</td><td>公式のサイトは、C4 モデルを「abstraction-first」の図の描き方と呼ぶ</td><td><a href="https://c4model.com/abstractions">/abstractions</a></td></tr></table></div><p>日本語は Claude の訳です。</p></div>
<!--UML:attr 補う図 | landscape・dynamic・deployment-->
<!--UML:attr 勧めること | 題と凡例・要素の型・技術を書く-->

## C4 モデルを、一旦どう定義するか

<!--CP:definition-->
<!--OPEN-->

<div><p>このページでは、C4 モデルを、ソフトウェアの作りを software system・container・component・code の段に分け、段ごとの図で描く方法、と一旦置きます。公式のサイトの紹介と、部品の表を短くしたものです。</p></div>

## 創造の5段階にあてはめると

<!--CP:five-stages-->
<!--OPEN-->

🚧 工事中

## このサイトの中で、C4 モデルは何を描くか

<!--CP:in-this-site-->
<!--OPEN-->

<div><p>このサイトは、repo 全体を、LLM エージェントという機械にインストールして使うソフトウェアと見て、C4 モデルの図で描いています。コードはすでに自然言語で書かれていて、読み手が自分の LLM に入れることがインストールに当たる、という読みです。描くのは、ファイルがどこにあり、何に入り、どこで動くかで、論の中身は描きません。読み替えの全体と五枚の図、一枚ずつのページへの当てはめは「<a href="site-c4.html">C4 で見る：何が何に入り、どこで動くか</a>」にあります。</p></div>
<!--UML:assoc C4 で見る | LLM に入れる repo を描く-->
<!--UML:constraint 論の中身を描く図と読まない-->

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

<div><p>名・作られた目的・部品は、公式のサイト c4model.com の六つのページ（トップ・問いと答え・導入・抽象・図・記号）の本文を開いて照らしました（2026-12-17）。日本語は Claude の訳です。文責は Claude です。</p></div>

## 出典

<!--CP:sources-->

<div><ul><li>Simon Brown. C4 model（公式のサイト）. <a href="https://c4model.com/">https://c4model.com/</a>（トップ）・<a href="https://c4model.com/faq">/faq</a>・<a href="https://c4model.com/introduction">/introduction</a>・<a href="https://c4model.com/abstractions">/abstractions</a>・<a href="https://c4model.com/diagrams">/diagrams</a>・<a href="https://c4model.com/diagrams/notation">/diagrams/notation</a>（2026-12-17 に読んだ）</li></ul></div>
