# 自己は計算機科学で記述するとどうなるのか

<!-- 工事中（2026-12-18 に書き始めた）。reader/witness-and-code.html に組み立てる（noindex）。読者に出すかは pjdhiro が決める。種類はアダプタ（adapter）。親は概念ページ「目撃者とは」（../witness/READER-witness.md）。材料と照合の状態は同じディレクトリの README.md と SURVEY-A〜F。このページに載せたのは、本文照合済の出典だけ。 -->

<div class="reader-lead glow-card" id="wc-gist"><span class="reader-lead__label">ざっくりいうと</span>
<p>このページは、pjdhiro の問いに、Claude が原典を調べて答え、目撃者（見ていて見られない自己）を、計算機科学の自分を扱うプログラムと自己の模型の論につないでいます。</p>
<p>問い：見ていて、それ自身は見られない自己を、計算機科学の言葉で書くと、どうなるのでしょうか。</p>
<p>今のところの答え：見る働きを部品として書くと、それを見る部品が要るかという後退が出て、その止め方は論ごとに分かれます。</p>
<p>骨格：機械の self をどこに置くかから始め、反射の塔・輪と不動点・盲点・瞑想の模型・動かす模型の順に論を読み、並べて分かることへ進みます。</p>
</div>

<p class="reader-summary__title">概要</p>

<p class="reader-lead"><span class="reader-lead__label">問い</span>見ていて、それ自身は見られない自己を、計算機科学の言葉で書くと、どうなるのでしょうか。</p>

<div class="reader-lead"><span class="reader-lead__label">今の答え</span>
<p>計算機科学では、見る働きは、一段上の処理器・自分を表す別のオブジェクト・模型の上の層・外から決める値などに置かれてきました。置き場所は論ごとに違います。</p>
<p>どの書き方でも、見る働きを部品として書くと、その部品を見る部品が要るのか、という後退の問いが出ます。止め方は一つではありません。無限の段をそのまま置く、段の外に見られない処理器を一つ置く、輪や不動点で閉じる、見えない所を残す、などに分かれます。</p>
</div>

## 見ている自分は、プログラムに書けるか

<!--OPEN-->

<a id="wc-define"></a>1982 年、ブライアン・カントウェル・スミスは、自分の処理について推論できるプログラムの言語を作りました。そのとき、人の直観に沿った反射を模型にしようとする狙いを、次の望みとして書いています。

> 「based on a vague desire to locate the self of the machine at some level or other」（Smith 1982, p.93）
> 機械の self を、どこかの段に置きたいという漠とした望みにもとづく。

このページは、この「self をどこに置くか」を、[目撃者とは](witness.html)の定義から問い直します。目撃者は、思い・感じ・体・世界を見ていて、それ自身は見られるものにならない、とされる見る働きです。このページでは、この目撃者を「自己」と呼んで進めます。

目撃者を自己と同じとするかは、伝統によって違います。サーンキヤやシャンカラは、目撃者を自己の呼び名にしました。アビダルマやヒュームは、見ることはあっても、それを変わらない自己とはしません。この違いは、目撃者とはのページに任せます。

計算機科学で自己を書くと、定義の後ろ半分が問題になります。「それ自身は見られない」です。プログラムは書かれたものなので、書けば見られるものになります。見る働きを書いた途端に、それを見る働きが要るのではないか、という問いが出ます。このページでは、この問いを後退と呼びます。

<details><summary>注 — このページが扱う範囲</summary>

このページは、計算機科学の側の書き方だけを並べます。自己が何かを、計算機科学の論で決めるのではありません。並べた論の多くは、瞑想や自己の感じを書こうとしたものではありません。プログラムが自分の処理を扱う仕組みを作るために、同じ形の問いに出会ったものです。

</details>

## 一覧 — 二つの問いで、計算の論を並べる

<!--OPEN-->

<a id="wc-table"></a>どの論にも、同じ二つの問いを当てます。一つめは、見る働きを、どこに置いているかです。二つめは、見ることを見るのは何か、という後退を、どこで止めているかです。

<!--UML:interface 自己の置き場所-->
<div class="tablefit cols-3">

