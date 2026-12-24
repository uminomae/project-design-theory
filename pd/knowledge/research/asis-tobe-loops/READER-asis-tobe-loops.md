# As-Is から To-Be への途中で、ずれに気づいたら

<!-- 工事中（2026-12-24）。reader/asis-tobe-loops.html に組み立てる（noindex）。種類は自作ライブラリ。As-Is/To-Be 分析の線の上に、ずれに気づく点と、三つの直しの輪を置いた一枚の図だけを説明する。図の置き方（線の途中で気づく・三つの輪の順・To-Be が動く場合）は pjdhiro の見方。ギャップとずれの分け方は Claude の案。例の出どころは docs/rules/records/corrections-repeats.md の Q の行と、.claude/hooks/guard-reply-language.sh の頭の注記。 -->

<div class="reader-lead glow-card" id="atl-gist"><span class="reader-lead__label">ざっくりいうと</span>
<p>このページは、pjdhiro の見方をもとに Claude が書き、ありたい姿へ進む途中の直し方を、一枚の図で解説しています。</p>
<p>問い：途中でずれに気づいたら、どこから直せばよいのでしょうか。</p>
<p>今のところの答え：小さい輪から直し、残れば大きい輪へ移ります。</p>
<p>骨格：図を見てから、例を一つ読みます。</p>
</div>

<p class="reader-summary__title">概要</p>

<p class="reader-lead"><span class="reader-lead__label">問い</span>計画を立てて進み始めると、思っていたとおりにならない所が出てきます。何を直せばよいのでしょうか。直しても、また同じことが起きるときは、どうすればよいのでしょうか。</p>

<p class="reader-lead"><span class="reader-lead__label">今の答え</span>はじめは、作っているもののデザインを直します。同じずれが残るならデザイン方法を、それでも残るなら見直し方を見直します。どこを直しても、元の線に戻って進みます。ありたい姿のほうを、描き直すこともあります。</p>

## 一枚の図

<!--OPEN-->

