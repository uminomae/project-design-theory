# サービス設計12箇条の第2条を、実際にやる

<!-- 工事中（2026-12-28）。reader/service-design-12-2.html に組み立てる（noindex）。種類はやり方（proc）。足場は DS-120 の第2条に当たる所（PDF の通し番号 pp.146–163）。
章の受け持ち・大原則は、第1条のページ（READER-service-design-12-1.md の頭のコメント）と同じ。原文は 2020 年の実行計画の文のままで、手を入れない。手順の章と対応の表のリンクは、どれも小窓で開くものだけにする。手順の一行は、することを一つだけ、短く書く。手順の数と中の区切りは、第2条の中身に合わせ、第1条にそろえない。
芯は一つ：分かったつもりの所に気づき、わけの分からない所を、一件ずつ見に行く。「説明」は「手順の解説」と紛れるので、手順の語に使わない。第1条は推測を仮説にして見に行くが、手引きは、最初の観察に仮説を持ち込むと大事な事を見落としかねないと書く（p.146）。そのため、ここでは業務の進み方を先に書き出して、脇に置いてから見る。条文か DS-120 のどの文に応えるかを言えるものだけを置く。作った例の場面は置かない（Claude が作った一言の例は、そう書く） -->

<div class="reader-lead glow-card" id="sd2-gist"><span class="reader-lead__label">ざっくりいうと</span>
<p>このページは、pjdhiro の依頼で Claude が、サービス設計12箇条の第2条を、このサイトの知見を使って実際にやる形にしています。</p>
<p>問い：「事実を詳細に把握する」は、何をすればできるのでしょうか。</p>
<p>今のところの答え：サービスを作る人が、分かったつもりの所に気づき、それを脇に置いて、現場で起きていることを一件ずつ見ます。</p>
<p>骨格：第2条の原文から言葉を取り出し、<a href="#sd2-steps">四つの手順</a>につなぎます。手順の行を押すと、やり方が小窓で開きます。</p>
</div>

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="what-is-service-design-12.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">サービス設計12箇条とは</span><span class="reader-linkcard__sub">日本の政府が示した十二の条の、中身と成り立ち（工事中）</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/what-is-service-design-12.html</span></span>
</a>
</div>

<p class="reader-summary__title">概要</p>

<p class="reader-lead"><span class="reader-lead__label">問い</span>事実を見るのは、当たり前のことに思えます。それでも、業務をよく知っている人ほど、見る前に分かったつもりになり、事実を見過ごすことがあります。何をすれば、起きていることを見られるのでしょうか。</p>

<div class="reader-lead"><span class="reader-lead__label">今の答え</span>
<p>行うのは、サービスを作る人です。政府の手引き（DS-120）は、先入観を持たずに、まず現場へ行って見るよう書いています。このページは、その手前に、業務の進み方を先に書き出して、脇に置くやり方を足します。現場では、起きたことと自分の解釈を分けて書きます。数字からも、平均に隠れた一件を探します。原因と結果のつながりは、確かめたものと推測のものに分けてから、検討に渡します。</p>
</div>

<details id="llm-handover" class="acc llm-handover" data-audience="llm"><summary>LLM への申し送り事項</summary><ul><li>手順の分け方と、どの手順でどのページを開くかは、Claude の案です。実際の現場で試してはいません。</li><li>現場で起きていることを、LLM の推測で埋めないでください。見たこと、聞いたこと、解釈を分けて扱います。</li><li>推測の線を、確かめた因果として渡さないでください。</li><li>「このサイトに無いもの」に挙げたことを、このサイトの知見として答えないでください。工事中のものは未解明と伝え、外に知識があるものは、行き先の資料を読んでください。</li><li>発達の段階の表は、返事のわけの種類を広げるためのものです。職員や利用者がどの段階かを判定するために使わないでください。</li></ul></details>

## 第2条とは

<!--OPEN-->

### 第2条の原文

<a id="sd2-original" data-peek="section"></a>政府の実行計画に書かれている文です。

<blockquote class="reader-callout reader-source"><p><strong>第2条　事実を詳細に把握する</strong></p><p>実態の十分な分析を伴わない思い込みや仮説に基づいてサービスを設計するのではなく、現場では何が起きているのか、事実に基づいて細かな粒度で一つ一つ徹底的に実態を把握し、課題の可視化と因果関係の整理を行った上でサービスの検討に反映する。データに基づく定量的な分析も重要である。</p></blockquote>

