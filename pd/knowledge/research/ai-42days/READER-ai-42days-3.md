# AI 協働 42 日をデザインフローに照らす：論の主張を跡でテストし、ほかの視点で見直す



<!--分類「AI 協働のやり方」のノート（カテゴリ テスト・42 日 3／3・2026-12-18。12-20 に事例から移した）。下書きは .cache/note-design（git に入らない）。本人の言葉は decisions.md の「出すと決めた本人の言葉」の「AI と 42 日の記録のノート」の行。新しい事実は足さない。初めて読者に出すかは pjdhiro が決める-->

<div class="reader-lead glow-card" id="ks-gist"><span class="reader-lead__label">ざっくりいうと</span>
<p>このページは、pjdhiro の見方を、Claude がまとめ、pjdhiro が AI と 42 日でサイトを作った跡を、論の主張・フローの図・ほかの視点の三つから見直しています。</p>
<p>問い：42 日の跡は、論の主張とフローの図とほかの視点から見ると、どう見えますか。</p>
<p>今のところの答え：論の五つの主張を 42 日の跡に当てると、三つが通り、落ちた主張はありませんでした。</p>
<p>骨格：論の主張を跡でテストし、git で作ったものをフローの図に落とし、エフェクチュエーションなどのほかの視点で見直します。</p>
</div>

AI 協働 42 日は、三つのノートに分けています。ほかの二つは、次のとおりです。

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="ai-42days-1.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">AI 協働 42 日の記録：「プロジェクトをデザインする方法」をデザインする</span><span class="reader-linkcard__sub">42 日の歩みを、時期ごとにフローの図に当ててたどる。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/ai-collab/ai-42days-1.html</span></span>
</a>
<a class="reader-linkcard glow-link" href="ai-42days-2.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">AI 協働 42 日の進め方：AI の弱点を使い、コアは自分で書く</span><span class="reader-linkcard__sub">理解負債への手当てと、AI の弱点を使い道に変えた六つのやり方。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/ai-collab/ai-42days-2.html</span></span>
</a>
</div>

<p class="reader-summary__title">概要</p>

<div class="reader-lead"><span class="reader-lead__label">問い</span>
42 日の跡は、論の主張と、フローの図と、ほかの視点から見ると、どう見えるか。
</div>

<div class="reader-lead"><span class="reader-lead__label">今の答え</span>
<p>論の主張を 42 日の跡に当てると、落ちた主張はありませんでした。ただ、主張の多くはこの作業を見ながら書かれたので、落ちにくいテストです。</p>
<p>git で作ったものをフローの図に落とし、ほかの視点を重ねると、作るものと作り方を同時に直しながら、やり方を部品に分け、図にできる所まで進めた跡が見えます。</p>
</div>

<p class="reader-lead"><span class="reader-lead__label">注意</span>pjdhiro の実践の一事例です。テストの判定と、視点の当て方は、Claude の読みです。引用のカードが pjdhiro の言葉で、ほかの文は Claude が書いています。</p>

## 42 日と、このノートの読み方

<!--OPEN-->

このノートは、AI 協働 42 日を三つに分けたうちの、三つ目のノートです。一つ目は「<a href="ai-42days-1.html">AI 協働 42 日の記録：「プロジェクトをデザインする方法」をデザインする</a>」、二つ目は「<a href="ai-42days-2.html">AI の弱点を使い、コアは自分で書く</a>」です。pjdhiro は、2026 年 11 月 7 日から 12 月 18 日までの 42 日、AI（Claude）と一緒に、プロジェクトデザイン論のサイトを作りました。前の二つのノートでは、42 日の歩みと、AI との組み方を見ました。このノートでは、42 日の跡を、論の主張・フローの図・ほかの視点の三つから見直します。

