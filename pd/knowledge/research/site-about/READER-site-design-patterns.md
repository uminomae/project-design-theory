# このサイトを、デザインパターンにつなぐ

<div class="reader-lead glow-card" id="sdp-gist"><span class="reader-lead__label">ざっくりいうと</span>
<p>このページは、pjdhiro の問いに Claude がページとプログラムを調べて答え、デザインパターンとこのサイトをつなぎ、パターンの名前でこのサイトの作りを読み替えています。</p>
<p>問い：このサイトで、デザインパターンはどこでどのように使われているのでしょうか。</p>
<p>今のところの答え：書き手はコンテンツの整理とプログラムの二つで使い、読者は、心や創造にくり返し出てくるものと、プロジェクトの進め方を設計する手順を、名前の付いた形で読めます。</p>
<p>骨格：23 の一覧を先に置き、混ざりやすい三つの視点の見分け方を例でたどってから、コンテンツの整理・プログラム・論とやり方の順に実物を見て、収まらない所へ進みます。</p>
</div>

デザインパターンそのものの説明と来歴は、別のページにあります。

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="design-patterns.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">デザインパターンとは</span><span class="reader-linkcard__sub">くり返し出会う設計の問題と、その解き方の組に、名前を付けたもの。定義・言われ方・来歴</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/design-patterns.html</span></span>
</a>
<a class="reader-linkcard glow-link" href="site-architecture.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">ページの種類の目次</span><span class="reader-linkcard__sub">ページの種類と、このサイトをいくつかの見方で読むページへ案内します</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/site-architecture.html</span></span>
</a>
</div>

<p class="reader-summary__title">概要</p>

<p class="reader-lead"><span class="reader-lead__label">問い</span>このサイトで、デザインパターンはどこでどのように使われているのでしょうか。</p>

<div class="reader-lead"><span class="reader-lead__label">今の答え</span>
<p>デザインパターンは、くり返し出会う設計の問題と、その解き方の組に、名前を付けたものです。ここでは、ガンマたち四人がまとめた 23 のパターンを、このサイトに当てました。</p>
<p>このサイトでは、デザインパターンの話が三つ重なっています。書き手がコンテンツをどう整理するかという、ナレッジマネジメントの話。書き手がページの画面と仕組みを書く、コーディングの話。読者が、このサイトをデザインパターンの本のように引く話です。章も、この三つに分けています。</p>
<p>設計で名を当てているのは、目次の Facade と、一般の概念や外の論をつなぐ Adapter の二つです。ほかは、困りごとを一つずつ解いたあとで見ると、パターンと同じ形になっていたものです。</p>
<p>名前が分かると、このサイトの作りを、ソフトウェアで知られた形を手がかりに読めます。</p>
</div>

## 23 のパターンの一覧

<!--OPEN-->

23 のパターンを、三つの視点で並べます。誰が、何をするために使うかの違いです。

<div><div class="tablefit ks-stack"><table><thead><tr><th>視点</th><th>誰が、何をするか</th><th>例</th></tr></thead><tbody><tr><td><b>① コンテンツの整理</b></td><td>書き手が、ページを分けて、つなぐ</td><td><a href="shelf-mind.html">心の動きの目次</a></td></tr><tr><td><b>② プログラム</b></td><td>書き手が、原稿をページにして届ける仕組みを作る</td><td>図を描く道具、検査の窓口</td></tr><tr><td><b>③ 論とやり方</b></td><td>読者が、書いてあることを持って帰り、自分の場面で使う</td><td><a href="design-flow.html">プロジェクトデザインのフローの目次</a></td></tr></tbody></table></div></div>

<div><p>23 のうち、使っているものが 21、一部だけ重なるものが 2 です。パターンの名は下の説明へ、事例はその箇所へつながります。プログラムへのリンクは、2026 年 12 月 24 日の版の、その行を開きます。</p></div>

### 使っている 21

<div><p>一つのパターンを、さまざまな箇所で使っています。たとえば Facade と Strategy は、三つの視点のどれにもあります。欄の終わりの「違う所」は、パターンの定義と違う所です。</p><p>Facade と、①の Adapter は、設計で名を当てると決めてあるものです。ほかは、名は当てていませんが、同じ形で動いています。</p></div>

