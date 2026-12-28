# サービス設計12箇条の第1条を、実際にやる

<!-- 工事中（2026-12-28・同じ日に組み直した）。reader/service-design-12-1.html に組み立てる（noindex）。種類はやり方（proc）。足場は DS-120 の第1条に当たる所（PDF の通し番号 pp.138–143）。
章の受け持ち：「第1条とは」＝分ける前の原文 → 原文の言葉を取り出した対応の表。表があるので、一文の定義は置かない（ページ内の案内）。原文は 2020 年の実行計画の文のままで、手を入れない。手順の各節は、取り出した原文の言葉で始める。「このサイトに無いもの」＝射程の中で未解明・未着手のもの（🚧 工事中）と、射程を超えて外に知識があるもの（行き先の案内とリンク）。閉じた章にし、節に分けて短い箇条だけにする。リンクは本文を開いて確かめたものだけ。まだ解けていない問いはここに置き、巻末に保持論点の章を作らない。「手順」＝することの流れと、手に残るものだけ。一行に、することを一つと、やり方を開くリンク。行のリンクは、どれもやり方（することの箇条）を開く。概念の説明へは送らない。やり方は、もとの概念ページの章「やり方」に置き（正本は ../pjdhiro-howto-lib/）、どの概念にも置けないものだけを ../pjdhiro-service12-lib/ に作る。「手順の解説」＝わけ・手引きの例・確かめる問い（番号ごとの畳み）。「場面と見方をつなぐ表」＝アダプタ。「手引きにある問いと一覧」＝DS-120 の問い、利用者に数える人の表、見に行く先（行き方の外の資料もここに一か所）。対応の表の「使うやり方」には、手順で呼ぶやり方を全部載せる。会っている間のやり方は、手順 4 の「話を聞くあいだ」に置く。手順の行には、前の手順で手に残ったものの名を入れる。小窓の図表は、やり方の箇条そのものを目で見せるときだけ付ける。概念の解説や対応の表を、手順の章に書かない。アダプタは、ほかの条でも使うと分かったら独立ページにする。
大原則：手順を読んでいる間は、ページを移らせず、スクロールもさせない。手順の章と対応の表のリンクは、どれも小窓で開くものだけにする（同じページの節は <a id data-peek="section">、畳みは data-peek、小さなやり方は S12 の印、ほかのページは data-peek-remote）。概念ページへ移るリンクは、手順の章に置かない。
芯は一つ：提供者の視点に立っている自分に気づき、推測を、一つに決めずに、調べることに変える。調べるのは、当たりか外れかでなく、可能性の種類と幅。条文か DS-120 のどの文に応えるかを言えるものだけを置く。恐れの表・穴と圧と耐性の用語は、地の文に置かない。作った例の場面も置かない（手引きの例は、手引きの例と書いて使う）。条文の言い直しは READER-what-is-service-design-12.md の #wsd-article-1 が持つ。条をまたぐ小さなやり方は ../pjdhiro-service12-lib/ が、見る側の心の保ち方は listening-mind が、十二の条の読み替えは READER-service-design-12.md が持つ -->

<div class="reader-lead glow-card" id="sd1-gist"><span class="reader-lead__label">ざっくりいうと</span>
<p>このページは、pjdhiro の依頼で Claude が、サービス設計12箇条の第1条を、このサイトの知見を使って実際にやる形にしています。</p>
<p>問い：「利用者のニーズから出発する」は、何をすればできるのでしょうか。</p>
<p>今のところの答え：提供者の視点に立っている自分に気づき、利用者の側に立ってみます。そこで見えた推測を、一つに決めずに、調べることに変えます。</p>
<p>骨格：第1条の原文から言葉を取り出し、<a href="#sd1-steps">五つの手順</a>につなぎます。手順を押すと、やり方が小窓で開きます。</p>
</div>

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="what-is-service-design-12.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">サービス設計12箇条とは</span><span class="reader-linkcard__sub">日本の政府が示した十二の条の、中身と成り立ち（工事中）</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/what-is-service-design-12.html</span></span>
</a>
</div>

<p class="reader-summary__title">概要</p>

<p class="reader-lead"><span class="reader-lead__label">問い</span>第1条に反対する人は、あまりいなさそうです。それでも、作る話が進むうちに、提供者の視点に立ちがちです。何をすれば、利用者の側から考え続けられるのでしょうか。</p>

