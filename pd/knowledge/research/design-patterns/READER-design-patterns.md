# デザインパターンとは

<div class="reader-lead glow-card" id="dp-gist"><span class="reader-lead__label">ざっくりいうと</span>
<p>このページは、pjdhiro の問いに Claude が当時の論文や講演を調べて答え、デザインパターンという概念と、その来歴を解説しています。</p>
<p>問い：デザインパターンとは、何に名前を付けたものなのでしょうか。</p>
<p>今のところの答え：くり返し出会う設計の問題と、その解き方の組に、名前を付けたものです。</p>
<p>骨格：一旦の定義を置き、言われ方と来歴、切り出されたわけを見て、中身と分け方、取り違えやすいもの、このサイトでの使われ方へ進みます。</p>
</div>

このサイトのどこで使われているかは、次のページにあります。

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="site-design-patterns.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">このサイトを、デザインパターンにつなぐ</span><span class="reader-linkcard__sub">コンテンツの整理・プログラム・論とやり方の三つの視点で、23 のパターンを当てた結果</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/site-design-patterns.html</span></span>
</a>
</div>

<p class="reader-summary__title">概要</p>

<p class="reader-lead"><span class="reader-lead__label">問い</span>デザインパターンとは、何に名前を付けたものなのでしょうか。</p>

<div class="reader-lead"><span class="reader-lead__label">今の答え</span>
<p>設計をしていると、よく似た問題に何度も出会います。うまくいった解き方を、どんな場面で使えて、使うと何が起きるかと一緒に書き、短い名前を付けたものが、デザインパターンです。</p>
<p>名前があると、長い説明をしなくても、設計の考えを人に伝えられます。この考えは、建物や町の設計で始まり、1987 年にソフトウェアで試され、1994 年の四人の本で広まりました。</p>
</div>

<!--UML:class デザインパターン-->
<!--UML:caller プロジェクトデザイン-->
<!--UML:caller サイト-->
<!--UML:wip プロパティ | 確認待ち-->
<!--UML:wip メソッド | 確認待ち-->
<!--UML:attr 中身 | 場面・問題・解き方・結果-->
<!--UML:attr 渡し方 | 短い名前を付ける-->
<!--UML:attr 種類 | 情報処理のデザインパターン（情報処理を対象にしたもの）-->
<!--UML:op 当てはめる | くり返し出てくる場面に、名前の付いた形（ファサード・アダプター・ステート）を当てる-->
<!--UML:assoc ファサード | 全体を、一つの面から使えるようにする | デザインパターン.当てはめる()-->
<!--UML:assoc アダプター | 素直につながらない二つの、あいだに置く | デザインパターン.当てはめる()-->
<!--UML:assoc ステート | 状態ごとに、応じ方を分けて書く | デザインパターン.当てはめる()-->
<!--FIGURE:design-patterns-definition-->

<details><summary>要点 — 定義・このページの視点・効く条件</summary>

<div class="tablefit cols-2">

| 項目 | 中身 |
|---|---|
| このページの定義 | くり返し出会う設計の問題と、その解き方の組に、名前を付けて、人に渡せる形にしたもの |
| このページの視点 | 解き方のうまさより、経験を名前で渡せるようにしたことに目を向ける |
| 効く条件 | 同じ問題に何度も出会い、うまくいった解き方が、もうあるとき |

</div>

</details>

## デザインパターンを、一旦どう定義するか

<!--CP:definition-->
<!--OPEN-->

このサイトでは、デザインパターンを、くり返し出会う設計の問題と、その解き方の組に、名前を付けて、人に渡せる形にしたものと一旦定義します。

1993 年の論文で、ガンマたち四人は、<a href="https://web.archive.org/web/2015/http://www.cs.duke.edu/courses/fall00/cps108/readings/patterns-orig.pdf">パターンの大切な部分を三つ</a>挙げました（2〜3 頁）。物の組み合わせ方を抽象的に書いたもの、それが解く設計の問題、使ったときの結果です。名前は、設計の言葉の一部になるので、良い名前が欠かせないと書いています（4 頁）。

このサイトにある例で見ると、次のようになります。

