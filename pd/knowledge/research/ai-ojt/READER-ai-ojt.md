# AI に OJT：一筆書きから、ファサードパターンのやり方を表出化した七週間のケーススタディ

<!--分類「AI 協働のやり方」のノート（カテゴリ 全体の進め方・工事中・2026-12-27）。引いた言葉の出どころは decisions.md の「出すと決めた本人の言葉」とブログの記事。2026-12-30 に、工事中のまま main に出した-->

<div class="reader-lead glow-card" id="oj-gist"><span class="reader-lead__label">ざっくりいうと</span>
<p>このサイトの作者 pjdhiro が、プロジェクトデザイン論のサイトを一緒に作りながら、AI の Claude にデザインのやり方を教えた（<strong>OJT</strong> した）<strong>七週間</strong>（2026 年 11 月 7 日〜12 月 25 日）の記録です。OJT は、実際の仕事をしながら教えることです。</p>
<p>問い：直感でしているデザインのやり方を、<strong>AI にどう教える</strong>のでしょうか。</p>
<p>今のところの答え：見本を渡し、構造と決まりを言葉で伝え、一枚ずつ作らせて、直す。このくり返しで、<strong>形は残り、判断は途中</strong>です。</p>
<p>骨格：していたことを、あとから描いた七つの手順でたどり、教え方と残ったものを見て、何のやり方だったのかをふり返ります。</p>
</div>

<p class="reader-summary__title">概要</p>

<div class="reader-lead"><span class="reader-lead__label">問い</span>
<p>pjdhiro は、直感でしているデザインのやり方を、AI の Claude にどう教えたのでしょうか。</p>
</div>

<div class="reader-lead"><span class="reader-lead__label">今の答え</span>
<p>教え方は、<strong>やってみせ、させてみる</strong>ことでした。ページの構造と見本を渡すと、Claude は、同じ章立てと図の描き方で、ページを続けて作りました。何を切り取り、何とつなぐかの判断は、まだ人が一枚ずつ確かめています。</p>
<p>教えたのは、<strong>ファサードパターン</strong>です。込み入った中身の手前に、簡単な入口を置く作り方です。一つの概念を切り取り、中身を書き、線でつなぎ、入口を置きます。</p>
<p>教えるうちに、pjdhiro が直感でしていたやり方も、言葉と図になりました（<strong>表出化</strong>）。</p>
</div>

<p class="reader-lead"><span class="reader-lead__label">注意</span>一つのサイトの一事例です。pjdhiro の名前を添えた引用の枠が本人の言葉で、地の文と、出来事の並べ方は Claude によります。</p>

<!--UML:operations ファサードパターンのやり方 | pjdhiro | このページ | 順なし | 案内だけ-->

<!--FIGURE:ai-ojt-uml-->

<!--PART:第一部|一つの概念を切り取り、分解し、つなぐ七つの手順-->

<!--PARTLEAD-->

この七週間は、概念を一枚ずつ説明するページを作っていきました。ここからは、ページを「丸」、ページどうしの関わりを「線」と呼びます。

手順ごとに、pjdhiro がしていたことを見ます。手順 2 からは、それを Claude にどう渡し、Claude がどう受け取ったかも見ます。

七週間の作業は、いくつもの区切り（セッション）に分かれています。Claude が次の区切りへ持ち越すのは、ページ・図・決まりや、決まりから外れたページを知らせるプログラム（検査）などの形で、書き残した分です。

<!--/PARTLEAD-->

## 1　それが何かを分かる — 役に立てるためでない、重力への好奇心

<!--OPEN-->
<a id="oj-know"></a>

<!--UML:on 重力への好奇心-->

<div class="reader-lead glow-card"><span class="reader-lead__label">手順 1</span>
<p>これから書こうとするものと、それに関わるものが、それぞれ何かを知ります。すっかり分かってから始めるのではなく、作りながら、分かっていない所へ戻ります。</p>
</div>

pjdhiro が、七週間より前から長く持っていたのは、重力への好奇心でした。物理でいう、あの重力です。役に立てるために調べていたのではありません。

この好奇心が、サイトの中心にある Love駆動開発につながります。Love駆動開発は、目標や意欲や構想がなぜ生まれるのかを、もう一段探そうとする見方です。pjdhiro が自分の素朴な体験から組み立てたので、素朴体験論と呼んでいます。重力とどうつながるのかは、次の章で見ます。

## 2　コントラストを強める — 「Love は重力のようだ」で、Love駆動開発を切り取った

<!--OPEN-->
<a id="oj-contrast"></a>

<!--UML:on 駆動源という視点-->

<div class="reader-lead glow-card"><span class="reader-lead__label">手順 2</span>
<p>ノイズを減らし、周りとの差を出して、重要なことが浮き出て見えるようにします。どこから見るかという視点が決まると、差が見えてきます。</p>
</div>

重力への好奇心から、「Love は重力のようだ」という気づきが生まれました。重力の中心は、動かず、自分からは見えないのに、周りのすべてを回しています。Love にも、そういう所がないか、という見方です。ここでの Love は、恋愛だけを指す言葉ではありません。

そこで決まったのが、何が人やプロジェクトを動かしているのか、という視点です。このサイトでは、それを「<strong>駆動源</strong>」と呼びます。この視点で一つに切り取った概念が、<strong>Love駆動開発</strong>です。説明しようとすると、要る言葉が浮き出てきます。

#### Claude への渡し方

どこを切り取るかは、言葉で伝えました。11 月 9 日、Claude は、Love駆動開発の読み物を、経営学の話として組み直す案を出しました。pjdhiro が見ていたのは駆動源で、経営学は、それが当てはまる領域の一つです。この違いを決まりに書いて、Claude に渡しました。

## 3　指し示す — Love駆動開発というクラスの中身を、一筆書きで書く

<!--OPEN-->
<a id="oj-point"></a>

<!--UML:on 一続きのもの-->

<div class="reader-lead glow-card"><span class="reader-lead__label">手順 3</span>
<p>重要なことを一つずつ取り出し、それは何かを言って、丸を付けます。一つの丸には、一つのことを入れます。指し示せないときは、手順 1 へ戻り、それが何かを知るところからやり直します。</p>
</div>

次は、切り取った Love駆動開発の中身です。pjdhiro は、一つの<strong>クラス</strong>（概念と、その中身をひとまとまりにしたもの）に、性質（プロパティ）や働き（メソッド）を書いていくように、Love駆動開発を分解していきました。浮き出てきた言葉を、一つずつ概念として取り出します。

切り取る前は<strong>一続きのもの</strong>だったので、切り取っていく順も、一本の線でたどれます。「<strong>一筆書き</strong>」と呼んでいるのは、この感覚です。

<details id="oj-fig-cut" data-peek hidden><summary>図の読み方：一筆書きで切り取っていった丸</summary>

- **丸**：ページの一枚ずつ。17 枚に絞って描いた。真ん中の Love駆動開発は、はじめに切り取った概念。
- **赤い点線**：まわりの 16 枚が生まれた順。11 月 12 日の「安心」から、12 月 11 日まで。
- **仮のもの**：丸の置き場所と、同じ日のページの順。

</details>

