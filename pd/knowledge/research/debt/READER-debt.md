# 負債とは

<div class="reader-lead glow-card" id="db-gist"><span class="reader-lead__label">ざっくりいうと</span>
<p>負債と聞くと、いつか返す借金が先に浮かびます。けれども金融の目で見ると、同じ負債が、まだ無い先の価値を引き出して進むための梃子（レバレッジ）にも見えます。一つの語に、なぜ二つの顔があるのでしょうか。</p>
<p>負債を、貸し手と借り手の間の約束として見てみます。数の例と図で、その約束が、不確かな先の価値のどこに線を引くのかを確かめます。pjdhiro の見方に、Claude が原典を調べて答えています。</p>
<p>🚧 まだ叩き台のページです。題は仮のものです。語の来歴の多くと、五段階での見方は工事中です。照らし合わせの章に並べた面の多くは、まだ仮説です。</p>
</div>

<p class="reader-summary__title">概要</p>

<p class="reader-lead"><span class="reader-lead__label">問い</span>負債は、誰と誰の間の、どんな約束なのでしょうか。なぜ、返す負担にも、先へ進む梃子にも見えるのでしょうか。</p>

<div class="reader-lead"><span class="reader-lead__label">今の答え</span>
<p>負債は、貸し手と借り手の間の約束です。借り手が先に受け取り、決まった額をあとで渡します。会計の目では、借り手がいつか返す額に見えます。金融の目では、不確かな先の価値を、貸し手と株主とで分け合う約束に見えます。貸し手は上限のある確かな側を、株主は床のある不確かな側を取ります。</p>
<p>同じ約束でも、どちらの側から見るかで、返す負担にも梃子にも見えるのではないか、とこのページは読みます。貸し手がお金を渡すのは、返ってくると信じるからです。借り手が梃子にしているのは、その信頼なのかもしれません。貸し手と借り手が同じ人なら、今の自分は、未来の自分への信頼を梃子にしていることになります。</p>
</div>

<details><summary>要点 — 語の定義・よくある誤解・このページの視点・効く条件</summary>

<div class="tablefit cols-2">

| このページの語の定義 | 負債は、貸し手と借り手の間で、借り手が先に受け取り、決まった額をあとで渡すと約束したものです。先の価値が不確かなとき、負債は、その幅のどこで切って、誰に何を渡すかの線になります |
|---|---|
| よくある誤解 | 負債は、ないほうがよい悪いものだ。負債は、借りた人の側だけにある。技術的負債や理解負債は、会計の負債と同じ契約だ |
| このページの視点 | 負債を、借り手の側からだけでなく、貸し手と借り手の間の一つの関係として見ます。その関係を、いくつもの向きから見た面を並べます |
| 効く条件 | 「負債」の語が出たときに、返す面だけでなく、梃子の面と、誰が何を負っているかを確かめる足場になります |

</div>

</details>

## 負債は、これまでどう言われてきたか

<!--CP:sayings-->
<!--OPEN-->

<a id="db-sayings"></a>負債の言われ方は、見る目によって違います。ここでは、会計の目と金融の目と、負債の語を借りたソフトウェアの言い方を並べます。

会計の貸借対照表は、左に資産（お金を何に使ったか）を、右に負債と純資産（お金をどこから集めたか）を並べます。**会計の目では、負債は、右に積まれた、いつか返す額に見えます。**

金融（ファイナンス）の目では、同じ負債を、会社の先の価値の上に置いて見ます。経済学者のロバート・マートンは、1974 年の論文で、会社の負債を、決まった日に決まった額を返し、返せなければ貸した側が会社を引き取る約束として扱い、株主の取り分がコールオプション（決まった値段で買う権利）と同じ式になることを示しました。のちにマートンも加わった論文は、会社の負債を、危うさの無い負債から、会社の資産のプットオプション（決まった値段で売る権利）を引いたものとして書いています。**借りた側から見れば、返す義務と一緒に、駄目なら会社を渡して終われる権利も持っています。**

ソフトウェアの側では、負債の語がたとえとして借りられてきました。プログラマのウォード・カニンガムは、1992 年の報告で、最初のコードを出荷することは、借金をするようなものだ、と書きました。理解負債も、この流れの上にある名です（参考：[理解負債とは](comprehension-debt-term.html)）。

<details><summary>出典</summary>

