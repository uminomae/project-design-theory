# AI 壁打ちのやり方の一例：6 割当たっていれば、発散思考の足場にする

<!--分類「AI 協働のやり方」の単発の記事。検索の語（ai 壁打ち やり方）と読む人の興味に合わせた視点で、repo にあるものと、そこで引いた出典だけから組む（stance.md 2-7・2026-12-13）。新しいやり方を足さない-->

<div class="reader-lead glow-card" id="kb-gist"><span class="reader-lead__label">ざっくりいうと</span>
<p>AI に問いを投げ、返ってきた答えを受けて考えを広げる。いわゆる AI 壁打ちを、調べることや知ることに使う一例です。このサイトを作ってきた pjdhiro のやり方から切り取りました。</p>
<p>芯は、AI の答えに全部の正しさを求めず、6 割当たっていれば考えを広げる足場になる、と見る構えです。外れた所は、原典に当たって削り、ずれを書き留めて次に生かします。</p>
<p>勧める方法としてではなく、一つの事例として読んでください。</p>
</div>

<p class="reader-summary__title">概要</p>

<div class="reader-lead"><span class="reader-lead__label">問い</span>
AI の答えが正しいかを確かめきれないとき、AI 壁打ちを、調べることや知ることに、どう使えるか。
</div>

<div class="reader-lead"><span class="reader-lead__label">今の答え</span>
pjdhiro は、Claude の書くことが 6 割当たっていれば、発散思考の足場として働く、と見ています。<!--出どころ:decisions 2026-12-13-->多少の誤りがあっても関連しそうな知識を広く集め、論文も、論証のためでなく視点の足場として置きます。外れた所は、出典に原典へのリンクを付けて読む人にも確かめられるようにし、原典に根拠の無い枠組みは削り、判断のずれは書き留めて、Claude が毎回読む指示に入れています。ずれは、消すだけのものでなく、自分の言葉を見直す手がかりにもなります。
</div>

<p class="reader-lead"><span class="reader-lead__label">注意</span>pjdhiro の実践の一事例です。引用のカードが pjdhiro の言葉で、ほかの文は Claude が書いています。このページは、このサイトの原稿と規約にあるものと、そこで引いた出典だけで組んでいます。</p>

## このページでいう AI 壁打ち

<a id="kb-what"></a>このページでは、AI に問いを投げ、返ってきた答えを受けて次の問いを投げる、そのくり返しで自分の考えを確かめたり広げたりすることを、AI 壁打ちと呼びます。

