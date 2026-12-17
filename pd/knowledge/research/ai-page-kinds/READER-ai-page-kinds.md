# サイトのページに種類を付ける：DITA・UML・C4 に当てて、AI と見直す

<!--下書き（2026-12-16〜・随時更新中）。分類「AI 協働のやり方」のノート。ノート集に新しいカテゴリ（仮の名：サイトの設計）を立てて置く。題・問い・骨組み（標準ごとに章を立てる）・使う材料は、材料帳（claude.ai の artifact）で pjdhiro が選んだ。選びは最終の決定ではなく、今は構想（骨組みの候補）と材料集めの段。ページの種類の設計は別のセッションで並行して進んでいる。ページの種類の決まりは今も作っている途中なので、調べやレビューが進むたびに、この下書きを書き直す。
まだ公開しない：HTML を生成しない。ノート集・HOME の棚・llms・sitemap に載せない。初めて出すかは pjdhiro が決める。
見本：AI 壁打ちを調査に使う（ai-kabeuchi）。決まり：docs/rules/structure.md の「やり方の紹介のページ」「ノート」。
公開の前にすること：出典を一件ずつ原典で照らす（UML の定義文・C4 の component と code の頁）。pjdhiro の見立てを本文で言い換えている所（標準と自作の違いのたとえ）は、本人の言葉で引くかを確かめる。UML の段は、設計図書の UML の章の直しが入ったら照らす。-->

<div class="reader-lead glow-card" id="pk-gist"><span class="reader-lead__label">ざっくりいうと</span>
<p>このサイトのページは、人が読むだけでなく、LLM（大規模言語モデル）に読み込ませて使うこともできます。人と LLM の両方が読むページを、どう分け、どんな決まりを付ければよいのか。このノートは、その問いに AI（Claude）と取り組んでいる途中の記録から、やり方を切り取ったものです。</p>
<p>芯は、ページを自然言語で書いたコードと見ることです。コードと見て種類を分け、ソフトウェアの設計で使われてきた三つの標準（DITA・UML・C4）に当てて、収まる所と収まらない所を見ています。</p>
</div>

<p class="reader-summary__title">概要</p>

<div class="reader-lead"><span class="reader-lead__label">問い</span>
人と LLM の両方が読むページを、どう分け、どんな決まりを付けるか。
</div>

<div class="reader-lead"><span class="reader-lead__label">今の答え</span>
<p>このサイトでは、ページを、人と LLM が読んで動かす自然言語のコードと見ています。コードのたとえで、ページを十の種類（README・目次・やり方・標準ライブラリ・自作ライブラリ・外部ライブラリ・アダプタ・テストコード・アプリ・記録）に分け、種類ごとに決まりを置きました。</p>
<p>分けた種類は、三つの標準に当てて見直しています。DITA は一枚のページの中身の型を、UML はファイルの関係と読み手の使われ方を、C4 は repo 全体の地図を受け持つ、という分担に落ち着きつつあります。</p>
<p>種類の案や標準の読みは Claude が出し、採るかは pjdhiro が決めています。種類はページの頭のナレッジタイプの印に書き、公開の前の検査で、印の抜けを止めています。</p>
</div>

<p class="reader-lead"><span class="reader-lead__label">注意</span>pjdhiro の実践の一事例です。ページの種類の決まりは作っている途中で、このノートも、そのつど書き直しています。</p>

## ページを、自然言語のコードと見る

<!--OPEN-->

<a id="pk-code"></a>このサイトの公開ページは、人がブラウザで読みます。同じページを、読み手が自分の LLM に読み込ませて、調べものや考えごとの相手にすることもできます（「[このサイトについて](about.html)」）。

### 読んで動かすシステムとして見る

そこで、サイト全体を、人か LLM がページを読んで情報を処理し、何かの作業を行うシステムとして見ることにしました。そのシステムのコードは、すでに自然言語で書かれています。ページは、人と LLM に向けて、コードを書くように書いている、という見方です。

書いている題材は、人の心や感情と呼ばれる所を中心にした、信号や情報の処理です。

### 種類を決め、種類ごとに決まりを置く

ページが増えると、どのページに何を書くかの決まりが、ページごとにばらばらになっていきます。そこで、リファクタリング（動きを変えずに、コードの組み立てを直すこと）として、ページの種類を決め、種類ごとに決まりを置くことにしました。種類は、頭で考えて決めず、今ある HTML を見ながら決めています。

