# DITA で見る：一枚の中身の型

<div class="reader-lead glow-card" id="sdita-gist"><span class="reader-lead__label">ざっくりいうと</span>
<p>このサイトの公開ページを技術文書の集まりと見て、技術文書を部品に分けて書くための型の組「<a href="dita.html">DITA</a>」で、一枚ずつに型を当てたページです。</p>
<p>一枚の中身が、語の説明か、問いの探りか、やり方か、引くための表かが、型の名で分かります。親は<a href="site-architecture.html">このサイトのページの種類</a>です。</p>
</div>

<p class="reader-summary__title">概要</p>

<p class="reader-lead"><span class="reader-lead__label">問い</span>このサイトの一枚の中身は、どんな形で書かれているのでしょうか。</p>

<div class="reader-lead"><span class="reader-lead__label">今の答え</span>
<p><!--DITA-LEAD--></p>
<p>DITA の元の型に、このサイト向けの型を十三足して当てました（章「読み替え：DITA の型を、このサイトに当てる」）。</p>
</div>

## 型ごとの数

<!--OPEN-->

<div><p>公開ページの一枚ずつに主の型を一つ当て、元の型ごとに、足した型の数を棒で並べました。型は各ページの head の印に書いてあり、図と表はその印から作っています。</p></div>

<div><figure data-zoom data-zoom-title="DITA の図"><!--DITA-FIGURE--></figure></div>

<div><!--DITA-COUNT--><p>件数の多い群を切り出した：concept から pdSurvey と pdExplainer、reference から pdFrameworkMap。concept と reference は、どの足した型にも当たらない残り（その他）として使う。</p></div>

## 読み替え：DITA の型を、このサイトに当てる

<!--OPEN-->

<div><p>DITA は、ふつうの技術文書を書くための型の組です。このサイトに当てるために、何を topic と読み、元の型をどう使い、どんな型を足したかを、ここに置きます。</p></div>

### このサイトでの読み

<div><p>上の数は、次のように読み替えて当てました。当てはめはすべてこの読みの上に立ちます。</p><div class="tablefit ks-stack"><table><tr><th>問い</th><th>この見方での読み</th></tr><tr><td>何のシステムか</td><td>サイトの公開ページを、<b>技術文書の集まり</b>と読む。DITA の部品で、一枚の中身がどんな型で、どんな骨組みかを描く</td></tr><tr><td>一枚のページは何か</td><td><b>型を持つ topic をいくつか束ねて、一枚に出したもの</b>。topic は、題があり、それだけで分かる情報の最小の単位</td></tr><tr><td>型は何で決めるか</td><td>一枚に一つ、<b>主の型</b>を当てる。二つ以上に当たれば、量だけで決めず、冒頭の問いと答えがどの形に向いているかで吟味して主を一つにする。中に別の型の節があれば「内側の topic」として書く</td></tr><tr><td>どんな型があるか</td><td>元の型（concept＝概念・reference＝調べる表や一覧・task＝手順・map＝並べて束ねる）と、そこから特殊化して足した pd の型（pdTerm・pdInquiry・pdGuideMap など）</td></tr><tr><td>型を足す決まり</td><td>件数の多い群だけを特殊化して切り出す。元の型の中の場所に名を付け直すだけで、元に無い場所は作らない。一、二枚の群は元の型に残し、元の型は「その他」として使う。動く部分が本文の主になるページは、一、二枚でも切り出す</td></tr><tr><td>対象は何か</td><td>pd・cs・as・ks・blog の日本語の公開の HTML。英語版は日本語版と同じ型なので数えない。種類の外（転送・404・しまったもの・開発用の見本・生成の記録）は対象外。型は、各ページの head の印（<code>pd-dita-type</code>）に書き、当たった根拠は隣の印（<code>pd-dita-note</code>）に文で書く。下の数と表は、この印から作る</td></tr><tr><td>描かないもの</td><td>ファイルの関係や、どこで動くか（UML・C4 が受け持つ）。HTML を DITA の XML に書き換えはしない</td></tr></table></div></div>

### 元の型