「プロジェクトデザインのフロー」は、サイトに 12 月 9 日に載った図です。自分から作業を通って、環境へ出る流れを描いています。作業は、現状を分析する・構想する・設計する・実行する、の四つです。実行から設計へ戻る矢印があります。このノートでは、サイトのページを「作るもの」、ページを作るための規約や検査を「作り方」と呼びます。作り方は、規約・検査・ページの種類という部品に分かれました。

## 1　論の主張を、42 日の跡でテストする

<!--OPEN-->

この repo の設計仕様は、この repo を作ること自体も、論の事例に引くと書いています。そこで、論が書く主張を、42 日の跡に当ててみました。主張を書いた日より後の跡だけで見ています。

表に出る二つの台帳は、初日に置いたものです。見方の台帳は、AI が pjdhiro と同じように判断できるように、判断の基準を書いておく場所です。誤りの型の台帳は、AI がくり返す誤りを、型に分けて書いておく場所です。12 月 16 日には、見方の台帳から、毎回読む「芯」を切り出しました。

<!--UML:results 論の主張 | 主張の多くはこの作業を見ながら書かれたので、落ちにくいテスト-->

<div class="tablefit ks-stack"><table>
<thead><tr><th>論の主張（書いた日）</th><th>その日より後の跡</th><th>結果</th></tr></thead>
<tbody>
<tr><td>プロジェクト自体と進め方を、実行の中の気づきで両方直す（11-29）</td><td>11-30〜12-18 の 2,011 件のうち 807 件が、作るものと作り方を一つの変更で直した。作り方を触った 19 日すべてで、作るものも触った</td><td>通る</td></tr>
<tr><td>やり方そのものにもフィードバックする（11-29）</td><td>誤りの型の台帳を 125 回直した。規約の見直しの計画と芯の切り出しが入った</td><td>通る</td></tr>
<tr><td>着地点は対話の中で決まるので、先に決めない（11-22）</td><td>全体の像を描く試みは、どれも 11-22 より後</td><td>通る</td></tr>
<tr><td>四つの作業を、決まった手順の骨格として読まない（12-10）</td><td>計画を先に書いてから進めた所（順に進む読み）と、769 回直した見方の台帳から、あとで芯を切り出した所（戻る読み）の両方がある</td><td>決まらない（どちらの読みも立つ）</td></tr>
<tr><td>駆動源が Love のとき、その全体が Love駆動開発（12-09）</td><td>git の記録には残らない</td><td>確かめられない</td></tr>
</tbody></table></div>

<!--FIGURE:ai-42days-3-uml-->

落ちた主張はありませんでした。ただ、主張の多くは、この 42 日の作業を見ながら書かれました。そのため、このテストは落ちにくいものです。ほかのプロジェクトに当てるテストは、まだありません。

## 2　作ったものと、考えた跡を、フローに落とす

<!--OPEN-->

42 日に git で作ったものを、フローの図に落とします。pjdhiro は、git で作ったものと 42 日の作業を、こう見ています。<!--出どころ:decisions 2026-12-18-->

<strong>pjdhiro の言葉：</strong>git で作ったものが、デザインに必要な知識です。<br>commit された記号情報は、デザインのやり方に必要なものだし、作成者の私は、デザインをまさに実行している。Claude は、デザインのやり方の実装者。<br>ややこしいけど、100％ プロジェクトデザインだよ。commit、git、対話内容、Claude の生成、入力も出力も成果も。<br>プロジェクトデザインという対象か、プロジェクトデザインという実行か、ややこしいけど、分離できれば、100％ 材料だよ。<!--出どころ:decisions 2026-12-18-->

<figure class="glow-card reader-figure reader-figure--zoom" data-zoom data-zoom-title="図"><img src="../assets/img/ai-42days-flow-knowledge.svg" alt="プロジェクトデザインのフローに、git に commit した知識の札を置いた図。札は、フローの図の緑のラベルと同じ所に置き、git に入った日と、一つ目のノートの章の番号を添える。点線の札は、デザインを実行する pjdhiro と、デザインのやり方を実装する Claude。" style="width:100%" loading="lazy"><figcaption>図：git で作った知識を、フローの図に落とす（札の置き場は、<a href="../reader/design-flow.html">フローの図</a>の緑のラベルの置き場のとおり。日付は各ページが git に入った日）</figcaption></figure>

