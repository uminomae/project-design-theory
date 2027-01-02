# このサイトを、DITA につなぐ

<div class="reader-lead glow-card" id="sdita-gist"><span class="reader-lead__label">ざっくりいうと</span>
<p>このページは、Claude が自分で、DITA とこのサイトをつなぎ、DITA の型の言葉で、このサイトの一枚ごとの中身の形を読み替えています。</p>
<p>問い：このサイトの一枚の中身は、どんな形で書かれているのでしょうか。</p>
<p>今のところの答え：語の説明・原典の訳・問いの探りの型が多く、どれも DITA の元の型からこのサイト向けに足した型です。</p>
<p>骨格：型ごとの数から始め、DITA の型をこのサイトに当てる読み替えと収まらない所を置き、判断の基準と一枚ごとの当てはめへ進みます。</p>
</div>

このページは、このサイトのページの種類を、外の物差しで見るページの一つです。DITA そのものの説明と、ページの種類の全体は、別のページにあります。

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="dita.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">DITA とは</span><span class="reader-linkcard__sub">OASIS が仕様を出している、技術文書を型を持つ topic に分けて書く仕組みを、DITA 1.3 の本文で定義します</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/dita.html</span></span>
</a>
<a class="reader-linkcard glow-link" href="site-architecture.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">ページの種類の目次</span><span class="reader-linkcard__sub">ページの種類と、C4・UML・DITA で描いた構造を、四つの見方のページへ案内します</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/site-architecture.html</span></span>
</a>
</div>

<p class="reader-summary__title">概要</p>

<p class="reader-lead"><span class="reader-lead__label">問い</span>このサイトの一枚の中身は、どんな形で書かれているのでしょうか。</p>

<div class="reader-lead"><span class="reader-lead__label">今の答え</span>
<p><!--DITA-LEAD--></p>
<p>多い型は、どれも DITA の元の型から特殊化して、このサイト向けに足した十二の型の一つです（章「読み替え：DITA の型を、このサイトに当てる」）。</p>
</div>

## 型ごとの数

<!--OPEN-->

<div><p>公開ページの一枚ずつに主の型を一つ当て、元の型ごとに、足した型の数を棒で並べました。型は各ページの head（画面に出ない、ページの頭の部分）の印に書いてあり、図と表はその印から作っています。</p></div>

<details id="sdita-i-fig" data-peek hidden><summary>DITA の図の読み方</summary>

上の四つが DITA の元の型で、下に並べたのが、そこから特殊化して足した型です。棒の長さがページの数です。glossgroup は、DITA にもとからある型を、そのまま使っています。その他は、どの足した型にも当たらない残りです。数は、各ページの head に書いた型の印から、作り直すたびに数えています。数える範囲は pd・cs・as・ks・blog の日本語の公開ページで、枚数は図の下の一行にあります。種類の外のページは入れず、英語版は日本語版と同じ型なので数えていません。

</details>

<p><b>DITA の図</b> <a class="info-i" href="#sdita-i-fig" aria-label="DITA の図の読み方について"></a></p>

<div><figure data-zoom data-zoom-title="DITA の図"><!--DITA-FIGURE--></figure></div>

<div><!--DITA-COUNT--><p>語の説明（pdTerm）・原典の訳（pdTranslation）・問いの探り（pdInquiry）が多く、どの足した型にも当たらないその他（元の型のまま）は少数です。</p></div>

## 読み替え：DITA の型を、このサイトに当てる

<!--OPEN-->

<div><p>DITA は、ふつうの技術文書を書くための型の組です。このサイトでは、一枚のページを何と読むかを先に決め、そのうえで元の型を使い、型を足しました。</p></div>

### このサイトでの読み

<div><p>上の数は、次のように読み替えて当てました。当てはめはすべてこの読みの上に立ちます。</p><div class="tablefit ks-stack"><table><tr><th>問い</th><th>この見方での読み</th></tr><tr><td>何のシステムか</td><td>サイトの公開ページを、<b>技術文書の集まり</b>と読む。DITA の部品で、一枚の中身がどんな型で、どんな骨組みかを描く</td></tr><tr><td>一枚のページは何か</td><td><b>型を持つ topic をいくつか束ねて、一枚に出したもの</b>。topic は、題があり、それだけで分かる情報の最小の単位</td></tr><tr><td>型は何で決めるか</td><td>一枚に一つ、<b>主の型</b>を当てる。中に別の型の節があれば「内側の topic」として書く。決め方は、下の「判断の基準」</td></tr><tr><td>どんな型があるか</td><td>元の型（concept＝概念・reference＝調べる表や一覧・task＝手順・map＝並べて束ねる）と、そこから特殊化して足した pd の型（pdTerm・pdInquiry・pdGuideMap など）。特殊化は、元の型の意味を受け継いだまま、元の型の中の場所に名を付け直して、型を足すこと</td></tr><tr><td>型を足す決まり</td><td>件数の多い群を特殊化して切り出す（下の「型をどこまで足したか」）</td></tr><tr><td>対象は何か</td><td>四つの探究と blog の、日本語の公開ページ。英語版と、種類の外（転送など）は数えない。型は各ページの head の印（<code>pd-dita-type</code>）に、根拠は隣の印（<code>pd-dita-note</code>）に書く。詳しくは、下の「判断の基準」</td></tr><tr><td>描かないもの</td><td>ファイルの関係や、どこで動くか（UML・C4 が受け持つ）。HTML を DITA の XML に書き換えはしない</td></tr></table></div></div>

