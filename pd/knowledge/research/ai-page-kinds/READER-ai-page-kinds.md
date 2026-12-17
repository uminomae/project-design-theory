# サイトのページに種類を付ける：DITA・UML・C4 に当てて、AI と見直す

<!--下書き（2026-12-16〜・随時更新中）。分類「AI 協働のやり方」のノート。ノート集に新しいカテゴリ（仮の名：サイトの設計）を立てて置く。題・問い・使う材料・位置付けは、材料帳（claude.ai の artifact）で pjdhiro が選んだ。選びは最終の決定ではなく、今は構想と材料集めの段。ページの種類の設計は別のセッションで並行して進んでいる。
位置付け（2026-12-17 に選んだ）：ほかの AI協働のノートとそろえ、置き場は本体（src）、働きはやり方（proc）、文責は pjdhiro-view、DITA の主の型は pdPractice。骨組みは手順の段にし、標準ごとの中身は設計の文書の四枚（site-knowledge-type・site-dita・site-uml・site-c4）にリンクで任せる。HTML を作るときは、この三つの印を雛形に書く。
まだ公開しない：HTML を生成しない。ノート集・HOME の棚・llms・sitemap に載せない。初めて出すかは pjdhiro が決める。
見本：AI 壁打ちを調査に使う（ai-kabeuchi）。決まり：docs/rules/structure.md の「やり方の紹介のページ」「ノート」、設計書 DESIGN-page-kinds.md §6「やり方」。
公開の前にすること：出典を一件ずつ原典で照らす（UML の Model の定義文を OMG の本文で・C4 の component と code の頁）。pjdhiro の見立てを本文で言い換えている所（標準と自作の違いのたとえ）は、本人の言葉で引くかを確かめる。設計書が変わったら、手順 2〜5 の事実を照らす。-->

<div class="reader-lead glow-card" id="pk-gist"><span class="reader-lead__label">ざっくりいうと</span>
<p>このサイトのページは、人が読むだけでなく、LLM（大規模言語モデル）に読み込ませて使うこともできます。人と LLM の両方が読むページを、どう分け、どんな決まりを付ければよいのか。このノートは、その問いに AI（Claude）と取り組んできたやり方を、手順の形に切り取ったものです。</p>
<p>芯は、ページを自然言語で書いたコードと見ることです。コードと見て種類を分け、ソフトウェアの設計で使われてきた三つの標準（DITA・UML・C4）に当てて、収まる所と収まらない所を拾っています。</p>
</div>

<p class="reader-summary__title">概要</p>

<div class="reader-lead"><span class="reader-lead__label">問い</span>
人と LLM の両方が読むページを、どう分け、どんな決まりを付けるか。
</div>

<div class="reader-lead"><span class="reader-lead__label">今の答え</span>
<p>このサイトでは、五つの手順で進めています。ページを自然言語のコードと読み替える。しっくり感で、試しに種類を分ける。外の標準をそのまま当て、収まらない所を拾う。言い過ぎを、原典の定義で引き戻す。決めたことを印に書き、検査で止める。</p>
<p>見立てと案は Claude が出し、採るかは pjdhiro が決めています。種類は、作りながら何度も組み替わりました。今も組み替わる途中です。</p>
</div>

<p class="reader-lead"><span class="reader-lead__label">注意</span>pjdhiro の実践の一事例です。ページの種類の決まりは作っている途中で、このノートも、そのつど書き直しています。</p>

## 始める前に

<!--OPEN-->

<a id="pk-before"></a>この手順が要るのは、ページが増え、どのページに何を書くかの決まりが、ページごとにばらばらになってきたときです。このサイトでは、同じページを、人がブラウザで読み、読み手が自分の LLM に読み込ませて使うこともできます（「[このサイトについて](about.html)」）。読み手が二通りあると、ばらばらな決まりは、読み違いのもとになります。

手順の前に、三つが要ります。

- **AI と協働する土台**：判断のずれを書き留めて毎回読む指示に入れ、くり返す誤りを自動の検査に移す、という進め方です（「[AI協働の進め方](ai-collab.html)」）。この手順は、その上で動いています。
- **決める人**：種類と決まりを採るかを決める人が一人いることです。このサイトでは pjdhiro です。AI は案を出し、決めはしません。
- **原典を読める道**：外の標準は、解説記事でなく、標準そのものの本文を読みます。手順 4 で、言い過ぎを引き戻す元になります。

