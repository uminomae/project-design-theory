# 人の情報処理とは（仮の名）

<!--組み立ての決まり：人の情報処理とは（仮の名）は、人の側の情報処理を、外で語られてきた別々の語（認知・情動と感情・神経の信号・内受容感覚）から見て、このサイトの信号・情報処理・記号情報処理・感情処理の概念に読み替える概念ページ（2026-12-20）。概念名と、情報処理とはとの役割の分け方は、pjdhiro がまだ決めていない。決まるまでは仮の名で、HOME・llms.txt に入れない（sitemap.xml と用語集には、組み立てが noindex のページも入れる）。外の語とこのサイトの概念を、同じ所を指すかで比べない-->

<div class="reader-lead glow-card" id="hp-gist"><span class="reader-lead__label">ざっくりいうと</span>
<p>このページは、pjdhiro の依頼で Claude がまとめた、人の側の情報処理を外の語から見る、仮の名の概念ページです。</p>
<p>問い：人の情報処理は、外ではどんな語で語られてきて、このサイトの信号と情報処理の概念のどこに読み替えられるのでしょうか。</p>
<p>今のところの答え：外では、認知・情動と感情・神経の信号・内受容感覚の別々の語で語られてきました。どの語も、このサイトの概念の一部に読み替えられますが、身体の信号まで包む一語は見つかっていません。</p>
<p>骨格：これまでの言われ方を語ごとに並べ、読み替えの表と、収まらない所へ進みます。名前と定義の章は工事中です。</p>
</div>

人の情報処理を、このサイトの言葉で見るページは、次のとおりです。

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="information-processing.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">情報処理とは</span><span class="reader-linkcard__sub">信号を受けて、解き、ほかの形に変えて渡す処理を、入力から出力まで通して見る。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/information-processing.html</span></span>
</a>
<a class="reader-linkcard glow-link" href="signal.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">信号とは</span><span class="reader-linkcard__sub">身体の中を流れ、信号のように扱えるもの全部を、このサイトでは信号と呼ぶ。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/signal.html</span></span>
</a>
</div>

<p class="reader-summary__title">概要</p>

<p class="reader-lead"><span class="reader-lead__label">問い</span>人の情報処理は、外ではどんな語で語られてきて、このサイトの信号と情報処理の概念のどこに読み替えられるのでしょうか。</p>

<div class="reader-lead"><span class="reader-lead__label">今の答え</span>
<p>人の側の情報処理は、外では、認知・情動と感情・神経の信号・内受容感覚の別々の語で語られてきました。どの語も、このサイトの信号・記号情報処理・感情処理のどれかの一部に読み替えられます。ただ、人の処理だけを指し、身体の信号まで包む一語は、調べた範囲では見つかっていません（<a href="#hp-map">読み替えの表</a>）。名前と定義は、まだ決めていません。</p>
</div>

<!--UML:class 人の情報処理（仮の名）-->
<!--UML:attr 見るもの | 人の側の情報処理を、外で語られてきた別々の語から-->
<!--UML:attr 外の語 | 認知・情動と感情・神経の信号・内受容感覚-->
<!--UML:constraint 外の語と、同じ所を指すかで比べない-->
<!--UML:constraint 収まらない語は、空きとして残す-->

<!--FIGURE:human-information-processing-definition-->

<details><summary>要点 — 定義・このページの視点・効く条件</summary>

<div class="tablefit cols-2">

| 項目 | 中身 |
|---|---|
| このページの定義 | 🚧 工事中（名前と、情報処理とはとの役割の分け方を決めてから置く） |
| このページの視点 | 外で語られてきた語の側から、このサイトの信号と情報処理の概念を見る |
| 効く条件 | 🚧 工事中 |

</div>

</details>

## 人の情報処理は、これまでどう言われてきたか

<!--CP:sayings-->
<!--OPEN-->

人の側の情報処理は、見る面によって、別々の語で語られてきました。ここでは、心理学の入門の教科書と、語を体系だてて定義した二つの語彙の書き方を、語ごとに並べます。二つの語彙は、遺伝子の働きの語彙 Gene Ontology（GO）と、米国国立医学図書館の医学の件名の語彙 MeSH です。

**認知。** 教科書の『Psychology 2e』（OpenStax）は、簡単に言えば、認知とは考えることで、知覚・知識・問題解決・判断・言語・記憶に関わる過程を含む、と書きます。MeSH は、認知を、生き物が知識を得る、知的な、または心の過程と置きます。GO は、認知を、生き物が考えや知覚の対象に気づく心の働きと置き、神経系の過程の下に並べます。情動と認知の関わりを調べた総説（Okon-Singer ら 2015）は、認知を、注意・想像・言語・学習・記憶・知覚を慣習として含む、輪郭のぼやけた区分と書きます。

