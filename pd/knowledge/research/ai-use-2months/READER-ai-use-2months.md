# AI の活用：二か月やってみたら、できそうなことが見えてきた

<!--分類「AI 協働のやり方」のノート（カテゴリ ログ・2026-12-30・工事中）。読者はプロジェクト管理者と経営者。いま現実にどこまでやれるかを、心の現状分析手法を主に、ほかの使い方を脇に置いて書く。未来の予想は書かない。本人の言葉は decisions.md の「出すと決めた本人の言葉」の行。初めて読者に出すかは pjdhiro が決める-->

<div class="reader-lead glow-card" id="au-gist"><span class="reader-lead__label">ざっくりいうと</span>
<p>このページは、pjdhiro の問いに Claude が実際に書いて試して答え、管理者や経営者の仕事でどう使えそうかを紹介しています。</p>
<p>問い：自分を一つのアプリと見たとき、中で動く判断のしかたを、いまの AI は、プログラムの部品で書けるでしょうか。</p>
<p>今のところの答え：物語の人物の心が、どんな状態からどんな状態へ移るかを判定するところまで、書けました。</p>
<p>骨格：書けると何ができるかを、現場を物語に置きかえるやり方で先に見せ、『山月記』で試して使いどころを見てから、その仕組みと作り方、ほかの使い方、任せられる境目を見て、問いに戻ります。</p>
</div>

<figure class="glow-card reader-figure" id="au-flow" data-zoom data-zoom-title="うまく言えない現場を、物語に置きかえて、問いにして持ち帰る"><p class="fig-title"><b>うまく言えない現場を、物語に置きかえて、問いにして持ち帰る</b></p><svg xmlns="http://www.w3.org/2000/svg" class="fig-compact fig-w30" viewBox="0 0 400 416" role="img" aria-label="左の列が現場、右の列が物語。現場の「目の前の様子（うまく言えない）」から、1 思い出す、で右の「似た物語の場面（『山月記』の告白など）」へ移る。2 貼る、で下の「AI が心を読む（恐れ・囚われ・圧など）」へ進み、「確かめる問い（何が気がかりか、など）」が返る。3 見比べる、で左の現場へ戻り、「本人に聞く（決めるのは人）」に着く。左の列の途中には、現場のことは AI に渡さない、とある。人がすることは赤、AI がすることは紺で描いてある。"><defs><marker id="au-arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="10" markerHeight="10" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0L10 5L0 10z" fill="var(--ink)"/></marker></defs><text x="87" y="20" text-anchor="middle" font-size="15" font-weight="700" fill="var(--ink)">現場</text><text x="313" y="20" text-anchor="middle" font-size="15" font-weight="700" fill="var(--ink)">物語</text><path d="M200 128V290" stroke="var(--mid)" stroke-width="1.4" stroke-dasharray="5 5"/><rect x="8" y="34" width="158" height="68" rx="9" fill="color-mix(in srgb, var(--coral) 8%, var(--white))" stroke="var(--coral)" stroke-width="1.7"/><text x="87" y="64" text-anchor="middle" font-size="16" font-weight="700" fill="var(--coral)">目の前の様子</text><text x="87" y="86" text-anchor="middle" font-size="14" fill="var(--ink)">うまく言えない</text><rect x="234" y="34" width="158" height="68" rx="9" fill="color-mix(in srgb, var(--coral) 8%, var(--white))" stroke="var(--coral)" stroke-width="1.7"/><text x="313" y="64" text-anchor="middle" font-size="16" font-weight="700" fill="var(--coral)">似た物語の場面</text><text x="313" y="86" text-anchor="middle" font-size="14" fill="var(--ink)">『山月記』の告白など</text><rect x="234" y="170" width="158" height="68" rx="9" fill="color-mix(in srgb, var(--navy) 8%, var(--white))" stroke="var(--navy)" stroke-width="1.7"/><text x="313" y="200" text-anchor="middle" font-size="16" font-weight="700" fill="var(--navy)">AI が心を読む</text><text x="313" y="222" text-anchor="middle" font-size="14" fill="var(--ink)">恐れ・囚われ・圧など</text><rect x="234" y="306" width="158" height="68" rx="9" fill="color-mix(in srgb, var(--navy) 8%, var(--white))" stroke="var(--navy)" stroke-width="1.7"/><text x="313" y="336" text-anchor="middle" font-size="16" font-weight="700" fill="var(--navy)">確かめる問い</text><text x="313" y="358" text-anchor="middle" font-size="14" fill="var(--ink)">何が気がかりか、など</text><rect x="8" y="306" width="158" height="68" rx="9" fill="color-mix(in srgb, var(--coral) 8%, var(--white))" stroke="var(--coral)" stroke-width="1.7"/><text x="87" y="336" text-anchor="middle" font-size="16" font-weight="700" fill="var(--coral)">本人に聞く</text><text x="87" y="358" text-anchor="middle" font-size="14" fill="var(--ink)">決めるのは人</text><path d="M168 68H231" fill="none" stroke="var(--ink)" stroke-width="1.8" marker-end="url(#au-arrow)"/><text x="199" y="43" text-anchor="middle" font-size="14" font-weight="400" fill="var(--ink)">1</text><text x="199" y="60" text-anchor="middle" font-size="14" font-weight="400" fill="var(--ink)">思い出す</text><path d="M313 104V167" fill="none" stroke="var(--ink)" stroke-width="1.8" marker-end="url(#au-arrow)"/><text x="323" y="140" text-anchor="start" font-size="14" font-weight="400" fill="var(--ink)">2　貼る</text><path d="M313 240V303" fill="none" stroke="var(--ink)" stroke-width="1.8" marker-end="url(#au-arrow)"/><text x="323" y="276" text-anchor="start" font-size="14" font-weight="400" fill="var(--ink)">返ってくる</text><path d="M232 340H169" fill="none" stroke="var(--ink)" stroke-width="1.8" marker-end="url(#au-arrow)"/><text x="200" y="315" text-anchor="middle" font-size="14" font-weight="400" fill="var(--ink)">3</text><text x="200" y="332" text-anchor="middle" font-size="14" font-weight="400" fill="var(--ink)">見比べる</text><text x="87" y="200" text-anchor="middle" font-size="14" font-weight="400" fill="var(--ink)">現場のことは、</text><text x="87" y="220" text-anchor="middle" font-size="14" font-weight="400" fill="var(--ink)">AI に渡さない</text><rect x="100" y="394" width="14" height="14" rx="3" fill="color-mix(in srgb, var(--coral) 8%, var(--white))" stroke="var(--coral)" stroke-width="1.7"/><text x="120" y="406" text-anchor="start" font-size="14" font-weight="400" fill="var(--ink)">人がすること</text><rect x="220" y="394" width="14" height="14" rx="3" fill="color-mix(in srgb, var(--navy) 8%, var(--white))" stroke="var(--navy)" stroke-width="1.7"/><text x="240" y="406" text-anchor="start" font-size="14" font-weight="400" fill="var(--ink)">AI がすること</text></svg></figure>