<figure class="glow-card reader-figure" id="atl-figure"><p class="fig-title"><b>ずれに気づいたら、小さい輪から直し、線に戻って進む</b> <a class="info-i" href="#atl-reading" aria-label="この図の読み方について"></a></p><svg class="fig-wide" viewBox="0 0 660 470" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="左下の As-Is（今の姿）から、右上の To-Be（ありたい姿）へ、斜めに線が上がる。途中のどこかで、ずれに気づく。その点から三つの輪が出て、同じ点に戻る。1 の小さい輪はデザインの直しで、作っているものを直す。直しても同じずれが残ったら、2 の中の輪、デザイン方法の見直しへ移り、作り方・確かめ方を直す。それでもまだ残ったら、3 の大きい輪、見直し方の見直しへ移り、いつ、どう見直すかを直す。輪は同じ形で、さらに続く。直ったら、線に戻って、また進む。To-Be のほうが動くこともあり、そのときは、気づいた点から、動いた To-Be へ向かう。"><defs><marker id="atl-w-ink" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="11" markerHeight="11" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0L10 5L0 10z" fill="var(--ink)"/></marker><marker id="atl-w-gold" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="12" markerHeight="12" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0L10 5L0 10z" fill="var(--gold)"/></marker><marker id="atl-w-coral" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="13" markerHeight="13" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0L10 5L0 10z" fill="var(--coral)"/></marker><marker id="atl-w-mid" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0L10 5L0 10z" fill="var(--mid)"/></marker></defs><g fill="none" stroke="var(--ink)" stroke-width="2"><path d="M40 342L161 281.5" marker-end="url(#atl-w-ink)"/><path d="M161 281.5L260 232"/><path d="M260 232L590 67" stroke-dasharray="6 5" marker-end="url(#atl-w-ink)"/></g><g fill="none" stroke="var(--coral)" stroke-width="3"><path d="M260 232A98 98 0 1 1 206.1 327.5" marker-end="url(#atl-w-coral)"/><path d="M206.1 327.5A98 98 0 0 1 260 232"/></g><g fill="none" stroke="var(--ink)" stroke-width="2"><path d="M260 232A66 66 0 1 1 223.7 296.3" marker-end="url(#atl-w-ink)"/><path d="M223.7 296.3A66 66 0 0 1 260 232"/></g><g fill="none" stroke="var(--ink)" stroke-width="2"><path d="M260 232A36 36 0 1 1 240.2 267.1" marker-end="url(#atl-w-ink)"/><path d="M240.2 267.1A36 36 0 0 1 260 232"/></g><g fill="none" stroke="var(--gold)"><path d="M260 232L368 56" stroke-width="2.4" marker-end="url(#atl-w-gold)"/><path d="M560 72Q500 44 456 46" stroke-width="2" stroke-dasharray="6 4" marker-end="url(#atl-w-gold)"/></g><circle cx="40" cy="342" r="5" fill="var(--ink)"/><circle cx="260" cy="232" r="8" fill="var(--gold)"/><rect x="424" y="226" width="232" height="54" rx="8" fill="var(--white)" stroke="var(--ink)" stroke-width="1.2"/><text x="466" y="248.0" font-size="15" font-weight="500" fill="var(--ink)">デザインの直し</text><text x="466" y="268.0" font-size="13" fill="var(--mid)">作っているものを直す</text><path d="M446 284V305" stroke="var(--mid)" stroke-width="1.6" marker-end="url(#atl-w-mid)"/><text x="466" y="299.0" font-size="13" fill="var(--ink)">直しても、同じずれが残ったら</text><rect x="424" y="308" width="232" height="54" rx="8" fill="var(--white)" stroke="var(--ink)" stroke-width="1.2"/><text x="466" y="330.0" font-size="15" font-weight="500" fill="var(--ink)">デザイン方法の見直し</text><text x="466" y="350.0" font-size="13" fill="var(--mid)">作り方・確かめ方を直す</text><path d="M446 366V387" stroke="var(--mid)" stroke-width="1.6" marker-end="url(#atl-w-mid)"/><text x="466" y="381.0" font-size="13" fill="var(--ink)">それでも、まだ残ったら</text><rect x="424" y="390" width="232" height="54" rx="8" fill="var(--white)" stroke="var(--coral)" stroke-width="2"/><text x="466" y="412.0" font-size="15" font-weight="500" fill="var(--coral)">見直し方の見直し</text><text x="466" y="432.0" font-size="13" fill="var(--mid)">いつ、どう見直すかを直す</text><path d="M446 449V467" stroke="var(--mid)" stroke-width="2.4" stroke-linecap="round" stroke-dasharray="0 7"/><text x="466" y="463" font-size="13" fill="var(--mid)">同じ形で、さらに続く</text><circle cx="347.7" cy="407.3" r="11" fill="var(--coral)"/><text x="347.7" y="412.3" text-anchor="middle" font-size="14" font-weight="500" fill="var(--white)">3</text><circle cx="319" cy="350.1" r="11" fill="var(--ink)"/><text x="319" y="355.1" text-anchor="middle" font-size="14" font-weight="500" fill="var(--white)">2</text><circle cx="292.2" cy="296.4" r="11" fill="var(--ink)"/><text x="292.2" y="301.4" text-anchor="middle" font-size="14" font-weight="500" fill="var(--white)">1</text><circle cx="446" cy="253" r="11" fill="var(--ink)"/><text x="446" y="258" text-anchor="middle" font-size="14" font-weight="500" fill="var(--white)">1</text><circle cx="446" cy="335" r="11" fill="var(--ink)"/><text x="446" y="340" text-anchor="middle" font-size="14" font-weight="500" fill="var(--white)">2</text><circle cx="446" cy="417" r="11" fill="var(--coral)"/><text x="446" y="422" text-anchor="middle" font-size="14" font-weight="500" fill="var(--white)">3</text><text x="22" y="368" font-size="15" font-weight="500" fill="var(--ink)">As-Is</text><text x="22" y="386" font-size="13" fill="var(--mid)">今の姿</text><text x="650" y="32" font-size="15" font-weight="500" text-anchor="end" fill="var(--ink)">To-Be</text><text x="650" y="50" font-size="13" text-anchor="end" fill="var(--mid)">ありたい姿</text><text x="112" y="274" font-size="14" font-weight="500" text-anchor="end" fill="var(--ink)">進む</text><text x="246" y="185" font-size="13" text-anchor="end" fill="var(--mid)">途中のどこかで</text><text x="246" y="204" font-size="15" font-weight="500" text-anchor="end" fill="var(--gold)">ずれに気づく</text><text x="372" y="26" font-size="15" font-weight="500" text-anchor="middle" fill="var(--gold)">動いた To-Be</text><text x="372" y="44" font-size="13" text-anchor="middle" fill="var(--mid)">行き先が動くこともある</text><text x="378" y="200" font-size="14" font-weight="500" fill="var(--ink)">直ったら、線に戻って、また進む</text></svg><svg class="fig-narrow" viewBox="0 0 300 592" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="左下の As-Is（今の姿）から、右上の To-Be（ありたい姿）へ、斜めに線が上がる。途中のどこかで、ずれに気づく。その点から三つの輪が出て、同じ点に戻る。1 の小さい輪はデザインの直しで、作っているものを直す。直しても同じずれが残ったら、2 の中の輪、デザイン方法の見直しへ移り、作り方・確かめ方を直す。それでもまだ残ったら、3 の大きい輪、見直し方の見直しへ移り、いつ、どう見直すかを直す。輪は同じ形で、さらに続く。直ったら、線に戻って、また進む。To-Be のほうが動くこともあり、そのときは、気づいた点から、動いた To-Be へ向かう。"><defs><marker id="atl-n-ink" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="11" markerHeight="11" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0L10 5L0 10z" fill="var(--ink)"/></marker><marker id="atl-n-gold" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="12" markerHeight="12" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0L10 5L0 10z" fill="var(--gold)"/></marker><marker id="atl-n-coral" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="13" markerHeight="13" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0L10 5L0 10z" fill="var(--coral)"/></marker><marker id="atl-n-mid" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0L10 5L0 10z" fill="var(--mid)"/></marker></defs><g fill="none" stroke="var(--ink)" stroke-width="2"><path d="M20 254L69.1 220.3" marker-end="url(#atl-n-ink)"/><path d="M69.1 220.3L109.3 192.8"/><path d="M109.3 192.8L268 84" stroke-dasharray="6 5" marker-end="url(#atl-n-ink)"/></g><g fill="none" stroke="var(--coral)" stroke-width="3"><path d="M109.3 192.8A74 74 0 1 1 78.9 269.8" marker-end="url(#atl-n-coral)"/><path d="M78.9 269.8A74 74 0 0 1 109.3 192.8"/></g><g fill="none" stroke="var(--ink)" stroke-width="2"><path d="M109.3 192.8A50 50 0 1 1 88.7 244.8" marker-end="url(#atl-n-ink)"/><path d="M88.7 244.8A50 50 0 0 1 109.3 192.8"/></g><g fill="none" stroke="var(--ink)" stroke-width="2"><path d="M109.3 192.8A28 28 0 1 1 97.8 221.9" marker-end="url(#atl-n-ink)"/><path d="M97.8 221.9A28 28 0 0 1 109.3 192.8"/></g><g fill="none" stroke="var(--gold)"><path d="M109.3 192.8L150 52" stroke-width="2.4" marker-end="url(#atl-n-gold)"/><path d="M250 86Q215 66 176 54" stroke-width="2" stroke-dasharray="6 4" marker-end="url(#atl-n-gold)"/></g><circle cx="20" cy="254" r="5" fill="var(--ink)"/><circle cx="109.3" cy="192.8" r="8" fill="var(--gold)"/><rect x="1" y="346" width="298" height="54" rx="8" fill="var(--white)" stroke="var(--ink)" stroke-width="1.2"/><text x="43" y="368.0" font-size="15" font-weight="500" fill="var(--ink)">デザインの直し</text><text x="43" y="388.0" font-size="13" fill="var(--mid)">作っているものを直す</text><path d="M23 404V425" stroke="var(--mid)" stroke-width="1.6" marker-end="url(#atl-n-mid)"/><text x="43" y="419.0" font-size="13" fill="var(--ink)">直しても、同じずれが残ったら</text><rect x="1" y="428" width="298" height="54" rx="8" fill="var(--white)" stroke="var(--ink)" stroke-width="1.2"/><text x="43" y="450.0" font-size="15" font-weight="500" fill="var(--ink)">デザイン方法の見直し</text><text x="43" y="470.0" font-size="13" fill="var(--mid)">作り方・確かめ方を直す</text><path d="M23 486V507" stroke="var(--mid)" stroke-width="1.6" marker-end="url(#atl-n-mid)"/><text x="43" y="501.0" font-size="13" fill="var(--ink)">それでも、まだ残ったら</text><rect x="1" y="510" width="298" height="54" rx="8" fill="var(--white)" stroke="var(--coral)" stroke-width="2"/><text x="43" y="532.0" font-size="15" font-weight="500" fill="var(--coral)">見直し方の見直し</text><text x="43" y="552.0" font-size="13" fill="var(--mid)">いつ、どう見直すかを直す</text><path d="M23 569V587" stroke="var(--mid)" stroke-width="2.4" stroke-linecap="round" stroke-dasharray="0 7"/><text x="43" y="583" font-size="13" fill="var(--mid)">同じ形で、さらに続く</text><circle cx="193" cy="314.9" r="11" fill="var(--coral)"/><text x="193" y="319.9" text-anchor="middle" font-size="14" font-weight="500" fill="var(--white)">3</text><circle cx="165.8" cy="275.3" r="11" fill="var(--ink)"/><text x="165.8" y="280.3" text-anchor="middle" font-size="14" font-weight="500" fill="var(--white)">2</text><circle cx="140.9" cy="239" r="11" fill="var(--ink)"/><text x="140.9" y="244" text-anchor="middle" font-size="14" font-weight="500" fill="var(--white)">1</text><circle cx="23" cy="373" r="11" fill="var(--ink)"/><text x="23" y="378" text-anchor="middle" font-size="14" font-weight="500" fill="var(--white)">1</text><circle cx="23" cy="455" r="11" fill="var(--ink)"/><text x="23" y="460" text-anchor="middle" font-size="14" font-weight="500" fill="var(--white)">2</text><circle cx="23" cy="537" r="11" fill="var(--coral)"/><text x="23" y="542" text-anchor="middle" font-size="14" font-weight="500" fill="var(--white)">3</text><text x="4" y="280" font-size="15" font-weight="500" fill="var(--ink)">As-Is</text><text x="4" y="297" font-size="13" fill="var(--mid)">今の姿</text><text x="298" y="50" font-size="15" font-weight="500" text-anchor="end" fill="var(--ink)">To-Be</text><text x="298" y="67" font-size="13" text-anchor="end" fill="var(--mid)">ありたい姿</text><text x="48" y="216" font-size="14" font-weight="500" text-anchor="end" fill="var(--ink)">進む</text><text x="96" y="150" font-size="13" text-anchor="end" fill="var(--mid)">途中のどこかで</text><text x="96" y="168" font-size="15" font-weight="500" text-anchor="end" fill="var(--gold)">ずれに気づく</text><text x="128" y="20" font-size="15" font-weight="500" text-anchor="middle" fill="var(--gold)">動いた To-Be</text><text x="128" y="38" font-size="13" text-anchor="middle" fill="var(--mid)">行き先が動くこともある</text><text x="212" y="162" font-size="14" font-weight="500" fill="var(--ink)">直ったら、</text><text x="212" y="180" font-size="14" font-weight="500" fill="var(--ink)">線に戻って、</text><text x="212" y="198" font-size="14" font-weight="500" fill="var(--ink)">また進む</text></svg></figure>