**情動と感情。** 同じ教科書は、情動を、ふつう気持ちと呼ぶ主観の状態と書き、主観の経験・表出・認知の評価・生理の反応の組み合わせから生まれる、と書きます。MeSH は、情動を、経験されうる感情の状態で、覚醒と動機の性質を持つもの、と置きます。GO には、情動や感じの語がほとんどありません。上の総説は、情動も認知と同じように、輪郭のぼやけた、争いのある区分だと書きます。感情の見方の並びは、概念ページ「[感情とは](emotion.html)」にあります。

**情動と認知を分けるか。** 教科書は、情動の経験と認知の処理の関わりと、どちらが先に起きるかは、今も研究と議論の的だ、と書きます。そのうえで、評価が刺激と情動の反応のあいだを媒介する、とするラザルスの見方と、ある情動は認知の解釈と別に、または先に起きる、とするザイアンスの見方を並べます。上の総説は、情動の脳と認知の脳の区別は、ぼやけていて文脈に依る、と書きます。古典の学者の多くは、情動と認知を別々の心の能力と扱いましたが、今の理論家は、二つが種類として違うという主張を退けつつある、とも書きます。

**神経の信号。** 教科書は、神経伝達物質を神経系の化学の伝令と書きます。ホルモンも、受容体に結び付いて信号を送る化学の伝令です。ただ、神経伝達物質は受容体を持つ細胞の近くに放たれ、ホルモンは血流に出て体中を巡る、と書き分けます。GO は、信号の伝達（signaling）を、生き物の系の中で情報が伝えられる過程の全体と置きます。注には、信号を、情報を伝える、変わりうる性質や値と書き、遺伝子の産物や小さな分子・光子・動きや電圧の変化を例に挙げます。神経伝達と内分泌の信号は、この下に並びます。神経の働きを「符号」として読む見方には、異論もあります。神経科学者のブレットは、神経の符号という比喩は多くの場合に誤解を招くと書き、スパイク（神経の発火）は象形文字より行為に近い、と書きます。

**内受容感覚。** MeSH は、内受容を、体の内側から来る刺激を知覚し、感じ取ることで、体全体の生理の状態の感覚だ、と置き、知覚の下に並べます。GO には、内受容の語がありません。内受容と心の健康の道筋を示した論（Khalsa ら 2018）は、内受容の過程の多くは意識の外で起きる、と書きます。神経科学者のセスは、感じられる情動を、内受容の信号の原因を脳が予測の模型で推し量ることから生まれるもの、と見ます。

この章で見えたことは、二つです。外の語は、認知・情動・神経の信号・内受容感覚に分かれて語られてきました。二つの語彙は、認知と情動を別の枝に置き、信号の伝達を心の語とは別の木に置いています。

## 人の情報処理という語は、どこから来たか

<!--CP:origin-->
<!--OPEN-->

🚧 工事中

## なぜ、人の情報処理という語を切り出すのか

<!--CP:why-cut-out-->
<!--OPEN-->

🚧 工事中

## 人の情報処理の陰に隠れる細かな事柄

<!--CP:shadow-details-->
<!--OPEN-->

<a id="hp-map"></a>外の語を、このサイトの四つの概念に読み替えると、次の表になります。表の升は、その外の語が描くものの中に、このサイトの概念の面が見える、という意味です。同じ所を指す、という意味ではありません。升の言葉は、上の章の原典の書き方から、このページが読み替えたものです。

<div class="tablefit cols-5">

| 外の語 | 信号 | 記号情報処理 | 感情処理 | 収まらない所 |
|---|---|---|---|---|
| 認知 | 知覚の所で、外から来た光や音が身体の中の信号になる | 言語・判断・問題解決 | — | 注意・記憶・知覚の多くは、どちらの側面とも決まらない |
| 情動と感情 | 生理の反応 | 評価を言葉で言う面 | 受け止める所 | 外の情動は状態として書かれ、このサイトの感情処理は処理の手順として書かれる |
| 神経伝達・内分泌 | 信号の例そのもの | — | — | 細胞の水準の過程で、人に限らない |
| 神経の符号化 | 視覚の信号と神経の発火の対応 | 同じ字の「符号化」だが、別の所 | — | 神経の活動を符号として読む見方そのものに異論がある |
| 内受容感覚 | 身体の内側の信号を受ける所 | — | 入力の段の「体の反応や違和感を手がかりに」 | 多くは意識の外で進む |