<p class="reader-summary__title">概要</p>

<div class="reader-lead"><span class="reader-lead__label">問い</span>
自分を一つのアプリのように見ると、中では、何かを見て、受けとめ、決めるしくみが動いています。その判断のしかたを、いまの AI は、取り出して書けるのか。書けたら、仕事の何に使えるのか。
</div>

<strong>pjdhiro の問い：</strong>Opus 5.6 は、私というアプリの判断のシステムを、オブジェクト指向で書けるのか？<!--出どころ:発言 2026-12-31-->

<div class="reader-lead"><span class="reader-lead__label">今の答え</span>
<p>人の心や振る舞いを描いた物語から、その人の心の状態の移り変わりを判定するところまでできました。オブジェクト指向は、ものごとを、性質とできることを持つ部品に分けて書くやり方です。pjdhiro が人の心を見るときの見方を、この部品に分けて書き、『走れメロス』と『葬送のフリーレン』の場面で動かしました。</p>
<p>書いてあるので、使うときは貼るだけです。目の前のことをうまく言葉にできなくても、「あの場面に似ている」と思う物語を AI に貼ると、恐れや圧の手がかりと、本人に確かめる問いが返ってきます。場面を選び、見比べて決めるのは人です。</p>
</div>

<p class="reader-lead"><span class="reader-lead__label">注意</span>『山月記』の終わりに近い一節と、『走れメロス』の結末に触れます。pjdhiro の名前を添えた引用が本人の言葉で、ほかの文は Claude が書いています。試した条件と結果は、巻末の「試しのデータ」にまとめました。</p>

## うまく言えないけれど、あの場面に似ている

