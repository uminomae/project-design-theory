# AI協働の構想：二か月やってみたら、できそうなことが見えてきた

<!--分類「AI 協働のやり方」のノート（カテゴリ ログ・2026-12-30・工事中）。読者はプロジェクト管理者と経営者。構想を伝えるページ。題の順（構想・二か月・できそうなこと）に並べ、過去は振り返りの言葉と「詳しくは」のリンクで済ませ、手法やアプリの解説にしない。未来の予想は書かない。本人の言葉は decisions.md の「出すと決めた本人の言葉」の行。初めて読者に出すかは pjdhiro が決める-->

<div class="reader-lead glow-card" id="au-gist"><span class="reader-lead__label">ざっくりいうと</span>
<p>このページは、プロジェクトデザイン論を AI と作ってきた pjdhiro の構想を、Claude がまとめ、管理者や経営者に向けて紹介しています。</p>
<p>問い：頭の中にある判断のしかたを、AI は、実行できる手順書に書けるでしょうか。</p>
<p>今のところの答え：一つは書けて、いまの Claude（Opus 5.6）がそのとおりに進められました。残りも、つながりが見えてきました。</p>
<p>骨格：構想、二か月やってみたこと、できそうなことの順に、上から読めます。</p>
</div>

<details id="au-asis-read" data-peek hidden><summary>図の読み方：いまの場所と、行き先</summary>

- **丸**：その時の状態。「〜である」と言える形で書いています。
- **実線**：目標へ向けて、したこと。
- **赤い破線**：選んだのでなく、気づくとなっていたこと。
- **点線の上の二つの点**：今すぐできそうなことと、2027 年前半にできそうなこと。
- 時期の分け方と、目標が動いたことの描き方は、Claude の案です。

</details>

<figure class="glow-card reader-figure" id="au-asis" data-zoom data-zoom-title="いまの場所と、行き先"><p class="fig-title"><b>いまの場所と、行き先</b> <a class="info-i" href="#au-asis-read" aria-label="図「いまの場所と、行き先」の読み方"></a></p><svg xmlns="http://www.w3.org/2000/svg" class="fig-compact fig-w30" viewBox="0 0 400 356" role="img" aria-label="左下から右上へ上がる図。二か月より前は、書きたいものが無い。AI に探させる仕組みを動かしていたら、書いてしまっている、となり、いま（As-Is）は骨格が書けている。ここから、今すぐと 2027 年前半の二つの点を通って、その先の、右上の目標・成果（To-Be）の、動きで捉える論、へ点線が延びる。目標も動いた。はじめの目標は、論を作る、だった"><circle cx="44" cy="272" r="38" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.8"/><text x="44" y="269" text-anchor="middle" font-size="12" fill="var(--ink)">書きたい</text><text x="44" y="286" text-anchor="middle" font-size="12" fill="var(--ink)">ものが無い</text><text x="44" y="328" text-anchor="middle" font-size="12" fill="var(--ink)">二か月より前</text><path d="M81 254L112 239" stroke="var(--navy)" stroke-width="3" fill="none"/><path d="M107.7 245.9L113 238.5L103.9 238.0" stroke="var(--navy)" stroke-width="2" fill="none"/><text x="98" y="222" text-anchor="middle" font-size="12" fill="var(--ink)">AI に探させる</text><path d="M118 238Q150 246 168 224" stroke="var(--coral)" stroke-width="2.4" stroke-dasharray="6 4" fill="none"/><path d="M167.6 231.5L169 222.5L160.6 226.1" stroke="var(--coral)" stroke-width="2" fill="none"/><text x="100" y="278" text-anchor="start" font-size="12" fill="var(--coral)">書いてしまっている</text><circle cx="200" cy="192" r="38" style="fill:var(--white);stroke:var(--coral)" stroke-width="2.4"/><text x="200" y="189" text-anchor="middle" font-size="12" fill="var(--ink)">骨格が</text><text x="200" y="206" text-anchor="middle" font-size="12" fill="var(--ink)">書けている</text><text x="200" y="248" text-anchor="middle" font-size="13" fill="var(--ink)" font-weight="700">いま（As-Is）</text><path d="M230 168L317 90" stroke="var(--ink)" stroke-opacity=".7" stroke-width="1.8" stroke-dasharray="2 5" fill="none"/><path d="M316.0 96.6L319 88L310.1 90.1" stroke="var(--ink)" stroke-width="2" fill="none"/><circle cx="258" cy="143" r="5" style="fill:var(--navy)"/><circle cx="289" cy="115" r="5" style="fill:var(--navy)"/><a href="#au-ch3"><text x="248" y="136" text-anchor="end" font-size="13" fill="var(--ink)">今すぐ</text></a><a href="#au-ch4"><text x="279" y="107" text-anchor="end" font-size="13" fill="var(--ink)">2027 年前半</text></a><circle cx="350" cy="62" r="38" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.8"/><text x="350" y="59" text-anchor="middle" font-size="12" fill="var(--ink)">動きで</text><text x="350" y="76" text-anchor="middle" font-size="12" fill="var(--ink)">捉える論</text><text x="304" y="24" text-anchor="end" font-size="13" fill="var(--ink)" font-weight="700">目標・成果（To-Be）</text><a href="#au-ch5"><text x="304" y="62" text-anchor="end" font-size="13" fill="var(--ink)">その先</text></a><path d="M350 190V110" stroke="var(--coral)" stroke-width="2.4" stroke-dasharray="6 4" fill="none"/><path d="M354.4 114.0L350 106L345.6 114.0" stroke="var(--coral)" stroke-width="2" fill="none"/><circle cx="350" cy="232" r="38" style="fill:var(--white);stroke:var(--ink)" stroke-width="1.2" stroke-dasharray="4 4"/><text x="350" y="229" text-anchor="middle" font-size="12" fill="var(--ink)">論を</text><text x="350" y="246" text-anchor="middle" font-size="12" fill="var(--ink)">作る</text><text x="350" y="288" text-anchor="middle" font-size="12" fill="var(--ink)">はじめの目標</text><path d="M6 346H30" stroke="var(--navy)" stroke-width="3"/><text x="36" y="350" text-anchor="start" font-size="12" fill="var(--ink)">する（能動）</text><path d="M128 346H152" stroke="var(--coral)" stroke-width="2.4" stroke-dasharray="6 4"/><text x="158" y="350" text-anchor="start" font-size="12" fill="var(--ink)">なってしまう（Falling）</text><path d="M314 346H338" stroke="var(--ink)" stroke-width="1.8" stroke-dasharray="2 5"/><text x="344" y="350" text-anchor="start" font-size="12" fill="var(--ink)">これから</text></svg></figure>

## AI協働の構想

<!--OPEN-->

<a id="au-ch1"></a>

自分を一つのアプリにたとえると、中では、いつも判断のしかたが動いています。何を見て、どう決めているのか。自分でも、うまく説明できません。それを、AI は書けるのでしょうか。

<strong>pjdhiro の問い：</strong>Opus 5.6 は、私というアプリの判断のシステムを、オブジェクト指向で書けるのか？<!--出どころ:発言 2026-12-31-->

書けたら、頭の中にしか無かった判断が、手順書になります。AI が実行でき、人も読んで使えます。プロジェクトの進め方について、それを書こうとしているのが、プロジェクトデザイン論です。

最終的には、ここまで行きたいと考えています。

<strong>pjdhiro の構想：</strong>最終的には、創造の現状分析フレームワークと心の現状分析手法の二つで、物事の状態を動きの中で捉え、それをメタデザインに結びたい。<!--出どころ:発言 2026-12-31-->

一つめは物事が生まれる動きを、二つめは人の心の動きを見るやり方です。メタデザインは、進め方のほうをデザインすることです。

## 二か月やってみたら

<!--OPEN-->

<a id="au-ch2"></a>

はじめから、書けると思っていたわけではありません。pjdhiro は、「計算機に向かって書きたいものがない」と友人に話していました。それが、二か月で変わりました。<!--出どころ:発言 2026-12-30-->

<strong>pjdhiro の振り返り：</strong>今、書いてしまっている。書こうと思ったわけではなかったのに。クラスとプロパティとメソッドだけだけど。<!--出どころ:発言 2026-12-30-->

