# AI協働の構想：二か月やってみたら、できそうなことが見えてきた

<!--分類「AI 協働のやり方」のノート（カテゴリ ログ・2026-12-30・工事中）。読者はプロジェクト管理者と経営者。いま現実にどこまでやれるかを、心の現状分析手法を主に、ほかの使い方を脇に置いて書く。未来の予想は書かない。本人の言葉は decisions.md の「出すと決めた本人の言葉」の行。初めて読者に出すかは pjdhiro が決める-->

<div class="reader-lead glow-card" id="au-gist"><span class="reader-lead__label">ざっくりいうと</span>
<p>このページは、pjdhiro の問いに Claude が実際に書いて試して答え、管理者や経営者の仕事でどう使えそうかを紹介しています。</p>
<p>問い：自分を一つのアプリと見たとき、中で動く判断のしかたを、いまの AI は、プログラムの部品で書けるでしょうか。</p>
<p>今のところの答え：物語の人物の心が、どんな状態からどんな状態へ移るかを判定するところまで、書けました。</p>
<p>骨格：書けると何ができるかを、現場を物語に置きかえるやり方で先に見せ、『山月記』で試して使いどころを見てから、その仕組みと作り方、ほかの使い方、任せられる境目を見て、問いに戻ります。</p>
</div>

<details id="au-flow-read" data-peek hidden><summary>図の読み方：うまく言えない現場を、物語に置きかえる</summary>

- **赤い所**：うまく言えない様子が、物語の場面になり、本人への問いになって戻ってくる。
- **紺の人**：現場にいる人。現場のことは、AI に渡さない。
- **下の段**：人がすることと、AI がすること。

</details>

<figure class="glow-card reader-figure" id="au-flow" data-zoom data-zoom-title="うまく言えない現場を、物語に置きかえる"><p class="fig-title"><b>うまく言えない現場を、物語に置きかえる</b> <a class="info-i" href="#au-flow-read" aria-label="図「うまく言えない現場を、物語に置きかえる」の読み方"></a></p><svg xmlns="http://www.w3.org/2000/svg" class="fig-compact fig-w30" viewBox="0 0 400 420" role="img" aria-label="四つの絵。はじめに、二人のあいだに、うまく言えない様子がある。1『山月記』など、似た物語の場面を思い出す。2 物語だけを AI に貼ると、AI が恐れ・囚われ・耐性・圧・支えを読む。3 返ってきた読みを現場と見比べ、「何が気がかり？」のような問いを持って、本人に会いに行く。人は、選ぶ・見比べる・決める。AI は、読む・問いを挙げる。人から AI へ渡るのは物語、AI から人へ返るのは読みと問い"><text x="6" y="18" text-anchor="start" font-size="13" fill="var(--ink)">はじめ　うまく言えない様子</text><circle cx="46" cy="96" r="9" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><path d="M31 126V121Q31 109 46 109Q61 109 61 121V126Z" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><circle cx="132" cy="96" r="9" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><path d="M117 126V121Q117 109 132 109Q147 109 147 121V126Z" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><path d="M62 66c-6 -14 12 -22 18 -10c4 -16 26 -12 22 2c14 -8 24 10 8 16c-4 12 -22 10 -22 0c-8 10 -24 6 -26 -8c10 -8 24 2 16 8M82 64c8 -10 20 0 10 8" fill="none" stroke="var(--coral)" stroke-width="1.7" stroke-linecap="round"/><path d="M172 96L204 96" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><path d="M198 92L204 96L198 100" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><text x="214" y="18" text-anchor="start" font-size="13" fill="var(--ink)">1　似た場面を思い出す</text><rect x="268" y="34" width="70" height="96" rx="4" style="fill:var(--white);stroke:var(--coral)" stroke-width="1.5"/><path d="M276 46H330M276 55H330M276 64H320M276 73H330M276 82H330M276 91H320M276 100H330M276 109H330" stroke="var(--ink)" stroke-opacity=".35" stroke-width="2" fill="none"/><text x="303" y="148" text-anchor="middle" font-size="13" fill="var(--ink)">『山月記』など</text><path d="M303 158V176H92V190" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><path d="M88 184L92 190L96 184" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><text x="6" y="212" text-anchor="start" font-size="13" fill="var(--ink)">2　物語だけを、AI に貼る</text><rect x="8" y="240" width="38" height="50" rx="4" style="fill:var(--white);stroke:var(--coral)" stroke-width="1.5"/><path d="M16 252H38M16 261H38M16 270H28" stroke="var(--ink)" stroke-opacity=".35" stroke-width="2" fill="none"/><path d="M52 265L72 265" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><path d="M66 261L72 265L66 269" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><rect x="80" y="228" width="104" height="74" rx="8" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="132" y="250" text-anchor="middle" font-size="13" fill="var(--ink)">AI が読む</text><text x="132" y="270" text-anchor="middle" font-size="12" fill="var(--ink)">恐れ・囚われ</text><text x="132" y="288" text-anchor="middle" font-size="12" fill="var(--ink)">耐性・圧・支え</text><path d="M190 265L212 265" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><path d="M206 261L212 265L206 269" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><text x="214" y="212" text-anchor="start" font-size="13" fill="var(--ink)">3　見比べて、会いに行く</text><path d="M234 226H348Q356 226 356 234V246Q356 254 348 254H268L262 263L256 254H234Q226 254 226 246V234Q226 226 234 226Z" style="fill:var(--white);stroke:var(--coral)" stroke-width="1.5"/><text x="291" y="245" text-anchor="middle" font-size="13" fill="var(--ink)">何が気がかり？</text><circle cx="262" cy="276" r="9" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><path d="M247 306V301Q247 289 262 289Q277 289 277 301V306Z" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><circle cx="350" cy="276" r="9" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><path d="M335 306V301Q335 289 350 289Q365 289 365 301V306Z" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><path d="M6 326H394" stroke="var(--ink)" stroke-opacity=".3" stroke-width="1" fill="none"/><text x="6" y="348" text-anchor="start" font-size="13" fill="var(--ink)">人と AI で、することを分ける</text><rect x="6" y="360" width="150" height="50" rx="8" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="81" y="380" text-anchor="middle" font-size="13" fill="var(--ink)">人</text><text x="81" y="399" text-anchor="middle" font-size="12" fill="var(--ink)">選ぶ・見比べる・決める</text><rect x="244" y="360" width="150" height="50" rx="8" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="319" y="380" text-anchor="middle" font-size="13" fill="var(--ink)">AI</text><text x="319" y="399" text-anchor="middle" font-size="12" fill="var(--ink)">読む・問いを挙げる</text><path d="M162 376L238 376" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><path d="M232 372L238 376L232 380" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><path d="M238 396L162 396" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><path d="M168 392L162 396L168 400" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><text x="200" y="370" text-anchor="middle" font-size="12" fill="var(--ink)">物語</text><text x="200" y="413" text-anchor="middle" font-size="12" fill="var(--ink)">読みと問い</text></svg></figure>

<p class="reader-summary__title">概要</p>

<p class="reader-lead"><span class="reader-lead__label">背景</span>pjdhiro は、自分の判断のしかたを一つのアプリのように見て、Claude と二か月、書き出してきました。</p>

<strong>pjdhiro の振り返り：</strong>人生という時間と場の中で、目撃者のようなメインループが回り続けている。そのコアの関数が、Love駆動開発。この二か月で、Love駆動開発を、クラスとメソッドの名前と、そのつながりだけで書き、ファサードを作った。その奥にある機能の一つ、心の状態の移り変わりを読んで図に出すアプリを、概念実証として試作した。そのついでに、デザインパターンという、デザインの方法のやり方も記述した。概念を定義し、関係を書いてつなぐやり方で、全体の地図になるファサードを。構造類似と、群盲象を評すという二つの見方で、違うものをつなぐアダプターを。今はステートを。<!--出どころ:発言 2026-12-31-->

