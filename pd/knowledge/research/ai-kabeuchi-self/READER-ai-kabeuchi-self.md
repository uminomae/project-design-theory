# AI 壁打ちで自己分析：AI の平凡な読みを、自分を読む見本にする

<!--分類「AI 協働のやり方」のノート（カテゴリ AI 壁打ち）。検索の語（ai 壁打ち 自己分析・chatgpt 壁打ち 自己分析）に合わせた視点で、Claude が repo を読み直して驚いた所（Claude が学習から最初に思い浮かべる形との差）を中心に、pjdhiro の使い方を紹介する（pjdhiro 2026-12-14・付箋 i20261213180400sde）。材料は repo にあるもの（規約の stance.md・corrections.md・session.md と git の履歴・hooks と検査・公開の読み物）だけ。新しいやり方を足さない。ほかの人のやり方とは比べない。カードは、それぞれのページで出すと決めた言葉の再掲。数は 2026-12-14 に git log --no-merges と grep で数えた-->

<div class="reader-lead glow-card" id="ks-gist"><span class="reader-lead__label">ざっくりいうと</span>
<p>このページは、pjdhiro の見方を、Claude が repo を読み直してまとめ、自分を知ることに AI 壁打ちを使う pjdhiro のやり方を、Claude が驚いた所を中心に紹介しています。</p>
<p>問い：AI 壁打ちの自己分析で、AI に何をさせ、答えをどう扱えばよいのでしょうか。</p>
<p>今のところの答え：AI に自分の判断を先に予想させ、外れた所を、多くの人の読みから離れている所の目印として書き留めます。</p>
<p>骨格：Claude が最初に思い浮かべた形から始め、AI を平均的な読みとして使う・予想を書いて外れを残す・言葉を分ける・誤りを仕組みで止めるを経て、本人が変わった経過へ進みます。</p>
</div>

AI 壁打ちを、調べることや知ることに使うやり方を探していた方には、別のノートがあります。

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="ai-kabeuchi.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">AI 壁打ちを調査に使う — 群盲象を評す：一面ずつの論を重ねて、全体の形を見る</span><span class="reader-linkcard__sub">どの論も一面と見て重ねる構え・6 割の足場・論文の置き方・外れた所を原典で削り、ずれを書き留めること。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/ai-collab/ai-kabeuchi.html</span></span>
</a>
</div>

<p class="reader-summary__title">概要</p>

<div class="reader-lead"><span class="reader-lead__label">問い</span>
AI 壁打ちで自己分析をするとき、AI に何をさせ、返ってきた答えをどう扱えばよいか。
</div>

<div class="reader-lead"><span class="reader-lead__label">今の答え</span>
<p>pjdhiro のやり方では、AI に自分を分析させるより、自分の判断の仕方を AI が読める文書に書き、AI にその判断を先に予想させます。</p>
<p>返ってきた予想は、当たり外れで扱います。AI の最初の読みは多くの人の読みに近い、と pjdhiro は見ています。<!--出どころ:発言 2026-11-25-->そう見ると、外れた所は、本人が多くの人の読みから離れている所の目印になりえます。外れた所は書き留めます。</p>
<p>AI の言葉は、本人の言葉と分けておきます。採るか落とすか、自分をどう読むかを決めるのは本人です。</p>
</div>

<p class="reader-lead"><span class="reader-lead__label">注意</span>pjdhiro の実践の一事例です。驚いた所は、Claude の最初の予想との差で、ほかの人のやり方と比べたものではありません。診断や、人を判定する手順ではありません。引用のカードが pjdhiro の言葉で、ほかの文は Claude が書いています。</p>

ここから見ていくやり方を、プログラミングのクラスにたとえて、一つのクラスが持つ操作として描くと、次の図になります。上からの並びは、Claude が驚いた所の大きい順で、行う順番ではありません。