出典：[Merton (1974)](https://doi.org/10.1111/j.1540-6261.1974.tb03058.x)「On the Pricing of Corporate Debt: The Risk Structure of Interest Rates」*The Journal of Finance* 29(2), pp.449–470（出版社の版の PDF の [Wayback の記録](https://web.archive.org/web/20230818151015/https://onlinelibrary.wiley.com/doi/pdfdirect/10.1111/j.1540-6261.1974.tb03058.x)〔2023-08-18〕で本文を確認。約束は pp.452–453 の「the firm promises to pay a total of B dollars to the bondholders on the specified calendar date T」「in the event this payment is not met, the bondholders immediately take over the company」、コールと同じ式は p.454 の「This isomorphic price relationship between levered equity of the firm and a call option」）／Gray, Merton & Bodie (2006)「A New Framework for Analyzing and Managing Macrofinancial Risks of an Economy」NBER Working Paper 12637（[NBER の PDF](https://www.nber.org/papers/w12637.pdf)。会社の負債は p.12 の「The debt of the corporate sector can be described as default-free debt combined with a short of a put option on corporate assets」、会社の貸借対照表は p.5 の Figure 1 の「Debt (default-free value minus put option)」「Equity (call option on corporate assets)」）／Cunningham (1992)「[The WyCash Portfolio Management System](http://c2.com/doc/oopsla92.html)」OOPSLA '92 Experience Report（著者のサイトの全文で確認。「Shipping first time code is like going into debt.」。DOI は [10.1145/157709.157715](https://doi.org/10.1145/157709.157715)）。日本語は Claude の訳

</details>

## 負債という語は、どこから来たか

<!--CP:origin-->
<!--OPEN-->

<a id="db-origin"></a>🚧 工事中です。負債・借方・貸方の語の来歴は、まだ原典で調べていません。

貸し借りの語のうち、英語の credit（信用・貸し）の来歴は、辞書で確かめられます。credit は、ラテン語の crēdere から来ています。1879 年のラテン語の辞書は、crēdere を、もとは貸すことを言う商いの語で、そこから、任せること、頼ること、信じることへ広がった、と書いています。**貸すことと信じることが、一つの動詞に並んでいます。**

ただし、語がつながっていることは、貸すことと信じることが同じ形だという証にはなりません。人を信じても、返してもらう約束や期日は生まれないからです。

<details><summary>出典</summary>

出典：Skeat『An Etymological Dictionary of the English Language』第 3 版（Clarendon Press, 1898）の CREED の項（[Internet Archive の写し](https://archive.org/details/etymologicaldict00skea_1)。「Lat. credere, to believe」「credit (from Lat. pp. creditus)」）／Lewis & Short『A Latin Dictionary』（1879）の crēdo の項（[Perseus の版](https://www.perseus.tufts.edu/hopper/text?doc=Perseus:text:1999.04.0059:entry=credo)。「Orig. belonging to the lang. of business, to give as a loan, to loan, lend」「to trust to or confide in a person or thing」「crēdĭtum, i, n., a loan」）。日本語は Claude の訳

</details>

## なぜ、負債という語が切り出されたのか

<!--CP:why-cut-out-->
<!--OPEN-->

<a id="db-why"></a>このサイトが負債の語に出会ったのは、返す面が先に浮かぶ理解負債の語からでした。

けれども pjdhiro は、負債は、会計ではいつか返す借金という負の像で見られがちだが、金融では梃子でもある、と見ています。**負債という語が出る所は、価値の源泉でもあるのかもしれません。**

人はなぜ、負債を負ってまで進むのでしょうか。この問いを追うには、理解負債の手前にある負債そのものを、一つの概念として置いておく必要がありました。

## 負債の陰に隠れる細かな事柄

<!--CP:shadow-details-->
<!--OPEN-->

<a id="db-shadow"></a>負債という一つの語の下には、細かな分かれ目がいくつもあります。**どの分かれ目も、誰が先に得て、誰があとで損を受けるのかを変えます。**

<div class="tablefit cols-2">

| 分かれ目 | 何が変わるか |
|---|---|
| 誰が借りるか | 会社が借りれば、株主の損は出したお金で止まる。株を買う本人が借りれば（証拠金）、持ち金より多くを危うさにさらす |
| 誰から借りるか | 未来の自分やチームから時間を借りれば、損は自分たちに戻る。頼ってくれる人から信用を借りれば、損は頼ってくれた人たちに移る（理解負債での形は、読み物の「[誰から借りているのか](comprehension-debt.html#cd-put)」） |
| 貸す人と借りる人が同じか | 同じ人なら、得も損も同じ人に戻る |
| 損の一部を誰に受け持たせるか | 同じ形が、良い響きの名でも、悪い響きの名でも呼ばれる（下の表） |
| いつ決着が来るか | 満期までは返すことを後に回して進み、払うか渡すかは満期の一点で決まる |

</div>

<a id="db-names"></a>損の一部を別の人に受け持たせる形は、いくつもの名で呼ばれます。

<div class="tablefit ks-stack">

| 呼び方 | 響き | 損の一部を受け持つ人 |
|---|---|---|
| 有限責任 | 良い | 会社に貸した人。株主の損は、出したお金で止まる |
| ビジネスモデル | 良い | 仕組みによる。顧客・取引先・社会が受け持つこともある |
| 外部性（経済学の語） | どちらでもない | 取引の外にいる人 |
| フリーライド（ただ乗り） | 悪い | 費用を払っている周りの人 |
| 公害 | 悪い | 近くに暮らす人や社会 |
| 個人情報の漏洩 | 悪い | 情報を預けた顧客 |

</div>

名前が違っても、損の一部を別の人に受け持たせ、うまくいったときの得を借りた側が手にする、という形は同じです。**どの名で呼ぶかに、善し悪しの見方が入りやすいのかもしれません。** pjdhiro は、損を顧客や社会にこっそり担わせることで、利益を生み出すことができる、と見ています。この形に、善し悪しの判断はしません。

<details><summary>寄り道 — 株を買う人が借りる場合と、会社が借りる場合</summary>

<a id="db-margin"></a>医師のジョージ・ビアードは、1881 年の本で、負債の形にも触れています。手元のお金を担保に、借りたお金も使って株を買うこと（証拠金で買うこと）は、ふつうの賭け事より神経に悪い、とビアードは書きました。理由は二つあります。ふつうの賭け手が賭けるのはたいてい持ち金の全部だが、証拠金で買う人は持ち金よりずっと多くを危うさにさらすこと。そして、株を買う人は、お金だけでなく、商い・社会・宗教の場での立場まで危うさにさらすことです。

会社の負債と比べると、どちらも借り入れを使いますが、借りる人が違います。ビアードの証拠金では株を買う本人が、マートンの約束では会社が借ります。会社が借りるなら、株主は、株に払ったお金を失うことはあっても、満期に足りない分まで追加で払うわけではありません。負債の重さは、借り入れの有る無しより、誰が借り、足りない分を誰が負うかで変わるようです。この比べは、このページの読みです。

</details>

<details><summary>出典</summary>

出典：Beard『American Nervousness: Its Causes and Consequences』Putnam, 1881（[Internet Archive の写し](https://archive.org/details/cu31924031269248)〔コーネル大学図書館〕で本文を確認。証拠金の二つの理由は p.117 の「the gambler risks usually all that he has; while the stock buyer risks very much more than he has」「Secondly. The stock buyer usually has a certain commercial, social, and religious position, which is thrown into the risk」）。マートンの書誌は、章「負債は、これまでどう言われてきたか」の出典にあります（株主が足りない分を払い込まずに済むことは p.453 の「otherwise the equity holders would have to pay in additional money」）。日本語は Claude の訳

</details>

## 負債を、一旦どう定義するか

<!--CP:definition-->
<!--OPEN-->

<a id="db-dictionary"></a>辞書と会計の決まりでは、負債は次のように書かれています。

<div class="tablefit cols-2">

| どこの定義か | 負債の定義 |
|---|---|
| 国語辞典（デジタル大辞泉） | 他から金銭や物品を借りて、返済の義務を負うこと。また、その借りたもの。借金。債務。 |
| 国語辞典（精選版 日本国語大辞典） | 他から金銭や物を借り、返済の義務を負うこと。また、その借りたもの。おいめ。かり。借財。借銭。借金。負財。 |
| 会計（企業会計基準委員会「財務会計の概念フレームワーク」） | 過去の取引または事象の結果として、報告主体が支配している経済的資源を放棄もしくは引き渡す義務、またはその同等物をいう |

</div>

<details><summary>出典</summary>

出典：小学館『デジタル大辞泉』「負債」の 1 と、『精選版 日本国語大辞典』「負債」（どちらも[コトバンクの「負債」](https://kotobank.jp/word/%E8%B2%A0%E5%82%B5-179159)で本文を確認、2026-12-08）／企業会計基準委員会 (2006)『[討議資料「財務会計の概念フレームワーク」](https://www.asb-j.jp/jp/wp-content/uploads/sites/4/begriff_20061228.pdf)』第3章 財務諸表の構成要素、第5項（p.15。本文で確認）

</details>

<div class="reader-lead" id="db-definition"><span class="reader-lead__label">一旦の定義</span>
<p>負債は、貸し手と借り手の間で、借り手が先に受け取り、決まった額をあとで渡すと約束したものです。先の価値が不確かなとき、負債は、その幅のどこで切って、誰に何を渡すかの線になります。</p>
</div>

<a id="db-example"></a>数の例で見ます。ある会社の先の価値が 50 から 150 のどこかになり、会社は 100 を借りて、満期に 100 を返す約束をしているとします。

<div class="tablefit cols-3">

| 先の価値 | 貸し手が受け取るもの | 株主が受け取るもの |
|---|---|---|
| 150 のとき | 100（約束の額） | 50（残り） |
| 100 のとき | 100 | 0 |
| 80 のとき | 80（会社を引き取る） | 0（それ以上は払わない） |

</div>

貸し手の取り分は 100 を上限に止まり、株主の取り分は 0 を床に止まって、上は先の価値が大きいほど伸びます。**50 から 150 の幅に、100 のところで一本の線を引き、線の下を貸し手に、線の上を株主に渡している、と見られます。**

<!--FIGURE:debt-line-across-uncertainty-->

## 照らし合わせると、何に見えるか

<!--CP:facets-->
<!--OPEN-->

<a id="db-facets"></a>この一本の線は、いくつもの「間」に引かれているように見えます。**はじめの会計の目と金融の目は、原典で確かめられる見方です。二つめから先は、形の似かたから読んだ仮説で、原典で照らしていない読みも含みます。**

### <span class="toc-sec"></span>会計の目と、金融の目の間

<a id="db-two-eyes"></a>pjdhiro は、会計と金融の負債を、二つの見方の対比として読むと分かりやすい、と見ています。

会計の目は、貸し倒れの側から不確かさに備える、保守的な見方です。金融の目は、損を受け持つ人を分けて会社の価値を引き出す、社会の創造的なしくみとしての見方です。**二つの目は、どちらかが正しいのではなく、同じ約束の別の面を見ている、と読めます。**

<figure class="glow-card reader-figure" data-cd-debt-3d><div style="display:flex;flex-wrap:wrap;gap:1rem;justify-content:center;align-items:flex-start"><svg viewBox="0 0 250 270" xmlns="http://www.w3.org/2000/svg" role="img" style="flex:1 1 13rem;max-width:17rem" aria-label="会計の貸借対照表。左の列は資産 V で、V＝B＋E。何に投資したか（投資先）を書く。右の列は、上が負債 B（返す約束）、下が純資産 E（株主が出したお金）で、どこから集めたかを書く。右から調達の矢印が入り、左へ投資の矢印が出る。"><defs><marker id="cd-acc-arrow" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M2 1L8 5L2 9" fill="none" stroke="var(--mid)" stroke-width="1.6"/></marker></defs><g font-size="11" fill="var(--ink)"><text x="125" y="14" text-anchor="middle" font-weight="bold">会計：集めて投資したことの記録</text><text x="60" y="34" text-anchor="middle" fill="var(--mid)">左：投資先</text><text x="140" y="34" text-anchor="middle" fill="var(--mid)">右：集め方</text><rect x="20" y="42" width="80" height="180" fill="none" stroke="var(--ink)" stroke-width="1.2"/><rect x="100" y="42" width="80" height="120" fill="var(--navy)" fill-opacity="0.18" stroke="var(--navy)" stroke-width="1.2"/><rect x="100" y="162" width="80" height="60" fill="var(--coral)" fill-opacity="0.25" stroke="var(--coral)" stroke-width="1.2"/><text x="60" y="80" text-anchor="middle">V＝資産</text><text x="60" y="95" text-anchor="middle">＝B＋E</text><text x="140" y="80" text-anchor="middle">B＝負債</text><text x="140" y="96" text-anchor="middle" fill="var(--mid)">返す約束</text><text x="140" y="110" text-anchor="middle" fill="var(--mid)">（元利）</text><text x="140" y="186" text-anchor="middle">E＝純資産</text><text x="140" y="202" text-anchor="middle" fill="var(--mid)">株主が出した</text><text x="140" y="215" text-anchor="middle" fill="var(--mid)">お金</text><line x1="240" y1="132" x2="186" y2="132" stroke="var(--mid)" stroke-width="1.4" marker-end="url(#cd-acc-arrow)"/><text x="214" y="124" text-anchor="middle" fill="var(--mid)">調達</text><line x1="96" y1="150" x2="30" y2="150" stroke="var(--mid)" stroke-width="1.4" marker-end="url(#cd-acc-arrow)"/><text x="62" y="142" text-anchor="middle" fill="var(--mid)">投資</text><text x="125" y="244" text-anchor="middle">負債は、右に積まれた、</text><text x="125" y="259" text-anchor="middle">いつか返す額に見える</text></g></svg><svg viewBox="0 0 360 420" xmlns="http://www.w3.org/2000/svg" role="img" style="flex:2 1 20rem;max-width:26rem" aria-label="ファイナンスの見方の図。横軸は満期の会社の価値 V＝資産＝B＋E。上に、横軸に沿って、0 から B までが負債 B（元利合計）、B から B＋E までが純資産 E の帯がある。その下の帯は、借りたときの資産 V＝B＋E で、満期の V はそこから減ることも増えることもある。V＝B の所に縦の点線。下に二つの損益の線。上の線は株主で、コールオプションの買いの形：V が B より小さいところでは、出したお金 E を失った高さで平らになり、それより下がらない（有限責任）。V が B を超えると、超えた分だけ上がり、上は開いている。下の線は債権者で、プットオプションの売りの形：V が B より小さいところでは、届かない分だけ損をし、V が 0 なら B を全部失う。V が B を超えると、利息などの限られた利益で平らになる。"><defs><marker id="cd-fin-arrow" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M2 1L8 5L2 9" fill="none" stroke="var(--mid)" stroke-width="1.6"/></marker><marker id="cd-fin-arrow-co" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M2 1L8 5L2 9" fill="none" stroke="var(--coral)" stroke-width="1.6"/></marker><marker id="cd-fin-arrow-nv" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M2 1L8 5L2 9" fill="none" stroke="var(--navy)" stroke-width="1.6"/></marker></defs><g font-size="11" fill="var(--ink)"><text x="190" y="14" text-anchor="middle" font-weight="bold">ファイナンス：貸借対照表を、満期の V の上に置く</text><rect x="60" y="26" width="110" height="30" fill="var(--navy)" fill-opacity="0.18" stroke="var(--navy)" stroke-width="1.2"/><rect x="170" y="26" width="44" height="30" fill="var(--coral)" fill-opacity="0.25" stroke="var(--coral)" stroke-width="1.2"/><text x="115" y="45" text-anchor="middle">B＝負債（元利合計）</text><text x="192" y="38" text-anchor="middle">E＝</text><text x="192" y="51" text-anchor="middle">純資産</text><rect x="60" y="56" width="154" height="26" fill="none" stroke="var(--ink)" stroke-width="1.2"/><text x="137" y="73" text-anchor="middle">借りたときの資産 V＝B＋E</text><rect x="214" y="56" width="108" height="26" fill="none" stroke="var(--mid)" stroke-width="1" stroke-dasharray="4 3"/><text x="268" y="73" text-anchor="middle" fill="var(--mid)">増えれば →</text><text x="190" y="98" text-anchor="middle" fill="var(--mid)">満期の V は、減ることも、増えることもある</text><line x1="170" y1="104" x2="170" y2="236" stroke="var(--mid)" stroke-width="1" stroke-dasharray="4 3"/><line x1="170" y1="272" x2="170" y2="382" stroke="var(--mid)" stroke-width="1" stroke-dasharray="4 3"/><rect x="170" y="106" width="132" height="96" fill="var(--coral)" fill-opacity="0.12" stroke="var(--coral)" stroke-width="0.8" stroke-dasharray="4 3"/><line x1="60" y1="170" x2="312" y2="170" stroke="var(--mid)" stroke-width="0.8" stroke-dasharray="2 3"/><text x="54" y="174" text-anchor="end" fill="var(--mid)">0</text><polyline points="60,202 170,202 302,106" fill="none" stroke="var(--coral)" stroke-width="2.6" marker-end="url(#cd-fin-arrow-co)"/><text x="64" y="120" fill="var(--coral)">株主</text><text x="64" y="134" fill="var(--coral)">＝コールの買い</text><text x="236" y="120" text-anchor="middle">利益：上は開く</text><text x="176" y="218">損失：最大で E（出したお金）</text><text x="176" y="232">有限責任</text><text x="115" y="248" text-anchor="middle">V＜B</text><text x="236" y="248" text-anchor="middle">B＜V</text><text x="170" y="266" text-anchor="middle" fill="var(--mid)">満期には、先に B を払い、残りが E</text><rect x="60" y="292" width="110" height="80" fill="var(--navy)" fill-opacity="0.12" stroke="var(--navy)" stroke-width="0.8" stroke-dasharray="4 3"/><line x1="60" y1="292" x2="312" y2="292" stroke="var(--mid)" stroke-width="0.8" stroke-dasharray="2 3"/><text x="54" y="296" text-anchor="end" fill="var(--mid)">0</text><polyline points="60,372 170,292 302,292" fill="none" stroke="var(--navy)" stroke-width="2.6" marker-end="url(#cd-fin-arrow-nv)"/><text x="176" y="284" fill="var(--navy)">債権者＝プットの売り</text><text x="176" y="310">利益：利息などで限られる</text><text x="62" y="388">損失：最大で B（回収できない）</text><line x1="26" y1="372" x2="26" y2="110" stroke="var(--mid)" stroke-width="1.2" marker-end="url(#cd-fin-arrow)"/><text x="14" y="236" text-anchor="middle">損</text><text x="14" y="250" text-anchor="middle">益</text><line x1="60" y1="410" x2="322" y2="410" stroke="var(--mid)" stroke-width="1.2" marker-end="url(#cd-fin-arrow)"/><text x="181" y="404" text-anchor="middle">V＝満期の会社の価値＝資産＝B＋E</text></g></svg></div><figcaption>会計の貸借対照表と、同じ B と E を満期の会社の価値 V の上に置き、株主と債権者の損益を描いたもの。大きさは、形を見せるための仮のもの</figcaption></figure>

図は、返す面が先に浮かぶ負債のイメージを、いったんリセットするために置きます。良い面と悪い面、つまり、うまくいったときに誰が得て、足りなかったときに誰が損を受けるかを、一度に見られます。

ファイナンスの図の上の線は株主の損益で、上に開いた所が梃子の面、損が出したお金 E で止まる所が床です。下の線は貸した人（債権者）の損益で、利益は利息までに限られ、足りない分の損を受けます。**会計の目は下の線に、金融の目は二本の線を組み合わせた全体に重なる、とこのページは読みます。**

<details><summary>詳しく — 図を上から順に読む</summary>

ファイナンスの見方では、会計の貸借対照表の B と E を、満期の資産 V の横軸の上に置きます。満期には、先に債権者へ B を払い、残りが株主の取り分になります。そこで、株主と債権者の損益を、同じ横軸の上に描けます。

いちばん上の帯は、貸借対照表の右側（負債 B と純資産 E）を横に倒して、満期の会社の価値 V の横軸に並べたものです。借りたときの資産は B＋E ですが、満期の V は、事業がうまくいけば増え、うまくいかなければ減ります。

縦の点線は、V が B と等しい所です。払う順番が決まっているので、V が点線のどちら側にあるかで、二人の損益の形が変わります。

上の線は、株主の損益です。株主の取り分から、はじめに出したお金 E を引いた額を描いています。V が B を下回れば、取り分はゼロで、損は E で止まり、それより下がりません（有限責任）。V が B を超えれば、超えた分だけ上がり、V が B＋E を超えた所から利益になります。ファイナンスでは、この形をコールオプションの買いと呼びます。

下の線は、債権者の損益です。V が B を超えても、受け取るのは B（元本と利息）までで、利益は利息の分に限られます。V が B を下回れば、届かない分を失い、V がゼロなら、B を全く回収できません。この形は、プットオプションの売りと呼ばれます。

定義の章の数の例に、株主がはじめに出したお金 E を 40 として足すと、次のようになります。満期の資産が 150 なら、債権者に 100、株主に 50 で、株主は 40 出して 50 戻るので、10 の利益です。100 なら、債権者に 100、株主に 0 で、株主は 40 の損です。80 なら、債権者に 80、株主に 0 で、20 が足りません。足りない 20 は債権者の損になり、株主は追加で払いません。

</details>

<details><summary>詳しく — 原典の式との照らし合わせ</summary>

マートンは、満期の株主の取り分 Max[0, V − B]（V は満期の会社の価値）が、コールオプション（決まった値段で買う権利）と同じ式になると示しました。同じ取り分は、V − B と Max[0, B − V] を足したものです。V − B は、会社を持ち、B を返す義務を負った形で、Max[0, B − V] は、プットオプション（決まった値段で売る権利）の買いの取り分と同じです。のちにマートンも加わった論文は、負債を、危うさの無い負債からプットを引いたものと書き、貸した側を、このプットを売った側として書いています。借りた側をプットの買いと読むのは、この式からの算数で、このページの読みです。

駄目なら会社を渡して終われる出口も、ただではありません。マートンは、借りた会社の株主の取り分は会社全体と少なくとも同じだけ危うい、と書き、貸した側が取る上乗せの利息を、危うさへの上乗せと呼んでいます。このページは、この上乗せを、床の値段、つまり出口の値段と読みます。

</details>

### <span class="toc-sec"></span>確かさと、不確かさの間

<a id="db-certainty"></a>数の例では、貸し手は、上限のある確かな側を取り、株主は、上限のない不確かな側を取っています。**負債は、不確かさをどこで切って、誰に渡すかの線と見られます。** ただし、貸し手の確かさも完全ではありません。先の価値が 100 を割れば、貸し手も 80 しか受け取れません。

### <span class="toc-sec"></span>恐れと、欲の間

<a id="db-fear-greed"></a>pjdhiro は、負債は危うさを高めるので、恐れの原因であり、欲の現れでもある、と見ています。

そう見ると、**負債は、恐れと欲を、貸し手と株主に分けて持たせるしくみ**と読めます。株主が上を取りにいけるのは、下に 0 の床があるからです。

一人の人の中にも、貸し手のような部分（確かさを求める）と、株主のような部分（上を取りにいく）が、一緒にいるのかもしれません。心の中に、貸借対照表のようなものがある、という読みです。

### <span class="toc-sec"></span>今と、先の間

<a id="db-now-later"></a>負債は、まだ無い先の価値を、今のお金に替えて使うことです。**先へ進めることと、負担が見えることの間には、時間の差があります。**

<figure class="glow-card reader-figure"><svg viewBox="0 0 360 262" xmlns="http://www.w3.org/2000/svg" role="img" style="max-width:26rem;margin:0 auto" aria-label="横軸に時間、縦軸に会社の価値 V を取った図。約束の額 B の高さに横の点線がある。今から満期 T までは色の付いた帯で、返すことを後に回し、梃子を効かせて進むあいだ。このあいだ、会社の価値はじわじわ上がり下がりする。満期 T に縦の線があり、決着が一気に来る。二つの道筋が同じ所から出て、一つは満期に B を上回って終わり、返して残りを受け取る。もう一つは B を下回って終わり、会社を全部渡す。"><defs><marker id="cd-time-arrow" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M2 1L8 5L2 9" fill="none" stroke="var(--mid)" stroke-width="1.6"/></marker></defs><rect x="40" y="30" width="190" height="180" fill="var(--navy)" fill-opacity="0.08"/><g fill="none" stroke="var(--mid)" stroke-width="1"><line x1="40" y1="210" x2="350" y2="210" marker-end="url(#cd-time-arrow)"/><line x1="40" y1="210" x2="40" y2="22" marker-end="url(#cd-time-arrow)"/></g><line x1="40" y1="130" x2="236" y2="130" stroke="var(--mid)" stroke-width="1" stroke-dasharray="4 3"/><line x1="230" y1="30" x2="230" y2="210" stroke="var(--ink)" stroke-width="2"/><polyline points="40,112 60,104 78,116 96,96 114,104 132,86 150,98 168,80 186,90 204,72 218,78 230,66" fill="none" stroke="var(--coral)" stroke-width="2.4"/><polyline points="40,112 58,122 76,110 94,128 112,120 130,142 148,134 166,156 184,148 202,170 216,164 230,182" fill="none" stroke="var(--navy)" stroke-width="2.4"/><circle cx="230" cy="66" r="4" fill="var(--coral)"/><circle cx="230" cy="182" r="4" fill="var(--navy)"/><g font-size="12" fill="var(--mid)"><text x="44" y="20">会社の価値 V</text><text x="34" y="134" text-anchor="end">B</text><text x="348" y="226" text-anchor="end">時間</text><text x="40" y="226" text-anchor="middle">今</text><text x="230" y="226" text-anchor="middle">満期 T</text></g><g font-size="12" fill="var(--ink)"><text x="135" y="46" text-anchor="middle">返すことを後に回し、</text><text x="135" y="60" text-anchor="middle">梃子を効かせて進むあいだ</text><text x="135" y="200" text-anchor="middle" fill="var(--mid)">会社の価値はじわじわ動く</text><text x="238" y="46">決着が一気に来る</text><text x="240" y="70" fill="var(--coral)">上回れば、返して</text><text x="240" y="84" fill="var(--coral)">残りを受け取る</text><text x="240" y="178" fill="var(--navy)">下回れば、</text><text x="240" y="192" fill="var(--navy)">会社を全部渡す</text></g><g font-size="11.5" fill="var(--mid)"><text x="16" y="250">道筋は、形を見せるための仮のもの</text></g></svg><figcaption>満期までは返さずに進み、払うか渡すかは満期の一点で決まる</figcaption></figure>

満期までは、返すことを後に回して進むあいだで、会社の価値はじわじわ動きます。決着は、満期の一点で一気に来ます。技術的負債や理解負債に、決まった返す日があるわけではありません。ここで借りたいのは、先へ進めることと、負担が見えることのあいだに、時間の差がありうる、というところです。

### <span class="toc-sec"></span>自分が負うものと、他者が負うものの間

<a id="db-self-other"></a>数の例で、先の価値が 80 のとき、足りない 20 は貸し手が負います。株主は、出したお金を失うことはあっても、足りない分まで払いません。**負債の線は、どこまでを自分が負い、どこからを他者が負うかの線でもあります。**

この線は、心理学でいう自他の境界（参考：[自他境界とは](self-other-boundary.html)）と、形が似ているのかもしれません。

### <span class="toc-sec"></span>二つでない、二つ

<a id="db-nondual"></a>一つの貸し借りは、借りた人の帳簿では負債として、貸した人の帳簿では資産（債権）として、同時に書かれます。複式簿記は、一つの取引を借方と貸方の両方に書いて釣り合わせる、と説明されます。**「貸借」という語は、分かれていない一つの関係の、二つの名前なのかもしれません**（参考：[不二（非二元）とは](nondual.html)）。

そう見ると、ここまでの「間」は、一つの関係を違う向きから見た面として並べられます。確かさと不確かさ、恐れと欲、今と先、自分と他者は、どれも、貸し手の側と借り手の側に分かれて現れる、一つの約束の二つの面と読めます。

### <span class="toc-sec"></span>貸し手の信頼と、借り手の梃子の間

<a id="db-trust"></a>レバレッジ（梃子）は、借りたお金を自己資金に重ねて、元手より大きく動くことです。貸し手がお金を渡すのは、返ってくると信じるからです。**そう見ると、借り手が梃子にしているのは、お金の形をとった貸し手の信頼です。** 貸し手の信頼と借り手の梃子は、同じ一つのものを両側から見た姿で、二つでない二つと合う読みです。

お金でなくても、同じ形が見えます。信じて任せてくれる人も、貸し手に見立てられます（参考：[信頼と似た感じは、なぜ見分けにくいのか](love-driven-dev.html#ldd-discern)）。

梃子は、両方向に効きます。借り手に床があれば、崩れた分は貸し手の信頼が受け止めます。ただ乗りや、損を他者に担わせる形は、この梃子を使い過ぎた姿と読めます。

### <span class="toc-sec"></span>今の自分と、未来の自分の間

<a id="db-future-self"></a>ここまでは、株主と債権者が別の人である場合でした。株主の損が E で止まるのは、届かない分を別の人である債権者が受けるからです。

<a id="db-same"></a>同じ人が、株と、会社に貸したお金の両方を持っていたら、二本の線は合わさって、一本になります。株主の取り分 Max[0, V − B] と、債権者の取り分 min[V, B] を足すと、どの V でも V になるからです。損益で言えば、利息の分を除けば V −（B＋E）で、折れ目の無い斜めの線です。この足し算は、図の二本の線からの算数です。

合わさっても、負債が無くなるわけではありません。**損を受け持つ別の人がいないので、増えた分も、減った分も、全部その人に戻ります。** 誰が負担するのか、と問えば、答えは自分になります。

技術的負債や理解負債のように、未来の自分から時間を借りるときも、返すのは未来の自分です。貸し手と借り手が同じ人になります。**そう見ると、今の自分は、未来の自分への信頼を梃子にして動いています。**

その信頼は、「私」の続き方への信頼でもあるのかもしれません。pjdhiro は、昨日の私とは、記憶や自我の同一性のようなもので間を埋めている、と見ています。自我の同一性も、昨日の自分が今日の自分と同じだと信じるのでなく、さも同じであるかのように感じる側で書く、という見方です。そう見ると、今の私と未来の私は、区別できるのに切り離せない二つです。貸し手と借り手の二つでない二つが、一人の中に入った形と読めます。

未来の自分を信じ過ぎれば、返しが積もっていきます。先送りや過信は、この梃子が効き過ぎた姿と読めます。pjdhiro は、将来は予想できるという前提を置かない、と見ています。未来の自分への信頼も、その前提の上には立てられないのかもしれません。

<details><summary>出典</summary>

出典：マートンと、のちにマートンも加わった論文の書誌は、章「負債は、これまでどう言われてきたか」の出典にあります。この章で引いた所は次のとおりです。[Merton (1974)](https://doi.org/10.1111/j.1540-6261.1974.tb03058.x)：満期の債権者の取り分 min[V, B] と、払うか会社を渡すかの段は pp.452–453。株主の取り分 Max[0, V − B] がコールオプションの式と同じなのは p.454 の「(10) and (11) are identical to the equations for a European call option on a non-dividend-paying common stock where firm value … corresponds to stock price and B corresponds to the exercise price」。危うさは p.463 の「the equity of a levered firm must always be at least as risky as the firm」。危うさへの上乗せは p.454 の「It seems reasonable to call R(τ) − r a risk premium」（τ は満期までの残りの時間）。プットへの分け方と、上乗せを床の値段と読むのは、このページの読み／[Gray, Merton & Bodie (2006)](https://www.nber.org/papers/w12637.pdf)：負債と株の取り分を資産から導く見方は p.3 の「the values of liabilities are derived from assets」「Default happens when assets cannot service debt payments」、p.12 の「The debt of the corporate sector can be described as default-free debt combined with a short of a put option on corporate assets」と、Figure 4 の「Debt (=Default-free value of debt minus implicit put option)」「Equity (Implicit call option)」。日本語は Claude の訳

</details>

## 五段階で見る

<!--CP:five-stages-->
<!--OPEN-->

🚧 当てはめは、保留にしています。負債が、場から立ち上がる一つの過程として見られるかは、まだ判断がついていません。

## 負債は、プロジェクトデザインの中で何を指すか

<!--CP:in-this-site-->
<!--OPEN-->

<a id="db-site"></a>このサイトは、プロジェクトの駆動源を追ってきました。負債が梃子なら、人はなぜ負債を負ってまで進むのか、と問えます。**この問いは、何がプロジェクトを動かすのか、という問いの一つの面です。** 読み物「[昔から積もった理解負債は、AI で清算されるのか](comprehension-debt.html#cd-why)」は、この問いを、理解負債と心の成長の話として追っています。

負債は、このサイトが間にある概念と呼ぶものの一つです。いくつかのもののあいだに立ち、区別を残したまま、それらをつなぐ概念です。今は、貸し手と借り手の間に置いています（参考：[間にある概念](knowledge-map.html)）。

## 段階によって、どう受け取られうるか

<!--CP:stage-reception-->
<!--OPEN-->

<a id="db-stages"></a>負債という語も、受け取る人の発達の段階によって、返す借金に聞こえたり、進むための梃子に聞こえたりするのかもしれません。なぜこの語は、これほど響くのでしょうか。pjdhiro は、負債という語は、受け取る側に良くも悪くも響きすぎる、キャッチーで的確すぎるほどで、誰も無視できない力を持つ言葉だ、と見ています。

同じ言葉が、受け取る人の発達の段階によって違って受け取られる、というのは、このサイトの読み物が置いている基本の仮説です（参考：[発達段階とは](developmental-stages.html#同じ言葉が段階で違って受け取られる)）。ここでは、その仮説を負債の語に当ててみます。次の表は、段階ごとに、推測の根拠にした原典の記述（主な不安・おそれ）と、そこから推した、負債の語のどちらの面が先に見えそうかを、一行に一対で並べたものです。段階の上下は、優劣ではありません（参考：<a href="developmental-stages.html#段階は上下の優劣ではない" data-peek-remote>段階は、上下の優劣ではない</a>）。

<div id="db-stages-table" data-peek-title="「負債」の受け取られ方">

<!--WORD-TABLE:comprehension-debt-->

</div>

表の推測を並べると、負債の語は、どの段階でも、そのとき失いたくないものに触れているように見えます。見捨てられること、確かさを失うこと、統制を失うこと、可能性を果たせないこと。どの段階の人にとっても、負債は、自分のおそれのどこかに届く語なのかもしれません。この語がこれほど響くのは、そのためではないか、と読んでみます。この読みは Claude の推測です。

使っているものを理解しきれていない差そのものに気づいたとき、それをどう扱いそうかは、「[理解負債とは](comprehension-debt-term.html#cdt-gap-stages)」の表に分けて置いています。

### 返せないことは、段階ごとに、どんな痛みとして受け取られるのか

<a id="db-shame"></a>返せないことは、利息や取り立てだけでなく、恥や罪の感じとしても受け取られることがあります。その結びつきは、語の中にも残っています。ドイツ語の Schuld は、負債と罪（責め）の両方を言う語です。哲学者のフリードリヒ・ニーチェは、1887 年の『道徳の系譜』の第二論文で、道徳の大事な概念である Schuld（罪）は、Schulden（負債）というごく物質的な概念から出てきた、と書きました（§4）。続けて、古い取り決めの中では、返せない債務者を、債権者が自分より下のものとして見下し、痛めつけてよいとされた、とも書いています（§5）。返せないことは、見下される側に置かれることでもあった、という見方です。

その痛みが恥として来るか、罪として来るかも、段階で違うのかもしれません。クック＝グロイターは、恥と罪についても、段階ごとに書いています。

| 段階 | クック＝グロイターの記述 | 負債に当てると（このページの読み） |
|---|---|---|
| 順応 | 決まりを破ったときや、自分の行いが望まない結果を招いたときに、恥がよくある反応になる（p.32）。「〜すべき」を果たせないときの恥と気まずさは、押しつぶすほどにもなりうる（p.34） | 返せないことが、仲間の前の恥として来る |
| 達成者 | 意図しない、避けられない結果にさえ罪を感じることがある（p.48）。目標や理想を果たせなかったことへの罪の形で、抑うつに陥る（p.50） | 返せないことが、自分の目標に対する罪として来る |

Schuld の一語が負債と罪を一緒に言うことも、その受け取られ方の一つが、語の中に残った形に見えます。この重ね方は、このページの読みです。

<details><summary>出典</summary>

出典：[Cook-Greuter (2013)](https://web.archive.org/web/20140928135208/http://www.cook-greuter.com/Cook-Greuter%209%20levels%20paper%20new%201.1%2714%2097p%5B1%5D.pdf)「Nine Levels of Increasing Embrace in Ego Development」（本文で確認。表は pp.27, 34, 40, 50, 58, 72, 73, 85。恥と罪の段は p.32「Shame is a common response to transgressions and for undesired consequences of one's actions」、p.34「The sense of "shoulds" and "oughts" and sense of shame and embarrassment if those shoulds are not fulfilled can be crushing」、p.48「They now may feel guilt for consequences of actions even when these were unintentional or unavoidable」、p.50「Conscientious persons most often suffer depression in the form of guilt for not having fulfilled their goals and ideals」。頁は論文の刷りの頁）／Nietzsche『Zur Genealogie der Moral. Eine Streitschrift』第 2 版（Leipzig: C. G. Naumann, 1892。初版は 1887）の第二論文（[Internet Archive の写し](https://archive.org/details/zurgenealogieder00niet)〔ノースカロライナ大学図書館の本〕で本文を確認）。§4 の「jener moralische Hauptbegriff „Schuld" seine Herkunft aus dem sehr materiellen Begriff „Schulden" genommen hat」、§5 の「ein Wesen als ein „Untersich" verachten und misshandeln zu dürfen」。英訳は Samuel 訳『The Genealogy of Morals』（T. N. Foulis, 1913。[Project Gutenberg #52319](https://www.gutenberg.org/ebooks/52319)、本文はミラーの [gutenberg.pglaf.org](https://gutenberg.pglaf.org/5/2/3/1/52319/52319-0.txt) の写しで確認）で、訳者の注に「"schuld" means both debt and guilt」。日本語は Claude の訳

</details>

## どこまでが事実で、どこからがたとえか

<!--CP:fact-vs-metaphor-->
<!--OPEN-->

<a id="db-metaphor"></a>会計と金融の負債は、契約で決まった約束です。誰が何を受け取り、誰が損を受けるかは、契約の条件で決まります。数の例の取り分も、その約束から計算できます。

技術的負債・理解負債・心に残る負債は、この約束をたとえとして借りた名です。カニンガムも、最初のコードの出荷を、借金をする「ようなもの」と書いています。**理解負債を負うときの貸し手（未来の自分たちや、頼ってくれる人たち）は、契約の上の貸し手ではありません。**

## 保持論点

<!--CP:open-questions-->
<!--OPEN-->

- 恐れと欲を分けて持たせるしくみという読みは、愛着の論でいう安全基地（下に床があるから外へ出ていける）と、構造が似ているのか。
- 一人の中に、貸し手のような部分と株主のような部分が一緒にいる、という見方は、心理学のどの論と照らせるのか。
- 技術的負債や理解負債のたとえで、株主の側（線の上を取り、梃子の面を手にする人）にあたるのは誰なのか。
- 未来の自分への信頼を梃子にする、という読みは、心理学で先送りや自己の連続性を扱う論と、どう照らせるのか。
- 負債は、貸し手と借り手の間のほかに、どのもののあいだに立っている概念なのか。
- 複式簿記で、一つの取引を借方と貸方に書く決まりは、原典（パチョーリの 1494 年の本など）では、どう書かれているのか。

## 関連

<!--CP:used-where-->
<!--OPEN-->

- [昔から積もった理解負債は、AI で清算されるのか](comprehension-debt.html)：負債の形を理解負債に当てた読み物。誰から借りているか、ほかの負債との比べ、なぜ負債を負うのか
- [理解負債とは](comprehension-debt-term.html)：理解負債の語の定義と来歴
- [間にある概念](knowledge-map.html)：このサイトの重要な概念を集め、分類しながら考える場所

## このページの作り方

<!--CP:how-made-->

負債を理解負債とは別の概念として独立したページにすること、負債を貸し手と借り手の間に置くこと、負債は返す負担であると同時に梃子でもあるという見方、負債は恐れの原因であり欲の現れでもあるという見方、会計と金融の図を二つの見方の対比として読むことは、pjdhiro の見方です。借り手は貸し手の信頼を梃子にする、貸し手と借り手が同じなら未来の自分を信頼している、という二つの読みは Claude の読みで、ページに入れることは pjdhiro が決めました。題は仮のものです。一旦の定義、数の例、「照らし合わせると」の面の多くの読みは、Claude の案と連想で、仮説として書いています。会計と金融の図・同じ人ならの段・呼び方の表・証拠金の寄り道・credit の来歴は、読み物「昔から積もった理解負債は、AI で清算されるのか」から移しました。原典は、本文を読めたものだけを使いました。

## 出典

<!--CP:sources-->

各章の「出典」の畳みにあります。