### 元の型

<div><p>DITA の元の型を、このサイトでは次のように使いました。型ごとの定義と原文は、概念ページの「<a href="dita.html#型ごとの定義">型ごとの定義</a>」にあります。</p><div class="tablefit ks-stack"><table><tr><th>元の型</th><th>このサイトで</th></tr><tr><td><code>topic</code></td><td>ページの型には使っていない</td></tr><tr><td><code>concept</code></td><td>pdTerm・pdInquiry・pdRecord・pdSurvey・pdExplainer の元。どの足した型にも当たらない残り（その他）にも使う</td></tr><tr><td><code>reference</code></td><td>pdTranslation・pdCatalog・pdFrameworkMap・pdQuickReference の元。その他にも使う</td></tr><tr><td><code>general task</code></td><td>pdPractice の元。どの足した型にも当たらない残り（その他）にも使う</td></tr><tr><td><code>task（strict）</code></td><td>使っていない。順の決まった手順だけのページは無い</td></tr><tr><td><code>troubleshooting</code></td><td>基準には置くが、当たるページは今は無い</td></tr><tr><td><code>glossentry</code></td><td>ページの型には使っていない</td></tr><tr><td><code>glossgroup</code></td><td>複数の語を一つずつ定義する並びのページに、そのまま当てる</td></tr><tr><td><code>map</code></td><td>pdGuideMap・pdSiteGuide の元</td></tr></table></div></div>

### 足した型

<div><p>元の型から特殊化して、このサイト向けに次の十二の型を足しました。</p></div>

<!--UML:interface DITA の型を、このサイトに当てる-->
<div><div class="tablefit ks-stack"><table><tr><th>型</th><th>元の型</th><th>定義</th><th>持つ部分（元の型の中の場所）</th><th>見本</th></tr><tr><td><code>pdGuideMap</code></td><td>map</td><td>案内の文を持つ目次。ページを並べて、どこへ進むかを案内する</td><td>案内の文（概要の concept を @chunk で一枚に入れる）・棚の見出し（topichead）・ページへの項（topicref）</td><td>HOME</td></tr><tr><td><code>pdSiteGuide</code></td><td>map</td><td>このサイトそのものの説明と案内</td><td>説明の段（concept）・案内の段（topichead と topicref）。外の物差しでこのサイトを説明するページは、物差しの説明（concept）と一枚ごとの当てはめ（reference）を内側の topic に持つ</td><td>このサイトについて</td></tr><tr><td><code>pdTerm</code></td><td>concept</td><td>一つの語を、このサイトでの意味で説明する概念ページ</td><td>使われ方・語の由来・一旦の定義・照らし合わせ・事実とたとえ・保持論点。一行の定義は、「一旦の定義」の節を glossentry と読む</td><td>負債とは</td></tr><tr><td><code>pdInquiry</code></td><td>concept</td><td>問いを立て、仮説を組み直しながら探る読み物</td><td>問い・仮説・組み直し・仮説の一覧。部ごとに入れ子の topic にする（型は concept のまま）</td><td>ジュリア</td></tr><tr><td><code>pdPractice</code></td><td>general task</td><td>やり方のページ。一つの場面で当てうるやり方を、順を決めずに書く</td><td>場面（context）・見方ややり方（steps-informal と節）・次へ（postreq）</td><td>心の現状分析手法</td></tr><tr><td><code>pdTranslation</code></td><td>reference</td><td>原典の段ごとの原文と訳の対と、訳注</td><td>段ごとの原文と訳の対（@xml:lang で分ける）・脚注。本人の解釈は別の concept にして一枚に入れる</td><td>パースの訳</td></tr><tr><td><code>pdRecord</code></td><td>concept</td><td>起きたことや調べの経緯を、時の順にたどる記録</td><td>時期ごとの節（section）・ふり返り</td><td>私というアプリを、読めるようにした一年</td></tr><tr><td><code>pdSurvey</code></td><td>concept</td><td>研究の見方を二つ以上の章に分けて並べ、並べて見えることをまとめる調べ</td><td>見方ごとの章（section）・並べて見えること・原典と、読む順</td><td>能力とは：思考を動かす構えと体力</td></tr><tr><td><code>pdExplainer</code></td><td>concept</td><td>数学・物理の考えを、段を追って理解のために説明し、このサイトでの使い所を添える</td><td>段ごとの説明（section と例 example）・このサイトで使っているところ</td><td>オイラーの式とは</td></tr><tr><td><code>pdCatalog</code></td><td>reference</td><td>同じ欄を持つ項を並べた一覧。授業の案も含む</td><td>一覧の表（table）・並べ方の説明</td><td>創造の探索 — 原典の台帳</td></tr><tr><td><code>pdFrameworkMap</code></td><td>reference</td><td>外の物差し（能力の枠組み・研究の分類）に、このサイトのページを当てた対応表</td><td>物差しの説明・項目とページの対応表（table）・当て方</td><td>公的な能力の枠組みで測った、このサイトの範囲</td></tr><tr><td><code>pdQuickReference</code></td><td>reference</td><td>解説のページの中身を、図と表の一枚で引ける早見表（クイックリファレンス）</td><td>図と、図の読み方・引くための表（table）・使うときの注意・解説のページへのリンク</td><td>心の現状分析手法（まとめ）</td></tr></table></div></div>