この分け方は、いくつもある分け方の一つです。ページの決まりを分けたり、ページを管理したりするための、一つのフィルターとして持っています。

### 十の種類

コードのたとえで、ページを次のように分けています。この種類を、ナレッジタイプと呼んでいます。テストコードと記録は、まだ仮の種類です。どれにも当たらないページには「その他」を、転送のページや開発用の見本には「種類の外」を付けます。そのため、ページの頭のナレッジタイプの印の値は、十の種類にこの二つを足した十二です。今、その他は 0 枚です。

| 種類 | コードのたとえ |
|---|---|
| README | このサイトが何で、どう使うかの説明 |
| 目次 | ファサード（窓口）。ほかのページへの案内と並びだけを持つ。用語集もここ |
| やり方 | 関数の本体。行う動作の並び（手順）が書いてある |
| 標準ライブラリ | 一般の辞書にある語の意味。名前だけで、手順は持たない |
| 自作ライブラリ | このサイトが立てた語・見立て・仮説の意味 |
| 外部ライブラリ | 外の著者の語と論を、書き換えずに持ち込んだもの（原典の訳） |
| アダプタ | 外の論や一般の語を、このサイトの切り口で使えるようにつなぐもの |
| テストコード | 使う前の条件・使いながら当てる問い・取り違え（仮） |
| アプリ | 入力を受けて、結果を返すもの |
| 記録 | 体験・作業・読書のログ（仮） |

一つずつの見方は、次の段で補います。

### 標準と自作は、「これまでどう言われてきたか」で分かれる

標準ライブラリの語には、辞書・用例・研究で、これまでどう言われてきたかがあります。自作ライブラリの語には、それがありません。そこで、決まりも分けました。

- 標準ライブラリは、その語にはさまざまな実装がある、という態度で書きます。このサイトでの読みも、実装の一つとして並べます。
- 自作ライブラリは、どこから立てたか（体験と、切り出した理由）と、近い標準の語のどこを使い、どこが違うかを書きます。

<!--下の段は、設計図書に pjdhiro の見立てとして残っているもの。公開の前に、本人の言葉で引くか、この言い換えでよいかを確かめる-->
pjdhiro は、この違いを、Unix の系統ごとに同じ名前のコマンドの実装が違い、man（説明書）を読まないと分からないことにたとえています。標準ライブラリの語は、名前は誰もが使えますが、このサイトでの読みは、このサイトのページを読まないと分からない、という見立てです。

### 呼び出し先が入っていなければ、動かない

ページは、ライブラリのようなものとも見ています。ある概念の名前でやり方を書いても、呼び出す先が読み手の側に入っていなければ、名前で呼んでも動きません。たとえば「エフェクチュエーションをやる」と書いても、エフェクチュエーションの中身を知らない読み手には、何もできません。入っているかは、読み手（人か LLM）の側の話です。

### テストコードとアダプタ

- **テストコード**は、型チェック（使う前の条件）・テスト（使いながら当てる問い）・例外（取り違えや限界）を持つページです。自作の考えと他の人の考えに同じ場面を通して、重なる所と違う所から自作の輪郭を見る、差分テストも含めます。例は「[Vibe to Code と並べて見る、pjdhiro のやり方](vibe-to-code.html)」です。
- **アダプタ**は、外の論や一般の語を、このサイトの切り口で使えるようにつなぐページです。例は、経営学のミンツバーグの学派を、このサイトの切り口で並べ直したページや、「[人類の man](man.html)」です。

ページを種類で見ると、次は、ソフトウェアの設計で使われてきた標準に当てられるかが気になります。

## DITA：一枚の中身の型

<!--OPEN-->

<a id="pk-dita"></a>DITA は、技術文書を型のある単位（topic）に分けて書く、OASIS の標準です。型は、中身がどういう構造かで決まります。

| DITA の型 | 何に答えるか |
|---|---|
| concept | 「what is?」（それは何か）に答える |
| task | 「how to?」（どうやるか）に答え、何をどの順でするかを書く |
| reference | 事実をすぐ引けるようにする |
| map | topic を束ねて、構造のある集まりにする |

DITA には、決まった型をもとに新しい型を作る、特殊化（specialization）という仕組みもあります。

### DITA の型を足して、全部のページに当てる基準を決めた

<!--2026-12-17：設計図書 DESIGN-page-kinds.md §6「DITA の型」に合わせた。前の下書きは「見本の七枚まで・残りは決めていない」だった-->
十の種類は、ページがサイトの中で受け持つ役で分けています。DITA の型は、中身の構造で分けます。物差しが違うので、一つの種類に一つの型を当てることはしません。一枚に主の型を一つ当て、中に別の型の節があれば、内側の topic として書きます。

