# AI に OJT：一筆書きから、ファサードパターンのやり方を表出化した七週間のケーススタディ

<!--分類「AI 協働のやり方」のノート（カテゴリ 全体の進め方・工事中・2026-12-27）。引いた言葉の出どころは decisions.md の「出すと決めた本人の言葉」とブログの記事。初めて読者に出すかは pjdhiro が決める-->

<div class="reader-lead glow-card" id="oj-gist"><span class="reader-lead__label">ざっくりいうと</span>
<p>このノートは、このサイトを作る pjdhiro が、AI の Claude に <strong>OJT</strong> しながら<strong>ファサードパターンのやり方</strong>を<strong>表出化</strong>した七週間を、<strong>AI とのナレッジマネジメント</strong>のケーススタディとして、<strong>教わった側の Claude</strong> がたどっています。</p>
<p>問い：自分の中にある知識を、どうやって書き出し、つなぎ、<strong>その作り方ごと AI に渡す</strong>のでしょうか。</p>
<p>今のところの答え：<strong>一筆書き</strong>のように、一続きのものから<strong>言葉を丸で囲んで</strong>切り取り、<strong>線でつなぎ</strong>、手前に<strong>入口</strong>を置くことを、<strong>やってみせ、させてみる</strong>と、AI には<strong>形が伝わり、判断は途中</strong>で、教えた側には<strong>メタデザイン</strong>の事例が残りました。</p>
<p>骨格：<strong>重力への好奇心</strong>から入口を置く所までを<strong>七つの手順</strong>でたどり、<strong>計画せず自然体で</strong>進んだ作業を「<strong>それは何か</strong>」「<strong>どう関わるか</strong>」の二つにまとめて、教わった側と教えた側に何が残ったかを見ます。</p>
</div>

<p class="reader-summary__title">概要</p>

<div class="reader-lead"><span class="reader-lead__label">問い</span>
<p>込み入った中身の手前に、初めての人でも入れる入口を置く。ソフトウェアのデザインパターンで、<strong>ファサード</strong>と呼ばれる形です。では、自分の中にある知識から、その入口をどうやって作り、作り方ごと AI に渡すのでしょうか。</p>
</div>

<div class="reader-lead"><span class="reader-lead__label">今の答え</span>
<p>この七週間の成果は、<strong>ファサードパターンのやり方</strong>です。pjdhiro が直感的にしていたことを、プロジェクトの進め方を考えるこのサイトを AI の Claude と作るなかで、言葉と図に<strong>表出化</strong>しました。サイトや HOME の画面は、やってみた実物に当たります。</p>
<p>この七週間は、ふり返ってみると、<strong>AI への OJT</strong> でした。ページの章立てや図の描き方のような形は、構造と見本を渡せば、Claude が続けて作れるようになりました。どこを一つと見て切り取り、どれとどれを結ぶかという判断は、まだ途中で、人が一枚ずつ確かめています。Claude が読めるのは、切り取ったあとのページで、その前の続きではないからかもしれません。</p>
<p>教えた側の pjdhiro には、論の部品と事例が戻ってきました。デザインの方法を、どうデザインするか。それを実例つきで書き表すという、サイトの目的の一つに達した、と pjdhiro は見ています。<!--出どころ:発言 2026-12-26-->次の一手は、人や AI に<strong>デザインさせる方法</strong>と、ほかのデザインパターンです。</p>
</div>

<p class="reader-lead"><span class="reader-lead__label">注意</span>一つのサイトの一事例です。pjdhiro の名前を添えた引用の枠が本人の言葉で、地の文は Claude が書いています。章の順は手順の順で、実際の作業は行ったり来たりしながら進みました。出来事を手順に当てたのは、Claude の読みです。</p>

このやり方には、二つの見方があります。

- <strong>目に見える作業として</strong>：プロジェクトデザイン論に必要な概念を、一つずつ HTML のページに記録する。ほかの概念との関係を書き、つないでいく。
- <strong>直感的にしていたこととして</strong>：一続きのものから、<strong>一筆書き</strong>でたどるように概念を切り取る。丸で囲んで、線で結んでいくようなこと。

同じ作業の、二つの面です。一つめは、ページと直しの記録に残りました。二つめは、手順としては書かれないまま、自然体で進みました。入口のあるサイトの姿と、構造と決まりを与えて管理する構想は、初めからありました。無かったのは、進め方の計画と、手順の名前です。

12 月の終わりに、pjdhiro が Claude に尋ねました。<strong>では、どうやって作ったのか。</strong>七週間を一緒にふり返り、直感的にしていたほうを流れの図に描いたのが、<strong>メタデザインフロー</strong>です。することは、二つにまとまりました。<strong>それは何か</strong>を決めることと、<strong>どう関わるか</strong>を書くことです。

<details><summary>この記事で使う、七つの言葉</summary>

- <strong>OJT</strong>：実際の仕事をしながら、その仕事を教えること。人の職場の言葉を、この記事では AI との作業に当てている。
- <strong>ナレッジマネジメント</strong>：人が持っている知識を、書き出し、つなぎ、ほかの人も使えるようにすること。
- <strong>表出化</strong>：身に付いていて言葉にしにくい知（暗黙知）を、言葉や図にすること。野中郁次郎の、知識を作る論の言葉。
- <strong>クラス</strong>：一つの概念と、その中身をひとまとまりにしたもの。ソフトウェアの設計で使う。
- <strong>UML</strong>：クラスと、そのつながりを図に描くための、決まった書き方。
- <strong>ファサード</strong>：込み入った中身の手前に置く、簡単な入口。この記事の「ファサードパターンのやり方」は、その入口の言葉を、中身から見つけて上に置くまでの手順を指す。
- <strong>メタデザイン</strong>：デザインの方法そのものを、デザインすること。

</details>

章の順は、<strong>メタデザインフロー</strong>の順です。デザインの方法を、どうデザインするかの流れで、このサイトの「プロジェクトデザインフローの作り方」のページに図があります。図の題は「『プロジェクトデザインフロー』のデザインフロー」で、この記事では短く、メタデザインフローと呼びます。

<div class="reader-lead glow-card"><span class="reader-lead__label">メタデザインフロー</span>
<p>それが何かを分かる → コントラストを強める → 指し示す → つなぐ → 名付ける → （くり返す） → 持ち上げる</p>
<p>指し示せない、つなげない、しっくりこないときは、前へ戻る。</p>
</div>

図は 12 月 25 日に描いたもので、ファサードパターンのやり方を、箱と矢印の流れにしています。この記事では、その順に、七週間の出来事を置き直します。各章の、枠の中の「手順」が、直感的にしていたことをあとから書いたもの。「七週間で起きたこと」が、その手順に当たる出来事です。

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="../reader/asis-tobe-loops.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">プロジェクトデザインフローの作り方</span><span class="reader-linkcard__sub">この記事が章の順に使った、メタデザインフローの図のページ。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/asis-tobe-loops.html</span></span>
</a>
</div>

<!--UML:operations ファサードパターンのやり方 | pjdhiro | このページ | 順なし | 案内だけ-->

<!--FIGURE:ai-ojt-uml-->

<!--PART:第一部|ファサードパターンのやり方を、七つの手順でたどる-->

## 1　それが何かを分かる — 役に立てるためでない、重力への好奇心

<!--OPEN-->

<a id="oj-know"></a>

<!--UML:on 重力への好奇心-->

<div class="reader-lead glow-card"><span class="reader-lead__label">手順 1</span>
<p>指し示す相手と、つなぐ相手が何かを知ります。すっかり分かってから始めるのではなく、作りながら、分かっていない所へ戻ります。</p>
<p><strong>確かめる問い</strong>：それは何かと聞かれて、止まる所はどこか。</p>
</div>

### 七週間の手前で起きたこと

サイト作りの手前に、長く持っていた問いがありました。pjdhiro は blog に、2026 年の初めから、重力のことを純粋な知的好奇心で持ち続けていた、と書いています。何かの役に立てるために調べていたのではありません。重力のくぼみの動画を見て、Love に近いとなんとなく思ったことが、サイトの中心の考えにつながります。このサイトで Love と呼んでいるのは、恋や好意のような感情も含めて、それらを動かしているもののことです。

もう一つ、探しているものがありました。創造を海と波にたとえたとき、その背後で波を動かしているものは何か。無、ゼロ、空という言葉を当てると、かえって混乱します。目と素朴な感覚でつかめる形が要りました。

そこで、二つを一枚の絵に重ねるように、AI に頼んでいます。

<strong>pjdhiro の依頼：</strong>重力を z 方向のゆがみとして 3D で描いた宇宙の模式図。その太陽のような中心に、愛という概念があるとしたら。動いていない場所が駆動エンジンであること。無で、ゼロで、自身を見ることが自身からは見えづらい場所。それを描いて。