<div><div class="tablefit ks-stack"><table><thead><tr><th>部分</th><th>例：<a href="site-design-patterns.html#proxy押したときに初めて取りに行く">Proxy</a></th></tr></thead><tbody><tr><td>場面</td><td><a href="mind-state-words.html#言葉ごとの受け取られ方">心の状態で誤解される言葉の目次</a>のように、ほかのページの一節を見せるリンクが、たくさんある</td></tr><tr><td>問題</td><td>全部を先に読み込むと、ページが重くなる</td></tr><tr><td>解き方</td><td>代わりのものを置き、押されたときに<a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/pd/src/reader-peek.js#L272-L281">取りに行く</a></td></tr><tr><td>結果</td><td>最初は軽い。押したあとに、読み込みを待つ</td></tr></tbody></table></div></div>

## デザインパターンは、どう言われてきたか

<!--CP:sayings-->
<!--OPEN-->

<div><div class="tablefit ks-stack cases even"><table><thead><tr><th>誰が（確かめ先）</th><th>どう言ったか</th><th>挙げた例</th></tr></thead><tbody><tr><td>ベックとカニンガム（<a href="https://c2.com/doc/oopsla87.html">1987 年の報告</a>）</td><td>設計する人が、正しい問いを、ちょうどよい時に立てられるように導くもの。使う人が、自分で設計できるようにする</td><td>「仕事ごとに一つの窓」「短いメニュー」など、画面を設計する五つ</td></tr><tr><td>ガンマたち四人（<a href="https://web.archive.org/web/2015/http://www.cs.duke.edu/courses/fall00/cps108/readings/patterns-orig.pdf">1993 年の論文</a> 1〜2 頁）</td><td>設計の経験を書き表す仕組み。共通の言葉になり、より大きな設計を組み立てる部品にもなる</td><td>中身と見せ方を分ける MVC という作り。見せ方を、中身と別に選べる</td></tr><tr><td>ノーヴィグ（<a href="https://norvig.com/design-patterns/design-patterns.pdf">1996 年の講演</a> 9〜10 枚目）</td><td>23 のうち 16 は、Lisp や Dylan ではもっと簡単になるか、見えなくなる。どの言語で書くかに左右される</td><td>関数を値として扱える言語での、<a href="site-design-patterns.html#ハーネスai-と作業するときの決まりと道具">Command</a>・<a href="site-design-patterns.html#strategy同じサイトを読む見方をいくつか用意する">Strategy</a>・<a href="site-design-patterns.html#背景の絵骨格は共通で部品を差し替える">Template Method</a>・<a href="site-design-patterns.html#ページの印visitor-で読み方を足していく">Visitor</a></td></tr><tr><td>アレグザンダー（<a href="https://www.patternlanguage.com/archive/ieee.html">1996 年の講演</a>）</td><td>考えを伝え合う道具としては役に立っている。まとまった全体を生む力は、ソフトウェアのパターンでは、まだあまり見ていない</td><td>自分たちのパターンで建てた建物。日当たりや入口は良くなったが、目指した所には届かなかった</td></tr><tr><td>ガンマ（<a href="https://www.artima.com/articles/how-to-use-design-patterns">2005 年の記事</a>）</td><td>はじめから設計に投げ込まない。困ってから、設計を直しながら入れる</td><td>一つのプログラムに 23 を全部使おうとして、20 しか使えなかったという人の話</td></tr></tbody></table></div></div>

同じ言葉でも、見ている所が違います。人に渡すこと、経験を書き残すこと、言語の足りない所、全体のまとまり、使う時機のどれも、デザインパターンの一面です。

## デザインパターンという語は、どこから来たか

<!--CP:origin-->
<!--OPEN-->

建築で生まれた「パターン・ランゲージ」が、ソフトウェアに移りました。

