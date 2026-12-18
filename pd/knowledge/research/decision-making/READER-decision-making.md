# 意思決定とは

<div class="reader-lead glow-card" id="dm-gist"><span class="reader-lead__label">ざっくりいうと</span>
<p>このページは、pjdhiro の問いに Claude が出典を調べて答え、意思決定という概念を解説し、終わりに Love駆動開発の見方を当てる仮の案を置きます。</p>
<p>問い：意思決定とは何をすることで、人や組織は実際にどう決めているのでしょうか。</p>
<p>今のところの答え：研究は、意思決定を見る範囲を、選ぶ一瞬からその前と後へ、そして体・組織・状況のほうへ広げてきました。</p>
<p>骨格：語の来歴と合理的な選択から始め、限定合理性、判断のずれ、現場の決め方、感情と体を経て、組織の決め方と選ぶことの前と外へと進みます。</p>
</div>

終わりの章で当てる見方は、Love駆動開発の読み物から来ています。

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="love-driven-dev.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">Love駆動開発と呼びたいもの</span><span class="reader-linkcard__sub">人は何に駆られて、プロジェクトを始めるのかを問う読み物。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/love-driven-dev.html</span></span>
</a>
</div>

<p class="reader-summary__title">概要</p>

<p class="reader-lead"><span class="reader-lead__label">問い</span>意思決定とは、何をすることなのでしょうか。人は、実際にはどう決めているのでしょうか。組織の中で何かが決まるとき、そこでは何が起きているのでしょうか。</p>

<div class="reader-lead"><span class="reader-lead__label">今の答え</span>
意思決定は、辞書では、選択肢から一つを選ぶことです。研究は、人が実際にどう決めているか、組織の中で何が起きているかを調べるうちに、見る範囲を、選ぶ一瞬からその前と後へ、そして体・組織・状況のほうへ広げてきました。後から出た論も、前の論を捨ててはおらず、測るための物差しや、考えの出発点として残しています。人は、選択肢を全部は知らないまま十分によいところで止め、言い表し方や近道の判断に左右され、慣れた場では比べずに状況の型を見分けて決めている、と報告されてきました。感情と体の信号が決め方を助けるという仮説もあります。組織の決定は、一人の選択としてだけでなく、手順や駆け引きや、問題と解の流れの合流からも出てきます。
</div>
<!--UML:class 意思決定-->
<!--UML:attr 辞書の定義 | 選択肢から一つを選ぶ-->
<!--UML:attr 見る範囲 | 選ぶ一瞬から前と後・外へ-->
<!--UML:attr 前の論 | 物差しや出発点として残る-->

<!--FIGURE:decision-making-definition-->

<details><summary>要点 — 定義・視点・効く条件</summary>

<div class="tablefit cols-2">

| 項目 | 中身 |
|---|---|
| 語の定義 | 辞書と事典は、意思決定を、二つ以上の選択肢から一つを選ぶことと定義する。研究の報告には、課題を決め目標を置き行為を設計することを問題解決、評価して選ぶことを意思決定と呼び分けるものがある |
| 合理的な選び方 | 値打ちは値段でなく各人が得る効用で測る（ベルヌーイ）。信念の度合いは、それに基づいて行動する用意の度合いで測る（ラムジー）。首尾一貫して選ぶ人は、期待効用を最大にするように振る舞う（サヴェッジ） |
| 物差しに合わない選び方 | 確実さの近くでの安全の好み（アレ）と、情報の曖昧さを避ける好み（エルズバーグ）は、思慮深い人が熟慮しても、合理的な選び方の公理に従わない場面を示した |
| 限定合理性 | 人は、選択肢を探して見つけなければならず、結果をよく知らない。求める水準を満たすものが見つかったら探すのを止める（サイモンの満足化）。どんな単純化が合うかは、環境の構造にもよるかもしれない |
| 判断のずれ | 人は、確率の見積もりを少数の近道の判断に頼り、ふだんは役に立つが、ときに決まった向きの誤りを生む。同じ問題も、言い表し方で選好が逆になる（カーネマンとトヴェルスキー） |
| 現場の決め方 | 消防の指揮官の決定の場面の多くで、選択肢は比べられず、経験から状況の型を見分けて一つの案が取られていた（クライン）。熟練した直観が育つには、規則的な環境と、学ぶ十分な機会の二つが要る（カーネマンとクライン） |
| 感情と体 | 体の状態の信号が選択肢を絞り、決め方を助けるという仮説（ダマシオ）は、主な実験に反論が出た。2006 年の総説は、支えるには別の証拠が要るとまとめた。感情は、意思決定の強く広い駆動力だとまとめられている |
| 組織の決定 | 政府の行動は、一人の選び手の選択としても、組織の手順の出力としても、駆け引きの帰結としても説明できる（アリソン）。選好や手段がはっきりしない組織を模したシミュレーションでは、多くの条件で、問題を解かないまま決まる形のほうが多かった（ゴミ箱モデル） |

</div>

</details>

<!--PART:第一部|決めるとは、何をすることか-->

## 意思決定という語は、何を指してきたか

<!--OPEN-->

<a id="dm-words"></a>ふだん「決める」と言うとき、多くの人は、いくつかの中から一つを選ぶことを思い浮かべます。昼に何を食べるかも、進学先をどこにするかも、選ぶ場面に見えます。

読んだ辞書や事典の定義も、ほとんどがこの形です。アメリカ心理学会の心理学の辞典は、意思決定を「二つ以上の選択肢のあいだで選ぶ認知の過程」と定義し、例として、食堂で料理を頼むような単純なものから、結婚の相手を選ぶような複雑なものまでを挙げています。『日本大百科全書』は、今の状況や、これから起こると考えられる状況からの求めに応じて、目標を選び、その時に使える手段の中から一つを選ぶこと、と書いています。英語の decision は、ラテン語の decidere から来た語で、字の意味は「切り離す」です。形容詞としての decision-making は、1946 年までに記録があります。

研究の側では、選ぶことの前にある働きを、別の名で呼ぶことがあります。1986 年に全米科学アカデミーが出した研究の報告（座長はハーバート・サイモン）は、課題を決める、目標を置く、行為を設計する、の三つをふつう問題解決と呼び、評価して選ぶことをふつう意思決定と呼ぶ、と書いています。そのうえで、主観的期待効用の理論（次の章で見ます）は選ぶことだけを扱い、問題をどう立てるか、目標をどう置くか、新しい選択肢をどう作るかには何も言わない、と続けます。
<!--UML:distinct 問題解決 | 課題・目標・行為の設計-->

一方で、ヘンリー・ミンツバーグらは 1976 年の論文で、決定を「行為への特定の約束」と定義しました。意思決定という語が指す範囲は、論によって違います。
<!--UML:constraint 語の指す範囲を、一つに決まると読まない-->

<details><summary>詳しく — 辞書と報告の言葉</summary>

<div class="tablefit cols-2">

| 項目 | 書かれていること |
|---|---|
| アメリカ心理学会の辞典 | 「the cognitive process of choosing between two or more alternatives」<br>訳：二つ以上の選択肢のあいだで選ぶ認知の過程。心理学者は、複雑な課題での多くの決定を統計で分析する道と、単純な決定を実験で操作する道の二つで理解しようとしてきた、と続けます |
| 『日本大百科全書』 | 「特定の状況あるいは将来おこると考えられる状況からの要求や要請に対応して、目標を選択し、その時点における利用可能な一群の手段のなかから特定の手段を選択すること。決定作成ともいう。」政治学と経営学の意思決定の研究は、第二次世界大戦の後に特に進んだ、と書きます |
| 『最新 心理学事典』 | 「問題解決に当たって，実行可能な行為の中から最適と思われるものを選択すること。行為選択ともいう。」心理学の理論を、規範的な理論と記述的な理論に分け、応用のためのモデルを処方モデルと呼ぶ節があります |
| 全米科学アカデミーの報告 | 「The first three of these activities—fixing agendas, setting goals, and designing actions—are usually called problem solving; the last, evaluating and choosing, is usually called decision making.」（pp.18–19 のあたり）<br>訳：課題を決める・目標を置く・行為を設計する、のはじめの三つはふつう問題解決と呼ばれ、最後の、評価して選ぶ、はふつう意思決定と呼ばれる |
| ミンツバーグら | 「This paper defines a decision as a specific commitment to action (usually a commitment of resources)」（p.246）<br>訳：この論文は、決定を、行為への特定の約束（ふつうは資源の約束）と定義する |

</div>

</details>

<details><summary>出典</summary>

