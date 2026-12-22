---
title: Love駆動開発：Love と呼びたいもの
issue: #277
status: 読み物「Love駆動開発と呼びたいもの β」を目次と部品に分ける設計（PLAN-split-into-parts.md）の §5 の順 4。Love と呼びたいものという語の概念ページ（自作ライブラリ・pdTerm）を立て、第六部の章を 1 章ずつ移す。1 章目に「Love と呼びたいものとは」を、2 章目に「Love と呼びたいものは、何でないか」を移した（2026-12-23）
date: 2026-12-23
---

<div class="reader-lead glow-card" id="ldl-gist"><span class="reader-lead__label">ざっくりいうと</span>
<p>このページは、pjdhiro の見方を Claude がまとめ、Love と呼びたいものという概念を解説しています。</p>
<p>問い：Love と呼びたいものとは、何でしょうか。</p>
<p>今のところの答え：恋や好意のような感情も含めて、それらを動かしているものです。</p>
<p>骨格：この言い方が切り出されたわけから始め、何でないかを見て、一旦の定義へ進みます。ほかの章は、これから元の読み物から移します。</p>
</div>

<p class="reader-summary__title">概要</p>

<p class="reader-lead"><span class="reader-lead__label">問い</span>温かい気持ちが湧いていない晩にも、体が動いて、あとから愛と呼ばれることがあります。そのとき人を動かしていたものは、何でしょうか。</p>

<div class="reader-lead"><span class="reader-lead__label">今の答え</span>
<p>Love のいちばん狭い切り取り方は、恋や好意のような感情です。pjdhiro は、その感情も含めて、それらを動かしているものを、Love と呼びたいと考えています。</p><!--出どころ:decisions 2026-11-09-->
</div>

<!--UML:class Love と呼びたいもの-->

<!--FIGURE:ldd-love-definition-->

## Love と呼びたいもの、という言い方は、どこから来たか

<!--CP:origin-->
<!--OPEN-->

🚧 工事中です。

## なぜ、Love と呼びたいもの、という言い方が切り出されたのか

<!--CP:why-cut-out-->
<!--OPEN-->

愛を、胸の中に湧く温かい気持ちの一つと見ると、次のような晩は愛に入らなくなります。生まれたばかりの子を育てている親が、夜中に何度も泣き声で起こされ、眠くて苛立ち、温かい気持ちなどどこにも無いまま、それでも起きて抱き上げていることがあります。その晩、気持ちは湧いていなかったのに、体は動き続けていました。あとで振り返って、人はそれも愛と呼びます。

