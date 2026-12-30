# 推論とは

<div class="reader-lead glow-card" id="rs-gist"><span class="reader-lead__label">ざっくりいうと</span>
<p>このページは、pjdhiro の問いに Claude が出典を調べて答え、推論という概念を、これまでの数え方から解説しています。</p>
<p>問い：推論はいくつの種類に数えられ、演繹・帰納・仮説・類推は、どういう関係に置かれてきたのでしょうか。</p>
<p>今のところの答え：多くの論者は、結論が前提から必ず出るかを切れ目にし、必ず出ない側の切り方と類推の置き場で分かれてきました。</p>
<p>骨格：推論がいくつに数えられてきたかから始め、四つの形を並べ、演繹・帰納・仮説・類推を一つずつ見て、分けた形が互いの中に見つかることへと進みます。</p>
</div>

<p class="reader-summary__title">概要</p>

<p class="reader-lead"><span class="reader-lead__label">問い</span>推論は、いくつの種類に数えられてきたのでしょうか。その中で、演繹・帰納・仮説（アブダクション）・類推は、どういう関係に置かれ、それぞれ、それだけでは何を確かにできないのでしょうか。</p>

創造的思考とは何かを考えるために、思考や推論の整理について話していたとき、pjdhiro は次のように話しました。

<strong>pjdhiro の言葉：</strong>色々整理されていないけど、一つ一つ分離していって、最後に包摂したい。創造的思考とは？を考えるために、思考、推論、などの一般的に信頼されているものを集めたい。これまでどう言われてきたか。

このページは、そのうちの推論を、これまでどう数えられ、どう言われてきたかから見ます。答えは、Claude が原典を読んで書いています。

<div class="reader-lead"><span class="reader-lead__label">今の答え</span>
読んだ論者の多くは、結論が前提から必ず出るかを、推論を分ける切れ目の一つにしています。アリストテレスは前提から「必ず出てくる」シュロギスモス（三段論法とも訳されます）を帰納から分け、パースは分析的か総合的かで分けました。カントは、まず間に立つ判断が要るかで直接と間接の推理に分け、そのあとで、結論に必然を与えるかで理性の推理と判断力の推理を分けました。いまの哲学の事典は、前提が結論を必ず支えるか、確からしくするだけかで分ける説明を、いくつかある案の一つとして紹介し、少なくとも入門向けの説明では分け方に合意は無い、と書いています。分け方が主に割れるのは、必ず出ない側です。この側は知識を広げる側とほぼ重なりますが、ぴったりとは重なりません。パースは、確からしくしか出ない演繹（袋の豆の 3 分の 2 が白いと分かっていれば、無作為に取った一握りも、おそらくおよそ 3 分の 2 が白い）も挙げています。ミルは、推論はふつう帰納と推理の二つと言われる、と紹介したうえで、その両方の基礎に、個別のことから個別のことへ進む推論を置きました。アリストテレスは『トピカ』で問答の議論をシュロギスモスと帰納に分け（『分析論前書』では、事例を尽くした帰納の結論は必ず成り立つとしています）、カントは必ず出ない側を帰納と類推に、パースは 1883 年の論文で、引くのが数えられるものか性質かで、帰納と仮説に分けました。数が二つにも三つにもなるのは、ここをどう切るかの違いです。類推の置き場はさらに割れ、帰納の一つ、あるいは完全な帰納に届かない議論（アリストテレス・ミル）、帰納と並ぶ一つ（カント）、三つの形の組み合わせ（パース）、事実についての推論すべての土台（ヒューム）と、互いに食い違います。必ず出る側にも異論があり、ミルは、三段論法の結論は前提に先に入っているという批判に、反論できないと認めました。<br><br>ここから、このページは次のように定めます（このページの読み）。推論とは、分かっていることから分かっていないことを引き出す働きです。その形を、このページでは、まず結論が前提から必ず出るかで二つに分けます。必ず出ない側は、何が似ていると当てにするかで分かれます。見ていない事例が見た事例に似ていること（帰納）、性質の合う説明が当たっていること（仮説）、似ている一つが別の一つに似ていること（類推）です。必ず出る側は前提の外へ出ず、広げる側はどれも「似ている」ことを当てにするので、どの形も、それだけでは結論を確かにしきれません。
<ul class="reader-lead__list">
<li><b><a href="#rs-count">推論は、いくつに数えられてきたか</a></b>：二つ・三つの数え方と三段の分け方を、誰が、何を単位に数えたかで並べます。</li>
<li><b><a href="#rs-map">四つの形を、何から何へ推論するかで並べる</a></b>：このページが並べる四つの形を、何から何へ推論するかと、それだけでは何を確かにできないかで見ます。</li>
<li><b><a href="#rs-deduction">演繹は、必ず出るが、前提の外へは出ない</a></b>：アリストテレスの定義、三段論法と順に導くこととを分けて見たデカルト、ミルの「論点先取ではないか」という問いです。</li>
<li><b><a href="#rs-induction">帰納は、未来が過去に似ることを、事例では示せない</a></b>：ヒュームの問いと、パースの「引く数を増やせば直っていく」という見方です。</li>
<li><b><a href="#rs-hypothesis">仮説は、性質を引くので、厳密には数えられない</a></b>：パースが仮説を帰納と見分けた所です。</li>
<li><b><a href="#rs-analogy">類推の席は、数え方で変わる</a></b>：五人が類推をどこに置いたかを並べます。</li>
<li><b><a href="#rs-wrap">分けた形は、互いの中に見つかる</a></b>：問いへの答えと、ほかのページへのつながりです。</li>
</ul>
</div>
<!--UML:class 推論-->
<!--UML:wip プロパティ | 確認待ち-->
<!--UML:wip メソッド | 確認待ち-->
<!--UML:op 推論する | 分かることから、分からないことを引く-->
<!--UML:attr 第一の切れ目 | 結論が前提から必ず出るか-->
<!--UML:attr 広げる側の当て | 「似ている」こと-->

