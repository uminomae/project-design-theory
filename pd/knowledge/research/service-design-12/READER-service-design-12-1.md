# サービス設計12箇条の第1条を、実際にやる

<!-- 工事中（2026-12-28・同じ日に組み直した）。reader/service-design-12-1.html に組み立てる（noindex）。種類はやり方（proc）。足場は DS-120 の第1条に当たる所（PDF の通し番号 pp.138–143）。
章の受け持ち：「第1条とは」＝分ける前の原文 → 原文の言葉を取り出した対応の表。表があるので、一文の定義は置かない（ページ内の案内）。原文は 2020 年の実行計画の文のままで、手を入れない。手順の各節は、取り出した原文の言葉で始める。「このサイトに無いもの」＝射程の中で未解明・未着手のもの（🚧 工事中）と、射程を超えて外に知識があるもの（行き先の案内とリンク）。閉じた章にし、節に分けて短い箇条だけにする。リンクは本文を開いて確かめたものだけ。まだ解けていない問いはここに置き、巻末に保持論点の章を作らない。「手順」＝することの流れと、手に残るものだけ。一行に、することを一つと、やり方を開くリンク。やり方がこのサイトにもうあれば、もとのページの当たる節を開き、ここに言い直さない。無ければ作って ../pjdhiro-service12-lib/ に入れて呼ぶ。「手順の解説」＝わけ・手引きの例・確かめる問い（番号ごとの畳み）。「場面と見方をつなぐ表」＝アダプタ。「手順で使う言葉」＝クラス（概念の解説を一、二文。詳しくは概念ページ）。概念の解説や対応の表を、手順の章に書かない。アダプタとクラスは、ほかの条でも使うと分かったら独立ページにする。
大原則：手順を読んでいる間は、ページを移らせず、スクロールもさせない。手順の章と対応の表のリンクは、どれも小窓で開くものだけにする（同じページの節は <a id data-peek="section">、畳みは data-peek、小さなやり方は S12 の印、ほかのページは data-peek-remote）。概念ページへ移るリンクは、手順で使う言葉の畳みの中にだけ置く。
芯は一つ：提供者の視点に立っている自分に気づき、推測を、一つに決めずに、調べることに変える。調べるのは、当たりか外れかでなく、可能性の種類と幅。条文か DS-120 のどの文に応えるかを言えるものだけを置く。恐れの表・穴と圧と耐性の用語は、地の文に置かない。作った例の場面も置かない（手引きの例は、手引きの例と書いて使う）。条文の言い直しは READER-what-is-service-design-12.md の #wsd-article-1 が持つ。条をまたぐ小さなやり方は ../pjdhiro-service12-lib/ が、見る側の心の保ち方は listening-mind が、十二の条の読み替えは READER-service-design-12.md が持つ -->

<div class="reader-lead glow-card" id="sd1-gist"><span class="reader-lead__label">ざっくりいうと</span>
<p>このページは、pjdhiro の依頼で Claude が、サービス設計12箇条の第1条を、このサイトの知見を使って実際にやる形にしています。</p>
<p>問い：「利用者のニーズから出発する」は、何をすればできるのでしょうか。</p>
<p>今のところの答え：提供者の視点に立っている自分に気づき、利用者についての推測を、一つに決めずに、調べることに変えます。</p>
<p>骨格：第1条の原文をそのまま読み、そこから言葉を取り出して、することにつなぎます。手順の章は、することの流れだけにします。解説・表・言葉は後ろの章に分けて置き、手順からは小窓で開きます。</p>
</div>

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="what-is-service-design-12.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">サービス設計12箇条とは</span><span class="reader-linkcard__sub">日本の政府が示した十二の条の、中身と成り立ち（工事中）</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/what-is-service-design-12.html</span></span>
</a>
</div>

<p class="reader-summary__title">概要</p>

<p class="reader-lead"><span class="reader-lead__label">問い</span>第1条に反対する人は、あまりいなさそうです。それでも、作る話が進むうちに、提供者の視点に立ちがちです。何をすれば、利用者の側から考え続けられるのでしょうか。</p>

<div class="reader-lead"><span class="reader-lead__label">今の答え</span>
<p>政府の手引き（DS-120）は、ニーズは推測でなく調査で知るものだとし、提供する側は提供者の視点に立ちがちだとも書いています。ただ、第1条に当たる所には、いま自分がそうなっていると、どう気づくかは書かれていません。このページは、そこを足します。</p>
</div>