<!--UML:interface デザインパターンを、このサイトに当てる-->
<div><div class="tablefit ks-stack cases four"><table><thead><tr><th>パターン（ねらい）</th><th>① コンテンツの整理</th><th>② プログラム</th><th>③ 論とやり方</th></tr></thead><tbody><tr><td><a href="#facadeたくさんのページに一つの入口を付ける">Facade</a>（込み入った中身に、一つの入口を付ける）</td><td>目次：<a href="shelf-mind.html">心の動き</a>・<a href="shelf-ai-society.html">AI 社会</a>・<a href="site-architecture.html">ページの種類</a><br>AI への入口：<a href="https://uminomae.github.io/project-design-theory/llms.txt">llms.txt</a><br>違う所：道を示すまで。読み進めるのは読者</td><td>六十ほどの検査を、一度に動かす<a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/scripts/check.sh#L15-L19">窓口</a></td><td>やり方：<a href="project-pattern-facade.html">プロジェクトのデザインパターン：ファサード</a><br>成果事例：<a href="design-flow.html#図の読み方">プロジェクトデザインのフロー</a></td></tr><tr><td><a href="#adapter一般の概念や外の論をこのサイトで扱えるようにつなぐ">Adapter</a>（口の合わないものを、求める口に変える）</td><td>外の論をつなぐ：<a href="mintzberg-schools.html">ミンツバーグの学派</a>・<a href="peirce-love-abduction.html">パースの創造的な愛</a><br>語をつなぐ：<a href="debt-shapes.html">負債の形</a>・<a href="intrinsic-motivation-misreadings.html">内発的動機の誤解</a></td><td>八つの検索先の返事を、<a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/scripts/find_source.py#L427-L433">一つの形</a>に直す</td><td>やり方：<a href="project-pattern-adapter.html">プロジェクトのデザインパターン：アダプター</a><br>借りた構造を、自分の問いにつなぐ：<a href="fundamental-theorem-of-algebra-analogy.html#式の登場人物を仮に当てる">方程式の答えと自己</a>・<a href="analogy.html#類推は仮説をどこで生むか">熱と引力</a><br>違う所：出てきた答えは、確かめるまで推測</td></tr><tr><td><a href="#composite目次も一枚のページ">Composite</a>（部分と全体を、同じように扱う）</td><td>目次の中の目次：<a href="abilities.html">能力の目次</a> → <a href="cognitive-abilities.html">頭脳の能力の目次</a><br>どちらも一枚と数える<a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/pd/pages.json#L5-L17">部品表</a><br>違う所：一枚が、いくつもの目次に入る</td><td>—</td><td>—</td></tr><tr><td><a href="#strategy同じサイトを読む見方をいくつか用意する">Strategy</a>（やり方を、取り替えられる部品にする）</td><td>このサイトを読む見方：<a href="site-c4.html">C4</a>・<a href="site-uml.html">UML</a>・<a href="site-dita.html">DITA</a><br>違う所：書き手でなく、読者が選ぶ</td><td>図の名前から描き方を引く<a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/pd/src/reader-microworlds.js#L2081-L2100">対応表</a>。例：<a href="euler-formula.html#同じ数を掛け続けると回り続けることがある">回り続ける点</a><br>背景の描き方を、使う人の機械に合わせて<a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/pd/src/bootstrap/shaders.js#L42-L52">選ぶ所</a></td><td>照らし合わせの二つのやり方：<a href="psyche-asis.html#九つの型--九つのレベル--81-の状況">エニアグラム</a>と<a href="psyche-asis.html#簡易版として--発達の段階を見る">発達の段階</a><br>違う所：書き手でなく、読者が選ぶ</td></tr><tr><td><a href="#observer言語が変わったことをみんなに知らせる">Observer</a>（一つが変わったら、見ているものへ知らせる）</td><td>—</td><td><a href="../ks/">欠損駆動思考</a>の言語の切り替え：<a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/ks/src/i18n.js#L91-L93">合図を出す所</a>と<a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/ks/src/main/page-language.js#L68">聞く所</a><br>AI の作業の節目：<a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/.claude/settings.json#L33-L40">始まり</a>・<a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/.claude/settings.json#L66-L78">道具を使う前</a><br>違う所：聞く相手は、前もって決まっている</td><td>—</td></tr><tr><td><a href="#ハーネスai-と作業するときの決まりと道具">Command</a>（頼みごとを物にして、溜めたり記録したりする）</td><td>—</td><td>窓を開く命令を<a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/cs/src/reports/index.js#L189-L199">登録する所</a>と<a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/cs/src/reports/generic-history.js#L213-L228">呼ぶ所</a><br>ChatGPT への頼みごとを、<a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/scripts/ask-chatgpt.sh#L103-L107">番号の付いたファイル</a>に残す<br>節目に<a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/.claude/settings.json#L38-L39">動かす命令</a>を書いておく<br>違う所：取り消しはしない</td><td>読者が持ち帰って Claude に貼る、<a href="stages-screener.html#claude-で再現する">頼む文</a><br>違う所：命令は、ふつうの文</td></tr><tr><td><a href="#chain-of-responsibility押されたリンクを受け持てる係に渡す">Chain of Responsibility</a>（受け持てる相手に当たるまで、順に渡す）</td><td>—</td><td>押されたリンクを、<a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/pd/src/reader-peek.js#L380-L406">小窓の係</a>が先に見る。受け持てなければ、<a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/pd/src/reader-flow.js#L69-L78">移動の係</a>へ渡る<br>違う所：順に渡すのは、ブラウザの仕組み</td><td>—</td></tr><tr><td><a href="#mediator窓の開け閉めを一つの係に集める">Mediator</a>（物どうしのやりとりを、一つの仲立ちに集める）</td><td>—</td><td>HOME の窓を預かる<a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/pd/src/app/modal-router.js#L4">係</a>。例：<a href="../index.html?about=">概要の窓</a><br>週のレビューの<a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/.claude/skills/weekly-review/SKILL.md?plain=1#L10-L16">司令塔</a><br>違う所：仲立ちに仕事が集まる</td><td>—</td></tr><tr><td><a href="#背景の絵骨格は共通で部品を差し替える">Template Method</a>（手順の骨格を決め、一部の段を下位に任せる）</td><td>「〜とは」のページの様式：<a href="debt.html">負債とは</a>・<a href="uml.html">UML とは</a><br>違う所：部品の並びを決めた形</td><td>背景の絵の<a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/cs/src/scene/core.js#L336-L369">骨格</a>。絵柄ごとの段は<a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/cs/src/scene/scene-hold.js#L762-L772">差し替え</a><br>レビュー役に渡す<a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/.claude/skills/weekly-review/reviewer-common.md?plain=1#L1-L7">共通の決まり</a>。持ち場だけを入れ替える<br>違う所：継承でなく、関数や文書を渡す</td><td>四つの見方に、<a href="fear-stages-personality.html#四つの見方に恐れから同じ三つの問いを当てる">同じ三つの問い</a>を同じ順で当てる<br>違う所：答えるのは読者</td></tr><tr><td><a href="#ページの印visitor-で読み方を足していく">Visitor</a>（要素の作りを変えずに、新しい操作を足す）</td><td>—</td><td>ページの印を読んで回る：<a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/pd/scripts/uml_form_marks.py#L509-L528">図を描く</a>・<a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/pd/scripts/uml_form_marks.py#L540">性質を書き出す</a>・<a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/pd/scripts/uml_alt.py#L36">図を文にする</a>・<a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/scripts/check-uml-marks.py#L81">確かめる</a><br>違う所：ページは読まれるだけ</td><td>—</td></tr><tr><td><a href="#proxy押したときに初めて取りに行く">Proxy</a>（本物の代わりに立ち、要るときにつなぐ）</td><td>—</td><td>ほかのページの一節を開く小窓：<a href="mind-state-words.html#言葉ごとの受け取られ方">段階の特徴を開くリンク</a><br>押されて初めて<a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/pd/src/reader-peek.js#L272-L281">読みに行く所</a><br>違う所：一節だけを見せる</td><td>—</td></tr><tr><td><a href="#decorator出来たページに一つずつ重ねる">Decorator</a>（元を変えずに、外から機能を足す）</td><td>—</td><td>ページに順に重ねる<a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/pd/scripts/build-reader-lp.py#L2786-L2789">四つの係</a><br>重なったもの：<a href="debt.html#db-gist">概要の枠</a>・<a href="psyche-asis.html#llm-handover">AI への申し送り</a><br>違う所：読者は外せない</td><td>—</td></tr><tr><td><a href="#builder同じ手順で違うページを組み立てる">Builder</a>（組み立ての手順と、出来上がりの姿を分ける）</td><td>—</td><td><a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/pd/scripts/build-reader-lp.py#L2584">同じ手順</a>に、<a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/pd/scripts/build-reader-lp.py#L70">ページごとの材料</a>を渡す。できたもの：<a href="debt.html">負債とは</a>・<a href="euler-formula.html">オイラーの式とは</a><br>違う所：組み立てる係は一つ</td><td>—</td></tr><tr><td><a href="#singleton窓を一つだけ作りみんなで使う">Singleton</a>（一つだけ作り、みんなで使う）</td><td>—</td><td>概要の小窓を、<a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/pd/src/ui/page-summary.js#L88-L102">一つだけ作る所</a>。使う所：リンクカードの「概要」と、<a href="design-flow.html">プロジェクトデザインのフロー</a>の<a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/pd/src/ui/design-flow.js#L211">図のリンク</a><br>図の拡大の窓を、<a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/pd/src/reader-peek.js#L429-L431">一つだけ作る所</a><br>違う所：一つなのは、開いているページの中だけ</td><td>—</td></tr><tr><td><a href="#interpreter一行の印を読み解いて図にする">Interpreter</a>（小さな言語の文法を決め、文を読み解く）</td><td>—</td><td>印の<a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/pd/scripts/uml_class_marks.py#L44">書き方</a>と<a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/pd/scripts/uml_class_marks.py#L89">読み解く所</a>。描けた図：<a href="debt.html#fig-debt-definition">負債の定義</a><br>違う所：文の中に文は入らない</td><td>—</td></tr><tr><td><a href="#prototype元の一節を写して手を加える">Prototype</a>（見本を複製し、手を加えて作る）</td><td><a href="site-game-world.html#ゲームワールドモデルで読む">ゲームワールドモデル</a>と<a href="site-grimoire.html#魔導書で読む">魔導書</a>の図。元の図を写し、箱の名を替える<br>違う所：箱の名のほかは変えない</td><td>一節を<a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/pd/src/reader-import.js#L59-L64">写して番号を外す所</a><br>カメラを<a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/ks/src/main/bootstrap.js#L46-L52">写して、別の場面で使う所</a><br>写しが出る所：<a href="creation-framework-use.html#2-五つの語に当てはめる--いまどの段か">五つの語の説明</a><br>違う所：写す働きは、ブラウザと 3D の部品のもの</td><td>—</td></tr><tr><td><a href="#memento前に開いていた窓へ戻る">Memento</a>（ある時の状態を取っておき、後で戻す）</td><td>—</td><td>HOME で「戻る」を押したときに<a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/pd/src/app/modal-router.js#L380-L390">窓を戻す所</a><br>背景の設定を<a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/cs/src/main-graphic-mode-runtime.js#L18-L20">取っておく所</a>と<a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/cs/src/main-bootstrap.js#L41-L44">戻す所</a><br>枝がぶつかったら<a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/scripts/sync-develop.sh#L94-L104">始める前に戻す所</a><br>違う所：住所は誰でも読める。枝の控えは Git が持つ</td><td>—</td></tr><tr><td><a href="#iterator棚に戻らずに次へ進む">Iterator</a>（中の作りを見せずに、順にたどらせる）</td><td>—</td><td>ページの終わりの「前へ・次へ」：<a href="abilities.html#能力を見る">能力の目次</a>の下<br>ページの中身を、木の作りを知らなくても<a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/scripts/page-index.py#L95-L99">順に取り出す所</a><br>前後を<a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/pd/scripts/build-reader-lp.py#L3000-L3012">棚から取り出す所</a><br>違う所：棚に載るページだけ</td><td>—</td></tr><tr><td><a href="#背景の絵骨格は共通で部品を差し替える">Bridge</a>（抽象と実装を離し、別々に変えられるようにする）</td><td>名前は一つ、中身はいくつもの論：<a href="debt.html#負債はこれまでどう言われてきたか">負債</a>・<a href="intrinsic-motivation.html#内発的動機はこれまでどう言われてきたか">内発的動機</a><br>違う所：一つをつながず、並べて見せる</td><td>絵の使い方（<a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/cs/src/main-bootstrap.js#L56-L72">本体の画面</a>・<a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/cs/src/graphics-entry.js#L37-L59">ページへの埋め込み</a>）と、<a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/cs/src/scene-module-loader.js#L5-L13">三つの絵柄</a>を離す。埋め込んだ例：<a href="../cs/reader/wave-vortex.html">渦のページ</a><br>違う所：クラスでなく、同じ名の関数でつなぐ</td><td>—</td></tr><tr><td><a href="#背景の絵骨格は共通で部品を差し替える">Factory Method</a>（何を作るかの判断を、下位に任せる）</td><td>—</td><td>骨格が<a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/cs/src/scene/core.js#L357">流れの絵を頼む所</a>。作るのは絵柄の側（<a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/cs/src/scene/scene.js#L335-L353">一つめ</a>・<a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/cs/src/scene/scene-hold.js#L113-L214">二つめ</a>）<br>違う所：継承でなく、関数を渡す</td><td>—</td></tr><tr><td><a href="#背景の絵骨格は共通で部品を差し替える">Abstract Factory</a>（組になる部品を、そろえて作る）</td><td>—</td><td>絵柄ごとに、星・点・流れを作る関数を<a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/cs/src/scene/core.js#L104-L116">組で受け取る所</a>。渡す組：<a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/cs/src/scene/scene.js#L926-L935">一つめ</a>・<a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/cs/src/scene/scene-hold.js#L762-L772">二つめ</a><br>違う所：工場のクラスは無く、関数の組</td><td>—</td></tr></tbody></table></div></div>