<details id="atl-reading" data-peek hidden><summary>この図の読み方</summary>

- 斜めの線は、今の姿からありたい姿へ進む道です。進んだ所を実線、これから進む所を点線にしました。角度や長さは、測って決めたものではありません。
- 線の長さは、ギャップ（今の姿と、ありたい姿の差）に当たります。描いたときから見えています。途中の点は、ずれ（デザインしたことと、実際に起きたことの差）です。進み始めてから気づきます。まだ起きていなくても、起きそうだと気づくこともあります。二つの分け方は、Claude の案です。
- 輪の大きさは、見直す範囲の広さです。かかる時間や、効き目の大きさではありません。
- 三つの輪が、いつも全部回るわけではありません。小さい輪で済めば、そのまま先へ進みます。

</details>

大きい輪を回っただけでは、ずれは減りません。見直し方が変わると方法が変わり、方法が変わるとデザインの直し方が変わって、ようやくずれが減ります。

次の輪へ移るには、同じずれが前にもあったと気づく必要があります。前に何を直したかを、短く書き残しておくと気づきやすくなります。

<details id="atl-example"><summary>例 — AI の返事が、日本語でなくなる</summary>

このサイトを一緒に作っている Claude は、日本語で返事を書くことになっています。それでも、英語の資料を読んだ直後などに、英語で返すことがありました。

