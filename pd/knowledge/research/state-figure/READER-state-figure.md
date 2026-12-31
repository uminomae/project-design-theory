# 心の状態遷移を描く

<!-- 工事中（2026-12-31）。reader/state-figure.html に組み立てる（noindex・題は仮）。種類は道具。言葉の意味は state-loop、手順は psyche-asis-loop、当ててみた記録は state-loop-cases が持ち、ここでは解説し直さない。
STATE-FIGURE の印は pd/scripts/state_figure_markup.py が、入力欄・見本・Claude に渡す文に替える。状態の一覧の data-hold・data-press は pd/scripts/state-figure.test.mjs が図の部品と照らす -->

<div class="reader-lead glow-card" id="sf-gist"><span class="reader-lead__label">ざっくりいうと</span>
<p>このページは、pjdhiro の依頼で Claude が作った、物語から心の動きの図を描く道具です。</p>
<p>分かること：物語の中の一人の心が、場面ごとにどんな状態にあり、どう移り変わったかが、一枚の図で分かります。</p>
<p>結果の限り：場面ごとの値は Claude が文章から読んだ一つの読みで、診断ではありません。</p>
<p>使い方：物語を貼り、自分の Claude に読ませ、返ってきた値をこのページに戻すと、図が出ます。数分でできます。</p>
</div>

<p class="reader-summary__title">概要</p>

<p class="reader-lead"><span class="reader-lead__label">問い</span>物語の人物は、同じことに、はじめと終わりで違う応じ方をします。その間に、心はどう動いたのでしょうか。</p>

「[恐れと囚われの状態遷移モデルとは](state-loop.html)」（工事中）の見方で、文章から五つの値を読み、図にします。値を読むのは、読む人の Claude です。図を描くのは、このページです。

## 図を描く

<!--OPEN-->

<!--STATE-FIGURE-->

## 何を読み、何が出るか

<!--OPEN-->

物語を二つから六つの場面に分け、場面ごとに五つの値を読みます。その組み合わせに、状態の名前を付けます。

### 読むもの：場面ごとの五つの値

<figure class="glow-card reader-figure sf-five"><svg viewBox="0 0 400 236" role="img" aria-label="円が心の内側。中心に恐れ、それを囲む囚われ、いちばん外の輪に耐性がある。左の外から圧がかかり、右の外から支えが届く">
<g fill="var(--white)" stroke="var(--navy)" stroke-width="1.8"><circle cx="200" cy="118" r="106" fill="#eef0f7"/><circle cx="200" cy="131" r="72" stroke-dasharray="6 5"/><circle cx="200" cy="145" r="36" stroke="var(--coral)" stroke-width="2.2"/></g>
<g font-size="17" font-weight="500" text-anchor="middle" fill="var(--ink)"><text x="200" y="151" fill="var(--coral)">恐れ</text><text x="200" y="92">囚われ</text><text x="200" y="42">耐性</text><text x="26" y="100">圧</text><text x="374" y="100">支え</text></g>
<g fill="none" stroke="var(--navy)" stroke-width="2.2"><path d="M10 118H88M80 112L89 118L80 124"/><path d="M390 118H312" stroke-dasharray="6 5"/><path d="M320 112L311 118L320 124"/></g></svg></figure>

<div><div class="tablefit ks-stack"><table><thead><tr><th>値</th><th>何を読むか</th><th>書き方</th></tr></thead><tbody>
<tr><td>恐れ</td><td>心が守ろうとしている弱いところ。何が失われるのを恐れているか</td><td>言葉で書く</td></tr>
<tr><td>囚われ</td><td>その守りに、どれだけ強く囚われているか。強いほど、考えるより先に守りが出る</td><td>強い / 中くらい / ゆるい</td></tr>
<tr><td>耐性</td><td>持ちこたえる力。体力や、心に残っている人や経験など</td><td>足りている / ぎりぎり / 尽きる</td></tr>
<tr><td>圧</td><td>外からかかる負荷。迫る刻限や、人の言葉など</td><td>小さい / 迫る / 続くが、収まる / 超える</td></tr>
<tr><td>支え</td><td>人や機会などの、外の助け</td><td>だれ・何かと、活用しているか</td></tr>
</tbody></table></div></div>

