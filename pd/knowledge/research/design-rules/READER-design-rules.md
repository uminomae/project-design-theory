# プロジェクトデザインの方法のデザイン

<!-- 工事中（2026-12-25）。reader/design-rules.html に組み立てる（noindex）。種類は目次。題は仮（pjdhiro があとで決める）。範囲はプロジェクトデザインの方法のデザインで、デザイン全般には広げない。三段のループ図の 3（見直し方の見直し）に当たるやり方を集める。章は、作り方の図に沿って分ける（全体・囲む・つなぐ・二つを助ける外の手法・記録）。章の分け方の物差しは一つにする。論はここに書かず、項目には行き先と案内の文だけを置く。 -->

<div class="reader-lead glow-card" id="dru-gist"><span class="reader-lead__label">ざっくりいうと</span>
<p>このページは、pjdhiro の依頼で Claude が、プロジェクトデザインの方法を作るときと、作り直すときに使うものを集めて並べ、どこから読むかを案内しています。</p>
<p>骨格：何の目次かを三段の図で見てから、作り方の全体、囲むとき、つなぐとき、二つを助ける外の手法の順に進み、やってみた記録を見ます。終わりに、似た言葉の使い分けがあります。</p>
</div>

<p class="reader-summary__title">概要</p>

この目次は、プロジェクトデザインの方法を、作るときと作り直すときに使うものを集めています。このサイトの三種類のデザインのうち、いちばん上の 3（デザインフローの作り方）に当たります。

