---
title: Love駆動開発：鍛える・修行する
issue: #277
status: 読み物「Love駆動開発と呼びたいもの β」を目次と部品に分ける設計（PLAN-split-into-parts.md）の §5 の順 3。やり方のページ（proc・pdPractice）を立て、第八部の章「どう鍛えるのか、どう修行するのか」を移した（2026-12-23）。止観のやり方と、段階の節は工事中
date: 2026-12-23
---

<div class="reader-lead glow-card" id="ldp-gist"><span class="reader-lead__label">ざっくりいうと</span>
<p>このページは、pjdhiro のやり方を Claude がまとめ、Love駆動開発の見方で、心をどう鍛え、どう修行するかを紹介しています。</p>
<p>問い：物事の見方や感じ方、感情や思考は、努力や我慢で達成できるものなのか、そうでないなら、心をどう鍛え、どう修行すればよいのでしょうか。</p>
<p>今のところの答え：押さえ込むとかえってとらわれることがあり、pjdhiro は、心で起きていることを知り、弱さや悪さを受け容れて、感情を処理します。</p>
<p>骨格：押さえ込むと何が起きるかを実験で見てから、修行の二つの側を、「知る」と「受け容れて、処理する」に分けて、それぞれ pjdhiro がどう行っているかを見ます。</p>
</div>

<p class="reader-summary__title">概要</p>

<p class="reader-lead"><span class="reader-lead__label">問い</span>物事の見方や感じ方、感情や思考は、努力や我慢で達成できるものなのでしょうか。そうでないなら、心をどう鍛え、どう修行すればよいのでしょうか。</p>

<div class="reader-lead"><span class="reader-lead__label">今の答え</span>
<p>考えを押さえ込むと、かえってとらわれることがあります。pjdhiro は、修行を、心のシステムからバグを取ることとして見て、二つの側に分けています。</p>
<p>一つは、止観と心理学の知識で、自分の心のしくみと、その中で起きていることを知る側です。もう一つは、心の守りをゆるめ、弱さや悪さを受け容れて、感情を処理する側です。</p>
</div>

<!--UML:operations Love駆動開発 | pjdhiro | | | 本文のリンク-->

<!--UML:nolink Love・開発 | Love駆動開発という名の一部で、概念ページの語の使い方と違う-->

<!--FIGURE:ldd-practice-uml-->

このページは、次の読み物「Love駆動開発と呼びたいもの β」から、鍛え方と修行の仕方の章を、別のページに分けたものです。前後の文脈は、元のページで読めます。

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="love-driven-dev.html">
<img class="reader-linkcard__thumb" src="../assets/ogp/love-driven-dev-dark.jpg" alt="" width="720" height="378" loading="lazy">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">Love駆動開発と呼びたいもの β</span><span class="reader-linkcard__sub">何に駆られてプロジェクトを行うのか。なぜ、過去とは違うものになろうとするのか。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/love-driven-dev.html</span></span>
</a>
</div>

## どう鍛えるのか、どう修行するのか

<!--OPEN-->

<!--UML:on 自分の心-->

<a id="ldd-practice"></a>物事の見方や感じ方、[感情](emotion.html)や[思考](thinking.html)は、努力や我慢で達成できるものなのでしょうか。

### <span class="toc-sec"></span>押さえ込むと、かえってとらわれる

心を鍛える、という言葉は、嫌な考えや弱さを押さえ込み、動じないでいられるようになること、という意味で使われることがあります。考えを押さえ込むと何が起きるかについては、古い観察と、心理学の実験があります。作家のドストエフスキーは、1863 年の旅の随筆『冬に記す夏の印象』に、白い熊のことを思い出さない、という課題を自分に出してみるといい、あいつはひっきりなしに思い出されるだろう、と書いています。心理学者のウェグナーらは、1987 年に、これを実験で確かめました。五分のあいだ、浮かんだことを声に出して話しながら、白い熊のことは考えないように、浮かんだらベルを鳴らすように、と頼まれた大学生たちは、ベルと発話で数えると、平均で一分に一度より多く白い熊を思い浮かべました。そのあとで、白い熊のことを考えようとしてほしい、と頼まれると、最初から考えようとしてほしいと頼まれた人たちより、多く思い浮かべました。ウェグナーらは、考えを押さえ込もうとすることが、かえってその考えへのとらわれを生むのかもしれない、と書いています。

