# 理解負債とは

<div class="reader-lead glow-card" id="cdt-gist"><span class="reader-lead__label">ざっくりいうと</span>
<p>このページは、pjdhiro の問いに Claude が原典を調べて答え、理解負債という語を解説しています。</p>
<p>問い：理解負債とは、何と何の差で、誰がいつから使ってきたのでしょうか。</p>
<p>今のところの答え：コードを作る速さに、人の理解が追いつかないときに積もる差の名で、確かめられたいちばん早い使い方はコーの 2017 年の論文です。</p>
<p>骨格：語が指すもの、新しい差なのか、ほかの呼び名と語の来歴を見て、プロジェクトデザインの中で指すものへと進みます。</p>
</div>

<p class="reader-summary__title">概要</p>

<p class="reader-lead"><span class="reader-lead__label">問い</span>理解負債とは、何と何の差でしょうか。この語は、誰が、いつから使ってきたのでしょうか。</p>

<div class="reader-lead"><span class="reader-lead__label">今の答え</span>
理解負債は、コードを作る速さに、人がそれを理解する速さが追いつかないときに積もる差の名前です。確かめられたいちばん早い使い方は、エイミー・コーの 2017 年の論文で、技術者の頭の中の実装の像と、実際の振る舞いのずれを指しています。AI が生むコードに当てた早い使い方は、ジェイソン・ゴーマンの 2025 年 9 月の記事です。オスマニは、システムにあるコードの量と、人が本当に理解している量との差、と定義しています。語を使ったゴーマンは、差そのものは新しくなく、新しいのは規模だ、と書いています。近い差を認知の負債と呼ぶ M.-A. ストーリーは、新しいのは差が積もる速さと見つけにくさだ、と書いています。四十年前のナウアの論文にも、文書に写せない理論として、同じ差の一つの面が書かれていたと読めます。
</div>
<!--UML:class 理解負債-->
<!--UML:wip プロパティ | 名の無い線 1 本-->
<!--UML:wip メソッド | 確認待ち-->
<!--UML:attr 差 | 作る速さと理解する速さ-->
<!--UML:op 借りる | 理解する時間を、未来の自分たちから借りて、先へ進む-->
<!--UML:op 返す | 後に回した、理解する時間を払う-->
<!--UML:attr 早い使い方 | コー（2017）-->
<!--UML:attr AI への当て方 | ゴーマン（2025）-->
<!--UML:op 手当てする | 周辺では AI に借りて先へ進み、コアは自分で理解して返す-->

<!--FIGURE:comprehension-debt-term-definition-->

<details><summary>要点 — 語の定義・このページの視点・効く条件</summary>

<div class="tablefit cols-2">

| 項目 | 中身 |
|---|---|
| このページの語の定義 | 理解負債は、使っているコードの量や難しさと、人がそれを理解している量との差が積み上がったものです。差を、変える前に理解するのにかかる余分な時間で言う人も、コードの量と理解の量の開きで言う人もいます |
| このページの視点 | 語を使った人ごとの言い方を並べ、共通するところ（差・規模・速さ）を先に見ます。この語が、受け取る人の発達の段階でどう違って受け取られうるかも、推測として並べます |
| 効く条件 | AI の出力を使うときに、自分の理解の外にどれだけ積もっているかを考える足場になります。ほかのページで理解負債の語が出たときに、何を指す語かを確かめる所にもなります |

</div>

</details>

## 理解負債を、一旦どう定義するか

<!--CP:definition-->
<!--OPEN-->

🚧 工事中です。

## 理解負債の語は、何を指すのか

<!--OPEN-->

<a id="cdt-term"></a>理解負債（comprehension debt）は、コードを作る速さに、人がそれを理解する速さが追いつかないときに積もる差の名前です。この語の使い方として確かめられたいちばん早いものは、エイミー・コーの 2017 年の論文です。

コーは、スタートアップで技術を率いた三年を振り返り、技術者の頭の中の実装の像が、実際の振る舞いとずれている度合いを理解負債と呼びました。AI が生むコードにこの語を当てた早い使い方は、ジェイソン・ゴーマンが 2025 年 9 月 30 日に自分のブログに書いた記事です。