## 手順 1：ページを、自然言語のコードと読み替える

<!--OPEN-->

<a id="pk-code"></a>先に、何のシステムかを置きます。このサイトでは、人か LLM がページを読んで情報を処理し、何かの作業を行うシステムと見ました。そのシステムのコードは、すでに自然言語で書かれています。ページは、人と LLM に向けて、コードを書くように書いている、という見方です。

書いている題材は、人の心や感情と呼ばれる所を中心にした、信号や情報の処理です。

この見方に立つと、ページの整理は、リファクタリング（動きを変えずに、コードの組み立てを直すこと）になります。ページの種類を決め、種類ごとに決まりを置きます。

ページは、ライブラリのようなものとも見ています。ある概念の名前でやり方を書いても、呼び出す先が読み手の側に入っていなければ、名前で呼んでも動きません。たとえば「エフェクチュエーションをやる」と書いても、エフェクチュエーションの中身を知らない読み手には、何もできません。入っているかは、読み手（人か LLM）の側の話です。

## 手順 2：しっくり感で、試しに種類を分ける

<!--OPEN-->

<a id="pk-kinds"></a>種類は、頭で考えて決めず、今ある HTML を見ながら決めます。Claude が今のページを洗って見立てを出し、pjdhiro がしっくりくるかで決めます。この種類を、ナレッジタイプと呼んでいます。

ナレッジタイプは、試しながら定める分け方です。いくつもある分け方の一つで、ページの決まりを分け、ページを管理するための、一つのフィルターとして持っています。自由に組み替えてよく、今は雑に分けて、どれにも当たらないページが少なければ足りる、としています。

### 置き場と働きの、二つの層

今は、二つの層で分けています。先に置き場を決め、次に、その置き場の中での働きを決めます。意味は「置き場 × 働き」の組で読みます。

| 層 | 分けるもの | 値 |
|---|---|---|
| 置き場 | サイト全体の、どの部分か | 説明・設計の文書・本体・道具・外 |
| 働き | 置き場の中で、何をするページか | 目次・やり方・標準ライブラリ・自作ライブラリ・外部ライブラリ・アダプタ・テストコード・記録（ほかに、その他・種類の外） |

働きは、コードのたとえで名付けました。たとえば、目次はファサード（窓口）、やり方は関数の本体、テストコードは使う前の条件と取り違えです。同じ働きでも、置き場で意味が変わります。設計の文書 × テストコードは、外の物差しでサイトを点検するページです。説明 × テストコードは、読む前に当てる取り違えの注意です。種類ごとの意味と例は「[ナレッジタイプ：ページをコードの部品にたとえる](site-knowledge-type.html)」にあります。

### 問いを全部当て、迷う例は人が決める

一枚をどの働きに入れるかは、働きごとの問いを全部当てて決めます。最初に「はい」になった問いで止めません。「はい」が二つ以上なら、ページの冒頭の問いと答えがどちらに向いているかで吟味します。それでも決まらなければ、迷う例として pjdhiro に聞きます。

分ける大事な視点は、手順があるかです。手順でなければ、どれだけ知識を書いても実行できない、という前提を置いています。

### 標準と自作は、「これまでどう言われてきたか」で分かれる

語の意味を書くページは、二つに分けました。標準ライブラリの語には、辞書・用例・研究で、これまでどう言われてきたかがあります。自作ライブラリの語には、それがありません。そこで、決まりも分けました。

- 標準ライブラリは、その語にはさまざまな実装がある、という態度で書きます。このサイトでの読みも、実装の一つとして並べます。
- 自作ライブラリは、どこから立てたか（体験と、切り出した理由）と、近い標準の語のどこを使い、どこが違うかを書きます。

<!--下の段は、設計図書に pjdhiro の見立てとして残っているもの。公開の前に、本人の言葉で引くか、この言い換えでよいかを確かめる-->
pjdhiro は、この違いを、Unix の系統ごとに同じ名前のコマンドの実装が違い、man（説明書）を読まないと分からないことにたとえています。標準ライブラリの語は、名前は誰もが使えますが、このサイトでの読みは、このサイトのページを読まないと分からない、という見立てです。

### 文責も、別の印で分ける

種類とは別に、文責も分けています。そのページに、pjdhiro のチェックがどの程度入っているかの物差しです。pjdhiro の見方か、pjdhiro の問いに Claude が答えたものか、Claude が頼まれて書いたものか、などを値にしています。pjdhiro の判断が入るたびに書き換えます。