<details id="llm-handover" class="acc llm-handover" data-audience="llm"><summary>LLM への申し送り事項</summary><ul><li>手順の分け方と、どの手順でどのページを開くかは、Claude の案です。実際の窓口で試してはいません。</li><li>利用者のニーズを、LLM の推測で埋めないでください。推測は、推測と書いたうえで、ほかにありうることを並べます。</li><li>「このサイトに無いもの」に挙げたことを、このサイトの知見として答えないでください。工事中のものは未解明と伝え、外に知識があるものは、行き先の資料を読んでください。</li><li>発達の段階の表は、返事のわけの種類を広げるためのものです。利用者や職員がどの段階かを判定するために使わないでください。</li></ul></details>

## 第1条とは

<!--OPEN-->

### 第1条の原文

<a id="sd1-original" data-peek="section"></a>分ける前の原文を、そのまま置きます。

<blockquote class="reader-callout reader-source"><p><strong>第1条　利用者のニーズから出発する</strong></p><p>提供者の視点ではなく、利用者の視点に立って、何が必要なのかを考える。様々な利用者がいる場合には、それぞれの利用者像を想定し、様々な立場から検討する。サービス提供側の職員も重要な利用者として考える。ニーズを把握するだけでなく、分析によって利用者が抱える課題・問題を浮き彫りにし、サービスの向上につなげる。</p></blockquote>

