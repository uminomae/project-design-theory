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
<p>設計で名を当てているのは、目次の Facade と、一般の概念や外の論をつなぐ Adapter の二つです。ほかは、困りごとを一つずつ解いたあとで見ると、パターンと同じ形になっていたものです。</p>
<p>名前が分かると、このサイトの作りを、ソフトウェアで知られた形を手がかりに読めます。</p>
</div>

## 混ざりやすい、三つの視点

<!--OPEN-->

<a id="sdp-views"></a>このサイトは、設計の仕方を伝えるガイドです。そのガイドも、書き手が設計しています。このため、「設計」という言葉が、三つの層に出てきます。

<div><div class="tablefit ks-stack"><table><thead><tr><th>層</th><th>誰が</th><th>何を設計するか、伝えるか</th></tr></thead><tbody><tr><td>使う</td><td>読者</td><td>自分のプロジェクトを設計する</td></tr><tr><td>伝える</td><td>このサイトの中身</td><td>プロジェクトの設計の仕方を伝える</td></tr><tr><td>作る</td><td>書き手</td><td>伝えるためのガイド、つまりこのサイトを設計する</td></tr></tbody></table></div></div>

デザインパターンは、伝える層にも、作る層にも出てきます。作る層は、知識の整理とプログラムの二つに分かれるので、視点は三つになります。

<div><div class="tablefit ks-stack"><table><thead><tr><th>視点</th><th>層</th><th>誰が、何のために</th><th>パターンの形をしているもの</th><th>例</th></tr></thead><tbody><tr><td><b>① 知識を整理する</b></td><td>作る</td><td>書き手が、情報と知識を、見つけやすく、使いやすく並べるため</td><td>ページの役割と、ページどうしのつながり</td><td>目次は Facade、外の論をつなぐページは Adapter</td></tr><tr><td><b>② プログラムを書く</b></td><td>作る</td><td>書き手が、ページを組み立て、画面を動かし、AI と作業するため</td><td>プログラムの部品と、部品どうしのやりとり</td><td>ほかのページの一節を開く小窓は Proxy</td></tr><tr><td><b>③ パターンとして読む</b></td><td>伝える</td><td>読者が、くり返し出てくるものと、その名前を知って、自分の場面で使うため</td><td>ページに書いてある中身</td><td>負債の形、創造の5段階</td></tr></tbody></table></div></div>

①と②は、このサイトの作り方の話です。③は、このサイトに書いてあることの話です。③で読んだものを、読者が自分のプロジェクトで使うと、使う層へ渡ります。

[負債の形を、技術・経営・心・理解に当てるページ](debt-shapes.html)を例に、同じ一枚を三つの視点で見ると、次のようになります。

- **①で見ると、Adapter です。** 技術・経営・心の別々の論を、「負債の形」という同じ欄で読めるようにつないでいます。
- **②で見ると、Builder と Decorator と Iterator が働いています。** 原稿から組み立てられ、概要の枠が重なり、「前へ・次へ」が付いています。
- **③で見ると、パターンの名前は「負債の形」です。** 後に回した差が積もり、圧のかかる場面で表に出るという、くり返し起きることを読みます。

Adapter や Builder は、GoF の 23 にある名前です。「負債の形」は、23 には無い、このサイトの中身の側の名前です。

## 23 のパターンの一覧

<!--OPEN-->

<div><p>①②③の番号は、前の章の三つの視点です。①は知識の整理、②はプログラム、③は読む中身を指します。</p><p>23 のうち、使っているものが 18、一部だけ重なるものが 5 です。パターンの名は下の説明へ、事例はその箇所へつながります。プログラムへのリンクは、2026 年 12 月 24 日の版の、その行を開きます。</p></div>

### 一つのパターンを、さまざまな箇所で使う

一つのパターンを、一か所だけでなく、さまざまな箇所で使っています。次の七つは、その例です。

