# AI 壁打ちを調査に使う — 群盲象を評す：一面ずつの論を重ねて、全体の形を見る

<!--分類「AI 協働のやり方」の単発の記事。検索の語（ai 壁打ち）の枠の中で、調べること・知ることに使う向きを狙う。題の頭は使い道（調査に使う）、そのあとに群盲象を評す（概念の語はボタンで pjdhiro が選び、題の形も pjdhiro が示した・2026-12-14）。repo にあるものと、そこで引いた出典だけから組む（stance.md 2-7・2026-12-13）。新しいやり方を足さない。因子分析のたとえと遠い面の選び方は「三つの軸で照らすとは」（three-axes.html）に任せ、このページは平易な所だけを置いてリンクで振る（2026-12-18）-->

<div class="reader-lead glow-card" id="kb-gist"><span class="reader-lead__label">ざっくりいうと</span>
<p>このページは、pjdhiro の見方を、Claude がまとめ、AI 壁打ちを調べることに使う pjdhiro のやり方を、一面ずつの論を重ねる群盲象を評すの構えを芯に紹介しています。</p>
<p>問い：間違えることのある AI を、なぜ調べることや知ることに使えるのでしょうか。</p>
<p>今のところの答え：pjdhiro の見方では、AI の答えも論も象の一面として重ね、外れた所を原典で削れば、6 割ほどの当たりでも足場になります。</p>
<p>骨格：AI がどう間違えるかから始め、論を象の一面として並べて重ね、外れた所の扱いと、100% の正解を求めるときを経て、ずれを自分の言葉の見直しに使うことへ進みます。</p>
</div>

AI 壁打ちを、自己分析に使うやり方を探していた方には、別のノートがあります。

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="ai-kabeuchi-self.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">AI 壁打ちで自己分析：AI の平凡な読みを、自分を読む見本にする</span><span class="reader-linkcard__sub">AI を人の平均的な読みとして使い、自分の判断の仕方を AI に先に予想させ、外れた所を自分の輪郭として書き留める一例。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/ai-collab/ai-kabeuchi-self.html</span></span>
</a>
</div>

<p class="reader-summary__title">概要</p>

<div class="reader-lead"><span class="reader-lead__label">問い</span>
AI は間違えることがあるのに、なぜ AI 壁打ちを、調べることや知ることに使えるのか。
</div>

<div class="reader-lead"><span class="reader-lead__label">今の答え</span>
<p>pjdhiro は、AI との壁打ちで多くの分野の論を集め、AI の答えも論も、一つずつを象の一面として並べます。どれも間違えてはいないが、どれもどこか間違えている、という見方です。<!--出どころ:decisions 2026-12-14--></p>
<p>並べた面を重ねると、全体の形の芯はここではないか、と指せる所が出てくることがあります。AI に洞察を促せないかと試行錯誤している、今のやり方です。</p>
<p>一つずつの面の外れた所は、そのままにせず、二つの手を打ちます。</p>
<ol class="reader-lead__list">
<li>原典に当たって削る。</li>
<li>判断のずれを書き留めて、AI が毎回読む指示に入れる。同じずれを、次からくり返しにくくするためです。</li>
</ol>
<p>pjdhiro は、Claude の書くことが、たとえ 6 割ほどしか当たっていなくても、発散思考（考えを広げる段）の足場として働く、と見ています。<!--出どころ:decisions 2026-12-13-->一つの答えで決めず、ほかの面と重ねて見るので、外れた所があっても足場にできる、という見方です。</p>
</div>

<p class="reader-lead"><span class="reader-lead__label">注意</span>pjdhiro の実践の一事例です。</p>

ここから見ていくやり方を、プログラミングのクラスにたとえて、一つのクラスが持つ操作として描くと、次の図になります。

<!--UML:operations AI 壁打ちでの調べもの | pjdhiro | このページ | | 本文のリンク-->

<!--UML:nolink デザイン・信頼・思考・時間・注意 | 枠の題としての注意書き・論文が調べた作業の名・答えの当てになる度合い・発散思考という段の名・時間に追われる場面で、概念ページの語の使い方と違う-->

<!--FIGURE:ai-kabeuchi-uml-->

## AI は、どんなふうに間違えるのか

<!--OPEN-->

<a id="kb-plausible"></a>AI に問いを投げると、すぐに整った答えが返ってきます。その答えは、どれくらい当てになるのでしょうか。