| 論 | 見る働きをどこに置くか | 後退をどこで止めるか |
|---|---|---|
| スミス（3-Lisp） | 一段上の処理器に置きます。下と同じ言語で書かれた、同じ形のプログラムです | 止めません。無限の段を定義に入れ、上の段はみな同じなので情報は有限だ、と言います |
| マース | 自分を表す別のオブジェクト（メタオブジェクト）に置きます | 段は要るときだけ作り、段の外に、別の言語で書いた暗黙の処理器を置きます |
| 渡部と米澤（ABCL/R） | オブジェクトごとに一つずつの、メタオブジェクトに置きます | 無限の段のうち、触れた段だけを作ります |
| Smalltalk-80 | self は、メッセージを受けて動いている受け手そのものを指します | クラスのクラスをたどると、一段上で輪になって閉じます |
| ワンドとフリードマン | 上の段の全体を、一つの引数にまとめます | 段の全体を、不動点として一つの式で外から書きます |
| 不動点定理 | 自分の名を外から受け取らず、自分の記述を自分に入れます | 自分を参照する条件の解として、一度に決めます |
| フォン・ノイマン | 自分を調べる者を置きません。前もって持った自分の記述を読みます | 生きて動いている自分を見ず、止まった記述に替えます |
| トンプソン | 自分の原始コードを読む機械は、その原始コードには書かれていません | 原始コードをどれだけ確かめても止まりません。作った人を信頼するかに移ります |
| シュミットフーバー（ゲーデル・マシン） | 証明を探す部品に置きます。その部品も、書き換えられるコードの一部です | 段を一つに畳みます。証明できない所と、見ると変わる所は残ります |
| サンドベッド＝スミスほか | 三層の模型の、いちばん上の層の状態に置きます | 四つめの層を置きません |
| イデイほか | 模型の外から決める値（メタ事前分布 W）に置きます | 値は実験する人が動かし、模型の中では見ません |
| カビほか | 内容とは別の、見張る部品に置きます | （この論は、後退を問いとして立てていません） |
| リマノフスキとブランケンブルク | 階層のいちばん上の、表されない「最後の原因」に置きます | 最上位には、それ以上表す節を置きません |
| ボンガードほか（自己模型のロボット） | 候補の模型の組と、その食い違いを測る手続きに置きます | 模型を確かめる上の層を置かず、模型どうしの食い違いを目安にします |
| サンほか（CLARION） | メタ認知の下位系に置きます | 一段で止め、その一段は前もって学ばせます |
| 谷 | 上から見下ろす小人を置きません。見る者は、相互作用の内の輪に含まれます | 見る者を上に積まないので、後退が始まりません |
| リンゼイ（言語モデルの内観） | 一つの場所に置かず、多くの狭い回路に散らす説明を、最もありふれたものとします | （この論は、後退を問いとして立てていません） |

</div>

<!--FIGURE:witness-and-code-uml-->

この表は、このページが二つの問いで組んだものです。どの論の分け方でもありません。セルの言い方は、各論の原典の文を、問いに合わせて短くしたものです。

## 自分を一段上から扱う — 反射の塔

<!--OPEN-->

<a id="wc-tower"></a>見る働きを、一段上の処理器として書いた論です。後退は、段が無限に積み上がる塔の形で現れます。

### スミス

<a id="wc-smith"></a>スミスが 1982 年の博士論文で作った言語は、3-Lisp です。スミスは、計算の過程が、自分の働きと構造の表現を扱う内なる過程（インタプリタ）を含めば、自分について推論できる、という仮説から始めます。反射は何段でも重なりうるので、3-Lisp は、それぞれがすぐ下の過程を生む「無限の塔」として定義されます。

> 「The implied infinite regress is after all not problematic, since only a finite amount of information is encoded in it」（Smith 1982, p.76）
> そこに含まれる無限後退は、結局は問題でない。そこに書き込まれている情報は有限だけだからである。

上の段はみな同じ処理器の写しなので、違いを持つ情報は下の有限の段にしかない、という理由です。実装は、プログラムが一段上を覗いたときだけ、その段を作って見せます（p.93）。冒頭の一文のとおり、スミスは、どの段が機械の self かを決めていません。

### マース

<a id="wc-maes"></a>マースは 1987 年に、反射する系を「因果でつながった仕方で、自分についてある系」と定義しました。自分を表す構造の総和を、系の自己表現と呼びます。マースの設計では、オブジェクトごとに、自分を表すメタオブジェクトが付きます。メタオブジェクトもオブジェクトなので、さらにメタオブジェクトを持ちえます。