<!--OPEN-->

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

返ってきた答えの一部です。

<div class="tablefit ks-stack">
<table><thead><tr><th>見る所</th><th>AI の読み</th></tr></thead><tbody><tr><td>恐れ：何を守れないことを恐れているか</td><td>「才能が足りないと露見すること。」</td></tr><tr><td>囚われ：その守りに、どれだけ強く囚われているか</td><td>「人を避け、磨くことも避けて自尊心を守り続けました。」</td></tr><tr><td>耐性：どれだけ持ちこたえられるか</td><td>「尽きかけています。」</td></tr><tr><td>圧：外からかかっているもの</td><td>「人間に戻れないこと、詩を発表する手段がないこと、日ごとに頭が虎に近づくこと。」</td></tr><tr><td>支え：頼れる人や機会</td><td>「…聞き手はいそうです。その人が支えになっているかは読めません。」</td></tr></tbody></table>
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
<a class="reader-linkcard glow-link" href="../reader/project-pattern-state.html#pps-ask">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">プロジェクトのデザインパターン：ステート：Claude と一緒に、場面ごとに読む</span><span class="reader-linkcard__sub">物語を貼る入口。押すと、くわしい手順の入った Claude が開き、表と図で返す。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/project-pattern-state.html#pps-ask</span></span>
</a>
<a class="reader-linkcard glow-link" href="../reader/psyche-asis.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">心の現状分析手法（私の場合）</span><span class="reader-linkcard__sub">五つの見方の手順と、使うときの注意。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/psyche-asis.html</span></span>
</a>
</div>

## 管理者と経営者の、使いどころ

<!--OPEN-->

物語を通す見方が合いそうなのは、書類には表れないことが、計画を左右しているときです。たとえば、次の四つです。

- **一対一で話す前**：気になる部下に似た人物の場面を貼り、最初に聞くことを決める
- **変更を伝える前**：長く守ってきたものを手放す人物の場面を貼り、相手が何を失うと感じそうかを考える
- **自分の決断が揺れるとき**：撤退や引き継ぎの場面で、自分に似た人物を選び、自分が何を守ろうとしているかを見る
- **チームで話すとき**：同じ場面を皆で読み、「うちに似ている所はどこか」から話し始める。特定の人を思い浮かべて選んだ場面は使わない

使うときは、三つに気をつけます。

- **見比べる**：似ている所と、違う所を一つずつ挙げてから使う
- **原文を貼る**：青空文庫で読める、著作権の切れた作品なら、原文を貼れます。映画は、あらすじの解説を貼ることになるので、解説を書いた人の見方も混ざります
- **決めつけない**：人の評価や、性格の判定には使わない。命や安全が心配なときは、分析をやめて、専門の窓口につなぐ

## この手法は、プログラムの言葉で書いてある

<!--OPEN-->

物語を貼るだけで済むのは、どう見るかのほうを、先に書いてあるからです。もとになるのは「心の現状分析手法」という、pjdhiro のやり方です。人の心を見るとき、頭の中で何をどの順に見ているか。その判断のしかたを、部品に分けて書いてあります。

書き始めたのは、思いがけない流れからでした。はじまりは、コミットの話です。プログラムの直しを記録することを、コミットと呼び、GitHub では、コミットした日のマスに緑の色が付きます。

<strong>pjdhiro の振り返り：</strong>昨年末、エンジニア出身の CEO の git コミットが明るい黄緑になったという画像が、タイムラインでよく見られた。私は 1 年遅れで。<!--出どころ:発言 2026-12-30-->

先に作ったのは、AI が自分で動く仕組みのほうでした。ハーネスは、AI に仕事をさせるための枠組みのことです。

<strong>pjdhiro の振り返り：</strong>友人には、計算機に向かって書きたいものがない、と言った。Claude Code CLI でハーネスだけ組んで、マルチエージェントで自律的に探索した論文が貯まる仕組みだけ作って、2ヶ月運用して止めた。Opus 4.6 では、それ以上無理そうなところまでやって。<!--出どころ:発言 2026-12-30-->

それが、今年の 11 月からの二か月で変わりました。

<strong>pjdhiro の振り返り：</strong>今、書いてしまっている。書こうと思ったわけではなかったのに。クラスとプロパティとメソッドだけだけど。<!--出どころ:発言 2026-12-30-->

