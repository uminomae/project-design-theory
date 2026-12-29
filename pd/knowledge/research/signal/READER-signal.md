# 信号とは

<!--組み立ての決まり：信号とはは、情報処理とは（information-processing）が受けるものを定義する概念ページ。このサイトでは信号を広い意味で使い、身体の中を流れ、信号のように扱えるもの全部を指す（2026-12-20）。信号の処理は広い意味の情報処理で、記号情報処理と感情処理の二つの側面を持つ。その処理の側は情報処理とはが持ち、このページは受けるものの側だけを書く。神経伝達物質・ホルモンなどの生理の説明を書くときは、原典で照らしてから書く-->

<div class="reader-lead glow-card" id="sg-gist"><span class="reader-lead__label">ざっくりいうと</span>
<p>このページは、pjdhiro の依頼で Claude が、このサイトで広い意味に使う「信号」という概念を解説しています。</p>
<p>問い：このサイトで信号と呼ぶものは、何を指すのでしょうか。</p>
<p>今のところの答え：身体の中を流れ、信号のように扱えるもの全部です。</p>
<p>骨格：一旦の定義から始め、信号を処理する情報処理とのつながりへ進みます。</p>
</div>

信号を受けて処理する側は、次のページにあります。

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="information-processing.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">情報処理とは</span><span class="reader-linkcard__sub">信号を受けて、解き、ほかの形に変えて渡す処理を、二つの側面を包んで見る。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/information-processing.html</span></span>
</a>
<a class="reader-linkcard glow-link" href="symbolic-processing.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">記号情報処理とは</span><span class="reader-linkcard__sub">記号の面を主に見た側面を、入力から出力まで通して見る。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/symbolic-processing.html</span></span>
</a>
<a class="reader-linkcard glow-link" href="emotional-processing.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">感情処理とは</span><span class="reader-linkcard__sub">感情処理が、何を受けて、何をして、何を渡すかを、入力から出力まで通して見る。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/emotional-processing.html</span></span>
</a>
</div>

<p class="reader-summary__title">概要</p>

<p class="reader-lead"><span class="reader-lead__label">問い</span>このサイトで信号と呼ぶものは、何を指すのでしょうか。</p>

<div class="reader-lead"><span class="reader-lead__label">今の答え</span>
<p>このサイトでは、信号を広い意味で使います。身体の中を流れ、信号のように扱えるものは、全部信号と呼びます（<a href="#sg-definition">一旦の定義</a>）。</p>
</div>

<!--UML:class 信号-->
<!--UML:wip プロパティ | 確認待ち-->
<!--UML:wip メソッド | メソッドが無い・確認待ち-->
<!--UML:attr 定義 | 身体の中を流れ、信号のように扱えるもの全部-->
<!--UML:attr 例 | 神経伝達物質・ホルモン・脳や神経の働き・視覚や聴覚の情報を伝える信号-->
<!--UML:attr 記号とのつながり | 脳が、視覚や聴覚の信号を記号として解釈する-->
<!--UML:constraint 例の一覧は閉じない-->

<!--FIGURE:signal-definition-->

<details><summary>要点 — 定義・このページの視点・効く条件</summary>

<div class="tablefit cols-2">

| 項目 | 中身 |
|---|---|
| このページの定義 | 身体の中を流れ、信号のように扱えるもの全部。神経伝達物質・ホルモン・脳や神経の働きも、視覚や聴覚の情報を伝える信号も含む。記号は、脳がその信号を解釈したもの |
| このページの視点 | 情報処理とはが受けるものの側から見る |
| 効く条件 | 🚧 工事中 |

</div>

</details>

## 信号を、一旦どう定義するか

<!--CP:definition-->
<!--OPEN-->

<a id="sg-definition"></a>このページは、信号を、pjdhiro の見方をもとに、一旦次のように置きます。

**信号は、身体の中を流れ、信号のように扱えるもの全部です。神経伝達物質やホルモン、脳や神経の働きも、視覚や聴覚の情報を伝える信号も、全部を含みます。**<!--出どころ:発言 2026-12-20-->

pjdhiro は、記号（言葉・数・図）を、信号そのものとは置きません。視覚や聴覚の情報を伝える信号を、脳が記号として解釈している、というイメージで見ています。<!--出どころ:発言 2026-12-20-->

例は、ここに挙げたものに限りません。信号のように扱えるものが見つかれば、足していきます。

## 信号は、これまでどう言われてきたか

<!--CP:sayings-->
<!--OPEN-->

