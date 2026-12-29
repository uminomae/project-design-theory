# 昔から積もった理解負債は、AI で清算されるのか

<div class="reader-lead glow-card" id="cd-gist"><span class="reader-lead__label">ざっくりいうと</span>
<p>このページは、pjdhiro の問いに Claude が調べて答え、使うものに理解が追いつかない差を、文字の時代から AI までたどって考えています。</p>
<p>問い：昔から積もってきた理解負債は、AI によって清算されるのでしょうか。</p>
<p>今のところの答え：清算は AI で起きるかもしれず、それは返して終えるだけでなく、常識の土台ごと替わることもありえます。</p>
<p>骨格：語の由来と負債の形から始め、昔の技術や常識の差がどう埋まり誰が払ったかをたどり、負う心と一人の人生を見て、AI による清算へ進みます。</p>
</div>

<p class="reader-summary__title">概要</p>

<p class="reader-lead"><span class="reader-lead__label">問い</span>昔から積もってきた理解負債は、AI によって清算されるのでしょうか。そもそも人は、なぜ負債を負ってまで進んできたのでしょうか。</p>

<div class="reader-lead"><span class="reader-lead__label">今の答え</span>
<p>時代ごとに積もった理解負債の清算は、AI によって行われるかもしれない、と pjdhiro は見ています。ここでの清算は、返して終えることや畳むことだけでなく、負債が乗っていた土台ごと替わることも含みます。</p>
<ul class="reader-lead__list">
<li><b><a href="#cd-term">差は、AI の前からあった</a></b>：語を使ったゴーマン自身が、古いコードでも同じことは起きてきた、新しいのは規模だ、と書いています（参考：<a href="comprehension-debt-term.html#理解負債は新しい差なのか">理解負債とは</a>）。</li>
<li><b><a href="#cd-shape">負債には、いつか返す面と、先へ進むための面がある</a></b>：同じ形は、技術・組織・心にも、<a href="#cd-life">一人の人生の中</a>にも見えます。見るのは、享受したメリットとリスクを、誰が負担するのかです。</li>
<li><b><a href="#cd-past">過去には、害が出てから止めた差や、埋まらないままの差が多く見える</a></b>：並べた技術の例では、理解が追いついて埋まったのは一部でした。常識や制度に残った誤解の四つの例では、改まるまでに十年から数十年かかっていました。</li>
<li><b><a href="#cd-why">人は、先へ進みたいから負債を負い、負ったから恐れる</a></b>：欲と恐れは同じ負債の両面だ、と pjdhiro は見ています。</li>
<li><b><a href="#cd-ai-evidence">AI がどちらに働くかは、使い方と道具の作りで分かれる</a></b>：作業を AI に任せると、あとで AI なしで試したときに理解が下がる、という研究がいくつも出ています。</li>
<li><b><a href="#cd-settle">清算は、常識を壊すほどのことかもしれない</a></b>：神は死んだ、のようなことが起きるかもしれないほど、と pjdhiro は見ています。</li>
<li><b><a href="#cd-coping">差が見つかっても、人が動くまで変わらなかった</a></b>：AI で差は見つかりやすくなるかもしれません。ただ、過去の例では、人が動いてやり方や決まりを変えるまで、そのまま続いていました。</li>
</ul>
</div>
<!--UML:class 理解負債の清算-->
<!--UML:wip プロパティ | 名の無い線 6 本-->
<!--UML:wip メソッド | 確認待ち-->
<!--UML:attr 問い | 積もった理解負債は AI で清算されるか-->
<!--UML:attr 今の答え | AI で起きるかもしれない-->

<!--FIGURE:comprehension-debt-definition-->

<p class="reader-lead" id="cd-map"><span class="reader-lead__label">地図</span>問いごとの今の答えと、清算にどう効くかと、読む所です。問いの並びは、目次の並びと同じ順です。清算にどう効くかの列は、このページの読みです。</p>

<div class="tablefit ks-stack">

