# プロジェクトのデザインパターン：ステート

<!-- 工事中（2026-12-27）。reader/project-pattern-state.html に組み立てる（noindex・題は仮）。種類はやり方（proc）。心理の側を主にする。ここには手順だけを置く。言葉の意味は state-loop、事例は psyche-asis-loop、行き先の案内は state-loop-guide が持つ。ステートパターンの説明は、二つの大学の資料の本文で確かめた。 -->

<div class="reader-lead glow-card" id="pps-gist"><span class="reader-lead__label">ざっくりいうと</span>
<p>このページは、pjdhiro の依頼で Claude が書き、ソフトウェアのデザインパターンの一つ、ステートを、心の動きを書き表す方法として使うやり方を書いています。</p>
<p>問い：同じ人が、同じことに、昨日と今日で別人のように応じることがあります。その変わり方を、その人の性格にせずに、どう書き表せばよいのでしょうか。</p>
<p>今のところの答え：人と、いまの状態を、分けて書きます。同じ問いを一つ決め、状態ごとの応じ方を並べ、応じ方が変わった間に、何が変わったかを書きます。</p>
<p>骨格：なぜ分けるのかから始め、何をどこに書くか、六つの手順、Claude と一緒に読む入口、AI との協働の事例を見て、足りない場面と、段階ごとの読まれ方で終えます。</p>
</div>

<p class="reader-summary__title">概要</p>

<p class="reader-lead"><span class="reader-lead__label">問い</span>昨日は笑って聞いた一言に、今日は怒り出す。そんなとき、「気まぐれな人だ」と性格で片づけると、何が変わったのかは見えなくなります。人の応じ方の変わり方を、どう書き表せば、次に何が起きうるかまで考えられるのでしょうか。</p>

<div class="reader-lead"><span class="reader-lead__label">今の答え</span>
<p>ソフトウェアの設計には、中の状態が変わると、ふるまいも変わるものを、状態ごとに分けて書く方法があります。ステートと呼ばれる<a href="design-patterns.html">デザインパターン</a>です。</p>
<p>心の動きに使うときは、変わりにくい「人」と、入れ替わる「いまの状態」を分けます。くり返し出てくる問いを一つ決め、それへの応じ方が、状態ごとにどう違うかを並べます。</p>
<p>応じ方が変わった所には、その間に何が変わったかを書きます。分からない所は、空けておきます。</p>
<p>書いた図は、一つの読みです。いつ移るかは言えず、外から見て、その人の状態を決めることもできません。</p>
</div>
<!--UML:operations ステート | 心の動きを書き表す人 | このページ-->

<figure class="glow-card reader-figure" data-zoom data-zoom-title="人と、いまの状態を分ける"><img class="fig-compact fig-w30" src="../assets/img/project-pattern-state-idea.svg" alt="同じ問い「間に合うか」が、メロスに届く。メロスの中には、いまの状態を入れる枠が一つある。枠には、いつも通り・守っている、などの状態のどれかが入る。いつも通りのときは「ゆっくり歩こう」、守っているときは「おくれて行くだろう」と応じる。" width="640" height="470" loading="lazy"><figcaption>人は同じまま、枠に入る状態が入れ替わります。同じ問いへの応じ方が、状態ごとに変わります。</figcaption></figure>

<!--FIGURE:project-pattern-state-uml-->

## なぜ、人と状態を分けるのか

<!--OPEN-->

### 性格に書くと、動きが消える

「あの人は怒りっぽい」と書くと、怒らなかった日のことが抜け落ちます。何があると怒り、何があるとほどけるのかも、書く所がありません。

逆に、起きたことを全部、場面ごとの場合分けで書くと、長くなって追えなくなります。

### ソフトウェアでは、状態ごとに分けて書く

ステートのねらいを、大学の授業の資料は、中の状態が変わったときに振る舞いを変えられるようにすること、と説明しています。外からは、別の種類のものに変わったように見えます。例に挙がるのは、通信のつながりです。つながっているときと、閉じているときとで、同じ「開く」「閉じる」への応じ方が違います（<a href="https://cmu-17-214.github.io/s2022/slides/20220419-design-patterns-tour.pdf">カーネギーメロン大学の資料</a> 95 枚目）。

別の大学の資料は、うれしさを二つ挙げています。長い場合分けが減ることと、状態の移り方が見えるようになることです（<a href="https://www.cs.up.ac.za/cs/lmarshall/TDP/2014/Notes/L10_State.pdf">プレトリア大学の資料</a> 4 頁）。

### 心の動きに、読み替える