<div><p>DITA の元の型を、このサイトでは次のように使いました。型ごとの定義と原文は、概念ページの「<a href="dita.html#型ごとの定義">型ごとの定義</a>」にあります。</p><div class="tablefit ks-stack"><table><tr><th>元の型</th><th>このサイトで</th></tr><tr><td><code>topic</code></td><td>ページの型には使っていない</td></tr><tr><td><code>concept</code></td><td>pdTerm・pdInquiry・pdRecord・pdInteractiveModel・pdSurvey・pdExplainer の元。どの足した型にも当たらない残り（その他）にも使う</td></tr><tr><td><code>reference</code></td><td>pdTranslation・pdCatalog・pdFrameworkMap の元。その他にも使う</td></tr><tr><td><code>general task</code></td><td>pdPractice・pdSelfCheck の元</td></tr><tr><td><code>task（strict）</code></td><td>使っていない。順の決まった手順だけのページは無い</td></tr><tr><td><code>troubleshooting</code></td><td>基準には置くが、当たるページは今は無い</td></tr><tr><td><code>glossentry</code></td><td>ページの型には使っていない</td></tr><tr><td><code>glossgroup</code></td><td>複数の語を一つずつ定義する並びのページに、そのまま当てる</td></tr><tr><td><code>map</code></td><td>pdGuideMap・pdSiteGuide の元</td></tr></table></div></div>

### 足した型

<!--UML:interface DITA の型を、このサイトに当てる-->
<div><div class="tablefit ks-stack"><table><tr><th>型</th><th>元の型</th><th>定義</th><th>持つ部分（元の型の中の場所）</th><th>見本</th></tr><tr><td><code>pdGuideMap</code></td><td>map</td><td>案内の文を持つ目次。ページを並べて、どこへ進むかを案内する</td><td>案内の文（概要の concept を @chunk で一枚に入れる）・棚の見出し（topichead）・ページへの項（topicref）</td><td>HOME</td></tr><tr><td><code>pdSiteGuide</code></td><td>map</td><td>このサイトそのものの説明と案内</td><td>説明の段（concept）・案内の段（topichead と topicref）。外の物差しでこのサイトを説明するページは、物差しの説明（concept）と一枚ごとの当てはめ（reference）を内側の topic に持つ</td><td>このサイトについて</td></tr><tr><td><code>pdTerm</code></td><td>concept</td><td>一つの語を、このサイトでの意味で説明する概念ページ</td><td>使われ方・語の由来・一旦の定義・照らし合わせ・事実とたとえ・保持論点。一行の定義は、「一旦の定義」の節を glossentry と読む</td><td>負債とは</td></tr><tr><td><code>pdInquiry</code></td><td>concept</td><td>問いを立て、仮説を組み直しながら探る読み物</td><td>問い・仮説・組み直し・仮説の一覧。部ごとに入れ子の topic にする（型は concept のまま）</td><td>ジュリア</td></tr><tr><td><code>pdPractice</code></td><td>general task</td><td>やり方のページ。一つの場面で当てうるやり方を、順を決めずに書く</td><td>場面（context）・見方ややり方（steps-informal と節）・次へ（postreq）</td><td>心の現状分析手法</td></tr><tr><td><code>pdSelfCheck</code></td><td>general task</td><td>答えると結果が出る、自分で確かめる仕掛け</td><td>始める前に（prereq）・答える（steps と、動く部分の object）・読み方（result）</td><td>スクリーナー</td></tr><tr><td><code>pdTranslation</code></td><td>reference</td><td>原典の段ごとの原文と訳の対と、訳注</td><td>段ごとの原文と訳の対（@xml:lang で分ける）・脚注。本人の解釈は別の concept にして一枚に入れる</td><td>パースの訳</td></tr><tr><td><code>pdRecord</code></td><td>concept</td><td>起きたことや調べの経緯を、時の順にたどる記録</td><td>時期ごとの節（section）・ふり返り</td><td>私というアプリを、読めるようにした一年</td></tr><tr><td><code>pdInteractiveModel</code></td><td>concept</td><td>動かせる模型が本文の主で、動かし方と読み方を添える</td><td>模型（object）・動かし方・読み方の節</td><td>感情は何に駆られて動くのか</td></tr><tr><td><code>pdSurvey</code></td><td>concept</td><td>研究の見方を二つ以上の章に分けて並べ、並べて見えることをまとめる調べ</td><td>見方ごとの章（section）・並べて見えること・原典と、読む順</td><td>能力とは：思考を動かす構えと体力</td></tr><tr><td><code>pdExplainer</code></td><td>concept</td><td>数学・物理の考えを、段を追って理解のために説明し、このサイトでの使い所を添える</td><td>段ごとの説明（section と例 example）・このサイトで使っているところ</td><td>オイラーの式とは</td></tr><tr><td><code>pdCatalog</code></td><td>reference</td><td>同じ欄を持つ項を並べた一覧。授業の案も含む</td><td>一覧の表（table）・並べ方の説明</td><td>創造とは — 原典の台帳</td></tr><tr><td><code>pdFrameworkMap</code></td><td>reference</td><td>外の物差し（能力の枠組み・研究の分類）に、このサイトのページを当てた対応表</td><td>物差しの説明・項目とページの対応表（table）・当て方</td><td>公的な能力の枠組みで測った、このサイトの範囲</td></tr></table></div></div>