<div><div class="tablefit ks-stack years"><table><thead><tr><th>年（確かめ先）</th><th>できごと</th></tr></thead><tbody><tr><td>1977（<a href="https://www.patternlanguage.com/labyrinth/apl-tour1.html">著者側のサイトの紹介</a>）</td><td>建築家のアレグザンダーたちが『A Pattern Language』を出す。町・建物・施工の 253 のパターンを並べ、住む人が自分で設計できるようにする</td></tr><tr><td>1987（<a href="https://c2.com/doc/oopsla87.html">報告</a>）</td><td>ベックとカニンガムが、画面を設計する五つのパターンを、業務の専門家に渡す。一日の練習で、筋の通った画面の仕様を書けた</td></tr><tr><td>1990（<a href="https://c2.com/ppr/wiki/WikiPagesAboutWhatArePatterns/HistoryOfPatterns.html">当事者たちの記録</a>）</td><td>オタワの学会で、アンダーソンが「設計の手引き書へ向けて」という集まりを開く。ガンマとヘルムが初めて会う</td></tr><tr><td>1991（<a href="https://c2.com/ppr/wiki/WikiPagesAboutWhatArePatterns/HistoryOfPatterns.html">当事者たちの記録</a>）</td><td>ガンマとヘルムが、夏にパターンの一覧を書き始める。同じ年の学会の集まりに、のちの四人がそろう</td></tr><tr><td>1992（<a href="https://web.archive.org/web/2015/http://www.cs.duke.edu/courses/fall00/cps108/readings/patterns-orig.pdf">1993 年の論文</a> 2 頁と参考文献 11）</td><td>ガンマの博士論文が本になる。ET++ というアプリケーションの枠組みから取り出した設計のパターンが、四人の仕事の出発点になる</td></tr><tr><td>1993（<a href="https://web.archive.org/web/2015/http://www.cs.duke.edu/courses/fall00/cps108/readings/patterns-orig.pdf">論文</a> 3 頁の表 1 と 13 頁の一覧）</td><td>四人が最初の論文を出す。このときに、もう 23 のパターンが並んでいる</td></tr><tr><td>1994（<a href="https://c2.com/ppr/wiki/WikiPagesAboutWhatArePatterns/HistoryOfPatterns.html">当事者たちの記録</a>）</td><td>8 月に、パターンを持ち寄る最初の会議 PLoP。10 月の学会に、四人の本『Design Patterns』が間に合う</td></tr><tr><td>2009（<a href="https://www.informit.com/articles/article.aspx?p=1404056">三人への聞き取り</a>）</td><td>著者のうち三人が本を振り返る。<a href="site-design-patterns.html#interpreter一行の印を読み解いて図にする">Interpreter</a> と <a href="site-design-patterns.html#一部だけ重なる-2">Flyweight</a> を別の組に移し、Null Object などを足す案を話す。ガンマは、<a href="site-design-patterns.html#singleton窓を一つだけ作りみんなで使う">Singleton</a> を外したいと話す</td></tr></tbody></table></div></div>
<!--UML:attr 出どころ | 建築のパターン・ランゲージ-->

1993 年の論文には、いまと違う名前が四つあります。Glue・Wrapper・Solitaire・Walker です。説明を比べると、それぞれ Facade・Decorator・Singleton・Visitor に当たるようです。名前も、使いながら選び直されてきたのかもしれません。

四人は Gang of Four と呼ばれ、GoF はその略です。

## なぜ、デザインパターンという語が切り出されたのか

<!--CP:why-cut-out-->
<!--OPEN-->

設計の決まった書き方や手順は、それまでにもありました。足りなかったのは、経験を渡す形です。

四人は、設計のうまい人は、記号や手順の決まりだけでなく、たくさんの経験に頼っていると見ていました（<a href="https://web.archive.org/web/2015/http://www.cs.duke.edu/courses/fall00/cps108/readings/patterns-orig.pdf">1993 年の論文</a> 1 頁）。その経験に名前が無いと、次の人は、同じ解き方をはじめから見つけ直すことになります。

ローシャとカニンガムは、それまで気づかれないまま世代から世代へ伝わっていた知識を、書いたパターンに置き換えようとしました（<a href="https://c2.com/doc/oopsla88.html">1988 年の報告</a>）。

論文と報告が見ていた困りごとは、うまくいった設計が、作った人の中に留まってしまうことだったのかもしれません。

## デザインパターンの陰に隠れる細かな事柄

<!--CP:shadow-details-->
<!--OPEN-->

### 23 のパターンの、三つの組