書いていたのは、自分の判断のしかたの手順書でした。

<details><summary>詳しく — 二か月でやったこと</summary>

<strong>pjdhiro の振り返り：</strong>人生という時間と場の中で、目撃者のようなメインループが回り続けている。そのコアの関数が、Love駆動開発。この二か月で、Love駆動開発を、クラスとメソッドの名前と、そのつながりだけで書き、ファサードを作った。その奥にある機能の一つ、心の状態の移り変わりを読んで図に出すアプリを、概念実証として試作した。そのついでに、デザインパターンという、デザインの方法のやり方も記述した。概念を定義し、関係を書いてつなぐやり方で、全体の地図になるファサードを。構造類似と、群盲象を評すという二つの見方で、違うものをつなぐアダプターを。今はステートを。<!--出どころ:発言 2026-12-31-->

七週間の歩みは、[AI に OJT](ai-ojt.html)にあります。

</details>

書けたものを見渡すと、これからできそうなことも見えてきました。近いものから、順に並べます。

## 今すぐ：状況を、物語を通して読む

<!--OPEN-->

<a id="au-ch3"></a>

いちばん近いのは、もう書けた手順書を使うことです。心の見方を書いた手順書を Claude に渡すと、物語に描かれた人の、心の状態の移り変わりを判定するところまでできました。

だから、Opus 5.6 で今すぐできそうなのは、**似ている物語を AI に渡し、一緒に状況を読むこと**です。その画面を試作しています。

<figure class="glow-card reader-figure" id="au-mock" data-zoom data-zoom-title="試作の画面：物語を貼ると、図になる"><p class="fig-title"><b>試作の画面：物語を貼ると、図になる</b></p><svg xmlns="http://www.w3.org/2000/svg" class="fig-compact fig-w30" viewBox="0 0 400 560" role="img" aria-label="試作の画面。上の欄に、物語の URL か文章を貼り、「Claude に読ませる」を押す。下に、フリーレンの心の状態の移り変わりの図が出る。いつも通り、揺れている、抱えている、いつも通り、と右上へ移り、目標は、空から、人間を知る、へ変わる。見送る・旅に出る・わけを尋ねる、は自分からしたこと。揺れる・抱えていられる・ゆるむ、は、なってしまったこと"><rect x="4" y="4" width="392" height="552" rx="14" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="20" y="32" text-anchor="start" font-size="14" fill="var(--ink)">心の状態遷移を描く</text><text x="380" y="32" text-anchor="end" font-size="12" fill="var(--coral)">試作</text><rect x="20" y="46" width="360" height="56" rx="6" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="32" y="68" text-anchor="start" font-size="12" fill="var(--ink)">物語の URL か、文章</text><text x="32" y="90" text-anchor="start" font-size="13" fill="var(--ink)">『葬送のフリーレン』第 1・2 話</text><rect x="20" y="112" width="360" height="34" rx="6" style="fill:var(--navy)"/><text x="200" y="134" text-anchor="middle" font-size="13" fill="var(--white)">Claude に読ませる</text><path d="M200 150V162" stroke="var(--ink)" stroke-width="1.6"/><path d="M195.6 156.0L200 164L204.4 156.0" stroke="var(--ink)" stroke-width="2" fill="none"/><path d="M79 455L98 442" stroke="var(--navy)" stroke-width="3"/><path d="M94.9 449.4L99 441.3L89.9 442.2" stroke="var(--navy)" stroke-width="2" fill="none"/><path d="M101 444Q112 446 118 428" stroke="var(--coral)" stroke-width="2.2" stroke-dasharray="5 3" fill="none"/><text x="88" y="432" text-anchor="end" font-size="12" fill="var(--ink)">見送る</text><text x="118" y="474" text-anchor="start" font-size="12" fill="var(--coral)">揺れる</text><path d="M167 395L186 382" stroke="var(--navy)" stroke-width="3"/><path d="M182.9 389.4L187 381.3L177.9 382.2" stroke="var(--navy)" stroke-width="2" fill="none"/><path d="M189 384Q200 386 206 368" stroke="var(--coral)" stroke-width="2.2" stroke-dasharray="5 3" fill="none"/><text x="176" y="372" text-anchor="end" font-size="12" fill="var(--ink)">旅に出る</text><text x="206" y="414" text-anchor="start" font-size="12" fill="var(--coral)">抱えていられる</text><path d="M255 335L274 322" stroke="var(--navy)" stroke-width="3"/><path d="M270.9 329.4L275 321.3L265.9 322.2" stroke="var(--navy)" stroke-width="2" fill="none"/><path d="M277 324Q288 326 294 308" stroke="var(--coral)" stroke-width="2.2" stroke-dasharray="5 3" fill="none"/><text x="264" y="312" text-anchor="end" font-size="12" fill="var(--ink)">わけを尋ねる</text><text x="294" y="354" text-anchor="start" font-size="12" fill="var(--coral)">ゆるむ</text><circle cx="54" cy="472" r="30" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.8"/><text x="54" y="469" text-anchor="middle" font-size="12" fill="var(--ink)">いつも</text><text x="54" y="485" text-anchor="middle" font-size="12" fill="var(--ink)">通り</text><text x="54" y="518" text-anchor="middle" font-size="12" fill="var(--ink)">旅の終わり</text><circle cx="142" cy="412" r="30" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.8"/><text x="142" y="409" text-anchor="middle" font-size="12" fill="var(--ink)">揺れて</text><text x="142" y="425" text-anchor="middle" font-size="12" fill="var(--ink)">いる</text><text x="142" y="458" text-anchor="middle" font-size="12" fill="var(--ink)">葬儀</text><circle cx="230" cy="352" r="30" style="fill:var(--white);stroke:var(--coral)" stroke-width="1.8"/><text x="230" y="349" text-anchor="middle" font-size="12" fill="var(--ink)">抱えて</text><text x="230" y="365" text-anchor="middle" font-size="12" fill="var(--ink)">いる</text><text x="230" y="398" text-anchor="middle" font-size="12" fill="var(--ink)">旅の途中</text><circle cx="318" cy="292" r="30" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.8"/><text x="318" y="289" text-anchor="middle" font-size="12" fill="var(--ink)">いつも</text><text x="318" y="305" text-anchor="middle" font-size="12" fill="var(--ink)">通り</text><text x="318" y="338" text-anchor="middle" font-size="12" fill="var(--ink)">弟子との旅</text><path d="M334 264L346 238" stroke="var(--ink)" stroke-opacity=".7" stroke-width="1.8" stroke-dasharray="2 5"/><path d="M347.6 245.1L347 236L339.7 241.4" stroke="var(--ink)" stroke-width="2" fill="none"/><circle cx="352" cy="204" r="30" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.8"/><text x="352" y="201" text-anchor="middle" font-size="12" fill="var(--ink)">人間を</text><text x="352" y="217" text-anchor="middle" font-size="12" fill="var(--ink)">知る</text><circle cx="226" cy="204" r="30" style="fill:var(--white);stroke:var(--ink)" stroke-dasharray="4 4"/><text x="226" y="208" text-anchor="middle" font-size="12" fill="var(--ink)">空</text><text x="188" y="196" text-anchor="end" font-size="12" fill="var(--ink)">はじめの</text><text x="188" y="212" text-anchor="end" font-size="12" fill="var(--ink)">目標</text><path d="M258 204H316" stroke="var(--coral)" stroke-width="2.2" stroke-dasharray="5 3"/><path d="M312.0 208.4L320 204L312.0 199.6" stroke="var(--coral)" stroke-width="2" fill="none"/><text x="288" y="194" text-anchor="middle" font-size="12" fill="var(--coral)">変わる</text><path d="M22 542H46" stroke="var(--navy)" stroke-width="3"/><text x="52" y="546" text-anchor="start" font-size="12" fill="var(--ink)">する（能動）</text><path d="M160 542H184" stroke="var(--coral)" stroke-width="2.2" stroke-dasharray="5 3"/><text x="190" y="546" text-anchor="start" font-size="12" fill="var(--ink)">なってしまう（Falling）</text></svg></figure>

