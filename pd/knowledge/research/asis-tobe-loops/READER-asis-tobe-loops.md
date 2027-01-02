# プロジェクトデザインフローの作り方

<!-- 随時更新中（2026-12-26。はじめは工事中・2026-12-24・2026-12-25 に組み直し）。reader/asis-tobe-loops.html に組み立てる（URL は初稿のまま）。種類は自作ライブラリ。三段のループ図は、何のページかを示す図なので、問いより先に置く（図の正本は pd/src/content/design-levels.svg。目次 design-rules にも同じ図を置く）。進む順の図は、その補足で、As-Is/To-Be 分析のやり方ではない。例（このサイトが扱う三種類のデザイン。1＝AI 協働のデザイン、2＝HOME のデザインフロー、その中の 2.1＝作り方はそのままで、デザインフローを使ってデザインフローを直すこと、3＝デザインフローの作り方であるファサード）と、段への割り当ては pjdhiro が決めた。ギャップとずれの分け方は Claude の案。 -->

<div class="reader-lead glow-card" id="atl-gist"><span class="reader-lead__label">ざっくりいうと</span>
<p>このページは、pjdhiro の見方をもとに Claude が書き、プロジェクトデザインのフローをどうやって作り、どう作り直すかを、図で解説しています。</p>
<p>問い：デザインフローは、どうやって作るのでしょうか。</p>
<p>今のところの答え：重要なことを一つずつ指し示し、関係を線でつなぎ、その線に名前を付けることを、くり返して作ります。</p>
<p>骨格：何のページかを三段の図で見てから、三段の見分け方、作り方の流れ、できるための条件、実例へ進みます。</p>
</div>

<p class="reader-summary__title">概要</p>

このページは、プロジェクトデザインフローの作り方を扱います。ここから先は、短く「デザインフローの作り方」と呼びます。このサイトの三種類のデザインのうち、いちばん上の 3（デザインフローの作り方）に当たります。

