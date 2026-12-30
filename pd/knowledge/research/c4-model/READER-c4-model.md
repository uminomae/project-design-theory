# C4 モデルとは

<div class="reader-lead glow-card" id="c4m-gist"><span class="reader-lead__label">ざっくりいうと</span>
<p>このページは、pjdhiro の依頼で Claude が原典を調べ、Simon Brown が作った C4 モデルという、ソフトウェアの設計を図にする方法を解説しています。</p>
<p>問い：C4 モデルとは、何を描く、どんな方法なのでしょうか。</p>
<p>今のところの答え：ソフトウェアの作りを細かさの違う段に分け、段ごとに図を描く方法です。</p>
<p>骨格：一旦の定義を先に置き、言われ方と語の来歴、切り出されたわけと陰に隠れる事柄を見て、五段階、このサイトの中で何を描くか、発達の段階へと進みます。</p>
</div>

このサイトに当てはめた図は、次のページにあります。

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="site-c4.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">このサイトを、C4 モデルにつなぐ</span><span class="reader-linkcard__sub">このサイトを、LLM エージェントに入れて使うソフトウェアと読み、C4 モデルの図を当てたもの。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/site-c4.html</span></span>
</a>
</div>

<p class="reader-summary__title">概要</p>

<p class="reader-lead"><span class="reader-lead__label">問い</span>C4 モデルとは、何を描く、どんな方法なのでしょうか。</p>

<div class="reader-lead"><span class="reader-lead__label">今の答え</span>
<p>Simon Brown が作った、ソフトウェアの設計（アーキテクチャ）を図にする方法です。作りを software system・container・component・code の段に分け、段ごとに図を描きます。決まった記号は求めず、図ごとに題と凡例を付けることなどを勧めます。</p>
</div>

<!--UML:class C4 モデル-->
<!--UML:caller サイト-->
<!--UML:wip プロパティ | 名の無い線 1 本-->
<!--UML:wip メソッド | 確認待ち-->
<!--UML:attr 段の分け方 | system・container・component・code-->
<!--UML:op 図を描く | 段ごとに図を描く-->
<!--UML:attr 記号 | 決まった記号を求めない-->
<!--UML:individual 設計の図の描き方 | ソフトウェアの設計を図にする方法の一つ-->
<!--FIGURE:c4-model-definition-->

<details><summary>要点 — 定義・このページの視点・効く条件</summary>

🚧 工事中

</details>

## C4 モデルを、一旦どう定義するか

<!--CP:definition-->
<!--OPEN-->

<div><p>このページでは、C4 モデルを、ソフトウェアの作りを software system・container・component・code の段に分け、段ごとの図で描く方法、と一旦置きます。公式のサイトの紹介と、部品の表を短くしたものです。</p></div>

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

<div><p>C4 モデルは、次の部品を想定しています。</p><div class="tablefit ks-stack"><table><tr><th>部品</th><th>何か</th><th>出典</th></tr><tr><td>段になった抽象</td><td>software system → container → component → code。人（person）が software system を使う</td><td><a href="https://c4model.com/abstractions">/abstractions</a></td></tr><tr><td>段になった図</td><td>四つの段に合わせた四つの図。名の C4 は context・containers・components・code から（下の「図の種類と、すすめ」）</td><td><a href="https://c4model.com/diagrams">/diagrams</a></td></tr><tr><td>補う図</td><td>system landscape・dynamic・deployment の三つ（下の「図の種類と、すすめ」）</td><td><a href="https://c4model.com/diagrams">/diagrams</a></td></tr><tr><td>記号によらない</td><td>決まった記号を求めない（下の「拡張の考え」）</td><td><a href="https://c4model.com/diagrams/notation">/diagrams/notation</a></td></tr><tr><td>抽象を先に置く</td><td>公式のサイトは、C4 モデルを「abstraction-first」の図の描き方と呼ぶ</td><td><a href="https://c4model.com/abstractions">/abstractions</a></td></tr></table></div><p>段ごとの定義と、図の種類、公式のサイトが書く広げ方を、下に置きます。日本語は Claude の訳です。</p></div>
<!--UML:attr 補う図 | landscape・dynamic・deployment-->

### 段ごとの定義