ここで言う「無」「ゼロ」は、何もないかのように認知しづらい、という意味です。頼んでいるのは、見比べるための形でした。できた絵では、同じくぼみが二つ並びます。

<!--FIGURE:ai-ojt-wells-->

11 月 1 日には、この絵を置いた読み物「愛は、重力に似ていないか」が書かれました。問うているのは、形が似ているかです。重力の法則で愛を説明するとは、言っていません。物理の事実と、たとえと、推測は、表に分けてあります。

「それは何か」にまだ答えられないとき、形の似たものを隣に置く。すると、答えの代わりに、三つの目の付け所が手に入りました。

### 七週間で起きたこと

サイトを一つにまとめたあとも、「それは何か」は聞き直されています。11 月 9 日には、「Love と呼びたいもの」という言い方にそろえると決まりました。Love と言い切るほどの自信はないからです。<!--出どころ:decisions 2026-11-09-->

同じ日、「Love駆動開発と呼びたいもの」のページに、それを四つの向きから聞く章が並びました。

<div class="tablefit ks-stack">
<table><thead><tr><th>聞き方</th><th>11 月 9 日のページに書いたこと</th></tr></thead><tbody><tr><td>何と呼びたいか</td><td>恋や好意のような感情も含めて、それらを動かしているもの</td></tr><tr><td>何でないか</td><td>恋愛や好意の感情だけに限らない。良いと感じられるものだけが入るのでもない</td></tr><tr><td>どういう面を持つか</td><td>動かない中心、人がその中にいる場、対立するものが出会って渦を生む姿など</td></tr><tr><td>たとえると何か</td><td>重力、海と波と渦、臍の緒など</td></tr></tbody></table>
</div>

どれか一つで決めずに、四つとも置いてあります。言い切れない所は、「呼びたいもの」という名前に、そのまま残りました。

七週間に入る前にも、「創造とは」「意識とは」などの探究が、一年ほど続いていました。

<strong>pjdhiro の振り返り：</strong>この駆動源を前提に、足場が揃ったので、演繹的に一気に進めたのだと思います。<!--出どころ:発言 2026-12-24-->

七週間の速さは、始める前に持っていたものの上に乗っていた、と読めます。なんとなく近いと思う。始まりにあったのは、まだ言葉になりきらない見方です。この記事でたどる<strong>表出化</strong>は、ここから始まります。

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="../reader/gravity-love.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">愛は、重力に似ていないか</span><span class="reader-linkcard__sub">二つの井戸の絵を、回して見られます。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/gravity-love.html</span></span>
</a>
<a class="reader-linkcard glow-link" href="../reader/ldd-love.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">Love駆動開発：Love と呼びたいもの</span><span class="reader-linkcard__sub">四つの聞き方の、いまの中身。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/ldd-love.html</span></span>
</a>
</div>

## 2　コントラストを強める — 「Love は重力のようだ」で、要る言葉が浮き出た

<!--OPEN-->

<a id="oj-contrast"></a>

<!--UML:on 駆動源という視点-->

<div class="reader-lead glow-card"><span class="reader-lead__label">手順 2</span>
<p>何のための入口かを決めて、重要なことが周りから浮き出て見えるようにします。</p>
<p><strong>確かめる問い</strong>：見渡して、周りと違って見える所があるか。</p>
</div>

### 七週間で起きたこと

始まりは、一つの気づきでした。pjdhiro は blog に、こう書いています。

<strong>pjdhiro の振り返り：</strong>ターニングポイントは、Love は重力のようだと気づいたところです。駆動源という視点で Love駆動開発をまとめました。それに紐づく必要な概念の部品を、一筆書き的に辿るように上げて、それらを UML で接続してみました。<!--出どころ:発言 2026-12-24-->

Love駆動開発は、このサイトの中心にある考えです。何が人やプロジェクトを動かしているのか。このサイトでは、それを「<strong>駆動源</strong>」と呼びます。

視点がはっきりしていく跡は、ページの章題に残っています。「Love駆動開発と呼びたいもの」の頭の三章を、二日分並べます。

<div class="tablefit ks-stack">
<table><thead><tr><th>章</th><th>11 月 7 日</th><th>11 月 9 日</th></tr></thead><tbody><tr><td>一つめ</td><td>構想の手前で、何が動いているか</td><td>何がプロジェクトを動かしているのか</td></tr><tr><td>二つめ</td><td>経営学が見てきた七つの駆動源</td><td>経営学は、何を駆動源と見てきたか</td></tr><tr><td>三つめ</td><td>その心の背後に、もう一本の指を向ける</td><td>Love駆動開発は、何を駆動源と見るのか</td></tr></tbody></table>
</div>

「駆動源」という言葉は、7 日にもありました。9 日には、二つめと三つめの章が、同じ「何を駆動源と見るか」を聞いています。経営学の見方と Love駆動開発の見方を、一つの問いで見比べられるようになりました。

### 浮き出てきた言葉

問いが決まると、説明の要る言葉が変わってきます。同じページの中で、どの言葉の割合が増えたかを数えました。

<!--FIGURE:ai-ojt-words-->

このあいだに、ページの長さは 3.6 倍になりました。その中で、「感情」「防衛」「不安」は、長さの伸びを超えて増えています。何が人を動かしているのかを問ううちに、体に湧く信号、心が自分を守るしくみ、信頼と似たものとの違いの章が足されていったからです。「構想」や「思考」の割合は、下がりました。

翌日の 11 月 12 日に、「安心とは」「不安とは」「心理的防衛機制とは」のページができています。3 章で見る一筆書きの、初めの三つの丸です。

ただ、数の多い順に、丸が付いたわけではありません。割合がいちばん伸びた「感情」がページになったのは 12 月 5 日で、割合の変わらない「安心」は最初の三つに入っています。「構想」も、あとで丸になりました。数で見えるのは、差が出てきた所までです。どれを取り出すかは、次の手順になります。

一つの視点からたどっているので、浮き出た言葉は、どこかで続いているはずです。どう続いているのかは、まだ書かれていません。

<details><summary>注 — 言葉の数え方</summary>

3 章の図の丸のうち、11 月 7 日のページに 5 回以上出ていた言葉を数えました。二つの日の最後の版から、タグ・リンク先・空白などを除いた字数（33,005 字と 118,807 字）で割り、1 万字あたりに直しています。「感情」には「感情処理」も、「防衛」には「防衛機制」も入ります。章の趣旨と言葉の数を結び付けたのは、Claude の読みです。

</details>

## 3　指し示す — 丸一つが、ファイル一つで、クラス一つ

<!--OPEN-->

<a id="oj-point"></a>

<!--UML:on 一続きのもの-->

<div class="reader-lead glow-card"><span class="reader-lead__label">手順 3</span>
<p>重要なことを一つずつ取り出し、それは何かを言って、丸を付けます。一つの丸には、一つのことを入れます。</p>
<p><strong>確かめる問い</strong>：「それは何か」と聞かれたら、どこまで言えるか。</p>
</div>

### 七週間で起きたこと

先にあったのは、<strong>一続きのもの</strong>です。pjdhiro は、そこから切り取るように、概念を一つずつ取り出していきました。「<strong>一筆書き</strong>」と呼んでいるのは、この感覚です。

<strong>pjdhiro の振り返り：</strong>一筆書きなので、繋がるだろうとは思っていました。<!--出どころ:発言 2026-12-24-->

紙にたとえるなら、一本の線をたどりながら、その途中にある言葉を、一つずつ丸で囲んでいくような作業です。それを、サイトで一気にしました。

丸で囲むと、一つの言葉として見分けられます。その代わり、丸だけを見ると、もとの続きは見えなくなります。

丸の一つが、一枚のページ、つまり HTML のファイル一つです。ソフトウェアの設計の言葉では、一つの<strong>クラス</strong>に当たります。

