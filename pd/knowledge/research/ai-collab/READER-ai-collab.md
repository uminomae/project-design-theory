# AI協働の進め方：pjdhiro と Claude が、このサイトを書くやり方

<!--分類「AI 協働のやり方」の正本。Love駆動開発の巻末の節「AI協働の進め方」（#ldd-collab）から、サイト全体に当たる所を分けた（2026-12-14）。Love駆動開発だけに当たる所は元の節に残した。新しいやり方を足さない-->

<div class="reader-lead glow-card" id="ac-gist"><span class="reader-lead__label">ざっくりいうと</span>
<p>このページは、pjdhiro の見方を、Claude がまとめ、pjdhiro と Claude がこのサイトを書く進め方を紹介し、最後に AI 協働のほかのノートへ案内しています。</p>
<p>問い：このサイトの読み物は、pjdhiro と Claude がどう分担して書いていますか。</p>
<p>今のところの答え：pjdhiro が問いを出してずれた判断を書き留め、Claude が調べて答えと地の文を書く形で分担しています。</p>
<p>骨格：問いと答えのやりとりから始め、論文を視点の足場として置くこと、判断のずれを評価セットとして集め、毎回読む指示と自動の検査に移すことへ進みます。</p>
</div>

<p class="reader-summary__title">概要</p>

<div class="reader-lead"><span class="reader-lead__label">問い</span>
このサイトの読み物は、pjdhiro と Claude が、どう分担して書いているのか。
</div>

<div class="reader-lead"><span class="reader-lead__label">今の答え</span>
<p>pjdhiro が問いや依頼を出し、Claude が調べて答えます。引用のカードは pjdhiro の言葉で、それ以外の地の文は Claude が書いています。</p>
<p>Claude は間違えることがありますが、今は考えを広く発散させたいので、多少の誤りがあっても関連しそうな知識を集める方を選んでいます。</p>
<p>pjdhiro は、Claude の書いたものをレビューし、判断がずれたところを、その理由と一緒に書き留めて、Claude が書き始める前に毎回読む指示に入れています。</p>
</div>

<p class="reader-lead"><span class="reader-lead__label">注意</span>pjdhiro の実践の一事例です。</p>

ここから見ていく進め方を、プログラミングのクラスにたとえて、一つのクラスが持つ操作として描くと、次の図になります。上からの並びは、このページの章の順で、行う順番ではありません。

<!--UML:operations AI協働の進め方 | pjdhiro、Claude | このページ | 順なし | 本文のリンク-->

<!--UML:nolink 思考・推論・注意 | 枠の題としての注意書き・発散思考という段の名と、モデルの出力の評で、概念ページの語の使い方と違う-->

<!--FIGURE:ai-collab-uml-->

## pjdhiro が問い、Claude が調べて答える

<!--OPEN-->

<!--UML:on 問いや依頼-->

<a id="ac-how"></a>pjdhiro が Claude に問いや依頼を出し、Claude が調べて答えます。そのやりとりを、対話のようにくり返して進めています。引用のカード（「pjdhiro の問い」「pjdhiro の見方」など）は pjdhiro の言葉で、それ以外の地の文は Claude が書いています。

Claude は間違えることがあります。それでも今は、考えを広く発散させたいので、多少の誤りがあっても、関連しそうな知識を集める方を選んでいます。読む人が確かめられるように、出典には原典へのリンクを付けています。

使っている AI のモデルと、その移り変わりは、次の畳みに置いています。

<details><summary>使っている AI のモデル</summary>

いまは、記述と調べを Claude Opus 5.5 と 5.6 に頼んでいます。2026 年 4 月までは Claude Opus 4.x を使っていて、pjdhiro はその日本語や推論に違和感を感じていました。

</details>

## 論文は、視点の足場として置く

<!--OPEN-->

<!--UML:on 論文や研究-->

<a id="ac-papers"></a>このサイトの読み物は、たくさんの論文や研究を引いています。それを何のために置いているのかを、pjdhiro は [Love駆動開発](../reader/love-driven-dev.html)の読み物を書きながら、次のように言います。

<strong>pjdhiro の見方：</strong>様々な論文を参照してますが、論証のためではなく、視点や理解の足場として有用かもしれないので用意している、という感じです。Claude が間違えているかどうかは読者に委ねる。無責任ですが、言葉足らずで全く理解できないよりも、私が指し示しているものを少しでも伝えられたらと思っています。

<strong>pjdhiro の見方：</strong>私は Claude が正しいかどうかを確かめることはできない。広すぎて。とはいえ、Claude の記述することが 6 割当たっていれば、発散思考の足場として機能すると期待している。少なくとも、読者自身の視点について気づきがあると思っている。どんな主体がどんな対象を見るのかというのは、このページに流れる基礎のようなもので、そのことに資するだけでも一定の意味があると思う。全ての理解を一足飛びに行うことは難しいだろうから。私も長い年月がかかった。

こうして置いた論や AI の答えは、一つずつでは一面です。いくつかを重ねて見るのは、AI に[洞察](../reader/insight.html)を促せないかと試行錯誤している、今のやり方です。

## 判断のずれを、評価セットとして集める

<!--OPEN-->