<div><p>公式のサイトは、抽象（abstraction）ごとに定義を置いています。段は software system・container・component・code の四つで、person は段ではなく、システムを使う側です。下の表の「短く」は、Claude の訳と要約です。</p><div class="tablefit ks-stack"><table><tr><th>抽象</th><th>定義（原文）</th><th>短く</th></tr><tr><td><code>person（使う人）</code></td><td>&quot;And people (actors, roles, personas, named individuals, etc) use the software systems that we build.&quot;（<a href="https://c4model.com/abstractions">/abstractions</a>）</td><td>段ではなく、作るシステムを使う側。役・人物像・名指しの人を含む</td></tr><tr><td><code>software system</code></td><td>&quot;A software system is the highest level of abstraction and describes something that delivers value to its users&quot;（<a href="https://c4model.com/abstractions/software-system">/abstractions/software-system</a>）</td><td>いちばん上の段。使う人に価値を届けるもの。一つの見方として、一つの開発チームが作り、持ち、責任を負うもの</td></tr><tr><td><code>container</code></td><td>&quot;A container is something that needs to be running in order for the overall software system to work.&quot;（<a href="https://c4model.com/abstractions/container">/abstractions/container</a>）/ &quot;In C4, a container is an application or a data store.&quot;（<a href="https://c4model.com/diagrams/container">/diagrams/container</a>）</td><td>システムが働くために動いている必要がある、アプリケーションかデータの置き場。Docker のことではない（<a href="https://c4model.com/abstractions/container">/abstractions/container</a>）</td></tr><tr><td><code>component</code></td><td>&quot;a component is a grouping of related functionality encapsulated behind a well-defined interface.&quot;（<a href="https://c4model.com/abstractions/component">/abstractions/component</a>）</td><td>関わり合う働きを、はっきりした窓口の裏にまとめたもの。別々には置けず、置く単位は container</td></tr><tr><td><code>code</code></td><td>&quot;components are made up of one or more code elements constructed with the basic building blocks of the programming language that you're using - classes, interfaces, enums, functions, objects, etc.&quot;（<a href="https://c4model.com/abstractions/code">/abstractions/code</a>）</td><td>component をつくる、プログラム言語の基本の部品</td></tr></table></div><p>person の定義は、抽象の頁（/abstractions）の一文から引きました。</p></div>

### 図の種類と、すすめ

<div><p>中心の四つの図と、補う三つの図に、公式のサイトは、範囲・描くこと・読み手と、どのチームにもすすめるかを書いています。表は Claude の訳と要約です。</p><div class="tablefit ks-stack"><table><tr><th>図</th><th>範囲</th><th>描くこと</th><th>読み手</th><th>C4 のすすめ</th></tr><tr><td>system context</td><td>一つのシステム</td><td>システムを真ん中の箱にし、使う人とつながるシステムで囲む</td><td>技術の人もそうでない人も、全員</td><td>すすめる</td></tr><tr><td>container</td><td>一つのシステム</td><td>システムの境の中へ寄り、container を描く</td><td>技術の人</td><td>すすめる</td></tr><tr><td>component</td><td>一つの container</td><td>container の中の component を描く</td><td>設計者と開発者</td><td>役に立つときだけ</td></tr><tr><td>code</td><td>一つの component</td><td>component がコードでどう作られているか</td><td>設計者と開発者</td><td>すすめない（道具で出せる）</td></tr><tr><td>system landscape</td><td>組織など</td><td>組織の中の使う人とシステム</td><td>全員</td><td>すすめる。とくに大きな組織に</td></tr><tr><td>dynamic</td><td>一つの機能や流れ</td><td>動くときのやり取り</td><td>全員</td><td>すすめない。込み入ったやり取りや、目立つ・繰り返す型を見せるときに限って、控えめに</td></tr><tr><td>deployment</td><td>一つの置き先の環境</td><td>システムと container の実体が、どの置き先で動くか</td><td>技術の人</td><td>すすめる</td></tr></table></div><p>出典：<a href="https://c4model.com/diagrams">/diagrams</a> と、各図の頁（<a href="https://c4model.com/diagrams/system-context">system-context</a>・<a href="https://c4model.com/diagrams/container">container</a>・<a href="https://c4model.com/diagrams/component">component</a>・<a href="https://c4model.com/diagrams/code">code</a>・<a href="https://c4model.com/diagrams/system-landscape">system-landscape</a>・<a href="https://c4model.com/diagrams/dynamic">dynamic</a>・<a href="https://c4model.com/diagrams/deployment">deployment</a>）。C4 は、たいていのチームには system context と container の図で足りる、と書きます（原文："the system context and container diagrams are sufficient for most software development teams."・<a href="https://c4model.com/diagrams">/diagrams</a>）。</p></div>

### 拡張の考え

<div><p>読んだ公式のページ（下の四つの出典）には、UML のプロファイルのような決まった拡張の仕組みは見当たりません。それらのページが書くのは次の四つです。</p><ul><li>段の語は替えてよい。ただし皆がはっきり分かるようにする："Feel free to modify the terminology that you use to describe software architecture at different levels of abstraction. Just make sure that everybody explicitly understands it."（<a href="https://c4model.com/abstractions/faq">/abstractions/faq</a>）</li><li>本当に要るなら、段を足してよい。ただし上級の手として扱い、足した段を正確に定義しないと、語の不正確さから場当たりの段を描いた図に戻る（<a href="https://c4model.com/abstractions/faq">/abstractions/faq</a>）。</li><li>C4 が描くのは、システムをつくる静的な構造。ほかの面は、UML・ER 図などで補う（<a href="https://c4model.com/faq">/faq</a>）。ライブラリや枠組みを文書にするなら UML のようなもののほうがよいかもしれない、とも書く。</li><li>記号は決まっていない。色も自由。ただし、どの図にも凡例を付け、要素の型を明示する（<a href="https://c4model.com/diagrams/notation">/diagrams/notation</a>）。</li></ul><p>日本語は Claude の訳です。</p></div>
<!--UML:attr 勧めること | 題と凡例・要素の型・技術を書く-->