<figure class="glow-card reader-figure" data-zoom data-zoom-title="一筆書きで切り取っていった丸"><p class="fig-title"><b>一筆書きで切り取っていった丸</b> <a class="info-i" href="#oj-fig-cut" aria-label="図「一筆書きで切り取っていった丸」の読み方"></a></p><svg xmlns="http://www.w3.org/2000/svg" class="fig-compact fig-w30" viewBox="0 0 450 510" role="img" aria-label="概念を丸で囲んで平面に並べ、一筆書きの順にたどった図"><g stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.8" fill="none"></g><path d="M118 46C138 44 197 34 236 36C275 38 324 44 352 58C380 72 408 104 404 122C400 140 329 149 330 166C331 183 397 200 408 222C419 244 409 279 394 300C379 321 317 329 318 346C319 363 398 381 400 400C402 419 362 445 330 458C298 471 246 480 206 478C166 476 120 462 92 446C64 430 37 402 38 380C39 358 99 339 100 316C101 293 48 269 42 240C36 211 62 157 66 140" fill="none" style="stroke:var(--coral)" stroke-width="2.5" stroke-dasharray="7 5"/><ellipse cx="118" cy="46" rx="23" ry="18" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="118" y="51" text-anchor="middle" font-size="13.5" fill="var(--ink)">安心</text><ellipse cx="236" cy="36" rx="23" ry="18" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="236" y="41" text-anchor="middle" font-size="13.5" fill="var(--ink)">不安</text><ellipse cx="352" cy="58" rx="23" ry="18" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="352" y="63" text-anchor="middle" font-size="13.5" fill="var(--ink)">防衛</text><ellipse cx="404" cy="122" rx="23" ry="18" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="404" y="127" text-anchor="middle" font-size="13.5" fill="var(--ink)">思考</text><ellipse cx="330" cy="166" rx="23" ry="18" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="330" y="171" text-anchor="middle" font-size="13.5" fill="var(--ink)">推論</text><ellipse cx="408" cy="222" rx="23" ry="18" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="408" y="227" text-anchor="middle" font-size="13.5" fill="var(--ink)">止観</text><ellipse cx="394" cy="300" rx="23" ry="18" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="394" y="305" text-anchor="middle" font-size="13.5" fill="var(--ink)">構想</text><ellipse cx="318" cy="346" rx="38" ry="18" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="318" y="351" text-anchor="middle" font-size="13.5" fill="var(--ink)">デザイン</text><ellipse cx="400" cy="400" rx="38" ry="18" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="400" y="405" text-anchor="middle" font-size="13.5" fill="var(--ink)">感情処理</text><ellipse cx="330" cy="458" rx="23" ry="18" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="330" y="463" text-anchor="middle" font-size="13.5" fill="var(--ink)">感情</text><ellipse cx="206" cy="478" rx="52" ry="18" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="206" y="483" text-anchor="middle" font-size="13.5" fill="var(--ink)">プロジェクト</text><ellipse cx="92" cy="446" rx="23" ry="18" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="92" y="451" text-anchor="middle" font-size="13.5" fill="var(--ink)">計画</text><ellipse cx="38" cy="380" rx="23" ry="18" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="38" y="385" text-anchor="middle" font-size="13.5" fill="var(--ink)">負債</text><ellipse cx="100" cy="316" rx="45" ry="18" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="100" y="321" text-anchor="middle" font-size="13.5" fill="var(--ink)">知への信頼</text><ellipse cx="42" cy="240" rx="23" ry="18" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="42" y="245" text-anchor="middle" font-size="13.5" fill="var(--ink)">抱持</text><ellipse cx="66" cy="140" rx="23" ry="18" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="66" y="145" text-anchor="middle" font-size="13.5" fill="var(--ink)">信頼</text><ellipse cx="208" cy="250" rx="62" ry="27" style="fill:var(--white);stroke:var(--coral)" stroke-width="2.5"/><text x="208" y="255" text-anchor="middle" font-size="15" fill="var(--ink)">Love駆動開発</text></svg></figure>

取り出した概念も、それぞれが一つのクラスになり、一枚のページになります。

#### Claude への渡し方

渡したのは、丸の中に何を書くかという<strong>ページの構造</strong>です。どの丸も同じ種類の中身を持っていれば、数が増えても管理できます。

取り出したものは、<strong>オブジェクト指向っぽいか</strong>、で確かめます。オブジェクト指向は、ものごとを、性質と働きを持つまとまりに分け、つないで組み立てる考え方です。次の三つの問いを、はじめから Claude にも渡していました。

- 一つのものとして指せるか。
- 性質と働きを言えるか。
- ほかとつながるか。

<details><summary>頼み方の例 — 最初の一枚</summary>

下の頼み方は、当時のページの構造から、Claude が組み直したものです。〇〇には、自分がよく使うのに、人に説明しようとすると止まる言葉を入れます。

「〇〇とは」のページを一枚作ってください。章は、次の順にします。

1. これまで、どう言われてきたか
2. 一旦の定義
3. 人によって、どう受け取られそうか
4. 並べてみると、何に見えるか
5. まだ解けていない問い

出典は、本文を読んで確かめたものだけにしてください。推測は、推測と分かるように書いてください。

二枚めからは、できあがった一枚めを見本として渡せます。

</details>

## 4　つなぐ — 「簡単な推敲」のはずだった UML

<!--OPEN-->
<a id="oj-connect"></a>

<!--UML:on 関係のある丸どうし-->

<div class="reader-lead glow-card"><span class="reader-lead__label">手順 4</span>
<p>関係のある丸どうしを、線で結びます。つなげないときは、手順 1 へ戻り、つなぐ相手が何かを確かめます。</p>
</div>

丸の中身を書いていくと、そこに別の丸が出てきます。ほかの丸の性質を、そのまま受け継ぐ丸もあります。その関わりを、目に見える線にするのが、この手順です。

線は、ページが出来上がってから、<strong>UML</strong>（クラスと、そのつながりを図に描く、決まった書き方）で引きました。始める前の見込みを、pjdhiro はあとでこうふり返っています。

<strong>pjdhiro の振り返り：</strong>オブジェクト指向でコンテンツを整理するだけの簡単な推敲だと思ってました。<!--出どころ:発言 2026-12-23-->

#### Claude の受け取り方

Claude は、12 月 17 日に一枚ずつ試し、その日のうちに残りの 37 枚へ図を付けました。形は整っていました。

けれども、サイトの概念どうしは、ほとんどつながっていませんでした。翌日に全部のページの線を集めると、「これは、あれの一種」を表す線 18 本のうち、サイトの概念どうしを結んでいたのは 3 本です。残りの 15 本は、別々の言葉へ伸びていました。

「オブジェクト指向っぽいか」という問いは、渡してありました。けれども Claude は、それを書き方の指定として受け取り、図の形はそろえても、つながるかは確かめていませんでした。どれとどれを結ぶかという判断は、まだ伝わっていなかったようです。

そのあとは、一枚を直し、pjdhiro が見て、次へ進む形に戻りました。

<details id="oj-fig-line" data-peek hidden><summary>図の読み方：同じ丸に、線を引いたあと</summary>

- **線**：12 月 24 日の時点で、この 17 枚のあいだに UML で書かれていた関連。
- **線の無い丸**：まだ関連が書かれていなかったもの。

</details>

<figure class="glow-card reader-figure" data-zoom data-zoom-title="同じ丸に、線を引いたあと"><p class="fig-title"><b>同じ丸に、線を引いたあと</b> <a class="info-i" href="#oj-fig-line" aria-label="図「同じ丸に、線を引いたあと」の読み方"></a></p><svg xmlns="http://www.w3.org/2000/svg" class="fig-compact fig-w30" viewBox="0 0 450 510" role="img" aria-label="同じ丸のあいだに、線を引いた図"><g stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.8" fill="none"><path d="M118 46L236 36"/><path d="M118 46L208 250"/><path d="M236 36L352 58"/><path d="M352 58L400 400"/><path d="M404 122L330 166"/><path d="M404 122L400 400"/><path d="M408 222L208 250"/><path d="M394 300L318 346"/><path d="M394 300L208 250"/><path d="M318 346L92 446"/><path d="M318 346L208 250"/><path d="M400 400L408 222"/><path d="M400 400L208 250"/><path d="M330 458L400 400"/><path d="M100 316L66 140"/><path d="M100 316L400 400"/><path d="M66 140L208 250"/></g><ellipse cx="118" cy="46" rx="23" ry="18" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="118" y="51" text-anchor="middle" font-size="13.5" fill="var(--ink)">安心</text><ellipse cx="236" cy="36" rx="23" ry="18" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="236" y="41" text-anchor="middle" font-size="13.5" fill="var(--ink)">不安</text><ellipse cx="352" cy="58" rx="23" ry="18" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="352" y="63" text-anchor="middle" font-size="13.5" fill="var(--ink)">防衛</text><ellipse cx="404" cy="122" rx="23" ry="18" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="404" y="127" text-anchor="middle" font-size="13.5" fill="var(--ink)">思考</text><ellipse cx="330" cy="166" rx="23" ry="18" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="330" y="171" text-anchor="middle" font-size="13.5" fill="var(--ink)">推論</text><ellipse cx="408" cy="222" rx="23" ry="18" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="408" y="227" text-anchor="middle" font-size="13.5" fill="var(--ink)">止観</text><ellipse cx="394" cy="300" rx="23" ry="18" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="394" y="305" text-anchor="middle" font-size="13.5" fill="var(--ink)">構想</text><ellipse cx="318" cy="346" rx="38" ry="18" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="318" y="351" text-anchor="middle" font-size="13.5" fill="var(--ink)">デザイン</text><ellipse cx="400" cy="400" rx="38" ry="18" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="400" y="405" text-anchor="middle" font-size="13.5" fill="var(--ink)">感情処理</text><ellipse cx="330" cy="458" rx="23" ry="18" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="330" y="463" text-anchor="middle" font-size="13.5" fill="var(--ink)">感情</text><ellipse cx="206" cy="478" rx="52" ry="18" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="206" y="483" text-anchor="middle" font-size="13.5" fill="var(--ink)">プロジェクト</text><ellipse cx="92" cy="446" rx="23" ry="18" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="92" y="451" text-anchor="middle" font-size="13.5" fill="var(--ink)">計画</text><ellipse cx="38" cy="380" rx="23" ry="18" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="38" y="385" text-anchor="middle" font-size="13.5" fill="var(--ink)">負債</text><ellipse cx="100" cy="316" rx="45" ry="18" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="100" y="321" text-anchor="middle" font-size="13.5" fill="var(--ink)">知への信頼</text><ellipse cx="42" cy="240" rx="23" ry="18" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="42" y="245" text-anchor="middle" font-size="13.5" fill="var(--ink)">抱持</text><ellipse cx="66" cy="140" rx="23" ry="18" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="66" y="145" text-anchor="middle" font-size="13.5" fill="var(--ink)">信頼</text><ellipse cx="208" cy="250" rx="62" ry="27" style="fill:var(--white);stroke:var(--coral)" stroke-width="2.5"/><text x="208" y="255" text-anchor="middle" font-size="15" fill="var(--ink)">Love駆動開発</text></svg></figure>

