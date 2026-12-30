# AI の活用：二か月やってみたら、できそうなことが見えてきた

<!--分類「AI 協働のやり方」のノート（カテゴリ ログ・2026-12-30・工事中）。本人の言葉は decisions.md の「出すと決めた本人の言葉」の行。二つの部に分ける：やったこと → 見えてきた構想。残りの課題は並べない。できた・できないを採点する形にしない。初めて読者に出すかは pjdhiro が決める-->

<div class="reader-lead glow-card" id="au-gist"><span class="reader-lead__label">ざっくりいうと</span>
<p>このページは、pjdhiro の見方を Claude がまとめ、pjdhiro が AI と二か月やってきたことと、そこから見えてきた構想を紹介しています。</p>
<p>問い：AI と、自分の判断の仕方を書き出していくと、その先で何ができそうでしょうか。</p>
<p>今のところの答え：人も AI も、名前で呼んで使える、判断の部品が作れそうです。</p>
<p>骨格：書くつもりのなかったプログラムの言葉で書き始めた話から、12 月に試した四つのこと、部品として組み立てる構想、その先の使い道へ進みます。</p>
</div>

<p class="reader-summary__title">概要</p>

<div class="reader-lead"><span class="reader-lead__label">問い</span>
AI と二か月、自分の判断の仕方を書き出してみて、何ができたか。そこから、どんな構想が描けるか。
</div>

<div class="reader-lead"><span class="reader-lead__label">今の答え</span>
<p>概念のつながり、デザイン方法の作り方、心の状態の移り変わりが、図や手順の形になりました。頭の中の判断が、少しずつ、部品のように取り出せています。</p>
<p>部品がそろえば、組み合わせて使えそうです。場面を見て次の一手を選ぶ、AI に手伝ってもらう、人に任せる。そういう使い方の構想が見えてきました。</p>
</div>

<p class="reader-lead"><span class="reader-lead__label">注意</span>一つのサイトの一事例です。pjdhiro の名前を添えた引用が本人の言葉で、ほかの文は Claude が書いています。後半は、これからの構想です。リンク先には、工事中のページもあります。</p>

<!--PART:第一部|やったこと-->

## 書こうと思ったわけではなかった

<!--OPEN-->

プログラムの直しを記録することを、コミットと呼びます。GitHub では、コミットした日のマスに緑の色が付き、一年分が並びます。その画面が話題になったころから、この話は始まります。

<strong>pjdhiro の振り返り：</strong>昨年末、エンジニア出身の CEO の git コミットが明るい黄緑になったという画像が、タイムラインでよく見られた。私は 1 年遅れで。<!--出どころ:発言 2026-12-30-->

この二か月より前の pjdhiro には、計算機に書きたいものがありませんでした。先に作ったのは、AI が自分で動く仕組みのほうです。ハーネスは、AI に仕事をさせるための枠組みのことです。

<strong>pjdhiro の振り返り：</strong>友人には、計算機に向かって書きたいものがない、と言った。Claude Code CLI でハーネスだけ組んで、マルチエージェントで自律的に探索した論文が貯まる仕組みだけ作って、2ヶ月運用して止めた。Opus 4.6 では、それ以上無理そうなところまでやって。<!--出どころ:発言 2026-12-30-->

それが、この二か月で変わりました。

<strong>pjdhiro の振り返り：</strong>今、書いてしまっている。書こうと思ったわけではなかったのに。クラスとプロパティとメソッドだけだけど。<!--出どころ:発言 2026-12-30-->

クラス、プロパティ、メソッドは、プログラムを組み立てるときの言葉です。クラスは一つのまとまりを表す箱で、箱が持つ性質をプロパティ、箱ができることをメソッドと呼びます。

この言葉で書いていたのは、人の心のはたらきでした。

## 判断の仕方を、書き出してみた

<!--OPEN-->

書いている場所は、プロジェクトデザイン論のサイトです。pjdhiro が AI の Claude と、2026 年 11 月 7 日から作っています。

<strong>pjdhiro の振り返り：</strong>AI でどこまでできるのか、試してみた。やりたいことは、プロジェクトデザイン論の作成。そのために探索しなければならないし、知識を表出化しなければならなかった。<!--出どころ:発言 2026-12-30-->

表出化は、頭の中にあって言葉になっていなかったことを、言葉や図にすることです。二か月めの 12 月に書き出していたのは、判断の仕方でした。

<strong>pjdhiro の振り返り：</strong>この12月の作業は、私という判断システムを、心の面から記述していたといえます。構想の PoC（概念実証）をしていた、と言えると思います。<!--出どころ:発言 2026-12-30-->

