# AI の活用：二か月やってみたら、できそうなことが見えてきた

<!--分類「AI 協働のやり方」のノート（カテゴリ ログ・2026-12-30・工事中）。本人の言葉は decisions.md の「出すと決めた本人の言葉」の行。章の順は、していたこと → 四つの問い → 見渡せたこと → 構想 → テスト → できそうなこと。できた・できないを採点する形にしない。初めて読者に出すかは pjdhiro が決める-->

<div class="reader-lead glow-card" id="au-gist"><span class="reader-lead__label">ざっくりいうと</span>
<p>このページは、pjdhiro の見方を Claude がまとめ、pjdhiro が AI と二か月、自分の判断の仕方をナレッジに書いてきた一事例を、12 月の作業から紹介しています。</p>
<p>問い：何がどこまで記述でき、そこからどんな構想が描けるのでしょうか。</p>
<p>今のところの答え：四つの向きから書いてみて、続きの計画が引けるほどに見渡せました。</p>
<p>骨格：四つの試みから始め、見渡せたことを挙げ、文章を解説書にして疑似コードで書く構想へ進みます。</p>
</div>

<p class="reader-summary__title">概要</p>

<div class="reader-lead"><span class="reader-lead__label">問い</span>
pjdhiro の判断の仕方を、読者や AI が使えるナレッジに書こうとしたとき、12 月の作業で何がどこまでできたか。そこから、どんな構想が描けるか。
</div>

<div class="reader-lead"><span class="reader-lead__label">今の答え</span>
<p>概念どうしのつながり、デザイン方法の作り方、心の状態の移り変わりは、図や手順や疑似コードの形になりました。階層は、所々に見えています。</p>
<p>その先の構想は、文章を部品の解説書にして、疑似コードで組むことです。疑似コードに書いてみると、文章の曖昧な所にも気づけます。</p>
</div>

<p class="reader-lead"><span class="reader-lead__label">注意</span>一つのサイトの一事例です。pjdhiro の名前を添えた引用が本人の言葉で、地の文は Claude が書いています。</p>

## 12 月にしていたこと

<!--OPEN-->

pjdhiro は、AI の Claude と、プロジェクトデザイン論のサイトを作っています。2026 年 11 月 7 日に始めてから、七週半ほどです。12 月の作業を、pjdhiro はこうふり返っています。

<strong>pjdhiro の振り返り：</strong>この12月の作業は、私という判断システムを、心の面から記述していたといえます。構想の PoC（概念実証）をしていた、と言えると思います。<!--出どころ:発言 2026-12-30-->

何を試していたのかは、次のように話しています。

<strong>pjdhiro の振り返り：</strong>AI でどこまでできるのか、試してみた。やりたいことは、プロジェクトデザイン論の作成。そのために探索しなければならないし、知識を表出化しなければならなかった。<!--出どころ:発言 2026-12-30-->

表出化は、頭の中にあって言葉になっていなかったことを、言葉や図にすることです。作っているのは、読者か AI が活用するナレッジです。

<!--UML:instances 判断の仕方を記述する試み | 問いの並び-->

## 四つの「記述できるか？」

<!--OPEN-->

12 月に試していたことは、四つの問いにまとまります。

<strong>pjdhiro の問い：</strong>概念どうしが、UML で記述できるか？<br>デザイン方法のデザインの過程（メタデザインのフロー）が、記述できるか？<br>心の状態の遷移を、記述できるか？<br>それを、論として階層的に記述できるか？<!--出どころ:発言 2026-12-30-->

<!--FIGURE:ai-use-2months-uml-->

### 概念どうしを、UML で

UML は、ソフトウェアの組み立てを箱と線で描く書き方です。12 月 30 日の時点で、146 の概念を箱にして、384 本の線で結んでいます。

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="../reader/uml-overview.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">UML 全体図</span><span class="reader-linkcard__sub">概念の箱と線を、一枚に並べた図（工事中）。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/uml-overview.html</span></span>
</a>
</div>

### デザイン方法のデザインの過程を

進め方そのものの作り方を、六つの手順に書きました。コントラストを強める、指し示す、つなぐ、名付ける、くり返す、持ち上げる、の六つです。Claude が作業を見直すときの手順にもしています。

この手順を、pjdhiro が Claude にどう渡したかは、別のノートにあります。

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="ai-ojt.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">AI に OJT：一筆書きから、ファサードパターンのやり方を表出化した七週間のケーススタディ</span><span class="reader-linkcard__sub">六つの手順の前に「分かる」を置き、七つの手順で七週間をたどったノート（工事中）。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/ai-collab/ai-ojt.html</span></span>
</a>
</div>

### 心の状態の遷移を

心の状態を、どの恐れが、どのくらいの囚われの強さで出ているかで見分けます。『走れメロス』と『葬送のフリーレン』に当てて、移り変わりを図にしました。

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="../reader/state-loop.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">心の状態遷移とは</span><span class="reader-linkcard__sub">状態の見分け方と、二つの物語の例（工事中）。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/state-loop.html</span></span>
</a>
</div>

