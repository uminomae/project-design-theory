# 起業家の漸化式と、ジュリア集合

<figure class="jp-hero" data-zoom data-zoom-title="pjdhiro が生成 AI（Google の Gemini）で作った絵です"><img src="../assets/img/julia-post-order.webp" alt="生成 AI（Google の Gemini）で作った絵。紺色の宇宙を背景に、金色に光るフラクタルの枝が渦を巻いて広がり、中心へ寄っていく点の並びと、曲がった格子が重なる。左上に、z → z² + c を後置再帰でくり返す疑似コード「function walk(z, c, n)」の四行が英語で書かれ、終わりの行に「gather on the way back」（戻りながらまとめる）とある。数式どおりに計算した図ではない" width="1024" height="572"><figcaption>pjdhiro が生成 AI（Google の Gemini）で作った絵です。数式どおりに計算した図ではありません。</figcaption></figure>

<div class="reader-lead glow-card" id="jp-gist"><span class="reader-lead__label">ざっくりいうと</span>
<p>このページは、pjdhiro の依頼で Claude が式を一歩ずつ打って確かめ、起業家の歩みをジュリア集合を描く式に当てる pjdhiro の見立てを考えています。</p>
<p>問い：起業家の一歩がジュリア集合の式に似ているなら、神・愛・美のポテンシャルは、その式のどこにあるのでしょうか。</p>
<p>今のところの答え：自己と自己の掛け算のような一歩を、Love と呼びたいものが一定の力でずらすと見ると、可能性の場は、ジュリア集合の縁のようなものかもしれません。</p>
<p>骨格：起業家の行動を入れ子の深さ優先探索と見るところから始め、ジュリア集合の漸化式に当て、式を逆にたどって見えるポテンシャル、美と起業家のエネルギーを経て、当初の直感から読み直します。</p>
<p>図を一つ動かしながら読む、<a href="julia-potential-hs.html">高校生向けのやさしい解説</a>もあります。</p>
</div>

<p class="reader-summary__title">概要</p>

起業家の歩みをジュリア集合の式に当てはめる、と聞くと、こじつけに見えるかもしれません。このページを読む効果について、pjdhiro はこう見ています。

<strong>pjdhiro の見方：</strong>こじつけのような論であることは否定しません。ジュリア集合に当てはめようとしている、というのは、むしろその通りで、それによって発散思考をしたい。ゴールでなく、次の足場としての発散です。アブダクションを妄想と演繹の中間くらいの精度になるようなイメージで推論した。その過程は、皆さんの足場となるかもしれないと思ったのです。

出発点は、pjdhiro の次の見立てです。

<strong>pjdhiro の見方：</strong>漸化式は、起業家のよう。Love と呼びたいものは、重力のようにドリフトする。それは、ジュリア集合の漸化式のようだ。

このページは、起業家の一歩を、ジュリア集合を描く式 `z → z² + c` に当てはめます。`z` を起業家の脳内の自己（気づきや決定も、その働きに入る）、`z²` を脳内で起きる自己と自己の掛け算、`c` を Love と呼びたいものの重力と、仮に置きます。
<!--UML:attr z | 起業家の脳内の自己（仮に置く）-->
<!--UML:attr z² | 脳内で起きる自己と自己の掛け算（仮に置く）-->
<!--UML:attr c | Love と呼びたいものの重力（仮に置く）-->

<p class="jp-peek-chips"><a href="#jp-about-julia"><img src="../assets/img/julia-thumb.png" alt="" width="96" height="96">ジュリア集合とは</a></p>

<figure class="glow-card reader-figure jp-fig" id="jp-about-julia" data-peek data-peek-dock="ジュリア集合とは" data-peek-thumb="../assets/img/julia-thumb.png" data-peek-title="ジュリア集合とは" hidden>
<p class="jp-fig__title">ジュリア集合とは</p>
<div class="jp-stage"><canvas id="jp-intro-cv" width="520" height="660" aria-label="ジュリア集合ができるまでを、場面ごとに動かして見せるアニメ。c を一つ決め、0 から二乗して c を足すをくり返し、遠くへ行く点と行かない点を塗り分け、その縁がジュリア集合になる。一歩を逆に戻すと点は二つに分かれて境目に集まる。c を変えると形が変わる"></canvas><p class="jp-stage__no" id="jp-intro-no">1 / 8</p><p class="jp-stage__cap" id="jp-intro-cap" aria-live="polite">z も c も、平面の上の一点で表せる数（複素数）です。まず、c を一つ決めます。</p></div>
<div class="jp-media" role="group" aria-label="再生の操作"><button type="button" id="jp-intro-reset" class="jp-media__icon" aria-label="最初から" title="最初から"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 5h2.4v14H6zM19 5v14L9 12z"/></svg></button><button type="button" id="jp-intro-play" class="jp-media__play" aria-pressed="false" aria-label="再生" title="再生・止める"><svg class="jp-media__on" viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5v14l11-7z"/></svg><svg class="jp-media__off" viewBox="0 0 24 24" aria-hidden="true"><path d="M7 5h3.6v14H7zM13.4 5H17v14h-3.6z"/></svg></button><button type="button" id="jp-intro-back" class="jp-media__word">一場面戻す</button><button type="button" id="jp-intro-step" class="jp-media__word">一場面進める</button></div>
<figcaption>ジュリア集合は、<code>z → z² + c</code> のような簡単な式をくり返すと現れる形です。名は、フランスの数学者ガストン・ジュリアにちなみます。定義と、似た形が別の式の地図にも現れるわけは、概念ページ「<a href="julia-set.html">ジュリア集合とは</a>」にあります。二乗のはたらきは図「<a href="#jp-sq">二乗を手で動かす</a>」で、遡る一段は章「<a href="#jp-back">ジュリア集合を、逆にたどる</a>」で、手で動かして見られます。図は、このページで計算して描きました（計算は Claude）。出典：J. Milnor (1990) "<a href="https://arxiv.org/abs/math/9201272">Dynamics in One Complex Variable: Introductory Lectures</a>"（arXiv の本文で照合済）。くり返しても遠くへ行かない点の集まり（充填ジュリア集合）の縁がジュリア集合であることは、§17 の補題 17.1（p.17-1）。マンデルブロ集合の定め（0 から打った値が遠くへ行かない <code>c</code> の集まりで、そのとき形がひとつながりになる）は、付録 F（p.F-1）。</figcaption>
</figure>

<figure class="reader-video" id="jp-reference-video"><div class="reader-video__frame"><iframe src="https://www.youtube-nocookie.com/embed/wjWa7iUuq1A" title="参考動画「Left of Centre - A Julia Set Fractal Zoom」（Maths Town・YouTube）" loading="lazy" allow="accelerometer; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe></div><figcaption>参考動画「<a href="https://www.youtube.com/watch?v=wjWa7iUuq1A">Left of Centre - A Julia Set Fractal Zoom</a>」（Maths Town・YouTube）</figcaption></figure>

<a id="jp-main-q"></a>この見立てから、次の問いが立ちました。

<strong>pjdhiro の問い：</strong>ジュリア集合のような何かが、神・愛・美のポテンシャルなのではないか。

ここでのポテンシャルは、pjdhiro の言葉では「場と呼びたいような、可能性」です。

<div class="reader-lead"><span class="reader-lead__label">今の答え</span>
<p>起業家の一歩の中で、自己と自己の掛け算のようなものが起きている、と見ます。もしも自己が一つでないなら、掛け合わさる自己達そのものが、まだ形になっていない可能性なのかもしれません。Love と呼びたいものを駆動源として、起業家が意思決定していると見たら、その可能性の場は、ジュリア集合のようなものかもしれません。これがこのページの主題です。その場には、美の定義から近寄り、美は起業家のエネルギーに近いのかもしれない、という仮説を置きます。</p>

<p>式を打っていくと、一定の力（<code>c</code>）、一か所へ寄ろうとする渦のような軌跡、その軌跡を惹きつける届かない一点、の三つが見えてきます。起業家を駆るものは、一定の力と届かない一点という、Love の二つの面かもしれません。一定なのは一歩ごとに同じだけ足す働き方で、Love と呼びたいものの <code>c</code> の値は一つに決まらないのかもしれません。「私」は、ありえたいろいろな <code>c</code> の縁の点が重なって、半径 2 の線の内に、横に長い雲として形作るもの（円の雲）で、外へ散ったものでも一点へ寄ったものでもない点によって、ギリギリ保たれます。ジュリア集合は、その軌跡を眺めるために付けた星座の名で、神・愛・美のポテンシャルは、その縁に感じられる所なのかもしれません。</p>

<p>前半で式の変数を起業家に当て、後半でその式のふるまいを神・愛・美として読み、最後に当初の直感から同じ式を読み直します。</p>
</div>
<!--UML:class 起業家の漸化式-->
<!--UML:wip プロパティ | 名の無い線 3 本-->
<!--UML:wip メソッド | メソッドが無い・確認待ち-->

<!--FIGURE:julia-potential-definition-->

<!--PART:第一部|起業家の行動は、入れ子の深さ優先探索のよう-->

## 深さ優先探索は、見つけた所から入れ子になって続く

<!--OPEN-->

<a id="jp-recurrence"></a><a id="jp-dfs"></a>起業家は、どう決めて進むのか。いちばん簡単に書くと、次のくり返しになります。pjdhiro が書いた疑似コードです。

```
# 起業家の漸化式 1：起業家の一歩
今の自分 = はじめの自分
while 続ける:
  会って変化した部分 = 人に会う(今の自分)
  今の自分 = 今の自分 ＋ 会って変化した部分
```

今の自分に、人に会って変化した部分を足したものが、次の自分になります。前の値から次の値を決めるので、漸化式の形です。

<details><summary>詳しく — 漸化式を、フィボナッチ数で一歩ずつ見る（図）</summary>

たとえば、フィボナッチ数は「前の二つを足す」と決めて、1、1 から始めます。1 + 1 = 2、1 + 2 = 3、2 + 3 = 5 と進み、出てきた値に、また同じ決まりを当てます。下の図で、一歩ずつ進めてみてください。

<figure class="glow-card reader-figure jp-fig" id="jp-rec">
<p class="jp-fig__title">漸化式：前の値に決まりを当てて、次の値を出す（フィボナッチ数）</p>
<p class="jp-fig__label">▶ で再生、「一歩進める」で一歩ずつ</p>
<canvas id="jp-rec-cv" width="900" height="240" aria-label="0 から 100 までの数直線。1、1 から始めて、前の二つを足した値へ、弧を描いて跳ぶ"></canvas>
<div class="jp-media" role="group" aria-label="再生の操作"><button type="button" id="jp-rec-reset" class="jp-media__icon" aria-label="最初から" title="最初から"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 5h2.4v14H6zM19 5v14L9 12z"/></svg></button><button type="button" id="jp-rec-play" class="jp-media__play" aria-pressed="false" aria-label="再生" title="再生・止める"><svg class="jp-media__on" viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5v14l11-7z"/></svg><svg class="jp-media__off" viewBox="0 0 24 24" aria-hidden="true"><path d="M7 5h3.6v14H7zM13.4 5H17v14h-3.6z"/></svg></button><button type="button" id="jp-rec-step" class="jp-media__word">一歩進める</button></div>
<p class="jp-fig__readout jp-fig__readout--pre" id="jp-rec-chain">a₁ = 1　→　a₂ = 1</p>
<p class="jp-fig__readout" id="jp-rec-out">図はページの中の JavaScript で描きます。</p>
<figcaption>a₁、a₂、a₃ … は、一つ目の値、二つ目の値、三つ目の値 … です。どの値も、その前の二つの値の和です。</figcaption>
</figure>

</details>

### 一歩の中身は、深さ優先探索のよう

外から見ると、人に会う、をくり返しているだけに見えます。その一歩の中身は、どうなっているのか。pjdhiro の見立ての始まりは、リアルオプションが話題になったときの、一言でした。

<strong>pjdhiro の体験：</strong>リアルオプションの視点が話題になったとき、再帰と反復の関数の違いについて、プログラムを書かない人に、思いつきで「後置再帰って書いたことあります？」と聞いたことがある。伏線を回収するように、向こう側から統合しながら戻ってくるような、と。単なる再帰ではなく。その時、「商いは、飽きない」という言葉を思い出した。それは、抱持という概念につながった。

<strong>pjdhiro の見方：</strong>再帰で書きたくなるのは、深さ優先探索のようなプロセスだからだと思う。ツリーを扱う際の反復、そこでの試行錯誤。起業家や研究者のような、愚直に飽きずにやる姿勢を言いたかったのだと思う。

深さ優先探索は、木の形をした分かれ道をたどる手順です。一つの枝を選んだら、行けるところまで深く進み、行き止まりや外れなら、一つ前の分かれ目まで戻って、まだ試していない次の枝へ進みます。

### 見つけたら、条件を変えた次の木へ

では、一本の木をたどって何かを見つけたら、そのあとはどうなるのか。

<strong>pjdhiro の見方：</strong>DFS（深さ優先探索）の先で見つけたら、そこから、条件やパラメータを変えて、次の探索が違うツリーに対して始まるんじゃないかな。DFS に DFS が入れ子になっている、ということです。DFS を一回やって人生が終わり、ではないよね。

### 商いは、飽きない：入れ子の再帰で書く

漸化式 1 の「人に会う」を、この入れ子の深さ優先探索の形に広げ、「商いは、飽きない」として、木と疑似コードに書いてみます。pjdhiro が言った後置再帰は、行けるところまで深く潜ってから、戻ってくるときに、たどった先のものをまとめる書き方です。図と疑似コードは Claude が書いたものです。

<figure class="glow-card reader-figure" id="jp-akinai" data-zoom data-zoom-title="「商いは、飽きない」を、入れ子の深さ優先探索の木で描いた図です"><svg viewBox="0 0 480 280" role="img" aria-label="「商いは、飽きない」を、入れ子の深さ優先探索の木で描いた図。左の小さな木を深く進み、外れの枝には×が付いて戻る。見つけた所の星から、条件を変えた次の木が立ち、そこでも外れと星があり、さらに次の木が立っていく" xmlns="http://www.w3.org/2000/svg" style="display:block;width:100%;height:auto"><defs><marker id="akn-b" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="#5b6476"/></marker></defs><rect x="0" y="0" width="480" height="280" rx="10" fill="#ffffff"/><text x="12" y="24" font-family="Noto Sans JP, sans-serif" font-size="13" font-weight="700" fill="#1d2433">「商いは、飽きない」を、入れ子の深さ優先探索で描く</text><g stroke-width="2.4" stroke-linecap="round"><line x1="60" y1="70" x2="30" y2="130" stroke="#24407a"/><line x1="60" y1="70" x2="90" y2="130" stroke="#24407a"/><line x1="90" y1="130" x2="75" y2="190" stroke="#24407a"/><line x1="90" y1="130" x2="105" y2="190" stroke="#24407a"/><line x1="215" y1="110" x2="190" y2="170" stroke="#c4573f"/><line x1="215" y1="110" x2="240" y2="170" stroke="#c4573f"/><line x1="240" y1="170" x2="225" y2="230" stroke="#c4573f"/><line x1="240" y1="170" x2="255" y2="230" stroke="#c4573f"/><line x1="360" y1="150" x2="340" y2="210" stroke="#9a7d0a" stroke-dasharray="3 3"/><line x1="360" y1="150" x2="380" y2="210" stroke="#9a7d0a" stroke-dasharray="3 3"/></g><g fill="none" stroke="#5b6476" stroke-width="1.3" stroke-dasharray="4 3"><path d="M115,186 Q175,186 209,120" marker-end="url(#akn-b)"/><path d="M235,226 Q300,228 353,158" marker-end="url(#akn-b)"/></g><circle cx="60" cy="70" r="5.5" fill="#24407a"/><circle cx="90" cy="130" r="4" fill="#24407a"/><circle cx="240" cy="170" r="4" fill="#c4573f"/><circle cx="215" cy="110" r="5.5" fill="#c4573f"/><circle cx="360" cy="150" r="5.5" fill="#9a7d0a"/><g stroke="#5b6476" stroke-width="2"><line x1="24" y1="124" x2="36" y2="136"/><line x1="36" y1="124" x2="24" y2="136"/><line x1="69" y1="184" x2="81" y2="196"/><line x1="81" y1="184" x2="69" y2="196"/><line x1="184" y1="164" x2="196" y2="176"/><line x1="196" y1="164" x2="184" y2="176"/><line x1="249" y1="224" x2="261" y2="236"/><line x1="261" y1="224" x2="249" y2="236"/></g><path d="M105,181 l2.9,6 6.6,1 -4.8,4.6 1.1,6.6 -5.8,-3.1 -5.8,3.1 1.1,-6.6 -4.8,-4.6 6.6,-1 z" fill="#9a7d0a"/><path d="M225,221 l2.9,6 6.6,1 -4.8,4.6 1.1,6.6 -5.8,-3.1 -5.8,3.1 1.1,-6.6 -4.8,-4.6 6.6,-1 z" fill="#9a7d0a"/><text x="60" y="56" text-anchor="middle" font-family="Noto Sans JP, sans-serif" font-size="11" fill="#24407a">試す（いまの所）</text><text x="215" y="96" text-anchor="middle" font-family="Noto Sans JP, sans-serif" font-size="11" fill="#c4573f">条件を変えた木で、試す</text><text x="360" y="136" text-anchor="middle" font-family="Noto Sans JP, sans-serif" font-size="11" fill="#9a7d0a">また次の木で、試す</text><text x="400" y="232" font-family="Noto Sans JP, sans-serif" font-size="13" fill="#9a7d0a">…</text><text x="240" y="256" text-anchor="middle" font-family="Noto Sans JP, sans-serif" font-size="10.5" fill="#5b6476">× 外れ（戻って次の枝へ。やってみたことは経験に残る）　★ 見つけた</text><text x="240" y="272" text-anchor="middle" font-family="Noto Sans JP, sans-serif" font-size="11" fill="#1d2433">外れたら次の枝へ、見つけたら次の木へ。やめずに続けるのが「飽きない」</text></svg><figcaption>「商いは、飽きない」を、入れ子の深さ優先探索の木で描いた図です。下の疑似コードで、木の根から始めた <code>試す</code> が、その木を一本たどることに当たります。外れ（×）なら戻って次の枝へ、見つけたら（★）、条件を変えた次の木で、次の <code>試す</code> が始まります。Claude が描いた図です。</figcaption></figure>

```
# 商いは、飽きない（起業家の漸化式 1 を広げた再帰）
function 試す(いまの所):
  経験 = 空
  for 次の手 in 打てる手(いまの所):
    結果 = やってみる(次の手)
    経験に足す(経験, 結果)                        # 外れも、抱えたまま
    if 外れ(結果):
      continue                                   # 戻って次の枝へ
    if 見つけた(結果):
      経験に足す(経験, 試す(条件を変えた木(結果)))  # 違う木で次の探索
      break
    経験に足す(経験, 試す(結果))                  # その枝を深く
  return まとめる(いまの所, 経験)                  # 戻りながら、伏線を回収するように
```

打てる手は、手持ちの手段から出します。やってみたことは、外れも含めて、経験として抱えておきます。外れでも、見つけたのでもなければ、出てきた結果に `試す` をもう一度当てて、その枝を深く進みます。何かを見つけたら、条件を変えた違う木で、次の `試す` が始まります。「試す」という一つの形（構造）を、くり返し当てていくので、自分を呼ぶ関数（再帰）で書きたくなります。

後置再帰なので、最後の行の `まとめる` は、先へ出した `試す` が全部戻ってきてから動きます。外れも、違う木で見つけたものも、その場では意味を決めずに抱えたまま進み、戻ってくるときに、伏線を回収するように一つにまとめます。

先へ進む途中では見えなかったつながりが、向こう側から戻ってくるときに見えてくる、という書き方です。外れたら戻って次の枝へ、見つけたら次の木へ進み、戻るたびにまとめ直す。それをやめずに続けるのが、「飽きない」です。

<details><summary>詳しく — 答えを急がずに抱えておくこと（抱持）</summary>