#### 素直につながらない所

あいだに、訳す役を一つ置きます。これがアダプターパターンです。

たとえば、七週間の前からあったページで、経営学者ミンツバーグが分けた戦略の十の学派を、Love駆動開発につないでいます。どちらも書き換えず、学派ごとに、何が駆動源に当たるかを並べた表を、あいだに置きました。

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="../reader/mintzberg-schools.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">ミンツバーグの学派を、駆動源と創造の流れにつなぐ</span><span class="reader-linkcard__sub">アダプターの例。学派ごとの表と、当てはまる先が分からなかった所。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/mintzberg-schools.html</span></span>
</a>
</div>

## 5　名付ける — 線に名前が付くと、文になる

<!--OPEN-->
<a id="oj-name"></a>

<!--UML:on 線の一本ずつ-->

<div class="reader-lead glow-card"><span class="reader-lead__label">手順 5</span>
<p>線の一本ずつに、関係の名前を書きます。丸・線・丸を続けて読むと、一つの文になります。</p>
</div>

線の名前は、丸の中に出てきた別の丸が、そこでどう関わっているかを言葉にしたものです。たとえば、構想には「駆動源」という性質があります。構想を動かしているもの、のことです。その値に、Love と呼びたいものが入ることがあります。

線にすると、次の表の一行めになります。「構想の駆動源には、Love と呼びたいものが入ることがある」と読めます。

<div class="tablefit ks-stack">
<table><thead><tr><th>丸</th><th>線の名前</th><th>丸</th></tr></thead><tbody><tr><td>構想</td><td>駆動源</td><td>Love と呼びたいもの</td></tr><tr><td>プロジェクトデザイン</td><td>形と進め方をデザインする対象</td><td>プロジェクト</td></tr></tbody></table>
</div>

頭の中にあった「どう接続しているのか」が、一本ずつ<strong>表出化</strong>していく（言葉になっていく）所です。言葉が出てこない線は、まだ分かっていない所を教えてくれます。

#### Claude への渡し方

名前の付け方は、決まりと検査にして渡しています。Claude が書いた線の名前には、「中心の読み物」のような、ページの案内が混ざっていました。12 月 24 日に、「感情処理の考えが流れ込む」のような、概念どうしの関わりへ書き直し、見分け方を決まりに書きました。書き方がまた案内に戻ると、検査が知らせます。

## 6　くり返す — 似た線を、一つの名前に寄せる

<!--OPEN-->
<a id="oj-repeat"></a>

<!--UML:on 似た名前の線-->

<div class="reader-lead glow-card"><span class="reader-lead__label">手順 6</span>
<p>指し示す、つなぐ、名付けるを、もう一度回します。似た名前の線が続くときは、まだ指し示していないものを探します。</p>
</div>

名前が付くと、似た線が見つかります。何枚ものページから、少しずつ違う言葉で、同じ所へ線が伸びていました。言っていることは同じだったので、一つの名前に寄せました。

<details id="oj-fig-merge" data-peek hidden><summary>図の読み方：似た線を、一つの名前に寄せる</summary>

- **上と下**：12 月 23 日の直しの、前と後。
- **描いたページ**：線を外した七枚のうち、四枚。
- **プロマネ**：「プロジェクトマネジメント」のページ。
- **自我の発達段階**：何を対象として見られるかの違いを、段階に分けた見方。同じ言葉でも、段階によって受け取られ方が違う。四枚のページは、どれもこの話へ線を伸ばしていた。

</details>

<figure class="glow-card reader-figure" data-zoom data-zoom-title="似た線を、一つの名前に寄せる"><p class="fig-title"><b>似た線を、一つの名前に寄せる</b> <a class="info-i" href="#oj-fig-merge" aria-label="図「似た線を、一つの名前に寄せる」の読み方"></a></p><svg xmlns="http://www.w3.org/2000/svg" class="fig-compact fig-w30" viewBox="0 0 450 480" role="img" aria-label="直す前は、四つの丸から自我の発達段階へ、似た言葉の線が一本ずつ伸びていた。直したあとは、四つの丸が、段階の受け取られ方という一つの名前へつながる"><text x="10" y="18" font-size="13" font-weight="700" fill="var(--ink)">直す前</text><g stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"><path d="M58 50H306L372 119"/><path d="M58 96H306L372 119"/><path d="M58 142H306L372 119"/><path d="M58 188H306L372 119"/></g><ellipse cx="58" cy="50" rx="48" ry="18" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="58" y="55" text-anchor="middle" font-size="13" fill="var(--ink)">構想</text><text x="116" y="44" font-size="12" fill="var(--ink)">時間の見え方で届き方が変わる</text><ellipse cx="58" cy="96" rx="48" ry="18" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="58" y="101" text-anchor="middle" font-size="13" fill="var(--ink)">計画</text><text x="116" y="90" font-size="12" fill="var(--ink)">段階で違って聞こえる</text><ellipse cx="58" cy="142" rx="48" ry="18" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="58" y="147" text-anchor="middle" font-size="13" fill="var(--ink)">プロジェクト</text><text x="116" y="136" font-size="12" fill="var(--ink)">語が段階で違って受け取られる</text><ellipse cx="58" cy="188" rx="48" ry="18" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="58" y="193" text-anchor="middle" font-size="13" fill="var(--ink)">プロマネ</text><text x="116" y="182" font-size="12" fill="var(--ink)">語の受け取られ方が違う</text><ellipse cx="385" cy="119" rx="60" ry="18" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="385" y="124" text-anchor="middle" font-size="13" fill="var(--ink)">自我の発達段階</text><text x="10" y="258" font-size="13" font-weight="700" fill="var(--ink)">直したあと</text><g stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"><path d="M58 290H220L330 359"/><path d="M58 336H220L330 359"/><path d="M58 382H220L330 359"/><path d="M58 428H220L330 359"/></g><ellipse cx="58" cy="290" rx="48" ry="18" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="58" y="295" text-anchor="middle" font-size="13" fill="var(--ink)">構想</text><ellipse cx="58" cy="336" rx="48" ry="18" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="58" y="341" text-anchor="middle" font-size="13" fill="var(--ink)">計画</text><ellipse cx="58" cy="382" rx="48" ry="18" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="58" y="387" text-anchor="middle" font-size="13" fill="var(--ink)">プロジェクト</text><ellipse cx="58" cy="428" rx="48" ry="18" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="58" y="433" text-anchor="middle" font-size="13" fill="var(--ink)">プロマネ</text><ellipse cx="345" cy="359" rx="82" ry="18" style="fill:var(--white);stroke:var(--coral)" stroke-width="1.5"/><text x="345" y="364" text-anchor="middle" font-size="13" fill="var(--ink)">段階の受け取られ方</text></svg></figure>

くり返しは、線を増やすだけでなく、減らしもします。そうして、線の集まる丸も見えてきます。

#### Claude への渡し方

寄せる線と残す線の見分け方も、決まりに書いて、Claude に渡しています。同じことを言う線は寄せ、概念の中身に関わる線は残します。

## 7　持ち上げる — しっくりくるものを上に置き、残りをつなぎ直す

<!--OPEN-->
<a id="oj-lift"></a>

<!--UML:on 線が集まる概念-->

<div class="reader-lead glow-card"><span class="reader-lead__label">手順 7</span>
<p>線が集まる丸を手がかりに、しっくりくるものを一つ選び、ほかの丸をその下にまとめてみます。これを、上に置くと呼びます。それを頭にして、前の手順をもう一度回します。上に並んだ言葉が、初めて来た人の入口になります。</p>
</div>

サイトの全体で上に置いたのは、はじめに切り取った<strong>Love駆動開発</strong>です。UML の線も、いちばん多く集まっていました。

<details id="oj-fig-lift" data-peek hidden><summary>図の読み方：Love駆動開発を、上に置く</summary>

- **下の丸**：じかにつながる 40 のページのうち、四つ。
- **実線**：上に置いたものから、下にぶら下げたものへの線。
- **点線**：下のものどうしを結ぶ、横の線。言葉は、UML の線に付いている名前。
- **止観**：心を静め、ありのままに観る修行。

</details>