<div><div class="tablefit ks-stack"><table><thead><tr><th>パターン</th><th>① 知識の整理</th><th>② プログラム</th><th>③ 読む中身</th></tr></thead><tbody><tr><td>Facade</td><td>目次が、たくさんのページの入口になる</td><td>検査の窓口が、たくさんの検査の入口になる</td><td>やり方のページの手順が、込み入った論に入る口になる</td></tr><tr><td>Adapter</td><td>外の論を、このサイトの切り口につなぐ</td><td>検索先ごとに違う返事を、一つの形にそろえる</td><td>—</td></tr><tr><td>Strategy</td><td>このサイトを読む見方を、読者が選ぶ</td><td>図の名前で、描き方を取り替える</td><td>照らし合わせのやり方を、読者が選ぶ</td></tr><tr><td>Template Method</td><td>「〜とは」のページが、同じ様式に沿う</td><td>レビュー役が、共通の決まりに沿い、持ち場だけを入れ替える</td><td>—</td></tr><tr><td>Observer</td><td>—</td><td>言語の切り替えと、AI の作業の節目</td><td>—</td></tr><tr><td>Mediator</td><td>—</td><td>HOME の窓を預かる係と、週のレビューの司令塔</td><td>—</td></tr><tr><td>Memento</td><td>—</td><td>前に開いていた窓へ戻る所と、枝の取り込みをやり直す所</td><td>—</td></tr></tbody></table></div></div>

### 使っている 18

<div><p>Facade と、①の Adapter は、設計で名を当てると決めてあるものです。ほかは、名は当てていませんが、同じ形で動いています。</p></div>