- **メインループ**：プログラムが動いているあいだ、ずっと回り続ける部分。[目撃者](../reader/witness.html)は、考えや感情が動くのを、ただ見ている側の自分です。
- **[Love駆動開発](../reader/love-driven-dev.html)**：人が何に駆られて動くのかを探り、そこで起きていることを分析して、対処しようとする見方。
- **概念実証**：できるかどうかを、小さく作って確かめること。
- **[ファサード](../reader/project-pattern-facade.html)**：込み入った中身の手前に置く、簡単な入口。
- **[アダプター](../reader/project-pattern-adapter.html)**：言葉や見方の違うものを、どちらも書き換えずにつなぐ部品。別々のものに同じ形を見つけるのが[構造類似](../reader/structural-similarity.html)、一つのものを違う所から見ていると気づくのが[群盲象を評す](../reader/blind-men-elephant.html)です。
- **[ステート](../reader/project-pattern-state-howto.html)**：いまの状態を指さし、状態ごとに応じ方を決めるやり方。

<div class="reader-lead"><span class="reader-lead__label">問い</span>
自分を一つのアプリのように見ると、中では、何かを見て、受けとめ、決めるしくみが動いています。その判断のしかたを、いまの AI は、取り出して書けるのか。書けたら、仕事の何に使えるのか。
</div>

<strong>pjdhiro の問い：</strong>Opus 5.6 は、私というアプリの判断のシステムを、オブジェクト指向で書けるのか？<!--出どころ:発言 2026-12-31-->

<div class="reader-lead"><span class="reader-lead__label">今の答え</span>
<p>人の心や振る舞いを描いた物語から、その人の心の状態の移り変わりを判定するところまでできました。オブジェクト指向は、ものごとを、性質とできることを持つ部品に分けて書くやり方です。pjdhiro が人の心を見るときの見方を、この部品に分けて書き、『走れメロス』と『葬送のフリーレン』の場面で動かしました。</p>
<p>書いてあるので、使うときは貼るだけです。目の前のことをうまく言葉にできなくても、「あの場面に似ている」と思う物語を AI に貼ると、「恐れ」や「圧」の手がかりと、本人に確かめる問いが返ってきます。場面を選び、見比べて決めるのは人です。</p>
</div>

この先には、もう少し大きな構想があります。

<strong>pjdhiro の構想：</strong>最終的には、創造の現状分析フレームワークと心の現状分析手法の二つで、物事の状態を動きの中で捉え、それをメタデザインに結びたい。<!--出どころ:発言 2026-12-31-->

[創造の現状分析フレームワーク](../reader/creation-framework.html)は物事が生まれる動きを、[心の現状分析手法](../reader/psyche-asis.html)は人の心の動きを見る道具です。[メタデザイン](../reader/metadesign.html)は、デザインの進め方のほうをデザインすることです。

<p class="reader-lead"><span class="reader-lead__label">注意</span>『山月記』の終わりに近い一節と、『走れメロス』の結末に触れます。pjdhiro の名前を添えた引用が本人の言葉で、ほかの文は Claude が書いています。試した条件と結果は、巻末の「試しのデータ」にまとめました。</p>

<details id="au-map-read" data-peek hidden><summary>図の読み方：この記事の地図</summary>

- **左の列**：章の並び。押すと、章の始まりが小窓で開き、そこから章へ移れます。
- **右の列**：その章で分かること。
- **赤い枠**：冒頭の問いに戻る章。

</details>

<figure class="glow-card reader-figure" id="au-map"><p class="fig-title"><b>この記事の地図</b> <a class="info-i" href="#au-map-read" aria-label="図「この記事の地図」の読み方"></a></p><svg xmlns="http://www.w3.org/2000/svg" class="fig-compact fig-w30" viewBox="0 0 400 434" role="img" aria-label="記事の地図。1 うまく言えないけれど（似た物語に置きかえる）、2 『山月記』を貼ってみた（返ってくる答え）、3 管理者と経営者の使いどころ（使えそうな四つの時）、4 プログラムの言葉で書いた（貼るだけで済むわけ）、5 二つの物語で確かめた（心の移り変わり）、6 ほかに、いまやれること（別の三つの使い方）、7 どこまで任せられるか（人が持つこと）、8 判断のしかたは、書けるのか（冒頭の問いの答え）、の順に進む"><text x="6" y="16" text-anchor="start" font-size="13" fill="var(--ink)">章</text><text x="254" y="16" text-anchor="start" font-size="13" fill="var(--ink)">分かること</text><path d="M240 46V98" stroke="var(--ink)" stroke-opacity=".5" stroke-width="1.6" fill="none" stroke-dasharray="5 4"/><path d="M240 98V150" stroke="var(--ink)" stroke-opacity=".5" stroke-width="1.6" fill="none" stroke-dasharray="5 4"/><path d="M240 150V202" stroke="var(--ink)" stroke-opacity=".5" stroke-width="1.6" fill="none" stroke-dasharray="5 4"/><path d="M240 202V254" stroke="var(--ink)" stroke-opacity=".5" stroke-width="1.6" fill="none" stroke-dasharray="5 4"/><path d="M240 254V306" stroke="var(--ink)" stroke-opacity=".5" stroke-width="1.6" fill="none" stroke-dasharray="5 4"/><path d="M240 306V358" stroke="var(--ink)" stroke-opacity=".5" stroke-width="1.6" fill="none" stroke-dasharray="5 4"/><path d="M240 358V410" stroke="var(--ink)" stroke-opacity=".5" stroke-width="1.6" fill="none" stroke-dasharray="5 4"/><a href="#au-ch1"><rect x="6" y="28" width="218" height="36" rx="8" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="16" y="51" text-anchor="start" font-size="13" fill="var(--ink)">1</text><text x="36" y="51" text-anchor="start" font-size="13" fill="var(--ink)">うまく言えないけれど</text></a><circle cx="240" cy="46" r="4" style="fill:var(--navy)"/><text x="254" y="51" text-anchor="start" font-size="13" fill="var(--ink)">似た物語に置きかえる</text><path d="M115 65L115 78" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><path d="M111 72L115 78L119 72" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><a href="#au-ch2"><rect x="6" y="80" width="218" height="36" rx="8" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="16" y="103" text-anchor="start" font-size="13" fill="var(--ink)">2</text><text x="36" y="103" text-anchor="start" font-size="13" fill="var(--ink)">『山月記』を貼ってみた</text></a><circle cx="240" cy="98" r="4" style="fill:var(--navy)"/><text x="254" y="103" text-anchor="start" font-size="13" fill="var(--ink)">返ってくる答え</text><path d="M115 117L115 130" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><path d="M111 124L115 130L119 124" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><a href="#au-ch3"><rect x="6" y="132" width="218" height="36" rx="8" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="16" y="155" text-anchor="start" font-size="13" fill="var(--ink)">3</text><text x="36" y="155" text-anchor="start" font-size="13" fill="var(--ink)">管理者と経営者の使いどころ</text></a><circle cx="240" cy="150" r="4" style="fill:var(--navy)"/><text x="254" y="155" text-anchor="start" font-size="13" fill="var(--ink)">使えそうな四つの時</text><path d="M115 169L115 182" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><path d="M111 176L115 182L119 176" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><a href="#au-ch4"><rect x="6" y="184" width="218" height="36" rx="8" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="16" y="207" text-anchor="start" font-size="13" fill="var(--ink)">4</text><text x="36" y="207" text-anchor="start" font-size="13" fill="var(--ink)">プログラムの言葉で書いた</text></a><circle cx="240" cy="202" r="4" style="fill:var(--navy)"/><text x="254" y="207" text-anchor="start" font-size="13" fill="var(--ink)">貼るだけで済むわけ</text><path d="M115 221L115 234" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><path d="M111 228L115 234L119 228" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><a href="#au-ch5"><rect x="6" y="236" width="218" height="36" rx="8" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="16" y="259" text-anchor="start" font-size="13" fill="var(--ink)">5</text><text x="36" y="259" text-anchor="start" font-size="13" fill="var(--ink)">二つの物語で確かめた</text></a><circle cx="240" cy="254" r="4" style="fill:var(--navy)"/><text x="254" y="259" text-anchor="start" font-size="13" fill="var(--ink)">心の移り変わり</text><path d="M115 273L115 286" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><path d="M111 280L115 286L119 280" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><a href="#au-ch6"><rect x="6" y="288" width="218" height="36" rx="8" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="16" y="311" text-anchor="start" font-size="13" fill="var(--ink)">6</text><text x="36" y="311" text-anchor="start" font-size="13" fill="var(--ink)">ほかに、いまやれること</text></a><circle cx="240" cy="306" r="4" style="fill:var(--navy)"/><text x="254" y="311" text-anchor="start" font-size="13" fill="var(--ink)">別の三つの使い方</text><path d="M115 325L115 338" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><path d="M111 332L115 338L119 332" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><a href="#au-ch7"><rect x="6" y="340" width="218" height="36" rx="8" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="16" y="363" text-anchor="start" font-size="13" fill="var(--ink)">7</text><text x="36" y="363" text-anchor="start" font-size="13" fill="var(--ink)">どこまで任せられるか</text></a><circle cx="240" cy="358" r="4" style="fill:var(--navy)"/><text x="254" y="363" text-anchor="start" font-size="13" fill="var(--ink)">人が持つこと</text><path d="M115 377L115 390" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><path d="M111 384L115 390L119 384" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><a href="#au-ch8"><rect x="6" y="392" width="218" height="36" rx="8" style="fill:var(--white);stroke:var(--coral)" stroke-width="1.5"/><text x="16" y="415" text-anchor="start" font-size="13" fill="var(--ink)">8</text><text x="36" y="415" text-anchor="start" font-size="13" fill="var(--ink)">判断のしかたは、書けるのか</text></a><circle cx="240" cy="410" r="4" style="fill:var(--coral)"/><text x="254" y="415" text-anchor="start" font-size="13" fill="var(--ink)">冒頭の問いの答え</text></svg></figure>