<div><div class="tablefit ks-stack"><table><thead><tr><th>ソフトウェアのステート</th><th>心の動きでは</th></tr></thead><tbody>
<tr><td>持ち主と、状態を、別々に書く</td><td>人と、いまの状態を、別々に書く</td></tr>
<tr><td>同じ呼びかけに、状態ごとに違う応じ方をする</td><td>同じ問いや出来事に、状態ごとに違う応じ方をする</td></tr>
<tr><td>別の種類のものに変わったように見える</td><td>別人のように見える</td></tr>
<tr><td>次の状態への移り方を、はっきり書く</td><td>何が変わって移ったかを書く。分からない所は空ける</td></tr>
<tr><td>移すのは、書いたプログラム</td><td>移ることは、命じても起きない。周りや体の条件が変わったときに、起きうる</td></tr>
</tbody></table></div></div>

最後の行は、二つがいちばん違う所です。プログラムは、決めたとおりに移ります。心は、条件がそろっても移らないことがあります。

残るのは、何を「人」に書き、何を「状態」に書くかです。

## 何を、どこに書くのか

<!--OPEN-->

<a id="pps-parts"></a>書く所は、六つです。それぞれの中身は、詳しいページに任せます。

<div><div class="tablefit ks-stack"><table><thead><tr><th>書く所</th><th>何を書くか</th><th>心では</th><th>詳しく見るページ</th></tr></thead><tbody>
<tr><td><b>人</b></td><td>変わりにくいもの</td><td>恐れ（守りたいもの）、育ち、残してきたもの</td><td><a href="protected-holes.html">恐れの種類とは</a>・<a href="developmental-stages.html">自我の発達段階とは</a>・固着（🚧 独立ページは工事中）</td></tr>
<tr><td><b>いまの状態</b></td><td>入れ替わるもの</td><td>どの恐れが、どのくらいの囚われの強さで出ているか。名前は、いつも通り（口語なら「フツー」）・揺れている・守っている・抱えている。囚われがゆるんでいく動きは、「変わっている」と矢印に書く</td><td><a href="state-loop.html">心の状態遷移とは</a>・<a href="defense-mechanisms.html">心理的防衛機制とは</a>・<a href="holding.html">抱持とは</a></td></tr>
<tr><td><b>同じ問い</b></td><td>状態ごとの応じ方を比べる、物差し</td><td>「間に合うか」「続けるか」など、くり返し出てくる問いや出来事</td><td>このページ</td></tr>
<tr><td><b>応じ方</b></td><td>その状態のときに、言うこと、すること</td><td>言葉、手の動き、黙ること</td><td><a href="../content/experiments/emotion-sphere.html">感情は何に駆られて動くのか</a></td></tr>
<tr><td><b>きっかけ</b></td><td>間に変わったもの</td><td>圧（かかる負荷）・耐性（持ちこたえる力）・支え（人から来るもの）・守りたいもの・引かれること・気づくこと。分かれば、それを動かした資源も</td><td><a href="state-loop.html#sl-causes">何が、状態を動かすのか</a></td></tr>
<tr><td><b>移る先</b></td><td>そこから行きうる状態</td><td>一つに決めず、二つ以上</td><td><a href="state-loop.html#五つの状態">状態の名前と、その間の道</a></td></tr>
</tbody></table></div></div>

### 移ることは、人にも環境にも置ききれない

ソフトウェアでは、次の状態を決めるのは、持ち主の側でも、状態の側でもよいとされています（<a href="https://www.cs.up.ac.za/cs/lmarshall/TDP/2014/Notes/L10_State.pdf">プレトリア大学の資料</a> 5〜6 頁）。

心では、どちらか片方には置ききれなさそうです。川が橋を流しても、泳げる体があれば渡れます。同じ川でも、疲れ切っていれば止まります。移ることは、人と環境の間で起きる、と置いてみます。

だから、図の矢印には「誰が移したか」を書かず、「何が変わったか」を書きます。

### 添えて書くと、見えやすくなるもの

状態には、囚われの強さが含まれます。余裕があれば、あとの二つも添えます。意味は「[心の状態遷移とは](state-loop.html)」（工事中）にまとめています。