<!--UML:instances 判断の仕方を記述する試み | 問いの並び-->

## 四つの「記述できるか？」

<!--OPEN-->

試していたことは、四つの問いにまとまります。

<strong>pjdhiro の問い：</strong>概念どうしが、UML で記述できるか？<br>デザイン方法のデザインの過程（メタデザインのフロー）が、記述できるか？<br>心の状態の遷移を、記述できるか？<br>それを、論として階層的に記述できるか？<!--出どころ:発言 2026-12-30-->

<!--FIGURE:ai-use-2months-uml-->

### 概念のつながりが、一枚の図になった

UML は、ソフトウェアの組み立てを箱と線で描く書き方です。12 月 30 日の時点で、146 の概念が、400 本ほどの線でつながっています。

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="../reader/uml-overview.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">UML 全体図</span><span class="reader-linkcard__sub">概念の箱と線を、一枚に並べた図。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/uml-overview.html</span></span>
</a>
</div>

### デザイン方法の作り方が、手順になった

進め方そのものを、どう作るか。コントラストを強める、指し示す、つなぐ、名付ける、くり返す、持ち上げる、の六つの手順に書きました。

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="ai-ojt.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">AI に OJT：一筆書きから、ファサードパターンのやり方を表出化した七週間のケーススタディ</span><span class="reader-linkcard__sub">六つの手順の前に「分かる」を置き、七週間の作業をたどったノート。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/ai-collab/ai-ojt.html</span></span>
</a>
<a class="reader-linkcard glow-link" href="../reader/project-pattern-facade.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">プロジェクトのデザインパターン：ファサード</span><span class="reader-linkcard__sub">六つの手順と、夏祭りの引き継ぎの例。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/project-pattern-facade.html</span></span>
</a>
</div>

### 心の状態の移り変わりが、図になった

心の状態を、どの恐れが、どのくらいの囚われの強さで出ているかで見分けます。『走れメロス』と『葬送のフリーレン』に当てると、物語の中の心の動きを、図でたどれました。

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="../reader/state-loop.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">心の状態遷移とは</span><span class="reader-linkcard__sub">心の状態の見分け方と、移り変わりの定義。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/state-loop.html</span></span>
</a>
<a class="reader-linkcard glow-link" href="../reader/project-pattern-state.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">プロジェクトのデザインパターン：ステート</span><span class="reader-linkcard__sub">『走れメロス』と『葬送のフリーレン』を、状態の図でたどった例。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/project-pattern-state.html</span></span>
</a>
</div>

### 論の階層が、見えてきた

目次からページへ、論の部から章へ、大きな概念から小さな概念へ。上から下へたどれる道が、できはじめています。

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="../reader/love-driven-dev.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">Love駆動開発と呼びたいもの β</span><span class="reader-linkcard__sub">章ごとの短い答えから、それぞれのページへ進める入口。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/love-driven-dev.html</span></span>
</a>
</div>

<!--UML:until 見渡せた-->

<!--PART:第二部|見えてきた構想-->

## この先の道のりが、見渡せた

<!--OPEN-->

四つを試したところで、pjdhiro には、この先が見えてきました。

<strong>pjdhiro の見方：</strong>描きたいものは、遠くにあります。それに届きそうだと思っています。ここまでできたことを整理し、このまま適切に実装していけば。その計画が引ける程度に、見渡せたのだと思います。<!--出どころ:発言 2026-12-30-->

すぐ手前にある目標は、二つです。

<strong>pjdhiro の問い：</strong>LDD（Love駆動開発）について、クラスとメソッドで全てを接続できるのではないか？<br>心の分析手法について、システムのように疑似コードで記述できるのではないか？<!--出どころ:発言 2026-12-30-->

Love駆動開発は、このサイトの中心にある論です。疑似コードは、処理の流れを、プログラムに似せて短く書いたものです。

## 文章を部品にして、組み立てる

<!--OPEN-->

二つの目標を合わせると、サイトの文章の役割が変わります。概念ややり方を解説した一つ一つのページが、組み立てに使う部品になります。

<strong>pjdhiro の構想：</strong>文章は、クラス、プロパティ、メソッドの解説書のようなもの。それを用いて、疑似コードで記述する。<!--出どころ:発言 2026-12-30-->

たとえば Love駆動開発のうち、心に関わる所は、次のように書けそうです。Claude が組んでみた形です。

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

流れは、この数行に収まります。くわしく知りたくなったら、名前の先の解説書を開きます。どの名前にも、もうページがあります。

