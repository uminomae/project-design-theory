# プロジェクト手法の適用条件

<div class="reader-lead glow-card" id="mc-gist"><span class="reader-lead__label">ざっくりいうと</span>
<p>このページは、pjdhiro の依頼で Claude が論文を調べ、17 の進め方の手法に、原典や調べた論文が書いた合う場と限界を当てて、論文の言葉と頁で並べています。</p>
<p>問い：プロジェクトの進め方の手法は、論文の上で、どんな場に合うと書かれてきたのでしょうか。</p>
<p>今のところの答え：論文の多くは、要求の変わりやすさや開発者の技能など、手法が向く場の条件を書いており、実務家の調査では 732 件中 562 件がやり方を組み合わせていました。</p>
<p>骨格：17 の手法の合う場と限界を三つの括りで並べ、絞り込める一覧にして、このページの作り方へ進みます。</p>
</div>

どの管理手法を採るかの全体や、人の側から手法を組む見方を探していた方には、別のページがあります。

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="method-design.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">プロジェクトの進め方をデザインする — どの管理手法を採るか</span><span class="reader-linkcard__sub">進め方（管理手法）は、どう選び、どう組めばよいのかを、総論として見渡す</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/method-design.html</span></span>
</a>
<a class="reader-linkcard glow-link" href="method-stages.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">メンバーの自我の発達段階から、進め方をデザインする</span><span class="reader-linkcard__sub">手法が前提にした人の像を自我の発達段階と並べ、進め方の部品をメンバーの様子に合わせて組む案を示す</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/method-stages.html</span></span>
</a>
</div>

<p class="reader-summary__title">概要</p>

<p class="reader-lead"><span class="reader-lead__label">問い</span>プロジェクトの進め方の手法は、論文の上で、どんな場に合うと書かれてきたのでしょうか。</p>

<div class="reader-lead"><span class="reader-lead__label">今の答え</span>
手法を出した論文や、手法を調べた論文の多くは、その手法が向く場と向かない場の条件を書いています。その条件には、要求の変わりやすさや規模のような環境の側と、開発者の知識と技能や経験のような人の側が入っています。ソフトウェア開発の実務家に 2017 年に聞いた国際調査（2019 年の論文）では、分析した回答の多く（732 件のうち 562 件）が、いくつかのやり方を組み合わせて使っている、と答えています。
</div>

<!--UML:tests 進め方の手法-->

<!--FIGURE:method-conditions-uml-->

## 手法ごとの、合う場と限界

<!--OPEN-->

手法の名の下に、原典か、その手法を調べた論文が書いた合う場と条件・利点・限界・使われた事例と広がりを、頁を添えて並べます。括り（計画を先に立てる・くり返して少しずつ作る・環境に合わせて選び、組み合わせる）と種類（手法・手法の組み合わせ・選び方や見立ての枠組み）は、探しやすくするためにこのページが置いたもので、論文の分け方ではありません。

条件は、次の二つの側から読めます。

- **環境の側の条件を見る。** 要求の変わりやすさや規模のような条件です。
- **人の側の条件を見る。** 開発者の知識と技能や経験のような条件です。

<!--METHOD-INDEX-->

<div class="mc-tools" id="mc-tools" hidden>
<div class="mc-tools__row" role="group" aria-label="括りで絞り込む"><span class="mc-tools__label">括り</span><button type="button" data-f="group" data-v="all" aria-pressed="true">すべて</button><button type="button" data-f="group" data-v="plan" aria-pressed="false">計画を先に立てる</button><button type="button" data-f="group" data-v="iterate" aria-pressed="false">くり返して少しずつ作る</button><button type="button" data-f="group" data-v="select" aria-pressed="false">環境に合わせて選び、組み合わせる</button></div>
<div class="mc-tools__row" role="group" aria-label="種類で絞り込む"><span class="mc-tools__label">種類</span><button type="button" data-f="kind" data-v="all" aria-pressed="true">すべて</button><button type="button" data-f="kind" data-v="method" aria-pressed="false">手法</button><button type="button" data-f="kind" data-v="mix" aria-pressed="false">手法の組み合わせ</button><button type="button" data-f="kind" data-v="frame" aria-pressed="false">選び方・見立ての枠組み</button></div>
<div class="mc-tools__row"><label class="mc-tools__label" for="mc-sort">並べ方</label><select id="mc-sort"><option value="page">括りの順</option><option value="year">論文の年の順</option></select><span class="mc-tools__count" id="mc-count" aria-live="polite"></span><button type="button" class="mc-tools__reset" id="mc-reset" hidden>絞り込みを外す</button></div>
<p class="mc-none" id="mc-none" hidden>この組み合わせに当てはまる手法はありません。<button type="button" class="mc-tools__reset" data-reset>絞り込みを外す</button></p>
</div>

<!--METHOD-CONDITIONS-->

## このページの作り方

<!--OPEN-->

載せたのは、査読のある論文と会議の論文、それに提唱者の講演の要約のうち、Claude が本文（著者稿や掲載前の版を含む）を開いて頁を確かめたものだけです。手法の説明は、論文が書いたことの要約で、英語の短い引用は原文のままにしています。「合う場と条件」には、著者が書いた前提と、条件で結果が変わった観測を置きます。使われた事例・広がりの記録・使っている割合の数は、「使われた事例と広がり」に分けました。

一件の頭の「原典」は、手法や見立ての枠組みを提唱した人が書いた文です。提唱した最初の論文のほか、提唱者があとで手法を書き直した論文や、振り返った講演の要約もあり、どれかは一件の頭に書いています。提唱の論文を置かなかった手法は、一件の頭にその旨を書き、その手法を調べた論文（総説・調査・事例研究など）で示しています。並べ方の「論文の年の順」は、原典があればその年、無ければ、その手法をおもに調べた論文のうち早いものの年で並べます。「その後の論文」は、手法が出たあとの論文で、一件の頭に置いた文より前に出たものもあります。その欄の役の名（総説・調査・事例研究・実証・検証・批判・歴史・理論）は、論文が何をしたものかを、このページが一語で添えたものです。
