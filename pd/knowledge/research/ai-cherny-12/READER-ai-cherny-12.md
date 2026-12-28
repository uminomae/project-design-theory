# AI 協働状況のテスト：一人の repo の作業を、Claude Code を作った Boris Cherny の 12 項目に照らす

<!--分類「AI 協働のやり方」のノート（カテゴリ テスト・2026-12-24）。見本は ai-10x-2027。pjdhiro の依頼で Claude が書いた。本人の言葉と見方は入れていない-->

<div class="reader-lead glow-card" id="bc-gist"><span class="reader-lead__label">ざっくりいうと</span>
<p>このページは、pjdhiro の依頼で Claude が、Claude Code を作った Boris Cherny の使い方の 12 項目を、AI と作るこのサイトの repo（ファイルと履歴の置き場）に当てて、確かめた結果を示しています。</p>
<p>問い：作った人の今の使い方のうち、一人と AI の repo が真似して役立つのは、どれでしょうか。</p>
<p>今のところの答え：確かめる手段・定期の見回り・細かく書きすぎない頼み方の三つを取り入れ、クラウドへの全面の移行と承認の自動化は真似しませんでした。</p>
<p>骨格：12 項目を、働かせ方・頼み方・渡すもの・レビューと理解の四つに分けて当て、真似した三つと、その結果をまとめます。</p>
</div>

<p class="reader-summary__title">概要</p>

<div class="reader-lead"><span class="reader-lead__label">問い</span>
Boris Cherny が書いた今の Claude Code の使い方を、一人と AI の repo に一項目ずつ当てると、何がもうあり、何を真似でき、何を真似しないほうがよいか。
</div>

<div class="reader-lead"><span class="reader-lead__label">今の答え</span>
<p>原則の文書や、画面で確かめる手順のように、同じ向きのものがもうある項目が多くありました。足りなかったのは、画面に出ない直し残しを見つける手段、溜まるものを定期に見る仕組み、読む手順の量の見直しでした。この三つを取り入れました。</p>
<p>クラウドで全部を動かすことと、承認まで AI に任せることは、真似しませんでした。手元にしか無い材料があり、出すかどうかを人が決める repo だからです。取り入れた三つが誤りを減らすかは、まだ測っていません。</p>
</div>

<p class="reader-lead"><span class="reader-lead__label">注意</span>一つの repo の一事例です。12 項目を repo に当てた読みと、四つの分け方は、Claude のものです。Cherny は、誰にでも合う一つのやり方は無い、と断っています。</p>

## 1　元の投稿：Boris Cherny の 12 項目

<!--OPEN-->

Boris Cherny は、Anthropic で Claude Code を作った人です。2026 年 12 月 24 日（日本時間）に、今の自分の使い方を、12 項目の続きものの投稿で X に書きました。一年前とは使い方が変わった、という前置きで始まります。