型は、DITA の特殊化の決まりに沿って足しました。

- 既にある型が中身に合うなら、その型をそのまま使うか、特殊化の元にします。
- 足した型は、元の型の意味を受け継ぎ、元の型の中の場所に意味の名を付け直すだけにします。
- 足すのは、同じ部分を持つページが何枚もある群だけです。一、二枚の群は元の型に残します。

足した型は十三です。たとえば、概念ページは concept を特殊化した型（pdTerm）、やり方のページは task を特殊化した型（pdPractice）、目次は map を特殊化した型（pdGuideMap）で受けます。どの足した型にも当たらないページは、concept や reference などの元の型に残します。

ページごとにどの型を当てるかは、基準を決めました。読み手が何かを行うのが主なら task の系、引くためのデータが主なら reference の系、理解のための説明が主なら concept の系、ページを並べて案内するのが主なら map の系、と分けてから、系の中で型を選びます。

DITA の型は、まだページの印にしていません。HTML を DITA の XML に書き換えることもしません。

### 訳と道具も、DITA の型で受けた

<!--2026-12-16：前の下書きは、原典の訳と動く道具を「DITA の型に収まらなかった」としていた。設計図書 DESIGN-page-kinds.md §6 で、訳は reference を、スクリーナーは task を特殊化した型で受けると決まったので、そちらに合わせた-->
はじめは、二つが DITA の型に収まらないと見ていました。原典の訳と、答えると結果が返るページ（「[ものの見方の広さスクリーナー](stages-screener.html)」）です。

当て直すと、二つとも DITA の型で受けられました。

- **原典の訳**：reference を特殊化した型で受けます。段ごとの原文と訳文を対にし、言語の属性（xml:lang）で分けます。訳注は脚注に置きます。
- **スクリーナー**：task を特殊化した型で受けます。始める前に・答える・読み方、の三つの段に当てました。

DITA は一枚の中身を描きますが、ページとページ、ページと読み手の関係は描きません。そこを、次の UML に描かせています。

## UML：ファイルの関係と、使われ方

<!--OPEN-->

<a id="pk-uml"></a>UML は、ソフトウェアの構造と振る舞いを図で書く記法です。はじめは、ページの中身を UML で描けないかと考えました。定義を読み直すと、ページの中身は DITA が受け持ち、UML には別の所を描かせるほうが合っていました。

### 描かせるもの

このサイトと repo を、本人の体験を言葉にして人と LLM に届ける、文書を作って公開するシステムと見ます。UML には、その仕組みと使われ方を描かせます。

| 面 | UML の語 | 描くこと |
|---|---|---|
| ファイル | Artifact（«Document»・«Script»）・«Derive»・Deployment | 原稿（Markdown）と雛形から HTML を作り、公開の場所に置く。ページが読み込む JavaScript |
| 使われ方 | UseCase・Actor・Package | 読み手と LLM が、入口から読む・自分を測る・束から選ぶ。棚はページを束ねる Package |
| ページどうし | Usage・Dependency・Abstraction（«Trace»・«Refine»） | 中身を呼んで組む（Usage）・語を頼る（Dependency）・英語版や訳（«Trace»）・まとめ（«Refine»） |

Artifact は、作る過程や運用で使われ、作られる、物としての情報（文書も含む）です。Manifestation は、Artifact がモデルの要素を具体的に形にしたものです。

<!--2026-12-17：前の下書きの「Class にすると概念を書ききることになる」は、UML の Model の定義に照らすと言い過ぎだった。材料帳の問い x3・x4 で、論の概念にも Class を使う（目的を添えて一面として）と決まった。設計図書 §8.4 と読み物 site-uml は 2026-12-17 にそろった（fa9931b12）。定義文は Eclipse UML2 の写しで読んだ所で、公開の前に OMG の本文と照らす-->
### 概念も、目的を添えて一面として描く

UML の定義では、モデルは、目的を持った抽象です。何を入れ、何を外すかは目的が決め、書くのは目的に関わる面だけです。そのため、論の概念（Love・恐れ・抱持など）を UML の Class で描いても、概念の全部を書ききることにはなりません。描くなら、どの目的で切り取った一面かを添えます。