<div class="reader-lead"><span class="reader-lead__label">今の答え</span>
<p>政府の手引き（DS-120）は、ニーズは推測でなく調査で知るものだとしています。二つの問いを出して、利用者のことを意外と知らない、と気づかせてもいます。このページは、そこに、自分の気持ちから気づく道を足します。気づいたら利用者の側に立ってみて、見えたことも推測として、調べに行きます。</p>
</div>

<details id="llm-handover" class="acc llm-handover" data-audience="llm"><summary>LLM への申し送り事項</summary><ul><li>手順の分け方と、どの手順でどのページを開くかは、Claude の案です。実際の窓口で試してはいません。</li><li>利用者のニーズを、LLM の推測で埋めないでください。推測は、推測と書いたうえで、ほかにありうることを並べます。</li><li>「このサイトに無いもの」に挙げたことを、このサイトの知見として答えないでください。工事中のものは未解明と伝え、外に知識があるものは、行き先の資料を読んでください。</li><li>発達の段階の表は、返事のわけの種類を広げるためのものです。利用者や職員がどの段階かを判定するために使わないでください。</li></ul></details>

## 第1条とは

<!--OPEN-->

### 第1条の原文

<a id="sd1-original" data-peek="section"></a>政府の実行計画に書かれている文です。

<blockquote class="reader-callout reader-source"><p><strong>第1条　利用者のニーズから出発する</strong></p><p>提供者の視点ではなく、利用者の視点に立って、何が必要なのかを考える。様々な利用者がいる場合には、それぞれの利用者像を想定し、様々な立場から検討する。サービス提供側の職員も重要な利用者として考える。ニーズを把握するだけでなく、分析によって利用者が抱える課題・問題を浮き彫りにし、サービスの向上につなげる。</p></blockquote>