<!--FIGURE:site-dita-uml-->

<div><p>どの足した型にも当たらないページは、元の型を「その他」として使います。一枚ずつ確かめたあとも、その他には同じ部分を持つ群が三枚以上そろわないので、型は足していません。一枚ずつの型は「一枚ごとの当てはめ」にあります。</p></div>

### 型をどこまで足したか

<div><p>仕様の足し方（概念ページの「<a href="dita.html#型を足す決まり">型を足す決まり</a>」）に従い、このサイトでは次の二つを決めました。</p><ul><li>このサイトで足す型は、頭に <code>pd</code> を付け、名は英語にします。</li><li>切り出すのは、同じ部分を持つページが何枚もある群です。一、二枚の群は元の型に残します。早見表の pdQuickReference だけは、一枚でも、目次と働きを見分けるために足しました。concept・reference などの元の型は、どの足した型にも当たらない残り（その他）として使います。動く部分（object）が本文の主になるページも、同じに数えます。答えると結果が出る仕掛け（1 枚）は task、動かせる模型が主のページ（2 枚）は concept のまま残しています。</li></ul></div>

<p class="reader-lead"><span class="reader-lead__label">この章の答え</span>このサイトの一枚を、型を持つ topic をいくつか束ねて出したものと読みました。DITA の元の型から、このサイト向けの型を十二、特殊化で足しました。どれにも当たらないページは、元の concept と reference のまま残しています。</p>

## 収まらない所

<!--OPEN-->

<div><p>DITA の語のままでは、このサイトの次の所が収まりません。</p><ul><li>DITA の topic は XML の文書で、どこに何を書くかを要素の決まりで縛ります。このサイトのページは HTML のままで、DITA の XML には書き換えていません。型は head の印に書いた名で、要素の決まりで確かめたものではありません。</li><li>一枚のページは、語の説明と問いの探りのように、いくつもの形を持つことがよくあります。主の型を一つ選び、ほかは内側の topic として書いています。主の型だけで、一枚の全部を言えたことにはしません。</li><li>troubleshooting のように、基準に置いても当たるページが無い型があります。逆に、どの足した型にも当たらないページは、元の型のまま「その他」に残ります。</li></ul></div>

## 判断の基準

<div><p>一枚ごとに、下の基準を全部当て、当たる型をすべて書き出します。二つ以上に当たれば、量だけで決めず、ページの冒頭の問いと答えがどの形に向いているかで吟味して主の型を一つにし、ほかの形は内側の topic として書きます。吟味しても決まらないものは、迷う例として pjdhiro が決めます。</p></div>

### 当てる対象

<div><div class="tablefit ks-stack"><table><tr><th>見ること</th><th>決め方</th><th>決め手</th></tr><tr><td>対象か</td><td>ナレッジタイプの印が outside（転送・404・しまったもの・開発用の見本・生成の記録）のページは当てない。</td><td>機械</td></tr><tr><td>英語版か</td><td>-en のページは、日本語版と同じ型。言語は @xml:lang で持つ（DITA 1.3 仕様 §2.4.6.1）。</td><td>機械</td></tr></table></div></div>

### 型の基準（全部を見る）