<table><tr><th>フローの所</th><th>git で作った知識（入った日）</th><th>一つ目のノートの章</th></tr><tr><td>駆動源</td><td>Love駆動開発（11-07〜。ワールドの仕様）・人生の駆動源（11-23）</td><td>0・2</td></tr><tr><td>自分</td><td>意識とは（前提。11-07 に移す）・自我の発達段階とは（11-07）</td><td>0・2</td></tr><tr><td>自分の入力</td><td>止観とは（11-25）・メタ認知とは（11-22）</td><td>2・3</td></tr><tr><td>自分の処理（頭：情報処理）</td><td>思考とは（11-25）・欠損駆動思考（前提。11-07）・心の状態で言葉はどう誤解されるのか（12-02）</td><td>0・2・3</td></tr><tr><td>自分の処理（心：感情処理）</td><td>感情処理とは（12-04）・不安とは・心理的防衛機制とは（11-12）・心理的安全性とは（11-07）</td><td>2・4</td></tr><tr><td>自分の出力</td><td>意思決定とは（11-18）・能力とは（11-26）</td><td>3</td></tr><tr><td>現状を分析する</td><td>心の現状分析手法（12-10。Love駆動開発の情報処理の認知・心理面）</td><td>5</td></tr><tr><td>構想する・設計する</td><td>構想とは（11-28）・デザインとは（11-29）・進め方をデザインする（12-06）</td><td>3・4</td></tr><tr><td>入れ子（設計の仕方を設計する）</td><td>規約・図の台本・ページの種類の検査・UML の印（12-09〜18）</td><td>6</td></tr><tr><td>外部・環境</td><td>経営学と金融の棚のページ（11-19）・プロジェクトマネジメントとは（12-07）・AI 社会（12-09）・知への信頼とは（12-08）</td><td>2・4・5</td></tr><tr><td>全体（システム）</td><td>創造の探索（前提。11-07）・数と回転の棚のページ（11-19）</td><td>0・3</td></tr><tr><td>凡例（円＝Being、矢印＝Doing）</td><td>クラスの変数と関数のようなもの（12-09）→ UML で書く試み（12-17）</td><td>5・6</td></tr></table>

図には、pjdhiro と Claude の役の札も、点線で置きました。pjdhiro の札は、図の「自分」の所にあります。

pjdhiro の言う「対象」と「実行」を分けると、次の表になります。フローの図の凡例は、円と箱を Being・状態・資源とし、矢印を Doing・振る舞い・変化としています。二つをこの凡例に当てたのは、Claude の読みです。

<table><tr><th></th><th>対象としてのプロジェクトデザイン</th><th>実行としてのプロジェクトデザイン</th></tr><tr><td>中身</td><td>commit した記号情報：ページ・概念の定義・図・規約・検査</td><td>42 日の作業：pjdhiro が考え・感じ・判断し、Claude が生成し、対話し、commit する</td></tr><tr><td>凡例に当てると</td><td>円・箱（Being・状態・資源）</td><td>矢印（Doing・振る舞い・変化）</td></tr><tr><td>git に残るか</td><td>残る（commit の中身）</td><td>跡が残る（commit の日付・回数・題・順）。本人が考え、感じていたことは残らない</td></tr></table>

git に残らない所について、pjdhiro はこう見ています。<!--出どころ:decisions 2026-12-18-->

<strong>pjdhiro の言葉：</strong>Claude がわからないのは、チャット中に、私が何を思考し、感じていたか、だけ。でも、対話のセッションの流れから推測はできる。だって、思考の代行は Claude がしてるんだから。<br>Claude のセッションログが、デザインの思考だね。<!--出どころ:decisions 2026-12-18-->

