# プロジェクトマネジメントとは

<div class="reader-lead glow-card" id="pm-gist"><span class="reader-lead__label">ざっくりいうと</span>
<p>このページは、pjdhiro の依頼で Claude が出典を調べ、プロジェクトマネジメントという概念を、専門の団体の定義を並べて解説しています。</p>
<p>問い：プロジェクトマネジメントとは、何でしょうか。</p>
<p>今のところの答え：団体の定義は、プロジェクトの要求や目的を満たすことを目指す点でそろい、そこへ何を当てるかで分かれます。</p>
<p>骨格：何に届くことを目指すかから始め、何を当てるか、進め方をどう選ぶかを経て、段階による受け取られ方へと進みます。</p>
</div>

プロジェクトデザインの全体の中での、この語の置き場は、概論にあります。

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="susumekata.html#ps-pm">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">プロジェクトデザイン論の目次：プロジェクトマネジメントとは</span><span class="reader-linkcard__sub">プロジェクトマネジメントという語の、プロジェクトデザインの中での置き場。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/susumekata.html#ps-pm</span></span>
</a>
</div>

<p class="reader-summary__title">概要</p>

<p class="reader-lead"><span class="reader-lead__label">問い</span>プロジェクトマネジメントとは、何でしょうか。</p>

<div class="reader-lead"><span class="reader-lead__label">今の答え</span>
専門の団体と方法論の持ち主の定義（PMI・APM・AXELOS と、PMAJ が広める P2M）を並べると、届く先は、どれも、プロジェクトの要求や目的を満たすことです。合意した条件の中で、と書くのは APM です。

分かれるのは、何を当てるかです。知識・技能・道具・技法やプロセス・方法を当てると書く定義と、計画し、任せ、見守り、関わる人の意欲を引き出す働きや、チームを組んで成果を得る実践の能力を書く定義があります。

進め方は一つに決まっておらず、[プロジェクト](project.html)に合わせて選び、仕立てるものだ、と PMI・APM・AXELOS は書いています。このページは、それを受けて、プロジェクトマネジメントを次のように一旦定義します。
</div>

<p class="reader-lead" id="pm-definition"><span class="reader-lead__label">一旦の定義</span>プロジェクトマネジメントとは、期限のある取り組みに、知識と技法と人の力を当てて、合意した目的と条件のもとで成果を得る営みです。</p>
<!--UML:class プロジェクトマネジメント-->
<!--UML:wip プロパティ | 名の無い線 1 本-->
<!--UML:wip メソッド | 確認待ち-->
<!--UML:attr 対象 | プロジェクト（期限のある取り組み）-->
<!--UML:assoc プロジェクト | 知識と技法と人の力を当てる、期限のある取り組み | プロジェクトマネジメント.対象-->
<!--UML:attr 当てるもの | 知識と技法と人の力-->
<!--UML:attr 届く先 | 合意した目的と条件のもとの成果-->
<!--UML:op マネジメントする | 知識と技法と人の力を当てて、合意した目的と条件のもとで成果を得る-->

<!--FIGURE:project-management-definition-->

<details><summary>要点 — 定義・このページの視点・効く条件</summary>

🚧 工事中です。

</details>

## 何に届くことを目指すのか

<!--OPEN-->

プロジェクトマネジメントには、実務の知識を体系にまとめ、資格を出している専門の団体や、方法論の持ち主があります。ここでは、その四つが出している定義を参照し、どう書かれているかを並べます。

<details><summary>参照した四つ</summary>