### <span class="toc-sec"></span>知る側と、受け容れる側

pjdhiro は、修行を、心のシステムからバグを取ることとして見ています。

<strong>pjdhiro の見方：</strong>心のシステムからバグをとる。それは二つ、一つ目は、システムがどうなっているのかを知る。具体的には、止観によってオブジェクトを細かく切り分ける。心理学的な知識を得る。それにより何が起きているのかを知る。二つ目は、防衛を緩め弱さや悪さを受容し、感情処理する。

「[心理的防衛機制とは](defense-mechanisms.html#ldd-holding)」で、pjdhiro が精神の成長に大切だと挙げた二つ（心に指差しする能動的なことと、防衛を解く状況にあること）と、修行の二つの側は並びが近いと読めます。

<div class="uml-ops">

| 二つの側 | やり方を書いたページ | 考え方を書いたページ |
|---|---|---|
| 自分の心のしくみと、その中で起きていることを知る | [心の現状分析手法：見る側の心を初期化する](psyche-asis.html#pa-zero) | [止観とは](shikan.html#sk-pjdhiro) |
| 心の守りをゆるめ、弱さや悪さを受け容れて、感情を処理する | [心の現状分析手法：対処に役立つページ](psyche-asis.html#pa-response) | [信頼とは](trust.html#受容と信頼はどう違うのか)・[感情処理とは](emotional-processing.html#ep-flow-table) |

</div>

表は、修行の二つの側と、それぞれの側で開くページをまとめたものです。

### <span class="toc-sec"></span>知る — 止観で、心を指さすように観る

一つめは、自分の心のしくみと、その中で起きていることを知る側です。止観で、自分の中を心で指さすように細かく観ていきます。止観がどんな作業かは、pjdhiro のたとえとともに、独立ページ「[止観とは](shikan.html#sk-pjdhiro)」にまとめています。心理学の知識は、元の読み物の第四部「[人の心は、自分が思っているようにはできていない](love-driven-dev.html#ldd-part4-premise)」で、無意識や防衛のしくみとして見たものです。無意識の章は「[無意識とは](unconscious.html)」に、防衛の章は「[心理的防衛機制とは](defense-mechanisms.html)」にあります。

止観を、人の心を見る前の準備としてどう使っているかは、やり方のページ「心の現状分析手法（私の場合）」の章「[pjdhiro は、見る側の心を初期化する — 止観](psyche-asis.html#pa-zero)」にあります。自分が感じていることや思ったことを、まず指さすように観て、その上で、起きていることを記号や知識として扱う、という順です。

🚧 工事中：修行としての止観を、いつ、どこで、どのようにしているかは、ここに書いていきます。

心のしくみのうち、感情を処理するしくみを、pjdhiro は自分のサイトのページ「[感情処理](https://uminomae.github.io/pjdhiro/emotional-processing/)」に、入力・処理・出力の流れとしてまとめています。

<strong>pjdhiro のまとめ：</strong>感情処理の流れ。<br>
入力（瞑想、情動伝染）：外部環境や人間関係から感情的な刺激を受け取る。内面的には、自分の身体反応、違和感などを駆使して、感情や思考を意識下で認識する。<br>
処理（感情メタ認知、心理的境界、価値、受容）：メタ認知を活用して、感情を観察し、自分の反応を客観視する。心理的境界を意識することで、他者と自分の感情を区別する。<br>
出力（[解釈](interpretation.html)、[慈悲](compassion.html)）：処理した後の感情を排出する。処理しきれないものが蓄積・漏洩（投影、行動化など）する。

入力と処理の括弧の中の六つの語（瞑想・[情動伝染](emotional-contagion.html)・感情[メタ認知](metacognition.html)・心理的境界・[価値](value.html)・[受容](acceptance.html)）が、一つずつ何をするのかは、同じページの「感情処理のキーポイント」で説明されています。このサイトでは、概念ページ「[感情処理とは](emotional-processing.html#ep-flow-table)」が、この流れを段ごとに見ています。

### <span class="toc-sec"></span>受け容れて、処理する — 在る、分ける

二つめは、心の守りをゆるめ、自分の弱さや悪さを受け容れて、感情を処理する側です。守りがゆるむ状況は「[心理的防衛機制とは](defense-mechanisms.html#防衛はゆるむことがある)」の「防衛は、ゆるむことがある」の章で、受容は「信頼とは」の「[受容と信頼は、どう違うのか](trust.html#受容と信頼はどう違うのか)」の章で見ています。感情を処理するときに何を心がけているかを、pjdhiro は同じページの「私の実践」に、二つにまとめています。

<strong>pjdhiro の実践：</strong>シンプルに下記の二つのことを意識しています。たとえるならば、「光をあて、風で包む」ように。<br>
「在る」：心や思考に在るものに気づく。そのまま、ただ在る。<br>
「分ける」：曖昧なものを分ける（差異を明確にする）。分け合う（共有し、包み込む）。

相手と融け合うような状態で感じたものを、自分のもののように消化する、という pjdhiro の対処は、「心の現状分析手法（私の場合）」の章「[関連リンク：対処に役立つページ](psyche-asis.html#pa-response)」にあります。

### <span class="toc-sec"></span>次へ — 自分をデバッグし続ける

概念ページ「Love駆動開発の定義」の章「[確かめて直す行程と、自己刷新](ldd-concept.html#ldd-debug)」では、自分をデバッグし続ける、という pjdhiro の見方を見ています。この章は、そのデバッグを、どう行うかを見る場所です。

### <span class="toc-sec"></span>段階によって、このやり方はどう読まれるか

<a id="ldp-reading-stages"></a>🚧 工事中：発達の段階ごとに、このやり方がどう読まれそうかと、その読みのまま使える所を並べます。

<details><summary>出典</summary>

<!--REF:心理学-->

白い熊を思い出さない課題：Ф. М. Достоевский (1863)「Зимние заметки о летних впечатлениях」（邦題『冬に記す夏の印象』）第六章。初出は雑誌『Время』。パブリックドメイン。『全集』30 巻本の第 5 巻（1973）に拠る[ロシア語版 Wikisource の本文](https://ru.wikisource.org/wiki/%D0%97%D0%B8%D0%BC%D0%BD%D0%B8%D0%B5_%D0%B7%D0%B0%D0%BC%D0%B5%D1%82%D0%BA%D0%B8_%D0%BE_%D0%BB%D0%B5%D1%82%D0%BD%D0%B8%D1%85_%D0%B2%D0%BF%D0%B5%D1%87%D0%B0%D1%82%D0%BB%D0%B5%D0%BD%D0%B8%D1%8F%D1%85_%28%D0%94%D0%BE%D1%81%D1%82%D0%BE%D0%B5%D0%B2%D1%81%D0%BA%D0%B8%D0%B9%29)で本文照合済（"Попробуйте задать себе задачу: не вспоминать о белом медведе, и увидите, что он, проклятый, будет поминутно припоминаться."）。訳は Claude。

<!--REF:心理学-->

出典：D. M. Wegner, D. J. Schneider, S. R. Carter III, T. L. White (1987) "Paradoxical Effects of Thought Suppression", *Journal of Personality and Social Psychology* 53(1):5–13。ハーバード大学の研究室の頁に置かれた[走査の PDF](https://dtg.sites.fas.harvard.edu/DANWEGNER/pub/Wegner,Schneider,Carter,%26White%201987.pdf)で本文照合済。五分間声に出しながら考えないように頼み、浮かんだらベルを鳴らす手順、押さえ込みのあとに考えようとしてほしい（"try to think of a white bear"）と頼まれた人が、最初からそう頼まれた人より多く思い浮かべたこと、押さえ込みがとらわれそのものを生むのかもしれない（"perhaps even producing the very obsession or preoccupation that it is directed against"）は p.5 の要旨、指示されても一分に一度より多く思い浮かべたことは p.7 の結果の段（ベルと発話を分けて数えた値は表 1。押さえ込みの期の平均は 5 分で 6.78 回）。

</details>

<!--REFS-PAGE:ldd-practice.html-->