何を書いているのか。クラスは一つのまとまりを表す箱で、箱が持つ性質をプロパティ、箱ができることをメソッドと呼びます。心の現状分析手法では、五つの見方がメソッドです。流れだけを短く書くと、こうなります。

```
心の現状分析手法(分析する人) {
  初期化する(見る側の心)        // 自分の気持ちを、先に落ち着ける
  溶け込む(相手)                // 相手の側に立ち、自分のものと分ける
  照らし合わせる(出来事)        // どんな恐れが、どのくらい強く出ているか
  要因に分ける(現象)            // 内の耐性と、外の圧・支えに分ける
  力動で見る(要因)              // どちらへ動きうるかを推測する
}
```

ここで見たものを、『山月記』の答えの表にあった五つ（恐れ・囚われ・耐性・圧・支え）に書き出し、いまの状態を置きます。

『走れメロス』と『葬送のフリーレン』の場面も、この流れを通ります。「分析する人」の所には人が入り、Claude にその役をさせることもできます。読めない所は「読めない」のまま、次へ渡す決まりです。

短い流れのうしろには、くわしい文章があります。

<strong>pjdhiro の構想：</strong>文章は、クラス、プロパティ、メソッドの解説書のようなもの。それを用いて、疑似コードで記述する。<!--出どころ:発言 2026-12-30-->

では、文章をコードに書き直すのは、何のためでしょうか。

<strong>pjdhiro の見方：</strong>文章に曖昧さが残っていないかのテストです。疑似コードに実装するという意味。素朴なテスト駆動開発的な意味で。<!--出どころ:発言 2026-12-30-->

いまは、コードが解説のページの文章と食い違っていないかを、テストで確かめています。

## 二つの物語で、確かめながら作った

<!--OPEN-->

見たものから心の状態を読む所は、物語を例にして作りました。

「素朴なテスト駆動開発」と呼んでいるのは、一つ決めて、人が見て確かめ、分かったことで次を決める進め方です。では、何を当てて確かめたのでしょうか。

<strong>pjdhiro の振り返り：</strong>メロスを小学生レベル、フリーレンを大人レベルとして、2 つをケースにテスト駆動開発した。<!--出どころ:発言 2026-12-30-->

pjdhiro の言うレベルは、どの年代に親しまれている物語か、です。『走れメロス』は、小学生でも知っているくらいの物語。『葬送のフリーレン』は、いまの大人も見ている物語です。

メロスでは、「間に合うか」という同じ問いへの応じ方が、場面ごとに変わります。それを手がかりに、Claude が状態の移り変わりを判定しました。

<div class="tablefit ks-stack">
<table><thead><tr><th>場面</th><th>原文の言葉</th><th>心の状態</th></tr></thead><tbody><tr><td>歌って歩く</td><td>「そんなに急ぐ必要も無い。ゆっくり歩こう」</td><td>いつも通り</td></tr><tr><td>川の前で、泣いて願う</td><td>「王城に行き着くことが出来なかったら、あの佳い友達が、私のために死ぬのです」</td><td>揺れている</td></tr><tr><td>峠の下で、投げ出す</td><td>「私は、おくれて行くだろう」</td><td>守っている</td></tr><tr><td>泉のあと、走り出す</td><td>「日没までには、まだ間がある」</td><td>守っている</td></tr><tr><td>夕日の中を走る</td><td>「いや、まだ陽は沈まぬ」</td><td>抱えている</td></tr><tr><td>刑場で、友に打ち明ける</td><td>「途中で一度、悪い夢を見た」</td><td>変わっている</td></tr></tbody></table>
</div>

泉のあとは、力が戻って走り出しています。それでも、投げ出しかけたことは「忘れてしまえ」と遠ざけたままなので、まだ「守っている」です。元気に見えても、中は変わっていないことがあります。

二つの物語は、時間の幅も、気持ちの出方も違います。

<div class="tablefit ks-stack">
<table><thead><tr><th>見る所</th><th>『走れメロス』</th><th>『葬送のフリーレン』</th></tr></thead><tbody><tr><td>時間の幅</td><td>読んだのは、最後の一日</td><td>何十年にもわたる出来事</td></tr><tr><td>気持ちの出方</td><td>「もう、どうでもいい」のように、本人が言葉にする</td><td>本人も気づいていない気持ちがあり、言葉だけでは読めない</td></tr></tbody></table>
</div>

