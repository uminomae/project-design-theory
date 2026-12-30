# アインシュタイン＝ローゼン橋とは

<div class="reader-lead glow-card" id="erb-gist"><span class="reader-lead__label">ざっくりいうと</span>
<p>このページは、pjdhiro の依頼で Claude が原典と教科書を調べ、アインシュタインとローゼンが 1935 年に「橋」と呼んだ形を紹介しています。</p>
<p>問い：アインシュタイン＝ローゼン橋とは何で、なぜ通れないのでしょうか。</p>
<p>今のところの答え：ブラックホールを理想化した解で、二つの外側をしばらくつなぐ喉のことで、喉はすぐに閉じるため、人も光も渡れません。</p>
<p>骨格：二人が粒子を橋で描こうとした所から始め、解を延ばすと現れるもう一つの外側、通れない橋、もつれとの結びつきの予想を見て、どこまでが教科書かへと進みます。</p>
</div>

<p class="reader-summary__title">概要</p>

<div class="reader-lead"><span class="reader-lead__label">問い</span>
アインシュタイン＝ローゼン橋とは、何か。なぜ、つながっているのに通れないのか。
</div>

<div class="reader-lead"><span class="reader-lead__label">今の答え</span>
アインシュタインとローゼンは 1935 年、重力の方程式の解を、同じ形の二枚の「シート」が「橋」でつながった形に読み、粒子を表そうとしました。今の教科書では、ブラックホールの解を延ばせるところまで延ばすと、もう一つの外側の時空が現れ、二つは喉でしばらくつながってから離れます。喉はすぐに閉じ、人も光の信号も渡れません。これは、ずっとあり続けるブラックホールを理想化した解での話で、星がつぶれてできるブラックホールには現れません。2013 年には、この橋が量子のもつれと結びついている、という予想（ER＝EPR）が出されました。
</div>
<!--UML:class アインシュタイン＝ローゼン橋-->
<!--UML:wip プロパティ | 確認待ち-->
<!--UML:wip メソッド | メソッドが無い・確認待ち-->
<!--UML:attr 定義 | 二つの外側をしばらくつなぐ喉 | 教科書の事実-->
<!--UML:attr 通れるか | すぐ閉じ、光も渡れない | 教科書の事実-->

<!--FIGURE:einstein-rosen-bridge-definition-->

<details><summary>要点 — 定義・このページの視点・効く条件</summary>

🚧 工事中です。

</details>

## アインシュタイン＝ローゼン橋を、一旦どう定義するか

<!--CP:definition-->
<!--OPEN-->

🚧 工事中です。

## アインシュタインとローゼンは、粒子を「橋」で描こうとした

<!--CP:origin-->
<a id="erb-1935"></a>1935 年、アインシュタインとローゼンは、一般相対性理論の重力の場と、電磁気の場の量だけを使って、物質の粒子を表せないかを考えました。新しい量を足さずに、特異点の無い解で粒子を表そう、というねらいです。そのために、重力の方程式をわずかに書き換えています。

手がかりにしたのは、球の形に対称で、時間で変わらない重力の場を表すシュヴァルツシルトの解です。この解では、半径 r が 2m の所で、式の値の一つが無限大になります（m は質量に当たる量です）。二人は r の代わりに新しい変数 u を入れ、u² = r − 2m と置き直しました。

すると、この形の式の成分は、u のどの値でも無限大になりません。ただし u = 0 では式の値の一つが 0 になるので、二人は、書き換えた重力の方程式で、ここでも解になることを確かめています。u が −∞ から +∞ まで動くあいだに、r は +∞ から 2m まで下がり、また 2m から +∞ へ戻ります。

こうして空間は、同じ形をした二つの部分（シート）が、r = 2m の面でつながった形として描かれました。二人は、このつなぎ目を「橋」と呼び、橋を、電気を帯びない素粒子（中性子やニュートリノ）の表し方と見ました。

たくさんの粒子は、二枚のシートをたくさんの橋がつなぐ形で表されるだろう、とも書いています。ただし、粒子がたくさんある場合はまだ扱っていない、と論文自身が断っています。
<!--UML:attr 1935 年の名 | 二枚のシートをつなぐ「橋」-->

<details><summary>出典</summary>