元の投稿：[Boris Cherny の投稿（X）](https://x.com/bcherny/status/2135821781680509089)

<!--UML:results Boris Cherny の 12 項目 | 誰にでも合う一つのやり方は無い、という断りのもとで読む-->

<div class="tablewrap"><table><tr><th>項目</th><th>書いていること</th><th>照らす章</th></tr><tr><td data-label="項目">1　Projects</td><td data-label="書いていること">仕事の 95% を Projects で行う。大きな仕事を渡すと、Claude がサブエージェントに分けて進め、助けが要るときに聞いてくる</td><td data-label="照らす章"><a href="#ch-work">2 章</a></td></tr><tr><td data-label="項目">2　クラウド</td><td data-label="書いていること">ほぼすべてをクラウドで動かす。手元で動かすのは、手元でしかできない作業だけ</td><td data-label="照らす章"><a href="#ch-work">2 章</a></td></tr><tr><td data-label="項目">3　auto mode</td><td data-label="書いていること">命令を許すかどうかの判断を、もう一つの Claude に任せ、確認のたびに止まらないようにする</td><td data-label="照らす章"><a href="#ch-work">2 章</a></td></tr><tr><td data-label="項目">4　確かめる手段</td><td data-label="書いていること">Claude が自分の仕事を、端から端まで確かめられるようにする。手順は skill に書く</td><td data-label="照らす章"><a href="#ch-copy">6 章</a></td></tr><tr><td data-label="項目">5　定期の作業</td><td data-label="書いていること">使われないコードの削除や文書の更新のような保守を、決まった時に Claude に任せる</td><td data-label="照らす章"><a href="#ch-copy">6 章</a></td></tr><tr><td data-label="項目">6　頼み方</td><td data-label="書いていること">手順を細かく指示せず、同僚に頼むように目的を伝える</td><td data-label="照らす章"><a href="#ch-copy">6 章</a></td></tr><tr><td data-label="項目">7　道具と文脈</td><td data-label="書いていること">仕事で使う道具を Claude にもつなぎ、自分と同じ文脈を見られるようにする</td><td data-label="照らす章"><a href="#ch-give">4 章</a></td></tr><tr><td data-label="項目">8　原則の文書</td><td data-label="書いていること">製品・デザイン・安全の原則を、repo の中の文書に書く</td><td data-label="照らす章"><a href="#ch-give">4 章</a></td></tr><tr><td data-label="項目">9　レビューと承認</td><td data-label="書いていること">コードのレビューと、直しの世話と、承認の多くを、Claude が行う</td><td data-label="照らす章"><a href="#ch-review">5 章</a></td></tr><tr><td data-label="項目">10　最適化</td><td data-label="書いていること">検査の時間や読み込みの速さに目標を置き、届くまで Claude にくり返させる</td><td data-label="照らす章"><a href="#ch-review">5 章</a></td></tr><tr><td data-label="項目">11　説明の成果物</td><td data-label="書いていること">コードの全体像をつかむために、動画や、触れるページを Claude に作らせる</td><td data-label="照らす章"><a href="#ch-review">5 章</a></td></tr><tr><td data-label="項目">12　難しすぎること</td><td data-label="書いていること">無理だと思う大きさで頼む。できなければ、一、二か月あとにまた試す</td><td data-label="照らす章"><a href="#ch-ask">3 章</a></td></tr></table></div>

<!--FIGURE:ai-cherny-12-uml-->

この記事は、項目を四つに分けて照らし、真似した三つは 6 章にまとめます。<a class="info-i" href="#bc-material" aria-label="照らす repo について"></a>

<details id="bc-material" data-peek hidden><summary>照らす repo</summary>

材料は、pjdhiro が Claude と作っている、このサイトの公開の repo です。作るものの中心は論の文章と図で、コードは、ページを組み、書いたものを確かめる側にあります。Cherny の書く製品のコードの開発とは、作るものが違います。

</details>

## 2　働かせ方：Projects・クラウド・auto mode

<a id="ch-work"></a>

<!--OPEN-->

Cherny は、以前は多くの端末の画面を行き来して、止まった Claude を動かしていた、と書きます。今は、大きな仕事をいくつかの Projects に渡し、クラウドで長く動かし、命令の許可は auto mode に任せています。

この repo は、作業ごとに写し（worktree）を分け、Claude のセッションを並べて動かしています。この repo の作業の決まりに、Projects を使うものはありません。どの作業を出すかを決めてセッションを行き来するのは pjdhiro で、Cherny が離れたと書く形に近いままです。

全部をクラウドに移すことは、真似しませんでした。原典の PDF と、公開しない語の一覧は、手元だけに置いて git に入れていません。クラウドで動く Claude には届かないので、出典の照合と、公開前の点検の一部ができなくなります。

auto mode は、この記事を書いたセッションでも使っています。そのうえで、取り消せない git の操作や、検査を飛ばす commit は、設定で禁じています。

## 3　頼み方：難しすぎると思うことを頼む

<a id="ch-ask"></a>

<!--OPEN-->

Cherny は、12 番目の項目を、多くの人がいちばん取り違えている所だと書きます。モデルは数か月ごとに賢くなるのに、頼む大きさは使い始めた頃のままだ、という指摘です。

この repo にも、大きく頼んだ作業はあります。「創造の探索」では、30 の分野の論を、一次の文献に当たって確かめる作業を Claude に頼んできました。ただ、前のモデルでできなかったことを記録し、新しいモデルで頼み直した跡は、見つけられませんでした。

手順を細かく指示しない、という 6 番目の項目は、この repo に足りない所でした。<a href="#ch-copy">6 章</a>で見ます。

## 4　渡すもの：道具・文脈・原則の文書

<a id="ch-give"></a>

<!--OPEN-->

Cherny は、Claude が判断を誤ったときは、何の文脈があればもっとよくできたかを問う、と書きます。仕事の道具をつなぎ、製品・デザイン・安全の原則を repo に書いておくのは、そのためです。

原則の文書は、この repo にもうあります。何を作るかは設計仕様に、公開してはいけないものは点検の文書に、判断の見方は見方の台帳に書いています。Claude の判断が pjdhiro とずれた所は、理由と一緒に台帳へ書き足します。

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="ai-collab.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">AI協働の進め方：pjdhiro と Claude が、このサイトを書くやり方</span><span class="reader-linkcard__sub">判断のずれを書き留めて、毎回読む指示に入れる進め方。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/ai-collab/ai-collab.html</span></span>
</a>
</div>

出典：GitHub の[設計仕様](https://github.com/uminomae/project-design-theory/blob/main/docs/DESIGN-INTENT.md)・[公開の点検の文書](https://github.com/uminomae/project-design-theory/blob/main/docs/PUBLISH-CHECK.md)

違うのは量です。Cherny が挙げるのは三種類の原則です。この repo の規約は、2026 年 12 月 15 日の時点で約 76 万字ありました。文脈を足すことは、もうしていて、減らすことのほうが課題でした。

## 5　レビューと理解：読まない差分を、どう分かるか

<a id="ch-review"></a>

<!--OPEN-->

Cherny は、レビューと承認の多くを Claude が行う、と書きます。投稿への返信で、今も差分をすべて自分で読むのかと聞かれ、しばらく読んでいない、と答えています。

では、読まなくなった人は、作ったものをどう分かるのでしょうか。Claude Code のチームの記事は、全体の像を一人で頭に持つ人はおらず、その必要も無いと考えている、と書きます。知りたい部分ができたとき、その部分の説明を Claude に書かせます。11 番目の項目の、動画や触れるページも、そのためのものです。

出典：[How the Claude Code team does code review](https://claude.dev/blog/solving-code-review-at-anthropic/)

この repo は、作ったものに理解が追いつかない差を、理解負債と呼んでいます。論のコアは pjdhiro が自分で書いて理解を返し、周辺は AI に任せて借りたまま進みます。チームの記事のやり方は、要る所の理解を、要るときに返す形に見えます。これは Claude の読みです。

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="ai-comprehension-debt.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">AI と理解負債：どこで借りて、どこで返すかを、全体で見る</span><span class="reader-linkcard__sub">理解負債を、どこで借りてどこで返すかを詳しく書いたノート。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/ai-collab/ai-comprehension-debt.html</span></span>
</a>
</div>

レビューは、この repo でも Claude が行います。読むだけの Claude を並べて repo の全体を見る週のレビューがあり、別の会社の AI（ChatGPT）にも頼みます。全体像を見せるものとしては、サイトの組み立てを図にしたページがあります。動画はありません。

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="../reader/site-uml.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">このサイトを、UML につなぐ</span><span class="reader-linkcard__sub">ページの種類と、論の流れを、図で見せるページ。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/site-uml.html</span></span>
</a>
</div>

承認は、真似しませんでした。新しいページを初めて読者に出すかと、言葉がしっくりくるかは、pjdhiro が決めます。チームの記事も、作るかどうかの判断、危うい所と手本になる組み立てのレビュー、結果への責任などを人に残し、エージェントの承認は人の承認に数えない、と書いています。

最適化は、当たる事例がありません。検査の時間やページの読み込みに、数の目標を置いていないからです。

## 6　真似した三つ

<a id="ch-copy"></a>

<!--OPEN-->

足りないと分かった三つを、投稿を読んだ日に取り入れました。

### 確かめる手段を、画面の外へ広げる

直したページを画面で開いて確かめる手順（skill の verify）は、前からありました。それでも、題を直したのに、ほかのページに前の題が残る、という誤りが続いていました。画面では、直したページしか見ないからです。

そこで、commit の前に、直し残しの候補を知らせる検査を足しました。外した題や章題がほかのページに残っている所と、中身が大きく変わったのに AI 向けの要約が前のままの所を出します。過去の直し残しの記録から五件を選んで当て直すと、拾ったのは二件でした。外した題がほかのページに残っていたものと、中身を大きく変えたのに要約が前のままだったものです。写し元から写した語の残り、英語版への案内の残り、要約の一部だけを直したものは、拾いませんでした。

<details><summary>詳しく — 誤りの数と、検査の試し</summary>

生成や置き換えのあとの確かめ漏れとして記録した誤りは、12 月 1 日からの 15 日では 0 件、12 月 16 日からの約 7 日では 10 件でした。このうち 5 件が、直し残しの形です（上で当て直した五件とは、選び方が違います）。二つの期間は、作業の中身と記録の仕方が違うので、増えたわけまでは言えません。

検査は、12 月 16 日から 24 日までの、読み物に触れた 727 の commit に当てました。知らせが出たのは 71 です。このうち、本当の直し残しがいくつかは数えていません。検査は候補を知らせるだけで、commit を止めません。

</details>

### 溜まるものを、定期に見る

Claude に決まった時に任せていたのは、一つの題材の進み具合を見る作業だけでした。その間に、写し（worktree）が 91、作り直しを待つ wiki のページが 19、溜まっていました。

週に一度、Claude がこの二つを数えて、片付ける候補を知らせる見回りを足しました。Cherny は、コードの削除まで Claude に任せています。この repo の見回りは読むだけで、消すかどうかは pjdhiro が決めます。91 の写しのうち、消しても失うものが無いと見えたのは、5 つだけだったからです。

### 手順を、細かく書きすぎない

Cherny は、古いモデルには一歩ずつ指示が要ったが、今は目的を伝えればよい、と書きます。この repo の公開ページの点検の表は、144 の項目に育ち、小さな直しでも約 2.4 万字の全部を読む形でした。

項目は減らさずに、触ったものごとに分けました。いつも読むのは約 6,000 字で、あとは、直したものに当たる所だけを読みます。

項目そのものを減らすのは、まだしていません。どの項目も、実際に起きた誤りから取ったものです。新しいモデルで同じ誤りが起きなくなったかを数えてから、外すかを決めます。

## 7　照らした結果

<a id="ch-result"></a>

<!--OPEN-->

12 項目に、結果を付けると、次のようになります。

<div class="tablewrap"><table><tr><th>項目</th><th>この repo の今</th><th>結果</th></tr><tr><td data-label="項目">1　Projects</td><td data-label="この repo の今">セッションを並べ、pjdhiro が行き来する</td><td data-label="結果">形が違う</td></tr><tr><td data-label="項目">2　クラウド</td><td data-label="この repo の今">手元で動かす。手元だけの材料がある</td><td data-label="結果">真似しない</td></tr><tr><td data-label="項目">3　auto mode</td><td data-label="この repo の今">この記事のセッションで使う。禁じる操作は設定で止める</td><td data-label="結果">もうある</td></tr><tr><td data-label="項目">4　確かめる手段</td><td data-label="この repo の今">画面の確かめに、直し残しの検査を足した</td><td data-label="結果">真似した</td></tr><tr><td data-label="項目">5　定期の作業</td><td data-label="この repo の今">読むだけの週の見回りを足した</td><td data-label="結果">真似した</td></tr><tr><td data-label="項目">6　頼み方</td><td data-label="この repo の今">点検の表を、当たる所だけ読む形に分けた</td><td data-label="結果">真似した</td></tr><tr><td data-label="項目">7　道具と文脈</td><td data-label="この repo の今">判断の基準と経緯を repo に書き、Claude が読む</td><td data-label="結果">一部だけ</td></tr><tr><td data-label="項目">8　原則の文書</td><td data-label="この repo の今">設計仕様・公開の点検・見方の台帳がある</td><td data-label="結果">もうある</td></tr><tr><td data-label="項目">9　レビューと承認</td><td data-label="この repo の今">レビューは Claude も行い、承認は人が行う</td><td data-label="結果">承認は真似しない</td></tr><tr><td data-label="項目">10　最適化</td><td data-label="この repo の今">数の目標を置いていない</td><td data-label="結果">当たらない</td></tr><tr><td data-label="項目">11　説明の成果物</td><td data-label="この repo の今">図で見せるページがある。動画は無い</td><td data-label="結果">一部だけ</td></tr><tr><td data-label="項目">12　難しすぎること</td><td data-label="この repo の今">大きく頼むことはある。試し直す記録は無い</td><td data-label="結果">一部だけ</td></tr></table></div>

作った人の使い方から、一人の repo がそのまま写せたものは、多くありませんでした。役立ったのは、項目を順に当てて、自分の所に足りないものを見つけることでした。

真似した三つも、Cherny の形のままではありません。検査は知らせるだけにし、見回りは読むだけにし、表は減らさずに分けました。戻せる形で始めて、効き目を見てから次を決めるためです。

まだ分からないことがあります。直し残しが減ったか、読む量を減らして見落としが増えていないか、見回りの知らせが役に立つかは、これから数えます。

## この使い方が働く条件

<!--OPEN-->

真似した三つは、次の道具の上で動いています。

<div class="tablewrap"><table><tr><th>道具</th><th>このやり方での役</th></tr><tr><td data-label="道具">Claude Code</td><td data-label="このやり方での役">毎回読む指示・skill・禁じる操作の設定を持ち、Claude が手元で作業する</td></tr><tr><td data-label="道具">git</td><td data-label="このやり方での役">直す前と後を比べる元。commit の前に、検査を走らせる</td></tr><tr><td data-label="道具">GitHub</td><td data-label="このやり方での役">公開の repo の置き場。検査をもう一度回す</td></tr><tr><td data-label="道具">Claude のデスクトップアプリ</td><td data-label="このやり方での役">週の見回りを、決まった時に始める。アプリが開いているときに動く</td></tr></table></div>

直し残しの検査は、誤りを種類ごとに記録していたので、何を見つければよいかが決まりました。記録の無い所では、まず、くり返している誤りを書き留めることから始めることになります。

## 段階によって、このやり方はどう読まれるか

<!--OPEN-->

<a id="bc-stages"></a>発達の段階ごとに、このやり方がどう読まれそうかと、その読みのまま使える所を並べます。段階の呼び名は、読み物「<a href="../reader/developmental-stages.html#発達の段階は一般にどう分けられているか" data-source-note="stage-names">自我の発達段階とは</a>」の表によります。右の二列は Claude の推測です。どの段階の読みも、そのまま使えます。

<div class="tablefit cols-3">

<!--STAGE-TABLE:method-ai-cherny-12-->

</div>

## AI がこのページを使うとき

<!--OPEN-->

<a id="bc-ai"></a>このページは、AI に読ませて使うこともできます。<a class="info-i" href="#bc-ai-howto" aria-label="AI に読ませる使い方について"></a>

<details id="bc-ai-howto" data-peek hidden><summary>AI に読ませる使い方</summary>

たとえば、このページと元の投稿を Claude や ChatGPT に渡して、自分のプロジェクトに 12 項目を当て、足りないものを探すときです。そのとき AI に守ってほしいことを、次の畳みに並べています。

</details>

<details><summary>AI に守ってほしいこと</summary>

#### いつ使うか

- 人が勧める AI の使い方を、自分のプロジェクトに取り入れるかを決めたいとき
- AI に任せる所と、人の判断を残す所を見直したいとき

#### 一つに丸めない

- 一事例です。12 項目や、ここで真似した三つを、誰にでも当てはまる手順として勧めないでください
- 真似した三つの効き目は、まだ測っていません。効いた例として引かないでください

#### 何を返すか

- 項目ごとに、もうある・真似する・形を変える・真似しない・当たらないを分け、わけを添えて返します
- 返す前に、その人のプロジェクトの実物を開いて確かめます。確かめられない項目は、そう書きます

#### 本人の言葉と、AI の説明を分ける

- このページに、pjdhiro の言葉の引用はありません。文は Claude が書いた説明です
- Cherny の投稿の中身は、Claude の要約です。言葉どおりに引くときは、元の投稿を開いてください

</details>

## 関連するページ

<!--OPEN-->

<a id="bc-links"></a>同じ repo を、別の物差しに照らしたノートです。

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="ai-10x-2027.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">AI 協働状況のテスト：Claude Code と一人の repo を、Gil の 2027 年の見立てに照らす</span><span class="reader-linkcard__sub">投資家の Elad Gil の先の見立てに、節ごとに照らしたノート。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/ai-collab/ai-10x-2027.html</span></span>
</a>
<a class="reader-linkcard glow-link" href="ai-42days-3.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">AI 協働 42 日をデザインフローに照らす：論の主張を跡でテストし、ほかの視点で見直す</span><span class="reader-linkcard__sub">このサイトの論の主張を、42 日の作業の跡に照らしたノート。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/ai-collab/ai-42days-3.html</span></span>
</a>
</div>

AI協働のやり方を書いたほかのノートは、ガイドのページに並べています。

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="shelf-ai-collab.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">AI協働のやり方の案内</span><span class="reader-linkcard__sub">プロジェクトデザイン論のサイトを作るプロジェクトで、AI とどう協働してきたかを書いたノートの一覧。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/ai-collab/shelf-ai-collab.html</span></span>
</a>
</div>

## 出典

<!--OPEN-->

このページが引いた、外の投稿と記事と、サイトのページと記録です。

- [Boris Cherny の投稿（X・2026 年 12 月 24 日・12 項目の続きと、返信）](https://x.com/bcherny/status/2135821781680509089)
- [Addy Osmani・Morgan Westlee Lunt・Qing Wang「How the Claude Code team does code review」（claude.dev・2026 年 10 月 15 日）](https://claude.dev/blog/solving-code-review-at-anthropic/)
- [AI協働の進め方：pjdhiro と Claude が、このサイトを書くやり方](ai-collab.html)
- [AI と理解負債：どこで借りて、どこで返すかを、全体で見る](ai-comprehension-debt.html)
- [このサイトを、UML につなぐ](../reader/site-uml.html)
- [規約の見直しの計画（規約の量と、誤りの数え方）](https://github.com/uminomae/project-design-theory/blob/main/docs/rules-rework/PLAN.md)
- [プロジェクトデザイン論の repo（git の記録・規約・検査）](https://github.com/uminomae/project-design-theory)