<!--FIGURE:site-design-patterns-uml-->

### 一部だけ重なる 2

<div><p>同じ所はありますが、「使っている」と言うと、取り違えやすいものです。</p><div class="tablefit ks-stack cases four"><table><thead><tr><th>パターン（ねらい）</th><th>① コンテンツの整理</th><th>② プログラム</th><th>③ 論とやり方</th></tr></thead><tbody><tr><td><a href="#論の中身が23-のパターンと似て見える所">State</a>（中の状態が変わると、振る舞いも変わる）</td><td>—</td><td>点検の<a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/.githooks/pre-commit#L27-L44">印の有無と古さ</a>で、門の答えが変わる<br>違う所：一つの門の中で確かめる</td><td><a href="creation-framework.html#五つの語と当てはめるときの見極め">創造の5段階</a>。どの語で見えるかで、問いが変わる<br>違う所：五つは、同時に起きているようにも見える<br><a href="#sdp-state">恐れと囚われの状態遷移モデル</a>。同じ問いへの応じ方が、心の状態で変わる<br>違う所：心は、決めたとおりには移らない</td></tr><tr><td>Flyweight（共有して、たくさんの細かな物を支える）</td><td>一か所に書いた<a href="stage-descriptions.html#stage-features">段階の特徴</a>を、<a href="debt.html#段階によってどう受け取られうるか">負債とは</a>などから呼ぶ<br>違う所：ねらいは、食い違いを防ぐこと</td><td>一枚の図の中で、<a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/pd/scripts/uml_trunk.py#L401-L402">矢じりの形</a>を一度だけ書き、どの線からも<a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/pd/scripts/uml_trunk.py#L366">呼ぶ</a><br>違う所：数が少なく、軽くなるかは測っていない</td><td>—</td></tr></tbody></table></div></div>