## うまく言えないけれど、あの場面に似ている

<!--OPEN-->

<a id="au-ch1"></a>

部下の様子がおかしい。会議の空気が重い。何かが起きているのに、うまく説明できないことがあります。

AI に相談しようとすると、まず説明を求められます。だれが、何を言い、どうなったのか。それが言葉になっていれば、半分は片づいています。社内の事情を、外のサービスに書いてよいのかも気になります。

けれども、「あの映画の、あの場面に似ている」とは言えることがあります。

このサイトでは、『走れメロス』と『葬送のフリーレン』の登場人物の心の状態を、場面ごとに読み解いてきました。物語の場面から心を読めるなら、読んだものを手がかりに、目の前の現場を見ることもできそうです。

<strong>pjdhiro の見方：</strong>目の前の現象とよく似た物語や映画のシーンを、Claude に渡す。それを通して、言語化ゼロで、コピペで、状況を分析できる。<!--出どころ:発言 2026-12-30-->

することは三つです。

1. 目の前の様子に似た、物語や映画の場面を思い出す
2. その場面の文章を、決まった頼み方と一緒に AI に貼る
3. 返ってきた読みを、自分の現場と見比べる

AI が読むのは、登場人物の心です。現場のことは、一言も渡しません。似ている所と違う所を見比べるのは、現場を知っている人です。

たとえば、こんな重ね方が考えられます。次の章で試すのは、一行めです。

<div class="tablefit ks-stack">
<table><thead><tr><th>目の前の様子</th><th>似た場面のある物語</th></tr></thead><tbody><tr><td>力はあるのに、途中のものを見せず、人に教えを請わない</td><td>『山月記』の、李徴の告白</td></tr><tr><td>一人で背負って走ってきた人が、締め切りの手前で「もう、どうでもいい」と言う</td><td>『走れメロス』の、峠の下</td></tr><tr><td>長く一緒にやってきた人が去り、いつも通りに見える</td><td>『葬送のフリーレン』の、第 1 話（原文は貼れないので、あらすじを貼る）</td></tr></tbody></table>
</div>

## 『山月記』の一節を、貼ってみた

<!--OPEN-->

<a id="au-ch2"></a>

一つめを試しました。中島敦の『山月記』は、詩人になりそこねて虎になった李徴が、昔の友に胸の内を語る話です。貼ったのは、「人間であった時、己は努めて人との交を避けた」と打ち明けるあたり、1,100 字ほどです。

頼み方は、次のとおりです。AI がページを開けないときは、ページの本文も写して渡します。

```
次のページの手法で、下の場面の人の心のいまを見てください。
・恐れ、囚われ、耐性、圧、支えの五つに分け、書かれていないことは「読めない」とする
・いまの状態を一つ置き、これから動きうる先を二つ以上挙げる
・仕事の場で、似た様子の人に出会ったとき、本人に確かめたいことを三つ挙げる

https://uminomae.github.io/project-design-theory/reader/psyche-asis-loop.html

場面：（ここに、物語の文章を貼る）
```

頼み方に挙げた五つは、心の内と外の、次の所を指します。

<details id="au-five-read" data-peek hidden><summary>図の読み方：心を、内の三つと外の二つから見る</summary>

- **円の中**：その人の側にあるもの。恐れ・囚われ・耐性の三つ。
- **円の外**：環境の側にあるもの。圧と支えの二つ。
- 輪の重なりは、Claude が見やすく並べたもので、心の深さの順ではありません。

</details>