- **PMI**（Project Management Institute）：アメリカに本部を置く専門家の団体。知識体系の手引き「PMBOK ガイド」を出している。
- **APM**（Association for Project Management）：イギリスの専門家の団体。知識体系「APM Body of Knowledge」を出している。
- **AXELOS**：イギリスの方法論「PRINCE2」を持つ会社。2021 年に PeopleCert が買収した。
- **P2M**：日本で 2001 年にまとめられた知識体系。経済産業省の委託を受けたエンジニアリング振興協会の委員会が開発し、日本プロジェクトマネジメント協会（PMAJ）が、そのあと広め、改訂しています。PMAJ は、2002 年に認証を受けたプロジェクトマネジメント資格認定センター（PMCC）が名前を変え、日本プロジェクトマネジメント・フォーラム（JPMF）と統合して、2005 年に発足しました。P2M を広める仕事は、PMCC のころからしていました（[協会の沿革](https://www.pmaj.or.jp/kyoukai/enkaku.html)）。

</details>
<!--UML:genset 言い方 | PMI・APM・AXELOS・P2M・このサイトの一旦の定義 | このサイトの一旦の定義-->

<div class="ps-sub">

**届く先**<br>PMI は、プロジェクトの要求を満たすこと、と書いています。APM は、合意した条件の中で、受け入れの基準に沿って、プロジェクトの目的を達成すること、と書いています。AXELOS も、プロジェクトの目的を達成すること、と書いています。作るものへの要求を集めて書き表す仕事は、「[要件定義とは](requirements-definition.html)」で見ています。

**見ていく面**<br>AXELOS は、管理する面として、時間・費用・範囲・品質・リスク・ベネフィット・持続可能性を挙げています。
<!--UML:attr 見ていく面 | 時間・費用・範囲・品質など-->

**日々のマネジメントとの違い**<br>APM は、プロジェクトマネジメントには、限られた期間と予算に縛られた最後の成果物がある、と書き、最後の成果物と限られた期間があることが、続いていく日々のマネジメントとの違いだ、と書いています。

</div>
<!--UML:distinct 日々のマネジメント | 成果物と期間が限られる-->

## 何を当てるのか

<!--OPEN-->

<div class="ps-sub">

**知識と技法**<br>PMI は、知識・技能・道具・技法を当てる、と書いています。APM は、知識体系の第 8 版の定義で、プロセス・方法・技能・知識・経験を当てる、と書いています。

**人を組み、動かす働き**<br>AXELOS は、プロジェクトのあらゆる面を計画し、任せ、見守り、制御することに加えて、関わる人の意欲を引き出すことを挙げています。P2M は、期限のあるチームを組み、専門の職能を使って確かな成果を得る実践の能力を、プロジェクトに当てること、と書いています。

</div>

<details><summary>団体は、プロジェクトマネジメントをどう定義しているか（原文と出典）</summary>

<p class="ps-def-head"><strong>PMI</strong>：知識・技能・道具・技法をプロジェクトの活動に当てて、プロジェクトの要求を満たすこと。</p>

原文は "Project management is the application of knowledge, skills, tools, and techniques to project activities to meet project requirements." です。

出典：PMI「What is Project Management?」（[Wayback の 2026-10-30 の記録](https://web.archive.org/web/20261030212850/https://www.pmi.org/about/what-is-project-management)で本文を確認）。

<p class="ps-def-head"><strong>APM</strong>：プロセス・方法・技能・知識・経験を当てて、合意した条件の中で、受け入れの基準に沿ってプロジェクトの目的を達成すること。</p>

APM の頁は、この定義を知識体系（APM Body of Knowledge）第 8 版から引いています。原文は "Project management is the application of processes, methods, skills, knowledge and experience to achieve specific project objectives according to the project acceptance criteria within agreed parameters." です。続けて、プロジェクトマネジメントには、限られた期間と予算に縛られた最後の成果物がある、と書き、最後の成果物と限られた期間があることが、続いていく日々のマネジメントとの違いだ、と書いています（"A key factor that distinguishes project management from just 'management' is that it has this final deliverable and a finite timespan"）。

出典：APM「What is project management?」（[APM の公式の頁](https://www.apm.org.uk/resources/what-is-project-management/#:~:text=Project%20management%20is%20the%20application)で本文を確認。2026-11-29 に開いた）。

<p class="ps-def-head"><strong>AXELOS の解説の頁</strong>：プロジェクトのあらゆる面を計画し、任せ、見守り、制御し、関わる人の意欲を引き出して、プロジェクトの目的を達成すること。</p>

原文は "Project management involves the planning, delegating, monitoring and controlling of all aspects of the project, and motivating those involved to achieve the project objectives." です。同じ頁は、その前に、新しい取り組みや変化を組織の中で始め、計画し、実行し、管理するための、決まったプロセスと原則を当てる専門の領域だ、とも書いています。管理する面には、時間・費用・範囲・品質・リスク・ベネフィット・持続可能性を挙げています。PRINCE2（2017 年版）の用語集も、ほぼ同じ言い方で、時間・費用・品質・範囲・ベネフィット・リスクについて期待される目標の中で目的を達成すること、と書いています（原文は "The planning, delegating, monitoring and control of all aspects of the project, and the motivation of those involved, to achieve the project objectives within the expected performance targets for time, cost, quality, scope, benefits and risk."）。

出典：AXELOS「What is Project Management?」（AXELOS は PRINCE2 を持つ会社で、2021 年に PeopleCert が買収した。今の PRINCE2 の版は PeopleCert が案内している。[Wayback の 2024-02-22 の記録](https://web.archive.org/web/20240222021124/https://www.axelos.com/certifications/prince2/what-is-project-management#:~:text=Project%20management%20involves)で本文を確認）／AXELOS「PRINCE2 2017 Glossary」（[AXELOS のサイトに置かれていた PDF の Wayback の記録](https://web.archive.org/web/20190410083024/https://www.axelos.com/getmedia/cdd7695c-9895-4d15-8f3f-2a014a231303/PRINCE2-2017-Glossary.aspx)で本文を確認。project management の項は p.12）。

<p class="ps-def-head"><strong>P2M（日本プロジェクトマネジメント協会）</strong>：特定の使命を果たすために期限のあるチームを組み、専門の職能を使って公正な手段で効率よく効果的に進め、確かな成果を得る実践の能力を、プロジェクトに当てること。</p>

P2M は、日本でまとめられたプロジェクトとプログラムのマネジメントの体系です。原文は「プロジェクトマネジメント（Project Management）とは、特定ミッションを達成するために有期的なチームを編成して、プロジェクトマネジメントの専門職能を駆使して、プロジェクトを公正な手段で効率的・効果的に遂行して、確実な成果（Deliverables）を獲得する実践的能力（Capability）をプロジェクトに適用することである。」です。

出典：日本プロジェクトマネジメント協会「ミニ動画講座パンフレット」（[協会の公開 PDF](https://pmaj.or.jp/p2m/pdf/pamphlet_06.pdf) の「プロジェクトマネジメントの定義」の段で本文を確認。講座のテキストは P2M の体系の要約とされている。P2M のガイドブックの本文は確かめていない）。

</details>

## 進め方は、どう選ぶとされているか

<!--OPEN-->

PMI・APM・AXELOS は、どれも、進め方は一つに決まっておらず、プロジェクトに合わせて選ぶものだ、と書いています。
<!--UML:attr 進め方 | プロジェクトに合わせて選び、仕立てる-->

<div class="tablefit cols-3">

| 団体 | 挙げている型や原則 | どう選ぶか |
|---|---|---|
| PMI | 予測型・適応型・二つを組み合わせる型 | プロジェクトの固有の必要に合わせて仕立てる。どれを選ぶかは、進める人たちが決める |
| APM | 直線型・反復型・組み合わせ型と、増分型・進化型 | 求める成果と、見込まれる不確かさ・新しさ・どこまでリスクを取るかによる。どこにでも通じる最善の進め方は無い |
| AXELOS | PRINCE2 の原則の一つ「プロジェクトの環境に合わせて仕立てる」 | 好きな所だけを選んで使うのではなく、プロジェクトの複雑さに合わせて整える |

</div>

<details><summary>詳しく — 三つの団体は、進め方の選び方をどう書いているか</summary>

**PMI**<br>どのプロジェクトも、その固有の必要に合わせて進め方を仕立てる（tailor）必要がある、と書いています。そのうえで、プロジェクトマネジャーがよく頼る主な三つの型を挙げています。

要求が初めからはっきりしていて変わりにくいときに向く予測型（最初の要求にもとづく詳しい計画を重んじ、一つの段階を終えてから次へ進む、伝統的な形に従う）、要求が不確かで途中で変わりそうなときに向く適応型（繰り返し少しずつ作り、変化に合わせる）、二つを組み合わせる型です。どの型にも良さがあり、どれを選ぶかはプロジェクトを進める人たちが決めることだ、と書いています。

PMBOK ガイドも、2021 年の第 7 版で、12 の原則と八つの実践の領域を示す形に変わり、進め方とプロセスの仕立て（テーラリング）に一つの部を当てています。
<!--UML:attr 進め方の型 | 予測型・適応型・組み合わせ（PMI）。直線型・反復型（アジャイル）・組み合わせ型（APM）-->

**APM**<br>プロジェクトの流れ（ライフサイクル）の型として、段階を順に進める直線型（ウォーターフォール）、利用者の声を受けて段階を繰り返す反復型（[アジャイル](agile.html)）、型の要素を合わせて新しい型をつくる組み合わせ型（ハイブリッド）を挙げ、ほかに、小さな納入を重ねて目指す状態に近づく増分型と、利用者の声を受けて大きな移り変わりを重ねる進化型も挙げています。

組み合わせの例は、不確かさのいちばん大きい初めの要求の把握に反復型を使い、そのあとの展開に増分型や順に進める型を使うことです。どれを使うかは、求める成果と、見込まれる不確かさ・新しさ・どこまでリスクを取るかによる、と書いています。どこにでも通じる最善の進め方は無く、実際には、型の特徴を組み合わせることが多い、とも書いています。
<!--UML:constraint どこにでも通じる最善の型と読まない-->

**AXELOS**<br>方法論 PRINCE2 の原則の一つに、プロジェクトの環境に合わせて仕立てること（Tailor to suit the project environment）を置いています。

2017 年の改訂を説明した AXELOS の記事は、仕立てるとは、好きな所だけを選んで使うことではなく、PRINCE2 をプロジェクトの複雑さに合わせて整えることだ、としています。

手引きの本体は、プロジェクトの環境・規模・複雑さ・重要さ・チームの力量・リスクに合わせて、使う方法そのものと、管理の仕方（報告やレビューの頻度と、どこまで正式に行うかなど）を整えることを、仕立ての目的に挙げています。
<!--UML:constraint 仕立てを、好きな所だけ選ぶと読まない-->

</details>

<details><summary>出典（進め方の選び方）</summary>

出典：PMI「What is Project Management?」（[Wayback の 2026-10-30 の記録](https://web.archive.org/web/20261030212850/https://www.pmi.org/about/what-is-project-management)で本文を確認。進め方の節の "each one needs to be tailored according to its unique needs" と "one of three primary approaches"、予測型・適応型・組み合わせの型の段）／PMI「PMBOK Guide」の紹介の頁（[Wayback の 2021-10-01 の記録](https://web.archive.org/web/20211001193133/https://www.pmi.org/pmbok-guide-standards/foundational/pmbok)。"12 principles of project management and eight project performance domains"、"an entire section devoted to tailoring the development approach and processes"）。PMBOK ガイドの本文は販売されているもので（PMI の会員は PDF を追加の費用なしで入手できる）、このページでは確かめていません。

APM「What is a project management life cycle?」（[APM の公式の頁](https://www.apm.org.uk/resources/what-is-project-management/what-is-a-life-cycle/)で本文を確認。2026-12-04 に開いた。"Linear (waterfall) life cycles"・"Iterative (agile) life cycles"・"Hybrid life cycles" の段と、"depending on the desired outputs, benefits and outcomes and the expected uncertainty, novelty and risk appetite"、"There is no universal best approach"）。

AXELOS『PRINCE2 Agile』の原則の表（[AXELOS の公開の頁](https://publications.axelos.com/PRINCE2Agile2016/content.aspx?showNav=true&expandNav=true&page=PRA_46)。"Tailor to suit the project environment"）／AXELOS「PRINCE2 2017 Update: balancing minimum requirements and tailoring」（[AXELOS の頁](https://www.axelos.com/news/blogs/september-2017/prince2-2017-balancing-min-requirements-tailoring)。仕立ては "pick and mix" ではなく "tuning PRINCE2 to meet the complexity of your project" であること）／AXELOS (2017) *Managing Successful Projects with PRINCE2*, 2017 Edition, TSO（§3.7「Tailor to suit the project」。"PRINCE2 is tailored to suit the project environment, size, complexity, importance, team capability and risk." と、仕立ての目的の二つ〔使う方法が合っていること、管理が合っていること〕。2026-12-05 に本文で確認）。今の版の PRINCE2 7 の原則の書き方は、このページでは確かめていません。P2M は、公開の資料で、進め方の選び方の記述を見つけられていません。

</details>

## プロジェクトマネジメントという語は、どこから来たか

<!--CP:origin-->
<!--OPEN-->

🚧 工事中です。

## なぜ、プロジェクトマネジメントという語が切り出されたのか

<!--CP:why-cut-out-->
<!--OPEN-->

🚧 工事中です。

## プロジェクトマネジメントの陰に隠れる細かな事柄

<!--CP:shadow-details-->
<!--OPEN-->

🚧 工事中です。

## やり方

<!--CP:howto-->
<!--OPEN-->

- **マネジメントする**：知識と技法と人の力を当てて、合意した目的と条件のもとで成果を得る。

どの順で何をするかは、🚧 工事中です。

## 段階によって、どう受け取られうるか

<!--CP:stage-reception-->
<!--OPEN-->

同じ「プロジェクトマネジメント」の語も、受け取る人の発達の段階によって、違うものに聞こえるのかもしれません。

ここからは、このページの推測です。推測の根拠にした、発達の研究者クック＝グロイターの記述と、行ごとに一対で並べます。

段階ごとの特徴の全体は「<a href="stage-descriptions.html#stage-features" data-peek-remote>段階の特徴</a>」に、同じ言葉が段階で違って受け取られる、という見方がプロジェクトの話にどう関わるかは「[プロジェクトデザイン論の目次](susumekata.html#ps-words)」の章「プロジェクトの言葉は、なぜすれ違うのか」にあります。
<!--UML:assoc プロジェクトデザイン論 | 全体の中の語の置き場-->

<div id="pm-stages" data-peek-title="「プロジェクトマネジメント」の受け取られ方">

<!--WORD-TABLE:susumekata-pm-->

</div>

出典：[Cook-Greuter (2013)](https://web.archive.org/web/20140928135208/http://www.cook-greuter.com/Cook-Greuter%209%20levels%20paper%20new%201.1%2714%2097p%5B1%5D.pdf) "Nine Levels of Increasing Embrace in Ego Development: A Full-Spectrum Theory of Vertical Growth and Meaning Making"（著者が公開した刊行前の稿。本文で確認）。頁はこの稿の刷りの頁。

## 保持論点

<!--CP:open-questions-->
<!--OPEN-->

🚧 工事中です。

## このページについて

<!--CP:how-made-->
<!--OPEN-->

🚧 工事中です。
