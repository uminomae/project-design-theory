# AI 壁打ちで作る：見る所を先に決め、判定を書き残して次へ進む

<!--分類「AI 協働のやり方」のノート（カテゴリ AI 壁打ち・2026-12-28・工事中・noindex）。扱うのは、アダプタ「テスト駆動開発を、素朴なテスト駆動開発につなぐ」の三つ目（人の判断がテストのテスト駆動開発）だけで、LLM との対話的な作業の場合に限る。残る二つの種類と、人どうしのやり方は入れない。三つの手順（決める・見せる・書き残す）のほかに手順を足さない。題は案。例は Claude が作ったもの。このサイトでしていることは、公開しているノート二枚（ai-kabeuchi-self・ai-collab）にあることだけを書く-->

<div class="reader-lead glow-card" id="km-gist"><span class="reader-lead__label">ざっくりいうと</span>
<p>このページは、pjdhiro の見方を Claude がまとめ、どうなれば合っているかを先に書けないものを、LLM と対話しながら作るやり方を紹介しています。</p>
<p>問い：合っているかを先に書けないものを、LLM と、どう確かめながら作ればよいのでしょうか。</p>
<p>今のところの答え：人が見て決めることをテストにし、その判定を書き残して、次の一つを決めます。</p>
<p>骨格：先に書けないとはどういうことかから始め、三つの手順を一つの例で通し、書き残した判定が次のテストになる所を見て、働く条件へ進みます。</p>
</div>

AI 壁打ちを、調べることや、自分を知ることに使うやり方を探していた方には、別のノートがあります。

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="ai-kabeuchi.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">AI 壁打ちを調査に使う — 群盲象を評す：一面ずつの論を重ねて、全体の形を見る</span><span class="reader-linkcard__sub">どの論も一面と見て重ね、外れた所を原典で削り、ずれを書き留める。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/ai-collab/ai-kabeuchi.html</span></span>
</a>
<a class="reader-linkcard glow-link" href="ai-kabeuchi-self.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">AI 壁打ちで自己分析：AI の平凡な読みを、自分を読む見本にする</span><span class="reader-linkcard__sub">自分の判断を AI に先に予想させ、外れた所を書き留める。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/ai-collab/ai-kabeuchi-self.html</span></span>
</a>
</div>

<p class="reader-summary__title">概要</p>

<div class="reader-lead"><span class="reader-lead__label">問い</span>
入口の言葉や図のように、どうなれば合っているかを先に書けないものを、LLM と対話しながら作るとき、どう確かめて進めればよいか。
</div>

<div class="reader-lead"><span class="reader-lead__label">今の答え</span>
<p>三つのことをくり返します。</p>
<ol class="reader-lead__list">
<li><strong>決める：</strong>だれが、何を見て判断するかを、LLM に頼む前に決める。</li>
<li><strong>見せる：</strong>LLM に小さく作らせて見て、「しっくりくる・こない・まだ分からない」のどれかを返す。</li>
<li><strong>書き残す：</strong>問いと判定を、LLM も次に読める所に残す。それを手がかりに次の一つを決めて、2 に戻る。</li>
</ol>
<p>しっくりきたら、そこで止まります。</p>
</div>

<p class="reader-lead"><span class="reader-lead__label">注意</span>pjdhiro の実践をもとにした、一事例です。三つの手順の文と例は Claude が書きました。効き目を測ったものではありません。</p>

## 合っているかを、先に書けないとき

<!--OPEN-->

<a id="km-when"></a>計算をするプログラムなら、「2 と 3 を入れたら 5 が出る」と先に書けます。LLM が作ったものがそのとおりに動くかは、書いたことと比べれば分かります。

引き継ぎの資料に付ける、入口の言葉はどうでしょうか。LLM に頼めば、案は出てきます。けれども、どの言葉なら合っているかを、頼む前に書いておくことができません。合うかどうかは、使う人が見たときに分かります。

