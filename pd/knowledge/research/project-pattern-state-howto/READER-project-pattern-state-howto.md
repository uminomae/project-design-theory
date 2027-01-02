# プロジェクトのデザインパターン：ステート

<!-- 工事中（2026-12-30）。reader/project-pattern-state-howto.html に組み立てる（noindex）。種類はやり方（proc）。デザインパターンの State を、進め方を設計する方法として書いた。対象は心に限らない（創造の5段階を、いちばん広い状態遷移として土台に置く）。骨格は pjdhiro の判定を受けた（2026-12-30）。心の状態の意味は state-loop、物語の細部は state-loop-cases、心の動きを描く手順は psyche-asis-loop が持ち、ここには写さない -->

<div class="reader-lead glow-card" id="psh-gist"><span class="reader-lead__label">ざっくりいうと</span>
<p>このページは、pjdhiro の依頼で Claude が書き、ソフトウェアのデザインパターンの一つ、ステートを、プロジェクトの進め方を設計する方法として使うやり方を書いています。</p>
<p>問い：昨日はうまくいった関わり方が、今日は合わないとき、何を設計すればよいのでしょうか。</p>
<p>今のところの答え：いまの状態を「〜である」と指さし、現状と目標の間を丸と矢印で描いて、状態ごとの応じ方を決めます。</p>
<p>骨格：なぜ状態に分けるのかと、設計で動かせない所から始め、七つの手順、『走れメロス』の例、サービスと画面の例、このやり方ができた時の話を見て、足りない場面と、どこで使うかで終えます。</p>
</div>

<p class="reader-summary__title" id="psh-what">ステートパターンとは</p>

<details id="psh-fig-what" data-peek hidden><summary>図の読み方：同じ頼みでも、状態で応じ方が変わる</summary>

- **点線の枠**：いまの状態が入る所。中身が入れ替わる。
- **赤い矢印**：状態の移り変わり。
- **仮のもの**：頼みと、二つの状態は、Claude が作った例。状態は、二つとは限らない。

</details>

<figure class="glow-card reader-figure"><p class="fig-title"><b>同じ頼みでも、状態で応じ方が変わる</b> <a class="info-i" href="#psh-fig-what" aria-label="図「同じ頼みでも、状態で応じ方が変わる」の読み方"></a></p><!--psh-fig:what--><svg xmlns="http://www.w3.org/2000/svg" class="fig-compact fig-w30" viewBox="0 0 450 296" role="img" aria-label="同じ頼み「これ、お願いできる？」が、同じ人に届く。人の中には、いまの状態が入る所がある。余裕がある時は「いいよ」、余裕が無い時は「今日は無理」と返る。二つの状態の間を、行ったり来たり移る"><text x="225" y="18" text-anchor="middle" font-size="13" fill="var(--ink)">同じ頼み「これ、お願いできる？」</text><path d="M225 28L225 48" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><path d="M221.0 41.0L225 48L229.0 41.0" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><rect x="115" y="54" width="220" height="86" rx="6" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="225" y="76" text-anchor="middle" font-size="13" fill="var(--ink)">同じ人</text><rect x="150" y="88" width="150" height="36" rx="6" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5" stroke-dasharray="4 4"/><text x="225.0" y="110.5" text-anchor="middle" font-size="12" fill="var(--ink)">いまの状態</text><text x="6" y="76" text-anchor="start" font-size="12" fill="var(--ink)">変わらない</text><text x="6" y="92" text-anchor="start" font-size="12" fill="var(--ink)">持ち主</text><path d="M190 126L92 184" stroke="var(--ink)" stroke-opacity=".35" stroke-width="1.6" fill="none" stroke-dasharray="4 4"/><path d="M260 126L358 184" stroke="var(--ink)" stroke-opacity=".35" stroke-width="1.6" fill="none" stroke-dasharray="4 4"/><rect x="16" y="188" width="150" height="66" rx="6" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="91" y="212" text-anchor="middle" font-size="13" fill="var(--ink)">余裕がある</text><text x="91" y="238" text-anchor="middle" font-size="12" fill="var(--ink)">「いいよ」</text><rect x="284" y="188" width="150" height="66" rx="6" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="359" y="212" text-anchor="middle" font-size="13" fill="var(--ink)">余裕が無い</text><text x="359" y="238" text-anchor="middle" font-size="12" fill="var(--ink)">「今日は無理」</text><path d="M174 210L276 210" style="stroke:var(--coral)" stroke-width="2" fill="none"/><path d="M269.0 214.0L276 210L269.0 206.0" style="stroke:var(--coral)" stroke-width="2" fill="none"/><path d="M276 234L174 234" style="stroke:var(--coral)" stroke-width="2" fill="none"/><path d="M181.0 230.0L174 234L181.0 238.0" style="stroke:var(--coral)" stroke-width="2" fill="none"/><text x="225" y="200" text-anchor="middle" font-size="13" style="fill:var(--coral)" font-weight="700">移る</text><text x="225" y="284" text-anchor="middle" font-size="13" fill="var(--ink)">状態ごとに、応じ方が違う</text></svg><!--/psh-fig--></figure>

ステートパターンは、ソフトウェアの<a href="design-patterns.html">デザインパターン</a>の一つです。変わらない持ち主と、入れ替わる状態を分けて書き、状態ごとに応じ方を決めておきます。

たとえば、同じ人に同じことを頼んでも、余裕がある時は「いいよ」、余裕が無い時は「今日は無理」と返ってきます。人は同じままで、いまの状態が入れ替わっています。

分けて書くと、三つのことを考えられます。いま、どの状態か。その状態に、どう応じるか。何が変わると、次の状態へ移りうるか。

プログラムは、書いたとおりに移ります。人やプロジェクトでは、条件がそろっても、移らないことがあります。

<p class="reader-summary__title" id="overview">概要</p>

<p class="reader-lead"><span class="reader-lead__label">問い</span>同じ人に、同じことを頼んだのに、昨日は引き受けてくれて、今日は断られることがあります。同じ画面が、ある時は役に立ち、ある時は空っぽに見えることもあります。相手が変わったわけではないとき、何を見て、何を決めておけばよいのでしょうか。</p>