Einstein, A. & Rosen, N. (1935). [The Particle Problem in the General Theory of Relativity. *Physical Review*, 48, 73–77](https://doi.org/10.1103/PhysRev.48.73)（[APS の頁](https://journals.aps.org/pr/abstract/10.1103/PhysRev.48.73)から無料で開ける PDF で本文照合済）。要旨（p.73）：「These solutions involve the mathematical representation of physical space by a space of two identical sheets, a particle being represented by a "bridge" connecting these sheets.」、「The many-particle problem, which would decide the value of the theory, has not yet been treated.」。§2（p.75）：r = 2m の面でつながる二つの部分を「We call such a connection between the two sheets a "bridge."」と呼び、「the mathematical representation of an elementary particle (neutron or neutrino)」と読む。u が −∞ から +∞ へ動くと r が +∞ から 2m へ、また 2m から +∞ へ動く、も同じ頁。訳は Claude。

</details>

## ブラックホールの解を延ばすと、もう一つの外側が現れる

<!--CP:sayings-->
<a id="erb-kruskal"></a>今の教科書は、同じシュヴァルツシルトの解を、ブラックホールの解として読みます。外からブラックホールへ落ちるときに越える r = 2m の面は、（未来の）事象の地平面（いったん入ると出てこられない境目）で、式の値が無限大になるのは座標の選び方のせいだと分かっています。

クルスカル座標と呼ばれる座標で、この解を延ばせるところまで延ばすと、時空は四つの領域に分かれます。私たちのいる外側、ブラックホールの内側、その時間を逆にしたホワイトホール、そして、もう一つの外側です。

もう一つの外側は、遠くまで広がる時空で、こちら側を鏡に映したような形をしています。こちらからそこへは、未来へ向かっても過去へ向かっても届かず、向こうからもこちらに届きません。

時刻ごとに空間を切り出して並べると、二つの外側が互いに近づき、しばらく首のような細い所でつながり、そして離れていく、と描けます。このつなぎ目の喉がワームホールで、今の研究では、アインシュタイン＝ローゼン橋とも呼ばれています。

ただし、この姿には条件があります。シュヴァルツシルトの解が成り立つのは、物質の無い所（たとえば星の外側）だけです。延ばした全体は、ずっとあり続けるブラックホールを理想化した解での話です。

星が自分の重さでつぶれてできるブラックホールでは、過去の側が星の内部に置き換わり、ホワイトホールも、もう一つの外側も、ワームホールも現れません。
<!--UML:constraint 星がつぶれてできるブラックホールにも現れると読まない-->

<details><summary>出典</summary>

Carroll, S. M. (1997). [*Lecture Notes on General Relativity*](https://arxiv.org/abs/gr-qc/9712019)（arXiv の本文で照合済）第 7 章。r = 2GM は元の座標の特異点にすぎない（p.184：「r = 2GM is simply a coordinate singularity in our original (t, r, θ, φ) system」）。クルスカル座標と四つの領域、ホワイトホール（pp.187–190）。もう一つの外側（p.190：「It is another asymptotically flat region of spacetime, a mirror image of ours. It can be thought of as being connected to region I by a "wormhole," a neck-like configuration joining two distinct regions.」）。どちらからも届かない（p.190：「cannot be reached from our region I either forward or backward in time (nor can anybody from over there reach us)」）。実際の星の崩壊では現れない（pp.190–191：「it is not expected to happen in the real world」「there is no need to fret about white holes and wormholes」）。

Maldacena, J. & Susskind, L. (2013). [Cool horizons for entangled black holes](https://arxiv.org/abs/1306.0533)（*Fortschritte der Physik*, 61, 781–811。[DOI](https://doi.org/10.1002/prop.201300020)。arXiv の第 2 版で本文照合済）。要旨（PDF の 1 枚目。頁番号なし）：「two distant black holes are connected through the interior via a wormhole, or Einstein-Rosen bridge」。訳は Claude。

</details>

## 橋は、つながっているのに通れない

<a id="erb-closed"></a>この喉は、開いていられる時間が短すぎます。教科書は、光より遅く動くどんな観測者も、喉が閉じる前に向こうへ渡りきれない、と書きます。光の信号も届きません。ブラックホールの両側を一枚に描いた図（ペンローズ図）を見れば、一方の外側からもう一方の外側へ届く信号は無い、と分かります。

このシュヴァルツシルトの解で渡れないことは、図の因果の形から分かります。もっと一般の時空で、橋に物質を足しても通れないと言えるのは、光の道筋に沿って足し合わせたエネルギーが負にならない、という条件などが守られるときです。

マルダセナとサスキンドは、この条件を古典の理論では正しい条件としています（古典でも、これを破る場の例は知られています）。量子の理論ではわずかに破れうるが、知られている限り、通れるようになるほどではない、と二人は 2013 年の時点で書いています。

<a id="erb-coupled"></a>ここまでは、二つの外側を互いに働きかけさせない場合の話です。

2016 年に、ガオとジャフェリスとウォールは、二つの外側の境界を相互作用でつなぐと、量子の物質の場のエネルギーを光の道筋に沿って平均した値が負になり、その重力の働きで橋が通れるようになる例を計算しました。三次元の反ド・ジッター空間にある、ずっとあり続けるブラックホール（BTZ ブラックホール）での計算です。

この例では、つながなければ通れず、適切な符号の相互作用でつなぐと通れる、と分けて言えます。ただ、これを使って因果を破ることはできない、と三人は書いています。
<!--UML:constraint 両側を相互作用でつないで通れる例を、因果を破れると読まない-->

つながっているのに行き来できない、という性質は、量子のもつれとよく似ています。もつれた二つの粒子も、片方への操作で、もう片方へ光より速く信号を送ることはできません。

<details><summary>出典</summary>

Carroll（1997）第 7 章（[arXiv の本文](https://arxiv.org/abs/gr-qc/9712019)）p.190：「the Schwarzschild geometry really describes two asymptotically flat regions which reach toward each other, join together via a wormhole for a while, and then disconnect. But the wormhole closes up too quickly for any timelike observer to cross it from one region into the next.」。

Maldacena & Susskind（2013。[arXiv の本文](https://arxiv.org/abs/1306.0533)）p.2：「Einstein Rosen bridges do not allow us to send a signal from one asymptotic region to the other, at least when suitable positive energy conditions are obeyed」。同じ頁の注 1：古典の理論では正しい条件で、量子の理論ではわずかに破れうるが「not by enough to make wormholes traversable」。p.16（§3.1）：「no signal can propagate through the wormhole from one exterior region to the other」、もつれについて「no local operation on one member of a entangled pair can influence the other, before a classical signal can propagate between them」。訳は Claude。

のちに、二つの側を相互作用でつなぐと橋が通れるようになる例が計算された（Gao, P., Jafferis, D. L. & Wall, A. C. (2016). [Traversable Wormholes via a Double Trace Deformation](https://arxiv.org/abs/1608.05687)。要旨：「After turning on an interaction that couples the two boundaries of an eternal BTZ black hole, we find a quantum matter stress tensor with negative average null energy, whose gravitational backreaction renders the Einstein-Rosen bridge traversable」）。これは因果を破るものではない（同じ要旨：「cannot be used to violate causality」）。訳は Claude。

</details>

## もつれと橋は、つながっているのではないか

<a id="erb-er-epr"></a>2013 年、マルダセナとサスキンドは、橋ともつれの似かたは偶然ではない、と考えました。延ばしたシュヴァルツシルトの解は、二つの外側を持つ全体として、遠く離れた二つのブラックホールが、ある決まった形で最大にもつれた状態にあるもの、と読めます。

二人は、もつれた二つのブラックホールは、どれも何らかのアインシュタイン＝ローゼン橋でつながっている、と主張しました。

さらに一歩進めて、ブラックホールでなくても、もつれた二つの粒子のあいだにも、量子重力の理論では、古典の幾何では描けないような、ごく量子的な橋があるはずだ、とまで踏み込んでいます（序論では、推し量りとして書いています）。

二人はこの考えを、アインシュタイン＝ローゼン（ER）と、量子のもつれの相関を指す EPR（アインシュタイン＝ポドルスキー＝ローゼン）の頭文字を並べて、ER＝EPR と書きました。

これは予想で、確かめられた物理ではありません。二人自身も 2013 年に、もつれた二つの側が互いに働きかけないままで橋を通じて信号を送れるなら、ER＝EPR は誤りになる、と書いています。ここで言う「つながり」は、信号を送れる通路ではなく、もつれという相関です。
<!--UML:attr ER＝EPR | もつれは橋でつながるという予想-->
<!--UML:constraint ER＝EPR を確かめられた物理と読まない-->
<!--UML:constraint ER＝EPR の「つながり」を、信号を送れる通路と読まない-->

<details><summary>出典</summary>

Maldacena & Susskind（2013。[arXiv の本文](https://arxiv.org/abs/1306.0533)）。p.2：「We argue that the Einstein Rosen bridge between two black holes is created by EPR-like correlations between the microstates of the two black holes.」「We call this the ER = EPR relation.」、注 1：「If this were not true, the ER=EPR connection would be wrong.」。p.17：「We make the conjecture that they will also be connected by an Einstein-Rosen bridge.」、もつれた粒子の対にも「a very quantum-mechanical bridge which probably cannot be described by classical geometry」。p.39（§6）：「The full Kruskal geometry … represents the geometry of two distant black holes, which have been created in a certain maximally entangled state.」「We claim that any pair of entangled black holes will be connected by some kind of Einstein-Rosen bridge.」。訳は Claude。

</details>

## どこまでが教科書で、どこからが予想か

<a id="erb-levels"></a>この橋の話は、確かさの違うものが重なっています。分けると、次のようになります。

<div class="tablefit"><div class="tablewrap"><table>
<thead><tr><th>区分</th><th>中身</th></tr></thead>
<tbody>
<tr><td>教科書</td><td>シュヴァルツシルトの解を延ばせるところまで延ばすと、もう一つの外側が現れ、二つは喉でしばらくつながってから離れる。喉はすぐに閉じ、光より遅いものも光の信号も渡れない。理想化した解での話で、星の崩壊でできるブラックホールには現れない。</td></tr>
<tr><td>来歴</td><td>アインシュタインとローゼンの 1935 年の「橋」は、粒子の表し方として描かれた。ブラックホールの喉をこの名で呼ぶのは、そのあとの使い方。</td></tr>
<tr><td>研究の一線</td><td>両側を互いに働きかけさせないときに、橋が量子の理論でも通れないままか。両側を相互作用でつなぐと通れるようになる例（2016 年〜）を、ER＝EPR とどう読むか。もつれた二つのブラックホール、さらには、もつれた粒子の対も、橋でつながっているか（ER＝EPR・予想）。</td></tr>
<tr><td>たとえ</td><td>つながっているのに、向こうで起きていることがこちらに届かない、という形を、物理の外の話に重ねること。重なるのは形だけで、物理の主張ではない。</td></tr>
</tbody>
</table></div></div>
<!--UML:constraint 物理の外の話に重ねるたとえを、物理の主張と読まない-->

## なぜ、アインシュタイン＝ローゼン橋という語が切り出されたのか

<!--CP:why-cut-out-->
<!--OPEN-->

🚧 工事中です。

## アインシュタイン＝ローゼン橋の陰に隠れる細かな事柄

<!--CP:shadow-details-->
<!--OPEN-->

🚧 工事中です。

## このサイトで、この話を使っているところ

<!--CP:in-this-site-->
<a id="erb-uses"></a>この橋は、このサイトのいくつかのページに、たとえとして出てきます。

- 「[愛は、重力に似ていないか](gravity-love.html#gl-manager)」：4 章の「先が見えないのに、安定する」で、見るしかできない私が、頭頂の先の緒で、先の見えない何かにつながっている、という pjdhiro の像に、構造の似たものとして並べています。
- 「[Love駆動開発：Love と呼びたいもの](ldd-love.html#ldd-love-scale)」：ずれを知らせる物差しの段で、観るものだけになったときに感じる他者との接続のようなものを、pjdhiro がワームホールにたとえた所に添えています。

<!--UML:attr 形が重なる相手 | 愛と重力の類似-->
<!--UML:assoc 愛と重力の類似 | 先の見えない何かにつながっている像 | アインシュタイン＝ローゼン橋.形が重なる相手-->

## 保持論点

<!--CP:open-questions-->
<!--OPEN-->

🚧 工事中です。

## このページについて

<!--CP:how-made-->
<!--OPEN-->

🚧 工事中です。