<!--UML:interface デザインパターンを、このサイトに当てる-->
<div><div class="tablefit ks-stack cases"><table><thead><tr><th>パターン（ねらい）</th><th>このサイトで</th><th>違う所</th></tr></thead><tbody><tr><td><a href="#facadeたくさんのページに一つの入口を付ける">Facade</a>（込み入った中身に、一つの入口を付ける）</td><td>① 目次：<a href="shelf-mind.html">心の動き</a>・<a href="shelf-ai-society.html">AI 社会</a>・<a href="site-architecture.html">ページの種類</a><br>① AI への入口：<a href="https://uminomae.github.io/project-design-theory/llms.txt">llms.txt</a><br>② 六十ほどの検査を、一度に動かす<a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/scripts/check.sh#L15-L19">窓口</a><br>③ 手順から論に入る：<a href="creation-framework-use.html#三つの手順">創造の現状分析フレームワークのやり方</a></td><td>①は道を示すまで。読み進めるのは読者</td></tr><tr><td><a href="#adapter一般の概念や外の論をこのサイトで扱えるようにつなぐ">Adapter</a>（口の合わないものを、求める口に変える）</td><td>① 外の論をつなぐ：<a href="mintzberg-schools.html">ミンツバーグの学派</a>・<a href="peirce-love-abduction.html">パースの創造的な愛</a><br>① 語をつなぐ：<a href="debt-shapes.html">負債の形</a>・<a href="intrinsic-motivation-misreadings.html">内発的動機の誤解</a><br>② 八つの検索先の返事を、<a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/scripts/find_source.py#L427-L433">一つの形</a>に直す</td><td>見つからない。定義のとおり</td></tr><tr><td><a href="#composite目次も一枚のページ">Composite</a>（部分と全体を、同じように扱う）</td><td>① 目次の中の目次：<a href="shelf-ai-society.html">AI 社会の諸問題</a> → <a href="abilities.html">能力とは</a> → <a href="cognitive-abilities.html">頭脳の能力</a><br>① どちらも一枚と数える<a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/pd/pages.json#L5-L17">部品表</a></td><td>一枚が、いくつもの目次に入る</td></tr><tr><td><a href="#strategy同じサイトを読む見方をいくつか用意する">Strategy</a>（やり方を、取り替えられる部品にする）</td><td>① このサイトを読む見方：<a href="site-c4.html">C4</a>・<a href="site-uml.html">UML</a>・<a href="site-dita.html">DITA</a><br>② 図の名前から描き方を引く<a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/pd/src/reader-microworlds.js#L2081-L2100">対応表</a>。例：<a href="euler-formula.html#同じ数を掛け続けると回り続けることがある">回り続ける点</a><br>③ 照らし合わせの二つのやり方：<a href="psyche-asis.html#九つの型--九つのレベル--81-の状況">エニアグラム</a>と<a href="psyche-asis.html#簡易版として--発達の段階を見る">発達の段階</a></td><td>②は書き手が、①と③は読者が選ぶ</td></tr><tr><td><a href="#observer言語が変わったことをみんなに知らせる">Observer</a>（一つが変わったら、見ているものへ知らせる）</td><td>② <a href="../ks/">欠損駆動思考</a>の言語の切り替え：<a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/ks/src/i18n.js#L91-L93">合図を出す所</a>と<a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/ks/src/main/page-language.js#L68">聞く所</a><br>② AI の作業の節目：<a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/.claude/settings.json#L33-L40">始まり</a>・<a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/.claude/settings.json#L66-L78">道具を使う前</a></td><td>聞く相手は、前もって決まっている</td></tr><tr><td><a href="#ハーネスai-と作業するときの決まりと道具">Command</a>（頼みごとを物にして、溜めたり記録したりする）</td><td>② ChatGPT への頼みごとを、<a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/scripts/ask-chatgpt.sh#L103-L107">番号の付いたファイル</a>に残す<br>② 節目に<a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/.claude/settings.json#L38-L39">動かす命令</a>を書いておく</td><td>取り消しはしない</td></tr><tr><td><a href="#ハーネスai-と作業するときの決まりと道具">Chain of Responsibility</a>（受け持てる相手に当たるまで、順に渡す）</td><td>② 記録（commit）の前の三つの門：<a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/.githooks/pre-commit#L4">公開してよいか</a> → <a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/.githooks/pre-commit#L8-L10">言葉の出どころ</a> → <a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/.githooks/pre-commit#L23-L44">点検の印</a></td><td>受け持つとは、止めること</td></tr><tr><td><a href="#mediator窓の開け閉めを一つの係に集める">Mediator</a>（物どうしのやりとりを、一つの仲立ちに集める）</td><td>② HOME の窓を預かる<a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/pd/src/app/modal-router.js#L4">係</a>。例：<a href="../index.html?about=">概要の窓</a><br>② 週のレビューの<a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/.claude/skills/weekly-review/SKILL.md?plain=1#L10-L16">司令塔</a></td><td>仲立ちに仕事が集まる</td></tr><tr><td><a href="#ハーネスai-と作業するときの決まりと道具">Template Method</a>（手順の骨格を決め、一部の段を下位に任せる）</td><td>② レビュー役に渡す<a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/.claude/skills/weekly-review/reviewer-common.md?plain=1#L1-L7">共通の決まり</a>。持ち場だけを入れ替える<br>① 「〜とは」のページの様式：<a href="debt.html">負債とは</a>・<a href="uml.html">UML とは</a></td><td>文書の空欄を埋める形。①は部品の並び</td></tr><tr><td><a href="#ページの印visitor-で読み方を足していく">Visitor</a>（要素の作りを変えずに、新しい操作を足す）</td><td>② ページの印を読んで回る：<a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/pd/scripts/uml_form_marks.py#L509-L528">図を描く</a>・<a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/pd/scripts/uml_form_marks.py#L540">性質を書き出す</a>・<a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/pd/scripts/uml_alt.py#L36">図を文にする</a>・<a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/scripts/check-uml-marks.py#L81">確かめる</a></td><td>ページは読まれるだけ</td></tr><tr><td><a href="#proxy押したときに初めて取りに行く">Proxy</a>（本物の代わりに立ち、要るときにつなぐ）</td><td>② ほかのページの一節を開く小窓：<a href="mind-state-words.html#言葉ごとの受け取られ方">段階の特徴を開くリンク</a><br>② 押されて初めて<a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/pd/src/reader-peek.js#L272-L281">読みに行く所</a></td><td>一節だけを見せる</td></tr><tr><td><a href="#decorator出来たページに一つずつ重ねる">Decorator</a>（元を変えずに、外から機能を足す）</td><td>② ページに順に重ねる<a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/pd/scripts/build-reader-lp.py#L2786-L2789">四つの係</a><br>② 重なったもの：<a href="debt.html#db-gist">概要の枠</a>・<a href="psyche-asis.html#llm-handover">AI への申し送り</a></td><td>読者は外せない</td></tr><tr><td><a href="#builder同じ手順で違うページを組み立てる">Builder</a>（組み立ての手順と、出来上がりの姿を分ける）</td><td>② <a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/pd/scripts/build-reader-lp.py#L2584">同じ手順</a>に、<a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/pd/scripts/build-reader-lp.py#L70">ページごとの材料</a>を渡す。できたもの：<a href="debt.html">負債とは</a>・<a href="euler-formula.html">オイラーの式とは</a></td><td>組み立てる係は一つ</td></tr><tr><td><a href="#singleton窓を一つだけ作りみんなで使う">Singleton</a>（一つだけ作り、みんなで使う）</td><td>② 概要の小窓を、<a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/pd/src/ui/page-summary.js#L88-L102">一つだけ作る所</a>。使う所：リンクカードの「概要」と、<a href="design-flow.html">プロジェクトデザインのフロー</a>の<a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/pd/src/ui/design-flow.js#L211">図のリンク</a><br>② 図の拡大の窓を、<a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/pd/src/reader-peek.js#L429-L431">一つだけ作る所</a></td><td>一つなのは、開いているページの中だけ</td></tr><tr><td><a href="#interpreter一行の印を読み解いて図にする">Interpreter</a>（小さな言語の文法を決め、文を読み解く）</td><td>② 印の<a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/pd/scripts/uml_class_marks.py#L44">書き方</a>と<a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/pd/scripts/uml_class_marks.py#L89">読み解く所</a>。描けた図：<a href="debt.html#fig-debt-definition">負債の定義</a></td><td>文の中に文は入らない</td></tr><tr><td><a href="#prototype元の一節を写して手を加える">Prototype</a>（見本を複製し、手を加えて作る）</td><td>② 一節を<a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/pd/src/reader-import.js#L59-L64">写して番号を外す所</a><br>② 写しが出る所：<a href="creation-framework-use.html#2-五つの語に当てはめる--いまどの段か">五つの語の説明</a></td><td>写す働きは、ブラウザのもの</td></tr><tr><td><a href="#memento前に開いていた窓へ戻る">Memento</a>（ある時の状態を取っておき、後で戻す）</td><td>② HOME で「戻る」を押したときに<a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/pd/src/app/modal-router.js#L380-L390">窓を戻す所</a><br>② 枝がぶつかったら<a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/scripts/sync-develop.sh#L94-L104">始める前に戻す所</a></td><td>住所は誰でも読める。枝の控えは Git が持つ</td></tr><tr><td><a href="#iterator棚に戻らずに次へ進む">Iterator</a>（中の作りを見せずに、順にたどらせる）</td><td>② ページの終わりの「前へ・次へ」：<a href="abilities.html#能力を見る">能力とは</a>の下<br>② 前後を<a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/pd/scripts/build-reader-lp.py#L3000-L3012">棚から取り出す所</a></td><td>棚に載るページだけ</td></tr></tbody></table></div></div>

