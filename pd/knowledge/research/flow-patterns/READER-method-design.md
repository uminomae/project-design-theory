# プロジェクトの進め方をデザインする

<div class="reader-lead glow-card" id="mg-gist"><span class="reader-lead__label">ざっくりいうと</span>
<p>このページは、pjdhiro の依頼で Claude が手法の論文を調べ、プロジェクトをデザインする人が、進め方を状況に合わせて選び、組むやり方を書いています。</p>
<p>問い：プロジェクトの進め方（管理手法）は、どう選び、どう組めばよいのでしょうか。</p>
<p>今のところの答え：状況を環境と人の両方から見立て、手法を部品ごとに組み合わせ、進めながら直します。</p>
<p>骨格：四つの手順を先に置きます。そのあと、手法の系譜と組み合わせる見方で候補を知り、環境・生産の形・人・合意・測り方の面で状況を見立て、分析の枠組みの使いどころへ進みます。</p>
</div>

<p class="reader-summary__title">概要</p>

<p class="reader-lead"><span class="reader-lead__label">問い</span>プロジェクトデザインで、プロジェクトの進め方（管理手法）は、どう選び、どう組めばよいのでしょうか。</p>

<div class="reader-lead"><span class="reader-lead__label">今の答え</span>
このページでは、進め方をデザインすることを、プロジェクトの作業を、どの区切りで、どんな計画と決まりで、誰が決めて進めるかを、そのプロジェクトの状況に合わせて選び、組み、進めながら直していくこと、と置きます。手法の系譜を見ると、計画を先に立てる工夫と、くり返して少しずつ作る工夫は早くから並んでいて、後から出た手法ほど良い、とは読めません。いくつかの論文は、一つの手法で通すより、組み合わせることを勧めています。調査でも、多くの現場が組み合わせて使っていました。ただ、どの状況ならどの組み合わせ、という確かな規則は、このページで読んだ論文の上では、まだ立っていません。手法を出した論文や、手法を調べた論文の多くは、手法が向く場の条件を書いています。その条件には、要求の変わりやすさ・規模・高い確かさが要るかのような環境の側と、知識と技能・協働のような人の側があります。関わる人とどう合意するか、進み具合を何で測るかも、進め方といっしょに決まります。そこで、状況を環境と人の両方から見立て、手法の系譜から候補を知り、部品ごとに組み合わせ、進めながら直す、と考えます。
</div>

<details><summary>要点 — 語の定義・このページの視点・効く条件</summary>

<div class="tablefit cols-2">

| 項目 | 中身 |
|---|---|
| このページの語の定義 | 管理手法（進め方）は、プロジェクトの作業を、どの区切りで、どんな計画と決まりで、誰が決めて進めるかの型を指します。進め方をデザインするとは、その型を状況に合わせて選び、組み、進めながら直していくことです |
| このページの視点 | 手法の論文が書いた合う場の条件から、状況を見立てる面を取り出します。どの面からどう組むかの詳しい中身は、視点ごとのページに分けて置きます |
| 効く条件 | 新しいプロジェクトの進め方を決めるとき。進めている途中で、進め方が合っていないと感じたとき |

</div>

</details>

## 四つの手順

<!--OPEN-->

<a id="mg-steps"></a>進め方のデザインを、四つの手順に分けます。番号は、おおよその順番です。重なることも、戻ることも、飛ばすこともあります。このページの章の順とは違い、状況を見立てることから始めます。4 のあとは、1 へ戻って続けます。

<div class="tablefit ks-stack">

