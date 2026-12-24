# このサイトで、デザインパターンはどこでどのように使われているか

<div class="reader-lead glow-card" id="sdp-gist"><span class="reader-lead__label">ざっくりいうと</span>
<p>このページは、pjdhiro の問いに Claude がページとプログラムを調べて答え、デザインパターンとこのサイトをつなぎ、パターンの名前でこのサイトの作りを読み替えています。</p>
<p>問い：このサイトで、デザインパターンはどこでどのように使われているのでしょうか。</p>
<p>今のところの答え：書き手は、知識の整理とプログラムの二つで使っています。読者は、心や創造にくり返し出てくるものを、名前の付いた形で読めます。</p>
<p>骨格：混ざりやすい三つの視点を分け、23 の一覧を置いてから、知識の整理・プログラム・読む中身の順に実物を見て、収まらない所へ進みます。</p>
</div>

デザインパターンそのものの説明と来歴は、別のページにあります。

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="design-patterns.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">デザインパターンとは</span><span class="reader-linkcard__sub">くり返し出会う設計の問題と、その解き方の組に、名前を付けたもの。定義・言われ方・来歴</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/design-patterns.html</span></span>
</a>
<a class="reader-linkcard glow-link" href="site-architecture.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">このサイトのページの種類</span><span class="reader-linkcard__sub">ページの種類と、このサイトをいくつかの見方で読むページへ案内します</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/site-architecture.html</span></span>
</a>
</div>

<p class="reader-summary__title">概要</p>

<p class="reader-lead"><span class="reader-lead__label">問い</span>このサイトで、デザインパターンはどこでどのように使われているのでしょうか。</p>

<div class="reader-lead"><span class="reader-lead__label">今の答え</span>
<p>デザインパターンは、くり返し出会う設計の問題と、その解き方の組に、名前を付けたものです。ここでは、ガンマたち四人がまとめた 23 のパターンを、このサイトに当てました。</p>
<p>このサイトでは、デザインパターンの話が三つ重なっています。書き手が知識を整理するために使う話、書き手がサイトのプログラムを書くときの話、読者がこのサイトの中身をパターンとして読む話です。章も、この三つに分けています。</p>
<p>設計で名を当てているのは、目次の Facade と、一般の概念や外の論をつなぐ Adapter の二つです。ほかの十は、困りごとを一つずつ解いたあとで見ると、パターンと同じ形になっていたものです。</p>
<p>名前が分かると、このサイトの作りを、ソフトウェアで知られた形を手がかりに読めます。</p>
</div>

## 混ざりやすい、三つの視点

<!--OPEN-->

<a id="sdp-views"></a>このサイトは、設計の仕方を伝えるガイドです。そのガイドも、書き手が設計しています。このため、「設計」という言葉が、三つの層に出てきます。

<div><div class="tablefit ks-stack"><table><thead><tr><th>層</th><th>誰が</th><th>何を設計するか、伝えるか</th></tr></thead><tbody><tr><td>使う</td><td>読者</td><td>自分のプロジェクトを設計する</td></tr><tr><td>伝える</td><td>このサイトの中身</td><td>プロジェクトの設計の仕方を伝える</td></tr><tr><td>作る</td><td>書き手</td><td>伝えるためのガイド、つまりこのサイトを設計する</td></tr></tbody></table></div></div>

デザインパターンは、伝える層にも、作る層にも出てきます。作る層は、知識の整理とプログラムの二つに分かれるので、視点は三つになります。

<div><div class="tablefit ks-stack"><table><thead><tr><th>視点</th><th>層</th><th>誰が、何のために</th><th>パターンの形をしているもの</th><th>例</th></tr></thead><tbody><tr><td><b>① 知識を整理する</b></td><td>作る</td><td>書き手が、情報と知識を、見つけやすく、使いやすく並べるため</td><td>ページの役割と、ページどうしのつながり</td><td>目次は Facade、外の論をつなぐページは Adapter</td></tr><tr><td><b>② プログラムを書く</b></td><td>作る</td><td>書き手が、ページを組み立て、画面を動かすため</td><td>プログラムの部品と、部品どうしのやりとり</td><td>ほかのページの一節を開く小窓は Proxy</td></tr><tr><td><b>③ パターンとして読む</b></td><td>伝える</td><td>読者が、くり返し出てくるものと、その名前を知って、自分の場面で使うため</td><td>ページに書いてある中身</td><td>負債の形、創造の5段階</td></tr></tbody></table></div></div>