<!--FIGURE:site-dita-uml-->

<div><p>足した型は、この十三。どの足した型にも当たらないページは、元の型の concept と reference を「その他」として使う。一枚ずつ確かめたあとも、その他には同じ部分を持つ群が三枚以上そろわないので、型は足していない。一枚ずつの型は「全ページの当てはめ」にある。</p></div>

### 型を足す決まり

<div><p>型の足し方は DITA の決まりに従います。足した型は元の型の意味を受け継ぎ、元の型に無い場所は作らず、元の型の中の場所に意味の名を付け直します。仕様の文は、概念ページの「<a href="dita.html#型を足す決まり">型を足す決まり</a>」にあります。このサイトでは、そのうえで次の二つを決めました。</p><ul><li>このサイトで足す型は、頭に <code>pd</code> を付け、名は英語にする。</li><li>件数の多い群は、特殊化して切り出す。concept・reference などの元の型は、どの足した型にも当たらない残り（その他）として使う。切り出すのは、同じ部分を持つページが何枚もある群。一、二枚の群は元の型に残す。</li><li>ただし、動く部分（object）が本文の主になるページは、一、二枚でも切り出す。答えると結果が出る仕掛け（pdSelfCheck・1 枚）と、動かせる模型（pdInteractiveModel・2 枚）は、本文の形がほかの型のどれとも違うからです。</li></ul></div>

<p class="reader-lead"><span class="reader-lead__label">この章の答え</span>このサイトの一枚を、型を持つ topic をいくつか束ねて出したものと読みました。DITA の元の型から、このサイト向けの型を十三、特殊化で足しました。どれにも当たらないページは、元の concept と reference のまま残しています。</p>

## 判断の基準

<div><p>一枚ごとに、下の基準を全部当て、当たる型をすべて書き出します。二つ以上に当たれば、量だけで決めず、ページの冒頭の問いと答えがどの形に向いているかで吟味して主の型を一つにし、ほかの形は内側の topic として書きます。吟味しても決まらないものは、迷う例として pjdhiro が決めます。</p></div>

### 当てる対象

<div><div class="tablefit ks-stack"><table><tr><th>見ること</th><th>決め方</th><th>決め手</th></tr><tr><td>対象か</td><td>ナレッジタイプの印が outside（転送・404・しまったもの・開発用の見本・生成の記録）のページは当てない。</td><td>機械</td></tr><tr><td>英語版か</td><td>-en のページは、日本語版と同じ型。言語は @xml:lang で持つ（§2.4.6.1）。</td><td>機械</td></tr></table></div></div>

### 型の基準（全部を見る）