このサイトでは、このとき、人の判断をテストと見ます。人の判断で一つずつ確かめて進むやり方を、「素朴なテスト駆動開発」と呼んでいます。テスト駆動開発のほかの種類との違いは、次のページに書いています。

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="../reader/project-tdd.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">テスト駆動開発を、素朴なテスト駆動開発につなぐ（🚧 工事中）</span><span class="reader-linkcard__sub">どうなれば合っているかの答えが、作る前にどこにあるかで、三つに分けて名前を付ける。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/project-tdd.html</span></span>
</a>
</div>

条件を先に書ける所は、書いて LLM に渡し、そのとおりかを比べるほうが早く済みます。この三つの手順を使うのは、書けない所だけです。

## 三つの手順

<!--OPEN-->

<a id="km-steps"></a>手順を進めるのは、LLM と対話して作る人です。見て判断する人と、同じ人でもかまいません。図にすると、次のようになります。

<!--UML:operations AI 壁打ちで作る | 作る人 | このページ | | 案内だけ-->

<!--FIGURE:ai-kabeuchi-make-uml-->

例は、町内の夏祭りの引き継ぎです。資料の入口に置く言葉を、LLM と決めます。Claude が作った例で、実際の出来事の記録ではありません。

### 決める — だれが、何を見て判断するか

<!--UML:on 見る所-->

LLM に頼む前に、見る人と、見る所を決めます。

- **見る人**：来年から祭りを受け持つ人。
- **見る所**：入口の言葉だけを読んで、自分の用のある所を選べるか。

先に決めるのは、案に引かれないようにするためです。このサイトの作業では、体験を聞くときに Claude が候補を一つ先に置くと、本人が一度うなずいてから直すことがありました。「AI 壁打ちで自己分析」のノートに書いています。作るときも、同じことが起きるかもしれません。

### 見せる — 小さく作って、判定を返す

<!--UML:on LLM の案-->

LLM に、一つだけ作ってもらいます。たとえば、こう頼みます。

> 夏祭りの引き継ぎの資料に、入口の言葉を付けます。お金の出入りをまとめた所の言葉を、一つだけ出してください。見るのは、来年から受け持つ人です。

返ってきた「会計」を、見る人が見ます。返す答えは、次の三つのどれかです。

- **しっくりくる**：そこで止まる。
- **しっくりこない**：わけを言えるなら、一言添える。言えなければ、そのまま返す。
- **まだ分からない**：決めずに置いて、別の案と並べて見るか、日を置いて見る。

一度にたくさん作らせると、どこで外れたのかを、あとから探すことになります。

### 書き残す — 問いと判定を残して、次の一つを決める

<!--UML:on 問いと判定-->

判定は、LLM が次に読める所に書き残します。

<div class="tablefit ks-stack">

| 出てきた言葉 | 判定 | わけ | 次に試すこと |
|---|---|---|---|
| 会計 | しっくりこない | 何をする所か分からない | することで言う |
| お金を回す | しっくりくる | — | 止まる |

</div>

「次に試すこと」が、次に LLM へ頼むことになります。わけが言えなかったときは、判定だけを残し、違う向きの案を一つ頼みます。

## 書き残した判定が、次のテストになる

<!--OPEN-->

<a id="km-next"></a>「何をする所か分からない」というわけは、次の言葉を見るときの問いになります。「何をする所か、分かるか」です。初めは人の中にしかなかったものが、一つ書けるようになりました。

書き残したものは、言葉になった程度に応じて、使い道が変わります。

<div class="tablefit ks-stack">

| 残ったもの | 次にできること |
|---|---|
| 判定だけ | 同じ案を、また出さないようにする |
| わけまで | 次の案を見るときの問いにする |
| 条件まで | LLM に先に渡し、人が見る前に比べてもらう |

</div>

条件まで書けた所は、もう人の判断を待たなくてもかまいません。人が見る所は、まだ書けない所だけになります。

このサイトの作業でも、pjdhiro の判断と Claude の判断がずれた所を、わけと一緒に書き留めています。書き留めたものは、Claude が次に書き始める前に読みます。くり返した誤りのうち、機械で見分けられるものは、自動の検査に移しています。

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="ai-collab.html#ac-eval">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">AI協働の進め方：pjdhiro と Claude が、このサイトを書くやり方：判断のずれを、評価セットとして集める</span><span class="reader-linkcard__sub">ずれを書き留め、毎回読む指示に入れ、見分けられるものは検査に移す。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/ai-collab/ai-collab.html#ac-eval</span></span>
</a>
</div>