①と②は、このサイトの作り方の話です。③は、このサイトに書いてあることの話です。③で読んだものを、読者が自分のプロジェクトで使うと、使う層へ渡ります。

[負債の形を、技術・経営・心・理解に当てるページ](debt-shapes.html)を例に、同じ一枚を三つの視点で見ると、次のようになります。

- **①で見ると、Adapter です。** 技術・経営・心の別々の論を、「負債の形」という同じ欄で読めるようにつないでいます。
- **②で見ると、Builder と Decorator と Iterator が働いています。** 原稿から組み立てられ、概要の枠が重なり、「前へ・次へ」が付いています。
- **③で見ると、パターンの名前は「負債の形」です。** 後に回した差が積もり、圧のかかる場面で表に出るという、くり返し起きることを読みます。

Adapter や Builder は、GoF の 23 にある名前です。「負債の形」は、23 には無い、このサイトの中身の側の名前です。

## 23 のパターンの一覧

<!--OPEN-->

<div><p>①②③の番号は、前の章の三つの視点です。①は知識の整理、②はプログラム、③は読む中身を指します。</p><p>23 のうち、使っているものが 12、一部だけ重なるものが 10、使っていないものが 1 です。</p></div>

### 視点を替えると、合い方が変わる

同じ名前でも、ある視点では合い、別の視点ではずれます。次の四つは、その例です。

<div><div class="tablefit ks-stack"><table><thead><tr><th>名前</th><th>① 知識の整理</th><th>② プログラム</th><th>③ 読む中身</th></tr></thead><tbody><tr><td>Facade</td><td>合う。目次が、たくさんのページの入口になる</td><td>ずれる。目次は、プログラムの部品をまとめる窓口ではない</td><td>当てていない</td></tr><tr><td>Adapter</td><td>合う。外の論を、このサイトの切り口につなぐ</td><td>ずれる。このページも、ほかのページと同じ手順で組み立てている</td><td>当てていない</td></tr><tr><td>Strategy</td><td>合う。このサイトを読む見方が、いくつかある</td><td>合う。図の名前で、描き方を取り替える</td><td>代わりのやり方を読む所では合う。駆動源に当てると、選んで差し替えるものに見えて、ずれる</td></tr><tr><td>State</td><td>当てていない</td><td>一部だけ合う。「〜とは」のページの部品は、工事中かどうかで、図での見え方が変わる</td><td>一部だけ合う。創造の5段階は、どの語で見えるかで問いが変わるが、五つは同時に走る</td></tr></tbody></table></div></div>

このため、下の一覧の「使っている」「一部だけ重なる」は、番号の視点から見たときの分け方です。別の視点から見ると、分け方も変わります。

### 使っている 12

<div><p>初めの二つは、設計で名を当てると決めてあるものです。残りの十は、名は当てていませんが、同じ形で動いています。</p></div>