<!--FIGURE:reasoning-definition-->

<details><summary>要点 — 定義・このページの視点・効く条件</summary>

🚧 工事中です。

</details>

## 推論を、一旦どう定義するか

<!--CP:definition-->
<!--OPEN-->

🚧 工事中です。

## 推論は、いくつに数えられてきたか

<!--OPEN-->

<a id="rs-count"></a>このページでは、分かっていることから、まだ分かっていないことを引き出す働きを、推論と呼びます。その種類をいくつに数えるかは、時代と論者で違ってきました。下の表は、読んだ原典と事典の項目から、数え方を並べたものです。「何で分けたか」の列の言葉は、それぞれの原典の書き方から、このページがまとめたものです。

<div class="tablefit">

| 誰が・どこで | 数 | 何で分けたか | 類推（似たものから推測すること）の置き場 |
|---|---|---|---|
| アリストテレス『トピカ』『分析論前書』『弁論術』 | 二つ：シュロギスモス（三段論法）と帰納 | 置いたことから必ず出るか、個別から一般へ進むか | 「例」は、弁論での帰納 |
| カント『論理学』（1800） | 三段の二分：直接の推理と間接の推理。間接の推理は理性の推理と判断力の推理。判断力の推理は帰納と類推 | 間に立つ判断が要るか。結論に必然を与えるか | 帰納と並ぶ、判断力の推理の一つ |
| ミル『論理学体系』（1843） | ふつうは二つ（推理と帰納）と言われる、と紹介する。本の題も「推理と帰納の論理学の体系」。ミル自身は、その両方の基礎に個別から個別への推論を置く（第 2 巻 第 1 章 §3） | — | ふつうの使い方では、完全な帰納に届かない議論。数学者のもとの意味（関係の類似）なら、完全な帰納にもなりうる |
| パース（1878・1883） | 三つ：演繹・帰納・仮説 | 演繹か、知識を広げる推論か。広げるなら、引くのが数えられるものか、性質か | 帰納と仮説のあとに演繹が続く、組み合わせ |
| 『インターネット哲学百科事典』の項目「演繹的な論証と帰納的な論証」 | 二つ：演繹と帰納（哲学者がふつう分けるものとして。二つに収まらない論証がある、という批判も紹介） | 少なくとも入門向けの説明では分け方に合意は無いとし、前提が結論を必ず支えると言うか、確からしくすると言うだけか、をその案の一つとして紹介 | — |
| 『スタンフォード哲学百科事典』の項目「アブダクション」（2011・2025 改訂） | 三つ：演繹・帰納・アブダクション | 帰納とアブダクションはどちらも知識を広げ、説明の良さを頼りにするかで分かれる | — |
| 心理測定の CHC の整理（マグルー 2009） | 流動性知能（Gf）の下に、狭い能力を五つ（一般的な系列推論・帰納・量的推論・ピアジェ的推論・推論の速さ） | 知能検査の因子分析の研究を踏まえ、狭い能力として分類されているか | 名の付いた能力は無い |

</div>

アリストテレスは『トピカ』で、問答の議論には帰納とシュロギスモスの二つの種類がある、と書きました。『分析論前書』の終わり近くでは、確信はどれもシュロギスモスか帰納から来る、と書いたうえで、帰納・例・還元・反論・エンテューメーマ（ありそうなことやしるしから推し量る推論）を、続けて並べています。

『弁論術』では、例を弁論での帰納、エンテューメーマを弁論でのシュロギスモスと呼び、証明で説得する人は、この二つのどちらかを使っていて、ほかの道は無い、と書きました。

カントの『論理学』（弟子のイェッシェが編んだ本）は、推理をまず、間に立つ判断の要らない直接の推理と、要る推理とに分けます。間に立つ判断の要る推理は、理性の推理（三段論法）と、判断力の推理の二つです。

判断力の推理には、多くのものから同じ種類のすべてへ推測する帰納と、二つのものが多くの点で合うことから、同じ原理に属する残りの点でも合うと推測する類推の二つがある、と書きました。帰納と類推は結論に必然を与えないので、理性の推理でなく「論理的な推定」だ、とカントは見ます。