## 創造の5段階にあてはめると

<!--CP:five-stages-->
<!--OPEN-->

<a id="c4-five"></a>当てはめは、保留にしています。縁になりそうな二つ（向かい合って、どちらも残ったまま、一つを立ち上がらせるもの）は、候補が一つ残っています。

- 残っている候補は、遠くから見た全体と、近くから見た中身です。C4 モデルは、この二つを一枚に混ぜず、[段ごとの図に分けて](#図の種類とすすめ)、行き来できるようにします。二つが向かい合っているとは読めそうですが、そこから何が渦として立ち上がるのかを、公式のサイトの記述からは言えませんでした。
- 外した候補は、良い図と、よくある悪い図です。直すべきものと正しいものの組になり、二つがどちらも残る形にならないためです。

話がかみ合わないときの手がかりは、言葉を足すことのほかに、いま二人が、どの段の細かさで話しているのかを確かめることにもあるのかもしれません。

## このサイトの中で、C4 モデルは何を描くか

<!--CP:in-this-site-->
<!--OPEN-->

<div><p>このサイトは、repo 全体を、LLM エージェントという機械にインストールして使うソフトウェアと見て、C4 モデルの図で描いています。コードはすでに自然言語で書かれていて、読み手が自分の LLM に入れることがインストールに当たる、という読みです。描くのは、ファイルがどこにあり、何に入り、どこで動くかで、論の中身は描きません。読み替えの全体と五枚の図、一枚ずつのページへの当てはめは「<a href="site-c4.html">このサイトを、C4 モデルにつなぐ</a>」にあります。</p></div>
<!--UML:assoc このサイトを、C4 モデルにつなぐ | LLM に入れる repo を描く-->

## やり方

<!--OPEN-->

- **図を描く**：段ごとに図を描く。

どの順で何をするかは、🚧 工事中です。

## 発達の段階によって、どう受け取られうるか

<!--CP:stage-reception-->
<!--OPEN-->

C4 モデルという語は、心の発達の段階によって、違う向きで受け取られうると推測できます。「C4 モデルで見せて」という同じ一言が、中身を見せろという要求にも、四枚そろえる決まりにも、相手に合わせて近づいたり離れたりする誘いにも聞こえうる、ということです。下の表は、段階ごとの原典の記述と、そこからの推測を一対にしたものです。

<!--WORD-TABLE:c4-model-->

## 保持論点

<!--CP:open-questions-->
<!--OPEN-->

🚧 工事中

## このページについて

<!--CP:how-made-->

<div><p>名・作られた目的・部品は、公式のサイト c4model.com の六つのページ（トップ・問いと答え・導入・抽象・図・記号）の本文を開いて照らしました（2026-12-17）。段ごとの定義・図の種類・拡張の考えは、当てはめのページ「このサイトを、C4 モデルにつなぐ」から移し、段ごとの抽象の頁・図ごとの頁・抽象の問いと答えの頁を開いて照らし直しました（2026-12-18）。日本語は Claude の訳です。文責は Claude です。</p></div>

## 出典

<!--CP:sources-->

<div><ul><li>Simon Brown. C4 model（公式のサイト）. <a href="https://c4model.com/">https://c4model.com/</a>（トップ）・<a href="https://c4model.com/faq">/faq</a>・<a href="https://c4model.com/introduction">/introduction</a>・<a href="https://c4model.com/abstractions">/abstractions</a>・<a href="https://c4model.com/diagrams">/diagrams</a>・<a href="https://c4model.com/diagrams/notation">/diagrams/notation</a>（2026-12-17 に読んだ）。段ごとの頁 <a href="https://c4model.com/abstractions/software-system">/abstractions/software-system</a>・<a href="https://c4model.com/abstractions/container">/abstractions/container</a>・<a href="https://c4model.com/abstractions/component">/abstractions/component</a>・<a href="https://c4model.com/abstractions/code">/abstractions/code</a>・<a href="https://c4model.com/abstractions/faq">/abstractions/faq</a>、図ごとの頁 <a href="https://c4model.com/diagrams/system-context">system-context</a>・<a href="https://c4model.com/diagrams/container">container</a>・<a href="https://c4model.com/diagrams/component">component</a>・<a href="https://c4model.com/diagrams/code">code</a>・<a href="https://c4model.com/diagrams/system-landscape">system-landscape</a>・<a href="https://c4model.com/diagrams/dynamic">dynamic</a>・<a href="https://c4model.com/diagrams/deployment">deployment</a>（2026-12-18 に読んだ）</li></ul></div>
