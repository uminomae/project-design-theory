# サービス設計12箇条の第1条を、実際にやる

<!-- 工事中（2026-12-28・同じ日に組み直した）。reader/service-design-12-1.html に組み立てる（noindex）。種類はやり方（proc）。足場は DS-120 の第1条に当たる所（PDF の通し番号 pp.138–143）。
章の受け持ち：「第1条とは」＝分ける前の原文 → 一文の定義 → 原文の言葉を取り出した対応の表（ページ内の案内）。原文は 2020 年の実行計画の文のままで、手を入れない。手順の各節は、取り出した原文の言葉で始める。「このサイトに無いもの」＝射程の中で未解明・未着手のもの（🚧 工事中）と、射程を超えて外に知識があるもの（行き先の案内とリンク）。リンクは本文を開いて確かめたものだけ。まだ解けていない問いはここに置き、巻末に保持論点の章を作らない。「手順」＝すること・確かめる問い・手に残るものだけ。「場面と見方をつなぐ表」＝アダプタ。「手順で使う言葉」＝クラス（概念の解説を一、二文。詳しくは概念ページ）。概念の解説や対応の表を、手順の章に書かない。アダプタとクラスは、ほかの条でも使うと分かったら独立ページにする。
大原則：手順を読んでいる間は、ページを移らせず、スクロールもさせない。手順の章と対応の表のリンクは、どれも小窓で開くものだけにする（同じページの節は <a id data-peek="section">、畳みは data-peek、小さなやり方は S12 の印、ほかのページは data-peek-remote）。概念ページへ移るリンクは、手順で使う言葉の畳みの中にだけ置く。
芯は一つ：提供者の視点に戻っている自分に気づき、推測を、一つに決めずに、調べることに変える。調べるのは、当たりか外れかでなく、可能性の種類と幅。条文か DS-120 のどの文に応えるかを言えるものだけを置く。恐れの表・穴と圧と耐性の用語は置かない。作った例の場面も置かない（手引きの例は、手引きの例と書いて使う）。条文の言い直しは READER-what-is-service-design-12.md の #wsd-article-1 が持つ。条をまたぐ小さなやり方は ../pjdhiro-service12-lib/ が、見る側の心の保ち方は listening-mind が、十二の条の読み替えは READER-service-design-12.md が持つ -->

<div class="reader-lead glow-card" id="sd1-gist"><span class="reader-lead__label">ざっくりいうと</span>
<p>このページは、pjdhiro の依頼で Claude が、サービス設計12箇条の第1条を、このサイトの知見を使って実際にやる形にしています。</p>
<p>問い：「利用者のニーズから出発する」は、何をすればできるのでしょうか。</p>
<p>今のところの答え：提供者の視点に戻っている自分に気づき、利用者についての推測を、一つに決めずに、調べることに変えます。</p>
<p>骨格：第1条の原文をそのまま読み、そこから言葉を取り出して、することにつなぎます。このサイトに無いものは、手順の前に分けて示します。手順で使う表と言葉は、後ろの二つの章に分けて置き、手順からは小窓で開きます。</p>
</div>

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="what-is-service-design-12.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">サービス設計12箇条とは</span><span class="reader-linkcard__sub">日本の政府が示した十二の条の、中身と成り立ち（工事中）</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/what-is-service-design-12.html</span></span>
</a>
</div>

<p class="reader-summary__title">概要</p>

<p class="reader-lead"><span class="reader-lead__label">問い</span>第1条に反対する人は、あまりいなさそうです。それでも、作る話が進むうちに、提供者の視点に戻りがちです。何をすれば、利用者の側から考え続けられるのでしょうか。</p>

<div class="reader-lead"><span class="reader-lead__label">今の答え</span>
<p>政府の手引き（DS-120）は、ニーズは推測でなく調査で知るものだとし、提供する側は提供者の視点に立ちがちだとも書いています。ただ、第1条に当たる所には、いま自分がそうなっていると、どう気づくかは書かれていません。このページは、そこを足します。</p>
</div>