| 問い | 今の答え | 清算にどう効くか | 読む所 |
|---|---|---|---|
| 理解負債は、AI が生んだ新しい差なのか | 語は、いま、AI が書いたものを理解しないまま進む危うさを指して使われている（語そのものは 2017 年の論文にも出てくる）。けれども似た差は昔からあった。AI で変わったのは規模と速さと見つけにくさ | 清算されうる負債が、時代ごとに積もっている在りか | [第一章](#cd-term) |
| 負債の形で見ると、何が見えるのか | 先に受け取り、あとで渡すと約束した形。まだ無い先の価値を今使い、元手より大きく動ける面と、あとで返す約束が残り、その負担が進んだあとで一気に見える面がある。技術・経営・心にも、後に回した差が積もり、圧のかかる場面で表に出る形が見える。負債の形は、見方の一つで、全部ではない | どこで借り、どこで返すかを全体で見る視点（pjdhiro） | [第二章](#cd-shape) |
| 社会が変わるたびに、同じ形の差は書かれてきたか | 似た差は、文字の時代から書かれてきた。どれも、得と一緒に語られている | 昔の対処の手がかりと、これからの見通しの元 | [第三章](#cd-eras) |
| 理解されないまま受け継がれた技術や常識の差は、どう埋まったのか | 埋まり方は六つに分けられる（このページの分け方）。常識や制度に残った誤解は、並べた四つの例では、誤りが分かる材料が出てから改まるまでに十年から数十年かかっていた | 清算の形の、過去の見本 | [第四章](#cd-past) |
| その不利益は、誰が払ったのか | 払ったのは、やり方を決める場から遠い人が多い。理解負債の負担も、後任・利用者・社会などに行きうる | 清算のときに、誰が払うか | [第五章](#cd-who-paid) |
| 差が分かっていても、なぜ止まらなかったのか | 差が分かるだけでは止まらなかった。記録からは、目先の得と短い時間軸のほかに、誤解の上に載った暮らしや仕組みと、認めれば責めを負う事情が読み取れる | 清算されないまま残る仕組み | [第六章](#cd-why-not-stop) |
| 人は、なぜ負債を負ってまで進むのか | 先へ進みたいから負う。進んだあとに、返す約束が残る（pjdhiro） | 清算しにくさの源 | [第七章](#cd-why) |
| 負った差は、心に何を起こすのか | 負ったから恐れる。欲と恐れは、同じ負債の両面（pjdhiro）。延びていた満期が一度に来ると、知られるおそれや恥も来るのかもしれない | 清算しにくさの源 | [第八章](#cd-fear) |
| 一人の人生にも、同じ形の差は残るのか | 暮らしに合わせて早く居場所を得た分、身につけたやり方を組み直す手間が残る。返し方は人それぞれにありうる | 一人の人生の中にも、清算されうる負債が残る | [第九章](#cd-part4) |
| AI は、差を広げるのか、埋めるのか | 作業を AI に任せて理解が下がった研究も、下がらなかった研究もある。何を渡すか・疑うか・道具の作り・もとの力で分かれる | 清算に AI を使えるかの分かれ目 | [第十章](#cd-ai-evidence) |
| AI は、何世代も積もった負債を清算するのか | AI は、古い記録と今の説明を照らし合わせる助けになる。常識の土台ごと替わるかもしれない、というのは pjdhiro の見方 | 清算は、負い目を解くことにも、内へ閉じることにもなりうる | [第十一章](#cd-settle) |
| 今回も、同じことが起きるのか | 同じことが起きるのかもしれない。違うのは、これまで見過ごされてきた差が、AI で見つかりやすくなること。ただ、過去の例では、差が見つかっても、人が動くまでそのまま続いていた | AI は差を見つける助けになるかもしれないが、やり方や決まりは、人が動いて変える | [第十二章](#cd-coping) |

</div>

<details><summary>要点 — 語の定義・このページの視点・効く条件</summary>

<div class="tablefit cols-2">

| 項目 | 中身 |
|---|---|
| このページの語の定義 | 負債は、先に受け取ったものに対して、あとで払う約束が残っている形を指します。理解負債は、使っているもの（コード・道具・言葉・知識・暮らしの仕組み）の量や難しさと、人がそれを理解している量との差が積み上がったものです。語はソフトウェアの話から生まれましたが、このページでは、同じ形の差を、世界の知識と常識にも当ててみます。清算は、負債に決まりをつけることで、このページでは、返して終える・畳んで引き取らせる・土台ごと替わる、の三つの向きを含めます |
| このページの視点 | 負債を、返す面と進むための面に分けてから包みます。同じ形を、プログラム・経営・心・発達の段階・人生・社会の変化の所で探し、なぜ負うのかを駆動源から見て、AI による清算が何を壊し、何から解くのかを探ります |
| 効く条件 | AI の出力を使うときに、何を先に受け取り、何をあとで払うことになっているかを考える足場になります。正解とされてきたものが覆されるときに、何が積もっていた負債だったのかを見る足場にもなります |

</div>

</details>

<!--PART:第一部|理解負債とは、何なのか-->


<!--PARTLEAD-->

<a id="cd-question"></a><strong>pjdhiro の問い：</strong>理解負債の構造は、金融の負債と似ている。理解ができない中で適応を優先するのは、自我の発達段階に似ている。これまでもずっとあったのかもしれない。歴史的に、発達段階として、また情報社会の問題として。

<!--/PARTLEAD-->

## 理解負債は、AI が生んだ新しい差なのか

<!--OPEN-->

<a id="cd-term"></a>理解負債は、使うものが増えたり変わったりするのに、理解が追いつかない差が積み重なったものです。

### 新しいのは、差の規模と速さと見つけにくさ

差そのものは新しくない、と二人とも書いています。

- 語を使ったジェイソン・ゴーマン：他人が何十年も前に書いた古いシステムでも、変える前にまず理解が要る、という意味では、同じことが起きてきた。新しいのは規模だ
- ソフトウェア工学の研究者のマーガレット＝アン・ストーリー：チームの側から見た近い差（認知の負債）で新しいのは、差が積もる速さと見つけにくさだ

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="comprehension-debt-term.html#cdt-scale">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">理解負債とは：理解負債は、新しい差なのか</span><span class="reader-linkcard__sub">二人の書いたものと出典、語の出どころ、ほかの人の呼び方を見る概念ページ</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/comprehension-debt-term.html#cdt-scale</span></span>
</a>
</div>
<!--UML:assoc 理解負債 | 新しい差なのか | 理解負債の清算.問い-->

### コードの外にも、同じ形の差はあるのか

道具・言葉・暮らしの仕組みにも、同じ形を当ててみます。使っているものの量や難しさと、人がそれを理解している量との差です。AI の前の時代にも、人の一生の中にも、見つかるかもしれません。
<!--UML:attr 当てる範囲 | コードの外の同じ形の差にも-->

<p class="reader-lead"><span class="reader-lead__label">この章の答え</span>理解負債と呼ばれる差は、AI の前からありました。AI で変わったのは、規模と速さと見つけにくさです。このページは、この差をコードの外にも当てます。</p>

## 負債の形で見ると、何が見えるのか

<!--OPEN-->

<a id="cd-shape"></a><a id="負債とは"></a><a id="ほかの負債も同じ形なのか"></a>「[負債の形](shape-of-debt.html)」を、理解負債を見る見方の一つとして当ててみます。

### <span class="toc-sec"></span>負債には、進む面と、返す約束が残る面がある

<a id="cd-debt"></a><a id="cd-merit"></a><a id="cd-demerit"></a><a id="cd-essence"></a>金融の目で、借りた側から見ると、負債は、まだ無い先の価値を、今のお金に替えて使うことです。

- 進む面：借りたお金を元手に重ねて、元手より大きく動ける（梃子、レバレッジ）
- 残る面：決まった日に決まった額を返す約束が残る。その負担は、進んだあとで見える

参考：「[負債とは](debt.html)」の「[負債を、一旦どう定義するか](debt.html#db-definition)」「[会計の目と、金融の目の間](debt.html#db-two-eyes)」「[今と、先の間](debt.html#db-now-later)」
<!--UML:assoc 負債 | 一旦の定義・会計の目と金融の目の間・今と先の間 | 理解負債の清算.清算する()-->

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="debt.html">
<img class="reader-linkcard__thumb" src="../assets/ogp/debt.png" alt="" width="1200" height="630" loading="lazy">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">負債とは</span><span class="reader-linkcard__sub">負債は、誰と誰の間の、どんな約束なのでしょうか。なぜ、返す負担にも、先へ進む梃子にも見えるのでしょうか。</span><span class="reader-linkcard__url">project-design-theory/reader/debt.html</span></span>
</a>
</div>

### <span class="toc-sec"></span>技術・経営・心にも、似た形が見える

<a id="cd-three"></a>どれも、先へ進むときに後に回したものが積もり、圧のかかった場面で表に出る、という形に見えます。

- エンジニアの側：技術的負債
- 経営の側：マネジメントの負債、組織の負債
- 心の側：自我の発達の中で、過去が消化されないまま残るもの（固着や抑圧など）

### <span class="toc-sec"></span>名が似ているから、同じ形なのか

同じ形の証にはなりません。名は、借金のたとえから技術的負債へ、そこから経営の側の二つの名へ、なぞらえて渡ってきたからです。

<details><summary>詳しく — 名の渡り方と、原典で言える所</summary>

<figure class="glow-card reader-figure" data-zoom data-zoom-title="原典で言える、名の渡り方の向き"><svg viewBox="0 0 360 270" xmlns="http://www.w3.org/2000/svg" role="img" class="fig-compact fig-w24" aria-label="負債の名の渡り方の図。上に「借金のたとえ」、その下に矢印で「技術的負債」（カニンガム 1992 のたとえから）。技術的負債から、左下の「マネジメントの負債」（ホロウィッツ 2012）と右下の「組織の負債」（ブランク 2015）へ、なぞらえる矢印が出る。下の二つのあいだは点線で、別の人が別に付けた名で、ブランクの本文はホロウィッツに触れていない。"><defs><marker id="cd-name-arrow" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M2 1L8 5L2 9" fill="none" stroke="var(--mid)" stroke-width="1.6"/></marker></defs><g fill="none" stroke="var(--ink)" stroke-width="1.2"><rect x="110" y="10" width="140" height="36" rx="6"/><rect x="85" y="84" width="190" height="44" rx="6" stroke="var(--coral)" stroke-width="2"/><rect x="10" y="172" width="160" height="44" rx="6" stroke="var(--navy)"/><rect x="190" y="172" width="160" height="44" rx="6" stroke="var(--navy)"/></g><g fill="none" stroke="var(--mid)" stroke-width="1.2"><line x1="180" y1="46" x2="180" y2="80" marker-end="url(#cd-name-arrow)"/><line x1="160" y1="128" x2="100" y2="168" marker-end="url(#cd-name-arrow)"/><line x1="200" y1="128" x2="260" y2="168" marker-end="url(#cd-name-arrow)"/><line x1="170" y1="194" x2="190" y2="194" stroke-dasharray="3 3"/></g><g font-size="13" fill="var(--ink)" text-anchor="middle"><text x="180" y="33">借金のたとえ</text><text x="180" y="104" fill="var(--coral)">技術的負債</text><text x="90" y="192">マネジメントの負債</text><text x="270" y="192">組織の負債</text></g><g font-size="11.5" fill="var(--mid)" text-anchor="middle"><text x="180" y="120">カニンガム 1992 のたとえから</text><text x="90" y="208">ホロウィッツ 2012</text><text x="270" y="208">ブランク 2015</text><text x="188" y="68" text-anchor="start">たとえで語る</text><text x="300" y="150">になぞらえる</text><text x="60" y="150">になぞらえる</text><text x="180" y="244">下の二つは、別の人が別に付けた名。</text><text x="180" y="260">ブランクの本文は、ホロウィッツに触れていない</text></g></svg><figcaption>原典で言える、名の渡り方の向き</figcaption></figure>

名の渡り方は、原典で言える所までたどれます。カニンガムは 1992 年の報告で、最初のコードを出荷することを、借金にたとえました。technical debt の語そのものは、この報告には出てきません。ホロウィッツは「技術的負債と同じように」と書き、ブランクは記事の題で、組織の負債は技術的負債に似ている、と書いています。マネジメントの負債と組織の負債は、別の人が別に付けた名です。どちらも技術的負債になぞらえていますが、ブランクの記事の本文は、ホロウィッツに触れていません。借金のたとえから技術的負債へ、技術的負債から経営の側の二つの名へ、という向きです。pjdhiro は、技術的負債や理解負債というキャッチーな名は、経営の負債との構造の類似から付けられたのではないか、と推測しています。どちらが先かは、原典ではまだ確かめられていません。

ブランクは、技術的負債をリファクタリング（外から見える働きを変えずに中を作り直すこと）で返すように、組織の負債も作り直して返す、と書いています。ホロウィッツもブランクも、新しい会社が大きくなる場面の話として書いています。

</details>

### <span class="toc-sec"></span>心の側の形は、負債の名を持たない

自我の発達や心の課題では、過去が消化されないまま残ることが、いろいろな名で言われてきました。精神分析の固着や抑圧も、その一つです。固着の語の元は、フロイトの、性の欲動の発達の論です（参考：[自我の発達段階とは](developmental-stages.html#固着と退行段階が進んでも前のところへ戻ることがある)）。

思想家のケン・ウィルバーは、自己は段ごとにその段に自分を重ね、次の段へ進むときにその重なりを手放す、と書きました。次のどちらが起きても、その段に特有の病理が現れる、と書いています。

- 固着：手放すべきものを持ち続ける
- 抑圧：まだ消化しないうちに切り離す

<details><summary>詳しく — 自我の発達で、過去が消化されないまま残るわけ</summary>

ウィルバーは、前の段の自己は、固着が無ければ手放されるが、前の段の構造は梯子の段として残り、組み込まれなければならない、と書いています（1984 年）。

自我の発達の研究者クック＝グロイターも、後の段階は前の段階を含んで超える、と書いています。前の段階の見方は、今の経験の一部として残ります。人は、ふだんの中心の段階のほかに、後ろの段階も持っていて、ストレスの下ではそこを使うか、そこへ戻ります。生活の事情や環境、ストレスや病気で、一時的に、あるいは長く、前の段階へ戻ることもある、とも書いています（2013 年）。

心理学者のマズローは、なぜ前へ育つのが難しいのかを問い、満たされない欠乏の欲求には、人を引き留め、戻す力がある、と書きました。人の中には、恐れから安全にしがみつく力と、前へ進ませる力の両方があり、安全の欲求は成長の欲求より強く働く、と書いています。子どもは、次の一歩で挫かれたり、退けられたり、笑われたりしたときにだけ、そこに固着するか、戻る、とも書いています（1956 年）。

三人の言い方は違いますが、どれも、過去が消化されないまま残り、圧のかかった場面で表に出る形を書いているように見えます。このページは、それらを一つの論にまとめず、「[技術・経営・心・理解の負債を、負債の形につなぐ](debt-shapes.html)」の表の「自我の発達」の行に並べました。

</details>

### <span class="toc-sec"></span>中身を並べると、どこが同じなのか

技術的負債、マネジメント・組織の負債、自我の発達で残るもの、理解負債に、当ててみたイノベーションのジレンマを足した五つを、差ができてから返すまでの順の七つの欄で並べました。表は「[技術・経営・心・理解の負債を、負債の形につなぐ](debt-shapes.html)」にあります。このサイトの読みでは、次のように見えます。

- 同じ所：[負債の形](shape-of-debt.html)。後に回した差が積もり、圧のかかる場面で表に出る
- 違う所：積もる所と見え方。理解負債は、自我の発達で残るものやイノベーションのジレンマと同じく、動いているあいだは差が見えにくい側にある

### <span class="toc-sec"></span>負債の形は、どこにでもあるのか

<a id="cd-everywhere"></a>pjdhiro は、構造が似ていることから、負債の形は、いつの時代も、どんな対象に対しても起きてきた、と見ています。プログラムや会社の外では、次のものです。

- 人と人とのあいだの、貸し借り
- 心の成長と発達で、社会に合わせるのと引き換えに残る固着。心の成長に残る負債（参考：[一人の人生にも、同じ形の差は残るのか](#cd-life)）
- その文化で常識として取り繕われた誤解（参考：[生産装置の変化](production-apparatus.html#pa-flow)）

### <span class="toc-sec"></span>全体で見る視点は、欠けているのか

どの負債を負って進み、どれを返すのかを、一つずつでなく全体で見る視点が、どこにでも要るはずなのに、欠けている、と pjdhiro は見ています。その視点として pjdhiro が挙げるのは、ボストン・コンサルティング・グループのポートフォリオ・マネジメントです。負債に当てると、どこで借りて進み、どこで返すかを、全体のつり合いで見る視点、と読めます。

<details><summary>詳しく — ポートフォリオ・マネジメントは、何を組み合わせるのか</summary>

創業者のブルース・ヘンダーソンは、1970 年の小文で、会社は、成長の速さと市場の取り分の違う製品を組み合わせて持つべきだ、と書きました。成長の速い製品は、育つために現金を要し、成長の遅い製品は、余る現金を生みます。両方が同時に要る、というのです。負債への当てはめは、このページの読みです。

</details>

<details><summary>出典</summary>

出典：Cunningham (1992)「[The WyCash Portfolio Management System](http://c2.com/doc/oopsla92.html)」OOPSLA '92 Experience Report（著者のサイトの全文で確認。「Shipping first time code is like going into debt. A little debt speeds development so long as it is paid back promptly with a rewrite.」「Every minute spent on not-quite-right code counts as interest on that debt.」「Entire engineering organizations can be brought to a stand-still under the debt load of an unconsolidated implementation」「Although immature code may work fine and be completely acceptable to the customer, excess quantities will make a program unmasterable, leading to extreme specialization of programmers」。DOI は [10.1145/157709.157715](https://doi.org/10.1145/157709.157715)）／Horowitz (2012)「[Management Debt](https://a16z.com/management-debt/)」a16z、2012-01-19（著者の会社のサイトの本文で確認。「Like technical debt, management debt is incurred when you make an expedient, short-term management decision with an expensive, long-term consequence.」。破産は「you will eventually go management bankrupt」、見えない税は、評価と意見を返す仕組みを作らない例の「the larger payment will be a silent tax」、時とともに悪くなることとまとめての支払いは、一つの職に二人を置く例の「they tend to get worse over time」「make a lump sum payment by making the hard decision and putting one in the box」。語を作ったのは Joanne Bradford と末尾に書く）／Blank (2015)「[Organizational Debt is like Technical debt – but worse](https://steveblank.com/2015/05/19/organizational-debt-is-like-technical-debt-but-worse/)」著者のブログ、2015-05-19（本文で確認。「Organizational debt is all the people/culture compromises made to "just get it done" in the early stages of a startup.」。伸びている会社を混乱に変えうるは「organizational debt can turn a growing company into a chaotic nightmare」、思うより早く来るは「organizational debt was going to hit faster than they could imagine」、作り直すは「refactor」）／Freud『A General Introduction to Psychoanalysis』（Boni and Liveright, 1920。G. Stanley Hall の序を付けた英訳。米国でパブリックドメイン。Internet Archive の [1920 年版の写し](https://archive.org/details/generalintroduct00freuiala)で確認）。第 22 講「Theories of Development and Regression—Etiology」pp.294–296。二つの危うさは p.294 の「this development involves two dangers, inhibition and regression」。早い段階に止まって残ることは、移っていく民のたとえの「small groups or associations of these wandering peoples would stop on the way, and, while the majority passes on, they would settle down at these way-stations」、困難の前で戻ることと、途中に残したものが多いほど効くことは「The stronger the fixations in the process of development prove to be, the more readily will the function evade external difficulties by a regression back to those fixations」「The more they have left on the way, however, the greater is their chance of defeat」／ゴーマン 2025 の書誌と引いた文は、[理解負債とは](comprehension-debt-term.html#理解負債の語は何を指すのか)の出典／Henderson (1970)「[The Product Portfolio](https://www.bcg.com/publications/1970/strategy-the-product-portfolio)」BCG Perspectives（BCG のサイトの本文を、Wayback の記録〔2026-12-02〕で確認。「To be successful, a company should have a portfolio of products with different growth rates and different market shares」「High growth products require cash inputs to grow. Low growth products should generate excess cash. Both kinds are needed simultaneously.」）／Wilber (1984) の第一部・第二部の書誌は、畳み「[以前のやり方が残ること](#理解しないまま超えると何が残るのか)」の出典にあります（第一部は本文で確認。p.84 の、前の段の自己は固着が無ければ手放され、前の段の構造は梯子の段として残り組み込まれなければならない、p.85 の「Morbid preservation, in other words, is nothing but fixation」「Morbid negation … is simply repression」、p.94 の「If at any fulcrum there is morbid preservation (fixation) or morbid negation (splitting, dissociation, repression), a characteristic pathology emerges」。第二部は本文で確認。p.139 の、覆いを取る手法は気づきの外に置かれた面を気づきへ戻し、中心の自己に組み込み直す、p.153 の、止まっていた部分を解き放って発達の歩みへ戻す）／[Cook-Greuter (2013)](https://web.archive.org/web/20140928135208/http://www.cook-greuter.com/Cook-Greuter%209%20levels%20paper%20new%201.1%2714%2097p%5B1%5D.pdf)（本文で確認。p.2 の「Each later stage includes and transcends the previous ones. That is, the earlier perspectives remain part of our current experience and knowledge」、p.5 の「a place people employ or fall back to under stress」、p.7 の「temporary or permanent regression due to life circumstances, environment, stress and disease」。頁は論文の刷りの頁）／Maslow (1956) "Defense and growth", *Merrill-Palmer Quarterly* 3(1):36–47（本文で確認。パブリックドメイン。[Internet Archive が走査した誌面](https://archive.org/details/sim_merrill-palmer-quarterly_fall-1956_3_1)。p.37 の「the fixative and regressive power of ungratified deficiency-needs」と、安全にしがみつく力と前へ進ませる力の二組、p.40 の「Safety needs are prepotent over growth needs」、p.44 の「the person who is "stuck" in fixation, in rigid defenses, in safety measures which cut off the possibilities of growth. Neurosis is self-perpetuating」、p.45 の「Only if frustration, failure, disapproval, ridicule come at the next step does he fixate or regress」）／ほかの章で使うアフマド 2026・マートン 1974・ロジャーズ 1946 の書誌と引いた文は、「[技術・経営・心・理解の負債を、負債の形につなぐ](debt-shapes.html)」の出典

</details>

<p class="reader-lead"><span class="reader-lead__label">この章の答え</span>負債は、先に受け取り、あとで渡すと約束したものです。まだ無い先の価値を今使って、元手より大きく動けます。その代わり、返す約束が残り、負担は進んだあとで一気に見えます。技術・経営・心・理解負債には、後に回した差が積もり、圧のかかる場面で表に出る、という同じ形が見えます。どこで借り、どこで返すかを全体で見る視点は欠けている、と pjdhiro は見ています。負債の形は、見方の一つで、全部ではありません。</p>

<!--TURN-->

第一部では、理解負債と呼ばれる差が AI の前からあり、AI で変わったのは差の規模と速さと見つけにくさだ、と見ました。負債の形で見ると、先に受け取ったものに、あとで払う約束が残る、という形が、技術・経営・心にも見えました。

第二部では、似た差が過去にもあったのかを見ます。差は、どう書かれ、どう埋まり、その不利益を誰が払ったのでしょうか。

<!--/TURN-->

<!--PART:第二部|過去に、似たものはあったのか-->

## 社会が変わるたびに、同じ形の差は書かれてきたか

<!--OPEN-->

理解負債は、AI エージェントによって加速すると言われています。もし昔からあったのなら、次の二つに役立つかもしれません。

- 今の対処の手がかり：これまで人が、どう対処してきたか
- これからの見通し：これまで差が、どう広がり、どう埋まってきたか

### <span class="toc-sec"></span>社会が変わるたびに、追いつかないと書かれてきた

<a id="cd-info"></a><a id="cd-eras"></a>当時の人が書いた文から、その一部を並べます。

<div class="tablefit ks-stack">

| 変化 | 何が速く、多くなったか | 追いつかないものとして書かれたこと |
|---|---|---|
| 文字 | 書かれて残る言葉 | 学ぶ人の魂に忘れることをもたらし、知恵でなく知恵の見かけを与える（プラトン『パイドロス』の王の言葉。章「[道具は、薬でもあり毒でもあるのか](#道具は薬でもあり毒でもあるのか)」） |
| 活版印刷 | 刷る人と、新しい本。とくにドイツで、刷る人が数えきれないほどいる。どこにでも新しい本の群れが飛んでくる（エラスムス『格言集』） | 一冊ずつに知る価値があっても、その数そのものが学ぶことを大きく妨げる。無学で、人をそしり、あおるような小冊子の群れのせいで、実りのある本までが実りを失う（エラスムス『格言集』） |
| 蒸気と機械 | 手でしていた仕事を、機械がより速く行う。外の仕事だけでなく、内の働きも機械で扱われる（カーライル 1829） | 人は、手だけでなく、頭と心まで機械のようになった（カーライル 1829） |
| 蒸気・新聞・電信・電話 | 西部の小さな町の卸の値下げまで、一時間もしないうちに国じゅうに知られる（ビアード 1881） | 神経質（nervousness）が急に増えたいちばんの原因は、蒸気の力・定期の新聞・電信・科学・女性の知的な活動を持つ近代の文明だ。神経が仕事と心労に耐える力は、それに向けられる求めほどには増えなかった。とくにこの四半世紀、電信と鉄道に押されて、頭を使う仕事の仕方と刺激が、平均の脳の発達をはるかに越えて増えた（ビアード 1881） |
| 所有と経営の分かれ | 所有と経営が分かれ、株を売り買いする市場が育つ（ケインズ 1936） | 経営せず、会社の事情にとくに通じていない人の持ち分が増え、株を持つ人や買おうとしている人の値付けの中にある、本当の知識が、大きく減った（ケインズ 1936） |
| 研究の記録 | 研究の山が積み上がり、人の経験の総和が、とてつもない速さで広がる（ブッシュ 1945） | 出版は、記録を本当に使う力をはるかに越えて広がった。調べる人は、何千人もの結論をつかむ時間もない。その迷路をたどる手段は、帆船の時代のままだ（ブッシュ 1945） |
| 情報の豊かさ | 情報 | 情報の豊かさは、注意の貧しさを生む（サイモン。参考：[AI の時代に、差になるスキルは何か](capacity-after-ai.html#注意は思考の手前にあるのかもしれない)） |
| 検索 | インターネットの大きなデータベースを探し、ときに書き足すこと。図書館で何日もかかった調べものが、数分で済む（カー 2008） | 本や長い記事に浸ることが難しくなり、二、三ページで集中がそれはじめる。ネットは、集中し、じっくり考える力を削っているようだ（カーが自分のこととして書く。カー 2008） |
| AI | 生成されるコード | チームが理解できるより速くコードを作ると、理解負債が生まれる（ゴーマン 2025） |

</div>

### <span class="toc-sec"></span>並べたどの文にも、同じ形の差がある

使うものが速く、多くなり、受け止める力が追いつかない差です。追いつかないものの中身（知恵・学ぶこと・頭と心・神経・値付けの知識・記録を使う力・注意・集中・理解）は、時代ごとに違います。

### <span class="toc-sec"></span>差は、得と一緒に語られている

負債の二つの面と同じく、進む面と、あとに残る面が、一つの変化の中に並んでいます。

- 文字：記憶と知恵の薬として差し出された
- 機械：カーライルは、機械が人の力を大きくし、より良く食べ、着て、住めるようにしたことを先に認めてから、頭と心の話に移っている
- 検索：カーは、集中がそれるようになったと書いたすぐあとで、ウェブが書き手の自分には天の恵みだったと認め、その恵みには代償がある、と続けている

### <span class="toc-sec"></span>時代ごとに残った誤解も、積もった理解負債なのか

pjdhiro は、高い段階で生まれた言葉が、唯一の正解として消化したい欲求に応える解説で広まると、満足は本物のまま、誤解も一緒に広がる、と見ています（参考：[生産装置の変化](production-apparatus.html#pa-flow)）。この流れでは、誰も騙していないのに、誤解が常識として残ります。それも、積もった理解負債なのかもしれない、とこのページは読みます。
<!--UML:assoc 生産装置の変化 | 言葉が解説で広まると、誤解も一緒に広がる-->

### <span class="toc-sec"></span>表からは、分からないこと

表が示すのは、似た差を嘆いた文が、時代ごとに書かれてきたことまでです。次のことは分かりません。

- 差が実際にどれほど積もり、後の世代に何が残ったか
- 嘆きのうち、どれが当たり、どれが外れたか（次の節で、六つを後の研究と並べる）
- 言葉が生まれた時代（当時の人の文が残りえないので、表に入れていない）


### <span class="toc-sec"></span>嘆きは、どこまで当たっていたのか

<a id="cd-lament-check"></a>嘆きのうち六つに、関わりのある後の研究を並べます。どの研究を並べるかは、このページが選びました。

<div class="tablefit ks-stack">

| 嘆き | 後の研究で分かったこと | その研究からは、言えないこと |
|---|---|---|
| 文字は、学ぶ人に忘れることをもたらす（プラトン） | 札合わせの前に札を書き留め、その紙を不意に取り上げられた人は、書き留めずに覚えた人より、札の場所を覚えていなかった。札の絵柄は、同じくらい覚えていた（エスクリットとマー 2014） | 一回の遊びでの記憶の話で、文字を使う社会の記憶や知恵のことではない |
| 文明のせいで、神経質が急に増えた（ビアード） | ビアードが広めた神経衰弱という診断は、ロンドンのある病院で、1890 年代の終わりから 1930 年まで退院した人の 6〜11% を占め、そのあとほとんど消えた。病が無くなったのでなく、心の病の診断に分け直された、と著者は結論する（テイラー 2001） | 一つの病院の記録。文明が原因だったかは、確かめていない |
| 株の値付けの中の、本当の知識が減った（ケインズ） | 1962〜2016 年のアメリカで、株の値段から先の利益を読み取れる度合いは、大きな会社の組（S&P 500）では上がり、上場する会社の全体では下がった（ファルブーディほか 2019） | ケインズが書いた 1936 年より前と比べたものではない。測ったのは値段で、株を持つ人の知識ではない |
| 研究の記録が、使う力を越えて増えた（ブッシュ） | 論文が多く出る分野ほど、引用が、すでによく引かれている論文に集まり、新しい論文がよく引かれるようになることは少ない（チューとエヴァンズ 2021） | 測ったのは引用のされ方で、調べる人の理解ではない |
| 情報の豊かさは、注意の貧しさを生む（サイモン） | 一つの話題に多くの人の注意が集まる期間は、短くなっていた。Twitter で上位 50 に入った話題の印（ハッシュタグ）は、2013 年には平均 17.5 時間、2016 年には 11.9 時間とどまった。論文の引用と Wikipedia では、この変化はほとんど見られなかった（ロレンツ＝シュプレーンほか 2019） | 測ったのは大勢の注意の移り方で、一人の集中する力ではない |
| ネットは、集中し、じっくり考える力を削っているようだ（カー） | 集中の試験の点は、1990 年から 2021 年まで、32 か国の 21,291 人分で比べると、大人では下がらず、ほどほどに上がっていた。子どもでは、はっきりした変化が無かった（アンジェイェフスキほか 2024）。一方、同じような文章を紙と画面で読み比べた研究を集めると、紙のほうがよく理解できていた（デルガドほか 2018） | どちらも、本や長い記事に浸る力が、ネットのせいで減ったかは測っていない |

</div>

表から読めるのは、嘆きは丸ごと当たったのでも、丸ごと外れたのでもなさそうだ、ということです。次の三つは、このページの読みです。

- **嘆きに近いことが、測れる形で見えた例がある。** 書き留めた札の場所、論文の引用、話題に注意が集まる期間
- **一つの嘆きの中でも、分かれる。** 株の値付けは、大きな会社と全体で逆に動いた。ネットの嘆きは、集中の試験では見えず、画面での読み取りでは見えた
- **名前が替わって、見えにくくなった例がある。** 神経衰弱は、別の診断の名に分かれた

印刷と機械の嘆きは、並べられる研究をまだ見つけていません。「頭と心まで機械のようになった」のように、何を測れば確かめたことになるのかが、決めにくい嘆きもあります。

<details><summary>注 — 集中の試験と、読み比べの研究について</summary>

- 集中の試験は、似た印を見分けて消していく 8〜10 分ほどのもの（d2）。カーの嘆きが外れた、とまでは言えない
- ドイツ語圏だけで見ると、大人の点の伸びは、統計でははっきりしなかった
- 子どもでは、誤りの数が増えていた。著者は、急いで答える受け方が増えたのかもしれない、と読んでいる
- 読み比べで紙がまさったのは、説明の文章を使った研究で、物語だけを使った研究では差が見えなかった。差の大きさは、小さめ（g = −0.21）

</details>

<details><summary>出典</summary>

出典：Carlyle「Signs of the Times」*Edinburgh Review*, 1829（『Critical and Miscellaneous Essays』Vol. I〔Chapman & Hall の Shilling Edition〕の [Internet Archive の写し](https://archive.org/details/criticalmiscella0001carl)で本文を確認。機械の時代と暮らしが良くなったことは pp.100–101 の「It is the Age of Machinery, in every outward and inward sense of that word」「the living artisan is driven from his workshop, to make room for a speedier, inanimate one」、内の働きも機械では同じ頁の「Not the external and physical alone is now managed by machinery, but the internal and spiritual also」、頭と心は p.103 の「Men are grown mechanical in head and in heart, as well as in hand」）／Beard『American Nervousness: Its Causes and Consequences』Putnam, 1881（[Internet Archive の写し](https://archive.org/details/cu31924031269248)〔コーネル大学図書館〕で本文を確認。五つの特徴は序文 p.vi の「The chief and primary cause of this development and very rapid increase of nervousness is modern civilization, which is distinguished from the ancient by these five characteristics: steam-power, the periodical press, the telegraph, the sciences, and the mental activity of women」、卸の値下げが知られる速さは p.105 の「every cut in prices in wholesale lines in the smallest of any of the Western cities, becomes known in less than an hour all over the Union」、求めと耐える力の差は p.138 の「The capacity of the nervous system for sustained work and worry has not increased in proportion to the demands for work and worry that are made upon it」「under the press and stimulus of the telegraph and railway, the methods and incitements of brain-work have multiplied far in excess of average cerebral development」）／Erasmus『Adagiorum chiliades quatuor cum sesquicenturia』（Oliva Roberti Stephani, 1558。ナポリ国立図書館の本を走査した [Internet Archive の写し](https://archive.org/details/bub_gb_q9o5RQWC6M8C)で本文を確認）の「Festina lente」（ゆっくり急げ。Chil. II, Cent. I, 1）の項。「Iam typographorum innumerabilis turba contundit omnia, praesertim apud Germanos」「Vbi terrarum non volitant nouorum libellorum examina? quorum si singuli adferrent aliquid scitu dignum, tamen ipsa turba studiis vehementer officeret」「horum turba facit vt frugiferis etiam libellis suus pereat fructus」。horum が指すのは、直前に並ぶ「ineptis, indoctis, maledicis, famosis, rabiosis, impiis ac seditiosis」の小冊子。この段が何年の版で足されたかは確かめていない／Keynes『The General Theory of Employment, Interest and Money』（Macmillan, 1936。インドのデジタル図書館の [Internet Archive の写し](https://archive.org/details/in.ernet.dli.2015.50092)で本文を確認）の第 12 章。所有と経営の分かれは p.150 の「With the separation between ownership and management which prevails to-day and with the development of organised investment markets」、知識が減ったことは p.153 の「the element of real knowledge in the valuation of investments by those who own them or contemplate purchasing them has seriously declined」／Bush「As We May Think」*The Atlantic Monthly*, 1945 年 7 月号（The Atlantic の許しを得て載せた、と頭に書かれた写しを、W3C が [自分のサイト](https://www.w3.org/History/1945/vbush/vbush.txt) に置いたもので本文を確認。頁は無い）の第 1 節。「There is a growing mountain of research」「The investigator is staggered by the findings and conclusions of thousands of other workers - conclusions which he cannot find time to grasp」「publication has been extended far beyond our present ability to make real use of the record. The summation of human experience is being expanded at a prodigious rate」「the same as was used in the days of square-rigged ships」／Carr「Is Google Making Us Stupid? What the Internet is doing to our brains」*The Atlantic*, 2008 年 7・8 月号（出版社のページは今は購読の案内が出て途中から読めないので、[Wayback に残る出版社のページ（2012-08-17 の記録）](https://web.archive.org/web/20120817064752/http://www.theatlantic.com:80/magazine/archive/2008/07/is-google-making-us-stupid/306868/)で本文を確認。頁は無い）の、冒頭の HAL の段のあとの三段。「searching and surfing and sometimes adding to the great databases of the Internet」「The Web has been a godsend to me as a writer」「Research that once required days in the stacks or periodical rooms of libraries can now be done in minutes」「Now my concentration often starts to drift after two or three pages」「But that boon comes at a price」「what the Net seems to be doing is chipping away my capacity for concentration and contemplation」／Andrzejewski, Zeilinger & Pietschnig (2024)「[Is there a Flynn effect for attention? Cross-temporal meta-analytical evidence for better test performance (1990–2021)](https://doi.org/10.1016/j.paid.2023.112417)」*Personality and Individual Differences* 216, 112417（CC BY 4.0。ウィスコンシン大学の授業の頁に置かれた[出版社の版の写し](https://internet.psych.wisc.edu/wp-content/uploads/532-Master/532-UnitPages/Unit-09/Andrzejewski_PID_2024.pdf)で本文を確認。大人の伸びと子どもは要旨の「moderate generational test score gains in concentration performance in adults, but not children」、ドイツ語圏は p.7 の「The time trends for CP in adults found in the main analysis were not observed in the DACH region」、子どもの誤りは p.8 の「a moderate-to-large significant increase in overall errors」）／Eskritt & Ma (2014)「[Intentional forgetting: Note-taking as a naturalistic example](https://doi.org/10.3758/s13421-013-0362-1)」*Memory & Cognition* 42(2), pp.237–246（著者の大学が置いた写しの [Wayback の記録](https://web.archive.org/web/20220709002417/https://www.msvu.ca/wp-content/uploads/2020/05/eskritt2020ma202014.pdf)で本文を確認。要旨の「the study group remembered significantly more location information than did the note-taking group」。学生 94 人の実験 1）／Taylor (2001)「[Death of neurasthenia and its psychological reincarnation](https://doi.org/10.1192/bjp.179.6.550)」*British Journal of Psychiatry* 179(6), pp.550–557（出版社のページで本文を確認。クイーンスクエア病院の年報。要旨の「Neurasthenia accounted for 6–11% of total discharges from the late 1890s to 1930, when it virtually disappeared」「Neurasthenia did not disappear, but was reclassified into psychological diagnoses」）／Farboodi, Matray, Veldkamp & Venkateswaran「Where Has All the Data Gone?」2019 年 10 月の稿（ペンシルベニア大学ウォートン校が置いた[写し](https://fnce.wharton.upenn.edu/wp-content/uploads/2019/10/VeldkampFMVV_DataGone_Oct2019.pdf)で本文を確認。「For small firms, and for the entire sample, price informativeness declines」。のちに *Review of Financial Studies* 35(7), 2022, pp.3101–3138 に載った。S&P 500 の組で上がったことは、先に Bai, Philippon & Savov の [2014 年 4 月の稿](https://www.stern.nyu.edu/sites/default/files/assets/documents/NYU-%20Philippon%20Savov.pdf)〔ニューヨーク大学が置いた写し〕が示した。この稿は、全体で下がったのは会社の顔ぶれが変わったためだろう、と読む）／Chu & Evans (2021)「[Slowed canonical progress in large fields of science](https://doi.org/10.1073/pnas.2021636118)」*PNAS* 118(41), e2021636118（[PMC の全文](https://pmc.ncbi.nlm.nih.gov/articles/PMC8522281/)で本文を確認。「citations flow disproportionately to already well-cited papers」「new papers are unlikely to ever become highly cited」）／Lorenz-Spreen, Mønsted, Hövel & Lehmann (2019)「[Accelerating dynamics of collective attention](https://doi.org/10.1038/s41467-019-09311-w)」*Nature Communications* 10, 1759（[PMC の全文](https://pmc.ncbi.nlm.nih.gov/articles/PMC6465266/)で本文を確認。「in 2013 a hashtag stayed within the top 50 for 17.5 hours on average, a number which gradually decreases to 11.9 hours in 2016」「For scientific citations and traffic on Wikipedia pages, there is negligible growth of relative gains and losses」）／Delgado, Vargas, Ackerman & Salmerón (2018)「[Don't throw away your printed books](https://doi.org/10.1016/j.edurev.2018.09.003)」*Educational Research Review* 25, pp.23–38（著者がバレンシア大学のサイトに置いた[著者稿](https://www.uv.es/lasalgon/papers/Delgado%202018%20dont%20throw%20away%20your%20printed%20books.pdf)で本文を確認。2000〜2017 年の 54 の研究）／Gandhi『Indian Home Rule』Fifth Edition, Ganesh & Co., Madras, 1922（1909 年にグジャラート語で書かれた『ヒンド・スワラージ』の英訳。[Project Gutenberg の写し](https://www.gutenberg.org/ebooks/40461)で本文を確認。鉄道は Chapter IX「The Condition of India (Continued): Railways」の「It must be manifest to you that, but for the railways, the English could not have such a hold on India as they have.」、体の限りと途方に暮れることは Chapter X「The Condition of India (Continued): The Hindus and the Mahomedans」の「man is so made by nature as to require him to restrict his movements as far as his hands and feet will take him」「God set a limit to a man's locomotive ambition in the construction of his body.」「In thus attempting the impossible, man comes in contact with different natures, different religions and is utterly confounded.」）／ゴーマン 2025 の書誌と引いた文は、[理解負債とは](comprehension-debt-term.html#理解負債の語は何を指すのか)の出典。日本語は Claude の訳

</details>

<p class="reader-lead"><span class="reader-lead__label">この章の答え</span>使うものが速く、多くなり、受け止める力が追いつかない差は、社会が変わるたびに書かれてきました。どれも、得と一緒に語られています。後の研究と並べると、嘆きに近いことが見えた面と、見えなかった面とがありました。昔からあったのなら、今の対処の手がかりと、これからの見通しになります。</p>

## 理解されないまま受け継がれた技術や常識の差は、どう埋まったのか

<!--OPEN-->

<a id="cd-past"></a>前の章で見た似た差は、そのあと、どう埋まったのでしょうか。

### <span class="toc-sec"></span>技術の差の埋まり方は、六つに分けられる

仕組みが分からないまま世の中で使われた技術の例を、医療・環境・計算機から並べます。どの例を選び、どう分けたかは、このページがしたことです。

<div class="tablefit ks-stack">

| 埋まり方 | 例 | 原典に書かれていること |
|---|---|---|
| 科学が、何世代も遅れて追いつく | アスピリン | 1899 年に売り出された（スネイダー 2000）。どの仕組みで効くのかは、1971 年まで定まらなかった（ウッド 2015） |
| 仕組みは埋まらず、試して効いた結果を、使い続ける根拠にする | 全身麻酔・電気けいれん療法 | 麻酔は見つかって 170 年を超えたが、仕組みは一つの標的に絞られず、多くの標的が見つかっている（ヘミングスほか 2019）。電気けいれん療法は 1938 年に始まり、仕組みはまだ明らかでない。1950 年代の初めまでに、筋弛緩と麻酔を入れた（ガズダグとウンガーリ 2019） |
| 害が出てから、規制・禁止・置き換えで止める | 有鉛ガソリン・アスベスト・フロン | 有鉛ガソリンは 1923 年に売り出され（マクファーランドほか 2022）、米国では 1996 年に売ることが禁じられた。アスベストは、最初にさらされてから中皮腫が出るまで平均で約 40 年かかる（欧州環境庁 2001）。フロンは、大気に出たあとどうなるかが分からないまま使われ、ひどく減ってから本格の交渉が始まった（欧州環境庁 2001） |
| 期限が来て、まとめて払う | 2000 年問題 | 1950〜60 年代に、記憶装置の高さへの短い間のしのぎとして始まった（米国上院 2000 年問題特別委員会 1999）。手持ちの仕組みの一覧が不正確か無かった所で、期限の前に、初めて文書を作った組織もあった（同 2000） |
| 埋まらないまま、作り直しの途中にある | COBOL の基幹系・機械学習 | 米国の政府の古い仕組みは、知る人を見つけにくく、三つの省には作り直しの計画が文書で無かった（米国会計検査院 2019）。大きなモデルが単純だと言える厳密な物差しは、まだ見つかっていない（チャンほか 2017） |
| 理解が無いので、作り方を変えたとき効き目を失う | 壊血病と柑橘 | リンドの試しは、病の仕組みの理論でなく、管理された経験に基づいていた。リンドが勧めた濃い汁は煮詰めて作り、熱は生の汁のビタミン C の多くを壊す（トレーラー 2003） |

</div>

### <span class="toc-sec"></span>理解が追いつく前に扱った例のほうが多い

この読みは、このページのものです。

- 理解が追いついて埋まった例もある（アスピリン）
- 理解が追いつく前に、害が出てからの規制や禁止、期限、作り直しで差を扱った例のほうが多い
- 理解の差は、使い続けているときだけでなく、作り方や材料を変えたときにも表に出る
<!--UML:attr 過去の埋まり方 | 害が出てからの規制や作り直し-->

### <span class="toc-sec"></span>仕組みが分からなくても、損を生まなかった例もある

ローマのコンクリートは何千年も残ってきましたが、長持ちする仕組みはまだ謎とされ、作り方の順も曖昧なままです（シーモアほか 2023）。

### <span class="toc-sec"></span>長く残った誤解は、どう改まったのか

<a id="cd-inherited"></a>理解の差は、常識や制度の中にも残ります。次の四つは、誤りが分かる材料が出たあとも、しばらく続いた例です。例の選び方と、何が働いたかの整理は、このページのものです。

<div class="tablefit ks-stack">

| 例 | 誤りが分かる材料 | 改まった時 | 改まるときに働いたもの |
|---|---|---|---|
| ハンセン病の強制隔離 | 遅くとも 1960 年には、隔離の必要が失われていた（熊本地裁の判決） | 1996 年に、法が廃止された | 廃止には、厚生省で担当だった大谷藤郎が大きな役割を果たした。患者の会が 1963 年などに出した改正の要望は、政策に反映されていなかった（検証会議 2005） |
| 陸軍の脚気と白米 | 海軍が 1884 年に食事を替えると、患者が大きく減った（スギヤマとセイタ 2013） | 陸軍は、日露戦争のさなかに麦を送った | 医務局を通さない、陸軍大臣の命令（ベイ 2008） |
| 乳児のうつぶせ寝 | 1970 年には、二つの研究を合わせれば害が見えた | 英国では 1991 年に、公の呼びかけが始まった | 1986 年からの研究と、公の呼びかけ（ギルバートほか 2005） |
| 胃潰瘍の原因はストレスと酸 | 1982 年に、患者の胃から菌を培養できた | 1994 年の合意会議で、まず菌を除くことになった | 試験の積み重ねと、専門家の合意の場（マーシャル 2005） |

</div>

### <span class="toc-sec"></span>全部を理解する前でも、害は減らせた

海軍の高木兼寛は、脚気の原因を、たんぱく質の不足と考えていました。ビタミン B1 の不足だとは、まだ知りませんでした（スギヤマとセイタ 2013）。それでも、比べて確かめることで、害を減らせた例です。

### <span class="toc-sec"></span>清算には、どんな形があるのか

六つの埋まり方は、清算の形としても読めます。考えられるのは、次の三つです。埋まり方との重ね方は、このページの読みです。

- **返す。** 根拠をたどり、誤解を直す。科学が追いつく形は、これに近く見える
- **畳む。** 前提が通用しなくなった仕組みを終え、残った負担を誰かが引き受ける。害の後に禁止や置き換えで止める形は、これに近く見える
- **土台ごと替わる。** 働き方や学び方が変わり、何を知っておくべきかが変わる

<details><summary>出典</summary>

出典：Sneader「The discovery of aspirin: a reappraisal」*BMJ* 321, 2000, pp.1591–1594（[PMC の全文](https://pmc.ncbi.nlm.nih.gov/articles/PMC1119266/)で本文を確認。「This was marketed in 1899 under the registered trademark of Aspirin.」）／Wood「From plant extract to molecular panacea: a commentary on Stone (1763)」*Philosophical Transactions of the Royal Society B* 370, 2015, 20140317（[PMC の全文](https://pmc.ncbi.nlm.nih.gov/articles/PMC4360122/)で本文を確認。「the mechanism of action of aspirin and related drugs remained uncertain until 1971」）／Hemmings ほか「Towards a Comprehensive Understanding of Anesthetic Mechanisms of Action: A Decade of Discovery」*Trends in Pharmacological Sciences* 40, 2019, pp.464–481（[PMC の全文](https://pmc.ncbi.nlm.nih.gov/articles/PMC6830308/)で本文を確認。「Since the discovery of anesthesia over 170 years ago」「rather than closing in on a unitary target, multiple approaches consistently reveal multiple targets」）／Gazdag & Ungvari「Electroconvulsive therapy: 80 years old and still going strong」*World Journal of Psychiatry* 9, 2019, pp.1–6（[PMC の全文](https://pmc.ncbi.nlm.nih.gov/articles/PMC6323557/)で本文を確認。「April 11, 1938」「the mechanism of action of ECT remains to be elucidated」「muscle relaxation and anaesthesia were introduced by the early 1950s」）／McFarland, Hauer & Reuben「Half of US population exposed to adverse lead levels in early childhood」*PNAS* 119(11), 2022, e2118631119（[出版社の全文](https://doi.org/10.1073/pnas.2118631119)で本文を確認。「Leaded gasoline was first sold in 1923」）／EEA『Late lessons from early warnings: the precautionary principle 1896–2000』Environmental issue report No 22, 2001（[EEA の PDF](https://www.eea.europa.eu/en/analysis/publications/environmental_issue_report_2001_22/environmental_issue_report_2001_22/@@download/file) で本文を確認。アスベストは p.55 の「The average latent period between first exposure and the mesothelioma cancer appearing was about 40 years」、フロンは pp.82–83 の「it was not known what happens to CFCs when they are released to the atmosphere」と p.82 の「Serious negotiations did not begin until severe depletion had occurred」）／米国の有鉛ガソリンの禁止は、EPA の 1996 年 1 月 29 日の発表（[EPA の記録](https://www.epa.gov/archive/epa/aboutepa/epa-takes-final-step-phaseout-leaded-gasoline.html)で本文を確認）「Effective January 1, 1996, the Clean Air Act banned the sale of the small amount of leaded fuel」（マクファーランドほか 2022 も 1996 年の禁止に触れる）／U.S. Senate Special Committee on the Year 2000 Technology Problem『Investigating the Impact of the Year 2000 Problem』S. Prt. 106-10, 1999（[govinfo の PDF](https://www.govinfo.gov/content/pkg/GPO-CPRT-106sprt10/pdf/GPO-CPRT-106sprt10.pdf) で本文を確認。pp.7–8 の「started as an innocuous short-term solution to the oppressively high cost of computer memory in the 1950s and 1960s」）と『Y2K Aftermath – Crisis Averted, Final Committee Report』2000（[govinfo の PDF](https://www.govinfo.gov/content/pkg/GOVPUB-Y1_3-PURL-LPS90964/pdf/GOVPUB-Y1_3-PURL-LPS90964.pdf) で本文を確認。pp.17–18 の「IT inventory was inaccurate or absent」「created system documentation for the first time」）／GAO「Information Technology: Agencies Need to Develop Modernization Plans for Critical Legacy Systems」GAO-19-471, 2019（[GAO の PDF](https://www.gao.gov/assets/gao-19-471.pdf) で本文を確認。「Agencies have had difficulty finding employees with such knowledge」「The Departments of Education, Health and Human Services, and Transportation did not have documented modernization plans」）／Zhang ほか「Understanding deep learning requires rethinking generalization」ICLR 2017（[arXiv:1611.03530](https://arxiv.org/abs/1611.03530) で本文を確認。「we have yet to discover a precise formal measure under which these enormous models are simple」）／Tröhler「James Lind and scurvy: 1747 to 1795」*JLL Bulletin*, 2003（[James Lind Library の本文](https://www.jameslindlibrary.org/articles/james-lind-and-scurvy-1747-to-1795/)で確認。「Lind's experiment had not been based on pathophysiological theory, but rather "controlled empiricism"」「heat destroys much of the ascorbic acid in fresh juice」）／Seymour ほか「Hot mixing: Mechanistic insights into the durability of ancient Roman concrete」*Science Advances* 9, 2023, eadd1602（[PMC の全文](https://pmc.ncbi.nlm.nih.gov/articles/PMC9821858/)で本文を確認。「Ancient Roman concretes have survived millennia, but mechanistic insights into their durability remain an enigma」「the exact order of operations for Roman mortar production … remains ambiguous」）／厚生労働省『ハンセン病問題に関する検証会議 最終報告書』2005 の「第一 熊本地裁判決と真相究明」（[厚生労働省の PDF](https://www.mhlw.go.jp/topics/bukyoku/kenkou/hansen/kanren/dl/4a2.pdf) で本文を確認。判決の「遅くとも昭和 35 年以降においては、すべての入所者及びハンセン病患者について隔離の必要性が失われた」）と「第五 らい予防法の改廃が遅れた理由」pp.155–167（[厚生労働省の PDF](https://www.mhlw.go.jp/topics/bukyoku/kenkou/hansen/kanren/dl/4a17.pdf) で本文を確認。p.159 の「「らい予防法」廃止に大きな役割を果たした大谷藤郎」、p.164 の「1963年、1984年、1988年、1991年の改正要望が政策に反映されなかった」、担当だったことは p.165）／Bay「Beriberi, Military Medicine, and Medical Authority in Prewar Japan」*Japan Review* 20, 2008, pp.111–156（[国際日本文化研究センターの PDF](https://nichibun.repo.nii.ac.jp/record/227/files/JN2004.pdf) で本文を確認。p.124 の「sidestepped the Bureau and ordered barley sent to the front」）／Sugiyama & Seita「Kanehiro Takaki and the control of beriberi in the Japanese Navy」2013（[James Lind Library の頁](https://www.jameslindlibrary.org/articles/kanehiro-takaki-and-the-control-of-beriberi-in-the-japanese-navy/)で本文を確認）／Gilbert, Salanti, Harden & See「[Infant sleeping position and the sudden infant death syndrome](https://doi.org/10.1093/ije/dyi088)」*International Journal of Epidemiology* 34, 2005, pp.874–887（[インスブルック医科大学に置かれた写し](https://epidownload.i-med.ac.at/download/public/LV%20Ulmer/uebungen/uebung%20metaanalyse%20sids%20lesen/gilbert_2005_sidsmeta.pdf)で本文を確認。要点の「contrary to evidence available from 1970 that this was likely to be harmful」）／Marshall「Helicobacter Connections」ノーベル講演 2005（[ノーベル財団の PDF](https://www.nobelprize.org/uploads/2018/06/marshall-lecture.pdf) で本文を確認。p.276 の 1994 年の合意会議）。日本語は Claude の訳

</details>

<p class="reader-lead"><span class="reader-lead__label">この章の答え</span>理解が追いついて埋まった差は、一部でした。多くは、害が出たあとの規制や、期限や、作り直しで扱われ、埋まらないまま使い続けているものもあります。このページが並べた、常識や制度に残った誤解の四つの例では、誤りが分かる材料が出てからも、改まるまでに十年から数十年かかっていました。</p>

## その不利益は、誰が払ったのか

<!--OPEN-->

<a id="cd-who-paid"></a><a id="負債は誰が返すのか"></a>差が埋まるまでのあいだ、その不利益は、誰が払ったのでしょうか。

### <span class="toc-sec"></span>過去の例では、誰が払ったのか

前の章の例のうち、原典に払った人が書かれているものを並べます。

- 有鉛ガソリン：2015 年までに、鉛は 8 億 2 千万を超える IQ の点の損失をもたらした、と見積もられている（マクファーランドほか 2022）。納税者・医療・経済の負担も大きかった（欧州環境庁 2013）
- アスベスト：作り手の利益は、病の害の費用でほとんど減らなかった。費用は、病を負った労働者・その家族・医療・保険・建物の持ち主へ「外に出された」（欧州環境庁 2001）
- COBOL の基幹系：米国の政府の IT の支出の約 8 割は、今ある仕組みの運用と保守に使われている（米国会計検査院 2019）
- 機械学習：中身の見えないモデルで利益を得る会社は、一つ一つの予測の質に責任を負うとは限らない。長すぎる刑を受けた人は何年も苦しみうるが、作った会社は影響を受けない（ルディン 2019）
- 脚気：日露戦争で、約 25 万件の脚気が出て、2 万 7 千人を超える人が亡くなった（ベイ 2008）
- ハンセン病：隔離された人は、社会の中で平穏に生活する権利を侵害された（熊本地裁の判決）
- うつぶせ寝：1974 年から 1991 年に、イングランドとウェールズで、約 1 万 1 千人の乳児が余分に亡くなった、と著者は粗く見積もっている（ギルバートほか 2005）
- 逆向きの例：リチウムは、仕組みがはっきりしないことが、使うのをためらわせてきた、と書かれている（チャタジーほか 2022）

### <span class="toc-sec"></span>払ったのは、決める場から遠い人が多い

この読みは、このページのものです。

- 害が出るまでが長いものほど、払う人は、作った人から遠い人（使った人・その子・先の世代）になっている
- 害が早く出た例でも、払ったのは、やり方を決める場にいなかった人だった（兵士・患者・乳児）
- 作った人がいなくなったあとは、使い続ける組織や納税者が払っている
- 仕組みが分からないことが、効く治療をためらわせ、受けられなかった人が払う向きもある

<details><summary>出典</summary>

出典：McFarland ほか 2022 の書誌は、章「[理解されないまま受け継がれた技術や常識の差は、どう埋まったのか](#cd-past)」の出典（「lead is responsible for the loss of 824,097,690 IQ points as of 2015」）／EEA Report No 1/2013『Late lessons from early warnings: science, precaution, innovation』の第 3 章、Needleman & Gee「Lead in petrol 'makes the mind give way'」pp.46–65（[EEA の第 3 章の PDF](https://www.eea.europa.eu/en/analysis/publications/late-lessons-2/late-lessons-chapters/late-lessons-ii-chapter-3/@@download/file) で本文を確認。p.62 の「The health and other costs … to the taxpayer, the Health service and to the economy have been huge」）／EEA 2001 の書誌は同じ出典（[EEA の PDF](https://www.eea.europa.eu/en/analysis/publications/environmental_issue_report_2001_22/environmental_issue_report_2001_22/@@download/file)）。p.58 の「These profits suffered little from the ill health and contamination costs of asbestos, which were 'externalised' onto workers with disease, their families, the health service, insurance carriers and building owners」／GAO-19-471 の書誌は同じ出典（[GAO の PDF](https://www.gao.gov/assets/gao-19-471.pdf)）。「About 80 percent of this amount is used to operate and maintain existing IT investments」／Rudin「Stop explaining black box machine learning models for high stakes decisions and use interpretable models instead」*Nature Machine Intelligence* 1, 2019（[arXiv:1811.10154](https://arxiv.org/abs/1811.10154) の版で本文を確認。§3 の「the companies that profit from these models are not necessarily responsible for the quality of individual predictions」「whereas the company that constructed this complicated model is unaffected」）／Chatterjee, Beaulieu & Ahmad, *Frontiers in Molecular Neuroscience* 15, 2022, 1028963（[PMC の全文](https://pmc.ncbi.nlm.nih.gov/articles/PMC9731798/)で本文を確認。「Lithium is the most mysterious drug used in psychiatry」「Hesitancy toward lithium may be explained by」「a lack of clear mechanisms」）／検証会議 2005・ベイ 2008・ギルバートほか 2005 の書誌は、章「[理解されないまま受け継がれた技術や常識の差は、どう埋まったのか](#cd-past)」の出典（Bay p.123 の「approximately 250,000 cases of beriberi with over 27,000 deaths」、Gilbert ほかの「11 000 excess deaths」）。日本語は Claude の訳

</details>

### <span class="toc-sec"></span>負担する人が別になると、何が起きるのか

<a id="cd-return"></a><a id="cd-minus"></a><a id="cd-plus"></a><a id="cd-other"></a><a id="cd-finance"></a><a id="cd-put"></a>お金の負債は、借りた本人が返します。理解負債では、そうとは限りません。pjdhiro は、理解しないまま作ったものがうまくいかなかったとき、その損を負うのは、作った本人やチームのこともあれば、それを使う顧客や社会のこともある、と見ています。

参考：「[負債とは](debt.html)」の「[自分が負うものと、他者が負うものの間](debt.html#db-self-other)」

<a id="cd-shift"></a>pjdhiro は、負担する人が別になると、責任が、帰属すべき人に行かないと見ています。責任がきちんと分けられず、先に取った人が得をする、やったもん勝ちになる、というのが pjdhiro の見方です。

たとえば、理解しないまま出したソフトウェアにセキュリティホールがあると、その損は、顧客や社会が払います。pjdhiro は、損を顧客や社会にこっそり担わせることで、利益を生み出すことができる、とも見ています。

参考：「[脆弱性から、全体を知る](via-vulnerability.html)」

### <span class="toc-sec"></span>負担は、どんな形で移るのか

<a id="cd-forms"></a>負担が、帰属すべき人に行かない形は、金融・公害・保険・法・心理の文献に、いくつも書かれてきました。どうやって負担が移るかで分けると、八つの形になります（名は、次の節の表の左の列）。分け方は、このページの読みです。

<details><summary>詳しく — 負担が移る八つの形と、原典にある例</summary>

<div class="tablefit ks-stack">

| 形 | 負担が移る仕組み | 原典にある例 |
|---|---|---|
| 先に去る | 得を先に取り、損が出る前にいなくなる | 大きな手数料を先に取り、もっと大きな損を先に回す取引に、「I'll be gone, you'll be gone」という呼び名が生まれた（米国の金融危機調査委員会 2011）。一つの世代に、次の世代を負債で縛る権利があるのか、という問い（ジェファーソン 1789） |
| 守りの制度に寄りかかる | 保証・保険・有限責任があると、損を抑える動機が消え、損が守る側に残る | 政府が借金を保証していると、会社のオーナーが価値を抜き、倒産させて、損を政府と納税者に残すことができる。オーナーは、先の損を他人の問題のように振る舞い、そのとおりになった（アカロフとローマー 1993）。保険があると、患者と医師が、安い値を探す動機がなくなる（アロー 1963） |
| 得ていない人に付ける | 払う責任を、前もって、何も受け取っていない人に付けておく | 保証人は、借りた人が払わないときに、払う責任を負う（民法 446 条） |
| 薄く広げる | 損が多くの人に少しずつ散るので、一人ひとりには小さく見える | 共有の牧草地で、牛を増やした得は一人に入り、荒れた損は皆に割られる。汚れを流す費用も同じ形になる（ハーディン 1968）。工場の煙の害を、補償されないまま地域社会が負う（ピグー 1932）。事業の費用の一部を、第三者と社会に移す（カップ 1963） |
| 分けて溶かす | 関わる人が多いと、誰の責任かが決まらない | ほかにも聞いている人がいると知ると、一人ひとりの責任の感じが薄れ、助けを呼ぶのが遅れる（ダーリーとラタネ 1968）。関わる人が多いと、誰がしたのかが見えなくなる（トンプソン 2017） |
| 見えなくする | 負う側が、中身を知らない | 品質を知る売り手と、知らない買い手。悪い品を売る損は、騙された買い手だけでなく、正直な商売が追い出されることにも及ぶ（アカロフ 1970）。資産の約半分を帳簿の外へ移し、財務を良く見せた会社が倒れ、従業員は仕事と退職の蓄えの大きな部分を失った（エンロン、米国上院の報告 2002） |
| 力の差で押す | 負う側が、断れない | 委託する側が、受ける側に、通常より著しく低い代金を押し付けることや、受ける側に責めの無いやり直しをさせることを、法が禁じている（取適法 5 条）。費用を移される人に、抵抗する力が無いことがある（カップ 1963） |
| 未来の自分へ回す | 今の自分が報酬を取り、費用を後の自分に回す | 人は、報酬を早く受け、費用を後に回したがる。費用が今すぐ来る仕事は、先に送られる（オドノヒューとラビン 1997） |

</div>

<details><summary>出典</summary>

出典：Financial Crisis Inquiry Commission『The Financial Crisis Inquiry Report』U.S. Government Printing Office, 2011（[govinfo の PDF](https://www.govinfo.gov/content/pkg/GPO-FCIC/pdf/GPO-FCIC.pdf) で本文を確認。p.8 の「a new term was coined: IBGYBG, 'I'll be gone, you'll be gone.' It referred to deals that brought in big fees up front while risking much larger losses in the future」。この呼び名は、委員会が特定の人の言葉としてでなく、生まれた言い方として書いている）／Jefferson から Madison への手紙, 1789 年 9 月 6 日（『The Papers of Thomas Jefferson』vol. 15, pp.392–398。[Founders Online](https://founders.archives.gov/documents/Jefferson/01-15-02-0375-0003) で本文を確認。頁の区切りは出ない。「The question Whether one generation of men has a right to bind another」。Madison は 1790 年 2 月 4 日の返事で、負債は後の世代のために負うこともある、と返している）／Akerlof & Romer「Looting: The Economic Underworld of Bankruptcy for Profit」*Brookings Papers on Economic Activity* 1993(2), pp.1–73（[Brookings の PDF](https://www.brookings.edu/wp-content/uploads/1993/06/1993b_bpea_akerlof_romer_hall_mankiw.pdf) で本文を確認。p.2 の「Bankruptcy for profit occurs most commonly when a government guarantees a firm's debt obligations」、p.4 の「the owners acted as if future losses were somebody else's problem. They were right」、p.57 の「the guarantor of the assets, typically the government and its taxpayers, left holding the bag」、p.58 の「the major features of the S&L scandal are repeated in a new context」、p.60 の「If we learn from experience, history need not repeat itself」。民間どうしの貸し借りでは、貸し手が見越すので繰り返されにくい、とも書いている〔p.5〕）／Arrow「Uncertainty and the Welfare Economics of Medical Care」*American Economic Review* 53(5), 1963, pp.941–973（[Stanford CASBS の写し](https://casbs.stanford.edu/sites/default/files/media/file/kenneth-arrow-medical-care.pdf)で本文を確認。p.962 の「Insurance removes the incentive on the part of individuals, patients, and physicians to shop around for better prices」）／民法 第 446 条第 1 項「保証人は、主たる債務者がその債務を履行しないときに、その履行をする責任を負う。」（[e-Gov 法令検索](https://laws.e-gov.go.jp/law/129AC0000000089)）／Hardin「The Tragedy of the Commons」*Science* 162(3859), 1968, pp.1243–1248（[シカゴ大学の講義の頁の写し](https://math.uchicago.edu/~shmuel/Modeling/Hardin,%20Tragedy%20of%20the%20Commons.pdf)で本文を確認。p.1244 の「the effects of overgrazing are shared by all the herdsmen, the negative utility for any particular decisionmaking herdsman is only a fraction of -1」、p.1245 の「his share of the cost of the wastes he discharges into the commons is less than the cost of purifying his wastes」）／Pigou『The Economics of Welfare』4th ed., Macmillan, 1932, Part II, Ch. IX（[Library of Economics and Liberty の本文](https://www.econlib.org/library/NPDBooks/Pigou/pgEW.html?chapter_num=22)で確認。§10, p.184 の「this smoke in large towns inflicts a heavy uncharged loss on the community」、p.185 の「owing to the technical difficulty of enforcing compensation for incidental disservices」）／Kapp『Social Costs of Business Enterprise』2nd ed., Asia Publishing House, 1963（1950 年の『The Social Costs of Private Enterprise』を大きく書き直した版。[Internet Archive の写し](https://archive.org/details/dli.ernet.524458)で本文を確認。p.15 の「By shifting part of the costs of production to third persons or to the community at large producers are able to appropriate a larger share of the national product」、p.268 の「those individuals upon whose shoulders such costs are shifted may not have the necessary economic power」）／Darley & Latané「Bystander Intervention in Emergencies: Diffusion of Responsibility」*Journal of Personality and Social Psychology* 8(4), 1968, pp.377–383（[Notre Dame 大学の講義資料にある再録](https://academicweb.nd.edu/~rwilliam/ndonly/readings/Methods/01-Experimentation/Darley-Bystander%20Intervention%20in%20Emergencies.pdf)で本文を確認。要旨の「the presence of other bystanders reduced the individual's feelings of personal responsibility and lowered his speed of reporting」。負債でなく、緊急時に助けを呼ぶかの実験）／Thompson「Designing Responsibility: The Problem of Many Hands in Complex Organizations」2017（van den Hoven, Miller & Pogge 編の本の章。[Harvard DASH の写し](https://dash.harvard.edu/server/api/core/bitstreams/7312037e-b8fa-6bd4-e053-0100007fdf3b/content)で本文を確認。頁は本と対応しない。「The profusion of agents obscures the location of agency」）／Akerlof「The Market for 'Lemons': Quality Uncertainty and the Market Mechanism」*Quarterly Journal of Economics* 84(3), 1970, pp.488–500（[SFU の講義の頁の写し](https://www.sfu.ca/~allen/Ackerlof.pdf)で本文を確認。p.495 の「The cost of dishonesty, therefore, lies not only in the amount by which the purchaser is cheated; the cost also must include the loss incurred from driving legitimate business out of existence」）／U.S. Senate Permanent Subcommittee on Investigations『The Role of the Board of Directors in Enron's Collapse』S. Prt. 107-70, 2002（[govinfo の PDF](https://www.govinfo.gov/content/pkg/CPRT-107SPRT80393/pdf/CPRT-107SPRT80393.pdf) で本文を確認。p.36 の「the Board knowingly allowed Enron to move at least $27 billion or almost 50 percent of its assets off-balance-sheet」）／製造委託等に係る中小受託事業者に対する代金の支払の遅延等の防止に関する法律（取適法。2026 年 1 月 1 日に下請法から改められた）第 5 条第 1 項第 5 号・第 2 項第 3 号（[e-Gov 法令検索](https://laws.e-gov.go.jp/law/331AC0000000120)）／O'Donoghue & Rabin「Doing It Now or Later」UC Berkeley Department of Economics Working Paper No. 97-253, 1997（雑誌の版は *American Economic Review* 89(1), 1999。[eScholarship の写し](https://escholarship.org/content/qt7t44m5b0/qt7t44m5b0.pdf)の working paper 版で本文を確認。p.1 の「People are impatient – they like to experience rewards soon and to delay costs until later」）。日本語は Claude の訳

</details>
</details>

### <span class="toc-sec"></span>理解負債では、負担は誰に行くのか

<a id="cd-shift-cd"></a>八つの形を理解負債に当てると、次の人たちに行きうる、とこのページは読みます。表は、このページの推測です。

<div class="tablefit ks-stack">

| 形 | 負う人 | どんな負担か |
|---|---|---|
| 先に去る | 後任・引き継ぐ人 | 書いた人が去ったあとに残る、誰も読めないもの |
| 守りの制度に寄りかかる | 確かめの仕組みと、それを当てにする人 | テスト・レビュー・AI の確かめがあるから、と自分で理解する動機が薄れる。すり抜けた損は、仕組みを当てにした人たちが負う |
| 得ていない人に付ける | 承認した人・名前を貸した人 | 自分は作っても使ってもいないものの責任を、承認や署名で負う |
| 薄く広げる | 社会 | 理解されないまま広く使われる部品の不具合の損が、使う多くの人に少しずつ散る |
| 分けて溶かす | 一緒に作る人・確かめる人 | 誰が分かっているのかが決まらず、理解する手間を誰も引き受けない |
| 見えなくする | 利用者・顧客 | 中身を知らないまま使い、不具合やセキュリティホールの損を負う |
| 力の差で押す | 委託先・受ける側 | 中身の分からないものを直す手間を、費用なしで負う |
| 未来の自分へ回す | 未来の自分・チーム | 変えるときに、理解し直す時間 |

</div>

参考：「[理解負債とは](comprehension-debt-term.html)」の「[理解負債の語は、何を指すのか](comprehension-debt-term.html#理解負債の語は何を指すのか)」・章「[負債の形で見ると、何が見えるのか](#cd-three)」

<p class="reader-lead"><span class="reader-lead__label">この章の答え</span>過去の例で不利益を払ったのは、使った人・その子・患者・兵士など、やり方を決める場から遠い人が多く見えます。理解負債の負担も、作った本人だけでなく、後任・利用者・社会などに行きうる、とこのページは読みます。</p>

<!--TURN-->

第二部では、似た差が、社会が変わるたびに、得と一緒に書かれてきたことを見ました。理解が追いついた例より、害が出てから止めた例や、埋まらないまま使い続けている例が多く、不利益は作った人から遠い人に行きがちでした。ただし、差が実際にどれほど積もったかは、まだ分かりません。

第三部では、差が分かっていても、なぜ止まらないのかを、記録に残る理由と、負う人の心と、一人の人生の中で見ます。

<!--/TURN-->

<!--PART:第三部|なぜ、止まらないのか-->

## 差が分かっていても、なぜ止まらなかったのか

<!--OPEN-->

<a id="cd-why-not-stop"></a>前の章までの例には、害や差が分かっていたのに、使い続けたものがあります。記録に残る理由を並べます。どの理由をどの名で括るかは、このページがしたことです。

<div class="tablefit ks-stack">

| 理由 | 例と、原典に書かれていること |
|---|---|
| 目先の得 | 有鉛ガソリンの会議で、エチル社の側の人は、四エチル鉛を、見たところ神の贈り物だ、と呼んだ（米国公衆衛生局 1925） |
| 作り手が、研究を抱える | 有鉛ガソリンでは、1920 年代の半ばから 40 年、四エチル鉛の研究は、すべてエチル社と GM が行い、お金を出した（欧州環境庁 2013） |
| 代わりが儲からない | エタノールのような代わりはあったが、ずっと儲からないと見られた（欧州環境庁 2013） |
| 証拠を退ける | デュポンは 1975 年の広告で、証拠があれば止めると書いたが、1986 年まで、確かな証拠があることを否定した（欧州環境庁 2001） |
| 早い警告を、無視する | アスベストの早い警告は、退けられたのでなく、ただ無視された。たいていの政治家と同じ短い時間軸で動く強い経済の利害に、政府が打ち勝つのはとても難しい（欧州環境庁 2001） |
| 楽な道を選び、難しい問題を担わない | 2000 年問題には、抵抗の少ない道を選ぶことと、難しく複雑な問題を担いたがらないことの、二つの人の弱さが効いた。直す費用は、納税者や株主に説明しにくかった（米国上院 2000 年問題特別委員会 1999） |
| 中身が見えないことが、利益になる | 会社は、中身の見えないモデルの知的財産から利益を得られる（ルディン 2019） |

</div>

### 理由の多くは、目先の得と短い時間軸に関わる

この読みは、このページのものです。ほかに、次のことも見えます。

- 害の証拠が無いことを、害が無いことと取り違えた例がある。有鉛ガソリンでは、実験のデータを取らないまま安全と言い、体の中の鉛の量を「自然」と見た（欧州環境庁 2013）
- このページが並べた例には、負わないで、と言うだけで止まった例は見当たらない

### 誤りが分かれば、改まるのか

<a id="cd-know-not-enough"></a>第四章で並べた四つの例では、誤りが分かる材料が出ても、すぐには改まりませんでした。記録から読み取れる理由を並べます。並べ方は、このページのものです。

- 暮らしや仕組みが、誤解の上に載っていた。ハンセン病の隔離の法は、入所者の暮らしを良くする予算を得る理由に使われていた（検証会議 2005）
- 認めると、責めを負うことになった。食事が原因だと認めれば、軍の医務局の上の人たちは、脚気の流行を招いた責めを暗に負うことになった、と研究者は読む（ベイ 2008）
- 自分たちの決まりに合う証拠でなかった。陸軍と東京帝国大学の医師は、統計を正しい科学の証拠と認めず、実験室の結果だけを認めた（ベイ 2008）
- 材料が、別々に置かれていた。うつぶせ寝の害を示す二つの研究は、合わせて見られなかった（ギルバートほか 2005）
- もう分かっている、と思われていた。胃潰瘍の原因は、1982 年には「すでに知られて」いた、とマーシャルは振り返る（マーシャル 2005）

<details><summary>出典</summary>

出典：U.S. Public Health Service『Proceedings of a Conference to Determine Whether or Not There Is a Public Health Question in the Manufacture, Distribution, or Use of Tetraethyl Lead Gasoline』Public Health Bulletin No. 158, 1925（toxicdocs に置かれた [走査の写し](https://cdn.toxicdocs.org/LK/LK5LYGeBwEdb3RdJ43onX0Bvq/LK5LYGeBwEdb3RdJ43onX0Bvq.pdf) で本文を確認。pp.105–106 の Frank Howard の「we have this apparent gift of God—of 3 cubic centimeters of tetraethyl lead」）／EEA 2013 の第 3 章の書誌は、章「[その不利益は、誰が払ったのか](#cd-who-paid)」の出典。p.50 の「although no actual experimental data has been taken」と、代わりの段の「Alternatives … such as ethanol, were available. They were likely to be much less profitable」、p.56 の「For the next 40 years all studies of TEL were conducted and funded by the Ethyl Corporation and GM」、pp.57–58 の、体の中の鉛の量を「自然」と見た段／EEA 2001 の書誌は、章「[理解されないまま受け継がれた技術や常識の差は、どう埋まったのか](#cd-past)」の出典。p.80 の「It was to deny the existence of reputable evidence until 1986」、p.53 の「not refuted but simply ignored」、p.59 の「It is very difficult for governments to overcome powerful economic interests that usually operate on the same short timescales as most politicians」／S. Prt. 106-10 の書誌は同じ出典（[govinfo の PDF](https://www.govinfo.gov/content/pkg/GPO-CPRT-106sprt10/pdf/GPO-CPRT-106sprt10.pdf)）。p.7 の「Two common human failings contributed to the crisis—the tendency to follow a path of least resistance and the reluctance to champion difficult and complex issues」「Y2K remediation costs are difficult to justify to taxpayers or shareholders」／Rudin 2019 の書誌は、章「[その不利益は、誰が払ったのか](#cd-who-paid)」の出典。§3 の「Corporations can make profits from the intellectual property afforded to a black box」／検証会議 2005・ベイ 2008・ギルバートほか 2005・マーシャル 2005 の書誌は、章「[理解されないまま受け継がれた技術や常識の差は、どう埋まったのか](#cd-past)」の出典（検証会議 p.156 の「処遇改善に必要な予算を獲得するために、大蔵省に対し、新法の隔離条項の存在を強調し」、Bay p.111 の「only laboratory-based data, not statistics, could be regarded as legitimate scientific evidence」と p.126 の「implicitly at least, guilty of “engineering” the beriberi epidemics」、Gilbert ほか p.882 の「the results of Frogatt and Carpenter were not combined」、Marshall p.251 の「already known」）。日本語は Claude の訳

</details>

### 分かっていても、繰り返されてきた

<a id="cd-repeat"></a>たとえば、次の二つです。

- 水俣病：原因が工場の排水である可能性が高いと、1959 年ごろには認識できた。それでも、製造が止まったのは、公式確認から 12 年後の 1968 年だった。あとからの対策は、先に防ぐ費用と比べて、経済的ではなかった（環境省）
- 国の借金の危機：八百年にわたって繰り返されてきた。間が空くので、毎回「今回は違う」と思われてきた（ラインハートとロゴフ 2008）

参考：章「[社会が変わるたびに、同じ形の差は書かれてきたか](#cd-eras)」

<details><summary>出典</summary>

出典：環境省『水俣病の教訓と日本の水銀対策』2013（[環境省の PDF](https://www.env.go.jp/content/900415002.pdf) で本文を確認。p.5 の、1959 年 11 月ごろにはチッソが原因物質を出していた可能性が高いことを認識できる状態にあった、製造の中止は公式確認から 12 年を経た 1968 年 5 月、と、コラム①の、未然に防いだ場合の費用と比べて経済的な選択ではなかった）／Reinhart & Rogoff「This Time is Different: A Panoramic View of Eight Centuries of Financial Crises」NBER Working Paper No. 13882, 2008（[Wayback に残る NBER の PDF](https://web.archive.org/web/2019id_/https://www.nber.org/papers/w13882.pdf) で本文を確認。要旨の「Major default episodes are typically spaced some years (or decades) apart, creating an illusion that 'this time is different' among policymakers and investors」）。日本語は Claude の訳

</details>

<p class="reader-lead"><span class="reader-lead__label">この章の答え</span>差が分かっても、それだけでは止まりませんでした。記録からは、目先の得や短い時間軸のほかに、誤解の上に暮らしや仕組みが載っていたことや、認めれば責めを負うことになった事情が読み取れます。このページが並べた例には、負わないで、と言うだけで止まった例は見当たりません。</p>

## 人は、なぜ負債を負ってまで進むのか

<!--OPEN-->

<a id="cd-why"></a>負債を負うと、何が手に入るのでしょうか。手に入るもの（メリット）の例ごとに、その裏にありそうな心や駆動源を添えます。その心や駆動源の語は pjdhiro の見方で、どの例に当てるかは、このページの読みです。

<div class="tablefit ks-stack">

| 負うと手に入るもの | 裏にありそうな心・駆動源 |
|---|---|
| 元手より大きく動ける（梃子） | 先へ進みたい。欲とも言える。欲と恐れは、同じ負債の両面 |
| 今ほしいものを、待たずに今使える | 引き寄せられるように向かう Love。止められない Falling のようなものかもしれない |
| 機会を逃さない | おそれ。今負わなければ、取り残される |
| 周りと同じ速さで走れる | 降りられない。ラットレースのような状況 |
| 理解しないまま、速く作れる（理解負債） | 先へ進みたい |

</div>

### どの例の裏にも、先へ進みたい心があるのか

あるように見えます。おそれやラットレースも、進めなくなることへの心として読めそうです。

### 負債を負わせるものは、プロジェクトを動かすものでもあるのか

pjdhiro は、負債を負わせているのが何かという問いは、プロジェクトを動かしているのは何かという問いの一つの面だ、と見ています。

参考：「[負債とは](debt.html)」の「[保持論点](debt.html#db-views)」にある pjdhiro の見方・「[Falling とは](falling.html)」・「[Love駆動開発：Love と呼びたいもの](ldd-love.html)」の「[それが、プロジェクトの駆動源である](ldd-love.html#ldd-conclusion)」
<!--UML:assoc Falling | 今ほしいものへ、止められずに向かう-->
<!--UML:assoc Love駆動開発 | 負債を負わせているものは、プロジェクトを動かしているものの一つの面 | 理解負債の清算.負う理由-->

<p class="reader-lead"><span class="reader-lead__label">この章の答え</span>人は、先へ進みたいから負債を負います。進んだあとに、返す約束が残ります。</p>
<!--UML:attr 負う理由 | 先へ進みたいから負い、進んだあとに返す約束が残る。何が負わせているのかは、Love駆動開発の問い（プロジェクトを動かしているのは何か）の一つの面-->

## 負った差は、心に何を起こすのか

<!--OPEN-->

<a id="cd-fear"></a>負債は危うさを高めるので、恐れの原因でもある、と pjdhiro は見ています。

- 負ったあとの恐れ：借りたぶん、危うさが大きくなる
- 負う前の恐れ：遅れたら居場所を失いそうだ、という恐れが、理解を後に回させることもあるのかもしれない

負う前と負ったあとの恐れの分け方は、このページの読みです。

<details><summary>計画で縛ることも、同じ恐れなのか</summary>

pjdhiro は、計画が要ると感じることも、先が見えないことへの恐れから来る、支配したい欲や心の守りかもしれない、と見ています。計画が要らない、という意味ではありません。負債を返す計画で縛ろうとすることも、負債を負って先へ進もうとすることも、同じ恐れと欲の、二つの現れなのかもしれません。

</details>

### 同じ負債の語が、段階で違って聞こえる

<a id="cd-stages"></a><a id="cd-shame"></a>欲と恐れは、負う人の段階によっても違って現れそうです。負債の語が、ある人には返す借金に、ある人には進むための梃子に聞こえます。段階ごとの受け取られ方と、返せないことが恥や罪の感じとして来ることもあるかは、概念ページ「[負債とは](debt.html#db-stages)」に置いています。表は小窓でも開けます（<!--WORD-PEEK:comprehension-debt-->）。

### 清算は、心に何を起こすのか

<a id="cd-mind"></a>清算に向き合うのは、その知識を、分からないまま使って暮らしてきた人の心でもあります。その心に何が起こりうるかを見ます。このページの読みです。

#### 先へ延びていた満期は、一度に来るのか

会社の負債の決着は、満期の一点で一気に来ます（参考：[負債とは](debt.html#db-now-later)）。理解しないまま作り、ほかの人に使ってもらってきたものにも、満期に近いものがあるのかもしれません。

確かめる手間が大きいあいだは、分かっているはずだという信用が、確かめられないまま通ってきました。その手間のおかげで、満期が先へ延びていた、と読めます。

AI は、古い記録を探し、今の説明と照らし合わせる手間を下げます。そうなると、延びていた満期が、多くの人に一度に来るのかもしれません。それは、次のことに当たります。

- 分かっているように取り繕ってきたことが、露見する
- 取り繕いの上で回っていた暮らしから、現実に引き戻される

#### そのとき、人は何を受け取るのか

損だけではなさそうです。

- 分かっていなかったことを、知られるおそれ
- 知られたときの恥
- 頼ってきた常識が崩れる心細さ

古い常識が揺らいで初めて、どれほど深くその常識に頼っていたかが見えてくるのかもしれません。こうした心の動きも、そのときに一緒に来るのかもしれません。

#### 同じ AI は、取り繕いを増やす側にも働く

概念ページ「[認知の降伏とは](cognitive-surrender.html)」で見る実験では、AI が誤った答えを返した試行の多くで、参加者がその誤りに従い、自信も高く出ていました（認知の降伏）。AI は、延びていた満期を呼び寄せる力にも、確かめないままの新しい借りを積ませる力にもなります。
<!--UML:assoc 認知の降伏 | 同じ AI は、取り繕いを増やす側にも働く-->

<a id="cd-object"></a>認知の降伏は、AI の出力に、判断と努力と責任を委ね、確かめないまま自分の推論の代わりに受け取ってしまう傾向です。理解負債が見えにくいのは、AI の出力の一部を、自分で眺められるもの（客体）として扱えないまま、それに動かされて使っているからかもしれません（参考：[認知の降伏とは](cognitive-surrender.html#cs-debt)）。

<p class="reader-lead"><span class="reader-lead__label">この章の答え</span>人は、負債を負ったから恐れます。欲と恐れは、同じ負債の両面です（pjdhiro）。延びていた満期が一度に来ると、損だけでなく、知られるおそれや恥や心細さも来るのかもしれません。AI は、確かめないまま受け取る傾向を通して、新しい差を見えにくくもします。</p>

## 一人の人生にも、同じ形の差は残るのか

<!--OPEN-->

<a id="cd-part4"></a><a id="心の成長にはどんな負債が残るのか"></a>ここまでは、世界の知識の負債（使っているものと、それを理解している量との差）を見てきました。ここで見るのは、暮らしが求めるものと、育ってきた心との差です。心の段階そのものが移るときに、何が残るのでしょうか。

参考：知識の差が、受け取る人の段階で違って扱われうることは、概念ページ「[理解負債とは](comprehension-debt-term.html#cdt-gap-stages)」の表

### <span class="toc-sec"></span>暮らしに合わせたやり方が、あとに残る

<a id="cd-life"></a>人は、その時々の暮らしに合わせて生き方を覚えます。生活が変わると、そのやり方を続けることに苦しさが生まれることがあります。負債の形に当てると、次のようになります。

- 先に受け取るもの：周りの期待に応えることで、早く居場所を得たり、仕事を任せてもらえたりする
- あとに残るもの：暮らしが変わったときに、身につけたやり方を組み直す手間

技術的負債が、製品を早く出す代わりに、無理のある作りを直す手間を残すのと同じ形です。

### <span class="toc-sec"></span>残り方は、二つありそう

- 以前のやり方が、そのまま残る
- 一つのことに打ち込んで、別のことを後回しにした分が残る

どちらも、本人が選ばなくても、暮らしの求めが変わることで差が開くことがあります。

<details class="acc" id="理解しないまま超えると何が残るのか"><summary>以前のやり方が残ること</summary>

<a id="cd-wilber"></a>返さないまま先へ進んだ差は、そのあと何として残るのでしょうか。思想家のケン・ウィルバーは、前のものを含みそこなうと病理になる、と書きました。理解しないまま超えたものは、消えずに残り、あとで別の形で表に出るのかもしれません。pjdhiro は、ウィルバーのこの言い方を、精神分析の固着と退行の像に近いと見ています。そして、このページの負債という語に近いのは、発達の固着ではないか、と見ています（原典の文は「[技術・経営・心・理解の負債を、負債の形につなぐ](debt-shapes.html#自我の発達では)」）。

<details><summary>詳しく — 後回しにしたものは、どう残り、どう返せるのか</summary>

#### 何が残るのか

ウィルバーが文化の波について書いた記述と、理解負債と、自我の発達で残ったものを、同じ行に並べます。この並べ方は、このページの読みです。

<div class="tablefit ks-stack">

| 項目 | ウィルバー（文化の波） | 理解負債 | 自我の発達（心） |
|---|---|---|---|
| 何が残るか | 含まれずに、解離し抑圧された昨日 | 理論を持つ人がいなくなっても、動き続けるプログラム（ナウア。参考：[理解負債とは](comprehension-debt-term.html#cdt-naur)） | 手放さずに持ち続けた前の段の自己や、消化しないうちに切り離した面（ウィルバー 1984）。満たされない安全の欲求は、地の下に残り続け、満たされるのを求め続ける（マズロー 1956） |
| いつ表に出るか | ゆがんで出た波の形が、後の波に受け継がれるとき | 変更の求めに、応えられなくなるとき（ナウア） | ストレスの下で、後ろの段階を使うか、そこへ戻るとき（クック＝グロイター 2013） |
| 後から正すと | 正せるが、代価は大きい | 壊さずに変えるために、まず理解する余分な時間がかかる（ゴーマン） | 消化されないまま残った名残に、層ごとに触れ直し、感じ直す（ウィルバー 1984 の第二部） |

</div>

表から言えること：

- どれも、超えたものは消えずに残り、圧のかかった場面で表に出る、という形に見えます
- 後から正すことはできても、高くつく、という向きも近く見えます
- 負債が積もることを、消化されないまま残ることに、取り立てを、前の段階へ戻ることに、重ねてみることもできそうです（このページの読み）

#### 誰が享受し、誰が負担するのか

仕事に打ち込んで、人に任せる力が育った年月を、会計と金融の図（[負債とは](debt.html#db-two-eyes)）に当ててみます。この当て方は、このページの読みです。

- 育った力を享受する人：本人と、仕事の場の人たち
- 後回しにした時間を負担する人：身近な人たちと、のちの本人。今の自分が先へ進む面を受け、未来の自分が返す面を受ける形に、身近な人へ移した分が重なる（第五章「[その不利益は、誰が払ったのか](#cd-put)」）

#### 返すとは、何をすることか

原典には、いくつもの返し方が書かれています。

- 触れ直して、組み込み直す：ウィルバーは、切り離した面を気づきへ戻し、中心の自己に組み込み直すことを、覆いを取る手法の狙いとして書いています。消化されないまま残った名残には、要るなら層ごとに触れ直し、感じ直します
- 安全を足場に、少しずつ進む：マズローは、安全だと感じられる子だけが、健やかに前へ育つ勇気を持てる、と書いています。退いて傷を癒やし、力を取り戻すことも尊重しなければならない、とも書いています
- 締め出した自分を受け入れる：ロジャーズは、それまで締め出してきた自分の部分を受け入れ、自分についての考えを作り直すことを書いています
- 別の計画へ移る：ユングは、人生の午後を、午前の計画で生きることはできない、と書いています（参考：[表の元にした記述](#人生の時間の中でも同じ形の差は起きてきたか)）

#### 身につけた力は、返すのに使えるのか

クック＝グロイターの書くことから、三つの手がかりが読めます。

- 場面と必要に応じて、前の段階の強みを選んで使えることは、後の段階の力のしるしと見られている。打ち込んだ年月に育った力も、そう使えるのかもしれない
- ふだん見落とす自分の振る舞いに触れられるのは、人との親密なやりとりの中だけで、思いやりと批判的なフィードバックの両方が要る。AI の前に書かれた文だが、人との関わり方は、今も人とのやりとりで育つ、とこのページは読む
- いつもより成熟していない守りに戻ったとき、それを一時の後戻りと気づき、自分を許して先へ進める人もいる

どの道が合うかは、何を後回しにし、誰がそれを負担してきたかによって、人それぞれに違うのかもしれません。

</details>

<details><summary>詳しく — ウィルバーは、何と書いたのか</summary>

一人の人の発達というより、瞬間から瞬間への受け継ぎと、文化の波について書いた文です。

- 前の瞬間の全体は、ある程度は超えられても、含まれなければならない。含まないと、今は自分の昨日を解離し、抑圧する
- 含みそこなえば、病理になる
- ある時代の波が歪んだ形で現れると、その形は後に受け継がれる。後の波は前の病理をある程度は正せるが、その代価は大きい

ここでの病理の語は、悪いものの名としてでなく、超えたものが含まれずに切り離されたまま残る形の名として借ります。

</details>

<details><summary>出典</summary>

出典：Wilber の Kosmos 三部作の第二巻（抜粋のときの仮の題〔working title〕は *Kosmic Karma and Creativity*。抜粋 C の頭の注に書かれている）の抜粋 A「An Integral Age at the Leading Edge」（出版社 Shambhala が運営した著者のサイト「Ken Wilber Online」に著者が出した抜粋。2006 年の Wayback の記録で確認。頁番号は無い）。含まないと解離と抑圧になる、は [Part I](https://web.archive.org/web/2006/http://wilber.shambhala.com/html/books/kosmos/excerptA/part1.cfm)（「it also must be included, or the present suffers a dissociation and repression of its own yesterday」）。さもなければ病理、は [Part IV の 1 頁](https://web.archive.org/web/2006/http://wilber.shambhala.com/html/books/kosmos/excerptA/part4-1.cfm)（「which the succeeding moment must include, on pain of pathology」）。ゆがんで出た波は、そのゆがんだ形のまま後に受け継がれる、と、後の波が前の病理を正すが代価が大きい、は [Part II](https://web.archive.org/web/2006/http://wilber.shambhala.com/html/books/kosmos/excerptA/part2.cfm)（「If a particular wave emerges in a deformed, warped, fragmented, or pathological fashion … then that unhealthy form will be inherited by the future」「subsequent waves can, to some extent, transcend and redress previous pathologies: but at what a cost!」）。Part I・II・IV は、瞬間から瞬間への受け継ぎと、文化の波についての段。[Part III の 2 頁](https://web.archive.org/web/2006/http://wilber.shambhala.com/html/books/kosmos/excerptA/part3-2.cfm)は、一人一人が段階を一から上ることに触れ、段階ごとに病理があるので、多くの段階を含む文化ほど病む仕方も多い、と書くが、段階ごとの病理の中身を論じた段ではない。表のナウアの書誌と引いた文は、[理解負債とは](comprehension-debt-term.html#cdt-naur)の出典にある／Wilber, K. (1984). [The developmental spectrum and psychopathology: Part I, Stages and types of pathology](https://www.atpweb.org/jtparchive/trps-16-84-01-075.pdf). *Journal of Transpersonal Psychology*, 16(1), 75–118（本文で確認。p.84 の「The lower self-stage is (barring fixation) released and negated, but the lower basic structure remains in existence as a necessary rung in the ladder of consciousness, and must therefore be integrated」、p.85 の「Morbid preservation, in other words, is nothing but fixation」「Morbid negation, on the other hand, is a differentiation or dis-identification from a component before it has been properly integrated, digested, and assimilated」）／Wilber, K. (1984). [The developmental spectrum and psychopathology: Part II, Treatment modalities](https://www.atpweb.org/jtparchive/trps-16-84-02-137.pdf). *Journal of Transpersonal Psychology*, 16(2), 137–166（本文で確認。p.139 の「The uncovering techniques are designed specifically to bring these unconscious aspects back into awareness, where they can be re-integrated with the central self」、p.153 の「One of the aims of psychotherapy in general is to re-contact and re-experience the particular undigested subphase residues, layer by layer if necessary」「to be released or "freed-up" to rejoin the ongoing march of structural organization and development」）／[Cook-Greuter (2013)](https://web.archive.org/web/20140928135208/http://www.cook-greuter.com/Cook-Greuter%209%20levels%20paper%20new%201.1%2714%2097p%5B1%5D.pdf)（本文で確認。p.5 の「We consider the trailing or secondary stage as a place people employ or fall back to under stress」、p.20 の「It is seen as a sign of later stage capacity if one has access to prior stages and can choose to employ their strengths depending on the context and the need of the situation」、p.68 の「Only the dynamic and intimate exchange with others makes it possible to get in touch with aspects of one's behavior one would otherwise tend to overlook」「One needs both the caring and the critical presence of others」、p.71 の「When they use less mature defenses, they may realize it as momentary fallback」「able to forgive themselves and move on」。頁は論文の刷りの頁）／Maslow (1956) "Defense and growth", *Merrill-Palmer Quarterly* 3(1):36–47（本文で確認。パブリックドメイン。[Internet Archive が走査した誌面](https://archive.org/details/sim_merrill-palmer-quarterly_fall-1956_3_1)。p.40 の「only a child who feels safe dares to grow forward healthily」「the ungratified safety needs will remain forever underground, always calling for satisfaction」、p.44 の「We must be quite ready, not only to beckon forward, but to respect retreat to lick wounds, to recover strength」）／Rogers (1946) の書誌と引いた文は、「[技術・経営・心・理解の負債を、負債の形につなぐ](debt-shapes.html)」の出典に、Jung「The Stages of Life」の書誌は、畳み「[仕事や人との関わりで、育つものとあとに残るもの](#人生の時間の中でも同じ形の差は起きてきたか)」の出典にあります。日本語は Claude の訳

</details>

</details>

### <span class="toc-sec"></span>キーガンが見た、大人の暮らしの課題

心理学者のキーガンは、大人の暮らしには、働くこと、親になること、パートナーであること、多様な社会で生きることなど、いくつもの課題があると考えました。

<details class="acc" id="発達の段階で同じ形の差は起きてきたか"><summary>キーガンが考えた大人の暮らしの課題</summary>

<a id="cd-kegan"></a>負債の形は、人の心の発達の中にもあるのでしょうか。キーガンは、現代の大人の生活を、ほとんどの大人が同時に取っている難しい科目（大人の生活の隠れたカリキュラム）にたとえ、生活の求めと人の心との差を問いました。その差は、怠けからだけでなく、求めのほうが変わったところからも生まれ、求めが変わるたびにまた開くのかもしれません。

#### 負債の形に当てると、どこが同じで、どこが違うのか

表の左はキーガンの記述、右はこのページの読みです。

<div class="tablefit ks-stack">

| 項目 | キーガンの記述 | 負債に当てると（このページの読み） |
|---|---|---|
| 何と何の差か | 生活のカリキュラムが求める心と、人の心との差 | 暮らしの仕組みが求める心と、人が育ててきた心との差 |
| どう開くか | ピーターの難しさは、カリキュラムが質的に難しくなったから | 人が怠けたからだけでなく、求めのほうが変わったところからも開く |
| どう埋めるか | もっと多く知るだけでなく、違う仕方で知る | 知識を足して返すのでなく、知り方ごと移る |
| 一度埋めれば済むか | 書き込む心も到達点ではなく、そのあとの課題もある | 生活の求めが変わるたびに、また開く |
| 先に受け取ったものはあるか | 多くの大人は、周りの価値と期待に書き込まれる心から始まる（p.46） | 社会への適応。周りに合わせた心を先に受け取り、それで暮らしを回しながら、自分の信念で書き込む心への移りを後に回す（pjdhiro の見方） |

</div>

表から言えること：

- 差が積もり、求めが変わったときに表に出る点は、ほかの負債と同じ形に見えます
- 差を誰かの怠けとしてだけ見ると、見落とすものがあります
- 先に受け取ったものは、社会への適応だ、と pjdhiro は見ています。ユングのペルソナもその一つで、ほかにもあるかもしれない、というのです。そう見ると、負債の形がそろいます

#### 科目は、プロジェクトでもあるのか

pjdhiro は、この科目の一つ一つを、どれもプロジェクトとして見ています。そう見ると、生活の求めと人の心との差は、プロジェクトが求めるものと、それを進める人の心との差としても読めるかもしれません（参考：[Love駆動開発と呼びたいもの](love-driven-dev.html)）。

<details><summary>詳しく — キーガンの問いと、心の移り変わり、ピーターの話</summary>

#### キーガンは、何を問うたのか

1994 年の本『In Over Our Heads』（頭まで水に浸かって、手に負えない、という意味の言い回し）で立てたのは、現代の大人の生活が、人に何を求めているか、という問いです。

- 今の西洋の文化を一つの学校と見ると、親になること、パートナーであること、働くこと、多様になる社会で生きることは、ほとんどの大人が同時に取っている科目にあたる
- キーガンはこれを、大人の生活の隠れたカリキュラムと呼んだ
- 本の問いは、そこで成功するには何が要るのか、だった（2000 年の章での本人のまとめ）

#### 心は、どう移っていくのか

- 多くの大人がたどるのは、周りの価値と期待に書き込まれる心から、それらについて自分の信念の体系で選び、書き込む心への移り変わり
- 周りに形づくられる心は、それ自体が十分に尊重できる複雑な心。ただ、現代の大人のカリキュラムよりも、思春期の隠れたカリキュラムのほうによく合う
- 今の課題は、もっと多く知ることだけでなく、違う仕方で知ることを求める（リーダーシップ研究者のロナルド・ハイフェッツの言う適応の課題を借りた言い方）
- 自分の信念で書き込む心も到達点ではなく、そのあとの課題もある

#### ピーターは、なぜ手に負えなくなったのか

ピーターは、長く勤めた会社で、任されていた製品の線が独立した事業部になり、その長になって難しさに向き合います。学び方が悪かったからでも、足りなかったからでもなく、生活のカリキュラムが質的に難しくなったからだ、とキーガンは書いています。

</details>

<details><summary>出典</summary>

出典：Kegan (2000)「What "form" transforms? A constructive-developmental approach to transformative learning」Mezirow 編『Learning as Transformation』Jossey-Bass（Illeris 編『Contemporary Theories of Learning』Routledge, 2009 の第 3 章への再録で確認。再録は少し縮めた版。バース大学の教員の頁に置かれていた本の写しの [Wayback の記録](https://web.archive.org/web/20250121094512/https://people.bath.ac.uk/edspd/Weblinks/MA_ULL/Resources/General/Illeris%202009%20Contemporary%20Theories%20of%20Learning.pdf)〔2025-01-21〕。隠れたカリキュラムと 1994 年の本の問いは再録の p.40、知り方は何を知っているかでなくどう知るかだ、は p.44〔「not what we know but our way of knowing」〕、主体と客体は p.45、書き込まれる心から書き込む心へは p.46〔「from being psychologically "written by" the socializing press to "writing upon" it」〕、思春期と現代の大人のカリキュラム・違う仕方で知ること・学び方が悪かったからではないことは p.49〔「not merely knowing more but knowing differently」「it does not mean he did not learn well or did not learn enough」〕、門限の例は p.48〔「What appears to be a call for a specific behavior … or the acquisition of a specific knowledge … actually turns out to be something more epistemological」〕、技術の課題と適応の課題は p.49〔「not technical challenges (the sort that can be addressed by what I call "informational learning"), but adaptive challenges」〕、その先の課題は pp.51–52。2000 年の初出の頁は確かめていない）／Debold「Epistemology, Fourth Order Consciousness, and the Subject-Object Relationship, or… How the Self Evolves with Robert Kegan」*What Is Enlightenment?* 第 22 号（発行元のサイトの頁の [Wayback の記録](https://web.archive.org/web/20030702110017/http://wie.org:80/j22/kegan.asp)〔2003-07-02〕の一頁目で確認。「the stance of being shaped by our surround is actually insufficient to handle modern life」）

</details>

</details>

### <span class="toc-sec"></span>打ち込んだ年月に、育つものと残るもの

たとえば、仕事に打ち込んで、人に任せる力が育つことがあります。その年月に、身近な人と過ごす時間を後回しにしてきたことが、仕事を離れてから寂しさとして表れることもあります。育ったものを誰が享受し、あとに残ったものを誰が負担するのか、と見ると、ここにも会計と金融の図の見方が当てはまりそうです。

<details class="acc" id="人生の時間の中でも同じ形の差は起きてきたか"><summary>仕事や人との関わりで、育つものとあとに残るもの</summary>

発達が何年もかけて起きる差なら、一人の人生の時間の中では、どう現れるのでしょうか。キーガンの言う大人の科目（働くこと・親になること・パートナーであること・多様な社会で生きること）のうち、一つに打ち込み、ほかの求めを後に回した差を、このページは人生の負債と呼んでみます。人生の負債は、この科目のあいだの差だけを指します。多くの科目に、[第二章](#cd-shape)で見た、進む面と残る面に当たる、梃子の面と取り立ての面が見えます。

#### 科目ごとに、二つの面はどう見えるのか

負債の語でこの形を名指した先人は、まだ見つけられていません。ただ、近い記述は、心理学にも自我の発達段階の研究にもあります。

- 梃子の面：うまくいけば、打ち込んだ科目で育った力や作ったものが、ほかの科目の受け皿になる
- 取り立ての面：後に回した科目の求めが、あとで別の形で表に出る

原典の記述を、科目ごとに二つの面に分けて並べます。振り分けは、このページの読みです。

<div class="tablefit ks-stack">

| 科目 | 梃子の面 | 取り立ての面 |
|---|---|---|
| 働くこと | 優先順位を付け、効き目と効率のつり合いを取り、人に任せる力が育つ（クック＝グロイター） | 引退が近づくと、独立を手放すことが自分を失うように感じられる（クック＝グロイター）。最期に、働きすぎを悔やむ（ウェア） |
| 親になること | 打ち込んだ仕事や作ったものが、次の世代への関心の受け皿になる（エリクソン） | 停滞と、人とのつながりの貧しさの感じが広がる（エリクソン） |
| パートナーであること | 身と心の出会いに自分を失える力が、生み出したものへの関心へと、少しずつ広がる（エリクソン） | 身をゆだねる体験を避けると、深い孤立と、自分への没入に向かう（エリクソン）。世界を違う目で見るようになると、いちばん近い人とのあいだに苦しみが生まれる（クック＝グロイター） |
| 多様な社会で生きること | 達成者の段階では、目的も性質も違う集まりに、引き裂かれずに同時に属せるようになる（クック＝グロイター） | 成果を求める暮らしを問い直しても、ラットレースに引き戻されることを恐れる（クック＝グロイター） |
| 人生の午前と午後 | 午前は、個の発達・外の世界に根を張ること・子を産み育てることに向かう。それが自然の目的（ユング） | 午前の決まりを午後に持ち込むと、魂の損傷で支払う（ユング） |

</div>

表から言えること（このページの読み）：

- 取り立ての面は、その科目が回っているあいだは見えにくく、人生の正午のころや勤めの終わりのように、圧のかかる場面で表に出るのかもしれません。固着の形と、向きが近く見えます
- 後半に表に出る差は、消すべき誤りというより、午前の計画から午後の計画へ移るところで起きる揺れとして見ることもできるのかもしれません

#### 職業は、人生の負債で梃子を効かせているのか

pjdhiro は、職業の側からも見ています。

- 人生のカリキュラムに取り組めないほど人生の負債が積もる仕事は、人が集まりにくく、人手が足りなくなりがちで、それが儲かる理由にもなりうる。だから職業は、そういう性質を帯びるのではないか
- そう見ると、一つの科目で競争の優位を保てるのは、人生の負債で梃子を効かせているからでもある
- この面を忘れると、過信や搾取に気づかないことが起きるのだろう

仕事のつらさに応じて稼ぎに上乗せが付くことは、アダム・スミスが 1776 年の『国富論』で書いています。ただ、同じ節でスミスは、名誉や危険の軽視から人が集まり、稼ぎが低くなる逆向きの職（法の専門職・兵）も挙げています。

<details><summary>詳しく — 表の元にした記述（クック＝グロイター・ウェア・エリクソン・ユング）</summary>

##### 働くこと

- 梃子の面：自我の発達段階の研究者クック＝グロイターは、成果を上げることを重んじる段階の人（達成者）は、多くの仕事に優先順位を付け、効き目と効率のつり合いを取り、人に任せることもできる、と書いている（参考：[自我の発達段階とは](developmental-stages.html)）
- 取り立ての面：同じ段階では、独立を保つことに多くの力が向かい、勤めの終わりや引退が近づくと、独立を手放すことが、自分を失うように感じられる、ともある
- 取り立ての面：緩和ケアで最期の数週間に付き添ったブロニー・ウェアは、聞いた後悔の二つめに「あんなに働かなければよかった」を挙げた。看た男性の患者の全員から出て、子どもの幼い時期と、伴侶と過ごす時間を逃した、というものだった。一人の介護者の体験の記述で、数えた調査ではない

##### 親になること

エリク・エリクソンが 1950 年の本で書いた、生殖性と停滞の対を当てました。生殖性は、次の世代を築き、導くことへの関心です。

- 梃子の面：その対象は、人によっては、それに代わる親のような責任の対象にもなる。打ち込んだ仕事や作ったものが、次の世代への関心の受け皿になることもある、と読める
- 取り立ての面：それが実らないと、停滞と、人とのつながりの貧しさの感じが広がることがある

##### パートナーであること

- 梃子の面：エリクソンは、身と心の出会いに自分を失える力が、生み出したものへの関心へと少しずつ広がる、と書いている。パートナーとのあいだで育つ力が、親になる科目の受け皿になる、と読める
- 取り立ての面：同じ本の、親密と孤立の対が近い。自分を失う怖れから、親しい友情のように身をゆだねる体験を避けると、深い孤立と、自分への没入に向かうことがある。エリクソンは、フロイトの「愛することと働くこと」の働くことを、人が愛する力を失うほどには人を占めてしまわないものだ、と言い換えている
- 取り立ての面：クック＝グロイターは、達成者の次の多元の段階で、慣習の考え方を超えて育つことが、とくに親密な関係の中で張りつめを生む、と書いている。いちばん近い味方だった人と、世界を違う目で見るようになると、両方に大きな苦しみが生まれうる

<details><summary>寄り道 — 孤独は、数えた調査ではどう出ているか</summary>

人数を数えた調査では、中年は孤独がむしろ低い時期として出ています。

- ドイツの 1 万 6 千人ほどの調査では、孤独の感じの山は 30 歳ごろと 60 歳ごろにあり、40 歳ごろは谷だった（ルーマンとホークリー 2016）
- 20 か国以上の 12 万 8 千人ほどを追った九つの調査を合わせた分析でも、若い大人から中年へ下がり、高齢で上がる U 字の形だった。中年では人とのつながりや役割が安定し、満ち足りてくるのかもしれない、と著者は書いている（グラハムほか 2024）
- 同じ分析では、離婚した人や伴侶を亡くした人は孤独が高く、結婚したことのない人は、合わせた推定では差が出ていない

大人の全体をならした平均なので、その役割の外にいる人は映していないのかもしれません。一つの科目に打ち込んだことが孤独を生む、とまでは言えません。

</details>

##### 多様な社会で生きること

どちらの面も、クック＝グロイターの記述です。

- 梃子の面：達成者の段階では、目的も性質も違う集まりに、引き裂かれずに同時に属せるようになる。働くことで育つ力が、この科目の受け皿になる、と読める
- 取り立ての面：多元の段階の落ち込みの一つに、社会の求めに押されて、達成者の「ラットレース」（成果と稼ぎを追い続けて降りられない暮らし）に引き戻されることへの、現実的な恐れが挙がっている

達成者の段階でも、成功とお金を追う暮らしから降りて、家族と穏やかな暮らしを選ぶ人はいます。ただ、成果を求める考え方の前提そのものを本気で問い直すのは、次の多元の段階だ、と書いています。

##### 人生の午前と午後

カール・ユングは、35 歳から 40 歳ごろに、心の大きな変化の準備が始まる、と書いています。

- 午前の意味：一人一人が育ち、外の世界に根を張り、子を育てること。それは自然の目的だ、とする
- 午後の意味：午後には午後の意味があるはずで、それは文化ではないか、と問う。昔の部族では、老いた人が、決まりと文化の受け継ぎの守り手だった
- 移るとき：人生の午後を、午前の計画で生きることはできない。午前の決まりを午後に持ち込む人は、魂の損傷でそれを支払うことになる

</details>

<details><summary>出典</summary>

出典：Erikson『Childhood and Society』W. W. Norton, 1950 初版（インド政府の事業 Digital Library of India のスキャン [dli.ernet.19961](https://archive.org/details/dli.ernet.19961) で確認。原本は BITS Pilani の図書館のもの。OCR の文字で読んだ）。親密と孤立は p.229（「The avoidance of such experiences because of a fear of ego loss may lead to a deep sense of isolation and consequent self-absorption」）、フロイトの「Lieben und arbeiten」の言い換えも同じ頁（「a general work-productiveness which would not preoccupy the individual to the extent that he loses his right or capacity to be a genital and a loving being」）、身と心の出会いから生殖性へ広がることは p.231（「the ability to lose oneself in the meeting of bodies and minds leads to a gradual expansion of ego interests and of libidinal cathexis over that which has been thus generated」）、生殖性と停滞は p.231（「Generativity is primarily the interest in establishing and guiding the next generation or whatever in a given case may become the absorbing object of a parental kind of responsibility」「a pervading sense (and objective evidence) of individual stagnation and interpersonal impoverishment」）／Jung「The Stages of Life」『The Structure and Dynamics of the Psyche』（Collected Works 8）Princeton University Press（ユング派の教育団体 Jungian Center for the Spiritual Sciences のサイトに置かれた [スキャン](https://jungiancenter.org/wp-content/uploads/2022/01/Jung-on-the-Stages-of-Life-CW-8.pdf) で確認。出版社の写しでもパブリックドメインでもない）。35 歳から 40 歳は p.395（「between thirty-five and forty—an important change in the human psyche is in preparation」）、午後を午前の計画で生きられないは p.399（¶784。「we cannot live the afternoon of life according to the programme of life's morning」）、午前の意味は p.399（「The significance of the morning undoubtedly lies in the development of the individual, our entrenchment in the outer world, the propagation of our kind, and the care of our children. This is the obvious purpose of nature」）、魂の損傷は p.400（「must pay for it with damage to his soul」）、午後の意味と文化は pp.399–400（「The afternoon of human life must also have a significance of its own」「Could by any chance culture be the meaning and purpose of the second half of life?」）、老いた人と文化の受け継ぎは p.400（¶788。「the old people are almost always the guardians of the mysteries and the laws, and it is in these that the cultural heritage of the tribe is expressed」）／Cook-Greuter (2013)「Nine Levels of Increasing Embrace in Ego Development」（著者のサイトに置かれていた PDF の [Wayback の記録](https://web.archive.org/web/20140928135208/http://www.cook-greuter.com/Cook-Greuter%209%20levels%20paper%20new%201.1%2714%2097p%5B1%5D.pdf)〔2014-09-28〕で確認）。達成者の力〔「Achievers are able to prioritize among many tasks and steps in a process」「capable of balancing the need for effectiveness with a desire for efficiency. The latter often allows them to truly delegate tasks to others」〕、多様な集まりに同時に属せることは p.46（「Achievers now can belong to diverse groups at the same time with different agendas and characteristics without feeling torn among them」）、達成者の独立と引退、成功を追う暮らしから降りる選び方と、前提の問い直しは次の段階だということは p.48（「The serious questioning of the underlying assumptions of the achievement mentality becomes a focus at the next, the Individualist stage」）、次の段階の落ち込みの面と親密な関係は p.58（「The realistic fear of being reabsorbed, that is sucked back into the "rat race" of the Achiever mindset by the demands of society」「The deep experience of worry and tensions that come from growing beyond the conventional mindset especially when it comes to intimate relationships」）／Smith (1776)『An Inquiry into the Nature and Causes of the Wealth of Nations』第 1 編第 10 章第 1 節（パブリックドメイン。[Project Gutenberg #3300](https://www.gutenberg.org/ebooks/3300) の本文を、ミラーの [gutenberg.pglaf.org](https://gutenberg.pglaf.org/3/3/0/3300/3300-0.txt) の写しで確認。「make up for a small pecuniary gain in some employments, and counterbalance a great one in others」「the wages of labour vary with the ease or hardship, the cleanliness or dirtiness, the honourableness or dishonourableness, of the employment」。逆向きの段も同じ節〔「in point of pecuniary gain, evidently under-recompensed」「all the most generous and liberal spirits are eager to crowd into them」「The contempt of risk, and the presumptuous hope of success」「Their pay is less than that of common labourers」〕）／Ware「Regrets of the Dying」（著者のサイトの [Wayback の記録](https://web.archive.org/web/20100310205804/http://www.inspirationandchai.com/Regrets-of-the-Dying.html)〔2010-03-10〕で確認。二つめの後悔「I wish I didn't work so hard」と「This came from every male patient that I nursed. They missed their children's youth and their partner's companionship」）／Graham, Beck, Jackson ほか (2024)「Do We Become More Lonely With Age? A Coordinated Data Analysis of Nine Longitudinal Studies」*Psychological Science* 35(6)（カリフォルニア大学の機関リポジトリ eScholarship の写しの [Wayback の記録](https://web.archive.org/web/20251220052527/https://escholarship.org/content/qt4rp0q40b/qt4rp0q40b.pdf)〔2025-12-20〕で確認。CC BY-ND 4.0。頁はオンライン先行版の頁）。U 字は p.1 の要旨〔「loneliness follows a U-shaped curve, decreasing from young adulthood to midlife and increasing in older adulthood」〕、役割の見立ては p.9 の考察〔「By midlife, social networks and roles may be more stable and satisfying」〕、結婚の状態は p.9 の結果〔「being divorced or widowed (vs. married)」「For individuals who were never married, the meta-analytic estimate indicated no effect on loneliness levels; however, several individual studies found an effect」〕／Luhmann & Hawkley (2016)「Age differences in loneliness from late adolescence to oldest old age」*Developmental Psychology* 52(6), 943–959（PMC の [著者原稿](https://pmc.ncbi.nlm.nih.gov/articles/PMC8015413/) で確認。山と谷は要旨と結果〔「two peaks (around 30 years and around 60 years) and two dips (around 40 years and around 75 years)」〕）。日本語は Claude の訳

</details>

</details>

### <span class="toc-sec"></span>心の負債は、返せるのか

AI から助言を得られる今も、人との関わり方は日々の暮らしの中で育ちます。これまでに身につけた力を、後回しにしてきたことに使う。そこから、心の負債を少しずつ返せるのでしょうか。

原典を見ると、返し方は一つではなさそうです。

- 消化しないまま残したものに触れ直して、組み込み直す
- 安全を足場に、少しずつ前へ進む
- 前の段階の強みを選んで使う
- 人とのやりとりの中で、自分の見落としに気づく
- 午前とは別の計画で、午後を生きる

どの道を、いつ、どれだけ使うかは、人それぞれなのかもしれません。

### <span class="toc-sec"></span>心の段階と、理解負債はどうつながるのか

二つがどうつながるのかは、まだ確かめていない問いです。手がかりになりそうなのは、キーガンの分け方です。キーガンは、知識を足せば応えられる課題と、違う仕方で知ることを求める課題とを分けました。AI による清算がどちらに当たるのかは、まだ言えません（次の畳み）。

<details class="acc" id="心の段階と理解負債はどうつながるのか"><summary>心の段階と理解負債は、どうつながるのか</summary>

<a id="cd-bridge"></a>🚧 工事中：この畳みは、まだ確かめていない問いを置いた所です。

#### キーガンは、課題をどう分けたのか

キーガンは、知り方を、何を知っているかでなく、どう知るかのことだ、と書いています。そのうえで、課題を二つに分けました。情報を足す学びで応えられる技術の課題と、もっと多く知るだけでなく、違う仕方で知ることを求める適応の課題です（リーダーシップ研究者のハイフェッツの語を借りた分け方）。

キーガンは、知識を求めているように見えて、実は知り方への求めだった、という例も挙げています。門限を守ってほしい親が子に望むのは、約束が大事だと知ることだけでなく、子が自分で約束を大事にするようになることだ、というものです。出典は、畳み「[キーガンが考えた大人の暮らしの課題](#発達の段階で同じ形の差は起きてきたか)」の出典にあります。

#### 理解負債は、心の負債の利払いなのか

人は、周りに合わせたやり方で暮らしを回しています。そのやり方を続けるために、周りの速さに合わせて分かったことにしたり、遅れを見せないために確かめずに使ったりすることがあります。そうして理解を後回しにするなら、理解負債は、心の負債の取り立てを先へ延ばすための利払いとして負われるのかもしれません。

本当に利払いのような形なのかを、ここまでの章で使った見方で、二つの負債に当ててみます。欄に何を当てるかは、このページの読みです。利払いの行は、原典に当たったものではなく、このページの仮説です。

<div class="tablefit ks-stack">

| 負債の見方 | 理解負債 | 心の負債 |
|---|---|---|
| 先に受け取るもの | 十分に分からなくても使えるもの。理解するより速く作ったコード（ゴーマン） | 周りに合わせたやり方で、早く居場所を得ること。社会への適応（pjdhiro の見方。キーガンは、多くの大人は周りの期待に書き込まれる心から始まる、と書く） |
| あとで払うもの（元本） | 仕組みや根拠を確かめる時間。壊さずに変えるために、まず理解する余分な時間（ゴーマン） | 暮らしの求めが変わったときに、身につけたやり方を組み直す手間。もっと多く知るだけでなく、違う仕方で知ること（キーガン） |
| 借りているあいだに積もるもの（利息） | 理解が、コードの伸びに遅れていく。生成の速さで加速する（アフマド・ゴーマン） | 満たされない欲求が引き留め、固い守りが自分で続いていく（マズロー） |
| 取り立てを先へ延ばすために払うもの（利払い） | 心の負債の列の払い方は、理解を後回しにすることなので、ここで理解負債が新しく積もる。止まると不利になるので、次も止まれない（第七章） | 前のやり方を続けるために、周りの速さに合わせて分かったことにする。遅れを見せないために、確かめずに使う |
| 誰が負担するか | 作った本人やチームのことも、使う顧客や社会のこともある（pjdhiro） | 身近な人たちと、のちの本人 |
| いつ表に出るか（満期） | コードを変える時（ゴーマン）。AI で確かめる手間が下がると、多くの人に一度に来るのかもしれない（[第八章](#cd-fear)） | ストレスの下で、前の段階を使うか、そこへ戻るとき（クック＝グロイター） |
| 返せないと、どうなるか（取り立て） | 理論を持つチームが解けると、プログラムも死ぬ（ナウア） | その段に特有の病理が現れる（ウィルバー） |
| どう返すか（清算） | 手を入れる前に、理解する時間を払う（ゴーマン）。土台ごと替わる清算もありうる（第十一章） | 触れ直して組み込み直す、別の計画へ移るなど、いくつもの道がある（ウィルバー・ユングほか） |

</div>

表から言えることは、次のとおりです。

- 重なる所：どちらも、今の場に早く合わせて進めることを先に受け取り、確かめ直す手間や組み直す手間をあとで払います。求めが変わる時や圧のかかる場面で表に出る所も同じです
- 仮説の芯：理解を後回しにする一つの行いが、心の負債の側では利払いに、理解負債の側では新しい借りに当たります
- 重ならない所：ふつうの利払いは、払っても借りは増えません。ここでは、払うたびに理解負債が積もるので、利息を新しい借りで払う形に近く、たとえが合うのは、取り立てを先へ延ばす所までです
- 重ならない所：理解負債のすべてが利払いではありません。すぐ返すことを条件に、速さのために負う借り（カニンガム）は、心の負債と関わらずに負えます
- 重ならない所：負担する人がずれることがあります。理解負債の損は、使う顧客や社会に移ることがあります。心の負債は、身近な人たちとのちの本人が負担します

仮説のとおりなら、理解負債の満期が来たときに、利払いの道も絶たれます。そのとき、心の負債の取り立ても一緒に来るのかもしれません（[清算は、心に何を起こすのか](#cd-mind)）。表の原典の文は、「[技術・経営・心・理解の負債を、負債の形につなぐ](debt-shapes.html)」の表と出典、畳み「[キーガンが考えた大人の暮らしの課題](#発達の段階で同じ形の差は起きてきたか)」の出典にあります。

#### まだ確かめていないこと

- AI による清算は、キーガンの言う適応の課題に当たるのか。キーガンが書いたのは大人の暮らしの課題で、AI による清算ではない。土台ごと替わる清算（第十一章の畳み「知識の負債を清算するとはどういうことか」）なら当たりそうにも見えるが、確かめていない
- 心の段階が移るあいだに、理解負債は増えるのか
- 段階ごとの差の扱い方（上の人に預ける・認めずに打ち消す・追い越そうとする。[理解が追いつかない差は、段階ごとにどう扱われうるか](comprehension-debt-term.html#cdt-gap-stages)）は、どれも差を確かめずに先へ送る形にもなりうる。それが理解負債を増やすのか

</details>

<details><summary>詳しく — 知識の負債と同じ問いに、今どう答えられるのか</summary>

<a id="cd-part4-answer"></a>知識の負債と同じ問いに、今の答えを並べます。

- 何が負債か：その時々の暮らしで早く居場所を得たことと引き換えに残る、身につけたやり方を組み直す手間。以前のやり方がそのまま残る形と、一つの科目に打ち込んで、別の科目を後に回した分が残る形がありそう
- なぜ負うか：暮らしの求めに応えると、居場所や任される仕事が先に手に入るから。本人が選ばなくても、暮らしの求めが変わることで差が開くこともある
- 誰が負担するか：育った力は本人と仕事の場の人たちが享受し、後回しにした時間は身近な人たちとのちの本人が負担する、とこのページは読む
- どう清算されるか：原典には、触れ直して組み込み直す、安全を足場に少しずつ進む、締め出した自分を受け入れる、別の計画へ移る、前の段階の強みを選んで使う、と、いくつもの返し方が書かれている。どれが合うかは人それぞれかもしれない。知識の負債で見た、土台ごと替わる清算に当たるものが心の成長にもあるのかは、まだ問いのまま

</details>

<p class="reader-lead"><span class="reader-lead__label">この章の答え</span>暮らしに合わせて早く居場所を得た分、身につけたやり方を組み直す手間が、あとに残ります。返し方は一つではなく、人それぞれにありえます。</p>

<!--TURN-->

第三部では、差が分かっていても止まらない理由を、記録と、負う人の心と、一人の人生の中で見ました。記録では、目先の得と短い時間軸が効いていました。心の側では、先へ進みたい欲と、負ったあとの恐れが、同じ負債の両面として見えました。

第四部では、AI の時代にも、同じことが起きるのかを見ます。AI は差を広げるのか、埋めるのか。何世代も積もった負債を清算するのか。

<!--/TURN-->

<!--PART:第四部|今回も、そうなるのか-->

## AI は、差を広げるのか、埋めるのか

<!--OPEN-->

<a id="cd-ai-evidence"></a>過去の道具は、差を広げることも、差に対処する助けになることもありました。AI はどちらに働くのでしょうか。

### <span class="toc-sec"></span>AI を使うと、理解はどうなるのか

AI を使った人の理解や確かめ方を測った研究です。多くは短い期間の研究で、人数の少ないものや、査読の前の論文も含みます。

<div class="tablefit ks-stack">

| 研究 | 誰に、何を | 結果 |
|---|---|---|
| シェンとタムキン 2026 | Python を一年以上使う 52 人に、新しいライブラリを AI あり・なしで使わせ、そのあと AI なしで理解を試した | AI ありの人は、27 点の試験で平均 4.15 点（15.4%）低かった（第 3 版）。説明を求めたり概念を聞いたりした人は、点が保たれていた |
| バスタニほか 2025 | トルコの高校生、約 1,000 人の数学の練習 | 普通の AI で練習した人は、AI を外した試験で 17% 下がった。答えを出さないように作った家庭教師の AI では、下がりがほぼ消えた |
| コスミナほか 2025 | 54 人の小論文 | AI で書いた人の 83.3%（18 人中 15 人）が、書いた直後に自分の文を正しく引けなかった |
| ファンほか 2024 | 大学生 117 人の作文 | AI を使った人は作文の得点は伸びたが、知識の獲得と転移は差が無かった |
| ベッカーほか 2025 | 熟練の開発者 16 人・246 件の課題 | AI を使えると、終えるのに 19% 長くかかった。本人たちは、事後も 20% 速くなったと見積もっていた |
| リーほか 2025 | 知識労働者 319 人の自己申告 | AI を信じるほど批判的に考えることが少なく、自分に自信があるほど多かった |
| ペリーほか 2023 | 47 人の、安全に関わるプログラミング | AI を使った人は安全でないコードが多く、しかも安全だと信じやすかった。AI を疑って問いを言い換えた人は、安全なコードが多かった |
| ナムほか 2024 | 32 人が見知らぬコードを読む | AI の説明で、終えた課題の数は増えたが、理解の度合いは検索と差が無かった。利得は経験のある人だけに出た |
| カゼミタバールほか 2023 | 10〜17 歳の初学者 69 人 | AI でコードを書く成績は上がり、手で直す力は下がらなかった。事前の力が高い子は、一週間後の保持も高かった |
| ケスティンほか 2025 | ハーバードの物理の 194 人 | 教え方の知見で組んだ AI の家庭教師では、学習の伸びの中央値が、教室の能動学習の 2 倍を超えた |
| ワンほか（査読前） | 家庭教師 700 人超・生徒 1,000 人 | 教える人を AI が支えると、単元を習得する生徒が 4 ポイント増えた。年度末の試験では差が無かった |
| ジフチほか 2025 | Google の 3 人の開発者が、12 か月で 39 の移行 | 変更の 74.45% を AI が作った。かかった時間が 50% 減った、というのは本人たちの見積もり |
| ディッグスほか 2024 | 古い言語（MUMPS とメインフレームのアセンブラ）に、AI で注釈を付けた | 注釈はおおむね作り話が無く、読みやすく役立った。読んだ人の理解が増えたかは測っていない |

</div>

### <span class="toc-sec"></span>何で分かれるのか

結果は、次の所で分かれて見えます。分け方は、このページがしたことで、どの研究も、これを一度に示してはいません。

- 何を AI に渡すか：作業や答えを渡すと理解は下がり、説明や概念を聞く使い方では保たれた（シェンとタムキン・バスタニほか）
- AI を疑うか：AI を信じるほど確かめなくなり、疑って問いを組み直す人は結果が良かった（リーほか・ペリーほか）。速くなったという感じは、測った時間と食い違った（ベッカーほか）
- 道具の作り：答えを出さない作りや、教え方の知見で組んだ作りは、下がりを消したり、伸ばしたりした（バスタニほか・ケスティンほか・ワンほか）
- もとの力：経験のある人や、事前の力が高い人ほど得をした（ナムほか・カゼミタバールほか）

### <span class="toc-sec"></span>古いコードを、人は AI の説明で理解できるようになるのか

直接測った研究には、まだ当たっていません。AI は古いコードに注釈を付けられ（ディッグスほか）、移す手間も減らしました（ジフチほか）。けれども、説明が出せることと、人が理解したことは別です。

<details><summary>出典</summary>

出典：Shen & Tamkin「How AI Impacts Skill Formation」[arXiv:2601.20245](https://arxiv.org/abs/2601.20245)（第 3 版で本文を確認。p.9 の「There is a 4.15 point difference between the means of the treatment and control groups. For a 27-point quiz, this translates into a 15.4% score difference」、要旨の「three of which involve cognitive engagement and preserve learning outcomes even when participants receive AI assistance」。第 1 版では差を 17% と書いている）／Bastani ほか「Generative AI without guardrails can harm learning」*PNAS* 122(26), 2025, e2422633122（[PMC の全文](https://pmc.ncbi.nlm.nih.gov/articles/PMC12232635/)で本文を確認。「students actually perform worse than those who never had access (17% reduction in grades for GPT Base)」「These negative learning effects are largely mitigated by the safeguards in GPT Tutor」）／Kosmyna ほか「Your Brain on ChatGPT: Accumulation of Cognitive Debt when Using an AI Assistant for Essay Writing Task」[arXiv:2506.08872](https://arxiv.org/abs/2506.08872)（本文で確認。p.31 の「In the LLM‑assisted group, 83.3 % of participants (15/18) failed to provide a correct quotation」）／Fan ほか「Beware of Metacognitive Laziness」[arXiv:2412.09315](https://arxiv.org/abs/2412.09315)（本文で確認。「ChatGPT group outperformed in the essay score improvement but their knowledge gain and transfer were not significantly different」）／Becker ほか「Measuring the Impact of Early-2025 AI on Experienced Open-Source Developer Productivity」[arXiv:2507.09089](https://arxiv.org/abs/2507.09089)（第 2 版で本文を確認。「After completing the study, developers estimate that allowing AI reduced completion time by 20%. Surprisingly, we find that allowing AI actually increases completion time by 19%」）／Lee ほか「The Impact of Generative AI on Critical Thinking」CHI 2025（[Microsoft Research に置かれた著者稿](https://www.microsoft.com/en-us/research/wp-content/uploads/2025/01/lee_2025_ai_critical_thinking_survey.pdf)で本文を確認。「higher confidence in GenAI is associated with less critical thinking, while higher self-confidence is associated with more critical thinking」）／Perry ほか「Do Users Write More Insecure Code with AI Assistants?」CCS 2023（[arXiv:2211.03622](https://arxiv.org/abs/2211.03622) の第 3 版で本文を確認。「participants who had access to an AI assistant wrote significantly less secure code」「were also more likely to believe they wrote secure code」、p.11 の「those that were more likely to proactively adjust parameters and re-phrase prompts were more likely provided correct and secure code」）／Nam ほか「Using an LLM to Help With Code Understanding」ICSE 2024（[arXiv:2307.08177](https://arxiv.org/abs/2307.08177) の第 3 版で本文を確認。p.2 の「we did not find the utility gains in terms of time and understanding level」、p.6 の「whereas students did not experience significant gains」）／Kazemitabaar ほか「Studying the effect of AI Code Generators on Supporting Novice Learners in Introductory Programming」CHI 2023（[arXiv:2302.07427](https://arxiv.org/abs/2302.07427) の第 2 版で本文を確認。「while not decreasing performance on manual code-modification tasks」「learners with higher Scratch pre-test scores performed significantly better on retention post-tests, if they had prior access to Codex」）／Kestin ほか「AI tutoring outperforms in-class active learning」*Scientific Reports* 15, 2025, 17458（[PMC の全文](https://pmc.ncbi.nlm.nih.gov/articles/PMC12179260/)で本文を確認。「The median learning gains for students … in the AI-tutored group were over double those for students in the in-class active learning」）／Wang ほか「Tutor CoPilot: A Human-AI Approach for Scaling Real-Time Expertise」[arXiv:2410.03017](https://arxiv.org/abs/2410.03017)（第 3 版で本文を確認。「students whose tutors used Tutor CoPilot were 4 percentage points more likely to master mathematics topics」、p.16 の「we did not find statistically significant improvements in end-of-year math test scores」）／Ziftci ほか「Migrating Code At Scale With LLMs At Google」[arXiv:2504.09691](https://arxiv.org/abs/2504.09691)（本文で確認。「74.45% of the code changes and 69.46% of the edits were generated by the LLM」、p.9 の「the reported 50% time savings is based on developer perception and estimations」）／Diggs ほか「Leveraging LLMs for Legacy Code Modernization」[arXiv:2411.14971](https://arxiv.org/abs/2411.14971)（本文で確認。「LLM-generated comments for MUMPS and ALC are generally hallucination-free, complete, readable, and useful」）。日本語は Claude の訳

</details>

### <span class="toc-sec"></span>昔の議論には、どんな対処の手がかりがあるのか

向きの列は、それぞれの記述から、このページが読み取ったものです。

<div class="tablefit ks-stack">

| 時代 | 誰が | 何を書いたか | 向き |
|---|---|---|---|
| 文字 | ソクラテス（『パイドロス』275d–276a） | 書かれた言葉は絵に似て、問いかけても同じ一つの答えしか返さず、誰に答えるべきかを知らない。より良いのは、学ぶ人の魂に知識とともに書き込まれ、自分を守れる言葉 | 学ぶ人の魂に、言葉を書き込む |
| 活版印刷 | エラスムス | 刷る者の罰せられない勝手が、悪の一部をもたらしている。誰でもパン屋になれるわけではないのに、刷る仕事は誰にも禁じられていない | 作る側の量と質を絞る |
| 情報の豊かさ | サイモン（p.42–43） | 情報を処理する仕組みが注意の求めを減らすのは、作り出すより多く吸い込むとき、つまり話すより多く聞いて考えるときだけ。注意を節約するには、情報を濃くするものでなければならない | 濃くして返す |

</div>

#### 情報を濃くして返す使い方は、盾になるのか

サイモンの原則（情報を処理する仕組みが注意を節約するのは、作り出すより多く吸い込むときだけ。上の表）を、AI に当ててみます。この当てはめは Claude のものです。

- 人が読める量より多くのコードや文章を作り出す使い方は、注意の求めを増やし、理解負債を積もらせる向きに働きそう
- 読んだものを吸い込み、要る所へ濃くして返す使い方は、注意の求めを減らす向きに働きそう

<details><summary>詳しく — AI の説明は理論を持つ人の代わりになるのか、確かめる力はどこに残るのか</summary>

##### AI の説明は、理論を持つ人の代わりになるのか

- オスマニ：大きなコードの全体を頭に持ち続けることは、もうできない。Claude Code のチームは、理解が要るときに、その部分だけを AI に説明させて作り直している、とオスマニは紹介し、この種の負債は、多くの技術者が思うより取り戻しやすい、と書く
- ナウア：チームが解けたあとに、文書だけから理論を立て直すことは、厳密には不可能。元のチームの理論を少し知る人が立て直すときでも、よくて高くつき、元と違う理論になりうる

AI の説明が、理論を持つ人のそばで働くことの代わりになるのかは、まだ分かりません。

##### 確かめる力は、人の側のどこに残るのか

Anthropic が自社のエンジニアと研究者を調べた報告は、監督の逆説（paradox of supervision）と呼ぶものを挙げています。

- Claude（Anthropic の AI）をうまく使うには、人が監督することが要る
- その監督には、コーディングの技能が要る
- その技能は、AI に頼りすぎると衰えるかもしれない、まさにその技能

解決に AI を使うときも、AI の出力を確かめる力を、人の側のどこに残しておくかが問われるのかもしれません。

</details>

<details class="acc" id="道具は薬でもあり毒でもあるのか"><summary>道具が益にも害にもなる話</summary>

<a id="cd-pharmakon"></a>章「[社会が変わるたびに、同じ形の差は書かれてきたか](#cd-eras)」の表の最初の行の文字には、同じ道具が、使う人に益にも害にもなる、という古い話があります。プラトンの『パイドロス』で、文字を発明した神テウトが、王タモスに文字を差し出す話です（参考：[AI の時代に、差になるスキルは何か](capacity-after-ai.html#道具はどの量を引き受けてきたか)）。

王は、文字を薬でないとは言っていません。何に効く薬なのかを言い直しています。テウトと王の言い分を並べると、次のようになります。

| 項目 | テウト（文字を生んだ神） | 王タモス |
|---|---|---|
| 文字は、何の薬か | 記憶と知恵の薬（φάρμακον、パルマコン）として見つけられた（274e） | 記憶の薬ではなく、思い出させることの薬だ（275a） |
| 学ぶ人に、何をもたらすか | 記憶と知恵 | 魂に忘れることをもたらし、知恵そのものでなく、知恵の見かけを与える（275a） |
| 益と害を、誰が判じるか | 生んだ技術を王に見せ、ほかのエジプトの人に分け与えるべきだと言った（274d） | 技術を生む者と、その技術が使う人に害になるか益になるかを判じる者は別だ（274e） |

王は、テウトが好意から、文字の力の反対を言った、と答えています。原文では、同じ薬の語が二度出ます。

<a id="cd-both"></a><details><summary>詳しく — パルマコンの語は、効くものと害になるものの両方を指す</summary>

パルマコンの語は、もともと、効くものと害になるものの両方を指します。リデルとスコットの古代ギリシア語の辞書は、この語の第一の意味を、癒すものであれ害するものであれ、薬、と書いています。ホメロスの『オデュッセイア』には、良いものも多く、ひどいものも多い薬、という句があり（4.230）、辞書は、病より強すぎる薬、つまり病より悪い治し方、という言い方も挙げています（ソポクレスの断片）。そう読むと、王が言い直したのは、文字が薬か毒かではなく、文字がどちらの向きに効くか、だったと読めそうです。英訳の特効薬や霊薬は、片方の向きだけを訳しています。

</details>

王の言葉を、AI の時代に当ててみます。pjdhiro は、構造は何も変わっていない、と見ています。変わったのは、文字の書き手が人から AI になったことだけだ、というのです。AI は、記憶だけでなく、推論や思考の薬のようにも見えます。けれども、技術を生む力と、それが使う人に益か害かを判じる力は別だ、という王の前置きはそのまま残ります。王が言った薬と毒の両面も、変わっていない、と pjdhiro は見ています。

同じ AI が、理解負債を積もらせる向きにも、それを清算する向きにも効く、と言えそうです。王が言った知恵の見かけは、常識として取り繕われた誤解にも近く見えます。文字の時代から積もってきた知恵の見かけも、清算の向こうにあるのかもしれません。どちらに効くかは、道具の側だけでなく、使い方と使う人の側でも決まるのかもしれません。この読みは、このページのものです。

<details><summary>出典</summary>

出典：プラトン『パイドロス』のギリシア語原文（Burnet の校訂。Perseus Digital Library の [274d](https://www.perseus.tufts.edu/hopper/text?doc=Perseus:text:1999.01.0173:text=Phaedrus:section=274d)「τὰς τέχνας ἐπέδειξεν, καὶ ἔφη δεῖν διαδοθῆναι τοῖς ἄλλοις Αἰγυπτίοις」と [274e](https://www.perseus.tufts.edu/hopper/text?doc=Perseus:text:1999.01.0173:text=Phaedrus:section=274e)「μνήμης τε γὰρ καὶ σοφίας φάρμακον ηὑρέθη」「κρῖναι τίν᾽ ἔχει μοῖραν βλάβης τε καὶ ὠφελίας τοῖς μέλλουσι χρῆσθαι」と [275a](https://www.perseus.tufts.edu/hopper/text?doc=Perseus:text:1999.01.0173:text=Phaedrus:section=275a)「τοῦτο γὰρ τῶν μαθόντων λήθην μὲν ἐν ψυχαῖς παρέξει」「οὔκουν μνήμης ἀλλὰ ὑπομνήσεως φάρμακον ηὗρες」。英訳では、ジョウエットは二度の薬の語を二度とも「specific」〔特効薬〕、ファウラーは二度とも「elixir」〔霊薬〕と訳している）／ジョウエットの英訳（[Project Gutenberg #1636](https://www.gutenberg.org/ebooks/1636)。本文はミラーの [gutenberg.pglaf.org](https://gutenberg.pglaf.org/1/6/3/1636/1636.txt) の写しで確認。「a specific both for the memory and for the wit」「The specific which you have discovered is an aid not to memory, but to reminiscence」）／ファウラーの英訳（Loeb 第 1 巻、1914 初版。Perseus の頁の表示は Vol. 9・1925。Perseus の [274e](https://www.perseus.tufts.edu/hopper/text?doc=Perseus:text:1999.01.0174:text=Phaedrus:section=274e)・[275a](https://www.perseus.tufts.edu/hopper/text?doc=Perseus:text:1999.01.0174:text=Phaedrus:section=275a)。274d の「To him came Theuth to show his inventions, saying that they ought to be imparted to the other Egyptians」、「an elixir of memory and wisdom」「the ability to judge of their usefulness or harmfulness to their users belongs to another」「a power the opposite of that which they really possess. For this invention will produce forgetfulness」「an elixir not of memory, but of reminding」）／Liddell & Scott『A Greek-English Lexicon』（Jones と McKenzie の改訂版）の φάρμακον の項（[Perseus の版](https://www.perseus.tufts.edu/hopper/text?doc=Perseus:text:1999.04.0057:entry=fa/rmakon)で確認。「drug, whether healing or noxious」、Od.4.230 の「φάρμακα, πολλὰ μὲν ἐσθλὰ .., πολλὰ δὲ λυγρά」、「healing remedy, medicine」、「poison」、「μεῖζον .. τῆς νόσου τὸ φ. the cure too strong for, i. e. worse than, the disease, S. Fr. 589.4」）。日本語は Claude の訳

</details>

</details>

#### 差を生んだ道具は、その差への対処にも使われてきたのか

<a id="cd-hoko"></a>差を嘆いた人が、同じ文書の中で、道具が益にも働くことや、道具による対処を書いている例があります。

- 文字：テウトは文字を記憶と知恵の薬として差し出し、王は、思い出させることの薬で、知恵の見かけを与える、と言い直した。同じ薬の語が、効くものと害になるものの両方を指す（上の畳み「道具が益にも害にもなる話」）
- 研究の記録：ブッシュは、出版が記録を本当に使う力をはるかに越えて広がった、と書いた同じ節で、新しい強力な道具（光電管・写真・真空管・継電器など）が使われ始め、科学の記録の扱い方を変える兆しがある、と書いている
- 情報の豊かさ：サイモンは、情報を処理する仕組みが注意の求めを減らすのは、作り出すより多く吸い込むときだけだ、と書いている（上の表）

#### 矛と盾は、同じ能力を持つのか

過去にもこうした例があるなら、AI も、差を広げる矛にも、差を埋める盾にも使えるかもしれない、と pjdhiro は見ています。この形を、pjdhiro は、矛と盾が同じ能力を持つ、と言います。同じ能力が矛にも盾にもなることは、過去と同じかもしれない、とも見ています。

<details><summary>出典</summary>

出典：Bush「As We May Think」の第 1 節（書誌は章「[社会が変わるたびに、同じ形の差は書かれてきたか](#cd-eras)」の出典）。「publication has been extended far beyond our present ability to make real use of the record」「But there are signs of a change as new and powerful instrumentalities come into use」「there are plenty of mechanical aids with which to effect a transformation in scientific records」。日本語は Claude の訳

</details>

<details><summary>出典</summary>

出典：『パイドロス』275d–276a は、ジョウエットの英訳（[Project Gutenberg #1636](https://www.gutenberg.org/ebooks/1636)。本文はミラーの [gutenberg.pglaf.org](https://gutenberg.pglaf.org/1/6/3/1636/1636.txt) の写しで確認。「if you want to know anything and put a question to one of them, the speaker always gives one unvarying answer」「they are tumbled about anywhere among those who may or may not understand them, and know not to whom they should reply」「an intelligent word graven in the soul of the learner, which can defend itself」）／エラスムスは、章「[社会が変わるたびに、同じ形の差は書かれてきたか](#cd-eras)」の出典の版の同じ項（「Non licet cuiuis pistorem esse」「quaestus est nulli mortalium interdictus」「nonnullam mali partem inuehit horum impunita licentia」）／Simon (1971) の書誌と写しは、[AI の時代に、差になるスキルは何か](capacity-after-ai.html#注意は思考の手前にあるのかもしれない)の出典（p.42 の「An information-processing subsystem (a computer or new organization unit) will reduce the net demand on the rest of the organization's attention only if it absorbs more information previously received by others than it produces—that is, if it listens and thinks more than it speaks」、p.43 の「To be an attention conserver for an organization, an information-processing system … must be an information condenser」）／[Naur (1985)](https://doi.org/10.1016/0165-6074(85)90032-8) の再録 p.235（[写し](https://pages.cs.wisc.edu/~remzi/Naur.pdf)。「program revival, that is reestablishing the theory of a program merely from the documentation, is strictly impossible」。書誌と写しは[理解負債とは](comprehension-debt-term.html#理解負債は新しい差なのか)の出典）／Osmani (2026)「[Critical thinking when agents do the work](https://x.com/addyosmani/status/2117512471930167377)」著者の X の記事、2026-11-03（本文で確認。要るときに理解を作り直す段）／Huang ほか (2025)「[How AI is transforming work at Anthropic](https://www.anthropic.com/research/how-ai-is-transforming-work-at-anthropic)」Anthropic、2025-12-02（企業の公式の頁の本文で確認。社員 132 人への調査・53 人へのインタビュー・社内の Claude Code の記録の分析。「supervising Claude requires the very coding skills that may atrophy from AI overuse」）

</details>

<p class="reader-lead"><span class="reader-lead__label">この章の答え</span>作業を AI に任せると、あとで AI なしで試したときに理解が下がる、という研究がいくつも出ています。ただ、何を AI に渡すか、AI を疑うか、道具の作り、もとの力で分かれます。古い差を AI の説明で人が理解できたかは、まだ測られていません。同じ道具が差を広げる矛にも、埋める盾にもなりうるのは過去と同じかもしれない、と pjdhiro は見ています。</p>

## AI は、何世代も積もった負債を清算するのか

<!--OPEN-->

<a id="cd-settle"></a>文字や印刷で、知識を次の世代に渡しやすくなりました。よく確かめられた知識も、常識として通ってきた誤解も、どちらも引き継がれます。前の世代が享受した便利さのリスクを、あとの世代が負担している形だ、とこのページは読みます。

### <span class="toc-sec"></span>この章でいう、知識の負債とは

次の両方を指します。清算の対象として見るのは、とくに後の誤解の方です。

- 根拠を確かめないまま、受け継いで使ってきた知識
- その中に混じって、常識として通ってきた誤解

### <span class="toc-sec"></span>積もった知識の負債に、決着をつける時が来るのか

pjdhiro は、AI が広がることで、数百年かけて積もった知識の負債に決着をつける時が来るかもしれないと見ています。このページで示したいのも、そうしたさまざまな理解負債の清算が AI によって行われることで、IT システムの保守の話ではなく、世界の知識の話だ、というのです。

カーライルは 1829 年に、人は手だけでなく、頭と心まで機械のようになった、と書きました（[第三章の表](#cd-eras)）。そのころから受け継いだ常識にも、確かめないまま積もったものがあるのかもしれません。

### <span class="toc-sec"></span>AI は、照らす助けにも、誤りを広める側にもなる

AI は、古い記録を探し、いまの説明と照らし合わせる助けになります。一方で、AI が作ったもっともらしい誤りも、広まりやすくなります。
<!--UML:attr AI の働き | 古い記録と今の説明を照らす助け-->

<a id="cd-crosscheck"></a>次の例を並べて、どちらの向きもありうることを見ます。例の選び方は、このページのものです。

- **照らし合わせて、誤りが分かった例。** コンスタンティヌスの寄進状は、8 世紀の半ばを過ぎたころに書かれたとされる文書で、15 世紀に、ロレンツォ・ヴァッラが偽りだと示した。ヴァッラは、言葉の使われ方が時代とともに変わることを手がかりにした（コールマン 1922）
- **誤りを正す話が、誤りだった例。** ホウレンソウに鉄が多いと信じられたのは小数点の打ち間違いのせいだ、という話は、学術の文献でくり返し引かれてきた。引用を一つずつたどると、打ち間違いがあったという証拠は無かった（レクダル 2014）
- **文献が、誤りを裏書きしている例。** 学び方の型（学習スタイル）に合わせて教えると成果が上がる、という考えは、くり返し試され、うまくいかないと示されてきた。それでも、医療の教育の論文 112 本の 91% は、学習スタイルが役に立つという前提で書かれていた（ニュートンほか 2021）

初めの二つは、人が手間をかけて照らし合わせた例です。AI がその手間を小さくすれば、同じことをしやすくなるかもしれません。けれども、三つめのように、頼る文献の多くが誤りを裏書きしていれば、AI も、その誤りを引き継ぐのかもしれません。

### <span class="toc-sec"></span>AI と話すと、思い込みは弱まるのか

<a id="cd-ai-dialogue"></a>陰謀論を信じる 2,190 人を、信じる根拠について AI（GPT-4 Turbo）と話す人と、別の話題で AI と話す人に分けて比べた研究があります。根拠について話した人では、信じる度合いが約 20% 下がり、2 か月後も戻っていませんでした（コステロほか 2024）。

- この AI は、陰謀論を信じないように説得せよ、と指示されていた。著者は、歯止めが無ければ、AI が疑わしい考えを信じ込ませることも十分にありうる、と書いている
- 測ったのは、一人ひとりの信じる度合い。常識や制度が改まるかは、測っていない

<details><summary>出典</summary>

出典：Coleman 訳『The Treatise of Lorenzo Valla on the Donation of Constantine』Yale University Press, 1922 の訳者の序（[Project Gutenberg #70092](https://www.gutenberg.org/ebooks/70092)。本文はミラーの [gutenberg.pglaf.org](https://gutenberg.pglaf.org/7/0/0/9/70092/70092-0.txt) の写しで確認。「written probably not long after the middle of the eighth century」「he used effectively the method of studying the usage of words in the variations of their meaning and application」。序は、クザーヌスが約 7 年先に同じ論点の一部を書いていた、とも述べる）／Rekdal「Academic urban legends」*Social Studies of Science* 44(4), 2014, pp.638–654（[PMC の全文](https://pmc.ncbi.nlm.nih.gov/articles/PMC4232290/)で本文を確認。「there is no evidence indicating that the decimal point error ever occurred」）／Newton ほか「The Learning Styles Neuromyth Is Still Thriving in Medical Education」*Frontiers in Human Neuroscience* 15, 2021, 708540（[PMC の全文](https://pmc.ncbi.nlm.nih.gov/articles/PMC8385406/)で本文を確認。「91% of 112 recent research papers published on Learning Styles are based upon the premise that Learning Styles are a useful approach to education」「This has been tested repeatedly and been shown not to work」）／Costello ほか「Durably reducing conspiracy beliefs through dialogues with AI」*Science* 385(6714), 2024, [eadq1814](https://doi.org/10.1126/science.adq1814)（ペンシルベニア大学ウォートン校が置いた[著者稿](https://marketing.wharton.upenn.edu/wp-content/uploads/2024/08/David-Rand-Paper_Durably-reducing-conspiracy-beliefs-through-dialogues-with-AI-Full-manuscript-RR-Science-Preprint-1.pdf)で本文を確認。「engaged 2,190 conspiracy believers in personalized evidence-based dialogues with GPT-4 Turbo. The intervention reduced conspiracy belief by ~20%. The effect remained 2 months later」「Absent appropriate guardrails, however, it is entirely possible that such models could also convince people to adopt epistemically suspect beliefs」）。日本語は Claude の訳

</details>

### <span class="toc-sec"></span>清算は、どこまで進むのか

このページの材料で示せるのは、AI が古い記録と今の説明を照らし合わせる助けになることと、AI との対話で一人の思い込みが弱まった研究があることまでです。清算が、常識の土台まで進むかは、pjdhiro の見方として置いています。
<!--UML:constraint 清算が常識の土台まで進むことを、このページの材料で示せたと読まない-->

### <span class="toc-sec"></span>常識を壊すほどのことも、起きるのか

第八章で見た心細さは、この、頼ってきた常識が揺らぐときのものです。

pjdhiro は、その清算は、神は死んだ、のようなことが起きるかもしれないほど、常識を壊すかもしれない、と見ています。神は死んだ、は哲学者のフリードリヒ・ニーチェの言葉で、ニーチェは、神への信と、人が抱える負い目とを結びつけて書いた人でもあります。土台ごと替わる清算で負い目がどうなりうるかは、下の畳みの節「[常識が壊れることもあるのか](#常識が壊れることもあるのか)」に、ニーチェの記述と解説を置きました。

今は、安定していた場から AI という波が立ち、既存のものと衝突して縁を作っている最中だ、と pjdhiro は[創造の五段階](../cs/reader/five-stages.html)になぞらえて見ています。

<details class="acc" id="ai-は世界の知識の負債を清算するのか"><summary>知識の負債を清算するとはどういうことか</summary>

#### 清算とは、何をすることか

清算には、貸し借りを差し引いて決まりをつける向きと、続けられなくなったものを畳んで、残りを引き取らせる向きがあります。ただ、pjdhiro は、この二つの向きは、どちらも旧来の社会の土台が成り立ち続けることを前提にしているように感じる、と見ています。新製品の開発でたとえると、電気が普及していく社会の入り口に立って、電気を使って釜戸を効率化しよう、というスローガンを立てているようだ、というのです。AI で理解負債を返す、という言い方も、返す相手と返す仕方が今のまま残ることを前提にしているのかもしれません。そこで、清算の向きを三つに並べます。

<div class="tablefit ks-stack">

| 向き | 何をするか | このページの材料 | 土台 |
|---|---|---|---|
| 返して終える | 貸し借りを差し引いて、決まりをつける | 書き直して返す（カニンガム）。組織を作り直して返す（ブランク）。理解が要る部分だけを AI に説明させて作り直す（オスマニが紹介した Claude Code のチームのやり方。章「[AI は、差を広げるのか、埋めるのか](#cd-ai-evidence)」） | 今のまま残る |
| 畳んで引き取らせる | 続けられなくなったものを畳み、残りを引き取らせる | 払えなければ、債権者がすぐに会社を引き取る（マートン。「[技術・経営・心・理解の負債を、負債の形につなぐ](debt-shapes.html#収まらない所)」） | 今のまま残る |
| 土台ごと替わる | 負債が乗っていた土台そのものが替わり、返す相手も、返す仕方も、今のままでは残らない | 神への信が退くと、その信の上に建っていた道徳も崩れる。負い目から解かれることも、負い目が内へ閉じて返せなくなることもある（ニーチェ。下の節「[常識が壊れることもあるのか](#常識が壊れることもあるのか)」） | 替わる |

</div>

三つの向きを清算の語でまとめ、三つめに pjdhiro の見方を置き、その材料にニーチェの記述を当てたのは、このページの読みです。

<!--UML:op 清算する | 負債を返して終えるか、畳んで引き取らせるか、土台ごと替わる-->
<!--UML:genset 清算の向き | 返して終える・畳んで引き取らせる・土台ごと替わる-->

#### 今は、創造の五段階のどこにいるのか

pjdhiro は、一つの視点として、今を[創造の五段階](../cs/reader/five-stages.html)のように眺めています。五段階は、場・波・縁・渦・束の五つで、状況の言葉で言い換えると、安定・変化・衝突・統合・新たな安定です。pjdhiro は、今は、安定していた場から、AI という揺らぎと波が立ち、既存のものと衝突して縁を作っている最中なのだろう、と見ています。

<div class="tablefit ks-stack">

| 段 | 状況の言葉 | 今に当てると（pjdhiro の見方） |
|---|---|---|
| 場 | 安定 | 安定していた場 |
| 波 | 変化 | AI という揺らぎと波が立つ |
| 縁 | 衝突 | 既存のものと衝突して、縁を作っている最中（今） |
| 渦 | 統合 | 🚧 工事中 |
| 束 | 新たな安定 | 🚧 工事中 |

</div>

渦と束に何が来るのかは、pjdhiro にもまだ分かりません。分からないから探している、と pjdhiro は見ています。手がかりを求めている先は、ニーチェ（下の節「[常識が壊れることもあるのか](#常識が壊れることもあるのか)」）と、ガンディー（「[残っている問い](#保持論点)」）と、日本の武士の終わりです。pjdhiro は、産業革命のあと、人は、心が頭脳に負けたかのような時代を生きてきた、と見ています。今は、AI による揺り戻しのフェーズなのかもしれない、というのです。

<details><summary>詳しく — 武士の終わりは、当時どう書かれたのか</summary>

新渡戸稲造は、英語で書いた『武士道』の終わりの章「武士道の未来」で、武士道を、その日々がもう数えられているように見えるもの、と書いています。封建制を正式に廃した布告（新渡戸は 1870 年と書く）が、武士道の弔いの鐘の合図になりました。二年後に刀を差すことを禁じた布告が、古いものを送り出し、「詭弁家、経済家、計算家」の新しい時代を迎え入れた、というのです。この句は、新渡戸がバークの『フランス革命の省察』（1790）から引いたもので、バークは騎士道の時代が去ったことを、同じ句で書いていました。新渡戸は続けて、功利主義者と唯物論者の損得の哲学が、半分の魂しか持たない理屈屋に好まれている、とも書いています。

カーライルが 1829 年に、人は手だけでなく頭と心まで機械のようになった、と書いたこと（章「[社会が変わるたびに、同じ形の差は書かれてきたか](#cd-eras)」の表）と並べると、心が頭脳に負けたかのような時代、という pjdhiro の見方に重なって見えます。この重なりは、このページの読みです。

</details>

#### 何が清算されるのか

pjdhiro は、自分も、プロジェクトデザイン論も、心のセキュリティホール（心の弱いところ。参考：[脆弱性から、全体を知る](via-vulnerability.html)）も、積んできた知識も、みんな負債を抱えている、と見ています。清算の向こうにあるのは、コードの理解だけではないのかもしれません。pjdhiro は、次のものも、返されないまま積もった理解負債として、清算の向こうにある、と見ています。
<!--UML:assoc 脆弱性から全体を知る手法 | 心のセキュリティホールも負債を抱えている-->

- 節「[負債の形は、どこにでもあるのか](#cd-everywhere)」で挙げた、人と人とのあいだの貸し借り・社会に合わせるのと引き換えに残った固着・その文化で常識として取り繕われた誤解
- 時代ごとに積もった負債。たとえば、戦後の 80 年、植民地化の 160 年、工業化の 320 年、Google 検索が知識のデータベースであるかのように使われてきた 30 年

このページが、章「[社会が変わるたびに、同じ形の差は書かれてきたか](#cd-eras)」で、文字から AI までの、情報と知識と理解の歴史を追ったのは、その負債を探るためです。

清算の進み方について、pjdhiro は、次の順になるのではないか、と見ています。

1. まず、AI によって負債に気づかされることが、問題として語られる
2. そのあとで、AI を盾にして負債を返す実践が生まれる

このページの材料では、順は見えません。カニンガムは、負債のたとえと一緒に、書き直して返すことを書いていました。ブランクも、組織の負債を名指すと同時に、作り直して返すことを書いています。名指すことと返し方は、同じ文書に並んで出ています。
<!--UML:constraint 気づかされてから返す、という清算の順を、材料で示せたと読まない-->

#### 常識が壊れることもあるのか

pjdhiro は、その清算は、神は死んだ、のようなことが起きるかもしれないほど、常識を壊すかもしれない、と見ています。正解とされてきたあらゆるものが、覆されていくかもしれない、というのです。

神は死んだ、は、哲学者のフリードリヒ・ニーチェの言葉です。ニーチェは、その神への信と、負債の感じ（負い目）とを、自分で結びつけて書いています。信じられてきた土台が退いたとき、その上にあった負債の感じがどうなるかを書いた記述として、次に並べます。

<div class="tablefit ks-stack">

| 書 | ニーチェの記述 |
|---|---|
| 『悦ばしき知識』第 5 書 §343（神は死んだ、の語の出どころの一つ） | 神は死んだ、つまりキリスト教の神への信が信じるに値しなくなったことは、近ごろの出来事のうち最も大きなもの。出来事は大きすぎて、多くの人には知らせさえ届いていない。その信の上に多くのものが建てられ、寄りかかり、一体になっていたので、たとえばヨーロッパの道徳の全体が、いまから崩れなければならない。一方で、自由な精神は、その知らせに新しい夜明けに照らされるように感じ、海はふたたび開いている |
| 『道徳の系譜』第二論文 §20 | 神に対して負債がある、という感じ（Schuldgefühl）は、数千年のあいだ、神の観念が育つのと同じ割合で育ってきた。最大の神であるキリスト教の神の到来は、最大の負債の感じをもたらした。その神への信が衰えているなら、負い目の意識も大きく衰えている、と少なからぬ見込みで推せる。無神論が勝ちきれば、人は、自分の始まりに負債がある、という感じから解かれるかもしれない。無神論と、一種の第二の無垢は、互いに属し合う |
| 『道徳の系譜』第二論文 §21（§20 のすぐ後） | §20 は、負債と義務の語が良心の内へ押し戻される道徳化を、わざと脇に置いた粗い素描だった。実際の成り行きは、この見通しとひどく違う。負い目は内へ向き、負債が解けないことから、償いも解けないもの（永遠の罰）になる。救いの見込みは、悲観のうちに閉ざされる |

</div>

表の記述に、表に無いことを三つ添えます。

一つめは、§20 の一つ前の §19 です。ニーチェは §19 で、負い目の始まりを、祖先への借りとして描いています。昔の部族では、今の世代は、自分たちが在るのは祖先の犠牲と働きのおかげだと感じ、それを供え物や祭りや、しきたりへの従順で返さなければならない、と考えていた。部族が強くなるほど祖先への恐れと借りの感じは大きくなり、祖先はやがて神に姿を変えた、とニーチェは書きます。

二つめは、§20 の「第二の無垢」の語です。無垢をドイツ語で言う Unschuld は、Schuld（負い目・負債）が無い、という形の語です。

三つめは、§21 が §20 の見通しに足したことで、負い目の向きです。負い目は、貸し手である神に向いたままではいませんでした。自分の良心の内へ押し戻され、自分は罪深い、という感じに変わってきたからです。そうなると、貸し手への信が薄れても、負い目は消えません。負い目は、まず借りた本人に向かい、やがて人の始まり（アダムと原罪）や自然や、生きていること全体にまで向かう、とニーチェは書いています。

貸し手という土台が退くことは、負い目を解くことにも、負い目を内へ閉じ込めることにもなりうる。§20 と §21 を並べると、その二つが見えます。

これを理解負債の清算に当ててみると、次のように読めるかもしれません。この当てはめは、このページの読みです。

- 常識として取り繕われた誤解も、その上に多くのものが建っているなら、清算されたとき、上に建っていたものも一緒に崩れる
- 清算は、崩れることだけでなく、負い目から解かれること（§20 の第二の無垢・§343 の開いた海）でもありうる
- ただ、§21 のように負い目が内へ向くなら、常識が清算されたあとも、その常識に頼ってきたことへの負い目が、内へ向いて残るかもしれない。清算が、解くほうへ向くか、内へ閉じるほうへ向くかは、まだ分からない

<details><summary>出典</summary>

出典：Nietzsche『Zur Genealogie der Moral』第 2 版（1892）の第二論文 §20（Nietzsche『Zur Genealogie der Moral. Eine Streitschrift』第 2 版（Leipzig: C. G. Naumann, 1892。初版は 1887）の第二論文（[Internet Archive の写し](https://archive.org/details/zurgenealogieder00niet)〔ノースカロライナ大学図書館の本〕で本文を確認）。§4 の「jener moralische Hauptbegriff „Schuld" seine Herkunft aus dem sehr materiellen Begriff „Schulden" genommen hat」、§5 の「ein Wesen als ein „Untersich" verachten und misshandeln zu dürfen」。英訳は Samuel 訳『The Genealogy of Morals』（T. N. Foulis, 1913。[Project Gutenberg #52319](https://www.gutenberg.org/ebooks/52319)、本文はミラーの [gutenberg.pglaf.org](https://gutenberg.pglaf.org/5/2/3/1/52319/52319-0.txt) の写しで確認）で、訳者の注に「"schuld" means both debt and guilt」。Internet Archive の写しの pp.85–86 で本文を確認。「Das Schuldgefühl gegen die Gottheit hat mehrere Jahrtausende nicht aufgehört zu wachsen, und zwar immer fort im gleichen Verhältnisse, wie der Gottesbegriff und das Gottesgefühl auf Erden gewachsen und in die Höhe getragen worden ist」「Die Heraufkunft des christlichen Gottes, als des Maximal-Gottes, der bisher erreicht worden ist, hat deshalb auch das Maximum des Schuldgefühls auf Erden zur Erscheinung gebracht」「dass der vollkommne und endgültige Sieg des Atheismus, die Menschheit von diesem ganzen Gefühl, Schulden gegen ihren Anfang, ihre causa prima zu haben, lösen dürfte. Atheismus und eine Art zweiter Unschuld gehören zu einander」。Samuel の英訳は、同じ所の Jahrtausende を「several centuries」と訳している）。§19 は Samuel の英訳で本文を確認（「each living generation recognises a legal obligation towards the earlier generation, and particularly towards the earliest, which founded the family」「it is only thanks to sacrifices and efforts of their ancestors, that the race persists at all--and that this has to be paid back to them by sacrifices and services」「the ancestor becomes at last necessarily transfigured into a god」）。§21 は同じ写しの pp.86–87 で本文を確認（「Der Thatbestand weicht davon in einer furchtbaren Weise ab」「bis endlich mit der Unlösbarkeit der Schuld auch die Unlösbarkeit der Busse」。Samuel の英訳〔[Project Gutenberg #52319](https://www.gutenberg.org/ebooks/52319)〕では「The actual facts differ terribly from this theory」「the very hope of an eventual redemption has to put itself once for all into the prison of pessimism」「the thought of its inexpiability」）／Nietzsche『The Joyful Wisdom』（Thomas Common 訳、Oscar Levy 編の英訳全集第 10 巻、1910。[Project Gutenberg #52881](https://www.gutenberg.org/ebooks/52881)、本文はミラーの [gutenberg.pglaf.org](https://gutenberg.pglaf.org/5/2/8/8/52881/52881-0.txt) の写しで確認）の §343（第 5 書の頭。「The most important of more recent events—that "God is dead," that the belief in the Christian God has become unworthy of belief」「far too great, too remote, too much beyond most people's power of apprehension, for one to suppose that so much as the report of it could have reached them」「what must all collapse now that this belief had been undermined,—because so much was built upon it, so much rested on it, and had become one with it: for example, our entire European morality」）。神は死んだ、の語は §125 の狂人の段にも出る（「God is dead! God remains dead! And we have killed him!」）。§343 の後半も同じ写しで確認（「we philosophers and "free spirits" feel ourselves irradiated as by a new dawn」「perhaps never before did such an "open sea" exist」）。ドイツ語の原文は、第 5 書の入った新版『Die fröhliche Wissenschaft』（Leipzig: E. W. Fritzsch。年は Internet Archive の書誌で 1887。[Internet Archive の写し](https://archive.org/details/bub_gb_LNEuAAAAYAAJ)の OCR で読んだ）で照合した。§343 は pp.259–260（「was Alles, nachdem dieser Glaube untergraben ist, nunmehr einfallen muss, weil es auf ihm gebaut, an ihn gelehnt, in ihn hineingewachsen war: zum Beispiel unsre ganze europäische Moral」「vielleicht gab es noch niemals ein so „offnes Meer"」）、§125 は pp.153–154（「Gott ist todt! Gott bleibt todt! Und wir haben ihn getödtet!」）。英訳の「had become one with it」の原語は hineingewachsen〔中へ育ち込んでいた〕。カニンガム・ブランク・マートン・オスマニの書誌は、それぞれの章の出典。／新渡戸稲造『Bushido, the Soul of Japan』Author's Edition, Revised and Enlarged, 13th Edition, 1908（序は 1899 年。[Project Gutenberg の写し](https://www.gutenberg.org/ebooks/12096)で本文を確認。XVII「The Future of Bushido」の「whose days seem to be already numbered」「With us, the edict formally abolishing Feudalism in 1870 was the signal to toll the knell of Bushido.」「The edict, issued two years later, prohibiting the wearing of swords, rang out the old, … it rang in the new age of “sophisters, economists, and calculators.”」「The profit and loss philosophy of Utilitarians and Materialists finds favor among logic-choppers with half a soul.」）／バークの句は、Burke『Reflections on the Revolution in France』1790 の「That of sophisters, economists, and calculators has succeeded; and the glory of Europe is extinguished forever.」（『The Works of the Right Honourable Edmund Burke』Vol. 3 の [Project Gutenberg の写し](https://www.gutenberg.org/ebooks/15679)で本文を確認）。日本語は Claude の訳

</details>

</details>

<p class="reader-lead"><span class="reader-lead__label">この章の答え</span>清算には、返す・畳む・土台ごと替わる、の三つの形がありえます。このページの材料で言えるのは、AI が古い記録と今の説明を照らし合わせる助けになり、AI との対話で一人の思い込みが弱まった研究もある、という所までです。AI が誤りを引き継ぐこともありえます。常識の土台ごと替わるかもしれない、というのは pjdhiro の見方です。</p>

## 今回も、同じことが起きるのか

<!--OPEN-->

<a id="cd-coping"></a><a id="いま開いている差をどう扱えるのか"></a>前の章では、AI は、古い記録と今の説明を照らし合わせる助けになる、というところまでを見ました。差が見つかれば、今回は、過去と違う終わり方をするのでしょうか。ここまでの章で見えたことを、今に当てて見ます。

### 過去と同じになりそうなのは、どこか

「今に当てると」の欄は、このページの読みです。

<div class="tablefit cols-2 ks-stack">

| 過去に見えたこと | 今に当てると |
|---|---|
| 仕組みが分からないまま使われた（[第四章](#cd-past)） | AI も、大きなモデルの仕組みが分かりきらないまま使われている（[第四章](#cd-past)の機械学習の行）。AI が書いたものも、理解しないまま受け取られうる（[第一章](#cd-term)） |
| 害が出てからの規制や、期限、作り直しで扱われた例が多い（[第四章](#cd-past)） | 今回も、害が出てから止めることになるかもしれない |
| 払ったのは、やり方を決める場から遠い人が多い（[第五章](#cd-who-paid)） | 後任・利用者・社会が払うことになるかもしれない |
| 差が分かっても、それだけでは止まらなかった（[第六章](#cd-why-not-stop)） | 目先の得も、先へ進みたい心（[第七章](#cd-why)）も、無くなりそうにない |

</div>

理解が追いつかないまま、使われ続けるものもありそうです。全身麻酔は、見つかって 170 年を超えても、仕組みが一つの標的に絞られていません。損を生まなかった例としてこのページが挙げたのは、ローマのコンクリートだけです（どちらも[第四章](#cd-past)）。今回も損を生まずに済む、と前もって当てにはできません。

### 過去と違いうるのは、どこか

- **速さ。** AI が差を広げる速さも、差に対処する力も、これまでより大きくなりそうです。どちらが先に育つかは、まだ分かりません
- **見つけやすさ。** AI が書いたものの差は、見つけにくくなりました（[第一章](#cd-term)）。一方で、古い記録と今の説明を照らし合わせる手間が小さくなれば、積もった古い差は、見つかりやすくなるかもしれません（[第十一章](#cd-settle)）
- **まだ言えないこと。** AI の説明で、人が古い差を理解できたかは、まだ測られていません（[第十章](#cd-ai-evidence)）

### 見つかった差は、どうすれば改まるのか

長く残った誤解の四つの例では、誤りが分かる材料が出ることと、改まることは別でした。改まるときには、人の動きがありました（[第四章](#cd-inherited)）。

- 陸軍の脚気：陸軍大臣が、医務局を通さずに命じた
- 乳児のうつぶせ寝：研究が重なり、公の呼びかけが始まった
- 胃潰瘍：試験が積み重なり、専門家が合意する場があった
- ハンセン病の強制隔離：厚生省で担当だった大谷藤郎が、廃止に大きな役割を果たした

海軍の脚気のように、全部を理解する前に、比べて確かめて害を減らせた例もあります。何世代も前から積もった差も、見つける、比べて確かめる、決める立場の人がやり方や決まりを変える、という順で扱えるのかもしれません。この順は、このページの読みです。

### 見つかった差を、認められるのか

<a id="cd-admit"></a>差が見つかっても、それを認める人には、知られるおそれや恥が来るのかもしれません（[第八章](#cd-mind)）。陸軍の脚気では、食事が原因だと認めれば、軍の医務局の上の人たちは責めを負うことになった、と研究者は読んでいます（[第六章](#cd-know-not-enough)）。

人が動くには、誤りを認めても、力や自尊、自分らしさを失わずに済む、と感じられることも要るのかもしれません。組織の研究者シャインは、それらを失うのではないかという不安を下げるものとして、心理的安全を書きました（1995 年）。このつなぎ方は、このページの読みです。

参考：「[心理的安全性とは](psychological-safety.html)」の「[心理的安全の論は、不安と気まずさをどう書いてきたか](psychological-safety.html#心理的安全の論は不安と気まずさをどう書いてきたか)」

<details><summary>出典</summary>

出典：[Schein (1995)](https://hdl.handle.net/1721.1/2576) *Kurt Lewin's change theory in the field and in the classroom: Notes toward a model of managed learning*. MIT Sloan Working Paper 3821（学ぶ不安の中身と面目 p.4・心理的安全 pp.3–5）／[Schein (1995)](https://hdl.handle.net/1721.1/2581) *Organizational and managerial culture as a facilitator or inhibitor of organizational transformation*. MIT Sloan Working Paper 3831（心理的安全 pp.6–7）。どちらも本文で確認

</details>

### これから、何が起きるのか

差が開く場面と、差が埋まる場面が、同時に起きるのかもしれません。分からないまま使うなら、どこが自分の理解の外に積もっているかを、要るときに確かめ直せる力を残しておけるかが、問われるのかもしれません。

pjdhiro は、対処の行き着く所について、次のように見ています。

- おそらく現場で対処することになる。それはマネージャーの役割で、株主とのあいだでは経営者の役割にもなりそう
- 不確実なことへの対処は、現場に行って判断し、適応することをくり返しているだけの、簡単な過程なのかもしれない。先の差を全部見通してから動くのでなく、現場で確かめ直すことをくり返す
- ただ、損を顧客や社会が払う形が広がり、作る側も使う側も戻るに戻れなくなったときには、規制や不買のような外からの歯止めで止めなければならないのかもしれない

AI が理解負債を生むだけでなく、その解決にも使えるなら、その確かめ直しにも AI を使えることになりそうです。

<details><summary>詳しく — ここまでに出た対処は、どの負債の、どこまでに効くのか</summary>

<a id="cd-coping-map"></a>負債は悪い面だけではない、とここまで見てきました。これまでの章には、返し方や扱い方も書かれています。どれも、原典が特定の負債と場面について書いたものです。

- 技術的負債：すぐに書き直して返すことを条件に、少し負うと、開発が速まる。返さないと、ずれたコードに使う時間が利息になる。場面は、最初のコードを出荷するとき（カニンガム 1992。「[技術・経営・心・理解の負債を、負債の形につなぐ](debt-shapes.html#技術的負債では)」）
- マネジメントの負債・組織の負債：一つの職に二人を置く例では、一人に決める難しい決定で、まとめて払う（ホロウィッツ 2012）。組織を作り直して返す（ブランク 2015）。どちらも、新しい会社が大きくなる場面の話（「[技術・経営・心・理解の負債を、負債の形につなぐ](debt-shapes.html#マネジメント組織の負債では)」）
- 会社の負債：決まった日に返せなければ、貸した側が会社を引き取って終わる。場面は、有限責任の会社が満期のある約束で借りるとき（マートン 1974。「[技術・経営・心・理解の負債を、負債の形につなぐ](debt-shapes.html#収まらない所)」）
- 理解負債：手を入れる前に、理解する時間を払う（ゴーマン 2025）。理解が要る部分だけを AI に説明させて作り直す（オスマニ 2026 が紹介した、一つのチームのやり方）。場面は、どちらもコードを変えるとき。一方でナウア 1985 は、文書だけから理論を立て直すことは、厳密には不可能だと書いている（第十章の畳み「AI の説明は、理論を持つ人の代わりになるのか」）
- 心の成長に残る負債：切り離した面に触れ直して組み込み直す（ウィルバー 1984）、締め出した自分を受け入れる（ロジャーズ 1946）、安全を足場に少しずつ進む（マズロー 1956）、人生の午後を、午前の計画で生きることはできない、と書く（ユング）。場面は、一人の人の心と人生（章「[一人の人生にも、同じ形の差は残るのか](#cd-life)」）
- 情報と知識の差：昔の議論に書かれた手がかりは、章「[AI は、差を広げるのか、埋めるのか](#cd-ai-evidence)」の表に並べた（ソクラテス・エラスムス・サイモン）

ここからは、このページの読みです。上の対処は、どれも、その負債とその場面に向けて書かれています。知識の負債や、AI の時代の理解負債の全体にまで効くかは、まだ確かめていません。前の章「[AI は、何世代も積もった負債を清算するのか](#cd-settle)」の三つの向きに当てれば、技術・組織・理解負債の返し方は返して終える向きで、会社の負債の引き取りは畳む向きです。土台ごと替わる向きの対処は、ここには書かれていません。

</details>

<p class="reader-lead"><span class="reader-lead__label">この章の答え</span>同じことは、今回も起きるのかもしれません。使う速さが理解を追い越し、害が出てから止めたり、埋まらないまま使い続けたりする形です。違うのは、古い記録と今の説明を照らし合わせる手間が小さくなり、これまで見過ごされてきた差が見つかりやすくなることです。ただ、過去の例では、差が見つかっても、人が動いてやり方や決まりを変えるまで、そのまま続いていました。今回も、現場で確かめ直すことと、外からの歯止めが要りそうです。</p>

## やり方

<!--OPEN-->

- **清算する**：負債を返して終えるか、畳んで引き取らせるか、土台ごと替わる。

どの順で何をするかは、🚧 工事中です。

<!--PART:結び-->

## 負債は、何を見る一つの面なのか

<!--OPEN-->

<a id="cd-lens"></a>題の問いと、副題の問いへの、今の答えです。章ごとの今の答えは、冒頭の[地図](#cd-map)の表で一覧できます。

- 積もった理解負債は、AI で清算されるのか：清算は AI で起きるかもしれず、返して終えるだけでなく、常識の土台ごと替わることもありうる。ただ、このページが並べた過去の例では、理解が追いつくより、害が出てから止めた例が多かった（[第四章](#cd-past)）。AI がどちらに働くかも、使い方と道具の作りで分かれる（[第十章](#cd-ai-evidence)）。AI は差を見つける助けになるかもしれないが、やり方や決まりは、人が動いて変える、とこのページは読む（[第十二章](#cd-coping)）
- 人は、なぜ負債を負ってまで進んできたのか：先へ進みたいから負債を負い、負ったから恐れる、と pjdhiro は見ている

### 二つの負債を、同じ問いで並べる

世界の知識の負債と、心の成長に残る負債（第九章）に、同じ問いを当てます。最後の行は、まだ答えの無い問いです。

<div class="tablefit ks-stack">

| 問い | 世界の知識の負債 | 心の成長に残る負債 |
|---|---|---|
| 何が負債か | 使っているものと、それを理解している量との差（[第一部](#part-1)） | 暮らしが求めるものと、育ってきた心との差。身につけたやり方を組み直す手間（[第九章](#cd-part4)） |
| なぜ負うか | 先へ進みたいから負い、負ったから恐れる（pjdhiro。[第七章](#cd-why)） | 暮らしの求めに応えると、居場所や任される仕事が先に手に入るから |
| どう清算されるか | 返して終える・畳んで引き取らせるに加え、AI で常識の土台ごと替わることもありうる（[第十一章](#cd-settle)） | 触れ直して組み込み直す・少しずつ進む・別の計画へ移るなど、いくつもの返し方が原典にある。どれが合うかは人それぞれかもしれない |
| 二つは、どこで交わるか（🚧 まだ問い） | 心の段階とどうつながるかは、まだ確かめていない。キーガンは、知識を足せば応えられる課題と、違う仕方で知ることを求める課題を分けたが、AI による清算がどちらに当たるのかは、まだ言えない（[心の段階と理解負債は、どうつながるのか](#cd-bridge)）。延びていた満期が一度に来ると、取り繕いの露見や恥として心に届くのかもしれない（[清算は、心に何を起こすのか](#cd-mind)） | 人は、居場所や前進を守るために、理解を後回しにして借りることがある。理解負債は、心の負債の利払いとして負われるのかもしれない。ただ、払うたびに理解負債が積もる所は、ふつうの利払いと違う（このページの仮説。[心の段階と理解負債は、どうつながるのか](#cd-bridge)） |

</div>

二つを並べると、どちらも、先に受け取ったものと、あとに残る手間の差として見えます。
<!--UML:constraint 心の段階と理解負債のつながりを、確かめたことと読まない-->

### 負債は、群盲の一つの面

負債の形は、プログラムにも、経営にも、心にも、発達の段階にも、人生の時間にも見えました。pjdhiro は、同じ形が心理学にもあることを、本質的なのかもしれない、と見ています。

そう見るなら、負債は、このサイトが追ってきた主題を見る、群盲の一つの面になるのかもしれません。

- 何がプロジェクトを動かすのか（[Love駆動開発と呼びたいもの](love-driven-dev.html)）
- 心は何を守り、何に固着するのか（[心理的防衛機制とは](defense-mechanisms.html)）
- 同じ言葉が、段階でどう違って受け取られるのか（[自我の発達段階とは](developmental-stages.html)）
<!--UML:assoc 心理的防衛機制 | 心は何を守り、何に固着するのか-->
<!--UML:assoc 自我の発達段階 | 同じ言葉が、段階でどう違って受け取られるのか-->

負債という一つの語から、どこまで見えるのかは、まだ問いのままです。残った問いは、下の「残っている問い」に置きました。

<details class="acc" id="保持論点"><summary>残っている問い</summary>

#### 理解負債とは、そもそも負債とは

- 理解負債と呼ばれた差の、ほかの面は、どんな分野のどんな語の中に見つかるのか。
- 社会の変化の表にまだ無い時代（言葉の誕生）には、どんな理解負債が積もったのか。
- ガンディーが 1909 年に書いた鉄道と植民地化（人は手と足の届く範囲で動くように作られているのに、その限りを越えて動き、違う人々と出会って途方に暮れる）は、理解負債と同じ形と言えるのか。速さに人が追いつかない差は似ている。けれども、先に使って理解を後に回す先送りも、あとで分かる義務も、ガンディーの文には書かれていない。鉄道を使ったのは支配する側で、途方に暮れるのは支配される側でもある。
- 今を五段階で眺めたとき、渦と束には何が来るのか。心が頭脳に負けたかのような時代のあとに、AI は揺り戻しを起こすのか。
- 理解負債の損を、使う顧客や社会に移す形は、ただ乗りや悪いハックと、どこで分かれるのか。働く人のモラルや組織の決まりと、どう絡むのか。
- 理解負債は、返せるものなのか。返すとしたら、誰が、何で返すのか。返さずに抱えたまま、梃子として進むことは、どんなときに起き、どんなときに取り立てに変わるのか。
- 負債を恥として受け取る面は、どこから来るのか。

#### ほかの負債

- 技術的負債の名は、経営の負債との構造の類似から付けられたのか。
- イノベーションのジレンマの差は、どう返されてきたのか。
- キーガンの言う、生活のカリキュラムが求める心と育った心との差は、どんな対処で埋まってきたのか。先に受け取った社会への適応（ユングのペルソナほか）は、原典でどこまで照らせるのか。
- キーガンの言う心の移り変わりは、40 歳ごろに起きるとも言われる変化（人生の後半への移り・厄年など）と重なるのか。厄年と重なるのかは、まだ原典で照らせていない。外から与えられた役割と、内側から湧く自分とがぶつかって、新しい自分が生まれる、という見立て（pjdhiro）は、原典でどこまで照らせるのか。
- 人生のカリキュラムの一つの科目で先へ進み、ほかの科目の求めを後に回した差を、負債の語で名指した先人はいるのか。その差は、いつ、どんな形で返されてきたのか。
- 理解しないまま超えたものは、いつ、どんな形で表に出るのか。
- 知識の負債で見た、土台ごと替わる清算に当たるものは、心の成長にもあるのか。

#### なぜ負い、どう清算されるのか

- 負債の欲と恐れの両面は、発達の段階で、どう違って現れるのか。
- AI の説明は、理論を持つ人のそばで働くことの代わりになるのか。
- AI が差を広げる力と、差を埋める力は、どちらが速く育つのか。
- 土台ごと替わる清算は、ニーチェのほかに、どんな材料で示せるのか。
- 清算で満期が来たとき、負い目から解かれる向きと、恥や自責として内へ向く向きは、何で分かれるのか。
- 理解負債は、居場所や前進を守るための、心の負債の利払いとして負われるのか。
- 心の話は、知と信頼（AI への信頼・過去の知識への信頼など）を通して、結論にどうつながるのか。

</details>
