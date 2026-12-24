# As-Is から To-Be への途中で、ずれに気づいたら

<!-- 工事中（2026-12-24）。reader/asis-tobe-loops.html に組み立てる（noindex）。種類は自作ライブラリ。As-Is/To-Be 分析の線の上に、ずれに気づく点と、三つの直しの輪を置いた一枚の図だけを説明する。図の置き方（線の途中で気づく・三つの輪の順・To-Be が動く場合）は pjdhiro の見方。ギャップとずれの分け方は Claude の案。例の出どころは docs/rules/records/corrections-repeats.md の Q の行と、.claude/hooks/guard-reply-language.sh の頭の注記。 -->

<div class="reader-lead glow-card" id="atl-gist"><span class="reader-lead__label">ざっくりいうと</span>
<p>このページは、pjdhiro の見方をもとに Claude が書き、今の姿からありたい姿へ進む途中で起きることを、一枚の図で解説しています。</p>
<p>問い：進む途中で、思っていたことと実際がずれていると気づいたら、どこから直せばよいのでしょうか。</p>
<p>今のところの答え：まず作っているものを直し、ずれが残れば、作り方、作り方の見直し方へと、直す所を移します。</p>
<p>骨格：図を見てから、線、途中の一点、三つの輪、行き先が動く場合の順に読みます。</p>
</div>

<p class="reader-summary__title">概要</p>

<p class="reader-lead"><span class="reader-lead__label">問い</span>今の姿と、ありたい姿を描いて、計画を立てたとします。進み始めると、思っていたとおりにならない所が出てきます。そのとき、何を直せばよいのでしょうか。直しても、また同じことが起きるときは、どうすればよいのでしょうか。</p>

<div class="reader-lead"><span class="reader-lead__label">今の答え</span>
<p>はじめは、作っているもののデザインを直します。それで足りれば、また先へ進めます。</p>
<p>直しても同じずれが残るなら、デザインの仕方のほうを見直します。それでも残るなら、いつ、どう見直すかの決め方を見直します。どこまで広げても、最後はデザインを直して、元の道に戻ります。</p>
<p>ありたい姿のほうを、描き直すこともあります。</p>
</div>

## 一枚の図

<!--OPEN-->