<div><div class="tablefit ks-stack"><table><thead><tr><th>輪</th><th>したこと</th><th>そのあと</th></tr></thead><tbody>
<tr><td>1 デザインの直し</td><td>その返事を、日本語で書き直す</td><td>別の日に、また英語になる</td></tr>
<tr><td>2 デザイン方法の見直し</td><td>返事の前に確かめることを規約に書き、くり返すたびに書き直す</td><td>7 回書き直しても、止まらない</td></tr>
<tr><td>3 見直し方の見直し</td><td>文を直し続けるのをやめ、自動で止める仕組みに移す</td><td>止められた返事を、その場で日本語に直す。仕組みから見えない所では、まだ起きる</td></tr>
</tbody></table></div></div>

</details>

<!--UML:attr 線 | 今の姿から、ありたい姿へ進む道-->
<!--UML:attr ずれ | 進む途中で気づく、デザインと実際の差-->
<!--UML:attr 輪 | デザイン・デザイン方法・見直し方の、どれを直すか-->
<!--UML:constraint 三つの輪が、いつも全部回るとは読まない-->
<!--UML:attr 動いた To-Be | 途中で描き直した、ありたい姿-->

## 保持論点

- To-Be が動くのは、どの輪を回っているときなのでしょうか。
- ずれに気づいても、直しが始まらないときは、何が起きているのでしょうか。
- まだ起きていないずれには、どの輪から入ればよいのでしょうか。