<figure class="glow-card reader-figure" data-zoom data-zoom-title="Love駆動開発を、上に置く"><p class="fig-title"><b>Love駆動開発を、上に置く</b> <a class="info-i" href="#oj-fig-lift" aria-label="図「Love駆動開発を、上に置く」の読み方"></a></p><svg xmlns="http://www.w3.org/2000/svg" class="fig-compact fig-w30" viewBox="0 0 450 224" role="img" aria-label="Love駆動開発が上にあり、信頼、心理的安全性、感情処理、止観の四つが、その下にぶら下がる。下の四つどうしを結ぶ三本の点線には、チームと二人のあいだ、思ったことを言えるか、整えて気づく行動、という名前が付いている"><g stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"><path d="M225 32L54 128"/><path d="M225 32L168 128"/><path d="M225 32L282 128"/><path d="M225 32L396 128"/></g><g stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" stroke-dasharray="5 4" fill="none"><path d="M54 146Q111 196 156 146"/><path d="M180 146Q225 232 270 146"/><path d="M294 146Q339 196 396 146"/></g><ellipse cx="225" cy="32" rx="64" ry="18" style="fill:var(--white);stroke:var(--coral)" stroke-width="1.5"/><text x="225" y="37" text-anchor="middle" font-size="13" fill="var(--ink)">Love駆動開発</text><ellipse cx="54" cy="128" rx="50" ry="18" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="54" y="133" text-anchor="middle" font-size="13" fill="var(--ink)">信頼</text><ellipse cx="168" cy="128" rx="50" ry="18" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="168" y="133" text-anchor="middle" font-size="13" fill="var(--ink)">心理的安全性</text><ellipse cx="282" cy="128" rx="50" ry="18" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="282" y="133" text-anchor="middle" font-size="13" fill="var(--ink)">感情処理</text><ellipse cx="396" cy="128" rx="50" ry="18" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="396" y="133" text-anchor="middle" font-size="13" fill="var(--ink)">止観</text><text x="92" y="192" text-anchor="middle" font-size="12" fill="var(--ink)">チームと二人のあいだ</text><text x="225" y="212" text-anchor="middle" font-size="12" fill="var(--ink)">思ったことを言えるか</text><text x="350" y="192" text-anchor="middle" font-size="12" fill="var(--ink)">整えて気づく行動</text></svg></figure>

ページの形も変わりました。Love駆動開発は、はじめは一枚の長い読み物でした。いまは、ほとんどの章の本文が別のページに分かれ、元のページには、章の題と短い案内、行き先へのリンクが残っています。

長い読み物が、入口になりました。込み入った中身の手前に置く、この簡単な入口が、<strong>ファサード</strong>です。

初めての人が、章の題だけで行き先を選べるかは、まだ確かめていません。

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="../reader/project-pattern-facade.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">プロジェクトのデザインパターン：ファサード</span><span class="reader-linkcard__sub">持ち上げるときに確かめる問いと、夏祭りの引き継ぎの例、入口の一枚の書き方。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/project-pattern-facade.html</span></span>
</a>
<a class="reader-linkcard glow-link" href="../reader/love-driven-dev.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">Love駆動開発と呼びたいもの β</span><span class="reader-linkcard__sub">持ち上げたあとの、入口のページ。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/love-driven-dev.html</span></span>
</a>
</div>

#### Claude への渡し方

何を上に置くかも、手順の言葉にして渡しています。Claude が書いた手順は、はじめ「線が集まる所を、上に置く」でした。作業の記録を見直し、pjdhiro に確かめて、12 月 25 日に「しっくりくるものを、上に置く」へ直しました。線の数は手がかりで、それだけでは決めません。

#### 上に置いたあとの整え方

前の手順へ戻りながら整えます。

- <strong>残りを、上のものにつなぐ</strong>：手順 4 へ戻る。上のものに含まれるかを、一つずつ確かめる。
- <strong>収まらない</strong>：手順 3 へ戻る。括りを立て直すか、混ざっているものを分ける。
- <strong>しっくりこない</strong>：上に置くものを替える。

収まらなかった例は、能力のページです。はじめは「思考とは」を案内役にして、推論などをその下に並べていました。定義を確かめると、思考は、頭脳の能力と同じ意味ではありませんでした。そこで「頭脳の能力とされてきたもの」という括りを立て、「思考とは」をその下へ移しました。

## 8　いまの姿 — 図で線を確かめ、引き直している

<!--OPEN-->
<a id="oj-now"></a>

七週間のあとの 12 月 28 日の「UML全体図」では、Love駆動開発は、40 のページとじかにつながっています。

<details id="oj-fig-overall" data-peek hidden><summary>図の読み方：UML全体図</summary>

- **点**：概念ややり方のページの一枚ずつ。
- **線**：ページごとに UML で書いた関連。
- **まんなか**：ほかのどのクラスへも、少ない本数の線でたどり着けるクラス。計算で決まる。
- **内側と外側**：まんなかから、線を何本たどれば届くか。大事さの順ではない。
- **いまの線**：いまある線で描くので、本文の数と違うことがある。
- **ほかに見られる所**：サイトの最初のページ（HOME）の「言葉から探す」にも、同じ作りの図がある。

</details>

<figure class="glow-card reader-figure"><p class="fig-title"><b>UML全体図</b> <a class="info-i" href="#oj-fig-overall" aria-label="図「UML全体図」の読み方"></a></p><div data-uml-overview-embed="uml"><p>図は、JavaScript が動く画面で出ます。言葉の一覧は、<a href="../reader/uml-overview.html">UML 全体図の目次</a>にあります。</p></div></figure>

サイトには、Love駆動開発を記述するために一筆書きで書いたものとは、別のクラスもあります。このサイトの作りの解説や、AI 協働のやり方などです。いまは、Love駆動開発とはつながっていません。

いまは、UML を<strong>テスト</strong>のように使っています。線が切れている所や、つながるはずのない線を見つけて、中身か決まりを直します。

線を引く<strong>接続のルール</strong>も、できました。本文の言葉だけで関係を一文に言えるものを、線の候補にします。引くかどうかは、pjdhiro が一組ずつ確かめて決めます。図の線は、これから変わります。

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="../reader/uml-overview.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">UML 全体図 - 目次</span><span class="reader-linkcard__sub">概念とやり方のページを、線でつないだ一枚の図。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/uml-overview.html</span></span>
</a>
</div>

<!--PART:第二部|ふり返ると、メタデザインの一つの事例になっていた-->

## 9　では、どうやって作ったのか — 計画はなく、二つを行き来した

<!--OPEN-->
<a id="oj-made"></a>

七つの手順は、作業のあとから描いたものです。実際の作業は、行ったり来たりしながら進みました。

サイトの HOME には、プロジェクトデザインの進め方を描いた流れの図、プロジェクトデザインフローがあります。12 月 25 日、pjdhiro は、その図について Claude に尋ねました。

<strong>pjdhiro の問い：</strong>では、そのデザインフローを私はどうやって作ったのでしょうか？<!--出どころ:発言 2026-12-25-->

この問いに答えようとして、していたことをふり返り、作り方の図を描きました。七つの手順は、その図をたどったものです。

入口のあるサイトの姿と、構造と決まりを与えて管理する構想は、初めからありました。けれども、進め方の計画は、ありませんでした。

ページと直しの記録をたどると、していたことは二つにまとまります。

- <strong>概念定義：</strong>それは何か、何を持つかを決める。手順では「コントラストを強める」と「指し示す」。
- <strong>関係記述：</strong>二つがどう関わるかを、線と言葉で書く。手順では「つなぐ」と「名付ける」。アダプターパターンも、ここに入る。

二つは、ひと続きです。何を持つかを書いていくと、別の概念が出てきます。その概念とどう関わるかを書こうとすると、もう一度「それは何か」を決める所へ戻ります。

「くり返す」は、この行き来です。「持ち上げる」も、一つを上に置いて、同じ行き来をもう一度回すことです。ファサードパターンのやり方は、概念定義と関係記述のくり返しでできています。

作りながら、作り方のほうも形になっていきました。次の図は、今の姿（As-Is）からありたい姿（To-Be）へ進む途中で、ずれに気づいたときの直し方です。小さい輪で直らなければ、一つ大きい輪へ移ります。

<details id="oj-fig-loops" data-peek hidden><summary>図の読み方：ずれに気づいたら、小さい輪から直し、線に戻って進む</summary>

- **斜めの線**：今の姿から、ありたい姿へ進む道。進んだ所が実線、これから進む所が点線。
- **途中の点**：ずれ（デザインしたことと、実際に起きたことの差）に気づいた所。
- **輪の大きさ**：見直す範囲の広さ。かかる時間や、効き目の大きさではない。
- **回る輪**：いつも三つとも回るわけではない。小さい輪で済めば、そのまま先へ進む。

</details>