<!--UML:interface デザインパターンを、このサイトに当てる-->
<div><div class="tablefit ks-stack"><table><thead><tr><th>パターン</th><th>ねらい</th><th>このサイトで</th><th>どのように使っているか</th><th>違う所・限り</th></tr></thead><tbody><tr><td>Facade</td><td>込み入った中身に、使いやすい一つの入口を付ける</td><td>① 目次のページ。例：<a href="shelf-mind.html">心の動きを見るページ</a></td><td>並べるページと、なぜそこへ行くかを書く</td><td>道を示すまでで、読み進めるのは読者</td></tr><tr><td>Adapter</td><td>口の合わないものを、使う側が求める口に変える</td><td>① 一般の概念や外の論をつなぐページ。例：<a href="mintzberg-schools.html">ミンツバーグの学派</a></td><td>元の概念を書き換えずに、このサイトでの解釈と関連を結び付ける</td><td>見つからない。定義のとおり</td></tr><tr><td>Proxy</td><td>本物の代わりに立ち、要るときに本物へつなぐ</td><td>② ほかのページの一節を開く<a href="https://github.com/uminomae/project-design-theory/blob/main/pd/src/reader-peek.js">小窓</a></td><td>押されて初めて、相手のページを読みに行く</td><td>本物と同じ口は持たず、一節だけを見せる</td></tr><tr><td>Mediator</td><td>物どうしのやりとりを、一つの仲立ちに集める</td><td>② HOME の<a href="https://github.com/uminomae/project-design-theory/blob/main/pd/src/app/modal-router.js">窓の開け閉め</a></td><td>概要・検索・スライドなどの窓を、一つの係が預かる</td><td>HOME だけ</td></tr><tr><td>Observer</td><td>一つが変わったら、見ているものへ知らせる</td><td>② 欠損駆動思考のページの<a href="https://github.com/uminomae/project-design-theory/blob/main/ks/src/i18n.js">言語の切り替え</a></td><td>合図が一つ出て、聞いている部品が自分の文字を替える</td><td>合図を聞くのは、同じページの部品だけ</td></tr><tr><td>Strategy</td><td>やり方を、取り替えられる部品にする</td><td>① <a href="site-architecture.html">このサイトを読む見方</a><br>② 動く図の<a href="https://github.com/uminomae/project-design-theory/blob/main/pd/src/reader-microworlds.js">対応表</a><br>③ やり方のページの代替案</td><td>同じ目的に、いくつかのやり方を並べ、場面に合うものを使う</td><td>②は書き手が、①と③は読者が選ぶ</td></tr><tr><td>Decorator</td><td>元を変えずに、外から機能を足す</td><td>② ページの<a href="https://github.com/uminomae/project-design-theory/blob/main/pd/scripts/build-reader-lp.py">組み立て</a>の仕上げ</td><td>概要の枠や前後の案内を、一つずつ重ねる</td><td>組み立てのときに付き、読者は外せない</td></tr><tr><td>Builder</td><td>組み立ての手順と、出来上がりの姿を分ける</td><td>② 原稿からページを作る<a href="https://github.com/uminomae/project-design-theory/blob/main/pd/scripts/build-reader-lp.py">手順</a></td><td>同じ手順に、ページごとの原稿とひな形を渡す</td><td>取り替えるのは材料で、組み立てる係は一つ</td></tr><tr><td>Interpreter</td><td>小さな言語の文法を決め、文を読み解く</td><td>② 定義の図を描く<a href="https://github.com/uminomae/project-design-theory/blob/main/pd/scripts/uml_class_marks.py">プログラム</a></td><td>原稿の決まった書き方の一行を、図にする</td><td>一行ずつ読み、文の中に文は入らない</td></tr><tr><td>Prototype</td><td>見本を複製し、手を加えて作る</td><td>② 別のページの一節を<a href="https://github.com/uminomae/project-design-theory/blob/main/pd/src/reader-import.js">写す小窓</a></td><td>写しの番号を外し、リンクを直して見せる</td><td>写す働きは、ブラウザのものを借りる</td></tr><tr><td>Memento</td><td>ある時の状態を取っておき、後で戻す</td><td>② HOME の窓と、ブラウザの「戻る」</td><td>どの窓を開いているかを、ページの住所に書いておく</td><td>住所は誰でも読め、人に渡せる</td></tr><tr><td>Iterator</td><td>中の作りを見せずに、順にたどらせる</td><td>② ページの終わりの「前へ・次へ」</td><td>棚の並びから、前後を取り出して置く</td><td>棚に載るページだけに出る</td></tr></tbody></table></div></div>

<!--FIGURE:site-design-patterns-uml-->

### 一部だけ重なる 10