<div class="reader-lead"><span class="reader-lead__label">今の答え</span>
<p>ステートパターンは、プロジェクトでは、人にも、サービスにも、画面にも使えます。状態の種類を集め、いまの状態を指さします。次に、今の姿とありたい姿の間を埋める、資源と機会を挙げ、状態の移り方を図に描きます。</p>
<p>土台に置くのは、<a href="creation-framework.html">創造の5段階</a>です。どんなものも、「場」「波」「縁」「渦」「束」と移りながら生まれてくる、と見る枠です。対象を一つに決めて細かくすると、その対象のための状態のモデルになります。</p>
<p>pjdhiro は、状態の移り変わりそのものは、どれだけ設計しても動かせないと見ています。<!--出どころ:発言 2026-12-30-->設計できるのは、移る手前に何を置くかと、移ったあとにどう応じるかです。</p>
</div>
<!--UML:operations ステート | プロジェクトをデザインする人 | このページ-->

<details id="psh-fig-page" data-peek hidden><summary>図の読み方：このページの地図</summary>

- **縦の流れ**：章の順。押すと、その章の小窓が開き、そこから章へ移れる。
- **赤い枠**：このページの芯。ほかの章は、ここを足場にしている。
- **右の列**：その章で分かること。

</details>

<figure class="glow-card reader-figure"><p class="fig-title"><b>このページの地図</b> <a class="info-i" href="#psh-fig-page" aria-label="図「このページの地図」の読み方"></a></p><!--psh-fig:page--><svg xmlns="http://www.w3.org/2000/svg" class="fig-compact fig-w30" viewBox="0 0 450 436" role="img" aria-label="このページの地図。なぜ、状態に分けるのか、設計の制約条件、手順、事例『走れメロス』、事例 サービスと、画面、できた時の話、足りない場面、どこで使うか、の順に進む"><text x="16" y="16" text-anchor="start" font-size="13" fill="var(--ink)">章</text><text x="268" y="16" text-anchor="start" font-size="13" fill="var(--ink)">分かること</text><a href="#psh-why"><rect x="6" y="28" width="238" height="36" rx="6" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="125.0" y="50.5" text-anchor="middle" font-size="13" fill="var(--ink)">なぜ、状態に分けるのか</text></a><text x="268" y="51" text-anchor="start" font-size="13" fill="var(--ink)">人と、いまの状態を分ける</text><path d="M125 65L125 77" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><path d="M121.0 70.0L125 77L129.0 70.0" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><a href="#psh-constraint"><rect x="6" y="80" width="238" height="36" rx="6" style="fill:var(--white);stroke:var(--coral)" stroke-width="1.5"/><text x="125.0" y="102.5" text-anchor="middle" font-size="13" fill="var(--ink)">設計の制約条件</text></a><text x="268" y="103" text-anchor="start" font-size="13" fill="var(--ink)">動かせない所を知る</text><path d="M125 117L125 129" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><path d="M121.0 122.0L125 129L129.0 122.0" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><a href="#psh-steps"><rect x="6" y="132" width="238" height="36" rx="6" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="125.0" y="154.5" text-anchor="middle" font-size="13" fill="var(--ink)">手順</text></a><text x="268" y="155" text-anchor="start" font-size="13" fill="var(--ink)">七つの進め方</text><path d="M125 169L125 181" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><path d="M121.0 174.0L125 181L129.0 174.0" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><a href="#psh-melos"><rect x="6" y="184" width="238" height="36" rx="6" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="125.0" y="206.5" text-anchor="middle" font-size="13" fill="var(--ink)">事例『走れメロス』</text></a><text x="268" y="207" text-anchor="start" font-size="13" fill="var(--ink)">人の心に当てる</text><path d="M125 221L125 233" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><path d="M121.0 226.0L125 233L129.0 226.0" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><a href="#psh-ux"><rect x="6" y="236" width="238" height="36" rx="6" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="125.0" y="258.5" text-anchor="middle" font-size="13" fill="var(--ink)">事例 サービスと、画面</text></a><text x="268" y="259" text-anchor="start" font-size="13" fill="var(--ink)">心のほかに当てる</text><path d="M125 273L125 285" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><path d="M121.0 278.0L125 285L129.0 278.0" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><a href="#psh-made"><rect x="6" y="288" width="238" height="36" rx="6" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="125.0" y="310.5" text-anchor="middle" font-size="13" fill="var(--ink)">できた時の話</text></a><text x="268" y="311" text-anchor="start" font-size="13" fill="var(--ink)">手順の出どころ</text><path d="M125 325L125 337" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><path d="M121.0 330.0L125 337L129.0 330.0" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><a href="#psh-limits"><rect x="6" y="340" width="238" height="36" rx="6" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="125.0" y="362.5" text-anchor="middle" font-size="13" fill="var(--ink)">足りない場面</text></a><text x="268" y="363" text-anchor="start" font-size="13" fill="var(--ink)">使わないほうがよい時</text><path d="M125 377L125 389" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><path d="M121.0 382.0L125 389L129.0 382.0" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><a href="#psh-where"><rect x="6" y="392" width="238" height="36" rx="6" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="125.0" y="414.5" text-anchor="middle" font-size="13" fill="var(--ink)">どこで使うか</text></a><text x="268" y="415" text-anchor="start" font-size="13" fill="var(--ink)">次に読むページ</text></svg><!--/psh-fig--></figure>

<!--FIGURE:project-pattern-state-howto-uml-->

## なぜ、状態に分けるのか

<!--OPEN-->

応じ方が変わったとき、まず思いつくのは、相手の性格や能力のせいにすることです。「気まぐれな人だ」と決めると、次に何をすればよいかは出てきません。

### 変わらないものと、入れ替わるものを分ける

<a id="psh-why"></a>ステートのねらいは、中の状態が変わったときに、振る舞いを変えられるようにすることです。外からは、別の種類のものに変わったように見えます（<a href="https://cmu-17-214.github.io/s2022/slides/20220419-design-patterns-tour.pdf">カーネギーメロン大学の資料</a>、スライドの番号 95）。

<div><div class="tablefit ks-stack"><table><thead><tr><th>ソフトウェアのステート</th><th>プロジェクトでは</th></tr></thead><tbody>
<tr><td>持ち主と、状態を、別々に書く</td><td>人・サービス・画面と、そのいまの状態を、別々に書く</td></tr>
<tr><td>同じ呼びかけに、状態ごとに違う応じ方をする</td><td>同じ頼みや操作に、状態ごとに違う応じ方が返ってくる</td></tr>
<tr><td>次の状態への移り方を、はっきり書く</td><td>何が変わって移ったかを書く。分からない所は空けておく</td></tr>
<tr><td>書いたとおりに移る</td><td>条件をそろえても、移らないことがある</td></tr>
</tbody></table></div></div>

分けておくと、「この人は断る人だ」が「この人は、いま余裕が無い」に変わります。余裕が戻る条件を探す、という次の一手が見えてきます。

### 創造の5段階が、いちばん広い状態遷移