Class の箱に名前と属性を並べると、読む人や LLM が、その一覧を概念の定義として受け取るおそれはあります。そこで、論の概念を Class で描くときは、どの目的で切り取った一面かを必ず添えます。たとえば、「[プロジェクトデザインのフロー](design-flow.html)」をクラス図で描きました。目的は、フローがどの部品でできていて、部品どうしが何を渡し合うかを一枚で見せることです。フローの本文は、円と箱を Being（状態）、矢印を Doing（振る舞い）と読んでいます。その読みに沿って、部品をクラスに、作業の四つを操作に、部品のあいだの矢印を関連に写しました。頭・心・身体がどう重なって動くかや、段の中で何が起きるかは描いていません。ほかの論の概念の図は、これから描きます（🚧 工事中）。

サイトの組み立ても、図を二枚描きました（「[UML で見る](site-uml.html)」。論の概念の図と合わせて三枚）。クラス図は、ページがどこから作られ、何を持ち、ほかの何を頼るかを見せます。ユースケース図は、誰が、このサイトと repo で何をするかを見せます。読み手と LLM は公開サイトを使い、Claude と pjdhiro は repo で原稿を作って公開します。どちらの図も一つの面で、ページの中身は描いていません。

UML はファイルと使われ方を描きますが、repo 全体が、どこで、何に入って動くかは、別の標準のほうが描きやすい所です。

## C4：repo 全体の地図

<!--OPEN-->

<a id="pk-c4"></a>C4 model は、Simon Brown が示した、システムを細かさの段で描き分ける方法です。段は、software system（システム）・container・component・code の四つです。

### LLM に入れて使うソフトウェアと見る

ページを自然言語のコードと見るなら、repo 全体は、LLM エージェントに読み込ませて使うソフトウェアと見られます。この見方で、C4 の四つの段に当てました（Claude の案で、pjdhiro が合うと判定しました）。

| C4 の段 | このサイトで当てるもの |
|---|---|
| software system | repo 全体 |
| container | 知識ベース（ページの本体）・作業の設定（Claude が読む指示）・ブラウザのアプリ（ページの JavaScript）・作る・確かめる script の四つ |
| component | ページの種類（十の種類） |
| code | 一枚ずつのページ |

C4 の container は、動いているコードか、置かれたデータを囲む、実行するときの境目です。知識ベースは、読み手の LLM に読み込まれて動きます。人はブラウザで読みます。

一つの標準でサイトの全部を描こうとすると、どこかで定義を広げすぎます。三つを並べると、受け持ちが見えてきました。

## 三つの受け持ちと、まだの所

<!--OPEN-->

<a id="pk-split"></a>今の分担は、次のとおりです。

| 標準 | 描かせるもの | 単位 |
|---|---|---|
| DITA | 一枚の中身の型と骨組み | ページ |
| UML | ファイルの関係と、読み手の使われ方 | ページとファイル |
| C4 | repo 全体の地図。何が何に入り、どこで動くか | repo 全体 |

### まだ読めていない所

- UML の型の印（ステレオタイプ）の説明文は、仕様の PDF にあり、まだ読めていません。
- ソフトウェアの設計の記述を定めた規格（ISO/IEC/IEEE 42010 など）は、本体が有料で、用語の定義だけを読んでいます。

### まだ決めていない所

- テストコードと記録の種類は、仮のままです。
- 決まりは作っている途中で、調べやレビューが進むたびに変わります。

## AI と人の役割

<!--OPEN-->

<a id="pk-role"></a>この見直しは、pjdhiro と Claude の協働で進めています（「[AI協働の進め方](ai-collab.html)」）。

### Claude が案を出し、pjdhiro が決める

Claude は、今のページを読んで、種類の見立て・仕分けの案・標準の原典の読みを出します。種類と決まりを採るかは、pjdhiro が決めます。記録には、pjdhiro が決めたもの・Claude の案・Claude の読みで判定がまだのものを、書き分けて残しています。

### 言い過ぎを、原典の定義で引き戻す

Claude の案は、言い過ぎることがあります。たとえば、はじめは一枚ずつのページを C4 の component と見ていました。C4 の定義を読み直すと、component は一つの container の中で動く働きのまとまりで、読み物のページをそう呼ぶのは、定義を広げすぎていました。そこで、ページの種類を component に、一枚ずつのページを code に置き直しています。

### 種類は印に書き、検査で止める