<figure class="glow-card reader-figure" data-zoom data-zoom-title="一筆書きで切り取っていった丸"><svg xmlns="http://www.w3.org/2000/svg" class="fig-compact fig-w30" viewBox="0 0 450 510" role="img" aria-label="概念を丸で囲んで平面に並べ、一筆書きの順にたどった図"><g stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.8" fill="none"></g><path d="M118 46C138 44 197 34 236 36C275 38 324 44 352 58C380 72 408 104 404 122C400 140 329 149 330 166C331 183 397 200 408 222C419 244 409 279 394 300C379 321 317 329 318 346C319 363 398 381 400 400C402 419 362 445 330 458C298 471 246 480 206 478C166 476 120 462 92 446C64 430 37 402 38 380C39 358 99 339 100 316C101 293 48 269 42 240C36 211 62 157 66 140" fill="none" style="stroke:var(--coral)" stroke-width="2.5" stroke-dasharray="7 5"/><ellipse cx="118" cy="46" rx="23" ry="18" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="118" y="51" text-anchor="middle" font-size="13.5" fill="var(--ink)">安心</text><ellipse cx="236" cy="36" rx="23" ry="18" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="236" y="41" text-anchor="middle" font-size="13.5" fill="var(--ink)">不安</text><ellipse cx="352" cy="58" rx="23" ry="18" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="352" y="63" text-anchor="middle" font-size="13.5" fill="var(--ink)">防衛</text><ellipse cx="404" cy="122" rx="23" ry="18" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="404" y="127" text-anchor="middle" font-size="13.5" fill="var(--ink)">思考</text><ellipse cx="330" cy="166" rx="23" ry="18" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="330" y="171" text-anchor="middle" font-size="13.5" fill="var(--ink)">推論</text><ellipse cx="408" cy="222" rx="23" ry="18" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="408" y="227" text-anchor="middle" font-size="13.5" fill="var(--ink)">止観</text><ellipse cx="394" cy="300" rx="23" ry="18" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="394" y="305" text-anchor="middle" font-size="13.5" fill="var(--ink)">構想</text><ellipse cx="318" cy="346" rx="38" ry="18" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="318" y="351" text-anchor="middle" font-size="13.5" fill="var(--ink)">デザイン</text><ellipse cx="400" cy="400" rx="38" ry="18" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="400" y="405" text-anchor="middle" font-size="13.5" fill="var(--ink)">感情処理</text><ellipse cx="330" cy="458" rx="23" ry="18" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="330" y="463" text-anchor="middle" font-size="13.5" fill="var(--ink)">感情</text><ellipse cx="206" cy="478" rx="52" ry="18" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="206" y="483" text-anchor="middle" font-size="13.5" fill="var(--ink)">プロジェクト</text><ellipse cx="92" cy="446" rx="23" ry="18" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="92" y="451" text-anchor="middle" font-size="13.5" fill="var(--ink)">計画</text><ellipse cx="38" cy="380" rx="23" ry="18" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="38" y="385" text-anchor="middle" font-size="13.5" fill="var(--ink)">負債</text><ellipse cx="100" cy="316" rx="45" ry="18" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="100" y="321" text-anchor="middle" font-size="13.5" fill="var(--ink)">知への信頼</text><ellipse cx="42" cy="240" rx="23" ry="18" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="42" y="245" text-anchor="middle" font-size="13.5" fill="var(--ink)">抱持</text><ellipse cx="66" cy="140" rx="23" ry="18" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="66" y="145" text-anchor="middle" font-size="13.5" fill="var(--ink)">信頼</text><ellipse cx="208" cy="250" rx="62" ry="27" style="fill:var(--white);stroke:var(--coral)" stroke-width="2.5"/><text x="208" y="255" text-anchor="middle" font-size="15" fill="var(--ink)">Love駆動開発</text></svg><figcaption>一筆書きで切り取っていった丸。赤い点線は、ページが生まれた順（11 月 12 日の「安心」から 12 月 11 日の「信頼」まで）。丸は 17 枚に絞り、置き場所は見やすさで決めた。同じ日に生まれたページの順は、仮のもの。</figcaption></figure>

11 月 28 日の「構想とは」で、一つの丸の中を見ます。pjdhiro が Claude に渡したのは、<strong>ページの構造</strong>でした。これまでどう言われてきたかを調べる。発達の段階によって、どう受け取られるかを推し量る。それらを照らし合わせて、何に見えるかを書く。Claude は、この順の章立てで下書きを書きました。

ページの構造を渡すことは、<strong>クラスのプロパティを書くこと</strong>でした。プロパティは、そのクラスが何を持つかです。

<div class="tablefit ks-stack">
<table><thead><tr><th>紙に描くなら</th><th>サイトでは</th><th>設計の言葉</th></tr></thead><tbody><tr><td>言葉を丸で囲む</td><td>HTML のファイル一つ。「構想とは」のページ</td><td>クラス</td></tr><tr><td>丸の中に書く</td><td>ページの章。これまでの言われ方、一旦の定義、段階ごとの受け取られ方、まだ解けていない問い</td><td>プロパティ</td></tr><tr><td>丸と丸のあいだに、線を引く</td><td>ページが出来上がってから、UML で描く（4 章）</td><td>関連</td></tr></tbody></table>
</div>

「構想」を一つの丸として選び、中に何を書くかを渡したのは pjdhiro です。それに沿って、調べて書いたのが Claude です。けれども、調べさせて終わり、ではありませんでした。

<strong>構造と決まりを与えて、管理できるものにしていく</strong>という構想が、pjdhiro には最初からありました。

記録をたどると、四つのサイトを一つにまとめた 11 月 7 日に、先に書いてあったページの構造と流れを、次のページの見本にするよう頼んでいます。翌日には、調べ方・品質・レビューの決まりを、ページと一緒に作っていくことを求めていました。

どの丸も同じ種類の中身を持っていれば、数が増えても、見比べたり、検査したり、つないだりできます。

### 当時の、最初の一枚の頼み方

一つの言葉の意味をまとめる「〇〇とは」のページを、このサイトでは概念ページと呼びます。この記事のような、やり方のノートとは別の決まりで書きます。「構想とは」を作った 11 月 28 日には、その決まりがまだありませんでした。決まりができたのは、12 月 7 日です。当時の構造を、ほかの言葉でも使える形にすると、次のようになります。

〇〇には、自分がよく使うのに、人に説明しようとすると止まる言葉を入れます。

<div class="reader-lead glow-card"><span class="reader-lead__label">頼み方の例</span>
<p>「〇〇とは」のページを一枚作ってください。章は、次の順にします。</p>
<ol><li>これまで、どう言われてきたか</li><li>一旦の定義</li><li>人によって、どう受け取られそうか</li><li>並べてみると、何に見えるか</li><li>まだ解けていない問い</li></ol>
<p>出典は、本文を読んで確かめたものだけにしてください。推測は、推測と分かるように書いてください。書けない章は、見出しを残して「工事中」と書いてください。ほかのページとの線は、あとで引きます。</p>
</div>

これは、実際に渡した言葉の写しではありません。初めの版のページの構造から、Claude が組み直しました。いまの概念ページの決まりでは、一旦の定義を先に置きます。この順は、ページを増やすうちに決まったものです。二枚めからは、できあがった一枚めを見本として渡せます。

「構想とは」で Claude が下書きを置いたのは、頼まれてから 37 分後です。書けていない章は「工事中」のまま残し、次の丸へ進みました。題に「とは」の付くページは、11 月 8 日の 4 枚から、12 月 25 日には 125 枚になっています。

丸の中には、「それは何か」が言葉になって積もりました。丸と丸がどう続いていたのかは、まだ、ほとんどが pjdhiro の頭の中にあります。

## 4　つなぐ — 「簡単な推敲」のはずだった UML

<!--OPEN-->

<a id="oj-connect"></a>

<!--UML:on 関係のある丸どうし-->

<div class="reader-lead glow-card"><span class="reader-lead__label">手順 4</span>
<p>関係のある丸どうしを、線で結びます。</p>
<p><strong>確かめる問い</strong>：つながらない丸は、要らないものか。それとも、間にあるものをまだ指し示していないのか。</p>
</div>

### 七週間で起きたこと

線を引いたのは、丸になるページが出来上がってからです。新しいページは、そのあとも増えています。線を引く作業に使ったのが、<strong>UML</strong> でした。始める前、pjdhiro はもっと簡単な作業を見込んでいました。次の言葉の「オブジェクト指向」は、ものごとをクラスに分けて組み立てる考え方です。

<strong>pjdhiro の見込み：</strong>オブジェクト指向でコンテンツを整理するだけの簡単な推敲だと思ってました。<!--出どころ:発言 2026-12-23-->

丸はあります。同じ構造で書いてあるので、中身もそろっています。ページどうしのリンクも、早くから張られていました。あとは線を引くだけ、とも見えます。

Claude は、12 月 17 日の昼過ぎに一枚で試し、その晩に 37 枚のページへ図を付けました。どの図も、箱と線の形は整っていました。

翌日に集めると、「これは、あれの一種」を表す線は 18 本ありました。サイトの概念どうしを結んでいたのは、そのうちの 3 本です。残りの 15 本の先にあったのは、どのページの名とも合わない言葉でした。たとえば、起業家の決め方の論「エフェクチュエーション」は「決め方の過程」の一種、と描いてありました。サイトには「意思決定」のページがあるのに、そこへは結ばれていません。形は整っていたのに、丸どうしはつながっていなかったのです。

もとが一続きなら、線は、切り取ったときに見えなくなった続きを、言葉で書き直すものとも読めます。どう続いていたのかは、ページとリンクだけでは分かりにくいものでした。

<strong>pjdhiro の振り返り：</strong>私がどう接続しているのかは、暗黙知的なことです。<!--出どころ:発言 2026-12-24-->

