# AI 壁打ちで自己分析する一例：自分にしか読めなかったやり方を、AI と言葉にする

<!--分類「AI 協働のやり方」のノート（カテゴリ AI 壁打ち）。検索の語（ai 壁打ち 自己分析・chatgpt 壁打ち 自己分析）に合わせた視点で、Claude が repo を見て、自己分析としてはっきり働いていると読めた使い方を取り出して紹介する（pjdhiro 2026-12-14・付箋 i20261213180400sde）。材料は repo にあるもの（規約の stance.md・corrections.md と、その git の履歴・私というアプリを、読めるようにした一年・心の現状分析手法）だけ。新しいやり方を足さない。カードは、それらのページで出すと決めた言葉の再掲。数は 2026-12-14 に git log --no-merges で数えた-->

<div class="reader-lead glow-card" id="ks-gist"><span class="reader-lead__label">ざっくりいうと</span>
<p>AI に問いを投げ、返ってきた答えを受けて考えを広げる。いわゆる AI 壁打ちを、自分を知ることに使う一例です。</p>
<p>このサイトを一緒に書いてきた Claude（AI）が、サイトの原稿と規約を置いた repo を見て、自己分析としてはっきり働いていると読めた使い方を取り出しました。紹介しているのは pjdhiro のやり方で、書いているのは Claude です。</p>
</div>

<p class="reader-summary__title">概要</p>

<div class="reader-lead"><span class="reader-lead__label">問い</span>
AI 壁打ちで自己分析をするとき、AI に何をさせ、返ってきた答えをどう扱えばよいか。
</div>

<div class="reader-lead"><span class="reader-lead__label">今の答え</span>
<p>pjdhiro のやり方で、Claude がいちばんはっきり働いていると読んだのは、AI に役を与えることではなく、自分の判断の仕方を AI が読める文書に書き出し、AI がそれで自分と同じように判断できるかを試すことです。</p>
<p>AI の予想が外れた所は、書き留めて文書に足します。外れた所が、そのまま自分の輪郭になります。</p>
<p>ほかに、本人の言葉と AI の文を分けておくこと、AI の読みを本人が正すこと、AI が膨らませたものを原典で削ること、判定の線を本人に残すこと、見方を手法として書き出して実際に使うこと、が働いています。</p>
</div>

<p class="reader-lead"><span class="reader-lead__label">注意</span>pjdhiro の実践の一事例で、どれが働いているかは Claude の読みです。診断や、人を判定する手順ではありません。引用のカードが pjdhiro の言葉で、ほかの文は Claude が書いています。このページは、このサイトの原稿と規約にあるものだけで組んでいます。</p>

## このページでいう、AI 壁打ちでの自己分析

<!--OPEN-->

<a id="ks-what"></a>このページでは、自分のことを AI に話し、返ってきた答えを受けて、また自分の言葉を書き直す、そのくり返しを、AI 壁打ちでの自己分析と呼びます。

AI に役（ペルソナ）を与えて答えさせるやり方は、決まった仕事の相手をさせるのに役立ちます。このページで取り出すのは、それとは別の、自分を知ることに向けた使い方です。

調べることや知ることに AI 壁打ちを使う話は、別のノートにまとめています。

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="ai-kabeuchi.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">AI 壁打ちのやり方の一例：6 割当たっていれば、発散思考の足場にする</span><span class="reader-linkcard__sub">調べること・知ることに AI 壁打ちを使うときの構え。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/ai-kabeuchi.html</span></span>
</a>
</div>

## Claude が「働いている」と読んだ物差し

<!--OPEN-->

<a id="ks-measure"></a>このページで取り上げるのは、次の三つがそろっている使い方です。物差しは Claude が決めました。

- **跡が残っている**：repo の文書や git の履歴に、やったことが残っていて、あとから読める
- **くり返し使われている**：一度きりでなく、作業のたびに使われている
- **本人の判断で直されている**：AI の書いたものが、そのまま残らず、本人の判断で採られたり落とされたりしている

## 自分の判断の仕方を、AI が読める文書にする

<!--OPEN-->

