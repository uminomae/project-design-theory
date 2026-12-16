# このサイトのページの種類

<p class="reader-summary__title">概要</p>

<p class="reader-lead"><span class="reader-lead__label">このページ</span>このサイトを、LLM エージェントに入れて使うソフトウェアとして見たときの作りを示します。ページの種類は、コードの何に当たるか（ナレッジタイプ）で分け、公開の全ページの頭に印で書いています。作りは、ソフトウェアの設計図の描き方を三つ借りて描きます。何が何に入り、どこで動くかは C4 モデル、ファイルと使われ方は UML、一枚の中身の型は DITA です。四つの見方には、それぞれの詳しいページがあります。</p>

## 何のシステムとして見るか

<!--OPEN-->

同じページを、目的によって別のものとして読めます。このページでは、四つの見方で読み替えて描きます。見方ごとに、得意な描く対象が違います。見方どうしで、使う人や置き先がそろわないことがあります。

ナレッジタイプと C4 では、次のように読みます。公開ページは、人間か LLM エージェントが読み、読んだことをもとに何かの作業をします。ページは、人間と LLM に向けて、自然言語で書いたコードと見ます。このシステムの仕様は一行だけで、LLM の仕様に従い、確率的に文章を出力します。

ページはライブラリに近いものです。概念の名前で書いたやり方も、呼ぶ先の中身を読み手が持っていなければ動きません。たとえば「エフェクチュエーションをやる」と書いてあっても、エフェクチュエーションの中身を知らない読み手には実行できません。読み手の LLM に知識を入れることが、インストールに当たります。

## 四つの見方の受け持ち

<!--OPEN-->

<div class="tablefit cols-4"><table>
<thead><tr><th>見方</th><th>システムを何と読むか</th><th>描くもの</th><th>単位</th></tr></thead>
<tbody>
<tr><td><a href="site-knowledge-type.html">ナレッジタイプ</a>（コードのたとえ）</td><td>プログラム。ページはライブラリ・関数・ファサード・テスト</td><td>一枚が、全体の中で何の働きをするか</td><td>ページ</td></tr>
<tr><td><a href="site-c4.html">C4 モデル</a></td><td>LLM に入れて使うソフトウェア。LLM は動かす機械</td><td>何が何に入り、どこで動くか</td><td>サイトと、それを作る道具の全体</td></tr>
<tr><td><a href="site-uml.html">UML 2.5.1</a></td><td>文書を作って公開するシステム。LLM も使う人</td><td>ファイルの関係・人の使われ方・ページどうしの関係</td><td>ページとファイル</td></tr>
<tr><td><a href="site-dita.html">DITA 1.3</a></td><td>読み手に伝える技術文書の集まり</td><td>一枚の中身の型と骨組み</td><td>ページ</td></tr>
</tbody>
</table></div>

C4・UML・DITA は外の標準を、名前と決まりを付ける語彙として借ります。厳密に合わせることは目的にせず、収まらない所は「気になっていること」に書きます。

## 外から見た形（C4 のシステムとコンテナ）

<!--OPEN-->

使う人は二通りです。読み手はブラウザで読むか、自分の LLM に入れて使います。pjdhiro は書き、判定します。つながる外のシステムは、GitHub（原稿の置き場・自動の生成・公開）、claude.ai、検索エンジンです。「Claude に質問する」のボタンは、読み手のタブに claude.ai を開くだけで、サイトは何も受け取りません。

C4 のコンテナは、動いているコードか、置かれたデータを囲む、実行時の境界です。このサイトでは四つあります。

<div class="tablefit ks-stack"><table>
<thead><tr><th>コンテナ</th><th>中身</th><th>どこで動くか</th><th>無いと</th></tr></thead>
<tbody>
<tr><td>知識ベース</td><td>ページの本体。原稿の Markdown・公開の HTML・<a href="../llms.txt">llms.txt</a>・wiki</td><td>読み手の LLM に読み込まれて動く。人はブラウザで読む</td><td>使うものが無い</td></tr>
<tr><td>作業の設定</td><td>書く手伝いをする Claude Code への決まり</td><td>pjdhiro の手元</td><td>書く手伝いが、決まりを知らずに動く</td></tr>
<tr><td>ブラウザのアプリ</td><td>ページの JavaScript（目次・検索・図・スクリーナー）</td><td>読み手のブラウザ</td><td>図や検索が動かない。文は読める</td></tr>
<tr><td>作る・確かめるプログラム</td><td>原稿から HTML を作り、公開の前に確かめる</td><td>手元と GitHub Actions</td><td>ページを作れず、誤りが止まらない</td></tr>
</tbody>
</table></div>

