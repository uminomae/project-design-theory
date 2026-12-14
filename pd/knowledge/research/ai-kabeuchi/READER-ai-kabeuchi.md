# AI 壁打ちのやり方の一例：6 割当たっていれば、発散思考の足場にする

<!--分類「AI 協働のやり方」の単発の記事。検索の語（ai 壁打ち やり方）と読む人の興味に合わせた視点で、repo にあるものと、そこで引いた出典だけから組む（stance.md 2-7・2026-12-13）。新しいやり方を足さない-->

<div class="reader-lead glow-card" id="kb-gist"><span class="reader-lead__label">ざっくりいうと</span>
<p>AI に問いを投げ、返ってきた答えを受けて考えを広げる。いわゆる AI 壁打ちを、調べることや知ることに使う一例です。このサイトを作ってきた pjdhiro のやり方から切り取りました。</p>
<p>芯は、AI の答えに全部の正しさを求めず、6 割当たっていれば考えを広げる足場になる、と見る構えです。</p>
<p>AI 壁打ちを、自己分析に使うやり方を探していた方には、別のノート「<a href="ai-kabeuchi-self.html">AI 壁打ちで自己分析する一例：自分にしか読めなかったやり方を、AI と言葉にする</a>」があります。</p>
</div>

<p class="reader-summary__title">概要</p>

<div class="reader-lead"><span class="reader-lead__label">問い</span>
AI の答えが正しいかを確かめきれないとき、AI 壁打ちを、調べることや知ることに、どう使えるか。
</div>

<div class="reader-lead"><span class="reader-lead__label">今の答え</span>
<p>pjdhiro は、Claude の書くことが 6 割当たっていれば、発散思考の足場として働く、と見ています。<!--出どころ:decisions 2026-12-13--></p>
<p>多少の誤りがあっても関連しそうな知識を広く集め、論文も、論証のためでなく視点の足場として置きます。</p>
<p>外れた所は、出典に原典へのリンクを付けて読む人にも確かめられるようにし、原典に根拠の無い枠組みは削り、判断のずれは書き留めて、Claude が毎回読む指示に入れています。</p>
<p>ずれは、消すだけのものでなく、自分の言葉を見直す手がかりにもなります。</p>
</div>

<p class="reader-lead"><span class="reader-lead__label">注意</span>pjdhiro の実践の一事例です。引用のカードが pjdhiro の言葉で、ほかの文は Claude が書いています。このページは、このサイトの原稿と規約にあるものと、そこで引いた出典だけで組んでいます。</p>

## このページでいう AI 壁打ち

<!--OPEN-->

<a id="kb-what"></a>このページでは、AI に問いを投げ、返ってきた答えを受けて次の問いを投げる、そのくり返しで自分の考えを確かめたり広げたりすることを、AI 壁打ちと呼びます。

このサイトの読み物の多くは、その壁打ちの形のまま書かれています。書き方は、次の畳みに置いています。

<details><summary>このサイトの書き方</summary>

pjdhiro が Claude（Anthropic の AI）に問いや依頼を出し、Claude が調べて答えます。そのやりとりを、対話のようにくり返して進めています（「[AI協働の進め方](ai-collab.html)」）。

</details>

使い道は、文章を整えることより、調べること・知ることにあります。このサイトは、プロジェクトデザイン論を作るために、心理学・経営学・物理などの論を集めてきました。その集め方そのものが、AI との壁打ちです。

## 6 割当たっていれば、足場になる

<!--OPEN-->

<a id="kb-sixty"></a>調べる範囲が広くなると、Claude の書いたことを一つずつ確かめることはできなくなります。それでも Claude に調べさせ続けるのはなぜか。pjdhiro は、Claude の正しさについて、次のように書いています。

<strong>pjdhiro の見方：</strong>私は Claude が正しいかどうかを確かめることはできない。広すぎて。とはいえ、Claude の記述することが 6 割当たっていれば、発散思考の足場として機能すると期待している。少なくとも、読者自身の視点について気づきがあると思っている。どんな主体がどんな対象を見るのかというのは、このページに流れる基礎のようなもので、そのことに資するだけでも一定の意味があると思う。全ての理解を一足飛びに行うことは難しいだろうから。私も長い年月がかかった。<!--出どころ:decisions 2026-12-13-->

（「[AI協働の進め方](ai-collab.html)」）

ここで求めているのは、正しい答えそのものより、考えを広げる先の手がかりです。

## 論文は、論証でなく視点の足場に置く

<!--OPEN-->

<a id="kb-papers"></a>AI と壁打ちしていると、関連する論文や研究がいくつも返ってきます。このサイトの読み物は、それをたくさん引いています。何のために置いているのかを、pjdhiro は次のように言います。