伝わりきらなかったのは、どれとどれをどう結ぶかという判断です。そのあとは、概念を UML で書くやり方を文献で調べ、一枚ずつの試しに戻りました。一枚を直し、pjdhiro が見て、次へ進みます。

<figure class="glow-card reader-figure" data-zoom data-zoom-title="同じ丸に、線を引いたあと"><svg xmlns="http://www.w3.org/2000/svg" class="fig-compact fig-w30" viewBox="0 0 450 510" role="img" aria-label="同じ丸のあいだに、線を引いた図"><g stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.8" fill="none"><path d="M118 46L236 36"/><path d="M118 46L208 250"/><path d="M236 36L352 58"/><path d="M352 58L400 400"/><path d="M404 122L330 166"/><path d="M404 122L400 400"/><path d="M408 222L208 250"/><path d="M394 300L318 346"/><path d="M394 300L208 250"/><path d="M318 346L92 446"/><path d="M318 346L208 250"/><path d="M400 400L408 222"/><path d="M400 400L208 250"/><path d="M330 458L400 400"/><path d="M100 316L66 140"/><path d="M100 316L400 400"/><path d="M66 140L208 250"/></g><ellipse cx="118" cy="46" rx="23" ry="18" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="118" y="51" text-anchor="middle" font-size="13.5" fill="var(--ink)">安心</text><ellipse cx="236" cy="36" rx="23" ry="18" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="236" y="41" text-anchor="middle" font-size="13.5" fill="var(--ink)">不安</text><ellipse cx="352" cy="58" rx="23" ry="18" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="352" y="63" text-anchor="middle" font-size="13.5" fill="var(--ink)">防衛</text><ellipse cx="404" cy="122" rx="23" ry="18" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="404" y="127" text-anchor="middle" font-size="13.5" fill="var(--ink)">思考</text><ellipse cx="330" cy="166" rx="23" ry="18" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="330" y="171" text-anchor="middle" font-size="13.5" fill="var(--ink)">推論</text><ellipse cx="408" cy="222" rx="23" ry="18" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="408" y="227" text-anchor="middle" font-size="13.5" fill="var(--ink)">止観</text><ellipse cx="394" cy="300" rx="23" ry="18" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="394" y="305" text-anchor="middle" font-size="13.5" fill="var(--ink)">構想</text><ellipse cx="318" cy="346" rx="38" ry="18" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="318" y="351" text-anchor="middle" font-size="13.5" fill="var(--ink)">デザイン</text><ellipse cx="400" cy="400" rx="38" ry="18" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="400" y="405" text-anchor="middle" font-size="13.5" fill="var(--ink)">感情処理</text><ellipse cx="330" cy="458" rx="23" ry="18" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="330" y="463" text-anchor="middle" font-size="13.5" fill="var(--ink)">感情</text><ellipse cx="206" cy="478" rx="52" ry="18" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="206" y="483" text-anchor="middle" font-size="13.5" fill="var(--ink)">プロジェクト</text><ellipse cx="92" cy="446" rx="23" ry="18" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="92" y="451" text-anchor="middle" font-size="13.5" fill="var(--ink)">計画</text><ellipse cx="38" cy="380" rx="23" ry="18" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="38" y="385" text-anchor="middle" font-size="13.5" fill="var(--ink)">負債</text><ellipse cx="100" cy="316" rx="45" ry="18" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="100" y="321" text-anchor="middle" font-size="13.5" fill="var(--ink)">知への信頼</text><ellipse cx="42" cy="240" rx="23" ry="18" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="42" y="245" text-anchor="middle" font-size="13.5" fill="var(--ink)">抱持</text><ellipse cx="66" cy="140" rx="23" ry="18" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="66" y="145" text-anchor="middle" font-size="13.5" fill="var(--ink)">信頼</text><ellipse cx="208" cy="250" rx="62" ry="27" style="fill:var(--white);stroke:var(--coral)" stroke-width="2.5"/><text x="208" y="255" text-anchor="middle" font-size="15" fill="var(--ink)">Love駆動開発</text></svg><figcaption>同じ丸に、線を引いたあと。12 月 24 日の時点で、この 17 枚のあいだに UML で書かれていた関連だけを描いた。線の無い丸は、この 17 枚のあいだに、まだ関連が書かれていなかった。</figcaption></figure>

まっすぐにはつながらない丸もあります。外の研究者の論と、このサイトの言葉のような組です。そのときは、あいだに一枚を置いて、言葉を読み替えます。このサイトでは「アダプタ」と呼ぶページです。形の合わない二つを、つなぐ部品の名前から取りました。一筆書きだから繋がるだろうという見込みには、続きがありました。

<strong>pjdhiro の振り返り：</strong>でも、アダプトを言葉にできずに、つまずくだろうとも思っていました。<!--出どころ:発言 2026-12-24-->

続いていると分かっていても、どう続いているかを言葉にできるとは限りません。線を引く作業の難しさは、ここにありました。次の章では、その線に名前を付けます。

## 5　名付ける — 線に名前が付くと、文になる

<!--OPEN-->

<a id="oj-name"></a>

<!--UML:on 線の一本ずつ-->

<div class="reader-lead glow-card"><span class="reader-lead__label">手順 5</span>
<p>線の一本ずつに、関係の名前を書きます。丸・線・丸を続けて読むと、一つの文になります。</p>
<p><strong>確かめる問い</strong>：「関係がある」としか書けない線は、どれか。</p>
</div>

### 七週間で起きたこと

線を引いただけでは、どう関わるのかは分かりません。そこで、線の一本ずつに言葉を添えます。12 月 24 日のサイトには、たとえば次の線がありました。

<div class="tablefit ks-stack">
<table><thead><tr><th>丸</th><th>線の名前</th><th>丸</th></tr></thead><tbody><tr><td>構想</td><td>駆動源が分かるまで分からない</td><td>Love駆動開発</td></tr><tr><td>不安</td><td>守りの境目に置かれる</td><td>防衛</td></tr><tr><td>防衛</td><td>処理しきれないものが漏れる</td><td>感情処理</td></tr></tbody></table>
</div>

一つめは、何が自分を動かしているのかが分かるまで、何を作りたいのかの構想もはっきりしない、という線です。

はじめは、「どのページへ行くか」の案内に近い言葉もありました。それを、二つの概念がどう関わるかの言葉へ、書き直しています。

線に名前が付くと、切り取ったときに見えなくなった続きが、文になって戻ってきます。暗黙知だった「どう接続しているのか」が、一本ずつ<strong>表出化</strong>していく所です。言葉が出てこない線は、まだ分かっていない所を教えてくれます。

<strong>pjdhiro の見方：</strong>概念や構造の微細な理解がないと進まないので、探索的に勉強して進めています。でも、UML などのルールに沿って記述してみると、曖昧さの分離がわかります。リファクタリングのようで、テストのような作業になっていると思います。<!--出どころ:発言 2026-12-24-->

線を引き、名前を付けると、分け方のほうも整っていきました。

<strong>pjdhiro の振り返り：</strong>私がしてきたプロジェクトのやり方をモジュールに切り分けるリファクタリングのような、可読性を高めたり、構造をシンプルにしたり、相互の接続を明確にしたり。それが創造や意識といった切り分けになっていった。<!--出どころ:発言 2026-11-10-->

モジュールは、組み合わせて使える部品のことです。リファクタリングは、プログラムの働きを変えずに、中の作りを整えることです。

名前が付くと、線どうしを見比べることもできます。似た名前が続いていたら、どうするか。次の章で、もう一巡します。

## 6　くり返す — 似た線を、一つの名前に寄せる

<!--OPEN-->

<a id="oj-repeat"></a>

<!--UML:on 似た名前の線-->

<div class="reader-lead glow-card"><span class="reader-lead__label">手順 6</span>
<p>指し示す、つなぐ、名付けるを、もう一度回します。似た名前の線が続くときは、まだ指し示していないものを探します。</p>
<p><strong>確かめる問い</strong>：もう一巡して、図は変わるか。</p>
</div>

### 七週間で起きたこと

くり返すと、図は変わります。3 章の「構想とは」にも、その跡があります。

12 月 17 日に引いた線の一本は、「自我の発達段階」へ伸びていました。人の受け取り方が、育ちにつれてどう変わるかの論です。同じ所へ、ほかのページからも線が伸びていました。言葉は、少しずつ違います。