<div><div class="tablefit ks-stack cases even"><table><thead><tr><th>組（何を助けるか）</th><th>パターン</th><th>このサイトの例</th></tr></thead><tbody><tr><td><b>作る</b>（Creational）<br>物をどう作るか</td><td><a href="site-design-patterns.html#背景の絵骨格は共通で部品を差し替える">Abstract Factory</a>・<a href="site-design-patterns.html#builder同じ手順で違うページを組み立てる">Builder</a>・<a href="site-design-patterns.html#背景の絵骨格は共通で部品を差し替える">Factory Method</a>・<a href="site-design-patterns.html#prototype元の一節を写して手を加える">Prototype</a>・<a href="site-design-patterns.html#singleton窓を一つだけ作りみんなで使う">Singleton</a></td><td>Builder：同じ手順で、<a href="debt.html">負債とは</a>と<a href="euler-formula.html">オイラーの式とは</a>を組み立てる</td></tr><tr><td><b>組み立てる</b>（Structural）<br>物をどう組み合わせるか</td><td><a href="site-design-patterns.html#adapter一般の概念や外の論をこのサイトで扱えるようにつなぐ">Adapter</a>・<a href="site-design-patterns.html#背景の絵骨格は共通で部品を差し替える">Bridge</a>・<a href="site-design-patterns.html#composite目次も一枚のページ">Composite</a>・<a href="site-design-patterns.html#decorator出来たページに一つずつ重ねる">Decorator</a>・<a href="site-design-patterns.html#facadeたくさんのページに一つの入口を付ける">Facade</a>・<a href="site-design-patterns.html#一部だけ重なる-2">Flyweight</a>・<a href="site-design-patterns.html#proxy押したときに初めて取りに行く">Proxy</a></td><td>Adapter：<a href="mintzberg-schools.html">ミンツバーグの学派</a>のページで、外の論をこのサイトの見方につなぐ</td></tr><tr><td><b>振る舞う</b>（Behavioral）<br>物がどう働きかけ合い、受け持ちを分けるか</td><td><a href="site-design-patterns.html#chain-of-responsibility押されたリンクを受け持てる係に渡す">Chain of Responsibility</a>・<a href="site-design-patterns.html#ハーネスai-と作業するときの決まりと道具">Command</a>・<a href="site-design-patterns.html#interpreter一行の印を読み解いて図にする">Interpreter</a>・<a href="site-design-patterns.html#iterator棚に戻らずに次へ進む">Iterator</a>・<a href="site-design-patterns.html#mediator窓の開け閉めを一つの係に集める">Mediator</a>・<a href="site-design-patterns.html#memento前に開いていた窓へ戻る">Memento</a>・<a href="site-design-patterns.html#observer言語が変わったことをみんなに知らせる">Observer</a>・<a href="site-design-patterns.html#一部だけ重なる-2">State</a>・<a href="site-design-patterns.html#strategy同じサイトを読む見方をいくつか用意する">Strategy</a>・<a href="site-design-patterns.html#背景の絵骨格は共通で部品を差し替える">Template Method</a>・<a href="site-design-patterns.html#ページの印visitor-で読み方を足していく">Visitor</a></td><td>Iterator：<a href="abilities.html#能力を見る">能力の目次</a>の下などにある、「前へ・次へ」</td></tr></tbody></table></div></div>
<!--UML:genset 何を助けるか | 作る・組み立てる・振る舞う-->

一つずつのねらいは、「[このサイトを、デザインパターンにつなぐ](site-design-patterns.html)」の一覧にあります。

### 取り違えやすいもの

<div><div class="tablefit ks-stack years"><table><thead><tr><th>似たもの（例）</th><th>デザインパターンとの違い</th></tr></thead><tbody><tr><td>フレームワーク（ガンマがパターンを取り出した ET++）</td><td>プログラムとして書いてあり、そのまま動く土台になる。パターンは考え方で、使うたびに自分で書く</td></tr><tr><td>イディオム（コプリエンが本に集めた、C++ の書き方）</td><td>ある一つの言語での、具体的な書き方。パターンは、ふつう言語に左右されない</td></tr><tr><td>パターン・ランゲージ（アレグザンダーたちの<a href="https://www.patternlanguage.com/labyrinth/apl-tour1.html">町と建物の 253 のパターン</a>）</td><td>たくさんのパターンがつながり、設計の始めから終わりまでを導く。四人は、自分たちのパターンはまだそこまでのまとまりではない、と書いている</td></tr></tbody></table></div></div>
<!--UML:distinct フレームワーク | 動く土台でなく、使うたびに書く考え方-->
<!--UML:distinct イディオム | 一つの言語の書き方に限らない-->
<!--UML:distinct パターン・ランゲージ | 設計の全部の段を導くまとまりではない-->