<a id="sg-sayings"></a>信号という語は、分野ごとに違う所を見て使われてきました。ここでは、通信の工学・神経の生理・生物の伝え合い・経済学の四つの使い方を見ます。ホルモンは、名付けた人が「信号」でなく「使い」と呼びました。このサイトの一旦の定義が信号に含めるものなので、神経の次に並べます。

**通信の工学：通信路で送れる形。** クロード・シャノンは、1948 年の論文で、通信の系を五つの部分に分けました。送信機が、送りたい通報を、通信路で送れる形に変えます。その変えられた形が信号です。受信機は、信号から通報を組み立て直します。ここでは、通報と信号は別のものです。五つの部分は「[情報処理とは](information-processing.html#ip-shannon)」にあります。

**神経の生理：神経の線維を伝わる衝撃。** エドガー・エイドリアンは、1932 年のノーベル賞の講演を、感覚器は環境の変化に応じて、通報あるいは信号を中枢神経系へ送る、と書き出しました。エイドリアンによれば、一本の神経の線維は、短い衝撃の連なりしか伝えられません。衝撃の大きさは変わりません。変えられるのは、衝撃の頻度と数だけです。身体の中では、多くの線維を伝わるものが合わさって働きます。

**ホルモン：血の流れで運ばれる、化学の使い。** 生理学者のアーネスト・スターリングは、1905 年の講義で、細胞から細胞へ血の流れに乗って走り、身体の部分どうしの働きと育ちを合わせる物質を、化学の使い（chemical messengers）と呼びました。そして、それを「ホルモン」と呼ぶことを提案しました。ギリシャ語の、呼び起こすという意味の語から取った名です。ホルモンは、作られた器官から、働きかける器官まで運ばれます。

**生物の伝え合い：相手を動かすように進化した行いや形。** 言語の進化の研究者トム・スコット＝フィリップスは、2008 年の総説で、信号を三つの条件で定めました。ほかの生き物のふるまいに影響すること。その影響のために進化したこと。受ける側の反応も、それに影響されるように進化していること。二つ目を欠くものは手がかり、三つ目を欠くものは強制と呼んで、信号から分けます。たとえば、捕食者の体の大きさは、獲物の役に立つ知らせになりえますが、信号でなく手がかりの例です。この定義は、情報を運ぶことを条件に入れていません。

**経済学：情報の多い側から少ない側へ、伝わり続けるもの。** 経済学者のマイケル・スペンスは、2001 年のノーベル賞の講演で、情報の持ち方がそろわない市場で、売り手から買い手へ、情報を運び続けるものを信号と呼んだ、と振り返っています。スペンスの例は、仕事の市場での教育です。雇う側から見えない力を、応募する側が、教育という見えるもので伝えます。信号は、人が行い、目に見え、伝えることを目的の一つとして作られるものだとされます。

<!--UML:genset 分野ごとの言い方 | 通信の工学・神経の生理・ホルモン・生物の伝え合い・経済学・このサイトの一旦の定義 | このサイトの一旦の定義-->

このサイトの一旦の定義は、身体の中を流れるものを見ています。神経の衝撃とホルモンは、その中に入ります。通信の工学・生物の伝え合い・経済学の信号は、機械や、ほかの生き物や、ほかの人とのあいだを渡るものなので、そのままでは入りません。

## 信号という語は、どこから来たか

<!--CP:origin-->
<!--OPEN-->

🚧 工事中

## なぜ、信号という語を広く使うのか

<!--CP:why-cut-out-->
<!--OPEN-->

🚧 工事中

## 信号の陰に隠れる細かな事柄

<!--CP:shadow-details-->
<!--OPEN-->

🚧 工事中

## 創造の5段階にあてはめると

<!--CP:five-stages-->
<!--OPEN-->

<a id="sg-five"></a>Claude の見立て：信号は、創造の5段階の「波」に当たる、と読めるのではないか。波は、差が生まれ、揺れが伝わっていくところです。神経の働きが次へ伝わる仕組みを、生理学者のオットー・レーヴィがカエルの心臓で確かめた話で、仮に当ててみます。

- **場**：カエルの心臓が、液を満たされて打っています。
- **波**：心臓につながる神経を刺激します。心臓の働きが変わります。
- **縁**：その心臓の液を、もう一つの、試すための心臓に移します。一つめの心臓で起きた神経の働きと、その神経とつながっていない心臓とが、液の中で向かい合います。
- **渦**：試すための心臓が、同じ神経を刺激されたときと、まったく同じように応じます。神経は触れていないのに、神経の働きがそこにあるかのようです。
- **束**：神経は心臓にじかに働くのでなく、化学の物質を出し、その物質が心臓の働きを変える、と示されます。のちに、ほかの所でも同じ仕組みが見つかっていきます。

この話では、信号は、神経から物質へ形を変えながら渡っていきました。伝わらないと感じるときの手がかりは、強く送り直すことのほかに、途中で何に形を変えて渡っているかを見ることにもあるのかもしれません。

二つが出会わなければ、渦は起きません。液を移さなければ、試すための心臓は、もとのまま打ち続けたのでしょう。

この話は、体の中の決まった仕組みの実験で、何かを新しく作る過程ではありません。五つの段に当てたのは、伝わっていく道のりを見るためです。渦と束の段は、心臓でなく、確かめた人の側の出来事とも読めます。

<details><summary>出典</summary>

出典：Loewi, O. (1936). [The chemical transmission of nerve action](https://www.nobelprize.org/prizes/medicine/1936/loewi/lecture/). Nobel Lecture, December 12, 1936（ノーベル賞の公式サイトの本文で確認。頁の番号の無い版。1921 年に、カエルの心臓の神経を刺激すると物質が出て、心臓の液とともに試すための心臓へ移すと同じ応じ方をした、という記述と、神経はじかに働くのでない、という結論は、始めの方の「In the year 1921」の段）。訳は Claude。

</details>

## このサイトの中で、信号は何を指すか

<!--CP:in-this-site-->
<!--OPEN-->

<a id="sg-site"></a>信号を受けて、解き、ほかの形に変えて渡す処理を、このサイトでは広い意味の情報処理と呼びます。その処理には、記号情報処理と感情処理の二つの側面があります。処理の側は、概念ページ「[情報処理とは](information-processing.html#ip-definition)」にあります。

<!--UML:assoc 情報処理 | 信号を受けて処理する | 情報処理.受けるもの-->

🚧 ほかは工事中

## 発達の段階によって、どう受け取られうるか

<!--CP:stage-reception-->
<!--OPEN-->

信号という語は、心の発達の段階によって、違う向きで受け取られうると推測できます。「体が信号を出している」という同じ一言が、弱さを見られたことにも、直すべき不調にも、大事な知らせにも聞こえうる、ということです。下の表は、段階ごとの原典の記述と、そこからの推測を一対にしたものです。

<!--WORD-TABLE:signal-->

## 保持論点

<!--CP:open-questions-->
<!--OPEN-->

- 信号のように扱えるものと、扱えないものの境は、どこにあるのか。
- 身体の外から来るもの（光や音）は、どこから身体の中の信号になるのか。
- 脳が信号を記号として解釈する所と、解釈しない所の境は、どこにあるのか。

## このページの作り方

<!--CP:how-made-->

🚧 工事中

## 出典

<!--CP:sources-->

「これまでどう言われてきたか」の章の出典です。訳は Claude です。

- Shannon, C. E. (1948). [A mathematical theory of communication](https://doi.org/10.1002/j.1538-7305.1948.tb01338.x). *Bell System Technical Journal* 27(3), 379–423; 27(4), 623–656.（[ハーバード大学数学科のサイトの写し](https://people.math.harvard.edu/~ctm/home/text/others/shannon/entropy/entropy.pdf)の p.2 で本文照合済）
- Adrian, E. D. (1932). [The activity of the nerve fibres](https://www.nobelprize.org/prizes/medicine/1932/adrian/lecture/). ノーベル賞の講演、1932 年 12 月 12 日.（ノーベル賞の公式サイトの本文で照合済。頁の番号の無い版）
- Starling, E. H. (1905). [The Croonian Lectures on the chemical correlation of the functions of the body](https://archive.org/details/b33415638).（Internet Archive の写しの p.6 で本文照合済。名の由来の原文は「I excite or arouse」）
- Scott-Phillips, T. C. (2008). [Defining biological communication](https://doi.org/10.1111/j.1420-9101.2007.01497.x). *Journal of Evolutionary Biology* 21(2), 387–395.（出版社の PDF の写しで本文照合済。信号・手がかり・強制の定義は pp.388–389、情報を定義に入れないことは p.387 の要旨）
- Spence, M. (2001). [Signaling in retrospect and the informational structure of markets](https://www.nobelprize.org/uploads/2018/06/spence-lecture.pdf). ノーベル賞の講演.（ノーベル賞の公式サイトの PDF で本文照合済。信号と呼んだことと、人が行い、目に見えるものという説明は p.407 と注 3、仕事の市場の例は p.410）

🚧 ほかの章の出典は工事中