🚧 工事中：システムとコンテナの図。

## ページの種類＝役（C4 のコンポーネント）

<!--OPEN-->

知識ベースの中のページを、コードの何に当たるかで十の役に分けます。役は C4 のコンポーネントに当てます。数は、日本語の公開ページ（HOME・読み物・原典の訳・試作）を、ページの印から数えたものです。

<div class="tablefit ks-stack"><table>
<thead><tr><th>役</th><th>コードのたとえ</th><th>数</th><th>例</th></tr></thead>
<tbody>
<tr><td>README</td><td>このサイトが何で、どう使うかの説明</td><td>10</td><td><a href="about.html">このサイトについて</a></td></tr>
<tr><td>目次</td><td>ファサード。中身のページを並べて指す。用語集も含む</td><td>18</td><td><a href="../index.html">HOME</a></td></tr>
<tr><td>やり方（手順書）</td><td>実装（関数の本体）。手順が書いてある</td><td>9</td><td><a href="psyche-asis.html">心の現状分析手法</a></td></tr>
<tr><td>標準ライブラリ</td><td>名前だけで、実装は無い。誰もが使う一般の語の意味を書く</td><td>62</td><td><a href="debt.html">負債とは</a></td></tr>
<tr><td>自作ライブラリ</td><td>同じく名前だけ。このサイトが立てた語・見立て・仮説</td><td>24</td><td><a href="falling.html">Falling とは</a></td></tr>
<tr><td>外部ライブラリ</td><td>外の著者の語と論を、そのまま持ち込んだもの。原典の訳など</td><td>30</td><td><a href="../translations/peirce-evolutionary-love-ja.html">パース「進化的な愛」を、日本語で読む</a></td></tr>
<tr><td>アダプタ</td><td>外の論や一般の語を、このサイトの切り口で使えるようにつなぐ</td><td>6</td><td><a href="mintzberg-schools.html">ミンツバーグの学派を、駆動源と創造の流れで見る</a></td></tr>
<tr><td>テストコード</td><td>使う前の条件、使いながら当てる問い、取り違え</td><td>8</td><td><a href="method-conditions.html">プロジェクト手法の適用条件</a></td></tr>
<tr><td>アプリ</td><td>実行できるプログラム。入力を受けて結果を返す</td><td>1</td><td><a href="stages-screener.html">ものの見方の広さスクリーナー</a></td></tr>
<tr><td>記録（ログ）</td><td>体験・作業・読書の記録</td><td>5</td><td><a href="breath-filter.html">聞こえていなかった呼吸の音</a></td></tr>
</tbody>
</table></div>

役を分ける大事な目は、手順があるかです。手順でなければ、どれだけ知識を書いても実行できません。ライブラリのページはやり方を書かず、やり方のページから呼ばれます。一方で、すでに実行している人にとっては、していることに付く共通の名前として役に立ちます。

標準ライブラリと自作ライブラリは、書き方の決まりが違います。標準の語には「これまでどう言われてきたか」があり、このサイトの読みを、その語のいくつもある実装の一つとして置きます。自作の語にはそれが無いので、どこから立てたかと、近い標準の語のどこを使い、どこが違うかを書きます。

役は、各ページの HTML の頭に `<meta name="pd-knowledge-type">` の印で書きます。英語版は元のページと同じ役です。転送・見つからないときのページなどは、役の外として `outside` を書きます。印の値は、公開の前の検査が決まりの一覧と照らします。

🚧 工事中：コンポーネントの図（役どうしの呼び出し。やり方がライブラリを呼ぶ、など）。

## ファイルと使われ方（UML）

<!--OPEN-->

UML では、ページの中身でなく、システムの仕組みと使われ方を描きます。公開ページは置かれるファイル（Artifact）、置き先は GitHub Pages、使う人（Actor）は読み手・LLM・pjdhiro・Claude と見ます。描く面は三つです。