<figure class="glow-card reader-figure" id="au-five" data-zoom data-zoom-title="心を、内の三つと外の二つから見る"><p class="fig-title"><b>心を、内の三つと外の二つから見る</b> <a class="info-i" href="#au-five-read" aria-label="図「心を、内の三つと外の二つから見る」の読み方"></a></p><svg xmlns="http://www.w3.org/2000/svg" class="fig-compact fig-w30" viewBox="0 0 400 302" role="img" aria-label="円が心の内側。中心に恐れ、それを囲む囚われ、いちばん外の輪に耐性がある。左の外から圧がかかり、右の外から支えが届く。恐れは、どんな弱い所・悪い所を、守れないのが怖いか。囚われは、その守りに、どれだけ強く囚われているか。耐性は、どれだけ持ちこたえられるか。圧は、環境からの負荷。支えは、頼れる人や機会"><circle cx="200" cy="128" r="98" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><circle cx="200" cy="140" r="66" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5" stroke-dasharray="5 4"/><circle cx="200" cy="152" r="33" style="fill:var(--white);stroke:var(--coral)" stroke-width="1.8"/><text x="200" y="157" text-anchor="middle" font-size="14" font-weight="700" fill="var(--coral)">恐れ</text><text x="200" y="103" text-anchor="middle" font-size="14" font-weight="700" fill="var(--ink)">囚われ</text><text x="200" y="56" text-anchor="middle" font-size="14" font-weight="700" fill="var(--ink)">耐性</text><text x="6" y="100" text-anchor="start" font-size="14" font-weight="700" fill="var(--ink)">圧</text><text x="6" y="154" text-anchor="start" font-size="13" fill="var(--ink)">環境からの</text><text x="6" y="171" text-anchor="start" font-size="13" fill="var(--ink)">負荷</text><path d="M24 128L96 128" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><path d="M90 124L96 128L90 132" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><path d="M24 118H70M24 138H70" stroke="var(--ink)" stroke-opacity=".35" stroke-width="1.6" fill="none"/><text x="394" y="100" text-anchor="end" font-size="14" font-weight="700" fill="var(--ink)">支え</text><text x="394" y="154" text-anchor="end" font-size="13" fill="var(--ink)">頼れる</text><text x="394" y="171" text-anchor="end" font-size="13" fill="var(--ink)">人や機会</text><path d="M376 128L304 128" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none" stroke-dasharray="5 4"/><path d="M310 124L304 128L310 132" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><text x="6" y="254" text-anchor="start" font-size="13" fill="var(--ink)">恐れ：どんな弱い所・悪い所を、守れないのが怖いか</text><text x="6" y="274" text-anchor="start" font-size="13" fill="var(--ink)">囚われ：その守りに、どれだけ強く囚われているか</text><text x="6" y="294" text-anchor="start" font-size="13" fill="var(--ink)">耐性：どれだけ持ちこたえられるか</text></svg></figure>

返ってきた答えの一部です。

<div class="tablefit ks-stack">
<table><thead><tr><th>見る所</th><th>AI の読み</th></tr></thead><tbody><tr><td>恐れ</td><td>「才能が足りないと露見すること。」</td></tr><tr><td>囚われ</td><td>「人を避け、磨くことも避けて自尊心を守り続けました。」</td></tr><tr><td>耐性</td><td>「尽きかけています。」</td></tr><tr><td>圧</td><td>「人間に戻れないこと、詩を発表する手段がないこと、日ごとに頭が虎に近づくこと。」</td></tr><tr><td>支え</td><td>「…聞き手はいそうです。その人が支えになっているかは読めません。」</td></tr></tbody></table>
</div>

いまの状態は「守っている」と置かれました。守ることに強く囚われている状態で、悪い状態という意味ではありません。

これから動きうる先も挙がりました。「抱えている」は、つらさを、つらいまま持っていられる状態です。

- 「聞き手に分ってもらえたと感じられれば、支えが耐性に効き、つらいまま「抱えている」へ移るかもしれません。」
- 「圧が増え、支えもないままなら、「誰も分らない」と閉じ、守りが強まるかもしれません。」

そして、仕事の場で似た様子の人に出会ったとき、確かめたいことです。

- 「途中のものを見せるとき、何がいちばん気がかりですか」
- 「いま、いちばん重い負担は何ですか。休めていますか」
- 「分ってもらえたと感じた相手や場面はありましたか。いま話せる人はいますか」

「どうして早く相談しなかったのか」と問い詰める前に、聞けることの候補が三つ手に入りました。「報告をしない人」と見ていた相手が、「足りないと知られるのを恐れている人」かもしれない、とも見えてきます。

物語は、本人ではありません。だから、答えでなく、問いとして持っていきます。

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="../reader/psyche-asis-loop.html#pal-ask">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">心の動きを、状態の移り変わりで見る（私の場合）：Claude と一緒に、場面ごとに読む</span><span class="reader-linkcard__sub">物語を貼る入口。押すと、くわしい手順の入った Claude が開き、表と図で返す。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/psyche-asis-loop.html#pal-ask</span></span>
</a>
<a class="reader-linkcard glow-link" href="../reader/psyche-asis.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">心の現状分析手法（私の場合）</span><span class="reader-linkcard__sub">五つの見方の手順と、使うときの注意。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/psyche-asis.html</span></span>
</a>
</div>

## 管理者と経営者の、使いどころ

<!--OPEN-->

<a id="au-ch3"></a>

物語を通す見方が合いそうなのは、書類には表れないことが、計画を左右しているときです。たとえば、次の四つです。

<figure class="glow-card reader-figure" id="au-use" data-zoom data-zoom-title="物語を貼る四つの時と、持ち帰るもの"><p class="fig-title"><b>物語を貼る四つの時と、持ち帰るもの</b></p><svg xmlns="http://www.w3.org/2000/svg" class="fig-compact fig-w30" viewBox="0 0 400 272" role="img" aria-label="四つの絵。1 一対一で話す前は、最初に聞くことを持ち帰る。2 変更を伝える前は、相手が失うと感じるもの。3 自分の決断が揺れるときは、自分が守ろうとするもの。4 チームで話すときは、話し始めの問い"><text x="6" y="18" text-anchor="start" font-size="13" fill="var(--ink)">1　一対一で話す前</text><circle cx="56" cy="72" r="9" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><path d="M41 102V97Q41 85 56 85Q71 85 71 97V102Z" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><circle cx="136" cy="72" r="9" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><path d="M121 102V97Q121 85 136 85Q151 85 151 97V102Z" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><path d="M44 26H68Q76 26 76 34V42Q76 50 68 50H62L56 59L50 50H44Q36 50 36 42V34Q36 26 44 26Z" style="fill:var(--white);stroke:var(--coral)" stroke-width="1.5"/><text x="56" y="43" text-anchor="middle" font-size="13" fill="var(--ink)">？</text><text x="96" y="118" text-anchor="middle" font-size="13" fill="var(--coral)">最初に聞くこと</text><text x="214" y="18" text-anchor="start" font-size="13" fill="var(--ink)">2　変更を伝える前</text><circle cx="264" cy="60" r="9" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><path d="M249 90V85Q249 73 264 73Q279 73 279 85V90Z" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><path d="M290 72L318 72" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none" stroke-dasharray="4 4"/><path d="M312 68L318 72L312 76" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><rect x="326" y="54" width="36" height="36" rx="4" style="fill:var(--white);stroke:var(--coral)" stroke-width="1.5" stroke-dasharray="4 3"/><text x="304" y="118" text-anchor="middle" font-size="13" fill="var(--coral)">相手が失うと感じるもの</text><text x="6" y="160" text-anchor="start" font-size="13" fill="var(--ink)">3　自分の決断が揺れるとき</text><circle cx="56" cy="200" r="9" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><path d="M41 230V225Q41 213 56 213Q71 213 71 225V230Z" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><path d="M80 214H104L140 192M104 214L140 236" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><path d="M132 192L140 192L137 199M132 236L140 236L137 229" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><text x="96" y="260" text-anchor="middle" font-size="13" fill="var(--coral)">自分が守ろうとするもの</text><text x="214" y="160" text-anchor="start" font-size="13" fill="var(--ink)">4　チームで話すとき</text><rect x="286" y="180" width="36" height="30" rx="4" style="fill:var(--white);stroke:var(--coral)" stroke-width="1.5"/><path d="M294 192H314" stroke="var(--ink)" stroke-opacity=".35" stroke-width="2" fill="none"/><circle cx="252" cy="204" r="7.65" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><path d="M239.25 229.5V225.25Q239.25 215.05 252 215.05Q264.75 215.05 264.75 225.25V229.5Z" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><circle cx="304" cy="220" r="6.48" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><path d="M293.2 241.6V238Q293.2 229.36 304 229.36Q314.8 229.36 314.8 238V241.6Z" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><circle cx="356" cy="204" r="7.65" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><path d="M343.25 229.5V225.25Q343.25 215.05 356 215.05Q368.75 215.05 368.75 225.25V229.5Z" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="304" y="260" text-anchor="middle" font-size="13" fill="var(--coral)">話し始めの問い</text></svg></figure>