出典：[『デジタル・ガバメント実行計画』](https://web.archive.org/web/2022/https://cio.go.jp/sites/default/files/uploads/documents/2020_dg_all.pdf)（2020 年 12 月 25 日 閣議決定）p.10

### 原文から言葉を取り出して、することにつなぐ

左の列が原文の言葉で、右へ進むと、手引き（DS-120）の説明を通って、このページですることにつながります。

<div class="tablefit ks-stack" id="sd1-map">

| 原文から取り出した言葉 | 手引きが言っていること | すること | 使うやり方 |
|---|---|---|---|
| 「提供者の視点ではなく、利用者の視点に立って」 | 提供する側は、提供者の視点に立ちがち | [1　自分の側に気づき、利用者の側に立つ](#sd1-1) | <!--HOWTO:shikan.notice--><br><!--HOWTO:metacognition.name--><br><!--S12:guess--><br><!--HOWTO:empathy.imagine|利用者の場面に、身を置いて想像する--> |
| 「何が必要なのかを考える」 | 推測でなく、調査で知る | [2　知っていることと、推測を分ける](#sd1-2) | [手引きの二つの問い](#sd1-w-face)<br><!--S12:source--><br><!--HOWTO:blind-men-elephant.lineup--> |
| 「それぞれの利用者像を想定し、様々な立場から検討する」「職員も重要な利用者として考える」 | 利用者の種類を、漏れなくつかむ | [3　まだ入れていない利用者を足す](#sd1-3) | [利用者に数える人](#sd1-w-users)<br>[見に行く先と、調べ方の資料](#sd1-w-go)<br><!--S12:missing--> |
| もう一度「何が必要なのかを考える」 | 現場、本人、記録を調べると、推測とは違う困りごとが見えることがある | [4　推測を、ありうることに広げて、見に行く](#sd1-4) | <!--HOWTO:hypothesis-thinking.place--><br><!--S12:widen--><br>[見に行く先と、調べ方の資料](#sd1-w-go)<br><!--HOWTO:negotiation.under--><br><!--HOWTO:self-other-boundary.whose--><br>[「特に無い」のわけ](#sd1-stages)<br><a href="listening-mind.html#lm-ease" data-peek-remote>守らなくてよい所をつくる</a><br><!--HOWTO:holding.unknown--><br><a href="listening-mind.html#lm-pull" data-peek-remote>うれしく聞いた話と、早く済ませたかった話を比べる</a><br><!--S12:revise--> |
| 「ニーズを把握するだけでなく、分析によって利用者が抱える課題・問題を浮き彫りにし」 | 利用者の姿を具体的にし、実際と合うかを確かめる | [5　課題に名前を付けて、確かめてもらう](#sd1-5) | <!--S12:name--><br><!--S12:whom--> |
| 「サービスの向上につなげる」 | 分かったことをもとに、企画の案を考える | [企画の案を考える検討に渡す](#sd1-end) | — |

</div>

## このサイトに無いもの

### 🚧 まだ解けていない問い

<a id="sd1-open" data-peek="section"></a>

- 来ない人、声を上げない人に、どう会うか
- どこまで調べれば、足りたと言えるか
- 望みがぶつかったとき、どちらを先にするか

### 🚧 作業が追いついていないもの

- 実際の窓口で試した記録
- 第2条から第12条の手順。第1条が終わってから取りかかります（[下書き](service-design-12.html#sd-stroke)）

### 外の資料に任せるもの

<a id="sd1-outside" data-peek="section"></a>

- 利用者の種類と人数：DS-120 [PDF p.139–141](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/0af5ce68/20260715_resources_standard_guidelines_guideline_05.pdf#page=139)
- 人物像（ペルソナ）の作り方：DS-120 [PDF p.142–143](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/0af5ce68/20260715_resources_standard_guidelines_guideline_05.pdf#page=142)
- インタビューとアンケートの進め方：[見に行く先と、調べ方の資料](#sd1-w-go)にまとめた、英国政府や総務省統計局の資料
- 個人情報：個人情報保護委員会「[法令・ガイドライン等](https://www.ppc.go.jp/personalinfo/legal/)」

## 手順

<!--OPEN-->

<!--UML:operations サービス設計12箇条 | サービスを作る人-->

<!--UML:flow 違うと言われた、知らない人が出た-->

<!--FIGURE:service-design-12-1-uml-->

<a id="sd1-steps"></a>押すと、やり方が小窓で開きます。5 で確かめてもらって、違うと言われた所や、知らなかった利用者が出たら、1 へ戻って見直します。出なければ、企画の案を考える検討に渡します。

### 1　自分の側に気づき、利用者の側に立つ

<!--UML:out 二つの側からの推測-->

<p class="reader-lead"><a id="sd1-1" data-peek="section"></a><span class="reader-lead__label">原文から</span>「提供者の視点ではなく、利用者の視点に立って」</p>

<p class="reader-lead"><span class="reader-lead__label">いつ</span>案を話し合う前。それから、早く進めたい、説明したい、もう分かった、と感じたとき。</p>

#### すること

1. <!--HOWTO:shikan.notice-->
2. <!--HOWTO:metacognition.name-->
3. <!--S12:guess-->
4. <!--HOWTO:empathy.imagine|利用者の場面に、身を置いて想像する-->

#### 手に残るもの

自分の気持ちとつながっていそうな推測と、利用者の側に立って見えた景色。景色も、調べるまでは推測です。

[1 の解説](#sd1-x1)

### 2　知っていることと、推測を分ける

<!--UML:out 推測の一覧-->

<p class="reader-lead"><a id="sd1-2" data-peek="section"></a><span class="reader-lead__label">原文から</span>「何が必要なのかを考える」</p>

#### すること

1. [手引きの二つの問いに答える](#sd1-w-face)
2. <!--S12:source|1 の推測も入れて、出どころを添えて分ける-->
3. <!--HOWTO:blind-men-elephant.lineup|作る人どうしで答えが食い違ったら、並べる-->

#### 手に残るもの

出どころの付いた一覧と、推測の一覧。

[2 の解説](#sd1-x2)

### 3　まだ入れていない利用者を足す

<!--UML:out 利用者の一覧-->

<p class="reader-lead"><a id="sd1-3" data-peek="section"></a><span class="reader-lead__label">原文から</span>「様々な利用者がいる場合には、それぞれの利用者像を想定し、様々な立場から検討する。サービス提供側の職員も重要な利用者として考える」</p>

#### すること

1. [手引きが挙げている人と、見比べる](#sd1-w-users)
2. [手元のマニュアルや記録から、洗い出す](#sd1-w-go)（現場へは 4 で行きます）
3. <!--S12:missing|足した人に「まだ聞いていない」と書き、だれに聞けば分かるかを添える-->

#### 手に残るもの

「まだ聞いていない」の印が付いた、利用者の一覧。

[3 の解説](#sd1-x3)

### 4　推測を、ありうることに広げて、見に行く

<!--UML:out ありうることの幅-->

<p class="reader-lead"><a id="sd1-4" data-peek="section"></a><span class="reader-lead__label">原文から</span>「何が必要なのかを考える」</p>

#### すること

**行く前**

1. <!--HOWTO:hypothesis-thinking.place|2 の推測から一つ選び、「もし〜なら、何が見えるはずか」を書く-->
2. <!--S12:widen-->

**見に行って、話を聞くあいだ**（行く前に読んでおきます）

1. [3 で印を付けた人も入れて、使っている場、本人、記録を見に行き、見聞きしたことを書き留める](#sd1-w-go)

次の五つは、そうなったときに使います。

- <!--HOWTO:negotiation.under|要求が出たら、その下にある望みを尋ねる-->
- <!--HOWTO:self-other-boundary.whose|ふだんと違う感じが湧いたら、自分のものか、相手のものかを分ける-->
- [「特に無い」と返ってきたら、ありうるわけを表から借りる](#sd1-stages)
- <a href="listening-mind.html#lm-ease" data-peek-remote>相手が身構えたら、守らなくてよい所をつくる</a>
- <!--HOWTO:holding.unknown|何が問題か分からなくなったら、分からないまま置く-->

**戻ったあと**

1. <a href="listening-mind.html#lm-pull" data-peek-remote>うれしく聞いた話と、早く済ませたかった話を比べる</a>
2. <!--S12:revise-->

#### 手に残るもの

見聞きしたことの書き留めと、ありうることの種類、どのくらいありそうかの見立て。ありうることは、いくつも残っていて、かまいません。

[4 の解説](#sd1-x4)

### 5　課題に名前を付けて、確かめてもらう

<!--UML:out 名前の付いた課題-->

<p class="reader-lead"><a id="sd1-5" data-peek="section"></a><span class="reader-lead__label">原文から</span>「ニーズを把握するだけでなく、分析によって利用者が抱える課題・問題を浮き彫りにし」</p>

#### すること

1. <!--S12:name|4 の書き留めをつないで、課題に仮の名前を付ける-->
2. <!--S12:whom-->
3. 利用者と、利用者に直に接している人に見せて、実際と違う所を直してもらう

#### 手に残るもの

確かめてもらった、仮の名前の付いた課題。

[5 の解説](#sd1-x5)

### 企画の案を考える検討に渡す

<p class="reader-lead"><a id="sd1-end" data-peek="section"></a><span class="reader-lead__label">原文から</span>「サービスの向上につなげる」</p>

#### すること

1. 名前の付いた課題と、もとになった調べの記録を渡す
2. ほかにありうることと、まだ聞いていない利用者も、推測だと書いて添える

## 手順の解説

<a id="sd1-explain"></a>手順の番号ごとに、わけ、手引きの例、確かめる問いを置きます。

<details class="ps-sub" id="sd1-x1" data-peek><summary>1 の解説 — なぜ、自分の気持ちから見るのか</summary>

利用者のことを考えているつもりでも、考えているのは、サービスを出す側の自分です。早く進めたい、案を説明したい、という気持ちがあると、自分の都合を、利用者の望みとして見てしまうことがあります。手引きも、サービスを立ち上げる人は、思い入れから、使ってくれる人の数を多めに見積もりがちだと書いています（DS-120 PDF p.141）。

気持ちは、起きていることを見るためのヒントとして使います。気持ちが答えを教えてくれるわけではありません。

気づいたら、利用者の側に立ってみます。手引きは、利用者の立場でサービスを受けることを想像し、ニーズがどこにあるかを考えるよう勧めています（DS-120 PDF p.142）。想像したことは、4 で見に行くまで、推測のまま持っておきます。

</details>

<details class="ps-sub" id="sd1-x2" data-peek><summary>2 の解説 — 知っているつもりを、先に出す</summary>

手引きは、始めに、利用者の顔が何人浮かぶかと、一人のことをどこまで知っているかを問いかけています。作る側の人がそれぞれ答えると、だれが、どこまで知っているかの違いが見えます。

確かめる問い：それは、本人か記録にたどれるか。自分の答えも、推測の側に入れてみたか。

</details>

<details class="ps-sub" id="sd1-x3" data-peek><summary>3 の解説 — 顔が浮かばなかった人</summary>

手引きは、利用者の種類をつかむことを、利用者を理解する第一歩に置いています。

確かめる問い：顔が浮かばなかった利用者は、だれか。その人のことは、だれに聞けば分かるか。

</details>

<details class="ps-sub" id="sd1-x4" data-peek><summary>4 の解説 — 正解を一つに決めるためではない</summary>

見に行くのは、どんな種類のことが、どのくらいありそうかを見るためです。

手引きの例では、窓口へ来るのが面倒なのだろうと推測していても、申請したあとの審査の長さに困っているのかもしれません。二つを並べておくと、窓口だけでなく、申請したあとの時間も見に行けます。

確かめる問い：推測の隣に、ほかにありうることを置けたか。見に行ったあと、増えたものと、ありそうでなくなったものは、どれか。

</details>

<details class="ps-sub" id="sd1-x5" data-peek><summary>5 の解説 — 名前で、直す先が変わる</summary>

Claude が作った例です。「書き方が分からない」と名付けると、直す先は利用者になります。「聞かないと分からない書類」と名付けると、書類のほうになります。

確かめる問い：名前のもとになったのは、調べたことか、推測か。

推測だと書かれていないと、次に受け取った人は、調べて分かったこととして使うかもしれません。渡すときに推測だと書き添えるのは、このためです。

</details>

<details class="ps-sub" id="sd1-norm"><summary>補足 — 一般的な進め方は、手引きのとおりに進むと想定しています</summary>

利用者の種類を洗い出す → 人数をつかむ → 調査でニーズを知る → 人物像にまとめる → 利用者に直に接している人に確かめてもらう（DS-120 [PDF p.138–143](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/0af5ce68/20260715_resources_standard_guidelines_guideline_05.pdf#page=138)）。このページの手順は、その途中で、自分の推測に気づくために使います。

</details>

## 場面と見方をつなぐ表（アダプタ）

<!--OPEN-->

<a id="sd1-adapters"></a>現場で起きることと、このサイトの見方のあいだに置く表です。答えを出すためでなく、見に行く先を増やすために使います。

### 「特に無い」から、ありうるわけへ

「特に無い」という同じ返事でも、わけは人によって違います。気づいていても、言わない場合もあります（「[違和感は、どこで立ち、どこで気づかれるのか](../ks/signal-layers.html#sl-h3)」）。自分に浮かばないわけを、次の表から借ります。

<details class="ps-sub" id="sd1-stages" data-peek><summary>「特に無い」のわけ</summary>

[自我の発達段階](developmental-stages.html#同じ言葉が段階で違って受け取られる)ごとに、「何が必要ですか」と聞かれて「特に無い」と返したわけを、ありうるものとして並べました。すぐに「これだろう」と思った行のほかにも、ありうるものを探すために使います。相手がどの段階かを決めるためには使いません。段階の上下は、優劣ではありません。段階の名前が分からなければ、右の列だけを読めます。右の列は、原典の段階の記述からの Claude の推測です。

<div class="tablefit ks-stack">

<!--STAGE-TABLE:method-service-design-12-->

</div>

</details>

## 手引きにある問いと一覧

<!--OPEN-->

<a id="sd1-words"></a>手引き（DS-120）が挙げている、問い、利用者の種類、見に行く先です。

<details class="ps-sub" id="sd1-w-face" data-peek><summary>手引きの二つの問い</summary>

1. 担当している業務の利用者の顔が、何人浮かぶか
2. そのうちの一人のことを、どこまで知っているか

手引きは、読む人に問いかけています（DS-120 PDF p.138）。このページでは、作る側の人がそれぞれ答えて、比べます。

</details>

<details class="ps-sub" id="sd1-w-users" data-peek><summary>利用者に数える人</summary>

本人が直に使う場合のほかに、手引きは次のような人と、種類の分け方を挙げています（DS-120 PDF p.138–141）。「自分からは声を上げない人」は、手引きがニーズの調べ方の所で触れている人です。

<div class="tablefit ks-stack">

| 手引きが挙げている人と分け方 | なぜ数えるか |
|---|---|
| 代理で手続きをする人 | 要る書類や手間が、本人とは違うことがある |
| 結果を受け取って使う人 | 証明書を見て仕事をする人のように、間接に使っている。形や中身を変えると、その人の仕事も変わる |
| 職員 | サービスを届けるために、自分もシステムを使う。仕事がしにくいと、利用者へのサービスの質が下がる |
| 自分からは声を上げない人 | 届いた意見や要望には、出てこない |
| 個人と、法人 | 手続きの目的や中身、手段が大きく違うことがある |
| 地域、世代、世帯の違い | ニーズの違う集まりがあれば、分けたほうがつかみやすい |

</div>

</details>

<details class="ps-sub" id="sd1-w-go" data-peek><summary>見に行く先と、調べ方の資料</summary>

手引きは、どんな利用者がいるかをつかむ方法として、次のようなものを挙げています（DS-120 PDF p.140）。

- いまのサービスを使っている現場を、観察する
- 業務のマニュアルや手順書を見る
- 業務のデータや、システムの記録を分析する
- 利用者に、インタビューやアンケートをする

人物像を作るために集める情報としては、インタビューやアンケートのほかに、ウェブの検索、公開されている調査のデータ、システムの記録も挙げています（PDF p.142）。

調べ方は、次の資料に任せます。

- インタビュー：英国政府（英語）の[進め方](https://www.gov.uk/service-manual/user-research/using-in-depth-interviews)と[協力者の集め方](https://www.gov.uk/service-manual/user-research/find-user-research-participants)
- アンケートの人数：総務省統計局「[標本誤差の計算](https://www.stat.go.jp/dstart/point/seminar/02/2-1-3.html)」
- アンケートの相手の、偏らない選び方（特徴の違うグループに分けて調べる）：DS-120 [PDF p.170–171](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/0af5ce68/20260715_resources_standard_guidelines_guideline_05.pdf#page=170)

</details>

## このページについて

<a id="sd1-method"></a>足場にしたのは、条文と、DS-120 の第1条に当たる所です。「手引き」と書いた所は DS-120 の中身を Claude が言い直したもので、手順の分け方、確かめる問い、どの手順でどのページを開くかは Claude の案です。実際の窓口では試していません。pjdhiro が第1条をこう解釈すると、確かめたものでもありません。

「特に無い」のわけの表は、発達段階の論文の記述から、Claude が推測したものです。利用者の答えに当てたのは類推です。

条をまたいで使うやり方は「[サービス設計12箇条で使う、小さなやり方](service12-lib.html)」に、人の話を聞くときの心の保ち方は「[話を聞いているあいだ、自分の心をどう保つか](listening-mind.html)」に分けて置いています。

十二の条の中での位置は「[サービス設計12箇条で、このサイトはどこに役立つか](service-design-12.html)」に、条の成り立ちは「[サービス設計12箇条とは](what-is-service-design-12.html)」にあります。

## 出典

<!--OPEN-->

<a id="sd1-sources"></a>

- 閣議決定（2020）『デジタル・ガバメント実行計画』（2020 年 12 月 25 日）。2.1 節「『サービス設計 12 箇条』に基づくサービスデザイン思考の導入・展開」。第1条の原文は p.10（刷りの頁）。[Wayback の記録](https://web.archive.org/web/2022/https://cio.go.jp/sites/default/files/uploads/documents/2020_dg_all.pdf)
- デジタル庁（2026）『デジタル・ガバメント推進標準ガイドライン実践ガイドブック』DS-120（2026-06-12 改定）。第1条に当たる所 pp.138–143（PDF の通し番号）。[公式の PDF](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/0af5ce68/20260715_resources_standard_guidelines_guideline_05.pdf)
- Cook-Greuter, S. R. (2013) *Nine Levels of Increasing Embrace in Ego Development*。発達の段階ごとの表の根拠。頁は論文の刷りの頁で、表の中に示した。[Wayback の写し](https://web.archive.org/web/20140928135208/http://www.cook-greuter.com/Cook-Greuter%209%20levels%20paper%20new%201.1%2714%2097p%5B1%5D.pdf)