<a id="psh-base"></a>状態は、対象ごとに違います。そこで、どの対象にも使える、いちばん広い見方から始めます。

pjdhiro は、創造の5段階を、万物の状態の移り変わりと見ています。<!--出どころ:発言 2026-12-30-->単語も、物質も、感情も、宇宙も、どう誕生するかを、同じ五つの語で見ます。

<div><div class="tablefit ks-stack"><table><thead><tr><th>広さ</th><th>対象</th><th>状態を見分ける言葉</th></tr></thead><tbody>
<tr><td>いちばん広い</td><td>すべてのもの</td><td>場・波・縁・渦・束</td></tr>
<tr><td>一段、細かい</td><td>人の心</td><td>「恐れ」や、「囚われ」の強さなど</td></tr>
<tr><td>一段、細かい</td><td>画面</td><td>中身の量や、通信の結果など</td></tr>
</tbody></table></div></div>

五つの語は、海の水にたとえると分かりやすくなります。「場」は、波が立つ前の静かな海です。「波」は、差が生まれて揺れる所です。「縁」は、違うものが出会い、ぶつかる境目です。「渦」は、一つのまとまりが立ち上がる所です。「束」は、同じ時代にいくつもの渦が現れる所です。影響し合って形が残ると、次の場になります。

広い見方は何にでも当たる分だけ、目の前の二つを見分けるには粗すぎることがあります。そのときに、対象に合う言葉を足します。

ステートと違う所もあります。ステートでは、ある時の状態は一つです。創造の5段階は、順に進むようにも、同時に起きているようにも見えます。図に描けるのは、順に進むように見える側だけです。また、細かくした状態の名前を、五つの語に一つずつ対応させることは、まだしていません。

## 設計の制約条件 — 移り変わりそのものは、動かせない

<!--OPEN-->

<a id="psh-constraint"></a>波と波の間に、渦ができることがあります。水を集めることも、流れをせき止めることもできます。手でかき回せば、似た渦もできます。けれども、波の間に生まれてくる渦を、いつ、どこで起こすかは決められません。

pjdhiro は、状態の移り変わりをこの渦のようなものと見て、どれだけ設計しても動かせないとしています。人の心だけでなく、すべてのものの設計にかかる制約条件です。<!--出どころ:発言 2026-12-30-->

### 制約であり、リソースでもある

pjdhiro にとって、この制約は、数学の定理や物理の法則のようなものです。プロジェクトデザインにとっては、制約であると同時に、リソースでもあります。<!--出どころ:発言 2026-12-30-->

たとえば、水が低い所へ流れることは変えられません。それでも、流れる先に水車を置けば、粉をひけます。変えられないものを、変えないまま生かす形です。状態の移り変わりは、水の流れと違って、いつ起きるかを当てにできません。それでも、起きたときに受け取れるように、場所を空けておくことはできます。

<details><summary>注 — たとえの限り</summary>

水車は、Claude のたとえです。法則に似ているのは、設計する人の都合では変えられない所です。いつ移るかを計算できる、と言っているのではありません。

</details>

### 動かせない所まで降りて、折り返す

<a id="psh-turn"></a>動かせないなら、設計に意味は無いのでしょうか。pjdhiro は、動かせない所を、行き止まりでなく折り返し地点と見ます。<!--出どころ:発言 2026-12-30-->

<details id="psh-fig-turn" data-peek hidden><summary>図の読み方：降りて、折り返し、戻る</summary>

- **左と右**：設計できる所。左は移る前、右は移ったあと。
- **赤い枠**：動かせない所。ここが折り返し地点。
- **上下**：深さのたとえ。良し悪しや、難しさの順ではない。

</details>

<figure class="glow-card reader-figure"><p class="fig-title"><b>降りて、折り返し、戻る</b> <a class="info-i" href="#psh-fig-turn" aria-label="図「降りて、折り返し、戻る」の読み方"></a></p><!--psh-fig:turn--><svg xmlns="http://www.w3.org/2000/svg" class="fig-compact fig-w30" viewBox="0 0 450 274" role="img" aria-label="左は降りる道。移ってほしい状態の手前に置き、その手前にも置く。ここは設計できる。底は、状態の移り変わり。動かせないので、待って、見る。右は戻る道。いまの状態を見て応じ、置いたものを生かす。ここも設計できる"><text x="90" y="18" text-anchor="middle" font-size="13" fill="var(--ink)">降りる（設計できる）</text><text x="360" y="18" text-anchor="middle" font-size="13" fill="var(--ink)">戻る（設計できる）</text><rect x="6" y="34" width="150" height="32" rx="6" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="81.0" y="54.5" text-anchor="middle" font-size="12" fill="var(--ink)">その手前にも置く</text><path d="M90 70L112 92" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><path d="M104.2 89.9L112 92L109.9 84.2" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><rect x="46" y="98" width="150" height="32" rx="6" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="121.0" y="118.5" text-anchor="middle" font-size="12" fill="var(--ink)">手前に置く</text><path d="M140 134L176 170" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><path d="M168.2 167.9L176 170L173.9 162.2" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><rect x="130" y="176" width="190" height="66" rx="6" style="fill:var(--white);stroke:var(--coral)" stroke-width="1.5"/><text x="225" y="200" text-anchor="middle" font-size="13" style="fill:var(--coral)" font-weight="700">状態の移り変わり</text><text x="225" y="224" text-anchor="middle" font-size="12" fill="var(--ink)">動かせない。待って、見る</text><path d="M274 170L310 134" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><path d="M307.9 141.8L310 134L302.2 136.1" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><rect x="254" y="98" width="150" height="32" rx="6" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="329.0" y="118.5" text-anchor="middle" font-size="12" fill="var(--ink)">状態を見て、応じる</text><path d="M338 92L360 70" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><path d="M357.9 77.8L360 70L352.2 72.1" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><rect x="294" y="34" width="150" height="32" rx="6" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="369.0" y="54.5" text-anchor="middle" font-size="12" fill="var(--ink)">置いたものを生かす</text><text x="225" y="264" text-anchor="middle" font-size="13" fill="var(--ink)">折り返す</text></svg><!--/psh-fig--></figure>

1. **降りる**：移ってほしい状態の手前に、何があるとよいかを考えて置く。さらにその手前にも置く。後で効くかどうかは、置くときには分からない。
2. **折り返す**：これ以上は操作できない、という所に着く。ここが、状態の移り変わり。
3. **戻る**：移ったあとの状態を見て、置いておいたものを受け取り直す。物語の伏線が、あとで回収されるのに似ている。

