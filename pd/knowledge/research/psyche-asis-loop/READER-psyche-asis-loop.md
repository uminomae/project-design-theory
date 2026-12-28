# 現状分析を、心の状態遷移につなぐ

<!-- 下書き（2026-12-27）。種類はアダプタ。心の現状分析手法で見たものを、心の状態遷移の五つの値へ渡す所だけを持つ。状態の意味と名前は state-loop、手順と物語の事例は project-pattern-state、手法の中身は psyche-asis が持ち、ここには写さない（2026-12-28 に分け直した） -->

<div class="reader-lead glow-card" id="pal-gist"><span class="reader-lead__label">ざっくりいうと</span>
<p>このページは、pjdhiro の依頼で Claude が、心の現状分析手法と心の状態遷移をつなぎ、手法で見たものを、五つの値に受け取る対応を書いています。</p>
<p>問い：心の現状は、何が変わると、どう動くのでしょうか。</p>
<p>今のところの答え：手法で見たものを、恐れ・囚われ・耐性・圧・支えの五つの値で受け取ると、いまの状態になります。圧と、耐性や支えとの釣り合いが動くと、囚われが強まったり、ゆるんだりして、状態が移ります。</p>
<p>骨格：手法の見方から五つの値を受け取り、一つの場面で通してみます。それから、意味・手順・物語の例を持つページへ進みます。</p>
</div>

つないでいるのは、次の二つのページです。

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="psyche-asis.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">心の現状分析手法（私の場合）</span><span class="reader-linkcard__sub">人や自分の心のいまを、五つの見方で見る、pjdhiro のやり方</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/psyche-asis.html</span></span>
</a>
<a class="reader-linkcard glow-link" href="state-loop.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">心の状態遷移とは（工事中）</span><span class="reader-linkcard__sub">どの恐れが、どのくらいの囚われの強さで出ているか。その移り変わり</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/state-loop.html</span></span>
</a>
</div>

<p class="reader-summary__title">概要</p>

<p class="reader-lead"><span class="reader-lead__label">問い</span>心の現状を分析すると、いまの状態が見えます。では、その状態は、何が変わると、どう動くのでしょうか。</p>

<div class="reader-lead"><span class="reader-lead__label">今の答え</span>
<p>心の現状分析手法は、ある時の心のいまを見ます。見たものを五つの値で書いておくと、どの値が変われば、次にどこへ動きうるかを考えられます。</p>
<p>圧が耐性を超えると、守りに入りやすくなります。守りへの囚われが強いままなら、耐性が戻っても、守りは続くことがあります。圧が耐性に収まり、つらいまま抱えていられると、囚われがゆるみはじめることがあります。</p>
<p>これは、『走れメロス』と『葬送のフリーレン』から読み取った見方で、いつ動くかまでは言えません。</p>
</div>

## 手法で見たものを、五つのプロパティで受け取る

<!--OPEN-->

<a id="pal-core"></a>**これは、スピード重視版です。完璧ではなく、随時更新中です。** 現場の判断は、秒で行われます。細部まで要ることは少なく、精密さより速さが効く場面が多くあります。そこで、実務者と、はじめて使う人のために、五つだけで書いています。熟練したデザイナーに向けて、プロパティや心の力動を細かく書くことは、これからも続けます。

「[心の現状分析手法](psyche-asis.html)」には、五つの見方があります。そこで見たものを、次の五つで受け取ります。

<!--UML:interface 手法で見たものを、五つの値で受け取る-->
<div><div class="tablefit ks-stack"><table><thead><tr><th>プロパティ</th><th>何を見るか</th><th>手法の、どこで見るか</th></tr></thead><tbody>
<tr><td><b>恐れ</b>（自分・心理資源）</td><td>どんな弱い所・悪い所を、守れないことを恐れているか</td><td><a href="psyche-asis.html#pa-81">照らし合わせる</a>（型）と、<a href="psyche-asis.html#pa-load">要因に分ける</a>（穴）</td></tr>
<tr><td><b>囚われ</b>（自分・心理資源）</td><td>その守りに、どれだけ強く囚われているか</td><td><a href="psyche-asis.html#pa-81">照らし合わせる</a>（レベル）</td></tr>
<tr><td><b>耐性</b>（自分・心理資源）</td><td>どれだけ持ちこたえられるか</td><td><a href="psyche-asis.html#pa-load">要因に分ける</a>（耐性）。自分と人の境を保てるか、も入る</td></tr>
<tr><td><b>圧</b>（外部環境）</td><td>環境から、心にかかる負荷</td><td><a href="psyche-asis.html#pa-load">要因に分ける</a>（圧）</td></tr>
<tr><td><b>支え</b>（外部環境）</td><td>人や機会などの外部資源。活用すると、耐性に効く</td><td>項目としては無い。負荷を外へ逃がす力や、回復の機会として書かれた所に当たる、と読んだ</td></tr>
</tbody></table></div></div>

