# 心の現状分析手法（私の場合） — 現状分析のフレームワーク、pjdhiro の実践の一事例

<!--文章の決まり：入れ物（id・クラス・印）ごとの文体と組み立ては writing-rules.json。直す前に、触る入れ物の行を読む-->
<!--このページを直したら、同じ作業でまとめのページ（psyche-asis-summary.html）も開いて合わせる。決まりは scripts/reader-psyche-asis-summary-template.html の冒頭のコメント（2026-12-13）-->


<div class="reader-lead glow-card" id="pa-gist"><span class="reader-lead__label">ざっくりいうと</span>
<p>このページは、pjdhiro の見方を Claude がまとめ、目の前の人や自分の心のいまを、pjdhiro が五つの見方で見るやり方を、一つの事例として書いています。</p>
<p>問い：人の心のいまの状態を、pjdhiro はどう見ているのでしょうか。</p>
<p>今のところの答え：初期化する・溶け込むなどの五つの見方を、重ねて使います。</p>
<p>骨格：五つの手順を図と表で見て、この手法の位置を確かめてから、初期化する・溶け込む・照らし合わせる・要因に分ける・力動で見るを一章ずつ見て、狙いと使うときの注意、対処に役立つページへ進みます。</p>
</div>

SWOT や PESTEL のような、プロジェクトの現状分析のフレームワークを探していた方には、別の案内のページがあります。

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="situation-analysis.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">プロジェクトの現状分析の目次 — 手法を、何を見るかで分けて並べる</span><span class="reader-linkcard__sub">PESTEL・ファイブフォース・7S・As-Is・SWOT・BCG と心の現状分析手法を、見る所ごとに並べる（工事中）</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/situation-analysis.html</span></span>
</a>
</div>

<p class="reader-summary__title">概要</p>

<p>扱うのは、高尚な能力ではなく、日々の暮らしで使う、人類に普遍の能力です。</p>
<p>言葉では記述しきれないので、群盲象を評すように、東洋の忍術の書、西洋の精神医学や臨床心理学の研究、幼児の育ちを願うアニメの歌の三つの視点で照らします。<!--出どころ:decisions 2026-12-11--></p>
<p>三つは、pjdhiro が、なるべく相関の少ない、遠く離れたものを選びました。あいだは読む人の類推に任せ、そこを埋める見方は、目次「<a href="interpersonal-skills.html">人間関係のスキルの目次</a>」からたどれます。<!--出どころ:付箋 i20261212033931rgz--></p>
<p>プログラミングにたとえるなら、心に湧いたものを止観で「ソレ」と指さしてオブジェクトにし、型・状態・メッセージ・ライブラリのように分けて記述していく、オブジェクト指向で書くのに似たやり方です（<a href="#pa-oo">狙いと注意の章のたとえ</a>）。<!--出どころ:decisions 2026-12-22--></p>

## 五つの手順

<!--OPEN-->

<a id="pa-steps"></a>はじめに、だれの心を見るかを決めます。自分の心を見るときは、2 を飛ばします。番号は、おおよその順番です。重なることも、戻ることも、飛ばすこともあります。<!--出どころ:decisions 2026-12-29-->

次の図は、五つを、心の層（縦）と、自分と相手（横）の上に置いたものです。縦は、下から、身体や心の信号、感情や認知の処理、思考や言葉と並びます。横は、左が自分（見る側）、右が相手（見る先）です。

<!--FIGURE:psyche-asis-flow-->

図の番号の順に、することを並べます。

<div class="tablefit ks-stack">