三つとも、<a href="https://web.archive.org/web/2015/http://www.cs.duke.edu/courses/fall00/cps108/readings/patterns-orig.pdf">1993 年の論文</a>の 5 章「Related Work」（9〜10 頁）によります。

デザインルールやデザイン理論など、名前の似た言葉との違いは、「<!--DW:pattern|似た言葉の使い分け-->」にあります。

### 言っていないこと

- 多く使うほど良い設計になる、とは言っていません。ガンマは、23 を全部使おうとすることを、よくない使い方として挙げています（<a href="https://www.artima.com/articles/how-to-use-design-patterns">2005 年の記事</a>）。
- 新しい発明だ、とも言っていません。四人が一覧に入れたのは、実際に使われて、うまくいったものだけです（<a href="https://web.archive.org/web/2015/http://www.cs.duke.edu/courses/fall00/cps108/readings/patterns-orig.pdf">1993 年の論文</a> 2 頁）。
<!--UML:constraint 多く使うほど良い設計になる、と読まない-->

## 創造の5段階にあてはめると

<!--CP:five-stages-->
<!--OPEN-->

当てはめは、保留にしています。デザインパターンを、創造の五つの段（場・波・縁・渦・束）の一つの過程として見られるかは、まだ判断がついていません。

手がかりになりそうな記述は、三つあります。

- **困ってから、効く：** ガンマは、直した所の影響があちこちに広がる、といった設計の痛みを感じて初めて、パターンのありがたみが分かるのだろうと話しています（<a href="https://www.artima.com/articles/how-to-use-design-patterns">2005 年の記事</a>）。
- **別々の所で、同じ形が見つかる：** 四人の一覧にあるパターンの多くは、少なくとも二度使われています。別々に見つけられたか、いろいろな分野で使われてきたものです（<a href="https://web.archive.org/web/2015/http://www.cs.duke.edu/courses/fall00/cps108/readings/patterns-orig.pdf">1993 年の論文</a> 2 頁）。
- **集めても、まとまるとは限らない：** アレグザンダーは、作ったパターン・ランゲージの多くは、良い考えの集まりではあっても、まとまった設計を生まなかったと話しています（<a href="https://www.patternlanguage.com/archive/ieee.html">1996 年の講演</a>）。

## このサイトの中で、デザインパターンはどう使われているか

<!--CP:in-this-site-->
<!--OPEN-->

このサイトでは、デザインパターンの話が三つ重なっています。

- **コンテンツの整理：** ナレッジマネジメントの話です。書き手が、ページの役割を決めるために使います。目次は Facade、一般の概念や外の論をつなぐページは Adapter です。
- **プログラム：** コーディングの話です。書き手が、ページを組み立て、画面を動かします。小窓は Proxy と同じ形です。
- **論とやり方：** 読者が、このサイトをデザインパターンの本のように引く話です。くり返し出てくるものに付いた、「[負債の形](shape-of-debt.html)」などの名前を読みます。