うまく説明できない職場の様子も、「あの場面に似ている」と言えれば、読む手がかりができます。図の当てはめは Claude の読みで、診断ではありません。画面は試作の途中で、まだ公開していません。

<details id="au-now-use"><summary>仕事では、どう使えそうか</summary>

部下の様子がおかしい。会議の空気が重い。説明はできなくても、「あの場面に似ている」とは言えることがあります。

<strong>pjdhiro の見方：</strong>目の前の現象とよく似た物語や映画のシーンを、Claude に渡す。それを通して、言語化ゼロで、コピペで、状況を分析できる。<!--出どころ:発言 2026-12-30-->

『葬送のフリーレン』の葬式の場面と、心の見方の手順書を渡すと、Claude は手順のとおりに読みました。「同僚の退職や異動のあと、平気そうに見えたのに、急に悔やみ始めた人」を思い浮かべ、本人に聞くことを挙げました。その一つが、「いま一番心残りなのは、どんなことですか」です。

「冷たい人」と見えていた相手に、聞いてみたいことが一つできます。会いに行って、確かめて、決めるのは人です。同じ手順書は、人が自分で読んで、AI なしでたどることもできます。

</details>

## 2027 年前半：論を、ほかのクラスだけでつなぐ

<!--OPEN-->

<a id="au-ch4"></a>

実行できた手順書は、まだ一つです。けれども、一つだけで立っているのではなく、ほかの手順書とつながっています。

このつながりを書くのに、プログラムの言葉を借ります。一つの考え方ややり方を書いた一枚が「クラス」、その性質が「プロパティ」、できることが「メソッド」です。

次の図は、論の中心にある Love駆動開発の「メソッド」が、どのクラスにつながるかです。

<figure class="glow-card reader-figure" id="au-ldd" data-zoom data-zoom-title="見本：Love駆動開発の「メソッド」がつながるクラス"><p class="fig-title"><b>見本：Love駆動開発の「メソッド」がつながるクラス</b></p><svg xmlns="http://www.w3.org/2000/svg" class="fig-compact fig-w30" viewBox="0 0 400 562" role="img" aria-label="クラス図。Love駆動開発の、分析する()は、創造の現状分析フレームワーク・心の現状分析手法・欠け・無意識・心理的防衛機制・自我の発達段階・構想につながる。対処する()は、感情処理・意思決定・構想につながる。心の現状分析手法は、Claude が実行できた所"><rect x="4" y="6" width="126" height="550" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><path d="M4 38H130" stroke="var(--navy)" stroke-width="1.2"/><text x="67" y="27" text-anchor="middle" font-size="13" fill="var(--ink)" font-weight="700">Love駆動開発</text><text x="14" y="222.0" text-anchor="start" font-size="13" fill="var(--coral)">分析する()</text><path d="M130 218.0H147M147 68V368" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><path d="M147 68H164" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6"/><path d="M158.0 72.4L166 68L158.0 63.6" stroke="var(--ink)" stroke-width="2" fill="none"/><rect x="168" y="48" width="228" height="41" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="282" y="65" text-anchor="middle" font-size="13" fill="var(--ink)" font-weight="700">創造の現状分析フレームワーク</text><text x="282" y="82" text-anchor="middle" font-size="12" fill="var(--ink)">起きている現象を見る</text><path d="M147 118H164" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6"/><path d="M158.0 122.4L166 118L158.0 113.6" stroke="var(--ink)" stroke-width="2" fill="none"/><rect x="168" y="98" width="228" height="41" style="fill:var(--white);stroke:var(--coral)" stroke-width="2.4"/><text x="282" y="115" text-anchor="middle" font-size="13" fill="var(--ink)" font-weight="700">心の現状分析手法</text><text x="282" y="132" text-anchor="middle" font-size="12" fill="var(--coral)">人の心のいまを見る（実行できた）</text><path d="M147 168H164" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6"/><path d="M158.0 172.4L166 168L158.0 163.6" stroke="var(--ink)" stroke-width="2" fill="none"/><rect x="168" y="148" width="228" height="41" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="282" y="165" text-anchor="middle" font-size="13" fill="var(--ink)" font-weight="700">欠け</text><text x="282" y="182" text-anchor="middle" font-size="12" fill="var(--ink)">人が動き出すもと</text><path d="M147 218H164" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6"/><path d="M158.0 222.4L166 218L158.0 213.6" stroke="var(--ink)" stroke-width="2" fill="none"/><rect x="168" y="198" width="228" height="41" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="282" y="215" text-anchor="middle" font-size="13" fill="var(--ink)" font-weight="700">無意識</text><text x="282" y="232" text-anchor="middle" font-size="12" fill="var(--ink)">見えない所で働く心</text><path d="M147 268H164" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6"/><path d="M158.0 272.4L166 268L158.0 263.6" stroke="var(--ink)" stroke-width="2" fill="none"/><rect x="168" y="248" width="228" height="41" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="282" y="265" text-anchor="middle" font-size="13" fill="var(--ink)" font-weight="700">心理的防衛機制</text><text x="282" y="282" text-anchor="middle" font-size="12" fill="var(--ink)">自分を守る動き</text><path d="M147 318H164" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6"/><path d="M158.0 322.4L166 318L158.0 313.6" stroke="var(--ink)" stroke-width="2" fill="none"/><rect x="168" y="298" width="228" height="41" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="282" y="315" text-anchor="middle" font-size="13" fill="var(--ink)" font-weight="700">自我の発達段階</text><text x="282" y="332" text-anchor="middle" font-size="12" fill="var(--ink)">何が脅威に見えるか</text><path d="M147 368H164" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6"/><path d="M158.0 372.4L166 368L158.0 363.6" stroke="var(--ink)" stroke-width="2" fill="none"/><rect x="168" y="348" width="228" height="41" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="282" y="365" text-anchor="middle" font-size="13" fill="var(--ink)" font-weight="700">構想</text><text x="282" y="382" text-anchor="middle" font-size="12" fill="var(--ink)">湧いてしまった像</text><text x="14" y="476.0" text-anchor="start" font-size="13" fill="var(--coral)">対処する()</text><path d="M130 472.0H147M147 422V522" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><path d="M147 422H164" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6"/><path d="M158.0 426.4L166 422L158.0 417.6" stroke="var(--ink)" stroke-width="2" fill="none"/><rect x="168" y="402" width="228" height="41" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="282" y="419" text-anchor="middle" font-size="13" fill="var(--ink)" font-weight="700">感情処理</text><text x="282" y="436" text-anchor="middle" font-size="12" fill="var(--ink)">湧いた感情を受け止める</text><path d="M147 472H164" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6"/><path d="M158.0 476.4L166 472L158.0 467.6" stroke="var(--ink)" stroke-width="2" fill="none"/><rect x="168" y="452" width="228" height="41" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="282" y="469" text-anchor="middle" font-size="13" fill="var(--ink)" font-weight="700">意思決定</text><text x="282" y="486" text-anchor="middle" font-size="12" fill="var(--ink)">どうするかを決める</text><path d="M147 522H164" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6"/><path d="M158.0 526.4L166 522L158.0 517.6" stroke="var(--ink)" stroke-width="2" fill="none"/><rect x="168" y="502" width="228" height="41" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="282" y="519" text-anchor="middle" font-size="13" fill="var(--ink)" font-weight="700">構想</text><text x="282" y="536" text-anchor="middle" font-size="12" fill="var(--ink)">湧いた像を組み立てる</text></svg></figure>

赤い枠が、今すぐの章で使った手順書です。つないだ先を Claude が実行できたので、一つ分の概念実証（PoC）になりました。

2027 年前半にできそうなのは、これを広げて、**Love駆動開発とプロジェクトデザイン論の「プロパティ」と「メソッド」を、なるべくほかのクラスだけでつなぐこと**です。どこから読んでも、分からない言葉は、つながる先で確かめられるようになります。

書けたかどうかは、先にテストを置いて確かめます。この図（UML）と、プログラムの形を借りた下書き（疑似コード）に書けるかが、テストです。

<strong>pjdhiro の見方：</strong>文章に曖昧さが残っていないかのテストです。疑似コードに実装するという意味。素朴なテスト駆動開発的な意味で。<!--出どころ:発言 2026-12-30-->