## 混ざりやすい、三つの視点

<!--OPEN-->

<a id="sdp-views"></a>一覧の三つの欄は、混ざりやすいものです。見分け方を、つながりのある二枚のページでたどります。「[負債の形とは](shape-of-debt.html)」と、「[技術・経営・心・理解の負債を、負債の形につなぐ](debt-shapes.html)」です。この二枚ができるまでを、順にたどります。

### 分けて、つなぐ（①）

はじめは、一枚のページに、二つの話が入っていました。「後に回した差が積もり、圧のかかる場面で表に出る」という形の話と、技術・経営・心などの五つの論が、それぞれ何と言っているかの話です。混ざっていると、形だけを知りたい人も、五つの論を全部読むことになります。

そこで、形の話を「負債の形とは」に分けました。

分けただけでは、形と五つの論のつながりが切れます。しかも、五つの論は、使う言葉が違います。技術の論は「利息」と言い、心の論は「固着」と言います。そのままでは並べられません。

そこで、もう一枚の「当てる」ページが、間に入ります。「どこに積もるか」「いつ表に出るか」といった同じ欄を用意し、それぞれの論の言葉を、その欄に入れ直します。

<div><div class="tablefit ks-stack"><table><thead><tr><th>同じ欄</th><th>技術の論の言葉</th><th>心の論の言葉</th></tr></thead><tbody><tr><td>どう積もるか</td><td>ずれたコードに使う時間が、利息になる</td><td>満たされない欲求が、引き留める</td></tr><tr><td>いつ表に出るか</td><td>量が過ぎて、手に負えなくなったとき</td><td>ストレスの下で、前の段階へ戻るとき</td></tr></tbody></table></div></div>

口の形が違うものの間に入り、つながるようにする。これが、デザインパターンの Adapter の考え方です。形のページも、[自我の発達段階とは](developmental-stages.html)のような論のページも、相手に合わせて書き換えずに済みます。

ここで整理しているのは、コンテンツの置き場所とつなぎ方です。溜まった知識を、要る人が見つけて使えるように整える、ナレッジマネジメントの話です。これが①です。

### 切り取って、持って帰ってもらう（③）

分けて残った「負債の形とは」には、読者に持って帰ってもらいたいものだけがあります。

そのために、このページは、一つの職に二人を置いた会社の例から、会社の事情を外しています。残るのは、「何を先に得たか」「何を後に回したか」「いつ表に出るか」「どう返すか」といった問いと、「負債の形」という名前です。

会社の話のままなら、ほかの場面では使いにくいままです。形だけになっていれば、たとえば、自分のプロジェクトで決めごとを先送りにしたときに、「これは負債の形かもしれない」と気づけます。

くり返し起きることを切り取り、名前を付けて、人に渡す。デザインパターンの本がしていることと、よく似ています。パターンの形をしているのは、ページの置き方ではなく、書いてあることのほうです。これが③です。

### 原稿を、ページにして届ける（②）

ここまでで決まったのは、何をどこに書くかです。書いたものは、まだ文字だけの原稿（md）で、読者が開くページ（HTML）になっていません。

原稿がページになるまでには、組み立てのプログラムと、AI と作業するときの決まりと道具（ハーネス）が働きます。「負債の形とは」では、次の順でした。

<div><div class="tablefit ks-stack"><table><thead><tr><th>順</th><th>「負債の形とは」で起きること</th><th>同じ形のパターン</th></tr></thead><tbody><tr><td>1</td><td>原稿に置いた「始まり」「成り行き」「返し方」の三行の印を読み解き、冒頭の図を描く</td><td>Interpreter</td></tr><tr><td>2</td><td>原稿とひな形を渡すと、ほかのページと同じ手順で、ページができる</td><td>Builder</td></tr><tr><td>3</td><td>出来たページに、概要の枠などを重ねる</td><td>Decorator</td></tr><tr><td>4</td><td>窓口を一つ呼ぶと、リンク切れなどの検査が、まとめて動く</td><td>Facade</td></tr><tr><td>5</td><td>記録する前に、三つの門が順に確かめる</td><td>当たるものは無い</td></tr></tbody></table></div></div>

この手順は、ページに負債の話が書いてあっても、心の話が書いてあっても変わりません。中身ではなく、プログラムの部品とその働き方の話です。コーディングの話で、これが②です。

### 三つを、並べる

三つの視点を、この二枚に当てると、次のようになります。

<div><div class="tablefit cols-2 ks-stack"><table><thead><tr><th>視点</th><th>この二枚では</th></tr></thead><tbody><tr><td><b>① コンテンツの整理</b></td><td>形の話を分け、<a href="debt-shapes.html">当てるページ</a>が五つの論とつなぐ</td></tr><tr><td><b>② プログラム</b></td><td>印から図を描き、組み立て、確かめる</td></tr><tr><td><b>③ 論とやり方</b></td><td><a href="shape-of-debt.html">負債の形</a>という名前と、問いを持って帰る</td></tr></tbody></table></div></div>