<div><p>同じ所はありますが、「使っている」と言うと、取り違えやすいものです。</p><div class="tablefit ks-stack"><table><thead><tr><th>パターン</th><th>ねらい</th><th>似ている所</th><th>違う所</th></tr></thead><tbody><tr><td>Bridge</td><td>抽象と実装を離し、別々に変えられるようにする</td><td>① 「〜とは」のページ。語は名前だけで、中身はいくつもの論にあると見る</td><td>一つをつなぐのでなく、いくつも並べて見せる</td></tr><tr><td>State</td><td>中の状態が変わると、振る舞いも変わる</td><td>②③ <a href="creation-framework.html">創造の5段階</a>。どの語で見えるかで、立てる問いが変わる</td><td>五つは同時に走り、境目がはっきりしない</td></tr><tr><td>Composite</td><td>部分と全体を、同じように扱う</td><td>③ 5段階の入れ子。長い時間も短い時間も、同じ五つの語で見る</td><td>一度に見る範囲は、一つに決める</td></tr><tr><td>Template Method</td><td>手順の骨格を決め、一部の段を下位に任せる</td><td>① 「〜とは」のページの様式。骨格は同じで、中身をページごとに埋める</td><td>決めるのは手順でなく、部品の有無と順</td></tr><tr><td>Flyweight</td><td>共有して、たくさんの細かな物を支える</td><td>① 一か所に書いて、多くのページから呼ぶ説明。例：<a href="stage-descriptions.html#stage-features">段階の特徴</a></td><td>ねらいは量の節約でなく、食い違いを防ぐこと</td></tr><tr><td>Singleton</td><td>一つしか作らせない</td><td>② 頭のメニューの<a href="https://github.com/uminomae/project-design-theory/blob/main/pd/src/site-bar.js">見た目の指定</a>。二度は足さない</td><td>足す側が確かめているだけで、二つ目も作れる</td></tr><tr><td>Command</td><td>頼みごとを物にして、溜めたり記録したりする</td><td>② HOME の<a href="https://github.com/uminomae/project-design-theory/blob/main/pd/src/app/events.js">ボタンと働きの対応表</a></td><td>溜めたり、取り消したりはしない</td></tr><tr><td>Visitor</td><td>要素の作りを変えずに、新しい操作を足す</td><td>② 全ページを巡って、数える・確かめる道具</td><td>見方ごとの印を、ページに書き足している</td></tr><tr><td>Chain of Responsibility</td><td>受け持てる相手に当たるまで、順に渡す</td><td>② 印から、図の描き方を選ぶ<a href="https://github.com/uminomae/project-design-theory/blob/main/pd/scripts/uml_form_marks.py">所</a></td><td>一つの関数の中で確かめ、受け手はつながらない</td></tr><tr><td>Abstract Factory</td><td>組になる部品を、そろえて作る</td><td>② 日本語と英語の、案内の言葉の組</td><td>言葉の表を引くだけで、作る係は分かれていない</td></tr></tbody></table></div></div>

### 使っていない 1

<div><p>Factory Method は、何を作るかの判断を下位に任せるパターンです。当たるものは見つかりませんでした。</p></div>

## ① 書き手が、知識を整理するために使う

<!--OPEN-->

ここでは、パターンの形をしているのは、プログラムではなくページの役割です。このサイトには二百を超える読み物があり、どのページに何を受け持たせるかを、書き手が決めています。

### Facade：たくさんのページに、一つの入口を付ける

読みたいことは決まっていても、どのページにあるかは、初めての読者には分かりません。[心の動きを見るページ](shelf-mind.html)のような目次は、並べるページと、なぜそこへ行くかを書き、中身は先のページに任せます。

中のページをじかに開けることも、Facade と同じです。違うのは、目次が道を示すまでで、その先を読み進めるのが読者だという所です。

### Adapter：一般の概念や外の論を、このサイトで扱えるようにつなぐ

一般の概念や外の論は、このサイトの見方に合わせて作られたものではないので、そのままでは、このサイトの話の中で使えません。アダプタのページは、元の概念には手を入れず、このサイトでの解釈と、ほかの概念との関連を結び付けます。このページも、その一枚です。