貼る場面は、こう選びます。

- **一対一で話す前**：気になる部下に似た人物の場面
- **変更を伝える前**：長く守ってきたものを手放す人物の場面
- **自分の決断が揺れるとき**：撤退や引き継ぎの場面。自分に似た人物を選ぶ
- **チームで話すとき**：皆で読める場面。「うちに似ている所はどこか」から話し始める。特定の人を思い浮かべて選んだ場面は使わない

使うときは、三つに気をつけます。

- **見比べる**：似ている所と、違う所を一つずつ挙げてから使う
- **原文を貼る**：青空文庫で読める、著作権の切れた作品なら、原文を貼れます。映画は、あらすじの解説を貼ることになるので、解説を書いた人の見方も混ざります
- **決めつけない**：人の評価や、性格の判定には使わない。命や安全が心配なときは、分析をやめて、専門の窓口につなぐ

## この手法は、プログラムの言葉で書いてある

<!--OPEN-->

<a id="au-ch4"></a>

物語を貼るだけで済むのは、どう見るかのほうを、先に書いてあるからです。もとになるのは「心の現状分析手法」という、pjdhiro のやり方です。人の心を見るとき、頭の中で何をどの順に見ているか。その判断のしかたを、部品に分けて書いてあります。

書き始めたのは、思いがけない流れからでした。はじまりは、コミットの話です。プログラムの直しを記録することを、コミットと呼び、GitHub では、コミットした日のマスに緑の色が付きます。

<strong>pjdhiro の振り返り：</strong>昨年末、エンジニア出身の CEO の git コミットが明るい黄緑になったという画像が、タイムラインでよく見られた。私は 1 年遅れで。<!--出どころ:発言 2026-12-30-->

先に作ったのは、AI が自分で動く仕組みのほうでした。ハーネスは、AI に仕事をさせるための枠組みのことです。

<strong>pjdhiro の振り返り：</strong>友人には、計算機に向かって書きたいものがない、と言った。Claude Code CLI でハーネスだけ組んで、マルチエージェントで自律的に探索した論文が貯まる仕組みだけ作って、2ヶ月運用して止めた。Opus 4.6 では、それ以上無理そうなところまでやって。<!--出どころ:発言 2026-12-30-->

それが、今年の 11 月からの二か月で変わりました。

<strong>pjdhiro の振り返り：</strong>今、書いてしまっている。書こうと思ったわけではなかったのに。クラスとプロパティとメソッドだけだけど。<!--出どころ:発言 2026-12-30-->

何を書いているのか。クラスは一つのまとまりを表す箱で、箱が持つ性質をプロパティ、箱ができることをメソッドと呼びます。「心の現状分析手法」では、五つの見方がメソッドです。

<figure class="glow-card reader-figure" id="au-box" data-zoom data-zoom-title="頭の中の見方を、一つの箱に書き出す"><p class="fig-title"><b>頭の中の見方を、一つの箱に書き出す</b></p><svg xmlns="http://www.w3.org/2000/svg" class="fig-compact fig-w30" viewBox="0 0 400 238" role="img" aria-label="左の人の頭の中では、見方がひと続きで見えにくい。書き出すと、右の箱になる。箱の名は、心の現状分析手法。性質は、分析する人。できることは、1 初期化する、2 溶け込む、3 照らし合わせる、4 要因に分ける、5 力動で見る"><text x="6" y="18" text-anchor="start" font-size="13" fill="var(--ink)">頭の中の見方</text><circle cx="68" cy="106" r="40" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><path d="M44 186V174Q44 150 68 150Q92 150 92 174V186" fill="none" stroke="var(--navy)" stroke-width="1.5"/><path d="M40 108c8 -22 16 -22 18 -4s10 20 14 2s10 -20 14 -4s6 10 10 2" fill="none" stroke="var(--coral)" stroke-width="1.8" stroke-linecap="round"/><text x="68" y="208" text-anchor="middle" font-size="13" fill="var(--ink)">ひと続きで、</text><text x="68" y="226" text-anchor="middle" font-size="13" fill="var(--ink)">見えにくい</text><path d="M118 106L158 106" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><path d="M152 102L158 106L152 110" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><text x="138" y="96" text-anchor="middle" font-size="12" fill="var(--ink)">書き出す</text><text x="170" y="18" text-anchor="start" font-size="13" fill="var(--ink)">部品に分けた見方</text><rect x="170" y="30" width="224" height="200" rx="8" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><path d="M170 62H394M170 96H394" stroke="var(--navy)" stroke-opacity="1" stroke-width="1.2" fill="none"/><text x="282" y="51" text-anchor="middle" font-size="14" font-weight="700" fill="var(--ink)">心の現状分析手法</text><text x="182" y="84" text-anchor="start" font-size="13" fill="var(--ink)">性質：分析する人</text><text x="182" y="116" text-anchor="start" font-size="13" fill="var(--ink)">できること</text><text x="198" y="137" text-anchor="start" font-size="13" fill="var(--coral)">1　初期化する</text><text x="198" y="157" text-anchor="start" font-size="13" fill="var(--coral)">2　溶け込む</text><text x="198" y="177" text-anchor="start" font-size="13" fill="var(--coral)">3　照らし合わせる</text><text x="198" y="197" text-anchor="start" font-size="13" fill="var(--coral)">4　要因に分ける</text><text x="198" y="217" text-anchor="start" font-size="13" fill="var(--coral)">5　力動で見る</text></svg></figure>

五つの見方の流れだけを、短く書くと、こうなります。

```
心の現状分析手法(分析する人) {
  初期化する(見る側の心)        // 自分の気持ちを、先に落ち着ける
  溶け込む(相手)                // 相手の側に立ち、自分のものと分ける
  照らし合わせる(出来事)        // どんな恐れが、どのくらい強く出ているか
  要因に分ける(現象)            // 内の耐性と、外の圧・支えに分ける
  力動で見る(要因)              // どちらへ動きうるかを推測する
}
```

ここで見たものを、『山月記』の答えの表にあった五つ（「恐れ」「囚われ」「耐性」「圧」「支え」）に書き出し、いまの状態を置きます。

『走れメロス』と『葬送のフリーレン』の場面も、この流れを通ります。「分析する人」の所には人が入り、Claude にその役をさせることもできます。読めない所は「読めない」のまま、次へ渡す決まりです。

短い流れのうしろには、くわしい文章があります。

<strong>pjdhiro の構想：</strong>文章は、クラス、プロパティ、メソッドの解説書のようなもの。それを用いて、疑似コードで記述する。<!--出どころ:発言 2026-12-30-->

では、文章をコードに書き直すのは、何のためでしょうか。

<strong>pjdhiro の見方：</strong>文章に曖昧さが残っていないかのテストです。疑似コードに実装するという意味。素朴なテスト駆動開発的な意味で。<!--出どころ:発言 2026-12-30-->

いまは、コードが解説のページの文章と食い違っていないかを、テストで確かめています。

## 二つの物語で、確かめながら作った

<!--OPEN-->

<a id="au-ch5"></a>

見たものから心の状態を読む所は、物語を例にして作りました。

「素朴なテスト駆動開発」と呼んでいるのは、一つ決めて、人が見て確かめ、分かったことで次を決める進め方です。では、何を当てて確かめたのでしょうか。