<figure class="glow-card reader-figure" id="dru-levels"><p class="fig-title"><b>この目次が集めるのは、三段の 3（デザインフローの作り方）に当たるもの</b></p><!--design-flow:levels--><svg class="fig-compact" viewBox="0 -39 340 727" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="三段のループ図。3 の段に「このページ」の印が付く。デザインと現実のずれが増えると、ずれに気づくことが増える。気づくと、1 デザインの直し、2 デザイン方法の見直し、3 見直し方の見直しが、それぞれ増える。3 を見直すと 2 が増え、2 を見直すと 1 が増え、1 で直すとずれが減る。2 を見直すと、ずれに気づくことも増える。三段は、このサイトが扱う三種類のデザインに当たる。1 は AI 協働のデザイン（アジャイル・AI・GitHub・静的サイトジェネレーター）。2 はプロジェクトデザインフローという、構想・設計・デザインのやり方・手順で、その中に 2.1 があり、作り方はそのままで、デザインフローを使ってデザインフローを直し、またデザインフローへ戻る。3 はデザインフローの作り方で、何をくくり、どうつなぐか。これが変わると、デザインフローが変わる。ここではファサードと呼ぶ。同じ形が、さらに上へ続く。"><defs><marker id="atl-l-ink" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="11" markerHeight="11" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0L10 5L0 10z" fill="var(--ink)"/></marker><marker id="atl-l-navy" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="11" markerHeight="11" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0L10 5L0 10z" fill="var(--navy)"/></marker><marker id="atl-l-plum" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="11" markerHeight="11" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0L10 5L0 10z" fill="color-mix(in srgb, var(--navy) 50%, var(--coral))"/></marker><marker id="atl-l-coral" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="11" markerHeight="11" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0L10 5L0 10z" fill="var(--coral)"/></marker><marker id="atl-l-gold" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="11" markerHeight="11" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0L10 5L0 10z" fill="var(--gold)"/></marker></defs><text x="43" y="-23" font-size="13" fill="var(--mid)">同じ形が、さらに上へ続く</text><path d="M24 -1V-31" stroke="var(--mid)" stroke-width="2.4" stroke-linecap="round" stroke-dasharray="0 7"/><rect x="1" y="5" width="232" height="123" rx="8" fill="color-mix(in srgb, var(--coral) 8%, var(--white))" stroke="var(--coral)" stroke-width="1.6"/><circle cx="24" cy="26" r="11" fill="var(--coral)"/><text x="24" y="31" text-anchor="middle" font-size="14" font-weight="500" fill="var(--white)">3</text><text x="43" y="32" font-size="16" font-weight="500" fill="var(--coral)">見直し方の見直し</text><text x="13" y="56" font-size="13" font-weight="500" fill="var(--ink)">デザインフローの作り方</text><rect x="153" y="-8" width="78" height="23" rx="11.5" fill="var(--coral)"/><text x="192" y="8" text-anchor="middle" font-size="13" font-weight="500" fill="var(--white)">このページ</text><text x="13" y="75" font-size="13" fill="var(--ink)">何をくくり、どうつなぐか。これが</text><text x="13" y="94" font-size="13" fill="var(--ink)">変わると、デザインフローが変わる</text><text x="13" y="113" font-size="13" fill="var(--ink)">（ここではファサード）</text><path d="M24 131V181" fill="none" stroke="var(--ink)" stroke-width="2" marker-end="url(#atl-l-ink)"/><path d="M16 150h16M16 155h16" stroke="var(--ink)" stroke-width="2"/><text x="43" y="160" font-size="13" fill="var(--ink)">＋ 方法の見直しが増える</text><rect x="1" y="184" width="232" height="157" rx="8" fill="color-mix(in srgb, color-mix(in srgb, var(--navy) 50%, var(--coral)) 8%, var(--white))" stroke="color-mix(in srgb, var(--navy) 50%, var(--coral))" stroke-width="1.6"/><circle cx="24" cy="205" r="11" fill="color-mix(in srgb, var(--navy) 50%, var(--coral))"/><text x="24" y="210" text-anchor="middle" font-size="14" font-weight="500" fill="var(--white)">2</text><text x="43" y="211" font-size="16" font-weight="500" fill="color-mix(in srgb, var(--navy) 50%, var(--coral))">デザイン方法の見直し</text><text x="13" y="235" font-size="13" font-weight="500" fill="var(--ink)">プロジェクトデザインフロー</text><text x="13" y="254" font-size="13" fill="var(--ink)">構想・設計・デザインのやり方</text><path d="M100 261V278" fill="none" stroke="color-mix(in srgb, var(--navy) 50%, var(--coral))" stroke-width="2" marker-end="url(#atl-l-plum)"/><rect x="13" y="281" width="172" height="50" rx="6" fill="var(--white)" stroke="color-mix(in srgb, var(--navy) 50%, var(--coral))" stroke-width="1.4"/><text x="21" y="302" font-size="14" font-weight="500" fill="color-mix(in srgb, var(--navy) 50%, var(--coral))">2.1</text><text x="47" y="302" font-size="13" fill="var(--ink)">作り方はそのまま</text><text x="22" y="321" font-size="13" fill="var(--ink)">フローで、フローを直す</text><path d="M187 306H192Q200 306 200 298V262" fill="none" stroke="color-mix(in srgb, var(--navy) 50%, var(--coral))" stroke-width="2" marker-end="url(#atl-l-plum)"/><path d="M24 344V394" fill="none" stroke="var(--ink)" stroke-width="2" marker-end="url(#atl-l-ink)"/><path d="M16 363h16M16 368h16" stroke="var(--ink)" stroke-width="2"/><text x="43" y="373" font-size="13" fill="var(--ink)">＋ デザインの直しが増える</text><rect x="1" y="397" width="232" height="103" rx="8" fill="color-mix(in srgb, var(--navy) 8%, var(--white))" stroke="var(--navy)" stroke-width="1.6"/><circle cx="24" cy="418" r="11" fill="var(--navy)"/><text x="24" y="423" text-anchor="middle" font-size="14" font-weight="500" fill="var(--white)">1</text><text x="43" y="424" font-size="16" font-weight="500" fill="var(--navy)">デザインの直し</text><text x="13" y="448" font-size="13" font-weight="500" fill="var(--ink)">AI 協働のデザイン</text><text x="13" y="467" font-size="13" fill="var(--ink)">アジャイル・AI・GitHub・</text><text x="13" y="486" font-size="13" fill="var(--ink)">静的サイトジェネレーター</text><path d="M24 503V553" fill="none" stroke="var(--ink)" stroke-width="2" marker-end="url(#atl-l-ink)"/><text x="43" y="532" font-size="13" fill="var(--ink)">− ずれが減る</text><rect x="1" y="556" width="140" height="58" rx="8" fill="color-mix(in srgb, var(--ink) 8%, var(--white))" stroke="var(--ink)" stroke-width="1.6"/><text x="71" y="581" font-size="15" font-weight="500" text-anchor="middle" fill="var(--ink)">デザインと</text><text x="71" y="601" font-size="15" font-weight="500" text-anchor="middle" fill="var(--ink)">現実のずれ</text><rect x="196" y="556" width="143" height="58" rx="8" fill="color-mix(in srgb, var(--gold) 8%, var(--white))" stroke="var(--gold)" stroke-width="1.6"/><text x="267" y="590" font-size="16" font-weight="500" text-anchor="middle" fill="var(--gold)">ずれに気づく</text><path d="M144 585H193" fill="none" stroke="var(--ink)" stroke-width="2" marker-end="url(#atl-l-ink)"/><text x="167" y="576" font-size="15" font-weight="500" text-anchor="middle" fill="var(--ink)">＋</text><path d="M254 553V447Q254 439 246 439H236" fill="none" stroke="var(--navy)" stroke-width="2.2" marker-end="url(#atl-l-navy)"/><path d="M298 553V210Q298 202 290 202H236" fill="none" stroke="color-mix(in srgb, var(--navy) 50%, var(--coral))" stroke-width="2.2" marker-end="url(#atl-l-plum)"/><path d="M320 553V45Q320 37 312 37H236" fill="none" stroke="var(--coral)" stroke-width="2.2" marker-end="url(#atl-l-coral)"/><path d="M236 230H268Q276 230 276 238V553" fill="none" stroke="var(--gold)" stroke-width="2.2" stroke-dasharray="6 4" marker-end="url(#atl-l-gold)"/><circle cx="254" cy="506" r="11" fill="var(--white)" stroke="var(--navy)" stroke-width="1.4"/><text x="254" y="510.5" font-size="12" font-weight="500" text-anchor="middle" fill="var(--navy)">B1</text><circle cx="298" cy="443" r="11" fill="var(--white)" stroke="color-mix(in srgb, var(--navy) 50%, var(--coral))" stroke-width="1.4"/><text x="298" y="447.5" font-size="12" font-weight="500" text-anchor="middle" fill="color-mix(in srgb, var(--navy) 50%, var(--coral))">B2</text><circle cx="320" cy="343" r="11" fill="var(--white)" stroke="var(--coral)" stroke-width="1.4"/><text x="320" y="347.5" font-size="12" font-weight="500" text-anchor="middle" fill="var(--coral)">B3</text><circle cx="276" cy="383" r="11" fill="var(--white)" stroke="var(--gold)" stroke-width="1.4"/><text x="276" y="387.5" font-size="12" font-weight="500" text-anchor="middle" fill="var(--gold)">R</text><text x="244" y="535" font-size="13" text-anchor="end" fill="var(--ink)">気づくと ＋</text><text x="1" y="642" font-size="13" fill="var(--ink)">B1〜B3：回ると、ずれが減るループ</text><text x="1" y="664" font-size="13" fill="var(--ink)">R：見直すほど気づき、気づくほど見直すループ</text></svg><!--/design-flow:levels--></figure>

図の読み方と、三段の見分け方は「[デザインフローの作り方](asis-tobe-loops.html#atl-loop)」にあります。

<p class="reader-lead"><span class="reader-lead__label">問い</span>プロジェクトを、どう構想し、どう設計するか。その方法そのものは、どうやって作り、どう作り直せばよいのでしょうか。</p>

ここに並ぶのは、プロジェクトをデザインする方法の、そのまた作り方に関わるページです。このページでは、いまは仮に、まとめてデザインルールと呼びます（[似た言葉の使い分け](#似た言葉の使い分け)）。一つずつ、単独で読めます。

どの管理手法を選び、どう組み合わせるかを探していた方には、「[プロジェクトの進め方をデザインする](method-design.html)」があります。

## 作り方の全体

<!--OPEN-->

方法を描いた図と、その図の作り方です。作り方の五つの手順は、ファサードのページで一つずつ読めます。

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="design-flow.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">プロジェクトデザインのフロー</span><span class="reader-linkcard__sub">構想・設計・実行の流れを描いた図。このサイトでは、これが、作り方を問われている方法です。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/design-flow.html</span></span>
</a>
<a class="reader-linkcard glow-link" href="asis-tobe-loops.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">デザインフローの作り方</span><span class="reader-linkcard__sub">上の図そのものを、どうやって作り、どう作り直すか。囲む、つなぐ、名付ける、をくり返します。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/asis-tobe-loops.html</span></span>
</a>
<a class="reader-linkcard glow-link" href="project-pattern-facade.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">プロジェクトのデザインパターン：ファサード</span><span class="reader-linkcard__sub">何が大事かがまだ見えていないとき、丸で囲み、線で結び、名前を付けて、入口になる言葉を見つけます。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/project-pattern-facade.html</span></span>
</a>
</div>

## 囲む — それは何か

<!--OPEN-->

作り方の図の、丸で囲む所で使います。囲んだものが何なのかを、確かめるための見方です。

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="blind-men-elephant.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">群盲象を評すとは</span><span class="reader-linkcard__sub">違う答えが並んだとき、同じ一つのものの、別々の所に触れているのかを確かめます。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/blind-men-elephant.html</span></span>
</a>
<a class="reader-linkcard glow-link" href="three-axes.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">三つの軸で照らすとは</span><span class="reader-linkcard__sub">一つの言葉では指しきれないものを、互いに遠い三つの見方から指します。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/three-axes.html</span></span>
</a>
</div>

## つなぐ — どう関わるか

<!--OPEN-->

作り方の図の、線でつなぐ所で使います。二つのものがどこで重なるかを見て、そのままではつながらないときは、あいだに対応を置きます。

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="structural-similarity.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">構造類似とは</span><span class="reader-linkcard__sub">別々のものが似て見えるとき、どこが重なっていて、どこまでは言っていないのかを分けます。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/structural-similarity.html</span></span>
</a>
<a class="reader-linkcard glow-link" href="project-pattern-adapter.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">プロジェクトのデザインパターン：アダプター</span><span class="reader-linkcard__sub">言葉や見方の違う二つを、どちらも書き換えずに、あいだに対応の表を置いてつなぎます。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/project-pattern-adapter.html</span></span>
</a>
</div>

## 二つを助ける、外の手法

<!--OPEN-->

囲むときにも、つなぐときにも使える、ほかの分野の手法です。

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="design-patterns.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">デザインパターンとは</span><span class="reader-linkcard__sub">くり返し出会う設計の問題と、その解き方の組に、名前を付けたものです。ファサードとアダプターの、もとの説明があります。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/design-patterns.html</span></span>
</a>
<a class="reader-linkcard glow-link" href="uml.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">UML とは</span><span class="reader-linkcard__sub">何を一つの箱にし、線にどんな関係を書くかを、決まった記号で描く言語です。書いてみると、あいまいな所が見つかることがあります。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/uml.html</span></span>
</a>
<a class="reader-linkcard glow-link" href="ldd-input.html#ldd-thinking">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">Love駆動開発：入力を整える：思考の類型と、デザインルール</span><span class="reader-linkcard__sub">ボールドウィンとクラークのデザインルール。部分を別々に設計しても、つなげると一つに働くように、前もって決めておくことです。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/ldd-input.html#ldd-thinking</span></span>
</a>
</div>

## やってみた記録

<!--OPEN-->

- [一筆書き的に42日間書いたものを、オブジェクト指向っぽく繋いでみた](https://uminomae.github.io/project-design-theory/blog/posts/2026-12-24-one-stroke-42days.html)（ブログの記事）：pjdhiro が、書きためた概念をつないでいったときの話です。つなげた所と、つまずいた所が書かれています。
- [AI 協働 42 日の記録：「プロジェクトをデザインする方法」をデザインする](../ai-collab/ai-42days-1.html)（記録）：作るものと作り方を並べて直していくうちに、何がどの順に形になったかを、時期を追って見ます。
- [このサイトで、デザインパターンはどこでどのように使われているか](site-design-patterns.html)（読み替え・工事中）：このサイトの作りを、デザインパターンの名前で読みます。

## 似た言葉の使い分け

<!--OPEN-->

デザインルール、デザインパターン、デザイン理論は、似て見えて、もとの分野では指すものが違います。もとの意味と、このサイトでの受け取り方を並べます。

<div class="tablefit ks-stack"><table><thead><tr><th>言葉</th><th>もとの意味</th><th>このサイトでの受け取り方</th></tr></thead><tbody><tr><td><a href="ldd-input.html#ldd-thinking">デザインルール</a></td><td>部分を別々に設計しても、つなげると一つに働くように、前もって決めておくこと（ボールドウィンとクラーク、2000）</td><td>ここに集めたものを、いまは仮に、まとめてこう呼んでいます。もとの意味より広い使い方です</td></tr><tr><td><a href="design-patterns.html">デザインパターン</a></td><td>くり返し出会う設計の問題と、その解き方の組に、名前を付けたもの</td><td>ファサードとアダプターの二つです。プロジェクトの進め方に読み替えて使います</td></tr><tr><td>デザイン論とデザイン方法論</td><td>デザインを説明するのがデザイン論、デザインの手法を提案するのがデザイン方法論（<a href="https://www.jstage.jst.go.jp/article/jcss/17/3/17_3_389/_article/-char/ja">田浦と永井、2010</a>、389 頁）</td><td>この目次は、方法論の側に近い所です。説明する側は「<a href="susumekata.html">プロジェクトデザイン概論</a>」に置いています</td></tr><tr><td>デザイン理論（デザインセオリー）</td><td>ものを作るための知識が、まとまりをもって整ったもの。形と働きの原則、方法、なぜ効くかの裏付けを含む（<a href="https://researchportalplus.anu.edu.au/en/publications/positioning-and-presenting-design-science-research-for-maximum-im/">グレガーとヘブナー、2013</a>、付録 A3 頁）</td><td>ここに並ぶ一つ一つは、まだ裏付けまでそろっていません。理論とは呼んでいません</td></tr><tr><td>デザインの知識（デザインナレッジ）</td><td>言葉・モデル・方法・実際に作られたもの・デザイン理論を、どれも含む（同じ論文の同じ頁）</td><td>「囲む」は言葉、「つなぐ」はモデル、作り方の手順は方法、「やってみた記録」は実際に作られたものに、それぞれ近く見えます</td></tr></tbody></table></div>

グレガーとヘブナーは、情報システムの研究の話として書いています。二人は、知識が育つ途中の段階も認めていて、言葉・方法・モデル・原則・規則を「育ちかけのデザイン理論」と呼びました（342 頁の表 1）。プロジェクトデザインに当てはめたのは、Claude の読みです。

出典：Gregor & Hevner (2013) "[Positioning and Presenting Design Science Research for Maximum Impact](https://researchportalplus.anu.edu.au/en/publications/positioning-and-presenting-design-science-research-for-maximum-im/)", *MIS Quarterly* 37(2), 337–355（本文照合済。342 頁の表 1 と付録 A）／田浦俊春・永井由佳里 (2010)「[デザイン学の課題と研究方法 — 未来・理想・構成の視点から](https://www.jstage.jst.go.jp/article/jcss/17/3/17_3_389/_article/-char/ja)」『認知科学』17(3), 389–402（本文照合済。389 頁）。デザインルールとデザインパターンの出典は、それぞれのリンク先にあります。

## このページについて

このページは、pjdhiro の依頼で、Claude が書きました（2026-12-25）。範囲をプロジェクトデザインの方法のデザインとすること、デザインルールという呼び名、三段目に当たるものを集めることは、pjdhiro が決めました。章を作り方の図に沿って分けることも、pjdhiro が選びました。どのページをどの章に置くかと、一行の説明は、Claude の案です。ボールドウィンとクラークの言うデザインルールは、集めたものの一つで、このページの呼び名より狭い意味です。文責は Claude です。