同じ記録を、人は、なぜそう決めたかを確かめるために読み返します。LLM は、次の案を作るために読みます。立場の違う者が、一つの記録をそれぞれの目的で使うことになります。このサイトでは、ここまで来たものを「テストという境界物が駆動するテスト駆動開発」と呼んでいます。

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="../reader/project-tdd.html#ptd-boundary">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">テスト駆動開発を、素朴なテスト駆動開発につなぐ：書き残して使うものに、名前を付ける</span><span class="reader-linkcard__sub">書き残した問いと判定が、境界物のどこに似ていて、どこが似ていないか。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/project-tdd.html#ptd-boundary</span></span>
</a>
</div>

## この使い方が働く条件

<!--OPEN-->

<a id="km-limits"></a>このサイトでは、次の道具の上で動いています。

<div class="tablefit cols-2">

| 道具 | このやり方での役 |
|---|---|
| Claude Code | LLM と対話しながら作る道具。書き残した文書を、作業の前に読む |
| git・GitHub | 書き残したものの置き場。いつ、何を、なぜ直したかを、あとからたどれる |

</div>

ほかの道具でも、判定を書き残して、次の対話で LLM に読ませることができれば、同じように進められるかもしれません。確かめてはいません。

気をつけることは、二つあります。

- **判定は揺れる**：同じ人でも、日によって答えが変わることがあります。初めて見る人にも見てもらうと、作った本人が気づかない所が見つかることがあります。
- **決めるのは人**：LLM に「しっくりくるか」を代わりに答えさせると、人の判断をテストにしたことになりません。

## 段階によって、このやり方はどう読まれるか

<!--OPEN-->

🚧 工事中です。

## AI がこのページを使うとき

<!--OPEN-->

<a id="km-ai"></a>このページは、AI に読ませて使うこともできます。<a class="info-i" href="#km-ai-howto" aria-label="AI に読ませる使い方について"></a>

<details id="km-ai-howto" data-peek hidden><summary>AI に読ませる使い方</summary>

たとえば、このページの URL や原稿を Claude や ChatGPT に渡して、言葉や図を一緒に作る相手をさせるときです。そのとき AI に守ってほしいことを、本文から抜き出して、次の畳みに並べています。

</details>

<details><summary>AI に守ってほしいこと</summary>

#### いつ使うか

- どうなれば合っているかを先に書けないものを、人と対話しながら作るとき
- 条件を先に書けるものには使わず、条件を書いて比べます

#### 一つに丸めない

- 一事例です。誰にでも当てはまる手順や、勧める方法として読まないでください
- 「まだ分からない」を、「しっくりくる」や「しっくりこない」に寄せないでください

#### 何を返すか

- 案を出す前に、だれが、何を見て判断するのかを尋ねます
- 案は一つずつ返し、判定を待ちます
- 判定とわけを、人の言ったとおりに書き残します。わけが無いときは、作って足しません

#### 本人の言葉と、AI の説明を分ける

- このページの文は、Claude が書いた説明です。pjdhiro の言葉の引用はありません

</details>

## 関連するページ

<!--OPEN-->

<a id="km-links"></a>言葉を見つける手順そのものは、次のページにあります。

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="../reader/project-pattern-facade.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">プロジェクトのデザインパターン：ファサード</span><span class="reader-linkcard__sub">込み入った営みの手前に置く、入口の言葉の見つけ方。夏祭りの例の全体もここにある。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/project-pattern-facade.html</span></span>
</a>
</div>

AI協働のやり方を書いたほかのノートは、案内のページに並べています。

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="shelf-ai-collab.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">AI協働のやり方の案内</span><span class="reader-linkcard__sub">プロジェクトデザイン論のサイトを作るプロジェクトで、AI とどう協働してきたかを書いたノートの一覧。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/ai-collab/shelf-ai-collab.html</span></span>
</a>
</div>
