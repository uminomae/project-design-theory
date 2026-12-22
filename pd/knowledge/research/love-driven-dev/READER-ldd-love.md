---
title: Love駆動開発：Love と呼びたいもの
issue: #277
status: 読み物「Love駆動開発と呼びたいもの β」を目次と部品に分ける設計（PLAN-split-into-parts.md）の §5 の順 4。Love と呼びたいものという語の概念ページ（自作ライブラリ・pdTerm）を立て、第六部の章を 1 章ずつ移す。1 章目に「Love と呼びたいものとは」を、2 章目に「Love と呼びたいものは、何でないか」を、3 章目に「Love と呼びたいものは、どういう面を持つか」を、4 章目に「Love と呼びたいものを、たとえると何か」を、5 章目に「それが、プロジェクトの駆動源である」の答えの本文を移した（2026-12-23）
date: 2026-12-23
---

<div class="reader-lead glow-card" id="ldl-gist"><span class="reader-lead__label">ざっくりいうと</span>
<p>このページは、pjdhiro の見方を Claude がまとめ、Love と呼びたいものという概念を解説しています。</p>
<p>問い：Love と呼びたいものとは、何でしょうか。</p>
<p>今のところの答え：恋や好意のような感情も含めて、それらを動かしているものです。</p>
<p>骨格：この言い方が切り出されたわけから始め、何でないかを見て、一旦の定義を置き、いくつかの面から見て、たとえを並べ、それがプロジェクトの駆動源であることへ進みます。</p>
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

## Love と呼びたいものは、どういう面を持つか

<!--CP:facets-->
<!--OPEN-->