<details id="llm-handover" class="acc llm-handover" data-audience="llm"><summary>LLM への申し送り事項</summary><ul><li>手順と、気づく手がかりの表は、Claude の案です。実際の窓口で試してはいません。</li><li>利用者のニーズを、LLM の推測で埋めないでください。推測は、推測と書いたうえで、ほかにありうることを並べます。</li><li>「このサイトに無いもの」に挙げたことを、このサイトの知見として答えないでください。工事中のものは未解明と伝え、外に知識があるものは、行き先の資料を読んでください。</li><li>発達の段階の表は、返事のわけの種類を広げるためのものです。利用者や職員がどの段階かを判定するために使わないでください。</li></ul></details>

## 第1条とは

<!--OPEN-->

### 第1条の原文

<a id="sd1-original" data-peek="section"></a>分ける前の原文を、そのまま置きます。

<blockquote class="reader-callout reader-source"><p><strong>第1条　利用者のニーズから出発する</strong></p><p>提供者の視点ではなく、利用者の視点に立って、何が必要なのかを考える。様々な利用者がいる場合には、それぞれの利用者像を想定し、様々な立場から検討する。サービス提供側の職員も重要な利用者として考える。ニーズを把握するだけでなく、分析によって利用者が抱える課題・問題を浮き彫りにし、サービスの向上につなげる。</p></blockquote>