<div><div class="tablefit ks-stack"><table><tr><th>見ること</th><th>当たる型</th><th>決め手</th></tr><tr><td>概念ページの台帳に載る</td><td>台帳で種類が概念ページ（concept）の行は pdTerm に当たる。入口（entrance）など、ほかの種類の行は本文を読んで決める。</td><td>機械</td></tr><tr><td>ページを並べて案内するのが本文の主（map の系）</td><td>このサイト自体の説明なら pdSiteGuide、ほかは pdGuideMap に当たる。図の札がページへの案内になる、サイト全体の流れの図も pdSiteGuide。</td><td>読む</td></tr><tr><td>読み手が何かを行うのが本文の主（task の系）</td><td>やり方を書くなら pdPractice、困りごとを状態・原因・手当てで解くなら troubleshooting に当たる。手順を問いの見出しの読み物で書いたページも general task で受け、手順の段は steps-informal と節に置く。問いと答えがやり方を向き、後半が組み方なら pdPractice。同じ欄の表が主でも、行のそれぞれが実際にやるときの知識で、概念ページを呼んで使う形なら pdPractice。</td><td>読む</td></tr><tr><td>引くためのデータが本文の主（reference の系）</td><td>原典の対訳なら pdTranslation（原文だけの写しは reference）、同じ欄の項の一覧なら pdCatalog（授業の案も含む）、外の物差しにこのサイトのページを当てた対応表なら pdFrameworkMap、解説のページの中身を図と表の一枚で引けるようにしたものなら pdQuickReference、どれにも当たらなければ reference（その他）に当たる。自分を「目次」と名乗っていても、中身が同じ欄の表なら pdCatalog。</td><td>読む</td></tr><tr><td>理解のための説明が本文の主（concept の系）</td><td>複数の語を一つずつ定義する並びは glossgroup、問いを立てて仮説で進むなら pdInquiry、時の順にたどるなら pdRecord（blog の記事は日記なので、中に仮説や論の中身を含んでいても pdRecord）、研究の見方を章ごとに並べるなら pdSurvey、数学・物理の考えを段を追って説明するなら pdExplainer、どれにも当たらなければ concept（その他）に当たる。答えると結果が出る仕掛けは task（その他）、動かす模型が主のページは concept（その他）に置く（一枚・二枚なので型を足さない）。pdSurvey は、二つ以上の章に分けて並べ、並べて見えることを書く章（題は問わない）でまとめるもの。一章の中で並べるだけは concept、同じ欄の表で並べていても、まとめの章があれば pdSurvey。動かす模型があっても、模型が説明の段の一つなら pdExplainer。</td><td>読む</td></tr><tr><td>冒頭に問いがある</td><td>問いがあることだけでは pdInquiry にしない。pdInquiry は、仮説を立てて組み直す進み方が本文の主のとき。問いがあっても、並べてまとめるなら pdSurvey、段を追う説明なら pdExplainer に当たる。</td><td>読む</td></tr><tr><td>このサイト自身を、外の物差しで説明する</td><td>物差しの説明・判断の基準・一枚ごとの当てはめ（pdFrameworkMap の部分）がそろっても、冒頭の問いがこのサイト自身の説明なら pdSiteGuide を主にし、ほかは内側の topic にする。</td><td>読む</td></tr><tr><td>切り出した子ページ</td><td>親の型に合わせず、子の中身で決める。</td><td>読む</td></tr></table></div><p>使う値は、上の型と元の DITA の型だけ。原文だけの写しは reference。決め手：機械＝ファイルの印や台帳で分かる。読む＝本文を読んで分かる。pjdhiro＝読んでも決まらず、迷う例として pjdhiro が決めた。ページの head の根拠のメタは、文の頭にこの決め手を書く。本文の主は、量だけでなく、冒頭の問いと答えがどの形に向いているかで見る。</p></div>

## 一枚ごとの当てはめ

<div><p>型ごとに畳んであります。表は、各ページの head の印から作っています。根拠の欄には、頭に決め手（機械＝印や台帳で分かる・読む＝本文を読んで決めた・pjdhiro＝迷う例として pjdhiro が決めた）を置き、主の型に当たったわけと、中にある別の型の節（内側の topic）を書いています。</p><!--DITA-TABLE--></div>

## このページについて

<div><p>型は、Claude が一枚ずつ本文を読んで当て、2026-12-18 に設計書の基準で一枚ずつ確かめ直しました。迷ったページは pjdhiro が決めました。表と数は、各ページの head の印から生成しています。出典：OASIS「<a href="https://docs.oasis-open.org/dita/dita/v1.3/errata02/os/complete/part3-all-inclusive/introduction/dita-release-overview.html">DITA Version 1.3 Part 3: All-Inclusive Edition, Errata 02</a>」（2018）。元の型の定義の原文は、概念ページ「<a href="dita.html">DITA とは</a>」にあります。日本語は Claude の訳です。</p></div>