</div>

どの語にも、このサイトの概念の面が見えます。ただ、どの語も一つの概念には収まりません。人の処理だけを指し、身体の信号まで包む一語も、調べた範囲では見つかっていません。

## 人の情報処理を、一旦どう定義するか

<!--CP:definition-->
<!--OPEN-->

🚧 工事中（名前と、情報処理とはとの役割の分け方を決めてから置く）

## 創造の5段階にあてはめると

<!--CP:five-stages-->
<!--OPEN-->

🚧 工事中

## このサイトの中で、人の情報処理は何を指すか

<!--CP:in-this-site-->
<!--OPEN-->

このサイトでは、身体の中を流れる信号の処理を、広い意味の情報処理と呼びます。その処理には、記号情報処理と感情処理の二つの側面があります。概念ページ「[情報処理とは](information-processing.html#ip-definition)」にあります。このページは、その情報処理を、外の語の側から見ます。

<!--UML:assoc 情報処理 | 外の語の側から見る-->
<!--UML:assoc 信号 | 外の語を読み替える-->

🚧 ほかは工事中

## 発達の段階によって、どう受け取られうるか

<!--CP:stage-reception-->
<!--OPEN-->

🚧 工事中

## 保持論点

<!--CP:open-questions-->
<!--OPEN-->

- 意識の外で進む処理（内受容・感情の状態・評価の多く）は、記号情報処理と感情処理のどちらに置くのか。どちらでもないのか。
- 感情を受け止め、整理する処理は、外ではどんな語で語られてきたのか。
- 免疫の働きは、信号の例に入るのか。
- 人の外の情報処理（機械の処理）は、このサイトの記号情報処理と、どこが重なるのか。

## このページの作り方

<!--CP:how-made-->

🚧 工事中

## 出典

<!--CP:sources-->

- Spielman, R. M., Jenkins, W. J., & Lovett, M. D. (2020). [*Psychology 2e*](https://openstax.org/details/books/psychology-2e). OpenStax. 3.2「[Cells of the Nervous System](https://openstax.org/books/psychology-2e/pages/3-2-cells-of-the-nervous-system)」・3.5「[The Endocrine System](https://openstax.org/books/psychology-2e/pages/3-5-the-endocrine-system)」・7.1「[What Is Cognition?](https://openstax.org/books/psychology-2e/pages/7-1-what-is-cognition)」・10.4「[Emotion](https://openstax.org/books/psychology-2e/pages/10-4-emotion)」。
- National Library of Medicine. MeSH の記述子：[Cognition](https://id.nlm.nih.gov/mesh/D003071.html)（D003071）・[Emotions](https://id.nlm.nih.gov/mesh/D004644.html)（D004644）・[Interoception](https://id.nlm.nih.gov/mesh/D065812.html)（D065812）。2026-12-20 に引いた。
- Gene Ontology Consortium. GO の語：[cognition](https://www.ebi.ac.uk/QuickGO/term/GO:0050890)（GO:0050890）・[signaling](https://www.ebi.ac.uk/QuickGO/term/GO:0023052)（GO:0023052）。GO の版 2026-12-16 を QuickGO で引いた。
- Okon-Singer, H., Hendler, T., Pessoa, L., & Shackman, A. J. (2015). [The neurobiology of emotion–cognition interactions: fundamental questions and strategies for future research](https://doi.org/10.3389/fnhum.2015.00058). *Frontiers in Human Neuroscience*, 9, 58. pp.1・5・8 で本文照合済。
- Brette, R. (2019). [Is coding a relevant metaphor for the brain?](https://doi.org/10.1017/S0140525X19000049) *Behavioral and Brain Sciences*, 42, e215.（[著者稿・HAL](https://hal.sorbonne-universite.fr/hal-02309714) の pp.1–2 で本文照合済。雑誌の版は読んでいない）
- Khalsa, S. S., et al. (2018). [Interoception and mental health: A roadmap](https://doi.org/10.1016/j.bpsc.2017.12.004). *Biological Psychiatry: Cognitive Neuroscience and Neuroimaging*, 3(6), 501–513.
- Seth, A. K. (2013). [Interoceptive inference, emotion, and the embodied self](https://doi.org/10.1016/j.tics.2013.09.007). *Trends in Cognitive Sciences*, 17(11), 565–573.