<figure class="glow-card reader-figure" id="atl-figure" data-zoom data-zoom-title="途中でずれに気づき、三つの輪のどれかを回って、また進む"><p class="fig-title"><b>途中でずれに気づき、三つの輪のどれかを回って、また進む</b> <a class="info-i" href="#atl-reading" aria-label="この図の読み方について"></a></p><svg viewBox="0 0 360 352" xmlns="http://www.w3.org/2000/svg" role="img" class="fig-compact" aria-label="左下の As-Is（今の姿）から、右上の To-Be（ありたい姿）へ、斜めに上がる点線がある。線の途中の一点に、ずれに気づく、と書いてある。その点から、大きさの違う三つの輪が出て、同じ点へ戻る。小さい輪はデザインの直し、中の輪はデザイン方法の見直し、大きい輪は見直し方の見直し。同じ点から、動いた To-Be（描き直した姿）へ向かう実線も伸びる。はじめの To-Be から、動いた To-Be へは、点線の矢印がある。"><defs><marker id="atl-ink" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="11" markerHeight="11" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0L10 5L0 10z" fill="var(--ink)"/></marker><marker id="atl-gold" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="11" markerHeight="11" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0L10 5L0 10z" fill="var(--gold)"/></marker><marker id="atl-coral" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="13" markerHeight="13" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0L10 5L0 10z" fill="var(--coral)"/></marker></defs><g fill="none" stroke="var(--ink)" stroke-width="1.6"><path d="M36 266L326 63" stroke-dasharray="6 5" marker-end="url(#atl-ink)"/><path d="M180 165A62 62 0 1 1 153.5 215.8" marker-end="url(#atl-ink)"/><path d="M153.5 215.8A62 62 0 0 1 180 165"/><path d="M180 165A32 32 0 1 1 166.3 191.2" marker-end="url(#atl-ink)"/><path d="M166.3 191.2A32 32 0 0 1 180 165"/></g><g fill="none" stroke="var(--coral)" stroke-width="3"><path d="M180 165A92 92 0 1 1 140.7 240.4" marker-end="url(#atl-coral)"/><path d="M140.7 240.4A92 92 0 0 1 180 165"/></g><g fill="none" stroke="var(--gold)" stroke-width="2.4"><path d="M180 165L228 48" marker-end="url(#atl-gold)"/><path d="M306 70Q276 68 246 48" stroke-width="2" stroke-dasharray="6 4" marker-end="url(#atl-gold)"/></g><circle cx="30" cy="270" r="5" fill="var(--ink)"/><g fill="var(--white)" stroke="var(--gold)" stroke-width="2"><circle cx="105" cy="217.5" r="4"/><circle cx="262" cy="107.6" r="4"/></g><circle cx="180" cy="165" r="7" fill="var(--gold)"/><g font-size="14" font-weight="500" fill="var(--ink)"><text x="14" y="294">As-Is</text><text x="350" y="34" text-anchor="end">To-Be</text><text x="224" y="20" text-anchor="middle" fill="var(--gold)">動いた To-Be</text><text x="166" y="136" text-anchor="end" fill="var(--gold)">ずれに気づく</text><g text-anchor="middle" stroke="var(--white)" stroke-width="11" stroke-linejoin="round" paint-order="stroke"><text x="209" y="226">デザインの直し</text><text x="224" y="282">デザイン方法の見直し</text><text x="233" y="336" fill="var(--coral)">見直し方の見直し</text></g></g><g font-size="13" fill="var(--mid)"><text x="14" y="311">今の姿</text><text x="350" y="51" text-anchor="end">ありたい姿</text><text x="224" y="37" text-anchor="middle">描き直した姿</text><text x="166" y="153" text-anchor="end">線の、どこかで</text></g></svg></figure>

<details id="atl-reading" data-peek hidden><summary>この図の読み方</summary>

- 斜めの点線は、今の姿からありたい姿へ進む道です。角度や長さは、測って決めたものではありません。
- 塗った丸は、ずれに気づいた所です。白い丸は、ほかの所でも気づきうることを示しています。
- 輪の大きさは、見直す範囲の広さです。かかる時間や、効き目の大きさではありません。
- 三つの輪が、いつも全部回るわけではありません。小さい輪で済めば、そのまま先へ進みます。

</details>

ここからは、図の部品を一つずつ足しながら読みます。

## 線 — 今の姿から、ありたい姿へ

<!--OPEN-->

<a id="atl-line"></a>左下の As-Is は今の姿、右上の To-Be はありたい姿です。二つを描いて並べ、その差から打ち手を考える手法は、As-Is/To-Be 分析と呼ばれています（「[プロジェクトの現状を、どう分析するか](situation-analysis.html#sa-asis-tobe)」）。二つの姿の差は、ギャップと呼ばれます。図では、線の長さに当たります。

ギャップは、進み始める前から見えています。二つの姿を並べれば分かるからです。計画は、この線をどう進むかを決めたものだといえます。

けれども、線を引いた時点では、まだ一歩も進んでいません。

<!--UML:attr 線 | 今の姿から、ありたい姿へ進む道-->

## 途中の一点 — ずれに気づく

<!--OPEN-->

<a id="atl-notice"></a>進み始めると、デザインしたとおりにならない所が見つかります。このページでは、これをずれと呼びます。ギャップと似ていますが、見える時が違います。

<div><div class="tablefit ks-stack"><table><thead><tr><th></th><th>ギャップ</th><th>ずれ</th></tr></thead><tbody>
<tr><td>何と何の差か</td><td>今の姿と、ありたい姿</td><td>デザインしたことと、実際に起きたこと</td></tr>
<tr><td>いつ見えるか</td><td>二つの姿を描いたとき</td><td>進み始めてから、気づいたとき</td></tr>
<tr><td>図のどこか</td><td>線の長さ</td><td>線の途中の点</td></tr>
</tbody></table></div></div>

ギャップがあるのは、これから進むためです。ずれは、進んでみて分かったことを知らせています。まだ起きていなくても、このまま進めば起きそうだ、と気づくこともあります。

どこで気づくかは、前もって決められません。レビューや検査は、気づく機会を増やす手立てです。気づかなければ、ずれがあっても、輪は回り始めません。

では、気づいたら、何を直すのでしょうか。

<!--UML:attr ずれ | 進む途中で気づく、デザインと実際の差-->

## 三つの輪 — 小さい輪から、大きい輪へ

<!--OPEN-->

<a id="atl-loops"></a>気づいた点からは、三つの輪が出ています。違うのは、何を直すかです。

<div><div class="tablefit ks-stack"><table><thead><tr><th>輪</th><th>直すもの</th><th>この輪へ移るとき</th></tr></thead><tbody>
<tr><td>小：デザインの直し</td><td>作っているもの</td><td>ずれに気づいたとき</td></tr>
<tr><td>中：デザイン方法の見直し</td><td>どう作るか、どう確かめるか</td><td>直しても、同じずれが残るとき</td></tr>
<tr><td>大：見直し方の見直し</td><td>作り方を、いつ、どう見直すか</td><td>方法を見直しても、まだ残るとき</td></tr>
</tbody></table></div></div>

大きい輪を回っただけでは、ずれは減りません。見直し方が変わると、方法の見直しが進みます。方法が変わると、デザインの直し方が変わります。デザインを直して、ようやくずれが減ります。どの輪も線の上の点へ戻るのは、そのためです。

### 例 — AI の返事が、日本語でなくなる

このサイトは、pjdhiro と Claude が一緒に作っています。返事は日本語で書くことになっていますが、英語の資料を読んだ直後などに、英語で返してしまうことがありました。

<div><div class="tablefit ks-stack"><table><thead><tr><th>輪</th><th>したこと</th><th>そのあと</th></tr></thead><tbody>
<tr><td>小</td><td>その返事を、日本語で書き直す</td><td>別の日に、また英語になる</td></tr>
<tr><td>中</td><td>返事を出す前に確かめることを、規約の文に書く。くり返すたびに、文を書き直す</td><td>7 回書き直しても、止まらない</td></tr>
<tr><td>大</td><td>誤りのたびに文を直す、という見直し方を改める。文で止まらない誤りは、自動で止める仕組みに移す</td><td>仕組みが、英語の返事を止めるようになる。見えない所では、まだ起きる</td></tr>
</tbody></table></div></div>

中の輪を何度もまわったあとで、見直し方のほうを変えました。仕組みに止められた返事は、その場で日本語に書き直します。大きい輪から始まった直しも、最後は小さい輪で終わっています。

この例では、「返事は日本語で」という行き先は、はじめから変わっていません。行き先のほうが変わることもあります。

### 三つより上は、無いのか

輪は、もっと大きく描き続けられます。見直し方の見直しにも、その見直し方があるからです。図では三つで止めました。形が同じことは、三つあれば分かります。

<!--UML:attr 輪 | デザイン・デザイン方法・見直し方の、どれを直すか-->
<!--UML:constraint 三つの輪が、いつも全部回るとは読まない-->

## 動いた To-Be — 行き先を、描き直す

<!--OPEN-->

<a id="atl-moved"></a>進んでみて、ありたい姿のほうが違っていたと気づくことがあります。たとえば、使う人の話を聞くうちに、作るはずだったものとは別のものが要ると分かったときです。

そのときは、To-Be を描き直します。図では、気づいた点から、動いた To-Be へ向けて新しい線が伸びています。ギャップも、描き直した姿との差に変わります。出発点へは戻りません。ここまで進んで分かったことが、新しい姿を描く材料になります。

To-Be は、はじめから正しく描けるとは限りません。業務の流れの見直し方を調べた論文は、ありたい姿を実際に作る段について、多くの手法では手順が示されず、使う人の創造に任されていると書いています（[グロスたち、2021 年、2.2 節](https://doi.org/10.1108/BPMJ-03-2020-0116)）。人が描いた姿なら、途中で描き直すことも、進み方の一部と見てよさそうです。

<!--UML:attr 動いた To-Be | 途中で描き直した、ありたい姿-->

## 図を、自分の仕事に当てる

<!--OPEN-->

<a id="atl-use"></a>思ったとおりに進まないときに、図の順で問えます。

1. 気づいたのは、どんなずれか。何をデザインし、実際には何が起きたか。
2. 作っているものを直せば、済むか。
3. 同じずれは、前にもあったか。あったなら、作り方か、確かめ方に、直す所は無いか。
4. 作り方を何度も見直しているのに、残っているか。残っているなら、見直し方は今のままでよいか。
5. ありたい姿は、いまも同じか。

3 と 4 は、くり返しに気づいて初めて問えます。前に何を直したかを短く書き残しておくと、くり返しに気づきやすくなります。

## 保持論点

<!--OPEN-->

- To-Be が動くのは、どの輪を回っているときなのでしょうか。
- ずれに気づいても、直しが始まらないときは、何が起きているのでしょうか。
- まだ起きていないずれには、どの輪から入ればよいのでしょうか。

## 関連するページ

<!--OPEN-->

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="situation-analysis.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">プロジェクトの現状を、どう分析するか</span><span class="reader-linkcard__sub">As-Is/To-Be 分析を含む、現状を分析する手法の一覧。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/situation-analysis.html</span></span>
</a>
<a class="reader-linkcard glow-link" href="method-design.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">プロジェクトの進め方をデザインする</span><span class="reader-linkcard__sub">作るものと並べて、進め方そのものをデザインするやり方。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/method-design.html</span></span>
</a>
</div>

## このページについて

<!--OPEN-->

このページは、pjdhiro の依頼で、Claude が書きました（2026-12-24）。線の途中でずれに気づくと見ること、三つの輪の順、To-Be が動く場合を入れることは、pjdhiro の見方です。ギャップとずれの分け方と、五つの問いは、Claude が足しました。As-Is/To-Be 分析に、もとから三つの輪があるわけではありません。文責は Claude です。

<details><summary>この図の要素を、クラス図で見る</summary>

<!--UML:class 途中で気づくずれと三つの輪-->

<!--FIGURE:asis-tobe-loops-definition-->

</details>

<details><summary>出典</summary>

- Gross, S., Stelzl, K., Grisold, T., Mendling, J., Röglinger, M., & vom Brocke, J. (2021). [The business process design space for exploring process redesign alternatives](https://doi.org/10.1108/BPMJ-03-2020-0116). *Business Process Management Journal*, 27(8), 25–56.（[ウィーン経済大学のリポジトリにある出版社の版](https://research.wu.ac.at/ws/files/16972305/10-1108_BPMJ-03-2020-0116.pdf)で読みました）

As-Is/To-Be 分析の来歴の出典は、「[プロジェクトの現状を、どう分析するか](situation-analysis.html#sa-asis-tobe)」にあります。

</details>