プログラムにも、似た形があります。自分の中で自分を呼び、やり残しを積み重ねながら降りていき、底に着いたら、積んだ順の逆に片付けながら戻る書き方です。再帰と呼ばれます。違うのは底です。プログラムの底は、書く人が決めます。設計の底は、動かせない所として出会います。置いたものが、きれいに逆の順で戻るとも限りません。

<div><div class="tablefit ks-stack"><table><thead><tr><th>どこ</th><th>設計できるか</th><th>すること</th></tr></thead><tbody>
<tr><td>移る手前</td><td>できる</td><td>資源と機会を置く</td></tr>
<tr><td>移り変わり</td><td>できない</td><td>待つ。移ったかどうかを見る</td></tr>
<tr><td>移ったあと</td><td>できる</td><td>いまの状態に合わせて応じる。置いたものを受け取り直す</td></tr>
</tbody></table></div></div>

作ったとおりに切り替わる画面は、外れた例に見えます。切り替えは、たしかに設計できます。けれども、画面を作るのは、見る人に何かが起きてほしいからです。空の一覧を見た人が、記録を付けたくなるかどうかは、画面の側では決められません。作ったとおりに切り替わるものを見つけたら、その先にいる人の状態も見ます。

## 手順

<!--OPEN-->

<!--UML:flow 応じ方が、また合わなくなった-->

<a id="psh-steps"></a>手順を行うのは、プロジェクトをデザインする人です。番号は、おおよその順番です。重なることも、戻ることもあります。

<details id="psh-fig-steps" data-peek hidden><summary>図の読み方：七つの手順</summary>

- **1〜3**：状態を見分ける言葉を、手元に用意する。
- **4・5 の「今」と「先」**：今の姿と、ありたい姿。
- **6・7 の丸**：状態。矢印は、移りうる道。
- **仮のもの**：例の状態の名前と、残り時間・疲れは、Claude が作った例。

</details>

<figure class="glow-card reader-figure"><p class="fig-title"><b>七つの手順</b> <a class="info-i" href="#psh-fig-steps" aria-label="図「七つの手順」の読み方"></a></p><!--psh-fig:steps--><svg xmlns="http://www.w3.org/2000/svg" class="fig-compact fig-w30" viewBox="0 0 450 576" role="img" aria-label="七つの手順を、小さな絵でたどる。1 集める。余裕がある、迷っているなど、状態の種類を並べる。2 指さす。「いま、余裕が無い」と一文で書く。3 絞る。残り時間と疲れのように、何で決まるかを選ぶ。4 置く。今の姿と、ありたい姿を置き、差と時間を見る。5 掘る。間を埋める、資源と機会を挙げる。6 描く。丸と矢印で描き、応じ方を添える。7 通す。一つの話をたどり、合わない所を直す。応じ方がまた合わなくなったら、前の手順へ戻る"><text x="6" y="18" text-anchor="start" font-size="13" fill="var(--ink)">1　集める：状態の種類を並べる</text><rect x="10" y="34" width="80" height="27" rx="6" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="50.0" y="52.0" text-anchor="middle" font-size="12" fill="var(--ink)">余裕がある</text><rect x="98" y="34" width="80" height="27" rx="6" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="138.0" y="52.0" text-anchor="middle" font-size="12" fill="var(--ink)">迷っている</text><rect x="10" y="70" width="80" height="27" rx="6" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="50.0" y="88.0" text-anchor="middle" font-size="12" fill="var(--ink)">急いでいる</text><rect x="98" y="70" width="80" height="27" rx="6" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="138.0" y="88.0" text-anchor="middle" font-size="12" fill="var(--ink)">余裕が無い</text><path d="M200 66L230 66" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><path d="M223.0 70.0L230 66L223.0 62.0" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><text x="238" y="18" text-anchor="start" font-size="13" fill="var(--ink)">2　指さす：いまを、一文で書く</text><rect x="242" y="34" width="80" height="27" rx="6" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="282.0" y="52.0" text-anchor="middle" font-size="12" fill="var(--ink)">余裕がある</text><rect x="330" y="34" width="80" height="27" rx="6" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="370.0" y="52.0" text-anchor="middle" font-size="12" fill="var(--ink)">迷っている</text><rect x="242" y="70" width="80" height="27" rx="6" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="282.0" y="88.0" text-anchor="middle" font-size="12" fill="var(--ink)">急いでいる</text><rect x="330" y="70" width="80" height="27" rx="6" style="fill:var(--white);stroke:var(--coral)" stroke-width="1.5"/><text x="370.0" y="88.0" text-anchor="middle" font-size="12" fill="var(--ink)">余裕が無い</text><text x="326" y="118" text-anchor="middle" font-size="12" fill="var(--ink)">「いま、余裕が無い」</text><path d="M326 126V134H94V146M90 140L94 146L98 140" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><text x="6" y="168" text-anchor="start" font-size="13" fill="var(--ink)">3　絞る：何で決まるかを選ぶ</text><text x="10" y="206.5" text-anchor="start" font-size="12" fill="var(--ink)">残り時間</text><path d="M72 202H180" stroke="var(--ink)" stroke-opacity=".35" stroke-width="1.6" fill="none"/><circle cx="102" cy="202" r="7" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="10" y="240.5" text-anchor="start" font-size="12" fill="var(--ink)">疲れ</text><path d="M72 236H180" stroke="var(--ink)" stroke-opacity=".35" stroke-width="1.6" fill="none"/><circle cx="158" cy="236" r="7" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><path d="M200 216L230 216" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><path d="M223.0 220.0L230 216L223.0 212.0" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><text x="238" y="168" text-anchor="start" font-size="13" fill="var(--ink)">4　置く：今と、ありたい姿</text><path d="M276 237L374 199" stroke="var(--ink)" stroke-opacity=".35" stroke-width="1.6" fill="none" stroke-dasharray="4 4"/><circle cx="262" cy="242" r="15" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="262" y="246.5" text-anchor="middle" font-size="12" fill="var(--ink)">今</text><circle cx="388" cy="194" r="15" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5" stroke-dasharray="4 4"/><text x="388" y="198.5" text-anchor="middle" font-size="12" fill="var(--ink)">先</text><text x="350" y="242" text-anchor="start" font-size="12" fill="var(--ink)">差と、時間</text><path d="M326 276V284H94V296M90 290L94 296L98 290" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><text x="6" y="318" text-anchor="start" font-size="13" fill="var(--ink)">5　掘る：間を埋めるもの</text><path d="M44 387L142 349" stroke="var(--ink)" stroke-opacity=".35" stroke-width="1.6" fill="none" stroke-dasharray="4 4"/><circle cx="30" cy="392" r="15" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="30" y="396.5" text-anchor="middle" font-size="12" fill="var(--ink)">今</text><circle cx="156" cy="344" r="15" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5" stroke-dasharray="4 4"/><text x="156" y="348.5" text-anchor="middle" font-size="12" fill="var(--ink)">先</text><rect x="44" y="354" width="48" height="25" rx="6" style="fill:var(--white);stroke:var(--coral)" stroke-width="1.5"/><text x="68.0" y="371.0" text-anchor="middle" font-size="12" fill="var(--ink)">資源</text><rect x="94" y="372" width="48" height="25" rx="6" style="fill:var(--white);stroke:var(--coral)" stroke-width="1.5"/><text x="118.0" y="389.0" text-anchor="middle" font-size="12" fill="var(--ink)">機会</text><path d="M200 366L230 366" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><path d="M223.0 370.0L230 366L223.0 362.0" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><text x="238" y="318" text-anchor="start" font-size="13" fill="var(--ink)">6　描く：丸と矢印と、応じ方</text><path d="M276 379L313 354" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><path d="M309.4 361.2L313 354L305.0 354.6" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><path d="M339 354L376 379" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><path d="M368.0 378.4L376 379L372.4 371.8" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><circle cx="264" cy="388" r="13" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><circle cx="326" cy="344" r="13" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><circle cx="388" cy="388" r="13" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="264" y="416" text-anchor="middle" font-size="12" fill="var(--ink)">応じ方</text><text x="388" y="416" text-anchor="middle" font-size="12" fill="var(--ink)">応じ方</text><text x="344" y="340" text-anchor="start" font-size="12" fill="var(--ink)">応じ方</text><path d="M326 426V434H94V446M90 440L94 446L98 440" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><text x="6" y="468" text-anchor="start" font-size="13" fill="var(--ink)">7　通す：一つの話で確かめる</text><path d="M44 529L81 504" style="stroke:var(--coral)" stroke-width="2" fill="none"/><path d="M77.4 511.2L81 504L73.0 504.6" style="stroke:var(--coral)" stroke-width="2" fill="none"/><path d="M107 504L144 529" style="stroke:var(--coral)" stroke-width="2" fill="none"/><path d="M136.0 528.4L144 529L140.4 521.8" style="stroke:var(--coral)" stroke-width="2" fill="none"/><circle cx="32" cy="538" r="13" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><circle cx="94" cy="494" r="13" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><circle cx="156" cy="538" r="13" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="94" y="566" text-anchor="middle" font-size="12" fill="var(--ink)">合わない所を直す</text><path d="M200 516L230 516" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><path d="M223.0 520.0L230 516L223.0 512.0" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><rect x="238" y="488" width="206" height="60" rx="6" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5" stroke-dasharray="4 4"/><text x="341" y="513" text-anchor="middle" font-size="12" fill="var(--ink)">応じ方が、また合わなくなったら</text><text x="341" y="533" text-anchor="middle" font-size="12" fill="var(--ink)">前の手順へ戻る</text></svg><!--/psh-fig--></figure>