Claude は、作業ごとのセッションの記録を、git に入らない手元の置き場に書いてきました。その記録 1,048 本をフローの所に当てると、Claude の推奨と pjdhiro の判断のずれは、構想・設計・自分で多く、実行・現状の分析・フィードバック・改善で少なくなっていました。数の表は、前のノート「<a href="ai-42days-2.html">AI の弱点を使い、コアは自分で書く</a>」の 2 章に載せています。

## 3　ほかの視点で見る

<!--OPEN-->

42 日は、いくつもの視点で切り取れます。三つのノートでは、フローの図のほかに、UML（一つ目のノートの 5 章）・アジャイル（一つ目のノートの 6 章）・発散と収束（二つ目のノートの 1 章）・エフェクチュエーション（一つ目のノートの 1 章と、二つ目のノートの 1 章）の視点を使いました。この章では、エフェクチュエーションの原則を一つの表にまとめ、デザイン思考からも見ます。repo の文書から見える視点も並べます。

サイトが書いているやり方と概念も、42 日の跡に当ててみました。たとえばエフェクチュエーションの五つの原則や、プロジェクトデザインの一旦の定義「進めながら作り直していく営み」です。

<figure class="glow-card reader-figure reader-figure--zoom" data-zoom data-zoom-title="下地は「プロジェクトデザインのフロー」（2026-12-18 の版を写した）"><img src="../assets/img/ai-42days-flow-concepts.svg" alt="プロジェクトデザインのフローの図に、当たるやり方と概念の名を乗せた図" loading="lazy"><figcaption>下地は「プロジェクトデザインのフロー」（2026-12-18 の版を写した。入れ子の札の語は、今の図に合わせた）。札は、サイトのページの語を短くしたもの。当て方は Claude の読み。</figcaption></figure>

pjdhiro は、42 日の作業を、エフェクチュエーションの視点でも見ています。<!--出どころ:decisions 2026-12-18-->

<strong>pjdhiro の言葉：</strong>私の今回の作業は、デザイン版のエフェクチュエーションとも呼べるものです。<!--出どころ:decisions 2026-12-18-->

エフェクチュエーションは、熟練の起業家がどう決めているかを調べてまとめた論で、五つの原則を持ちます。五つの原則は、手元にある手段から始める「手中の鳥」、失ってよい以上を賭けない「許容できる損失」、早いうちに仲間と組む「クレイジーキルト」、驚きを機会にする「レモネード」、制御できることに力を注ぐ「飛行機のパイロット」です。

サイトの UML（プログラムの組み立てを図で描く、決まった書き方）の図では、「<a href="../reader/psyche-effectuation.html">エフェクチュエーションを実際にやるときの、細かな知識</a>」のページが、五つの原則に「なぜ、それをやるのか」を足した六つの操作を持ちます。各操作が頼るページは、図では «use» の線で示します。

42 日の跡に当てると、次のようになります。

<table><tr><th>操作</th><th>42 日の跡</th><th>頼るページ（«use»）</th></tr><tr><td>なぜ、それをやるのか</td><td>駆動源の Love を書いた（Love駆動開発の読み物を 11 月 9〜23 日に 355 回直した）</td><td>止観とは</td></tr><tr><td>手中の鳥</td><td>手元の四つのサイトを一つにまとめて始めた</td><td>AI 壁打ちを調査に使う ほか 2 枚</td></tr><tr><td>許容できる損失</td><td>四つの repo は消さずに非公開で残した。コアだけは本人が書いた</td><td>心の現状分析手法・メンバーの自我の発達段階から、進め方をデザインする ほか 3 枚</td></tr><tr><td>クレイジーキルト</td><td>Claude と組み、外の AI にもレビューを頼んだ</td><td>プロジェクトの進め方をデザインする ほか 3 枚</td></tr><tr><td>レモネード</td><td>AI の弱点を使い道に変えた。誤りを型にし、台帳を 125 回直した</td><td>現状をどう分析するか・進め方をデザインする ほか 7 枚</td></tr><tr><td>飛行機のパイロット</td><td>制御しきれない AI の出力の代わりに、規約・検査に力を注いだ</td><td>現状をどう分析するか・進め方をデザインする ほか 3 枚</td></tr></table>