<strong>pjdhiro の振り返り：</strong>メロスを小学生レベル、フリーレンを大人レベルとして、2 つをケースにテスト駆動開発した。<!--出どころ:発言 2026-12-30-->

pjdhiro の言うレベルは、どの年代に親しまれている物語か、です。『走れメロス』は、小学生でも知っているくらいの物語。『葬送のフリーレン』は、いまの大人も見ている物語です。

メロスでは、「間に合うか」という同じ問いへの応じ方が、場面ごとに変わります。それを手がかりに、Claude が状態の移り変わりを判定しました。

<details id="au-melos-read" data-peek hidden><summary>図の読み方：メロスの心の、状態の移り変わり</summary>

- **縦の並び**：この話で出てくる順。上下は、良し悪しではありません。
- **赤い線**：場面が変わっても、状態が変わらなかった所。
- **横の並び**：場面の順。間の長さは、時間の長さではありません。
- 当てはめは Claude の読みで、測った値ではありません。

</details>

<figure class="glow-card reader-figure" id="au-melos" data-zoom data-zoom-title="メロスの心の、状態の移り変わり"><p class="fig-title"><b>メロスの心の、状態の移り変わり</b> <a class="info-i" href="#au-melos-read" aria-label="図「メロスの心の、状態の移り変わり」の読み方"></a></p><svg xmlns="http://www.w3.org/2000/svg" class="fig-compact fig-w30" viewBox="0 0 400 264" role="img" aria-label="横に六つの場面、縦に五つの状態を並べた図。歌って歩く所は、いつも通り。川の前は、揺れている。峠の下と泉のあとは、どちらも守っている。夕日の中は、抱えている。刑場は、変わっている。峠から泉のあいだだけ、線が平らで、走り出しても状態は同じ"><path d="M88 34H394" stroke="var(--ink)" stroke-opacity=".18" stroke-width="1" fill="none"/><text x="6" y="39" text-anchor="start" font-size="13" fill="var(--ink)">いつも通り</text><path d="M88 78H394" stroke="var(--ink)" stroke-opacity=".18" stroke-width="1" fill="none"/><text x="6" y="83" text-anchor="start" font-size="13" fill="var(--ink)">揺れている</text><path d="M88 122H394" stroke="var(--ink)" stroke-opacity=".18" stroke-width="1" fill="none"/><text x="6" y="127" text-anchor="start" font-size="13" fill="var(--ink)">守っている</text><path d="M88 166H394" stroke="var(--ink)" stroke-opacity=".18" stroke-width="1" fill="none"/><text x="6" y="171" text-anchor="start" font-size="13" fill="var(--ink)">抱えている</text><path d="M88 210H394" stroke="var(--ink)" stroke-opacity=".18" stroke-width="1" fill="none"/><text x="6" y="215" text-anchor="start" font-size="13" fill="var(--ink)">変わっている</text><path d="M112 34L164 78" stroke="var(--navy)" stroke-opacity="1" stroke-width="1.8" fill="none"/><path d="M164 78L216 122" stroke="var(--navy)" stroke-opacity="1" stroke-width="1.8" fill="none"/><path d="M216 122L268 122" stroke="var(--coral)" stroke-opacity="1" stroke-width="2.6" fill="none"/><path d="M268 122L320 166" stroke="var(--navy)" stroke-opacity="1" stroke-width="1.8" fill="none"/><path d="M320 166L372 210" stroke="var(--navy)" stroke-opacity="1" stroke-width="1.8" fill="none"/><circle cx="112" cy="34" r="8" style="fill:var(--white);stroke:var(--navy)" stroke-width="2"/><text x="112" y="240" text-anchor="middle" font-size="12" fill="var(--ink)">歌って</text><text x="112" y="256" text-anchor="middle" font-size="12" fill="var(--ink)">歩く</text><circle cx="164" cy="78" r="8" style="fill:var(--white);stroke:var(--navy)" stroke-width="2"/><text x="164" y="240" text-anchor="middle" font-size="12" fill="var(--ink)">川の前</text><text x="164" y="256" text-anchor="middle" font-size="12" fill="var(--ink)">で泣く</text><circle cx="216" cy="122" r="8" style="fill:var(--white);stroke:var(--coral)" stroke-width="2"/><text x="216" y="240" text-anchor="middle" font-size="12" fill="var(--ink)">峠で</text><text x="216" y="256" text-anchor="middle" font-size="12" fill="var(--ink)">投げ出す</text><circle cx="268" cy="122" r="8" style="fill:var(--white);stroke:var(--coral)" stroke-width="2"/><text x="268" y="240" text-anchor="middle" font-size="12" fill="var(--ink)">泉から</text><text x="268" y="256" text-anchor="middle" font-size="12" fill="var(--ink)">走り出す</text><circle cx="320" cy="166" r="8" style="fill:var(--white);stroke:var(--navy)" stroke-width="2"/><text x="320" y="240" text-anchor="middle" font-size="12" fill="var(--ink)">夕日の</text><text x="320" y="256" text-anchor="middle" font-size="12" fill="var(--ink)">中を走る</text><circle cx="372" cy="210" r="8" style="fill:var(--white);stroke:var(--navy)" stroke-width="2"/><text x="372" y="240" text-anchor="middle" font-size="12" fill="var(--ink)">刑場で</text><text x="372" y="256" text-anchor="middle" font-size="12" fill="var(--ink)">友に話す</text><text x="270" y="148" text-anchor="end" font-size="12" fill="var(--coral)">走り出しても、状態は同じ</text></svg></figure>

<details><summary>詳しく — 場面ごとの、原文の言葉</summary>

<div class="tablefit ks-stack">
<table><thead><tr><th>場面</th><th>原文の言葉</th><th>心の状態</th></tr></thead><tbody><tr><td>歌って歩く</td><td>「そんなに急ぐ必要も無い。ゆっくり歩こう」</td><td>いつも通り</td></tr><tr><td>川の前で、泣いて願う</td><td>「王城に行き着くことが出来なかったら、あの佳い友達が、私のために死ぬのです」</td><td>揺れている</td></tr><tr><td>峠の下で、投げ出す</td><td>「私は、おくれて行くだろう」</td><td>守っている</td></tr><tr><td>泉のあと、走り出す</td><td>「日没までには、まだ間がある」</td><td>守っている</td></tr><tr><td>夕日の中を走る</td><td>「いや、まだ陽は沈まぬ」</td><td>抱えている</td></tr><tr><td>刑場で、友に打ち明ける</td><td>「途中で一度、悪い夢を見た」</td><td>変わっている</td></tr></tbody></table>
</div>

</details>

泉のあとは、力が戻って走り出しています。それでも、投げ出しかけたことは「忘れてしまえ」と遠ざけたままなので、まだ「守っている」です。元気に見えても、中は変わっていないことがあります。

二つの物語は、時間の幅も、気持ちの出方も違います。

<div class="tablefit ks-stack">
<table><thead><tr><th>見る所</th><th>『走れメロス』</th><th>『葬送のフリーレン』</th></tr></thead><tbody><tr><td>時間の幅</td><td>読んだのは、最後の一日</td><td>何十年にもわたる出来事</td></tr><tr><td>気持ちの出方</td><td>「もう、どうでもいい」のように、本人が言葉にする</td><td>本人も気づいていない気持ちがあり、言葉だけでは読めない</td></tr></tbody></table>
</div>

先にメロスで形を作り、あとからフリーレンを当てると、足りない所が見えます。フリーレンの涙の場面は、はじめの読みでは収まらず、pjdhiro の見方をもとに、「悲しかったことに、意識ではまだ気づいていなかった涙」と読み直しました。