## 手順 3：外の標準をそのまま当て、収まらない所を拾う

<!--OPEN-->

<a id="pk-std"></a>分けた種類は、ソフトウェアの設計で使われてきた標準に当てて見直します。合うかを先に審査せず、そのまま当てます。収まらない所は、標準と、このサイトの分け方の、どちらを直すかの材料として拾います。

同じファイルにも、見る目的はいくつもあります。一つの標準に全部を負わせず、標準ごとにシステムを読み替えて描きます。

| 標準 | システムを何と読むか | 描かせるもの | 当てたページ |
|---|---|---|---|
| DITA 1.3 | 読み手に伝える技術文書の集まり | 一枚の中身の型と骨組み | 「[DITA で見る：一枚の中身の型](site-dita.html)」 |
| UML 2.5.1 | 文書を作って公開するシステム | ファイルの関係・使われ方・ページどうしの関係 | 「[UML で見る：ファイルと使われ方](site-uml.html)」 |
| C4 | LLM エージェントに入れて使うソフトウェア | 何が何に入り、どこで動くか。単位は repo 全体 | 「[C4 で見る：何が何に入り、どこで動くか](site-c4.html)」 |

標準どうしで、使う人や置き場の語がそろわなくても、食い違いとはしません。たとえば、C4 では LLM はページを動かす機械で、UML では使う人です。食い違いと見るのは、一つの標準の中でそろわないときと、事実の誤りだけです。

収まらない所は、標準を広げる前に、標準の仕組みで受けられないかを先に見ます。DITA では、決まった型をもとに新しい型を作る特殊化（specialization）で、型を足しました。たとえば、やり方のページは task を特殊化した型で受けます。UML は、標準の印（Standard Profile）で足りていて、今は足す印がありません。C4 は段を足さず、component を「ナレッジタイプ」と読み替える所だけを広げました。

## 手順 4：言い過ぎを、原典の定義で引き戻す

<!--OPEN-->

<a id="pk-pullback"></a>AI の案は、標準の語を広げすぎることがあります。標準の本文に戻って、定義の範囲に引き戻します。このサイトでは、三度ありました。

- **C4 の component**：はじめは、一枚ずつのページを C4 の component と見ていました。C4 の定義では、component は、よく定めた窓口の奥にまとめた、関わり合う働きのまとまりです。読み物のページをそう呼ぶのは、定義を広げすぎていました。そこで、ナレッジタイプを component に、一枚ずつのページを code に置き直しました。
- **UML の Class**：はじめは、論の概念（Love・恐れ・抱持など）を Class で描くと、概念を属性と関連で書ききることになる、と見ていました。UML の定義では、モデルは目的を持った抽象で、何を入れ、何を外すかは目的が決めます。そこで、論の概念にも Class を使い、図ごとに目的を添えて、概念の一面として描くことにしました。
- **DITA に型が無い**：はじめは、原典の訳と、答えると結果が返るページ（「[ものの見方の広さスクリーナー](stages-screener.html)」）は、DITA の型に収まらないと見ていました。当て直すと、訳は reference を、スクリーナーは task を特殊化した型で受けられました。

引き戻しは、AI が自分で気づくとは限りません。このサイトでは、pjdhiro の問い返しを受けて、Claude が原典を読み直して確かめました。

## 手順 5：決めたことを印に書き、検査で止める

<!--OPEN-->