パースは 1878 年の論文で、推論を、分析的な演繹と、総合的な推論とに分け、総合的な推論を帰納と仮説に分けました。1883 年の論文でも、確からしさの推論を、演繹と、知識を広げる推論とに分け、広げる推論を帰納と仮説に分けています。

三つの形の豆の袋の例と、1908 年に三つを探究の三つの段階として並べ直したことは、「[パースの創造的な愛とアブダクションを、Love と呼びたいものにつなぐ](peirce-love-abduction.html#pa-three)」の章「三つの推論」にあります。

いまの数え方も一つではありません。『インターネット哲学百科事典』の項目は、演繹と帰納の二つの区別が、多くの入門の教科書で当たり前のように示されている、と書き、二つしかないとする見方には批判もあることを紹介しています。

『スタンフォード哲学百科事典』の項目「アブダクション」は、アブダクションはふつう、演繹・帰納と並ぶ三つの主な推論の一つと考えられている、と書きます。

心理学で頭の能力を測る研究の整理（CHC）は、新しい問題を解く力（流動性知能）の下に、帰納や一般的な系列推論など、測れる推論の能力を五つ並べています。そこに、仮説を思いつく力や類推の名の付いた能力はありません。詳しくは「[知能とは](intelligence-structure.html#ca-chc)」にあります。

並べてみると、数が分かれるのは、何を単位に数えるかが違うからのように見えます（このページの読み）。結論が必ず出るかで切ると、二つになります。広げる推論を、何を引くかでさらに切ると、パースの三つになります。

間に立つ判断が要るかと、必然を与えるかで切ると、カントの形になります。知能検査の因子分析の研究を踏まえた分類で切ると、心理測定の狭い能力になります。類推は、どの単位で数えるかによって、帰納の一種にも、独立の一つにも、三つの組み合わせにもなってきました。
<!--UML:genset 数え方 | アリストテレス・カント・ミル・パース・CHC-->
<!--UML:constraint 分け方に、合意があると読まない-->

<details><summary>詳しく — 原文の鍵の文</summary>

- アリストテレス『トピカ』第 1 巻 第 12 章（Pickard-Cambridge 訳）：「we must distinguish how many species there are of dialectical arguments. There is on the one hand Induction, on the other Reasoning.」
- アリストテレス『分析論前書』第 2 巻 第 23 章（Jenkinson 訳）：「For every belief comes either through syllogism or from induction.」第 25 章は還元（reduction）、第 26 章は反論、第 27 章はエンテューメーマ。
- アリストテレス『弁論術』第 1 巻 第 2 章（Rhys Roberts 訳）：「I call the enthymeme a rhetorical syllogism, and the example a rhetorical induction. Every one who effects persuasion through proof does in fact use either enthymemes or examples: there is no other way.」
- カント『論理学』（イェッシェ編、1800。アカデミー版 第 9 巻）§42（p.114）：「Alle Schlüsse sind entweder unmittelbare oder mittelbare.」§43：「alle mittelbaren Schlüsse hingegen sind entweder Vernunftschlüsse oder Schlüsse der Urtheilskraft.」§84（p.132）の見出し：「Induction und Analogie - die beiden Schlußarten der Urtheilskraft.」注 2（p.133）：「Induction und Analogie sind daher keine Vernunftschlüsse, sondern nur logische Präsumtionen oder auch empirische Schlüsse」。
- 『インターネット哲学百科事典』「Deductive and Inductive Arguments」（Timothy Shanahan）：二つの区別は「usually presented as straightforward, such as in many introductory philosophy textbooks」。また、二つしか無いとする見方を、ゴヴィア（1987）が「the positivist theory of argument」と呼んだ、と紹介する（ゴヴィアは、この項目の紹介による）。
- 『スタンフォード哲学百科事典』「Abduction」（Igor Douven、2011 初出・2025 改訂）：「Abduction is normally thought of as being one of three major types of inference, the other two being deduction and induction.」帰納とアブダクションは「both are ampliative」で、アブダクションには説明への訴えがある。

</details>

## 推論という語は、どこから来たか

<!--CP:origin-->
<!--OPEN-->

🚧 工事中です。

## 四つの形を、何から何へ推論するかで並べる

<!--OPEN-->

<a id="rs-map"></a>このページが表に並べる四つは、カントの分け方とも違います。問いに出てくる演繹・帰納・仮説の三つに、数え方によって席の揺れる類推を足したものです。カントの直接の推理（判断の形だけを変える推理）や、アリストテレスが例と並べて書いた還元は、行にしていません。表の列の立て方も、どの著者の分け方でもなく、このページがしたものです。

<div class="tablefit">

| 形 | 何から何へ推論するか | 当てにしているもの | それだけでは確かにできない所 |
|---|---|---|---|
| 演繹 | 決まりと事例から、結果へ | 前提が正しいこと | 結論は前提に含まれていたものの外へ出ない、と問われてきた（ミル） |
| 帰納 | 事例と結果から、決まりへ | 見た事例が、見ていない事例に似ていること | 未来が過去に似ることは、事例からの議論では示せない（ヒューム） |
| 仮説（アブダクション） | 決まりと結果から、事例へ。目の前の結果を説明するものを推し量る | 性質がいくつも合うこと | 1883 年のパースでは、引くのは性質で、厳密には数え上げられず、ほかのやり方で見積もる。パースはのちに、この頃の仮説は帰納と混ざっていた、と書いた |
| 類推 | 似ている一つから、似ている別の一つへ | 似ている所が、結論で言いたい性質とつながっていること | 似ている所・違う所・まだ調べていない所の比べで、強さが決まる（ミル） |

</div>

演繹・帰納・仮説の「何から何へ」は、パースの 1878 年の論文が、規則（このページの表の「決まり」）・事例・結果の三つの文の並べ替えで書いた形です。類推の行は、アリストテレスの「例」とミルの類推の書き方から置きました。
<!--UML:attr 形 | 演繹・帰納・仮説・類推-->

## 演繹は、必ず出るが、前提の外へは出ない

<!--OPEN-->

<a id="rs-deduction"></a>演繹の強みは、前提が正しければ、結論が必ず正しいことです。アリストテレスの定義の「必ず出てくる」が、この強みを言っています。

必ず出るという強みは、まだ知らないことを知る助けになるのでしょうか。デカルトは『方法序説』（1637）で、この問いに触れています。三段論法と、論理学のほかの教えの大部分は、物事を学ぶよりも、すでに知っていることを人に説明するのに役立つ、と第 2 部に書きました。

一方で、幾何学者が難しい証明にたどり着くときに使う、単純でやさしい根拠の長い鎖は、手本にしています。デカルトは、人が知りうることは、みな同じようにつながっている、と思い描きました。

偽を真と受け取らず、一つを別の一つから導く順番を守れば、どれほど遠いことにも最後にはたどり着く、と続けます。三段論法と、順に導いていくこととを、分けて見ている、と読めます（このページの読み）。

同じ本の第 6 部には、導くだけでは決まらない所も書かれています。自然の個々の結果は、原理からいくつもの違った仕方で導けてしまい、そのどれによるのかを見分けるには、実験を探すしかない、というのです。

結論が必ず出るという強みは、そのまま限界にもなる、と問われてきました。ミルは『論理学体系』で、「人はみな死ぬ。ソクラテスは人である。だからソクラテスは死ぬ」という三段論法を例に、次の批判を紹介し、反論できないと認めています。

人がみな死ぬと言えるのは、ソクラテスも死ぬとすでに分かっているからで、結論は前提に先に入っている。だから三段論法は、論点先取（証明すべきことを前提に置いてしまうこと）ではないか、という批判です。

ミルの答えは、三段論法を捨てることではありませんでした。ミルは、推論はどれも個別のことから個別のことへ進み、「人はみな死ぬ」のような一般の文は、すでにした推論の記録と、次の推論のための短い式だ、と置き直しました。演繹の芯に、事例から広げる推論を見つけた、と読めます。

<details><summary>詳しく — 原文の鍵の文</summary>

- アリストテレス『分析論前書』第 1 巻 第 1 章（Jenkinson 訳）：「A syllogism is discourse in which, certain things being stated, something other than what is stated follows of necessity from their being so.」
- デカルト『方法序説』第 2 部（アダンとタヌリの全集 第 6 巻 p.17。1637 年の初版では pp.18–19）：論理学について「ses syllogismes & la pluspart de ses autres instructions seruent plutost a expliquer a autruy les choses qu'on sçait […] qu'a les apprendre」。続く四つの規則（pp.18–19）は、明らかに真と知ったことだけを受け取る、難しい問題を分ける、単純なものから順に進む、もれなく数え上げて見直す、という考えの進め方の決まりで、この本は推論の種類を数えていない。
- 同 第 2 部（p.19。初版 pp.20–21）：幾何学者の「longues chaisnes de raisons, toutes simples & faciles」から思い描いたこととして、「pouruû seulement qu'on s'abstiene d'en receuoir aucune pour vraye qui ne le soit, & qu'on garde tousiours l'ordre qu'il faut, pour les déduire les vnes des autres」なら、たどり着けないほど遠いものは無い。
- 同 第 6 部（pp.64–65。初版 p.65）：個々の結果は、原理から「il peut en estre déduit en plusieurs diuerses façons」。そのどれによるのかを見つけるには「chercher derechef quelques experiences」のほかに手だてを知らない。
- ミル『論理学体系』第 2 巻 第 3 章 §2（第 8 版 p.140）：三段論法は論点先取だという批判について「This doctrine appears to me irrefragable」。
- 同 §4（p.146）：「All inference is from particulars to particulars: General propositions are merely registers of such inferences already made, and short formulae for making more」。

</details>

## 帰納は、未来が過去に似ることを、事例では示せない

<!--OPEN-->

<a id="rs-induction"></a>帰納は、いくつもの事例から決まりを引き出します。アリストテレスは『トピカ』で、帰納を、個別のことから一般のことへ進むことと書きました。『分析論前書』で帰納をシュロギスモスの形に組むときは、すべての事例を数え上げて進む、とも書いています。けれど、ふつう事例は数え尽くせません。

ヒュームは『人間知性研究』で、経験からの推論はみな、未来が過去に似るという前提に立っている、と書きました。その前提を経験からの議論で示そうとすると、議論そのものが同じ前提に立ってしまいます。だから、どれほど規則正しく続いてきたことも、それだけでは、この先も続くことの証明にならない、とヒュームは見ます。

パースは 1883 年の論文で、知識を広げる推論（帰納と仮説）を、無作為に引いた見本から割合を推し量ることとして書きました。引く数が少ないうちは割合が外れうるが、引く数を増やせば、割合は正しい値に近づいていく、と書きます。帰納は、一度で正しくはならないが、引き続けることで直っていく推論として置かれています。

<details><summary>詳しく — 原文の鍵の文</summary>

- アリストテレス『トピカ』第 1 巻 第 12 章：帰納は「a passage from individuals to universals」。『分析論前書』第 2 巻 第 23 章：帰納から組むシュロギスモス（「the syllogism which springs out of induction」）では「induction proceeds through an enumeration of all the cases」。
- ヒューム『人間知性研究』第 4 節 第 2 部（Open Court 版 1907, p.37）：経験からの議論は、過去と未来が似ることを証明できない。「since all these arguments are founded on the supposition of that resemblance」。
- パース「蓋然的推論の理論」（1883, p.143）：「In ampliative reasoning the ratio may be wrong, because the inference is based on but a limited number of instances; but on enlarging the sample the ratio will be changed till it becomes approximately correct.」

</details>

## 1883 年のパースでは、仮説は性質を引くので、厳密には数えられない

<!--OPEN-->

<a id="rs-hypothesis"></a>仮説は、目の前の結果から、それを説明するものを推し量ります。パースは 1878 年の論文で、仮説は帰納とよく似ていて、二つを取り違えた論理学者もいる、と書き、仮説は「性質の帰納」と呼ばれてきた、と添えています。ある種類に属するものの性質がいくつも目の前のものに見つかるので、その種類の性質を全部持っているだろう、と推測するからです。

1883 年の論文では、二つの違いを、何を引くかで書き分けました。帰納で無作為に引くのは、数えられるものです。仮説で引くのは性質で、性質は厳密には数え上げられず、ほかのやり方で見積もるしかない、とパースは書きました。

ただしパースはのちに、二十世紀の初めまでに書いたものの多くで仮説と帰納を混ぜていた、と振り返り、1883 年の論文で仮説と呼んだものは、むしろ量の帰納に近い、と書いています。
<!--UML:constraint 1883 年の仮説を、のちのアブダクションと読まない-->

仮説が探究の中で何をするのか、どんな心の働きから生まれるのかは、「[パースの創造的な愛とアブダクションを、Love と呼びたいものにつなぐ](peirce-love-abduction.html#pa-musement)」の章「遊びの中で、仮説が生まれる」にあります。

<details><summary>詳しく — 原文の鍵の文</summary>

- パース「演繹、帰納、仮説」（1878）：「The analogy of hypothesis with induction is so strong that some logicians have confounded them. Hypothesis has been called an induction of characters.」
- パース「蓋然的推論の理論」（1883, p.143）：「In induction, the instances drawn at random are numerable things; in hypothesis they are characters, which are not capable of strict enumeration, but have to be otherwise estimated」。
- パース、ポール・ケーラスへの手紙の下書き（1910 年ごろ。*Collected Papers* 8.227・8.234）：「in almost everything I printed before the beginning of this century I more or less mixed up Hypothesis and Induction」。1883 年の論文について「what I there call hypothesis is so far from being that, that it is rather Quantitative than Qualitative Induction」。

</details>

## 類推の席は、数え方で変わる

<!--OPEN-->

<a id="rs-analogy"></a>パースの三つの形の分け方には、類推だけの席がありません。けれど、カントは、類推に帰納と並ぶ席を与えていました。読んだ五人は、それぞれの場所に類推を置いています。

アリストテレスは『分析論前書』で、帰納と並べて「例」という推論を書きました。テーバイ人とフォキス人の隣国どうしの戦争が悪い結果になったことから、隣国と戦うのは悪い、と示し、それをアテナイ人とテーバイ人の戦争に当てます。

アリストテレスは、これを、部分から全体へでも、全体から部分へでもなく、同じものの下にある部分から部分への推論だ、と書きました。すべての事例から証明する帰納と違い、似た事例から、当の事例へ結論を当てます。『弁論術』では、この例を、弁論での帰納と呼んでいます。

ヒュームは、事実についての推論はみな、一種の類推に立っている、と書きました。似た原因からは同じ結果が出る、と期待することです。原因がまったく似ていれば類推は完全で、似かたが落ちるほど推論の力も落ちる、と見ます。『人間知性研究』には帰納の語は出てきませんが、経験から推し量る推論の土台に、類推を置いたことになります。

カントは、類推を、帰納と並ぶ判断力の推理の一つとしました。帰納は、同じ種類の多くのものに当てはまることから、残りのものにも当てはまると推測します。類推は、同じ種類の二つのものが多くの点で合うことから、一方で知っている残りの点も、同じ原理に属する限り、もう一方で合うと推測します。

カントは二つの違いを、帰納は「多くの中の一つ、だからすべてに」、類推は「一つの中の多く、だから残りも」と書き分けました。どちらも結論に必然を与えないので、経験の知識を広げるのに欠かせないが、用心して使うべきだ、とも書いています。

ミルは、類推の語は、ふつう、帰納に似ているが完全な帰納には届かない議論の名として取られている、と書き、これほど緩く、いろいろな意味で使われる語は無い、と断りました。ウェイトリーが、数学者が使ったもとの意味に従って、類推を「関係の類似」と定めたことも紹介しています。

もの同士が似ているのでなく、関係の置かれ方が似ていることです。この意味の類推は、似ている所が肝心な所だと示せれば、完全な帰納にもなりうる、とミルは書きます。

そのうえでミルが扱うのは、ふつうの使い方の、完全な帰納に届かない、どんな種類の似かたからの議論です。二つのものが一つかいくつかの点で似ていて、一方について言えることを、他方についても言う、という形です。強さは、確かめた似ている所と違う所、まだ調べていない所の広さの比べで決まります。

完全な帰納が得られるときには、研究者は類推を、もっと厳しい調べの向きを示す道しるべとしか見ない、とミルは書きます。それでも、どれほど薄い類推も、次に試す実験や観察を思いつかせる点で、この上ない値打ちを持ちうる、と書いています。

パースは 1883 年の論文で、類推では、引く集まりが小さく、同じ事例を二度引かない、と書き、その推測の仕方を、帰納と仮説のあとに演繹が続く組み立てとして読み解きました。

地球・火星・木星・土星が自転しているので、ほかの惑星も自転しているだろう、と推測する例で、手元の四つを、大きな惑星という自然な種類からの無作為の標本とみなして、その種類のものはみな自転すると推測し（帰納）、残りの惑星はその種類の性質をいくつも持つので同じ種類に入ると推測し（仮説）、だから残りも自転すると引く（演繹）、という組み立てです。

三つの形の分け方で類推に独立の席が無いのは、類推が、どの形にも入り込んでいるからかもしれません。アリストテレスでは帰納の隣か帰納の一つとして、カントでは帰納と並ぶ一つとして、ヒュームでは経験から推し量る推論の下に、パースでは三つの形の組み合わせとして現れます。

三つの形のどれにも収まりきらず、どれからも切り離せない働きとして、このページは類推を置いておきます（このページの読み）。ミルが紹介した「関係の類似」は、pjdhiro の言う構造の類似に近いのかもしれません。

構造の類似を、類推と呼び分けるわけは「[構造類似とは](structural-similarity.html)」に、同じ一つの対象の別々の所に触れて答えが分かれる場合は「[群盲象を評すとは](blind-men-elephant.html)」にあります。離れたものの構造を重ねる働きが、心理学や認知科学でどう研究されてきたかは、独立ページ「[類推とは](analogy.html)」で見ます。
<!--UML:attr 類推の席 | どの形にも入り込む-->

<details><summary>詳しく — 原文の鍵の文</summary>

- アリストテレス『分析論前書』第 2 巻 第 24 章：例は「reasoning from part to part, when both particulars are subordinate to the same term, and one of them is known」。帰納と違い、すべての事例から証明せず、結論を当の事例に当てる。
- ヒューム『人間知性研究』第 9 節（Open Court 版 1907, p.108）：「All our reasonings concerning matter of fact are founded on a species of Analogy, which leads us to expect from any cause the same events, which we have observed to result from similar causes.」
- カント『論理学』§84 注 1（アカデミー版 第 9 巻 p.133）：帰納は「Eines in Vielen, also in Allen」、類推は「Vieles in Einem (was auch in Andern ist), also auch das Übrige in demselben」。注 3：二つは経験の知識を広げるのに「nützlich und unentbehrlich」だが、経験の確かさしか与えないので「mit Behutsamkeit und Vorsicht」使う。
- ミル『論理学体系』第 3 巻 第 20 章 §1（p.393）：類推の語は、ふつう「some kind of argument supposed to be of an inductive nature, but not amounting to a complete induction」と取られている。ウェイトリーは、数学者のもとの意味に従って「Resemblance of Relations」と定めた。この意味の類推は「it may amount to nothing, or it may be a perfect and conclusive induction」。§2（pp.393–394）：ふつうは、完全な帰納に届かない、どんな種類の似かたからの議論にも、類推の名を広げる。
- 同 §3（pp.396–397）：完全な帰納が得られるときには、研究者は類推を「a mere guide-post, pointing out the direction in which more rigorous investigations should be prosecuted」とする。どれほど薄い類推も、実験や観察を思いつかせる点で「of the utmost value」でありうる。
- パース「蓋然的推論の理論」（1883, pp.158–160）：「reasoning from analogy」では「the class sampled is small, and no instance is taken twice」。類推の式について「We have evidently here an induction and an hypothesis followed by a deduction」。有限の集まりの事例を足していき、集まりを尽くすと（「by the exhaustion of the class」）、類推は知識を広げる性格を失い、完全帰納という演繹になる、とも書く。

</details>

## 分けた形は、互いの中に見つかる

<!--OPEN-->

<a id="rs-wrap"></a>冒頭の問いは、推論はいくつの種類に数えられてきたか、その中で四つの形はどういう関係に置かれ、それぞれ、それだけでは何を確かにできないか、でした。答えは冒頭に置いたとおりで、多くの論者が、結論が前提から必ず出るかを切れ目の一つにし、必ず出ない側の分け方と、類推の置き場で割れます。

並べてみると、読んだ論者に共通するのは、形を区別しながら、一つの形の芯に別の形を見つけていることです。アリストテレスは例を帰納の中に、ミルは演繹の芯に個別から個別への推論を、ヒュームは経験から推し量る推論の芯に類推を見つけました。

パースは、仮説が性質の帰納と呼ばれてきたことを紹介し、類推の中に三つの形を見つけました。推論の形は、分けて名前を付けられてきましたが、互いから切り離されて働いてはいない、と読めます（このページの読み）。
<!--UML:constraint 形を、切り離されて働くものと読まない-->

このページの定め方では、知識を広げる側の形は、どれも「似ている」ことを当てにします。形が互いの中に見つかるのも、そのためかもしれません（このページの読み）。どの形も、それだけでは知識を確かなものにしきれません。

「考える」という語が何を指してきたかは「[思考とは](thinking.html)」に、頭の能力がどう分けられ、測られてきたかは「[頭脳の能力の目次](cognitive-abilities.html)」にあります。新しい考えを生み、確かめ、よくしていく力の全体は「[創造的思考とは](creative-thinking.html)」にあります。推論の形の一つとしての類推は、「[類推とは](analogy.html)」で見ています。
<!--UML:assoc 思考 | 思考の一つの形 | 思考.推論-->
<!--UML:assoc 創造的思考 | 考えを生み、確かめる力 | 創造的思考.推論-->

## プロジェクトデザインの中で、推論は何を指すか

<!--CP:in-this-site-->
<!--OPEN-->

🚧 工事中です。

## やり方

<!--OPEN-->

- **推論する**：分かることから、分からないことを引く。

どの順で何をするかは、🚧 工事中です。

## 保持論点

<!--CP:open-questions-->
<!--OPEN-->

🚧 工事中です。

<!--PART:巻末|原典と、このページの作り方-->

## 原典と、読む順

<a id="rs-sources"></a>このページで読んだ原典は、どれも無料で読めます。古い順に並べます。

- アリストテレス『分析論前書』：Jenkinson の英訳を、[The Internet Classics Archive（MIT）](http://classics.mit.edu/Aristotle/prior.html)で読めます。シュロギスモスの定義は第 1 巻 第 1 章、帰納は第 2 巻 第 23 章、例は第 24 章、還元は第 25 章です。
- アリストテレス『トピカ』と『弁論術』：同じ所で、Pickard-Cambridge の英訳の[『トピカ』](http://classics.mit.edu/Aristotle/topics.html)（二つの種類は第 1 巻 第 12 章）と、Rhys Roberts の英訳の[『弁論術』](http://classics.mit.edu/Aristotle/rhetoric.html)（例とエンテューメーマは第 1 巻 第 2 章）を読めます。
- デカルト『方法序説』（1637）：初版を、スミソニアン図書館の走査で [Internet Archive](https://archive.org/details/discoursdelamet00desca) から読めます。頁の番号は、アダンとタヌリの全集 第 6 巻（1902、Toronto 大学の走査で [Internet Archive](https://archive.org/details/oeuvresdedesca06desc)）のものです。三段論法と四つの規則、根拠の鎖は第 2 部、実験で見分けることは第 6 部です。日本語では、[山形浩生の訳](https://www.genpaku.org/dcart01/dcart10j.pdf)（1999、訳者が未完成のベータ版と断っています）を無料で読めます。
- ヒューム『人間知性研究』（1748）：Open Court 版（1907）の Cornell 大学図書館の走査を [Internet Archive](https://archive.org/details/cu31924014603967) で読めます。帰納の問いは第 4 節 第 2 部、類推は第 9 節「動物の理性について」です。
- カント『論理学』（イェッシェ編、1800）：アカデミー版 第 9 巻を、Duisburg-Essen 大学の [Kant im Korpus](https://korpora.org/kant/aa09/114.html) で、頁ごとに読めます。推理の分け方は §41–43（p.114）、帰納と類推は §81–84（[pp.131–133](https://korpora.org/kant/aa09/132.html)）です。
- ミル『論理学体系』（1843）：第 8 版（New York, 1874）の米国議会図書館の走査を [Internet Archive](https://archive.org/details/systemoflogicrat01mill) で読めます。三段論法の問いは第 2 巻 第 3 章、類推は第 3 巻 第 20 章「類推について」です。
- パース「演繹、帰納、仮説」（1878）：*Popular Science Monthly* 第 13 巻を [Wikisource](https://en.wikisource.org/wiki/Popular_Science_Monthly/Volume_13/August_1878/Illustrations_of_the_Logic_of_Science_VI) で読めます。
- パース「蓋然的推論の理論」（1883）：『Studies in Logic by Members of the Johns Hopkins University』pp.126–181 を、Toronto 大学の走査で [Internet Archive](https://archive.org/details/studiesinlogic00peiruoft) から読めます。類推は pp.158–160 です。
- 『インターネット哲学百科事典』の項目「[Deductive and Inductive Arguments](https://iep.utm.edu/deductive-inductive-arguments/)」（Timothy Shanahan）と、『スタンフォード哲学百科事典』の項目「[Abduction](https://plato.stanford.edu/entries/abduction/)」（Igor Douven）は、どちらもウェブで読めます。いまの数え方を見るために引きました。

<details><summary>出典</summary>

出典：Aristotle, *Prior Analytics*, trans. A. J. Jenkinson（[The Internet Classics Archive・全文](http://classics.mit.edu/Aristotle/prior.mb.txt)で本文照合済（訳）。I.1・II.23–27）。Aristotle, *Topics*, trans. W. A. Pickard-Cambridge（[全文](http://classics.mit.edu/Aristotle/topics.mb.txt)で本文照合済（訳）。I.12）。Aristotle, *Rhetoric*, trans. W. Rhys Roberts（[全文](http://classics.mit.edu/Aristotle/rhetoric.mb.txt)で本文照合済（訳）。I.2）。Descartes, R. (1637) *Discours de la méthode*, Leyde: Ian Maire（[Internet Archive `discoursdelamet00desca`](https://archive.org/details/discoursdelamet00desca)・Smithsonian Libraries の走査で本文照合済。pp.18–21・64–65）。同じ本文を *Œuvres de Descartes*, publiées par C. Adam & P. Tannery, t. VI, Paris: Léopold Cerf, 1902（[Internet Archive `oeuvresdedesca06desc`](https://archive.org/details/oeuvresdedesca06desc)・Toronto 大学の走査で本文照合済。pp.17–19・64–65）。Kant, I. (1800) *Logik. Ein Handbuch zu Vorlesungen*, hrsg. G. B. Jäsche（Akademie-Ausgabe Bd. IX。[Kant im Korpus](https://korpora.org/kant/aa09/114.html) で本文照合済。§§41–44 pp.114–115・§§81–84 pp.131–133）。Hume, D. (1748) *An Enquiry Concerning Human Understanding*（Chicago: Open Court, 1907。[Internet Archive `cu31924014603967`](https://archive.org/details/cu31924014603967)・Cornell 大学図書館の走査で本文照合済。§IV Part II p.37・§IX p.108）。Mill, J. S. (1843) *A System of Logic, Ratiocinative and Inductive*（8th ed., New York: Harper & Brothers, 1874。[Internet Archive `systemoflogicrat01mill`](https://archive.org/details/systemoflogicrat01mill)・米国議会図書館の走査で本文照合済。Book II ch.III pp.140–146・Book III ch.XX §§1–3 pp.393–397）。Peirce, C. S. (1878) "Deduction, Induction, and Hypothesis", *Popular Science Monthly* 13, pp.470–482（[Wikisource](https://en.wikisource.org/wiki/Popular_Science_Monthly/Volume_13/August_1878/Illustrations_of_the_Logic_of_Science_VI) で本文照合済）。Peirce, C. S. (1883) "A Theory of Probable Inference", in *Studies in Logic by Members of the Johns Hopkins University*, Boston: Little, Brown, pp.126–181（[Internet Archive `studiesinlogic00peiruoft`](https://archive.org/details/studiesinlogic00peiruoft)・Toronto 大学の走査で本文照合済。pp.143・158–160）。Shanahan, T. "Deductive and Inductive Arguments", *Internet Encyclopedia of Philosophy*（[iep.utm.edu](https://iep.utm.edu/deductive-inductive-arguments/) で本文照合済）。Douven, I. (2011, substantive revision 2025) "Abduction", *Stanford Encyclopedia of Philosophy*（[plato.stanford.edu](https://plato.stanford.edu/entries/abduction/) で本文照合済。§1）。CHC の整理は「[知能とは](intelligence-structure.html)」の出典（McGrew 2009）による。

</details>

## このページについて

<a id="rs-method"></a>このページは、pjdhiro の問いに、Claude が原典を読んで書いたものです。原典は、事典の項目を除く九つ（アリストテレスの三つ・デカルト・ヒューム・カント・ミル・パースの二つ）を、それぞれの走査や全文の写しで、引いた箇所の前後の節まで読みました。いまの数え方は、二つの哲学の事典の項目で見ました。英文・ドイツ語・フランス語の訳は、どれも Claude です。二つの表の列の立て方、デカルトが三段論法と順に導くこととを分けて見ているという読み、数が分かれるのは数える単位が違うからという読み、四つの形が互いの中に見つかるという読みは、Claude がしたものです。pjdhiro の言葉は、考える力の整理について Claude と話したときのものです。