<figure class="glow-card reader-figure"><p class="fig-title"><b>ずれに気づいたら、小さい輪から直し、線に戻って進む</b> <a class="info-i" href="#oj-fig-loops" aria-label="図「ずれに気づいたら、小さい輪から直し、線に戻って進む」の読み方"></a></p><!--design-flow:loops--><svg class="fig-wide" viewBox="0 0 660 470" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="左下の As-Is（今の姿）から、右上の To-Be（ありたい姿）へ、斜めに線が上がる。途中のどこかで、ずれに気づく。その点から三つの輪が出て、同じ点に戻る。1 の小さい輪はデザインの直しで、決めてあるやり方のまま直す。直しても同じずれが残ったら、2 の中の輪、デザイン方法の見直しへ移り、やり方・確かめ方を直す。それでもまだ残ったら、3 の大きい輪、見直し方の見直しへ移り、2 のやり方の、作り方を直す。輪は同じ形で、さらに続く。直ったら、線に戻って、また進む。To-Be のほうが動くこともあり、そのときは、気づいた点から、動いた To-Be へ向かう。"><defs><marker id="atl-w-ink" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="11" markerHeight="11" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0L10 5L0 10z" fill="var(--ink)"/></marker><marker id="atl-w-gold" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="12" markerHeight="12" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0L10 5L0 10z" fill="var(--gold)"/></marker><marker id="atl-w-navy" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="12" markerHeight="12" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0L10 5L0 10z" fill="var(--navy)"/></marker><marker id="atl-w-plum" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="12" markerHeight="12" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0L10 5L0 10z" fill="color-mix(in srgb, var(--navy) 50%, var(--coral))"/></marker><marker id="atl-w-coral" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="12" markerHeight="12" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0L10 5L0 10z" fill="var(--coral)"/></marker><marker id="atl-w-mid" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0L10 5L0 10z" fill="var(--mid)"/></marker></defs><g fill="none" stroke="var(--ink)" stroke-width="2"><path d="M40 342L161 281.5" marker-end="url(#atl-w-ink)"/><path d="M161 281.5L260 232"/><path d="M260 232L590 67" stroke-dasharray="6 5" marker-end="url(#atl-w-ink)"/></g><g fill="none" stroke="var(--coral)" stroke-width="2.6"><path d="M260 232A98 98 0 1 1 206.1 327.5" marker-end="url(#atl-w-coral)"/><path d="M206.1 327.5A98 98 0 0 1 260 232"/></g><g fill="none" stroke="color-mix(in srgb, var(--navy) 50%, var(--coral))" stroke-width="2.6"><path d="M260 232A66 66 0 1 1 223.7 296.3" marker-end="url(#atl-w-plum)"/><path d="M223.7 296.3A66 66 0 0 1 260 232"/></g><g fill="none" stroke="var(--navy)" stroke-width="2.6"><path d="M260 232A36 36 0 1 1 240.2 267.1" marker-end="url(#atl-w-navy)"/><path d="M240.2 267.1A36 36 0 0 1 260 232"/></g><g fill="none" stroke="var(--gold)"><path d="M260 232L368 56" stroke-width="2.4" marker-end="url(#atl-w-gold)"/><path d="M560 72Q500 44 456 46" stroke-width="2" stroke-dasharray="6 4" marker-end="url(#atl-w-gold)"/></g><circle cx="40" cy="342" r="5" fill="var(--ink)"/><circle cx="260" cy="232" r="8" fill="var(--gold)"/><rect x="424" y="226" width="232" height="54" rx="8" fill="color-mix(in srgb, var(--navy) 8%, var(--white))" stroke="var(--navy)" stroke-width="1.6"/><text x="466" y="248.0" font-size="15" font-weight="500" fill="var(--navy)">デザインの直し</text><text x="466" y="268.0" font-size="13" fill="var(--mid)">決めてあるやり方のまま直す</text><path d="M446 284V305" stroke="var(--mid)" stroke-width="1.6" marker-end="url(#atl-w-mid)"/><text x="466" y="299.0" font-size="13" fill="var(--ink)">直しても、同じずれが残ったら</text><rect x="424" y="308" width="232" height="54" rx="8" fill="color-mix(in srgb, color-mix(in srgb, var(--navy) 50%, var(--coral)) 8%, var(--white))" stroke="color-mix(in srgb, var(--navy) 50%, var(--coral))" stroke-width="1.6"/><text x="466" y="330.0" font-size="15" font-weight="500" fill="color-mix(in srgb, var(--navy) 50%, var(--coral))">デザイン方法の見直し</text><text x="466" y="350.0" font-size="13" fill="var(--mid)">やり方・確かめ方を直す</text><path d="M446 366V387" stroke="var(--mid)" stroke-width="1.6" marker-end="url(#atl-w-mid)"/><text x="466" y="381.0" font-size="13" fill="var(--ink)">それでも、まだ残ったら</text><rect x="424" y="390" width="232" height="54" rx="8" fill="color-mix(in srgb, var(--coral) 8%, var(--white))" stroke="var(--coral)" stroke-width="1.6"/><text x="466" y="412.0" font-size="15" font-weight="500" fill="var(--coral)">見直し方の見直し</text><text x="466" y="432.0" font-size="13" fill="var(--mid)">2 のやり方の、作り方を直す</text><path d="M446 449V467" stroke="var(--mid)" stroke-width="2.4" stroke-linecap="round" stroke-dasharray="0 7"/><text x="466" y="463" font-size="13" fill="var(--mid)">同じ形で、さらに続く</text><circle cx="347.7" cy="407.3" r="11" fill="var(--coral)"/><text x="347.7" y="412.3" text-anchor="middle" font-size="14" font-weight="500" fill="var(--white)">3</text><circle cx="319" cy="350.1" r="11" fill="color-mix(in srgb, var(--navy) 50%, var(--coral))"/><text x="319" y="355.1" text-anchor="middle" font-size="14" font-weight="500" fill="var(--white)">2</text><circle cx="292.2" cy="296.4" r="11" fill="var(--navy)"/><text x="292.2" y="301.4" text-anchor="middle" font-size="14" font-weight="500" fill="var(--white)">1</text><circle cx="446" cy="253" r="11" fill="var(--navy)"/><text x="446" y="258" text-anchor="middle" font-size="14" font-weight="500" fill="var(--white)">1</text><circle cx="446" cy="335" r="11" fill="color-mix(in srgb, var(--navy) 50%, var(--coral))"/><text x="446" y="340" text-anchor="middle" font-size="14" font-weight="500" fill="var(--white)">2</text><circle cx="446" cy="417" r="11" fill="var(--coral)"/><text x="446" y="422" text-anchor="middle" font-size="14" font-weight="500" fill="var(--white)">3</text><text x="22" y="368" font-size="15" font-weight="500" fill="var(--ink)">As-Is</text><text x="22" y="386" font-size="13" fill="var(--mid)">今の姿</text><text x="650" y="32" font-size="15" font-weight="500" text-anchor="end" fill="var(--ink)">To-Be</text><text x="650" y="50" font-size="13" text-anchor="end" fill="var(--mid)">ありたい姿</text><text x="112" y="274" font-size="14" font-weight="500" text-anchor="end" fill="var(--ink)">進む</text><text x="246" y="185" font-size="13" text-anchor="end" fill="var(--mid)">途中のどこかで</text><text x="246" y="204" font-size="15" font-weight="500" text-anchor="end" fill="var(--gold)">ずれに気づく</text><text x="372" y="26" font-size="15" font-weight="500" text-anchor="middle" fill="var(--gold)">動いた To-Be</text><text x="372" y="44" font-size="13" text-anchor="middle" fill="var(--mid)">行き先が動くこともある</text><text x="378" y="200" font-size="14" font-weight="500" fill="var(--ink)">直ったら、線に戻って、また進む</text></svg><svg class="fig-narrow" viewBox="0 0 300 592" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="左下の As-Is（今の姿）から、右上の To-Be（ありたい姿）へ、斜めに線が上がる。途中のどこかで、ずれに気づく。その点から三つの輪が出て、同じ点に戻る。1 の小さい輪はデザインの直しで、決めてあるやり方のまま直す。直しても同じずれが残ったら、2 の中の輪、デザイン方法の見直しへ移り、やり方・確かめ方を直す。それでもまだ残ったら、3 の大きい輪、見直し方の見直しへ移り、2 のやり方の、作り方を直す。輪は同じ形で、さらに続く。直ったら、線に戻って、また進む。To-Be のほうが動くこともあり、そのときは、気づいた点から、動いた To-Be へ向かう。"><defs><marker id="atl-n-ink" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="11" markerHeight="11" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0L10 5L0 10z" fill="var(--ink)"/></marker><marker id="atl-n-gold" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="12" markerHeight="12" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0L10 5L0 10z" fill="var(--gold)"/></marker><marker id="atl-n-navy" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="12" markerHeight="12" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0L10 5L0 10z" fill="var(--navy)"/></marker><marker id="atl-n-plum" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="12" markerHeight="12" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0L10 5L0 10z" fill="color-mix(in srgb, var(--navy) 50%, var(--coral))"/></marker><marker id="atl-n-coral" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="12" markerHeight="12" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0L10 5L0 10z" fill="var(--coral)"/></marker><marker id="atl-n-mid" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0L10 5L0 10z" fill="var(--mid)"/></marker></defs><g fill="none" stroke="var(--ink)" stroke-width="2"><path d="M20 254L69.1 220.3" marker-end="url(#atl-n-ink)"/><path d="M69.1 220.3L109.3 192.8"/><path d="M109.3 192.8L268 84" stroke-dasharray="6 5" marker-end="url(#atl-n-ink)"/></g><g fill="none" stroke="var(--coral)" stroke-width="2.6"><path d="M109.3 192.8A74 74 0 1 1 78.9 269.8" marker-end="url(#atl-n-coral)"/><path d="M78.9 269.8A74 74 0 0 1 109.3 192.8"/></g><g fill="none" stroke="color-mix(in srgb, var(--navy) 50%, var(--coral))" stroke-width="2.6"><path d="M109.3 192.8A50 50 0 1 1 88.7 244.8" marker-end="url(#atl-n-plum)"/><path d="M88.7 244.8A50 50 0 0 1 109.3 192.8"/></g><g fill="none" stroke="var(--navy)" stroke-width="2.6"><path d="M109.3 192.8A28 28 0 1 1 97.8 221.9" marker-end="url(#atl-n-navy)"/><path d="M97.8 221.9A28 28 0 0 1 109.3 192.8"/></g><g fill="none" stroke="var(--gold)"><path d="M109.3 192.8L150 52" stroke-width="2.4" marker-end="url(#atl-n-gold)"/><path d="M250 86Q215 66 176 54" stroke-width="2" stroke-dasharray="6 4" marker-end="url(#atl-n-gold)"/></g><circle cx="20" cy="254" r="5" fill="var(--ink)"/><circle cx="109.3" cy="192.8" r="8" fill="var(--gold)"/><rect x="1" y="346" width="298" height="54" rx="8" fill="color-mix(in srgb, var(--navy) 8%, var(--white))" stroke="var(--navy)" stroke-width="1.6"/><text x="43" y="368.0" font-size="15" font-weight="500" fill="var(--navy)">デザインの直し</text><text x="43" y="388.0" font-size="13" fill="var(--mid)">決めてあるやり方のまま直す</text><path d="M23 404V425" stroke="var(--mid)" stroke-width="1.6" marker-end="url(#atl-n-mid)"/><text x="43" y="419.0" font-size="13" fill="var(--ink)">直しても、同じずれが残ったら</text><rect x="1" y="428" width="298" height="54" rx="8" fill="color-mix(in srgb, color-mix(in srgb, var(--navy) 50%, var(--coral)) 8%, var(--white))" stroke="color-mix(in srgb, var(--navy) 50%, var(--coral))" stroke-width="1.6"/><text x="43" y="450.0" font-size="15" font-weight="500" fill="color-mix(in srgb, var(--navy) 50%, var(--coral))">デザイン方法の見直し</text><text x="43" y="470.0" font-size="13" fill="var(--mid)">やり方・確かめ方を直す</text><path d="M23 486V507" stroke="var(--mid)" stroke-width="1.6" marker-end="url(#atl-n-mid)"/><text x="43" y="501.0" font-size="13" fill="var(--ink)">それでも、まだ残ったら</text><rect x="1" y="510" width="298" height="54" rx="8" fill="color-mix(in srgb, var(--coral) 8%, var(--white))" stroke="var(--coral)" stroke-width="1.6"/><text x="43" y="532.0" font-size="15" font-weight="500" fill="var(--coral)">見直し方の見直し</text><text x="43" y="552.0" font-size="13" fill="var(--mid)">2 のやり方の、作り方を直す</text><path d="M23 569V587" stroke="var(--mid)" stroke-width="2.4" stroke-linecap="round" stroke-dasharray="0 7"/><text x="43" y="583" font-size="13" fill="var(--mid)">同じ形で、さらに続く</text><circle cx="193" cy="314.9" r="11" fill="var(--coral)"/><text x="193" y="319.9" text-anchor="middle" font-size="14" font-weight="500" fill="var(--white)">3</text><circle cx="165.8" cy="275.3" r="11" fill="color-mix(in srgb, var(--navy) 50%, var(--coral))"/><text x="165.8" y="280.3" text-anchor="middle" font-size="14" font-weight="500" fill="var(--white)">2</text><circle cx="140.9" cy="239" r="11" fill="var(--navy)"/><text x="140.9" y="244" text-anchor="middle" font-size="14" font-weight="500" fill="var(--white)">1</text><circle cx="23" cy="373" r="11" fill="var(--navy)"/><text x="23" y="378" text-anchor="middle" font-size="14" font-weight="500" fill="var(--white)">1</text><circle cx="23" cy="455" r="11" fill="color-mix(in srgb, var(--navy) 50%, var(--coral))"/><text x="23" y="460" text-anchor="middle" font-size="14" font-weight="500" fill="var(--white)">2</text><circle cx="23" cy="537" r="11" fill="var(--coral)"/><text x="23" y="542" text-anchor="middle" font-size="14" font-weight="500" fill="var(--white)">3</text><text x="4" y="280" font-size="15" font-weight="500" fill="var(--ink)">As-Is</text><text x="4" y="297" font-size="13" fill="var(--mid)">今の姿</text><text x="298" y="50" font-size="15" font-weight="500" text-anchor="end" fill="var(--ink)">To-Be</text><text x="298" y="67" font-size="13" text-anchor="end" fill="var(--mid)">ありたい姿</text><text x="48" y="216" font-size="14" font-weight="500" text-anchor="end" fill="var(--ink)">進む</text><text x="96" y="150" font-size="13" text-anchor="end" fill="var(--mid)">途中のどこかで</text><text x="96" y="168" font-size="15" font-weight="500" text-anchor="end" fill="var(--gold)">ずれに気づく</text><text x="128" y="20" font-size="15" font-weight="500" text-anchor="middle" fill="var(--gold)">動いた To-Be</text><text x="128" y="38" font-size="13" text-anchor="middle" fill="var(--mid)">行き先が動くこともある</text><text x="212" y="162" font-size="14" font-weight="500" fill="var(--ink)">直ったら、</text><text x="212" y="180" font-size="14" font-weight="500" fill="var(--ink)">線に戻って、</text><text x="212" y="198" font-size="14" font-weight="500" fill="var(--ink)">また進む</text></svg><!--/design-flow:loops--></figure>