<div class="tablefit ks-stack">
<table><thead><tr><th>疑似コードの名前</th><th>解説書になるページ</th></tr></thead><tbody><tr><td>心の現状分析手法()</td><td><a href="../reader/psyche-asis.html">心の現状分析手法（私の場合）</a></td></tr><tr><td>心の状態()</td><td><a href="../reader/state-loop.html">心の状態遷移とは</a></td></tr><tr><td>感情処理()</td><td><a href="../reader/emotional-processing.html">感情処理とは</a></td></tr><tr><td>意思決定()</td><td><a href="../reader/decision-making.html">意思決定とは</a></td></tr><tr><td>構想()</td><td><a href="../reader/kousou.html">構想とは</a></td></tr></tbody></table>
</div>

疑似コードに書くと、文章も育ちます。

<strong>pjdhiro の見方：</strong>文章に曖昧さが残っていないかのテストです。疑似コードに実装するという意味。素朴なテスト駆動開発的な意味で。<!--出どころ:発言 2026-12-30-->

文章は、曖昧な所があっても、なんとなく読めてしまいます。疑似コードには、何を受け取り、何を渡すのかを書きます。そこで手が止まった所が、解説書を書き足す所です。

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="../reader/naive-tdd.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">「素朴なテスト駆動開発」のやり方</span><span class="reader-linkcard__sub">一つ決める、見て確かめる、分かったことで次を決める、の三つの手順。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/naive-tdd.html</span></span>
</a>
</div>

## 部品がそろうと、できそうなこと

<!--OPEN-->

解説書と疑似コードがそろうと、判断の仕方を、人に渡せるようになりそうです。手前から遠くへ、五つ並べます。

- **場面を見て、次の一手を選ぶ**：会議がこじれたときに、流れをたどりながら、何が起きているかを見て、どう動くかを選ぶ
- **AI に、同じ見方で手伝ってもらう**：「心の現状分析手法で見て」と頼むと、AI が解説書を開き、その手順で場面を読む
- **自分の流れに組み替える**：読者が部品を選び、自分のプロジェクトに合わせて並べ替える。急ぐ場面なら、意思決定を先に置き、感情処理をあとに回す
- **人や AI に、デザインを任せる**：新しく入った人や別の AI に、流れの一枚と解説書を渡して始めてもらう。人が決める所も、流れの中に書いておく
- **チームや組織の動きも書く**：一人の心から始めた書き方を広げ、会議の場がいまどんな状態かを、みんなが同じ言葉で話す

一人の頭の中にあった判断が、ほかの人や AI にも、名前で呼んで使えるものになる。二か月やってみて、そういう構想が見えてきました。

## この使い方が働く条件

<!--OPEN-->

使った道具と、その役は、次のとおりです。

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
- 第二部は、これからの構想です。できたこととして書かないでください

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
<span class="reader-linkcard__body"><span class="reader-linkcard__title">AI 協働 42 日の記録：「プロジェクトをデザインする方法」をデザインする</span><span class="reader-linkcard__sub">11 月 7 日からの 42 日を、時期を追って見た記録。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/ai-collab/ai-42days-1.html</span></span>
</a>
<a class="reader-linkcard glow-link" href="shelf-ai-collab.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">AI協働のやり方の目次</span><span class="reader-linkcard__sub">プロジェクトデザイン論のサイトを作るプロジェクトで、AI とどう協働してきたかを書いたノートの一覧。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/ai-collab/shelf-ai-collab.html</span></span>
</a>
</div>

## 出典

<!--OPEN-->

このページが引いた、サイトのページと記録です。概念と線の数は、2026 年 12 月 30 日に、repo のページの印から数えました（概念どうしの線は 411 本）。

- [UML 全体図](../reader/uml-overview.html)
- [Love駆動開発と呼びたいもの β](../reader/love-driven-dev.html)
- [心の現状分析手法（私の場合）](../reader/psyche-asis.html)
- [心の状態遷移とは](../reader/state-loop.html)
- [プロジェクトのデザインパターン：ステート](../reader/project-pattern-state.html)
- [プロジェクトのデザインパターン：ファサード](../reader/project-pattern-facade.html)
- [感情処理とは](../reader/emotional-processing.html)
- [意思決定とは](../reader/decision-making.html)
- [構想とは](../reader/kousou.html)
- [「素朴なテスト駆動開発」のやり方](../reader/naive-tdd.html)
- [AI に OJT](ai-ojt.html)
- [プロジェクトデザイン論の repo（git の記録・ページの正本）](https://github.com/uminomae/project-design-theory)