> 「The technique that is used in order to avoid an infinite loop is that there is a second, implicit interpreter」（Maes 1987, p.152）
> 無限ループを避ける技法は、第二の、暗黙のインタプリタがあることである。

この第二のインタプリタは、別の言語で書かれ、既定のふるまいを担います（p.149・p.152）。メタオブジェクトは、要るときだけ作られます（p.152）。

### 渡部と米澤

<a id="wc-abclr"></a>渡部卓雄と米澤明憲の ABCL/R（1988）は、並行に動くオブジェクトの言語に、同じ仕組みを入れました。各オブジェクト x に、メタオブジェクト ↑x があります。↑x もオブジェクトなので ↑↑x もあり、塔は無限になります。実装では、触れられたメタオブジェクトだけを作ります（p.308）。スミスの塔は一つの処理器の上に積まれますが、ABCL/R の塔はオブジェクトの数だけあります。

渡部は 1994 年の解説で、後退がどこから来るかを一文で書いています。

> 「R_S が S をある程度精密に表現すれば，R_S 中には必然的に R_S 自身を表現する部分が含まれることになるため」（渡部 1994, p.7）

自分の表現が自分を精密に表すほど、その表現は、表現自身を表す部分を含むことになります。後退は、後から付け足した問題ではなく、自分を精密に表そうとすることから出てきます。

<details><summary>注 — この章の論が言っていないこと</summary>

この章の論は、プログラムが自分の処理を読み書きする仕組みを書いたものです。気づきや自己の感じを書いたものではありません。スミスは、人の反省との結びつきを「概して軽く扱う」と断り、模型にする反射は、離れて見ることや気づきに近い、と許す程度に言っています（Smith 1982, p.45）。

</details>

<details><summary>出典</summary>