### 始める前に、要るもの

状態を指さすには、次の四つが助けになります。足りないものは、借りたり、人と一緒に補ったりできます。

<div class="tablefit ks-stack">

| 要るもの | 無いときは |
|---|---|
| **読書と経験**：状態の種類を知っていること | 似た題材の本や、詳しい人の話から借りる |
| **現状分析の手法**：いまを見る枠 | 「[創造の現状分析フレームワーク](creation-framework.html)」は、どの対象にも使える。人の心を細かく見るなら「[心の現状分析手法](psyche-asis.html)」 |
| **オブジェクト指向の見方**：もの（クラス）と、その性質（プロパティ）と、動き（メソッド）に分けること | 「何が・どんなで・どう動くか」の三つを、別々の欄に書く |
| **自己の対象化**：自分の見方も、外から眺めること | 「[止観とは](shikan.html)」を手がかりにする。一人で難しければ、ほかの人と一緒に見る |

</div>

### 1　集める — 状態の種類を並べる

<!--UML:out 状態の種類の一覧-->

まず、対象を一つ決めます。次に、「場」「波」「縁」「渦」「束」のどれに見えるかを、大まかに見ます。それで目の前の違いを見分けられれば、五つの語をそのまま使えます。粗すぎるときは、本・経験・記録を手がかりに、その対象がとる状態を並べ、使えるものを残します。

確かめる問いは、次の二つです。

- 材料が無いまま、作る側の思いつきで埋めていないか。
- その状態を、実際に見たことのある人がいるか。

### 2　指さす — 「〜である」と書く

<!--UML:out いまの状態の一文-->

いまの状態を、「〜は、〜である」の文で書きます。状態は、していることや、起きた出来事とは別に書きます。「走っている」は動作、「追い詰められている」は状態です。見分ける目安は、その言葉で、同じ頼みへの応じ方の違いを説明できるかどうかです。「守っている」のように動作に似た形でも、説明できれば、状態の名前に使えます。

確かめる問いは、次の二つです。

- 動作や出来事を、状態の名前にしていないか。
- その人や物の、変わらない性質のように書いていないか。

### 3　絞る — 何で決まるかを、少しだけ選ぶ

<!--UML:out 持ち主と、状態のプロパティ-->

状態の違いを作っているものを、少しだけ選びます。これが、状態のプロパティです。変わりにくいものは、持ち主の側に書きます。

足し引きは、この手順の中で済ませます。いったん決めたら、しばらく動かしません。合わない場面のたびに足し引きすると、何を確かめているのかが分からなくなります。

確かめる問いは、次の二つです。

- 選んだものだけで、集めた状態を見分けられるか。
- 合わない場面に出会うたびに、足したり引いたりしていないか。

### 4　置く — 今の姿と、ありたい姿

<!--UML:out 現状と目標を置いた図-->

今の姿（As-Is）と、ありたい姿（To-Be）の二つの時点に、それぞれの状態を置きます。状態の名前がまだ付かないときは、いまの場面と、目指す成果を書いておきます。間には、使える時間と、二つの差（ギャップ）を書き添えます。目標は、途中で変わることがあります。

確かめる問いは、次の二つです。

- 見ている時間の幅は、どれくらいか。一瞬と、一日と、何年かを混ぜていないか。
- ありたい姿は、だれにとってのものか。

### 5　掘る — 間を埋める、資源と機会

<!--UML:out ギャップを埋めるものの一覧-->

二つの時点の間を、内と外に分けて見ます。内には、力や時間などの資源があります。外には、助けになる人や、偶然の出来事などの機会があります。負担や妨げになるものも、同じように挙げます。