<strong>pjdhiro の見方：</strong>様々な論文を参照してますが、論証のためではなく、視点や理解の足場として有用かもしれないので用意している、という感じです。Claude が間違えているかどうかは読者に委ねる。無責任ですが、言葉足らずで全く理解できないよりも、私が指し示しているものを少しでも伝えられたらと思っています。<!--出どころ:decisions 2026-12-13-->

（「[AI協働の進め方](ai-collab.html)」）

読む人に委ねるために、出典には原典へのリンクを付け、AI の答えを原典まで辿って確かめられるようにしています。

## 外れた 4 割を、どう扱うか

<!--OPEN-->

<a id="kb-miss"></a>

### 原典に当たって削る

<a id="kb-cut"></a>AI の書いたものは、原典にあるか、自分が理解できるかで確かめ、根拠の無いものは外します。

LLM の言葉で言うと、原典に根拠の無い枠組みは、もっともらしいのに裏付けの無い出力、いわゆるハルシネーションに当たります。それを、出典という外の情報源に突き合わせて確かめる作業です。情報処理にたとえると、取り込んだデータを元の台帳と照合し、台帳に無いレコードは捨てる、入力の検証に近いものです。

このサイトでも、もっともらしい名前の付いた枠組みを外した例があります。

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="love-trajectory.html#lt-cut">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">私というアプリを、読めるようにした一年 — AI と、自分のやり方を言葉にする：AI が膨らませたものを、原典に当たって削った</span><span class="reader-linkcard__sub">「5 つの柱」「4 層モデル」のような枠組みを、原典に当たって外した経緯。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/love-trajectory.html#lt-cut</span></span>
</a>
</div>