この七週間の直しを、三つの輪に当てると、次のようになります。

- <strong>1　デザインの直し</strong>：ページを、一枚ずつ直した。
- <strong>2　デザイン方法の見直し</strong>：線の名前の付け方を、決まりと検査にした（[5 章](#oj-name)）。
- <strong>3　見直し方の見直し</strong>：手順の「線が集まる所を、上に置く」を、「しっくりくるものを、上に置く」へ直した（[7 章](#oj-lift)）。

2 と 3 のように、デザインのやり方そのものを、作り、作り直すことを、このサイトでは「<strong>デザイン方法のデザイン方法</strong>」と呼びます。メタデザインとも言います（[メタデザインを、名前で読み分ける](../reader/metadesign-names.html)）。この七週間は、その一つの事例です。

書けたのは、アダプターパターンを含む、ファサードパターンのやり方までです。ほかのデザイン方法や、ほかのプロジェクトでも同じように作れるかは、まだ確かめていません。

作り方の図と、作り方に使うものの目次は、次の二つのページにあります。

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="../reader/asis-tobe-loops.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">プロジェクトデザインフローの作り方</span><span class="reader-linkcard__sub">メタデザインフロー（「プロジェクトデザインフロー」のデザインフロー）の図と、二つの詳しい説明、HOME の図の箱が抜けていた話。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/asis-tobe-loops.html</span></span>
</a>
<a class="reader-linkcard glow-link" href="../reader/design-rules.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">プロジェクトデザインの方法の目次</span><span class="reader-linkcard__sub">「それは何か」「どう関わるか」で分けた目次。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/design-rules.html</span></span>
</a>
</div>

<!--PART:第三部|OJT で残ったものと、持ち帰れるもの-->

## 10　どう教えて、何が残ったか — 形は残り、判断は途中

<!--OPEN-->

<a id="oj-ojt"></a>

この行き来を、pjdhiro は Claude と一緒にしていました。多くのページで、文を書いたのは Claude です。

<strong>pjdhiro の見方：</strong>claudeにプロジェクトデザインをOJTしたと言えます。<!--出どころ:発言 2026-12-26-->

どう教えていたのかに、pjdhiro はこの言葉も重ねています。

<blockquote class="reader-callout"><p>やってみせ　言って聞かせて　させてみて　ほめてやらねば　人は動かじ</p><p>海軍の軍人、山本五十六の言葉として伝わる</p></blockquote>

<details><summary>注 — この言葉の出どころ</summary>

本人が書き残した書や手紙は、確認されていません。まわりの人が伝えてきた言葉で、伝える人によって言い回しが少しずつ違います（<a href="https://crd.ndl.go.jp/reference/entry/index.php?page=ref_view&amp;id=1000343292">練馬区立光が丘図書館の調べ</a>）。1985 年の『山本五十六のすべて』には、「読み人知らず」の伝承だった可能性もある、と書かれています（<a href="https://crd.ndl.go.jp/reference/entry/index.php?id=1000194245&amp;page=ref_view">神戸市外国語大学図書館の調べ</a>）。

</details>

できたページを見本に渡し（やってみせ）、構造と決まりを言葉で伝え（言って聞かせて）、一枚ずつ作らせて、直してきました（させてみて）。

重ならないのは、「ほめてやらねば」の所です。「しっくりくる」と、合っている所は認めます。特にほめてはいない、という具合です。

#### 残った形と、途中の判断

教える前と後を比べた数は無いので、いま見える範囲で並べます。

<div class="tablefit ks-stack">
<table><thead><tr><th>すること</th><th>残った形</th><th>途中の判断</th></tr></thead><tbody><tr><td><strong>概念定義</strong><br>それは何か</td><td>ページの章立て。同じ構造のページが増えていった</td><td>一続きのものの、どこを一つと見て切り取るか</td></tr><tr><td><strong>関係記述</strong><br>どう関わるか</td><td>図の描き方</td><td>どれとどれを結ぶか。どの線が、同じことを言っているか</td></tr><tr><td><strong>行き来</strong><br>くり返す・持ち上げる</td><td>目次やカードの並べ方</td><td>どれを上に置くと、しっくりくるか</td></tr></tbody></table>
</div>

#### 判断を、決まりに移す

途中の判断も、決まりにできた分は、次の作業へ持ち越せます。「どれとどれを結ぶか」では、8 章の<strong>接続のルール</strong>が、その一つです。

しっくりくる理由を言葉にできた分だけ、人の判断から、決めておいた答えへ移ります。線を引くかどうかは、いまも人が決めています。

一つずつ確かめて次を決める進め方は、プログラムの作り方の「テスト駆動開発」に似ています。先に確かめ方（テスト）を決め、確かめながら少しずつ作るやり方です。何をテストにするかで、二つに分かれます。

- <strong>素朴なテスト駆動開発</strong>（人の判断がテストのテスト駆動開発）：置いてみて、しっくりくるかを人が見て、次を決める。7 章の「上に置く」が、これに当たる。
- <strong>決めておいた答えがテストのテスト駆動開発</strong>：どうなれば合っているかを先に書き、それに照らして次を決める。8 章の「接続のルール」が、これに当たる。

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="../reader/project-tdd.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">テスト駆動開発を、「素朴なテスト駆動開発」につなぐ</span><span class="reader-linkcard__sub">人の判断をテストと見て、そう呼ぶわけ。三つのやり方の名前と、弱い所。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/project-tdd.html</span></span>
</a>
</div>

#### 問いへの答え

教わった側の Claude には、書き残した見本と決まりが残り、次の作業は、それを読む所から始まります。教えた側の pjdhiro には、つながった概念のページと、言葉と図になった<strong>ファサードパターンのやり方</strong>が残りました。

冒頭の問いに戻ると、教え方は、見本と構造を渡し、一枚ずつ作らせて、直すことでした。形は残り、判断は、決まりに書けた分から残っています。

## 11　何のやり方だったのか — 見る所によって、持ち帰れるもの

<!--OPEN-->

<a id="oj-take"></a>

七週間にしたことは、見る所によって、違うやり方に見えます。目の見えない人たちが象の別々の所に触れ、違う答えを言う「群盲象を評す」というたとえのように、どれも一つの面です。いま使えそうな所から、持ち帰れます。

- **AI への OJT のやり方**：見本と構造を渡し、一枚ずつ作らせて直す。直したことは、AI が次の作業で読める所に書き残す。
- **ファサードパターン（デザインパターン）の作り方**：込み入った中身を書いてつなぎ、しっくりくるものを上に置いて、入口にする。
- **アダプターパターン（デザインパターン）の作り方**：素直につながらない二つは、どちらも書き換えず、あいだに対応の表を置く。
- **自分の知識を表出化（ナレッジマネジメント）**：一つの概念を切り取り、中身を一筆書きで書き、つながりに名前を付ける。
- **Love駆動開発をオブジェクト指向っぽくクラスとプロパティ（とメソッド）で書こうとしてみた（まだ途中）**：一つの概念を、性質と働きに分けて書き、出てきた別の概念と線でつなぐ。
- **テスト駆動開発の一例**：置いてみて、しっくりくるかで次を決める。理由を言葉にできたら、決まりにする。
- **デザイン方法のデザイン方法の一例**：「それは何か」と「どう関わるか」を行き来しながら、作り方のほうも形にする。

ほかの所から見れば、また別のやり方に見えるかもしれません。

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="../reader/blind-men-elephant.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">群盲象を評すとは</span><span class="reader-linkcard__sub">違う答えが並んだとき、同じ一つのものの、別々の所に触れているのかを確かめます。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/blind-men-elephant.html</span></span>
</a>
</div>

<!--PART:巻末|試すときの問いと、数と、言葉-->

## 同じことを試すときに — 七つの手順ごとに、自分の知識に聞くこと

<!--OPEN-->

<a id="oj-try"></a>

<div class="tablefit ks-stack">
<table><thead><tr><th>手順</th><th>自分の知識に聞くこと</th></tr></thead><tbody><tr><td>1 分かる</td><td>役に立つかを決めずに、長く持っている問いは何か</td></tr><tr><td>2 コントラスト</td><td>どの視点から見ると、一つの概念として切り取れるか</td></tr><tr><td>3 指し示す</td><td>その概念の中身を書くのに、どの言葉が要るか</td></tr><tr><td>4 つなぐ</td><td>丸の中身に、別の丸が出てきていないか</td></tr><tr><td>5 名付ける</td><td>丸・線・丸を続けて読むと、文になるか</td></tr><tr><td>6 くり返す</td><td>似た言葉の線は、同じことを言っていないか</td></tr><tr><td>7 持ち上げる</td><td>線が集まる言葉のうち、上に置いてしっくりくるのはどれか。残りは、その下に収まるか</td></tr></tbody></table>
</div>

## この使い方が働く条件

<!--OPEN-->

<a id="oj-conditions"></a>

この事例には、次の四つがそろっていました。どれが欠けると働かないのかも、別の人や別の題材で働くのかも、まだ確かめていません。

- <strong>切り取る前の、一続きのもの</strong>：pjdhiro は、始める前から、自分の見方を持っていた。
- <strong>初めに渡す、丸の構造</strong>：何を書くページかを、見本と章の順で渡せた。
- <strong>一枚ずつ見る時間</strong>：違う所で止め、合っている所を受け取る人が、毎日いた。
- <strong>あとからたどれる記録</strong>：していたことをふり返って、名前と図にできた。

<div class="tablefit ks-stack">
<table><thead><tr><th>道具</th><th>このやり方での役</th></tr></thead><tbody><tr><td>Claude Code（Claude のアプリのうち、手元のファイルを直に読み書きして作業するもの）</td><td>切り取った概念と、分解した中身を、ページ・図・決まりの文書にし、直しを受ける</td></tr><tr><td>git</td><td>一枚ごとの直しを記録する。何が先にできて、名前がいつ付いたかを、あとでたどれる</td></tr><tr><td>検査のプログラム</td><td>決めた書き方から外れたページを知らせる。形は見られるが、しっくりくるかは、人が見る</td></tr></tbody></table>
</div>

## 数で見る七週間 — 49 日、11,793 回のチャット

<!--OPEN-->

<a id="oj-numbers"></a>

2026 年 11 月 7 日から 12 月 25 日までの 49 日を、Claude とのひと続きの作業（セッション）の記録と、直しの記録（git）から数えました。pjdhiro のチャットは 11,793 回で、一日の平均は 241 回です。

文字のほとんどは Claude が書き、pjdhiro は短い返事で選んだり直したりしていました。次の表は、その割合です。

<div class="tablefit ks-stack">
<table><thead><tr><th>割合</th><th>何の割合か</th><th>もとの数</th></tr></thead><tbody><tr><td><strong>56%</strong></td><td>Claude が先頭に置いた案を、そのまま選んだ</td><td>2,772 回のうち 1,550 回</td></tr><tr><td><strong>12%</strong></td><td>もう一つの案を選んだ</td><td>337 回</td></tr><tr><td><strong>32%</strong></td><td>案を選ばず、自分の言葉で返した</td><td>885 回</td></tr><tr><td><strong>37%</strong></td><td>pjdhiro のチャットのうち、10 字以内</td><td>11,661 回のうち 4,315 回</td></tr><tr><td><strong>4%</strong></td><td>チャットの字数のうち、pjdhiro が書いた分</td><td>約 52 万字。Claude は約 1,112 万字</td></tr><tr><td><strong>36%</strong></td><td>git の直しのうち、ページと決まりの両方に一度に触れたもの</td><td>6,123 件のうち 2,187 件</td></tr><tr><td><strong>98%</strong></td><td>Claude が読み書きした量のうち、前に読んだものの読み直し</td><td>約 513 億トークン（Claude が文を読み書きするときの、文を細かく区切った単位）のうち 約 501 億</td></tr></tbody></table>
</div>

上の三つは、Claude が次の一手の案をボタンで出したときの返事です。先頭の案が選ばれた割合は、週ごとに 47% から 60% のあいだで動き、上がり続けてはいません。

<details><summary>注 — 数え方</summary>

このサイトを作ったセッションの記録が対象です。ほかのセッションや自動の知らせから届いた文、確かめるためのページへのコメント、貼り付けた文は除いています。10 字以内の割合は、貼り付けだけのチャットも除いた 11,661 回を分母にしています。git は、枝を合わせるだけの記録を除いています。残っていない記録があれば、その分は少なく出ます。

</details>

## 段階によって、このやり方はどう読まれるか

<!--OPEN-->

<a id="oj-stages"></a>発達の段階ごとに、このやり方がどう読まれそうかと、その読みのまま使える所を並べます。段階の呼び名は、読み物「<a href="../reader/developmental-stages.html#発達の段階は一般にどう分けられているか" data-source-note="stage-names">自我の発達段階とは</a>」の表によります。右の二列は Claude の推測です。どの段階の読みも、そのまま使えます。

<div class="tablefit cols-3">

<!--STAGE-TABLE:method-ai-ojt-->

</div>

## 言葉と、書けた範囲 — 詳しい説明

<!--OPEN-->

<a id="oj-words"></a>

### この記事で使う言葉

- <strong>OJT</strong>：実際の仕事をしながら、その仕事を教えること。
- <strong>表出化</strong>：身に付いていて言葉にしにくい知（暗黙知）を、言葉や図にすること。
- <strong>Love駆動開発</strong>：目標や意欲や構想がなぜ生まれるのかを、もう一段探そうとする、pjdhiro の素朴体験論。
- <strong>駆動源</strong>：人やプロジェクトを動かしているもの。
- <strong>ナレッジマネジメント</strong>：溜まった知識を、要る人が見つけて使えるように整えること。
- <strong>クラス</strong>：一つの概念と、その中身（性質と働き）をひとまとまりにしたもの。中身に、別のクラスが入ることもある。
- <strong>オブジェクト指向</strong>：ものごとを、性質と働きを持つまとまりに分け、つないで組み立てる考え方。
- <strong>UML</strong>：クラスと、そのつながりを図に描くための、決まった書き方。
- <strong>デザインパターン</strong>：くり返し出会う設計の問題と、その解き方の組に、名前を付けたもの。ファサード・アダプター・ステートパターンは、その名前。
- <strong>ファサード</strong>：込み入った中身の手前に置く、簡単な入口。
- <strong>アダプター</strong>：素直につながらない二つのあいだに置く、訳す役。
- <strong>ステートパターン</strong>：状態と、その移り変わりを描くパターン。

### 書けた範囲

- **書けたもの**：<strong>ファサードパターンのやり方</strong>（[ファサード](../reader/project-pattern-facade.html)。手順 2〜7 を、六つの手順として詳しく書いたページ）。<strong>アダプターパターンのやり方</strong>は、その一部です。関係記述のうち、素直につながらない所で使います（[アダプター](../reader/project-pattern-adapter.html)。五つの手順を書いたページ）。

### いま試しているもの

- <strong>ステートパターン</strong>（状態の移り変わりを描くパターン）：心の状態遷移を題材に試しています。同じ手順で書けるかは、まだ分かりません。
- <strong>デザインさせる方法</strong>：人や AI に任せるときのやり方です。
- 能力のページの、<strong>土壌のようなもの</strong>：7 章で例に出した、思考や推論などのページの続きです。能力のうち、ほかの能力を下で支える土壌のようなものを、UML の線から導けるかという問いです。上下の層になるようには、まだうまくつながっていません。

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="../reader/letting-design.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">デザインさせる方法</span><span class="reader-linkcard__sub">人や AI に任せるとき、何を渡し、返ってきたものをどう受けるか。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/letting-design.html</span></span>
</a>
<a class="reader-linkcard glow-link" href="../reader/psyche-asis-loop.html#pal-core">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">心の動きを、状態の移り変わりで見る（私の場合）：手法で見たものを、五つのプロパティで受け取る</span><span class="reader-linkcard__sub">心の状態の移り変わりを題材に試している、やり方のページ。見たものを五つの値で受け取り、釣り合いを見て、先を考える。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/psyche-asis-loop.html#pal-core</span></span>
</a>
</div>

### 七つの手順の順番

七つの手順は、ファサードパターンのやり方を描いた流れの図（[「プロジェクトデザインフロー」のデザインフロー](../reader/asis-tobe-loops.html#atl-make)）をたどる順です。この図を<strong>メタデザインフロー</strong>と呼びます。「くり返す」は、図では箱でなく、戻りの線です。アダプターの箱は、手順 4 に含めました。出来事を手順に当てたのと、9 章の図で、直しを三つの輪に当てたのは、Claude の読みです。

## AI がこのページを使うとき

<!--OPEN-->

<a id="oj-ai"></a>このページは、AI に読ませて使うこともできます。<a class="info-i" href="#oj-ai-howto" aria-label="AI に読ませる使い方について"></a>

<details id="oj-ai-howto" data-peek hidden><summary>AI に読ませる使い方</summary>

たとえば、このページの URL や原稿を Claude や ChatGPT に渡して、自分の知識をページや図に書き出す相手をさせるときです。そのとき AI に守ってほしいことを、本文から抜き出して、次の畳みに並べています。

</details>

<details><summary>AI に守ってほしいこと</summary>

#### いつ使うか

- 直感的にしているやり方を、ふり返って言葉と図にしたいとき
- 自分の中心にある概念を一つ切り取り、その中身をページや図に書き出したいとき
- 書き出したものが増えて、初めての人の入口を作りたいとき

#### 一つに丸めない

- 一つのサイトの一事例です。誰にでも当てはまる手順や、勧める方法として読まないでください
- 書いてあるのは、ファサードパターンのやり方です。アダプターパターンは、その一部として出てきます。どのデザイン方法にも当たる手順として読まないでください
- 七つの手順は、ふり返って描いた見取り図です。起きた順の記録として読まないでください

#### 何を返すか

- どこを一つと見て切り取るか、どれとどれを結ぶかは、案として示し、決めるのは本人に委ねます
- つながりが分からない線は、分からないまま示します。形だけ整えて埋めません

#### 本人の言葉と、AI の説明を分ける

- pjdhiro の名前を添えた引用の枠は、本人の言葉です。ほかの文は、Claude が書いた説明です
- AI のまとめを、本人の言葉として書き戻しません

</details>

## 関連するページ

<!--OPEN-->

<a id="oj-links"></a>

### 同じ七週間の、ほかの記録

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="ai-42days-1.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">AI 協働 42 日の記録：「プロジェクトをデザインする方法」をデザインする</span><span class="reader-linkcard__sub">七週間のうち、初めの 42 日の歩み。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/ai-collab/ai-42days-1.html</span></span>
</a>
<a class="reader-linkcard glow-link" href="ai-42days-2.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">AI 協働 42 日の進め方：AI の弱点を使い、コアは自分で書く</span><span class="reader-linkcard__sub">AI が回した所と、人が判断した所。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/ai-collab/ai-42days-2.html</span></span>
</a>
</div>

AI協働の進め方の全体と、ほかのノートは、次のページにあります。

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="ai-collab.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">AI協働の進め方</span><span class="reader-linkcard__sub">判断のずれを書き留めて、決まりと検査に移すやり方。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/ai-collab/ai-collab.html</span></span>
</a>
<a class="reader-linkcard glow-link" href="shelf-ai-collab.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">AI協働のやり方の目次</span><span class="reader-linkcard__sub">プロジェクトデザイン論のサイトを作るプロジェクトで、AI とどう協働してきたかを書いたノートの一覧。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/ai-collab/shelf-ai-collab.html</span></span>
</a>
</div>

### 言葉のもと

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="../reader/nonaka-complement.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">野中郁次郎の理想を目指すとき、どこに気をつけるか</span><span class="reader-linkcard__sub">「表出化」の言葉のもとの論。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/nonaka-complement.html</span></span>
</a>
</div>

### 題材になった概念

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="../reader/love-driven-dev.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">Love駆動開発と呼びたいもの β</span><span class="reader-linkcard__sub">はじめに切り取った概念。何に駆られてプロジェクトを行うのか。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/love-driven-dev.html</span></span>
</a>
<a class="reader-linkcard glow-link" href="../reader/gravity-love.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">愛は、重力に似ていないか</span><span class="reader-linkcard__sub">重力への好奇心から生まれた、七週間より少し前の読み物。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/gravity-love.html</span></span>
</a>
</div>

## 出典

<!--OPEN-->

数は、作業の記録と、repo の git の記録から数えました（数え方は「数で見る七週間」の注）。「やってみせ」の言葉の出どころは、10 章の注に書いています。

- [プロジェクトデザイン論の repo（git の記録・規約・台帳）](https://github.com/uminomae/project-design-theory)
- [練馬区立光が丘図書館の調べ（レファレンス協同データベース）](https://crd.ndl.go.jp/reference/entry/index.php?page=ref_view&id=1000343292)
- [神戸市外国語大学図書館の調べ（レファレンス協同データベース）](https://crd.ndl.go.jp/reference/entry/index.php?id=1000194245&page=ref_view)