三つの見分け方と実物は、「[混ざりやすい、三つの視点](site-design-patterns.html#sdp-views)」にあります。

工事中の「[情報処理のデザインパターン](information-processing-patterns.html)」は、人やプロジェクトの情報処理に何度も現れる型を探すページです。23 のパターンの説明ではありません。
<!--UML:assoc 情報処理のデザインパターン | 同じ見方で、情報処理の側の型を探す | デザインパターン.種類-->

## やり方

<!--OPEN-->

- **当てはめる**：くり返し出てくる場面に、名前の付いた形を当てる。

プロジェクトに当てるやり方は、形ごとに「[ファサード](project-pattern-facade.html)」「[アダプター](project-pattern-adapter.html)」「[ステート](project-pattern-state.html)」にあります。

## 発達の段階によって、どう受け取られうるか

<!--CP:stage-reception-->
<!--OPEN-->

同じ「デザインパターン」の語も、受け取る人の発達の段階によって、違うものに聞こえるのかもしれません。ここでは、23 のパターンの一覧を人から勧められたときに、それが何として受け取られそうかを見ます。

ここからは、このページの推測です。根拠にした、発達の研究者クック＝グロイターの記述と、行ごとに並べます。段階ごとの特徴の全体は「<a href="stage-descriptions.html#stage-features" data-peek-remote>段階の特徴</a>」にあります。

<div id="dp-stages-table" data-peek-title="「デザインパターン」の受け取られ方">

<!--WORD-TABLE:design-patterns-->

</div>

パターンは、設計の考えを伝え合うための共通の言葉として作られました。同じ名前を使っていても、守る決まりとして聞く人と、選ぶ道具として聞く人がいれば、話はすれ違うのかもしれません。

出典：[Cook-Greuter (2013)](https://web.archive.org/web/20140928135208/http://www.cook-greuter.com/Cook-Greuter%209%20levels%20paper%20new%201.1%2714%2097p%5B1%5D.pdf) "Nine Levels of Increasing Embrace in Ego Development: A Full-Spectrum Theory of Vertical Growth and Meaning Making"（著者が公開した刊行前の稿）。頁はこの稿の刷りの頁。日本語は Claude の訳。

## 保持論点

<!--CP:open-questions-->
<!--OPEN-->

- パターンを集めていくと、まとまった全体になるのでしょうか。

<details><summary>詳しく — この問いの出どころ</summary>

アレグザンダーは、自分たちのパターンで建てられた建物にも、部分は良くなったが、目指した所には届かなかったと話しています（<a href="https://www.patternlanguage.com/archive/ieee.html">1996 年の講演</a>）。

</details>

## このページの作り方

<!--CP:how-made-->

四人の 1993 年の論文は、デューク大学の授業のページに置かれていた写しを、Wayback の記録で読みました。頁は、その写しの頁です。23 のねらいと組は、論文の表と一覧、カーネギーメロン大学の授業資料で確かめました。1990 年から 1994 年のできごとは、当事者たちが後から書いた記録によります。段階ごとの受け取られ方は Claude の推測で、人に聞いて確かめたものではありません。文責は Claude です。

## 出典

<!--CP:sources-->

- Beck, K. & Cunningham, W. (1987). [Using Pattern Languages for Object-Oriented Programs](https://c2.com/doc/oopsla87.html). Technical Report CR-87-43.
- Rochat, R. & Cunningham, W. (1988). [The Vision of the Pattern Language of Programs](https://c2.com/doc/oopsla88.html).
- Gamma, E., Helm, R., Johnson, R. & Vlissides, J. (1993). [Design Patterns: Abstraction and Reuse of Object-Oriented Design](https://doi.org/10.1007/3-540-47910-4_21). ECOOP ’93, LNCS 707, 406–431.（[大学の授業のページの写し](https://web.archive.org/web/2015/http://www.cs.duke.edu/courses/fall00/cps108/readings/patterns-orig.pdf)）
- Alexander, C. (1996). [The Origins of Pattern Theory](https://www.patternlanguage.com/archive/ieee.html). OOPSLA ’96 の講演の記録。
- Norvig, P. (1996). [Design Patterns in Dynamic Programming](https://norvig.com/design-patterns/design-patterns.pdf). 講演の資料。
- Venners, B. (2005). [How to Use Design Patterns: A Conversation with Erich Gamma, Part I](https://www.artima.com/articles/how-to-use-design-patterns).
- O’Brien, L. (2009). [Design Patterns 15 Years Later](https://www.informit.com/articles/article.aspx?p=1404056).
- [History Of Patterns](https://c2.com/ppr/wiki/WikiPagesAboutWhatArePatterns/HistoryOfPatterns.html). Portland Pattern Repository（当事者たちが書いた wiki のページ）。
- [An Introduction to A Pattern Language, the Book](https://www.patternlanguage.com/labyrinth/apl-tour1.html). PatternLanguage.com。
- Cook-Greuter, S. R. (2013). [Nine Levels of Increasing Embrace in Ego Development](https://web.archive.org/web/20140928135208/http://www.cook-greuter.com/Cook-Greuter%209%20levels%20paper%20new%201.1%2714%2097p%5B1%5D.pdf). 著者が公開した刊行前の稿。
- Le Goues, C. & Vasilescu, B. (2022). [A Quick Tour of all 23 GoF Design Patterns](https://cmu-17-214.github.io/s2022/slides/20220419-design-patterns-tour.pdf). 授業資料。