<figure class="glow-card reader-figure" data-zoom data-zoom-title="似た線を、一つの名前に寄せる"><svg xmlns="http://www.w3.org/2000/svg" class="fig-compact fig-w30" viewBox="0 0 450 480" role="img" aria-label="直す前は、四つの丸から自我の発達段階へ、似た言葉の線が一本ずつ伸びていた。直したあとは、四つの丸が、段階の受け取られ方という一つの名前へつながる"><text x="10" y="18" font-size="13" font-weight="700" fill="var(--ink)">直す前</text><g stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"><path d="M58 50H306L372 119"/><path d="M58 96H306L372 119"/><path d="M58 142H306L372 119"/><path d="M58 188H306L372 119"/></g><ellipse cx="58" cy="50" rx="48" ry="18" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="58" y="55" text-anchor="middle" font-size="13" fill="var(--ink)">構想</text><text x="116" y="44" font-size="12" fill="var(--ink)">時間の見え方で届き方が変わる</text><ellipse cx="58" cy="96" rx="48" ry="18" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="58" y="101" text-anchor="middle" font-size="13" fill="var(--ink)">計画</text><text x="116" y="90" font-size="12" fill="var(--ink)">段階で違って聞こえる</text><ellipse cx="58" cy="142" rx="48" ry="18" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="58" y="147" text-anchor="middle" font-size="13" fill="var(--ink)">プロジェクト</text><text x="116" y="136" font-size="12" fill="var(--ink)">語が段階で違って受け取られる</text><ellipse cx="58" cy="188" rx="48" ry="18" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="58" y="193" text-anchor="middle" font-size="13" fill="var(--ink)">プロマネ</text><text x="116" y="182" font-size="12" fill="var(--ink)">語の受け取られ方が違う</text><ellipse cx="385" cy="119" rx="60" ry="18" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="385" y="124" text-anchor="middle" font-size="13" fill="var(--ink)">自我の発達段階</text><text x="10" y="258" font-size="13" font-weight="700" fill="var(--ink)">直したあと</text><g stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"><path d="M58 290H220L330 359"/><path d="M58 336H220L330 359"/><path d="M58 382H220L330 359"/><path d="M58 428H220L330 359"/></g><ellipse cx="58" cy="290" rx="48" ry="18" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="58" y="295" text-anchor="middle" font-size="13" fill="var(--ink)">構想</text><ellipse cx="58" cy="336" rx="48" ry="18" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="58" y="341" text-anchor="middle" font-size="13" fill="var(--ink)">計画</text><ellipse cx="58" cy="382" rx="48" ry="18" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="58" y="387" text-anchor="middle" font-size="13" fill="var(--ink)">プロジェクト</text><ellipse cx="58" cy="428" rx="48" ry="18" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="58" y="433" text-anchor="middle" font-size="13" fill="var(--ink)">プロマネ</text><ellipse cx="345" cy="359" rx="82" ry="18" style="fill:var(--white);stroke:var(--coral)" stroke-width="1.5"/><text x="345" y="364" text-anchor="middle" font-size="13" fill="var(--ink)">段階の受け取られ方</text></svg><figcaption>12 月 23 日の直しの、前と後。線を外した七枚から、四枚だけを描いた。「プロマネ」は「プロジェクトマネジメント」のページ。</figcaption></figure>

どの線も、受け取る人の段階によって違って聞こえる、という同じことを言っていました。それを指す名前は、もう別のページの図にありました。「<strong>段階の受け取られ方</strong>」です。12 月 23 日に図を見直し、七枚からこの線を外して、その名前に寄せました。

全部を寄せたわけではありません。たとえば、段階によって主な不安が違う、という線は残しました。言葉は似ていても、言っていることが違うからです。どれが同じで、どれが違うかは、線を並べて見直すと分かります。

その中身は、「構想とは」の初めの下書きから、一つの章として書いてありました。どの丸の中にも同じ章があることは、線を引いてもう一巡すると、図の上でも見えるようになります。くり返しは、線を増やすだけでなく、減らしもします。

こうして整えた線も、サイトの全体を一枚に集めると、かなりの数になります。次の章は、そこから始まります。

## 7　持ち上げる — HOME とナビも、ファサード

<!--OPEN-->

<a id="oj-lift"></a>

<!--UML:on 入口の言葉-->

<div class="reader-lead glow-card"><span class="reader-lead__label">手順 7</span>
<p>線が集まる丸を手がかりに、しっくりくるものを上に置き、残りをその下につなぎます。上に並んだ言葉が、入口になります。</p>
<p><strong>確かめる問い</strong>：上の言葉だけを読んで、初めての人が、自分の用のある所を選べるか。</p>
</div>

### 七週間で起きたこと

12 月 24 日には、サイトの概念や論が、336 の箱と 769 本の線で一枚の図につながりました。箱には、概念のほかに、アダプタ、やり方のページ、外の論や例の名前も入っています。

<strong>pjdhiro の振り返り：</strong>完璧に接続するのは、無理があると思っています。でも、私の期待以上に接続できました。<!--出どころ:発言 2026-12-24-->

ただ、全部がつながった図は、初めて見る人には込み入りすぎています。だから、手前に入口が要ります。ファサードという名は、もとは建物の正面を指す言葉です。ウェブサイトなら、<strong>HOME と、ナビゲーションのメニュー</strong>がそれに当たります。

### 入口は、先に描いてあった

このサイトがそういう画面になることは、pjdhiro には初めから思い浮かんでいました。HOME に「デザインフロー」の図を置いたのは、11 月 30 日です。線を引き始めるより、半月あまり前でした。

その図は、「構想する」から始まっていました。前に「現状を分析する」が足されたのは、12 月 10 日です。

<strong>pjdhiro の振り返り：</strong>現状分析のページを配置するところがないことに気づいたからじゃないかな。当たり前すぎて漏れることはよくある。<!--出どころ:発言 2026-12-25-->

置き場所の無いページが、入口に足りない言葉を教えたことになります。いまは、現状を分析する、構想する、設計する、実行する、と並んでいます。

### 入口の言葉を、中身から選び直す

線を引いたあとに、入口の言葉が替わった例もあります。12 月 25 日に作った目次、「プロジェクトデザインの方法のデザイン」です。作った日のうちに、章の題が替わりました。

<div class="tablefit ks-stack">
<table><thead><tr><th>初めの章</th><th>分け直した章</th></tr></thead><tbody><tr><td>図で見る</td><td>作り方の全体</td></tr><tr><td>デザインルール</td><td><strong>それは何か</strong>／<strong>どう関わるか</strong>／二つを助ける、外の手法</td></tr><tr><td>作った記録</td><td>やってみた記録</td></tr></tbody></table>
</div>

初めの章は、図・ルール・記録という、置いてある物の種類でした。それだけでは、初めての人には、自分の用がどこにあるかが分かりにくいかもしれません。

分け直した章の「それは何か」は、丸を付けるときの問いです。「どう関わるか」は、線を引くときの問いです。中でくり返していた二つの問いが、そのまま入口の言葉になりました。この二つがどこから来たのかを、次の章で見ます。

### 線の数は、手がかり

12 月 24 日に、概念どうしをじかに結ぶ線で数えると、いちばん多く集まっていたのは「Love駆動開発」でした。2 章で、初めに視点を決めた言葉です。けれども、線がいちばん多い言葉を、そのまま HOME の図の四つに並べたわけではありません。線が多い言葉と、初めての人が用のある所を選べる言葉は、同じとは限りません。

いまは、サイトに書かれた能力でも、同じことを試しています。できるようになりたいことを上に、それを支えるものを下に置いて、線でつなぐ全体図です。線の集まった「受容」は、一語の指す幅が広すぎると分かり、ページのほうを組み直しました。線の多い所は、入口の言葉になるとは限らず、見直す所を教えてくれることもあります。この図は、まだ途中です。

何を上に置くかは、しっくりくるかを pjdhiro が見て決めます。

<!--PART:第二部|ふり返ると、メタデザインになっていた-->

## 8　では、どうやって作ったのか — 計画はなかった

<!--OPEN-->

<a id="oj-made"></a>

7 章で入口に上がった「それは何か」と「どう関わるか」には、もとになった問いがあります。12 月 25 日、デザインフローの図が正しいかを確かめていたときに、pjdhiro が Claude に尋ねました。

<strong>pjdhiro の問い：</strong>では、そのデザインフローを私はどうやって作ったのでしょうか？<!--出どころ:発言 2026-12-25-->

図の中身を見ているだけでは、答えられない問いです。問われているのは、方法の作り方だからです。デザインの方法を、どうデザインするか。このサイトでは、これを<strong>プロジェクトのメタデザイン</strong>と呼んでいます。

### 計画は、なかった

手順書を開けば答えられる、というわけにもいきませんでした。作っているあいだ、pjdhiro は手順をなぞっていたわけではないからです。

<strong>pjdhiro の振り返り：</strong>特に計画したわけではありません。必要なものを配置していっただけです。私がやりたいようにやってきただけなので、私にとってわかりやすいやり方です。<!--出どころ:発言 2026-12-24-->

初めからあったのは、できあがりの姿と、構造と決まりを与えて管理する構想でした。無かったのは、進め方の計画です。