職場の人の心も、本人が言葉にしてくれるとは限りません。気持ちを言葉にする人物と、言葉にしない人物の両方を通してあることが、現場に似た場面を読むときの足場になりそうです。

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="../reader/state-loop-cases.html#slc-melos">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">二つの物語で、心の状態の移り変わりを見る：『走れメロス』</span><span class="reader-linkcard__sub">場面ごとの読みと、そう読んだ理由。状態の移り変わりの図つき。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/state-loop-cases.html#slc-melos</span></span>
</a>
<a class="reader-linkcard glow-link" href="../reader/naive-tdd.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">「素朴なテスト駆動開発」のやり方</span><span class="reader-linkcard__sub">一つ決めて、見て確かめ、次を決める、三つの手順。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/naive-tdd.html</span></span>
</a>
</div>

## ほかに、いまやれること

<!--OPEN-->

<a id="au-ch6"></a>

物語を貼るほかにも、いま使える所があります。会社での生成 AI の使い道は、いまのところ、文章づくりと情報集めが中心です。そこから一歩進めた使い方を、三つ挙げます。

**書類どうしの食い違いを探す**：計画書、議事録、予算の表を渡し、食い違いを挙げてもらいます。作り話の書類で試すと、契約の予定日までに法務の確認が終わらない、というような、二つを見比べないと分からないものも見つけました。

<figure class="glow-card reader-figure" id="au-gap" data-zoom data-zoom-title="二つの書類を重ねて、見える食い違い"><p class="fig-title"><b>二つの書類を重ねて、見える食い違い</b></p><svg xmlns="http://www.w3.org/2000/svg" class="fig-compact fig-w30" viewBox="0 0 400 214" role="img" aria-label="作り話の計画書には、契約は 2 月 10 日とある。議事録には、法務の確認は 2 月 3 日から 2 週間とある。一本の日付の線に重ねると、確認は 2 月 17 日ごろまで続き、2 月 10 日の契約の日には終わっていない"><rect x="6" y="28" width="40" height="50" rx="4" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><path d="M14 40H38M14 49H38M14 58H28" stroke="var(--ink)" stroke-opacity=".35" stroke-width="2" fill="none"/><text x="56" y="46" text-anchor="start" font-size="13" fill="var(--ink)">計画書</text><text x="56" y="68" text-anchor="start" font-size="13" fill="var(--ink)">契約は 2 月 10 日</text><rect x="214" y="28" width="40" height="50" rx="4" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><path d="M222 40H246M222 49H246M222 58H236" stroke="var(--ink)" stroke-opacity=".35" stroke-width="2" fill="none"/><text x="264" y="46" text-anchor="start" font-size="13" fill="var(--ink)">議事録</text><text x="264" y="68" text-anchor="start" font-size="12" fill="var(--ink)">法務の確認は 2 月 3 日</text><text x="264" y="85" text-anchor="start" font-size="12" fill="var(--ink)">から 2 週間</text><path d="M26 84L26 112" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><path d="M22 106L26 112L30 106" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><path d="M234 84L234 112" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><path d="M230 106L234 112L238 106" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><path d="M20 186H384" stroke="var(--ink)" stroke-opacity=".5" stroke-width="1.4" fill="none"/><rect x="74" y="150" width="238" height="22" rx="4" style="fill:color-mix(in srgb, var(--navy) 10%, var(--white));stroke:var(--navy)" stroke-width="1.5"/><text x="241.0" y="166" text-anchor="middle" font-size="13" fill="var(--ink)">法務の確認</text><path d="M193 134V186" stroke="var(--coral)" stroke-opacity="1" stroke-width="2" fill="none"/><text x="193" y="128" text-anchor="middle" font-size="14" font-weight="700" fill="var(--coral)">契約</text><path d="M74 182V190" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><text x="74" y="206" text-anchor="middle" font-size="12" fill="var(--ink)">2/3</text><path d="M193 182V190" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><text x="193" y="206" text-anchor="middle" font-size="12" fill="var(--coral)">2/10</text><path d="M312 182V190" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><text x="312" y="206" text-anchor="middle" font-size="12" fill="var(--ink)">2/17</text></svg></figure>

社内の書類を渡す前に、会社の決まりと、そのサービスでの情報の扱いを確かめます。

**やり方を手順書にする**：うまくいった仕事の経緯を渡し、対話しながら、名前の付いた手順にします。引き継ぎや、次の計画の下敷きになります。

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="ai-ojt.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">AI に OJT：ファサードパターンのやり方を表出化した七週間のケーススタディ</span><span class="reader-linkcard__sub">六つの手順の前に「分かる」を置き、七週間の作業をたどったノート。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/ai-collab/ai-ojt.html</span></span>
</a>
</div>

**書いたものを、別の AI に見直させる**：このページも、前の下書きを別の AI に見せました。返ってきた指摘には、書いた AI が見落としていた、事実の誤りも含まれていました。書いた AI とは別の会話で頼むのがこつです。

<details><summary>出典</summary>