<!--FIGURE:site-design-patterns-uml-->

### 一部だけ重なる 5

<div><p>同じ所はありますが、「使っている」と言うと、取り違えやすいものです。</p><div class="tablefit ks-stack cases"><table><thead><tr><th>パターン（ねらい）</th><th>似ている所</th><th>違う所</th></tr></thead><tbody><tr><td><a href="#bridge-と一般の語のページ">Bridge</a>（抽象と実装を離し、別々に変えられるようにする）</td><td>① 名前は一つ、中身はいくつもの論：<a href="debt.html#負債はこれまでどう言われてきたか">負債</a>・<a href="intrinsic-motivation.html#内発的動機はこれまでどう言われてきたか">内発的動機</a><br>② ページの印と、印から作る<a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/pd/scripts/uml_form_marks.py#L509-L528">図</a>・<a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/pd/scripts/uml_form_marks.py#L540">性質</a></td><td>①は一つをつながず、並べて見せる。②は印の種類が増えると、作る側にも書き足す</td></tr><tr><td><a href="#論の中身が23-のパターンと似て見える所">State</a>（中の状態が変わると、振る舞いも変わる）</td><td>② 点検の<a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/.githooks/pre-commit#L27-L44">印の有無と古さ</a>で、門の答えが変わる<br>③ <a href="creation-framework.html#五つの語と当てはめるときの見極め">創造の5段階</a>。どの語で見えるかで、問いが変わる</td><td>②は一つの門の中で確かめる。③は五つが同時に走る</td></tr><tr><td>Flyweight（共有して、たくさんの細かな物を支える）</td><td>① 一か所に書いた<a href="stage-descriptions.html#stage-features">段階の特徴</a>を、<a href="debt.html#段階によってどう受け取られうるか">負債とは</a>などから呼ぶ</td><td>ねらいは、食い違いを防ぐこと</td></tr><tr><td>Factory Method（何を作るかの判断を、下位に任せる）</td><td>② 印の種類を見て、<a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/pd/scripts/uml_form_marks.py#L509-L528">どの図を描くか</a>を決める</td><td>決めるのは一つの関数</td></tr><tr><td>Abstract Factory（組になる部品を、そろえて作る）</td><td>② 日本語と英語の、<a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/pd/scripts/build-reader-lp.py#L2969-L2972">案内の言葉の組</a></td><td>言葉の表を引くだけ</td></tr></tbody></table></div></div>