このサイトの読み物の多くは、その壁打ちの形のまま書かれています。pjdhiro が Claude（Anthropic の AI）に問いや依頼を出し、Claude が調べて答えます。そのやりとりを、対話のようにくり返して進めています（「[AI協働の進め方](love-driven-dev.html#ldd-collab)」）。

使い道は、文章を整えることより、調べること・知ることにあります。このサイトは、プロジェクトデザイン論を作るために、心理学・経営学・物理などの論を集めてきました。その集め方そのものが、AI との壁打ちです。

## 6 割当たっていれば、足場になる

<a id="kb-sixty"></a>調べる範囲が広くなると、Claude の書いたことを一つずつ確かめることはできなくなります。それでも Claude に調べさせ続けるのはなぜか。pjdhiro は、Claude の正しさについて、次のように書いています。

<strong>pjdhiro の見方：</strong>私は Claude が正しいかどうかを確かめることはできない。広すぎて。とはいえ、Claude の記述することが 6 割当たっていれば、発散思考の足場として機能すると期待している。少なくとも、読者自身の視点について気づきがあると思っている。どんな主体がどんな対象を見るのかというのは、このページに流れる基礎のようなもので、そのことに資するだけでも一定の意味があると思う。全ての理解を一足飛びに行うことは難しいだろうから。私も長い年月がかかった。<!--出どころ:decisions 2026-12-13-->

（「[AI協働の進め方](love-driven-dev.html#ldd-collab)」）

ここで求めているのは、正しい答えそのものより、考えを広げる先の手がかりです。Love駆動開発の読み物は、この構えを、Claude は間違えることがあるが、今は考えを広く発散させたいので、多少の誤りがあっても関連しそうな知識を集める方を選んでいる、と書いています。

6 割という数は、別のページにも出てきます。人の心の守りの動きを見るとき、手がかりの無い一歩目をどう踏むかについて、pjdhiro は次のように話しています。

<strong>pjdhiro の見方：</strong>一歩目に何のとっかかりもない中で、6 割くらいの精度で鷲掴みするなら、パーソナリティ障害の分類でいくのが良いと思っています。

（「[自我の発達段階と心理的防衛機制](stages-defense.html#一歩目はパーソナリティ障害の分類で入る)」）

題材は違いますが、どちらも、全部の正しさがそろうのを待たずに、6 割くらいでつかんで一歩目にする、という形をしています。足場は、そこから先を組むためのもので、完成した建物ではありません。

## 論文は、論証でなく視点の足場に置く

<a id="kb-papers"></a>AI と壁打ちしていると、関連する論文や研究がいくつも返ってきます。このサイトの読み物は、それをたくさん引いています。何のために置いているのかを、pjdhiro は次のように言います。

<strong>pjdhiro の見方：</strong>様々な論文を参照してますが、論証のためではなく、視点や理解の足場として有用かもしれないので用意している、という感じです。Claude が間違えているかどうかは読者に委ねる。無責任ですが、言葉足らずで全く理解できないよりも、私が指し示しているものを少しでも伝えられたらと思っています。<!--出どころ:decisions 2026-12-13-->

（「[AI協働の進め方](love-driven-dev.html#ldd-collab)」）

読む人に委ねるために、出典には原典へのリンクを付けています。読む人は、AI の答えをそのまま受け取らずに、原典まで辿って確かめることができます。

## 外れた 4 割を、どう扱うか

<a id="kb-miss"></a>6 割で足りるとしても、外れた所を放っておくわけではありません。このサイトの作り方から、扱い方を三つ切り取ります。

### 原典に当たって削る

<a id="kb-cut"></a>AI は、原典に根拠の無い体系を書くことがあります。このサイトでも、2026 年の春に「5 つの柱」「4 層モデル」のような、もっともらしい名前の付いた枠組みが書かれていました。Claude が覚えている知識を合わせて説明を書いたとき、pjdhiro はこう言いました。

<strong>pjdhiro の指摘：</strong>それらを文献からリサーチする必要があるのですよ

ここから、原典にあるか、本人が理解できるかで確かめ、根拠の無い枠組みは外す作業が始まりました（「[AI が膨らませたものを、原典に当たって削った](love-trajectory.html#lt-cut)」）。主張の強さも削ります。Claude がある数を「最適」と言い切って書いたときには、こう言われています。

<strong>pjdhiro の指摘：</strong>無理に論を勝たせる姿は恥ずかしい

主張は「〜かもしれない」くらいの見立てにとどめることになりました（「[普通の言葉で書き、しっくりこないものを落とした](love-trajectory.html#lt-plain)」）。今の調べ方の決まりは、このサイトの規約の「[調べ方と原典の照合](https://github.com/uminomae/project-design-theory/blob/main/docs/rules/sources.md)」にあります。

### ずれを書き留め、毎回読む指示に入れる

<a id="kb-eval"></a>pjdhiro は、Claude の書いたものをレビューし、pjdhiro の判断と Claude の判断がずれたところを、その理由と一緒に書き留めています。書き留めた判断は、Claude が書き始める前に毎回読む指示に入れています（「[AI協働の進め方](love-driven-dev.html#ldd-collab)」）。

LLM の言葉で言うと、人の判断を正解とした評価セット（eval）を集めていることになります。モデルを学習し直すのではなく、読ませた文脈から振る舞いを変えるので、文脈内学習（in-context learning）にあたります（Brown ら 2020）。プログラミングにたとえると、pjdhiro の判断が期待する出力を書いたテストケースで、前に直した誤りがまたくり返されていないかを見るのが回帰テストです。

このサイトの repo は公開なので、その指示の実物も読めます。

- [CLAUDE.md](https://github.com/uminomae/project-design-theory/blob/main/CLAUDE.md)：Claude が始めに読む指示。作業の種類ごとに、何を読むかを決めています。
- [pjdhiro の見方と判断の仕方](https://github.com/uminomae/project-design-theory/blob/main/docs/rules/stance.md)：書き留めた判断のうち、見方として一般にできるもの。
- [Claude が繰り返す誤りの型](https://github.com/uminomae/project-design-theory/blob/main/docs/rules/corrections.md)：くり返したずれを、型に分けたもの。

どの行にも、発言の原文ではなく、決めた見方や決まりを一般にした一行と、日付だけを書く決まりです。

### くり返す誤りは、自動の検査に移す

<a id="kb-check"></a>くり返した誤りのうち、機械で見分けられるものは、自動の検査に移しています（「[AI協働の進め方](love-driven-dev.html#ldd-collab)」）。たとえば、pjdhiro の言葉のカードが、なぜその言葉が出たのかの文なしに置かれていないか、を見る検査があります（[check-quote-context.mjs](https://github.com/uminomae/project-design-theory/blob/main/scripts/check-quote-context.mjs)）。人が毎回目で見る所を減らし、判断の要る所にだけ目を向けるためです。

## ずれは、自分の言葉を見直す手がかりにもなる

<a id="kb-cue"></a>壁打ちで返ってきた答えが期待とずれたとき、それは AI の誤りとは限りません。2026 年に、熟練のデザイナーが生成 AI に日本語で指示しながら作業する過程を調べた論文（Sato 2026「Vibe to Code」）は、ずれは必ずしも失敗ではなく、手がかりとして働きうる、と書いています。雰囲気やトーンがずれたとき、人は「自分は何を言いたかったのか」と自分の言葉を見直すことが多かった、という観察です。

論文は、AI を「確率の鏡」とも呼んでいます。AI は共感して推し量らず、言葉をそのまま受け取って返すので、使う人は自分の言葉の曖昧さに向き合わされる、という意味です。熟練者は、細かく詰めたあとにわざと曖昧な言葉へ戻って探し直し、案を出させても、決めるのは自分の側に残していました。

このサイトの作り方と並べた読みは、別のページにまとめています。

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="vibe-to-code.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">Vibe to Code と並べて見る、pjdhiro のやり方</span><span class="reader-linkcard__sub">ずれを手がかりにする・曖昧と具体を行き来する・決めは人の側に残す、など六つの重なり。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/vibe-to-code.html</span></span>
</a>
</div>

## 成り立つ条件と、合わない場面

<a id="kb-limits"></a>この構えが働くには、いくつか条件がありそうです。ここからは、このサイトの材料から Claude が読んだことです。

- **広げる段で使う**：6 割で足りるのは、考えを広げる段です。採るか落とすか、公開するかを決めるのは、このサイトでは pjdhiro です（[CLAUDE.md](https://github.com/uminomae/project-design-theory/blob/main/CLAUDE.md) の絶対原則）。決める段まで 6 割で済ませる、という構えではありません。
- **原典へ辿れるようにしておく**：外れた 4 割を読む人が見分けられるのは、出典から原典へ辿れるときです。
- **言葉の中身がそろっている**：Sato 2026 では、課題の基本の概念が AI とそろっていなかった一人には、鏡の働きが起きませんでした。話が噛み合わないときは、先に言葉の中身をすり合わせる必要がありそうです（「[話が噛み合わないとき、先に言葉の中身をすり合わせる](vibe-to-code.html#vc-align)」）。
- **一足飛びには進まない**：上のカードで pjdhiro は、全ての理解を一足飛びに行うことは難しく、自分も長い年月がかかった、と書いています。足場は、一度で建物になるものではありません。

## AI がこのページを使うとき

<a id="kb-ai"></a>このページの原稿は、AI のプロジェクトやエージェントに読み込ませて、壁打ちのコンテキストに使えます。この節は、そのときの使い方を、本文の言葉でまとめたものです。

### いつ使うか

- 調べることや知ることに、AI との対話を使いたいとき
- AI の答えを、全部は確かめきれない広さで扱うとき

### 一つに丸めない

- 6 割は、考えを広げる段の目安です。決める段の正しさの基準として読まないでください
- 一事例です。誰にでも当てはまる手順や、勧める方法として読まないでください

### 何を返すか

- 答えには、確かめられるように出典と原典へのリンクを付けます
- 原典に根拠の無い枠組みや名前を、作って足しません
- 見立ては見立てと書き、言い切りで論を勝たせません

### 本人の言葉と、AI の説明を分ける

- 「pjdhiro の見方：」「pjdhiro の指摘：」のカードは、本人の言葉です。ほかの文は、Claude が書いた説明です

## 関連するページ

<a id="kb-links"></a>このページは、次のページから切り取っています。

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="love-driven-dev.html#ldd-collab">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">Love駆動開発と呼びたいもの β：AI協働の進め方</span><span class="reader-linkcard__sub">6 割の足場・論文の置き方・判断のずれを評価セットにすること。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/love-driven-dev.html#ldd-collab</span></span>
</a>
<a class="reader-linkcard glow-link" href="love-trajectory.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">私というアプリを、読めるようにした一年</span><span class="reader-linkcard__sub">AI が膨らませたものを原典で削り、普通の言葉に直していった一年の軌跡。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/love-trajectory.html</span></span>
</a>
<a class="reader-linkcard glow-link" href="about.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">このサイトについて</span><span class="reader-linkcard__sub">サイトの原稿を、AI の知識ベースとして読み込ませて使う方法。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/about.html</span></span>
</a>
</div>

## 出典

<a id="kb-refs"></a>

<details><summary>出典</summary>

- Brown, T. B. ほか (2020). Language Models are Few-Shot Learners. *Advances in Neural Information Processing Systems* 33（[arXiv](https://arxiv.org/abs/2005.14165)。照合は「[AI協働の進め方](love-driven-dev.html#ldd-collab)」の出典の畳み）
- Sato, D. (2026). Vibe to Code: Elucidating Strategic Oscillation of Tacit Knowledge in Generative AI Design Workflows — An Exploratory Qualitative Study. Jxiv（[DOI](https://doi.org/10.51094/jxiv.5731)。頁と照合は「[Vibe to Code と並べて見る、pjdhiro のやり方](vibe-to-code.html#vc-paper)」）

</details>