意味を決めずに抱えたまま進むところは、pjdhiro が後置再帰の話から思い出した「抱持」と重なって見えます。抱持は、「[欠損駆動思考](https://uminomae.github.io/project-design-theory/ks/)」の言葉で、欠けや違和感に気づいたとき、すぐに答えを出さず、問いのまま持ち続けることです。定義と、それを支えるものは、独立ページ「[抱持とは](holding.html)」にまとめています。
<!--UML:assoc 抱持 | 意味を決めずに抱えたまま進むところが重なって見える-->

</details>

起業家の行動は、この入れ子の深さ優先探索のようなものではないでしょうか。

## 補足：木で意思決定を見る、経営学のほかの見方

<!--OPEN-->

<a id="jp-others"></a>後置再帰のほかにも、経営学には、意思決定を木で描いて考える見方がいくつかあります。補足として、軽く触れておきます。下の図は、同じ形の木を、三つの位置から見たものです。

<figure class="glow-card reader-figure" id="jp-trees" data-zoom data-zoom-title="同じ形の木を、三つの位置から見た図です"><div class="jp-trees"><svg viewBox="0 0 260 270" role="img" aria-label="一つ目の木。木の全部が描かれ、先の端の八つの点がどれも見込みで比べられ、根元から一本の道が太く選ばれている" xmlns="http://www.w3.org/2000/svg"><rect x="0" y="0" width="260" height="270" rx="10" fill="#ffffff"/><text x="12" y="22" font-family="Noto Sans JP, sans-serif" font-size="13" font-weight="700" fill="#1d2433">① 木の全部を見比べる</text><text x="12" y="40" font-family="Noto Sans JP, sans-serif" font-size="10.5" fill="#5b6476">決定ツリー・リアルオプション・コーゼーション</text><g stroke="#9aa3b5" stroke-width="1.4"><line x1="130" y1="70" x2="70" y2="120"/><line x1="130" y1="70" x2="190" y2="120"/><line x1="70" y1="120" x2="40" y2="170"/><line x1="70" y1="120" x2="100" y2="170"/><line x1="190" y1="120" x2="160" y2="170"/><line x1="190" y1="120" x2="220" y2="170"/><line x1="40" y1="170" x2="25" y2="220"/><line x1="40" y1="170" x2="55" y2="220"/><line x1="100" y1="170" x2="85" y2="220"/><line x1="100" y1="170" x2="115" y2="220"/><line x1="160" y1="170" x2="145" y2="220"/><line x1="160" y1="170" x2="175" y2="220"/><line x1="220" y1="170" x2="205" y2="220"/><line x1="220" y1="170" x2="235" y2="220"/></g><g stroke="#24407a" stroke-width="3.2" stroke-linecap="round"><line x1="130" y1="70" x2="190" y2="120"/><line x1="190" y1="120" x2="160" y2="170"/><line x1="160" y1="170" x2="175" y2="220"/></g><g fill="#24407a"><circle cx="130" cy="70" r="5"/><circle cx="70" cy="120" r="4"/><circle cx="190" cy="120" r="4"/><circle cx="40" cy="170" r="4"/><circle cx="100" cy="170" r="4"/><circle cx="160" cy="170" r="4"/><circle cx="220" cy="170" r="4"/><circle cx="25" cy="220" r="4"/><circle cx="55" cy="220" r="4"/><circle cx="85" cy="220" r="4"/><circle cx="115" cy="220" r="4"/><circle cx="145" cy="220" r="4"/><circle cx="175" cy="220" r="5.5"/><circle cx="205" cy="220" r="4"/><circle cx="235" cy="220" r="4"/></g><text x="130" y="252" text-anchor="middle" font-family="Noto Sans JP, sans-serif" font-size="11" fill="#24407a">先の端を全部、見込みで比べて選ぶ</text></svg><svg viewBox="0 0 260 270" role="img" aria-label="二つ目の木。同じ形の木の中ほどに、歩いている人の点がある。点の周りの数手先だけが濃く見え、その先は薄い点線。数手先の一つの点で、十分として止まっている" xmlns="http://www.w3.org/2000/svg"><rect x="0" y="0" width="260" height="270" rx="10" fill="#ffffff"/><text x="12" y="22" font-family="Noto Sans JP, sans-serif" font-size="13" font-weight="700" fill="#1d2433">② 迷路の中から数手先を見る</text><text x="12" y="40" font-family="Noto Sans JP, sans-serif" font-size="10.5" fill="#5b6476">サイモン（満足化）</text><g stroke="#d9dde5" stroke-width="1.2" stroke-dasharray="3 3"><line x1="130" y1="70" x2="190" y2="120"/><line x1="190" y1="120" x2="160" y2="170"/><line x1="190" y1="120" x2="220" y2="170"/><line x1="40" y1="170" x2="25" y2="220"/><line x1="40" y1="170" x2="55" y2="220"/><line x1="100" y1="170" x2="85" y2="220"/><line x1="100" y1="170" x2="115" y2="220"/><line x1="160" y1="170" x2="145" y2="220"/><line x1="160" y1="170" x2="175" y2="220"/><line x1="220" y1="170" x2="205" y2="220"/><line x1="220" y1="170" x2="235" y2="220"/></g><circle cx="70" cy="120" r="58" fill="#c4573f" fill-opacity="0.06" stroke="#c4573f" stroke-width="1" stroke-dasharray="4 3"/><g stroke="#9aa3b5" stroke-width="1.4"><line x1="70" y1="120" x2="40" y2="170"/><line x1="70" y1="120" x2="100" y2="170"/></g><g stroke="#c4573f" stroke-width="3.2" stroke-linecap="round"><line x1="130" y1="70" x2="70" y2="120"/><line x1="70" y1="120" x2="100" y2="170"/></g><g fill="#d9dde5"><circle cx="190" cy="120" r="4"/><circle cx="160" cy="170" r="4"/><circle cx="220" cy="170" r="4"/><circle cx="25" cy="220" r="4"/><circle cx="55" cy="220" r="4"/><circle cx="85" cy="220" r="4"/><circle cx="115" cy="220" r="4"/><circle cx="145" cy="220" r="4"/><circle cx="175" cy="220" r="4"/><circle cx="205" cy="220" r="4"/><circle cx="235" cy="220" r="4"/></g><circle cx="130" cy="70" r="4" fill="#9aa3b5"/><circle cx="40" cy="170" r="4" fill="#24407a"/><circle cx="70" cy="120" r="6.5" fill="#c4573f"/><path d="M100,160 l2.9,6 6.6,1 -4.8,4.6 1.1,6.6 -5.8,-3.1 -5.8,3.1 1.1,-6.6 -4.8,-4.6 6.6,-1 z" fill="#9a7d0a"/><text x="112" y="186" font-family="Noto Sans JP, sans-serif" font-size="11" fill="#9a7d0a">十分</text><text x="130" y="252" text-anchor="middle" font-family="Noto Sans JP, sans-serif" font-size="11" fill="#c4573f">見える数手先で、十分な道を選んで止まる</text></svg><svg viewBox="0 0 260 270" role="img" aria-label="三つ目の絵。小さな木を深く進み、外れの枝には×が付く。見つけた所の星から、条件を変えた次の木が立ち、そこでも外れと星があり、さらに次の木が立っていく" xmlns="http://www.w3.org/2000/svg"><rect x="0" y="0" width="260" height="270" rx="10" fill="#ffffff"/><text x="12" y="22" font-family="Noto Sans JP, sans-serif" font-size="13" font-weight="700" fill="#1d2433">③ 見つけた所から次の木へ</text><text x="12" y="40" font-family="Noto Sans JP, sans-serif" font-size="10.5" fill="#5b6476">エフェクチュエーション・入れ子の深さ優先探索</text><g stroke-width="2.4" stroke-linecap="round"><line x1="50" y1="62" x2="28" y2="104" stroke="#24407a"/><line x1="50" y1="62" x2="74" y2="104" stroke="#24407a"/><line x1="142" y1="126" x2="120" y2="168" stroke="#c4573f"/><line x1="142" y1="126" x2="166" y2="168" stroke="#c4573f"/><line x1="222" y1="190" x2="204" y2="228" stroke="#9a7d0a" stroke-dasharray="3 3"/><line x1="222" y1="190" x2="242" y2="228" stroke="#9a7d0a" stroke-dasharray="3 3"/></g><g fill="none" stroke="#5b6476" stroke-width="1.2" stroke-dasharray="4 3"><path d="M80,100 Q120,96 136,120"/><path d="M172,164 Q206,160 217,184"/></g><path d="M136,120 l-6,-2 3,-5 z" fill="#5b6476"/><path d="M217,184 l-6,-2 3,-5 z" fill="#5b6476"/><circle cx="50" cy="62" r="5" fill="#24407a"/><circle cx="142" cy="126" r="5" fill="#c4573f"/><circle cx="222" cy="190" r="5" fill="#9a7d0a"/><g stroke="#5b6476" stroke-width="2"><line x1="22" y1="98" x2="34" y2="110"/><line x1="34" y1="98" x2="22" y2="110"/><line x1="114" y1="162" x2="126" y2="174"/><line x1="126" y1="162" x2="114" y2="174"/></g><path d="M74,95 l2.9,6 6.6,1 -4.8,4.6 1.1,6.6 -5.8,-3.1 -5.8,3.1 1.1,-6.6 -4.8,-4.6 6.6,-1 z" fill="#9a7d0a"/><path d="M166,159 l2.9,6 6.6,1 -4.8,4.6 1.1,6.6 -5.8,-3.1 -5.8,3.1 1.1,-6.6 -4.8,-4.6 6.6,-1 z" fill="#9a7d0a"/><text x="14" y="128" font-family="Noto Sans JP, sans-serif" font-size="10.5" fill="#5b6476">外れ・戻る</text><text x="88" y="90" font-family="Noto Sans JP, sans-serif" font-size="10.5" fill="#5b6476">次の木</text><text x="180" y="156" font-family="Noto Sans JP, sans-serif" font-size="10.5" fill="#5b6476">次の木</text><text x="130" y="252" text-anchor="middle" font-family="Noto Sans JP, sans-serif" font-size="11" fill="#9a7d0a">見つけた所から、条件を変えた木が立つ</text></svg></div><figcaption>同じ形の木を、三つの位置から見た図です。①は、先に木の全部を描いて、先の端を全部見込みで比べ、一本を選びます（太線）。②は、木の中を歩く人（赤い点）から見ます。見えるのは数手先まで（丸の中）で、十分な道が見つかれば、そこで止まります。③は、深く進み、外れなら戻り（×）、何かを見つけたら（星）、そこから条件を変えた次の木で、また探します。木ははじめから一本あるのでなく、進むうちに立っていきます。論の中身から Claude が描いた図で、どの論の図の写しでもありません。</figcaption></figure>

①は、未来を予測できるものとして先に木を全部描き、先の端を見比べて一本を選ぶ見方です（決定ツリー・リアルオプション・コーゼーション）。②と③は、木の中を歩きながら進む見方です（サイモンの迷路・エフェクチュエーション）。どの論をどの位置に置くかは、このページが割り当てたものです。

pjdhiro は、こう見ています。

<strong>pjdhiro の見方：</strong>起業家の探索的なエフェクチュエーションのようなことも、ツリー構造に見える。DFS（深さ優先探索）のように目的を変えながら、人に会って気づいたり約束したりする、という構造は変わらない。サラスバシーの言うことも、入れ子の DFS として、ツリーで表せそう。みんな、ツリーをどの位置からどう見ているかの違いで、群盲象を評すように見える。

<strong>pjdhiro の見方：</strong>探索をどうやるのか。未来の側が予測できるものとして、全探索するのか。未来は作られるかのように、入れ子の DFS で進むのか。サイモンの迷路も含めて、各論はこれでまとめて書けると思う。

<details><summary>詳しく — 未来を予測できるなら、木の全部を探して選ぶ（決定ツリー・リアルオプション・コーゼーション）</summary>

<a id="jp-full"></a>図の①は、未来を見込めるものとして、先に木を描く見方です。

決定ツリーは、決めることを木の形に描き、分かれ道ごとに選べる道を並べて、それぞれの先を見込みます。先の端まで全部を見込みで比べ、自分が選ぶ分かれ目ごとに、どの道を取るかを決めるので、木の全部を探す進み方（全探索）です。意思決定はこう進むものだ、と見られることがあり、それが正しい進め方だと受け取っている人も、少なくないのではないでしょうか。

経営学のリアルオプションも、同じ木の上で、先で続ける・やめる・広げる、を選べる権利の値打ちを見積もります。サラスバシーのいうコーゼーションは、作りたい結果を先に決め、そこへ至る手段を、見込みの利益で選び比べる進み方です。サラスバシーは、コーゼーションの土台の考え方を、未来を予測できる限り、未来をコントロールできる、とまとめています（2001）。どれも、未来の側を見込めるものとして扱う所が、共通しています。このページでは、それを木の形で①に置きます。

<details id="jp-tree"><summary>詳しく — 決定ツリーと、リアルオプション（図）</summary>

決定ツリーは、決めることを木の形に描いて、選ぶ道を見積もるやり方です。四角は自分が選ぶ点、丸は運で分かれる点です。丸の先には、起こりうることと、その確率を書きます。木の先の端に見込みの値を置き、後ろから、丸では確率で重みをつけて足し、四角では大きいほうを取って、根元まで畳みます。

<figure class="glow-card reader-figure" data-zoom data-zoom-title="決定ツリーの例"><div style="overflow-x:auto"><svg style="display:block;min-width:560px" viewBox="0 0 600 268" role="img" aria-label="決定ツリーの例。四角の「決める」点から、投資する（100 を払う）と投資しないの二本が出る。投資するの先は丸の「運」の点で、確率 0.5 で 180、確率 0.5 で 60 になる。後ろから見込みの値を畳むと 0.5×180＋0.5×60−100＝20 で、投資しない（0）より大きいので投資するを選ぶ" xmlns="http://www.w3.org/2000/svg"><rect x="0" y="0" width="600" height="268" rx="10" fill="#ffffff"/><line x1="48" y1="130" x2="240" y2="70" stroke="#5b6476" stroke-width="1.5"/><line x1="48" y1="130" x2="240" y2="215" stroke="#5b6476" stroke-width="1.5"/><line x1="258" y1="70" x2="430" y2="36" stroke="#5b6476" stroke-width="1.5"/><line x1="258" y1="70" x2="430" y2="108" stroke="#5b6476" stroke-width="1.5"/><rect x="31" y="121" width="18" height="18" fill="#ffffff" stroke="#24407a" stroke-width="2"/><circle cx="249" cy="70" r="9" fill="#ffffff" stroke="#c4573f" stroke-width="2"/><text x="30" y="160" font-family="Noto Sans JP, sans-serif" font-size="12" fill="#24407a" text-anchor="start">決める</text><text x="232" y="98" font-family="Noto Sans JP, sans-serif" font-size="12" fill="#c4573f" text-anchor="start">運</text><text x="66" y="72" font-family="Noto Sans JP, sans-serif" font-size="13" fill="#1d2433" text-anchor="start">投資する（−100）</text><text x="120" y="196" font-family="Noto Sans JP, sans-serif" font-size="13" fill="#1d2433" text-anchor="start">投資しない</text><text x="282" y="40" font-family="Noto Sans JP, sans-serif" font-size="12" fill="#5b6476" text-anchor="start">うまくいく 0.5</text><text x="266" y="124" font-family="Noto Sans JP, sans-serif" font-size="12" fill="#5b6476" text-anchor="start">うまくいかない 0.5</text><text x="440" y="40" font-family="Noto Sans JP, sans-serif" font-size="14" fill="#1d2433" text-anchor="start" font-weight="700">180</text><text x="440" y="112" font-family="Noto Sans JP, sans-serif" font-size="14" fill="#1d2433" text-anchor="start" font-weight="700">60</text><text x="250" y="219" font-family="Noto Sans JP, sans-serif" font-size="14" fill="#1d2433" text-anchor="start" font-weight="700">0</text><text x="20" y="250" font-family="Noto Sans JP, sans-serif" font-size="12" fill="#24407a" text-anchor="start">後ろから畳む：0.5 × 180 ＋ 0.5 × 60 − 100 ＝ 20。0 より大きいので「投資する」を選ぶ</text></svg></div><figcaption>決定ツリーの例。数は説明のための例で、時間の割引は省いています（計算は Claude）。</figcaption></figure>

リアルオプションは、同じ木を、先で選べる権利の側から見ます。今すぐ決めずに待てば、運の丸が先に開き、結果を見てから四角で選べます。良いときだけ投資できるので、悪いほうの損を避けられます。この「先で選べること」の値打ちを、金融のコール・オプション（決めた値段で、あとから買える権利）になぞらえて見積もるのが、リアルオプションの考え方です。

<figure class="glow-card reader-figure" data-zoom data-zoom-title="上と同じ投資を、一年待ってから決める例"><div style="overflow-x:auto"><svg style="display:block;min-width:660px" viewBox="0 0 700 280" role="img" aria-label="リアルオプションの例。同じ投資を、一年待って結果が分かってから決める。待ったあとの運の点で、良い（確率 0.5）なら投資して 80、悪い（確率 0.5）ならやめて 0。良いときだけ投資するので、見込みは 0.5×80＋0.5×0＝40。今すぐ投資する 20 との差 20 が、待つ権利の値打ち" xmlns="http://www.w3.org/2000/svg"><rect x="0" y="0" width="700" height="280" rx="10" fill="#ffffff"/><rect x="31" y="121" width="18" height="18" fill="#ffffff" stroke="#24407a" stroke-width="2"/><line x1="48" y1="130" x2="180" y2="130" stroke="#5b6476" stroke-width="1.5"/><circle cx="189" cy="130" r="9" fill="#ffffff" stroke="#c4573f" stroke-width="2"/><line x1="198" y1="130" x2="300" y2="64" stroke="#5b6476" stroke-width="1.5"/><line x1="198" y1="130" x2="300" y2="196" stroke="#5b6476" stroke-width="1.5"/><rect x="300" y="55" width="18" height="18" fill="#ffffff" stroke="#24407a" stroke-width="2"/><rect x="300" y="187" width="18" height="18" fill="#ffffff" stroke="#24407a" stroke-width="2"/><line x1="318" y1="64" x2="430" y2="36" stroke="#5b6476" stroke-width="1.5"/><line x1="318" y1="64" x2="430" y2="92" stroke="#5b6476" stroke-width="1.5"/><line x1="318" y1="196" x2="430" y2="168" stroke="#5b6476" stroke-width="1.5"/><line x1="318" y1="196" x2="430" y2="224" stroke="#5b6476" stroke-width="1.5"/><text x="60" y="120" font-family="Noto Sans JP, sans-serif" font-size="13" fill="#1d2433" text-anchor="start">一年待つ</text><text x="172" y="158" font-family="Noto Sans JP, sans-serif" font-size="12" fill="#c4573f" text-anchor="start">運</text><text x="205" y="86" font-family="Noto Sans JP, sans-serif" font-size="12" fill="#5b6476" text-anchor="start">良い 0.5</text><text x="205" y="190" font-family="Noto Sans JP, sans-serif" font-size="12" fill="#5b6476" text-anchor="start">悪い 0.5</text><text x="440" y="40" font-family="Noto Sans JP, sans-serif" font-size="13" fill="#1d2433" text-anchor="start" font-weight="700">投資する 180 − 100 ＝ 80</text><text x="440" y="96" font-family="Noto Sans JP, sans-serif" font-size="13" fill="#1d2433" text-anchor="start">やめる 0</text><text x="440" y="172" font-family="Noto Sans JP, sans-serif" font-size="13" fill="#1d2433" text-anchor="start">投資する 60 − 100 ＝ −40</text><text x="440" y="228" font-family="Noto Sans JP, sans-serif" font-size="13" fill="#1d2433" text-anchor="start" font-weight="700">やめる 0</text><text x="20" y="262" font-family="Noto Sans JP, sans-serif" font-size="12" fill="#24407a" text-anchor="start">良いときだけ投資する：0.5 × 80 ＋ 0.5 × 0 ＝ 40。今すぐ投資する（20）との差 20 が、待つ権利の値打ち</text></svg></div><figcaption>上と同じ投資を、一年待ってから決める例。待つ権利の値打ちは 20 になります。数は説明のための例です（計算は Claude）。</figcaption></figure>

どちらも、先に木を描き、見込みで選ぶ、という形は同じです。二つの例で違うのは、投資を一年待ち、結果を見てから選べるかどうかです。先で選ぶ四角は、決定ツリーの中にも置けます。

図の例と、この畳みの決定ツリーとリアルオプションの手順の説明は、このページを書いた LLM（Claude）の学習時の知識から書いたもので、原典とは照らしていません。リアルオプションとコーゼーションについてサラスバシーらが書いたことは、すぐ下の畳み「先行研究 — リアルオプションと、コーゼーション」で原典と照らしています。

</details>

<details><summary>先行研究 — リアルオプションと、コーゼーション</summary>

サラスバシーは、2001 年の論文の表で、コーゼーションとエフェクチュエーションを並べました。コーゼーションは、結果が先に与えられ、その結果を作る手段を、見込みの利益で選び比べます。土台の考え方は、未来を予測できる限り、未来をコントロールできる、です。表は、コーゼーションを、予測できる面に目を向けるもの、エフェクチュエーションを、予測できない未来の、自分たちで左右できる面に目を向けるもの、と書き分けています。

リアルオプションについて、サラスバシーとデューは、新しい市場に入ることを、その市場に関わるオプションを買うことと見る論（ミラーとフォルタ、2002）を、ありうる市場の中を探して選ぶ見方の一つとして挙げています（2005）。サラスバシーは 2001 年の論文の推測の一つで、起業家（エフェクチュエーションで進む人）は、お金の判断では、従来の意思決定者に比べ、長期の計画や正味現在価値の分析を使うことが少なく、使うとしても、リアルオプションの形式ばらない形くらいだろう、と書きました。

<p><b>原文</b></p>

- サラスバシー p.251（表 1・Underlying logic）：コーゼーション "To the extent we can predict future, we can control it"／エフェクチュエーション "To the extent we can control future, we do not need to predict it"
- サラスバシー p.251（表 1・Nature of unknowns）：コーゼーション "Focus on the predictable aspects of an uncertain future"／エフェクチュエーション "Focus on the controllable aspects of an unpredictable future"
- サラスバシー p.251（表 1・Decision-making selection criteria）："Help choose between means to achieve the given effect"／"Selection criteria based on expected return"
- サラスバシーとデュー p.537："Miller and Folta (2002) take a similar view in 'Option value and entry timing' where they describe a firm's decision to enter a new product or geographic market in terms of purchasing an option on being involved in the market."
- サラスバシー p.261："In financial decisions, in contrast to traditional decision makers, effectuators are less likely to use long-term planning or net present value (NPV) analyses; instead, they are likely to be focused on the short term and, at most, to use informal versions of real options."

訳は Claude。

出典：Sarasvathy (2001) "Causation and Effectuation", *Academy of Management Review* 26(2):243–263（本文照合済。[effectuation.org が置いた誌面の写し](https://effectuation.org/hubfs/Journal%20Articles/2016/06/amr01-inevitability-to-contingency-1.pdf)。pp.251・261）／Sarasvathy & Dew (2005) "New market creation through transformation", *Journal of Evolutionary Economics* 15(5):533–565（本文照合済。[米海軍大学院の機関リポジトリの写し](https://hdl.handle.net/10945/41240)。p.537）

</details>

</details>

<details><summary>詳しく — 未来が作られるなら、木の中を歩いて進む（サイモンの迷路・エフェクチュエーション）</summary>

<a id="jp-effectuation"></a>図の②と③は、木の中を歩く位置からの見方です。

サイモンは、1956 年の論文で、生き物の生きる場を、迷路のような分かれ道の系として描きました。生き物は数手先までしか見えず、いちばん良い道を探しきるのでなく、十分に満たす道を選ぶ（満足化）、としました。木の中にいると、木の全部は見えません。

サラスバシーは、起業家の意思決定を調べ、コーゼーションと並べてエフェクチュエーションを書きました（2001）。手持ちの手段を先に置き、その手段で作れる結果のほうを選ぶ進み方です。失ってもよい分を先に決め、限られた手段でできるだけ多くを試し、その途中で起きた思いがけない出来事を生かして、目的のほうを作り直すこともあります。土台の考え方は、未来をコントロールできる限り、未来を予測する必要はない、と書かれています。予測できない未来を、自分たちで形づくっていく見方です。

<details><summary>先行研究 — サイモンの迷路と、エフェクチュエーションの例</summary>

サイモンは、分かれ目の一つ一つを選ぶ点とし、枝を一つ選んで次の分かれ目まで進むことを「一手」と呼びます。生き物は数手先まで見え、その中に食べ物があれば、そこへ行く道を選べます。論文の結びでは、生き物は「最適」な道を見つける感覚も知恵も持たないので、すべての必要をある水準で満たす、満足化の道をたどるしくみを考えた、とまとめます。

サラスバシーの例では、カレーの店を開こうとした人が、まず昼の配達を数週間やってみて、喜ばれているのが料理より本人の人柄や話だと分かれば、店でなく、本を書き、話をする方へ進むかもしれません。失敗を避けるより、失敗を扱っていく、という見方です。

<p><b>原文</b></p>

- サイモン（節 Perceptual Powers, Storage Capacity, and Survival）："It is convenient to describe the organism's life space not as a continuous surface, but as a branching system of paths, like a maze, each branch point representing a choice point."
- サイモン（結び）："we are concerned only with finding a choice mechanism that will lead it to pursue a 'satisficing' path"
- サラスバシー p.245（定義）："Causation processes take a particular effect as given and focus on selecting between means to create that effect. Effectuation processes take a set of means as given and focus on selecting between possible effects that can be created with that set of means."
- サラスバシー p.252（許容できる損失）："Effectuation predetermines how much loss is affordable and focuses on experimenting with as many strategies as possible with the given limited means."
- サラスバシー p.247（カレーの店の例）："after a few weeks of trying to build the lunch business, she might discover that the people who said they enjoyed her food did not really enjoy it"
- サラスバシー p.259（失敗）："The normative aspects of effectuation ... would have to do with the 'management' of failures rather than with their avoidance."
- サラスバシーとデュー p.538："the transformation of current realities into new possibilities rather than search (however bounded or unbounded) and selection within exotic regions of the unknown."

訳は Claude。木や深さ優先探索のたとえは pjdhiro のもので、2001 年の論文の図は、手持ちの手段から、作れる結果の一つ一つへ、扇のように矢印が広がる形です（p.253）。

出典：Simon (1956) "Rational choice and the structure of the environment", *Psychological Review* 63(2):129–138（本文照合済。[SAGE が公開している再録の PDF](https://uk.sagepub.com/sites/default/files/upm-binaries/25239_Chater~Vol_1~Ch_03.pdf)。頁は再録のもので、節の名で示した）／Sarasvathy (2001) "Causation and Effectuation", *Academy of Management Review* 26(2):243–263（本文照合済。[effectuation.org が置いた誌面の写し](https://effectuation.org/hubfs/Journal%20Articles/2016/06/amr01-inevitability-to-contingency-1.pdf)。pp.245・247・252・253・259）／Sarasvathy & Dew (2005) "New market creation through transformation", *Journal of Evolutionary Economics* 15(5):533–565（本文照合済。[米海軍大学院の機関リポジトリの写し](https://hdl.handle.net/10945/41240)。p.538。手段から人と関わり約束を重ねていく環の図は p.543）

</details>

</details>

<details><summary>詳しく — ②と③は、木を最後まで探しきらない所が重なる</summary>

<strong>pjdhiro の見方：</strong>サイモンの迷路を途中で止めるネズミも、エフェクチュエーションの分岐や決定がそこそこの段階で切り替わるのも、DFS の先で DFS が始まるのも、どれも同じものを指していると思う。

サイモンの生き物は、十分に満たす道が見つかれば、そこで探すのをやめます。エフェクチュエーションで進む人は、失ってもよい分の中で試し、途中の出来事に応じて、目的のほうを作り直すことがあります。入れ子の深さ優先探索は、見つけた所で、条件を変えた次の木へ移ります。三つは、一本の木を最後まで探しきらない所が、重なって見えます。

</details>

<details><summary>詳しく — 探して選ぶより、変えていく（サラスバシーとデュー）</summary>

サラスバシーとデューは、のちに、新しい市場は、ありうる市場の全体を探して選ぶこと（探索と選択）より、手元の現実を変えていくこと（変換）で生まれる、と見ました（2005）。見つけたものから次の木が立つ、という絵は、この変換の見方とも重なって見えます。Love駆動開発でも、pjdhiro は、ほどける・離れる・戻ることを開発に入れ、そのイメージを深さ優先探索で言っています（「[Love駆動開発：開発という語を、この論につなぐ](ldd-development.html#ldd-development-when)」）。
</details>

この三つの木を、過去・今・未来の時間の向きで並べ直すと何が見えるかは、[時間とは：時間の向き - 僕の前に道はない](no-road-ahead.html#nr-search)で見ています。

<!--TURN-->起業家の行動を、入れ子の深さ優先探索のように見ました。次は、その一歩をくり返す形を、式に当てます。<!--/TURN-->

<!--PART:第二部|それは、ジュリア集合の漸化式のようだ-->

## 起業家の漸化式 2：ジュリア集合の漸化式の形

<!--OPEN-->

<a id="jp-rec-def"></a>第一部の起業家の漸化式 1 は、一歩の結果が、次の一歩の出発になるくり返しでした。その一歩のくり返しについて、pjdhiro はこう見ました。

<strong>pjdhiro の見方：</strong>一歩のくり返しに、Love という重力のような c を加えて、非二元を考慮すると、ジュリア集合の漸化式に似ていた。

漸化式 1 の足し算の前に、今の自分を今の自分で掛ける一手を入れ、足すものを、一歩ごとに同じだけ引き寄せるもの（Love と呼びたいもの）に替えてみます。これを起業家の漸化式 2 とします。

```
# 起業家の漸化式 2：自己と自己の掛け算
今の自分 = はじめの自分
while 続ける:
  今の自分 = 今の自分 × 今の自分 ＋ 引き寄せ
```

記号で書くと、カードの式 `z → z² + c` になります。いまの値 `z` を二乗して `c` を足したものが、次の値になります。出てきた値に、また同じことをします。計算機で書くと、次のくり返しです。

```
# z → z² + c を前へ
z = 0
while 決めた歩数まで:
  z = z*z + c
```

<details><summary>詳しく — カードの「非二元」は、式のどこに当たるか</summary>

非二元は、ここでは、二つが見分けられるのに、切り離せないことを言います。カードの「非二元を考慮すると」は、pjdhiro の読みでは、式の二か所に当たります。一つは `z` で、平面の上の一点で表す数は、横と縦の二つの成分を一つの数に持ちます（次の章）。もう一つは、一歩を逆に戻すときで、平方根が二つあるので、一つの点が、0 の周りに半回転した二つの写しに分かれます。pjdhiro は、それを ☯ のように見ています（第三部「[ジュリア集合を、逆にたどる](#jp-back)」）。

</details>

式の所は、`z`・`z²`・`c` の三つです。続く章で、一つずつ、起業家の何に当たるかを見ていきます。

## z は、起業家の脳内の自己

<!--OPEN-->

<a id="jp-z"></a><b>仮説：`z` は、起業家の脳内の自己。</b>気づくことも、決めることも、その自己の働きに入ります。

`z` が起業家の何に当たるかは、いくつもの置き方を行き来しました。行き着いたのは、二乗の所から決めることでした。次の章で、`z²` を、起業家の中で起きる自己と自己の掛け算と読みます。自己と自己を掛けるには、掛け合わさる自己が、起業家の中に要ります。だから `z` を、起業家の脳内の自己と置きます。自己が一つでないなら、`z` は、脳内のいくつもの自己が重なったものです。

式の `z` は、平面の上の一点で表す数（複素数）で、横の向き（実軸）と縦の向き（虚軸）の二つの成分を持ちます。このページは、横の向きに認知できるもの、縦の向きに認知し得ないものを当てます。脳内の自己にも、本人が気づいている面と、気づいていない面があるのかもしれません。

<details><summary>詳しく — z は何か、を考えた軌跡</summary>

はじめは、`z` を起業家の思考・心理・行動と置いていました。気づくことも、決めることも入る言い方です。人そのものを指す名でなく、働きの側で置いたのは、思想や DNA のような、よく使われる呼び名について、pjdhiro が次のように見ていたからです。

<strong>pjdhiro の見方：</strong>思想や DNA というものは、何でもいいけど、実軸、認知できるものだけを切り取った概念じゃないか？ 波間の渦のように、渦以外の波の存在が抜けているのではないか？ というのが、認知し得ない面。

「波間の渦」の渦と波は、「[創造の探索](../cs/)」が創造の五つの段（場・波・縁・渦・束）に置く語です。

そう置いたあと、二乗の所で、pjdhiro はこう問いました。

<strong>pjdhiro の問い：</strong>z の二乗に当てはまる、現実世界の起業家の行動が見つかるといいんだよね。心理面でも良いので。

`z²` に当てはまるものを探して、いくつかの読みを行き来しました。脳の中にいくつもの自己が重なっているのか。ユングの言う自我とシャドーのように、気づいている側と気づいていない側が、一緒に一歩を作っているのか。野中郁次郎が組織に見た知のらせんが、一人の中でも起きるのか（どれも、次の章の終わりの畳みにあります）。行き来した末に、脳の中に自己が複数いるのかもしれない、という仮説を置き、`z` を、起業家の脳内の自己と置き直しました。

</details>

<details><summary>詳しく — 平面の上の数（複素数）とは（図）</summary>

`z` は、ふつうの数ではなく、平面の上の一点で表す数（複素数）です。ふつうの数は、一本の数直線の上に並びます。複素数は、横の向き（実軸）に加えて、縦の向き（虚軸）にも広がります。横に `x`、縦に `y` 進んだ点を `x + yi` と書きます。`i` は、二乗すると −1 になる数で、縦の向きの 1 目盛りを表します。

<figure class="glow-card reader-figure jp-fig" id="jp-cplx">
<p class="jp-fig__title">複素数：平面の一点が、横と縦の二つの成分を一度に持つ</p>
<div class="jp-fig__grid jp-fig__grid--one"><div class="jp-fig__panel"><p class="jp-fig__label">図をクリックすると、その点が z になる</p><canvas id="jp-cplx-cv" width="480" height="480" aria-label="横の軸（実軸）と縦の軸（虚軸）の平面。クリックした点 z から、横の成分と縦の成分の線が引かれる"></canvas></div></div>
<p class="jp-fig__readout" id="jp-cplx-out">図はページの中の JavaScript で描きます。</p>
<figcaption>金色の線が横の成分（実軸の向き）、赤の線が縦の成分（虚軸の向き）です。一つの点が、二つの成分を一度に持ちます。</figcaption>
</figure>

</details>

pjdhiro は、初めの値は、起業家ごと、状況ごと、時代ごとにばらばらだと見ています。このページの図は、0 から始めた一例です。

## z の二乗は、脳内の自己と自己の掛け算

<!--OPEN-->

<a id="jp-square"></a><b>仮説：`z²` は、起業家の脳内で起きる、自己と自己の掛け算。</b>

足場は、自己に関わる脳の処理には一つの中核が無い、とする神経科学のプレプリントです（畳み「先行研究 — 自己は、いくつもの重なりか」）。それを読んで、pjdhiro は、二乗をこう見ました。

<strong>pjdhiro の見方：</strong>自己は単一では無い。とするなら、二乗するように、自己と自己が創造的に協働するイメージです。

もしも自己が一つでないなら、二つの自己が掛け合わさる分は、どちらか一つの自己からは出てきません。自己と自己が協働して、一つでは出ないものを次の一歩に生む、と読めます。

式では、`z` を二つの自己の重なり `a + b` と書くと、`(a + b)² = a² + 2ab + b²` の `2ab` が、その掛け合わさる分に当たります（章の終わりの畳み「探った読み：ユングの自我とシャドー」の中の「[自己と自己の掛け算を、式に当てると](#jp-self-calc)」）。

その置き方から、pjdhiro は、こうも見ています。

<strong>pjdhiro の見方：</strong>脳内の自己と自己の掛け合わせなら、脳内の自己”達”が可能性だよね。

<details><summary>詳しく — 二乗は、自分で自分を回すことでもある</summary>

式の上では、`z` に `z` を掛けると、`z` は自分の角度だけ回り、自分の大きさの分だけ伸び縮みします（図は「[二乗を手で動かす](#jp-sq)」）。pjdhiro は、それを、自分で自分を回すように進むこととしても見ています。

<strong>pjdhiro の見方：</strong>自分自身と自分自身を回転させるように進む、という視点はどうだろうか？

その回転は、周りからはどう見えるのか。

<strong>pjdhiro の見方：</strong>起業家自身を回転させる、とは、周囲から見ると、「人に会って決める」を繰り返す、のようなシンプルな繰り返しに見える。でもそれは、認知できるものとしてそうで、実際は認知し得ないものも含まれるし、その存在は言語化できずに、認知されるものだけが切り取られる。

</details>

<details class="acc" id="jp-about-nonaka" data-peek data-peek-dock="野中の知識創造とは" hidden><summary>詳しく — 野中郁次郎の知識創造とは</summary>

経営学者の野中郁次郎は、組織が新しい知識を生む過程を論じました。竹内弘高との共著 *The Knowledge-Creating Company*（1995。邦訳『知識創造企業』1996）で広く知られる論です。野中は、ポランニーの分け方を受けて、知識を、決まった言葉で人に渡せる形式知と、その人に根を持ち言葉にしにくい暗黙知に分け、新しい知識は、二つのあいだで一方が他方に変わり続けることから生まれる、とします（1994）。変わり方は、共同化（暗黙知から暗黙知へ）・表出化（暗黙知から形式知へ）・連結化（形式知から形式知へ）・内面化（形式知から暗黙知へ）の四つで、頭文字を取って SECI と呼ばれます。四つを回ると、元の所に戻る円でなくらせんになり、個人から集団、組織へと上るほど大きくなる、と野中らは書きます（2000）。

野中は、一人の中での二つの知のやりとりにも触れています。個人の知識は、経験の知と合理の知のやりとりで広がる（1994）、内面化は個人の心理の過程だ（2009）、と書きます。一人の内面でもらせんがくり返す、というのは、こうした野中の論の材料から組み立てた、このページの読みです。

出典：Nonaka (1994) "[A Dynamic Theory of Organizational Knowledge Creation](https://doi.org/10.1287/orsc.5.1.14)", *Organization Science* 5(1):14–37（本文照合済。[ケンタッキー大学の授業の頁に置かれた誌面の写し（Wayback）](https://web.archive.org/web/20261009125025/https://www.uky.edu/~gmswan3/EDC608/Nonaka_1994.pdf)。pp.16・20・22）／Nonaka, Toyama & Konno (2000) "[SECI, Ba and Leadership: a Unified Model of Dynamic Knowledge Creation](https://doi.org/10.1016/S0024-6301(99)00115-6)", *Long Range Planning* 33(1):5–34（本文照合済。[ノルウェー技術博物館の研究計画のサイトに置かれた誌面の写し](https://tingene.tekniskmuseum.no/images/PDF/Litteratur_MK/SECI_Ba_and_Leadership_a_Unified_Model.pdf)。pp.7・9・10・12・14・15・19）／Nonaka & Toyama (2003) "[The knowledge-creating theory revisited: knowledge creation as a synthesizing process](https://doi.org/10.1057/palgrave.kmrp.8500001)", *Knowledge Management Research & Practice* 1(1):2–10（本文照合済。[ウィーン経済大学の教員の頁に置かれた誌面の写し（Wayback）](https://web.archive.org/web/20130512161449/http://www.ai.wu.ac.at:80/~kaiser/birgit/Nonaka-Papers/The-knowledge-creation-theory-revisited-2003.pdf)。p.4）／Nonaka & von Krogh (2009) "[Tacit Knowledge and Knowledge Conversion: Controversy and Advancement in Organizational Knowledge Creation Theory](https://doi.org/10.1287/orsc.1080.0412)", *Organization Science* 20(3):635–652（本文照合済。[ウィーン経済大学の教員の頁に置かれた誌面の写し（Wayback）](https://web.archive.org/web/20120712130320/http://www.ai.wu.ac.at/~kaiser/birgit/Nonaka-Papers/tacit-knowledge-and-knowledge-conversion-2009.pdf)。p.643）／Nonaka & Takeuchi (2021) "[Humanizing strategy](https://doi.org/10.1016/j.lrp.2021.102070)", *Long Range Planning* 54(4):102070（本文照合済。[PubMed Central の全文](https://pmc.ncbi.nlm.nih.gov/articles/PMC9753931/)。節 From knowledge to wisdom）

</details>

<details><summary>先行研究 — 自己は、いくつもの重なりか</summary>

- スキッパーら（2026・査読前のプレプリント）：自己の処理を調べた 912 本の脳画像の論文を集め直すと、10 の形に分けた脳の地図のすべてに共通する場所は無く、自己に関わる処理には共通の中核が無く、散らばった脳の系がその時々に組む連合だった。「自己」は、系が一緒に働く組み合わせに付けた名だ、とする（[bioRxiv の全文](https://www.biorxiv.org/content/10.64898/2026.11.12.766263v1.full)）
- ギャラガー（2013）：自己は、体・感情・人とのあいだ・語り・置かれた状況などの側面が型に組まれたもので、側面どうしの動的な相互作用から現れる（[論文](https://www.frontiersin.org/articles/10.3389/fnhum.2013.00443/full)）
- ギャラガーとデイリー（2018）：側面は足し算の一覧でなく、一つの側面に手を入れると、ほかの側面にも及び、ある閾値を超えると、ほかの側面も変わる（[論文](https://www.frontiersin.org/articles/10.3389/fpsyg.2018.00664/full)）
- ハーマンスら（2017）：自己は、多くの「私」の位置がやりとりし、張り合う場で、そこから前には無かった位置や連合が生まれうる（[論文](https://link.springer.com/article/10.1007/s12124-016-9370-6)）

自己を複数の重なりと見る所と、重なりどうしが互いに変え合い、新しいものを生む所を借ります。それを起業家の一歩に当て、二乗の掛け合わせの項に見るのは、このページの仮説です。どれも本文で照らしました。訳は Claude。

</details>

<details><summary>詳しく — 探った読み：ユングの自我とシャドー</summary>

<a id="jp-shadow"></a>自我とシャドーの読みについて、pjdhiro は、今の仮の視点をこう言っています。

<strong>pjdhiro の見方：</strong>ユングのシャドーに気づいていないとします。z は客観的な自分です。中身は、自我とシャドーがいるとします。それには気づいていません。そういう視点で今考えていました。一つは、回転が自己認識とは違う。思いもよらない方向に進んでいく。もう一つは、2ab として新たな自分に気づいていく。分離と包摂で。自己刷新に気づくのは、これかもしれない。z の二乗は、a の二乗と b の二乗と 2ab の分だけの差が出る。そういうものを振り返って自己分析して、成長に気づくのでは？という意味です。私の今の仮の視点です。

自己認識が自我の側だけを見ているなら、実際の一歩は、見込みとずれていきます。そのずれを振り返ると、気づいていなかった自分が見えてくる、という読みです（式に当てた計算は、下の畳み）。

ユングのシャドーの語そのものは、概念ページ「[シャドーとは](shadow.html)」にまとめています。

<details id="jp-self-calc" data-peek><summary>詳しく — 自己と自己の掛け算を、式に当てると</summary>

二乗を自己と自己の掛け合わせと読むなら、`z` を二つの自己が重なったものと見て、`z = a + b` と書くと、二乗は `z² = a² + b² + 2ab` になります。`a²` と `b²` は、それぞれが自分を回す分です。`2ab` は、二つが互いに掛け合わさる分で、どちらか一つだけからは出てきません。

気づいていない自分（シャドー）の側から見る視点も、式に当ててみます（当てはめは Claude の読みで、仮のものです）。`z = a + b` の `a` を自我（本人が自分と思っている側）、`b` をシャドー（本人が気づいていない側）と置きます。自己認識が `a` だけを見ているなら、次の一歩の見込みは `a²` で、実際の一歩 `z² = a² + b² + 2ab` とは `b² + 2ab` だけ違います。向きで見ると、二乗は角度を二倍にするので、`a` と `a + b` の向きの小さなずれも、一回ごとに二倍になります（[二乗を手で動かす](#jp-sq)の図で、角度を少しずらして確かめられます）。くり返すうちに、思いもよらない方向へ進んでいくのかもしれません。

`2ab` は、ここでは自我とシャドーが掛け合わさる項です。一歩を終えてから見込みとの差を振り返ると、気づいていなかった `b` が、自我と掛け合わさった形で見えてくるのかもしれません。pjdhiro の言う、振り返って自己分析して成長に気づくことは、この差を見ることに当てられそうです。

</details>

</details>

<details><summary>詳しく — 探った読み：野中郁次郎のらせんは、一人の中でも起きるか</summary>

野中郁次郎は、組織の中で、言葉にならない知と言葉にした知が入れ替わりながららせんを描く、と見ました（畳み「[野中郁次郎の知識創造とは](#jp-about-nonaka)」）。それについて、pjdhiro はこう見ています。

<strong>pjdhiro の見方：</strong>あれは組織だけど、起業家一人の内面でも起きるのかもしれない。フラクタルに。

</details>

## c は、一歩ごとに同じだけ引き寄せる

<!--OPEN-->

<a id="jp-drift"></a>冒頭の見立ての「Love と呼びたいものは、重力のようにドリフトする」は、式では `c` に当たります。ドリフトは、流れに押されて、少しずつ漂うようにずれていくことです。

<b>仮説：`c` は、Love と呼びたいものの重力。</b>一歩ごとに、同じ向きへ同じだけ引き寄せます。一定なのは、この一歩ごとに同じだけ足す働き方です。`c` の値そのものは一つに決まらない、と置いています。`c` の地図（マンデルブロ集合）の全体が、Love と呼びたいものの取りうる値の場です（第五部の章「[円の雲の「私」は、起業家に限らないのかもしれない](#jp-general)」）。

「[Love駆動開発と呼びたいもの](love-driven-dev.html)」は、人やプロジェクトを動かしているもの（駆動源）を、[Love と呼びたいもの](ldd-love.html)と置く読み物です。pjdhiro は、その Love と呼びたいものを、漸化式の `c` に置きました。

第一部の木で言えば、人に会い、気づき、約束する一歩ごとに、毎回同じだけ加わるものです。土台には、Love と重力の構造の似かたを問う見方があります（読み物「[愛は、重力に似ていないか](gravity-love.html)」）。
<!--UML:assoc Love駆動開発 | その Love と呼びたいものを、漸化式の c に置いた-->
<!--UML:assoc Love と呼びたいもの | その重力を、漸化式の c に置いた | 起業家の漸化式.c-->

<strong>pjdhiro の見方：</strong>愛は重力と似ていないか？ それは c と似ていないか？

脳内の自己が自分で自分を回すだけなら、式の値は、原点の周りで回り、原点からの距離が変わるだけです。そこに `c` を足すと、値は毎回、同じ向きに同じだけずれます。一歩ごとのずれは小さくても、くり返すうちに、値が外へ限りなく遠ざかるか、外へ出ずに残るかを分けます。物を同じように引き寄せ、通り道を少しずつ曲げていく重力のようなもの、とたとえられます。

<details><summary>詳しく — なぜ重力か、謎のまま残る駆動源、善悪の無いドリフト</summary>

エフェクチュエーションの論では、起業家を動かすものは謎のまま残っている、と pjdhiro は見ています。`c` は、その謎のまま残る駆動源を、一歩ごとに環の外から加わるものとして、式に置いたものです。

なぜ重力なのかを、pjdhiro は、符号の数から言っています。

<strong>pjdhiro の見方：</strong>＋の符号しかない物理の概念って、今のところ、それ（重力）が一番有名では？ 確認されていることの中では。

電気の力には、引き合う向きと退け合う向きがありますが、重力のもとになる質量には、知られている限り、符号が一つしかありません。式で符号が一つに当たるのは、`c` がいつも足され、引かれることが無い所だ、と見ます。`c` = −1 や −0.8 + 0.16i のように値に − が付いていても、それは引き寄せる向き（左や下）を表すだけで、一歩ごとに、その向きへ同じだけ足されます。

Love駆動開発で、pjdhiro は、同じ駆動が、成果と呼ばれる向きにも、お金や名誉や権力の向きにも、知識や子孫のようなお金にならないものの向きにもドリフトする、と見ています。どの向きも、善悪でなく、同等の現れと見ます（「[Love駆動開発：経営学の駆動源を、この論につなぐ](ldd-drivers.html#ldd-drift)」で引いた見方）。式でも、`c` の値に、良い値と悪い値はありません。違う `c` は、違う形を残すだけです。
<!--UML:constraint c の値に、良い値と悪い値があると読まない-->

</details>

式の数学そのものは、「Love駆動開発：五つの視点で見る」の章「[数学の視点で見る](ldd-viewpoints.html#ldd-math)」で見ています。この置き方を意思決定に当てた仮の案は、「[決めることを、円と二つの軸で見る（仮案１）](decision-circle.html)」にあります。
<!--UML:assoc 決めることの円（仮案１） | この置き方を意思決定に当てた仮の案-->

## 平面の数で、式を一歩ずつ見る

<!--OPEN-->

<a id="jp-origin"></a>この部で置いた仮説を、平面の上の計算に当ててみます。`z = x + iy` と書き、`x` を認知できる成分、`y` を認知し得ない成分と当てます。二乗すると `z² = (x² − y²) + 2ixy` になり、次の一歩の認知できる成分には、認知し得ない成分の二乗 `y²` が、引かれて入ってきます。

認知し得ないものは、見えないまま、次に見えるものを変えているのかもしれません。二乗のはたらきは、下の畳みで手で動かして見られます。


<details><summary>詳しく — 二乗を手で動かす：角度は二倍、距離は二乗、z と −z は同じ所へ（図）</summary>

二乗には、式の上で二つのはたらきがあります。一つは、平面の上の点を、原点から見た角度を二倍にし、原点からの距離を二乗にすることです。距離が 1 より小さい値はさらに小さく、1 より大きい値はさらに大きくなります。もう一つは、向きが逆の二つの値 `z` と `−z` を、同じ一つの値に送ることです（二対一）。二乗したあとの値からは、二つのどちらから来たのかが分かりません。

<figure class="glow-card reader-figure jp-fig" id="jp-sq" data-peek data-peek-dock="二乗を手で動かす">
<p class="jp-fig__title">二乗を手で動かす：角度は二倍、距離は二乗、z と −z は同じ所へ</p>
<div class="jp-fig__grid jp-fig__grid--one"><div class="jp-fig__panel"><p class="jp-fig__label">点 z をつまんで動かすと、z²（赤）が動く</p><canvas id="jp-sq-cv" class="jp-fig__drag" width="480" height="480" aria-label="平面に、距離 1 の円が点線で描かれている。つまんで動かせる点 z と、その二乗 z²、原点の反対側の点 −z が、原点からの線と角度の弧で示される"></canvas></div></div>
<div class="jp-media" role="group" aria-label="二乗をくり返す操作"><button type="button" id="jp-sq-back" class="jp-media__icon" aria-label="はじめの z に戻す" title="はじめの z に戻す"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 5h2.4v14H6zM19 5v14L9 12z"/></svg></button><button type="button" id="jp-sq-iter" class="jp-media__play" aria-pressed="false" aria-label="二乗をくり返す" title="二乗をくり返す・止める"><svg class="jp-media__on" viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5v14l11-7z"/></svg><svg class="jp-media__off" viewBox="0 0 24 24" aria-hidden="true"><path d="M7 5h3.6v14H7zM13.4 5H17v14h-3.6z"/></svg></button><button type="button" id="jp-sq-once" class="jp-media__word">もう一度二乗する</button></div>
<div class="jp-fig__btns"><button type="button" id="jp-sq-play" aria-pressed="false">z を一周させる</button><button type="button" id="jp-sq-neg" aria-pressed="true">−z も見る（二対一）</button></div>
<div class="jp-fig__sliders">
<label class="jp-fig__slider"><span>z の角度 <output for="jp-sq-a">30°</output></span><input type="range" id="jp-sq-a" min="0" max="359" step="1" value="30"></label>
<label class="jp-fig__slider"><span>z の原点からの距離 <output for="jp-sq-r">0.80</output></span><input type="range" id="jp-sq-r" min="0.1" max="1.6" step="0.01" value="0.8"></label>
</div>
<div class="jp-fig__group"><p class="jp-fig__glabel">c も足してみる</p>
<div class="jp-fig__btns" role="group" aria-label="c を足すか"><button type="button" data-sqc="0,0" aria-pressed="true">c を足さない</button><button type="button" data-sqc="-0.8,0.16" aria-pressed="false">c = −0.8 + 0.16i を足す</button></div></div>
<p class="jp-fig__readout jp-fig__readout--pre" id="jp-sq-out">図はページの中の JavaScript で描きます。</p>
<figcaption>弧は、横の軸から左回りに測った角度です（青が z、赤が z²）。赤の弧は、いつも青の弧の二倍です。角度のスライダを動かすと、z² は z の二倍の速さで回ります。距離のスライダを 1 より小さくすると z² は原点へ寄り、1 より大きくすると離れます。「z を一周させる」をクリックすると、z が一周するあいだに、z² は二周します（薄い線は通った跡）。白抜きの点 −z は、原点の反対側の点で、二乗すると z と同じ z² に行きます。z が半周して −z の位置に来たとき、z² はちょうど一周して同じ所に戻ります。「c を足す」をクリックすると、z² から、決まった向きに決まった長さだけずれた点（金色）が出ます。これが次の値 z² + c です。「もう一度二乗する」をクリックすると、いまの z² が次の z になり、その二乗が出ます（c を足しているときは z² + c が次の z）。灰の点と点線は、それまでの z です。c を足さないとき、距離 1 の円の内側から始めると原点へ寄り、外側から始めると遠ざかります。</figcaption>
</figure>

</details>

<!--TURN-->式の所ごとに仮説を置き、一歩を平面の上で見ました。次は、その式のふるまいを解釈します。<!--/TURN-->

<!--PART:第三部|式を逆にたどると、どんなポテンシャルが見えるか-->

<!--PARTLEAD-->

<a id="jp-question"></a>第二部で `z²` と `c` を、こう置いてみて、pjdhiro は次の問いを立てました。

<strong>pjdhiro の問い：</strong>仮に、起業家（プロジェクト推進者）の行動の二乗という何かがあって、それが Love の力で引き寄せられるなら、起業家の行動の結果は、そもそもどんなポテンシャルだったのか？

第三部では、この問いと、概要の問い（[ジュリア集合のような何かが、神・愛・美のポテンシャルなのではないか](#jp-main-q)）を、同じ式を逆にたどって見ていきます。起業家の脳内の自己が一歩ごとに移っていった跡を、順に平面へ点として打っていくと（このページでは「前へ打つ」と言います）、どこに行き着き、そこから遡ると何が出てくるのか。

<!--/PARTLEAD-->

## ジュリア集合を、逆にたどる

<!--OPEN-->

<a id="jp-back"></a>式の一歩は、逆に一段戻すこともできます（一歩を逆に戻す決まりを、ここでは逆写像と呼びます。答えが二つあるので、数学では、逆写像の二つの枝と言います）。`c` の分を引いてから、平方根（`√`）を取ります。二乗して 4 になる数が 2 と −2 の二つあるように、平方根はプラスとマイナスの二つあります。

起業家の漸化式 2 を、逆にたどる向きへ広げると、今の自分から一つ前の自分を出す式になります。

```
# 起業家の漸化式 2 を逆にたどる（逆写像）
while 続ける:
  前の自分 = ±√(今の自分 − 引き寄せ)    # 答えは二つ
```

[二乗で角度が二倍になった](#jp-sq)のを逆に戻すので、平方根で角度は半分になります。マイナスの平方根は、もう一方を 0 の周りに半回転させた写しになります。

その一段を、下の図で一歩ずつ見ます。図の左は、`c` を選ぶための地図で、マンデルブロ集合（「[ジュリア集合とは](#jp-about-julia)」の地図）です。右の図の背景には、その二つの写しを、陰陽の印（☯）のように薄く描いています。

<figure class="glow-card reader-figure jp-fig" id="jp-fold" data-peek>
<p class="jp-fig__title">遡る一段：円を、c の分だけ戻して ±√ で二つに分け、畳む</p>
<div class="jp-fig__grid jp-fig__grid--fold">
<div class="jp-fig__panel"><p class="jp-fig__label">c を選ぶ地図（黒い形の中をクリックすると c が変わる）</p><canvas id="jp-fold-c" width="300" height="260" aria-label="マンデルブロ集合。黒い形の中でクリックした所が c になる"></canvas></div>
<div class="jp-fig__panel"><p class="jp-fig__label">大きさ 2 の円を、一歩ずつ遡る（▶ か「一歩進める」をクリック）</p><div class="jp-stage"><canvas id="jp-fold-cv" width="520" height="600" aria-label="大きさ 2 の円を、− c の平行移動と、角を半分にする √ と、半回転の写しの三歩で一段ずつ遡る。色は、その部分が前の曲線のどこから来たか。背景に薄い陰陽の印"></canvas><p class="jp-stage__cap" id="jp-fold-cap" aria-live="polite">図はページの中の JavaScript で描きます。</p></div></div>
</div>
<div class="jp-media" role="group" aria-label="再生の操作"><button type="button" id="jp-fold-reset" class="jp-media__icon" aria-label="最初から" title="最初から"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 5h2.4v14H6zM19 5v14L9 12z"/></svg></button><button type="button" id="jp-fold-play" class="jp-media__play" aria-pressed="false" aria-label="再生" title="再生・止める"><svg class="jp-media__on" viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5v14l11-7z"/></svg><svg class="jp-media__off" viewBox="0 0 24 24" aria-hidden="true"><path d="M7 5h3.6v14H7zM13.4 5H17v14h-3.6z"/></svg></button><button type="button" id="jp-fold-back" class="jp-media__word">一歩戻す</button><button type="button" id="jp-fold-step" class="jp-media__word">一歩進める</button></div>
<div class="jp-fig__btns" role="group" aria-label="c の例"><button type="button" data-fc="-0.79,0.13">c = −0.79 + 0.13i</button><button type="button" data-fc="-0.123,0.745">c = −0.12 + 0.75i</button><button type="button" data-fc="golden">黄金角の c</button><button type="button" data-fc="-0.8,0.16">c = −0.8 + 0.16i</button><button type="button" data-fc="-1,0">c = −1</button><button type="button" data-fc="0,0">c = 0（円のまま）</button></div>
<p class="jp-fig__readout jp-fig__readout--pre" id="jp-fold-out">図はページの中の JavaScript で描きます。</p>
<figcaption>大きさ 2 の円を、遡る一段 <code>±√(w − c)</code> で一段ずつ遡ります。一段は「− c」「√」「−√」の三歩で、その一歩で起きたことを図の中の字幕で添えています。色は、その点が最初の円のどこから来たかで、同じ色の所は、最初の円の同じ所から来ています。色で追えるのは浅い段までで、深い段では、円を表す点の数の限りで色が一つになります。薄い灰の線は、その一歩の前の形です。背景に薄く描いた陰陽の印（☯）は、上の pjdhiro の見方の所（√ で角が半分になって右半分に縮み、−√ の半回転の写しが左半分を埋める）に重ねたものです。</figcaption>
</figure>

段を重ねるほど、円は細かく畳まれて、ジュリア集合の形に寄っていきます。

<details><summary>詳しく — 図の見方：一段を三歩に分けて遡ると、円が畳まれる</summary>

この図は、Steven Wittens の「[How to Fold a Julia Fractal](https://acko.net/blog/how-to-fold-a-julia-fractal/)」（2013）の見せ方に倣って、このページで新しく描いたものです。Wittens は、点が収まる円を、遡る向きに一段ずつ畳んでいくと、ジュリア集合の形になる様子を、動く図で見せています。

円の上の一点は、一段遡るごとに二つに分かれ、二つの点は、0 を挟んで向かい合います。前の曲線の一周が、右の半分と左の半分に一回ずつ写り、円が自分に巻きついて畳まれます。くびれと突き出しは、段ごとに細かくなっていきます。

二歩目の「√」は平方根の主値で、曲線は、0 から左へのびる線（負の実軸）で切れます。曲線の内側は、遡った段の数だけ前へ打っても大きさ 2 を超えない点の集まりで、段を重ねるほど、くり返しても遠くへ行かない点の集まり（充填ジュリア集合）に寄ります。段が深くなると、線は、境目の細かい入り江（巻き込み）の奥まで追いきれずに横切るので、薄くしています。形は、内側の塗りで見られます。

図の最初の `c` = −0.79 + 0.13i は、左の地図の黒い形の中で、本体の左隣の丸い房の、ふちの近くにあります。形はひとつながりなので、段をいくら重ねても曲線は一本のままです。ふちに近いので、境目の模様は、渦を巻くように巻き込みます。巻き込みは、20 段を過ぎたころから見えてきます（図は 30 段まで）。ページの上の「ジュリア集合とは」のサムネイル（`c` = −0.8 + 0.16i）と、ほぼ同じ形です。その −0.8 + 0.16i は、黒い形のわずかに外にあります。0 から前へ打つと 39 歩目で大きさ 2 を超えるので、39 段目で曲線は二つに切れ、遠くへ行かない点は、かけらに分かれます（この図の 30 段までは、一本のままです）。

</details>

## 値を前へ打つと渦になり、遡るとジュリア集合の形になる

<!--OPEN-->

<a id="jp-vortex"></a>よく見るジュリア集合の絵は、平面の点を一つずつ出発点にして式をくり返し、遠くへ飛んでいくかどうかで色を付けた絵です（章の終わりの畳みで見られます）。全部の点を試す、全探索の絵です。この章では、0 の一点から前へ打った値 `z₀, z₁, z₂…`（赤）が、一本の道を歩いた跡です。

その赤の一点から、同じ式を逆に一段ずつ遡ると、遡りは木になります。第一部の探索の木とは別の、遡る向きの木です。二つの木を時間の向きで並べると何が見えるかは、[時間とは：時間の向き - 僕の前に道はない](no-road-ahead.html#nr-back)にあります。

<figure class="glow-card reader-figure jp-fig" id="jp-btree">
<p class="jp-fig__title">遡りの木：赤の一点から、一段ごとに +√ と −√ の二つに分かれる</p>
<div class="jp-fig__grid jp-fig__grid--btree">
<div class="jp-fig__panel"><p class="jp-fig__label">木（根が赤の一点。左の枝が +√、右の枝が −√）。点をクリックすると、根からの道が出る</p><canvas id="jp-btree-t" width="560" height="380" aria-label="遡りの木。根は赤の一点で、一段ごとにどの点も +√ と −√ の二つの枝に分かれる。実際に通ってきた道は赤い太線"></canvas></div>
<div class="jp-fig__panel"><p class="jp-fig__label">同じ点を平面に打つ（薄い色の形の縁が、ジュリア集合の境目）</p><canvas id="jp-btree-p" width="420" height="420" aria-label="遡った点を平面に打つ。浅い段は紺、深い段は金で、深い段ほど薄い色の形の縁に寄る"></canvas></div>
</div>
<div class="jp-media" role="group" aria-label="遡りの操作"><button type="button" id="jp-btree-reset" class="jp-media__icon" aria-label="最初から" title="最初から"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 5h2.4v14H6zM19 5v14L9 12z"/></svg></button><button type="button" id="jp-btree-play" class="jp-media__play" aria-pressed="false" aria-label="再生" title="再生・止める"><svg class="jp-media__on" viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5v14l11-7z"/></svg><svg class="jp-media__off" viewBox="0 0 24 24" aria-hidden="true"><path d="M7 5h3.6v14H7zM13.4 5H17v14h-3.6z"/></svg></button><button type="button" id="jp-btree-back" class="jp-media__word">一段戻す</button><button type="button" id="jp-btree-step" class="jp-media__word">一段遡る</button></div>
<div class="jp-fig__btns" role="group" aria-label="c の例"><button type="button" data-bc="-0.79,0.13" aria-pressed="true">c = −0.79 + 0.13i</button><button type="button" data-bc="golden" aria-pressed="false">黄金角の c</button><button type="button" data-bc="-0.123,0.745" aria-pressed="false">c = −0.12 + 0.75i</button></div>
<p class="jp-fig__readout jp-fig__readout--pre" id="jp-btree-out">図はページの中の JavaScript で描きます。</p>
<figcaption>根は、0 から 5 歩前へ打った赤の一点 <code>z₅</code> です。一段遡るごとに、どの点も <code>+√(w − c)</code> と <code>−√(w − c)</code> の二つに分かれ（<code>w = c</code> のときだけは、二つが 0 で重なります）、k 段目は、重なりも数えて 2 の k 乗の点になります。木は 5 段まで、平面には 10 段まで同じ点を打ちます（紺が浅い段、金が深い段）。赤い太線は、実際に前へ通ってきた道で、5 段で出発の 0 に着きます。ほかの枝は、通らなかった一つ前で、段が深いほど、薄い色の形の縁（ジュリア集合の境目）に寄ります。木の点か平面の点をクリックすると、その点と、根からの +√・−√ の道が出ます。計算は Claude。</figcaption>
</figure>

木の図の最初の `c` = −0.79 + 0.13i は、ハート形の左隣の房にあり、前へ打つと、二つの点を行き来しながら寄っていきます。下の図は、`c` を、前へ打つと渦になる黄金角の `c` に替えて、この遡りを前へ打った赤の渦と一枚に重ね、段を 100 まで深くしたものです。

<figure class="glow-card reader-figure jp-fig" id="jp-lab" data-peek>
<p class="jp-fig__title">前へは渦、遡ると境目：同じ式を、0 から前へ打ち、その一点から遡る</p>
<div class="jp-fig__grid">
<div class="jp-fig__panel"><p class="jp-fig__label">c を選ぶ地図（クリックすると c が変わる）</p><canvas id="jp-lab-c" width="300" height="260" aria-label="マンデルブロ集合。クリックした所が c になる"></canvas></div>
<div class="jp-fig__panel"><p class="jp-fig__label">0 から前へ打った値（赤）と、赤の一点から遡った枝（紺から金）。図をクリックすると、遡り始める赤の点が変わる</p><canvas id="jp-lab-1" width="420" height="420" aria-label="前へ打った値の軌跡と、その一点から一段ごとに二つに分かれて遡った点。実際に通った道は赤い太線"></canvas></div>
</div>
<div class="jp-media" role="group" aria-label="再生の操作"><button type="button" id="jp-lab-reset" class="jp-media__icon" aria-label="最初から" title="最初から"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 5h2.4v14H6zM19 5v14L9 12z"/></svg></button><button type="button" id="jp-lab-play" class="jp-media__play" aria-pressed="false" aria-label="再生" title="再生・止める"><svg class="jp-media__on" viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5v14l11-7z"/></svg><svg class="jp-media__off" viewBox="0 0 24 24" aria-hidden="true"><path d="M7 5h3.6v14H7zM13.4 5H17v14h-3.6z"/></svg></button><button type="button" id="jp-lab-back" class="jp-media__word">一歩戻す</button><button type="button" id="jp-lab-step" class="jp-media__word">一歩進める</button></div>
<div class="jp-fig__btns"><button type="button" id="jp-lab-deeper">一段深く遡る</button><button type="button" id="jp-lab-bg" aria-pressed="false">よく見るジュリア集合の絵を薄く重ねる</button></div>
<p class="jp-fig__readout jp-fig__readout--pre" id="jp-lab-out">図はページの中の JavaScript で描きます。</p>
<div class="jp-fig__group"><p class="jp-fig__glabel">決まった c で見る</p>
<div class="jp-fig__btns"><button type="button" data-lc="golden">黄金角（137.5°）で回る c</button><button type="button" data-lc="-0.1248,0.6152">120° で回る c</button><button type="button" data-lc="-1,0">c = −1</button><button type="button" data-lc="-0.123,0.745">c = −0.12 + 0.75i</button><button type="button" data-lc="-0.8,0.16">c = −0.8 + 0.16i</button><button type="button" data-lc="0.3,0">c = 0.3（外へ出る）</button></div></div>
<div class="jp-fig__group"><p class="jp-fig__glabel">歩数と段数を変える</p>
<div class="jp-fig__sliders">
<label class="jp-fig__slider"><span>前へ打つ歩数（遡り始める点） <output for="jp-lab-n">100</output></span><input type="range" id="jp-lab-n" min="0" max="200" step="1" value="100"></label>
<label class="jp-fig__slider"><span>遡る段数 <output for="jp-lab-d">100</output></span><input type="range" id="jp-lab-d" min="0" max="100" step="1" value="100"></label>
</div></div>
<details class="jp-fig__group jp-fig__fold"><summary class="jp-fig__glabel">自分で c を選ぶ</summary>
<p class="jp-fig__glabel">回る角度と寄る倍率、または c の実部と虚部で選びます。どちらで動かしても、もう一方が揃います。</p>
<div class="jp-fig__sliders">
<label class="jp-fig__slider"><span>一歩ごとに回る角度 <output for="jp-lab-deg">137.5°</output></span><input type="range" id="jp-lab-deg" min="0" max="360" step="0.1" value="137.5"></label>
<label class="jp-fig__slider"><span>一歩ごとに寄る倍率 <output for="jp-lab-r">0.970</output></span><input type="range" id="jp-lab-r" min="0.5" max="0.995" step="0.005" value="0.97"></label>
<label class="jp-fig__slider"><span>c の実部 <output for="jp-lab-re">−0.378</output></span><input type="range" id="jp-lab-re" min="-2.25" max="0.75" step="0.001" value="-0.378"></label>
<label class="jp-fig__slider"><span>c の虚部 <output for="jp-lab-im">0.562</output></span><input type="range" id="jp-lab-im" min="-1.3" max="1.3" step="0.001" value="0.562"></label>
</div></details>
<figcaption>前へは 0 から、はじめは 100 歩、最大 200 歩。原点からの距離が 2 を超えたら外へ出たとして止めます。遡りは、赤の一点（いま打った最後の歩の値。紺の点）から、11 段までは、一段ごとに +√ と −√ の両方をたどり、その先は、それぞれの道で片方だけを選んでたどります。はじめは 100 段遡ります。色は、紺が浅い段、金が深い段です。赤い太線は、そのうち実際に前へ通ってきた値（一つ前の歩、その前の歩…）をたどる一通りです。計算は Claude。</figcaption>
</figure>

<details><summary>手を動かして確かめる — こう動かすと、こう見える</summary>

- 遡る段数を 0 にして、「一段深く遡る」を何度かクリック：紺の点から、一段ごとに枝が二つに分かれます。赤い太線（実際に通ってきた道）は一通りだけで、ほかの枝は渦から離れて外へ広がり、8 段ほどで境目の形が見えてきます。
- 遡る段数を 100 に戻す：12 段より深い段は、金の点が境目のすぐ内側に細かく散ります（遡り始めた赤の点は一点へ寄る点なので、遡った点も、境目の上には乗りません）。深く遡るほど、どこから遡っても同じ境目に寄ることが見えます。
- 「前へ打つ歩数」を 12 ほどに下げる：100 歩目の値は寄る一点にほとんど重なっていて、実際に通ってきた道もその一点に重なって見えません。歩数を下げると、赤い太線が渦をさかのぼって 0 のほうへ戻る道として見えます。
- 図の中の赤い渦の別の点をクリック、または「前へ打つ歩数」を動かす：どの歩の値から遡っても、実際の道の一通りのほかは、同じ境目に散ります。
- 「最初から」をクリックして「再生」：赤い点が一歩ずつ打たれ、渦を巻いて一か所へ寄っていきます。遡りは、そのつど最後の歩の値から描き直されます。
- 「よく見るジュリア集合の絵を薄く重ねる」：深い段の点が、その絵の縁と重なることを確かめられます。
- 畳み「自分で c を選ぶ」を開き、回る角度を 120° や 90° の近くにする：寄っていく点が、ほぼ三本、四本の筋に並びます。黄金角（137.5°）では、筋がそろわず、ひまわりの種の並びに近い散らばり方になります。
- 寄る倍率を 1 に近づける：寄るのが遅くなり、渦の巻きが増え、境目の形も変わります。
- 左の地図で、黒い形の外をクリック（または「c = 0.3」）：赤は外へ出て、遡った枝は一つながりでない塵のように散ります。

</details>

### 前へは渦、遡ると境目に散る

前へ進めると、赤い点は、一か所の周りを回りながら少しずつ寄っていきます。これが渦です。一点へ寄るのは、`c` がマンデルブロ集合の本体（大きなハート形）の中にあるときで、この図の `c` では、回りながら寄るので渦になります（`c` = 1/8 のように、回らずに寄る `c` もあります）。

点は寄り続けますが、止まりはしません。寄っていく一点は、止まる所ではなく、くり返しても外へ出ずに形として残る所、と読んでみます。

後ろへ遡ると、一段ごとに道が二つに分かれ、8 段ほどで、ジュリア集合の境目に散らばります。実際に通ってきた道は、そのうちの一本だけです。

同じ式なのに、前へ進めるか、後ろへ遡るかで、まるで違う形になります。

### 起業家が通った道と、ありえた道

図を描く前、pjdhiro は、別の形を思い描いていました。その形からの読み直しは、第五部「[当初の直感と、そこから組み直した骨組み](#jp-intuition)」にあります。

この図を見て、pjdhiro は次の問いを立てました。

<strong>pjdhiro の問い：</strong>この渦の軌跡と、ジュリア集合の関係が何を意味するのか。それを直感で読み取りたいのです。

前へ打った赤は、起業家の脳内の自己が一歩ごとに移っていった跡で、実際に通ってきた一通りの道と読めます。遡ると、一段ごとに、ありえた一つ前が二つに分かれます。

pjdhiro は、起業家は渦を巻くように進み、違うルートで来ていたら、その渦はジュリア集合のような軌跡だったかもしれない、と見ています。赤い太線のほかの枝は、認知されなかった道かもしれず、それらはジュリア集合の境目に散ります。

### Love駆動開発の言葉で読む

読みは一つに決まらないので、いまの読みを並べます。

- 残ると遠ざかる：`c` を足すくり返しで、外へ出ずに残るのは、関わりが続いて形になること、外へ遠ざかるのは、散って切れること、と当ててみることができます。
- 駆動源：境目の形を決めているのは `c` です。同じ `c` なら、ほとんどどの値から遡っても、同じ境目に寄ります（`c = 0` で 0 から遡るときのように、動かない例外があります）。
- 場：境目は、遠くへ行きそうで行かない所で、認知されなかった道の散る所です。pjdhiro は 2025 年の記事で、そこを「創造が生まれる土壌」と見ました。
- 渦：前へ打った渦は、「[創造の探索](../cs/)」が五つの段に置く渦かもしれない、と pjdhiro は見ています。第五部では、渦の語を、`z` の値を打った見た目の形（軌跡の渦）と、五つの段の渦（散逸構造）とに分けて読み直します（第五部の[海の比喩の段](#jp-sea)）。

<details><summary>詳しく — よく見るジュリア集合の絵と、ほかの c（c を選ぶ地図）</summary>

よく見るジュリア集合の絵も、ここで見られます。左の地図で `c` をクリックするか、下のスライダで `c` の実部と虚部を動かすと、右に、その `c` で残る形が出ます。遡ると境目に集まる様子は、本文の図「前へは渦、遡ると境目」で見られます。

<figure class="glow-card reader-figure jp-fig" id="jp-paint">
<p class="jp-fig__title">よく見るジュリア集合の絵：c を一つ選び、平面の点を一つずつ試して、遠くへ行くかで色を付ける</p>
<div class="jp-fig__grid">
<div class="jp-fig__panel"><p class="jp-fig__label">c を選ぶ地図（c の平面）。クリックすると c が変わる</p><canvas id="jp-mand" width="520" height="460" aria-label="マンデルブロ集合。クリックした所が c になる"></canvas></div>
<div class="jp-fig__panel"><p class="jp-fig__label">その c で残る形（z の平面）</p><canvas id="jp-julia" width="520" height="460" aria-label="選んだ c の充填ジュリア集合"></canvas></div>
</div>
<div class="jp-fig__btns" role="group" aria-label="c の例"><button type="button" data-jc="0,0">c = 0（円）</button><button type="button" data-jc="-1,0">c = −1</button><button type="button" data-jc="-0.378,0.562">黄金角の c</button><button type="button" data-jc="-0.123,0.745">c = −0.12 + 0.75i</button><button type="button" data-jc="-0.8,0.16">c = −0.8 + 0.16i</button><button type="button" data-jc="0.3,0">c = 0.3（地図の外）</button></div>
<div class="jp-fig__sliders">
<label class="jp-fig__slider"><span>c の実部 <output id="jp-cre-out">−0.800</output></span><input type="range" id="jp-cre" min="-2.25" max="0.75" step="0.001" value="-0.8"></label>
<label class="jp-fig__slider"><span>c の虚部 <output id="jp-cim-out">0.160</output></span><input type="range" id="jp-cim" min="-1.3" max="1.3" step="0.001" value="0.16"></label>
</div>
<p class="jp-fig__readout" id="jp-readout">図はページの中の JavaScript で描きます。</p>
<figcaption>左は、0 から始めて <code>z → z² + c</code> をくり返しても遠くへ行かない <code>c</code> の集まり（マンデルブロ集合）。右は、選んだ <code>c</code> で、くり返しても遠くへ行かない点（濃い色）と、行ってしまう点（薄い色ほど早く行く）。<code>c</code> を地図の外に置くと、形はひとつながりでなく、かけらに分かれます。</figcaption>
</figure>

</details>

<details><summary>出典</summary>

出典：J. Milnor (1990) "[Dynamics in One Complex Variable: Introductory Lectures](https://arxiv.org/abs/math/9201272)"（ストーニーブルック数理科学研究所の講義録。1991 年 9 月の改訂版。arXiv の本文で照合済）。ジュリア集合の一点から一つ前の点をくり返し集めると、ジュリア集合のどこにでも近づくこと（定理 3.9）と、それを使う絵の描き方は p.3-6。図の値（c ≈ −0.378 + 0.562i、不動点の大きさ 0.485、一歩ごとの回転 137.5°・0.970 倍、前へ打った値の大きさの最大 0.725）は Claude が計算した。

</details>

## 駆動源と場は、別々のものではないのか

<!--OPEN-->

式で確かめられるのは、遡った先の境目の形が `c` ごとに決まる、というところまでです。ここからは、式の外へ出ます。Love と呼びたいものを駆動源として、起業家が意思決定していると見たら、その場はジュリア集合のようなものかもしれない。その仮説で、第三部の頭の問いに近寄ります。

<a id="jp-idea"></a>問いの筋を、pjdhiro は、次のように整理しています。

<strong>pjdhiro の見方：</strong>起業家は、自身を回転させるように、認知できるものと、し得ないもので進む。それは、体感では、神・美・愛のようなもので駆動する。それは、ジュリア集合のようなポテンシャルから出る。かな。

一歩ごとに引き寄せる `c` と、その `c` が形を決める境目は、別々のものではないのかもしれません。問いの筋の「駆動する」と「ポテンシャルから出る」は、この関係に重ねて読めそうです。冒頭の問い「ジュリア集合のような何かが、神・愛・美のポテンシャルなのではないか」も、この重なりから読めるかもしれません。

<!--TURN-->駆動する `c` と、形の出てくる境目を、一つの問いの筋に重ねました。次は、美の側から、もう一度この場に近寄ります。<!--/TURN-->

<!--PART:第四部|美は、起業家のエネルギーに近いのかもしれない-->

## 美の定義から入り、起業家を駆るものに近寄る

<!--OPEN-->

<a id="jp-four"></a>第三部には、二つの問いが残りました。前へ打った渦と、遡ったジュリア集合の境目の関係は、何を意味するのか。起業家の行動の結果は、そもそもどんなポテンシャルだったのか。pjdhiro は、この二つに、美の定義から入って近寄ろうとしました。そう決めたとき、pjdhiro は、行き先も一緒に見ていました。

<strong>pjdhiro の見方：</strong>美とは、起業家のエネルギーと近いのかもしれない。

この部は、この仮説を述べます。美は、美しさと恐ろしさの入り乱れたところから出るのではないか。その出てくる場は、神や愛の出てくる場と同じで、ジュリア集合のような形をしているのではないか。

もしもそうなら、愛で駆動するプロジェクトの場の形も、そこから生まれ、どの大きさでも同じ形が現れるのではないか。そうであれば、美は、起業家を駆るエネルギーに近いのかもしれない。あいだには飛躍があります。

<details><summary>詳しく — この仮説の出どころ（創造の五つの段と、30 の分野）</summary>

pjdhiro は、ジュリア集合を見て、創造の五つの段（場・波・縁・渦・束）の着想を得ました。そのあと「[創造の探索](../cs/)」で 30 の分野の論を調べる中で、似た構造が、いろいろな分野に見つかってきました。この部の仮説は、その延長にある着想です。

</details>

## 美は、恐ろしさの入り乱れたところから出るのか

<a id="jp-awe"></a><a id="jp-awe-ground"></a>まず、美はどこから出るのか。入口は、ひまわりの渦でした。

<strong>pjdhiro の仮説：</strong>黄金比のひまわりの渦は、美しさを感じる。黄金比というのも、美しさの定義の一つ。そのポテンシャルは、ジュリア集合の形。それは、見る人によっては、恐ろしさや醜さも感じる。美は、美醜・恐怖の入り乱れたところから出る、という解釈。

ひまわりの種の並びは、一つごとに黄金角（約 137.5°）ずつ回して置く式で描けます（下の畳みのフォーゲルの式）。第三部の図の最初の `c` は、前へ打った値がこの角度ずつ回るように選んだ値です。第三部で問いに残った、渦と境目の関係について、pjdhiro は、渦の奥にあるもの（ポテンシャル）が、同じ式を遡ると出てくるジュリア集合の形だ、と見ています。

<figure class="glow-card reader-figure jp-fig" id="jp-golden">
<p class="jp-fig__title">黄金角の渦と、ひまわりの並び：同じ角度で回り、距離の変わり方だけが違う</p>
<div class="jp-fig__grid">
<div class="jp-fig__panel"><p class="jp-fig__label">渦：黄金角の c で前へ打った値（寄る一点の周りを拡大）</p><canvas data-g="2" width="420" height="420" aria-label="一歩ごとに 137.5 度回り、0.97 倍に縮む点の並び"></canvas></div>
<div class="jp-fig__panel"><p class="jp-fig__label">ひまわり：種の並べ方（黄金角・距離 √n）</p><canvas data-g="3" width="420" height="420" aria-label="一つごとに 137.5 度回り、外へ広がる種の並び"></canvas></div>
</div>
<figcaption>渦の図は、一点へ寄るにつれて、一歩ごとに回る角が 137.5° に、縮む割合が 0.97 倍に近づきます（はじめの数歩は、ずれます）。外ほど古い点です。ひまわりの図は、中心から外へ数えて一つごとに 137.5° 回り、距離 √n で広がります。実際の花では、外の小花ほど古い（数える向きは、花が育つ順の逆）ので、渦の図と同じく外ほど古く、角度も同じです。違うのは距離の変わり方で、渦の図は、寄るにつれて一歩ごとに 0.97 倍ほどに縮み、ひまわりの図は √n に比例して伸びます。</figcaption>
</figure>

<details><summary>詳しく — 黄金比と黄金角とは</summary>

黄金比は、線を長い部分と短い部分に分けたとき、全体と長い部分の比が、長い部分と短い部分の比に等しくなる比です。値は (1 + √5) ÷ 2 で、約 1.618 です。古くから、美しい比の一つとして語られてきました。黄金角は、円の一周 360° を黄金比で分けたときの小さいほうの角で、360° ÷ 1.618² の約 137.5° です。

</details>

<details><summary>詳しく — ひまわりの並びを描く式（フォーゲルの式）</summary>

ひまわりの頭花の小花（種）の並びは、フォーゲルの式で描かれてきました。中心から外へ n 番目の小花を、n × 137.5° の向きに、中心から √n に比例する距離に置く式です。植物の形を計算で描く研究の本は、この番号の振り方は実際の小花の齢と逆だ、と書いています。外の小花ほど古い、ということです。

出典：Prusinkiewicz & Lindenmayer (1990) [*The Algorithmic Beauty of Plants*](https://algorithmicbotany.org/papers/abop/abop.pdf), Springer（本文照合済。著者の研究室〔カルガリー大学〕が公開している電子版。第 4 章 pp.100–101。フォーゲルの式 4.1 と、番号が小花の齢と逆であること）。

</details>

お寺や教会、美術品などを前にして、美しいのに畏れを感じることがあります。ジュリア集合の形を見たときの印象を、pjdhiro はこう言います。

<strong>pjdhiro の体験：</strong>ジュリア集合の形状を見た時に感じる、美しさ・恐怖・禍々しさのような印象は、キリスト教の絵画などを見た時に感じたイメージに近い。私の感覚の類似から、神と呼びたいもの、畏怖のような、頼れる存在でありながら恐怖する存在とも言えそう。これが足場です。

18 世紀の思想家バークが、神の力の前では、人は喜ぶとしても身震いしながら喜ぶ、と書いた段を読んで、pjdhiro はこう言いました。

<strong>pjdhiro の体験：</strong>これを体感した時の表現は、分裂に近いのでは？だと思います。強烈な退行が身体に出る。たとえば、高所恐怖症や寒気など。

<details><summary>詳しく — 分裂とは（クライン）</summary>

ここでの分裂は、精神分析家クラインの言う分裂です。一つの相手を、よい面と悪い面に割って持つ心の動きで、頼れる像と恐ろしい像が、一つの相手から対で出てきます。

</details>

<details><summary>先行研究 — 美と恐ろしさを、一つの体験の中に見た論</summary>

- リルケ『ドゥイノの悲歌』（1923）：美は、恐ろしいものの始まりにほかならない（[Zeno.org の翻刻](http://www.zeno.org/Literatur/M/Rilke,+Rainer+Maria/Gedichte/Duineser+Elegien/Die+erste+Elegie)）
- バーク『崇高と美の観念の起原』（1757）：美は愛を起こす性質から、崇高は恐ろしいものから来る。神の力の前では、人は喜ぶとしても身震いしながら喜ぶ（[初版の走査](https://archive.org/details/enqphilosophical00burkrich)・[増補後の本文の走査](https://archive.org/details/harvardclassicso0024char)）
- オットー『聖なるもの』（1917）：聖なるものの体験は、退かせる戦慄と、惹きつける魅惑の、対照の調和（[第 13 版の走査](https://archive.org/details/dasheiligeuberda00otto)・[英訳の走査](https://archive.org/details/ideaofholyinquir0000otto_k1y1)）
- 石津とゼキ（2014）：崇高の実験の結果を、美の先行の実験と比べると、崇高と美には別々の脳の系が関わるように見える。一方で、崇高と感じた写真は、美しいとも醜いとも感じられうる（[論文](https://doi.org/10.3389/fnhum.2014.00891)）
- クライン（1946）：分裂は不安への守りで、理想化は迫害の恐れと対で出る（[PEP-Web の記録](https://pep-web.org/browse/document/IJP.027.0099A)）
- カーハート＝ハリスら（2014）：幻覚薬の状態や夢のような、退行した認知の状態は、秩序と無秩序の境目（臨界）にあるのかもしれない、という仮説。夢・精神病・変性意識で元型的な主題が意識に上ることは、ユングを引いて紹介する（[論文](https://doi.org/10.3389/fnhum.2014.00020)）
- 数学の式の美しさが、絵や音楽の美と同じ脳の所で働く研究は、読み物「[美とは](beauty.html#bt-euler)」で見ています。

どれも本文で照らしました。訳は Claude。

</details>

## ジュリア集合に似た形は、神・愛・美の出てくる場なのか

<a id="jp-form"></a>美が恐ろしさと入り乱れて出てくるなら、その出てくる所は、どんな形をしているのか。ジュリア集合に似た形を、自然の中に探していきます。

<strong>pjdhiro の仮説：</strong>ジュリア集合の形に似ているものを、探して挙げていくのがいいね。地形とか、植物とか、化学反応とか、細胞とか。実は、自然界で善悪判断のない形状が列挙される。

挙げられた形は、どれも、誰かが良い悪いを判断して作った形ではありません。ジュリア集合の形も、式をくり返したときに、外へ出ずに残る所の境目に、良いも悪いもなく現れます。

<p class="reader-lead"><span class="reader-lead__label">工事中</span>自然の中から、ジュリア集合に似た形を挙げていくところは、まだ書いていません。</p>

<a id="jp-potential"></a>形の話は、神と愛の話へ進みます。pjdhiro は、神と呼ばれる存在を感じてしまう心の作りを、ユングの元型（多くの人の心に共通して湧く像の型）から見ていました。その話を受けて、仮説は次のようにまとまりました。

<strong>pjdhiro の仮説：</strong>ジュリア集合のようなものが、神や愛のようなポテンシャルの場で、そこから元型のようなイメージが湧いたり、美と呼ばれたりするものが生まれる。それらは、心を惹きつけられる、という意味で同じ。

仮説の芯は、神・愛・美は、どれも心を惹きつけるという点で同じで、その惹きつけるものが出てくる場が、ジュリア集合のような形をしているのではないか、ということです。

このページは、`c` を、一歩ごとに同じだけ引き寄せる、Love と呼びたいものの重力と仮に置いてきました。心を惹きつける、という言い方は、その `c` の働きと同じ向きを指しているように見えます。惹きつけられた先で、像が湧けば元型と呼ばれ、心が動けば美と呼ばれる、と読めます。

<details><summary>先行研究 — 惹きつけるものと、その場の形を書いた論</summary>

- サッコ、マークス＝ターロウ、ベイトマン（2024）：マンデルブロ集合の美しさは境目にあり、実数と虚数をまたぐことは、ユングの意識と無意識の考えを補う（[論文](https://doi.org/10.32388/JK522A.2)）
- マークス＝ターロウ（2010）：フラクタルは境目を占め、分けると同時につなぐ。ウィニコットの潜在空間（potential space）は、フラクタルの境目で写せる（[論文](https://www.museumofplay.org/app/uploads/2022/01/3-1-article-fractal-self-at-play.pdf)）
- L. カウフマン（2005）：くり返しの行き着く形（不動点）は、観察する者と世界が分かれていない、くり返しの関わりの印（[論文](https://doi.org/10.1108/03684920510575780)・[著者の大学の頁の PDF](http://homepages.math.uic.edu/~kauffman/Eigen.pdf)）
- アリストテレス『形而上学』Λ 巻 7 章：はじめの動者は、動かずに、愛されるものとして動きを生む（[MIT の英訳](http://classics.mit.edu/Aristotle/metaphysics.12.xii.html)）
- ホワイトヘッド『過程と実在』（1929）：神は「感じへの誘い（lure for feeling）」で、原初の相で見ると、可能性（potentiality）の絶対の富を、限りなく概念として実現したもの（[走査](https://archive.org/details/processrealityes00whit_1)）

どれも本文で照らしました。訳は Claude。

</details>

## 美・神・愛が同じなら、プロジェクトの場の形は

<a id="jp-source"></a>神・愛・美が、心を惹きつける一つの場から出るなら、プロジェクトの場とは、どうつながるのか。

<strong>pjdhiro の仮説：</strong>もしも、美・神・愛が同じものを指しているとしたら、愛で駆動するのがプロジェクトだとしたら、その場の形は、美のポテンシャルであるジュリア集合から生まれる。かなり飛躍のある仮説ですが。

Love駆動開発は、プロジェクトを動かしているもの（駆動源）を、Love と呼びたいものと置きます。前の章では、神も愛も美も、心を惹きつけられる、という点で同じ、と置きました。ここでは、そこに「もしも」を二つ重ねて、プロジェクトの場の形へつなぎます。

「もしも美・神・愛が同じなら」という所にも、古典の足場があります。三つを一つの名に重ねた古典、愛と美を生み出すことと結んだ古典、愛を渦や円い動きとして書いた哲学者です。

<details><summary>先行研究 — 美・神・愛を一つに重ね、生み出すことや渦と結んだ古典</summary>

- 偽ディオニュシオス『神名論』第 4 章（5 世紀末〜6 世紀ごろ）：神を善・美・愛の名で呼ぶ。美は、すべてのものを自分のほうへ呼び寄せるので「美」と呼ばれ、すべては美と善への憧れに動かされる（[ロルト訳 1920 の走査](https://archive.org/details/dionysiusareopag00dion)。7 節 p.95・10 節 pp.99–102。ギリシア語の原典とは照らしていません）
- プラトン『饗宴』：愛する人たちが目指すのは、美の中で生むこと。美を順に見ていく人は、終わりに突然、美そのものを見る（[ジョウエット訳](http://classics.mit.edu/Plato/symposium.html)。ディオティマの話の段）
- エンペドクレス（紀元前 5 世紀）：愛が渦の中心に達したとき、すべてが集まって一つになる（[バーネットの英訳](https://en.wikisource.org/wiki/Early_Greek_Philosophy/Empedokles_of_Akragas)。断片 35・p.211）
- パース「進化的な愛」（1893）：愛の運動は円く、作ったものを独立へ押し出すことと、調和へ引き寄せることが、一つの衝動の中にある（[原文と対訳](../translations/peirce-evolutionary-love-ja.html)。p.177。読み物「[パースの創造的な愛とアブダクションを、Love と呼びたいものにつなぐ](peirce-love-abduction.html#pa-love)」）

三つを一つの源に重ねる所、愛と美を生み出すことと結ぶ所、愛を渦や円い動きとして書く所を借ります。その源の形をジュリア集合のようなものに見て、式の渦と重ねるのは、このページの仮説です。どれも本文で照らしました。訳は Claude。

</details>

## どの大きさでも同じ形なら、至る所に現れる

<a id="jp-scale"></a>ここまでの仮説が、大きさを変えても同じ形で成り立つとしたら、どうなるのか。

<strong>pjdhiro の仮説：</strong>その仮説が、あらゆるスケールで自己相似だとしたら、宇宙の場や、光の励起する背景など、至る所にジュリア集合が現れる。30 領域で創造が報告された理由の仮説です。

自己相似は、部分を拡大すると全体と同じ形が見える、という性質です。このページで選んだ黄金角の `c` のジュリア集合の境目も、どれほど拡大しても込み入った模様が続きます（`c` = 0 の円や、`c` = −2 の線分のように、拡大しても模様の出ない `c` もあります）。

もしも美・神・愛の場の形が、どの大きさでも同じなら、宇宙のような大きなものから、人の心の小さな動きまで、至る所に同じ形が現れることになります。pjdhiro は、起業家・組織・社会がフラクタルで、起業家の内面の微細な心理要素も同じ形で相似する、とも見ています。どこかの大きさで当てはまるものが見つかれば、ほかの大きさにも当てて読める、という見方です。

数学の中には、別の式にも似た形が現れる例があります。三次式の答えをニュートン法で探す計算を、答えの場所を動かす数で並べた地図には、マンデルブロ集合の写しが現れます（Douady と Hubbard、1985）。

ただし、そうなる理由は、大きさを変えた自己相似ではありません。式をくり返した一部が、円板のような所で、`z² + c` と同じように二対一に折り返すことです。この章の仮説と似ているのは、同じ形が別の所に現れる、という所までです。詳しくは、概念ページ「[ジュリア集合とは](julia-set.html)」にあります。

このページは、章「[平面の数で、式を一歩ずつ見る](#jp-sq)」で、`z` と `−z` を一つに送る二対一を見てきました。写しが別の式に現れるのも同じ二対一の折り返しからなので、二つは一つの所でつながっているのかもしれません。これは Claude の読みで、確かめたことではありません。

どの大きさでも同じ形、という所には、部分に全体が入るという東アジアの古典の見方が近く、至る所にある創造を神の名と結んだ研究者もいます。

<details><summary>先行研究 — 部分に全体が入る形と、至る所にある創造</summary>

- 法蔵『華厳金師子章』（7〜8 世紀）：一本一本の毛の中に限りない獅子が在り、それがまた一本の毛の中に入る。重なり重なって尽きない様を、帝釈天の網の珠にたとえる（[CBETA の頁](https://cbetaonline.dila.edu.tw/zh/T45n1880_p0665c23)。宋の淨源の註の本〔大正蔵 T45 No.1880〕に引かれた本文。p.665c23–27）
- S. カウフマン『聖なるものを再発明する』（2008）：神とは、自然の宇宙・生物圏・人の文化の絶えざる創造性に、私たちが選んで付けた名だ、という見方を出す（[Edge の頁「Breaking the Galilean Spell」](https://www.edge.org/conversation/stuart_a_kauffman-breaking-the-galilean-spell)。序文と第 1 章の抜粋で、本の頁は照らしていません）

部分に全体が入る形と、至る所にある創造に神の名を当てる見方を借ります。それを、どの大きさでも同じ形が現れる、というこの章の仮説に重ねるのは、このページの仮説です。どれも本文で照らしました。訳は Claude。

</details>

## ならば、愛もそうかもしれない

<!--OPEN-->

<a id="jp-entrepreneur"></a>美は、起業家のエネルギーに近いのかもしれない。部の頭に置いたこの仮説に、pjdhiro は、こう添えています。

<strong>pjdhiro の見方：</strong>ならば、愛もそうかもしれない。

愛が起業家のエネルギーに近いなら、この結びは、読み物「[Love駆動開発と呼びたいもの β](love-driven-dev.html)」につながります。Love駆動開発は、人やプロジェクトを動かしているもの（駆動源）を、Love と呼びたいものと置いて、プロジェクトがどう進むかを見ています。このページの問いは、その駆動源の出てくる場の形を、ジュリア集合に見てみたものです。

このページは、`c` を Love と呼びたいものの重力と仮に置き、起業家の脳内の自己を一歩ごとに引き寄せるもの（駆動源）と見てきました。章「[c は、一歩ごとに同じだけ引き寄せる](#jp-drift)」で、エフェクチュエーションの論では起業家を動かすものは謎のまま残っている、という pjdhiro の見方に触れました。

この部の仮説は、その謎の所に、美・神・愛と同じものを置いてみる見方です。起業家が何かに惹きつけられて動き出すとき、その惹きつけるものは、美しいものに心を惹かれるときと同じものかもしれない。結びは、そう読めます。

章「[駆動源と場は、別々のものではないのか](#jp-idea)」の問いの筋の「体感では神・美・愛のようなもので駆動する」は、この結びを、起業家の体感の側から言ったものとして読めます。

<!--TURN-->美の側から、問いに近寄りました。次は、pjdhiro が当初に思い描いていた形から、同じ式をもう一度読みます。<!--/TURN-->

<!--PART:第五部|当初の直感から、もう一度読む-->

<!--PARTLEAD-->

<a id="jp-again"></a>第一部から第四部は、起業家の脳内の自己が一歩ずつ移っていく道（渦）を、起業家の心の歩みと見て仮説を置き、駆動源と場と美を探ってきました。その進み方は、pjdhiro が当初に思い描いていた形とは違っていて、pjdhiro には違和感がありました。

第五部では、その違和感から、同じ式 `z → z² + c` をもう一度読みます。はじめに骨組みと結論を置き、そのあとで、骨組みの行を一つずつ確かめます。

<!--/PARTLEAD-->

## 当初の直感と、そこから組み直した骨組み

<!--OPEN-->

<a id="jp-intuition"></a>第三部の図「前へは渦、遡ると境目」を見たあと、pjdhiro は、図を描く前に思い描いていた形を、こう話しました。

<strong>pjdhiro の見方：</strong>私は当初、発散して飛び散ったエネルギー以外の収束、という感じのものになるんだろうと思っていました。淘汰やサバイブのようなものです。それのルーツとして、性交時の射精のエネルギーのジュリア集合のようなポテンシャルから、収束的に一点が卵子に到達するような。我々は死に向かって、自己という脳のエネルギーをほとばしるように拡散させながら生きるのだろうと。ギリギリ自我として、昨日の自分が、さも今日の自分と同じであるかのように感じながら。体の細胞も水分も、自我を構成する身体や脳神経や信号やいろいろなものを入れ替えながら、「私」という一点をギリギリ保つような。そういうエネルギーを拡散させる生き物として記述したかったんだと思います。

そのうえで、pjdhiro は、こう添えています。

<strong>pjdhiro の見方：</strong>まだ、その直感は残していますが、今回は、そうではない方向に Claude と進みました。私のコントロールというより、Claude の理解がそうだったように思います。

### 骨組みの一文と、式の所ごとの表

この直感の側から、たくさんの点をいっせいに前へ打って式を読み直し、まとめたのが、次の骨組みの一文です。Claude が書き、pjdhiro がしっくりくると答えた一文です。

<div class="reader-lead" id="jp-spine"><span class="reader-lead__label">骨組みの一文</span>
自己という脳のエネルギーは、一歩ごとに平面いっぱいへ放たれる。ある半径の円を超えたものは発散して残らず、内側に落ちたものは、届かない一点へ回りながら寄っていく。

その一点は、重力のように一定の Love（<code>c</code>）が作り出した、届かないけど惹かれる Love で、臍の緒の先の母のように、確かめようのない他者なのかもしれない。原点（0）から打った道も、その一点へ向かう。

散らず、縮まず、残り続けられるのは、その一点を囲む縁にあったものだけで、ありえた <code>c</code> がいろいろあると、その縁の点が重なって、半径 2 の円の中に雲を形作る。

その雲のような円が「私」なのかもしれない。縁は <code>c</code> が作り出したものであり、同時に、くり返しても在り続け、<code>z</code> を生み出す場所でもあり、そのどの点のすぐ隣からも、一点へつながる道が出ている。
</div>

<a id="jp-spine-table"></a>この一文の骨組みを、式の所ごとに並べます。真ん中の列は直感への当てはめで、仮に置いたものです。右の列は、式で確かなことです。

<div class="tablefit cols-3">

| 式の所 | 直感への当てはめ（仮） | 式で確かなこと |
|---|---|---|
| `z`（出発点の雲の一つひとつの点） | 脳内の自己たち。エネルギーの粒で、可能性 | 平面の上の一点 |
| 出発点の雲 | 初期値。そもそもの場。本当の意味での場のような、宇宙の場のようなもの（海の比喩では海）かもしれない。射精のエネルギーの像は、直感のルーツのたとえで、出発点の雲の名ではない | ばらばらの初期値。どこから放ってもよい |
| 一歩 `z → z² + c` | 前へ、死に向かって。遡らない | 一方向のくり返し |
| 半径の円を超える | 発散。残らないエネルギー。淘汰 | 半径 2 は、大きさが 2 以下のどの `c` にも使える線引き。円いっぱいに放つと、84% が超える。この `c` で残る点が届くのは、計算した範囲では、原点から 1.41 ほどまで（1.47 を超えたものは戻らない） |
| `c` | Love のうち、重力のように一定の力。一定なのは一歩ごとに同じだけ足す働き方で、値は一つに決まらない | 一歩ごとに、同じだけ足される。一点の位置と縁の形を、まとめて決める |
| 内側の一点 | Love のうち、届かないけど惹かれる、焦がれる力。北極星やブラックホールのようなもの。臍の緒の先の母のような他者性、間主観性 | 一歩で自分に戻る、動かない点（`f(z*) = z*`）。内側のものはみな寄るが、ほとんどは有限の歩では届かない |
| 内側の点の軌跡の渦 | 私でないものが、届かない他者（一点）へ寄っていく形。「私」が保たれる形ではない | 回りながら縮み、一点の周りに留まらない（一点から 0.25 の点は、200 歩で 0.0005） |
| 0 | 何を指すかは、まだ解釈しない | `z` と `−z` が一つに畳まれる点。ここから打った道は、必ず一点へ寄る |
| 縁（ジュリア集合） | 揺らぎ・縁。神や美を感じるかもしれない所。ギリギリ。`c` が作り出したものであり、`z` を生み出す場所（逆写像）でもある | `c` だけで決まり、散る集まりと寄る集まりの共通の境。一歩でも遡りでも、縁は縁のまま |
| 縁の点 | 円の雲を、散らず縮まずに形作り続けられる点。入れ替えながら、ギリギリ保たれる | 点は一歩ごとに入れ替わり、一点に近づかないまま、縁という形だけが保たれる。一点を全方向から囲む |
| 縁が囲む内側（充填ジュリア集合） | 別のポテンシャル。一部は収束してしまう | くり返しても散らない点の集まり。その縁がジュリア集合。内側の点はみな一点へ寄り、縁の点は寄らない |
| `√`（遡る一段） | 縁の点から遡ると、一つ前の `z` が生まれる。縁は `z` を生み出す場所（逆写像）。そもそもの場（出発点の雲）とは別 | 一段遡ると `±√(z − c)` の二つ。縁の点から遡った点も縁の上にあり、遡りを重ねると縁の全体を埋める |
| 円の雲（ありえたいろいろな `c`・半径 2 の線の内） | 「私」かもしれないもの（広義の私。一つの `c` で描く範囲は狭義の私）。ありえたいろいろなパラメータ（`c`）の縁の点が重なって、半径 2 の線の内に、横に長い雲として形作る。一つの `z` がたどる軌跡ではなく、ありえた縁の重なり。円の外は宇宙・全体。一点に決まらず、確かめると一点に決まる（量子論の電子の雲と、同じ構造の可能性） | 一つの `c` の図には現れない。発散しない `c` をいろいろ取って縁を重ねると、雲は実軸の向きで 2、虚軸の向きで 1.2 ほどの横に長い形になる。半径 2 は雲が出られない線で、円に触れるのは `c = −2` の ±2 の二点だけ |

</div>

表の行が図のどこに当たるかを、見取り図に描き込みます。見取り図は、一つの `c` で見る図に、いろいろな `c` を重ねた円の雲を半透明で下に敷いた一枚です。円の雲は、いろいろな `c` を重ねたときにだけ現れます。

<figure class="glow-card reader-figure jp-fig" id="jp-mapfig">
<p class="jp-fig__title">見取り図：表の行は、図のどこに当たるか</p>
<div class="jp-fig__panel"><canvas id="jp-map-cv" width="560" height="560" aria-label="z → z² + c の平面。一つの c（黄金角）の図に、いろいろな c を重ねた円の雲を半透明で下に敷いた一枚。薄い灰の形が一つの c の充填ジュリア集合、その縁の紺の点がジュリア集合、灰の点線の円が残る点が届く範囲（半径 1.41）、赤が 0 から打った z の軌跡、金色の星が届かない一点、灰色の菱形が c。下に敷いた紺の点の雲は 400 の c の縁を重ねた、私かもしれない円の雲で、紺の点線の半径 2 の円の内に、横に長い形で収まる。円に触れるのは ±2 の二点だけ。その下に、同じ c の充填ジュリア集合を重ねた薄い灰の濃淡がある"></canvas></div>
<div class="jp-fig__group"><p class="jp-fig__glabel">一つの c（黄金角）で見る</p>
<div class="jp-fig__btns" role="group" aria-label="一つの c で見せるもの"><button type="button" data-map="all" aria-pressed="true">全部</button><button type="button" data-map="star" aria-pressed="false">届かない一点</button><button type="button" data-map="orbit" aria-pressed="false">z の軌跡（軌跡の渦）</button><button type="button" data-map="cloud" aria-pressed="false">縁（ジュリア集合）</button><button type="button" data-map="filled" aria-pressed="false">縁が囲む内側（充填ジュリア集合）</button><button type="button" data-map="c" aria-pressed="false">c</button><button type="button" data-map="reach" aria-pressed="false">残る点が届く範囲</button></div></div>
<div class="jp-fig__group"><p class="jp-fig__glabel">いろいろな c を重ねる</p>
<div class="jp-fig__btns" role="group" aria-label="いろいろな c を重ねて見せるもの"><button type="button" data-map="many" aria-pressed="false">私かもしれない円の雲（いろいろな c の縁）</button><button type="button" data-map="manyfilled" aria-pressed="false">いろいろな c の充填ジュリア集合</button></div></div>
<figcaption>式は <code>z → z² + c</code> です。<b>一つの c で見る</b>図の <code>c</code> は、黄金角の <code>c</code>（約 −0.378 + 0.562i）です。ボタンをクリックすると、その一つだけを濃く見せます。金色の星は、一歩で自分に戻る一点（約 −0.358 + 0.328i）で、表の行「内側の一点」です。赤は 0 から 300 歩打った <code>z</code> の軌跡で、回りながら星へ寄ります（表の行「内側の点の軌跡の渦」と「0」）。紺の点は縁（ジュリア集合）の上の点で、表の行「縁」と「縁の点」です。一つの点から一つ前の点を何度もたどって取りました。薄い灰の形は、縁が囲む内側（充填ジュリア集合）で、表の行「縁が囲む内側」です。点線の円は、この <code>c</code> で残る点が届く範囲で、原点から、計算した縁の点までのいちばん遠い距離（1.41）を半径にしました。灰色の菱形が <code>c</code> で、一歩ごとに足される一定の力を、0 からの向きとして点線で示しました。下に半透明で敷いた紺の点の雲は、<b>いろいろな c を重ねた</b>もので、マンデルブロ集合（0 から打った道が散らない <code>c</code> の集まり）を、500 歩までに散らなかったことで見積もり、そこから <code>c</code> を 400 取り、それぞれの縁の点を 300 ずつ重ねました。表の行「円の雲」です。雲は横に長く、取った点の範囲では、虚軸の向きで 1.2 ほどまでしか届きません。実軸の向きでは、<code>c = −2</code> のときの両端 ±2 まで届きます（図に重ねた 400 の <code>c</code> には <code>c = −2</code> が入っていないので、1.75 ほどまで）。紺の点線の円は半径 2 で、雲が出られない線です。円に触れるのは ±2 の二点だけです。その下の薄い灰の濃淡は、同じ 400 の <code>c</code> の充填ジュリア集合を重ねたもので、濃さは、その点を含む <code>c</code> の割合です。「全部」では二つを薄く敷き、ボタンを押すと、そのものだけを濃く見せます。文字の書き添えは、骨組みの表の当てはめ（仮）です。図はページの中の JavaScript で描きます（計算は Claude）。</figcaption>
</figure>

<div class="reader-lead"><span class="reader-lead__label">結論（仮）</span>
当初の直感の側から読むと、「私」は、ありえたいろいろなパラメータ（<code>c</code>）の縁の点が重なって、半径 2 の線の内に、横に長い雲として形作るもの（円の雲）なのかもしれません。一つの <code>c</code> で見ると、残り続けられるのは、円を超えて散ることと、一点へ縮むことのあいだの縁の点で、点は入れ替わり続けます。

縁が囲む一点は、重力のように一定の Love（<code>c</code>）が作り出した、届かないけど惹かれる Love なのかもしれません。一言でくくると、pjdhiro の言い方では「私が私と感じる存在は、Love と呼びたいものが描くジュリア集合のなにか」です。
</div>

### 海の比喩で言い直す

<a id="jp-sea"></a>この骨組みは、宇宙や物理の比喩（宇宙の場・北極星のような届かない一点・電子の雲）で書いています。同じ骨組みを、pjdhiro は、海の比喩で言い直す方が自分に近いと見ています。

<strong>pjdhiro の見方：</strong>北極星よりも渦がいい。渦を巻くのは、中心に何かがあるからかもしれないが、周辺に揺らぎがあるから、という視点が生まれるから。中心にあるのではなく、周囲にあるとしたい。発散と収束のあいだの雲というよりも、渦という方が私に近い。

海の比喩は、pjdhiro の論の基礎にある見方で、pjdhiro はこれを基本の視点にしています。「[創造の探索](../cs/#model-section)」は、創造を五つの段（場・波・縁・渦・束）で見ています。

- 場は、波が立つ前の、安定した海のような状態です。
- 波は、状況が変わり、差が分かれて向かい合うことです。
- 縁は、異質なものが出会い、ぶつかる境目です。
- 渦は、二つが見分けられるのに、一つであるかのようにまとまることです。
- 束は、新しい形として残る集まりで、それがまた次の場になります。

五つの段は、段階を踏んでいるようにも、同時に起きているようにも見えます。順番に進むとも、全部が同時並行だとも言い切れません。

この見方で、骨組みを言い直してみます。出発点の雲（宇宙の場）は、海に当たります。一歩ごとに放たれ、円を超えて散るものと残るものに分かれていくのは、波が立ち、差が分かれていくことに当たります。

縁（ジュリア集合）は、散る向きと寄る向きがぶつかる境目です。「私」（円の雲）は、海の比喩で言い直すと、縁の揺らぎに巻かれて立つ渦なのかもしれません。

カードの「発散と収束のあいだの雲」は、縁に残る点の雲のことで、円の雲のことではありません。渦を巻かせているのは、中心の一点ではなく、周りの揺らぎなのかもしれない、という読みです。

式で確かなことは、内側の点が寄っていく所（くり返しても外へ出ない所）の境が、散りも、その一点へ寄りもしない点が集まった縁であることと、寄っていく一点の位置も縁の形も `c` が決めることです。

渦の語には、二つの意味が重なります。一つは、第三部の図で見た、前へ打った点が回りながら一点へ寄る、見た目の形です（軌跡の渦）。

もう一つは、創造の五つの段の渦で、エネルギーが入っては出ていくあいだに保たれる形です。こちらは、プリゴジンが散逸構造と呼んだものに近い、と pjdhiro は見ています（「[調査の経緯](../cs/reader/research-history.html#仮説としての五段階)」）。

たとえば、蝋燭の炎は、蝋と空気が入り、熱と光と燃えたあとの気体が出ていくあいだだけ、同じ形で立ち続けます。中身は入れ替わり続け、形だけが保たれます。

当初の直感の「体の細胞も水分も、…いろいろなものを入れ替えながら、「私」という一点をギリギリ保つ」は、この炎のような渦に重なって見えます。「私」に当てる渦は、軌跡の渦ではなく、こちらの渦です。

三つの比喩は、同じ骨組みを、違う向きから照らしています。

<div class="tablefit cols-3">

| 比喩 | 見せること | 骨組みの何に当たるか |
|---|---|---|
| 宇宙や物理 | 全体と、届かない一点 | 円の外の宇宙・内側の一点・円の雲 |
| 海（創造の五つの段） | 周りの揺らぎが巻かせる渦 | 海（場）・散るものと残るものに分かれる（波）・縁・「私」（渦） |
| 蝋燭の炎（散逸構造） | エネルギーの出入りのあいだに保たれる形 | 放たれては散り、中身を入れ替えながら保たれる「私」 |

</div>

第一部から第四部は、境目を、起業家を駆るものが出てくる場と読み、美へ進みました。第五部は、同じ境目を、散ることと縮むことのあいだに残り、「私」かもしれない円の雲を形作り続ける点の居場所と読みます。同じ式の、二つの読みです。続く四つの章で、表の行のうち、円を超える・縁の点と円の雲・内側の一点・縁を、一つずつ確かめます。

<details><summary>詳しく — 当初の直感は、たくさんの点をいっせいに前へ打つ絵だった</summary>

第一部から第四部と違うのは、出発点の数と、打つ向きです。第三部は、0 という一つの出発点から前へ打った一本の道と、そこから遡る枝を主役にしました。直感が描いているのは、たくさんの出発点を、いっせいに前へ打つ絵に見えます。ほとんどは外へ散って残らず、残ったものが一点へ寄っていきます。向きも、遡る（来歴）でなく、前へ（死に向かって）です。

この絵は、第三部の畳みにある「よく見るジュリア集合の絵」の側です。平面の点を一つずつ出発点にして前へ打ち、遠くへ行くかどうかで塗り分けた絵でした。第一部から第四部が脇に置いた側に、直感の重心があったのではないか、と読んでみます。

出発点の雲は、式では、ばらばらの初期値です。pjdhiro は、それを「初期値や本当の意味での場のような、宇宙の場のようなもの」かもしれない、と見ています。カードの射精のエネルギーの像は、この直感のルーツとして出たたとえで、出発点の雲そのものの名ではありません。

`z` の置き方も、第二部と違います。第二部の章「[z の二乗は、脳内の自己と自己の掛け算](#jp-square)」は、`z` を、二つの自己が重なった一つの点（`z = a + b`）と置き、掛け合わさる分（`2ab`）は一つの `z` の中で起きると読みました。骨組みの表は、出発点の雲の一つひとつの点を脳内の自己たちと置いていて、点どうしは掛け合わさりません。

</details>

## 円を超えたものは散り、内側は一点へ縮む

<!--OPEN-->

<a id="jp-cast"></a><b>表の行「半径の円を超える」：発散。残らないエネルギー。淘汰。</b>式で発散と言うのは、原点からの距離が、ある半径の円（ここでは 2）を超えることです。半径 2 の円の中から一様に放つと、およそ 84% が円を超えて散り、16% が残ります。残ったものは、みな同じ一点へ寄っていきます。

下の図で、第三部と同じ黄金角の `c` を使い、たくさんの点をいっせいに前へ打ちます。

<figure class="glow-card reader-figure jp-fig" id="jp-castfig">
<p class="jp-fig__title">放って、散るものと残るもの：たくさんの点を、いっせいに前へ打つ</p>
<div class="jp-fig__grid jp-fig__grid--cast"><div class="jp-fig__panel"><p class="jp-fig__label">図をクリックすると、その周りに点の雲を放つ</p><canvas id="jp-cast-cv" width="520" height="520" aria-label="z → z² + c の平面に、半径 2 の円と、外へ出ずに残る所（薄い灰の形）が描かれている。放った点の雲を一歩ずつ前へ打つと、円を超えた点は薄くなって外へ消え、残った点は白い輪の一点の周りを回りながら寄る"></canvas></div></div>
<div class="jp-media" role="group" aria-label="再生の操作"><button type="button" id="jp-cast-reset" class="jp-media__icon" aria-label="同じ雲を放ち直す" title="同じ雲を放ち直す"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 5h2.4v14H6zM19 5v14L9 12z"/></svg></button><button type="button" id="jp-cast-play" class="jp-media__play" aria-pressed="false" aria-label="再生" title="再生・止める"><svg class="jp-media__on" viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5v14l11-7z"/></svg><svg class="jp-media__off" viewBox="0 0 24 24" aria-hidden="true"><path d="M7 5h3.6v14H7zM13.4 5H17v14h-3.6z"/></svg></button><button type="button" id="jp-cast-step" class="jp-media__word">一歩進める</button></div>
<p class="jp-fig__readout jp-fig__readout--pre" id="jp-cast-out">図はページの中の JavaScript で描きます。</p>
<div class="jp-fig__group"><p class="jp-fig__glabel">決まった所から放つ</p>
<div class="jp-fig__btns" role="group" aria-label="放つ所"><button type="button" data-cast="fill" aria-pressed="true">半径 2 の円いっぱいに放つ</button><button type="button" data-cast="edge" aria-pressed="false">縁の上の点だけを放つ</button><button type="button" data-cast="near" aria-pressed="false">縁のすぐそばから放つ</button><button type="button" data-cast="in" aria-pressed="false">内側から放つ</button><button type="button" data-cast="zero" aria-pressed="false">0 のすぐそばから放つ</button></div></div>
<div class="jp-fig__sliders">
<label class="jp-fig__slider"><span>クリックで放つ雲の大きさ（半径） <output for="jp-cast-r">0.080</output></span><input type="range" id="jp-cast-r" min="0.005" max="0.4" step="0.005" value="0.08"></label>
</div>
<figcaption>式は第三部と同じ <code>z → z² + c</code> で、<code>c</code> は黄金角の <code>c</code>（約 −0.378 + 0.562i）です。細い線の円は半径 2 で、これを超えた点を「散った」とし、薄くしながら外へ流します（半径 2 は、大きさが 2 以下のどの <code>c</code> にも使える線引きです）。薄い灰の形は、くり返しても半径 2 を超えない所（充填ジュリア集合）で、その縁がジュリア集合です。金色は残っている点、赤はそのうち一点（白い輪）の 0.01 以内に入った点です。縁の上の点は、1 から一つ前の点を 60 段たどって取った、縁のごく近くの点です（1 そのものは縁の上になく、4 歩で散ります）。計算の丸めの誤差も、縁の近くでは一歩ごとに大きくなるので、40 歩を過ぎると外れ始めます。式の上では、縁の点は縁に留まり続けます。計算は Claude。</figcaption>
</figure>

どれが残るかは、出発点の良し悪しでなく、`c` が先に決めた形の中にあったかどうかで決まります。善悪の判断なく、残るものと残らないものが分かれる所が、淘汰という語に近いのかもしれません。

<details><summary>詳しく — 残るものが寄る一点と、散るものの勢い</summary>

残ったものは、どこから出たものも、同じ一点（約 −0.358 + 0.328i）の周りを回りながら寄っていき、一点に近づくと、一歩ごとにほぼ 137.5° 回り、ほぼ 0.97 倍ずつ寄るようになります。この一点は、一歩で自分に戻る点（不動点）で、`z* = (1 − √(1 − 4c)) / 2` と、`c` だけで決まります。一点の近くでは、一歩ごとの回り方と寄り方も `c` で決まり、黄金角の `c` は、それが 137.5° と 0.97 倍になるように選んだ値です。寄り続けますが、ほとんどの点は、有限の歩で一点に着いて止まることはありません（一歩で着く `−z*` のような例外もあります）。

散るかどうかの目安に半径 2 を使うのは、`c` の大きさが 2 以下なら、どの `c` でも、2 を超えたものは戻らないからです（Claude の見積もり。章「[円の中に雲として残れるのは、縁にあったものだけ](#jp-cloud)」の畳み）。半径 2 は、絵を描くための線引きでもあります。一つの `c` で残る点は、それより内側にしか届きません。黄金角の `c` では、計算した縁の点は原点から 1.41 ほどまでの所にあり、1.47 を超えたものはもう戻りません。

外へ散るものの勢いは、数学では、グリーン関数と呼ばれる量で測れます。くり返しても遠くへ行かない所（充填ジュリア集合）の上ではちょうど 0 で、外の点では、一歩ごとに 2 倍になります。散るものは、加速しながら散っていきます。

出典：J. Milnor (1990) "[Dynamics in One Complex Variable: Introductory Lectures](https://arxiv.org/abs/math/9201272)"（arXiv の本文で照合済）。グリーン関数が充填ジュリア集合の上で 0 であることと、一歩ごとに次数（ここでは 2）倍になることは、§17 の補題 17.1 と、その前の定義（p.17-1）。割合と一点の位置、回り方と寄り方の数、1.41 と 1.46 は Claude が計算しました（1.41 は縁の点の原点からのいちばん遠い距離、1.46 は `|z|² − |c| > |z|` になる境の大きさで、詳しくは 1.463）。

</details>

<details><summary>詳しく — 図を見て、pjdhiro が三つに当てたこと</summary>

作業の途中で、放った点が散って残る図を見て、pjdhiro は、三つのものに、こう当ててみました。骨組みの一点・縁・円の雲の三つの行は、ここから育ちました。

<strong>pjdhiro の見方：</strong>寄っていく一点は、Love の引き寄せと感じるかもしれない。ジュリア集合の境が、場や揺らぎや縁と感じて、神や美を感じるかもしれない。一点のことではなく、複数の点の総合としての半径で描かれた範囲の円が、私なのかもしれない。

</details>

## 円の中に雲として残れるのは、縁にあったものだけ

<!--OPEN-->

<a id="jp-cloud"></a><b>表の行「縁の点」と「円の雲」：円の雲が「私」かもしれず、その雲を形作り続けられるのは、縁の点だけ。</b>式で確かなことは、縁（ジュリア集合）の上の点は、一歩で縁の上の点へ写るので、散りも、一点へ縮みもせず、縁に在り続けることです。ほとんどの点は一歩ごとに縁の上を動き（動かない点や、同じ所を回る点もあります）、点が入れ替わっても、縁という形が保たれます。

この行の円を、pjdhiro は、次のように言っています。

<strong>pjdhiro の見方：</strong>発散とは、ある半径の範囲の円を超えたことを指す。その円の範囲を雲のように構成できるのは、ジュリア集合の縁にあったものだけ。という意味です。

図の「縁の上の点だけを放つ」で確かめられます。外にあった点は円を超えて散り、内側にあった点は一点へ縮むので、残り続けるのは縁にあった点だけです。当初の直感の「体の細胞も水分も、…いろいろなものを入れ替えながら、「私」という一点をギリギリ保つ」は、点を入れ替えながら縁という形が保たれる、この性質に重なって見えます。

### 円の雲が現れるのは、c がいろいろあるから

一つの `c` の図には、円の雲は現れません。一つの `c` で残る点は、その `c` の縁の上にあり、黄金角の `c` では、計算した範囲で、原点から 1.41 ほどまでしか届きません。`c` を変えると、縁の形も、縁が囲む一点の位置も変わります。

見取り図の「私かもしれない円の雲（いろいろな c の縁）」は、500 歩までに発散しなかった `c` を 400 取り、それぞれの縁を重ねたものです。縁の点は、半径 2 の線の内に、横に長い雲を形作ります。

雲は、取った点の範囲では、実軸の向きで 2、45° の向きで 1.3〜1.4、虚軸の向きで 1.2 ほどまでしか届かず、半径 2 の円を埋めてはいません。円に触れるのは、`c = −2` の縁（−2 から 2 までの線分）の両端 ±2 の二点だけです。

半径 2 は、雲の形ではなく、雲が出られない線です。雲は、原点から 0.75〜1.25 のあたりで濃く、真ん中と外では薄くなります。

`c` を足さない式 `z → z²`（`c = 0`）では、原点から 1 より内の点はみな 0 へ寄り、1 より外の点はみな散ります。残り続けるのは半径 1 の円の上の点だけで、点は大きさ 1 のまま、一歩ごとに角度が二倍になって回ります。縁は入り組みも濃淡も無い一本の円で、雲にはなりません。

円の雲を、生き物と神経を調べる道具でも眺めてみたあと（下の寄り道）、`c` が何に当たりそうかを話していて、pjdhiro は、こう言いました。

<strong>pjdhiro の見方：</strong>生命の創造の理由とも言えそうな。c がないと、確率の雲のような半径 2 の円の私が埋め尽くせないよね。発散したもの以外の私になるための原因とも。生命の駆動源というより、生命になってしまう制約のようにも思う。

式でも、どの点が散らずに残るかは、出発点の良し悪しより先に、`c` が決めた形の中にあったかどうかで決まっていました（章「[円を超えたものは散り、内側は一点へ縮む](#jp-cast)」）。`c` は、外から「私」を押し動かす力というより、散らずに残るものの形を先に決めてしまう条件として働いている、と読めるのかもしれません。

### 一つの c の届く範囲と、雲の届く所

一つの `c` で残る点が届く範囲（1.41）と、いろいろな `c` の縁を重ねた雲が届く所（2）が別の大きさになると知って、pjdhiro は、こう言いました。

<strong>pjdhiro の見方：</strong>1.41 が狭義の私、2 が広義の私、とも言えそうな輪郭の曖昧さに思えました。発散と収束は、きっちりとした線引きが難しいのだと思います。…量子論というより、確率的なことなのだろうと。

一つの `c` では、どの点が散り、どの点が残るかは、出発点で決まっています。その境はくっきりしていますが、どこまでも細かく入り組んでいます。

`c` をいろいろ取ると、ある所の点が散らずに残るかどうかは、`c` によって変わります。見取り図の「いろいろな c の充填ジュリア集合」の濃さは、`c` を一様に取ったとき、その所の点が散らずに残る割合です。原点の近くではほぼ必ず残り、外へ行くほど残りにくくなります。

これは、縁が囲む内側（表の行「縁が囲む内側」の、別のポテンシャル）の濃さです。円の雲の濃淡は、それとは別で、ありえた `c` の縁の点が、その所に重なる濃さです。

原点から 0.75〜1.25 のあたりで濃く、真ん中と外では薄くなります。pjdhiro の言う確率は、こちらの、ありえた縁の重なりとして読めるのかもしれません。

<details><summary>詳しく — いろいろな c を重ねた数と、半径 2</summary>

`c` は、マンデルブロ集合（0 から打った道が散らない `c` の集まり）を、500 歩までに散らなかったことで見積もり、その中から、同じ広さには同じ数だけ入るように 400 取りました。もっと長く打つと散る `c` も、わずかに混じりえます。それぞれの縁の点を 300 ずつ取って重ねると、原点から 1.5 を超える所まで縁が届く `c` は 400 のうち 48、1.75 を超えるのは 1 つで、2 に届くものはありません。2 に届くのは、`c = −2` のときの縁（実軸の −2 から 2 までの線分）の両端 ±2 だけです。

縁でなく、縁が囲む内側まで含めた集まり（充填ジュリア集合）を同じ 400 の `c` で重ねると、真ん中が濃く、外ほど薄くなります。その点を含む `c` の割合は、原点から 0.5 まででは 94%、1〜1.25 では 13%、1.5〜1.75 では 0.04% です。見取り図の「いろいろな c の充填ジュリア集合」は、この濃さです。どちらも、半径 2 の円の中に収まります。

半径 2 には、二つの面があります。一つは、絵を描くための線引きです。よく見るジュリア集合の絵は、点を前へ打ち、十分大きな円から出たら散ったとして塗り分けます（講義録 付録 G・p.G-1）。もう一つは、`c` の大きさが 2 以下なら、どの `c` でも、原点から 2 を超えたものは戻らない、という見積もりです。`|z| > 2` で `|c| ≤ 2` なら、`|z² + c| ≥ |z|² − |c| ≥ |z|² − |z| = |z|(|z| − 1)` で、一歩ごとに `|z| − 1`（1 より大きい）倍以上に遠ざかります（Claude の計算。同じ形の見積もりは講義録の補題 8.7 の証明・p.8-8）。だから、いろいろな `c` の残る点は、半径 2 の線の外へは出ません。線に触れるのは ±2 の二点だけです。`|z| = 2` なら `|z² + c| ≥ 4 − |c| ≥ 2` で、等しくなるのは `|c| = 2` で `c = −z²` の向きのときだけです。マンデルブロ集合の中で `|c| = 2` なのは `c = −2` だけです（Claude の計算）。

出典：J. Milnor (1990) "[Dynamics in One Complex Variable: Introductory Lectures](https://arxiv.org/abs/math/9201272)"（arXiv の本文で照合済）。描き方は付録 G（p.G-1）。数は Claude が計算しました（`c` の取り方と、点の取り方は、見取り図と同じ）。

</details>

<details><summary>詳しく — Love の値の場と、つながった私</summary>

第二部の章「[c は、一歩ごとに同じだけ引き寄せる](#jp-drift)」は、`c` の値は一つに決まらず、`c` の地図（マンデルブロ集合）の全体が、Love と呼びたいものの取りうる値の場だ、と置きました。その場の中で `c` を変えると縁がどう変わるかを、三つの所で確かめました。

一つ目は、狭義の私の大きさです。一つの `c` の縁が原点から届くいちばん遠い距離は、`c` ごとに違います。マンデルブロ集合から `c` を同じ広さに同じ数だけ 3000 取って測ると、いちばん小さいのは `c = 0` の 1（縁は半径 1 の円）、いちばん大きいのは `c = −2` の 2（縁は −2 から 2 までの線分）です。真ん中の値は 1.32 で、八割が 1.14〜1.60 に入ります。黄金角の `c` の 1.41 は、その中の一つの値です。`c = −1` では 1.618（黄金比）になります。狭義の私の輪郭は、Love の値によって 1 から 2 まで変わるのかもしれません。

二つ目は、縁がひとつながりでいられる `c` の幅です。0 から打った道が散らなければ、縁も、縁を含めた内側（充填ジュリア集合）もひとつながりになります。散れば、どちらも数えきれないかけらに分かれます（ファトゥとジュリアによる。講義録の定理 17.3）。0 から打った道が散らない `c` の集まりがマンデルブロ集合なので、つながった縁を保てる `c` は、ちょうどマンデルブロ集合です。その中でも、表の行「内側の一点」がそのまま成り立つのは、面積で 78% ほどの本体（主カーディオイド）です（本体の縁の上には、`c` = 1/4 のように、同じく一点へ寄るものもあります）。13% ほどでは、内側の点は二つの点を交互に回りながら寄り、残りの多くでは三つ以上の点を回ります。マンデルブロ集合の縁の上の `c` には、`c = i` のように、縁が囲む内側が無く、縁だけが在るものもあれば、`c = 1/4` のように、内側の在るものもあります。式の上では、「つながった私が在る」ことと、「Love の値がマンデルブロ集合の中にある」ことが、同じ条件になっています。Love の値の場の八割ほどでは、「私」は一つの届かない他者を囲み、残りでは、いくつかの他者を順に回って囲む、と読めるのかもしれません。

三つ目は、`c` が一歩ごとに動くときです。章「[円の雲の「私」は、起業家に限らないのかもしれない](#jp-general)」の畳みでは、`c` を動かすと、一つの `c` の縁にいた点は縁に留まれないことを確かめました。黄金角の `c` の周りで、半径 0.002 の中で一歩ごとに `c` を取り直して打つと、一つの `c` の縁の点 2000 のうち、25 歩で 1296 が散ります。一方、同じ `c` の並びに合わせて、25 歩目の縁の点から並びを逆にたどって取った点（動く縁の点）2000 は、散るものも一点へ縮むものも 0 で、原点からの平均の距離 1.04 を保ちました。`c` を半径 0.1 まで動かしても同じです。数学でも、`c` の並びごとに縁（ジュリア集合）が定義され、くり返しで縁は縁へ写ります（Brück 2001）。どの `c` も大きさ 1/4 以下なら、その縁はひとつながりです。`c` が動いても、それに合わせて動く縁にいる点は、次の縁へ写り続けるので、散りません。計算した 25 歩のあいだは、一点へ縮むものもありませんでした。「私」は、決まった形を保つのでなく、動く `c` に合わせて形を変えながら、散らず縮まずにいるのかもしれません。

出典：J. Milnor (1990) "[Dynamics in One Complex Variable: Introductory Lectures](https://arxiv.org/abs/math/9201272)"（arXiv の本文で照合済）。縁と内側がひとつながりか、数えきれないかけらに分かれるかの二つしかないことは定理 17.3（p.17-2）。R. Brück (2001) "[Geometric properties of Julia sets of the composition of polynomials of the form z² + c_n](https://doi.org/10.2140/pjm.2001.198.347)", *Pacific Journal of Mathematics* 198(2), 347–372（[MSP の公開 PDF](https://msp.org/pjm/2001/198-2/pjm-v198-n2-p06-s.pdf) の本文で照合済）。`c` の並びの縁の定義は p.347、縁が縁へ写ることは p.348、大きさ 1/4 以下でひとつながりになることは p.351（ほかの論文の結果として引かれています）。数は Claude が計算しました。`c` は、マンデルブロ集合の中から同じ広さに同じ数だけ取りました（狭義の私は 3000、内側の分かれは 2 万）。内側の分かれは、0 から 4000 歩打ったあと、64 歩以内に元へ戻る歩数で数えました。

</details>

<details><summary>詳しく — 縁の点は縁に留まり、内側の点は一点へ縮む</summary>

ジュリア集合は、一歩で自分自身へ写り、一段遡っても自分自身に戻ります（完全に不変）。だから、縁の上の点は、前へ打っても縁の上に留まります。くり返しても遠くへ行かない点の集まり（充填ジュリア集合）の縁が、ジュリア集合です。

縁の上の 4000 点を前へ打つと、40 歩のあいだ、雲の大きさは 1.07 ほどのまま変わらず、一点へ寄るものは一つもありません。内側の半径 0.2 の雲は、200 歩で大きさ 0.0003 ほどになり、雲として残りません。

出典：J. Milnor (1990) "[Dynamics in One Complex Variable: Introductory Lectures](https://arxiv.org/abs/math/9201272)"（arXiv の本文で照合済）。ジュリア集合が完全に不変であることは補題 3.1（p.3-1）、充填ジュリア集合の縁であることは補題 17.1（p.17-1）。数は Claude が計算しました。

</details>

<details><summary>詳しく — 表の行「内側の点の軌跡の渦」：軌跡の渦は、私でないものが一点へ寄る形</summary>

当初の直感の側から読み始めたとき、Claude は、「入れ替わりながら同じ私」を、内側の点が一点の周りを回る渦に当てていました。pjdhiro は、そこに違和感があると言いました。

式では、内側の点は一点の周りに居続けず、縮んでいきます。一点から 0.25 の所にある点は、10 歩で 0.19、50 歩で 0.05、100 歩で 0.011、200 歩で 0.0005 と、回りながら縮みます。縁の上の点は、一点から 0.3〜1.9 ほどのあいだに在り続け、その一点へは寄りません。ほとんどの点は、そのあいだを不規則に跳び続けます。入れ替わりながら保たれるのは、縁の点のほうです。内側の軌跡の渦は、私でないものが一点へ寄っていく形、と読めそうです。

第三部では、前へ打った渦を、「[創造の探索](../cs/)」が五つの段に置く渦かもしれない、と読みました。同じ渦に、二つの読みが並びます。

</details>

<details><summary>寄り道 — 円の雲と、量子論の似て見える所</summary>

円の雲を「私」と読んだあと、pjdhiro は、こう言いました。

<strong>pjdhiro の見方：</strong>この雲のような円が私で、それは量子論と似てる。

量子論は、ここでは論拠でなく、似て見えるものとして置きます。それでも、同じ構造をしている可能性は持っておきます。その理由を、pjdhiro はこう言っています。

<strong>pjdhiro の見方：</strong>宇宙という同じ対象を扱っていること、数学や検知する信号というツールを使っていること、の 2 点で、切り取り方は似てくるはずなんだ。

似て見える所は三つあります。量子論の側は、教科書の説明を Claude がまとめたものです。

- 電子の雲：原子の中の電子は、核の周りを回る一つの点としてでなく、どこに見つかりやすいかの広がり（雲）として描かれます。雲の形は、核が作るポテンシャルと、電子の状態で決まります。円の雲も、一点に縮まず、半径 2 の円の外へも出ない広がりです。
- どこにいるかが一つに決まらない：量子論の粒は、確かめるまで、一か所にいるとは言えない広がりとして扱われます。雲としての「私」も、雲のどの点が私か、とは言えません。
- 確かめると一点に決まる：確かめると、広がりは一点の結果になります。縁のすぐそばでは、ほんの少しの違いで、散るか寄るかの一つに決まります。

</details>

<details><summary>寄り道 — 円の雲と、生き物と神経の似て見える所</summary>

円の雲を形作る縁の点は、一歩ごとに入れ替わり、縁という形だけが保たれます。一点に寄って落ち着くこともありません。生き物と神経を調べる道具でも、似た形が描かれてきました。ここでも、論拠でなく、同じものを違う道具で眺めたものとして置きます。時間の大きさがまったく違うので、二つを分けて並べます。

体の物の入れ替わり（日や週の大きさの時間）では、二つの書き手が似た形を描いています。

- シェーンハイマー（1942）は、燃料だけでなく体の構造の物まで、速い流れの定常状態にある、と書きました。たとえに引いたのは軍の連隊です。人は入っては去り、顔ぶれは変わり続けますが、連隊の大きさと組み立ては保たれます。
- トンプソン（2004）は、生き物はどの瞬間にも自分の物の成り立ちに縛られないが、同じ理由で変わらなければならない、止まることは死だから、と書きました。

縁の点が入れ替わりながら縁という形が保たれることと、同じ向きを向いて見えます。

神経の微細な瞬間（ミリ秒から秒の大きさの時間）では、ヴァレラ（1999）が、脳と振る舞いには止まって留まる状態は無い、と書きました。系は一つの所に留まらず、「近づき、触れ、滑り去る（approaches, touches and slips away）」動きの中にある、と言います。ヴァレラは、一点へ寄って落ち着く所で脳の動きを描く模型を退けています。内側の点は一点へ寄り、縁のほとんどの点は散りも縮みもせずに跳び続ける、という式の形と、向きが似ています。ただ、これは今この瞬間の意識の動きの話で、円の雲の「私」とは時間の大きさが違います。

似て見えない所もあります。体の入れ替わりは、食べ物が入り、排出が出ていく流れに支えられています。式の縁は、一歩でも遡りでも縁へ写るだけで、外から縁に加わる点も、縁から外へ出ていく点もありません。物とエネルギーの出入りは、式の縁にはありません。

出典：R. Schoenheimer (1942) *The Dynamic State of Body Constituents*（Harvard University Press。[ウェルカム・コレクションの写し](https://wellcomecollection.org/works/ac5fuk72)。流れの定常状態は p.3、連隊のたとえは pp.64–65）。E. Thompson (2004) "Life and mind: From autopoiesis to neurophenomenology"（[doi:10.1023/B:PHEN.0000048936.73339.dd](https://doi.org/10.1023/B:PHEN.0000048936.73339.dd)。[著者のサイトの写し](https://web.archive.org/web/20240507113058/https://evanthompson.me/wp-content/uploads/2012/11/pcs-life-and-mind.pdf)の p.389）。F. J. Varela (1999) "The Specious Present: A Neurophenomenology of Time Consciousness"（*Naturalizing Phenomenology*, Stanford University Press。[ヴァレラの研究室の HTML 版](https://web.archive.org/web/20011107173736/http://www.ccr.jussieu.fr:80/varela/human_consciousness/article02.html)の §V.3・§VI.2）。訳は Claude の訳です。

</details>

## 内側の一点は、届かないけど惹かれる Love かもしれない

<!--OPEN-->

<a id="jp-star"></a><b>表の行「内側の一点」と「`c`」：一点は、Love のうち、届かないけど惹かれる力。`c` は、Love のうち、重力のように一定の力。</b>式で確かなことは、一点の位置は `c` だけで決まり、内側のものはみな寄るのに、ほとんどは有限の歩では届かないことです（一歩で着く `−z*` のような例外もあります）。

この二つの行は、pjdhiro の次の言葉から置きました。

<strong>pjdhiro の見方：</strong>c は、Love のうち、重力のように一定の力。一点は、Love のうち、届かないけど惹かれる、焦がれる力。北極星のようなものかもしれないし、ブラックホールのようなものかもしれない。中心は確かめようがない。ウロボロスのような、見る私と見られる私が融合する時に感じる、頭頂から臍の緒のようにつながっているかのような他者性のことかもしれない。間主観性や母と解釈して進めるのが良いかもしれない。

`c` は一点を作るものですが、一点は `c` そのものではありません。重力のように一定の力が、届かない一点を作り出している、という関係になっていそうです。

海の比喩で言い直すと、この一点は渦の目に当たるのかもしれません。渦の目は、そこに何かが在って水を引いているのではなく、周りの流れが巻いて、静かに見えている所、とたとえられます。式でも、一点は、一歩の動きがちょうど 0 になる所で、そこから引く力が出ているわけではありません。どの点も、同じ一歩（二乗して `c` を足す）で動いています。

<details><summary>詳しく — 表の行「0」：0 から打った道は、必ず一点へ寄る</summary>

一歩は、`z` と `−z` を同じ所へ送ります。その二つがちょうど一つに重なる点（臨界点）が 0 で、二次式 `z² + c` では 0 だけです。引き寄せる点があるとき、その点へ寄るものの集まり（盆地）は、少なくとも一つの臨界点を含みます。だから、0 から打った道は、その一点へ寄ります。黄金角の `c` では、0 から 188 歩で一点の 0.001 以内に入ります。第三部の赤い渦は、この道です。

出典：J. Milnor (1990) "[Dynamics in One Complex Variable: Introductory Lectures](https://arxiv.org/abs/math/9201272)"（arXiv の本文で照合済）。定理 6.6（p.6-4）。188 歩の数は Claude が計算しました。

</details>

<details><summary>詳しく — 北極星と、臍の緒の先の母</summary>

pjdhiro は、この一点の解釈を、はじめ「一点によっていくことの解釈はわからない。ブラックホールのようなものかもしれないし、私を構成する主要な点かもしれない」と抱えていました。一点は、名のとおり動かない点（不動点）で、北極星に近い形をしています。

臍の緒のたとえは、pjdhiro が、メタ認知の先で感じた安定を言うときに使ってきたものです（「[Love駆動開発：Love と呼びたいもの](ldd-love.html#ldd-love-umbilical)」の「確かめずにつながっている安定」）。そこで pjdhiro は、「そもそも母がいることを胎児は認識していないでしょう」とも言っています。「中心は確かめようがない」と、同じ形をしています。

</details>

## 縁は、作り出されたものであり、z を生み出す場所でもある

<!--OPEN-->

<a id="jp-field-made"></a><b>表の行「縁」と「`√`」：`c` が作り出したものであり、`z` を生み出す場所（逆写像）でもある。</b>式で確かなことは、縁の形が `c` だけで決まり、散る集まりと寄る集まりの共通の境であることと、一歩でも遡りでも縁は縁のまま在り続けることです。

pjdhiro は、縁が「場そのものか、場が作り出したものかは保留」と抱えていました。式で確かなことの二つの面を見て、pjdhiro は、どちらか一方でなく、両方が同時に成り立つ、を選びました。そのあと、場の語を、こう書き分けました。

<strong>pjdhiro の見方：</strong>逆写像は z を生み出す場所です。もう一つ、そもそもの場があります。混乱しがちなところです。

縁の場の面は、遡ると一つ前の `z` が生まれる所（逆写像）で、`z` を生み出す場所です。そもそもの場は、出発点の雲（宇宙の場、海の比喩では海）に当たります。

縁のどの点のすぐ隣にも、一点へ寄る点があります。縁の上の「私」は、一点にはけっして行かないのに、どこにいても、すぐ隣から一点へつながる道が出ています。「届かないけど惹かれる」と「臍の緒のようにつながっている」が、どちらもこの形になっているのではないでしょうか。

<details><summary>詳しく — 縁の二つの面を、式で確かめる</summary>

<div class="tablefit cols-2">

| 項目 | 中身 |
|---|---|
| 作り出されたものの面 | 縁の形は `c` だけで決まります。縁は、外へ散るものの集まりの境であり、内側の一点へ寄るものの集まりの境でもあります。散る向きと寄る向きの二つが出会う所として、`c` が作り出しています |
| `z` を生み出す場所の面 | 縁の点から一段遡ると、一つ前の `z` が二つ（`±√(z − c)`）生まれ、それも縁の上にあります。縁のどの一点から遡っても、遡りをくり返すと、生まれた点は、縁のどの点にもいくらでも近い所まで来ます。縁は一歩でも縁へ写り、点は入れ替わっても、縁という所はそのまま在ります |

</div>

外へ散るものの集まりの境であることは、ジュリア集合が充填ジュリア集合の縁である、ということです。内側の一点へ寄るものの集まりの境が、ジュリア集合に含まれること、さらに、その境がジュリア集合の全体になることは、講義録の定理と問題に書かれています（後者は、講義録では読者に解かせる問題として置かれた主張です）。縁のどの点の隣にも一点へ寄る点があるのは、この後者からです。縁のどの一点から遡っても縁の全体を埋め尽くすことは、第三部の図が縁を描くやり方でもあります。

出典：J. Milnor (1990) "[Dynamics in One Complex Variable: Introductory Lectures](https://arxiv.org/abs/math/9201272)"（arXiv の本文で照合済）。充填ジュリア集合の縁は補題 17.1（p.17-1）、盆地の境がジュリア集合に含まれることは定理 3.3（p.3-4）、盆地の全体の境がジュリア集合の全体であることは問題 3-2（p.3-6）、完全に不変であることは補題 3.1（p.3-1）、遡った点が縁の全体を埋めることは定理 3.9（p.3-6）。

</details>

<details><summary>寄り道 — 二つが結ばれて一緒に決まる所と、量子もつれ</summary>

縁のすぐそばでは、ほんの少しの違いで、散るか寄るかが決まり、決まった瞬間に、もう一方の可能性は無くなります。pjdhiro は、そこを「量子もつれのようなことかもしれない」と見ました。量子もつれは、二つの粒が離れていても、たとえば二つを同じ向きで測るとき、片方を確かめると、もう片方の結果まで決まる、と言われる関係です（教科書の説明を Claude がまとめたもの）。ここでも、量子論は似て見えるものとして置き、同じ構造をしている可能性は持っておきます。

式の中で、二つが結ばれて一緒に決まる所を探すと、二つ見つかります。一つは `z` と `−z` の組で、一歩で二つは同じ所へ送られるので（`f(−z) = f(z)`）、平面のどれほど離れた所にあっても、二つの行き先はいつも同じです。もう一つは、遡る二つの枝（`±√`）で、一つ前がどちらだったかを決めた瞬間に、もう一方は無くなります。決める前の二つは、半回転した同じ形の写し（☯）として、対で在ります。

この二つは、同じ一歩を、前から見たものと後ろから見たものです。前へ打つと、`z` と `−z` の二つが一つの所へ畳まれ、後ろへ遡ると、その一つが `+√` と `−√` の二つに開きます。畳まれる二つと、開く二つは、同じ対です。そして、この対がちょうど一つに重なる所が 0 で、そこから打った道は、届かない一点へ向かいます。

</details>

## 円の雲の「私」は、起業家に限らないのかもしれない

<!--OPEN-->

<a id="jp-general"></a><b>起業家に当てた式の所は、ほとんどそのまま人一般に通ります。そして、円の雲は、もともと一つの `c` の図には現れません。</b>第五部が読み直した当初の直感は、細胞も水分も脳神経も信号も入れ替えながら、「私」という一点をギリギリ保って生きる生き物の像で、はじめから起業家に限っていませんでした。

円の雲を「私」と読んだあと、pjdhiro は、これを起業家以外の人間一般に広げられるかを調べたい、と言いました。そのとき、円の雲の「私」を描いたことを「自我を客観視した努力」と呼び、その意味を、こう補っています。

<strong>pjdhiro の見方：</strong>私の客観視ということの意味を補足すると、私が感じたもの以外で、私に迫ろうと数学の枠で考えてみた、という意味でした。素朴体験とはちょっと違う、ジュリア集合に当てはめてみたということが。仮説は私の体感に合うように誘導してはいますが。

ジュリア集合の式は、感じたものとは別の道具で、私に迫るための一つの枠です。その枠を、起業家でない人に当てても、式の所の読みはほとんど変わりません。

`z` は脳内の自己たちで、`z²` は自己と自己の掛け算です。`c` は Love と呼びたいもので、一歩ごとに同じだけ足す働き方が一定で、値は一つに決まりません。

内側の一点は届かないけど惹かれる他者で、臍の緒の先の母のたとえは、起業家よりも、だれもが母から生まれる人一般の像に近いかもしれません。縁と縁の点、出発点の雲、円を超えて散ることも、起業家の言葉では書かれていませんでした。

### 読み替えが要るのは、一歩の中身

第一部と第二部は、一歩を、人に会い、気づき、約束する、のくり返しに当てました。人一般では、その一歩を、家族と暮らすこと・働くこと・学ぶことのような、人生の日々のくり返しへ広げます。式も、`c` が一歩ごとに同じだけ足される働き方も同じです。入れ子の深さ優先探索や、商いは飽きない、は、その一歩のくり返しが、起業家の場面でとくに見えやすく現れた形、と読めます。

### 円の雲は、一つの c の図には現れない

第二部の章「[c は、一歩ごとに同じだけ引き寄せる](#jp-drift)」は、一定なのは一歩ごとに同じだけ足す働き方で、`c` の値は一つに決まらない、と置きました。円の雲は、いろいろな `c` の縁を重ねたときにだけ現れ、一つの `c` の図には現れません。

一つの `c` で描くと、図に出るのは、一つの縁と、それが届く範囲（黄金角の `c` なら 1.41）までです。pjdhiro が「1.41 が狭義の私、2 が広義の私」と言った輪郭の曖昧さは、ここに当たります。一つの `c` で描く範囲が狭義の私、ありえた `c` の縁を重ねた円の雲が広義の私です。

いろいろな `c` は、ありえた `c` と読みます。円の雲は、一つの `z` がたどる軌跡ではなく、ありえた縁の重なりで、確率や可能性のようなものです。

<details><summary>詳しく — c が動くと、縁の点は保たれない</summary>

円の雲を、一つの `z` が `c` を変えながらたどる軌跡と読めないかを、式で確かめました。黄金角の `c` の縁の点 2000（一つ前の点を何度もたどって取ったもの）を前へ打つと、`c` を変えなければ、25 歩で散る点は 0 です（計算の丸めで、40 歩を過ぎると外れ始めます）。`c` を半径 0.002 の小さな円の上で、200 歩で一周するように動かすと、25 歩で 1298 が、そのあとにも 20 ほどが散り、残った 682 は、200 歩でみな一点の 0.05 以内に寄りました。半径 0.03 で動かしても、1244 が散り、残りは一点へ寄りました。このように `c` を動かすと、一つの `c` の縁にいた点は、縁に留まれませんでした。円の雲を、軌跡でなく、ありえた縁の重なりと読むのは、このためです。縁のほうを、動く `c` に合わせて動かしたときは、点は保たれます（章「[円の中に雲として残れるのは、縁にあったものだけ](#jp-cloud)」の畳み「詳しく — Love の値の場と、つながった私」）。数は Claude が計算しました。

</details>

### 駆動源の側へ返すと

この読みを、駆動源の側へ返すと、二つになります。一つは、起業家の事業も、家族を営むことも、知識に引き寄せられることも、同じ一歩の、違う `c` の現れと置けることです。起業家を駆るものを問うことは、そのまま、人が人生・家族・社会のプロジェクトに駆られることを問うことに広がります。

もう一つは、駆られていると私が感じる「私」は、一人の駆動源の中だけでは描けないのかもしれない、ということです。駆動源を一人の内側にだけ探すと、駆られる側の「私」が見えなくなります。

<details><summary>詳しく — 自我と自己の論を、違う道具として並べる</summary>

自我と自己については、昔から多くの論が、それぞれの道具で、私が私と感じるものを描いてきました。どれも同じものの一面を見ている、という見方で、円の雲の像の中に見つかる面を並べます。並べ方は、このページがしたものです。

<div class="tablefit cols-2">

| 論 | 円の雲の像の中に見つかる面 |
|---|---|
| ジェームズの me | me と mine の線は引きにくく、人の自己は「自分の」と呼びうるものの総和だと書きます。円の雲も、いろいろな `c` を重ねると、くっきりした縁でなく、濃い所と薄い所のある濃淡になります |
| ジェームズの同一性 | 同じ自分だという感じ（人格の同一性の感じ）は、似ていることと続いていることの感じから来て、それが感じられなくなると、同じ自分だという感じも無くなる、と書きます。縁の点が入れ替わっても、縁という形が保たれることと並びます |
| ウパニシャッドとシャンカラ | 見ることの見る者は見られず、「私」という思いも見られる側にある、と書きます。円の雲は描かれた図で、見る者は図の平面の上にいません |
| ユングの自我と自己 | 自我は意識の場の中心で、自己は無意識も含む全体の主体で、自我を包む、と書きます。円の雲は、自我よりも自己の側の広がりを描いているのかもしれません |
| クック＝グロイターの自我の発達 | 段ごとに、私と同一視するものの輪郭が広がり、後の段が前の段より良いのではない、と書きます。1.41 と 2 の輪郭の曖昧さと、形が似ています |
| デネットの語りの重心 | 自己は、重心のような抽象で、脳の中の一点ではない、と書きます。ただし自己を重心（中心）に置きます。円の雲の像は、中心（内側の一点）を「私」でなく、届かない他者に置きます |

</div>

中心を「私」でなく届かない他者に置くのは、この式で眺めたときの見え方で、このページの仮説の所です。

</details>

<details><summary>出典 — 自我と自己の論</summary>

- ジェームズ『心理学原理』（1890）第 10 章：[psychclassics の第 10 章](http://psychclassics.yorku.ca/James/Principles/prin10.htm)。me と mine の線は p.291、「自分の」と呼びうるものの総和は p.291、同一性の感じは pp.334–335。
- 『ブリハッド・アーラニヤカ・ウパニシャッド』3.4.2（見ることの見る者は見られない）、シャンカラ『ウパデーシャ・サーハスリー』韻文篇 15.16（「私」という思いも見られるもの）：どちらも GRETIL の原文で照合済（[ウパニシャッド](https://gretil.sub.uni-goettingen.de/gretil/1_sanskr/1_veda/4_upa/brupsb3u.htm)・[シャンカラ](https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_zaMkara-upadezasAhasrI.htm)）。
- C. G. Jung, *Psychological Types*（H. G. Baynes 訳, 1923）第 11 章「Definitions」の「Ego」：[Internet Archive](https://archive.org/details/psychological_types) p.540。
- S. R. Cook-Greuter (2013) *Nine Levels of Increasing Embrace in Ego Development*：[著者のサイトに置かれていた版の写し](https://web.archive.org/web/20140928135208/http://www.cook-greuter.com/Cook-Greuter%209%20levels%20paper%20new%201.1%2714%2097p%5B1%5D.pdf)。同一視の輪郭の広がりは p.16・p.51、後の段が良いのではないことは p.17・p.87。
- D. C. Dennett (1992) "The Self as a Center of Narrative Gravity"：[著者の写し](https://web.archive.org/web/20200818022302id_/https://ase.tufts.edu/cogstud/dennett/papers/selfctr.pdf)。自己は理論家の作りごと（写しの p.3）、脳の中に探すのは範疇の取り違え（写しの p.8）。

訳は Claude の訳です。

</details>

<!--TURN-->当初の直感の側から、骨組みの行を一つずつ確かめ、円の雲の「私」を人一般へ広げてみました。次は、同じ複素平面と単位円が出てくる素数の話に、足場があるかを、AI に考えてもらう入口を置きます。<!--/TURN-->

<!--PART:第六部（工事中）|AI に、リーマン予想で考えてもらう-->

<!--PARTFOLD:未推敲の本文を読む-->

<!--PARTLEAD-->
<a id="jp-riemann"></a>第五部までは、ジュリア集合の式だけで、起業家を駆るものを読んできました。第六部は、素数の波とジュリア集合の波を比べ、起業家を駆るものの読みに当ててみる入口です。続きは、AI に考えてもらうことを考えています。
<!--/PARTLEAD-->

## 素数と関係するなら、足場になるだろうか

<!--OPEN-->

<p class="reader-lead"><span class="reader-lead__label">工事中</span>この部は、考えを広げるための入口です。表の当てはめは、どれも仮に置いたものです。</p>

pjdhiro は、ジュリア集合を遡る一段（`√`）と、リーマン予想の実部 1/2 とが、関係していそうだと感じました。どちらも複素平面の話で、単位円らしいものが出てきて、1 が特別な点になるからです（実部 1/2 の線を写すと、単位円から 1 だけが抜けます。`c = 0` のジュリア集合は単位円で、1 を含みます）。そこから立ったのが、次の問いです。

<strong>pjdhiro の問い：</strong>素数と関係するなら、足場になるだろうか？

二つを波の性質で比べ、このページの駆動源の読みに当ててみます。まず、手がかりを三つ置きます。

- **リーマン予想がしようとしていること**：素数が、平均からどれだけ外れて並ぶかを言い当てること。リーマンは 1859 年に、ある数までの素数の個数を、ゼータ関数の零点で表す式を得ました。リーマン予想は、零点（自明でないもの）の実部がみな 1/2 だ、という予想です。それが正しいことは、素数の個数の、平均（`Li(x)`）からのずれが、`√x` に `log x` を掛けたくらいの大きさに収まることと同じです。
- **複素数**：実部が 1/2 の零点 `ρ = 1/2 + iγ` では、`x^ρ = √x · x^{iγ}` と分けられます。`√x` が大きさで、`x^{iγ}` は大きさ 1 のまま回る部分です。
- **単位円とステレオ投影**：実部が 1/2 の縦の線を `t = s/(s − 1)` で写すと、1 だけを除いた単位円になります。円から一点を抜いて線に開くのは、ステレオ投影と同じ形です。pjdhiro は以前、四元数のステレオ投影で、光を当てる一点だけは写らないことを、「ライトはライト自身を照らせない」とたとえています（記事「[対話：分かちがたい宇宙を分けてマージ：中心の無と盆踊り](https://uminomae.github.io/pjdhiro/2025-05-14-dimension/)」）。

三つの手がかりは、このページの式の中でも、同じ所に出てきます。`√` は 1/2 乗のことで、零点の実部 1/2 は、波の大きさ `√x` に出ています。ジュリア集合を遡る一段も、`c` の分を引いてから `√` を取ります。

`c = 0` なら、0 のほかから始めて遡りをくり返すと、大きさは 1 へ寄り、点は単位円に集まります。このページの `c` では、遡ると縁（ジュリア集合）の形が現れ（章「[ジュリア集合を、逆にたどる](#jp-back)」）、その縁は、外から見ると単位円を写したものです。

<details><summary>出典</summary>

出典：E. Bombieri "[Problems of the Millennium: the Riemann Hypothesis](https://www.claymath.org/wp-content/uploads/2022/05/riemann.pdf)"（Clay Mathematics Institute の問題の説明。本文で照合済）。リーマン予想の述べ方は p.1、素数の個数のずれとの同値は p.4。縁が単位円の写しになることは、J. Milnor (1990) "[Dynamics in One Complex Variable: Introductory Lectures](https://arxiv.org/abs/math/9201272)" の定理 17.3（p.17-2）と、系 17.4・定理 17.5（p.17-3）。`t = s/(s − 1)` の写しは Claude が計算しました。

</details>

## 素数の波と、ジュリア集合の波

<!--OPEN-->

<a id="jp-waves"></a>どちらにも、回る波があります。素数の側では、ゼータ関数の零点の一つひとつが、素数の並びに一つずつ波を足します。ジュリア集合の側では、一歩ごとに `z` が回ります。

二つの波を、性質ごとに並べます。どちらの列も、セルの一つひとつは式で確かなことです（素数の列は、リーマン予想が正しければ。行「規則の見え方」の零点の間隔は、リーマン予想とは別の、まだ証明されていない見立てです）。行の並べ方は、二つを比べるための当てはめです。

<div class="tablefit cols-3">

| 波の性質 | 素数の波 | ジュリア集合の波（このページの `c`） |
|---|---|---|
| 何が回るか | 零点 `1/2 + iγ` ごとに、`x^{iγ}` が回る | 一歩ごとに `z` が回る。一点の近くでは約 137.5°（黄金角）ずつ |
| 波の大きさ | 波ごとの強さは零点ごとに違うが、育ち方はどれも同じ `√x` の物差しで、`x^{iγ}` の部分は大きさ 1 のまま回る。`√x` の物差しで測ると、消える波も膨らむ波も無い | 場所で三つに分かれる。円の外では膨らんで散り、一点の近くでは 0.97 倍ずつ縮み、縁（ジュリア集合）の上だけ、外へ散る勢いが 0 のまま、散りも縮みもしない |
| 円の外 | 最初から無い。リーマン予想が外れれば（実部が 1/2 でない零点があれば）、ずれは `√x` に `log x` を掛けたくらいの幅に収まらなくなる。Bombieri は、素数の並びが大きく乱れる、と書いている | 在る。けれども、くり返すと外へ流されて残らない |
| 揺れの残り方 | 平均からのずれは、両方の向きに揺れ続け、消えない | 縁の上の点は、一点に近づかず、多くは不規則に跳び続ける（動かない点や、同じ所を回る点もある） |
| 規則の見え方 | 零点の間隔の並びは、無作為な行列の固有値の並びに近いと見られている | 縁の上の跳びは、外から見た角度では、一歩ごとに角度を倍にするだけになる |

</div>

並べると、二つの違いがはっきりします。リーマン予想が正しければ、素数は、全部の波が縁の上にいる系、と読めます。ジュリア集合は、縁が細く、ほとんどの点が散るか縮む系です。このページの `c` で、半径 2 の円いっぱいに点を放つと、84% が散りました（章「[円を超えたものは散り、内側は一点へ縮む](#jp-cast)」）。

ジュリア集合の中で、素数の波にいちばん近い所もあります。このページの `c` は、一点の周りを約 137.5°（黄金角）ずつ回り、0.97 倍ずつ寄る値でした。

この 0.97 を 1 にすると（`c` はおよそ −0.391 + 0.587i）、一点の近くの点は寄りも散りもせず、一点の周りを回り続けます。

これは、回転の角度が黄金比のように「割り切れにくい」とき、一点の周りに、ただ回り続ける円板（ジーゲル円板）ができる、という定理の例です。ただし、大きさがちょうど 1 のときだけで、少しでもずれると、一点の近くの点は、寄るか離れるかに変わります。

大きさが 1 でも、角度によっては円板ができません（`c = 1/4` など）。素数の波は、それがどの波でもずれない、と予想されている所が違います。

<details><summary>出典</summary>

E. Bombieri "[Problems of the Millennium: the Riemann Hypothesis](https://www.claymath.org/wp-content/uploads/2022/05/riemann.pdf)"（本文で照合済）。ずれが両方の向きに揺れ続けることと、外れた零点があれば素数の並びが大きく乱れることは p.4、零点の間隔の並びが無作為な行列の固有値の並びに近いと見られていることは p.9。J. Milnor (1990) "[Dynamics in One Complex Variable: Introductory Lectures](https://arxiv.org/abs/math/9201272)"（本文で照合済）。縁の上で、外へ散る勢いが 0 であること（グリーン関数が 0）は §17（p.17-1）、外から見た角度で倍にする動きになることは系 17.4・定理 17.5（p.17-3）、回り続ける円板は §8（p.8-2〜8-4）。0.97 を 1 にした `c` と、とどまる距離（一点から 0.25 の所に置いた点は、20 万歩のあいだ、一点から 0.2〜0.43 ほどの所にとどまった。置く向きで幅が変わる）は Claude が計算しました。

</details>

## 駆動源の側から、二つの波を読む

<!--OPEN-->

<a id="jp-waves-drive"></a>このページは、`c` を Love と呼びたいものの一定の力、`c` が作る届かない一点を、焦がれるように惹かれる Love、ありえたいろいろな `c` の縁が重なって半径 2 の線の内に形作る横に長い雲を「私」と読みました（第五部）。素数の波を並べると、その読みに、もう一つの見え方が足せるかもしれません。真ん中の列は第五部の読み、右の列は素数の側から当ててみた読み（仮）です。

<div class="tablefit cols-3">

| 所 | ジュリア集合の側の読み（第五部） | 素数の側から読むと（仮） |
|---|---|---|
| 試み・可能性 | 放った点のほとんどは散るか、一点へ縮む。残るのは縁にあったものだけ | リーマン予想が正しければ、外れる波が最初から無い。どの試みも、大きさを保ったまま鳴り続ける |
| 見込みからのずれ | 暴れる（散る）、消える（一点へ縮む）、鳴り続ける（縁に残る）の三つに分かれる | 鳴り続けるだけ。消えもしないが、暴れもしない |
| 駆動源 | `c` が先に形を決め、残るかどうかは、その形の中にあったかで決まる | 全部が円の上にあると予想されるが、なぜそうなのか（そもそも本当にそうか）は、まだ見えていない。見えない理由が、駆動源の側にあるのかもしれない |
| 隠れた向き | 認知し得ない成分（虚軸）が、見えないまま次の一歩を変える | 認知できる一本の向きだけで見ると不規則で、隠れた向きを足すと、重なった波として見えるのかもしれない |

</div>

### 次元が一つ足りないと、理由が見えない

この問いを考え始めたとき、pjdhiro は、波・単位円・次元の三つを挙げ、なかでも次元のことを、自分にとっていちばん大事だと言いました。表の最後の行の「隠れた向き」は、その次元のことです。

<strong>pjdhiro の見方：</strong>複素数が関係しているなら、波の性質と呼ばれるものが出る。それに加え、リーマン予想で実軸の１が特別な場合、単位円が関係しているかも。さらに大事なことは、次元が一つ少ない状態では解けないものがある（ステレオ投影）。ジュリア集合も素数も、次元が不足しているとなんのことかわからない。転じて、心理や社会現象にも、構造類似で何か導けるものがあるかもしれない。

数学では、次元が一つ足りないと、「解けない」というより、「なぜそうなるのかが見えない」ことが多くあります。このページの縁の点も、その一つです。縁の上のほとんどの点は、一点に近づかずに不規則に跳び続けます。

けれども、外から見た角度という、平面の図には描かれていない座標を一つ足すと、その跳びは、単位円の上で一歩ごとに角度を倍にするだけの動きになります（上の表の行「規則の見え方」）。規則は一行で書けます。それでも、角度を倍にし続けると、はじめのわずかな違いが一歩ごとに倍に広がるので、行き先は読めません。

素数の並びも、一本の数直線の上で見ると、不規則に見えます。複素数の向きを一つ足すと、回り続ける波の重なりとして見えてきます。

<details><summary>詳しく — 数直線の上では、理由なく壊れる式</summary>

たとえば、`1/(1 + x²)` という式を考えます。数直線の上では、`x²` は 0 以上なので、分母 `1 + x²` はいつも 1 以上で、式はどこでもなめらかです。ところが、この式を `1 − x² + x⁴ − x⁶ + …` と足し算の形に展開すると、`x` の大きさが 1 以上の所で使えなくなります。たとえば `x = 2` なら `1 − 4 + 16 − 64 + …` となり、足すほど暴れて、もとの値（1/5）に戻りません。数直線の上には、1 で壊れる理由が見当たりません。

理由は、`x` を平面の数（複素数）に広げると見えます。2 乗して −1 になる数 `i` と `−i` を入れると、`1 + i² = 1 − 1 = 0` となり、分母が 0 になります。分母が 0 の所では、式の値は限りなく大きくなり、式が壊れます。足し算の形の展開は、0 を中心に、いちばん近い「壊れる所」までの距離を半径とする円の中でしか使えません。`i` も `−i` も 0 から距離 1 の所にあるので、使える範囲は半径 1 の円の中です。数直線は、この円を −1 から 1 のところで横切っているので、数直線の上だけを見ていると、1 のところで、理由もなく急に壊れたように見えます。壊れる理由は、数直線の外、虚軸の向きにありました。

</details>

### 起業家の歩みも、向きを一つ足すと

この見方は、このページの第二部の見方とつながりそうです。pjdhiro は、起業家の歩みを、こう見ていました。

<strong>pjdhiro の見方：</strong>起業家自身を回転させる、とは、周囲から見ると、「人に会って決める」を繰り返す、のようなシンプルな繰り返しに見える。でもそれは、認知できるものとしてそうで、実際は認知し得ないものも含まれるし、その存在は言語化できずに、認知されるものだけが切り取られる。

起業家の歩みも、認知できる側だけで見ると、単純なくり返しか、不規則な寄り道に見えます。認知し得ない向きを一つ足すと、回りながら鳴り続ける波として見えてくるのかもしれません。縁の点と同じなら、その下の規則が見えたとしても、行き先までは読めないのかもしれません。

pjdhiro は、素数の波の不規則さと、ジュリア集合の縁のギリギリさを重ねて、起業家の歩みをこう見ています。

<strong>pjdhiro の見方：</strong>起業家は、一見、素数のような不規則さで、でも、虚軸の波の振幅を捉えながら、ギリギリのバランスで歩むのかもしれない。

外から見える起業家の歩みは、素数の並びのように不規則です。幼稚な寄り道や、行き当たりばったりのように見えることもあれば、同じことを愚直にくり返しているだけのように見えることもあります（第一部の「[商いは、飽きない](#jp-akinai)」）。

けれども、その下では、認知し得ない側（虚軸）の波の大きさを感じ取りながら歩いているのかもしれません。大きくなりすぎれば外へ散り、小さくなりすぎれば一点へ縮んでしまうので、その間の縁の上を、ギリギリのバランスで進んでいくことになります。


## 美と畏怖は、選ばれた所に現れるのか

<!--OPEN-->

<a id="jp-chosen"></a>ここまで見てきたジュリア集合の形は、どの `c` でも現れるわけではありません。第六部を読み返して、pjdhiro は、こう問いました。

<strong>pjdhiro の問い：</strong>そもそもジュリア集合には、暗黙的にジュリア集合が成り立つ場所が選ばれてますよね？無作為にランダムなら、カオスのないところもあるんじゃ？今回は黄金角のように、意図的に美や畏怖を感じるようなパラメーターが選ばれてますよね？

そのとおりで、このページの形は、二度選ばれています。

一度目は `c` です。半径 2 の円の中から `c` を無作為に選ぶと、およそ 88% では、ジュリア集合はひとつながりにならず、数え切れないほどの切れ切れの粉になります。ひとつながりの形になるのは、マンデルブロ集合に入る残りの 12% ほどだけです。

このページの `c` は、その中でも、本体（大きなハート形）の縁から 3% だけ内側の、細い帯に選ばれています（一点へ寄る速さが 0.97〜1 の帯で、ひとつながりの形になる `c` のうちの 6% ほど）。

回る角度も、ひまわりの種と同じ黄金角になるように選びました（第四部の章「[美は、恐ろしさの入り乱れたところから出るのか](#jp-awe)」）。帯の端の 1 は、章「[素数の波と、ジュリア集合の波](#jp-waves)」で見た、回り続ける円板ができる所で、素数の波にいちばん近い所でした。美しく、どこか畏れを感じる形が出たのは、選んだからでもあります。

二度目は、出発点です。`c` を決めても、平面の点を無作為に放てば、84% は外へ散り、残りは一点へ寄ります（第五部の章「[円を超えたものは散り、内側は一点へ縮む](#jp-cast)」）。

不規則な動き（カオス）が起きるのは、縁（ジュリア集合）の上だけです。このページの `c` では、縁には広さが無いので、無作為に放った点が縁にちょうど落ちることは、まずありません。無作為に選べば、カオスの無い所に落ちるのがふつうです。

このページは、`c` を Love と呼びたいものの力と読んできました。美と畏怖を感じる形が現れたのは、その力が、ひとつながりになるかならないかの境（マンデルブロ集合の縁）の近くに選ばれたからかもしれません。

マンデルブロ集合の美しさは境目にある、と論じた研究もあります（第四部の畳み「先行研究 — 惹きつけるものと、その場の形を書いた論」のサッコらの論文）。起業家を駆るものに当ててみると、美しく、畏れを感じさせる歩みは、どんな力からでも生まれるのではなく、散ってしまう力と、ただ一点へ寄る力の境に近い所からだけ生まれるのかもしれません。

そして、その所を選んだのは、形を美しいと感じる見る人の側でもあります。結び（章「[三つの星を結び、全体を感じる](#jp-close)」）の、星座の線は見る人が引く、と同じく、ここにも見る人の投影が入っています。

<details><summary>詳しく — c を無作為に選んだときの割合（計算）</summary>

半径 2 の円の中に、縦横 2000 の格子で点を置き（約 314 万点）、それぞれを `c` として、0 から 3000 歩打っても半径 2 を超えないものを、マンデルブロ集合に入る `c` と数えました。円の中の 12.0% が入りました（面積にしておよそ 1.51 で、知られている値と合います）。入った `c` のうち、本体（一歩で戻る点へ寄る `c`）は 78%、寄る速さが 0.97〜1 の細い帯は 6.1% でした。本体の面積はおよそ 1.178 で、式から出る 3π/8 と合います。数は Claude が計算しました。

`c` がマンデルブロ集合の外にあると、ジュリア集合は数え切れないほどの切れ切れになり、中にあると、ひとつながりになります。

出典：J. Milnor (1990) "[Dynamics in One Complex Variable: Introductory Lectures](https://arxiv.org/abs/math/9201272)"（本文で照合済）。ひとつながりか切れ切れかの分かれ目は定理 17.3（p.17-2）、マンデルブロ集合の定めは付録 F（p.F-1）。

</details>

### 素数は、選ばれずに縁にいる

ジュリア集合の美しさが、選ぶことから出ていたなら、素数ではどうでしょうか。素数について、pjdhiro は、こう見ています。

<strong>pjdhiro の見方：</strong>素数は美しさと畏怖の定義かもしれない。神のように不思議な存在として感じるかもしれない。いずれにせよ、テーマである神や美と関係するかもしれない。

素数には、選べるつまみがありません。`c` も出発点も無く、素数は、はじめから決まっています。それでも、ゼータ関数の式には、`s` と `1 − s` を入れ替えても、決まった掛け算の分を除いて同じ形に戻る対称があり（関数等式）、実部 1/2 の線は、その対称の鏡の線です。リーマン予想は、零点（自明でないもの）がみな、その鏡の線の上にある、という予想です。

ジュリア集合では、美しい縁は、見る人が `c` を選び、点を縁に置いて、はじめて見えました。素数では、誰も選んでいないのに、縁（鏡の線）が式の対称からはじめから決まっていて、零点はそこに並んでいるように見えます（リーマン予想が正しければ、全部が）。選ばずに縁にいる、という所が、選んで縁を探すジュリア集合と違い、神のように不思議な存在と感じられる所なのかもしれません。

第四部は、ジュリア集合の形に、美しさと恐ろしさを同時に感じる所から、神・愛・美の場を探しました。第六部で見えてきたのは、その形が現れるのが、選ばれた縁だったことと、素数では、その縁が選ばれずに在ることです。では、起業家を駆る力は、どこに置かれているのか。ここは、問いのまま置きます。

<details><summary>詳しく — ゼータ関数の対称（関数等式）</summary>

ゼータ関数 `ζ(s)` には、`s` を `1 − s` に替えても、決まった掛け算の分を除いて同じ値に戻る、という式があります（関数等式）。`s` を `1 − s` に替えると、実部 `σ` は `1 − σ` に移ります。実部がちょうど 1/2 の線は、線としては自分自身に移りますが、線の上の点は上下に入れ替わり、点として動かないのは `s = 1/2` だけです。さらに虚部の符号を替えた `1 − s̄`（`s̄` は `s` の虚部の符号を替えた数）に移すと、実部 1/2 の線の上の点だけが、一つずつ動きません。その意味で、この線が対称の鏡になります。

出典：E. Bombieri "[Problems of the Millennium: the Riemann Hypothesis](https://www.claymath.org/wp-content/uploads/2022/05/riemann.pdf)"（本文で照合済）。関数等式は p.1 の式 (1)。

</details>

<!--TURN-->素数の波とジュリア集合の波を比べ、駆動源の読みに当て、美と畏怖が選ばれた所に現れることを見ました。最後に、第五部までの二つの読みを重ねて、冒頭の問いに答えます。<!--/TURN-->



<!--PART:結び-->

## 三つの星を結び、全体を感じる

<!--OPEN-->

<a id="jp-close"></a>このページは、同じ式 `z → z² + c` を打った点を、二通りに眺めてきました。第一部から第四部では、一つの出発点から前へ打った値が一点へ寄る渦になり、遡ると枝が境目に散ることを見て、その境目を、起業家を駆るものが出てくる場と読み、美は起業家のエネルギーに近いのかもしれない、と置きました。

第五部では、たくさんの点をいっせいに前へ打ち、散るもの、届かない一点へ寄るもの、縁に残り続けるものに分かれることを見ました。そして、いろいろな `c` の縁の点が半径 2 の線の内に横に長い雲を形作る、その円の雲を「私」と読みました。

二つの読みを通して見えていたものを、pjdhiro は、星座にたとえています。

<strong>pjdhiro の見方：</strong>私の投影、私の世界の解釈、私が私とは感じていない無意識と呼ばれるものが何を感じているのか、Love と呼びたい駆動源がどのような構造なのかを、星座を作るように眺めたのかもしれない。C という一定の力、一ヶ所に収束しようと渦のような軌跡、その軌跡を惹きつけるかのようなとある一点、この 3 つに重ねながら、半径の円という全体・宇宙を感じていたかのような。

三つの星は、どれも式の中に在ります。`c` は一歩ごとに同じだけ足されます（章「[c は、一歩ごとに同じだけ引き寄せる](#jp-drift)」）。

0 から打った軌跡は、回りながら一点へ寄ります（章「[値を前へ打つと渦になり、遡るとジュリア集合の形になる](#jp-vortex)」）。一点は `c` だけで決まり、寄るもののほとんどに、有限の歩では届かれません（章「[内側の一点は、届かないけど惹かれる Love かもしれない](#jp-star)」）。

半径 2 の円は、大きさが 2 以下のどの `c` でも、それを超えたものが戻らない境です。いろいろな `c` の縁を重ねた円の雲は、その線の内に横に長く収まり、線に触れるのは ±2 の二点だけです（章「[円の中に雲として残れるのは、縁にあったものだけ](#jp-cloud)」）。

星はそこに在り、星座の線は見る人が引きます。線の引き方には、見る人の投影や、無意識が感じていることが出ます。けれども、線を引かずにいられないのは、遠い一点に惹かれているからなのかもしれません。眺めている pjdhiro も、`z` の軌跡と同じように、届かない一点へ惹かれながら眺めていたのだとすれば、見る人自身も、見ている形と同じ動きの中にいることになります。

その投影を、pjdhiro は、こう見ています。

<strong>pjdhiro の見方：</strong>投影は起きる。良くも悪くも。その活用方法を、今回やっているんだろうね。私は。

先人たちも、同じことをしていたのかもしれません。Love と呼びたいものを求めて、焦がれるように、数学や物理や、あらゆるものを使ってきた。

その中で、投影も道具の一つとして使ってきたのかもしれない、と推し量ることができます。先人たちが、人・届かない一点・愛・駆動源・宇宙の場のそれぞれに何を置いてきたかは、読み物「[駆動源とは：人生の駆動源は、何として見られてきたか](life-drivers.html#ld-spine)」で、先人の文から並べています。

その全体と三つの星のあいだに、「私」はどう在るのか。pjdhiro は、こう見ています。

<strong>pjdhiro の見方：</strong>雲は私、半径の外が宇宙や全体。私という雲は、「私以外である外側の宇宙」以外とも言える。私は、宇宙という大気圧のようなもので形作られているかのよう。私は、発散するエネルギーと収束するエネルギーとの間に存在するかのよう。私は、発散したものによってそれ以外になり、収束したものによってそれ以外になり、私は私以外のものの間にギリギリ保っている瞬間のようなもの。

この星座に付けた名を、pjdhiro は、こう言っています。

<strong>pjdhiro の見方：</strong>私はジュリア集合という星座名で、z の軌跡を見た。心理描写なら、ジュリアを探して、遠い一点を感じながら、焦がれるように、惹かれるように眺めていた。でしょうね。

副題の問い「起業家を駆るものは、ジュリア集合のような、神・愛・美のポテンシャルか」に、このページは、こう答えます。起業家を駆るものは、一定の力（`c`）と、それが作る届かない一点という、Love の二つの面かもしれません。一定なのは一歩ごとに同じだけ足す働き方で、`c` の値は一つに決まらないのかもしれません。

0 から打った軌跡は、一点へ寄ろうとする渦のような形（軌跡の渦）になります。第一部から第四部は、それを起業家の脳内の自己が実際に通ってきた道と読み、第五部は、私でないものが一点へ寄っていく形と読みました。

外へ散ったものは、円の外の宇宙に取り込まれます。「私」は、散ったものでも寄ったものでもない縁の点が、ありえたいろいろな `c` にわたって重なって、半径 2 の線の内に形作る横に長い雲（円の雲）として、私以外のもののあいだにギリギリ保たれます。

ジュリア集合は、その軌跡を眺めるために付けた星座の名で、神・愛・美のポテンシャルは、その星座の縁に感じられる所なのかもしれません。第四部の結び「[ならば、愛もそうかもしれない](#jp-entrepreneur)」は、ここで、Love の二つの面として読めます。

<!--TURN-->二つの読みを重ねて、冒頭の問いに答えました。最後に、式の所ごとに置いた仮説を、二つの読みで並べます。<!--/TURN-->

<!--PART:巻末-->

## 式の所ごとに置いた仮説

<!--OPEN-->

<a id="jp-gaps"></a>このページは、式の所ごとに、起業家の何に当たるかを仮説として置いてきました。第一部から第四部の読みと、第五部の読みを、所ごとに並べます。

<p class="reader-summary__title">第一部から第四部の読み：一本の道と、遡った境目</p>

<b>起業家の漸化式：漸化式と呼べる二つの式を足場にしました。</b>1 は人に会って変化した分を足していく式（第一部）、2 は自己と自己の掛け算を入れた式（第二部）です。1 からは、戻りながら伏線を回収するようにまとめる再帰（後置再帰・第一部）へ、2 からは、逆にたどる逆写像（第三部）へ広げました。

<b>一歩（`→`）：人に会い、気づき、約束する、のくり返し。</b>起業家の行動を、見つけた所から条件を変えた次の木へ移る、入れ子の深さ優先探索のように見ました（第一部）。

<b>`z`：起業家の脳内の自己。</b>二乗を自己と自己の掛け算と読むために、そう置きました。実軸に認知できる面、虚軸に認知し得ない面を当てました（章「[z は、起業家の脳内の自己](#jp-z)」）。

<b>`z²`：起業家の脳内で起きる、自己と自己の掛け算。</b>掛け合わさる分（`2ab`）は、どちらか一つの自己からは出てきません。気づいていない自分（シャドー）との掛け合わせでは、見込みとの差として振り返られる、と当てました（章「[z の二乗は、脳内の自己と自己の掛け算](#jp-square)」）。

<b>`c`：Love と呼びたいものの重力。</b>一歩ごとに同じ向きへ同じだけ引き寄せ、符号が一つしかないものと当てました。一定なのはその働き方で、値は一つに決まらない、と置きました（章「[c は、一歩ごとに同じだけ引き寄せる](#jp-drift)」）。

<b>境目：起業家を駆るものが出てくる、ポテンシャルの場。</b>第四部では、神・愛・美のポテンシャルの場と読み、美は起業家のエネルギーに近いのかもしれない、と置きました（第三部・第四部）。そのうち、自然によく見られる形と美しさのあいだ、美・神・愛が同じものを指すかの「もしも」は、飛躍をはらんだまま置いた仮説です。

<p class="reader-summary__title">第五部の読み：たくさんの点を前へ打ち、散るものと残るもの</p>

第五部の読みは、式の所ごとに、章「[当初の直感と、そこから組み直した骨組み](#jp-intuition)」の[表](#jp-spine-table)に並べました。第一部から第四部の読みと違う所は、三つです。

<b>一歩（`→`）：遡らずに、前へ、死に向かって打つ。</b>出発点も 0 の一つでなく、たくさんの点をいっせいに放ちました（章「[当初の直感と、そこから組み直した骨組み](#jp-intuition)」）。

<b>境目：散ることと縮むことのあいだに残り、「私」かもしれない円の雲を形作る所。</b>第一部から第四部は、境目を起業家を駆るものが出てくる場と読みました。

第五部は、縁を `c` が作り出したものであり `z` を生み出す場所でもある所と見て、そこに散らず縮まず残る点が、ありえたいろいろな `c` にわたって重なって、半径 2 の線の内に形作る横に長い雲（円の雲）を「私」（広義の私。一つの `c` で描く範囲は狭義の私）と読みました（章「[円の中に雲として残れるのは、縁にあったものだけ](#jp-cloud)」）。

<b>`c`：一定の力と、届かない一点の二つの面。</b>Love を、重力のように一定の力（`c`）と、それが作り出す、届かないけど惹かれる一点に分けて置きました（章「[内側の一点は、届かないけど惹かれる Love かもしれない](#jp-star)」）。

結びでは、`c`・渦のような軌跡・届かない一点の三つを星座のように結び、ジュリア集合を、`z` の軌跡を眺めるために付けた星座の名と読みました（章「[三つの星を結び、全体を感じる](#jp-close)」）。

## 保持論点

<!--OPEN-->

- 二対一の折り返しから似た形が現れる、という数学の事実は、数学の外の物事を見るのに借りるとき、どこまで似ていると言えるのか。
- 二つが一つに重なる臨界点は、数学の外では何に当たるのか、当たるものがあるのか。

## 原典と、読む順

<a id="jp-reading"></a>このページで読んだ文献のうち、まず読むものを、自分で読むときの順に並べました。どれも、無料で読める写しがあります。

<div class="tablefit cols-2">

| 項目 | 中身 |
|---|---|
| 1. 問いの出発点を読む | pjdhiro の記事「[陰陽なJulia集合を逆にたどる](https://uminomae.github.io/pjdhiro/20250531julia/)」（2025）。逆にたどる動画と、☯ の図があります |
| 2. 起業家のくり返しを読む | サラスバシーとデューの論文（2005、[米海軍大学院の機関リポジトリ](https://hdl.handle.net/10945/41240)）。手段から人と関わり、約束を重ねていく環の図は p.543 です |
| 3. 式の数学を読む | ミルナーの講義録（[arXiv](https://arxiv.org/abs/math/9201272)）。遡った点が境目のどこにでも近づく定理 3.9 は p.3-6 です |
| 4. 美と恐ろしさを読む | リルケの第一の悲歌（[Zeno.org](http://www.zeno.org/Literatur/M/Rilke,+Rainer+Maria/Gedichte/Duineser+Elegien/Die+erste+Elegie)）。冒頭の数行で足ります。続けて、石津・ゼキの論文（2014、[出版社の公開版](https://doi.org/10.3389/fnhum.2014.00891)）で、測る側の結果を見ます |
| 5. 境目と、退行・霊的な体験を読む | カーハート＝ハリスらの論文（2014、[出版社の公開版](https://doi.org/10.3389/fnhum.2014.00020)）。臨界の節と、霊的な体験の節です |
| 6. 自然の形と、境目を心に結ぶ論を読む | マークス＝ターロウ「[The Fractal Self at Play](https://www.museumofplay.org/app/uploads/2022/01/3-1-article-fractal-self-at-play.pdf)」（2010）。境目と潜在空間の段は pp.43–44 です。続けて、サッコらの論文（2024、[Qeios](https://doi.org/10.32388/JK522A.2)）で、境目と元型の組み立てを見ます |
| 7. 美・神・愛を重ねる論を読む | 偽ディオニュシオス『神名論』第 4 章（ロルト訳 1920、[Internet Archive](https://archive.org/details/dionysiusareopag00dion)）。美が呼び寄せる段は 7 節、すべてが美と善への憧れに動かされる段は 10 節です |

</div>

<details><summary>出典の確かめ方</summary>

先行研究の紹介は、Claude が原典を読んで書いた要約です。古典は、パブリックドメインの翻刻と本の走査で読み、頁と節はそれぞれの版のものです。論文は、出版元が公開している本文と、著者の頁に置かれた写しで読みました。クラインの論文は、学会と著者の相続人の許可を得た再録（1996 年の雑誌。米国国立医学図書館の [PMC3330415](https://pmc.ncbi.nlm.nih.gov/articles/PMC3330415/)）で確かめました。リンクは、もとの論文の出版元の記録（PEP-Web）に張っています。パースの論文は、このサイトの対訳で照合したものを使っています。英語・ドイツ語・漢文の訳は、どれも Claude です。図の値は Claude が計算しました。

</details>