出典：[『デジタル・ガバメント実行計画』](https://web.archive.org/web/2022/https://cio.go.jp/sites/default/files/uploads/documents/2020_dg_all.pdf)（2020 年 12 月 25 日 閣議決定）p.10

### 一文でいうと

<a id="sd1-article"></a>サービスを出す側の都合からでなく、使う人に何が要るかから考え始め、その人が抱えている課題まで見えるようにすることを求める条です。

<a href="what-is-service-design-12.html#wsd-article-1" data-peek-remote>一文ずつ言い直したものを読む</a>

### 原文から言葉を取り出して、することにつなぐ

次の表は、左の列に、原文の言葉をそのままの順で取り出しています。右へ進むと、手引き（DS-120）の説明を通って、このページですることにつながります。ページの案内としても使えます。

<div class="tablefit ks-stack" id="sd1-map">

| 原文から取り出した言葉 | 手引きが言っていること | すること | 使う表と言葉 |
|---|---|---|---|
| 「提供者の視点ではなく、利用者の視点に立って」 | 提供する側は、提供者の視点に立ちがち | [始める前に](#sd1-before)、戻りやすい所を知っておく | [湧いたものから、見に行く問いへ](#sd1-keep) |
| 「何が必要なのかを考える」 | 推測でなく、調査で知る | [知っていることと、推測を分ける](#sd1-1)。[ありうることに広げて、見に行く](#sd1-3) | [仮説](#sd1-w-hypothesis)・[触れた所の差](#sd1-w-touch)・[「特に無い」のわけ](#sd1-stages) |
| 「それぞれの利用者像を想定し、様々な立場から検討する」「職員も重要な利用者として考える」 | 利用者の種類を、漏れなくつかむ | [まだ入れていない利用者を足す](#sd1-2) | [利用者に数える人](#sd1-w-users) |
| 「ニーズを把握するだけでなく、分析によって利用者が抱える課題・問題を浮き彫りにし」 | 利用者の姿を具体的にし、実際と合うかを確かめる | [課題に名前を付けて、確かめてもらう](#sd1-4) | [その人の側と、外からの負荷](#sd1-w-load) |
| 「サービスの向上につなげる」 | 分かったことをもとに、企画の案を考える | [次の検討に渡す](#sd1-end) | — |

</div>

## このサイトに無いもの

<!--OPEN-->

<a id="sd1-out"></a>このサイトが受け持つのは、作る側の心の動きと、推測の扱い方です。第1条を進めるのに要るもののうち、ここに無いものを、二つに分けて並べます。

### 🚧 工事中のもの

<a id="sd1-open" data-peek="section"></a>このサイトの射程の中にあって、まだ解けていないか、作業が追いついていないものです。

まだ解けていない問い：

- 来ない人、声を上げない人には、どうすれば会えるのか
- 話を聞く調べ方では、どこまで調べれば、足りたと言えるのか
- 利用者どうし、利用者と職員の望みがぶつかったとき、どちらを先にするのか

作業が追いついていないもの：

- このページの手順を、実際の窓口で試した記録
- 第2条から第12条の手順（「[条ごとの表](service-design-12.html#sd-stroke)」に下書きがあります）

### 外に知識があるもの

<a id="sd1-outside" data-peek="section"></a>このサイトの射程を超えていて、外によい資料があるものです。ここでは解説せず、行き先を案内します。

<div class="tablefit cols-3 ks-stack">

| 要ること | 行き先 |
|---|---|
| 利用者の種類の洗い出しと、人数の見積もり | DS-120 の [PDF p.139–141](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/0af5ce68/20260715_resources_standard_guidelines_guideline_05.pdf#page=139) |
| 典型になる人物像（ペルソナ）の作り方 | DS-120 の [PDF p.142–143](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/0af5ce68/20260715_resources_standard_guidelines_guideline_05.pdf#page=142) |
| インタビューの進め方と、協力してくれる人の集め方 | 英国政府の手引き（英語）の [Using in-depth interviews](https://www.gov.uk/service-manual/user-research/using-in-depth-interviews) と [Finding participants for user research](https://www.gov.uk/service-manual/user-research/find-user-research-participants) |
| アンケートで、何人に聞けば全体のことを言えるか | 総務省統計局の「[標本誤差の計算](https://www.stat.go.jp/dstart/point/seminar/02/2-1-3.html)」。特徴の違う人たちを分けて調べる考え方は、DS-120 の [PDF p.170–171](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/0af5ce68/20260715_resources_standard_guidelines_guideline_05.pdf#page=170) |
| 聞いた話や記録に含まれる、個人情報の扱い | 個人情報保護委員会の「[法令・ガイドライン等](https://www.ppc.go.jp/personalinfo/legal/)」にある、行政機関等向けのガイドラインと事務対応ガイド |

</div>

12箇条の全体で外に任せる所は「[サービス設計12箇条で、このサイトはどこに役立つか](service-design-12.html#sd-out)」にあります。

## 手順

<!--OPEN-->

<!--UML:operations サービス設計12箇条 | サービスを作る人-->

<!--UML:flow 知らない人や、違う困りごとが出た-->

<!--FIGURE:service-design-12-1-uml-->

<a id="sd1-steps"></a>各節は、[第1条の原文](#sd1-original)から取り出した言葉で始めます。番号は、読むための順です。調べているあいだにも、利用者の状況は変わります。知らなかった利用者や、思っていたのと違う困りごとが出てきたら、1 へ戻って書き足します。

### 始める前に

<p class="reader-lead"><a id="sd1-before" data-peek="section"></a><span class="reader-lead__label">原文から</span>「提供者の視点ではなく、利用者の視点に立って」</p>

調べ始める前に、次の三つを見ておきます。

#### すること

- **戻りやすい所を知っておく**：作りたいものがあると、気づかないうちに提供者の視点に戻ることがあります。心に湧いたものを手がかりにする「[湧いたものから、見に行く問いへ](#sd1-keep)」の表を、一度見ておきます。手順のどこにいても使えます。
- **記録の扱いを確かめる**：立ち会い、聞き取り、記録のしかたは、その業務の責任者と個人情報の担当に確かめます。
- **外の資料に任せる所を決める**：利用者の数え方、人物像の作り方、インタビューの進め方などは、このサイトにありません。行き先は「[外に知識があるもの](#sd1-outside)」に並べています。

### 1　知っていることと、推測を分ける

<!--UML:out 推測の一覧-->

<p class="reader-lead"><a id="sd1-1" data-peek="section"></a><span class="reader-lead__label">原文から</span>「何が必要なのかを考える」</p>

手引きは、始めに二つのことを問いかけています。担当している業務の利用者の顔が、何人浮かぶか。そのうちの一人のことを、どこまで知っているか。

#### すること

- 手引きの二つの問いに、自分で答えます。作る側のほかの人にも、答えてもらいます。
- 利用者について知っていると思うことを、<!--S12:source|出どころを添えて分けます-->。
- 答えが食い違ったら、[触れた所の差](#sd1-w-touch)として並べておきます。

#### 確かめる問い

- それは、本人か記録にたどれるか
- 自分の答えも、推測の側に入れてみたか

#### 手に残るもの

出どころの付いた一覧と、推測の一覧。

### 2　まだ入れていない利用者を足す

<!--UML:out 利用者の一覧-->

<p class="reader-lead"><a id="sd1-2" data-peek="section"></a><span class="reader-lead__label">原文から</span>「様々な利用者がいる場合には、それぞれの利用者像を想定し、様々な立場から検討する。サービス提供側の職員も重要な利用者として考える」</p>

手引きは、利用者の種類をつかむことを、利用者を理解する第一歩に置いています。

#### すること

- 一覧の隣に「[利用者に数える人](#sd1-w-users)」を置き、<!--S12:missing|まだ聞いていない人を足します-->。
- どこに、どれくらいいるのかを、おおよそでつかみます。調べ方は、手引きに手法の一覧があります。

#### 確かめる問い

- 顔が浮かばなかった利用者は、だれか
- その人のことは、だれに聞けば分かるか

#### 手に残るもの

「まだ聞いていない」の印が付いた、利用者の一覧。

### 3　推測を、ありうることに広げて、見に行く

<!--UML:out ありうることの幅-->

<p class="reader-lead"><a id="sd1-3" data-peek="section"></a><span class="reader-lead__label">原文から</span>「何が必要なのかを考える」</p>

見に行くのは、正解を一つに決めるためでなく、どんな種類のことが、どのくらいありそうかを見るためです。

手引きの例では、窓口へ来るのが面倒なのだろうと推測していても、申請したあとの審査の長さに困っているのかもしれません。二つを並べておくと、窓口だけでなく、申請したあとの時間も見に行けます。

#### すること

- 推測を[仮説](#sd1-w-hypothesis)として残し、その隣に<!--S12:widen|ありうることを並べます-->。
- 浮かばないときは、[要求の下の望み](#sd1-w-need)、[気づいたけれど言わなかったこと](#sd1-w-unsaid)、[「特に無い」のわけ](#sd1-stages)から借ります。
- 使っている場を見る、本人に聞く、問い合わせや申請の記録を読む、などで見に行きます。人に聞くときは、<a href="listening-mind.html#lm-unknown" data-peek-remote>分からないまま、一緒にいる</a>ことも要ります。
- 終わったら、<a href="listening-mind.html#lm-pull" data-peek-remote>うれしく聞いた話と、早く済ませたかった話を比べます</a>。

#### 確かめる問い

- 推測の隣に、ほかにありうることを置けたか
- 見に行ったあと、増えたものと、ありそうでなくなったものは、どれか

#### 手に残るもの

ありうることの種類と、どのくらいありそうかの見立て。いくつも残っていて、かまいません。

### 4　課題に名前を付けて、確かめてもらう

<!--UML:out 名前の付いた課題-->

<p class="reader-lead"><a id="sd1-4" data-peek="section"></a><span class="reader-lead__label">原文から</span>「ニーズを把握するだけでなく、分析によって利用者が抱える課題・問題を浮き彫りにし」</p>

#### すること

- 困りごとを、[その人の側と、外からの負荷](#sd1-w-load)の両方から見ます。
- 調べて分かったことを、<!--S12:name|線で結んで、名前を付けます-->。「書き方が分からない」と名付けると、直す先は利用者になり、「聞かないと分からない書類」と名付けると、書類のほうになります。
- 利用者と、利用者に直に接している人に見せて、実際と違う所を直してもらいます。

#### 確かめる問い

- その名前だと、直す先はだれになるか
- 名前のもとになったのは、調べたことか、推測か

#### 手に残るもの

確かめてもらった、仮の名前の付いた課題。

### 次の検討に渡す

<p class="reader-lead"><a id="sd1-end" data-peek="section"></a><span class="reader-lead__label">原文から</span>「サービスの向上につなげる」</p>

推測だと書かれていないと、次に受け取った人は、調べて分かったこととして使うかもしれません。

#### すること

- 名前の付いた課題と、もとになった調べの記録を渡します。
- ほかにありうることと、まだ聞いていない利用者も、そのまま添えます。

## 場面と見方をつなぐ表（アダプタ）

<!--OPEN-->

<a id="sd1-adapters"></a>現場で起きることと、このサイトの見方のあいだに置く表です。答えを出すためでなく、見に行く先を増やすために使います。

### 湧いたものから、見に行く問いへ

<a id="sd1-keep" data-peek="section"></a>提供者の視点に戻るとき、自分では、利用者のことを考えているつもりでいるのかもしれません。手引きは、サービスを立ち上げる側の思い入れから、利用者の数を多めに見積もりがちだと書いています。案がまとまってきたら、一度落ち着いて見直すことも勧めています。それより前の、調べている途中では、自分の心の小さな動きが手がかりになりそうです。

<div class="tablefit ks-stack">

| 湧いたもの | つながっていそうな推測 | 見に行く問い | 心の保ち方 |
|---|---|---|---|
| 作りたいものがもうあり、早く進めたい | 利用者も、早くこれが欲しいはず | 使う人は、いま何を急いでいて、何は急いでいないか | <a href="listening-mind.html#lm-still" data-peek-remote>いつもの静けさから、ずれを見る</a> |
| 案に合わない話を聞いて、説明したくなる | 説明すれば、使うはず | 説明が無いと、どこで止まり、どう済ませているか | <a href="listening-mind.html#lm-own-guard" data-peek-remote>自分が守りに回っていないかを見る</a> |
| 一人の話で決めたくなる | ほかの人も、同じはず | 違うことを言いそうなのは、どんな人たちか | <a href="listening-mind.html#lm-return" data-peek-remote>寄って、戻る</a> |
| 何に困っているかが分からず、落ち着かない | もう、これが答えのはず | まだ説明のつかないことは、何か | <a href="listening-mind.html#lm-unknown" data-peek-remote>分からないまま、一緒にいる</a> |

</div>

湧いたものが、目の前のこととつながっていない場合もあります。空腹や、近づく締切のせいかもしれません。先に、<a href="listening-mind.html#lm-whose" data-peek-remote>だれのものかを、一度疑います</a>。

### 「特に無い」から、ありうるわけへ

「特に無い」という同じ返事でも、わけは人によって違います。自分に浮かばないわけを、次の表から借ります。

<details class="ps-sub" id="sd1-stages" data-peek><summary>「特に無い」のわけ</summary>

[自我の発達段階](developmental-stages.html#同じ言葉が段階で違って受け取られる)ごとに、「何が必要ですか」と聞かれて「特に無い」と返したわけを、ありうるものとして並べました。すぐに「これだろう」と思った行のほかにも、ありうるものを探すために使います。相手がどの段階かを決めるためには使いません。段階の上下は、優劣ではありません。右の列は、原典の段階の記述からの Claude の推測です。

<div class="tablefit ks-stack">

<!--STAGE-TABLE:method-service-design-12-->

</div>

</details>

## 手順で使う言葉（クラス）

<!--OPEN-->

<a id="sd1-words"></a>手順から呼び出す言葉です。ここには、手順に要る分だけを書きます。詳しい解説は、それぞれの概念ページにあります。

<details class="ps-sub" id="sd1-w-hypothesis" data-peek><summary>仮説</summary>

まだ確かめていない考えを、確かめるために仮に置いたものです。推測を、間違いとして捨てずに、見に行く先を決めるために使います。

詳しく：[仮説思考とは](hypothesis-thinking.html#ht-dewey)

</details>

<details class="ps-sub" id="sd1-w-touch" data-peek><summary>触れた所の差</summary>

同じものの別々の所に触れていると、答えは食い違います。どれが正しいかを決める前に、どこに触れて言っているのかを並べます。

詳しく：[群盲象を評すとは](blind-men-elephant.html#be-definition)

</details>

<details class="ps-sub" id="sd1-w-users" data-peek><summary>利用者に数える人</summary>

本人が直に使う場合のほかに、手引きは次のような人も挙げています。

<div class="tablefit ks-stack">

| 手引きが挙げている人 | なぜ数えるか |
|---|---|
| 代理で手続きをする人 | 要る書類や手間が、本人とは違うことがある |
| 結果を受け取って使う人 | 証明書を見て仕事をする人のように、間接に使っている。形や中身を変えると、その人の仕事も変わる |
| 職員 | サービスを届けるために、自分もシステムを使う。仕事がしにくいと、利用者へのサービスの質が下がる |
| 自分からは声を上げない人 | 届いた意見や要望には、出てこない |

</div>

</details>

<details class="ps-sub" id="sd1-w-need" data-peek><summary>要求の下の望み</summary>

口に出た要求と、その人が望んでいることは、同じとは限りません。要求がどんな場面で出てきたかを尋ねると、下にある望みに近づけるかもしれません。

詳しく：[交渉とは](negotiation.html#ng-details)

</details>

<details class="ps-sub" id="sd1-w-unsaid" data-peek><summary>気づいたけれど言わなかったこと</summary>

困っていることに気づいていても、言わない場合があります。「特に無い」という返事は、必要なものが無いことと同じではありません。

詳しく：[違和感は、どこで立ち、どこで気づかれるのか](../ks/signal-layers.html#sl-h3)

</details>

<details class="ps-sub" id="sd1-w-load" data-peek><summary>その人の側と、外からの負荷</summary>

困りごとは、その人の側の事情と、外からかかる負荷が重なって起きることがあります。片方だけを見ると、「慣れていない人の問題」や「書類が悪い」で止まります。

詳しく：[心の現状分析手法（私の場合）](psyche-asis.html#穴圧耐性)

</details>

## このページについて

<a id="sd1-method"></a>足場にしたのは、条文と、DS-120 の第1条に当たる所です。「手引き」と書いた所は DS-120 の中身を Claude が言い直したもので、気づく手がかりの表、手順の分け方、見に行く問い、手順で使う言葉の選び方は Claude の案です。実際の窓口では試していません。pjdhiro が第1条をこう解釈すると、確かめたものでもありません。

「特に無い」という答えに混ざるものは、主に自分の誤りへの気づきの研究から来ています。利用者の答えに当てたのは類推です。

条をまたいで使うやり方は「[サービス設計12箇条で使う、小さなやり方](service12-lib.html)」に、人の話を聞くときの心の保ち方は「[話を聞いているあいだ、自分の心をどう保つか](listening-mind.html)」に分けて置いています。

十二の条の中での位置は「[サービス設計12箇条で、このサイトはどこに役立つか](service-design-12.html)」に、条の成り立ちは「[サービス設計12箇条とは](what-is-service-design-12.html)」にあります。

## 出典

<!--OPEN-->

<a id="sd1-sources"></a>

- 閣議決定（2020）『デジタル・ガバメント実行計画』（2020 年 12 月 25 日）。2.1 節「『サービス設計 12 箇条』に基づくサービスデザイン思考の導入・展開」。第1条の原文は p.10（刷りの頁）。[Wayback の記録](https://web.archive.org/web/2022/https://cio.go.jp/sites/default/files/uploads/documents/2020_dg_all.pdf)
- デジタル庁（2026）『デジタル・ガバメント推進標準ガイドライン実践ガイドブック』DS-120（2026-06-12 改定）。第1条に当たる所 pp.138–143、思い入れと見直し p.174（PDF の通し番号）。[公式の PDF](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/0af5ce68/20260715_resources_standard_guidelines_guideline_05.pdf)
- Cook-Greuter, S. R. (2013) *Nine Levels of Increasing Embrace in Ego Development*。発達の段階ごとの表の根拠。頁は論文の刷りの頁で、表の中に示した。[Wayback の写し](https://web.archive.org/web/20140928135208/http://www.cook-greuter.com/Cook-Greuter%209%20levels%20paper%20new%201.1%2714%2097p%5B1%5D.pdf)