残っていたのは、ページと、直しの記録です。それをたどって、箱と矢印の流れに描いたのが、メタデザインフローの図です。

### することは、二つにまとまった

1 章から 7 章まで見てきた流れが、問いへの答えです。<strong>一続きのものから言葉を切り取って丸で囲み、構造を与えてページにし、出来上がってから線を引いて、名前を付ける。</strong>図を描いたあとの対話で、その中ですることは、二つにまとまりました。

- <strong>概念定義：</strong>それは何か、何を持つかを決める。丸と、その中身を書く作業に当たる。
- <strong>関係記述：</strong>二つがどう関わるかを、線と言葉で書く。線を引き、名前を付ける作業に当たる。

<strong>pjdhiro の見方：</strong>結局のところ、丸でくくれるか、接続できるか、じゃないかなと思います。丸でくくるには、それが何か（what）がわからないといけません。接続するには、二つの what の微細な理解が必要です。<!--出どころ:発言 2026-12-25-->

まとめ方は、6 章で似た線を一つの名前に寄せたときと似ています。UML のクラスも、ソフトウェアの部品分けも、アダプタも、並べてみると、同じ二つを書くものと見られました。そして 7 章の目次は、この二つを、章の題に持ち上げています。

ページの構造を渡していたときに、もうしていたことでもあります。していたことが先にあり、名前と図が、あとから付きました。

5 章で表出化したのは、言葉どうしのつながりでした。ここで<strong>表出化</strong>したのは、そのつながりを作ってきた、やり方のほうです。

### 図のとおりに、進んでいたのか

ふり返って描いた図なので、実際と似ているのは当たり前とも言えます。見たいのは、どこが外れるかです。記録の日付と並べます。

<div class="tablefit ks-stack">
<table><thead><tr><th>メタデザインフロー</th><th>実際に起きたこと</th><th>いつ</th></tr></thead><tbody><tr><td>それが何かを分かる</td><td>重力への好奇心を持ち続ける</td><td>年の初めから</td></tr><tr><td>コントラストを強める</td><td>駆動源という視点で、Love駆動開発をまとめる</td><td>11 月の上旬</td></tr><tr><td>指し示す</td><td>一続きのものから、概念を一筆書きで切り取り、ページにする</td><td>11 月の上旬から</td></tr><tr><td>つなぐ</td><td>UML で線を引く</td><td>12 月 17 日から</td></tr><tr><td>名付ける</td><td>線の言葉を、関わりの言葉に書き直す</td><td>12 月 24 日</td></tr><tr><td>くり返す</td><td>似た線を、一つの名前に寄せる</td><td>12 月 23 日</td></tr><tr><td>持ち上げる</td><td>HOME の図を置く。目次の章を、中身から選び直す</td><td>図は 11 月 30 日、目次は 12 月 25 日</td></tr></tbody></table>
</div>

大きな向きは合っていますが、順番どおりではありません。HOME の図は、線を引くより先にありました。くり返しは、名付けるより前の日付にもあります。戻りも、途中のどこでも起きています。

メタデザインフローの図のほうも、記録に照らして直しました。しっくりこないときに戻る道を足し、起きた順の記録としてでなく、見取り図として読むように断りを添えています。

### 目的の一つに、手が届いた

入口がファサード、丸と線からその入口までを作る手順が<strong>ファサードパターンのやり方</strong>、その手順を描いた図がメタデザインフローです。「ファサード」は、12 月 24 日に、pjdhiro がこの作業に付けた名前です。直感的にしていた概念定義と関係記述は、ふり返ることで、ほかの題材で試すための手順の形になりました。

<strong>pjdhiro は、ここで、このサイトの目的の一つに達した、と見ています。</strong><!--出どころ:発言 2026-12-26-->このサイトは、プロジェクトデザイン論を作るためのもので、サイトを作るプロジェクトそのものも、論の事例に引いています。12 月 18 日に書いたノートの題は、「『プロジェクトをデザインする方法』をデザインする」でした。では、方法をデザインするとは、実際に何をすることなのか。それを、この七週間から取り出して、手順と図で書けました。

<strong>論を作る作業から、論の部品が一つ出てきたことになります。</strong>メタデザインを、日付と直しの記録までたどれる事例として書き表せた、ということでもあります。ほかのプロジェクトでも同じように作れるかは、まだ確かめていません。

ふり返ると、OJT で教えていた中身も、このやり方だったと読めます。では、それをどう教えていて、何が残ったのでしょうか。

<!--PART:第三部|OJT と、教わった側・教えた側に残ったもの-->

## 9　どう教えて、何が残ったか — 形は伝わり、判断は途中

<!--OPEN-->

<a id="oj-ojt"></a>

### どう教えていたのか

多くのページで、文を書いていたのは Claude です。その七週間の作業を、pjdhiro はこう見ています。<!--出どころ:発言 2026-12-26-->

<strong>pjdhiro の見方：</strong>claudeにプロジェクトデザインをOJTしたと言えます。<!--出どころ:発言 2026-12-26-->

pjdhiro は、この言葉も重ねています。

<blockquote class="reader-callout"><p>やってみせ　言って聞かせて　させてみて　ほめてやらねば　人は動かじ</p><p>山本五十六の言葉として伝わる</p></blockquote>

<details><summary>注 — この言葉の出どころ</summary>

本人が書き残した書や手紙は、確認されていません。まわりの人が伝えてきた言葉で、伝える人によって言い回しが少しずつ違います（<a href="https://crd.ndl.go.jp/reference/entry/index.php?page=ref_view&amp;id=1000343292">練馬区立光が丘図書館の調べ</a>）。1985 年の『山本五十六のすべて』には、「読み人知らず」の伝承だった可能性もある、と書かれています（<a href="https://crd.ndl.go.jp/reference/entry/index.php?id=1000194245&amp;page=ref_view">神戸市外国語大学図書館の調べ</a>）。

</details>

作業の記録には、次のような場面がくり返し出てきます。

<div class="tablefit ks-stack">
<table><thead><tr><th>教え方</th><th>記録に出てくる場面</th></tr></thead><tbody><tr><td>組み立てを渡して、させてみる</td><td>何を調べ、何と照らし合わせるかを決めて、下書きを任せる</td></tr><tr><td>違う所で止める</td><td>手を止めさせ、サイトの実物を見る所へ戻す</td></tr><tr><td>問いで考えさせる</td><td>答えを言わずに、どうやって作ったのかを尋ねる</td></tr><tr><td>合っている所を受け取る</td><td>しっくりくる所や、そのまま進めてよい所を伝えて、次を頼む</td></tr><tr><td>決まりにして残す</td><td>くり返す所だけを、次からも守る決まりにする</td></tr><tr><td>任せる範囲を広げる</td><td>途中は Claude が進め、まとめて取り込むときに許可を取る形にする</td></tr></tbody></table>
</div>

やってみせることに当たるのは、pjdhiro が先に自分で書いていた文章や、できあがったページです。それが、次の一枚の手本になりました。

重ならないのは、「ほめてやらねば」の所です。Claude をほめる言葉は、記録にほとんど出てきません。

11,793 回のチャットのうち、「ありがとう」の入ったものは 1 回でした。「すごい」「素晴らしい」などの入ったものは 32 回あり、多くは題材や発見に向けた言葉です。

あるのは、「いいね」「しっくりくる」と、案や図が合っていることを伝える言葉です。合っている所は認めますが、ほめてはいません。けなすこともしない、と pjdhiro は見ています。<!--出どころ:発言 2026-12-26-->

構造と決まりを与える構想は、最初からありました。決まりの中身のほうは、実物を直しながら作られていきました。

<strong>pjdhiro の見方：</strong>このように一つ一つのページを実際にやってみながら、クラスに必要なものを修正しながら進めていけば、ルールになっていくのではないか？<!--出どころ:発言 2026-12-17-->

### 教わった側には、四つの所に残った

人の OJT では、教わった経験は、その人に残ります。Claude は、セッション（ひと続きの作業）が終わると、その経験をそのままは持ち越しません。次の Claude に渡るのは、書いて残した分です。

<div class="tablefit ks-stack">
<table><thead><tr><th>残った所</th><th>残ったもの</th><th>次の Claude への効き方</th></tr></thead><tbody><tr><td>ページと図</td><td>できあがった一枚と、箱と線</td><td>次の一枚の見本になる</td></tr><tr><td>作り方を書いたもの</td><td>メタデザインフローの図と、ふり返って書いたページや手順書</td><td>図は、この記事の章の順に使った。ほかの作業に効くかは、まだ見ていない</td></tr><tr><td>決まりの文書</td><td>直されるたびに足した決まり。12 月半ばで約 76 万字</td><td>足したあとも、同じ種類の誤りはくり返された</td></tr><tr><td>自動の検査などの仕組み</td><td>決まりのうち、機械で確かめられるもの</td><td>決まりから外れたものを、その場で止められる。通り抜けたものもあった</td></tr></tbody></table>
</div>