出典：[『デジタル・ガバメント実行計画』](https://web.archive.org/web/2022/https://cio.go.jp/sites/default/files/uploads/documents/2020_dg_all.pdf)（2020 年 12 月 25 日 閣議決定）p.10

### 原文から言葉を取り出して、することにつなぐ

次の表は、左の列に、原文の言葉をそのままの順で取り出しています。右へ進むと、手引き（DS-120）の説明を通って、このページですることにつながります。ページの案内としても使えます。

<div class="tablefit ks-stack" id="sd1-map">

| 原文から取り出した言葉 | 手引きが言っていること | すること | 使う表と言葉 |
|---|---|---|---|
| 「提供者の視点ではなく、利用者の視点に立って」 | 提供する側は、提供者の視点に立ちがち | [いま、だれの側から考えているかを見る](#sd1-1) | <a href="psyche-asis.html#pa-gist" data-peek-remote data-peek-title="心の現状分析手法（私の場合）">心の現状分析手法</a> |
| 「何が必要なのかを考える」 | 推測でなく、調査で知る | [知っていることと、推測を分ける](#sd1-2)。[ありうることに広げて、見に行く](#sd1-4) | <a href="hypothesis-thinking.html#仮説は困ったところから出てくる" data-peek-remote>仮説</a>・<a href="blind-men-elephant.html#群盲象を評すを一旦どう定義するか" data-peek-remote>群盲象を評す</a>・[「特に無い」のわけ](#sd1-stages) |
| 「それぞれの利用者像を想定し、様々な立場から検討する」「職員も重要な利用者として考える」 | 利用者の種類を、漏れなくつかむ | [まだ入れていない利用者を足す](#sd1-3) | [利用者に数える人](#sd1-w-users) |
| 「ニーズを把握するだけでなく、分析によって利用者が抱える課題・問題を浮き彫りにし」 | 利用者の姿を具体的にし、実際と合うかを確かめる | [課題に名前を付けて、確かめてもらう](#sd1-5) | <a href="psyche-asis.html#穴圧耐性" data-peek-remote>内と外の要因に分ける</a>・<!--S12:whom--> |
| 「サービスの向上につなげる」 | 分かったことをもとに、企画の案を考える | [次の検討に渡す](#sd1-end) | — |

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
- インタビュー：英国政府（英語）の[進め方](https://www.gov.uk/service-manual/user-research/using-in-depth-interviews)と[協力者の集め方](https://www.gov.uk/service-manual/user-research/find-user-research-participants)
- アンケートの人数：総務省統計局「[標本誤差の計算](https://www.stat.go.jp/dstart/point/seminar/02/2-1-3.html)」、DS-120 [PDF p.170–171](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/0af5ce68/20260715_resources_standard_guidelines_guideline_05.pdf#page=170)
- 個人情報：個人情報保護委員会「[法令・ガイドライン等](https://www.ppc.go.jp/personalinfo/legal/)」

## 手順

<!--OPEN-->

<!--UML:operations サービス設計12箇条 | サービスを作る人-->

<!--UML:flow 知らない人や、違う困りごとが出た-->

<!--FIGURE:service-design-12-1-uml-->

<a id="sd1-steps"></a>ここには、することの流れだけを並べます。色の付いた名前を押すと、やり方が小窓で開きます。わけや例は、次の章「手順の解説」に分けました。番号は、読むための順です。知らなかった利用者や、思っていたのと違う困りごとが出てきたら、1 へ戻って見直します。

### 1　いま、だれの側から考えているかを見る

<!--UML:out 気持ちとつながった推測-->

<p class="reader-lead"><a id="sd1-1" data-peek="section"></a><span class="reader-lead__label">原文から</span>「提供者の視点ではなく、利用者の視点に立って」</p>

#### すること

1. いま湧いている気持ちに気づく：<a href="psyche-asis.html#止観とは" data-peek-remote>止観で、初期化する</a>
2. 気持ちに、名前を付ける：<a href="metacognition.html#mc-labeling" data-peek-remote>感情のラベリング</a>
3. 自分のものか、相手から来たものかを分ける：<a href="psyche-asis.html#溶け込み戻って分けて見る" data-peek-remote>溶け込み、戻って、分けて見る</a>
4. 自分の側の事情か、締切のような外からの負荷かを分ける：<a href="psyche-asis.html#穴圧耐性" data-peek-remote>内と外の要因に分ける</a>
5. その気持ちの裏にある、利用者についての推測を書く：<!--S12:guess-->

#### 手に残るもの

自分の気持ちとつながっていそうな推測。

[1 の解説](#sd1-x1)

### 2　知っていることと、推測を分ける

<!--UML:out 推測の一覧-->

<p class="reader-lead"><a id="sd1-2" data-peek="section"></a><span class="reader-lead__label">原文から</span>「何が必要なのかを考える」</p>

#### すること

1. 利用者について知っていることを、作る側の人がそれぞれ答える：[手引きの二つの問い](#sd1-x2)
2. 答えを、知っていることと推測に分ける：<!--S12:source-->
3. 食い違った答えは、どちらかに決めずに並べる：<a href="blind-men-elephant.html#群盲象を評すを一旦どう定義するか" data-peek-remote>触れた所が違うのかもしれない</a>

#### 手に残るもの

出どころの付いた一覧と、推測の一覧。

[2 の解説](#sd1-x2)

### 3　まだ入れていない利用者を足す

<!--UML:out 利用者の一覧-->

<p class="reader-lead"><a id="sd1-3" data-peek="section"></a><span class="reader-lead__label">原文から</span>「様々な利用者がいる場合には、それぞれの利用者像を想定し、様々な立場から検討する。サービス提供側の職員も重要な利用者として考える」</p>

#### すること

1. 一覧を、手引きが挙げている人と見比べる：[利用者に数える人](#sd1-w-users)
2. 抜けていた人を足す：<!--S12:missing-->

#### 手に残るもの

「まだ聞いていない」の印が付いた、利用者の一覧。

[3 の解説](#sd1-x3)

### 4　推測を、ありうることに広げて、見に行く

<!--UML:out ありうることの幅-->

<p class="reader-lead"><a id="sd1-4" data-peek="section"></a><span class="reader-lead__label">原文から</span>「何が必要なのかを考える」</p>

#### すること

1. 推測を、捨てずに置く：<a href="hypothesis-thinking.html#仮説は困ったところから出てくる" data-peek-remote>仮説</a>
2. その隣に、ほかにありうることを足す：<!--S12:widen-->
3. 浮かばないときは、表や言葉から借りる：[「特に無い」のわけ](#sd1-stages)・[要求の下の望み](#sd1-w-need)・[気づいたけれど言わなかったこと](#sd1-w-unsaid)
4. 使っている場、本人、問い合わせや申請の記録を見に行く：<a href="listening-mind.html#lm-unknown" data-peek-remote>分からないまま、一緒にいる</a>
5. 見に行ったあと、自分の聞き方を振り返る：<a href="listening-mind.html#lm-pull" data-peek-remote>うれしく聞いた話と、早く済ませたかった話を比べる</a>

#### 手に残るもの

ありうることの種類と、どのくらいありそうかの見立て。いくつも残っていて、かまいません。

[4 の解説](#sd1-x4)

### 5　課題に名前を付けて、確かめてもらう

<!--UML:out 名前の付いた課題-->

<p class="reader-lead"><a id="sd1-5" data-peek="section"></a><span class="reader-lead__label">原文から</span>「ニーズを把握するだけでなく、分析によって利用者が抱える課題・問題を浮き彫りにし」</p>

#### すること

1. 分かったことを、線で結ぶ：<a href="project-pattern-facade.html#3-つなぐ--関係のあるものを線で結ぶ" data-peek-remote>つなぐ</a>・<a href="project-pattern-facade.html#4-名付ける--線に関係の名前を付ける" data-peek-remote>名付ける</a>
2. しっくりくるものを、課題の名前にする：<a href="project-pattern-facade.html#6-持ち上げる--しっくりくるものを上に置く" data-peek-remote>持ち上げる</a>
3. 別の名前とも比べる：<!--S12:whom-->
4. 利用者と、利用者に直に接している人に見せて、実際と違う所を直してもらう

#### 手に残るもの

確かめてもらった、仮の名前の付いた課題。

[5 の解説](#sd1-x5)

### 次の検討に渡す

<p class="reader-lead"><a id="sd1-end" data-peek="section"></a><span class="reader-lead__label">原文から</span>「サービスの向上につなげる」</p>

#### すること

1. 名前の付いた課題と、もとになった調べの記録を渡す
2. ほかにありうることと、まだ聞いていない利用者も、推測だと書いて添える

## 手順の解説

<a id="sd1-explain"></a>手順の番号ごとに、わけ、手引きの例、確かめる問いを置きます。

<details class="ps-sub" id="sd1-x1" data-peek><summary>1 の解説 — なぜ、自分の側から見るのか</summary>

利用者のことを考えているつもりでも、考えているのは、サービスを出す側の自分です。早く進めたい、案を説明したい、という気持ちがあると、自分の都合を、利用者の望みとして見てしまうことがあります。

気持ちは、起きていることを見るためのヒントとして使います。気持ちが答えを教えてくれるわけではありません。

</details>

<details class="ps-sub" id="sd1-x2" data-peek><summary>2 の解説 — 手引きの二つの問い</summary>

手引きは、始めに二つのことを問いかけています。

- 担当している業務の利用者の顔が、何人浮かぶか
- そのうちの一人のことを、どこまで知っているか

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

「書き方が分からない」と名付けると、直す先は利用者になります。「聞かないと分からない書類」と名付けると、書類のほうになります。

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

「特に無い」という同じ返事でも、わけは人によって違います。自分に浮かばないわけを、次の表から借ります。

<details class="ps-sub" id="sd1-stages" data-peek><summary>「特に無い」のわけ</summary>

[自我の発達段階](developmental-stages.html#同じ言葉が段階で違って受け取られる)ごとに、「何が必要ですか」と聞かれて「特に無い」と返したわけを、ありうるものとして並べました。すぐに「これだろう」と思った行のほかにも、ありうるものを探すために使います。相手がどの段階かを決めるためには使いません。段階の上下は、優劣ではありません。右の列は、原典の段階の記述からの Claude の推測です。

<div class="tablefit ks-stack">

<!--STAGE-TABLE:method-service-design-12-->

</div>

</details>

## 手順で使う言葉（クラス）

<!--OPEN-->

<a id="sd1-words"></a>手順から呼び出す言葉のうち、手引きのものと、もとのページの当たる所だけを小窓で開きにくいものを、短く置きます。ほかの言葉は、手順からもとのページを直に開きます。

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

## このページについて

<a id="sd1-method"></a>足場にしたのは、条文と、DS-120 の第1条に当たる所です。「手引き」と書いた所は DS-120 の中身を Claude が言い直したもので、手順の分け方、確かめる問い、どの手順でどのページを開くかは Claude の案です。実際の窓口では試していません。pjdhiro が第1条をこう解釈すると、確かめたものでもありません。

「特に無い」という答えに混ざるものは、主に自分の誤りへの気づきの研究から来ています。利用者の答えに当てたのは類推です。

条をまたいで使うやり方は「[サービス設計12箇条で使う、小さなやり方](service12-lib.html)」に、人の話を聞くときの心の保ち方は「[話を聞いているあいだ、自分の心をどう保つか](listening-mind.html)」に分けて置いています。

十二の条の中での位置は「[サービス設計12箇条で、このサイトはどこに役立つか](service-design-12.html)」に、条の成り立ちは「[サービス設計12箇条とは](what-is-service-design-12.html)」にあります。

## 出典

<!--OPEN-->

<a id="sd1-sources"></a>

- 閣議決定（2020）『デジタル・ガバメント実行計画』（2020 年 12 月 25 日）。2.1 節「『サービス設計 12 箇条』に基づくサービスデザイン思考の導入・展開」。第1条の原文は p.10（刷りの頁）。[Wayback の記録](https://web.archive.org/web/2022/https://cio.go.jp/sites/default/files/uploads/documents/2020_dg_all.pdf)
- デジタル庁（2026）『デジタル・ガバメント推進標準ガイドライン実践ガイドブック』DS-120（2026-06-12 改定）。第1条に当たる所 pp.138–143（PDF の通し番号）。[公式の PDF](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/0af5ce68/20260715_resources_standard_guidelines_guideline_05.pdf)
- Cook-Greuter, S. R. (2013) *Nine Levels of Increasing Embrace in Ego Development*。発達の段階ごとの表の根拠。頁は論文の刷りの頁で、表の中に示した。[Wayback の写し](https://web.archive.org/web/20140928135208/http://www.cook-greuter.com/Cook-Greuter%209%20levels%20paper%20new%201.1%2714%2097p%5B1%5D.pdf)