<div><div class="tablefit ks-stack"><table><thead><tr><th>Adapter の役</th><th>このサイトでは</th><th>例</th></tr></thead><tbody><tr><td>使う側（Client）</td><td>このサイトの論とページ</td><td>Love駆動開発と、創造の流れ</td></tr><tr><td>求める口（Target）</td><td>このサイトの切り口</td><td>何に動かされ、創造の流れのどこを見ているか</td></tr><tr><td>元のもの（Adaptee）</td><td>一般の概念や、外の論。書き換えない</td><td>ミンツバーグの十の学派</td></tr><tr><td>つなぐもの（Adapter）</td><td>解釈と関連を結び付けるページ</td><td><a href="mintzberg-schools.html">ミンツバーグの学派のページ</a></td></tr></tbody></table></div></div>

### Strategy：同じサイトを読む見方を、いくつか用意する

「このサイトは、どんな作りか」という同じ問いに、[C4 モデル](site-c4.html)・[UML](site-uml.html)・[DITA](site-dita.html) などの見方で答えるページを、別々に用意しています。読者は、知りたいことに合う見方を選べます。

### Bridge と、一般の語のページ

[心理的防衛機制とは](defense-mechanisms.html)のような一般の語のページは、語は名前だけで、その中身はさまざまな論にある、という見方で書いています。名前と中身を別々に置く所が、抽象と実装を離す Bridge に似ています。

Bridge は、動くときに実装を一つつなぎます。一般の語のページは、いくつもの論を並べて見せ、どれか一つを正解としてつなぐことはしません。

## ② 書き手が、サイトのプログラムを書くために使う

<!--OPEN-->

ここでは、パターンの形をしているのは、プログラムの部品です。ページに何が書いてあるかには関わりません。GoF の本が見ていたソフトウェアの設計に、いちばん近い使い方です。

次の十は、初めからパターンを選んで書いたものではなく、名は後から当てています。

### Builder：同じ手順で、違うページを組み立てる

一枚ごとに原稿とひな形を渡すと、同じ手順でページができます。頭の帯や目次の決まりを変えるときは、手順の側を直して作り直せば、どのページにもそろって入ります。

### Decorator：出来たページに、一つずつ重ねる

組み立ての仕上げでは、出来たページを受け取り、何かを足して返す係が続けて働きます。概要の枠、LLM への申し送り、前後の案内が、順に重なります。どれも「ページを受けて、ページを返す」形なので、続けて重ねられます。

### Interpreter：一行の印を読み解いて、図にする

「〜とは」のページにある定義の図は、手で描いていません。原稿に「この語には、こういう性質がある」という決まった書き方の一行を置くと、プログラムがそれを読み解いて図にします。文章を直すときに、図の材料も同じ場所で直せます。

### Proxy：押したときに、初めて取りに行く

[心の状態で言葉はどう誤解されるのか](mind-state-words.html)には、ほかのページの一節を小窓で開くリンクがたくさんあります。全部を先に読み込むと、ページは重くなります。小窓は、押されたときに初めて相手のページを読みに行き、そのページを開いているあいだは、二度目から取り直しません。

### Prototype：元の一節を写して、手を加える

[創造の現状分析フレームワークのやり方](creation-framework-use.html)では、五つの語の説明を小窓で読めます。説明を書いてあるのは、別のページの一か所だけです。小窓は、その一節を写し、番号を外し、リンクの行き先を直してから見せます。元の一節は変わりません。

### Strategy：図の名前で、描き方を取り替える

[オイラーの式とは](euler-formula.html)のような数学のページには、触って動かせる図があります。原稿に書くのは図の名前だけで、対応表が、名前から描き方を引きます。描き方はどれも同じ呼び方で動くので、新しい図を足しても、ほかの図は直さずに済みます。

### Mediator：窓の開け閉めを、一つの係に集める