| 手順 | すること | 次へ渡すもの | 確かめる問い |
|---|---|---|---|
| 1　[状況を見立てる](#状況を見立てる) | 環境・生産の形と人数・人・関わる人との合意・進み具合の測り方の、五つの面を見る。ここでは、まだ手法を決めない | 面ごとの見立て。まだ分からない所 | 環境と人の、両方を見たか。これから起きるかもしれないことも見たか |
| 2　[候補を知る](#手法はどんな流れで出てきたか) | 見立てた面に照らして、[手法の論文が書いた合う場の条件](method-conditions.html)を読み、使えそうな手法を挙げる | 候補の手法と、それぞれの合う場の条件 | 後から出た手法ほど良い、と見ていないか |
| 3　[部品ごとに組む](#一つの型で選ばず組み合わせる) | 区切りの長さ・[計画](plan.html)の置き方・決まりの示し方・決め方・[不安](anxiety.html)への手当て・振り返りを、[部品ごとに選ぶ](method-stages.html)。合意の作り直し方と、進み具合の測り方も、いっしょに決める | いまの進め方と、そう組んだわけ | 一つの型で通そうとしていないか |
| 4　[進めながら直す](#プロジェクトデザインの中の進め方のデザイン) | 測った結果と、関わる人との確かめを受けて、合わない部品を組み替える | 直した進め方。変わった状況 | 測った結果を、だれが受けて、どう応じるかが決まっているか |

</div>

<details><summary>注 — 表の組み立て</summary>

四つに並べたこと、「次へ渡すもの」と「確かめる問い」は、このページの中身から、Claude が整理したものです。

</details>

同じやり方を、プログラミングのクラスにたとえて、一つのクラスが持つ操作として描くと、次の図になります。図の並びは、このページの章の順です。

<!--UML:operations 進め方のデザイン | プロジェクトをデザインする人 | このページ | 順なし | 本文のリンク-->

<!--FIGURE:method-design-uml-->

このサイトの読み物は、互いにつながる一つのシステムとして、<a lang="ja" href="uml.html">UML</a> で書かれています。上の図は、進め方のデザインにじかにつながる所だけを描いた概略版です。次の図はフル版で、同じ所から始めて、つながりをサイト全体までたどります。こちらは UML の図でなく、つながりの地図です。箱と線は、ページに置いた印とリンクから機械で描いています。

<!--UML:system 進め方のデザイン-->

<!--UML:nolink 価値・信頼・時間・生成 | 金額で測る仕事の価値・指標への信頼・かかる時間・生成 AI という技術の名で、概念ページの語の使い方と違う-->

<!--FIGURE:method-design-uml-full-->

## プロジェクトデザインの中の、進め方のデザイン

<!--OPEN-->

<a href="project.html">プロジェクト</a>を設計するとき、何を作るかと並んで、どう進めるかを決めます。作業をどの長さで区切るか、計画をどこまで先に立てるか、決まりをどう示すか、誰が決めるか、といったことです。この型を、管理手法、または進め方と呼びます。このページは、進め方を<a href="design.html">デザイン</a>することを、<a href="what-is-project-design.html">プロジェクトデザイン</a>の一部として扱います。

組織の形を、それを取り巻く環境に合わせて考える流れは、経営学の組織論に古くからあります。たとえば、トム・バーンズは、G・M・ストーカーとの前の研究（1961 年の共著）で変化の速い電子産業の会社を調べたときに立てた、比較的安定した状況に合う「機械的」な組織と、不安定な状況に合う「有機的」な組織の、二つの理念型を、1962 年の論文で説明しています（訳 pp.168–169・注 1）。

どの管理手法を採るかの問いは、同じことを、プロジェクトの進め方の単位で問うものだ、とこのページは位置づけます。

進め方は、プロジェクトの初めに一度選んで終わるものではありません。組み合わせたやり方の調査は、設定した目標への合い方を回答者に評定してもらった結果から、まず組み合わせを計画し、経験にもとづいて育てるのが最善の戦略らしい、と書いています（<a href="method-conditions.html#md-hybrid" data-peek-remote>ハイブリッドの一件</a>。効果の大きさは小さい、とも断っています）。

このページでは、進め方を選ぶことと、進めながら直すことを、どちらもデザインに含めます。

<details><summary>出典</summary>

出典：[Burns (1962)](https://doi.org/10.3406/sotra.1962.1102)「Des fins et des moyens dans la direction des entreprises. Politique intérieure et pathologie de l'organisation」*Sociologie du travail* 4(3), pp.209–229（[FGV の雑誌 *Revista de Administração de Empresas* が著者の許しを得て載せたポルトガル語訳](https://periodicos.fgv.br/rae/article/download/40799/39559/84262)の本文で確認。頁は訳の頁で pp.168–169）

</details>

## 手法は、どんな流れで出てきたか

<!--OPEN-->

プロジェクトの手法の論文は、大まかに三つの括りで眺めると見通しやすくなります。括りは、このページと「<a href="method-conditions.html">プロジェクト手法の適用条件</a>」のページが探しやすくするために置いたもので、論文の分け方ではありません。手法の名をクリックすると、その手法の一件が小窓で開きます。

- **計画を先に立てる**：作業の順と日程を先に決め、計画から外れたときに手を打つ側です。<a href="method-conditions.html#md-cpm" data-peek-remote>CPM</a>（1959 年）や、ウォーターフォールの元と言われる<a href="method-conditions.html#md-royce" data-peek-remote>ロイスの論文</a>（1970 年）、<a href="method-conditions.html#md-ccpm" data-peek-remote>クリティカルチェーン</a>があります。
- **くり返して少しずつ作る**：短い反復ごとに、または作業を少しずつ流しながら、作り、確かめ、直す側です。<a href="method-conditions.html#md-iid" data-peek-remote>反復と増分の開発</a>、<a href="method-conditions.html#md-agile" data-peek-remote>アジャイルの手法</a>（<a href="method-conditions.html#md-xp" data-peek-remote>XP</a>・<a href="method-conditions.html#md-scrum" data-peek-remote>スクラム</a>）や、<a href="method-conditions.html#md-kanban" data-peek-remote>カンバン</a>・<a href="method-conditions.html#md-lean" data-peek-remote>リーン</a>があります。アジャイルの語とスクラムの名の来歴は、概念ページ「[アジャイルとは](agile.html)」で見ています。
- **環境に合わせて選び、組み合わせる**：どの型にも合う場があると見て、状況から選び、混ぜる側です。<a href="method-conditions.html#md-wicked" data-peek-remote>厄介な問題</a>（1973 年）、<a href="method-conditions.html#md-homeground" data-peek-remote>合う場で選ぶ見方</a>（2002 年）、<a href="method-conditions.html#md-cynefin" data-peek-remote>カネヴィン</a>（2003 年）、<a href="method-conditions.html#md-hybrid" data-peek-remote>ハイブリッド</a>があります。

三つの括りは、古い順に入れ替わってきたものではありません。くり返しの工夫の<a href="method-conditions.html#md-iid-root" data-peek-remote>根は 1930 年代</a>にあり、ロイスも、要の所を<a href="method-conditions.html#md-royce-twice" data-peek-remote>二度作ること</a>を勧めていました。カーツとスノーデンは、状況の領域のどれも<a href="method-conditions.html#md-cynefin-none" data-peek-remote>ほかより望ましくはない</a>と書いています。後から出た手法ほど良い、とは読めません。

詳しく見るページ：「<a href="method-conditions.html">プロジェクト手法の適用条件</a>」（手法ごとに、論文が書いた合う場と条件・利点・限界を、頁を添えて並べています）

## 一つの型で選ばず、組み合わせる

<!--OPEN-->

<!--UML:on 区切りの長さ / 計画の置き方 / 決まりの示し方 / 決め方 / 不安への手当て / 振り返り-->

手法の論文を並べると、進め方を一つの型で選ぶより、組み合わせる見方が多く出てきます。

- ベームは、どの進め方にも合う場があるとし、性質が混じる案件には、<a href="method-conditions.html#md-homeground-mix" data-peek-remote>両方を組み合わせる進め方</a>を勧めました（2002 年）。
- クリュンダーたち（2019 年）の国際調査では、<a href="method-conditions.html#md-hybrid-klunder" data-peek-remote>分析した回答 732 件のうち 562 件（76.8%）が、組み合わせたやり方を使っていると答えました</a>。
- クールマンたち（2022 年）は、同じ国際調査から別の基準で選んだ回答 556 件を、プロジェクト管理や実装などの分野ごとに見ました。<a href="method-conditions.html#md-hybrid-kuhrmann" data-peek-remote>全部の分野をそろえて、アジャイル寄り・従来型寄り・半々のどれかで進める回答は 83 件</a>で、556 件の約 15% でした。

それなら、どの状況ならどの組み合わせがよいのでしょうか。クリュンダーたちは次の論文（2020 年）で、829 件の回答から、使われている手法の群と状況の要因の結びつきを調べました。

<a href="method-conditions.html#md-hybrid-klunder2020" data-peek-remote>群ごとに、その群の手法の半分より多くを使うことと結びついた要因はわずかで、群によって、一つの大陸の中での分散開発・用途の分野・小さな規模などが挙がりました</a>。

同じ論文は、先行研究を引いて、<a href="method-conditions.html#md-hybrid-tailor" data-peek-remote>案件ごとに進め方を仕立てる作業は、証拠よりも、その場の必要と経験にもとづいて行われているようだ</a>、とも書いています。どの状況ならどの組み合わせ、という確かな規則は、ここで読んだ論文の上には、まだ立っていない、と読めます。

そこでこのサイトは、進め方を部品に分けて組む案を置きます。区切りの長さ・<a href="plan.html">計画</a>の置き方・決まりの示し方・決め方・<a href="anxiety.html">不安</a>への手当て・振り返りのような部品ごとに、状況に合うものを選び、進めながら直します。部品の分け方と、部品ごとの組み方は、「<a href="method-stages.html">メンバーの自我の発達段階から、進め方をデザインする</a>」に置いています。

## 状況を見立てる

<!--OPEN-->

<!--UML:on 環境の側 / 生産の形と人数 / 人の側 / 関わる人との合意 / 進み具合の測り方-->

進め方を組む手順の最初の段は、状況を見立てることです。手法の論文が書いた合う場の条件を並べると、見る面は、環境の側と人の側に分けて考えられます。これに、生産の形と人数、関わる人との合意、進み具合の測り方の三つの面を足します。どの面も「この面を見る」までで、「この面ならこの手法」という決まりではありません。

### 環境の側

- **要求の変わりやすさ・規模・高い確かさが要るか**：ベームの合う場の表は、<a href="method-conditions.html#md-homeground-req" data-peek-remote>要求の行</a>（途中で現れ、すばやく変わるか、早くに分かり、ほとんど安定しているか）と、<a href="method-conditions.html#md-homeground-size" data-peek-remote>規模の行</a>・<a href="method-conditions.html#md-homeground-goal" data-peek-remote>主な目的の行</a>を並べます。計画駆動の手法が最も要るのは、<a href="method-conditions.html#md-homeground-assure" data-peek-remote>高い確かさが要るソフトウェア</a>だ、とも書きます。
- **安全が要るか**：安全が要るソフトウェアの<a href="development.html">開発</a>でアジャイルを使った研究をまとめた総説（ヒーガーとニールセン、2018 年）は、<a href="method-conditions.html#md-agile-safety" data-peek-remote>くり返して作り直す反復型より、少しずつ足していく増分型のほうが合うようだ</a>、と書きます。同じ総説は、<a href="method-conditions.html#md-agile-safety-iter" data-peek-remote>安全が要る開発でもくり返しの進め方は行えた、という研究</a>も挙げています。
- **因果がどこまで分かっているか**：カネヴィンは、<a href="method-conditions.html#md-cynefin-known" data-peek-remote>因果が分かっている領域</a>では決まった手順が欠かせず、<a href="method-conditions.html#md-cynefin-complex" data-peek-remote>複雑な領域</a>では、動く前に小さく試すとします。問題の定め方そのものが揺れる場には、<a href="method-conditions.html#md-wicked" data-peek-remote>厄介な問題</a>の見方があります。
- **これから起きるかもしれないこと**：<a href="plan.html">計画</a>の量は、<a href="method-conditions.html#md-homeground-amount" data-peek-remote>計画が足りずにやり直す危険と、計画に時間をかけて市場を逃す危険を比べて決める</a>、という見方があります。見立ては、いま見えていることだけでなく、起きるかもしれないことへの備えも含みます。

### 生産の形と、人数が制約になるか

同じ要求でも、何をどう作り、何人で作るかで、進め方の前提は変わります。生成 AI が仕事に入ったことで、人数が制約になるかを調べた論文が出ています。

- 生成 AI を入れた顧客対応の調査では、1 時間に解決する件数が平均 15% 上がり、伸びは経験が浅く技能の低い人に大きく出ました（ブリニョルフソンたち、2025 年、p.889）。
- 製品開発の一日の課題では、AI を使う一人が、AI を使わない二人組と同じ水準の質でした（デラクアたち、2026 年、p.1217・p.1223）。
- 一人の会社では、確認と判断が一人に集まることが限界になる、という概念の論文もあります（レトコチェリたち、2026 年）。

ここでは、生産の形を、仕事が定型か例外が多いか、AI の得意な範囲の内か、確認と判断を誰が担うか、に分けて見る案を置きます。どの仕事を誰が確かめるかも、設計の問いに加えます。

<details><summary>出典</summary>

出典：[Brynjolfsson, Li and Raymond (2025)](https://doi.org/10.1093/qje/qjae044)「Generative AI at work」*The Quarterly Journal of Economics* 140(2), pp.889–942（[MIT 経済学部のサイトの写し](https://economics.mit.edu/sites/default/files/2026-11/GenerativeAIatWork_qjae044.pdf)の本文で確認。p.889）／[Dell'Acqua ほか (2026)](https://doi.org/10.1287/orsc.2025.20702)「The cybernetic teammate: A field experiment on generative AI and teamwork」*Organization Science* 37(4), pp.1217–1242（[共著者のサイトの写し](https://www.raffaellasadun.com/papers/dellacqua-et-al-2026-cybernetic-teammate.pdf)の本文で確認。p.1217）／[Retkoceri, Hossan and Wolfs (2026)](https://doi.org/10.3390/admsci16110538)「Reconceptualizing the business model canvas for the AI-augmented solo venture: A theoretical integration framework」*Administrative Sciences* 16(11), 538（[出版社の全文](https://www.mdpi.com/2076-3387/16/11/538)の本文で確認）

</details>

### 人の側

- **知識と技能・協働**：ベームの合う場の表は、一行目に<a href="method-conditions.html#md-homeground-dev" data-peek-remote>開発者の行</a>を置き、知識と技能と、同じ場所での協働を挙げます。<a href="method-conditions.html#md-homeground-premium" data-peek-remote>優れた人がいないとき</a>の危うさにも触れています。
- **経験**：XP は<a href="method-conditions.html#md-xp-exp" data-peek-remote>経験のあるチームで最もよく働く</a>、という主張が報告されています。一方で、<a href="method-conditions.html#md-homeground-pair" data-peek-remote>経験のある人と若手を交ぜて成功した案件</a>は、どちらの進め方にも多い、とベームは書きます。
- **裁量と自律**：XP の調査では、要求の変化が大きいとき、<a href="method-conditions.html#md-xp-control" data-peek-remote>裁量を誰に与えるか</a>で、XP を使うことと品質との結びつきが変わりました。スクラムの事例では、<a href="method-conditions.html#md-scrum-autonomy" data-peek-remote>個人の自律とチームの自律がぶつかる所</a>が書かれています。

手法の論文は、人の条件を表の行や報告で挙げています。カネヴィンは、どの領域かがはっきりしない所で、人が<a href="method-conditions.html#md-cynefin-disorder" data-peek-remote>自分の好む動き方にもとづいて解釈を争う</a>と書きます。ただ、人がものごとをどう意味づけるかの違いを、段階として並べた記述は、照らした手法の論文には見当たりませんでした。

そこを見る手がかりに、<a href="developmental-stages.html">成人の発達の研究が段階ごとに書いた記述</a>を当てる案を、このサイトは置きます。メンバーの様子に合わせて進め方の部品を組むなら、その見方が助けになるかもしれません。環境の見立てと人の見立てから違う案が出たとき、どちらをどの部品に生かすかを考えるときにも、その目が要るのかもしれません。

詳しく見るページ：「<a href="method-stages.html">メンバーの自我の発達段階から、進め方をデザインする</a>」（人の側から、進め方の部品を組む案を置いています）

七つの進め方のガイドを、意見を言える場の書き方で読み比べたページ：「<a href="guides-mind.html">プロジェクトのガイドは、心の側をどこまで書いているか</a>」（工事中）

### 関わる人と、どう合意するか

進め方は、作る側だけでは決まりません。顧客や利用者のような関わる人と、何をどこまで作り、どう確かめながら進めるかに合意します。ここで照らした論文には、この合意を、初めに一度で済ませるものでなく、進めながら作り直すものとして書いたものがあります。

- **合意を進め方に組み込む**：ベームたちは、主な関係者をみな勝者にすることを成功の必要十分条件とする見方を、<a href="method-conditions.html#md-iid-winwin" data-peek-remote>くり返しの進め方の周回ごとに組み込みました</a>。大学院生のチームが大学の図書館を顧客にした案件では、<a href="method-conditions.html#md-iid-proto" data-peek-remote>試作より先に交渉を終えると、試作を見た顧客との合意が崩れ</a>、製品を定める段のいちばん大事な成果は、少なくともこの種の案件では、<a href="method-conditions.html#md-iid-trust" data-peek-remote>信頼と見通しを共にした関係者の集まり</a>だった、と書いています。
- **合う場の条件にも入っている**：ベームの合う場の表は、<a href="method-conditions.html#md-homeground-cust" data-peek-remote>顧客の行</a>を置きます。スクラムの効き目のモデルも、<a href="method-conditions.html#md-scrum-model" data-peek-remote>関係者への関心</a>を要因に挙げています。
- **関わりは多いほど良い、とは限らない**：利用者の関与とシステムの成功の関係を調べた 87 本の実証をまとめた系統的レビューでは、正の寄与が 52 本、負が 12 本、はっきりしないが 23 本でした。関与は諸刃の剣で、うまく扱わなければ益より害が大きくなりうる、とまとめています（バノとゾウギ、2015 年、写しの p.2）。関与が招く問題でいちばん目立ったのは、利用者と開発チームのあいだの行き違いと誤解でした（写しの p.17）。どの度合いの関与がよいかは文脈による、とも書いています（写しの p.19）。
- **アジャイルの案件の調査**：ポルトガルのアジャイルの実務家 216 人への調査では、<a href="method-conditions.html#md-agile-cust" data-peek-remote>進行中の案件について実務家が評定した成功の度合いは、顧客の関与と結びついていましたが、チームの力との結びつきのほうが大きい</a>という結果でした。

見立てでは、誰が関わる人か、その人がどこまで任されているか、合意をいつ・どんな形（試作を見せる・反復の終わりに確かめる など）で作り直すかを見ます。

<details><summary>出典</summary>

出典：[Bano and Zowghi (2015)](https://doi.org/10.1016/j.infsof.2014.06.011)「A systematic review on the relationship between user involvement and system success」*Information and Software Technology* 58, pp.148–169（[著者の大学（シドニー工科大学）のリポジトリにある採録稿](https://opus.lib.uts.edu.au/bitstream/10453/32295/1/Accepted%20IST%20manuscript.pdf)の本文で確認。写しの p.2・p.17・p.19）

</details>

### 進み具合を、何で測るか

進め方を選ぶと、進み具合を何で測るかも変わります。計画を先に立てる型は、<a href="method-conditions.html#md-cpm" data-peek-remote>計画から外れたときに手を打つ</a>ために、計画との差を測ります。くり返して作る型は、反復ごとにできたものを確かめます。測る道具の論文は、測れることと、測っただけでは決まらないことを、どちらも書いています。

- **計画との差を金額で測る**：アーンドバリューは、計画した仕事の価値と、終えた仕事の価値と、かかった費用を並べて、遅れと超過を測るやり方です。その効き目について、先行研究の結果は分かれている、と事例の論文は書きます（ブライドたち、2018 年、著者稿の p.1）。二つの事例を比べると、失敗した案件でも、指標はごく早い段階から問題を示していました。二つの案件の成否の違いの大きな部分は、指標を受けた発注側の応じ方によるものでした（著者稿の p.19）。正しく設計し運用すれば、発注側と受注側の利害のずれから起きる問題に効くように見える、としつつ、事例が二つなので広くは一般化できない、と著者は断っています（著者稿の p.27）。
- **差がばらつきか、異変かは、指標だけでは分からない**：アーンドバリューだけでは、計画とのずれが、案件にもともとある、想定の範囲のばらつきなのか、思わぬ出来事のせいなのかを見分けられない、と指摘する論文があります。その論文は、案件の不確かさをシミュレーションで描き、見分ける手立てを一つの例で示しました（アセベスたち、2015 年、写しの p.2）。
- **くり返して作る型の指標**：アジャイルで開発する二つの会社で、進め方の指標を導入して運用した事例では、基本の要因は、データが手に入ることと、開発の進め方に合っていることでした（ラムたち、2019 年、写しの p.1）。長く使われるには、指標が信頼されることに力を注ぐべきだ、と書きます（写しの p.10）。調べたのは二社だけです（写しの p.9）。
- **お金だけで測らない**：経営学には、業績を財務・顧客・業務の手順・学習と成長の<a href="method-frameworks.html#mf-bsc" data-peek-remote>四つの視点で測る枠組み</a>もあります。

見立てでは、何を進み具合と呼ぶか（計画との差・できて確かめたもの・関わる人の満足）、測った結果を誰が受けて、どう応じるかを見ます。

<details><summary>出典</summary>

出典：[Bryde, Unterhitzenberger and Joby (2018)](https://doi.org/10.1016/j.ijproman.2017.12.002)「Conditions of success for earned value analysis in projects」*International Journal of Project Management* 36(3), pp.474–484（[リーズ大学ほかの機関リポジトリ White Rose にある著者稿](https://eprints.whiterose.ac.uk/157463/1/Conditions%20of%20Success%20for%20Earned%20Value%20Analysis%20in%20Projects%20-%20accepted.pdf)の本文で確認。頁は著者稿に刷られた番号で p.1・p.19・p.27）／[Acebes ほか (2015)](https://doi.org/10.1016/j.ijproman.2015.06.012)「Stochastic earned value analysis using Monte Carlo simulation and statistical learning techniques」*International Journal of Project Management* 33(7), pp.1597–1609（[arXiv の著者稿](https://arxiv.org/pdf/2406.02589v1)の本文で確認。写しの p.2）／[Ram ほか (2019)](https://doi.org/10.1109/ICSSP.2019.00013)「Success factors for effective process metrics operationalization in agile software development: A multiple case study」*2019 IEEE/ACM International Conference on Software and System Processes (ICSSP)*, pp.14–23（[著者の大学（カタルーニャ工科大学）のリポジトリにある著者稿](https://upcommons.upc.edu/bitstream/2117/178212/3/ram2019pmoperationalization.pdf)の本文で確認。写しの p.1・p.9・p.10）

</details>

## 経営学の分析の枠組みを、いつ・どう使うか

<!--OPEN-->

状況を見立てるとき、経営学の分析の枠組み（7S・BCG マトリクスなど）が思い浮かぶかもしれません。照らした範囲では、枠組みの原典は、状況のどこを見るかを定めていました。

使ったときの効き目を実験で確かめたのは一本で、<a href="method-frameworks.html#mf-bcg" data-peek-remote>BCG マトリクスを示された組のほうが、利益の低い案を多く選んだ</a>という結果でした。枠組みを、見落としを点検する道具として使う案は、次のページに置いています。

詳しく見るページ：「<a href="method-frameworks.html">経営学の分析の枠組みを、いつ・どう使うか</a>」（枠組みの原典と、それを確かめた論文を分けて並べ、点検の道具としての使い方を置いています）

現状分析の手法（SWOT・PESTEL・7S など）を、環境・入力・組織・人の心・作業・出力を見るものと、突き合わせるものに分けて並べたページ：「<a href="situation-analysis.html">プロジェクトの現状分析の目次</a>」

ほかの団体や役所が出しているガイドを、このサイトと並べたページ：「<a href="project-guides.html">ほかのガイドと、このサイト - 目次</a>」

## 事例

<!--OPEN-->

🚧 工事中（一つの話を、四つの手順でたどる）

## 保持論点

- 規模は手法の使われ方との結びつきが、安全は手法を当てはめるときの条件が、論文の上で報告されていた。人の面は、選び方と成果に、どれだけ効くのか。
- 経営学の分析の枠組みのうち、進め方の設計で見落としを点検するのに要るのは、どれか。
- 生成 AI で人数の制約が変わると、進め方の部品のどれが、どう変わるのか。
- 関わる人の関与や、進み具合の測り方は、どの進め方と組むと、成果につながるのか。