<div class="tablefit cols-3"><table>
<thead><tr><th>面</th><th>使う語</th><th>描くこと</th></tr></thead>
<tbody>
<tr><td>ファイル</td><td>Artifact・Manifestation・Deployment</td><td>原稿の Markdown と雛形から HTML を作り、Pages に置く</td></tr>
<tr><td>使われ方</td><td>UseCase・Actor</td><td>読み手が得る結果ごとに一つ：入口を選ぶ・理解する・自分を測る・引用を原文で確かめる・AI に読ませる</td></tr>
<tr><td>ページどうし</td><td>Dependency・Usage・Abstraction</td><td>語を頼る・部品を呼んで組む・同じ中身の別の段や言語（英語版・やさしく読む版・まとめ・訳）</td></tr>
</tbody>
</table></div>

<details><summary>公開ページを、UML の語で分けた数</summary>

HOME・読み物・原典の訳と wiki を、ファイル・読み込む JavaScript・リンクで洗って分けました（2026-12-16）。一枚が二つ以上に入ることがあります。

<div class="tablefit ks-stack"><table>
<thead><tr><th>面</th><th>分け</th><th>決まり</th><th>数</th></tr></thead>
<tbody>
<tr><td>使われ方</td><td>Package（棚）</td><td>ページを束ね、名前の空間を与える。棚のページと HOME</td><td>10</td></tr>
<tr><td>使われ方</td><td>UseCase の起点（入口）</td><td>読み手か LLM が、ここから何をするかを選ぶ所</td><td>5</td></tr>
<tr><td>使われ方</td><td>UseCase「自分を測る」</td><td>読み手が答えて、結果を受け取る</td><td>1</td></tr>
<tr><td>使われ方</td><td>UseCase「束から選ぶ」</td><td>カードや升目を絞り込み、押して中身を出す</td><td>3</td></tr>
<tr><td>ファイル</td><td>Artifact と Manifestation</td><td>原稿と雛形から作るページ</td><td>184</td></tr>
<tr><td>ファイル</td><td>«Script»：動かして確かめる</td><td>その場で触って動かすコードを持つ</td><td>11</td></tr>
<tr><td>ファイル</td><td>«Script»：図を描く</td><td>そのページだけの図を描くコードを持つ</td><td>14</td></tr>
<tr><td>ファイル</td><td>Deployment の転送</td><td>今までの URL を今の場所へ送るだけのページ</td><td>2</td></tr>
<tr><td>ページどうし</td><td>Usage</td><td>一か所に書いた中身を、小窓で呼び出す側</td><td>9</td></tr>
<tr><td>ページどうし</td><td>Dependency の行き先</td><td>頼られるためにある概念ページ</td><td>46</td></tr>
<tr><td>ページどうし</td><td>Abstraction：英語版</td><td>同じ中身を別の言語で</td><td>15</td></tr>
<tr><td>ページどうし</td><td>Abstraction：やさしく読む・まとめ</td><td>同じ中身を別の段で</td><td>4</td></tr>
<tr><td>ページどうし</td><td>Abstraction：訳</td><td>原典の訳。引用の頼り先にもなる</td><td>28</td></tr>
<tr><td>ページどうし</td><td>Abstraction：wiki</td><td>知識の記録から作り直すページの群れ</td><td>1</td></tr>
</tbody>
</table></div>

</details>

論の概念は、UML のクラスにしません。クラスにすると、概念を属性と関連で閉じることになり、言葉で書ききれないものを書ききらない、というこのサイトの見方とぶつかります。概念どうしは、頼る（Dependency）の矢までにとどめます。

🚧 工事中：書く・確かめる・判定する・公開する、の流れの図。

## 一枚の中身の型（DITA）

<!--OPEN-->

DITA は、技術文書を型のある単位（topic）に分けて書く、OASIS の標準です。主な型は、何であるかに答える concept、どうやるかに答える task、事実をすぐ引ける reference、topic を束ねる map です。一枚のページは、型を持つ topic をいくつか束ねたものと見ます。

役と DITA の型は、別の目です。役はコードの何に当たるか、DITA の型は一枚がどの形で書かれているかを見ます。役ごとに一つの型を当てることはしません。見本のページを七枚選び、中身を読んで型を当てました。