- **囚われの強さ：** 同じ「守っている」でも、一言でほどける日と、届きにくい日があります。守りたいものごとに、前より重いか軽いかを書きます（「[囚われの強さ](state-loop.html#sl-weight)」）。
- **「する」と「なってしまう」：** 応じ方を、自分ですることと、気づくとなっていることの、二つの段に分けます（「[分けて見る](state-loop.html#sl-do-fall)」）。
- **資源：** きっかけの奥に、ヒト・モノ・カネ・時間・情報のどれが効いたかを添えます（「[資源を見る](state-loop.html#sl-resources)」）。

### ほかのパターンと、どう組めるか

- **ストラテジー：** 形はよく似ています。ストラテジーは、同じ目当てに届くやり方を差し替えます。ステートでは、状態が次の状態へ移っていきます（<a href="https://cmu-17-214.github.io/s2022/slides/20220419-design-patterns-tour.pdf">カーネギーメロン大学の資料</a> 96 枚目）。やり方を選ぶ話なら前者、応じ方が変わってしまう話なら後者が合います。
- **アダプター：** 二人の状態が違って言葉がかみ合わないときは、間に対応の表を置けます（「[アダプター](project-pattern-adapter.html)」）。
- **ファサード：** 図が込み入ってきたら、手前に入口を一つ付けられます（「[ファサード](project-pattern-facade.html)」）。

書く所が決まりました。次の手順で、順に埋めていきます。

## 六つの手順

<!--OPEN-->

<!--UML:flow 時がたち、応じ方がまた変わった | 切れ目が見つからない | 2-->

<a id="pps-steps"></a>手順を行うのは、心の動きを書き表す人です。はじめは、自分のことか、物語の人物で試すと、進めやすくなります。前の手順でできたものを、次の手順で使います。書き終えた例は「[現状分析を、心の状態遷移につなぐ](psyche-asis-loop.html)」（工事中）で、二つの物語を見られます。

自分のことなら、たとえば「あの件、どうなった？」と聞かれたときの応じ方を思い出してみます。すらすら答えた日、言葉に詰まった日、むっとした日、「まだ決まっていない」と言えた日。間に何が変わっていたかを、一行ずつ書けます。

### 1　一件を選ぶ — 一人の、一つの出来事にする

<!--UML:out 一件の話-->

人の全体を書こうとすると、性格の話に戻ります。始まりと、いまの所が言える一件にしぼります。

確かめる問いは、次の二つです。

- 誰の、いつからいつまでの話か。
- 本人が見たら、困る書き方になっていないか。

### 2　問いを決める — くり返し出てくるものを、一つ

<!--UML:out 同じ問い-->

その一件の中で、何度も出てくる問いか出来事を、一つ選びます。「間に合うか」「この指摘をどうするか」のような、短い言葉にします。これが、応じ方を比べる物差しになります。

確かめる問いは、次の二つです。

- 少なくとも三回、同じ問いが出てくるか。
- 答えが、その時々で違っているか。

### 3　区切る — 応じ方が変わった所で

<!--UML:out 応じ方の並び-->

問いへの応じ方を、時の順に並べます。応じ方が〈がらり〉と変わった所に、線を引きます。線と線の間が、一つの状態です。状態の名前は、あとから付けます。

確かめる問いは、次の二つです。

- 言ったこと、したことを、解釈と分けて書いたか。
- 名前を先に決めて、それに合わせていないか。

### 4　間を書く — 何が変わったか

<!--UML:out 矢印の付いた図-->

線を引いた所に、その間に変わったものを書きます。圧・耐性・支え・守りたいもののどれが変わったか、何かに引かれたか、何かに気づいたかを見ます。それを動かした資源が分かれば、添えます。分からない矢印は、空けたまま残します。

確かめる問いは、次の二つです。

- 本人の気の持ちようだけで、説明していないか。
- 変わらなかったものは、何か。

### 5　先を描く — 移りうる道を、二つ以上

<!--UML:out 先の道-->

いまの状態から、行きうる先を二つ以上描きます。それぞれに、何が変わればそちらへ動きそうかを添えます。一つしか描けないときは、決めつけが混ざっているのかもしれません。

確かめる問いは、次の二つです。

- 望まない道も、描いたか。
- 自分が変えられるのは、どの条件か。

### 6　描き直す — 時を置いて、起きたことを足す

<!--UML:out 起きたことの入った図-->

時を置いて、実際に起きたことを描き足します。描いた道と違っていたら、違っていた所を残します。応じ方がまた変わっていれば、1 から一巡します。

確かめる問いは、次の二つです。

- 描いていなかった道を、通っていないか。
- はじめに選んだ問いは、いまも物差しになっているか。

## Claude と一緒に、場面ごとに読む

<!--OPEN-->

<a id="pps-ask"></a>一人で書き始めるのが難しいときは、Claude に手伝ってもらえます。押すと、手順の入った Claude が開きます。終わりの【読む文章】の下に、物語や、心理描写のある文章の原文を貼って、送ってください。URL だけでも試せますが、Claude がそのページを開けないことがあります。場面ごとの五つの値と状態を、表と、状態遷移の図にして返します。

はじめは、物語で試すと進めやすくなります。たとえば、『走れメロス』の本文（[青空文庫](https://www.aozora.gr.jp/cards/000035/files/1567_14913.html)）や、『葬送のフリーレン』のあらすじの解説です。

<!--ASK-CLAUDE:ask-state.txt | Claude と、心の状態を読む-->

- **値ごとに、見分け方を渡しています。** 「恐れ」や「囚われ」を言葉の印象で決めないよう、「[恐れの種類とは](protected-holes.html)」「[心理的防衛機制とは](defense-mechanisms.html)」「[心の現状分析手法](psyche-asis.html)」「[心の状態遷移とは](state-loop.html)」の要点を、短くして入れました。
- **短い出来事と、長く続く流れを分けます。** 決めた時間の幅で続いているかを、はじめに見ます。
- **返ってくるのは、一つの読みです。** 診断ではありません。しっくり来ない所は、「ここは違う」と返してみてください。

使うには、claude.ai のアカウントが要ります。送る前に、中身を直せます。あらすじや解説から読むと、書いた人の解釈も混ざります。実在の人のことを書くときは、名前や、だれか分かることを書かずに試してください。

## 成果事例 — 状態遷移図を書く、AI との協働

<!--OPEN-->

<a id="pps-collab"></a>「心の状態遷移」の図は、pjdhiro と Claude が、二日ほど対話しながら描きました。その進み方を後から並べると、協働のほうにも、ステートの形が見えます。

くり返し出てきたのは、「続ける」という一言です。

<div><div class="tablefit ks-stack"><table><thead><tr><th>局面</th><th>「続ける」への応じ方</th><th>次までに変わったもの</th></tr></thead><tbody>
<tr><td>言葉を細かくする</td><td>もっと小さな言葉で、線を引き直す</td><td>「に落ちる」と「が落ちる」が、状態の移り変わりに見えた</td></tr>
<tr><td>コードで動かす</td><td>試みを、一つ足す</td><td>目的が違うと分かった。要るのは、もう書かれている知見を探すこと</td></tr>
<tr><td>部品をつなぐ</td><td>小さな図を、もう一枚足す</td><td>広く包む一枚が要ると分かった</td></tr>
<tr><td>一枚で包む</td><td>包む範囲を、人から集団へ広げる</td><td>つなぐ先が、心の現状分析手法だと見えた</td></tr>
<tr><td>一つの事例を動かす</td><td>箱と矢印を、一件に絞って描き直す</td><td>空</td></tr>
</tbody></table></div></div>

### 何が分かったか

- **止まっていたのは、同じ応じ方を続けた所でした。** 部品をつなぐ局面で、Claude は小さな図を足し続けました。守っている状態に近い、とも読めます。
- **移るきっかけは、多くが外から来ました。** 「目的が違う」「近い」という一言が、局面を変えています。
- **前の局面の物は、残って使われました。** 集めた「落ちる」の言い回しは、後の図の道になりました。

局面の切れ目は、後から Claude が引いたものです。一回の協働なので、ほかでも同じ形になるかは分かりません。協働の進め方は「[AI協働の進め方](../ai-collab/ai-collab.html)」にあります。

## ステートでは足りない場面

<!--OPEN-->

<a id="pps-limits"></a>箱と矢印で書くと、はっきりしすぎることがあります。

<div><div class="tablefit ks-stack"><table><thead><tr><th>場面</th><th>起きそうなこと</th><th>手立て</th></tr></thead><tbody>
<tr><td>いつ移るかを知りたい</td><td>図からは読めない。条件がそろっても、移らないことがある</td><td>時期は書かず、何が変わったら見直すかを書く</td></tr>
<tr><td>状態が重なっている</td><td>一つの箱に入れると、残りが消える。走るメロスにも、弱音を遠ざける守りが残っている</td><td>二つの箱の間に置き、そう書き添える</td></tr>
<tr><td>ふるまいから、状態を言い当てたくなる</td><td>認めているように見えて、守っていることがある（「<a href="acceptance-names.html">受容と呼ばれるものを、深さで読み替える</a>」）</td><td>本人に聞く。二つ以上の読みを残す</td></tr>
<tr><td>速さの違うものを、一枚に入れる</td><td>その場の揺れと、年の単位の育ちが混ざる</td><td>育ちは人の側に、揺れは状態の側に書く</td></tr>
<tr><td>箱が増えすぎた</td><td>どこを見ればよいか分からない</td><td>問いを一つに戻し、応じ方が同じ箱はまとめる</td></tr>
</tbody></table></div></div>

守っていることを、悪い状態として書かない、という注意も要ります。圧が耐えられる分を超えているときは、守ることや離れることが、要る場合もあります。

仕事の流れそのものを書くには、別の方法があります（「[心の状態遷移の案内](state-loop-guide.html#プロジェクトの側へ)」）。このやり方が足せそうなのは、同じ工程の中で、人の応じ方が変わる所です。工程が「確認待ち」のままでも、待っている人の状態は動いています。

箱に分けたのは、見えるようにするためです。もとは、一続きの動きです。状態の意味は「[心の状態遷移とは](state-loop.html)」に、書き終えた例は「[現状分析を、心の状態遷移につなぐ](psyche-asis-loop.html)」にあります。

## 段階によって、このやり方はどう読まれるか

<!--OPEN-->

<a id="pps-stages"></a>同じ手順を渡しても、読む人によって、目に留まる所は違いそうです。発達の段階ごとに、このやり方がどう読まれそうかと、その読みのまま使える所を並べます。段階の呼び名は、読み物「<a href="developmental-stages.html#発達の段階は一般にどう分けられているか" data-source-note="stage-names">自我の発達段階とは</a>」の表によります。右の二列は Claude の推測です。どの段階の読みも、そのまま使えます。

<div class="tablefit cols-3">

<!--STAGE-TABLE:method-project-pattern-state-->

</div>

## 保持論点

<!--OPEN-->

- 何を「人」に書き、何を「状態」に書くか。変わりにくいものが変わったとき、図はどう描き直せばよいのでしょうか。
- 本人が描いた図と、そばの人が描いた図が違うとき、二枚をどう並べればよいのでしょうか。

## 関連するページ

<!--OPEN-->

言葉の意味のページ、書き終えた例のページ、ほかの「プロジェクトのデザインパターン」、パターンの定義のページです。

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="state-loop.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">心の状態遷移とは</span><span class="reader-linkcard__sub">どの恐れが、どのくらいの囚われの強さで出ているか。その移り変わりを見る。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/state-loop.html</span></span>
</a>
<a class="reader-linkcard glow-link" href="psyche-asis-loop.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">現状分析を、心の状態遷移につなぐ</span><span class="reader-linkcard__sub">『走れメロス』と『葬送のフリーレン』の動きを、同じ列でたどる。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/psyche-asis-loop.html</span></span>
</a>
<a class="reader-linkcard glow-link" href="project-pattern-adapter.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">プロジェクトのデザインパターン：アダプター</span><span class="reader-linkcard__sub">言葉や見方の違う人や知識を、どちらも書き換えずにつなぐやり方。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/project-pattern-adapter.html</span></span>
</a>
<a class="reader-linkcard glow-link" href="project-pattern-facade.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">プロジェクトのデザインパターン：ファサード</span><span class="reader-linkcard__sub">込み入った営みに、初めての人の入口を付けるやり方。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/project-pattern-facade.html</span></span>
</a>
<a class="reader-linkcard glow-link" href="design-patterns.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">デザインパターンとは</span><span class="reader-linkcard__sub">くり返し出会う設計の問題と、その解き方の組に、名前を付けたもの。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/design-patterns.html</span></span>
</a>
</div>

## このページについて

<!--OPEN-->

このページは、pjdhiro の依頼で、Claude が書きました（2026-12-27）。六つの書く所、六つの手順、協働の局面の分け方、段階ごとの読まれ方の表は Claude の案で、実際の場面で試した記録はまだありません。はじめの図の『走れメロス』の言葉は、原文を読んで引きました。文責は Claude です。

<details><summary>出典</summary>

- Le Goues, C., & Vasilescu, B. (2022). [Design Patterns Tour](https://cmu-17-214.github.io/s2022/slides/20220419-design-patterns-tour.pdf). 17-214 Principles of Software Construction, Carnegie Mellon University.（授業の資料。枚数は、資料に印刷された番号）
- Marshall, L., & Pieterse, V. (2014). [Tackling Design Patterns, Chapter 10: State Design Pattern](https://www.cs.up.ac.za/cs/lmarshall/TDP/2014/Notes/L10_State.pdf). University of Pretoria.（授業の資料）
- 太宰治「走れメロス」（[青空文庫](https://www.aozora.gr.jp/cards/000035/files/1567_14913.html)。底本は『太宰治全集3』ちくま文庫、1988 年）

</details>