このサイトは、プロジェクトの設計の仕方を伝えるガイドで、そのガイドも設計されています。設計の仕方のガイドを設計しているので、「設計」や「パターン」が、作る側の話にも、書いてあることの話にも出てきます。

### ①と③の境界線

いちばん混ざりやすいのは、①と③です。どちらも、プログラムではなく、ページの話だからです。

境界線は、**このサイトを離れても使えるか**に引きます。

<div><div class="tablefit ks-stack"><table><thead><tr><th></th><th>① コンテンツの整理</th><th>③ 論とやり方</th></tr></thead><tbody><tr><td>パターンの形をしているもの</td><td>置き方と、つなぎ方</td><td>書いてあること</td></tr><tr><td>使う人</td><td>書き手。このサイトを整理するのに使う</td><td>読者。自分のプロジェクトで使う</td></tr><tr><td>サイトを離れると</td><td>残らない。並べるページが無ければ、目次は働かない</td><td>残る。覚えておけば、ほかの場面で使える</td></tr><tr><td>Facade の例</td><td><a href="shelf-mind.html">心の動きの目次</a>。たくさんのページへの入口</td><td><a href="design-flow.html#図の読み方">プロジェクトデザインのフロー</a>。込み入った営みへの入口</td></tr></tbody></table></div></div>

同じ Facade でも、目次はこのサイトの中でだけ入口になり、フローは、読者が自分のプロジェクトを見るときにも入口になります。

負債の形を別のページに分けたのも、この線に沿っています。分けていないページでは、一枚が①と③の両方に当たることもあります。

## ① 書き手が、コンテンツを整理するために使う

<!--OPEN-->

コンテンツをどう整理するか、というナレッジマネジメントの話です。ここでは、パターンの形をしているのは、プログラムではなくページの役割です。このサイトには二百を超える読み物があり、どのページに何を受け持たせるかを、書き手が決めています。

### Facade：たくさんのページに、一つの入口を付ける

読みたいことは決まっていても、どのページにあるかは、初めての読者には分かりません。[心の動きの目次](shelf-mind.html)のような目次は、並べるページと、なぜそこへ行くかを書き、中身は先のページに任せます。

中のページをじかに開けることも、Facade と同じです。違うのは、目次が道を示すまでで、その先を読み進めるのが読者だという所です。