Claude が理解して実行できる手順書なら、人が読んでもできるだろう、と pjdhiro は見ています。<!--出どころ:発言 2026-12-31-->会社の仕事でも、「あの人にしか決められない」と言われてきたことを、同じように書いて試せます。AI が止まった所は、引き継いだ人も迷いそうな所です。

## その先：物事を、動きの中で捉える

<!--OPEN-->

<a id="au-ch5"></a>

やり方がつながった先にあるのは、**読んだ人が、動いているプロジェクトの中で、進め方を自分でデザインできる論**です。

計画を立てるときは、いまの姿と、ありたい姿を、止まった二つの点として描きがちです。けれども、進むうちに、どちらも動きます。

動きには、物事の側と、人の心の側があります。たとえば、案どうしがぶつかっているとき、案の中身がまだ揺れているのか、だれかが何かを守ろうとしているのかで、打つ手は変わります。

両方が見えれば、計画を守るか変えるかだけでなく、進め方のほうも途中で直せそうです。はじめに置いた構想の、二つのやり方を合わせて使うのは、このためです。

## 私というアプリは、書けるのか

<!--OPEN-->

<a id="au-ch6"></a>

はじめの問いに戻ります。判断のしかたは、骨格まで書けました。そのうち一つは、Claude が実行できました。残りは、一つずつ書いて、つないでいく作業です。

二つのやり方を一つのプロジェクトで合わせて使うことと、人が読んでもできるかは、これから確かめます。

書きたいものが無かった二か月前には、見えていなかった道のりです。

## この使い方が働く条件

<!--OPEN-->

「今すぐ」の読み方を試すときは、三つに気をつけます。

- **見比べる**：似ている所と、違う所を一つずつ挙げてから使う
- **あらすじは、自分の言葉で書く**：原文を貼れるのは、青空文庫などにある、著作権の切れた作品
- **決めつけない**：人の評価や、性格の判定には使わない。命や安全が心配なときは、分析をやめて、専門の窓口につなぐ

## 段階によって、このやり方はどう読まれるか

<!--OPEN-->

🚧 工事中です。

## AI がこのページを使うとき

<!--OPEN-->

<a id="ks-ai"></a>このページは、AI に読ませて使うこともできます。<a class="info-i" href="#ks-ai-howto" aria-label="AI に読ませる使い方について"></a>

<details id="ks-ai-howto" data-peek hidden><summary>AI に読ませる使い方</summary>

たとえば、このページの URL や原稿を Claude や ChatGPT に渡して、物語の場面を読む相手をさせるときです。そのとき AI に守ってほしいことを、本文から抜き出して、次の畳みに並べています。

</details>

<details><summary>AI に守ってほしいこと</summary>

#### いつ使うか

- 目の前の様子に似た物語の場面から、人に会う前の問いを用意したいとき
- 仕事の判断のしかたを、名前の付いた手順に書き出したいとき

#### 一つに丸めない

- 二回だけの小さな試しです。2027 年前半とその先のことは見立てで、まだできていません。どの会社でも同じ結果になる証拠として読まないでください
- 状態の名前は、同じ場面でも割れることがあります。診断や、人の評価として返さないでください

#### 何を返すか

- 書かれていないことは「読めない」と返し、推測には推測と付けます
- 文章が無いときや開けないときは、記憶で埋めず、原文か、あらすじを貼るように頼みます
- 読むのは登場人物の心です。現場の人の心として、言い切りません
- 終わりに、本人に確かめることを挙げます。どの読みを取るかを決めるのは、人に委ねます

#### 本人の言葉と、AI の説明を分ける

- pjdhiro の名前を添えた引用のカードは、本人の言葉です。ほかの文は、Claude が書いた説明です
- AI のまとめを、本人の言葉として書き戻しません

</details>

## 関連するページ

<!--OPEN-->

<a id="ks-links"></a>二か月の歩みと、心の状態の読み方は、次のページにあります。ほかのノートは、目次から選べます。

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="ai-ojt.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">AI に OJT：ファサードパターンのやり方を表出化した七週間のケーススタディ</span><span class="reader-linkcard__sub">六つの手順の前に「分かる」を置き、七週間の作業をたどったノート。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/ai-collab/ai-ojt.html</span></span>
</a>
<a class="reader-linkcard glow-link" href="../reader/psyche-asis-loop.html#pal-ask">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">心の動きを、状態の移り変わりで見る（私の場合）：Claude と一緒に、場面ごとに読む</span><span class="reader-linkcard__sub">物語を貼る入口。押すと、くわしい手順の入った Claude が開き、表と図で返す。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/psyche-asis-loop.html#pal-ask</span></span>
</a>
<a class="reader-linkcard glow-link" href="shelf-ai-collab.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">AI協働のやり方の目次</span><span class="reader-linkcard__sub">プロジェクトデザイン論のサイトを作るプロジェクトで、AI とどう協働してきたかを書いたノートの一覧。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/ai-collab/shelf-ai-collab.html</span></span>
</a>
</div>

## テストの中身

<!--OPEN-->

「2027 年前半」の章で触れた、つながりとテストの中身です。

<strong>pjdhiro の構想：</strong>文章は、クラス、プロパティ、メソッドの解説書のようなもの。それを用いて、疑似コードで記述する。<!--出どころ:発言 2026-12-30-->

<details id="au-props"><summary>「プロパティ」のつながりと、まだつながっていない所</summary>

