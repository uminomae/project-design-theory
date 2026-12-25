# 感情処理とは

<!--組み立ての決まり：記号情報処理とはと感情処理とは（symbolic-processing・emotional-processing）は対の概念ページで、構造を似たものにそろえる。どちらも入力から出力までの総論のガイドで、ファサードの関数のような位置付け：各段から各論の概念ページ（モジュール）を呼び出し、各論はここに書かない。一事例のページ（心の現状分析手法）は、分析する段での実装例として案内する。片方の章立てを変えたら、もう片方も見る（stance.md 1-4・decisions.md の両ページの行。2026-12-12。2026-12-20 に、対を情報処理とはから記号情報処理とはへ組み替えた。二つを包む広い意味の情報処理は情報処理とはが受け持つ） 2026-12-23 に、一般の概念の説明と、pjdhiro の事例（emotional-processing-mine）を分けた。定義の章はpjdhiro の「変換の流れ」を芯に、研究の記述と合わせた一般の定義を持ち、pjdhiro の定義・流れの表（#ep-flow-table）・六つの要素の段は、章「このサイトの中で」が持つ。章題とアンカーは変えていない-->

<div class="reader-lead glow-card" id="ep-gist"><span class="reader-lead__label">ざっくりいうと</span>
<p>このページは、pjdhiro の問いに Claude が研究を調べて答え、感情処理という概念を解説し、このサイトでの使い方を分けて紹介しています。</p>
<p>問い：感情処理とは、何を受けて、何をして、何を渡すことでしょうか。</p>
<p>今のところの答え：感情が湧く入力から、言葉やふるまいとして外へ出る出力までの、変換の流れです。</p>
<p>骨格：入力から出力までの一旦の定義を先に置き、研究での使われ方と語の来歴、似た語との違い、層に積まれた処理へ進み、そのあとで、このサイトでの使い方を見ます。</p>
</div>

pjdhiro が湧いた感情を実際にどう受け止めているかは、事例のページに分けています。

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="emotional-processing-mine.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">感情処理のプロセス（私の場合）</span><span class="reader-linkcard__sub">湧いたものを受け止めて、消化し、渡すまでの、一つの事例（🚧 工事中）。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/emotional-processing-mine.html</span></span>
</a>
</div>

対になる記号情報処理も、同じ作りで定義しています。二つを包む広い意味の情報処理は、別のページにあります。

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="symbolic-processing.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">記号情報処理とは</span><span class="reader-linkcard__sub">記号の面を主に見た側面を、入力から出力まで通して見る。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/symbolic-processing.html</span></span>
</a>
<a class="reader-linkcard glow-link" href="information-processing.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">情報処理とは</span><span class="reader-linkcard__sub">信号を受けて、解き、ほかの形に変えて渡す処理を、二つの側面を包んで見る。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/information-processing.html</span></span>
</a>
</div>

<p class="reader-summary__title">概要</p>

<p class="reader-lead"><span class="reader-lead__label">問い</span>感情処理とは、何を受けて、何をして、何を渡すことでしょうか。</p>

<div class="reader-lead"><span class="reader-lead__label">今の答え</span>
<p>感情処理は、感情が湧く入力から出力までの、変換の流れです。感じたり、気づいて名づけたりするうちに、受けたものは形を変えて、言葉やふるまいとして外へ出ます。そのうち、ほかの体験や行動が妨げられない所まで収めていくものを、このページでは、<a href="#ep-desired">望まれる感情処理</a>と呼び分けます。心理学の研究では、この過程の全体を指すことも、感情を理解しようとする働きのような一部を指すこともあります。</p>
<p>このサイトでは、pjdhiro の整理に沿って、人から移ってくる感情を受け取る所から、解釈と慈悲を渡す所までを指して使います（<a href="#ep-site-definition">このサイトでの使い方</a>）。</p>
</div>

<!--UML:class 感情処理-->
<!--UML:sides 一旦の定義 | このサイトでの使い方-->
<!--UML:attr 入力 | 出来事に触れる-->
<!--UML:attr 処理 | 評価・体験・気づき・名づけ-->
<!--UML:attr 出力 | 感情を表す-->
<!--UML:attr 処理しきれないもの | 考えや行動の乱れとして残る-->
<!--FIGURE:emotional-processing-definition-->

<details><summary>要点 — 定義・望まれる感情処理・このサイトでの使い方・効く条件</summary>

<div class="tablefit cols-2">

| 項目 | 中身 |
|---|---|
| 定義 | 感情が湧く入力から出力までの、変換の流れ（pjdhiro の見方と研究の記述から組んだ、一旦の定義） |
| 望まれる感情処理 | 心を乱す出来事に触れて湧いた感情を、気づき、感じ、名づけ、表しながら、ほかの体験や行動が妨げられない所まで収めていく過程 |
| このサイトでの使い方 | 感情を受け止め、整理し、消化する、くり返しの過程（pjdhiro の見方） |
| 対になるもの | 言葉や記号の面を主に見た記号情報処理（「[記号情報処理とは](symbolic-processing.html)」） |
| 効く条件 | 🚧 工事中 |

</div>

</details>

## 感情処理を、一旦どう定義するか：入力から出力まで

<!--CP:definition-->
<!--OPEN-->

<a id="ep-definition"></a>このページは、感情処理を、一旦次のように置きます。

**感情処理は、感情が湧く入力から出力までの、変換の流れです。**