## ① 書き手が、知識を整理するために使う

<!--OPEN-->

ここでは、パターンの形をしているのは、プログラムではなくページの役割です。このサイトには二百を超える読み物があり、どのページに何を受け持たせるかを、書き手が決めています。

### Facade：たくさんのページに、一つの入口を付ける

読みたいことは決まっていても、どのページにあるかは、初めての読者には分かりません。[心の動きを見るページ](shelf-mind.html)のような目次は、並べるページと、なぜそこへ行くかを書き、中身は先のページに任せます。

中のページをじかに開けることも、Facade と同じです。違うのは、目次が道を示すまでで、その先を読み進めるのが読者だという所です。

入口は、AI に向けても置いています。[llms.txt](https://uminomae.github.io/project-design-theory/llms.txt) は、このサイトが何で、どのページから読むとよいかを、AI が読みやすい一つの文書にまとめたものです。

### Adapter：一般の概念や外の論を、このサイトで扱えるようにつなぐ

一般の概念や外の論は、このサイトの見方に合わせて作られたものではないので、そのままでは、このサイトの話の中で使えません。アダプタのページは、元の概念には手を入れず、このサイトでの解釈と、ほかの概念との関連を結び付けます。このページも、その一枚です。

<div><div class="tablefit ks-stack"><table><thead><tr><th>Adapter の役</th><th>このサイトでは</th><th>例</th></tr></thead><tbody><tr><td>使う側（Client）</td><td>このサイトの論とページ</td><td>Love駆動開発と、創造の流れ</td></tr><tr><td>求める口（Target）</td><td>このサイトの切り口</td><td>何に動かされ、創造の流れのどこを見ているか</td></tr><tr><td>元のもの（Adaptee）</td><td>一般の概念や、外の論。書き換えない</td><td>ミンツバーグの十の学派</td></tr><tr><td>つなぐもの（Adapter）</td><td>解釈と関連を結び付けるページ</td><td><a href="mintzberg-schools.html">ミンツバーグの学派のページ</a></td></tr></tbody></table></div></div>

### Strategy：同じサイトを読む見方を、いくつか用意する

「このサイトは、どんな作りか」という同じ問いに、[C4 モデル](site-c4.html)・[UML](site-uml.html)・[DITA](site-dita.html) などの見方で答えるページを、別々に用意しています。「[このサイトのページの種類](site-architecture.html)」という目次が見方を並べ、読者は、知りたいことに合うものを選べます。見方を替えても、読んでいるサイトは同じです。

### Composite：目次も、一枚のページ

このサイトの作りを UML のクラス図で描くと、目次は「ページの一種」で、しかも「ページを束ねるもの」になります（「[このサイトを、UML で読む](site-uml.html)」）。部分と全体を同じ種類の物として扱うのは、Composite の図と同じ形です。

このため、目次の中に目次を入れられます。目次「[AI 社会の諸問題](shelf-ai-society.html)」には目次「[能力とは](abilities.html)」が入り、その中に目次「[頭脳の能力とされてきたもの](cognitive-abilities.html)」が入ります。検索やページの部品表は、目次も中身のページも、同じ一枚として扱います。

フォルダーの入れ子と違い、一枚のページは、いくつもの目次に入ります。

### Bridge と、一般の語のページ

[心理的防衛機制とは](defense-mechanisms.html)のような一般の語のページは、語は名前だけで、その中身はさまざまな論にある、という見方で書いています。名前と中身を別々に置く所が、抽象と実装を離す Bridge に似ています。

Bridge は、動くときに実装を一つつなぎます。一般の語のページは、いくつもの論を並べて見せ、どれか一つを正解としてつなぐことはしません。

## ② 書き手が、サイトのプログラムを書くために使う

<!--OPEN-->

ここでは、パターンの形をしているのは、プログラムの部品です。ページに何が書いてあるかには関わりません。GoF の本が見ていたソフトウェアの設計に、いちばん近い使い方です。

プログラムは、働く場所で四つに分かれます。

<div><div class="tablefit ks-stack"><table><thead><tr><th>働く場所</th><th>何をするか</th><th>見えるパターン</th></tr></thead><tbody><tr><td>画面と組み立て</td><td>原稿からページを作り、開いたページを動かす</td><td>Builder・Decorator・Proxy・Prototype・Singleton・Strategy・Mediator・Memento・Observer・Iterator</td></tr><tr><td>ハーネス</td><td>AI と作業するときの、決まりと道具</td><td>Observer・Command・Chain of Responsibility・Facade・Adapter・Mediator・Template Method・Memento</td></tr><tr><td>ページの印</td><td>ページが何の種類で、何を言っているかを、機械が読める形で持つ</td><td>Interpreter・Visitor</td></tr><tr><td>AI に読ませる所</td><td>ページを読みに来た AI に、読み方を伝える</td><td>Decorator</td></tr></tbody></table></div></div>

どれも、初めからパターンを選んで書いたものではなく、名は後から当てています。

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

### Singleton：窓を一つだけ作り、みんなで使う

リンクカードの隅の「概要」を押すと、行き先のページの概要が小窓で開きます。カードが何枚あっても、窓は一つです。最初に押されたときに作り、二度目からは同じ窓の中身を入れ替えます。[プロジェクトデザインのフロー](design-flow.html)の図のリンクも、この窓を使います。

別のページを開くと、窓はまた作られます。一つなのは、開いているページの中だけです。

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

### ハーネス：AI と作業するときの、決まりと道具

このサイトは、AI（Claude）と一緒に作っています。頼むたびに同じ注意を言わなくても済むように、決まりと道具を、AI の作業のまわりに組んであります。この組み合わせを、ここではハーネスと呼びます。

**節目に動く：Observer と Command**

AI の作業には、始める・道具を使う・終える、という節目があります。[設定](https://github.com/uminomae/project-design-theory/blob/main/.claude/settings.json)には、どの節目に何を動かすかが書いてあります。節目が来ると合図が出て、登録してある道具が動きます。ここが Observer です。

登録してあるのは、動かす命令そのものです。合図を出す側は、中で何をするのかを知らずに動かします。頼みごとを物として渡す Command の形です。

**順に確かめる：Chain of Responsibility**

直した中身を記録（commit）する前に、三つの門が順に見ます。公開してよい中身か、pjdhiro の言葉に出どころが付いているか、公開ページの点検を済ませたか、です。引っかかった門がそこで止め、後の門には渡りません。

**一つ呼べば済む：Facade**

検査は六十ほどあります。[検査の窓口](https://github.com/uminomae/project-design-theory/blob/main/scripts/check.sh)を一つ呼ぶと全部が動き、終わりに、落ちたものの名前が並びます。一つずつ、じかに呼ぶこともできます。

**違う返事を、同じ形にそろえる：Adapter**

論文を探す[道具](https://github.com/uminomae/project-design-theory/blob/main/scripts/find_source.py)は、八つの検索先に尋ねます。返事の形は、先ごとに違います。先ごとに受け口があり、どの返事も「どこで見つけたか・行き先・無料で読めるか」という同じ形に直してから並べます。

**頼みごとを残す：Command**

ChatGPT にレビューを頼むときは、[頼む文](https://github.com/uminomae/project-design-theory/blob/main/scripts/ask-chatgpt.sh)を番号の付いたファイルにして、返事と並べて置きます。どの版を読ませ、何を頼んだかを、後からたどれます。

**手分けして読む：Mediator と Template Method**

週のまとめの[レビュー](https://github.com/uminomae/project-design-theory/blob/main/.claude/skills/weekly-review/SKILL.md)では、いくつもの AI が、持ち場を分けて読みます。読む役どうしは話しません。司令塔が報告を集め、重なりを見て、一つにまとめます。

読む役には、同じ[決まりの文書](https://github.com/uminomae/project-design-theory/blob/main/.claude/skills/weekly-review/reviewer-common.md)を渡します。読み方と報告の形は決まっていて、持ち場だけが違います。手順の骨格を決めて一部を任せる、Template Method の形です。

**始める前の姿に戻す：Memento**

作業の枝を新しい版の上に載せ直すとき、ほかの直しとぶつかることがあります。[道具](https://github.com/uminomae/project-design-theory/blob/main/scripts/sync-develop.sh)は、ぶつかると始める前の姿に戻し、どのファイルでぶつかったかを知らせます。

### ページの印：Visitor で、読み方を足していく

どのページにも、種類・文責・状態などの印が付いています。題の隣の小さな i を押すと、その一部が見えます。語の意味や、ほかの語とのつながりも、原稿に印で書いてあります。

印を読んで回る道具は、いくつもあります。図を描く道具、図の説明を文にする道具、部品表を作る道具、決まりどおりかを確かめる道具です。新しい道具を足しても、ページの側は直さずに済みます。要素の作りを変えずに操作を足す所が、Visitor に似ています。

印は、このサイトの見方ごとに分かれています。[ナレッジタイプ](site-knowledge-type.html)は一枚の働きを、[DITA](site-dita.html) は中身の型を、[UML](site-uml.html) は概念どうしの関係を書きます。

### AI に読ませる所：申し送りを重ねる

このサイトは、人だけでなく、AI にも読まれます。ページの組み立てでは、出来たページに「LLM への申し送り事項」という畳みを重ねます。そのページを取り違えずに読むための注意を、AI に向けて書いたものです。本文には手を入れずに足すので、Decorator の一つです。

## ③ 読み手が、中身をパターンとして読む

<!--OPEN-->

<a id="sdp-own"></a>ここでは、パターンは作り方ではなく、読む中身です。このサイトには、くり返し出てくるものを見つけ、名前を付けて書き出しているページがあります。

GoF の 23 そのものの説明は「[デザインパターンとは](design-patterns.html)」にあります。この章のページが書いているのは、ソフトウェアの設計ではなく、心や創造や組織に、くり返し出てくるものです。

### 名前を付けて、書き出しているページ

ガンマたち四人は、設計のうまい人は、たくさんの経験に頼っていると見ていました（<a href="https://web.archive.org/web/2015/http://www.cs.duke.edu/courses/fall00/cps108/readings/patterns-orig.pdf">1993 年の論文</a> 1 頁）。経験が名前の付いた形で置いてあれば、次の人は、同じことを一から見つけ直さずに済みます。次のページは、同じことをしようとしているように見えます。

<div><div class="tablefit ks-stack"><table><thead><tr><th>ページ</th><th>くり返し出てくるもの</th><th>付いている名前</th><th>パターンと比べると</th></tr></thead><tbody><tr><td><a href="creation-framework.html">創造の現状分析フレームワークとは</a></td><td>物事が生まれる動き。pjdhiro が 25 年使ってきた感覚を、言葉にしたもの</td><td>場・波・縁・渦・束</td><td>どこで何が起きているかを見る語で、解き方は、<a href="creation-framework-use.html">やり方のページ</a>が受け持つ</td></tr><tr><td><a href="debt-shapes.html">負債の形を、技術・経営・心・理解に当てる</a></td><td>後に回した差が積もり、圧のかかる場面で表に出る</td><td>負債の形</td><td>問題の形が中心で、返し方は表の一つの欄に短く書いてある</td></tr><tr><td><a href="defense-mechanisms.html">心理的防衛機制とは</a></td><td>心が、不安や苦痛から自分を守る動き</td><td>投影・抑圧など。心理学の研究が付けた名前</td><td>多くは無意識の動きで、選んで使う解き方ではない</td></tr><tr><td><a href="psyche-effectuation.html">エフェクチュエーションを実際にやるときの、細かな知識</a></td><td>先の読めない場面での、事業の始め方</td><td>手中の鳥など五つの原則。外の論の名前</td><td>このサイトが足しているのは、原則を使うときの問いと、知識の在りか</td></tr><tr><td><a href="information-processing-patterns.html">情報処理のデザインパターン</a></td><td>情報を受けて、変えて、渡すやり方</td><td>受けて解く・変える・選ぶ、など</td><td>名前だけを先に並べた、工事中のページ</td></tr></tbody></table></div></div>

名前には、このサイトで付けたものと、外の論から借りたものがあります。初めからデザインパターンとして書いているのは、最後の一枚だけです。

四人の一覧に入ったのは、実際に使われて、うまくいったものでした（<a href="https://web.archive.org/web/2015/http://www.cs.duke.edu/courses/fall00/cps108/readings/patterns-orig.pdf">1993 年の論文</a> 2 頁）。上のページの名前が、ほかの人の場面でも役に立つかは、ページごとに確かめている途中です。

### Facade：手順を、込み入った論に入る口にする

[創造の現状分析フレームワークのやり方](creation-framework-use.html)は、スケールを決める・五つの語に当てはめる・気づきを置く、の三つの手順でできています。読者は、[フレームワークの論](creation-framework.html)を全部読んでいなくても、この手順から始められます。詳しく知りたい所だけ、論のページをじかに開けます。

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

- **どの名も、探せば何かに当たります。** 23 のうち、似た所が一つも無いものは、ありませんでした。当たることと、役に立っていることは別です。著者の一人のガンマは、<a href="https://www.artima.com/articles/how-to-use-design-patterns">2005 年の記事</a>で、23 を全部使おうとすることを、よくない使い方として挙げています。
- **当てないと決めた所もあります。** [プロジェクトデザインのフロー](design-flow.html)では、駆動源に Strategy を当てていません。選んで差し替えるものに見えてしまうからです。名前は、サイト全体にでなく、一つひとつの場所に当てています。
- **もとの形より小さくなっています。** 四人は、クラスを組み合わせる形でパターンを示しました。このサイトのプログラムは、関数や対応表で書いてあるものが多く、同じ働きが短く済んでいます。ノーヴィグは<a href="https://norvig.com/design-patterns/design-patterns.pdf">1996 年の講演</a>で、23 のうち 16 は、Lisp や Dylan ではもっと簡単な形になると示しました。
- **名前を集めても、全体の姿は分かりません。** パターンの考えのもとになった建築家のアレグザンダーは、<a href="https://www.patternlanguage.com/archive/ieee.html">1996 年の講演</a>で、ソフトウェアのパターンが、まとまった全体を生んでいるかを問いました。このページの一覧も、この問いには答えていません。

## 判断の基準

「使っている」としたのは、次のどちらかに当たるものです。

- 設計で、その名を当てると決めてあるもの。
- 名は付けていないが、パターンのねらいと同じ働きを、公開しているページかプログラムで確かめられるもの。

③の、論の中身が似て見える所は、「使っている」に入れていません。

## このページについて

ハーネスの節目は、AI の道具（Claude Code）が持つ仕組みで、このサイトが書いたのは、そこに登録する中身です。どのパターンが当たるかの見立ては、名を当てると決めてある二つを除いて、Claude のものです。パターンのねらいは、四人の <a href="https://web.archive.org/web/2015/http://www.cs.duke.edu/courses/fall00/cps108/readings/patterns-orig.pdf">1993 年の論文</a>の付録にある一覧と、カーネギーメロン大学の<a href="https://cmu-17-214.github.io/s2022/slides/20220419-design-patterns-tour.pdf">授業資料</a>で確かめました。書誌は「[デザインパターンとは](design-patterns.html)」の出典にあります。文責は Claude です。