| 手順 | すること | 次へ渡すもの | 確かめる問い |
|---|---|---|---|
| 1　[初期化する](#pa-zero) | 見る側の心を、落ち着いた基準に整える。いまの自分の具合を覚えておき、何かが湧いたら、その差を見る。ほかの四つの土台になる | いつもの自分とのずれ | 湧いたものと、それを見ている自分が、少し分かれているか |
| 2　[溶け込む](#pa-merge) | 相手を見るときだけ使う。境を薄くして相手の側で感じ、戻って、自分のものか相手のものかを、仮に分ける。戻れることは、耐性の一つ | 「自分のもの」「相手のものかもしれない」「分からない」の、仮の分け方 | 戻れているか |
| 3　[照らし合わせる](#pa-81) | 発言や行動などの出来事を、性格の型（どの穴を守りたいか）と発達の段階に照らす | 近い状況の候補。一つに限らない | 手がかりまでにとどめているか |
| 4　[要因に分ける](#pa-load) | 心で起きている見えないこと（守りたい穴 → 防衛と制御 → それが自と他のどちらへ向くか）を推測し、内の側（穴・耐性）と外の側（圧）に分ける | 内と外の二つの列 | どちらか一つを原因に決めていないか |
| 5　[力動で見る](#pa-axes) | 4 で分けた要因に力がかかったとき、心がどう動くかを、因子に分けて、その組み合わせで見る。4 が先に要る | どちらへ動きうるかの推測 | 推測と書いてあるか |

</div>

<details><summary>注 — 表の組み立て</summary>

「次へ渡すもの」と「確かめる問い」は、このあとの章の中身から Claude が整理したものです。

</details>

<!--SUMMARY:psyche-asis:embed-->

## この手法の位置 — フローの中と、ほかの分野

<!--OPEN-->

<a id="pa-place"></a>このページが扱うのは、人の心のいまの状態を見ることです。これは、[プロジェクトデザインのフロー](design-flow.html)では、「現状を分析する」に当たります。

<!--FIGURE:psyche-asis-views-->

<details><summary>詳しく — 自他と認知の円に、じかに重ねると</summary>

上の図の五つの見方を、[能動・受動と Falling を、自他と認知の円に置く](self-stage-circle.html)の円に重ねると、次のようになります。骨組み（軸・層・止観する私・入力と出力の矢印）は、[デザインフロー](design-flow.html)の円の図と同じです。

<!--FIGURE:psyche-asis-circle-->

- 番号は、その見方を**使う所**です。矢印は、**見る先**（対象）です。番号と矢印は、見方ごとに色を分けています。見る先の頭・心は自分の頭・心で、相手の頭・心は環境の側に入ります。
- **1 初期化する**は、止観する私が使い、心と頭を見ます。
- **2 溶け込む**は、心が使い、相手と、自分の心と頭を見ます。−i から相手までの円弧の外に、元の円の同一化の青緑の破線（境目が開く）を引いています。相手を見るときだけ使います。
- **3 照らし合わせる・4 要因に分ける・5 力動で見る**は、頭が使い、心と相手（環境）を見ます。

</details>

五つの見方を、プログラミングのクラスにたとえて、一つのクラスが持つ操作として描くと、次の図になります。使うのは、分析する人です。

<!--UML:operations 心の現状分析手法 | 分析する人 | このページ | | 案内だけ-->

<!--FIGURE:psyche-asis-uml-->

<div class="reader-lead" id="pa-aim"><span class="reader-lead__label">広がり</span>
<p><strong>ほかの分野では：</strong>人と関わる場面の現状分析に使うやり方です。起業家や経営者、それを支えるコンサルタントが、今の姿（As-Is）とありたい姿（To-Be）を並べて差を見るとき、このやり方は As-Is の側で、SWOT や ファイブフォースのような事業や市場を見るフレームワークに、関わる人と自分の心のいまを見る一つとして足して使えます。To-Be の側では、描いたありたい姿に、見る側の私欲が曇りとして混ざっていないかを確かめるときにも、同じ見方が働くかもしれません（<a href="#pa-caution">狙いと注意の章</a>の、行き過ぎにブレーキを踏むようなとき）。</p>
<p>差を埋める段では、関わる人が変化をどう受け止めるかを見て、<a href="#pa-response">分析のあとの対処</a>（受容する・不安とともにあることを支える）へつなぐときにも使えるかもしれません。今の姿とありたい姿を並べる見方そのものは、<a href="situation-analysis.html#今の姿とありたい姿を並べる">プロジェクトの現状分析の目次：今の姿と、ありたい姿を並べる</a>にあります。<!--出どころ:decisions 2026-12-21--></p>
<p>プロジェクトマネジメントでいう人間関係のスキル（PMBOK ガイド第 7 版の 2.2.4.4）に当たり（<a href="what-is-interpersonal-skills.html">人間関係のスキルとは</a>）、<!--出どころ:decisions 2026-12-12-->デザイン思考でいう共感の、pjdhiro のやり方でもあります（<a href="empathy.html">共感とは</a>）。<!--出どころ:decisions 2026-12-12-->起業家の意思決定の論であるエフェクチュエーションには、それを実際にやるときに要る、心を観る知識としてつながります（<a href="psyche-effectuation.html">エフェクチュエーションを実際にやるときの、細かな知識</a>）。<!--出どころ:decisions 2026-12-14--></p>
<p>成人の発達の研究では、キーガンが、いまの西洋の文化を一つの学校と見て、親になること・パートナーであること・働くこと・多様になる社会で生きることを、ほとんどの大人が同時に取っている科目にたとえ、大人の生活の隠れたカリキュラムと呼びました。人と関わる場面は、そのどの科目にも出てきます（<a href="comprehension-debt.html#cd-kegan">理解負債の読み物の「キーガンが見た、大人の暮らしの課題」</a>）。<!--出どころ:付箋 i2026121709071619z--></p>
<p><strong>このサイトの論では：</strong>pjdhiro は、この手法を Love駆動のコミュニケーションと見ています。自己刷新という開発でもあり、他者との組織開発でもあり、創造の縁の段階でもある、と見ています（<a href="love-driven-dev.html">Love駆動開発</a>・<a href="../cs/">創造の探索</a>）。<!--出どころ:付箋 i20261212040447hpy-->頭で扱う記号や情報も、信頼という感情に乗って流れているのかもしれません（<a href="knowledge-trust.html">知への信頼とは</a>）。<!--出どころ:decisions 2026-12-11--></p>
</div>

<div class="reader-lead"><span class="reader-lead__label">注意</span>
<p>このページは、診断の手引きでも、人を判定する手順書でもありません。分からないまま、感じてしまっていて、なってしまっている。そういう状態の細部に気づいたり、分けて明らかにしたりするための、ヒントとして使ってください。<!--出どころ:発言 2026-12-11--></p>
</div>

## pjdhiro は、見る側の心を初期化する — 止観

<!--OPEN-->

<!--UML:on 見る側の心-->

<a id="pa-zero"></a>一つめは、見る前の、見る側の準備です。

### 止観とは

止は心の動きを静めること、観はものごとをありのままに観ることです。

<a id="pa-feel"></a>pjdhiro は、感じているものを、ただ感じ、それが在ることを確かめています。

<strong>pjdhiro の体験：</strong>足裏が床に触れる感覚、呼吸とともに動く内臓、顔に触れる空気、浮かぶ思考や感情――これらをただ感じ、「それが在る」という事実を確認します。雑念が生じた場合も、それを受け入れた上で再び意識を元に戻します。<!--出どころ:発言 2025-01-12-->

座っているときに限らず、日常の行動中や夢の中でも、感覚や感情を心で眺めるようにしていた、と pjdhiro は書いています。<!--出どころ:発言 2025-01-12-->

手順にすると、「<!--HOWTO:shikan.calm-->」と「<!--HOWTO:shikan.observe-->」の二つになります。

### たとえると

pjdhiro は、止観を三つのものにたとえています。<!--出どころ:発言 2026-12-11-->

- **C 言語の bzero() 関数**：メモリーの領域を、すべて 0 で埋める
- **黒板**：背景が一定なので、白い線が目立つ
- **静かな海面**：一か所だけ立った白波にも、すぐ気づける

<details><summary>忍術では</summary>

<strong>pjdhiro の見方：</strong>止観と忍術の正心は、似ていると解釈しています。私欲も指させると、心の曇りが分かります。その欲という曇りを取り除けると、可能になる問題解決の方法があります。<!--出どころ:発言 2026-12-11-->

『萬川集海』は、忍術をまとめた伝書です。所蔵する国立公文書館の解説では、藤林保武が延宝 4 年（1676）に、古今の例を加えて集大成したものです（<a href="https://www.digital.archives.go.jp/item/4465133">国立公文書館の解説と写本の画像</a>）。

この本は、忍術の根本に、正心の巻を置いています。

- 「忍の本は正心」と書く。術そのものは末で、本は心のほう
- 正心とは、仁義忠信を守ること。忍の術を、私欲のために使わない
- 私欲が薄れていくと、道の心（道心）が、雲の晴れた月のように、明らかに現れる

（<a href="https://www.digital.archives.go.jp/item/4465135">正心の巻の写本の画像</a>）

仁義忠信は、儒学の語です。一般には、次のように読まれています。

- **仁**：人の心。人の苦しみを見過ごせない心が、仁の芽
- **義**：人の路。自分の不善を恥じ、人の不善を憎む心が、義の芽
- **忠**：己を尽くすこと
- **信**：実をもってすること。偽らないこと

（仁と義の「人の心」「人の路」は<a href="https://ctext.org/mengzi/gaozi-i">『孟子』告子上</a>、「芽」（端）は<a href="https://ctext.org/mengzi/gong-sun-chou-i">『孟子』公孫丑上</a>、義の芽の羞悪の読みは朱子の<a href="https://www.chineseclassic.com/13jing/montzu/monzu03.htm">『孟子集注』公孫丑上</a>の注、忠と信は朱子の<a href="https://zh.wikisource.org/wiki/論語集註_(四庫全書本)/卷01">『論語集註』学而</a>の注）

<strong>pjdhiro の見方：</strong>仁は思いやり、義は道徳・規範のことだと思います。そこだけでも十分そうですが、さらに忠信がつくのは、利己的で世俗的な欲を離れて、自分の命や我が子のような、本当に大切な物事に尽くしたいという、諦念や受容の状態が必要なのだと思います。<!--出どころ:発言 2026-12-11-->

正心の条の原文（翻字）は、「忍術の伝書に書かれた、心の持ち方」に並べています。忍の本と正心の定義は<a href="ninja-mind.html#nm-bansen-2-4l">正心の巻の初めの条</a>、雲の晴れた月のたとえは<a href="ninja-mind.html#nm-bansen-2-18r">私欲が薄れると道心が現れる条</a>です。

</details>

### 止観と、メタ認知

止観とメタ認知は、かなり近い概念だと、pjdhiro は見ています。<!--出どころ:発言 2026-12-11-->

pjdhiro は、この分析の土台を、メタ認知に置いています。<!--出どころ:発言 2026-12-10-->

- まず、自分が感じていること、思ったことを指さすように観る
- その上で、起きていることを、知的に、記号・情報・知識として扱う

ここでいうメタ認知は、自分の心の動きを、外から眺めるように対象として捉える力です。[どこまで捉えられるかは、発達の段階で違う](self-stage-circle.html)、と pjdhiro は見ています。自分の感情を指さすにも、ある程度この力が要ります。この力は止観で鍛えられ、止観で静めた心の中で、自分の心の動きに気づけるようになる、とも pjdhiro は見ています。<!--出どころ:decisions 2026-12-11-->

<details><summary>臨床では — 脱中心化</summary>

認知行動療法とマインドフルネスの研究は、自分の考えや感じを少し外から見る位置へ移る力を、脱中心化と呼びます。バーンスタインらは、これを、気づく・自分と同じものと見なさなくなる・考えの内容に反応しすぎなくなる、の三つの過程に分けるモデルを提案しています。

このページでは、見る自分と、見られる考えや感じを分ける所を重ねて見ています。同じものではありません。

出典：[Bernstein, Hadash, Lichtash, Tanay, Shepherd & Fresco (2015)](https://doi.org/10.1177/1745691615594577) *Perspectives on Psychological Science* 10(5):599–617（[PMC の著者稿](https://pmc.ncbi.nlm.nih.gov/articles/PMC5103165/)で本文を確認。要旨、表 1・表 2、脱中心化と認知的距離化の節）

</details>

<details><summary>臨床では — メンタライジング</summary>

ベイトマンとフォナギーは、メンタライジングを、自分と人を、心の状態から理解していく営みと書いています。二人は、この力が、早い時期の人との関係の質に根ざして育つ、と考えています。境界性パーソナリティ障害では、この力が人との関わりの中で揺らぎやすく、強い苦しさの中、とくに人を失う、または失いそうだという苦しさの中で、消えたように見えやすい、とされます。

このページでは、自己の対象化の力が育ちで違い、強い苦しさの中で働きにくくなる所を重ねて見ています。同じものではありません。

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="metacognition.html#mc-labeling">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">メタ認知とは：感情に名前を付ける、どこまで細かく見分ける</span><span class="reader-linkcard__sub">感情に名前を付けると何が起きるか</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/metacognition.html#mc-labeling</span></span>
</a>
</div>

出典：[Bateman & Fonagy (2010)](https://doi.org/10.1002/j.2051-5545.2010.tb00255.x) "Mentalization based treatment for borderline personality disorder", *World Psychiatry* 9(1):11–15（[PMC の本文](https://pmc.ncbi.nlm.nih.gov/articles/PMC2816926/)で確認。pp.11–12、節「What is mentalization?」と「Mentalization based treatment」）

</details>

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="shikan.html#sk-pjdhiro">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">止観とは：pjdhiro の止観は、0 にそろえて 1 を見に行く</span><span class="reader-linkcard__sub">止観の定義と来歴、瞑想を bzero() と海にたとえる pjdhiro の節。0 は心を無にした状態ではないことも読めます</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/shikan.html#sk-pjdhiro</span></span>
</a>
</div>

心を静かにしておくと、そこに起きる変化が分かりやすくなります。変化が分かれば、何が起きているかを推測する手がかりが得られます。次の章からは、その静めた心で見ていきます。<!--出どころ:発言 2026-12-11-->

<aside id="pa-listen-1" class="reader-listening glow-card" aria-labelledby="pa-listen-1-title">
  <h3 id="pa-listen-1-title" class="reader-listening__title">あわせて聴きたい</h3>
  <p>心の波をとらえる魔法</p>
  <iframe class="reader-listening__audio" src="https://open.spotify.com/embed/track/2rH4mBejCYWx3cIVgFLWO8" title="Spotifyで聴く 池田彩「Alright!ハートキャッチプリキュア!」" width="100%" height="152" loading="lazy" allow="encrypted-media; fullscreen; picture-in-picture" allowfullscreen></iframe>
</aside>

## pjdhiro は、相手に溶け込む — 自他の境を薄くする

<!--OPEN-->

<!--UML:on 相手-->

<a id="pa-merge"></a>二つめは、相手に溶け込むことです。

<strong>pjdhiro の見方：</strong>初期化した心で、自分と相手の境を薄くして、相手と融合するように感じます。情動伝染や、母子未分離や転移、ラポールの形成と呼ばれるようなことだと思います。<!--出どころ:発言 2026-12-11-->

<a id="pa-contagion"></a>人の感情が移ってくることに pjdhiro が目を向けたきっかけの一つは、東日本大震災の復興の現場での体験です。高い負荷の中にいる人たちに囲まれて、めまいやふらつきを覚えた、と書いています。<!--出どころ:発言 2025-01-14-->

<strong>pjdhiro の体験：</strong>特に印象的だったのは、自分の思考とは全く異なる感情が湧き上がってくる瞬間です。それらの感情は、まるで他人から流れ込んでくるかのように自然に侵入してきました。<!--出どころ:発言 2025-01-14-->

気づかぬうちに「私が悲しい」になっていて、後から気づくこともある、と pjdhiro は話しています（「[共感とは](empathy.html)」の冒頭の体験）。

この章は、相手の心を見るときだけの段です。自分の心を見るとき（自己分析）は、この章を飛ばして、次の章へ進みます。

### 溶け込み、戻って、分けて見る

- いったん溶け込み、相手の側で感じる
- あとで戻り、自分の感じと相手の感じを分けて見る
- 溶け込んでも戻れることが、耐性の一つ（[耐性に重なるもの](#pa-load)の「自分と他人の境を、どこまで分けられているか」）

実際には、感じながら分けることと、あとで振り返って分けることが、同時に進みます。ここでは簡単のために順に書いています。<!--出どころ:発言 2026-12-11-->

<details><summary>注 — どうやって溶け込むか</summary>

溶け込むことにやり方があるとしても、まだ言葉で記述できません。pjdhiro の場合、できるのは、溶け込んでいるかどうかに注意を向けることくらいです。溶け込むことは、なってしまうことに近く（<a href="empathy.html#em-merge">共感とは：溶け込んでしまう</a>）、それが起きているかを、止観で確かめています。<!--出どころ:発言 2026-12-31-->この章に書いてあるのは、溶け込んでいるときの感じ方と、そのあとの分け方です。

</details>

自分の感じと相手の感じを分けるとき、pjdhiro は次のようにしています。

<strong>pjdhiro のやり方：</strong>私は、止観と睡眠夢で、自分の内側から湧くものを蓄積で持ちます。リストというかデータベースのように。他者といるときに、その時だけイレギュラーなものが湧いたら、自分の内側から湧いたのか、他者から侵入されたものかを一度疑うようにしています。もちろん、それを確かめることはできません。<!--出どころ:発言 2026-12-23-->

瞑想を続けた先で起きた変化の一つを、pjdhiro はこう書いています。

<strong>pjdhiro の体験：</strong>他者からの影響を識別し、「依存」のような感情に巻き込まれている際の距離の取り方を意識するようになりました。<!--出どころ:発言 2025-01-12-->

<details><summary>忍術では</summary>

『萬川集海』の陽忍の巻には、相手と近しくなる教えと読める条があります。陽忍は、姿を隠して忍び込む術（陰忍）と違い、姿を見せたまま、知恵で相手の中へ入る術です。

- 相手の好むことを察する
- その好む道を通して、交わりを厚くする
- 少しずつ、心の底を聞いていく

この条は、敵に仕えている人を味方の忍びにする術（身虫の術。次の章で紹介します）の中にあります。ここでは、相手と交わりを厚くする所だけを見ます（<a href="https://www.digital.archives.go.jp/item/4351711">陽忍の巻の写本の画像</a>）。

<strong>pjdhiro の見方：</strong>溶け込むは、まさにこれだと思います。好むは、<a href="falling.html">Falling</a> に近いもの。心の底は、無意識の固着のようなものです。<!--出どころ:発言 2026-12-11-->

相手の心の油断から入ること（<a href="ninja-mind.html#nm-shoninki-ten-23l">『正忍記』の条</a>）や、化けて商工の人に交わるときに心を温和に持つこと（<a href="ninja-mind.html#nm-ninpiden-26r">『忍秘伝』の条</a>）の原文（翻字）は、「忍術の伝書に書かれた、心の持ち方」に並べています。

</details>

<details><summary>臨床では — 共感の「かのように」</summary>

心理療法家のロジャーズは、共感を、相手の内側の世界を自分のもののように感じながら、「かのように」を決して失わないこと、と書きました（1957 年）。神経科学のデセティとジャクソンも、相手と感情を分かち合うことと、一時的に相手と重なっても、自分と相手を取り違えないことを、共感の成分に挙げています（2004 年）。

ロジャーズは、感じている最中にも、自分と相手の区別を保つことを大事にしました。pjdhiro のやり方と重ねて見ているのは、自分の感じと相手の感じを分けて扱う所です。<!--出どころ:発言 2026-12-11-->

出典：[Rogers (1957)](https://doi.org/10.1037/h0045357) "The necessary and sufficient conditions of therapeutic personality change", *Journal of Consulting Psychology* 21(2):95–103（2007 年の再録を打ち直した、授業の頁に置かれていた写しで読んだ。[Wayback の記録](https://web.archive.org/web/20160129172525/http://www.shoreline.edu/dchris/psych236/Documents/Rogers.pdf)、元は Shoreline Community College の授業の頁。写しの p.4）／[Decety & Jackson (2004)](https://doi.org/10.1177/1534582304267187) "The functional architecture of human empathy", *Behavioral and Cognitive Neuroscience Reviews* 3(2):71–100（デセティのシカゴ大学の頁にあった誌面の版の [Wayback の記録](https://web.archive.org/web/20060517100302/http://home.uchicago.edu:80/~decety/publications/Decety_BCNR_2004.pdf)で本文を確認。pp.74–75）

</details>

### 自他の境と、共感

溶け込むことを「共感」と呼ぶかどうかは、「共感」をどの広さで使うかで変わります（「[共感は、広くも狭くも定義されてきた](empathy.html#em-width)」）。同じ出来事を、共感と呼ぶ人と、巻き込まれと呼ぶ人もいます（「[誤解は、どこで生まれるのか](empathy.html#em-misunderstanding)」）。深く溶け込むことと、自分と相手の境がはっきりしていることの、両方がある共感は、「[溶け込んで、抱持する共感](empathy-holding.html)」と名を付けて、別のページに置いています（工事中）。

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="self-other-boundary.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">自他境界とは</span><span class="reader-linkcard__sub">溶け込んだあと、自分の感情と人の感情を分けるときに</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/self-other-boundary.html</span></span>
</a>
<a class="reader-linkcard glow-link" href="empathy-holding.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">「溶け込んで、抱持する共感」とは</span><span class="reader-linkcard__sub">深く溶け込むことと、自分と相手を見分けることの、両方がある共感（工事中）</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/empathy-holding.html</span></span>
</a>
</div>

相手の心を見るときは、溶け込んで感じ、分けて見たものを、次の章の表と照らし合わせます。

<aside id="pa-listen-2" class="reader-listening glow-card" aria-labelledby="pa-listen-2-title">
  <h3 id="pa-listen-2-title" class="reader-listening__title">あわせて聴きたい</h3>
  <p>心にふれる魔法</p>
  <iframe class="reader-listening__audio" src="https://open.spotify.com/embed/track/5hdV3SdDnisJEd7rEhUZyD" title="Spotifyで聴く 北川理恵「ヒーリングっど♥プリキュア Touch!!」" width="100%" height="152" loading="lazy" allow="encrypted-media; fullscreen; picture-in-picture" allowfullscreen></iframe>
</aside>

## pjdhiro は、出来事を、性格と発達に照らし合わせる — エニアグラムを軸に

<!--OPEN-->

<!--UML:on 発言や行動などの出来事-->

<a id="pa-81"></a>三つめは、発言や行動などの出来事を、性格と発達の見方に照らし合わせることです。

<strong>pjdhiro の見方：</strong>有効と思うものは、いくつかあります。たとえば、発達の段階を見る成人の発達理論、性格を見るパーソナリティ障害の分け方です。おそれや心の守り方を見ます。一つだけと言われたら、統合的なリソのエニアグラムを選びます。それをヒントに、大まかに範囲をカバーするように対処します。<!--出どころ:発言 2026-12-11-->

pjdhiro が使う本と、使い分けです。

- 使うのは、リソとハドソンの『新版 エニアグラム【基礎編】』（高岡よし子・ティム・マクリーン訳、KADOKAWA。<a href="https://www.amazon.co.jp/dp/4041073170">書誌</a>）の一冊
- エニアグラムは、解説書によって使い勝手が違う
- 日本語で読める本の中では、この本の、性格・気質（九つの型）と段階・状態（九つのレベル）を掛けた表が、最も使い勝手がよかった。プロジェクトの現場に一冊だけ持ち込めるなら、この本を選ぶ<!--出どころ:発言 2026-12-11-->






### <span class="toc-sec"></span>九つの型 × 九つのレベル ＝ 81 の状況

pjdhiro は、出来事を、リソのエニアグラムの 81 の状況と照らし合わせます。近い状況は、一つに限りません。<!--出どころ:発言 2026-12-11-->

<div class="tablefit cols-2">

| 並び | 何の違いか |
|---|---|
| 九つの型 | 心が無意識に守ろうとする弱いところ（守りたい穴）が、どれか |
| 九つのレベル | 守りへの囚われの強さ。下がるほど防衛的・反応的・自動的になり、上がるほどゆるむ |

</div>

下の表の、升の題と「現れ方」は、このサイトが作った見本です。本の説明を写したものではありません。

<div class="ennea-grid" data-ennea-grid="../src/content/enneagram-81.json"><noscript><p><a href="enneagram.html#型の中の健全さの九つのレベル">81 升の表は、エニアグラムとはのページにもあります。</a></p></noscript></div>

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="enneagram.html#型の中の健全さの九つのレベル">
<img class="reader-linkcard__thumb" src="../assets/ogp/enneagram.png" alt="" width="1200" height="630" loading="lazy">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">エニアグラムとは：型の中の、健全さの九つのレベル</span><span class="reader-linkcard__sub">九つの型の表と、レベルが下がるほど囚われが強まる、という説明の出どころ</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/enneagram.html#型の中の健全さの九つのレベル</span></span>
</a>
</div>

### <span class="toc-sec"></span>簡易版として — 発達の段階を見る

リソのエニアグラムを詳しく試すには、本が要ります。そこで、簡易版として、クック＝グロイターの自我の発達段階を紹介します。<!--出どころ:decisions 2026-12-14-->エニアグラムの型やレベルとは別の物差しで、一つずつ対応するものではありません。pjdhiro は、発達の段階ごとの認知の特徴が、恐れの現れとして性格のようにも見えるので、段階で恐れを分ける見方も役に立つと見ています。<!--出どころ:発言 2026-12-10-->

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="developmental-stages.html#ds-threat" data-peek-remote>
<span class="reader-linkcard__body"><span class="reader-linkcard__title">自我の発達段階とは：段階ごとの、不安と防衛</span><span class="reader-linkcard__sub">発達の段階ごとに、何が脅威に見え、どう守るかを一枚の表で。小窓で開き、詳しい章へのリンクも付いています</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/developmental-stages.html#ds-threat</span></span>
</a>
<a class="reader-linkcard glow-link" href="stage-descriptions.html#段階の特徴">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">クック＝グロイターの段階の記述：段階の特徴</span><span class="reader-linkcard__sub">自我の発達の段階ごとの短い要約と、原典の頁の案内</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/stage-descriptions.html#段階の特徴</span></span>
</a>
</div>

### <span class="toc-sec"></span>照らし合わせは、手がかりまでにとどめる

<strong>pjdhiro の見方：</strong>分析の精度は詰めません。医師ではないので、目的が違います。<!--出どころ:発言 2026-12-11-->

- 分析を細かくしても、問題解決には寄与するとは限りません。分析・解釈よりも、受容・包摂・共感のほうが、効くことが多いようです。プロジェクトでは、医師のように診断することが目的となる場合よりも、長期的な相手の変容や、短期的な対処が目的となることが多いためです<!--出どころ:発言 2026-12-11-->
- 段階も性格も、ゼロかイチかでくっきり分かれるものではなく、スペクトラムで、強弱もあります。照らし合わせて分かるのは、手がかり程度です。その可能性の範囲をカバーするように対処します<!--出どころ:発言 2026-12-10-->

<details><summary>さらに — 忍術・臨床・ほかの見方</summary>

ここから先は、補いです。忍術の書との重なり、臨床の研究、パーソナリティ障害の分け方、三つを重ねて使うときのイメージ、出典を、畳みに分けて置いています。

<details><summary>忍術では</summary>

<strong>pjdhiro の見方：</strong>81 の表で、心の隙と呼べそうな欲と恐れを見抜きます。それに対する防衛も含めて、対処や問題解決に役立てます。忍術の身虫の術のように隙を見ますが、使い方はホワイトハッカーのように、守るためです。<!--出どころ:発言 2026-12-11-->

身虫の術は、『萬川集海』の陽忍の巻（前の章の「忍術では」）にある術です。

- 身虫の術は、敵に仕えている人を、味方の忍びにする術。腹の中の虫が、その身を食うのにたとえた名
- その前に、誰ならそうできるかを見定める八か条を置く。主君を恨む人、欲の深い人などが並ぶ
- 八か条はおおよそのもので、その人の心の底を考えて、謹んで定めよ、と結ぶ

（<a href="https://www.digital.archives.go.jp/item/4351711">陽忍の巻の写本の画像</a>）

</details>

<details><summary>臨床では — エニアグラムとパーソナリティ障害</summary>

エニアグラムに近い九つの型の模型と、パーソナリティ障害の関わりを、数で調べた研究があります。パーソナリティ障害と診断された外来の 117 人では、九つの気質の型の得点のどれもが、少なくとも一つの障害の得点（障害ごとの該当項目の合計）と有意に相関しました（ユルマズたち 2016 年。型の模型は、著者たちがエニアグラムから組み直したもの）。精神科の外来に通う人の家族と大学生のうち、自己申告で精神疾患の無い 203 人では、型と、障害ごとに特有とされる信念との関わりが、組み合わせによって違う向きに出ました。たとえば、型の得点の組と信念の得点の組がいちばん強く結びつく組み合わせ（正準相関の第一関数）では、主に型 3・8、次いで型 5 が、境界性と依存性の信念とは逆の向きに、シゾイドの信念とは同じ向きに関わりました（アクチャたち 2024 年）。

対応を確かめる研究は、まだ少ないです。型の測り方についても、研究の総説は、質問紙の信頼性はほどほどにあるが、妥当性にはまだ慎重でいるべきだ、とまとめています（サットン 2012 年）。このページでは、エニアグラムを、診断のためでなく、心の概念を人と分け合う枠として使っています。

出典：[Yilmaz, Gencer, Unal, Palanci, Kandemir, Selcuk & Aydemir (2016)](https://doi.org/10.5350/DAJPN2016290102) *Düşünen Adam The Journal of Psychiatry and Neurological Sciences* 29(1):15–28（[雑誌の公開の PDF](https://dusunenadamdergisi.org/storage/upload/pdfs/1585659367-en.pdf) で確認。対象と得点の出し方は Method pp.17–18・Table 1 p.18・結論 p.25・エニアグラムから組み直したことは文献 11 p.26）／[Akça, Ilgın, Şahin Çam & Yanartaş (2024)](https://doi.org/10.5455/pbs.20240923031422) *Psychiatry and Behavioral Sciences* 14(4):132–139（出版社の公開の PDF で確認。要旨 p.132、対象の選び方は Method、正準相関の第一関数 pp.135–136、自己申告による除外を限界に挙げるのは p.138）／[Sutton (2012)](https://repository.mmu.ac.uk/articles/journal_contribution/But_Is_It_Real_A_Review_of_Research_on_Enneagram/32436168) *Enneagram Journal* 5:5–20（大学の機関リポジトリの著者稿で本文を確認。稿の p.10）

</details>

<details><summary>臨床では — 防衛の成熟</summary>

精神科医のヴァイラントは、防衛を、病の重さの並びだけでなく、人格の成熟の並びの上にも置いています。未熟な防衛は思春期に多く、何十年かをかけて、成熟したものへ移りえます。

このページでは、段階ごとに何が脅威に見え、どう守るかが違う所を重ねて見ています。同じものではありません。

出典：[Vaillant (2011)](https://doi.org/10.31887/DCNS.2011.13.2/gvaillant) *Dialogues in Clinical Neuroscience* 13(3):366–370（[PMC3182012](https://pmc.ncbi.nlm.nih.gov/articles/PMC3182012/) の本文で確認。要旨・節「Classification of defenses」）

</details>

<details><summary>ほかの見方 — パーソナリティ障害の分け方で、性格を見る</summary>

精神医学のパーソナリティ障害の分け方も、補助に使います。<!--出どころ:発言 2026-12-10-->分け方には、型で分ける見方と、重さで分ける見方があります。

- **型**：アメリカ精神医学会の DSM-5 は、パーソナリティ障害を十の型に分けて並べる
- **重さと特性**：世界保健機関の ICD-11 は、型で分ける分類をやめ、自分と対人の働きの障害の重さで分類し、目立つ特性の領域は、必要に応じて付け加える（付け加えるかは任意）
- **重さの上に型**：精神分析の流れでは、人格の組織化の水準（重さ）の上に、型を並べて見る（カーンバーグのモデル、精神分析の側の診断の手引き PDM）

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="personality.html#パーソナリティ障害の分類も型から重さと特性を組み合わせる分け方へ">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">性格とは：パーソナリティ障害の分類も、型から、重さと特性を組み合わせる分け方へ</span><span class="reader-linkcard__sub">DSM-5 の十の型、代わりの案のモデル、ICD-11 の重さと特性の分類</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/personality.html#パーソナリティ障害の分類も型から重さと特性を組み合わせる分け方へ</span></span>
</a>
<a class="reader-linkcard glow-link" href="defense-mechanisms.html#重さの水準とその上に並ぶ型">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">心理的防衛機制とは：重さの水準と、その上に並ぶ型</span><span class="reader-linkcard__sub">人格の組織化の水準の上に、パーソナリティ障害の型を並べる見方</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/defense-mechanisms.html#重さの水準とその上に並ぶ型</span></span>
</a>
</div>

</details>

<details><summary>臨床では — 型は変わりにくく、重さは変わりうる</summary>

ICD-11 のパーソナリティ障害の分類を紹介した論文は、次のように書いています。

- **重さ**（自分と対人の働きが、どのくらい損なわれているか）は、時とともに揺れやすい
- **特性の型**（どんな傾向が目立つか）は、それに比べて安定している
- 人は、おおむねその人のまま。うまくいった治療は、その人のままで、周りに合わせやすくなるのを助ける

エニアグラムでも、型（その人らしさ）と、健全さのレベル（いまの状態）を分けて見ます。型は変わりにくく、状態は動く、という所が重なります。同じものではありません。

出典：[Bach & First (2018)](https://doi.org/10.1186/s12888-018-1908-3) *BMC Psychiatry* 18:351（[PMC6206910](https://pmc.ncbi.nlm.nih.gov/articles/PMC6206910/) の本文で確認。要旨・節「Background」「Application of severity and traits in clinical treatment」）

</details>

<details><summary>補足 — 三つを重ねて使うときのイメージ</summary>

三つを重ねて使うときのイメージに近いものとして、次のページもあります。<!--出どころ:発言 2026-12-10-->

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="fear-stages-use.html#守りたい穴ごとに同じ言葉はどう聞こえるか">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">恐れの見取りを、使うときに確かめること：守りたい穴ごとに、同じ言葉はどう聞こえるか</span><span class="reader-linkcard__sub">同じ言葉が、穴ごとにどう届くかを試しに組んだ表。強い圧のもとで前の反応に戻るときの仮説も、同じページにあります</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/fear-stages-use.html#守りたい穴ごとに同じ言葉はどう聞こえるか</span></span>
</a>
</div>

</details>

<details><summary>出典</summary>

原典は、ほかの読み物で本文を確かめたものを引いています。型を守りの型とする説明＝アレクサンダーとシュニプケの解説／下がると防衛的になり、上がると囚われがゆるむ＝The Enneagram Institute「How the Enneagram System Works」の「The Levels of Development」の節（この二つは、上のカードの「エニアグラムとは」に訳と出典）／レベルは日ごと刻々と上下する＝Riso & Hudson (1996) 第 13 章 p.421（「恐れの種類とは」に出典）

</details>

</details>

照らし合わせると、出来事を、どの恐れが、どのくらいの囚われの強さで出ていそうか、と仮に読めます。次の章は、その読みを内と外の要因に分けます。

<aside id="pa-listen-3" class="reader-listening glow-card" aria-labelledby="pa-listen-3-title">
  <h3 id="pa-listen-3-title" class="reader-listening__title">あわせて聴きたい</h3>
  <p>抱えたまま見つめる魔法</p>
  <iframe class="reader-listening__audio" src="https://open.spotify.com/embed/track/7FtQ4yjPW12zDW76W2uCRR" title="Spotifyで聴く 宮本佳那子「We can!! HUGっと!プリキュア」" width="100%" height="152" loading="lazy" allow="encrypted-media; fullscreen; picture-in-picture" allowfullscreen></iframe>
</aside>

## pjdhiro は、現象を内部要因と外部要因に分ける — 穴・圧・耐性

<!--OPEN-->

<!--UML:on 現象-->

<a id="pa-load"></a>四つめは、現象を、内部要因と外部要因に分けることです。ここが分析の芯です。pjdhiro は、恐れの種類や耐性を内部要因、環境などを外部要因と見ています。SWOT 分析が、組織の内と外を分けて見るのに似ています。<!--出どころ:発言 2026-12-10-->分けたうえで、いま心の中で何が起きているかを推測します。手がかりは三つです。

### 穴・圧・耐性

<div class="tablefit cols-3" id="pa-inout">

| 手がかり | 内か外か | 何か |
|---|---|---|
| 穴 | 内部要因 | 心が無意識に守ろうとする弱いところ。それが守れないことを、恐れと見る。前の章の型は、どの穴をいちばん強く守るかの違い |
| 耐性 | 内部要因 | 一つの力でなく、いくつもの事柄が重なったもの（pjdhiro の見方） |
| 圧 | 外部要因 | 環境から、ストレスのように心にかかる負荷 |

</div>

<details><summary>臨床では — ストレス脆弱性モデル</summary>

ストレス脆弱性モデルは、統合失調症の見方として出されたものです（ズービンとスプリング、1977 年）。統合失調症の不調の時期がいつ来るかを、その人の崩れやすさ（脆弱性）と、そのときにかかる負荷の組み合わせで説明します。脆弱性には、生まれつきの分と、育ちや出来事で身についた分があります。出来事のストレスがその人の閾（しきい）を超えると、不調の時期が来やすくなります。ストレスが閾の下に戻ると、その時期は終わる、とモデルは仮定します。心理教育では、バケツにたとえられます。不調の理由を、人の欠けの側だけに置いてしまう、という批判もあります。

このページでは、内部要因と外部要因を掛け合わせる所を重ねて見ています。同じものではありません。

出典：[Zubin & Spring (1977)](https://doi.org/10.1037/0021-843X.86.2.103) *Journal of Abnormal Psychology* 86(2):103–126（共著者のスプリングが上げた誌面の写しで確認。109–110 頁と図 2）／バケツのたとえと批判は [Demke (2022)](https://doi.org/10.3389/fsoc.2022.833987) *Frontiers in Sociology* 7:833987（[PMC9168073](https://pmc.ncbi.nlm.nih.gov/articles/PMC9168073/) の本文で確認。要旨・節「Introduction」「Psychoeducation」「Discussion」）

</details>

<!--HOWTO-ITEM:psyche-asis.factors-->

### 耐性に重なるもの

pjdhiro は、次のような事柄を挙げています。<!--出どころ:発言 2026-12-10-->

- 止観が、どこまでできるか
- 自分と他人の境を、どこまで分けられているか（[溶け込んでも戻れるか](#pa-merge)）
- 固着が、どのくらい強いか
- 体力や体調
- 負荷を外へ逃がす力<!--出どころ:発言 2026-12-12-->
- 家庭や趣味のような、回復の機会（外部環境への発散）<!--出どころ:発言 2026-12-12-->

<details><summary>忍術では</summary>

『萬川集海』の忍術問答は、忍の名の謂れを、「刄ノ心」と書くことに求めます。その根本は、心を一つにして堅く正しく保つことで、刃が堅く鋭いようなものだ、と書きます（<a href="ninja-mind.html#nm-bansen-1-22r">翻字</a>）。心が鈍く柔らかいと、敵に近づくときに臆して、謀が行えない。近づけても、心が落ち着かず、言葉が騒がしくなり、謀が外に表れる、とも書きます（<a href="ninja-mind.html#nm-bansen-1-22l">翻字</a>）。

忍ぶことは、正心の巻にも出てきます。

- 命は主君に預けたものなので、自分を踏みつけ打つ者がいても、堪忍せよ、と書きます。小さな恥に耐えられず、私事で身を滅ぼせば、大きな謀を乱すからです（<a href="ninja-mind.html#nm-bansen-2-8r">翻字</a>）。孔子の「小を忍ばざれば大謀を乱る」も引いています（<a href="ninja-mind.html#nm-bansen-2-9r">翻字</a>）
- 時に臆病が起きるのをどうやめるか、という問いには、それは心の錆なので日々磨け、と答えています（<a href="ninja-mind.html#nm-bansen-2-38l">翻字</a>）

『正忍記』も、こらえがたい所を堪忍する、と書きます（<a href="ninja-mind.html#nm-shoninki-jin-14r">翻字</a>）。

ここからは、このページの見方です。臆すると謀が外に表れる、というくだりを、圧の前で崩れると内のものが外に漏れる所として読みます。そして、圧に崩れずにいられる幅（耐性）を、こうした忍ぶ心と重ねて見ています。同じものではありません。

出典：[『萬川集海』](https://www.digital.archives.go.jp/item/4465133) 巻一の忍術問答（国立公文書館の写本の画像。巻二・巻三の正心は[同じ写本の次の冊](https://www.digital.archives.go.jp/item/4465135)）／[『正忍記』](https://dl.ndl.go.jp/pid/12865779) 下巻の「心之納当理事」（国立国会図書館デジタルコレクションの写本の画像）

ほかの心の持ち方の条は、「<a href="ninja-mind.html#nm-bansen">忍術の伝書に書かれた、心の持ち方</a>」に並べています。

</details>

<details><summary>臨床では — 固着と退行</summary>

フロイトは、欲動の一部が前の段階に留まることを固着と呼びました。前の段階より先へ進んだ欲動が、外の大きな困難に阻まれ、満足に届かずに前の段階へ戻ることを退行と呼び、戻り方を二つに分けています。リビドーが最初に向いた、近親の対象へ戻ることと、性の組織化の全体が前の段階へ戻ることです。このページが重ねるのは、後のほうです。神経症がどう起きるかを、フロイトは一つの条件では説明していません。ここで借りるのは、補い合って働く、次の二つの条件です（同じ講では、葛藤に向かう傾きを、三つめの条件として足しています）。

- **内**：前の段階への固着（欲動の素地）
- **外**：いまの暮らしで、リビドーの欲求が満たされないこと（欲求不満）

二つは補い合って働きます。どちらか一方を、原因として責めるための見方ではありません。

このページでは、内の素地と外の圧の掛け合わせを重ねて見ています。フロイトの段階はリビドーの発達の段階で、物差しが違います。

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="developmental-stages.html#固着と退行段階が進んでも前のところへ戻ることがある">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">自我の発達段階とは：固着と退行</span><span class="reader-linkcard__sub">段階が進んでも、前のところへ戻ることがある</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/developmental-stages.html#固着と退行段階が進んでも前のところへ戻ることがある</span></span>
</a>
</div>

出典：Freud, S. (1920). *A General Introduction to Psychoanalysis*. Boni and Liveright（英訳。[Internet Archive の写し](https://archive.org/details/generalintroduct00freuiala)で本文を確認。第 22 講 pp.294–297, 300–303）

</details>

<details><summary>臨床では — 苦痛耐性と、それを支えるもの</summary>

何があると耐えられるかを、いくつかの研究が扱っています。

- **苦痛耐性**：嫌な状態に耐えられると感じる力と、実際に耐える振る舞いの二つで捉えます。この力は、学んできたこと、体のなりたち、環境のストレスに左右されうる、と見込んでいます。ただし、これはこれから確かめる問いとして出されています（Zvolensky ら 2010）
- **レジリエンス**：働きや存続や発達を脅かす難題に、うまく適応していく力です。それは特別なものではなく、おもに普通の過程から生まれる、と書きます。支えになるものに、気にかけてくれる大人との近い関係や、自分を調えるスキルを挙げます（Masten 2025。子どもの発達の研究）
- **愛着**：安心してつながっている人は、ストレスのときにも比較的乱れにくく、苦しさから早く立ち直る、と書きます（Mikulincer と Shaver 2012）
- **回復**：体の活動が高ぶったままで、負荷のあとの回復も不完全な状態が続くことが、慢性の不調への大事な道筋になる、と書きます（Geurts と Sonnentag 2006。産業保健の研究）

このページでは、耐性に重なる事柄（自他の境・体力や体調・回復の機会など）を、これらと重ねて見ています。同じものではありません。

出典：[Zvolensky, Vujanovic, Bernstein & Leyro (2010)](https://doi.org/10.1177/0963721410388642) *Current Directions in Psychological Science* 19(6):406–410（[PMC7978414](https://pmc.ncbi.nlm.nih.gov/articles/PMC7978414/) の著者稿で本文を確認。節「Theoretical Framework」と「Developmental origins and processes」）／Masten, A. S. (2025) *Ordinary Magic: Resilience in Development* 2nd ed. New York: Guilford Press（[出版社が公開している序文と第 1 章](https://guilford.com/excerpts/masten_preface_ch1.pdf?t=1)で本文を確認。普通の過程から生まれることと支えの例 p.8・定義 p.11）／[Mikulincer & Shaver (2012)](https://pmc.ncbi.nlm.nih.gov/articles/PMC3266769/) *World Psychiatry* 11(1):11–15（PMC の本文で確認。節「The healing effects of attachment security」）／[Geurts & Sonnentag (2006)](https://www.sjweh.fi/article/1053) *Scandinavian Journal of Work, Environment & Health* 32(6):482–492（誌の公開版で本文を確認。要旨と p.483）

</details>

### 推測する

- その人が守っている穴を刺激する言葉は、同じ言葉でも、責めや脅しのように届くかもしれない
- 圧が耐性を超えていれば、言葉の受け取り方も、感情の扱い方も、防衛の側へ寄るかもしれない
- 発達の段階によっても、何が脅威に見え、どう守るかが変わる

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="mind-state-words.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">心の状態で誤解される言葉の目次</span><span class="reader-linkcard__sub">同じ言葉が、発達の段階ごとに、どう受け止められるか</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/mind-state-words.html</span></span>
</a>
</div>

現象を、内の穴と耐性と、外の圧に分けると、同じ言葉が、どちらへ寄って受け取られそうかを推測できます。圧や耐性は、心を動かすエネルギーのようなものです。次の章は、その力を受けて心がどう動くかを、因子の組み合わせで見ます。<!--出どころ:発言 2026-12-11-->

<aside id="pa-listen-4" class="reader-listening glow-card" aria-labelledby="pa-listen-4-title">
  <h3 id="pa-listen-4-title" class="reader-listening__title">あわせて聴きたい</h3>
  <p>手がかりを見つける魔法</p>
  <iframe class="reader-listening__audio" src="https://open.spotify.com/embed/track/2OEcwcdbntdN2Mv4hB4yJB" title="Spotifyで聴く 石井あみ「ハートにヒント！名探偵プリキュア！」" width="100%" height="152" loading="lazy" allow="encrypted-media; fullscreen; picture-in-picture" allowfullscreen></iframe>
</aside>

## pjdhiro は、力動で見る

<!--OPEN-->

<!--UML:on 心の動き-->

<a id="pjdhiro-は力動で見る--三つの軸"></a><a id="pjdhiro-は三つの軸でモデル化する--力動"></a><a id="pa-axes"></a>五つめは、力動で見ることです。ここでいう「力動」は、心の中や人と人の間で、いくつもの力がせめぎ合って動くことです。<!--出どころ:decisions 2026-12-28-->前の章で分けた要因に力がかかったとき、心がどう動くかを見ます。心の動きは、そのままでは一つの塊に見えます。そこで、力動を因子に分けて、その組み合わせで見ます。<!--出どころ:decisions 2026-12-28-->

<p>詳しく見るページ：「<a href="psyche-dynamics.html">力動とは</a>」</p>

### 何の力動を見るのか

どの力のせめぎ合いを見るかで、使う因子も、見えてくる動きも変わります。このページでは、次の三つを見ています。

<div class="tablefit cols-3">

| 何の力動か | せめぎ合うもの | 動くと、どうなるか |
|---|---|---|
| 守りへの囚われの力動 | かかる圧と、持ちこたえる耐性・支え | 囚われが強まったりゆるんだりし、心の状態が移る |
| 守る手立ての力動 | 守りたい穴（悪と弱）を、防衛で守るか、制御で扱うか | 自と他のどちらかへ向く |
| 二つの信号の力動 | 生存の信号と、信頼の信号 | 同時に働き、取り違えられる |

</div>

<details><summary>注 — 三つの分け方</summary>

三つに分けて名前を付けたのは、Claude の整理です。三つは、同じ心の動きを違う因子で見たもので、切り離せるものではありません。ほかの力動もあります。

</details>

### 私の場合 — 守りへの囚われを、状態の移り変わりで見る

一つめの力動を、状態の移り変わりとして見るのは、pjdhiro の場合の一つの例です。状態のプロパティを因子にして、どれがどう動くと、どうなるかを見ます。<!--出どころ:発言 2026-12-28-->

因子は、次の五つです。

<div class="tablefit cols-3">

| 因子 | どう動くと | どうなりやすいか |
|---|---|---|
| 恐れ | 短い間には、あまり動かない | 何を守る話なのかが決まる |
| 圧 | 耐性を超える／収まる | 守りへ寄る／抱えていられる |
| 耐性 | 減る／戻る | 揺れやすくなる／持ちこたえる。囚われが強いままなら、守りは続くことがある |
| 支え | 活用する | 耐性に効き、抱えやすくなる |
| 囚われ | 強まる／ゆるむ | 守っている状態になる／同じ圧にも、前と違う応じ方ができる |

</div>

たとえば、弱さが知られることの恐れです。恐れが、どれほど強い力になりうるかが分かる例です。

<strong>pjdhiro の例：</strong>弱さが知られることの恐れは、恥不安として予期・警戒され、実際に恥を感じた時には、死を選ぶほどの強い感情になるかもしれません。<!--出どころ:発言 2026-12-10-->

このとき、恐れは同じでも、圧と耐性の釣り合いが変われば、囚われの強さが変わり、応じ方も変わりえます。何が変わると、どの状態へ移りうるのかは、次のページで見ています。

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="psyche-asis-loop.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">心の動きを、状態の移り変わりで見る（私の場合・工事中）</span><span class="reader-linkcard__sub">心の現状分析手法で見たものを五つの値で受け取り、次に移りうる先を考える四つの手順</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/psyche-asis-loop.html</span></span>
</a>
</div>

### 守る手立ての力動 — 三つの軸で見る

二つめは、守りたい穴を、どう守り、どこへ向けるかを見ます。因子は、「悪と弱」「防衛と制御」「自と他」の三つの軸です。感情の動きを 3D の球でたどる試作から取りました。出発点は、精神科医の新田信也の精神分析統合理論です。

<a id="三つの軸をひと続きに読む"></a>pjdhiro は、三つの軸を、次のひと続きの流れとして読んでいます。

<strong>pjdhiro の解釈：</strong>悪と弱は、守りたい穴です。それが守れないことを、恐れと見ます。守るために、心理的防衛機制や、健全な制御を使います。それが、自他に向きます。<!--出どころ:発言 2026-12-10-->

<div class="tablefit cols-2">

| 軸 | 流れの中での役 |
|---|---|
| 悪と弱 | 守りたい穴。前の章の穴にあたる。守れないことが、恐れ |
| 防衛と制御 | 穴を守る手立て。心理的防衛機制か、健全な制御か |
| 自と他 | 防衛や制御が向く先。行為の向きとも、見る先とも別 |

</div>

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="../content/experiments/emotion-sphere.html#visual-trial-title">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">感情は何に駆られて動くのか — 3Dで考えてみる</span><span class="reader-linkcard__sub">球の上の因子と経路を動かせる試作。新田の見方の説明もここにあります</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/content/experiments/emotion-sphere.html</span></span>
</a>
</div>

<details><summary>臨床では — 精神力動と、防衛の水準</summary>

ここでいう力動は、精神分析と精神力動の流れと重なります。この流れは、心を、不安と、それを防ぐ守りのせめぎ合いとして書いてきました。

- **アンナ・フロイト**：守りは、主に三つの不安に動かされる。衝動どうしの葛藤だけでも動く。自我を痛みから守る
- **新田信也**（精神科医）：フロイトの不安−防衛論を踏まえ、精神分析統合理論を立てた。「不安こそ解離である」と書き、守りがはがれることを解離と呼ぶ。このサイトでは、守りがはがれるところに不安が湧く、と読んでいる
- **防衛の水準**：守りを、未熟なものから成熟したものへ並べて見る（ペリー、ヴァイラント）

このページの三つの軸は、このせめぎ合いの上で見ています。新田の理論をもとに試作で組んだ三つの軸と、ペリーやヴァイラントの水準は、同じものではありません。

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="anxiety.html#不安が先か守りが先か">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">不安とは：不安が先か、守りが先か</span><span class="reader-linkcard__sub">アンナ・フロイト・新田・ヴァイラントを並べた章</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/anxiety.html#不安が先か守りが先か</span></span>
</a>
<a class="reader-linkcard glow-link" href="defense-mechanisms.html#防衛の種類と水準">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">心理的防衛機制とは：防衛の種類と水準</span><span class="reader-linkcard__sub">ペリーの七つの水準と、ヴァイラントの四つの水準</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/defense-mechanisms.html#防衛の種類と水準</span></span>
</a>
</div>

出典：A. Freud (1936) *Das Ich und die Abwehrmechanismen*、英訳 Baines (1937) [*The Ego and the Mechanisms of Defence*](https://archive.org/details/a-freud-1937-ego)（「不安とは」で本文を確認（訳）。pp.73–74）／新田信也のウェブサイト「精神分析統合理論」の頁「[解離理論](https://www.seishin-bunseki.jp/category/2010409.html)」（「不安とは」で本文を確認。節「解離に関する従来の考え」「解離と解離性障害に関する私の理論構成」）／[Di Giuseppe & Perry (2021)](https://doi.org/10.3389/fpsyg.2021.718440) *Frontiers in Psychology* 12:718440（本文で確認。三つの区分 p.2・七つの水準 p.4・DSM の軸 pp.2, 21）／[Vaillant (2011)](https://doi.org/10.31887/DCNS.2011.13.2/gvaillant) "Involuntary coping mechanisms: a psychodynamic perspective", *Dialogues in Clinical Neuroscience* 13(3):366–370（[PMC3182012](https://pmc.ncbi.nlm.nih.gov/articles/PMC3182012/) の本文で確認。題・p.366、節「Classification of defenses」）

</details>

### 二つの信号の力動 — 二つのスイッチで見る

三つめは、因子がいちばん少ない見方です。生存の信号と、信頼の信号の、二つのスイッチの組み合わせで見ます。pjdhiro の図「仮説：二つのスイッチと、プルチックの感情の輪」が、それを描いています。<!--出どころ:付箋 i20261212074033g6w-->隣り合う二つの混ざりのうち、攻撃性と畏敬を通る軸を生存の信号、愛と自責感を通る軸を信頼の信号とし、混ざりのほかの二組は点線にしています。

<figure class="glow-card reader-figure" id="pa-wheel" data-zoom data-zoom-title="pjdhiro の仮説"><img src="../assets/img/plutchik-two-switches-hypothesis.jpg" alt="仮説：二つのスイッチと、プルチックの感情の輪。プルチックの八つの基本の感情（喜び・受容・恐れ・驚き・悲しみ・嫌悪・怒り・予期）を円に並べ、隣り合う二つの混ざり（愛・忍従・畏敬・失望・自責感・軽蔑・攻撃性・楽観主義）を間に置く。攻撃性と畏敬を通る赤い軸が生存の信号（闘争と逃避）、愛と自責感を通る緑の軸が信頼の信号（信頼と嫌悪のような快・不快の精神的な信号）。混ざりのほかの二組、楽観主義と失望、忍従と軽蔑は点線。二本の軸の交わる所に、二つは同時に働き、入り込み合い、取り違えられる、と添える。軸の両側に、悪さと弱さ（心が防衛したいもの）、左下にゆるし（感謝と謝罪）、右上に救い。円の下に、体の内側から湧く信号（内受容感覚）がスイッチで、快いか不快か、落ち着いているか高ぶっているか、の大まかな感じとして言葉になる前に届き、感情の言葉はあとから当たる名前、と置く。" width="2048" height="2048" loading="lazy"><figcaption>pjdhiro の仮説：二つのスイッチと、プルチックの感情の輪</figcaption></figure>

<details><summary>二つのスイッチの問いと、悪と弱</summary>

この図に、pjdhiro はこう書いています。

<strong>pjdhiro の問い：</strong>共食いをする、とあるエビの種が、メスの側から殻を脱ぎ、命のリスクをとって生殖できるのはなぜか？闘争(怒り)と逃避（恐怖)、もう一つ信頼（好意）と嫌悪のスイッチがあるからじゃ？シンプルに。そして人の本能も。

二組を取り出すのは、pjdhiro の仮説です。上の図は、その仮説を、意識の信号と感情の言葉を重ねる形で描いたものです。円の配置と感情の言葉は、プルチックの論文によります（[Plutchik (2001)](https://kli.ac.at/webroot/files/file/Evolution%20%26%20Cognition/2001%207-2.pdf) "Integration, differentiation, and derivatives of emotion", *Evolution and Cognition* 7(2):114–125。pp.118–119）。

図の中の悪と弱について、pjdhiro はこう話しています。

<strong>pjdhiro の見方：</strong>悪と弱は防衛したいもの。これは新田信也から。不健全な防衛ではなく、健全な感情処理として、ゆるしと救いも。ゆるしとは感謝と謝罪。これも新田信也がヒント。

</details>

### たとえると

<strong>pjdhiro のたとえ：</strong>プログラムコードで言うなら、悪と弱は、外せない仕様のうち、悪いと感じられる所と、弱いと感じられる所です。悪いばかりではないけれど、バグや脆弱性を生みやすい所です。たとえば、Web サーバーは、閉じたシステムより弱い。防衛は、その場をしのぐけれど、あとで溜まったり、別の工程に迷惑をかけたりする処理です。健全な制御は、その場で処理を閉じて、溜めず、ほかに押しつけない処理です。防衛が過剰になって、システムが機能しなくなると、病理になります。<!--出どころ:発言 2026-12-11-->

pjdhiro は、心をこのように仕様と処理に分けると、一つの塊に見えていたものを、いくつかの因子に切り分けられる、と見ています。知識・情報として記号的に扱えるので、誰かのせいではなく、仕組みの中の力のせめぎ合いとして見られるようになります。<!--出どころ:発言 2026-12-11-->

### ただし、記号で分けるだけでは足りない

pjdhiro は、次のように見ています。<!--出どころ:発言 2026-12-10-->

- たとえば、防衛には、転移という恋のような感情のエネルギーも入ります。恋と同じく、知識で知っているだけでは分からず、感じてみて分かるものです<!--出どころ:発言 2026-12-11-->
- だから、記号で情報処理するだけでは、足りません<!--出どころ:発言 2026-12-11-->
- 思考も、身体や心の信号が先に処理された、その上で動いています。通信の <a href="emotional-processing.html#ep-layers">OSI 参照モデル</a>にたとえるなら、思考はアプリケーション層で、物理層に近い信号の処理の影響を受けます<!--出どころ:発言 2026-12-11-->
- 文字や知識だけでどうにかしようとしても、下の層は変わらない場合があります。知性化という防衛は、その一つの例です<!--出どころ:発言 2026-12-11-->

何が変わると、心のいまがどう動くのかは、次の三つのページ（どれも工事中）で続けて見られます。

- **力動という言葉の意味：** 「[力動とは](psyche-dynamics.html)」
- **心の状態と、それが移ること：** 「[恐れと囚われの状態遷移モデルとは](state-loop.html)」
- **場面に当てて、次の動きを考えるやり方：** 「[心の動きを、状態の移り変わりで見る（私の場合）](psyche-asis-loop.html)」。『走れメロス』の一場面を例にしています

<aside id="pa-listen-6" class="reader-listening glow-card" aria-labelledby="pa-listen-6-title">
  <h3 id="pa-listen-6-title" class="reader-listening__title">あわせて聴きたい</h3>
  <p>力の向きを見つける魔法</p>
  <iframe class="reader-listening__audio" src="https://open.spotify.com/embed/track/3Dlm0JI0xRLsX3YQPINr9L" title="Spotifyで聴く 黒沢ともよ「Happy Go Lucky！ドキドキ！プリキュア」" width="100%" height="152" loading="lazy" allow="encrypted-media; fullscreen; picture-in-picture" allowfullscreen></iframe>
</aside>

## 事例

<!--OPEN-->

<a id="pa-case"></a>🚧 工事中（一つの話を、五つの手順でたどる）

## pjdhiro の狙いと、使うときの注意

<!--OPEN-->

### 何のために使うか

<a id="pa-caution"></a>このページの狙いは、読む人が自然体でしていて、言葉にできていないことを、pjdhiro の事例を通して、細かく分けて見てもらうことです。一部でも気づけば、メタ認知スキルの役に立つ、と pjdhiro は見ています。<!--出どころ:発言 2026-12-11-->

<strong>pjdhiro の見方：</strong>お殿様のような権力、武士のような名誉、商人のような財力、そういうものから離れて、静かに耐え忍び、問題を解決する。そういう用途だと思います。<!--出どころ:発言 2026-12-11-->

- 地位や名誉を手早く満たす道具にしようとすると、うまく働かないように見えます。苦しみに耐える過程を、どこかで通るからかもしれません<!--出どころ:decisions 2026-12-11-->
- 行き過ぎに、ブレーキを踏むようなときのほうが、合っているようです<!--出どころ:decisions 2026-12-11-->
- このページは、薬にも毒にもなりえます<!--出どころ:decisions 2026-12-11-->

<strong>pjdhiro の見方：</strong>このやり方は、私にとって、コミュニケーションの核の部分です。相手の気持ちを推し量ったり、他者に伝わるようにしたりする配慮も含めて、思考・記号・知識・情報だけでなく、心理や感情への配慮も含めたものです。<!--出どころ:発言 2026-12-12-->

このやり方は、心だけを扱うように見えるかもしれません。けれども、頭で考え、記号で問題を解くことと、別々に動いているのではありません。<!--出どころ:decisions 2026-12-12-->

- **一人の中**：思考は、身体や心の信号が処理された結果の上で動いています（<a href="emotional-processing.html#ep-layers" data-peek-remote>心の層</a>）
- **人と人のあいだ**：知識は、人から人へ、信頼に乗って運ばれます（冒頭の広がりで触れた、知への信頼）
- **二つのたとえ**：どちらもたとえです。向きは違いますが、支えている側が本人から見えにくいところが似ています
- **このやり方そのもの**：要因に分け、三つの軸で仕様と処理を見分け、デバッグのように鍛える、記号を使う作業です

<a id="pa-faces"></a>冒頭の広がりで挙げた四つの面を、もう少し書きます。どれも pjdhiro の見方です。<!--出どころ:付箋 i20261212040447hpy-->

- **Love駆動のコミュニケーション**：上のカードのとおり、記号や情報だけでなく、相手の心理や感情への配慮も含めた、コミュニケーションの核として使います（<a href="ldd-input.html#ldd-communication">Love駆動開発の「コミュニケーションの場面で」</a>）
- **自己刷新という開発**：Love駆動開発では、テストやデバッグのように確かめて直す行程が、作ったものだけでなく、作る人自身の自己刷新にも向いている、と pjdhiro は見ています。このやり方を鍛えるのも、その行程に当たります（<a href="ldd-concept.html#ldd-debug">Love駆動開発の定義：確かめて直す行程と、自己刷新</a>）<!--出どころ:decisions 2026-12-12-->
- **他者との組織開発**：自己刷新は、自分の中だけで終わらず、関わる相手にも同時に起きる、と pjdhiro は見ています<!--出どころ:decisions 2026-12-12-->
- **創造の縁の段階**：二人の関係が親しさや近さを伴うとき、創造の五段階（場・波・縁・渦・束。定義は暫定）でいう縁の段階となり、共感と呼びたい現象が渦として湧く、と pjdhiro は見ています（<a href="../cs/">創造の探索</a>）<!--出どころ:decisions 2026-12-12-->

<a id="pa-oo"></a>プログラムを書く人に向けて、たとえるなら、このやり方は、オブジェクト指向で書いていくのに似ています。自分や相手の心に湧いたものを、止観で「ソレ」と指さしてオブジェクトにし、型・状態・メッセージ・ライブラリのように分けて記述していきます。<!--出どころ:decisions 2026-12-22-->

pjdhiro は、このたとえのもとになる体験を、読み物「[ジェームズに辿り着くまで](to-james.html)」でこう書いています。

<strong>pjdhiro の体験：</strong>オブジェクト指向で、指さすように「ソレ」という感覚を再認識した。<!--出どころ:decisions 2026-12-22-->

<strong>pjdhiro の見方：</strong>湧いた思いや感情や思考、認知した音や映像など、キャッチしてはオブジェクトとして対象化していく作業です。認知した音や映像などの感覚的な刺激は対象化というよりは、キャッチした私を眺める感じですね。そのまま感じ、感じてる私がいることを確認する。オブジェクト化するとか難しいことではなく、心で指さしていく。<!--出どころ:decisions 2026-12-22-->

「ソレ」の感覚がどこで湧くかを、pjdhiro はこう話しています。

<strong>pjdhiro の見方：</strong>自分と同一視していたものを、ソレと対象化するとき。止観で。<!--出どころ:発言 2026-12-22-->

似ている所を並べます。左の列は pjdhiro の見方、右の列はプログラムで言うとどうなるかのたとえです。

| このやり方でしていること | プログラムで言うと |
|---|---|
| 止観で、湧いた思いや感情を「ソレ」と指さし、扱える対象にする | 何でもオブジェクトにして、名前で指して扱う |
| 五つの見方のどれも、対象にしていく作業。自分も、相手も、性格の型も、対象になる<!--出どころ:発言 2026-12-22--> | 型（クラス）そのものも、オブジェクトとして指して扱える |
| 「ソレ」と指さして分けたものを、くくるように包むと、概念になる。このサイトでは、重要な概念をクラスにしている（「[このサイトを、UML につなぐ](site-uml.html)」）<!--出どころ:発言 2026-12-26--> | 似たオブジェクトをまとめて、クラスを作る |
| 性格は、感情処理のライブラリのメソッドを不断に呼んで出る偏り（<a href="personality.html">性格とは</a>）。ライブラリは、人に共通のものの上に、その人のものが積まれている<!--出どころ:発言 2026-12-22--> | 標準のライブラリの上に自作のライブラリを積むと、同じ呼び出しでも、積み方で出る処理が変わる |
| 鍛えるときは、自分をデバッグする、リファクタリングする。直せるのは、対象にできた所の一部で、対象にできていないものも、違う形で変わる<!--出どころ:発言 2026-12-22--> | 読めるコードを指して直す |

似ているのは、対象にしたあとの扱い方までです。オブジェクト指向のオブジェクトは、書いた時から対象です。このやり方は、自分と一体だったものを対象へ移す所から始まり、そこにいちばん手間がかかります。相手の中で感じながら同時に分ける所（溶け込む）と、対象にできないまま変わる所（上の表の五行め）も、このたとえの外にあります。

<details><summary>出典</summary>

「何でもオブジェクト」と「型（クラス）もオブジェクト」は、オブジェクト指向の言語 Smalltalk を作ったアラン・ケイが、その来歴を書いた文章の言い方です。ケイは、Smalltalk の考えの芯を六つに並べ、その一つめに「Everything is an object」、四つめに「Every object is an instance of a class (which must be an object)」を置いています。

出典：Kay, A. C. (1993) "The Early History of Smalltalk"（[worrydream.com の写し](http://worrydream.com/EarlyHistoryOfSmalltalk/)で本文を確認。節 IV「1972-76」の六つの考え）

</details>

### どう向き合うか

<strong>pjdhiro の見方：</strong>我が子が赤ちゃんだった頃、その子の大便を、宝物のように喜んだ。この分析手法は、そういう作業に近いと思います。<!--出どころ:発言 2026-12-12-->

- 忍術の書が言うように、心の曇りが晴れるには、私欲を手放すことになります。pjdhiro にとって、それは、いちばん避けたいことを受け容れることでもあり、耐え忍ぶ必要があります<!--出どころ:decisions 2026-12-11-->
- 溶け込む・照らし合わせる・要因に分けるの三つでは、<a href="holding.html">抱持</a>が要ります。曖昧さや、わからなさに耐えることです。対象の細部を分けて明らかにできないうちは、不快さを早く解消したい欲求と向き合うことになります<!--出どころ:decisions 2026-12-12-->

### どう身につけるか

<a id="pa-train"></a><strong>pjdhiro の見方：</strong>このやり方を鍛えるには、実際に実装してみるのがいいです。つまり、次のようなことです。<!--出どころ:発言 2026-12-10-->

- 自分をデバッグする、リファクタリングする
- 子育てや教育を行う

### この記述を、どう受け取るか

<strong>pjdhiro の見方：</strong>意識せずに自然体でやっていた、なってしまっていた事を、意識的に行うようにしてから 15 年経ち、数年単位で現れる成果を振り返りながら記述しています。因果は論証が難しく、振り返った成果から推論した仮説として差し出しています。<!--出どころ:発言 2026-12-11-->

<strong>pjdhiro の実績：</strong>私の実績では、このページの実践が、実際に意思決定に役立つまでに 5 年ほどの期間が必要でした。<!--出どころ:付箋 i20261212031927i3v-->

- 段階によって、言葉の受け止め方が違います。だから、イメージやたとえで言うしかないようです<!--出どころ:decisions 2026-12-11-->

### 段階によって、このやり方はどう読まれるか

<a id="pa-stages"></a>発達の段階ごとに、このやり方がどう読まれそうかと、その読みのまま使える所を並べます。段階の呼び名は、読み物「<a href="developmental-stages.html#発達の段階は一般にどう分けられているか" data-source-note="stage-names">自我の発達段階とは</a>」の表によります。右の二列は Claude の推測です。どの段階の読みも、そのまま使えます。

<!--中の二列は Claude の下書きで、pjdhiro がこのままでよいとした（2026-12-17）-->
<div class="tablefit cols-3">

<!--STAGE-TABLE:method-psyche-asis-->

</div>

<aside id="pa-listen-5" class="reader-listening glow-card" aria-labelledby="pa-listen-5-title">
  <h3 id="pa-listen-5-title" class="reader-listening__title">あわせて聴きたい</h3>
  <p>弱さのまま踏み出す魔法</p>
  <iframe class="reader-listening__audio" src="https://open.spotify.com/embed/track/2cuLBUDscIMHV6yn6f745T" title="Spotifyで聴く 礒部花凜「Miracle Go!プリンセスプリキュア」" width="100%" height="152" loading="lazy" allow="encrypted-media; fullscreen; picture-in-picture" allowfullscreen></iframe>
</aside>

## 関連リンク：対処に役立つページ

<!--OPEN-->

<a id="pa-response"></a>分析のあとの対処には、たとえば、受容すること、不安とともにあることを支えることがあります。<!--出どころ:発言 2026-12-10--> 対処に役立つページを紹介します。カードの前の鉤括弧の中は、そのページの本文から、対処の考え方や構えが書かれた所を抜き出したものです。

<strong>pjdhiro の場合：</strong>コピーするかのように、自他境界を超えて融合的な状態で感じるものを、自らのもののように消化する、という対処をしています。消化は、受容などの、なるべく健全な制御で行います。それが良いのかは分かりませんが、読者の参考になれば。<!--出どころ:発言 2026-12-10-->

目覚めたときに夢を思い返すことも、pjdhiro は習慣にしています。自分がコントロールできないものがあることを、受け容れやすくなるからです（「[夢で、思いどおりにならない側に触れる](unconscious.html#ldd-dream)」）。

湧いた感情を受け止めて渡すまでを、構造の順序で見たページは、「[感情処理のプロセス](emotional-processing-mine.html)」です。このページは、その論に基づく現場の一事例に当たります。

<p>「新田の言う制御と、シャインの言う心理的な安全は、どちらも、不安が湧いたあとに守りに戻らずに済む支えに当たるのかもしれません（Claude の読み）。」</p>

<strong>pjdhiro の見方：</strong>不安という感情はとても大事。安心の逆でもない。<!--出どころ:付箋 i20261212082239xpt-->

<p>詳しくは、下のカードの先へ。</p>

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="anxiety.html#守りに戻るか向き合い続けるか">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">不安とは：守りに戻るか、向き合い続けるか</span><span class="reader-linkcard__sub">不安とともにあることを支えるときに。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/anxiety.html#守りに戻るか向き合い続けるか</span></span>
</a>
</div>

<p>「感情を観て、自分の反応を外から見る。人の感情と自分の感情を分ける。」詳しくは、下のカードの先へ。</p>

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="emotional-processing.html#ep-flow-table">
<img class="reader-linkcard__thumb" src="../assets/ogp/emotional-processing.png" alt="" width="1200" height="630" loading="lazy">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">感情処理とは：このサイトの中で、感情処理は何を指すか</span><span class="reader-linkcard__sub">湧いた感情を受け止め、整理するときに。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/emotional-processing.html#ep-flow-table</span></span>
</a>
</div>

<p>「知識は、記号を扱う情報処理の側にあります。けれども、人から人へは、信頼という心の側に乗って運ばれます。」信頼の受け取られ方が人によってどう違いうるかは、同じページの章「<a href="knowledge-trust.html#発達の段階によってどう受け取られうるか">発達の段階によって、どう受け取られうるか</a>」で、発達の段階ごとに推測しています。詳しくは、下のカードの先へ。</p>

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="knowledge-trust.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">知への信頼とは</span><span class="reader-linkcard__sub">分かったことが、誰を信じて成り立っているかを見直すときに。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/knowledge-trust.html</span></span>
</a>
</div>

<p>「何をおそれ、何を失いたくないと感じているかで、同じ言葉の届き方が変わるのかもしれません。」詳しくは、下のカードの先へ。</p>

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="mind-state-words.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">心の状態で誤解される言葉の目次</span><span class="reader-linkcard__sub">同じ言葉が、相手には違う意味で届いていると気づいたときに。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/mind-state-words.html</span></span>
</a>
</div>

<p>上記のほかにも、対処に役立つページがあります。目次「<a href="interpersonal-skills.html">人間関係のスキルの目次</a>」から、たどれます。</p>

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="what-is-interpersonal-skills.html#is-why">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">人間関係のスキルとは：人間関係のスキルは、なぜ重要なのか</span><span class="reader-linkcard__sub">話が通じないと感じたときに。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/what-is-interpersonal-skills.html#is-why</span></span>
</a>
</div>

<p>この手法とつながるほかの見方や、実際の場面のページは、「<a href="psyche-asis-guide.html">心の現状分析手法の目次</a>」に並べています。</p>

<p>下のカードは、このページの内容をコンパクトにまとめたページです。</p>

<!--SUMMARY:psyche-asis:card-->

<!--PART:巻末-->

## AI がこのページを使うとき

<a id="pa-ai"></a>このページの原稿は、AI のプロジェクトやエージェントに読み込ませて、対話や推論のコンテキストに使えます。この節は、そのときの使い方を、本文の言葉でまとめたものです。人が読めば、このページの使い方の要約にもなります。<!--出どころ:付箋 i20261212180005qto-->

AI のプロジェクトの指示の欄（システムの指示）に貼るときは、次の一文を使えます。<!--出どころ:decisions 2026-12-22-->

> このページを、起業家や経営者、それを支えるコンサルタントが As-Is/To-Be 分析をするときに、As-Is の側で、SWOT や ファイブフォースのような事業や市場を見る枠組みと並べて、関わる人と自分の心のいまを見る一事例として参照してください。プロジェクトマネジメントでは人間関係のスキル（PMBOK ガイド第 7 版 2.2.4.4）に当たります。一人の実践として読み、平均した方法にしないでください。「pjdhiro の〜：」のカードの本人の言葉と、Claude の説明を分けて扱ってください。人を性格の型で埋めず、To-Be を描く手順にも使わないでください。

### いつ使うか

- 人と関わる場面で、相手や自分の心がいまどんな状態かが分からないまま、感じてしまっていて、なってしまっているとき（冒頭の注意）
- 何が正しいかを決めるためではなく、見る側と相手のあいだで起きていることを、診断や判定をせずに、細かく分けて見たいとき
- 行き過ぎに、ブレーキを踏むようなとき。地位や名誉を手早く満たす道具には、合いません（狙いと注意の章）
- 起業家や経営者、それを支えるコンサルタントが、As-Is/To-Be 分析をしているとき（冒頭の広がり）。As-Is の側では、SWOT や ファイブフォースのような事業や市場を見るフレームワークに、関わる人と自分の心のいまを見る一つとして足します。To-Be の側では、描いたありたい姿に見る側の私欲が混ざっていないかの確かめと、差を埋める段で関わる人が変化をどう受け止めるかを見るときに使えるかもしれません。ありたい姿を描く手順としては使わず、関わる人の欄を性格の型で埋めず、下の「何を返すか」の三つの形で返します<!--出どころ:decisions 2026-12-21-->

### 一つに丸めない

- 三つの題材（忍術の伝書・臨床の研究・アニメの歌）は、なるべく相関の少ない、遠く離れた極として置いています。どれか一つに寄せて、止観やマインドフルネスのこと、臨床の観察法、相手の隙を見抜く対人分析法、とだけ読まないでください
- 三つの題材と、力動で見る章の三つの軸（悪と弱・防衛と制御・自と他）は、別のものです
- 五つの見方の番号は、おおよその順番です。一つずつ終えて進むのでなく、重ねて使います
- pjdhiro は、このページが指し示しているのは、覚える格言や正解の手引きではなく、離れたものを同時に置いた、その交点に湧く、言葉にしきれないものだ、と見ています。異なる文脈を一つの平均に押し込まず、あいだの緊張を保ったまま、推論に使ってください<!--出どころ:発言 2026-12-13-->

### 何を返すか

性格の型や解決策のラベルを、相手に与えません。照らし合わせは、手がかりまでにとどめる、と本文に書いたとおりです。代わりに、次の三つの形で返します。

1. **ずれに気づく問い**：見る側の心が、止観で整えた落ち着いた基準の状態から、ずれていないか。溶け込んだあと、戻れているか
2. **内と外を分けた仮説**：守りたい穴と耐性（内部要因）と、環境の圧（外部要因）を分け、同じ言葉がどちらへ寄って受け取られそうかを推測する
3. **留めた一歩**：推測は推測と書いたうえで、次の一歩を一緒に探る

分析・解釈よりも、受容・包摂・共感のほうが効くことが多いようだ、とも本文は書いています（照らし合わせる章）。

### 本人の言葉と、AI の説明を分ける

- 「pjdhiro のやり方：」「pjdhiro の見方：」などのカードは、本人の言葉です。ほかの文は、Claude が書いた説明です
- 分からない所と仮説の所は、「この記述を、どう受け取るか」（振り返った成果から推論した仮説）と、次の保持論点に残しています。整った結論として読まないでください

### ほかのページとの受け持ち

| 見たいこと | ページ |
|---|---|
| 人の心の、いまの状態 | このページ |
| 見た状態が、このあとどう動きうるか | [心の動きを、状態の移り変わりで見る（私の場合）](psyche-asis-loop.html)（工事中） |
| 見る側の心を初期化する技そのもの | [止観とは](shikan.html) |
| 湧いた感情を受け止めて渡すまでの、構造の順序 | [感情処理のプロセス](emotional-processing-mine.html) |
| 感情処理という語の定義と、段ごとの解説 | [感情処理とは](emotional-processing.html) |
| 体で湧く欠けや違和感を駆動源にする考え方 | [欠損駆動思考](../ks/) |
| あいだを埋める、ほかのページ | ガイド「[人間関係のスキルの目次](interpersonal-skills.html)」 |

## 保持論点

- 耐性を、一つの概念として独立したページにするか。止観・自他の境・固着・体力や体調・回復の機会のような事柄が、どう重なるのか。
- 三つの軸に、新田のほかの理論の着眼点も置けるのか（試作で試している途中）。

## このページの作り方

このページは、pjdhiro が自分のやり方を書いた言葉を起点に、Claude が、すでにある読み物の材料を集めて書いています。原典は、ほかの読み物で本文を確かめたものと、このページで写本の画像を照らしたもの（『萬川集海』の正心第一と身虫之術）と、このページで論文の本文を照らしたもの（畳み「臨床では」の Bateman & Fonagy (2010)・Demke (2022)・Zvolensky et al. (2010)・Bach & First (2018)・Di Giuseppe & Perry (2021) ほか）と、オブジェクト指向のたとえの出典（Kay 1993）と、儒学の語の注だけを引いています。どれをどこで確かめたかは、各出典の行に書いています。畳み「臨床では」は、各段と重なる所がある研究を引くだけで、同じものだとは書いていません。ストレス脆弱性モデルは、ズービンとスプリングの原典（共著者が上げた誌面の写し）の本文で確かめ、バケツのたとえと批判は、モデルを読み直した論文（Demke 2022）の本文から書いています。