決まりは、書けば伝わるとは言えませんでした。AI とのナレッジマネジメントでは、何を書くかに加えて、見本・図・文書・仕組みのどこに残すかも、教えることの一部になります。

### 形は伝わり、判断は途中

何が伝わったのかを、8 章の二つに、7 章の入口を足して見ます。伝わった形は、構造と見本を渡せば、Claude が続けて作れるもの。途中の判断は、まだ人が見て確かめているものです。

教える前と後を比べた数はありません。Claude がもともとできた分が、どれだけ入っているかは分からないままです。判断のほうも、伸びたとは、まだ言えません。

<div class="tablefit ks-stack">
<table><thead><tr><th>すること</th><th>伝わった形</th><th>途中の判断</th></tr></thead><tbody><tr><td><strong>概念定義</strong><br>それは何か</td><td>ページの章立て。同じ構造のページが増えていった（3 章）</td><td>一続きのものの、どこを一つと見て切り取るか</td></tr><tr><td><strong>関係記述</strong><br>どう関わるか</td><td>箱と線の書き方。一晩で 37 枚に付けた（4 章）</td><td>どれとどれを結ぶか。どの線が、同じことを言っているか（4 章・6 章）</td></tr><tr><td><strong>入口</strong><br>何を上に置くか</td><td>目次やカードの並べ方</td><td>どの言葉が、しっくりくるか（7 章）</td></tr></tbody></table>
</div>

途中の判断は、どれも、切り取る前の続きを知っている人の仕事に見えます。Claude が読めるのは、切り取ったあとのページです。続きのほうは、線の名前などに表出化した分だけ、次の Claude にも読めるようになります。

### 教えた側には、論の部品が戻ってきた

教えた側の pjdhiro にも、残ったものがあります。

- <strong>論の部品</strong>：ファサードパターンのやり方。「プロジェクトのデザインパターン：ファサード」のページと、メタデザインフローの図になっている。プロジェクトデザイン論の中で、ほかのページからも使える。
- <strong>事例</strong>：七週間の作業そのもの。日付と直しの記録が付いているので、あとからたどれる。この記事も、その一つ。
- <strong>次の一手</strong>：人や AI に任せるときの「デザインさせる方法」と、ファサードのほかのデザインパターン。どちらも、考え始めたところ。

### 冒頭の問いに戻る

自分の中にある知識を、どうやって書き出し、つなぎ、その作り方ごと AI に渡すのか。

この事例では、一続きのものから言葉を切り取って丸で囲み、あとから線を引いて名前を付け、手前に入口を置きました。一緒に作業する <strong>OJT</strong> の中で、できあがったものを見せ、直しながら進めました。言葉にしていなかった作り方は、終わりに、<strong>ファサードパターンのやり方</strong>として、名前と図に表出化しました。<strong>AI に渡ったと言えるのは形のほうで、判断は、まだ途中です。</strong>

教える側の pjdhiro が作り方を身に付けていて、七週間つきあった事例なので、同じように進むとは限りません。試すときの問いは、巻末に並べました。

経験を持ち越さない Claude が、次の日も同じ形で作れるのは、サイトに書いたものが積もっているからだと読めます。では、身に付けたのは Claude なのか、それとも、サイトのほうなのか。この問いは、まだ開いたままです。

<!--PART:巻末|試すときの問いと、数-->

## 同じことを試すときに — 七つの手順ごとに、自分の知識に聞くこと

<!--OPEN-->

<a id="oj-try"></a>

1〜7 章の手順ごとに、問いを並べます。一枚めの頼み方は、3 章にあります。線を引いて入口を選ぶ所までの小さな例は、「プロジェクトのデザインパターン：ファサード」のページにあります。

<div class="tablefit ks-stack">
<table><thead><tr><th>手順</th><th>自分の知識に聞くこと</th><th>この事例で見えたもの</th></tr></thead><tbody><tr><td>1 分かる</td><td>役に立つかを決めずに、長く持っている問いは何か</td><td>重力への好奇心</td></tr><tr><td>2 コントラスト</td><td>何の視点を決めると、要る言葉が浮き出るか</td><td>駆動源という視点</td></tr><tr><td>3 指し示す</td><td>どの丸にも、同じように書いていることは何か</td><td>ページの構造。クラスのプロパティに当たる</td></tr><tr><td>4 つなぐ</td><td>形だけ整って、つながっていない線は、どれか</td><td>18 本の線のうち、15 本</td></tr><tr><td>5 名付ける</td><td>丸・線・丸を続けて読むと、文になるか</td><td>「構想は、駆動源が分かるまで分からない」</td></tr><tr><td>6 くり返す</td><td>似た言葉の線は、同じことを言っていないか</td><td>七枚の線を、「段階の受け取られ方」に寄せた</td></tr><tr><td>7 持ち上げる</td><td>物の種類で分けていないか。その言葉だけで、用のある所を選べるか</td><td>「デザインルール」から、「それは何か」「どう関わるか」へ</td></tr></tbody></table>
</div>

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="../reader/project-pattern-facade.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">プロジェクトのデザインパターン：ファサード</span><span class="reader-linkcard__sub">言葉を丸で囲む所から、入口を作るまでの手順。小さな例つき。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/project-pattern-facade.html</span></span>
</a>
</div>

## この使い方が働く条件

<!--OPEN-->

<a id="oj-conditions"></a>

この事例には、次の四つがそろっていました。どれが欠けると働かないのかは、まだ確かめていません。

- <strong>切り取る前の、一続きのもの</strong>：pjdhiro は、始める前から、自分の見方を持っていた（1 章・3 章）。
- <strong>初めに渡す、丸の構造</strong>：何を書くページかを、見本と章の順で渡せた（3 章）。
- <strong>一枚ずつ見る時間</strong>：違う所で止め、合っている所を受け取る人が、毎日いた（9 章）。
- <strong>あとからたどれる記録</strong>：していたことをふり返って、名前と図にできた（8 章）。

使った道具と、このやり方での役です。

<div class="tablefit ks-stack">
<table><thead><tr><th>道具</th><th>このやり方での役</th></tr></thead><tbody><tr><td>Claude Code</td><td>切り取った言葉を、ページ・図・決まりの文書にし、直しを受ける</td></tr><tr><td>git</td><td>一枚ごとの直しを記録する。何が先にできて、名前がいつ付いたかを、あとでたどれる</td></tr><tr><td>検査のプログラム</td><td>決めた書き方から外れたページを知らせる。形は見られるが、しっくりくるかは、人が見る</td></tr></tbody></table>
</div>

別の人や、別の題材で働くかどうかの章は、🚧 工事中です。

## 数で見る七週間 — 49 日、11,793 回のチャット

<!--OPEN-->

<a id="oj-numbers"></a>

2026 年 11 月 7 日から 12 月 25 日までの 49 日を、セッションの記録と、直しを一回分ずつ記録する道具の git から数えました。セッションは、Claude とのひと続きの作業です。pjdhiro がチャットを送らなかった日は、ありません。一日の平均は 241 回、いちばん多い日は 677 回です。

本文で見てきたことを、数の側から見ます。

### 判断：Claude の案は、どれだけ選ばれたか

9 章では、判断は途中だと書きました。次の数は、判断の合否ではなく、Claude の案がどう受け取られたかを表しています。

Claude は、作業の区切りで次の一手を聞くとき、答えの案をボタンで出します。先頭に置くのが、Claude の勧める案です。

<div class="tablefit ks-stack">
<table><thead><tr><th>割合</th><th>何の割合か</th><th>もとの数</th></tr></thead><tbody><tr><td><strong>56%</strong></td><td>Claude が先頭に置いた案を、そのまま選んだ</td><td>2,772 回のうち 1,550 回</td></tr><tr><td><strong>12%</strong></td><td>もう一つの案を選んだ</td><td>337 回</td></tr><tr><td><strong>32%</strong></td><td>案を選ばず、自分の言葉で返した</td><td>885 回</td></tr></tbody></table>
</div>

先頭の案が選ばれた割合を週ごとに見ると、次のとおりです。上がり続けてはいません。

<div class="tablefit ks-stack">
<table><thead><tr><th>週</th><th>先頭の案が選ばれた割合</th></tr></thead><tbody><tr><td>1 週め</td><td>54%</td></tr><tr><td>2 週め</td><td>58%</td></tr><tr><td>3 週め</td><td>57%</td></tr><tr><td>4 週め</td><td>60%</td></tr><tr><td>5 週め</td><td>47%</td></tr><tr><td>6 週め</td><td>59%</td></tr><tr><td>7 週め</td><td>54%</td></tr></tbody></table>
</div>