<a id="pk-mark"></a>決めた種類は、各ページの頭の印の一か所に書きます。置き場・働き（ナレッジタイプ）・文責の三つです（今の決まり：「[ページのナレッジタイプの印](https://github.com/uminomae/project-design-theory/blob/main/docs/rules/structure.md)」）。公開の前の検査が、印の無いページや、決まりの外の値を止めます。人が毎回目で見る所を減らし、種類を決める判断にだけ目を向けるためです。

決めたことの正本は、設計の文書一つに置きます。公開ページはその写しで、決めたら同じ変更で両方を直します。ページの枚数は文書に書かず、印から道具で数えます。

DITA の型と UML の分類は、まだ印にしていません。今は、ファイルと本文から読んでいます。

<!--下の段は Claude の読み。確かめていない-->
印があると、LLM がページを読むときに、どの種類として読めばよいかを示せるかもしれません。効き目は、まだ確かめていません。

## この構えが働く条件と、まだの所

<!--OPEN-->

<a id="pk-limits"></a>ここからは、このサイトの材料から Claude が読んだ、この手順が働く条件と取り違えです。

- **種類は答えでない**：ナレッジタイプは、しっくり感で試しに置いた分け方です。正しい分け方として固めると、組み替えが止まります。このサイトでは、一日のうちに名前と印が何度も替わりました。
- **標準に合わせることを目的にしない**：標準は、名前と決まりを付けるための語彙として借ります。厳密に合わせることは目的にせず、収まらない所は書いておきます。
- **決めるのは人**：AI の案を、そのまま決めにしません。このサイトでは、Claude が見方の規約から引いた判断を、pjdhiro の決めと取り違えていたことがありました（手順 4 の UML の Class）。
- **一事例**：このサイトの題材とページの数での一例です。

まだの所です。

- テストコードと記録の一枚ずつの仕分けは、仮（Claude の仕分け）のままです。
- 論の概念のクラス図と、書く→検査→判定→公開の流れの図（UML の Activity）は、🚧 工事中です。
- 種類を付けて、読み手（人と LLM）にとって何が良くなったかは、まだ測っていません。
- UML の型の印の説明文のうち仕様の PDF にあるものと、設計の記述の規格（ISO/IEC/IEEE 42010 など）の本体は、まだ読めていません。

## AI がこのページを使うとき

<!--OPEN-->

<a id="pk-ai"></a>このページは、AI に読ませて使うこともできます。たとえば、自分のサイトや文書の束を、AI と一緒に種類で分け直したいときです。そのとき AI に守ってほしいことを、本文から抜き出して、次の畳みに並べています。

<details><summary>AI に守ってほしいこと</summary>

#### いつ使うか

- 人と LLM の両方が読む文書の束を、種類で分け直したいとき
- 文書に、ソフトウェアの設計の標準（DITA・UML・C4）を当ててみたいとき

#### 一つに丸めない

- ナレッジタイプは、いくつもある分け方の一つです。正しい分け方や、勧める分け方として読まないでください
- 三つの標準の受け持ちは、作っている途中の案です。決まった対応表として読まないでください
- 一事例です。誰にでも当てはまる手順として読まないでください

#### 何を返すか

- 標準の語を使うときは、標準の本文の定義の範囲で使います。広げて使うときは、どこを広げたかを書きます
- 種類の案は、案として返します。決めるのは使う人です

#### 本人の言葉と、AI の説明を分ける

- 地の文は、Claude が書いた説明です。pjdhiro が決めたことと、Claude の案とを、本文の書き分けのとおりに読んでください

</details>

## 関連するページ

<!--OPEN-->

<a id="pk-links"></a>手順 2・3 の中身は、次の設計の文書にあります。

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="site-architecture.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">このサイトのページの種類</span><span class="reader-linkcard__sub">ナレッジタイプと三つの標準で、このサイトを描いたページの入口。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/site-architecture.html</span></span>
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

<!--公開の前に、一件ずつ原典で照らす。DITA は原典の節を照らし済み。UML の Model の定義は Eclipse UML2 の写し（UML.metamodel.uml）で読んだ所で、OMG の本文とはまだ照らしていない。C4 の component・code は、溜める帳で読んだ所-->

<details><summary>出典</summary>

- OASIS. DITA Version 1.3 Part 3: All-Inclusive Edition, Errata 02（2018。[本文](https://docs.oasis-open.org/dita/dita/v1.3/dita-v1.3-part3-all-inclusive.html)。task は §3.10.2.1 の「A task answers the question of "how to?" by telling the user precisely what to do and the order in which to do it.」、reference は §2.7.1.2 の「quick access to fact-based information」、特殊化は §2.5.3.1 の「Specialization allows information architects to define new kinds of information.」）
- OMG. Unified Modeling Language 2.5.1（2017。[仕様のページ](https://www.omg.org/spec/UML/2.5.1/About-UML)。Model の定義文「It is an abstraction of the physical system, with a certain purpose. This purpose determines what is to be included in the model and what is irrelevant.」。標準の印は §22 の表 22.1。🚧 OMG の本文との照らし直しは工事中）
- Simon Brown. C4 model（[abstractions](https://c4model.com/abstractions)：component は「a grouping of related functionality encapsulated behind a well-defined interface」。🚧 code の頁の照らし直しは工事中）

</details>