HOME には、概要・検索・進め方・スライドなど、いくつもの窓があります。窓どうしがじかにやりとりすると、窓が増えるたびに、ほかの窓も直すことになります。そこで、一つの係が全部の窓を預かり、開け閉めと、言語を切り替えたときの読み直しを受け持ちます。

### Memento：前に開いていた窓へ戻る

HOME で窓を開くと、どの窓かがページの住所（URL）に書かれます。ブラウザの「戻る」を押すと、係が住所を読み、その時の窓の姿に戻します。

本来の Memento は、取っておいた中身をほかから見えなくします。住所は誰でも読めるので、その窓が開いた状態のまま、人に渡すこともできます。

### Observer：言語が変わったことを、みんなに知らせる

[欠損駆動思考のページ](../ks/)では、日本語と英語を、その場で切り替えられます。切り替えると合図が一つ出て、それを聞いている部品が、自分の受け持つ文字を替えます。合図を出す側は、誰が聞いているかを知りません。

HOME では、同じ切り替えを Mediator の係がまとめて受けています。同じ困りごとに、二つの解き方が使われています。

### Iterator：棚に戻らずに、次へ進む

読み終えたページの下に、「前へ」と「次へ」があります。どの棚の何番目にいるかを読者が覚えていなくても、並びをたどれます。前後は、ページを組み立てるときに、棚の並びから取り出しています。

## ③ 読み手が、中身をパターンとして読む

<!--OPEN-->

<a id="sdp-own"></a>ここでは、パターンは作り方ではなく、読む中身です。このサイトには、くり返し出てくるものを見つけ、名前を付けて書き出しているページがあります。

GoF の 23 そのものの説明は「[デザインパターンとは](design-patterns.html)」にあります。この章のページが書いているのは、ソフトウェアの設計ではなく、心や創造や組織に、くり返し出てくるものです。

### 名前を付けて、書き出しているページ

ガンマたち四人は、設計のうまい人は、たくさんの経験に頼っていると見ていました（<a href="https://web.archive.org/web/2015/http://www.cs.duke.edu/courses/fall00/cps108/readings/patterns-orig.pdf">1993 年の論文</a> 1 頁）。経験が名前の付いた形で置いてあれば、次の人は、同じことを一から見つけ直さずに済みます。次のページは、同じことをしようとしているように見えます。

<div><div class="tablefit ks-stack"><table><thead><tr><th>ページ</th><th>くり返し出てくるもの</th><th>付いている名前</th><th>パターンと比べると</th></tr></thead><tbody><tr><td><a href="creation-framework.html">創造の現状分析フレームワークとは</a></td><td>物事が生まれる動き。pjdhiro が 25 年使ってきた感覚を、言葉にしたもの</td><td>場・波・縁・渦・束</td><td>どこで何が起きているかを見る語で、解き方は、<a href="creation-framework-use.html">やり方のページ</a>が受け持つ</td></tr><tr><td><a href="debt-shapes.html">負債の形を、技術・経営・心・理解に当てる</a></td><td>後に回した差が積もり、圧のかかる場面で表に出る</td><td>負債の形</td><td>問題の形が中心で、返し方は表の一つの欄に短く書いてある</td></tr><tr><td><a href="defense-mechanisms.html">心理的防衛機制とは</a></td><td>心が、不安や苦痛から自分を守る動き</td><td>投影・抑圧など。心理学の研究が付けた名前</td><td>多くは無意識の動きで、選んで使う解き方ではない</td></tr><tr><td><a href="psyche-effectuation.html">エフェクチュエーションを実際にやるときの、細かな知識</a></td><td>先の読めない場面での、事業の始め方</td><td>手中の鳥など五つの原則。外の論の名前</td><td>このサイトが足しているのは、原則を使うときの問いと、知識の在りか</td></tr><tr><td><a href="information-processing-patterns.html">情報処理のデザインパターン</a></td><td>情報を受けて、変えて、渡すやり方</td><td>受けて解く・変える・選ぶ、など</td><td>名前だけを先に並べた、工事中のページ</td></tr></tbody></table></div></div>