出典：American Psychological Association, *APA Dictionary of Psychology*「[decision making](https://dictionary.apa.org/decision-making)」（APA の公開の頁で本文照合済）。コトバンク「[意思決定](https://kotobank.jp/word/%E6%84%8F%E6%80%9D%E6%B1%BA%E5%AE%9A-30537)」の『日本大百科全書（ニッポニカ）』（谷藤悦史・野々山隆幸）と『最新 心理学事典』（繁桝算男）の項（本文照合済）。Online Etymology Dictionary「decision」（[Wayback の 2024-03-12 の記録](https://web.archive.org/web/20240312044330/https://www.etymonline.com/word/decision)で本文照合済）。National Academy of Sciences ほか（1986）「Report of the Research Briefing Panel on Decision Making and Problem Solving」, *Research Briefings 1986*, pp.17–36（[DOI 10.17226/911](https://doi.org/10.17226/911)。National Academies Press が載せている機械読みの文字を、[Wayback の記録](http://web.archive.org/web/2022/http://www.nap.edu/read/911/chapter/3)で読んだ。機械読みのため頁に ±1 の幅がある）。[Mintzberg, Raisinghani & Théorêt (1976)](https://doi.org/10.2307/2392045) "The Structure of 'Unstructured' Decision Processes", *Administrative Science Quarterly* 21(2), 246–275（[著者のサイトの誌面の写し](https://mintzberg.org/sites/default/files/article/download/hm_the_structure_of_unstructured_decision_processes.pdf)で本文照合済。p.246）。訳は Claude。

</details>

## 合理的に選ぶとは、どういうことか

<a id="dm-normative"></a>いくつかの中から選ぶとして、どれを選べばよいのでしょうか。くじなら、当たる額に当たる確率を掛けた値（見込みの額）で比べればよい、という考え方があります。数学者のダニエル・ベルヌーイは、1738 年の論文で、この考え方に一つの例で問いを向けました。

とても貧しい人が、半々の見込みで、何も無いか、二万ドゥカート（当時の金貨）かが当たるくじを手に入れたとします。見込みの額は一万ドゥカートです。この人が、くじを九千ドゥカートで売ってしまったら、愚かでしょうか。ベルヌーイは、私にはそう思えない、と書きます。一方で、とても豊かな人が、そのくじを同じ値で買えるのに断るなら、損をしている、とも書きます。同じくじが、持つ人によって違う値打ちになる、ということです。

ベルヌーイは、ここから、ものの値打ちは、その値段からでなく、各人がそこから得る効用から見積もるべきだ、と書きました。値段は誰にとっても同じで、効用はその人の状態によって変わる、と続けます。千ドゥカートの儲けは、値段は同じでも、豊かな人より貧しい人にとって大事だ、という文も同じ節にあります。ベルヌーイは、ごく小さな儲けがもたらす効用は、ふつうは、すでに持っている財産の額に反比例する、と仮定しました。ベルヌーイ自身は、この論文が与えるのは判決でなく、各人が自分のくじを自分で見積もるための助言だ、と書いています。

哲学者のフランク・ラムジーは、1926 年に書いた「真理と確率」で、確からしさの側を、行動から測る道を示しました。ある信念の度合いは、それに基づいて行動する用意がどれだけあるかで表せる、と書きます。そして、賭けで測る昔からのやり方を、根本では正しいが、一般性に欠け、正確にもならないとして、行動の選び方から測る、より一般的な道を組み立てました。駅へ行くのは、列車が走っていることに賭けているからで、私たちは一生、ある意味で賭けをしている、という例を挙げています。確率の法則は、信念が首尾一貫しているための法則で、これを破る人は、抜け目のない相手に、どう転んでも負ける賭けの組を組まれてしまう、とラムジーは書きました。

統計学者のレナード・サヴェッジは、1960 年のシンポジウムの講演（論文集は 1961 年）で、首尾一貫性の原理に従う人は、すべての出来事に確率があるかのように振る舞い、その確率のもとで期待される効用がいちばん大きくなるものを選ぶ、とまとめています。サヴェッジは同じ講演で、ベイズ派は誰かに何をすべきかを命じているのではなく、受け入れられると思う原理を述べ、賛同する人がそれに従おうと努めるに任せる、とも書いています。

経済学者のフランク・ナイトは 1921 年の本で、結果の分かれ方が計算か過去の統計で分かっている不確かさを「リスク」、分かっていない不確かさを「不確実性」と呼んで分けました。そして、測れる不確かさは、実際には不確かさではない、と書いています。ナイトは、測れない不確かさが、利潤と、企業という組織の形を説明するとしました。のちにエルズバーグは、主観確率の公理の流れが正しければ、ナイトの測れない不確かさの多くは測れることになる、と書いています（次の章で見ます）。

『最新 心理学事典』は、こうした理論を、人がどう選ぶべきかを示す規範的な理論と呼び、その代表に主観的期待効用モデルを挙げています。そして、人が実際にどう選んでいるかを書く記述的な理論と分けています。

<details><summary>詳しく — 原文の鍵の文</summary>

<div class="tablefit cols-2">

| 項目 | 書かれていること |
|---|---|
| 二万ドゥカートのくじ | 貧しい人が、半々の見込みで何も無いか二万ドゥカートかのくじを九千で売るのは愚かか、に「Id mihi non videtur」（ベルヌーイ §3、p.176）<br>訳：私にはそう思えない |
| 千ドゥカートの儲け | 「pauperis magis refert lucrum facere mille ducatorum quam divitis, etsi pretium utrique idem sit」（ベルヌーイ §3、p.176）<br>訳：千ドゥカートの儲けは、値段は二人に同じでも、豊かな人より貧しい人にとって大事である |
| 値段でなく効用 | 「valor non est aestimandus ex pretio rei, sed ex emolumento, quod unusquisque inde capessit」（ベルヌーイ §3、p.176）<br>訳：価値は、ものの値段からでなく、各人がそこから得る効用から見積もるべきだ |
| 判決でなく助言 | 「non iudicia sed consilia danda sunt」（ベルヌーイ §2、p.176）<br>訳：与えるべきは判決ではなく助言である |
| 行動する用意 | 「the degree of a belief is a causal property of it, which we can express vaguely as the extent to which we are prepared to act on it」（ラムジー p.169）<br>訳：信念の度合いは信念の因果的な性質で、ぼんやり言えば、それに基づいて行動する用意がどれだけあるか、である |
| 首尾一貫性の法則 | 「the laws of probability are laws of consistency, an extension to partial beliefs of formal logic」（ラムジー p.182）<br>訳：確率の法則は首尾一貫性の法則で、形式論理を部分的な信念に広げたものである |
| 確率があるかのように | 「a person who succeeds in conforming to the principles of coherence will behave as though there were a probability measure associated with all events」（サヴェッジ 1961、p.579）<br>訳：首尾一貫性の原理に従えた人は、すべての事象に確率の測度があるかのように振る舞う |
| 測れる不確かさ | 「a measurable uncertainty, or "risk" proper, as we shall use the term, is so far different from an unmeasurable one that it is not in effect an uncertainty at all」（ナイト p.20）<br>訳：測れる不確かさ、すなわち本来の「リスク」は、測れないものとまったく違い、実際には不確かさではない |

</div>

ベルヌーイは、ごく小さな儲けの効用が財産の額に反比例するという仮定を、ふつう起こることとして置き、例外として、身代金の要る囚人を挙げています（§5、pp.177–178）。ラムジーは、信念の度合いを確信の感じの強さで測る見方を、観察と合わないとして退けたうえで、行動する用意で測る道をとっています（p.169）。

</details>

<details><summary>出典</summary>

出典：Bernoulli, D. (1738) "Specimen theoriae novae de mensura sortis", *Commentarii Academiae Scientiarum Imperialis Petropolitanae* 5, pp.175–192（ラテン語の原典。パブリックドメイン。[Biodiversity Heritage Library の走査（Internet Archive）](https://archive.org/details/commentariiacade05impe)の OCR の文字で本文照合済。pp.175–178）。Ramsey, F. P. (1931) "Truth and Probability" (1926), *The Foundations of Mathematics and Other Logical Essays*, pp.156–198（著者は 1930 年に没し、著作権が切れている。[Digital Library of India の走査（Internet Archive）](https://archive.org/details/in.ernet.dli.2015.46352)の OCR の文字で本文照合済。pp.169・182–183）。Savage, L. J. (1961) "The foundations of statistics reconsidered", *Proceedings of the Fourth Berkeley Symposium on Mathematical Statistics and Probability* 1, pp.575–586（[UC Berkeley 図書館の写し](https://digitalassets.lib.berkeley.edu/math/ucb/text/math_s4_v1_article-29.pdf)で本文照合済。pp.579・581）。Knight, F. H. (1921) *Risk, Uncertainty and Profit*（パブリックドメイン。[Liberty Fund の Econlib の版](https://www.econlib.org/library/Knight/knRUP.html)がある。LSE の再刊の写しで本文照合済。pp.20・233）。コトバンク「[意思決定](https://kotobank.jp/word/%E6%84%8F%E6%80%9D%E6%B1%BA%E5%AE%9A-30537)」の『最新 心理学事典』の項。訳は Claude。

</details>

## 思慮深い人が、物差しに従わない

<a id="dm-paradox"></a>前の章の物差しに合わない選び方をする人がいたら、計算を間違えたか、よく考えなかったせいだ、と見るのが自然に思えます。経済学者のモーリス・アレは、1953 年の論文で、この見方そのものを問いました。合理性を、ある公理の組に従うことで定義してしまうと、合理的な人はその公理に従うべきだ、という主張は、ただの同語反復になる、と書きます。アレは代わりに、合理的に振る舞うと考える理由のある人が実際にどう選ぶかを観察する道をとり、反例を一つ示せば足りるとしました。そのための問いの一つは、次の二組です。A は確実に 1 億フランをもらう。B は 10% で 5 億、89% で 1 億、1% で何ももらえない。C は 11% で 1 億、89% で何ももらえない。D は 10% で 5 億、90% で何ももらえない。期待効用の物差しで計算すると、A を選ぶ人は C を、B を選ぶ人は D を選ぶことになります。アレはこの問いを、1952 年に、合理的と考える理由のある人たちに出しました。のちのノーベル賞の講演では、相手は確率の理論をよく学んだ約百人だった、と振り返っています。1974〜1976 年に答えを本格的に分析すると、どの回答者についても、何かの値の見込みを最大にする選び方としては、その答えを説明できなかった、と書いています。アレは同じ講演で、この反例は「アレの逆説」として有名になったが、逆説に見えるだけで、確実さの近くで安全を好むという、深い心理の現実に対応しているだけだ、とも書いています。

ダニエル・エルズバーグは、1961 年の論文で、もう一つの反例を出しました。赤と黒の玉が 50 個ずつ入っている壺と、赤と黒が合わせて 100 個入っていて、その比が分からない壺があります。エルズバーグは、実験でない場で多くの人に尋ねた答えから、多数の人は、赤に賭けるときも黒に賭けるときも、比の分かっている壺のほうを選ぶ、と書いています。そうすると、その人が比の分からない壺の赤の確率をいくつと見ているのかを、選び方から推し量ることができなくなります。エルズバーグは、ほかの点では思慮深い多くの人が、サヴェッジの公理に従いたくもなく、従う傾向もない場面がある、と書きました。こうした選び方について、エルズバーグは、不注意にも無作為にも見えない、とも書いています。そう選ぶ人の多くはきわめて思慮深く、公理をおおむね尊重していても、こう振る舞いたいのだと言い張る、というのです。エルズバーグは、利得の望ましさと出来事の確からしさのほかに、情報の「曖昧さ」という第三の次元が選び方に入っている、と論じました。曖昧さは、情報の量・種類・信頼性・一致の度合いによって決まり、見積もりへの自信の度合いを生む、とエルズバーグは書いています。

エルズバーグは、公理に従わないことを、規範としての公理が受け入れられていないことと見るか、人の選択を予測するモデルとしての公理が外れていることと見るかを分けています。自分は後者に、サヴェッジはきっと前者に関心がある、と書いています。

<details><summary>詳しく — 原文の鍵の文</summary>

<div class="tablefit cols-2">

| 項目 | 書かれていること |
|---|---|
| 同語反復 | アレは、合理性を公理系への従いで定義すれば、合理的な人はベルヌーイの定式に従うべきだという主張は「une proposition purement tautologique」（純粋に同語反復の命題）になる、と書きます（1953、p.54） |
| 二つの合理性 | アレは、合理性の定義を、抽象的には自分自身と矛盾しないこと、経験的には合理的に振る舞うと考える理由のある人が実際にすることの観察、の二つに分け、後者をとります（1953、p.55） |
| 確実さの近くの安全 | 「the preference for security in the neighbourhood of certainty」（アレのノーベル講演 1988、p.240）<br>訳：確実さの近くでの安全の好み |
| どの回答者も | 「for every subject, there was no index, the maximization of whose mathematical expectation could explain the observed behaviour」（アレのノーベル講演 1988、p.240）<br>訳：どの回答者についても、その数学的期待値を最大にすることで、観察された振る舞いを説明できる指標は無かった |
| 不注意でも無作為でもない | 「the choices themselves do not appear to be careless or random」（エルズバーグ、RAND 版 p.16）<br>訳：選択そのものは、不注意にも無作為にも見えない |
| 公理に従わない人々 | 「a class of choice-situations in which many otherwise reasonable people neither wish nor tend to conform to the Savage postulates」（エルズバーグ、RAND 版 p.5）<br>訳：ほかの点では思慮深い多くの人が、サヴェッジの公理に従いたくもなく、従う傾向もない選択の場面の一群 |
| 第三の次元 | 「a third dimension of the problem of choice」（エルズバーグ、RAND 版 p.17）<br>訳：選択の問題の第三の次元。情報の曖昧さを指す |

</div>

アレの 1953 年の論文は、問いの答えの分析を「次の論文で」としていて、この論文の中には人々の答えの割合が書かれていません（p.73）。アレは講演で、1952 年の調査の本格的な分析は 1974〜1976 年になったと書いています（p.240）。

</details>

<details><summary>出典</summary>

出典：Allais, M. (1953) "La psychologie de l'homme rationnel devant le risque : la théorie et l'expérience", *Journal de la Société de statistique de Paris* 94, pp.47–73（[Numdam の公開版](https://www.numdam.org/item/JSFS_1953__94__47_0/)で本文照合済。pp.47・54–55・59–60・73）。Allais, M. (1988) ノーベル経済学賞の講演（[nobelprize.org の PDF](https://www.nobelprize.org/uploads/2018/06/allais-lecture.pdf)で本文照合済。pp.239–240）。Ellsberg, D. (1961) "Risk, Ambiguity, and the Savage Axioms", RAND P-2173（[Wayback に残った RAND の PDF](https://web.archive.org/web/2018/https://www.rand.org/content/dam/rand/pubs/papers/2008/P2173.pdf)を頁の画像で読み、本文照合済。pp.3–12・16–18）。同じ題の論文が [*The Quarterly Journal of Economics* 75(4), 643–669](https://doi.org/10.2307/1884324) に載っている。このページが引くのは RAND の版。訳は Claude。

</details>

<!--PART:第二部|人は、どう決めているか-->

## 十分によいところで、探すのを止める

<a id="dm-simon"></a>第一部の物差しは、選ぶ人が選択肢と、それぞれの結果と、その確からしさ（与えられた確率か、選ぶ人の信念の度合いとしての確率）を手にしていて、それらを比べられることを前提にしていました。サイモンは、その前提が現場で成り立つかを問いました。

サイモンは、1978 年のノーベル経済学賞の講演で、自分の研究の出発点を振り返っています。1934〜35 年に、アメリカのミルウォーキー市で、公共のレクリエーション施設の運営を調べたときのことです。二つの部署の長は、予算の配分を、予算を少し足したときの効き目が釣り合うように決めてはいませんでした。サイモンによれば、二人は、同じ遊び場を違うものとして見ていました。公共事業の長にとって、遊び場は、混み合った灰色の街の中の緑のオアシスとなる、物の設備でした。レクリエーションの長にとって、遊び場は、子どもたちが大人の手助けのもとで一緒に遊ぶ、社会の設備でした。サイモンは、二人が予算を釣り合わせなかったのは、仕事の成果を測れる生産関数が無く、二人の持つ質的な見方も互いに相容れず、知的に「できなかった」からだ、と書いています。そして、こうした場面で人はどうやって合理的に決められるのか、と問いを立てました。

古い合理的な選択の理論は、選び手が、すべての選択肢と、その結果と、一貫した値打ちの物差しを知っていることを求めます。サイモンは、選択肢を探して見つけなければならず、結果をよく知らず、一貫した物差しも持たない人の決め方に置き換えようとしました。その芯は「探索」と「満足化」の二つです。人は、求める水準を満たす選択肢を見つけたら、そこで探すのを止め、それを選ぶ。サイモンはこの選び方を満足化（satisficing）と呼びました。求める水準は、よい選択肢の多い穏やかな環境では上がり、厳しい環境では下がる、と書いています。講演でサイモンは、自著『経営行動』（1947）から、決定が管理の中心であるという言葉を引いています。そして、その本の中の限定合理性は、おおむね、全知に届かないという残りの区分として書かれていたが、それを積極的に言い直したのが探索と満足化だった、と振り返っています。

1956 年の論文で、サイモンは、生き物はふつう最適化はせず、満足化するのに十分なほどに適応している、と書きました。そして、どんな単純化がふさわしいかは、生き物の感覚や神経の性質だけでなく、同じだけ環境の構造にもよるかもしれない、と論じています。

のちに心理学者のゲルト・ギゲレンツァーらは、サイモンの限定合理性には、人の認知の側と、環境の側の二つの面がある、と強調しました。そして、推論の理論の多くは認知の側だけを見て、限定合理性を「人は限られた情報処理者だ」という言明と同じにし、ヒューリスティクスとバイアスとほぼ同じ意味にしてきた、と書いています。ギゲレンツァーとダニエル・ゴールドスタインは、ドイツの都市のどちらが人口が多いかを当てる課題で、一つの手がかりだけで決める単純な手順を、たくさんの手がかりを重みづけて計算する手法と、計算機の上で競わせました。単純な手順は、速さでも当たりでも、同じかそれを上回りました。ギゲレンツァーらは、こうした近道が、その環境の構造に合っているほど合理的だとし、これを生態学的合理性と呼んでいます。

<a id="dm-effectuation"></a>サイモンの仕事から着想を得た論に、熟練の起業家の決め方を調べたエフェクチュエーションもあります（Read ほか 2009、p.2）。目標を先に決めて手段を選ぶのでなく、手元の手段から始めて、その手段で作れる結果を選んでいく考え方です。詳しくは概念ページ「[エフェクチュエーションとは](effectuation.html)」で見ています。
<!--UML:assoc エフェクチュエーション | サイモンから着想を得た論-->

<details><summary>詳しく — 原文の鍵の文</summary>

<div class="tablefit cols-2">

| 項目 | 書かれていること |
|---|---|
| 二つの遊び場 | 「To the public works administrator, a playground was a physical facility, serving as a green oasis in the crowded gray city. To the recreation administrator, a playground was a social facility, where children could play together with adult help and guidance.」（講演 p.352）<br>訳：公共事業の長にとって、遊び場は、混み合った灰色の街の緑のオアシスとなる物の設備だった。レクリエーションの長にとって、遊び場は、子どもが大人の手助けと導きのもとで一緒に遊べる、社会の設備だった |
| 管理の中心 | 「that decision making is the heart of administration」（講演 p.353。『経営行動』の言葉を自分で引いた所）<br>訳：決定が管理の中心である |
| 探索と満足化 | 「As soon as he discovered an alternative for choice meeting his level of aspiration, he would terminate the search and choose that alternative. I called this mode of selection satisficing.」（講演 p.356）<br>訳：求める水準を満たす選択肢を見つけたらすぐに探索を止め、その選択肢を選ぶ。この選び方を私は満足化と呼んだ |
| 最適化しない | 「Evidently, organisms adapt well enough to "satisfice"; they do not, in general, "optimize."」（1956、p.129）<br>訳：明らかに、生き物は「満足化」するのに十分なほどには適応している。ふつう「最適化」はしない |
| 環境の構造 | 「the kinds of simplifications that are suitable may depend not only on the characteristics … of the organism, but equally upon the structure of the environment」（1956、再録の p.2）<br>訳：ふさわしい単純化の種類は、生き物の性質だけでなく、同じだけ環境の構造にもよるかもしれない |
| 二つの面 | 「Simon's notion of bounded rationality has two sides, one cognitive and one ecological」（ギゲレンツァーとゴールドスタイン 1996、p.651）<br>訳：サイモンの限定合理性の考えには、認知の側と生態の側の二つの面がある |
| 生態学的合理性 | 「A heuristic is ecologically rational to the degree that it is adapted to the structure of the environment」（ギゲレンツァーとガイスマイヤー 2011、p.457 が、ギゲレンツァーら 1999、p.13 から引く定義）<br>訳：近道の判断は、環境の構造に適応している程度に応じて、生態学的に合理的である |

</div>

サイモンは講演で、規範的な決定理論も記述的な決定理論も、主に、結果の中身の合理性よりも、決める手続きの合理性にかかわる、と書いています（p.351）。また、選択は問題の状況の客観的な性格だけで一つに決まらず、決定に至るのに使われる発見的な過程にもよる、と書いています（p.363）。ギゲレンツァーらは、生態学的合理性は、すべての人が環境に完全に適応しているという意味ではない、とも断っています（2011、p.458）。

</details>

<details><summary>出典</summary>

出典：Simon, H. A. (1978) "Rational Decision-Making in Business Organizations"、ノーベル経済学賞の講演（[nobelprize.org の PDF](https://www.nobelprize.org/uploads/2018/06/simon-lecture.pdf)で本文照合済。pp.351–356・363。同じ講演は *American Economic Review* 69(4), 1979 にも載る）。Simon, H. A. (1953) "A Behavioral Model of Rational Choice", RAND P-365（[Wayback に残った RAND の PDF](https://web.archive.org/web/20210125192717/https://www.rand.org/content/dam/rand/pubs/papers/2005/P365.pdf)を頁の画像で読み、本文照合済。pp.1–2・13。同じ題の論文が [*The Quarterly Journal of Economics* 69(1), 1955](https://doi.org/10.2307/1884852) に載る。このページが引くのは RAND の版）。[Simon, H. A. (1956)](https://doi.org/10.1037/h0042769) "Rational choice and the structure of the environment", *Psychological Review* 63(2), 129–138（[SAGE が出していた再録の PDF の Wayback の記録](https://web.archive.org/web/2020/https://uk.sagepub.com/sites/default/files/upm-binaries/25239_Chater~Vol_1~Ch_03.pdf)で本文照合済）。[Gigerenzer & Goldstein (1996)](https://doi.org/10.1037/0033-295X.103.4.650) "Reasoning the fast and frugal way: Models of bounded rationality", *Psychological Review* 103(4), 650–669（[マックス・プランク協会の機関リポジトリの PDF の Wayback の記録](https://web.archive.org/web/20240615020953/https://pure.mpg.de/rest/items/item_2543502_7/component/file_2561658/content)で本文照合済。pp.650–651）。[Gigerenzer & Gaissmaier (2011)](https://doi.org/10.1146/annurev-psych-120709-145346) "Heuristic decision making", *Annual Review of Psychology* 62, 451–482（[同じリポジトリの PDF の Wayback の記録](https://web.archive.org/web/20240725021527/https://pure.mpg.de/rest/items/item_2099042_6/component/file_2099041/content)で本文照合済。pp.454・457–458）。訳は Claude。Read, S., Dew, N., Sarasvathy, S. D., Song, M., & Wiltbank, R. (2009) "Marketing under Uncertainty: The Logic of an Effectual Approach", *Journal of Marketing* 73(3), 1–18（[DOI](https://doi.org/10.1509/jmkg.73.3.001)・[effectuation.org が置いた誌面の写し](https://effectuation.org/hubfs/Journal%20Articles/2017/06/Marketing-under-Uncertainty.pdf)で本文照合済。p.2 に「Effectuation research was inspired by Simon's work and was developed in close collaboration with him」）。

</details>

## 判断は、決まった向きにずれる

<a id="dm-heuristics"></a>同じ中身なら、どう言い表しても、選ぶものは変わらないはずです。

### 言い表し方で、選ぶものが変わる

トヴェルスキーとカーネマンは、1981 年の論文で、それが成り立たない問いを出しました。600 人の命を奪うと見込まれる病気に備えて、二つの対策のどちらかを選びます。一つめの言い方では、案 A なら 200 人が助かり、案 B なら 3 分の 1 の確率で 600 人が助かり、3 分の 2 の確率で誰も助からない、と示されました。スタンフォード大学とブリティッシュコロンビア大学の学生 152 人に、教室の質問紙で尋ねると、72% が A を選びました。二つめの言い方では、案 C なら 400 人が死に、案 D なら 3 分の 1 の確率で誰も死なず、3 分の 2 の確率で 600 人が死ぬ、と示されました。別の 155 人に尋ねると、78% が D を選びました。A と C、B と D は、同じ中身です。助かる人数で聞かれた集団は確実な案を、死ぬ人数で聞かれた集団は賭けの案を、多く選んだことになります。

二人は、選ぶ人が行為・結果・その間の条件をどう捉えているかを「決定の枠」と呼びました。枠は、一部は問題の言い表し方に、一部はその人の規範・習慣・人となりに左右されます。二人は、この論文で、意思決定の問題を、選ばなければならない行為、そのありうる結果、結果と行為を結ぶ条件付きの確率、の三つで定義しています。

1981 年の論文は、こうした選好の逆転が、必ず非合理だということを意味しない、とも書いています。そして、枠のとり方が、結果を受けとめる経験そのものを変えるときには、どの枠をとるかは倫理的に重い行為だ、と結んでいます。

### 損と得は、参照点から見積もる

この研究の前に、二人は 1979 年の論文で、プロスペクト理論を出していました。期待効用の理論は、合理的な選択の規範のモデルとしては広く受け入れられているが、人が実際にどう選ぶかを書くモデルとしては足りない、と書きます。プロスペクト理論によれば、人は、最終的な財産の額でなく、ある参照点からの変化として、得と損を見積もります。損は、同じ額の得より大きく感じられます。確かだと見なされる結果は、見込みがあるだけの結果より重く見られます。参照点の位置は、示し方と、選ぶ人の期待に左右されうる、と二人は書いています。

### 近道の判断（ヒューリスティクス）

さらに前の 1974 年の論文で、二人は、不確かなことについての判断が、少数の近道の判断（ヒューリスティクス）に頼っていることを示していました。たとえば、ある出来事が、ある種類のものにどれだけ似ているかで、その確率を見積もる（代表性）。出来事の起こりやすさを、例がどれだけ思い浮かびやすいかで見積もる（利用可能性）。最初に示された数から見積もりを始め、その数の側に偏る（係留）。二人は、これらの近道はとても経済的で、たいていは有効だが、系統立った、予測できる誤りに導く、と書いています。経験を積んだ研究者も、直観で考えるときは同じ偏りに陥りやすい、とも書きました。

<details><summary>詳しく — 原文の鍵の文</summary>

<div class="tablefit cols-2">

| 項目 | 書かれていること |
|---|---|
| 意思決定の問題 | 「A decision problem is defined by the acts or options among which one must choose, the possible outcomes or consequences of these acts, and the contingencies or conditional probabilities that relate outcomes to acts.」（1981、p.453）<br>訳：意思決定の問題は、選ばなければならない行為、その行為のありうる結果、結果と行為を結ぶ条件付きの確率によって定義される |
| 決定の枠 | 「We use the term "decision frame" to refer to the decision-maker's conception of the acts, outcomes, and contingencies associated with a particular choice.」（1981、p.453）<br>訳：ある選択に伴う行為・結果・条件を、決める人がどう捉えているかを「決定の枠」と呼ぶ |
| 近道の判断 | 「In general, these heuristics are quite useful, but sometimes they lead to severe and systematic errors.」（1974、p.1124）<br>訳：概して、これらの近道はとても役に立つが、ときに深刻で系統立った誤りに導く |
| 価値を担うもの | 「the carriers of value are changes in wealth or welfare, rather than final states」（1979、p.277）<br>訳：価値を担うのは、最終的な状態でなく、富や暮らし向きの変化である |
| 損失回避 | 「losses loom larger than gains」（1979、p.279）<br>訳：損は得より大きく見える |
| 倫理的な行為 | 「When framing influences the experience of consequences, the adoption of a decision frame is an ethically significant act.」（1981、p.458）<br>訳：枠づけが結果の経験に影響するとき、決定の枠をとることは倫理的に重い行為である |

</div>

プロスペクト理論は、選ぶ過程を、示された見込みを整理する「編集」の段と、それに続く「評価」の段の二つに分けています（1979、p.274）。

</details>

<details><summary>出典</summary>

出典：[Tversky & Kahneman (1974)](https://doi.org/10.1126/science.185.4157.1124) "Judgment under Uncertainty: Heuristics and Biases", *Science* 185, 1124–1131（[ワシントン大学の授業の頁に置かれた誌面の写し](https://sites.stat.washington.edu/peter/498.Sp16/Tversky.pdf)で本文照合済。授業用の写しで、権利は確かめていない。pp.1124・1127–1128・1130–1131）。[Kahneman & Tversky (1979)](https://doi.org/10.2307/1914185) "Prospect Theory: An Analysis of Decision under Risk", *Econometrica* 47(2), 263–291（[カーネマンのプリンストン大学の頁の写しの Wayback の記録](https://web.archive.org/web/20240312171026/https://kahneman.scholar.princeton.edu/sites/g/files/toruqf3831/files/kahneman/files/prospect_theory.pdf)で本文照合済。pp.263・265・274・277・279）。[Tversky & Kahneman (1981)](https://doi.org/10.1126/science.7455683) "The Framing of Decisions and the Psychology of Choice", *Science* 211, 453–458（[ノースカロライナ州立大学の授業の頁に置かれた誌面の写し](https://www.csc2.ncsu.edu/faculty/mpsingh/local/Social/f24/wrap/readings/Tversky+Kahneman-framing-1981.pdf)で本文照合済。授業用の写しで、権利は確かめていない。pp.453・458）。訳は Claude。

</details>

## 速い判断と、遅い判断

<a id="dm-two-modes"></a>バットとボールは、合わせて 1 ドル 10 セントです。バットはボールより 1 ドル高い。ボールはいくらでしょうか。カーネマンは、2003 年の論文で、フレデリックという研究者が使ったこの問いを紹介しています。ほとんど誰もが、まず「10 セント」と答えたくなった、と報告します。1 ドル 10 セントが、1 ドルと 10 セントに自然に分かれ、10 セントがだいたいそれらしい大きさだからです。けれど、ボールが 10 セントならバットは 1 ドル 10 セントで、合わせると 1 ドル 20 セントになります（正しくは 5 セント）。それでも、プリンストン大学の学生の 50%、ミシガン大学の学生の 56% が、誤った答えを出しました。カーネマンは、このやさしい問いでの誤りの多さは、努力の要らない連想の考えが出した答えが、どれほど軽くしか見張られていないかを示す、と書いています。

カーネマンは、2002 年のノーベル賞の講演をもとにしたこの論文で、トヴェルスキーとの研究を、サイモンの限定合理性の「地図」を作る試みと位置づけました。合理的な行為者のモデルは、二人の出発点であり、確かめる仮説（帰無仮説）の主な出どころだった、とも書いています。人の判断と選択が、そのモデルの描く最適なものからどうずれるかを調べることで、地図を作ろうとしたのです。そして、大半の判断と大半の選択は直観でなされ、直観を支配する規則はおおむね知覚の規則に似ている、と書きます。カーネマンは、キース・スタノヴィッチとリチャード・ウェストが 2000 年に出した名前を借りて、二つの働きを System 1 と System 2 と呼びました。System 1 の働きは、速く、自動的で、努力が要らず、連想によるもので、しばしば情動を帯びます。System 2 の働きは、より遅く、一つずつ進み、努力が要り、意図して制御されます。カーネマンは、System 2 の見張りはふだんゆるい、と書いています。また、意思決定の分析で、信念と選好を分けて扱う伝統は、心理学的に現実的でない、とも書いています。

この二つの働きという見方には、同じ分野の中から批判が出ています。心理学者のジョナサン・エヴァンズは、2008 年の総説で、二つのシステムがあるという一般の理論は、今のところ単純すぎ、誤解を招く、と書きました。エヴァンズは、二つの「システム」でなく、二つの種類の「過程」と呼ぶほうがよいとし、容量に限りのある作業記憶に頼るかどうかで分ける案を出しています。スタノヴィッチとウェストは、もともと、規範の答えと人の答えのずれをすぐに非合理と呼ばず、四つの別の解釈（うっかりした誤り・計算の力の限り・実験者が当てた規範の誤り・課題の受け取り方の違い）を調べ、人による違いからこのずれを見ていました。

ギゲレンツァーは、それより前から、近道の判断とバイアスの研究を批判していました。カーネマンとトヴェルスキーは、1996 年の論文でその批判に答え、自分たちが言っていない立場を帰されていると書きました。頻度の形で問うことについては、いくつかの錯覚が、ときに減ることはあっても、消えるのではない、と書いています。ギゲレンツァーは、同じ号の再答で、争点は研究の進め方だとしました。いわゆる認知の錯覚を診断するのに、問いの中身を見ずに確率の規則を当てる狭い規範を使っていること、「代表性」のような一語の名札が、過程の説明の代わりになっていること、を挙げます。そして、いつ、なぜ錯覚が出たり消えたりするかを予測する、細かい過程のモデルを求めました。章「[十分によいところで、探すのを止める](#dm-simon)」で見た生態学的合理性は、このギゲレンツァーの側から出てきた見方です。

<details><summary>詳しく — 原文の鍵の文</summary>

<div class="tablefit cols-2">

| 項目 | 書かれていること |
|---|---|
| 限定合理性の地図 | 「Our research attempted to obtain a map of bounded rationality」（カーネマン 2003、p.1449）<br>訳：私たちの研究は、限定合理性の地図を得ようとした |
| 帰無仮説の出どころ | 「The rational-agent model was our starting point and the main source of our null hypotheses」（カーネマン 2003、p.1449）<br>訳：合理的な行為者のモデルは、私たちの出発点であり、帰無仮説の主な出どころだった |
| バットとボール | 「A bat and a ball cost $1.10 in total. The bat costs $1 more than the ball. How much does the ball cost?」（カーネマン 2003、p.1450。フレデリックの問い）<br>訳：バットとボールは合わせて 1 ドル 10 セント。バットはボールより 1 ドル高い。ボールはいくらか。プリンストン大学の学生の 50%（47/93）、ミシガン大学の学生の 56%（164/293）が誤った答えを出した |
| 直観で決める | 「most judgments and most choices are made intuitively」（カーネマン 2003、p.1450）<br>訳：大半の判断と大半の選択は直観でなされる |
| 二つの働き | 「The operations of System 1 are fast, automatic, effortless, associative, and often emotionally charged」（カーネマン 2003、p.1451）<br>訳：System 1 の働きは、速く、自動的で、努力が要らず、連想によるもので、しばしば情動を帯びる |
| 単純すぎる | 「close inspection of the evidence suggests that generic dual-system theory is currently oversimplified and misleading」（エヴァンズ 2008、p.270）<br>訳：証拠をよく見ると、一般の二システム論は、今のところ単純すぎ、誤解を招く |
| 曖昧な名札 | 「one-word-labels such as representativeness that seem to be traded as explanations」（ギゲレンツァー 1996、p.594）<br>訳：代表性のような一語の名札が、説明として取り引きされているように見える |
| 減るが、消えない | 「some cognitive illusions (not all) are sometimes reduced (not made to disappear) in judgments of frequency」（カーネマンとトヴェルスキー 1996、p.589）<br>訳：頻度の判断では、いくつかの認知の錯覚が（すべてではない）、ときに減る（消えるのではない） |

</div>

System 1・System 2 の名の出どころは、文献によって書き方が違います。カーネマン（2003）はスタノヴィッチとウェスト（2000）とし、エヴァンズ（2008）は、カーネマンとフレデリック（2002）と、スタノヴィッチ（1999）を挙げています。

</details>

<details><summary>出典</summary>

出典：[Kahneman, D. (2003)](https://doi.org/10.1257/000282803322655392) "Maps of Bounded Rationality: Psychology for Behavioral Economics", *American Economic Review* 93(5), 1449–1475（2002 年のノーベル賞の講演の改訂版。[カーネマンのプリンストン大学の頁の写しの Wayback の記録](https://web.archive.org/web/20240312165332/https://kahneman.scholar.princeton.edu/sites/g/files/toruqf3831/files/kahneman/files/maps_bounded_rationality_dk_2003.pdf)で本文照合済。pp.1449–1451・1470）。[Evans, J. St. B. T. (2008)](https://doi.org/10.1146/annurev.psych.59.103006.093629) "Dual-Processing Accounts of Reasoning, Judgment, and Social Cognition", *Annual Review of Psychology* 59, 255–278（[アルバータ大学の授業の頁に置かれた誌面の写しの Wayback の記録](https://web.archive.org/web/20260528093008id_/https://sites.ualberta.ca/~francisp/Phil488/EvansDualProcessing2008.pdf)で本文照合済。授業用の写しで、権利は確かめていない。pp.256・270）。[Stanovich & West (2000)](https://doi.org/10.1017/S0140525X00003435) "Individual differences in reasoning: Implications for the rationality debate?", *Behavioral and Brain Sciences* 23(5), 645–665（[カリフォルニア大学サンディエゴ校の研究者の頁に置かれた誌面の写しの Wayback の記録](https://web.archive.org/web/20260319030228id_/https://pages.ucsd.edu/~mckenzie/StanovichBBS.pdf)で本文照合済。授業用の写しで、権利は確かめていない。pp.645・658）。[Gigerenzer, G. (1996)](https://doi.org/10.1037/0033-295X.103.3.592) "On narrow norms and vague heuristics: A reply to Kahneman and Tversky (1996)", *Psychological Review* 103(3), 592–596（[マックス・プランク協会の機関リポジトリの PDF の Wayback の記録](https://web.archive.org/web/20250113030527id_/https://pure.mpg.de/rest/items/item_2547850/component/file_2561571/content)で本文照合済。pp.592–594）。[Kahneman & Tversky (1996)](https://doi.org/10.1037/0033-295X.103.3.582) "On the reality of cognitive illusions", *Psychological Review* 103(3), 582–591（[カリフォルニア大学サンディエゴ校の研究者の頁に置かれた誌面の写しの Wayback の記録](https://web.archive.org/web/20061215203329id_/http://psy.ucsd.edu:80/~mckenzie/KahnemanTversky1996PsychRev.pdf)で本文照合済。授業用の写しで、権利は確かめていない。pp.582・589）。訳は Claude。

</details>

## 比べずに決める、現場の決め方

<a id="dm-klein"></a>時間に追われる現場で、慣れた人は、いくつもの案を素早く比べて、いちばんよい案を選んでいるのでしょうか。心理学者のゲイリー・クラインらは、1985 年に、アメリカの消防の指揮官たちに聞き取りをしました。燃えている建物を前に、決めることのほとんどを一分足らずで決めた、と振り返る人たちです。経験の平均が 23 年の指揮官 26 人から、難しかった出来事を選んでもらい、156 の決定の場面を聞きました。選択肢が二つ以上挙がったのは 28 の場面だけで、選択肢を比べたと答えたのは 16 の場面でした。80% を超える場面で、指揮官は、経験から、目の前の状況を見覚えのある型の一つだとじかに見分け、その型に合う一つの行動を取っていました。聞き取りで念入りに確かめても、指揮官たちは、ほかの選択肢に気づいていなかった、とはっきり答えました。報告書は、だから彼らは、自分が決定をしていると感じていなかった、と書いています。実験室で調べられてきた、幾つかの選択肢から一つを意識して選ぶ決め方の例は、ほとんど見つからなかった、と報告書は書いています。ただし、一週間続いた石油のポンプ場の火災では、報告書の本文によれば、決定のおよそ 59% が意識して比べる決め方で、そのほとんどが集団での相談でした（同じ報告書の表では、この火災の 22 の決定のうち 8）。

クラインは、ここから、認識主導の意思決定（recognition-primed decision）のモデルを組み立てました。状況をある型として見分けると、もっともな目標、大事な手がかり、次に起こりそうなこと、ふつう取る行動の四つが一緒に見えてきます。そこから最初の一案が出て、時間があれば、その案を頭の中で動かしてみます。うまくいきそうになければ、案を直すか、次の案に移ります。案どうしを比べるのでなく、一つずつ確かめ、いちばんよい案でなく、使える案を探す決め方です。クラインは、決定は状況の見分け方によって呼び起こされるが、見分けるだけで決まり切るのではない、と書いています。そして、最善の決め方があると言っているのではなく、見分けるやり方にも分析するやり方にも、それぞれの働きがある、と断っています。
<!--UML:constraint 最善の決め方があると読まない-->

クラインのこの章が入った 1993 年の本『Decision Making in Action』で、ジュディス・オラサヌとテリー・コノリーは、従来の研究が、力のほとんどを、意思決定の一部分に注いできた、と書きました。二人はそれを「決定の出来事」と呼びます。決める人が、決まった選択肢の集まりを見渡し、結果を量って選ぶ場面です。自然な場面では、決めることそれ自体は目的でなく、たいてい、もっと広い目標を果たす手段だ、とも書いています。この流れは、自然主義的意思決定と呼ばれています。

経験から見分ける決め方は、いつも当たるのでしょうか。カーネマンとクラインは、2009 年に、二人の考えがどこまで重なるかを一緒に書きました。熟練した直観が育つには、手がかりと結果のあいだに安定した関係がある、十分に規則的な環境と、その手がかりを学ぶ十分な練習の機会の、二つが要る、と結論しています。二人は、医療と消防を、かなり規則的な環境の例に挙げます。建物が崩れそうだという手がかりは早くからありそうなので、建物についての経験ある指揮官の直観は信じる理由があります。一方、個々の株の先の値段の予測と、政治の出来事の長い先の予測は、よい近似で言えば、規則性がゼロの環境でなされている、と書いています。株の値動きを当てる公開の手がかりがあれば、値段にもう入っているからです。そして、本人が感じる自信の強さは、判断が当たっているかどうかの、当てになる印ではない、と書いています。二人は、直観の定義として、サイモンの 1992 年の文を引いています。状況が手がかりを出し、その手がかりが専門家に記憶の中の情報への入口を与える。直観とは、認識以上でも以下でもない、という文です。

<details><summary>詳しく — 原文の鍵の文と、意思決定の定義の言い直し</summary>

<div class="tablefit cols-2">

| 項目 | 書かれていること |
|---|---|
| 比べた場面の少なさ | 「In an analysis of 156 decision points, we found that in only 28 was more than one option even identified. In only 16 did the FGC report doing any relative evaluation」（クラインら 1988、p.17）<br>訳：156 の決定点のうち、選択肢が二つ以上挙がったのは 28 だけで、指揮官が比べたと言ったのは 16 だけだった |
| 決定をしていると感じない | 「the FGCs were clear that they were not aware of other options. That is why they did not feel that they were making decisions.」（クラインら 1988、p.12）<br>訳：指揮官たちは、ほかの選択肢に気づいていなかったとはっきり言った。だから、彼らは決定をしていると感じていなかった |
| 実験室の型は、ほとんど無い | 「we found virtually no instances of the standard laboratory paradigm for decision making: conscious and deliberate selection of one alternative from several」（クラインら 1988、p.11）<br>訳：意思決定の実験室の標準の型、つまり幾つかの選択肢から一つを意識して熟慮して選ぶことの例は、ほとんど見つからなかった |
| 呼び起こされる決定 | 「the decision is primed by the way the situation is recognized and not completely determined by that recognition」（クライン 1993、p.140）<br>訳：決定は、状況がどう見分けられるかによって呼び起こされるが、その見分けだけで決まり切るのではない |
| 最善の決め方は無い | 「I am not proposing that there is a best decision strategy. Both recognitional and analytical approaches have their functions.」（クライン 1993、p.146）<br>訳：最善の決め方がある、と言っているのではない。見分けるやり方にも分析するやり方にも、それぞれの働きがある |
| 手段としての決定 | 「In natural settings, making a decision is not an end in itself. Usually it is a means to achieving a broader goal.」（オラサヌとコノリー 1993、p.6）<br>訳：自然な場面では、決めることそれ自体は目的ではない。たいてい、もっと広い目標を果たす手段である |
| 二つの条件 | 「Two conditions must be satisfied for skilled intuition to develop: an environment of sufficiently high validity and adequate opportunity to practice the skill.」（カーネマンとクライン 2009、p.520）<br>訳：熟練した直観が育つには二つの条件が要る。十分に妥当性の高い環境と、その技を練習する十分な機会である |
| 規則性がゼロの環境 | 「To a good approximation, predictions of the future value of individual stocks and long-term forecasts of political events are made in a zero-validity environment.」（カーネマンとクライン 2009、p.524）<br>訳：よい近似で言えば、個々の株の先の値打ちの予測と、政治の出来事の長い先の予測は、妥当性がゼロの環境でなされている |
| 直観は認識 | 「Intuition is nothing more and nothing less than recognition.」（サイモン 1992、p.155）<br>訳：直観とは、認識以上でも以下でもない |

</div>

同じ本で、ラーナン・リプシッツは、行為の決定は伝統的に選択肢の中から選ぶことと定義されてきた、と書いたうえで、決定を「R だから A をせよ」という形の、行為の論拠を実行することと定義してみよう、と提案しています（1993、pp.172・180）。オラサヌとコノリーは、自然な場面の決定の特徴を八つ挙げていますが、この八つは厳密な定義には届かない、と自分で断っています（1993、pp.7・10）。クラインは、分析するやり方が使われやすい場面として、データが抽象的なとき、組み合わせが多いとき、利害が割れるとき、選んだ行動の正当化を強く求められるときを挙げています（1993、p.146）。

</details>

<details><summary>出典</summary>

出典：[Klein, Calderwood & Clinton-Cirocco (1988)](https://doi.org/10.21236/ADA199492) *Rapid Decision Making on the Fire Ground*, ARI Technical Report 796, U.S. Army Research Institute（[公的機関 DTIC の PDF の Wayback の記録](https://web.archive.org/web/20240216151226/https://apps.dtic.mil/sti/pdfs/ADA199492.pdf)で本文照合済。公開の許しつきの報告書。要旨の頁・pp.11–13・17–19）。Klein, G. A. (1993) "A recognition-primed decision (RPD) model of rapid decision making"（pp.138–147）、Orasanu, J. & Connolly, T. (1993) "The reinvention of decision making"（pp.3–20）、Lipshitz, R. (1993) "Decision making as argument-driven action"（pp.172–181）、いずれも Klein, Orasanu, Calderwood & Zsambok 編 *Decision Making in Action: Models and Methods*, Ablex（[編者クラインの会社 ShadowBox のサイトに置かれた本の PDF](https://www.shadowboxtraining.com/wp-content/uploads/2024/09/Klein-et-al-1993-Decision-Making-in-Action-Models-and-Methods.pdf)で本文照合済）。[Kahneman & Klein (2009)](https://doi.org/10.1037/a0016755) "Conditions for intuitive expertise: A failure to disagree", *American Psychologist* 64(6), 515–526（[リュブリャナ大学のサイトに置かれた誌面の写し](https://www.pef.uni-lj.si/wp-content/uploads/2026/05/Kahneman_Klein_2009_Conditions-for-Intuitive-Expertise_A-Failure-to-disagree_Am_Psi.pdf)で本文照合済。権利は確かめていない。pp.515–516・519–520・523–525）。[Simon, H. A. (1992)](https://doi.org/10.1111/j.1467-9280.1992.tb00017.x) "What is an 'explanation' of behavior?", *Psychological Science* 3(3), 150–161（[カリフォルニア州立大学ロングビーチ校の授業の頁の誌面の写しの Wayback の記録](https://web.archive.org/web/20220326165500/https://home.csulb.edu/~cwallis/382/readings/482/simon%20What%20is.pdf)で、p.155 の段を本文照合済。授業用の写しで、権利は確かめていない）。訳は Claude。

</details>

## 感情と体は、決め方を助けるか

<a id="dm-emotion"></a>感情を抑えて冷静に考えれば、よい決定ができるのでしょうか。神経科学者のアントニオ・ダマシオは、脳を損ねた人の観察から、この問いに別の見方を出しました。1996 年の論文で、前頭葉の腹内側という所を損ねた患者たちについて書いています。知能も、言葉も、基本的な作業記憶も、社会についての知識も保たれているのに、暮らしと人づきあいの場での決め方が損なわれ、同時に、感情と感じも損なわれていました。ダマシオは、同じ論文で、体の印の仮説をこうまとめています。ある選択肢を思い浮かべたとき、その結果と過去に結びついた体の状態（実際の体の反応か、脳の中のその写し）の信号が呼び起こされます。その信号が、選択肢の空間を、論理に基づく損得の分析で扱える大きさに絞るのを助ける、という仮説です。信号は意識されることも、意識されないこともあります。印が無いと、選択肢と結果はほぼ等しくなり、決め方は遅く、誤りやすくなる、とダマシオは書いています。

この仮説を支える実験として知られるのが、アイオワ・ギャンブル課題です。参加者は、四つの山からカードを一枚ずつ引いていきます。二つの山は一枚ごとの儲けが大きいが、ときに大きな罰があり、続けると損をします。ほかの二つの山は儲けが小さいが罰も小さく、続けると得をします。ベカラやダマシオらは、2005 年の文章で、自分たちの 1997 年の実験をこう記しています。健康な人は、危ない山から引こうと思案するとき、選ぶ前から皮膚の電気の反応を出しはじめ、状況を十分に意識して知る前に得な山を好みはじめた。腹内側を損ねた患者には、その反応が出なかった。

この実験の読みには、強い反論が出ました。ティアゴ・マイアとジェイムズ・マクレランドは 2004 年に、参加者に何を知っているかを細かく問うと、参加者は得な方略を、得な振る舞いよりも確かに言えていた、と報告しました。無意識の体の印を持ち出す必要はない、と書いています。ベカラやダマシオらは 2005 年に、仮説の芯は、知識の無いところで無意識が決めることでなく、感情に結びついた信号が、意識されなくても認知の働きを助けることだ、と応えました。仮説の主な証拠は課題でなく、知能は保たれ感情が損なわれた患者の研究だ、とも書いています。バーナビー・ダンらは、2006 年の総説で、課題の初めに無意識の印が決定を調整するという主張を、もう自信をもって支持できない、と書いています。そのうえで、どの留保も仮説を反証するものではなく、支えるには別の証拠を集める必要があることを示すだけだ、とまとめています。

心理学と行動経済学でも、感情を意思決定の説明に入れる論が出ました。ジョージ・ローウェンスタインらは 2001 年に、リスクへの感情の反応は、同じリスクの認知の評価とは決め手が違うので、食い違いうる、と書きました。二つが食い違ったときには、恐れや不安のような、その場で体に起こる反応の側が、しばしば行動を動かす、という仮説です。ローウェンスタインらは、そうして感情に動かされた行動は、適応的に見えないことが多いと書き、例を挙げています。車が横滑りしたとき、恐れは、滑る向きにハンドルを切る代わりに、ブレーキを踏み込ませる、という例です。ポール・スロヴィックらは、2005 年の論文で、良いか悪いかの感じに頼ることを「感じの近道」と呼び、このモデルでは、感じがリスクと便益の判断に先立ち、それを方向づける、と書きました。感じは合理的な行為に欠かせないが、感じの近道に頼ると誤ることもある、とも書いています。ジェニファー・ラーナーらは 2015 年の総説で、35 年ほどの研究をまとめ、感情は、強く、広く、予測でき、時に害し時に益する、意思決定の駆動力だ、と結論しています。

<details><summary>詳しく — 原文の鍵の文と、反論のやりとり</summary>

<div class="tablefit cols-2">

| 項目 | 書かれていること |
|---|---|
| 空間を絞る | 「somatic markers normally help constrain the decision-making space by making that space manageable for logic-based, cost-benefit analyses」（ダマシオ 1996、p.1415）<br>訳：体の印は、ふつう、意思決定の空間を、論理に基づく損得の分析で扱える大きさにすることで、絞るのを助ける |
| 印が無いと | 「In the absence of a somatic marker, options and outcomes become virtually equalized」（ダマシオ 1996、p.1415）<br>訳：体の印が無いと、選択肢と結果はほぼ等しくなる |
| 感じなしの決定 | ダマシオは、日々の決定のうちいくつもは間違いなく感じなしに進む、と書き、それは体の状態が起きていないことでなく、注意が向いていないだけだ、と続けます（1996、p.1416） |
| 印は要らない | 「there is no need to appeal to nonconscious somatic markers」（マイアとマクレランド 2004、p.16075）<br>訳：無意識の体の印を持ち出す必要はない |
| 仮説の芯 | 「emotion-related signals assist cognitive processes even when they are non-conscious」（ベカラら 2005、p.159）<br>訳：感情に結びついた信号は、意識されないときでも、認知の働きを助ける |
| 反証ではない | 「none of these reservations falsify the SMH; they just suggest that other sources of evidence need to be gathered to support it」（ダンら 2006、原稿 p.57）<br>訳：これらの留保のどれも仮説を反証しない。支えるには別の証拠を集める必要がある、と示すだけだ |
| ブレーキを踏む | 「Fear causes us to slam on the brakes instead of steering into the skid」（ローウェンスタインら 2001、写しの 5/44 頁）<br>訳：恐れは、横滑りの向きにハンドルを切る代わりに、ブレーキを踏み込ませる |
| 判断に先立つ感じ | 「affect comes prior to, and directs, judgments of risk and benefit」（スロヴィックら 2005、原稿 p.8）<br>訳：感じは、リスクと便益の判断に先立ち、それを方向づける |
| 駆動力 | 「emotions constitute potent, pervasive, predictable, sometimes harmful and sometimes beneficial drivers of decision making」（ラーナーら 2015、p.33.1）<br>訳：感情は、強く、広く、予測でき、時に害し時に益する、意思決定の駆動力である |

</div>

ダマシオは、この論文では腹内側以外を損ねた患者の状態は扱わず、この仮説を前頭前野の働きの一般の理論と見るべきではない、と断っています（1996、p.1414）。マイアとマクレランドは、参加者が選ぶ時点で、意識の形で持っていた知識に実際に基づいて振る舞ったのかは開いた問いのままだ、とも書いています（2004、p.16079）。

ローウェンスタインらは、自分たちの図で「決定」の語をわざと「行動」に置き換えています。パニックで急ブレーキを踏むことや、広場恐怖の人が家を出られないことは、ふつうの意味での決定に見えないから、と書いています（写しの 7/44 頁）。ラーナーらは、目の前の決定から生じる感情（投資を選ぶときの、損をする恐れなど）と、関係のない所から持ち越される感情を分けています（pp.33.4–33.5）。

</details>

<details><summary>出典</summary>

出典：[Damasio, A. R. (1996)](https://doi.org/10.1098/rstb.1996.0125) "The somatic marker hypothesis and the possible functions of the prefrontal cortex", *Philosophical Transactions of the Royal Society B* 351, 1413–1420（出版社の版の Wayback の記録で本文照合済。pp.1413–1418。課題の手順は pp.1417–1418 の記述による）。[Maia & McClelland (2004)](https://doi.org/10.1073/pnas.0406666101) "A reexamination of the evidence for the somatic marker hypothesis: What participants really know in the Iowa gambling task", *PNAS* 101(45), 16075–16080（[出版社の版の Wayback の記録](https://web.archive.org/web/20231017013253/https://www.pnas.org/doi/pdf/10.1073/pnas.0406666101)で本文照合済。pp.16075・16079）。Bechara, Damasio, Tranel & Damasio (2005) "The Iowa Gambling Task and the somatic marker hypothesis: some questions and answers", *Trends in Cognitive Sciences* 9(4), 159–162（[マクレランドのスタンフォード大学の頁に置かれた出版社の組版](https://stanford.edu/~jlmcc/papers/BecharaEtAl05_TiCS.pdf)で本文照合済。pp.159–162。健康な人の皮膚の電気の反応は、1997 年の実験を著者らが記した Box 1 による）。[Dunn, Dalgleish & Lawrence (2006)](https://doi.org/10.1016/j.neubiorev.2005.07.001) "The somatic marker hypothesis: A critical evaluation", *Neuroscience & Biobehavioral Reviews* 30(2), 239–271（[著者ダルグリーシュのケンブリッジの研究所の頁の著者稿](https://www.mrc-cbu.cam.ac.uk/personal/tim.dalgleish/dunnsmhreview.pdf)で本文照合済。頁は原稿の番号。pp.2・17・57）。[Loewenstein, Weber, Hsee & Welch (2001)](https://doi.org/10.1037/0033-2909.127.2.267) "Risk as feelings", *Psychological Bulletin* 127(2), 267–286（[コロンビア大学ビジネススクールの研究所の写しの Wayback の記録](https://web.archive.org/web/20240410233305/https://business.columbia.edu/sites/default/files-efs/imce-uploads/CDS/Risk%20as%20Feelings.PDF)で本文照合済。頁は写しの番号）。Slovic, Peters, Finucane & MacGregor (2005) "Affect, risk, and decision making", *Health Psychology* 24(4S)（[オレゴン大学の機関リポジトリの著者稿の Wayback の記録](https://web.archive.org/web/20220123051411/https://scholarsbank.uoregon.edu/xmlui/bitstream/handle/1794/22607/Slovic_538.pdf)で本文照合済。頁は原稿の番号。pp.3・6・8・12）。[Lerner, Li, Valdesolo & Kassam (2015)](https://doi.org/10.1146/annurev-psych-010213-115043) "Emotion and decision making", *Annual Review of Psychology* 66, 799–823（[著者ラーナーのハーバード大学の頁の版の Wayback の記録](https://web.archive.org/web/20170812171758/http://scholar.harvard.edu/files/jenniferlerner/files/annual_review_emotion_and_decision_making_combined.pdf)で本文照合済。頁は早期公開の番号。pp.33.1–33.5）。訳は Claude。

</details>

<!--PART:第三部|組織の中で、決定はどう生まれるか-->

## 同じ決定を、三つの見方で説明する

<a id="dm-allison"></a>国が何かを決めたというニュースは、「アメリカは〜を選んだ」のように、国を一人の人のように書きます。その国が目的を持ち、損得を比べて選んだ、と読めます。政治学者のグレアム・アリソンは、1962 年のキューバのミサイル危機を例に、この読み方を問いました。アリソンは、ソ連がキューバにミサイルを置いたのに対して、アメリカが海の上でキューバへ攻撃用の兵器を運ぶ船を止める封鎖で応えた決定を、三つの見方（模型）で説明し直しています。

1968 年に RAND から出した論文で、アリソンは、政府の政策をつくる者は、合理的で単一の意思決定者ではなく、大きな組織と政治の担い手の寄せ集めだ、と書きます。一つめの合理的政策の模型は、政府を一人の合理的な選び手と見て、行為を目的に照らした選択として説明します。二つめの組織過程の模型は、選択と見えるものを、決まった行動の型に従って働く大きな組織の出力として説明します。三つめの官僚政治の模型は、起きたことを、選択とも出力とも見ず、政府の中の担い手どうしの、重なり合う駆け引きの帰結として説明します。三つめの見方で読むと、ケネディが 10 月 22 日に世界に発表した決定は、誤認・誤った伝達・誤った情報・駆け引き・押し引きの混ざりあいから出てきたものになる、とアリソンは書いています。

アリソンは、三つの模型は互いに排他的ではないが、ほとんどの分析者は主に一つの模型で考えていて、どの模型を使うかで説明が変わる、と書いています。
<!--UML:constraint 三つの模型を、排し合うものと読まない-->
<details><summary>詳しく — 原文の鍵の文</summary>

<div class="tablefit cols-2">

| 項目 | 書かれていること |
|---|---|
| 寄せ集め | 「the maker of governmental policy is not a rational, unitary decisionmaker but rather a conglomerate of large organizations and political actors」（p.2）<br>訳：政府の政策をつくる者は、合理的で単一の意思決定者ではなく、大きな組織と政治の担い手の寄せ集めである |
| 組織の出力 | 「what the rational policy model analyst categorizes as "acts" and "choices" are instead outputs of large organizations functioning according to standard patterns of behavior」（p.3）<br>訳：合理的政策の模型が「行為」「選択」と分類するものは、実は、標準の行動の型に従って働く大きな組織の出力である |
| 駆け引きの帰結 | 起きたことを「neither as choices nor as outputs」、政府の中で階層に並んだ担い手どうしの、重なり合う駆け引きのゲームの帰結として見ます（p.3） |
| どの模型か | 「Which model an analyst employs does make a difference.」（p.56）<br>訳：分析者がどの模型を使うかで、違いが出る |
| 封鎖の決定 | 「the decision which Kennedy announced to the world on Tuesday evening, October 22, emerged -- part resultant and part result, a melange of misperception, miscommunication, misinformation, bargaining, pulling, hauling, and spurring」（p.55）<br>訳：10 月 22 日の火曜の夜にケネディが世界に発表した決定は、一部は合成の結果、一部は狙った結果として、誤認・誤った伝達・誤った情報・駆け引き・押し引きの混ざりあいから出てきた（1962 年 10 月 22 日は月曜。曜日は原文のまま） |

</div>

</details>

<details><summary>出典</summary>

出典：Allison, G. T. (1968) *Conceptual Models and the Cuban Missile Crisis: Rational Policy, Organization Process, and Bureaucratic Politics*, RAND P-3919（[Wayback に残った RAND の PDF](https://web.archive.org/web/20130309221704/http://www.rand.org/content/dam/rand/pubs/papers/2008/P3919.pdf)を頁の画像で読み、本文照合済。pp.2–3・55–56。三つの模型の名は題による）。同じ主題名（副題なし）の論文が [*American Political Science Review* 63(3), 1969](https://doi.org/10.2307/1954423) に載っている（語や頁が違いうるので、このページは 1968 年の版として引く）。訳は Claude。

</details>

## 問題と解が、別々に流れている組織

<a id="dm-garbage"></a>会議で何かが決まるとき、まず問題があり、次に解決策が比べられ、最後にいちばんよい案に決まる、という順を思い描くことが多いでしょう。マイケル・コーエン、ジェイムズ・マーチ、ヨハン・オルセンは、1972 年の論文で、大学の研究をもとに、別の描き方を出しました。三人は、選好がはっきりせず、手段がよく分からず、参加する人が出入りする組織を「組織化された無秩序」と呼びます。そうした組織は、選好に基づいて行動するより、行動を通して選好を見つけていく、と書きます。この見方からは、組織は、問題を探す選択、表に出る場を探す論点と感情、答えになれる論点を探す解、仕事を探す意思決定者の、集まりとして見えます。

ゴミ箱という名は、次の見立てから来ています。三人は、選択の機会を、参加者が、問題と解を生まれるそばから投げ込むゴミ箱と見ることができる、と書きました。一つの箱の中身は、どんな箱があるか、箱にどんな札が付いているか、そのとき何が生まれているか、などで決まります。三人は、決定を、問題・解・参加者・選択の機会という、相対的に独立したいくつかの流れの帰結、あるいはその解釈として描きました。そして、それを計算機のシミュレーションに移しました。決定の決まり方は三つに分けられます。問題を解いて決まる（解決）、問題が付く前に決まってしまう（見過ごし）、問題がほかの選択の機会へ移ったあとで決まる（逃避）。シミュレーションでは、逃避がきびしく限られる条件と、負荷の軽い一部の条件を除いて、問題を解いて決まる形がいちばん多いわけではありませんでした。重要な選択ほど見過ごしと逃避で決まりやすい、という結果も出ています。

三人は、この過程は、合理的な選択の規範の模型で測ると病的に見えるが、その物差しはふさわしくない、と書いています。結びでは、ゴミ箱の過程が問題をうまく解かないことははっきりしている、と認めます。そのうえで、目標が曖昧で対立があり、問題がよく分からないまま出入りし、決める人がほかのことに気を取られている組織でも、この過程は、選ぶことと、問題が解かれることを可能にする、と書いています。のちにグイド・フィオレッティとアレッサンドロ・ロミは、このモデルを作り直し、主な結果を確かめつつ、一部は 1972 年の計算の作り方から出たものだと書きました。

<details><summary>詳しく — 原文の鍵の文</summary>

<div class="tablefit cols-2">

| 項目 | 書かれていること |
|---|---|
| 行動を通して選好を見つける | 組織化された無秩序は「discovers preferences through action more than it acts on the basis of preferences」（p.1）<br>訳：選好に基づいて行動するより、行動を通して選好を見つける |
| 組織とは | 「an organization is a collection of choices looking for problems, issues and feelings looking for decision situations in which they might be aired, solutions looking for issues to which they might be the answer, and decision makers looking for work」（p.2）<br>訳：組織は、問題を探す選択、表に出る場を探す論点と感情、答えになれる論点を探す解、仕事を探す意思決定者の寄せ集めである |
| ゴミ箱 | 「one can view a choice opportunity as a garbage can into which various kinds of problems and solutions are dumped by participants as they are generated」（p.2）<br>訳：選択の機会を、参加者が、さまざまな問題と解を生まれるそばから投げ込むゴミ箱と見ることができる |
| 決定とは | 「a decision is an outcome or interpretation of several relatively independent streams within an organization」（pp.2–3）<br>訳：決定は、組織の中のいくつかの相対的に独立した流れの帰結、あるいはその解釈である |
| 解決は最も多い形でない | 「resolution of problems as a style for making decisions is not the most common style, except under conditions where flight is severely restricted (for instance, specialized access) or a few conditions under light load」（p.9）<br>訳：問題を解決することは、逃避がきびしく限られる条件（たとえば、各問題が一つの選択の機会にしか入れない構造）と、負荷の軽い一部の条件を除いて、決定のしかたとして最も多いものではない |
| 物差しが合わない | 「Measured against a conventional normative model of rational choice, the garbage can process does appear pathological, but such standards are not really appropriate.」（p.16）<br>訳：通常の合理的選択の規範の模型で測ると、ゴミ箱の過程は病的に見えるが、その物差しはふさわしくない |
| 選ぶことを可能にする | 「It is clear that the garbage can process does not resolve problems well. But it does enable choices to be made and problems resolved, even when the organization is plagued with goal ambiguity and conflict」（p.16）<br>訳：ゴミ箱の過程が問題をうまく解かないことははっきりしている。けれど、組織が目標の曖昧さと対立に悩まされているときでも、選択がなされ、問題が解かれることを可能にする |

</div>

</details>

<details><summary>出典</summary>

出典：Cohen, M. D., March, J. G. & Olsen, J. P. (1972) "A Garbage Can Model of Organizational Choice", *Administrative Science Quarterly* 17(1), 1–25（[JSTOR 2392088](https://www.jstor.org/stable/2392088)。[トレント大学の授業の頁に置かれた誌面の写し](https://innovation.disi.unitn.it/ibict/2019/readings/suggested/05%20March%20%E2%80%94%20Garbage%20Can%20Decisions.pdf)で本文照合済。授業用の写しで、権利は確かめていない。pp.1–3・8–11・16）。Fioretti, G. & Lomi, A. (2008) "An Agent-Based Representation of the Garbage Can Model of Organizational Choice", *Journal of Artificial Societies and Social Simulation* 11(1), 1（[誌の公開版](https://www.jasss.org/11/1/1.html)で本文照合済）。訳は Claude。

</details>

## 選ぶことの前と、外にあるもの

<a id="dm-beyond"></a>決定がうまくいかなかったとき、選択肢の比べ方がまずかったのでは、と振り返ることがあります。この章の三つの研究は、比べる一瞬より前と外に目を向けました。ミンツバーグらは、1976 年の論文で、組織に入った学生のチームが、関わった人たちに、決定のあとか過程の終わり近くに聞き取って組み立て直した、25 の戦略的な決定の過程を分析しました。前もって決まった手順の無い、構造化されていない決定です。そうした決定にも、識別・展開・選択の三つの位相があることを示しました。ただし、位相を描き分けることには筋があるが、位相のあいだに単純な順を置くことには筋がない、と書いています。この論文が決定を「行為への特定の約束」と定義したことは、章「[意思決定という語は、何を指してきたか](#dm-words)」で見ました。

ジェイムズ・マーチとヨハン・オルセンは、結果を見積もって選ぶ見方と並べて、もう一つの行為のしかたを置きました。結果の論理では、人は、選択肢は何か、自分は何を大事にするか、選択肢はそれにどんな結果をもたらすかを問い、いちばんよいものを選びます。適切さの論理では、人は、これはどんな状況か、私はどんな者か、私のような者はこういう状況で何をするか、の三つの問いに答えて行為します。二人は、適切だとされる規則が、技術上の効率や道徳上の受け入れられやすさを保証するわけではない、と断っています。二人は 2004 年の作業論文で、どちらか一方を他方の特殊な場合とみなす扱いを、論理の違いを打ち消すので満足のいくものでない、と書いています。そして、より見込みのある道かもしれないとして、何をすべきかの示し方のはっきりさで論理を分け、はっきりした論理のほうが、はっきりしない論理を押さえて行為を導く、という仮説を出しています。

カール・ワイクは、1993 年の論文で、組織の分析の多くは意思決定に始まり意思決定に終わるが、その正統への不満が高まっている、と書きました。ワイクが分析したのは、1949 年にアメリカのマン渓谷で起きた山火事です。降下した消防隊などのうち 13 人が亡くなりました。隊長は、道具を捨てろと叫び、続けて自分で火を放って、その焼け跡に伏せろと命じました。誰も従いませんでした。ワイクは、道具を捨てたら隊員たちは何者になるのか、と問いを立てています。ワイクは、組織は意思決定が上手でも、意味づけ（センスメイキング）が足りないとつまずく、と書きます。意思決定の世界は、無知を取り除こうとする、はっきりした問いとはっきりした答えでできている。意味づけの世界は、混乱を減らそうとする、ぼんやりした問いと濁った答えと、話し合ってできた合意でできている、と対比しています。
<!--UML:distinct 意味づけ | 混乱を減らす問い-->

<details><summary>詳しく — 原文の鍵の文</summary>

<div class="tablefit cols-2">

| 項目 | 書かれていること |
|---|---|
| 順は単純でない | 「We find logic in delineating distinct phases of the strategic decision process, but not in postulating a simple sequential relationship between them.」（ミンツバーグら 1976、p.252）<br>訳：戦略的な決定の過程に別々の位相を描き分けることには筋があるが、位相のあいだに単純な順の関係を置くことには筋がない |
| 三つの問い | 「What kind of a situation is this? What kind of a person am I? What does a person such as I do in a situation such as this」（マーチとオルセン 2004、p.4）<br>訳：これはどんな状況か。私はどんな者か。私のような者は、こういう状況で何をするか |
| はっきりした論理 | 「a clear logic will dominate a less clear logic」（マーチとオルセン 2004、p.20）<br>訳：はっきりした論理が、はっきりしない論理を押さえて（行為を導く側に立つ） |
| 正統への不満 | 「Although most organizational analyses begin and end with decision making, there is growing dissatisfaction with this orthodoxy.」（ワイク 1993、再録 p.6）<br>訳：組織の分析の多くは意思決定に始まり意思決定に終わるが、この正統への不満が高まっている |
| 意味づけの不足 | 「organizations can be good at decision making and still falter. They falter because of deficient sensemaking.」（ワイク 1993、再録 p.8）<br>訳：組織は意思決定が上手でも、つまずくことがある。意味づけが足りないからつまずく |

</div>

マン渓谷の火事では、隊長は、逃げ道の真ん中に見える場所で火を放ち、その焼け跡に伏せて助かりました（ワイク 1993、再録 pp.7・9）。ワイクのこの事例の読みは、[創造とはの経営学の記録](https://github.com/uminomae/project-design-theory/blob/main/cs/evidence/evidence-D22-business-management.md)にもまとめています。

</details>

<details><summary>出典</summary>

出典：[Mintzberg, Raisinghani & Théorêt (1976)](https://doi.org/10.2307/2392045)（[著者のサイトの誌面の写し](https://mintzberg.org/sites/default/files/article/download/hm_the_structure_of_unstructured_decision_processes.pdf)で本文照合済。pp.246・248・252）。March, J. G. & Olsen, J. P. (2004) *The logic of appropriateness*, ARENA Working Paper 04/09, University of Oslo（[オスロ大学の研究所が公開していた PDF の Wayback の記録](https://web.archive.org/web/20171215112311/http://www.sv.uio.no/arena/english/research/publications/arena-working-papers/2001-2010/2004/wp04_9.pdf)で本文照合済。pp.2–5・20）。[Weick, K. E. (1993)](https://doi.org/10.2307/2393339) "The collapse of sensemaking in organizations: The Mann Gulch disaster", *Administrative Science Quarterly* 38(4), 628–652（[ALNAP の再録版](https://alnap.org/documents/12477/The_Collapse_of_Sensemaking_in_Organizations_The_Mann_Gulch.pdf)で本文照合済。頁は再録版の PDF の頁。pp.2・6–9）。訳は Claude。

</details>

<!--PART:第四部|意思決定の、いくつもの面-->

## 意思決定の、いくつもの面

<a id="dm-faces"></a>次の表は、ここまでの論を、意思決定を何として見てきたかで並べたものです。並べ方は Claude の整理で、著者たちが自分の論をこの形で分けたわけではありません。上の五行は、一人の決め手が、決めるときに何をしているかを見た面です。下の二行は、決定を、組織と状況の中に置いて見た面です。

<div class="tablefit cols-2">

| 項目 | 中身 |
|---|---|
| 選ぶこと | 辞書と、合理的な選び方の理論は、意思決定を、選択肢の中から一つを選ぶことと見る。物差しは、結果ごとに確からしさと値打ちを掛け合わせて足した期待効用（ベルヌーイ・ラムジー・サヴェッジ）。熟慮した人がこの物差しに従わない場面もあり、そこには確実さの近くでの安全の好みや、情報の曖昧さが入っている（アレ・エルズバーグ） |
| 探して、止めること | サイモンは、選ぶ前に選択肢を探す働きを置き、十分によいものが見つかれば止める、と見る。どの単純化が合うかは環境の構造にもよる（サイモン・ギゲレンツァー） |
| 捉えて、見積もること | 選ぶ人は、問題を枠に入れ、参照点からの得と損として見積もる。枠は言い表し方で動き、確からしさの見積もりは近道の判断に頼る（カーネマンとトヴェルスキー）。大半の判断は直観の速い働きでなされ、遅い働きの見張りはふだんゆるい、という見方がある（カーネマン）。さまざまな特徴を二つの一般的なシステムにまとめる見方は単純すぎるという批判（エヴァンズ）や、近道の判断の名札が過程の説明の代わりになっているという批判（ギゲレンツァー）もある |
| 見分けて、試すこと | 経験のある人は、選択肢を比べるより、状況の型を見分け、最初の一案を取り、必要なら頭の中で試す。その直観が当たるかは、環境の規則性と学ぶ機会による（クライン・カーネマンとクライン） |
| 体と感情に支えられること | 体の状態と感情の信号が、選択肢を絞り、判断を方向づける、という仮説がある。どこまでを無意識の信号が担うかは、争われている（ダマシオ・その批判・ローウェンスタイン・スロヴィック・ラーナー） |
| 組織から出てくること | 決定は、組織の手順の出力や、担い手どうしの駆け引きの帰結や、問題・解・人・機会の流れの合流としても現れる（アリソン・コーエンとマーチとオルセン） |
| 選ぶことの前と外 | 問題に気づき、行為への約束（ふつうは資源の約束）に至ること、自分が何者かに照らして行為すること、何が起きているのかの意味をつくること（ミンツバーグら・マーチとオルセン・ワイク） |

</div>

冒頭の三つの問いに戻ります。意思決定とは何をすることか、には、辞書と合理的な選び方の理論が、選択肢から一つを選ぶこと、と答えてきました。人は実際にどう決めているか、には、表の二行目から五行目の研究が、探して止めること、捉えて見積もること、見分けて試すこと、体と感情に支えられることを足しました。組織の中で何が起きているか、には、下の二行の研究が、手順と駆け引きと流れの合流、そして選ぶことの前と外の働きを示しました。見る範囲は、選ぶ一瞬から、その前と後へ、そして体・組織・状況のほうへ広がっています。

それでも、どの行も、ほかの行を消してはいません。サイモンは期待効用の物差しを出発点にして置き換えを試みました。カーネマンとトヴェルスキーは、合理的な行為者のモデルを、自分たちの帰無仮説の主な出どころにしました（章「[速い判断と、遅い判断](#dm-two-modes)」）。ゴミ箱モデルの著者たちも、自分たちの描いた過程は、ふつうの合理的な模型の前提が満たされないときにこそ起きる、と書いています。後の論は、前の論を、測るための物差しや、考えの出発点として残しています。
<!--UML:constraint 後の論が、前の論を消したと読まない-->

<!--PART:巻末-->

## 原典と、読む順

<a id="dm-reading"></a>どれも、無料で読める写しがあります。頁数は、その版の頁です。

<div class="tablefit cols-2">

| 項目 | 中身 |
|---|---|
| 1. サイモンの振り返りから入る | サイモンのノーベル賞の講演（1978、[nobelprize.org](https://www.nobelprize.org/uploads/2018/06/simon-lecture.pdf)、pp.343–371）。まず pp.352–356 で、ミルウォーキーの遊び場の調査から満足化までの道のりを、本人が振り返っています |
| 2. 物差しと、その反例を読む | アレのノーベル賞の講演（1988、[nobelprize.org](https://www.nobelprize.org/uploads/2018/06/allais-lecture.pdf)、20 頁ほど）。まず pp.239–240 の、不確かさのもとでの選択の節。続けて、エルズバーグの RAND の論文（1961、[Wayback の RAND の PDF](https://web.archive.org/web/2018/https://www.rand.org/content/dam/rand/pubs/papers/2008/P2173.pdf)、33 頁）。まず pp.11–12 の二つの壺の問いと、p.16 から始まる第 III 節 |
| 3. 判断のずれを読む | トヴェルスキーとカーネマンの 1981 年の論文（[ノースカロライナ州立大学の授業の頁](https://www.csc2.ncsu.edu/faculty/mpsingh/local/Social/f24/wrap/readings/Tversky+Kahneman-framing-1981.pdf)、pp.453–458 の 6 頁）。病気の問題が初めの頁にあります |
| 4. 二人の仕事の全体を見る | カーネマンの 2003 年の論文（[プリンストン大学の頁の写し](https://web.archive.org/web/20240312165332/https://kahneman.scholar.princeton.edu/sites/g/files/toruqf3831/files/kahneman/files/maps_bounded_rationality_dk_2003.pdf)、pp.1449–1475 の 27 頁）。まず pp.1449–1452 で、地図の考えと、二つの働きと、バットとボールの問い |
| 5. 単純な手順が当たる場面を読む | ギゲレンツァーとガイスマイヤーの総説（2011、[マックス・プランク協会の機関リポジトリ](https://web.archive.org/web/20240725021527/https://pure.mpg.de/rest/items/item_2099042_6/component/file_2099041/content)、pp.451–482 の 32 頁）。まず pp.451–458 で、近道の判断の定義と、生態学的合理性 |
| 6. 現場の決め方を読む | クラインの章（1993、[編者の会社のサイトに置かれた本の PDF](https://www.shadowboxtraining.com/wp-content/uploads/2024/09/Klein-et-al-1993-Decision-Making-in-Action-Models-and-Methods.pdf)、pp.138–147 の 10 頁）。モデルの組み立ては p.140 のあたり、分析とのつき合わせは p.146。続けて、カーネマンとクラインの論文（2009、[リュブリャナ大学のサイトの写し](https://www.pef.uni-lj.si/wp-content/uploads/2026/05/Kahneman_Klein_2009_Conditions-for-Intuitive-Expertise_A-Failure-to-disagree_Am_Psi.pdf)、pp.515–526 の 12 頁）。まず pp.524–525 の、二人が合意した点の箇条 |
| 7. 感情を読む | ラーナーらの総説（2015、[ハーバード大学の頁の版](https://web.archive.org/web/20170812171758/http://scholar.harvard.edu/files/jenniferlerner/files/annual_review_emotion_and_decision_making_combined.pdf)、pp.799–823 の 25 頁）。まず早期公開の番号で pp.33.1–33.5 の、序と感情の分け方。続けて、ダンらの検討（[著者稿](https://www.mrc-cbu.cam.ac.uk/personal/tim.dalgleish/dunnsmhreview.pdf)） |
| 8. 組織を読む | アリソンの RAND の論文（1968、[Wayback の RAND の PDF](https://web.archive.org/web/20130309221704/http://www.rand.org/content/dam/rand/pubs/papers/2008/P3919.pdf)、本文 56 頁と注）。まず pp.1–3 の三つの命題と、p.55 の封鎖の決定の結び。続けて、コーエン・マーチ・オルセンの論文（1972、[トレント大学の授業の頁に置かれた誌面の写し](https://innovation.disi.unitn.it/ibict/2019/readings/suggested/05%20March%20%E2%80%94%20Garbage%20Can%20Decisions.pdf)、pp.1–25）。まず pp.1–3 の考えの組み立てと、p.16 の結び |
| 9. 選ぶことの前と外を読む | ミンツバーグらの論文（1976、[著者のサイトの誌面の写し](https://mintzberg.org/sites/default/files/article/download/hm_the_structure_of_unstructured_decision_processes.pdf)、pp.246–275 の 30 頁）。まず p.246 の定義と、p.252 の位相の段。続けて、ワイクの論文（1993、[ALNAP の再録版](https://alnap.org/documents/12477/The_Collapse_of_Sensemaking_in_Organizations_The_Mann_Gulch.pdf)、誌面で pp.628–652 の 25 頁）。まず再録版の pp.2–9 で、マン渓谷の出来事と、意思決定から意味づけへの段 |

</div>

## 円と二つの軸で見る、仮案１

<a id="dm-circle"></a>🚧 この章は工事中です。ここまでの章は、研究が意思決定をどう見てきたかを並べました。このページは、「[Love駆動開発と呼びたいもの](love-driven-dev.html)」が意思決定に役立つのではないか、という pjdhiro の見立てから作りました。この章には、その見立てを、円と高校の数学でたとえた仮の案を置きます。

対話の中で、Claude は、人に認識されているものと、認識されていないものの関係を、複素数平面（横に実数、縦に虚数 i を取る平面）の上を回る点にたとえました。pjdhiro は、こう答えています。

<strong>pjdhiro の答え：</strong>虚軸のたとえはあってます。コサインだけが認識されていて回転しているものがあるのかどうかが知られていない。それを感じてしまった時に、違和感や欠けのように感じる

下の図は、このたとえを平面に描いたものです。半径 1 の円の上に、点があります。見えているのは、横軸に落ちた影だけです。欠けて見える分は、縦の成分として在ります。

<figure class="glow-card reader-figure" data-zoom data-zoom-title="回すと、点は円の上を動く"><svg viewBox="0 0 350 384" xmlns="http://www.w3.org/2000/svg" role="img" style="max-width:26rem;margin:0 auto" aria-label="横軸と縦軸の上に、半径 1 の円がある。円の右上に点があり、中心から点へ半径が引かれている。点から横軸へ垂線が下りている。中心から垂線の足までの横の長さが cos θ で、認識されている側。決めると、この影が残る。垂線の長さが sin θ で、隠れた成分。決めると、捨てられる。横軸の両端に 1 と −1、縦軸の上に i の目盛り。円の左上に、反時計回りの矢印があり、回す、と書いてある。"><defs><marker id="dm-circle-arrow" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M2 1L8 5L2 9" fill="none" stroke="var(--mid)" stroke-width="1.6"/></marker></defs><g fill="none" stroke="var(--mid)" stroke-width="1"><line x1="30" y1="188" x2="322" y2="188"/><line x1="175" y1="44" x2="175" y2="332"/></g><circle cx="175" cy="188" r="120" fill="none" stroke="var(--ink)" stroke-width="1.4"/><path d="M128.5,60.2 A136,136 0 0 0 57.2,120" fill="none" stroke="var(--mid)" stroke-width="1.4" marker-end="url(#dm-circle-arrow)"/><path d="M203,188 A28,28 0 0 0 197.4,171.2" fill="none" stroke="var(--ink)" stroke-width="1"/><line x1="175" y1="188" x2="271" y2="116" stroke="var(--ink)" stroke-width="1.6"/><line x1="175" y1="188" x2="271" y2="188" stroke="var(--navy)" stroke-width="4" stroke-linecap="round"/><line x1="271" y1="116" x2="271" y2="188" stroke="var(--coral)" stroke-width="3"/><circle cx="271" cy="188" r="4.5" fill="var(--navy)"/><circle cx="271" cy="116" r="5" fill="var(--ink)"/><g font-size="15"><text x="211" y="181" fill="var(--ink)">θ</text><text x="223" y="209" text-anchor="middle" fill="var(--navy)">cos θ</text><text x="264" y="160" text-anchor="end" fill="var(--coral)">sin θ</text></g><g font-size="14" fill="var(--mid)"><text x="301" y="207">1</text><text x="49" y="207" text-anchor="end">−1</text><text x="166" y="62" text-anchor="end">i</text><text x="84" y="58" text-anchor="end">回す</text></g><g font-size="13" fill="var(--ink)"><line x1="20" y1="352" x2="44" y2="352" stroke="var(--navy)" stroke-width="4" stroke-linecap="round"/><text x="54" y="357">cos θ　認識されている側。決めると残る影</text><line x1="20" y1="374" x2="44" y2="374" stroke="var(--coral)" stroke-width="3"/><text x="54" y="379">sin θ　隠れた成分。決めると捨てられる</text></g></svg><figcaption>回すと、点は円の上を動く。決めると、点は横軸の影に置き換わる</figcaption></figure>

### 回すことと、決めること

回すと、点は円の上を動きます。長さは変わらず、逆に回せば戻れます。決めると、点は横軸の影に置き換わります。縦の成分は捨てられ、戻せません。

では、違和感は何を感じているのでしょうか。隠れた成分の大きさか、回る向きか、と Claude が聞くと、pjdhiro は「隠れた成分の大きさです」と答えました。違和感は、いま決めたら捨てることになる量を知らせている、と読めます。

回してから決めるのと、決めてから回すのは、結果が違います。先に決めると、影は短くなり、あとでいくら回しても、元の長さには戻りません。先に回して、縦の成分が小さくなってから決めれば、捨てる分は小さくて済みます。では、いつでも回せるのでしょうか。pjdhiro は、こう話しています。

<strong>pjdhiro の見方：</strong>軸を選んで回せるなら回す、回せない時に問いとして抱持するしかない。

大きさがわかっても、回転はわかりません。どちらへ回せば縦の成分が小さくなるのかが見えないとき、問いを持ち続けることになります（[抱持](holding.html)）。
<!--UML:assoc 抱持 | 回せないとき、問いを持つ-->

見ることも、すでに一つの決めることです。コサインだけが認識されているとは、選ぶ前に、どの軸で見るかが済んでいるということです。章「[判断は、決まった向きにずれる](#dm-heuristics)」で見た決定の枠は、この軸の選び方に当たる、と読めます。

### Love と呼びたいものの力を、式に置く

pjdhiro は、漸化式 z → z<sup>2</sup> + c（マンデルブロ集合やジュリア集合を作る式）の c を、一旦、Love と呼びたいものの力と置いてみて、と言いました。点を z = x + yi、力を c = a + bi と書くと、次の一歩は、見える側が x<sup>2</sup> − y<sup>2</sup> + a、隠れた側が 2xy + b です。ここから、三つのことが読めます。

- 見える側の次の値は、見える側だけで見込んだ値（x<sup>2</sup> + a）より、y<sup>2</sup> だけ足りません。二乗なので、効くのは隠れた成分の大きさだけです。
- 決めて縦の成分を捨てても（y = 0）、次の一歩で、隠れた側に b が現れます。b は、力のうち、認識の軸からずれている分です。
- この式を遡る一段は、いまの点を w と書くと、±√(w − c) です。大きさは一つに決まり、符号は二つの枝に分かれます。一つ前の点は、z と −z の二つの枝になります。二つは、原点を中心に半回転させた写しです。w = c のときだけ、二つは原点で重なり、一つになります。

### 決めることを、どう置き直すか

ここから、仮案１を置きます。違和感は、いま決めたら捨てることになる量を知らせます。回せるなら回し、回せないなら、問いとして持ち続けます。決めて縦の成分を捨てても、次の一歩で、Love と呼びたいものの力のずれ b が、新しい隠れた成分として現れます。決めることを、捨てる分が小さくなる向きを探しながら影を取っていくこと、と置いてみます。Love駆動開発が意思決定に役立つとすれば、違和感と問いが、その向きを探す手がかりになる所です。円と式への当てはめは Claude がしたもので、たとえです。
<!--UML:assoc Love駆動開発 | 違和感と問いが向きの手がかり-->

この案を読み物に置くかを Claude が聞いたとき、pjdhiro はこう答えました。

<strong>pjdhiro の見方：</strong>仮案１という感じですね。そうだとして考えてみると、という感じ。深掘りの足場になる。もしくは群盲象を評す

群盲象を評すは、何人かの盲人が象の別々の所に触れ、それぞれ違うものだと語る、という古い話です。章「[意思決定の、いくつもの面](#dm-faces)」の表に並べた面と同じように、この案も、意思決定の一つの面に触れているだけかもしれません。
<!--UML:genset 面 | 選ぶ・探して止める・捉えて見積もる・見分けて試す・体と感情に支えられる・組織から出てくる・選ぶ前と外・仮案１（円と二つの軸）-->

そうだとして考えてみると、次の問いが残ります。

- 違和感が残ったまま決めなければならないとき、捨てた分は、どこへ行くのでしょうか。
- 見る軸は、誰が、いつ選んだのでしょうか。
- 回しても長さは変わらない、という前提（半径 1）は、どこから来るのでしょうか。
- この式の中で、力は点から何も受け取りません。点と力が互いに定め合う形は、どう書けるのでしょうか。

## 保持論点

- 問題に気づき、意味をつくり、行為を約束するまでの流れの中で、選ぶ一瞬を調べた研究（物差し・判断のずれ・近道の判断）は、どこに、どう働いているのか。
- 一つの手がかりで決めるような単純な手順が、たくさんの手がかりを重みづける手のこんだ計算と同じか、それ以上に当たるのは、どんな環境の構造のときか。
- 感情と体の信号が決め方を助けるとき、その信号は、どこまでが意識されずに働いているのか。
- 組織の決定を、一人の選び手の選択として説明することは、どんな場面で役に立ち、どんな場面で外れるのか。

<details><summary>出典の確かめ方</summary>

このページは Claude が原典を読んで書いた要約です。ベルヌーイ・ラムジー・ナイトは、パブリックドメインの本と誌面の走査で読みました。アレ・サヴェッジ・サイモンの講演と論文、エルズバーグとアリソンの RAND の論文、全米科学アカデミーの報告は、出版元・大学図書館・公的な機関が出している版で読みました。心理学の論文は、著者・大学の機関リポジトリ・大学の頁に置かれた版で読み、頁はそれぞれの版の頁です。授業の頁に置かれた誌面の写しで読んだものは、出典の畳みにそう書きました。辞書の定義は、公開されている辞書と事典の項で読みました。英文・仏文・ラテン文の訳は、どれも Claude です。

</details>