帝国データバンク「[生成AIに関する企業の動向調査（2026年3月）](https://www.tdb.co.jp/report/economic/20260514-genai/)」（2026 年 5 月 14 日）。生成 AI を業務で活用している企業 3,560 社の答えで、主な使い道は、文章の作成・要約・校正が 45.1％、情報収集が 21.8％

</details>

## どこまで任せられるか

<!--OPEN-->

<a id="au-ch7"></a>

任せ方の境目は、こう引けそうです。

- **任せられそうなこと**：材料を読み、決まった順に並べ、見落としの候補と、確かめる問いを出す
- **人が持つこと**：似た場面を選ぶ。現場と見比べる。金額や日付を確かめる。本人に聞いて、決める

二つに分けましたが、仕事の中ではつながっています。行き来しながら、問いが絞られていきます。

<figure class="glow-card reader-figure" id="au-loop" data-zoom data-zoom-title="行き来しながら、問いを絞る"><p class="fig-title"><b>行き来しながら、問いを絞る</b></p><svg xmlns="http://www.w3.org/2000/svg" class="fig-compact fig-w30" viewBox="0 0 400 276" role="img" aria-label="左が人、右が AI。人が似た場面を選んで貼り、AI が決まった順に読み、問いの候補を挙げて返す。人が現場と見比べ、足りなければ貼り直して一巡する。問いが絞れたら、人が本人に聞いて、決める"><text x="82" y="18" text-anchor="middle" font-size="14" font-weight="700" fill="var(--ink)">人</text><text x="318" y="18" text-anchor="middle" font-size="14" font-weight="700" fill="var(--ink)">AI</text><path d="M200 30V214" stroke="var(--ink)" stroke-opacity=".3" stroke-width="1" fill="none" stroke-dasharray="5 5"/><rect x="6" y="34" width="152" height="42" rx="8" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="82" y="60" text-anchor="middle" font-size="13" fill="var(--ink)">似た場面を選ぶ</text><rect x="242" y="34" width="152" height="42" rx="8" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="318" y="60" text-anchor="middle" font-size="13" fill="var(--ink)">決まった順に読む</text><rect x="242" y="130" width="152" height="42" rx="8" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="318" y="156" text-anchor="middle" font-size="13" fill="var(--ink)">問いの候補を挙げる</text><rect x="6" y="130" width="152" height="42" rx="8" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="82" y="156" text-anchor="middle" font-size="13" fill="var(--ink)">現場と見比べる</text><rect x="6" y="226" width="152" height="42" rx="8" style="fill:var(--white);stroke:var(--coral)" stroke-width="1.5"/><text x="82" y="252" text-anchor="middle" font-size="13" fill="var(--ink)">本人に聞いて、決める</text><path d="M164 55L236 55" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><path d="M230 51L236 55L230 59" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><text x="200" y="48" text-anchor="middle" font-size="12" fill="var(--ink)">貼る</text><path d="M318 80L318 126" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><path d="M314 120L318 126L322 120" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><path d="M236 151L164 151" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><path d="M170 147L164 151L170 155" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><text x="200" y="144" text-anchor="middle" font-size="12" fill="var(--ink)">返す</text><path d="M82 126L82 80" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><path d="M78 86L82 80L86 86" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><text x="92" y="108" text-anchor="start" font-size="12" fill="var(--ink)">貼り直す</text><path d="M82 176L82 222" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><path d="M78 216L82 222L86 216" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><text x="92" y="204" text-anchor="start" font-size="12" fill="var(--ink)">問いが絞れたら</text></svg></figure>

数字の合計は、AI が誤ることもあるので、表計算で確かめます。人の心のほうには、答え合わせの表がありません。確かめる道は、本人と話すことです。

## 判断のしかたは、書けるのか

<!--OPEN-->

<a id="au-ch8"></a>

冒頭の問いに戻ります。pjdhiro が頭の中でしていた見方は、五つの部品に分けて書けました。物語に当てると、人物の心が「守っている」から「抱えている」へ、と移っていくところまで判定できました。

書いてあるので、ほかの人も AI も、同じ順にたどれます。書いたあとも、最後に決めるところは人に残ります。

まずは、似た場面を一つ貼り、返ってきた問いを一つだけ持って、その人に会いに行く。いまの AI の現実的な使いどころは、その手前の支度にありそうです。

## この使い方が働く条件

<!--OPEN-->

<div class="tablefit ks-stack">
<table><thead><tr><th>道具</th><th>このやり方での役</th></tr></thead><tbody><tr><td>Claude（ファイルを読み書きして作業できるアプリ、Claude Code）</td><td>物語の場面を読み、手法の問いに順に答える。書類を見比べる</td></tr><tr><td>手法の解説のページ</td><td>どの順に、何を見るかを決めておく</td></tr><tr><td>手法のコードとテスト</td><td>解説に曖昧さや食い違いが無いかを確かめる</td></tr></tbody></table>
</div>

## 段階によって、このやり方はどう読まれるか

<!--OPEN-->

🚧 工事中です。

## AI がこのページを使うとき

<!--OPEN-->

<a id="ks-ai"></a>このページは、AI に読ませて使うこともできます。<a class="info-i" href="#ks-ai-howto" aria-label="AI に読ませる使い方について"></a>

<details id="ks-ai-howto" data-peek hidden><summary>AI に読ませる使い方</summary>

たとえば、このページの URL や原稿を Claude や ChatGPT に渡して、物語の場面を読む相手をさせるときです。そのとき AI に守ってほしいことを、本文から抜き出して、次の畳みに並べています。

</details>

<details><summary>AI に守ってほしいこと</summary>

#### いつ使うか

- 目の前の様子に似た物語の場面から、人に会う前の問いを用意したいとき
- 計画書や議事録の食い違いを、会議の前に探したいとき

#### 一つに丸めない

- 二回ずつの小さな試しです。どの会社でも同じ結果になる証拠として読まないでください
- 状態の名前は、二回で割れました。診断や、人の評価として返さないでください

#### 何を返すか

- 書かれていないことは「読めない」と返し、推測には推測と付けます
- 文章が無いときや開けないときは、記憶で埋めず、原文を貼るように頼みます
- 読むのは登場人物の心です。現場の人の心として、言い切りません
- 終わりに、本人に確かめることを挙げます。どの読みを取るかを決めるのは、人に委ねます
- 金額や日付は、計算した式と、見た書類の場所を添えます

#### 本人の言葉と、AI の説明を分ける

- pjdhiro の名前を添えた引用のカードは、本人の言葉です。ほかの文は、Claude が書いた説明です
- AI のまとめを、本人の言葉として書き戻しません

</details>

## 関連するページ

<!--OPEN-->

<a id="ks-links"></a>同じ作業を、別の所から見たノートです。

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="ai-42days-1.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">AI 協働 42 日の記録：「プロジェクトをデザインする方法」をデザインする</span><span class="reader-linkcard__sub">11 月 7 日からの 42 日を、時期を追って見た記録。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/ai-collab/ai-42days-1.html</span></span>
</a>
<a class="reader-linkcard glow-link" href="shelf-ai-collab.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">AI協働のやり方の目次</span><span class="reader-linkcard__sub">プロジェクトデザイン論のサイトを作るプロジェクトで、AI とどう協働してきたかを書いたノートの一覧。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/ai-collab/shelf-ai-collab.html</span></span>
</a>
</div>

## 試しのデータ

<!--OPEN-->

本文の二つの試しは、2026 年 12 月 30 日に、別々の会話で二回ずつ行いました。使ったのは、題の上の帯に名前のある Claude です。小さな試しなので、そろった所と割れた所を、そのまま載せます。

<!--UML:results AI に任せる仕事の試し | 二回ずつの小さな試しで、どの場面でも同じになる証拠ではない-->

<div class="tablefit ks-stack">
<table><thead><tr><th>試したこと</th><th>二回ともできた</th><th>割れた・誤った</th></tr></thead><tbody><tr><td>『山月記』の一節から、心のいまを読む</td><td>才能の不足が露見する恐れを挙げる。分かってくれる人がいるかを、次に動く鍵と見る</td><td>いまの状態の名前。一回めは「守っている」、二回めは「揺れている」</td></tr><tr><td>書類の食い違いを探す</td><td>公開日、担当者、英語版、契約の日程、台数の五つを見つける</td><td>予算の合計。内訳を足すと 860 万円なのに、一回めは「足し算は 800 万円で、計画書と合っています」と書いた</td></tr></tbody></table>
</div>

<!--FIGURE:ai-use-2months-uml-->

試した条件は、次のとおりです。

- **貼った範囲**：『山月記』の「何故こんな運命になったか判らぬと」から「夜露のためばかりではない。」まで。本文の答えの引用は、一回めからです
- **渡し方**：頼み方の中の URL のページは、本文を文字にして一緒に渡しました。Claude Code の会話で行い、このサイトを作る作業用の決まりも読み込まれていました。ふつうのチャットの画面では、まだ試していません
- **書類**：作り話の計画書・議事録・予算の表に、食い違いを六つ入れました。一回めは五つ、二回めは六つとも見つけました
- **コードに答えを入れる試し**：作り話の場面で二回行い、どちらも最後まで進みました。状態の名前は「揺れている」と「守っている」に割れました
- **だれの案か**：「心の現状分析手法」の五つの見方は pjdhiro のやり方で、五つに書き出す表と、状態の当てはめは Claude の案です

まだ確かめていないことは、三つあります。

- 実際の職場で、物語から出た読みと、本人の答えがどのくらい合うか
- あまり知られていない作品でも、手がかりが同じようにそろうか
- 使いどころに挙げた四つの場面で、役に立つか

## 出典

<!--OPEN-->

- 中島敦「[山月記](https://www.aozora.gr.jp/cards/000119/files/624_14544.html)」（青空文庫）
- [心の現状分析手法（私の場合）](../reader/psyche-asis.html)
- [心の動きを、状態の移り変わりで見る（私の場合）](../reader/psyche-asis-loop.html)
- [二つの物語で、心の状態の移り変わりを見る](../reader/state-loop-cases.html)
- [AI に OJT](ai-ojt.html)