### 作っている会社も、間違えると書いている

- Anthropic のヘルプ：Claude は、正しく見えても大きく間違ったことを書く場合があり、唯一の情報源として頼らないように、と書いています<sup class="reader-ref"><a href="#kb-ref-1">[1]</a></sup>。
- OpenAI のヘルプ：ChatGPT は、間違っているときにも自信ありげに聞こえることがあり、自信は信頼できることの印にならない、と書いています<sup class="reader-ref"><a href="#kb-ref-2">[2]</a></sup>。

### なぜ間違えるのか

OpenAI などの研究者の論文（Kalai ほか 2025）<sup class="reader-ref"><a href="#kb-ref-3">[3]</a></sup>は、言語モデルのもっともらしい誤りを、ハルシネーションと呼んでいます。言語モデルを、試験の難しい問題に向かう学生にたとえ、次のように書いています。

- **当て推量のほうが、点が高い**：分からないときに「分かりません」と言うより、もっともらしい答えで当て推量をしたほうが、学習と評価の仕組みのうえで点が高くなります。そうした当て推量は、自信ありげで具体的になりやすくなります。
- **ハルシネーションを出さない AI なら、簡単に作れる**：決まった問いにだけ答え、ほかには「分かりません」と返す AI です。
- **採点を変えれば、割に合わなくなる**：確かさの目安を指示に書き、外れを減点する採点に変えれば、当て推量は割に合わなくなります。

### このページでいう AI 壁打ち

<a id="kb-what"></a>それでも、このサイトは、[プロジェクトデザイン](../reader/what-is-project-design.html)論を作るために、心理学・経営学・物理などの論を、AI との壁打ちで集めてきました。

このページでは、AI に問いを投げ、返ってきた答えを受けて次の問いを投げる、そのくり返しを AI 壁打ちと呼びます。使い道は、文章を整えることより、調べること・知ることにあります。

<details><summary>このサイトの書き方</summary>

pjdhiro が Claude（Anthropic の AI）に問いや依頼を出し、Claude が調べて答えます。そのやりとりを、対話のようにくり返して進めています（「[AI協働の進め方](ai-collab.html)」）。読み物の多くも、その形のまま書かれています。

</details>

間違えることのある AI を、なぜ調べものに使えるのでしょうか。

## どの論も、象の一面として並べる

<!--OPEN-->

<!--UML:on 論と、AI の答え-->

<a id="kb-face"></a>AI と壁打ちすると、一つの問いに、いくつもの分野の論が返ってきます。このサイトは、そのどれか一つを選ばず、どれも象の一面として並べます。

### 一つの論から、結論を導かない

[群盲象を評す](../reader/blind-men-elephant.html)の一人ひとりは、自分が触った所については間違えていません。それでも、象の全体をその形だと言った所で、どこか間違えています。論も AI の答えも、同じように見ます。

こう見ると、AI の答えに外れた所があっても、それだけで捨てる理由にはなりません。一つの答えで決めず、ほかの面と並べて見ればよいからです。

この見方で、実際に多くの分野の論を並べてみた例は、創造の探索の「[調査の経緯](../cs/reader/research-history.html)」にあります。

### 論文も、視点の足場として置く

<a id="kb-papers"></a>AI と壁打ちしていると、関連する論文や研究がいくつも返ってきます。このサイトの読み物は、それをたくさん引いています。何のために置いているのかを、pjdhiro は次のように言います。

<strong>pjdhiro の見方：</strong>様々な論文を参照してますが、論証のためではなく、視点や理解の足場として有用かもしれないので用意している、という感じです。Claude が間違えているかどうかは読者に委ねる。無責任ですが、言葉足らずで全く理解できないよりも、私が指し示しているものを少しでも伝えられたらと思っています。<!--出どころ:decisions 2026-12-13-->

（「[AI協働の進め方](ai-collab.html)」）

一本ずつの論文も、象の一面です。読む人に委ねるために、出典には原典へのリンクを付け、AI の答えを原典まで辿って確かめられるようにしています。

## 重ねて、言葉にし得ない所を指し示す

<!--OPEN-->

<!--UML:on 並べた面-->

<a id="kb-insight"></a>一面を重ねて全体の形を見る、というのは、何をしていることなのか。重ねると、形の芯はここではないか、と指せる所が出てくることがあります。言葉にし得ない所を指し示す洞察を、AI に促せないかと試行錯誤している、今のやり方です。洞察の語がこれまでどう言われてきたかと、このサイトの仮の定義は、「[洞察とは](../reader/insight.html)」にまとめています。