<figure class="glow-card reader-figure" id="au-ldd-props" data-zoom data-zoom-title="Love駆動開発の「プロパティ」"><p class="fig-title"><b>Love駆動開発の「プロパティ」</b></p><svg xmlns="http://www.w3.org/2000/svg" class="fig-compact fig-w30" viewBox="0 0 400 482" role="img" aria-label="クラス図。Love駆動開発の、見る形は、創造の形につながる。駆動源は、Love・Love と呼びたいものにつながる。駆動源のたとえは、愛と重力の類似につながる。形が重なる相手は、心と物理の構造の重なりにつながる。人が受け取るものは、生存と信頼の信号につながる。信頼や愛の出どころは、信頼や愛の感じの発生源につながる。見る視点は、Love駆動開発を見る五つの視点につながる"><rect x="4" y="6" width="126" height="470" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><path d="M4 38H130" stroke="var(--navy)" stroke-width="1.2"/><text x="67" y="27" text-anchor="middle" font-size="13" fill="var(--ink)" font-weight="700">Love駆動開発</text><text x="14" y="72.0" text-anchor="start" font-size="13" fill="var(--coral)">見る形</text><path d="M130 68.0H147M147 68V68" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><path d="M147 68H164" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6"/><path d="M158.0 72.4L166 68L158.0 63.6" stroke="var(--ink)" stroke-width="2" fill="none"/><rect x="168" y="48" width="228" height="41" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="282" y="65" text-anchor="middle" font-size="13" fill="var(--ink)" font-weight="700">創造の形</text><text x="282" y="82" text-anchor="middle" font-size="12" fill="var(--ink)">物事が生まれる形</text><text x="14" y="151.0" text-anchor="start" font-size="13" fill="var(--coral)">駆動源</text><path d="M130 147.0H147M147 122V172" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><path d="M147 122H164" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6"/><path d="M158.0 126.4L166 122L158.0 117.6" stroke="var(--ink)" stroke-width="2" fill="none"/><rect x="168" y="102" width="228" height="41" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="282" y="119" text-anchor="middle" font-size="13" fill="var(--ink)" font-weight="700">Love</text><text x="282" y="136" text-anchor="middle" font-size="12" fill="var(--ink)">仮の名に借りる言葉</text><path d="M147 172H164" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6"/><path d="M158.0 176.4L166 172L158.0 167.6" stroke="var(--ink)" stroke-width="2" fill="none"/><rect x="168" y="152" width="228" height="41" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="282" y="169" text-anchor="middle" font-size="13" fill="var(--ink)" font-weight="700">Love と呼びたいもの</text><text x="282" y="186" text-anchor="middle" font-size="12" fill="var(--ink)">駆動源そのもの</text><text x="14" y="222.0" text-anchor="start" font-size="13" fill="var(--coral)">駆動源の</text><text x="14" y="238.0" text-anchor="start" font-size="13" fill="var(--coral)">たとえ</text><path d="M130 226.0H147M147 226V226" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><path d="M147 226H164" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6"/><path d="M158.0 230.4L166 226L158.0 221.6" stroke="var(--ink)" stroke-width="2" fill="none"/><rect x="168" y="206" width="228" height="41" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="282" y="223" text-anchor="middle" font-size="13" fill="var(--ink)" font-weight="700">愛と重力の類似</text><text x="282" y="240" text-anchor="middle" font-size="12" fill="var(--ink)">重力に重ねて見る</text><text x="14" y="276.0" text-anchor="start" font-size="13" fill="var(--coral)">形が重なる</text><text x="14" y="292.0" text-anchor="start" font-size="13" fill="var(--coral)">相手</text><path d="M130 280.0H147M147 280V280" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><path d="M147 280H164" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6"/><path d="M158.0 284.4L166 280L158.0 275.6" stroke="var(--ink)" stroke-width="2" fill="none"/><rect x="168" y="260" width="228" height="41" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="282" y="277" text-anchor="middle" font-size="13" fill="var(--ink)" font-weight="700">心と物理の構造の重なり</text><text x="282" y="294" text-anchor="middle" font-size="12" fill="var(--ink)">同じ形がどこまであるか</text><text x="14" y="330.0" text-anchor="start" font-size="13" fill="var(--coral)">人が</text><text x="14" y="346.0" text-anchor="start" font-size="13" fill="var(--coral)">受け取るもの</text><path d="M130 334.0H147M147 334V334" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><path d="M147 334H164" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6"/><path d="M158.0 338.4L166 334L158.0 329.6" stroke="var(--ink)" stroke-width="2" fill="none"/><rect x="168" y="314" width="228" height="41" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="282" y="331" text-anchor="middle" font-size="13" fill="var(--ink)" font-weight="700">生存と信頼の信号</text><text x="282" y="348" text-anchor="middle" font-size="12" fill="var(--ink)">拾う方向が、二つある</text><text x="14" y="384.0" text-anchor="start" font-size="13" fill="var(--coral)">信頼や愛の</text><text x="14" y="400.0" text-anchor="start" font-size="13" fill="var(--coral)">出どころ</text><path d="M130 388.0H147M147 388V388" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><path d="M147 388H164" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6"/><path d="M158.0 392.4L166 388L158.0 383.6" stroke="var(--ink)" stroke-width="2" fill="none"/><rect x="168" y="368" width="228" height="41" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="282" y="385" text-anchor="middle" font-size="13" fill="var(--ink)" font-weight="700">信頼や愛の感じの発生源</text><text x="282" y="402" text-anchor="middle" font-size="12" fill="var(--ink)">どこから来るか</text><text x="14" y="446.0" text-anchor="start" font-size="13" fill="var(--coral)">見る視点</text><path d="M130 442.0H147M147 442V442" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><path d="M147 442H164" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6"/><path d="M158.0 446.4L166 442L158.0 437.6" stroke="var(--ink)" stroke-width="2" fill="none"/><rect x="168" y="422" width="228" height="41" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="282" y="439" text-anchor="middle" font-size="13" fill="var(--ink)" font-weight="700">Love駆動開発を見る五つの視点</text><text x="282" y="456" text-anchor="middle" font-size="12" fill="var(--ink)">教育・計算機科学・禅など</text></svg></figure>

「実行者」「場」には、まだほかのクラスを当てていません。

<figure class="glow-card reader-figure" id="au-pdt-props" data-zoom data-zoom-title="プロジェクトデザイン論の「プロパティ」"><p class="fig-title"><b>プロジェクトデザイン論の「プロパティ」</b></p><svg xmlns="http://www.w3.org/2000/svg" class="fig-compact fig-w30" viewBox="0 0 400 578" role="img" aria-label="クラス図。プロジェクトデザイン論の、現状分析は、心の現状分析手法・創造の現状分析フレームワーク・脆弱性から全体を知る手法につながる。コミュニケーションは、記号情報処理・感情処理につながる。言葉がすれ違うわけは、自我の発達段階・知識の境目につながる。構想は、構想につながる。意思決定は、意思決定につながる。射程を広げる手がかりは、構造類似につながる。心の現状分析手法は、Claude が実行できた所"><rect x="4" y="6" width="126" height="566" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><path d="M4 38H130" stroke="var(--navy)" stroke-width="1.2"/><text x="67" y="20" text-anchor="middle" font-size="12" fill="var(--ink)" font-weight="700">プロジェクト</text><text x="67" y="34" text-anchor="middle" font-size="12" fill="var(--ink)" font-weight="700">デザイン論</text><text x="14" y="122.0" text-anchor="start" font-size="13" fill="var(--coral)">現状分析</text><path d="M130 118.0H147M147 68V168" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><path d="M147 68H164" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6"/><path d="M158.0 72.4L166 68L158.0 63.6" stroke="var(--ink)" stroke-width="2" fill="none"/><rect x="168" y="48" width="228" height="41" style="fill:var(--white);stroke:var(--coral)" stroke-width="2.4"/><text x="282" y="65" text-anchor="middle" font-size="13" fill="var(--ink)" font-weight="700">心の現状分析手法</text><text x="282" y="82" text-anchor="middle" font-size="12" fill="var(--coral)">人の心のいまを見る（実行できた）</text><path d="M147 118H164" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6"/><path d="M158.0 122.4L166 118L158.0 113.6" stroke="var(--ink)" stroke-width="2" fill="none"/><rect x="168" y="98" width="228" height="41" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="282" y="115" text-anchor="middle" font-size="13" fill="var(--ink)" font-weight="700">創造の現状分析フレームワーク</text><text x="282" y="132" text-anchor="middle" font-size="12" fill="var(--ink)">物事が生まれる動きを見る</text><path d="M147 168H164" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6"/><path d="M158.0 172.4L166 168L158.0 163.6" stroke="var(--ink)" stroke-width="2" fill="none"/><rect x="168" y="148" width="228" height="41" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="282" y="165" text-anchor="middle" font-size="13" fill="var(--ink)" font-weight="700">脆弱性から全体を知る手法</text><text x="282" y="182" text-anchor="middle" font-size="12" fill="var(--ink)">弱い所から、形を知る</text><text x="14" y="243.0" text-anchor="start" font-size="13" fill="var(--coral)">コミュニ</text><text x="14" y="259.0" text-anchor="start" font-size="13" fill="var(--coral)">ケーション</text><path d="M130 247.0H147M147 222V272" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><path d="M147 222H164" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6"/><path d="M158.0 226.4L166 222L158.0 217.6" stroke="var(--ink)" stroke-width="2" fill="none"/><rect x="168" y="202" width="228" height="41" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="282" y="219" text-anchor="middle" font-size="13" fill="var(--ink)" font-weight="700">記号情報処理</text><text x="282" y="236" text-anchor="middle" font-size="12" fill="var(--ink)">作業をつなぐ側</text><path d="M147 272H164" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6"/><path d="M158.0 276.4L166 272L158.0 267.6" stroke="var(--ink)" stroke-width="2" fill="none"/><rect x="168" y="252" width="228" height="41" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="282" y="269" text-anchor="middle" font-size="13" fill="var(--ink)" font-weight="700">感情処理</text><text x="282" y="286" text-anchor="middle" font-size="12" fill="var(--ink)">話しても通じない所</text><text x="14" y="347.0" text-anchor="start" font-size="13" fill="var(--coral)">言葉が</text><text x="14" y="363.0" text-anchor="start" font-size="13" fill="var(--coral)">すれ違うわけ</text><path d="M130 351.0H147M147 326V376" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><path d="M147 326H164" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6"/><path d="M158.0 330.4L166 326L158.0 321.6" stroke="var(--ink)" stroke-width="2" fill="none"/><rect x="168" y="306" width="228" height="41" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="282" y="323" text-anchor="middle" font-size="13" fill="var(--ink)" font-weight="700">自我の発達段階</text><text x="282" y="340" text-anchor="middle" font-size="12" fill="var(--ink)">受け取られ方が変わる</text><path d="M147 376H164" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6"/><path d="M158.0 380.4L166 376L158.0 371.6" stroke="var(--ink)" stroke-width="2" fill="none"/><rect x="168" y="356" width="228" height="41" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="282" y="373" text-anchor="middle" font-size="13" fill="var(--ink)" font-weight="700">知識の境目</text><text x="282" y="390" text-anchor="middle" font-size="12" fill="var(--ink)">持っている知識の違い</text><text x="14" y="434.0" text-anchor="start" font-size="13" fill="var(--coral)">構想</text><path d="M130 430.0H147M147 430V430" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><path d="M147 430H164" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6"/><path d="M158.0 434.4L166 430L158.0 425.6" stroke="var(--ink)" stroke-width="2" fill="none"/><rect x="168" y="410" width="228" height="41" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="282" y="427" text-anchor="middle" font-size="13" fill="var(--ink)" font-weight="700">構想</text><text x="282" y="444" text-anchor="middle" font-size="12" fill="var(--ink)">湧いた像を組み立てる</text><text x="14" y="488.0" text-anchor="start" font-size="13" fill="var(--coral)">意思決定</text><path d="M130 484.0H147M147 484V484" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><path d="M147 484H164" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6"/><path d="M158.0 488.4L166 484L158.0 479.6" stroke="var(--ink)" stroke-width="2" fill="none"/><rect x="168" y="464" width="228" height="41" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="282" y="481" text-anchor="middle" font-size="13" fill="var(--ink)" font-weight="700">意思決定</text><text x="282" y="498" text-anchor="middle" font-size="12" fill="var(--ink)">どうするかを決める</text><text x="14" y="534.0" text-anchor="start" font-size="13" fill="var(--coral)">射程を広げる</text><text x="14" y="550.0" text-anchor="start" font-size="13" fill="var(--coral)">手がかり</text><path d="M130 538.0H147M147 538V538" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><path d="M147 538H164" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6"/><path d="M158.0 542.4L166 538L158.0 533.6" stroke="var(--ink)" stroke-width="2" fill="none"/><rect x="168" y="518" width="228" height="41" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="282" y="535" text-anchor="middle" font-size="13" fill="var(--ink)" font-weight="700">構造類似</text><text x="282" y="552" text-anchor="middle" font-size="12" fill="var(--ink)">営み一般へ広げて考える</text></svg></figure>