元の読み物の章「[Love という言葉は、何を指してきたか](love-driven-dev.html#ldd-love-history)」で見たとおり、Love と呼ばれてきたものを並べると、とても広くなります。この広さをどう扱うかについて、pjdhiro はこう話しています。

<a id="ldd-love"></a><strong>pjdhiro の見方：</strong>Loveとは何か？で、Loveと呼ばれるものを列挙していったら広くなるよね。そこを出発点にしていくといいよね。それの駆動源を。場なのか渦なのか。ヒントは受容と信頼という感情。もしくは価値とは？で当てたいろんな側面に同じ言葉を当ててる可能性。Loveという場でLoveの揺らぎと衝突、そこでLoveが生まれて、Loveの束になる。そんな感じの。
<!--UML:distinct Love | 書かれてきた Love の広さを、出発点にする-->

同じ一つの言葉が、いろいろな面に当てられているのかもしれません。人は、認知しやすい大きさの渦に名前を当てます（「[言葉は、波間に見えた渦の名前](ldd-creation.html#ldd-vortex)」の畳み）。
<!--UML:attr 言葉の当て方 | 同じ一つの言葉が、いろいろな面に当てられているのかもしれない | 視点の論理-->

## Love と呼びたいものは、何でないか

<!--CP:shadow-details-->
<!--OPEN-->

では、そのいろいろな面には、どこまでのものが入るのでしょうか。

経営学の戦略の学派を、何を駆動源と見ているかで一つずつ見ていたとき、力と駆け引きから戦略が生まれると見る学派（[ミンツバーグがポリティカル学派と呼んだもの](mintzberg-schools.html)。のちの共著『戦略サファリ』では、パワー学派と呼んでいます）で、問いが立ちました。権力欲や支配欲でプロジェクトを動かしている人は、Love と呼びたいものに動かされているのでしょうか。

1932 年の夏、物理学者のアインシュタインは、国際連盟の研究所の企画で、精神分析を始めたフロイトに手紙で問いました。人間を戦争の災いから解き放つ道はあるのか、という問いです。その年の九月、フロイトはウィーンから返事を書きました。人の欲動を、結びつけようとするものと、壊そうとするものの二つに分けたうえで、どちらか一方だけが働くことは、ほとんど無いようだ、と書いています。相手に向かう愛の欲動も、その相手を手に入れるには、支配しようとする欲動を借りなければならない、とも書いています。フロイトは、この手紙で、二つを別の欲動として書いています。

<a id="ldd-love-not"></a><strong>pjdhiro の見方：</strong>おそらく権力欲や支配欲のようなものが駆動源にある。それはLoveなのか？というのはかなり重要な問いで、私の予想ではそれはLoveの一面です。戦争のような悲しいことが起きるのはLoveと呼びたい何かのせいなんだと思います。
<!--UML:attr 入りうるもの | 権力欲や支配欲のようなものも、一面かもしれない | 視点の論理-->

Love と呼びたいものは、恋愛や好意の感情に限らず、感情は、そのうちのいちばん認知しやすい一面です。良いと感じられるものだけが入るのでもありません。善い・悪い、合理的かどうか、という物差しが当たるものでもないのかもしれません（この仮説は、元の読み物の「[まだ分からないこと](love-driven-dev.html#ldd-open)」の章に、問いのまま置いています）。人はその中にいて、自分もその一部なので、外から指さして、取り出して眺められるものでもなさそうです。
<!--UML:constraint 良いと感じられるものだけが入ると読まない-->
<!--UML:constraint 外から指さして、取り出して眺められるものと読まない-->

## Love と呼びたいものを、一旦どう定義するか

<!--CP:definition-->
<!--OPEN-->

ここまでで、同じ一つの言葉がいろいろな面に当てられているらしいことと、良いと感じられるものだけに限れないことを見ました。では、Love と呼びたいものを、一旦どう定義できるでしょうか。

Love のいちばん狭い切り取り方は、恋や好意のような感情です。pjdhiro が Love と呼びたいのは、その感情も含めて、それらを動かしているものです。pjdhiro には、これを Love と言い切るほどの自信はなく、このサイトが「Love と呼びたいもの」と書くのは、そのためです。
<!--UML:attr 指すもの | 恋や好意のような感情も含めて、それらを動かしているもの | 視点の論理-->
<!--UML:constraint Love と呼びたいものを、恋や好意の感情に限ると読まない-->

これを駆動源と見て、この駆動源と、それが生む構造やプロセスをまとめて指す名前が、[Love駆動開発](ldd-concept.html#ldd-definition)です。
<!--UML:assoc Love駆動開発 | その駆動源-->

## 創造の5段階にあてはめると

<!--CP:five-stages-->
<!--OPEN-->

🚧 工事中です。

## このサイトの中で、Love と呼びたいものは何を指すか

<!--CP:in-this-site-->
<!--OPEN-->

Love と呼びたいものの、ほかの側面は、今は次のページにあります。

- どういう面を持つか：元の読み物の「[Love と呼びたいものは、どういう面を持つか](love-driven-dev.html#ldd-love-faces)」
- 何にたとえられるか：元の読み物の「[Love と呼びたいものを、たとえると何か](love-driven-dev.html#ldd-love-like)」
- 重力と似ていないか：「[愛は、重力に似ていないか](gravity-love.html)」
- ほかの人が Love として書いてきたもの：「[Love とは](love-history.html)」

## 発達の段階によって、どう受け取られうるか

<!--CP:stage-reception-->
<!--OPEN-->

Love という言葉そのものも、読む人の心の状態によって、違うものとして受け取られうるのかもしれません。段階の記述を根拠にして推測した受け取られ方は、<!--WORD-PEEK:love-->の表で見られます。

## 保持論点

<!--CP:open-questions-->
<!--OPEN-->

- Love と呼びたいものは、場なのか、渦なのか。
- これまで Love と呼ばれてきたものの一つ一つは、何に動かされているのか。🚧 工事中

## このページの作り方

<!--CP:how-made-->
<!--OPEN-->

このページの章は、読み物「Love駆動開発と呼びたいもの β」の第六部から移して、概念ページの部品の順に組み直しているものです。前後の文脈は、元の読み物で読めます。

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="love-driven-dev.html">
<img class="reader-linkcard__thumb" src="../assets/ogp/love-driven-dev-dark.jpg" alt="" width="720" height="378" loading="lazy">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">Love駆動開発と呼びたいもの β</span><span class="reader-linkcard__sub">何に駆られてプロジェクトを行うのか。なぜ、過去とは違うものになろうとするのか。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/love-driven-dev.html</span></span>
</a>
</div>

## 出典

<!--CP:sources-->

<!--REF:心理学-->

アインシュタインとフロイトの手紙：Albert Einstein & Sigmund Freud, *Warum Krieg?*, Internationales Institut für geistige Zusammenarbeit, Völkerbund, 1933（[Internet Archive にある刊本の写し](https://archive.org/details/freud_1933_warum)で本文照合済）。アインシュタインの手紙（Caputh, 30. Juli 1932）の問い「Gibt es einen Weg, die Menschen von dem Verhängnis des Krieges zu befreien?」と、フロイトの返事（Wien, im September 1932）の、二つの欲動は一方だけで働くことはほとんど無いようで（Nun scheint es, daß kaum jemals）、互いに混ざっている（legiert）という箇所、対象に向かう愛の欲動（Liebestrieb）は、対象を手に入れるのに支配の欲動（Bemächtigungstrieb）を加えなければならない、という箇所を照らしました。日本語は Claude の訳です。

<!--REFS-PAGE:ldd-love.html-->