重ねる面は、なるべく互いに遠いものを選びます。近い分野や同じ時代の論ばかりを重ねても、同じ向きの面が厚くなるだけで、形は浮かびにくいからです。

同じ見方を、点検の分け方にも使います。このサイトの読み物のレビューでは、事実の照合・文脈を知らない読み・崩れる条件の三つを、向きの重ならない点検として分けています（「[読み物の念入りなレビュー](https://github.com/uminomae/project-design-theory/blob/main/docs/rules/review.md)」）。

いくつもの面を重ねて見るので、一つの面が外れていても、指す一点は大きくは動かない、とこのページは見立てています（確かめてはいません）。

遠い面を選んで、そのあいだの一点を指すやり方は、別のページにまとめています。

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="../reader/three-axes.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">三つの軸で照らすとは</span><span class="reader-linkcard__sub">互いに遠い三つの見方から照らし、引き合う所として指すやり方。統計の因子分析をたとえにしています。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/three-axes.html</span></span>
</a>
</div>

## 外れた所を、どう扱うか

<!--OPEN-->

<a id="kb-miss"></a>重ねても、一つずつの面の外れた所は残ります。そのままにせず、二つの手を打ちます。

### 原典に当たって削る

<!--UML:on AI の書いたもの-->

<a id="kb-cut"></a>AI の書いたものは、原典にあるか、自分が理解できるかで確かめ、根拠の無いものは外します（今の決まり：「[調べ方と原典の照合](https://github.com/uminomae/project-design-theory/blob/main/docs/rules/sources.md)」）。

ほかの言葉で言い直すと、次の二つに当たります。

- **LLM の言葉で**：原典に根拠の無い枠組みは、ハルシネーションに当たります。それを、出典という外の情報源に突き合わせて確かめる作業です。
- **[情報処理](../reader/information-processing.html)の言葉で**：取り込んだデータを元の台帳と照合し、台帳に無いレコードは捨てる、入力の検証に近い作業です。

このサイトでも、もっともらしい名前の付いた枠組みを外した例があります。

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="../reader/love-trajectory.html#lt-cut">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">私というアプリを、読めるようにした一年 — AI と、自分のやり方を言葉にする：AI が膨らませたものを、原典に当たって削った</span><span class="reader-linkcard__sub">「5 つの柱」「4 層モデル」のような枠組みを、原典に当たって外した経緯。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/love-trajectory.html#lt-cut</span></span>
</a>
</div>

### ずれを書き留め、毎回読む指示に入れる

<!--UML:on 判断のずれ-->

<a id="kb-eval"></a>pjdhiro は、Claude の書いたものをレビューし、pjdhiro の判断と Claude の判断がずれたところを、その理由と一緒に書き留めています。書き留めた判断は、Claude が書き始める前に毎回読む指示に入れています（「[AI協働の進め方](ai-collab.html)」）。

LLM の言葉で言うと、人の判断を正解とした評価セット（eval）を集め、読ませた文脈から振る舞いを変えていることになります（くわしくは「[AI協働の進め方](ai-collab.html#ac-eval)」の評価セット）。

このサイトの repo は公開なので、その指示の実物も読めます。

- [CLAUDE.md](https://github.com/uminomae/project-design-theory/blob/main/CLAUDE.md)：Claude が始めに読む指示。規約の芯をまとめた短い文書を毎回読み、ほかは作業に当たる所を引く、と決めています。
- [pjdhiro の見方と判断の仕方](https://github.com/uminomae/project-design-theory/blob/main/docs/rules/stance.md)：書き留めた判断のうち、見方として一般にできるもの。
- [Claude が繰り返す誤りの型](https://github.com/uminomae/project-design-theory/blob/main/docs/rules/corrections.md)：くり返したずれを、型に分けたもの。

指示に入れても、同じずれがくり返されることはあります。くり返しは、[別の記録の表](https://github.com/uminomae/project-design-theory/blob/main/docs/rules/records/corrections-repeats.md)に一件ずつ残しています。

### くり返す誤りは、自動の検査に移す

<!--UML:on くり返した誤り-->

<a id="kb-check"></a>くり返した誤りのうち、機械で見分けられるものは、自動の検査に移しています（「[AI協働の進め方](ai-collab.html)」）。たとえば、読み物の出典に、原典へのリンクが付いているかを見る検査があります（[check-source-links.mjs](https://github.com/uminomae/project-design-theory/blob/main/scripts/check-source-links.mjs)）。人が毎回目で見る所を減らし、判断の要る所にだけ目を向けるためです。

## AI に、100% の正解を求めるとき

<!--OPEN-->

<a id="kb-hundred"></a>ここまでのやり方で、AI の答えは 100% 正しくなるのでしょうか。外れは、なくなりません。

### 6 割ほどしか当たらなくても、足場になる

<a id="kb-sixty"></a>調べる範囲が広くなると、Claude の書いたことの全部を、pjdhiro が自分で読んで確かめることはできなくなります。それでも Claude に調べさせ続けるのはなぜか。pjdhiro は、Claude の正しさについて、次のように書いています。

<strong>pjdhiro の見方：</strong>私は Claude が正しいかどうかを確かめることはできない。広すぎて。とはいえ、Claude の記述することが 6 割当たっていれば、発散思考の足場として機能すると期待している。少なくとも、読者自身の視点について気づきがあると思っている。どんな主体がどんな対象を見るのかというのは、このページに流れる基礎のようなもので、そのことに資するだけでも一定の意味があると思う。全ての理解を一足飛びに行うことは難しいだろうから。私も長い年月がかかった。<!--出どころ:decisions 2026-12-13-->

（「[AI協働の進め方](ai-collab.html)」）

6 割は、測った割合でも、決まった目安でもありません。たとえ 6 割ほどしか当たっていなくても使える、という下限を、わざと低めに置いたたとえです。

ほかの面と重ねて見るので、外れた所があっても足場にできる、と pjdhiro は見ています。ここで求めているのは、正しい答えそのものより、考えを広げる先の手がかりです。

### すっきりしても、問題が解けたとは限らない

<a id="kb-closure"></a>それでも、正しい答えが欲しくなることはあります。答えが分からないままでいるのは、落ち着かないものです。心理学では、問題にはっきりした答えを求め、曖昧さを嫌う欲求を、認知的完結欲求と呼びます（鈴木・桜井 2003）<sup class="reader-ref"><a href="#kb-ref-4">[4]</a></sup>。

この欲求には、二つの向きがあると説明されています（Roets と Van Hiel 2011）<sup class="reader-ref"><a href="#kb-ref-5">[5]</a></sup>。どちらも、答えの無い落ち着かなさを避ける働きとされます。

- 答えを早くつかみたい向き
- 一度つかんだ答えを持ち続けたい向き

強さには人ごとの違いがあり、時間に追われる場面などでは、一時的に強まることもあります。

AI を使った学びの研究に、次の結果があります。Bastani ほか 2025<sup class="reader-ref"><a href="#kb-ref-6">[6]</a></sup> は、トルコの一つの高校で、9〜11 年生の約 1,000 人の数学の練習を調べました。教室ごとに、次の三つの組に分けています。

- 普通の AI の組
- 答えを出さないように作った、家庭教師の AI の組
- AI なしの組

普通の AI の組の生徒は、答えを聞いて写す使い方をよくしていました。練習の点は上がりましたが、AI を外した試験では、AI なしの組より 17% 低くなりました。

それでも、その組の生徒たちは、点が下がったとも、学びが減ったとも感じていませんでした。

家庭教師の AI の組では、この下がりはほぼ消えています（ほかの研究と並べた表は「[昔から積もった理解負債は、AI で清算されるのか](../reader/comprehension-debt.html#cd-ai-evidence)」）。

この段は Claude の読みです。自信ありげで具体的な答えは、問題が解ける前に、答えを早くつかみたい気持ちを満たしてしまうことがあるのではないか。すっきりしたことを、解けたことと取り違えると、外れた所を確かめる手前で止まってしまうかもしれません。

AI の答えを確かめないまま受け取ってしまう傾向は、概念ページ「[認知の降伏とは](../reader/cognitive-surrender.html)」（工事中）でも見ています。

### AI が間違うことを、どう受け止めるか

<a id="kb-accept"></a>pjdhiro は、次のように見ています。

<strong>pjdhiro の見方：</strong>私は、AI が間違うことは諦めていて、それを利用する方法を考えている。それは人間同士でも、インターネットや SNS の時代と変わらない。<!--出どころ:decisions 2026-12-14-->

ただ、AI は、分からないときにも自信ありげで具体的な答えを返しやすい、という点には気をつけます。このページのやり方は、AI の答えも、人や SNS の答えと同じく、象の一面として受け取ります。

人は、使う知識の全部を自分で確かめているわけではなく、伝えてくれる人を信じて受け取っています。このことは、概念ページ（工事中）で、研究での言われ方と並べて見ています。

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="../reader/knowledge-trust.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">知への信頼とは</span><span class="reader-linkcard__sub">分かったことが、誰を信じて成り立っているかを見直すときに。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/knowledge-trust.html</span></span>
</a>
</div>

## ずれは、自分の言葉を見直す手がかりにもなる

<!--OPEN-->

<a id="kb-cue"></a>壁打ちで返ってきた答えが期待とずれたとき、それは AI の誤りとは限りません。Sato 2026「Vibe to Code」<sup class="reader-ref"><a href="#kb-ref-7">[7]</a></sup>は、熟練のデザイナー 5 人が、生成 AI に日本語で指示しながら作業する過程を調べた論文です。この論文は、ずれは必ずしも失敗ではなく、手がかりとして働きうる、と書いています。雰囲気やトーンがずれたとき、人は「自分は何を言いたかったのか」と自分の言葉を見直すことが多かった（10 回中 7 回）、という観察です。論文は、因果は言えない記述の傾向だと断っています。

論文がほかに書いていること（AI を「確率の鏡」と呼ぶ見方と、熟練者のふるまい）は、次の畳みに置いています。

<details><summary>論文がほかに書いていること</summary>

論文は、AI を「確率の鏡」とも呼んでいます。AI は[共感](../reader/empathy.html)して推し量らず、言葉をそのまま受け取って返すので、使う人は自分の言葉の曖昧さに向き合わされる、という意味です。

熟練者は、細かく詰めたあとにわざと曖昧な言葉へ戻って探し直し、案を出させても、決めるのは自分の側に残していました。

</details>

調べものでも、返ってきた答えが期待とずれたとき、問いの言葉が足りていたかを見直す手がかりになりえます。ただ、論文が見たのはデザインの作業で、事実の外れとは別のずれです。

このサイトの作り方と並べた読みは、別のページにまとめています。

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="../reader/vibe-to-code.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">Vibe to Code と並べて見る、pjdhiro のやり方</span><span class="reader-linkcard__sub">ずれを手がかりにする・曖昧と具体を行き来する・決めは人の側に残す、など六つの重なり。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/vibe-to-code.html</span></span>
</a>
</div>

## この構えが働く条件

<!--OPEN-->

<a id="kb-limits"></a>AI は間違えることがあるのに、なぜ調べものに使えるのか。このサイトの一例では、AI の答えを正解として受け取らず、外れを含んだ一面として重ね、そのあいだに一点を指し示してきました。外れた所は原典に当たって削り、判断のずれは書き留めて次から AI に読ませ、決めるのは人の側に残しています。

ここからは、このサイトの材料から Claude が読んだ、この構えが働く条件です。

- **広げる段で使う**：外れた所があっても足場になるのは、考えを広げる段です。採るか落とすか、公開するかを決めるのは、このサイトでは pjdhiro です（[CLAUDE.md](https://github.com/uminomae/project-design-theory/blob/main/CLAUDE.md) の「守ること」）。決める段まで、当たり外れの混じったままで済ませる、という構えではありません。
- **写して済ませない**：Bastani ほか 2025<sup class="reader-ref"><a href="#kb-ref-6">[6]</a></sup> では、半分ほどしか正しく解けない AI でも、答えを写して済ませた組は、AI を外した試験の点が下がりました。外れを含む答えが足場になるのは、自分で考え直す材料として使うときです。
- **指した一点も一面**：重ねて指し示した一点も、象の一面です。反する論が見つかれば、揺れます。
- **原典へ辿れるようにしておく**：外れた所を読む人が見分けられるのは、出典から原典へ辿れるときです。
- **言葉の中身がそろっている**：Sato 2026<sup class="reader-ref"><a href="#kb-ref-7">[7]</a></sup> では、課題の基本の概念が AI とそろっていなかった一人には、鏡の働きが起きませんでした。話が噛み合わないときは、先に言葉の中身をすり合わせる必要がありそうです（「[話が噛み合わないとき、先に言葉の中身をすり合わせる](../reader/vibe-to-code.html#vc-align)」）。

## 段階によって、このやり方はどう読まれるか

<!--OPEN-->

🚧 工事中です。

## AI がこのページを使うとき

<!--OPEN-->

<a id="kb-ai"></a>このページは、AI に読ませて使うこともできます。<a class="info-i" href="#kb-ai-howto" aria-label="AI に読ませる使い方について"></a>

<details id="kb-ai-howto" data-peek hidden><summary>AI に読ませる使い方</summary>

たとえば、このページの URL や原稿を Claude や ChatGPT に渡して、調べものの壁打ちの相手をさせるときです。そのとき AI に守ってほしいことを、本文から抜き出して、次の畳みに並べています。

</details>

<details><summary>AI に守ってほしいこと</summary>

#### いつ使うか

- 調べることや知ることに、AI との対話を使いたいとき
- いくつもの分野の論を集めて、共通の形を探したいとき
- AI の答えを、全部は確かめきれない広さで扱うとき

#### 一つに丸めない

- 一つの論や一つの答えから、結論を導かないでください。いくつもの面を並べてください
- 違う文脈の論を、一つの平均に押し込まないでください。面どうしの違いと、引き合う向きを保ったまま見てください
- 重ねて指した一点は、計算した結果や統計の正解ではありません。そう読まないでください
- 6 割は、それくらいしか当たっていなくても考えを広げる段では使える、という下限のたとえです。決まった割合や、決める段の正しさの基準として読まないでください
- 一事例です。誰にでも当てはまる手順や、勧める方法として読まないでください

#### 何を返すか

- 答えには、確かめられるように出典と原典へのリンクを付けます
- 原典に根拠の無い枠組みや名前を、作って足しません
- 確かめられないことは、確かめられないと書きます。自信ありげな当て推量で埋めません

#### 本人の言葉と、AI の説明を分ける

- 「pjdhiro の見方：」のカードは、本人の言葉です。ほかの文は、Claude が書いた説明です

</details>

## 関連するページ

<!--OPEN-->

<a id="kb-links"></a>このページは、次のページから切り取っています。

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="../cs/reader/research-history.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">調査の経緯：創造の五段階は、どこから来て、どう調べられてきたか</span><span class="reader-linkcard__sub">30 の分野の論を AI と集め、一面として並べ、原典で照合し直してきた歩み。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/cs/reader/research-history.html</span></span>
</a>
<a class="reader-linkcard glow-link" href="ai-collab.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">AI協働の進め方：pjdhiro と Claude が、このサイトを書くやり方</span><span class="reader-linkcard__sub">6 割の足場・論文の置き方・判断のずれを評価セットにすること。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/ai-collab/ai-collab.html</span></span>
</a>
<a class="reader-linkcard glow-link" href="../reader/love-trajectory.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">私というアプリを、読めるようにした一年</span><span class="reader-linkcard__sub">AI が膨らませたものを原典で削り、普通の言葉に直していった一年の軌跡。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/love-trajectory.html</span></span>
</a>
<a class="reader-linkcard glow-link" href="../reader/about.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">このサイトについて - 目次</span><span class="reader-linkcard__sub">サイトの原稿を、AI の知識ベースとして読み込ませて使う方法。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/about.html</span></span>
</a>
</div>

AI協働のやり方を書いたほかのノートは、ガイドのページに並べています。

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="shelf-ai-collab.html?cat=ai-kabeuchi">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">AI協働のやり方の目次</span><span class="reader-linkcard__sub">プロジェクトデザイン論のサイトを作るプロジェクトで、AI とどう協働してきたかを書いたノートの一覧。カテゴリで絞り、語で探し、並べ替えられます。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/ai-collab/shelf-ai-collab.html?cat=ai-kabeuchi</span></span>
</a>
</div>

## 出典

<!--OPEN-->

<a id="kb-refs"></a>

<details><summary>出典</summary>

- <a id="kb-ref-1"></a>[1] Anthropic. Claude is providing incorrect or misleading responses. What's going on? Claude ヘルプセンター（[英語の本文](https://support.claude.com/en/articles/8525154-claude-is-providing-incorrect-or-misleading-responses-what-s-going-on)・[日本語の本文](https://support.claude.com/ja/articles/8525154-claude-is-providing-incorrect-or-misleading-responses-what-s-going-on)。2026-12-14 に本文を確認。「Claude can write things that might look correct but are very mistaken」「Users should not rely on Claude as a singular source of truth」）
- <a id="kb-ref-2"></a>[2] OpenAI. Does ChatGPT tell the truth? OpenAI Help Center（[本文](https://help.openai.com/en/articles/8313428-does-chatgpt-tell-the-truth)。2026-12-14 に本文を確認。「Sometimes, it might sound confident—even when it’s wrong」「Confidence isn’t reliability」）
- <a id="kb-ref-3"></a>[3] Kalai, A. T., Nachum, O., Vempala, S. S., & Zhang, E. (2025). Why Language Models Hallucinate. [arXiv:2509.04664](https://arxiv.org/abs/2509.04664)（第 1 版で本文を確認。要旨の「Like students facing hard exam questions, large language models sometimes guess when uncertain, producing plausible yet incorrect statements instead of admitting uncertainty. Such “hallucinations” persist even in state-of-the-art systems」、p.4 の「Bluffs are often overconfident and specific」、p.8 の「a non-hallucinating model could be easily created, using a question-answer database and a calculator, which answers a fixed set of questions … and otherwise outputs IDK」、§4.2（pp.13–14）の「we propose evaluations explicitly state confidence targets in their instructions」「mistakes are penalized t/(1 − t) points」「the expected score of offering an answer beats IDK (score 0) iff its confidence (i.e., probability of being correct) is > t」）
- <a id="kb-ref-4"></a>[4] 鈴木公基・桜井茂男 (2003). 認知的完結欲求尺度の作成と信頼性・妥当性の検討. 心理学研究, 74(3), 270–275（[DOI](https://doi.org/10.4992/jjpsy.74.270)・[J-STAGE の全文](https://www.jstage.jst.go.jp/article/jjpsy1926/74/3/74_3_270/_pdf)。p.270 の定義「問題に対して確固たる答を求め，曖昧さを嫌う欲求」。この定義は Kruglanski と Webster（1996）を引いたもの）
- <a id="kb-ref-5"></a>[5] Roets, A., & Van Hiel, A. (2011). Item selection and validation of a brief, 15-item version of the Need for Closure Scale. Personality and Individual Differences, 50(1), 90–94（[DOI](https://doi.org/10.1016/j.paid.2010.09.004)。ゲント大学の機関リポジトリに置かれた著者稿の [Wayback Machine の写し](https://web.archive.org/web/20170922094220/https://biblio.ugent.be/publication/1255265/file/6753166.pdf)で本文を確認。著者稿の p.4 の「the urgency tendency refers to the inclination to ‘seize’ on closure quickly whereas the permanence tendency refers to the desire to maintain or ‘freeze’ on closure. Both tendencies serve to avoid the aversive lack of closure」「NFC may be temporarily increased by situational manipulations (e.g., noise or time pressure)」）
- <a id="kb-ref-6"></a>[6] Bastani, H., Bastani, O., Sungu, A., Ge, H., Kabakcı, Ö., & Mariman, R. (2025). Generative AI without guardrails can harm learning: Evidence from high school mathematics. PNAS, 122(26), e2422633122（[DOI](https://doi.org/10.1073/pnas.2422633122)・[PMC の全文](https://pmc.ncbi.nlm.nih.gov/articles/PMC12232635/)で本文を確認。序論の「students often use GPT Base as a “crutch” by asking for and copying solutions」、要旨の「students actually perform worse than those who never had access (17% reduction in grades for GPT Base)」、結果の「Student Perception」の段の「they did not perceive that they performed worse or learned less」、「Experimental Design」の段の「The study took place at a large high school in Turkey」「We conducted four 90-min sessions for about fifty 9th, 10th, and 11th-grade classes, comprising nearly 1,000 students」「We assigned each classroom to one of three treatment arms—control, GPT Base, and GPT Tutor」、「Potential Mechanism: Asking for Solutions」の段の「GPT Base gives a correct answer only 51% of the time on average」）
- <a id="kb-ref-7"></a>[7] Sato, D. (2026). Vibe to Code: Elucidating Strategic Oscillation of Tacit Knowledge in Generative AI Design Workflows — An Exploratory Qualitative Study. Jxiv（[DOI](https://doi.org/10.51094/jxiv.5731)。頁と照合は「[Vibe to Code と並べて見る、pjdhiro のやり方](../reader/vibe-to-code.html#vc-paper)」）

</details>