## 関連するページ

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="situation-analysis.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">プロジェクトの現状を、どう分析するか</span><span class="reader-linkcard__sub">As-Is/To-Be 分析を含む、現状を分析する手法の一覧。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/situation-analysis.html</span></span>
</a>
<a class="reader-linkcard glow-link" href="method-design.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">プロジェクトの進め方をデザインする</span><span class="reader-linkcard__sub">作るものと並べて、進め方そのものをデザインするやり方。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/method-design.html</span></span>
</a>
</div>

## このページについて

このページは、pjdhiro の依頼で、Claude が書きました（2026-12-24）。線の途中でずれに気づくと見ること、三つの輪の順、To-Be が動く場合を入れることは、pjdhiro の見方です。ギャップとずれの分け方と、直したことを書き残す話は、Claude が足しました。As-Is/To-Be 分析に、もとから三つの輪があるわけではありません。文責は Claude です。

<details><summary>この図の要素を、クラス図で見る</summary>

<!--UML:class 途中で気づくずれと三つの輪-->

<!--FIGURE:asis-tobe-loops-definition-->

</details>

<details><summary>出典</summary>

As-Is/To-Be 分析の来歴の出典は、「[プロジェクトの現状を、どう分析するか](situation-analysis.html#sa-asis-tobe)」にあります。

</details>