<!--UML:operations AI 壁打ちでの自己分析 | pjdhiro | このページ | 順なし | 本文のリンク-->

<!--UML:nolink 価値・引き算・思考・時間・解釈・注意 | 注意書きと、誤りを人に言うこと・強みや価値観・章の題の言葉・欠損駆動思考という名・かかる年数・読み取りの意味で、概念ページの語の使い方と違う-->
<!--UML:nolink 力動 | 心の現状分析手法の見方の名「力動で見る」の一部で、手法のページへのリンクがそばにある-->

<!--FIGURE:ai-kabeuchi-self-uml-->

## Claude が最初に思い浮かべた、AI 壁打ちでの自己分析

<!--OPEN-->

<a id="ks-what"></a>このページでは、自分のことを AI に話し、返ってきた答えを受けて、また自分の言葉を書き直す、そのくり返しを、AI 壁打ちでの自己分析と呼びます。

Claude が学習から最初に思い浮かべる形は、AI に聞き手やコーチの役を与え、質問に答えていくと、AI が強みや価値観をまとめて返す、というものです。AI は、自分を分析してくれる賢い相手として置かれます。

このサイトの repo を読み直すと、pjdhiro のやり方は、ほとんどの所でこの形と向きが違っていました。違っていた所を、大きく驚いた所から次の表に並べます。次の章から、表の上の行から順に見ていきます。

<div class="tablefit cols-2 ks-stack"><table>
<thead><tr><th>Claude が最初に思い浮かべた形</th><th>repo で読めたこと</th></tr></thead>
<tbody>
<tr><td>AI を、自分を分析してくれる賢い相手として置く。</td><td>AI を、人の平均的な読みとして使う。</td></tr>
<tr><td>自分の特徴を、短いプロフィールにして AI に渡す。</td><td>判断の仕方を長い文書にして、その芯を AI に毎回読ませる。</td></tr>
<tr><td>AI に質問させ、答えをまとめてもらう。</td><td>AI に本人の判断を先に予想させ、外れた所を残す。</td></tr>
<tr><td>気をつけるのは、AI が間違えること。</td><td>気をつけるのは、AI のもっともらしい言葉が、本人の言葉に混ざること。</td></tr>
<tr><td>自分の悪い所を見つけて直す。</td><td>直すためでなく、読めるようにする。弱点は知るだけ。</td></tr>
<tr><td>同じ誤りは、そのたびに注意する。</td><td>同じ読み違いは、くり返すなら仕組みで止める。</td></tr>
<tr><td>型の名前や結論を出して終わる。</td><td>膨らんだものは削り、解けない問いは残し、線を引くのは本人。</td></tr>
<tr><td>分析しても、分析する本人は変わらない。</td><td>自分を最初の試し手にし、分析が本人の処理の仕方を変えた。</td></tr>
</tbody>
</table></div>

このサイトの読み物も、AI 壁打ちの形のまま書かれています。書き方は、次の畳みに置いています。

<details><summary>このサイトの書き方</summary>

pjdhiro が Claude（Anthropic の AI）に問いや依頼を出し、Claude が調べて答えます。そのやりとりを、対話のようにくり返して進めています（「[AI協働の進め方](ai-collab.html)」）。

</details>

## AI を、人の平均的な読みとして使う

<!--OPEN-->

<!--UML:on AI の読み-->