<div class="tablefit ks-stack"><table>
<thead><tr><th>見本のページ</th><th>役</th><th>DITA の型</th><th>型の中の組み立て</th></tr></thead>
<tbody>
<tr><td><a href="../index.html">HOME</a></td><td>目次</td><td>map</td><td>棚を見出しにし、定義のカードと図は概要の concept として入れる</td></tr>
<tr><td><a href="debt.html">負債とは</a></td><td>標準ライブラリ</td><td>concept</td><td>使われ方・語の由来・一旦の定義などの節。一行の定義は用語集の型に分け、ほかのページから呼ぶ</td></tr>
<tr><td><a href="julia-potential.html">起業家の漸化式と、ジュリア集合</a></td><td>自作ライブラリ</td><td>concept</td><td>問い・仮説・組み直し。部ごとに一つの topic にし、map で並べる</td></tr>
<tr><td><a href="psyche-asis.html">心の現状分析手法</a></td><td>やり方</td><td>task（一般の task）</td><td>場面・五つの見方・対処へ。手順の段は、一つずつの手順の要素に分けず、本文と節で書く</td></tr>
<tr><td><a href="stages-screener.html">ものの見方の広さスクリーナー</a></td><td>アプリ</td><td>task（一般の task）</td><td>始める前に・答える・読み方</td></tr>
<tr><td><a href="../translations/peirce-evolutionary-love-ja.html">パース「進化的な愛」を、日本語で読む</a></td><td>外部ライブラリ</td><td>reference</td><td>段ごとの原文と訳の対と脚注。訳した人の解釈は別の concept にする</td></tr>
<tr><td><a href="about.html">このサイトについて</a></td><td>README</td><td>map</td><td>説明の段は concept、案内の段は見出しとリンク</td></tr>
</tbody>
</table></div>

心の現状分析手法は、問いの見出しで進む読み物の形で書いていますが、手順を述べるので task として受けます。七つの型は、どれも DITA の型を元に、このサイト向けに名を付け直したもの（特殊化）として組みます。

🚧 工事中：ほかのページへの当てはめと、型の名。DITA の型は、まだページの印にしていません。

## 置き先（C4 のデプロイ）

<!--OPEN-->

<div class="tablefit cols-3"><table>
<thead><tr><th>置き先</th><th>入るもの</th><th>例</th></tr></thead>
<tbody>
<tr><td>読み手の LLM エージェント</td><td>知識ベース。入れることがインストール</td><td>Claude・ChatGPT・Gemini のプロジェクト、「Claude に質問する」で開くチャット</td></tr>
<tr><td>Claude Code</td><td>原稿の置き場の上で、作業の設定と知識ベース</td><td>pjdhiro の手元</td></tr>
<tr><td>読み手のブラウザと GitHub Pages</td><td>Pages が知識ベースを配り、ブラウザでアプリが動く</td><td>—</td></tr>
<tr><td>GitHub Actions と手元</td><td>作る・確かめるプログラム</td><td>—</td></tr>
</tbody>
</table></div>

## 気になっていること

<!--OPEN-->

- 知識ベースは、LLM に読み込まれて、はじめて動く。web のアプリがサーバに置かれて動くのと同じ形と見れば、C4 のコンテナに収まる。自然言語をコードと見ることが前提になる。
- C4 のコンポーネントは、関わり合う働きのまとまり。役は型で分けたまとまりなので、たとえば標準ライブラリは、題材の関わりが薄いまま一つになる。全部のページに役があることを取って、役をコンポーネントにした。
- 人がブラウザで読むことは、C4 では使う人の矢として描くだけになる。人の使われ方は UML で描く。
- 役の境目は、今は粗い。その他が少なくなれば足りるとして、厳密さは後で詰める。

<details><summary>出典</summary>

出典：Simon Brown「C4 model」の [Abstractions](https://c4model.com/abstractions)・[Container](https://c4model.com/abstractions/container)（「a runtime boundary around some code that is being executed or some data that is being stored」）・[Component](https://c4model.com/abstractions/component)（「a grouping of related functionality encapsulated behind a well-defined interface」）・[Deployment diagram](https://c4model.com/diagrams/deployment) の各ページ／OMG「[Unified Modeling Language 2.5.1](https://www.omg.org/spec/UML/2.5.1/PDF)」（2017。Dependency と Usage は §7.7.3.1・§7.7.3.2、Package は §12.1、«Script» などの標準の型の印は表 22.1 を確認）／OASIS「[DITA Version 1.3 Part 3: All-Inclusive Edition, Errata 02](https://docs.oasis-open.org/dita/dita/v1.3/dita-v1.3-part3-all-inclusive.html)」（2018。concept は §3.10.1.1 の「answers the question "what is?"」、task は §3.10.2.1 の「A task answers the question of "how to?"」、reference は §2.7.1.2 の「quick access to fact-based information」、map は §2.2.2.1 の「DITA maps are documents that organize topics and other resources into structured collections of information.」、特殊化は §2.5.3）。日本語は Claude の訳

</details>