感じたり、気づいて名づけたりするうちに、受けたものは形を変えて、言葉やふるまいとして外へ出ます。pjdhiro は、感情処理を、変換に近いものと見ています。<!--出どころ:発言 2026-12-23-->変換と見ると、どんな形で出ても、感情処理の中に入ります。良い形で出たものだけを指す語ではありません。

この定義は、広く、曖昧なまま置いています。これから狭まっていくだろう、と pjdhiro は見ています。<!--出どころ:発言 2026-12-23-->

### 望まれる感情処理

<a id="ep-desired"></a>感情処理のうち、望まれるものは、もっと狭く書けます。<!--出どころ:発言 2026-12-23-->

**望まれる感情処理は、心を乱す出来事に触れて湧いた感情を、気づき、感じ、名づけ、表しながら、ほかの体験や行動が妨げられない所まで収めていく過程です。**

アンガーマネジメント（怒りとの付き合い方を学ぶ取り組み）のようなものは、こちらに当たります。

望まれる形にならない処理も、感情処理です。幼い子のイヤイヤ期や、思春期のように、周りとぶつかり、迷惑をかけながら処理していく時期があります。悪いとされるふるまいも、心の発達に必要なものだ、と pjdhiro は見ています。<!--出どころ:発言 2026-12-23-->

二つに分ける見方と、「変換の流れ」は、pjdhiro のものです。望まれる感情処理の文は、心理学者のラックマンの定義と、ベイカーたちのモデルから、Claude が組みました。

### 入力から出力までに起きること

ベイカーたちのモデルは、感情処理を、入力から出力までの流れとして書いています（マルティーノたち 2019 の紹介による）。このモデルは、うまく進む形を描き、妨げられた形を「残ったとき」に置いています。

<div class="tablefit cols-2" id="ep-general-flow">

| 流れ | 起きること |
|---|---|
| 入力 | 出来事に触れる。意識していることも、気づいていないこともある |
| 処理：評価 | 出来事の意味を、すばやく、意識しないうちに見積もる |
| 処理：体験 | 感情を、一つのまとまりとして感じる。感情に気づき、見分けて名づけ、もとになった出来事と結びつける |
| 出力 | 感情を、ふさわしい形で表す |
| 残ったとき | 嫌な感情を、長く、または過度に避けたり抑えたりすると、考えが割り込んできたり、行動や体験が乱れたりすることがある |

</div>

真ん中に来るのは、感情を体験することです。紹介されている流れの中に、感情を消すことは出てきません。

## 感情処理は、これまでどう言われてきたか

<!--CP:sayings-->
<!--OPEN-->

<a id="ep-what"></a>研究での感情処理は、一つの意味にそろっていません。過程の全体を指す使い方と、その一部を指す使い方があります。

<details class="ps-sub" id="ep-research" open data-peek-title="研究で使われてきた感情処理（感情処理とは）"><summary>研究で使われてきた感情処理</summary>

**乱れが収まっていく過程として**<br>ラックマンは 1980 年に、感情処理を、感情の乱れが吸収され、ほかの体験や行動が妨げられずに進められる所まで減っていく過程、と定義しました（マルティーノたち 2019 の引用による）。

**恐怖の記憶が変わる過程として**<br>不安や恐怖の治療の研究では、フォアとコザックが 1986 年に、ラックマンの定義を、感情の反応が鎮まっていく過程として紹介しました。そのうえで、恐怖の記憶の構造に新しい情報が取り込まれて変わることとして、捉え直しています（フォアとコザック 1986、p.22）。

**入力から出力までの流れとして**<br>ベイカーたちは、ラックマンの考えをもとに、出来事に触れてから感情を表すまでのモデルを作りました。つまずきは、出来事の登録・評価・体験・気づき・表出の、どの段階でも起こりうるとされます（ゲイたち 2017 の紹介による。ベイカーも著者の一人）。

**感情を理解しようとする対処として**<br>ストレスへの対処（コーピング）の研究では、スタントンたちが作った尺度が、自分が感じていることを理解しようとし、その意義を探すことで対処しようとする働きを、感情処理と呼んでいます。感情を外に出す感情表出は、別の下位尺度です（内田・山崎 2007、p.101 の紹介による）。

**脳の働きとして**<br>脳の研究では、もっと広く使われます。エトキンたちの総説は、恐怖や不安を例に、感情の評価と表出にかかわる働きと、感情を生む領域を調整する働きの両方を、感情処理への寄与として扱っています（エトキンたち 2011、要旨）。

ベイカーたちのモデルは、入力から出力までの全体を指します。スタントンたちの尺度は、その途中の、理解する働きを指します。

<details><summary>出典</summary>