- Smith, B. C. (1982). *Procedural Reflection in Programming Languages*. MIT-LCS-TR-272（[DSpace@MIT の技術報告](https://hdl.handle.net/1721.1/149550)。pp.4・17・45・76・93。冒頭の章の引用も同じ）。
- Maes, P. ([1987](https://doi.org/10.1145/38765.38821)). Concepts and experiments in computational reflection. *OOPSLA '87 Conference Proceedings*, 147–155（[Wayback の記録の出版社の PDF](https://web.archive.org/web/20240415175018/https://dl.acm.org/doi/pdf/10.1145/38765.38821)。pp.147–152）。
- Watanabe, T., & Yonezawa, A. ([1988](https://doi.org/10.1145/62083.62111)). Reflection in an object-oriented concurrent language. *OOPSLA '88 Conference Proceedings*, 306–315（[Wayback の記録の出版社の PDF](https://web.archive.org/web/20221205012618/https://dl.acm.org/doi/pdf/10.1145/62083.62111)。p.308）。
- 渡部卓雄 (1994). チュートリアル　リフレクション. 『コンピュータソフトウェア』11(3), 5–14（[J-STAGE](https://www.jstage.jst.go.jp/article/jssst/11/3/11_3_165/_article/-char/ja)。pp.5–8）。

</details>

## 段を積まずに、自分を入れる — 輪と不動点

<!--OPEN-->

<a id="wc-loop"></a>見る段を上に積まずに、自分を自分の中に入れる書き方です。後退は、輪や不動点で一度に閉じられます。

### Smalltalk-80

<a id="wc-smalltalk"></a>Smalltalk-80 では、すべてのものがオブジェクトで、オブジェクトはメッセージを受けて応えます。メソッドの中では、self という語が、そのメッセージの受け手そのものを指します（Goldberg & Robson 1983, p.50）。クラスもオブジェクトなので、クラスのクラス（メタクラス）があります。メタクラスもオブジェクトなので、どれも Metaclass というクラスのインスタンスです。

> 「This is a point of circularity in the system—the metaclass of Metaclass must be an instance of Metaclass.」（Goldberg & Robson 1983, p.270）
> ここが系の循環点で、Metaclass のメタクラスは、Metaclass のインスタンスでなければならない。

段をたどると、一段上で元に戻ります。上に新しい段は足されません。定義書は、この循環を名指すだけで、それ以上の理由を書いていません。

### ワンドとフリードマン

<a id="wc-wand"></a>ワンドとフリードマンは、1986 年に、スミスの塔を、反射を使わずに書き直しました。スミスの説明は、定義する側の言語の中で反射の塔を分かっていることに頼っていました。それこそが説明したいものだった、と二人は書きます（p.2）。二人は、上の段の全体を一つの引数（メタ継続）にまとめ、無限の塔を、不動点を作る式（Y）で一つの項として書きます（pp.2–3）。結論では、この説明は「反射を説明するのに反射を使わない」と言います（p.10）。

### 不動点定理

<a id="wc-fixpoint"></a>計算論の不動点定理（クリーネの再帰定理）は、自分自身を参照する関数を計算するプログラムが、いつでも見つかることを示します。Open Logic Project の教科書は、その帰結を、自分を印字するプログラムで説明します。文字列の中の x を、引用した元の文字列で置き換える関数 diag が、言語にあるとします。すると、次の一行が、自分を印字するプログラムになります（p.3）。

```
print(diag('print(diag(x))'))
```

このプログラムは、自分の名を外から受け取りません。自分の記述を引用して、自分に入れます。自分を見る別のプログラムは要りません。

### フォン・ノイマン

<a id="wc-vonneumann"></a>フォン・ノイマンの自己増殖する自動機械も、同じ形をしています。どんな物も、その記述から作る構成機 A と、記述を写す複写機 B と、二つを動かす制御 C を用意します。A+B+C に、A+B+C 自身の記述を添えると、同じものをもう一つ作ります（p.85）。

> 「the reason to operate with "descriptions" L_G instead of the "originals" G is that the former are quasi-quiescent … while the latter are live and reactive.」（von Neumann 1966, p.122）
> 原物 G でなく記述 L_G で働く理由は、前者がほぼ静止しているのに、後者は生きて反応しているからである。

記述を持たずに、生きて動く自分を直に写す手続きは、おそらく論理の矛盾に巻き込まれる、とフォン・ノイマンは見ています（p.122）。自分を調べる者を置かず、止まった記述を読むことで、後退に入りません。

<details><summary>注 — この章の論が言っていないこと</summary>

不動点や自己増殖のプログラムは、自分を参照し、自分を写します。自分を見て気づくことは書いていません。フォン・ノイマンの第 I 部は、講義の録音から編者が起こした文です。p.122 の主張は「おそらく（very likely）」の強さです。

</details>

<details><summary>出典</summary>

- Goldberg, A., & Robson, D. (1983). *Smalltalk-80: The Language and its Implementation*. Addison-Wesley（[HAL の写し](https://inria.hal.science/hal-05183338v1)。pp.50・77・270）。
- Wand, M., & Friedman, D. P. (1986). The mystery of the tower revealed: A non-reflective description of the reflective tower. Indiana University Computer Science Technical Report No. 196（[IU ScholarWorks](https://hdl.handle.net/2022/33995)。pp.2–3・10）。
- The Open Logic Project. The Fixed-Point Theorem（[公開の教科書の PDF](https://builds.openlogicproject.org/content/computability/computability-theory/fixed-point-thm.pdf)・CC BY。pp.2–4）。
- von Neumann, J. (1966). *Theory of Self-Reproducing Automata*（A. W. Burks 編）. University of Illinois Press（[Internet Archive の Illinois 大学の図書館の走査](https://archive.org/details/theoryofselfrepr00vonn_0)。pp.85・122）。

</details>

## 自分の全部は見えない — 盲点を残す

<!--OPEN-->

<a id="wc-blind"></a>自分を見る仕組みを作っても、見えない所が残る、と書いた論です。後退は、見えない所を受け入れることで止まります。

### トンプソン

<a id="wc-thompson"></a>トンプソンは、1984 年のチューリング賞の講演で、自分を作り直すコンパイラの例を出しました。コンパイラは自分の原始コードを読んで、自分を作ります。トンプソンは、細工をした二進のコンパイラが、原始コードから細工を消しても、自分を作り直すたびに細工を入れ直せることを示しました。

> 「No amount of source-level verification or scrutiny will protect you from using untrusted code.」（Thompson 1984, p.763）
> 原始コードの水準でどれだけ確かめ、吟味しても、信頼できないコードを使うことからは守れない。

読む側の機械は、読まれる原始コードに書かれていません。自分の記述をどれだけ読んでも、読んでいる自分の全部は確かめられません。

### シュミットフーバー

<a id="wc-goedel"></a>シュミットフーバーのゲーデル・マシン（2003）は、書き換えが役に立つという証明を見つけ次第、自分のコードのどこでも書き換えます。証明を探す部品も、書き換えられるコードの一部です。

> 「In that sense all possible "meta-levels" of the self-referential system are collapsed into one.」（Schmidhuber 2003, p.12）
> その意味で、自己参照の系のありうるメタの段は、すべて一つに畳まれる。

段を一つに畳む代わりに、シュミットフーバーは二つの限界を書きます。一つは、効き目を証明できない書き換えは見送るしかないことです（p.5）。もう一つは、今の状態のある部分は、観察すると観察されるもの自体が変わるので、直には観察できないことです（p.10 の脚注）。

<details><summary>注 — この章の論が言っていないこと</summary>

トンプソンの講演の教訓は、信頼とセキュリティです。自己の話ではありません。シュミットフーバーは、ふるまいの全体が自己の内省に開かれている、という意味で「意識がある」と書きますが、括弧つきの語として、技術の上の言い方に限っています（p.22）。

</details>

<details><summary>出典</summary>

- Thompson, K. ([1984](https://doi.org/10.1145/358198.358210)). Reflections on trusting trust. *Communications of the ACM*, 27(8), 761–763（[Wayback の記録の出版社の PDF](https://web.archive.org/web/20250413223806/https://dl.acm.org/doi/pdf/10.1145/358198.358210)。pp.761–763）。
- Schmidhuber, J. (2003). Gödel machines: Self-referential universal problem solvers making provably optimal self-improvements. [arXiv:cs/0309048](https://arxiv.org/abs/cs/0309048)（v5。pp.1・5・10–12・22）。

</details>

## 瞑想と自己を、模型で書く

<!--OPEN-->

<a id="wc-models"></a>瞑想の中の気づきや、自己の感じを、予測する脳の模型（能動的推論）で書いた論です。見る働きを、模型のどこに置くかが、論ごとに違います。

### サンドベッド＝スミスほか

<a id="wc-sandved"></a>サンドベッド＝スミスほか（2021）は、集中の瞑想で、心がそれてはそれに気づく動きを、三層の模型で書き、計算で動かしました。一つめの層は知覚、二つめの層は注意の状態（集中しているか、それているか）、三つめの層はメタの気づきの状態です。上の層の状態は、下の層の確かさ（精度）を決めます。

> 「There is nothing special about these states, other than they generate outcomes at lower levels that speak … to the precision of beliefs」（Sandved-Smith et al. 2021, p.7）
> この状態に特別なところはない。下の層に、信念の精度を語る出力を出すだけである。

見る働きは、三つめの層の状態に置かれます。四つめの層は無いので、三つめの層を見るものは模型にありません。

### イデイほか

<a id="wc-idei"></a>イデイほか（2024）は、同じ流れの模型で、マインドフルネスの状態を再現しました。見る働きに当たるもの（メタ注意）は、模型の中の状態でなく、実験する人が外から動かす値（メタ事前分布 W）です（p.7・p.15）。著者は考察で、この値への注意が、系自身への参照になりうる、と見通しています（pp.39–40）。

### カビほか

<a id="wc-kavi"></a>カビほか（2026）は、呼吸への集中の周期を、三層の模型で書きます。三つめの層に、内容とは別の、見張る部品（monitor）を置き、心がそれたことへの気づきを、一つの出来事として出させます（p.1）。

### リマノフスキとブランケンブルク

<a id="wc-limanowski"></a>リマノフスキとブランケンブルク（2013）は、自己を、階層のいちばん上に置きました。ただし、そこには表すものがありません。

> 「the final cause (the self) is completely transparent. Note that at this (highest) level, there is no further representational node」（Limanowski & Blankenburg 2013, p.8）
> 最後の原因（自己）は、完全に透明である。この最上の層には、それ以上表す節が無い。

二人は、模型を模型と見ないこと（透明さ）が、自己模型から起きるはずの無限後退を避けている、というメッツィンガーの議論を引いています（p.7）。

<details><summary>注 — この章の論が言っていないこと</summary>

サンドベッド＝スミスほかの三つめの層の動きは、読みやすさのために、前半は高く後半は低く、手で決めたものです（p.11）。イデイほかは純粋な気づきについて、さらに研究が要る、と書いています（p.40）。カビほかは、仏教の語との対応を類比にとどめ、原典がこの四つの段の周期を定めているとは言わない、と断っています（p.43）。カビほかとイデイほかは、査読前の原稿（プレプリント）です。

</details>

<details><summary>出典</summary>

- Sandved-Smith, L., Hesp, C., Mattout, J., Friston, K., Lutz, A., & Ramstead, M. J. D. ([2021](https://doi.org/10.1093/nc/niab018)). Towards a computational phenomenology of mental action: Modelling meta-awareness and attentional control with deep parametric active inference. *Neuroscience of Consciousness*, 2021(1), niab018（[アムステルダム大学の公開版](https://pure.uva.nl/ws/files/117719144/niab018.pdf)。pp.7–8・11）。
- Idei, H., Suzuki, K., & Yamashita, Y. ([2024](https://doi.org/10.31234/osf.io/stxu6)). Awareness of being: A computational neurophenomenological model of mindfulness, mind-wandering, and meta-attentional control. PsyArXiv（プレプリント。[OSF の著者稿](https://osf.io/stxu6/download)。pp.7・15・39–40）。
- Kavi, Friedman, & Patow (2026). Recognizing mind wandering: A computational phenomenology of focused-attention meditation. [arXiv:2607.14833](https://arxiv.org/abs/2607.14833)（プレプリント v2。pp.1・43）。
- Limanowski, J., & Blankenburg, F. ([2013](https://doi.org/10.3389/fnhum.2013.00547)). Minimal self-models and the free energy principle. *Frontiers in Human Neuroscience*, 7, 547（出版社の版・CC BY。pp.7–8）。

</details>

## 自己の模型を、作って動かす

<!--OPEN-->

<a id="wc-robots"></a>ロボットや計算機の上に、自分の模型や、自分を見張る仕組みを、実際に作った試みです。

### ボンガードほか

<a id="wc-bongard"></a>ボンガードほか（2006）の四本脚のロボットは、脚を動かして感じた関係から、自分の体の形を推しました。候補の模型をいくつも持ち、模型どうしの予測が最も食い違う動きを試して、模型を絞ります。

> 「there is no way for it to determine whether its current models have captured its body structure correctly」（Bongard et al. 2006, p.1120）
> 今の模型が体の形を正しく捉えたかを、確かめる手立ては無い。

その代わりに、模型の組の中の食い違いを、模型の誤りのよい目安にします（p.1120）。正しさを確かめる外の目を置かず、自分の模型を一つに決めないことで進みます。

### サンほか

<a id="wc-clarion"></a>サンほか（2006）は、認知アーキテクチャ CLARION に、ほかの下位系の働きを見張り、向け、変えるメタ認知の下位系を組み込みました（p.329）。この下位系を見張る上の層はありません。下位系は、作業の前に学ばせておいてよい、とします（p.333）。

### 谷

<a id="wc-tani"></a>谷淳は、予測と知覚が絡み合う神経回路網を移動ロボットに積み、学習が安定の相と不安定の相を行き来することを示しました（1998）。谷は、表しを上から見下ろす小人を、系から除けると書きます（PDF の頁 6）。そのうえで、自己意識を次のように解しています。

> 安定の相では「すべてのプロセスがオートマティックにスムーズにすすみ,そこでは自己が明示化される機会は失われる」（谷 1999, p.27）

> 予測の裏切りや矛盾は「「私は何か?」という問い,つまり自己意識を現前させると解釈できる」（谷 1999, pp.27–28）

谷は、作ったものの「自己」や「意識」は、メタファの範囲を越えられない、と自ら限っています（1999, p.28）。1998 年の報告は、この解釈を、瞑想の記述と並べています。

### リンゼイ

<a id="wc-lindsey"></a>リンゼイ（2025）は、大規模言語モデルの内部に、ある概念の表しを差し込み、モデルがそれに気づいて言えるかを試しました。成功は限られ、内観の失敗がふつうのままだ、と書きます。仕組みについては、一つの大きな見る働きの証拠は無く、それぞれ狭い内観を支える多くの別の回路、という説明を、最もありふれたものとしています（節「Possible Mechanisms」）。

<details><summary>注 — この章の論が言っていないこと</summary>

ボンガードほかは、生き物が同じ明示の模型を持つとは言いません（p.1121）。サンほかが作ったのは人の実験の数値の模擬で、意識や自己の感じには触れていません。リンゼイは、結果が現象としての意識の問いには直に答えない、と限っています（節「Implications」）。

</details>

<details><summary>出典</summary>

- Bongard, J., Zykov, V., & Lipson, H. ([2006](https://doi.org/10.1126/science.1133687)). Resilient machines through continuous self-modeling. *Science*, 314(5802), 1118–1121（[Wayback の記録の出版社の版](https://web.archive.org/web/20100623103110/http://www.cs.uvm.edu/~jbongard/2009_HCOL_195E/12_2a_Bongard_Resilient.pdf)。pp.1118–1121）。
- Sun, R., Zhang, X., & Mathews, R. ([2006](https://doi.org/10.1016/j.cogsys.2005.09.001)). Modeling meta-cognition in a cognitive architecture. *Cognitive Systems Research*, 7(4), 327–338（[Wayback の記録の出版社の版](https://web.archive.org/web/20160306223536/http://www.cogsci.rpi.edu/~rsun/sun-csr2006-f.pdf)。pp.329・333）。
- Tani, J. (1998). An interpretation of the "self" from the dynamical systems perspective: A constructivist approach. Sony Computer Science Laboratory Technical Report SCSL-TR-98-18（[Wayback の記録の著者の技術報告](https://web.archive.org/web/20060211172232/http://www.bdc.brain.riken.go.jp:80/~tani/papers/SCSL-TR-98-018.pdf)。PDF の頁 6・25–28）。
- 谷淳 (1999). 自己および自己意識の問題への構成論的アプローチ. 『日本ロボット学会誌』17(1), 25–28（[J-STAGE](https://www.jstage.jst.go.jp/article/jrsj1983/17/1/17_1_25/_pdf/-char/ja)。pp.25–28）。
- Lindsey, J. (2025). [Emergent introspective awareness in large language models](https://transformer-circuits.pub/2025/introspection/index.html). *Transformer Circuits Thread*（節「Defining Introspection」「Possible Mechanisms」「Implications」）。

</details>

## 並べて分かること

<!--OPEN-->

<a id="wc-findings"></a>一覧の表を、目撃者の定義の「それ自身は見られない」に照らして読むと、計算の論は、この一句を三通りに扱っています。

一つめは、見られない所を作らない書き方です。スミスの塔では、どの段も一段上から見られます。そのかわり、段は無限になります。

二つめは、見られない所を、一つだけ置く書き方です。マースの暗黙のインタプリタは、反射の塔の外にあり、塔の中からは扱われません。リマノフスキとブランケンブルクの最上位には、表すものがありません。イデイほかの W は、模型の外から動かされます。どれも、見る仕組みの連なりのいちばん奥に、見られない何かを一つ置いて止めています。

三つめは、見られない所が残ることを、限界として認める書き方です。トンプソンの読む側の機械と、シュミットフーバーの、見ると変わる所がこれに当たります。

輪や不動点で閉じる書き方（Smalltalk・ワンドとフリードマン・不動点定理）は、この三つのどれとも違います。見る段を上に積まず、自分の記述を自分に入れるので、見る者と見られるものを分けずに済ませています。谷は、見下ろす者をはじめから置かないことで、後退を起こしていません。

<details><summary>注 — この読みの限り</summary>

三通りの分け方は、このページの読みです。原典のどれも、この三つを並べてはいません。三つで閉じず、ほかの書き方があれば足します。計算の論が目撃者と同じことを言っている、とも言いません。似ているのは、後退を止める形です。

</details>

## 保持論点

<!--OPEN-->

- 見られない所を一つ置く書き方と、見下ろす者をはじめから置かない書き方は、目撃者の二つの言い方（見られるものと分けておく形と、分けた先で二つでなくなる形）と、どう重なり、どこで重ならないか。
- 谷の「自己が明示化される機会は失われる」安定の相は、目撃者に休むことと、どこまで似ていて、どこからは違うのか。
- 計算の模型で、見る働きを外の値に置く形と、模型を使う人が模型の外にいることは、同じことなのか。

## このページについて

<!--OPEN-->

このページは、計算機科学の論を、目撃者（このページでは自己）をどこに置くか、という切り口でつないだものです。載せたのは、原典の本文を読んで確かめた論だけです。読めなかった論（書籍・有料のもの）は載せていません。英語の引用の訳は Claude によるもので、人の校閲はしていません。文責は Claude です。