デザイン思考では、共感が入口になります。pjdhiro は、42 日の作業を、デザイン思考の視点でも見ています。次の言葉の「目撃者」を、pjdhiro は「睡眠夢を見ている私のような、見るだけの私」と説明しています。止観は、心を静め、ありのままに観ることです。<!--出どころ:decisions 2026-12-18-->

<strong>pjdhiro の言葉：</strong>私自身を、止観という手法で、共感的に見る。目撃者以外を対象として扱うことで。<!--出どころ:decisions 2026-12-18-->

サイトの跡を日付で並べると、次のようになります。

<table><tr><th>日</th><th>跡</th></tr><tr><td>11-14</td><td>Love駆動開発の読み物に、止観の見方を足した</td></tr><tr><td>11-17</td><td>「<a href="../reader/empathy.html">共感とは</a>」のページが入った</td></tr><tr><td>11-25</td><td>「<a href="../reader/shikan.html">止観とは</a>」のページが入った</td></tr><tr><td>12-12</td><td><a href="../reader/psyche-asis.html">心の現状分析手法</a>の冒頭に、この手法はデザイン思考でいう共感の、pjdhiro のやり方でもある、と書いた</td></tr><tr><td>12-18</td><td>「<a href="../reader/witness.html">目撃者とは</a>」のページを組み立てた。クラスの図に、目撃者そのものは対象にならない、と書いた</td></tr></table>

repo の文書（計画・規約・道具・調べの記録）を日付で読むと、ほかにも視点が見つかります。

<table><tr><th>視点</th><th>日付で見える跡</th></tr><tr><td>決まりがだんだん固くなる</td><td>決まりは、まず文で書き、次に確かめの文を足し、最後に Claude の作業を止める仕組み（hook）にした。その仕組みは 11-10 に一つ、12-14〜16 に三つ入った</td></tr><tr><td>外の目の広がり</td><td>11-10 に週のレビュー、11-17 に別の AI（Fable）のレビュー、12-01 に ChatGPT にレビューを頼む道具、12-13 に note と検索の計測、12-18 に ChatGPT のレビューの予約帳</td></tr><tr><td>照合の段</td><td>創造の探索 のサイトで、LLM の回答 → 二次文献 → 原典の本文 → 本人が典型例と判断、と照合が深まった（11-08〜11・12-03・12-09〜10）</td></tr><tr><td>切り出しの周期（AI が一度に読める量への環境適応）</td><td>規約が長くなるたびに分けた（11-08・11-10・11-19・12-01・12-16）。字数の上限を決めたのは五回目</td></tr><tr><td>速さの違う二つの周期</td><td>論の要約のページ（wiki）は、Love駆動開発の直しにつれて 11-16〜17 に約 80 回作り直した。11-24 からは週に一度にした</td></tr><tr><td>消さずにしまう</td><td>42 日より前の材料（創造の探索 の調べの記録 約 700・wiki 約 200・意識とは と欠損駆動思考の仕組み）は消さず、「今は使わない」の札を付けた</td></tr><tr><td>書けなかった所を残す</td><td>12-17 にクラスで書けなかった所を記録し、12-18 に「自己は計算機科学で記述するとどうなるのか」の調べを始めた。12-16 には、捨てた印の経緯を残した</td></tr></table>

どの視点も、42 日の一面です。書くこと・照らすこと・誤りを型にして直すことは、Claude が回していたと読めます。何を範囲にし、どう組み、どこに置くかでは、pjdhiro の判断が Claude の推奨と分かれることが多くありました（二つ目のノートの 2 章）。