出典：[Martino et al. (2019)](https://doi.org/10.1177/2055102919844501) "Longitudinal effect of emotional processing on psychological symptoms in women under 50 with breast cancer", *Health Psychology Open* 6(1)（[PMC の版](https://pmc.ncbi.nlm.nih.gov/articles/PMC6475855/)で本文を確認。ラックマンの定義の引用と、ベイカーたちのモデルの紹介は序の部分）／[Foa & Kozak (1986)](https://doi.org/10.1037/0033-2909.99.1.20) "Emotional processing of fear: Exposure to corrective information", *Psychological Bulletin* 99(1):20–35（[大学の教員の頁に置かれた誌面の写し](http://www.personal.kent.edu/~dfresco/CBT_Readings/foa_&_kozak_1986.pdf)で本文を確認。p.22）／[Gay et al. (2017)](https://doi.org/10.1186/s12883-017-0803-8) "Anxiety, emotional processing and depression in people with multiple sclerosis", *BMC Neurology* 17:43（[PMC の版](https://pmc.ncbi.nlm.nih.gov/articles/PMC5324294/)で本文を確認。段階の並びは序の部分）／[内田香奈子・山崎勝之（2007）](https://doi.org/10.2132/personality.16.100)「大学生用感情コーピング尺度の作成ならびに信頼性，妥当性の検討」『パーソナリティ研究』16(1):100–109（[J-STAGE の公開 PDF](https://www.jstage.jst.go.jp/article/personality/16/1/16_1_100/_pdf/-char/ja)で本文を確認。感情処理と感情表出の区別は p.101）／[Etkin, Egner & Kalisch (2011)](https://doi.org/10.1016/j.tics.2010.11.004) "Emotional processing in anterior cingulate and medial prefrontal cortex", *Trends in Cognitive Sciences* 15(2):85–93（[PMC の著者稿](https://pmc.ncbi.nlm.nih.gov/articles/PMC3035157/)で確認）。ラックマン・ベイカーたち・スタントンたちの論は、それぞれ上の論文の紹介によります。

原文：「a process whereby emotional disturbances are absorbed, and decline to the extent that other experiences and behaviour can proceed without disruption」（ラックマン 1980, p.51。Martino et al. 2019 の引用から）

原文：「a process by which emotional responses decrease. In contrast to this definition, our view that emotional processing involves incorporation of new information」（Foa & Kozak 1986, p.22）

</details>

</details>

## 感情処理という語は、どこから来たか

<!--CP:origin-->
<!--OPEN-->

研究の語としては、1980 年のラックマンの論文が、のちの研究で起点として引かれています。フォアとコザックは 1986 年に恐怖の治療の理論へ、ベイカーたちは 2000 年代に、入力から出力までのモデルと質問紙へ広げました。

<details class="ps-sub" id="ep-site" open><summary>このサイトでいう感情処理</summary>

このサイトでいう感情処理は、pjdhiro が 2025 年の初めに、自分のブログで使い始めた言い方です。感情を受け取ってから外へ出すまでを、一つの流れとして指します。食事と排泄にたとえた説明と、感情を粒に見立てた「感情子」の話は、事例のページの「[たとえると、食事と排泄のよう](emotional-processing-mine.html#epm-metaphor)」にあります。

</details>

## なぜ、感情処理という語が切り出されたのか

<!--CP:why-cut-out-->
<!--OPEN-->

ラックマンは、人は嫌な出来事のほとんどをうまく処理しているが、感情の乱れを吸収できないと、気持ちの割り込みが多く、日々のことに集中しにくくなる、と述べました（マルティーノたち 2019 の紹介による）。思い出が何度も割り込んでくるような様子は、出来事がまだ十分に処理されていないしるしと見られます（ゲイたち 2017 の紹介による）。感情処理は、この、収まったときと収まらないときの違いを見るための語だった、と読めます（Claude の読み）。

<a id="ep-why"></a>このサイトでは、別のわけがあります。プロジェクトのコミュニケーションを、記号情報処理だけで見ると、抜けるものがある、と pjdhiro は見ています。

<strong>pjdhiro の見方：</strong>コミュニケーションには大きく二つの側面があります。耳や目で捉える、言葉や情報の側面と、心の反応を通じて感じ取る、感情の側面です。

記号情報処理は、入力と処理と出力をつなぎ、作業をプロセス図のようにつないでいくことです。作業の日程を表すガントチャートや、作業の範囲を分ける WBS（作業分解構成図）も、こちらに置いています。PMBOK ガイドのようなプロジェクトの教科書が詳しく扱ってきたのも、こちらだ、と pjdhiro は見ています。言葉や記号で情報を伝え、理解することは、情報科学を中心に、論理学や社会学でも詳しく扱われてきた、とも見ています。pjdhiro は、自分のブログでは、記号情報処理の側の解説を省き、感情処理に焦点を当てて書いてきました。

頭脳の働きと心の働きを、別のものと見る人もいます。コミュニケーションを語るときも、情報と感情は分けて語られることがあり、コンピュータの通信には感情がありません。一方で、信号を処理するという広い見方に立つと、人は、記号と感情を同時に、互いに頼り合いながら処理している、と pjdhiro は見ています。感情処理は、その見方から、信号を処理する広い意味での情報処理の、一つの側面として切り出した語です。<!--出どころ:発言 2026-12-17-->
<!--UML:general 情報処理 | 信号を処理する広い意味での-->

広い意味の情報処理の一旦の定義は、概念ページ「[情報処理とは](information-processing.html#ip-definition)」にあります。対になる記号情報処理は、「[記号情報処理とは](symbolic-processing.html)」にあります。

## 感情処理の陰に隠れる細かな事柄

<!--CP:shadow-details-->
<!--OPEN-->

<a id="ep-shadow"></a>感情処理と取り違えやすい語が、二つあります。

**感情調整**<br>感情調整は、心の健康を安定させるといった目的のために、感情に働きかけようとすることを主に指します。感情処理は、つらい出来事を乗り越えていく過程が、何によって妨げられるかに目を向けます。自分の感情が分からないことは、感情処理の見方では、処理を妨げるものとして調べられます（マロティたち 2022）。ただ、二つの考えは近く、ベイカーたちのモデルを感情調整のモデルと呼ぶ論文もあります（ゲイたち 2017）。
<!--UML:distinct 感情調整 | 目的のために、感情に働きかける-->

**感情表出**<br>感情を外に出すことです。スタントンたちの尺度では、感情処理と並ぶ別のものです。ベイカーたちのモデルでは、感情処理の出力の段に入ります。同じ「感情処理」でも、表すことを含むかどうかが、論によって違います。
<!--UML:distinct 感情表出 | 含むかどうかが、論によって違う-->

<details><summary>出典</summary>

出典：[Maroti et al. (2022)](https://doi.org/10.1038/s41598-022-14712-x) "Psychometric properties of the emotional processing scale in individuals with psychiatric symptoms and the development of a brief 15-item version", *Scientific Reports* 12（出版社の公開版で本文を確認。感情調整との違いは序の部分）。ほかは、章「感情処理は、これまでどう言われてきたか」の出典にあります。

</details>

## 処理は、層に積まれて動く

<!--OPEN-->

<details class="ps-sub" id="ep-layers" open data-peek-title="縦に積んで見る：心の層と、通信の七つの層（感情処理とは）"><summary>縦に積んで見る：心の層と、通信の七つの層</summary>

「[感情処理を、一旦どう定義するか](#ep-definition)」の章では、感情処理を、入力から出力へ横に並べて見ました。pjdhiro は、心の働きを、縦に積み上がった層としても見ています。いちばん下に、身体や心の信号の層があります。その上で、感情や認知の処理の層が動きます。いちばん上で、思考や言葉や知識の層が動きます。上の層は、下の層が処理した結果の上で動きます。<!--出どころ:発言 2026-12-11-->

<strong>pjdhiro の見方：</strong>身体の微細な信号の処理。物理層の、低レイヤーの。<!--出どころ:発言 2026-06-26-->

ここでいう上と下は、時間の前後ではありません。どの層も、同時に動いています。層の名の「感情や認知の処理」は、心の中ほどで動く働きを指します。このページの感情処理（入力から出力までの流れ）とは、指すものが違います。横に並べた記号情報処理と感情処理は、どちらか一方が上の層に当たるのではありません。この節の層の見方では、二つとも、三つの層の全部を使って動きます。

通信の世界には、この積み方とよく似た決まりがあります。ISO・IEC と、国連の専門機関 ITU の電気通信標準化部門（ITU-T）が同じ文で定めた OSI 参照モデルは、通信の働きを七つの層に分けています。いちばん下の物理層（第 1 層）は、ビットを送るための物理的なつながりを、機械的・電気的な手段で張り、保ち、解きます。いちばん上のアプリケーション層（第 7 層）は、アプリケーションが通信を使うための、ただ一つの入口です。あいだの層は、すぐ下の層のサービスを使い、すぐ上の層にサービスを渡します。層の中の働きを変えても、ほかの層に響かないように境を引く、というのが、層を分けるときの原則の一つです。

| 心の層（pjdhiro の見方） | 研究で近いもの | OSI 参照モデルの層 |
|---|---|---|
| 思考・言葉・知識 | 自分の状態を、恐れや怒りのような言葉の概念に当てて知ること（ラッセルの情動のメタ経験） | アプリケーション層（第 7 層） |
| 感情や認知の処理 | 身体の変化の原因を脳が推し量り、感情として読む働き（セスの仮説） | あいだの層（第 2〜6 層） |
| 身体や心の信号 | 内受容（身体の内側の変化を感じること） | 物理層（第 1 層） |

似ている所は、二つあります。

一つ目は、上の層からは、下の層の処理が見えないことです。OSI のトランスポート層は、データを確かに届けるための細かなやり方を、上の層から引き受けています。上の層は、届いた結果を受け取って動きます。心理学者のジェームズ・ラッセルは、人は中核感情（快か不快かと、高ぶりの度合いが溶け合った、単純な感じ）の原因に、直接は触れられない、と書きました。だからその感じは、漂う気分として経験されることもあれば、何かのせいにされて経験されることもある、とラッセルは書いています。自分が恐れていると気づくことも、内側をのぞいて名づけることではなく、届いた状態を、恐れのような言葉の概念に当てて知ることだ、とラッセルは書いています。ラッセルは、これを情動のメタ経験と呼びました。似ているのは、上の層には下の層の処理が見えず、結果だけが届く、という形です。届け方の仕組みまで同じだと言っているのではありません。

二つ目は、上の層の補いは効いても、乱れの元は下の層に残ることです。OSI では、データリンク層が、物理層で起きる誤りを見つけ、場合によっては直します。直せない誤りは、上の層に知らせます。トランスポート層も、コネクション型では、端から端までの誤りを見つけ、回復することがあります。けれども、どの層の補いも、物理層の線にのる乱れそのものを静めるわけではありません。心でも、届いた結果を、言葉や知識で読み直すことはできます。けれども、信号の層そのものが乱れているとき、言葉の層を整えるだけでは、その乱れは収まらない、と pjdhiro は見ています。<!--出どころ:発言 2026-12-11-->似ているのは、上の層の補いは効いても、乱れの元には届かない、という形です。どの層が、どんな手順で誤りを直すかまで同じだと言っているのではありません。感情を言葉と抽象に退いて扱おうとする防衛（知性化）も、この形として読める場合があります。

身体の信号が、感情や認知に効くことは、内受容の研究が扱っています。内受容の研究は、「能力とは：思考・心理・身体知が分けられないところ」の章「[感情と、身体の内側の感覚](inseparable-abilities.html#ia-feeling)」にまとめてあります。そこで紹介している神経科学者のアニル・セスは、感情の中身は、身体の状態の変化が何によって起きたかを、脳が推し量ることで決まる、という仮説を出しています。この推し量りは、本人が意識してする予想ではありません。セスと神経科学者のカール・フリストンは、この推し量りの見込みを、意識して持たれる心の状態ではなく、神経に符号化された確率の分布として書いています。

<details><summary>注 — たとえの限り</summary>

たとえには、限りがあります。OSI の層は、人が設計して境を引いたものです。心の層には、そうした設計図はなく、境もはっきりしません。神経科学者のリサ・フェルドマン・バレットらは、内受容の感じは、その多くが、脳が身体の状態を先に見込んだものかもしれず、上がってくる身体の感覚は、その見込みに枠をはめる役だ、という見方を出しています。この見込みも、意識してする予想ではありません。OSI では、層の境を、すぐ上とすぐ下とのあいだにだけ置き、層の中の働きを変えても、ほかの層に響かないように作ります。心では、身体の信号の読み方そのものに、脳の見込みが入り込みます。層の境が、OSI ほどはっきり分かれていないところです。セス自身も、自分の仮説を支える証拠は、まだ間接だと書いています。ここでの対応は、構造の似た所を示すものです。脳が七つの層で動いている、という主張ではありません。

</details>

<details><summary>出典</summary>

出典：ITU-T Recommendation X.200 (07/1994) | ISO/IEC 7498-1:1994. *Information technology – Open Systems Interconnection – Basic Reference Model: The basic model*（[ITU-T の公開の頁](https://www.itu.int/rec/T-REC-X.200-199407-I/en)から取った PDF で本文照合済。七つの層は 6.1.2〔p.28〕、下の層がサービスを渡すことは 6.1.4・6.1.5〔p.28〕、層の中の変更がほかの層に響かないようにする原則は 6.2.1 の j）〔p.30〕、層の境をすぐ上とすぐ下とのあいだにだけ置く原則は 6.2.1 の k）〔p.30〕、アプリケーション層がただ一つの入口であることは 7.1.2.1〔p.32〕、トランスポート層が届け方の細部を引き受けることは 7.4.2.1〔p.37〕、端から端までの誤りの検出と回復は 7.4.4.1.1 の e)・f)〔p.39〕、データリンク層が物理層の誤りを見つけ、場合によっては直すことは 7.6.2.2〔p.46〕、直せない誤りを上の層に知らせることは 7.6.3.7〔p.47〕、物理層の目的は 7.7.2〔p.49〕）。Russell, J. A. ([2003](https://doi.org/10.1037/0033-295x.110.1.145)) Core affect and the psychological construction of emotion. *Psychological Review* 110(1), 145–172（[著者の大学の頁にあった版の Wayback の記録](https://web.archive.org/web/20060908060247/http://www2.bc.edu/~russeljm/publications/psyc-rev2003.pdf)で本文照合済。原因への「direct access」を持たないことは p.145、中核感情の定義は p.147 の表 1、情動のメタ経験の定義は同じ頁の表 2、メタ経験が内側をのぞいて名づけることではなく、自分の状態の分類であることは p.150）。Seth, A. K. ([2013](https://doi.org/10.1016/j.tics.2013.09.007)) Interoceptive inference, emotion, and the embodied self. *Trends in Cognitive Sciences* 17(11), 565–573（[サセックス大学の機関リポジトリの版](https://sussex.figshare.com/articles/journal_contribution/23407619)〔CC BY 4.0〕で本文照合済。感情の中身が身体の変化の原因の推論で決まる、は p.567、支える証拠が間接であることは p.569）。Seth, A. K., & Friston, K. J. ([2016](https://doi.org/10.1098/rstb.2016.0007)) Active interoceptive inference and the emotional brain. *Philosophical Transactions of the Royal Society B* 371(1708), 20160007（[PMC の出版社の版](https://pmc.ncbi.nlm.nih.gov/articles/PMC5062097/)〔CC BY〕で本文照合済。見込みを「not as consciously held mental states, but as neuronally encoded probability distributions」と書くのは序）。Barrett, L. F., & Simmons, W. K. ([2015](https://doi.org/10.1038/nrn3950)) Interoceptive predictions in the brain. *Nature Reviews Neuroscience* 16(7), 419–429（[PMC の著者稿](https://pmc.ncbi.nlm.nih.gov/articles/PMC4731102/)で本文照合済。「interoceptive experience may largely reflect limbic predictions about the expected state of the body that are constrained by ascending visceral sensations」は要旨）。Diehl, M., Chui, H., Hay, E. L., Lumley, M. A., Grühn, D., & Labouvie-Vief, G. ([2014](https://doi.org/10.1037/a0033619)) Change in coping and defense mechanisms across adulthood: Longitudinal findings in a European-American sample. *Developmental Psychology* 50(2), 634–648（[PMC の著者稿](https://pmc.ncbi.nlm.nih.gov/articles/PMC3936469/)で本文照合済。知性化の増加を、感情を言葉と抽象へ退いて扱おうとする、より成熟した防衛の増加と読む所は「Discussion」）。防衛の種類と水準は「[防衛機制とは](defense-mechanisms.html)」にあります。

</details>

</details>

## 創造の5段階にあてはめると

<!--CP:five-stages-->
<!--OPEN-->

🚧 工事中

## このサイトの中で、感情処理は何を指すか

<!--CP:in-this-site-->
<!--OPEN-->

<a id="ep-site-definition"></a>ここからは、このサイトでの使い方です。流れと六つの要素は、pjdhiro の整理です。

<strong>pjdhiro の見方：</strong>感情処理とは、感情を受け止め、整理や消化する、繰り返しのプロセスです。

受け取ってから出すまでを一つの流れと見る所は、上で置いた一般の定義と同じです。違いは、入力に、人から移ってくる感情（情動伝染）を置くことと、出力に、解釈と慈悲を置くことです。

<a id="ep-flow-table"></a>pjdhiro は、感情処理の流れを、入力・処理・出力の三つに分けています。瞑想は、入力の前に置く準備です。

<div class="tablefit">

| 流れ | 要素 | pjdhiro が添えた言葉 | 詳しく見る先 |
|---|---|---|---|
| 入力の前 | 瞑想 | 感情処理を始めるための準備。心をそろえ直し、内側を静かに見つめる | [止観とは](shikan.html) |
| 入力 | 情動伝染 | 外の環境や人との関わりから、感情の刺激を受け取る。内では、自分の体の反応や違和感を手がかりに、感情や思考を意識のうちで捉える | [情動伝染とは](emotional-contagion.html)・[共感とは](empathy.html#気持ちがうつる情動伝染) |
| 処理 | 感情メタ認知・心理的境界・価値・受容 | メタ認知を使って、感情を観て、自分の反応を外から見る。心理的境界を意識して、人の感情と自分の感情を分ける | [メタ認知とは](metacognition.html)・[自他境界とは](self-other-boundary.html)・[価値とは](value.html)・[受容とは](acceptance.html) |
| 出力 | 解釈・慈悲 | 処理した後の感情を出す。処理しきれないものは、溜まったり、漏れたり（投影・行動化など）する | [解釈とは](interpretation.html)・[慈悲とは](compassion.html)・[心理的防衛機制とは](defense-mechanisms.html) |

</div>

段ごとに、受けるもの・すること・渡すものを、短く書きます。詳しい話は、段ごとの「詳しく見る先」にあります。

<details class="ps-sub" id="瞑想" open><summary>瞑想：整える、そろえ直す、在る</summary>

瞑想は、入力の前に置く、感情処理を始めるための準備の作業だ、と pjdhiro は見ています。散らばった意識を整え、心を 0 にそろえて、自分の感情に気づく土台を作ります。次の段に渡すのは、わずかな感情の変化にも気づける、静かな状態です。

瞑想を止観として説明したページは「[止観とは](shikan.html)」です。

<!--UML:part 止観 | 瞑想の段-->

</details>

<details class="ps-sub" id="情動伝染" open><summary>情動伝染：つながる、取り入れる、分け合う</summary>

情動伝染は、ある人の感情が、自然に、多くは意識の外で、別の人に移ることです。pjdhiro は、これをコミュニケーションの最初の入り口と見ています。受けるのは、外の環境や人からの感情の刺激です。次の段に渡すのは、自分の中に湧いた感情や、体の反応です。pjdhiro がこの語にたどり着いた体験は、事例のページの「[人の感情が移ってきたときに働く](emotional-processing-mine.html#epm-when)」にあります。

<strong>pjdhiro の見方：</strong>重要なのは、「情動伝染」という言葉の厳密な定義そのものではありません。まずは、感情のやり取りが実際に起きていることに気づくことが大切です。

研究の中で情動伝染がどう定義されてきたかは、「共感とは」の「[気持ちがうつる、情動伝染](empathy.html#気持ちがうつる情動伝染)」にあります。この段の語の中身は「[情動伝染とは](emotional-contagion.html)」にあります。

<!--UML:part 情動伝染 | 入力の段-->

</details>

<details class="ps-sub" id="感情メタ認知" open><summary>感情メタ認知：気づく、知る、心の中を分ける</summary>

感情メタ認知は、自分の感情を、外から観察するように意識することです。受けた感情を外から捉え、その意味や背景を知ることで、それに合った応じ方ができるようになる、と pjdhiro は見ています。

<div id="ep-labeling" data-peek-title="感情処理とは：感情メタ認知の段から">

心の中を分けることの一つに、いま感じている感情に、言葉で名前を付けることがあります。心理学は、これを感情のラベリングと呼び、どこまで細かく見分けられるかを、感情の粒度と呼んで調べてきました。研究の話は、「メタ認知とは」の「[感情に名前を付ける、どこまで細かく見分ける](metacognition.html#mc-labeling)」にあります。

</div>

メタ認知という語が研究でどう定義されてきたかは「[メタ認知とは](metacognition.html)」に、心の中の動きを一つずつ指さしていく pjdhiro の実践は「[止観とは](shikan.html)」にあります。

<!--UML:part メタ認知 | 感情メタ認知の段-->

</details>

<details class="ps-sub" id="心理的境界" open><summary>心理的境界：自分と人を分ける</summary>

心理的境界は、自分の感情と人の感情を区別する力です。人の感情とのあいだに、ほどよい距離を保つことで、状況を見て分けることができる、と pjdhiro は見ています。

<div id="ep-bowen" data-peek-title="感情処理とは：心理的境界の段から">

自分と人を分けたうえで、つながり続ける形に近いものを、家族の心理学は「自己の分化」と呼んできました。研究の話は、「自他境界とは」の「[つながりながら分かれる、自己の分化](self-other-boundary.html#sb-bowen)」にあります。

</div>

自分と人の感情が分かれていない所から分けていくこと、分けたうえで分け合うことは「[自他境界とは](self-other-boundary.html)」にあります。人の感情を自分のもののように感じながら、それに巻き込まれない、という共感の見方は、「共感とは」の「[「かのように」を保つ、共感的理解](empathy.html#かのようにを保つ共感的理解)」にあります。

<!--UML:part 自他境界 | 心理的境界の段-->

</details>

<details class="ps-sub" id="価値" open><summary>価値：生まれる、見出す、分かる</summary>

人は、自分と人の、いろいろな感情や、善悪・好き嫌いのような込み入った心の動きから、「価値」を感じ取る、と pjdhiro は見ています。この価値は、レーダーチャートのように、多くの次元の釣り合いとしてあり、それを定義し、評価することが大事だ、とも見ています。

この段の語の中身は「[価値とは](value.html)」にあります。

<!--UML:part 価値 | 処理の段-->

</details>

<details class="ps-sub" id="受容" open><summary>受容：許す、在る、分け合う</summary>

この段では、感情を否定せず、その感情があることを受け入れます。それが、起きた現実を感情でも受け容れることへの道になります。受容には、諦念や忍耐に似た面もあるが、感情と共にいることで心が穏やかになり、信頼や自信を築く土台にもなる、と pjdhiro は見ています。

この段の語の中身は「[受容とは](acceptance.html)」にあります。自分を受け容れることは「[自己受容とは](self-acceptance.html)」に、死の受容や諦めなど、受容と呼ばれるものを深さで見分ける読み方は「[受容と呼ばれるものを、深さで読み替える](acceptance-names.html)」にあります。

<!--UML:part 受容 | 処理の段-->

</details>

<details class="ps-sub" id="処理しきれないもの" open><summary>出力と、処理しきれないもの</summary>

処理した感情は、外へ出ていきます。pjdhiro は、その出力を、解釈と慈悲の二つの語で書いています。二つの語の中身は「[解釈とは](interpretation.html)」と「[慈悲とは](compassion.html)」に置きますが、どちらも 🚧 工事中です。

<!--UML:part 解釈 | 出力の段-->
<!--UML:part 慈悲 | 出力の段-->

処理しきれないものは、溜まったり、投影や行動化のような形で漏れたりします。

投影や行動化は、心理学で防衛（不安や苦痛から心を守る動き）と呼ばれてきたものの名前です。防衛の種類と、それが周りの人にどう現れるかは「[心理的防衛機制とは](defense-mechanisms.html)」に、何が脅威に見えるかが自我の発達段階ごとにどう違うと書かれてきたかは「[自我の発達段階とは](developmental-stages.html#何が脅威に見えどう守るかが段階で変わる)」にあります。

</details>

pjdhiro は、この処理を、関数のようなものとしても書いています。用語の「性格」の項で、次のように書いています。

<strong>pjdhiro の見方：</strong>人には、ある瞬間の心理パターン（感情処理ライブラリのメソッド・関数のような）があって、それを不断に用いている。同じような状況で同じパターンの処理がされているように見えるので、性格と呼ばれる偏りになる。

HOME の図「[プロジェクトデザインのフロー](../index.html#pd-flow-title)」では、このページは自分の処理の段に置かれています。下の流れ図では、瞑想が中央の上に、感情処理の出力が情動伝染にありますが、このページでは、入力を情動伝染、出力を解釈と慈悲と置きます。

<details class="ps-sub" id="ep-two" open data-peek-title="記号情報処理と、並んで動く（感情処理とは）"><summary>記号情報処理と、並んで動く</summary>

pjdhiro は、プロジェクトの実務を、物の条件に合わせる環境適応と、物でない条件を扱うコミュニケーションに分け、コミュニケーションを、さらに記号情報処理と感情処理に分けています。二つは、並行して処理しながら、たがいに依存している、と pjdhiro は見ています。対になる記号情報処理は「[記号情報処理とは](symbolic-processing.html)」が、二つを包む広い意味の情報処理は「[情報処理とは](information-processing.html)」が受け持ちます。

<figure class="glow-card reader-figure reader-figure--zoom" id="ep-flow" data-zoom data-zoom-title="pjdhiro が作った、コミュニケーションの流れ図"><img src="../assets/img/emotional-processing-comflow-ja.svg" alt="pjdhiro のコミュニケーションの流れ図。左に記号情報処理、右に感情処理の列があり、どちらも入力・処理・出力の三段に分かれる。中央の上に瞑想とフィードバック、その下に二重拘束がある。処理の段の中ほどを、多様な価値を認める、の枠が囲み、記号情報処理の側に解読・解釈・符号化、感情処理の側に感情メタ認知・心理的境界・感情のありのままの分析・価値・ジレンマ・受容が並ぶ。出力は、記号情報処理がメッセージ、感情処理が情動伝染で、どちらもフィードバックへ戻る。" style="width:100%;height:auto"><figcaption>pjdhiro が作った、コミュニケーションの流れ図。元は英語の図で、文字を日本語にして描き直しました。右上の「拡大する」で、大きく開けます。読み方は下の畳みにあります。</figcaption></figure>

<details><summary>元の英語の図</summary>

<figure class="reader-figure" id="ep-flow-en"><img src="../assets/img/emotional-processing-comflow.png" alt="pjdhiro が作った、英語のコミュニケーションの流れ図。上の日本語の図と同じ並びで、左の列の名は Information Processing、右の列の名は Emotional Processing。" loading="lazy" style="width:100%;height:auto"><figcaption>pjdhiro が作った、元の英語の流れ図。</figcaption></figure>

</details>

<details><summary>図の読み方（Claude の訳と読み）</summary>

括弧の中は、元の英語の図の語です。図は、左の列が記号情報処理（Information Processing）、右の列が感情処理（Emotional Processing）です。どちらも、入力（Input）・処理（Processing）・出力（Output）の三段に分かれています。

**入力**<br>記号情報処理の入力は、メッセージ（Message）です。感情処理の入力は、情動伝染（Emotional Contagion）です。中央の上には瞑想（Meditation）があり、その下のフィードバック（Feedback）へつながっています。

**処理**<br>メッセージと情動伝染は、中央の二重拘束（Double bind。食い違う二つの知らせを同時に受け、どちらに応じても抜け出せない状態）で出会います。その下を、多様な価値を認める（Acknowledging Diverse Values）の枠が囲みます。記号情報処理の側には、解読（Decode）・解釈（Interpreter）・符号化（Encode）が縦に並びます。感情処理の側では、感情メタ認知（Emotional Metacognition）と心理的境界（Personal Boundaries）が、感情のありのままの分析（As-Is Analysis of Emotions）へつながります。解釈と価値（Value）のあいだには、バランスを取る（Achieving Balance）の線が引かれ、価値は、ジレンマ（Dilemmas）を通って、受容（Acceptance）へ進みます。

**出力**<br>記号情報処理の出力はメッセージ、感情処理の出力は情動伝染です。どちらも、図の外側の線でフィードバックへ戻ります。

**両脇の札**<br>左の記号情報処理の側には、意味の解釈・分析力・抽象と具体の思考・発散と収束の思考・アジャイル・実現が、右の感情処理の側には、マインドフルネス瞑想・EI（感情の知能）・心理的安全性・共感が、札として添えられています。

二つの列は、別々に流れるのではなく、二重拘束とバランスの線で交わり、フィードバックで一つの輪に戻る、と読めます。

</details>

</details>

<details class="ps-sub" id="ep-example" open><summary>事例：pjdhiro の場合</summary>

<a id="ep-practice"></a>pjdhiro が実際にどうしているかは、二つの事例のページに分けて置いています。

- 湧いた感情を受け止めて、消化し、渡すまで：「[感情処理のプロセス（私の場合）](emotional-processing-mine.html)」（🚧 工事中）
- 自分や相手の心のいまを見る：「[心の現状分析手法（私の場合）](psyche-asis.html)」。短くまとめたものは「[心の現状分析手法（まとめ）](psyche-asis-summary.html)」

</details>

<a id="ep-links"></a>感情処理の考えは、このサイトのいくつもの読み物に流れ込んでいます。

- プロジェクトの言葉が、定義をそろえてもすれ違うわけ：「[プロジェクトデザイン概論](susumekata.html#コミュニケーションという分からない概念)」
- 先が見えないときに湧く感情：「[不安とは](anxiety.html)」
- 安心が、守りをほどくのか、固めるのか：「[安心とは](anshin.html)」
- チームで思ったことを言えるかどうか：「[心理的安全性とは](psychological-safety.html)」
- 人と関わる力と括られてきたもの：「[人と関わる力は、どう研究されてきたか](interpersonal-abilities.html)」
- このサイトの中心の読み物：「[Love駆動開発と呼びたいもの β](love-driven-dev.html)」
- 感情処理の言葉が、どの頃から出ていたか：「[私というアプリを、読めるようにした一年](love-trajectory.html#lt-before)」
<!--UML:assoc 心の現状分析手法 | 処理の実装例-->
<!--UML:assoc Love駆動開発 | 感情処理の考えが流れ込む-->
<!--UML:assoc 心理的安全性 | 思ったことを言えるか-->

## 発達の段階によって、どう受け取られうるか

<!--CP:stage-reception-->
<!--OPEN-->

🚧 工事中

## 保持論点

<!--CP:open-questions-->
<!--OPEN-->

- 広く曖昧に置いた定義は、これからどう狭まっていくのか。
- どこまで収まれば、感情処理が済んだと言えるのか。
- 周りに迷惑をかけながら進む処理と、処理しきれずに漏れたものは、どこで分かれるのか。
- 記号情報処理と感情処理は、どこで分けられ、どこで分けられないのか。
- 現状を分析する作業の実装例（心の現状分析手法）のほかに、設計する作業や実行する作業では、どんな処理が加わるのか。
- 出力の慈悲は、何を渡すのか。

## このページの作り方

<!--CP:how-made-->

一般の定義は、pjdhiro の見方を芯に、Claude が研究の記述と合わせて書きました。研究の話は、論文の本文で照らしています。紹介をとおして読んだ論は、どの論文の紹介によるかを添えています。このサイトでの使い方は、pjdhiro のブログの「感情処理」のページ（2025-01-14）と、その下のページ、「プロジェクトデザイン」のページ、コミュニケーションの流れ図、用語のページの「性格」の項をまとめたものです。pjdhiro の言葉は、趣旨を変えずに、誤字と表記だけを直しています。

## 出典

<!--CP:sources-->

出典は、章ごとの「出典」の畳みにあります。
