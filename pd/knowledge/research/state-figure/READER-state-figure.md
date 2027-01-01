# 心の状態遷移を描く

<!-- 工事中（2026-12-31）。reader/state-figure.html に組み立てる（noindex・題は仮）。種類は道具で、画面はアプリの形。画面そのものは雛形（scripts/reader-state-figure-template.html）が持ち、この原稿は i の窓に入る説明だけを持つ。画面に文章を足さない。
言葉の意味は state-loop、手順は psyche-asis-loop、当ててみた記録は state-loop-cases が持つ。STATE-FIGURE の印は pd/scripts/state_figure_markup.py が、Claude に渡す文と見本の値に替える。状態の一覧の data-hold・data-press は pd/scripts/state-figure.test.mjs が図の部品と照らす -->

## 使い方

<!--OPEN-->

物語の中の一人の心が、場面ごとにどんな状態にあり、どう移り変わったかを、一枚の図にします。値を読むのは自分の Claude、図を描くのはこの画面です。

1. 物語の URL か文章を入れて、「Claude に読ませる」を押します。頼む文の入った Claude が開きます。「サンプルの URL を入れる」を押すと、貼らずに試せます。
2. Claude の画面で、送ります。値（JSON という形の文字）が返ります。長い文章を入れたときだけ、文章がコピーされるので、入力欄の終わりに貼ってから送ります。
3. 回答をコピーして、この画面に戻り、「Claude の回答を貼り付けてください」の欄に貼り付けます。貼らずに「図にする」を押しても、コピーした回答から描けます。

使うには、claude.ai のアカウントが要ります。利用枠は、自分のものを使います。会員だけのページなど、Claude が開けない URL もあります。そのときは、文章を入れてください。青空文庫の作品のページは、URL をそのまま入れられます。

## 五つの値

物語を二つから六つの場面に分け、「[恐れと囚われの状態遷移モデルとは](state-loop.html)」（工事中）の見方で、場面ごとに五つの値を読みます。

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

## 状態の一覧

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

## 図の見方

<div><div class="tablefit ks-stack"><table><thead><tr><th>図の部品</th><th>表しているもの</th></tr></thead><tbody>
<tr><td>丸</td><td>場面ごとの状態。起きた順に並ぶ</td></tr>
<tr><td>右上の丸</td><td>その人の目標。途中で変わったら、はじめの目標も残る</td></tr>
<tr><td>紺の矢印（能動）</td><td>目標へ向けて、その人がしたこと</td></tr>
<tr><td>茶の破線（Falling）</td><td>選んだのでなく、気づくとなっていたこと</td></tr>
<tr><td>太い茶の破線（変わっている）</td><td>Falling のうち、「囚われ」がゆるんだ動き</td></tr>
<tr><td>下の表</td><td>場面ごとの五つの値と、そう読んだわけ</td></tr>
</tbody></table></div></div>

はじめは「やりとりも読む」が選んであり、現状から目標へ向かう図の下に、お店や相手とのやりとり（接点）を並べた、二段の図になります。やりとりがうまく進んで見える間に、心がどんな状態にあるかを見比べられます。やりとりの無い物語のときや、選ぶのをやめたときは、上の段だけの図になります。

<div><div class="tablefit ks-stack"><table id="sf-touches"><thead><tr><th>二段の図の部品</th><th>表しているもの</th></tr></thead><tbody>
<tr><td>下の段の丸と四角</td><td>接点。中の字は形（札・声など）。四角は、言葉のやりとりでない動作</td></tr>
<tr><td>縁の色</td><td>だれから始めたか</td></tr>
<tr><td>横の破線の上と下</td><td>上は、相手の予定どおりの接点。下は、予定に無かったものと、成り立たなかったもの（×）</td></tr>
<tr><td>本人の言葉</td><td>文章にある、そのときの言葉</td></tr>
<tr><td>丸の下の太い横線</td><td>その状態のあいだに起きた接点の範囲</td></tr>
</tbody></table></div></div>

二段の図は、起きた順に並べたもので、幅は時間の長さを表しません。接点の書き方は、お客さんの道のりを書く記法 [CJML](https://cjml.no/) の v3.0（© SINTEF、[CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.ja)）に倣い、記号を字に替えて、心の状態を足しました。二段の図と、接点の入った狭い画面の図も、同じ CC BY-SA 4.0 です。

性格の判定や助言は出ません。

## 使う前に

- **一つの読みです。** 同じ文章でも、読むたびに値が少し変わることがあります。しっくり来ない所は、チャットで「ここは違う」と返すと、読み直せます。
- **原文から読むほうが、読みの元をたどれます。** あらすじや解説から読むと、書いた人の解釈も混ざります。
- **引用は、確かめきれません。** 文章を入れたときだけ、引用がその中にあるかを照らし、無いものを知らせます。
- **実在の人のことは、だれか分からない形で書いてください。** 名前や、だれか分かることは書かずに試せます。
- **このサイトは、入れた文章も、返ってきた値も受け取りません。** 図は、開いている画面の中で描きます。入れた文章と値は、このタブを閉じると消えます。このページの閲覧の状況は、Google アナリティクスで計測しています。

## Claude に渡す文

この文の終わりに、入れた URL か文章が付きます。Claude を開くリンクには長さの限りがあり、日本語は一字が九字分になるので、英語で書いています。

<!--STATE-FIGURE-->