## この使い方が働く条件

<!--OPEN-->

🚧 工事中です。

## 段階によって、このやり方はどう読まれるか

<!--OPEN-->

🚧 工事中です。

## AI がこのページを使うとき

<!--OPEN-->

<a id="ks-ai"></a>このページは、AI に読ませて使うこともできます。<a class="info-i" href="#ks-ai-howto" aria-label="AI に読ませる使い方について"></a>

<details id="ks-ai-howto" data-peek hidden><summary>AI に読ませる使い方</summary>

たとえば、このページの URL や原稿を Claude や ChatGPT に渡して、自分のプロジェクトの進め方を AI と組み立てる相手をさせるときです。そのとき AI に守ってほしいことを、本文から抜き出して、次の畳みに並べています。

</details>

<details><summary>AI に守ってほしいこと</summary>

#### いつ使うか

- AI と組んで、プロジェクトの進め方そのものを作るとき
- AI に任せる所と、自分で書く所の分け方に迷うとき

#### 一つに丸めない

- 一事例です。平均して読まず、誰にでも当てはまる手順や、勧める方法として読まないでください
- 42 日の作業が設計だったかどうかは、pjdhiro の問いとして置いています。AI の読みで結論づけないでください

#### 何を返すか

- フローの図や視点への当て方は、AI の読みとして示し、決めるのは本人に委ねます
- 原典や本人の記録に根拠の無い枠組みや名前を、作って足しません

#### 本人の言葉と、AI の説明を分ける

- 「pjdhiro の言葉：」のカードは、本人の言葉です。ほかの文は、Claude が書いた説明です
- AI のまとめを、本人の言葉として書き戻しません

</details>

## 関連するページ

<!--OPEN-->

<a id="ks-links"></a>AI 協働 42 日は、三つのノートに分けています。

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="ai-42days-1.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">AI 協働 42 日の記録：「プロジェクトをデザインする方法」をデザインする</span><span class="reader-linkcard__sub">42 日の歩みを、時期ごとにフローの図に当ててたどる。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/ai-collab/ai-42days-1.html</span></span>
</a>
<a class="reader-linkcard glow-link" href="ai-42days-2.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">AI 協働 42 日の進め方：AI の弱点を使い、コアは自分で書く</span><span class="reader-linkcard__sub">理解負債への手当てと、AI の弱点を使い道に変えた六つのやり方。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/ai-collab/ai-42days-2.html</span></span>
</a>
</div>

AI協働のやり方を書いたほかのノートは、ガイドのページに並べています。

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="shelf-ai-collab.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">AI協働のやり方の案内</span><span class="reader-linkcard__sub">プロジェクトデザイン論のサイトを作るプロジェクトで、AI とどう協働してきたかを書いたノートの一覧。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/ai-collab/shelf-ai-collab.html</span></span>
</a>
</div>

## 出典

<!--OPEN-->

このページが引いた、サイトのページと記録です。数は、repo の git の記録と、規約・台帳から数えました。

- [プロジェクトデザインのフローの案内 — 自分から、作業を通って環境へ出る流れ](../reader/design-flow.html)
- [Love駆動開発と呼びたいもの β](../reader/love-driven-dev.html)
- [このサイトを、UML で読む：論の概念と、ファイルと使われ方](../reader/site-uml.html)
- [エフェクチュエーションを実際にやるときの、細かな知識](../reader/psyche-effectuation.html)
- [共感とは](../reader/empathy.html)
- [止観とは](../reader/shikan.html)
- [心の現状分析手法（私の場合） — 現状分析のフレームワーク、pjdhiro の実践の一事例](../reader/psyche-asis.html)
- [目撃者とは](../reader/witness.html)
- [プロジェクトデザイン論の repo（git の記録・規約・台帳）](https://github.com/uminomae/project-design-theory)