渦は波の、波は場の一つの状態で、人は渦の形に名前を当ててきました（「[言葉は、波間に見えた渦の名前](ldd-creation.html#ldd-vortex)」の畳み）。では、Love と呼びたいものは、場・波・渦のどこにあるのでしょうか。

### 中心と場と、渦を生む姿

シェイクスピアの『から騒ぎ』で、若い貴族のクローディオは、婚礼の場で花嫁のヒーローを不貞だと責めて立ち去ります。その場にいた修道士は、ヒーローは死んだと知らせるよう勧め、わけをこう話します。持っているものを、人は持っているあいだ、その値打ちどおりには大事にしない。欠けて失われてはじめて、持っていたあいだには見えなかった良さを見つける。

<a id="ldd-love-faces"></a><strong>pjdhiro の見方：</strong>場がLoveかもしれないし、場のゆらぎや波がLoveかもしれません。真逆の方向から対立するように渦を生み出す姿がLoveに近いかもしれません。まさにそこの現象が認知しやすいから恋や愛と括ったのだと思います
<!--UML:attr 中心・場・渦 | 動かない中心・人がその中にいる場とその歪み・対立するものが出会って渦を生む姿 | 視点の論理-->

Love と呼びたいものには、重力の井戸の中心のように、動かず、何もないかのように見える中心の面があります（元の読み物の「[Love を重力に重ねると、何が見えてくるのか](love-driven-dev.html#ldd-well)」の章）。人がその中にいる場とその歪みの面、場の揺らぎや対立するものが出会って渦を生む姿の面もあります。中にいるので、場そのものは直接には観えません。観えるのは、歪みに動かされているものと、体に湧く信号です。pjdhiro は、物質を構成する波動と広い意味での愛が、同じ法則に従っているのではないかとも見立てていて、心という解釈の装置が、それを愛や感情として認知している、と見ています（参考：元の読み物の[補足資料 — 物理との、構造の類似](love-driven-dev.html#ldd-physics)）。

<details><summary>詳しく — 中心・場・渦の面</summary>

**動かず、何もないかのように見える中心。** 重力の井戸の図の中で、中心は一度も動きません。それでも、周りのすべては、その中心がつくるくぼみに沿って回ります。中に立つ自分からは、その中心は見えません。pjdhiro が探してきたのは、この中心のような駆動源です（元の読み物の「[Love を重力に重ねると、何が見えてくるのか](love-driven-dev.html#ldd-well)」の章）。

**人がその中にいる場と、その歪み。** pjdhiro は、宇宙や私たちを、Love の場の歪みに引き寄せられるように漂っているもの、と見る仮説を置いています（元の読み物の同じ章の [pjdhiro の仮説](love-driven-dev.html#ldd-well)）。

**場の揺らぎや波、対立するものが出会って渦を生む姿。** 場が揺らいで波が立ち、異なるものが縁で出会い、渦として結びつく、という創造の過程です（「[言葉は、波間に見えた渦の名前](ldd-creation.html#ldd-vortex)」の畳み）。pjdhiro は、この姿がいちばん認知しやすいから、人はそこを恋や愛と括ったのだろう、と見ています（この章の頭の pjdhiro の見方）。

</details>

### 確かめずにつながっている安定

<a id="ldd-love-umbilical"></a>もう一つの面は、メタ認知の先で感じられる、確かめずにつながっている安定です。この面は、pjdhiro が自分の内側を観ていった先で感じた感覚の話です。

メタ認知は、自分の感情や考えを、対象として観ることです。pjdhiro は、これを、自分を分けていく作業だと見ています。感情を観ます。考えを観ます。そうして分けていくと、最後に、観ている私だけが残ります。その私も観ようとすると、観る私と観られる私が、分けられなくなります（元の読み物の「Love を重力に重ねると、何が見えてくるのか」の章の畳み「[見えない中心を、自分を分けて見る](love-driven-dev.html#ldd-center)」）。

pjdhiro は、そこで感じるものを、頭頂の先にへその緒でつながった母の存在が安定をもたらすような、落ち着きの感覚にたとえています（元の読み物の「Love を重力に重ねると、何が見えてくるのか」の章の [pjdhiro の像](love-driven-dev.html#ldd-center)）。その先は見えません。pjdhiro は、たとえの先にあるものが何かは分からない、とも言い添えています（「[Love と呼びたいものを、たとえると何か](#ldd-love-like)」の章）。

その先が見えないことを、pjdhiro は、不安でなく安定として書いています。

<a id="ldd-love-unseen"></a><strong>pjdhiro の体験：</strong>限りのなさは、その先が見えない。なのに、不安定ではなく安定感。
<!--UML:attr つながり | 確かめずにつながっている安定 | 視点の論理-->

先が見えないと、人は不安を感じることがあります。不安とは何かは、概念ページ「信頼とは」の「[不安とは、何か](trust.html#ldd-uncertain)」の章で見ています。

このページでは、この感覚を「確かめずにつながっている安定」と呼びます。これは一人の内省の報告で、証拠としてでなく、Love と呼びたいものの一つの面として置きます。

<details><summary>詳しく — 先が見えないのに、安定が湧くとき</summary>

先が見えないのに、なぜ不安でなく安定が湧くのでしょうか。姉妹読み物「愛は、重力に似ていないか」は、なぜ不安でなく安定なのかの筋を三つ並べています（[4 章](gravity-love.html#gl-manager)）。見えないのは、欠けているからでなく、そこに乗っているから。安定は、知ることからでなく、つながっていることから来る。先が見えないことが不安になるのは、その先を他として見ているときで、切り離されていなければ、見えない先は自分が属している側になる。この三つは、一人称の報告を資料にした整理で、証明ではありません。この像では、つながっている相手は見えず、確かめられてもいません。

分かれ目は、人によって、また同じ人でも時によって変わり、一人の中で両方が湧いていることもあります。先が見えない不安を埋めずに耐えている段では、生存の信号がまだ鳴っていて、信頼の信号がそれを抑えている、と読めます。pjdhiro は、信号がゼロの場所で湧いてしまうとしたら何か、と思うことが、欠損への気づきだと見ています（元の読み物の「信号と考えがずれると、欠けを感じる」の章の[畳み](love-driven-dev.html#ldd-kesson)）。どちらが湧いているかを外から測って分ける指標は、ここで見た研究には、まだありません。

</details>

<details><summary>詳しく — つながりが、先の見えない脅威への反応を下げることを測った実験</summary>

<a id="ldd-love-handhold"></a>先が見えない不確かさの下では、ストレスの反応は、何かが起きてから生まれるのでなく、はじめから働いているものだ、と置く研究があります。安全だと感じているあいだだけ、その反応は抑えられています（Brosschot、Verkuil、Thayer 2018 年）。合図が出ると、電気ショックの来る見込みが 20% あると示される条件で、来るかどうか分からないまま待つあいだ、夫の手を握っていると、脅威にかかわる脳の反応が弱まりました。結婚への満足が高い夫婦を選んだこの実験の中では、関係の質が高いほど、いくつかの領域の反応がより弱まりました（Coan、Schaefer、Davidson 2006 年）。手を握ると、先の見えない脅威への脳の反応が弱まることが、既婚の女性 16 人の実験で示されています。

ただし、これらの実験で手を握る相手は、その場にいて、実際に手に触れています。相手が見えないときの安定については、次の畳みで見ます（参考：[「意識とは」](https://uminomae.github.io/project-design-theory/as/)）。

</details>

<details><summary>詳しく — 確かめずにつながる安定は、測れるか</summary>

<a id="ldd-love-measure"></a>手を握る実験では、手を握る相手は、その場にいて、実際に手に触れていました。では、見えない相手とつながっている安定は、測られているのでしょうか。一部は、測られています。

愛着の研究は、人が心の中に、頼れる相手の像を持っていると見てきました。脅威を表す語を意識の手前で見せると、目の前にいない愛着の相手の像が、呼び起こされやすくなります。その像を思い浮かべさせると、気分や思いやりがよくなる、という実験もあります。こうした結果から、著者たちは、見えない相手でも、心の中の像が少なくとも一時の安心をもたらしうる、と見ています。

ただし、測られているのは、名指せる相手の像の効果です。名を当てない相手に近いところまで測った実験もあります。雄大な自然の映像を見ているあいだ、見えない存在を感じた強さを刻々と記録させると、その感覚は始まりから終わりまで続き、見たあとには、神や仏のような働き手より、自然を包む空気のようなもの、として感じられていました。

<a id="ldd-fujin"></a><strong>pjdhiro の見方：</strong>私はこれを風神という言葉を当てて表現しています。

もう一つは、聖なるものを思わせる語に、それが仕掛けだと本人が気づかないまま触れさせた実験です。文を並べ替える課題の中に、spirit（霊）・divine（神の）・sacred（聖なる）のような語を混ぜました。語は読めるものでしたが、それがあとの課題に関わる仕掛けだとは気づかれていませんでした。そのあとの課題で誤りをしたときの、脳波の反応を測りました。この反応は、自分の誤りに身構える反応と結びついているとされるものです。神を信じる人では、この反応が小さくなりました。信じない人では、逆に大きくなりました。著者は、信じる人にとって、宗教が、自分の誤りへの不安な反応を和らげうる、と結んでいます。

二つの実験では、どちらも相手は見えず、名も当てていません。ただ、自然の映像の実験は、大きな景色を見せて感覚を起こしたもので、安定そのものは測っていません。聖なる語の実験で反応が和らいだのは、すでに神を信じている人でだけでした。頭頂の先が臍の緒のようなもので何かにつながっている、という pjdhiro の像（元の読み物の「[Love を重力に重ねると、何が見えてくるのか](love-driven-dev.html#ldd-center)」の章の畳み）は、景色も教えも無いところで湧く、名指せない相手とのつながりの安定です。これは、二つの実験の外にあります。

Mikulincer、Gillath、Shaver（2002 年）は、意識に上らない速さで脅威を表す語を見せると、愛着の相手の心の中の像（表象）が呼び起こされやすくなることを示しました。この効果は愛着の相手に限って起き、課題と実験を変えても再現しました。Shaver と Mikulincer（2008 年）は、支えてくれる愛着の相手を思い浮かべさせると、気分や思いやり、外の集団への寛容がよくなり、不安定な愛着の人にも起きる、とまとめています。意識の手前で、愛着の相手が居てくれるという像を呼び起こすだけでも、少なくとも一時、安心をもたらしうる、ということです。

<aside id="ldd-fujin-listening" class="reader-listening glow-card" aria-labelledby="ldd-fujin-listening-title">
  <h3 id="ldd-fujin-listening-title" class="reader-listening__title">あわせて聴きたい</h3>
  <p>受容の。信頼のベースの。侘び寂びな。<br>
  風のように包む力。包摂の。</p>
  <iframe class="reader-listening__audio" src="https://open.spotify.com/embed/track/3XFnHLbUR90qPavJ0xuvsR" title="Spotifyで聴く BLOID「風神雷神」" width="100%" height="152" loading="lazy" allow="encrypted-media; fullscreen; picture-in-picture" allowfullscreen></iframe>
</aside>

</details>

<details><summary>詳しく — 名を当てない相手に近いところまで測った実験</summary>

Takano と Nomura（2023 年）は、大学生 80 人（解析したのは 77 人）に、雄大な自然の映像、おもしろい動物の映像、公園を歩く映像を、2 分のものを二本ずつ見せ、見ているあいだに「見えない存在」を感じたらジョイスティックを倒させ、同時に皮膚の電気反応と瞳孔の大きさを測りました。見えない存在は、自分より大きく、広大で、超自然のもので、その場に行けば感じる風や匂いとは別のもの、と前もって説明しています。雄大な映像では、この感覚は始まって 10 秒ほどで上がり、終わりまで保たれました。見たあとの評定では、その存在は「神や仏のような、人を超えた働き手」より、「実体ではなく、自然を包む空気のようなもの」として感じられていました。皮膚の電気反応は、雄大な映像で多く急に起きる一方、ピークの半分まで下がるまでの時間は最も短く、著者はこれを静かな心の表れかもしれないと読んでいます。ただし、安定（恒常性）そのものは測っていない、と著者自身が書いています。感覚の枠を実験者が言葉で与えていることも、名を当てずに湧く臍の緒の像との違いです。

pjdhiro は、この感覚と、それが「実体ではなく、自然を包む空気のようなもの」として感じられていたことを、風神という言葉で表しています（[本文](#ldd-fujin)）。風神という言葉で何を指してきたかは、pjdhiro のほかの文に出ています。風神雷神図に救いと赦しを重ねたときには、風神の側を「風のように包む受容の器、赦しの癒し。重ね合わせるような曖昧さで。平方根みたいに。」と書いています。知能と叡智の違いを書いたときには、雷神の「分ける力」と直交するものとして、「生存もお金も、精神も信頼も包含する。丸さ。風神の。あいまいな。分けられない、分からなくする。」と書き、それを「瞑想で最も手に入れたい力。風神の。」とも書いています。体の微細な信号について書いたときには、「受容の。信頼のベースの。侘び寂びな。風のように包む力。包摂の。」と書いています。

Inzlicht と Tullett（2010 年）は、文を並べ替える課題の中に spirit・divine・sacred などの語を混ぜ（それが仕掛けだとは気づかれていなかったことを、あとの聞き取りで確かめています）、そのあとの課題で誤りをしたときの脳波の成分（誤り関連陰性電位）を測りました。神を信じる人ではこの反応が小さくなり、信じない人では逆に大きくなりました。相手を見せず、名も当てず、本人も仕掛けに気づいていないのに、脳の側の反応が変わった実験です。ただし、反応が和らいだのは神を信じる人の側で、信じない人の側では逆向きでした。

Zilcha-Mano、Mikulincer、Shaver（2012 年）は、犬か猫の飼い主に難しい課題をさせ、ペットが部屋にいる、部屋にいないがペットについて書いて思い浮かべる、部屋にいないで親しくない知人について書く、の三つの条件で血圧を比べました。課題の前の血圧をそろえて比べると、課題のあいだの血圧は、ペットがいる組も、思い浮かべた組も、知人について書いた組より低く、二つの組のあいだに差は見られませんでした。ただし、ペットに距離を置く傾向（回避）の強い人では、この差は見られませんでした。見えない相手でも体の反応が変わることを示していますが、相手は自分のペットで、名指せる、日々の応答で確かめてきた相手です。Mikulincer と Shaver（2020 年）の総説は、神・仏陀・聖母のような象徴的な人物も、安全な避難所と安全基地になりうる、と書いています。ただし、不安定な人にとって、その人物は本人の関係の型の映しにすぎず、応答で型を覆してくれる相手ではない、とも書いています。

瞑想の研究では、自分を中心に置かずに今を経験するよう熟練者に求め、脳の活動と一人称の報告を突き合わせたものがあります（Dor-Ziderman ら 2013 年）。報告には、別々の人の言葉として、「経験はあったが、宛先が無く、中心や主体に結びついていなかった」「経験と存在の中で休んでいる。楽で心地よい」がありました。ただし、求められ、報告されたのは、中心や主体の感じが抜けていく方向で、区別が残ったまま見えない先へつながる、という像の側ではありません。

</details>

### 安定を、物差しにする

<a id="ldd-love-scale"></a>体は、この安定と、そこからのずれを、信号として受け取っています。ずれは、違和感や欠けとして感じられます（元の読み物の「[信号と考えがずれると、欠けを感じる](love-driven-dev.html#ldd-kesson)」の章）。pjdhiro は、この安定の感覚を、物事を評価する物差しにしているのかもしれない、と見ています。
<!--UML:attr 物差し | 安定からのずれが、違和感や欠けとして感じられるのかもしれない | 視点の論理-->

<details><summary>詳しく — ずれを知らせる物差し</summary>

信頼の信号が、どういう理屈で湧くのかは、まだ分かっていません。人が何と比べて違和感や善し悪しを感じているのかについて、pjdhiro はこう見立てています。

<strong>pjdhiro の見立て：</strong>安心の経験との類似度で評価してる面もあるかも。胎児の頃の。メタ認知するとそのような安定感を感じる。観るものだけになった時に、どこかに他者との接続のようなものを感じる。ワームホールのよう。その感覚とのズレを違和感や善悪の物差しにしてるのかもしれない。美や善など。

ワームホールは、物理で、離れた二つの場所をつなぐ橋として考えられているものです（物理の説明は「[アインシュタイン＝ローゼン橋とは](einstein-rosen-bridge.html)」。pjdhiro の像と並べたのは、姉妹読み物「愛は、重力に似ていないか」の [4 章](gravity-love.html#gl-manager)）。

</details>

## Love と呼びたいものを、たとえると何か

<!--OPEN-->

中にいて見えないものは、どうたとえれば分かるのでしょうか。

pjdhiro は、メタ認知の先で感じた安定を、臍の緒と母にたとえてきました（[確かめずにつながっている安定](#ldd-love-umbilical)）。そのたとえについて、こう言い添えています。

<a id="ldd-love-like"></a><strong>pjdhiro のたとえ：</strong>表現として臍の緒と母のたとえにしたが、そもそも母がいることを胎児は認識していないでしょう。そのように、場や大海は何かわからない。

pjdhiro は、重力、海と波と渦、粒でできた場、臍の緒、ワームホールと、いくつものたとえを使ってきました。それぞれのたとえで見せたいことは、次のとおりです。

<div class="tablefit cols-3">

| たとえ | 見せたいこと | 読む |
|---|---|---|
| 重力（重力の井戸、重力場） | 動かない中心が、周りのすべてを動かしている。中にいると、歪みは見えない | 元の読み物の「[Love を重力に重ねると、何が見えてくるのか](love-driven-dev.html#ldd-well)」 |
| 海と波と渦 | 渦は波と、波は海とひと続きで、名前が付くのは渦のほう。Love と呼びたいものは、海かもしれないし、波かもしれないし、渦を生む姿かもしれない | [言葉は、波間に見えた渦の名前](ldd-creation.html#ldd-vortex) |
| 粒でできた場 | Love の粒でできているかのような、波の現れる場 | 元の読み物の [pjdhiro の仮説](love-driven-dev.html#ldd-well) |
| 臍の緒 | 確かめずにつながっている。その先は見えないのに、安定する | [確かめずにつながっている安定](#ldd-love-umbilical) |
| ワームホール | 観るものだけになったときに感じる、他者との接続のようなもの | [ずれを知らせる物差し](#ldd-love-scale) |

</div>
<!--UML:attr たとえ | 重力・海と波と渦・粒でできた場・臍の緒・ワームホール | 視点の論理-->

どのたとえも、指しているものの一面で、たとえの先にある場や大海が何かは、分からないままです。pjdhiro は、どれか一つに決めず、ここに並べた面の全体を、Love と呼びたいと考えています。物理が光を、粒とも波ともたとえて、どちらか一つに決めずに使ってきたのと似ています。
<!--UML:constraint どのたとえも一面で、どれか一つに決めない-->

## 創造の5段階にあてはめると

<!--CP:five-stages-->
<!--OPEN-->

🚧 工事中です。

## このサイトの中で、Love と呼びたいものは何を指すか

<!--CP:in-this-site-->
<!--OPEN-->

### それが、プロジェクトの駆動源である

では、Love と呼びたいものは、プロジェクトの何にあたるのでしょうか。元の読み物「[Love駆動開発と呼びたいもの](love-driven-dev.html)」は、次の問いから始まります。

<a id="ldd-conclusion"></a><strong>pjdhiro の問い：</strong>何に駆られてプロジェクトを行うのか？　何に駆られて生きるのか？

まず目的と計画があり、人はそれに沿って動く、という像から始めても、ここまで見てきた面を通ると、答えは別の形になります。

人は、何かが足りないと感じると動きます。その足りなさは、ふだん欠乏やニーズと呼ばれています。「[安定を、物差しにする](#ldd-love-scale)」の節で見たように、体は、つながりの安定と、そこからのずれを、信号として受け取っています。ずれは欠けとして感じられ、人はその欠けに動かされます。pjdhiro は、「欠乏・ニーズという言葉もこれだと思います。」と見ています。プロジェクトの駆動源は、この欠けなのかもしれません。pjdhiro は、この欠けを「Loveと私とのギャップという意味です」と言っています。そうだとすると、人は、Love と呼びたい場の一部で、その歪みの中にいるのかもしれません。事業に限らず、人生も、家族も、一つのプロジェクトです。
<!--UML:attr 働き | 自分とのギャップが欠けとして感じられ、人はその欠けに動かされるのかもしれない | 視点の論理-->

（参考：元の読み物の「[信号と考えがずれると、欠けを感じる](love-driven-dev.html#ldd-kesson)」・「[存在そのものが、源なのか](love-driven-dev.html#ldd-conclusion-being)」）

### 四つの探究を、重力の井戸の絵の上に置く

<a id="ldd-summary"></a>ここまでの探究を、[重力の井戸](gravity-well.html)の一枚の絵の上に置いてみます。元の読み物の「Love を重力に重ねると、何が見えてくるのか」の章の[図の井戸](love-driven-dev.html#ldd-well)です。質量がつくるくぼみの形とその中心、絵の全体のどこが Love と呼びたいものにあたるかは、まだ分かりません。pjdhiro がこの一年続けてきた[四つの探究](ldd-concept.html#ldd-four)（「創造とは」「意識とは」「欠損駆動思考」と、読み物「愛は、重力に似ていないか」）は、その同じ絵を別々の側から見ています。くぼみの中に立っている自分も絵の中にいて、その自分は、人と人との間にいる、と pjdhiro は見ています。

<div class="tablefit cols-3">

| 探究 | 見ている側 | 井戸の絵では |
|---|---|---|
| 愛は、重力に似ていないか | ゼロの場所の構造 | 中心には質量がある。その質量が、周りをくぼませている。引力と呼んできたものを、このくぼみの形として見る。中心そのものは何もないかのように見えて認知しづらく、くぼみに立つ自分からは見えない |
| 欠損駆動思考 | 0 と値が両立する論理 | 中心は認知では 0 に読まれるのに、体はくぼみの大きさを受け取っている |
| 意識とは | くぼみを評価する二軸 | 人がくぼみを評価できるのは、生存と信頼の二つの軸までかもしれない。その信頼の信号が、くぼみを Love と名付けたがる。信号を無視して生存だけを追うことは難しく、くぼみに吸われるように進んでしまう |
| 創造とは | くぼみから渦が起きるまで | くぼみが駆動源となって周回（渦）が生まれ、形（束）になる。駆動源と、その結果 |
| 経営学の考え方（元の読み物の「[経営学は、何を駆動源と見てきたか](love-driven-dev.html#ldd-management)」に並べたもの） | 回っているものの記述 | 周りを回る人、意図、計画、決定、行為 |
| 構想 | | この絵のどこに置かれるのかは、まだ分かりません（「[事業の言葉は、どこで誤解されるか](business-words.html#ldd-vision)」の章の構想の段） |

</div>

### ほかのページ

Love と呼びたいものに触れているページは、ほかに次のものがあります。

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

<!--REF:心理学-->

『から騒ぎ』：William Shakespeare, *Much Ado About Nothing*, 第 4 幕第 1 場の修道士フランシスの台詞（"for it so falls out / That what we have we prize not to the worth / Whiles we enjoy it, but being lack'd and lost, / Why, then we rack the value, then we find / The virtue that possession would not show us / Whiles it was ours."）。[MIT の The Complete Works of William Shakespeare の本文](http://shakespeare.mit.edu/much_ado/much_ado.4.1.html)で照らしました。日本語は Claude の訳です。

<!--REF:神経と情動-->

出典：[Brosschot, Verkuil & Thayer (2018)](https://doi.org/10.3390/ijerph15030464) "Generalized Unsafety Theory of Stress", *International Journal of Environmental Research and Public Health* 15(3):464（[PMC の公開版](https://pmc.ncbi.nlm.nih.gov/articles/PMC5877009/)で本文照合済。要旨・1.2 節・3 節）／[Coan, Schaefer & Davidson (2006)](https://doi.org/10.1111/j.1467-9280.2006.01832.x) "Lending a hand", *Psychological Science* 17(12):1032（共著者 Davidson のウィスコンシン大学 [Center for Healthy Minds のサイトにある誌面の PDF](https://centerhealthyminds.org/assets/files-publications/CoanLendingPsychSci.pdf) で本文照合済。要旨 p.1032、手がかりの数と手を握る条件 p.1033、ショックの見込みと実際の回数 p.1034 の図 1 と本文）。

<!--REF:心理学-->

出典：[Mikulincer, Gillath & Shaver (2002)](https://doi.org/10.1037/0022-3514.83.4.881) "Activation of the attachment system in adulthood: Threat-related primes increase the accessibility of mental representations of attachment figures", *Journal of Personality and Social Psychology* 83(4):881／Shaver & Mikulincer (2008) "Augmenting the sense of security in romantic, leader–follower, therapeutic, and group relationships: A relational model of psychological change", in J. P. Forgas & J. Fitness (Eds.), *Social Relationships: Cognitive, Affective, and Motivational Processes*, Psychology Press, 第 4 章 pp.55–（[DOI 10.4324/9780203888124-10](https://doi.org/10.4324/9780203888124-10)。頁は著者の PDF の刷りの頁）（どちらも著者のサイトの PDF で本文を照合した：[2002](https://adultattachment.faculty.ucdavis.edu/wp-content/uploads/sites/66/2015/09/Mikulincer_2002_Activation-of-the-attachment-system-in-adulthood.pdf)・[2008](https://adultattachment.faculty.ucdavis.edu/wp-content/uploads/sites/66/2015/09/Shaver_2008_Augmenting-the-sense-of-security.pdf)）。

<!--REF:心理学-->

出典：[Takano & Nomura (2023)](https://doi.org/10.1038/s41598-023-49681-2) "A closer look at the time course of bodily responses to awe experiences", *Scientific Reports* 13:22506（オープンアクセスの本文を照合。方法と評定の項目 p.3、結果 pp.4–5、考察 p.7）／[Inzlicht & Tullett (2010)](https://doi.org/10.1177/0956797610375451) "Reflecting on God: Religious primes can reduce neurophysiological response to errors", *Psychological Science* 21(8):1184（著者のサイトの PDF で本文を照合。今の著者のサイトの[論文の一覧](https://michaelinzlicht.com/publications/articles-chapters/?category=2010)から誌面の PDF が開ける。前の置き場の PDF は[Wayback の記録（2014 年 11 月 7 日）](https://web.archive.org/web/20141107121436/http://michaelinzlicht.com:80/research/publications/Inzlicht%20&%20Tullett,%202010.pdf)。要旨 p.1184、実験 2 pp.1186–1187）／[Zilcha-Mano, Mikulincer & Shaver (2012)](https://doi.org/10.1016/j.jrp.2012.06.005) "Pets as safe havens and secure bases: The moderating role of pet attachment orientations", *Journal of Research in Personality* 46(5):571（[著者の大学の研究室のサイトの PDF](https://psychotherapy.haifa.ac.il/wp-content/uploads/2022/01/3.pdf) で本文を照合。条件 p.573、研究 2 が同じ三つの条件を使う p.575、課題の前の血圧をそろえた結果 p.577）／[Mikulincer & Shaver (2020)](https://doi.org/10.3390/ijerph17062054) "Enhancing the 'Broaden and Build' cycle of attachment security in adulthood: From the laboratory to relational contexts and societal systems", *International Journal of Environmental Research and Public Health* 17(6):2054（[PMC の本文](https://pmc.ncbi.nlm.nih.gov/articles/PMC7143531/)を照合。第 11 節）／[Dor-Ziderman, Berkovich-Ohana, Glicksohn & Goldstein (2013)](https://doi.org/10.3389/fnhum.2013.00582) "Mindfulness-induced selflessness: A MEG neurophenomenological study", *Frontiers in Human Neuroscience* 7:582（オープンアクセスの本文を照合。教示 p.4、参加者の記述 p.6）。

出典（風神についての pjdhiro の言葉）：救いと赦し＝pjdhiro「[対話：「森の木」 Wood Wide Webと陰陽なフラクタルの青山常運歩](https://uminomae.github.io/pjdhiro/20250612WoodWideWeb/)」／知能と叡智＝pjdhiro の投稿の控え「[正規分布の丸さと回転](https://github.com/uminomae/project-design-theory/blob/main/pd/knowledge/notes/2026-06-26-gaussian-rotation-fujin-raijin.md)」の原文／体の微細な信号＝pjdhiro の投稿の控え「[止揚 — 分離と包摂的統合](https://github.com/uminomae/project-design-theory/blob/main/pd/knowledge/notes/2026-06-26-aufheben-body-signal.md)」の原文。

<!--REFS-PAGE:ldd-love.html-->