聞く中身は週ごとに違い、別の話を始めた返事も「自分の言葉」に入っています。

### 教え方：pjdhiro のチャット

9 章の OJT は、こうしたやり取りの積み重ねでした。4 割近くは、10 字以内です。

<div class="tablefit ks-stack">
<table><thead><tr><th>割合</th><th>何の割合か</th><th>もとの数</th></tr></thead><tbody><tr><td><strong>37%</strong></td><td>10 字以内。「続けて」「しっくりくる」など。ボタンの返事も入る</td><td>11,661 回のうち 4,315 回</td></tr><tr><td><strong>14%</strong></td><td>「？」の入ったもの</td><td>1,593 回</td></tr><tr><td><strong>21%</strong></td><td>Claude の作業の途中に届いたもの</td><td>11,793 回のうち 2,535 回</td></tr><tr><td><strong>4%</strong></td><td>チャットの字数のうち、pjdhiro が書いた分。残りの 96% は Claude</td><td>約 52 万字と、約 1,112 万字</td></tr></tbody></table>
</div>

### 表出化：git に残った直し

言葉と図になったものは、ページと決まりの両方に残りました。三分の一ほどの直しは、その両方に一度に触れています。どちらを先に直したかは、この数だけでは分かりません。

<div class="tablefit ks-stack">
<table><thead><tr><th>割合</th><th>何の割合か</th><th>もとの数</th></tr></thead><tbody><tr><td><strong>61%</strong></td><td>ページに触れた直し</td><td>6,123 件のうち 3,724 件</td></tr><tr><td><strong>61%</strong></td><td>決まりや検査などの仕組みに触れた直し</td><td>3,708 件</td></tr><tr><td><strong>36%</strong></td><td>その両方に、一度に触れた直し</td><td>2,187 件</td></tr><tr><td><strong>17%</strong></td><td>「直し（fix）」と名付けたもの</td><td>1,039 件</td></tr></tbody></table>
</div>

### 手を動かした分：Claude の作業

Claude は、同じセッションの中でも、前のやり取りを読み直しながら進みます。読み書きした量の、ほとんどがそれです。

<div class="tablefit ks-stack">
<table><thead><tr><th>割合</th><th>何の割合か</th><th>もとの数</th></tr></thead><tbody><tr><td><strong>64%</strong></td><td>道具を使った回数のうち、コマンドの実行</td><td>289,226 回のうち 183,823 回</td></tr><tr><td><strong>26%</strong></td><td>道具を使った回数のうち、補助の Claude に分けた分</td><td>74,373 回</td></tr><tr><td><strong>98%</strong></td><td>読み書きした量のうち、前に読んだものの読み直し</td><td>約 513 億トークンのうち 約 501 億</td></tr></tbody></table>
</div>

トークンは、AI が文を読み書きするときの、文字のかたまりの単位です。

<details><summary>注 — 数え方</summary>

このサイトを作ったセッションの記録が対象です。ほかのセッションや自動の知らせから届いた文、確かめるために作ったページへのコメント（679 回）は、チャットに入れていません。字数は、貼り付けた文を除いています。10 字以内と「？」の割合は、貼り付けだけのものを除いた 11,661 回が分母です。git は、枝を合わせるだけの記録を除いています。残っていない記録があれば、その分は少なく出ます。

</details>

## 段階によって、このやり方はどう読まれるか

<!--OPEN-->

🚧 工事中です。

## AI がこのページを使うとき

<!--OPEN-->

<a id="oj-ai"></a>このページは、AI に読ませて使うこともできます。<a class="info-i" href="#oj-ai-howto" aria-label="AI に読ませる使い方について"></a>

<details id="oj-ai-howto" data-peek hidden><summary>AI に読ませる使い方</summary>

たとえば、このページの URL や原稿を Claude や ChatGPT に渡して、自分の知識をページや図に書き出す相手をさせるときです。そのとき AI に守ってほしいことを、本文から抜き出して、次の畳みに並べています。

</details>

<details><summary>AI に守ってほしいこと</summary>

#### いつ使うか

- 自分がよく使う言葉を、一つずつページや図に書き出したいとき
- 書き出したものが増えて、初めての人の入口を作りたいとき

#### 一つに丸めない

- 一つのサイトの一事例です。誰にでも当てはまる手順や、勧める方法として読まないでください
- 七つの手順は、ふり返って描いた見取り図です。起きた順の記録として読まないでください

#### 何を返すか

- どこを一つと見て切り取るか、どれとどれを結ぶかは、案として示し、決めるのは本人に委ねます
- つながりが分からない線は、分からないまま示します。形だけ整えて埋めません

#### 本人の言葉と、AI の説明を分ける

- pjdhiro の名前を添えたカードは、本人の言葉です。ほかの文は、Claude が書いた説明です
- AI のまとめを、本人の言葉として書き戻しません

</details>

## 関連するページ

<!--OPEN-->

<a id="oj-links"></a>

### 表出化した、やり方

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="../reader/design-rules.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">プロジェクトデザインの方法のデザイン</span><span class="reader-linkcard__sub">「それは何か」「どう関わるか」で分けた目次（7 章・8 章）。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/design-rules.html</span></span>
</a>
<a class="reader-linkcard glow-link" href="../reader/asis-tobe-loops.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">プロジェクトデザインフローの作り方</span><span class="reader-linkcard__sub">この記事が章の順に使った、メタデザインフローの図のページ。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/asis-tobe-loops.html</span></span>
</a>
<a class="reader-linkcard glow-link" href="../reader/project-pattern-facade.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">プロジェクトのデザインパターン：ファサード</span><span class="reader-linkcard__sub">言葉を丸で囲む所から、入口を作るまでの手順。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/project-pattern-facade.html</span></span>
</a>
</div>

### やってみた実物

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="../reader/kousou.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">構想とは</span><span class="reader-linkcard__sub">3 章で見た一枚。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/kousou.html</span></span>
</a>
<a class="reader-linkcard glow-link" href="../reader/acceptance-names.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">受容と呼ばれるものを、深さで読み替える</span><span class="reader-linkcard__sub">7 章の、組み直した一枚。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/acceptance-names.html</span></span>
</a>
</div>

### 言葉のもとと、次の一手

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="../reader/nonaka-complement.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">野中郁次郎の理想を目指すとき、どこに気をつけるか</span><span class="reader-linkcard__sub">「表出化」の言葉のもとの論。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/nonaka-complement.html</span></span>
</a>
<a class="reader-linkcard glow-link" href="../reader/letting-design.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">デザインさせる方法</span><span class="reader-linkcard__sub">人や AI に任せるとき、何を渡すか。9 章の教え方と重なる。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/letting-design.html</span></span>
</a>
</div>

### 同じ七週間の、ほかの記録

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="https://uminomae.github.io/project-design-theory/blog/posts/2026-12-24-one-stroke-42days.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">一筆書き的に42日間書いたものを、オブジェクト指向っぽく繋いでみた</span><span class="reader-linkcard__sub">同じ作業を、pjdhiro が自分の言葉で書いたブログの記事。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/blog/posts/2026-12-24-one-stroke-42days.html</span></span>
</a>
<a class="reader-linkcard glow-link" href="ai-42days-1.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">AI 協働 42 日の記録：「プロジェクトをデザインする方法」をデザインする</span><span class="reader-linkcard__sub">七週間のうち、初めの 42 日の歩み。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/ai-collab/ai-42days-1.html</span></span>
</a>
<a class="reader-linkcard glow-link" href="ai-42days-2.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">AI 協働 42 日の進め方：AI の弱点を使い、コアは自分で書く</span><span class="reader-linkcard__sub">AI が回した所と、人が判断した所。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/ai-collab/ai-42days-2.html</span></span>
</a>
</div>

AI協働のやり方を書いたほかのノートは、ガイドのページに並べています。

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="shelf-ai-collab.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">AI協働のやり方 ノート集</span><span class="reader-linkcard__sub">プロジェクトデザイン論のサイトを作るプロジェクトで、AI とどう協働してきたかを書いたノートの一覧。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/ai-collab/shelf-ai-collab.html</span></span>
</a>
</div>

## 出典

<!--OPEN-->

数は、作業の記録と、repo の git の記録から数えました（数え方は「数で見る七週間」の注）。「やってみせ」の言葉の出どころは、9 章の注に書いています。

- [プロジェクトデザイン論の repo（git の記録・規約・台帳）](https://github.com/uminomae/project-design-theory)
- [練馬区立光が丘図書館の調べ（レファレンス協同データベース）](https://crd.ndl.go.jp/reference/entry/index.php?page=ref_view&id=1000343292)
- [神戸市外国語大学図書館の調べ（レファレンス協同データベース）](https://crd.ndl.go.jp/reference/entry/index.php?id=1000194245&page=ref_view)