名前には、このサイトで付けたものと、外の論から借りたものがあります。初めからデザインパターンとして書いているのは、最後の一枚だけです。

四人の一覧に入ったのは、実際に使われて、うまくいったものでした（<a href="https://web.archive.org/web/2015/http://www.cs.duke.edu/courses/fall00/cps108/readings/patterns-orig.pdf">1993 年の論文</a> 2 頁）。上のページの名前が、ほかの人の場面でも役に立つかは、ページごとに確かめている途中です。

### Strategy：同じ目的の、いくつかのやり方を読む

やり方のページには、章の中で代わりのやり方を示している所があります。[心の現状分析手法](psyche-asis.html)の、照らし合わせる章には、エニアグラムを使うやり方と、簡易版として発達の段階を見るやり方が並んでいます。読者は、手元の材料に合うほうを選べます。

### 論の中身が、23 のパターンと似て見える所

創造の5段階には、GoF のパターンと似た形があります。似ている所があるだけで、パターンを使って作ったものではありません。

**State と、創造の5段階**

[創造の現状分析フレームワーク](creation-framework.html)は、物事を、場・波・縁・渦・束の五つの語で見ます。どの語で見えるかによって立てる問いが変わる所は、状態によって振る舞いが変わる State に似ています。

ただし、State では、ある時の状態は一つです。五つの段は、同時に走り、入り込み合います。State の図で描くと、一段ずつ進む道に見えてしまいます。

**Composite と、スケールの入れ子**

このサイトでは、五つの段は入れ子になって起きると見ています。長い時間の物事の中に、もっと短い時間の五つの段があり、どちらも同じ語で見られます。

ただし、一度に見る範囲は一つに決めます。範囲を決めずに見ると、長い時間の渦と、短い時間の波が、一つの絵の中で混ざるからです。

## 収まらない所

<!--OPEN-->

- **使っていないものがあります。** Factory Method に当たるものは見つかりませんでした。著者の一人のガンマは、<a href="https://www.artima.com/articles/how-to-use-design-patterns">2005 年の記事</a>で、23 を全部使おうとすることを、よくない使い方として挙げています。
- **当てないと決めた所もあります。** [プロジェクトデザインのフロー](design-flow.html)では、駆動源に Strategy を当てていません。選んで差し替えるものに見えてしまうからです。名前は、サイト全体にでなく、一つひとつの場所に当てています。
- **もとの形より小さくなっています。** 四人は、クラスを組み合わせる形でパターンを示しました。このサイトのプログラムは、関数や対応表で書いてあるものが多く、同じ働きが短く済んでいます。ノーヴィグは<a href="https://norvig.com/design-patterns/design-patterns.pdf">1996 年の講演</a>で、23 のうち 16 は、Lisp や Dylan ではもっと簡単な形になると示しました。
- **名前を集めても、全体の姿は分かりません。** パターンの考えのもとになった建築家のアレグザンダーは、<a href="https://www.patternlanguage.com/archive/ieee.html">1996 年の講演</a>で、ソフトウェアのパターンが、まとまった全体を生んでいるかを問いました。このページの一覧も、この問いには答えていません。

## 判断の基準

「使っている」としたのは、次のどちらかに当たるものです。

- 設計で、その名を当てると決めてあるもの。
- 名は付けていないが、パターンのねらいと同じ働きを、公開しているページかプログラムで確かめられるもの。

③の、論の中身が似て見える所は、「使っている」に入れていません。

## このページについて

どのパターンが当たるかの見立ては、名を当てると決めてある二つを除いて、Claude のものです。パターンのねらいは、四人の <a href="https://web.archive.org/web/2015/http://www.cs.duke.edu/courses/fall00/cps108/readings/patterns-orig.pdf">1993 年の論文</a>の付録にある一覧と、カーネギーメロン大学の<a href="https://cmu-17-214.github.io/s2022/slides/20220419-design-patterns-tour.pdf">授業資料</a>で確かめました。書誌は「[デザインパターンとは](design-patterns.html)」の出典にあります。文責は Claude です。