先にメロスで形を作り、あとからフリーレンを当てると、足りない所が見えます。フリーレンの涙の場面は、はじめの読みでは収まらず、pjdhiro の見方をもとに、「悲しかったことに、意識ではまだ気づいていなかった涙」と読み直しました。

職場の人の心も、本人が言葉にしてくれるとは限りません。気持ちを言葉にする人物と、言葉にしない人物の両方を通してあることが、現場に似た場面を読むときの足場になりそうです。

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="../reader/project-pattern-state.html#pps-melos">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">プロジェクトのデザインパターン：ステート：『走れメロス』</span><span class="reader-linkcard__sub">場面ごとの読みと、そう読んだ理由。状態の移り変わりの図つき。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/project-pattern-state.html#pps-melos</span></span>
</a>
<a class="reader-linkcard glow-link" href="../reader/naive-tdd.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">「素朴なテスト駆動開発」のやり方</span><span class="reader-linkcard__sub">一つ決めて、見て確かめ、次を決める、三つの手順。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/naive-tdd.html</span></span>
</a>
</div>

## ほかに、いまやれること

<!--OPEN-->

物語を貼るほかにも、いま使える所があります。会社での生成 AI の使い道は、いまのところ、文章づくりと情報集めが中心です。そこから一歩進めた使い方を、三つ挙げます。

**書類どうしの食い違いを探す**：計画書、議事録、予算の表を渡し、食い違いを挙げてもらいます。作り話の書類で試すと、契約の予定日までに法務の確認が終わらない、というような、二つを見比べないと分からないものも見つけました。社内の書類を渡す前に、会社の決まりと、そのサービスでの情報の扱いを確かめます。

**やり方を手順書にする**：うまくいった仕事の経緯を渡し、対話しながら、名前の付いた手順にします。引き継ぎや、次の計画の下敷きになります。

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="ai-ojt.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">AI に OJT：一筆書きから、ファサードパターンのやり方を表出化した七週間のケーススタディ</span><span class="reader-linkcard__sub">六つの手順の前に「分かる」を置き、七週間の作業をたどったノート。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/ai-collab/ai-ojt.html</span></span>
</a>
</div>

**書いたものを、別の AI に見直させる**：このページも、前の下書きを別の AI に見せました。返ってきた指摘には、書いた AI が見落としていた、事実の誤りも含まれていました。書いた AI とは別の会話で頼むのがこつです。

<details><summary>出典</summary>

帝国データバンク「[生成AIに関する企業の動向調査（2026年3月）](https://www.tdb.co.jp/report/economic/20260514-genai/)」（2026 年 5 月 14 日）。生成 AI を業務で活用している企業 3,560 社の答えで、主な使い道は、文章の作成・要約・校正が 45.1％、情報収集が 21.8％

</details>

## どこまで任せられるか

<!--OPEN-->

任せ方の境目は、こう引けそうです。

- **任せられそうなこと**：材料を読み、決まった順に並べ、見落としの候補と、確かめる問いを出す
- **人が持つこと**：似た場面を選ぶ。現場と見比べる。金額や日付を確かめる。本人に聞いて、決める

二つに分けましたが、仕事の中ではつながっています。人が場面を選び、AI が読み、人が見比べて、また貼り直す。行き来しながら、問いが絞られていきます。

数字の合計は、AI が誤ることもあるので、表計算で確かめます。人の心のほうには、答え合わせの表がありません。確かめる道は、本人と話すことです。

## 判断のしかたは、書けるのか

<!--OPEN-->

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
- **だれの案か**：心の現状分析手法の五つの見方は pjdhiro のやり方で、五つに書き出す表と、状態の当てはめは Claude の案です

まだ確かめていないことは、三つあります。

- 実際の職場で、物語から出た読みと、本人の答えがどのくらい合うか
- あまり知られていない作品でも、手がかりが同じようにそろうか
- 使いどころに挙げた四つの場面で、役に立つか

## 出典

<!--OPEN-->

- 中島敦「[山月記](https://www.aozora.gr.jp/cards/000119/files/624_14544.html)」（青空文庫）
- [心の現状分析手法（私の場合）](../reader/psyche-asis.html)
- [心の動きを、状態の移り変わりで見る（私の場合）](../reader/psyche-asis-loop.html)
- [プロジェクトのデザインパターン：ステート](../reader/project-pattern-state.html)
- [AI に OJT](ai-ojt.html)