疑似コードでも書いてみました。疑似コードは、処理の流れを、プログラムに似せて短く書いたものです。題材は、感情処理、心の現状分析手法、受容の三つです。受容は、小さなプログラムにして動かしました。

### 論としての階層を

階層として読める所は、いくつかできています。目次とページの親子、論の部と章、「理解負債は負債の一種」のような概念の上下です。

384 本の線のうち、上下を表すのは 14 本で、ほとんどは横の関わりでした。概念のつながりは、上下よりも、網のような形に近いのかもしれません。

<!--UML:until 見渡せたこと-->

## 見渡せたこと

<!--OPEN-->

四つを試したところで、pjdhiro には、この先の道のりが見えてきました。

<strong>pjdhiro の見方：</strong>描きたいものは、遠くにあります。それに届きそうだと思っています。ここまでできたことを整理し、このまま適切に実装していけば。その計画が引ける程度に、見渡せたのだと思います。<!--出どころ:発言 2026-12-30-->

手前にある目標は、二つです。

<strong>pjdhiro の問い：</strong>LDD（Love駆動開発）について、クラスとメソッドで全てを接続できるのではないか？<br>心の分析手法について、システムのように疑似コードで記述できるのではないか？<!--出どころ:発言 2026-12-30-->

Love駆動開発は、このサイトの中心にある論です。クラスは、概念を表す箱のことで、性質（プロパティ）と、できること（メソッド）を持ちます。

Love駆動開発の箱には、「分析する」と「対処する」の二つのメソッドがあります。その先につながる概念のうち、心に関わるものを並べると、次のように読めます。

```
Love駆動開発 {
  分析する(場面) {
    見たもの = 心の現状分析手法(場面)
    return 心の状態(見たもの)
  }
  対処する(状態) {
    感情処理(状態)
    意思決定(状態)
    構想(状態)      // 要るとき
  }
}
```

見渡せたので、まだ確かめていないことも見えてきました。

- 分析の結果を、心の状態へどう渡すか
- 心の現状分析手法の五つの見方を、どう重ねて使うか
- 箱と箱を結ぶ線が、どの性質や、どのメソッドの話なのか

## 構想：文章を解説書にして、疑似コードで書く

<!--OPEN-->

ここからは、これからの構想です。

<strong>pjdhiro の構想：</strong>文章は、クラス、プロパティ、メソッドの解説書のようなもの。それを用いて、疑似コードで記述する。<!--出どころ:発言 2026-12-30-->

前の章の疑似コードに出てくる名前には、どれも解説のページがあります。

<div class="tablefit ks-stack">
<table><thead><tr><th>疑似コードの名前</th><th>解説のページ</th></tr></thead><tbody><tr><td>心の現状分析手法()</td><td><a href="../reader/psyche-asis.html">心の現状分析手法（私の場合）</a></td></tr><tr><td>心の状態()</td><td><a href="../reader/state-loop.html">心の状態遷移とは</a>（工事中）</td></tr><tr><td>感情処理()</td><td><a href="../reader/emotional-processing.html">感情処理とは</a>（工事中）</td></tr><tr><td>意思決定()</td><td><a href="../reader/decision-making.html">意思決定とは</a>（工事中）</td></tr><tr><td>構想()</td><td><a href="../reader/kousou.html">構想とは</a></td></tr></tbody></table>
</div>

疑似コードには、流れだけを短く書きます。くわしいことは、名前の先の解説書が受け持ちます。

## 実装することが、文章のテストになる

<!--OPEN-->

解説書を疑似コードに書くことには、もう一つの働きがあります。

<strong>pjdhiro の見方：</strong>文章に曖昧さが残っていないかのテストです。疑似コードに実装するという意味。素朴なテスト駆動開発的な意味で。<!--出どころ:発言 2026-12-30-->

文章は、曖昧な所があっても、なんとなく読めてしまいます。疑似コードにするには、何を受け取り、何を渡すのかを書くことになります。解説書と矛盾なく書けるかを見ると、曖昧な所に気づけます。

12 月 17 日に、Claude が心の現状分析手法を書いたときが、そうでした。感情処理が持つメソッドとも、「心を見る人」という別の箱のメソッドとも読めました。図では感情処理の一例として結び、本文では受け持ちを分けて書いてあったからです。

進め方は、三つの手順のくり返しです。合っているかを決めるのは、人です。

1. **一つ決める**：解説書を読み、一か所だけ疑似コードにする。端の場合は後に回し、一つの例で骨組みが見えればよい
2. **見て確かめる**：言いたかったことと合うかを、人が見る
3. **次を決める**：合えば次の一か所へ進み、違えば解説書か疑似コードを直す

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="../reader/naive-tdd.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">「素朴なテスト駆動開発」のやり方</span><span class="reader-linkcard__sub">三つの手順の、もとのページ（工事中）。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/naive-tdd.html</span></span>
</a>
</div>