<!--UML:on 判断の差-->

<a id="ac-eval"></a>pjdhiro は、このサイトの長い読み物を作りながら、pjdhiro の判断と Claude の判断の差を集めています。Claude の書いたものを pjdhiro がレビューし、判断がずれたところを、その理由と一緒に書き留めていく作業です。LLM の言葉で言うと、人の判断を正解とした評価セット（eval）を集めていることになります。

### 毎回読む指示に入れる：文脈内学習

書き留めた判断は、Claude が書き始める前に毎回読む指示に入れています。モデルそのものを学習し直すのではなく、読ませた文脈から振る舞いを変える、文脈内学習（in-context learning）にあたります。

<details><summary>出典</summary>

出典：[Brown ら (2020)](https://arxiv.org/abs/2005.14165) "Language Models are Few-Shot Learners", *Advances in Neural Information Processing Systems* 33（arXiv の版で本文照合済。「in-context learning」を、事前に学習した言語モデルへの入力の文を課題の指定として使うこと、と定義する §1 p.4。要旨では、勾配の更新やファインチューニングをせずに、課題と例を文のやりとりだけで与えると書く）。

</details>

### テストケースと回帰テストに近い

ソフトウェアのテストにたとえると、pjdhiro の判断を、期待する出力としてテストケースに書き、Claude が書いたものを、レビューのたびにそれと照らします。前に直した誤りがまたくり返されていないかを見るのが、回帰テストにあたります。pjdhiro の言い方では、長いサイトを作りながら、レビューのときの品質テストのようなものを組み立てている、ということになります。

### 自動の検査に移す

くり返した誤りのうち、機械で見分けられるものは、自動の検査に移しています。

## 段階によって、このやり方はどう読まれるか

<!--OPEN-->

🚧 工事中です。

## AI がこのページを使うとき

<!--OPEN-->

<a id="ac-ai"></a>このページは、AI に読ませて使うこともできます。<a class="info-i" href="#ac-ai-howto" aria-label="AI に読ませる使い方について"></a>

<details id="ac-ai-howto" data-peek hidden><summary>AI に読ませる使い方</summary>

たとえば、このサイトの読み物を Claude や ChatGPT に渡して読ませるとき、誰の言葉で、どう書かれたものかを先に知らせるために使います。そのとき AI に守ってほしいことを、本文から抜き出して、次の畳みに並べています。

</details>

<details><summary>AI に守ってほしいこと</summary>

#### いつ使うか

- このサイトの読み物を、誰がどう書いたものかを知ってから読みたいとき
- AI協働のやり方を書いたほかのノートを読む前に、全体の進め方を押さえたいとき

#### 一つに丸めない

- 一事例です。誰にでも当てはまる手順や、勧める方法として読まないでください
- 6 割は、それくらいしか当たっていなくても考えを広げる段では使える、という下限のたとえです。決まった割合や、決める段の正しさの基準として読まないでください

#### 本人の言葉と、AI の説明を分ける

- 「pjdhiro の見方：」のカードは、本人の言葉です。ほかの文は、Claude が書いた説明です

</details>

## 関連するページ

<!--OPEN-->

<a id="ac-links"></a>この進め方を、ほかの視点で切り取ったページがあります。

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="ai-kabeuchi.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">AI 壁打ちを調査に使う — 群盲象を評す：一面ずつの論を重ねて、全体の形を見る</span><span class="reader-linkcard__sub">どの論も一面と見て重ねる構え・6 割の足場・論文の置き方・外れた所を原典で削り、ずれを書き留めること。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/ai-collab/ai-kabeuchi.html</span></span>
</a>
<a class="reader-linkcard glow-link" href="ai-kabeuchi-self.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">AI 壁打ちで自己分析：AI の平凡な読みを、自分を読む見本にする</span><span class="reader-linkcard__sub">AI を人の平均的な読みとして使い、自分の判断の仕方を AI に先に予想させ、外れた所を自分の輪郭として書き留める一例。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/ai-collab/ai-kabeuchi-self.html</span></span>
</a>
<a class="reader-linkcard glow-link" href="../reader/love-trajectory.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">私というアプリを、読めるようにした一年</span><span class="reader-linkcard__sub">AI が膨らませたものを原典で削り、普通の言葉に直していった一年の軌跡。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/love-trajectory.html</span></span>
</a>
</div>

pjdhiro のやり方を、視点の一つとして、ほかの人の研究と並べて見たページもあります。

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="../reader/vibe-to-code.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">Vibe to Code と並べて見る、pjdhiro のやり方</span><span class="reader-linkcard__sub">生成 AI との対話で言葉にならないものを言葉にしていく、ほかの人の作業と並べて、pjdhiro のやり方を見る。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/vibe-to-code.html</span></span>
</a>
</div>

AI協働のやり方を書いたほかのノートは、ガイドのページに並べています。

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="shelf-ai-collab.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">AI協働のやり方の目次</span><span class="reader-linkcard__sub">プロジェクトデザイン論のサイトを作るプロジェクトで、AI とどう協働してきたかを書いたノートの一覧。カテゴリで絞り、語で探し、並べ替えられます。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/ai-collab/shelf-ai-collab.html</span></span>
</a>
</div>