<div><div class="tablefit ks-stack"><table><tr><th>見ること</th><th>当たる型</th><th>決め手</th></tr><tr><td>概念ページの台帳に載る</td><td>台帳で種類が概念ページ（concept）の行は pdTerm に当たる。入口（entrance）など、ほかの種類の行は本文を読んで決める。</td><td>機械</td></tr><tr><td>ページを並べて案内するのが本文の主（map の系）</td><td>このサイト自体の説明なら pdSiteGuide、ほかは pdGuideMap に当たる。図の札がページへの案内になる、サイト全体の流れの図も pdSiteGuide。</td><td>読む</td></tr><tr><td>読み手が何かを行うのが本文の主（task の系）</td><td>答えると結果が出る仕掛けなら pdSelfCheck、やり方を書くなら pdPractice、困りごとを状態・原因・手当てで解くなら troubleshooting に当たる。手順を問いの見出しの読み物で書いたページも general task で受け、手順の段は steps-informal と節に置く。問いと答えがやり方を向き、後半が組み方なら pdPractice。同じ欄の表が主でも、行のそれぞれが実際にやるときの知識で、概念ページを呼んで使う形なら pdPractice。</td><td>読む</td></tr><tr><td>引くためのデータが本文の主（reference の系）</td><td>原典の対訳なら pdTranslation（原文だけの写しは reference）、同じ欄の項の一覧なら pdCatalog（授業の案も含む）、外の物差しにこのサイトのページを当てた対応表なら pdFrameworkMap、どれにも当たらなければ reference（その他）に当たる。自分を「目次」と名乗っていても、中身が同じ欄の表なら pdCatalog。</td><td>読む</td></tr><tr><td>理解のための説明が本文の主（concept の系）</td><td>複数の語を一つずつ定義する並びは glossgroup、問いを立てて仮説で進むなら pdInquiry、時の順にたどるなら pdRecord（blog の記事は日記なので、中に仮説や論の中身を含んでいても pdRecord）、研究の見方を章ごとに並べるなら pdSurvey、数学・物理の考えを段を追って説明するなら pdExplainer、動かす模型が主なら pdInteractiveModel、どれにも当たらなければ concept（その他）に当たる。pdSurvey は、二つ以上の章に分けて並べ、並べて見えることを書く章（題は問わない）でまとめるもの。一章の中で並べるだけは concept、同じ欄の表で並べていても、まとめの章があれば pdSurvey。動かす模型があっても、模型が説明の段の一つなら pdExplainer。</td><td>読む</td></tr><tr><td>冒頭に問いがある</td><td>問いがあることだけでは pdInquiry にしない。pdInquiry は、仮説を立てて組み直す進み方が本文の主のとき。問いがあっても、並べてまとめるなら pdSurvey、段を追う説明なら pdExplainer に当たる。</td><td>読む</td></tr><tr><td>このサイト自身を、外の物差しで説明する</td><td>物差しの説明・判断の基準・一枚ごとの当てはめ（pdFrameworkMap の部分）がそろっても、冒頭の問いがこのサイト自身の説明なら pdSiteGuide を主にし、ほかは内側の topic にする。</td><td>読む</td></tr><tr><td>切り出した子ページ</td><td>親の型に合わせず、子の中身で決める。</td><td>読む</td></tr></table></div><p>使う値は、上の型と元の DITA の型だけ。原文だけの写しは reference。決め手：機械＝ファイルの印や台帳で分かる。読む＝本文を読んで分かる。pjdhiro＝読んでも決まらず、迷う例として pjdhiro が決めた。ページの head の根拠のメタは、文の頭にこの決め手を書く。本文の主は、量だけでなく、冒頭の問いと答えがどの形に向いているかで見る。</p></div>

## 全ページの当てはめ

<div><p>型ごとに畳んであります。表は、各ページの head の印から作っています。根拠の欄には、頭に決め手（機械＝印や台帳で分かる・読む＝本文を読んで決めた・pjdhiro＝迷う例として pjdhiro が決めた）を置き、主の型に当たったわけと、中にある別の型の節（内側の topic）を書いています。</p><!--DITA-TABLE--></div>

## このページについて

<div><p>型は、Claude が一枚ずつ本文を読んで当て、2026-12-18 に設計書の基準で一枚ずつ確かめ直しました。迷ったページは pjdhiro が決めました。表と数は、各ページの head の印から生成しています。出典：OASIS「<a href="https://docs.oasis-open.org/dita/dita/v1.3/errata02/os/complete/part3-all-inclusive/introduction/dita-release-overview.html">DITA Version 1.3 Part 3: All-Inclusive Edition, Errata 02</a>」（2018）。元の型の定義の原文は、概念ページ「<a href="dita.html">DITA とは</a>」にあります。日本語は Claude の訳です。</p></div>