「実行者」「射程」には、まだほかのクラスを当てていません。

</details>

<details id="au-tdd"><summary>テスト駆動開発に当てると</summary>

進め方を、[テスト駆動開発](../reader/test-driven-development.html)の「プロパティ」に当てると、こうなります。

<div class="tablefit ks-stack">
<table><thead><tr><th>「プロパティ」</th><th>テスト駆動開発では</th><th>論を書くときは</th></tr></thead><tbody><tr><td>「先に置くもの」</td><td>どうなれば合っているかを書いたテスト</td><td><a href="../reader/uml.html">UML</a> の決まり</td></tr><tr><td>「駆動源」</td><td>先に置いたテストの結果</td><td>何をするかを言えない、つながりに名前が付かない、という食い違い。見つけたら文章を直す</td></tr><tr><td>「進み方」</td><td>一つずつ</td><td>一つのやり方、一本のつながりごと</td></tr></tbody></table>
</div>

</details>

<details id="au-test-uml"><summary>テストの中身 1 — UML のクラス図で、つながりを見る</summary>

心の現状分析手法の例です。一つのメソッドが、どのクラスにつながるかを書きます。つながりに名前が付かなければ、文章に戻ります。

<figure class="glow-card reader-figure" id="au-cls" data-zoom data-zoom-title="心の現状分析手法の、つながり"><p class="fig-title"><b>心の現状分析手法の、つながり</b></p><svg xmlns="http://www.w3.org/2000/svg" class="fig-compact fig-w30" viewBox="0 0 400 400" role="img" aria-label="クラス図。分析する人が、心の現状分析手法を行う。初期化するは、止観につながる。溶け込むは、共感・自他境界につながる。照らし合わせるは、エニアグラム・性格・自我の発達段階につながる。要因に分けるは、恐れの種類・心理的防衛機制につながる。力動で見るは、力動につながる。要因に分けるのつながりは、本文にはあるが、まだ印が無い"><rect x="6" y="6" width="150" height="34" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="81" y="28" text-anchor="middle" font-size="13" fill="var(--ink)">分析する人</text><path d="M81 40V68" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6"/><path d="M76.6 62.0L81 70L85.4 62.0" stroke="var(--ink)" stroke-width="2" fill="none"/><text x="92" y="60" text-anchor="start" font-size="12" fill="var(--ink)">行う</text><rect x="6" y="72" width="150" height="322" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><path d="M6 104H156" stroke="var(--navy)" stroke-width="1.2"/><text x="81" y="93" text-anchor="middle" font-size="13" fill="var(--ink)" font-weight="700">心の現状分析手法</text><text x="14" y="137" text-anchor="start" font-size="12" fill="var(--coral)">初期化する()</text><path d="M156 132H198" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6"/><path d="M192.0 136.4L200 132L192.0 127.6" stroke="var(--ink)" stroke-width="2" fill="none"/><rect x="202" y="108" width="192" height="48" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="298" y="127" text-anchor="middle" font-size="13" fill="var(--ink)" font-weight="700">止観</text><text x="298" y="146" text-anchor="middle" font-size="12" fill="var(--ink)">心の動きを静める</text><text x="14" y="195" text-anchor="start" font-size="12" fill="var(--coral)">溶け込む()</text><path d="M156 190H198" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6"/><path d="M192.0 194.4L200 190L192.0 185.6" stroke="var(--ink)" stroke-width="2" fill="none"/><rect x="202" y="166" width="192" height="48" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="298" y="185" text-anchor="middle" font-size="13" fill="var(--ink)" font-weight="700">共感・自他境界</text><text x="298" y="204" text-anchor="middle" font-size="12" fill="var(--ink)">自分か相手のものか分ける</text><text x="14" y="253" text-anchor="start" font-size="12" fill="var(--coral)">照らし合わせる()</text><path d="M156 248H198" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6"/><path d="M192.0 252.4L200 248L192.0 243.6" stroke="var(--ink)" stroke-width="2" fill="none"/><rect x="202" y="224" width="192" height="48" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="298" y="243" text-anchor="middle" font-size="13" fill="var(--ink)" font-weight="700">エニアグラム・性格</text><text x="298" y="262" text-anchor="middle" font-size="13" fill="var(--ink)" font-weight="700">・自我の発達段階</text><text x="14" y="311" text-anchor="start" font-size="12" fill="var(--coral)">要因に分ける()</text><path d="M156 306H198" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" stroke-dasharray="4 4"/><path d="M192.0 310.4L200 306L192.0 301.6" stroke="var(--ink)" stroke-width="2" fill="none"/><rect x="202" y="282" width="192" height="48" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5" stroke-dasharray="4 4"/><text x="298" y="301" text-anchor="middle" font-size="13" fill="var(--ink)" font-weight="700">恐れの種類</text><text x="298" y="320" text-anchor="middle" font-size="13" fill="var(--ink)" font-weight="700">・心理的防衛機制</text><text x="14" y="369" text-anchor="start" font-size="12" fill="var(--coral)">力動で見る()</text><path d="M156 364H198" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6"/><path d="M192.0 368.4L200 364L192.0 359.6" stroke="var(--ink)" stroke-width="2" fill="none"/><rect x="202" y="340" width="192" height="48" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="298" y="359" text-anchor="middle" font-size="13" fill="var(--ink)" font-weight="700">力動</text><text x="298" y="378" text-anchor="middle" font-size="12" fill="var(--ink)">→ 状態遷移モデル</text></svg></figure>

点線は、文章にはあるけれど、ページどうしの線にはまだしていない所です。「照らし合わせる」の先をたどると、芋づるのようにつながっています。