<a id="ks-stance"></a>このサイトの repo には、「[pjdhiro の見方と判断の仕方](https://github.com/uminomae/project-design-theory/blob/main/docs/rules/stance.md)」という文書があります。冒頭には、この repo の目標を、ここを読めば LLM が pjdhiro と同じように判断できること、と書いています。

中身は、世界の見方・判断の仕方（採るか落とすか・急がない・削る・残す・並べる など）・理論との距離・語彙・まだ決まっていないこと、の節に分かれています。どの行も、決めた見方を一般にした一文と、決めた日付だけで、発言の原文は写さない決まりです。

Claude は、書き始める前に毎回この文書を読みます。2026 年 11 月から 12 月半ばまでに、この文書には 745 回の変更が入っています（2026-12-14 時点・git の履歴）。

Claude がここをいちばんはっきり働いている所と読むのは、AI に「あなたは〇〇です」と役を与えるのとは向きが逆だからです。役を与えると、AI はその役の見方で答えます。この文書では、本人の判断の仕方そのものを外に書き出し、AI がそれを読んで本人と同じように判断できるかを試しています。

同じように判断できているかどうかは、しっくり感で pjdhiro が判定し、項目の数では測らない、と同じ文書に書いています。

## AI の予想が外れた所を、自分の輪郭として書き留める

<!--OPEN-->

<a id="ks-miss"></a>AI が pjdhiro の判断を読み違えたとき、その外れた所が、書き留める材料になります。stance.md の行には、「Claude はこちらを勧めて外れた」のような、Claude の予想が外れた記録が但し書きとして付いています。

Claude の予想は、学習した一般の見方に寄りがちです。下の誤りの型の一つめも、一般論に丸めることです。だから、Claude の予想が外れた所は、本人が一般の見方からどこで離れているかを示す目印になる、と Claude は読みます。自分一人で振り返るときには見えにくい所です。

Claude がくり返した外れ方は、別の文書「[Claude が繰り返す誤りの型](https://github.com/uminomae/project-design-theory/blob/main/docs/rules/corrections.md)」に、21 の型（一般論に丸める・二元で切る・急いで断定する など）に分けて置いています。

ずれは AI の誤りとは限らず、自分の言葉を見直す手がかりにもなる、という話は、調べもののノートの章にあります。

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="ai-kabeuchi.html#kb-cue">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">AI 壁打ちのやり方の一例：6 割当たっていれば、発散思考の足場にする：ずれは、自分の言葉を見直す手がかりにもなる</span><span class="reader-linkcard__sub">期待とずれた答えを、AI の誤りとして消すだけでなく、自分の言葉を見直す入口にする。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/ai-kabeuchi.html#kb-cue</span></span>
</a>
</div>

## 本人の言葉と、AI の文を分けておく

<!--OPEN-->

<a id="ks-voice"></a>このサイトのページでは、pjdhiro の言葉は「pjdhiro の見方：」などのカードで引き、ほかの文は Claude が書いた説明として分けています。カードには、どこで出た言葉かの目印を付けています。

自己分析で AI を使うと、AI がまとめた自分の説明が、いつのまにか自分の言葉のように思えてきます。分けておくと、どこまでが本人の言葉で、どこからが AI の読みかを、あとから見分けられます。

カードが、なぜその言葉が出たのかの文なしに置かれていないかは、自動の検査でも見ています（「[AI 壁打ちのやり方の一例](ai-kabeuchi.html#kb-check)」）。

## AI の読みを、本人が正す

<!--OPEN-->

<a id="ks-readable"></a>AI は、本人について、もっともらしい読みを返します。その読みを本人が正すことも、自己分析として働いています。

pjdhiro の一年の作業を振り返るページを書いたとき、Claude は、出発点を自分の悪い所を直す作業（デバッグ）だったのでは、と読みました。pjdhiro はこう正しています。

<strong>pjdhiro の振り返り：</strong>デバッグしたかったわけではないのです。バグが見つかることはウェルカムでしたが。最初は、動いてるコードの可読性を高めたんだと思いますよ。シンプルで短いのだけど、本人にしかわからなかった。<!--出どころ:decisions 2026-12-14-->

（「[私というアプリを、読めるようにした一年](love-trajectory.html#lt-why)」）

ソフトウェアの言葉で言うと、動きを変えずにコードを読みやすく整える、リファクタリングに当たります。AI の読みが外れたことで、出発点は直すことでなく、読めるようにすることだった、と言葉になりました。

## AI が膨らませたものは削り、決めるのは自分のしっくり感

<!--OPEN-->

<a id="ks-cut"></a>AI と自分の考えを広げていくと、AI は、もっともらしい名前の付いた枠組みも書きます。pjdhiro の場合は「5 つの柱」「4 層モデル」のようなものでした。それらは、原典にあるか、自分が理解できるかで確かめ、根拠の無いものは外しました。

LLM の言葉で言うと、もっともらしいのに裏付けの無い出力、いわゆるハルシネーションです。自己分析では、それが自分についての説明として返ってくるので、気づきにくくなります。

採るか落とすかを最後に決めるのは、本人のしっくり感です。数理として正しい図でも、本人に分かりづらければ落としました。

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="love-trajectory.html#lt-cut">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">私というアプリを、読めるようにした一年 — AI と、自分のやり方を言葉にする：AI が膨らませたものを、原典に当たって削った</span><span class="reader-linkcard__sub">原典に根拠の無い枠組みを外し、言葉の定義を一つずつ守った時期。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/love-trajectory.html#lt-cut</span></span>
</a>
<a class="reader-linkcard glow-link" href="love-trajectory.html#lt-plain">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">私というアプリを、読めるようにした一年 — AI と、自分のやり方を言葉にする：普通の言葉で書き、しっくりこないものを落とした</span><span class="reader-linkcard__sub">主張を見立てにとどめ、教科書のような普通の文に直していった時期。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/love-trajectory.html#lt-plain</span></span>
</a>
</div>

## 外の物差しに照らし、判定は自分に委ねる

<!--OPEN-->

<a id="ks-check"></a>自分の見方そのものも、外の資料に照らして確かめ直しています。2026 年 10 月、pjdhiro は、ものの見方の広さを成人の発達の段階で見立てる道具（[スクリーナー](stages-screener.html)）を、論文と照らして作り直しました。前に自分で作った版の目印が、論文の言う段階とずれていたところを直しています。

段階の移り変わりの途中にいる人をどう判定するかを決めるところで、pjdhiro はこう言っています。

<strong>pjdhiro の判断：</strong>移行期の判定は削除。グラデーションとして本人に判断を委ねたほうがいい<!--出どころ:decisions 2026-12-14-->

（「[私というアプリを、読めるようにした一年](love-trajectory.html#lt-check)」）

外の物差しは、自分を読む手がかりにはなりますが、自分に線を引く役は、物差しにも AI にも渡していません。

## 見方を手法として書き出し、実際に使って鍛える

<!--OPEN-->

<a id="ks-method"></a>pjdhiro は、自分や目の前の人の心のいまを見るやり方を、五つの見方（初期化する止観・溶け込む・照らし合わせる・要因に分ける・モデル化する）として、一つのページに書き出しています。そのページには、このやり方を鍛えるには実際に実装してみるのがよく、その一つが、自分をデバッグする・リファクタリングすることだ、という pjdhiro の見方も置いています（「[心の現状分析手法](psyche-asis.html#pa-train)」）。

書き出した手法は、AI に読ませて、同じ見方で自分を見直す相手にもできます。

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="psyche-asis.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">心の現状分析手法（私の場合）</span><span class="reader-linkcard__sub">初期化する・溶け込む・照らし合わせる・要因に分ける・モデル化する。自分や目の前の人の心のいまを見る、pjdhiro のやり方。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/psyche-asis.html</span></span>
</a>
</div>

分けて見る作業を続けるうちに、書いていた本人のほうが変わっていった、と pjdhiro は振り返っています。

<strong>pjdhiro の振り返り：</strong>私は私をメタ認知で分解しました。関数を切り分けるようにモジュールとして切り分け、発達段階のようなリストにまとめたりもしました。そのせいで処理速度が上がり、認知限界を超えない範囲でメモリ上で扱える量が増えました。扱える量が増えた結果、広く扱えるようになりました。そんな洗練というか、バージョンアップもありました。分析だったはずなのに。これもよくあることですよね。<!--出どころ:decisions 2026-12-14-->

（「[私というアプリを、読めるようにした一年](love-trajectory.html#lt-changed)」）

## この使い方が働く条件

<!--OPEN-->

<a id="ks-limits"></a>ここからは、このサイトの材料から Claude が読んだことです。

- **時間がかかる**：pjdhiro は、心の現状分析手法の実践が意思決定に役立つまでに、5 年ほどかかったと書いています（「[心の現状分析手法](psyche-asis.html#pa-train)」の「この記述を、どう受け取るか」）。判断の仕方の文書も、作業のたびに少しずつ足して育てています。
- **決めるのは本人の側に残す**：AI の答えも外の物差しも、自分を読む手がかりです。採るか落とすか、自分をどう読むかを決めるのは本人です。
- **根拠を辿れるようにしておく**：AI が自分について書いたことは、原典や自分の記録に辿れるときに確かめられます。pjdhiro の場合は、文書の変更が git の履歴に残り、一年の経緯もブログの投稿から辿れます。
- **診断の代わりにはしない**：心の現状分析手法のページと同じく、診断や人を判定する手順としては使いません。

## AI がこのページを使うとき

<!--OPEN-->

<a id="ks-ai"></a>このページは、AI に読ませて使うこともできます。たとえば、このページの URL や原稿を Claude や ChatGPT に渡して、自己分析の壁打ちの相手をさせるときです。この節は、そのとき AI に守ってほしいことを、本文から抜き出して並べたものです。

### いつ使うか

- 自分の判断の仕方や考え方を、AI との対話で言葉にしたいとき
- 自分について AI が書いた説明を、どう扱うか迷うとき

### 一つに丸めない

- 一事例です。誰にでも当てはまる手順や、勧める方法として読まないでください
- 診断や、人を判定する手順として使わないでください

### 何を返すか

- 本人の判断を予想するときは、予想として示し、外れたら、どこが外れたかを本人が書き留められる形で返します
- 原典や本人の記録に根拠の無い枠組みや名前を、作って足しません
- 判定の線を引かず、どう読むかは本人に委ねます

### 本人の言葉と、AI の説明を分ける

- 「pjdhiro の振り返り：」などのカードは、本人の言葉です。ほかの文は、Claude が書いた説明です

## 関連するページ

<!--OPEN-->

<a id="ks-links"></a>このページは、次のページと repo の文書から切り取っています。

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="love-trajectory.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">私というアプリを、読めるようにした一年</span><span class="reader-linkcard__sub">名前を付け、AI と広げ、原典で削り、普通の言葉に直していった一年の軌跡。当時の投稿と記録へのリンクつき。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/love-trajectory.html</span></span>
</a>
<a class="reader-linkcard glow-link" href="psyche-asis.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">心の現状分析手法（私の場合）</span><span class="reader-linkcard__sub">自分や目の前の人の心のいまを見る、五つの見方。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/psyche-asis.html</span></span>
</a>
<a class="reader-linkcard glow-link" href="ai-collab.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">AI協働の進め方：pjdhiro と Claude が、このサイトを書くやり方</span><span class="reader-linkcard__sub">pjdhiro が問い、Claude が調べて答える進め方の全体。判断のずれを評価セットにすること。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/ai-collab.html</span></span>
</a>
</div>

AI協働のやり方を書いたほかのノートは、ガイドのページに並べています。

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="shelf-ai-collab.html?cat=ai-kabeuchi">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">AI協働のやり方 ノート集</span><span class="reader-linkcard__sub">AI 壁打ちほか、調べること・知ることに AI を使うノートの一覧。カテゴリで絞り、語で探し、並べ替えられます。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/shelf-ai-collab.html?cat=ai-kabeuchi</span></span>
</a>
</div>