ゴーマンは、チームがコードを理解できるより速くコードを作ると、自分が理解負債と呼んできたものが生まれる、と書きました。生成されたコードは、使われていれば、いつか変える時が来る見込みが高い、とゴーマンは書きます。

AI の道具では変えられない時には、人が自分で手を入れる前に、まずコードを理解しなければなりません。ゴーマンは、そのための余分な時間を負債と見ています。

翌月の記事で、ゴーマンは、理解負債を、壊さずに変えるために理解するのにかかる余分な時間、と書き直しました。誰が書いたコードかは問わない書き方です。
<!--UML:attr 時間での言い方 | 変える前に理解する余分な時間-->

<details><summary>出典</summary>

出典：Ko (2017)「[A Three-Year Participant Observation of Software Startup Software Evolution](https://faculty.washington.edu/ajko/papers/Ko2017AnswerDashReflection.pdf)」ICSE-SEIP 2017, pp.3–12（著者の PDF の「Claim 4」で本文を確認。「I regularly encountered comprehension debt, which reflected the extent to which engineers’ mental models of our implementation’s behavior was out of sync with its actual behavior」）／Gorman (2025)「[Comprehension Debt: The Ticking Time Bomb of LLM-Generated Code](https://codemanship.wordpress.com/2025/09/30/comprehension-debt-the-ticking-time-bomb-of-llm-generated-code/)」Codemanship's Blog, 2025-09-30（著者のブログ。当日の [Wayback の記録](https://web.archive.org/web/20250930125313/https://codemanship.wordpress.com/2025/09/30/comprehension-debt-the-ticking-time-bomb-of-llm-generated-code/)で本文を確認。定義の文は「When teams produce code faster than they can understand it, it creates what I've been calling "comprehension debt".」）／Gorman (2025)「[The AI-Ready Software Developer #10 – Comprehension Debt](https://codemanship.wordpress.com/2025/10/26/the-ai-ready-software-developer-10-comprehension-debt/)」2025-10-26（本文で確認。「The extra time it takes to understand code so that we can change it without breaking it is what I call comprehension debt.」）

</details>

## 理解負債は、新しい差なのか

<!--OPEN-->

<a id="cdt-scale"></a>語を使ったゴーマン自身は、この差を新しいものとは見ていません。変える前にまず理解が要る、という意味では、他人が何十年も前に書いた古いシステムでも同じことが起きてきた、と書いています。新しいのは規模です。とても速い生成の道具が、読まれないままのコードを、何百万ものプロジェクトに送り込んでいる、とゴーマンは書きます。
<!--UML:constraint AI が生んだ新しい差と読まない-->

翌月の記事では、ゴーマンは AI を、もとからあった差を速めるものとして書いています。AI の生成を開発につなぐことを、消防ホースをつなぐことにたとえています。水が一度に大量に噴き出すように、コードが一度に大量に出てくる、というたとえです。

ゴーマンは、それが理解負債を生む促進剤（火を燃え広がらせるもの）になる、と書いています。AI がコードを書く前から古いコードは業界の大きな問題で、それが今は社会への脅威になりつつある、というのがゴーマンの見方です。

チームの側から見た近い差についても、同じ見方があります。ソフトウェア工学の研究者のマーガレット＝アン・ストーリーは、その差（認知の負債。次の章で見ます）は新しくなく、新しいのは差が積もる速さと見つけにくさだ、と書いています。
<!--UML:attr 新しいもの | 規模と、差が積もる速さ・見つけにくさ-->

<details><summary>詳しく — 文書に写せない理論（ナウア 1985）</summary>

<a id="cdt-naur"></a>M.-A. ストーリーは、チームが共有する理解（システムがどう動き、どう考えればよいかについて、開発者や関わる人が持つ頭の中の像）を、ピーター・ナウアが「システムの理論」と呼んだもの、と書いています。そのナウアは、1985 年の論文で、プログラムを書くことを、理論を作ることとして見ました。理論を持つプログラマの知識は、文書に記録されたものを本質的に超えている、とナウアは書いています。プログラムの理論は言い表しようがなく、人に結びついています。ナウアは、理論を持つチームが解けると、プログラムは死ぬ、と書きます。死んだプログラムも、コンピュータの上では動き続け、役に立つ結果を出し続けることがあります。死が表に出るのは、変更の求めに賢く応えられなくなったときです。プログラムが生き続けるには、新しい人が理論を受け継ぐことが要ります。そのためには、プログラムの文と文書を読むだけでは足りず、理論を持つ人のそばで働くことが要る、とナウアは書いています。チームが解けたあとに、文書だけから理論を立て直すこと（蘇り）は、厳密には不可能だ、とまで書いています。

ナウアの論文には、のちに理解負債と呼ばれた差の一つの面が、もう書かれていたと読めます。ナウアが書いたのは、コードの量の差でなく、プログラムの文や文書と、人の中にある理論との差でした。

</details>
<!--UML:assoc システムの理論 | ナウア 1985 の一つの面-->

<details><summary>出典</summary>

出典：[Gorman (2025-09-30)](https://codemanship.wordpress.com/2025/09/30/comprehension-debt-the-ticking-time-bomb-of-llm-generated-code/) の古いシステムと規模の段は「If you've worked on legacy systems that were written by other people, perhaps decades ago, you'll recognise this phenomenon. … In that sense, this is nothing new. What is new is the scale of the problem」（書誌は章「[理解負債の語は、何を指すのか](#理解負債の語は何を指すのか)」の出典）／[Gorman (2025-10-26)](https://codemanship.wordpress.com/2025/10/26/the-ai-ready-software-developer-10-comprehension-debt/) の促進剤の段は「Attaching a code-generating firehose to our development process is an accelerant for the creation of comprehension debt. Pre-LLMs, legacy code was a big problem for our industry.」／Storey (2026)「[From Technical Debt to Cognitive and Intent Debt: Rethinking Software Health in the Age of AI](https://doi.org/10.48550/arXiv.2603.22106)」arXiv:2603.22106（著者が置いた版の本文で確認。「Cognitive debt is not new; … What is new is the rate at which this gap can accumulate, and the difficulty of detecting it in AI-assisted development.」。共有の理解をナウアのシステムの理論とするのは p.2 の「Shared understanding: the dynamic mental models that developers, architects, product managers, and other stakeholders hold about how the system works and how it can be reasoned about, what Naur called the "theory of the system"」）／[Naur (1985)](https://doi.org/10.1016/0165-6074(85)90032-8)「Programming as Theory Building」*Microprocessing and Microprogramming* 15(5), pp.253–261（Cockburn『Agile Software Development』2002 の付録への再録を、ウィスコンシン大学の教員の頁に置かれた[写し](https://pages.cs.wisc.edu/~remzi/Naur.pdf)で確認。文書を超える知識は再録の p.231、死と受け継ぎは p.234、蘇りが「strictly impossible」なのは p.235。1985 年の誌面の頁とは照らしていない）

</details>

## ほかの人は、この差をどう呼んでいるのか

<!--OPEN-->

<a id="cdt-others"></a>2026 年には、ほかの人たちもこの語や近い語を使っています。アディ・オスマニは、3 月の記事で、理解負債を、システムにあるコードの量と、人が本当に理解している量との、広がっていく差と定義しています。同じ所で、これを認知の負債とも呼んでいて、二つの語を分けていません。

M.-A. ストーリーは、近い差をチームの側から見て、認知の負債（cognitive debt）と呼びます。先行研究が理解負債と呼んだ、開発者が AI で作れるコードと、本当に理解しているものとの差とは分けて、チームが共有する理解が時間とともに削れていくことを指す語です。

そのうえでM.-A. ストーリーは、生成 AI は、技術的負債を減らしながら、認知の負債と意図の負債の積み上がりを速めるかもしれない、としています。
<!--UML:attr 量での言い方 | コードの量と理解の量の差-->
<!--UML:distinct 認知の負債 | チームの共有の理解の削れ-->
<!--UML:genset 言い方 | コー（2017）・ゴーマン（2025）・オスマニ（2026）-->

<a id="cdt-coined"></a>理解負債の語は、2017 年の論文にも、2025〜26 年の何人かの記事や投稿にも出てきます。語がどう伝わったのかは、まだ分かっていません。
<!--UML:constraint コーと 2025 年の使い方を、つながると読まない-->

<details><summary>詳しく — 語は誰が作ったと言われているか</summary>

オスマニは、2026 年 1 月の記事と 11 月の X の記事で、語を作ったのは Jeremy Twei だと書いています。X の名は @jeremytwei です。指しているのは、2026 年 1 月 26 日（世界時）の X の投稿です。AI エージェントでコードを書く割合が増えていくなかで、理解負債を積み上げていないか、と AI 研究者のアンドレイ・カルパシーに問いかけた投稿でした。ゴーマンの記事は、それより四か月ほど早く同じ語を使っています。ソフトウェアでの使い方は、コーの 2017 年の論文がさらに早いです。

出典：Jeremy（[@jeremytwei の X の投稿](https://x.com/jeremytwei/status/2015886793955229705)、2026-01-26 世界時。本文で確認。「do you find yourself accumulating "comprehension debt"」）／Osmani (2026)「[The 80% Problem in Agentic Coding](https://addyo.substack.com/p/the-80-problem-in-agentic-coding)」著者の Substack、2026-01-28（本文で確認。「Jeremy Twei coined the perfect term for this: comprehension debt.」）／Osmani (2026)「[Critical thinking when agents do the work](https://x.com/addyosmani/status/2117512471930167377)」著者の X の記事、2026-11-03（本文で確認。「comprehension debt (a term coined by Jeremy Twei)」）

</details>

同じ形の差を、ソフトウェアの外（経営・心・発達の段階・社会の変化）に探し、人はなぜ負債を負ってまで進むのかを問う読み物は、[昔から積もった理解負債は、AI で清算されるのか](comprehension-debt.html)です。
<!--UML:assoc 理解負債の清算 | ソフトウェアの外の同じ差 | 理解負債の清算.問い-->

理解負債の語が借りている「負債」そのものを、貸し手と借り手の間の約束として見る概念ページは、[負債とは](debt.html)です。
<!--UML:general 負債 | 語が借りている「負債」-->

<details><summary>出典</summary>

出典：Osmani (2026)「[Comprehension Debt - the hidden cost of AI generated code.](https://addyosmani.com/blog/comprehension-debt/)」2026-03-14（著者のブログ。本文で確認）／Storey (2026) の書誌は章「[理解負債は、新しい差なのか](#理解負債は新しい差なのか)」の出典（理解負債と分けるのは pp.2–3 の「Related work describes 'comprehension debt' as … Our use of the term, however, focuses on the team-level and longitudinal dimension」、加速は「generative AI may reduce technical debt while simultaneously accelerating the accumulation of cognitive and intent debt」）

</details>

## 理解負債という語は、どこから来たか

<!--CP:origin-->
<!--OPEN-->

昔からあったのか、という問いには、この語や近い語を使った人の何人かが、手がかりを書いています。

<div class="tablefit ks-stack">

| 誰が | 何の差を、どう呼んだか | 昔からあったか、何が新しいか |
|---|---|---|
| エイミー・J・コー（2017） | 技術者が頭に持つ実装の振る舞いの像と、実際の振る舞いとのずれを、理解負債と呼んだ | AI がコードを書く前の使い方 |
| ジェイソン・ゴーマン（2025） | チームが理解できるより速くコードを作ると、理解負債が生まれる。翌月の記事では、壊さずに変えるために理解するのにかかる余分な時間、と書き直した | 他人が何十年も前に書いた古いシステムでも、同じことは起きてきた。新しいのは規模 |
| マーガレット＝アン・ストーリー（2026） | チームが共有する理解の側の差を、認知の負債と呼んだ（理解負債とは分けて名付けた語） | 認知の負債は新しくない。新しいのは、差が積もる速さと、見つけにくさ |

</div>

<details><summary>出典</summary>

出典：コーとゴーマンの書誌と引いた文は、章「[理解負債の語は、何を指すのか](#理解負債の語は何を指すのか)」の出典に、M.-A. ストーリーの書誌と引いた文は、章「[理解負債は、新しい差なのか](#理解負債は新しい差なのか)」の出典にあります。

</details>

🚧 工事中です。

## なぜ、理解負債という語が切り出されたのか

<!--CP:why-cut-out-->
<!--OPEN-->

🚧 工事中です。

## 理解負債の陰に隠れる細かな事柄

<!--CP:shadow-details-->
<!--OPEN-->

🚧 工事中です。

## 創造の5段階にあてはめると

<!--CP:five-stages-->
<!--OPEN-->

<a id="cdt-five"></a>Claude の見立て：理解負債は、創造の5段階の「場」から「縁」までに当たる、と読めるのではないか。縁は、異質なものが出会い、ぶつかる境目です。動き続けるものと、それを分かっていない自分とが、向かい合います。ゲーテの詩「魔法使いの弟子」で、仮に当ててみます。

- **場**：師匠が出かけます。弟子は、師匠の言葉と作法を見て覚えたつもりで、自分にも不思議なことができる、と思っています。
- **波**：古い箒に、水を汲んでこいと命じます。箒は川へ走り、器は次々に満ちていきます。
- **縁**：もう十分だ、止まれ、と言っても止まりません。箒を元に戻す言葉を、弟子は忘れていました。走り続ける箒と、止め方を知らない自分とが、向かい合います。
- **渦**：この詩では、起きません。弟子は斧で箒を二つに割ります。すると二つとも立ち上がり、水はもっと増えます。
- **束**：弟子の側には、新しい形は残りません。帰ってきた師匠が、言葉を唱えて箒を隅へ戻します。

箒が走っているあいだ、仕事はとてもうまく進んでいるように見えます。止める言葉を忘れていたことに弟子が気づくのは、止めたくなったときです。速く進んでいるときの手がかりは、進み具合を見ることのほかに、これを止めるとき、直すときに何を知っていなければならないかを、先に問うてみることにもあるのかもしれません。

渦まで進む行き先も、考えられます。分からない所を抱えたまま、動いているものから少しずつ学んでいくなら、それが渦に当たるのかもしれません。ゲーテの詩は、理解負債を語ったものではありません。当てたのは Claude です。

<details><summary>出典</summary>

出典：ゲーテ「魔法使いの弟子」（Johann Wolfgang von Goethe, "Der Zauberlehrling"、1827 年の版の pp.217–220、[ドイツ語版 Wikisource](https://de.wikisource.org/wiki/Der_Zauberlehrling_(1827)) で本文を確認）。今の言葉への言い換えは Claude。

</details>

## 理解負債は、プロジェクトデザインの中で何を指すか

<!--CP:in-this-site-->
<!--OPEN-->

<a id="cdt-site"></a>理解負債は、いま、AI が書いたものを理解しないまま先へ進む危うさを指して使われている語です（語そのものは、上で見たとおり 2017 年の論文にも出てきます）。このサイトがこの語を追うのは、AI の話題だからだけではありません。

pjdhiro は、理解できていない知識の上に社会が成り立っていることが、本質の問題ではないかと疑っています。対処法も昔から繰り返されてきたはずだ、と推測しています。昔の例とそのときの対処は、読み物「[昔から積もった理解負債は、AI で清算されるのか](comprehension-debt.html)」でたどっています。

もう一つの理由は、理解負債を、金融でいう負債の見方で見られることです。

負債が、返す借金であるだけでなく先へ進むための梃子でもあること、負債の語が出る所が価値の源泉でもありうることは、概念ページ「[負債とは](debt.html#db-views)」の保持論点に、pjdhiro の見方として置いています。

負債を負ってまで進む駆動源の問いは、同じページの「[負債は、プロジェクトデザインの中で何を指すか](debt.html#db-site)」にあります。ここでは、pjdhiro が理解負債に引き寄せて見ている二つを挙げます。

- 誰が負担するか：負債の話は、享受したメリットとリスクを誰が負担するのか、という話になります。理解する時間を未来の自分たちから借りれば、損は自分たちに戻ります。頼ってくれる人から信用を借りれば、損は頼ってくれた人たちに移ります
- 群盲の一つの面：負債は、このサイトが追ってきた主題（駆動源・心の守り・発達の段階・信頼）を見る、一つの面になりそうです

## やり方

<!--OPEN-->

- **借りる**：理解する時間を、未来の自分たちから借りて、先へ進む。
- **返す**：後に回した、理解する時間を払う。
- **手当てする**：周辺では AI に借りて先へ進み、コアは自分で理解して返す。

未来の自分たちから借りると見るのは、pjdhiro の見方です。返すのは、作ったものを変える前（ゴーマンの言う、理解するのにかかる余分な時間）だけではありません。このサイトでは、自分で書くことや、あとからまとめて見直すことも、返すことに数えています。

このサイトが、どこで借りて、どこで返しているかは、「[AI と理解負債](../ai-collab/ai-comprehension-debt.html)」にあります。差が積もっていく成り行きは、「[負債の形とは](shape-of-debt.html)」で扱います。

手当ての手順は、「[AI の弱点を使い、コアは自分で書く](../ai-collab/ai-42days-2.html)」と、上の「AI と理解負債」にあります。

## 段階によって、どう受け取られうるか

<!--CP:stage-reception-->
<!--OPEN-->

<a id="cdt-stages"></a>同じ「理解負債」の語も、受け取る人の発達の段階によって、違うものに聞こえるのかもしれません。ここでは、理解負債という名の付いた問題を人から聞いたときに、それが何として受け取られそうか（決まりか、欠陥か、指標か、見方か）を見ます。

ここからは、このページの推測です。推測の根拠にした、発達の研究者クック＝グロイターの記述のうち、規則や正しさと、統制と不確かさの記述を、行ごとに一対で並べます。段階ごとの特徴の全体は「<a href="stage-descriptions.html#stage-features" data-peek-remote>段階の特徴</a>」にあります。

<div id="cdt-stages-table" data-peek-title="「理解負債」の語の受け取られ方">

<!--WORD-TABLE:comprehension-debt-term-->

</div>

<details><summary>出典</summary>

出典：[Cook-Greuter (2013)](https://web.archive.org/web/20140928135208/http://www.cook-greuter.com/Cook-Greuter%209%20levels%20paper%20new%201.1%2714%2097p%5B1%5D.pdf) "Nine Levels of Increasing Embrace in Ego Development: A Full-Spectrum Theory of Vertical Growth and Meaning Making"（著者が公開した刊行前の稿。本文で確認）。表は pp.25, 32, 34, 37–38, 48, 53, 64, 71, 76。頁はこの稿の刷りの頁。日本語は Claude の訳。

</details>

### 理解が追いつかない差そのものは、段階ごとにどう扱われうるか

<a id="cdt-gap-stages"></a>理解負債の芯は、使っているものを理解しきれていない、という差そのものです。その差は、受け取る人の段階によって、違って受け取られそうです（参考：<a href="stage-descriptions.html#stage-features" data-peek-remote>段階の特徴</a>）。次の表は、クック＝グロイターが段階ごとに書いた、人との関わり方・おそれ・対処の記述から、その差に気づいたときにどう扱いそうかを推測したものです。

<div id="cdt-gap-stages-table" data-peek-title="理解が追いつかない差の扱われ方">

<!--WORD-TABLE:comprehension-debt-gap-->

</div>

扱い方が違えば、同じ差でも、表に出る時と、返され方が違ってくるのかもしれません。この読みも Claude の推測です。

<details><summary>出典</summary>

出典：[Cook-Greuter (2013)](https://web.archive.org/web/20140928135208/http://www.cook-greuter.com/Cook-Greuter%209%20levels%20paper%20new%201.1%2714%2097p%5B1%5D.pdf)「Nine Levels of Increasing Embrace in Ego Development」（本文で確認。表は pp.26, 33–34, 40, 50, 59, 68, 73。頁は論文の刷りの頁）。日本語は Claude の訳

</details>

段階の表は、このページの二つと「負債とは」の一つで、見るものを分けています。負債という語の響き（[返す面と進む面のどちらが先に見えるか](debt.html#db-stages)）、自分の中の差の扱い方（[すぐ上の表](#cdt-gap-stages)）、理解負債という名の付いた問題の受け取り方（[一つめの表](#cdt-stages)）です。

## 保持論点

- 2017 年より前に、理解負債の語は使われていたのか。コーの使い方と 2025 年からの使い方は、つながっているのか。
- 時間で言う定義（変える前に理解するのにかかる余分な時間）と、量で言う定義（コードの量と理解の量の差）は、同じ差の、どんな二つの面なのか。
- 理解の差を残したまま一緒に進めること（参考：[境界物の論を、AI と働く場につなぐ](boundary-objects-ai.html)）と、理解負債を積むことの境目は、どこにあるのか。

## このページについて

<!--CP:how-made-->

🚧 工事中です。