<figure class="glow-card reader-figure" id="atl-loop"><p class="fig-title"><b>このページが扱うのは、三段の 3（デザインフローの作り方）</b> <a class="info-i" href="#atl-loop-reading" aria-label="このループ図の読み方について"></a></p><!--design-flow:levels--><svg class="fig-compact" viewBox="0 -39 340 727" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="三段のループ図。3 の段に「このページ」の印が付く。デザインと現実のずれが増えると、ずれに気づくことが増える。気づくと、1 デザインの直し、2 デザイン方法の見直し、3 見直し方の見直しが、それぞれ増える。3 を見直すと 2 が増え、2 を見直すと 1 が増え、1 で直すとずれが減る。2 を見直すと、ずれに気づくことも増える。三段は、このサイトが扱う三種類のデザインに当たる。1 は AI 協働のデザイン（アジャイル・AI・GitHub・静的サイトジェネレーター）。2 はプロジェクトデザインフローという、構想・設計・デザインのやり方・手順で、その中に 2.1 があり、作り方はそのままで、デザインフローを使ってデザインフローを直し、またデザインフローへ戻る。3 はデザインフローの作り方で、何を指し示し、どうつなぐか。これが変わると、デザインフローが変わる。ここではファサードと呼ぶ。同じ形が、さらに上へ続く。"><defs><marker id="atl-l-ink" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="11" markerHeight="11" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0L10 5L0 10z" fill="var(--ink)"/></marker><marker id="atl-l-navy" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="11" markerHeight="11" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0L10 5L0 10z" fill="var(--navy)"/></marker><marker id="atl-l-plum" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="11" markerHeight="11" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0L10 5L0 10z" fill="color-mix(in srgb, var(--navy) 50%, var(--coral))"/></marker><marker id="atl-l-coral" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="11" markerHeight="11" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0L10 5L0 10z" fill="var(--coral)"/></marker><marker id="atl-l-gold" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="11" markerHeight="11" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0L10 5L0 10z" fill="var(--gold)"/></marker></defs><text x="43" y="-23" font-size="13" fill="var(--mid)">同じ形が、さらに上へ続く</text><path d="M24 -1V-31" stroke="var(--mid)" stroke-width="2.4" stroke-linecap="round" stroke-dasharray="0 7"/><rect x="1" y="5" width="232" height="123" rx="8" fill="color-mix(in srgb, var(--coral) 8%, var(--white))" stroke="var(--coral)" stroke-width="1.6"/><circle cx="24" cy="26" r="11" fill="var(--coral)"/><text x="24" y="31" text-anchor="middle" font-size="14" font-weight="500" fill="var(--white)">3</text><text x="43" y="32" font-size="16" font-weight="500" fill="var(--coral)">見直し方の見直し</text><text x="13" y="56" font-size="13" font-weight="500" fill="var(--ink)">デザインフローの作り方</text><rect x="153" y="-8" width="78" height="23" rx="11.5" fill="var(--coral)"/><text x="192" y="8" text-anchor="middle" font-size="13" font-weight="500" fill="var(--white)">このページ</text><text x="13" y="75" font-size="13" fill="var(--ink)">何を指し示し、どうつなぐか。</text><text x="13" y="94" font-size="13" fill="var(--ink)">これが変わると、デザインフローも</text><text x="13" y="113" font-size="13" fill="var(--ink)">変わる（ここではファサード）</text><path d="M24 131V181" fill="none" stroke="var(--ink)" stroke-width="2" marker-end="url(#atl-l-ink)"/><path d="M16 150h16M16 155h16" stroke="var(--ink)" stroke-width="2"/><text x="43" y="160" font-size="13" fill="var(--ink)">＋ 方法の見直しが増える</text><rect x="1" y="184" width="232" height="157" rx="8" fill="color-mix(in srgb, color-mix(in srgb, var(--navy) 50%, var(--coral)) 8%, var(--white))" stroke="color-mix(in srgb, var(--navy) 50%, var(--coral))" stroke-width="1.6"/><circle cx="24" cy="205" r="11" fill="color-mix(in srgb, var(--navy) 50%, var(--coral))"/><text x="24" y="210" text-anchor="middle" font-size="14" font-weight="500" fill="var(--white)">2</text><text x="43" y="211" font-size="16" font-weight="500" fill="color-mix(in srgb, var(--navy) 50%, var(--coral))">デザイン方法の見直し</text><text x="13" y="235" font-size="13" font-weight="500" fill="var(--ink)">プロジェクトデザインフロー</text><text x="13" y="254" font-size="13" fill="var(--ink)">構想・設計・デザインのやり方</text><path d="M100 261V278" fill="none" stroke="color-mix(in srgb, var(--navy) 50%, var(--coral))" stroke-width="2" marker-end="url(#atl-l-plum)"/><rect x="13" y="281" width="172" height="50" rx="6" fill="var(--white)" stroke="color-mix(in srgb, var(--navy) 50%, var(--coral))" stroke-width="1.4"/><text x="21" y="302" font-size="14" font-weight="500" fill="color-mix(in srgb, var(--navy) 50%, var(--coral))">2.1</text><text x="47" y="302" font-size="13" fill="var(--ink)">作り方はそのまま</text><text x="22" y="321" font-size="13" fill="var(--ink)">フローで、フローを直す</text><path d="M187 306H192Q200 306 200 298V262" fill="none" stroke="color-mix(in srgb, var(--navy) 50%, var(--coral))" stroke-width="2" marker-end="url(#atl-l-plum)"/><path d="M24 344V394" fill="none" stroke="var(--ink)" stroke-width="2" marker-end="url(#atl-l-ink)"/><path d="M16 363h16M16 368h16" stroke="var(--ink)" stroke-width="2"/><text x="43" y="373" font-size="13" fill="var(--ink)">＋ デザインの直しが増える</text><rect x="1" y="397" width="232" height="103" rx="8" fill="color-mix(in srgb, var(--navy) 8%, var(--white))" stroke="var(--navy)" stroke-width="1.6"/><circle cx="24" cy="418" r="11" fill="var(--navy)"/><text x="24" y="423" text-anchor="middle" font-size="14" font-weight="500" fill="var(--white)">1</text><text x="43" y="424" font-size="16" font-weight="500" fill="var(--navy)">デザインの直し</text><text x="13" y="448" font-size="13" font-weight="500" fill="var(--ink)">AI 協働のデザイン</text><text x="13" y="467" font-size="13" fill="var(--ink)">アジャイル・AI・GitHub・</text><text x="13" y="486" font-size="13" fill="var(--ink)">静的サイトジェネレーター</text><path d="M24 503V553" fill="none" stroke="var(--ink)" stroke-width="2" marker-end="url(#atl-l-ink)"/><text x="43" y="532" font-size="13" fill="var(--ink)">− ずれが減る</text><rect x="1" y="556" width="140" height="58" rx="8" fill="color-mix(in srgb, var(--ink) 8%, var(--white))" stroke="var(--ink)" stroke-width="1.6"/><text x="71" y="581" font-size="15" font-weight="500" text-anchor="middle" fill="var(--ink)">デザインと</text><text x="71" y="601" font-size="15" font-weight="500" text-anchor="middle" fill="var(--ink)">現実のずれ</text><rect x="196" y="556" width="143" height="58" rx="8" fill="color-mix(in srgb, var(--gold) 8%, var(--white))" stroke="var(--gold)" stroke-width="1.6"/><text x="267" y="590" font-size="16" font-weight="500" text-anchor="middle" fill="var(--gold)">ずれに気づく</text><path d="M144 585H193" fill="none" stroke="var(--ink)" stroke-width="2" marker-end="url(#atl-l-ink)"/><text x="167" y="576" font-size="15" font-weight="500" text-anchor="middle" fill="var(--ink)">＋</text><path d="M254 553V447Q254 439 246 439H236" fill="none" stroke="var(--navy)" stroke-width="2.2" marker-end="url(#atl-l-navy)"/><path d="M298 553V210Q298 202 290 202H236" fill="none" stroke="color-mix(in srgb, var(--navy) 50%, var(--coral))" stroke-width="2.2" marker-end="url(#atl-l-plum)"/><path d="M320 553V45Q320 37 312 37H236" fill="none" stroke="var(--coral)" stroke-width="2.2" marker-end="url(#atl-l-coral)"/><path d="M236 230H268Q276 230 276 238V553" fill="none" stroke="var(--gold)" stroke-width="2.2" stroke-dasharray="6 4" marker-end="url(#atl-l-gold)"/><circle cx="254" cy="506" r="11" fill="var(--white)" stroke="var(--navy)" stroke-width="1.4"/><text x="254" y="510.5" font-size="12" font-weight="500" text-anchor="middle" fill="var(--navy)">B1</text><circle cx="298" cy="443" r="11" fill="var(--white)" stroke="color-mix(in srgb, var(--navy) 50%, var(--coral))" stroke-width="1.4"/><text x="298" y="447.5" font-size="12" font-weight="500" text-anchor="middle" fill="color-mix(in srgb, var(--navy) 50%, var(--coral))">B2</text><circle cx="320" cy="343" r="11" fill="var(--white)" stroke="var(--coral)" stroke-width="1.4"/><text x="320" y="347.5" font-size="12" font-weight="500" text-anchor="middle" fill="var(--coral)">B3</text><circle cx="276" cy="383" r="11" fill="var(--white)" stroke="var(--gold)" stroke-width="1.4"/><text x="276" y="387.5" font-size="12" font-weight="500" text-anchor="middle" fill="var(--gold)">R</text><text x="244" y="535" font-size="13" text-anchor="end" fill="var(--ink)">気づくと ＋</text><text x="1" y="642" font-size="13" fill="var(--ink)">B1〜B3：回ると、ずれが減るループ</text><text x="1" y="664" font-size="13" fill="var(--ink)">R：見直すほど気づき、気づくほど見直すループ</text></svg><!--/design-flow:levels--></figure>

<details id="atl-loop-reading" data-peek hidden><summary>このループ図の読み方</summary>

- 「このページ」の印は、このページが扱う段です。
- 矢印の横の ＋ は、元が増えると先も増えること、− は、元が増えると先は減ることを示します。二本線は、効くまでに時間がかかる所です。
- 左の矢印は、直しが進む順です。方法を見直しただけでは、ずれは減りません。そのあとでデザインを直して、減ります。
- 右の矢印は、ずれに気づいたあとの行き先です。直しても残ると、一つ上の段も見直します。気づいても、いつも直しが始まるとは限りません。
- 三段は、このサイトが扱う三種類のデザインです。1 は、[AI 協働](../ai-collab/shelf-ai-collab.html)という、計算機的な世界観のデザイン。2 は、プロジェクトデザインフローという、構想・設計・デザインのやり方・手順。3 は、そのデザインフローを創造する、デザインフローの作り方です。下の段に「それは、どうやるのか」と問うと、上の段が答えになります。「[デザインフロー](design-flow.html)」は、このサイトの HOME にある、プロジェクトデザインの流れの図です。
- 2（プロジェクトデザインフロー）の中の 2.1（フローで、フローを直す）は、上の段へ出ず、同じ段の中で回るので、入れ子にしました。たとえば、デザインフローの箱・矢印・言葉を直して、よくしていくことです。
- 「[ファサード](project-pattern-facade.html)」は、もとはソフトウェアの設計で使う名前です。このサイトでは、重要なことを一つずつ指し示し、関係を線で結び、線に名前を付け、くり返して、線が集まる所を手がかりに、しっくりくるものを上に置く作業を、こう呼びます。42 日間に書いたものをつないで整理した作業に、pjdhiro があとから付けた名前です（記事「[一筆書き的に42日間書いたものを、オブジェクト指向っぽく繋いでみた](https://uminomae.github.io/project-design-theory/blog/posts/2026-12-24-one-stroke-42days.html)」）。
- ＋ と − は、測って確かめたものではありません。2.1（フローで、フローを直す）の小さい輪は、増減でなく行き来を示すので、＋ と − を付けていません。

</details>

<p class="reader-lead"><span class="reader-lead__label">問い</span>このサイトの HOME には、プロジェクトデザインの流れを描いた「<a href="design-flow.html">デザインフロー</a>」の図があります。では、この図そのものは、どうやって作ったのでしょうか。作り方のほうを変えるとは、何を変えることなのでしょうか。</p>

<p class="reader-lead"><span class="reader-lead__label">今の答え</span>することは、概念定義（それは何か、何を持つか）と、関係記述（二つがどう関わるか）の二つにまとまります。二つをくり返すと、線が集まる所が見えてきます。それを手がかりに、しっくりくる一つを、ほかをまとめるものとして上に置きます。指し示せない所やつなげない所に当たったら、それが何か、分かる所まで戻ります。何を指し示し、どうつなぐかを変えると、できるデザインフローが変わります。</p>

## 三段の見分け方

<!--OPEN-->

冒頭の図の三段は、ずれに気づいたときに、どこを直すかの違いです。2.1 は、2（プロジェクトデザインフロー）の中で、今の作り方のまま、フローを直すことです。2.1 と 3 は、作り方が変わるかどうかで見分けます。

<div class="tablefit ks-stack">

| 段 | 作り方 | 直すもの |
|---|---|---|
| 2.1（フローで、フローを直す） | そのまま | デザインフローを使って、デザインフローを直す |
| 3（デザインフローの作り方） | 変わる | 何を指し示し、どうつなぐか。変わると、できるデザインフローも変わる |

</div>

3（デザインフローの作り方）がいちばんよく見えるのは、デザインフローがまだ無かった初回です。使って直せるデザインフローがまだ無いので、作り方だけで[創造](https://uminomae.github.io/project-design-theory/cs/)します。

直しても同じずれが残ることや、同じずれが前にもあったと気づくことが、上の段へ移る手がかりになります。前に何を直したかを、短く書き残しておくと気づきやすくなります。

### いつ、方法のほうを見直すか

<a id="atl-when"></a>方法を書いて渡しても、いつその方法を見直すかが書かれていなければ、渡された人は、合わない方法のまま進むかもしれません。そうなると、見抜ける人が、いつもその場にいなければなりません。pjdhiro は、ここは部下に任せるときも、AI に任せるときも、同じ課題だと見ています。<!--出どころ:発言 2026-12-26-->

「問題が起きたら見直す」とだけ渡しても、何が起きたら問題なのかに気づけなければ、見直しは始まりません。渡すのは、気づくための手がかりです。このページとほかのページに出てくるものを、書いて渡しやすい順に並べました。並べ方は Claude の案です。

<div class="tablefit cols-3 ks-stack">

| 手がかり | 見直す所 | 書いて渡せるか |
|---|---|---|
| 同じずれが、直してもまた出る | 直し方でなく、方法のほうを見る | 前の直しを記録してあれば、数えて気づける |
| つなぐ先の箱が、フローに無い（[実例](#実例現状を分析するの箱が抜けていた)） | フローに抜けている所が無いかを見る | つなごうとして止まった所を、書き出してもらえる |
| 指し示せない、つなげない（[できるための条件](#できるための条件)） | それが何かを、分かる所まで戻る | 止まったことは伝えられる。何が分かっていないかは、一緒に見ることになりやすい |
| しっくりこない、[違和感](decision-circle.html)が残る。何が合わないかは、まだ言えない | すぐには決めず、問いのまま持っておく | 気づき方と持ち方は書ける（「[意思決定のやり方](decision-guide.html)」の一つめと四つめの動き）。何にしっくりこないかは、人によって違う |

</div>

このサイトを AI と作る作業では、一つめを、誤りの数え方に移して決まりにしています。似た誤りを型ごとに数え、同じ型の再発が 3 回を超えたら、文を直すのでなく、確かめる仕組みか、作業の順番を直す案を出します。四つめは、いまは pjdhiro が判定しています。

書いて渡すのは、気づくための手がかりまでです。違和感をいつまで持っておき、いつ見直しに移るかは、状況によって変わり、正解はないと pjdhiro は見ています。<!--出どころ:発言 2026-12-26-->

見直しに移ったあとは、「[プロジェクトデザインのフロー](design-flow.html)」の輪が受け持ちます。環境へ出したものにフィードバックが返り、それを受けて設計を直し、現状の分析もやり直します。プロジェクトで問題を解いているときは、解決するまで、この輪を回します。

見直す時についてほかの論が書いてきたことは、「[意思決定の五つの論を、止め時の問いにつなぐ](decision-stopping.html)」に並べています。

### 補足：進む順に見ると

同じ三段を、今の姿（As-Is）からありたい姿（To-Be）へ進む途中に置くと、次のようになります。1（AI 協働のデザイン）・2（プロジェクトデザインフロー）・3（デザインフローの作り方）は、上のループ図と同じ段です。このページが役に立つのは、いちばん大きい 3（デザインフローの作り方）の輪で直すときです。

<figure class="glow-card reader-figure" id="atl-figure"><p class="fig-title"><b>ずれに気づいたら、小さい輪から直し、線に戻って進む</b> <a class="info-i" href="#atl-reading" aria-label="この図の読み方について"></a></p><!--design-flow:loops--><svg class="fig-wide" viewBox="0 0 660 470" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="左下の As-Is（今の姿）から、右上の To-Be（ありたい姿）へ、斜めに線が上がる。途中のどこかで、ずれに気づく。その点から三つの輪が出て、同じ点に戻る。1 の小さい輪はデザインの直しで、決めてあるやり方のまま直す。直しても同じずれが残ったら、2 の中の輪、デザイン方法の見直しへ移り、やり方・確かめ方を直す。それでもまだ残ったら、3 の大きい輪、見直し方の見直しへ移り、2 のやり方の、作り方を直す。輪は同じ形で、さらに続く。直ったら、線に戻って、また進む。To-Be のほうが動くこともあり、そのときは、気づいた点から、動いた To-Be へ向かう。"><defs><marker id="atl-w-ink" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="11" markerHeight="11" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0L10 5L0 10z" fill="var(--ink)"/></marker><marker id="atl-w-gold" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="12" markerHeight="12" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0L10 5L0 10z" fill="var(--gold)"/></marker><marker id="atl-w-navy" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="12" markerHeight="12" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0L10 5L0 10z" fill="var(--navy)"/></marker><marker id="atl-w-plum" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="12" markerHeight="12" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0L10 5L0 10z" fill="color-mix(in srgb, var(--navy) 50%, var(--coral))"/></marker><marker id="atl-w-coral" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="12" markerHeight="12" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0L10 5L0 10z" fill="var(--coral)"/></marker><marker id="atl-w-mid" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0L10 5L0 10z" fill="var(--mid)"/></marker></defs><g fill="none" stroke="var(--ink)" stroke-width="2"><path d="M40 342L161 281.5" marker-end="url(#atl-w-ink)"/><path d="M161 281.5L260 232"/><path d="M260 232L590 67" stroke-dasharray="6 5" marker-end="url(#atl-w-ink)"/></g><g fill="none" stroke="var(--coral)" stroke-width="2.6"><path d="M260 232A98 98 0 1 1 206.1 327.5" marker-end="url(#atl-w-coral)"/><path d="M206.1 327.5A98 98 0 0 1 260 232"/></g><g fill="none" stroke="color-mix(in srgb, var(--navy) 50%, var(--coral))" stroke-width="2.6"><path d="M260 232A66 66 0 1 1 223.7 296.3" marker-end="url(#atl-w-plum)"/><path d="M223.7 296.3A66 66 0 0 1 260 232"/></g><g fill="none" stroke="var(--navy)" stroke-width="2.6"><path d="M260 232A36 36 0 1 1 240.2 267.1" marker-end="url(#atl-w-navy)"/><path d="M240.2 267.1A36 36 0 0 1 260 232"/></g><g fill="none" stroke="var(--gold)"><path d="M260 232L368 56" stroke-width="2.4" marker-end="url(#atl-w-gold)"/><path d="M560 72Q500 44 456 46" stroke-width="2" stroke-dasharray="6 4" marker-end="url(#atl-w-gold)"/></g><circle cx="40" cy="342" r="5" fill="var(--ink)"/><circle cx="260" cy="232" r="8" fill="var(--gold)"/><rect x="424" y="226" width="232" height="54" rx="8" fill="color-mix(in srgb, var(--navy) 8%, var(--white))" stroke="var(--navy)" stroke-width="1.6"/><text x="466" y="248.0" font-size="15" font-weight="500" fill="var(--navy)">デザインの直し</text><text x="466" y="268.0" font-size="13" fill="var(--mid)">決めてあるやり方のまま直す</text><path d="M446 284V305" stroke="var(--mid)" stroke-width="1.6" marker-end="url(#atl-w-mid)"/><text x="466" y="299.0" font-size="13" fill="var(--ink)">直しても、同じずれが残ったら</text><rect x="424" y="308" width="232" height="54" rx="8" fill="color-mix(in srgb, color-mix(in srgb, var(--navy) 50%, var(--coral)) 8%, var(--white))" stroke="color-mix(in srgb, var(--navy) 50%, var(--coral))" stroke-width="1.6"/><text x="466" y="330.0" font-size="15" font-weight="500" fill="color-mix(in srgb, var(--navy) 50%, var(--coral))">デザイン方法の見直し</text><text x="466" y="350.0" font-size="13" fill="var(--mid)">やり方・確かめ方を直す</text><path d="M446 366V387" stroke="var(--mid)" stroke-width="1.6" marker-end="url(#atl-w-mid)"/><text x="466" y="381.0" font-size="13" fill="var(--ink)">それでも、まだ残ったら</text><rect x="424" y="390" width="232" height="54" rx="8" fill="color-mix(in srgb, var(--coral) 8%, var(--white))" stroke="var(--coral)" stroke-width="1.6"/><text x="466" y="412.0" font-size="15" font-weight="500" fill="var(--coral)">見直し方の見直し</text><text x="466" y="432.0" font-size="13" fill="var(--mid)">2 のやり方の、作り方を直す</text><path d="M446 449V467" stroke="var(--mid)" stroke-width="2.4" stroke-linecap="round" stroke-dasharray="0 7"/><text x="466" y="463" font-size="13" fill="var(--mid)">同じ形で、さらに続く</text><circle cx="347.7" cy="407.3" r="11" fill="var(--coral)"/><text x="347.7" y="412.3" text-anchor="middle" font-size="14" font-weight="500" fill="var(--white)">3</text><circle cx="319" cy="350.1" r="11" fill="color-mix(in srgb, var(--navy) 50%, var(--coral))"/><text x="319" y="355.1" text-anchor="middle" font-size="14" font-weight="500" fill="var(--white)">2</text><circle cx="292.2" cy="296.4" r="11" fill="var(--navy)"/><text x="292.2" y="301.4" text-anchor="middle" font-size="14" font-weight="500" fill="var(--white)">1</text><circle cx="446" cy="253" r="11" fill="var(--navy)"/><text x="446" y="258" text-anchor="middle" font-size="14" font-weight="500" fill="var(--white)">1</text><circle cx="446" cy="335" r="11" fill="color-mix(in srgb, var(--navy) 50%, var(--coral))"/><text x="446" y="340" text-anchor="middle" font-size="14" font-weight="500" fill="var(--white)">2</text><circle cx="446" cy="417" r="11" fill="var(--coral)"/><text x="446" y="422" text-anchor="middle" font-size="14" font-weight="500" fill="var(--white)">3</text><text x="22" y="368" font-size="15" font-weight="500" fill="var(--ink)">As-Is</text><text x="22" y="386" font-size="13" fill="var(--mid)">今の姿</text><text x="650" y="32" font-size="15" font-weight="500" text-anchor="end" fill="var(--ink)">To-Be</text><text x="650" y="50" font-size="13" text-anchor="end" fill="var(--mid)">ありたい姿</text><text x="112" y="274" font-size="14" font-weight="500" text-anchor="end" fill="var(--ink)">進む</text><text x="246" y="185" font-size="13" text-anchor="end" fill="var(--mid)">途中のどこかで</text><text x="246" y="204" font-size="15" font-weight="500" text-anchor="end" fill="var(--gold)">ずれに気づく</text><text x="372" y="26" font-size="15" font-weight="500" text-anchor="middle" fill="var(--gold)">動いた To-Be</text><text x="372" y="44" font-size="13" text-anchor="middle" fill="var(--mid)">行き先が動くこともある</text><text x="378" y="200" font-size="14" font-weight="500" fill="var(--ink)">直ったら、線に戻って、また進む</text></svg><svg class="fig-narrow" viewBox="0 0 300 592" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="左下の As-Is（今の姿）から、右上の To-Be（ありたい姿）へ、斜めに線が上がる。途中のどこかで、ずれに気づく。その点から三つの輪が出て、同じ点に戻る。1 の小さい輪はデザインの直しで、決めてあるやり方のまま直す。直しても同じずれが残ったら、2 の中の輪、デザイン方法の見直しへ移り、やり方・確かめ方を直す。それでもまだ残ったら、3 の大きい輪、見直し方の見直しへ移り、2 のやり方の、作り方を直す。輪は同じ形で、さらに続く。直ったら、線に戻って、また進む。To-Be のほうが動くこともあり、そのときは、気づいた点から、動いた To-Be へ向かう。"><defs><marker id="atl-n-ink" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="11" markerHeight="11" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0L10 5L0 10z" fill="var(--ink)"/></marker><marker id="atl-n-gold" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="12" markerHeight="12" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0L10 5L0 10z" fill="var(--gold)"/></marker><marker id="atl-n-navy" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="12" markerHeight="12" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0L10 5L0 10z" fill="var(--navy)"/></marker><marker id="atl-n-plum" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="12" markerHeight="12" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0L10 5L0 10z" fill="color-mix(in srgb, var(--navy) 50%, var(--coral))"/></marker><marker id="atl-n-coral" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="12" markerHeight="12" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0L10 5L0 10z" fill="var(--coral)"/></marker><marker id="atl-n-mid" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0L10 5L0 10z" fill="var(--mid)"/></marker></defs><g fill="none" stroke="var(--ink)" stroke-width="2"><path d="M20 254L69.1 220.3" marker-end="url(#atl-n-ink)"/><path d="M69.1 220.3L109.3 192.8"/><path d="M109.3 192.8L268 84" stroke-dasharray="6 5" marker-end="url(#atl-n-ink)"/></g><g fill="none" stroke="var(--coral)" stroke-width="2.6"><path d="M109.3 192.8A74 74 0 1 1 78.9 269.8" marker-end="url(#atl-n-coral)"/><path d="M78.9 269.8A74 74 0 0 1 109.3 192.8"/></g><g fill="none" stroke="color-mix(in srgb, var(--navy) 50%, var(--coral))" stroke-width="2.6"><path d="M109.3 192.8A50 50 0 1 1 88.7 244.8" marker-end="url(#atl-n-plum)"/><path d="M88.7 244.8A50 50 0 0 1 109.3 192.8"/></g><g fill="none" stroke="var(--navy)" stroke-width="2.6"><path d="M109.3 192.8A28 28 0 1 1 97.8 221.9" marker-end="url(#atl-n-navy)"/><path d="M97.8 221.9A28 28 0 0 1 109.3 192.8"/></g><g fill="none" stroke="var(--gold)"><path d="M109.3 192.8L150 52" stroke-width="2.4" marker-end="url(#atl-n-gold)"/><path d="M250 86Q215 66 176 54" stroke-width="2" stroke-dasharray="6 4" marker-end="url(#atl-n-gold)"/></g><circle cx="20" cy="254" r="5" fill="var(--ink)"/><circle cx="109.3" cy="192.8" r="8" fill="var(--gold)"/><rect x="1" y="346" width="298" height="54" rx="8" fill="color-mix(in srgb, var(--navy) 8%, var(--white))" stroke="var(--navy)" stroke-width="1.6"/><text x="43" y="368.0" font-size="15" font-weight="500" fill="var(--navy)">デザインの直し</text><text x="43" y="388.0" font-size="13" fill="var(--mid)">決めてあるやり方のまま直す</text><path d="M23 404V425" stroke="var(--mid)" stroke-width="1.6" marker-end="url(#atl-n-mid)"/><text x="43" y="419.0" font-size="13" fill="var(--ink)">直しても、同じずれが残ったら</text><rect x="1" y="428" width="298" height="54" rx="8" fill="color-mix(in srgb, color-mix(in srgb, var(--navy) 50%, var(--coral)) 8%, var(--white))" stroke="color-mix(in srgb, var(--navy) 50%, var(--coral))" stroke-width="1.6"/><text x="43" y="450.0" font-size="15" font-weight="500" fill="color-mix(in srgb, var(--navy) 50%, var(--coral))">デザイン方法の見直し</text><text x="43" y="470.0" font-size="13" fill="var(--mid)">やり方・確かめ方を直す</text><path d="M23 486V507" stroke="var(--mid)" stroke-width="1.6" marker-end="url(#atl-n-mid)"/><text x="43" y="501.0" font-size="13" fill="var(--ink)">それでも、まだ残ったら</text><rect x="1" y="510" width="298" height="54" rx="8" fill="color-mix(in srgb, var(--coral) 8%, var(--white))" stroke="var(--coral)" stroke-width="1.6"/><text x="43" y="532.0" font-size="15" font-weight="500" fill="var(--coral)">見直し方の見直し</text><text x="43" y="552.0" font-size="13" fill="var(--mid)">2 のやり方の、作り方を直す</text><path d="M23 569V587" stroke="var(--mid)" stroke-width="2.4" stroke-linecap="round" stroke-dasharray="0 7"/><text x="43" y="583" font-size="13" fill="var(--mid)">同じ形で、さらに続く</text><circle cx="193" cy="314.9" r="11" fill="var(--coral)"/><text x="193" y="319.9" text-anchor="middle" font-size="14" font-weight="500" fill="var(--white)">3</text><circle cx="165.8" cy="275.3" r="11" fill="color-mix(in srgb, var(--navy) 50%, var(--coral))"/><text x="165.8" y="280.3" text-anchor="middle" font-size="14" font-weight="500" fill="var(--white)">2</text><circle cx="140.9" cy="239" r="11" fill="var(--navy)"/><text x="140.9" y="244" text-anchor="middle" font-size="14" font-weight="500" fill="var(--white)">1</text><circle cx="23" cy="373" r="11" fill="var(--navy)"/><text x="23" y="378" text-anchor="middle" font-size="14" font-weight="500" fill="var(--white)">1</text><circle cx="23" cy="455" r="11" fill="color-mix(in srgb, var(--navy) 50%, var(--coral))"/><text x="23" y="460" text-anchor="middle" font-size="14" font-weight="500" fill="var(--white)">2</text><circle cx="23" cy="537" r="11" fill="var(--coral)"/><text x="23" y="542" text-anchor="middle" font-size="14" font-weight="500" fill="var(--white)">3</text><text x="4" y="280" font-size="15" font-weight="500" fill="var(--ink)">As-Is</text><text x="4" y="297" font-size="13" fill="var(--mid)">今の姿</text><text x="298" y="50" font-size="15" font-weight="500" text-anchor="end" fill="var(--ink)">To-Be</text><text x="298" y="67" font-size="13" text-anchor="end" fill="var(--mid)">ありたい姿</text><text x="48" y="216" font-size="14" font-weight="500" text-anchor="end" fill="var(--ink)">進む</text><text x="96" y="150" font-size="13" text-anchor="end" fill="var(--mid)">途中のどこかで</text><text x="96" y="168" font-size="15" font-weight="500" text-anchor="end" fill="var(--gold)">ずれに気づく</text><text x="128" y="20" font-size="15" font-weight="500" text-anchor="middle" fill="var(--gold)">動いた To-Be</text><text x="128" y="38" font-size="13" text-anchor="middle" fill="var(--mid)">行き先が動くこともある</text><text x="212" y="162" font-size="14" font-weight="500" fill="var(--ink)">直ったら、</text><text x="212" y="180" font-size="14" font-weight="500" fill="var(--ink)">線に戻って、</text><text x="212" y="198" font-size="14" font-weight="500" fill="var(--ink)">また進む</text></svg><!--/design-flow:loops--></figure>

<details id="atl-reading" data-peek hidden><summary>この図の読み方</summary>

- 斜めの線は、今の姿からありたい姿へ進む道です。進んだ所を実線、これから進む所を点線にしました。角度や長さは、測って決めたものではありません。
- 線の長さは、ギャップ（今の姿と、ありたい姿の差）に当たります。描いたときから見えています。途中の点は、ずれ（デザインしたことと、実際に起きたことの差）です。進み始めてから気づきます。まだ起きていなくても、起きそうだと気づくこともあります。二つの分け方は、Claude の案です。
- 輪の大きさは、見直す範囲の広さです。かかる時間や、効き目の大きさではありません。
- 三つの輪が、いつも全部回るわけではありません。小さい輪で済めば、そのまま先へ進みます。

</details>

## 作り方の流れ

<!--OPEN-->

3（デザインフローの作り方）は、「そのデザインフローは、どうやって作ったのか」という問いから立ちます。はじめに、全体の流れを図で見ます。この作り方には、まだ書けていないこともあります（「[まだ書けていないこと](#まだ書けていないこと)」）。

<figure class="glow-card reader-figure" id="atl-make"><p class="fig-title"><b><!--design-flow:make_title-->「プロジェクトデザインフロー」のデザインフロー<!--/design-flow:make_title--></b> <a class="info-i" href="#atl-make-reading" aria-label="この流れの図の読み方について"></a></p><div><!--design-flow:make--><div class="df-scroll" style="overflow-x:auto;max-width:100%;-webkit-overflow-scrolling:touch"><svg class="df-svg" viewBox="0 0 340 684" role="img" aria-labelledby="dfm-t dfm-d" style="display:block;width:100%;min-width:0px;max-width:26rem;margin:0 auto;height:auto"><title id="dfm-t">「プロジェクトデザインフロー」のデザインフロー</title><desc id="dfm-d">デザインフローの作り方の流れ。はじめに、それが何かを分かる。次に、ノイズを減らし、周囲との差を出して、コントラストを強める。言葉にするためである。そして、重要なことを一つずつ指し示して、それは何かを言い、関係を線でつなぐ。素直につながる場合と、あいだにアダプターを置き、翻訳・解釈してつなぐ場合がある。つないだら、線に関係の名前を付ける。名付けたら指し示す所へ戻り、くり返す。線が集まる所を手がかりに、しっくりくるものを、いったん上に置く。残りは、つなぐ所へ戻って、上のものにつなぐ。収まらないものがあれば、指し示す所へ戻る。残りがつながると、デザインフローができる。指し示せないときと、つなげないときは、それが何かを分かる所へ戻る。できたものがしっくりこないときは、持ち上げる所へ戻り、上に置くものを替える。</desc><style>.df-link:hover text,.df-link:focus text{text-decoration:underline}.df-link:focus{outline:none}.df-link:focus-visible text{text-decoration:underline;text-decoration-thickness:2px}</style><defs><marker id="dfm-ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0L10,5L0,10z" fill="var(--df-do, #c8402a)"/></marker><marker id="dfm-ah-ink" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="11" markerHeight="11" markerUnits="userSpaceOnUse" orient="auto"><path d="M0,0L10,5L0,10z" fill="var(--ink, #0f172a)"/></marker><marker id="dfm-ah-gold" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="11" markerHeight="11" markerUnits="userSpaceOnUse" orient="auto"><path d="M0,0L10,5L0,10z" fill="var(--gold, #8a7040)"/></marker><marker id="dfm-ah-coral" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="11" markerHeight="11" markerUnits="userSpaceOnUse" orient="auto"><path d="M0,0L10,5L0,10z" fill="var(--coral, #b04050)"/></marker></defs><rect x="34" y="1" width="196" height="54" rx="8" fill="color-mix(in srgb, var(--ink, #0f172a) 8%, var(--white, #fff))" stroke="var(--ink, #0f172a)" stroke-width="1.6"/><rect x="34" y="91" width="196" height="54" rx="8" fill="color-mix(in srgb, var(--coral, #b04050) 8%, var(--white, #fff))" stroke="var(--coral, #b04050)" stroke-width="1.6"/><rect x="34" y="181" width="196" height="54" rx="8" fill="color-mix(in srgb, var(--coral, #b04050) 8%, var(--white, #fff))" stroke="var(--coral, #b04050)" stroke-width="1.6"/><rect x="34" y="271" width="196" height="54" rx="8" fill="color-mix(in srgb, var(--coral, #b04050) 8%, var(--white, #fff))" stroke="var(--coral, #b04050)" stroke-width="1.6"/><rect x="140" y="359" width="156" height="54" rx="8" fill="color-mix(in srgb, var(--coral, #b04050) 8%, var(--white, #fff))" stroke="var(--coral, #b04050)" stroke-width="1.6"/><rect x="34" y="447" width="196" height="54" rx="8" fill="color-mix(in srgb, var(--coral, #b04050) 8%, var(--white, #fff))" stroke="var(--coral, #b04050)" stroke-width="1.6"/><rect x="34" y="537" width="196" height="54" rx="8" fill="color-mix(in srgb, var(--coral, #b04050) 8%, var(--white, #fff))" stroke="var(--coral, #b04050)" stroke-width="1.6"/><rect x="34" y="627" width="196" height="54" rx="8" fill="color-mix(in srgb, color-mix(in srgb, var(--navy, #2e3a6e) 50%, var(--coral, #b04050)) 8%, var(--white, #fff))" stroke="color-mix(in srgb, var(--navy, #2e3a6e) 50%, var(--coral, #b04050))" stroke-width="1.6"/><path d="M132 58V88" fill="none" stroke="var(--ink, #0f172a)" stroke-width="2.2" marker-end="url(#dfm-ah-ink)"/><path d="M132 148V178" fill="none" stroke="var(--ink, #0f172a)" stroke-width="2.2" marker-end="url(#dfm-ah-ink)"/><path d="M132 238V268" fill="none" stroke="var(--ink, #0f172a)" stroke-width="2.2" marker-end="url(#dfm-ah-ink)"/><path d="M132 504V534" fill="none" stroke="var(--ink, #0f172a)" stroke-width="2.2" marker-end="url(#dfm-ah-ink)"/><path d="M132 594V624" fill="none" stroke="var(--ink, #0f172a)" stroke-width="2.2" marker-end="url(#dfm-ah-ink)"/><path d="M68 328V444" fill="none" stroke="var(--ink, #0f172a)" stroke-width="2.2" marker-end="url(#dfm-ah-ink)"/><path d="M200 328V356" fill="none" stroke="var(--ink, #0f172a)" stroke-width="2.2" marker-end="url(#dfm-ah-ink)"/><path d="M200 416V444" fill="none" stroke="var(--ink, #0f172a)" stroke-width="2.2" marker-end="url(#dfm-ah-ink)"/><path d="M233 208H240Q248 208 248 200V44Q248 36 240 36H233" fill="none" stroke="var(--gold, #8a7040)" stroke-width="2.2" stroke-dasharray="6 4" marker-end="url(#dfm-ah-gold)"/><path d="M233 286H322Q330 286 330 278V26Q330 18 322 18H233" fill="none" stroke="var(--gold, #8a7040)" stroke-width="2.2" stroke-dasharray="6 4" marker-end="url(#dfm-ah-gold)"/><path d="M31 474H28Q20 474 20 466V224Q20 216 28 216H31" fill="none" stroke="var(--coral, #b04050)" stroke-width="2.2" marker-end="url(#dfm-ah-coral)"/><path d="M233 556H308Q316 556 316 548V320Q316 312 308 312H233" fill="none" stroke="var(--coral, #b04050)" stroke-width="2.2" marker-end="url(#dfm-ah-coral)"/><path d="M31 564H14Q6 564 6 556V208Q6 200 14 200H31" fill="none" stroke="var(--gold, #8a7040)" stroke-width="2.2" stroke-dasharray="6 4" marker-end="url(#dfm-ah-gold)"/><path d="M233 654H240Q248 654 248 646V588Q248 580 240 580H233" fill="none" stroke="var(--gold, #8a7040)" stroke-width="2.2" stroke-dasharray="6 4" marker-end="url(#dfm-ah-gold)"/><text x="46" y="24" font-size="16" font-weight="500" fill="var(--ink, #0f172a)">それが何かを分かる</text><text x="46" y="44" font-size="13" fill="currentColor">哲学・心理学などのページ</text><text x="46" y="114" font-size="16" font-weight="500" fill="var(--coral, #b04050)">コントラストを強める</text><text x="46" y="134" font-size="13" fill="currentColor">ノイズを減らし、差を出す</text><text x="46" y="204" font-size="16" font-weight="500" fill="var(--coral, #b04050)">指し示す</text><text x="46" y="224" font-size="13" fill="currentColor">それは何かを、一つずつ言う</text><text x="46" y="294" font-size="16" font-weight="500" fill="var(--coral, #b04050)">つなぐ</text><text x="46" y="314" font-size="13" fill="currentColor">関係を、線で結ぶ</text><text x="152" y="382" font-size="16" font-weight="500" fill="var(--coral, #b04050)">アダプター</text><text x="152" y="402" font-size="13" fill="currentColor">翻訳・解釈してつなぐ</text><text x="46" y="470" font-size="16" font-weight="500" fill="var(--coral, #b04050)">名付ける</text><text x="46" y="490" font-size="13" fill="currentColor">線に、関係の名前を付ける</text><text x="46" y="560" font-size="16" font-weight="500" fill="var(--coral, #b04050)">持ち上げる</text><text x="46" y="580" font-size="13" fill="currentColor">しっくりくるものを上に置く</text><text x="46" y="650" font-size="16" font-weight="500" fill="color-mix(in srgb, var(--navy, #2e3a6e) 50%, var(--coral, #b04050))">デザインフロー</text><text x="46" y="670" font-size="13" fill="currentColor">構想・設計などのやり方</text><text x="256" y="114" font-size="13" fill="currentColor"><tspan x="256">指し</tspan><tspan x="256" dy="16.25">示せない</tspan></text><text x="246" y="278" font-size="13" fill="currentColor">つなげない</text><text x="27" y="352" font-size="13" fill="currentColor"><tspan x="27">くり</tspan><tspan x="27" dy="16.25">返す</tspan></text><text x="75" y="388" font-size="13" fill="currentColor"><tspan x="75">素直に</tspan><tspan x="75" dy="16.25">つながる</tspan></text><text x="244" y="470" font-size="13" fill="currentColor"><tspan x="244">残りを、</tspan><tspan x="244" dy="16.25">上のものに</tspan><tspan x="244" dy="16.25">つなぐ</tspan></text><text x="14" y="524" font-size="13" fill="currentColor">収まらない</text><text x="256" y="614" font-size="13" fill="currentColor"><tspan x="256">しっくり</tspan><tspan x="256" dy="16.25">こない</tspan></text></svg></div><!--/design-flow:make--></div></figure>

<details id="atl-make-reading" data-peek hidden><summary>この流れの図の読み方</summary>

<!--design-flow:make_read--><ul><li>赤い箱は、作る人のすることです。</li><li>赤い線は、くり返す道です。名付けたら、指し示す所へ戻ります。一つを上に置いたら、つなぐ所へ戻り、残りを上のものにつなぎます。</li><li>金の点線は、指し示せない・つなげない・収まらない・しっくりこないと気づいて、戻る道です。</li><li>「コントラストを強める」では、ノイズを減らして、指し示すものと周囲との差を出します。それは何かを言葉にするときの箱で、<a href="#atl-in-vortex">いつでも強めればよい、ということではありません</a>。</li><li>「指し示す」では、重要なことを一つ取り出し、それは何かを言います。紙に描くときは、一つに一つずつ丸を付けます。いくつかをまとめる丸とは、別のものです。</li><li>つなぎ方は二通りあります。素直につながる場合と、あいだにアダプターを置き、翻訳・解釈してつなぐ場合です。</li><li>「持ち上げる」では、線が集まる所を手がかりに、しっくりくるものを、いったん上に置きます。線の数だけでは決まりません。</li><li>残りをつなぐときは、上のものに含まれるかを、一つずつ確かめます。</li><li>収まらないときは、括りを立て直すか、混ざっているものを分けます。置き場がすぐに決まらないものは、「その他」にいったん置いておくこともあります。</li><li>いちばん上の箱には、指し示す相手・つなぐ相手が何かを知ることが入ります。哲学・心理学などのページは、その一例です。何かをすっかり分かってから始めるのではなく、作りながら、分かっていない所へ戻ります。</li><li>指し示せないときの戻り先は「それが何かを分かる」に描いていますが、コントラストを強め直す、渦中で経験する、という道もあります。</li><li>つなげないときの戻り先も「それが何かを分かる」に描いていますが、無かったものを新しく指し示す、線の名前を直す、つながないまま残す、という道もあります。</li><li>しっくりこないときは「持ち上げる」へ戻り、上に置くものを替えます。もっと前の、指し示す所や、何かを分かる所へ戻ることもあります。上下の形そのものをやめて、全部をつないだ図にすることもあります。</li><li>順番どおりに一度で進む記録ではなく、見取り図です。</li><li>中心が、初めから見えていることもあります。このサイトでは、Love駆動開発が先にあり、そこから要る概念をたどりました。</li><li>手順の芯は pjdhiro の見方で、一枚の流れに描いたのは Claude です。</li><li>コントラストを強めることと、指し示す・つなぐに要る理解と、つなぎ方が二通りあることも、pjdhiro の見方です。戻る道を点線で描いたのは、Claude の案です。このサイトの概念のページと、pjdhiro の記事ができるまでの履歴、入口のページを組み直したときの記録に照らして、「持ち上げる」から出る線と、しっくりこないときの戻りを足しました。</li></ul><!--/design-flow:make_read-->

</details>

### 概念定義と関係記述

することは、二つにまとまります。
<!--UML:op 概念を定義する | それは何か、何を持つかを書く-->
<!--UML:op 関係を記述する | 二つが、どう関わるかを書く。素直につながらないときは、アダプターを置く-->
<!--UML:assoc アダプター | 素直につながらない二つの、あいだに置く | デザインフローの作り方.関係を記述する()-->

<div class="tablefit cols-3">

| 二つの中身 | 書くこと | 図の箱 |
|---|---|---|
| 概念定義 | それは何か。何を持つか | コントラストを強める・指し示す |
| 関係記述 | 二つが、どう関わるか | つなぐ・アダプター・名付ける |

</div>

概念定義は、難しい作業です。体で感じている感情の動きのように、言葉では表しきれないものがあります。輪郭のはっきりしないものや、☯ の白と黒のように、二つが入り混じって見えるものもあります。

pjdhiro は、ものごとを言葉で切り取ることを、[創造の5段階](../cs/reader/five-stages.html#渦-vortex)の「渦」に当たると見ています。<!--出どころ:発言 2026-12-25-->海の渦は、目では見分けられても、海から切り離して取り出せません。同じように、言葉が指すのは一面で、そのものの全体ではありません。図の箱の「指し示す」は、この意味で使っています。

つなぎ方には、素直につながる場合と、あいだにアダプターを置き、翻訳・解釈してつなぐ場合があります。<!--出どころ:発言 2026-12-25-->どちらも、関係記述のうちです。

二つをくり返して、線が集まる所を手がかりに、しっくりくる一つを上に置きます。上に置かなかったものは、もう一度つなぐ所へ戻って、上のものにつなぎます。収まらないものがあれば、指し示す所へ戻ります。このサイトではファサードと呼んでいて、手順は「[プロジェクトのデザインパターン：ファサード](project-pattern-facade.html)」にあります。
<!--UML:assoc ファサード | 指し示す・つなぐ・名付けるをくり返す、手順のほう | ファサード.指し示す()-->

### コントラストを強めることと、渦中で経験すること

<a id="atl-field"></a>指し示すことは、pjdhiro の止観と重なります。pjdhiro は止観で、湧いた思いや感情を、心で指さすように観ています（「[止観とは](shikan.html#sk-pjdhiro)」）。自分と一体だったものを「ソレ」と指せるように切り出す所に、いちばん手間がかかります（「[心の現状分析手法](psyche-asis.html#pa-oo)」）。

デザインフローを作るときは、pjdhiro の止観と、次の所が違います。「心を 0 にそろえる」は、心を無にすることではなく、小さな変化に気づけるように、心を静めておくことです。

<div class="tablefit ks-stack">

| 見る所 | pjdhiro の止観 | デザインフローを作るとき |
|---|---|---|
| 始め方 | 心を 0 にそろえる。静かな海面なら、小さな白波にも気づけるから | 「コントラストを強める」。ノイズを減らし、周囲との差を出して、渦を見えやすくする。差が分かれば、場が整っていなくてもかまわない<!--出どころ:発言 2026-12-25--> |
| 整える相手 | 心 | 指し示すものと、その周りのあいだ |
| 指さしたあと | 観ることが、作業そのもの | 言葉にして、「つなぐ」へ渡す |

</div>

<a id="atl-in-vortex"></a>コントラストを強めるのは、それは何かを見分けて、言葉にするときです。いつでも強めればよい、ということではありません。渦に巻き込まれるように、渦中で経験することも重要だと、pjdhiro は見ています。そのとき、場は荒れています。デザイン思考の共感や、協働のように、他者と関わる文脈では、そちらが重要になります。<!--出どころ:発言 2026-12-25-->
<!--UML:constraint いつでもコントラストを強めればよい、とは読まない-->

二つは、どちらか一方を選ぶものではありません。pjdhiro の心の現状分析手法には、初期化した心で相手に溶け込み、戻って、分けて見る、という行き来があります（「[溶け込み、戻って、分けて見る](psyche-asis.html#溶け込み戻って分けて見る)」）。渦の中の言葉と、渦が去ったあとの言葉が違ってくることは、「[共感とは](empathy.html#渦の中の名前と渦が去ったあとの名前)」に書いています。

### 同様の手法

同じ二つを書く手法は、ほかにもあります。はじめの一つは考え方の手法で、あとの三つは、ソフトウェアやコンピューターの設計の手法です。どこが二つに当たるかは、Claude が整理しました。

<div class="tablefit cols-3">

| 手法 | 概念定義に当たる所 | 関係記述に当たる所 |
|---|---|---|
| ロジカルシンキング | what? に答える。それは何か | why? に答える。理由という関係 |
| [UML](uml.html) のクラス | クラスとプロパティ。それは何で、何を持つか | クラスを結ぶ線。どういう関係か |
| [デザインルール](ldd-input.html#ldd-thinking)のモジュール化 | モジュール。別々に設計できる部分に分ける | デザインルール。つなげると一つに働くように、前もって決めておくこと |
| デザインパターンの[アダプター](project-pattern-adapter.html) | つなぎたい両側。それぞれが、どんな言葉や形を持つか | 両側を書き換えずにつなぐ、あいだの部品 |

</div>

ロジカルシンキングの行は、pjdhiro が、初心者に向けて、誤解を恐れずに大づかみに言った定義によります。<!--出どころ:発言 2026-12-25-->推論の厳密な分け方は「[推論とは](reasoning.html)」にあります。

pjdhiro は、実用では what? と why? で十分で、理由のほかの関係記述まで必要になるのがデザインだ、と見ています。<!--出どころ:発言 2026-12-25-->ほかの関係には、たとえば「〜の一種」や「〜の部分」、アダプターのような翻訳があります。

pjdhiro は、UML・オブジェクト指向・モジュール化・プロセス思考を、どれも[群盲象を評す](blind-men-elephant.html)ような一面だと見ています。<!--出どころ:発言 2026-12-25-->象の別々の所に触れた人が、それぞれ違うものだと言い合う、というたとえです。そのうえで、pjdhiro は自分のやり方で作り、それらを確かめ方の一つとして使いました。どれもが指し示していたのは、概念定義と関係記述だった、というのが、やってみたあとの pjdhiro の結論です。<!--出どころ:発言 2026-12-25-->
<!--UML:attr 同じ見方の手法 | 群盲象を評したもの（UML・オブジェクト指向・モジュール化・プロセス思考）。群盲象を評す() の成果物と見る-->
<!--UML:assoc 群盲象を評す | どの手法も、一面を言ったものと見る | デザインフローの作り方.同じ見方の手法-->

### 2（プロジェクトデザインフロー）との違い

<!--UML:distinct フローで、フローを直すこと | 作り方はそのまま。2.1 の輪-->

2（プロジェクトデザインフロー）の形は、一つに決まっていません。流れの図でも、手順書でも、部品どうしの決まりを書いたものでもかまいません。どの形で書いても、要るのは、それが何かと、どう関わるかだからです。その二つを書くのが、3（デザインフローの作り方）です。

概念定義と関係記述が変わると、できるデザインフローが変わります。たとえば、心の働きを分かって指し示すと、デザインフローに「自分（頭・心・身体）」が入ります。分からないまま指し示すと、作業の箱だけのデザインフローになるかもしれません。これは Claude が置いた例です。

## できるための条件

<!--OPEN-->
手順を知っていても、指し示せない、つなげないことがあります。何があればできるのかを、pjdhiro は記事「[一筆書き的に42日間書いたものを、オブジェクト指向っぽく繋いでみた](https://uminomae.github.io/project-design-theory/blog/posts/2026-12-24-one-stroke-42days.html)」で、こう書いています。

<strong>pjdhiro の言葉：</strong>結局のところ、丸でくくれるか、接続できるか、じゃないかなと思います。丸でくくるには、それが何か（what）がわからないといけません。接続するには、二つの what の微細な理解が必要です。<!--出どころ:発言 2026-12-24-->

「丸でくくる」は、図の「指し示す」に、「接続する」は「つなぐ」に当たります。

<!--UML:attr できるための条件 | 指し示すには、それが何か。つなぐには、二つの細かな理解-->
<!--UML:constraint 順番どおりに、一度で進むとは読まない-->

この条件は、作っている途中で、どこが分かっていないかを知る手がかりにもなります。止まる所ごとに、ありうるわけを挙げます。

<div class="tablefit cols-2">

| 止まる所 | ありうるわけ |
|---|---|
| 指し示せない | それが何かが、まだ分かっていない。<br>言葉では表しきれないものに当たっている。<br>[ノイズに紛れて](#atl-field)、周囲との差が見えていない。<br>[渦中で経験すること](#atl-in-vortex)が、まだ足りない |
| つなげない | 二つのどちらかの理解が、まだ粗い |

</div>

このサイトには、哲学や心理学のページがあります。指し示す相手とつなぐ相手が何かを知るためのもの、と読めます。

### まだ書けていないこと

- コントラストを強めるとき、実際に何をするのか。ファサードの[手順](project-pattern-facade.html#ppf-steps)に、一つの案を置いています。
- 上の条件のほかに、何があればできるのか。

## 実例：「現状を分析する」の箱が抜けていた

<!--OPEN-->
HOME の流れの図で、作業の箱は、はじめ「構想する」「設計する」「実行する」の三つでした。いまは、その前に「現状を分析する」があります。

この箱は、「[心の現状分析手法](psyche-asis.html)」のページを作った日に足したものです。図からこのページへの導線が必要になり、置く所が無いと気づいたからではないか、と pjdhiro は振り返っています。<!--出どころ:発言 2026-12-25-->箱とリンクは、図に同時に入りました。

では、なぜ、はじめから入っていなかったのでしょうか。

<strong>pjdhiro の見方：</strong>当たり前すぎて漏れることはよくある。プロセスを書いてる時。皆さんもそうじゃないかと。<!--出どころ:発言 2026-12-25-->

当たり前にしていることは、図だけを見ていても、抜けていると気づきにくいのかもしれません。この振り返りのとおりなら、つなぎたいページが先にあり、つなぐ先の箱が無いことから、抜けが見えたことになります。作り方の図でいえば、「つなぐ」で止まり、「指し示す」に戻って箱を足した例と読めます。

## 保持論点

- To-Be が動くのは、どの輪を回っているときなのでしょうか。
- ずれに気づいても、直しが始まらないときは、何が起きているのでしょうか。
- まだ起きていないずれには、どの輪から入ればよいのでしょうか。

## 関連するページ

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="design-rules.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">プロジェクトデザインの方法の目次</span><span class="reader-linkcard__sub">方法を作るときと、作り直すときに使うものを集めた目次。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/design-rules.html</span></span>
</a>
<a class="reader-linkcard glow-link" href="situation-analysis.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">プロジェクトの現状分析の目次</span><span class="reader-linkcard__sub">As-Is/To-Be 分析を含む、現状を分析する手法の一覧。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/situation-analysis.html</span></span>
</a>
<a class="reader-linkcard glow-link" href="method-design.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">プロジェクトの進め方をデザインする</span><span class="reader-linkcard__sub">作るものと並べて、進め方そのものをデザインするやり方。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/method-design.html</span></span>
</a>
</div>

## このページについて

このページは、pjdhiro の依頼で、Claude が書きました（2026-12-24。翌日に、作り方のガイドとして組み直しました）。As-Is/To-Be 分析に、もとから三つの輪があるわけではありません。文責は Claude です。

- **pjdhiro の見方**：線の途中でずれに気づくと見ること、三つの輪の順、To-Be が動く場合を入れること、例と、その輪への割り当て。
- **Claude の案と読み**
  - ギャップとずれの分け方と、直したことを書き残す話。
  - 概念定義と関係記述を図の箱に当てること、アダプターを関係記述に入れること、「同様の手法」の表で手法ごとに二つへ分けたこと。
  - 条件を手がかりとして読むこと、哲学や心理学のページの位置づけ、2（プロジェクトデザインフロー）との違いのまとめ方、「現状を分析する」の箱の例を作り方の図に当てること。

<details><summary>作り方の要素を、クラス図で見る</summary>

<!--UML:class デザインフローの作り方-->
<!--UML:caller プロジェクトデザイン-->
<!--UML:caller サイト-->
<!--UML:wip プロパティ | 確認待ち-->
<!--UML:wip メソッド | 確認待ち-->

<!--FIGURE:asis-tobe-loops-definition-->

</details>

<details><summary>出典</summary>

今の姿とありたい姿の差を見る考え方と、業務の流れを作り直す手法の出典は、「[プロジェクトの現状分析の目次](situation-analysis.html#sa-asis-tobe)」にあります。

</details>