<figure class="glow-card reader-figure" id="au-imo" data-zoom data-zoom-title="「照らし合わせる」の先の、つながり"><p class="fig-title"><b>「照らし合わせる」の先の、つながり</b></p><svg xmlns="http://www.w3.org/2000/svg" class="fig-compact fig-w30" viewBox="0 0 400 470" role="img" aria-label="照らし合わせるの、芋づるのつながり。照らし合わせるは、エニアグラム・性格・自我の発達段階につながる。恐れの種類は、穴の分け方として、エニアグラムにつながる。恐れの種類は、穴に触れると働く、性格は、防衛の傾向とも言える、自我の発達段階は、守り方が段階で違う、として、どれも心理的防衛機制につながる。恐れと囚われの状態遷移モデルは、守っている状態で、心理的防衛機制につながり、恐れ・囚われ・耐性・圧・支えの五つのプロパティを持つ"><rect x="110" y="6" width="180" height="36" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="200" y="29" text-anchor="middle" font-size="13" fill="var(--coral)">照らし合わせる()</text><path d="M200 42V62M66 62H334" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><path d="M66 62V82" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><path d="M61.6 76.0L66 84L70.4 76.0" stroke="var(--ink)" stroke-width="2" fill="none"/><rect x="6" y="86" width="120" height="38" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="66" y="110" text-anchor="middle" font-size="13" fill="var(--ink)" font-weight="700">エニアグラム</text><path d="M200 62V82" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><path d="M195.6 76.0L200 84L204.4 76.0" stroke="var(--ink)" stroke-width="2" fill="none"/><rect x="140" y="86" width="120" height="38" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="200" y="110" text-anchor="middle" font-size="13" fill="var(--ink)" font-weight="700">性格</text><path d="M334 62V82" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><path d="M329.6 76.0L334 84L338.4 76.0" stroke="var(--ink)" stroke-width="2" fill="none"/><rect x="274" y="86" width="120" height="38" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="334" y="110" text-anchor="middle" font-size="13" fill="var(--ink)" font-weight="700">自我の発達段階</text><path d="M66 182V128" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><path d="M70.4 134.0L66 126L61.6 134.0" stroke="var(--ink)" stroke-width="2" fill="none"/><text x="76" y="158" text-anchor="start" font-size="12" fill="var(--ink)">穴の分け方</text><rect x="6" y="182" width="120" height="38" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="66" y="206" text-anchor="middle" font-size="13" fill="var(--ink)" font-weight="700">恐れの種類</text><path d="M66 220V312H118" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><path d="M112.0 316.4L120 312L112.0 307.6" stroke="var(--ink)" stroke-width="2" fill="none"/><text x="76" y="262" text-anchor="start" font-size="12" fill="var(--ink)">穴に触れると</text><text x="76" y="278" text-anchor="start" font-size="12" fill="var(--ink)">働く</text><path d="M200 124V290" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><path d="M195.6 284.0L200 292L204.4 284.0" stroke="var(--ink)" stroke-width="2" fill="none"/><text x="208" y="206" text-anchor="start" font-size="12" fill="var(--ink)">防衛の傾向</text><text x="208" y="222" text-anchor="start" font-size="12" fill="var(--ink)">とも言える</text><path d="M334 124V312H282" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><path d="M288.0 307.6L280 312L288.0 316.4" stroke="var(--ink)" stroke-width="2" fill="none"/><text x="326" y="262" text-anchor="end" font-size="12" fill="var(--ink)">守り方が</text><text x="326" y="278" text-anchor="end" font-size="12" fill="var(--ink)">段階で違う</text><rect x="122" y="294" width="156" height="38" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="200" y="318" text-anchor="middle" font-size="13" fill="var(--ink)" font-weight="700">心理的防衛機制</text><path d="M200 384V336" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><path d="M204.4 342.0L200 334L195.6 342.0" stroke="var(--ink)" stroke-width="2" fill="none"/><text x="210" y="364" text-anchor="start" font-size="12" fill="var(--ink)">守っている状態</text><rect x="60" y="384" width="280" height="76" style="fill:var(--white);stroke:var(--coral)" stroke-width="2.4"/><path d="M60 418H340" stroke="var(--coral)" stroke-width="1.2"/><text x="200" y="407" text-anchor="middle" font-size="13" fill="var(--ink)" font-weight="700">恐れと囚われの状態遷移モデル</text><text x="200" y="445" text-anchor="middle" font-size="13" fill="var(--ink)">恐れ・囚われ・耐性・圧・支え</text></svg></figure>

</details>

<details id="au-test-code"><summary>テストの中身 2 — 疑似コードで、受け渡しを見る</summary>

どのメソッドが何を受け取り、何を次へ渡すかを書きます。渡すものが決まらなければ、文章に戻ります。

```
心の現状分析手法
 分析する(出来事, 心, 相手)
  # 心は、見る側の心
  ずれ ＝ 初期化する(心)
  # 自他境界：だれのものか
  もし 相手を見るなら
   分け方 ＝
    溶け込む(相手, ずれ)
  自分を見るなら
   分け方 ＝ 自分のもの
  # 候補は、一つに限らない
  恐れ, 囚われ ＝
   照らし合わせる
    (出来事, 分け方)
  耐性, 圧, 支え ＝
   要因に分ける
    (出来事, 恐れ, 囚われ)
  # 五つは、状態遷移モデルの
  # プロパティ
  見立て ＝ 力動で見る
   (恐れ, 囚われ,
    耐性, 圧, 支え)
  返す 見立て

 # 書かれていないことは
 # 「読めない」のまま渡す
```

</details>

<details id="au-test-items"><summary>テストの中身 3 — 文章と食い違わないかを見る</summary>

疑似コードを、動くコードにもして、14 の項目で文章と比べました。2026 年 12 月 31 日の時点で、全部通っています。おもなものは次のとおりです。

- 手順の名前・順番・次へ渡すもの・確かめる問いが、ページの表と同じか
- 行う人と、メソッドを向ける先が、クラス図と同じか
- 自分の心を見るときは、「溶け込む」を飛ばすか
- 呼び出しているやり方が、それぞれのページに書いてあるか
- 『走れメロス』の場面を通すと、ページの例と同じ状態の名前になるか

書いてみて、一枚のページだけでは決まらない所が二つ見つかりました。つながる先のクラスをたどると、手がかりがありました。

- 自分の心を見るとき、「照らし合わせる」に何を渡すか：[自他境界](../reader/self-other-boundary.html)の「メソッド」に、自分のものか、相手のものかを分ける、がある。自分を見るときは、「自分のもの」を渡すと読める
- 要因の表に、「支え」の行が無い：恐れと囚われの状態遷移モデルの「プロパティ」に、「支え」（人や機会などの、外の資源）がある

どちらも Claude の読みで、元のページにはまだ書き足していません。

テストが通っても、正しいという証拠にはなりません。文章どうしが食い違っていない、と言えるだけです。

</details>

## 試しのデータ

<!--OPEN-->

「今すぐ」の章で触れた、『葬送のフリーレン』の試しのデータです。2026 年 12 月 31 日に、別々の会話で二回行いました。使ったのは、題の上の帯に名前のある Claude です。

<!--UML:results AI に任せる仕事の試し | 二回だけの小さな試しで、どの場面でも同じになる証拠ではない-->

<div class="tablefit ks-stack">
<table><thead><tr><th>試したこと</th><th>二回ともそろった</th><th>違った</th></tr></thead><tbody><tr><td>『葬送のフリーレン』第 1 話の葬式の場面から、心のいまを読む</td><td>いまの状態は「抱えている」。囚われと耐性の強さは「読めない」。次に動く鍵は、旅での人との関わり</td><td>動きうる先の三つめ。一回めは「揺れている」に戻る、二回めは守りが続く</td></tr></tbody></table>
</div>

一回めの答えの一部です。

<div class="tablefit ks-stack">
<table><thead><tr><th>見る所</th><th>AI の読み</th></tr></thead><tbody><tr><td>恐れ（守ろうとしているもの）</td><td>「はっきりとは読めない。悔やみ方からは、「大切な相手を知らないまま失うこと」が候補になる。」</td></tr><tr><td>囚われ（守りの強さ）</td><td>「葬式ではじめ表情を変えなかったことは、守りとも、まだ実感がなかっただけとも読める。」</td></tr><tr><td>圧（外からかかる負荷）</td><td>「ヒンメルの死。人間の寿命は短く、もう本人を知ることはできない。」</td></tr><tr><td>いまの状態</td><td>「「抱えている」寄り。「なぜもっと知ろうとしなかったのか」という問いを、打ち消さずに持ったまま動こうとしている。」</td></tr></tbody></table>
</div>