## そこからできそうなこと

<!--OPEN-->

まだ試していませんが、曖昧さの減った解説書がそろうと、次のことができそうです。この三つは、Claude が考えた案です。

- **意味がずれにくい**：「恐れ」のような言葉は、人によっても、AI によっても受け取り方が違う。同じ解説書を見れば、同じ中身で話しやすい
- **組み替えられる**：読者が、同じ部品を呼んで、自分のプロジェクトの流れを書ける
- **任せられる**：人や AI に頼むとき、流れと解説書を一緒に渡せる。人が判断する所も、流れの中に書いておける

人の判断の仕方を、読者や AI が、名前で呼んで使えるナレッジにする。12 月の作業から見えてきたのは、そういう構想です。

## この使い方が働く条件

<!--OPEN-->

どんなときに働き、どんなときに働かないかは、🚧 工事中です。使った道具と、その役は、次のとおりです。

<div class="tablefit ks-stack">
<table><thead><tr><th>道具</th><th>このやり方での役</th></tr></thead><tbody><tr><td>Claude Code（Claude のアプリのうち、手元のファイルを直に読み書きして作業するもの）</td><td>解説の文章・図・疑似コードを書き、pjdhiro の直しを受ける</td></tr><tr><td>git</td><td>直しの履歴を残す。いつ何ができたかを、あとでたどれる</td></tr><tr><td>図を描くプログラム</td><td>ページに書いた印から、概念の箱と線の図を作る</td></tr></tbody></table>
</div>

## 段階によって、このやり方はどう読まれるか

<!--OPEN-->

🚧 工事中です。

## AI がこのページを使うとき

<!--OPEN-->

<a id="ks-ai"></a>このページは、AI に読ませて使うこともできます。<a class="info-i" href="#ks-ai-howto" aria-label="AI に読ませる使い方について"></a>

<details id="ks-ai-howto" data-peek hidden><summary>AI に読ませる使い方</summary>

たとえば、このページの URL や原稿を Claude や ChatGPT に渡して、自分の判断の仕方を文章と疑似コードに書く相手をさせるときです。そのとき AI に守ってほしいことを、本文から抜き出して、次の畳みに並べています。

</details>

<details><summary>AI に守ってほしいこと</summary>

#### いつ使うか

- 自分の判断の仕方を、人や AI が使える形に書きたいとき
- 書いた文章に曖昧な所が残っていないかを、疑似コードに書いて見たいとき

#### 一つに丸めない

- 一事例です。誰にでも当てはまる手順や、勧める方法として読まないでください
- 構想とできそうなことは、まだ試していません。できたこととして書かないでください

#### 何を返すか

- 疑似コードは一か所ずつ書き、文章と合わない所を挙げます。合っているかを決めるのは、本人に委ねます
- 文章に書いていないことを、疑似コードの中で作って足しません

#### 本人の言葉と、AI の説明を分ける

- pjdhiro の名前を添えた引用のカードは、本人の言葉です。ほかの文は、Claude が書いた説明です
- AI のまとめを、本人の言葉として書き戻しません

</details>

## 関連するページ

<!--OPEN-->

<a id="ks-links"></a>同じ作業を、別の所から見たノートです。

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="ai-42days-1.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">AI 協働 42 日の記録：「プロジェクトをデザインする方法」をデザインする</span><span class="reader-linkcard__sub">11 月 7 日からの 42 日を、時期を追って見た記録（工事中）。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/ai-collab/ai-42days-1.html</span></span>
</a>
<a class="reader-linkcard glow-link" href="shelf-ai-collab.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">AI協働のやり方の目次</span><span class="reader-linkcard__sub">プロジェクトデザイン論のサイトを作るプロジェクトで、AI とどう協働してきたかを書いたノートの一覧。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/ai-collab/shelf-ai-collab.html</span></span>
</a>
</div>

## 出典

<!--OPEN-->

このページが引いた、サイトのページと記録です。概念と線の数は、2026 年 12 月 30 日に、repo のページの印から数えました。

- [UML 全体図](../reader/uml-overview.html)
- [Love駆動開発と呼びたいもの β](../reader/love-driven-dev.html)
- [心の現状分析手法（私の場合）](../reader/psyche-asis.html)
- [心の状態遷移とは](../reader/state-loop.html)
- [感情処理とは](../reader/emotional-processing.html)
- [意思決定とは](../reader/decision-making.html)
- [構想とは](../reader/kousou.html)
- [「素朴なテスト駆動開発」のやり方](../reader/naive-tdd.html)
- [AI に OJT](ai-ojt.html)
- [プロジェクトデザイン論の repo（git の記録・ページの正本）](https://github.com/uminomae/project-design-theory)