今の調べ方の決まりは、このサイトの規約の「[調べ方と原典の照合](https://github.com/uminomae/project-design-theory/blob/main/docs/rules/sources.md)」にあります。

### ずれを書き留め、毎回読む指示に入れる

<a id="kb-eval"></a>pjdhiro は、Claude の書いたものをレビューし、pjdhiro の判断と Claude の判断がずれたところを、その理由と一緒に書き留めています。書き留めた判断は、Claude が書き始める前に毎回読む指示に入れています（「[AI協働の進め方](ai-collab.html)」）。

LLM の言葉で言うと、人の判断を正解とした評価セット（eval）を集め、読ませた文脈から振る舞いを変えていることになります。くわしくは「[AI協働の進め方](ai-collab.html#ac-eval)」の評価セットの節にまとめています。

このサイトの repo は公開なので、その指示の実物も読めます。

- [CLAUDE.md](https://github.com/uminomae/project-design-theory/blob/main/CLAUDE.md)：Claude が始めに読む指示。作業の種類ごとに、何を読むかを決めています。
- [pjdhiro の見方と判断の仕方](https://github.com/uminomae/project-design-theory/blob/main/docs/rules/stance.md)：書き留めた判断のうち、見方として一般にできるもの。
- [Claude が繰り返す誤りの型](https://github.com/uminomae/project-design-theory/blob/main/docs/rules/corrections.md)：くり返したずれを、型に分けたもの。

どの行にも、発言の原文ではなく、決めた見方や決まりを一般にした一行と、日付だけを書く決まりです。

### くり返す誤りは、自動の検査に移す

<a id="kb-check"></a>くり返した誤りのうち、機械で見分けられるものは、自動の検査に移しています（「[AI協働の進め方](ai-collab.html)」）。たとえば、pjdhiro の言葉のカードが、なぜその言葉が出たのかの文なしに置かれていないか、を見る検査があります（[check-quote-context.mjs](https://github.com/uminomae/project-design-theory/blob/main/scripts/check-quote-context.mjs)）。人が毎回目で見る所を減らし、判断の要る所にだけ目を向けるためです。

## ずれは、自分の言葉を見直す手がかりにもなる

<!--OPEN-->

<a id="kb-cue"></a>壁打ちで返ってきた答えが期待とずれたとき、それは AI の誤りとは限りません。2026 年に、熟練のデザイナーが生成 AI に日本語で指示しながら作業する過程を調べた論文（Sato 2026「Vibe to Code」）は、ずれは必ずしも失敗ではなく、手がかりとして働きうる、と書いています。雰囲気やトーンがずれたとき、人は「自分は何を言いたかったのか」と自分の言葉を見直すことが多かった、という観察です。

論文がほかに書いていること（AI を「確率の鏡」と呼ぶ見方と、熟練者のふるまい）は、次の畳みに置いています。

<details><summary>論文がほかに書いていること</summary>

論文は、AI を「確率の鏡」とも呼んでいます。AI は共感して推し量らず、言葉をそのまま受け取って返すので、使う人は自分の言葉の曖昧さに向き合わされる、という意味です。

熟練者は、細かく詰めたあとにわざと曖昧な言葉へ戻って探し直し、案を出させても、決めるのは自分の側に残していました。

</details>

このサイトの作り方と並べた読みは、別のページにまとめています。

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="vibe-to-code.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">Vibe to Code と並べて見る、pjdhiro のやり方</span><span class="reader-linkcard__sub">ずれを手がかりにする・曖昧と具体を行き来する・決めは人の側に残す、など六つの重なり。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/vibe-to-code.html</span></span>
</a>
</div>

## この構えが働く条件

<!--OPEN-->

<a id="kb-limits"></a>ここからは、このサイトの材料から Claude が読んだことです。

- **広げる段で使う**：6 割で足りるのは、考えを広げる段です。採るか落とすか、公開するかを決めるのは、このサイトでは pjdhiro です（[CLAUDE.md](https://github.com/uminomae/project-design-theory/blob/main/CLAUDE.md) の絶対原則）。決める段まで 6 割で済ませる、という構えではありません。
- **原典へ辿れるようにしておく**：外れた 4 割を読む人が見分けられるのは、出典から原典へ辿れるときです。
- **言葉の中身がそろっている**：Sato 2026 では、課題の基本の概念が AI とそろっていなかった一人には、鏡の働きが起きませんでした。話が噛み合わないときは、先に言葉の中身をすり合わせる必要がありそうです（「[話が噛み合わないとき、先に言葉の中身をすり合わせる](vibe-to-code.html#vc-align)」）。

## AI がこのページを使うとき

<!--OPEN-->

<a id="kb-ai"></a>このページは、AI に読ませて使うこともできます。たとえば、このページの URL や原稿を Claude や ChatGPT に渡して、調べものの壁打ちの相手をさせるときです。そのとき AI に守ってほしいことを、本文から抜き出して、次の畳みに並べています。

<details><summary>AI に守ってほしいこと</summary>

### いつ使うか

- 調べることや知ることに、AI との対話を使いたいとき
- AI の答えを、全部は確かめきれない広さで扱うとき

### 一つに丸めない

- 6 割は、考えを広げる段の目安です。決める段の正しさの基準として読まないでください
- 一事例です。誰にでも当てはまる手順や、勧める方法として読まないでください

### 何を返すか

- 答えには、確かめられるように出典と原典へのリンクを付けます
- 原典に根拠の無い枠組みや名前を、作って足しません

### 本人の言葉と、AI の説明を分ける

- 「pjdhiro の見方：」のカードは、本人の言葉です。ほかの文は、Claude が書いた説明です

</details>

## 関連するページ

<!--OPEN-->

<a id="kb-links"></a>このページは、次のページから切り取っています。

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="ai-collab.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">AI協働の進め方：pjdhiro と Claude が、このサイトを書くやり方</span><span class="reader-linkcard__sub">6 割の足場・論文の置き方・判断のずれを評価セットにすること。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/ai-collab.html</span></span>
</a>
<a class="reader-linkcard glow-link" href="love-trajectory.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">私というアプリを、読めるようにした一年</span><span class="reader-linkcard__sub">AI が膨らませたものを原典で削り、普通の言葉に直していった一年の軌跡。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/love-trajectory.html</span></span>
</a>
<a class="reader-linkcard glow-link" href="about.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">このサイトについて</span><span class="reader-linkcard__sub">サイトの原稿を、AI の知識ベースとして読み込ませて使う方法。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/about.html</span></span>
</a>
</div>

AI協働のやり方を書いたほかのノートは、ガイドのページに並べています。

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="shelf-ai-collab.html?cat=ai-kabeuchi">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">AI協働のやり方 ノート集</span><span class="reader-linkcard__sub">AI 壁打ちほか、調べること・知ることに AI を使うノートの一覧。カテゴリで絞り、語で探し、並べ替えられます。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/shelf-ai-collab.html?cat=ai-kabeuchi</span></span>
</a>
</div>

## 出典

<!--OPEN-->

<a id="kb-refs"></a>

<details><summary>出典</summary>

- Sato, D. (2026). Vibe to Code: Elucidating Strategic Oscillation of Tacit Knowledge in Generative AI Design Workflows — An Exploratory Qualitative Study. Jxiv（[DOI](https://doi.org/10.51094/jxiv.5731)。頁と照合は「[Vibe to Code と並べて見る、pjdhiro のやり方](vibe-to-code.html#vc-paper)」）

</details>