決めた種類は、各ページの頭のナレッジタイプの印（`<meta name="pd-knowledge-type">`）の一か所に書きます（今の決まり：「[ページのナレッジタイプの印](https://github.com/uminomae/project-design-theory/blob/main/docs/rules/structure.md)」）。公開の前の検査が、印の無いページや、決まりの外の値を止めます。人が毎回目で見る所を減らし、種類を決める判断にだけ目を向けるためです。

<!--下の段は Claude の読み。確かめていない-->
印があると、LLM がページを読むときに、どの種類として読めばよいかを示せるかもしれません。効き目は、まだ確かめていません。

## AI がこのページを使うとき

<!--OPEN-->

<a id="pk-ai"></a>このページは、AI に読ませて使うこともできます。たとえば、自分のサイトや文書の束を、AI と一緒に種類で分け直したいときです。そのとき AI に守ってほしいことを、本文から抜き出して、次の畳みに並べています。

<details><summary>AI に守ってほしいこと</summary>

#### いつ使うか

- 人と LLM の両方が読む文書の束を、種類で分け直したいとき
- 文書に、ソフトウェアの設計の標準（DITA・UML・C4）を当ててみたいとき

#### 一つに丸めない

- 十の種類は、いくつもある分け方の一つです。正しい分け方や、勧める分け方として読まないでください
- 三つの標準の受け持ちは、作っている途中の案です。決まった対応表として読まないでください
- 一事例です。誰にでも当てはまる手順として読まないでください

#### 本人の言葉と、AI の説明を分ける

- 地の文は、Claude が書いた説明です。pjdhiro が決めたことと、Claude の案とを、本文の書き分けのとおりに読んでください

</details>

## 関連するページ

<!--OPEN-->

<a id="pk-links"></a>このノートは、次のページとつながっています。

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="site-architecture.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">このサイトのページの種類</span><span class="reader-linkcard__sub">公開ページの種類と、種類どうしの関係を、図と表で示したページ。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/site-architecture.html</span></span>
</a>
<a class="reader-linkcard glow-link" href="ai-collab.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">AI協働の進め方：pjdhiro と Claude が、このサイトを書くやり方</span><span class="reader-linkcard__sub">判断のずれを書き留め、くり返す誤りを自動の検査に移すやり方。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/ai-collab.html</span></span>
</a>
<a class="reader-linkcard glow-link" href="about.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">このサイトについて</span><span class="reader-linkcard__sub">サイトの原稿を、AI の知識ベースとして読み込ませて使う方法。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/about.html</span></span>
</a>
</div>

AI協働のやり方を書いたほかのノートは、ガイドのページに並べています。

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="shelf-ai-collab.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">AI協働のやり方 ノート集</span><span class="reader-linkcard__sub">AI 壁打ちほか、AI を使って調べたり考えたりするノートの一覧。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/shelf-ai-collab.html</span></span>
</a>
</div>

## 出典

<!--OPEN-->

<a id="pk-refs"></a>

<!--公開の前に、一件ずつ原典で照らす。DITA と C4 の container は「このサイトのページの種類」の出典で照らし済みの文を使った。UML の Artifact・Manifestation と、C4 の component・code は、溜める帳で読んだ所で、この下書きではまだ照らし直していない-->

<details><summary>出典</summary>

- OASIS. DITA Version 1.3 Part 3: All-Inclusive Edition, Errata 02（2018。[本文](https://docs.oasis-open.org/dita/dita/v1.3/dita-v1.3-part3-all-inclusive.html)。concept は §3.10.1.1 の「answers the question "what is?"」、task は §3.10.2.1 の「A task answers the question of "how to?" by telling the user precisely what to do and the order in which to do it.」、map は §2.2.2.1 の「DITA maps are documents that organize topics and other resources into structured collections of information.」、reference は §2.7.1.2 の「quick access to fact-based information」、特殊化は §2.5.3.1 の「Specialization allows information architects to define new kinds of information.」、訳は §2.4.6.1 の xml:lang）
- OMG. Unified Modeling Language 2.5.1（2017。[仕様のページ](https://www.omg.org/spec/UML/2.5.1/About-UML)。Artifact・Manifestation・Abstraction・UseCase の定義は、機械可読版 UML.xmi の定義文。🚧 照らし直しは工事中）
- Simon Brown. C4 model（[Container のページ](https://c4model.com/abstractions/container)：「A container is essentially a runtime boundary around some code that is being executed or some data that is being stored.」。[abstractions](https://c4model.com/abstractions)：component は「a grouping of related functionality encapsulated behind a well-defined interface」。🚧 code の頁の照らし直しは工事中）

</details>