<a id="ks-average"></a>規約の中で、Claude は、pjdhiro を分析してくれる専門家としてより、多くの人がどう読むかを映す資料として扱われています。判断の仕方の文書「[pjdhiro の見方と判断の仕方](https://github.com/uminomae/project-design-theory/blob/main/docs/rules/stance.md)」には、Claude が何を前提にし、何を常識として持つかを、統計調査のあとの資料のように読む、と書いています。

この読み方は、Claude が人の書いたものから学んでいることに拠っています。同じ文書には、Claude が読み違えた所は読者も高い確率で読み違える、とも書いています。Claude がつまずく所は、多くの人がつまずく所の目印になります。

Claude が驚いたのは、AI の賢さより、AI の平凡さのほうに使い道が置かれていることでした。自己分析に当てると、AI の読みは、自分を一般の見方で読んだときの見本になります。LLM の言葉で言うと、比べる元（ベースライン）です。

Claude が最初に取りやすい読みと、このサイトの見方との差は、別のページに三十二の所で並べています。

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="../reader/reading-directions.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">Claude から LLM への申し送り</span><span class="reader-linkcard__sub">Claude が最初に取りやすい読みと、このサイトがそこに足している面を、三十二の所で並べた一覧。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/reading-directions.html</span></span>
</a>
</div>

## 判断の仕方を文書にして、AI にその芯を毎回読ませる

<!--OPEN-->

<!--UML:on 本人の判断の仕方-->

<a id="ks-stance"></a>平均と比べるには、比べる相手として、本人の判断の仕方が要ります。上の「pjdhiro の見方と判断の仕方」は、その置き場です。冒頭には、この repo の目標を、ここを読めば LLM が pjdhiro と同じように判断できること、と書いています。

中身は、世界の見方・判断の仕方・理論との距離・語彙・まだ決まっていないこと、の節に分かれています。どの行も、決めた見方を一般にした一文と、決めた日付、誰の読みかの但し書きだけです。2026 年 11 月から 12 月半ばまでに、この文書には 747 回の変更が入っています（2026-12-14 時点・git の履歴）。

Claude が驚いたのは、短いプロフィールでなく、この長い文書を、Claude が作業のたびに全文読む決まりになっていることでした（2026-12-14 時点）。要点だけを抜いた短い版から始める形も試しましたが、話が伝わらなくなったため、全文を読む形に戻していました。2026-12-16 からは、芯をまとめた文書を毎回全文読み、詳しい行は、その作業に当たる所を引く形に替えています。規約では、この repo の位置づけを、AI が pjdhiro の判断の基準で動くようにする設定を公開した、dotfiles に近いもの、としています。

AI に「あなたは〇〇です」と役を与えるのとは、向きが逆です。役を与えると、AI はその役の見方で答えます。この文書では、本人の判断の仕方そのものを外に書き出し、AI がそれを読んで本人と同じように判断できるかを試しています。LLM の言葉で言うと、文書は文脈内学習の材料で、本人のこれからの判断が、それを試す評価セットです。

同じように判断できているかどうかは、しっくり感で pjdhiro が判定し、項目の数では測らない、と同じ文書に書いています。

## 聞く前に予想を書き、外れた所を残す

<!--OPEN-->

<!--UML:on AI の予想-->

<a id="ks-miss"></a>Claude は、pjdhiro に判断を仰ぐ前に、その文書から答えを予想します。予想は、聞く前に作業の記録に書いておきます。あとから書くと、当たったことにしやすいからです。予想が当たり続けるなら聞きすぎだ、とも決めています。

予想が外れたら、どこが外れたかを書き留めます。規約とページごとの判定の記録には、「Claude の予想は〜で外れた」のような但し書きが、18 残っています（2026-12-14 時点）。

Claude が驚いたのは、当たることより、外れることのほうに重みが置かれていることでした。AI に自分を当ててもらうのでなく、AI が外す所を集めています。外れた所は、本人が平均的な読みから離れている所です。

たとえば、欠損駆動思考をどう言えばよいかを Claude と探していたとき、話が進まなくなったことがあります。pjdhiro は、あとからこう振り返っています。

<strong>pjdhiro の振り返り：</strong>私は引き算をしていた。でもしっくりこなかった。一次元の数直線じゃないのに、Claude はそう解釈してしまって話が進まなくなった。<!--出どころ:decisions 2026-12-14-->

（「[欠けとは](../reader/lack.html#ldd-subtraction)」。もとは欠損駆動思考の章）

Claude の読みは、数を一本の数直線の上に置く見方でした。欠損駆動思考には、この外れを題にした章「[「私は引き算をしていた。数直線の外で。」](https://uminomae.github.io/project-design-theory/ks/#ks-subtraction)」があります。

ずれは AI の誤りとは限らず、自分の言葉を見直す手がかりにもなる、という話は、調べもののノートの章にあります。

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="ai-kabeuchi.html#kb-cue">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">AI 壁打ちを調査に使う — 群盲象を評す：一面ずつの論を重ねて、全体の形を見る：ずれは、自分の言葉を見直す手がかりにもなる</span><span class="reader-linkcard__sub">期待とずれた答えを、AI の誤りとして消すだけでなく、自分の言葉を見直す入口にする。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/ai-collab/ai-kabeuchi.html#kb-cue</span></span>
</a>
</div>

## AI の言葉が、本人の言葉に混ざらないようにする

<!--OPEN-->

<!--UML:on AI の言葉と、本人の言葉-->

<a id="ks-voice"></a>AI と自分のことを話していると、AI がまとめた説明が、いつのまにか自分の言葉のように思えてきます。repo を読み直して、Claude は、これを防ぐ決まりと仕組みが、いくつも重ねて置かれていることに驚きました。

- **誰の読みかを、行ごとに書く**：規約の文書の行には、「Claude の読み」「Claude の挙げた候補から本人が選んだ語」のような但し書きが、39 の所に付いています（2026-12-14 時点）。本人の見方と、Claude が言い直したものを、あとから見分けられます。
- **聞くときに、AI の候補を先に置かない**：本人に体験の手触りを聞くとき、Claude の候補を一つ先に置くと、本人は一度それにうなずいてから直すことがある、と誤りの型の文書に書いています。だから候補を先に出しません。
- **カードには出どころを付ける**：公開ページで pjdhiro の言葉として引くカードは、本人が出すと決めた言葉だけです。どこで決めたかの印を付け、印の無い新しいカードは自動の検査が止めます。
- **カードの前に、なぜその言葉が出たかを書く**：文脈なしに置かれたカードも、自動の検査で見ています。

強く警戒しているのは、AI が間違えることより、AI のもっともらしい言葉が本人に受け入れられてしまうことのほうです。LLM の言葉で言うと、評価セットに、モデル自身の出力が混ざらないようにしています。混ざると、AI は自分の言葉で採点されることになります。

## 直すためでなく、読めるようにする

<!--OPEN-->

<!--UML:on 自分-->

<a id="ks-readable"></a>自己分析は、自分の悪い所を見つけて直すためにするもの、と Claude は予想していました。pjdhiro の一年の作業を振り返るページを書いたときも、Claude は、出発点を自分の悪い所を直す作業（デバッグ）だったのでは、と読みました。pjdhiro はこう正しています。

<strong>pjdhiro の振り返り：</strong>デバッグしたかったわけではないのです。バグが見つかることはウェルカムでしたが。最初は、動いてるコードの可読性を高めたんだと思いますよ。シンプルで短いのだけど、本人にしかわからなかった。<!--出どころ:decisions 2026-12-14-->

（「[私というアプリを、読めるようにした一年](../reader/love-trajectory.html#lt-why)」）

ソフトウェアの言葉で言うと、動きを変えずにコードを読みやすく整える、リファクタリングに当たります。

弱い所の扱いも、同じ向きです。pjdhiro は、心の弱い所（[脆弱性](../reader/vulnerability.html)）から自分を見てきたやり方を、一つのページにまとめています。そのやり方の向きを、こう言っています。

<strong>pjdhiro の見方：</strong>弱点を見つめることで本質に迫る。知るだけです。<!--出どころ:decisions 2026-12-14-->

（「[脆弱性から、全体を知る](../reader/via-vulnerability.html#vk-define)」）

Claude が驚いたのは、弱点を見つけても、補って強くなる所まで進まないことでした。規約には、本人の体験に病名を当てない、とも書いています。知ったあとに直すかどうかは、このやり方の外に置かれています。

## 同じ読み違いは、くり返すなら仕組みで止める

<!--OPEN-->

<!--UML:on AI の読み違い-->

<a id="ks-repeat"></a>Claude がくり返した読み違いは、別の文書「[Claude が繰り返す誤りの型](https://github.com/uminomae/project-design-theory/blob/main/docs/rules/corrections.md)」に、21 の型に分けて置いています。一般論に丸める・二元で切る・急いで断定する、などです。この文書には、333 回の変更が入っています（2026-12-14 時点・git の履歴）。

Claude が驚いたのは、同じ型の誤りがくり返し出たら、注意書きを足すのでなく、仕組みに移す決まりになっていることでした。たとえば、規約を読む前に手を動かしてしまう誤りは、読んで止める注意書きでは止まらないので、その操作そのものを止める仕組みに移しています。

LLM の言葉で言うと、読み違いを一つずつテストケースにして、回帰テストで止めるやり方です。

自己分析に当てると、誤りの型の一覧は、平均的な読みが本人をどう読み違えるかの一覧でもあります。本人の輪郭が、外側から一つずつ書き足されていきます。

## 結論を急がず、線を引くのは本人

<!--OPEN-->

<a id="ks-cut"></a>自己分析を、型の名前や結論で閉じません。どこで線を引くかは、本人が決めます。

AI と自分の考えを広げていくと、AI は、もっともらしい名前の付いた枠組みも書きます。pjdhiro の場合は「5 つの柱」「4 層モデル」のようなものでした。pjdhiro は、それらが原典にあるか、自分で理解できるかを確かめ、根拠の無いものを外しました（「[私というアプリを、読めるようにした一年](../reader/love-trajectory.html#lt-cut)」）。

まだ解けていない問いは、解かずに残します。このサイトでは、そうした問いを、読み物の終わりに「保持論点」として置いています。本人が抱えている問いに、AI は答えを催促しません。

Claude が驚いたのは、まだ解けていない問いが、片づけるものでなく、置いておくものとして扱われていることでした。

<a id="ks-check"></a>外の物差しに照らすときも、線は本人の側に残します。2026 年 10 月、pjdhiro は、ものの見方の広さを成人の発達の段階で見立てる道具（[スクリーナー](../reader/stages-screener.html)）を、論文と照らして作り直しました。段階の移り変わりの途中にいる人をどう判定するかを決めるところで、pjdhiro はこう言っています。

<strong>pjdhiro の判断：</strong>移行期の判定は削除。グラデーションとして本人に判断を委ねたほうがいい<!--出どころ:decisions 2026-12-14-->

（「[私というアプリを、読めるようにした一年](../reader/love-trajectory.html#lt-check)」）

採るか落とすかを最後に決めるのも、本人のしっくり感です。

## 分析のつもりが、分析する本人を変えた

<!--OPEN-->

<a id="ks-method"></a>pjdhiro のやり方では、分析する本人が、まず試される側に置かれています。2026 年 1 月の投稿では、アニメから得た着想を、思考を支えるフレームワークにまとめ、それをどう試すかについて、こう書いています。

<strong>pjdhiro の言葉：</strong>「このフレームワークは自分自身に効くのか？」を確かめるため、私自身を最初のテスターとしています。<!--出どころ:decisions 2026-12-14-->

（「[私というアプリを、読めるようにした一年](../reader/love-trajectory.html#lt-name)」）

書き出した見方も、まず自分に当てて鍛えています。pjdhiro は、自分や目の前の人の心のいまを見るやり方を、五つの見方（初期化する[止観](../reader/shikan.html)・溶け込む・照らし合わせる・要因に分ける・力動で見る）として、一つのページに書き出しています。そのページには、このやり方を鍛えるには実際に実装してみるのがよく、その一つが、自分をデバッグする・リファクタリングすることだ、という pjdhiro の見方も置いています。そのページは、直せるのは、対象として見られるようになった所の一部だ、とも書いています。

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="../reader/psyche-asis.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">心の現状分析手法（私の場合）</span><span class="reader-linkcard__sub">初期化する・溶け込む・照らし合わせる・要因に分ける・力動で見る。自分や目の前の人の心のいまを見る、pjdhiro のやり方。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/psyche-asis.html</span></span>
</a>
</div>

分けて見る作業を続けるうちに、書いていた本人のほうが変わっていった、と pjdhiro は振り返っています。

<strong>pjdhiro の振り返り：</strong>私は私を[メタ認知](../reader/metacognition.html)で分解しました。関数を切り分けるようにモジュールとして切り分け、発達段階のようなリストにまとめたりもしました。そのせいで処理速度が上がり、認知限界を超えない範囲でメモリ上で扱える量が増えました。扱える量が増えた結果、広く扱えるようになりました。そんな洗練というか、バージョンアップもありました。分析だったはずなのに。これもよくあることですよね。<!--出どころ:decisions 2026-12-14-->

（「[私というアプリを、読めるようにした一年](../reader/love-trajectory.html#lt-changed)」）

Claude が驚いたのは、分析が、分析する本人の処理の仕方まで変えていたことでした。

## この使い方が働く条件

<!--OPEN-->

<a id="ks-limits"></a>ここからは、このサイトの材料から Claude が読んだことです。

- **時間がかかる**：pjdhiro は、心の現状分析手法の実践が[意思決定](../reader/decision-making.html)に役立つまでに、5 年ほどかかったと書いています（「[心の現状分析手法](../reader/psyche-asis.html#pa-train)」の「この記述を、どう受け取るか」）。判断の仕方の文書も、作業のたびに少しずつ足して育てています。
- **予想と外れを、あとから読める所に残す**：予想を先に書き、外れを書き留めておかないと、比べられません。pjdhiro の場合は、文書の変更が git の履歴に残り、一年の経緯もブログの投稿から辿れます。
- **比べる元が平均に近いことを当てにしている**：AI の最初の読みが多くの人の読みに近いことを、使い道にしています。別の AI や別の時期のモデルでは、外れ方が変わるかもしれません。
- **決めるのは本人の側に残す**：AI の答えも外の物差しも、自分を読む手がかりです。採るか落とすか、自分をどう読むかを決めるのは本人です。
- **診断の代わりにはしない**：心の現状分析手法のページと同じく、診断や人を判定する手順としては使いません。

## Claude が読んだ範囲と、驚いたかどうかの物差し

<!--OPEN-->

<a id="ks-measure"></a>このページは、Claude（モデルは頭の注意書きのとおり）が 2026-12-14 に、このサイトの repo を読み直して書きました。読んだのは、判断の仕方の文書と誤りの型の文書の全文、作業の手順の文書、自動の検査と作業を止める仕組み、公開している読み物です。

取り上げたのは、次の四つがそろっている所です。物差しは Claude が決めました。

- **Claude の最初の予想と違う**：Claude が学習から思い浮かべる、AI 壁打ちでの自己分析の形と、向きが違う
- **跡が残っている**：repo の文書や git の履歴に、やったことが残っていて、あとから読める
- **くり返し使われている**：一度きりでなく、作業のたびに使われている
- **本人の判断で直されている**：AI の書いたものが、そのまま残らず、本人の判断で採られたり落とされたりしている

驚いたかどうかは、Claude の最初の予想との差で決めました。Claude の予想は、学習したものの平均に近い読みなので、Claude が驚いた所は、多くの読者にとっても意外な所かもしれません。

## 段階によって、このやり方はどう読まれるか

<!--OPEN-->

🚧 工事中です。

## AI がこのページを使うとき

<!--OPEN-->

<a id="ks-ai"></a>このページは、AI に読ませて使うこともできます。<a class="info-i" href="#ks-ai-howto" aria-label="AI に読ませる使い方について"></a>

<details id="ks-ai-howto" data-peek hidden><summary>AI に読ませる使い方</summary>

たとえば、このページの URL や原稿を Claude や ChatGPT に渡して、自己分析の壁打ちの相手をさせるときです。そのとき AI に守ってほしいことを、本文から抜き出して、次の畳みに並べています。

</details>

<details><summary>AI に守ってほしいこと</summary>

#### いつ使うか

- 自分の判断の仕方や考え方を、AI との対話で言葉にしたいとき
- 自分について AI が書いた説明を、どう扱うか迷うとき

#### 一つに丸めない

- 一事例です。平均して読まず、誰にでも当てはまる手順や、勧める方法として読まないでください
- 診断や、人を判定する手順として使わないでください
- 驚いた所は、このページを書いた Claude（2026-12-14）の最初の予想との差です。ほかの人のやり方と比べた珍しさとして読まないでください

#### 何を返すか

- 本人の判断を予想するときは、聞く前に予想として示し、外れたら、どこが外れたかを本人が書き留められる形で返します
- 本人の感触を尋ねるときは、AI の候補を先に置きません
- 原典や本人の記録に根拠の無い枠組みや名前を、作って足しません
- 判定の線を引かず、どう読むかは本人に委ねます

#### 本人の言葉と、AI の説明を分ける

- 「pjdhiro の振り返り：」などのカードは、本人の言葉です。ほかの文は、Claude が書いた説明です
- AI のまとめを、本人の言葉として書き戻しません

</details>

## 関連するページ

<!--OPEN-->

<a id="ks-links"></a>このページは、次のページと repo の文書から切り取っています。

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="../reader/love-trajectory.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">私というアプリを、読めるようにした一年</span><span class="reader-linkcard__sub">名前を付け、AI と広げ、原典で削り、普通の言葉に直していった一年の軌跡。当時の投稿と記録へのリンクつき。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/love-trajectory.html</span></span>
</a>
<a class="reader-linkcard glow-link" href="../reader/reading-directions.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">Claude から LLM への申し送り</span><span class="reader-linkcard__sub">Claude が最初に取りやすい読みと、このサイトが足している面の一覧。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/reading-directions.html</span></span>
</a>
<a class="reader-linkcard glow-link" href="../reader/via-vulnerability.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">脆弱性から、全体を知る</span><span class="reader-linkcard__sub">弱点を補うのでなく、見つめて全体の形を知るやり方。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/via-vulnerability.html</span></span>
</a>
<a class="reader-linkcard glow-link" href="../reader/psyche-asis.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">心の現状分析手法（私の場合）</span><span class="reader-linkcard__sub">自分や目の前の人の心のいまを見る、五つの見方。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/psyche-asis.html</span></span>
</a>
<a class="reader-linkcard glow-link" href="ai-collab.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">AI協働の進め方：pjdhiro と Claude が、このサイトを書くやり方</span><span class="reader-linkcard__sub">pjdhiro が問い、Claude が調べて答える進め方の全体。判断のずれを評価セットにすること。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/ai-collab/ai-collab.html</span></span>
</a>
</div>

AI協働のやり方を書いたほかのノートは、ガイドのページに並べています。

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="shelf-ai-collab.html?cat=ai-kabeuchi">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">AI協働のやり方の案内</span><span class="reader-linkcard__sub">プロジェクトデザイン論のサイトを作るプロジェクトで、AI とどう協働してきたかを書いたノートの一覧。カテゴリで絞り、語で探し、並べ替えられます。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/ai-collab/shelf-ai-collab.html?cat=ai-kabeuchi</span></span>
</a>
</div>