<!--FIGURE:ai-use-2months-uml-->

使い方の流れは、次の図のとおりです。

<details id="au-flow-read" data-peek hidden><summary>図の読み方：うまく言えない現場を、物語に置きかえる</summary>

- **赤い所**：うまく言えない様子が、物語の場面になり、本人への問いになって戻ってくる。
- **紺の人**：現場にいる人。現場のことは、AI に渡さない。
- **下の段**：人がすることと、AI がすること。

</details>

<figure class="glow-card reader-figure" id="au-flow" data-zoom data-zoom-title="うまく言えない現場を、物語に置きかえる"><p class="fig-title"><b>うまく言えない現場を、物語に置きかえる</b> <a class="info-i" href="#au-flow-read" aria-label="図「うまく言えない現場を、物語に置きかえる」の読み方"></a></p><svg xmlns="http://www.w3.org/2000/svg" class="fig-compact fig-w30" viewBox="0 0 400 420" role="img" aria-label="四つの絵。はじめに、二人のあいだに、うまく言えない様子がある。1『葬送のフリーレン』など、似た物語の場面を思い出す。2 物語だけを AI に貼ると、AI が恐れ・囚われ・耐性・圧・支えを読む。3 返ってきた読みを現場と見比べ、「何が気がかり？」のような問いを持って、本人に会いに行く。人は、選ぶ・見比べる・決める。AI は、読む・問いを挙げる。人から AI へ渡るのは物語、AI から人へ返るのは読みと問い"><text x="6" y="18" text-anchor="start" font-size="13" fill="var(--ink)">はじめ　うまく言えない様子</text><circle cx="46" cy="96" r="9" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><path d="M31 126V121Q31 109 46 109Q61 109 61 121V126Z" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><circle cx="132" cy="96" r="9" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><path d="M117 126V121Q117 109 132 109Q147 109 147 121V126Z" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><path d="M62 66c-6 -14 12 -22 18 -10c4 -16 26 -12 22 2c14 -8 24 10 8 16c-4 12 -22 10 -22 0c-8 10 -24 6 -26 -8c10 -8 24 2 16 8M82 64c8 -10 20 0 10 8" fill="none" stroke="var(--coral)" stroke-width="1.7" stroke-linecap="round"/><path d="M172 96L204 96" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><path d="M198 92L204 96L198 100" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><text x="214" y="18" text-anchor="start" font-size="13" fill="var(--ink)">1　似た場面を思い出す</text><rect x="268" y="34" width="70" height="96" rx="4" style="fill:var(--white);stroke:var(--coral)" stroke-width="1.5"/><path d="M276 46H330M276 55H330M276 64H320M276 73H330M276 82H330M276 91H320M276 100H330M276 109H330" stroke="var(--ink)" stroke-opacity=".35" stroke-width="2" fill="none"/><text x="303" y="148" text-anchor="middle" font-size="13" fill="var(--ink)">『葬送のフリーレン』など</text><path d="M303 158V176H92V190" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><path d="M88 184L92 190L96 184" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><text x="6" y="212" text-anchor="start" font-size="13" fill="var(--ink)">2　物語だけを、AI に貼る</text><rect x="8" y="240" width="38" height="50" rx="4" style="fill:var(--white);stroke:var(--coral)" stroke-width="1.5"/><path d="M16 252H38M16 261H38M16 270H28" stroke="var(--ink)" stroke-opacity=".35" stroke-width="2" fill="none"/><path d="M52 265L72 265" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><path d="M66 261L72 265L66 269" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><rect x="80" y="228" width="104" height="74" rx="8" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="132" y="250" text-anchor="middle" font-size="13" fill="var(--ink)">AI が読む</text><text x="132" y="270" text-anchor="middle" font-size="12" fill="var(--ink)">恐れ・囚われ</text><text x="132" y="288" text-anchor="middle" font-size="12" fill="var(--ink)">耐性・圧・支え</text><path d="M190 265L212 265" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><path d="M206 261L212 265L206 269" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><text x="214" y="212" text-anchor="start" font-size="13" fill="var(--ink)">3　見比べて、会いに行く</text><path d="M234 226H348Q356 226 356 234V246Q356 254 348 254H268L262 263L256 254H234Q226 254 226 246V234Q226 226 234 226Z" style="fill:var(--white);stroke:var(--coral)" stroke-width="1.5"/><text x="291" y="245" text-anchor="middle" font-size="13" fill="var(--ink)">何が気がかり？</text><circle cx="262" cy="276" r="9" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><path d="M247 306V301Q247 289 262 289Q277 289 277 301V306Z" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><circle cx="350" cy="276" r="9" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><path d="M335 306V301Q335 289 350 289Q365 289 365 301V306Z" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><path d="M6 326H394" stroke="var(--ink)" stroke-opacity=".3" stroke-width="1" fill="none"/><text x="6" y="348" text-anchor="start" font-size="13" fill="var(--ink)">人と AI で、することを分ける</text><rect x="6" y="360" width="150" height="50" rx="8" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="81" y="380" text-anchor="middle" font-size="13" fill="var(--ink)">人</text><text x="81" y="399" text-anchor="middle" font-size="12" fill="var(--ink)">選ぶ・見比べる・決める</text><rect x="244" y="360" width="150" height="50" rx="8" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="319" y="380" text-anchor="middle" font-size="13" fill="var(--ink)">AI</text><text x="319" y="399" text-anchor="middle" font-size="12" fill="var(--ink)">読む・問いを挙げる</text><path d="M162 376L238 376" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><path d="M232 372L238 376L232 380" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><path d="M238 396L162 396" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><path d="M168 392L162 396L168 400" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><text x="200" y="370" text-anchor="middle" font-size="12" fill="var(--ink)">物語</text><text x="200" y="413" text-anchor="middle" font-size="12" fill="var(--ink)">読みと問い</text></svg></figure>

頼み方は、次のとおりです。

```
次のページの手法で、下の場面の人の心のいまを見てください。
・恐れ、囚われ、耐性、圧、支えの五つに分け、書かれていないことは「読めない」とする
・いまの状態を一つ置き、これから動きうる先を二つ以上挙げる
・仕事の場で、似た様子の人に出会ったとき、本人に確かめたいことを三つ挙げる

https://uminomae.github.io/project-design-theory/reader/psyche-asis-loop.html

場面：（ここに、物語の文章かあらすじを貼る）
```

- **貼ったもの**：第 1 話のあらすじの記事で出来事を確かめ、Claude が短く書き直したもの。原作の文章は使っていません。答えの引用は、一回めからです
- **渡し方**：頼み方の中の URL のページは、本文を文字にして一緒に渡しました。Claude Code の会話で行い、このサイトを作る作業用の決まりも読み込まれていました。ふつうのチャットの画面では、まだ試していません
- **このサイトの前の読みとの違い**：前の読みは、葬儀を「揺れている」、その後の旅を「抱えている」に置いています。今回の答えは、旅を決めた時点を見ています
- **だれの案か**：「心の現状分析手法」の五つの見方は pjdhiro のやり方で、五つに書き出す表と、状態の当てはめは Claude の案です

まだ確かめていないことは、三つあります。

- 実際の職場で、物語から出た読みと、本人の答えがどのくらい合うか
- あまり知られていない作品でも、手がかりが同じようにそろうか
- 人に会う前や、変更を伝える前の用意に、役に立つか

## 出典

<!--OPEN-->

- 山田鐘人（原作）・アベツカサ（作画）『葬送のフリーレン』。第 1 話の出来事は「[アニメ『葬送のフリーレン』1話あらすじ・感想](https://ciatr.jp/topics/326191)」（ciatr）で確かめました
- [心の現状分析手法（私の場合）](../reader/psyche-asis.html)
- [心の動きを、状態の移り変わりで見る（私の場合）](../reader/psyche-asis-loop.html)
- [二つの物語で、心の状態の移り変わりを見る](../reader/state-loop-cases.html)
- [創造の現状分析フレームワークとは](../reader/creation-framework.html)
- [メタデザインとは](../reader/metadesign.html)
- [AI に OJT](ai-ojt.html)