<!--FIGURE:psyche-asis-loop-uml-->

残る三つの見方は、値にはなりません。

- **[初期化する](psyche-asis.html#pa-zero)と、[溶け込む](psyche-asis.html#pa-merge)は、値を読む側の構えです。** 見る人が揺れたままだと、値も揺れます。
- **[モデル化する](psyche-asis.html#pa-axes)は、値から動きを考える所です。** 圧が穴にかかったとき、守り（防衛）へ寄るのか、健全な制御で扱えるのかを見ます。[心の状態遷移](state-loop.html)がつながるのは、ここです。

### 一つの場面で、通してみる

<a id="pal-pass"></a>『走れメロス』の、峠の下で力が尽きた場面を例にします。

1. **照らし合わせる：** 「私は不信の徒では無い」と自分をかばっています。裏切り者になりうる自分を守れないことを、強く恐れていそうです。恐れと、強い囚われを受け取ります。
2. **要因に分ける：** 日没と友の命が、圧です。疲れ切って、耐性は尽きています。頼れる人もそばにいません。
3. **モデル化する：** 圧が耐性を超え、守りへ寄っています。最後は、運命のせいにして投げ出します。いまの状態は「守っている」です。
4. **この先を考える：** 眠りと水があれば、耐性は戻りそうです。けれども、囚われが強いままなら、走れるようになっても、守りは続くかもしれません。

三つめまでが、現状分析です。四つめが、状態遷移を足して見えるようになる所です。実際の物語がどう動いたかは「[『走れメロス』の例](project-pattern-state.html#pps-melos)」（工事中）でたどれます。

## このあと、どこへ進むか

<!--OPEN-->

<a id="pal-next"></a>五つの値を受け取ったら、したいことに合わせて進みます。

- **値の組み合わせに、名前を付けたい：** 「[状態に、名前を付ける](state-loop.html#五つの状態)」（工事中）に、いつも通り・揺れている・守っている・抱えている、の見分け方があります。
- **その場で、すばやく見たい：** 「[その場で、すばやく見る](project-pattern-state.html#pps-quick)」（工事中）に、七つの順があります。
- **一つの事例を、時間をかけて書き表したい：** 「[六つの手順](project-pattern-state.html#pps-steps)」（工事中）へ。Claude に手伝ってもらう[入口](project-pattern-state.html#pps-ask)もあります。
- **物語の例で、動きを見たい：** 「[二つの物語で、やってみた](project-pattern-state.html#pps-stories)」（工事中）へ。現状と目標・成果の図（As-Is/To-Be 分析）に載せています。

現状分析のほかの手法は「[プロジェクトの現状を、どう分析するか](situation-analysis.html)」で見渡せます。

## 保持論点

- 圧が耐性を超えたのに、囚われがまだ強まっていない所を、何と呼べばよいのでしょうか。いまは名前がありません。
- 守りが、自分に向くのか、人に向くのかは、五つの値のどこで受け取ればよいのでしょうか。手法の「自と他」の軸に当たるものが、まだありません。
- 固着の強さを、手法は耐性に重ねています。囚われの強さと、どう分ければよいのでしょうか。

## このページについて

<!--OPEN-->

このページの文責は Claude です。五つの見方は、pjdhiro のやり方です。五つの値への対応づけは、Claude の案です（2026-12-28）。『走れメロス』は、原文を読んで引きました。

## 出典

- 太宰治「走れメロス」（[青空文庫](https://www.aozora.gr.jp/cards/000035/files/1567_14913.html)。底本は『太宰治全集3』ちくま文庫、1988 年）

手法と、心の状態遷移のもとになった論の原典は、それぞれのページの出典にあります。