出典：[『デジタル・ガバメント実行計画』](https://web.archive.org/web/2022/https://cio.go.jp/sites/default/files/uploads/documents/2020_dg_all.pdf)（2020 年 12 月 25 日 閣議決定）p.11

### 原文の言葉と、すること

原文から言葉を取り出し、政府の手引き（DS-120）の説明と、このページですることを並べました。

<div class="tablefit cols-3 ks-stack" id="sd2-map">

| 原文から取り出した言葉 | 手引きが言っていること | すること |
|---|---|---|
| 「思い込みや仮説に基づいてサービスを設計するのではなく」 | 業務をよく知る人ほど、頭の中で説明をつけて、事実を見過ごすことがある | [1　分かったつもりの所に気づく](#sd2-1) |
| 「現場では何が起きているのか」「細かな粒度で一つ一つ」 | 推測でなく、現場に行って、起きている事実を見る | [2　現場で、一件ずつ見る](#sd2-2) |
| 「データに基づく定量的な分析も重要である」 | 平均や合計でなく、ばらつきを見る | [3　平均に隠れた一件を、数字で探す](#sd2-3) |
| 「課題の可視化と因果関係の整理を行った上で」 | 問題が見えるようになれば、因果関係を整理して、改善策を打てる | [4　課題を見えるようにし、原因をたどる](#sd2-4) |
| 「サービスの検討に反映する」 | 現状の調べの結果は、次の業務とシステムの形を決めるための、大事な材料になる | [サービスの検討に渡す](#sd2-end) |

</div>

<details class="ps-sub" id="sd2-howtos"><summary>手順ごとに使う、やり方の一覧</summary>

<div class="tablefit years ks-stack">

| 手順 | 使うやり方 |
|---|---|
| [1　分かったつもりの所に気づく](#sd2-1) | <!--HOWTO:shikan.notice--><br><!--HOWTO:knowledge-trust.explain--><br><!--S12:source--> |
| [2　現場で、一件ずつ見る](#sd2-2) | [見に行く先を選び、現場のマニュアルを集める](#sd2-w-go)<br>[話す人に、何のための調べかを伝える](#sd2-w-tell)<br>[一つの申請や処理を、始めから終わりまで追う](#sd2-w-follow)<br><!--S12:split--><br><!--HOWTO:holding.unknown--><br>[記録を一緒に見ながら尋ねる](#sd2-w-record)<br>[「特に無い」のわけを、ほかにも探す](#sd2-stages)<br><a href="listening-mind.html#lm-ease" data-peek-remote>守らなくてよい所をつくる</a><br><!--HOWTO:blind-men-elephant.lineup--> |
| [3　平均に隠れた一件を、数字で探す](#sd2-3) | [何を知りたいかを決めて、記録を集める](#sd2-w-data)<br><!--S12:outlier--><br>[記録を一緒に見ながら尋ねる](#sd2-w-record) |
| [4　課題を見えるようにし、原因をたどる](#sd2-4) | <!--S12:name--><br><!--S12:cause--><br><!--S12:lines--> |

</div>

</details>

## このサイトに無いもの

### 🚧 まだ解けていない問い

<a id="sd2-open" data-peek="section"></a>

- どこまで細かく見れば、足りたと言えるか
- 見に行くことで現場のふるまいが変わる分を、どう見るか
- 「もう分かっている」と言う人と、どう一緒に見に行くか

### 🚧 作業が追いついていないもの

- 実際の現場で試した記録
- 第3条から第12条の手順（[下書き](service-design-12.html#sd-stroke)）

### 外の資料に任せるもの

<a id="sd2-outside" data-peek="section"></a>

- 調べる拠点の選び方：DS-120 [PDF p.149–150](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/0af5ce68/20260715_resources_standard_guidelines_guideline_05.pdf#page=149)
- 実績のデータの分析：DS-120 [PDF p.151–158](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/0af5ce68/20260715_resources_standard_guidelines_guideline_05.pdf#page=151)
- 業務フローと業務ルールの書き方：DS-120 [PDF p.158–163](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/0af5ce68/20260715_resources_standard_guidelines_guideline_05.pdf#page=158)
- 課題の優先順位の付け方：DS-120 [PDF p.164–165](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/0af5ce68/20260715_resources_standard_guidelines_guideline_05.pdf#page=164)

## 手順

<!--OPEN-->

<!--UML:operations サービス設計12箇条 | サービスを作る人-->

<!--UML:flow 違うと言われた、推測の線が残った-->

<!--FIGURE:service-design-12-2-uml-->

<a id="sd2-steps"></a>番号は、おおよその順です。行き来しながら進めてかまいません。記録が先に手に入るなら、3 を 2 より先にすることもあります。行を押すと、やり方が小窓で開きます。

### 1　分かったつもりの所に気づく

<!--UML:out 見る前に書いた進み方-->

<p class="reader-lead"><a id="sd2-1" data-peek="section"></a><span class="reader-lead__label">原文から</span>「思い込みや仮説に基づいてサービスを設計するのではなく」</p>

<p class="reader-lead"><span class="reader-lead__label">いつ</span>現場へ行く前。それから、もう分かっている、いつものことだ、と感じたとき。</p>

#### すること

1. <!--HOWTO:shikan.notice|いまの自分の具合を覚えておき、いつもとのずれに気づく-->
2. 「もう分かっている」「いつものことだ」と浮かんだら、その言葉と、どの業務のことかを書く
3. <!--HOWTO:knowledge-trust.explain|その業務の進み方を、見ないで書いてみる-->
4. <!--S12:source|書けた所に、出どころを添える-->（「推測」と書いた所は、まだ分からない所の一覧に入れます）

#### 手に残るもの

- 見る前に書いた、業務の進み方（現場で見るあいだは、脇に置いておきます）
- まだ分からない所の一覧（書いていて止まった所と、推測）

#### 確かめる問い

- 書いていて止まった所は、どこか。
- 「たぶん」でつないだ所は、どこか。

[1 の解説：なぜ、見る前に書くのか](#sd2-x1)

### 2　現場で、一件ずつ見る

<!--UML:out 書いたことと違った所-->

<p class="reader-lead"><a id="sd2-2" data-peek="section"></a><span class="reader-lead__label">原文から</span>「現場では何が起きているのか、事実に基づいて細かな粒度で一つ一つ徹底的に実態を把握し」</p>

#### 行く前にすること

1. [見に行く先を選び、現場のマニュアルを集める](#sd2-w-go)
2. [話す人に、何のための調べかを伝える](#sd2-w-tell)

#### 見に行く

3. [一つの申請や処理を、始めから終わりまで追う](#sd2-w-follow)
4. <!--S12:split|起きたこと・聞いた言葉・解釈を、分けて書く-->

#### 見たり聞いたりしていて、こうなったら

行く前に、目を通しておきます。

- <!--HOWTO:holding.unknown|わけの分からないことに出会ったら、分からないまま残す-->（書き留めに「？」を付けます）
- [困りごとを尋ねて「特に無い」と返ってきたら、記録を一緒に見ながら尋ねる](#sd2-w-record)
- [それでも「特に無い」なら、ほかにありうるわけを探す](#sd2-stages)
- <a href="listening-mind.html#lm-ease" data-peek-remote>相手が身構えたら、急がずに聞き返し、話さなくてもよいと伝える</a>

#### 戻ったあとにすること

5. <!--HOWTO:blind-men-elephant.lineup|人や場所で食い違う話を、消さずに並べる-->
6. 見る前に書いたものを出し、違った所と、分かった所に印を付ける

#### 手に残るもの

- 起きたこと、聞いた言葉、解釈に分けた書き留め
- 見る前に書いたことと違った所と、わけの分からない所

#### 確かめる問い

- 起きたことの列だけを読んで、ほかの人にも場面が分かるか。
- 見る前に書いたことと違うことが、一つでもあったか。

[2 の解説：一か所だけで決めない](#sd2-x2)

### 3　平均に隠れた一件を、数字で探す

<!--UML:out 離れていた一件-->

<p class="reader-lead"><a id="sd2-3" data-peek="section"></a><span class="reader-lead__label">原文から</span>「データに基づく定量的な分析も重要である」（原文では、最後の文です）</p>

#### すること

1. [何を知りたいかを決めて、記録を集める](#sd2-w-data)（問い合わせや要望の記録も入れます）
2. <!--S12:outlier|ほかと離れている所を探し、一件を選ぶ-->
3. [現場で、その一件の記録を一緒に見ながら尋ねる](#sd2-w-record)

#### 手に残るもの

- ほかと離れていた所と、そのとき起きていたこと

#### 確かめる問い

- その平均の下には、どんな一件が隠れているか。
- 数字だけで、わけまで決めていないか。

[3 の解説：数字は、聞きに行く所を教える](#sd2-x3)

### 4　課題を見えるようにし、原因をたどる

<!--UML:out 線を分けた図-->

<p class="reader-lead"><a id="sd2-4" data-peek="section"></a><span class="reader-lead__label">原文から</span>「課題の可視化と因果関係の整理を行った上で」</p>

#### すること

1. <!--S12:name|2 と 3 で分かったことをつなぎ、課題に仮の名前を付ける-->
2. <!--S12:cause|ありうる原因を、人の側と仕組みの側に分けて、図に足す-->
3. <!--S12:lines|原因の線を、確かめた線と推測の線に分ける-->
4. 現場の人に図を見せて、実際と違う所を直してもらう

#### 手に残るもの

- 仮の名前の付いた課題と、線を分けた図

#### 確かめる問い

- 名前と線のもとになったのは、見たことか、推測か。
- 担当者を替えても、同じことが起きそうか。

#### 次へ

- 現場の人に違うと言われた所や、推測の線で支えている課題が残ったら、[1](#sd2-1) へ戻って進み方を書き直し、もう一度見に行きます
- 残らなければ、サービスの検討に渡します

[4 の解説：「担当者のやる気の問題」で止めない](#sd2-x4)

### サービスの検討に渡す

<p class="reader-lead"><a id="sd2-end" data-peek="section"></a><span class="reader-lead__label">原文から</span>「サービスの検討に反映する」</p>

#### すること

1. 名前の付いた課題と、もとになった書き留めを渡す
2. 推測の線は、推測だと書いて添える
3. わけの分からないまま残ったことも、一覧にして添える

## 手順の解説

<a id="sd2-explain"></a>手順の番号ごとに、そうするわけを置きます。

<details class="ps-sub" id="sd2-x1" data-peek><summary>1 の解説 — なぜ、見る前に書くのか</summary>

手引きは、業務の経験が長い「プロ」の人ほど、いろいろなことに頭の中で説明をつけてしまい、かえって事実を見過ごすことがある、と書いています（DS-120 PDF p.147）。

手引きの例です。申請の審査に時間がかかるわけを調べるとします。「審査する職員の能力が大事だ」と思っていると、職員どうしを比べたくなります。思い込みを持たずに見ていると、審査に入る前の待ち時間が長いことや、書類の不備で差し戻しになっていることが見えるかもしれません（同 p.146）。

分かったつもりでいると、見に行く必要を感じにくくなります。書いてみると、どこまで知っているかが見えます。人は、仕組みの説明について、実際より深く分かっていると感じがちで、説明を書かせると自分の評価が下がった、という研究があります（「<a href="knowledge-trust.html#認知の研究では頼っていることが見えにくいとされた" data-peek-remote>知への信頼とは</a>」）。

手引きは、最初の現場の観察で仮説を持っていると、大事なことを見落としかねない、とも書いています（PDF p.146）。第1条の手順では、推測を仮説にして見に行きました。ここでは、書き出したものをいったん脇に置いて、見終わってから比べます。

</details>

<details class="ps-sub" id="sd2-x2" data-peek><summary>2 の解説 — 一か所だけで決めない</summary>

一か所の現場で見たことには、その現場だけの事情が混ざっているかもしれません。手引きは、一か所だけの分析の結果を、全体に広げないよう書いています（DS-120 PDF p.149）。食い違う話は、どれかが間違いなのでなく、別の所を見て言っているのかもしれません。

見る前に書いたことと違うことが一つも無いときは、見たいものだけを見てきたのかもしれません。

</details>

<details class="ps-sub" id="sd2-x3" data-peek><summary>3 の解説 — 数字は、聞きに行く所を教える</summary>

手引きの例です。ある精算の業務では、終わるまでの平均の日数を測っていましたが、どこに原因があるのかは分かりませんでした。一件ごとに、だれの所で何日止まったかを図に並べると、長く止まった所が見えました。その記録を見せながら、理由を聞きに行けました（DS-120 PDF p.153）。

手引きは、準備をせずに聞きに行くと一般的な答えしか返ってこないけれど、実際のデータを示して、そのとき何が起きていたかを聞くと、具体的な答えが得られる、と書いています（同 p.153）。

</details>

<details class="ps-sub" id="sd2-x4" data-peek><summary>4 の解説 — 「担当者のやる気の問題」で止めない</summary>

3 と同じ、手引きの例です。精算が遅いのは、はじめは「最後は、担当者のやる気の問題」のように受け止められていました。調べてみると、もとになる決まりが込み入っていて、部署の間でそろっていないことが分かりました。仕事が特定の人に集まっていることも見えました（DS-120 PDF p.153）。

人の行いを見るとき、状況の働きを少なく、その人の性質の働きを多く見積もりやすいことは、心理学でも書かれています（「<a href="surrounding-power.html#周囲の力という語はどこから来たか" data-peek-remote>周囲の力</a>」）。原因を、その人の側と、決まりや仕組みの側に分けて書くのは、決まりや仕組みの側を数え忘れないためです。

</details>

<details class="ps-sub" id="sd2-norm"><summary>補足 — 手引きの進め方と、このページの手順</summary>

手引きの進め方：業務を観察する → 実績のデータを分析する → 業務を見えるようにする → 課題を整理して分析する（DS-120 [PDF p.146–166](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/0af5ce68/20260715_resources_standard_guidelines_guideline_05.pdf#page=146)）。一般的な進め方は、この手引きのとおりに進むと想定しています。このページの手順は、その途中で、思い込みと、起きていることを分けるために使います。

</details>

## 事例

🚧 工事中です。

## 場面と見方をつなぐ表

<!--OPEN-->

<a id="sd2-adapters"></a>現場で起きることを、このサイトの見方で読むための表です。答えを一つに決めるためでなく、ありうることを増やすために使います。

### 困りごとを尋ねた返事から、ありうるわけへ

手引きは、現場の人が、過去のことを覚えていないかもしれないと書いています（DS-120 PDF p.150）。話を聞かれる担当の人が、余計なことを言って宿題をもらいたくない、責任を追及されたくない、と身構えることがある、とも書いています（同 p.148–149）。同じ問いでも、聞こえ方は人によって違いそうです。

<details class="ps-sub" id="sd2-stages" data-peek data-peek-more="#sd2-stages-basis"><summary>「特に無い」のわけを、ほかにも探す</summary>

1. ありうるわけを、二つ以上選びます。
2. わけごとに、「試すこと」のとおりにしてみます。

<div class="tablefit ks-stack">

| ありうるわけ | 試すこと |
|---|---|
| 覚えていない | 次に起きたら書き留めてもらえるか、相談する |
| 宿題を増やされたくない、責任を問われたくない | [何のための調べか](#sd2-w-tell)を、もう一度伝える |
| いつものことで、困りごとだと思っていない | [一つの処理を、始めから終わりまで](#sd2-w-follow)一緒に見せてもらう |

</div>

**手に残るもの**<br>ありうるわけと、試したこと。

</details>

<details class="ps-sub" id="sd2-stages-basis" data-peek data-peek-more="" data-peek-title="ほかのわけを、発達段階の表で探す"><summary>ほかのわけを、発達段階の表で探す</summary>

「今の作業で、困っていることを教えてください。」と尋ねたときの表です。相手がどの段階の人かを決めるためには、使いません。

1. 「この一言がどう聞こえそうか」だけを読みます。
2. すぐに「これだろう」と思ったもののほかに、ありうるわけを一つ選びます。
3. そのわけなら何を試すかを考えて、書き足します。

<div class="tablefit ks-stack">

<!--STAGE-TABLE:method-service-design-12-02-->

</div>

行は、<a href="developmental-stages.html#同じ言葉が段階で違って受け取られる" data-peek-remote>自我の発達段階</a>ごとに分けてあります。段階の上下は、優劣ではありません。問いの一言は Claude が作りました。聞こえ方は、原典の段階の記述からの Claude の推測です。

「「特に無い」のわけを、ほかにも探す」の三つのわけのうち、「覚えていない」と「宿題を増やされたくない、責任を問われたくない」は、手引きが書いているものです（DS-120 PDF p.150、p.148–149）。残りの一つと、試すことは、Claude の案です。

</details>

## 手引きにある一覧

<!--OPEN-->

<a id="sd2-words"></a>手引き（DS-120）から取った、見に行く先、話す人に伝えること、一件の追い方、記録を使った尋ね方、記録の集め方です。

<details class="ps-sub" id="sd2-w-go" data-peek data-peek-more="#sd2-w-go-basis"><summary>見に行く先を選び、現場のマニュアルを集める</summary>

1. 扱うサービスや地域などの違いで、現場をいくつかのグループに分けます。
2. それぞれのグループから、見に行く現場を選びます。
3. その現場で作ったマニュアルや、引き継ぎの文書を集めます。
4. 標準のマニュアルと並べて、足してある工夫を見ます。

**手に残るもの**<br>見に行く現場の一覧と、足してある工夫。

</details>

<details class="ps-sub" id="sd2-w-go-basis" data-peek data-peek-more="" data-peek-title="もとにした見方：見に行く先を選び、現場のマニュアルを集める"><summary>もとにした見方</summary>

手引きのやり方を、短くしました（DS-120 PDF p.148–149）。いくつ選べばよいかは、一概には言えないと書かれています。先に全部の拠点へ簡単なアンケートをして、違いを見てから選ぶやり方も挙げられています（同 p.149）。

</details>

<details class="ps-sub" id="sd2-w-tell" data-peek data-peek-more="#sd2-w-tell-basis"><summary>話す人に、何のための調べかを伝える</summary>

守れることだけを伝えます。

- 調べるのは、サービスや業務を良くするためだということ
- 責任がだれにあるかを探しているのではないこと
- だれが、どの部署が言ったかが分かる形では、公表しないこと
- 現場の人にとっても、どう役に立つか

**手に残るもの**<br>話す前に伝える言葉。

</details>

<details class="ps-sub" id="sd2-w-tell-basis" data-peek data-peek-more="" data-peek-title="もとにした見方：話す人に、何のための調べかを伝える"><summary>もとにした見方</summary>

四つは手引きから取りました（DS-120 PDF p.149）。守れることだけ、というのは Claude が足した注意です。

</details>

<details class="ps-sub" id="sd2-w-follow" data-peek data-peek-more="#sd2-w-follow-basis"><summary>一つの申請や処理を、始めから終わりまで追う</summary>

1. 申請や処理を、一件選びます。迷ったら、長くかかったものにします。
2. 受け付けから終わりまで、だれの手を通るかを順に見ます。
3. 手を通るごとに、していること、かかった時間、使っている書類を書きます。
4. 待った時間も書きます。見られない所は、書類やメールの日付で補います。

**手に残るもの**<br>一件が通った順と、かかった時間、待っていた時間。

</details>

<details class="ps-sub" id="sd2-w-follow-basis" data-peek data-peek-more="" data-peek-title="もとにした見方：一つの申請や処理を、始めから終わりまで追う"><summary>もとにした見方</summary>

見る所は、手引きが挙げているものです（DS-120 PDF p.148、p.152–154）。長くかかった案件を中心に調べることと、メールや書類の記録を使うことは、手引きの例にあります（同 p.154）。現場で一件を追う形にしたのは、Claude の案です。

</details>

<details class="ps-sub" id="sd2-w-record" data-peek data-peek-more="#sd2-w-record-basis"><summary>記録を一緒に見ながら尋ねる</summary>

1. 日付や件名の分かる、一件の記録を出します。手元に無ければ、最近の一件を、相手に見せてもらいます。
2. 一緒に見ながら、「このとき、何が起きていましたか」と尋ねます。
3. 思い出せないときは、そこで終えます。次に起きたときに、すぐ書き留めておいてもらえるかを相談します。

**手に残るもの**<br>その一件で起きていたこと。

</details>

<details class="ps-sub" id="sd2-w-record-basis" data-peek data-peek-more="" data-peek-title="もとにした見方：記録を一緒に見ながら尋ねる"><summary>もとにした見方</summary>

手引きは、現場の人は忙しく、過去のことを覚えていないかもしれないと書いています（DS-120 PDF p.150）。記録を示して聞くと具体的な答えが返りやすい、とも書いています（同 p.153）。組み合わせ方と、尋ねる言葉は、Claude の案です。

</details>

<details class="ps-sub" id="sd2-w-data" data-peek data-peek-more="#sd2-w-data-basis"><summary>何を知りたいかを決めて、記録を集める</summary>

1. 知りたいことを、一つ書きます。
2. それが載っていそうな記録を挙げます。受け付けや処理の日時、問い合わせや要望、システムの記録などです。
3. 平均や合計にまとめる前の、一件ずつの記録をもらいます。

**手に残るもの**<br>知りたいことと、一件ずつの記録。

</details>

<details class="ps-sub" id="sd2-w-data-basis" data-peek data-peek-more="" data-peek-title="数字の見る所"><summary>数字の見る所</summary>

次の四つは、手引きが挙げている、数字の見る所です。何を知りたいかを決めるときの手がかりにします。

| 見る所 | 見えてくること |
|---|---|
| ばらつき | 時間帯、曜日、利用者による違い。平均や合計には出ない |
| かかった時間と、待っていた期間 | 作業そのものは短いのに、止まっていた所 |
| 一番混む時期 | そのとき、だれが、何のために来ているか |
| 問い合わせや要望の記録 | 同じ原因になるまで細かく分けると、何に困っているか |

順に DS-120 PDF p.151–152、p.152–153、p.155–156、p.150–151 と p.156–158 です。詳しい手順は、[手引き](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/0af5ce68/20260715_resources_standard_guidelines_guideline_05.pdf#page=151)に任せます。

</details>

## このページについて

<a id="sd2-method"></a>足場にしたのは、条文と、DS-120 の第2条に当たる所です。「手引き」と書いた所は DS-120 の中身を Claude が言い直したもので、手順の分け方、確かめる問い、どの手順でどのページを開くかは Claude の案です。実際の現場では試していません。pjdhiro が第2条をこう解釈すると、確かめたものでもありません。

「ほかのわけを、発達段階の表で探す」の表は、発達段階の論文の記述から、Claude が推測したものです。担当の人の答えに当てたのは類推です。

条をまたいで使うやり方は「[サービス設計12箇条で使う、小さなやり方](service12-lib.html)」に、人の話を聞くときの心の保ち方は「[話を聞いているあいだ、自分の心をどう保つか](listening-mind.html)」に分けて置いています。

前の条は「[サービス設計12箇条の第1条を、実際にやる](service-design-12-1.html)」、十二の条の中での位置は「[サービス設計12箇条を、このサイトにつなぐ](service-design-12.html)」にあります。

## 出典

<!--OPEN-->

<a id="sd2-sources"></a>

- 閣議決定（2020）『デジタル・ガバメント実行計画』（2020 年 12 月 25 日）。2.1 節「『サービス設計 12 箇条』に基づくサービスデザイン思考の導入・展開」。第2条の原文は p.11（刷りの頁）。[Wayback の記録](https://web.archive.org/web/2022/https://cio.go.jp/sites/default/files/uploads/documents/2020_dg_all.pdf)
- デジタル庁（2026）『デジタル・ガバメント推進標準ガイドライン実践ガイドブック』DS-120（2026-06-12 改定）。第2条に当たる所 pp.146–163、課題の整理 pp.164–166（PDF の通し番号）。[公式の PDF](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/0af5ce68/20260715_resources_standard_guidelines_guideline_05.pdf)
- Cook-Greuter, S. R. (2013) *Nine Levels of Increasing Embrace in Ego Development*。発達の段階ごとの表の根拠。頁は論文の刷りの頁で、表の中に示した。[Wayback の写し](https://web.archive.org/web/20140928135208/http://www.cook-greuter.com/Cook-Greuter%209%20levels%20paper%20new%201.1%2714%2097p%5B1%5D.pdf)