文章から読めない値は「読めない」と書きます。

### 状態の一覧：値から付く名前

名前は、「囚われ」の強さと、「圧」の大きさで決まります。「圧」は、「耐性」や「支え」と比べた大きさです。例は、仕事で「あの件、どうなった？」と聞かれたときの様子です。

<div><div class="tablefit ks-stack"><table id="sf-states"><thead><tr><th>状態</th><th>囚われ</th><th>圧</th><th>例・意味</th></tr></thead><tbody>
<tr data-hold="中くらい ゆるい" data-press="小さい"><td>いつも通り</td><td>中くらいか、ゆるい</td><td>小さい</td><td>すらすら答える</td></tr>
<tr data-hold="中くらい ゆるい" data-press="迫る"><td>揺れている</td><td>中くらいか、ゆるい</td><td>迫る</td><td>言葉に詰まる</td></tr>
<tr data-hold="強い" data-press="小さい 迫る 続くが、収まる 超える 読めない"><td>守っている</td><td>強い</td><td>どの大きさでも（読めなくても）</td><td>むっとして、話を変える</td></tr>
<tr data-hold="中くらい ゆるい" data-press="続くが、収まる"><td>抱えている</td><td>中くらいか、ゆるい</td><td>続くが、収まる</td><td>「まだ決まっていません」と言い、一緒に考える</td></tr>
<tr><td>変わっている</td><td>前の場面より、ゆるんでいく</td><td>どの大きさでも</td><td>状態と状態の間の動き。図では、丸でなく太い矢印になる</td></tr>
<tr data-hold="中くらい ゆるい" data-press="超える"><td>名前が無い</td><td>中くらいか、ゆるい</td><td>超える</td><td>まだ名前を付けていない組。図では、破線の丸になる</td></tr>
<tr><td>？</td><td>読めない</td><td>読めない</td><td>「囚われ」が読めないか、「囚われ」が強くない所で「圧」が読めないとき。図では、破線の丸になる</td></tr>
</tbody></table></div></div>

守っているのは、悪い状態ではありません。だれの心にもある働きです。

### 出るもの：一枚の図

<div><div class="tablefit ks-stack"><table><thead><tr><th>図の部品</th><th>表しているもの</th></tr></thead><tbody>
<tr><td>丸</td><td>場面ごとの状態。起きた順に並ぶ</td></tr>
<tr><td>右上の丸</td><td>その人の目標。途中で変わったら、はじめの目標も残る</td></tr>
<tr><td>紺の矢印（能動）</td><td>目標へ向けて、その人がしたこと</td></tr>
<tr><td>茶の破線（Falling）</td><td>選んだのでなく、気づくとなっていたこと</td></tr>
<tr><td>太い茶の破線（変わっている）</td><td>Falling のうち、「囚われ」がゆるんだ動き</td></tr>
<tr><td>下の表</td><td>場面ごとの五つの値と、そう読んだわけ</td></tr>
</tbody></table></div></div>

性格の判定や助言は出ません。

## 使う前に

<!--OPEN-->

- **一つの読みです。** 同じ文章でも、読むたびに値が少し変わることがあります。しっくり来ない所は、チャットで「ここは違う」と返すと、読み直せます。
- **原文から読むほうが、読みの元をたどれます。** あらすじや解説から読むと、書いた人の解釈も混ざります。
- **実在の人のことは、だれか分からない形で書いてください。** 名前や、だれか分かることは書かずに試せます。
- **このサイトは、貼った文章も、返ってきた値も受け取りません。** 図は、開いている画面の中で描きます。ページを閉じると消えます。このページの閲覧の状況は、Google アナリティクスで計測しています。

## このページの作り方

このページは、pjdhiro の依頼で、Claude が作りました（2026-12-31）。五つの値と状態の名前は「[恐れと囚われの状態遷移モデルとは](state-loop.html)」（工事中）から、図の形は「[二つの物語で、心の状態の移り変わりを見る](state-loop-cases.html)」（工事中）から取りました。見本のうち、三井寿の値は、作品を紹介する記事で出来事を確かめて、Claude が読んだものです。