確かめる問いは、次の二つです。

- 使えるのに、まだ使っていないものは何か。
- 「移らせる」ことまで、設計に入れていないか。入っていたら、その手前に置けるものへ書き直す。

### 6　描く — 丸と矢印、状態ごとの応じ方

<!--UML:out 状態遷移図 | 応じ方 | 図の横に置く-->

状態を丸で描き、移り方を矢印で結んで、矢印に名前を付けます。描き方は「[プロジェクトのデザインパターン：ファサード](project-pattern-facade.html#ppf-steps)」の、丸と線の付け方と同じ要領です。ここでは、線に向きを付けます。矢印は、移りうる道です。こうすれば移る、という約束ではありません。

図ができたら、同じ頼みや操作を一つ選びます。状態ごとに、何が返ってきそうか、こちらはどう応じるかを書き添えます。

確かめる問いは、次の二つです。

- 矢印は、「どこから・何が変わって・どこへ」と読めるか。「こうすれば移る」と読める書き方になっていないか。
- 応じ方が同じ状態は、一つにまとめられないか。

### 7　通す — 一つの話で確かめる

<!--UML:out 直した図-->

よく知っている話や、実際の一件を選び、始めから終わりまで図の上でたどります。合わない所が見つかったら、次の順に見直します。

1. もとの材料と、状態の名前のつなぎ
2. 時間の幅
3. 二つの状態の、間にいないか
4. 状態のプロパティ

プロパティを最後に見るのは、ここを替えると、図の全部を見直すことになるからです。

確かめる問いは、次の二つです。

- 都合のよい場面だけを、選んでいないか。
- 図に描けなかったことを、描けなかったと書き残したか。

## 事例 — 『走れメロス』

<!--OPEN-->

<a id="psh-melos"></a>太宰治の小説の、最後の一日を見ます。結末まで触れます。

メロスは、人を信じられない王に捕まり、処刑されることになりました。妹の結婚式を挙げるために三日の猶予をもらい、友を身代わりに置いていきます。三日目の日没までに戻らなければ、友が殺されます。

式を済ませた翌朝、メロスは自分を叱りながら村を出ます。半ばまでは、歌って歩く余裕も戻ります。ところが、川の橋は流され、山賊に襲われ、峠を下りた所で力が尽きます。もうどうでもいい、と一度は投げ出します。まどろみから覚めて水を飲むと、また走り出し、日没の間際に刑場へ着きます。メロスは友に、一度はあきらめたことを打ち明けます。

### 手順の順に、当ててみる

<div><div class="tablefit ks-stack"><table><thead><tr><th>手順</th><th>この話では</th></tr></thead><tbody>
<tr><td>1　集める</td><td>四つの名前（いつも通り・揺れている・守っている・抱えている）を借りる。もとは、<a href="psyche-asis.html#pa-81">心の現状分析手法</a>が使う 81 の状況（性格の九つの型と、健全さの九つのレベルの組み合わせ）</td></tr>
<tr><td>2　指さす</td><td>峠の下のメロスは、「守っている」。自分をかばい、つらさを遠ざけている</td></tr>
<tr><td>3　絞る</td><td>持ち主は、メロスという人。状態は、「恐れ」「囚われ」「耐性」「圧」「支え」の五つで見る</td></tr>
<tr><td>4　置く</td><td>今の姿は、歌って歩く朝（いつも通りと、仮に見る）。ありたい姿は、王に信実を見せること。使える時間は、日没まで</td></tr>
<tr><td>5　掘る</td><td>助けは、眠りと、水の一口と、信じられていること。負担は、迫る日没と、友の命</td></tr>
<tr><td>6　描く</td><td>下の図と表</td></tr>
<tr><td>7　通す</td><td>結末までたどると、力が戻ることと、「囚われ」がゆるむことは、別々に起きていた</td></tr>
</tbody></table></div></div>

1 の四つの名前と、3 の五つは「[恐れと囚われの状態遷移モデルとは](state-loop.html)」（工事中）で決めたものです。心を見るときの一つのモデルで、ほかの対象では、別のものを選びます。

<figure class="glow-card reader-figure" id="psh-melos-fig" data-zoom data-zoom-title="メロスの心の状態遷移（一日の単位）"><p class="fig-title"><b>メロスの心の状態遷移（一日の単位）</b> <a class="info-i" href="#psh-melos-reading" aria-label="この図の読み方について"></a></p><img class="fig-wide" src="../assets/img/state-core-melos.svg" alt="左下が現状、右上が目標・成果。丸が状態、まっすぐな矢印が能動、破線の矢印が Falling。歌って歩く所はいつも通り（仮）。力が尽きて、峠の下で守っている。希望が生れて走り出すが、泉のあとも守っている。夕日の中では抱えている。刑場で友に打ち明け、囚われがゆるむ。目標は「信実を見せる」からもっと大きいものへ変わる。" width="1280" height="720" loading="lazy"><img class="fig-narrow" src="../assets/img/state-core-melos-narrow.svg" alt="左下が現状、右上が目標・成果。丸が状態、まっすぐな矢印が能動、破線の矢印が Falling。歌って歩く所はいつも通り（仮）。力が尽きて、峠の下で守っている。希望が生れて走り出すが、泉のあとも守っている。夕日の中では抱えている。刑場で友に打ち明け、囚われがゆるむ。目標は「信実を見せる」からもっと大きいものへ変わる。" width="430" height="1186" loading="lazy"><figcaption>左下が今の姿、右上がありたい姿。間を、丸と矢印でたどります。</figcaption></figure>

<details id="psh-melos-reading" data-peek hidden><summary>この図の読み方</summary>

- 丸は、その時の状態です。
- まっすぐな矢印は、自分から働きかけた動きです。破線の矢印は、気づくとなっていた動きです。
- 働きかけることは、自分で選べます。それで次の状態へ移るかどうかは、決められません。
- 右上の破線の丸は、はじめの目標です。走っているうちに、目標も変わりました。
- 横の長さは、時間の長さを表していません。当てはめは Claude の読みで、測った値ではありません。

</details>

くり返し出てくる問い「間に合うか」への応じ方を、状態ごとに並べます。右の列は、もし隣に走る仲間がいたら、と Claude が考えた応じ方です。物語にはありません。

<div><div class="tablefit ks-stack"><table><thead><tr><th>いまの状態</th><th>「間に合うか」への応じ方（原文）</th><th>隣にいる人の、応じ方</th></tr></thead><tbody>
<tr><td>いつも通り（朝の道）</td><td>「そんなに急ぐ必要も無い。ゆっくり歩こう」</td><td>残りの道のりと時間を、一緒に確かめる</td></tr>
<tr><td>守っている（峠の下）</td><td>「私は、おくれて行くだろう」</td><td>責めずに、水と休みを渡す</td></tr>
<tr><td>抱えている（夕日の中）</td><td>「いや、まだ陽は沈まぬ」</td><td>止めずに、並んで走る</td></tr>
</tbody></table></div></div>

同じ「がんばれ」でも、朝なら届き、峠の下では重荷になるかもしれません。応じ方を状態ごとに分けて書くのは、このためです。

### 動かせない所と、折り返し

峠の下で、メロスは自分から立ち直ったのではありません。まどろみ、水を飲むと、希望が生まれていました。だれも、その瞬間を作っていません。ただ、ここで戻ったのは力で、状態は「守っている」のままです。

状態が「抱えている」に移って見えるのは、夕日の中です。どこで移ったのかは、本文からは読めません。ここでメロスは、「信じられているから走るのだ」と言います。友は、はじめに身代わりを引き受け、待っていました。はじめに置かれたものを、移ったあとで受け取り直した、と読めます。

### この話に、無いこと

- **見たのは、一人の、一日だけです。** 何年もかけた変わり方は、「[二つの物語で、心の状態の移り変わりを見る](state-loop-cases.html)」（工事中）の、もう一つの物語にあります。
- **移り方を、だれも設計していません。** 物語の中のことを、あとから図にしたものです。

<details><summary>出典</summary>

- 太宰治『走れメロス』（[青空文庫](https://www.aozora.gr.jp/cards/000035/files/1567_14913.html)）

</details>

## 事例 — サービスと、画面

<!--OPEN-->

<a id="psh-ux"></a>心のほかの対象にも、同じ手順を当ててみます。サービスデザインのジャーニーマップと、画面の設計で使われる五つの状態です。

- **ジャーニーマップ**：使う人の目標と行動を時間の順に並べ、考えと感情を書き足して、一つの物語にした図です。はじめに、だれの、どんな場面かを決めます（<a href="https://www.nngroup.com/articles/customer-journey-mapping/">ニールセン・ノーマン・グループの解説</a>）。
- **五つの画面**：デザイナーのハーフは、一つの画面には、理想・空・エラー・一部だけ・読み込み中の、五つまでの状態があると書いています。どの画面でも、この五つを考えるように勧めています（<a href="https://www.oreilly.com/content/mechanics-interface-design">The mechanics of interface design</a>）。

どちらも、ステートパターンの例として書かれたものではありません。手順に当てたのは、Claude の読みです。

サービスの例には、宮沢賢治の童話『注文の多い料理店』を使います。結末まで触れます。山で迷った二人の紳士が、一軒の西洋料理店を見つけます。扉を開けるたびに、髪を整える、鉄砲を置く、クリームを塗る、と客への注文が書かれています。二人は良いほうに読んで従いますが、料理されるのは自分たちだと、体に塩をもみ込めという注文の所で気づきます。

<div><div class="tablefit ks-stack"><table><thead><tr><th>手順</th><th>サービス：『注文の多い料理店』の客</th><th>画面：買い物の記録の一覧</th></tr></thead><tbody>
<tr><td>1　集める</td><td>店の札と、客の言葉を、起きた順に集める。状態は、『走れメロス』と同じ四つの名前を借りる</td><td>五つの状態を、そのまま借りる</td></tr>
<tr><td>2　指さす</td><td>扉を進む二人は、「守っている」。店の注文を、良いほうに読み続ける</td><td>「この一覧は、空である」</td></tr>
<tr><td>3　絞る</td><td>持ち主は、客の二人。ここでは一人として見る。状態は、「恐れ」「囚われ」「耐性」「圧」「支え」の五つで見る</td><td>持ち主は、一覧の画面。状態は、中身の量と、通信の結果で見る。見る人の状態は、別に書く</td></tr>
<tr><td>4　置く</td><td>今の姿は、山で迷い、腹が空いた所。ありたい姿は、何か食べること。途中で、遁げることに変わる</td><td>初めて開いた時から、記録がそろうまで</td></tr>
<tr><td>5　掘る</td><td>助けは、もう一人と気づきを確かめ合うことと、犬と猟師。鉄砲や眼鏡は、自分で手放していく</td><td>見本、短い案内、やり直しのボタン</td></tr>
<tr><td>6　描く</td><td>下の図。店との接点と、心の状態を、二段に並べる</td><td>状態ごとの画面と、移るきっかけの操作を描く</td></tr>
<tr><td>7　通す</td><td>結末までたどると、店の予定どおりに進む間、ずっと「守っている」が続いていた</td><td>五つの画面を、順に出してみる</td></tr>
</tbody></table></div></div>

買い物の記録は、Claude が作った例です。

<figure class="glow-card reader-figure" id="psh-ryouri-fig" data-zoom data-zoom-title="『注文の多い料理店』：店との接点と、心の状態"><p class="fig-title"><b>『注文の多い料理店』：店との接点と、心の状態</b> <a class="info-i" href="#psh-ryouri-reading" aria-label="この図の読み方について"></a></p><img class="fig-wide" src="../assets/img/state-touch-ryouriten.svg" alt="二人の紳士の心の状態遷移（一日の単位）。左下が現状、右上が目標・成果。下の段が接点。山で迷うは揺れている、扉を進むは守っている、塩の扉は揺れている、鍵穴の前は読めない、草の中はいつも通り。目標は「何か食べる」から「遁げる」へ変わる。料理店との接点は 15 個。" width="1620" height="1291" loading="lazy"><img class="fig-narrow" src="../assets/img/state-touch-ryouriten-narrow.svg" alt="二人の紳士の心の状態遷移（一日の単位）。左下が現状、右上が目標・成果。下の段が接点。山で迷うは揺れている、扉を進むは守っている、塩の扉は揺れている、鍵穴の前は読めない、草の中はいつも通り。目標は「何か食べる」から「遁げる」へ変わる。料理店との接点は 15 個。" width="430" height="2668" loading="lazy"><figcaption>目標へ向かう心の状態の下に、店との接点（やりとり）を、起きた順に並べた図。接点の書き方は <a href="https://cjml.no/">CJML</a> v3.0（© SINTEF）に倣い、記号を字に替え、心の状態を足した。この図は <a href="https://creativecommons.org/licenses/by-sa/4.0/deed.ja">CC BY-SA 4.0</a>。</figcaption></figure>

<details id="psh-ryouri-reading" data-peek hidden><summary>この図の読み方</summary>

- 上の段は、左下の現状から、右上の目標へ向かう心の状態です。
- 下の段の丸と四角は、店との接点です。縁の色は、だれから始めたかを表します。太い横線は、一つの状態が続いた範囲です。
- 接点のうち、店の予定から外れたものは、分けて書いてあります。どこまでが店の予定かは、札の並びから Claude が読みました。
- 本人の言葉は、物語の原文です。
- 心の状態は、Claude の読みです。診断でも、測った値でもありません。
- 並びは起きた順で、時間の長さは表していません。

</details>

香水の扉まで、接点は店の予定どおりに進みます。二人の言葉も「作法の厳しい家だ」「じつに用意周到だね」と、店をほめています。接点と言葉だけを見ると、うまくいっているサービスに見えます。心の状態の段を足すと、その間ずっと「守っている」と読めます。満足しているように見える時にも、状態は別に確かめる必要があるかもしれません。

二つを比べると、[動かせない所](#psh-constraint)の現れ方が違います。画面の切り替えは作れますが、記録を付け続けたくなるかは作れません。店は札を並べられますが、客がどの札でおかしいと気づくかは決められません。矢印は、起こせることとしてでなく、起こりうることとして描きます。

## このやり方が、できた時の話

<!--OPEN-->

<a id="psh-made"></a>七つの手順は、先に決めて使ったものではありません。「[恐れと囚われの状態遷移モデル](state-loop.html)」（工事中）を pjdhiro と Claude が作った時の流れを、あとから整理したものです。

実際の順は、手順の番号とは違いました。

- **種類は、先に手元にありました。** pjdhiro は、読書で知識を集め、使えるものを経験で選んでいました。性格の型と、発達の段階です。Claude との対話で、これが「恐れ」と「囚われ」の二つに絞られました。<!--出どころ:発言 2026-12-30-->
- **名前が、プロパティより先に出ました。** 「揺れている」「守っている」という名前があり、何で決まるかは、あとから五つに決まりました。
- **一度、増やしすぎました。** 状態を動かすものは、七つまで増えました。合わない場面のたびに足していたからです。何を確かめているのかが、分からなくなりました。五つで止めてから、二つの物語を、同じ形の図に載せられました。
- **ずれに気づいたのは、ほかの人の目でした。** 次へ進むきっかけの多くは、「違う」という指摘でした。

手順の 3 で「決めたら、しばらく動かさない」、7 で「プロパティを最後に見る」としたのは、この時のつまずきからです。五つがどう決まったかは「[五つのプロパティを、どう決めたか](state-loop.html#sl-props)」にあります。

一つのモデルを作った時の話なので、ほかの対象でも同じ所でつまずくとは限りません。

## ステートでは足りない場面

<!--OPEN-->

<a id="psh-limits"></a>状態に分けると、かえって手間が増えることがあります。

<div class="tablefit ks-stack">

| 場面 | どうするか |
|---|---|
| 状態が少ししか無い。または、移り方がめったに変わらない | 図は要らない。ソフトウェアでも、[やりすぎになりうる](https://refactoring.guru/design-patterns/state)とされる。応じ方を、一行ずつ書けば足りる |
| 状態が、いくつも重なって見える | 一つに決めず、どの二つの間にいるかを書く |
| やり方を選びたいだけで、相手の状態は変わっていない | ストラテジーのほうが合う。違いは「[このサイトを、デザインパターンにつなぐ](site-design-patterns.html#sdp-state)」にある |
| 言葉や見方が合わない | [アダプター](project-pattern-adapter.html)で、間に対応の表を置く |

</div>

人に使うときは、状態の名前を、その人への評価にしないことも大切です。名前は、図の上の目印です。「あなたは守っている」と本人に告げると、かえって守りを固めさせるかもしれません。

## どこで使うか

<!--OPEN-->

<a id="psh-where"></a>人の心を対象にするときは、次のページに、もっと細かい手順と例があります。

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="psyche-asis-loop.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">心の動きを、状態の移り変わりで見る（私の場合）（工事中）</span><span class="reader-linkcard__sub">心の状態を五つの値で受け取り、図に描く手順。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/psyche-asis-loop.html</span></span>
</a>
<a class="reader-linkcard glow-link" href="creation-framework-use.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">創造の現状分析フレームワーク（やり方）</span><span class="reader-linkcard__sub">どの対象にも使える、いちばん広い見方の使い方。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/creation-framework-use.html</span></span>
</a>
</div>

デザインの進め方の中では、創造の現状分析で動きを大きく見たあと、関わる人や物の状態を細かく見る所で使います。

## 保持論点

<!--OPEN-->

- 状態の種類は、いくつまで増やしてよいのでしょうか。
- 五つの語のように、順に進むようにも同時に起きるようにも見えるものを、一枚の図にどう描けばよいのでしょうか。

## このページについて

<!--OPEN-->

このページは、pjdhiro の依頼で、Claude が書きました（2026-12-30）。文責は Claude です。

- **pjdhiro が示したもの**：創造の5段階を、万物の状態の移り変わりと見ること。移り変わりそのものは動かせず、そこが折り返し地点になること。種類を集める・状態を指さす・二つの時点に置く・資源と機会で掘る・図に描く、という流れ。始める前に要る四つ。
- **Claude の案**：降りる・折り返す・戻るの三つに分けた書き方と、再帰との比べ方、七つの手順への分け方、状態ごとの応じ方を書き添えること、確かめる問い、サービスと画面の例、手順への当てはめ。

この手順を、実際のプロジェクトで始めから使った記録は、まだありません。デザインパターンの来歴は「[デザインパターンとは](design-patterns.html)」にあります。

<details><summary>出典</summary>

- Hurff, S. (2016). [The mechanics of interface design](https://www.oreilly.com/content/mechanics-interface-design). O'Reilly.
- SINTEF Digital (2026). [Customer Journey Modeling Language (CJML) v3.0](https://cjml.no/cjml/). CC BY-SA 4.0.
- Kaplan, K. (2016). [When and How to Create Customer Journey Maps](https://www.nngroup.com/articles/customer-journey-mapping/). Nielsen Norman Group.
- 宮沢賢治『注文の多い料理店』（[青空文庫](https://www.aozora.gr.jp/cards/000081/files/43754_17659.html)）
- Refactoring.Guru. [State](https://refactoring.guru/design-patterns/state).
- 17-214, Carnegie Mellon University (2022). [Design Patterns Tour](https://cmu-17-214.github.io/s2022/slides/20220419-design-patterns-tour.pdf). 授業の資料。

</details>