入口は、AI に向けても置いています。[llms.txt](https://uminomae.github.io/project-design-theory/llms.txt) は、このサイトが何で、どのページから読むとよいかを、AI が読みやすい一つの文書にまとめたものです。

### Adapter：一般の概念や外の論を、このサイトで扱えるようにつなぐ

一般の概念や外の論は、このサイトの見方に合わせて作られたものではないので、そのままでは、このサイトの話の中で使えません。アダプタのページは、元の概念には手を入れず、このサイトでの解釈と、ほかの概念との関連を結び付けます。このページも、その一枚です。

<div><div class="tablefit ks-stack"><table><thead><tr><th>Adapter の役</th><th>このサイトでは</th><th>例</th></tr></thead><tbody><tr><td>使う側（Client）</td><td>このサイトの論とページ</td><td>Love駆動開発と、創造の流れ</td></tr><tr><td>求める口（Target）</td><td>このサイトの切り口</td><td>何に動かされ、創造の流れのどこを見ているか</td></tr><tr><td>元のもの（Adaptee）</td><td>一般の概念や、外の論。書き換えない</td><td>ミンツバーグの十の学派</td></tr><tr><td>つなぐもの（Adapter）</td><td>解釈と関連を結び付けるページ</td><td><a href="mintzberg-schools.html">ミンツバーグの学派のページ</a></td></tr></tbody></table></div></div>

### Strategy：同じサイトを読む見方を、いくつか用意する

「このサイトは、どんな作りか」という同じ問いに、[C4 モデル](site-c4.html)・[UML](site-uml.html)・[DITA](site-dita.html) などの見方で答えるページを、別々に用意しています。「[ページの種類の目次](site-architecture.html)」という目次が見方を並べ、読者は、知りたいことに合うものを選べます。見方を替えても、読んでいるサイトは同じです。

### Composite：目次も、一枚のページ

このサイトの作りを UML のクラス図で描くと、目次は「ページの一種」で、しかも「ページを束ねるもの」になります（「[このサイトを、UML につなぐ](site-uml.html)」）。部分と全体を同じ種類の物として扱うのは、Composite の図と同じ形です。

このため、目次の中に目次を入れられます。目次「[能力の目次](abilities.html)」の中には、目次「[頭脳の能力の目次](cognitive-abilities.html)」が入っています。検索やページの部品表は、目次も中身のページも、同じ一枚として扱います。

フォルダーの入れ子と違い、一枚のページは、いくつもの目次に入ります。

### Bridge と、一般の語のページ

[心理的防衛機制とは](defense-mechanisms.html)のような一般の語のページは、語は名前だけで、その中身はさまざまな論にある、という見方で書いています。名前と中身を別々に置く所が、抽象と実装を離す Bridge に似ています。

Bridge は、動くときに実装を一つつなぎます。一般の語のページは、いくつもの論を並べて見せ、どれか一つを正解としてつなぐことはしません。役がそろった Bridge は、②の「[背景の絵](#背景の絵骨格は共通で部品を差し替える)」にあります。

### Prototype：元の図を写して、名前を替える

「[ゲームワールドモデルの名前で読む](site-game-world.html#ゲームワールドモデルで読む)」の図は、一から描いたものではありません。ページの種類の図を写し、箱の名前だけを、世界地図や攻略法に置き換えています。形と数は元の図のままなので、二つを見比べると、どの名がどの種類に当たるかが分かります。

## ② 書き手が、サイトのプログラムを書くために使う

<!--OPEN-->

コーディングの話です。ここでは、パターンの形をしているのは、プログラムの部品です。ページに何が書いてあるかには関わりません。GoF の本が見ていたソフトウェアの設計に、いちばん近い使い方です。

プログラムは、働く場所で四つに分かれます。

<div><div class="tablefit ks-stack"><table><thead><tr><th>働く場所</th><th>何をするか</th><th>見えるパターン</th></tr></thead><tbody><tr><td>画面と組み立て</td><td>原稿からページを作り、開いたページを動かす</td><td>Builder・Decorator・Proxy・Prototype・Singleton・Strategy・Mediator・Memento・Observer・Iterator・Command・Chain of Responsibility・Template Method・Factory Method・Abstract Factory・Bridge</td></tr><tr><td>ハーネス</td><td>AI と作業するときの、決まりと道具</td><td>Observer・Command・Facade・Adapter・Mediator・Template Method・Memento</td></tr><tr><td>ページの印</td><td>ページが何の種類で、何を言っているかを、機械が読める形で持つ</td><td>Interpreter・Visitor</td></tr><tr><td>AI に読ませる所</td><td>ページを読みに来た AI に、読み方を伝える</td><td>Decorator</td></tr></tbody></table></div></div>

どれも、初めからパターンを選んで書いたものではなく、名は後から当てています。

働く場所ごとに、代表を一つずつ見ていきます。画面と組み立ての、ほかのパターンは、章の終わりに畳んであります。

### Builder：同じ手順で、違うページを組み立てる

一枚ごとに原稿とひな形を渡すと、同じ手順でページができます。頭の帯や目次の決まりを変えるときは、手順の側を直して作り直せば、どのページにもそろって入ります。

### ハーネス：AI と作業するときの、決まりと道具

このサイトは、AI（Claude）と一緒に作っています。頼むたびに同じ注意を言わなくても済むように、決まりと道具を、AI の作業のまわりに組んであります。この組み合わせを、ここではハーネスと呼びます。

**節目に動く：Observer と Command**

AI の作業には、始める・道具を使う・終える、という節目があります。[設定](https://github.com/uminomae/project-design-theory/blob/main/.claude/settings.json)には、どの節目に何を動かすかが書いてあります。節目が来ると合図が出て、登録してある道具が動きます。ここが Observer です。

登録してあるのは、動かす命令そのものです。合図を出す側は、中で何をするのかを知らずに動かします。頼みごとを物として渡す Command の形です。

**順に確かめる：三つの門**

直した中身を記録（commit）する前に、三つの門が順に見ます。公開してよい中身か、pjdhiro の言葉に出どころが付いているか、公開ページの点検を済ませたか、です。引っかかった門が、そこで止めます。

Chain of Responsibility に似て見えますが、ねらいが違います。Chain は、受け持てる相手を一人探します。三つの門は、全部を通ることを求めます。

<details><summary>詳しく — ハーネスで見える、ほかの五つ（Facade・Adapter・Command・Mediator と Template Method・Memento）</summary>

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

</details>

### ページの印：Visitor で、読み方を足していく

どのページにも、種類・文責・状態などの印が付いています。題の隣の小さな i を押すと、その一部が見えます。語の意味や、ほかの語とのつながりも、原稿に印で書いてあります。

印を読んで回る道具は、いくつもあります。図を描く道具、図の説明を文にする道具、部品表を作る道具、決まりどおりかを確かめる道具です。新しい道具を足しても、ページの側は直さずに済みます。要素の作りを変えずに操作を足す所が、Visitor に似ています。

印は、このサイトの見方ごとに分かれています。[ナレッジタイプ](site-knowledge-type.html)は一枚の働きを、[DITA](site-dita.html) は中身の型を、[UML](site-uml.html) は概念どうしの関係を書きます。

### AI に読ませる所：申し送りを重ねる

このサイトは、人だけでなく、AI にも読まれます。ページの組み立てでは、出来たページに「LLM への申し送り事項」という畳みを重ねます。そのページを取り違えずに読むための注意を、AI に向けて書いたものです。本文には手を入れずに足すので、Decorator の一つです。

### 画面と組み立ての、ほかのパターン

どこで何をしているかは、[一覧の表](#使っている-21)にあります。ここには、それぞれがどう動いているかを書いています。

<details><summary>詳しく — ページを組み立てる所（Decorator・Interpreter）</summary>

### Decorator：出来たページに、一つずつ重ねる

組み立ての仕上げでは、出来たページを受け取り、何かを足して返す係が続けて働きます。概要の枠、LLM への申し送り、前後の案内が、順に重なります。どれも「ページを受けて、ページを返す」形なので、続けて重ねられます。

### Interpreter：一行の印を読み解いて、図にする

「〜とは」のページにある定義の図は、手で描いていません。原稿に「この語には、こういう性質がある」という決まった書き方の一行を置くと、プログラムがそれを読み解いて図にします。文章を直すときに、図の材料も同じ場所で直せます。

</details>

<details><summary>詳しく — 画面を動かす所（Proxy から Chain of Responsibility までの九つ）</summary>

### Proxy：押したときに、初めて取りに行く

[心の状態で誤解される言葉の目次](mind-state-words.html)には、ほかのページの一節を小窓で開くリンクがたくさんあります。全部を先に読み込むと、ページは重くなります。小窓は、押されたときに初めて相手のページを読みに行き、そのページを開いているあいだは、二度目から取り直しません。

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

### Chain of Responsibility：押されたリンクを、受け持てる係に渡す

このサイトのページ内リンクには、小窓で開くものと、その場所へ移るものがあります。リンクが押されると、小窓の係が先に見ます。小窓で開けるものなら、そこで受け持って終わります。開けないものは、移動の係へ渡ります。

リンクを置く側は、どちらの係が受け持つかを気にせずに済みます。

</details>

<details><summary>詳しく — 背景の絵（四つが重なる所）</summary>

### 背景の絵：骨格は共通で、部品を差し替える

[創造の探索](../cs/)の背景では、星や流れの絵が動いています。絵柄はいくつかあり、そのうち二つは、同じ骨格から作られています。ここには、四つのパターンが重なっています。

<div><div class="tablefit ks-stack"><table><thead><tr><th>していること</th><th>同じ形のパターン</th></tr></thead><tbody><tr><td>場面を作り、星を置き、流れを足す、という順は共通。中の段は、絵柄ごとに差し替える</td><td>Template Method</td></tr><tr><td>「流れの絵を作る」とだけ頼み、何を作るかは絵柄の側が決める</td><td>Factory Method</td></tr><tr><td>星・点・流れを作る関数を、絵柄ごとに組で渡す。組の中では、見た目がそろう</td><td>Abstract Factory</td></tr><tr><td>絵の使い方（大きな背景にする、<a href="../cs/reader/wave-vortex.html">ページの中に埋め込む</a>）と、絵柄を、別々に変えられる</td><td>Bridge</td></tr></tbody></table></div></div>

四人の本では、クラスの継承を使って段を任せる形が多く出てきます。ここでは、関数を渡して任せています。

</details>

## ③ 読み手が、論とやり方をパターンとして読む

<!--OPEN-->

<a id="sdp-own"></a>ここで見るのは、ページの作り方ではなく、ページに書いてある論とやり方です。このサイトには、くり返し出てくるものを見つけ、名前を付けて書き出しているページがあります。

GoF の 23 そのものの説明は「[デザインパターンとは](design-patterns.html)」にあります。この章のページが書いているのは、ソフトウェアの設計ではなく、心や創造、組織やプロジェクトに、くり返し出てくるものです。

### 名前を付けて、書き出しているページ

ガンマたち四人は、設計のうまい人は、たくさんの経験に頼っていると見ていました（<a href="https://web.archive.org/web/2015/http://www.cs.duke.edu/courses/fall00/cps108/readings/patterns-orig.pdf">1993 年の論文</a> 1 頁）。経験が名前の付いた形で置いてあれば、次の人は、同じことを一から見つけ直さずに済みます。次のページは、同じことをしようとしているように見えます。

<div><div class="tablefit ks-stack"><table><thead><tr><th>ページ</th><th>くり返し出てくるもの</th><th>付いている名前</th><th>パターンと比べると</th></tr></thead><tbody><tr><td><a href="project-pattern-adapter.html">プロジェクトのデザインパターン：アダプター</a></td><td>言葉や見方の違う人や知識が、そのままではつながらない</td><td>アダプター。GoF の名前</td><td>場面と手順を、例と並べて書いている。ソフトウェアの部品でなく、人が行う</td></tr><tr><td><a href="project-pattern-facade.html">プロジェクトのデザインパターン：ファサード</a></td><td>中が込み入っていて、初めての人が、どこから見ればよいか分からない</td><td>ファサード。GoF の名前</td><td>アダプターと同じ。入口になるのは、いくつかの言葉を並べた目次</td></tr><tr><td><a href="creation-framework.html">創造の現状分析フレームワークとは</a></td><td>物事が生まれる動き。pjdhiro が 25 年使ってきた感覚を、言葉にしたもの</td><td>場・波・縁・渦・束</td><td>どこで何が起きているかを見る語で、解き方は、<a href="creation-framework-use.html">やり方のページ</a>が受け持つ</td></tr><tr><td><a href="shape-of-debt.html">負債の形とは</a></td><td>後に回した差が積もり、圧のかかる場面で表に出る</td><td>負債の形</td><td>場面・成り行き・返し方を、例と並べて書いている。中心は問題の形で、返し方は短い</td></tr><tr><td><a href="defense-mechanisms.html">心理的防衛機制とは</a></td><td>心が、不安や苦痛から自分を守る動き</td><td>投影・抑圧など。心理学の研究が付けた名前</td><td>多くは無意識の動きで、選んで使う解き方ではない</td></tr><tr><td><a href="psyche-effectuation.html">エフェクチュエーションを実際にやるときの、細かな知識</a></td><td>先の読めない場面での、事業の始め方</td><td>手中の鳥など五つの原則。外の論の名前</td><td>このサイトが足しているのは、原則を使うときの問いと、知識の在りか</td></tr><tr><td><a href="information-processing-patterns.html">情報処理のデザインパターン</a></td><td>情報を受けて、変えて、渡すやり方</td><td>受けて解く・変える・選ぶ、など</td><td>名前だけを先に並べた、工事中のページ</td></tr></tbody></table></div></div>

名前には、このサイトで付けたものと、外の論から借りたものがあります。初めからデザインパターンとして書いているのは、上の二枚と、最後の一枚です。

四人の一覧に入ったのは、実際に使われて、うまくいったものでした（<a href="https://web.archive.org/web/2015/http://www.cs.duke.edu/courses/fall00/cps108/readings/patterns-orig.pdf">1993 年の論文</a> 2 頁）。上のページの名前が、ほかの人の場面でも役に立つかは、ページごとに確かめている途中です。

### Facade：込み入った営みを、四つの語で見渡す

「[プロジェクトデザインのフロー](design-flow.html)」は、プロジェクトの中で同時に起きていることを、現状を分析する・構想する・設計する・実行する、の四つの語で見渡せる一枚の図にしています。読者は、中を全部知らなくても、自分のプロジェクトがいまどこにあるかを、この四つの語で見始められます。

こうした入口を、プロジェクトで作る手順は「[プロジェクトのデザインパターン：ファサード](project-pattern-facade.html)」にあります。

### Adapter：借りた構造を、自分の問いにつなぐ

「[代数学の基本定理から、構造の類似を考える](fundamental-theorem-of-algebra-analogy.html#式の登場人物を仮に当てる)」は、数学の構造を借りて、手持ちの言葉だけでは考えにくい問いを考えるページです。間に対応の表を置く所が、Adapter に当たります。プログラムの Adapter と違い、出てきた答えは、確かめるまで推測です。

対応の表を、プロジェクトで作る手順は「[プロジェクトのデザインパターン：アダプター](project-pattern-adapter.html)」にあります。

### State：人と、いまの状態を、分けて書く

<a id="sdp-state"></a>同じ人が、同じことに、昨日と今日で別人のように応じることがあります。「[恐れと囚われの状態遷移モデルとは](state-loop.html)」（工事中）は、その変わり方を性格にせず、State の書き方を借りて、変わりにくい「人」と、入れ替わる「いまの状態」に分けて書いています。

State のねらいを、大学の授業の資料は、中の状態が変わったときに振る舞いを変えられるようにすること、と説明しています。外からは、別の種類のものに変わったように見えます。例に挙がるのは、通信のつながりです。つながっているときと、閉じているときとで、同じ「開く」「閉じる」への応じ方が違います（<a href="https://cmu-17-214.github.io/s2022/slides/20220419-design-patterns-tour.pdf">カーネギーメロン大学の資料</a> 95・97 枚目）。

別の大学の資料は、うれしさを三つ挙げています。直しやすく保てること、長い場合分けが減ること、状態の移り方が見えるようになることです（<a href="https://www.cs.up.ac.za/cs/lmarshall/TDP/2014/Notes/L10_State.pdf">プレトリア大学の資料</a> 4 頁）。

心の動きでは、変わりにくい「人」の中に、入れ替わる「いまの状態」を入れます。『走れメロス』の、くり返し出てくる問いで描くと、次のようになります。

<figure class="glow-card reader-figure" data-zoom data-zoom-title="人と、いまの状態を分ける"><img class="fig-compact fig-w30" src="../assets/img/project-pattern-state-idea.svg" alt="同じ問い「間に合うか」が、メロスに届く。メロスの中には、いまの状態を入れる枠が一つある。枠には、いつも通り・守っている、などの状態のどれかが入る。いつも通りのときは「ゆっくり歩こう」、守っているときは「おくれて行くだろう」と応じる。" width="640" height="470" loading="lazy"><figcaption>人は同じまま、枠に入る状態が入れ替わります。同じ問いへの応じ方が、状態ごとに変わります。</figcaption></figure>

ソフトウェアの言葉は、次のように読み替えています。

<div><div class="tablefit ks-stack"><table><thead><tr><th>ソフトウェアの State</th><th>心の動きでは</th></tr></thead><tbody>
<tr><td>持ち主と、状態を、別々に書く</td><td>人と、いまの状態を、別々に書く</td></tr>
<tr><td>同じ呼びかけに、状態ごとに違う応じ方をする</td><td>同じ問いや出来事に、状態ごとに違う応じ方をする</td></tr>
<tr><td>別の種類のものに変わったように見える</td><td>別人のように見える</td></tr>
<tr><td>次の状態への移り方を、はっきり書く</td><td>何が変わって移ったかを書く。分からない所は空ける</td></tr>
<tr><td>ある時の状態は、一つ</td><td>二つの状態の間にいることがある。どちら寄りかを書く</td></tr>
<tr><td>移すのは、書いたプログラム</td><td>本人が決めても、周りが命じても、そのとおりには移らない。周りや体の条件が変わったときに、起きうる</td></tr>
</tbody></table></div></div>

最後の行は、二つがいちばん違う所です。プログラムは、決めたとおりに移ります。心は、条件がそろっても移らないことがあります。ソフトウェアでは、次の状態を決めるのは、持ち主の側でも、状態の側でもよいとされています（<a href="https://www.cs.up.ac.za/cs/lmarshall/TDP/2014/Notes/L10_State.pdf">プレトリア大学の資料</a> 5〜6 頁）。心では、どちらか片方には置ききれず、人と環境の間で起きる、と置いています。

形がよく似た Strategy は、同じ目当てに届くやり方を差し替えます（<a href="https://www.cs.up.ac.za/cs/lmarshall/TDP/2014/Notes/L10_State.pdf">プレトリア大学の資料</a> 7 頁）。State では、状態が次の状態へ移っていきます（<a href="https://cmu-17-214.github.io/s2022/slides/20220419-design-patterns-tour.pdf">カーネギーメロン大学の資料</a> 96 枚目）。やり方を選ぶ話なら Strategy、応じ方が変わってしまう話なら State が合います。

自分で図に描く手順は「[心の動きを、図に描く六つの手順](psyche-asis-loop.html#pal-draw)」（工事中）に、物語に当てた例は「[二つの物語で、心の状態の移り変わりを見る](state-loop-cases.html)」（工事中）にあります。

### Strategy：同じ目的の、いくつかのやり方を読む

やり方のページには、章の中で代わりのやり方を示している所があります。[心の現状分析手法](psyche-asis.html)の、照らし合わせる章には、エニアグラムを使うやり方と、簡易版として発達の段階を見るやり方が並んでいます。読者は、手元の材料に合うほうを選べます。

### Template Method：同じ問いを、同じ順で当てる

[恐れから、四つの見方をつなぐページ](fear-stages-personality.html#四つの見方に恐れから同じ三つの問いを当てる)では、何を恐れるか・どう守るか・守りが重いと何が見えるか、の三つの問いを、四つの見方に同じ順で当てています。問いの順は決まっていて、答えは見方ごとに違います。読者は、ほかの見方にも同じ順で問いを当てられます。

### Command：頼みごとを、文にして持ち帰る

[ものの見方の広さスクリーナー](stages-screener.html#claude-で再現する)には、Claude に貼る文があります。質問の出し方と採点の決まりが、一つの文にまとまっています。読者は、それを持ち帰り、好きなときに Claude に渡せます。

### 論の中身が、23 のパターンと似て見える所

創造の5段階には、GoF のパターンと似た形があります。似ている所があるだけで、パターンを使って作ったものではありません。

**State と、創造の5段階**

[創造の現状分析フレームワーク](creation-framework.html)は、物事を、場・波・縁・渦・束の五つの語で見ます。どの語で見えるかによって立てる問いが変わる所は、状態によって振る舞いが変わる State に似ています。

ただし、State では、ある時の状態は一つです。五つの段は、段階を踏んでいるようにも、同時に起きているようにも見えます。State の図で描けるのは、段階を踏んでいるように見える側だけです。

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

ハーネスの節目は、AI の道具（Claude Code）が持つ仕組みで、このサイトが書いたのは、そこに登録する中身です。どのパターンが当たるかの見立ては、名を当てると決めてある二つを除いて、Claude のものです。パターンのねらいは、四人の <a href="https://web.archive.org/web/2015/http://www.cs.duke.edu/courses/fall00/cps108/readings/patterns-orig.pdf">1993 年の論文</a>の付録にある一覧と、カーネギーメロン大学の<a href="https://cmu-17-214.github.io/s2022/slides/20220419-design-patterns-tour.pdf">授業資料</a>で確かめました。State のうれしさと、Strategy との違いは、プレトリア大学の<a href="https://www.cs.up.ac.za/cs/lmarshall/TDP/2014/Notes/L10_State.pdf">授業資料</a>（Marshall・Pieterse、2014）でも確かめました。書誌は「[デザインパターンとは](design-patterns.html)」の出典にあります。文責は Claude です。
