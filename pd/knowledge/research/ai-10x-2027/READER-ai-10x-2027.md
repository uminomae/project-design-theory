# AI 協働状況のテスト：Claude Code と一人の repo を、Gil の 2027 年の見立てに照らす



<!--分類「AI 協働のやり方」のノート（カテゴリ テスト・2026-12-19。12-20 に事例から移した）。材料帳と下書きは .cache/note-eladgil-2027（git に入らない）。本人の言葉のカードは decisions.md の「出すと決めた本人の言葉」の「AI と 42 日の記録のノート」の行。地の文の「と pjdhiro は見ています」の見方は、2026-12-19 の対話で本人が記事に入れるよう頼んだもの。2026-12-20 に、本人が一文ずつ確かめ、一文を外した。初めて読者に出すかは pjdhiro が決める--><!--出どころ:発言 2026-12-19-->

<div class="reader-lead glow-card" id="ks-gist"><span class="reader-lead__label">ざっくりいうと</span>
<p>このページは、pjdhiro の見方を、Claude がまとめ、投資家の Elad Gil の 2027 年の AI の見立てを、投稿の節の順に、AI と作るこのサイトの repo（ファイルと履歴の置き場）に当てて紹介しています。</p>
<p>問い：Gil が 2027 年に来ると書いたことは、一人と AI の repo で、もう動いているのでしょうか。</p>
<p>今のところの答え：評価・作業の柵・AI が読む入口は小さな形でもう動いていますが、群れと呼ぶほどの自動化は無く、計画を決める所ほど AI と人の判断は離れます。</p>
<p>骨格：投稿の節の順に、理解の差・1%・組み直し・群れ・積もった負債・計画とシステム思考・統治・透明さ・AI の好みを当て、時間のずれと楽観の節で結果をまとめます。</p>
</div>

<p class="reader-summary__title">概要</p>

<div class="reader-lead"><span class="reader-lead__label">問い</span>
Gil が 2027 年に来ると書いたことを、一人と AI の repo に節ごとに当てると、何が見えるか。
</div>

<div class="reader-lead"><span class="reader-lead__label">今の答え</span>
<p>評価・作業の柵・AI が読む入口は、この repo では、AI を導く決まりと仕組み（ハーネス）として、小さな形で動いています。群れと呼ぶほどの自動化は、まだありません。</p>
<p>計画の所ほど、AI と人の判断は離れます。AI と速く作るほど、作ったものに理解が追いつかない差（理解負債）が増えます。それを返す力が追いついているかは、まだ測れていません。</p>
</div>

<p class="reader-lead"><span class="reader-lead__label">注意</span>pjdhiro の実践の一事例です。先の見立ては当てるためでなく、構えを置くために読んでいます。見立ての項目を repo に当てた読みは、Claude の読みです。本人の見方は、文末で本人の見方だと分かるように書き、ほかの文は Claude が書いています。</p>

## 1　元記事：Gil の「AI 10X acceleration in 2027」

<!--OPEN-->

投資家の Elad Gil が、2026 年 12 月 18 日（日本時間）に、2027 年の AI の見立てを X に書きました。題は「AI 10X acceleration in 2027」です。Gil は、見立ての多くは外れるだろう、と先に断っています。

元記事：[Elad Gil「AI 10X acceleration in 2027」（X）](https://x.com/eladgil/status/2133665154470683001)・[本人のブログの同じ文](https://blog.eladgil.com/p/ai-10x-in-2027)

投稿は 26 の節でできています。節ごとの項目は次のとおりです。

<!--UML:results Gil の 2027 年の見立て | 先の見立ては当てるためでなく、構えを置くために読む-->

<div class="tablewrap"><table><tr><th>節</th><th>書いていること</th><th>照らす章</th></tr><tr><td data-label="節">This is a special time.</td><td data-label="書いていること">今は特別な時で、見立ての多くは外れるだろう、という前置き</td><td data-label="照らす章">—</td></tr><tr><td data-label="節">Ramp into the singularity</td><td data-label="書いていること">AI の力は指数で伸び、伝わり方と広まり方は線形なので、理解の差と導入の差が開く</td><td data-label="照らす章"><a href="#ch-ramp">2 章</a></td></tr><tr><td data-label="節">Exponential Companies vs Linear Companies</td><td data-label="書いていること">技術の大きな波では、指数で伸びる会社と線形の会社が分かれ、値付けも分かれる</td><td data-label="照らす章">—</td></tr><tr><td data-label="節">The 99%, 1%, 0.0001% of AI</td><td data-label="書いていること">AI をふつうに使う 99%、道具を急いで取り込み加速する 1%、先端の研究所の内側の 0.0001% に分かれる</td><td data-label="照らす章"><a href="#ch-1pct">3 章</a></td></tr><tr><td data-label="節">Reworking companies for the Agentic Age</td><td data-label="書いていること">工場が電力線に合わせて組み直されたように、会社も AI に合わせて流れと手順とチームを組み直す。ロードマップから評価（evals）へ移るのか</td><td data-label="照らす章"><a href="#ch-rework">4 章</a></td></tr><tr><td data-label="節">Agentic Swarms</td><td data-label="書いていること">一つのエージェントから、並んで動く群れ（swarm）が当たり前になる</td><td data-label="照らす章"><a href="#ch-swarm">5 章</a></td></tr><tr><td data-label="節">Why is AI community so terrible at PR?</td><td data-label="書いていること">swarm（群れ）という呼び名は怖く聞こえる。チームや仲間のような、よい言い方を選ぼう</td><td data-label="照らす章"><a href="#ch-swarm">5 章</a></td></tr><tr><td data-label="節">Cyber - paying for 30+ years of security debt</td><td data-label="書いていること">30 年余りに積もった安全の負債（技術的負債）を、AI による攻撃が突く。守りにも群れが要る</td><td data-label="照らす章"><a href="#ch-cyber">6 章</a></td></tr><tr><td data-label="節">Suddenly everything works - Stacking S Curves</td><td data-label="書いていること">分野が急に動くようになる。建築・計画・プロセス管理のようにシステム思考の要る分野で AI の使い方が強まり、2027 年に 10 倍になる</td><td data-label="照らす章"><a href="#ch-systems">7 章</a></td></tr><tr><td data-label="節">Agentic swarms and systems thinking</td><td data-label="書いていること">群れを手順やシステムの問いに当てる所から、面白い進みが出る</td><td data-label="照らす章"><a href="#ch-systems">7 章</a></td></tr><tr><td data-label="節">Weak & Strong RSI</td><td data-label="書いていること">モデルが次のモデルを作る再帰的な自己改善の、弱い形と強い形</td><td data-label="照らす章">—</td></tr><tr><td data-label="節">Governance of agents a big thing</td><td data-label="書いていること">会社の中でエージェントのための柵（ガードレール）を作ることが、新しい分野になる</td><td data-label="照らす章"><a href="#ch-gov">8 章</a></td></tr><tr><td data-label="節">The great convergence</td><td data-label="書いていること">関係なさそうな会社が、同じ所へ向かってぶつかる</td><td data-label="照らす章">—</td></tr><tr><td data-label="節">Give up faster in AI era</td><td data-label="書いていること">伸びなければ粘らず、早く次へ移る</td><td data-label="照らす章">—</td></tr><tr><td data-label="節">Hardware design will accelerate & HW/SW co-design</td><td data-label="書いていること">ハードとソフトを一緒に設計するようになる</td><td data-label="照らす章">—</td></tr><tr><td data-label="節">Cool stuff is happening in robotics</td><td data-label="書いていること">ロボットの分野でも動きがある</td><td data-label="照らす章">—</td></tr><tr><td data-label="節">Vertically integrated biopharma</td><td data-label="書いていること">AI で縦につながった製薬会社が大きくなる</td><td data-label="照らす章">—</td></tr><tr><td data-label="節">Claude Conjectures</td><td data-label="書いていること">書いている途中に出た話題への言及</td><td data-label="照らす章">—</td></tr><tr><td data-label="節">Advanced biohacking</td><td data-label="書いていること">個人が AI で薬を設計して取り寄せる動きが出る</td><td data-label="照らす章">—</td></tr><tr><td data-label="節">Increasing transparency</td><td data-label="書いていること">世の中がより透明になり、情報を守ることは難しく、大事になる</td><td data-label="照らす章"><a href="#ch-transparency">9 章</a></td></tr><tr><td data-label="節">Physics</td><td data-label="書いていること">物理の分野で AI が何をするかが楽しみ</td><td data-label="照らす章">—</td></tr><tr><td data-label="節">AI Taste</td><td data-label="書いていること">AI が人に代わって道具を選ぶときの好みが三つある。AI が問いを解くやり方にも好みがある</td><td data-label="照らす章"><a href="#ch-taste">10 章</a></td></tr><tr><td data-label="節">Open Source & Open Weights</td><td data-label="書いていること">公開のモデルは先端から 2、3 四半期遅れるが、欠かせない</td><td data-label="照らす章">—</td></tr><tr><td data-label="節">Per country AI participation</td><td data-label="書いていること">国ごとに、AI にどう関わるかを考える</td><td data-label="照らす章">—</td></tr><tr><td data-label="節">AI hedgefunds</td><td data-label="書いていること">AI で取引するヘッジファンドが来る</td><td data-label="照らす章">—</td></tr><tr><td data-label="節">Time displacement & optimism</td><td data-label="書いていること">人によって生きている時が違い、そのずれが表に出る。未来に楽観的になってよい</td><td data-label="照らす章"><a href="#ch-time">11 章</a></td></tr></table></div>

<!--FIGURE:ai-10x-2027-uml-->

この記事は、この順に、項目をこのサイトの repo に照らしていきます。照らす章の欄が空の節は、この repo に当たる事例がありません。<a class="info-i" href="#ks-material" aria-label="照らす repo について"></a>

<details id="ks-material" data-peek hidden><summary>照らす repo</summary>

材料は、pjdhiro が Claude と作っている、このサイトの公開の repo です。読み物と原典の訳のページは、11 月 7 日から 12 月 17 日までに、13 本から 198 本になりました。書き手の主力は Claude です。

</details>

## 2　理解の差：Ramp into the singularity

<a id="ch-ramp"></a>

<!--OPEN-->

Gil は、AI の力は指数で伸びるのに、伝わり方と広まり方は線形だ、と書きます。そのため、AI に何ができるかの理解の差と、実際に入れる導入の差が開く、という見立てです。

この repo は、人や組織のあいだの理解の差も、導入の差も測っていません。この節は当たりません。

## 3　AI を前提に：The 99%, 1%, 0.0001% of AI

<a id="ch-1pct"></a>

<!--OPEN-->

Gil は、この先二年で、世の中は二つに分かれる、と書きます。AI をふつうに使う 99% と、AI を前提に働き方を組み、道具を急いで取り込む 1% です。先端の研究所の内側で新しいモデルに先に触れる 0.0001% もいる、と書きます。

この repo は、AI を前提に組まれています。読み物の書き手の主力は Claude で、pjdhiro は判断と、論のコアの文を受け持ちます。作業は、Claude のセッションを作業ごとに並べて回します（5 章）。42 日の本流の commit は 5,007 件でした。

道具も多く取り込んでいます。Claude と ChatGPT を契約し、Claude の作業を止める仕組み（hook）や、作業の画面の横に置くページ（アーティファクト）も使います。ただ、道具が出てからどれだけ早く取り込んだかは、測っていません。

<details><summary>注 — 数の出どころ</summary>

本流の commit は、12 月 18 日までの 42 日で 5,007 件でした（枝を合わせるだけの記録は除く）。数は、ノート「[AI 協働 42 日の記録：「プロジェクトをデザインする方法」をデザインする](ai-42days-1.html#7-ふつうの設計とどこが違ったか)」にあります。Claude が使ったトークンは、12 月 7 日から 17 日の 11 日で約 89 億でした。この数は「[このサイトの歩み：12 月 7 日から](site-history-2.html#sh2-volume)」に、使ったモデルは「[このサイトの歩み：一つにまとめてからの一か月](site-history.html#sh-volume)」にあります。

</details>

Gil が 1% の成果に挙げる、データセンターを速く建てる・新しい薬を作る・数学を一気に解く、のようなものは、この repo には当たりません。0.0001% の側でもありません。

## 4　組み直しと評価：Reworking companies for the Agentic Age

<a id="ch-rework"></a>

<!--OPEN-->

Gil は、工場が電力線に合わせて組み直されたように、会社も AI に合わせて、仕事の流れと手順とチームを組み直す、と書きます。ロードマップから評価（evals）へ移るのか、とも問いかけます。

この repo の作業の流れは、AI に合わせて組まれています。作業ごとに写し（worktree）を分けて Claude のセッションを並べ、確かめた一件ずつを本流（develop）へ取り込みます。チームは、pjdhiro 一人と、作業ごとに立てては閉じる Claude のセッションです。

評価に当たるものもあります。pjdhiro は、Claude の判断がずれた所を理由と一緒に書き留め、Claude が毎回読む指示に入れます。書き留めたずれは、人の判断を正解にした評価のセットとして働きます。ただ、サイトの構築の方針の文書もあり、ロードマップから評価へ移ったわけではありません。

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="ai-collab.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">AI協働の進め方：pjdhiro と Claude が、このサイトを書くやり方</span><span class="reader-linkcard__sub">ずれを書き留めて毎回読む指示に入れ、人の判断を正解にした評価のセットや回帰テストのように使う進め方。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/ai-collab/ai-collab.html</span></span>
</a>
</div>

会社を買って組み直すことや、組織の大きさが変わることは、一人の repo には当たりません。

## 5　群れ：Agentic Swarms

<a id="ch-swarm"></a>

<!--OPEN-->

Gil は、この一年で、一つのエージェントを動かす形から、並んで動くエージェントの群れ（swarm）が当たり前の形へ移る、と書きます。例に、OpenAI が約一万のエージェントを並べて、ナビエ–ストークス方程式に当てたことを挙げます。swarm という呼び名は怖く聞こえるので、チームや仲間のような言い方を選ぼう、とも書きます。

この repo は、群れと呼ぶほどには自動化できていない、と pjdhiro は見ています。いくつかの Claude のセッションを並行して動かしている程度で、エージェントの数も少ない、という見方です。<!--出どころ:発言 2026-12-20-->

群れに任せたい作業はあります。たとえば、「創造とは」の 30 の分野の調べは、自動で回したい作業です。けれども、トークンが持たない、と pjdhiro は見ています。サブスクの予算の範囲では、自動で回し続けることはできません。<!--出どころ:発言 2026-12-20-->

並べたセッションの管理が大変なので、pjdhiro は、作業の画面の横に置く指示のページを、アーティファクト（Claude が作るページ）で設けました。付箋を並べたような、バックログや TODO リストのようなページです。pjdhiro が付箋に指示を書き、指揮役のセッションがそれを読んで、ほかのセッションに作業を出し、進み具合と返事を付箋に返します。どの作業を出すか、出来上がりを採るかは、pjdhiro が決めます。

AI は、この repo でも同僚として書いていますが、作り話の癖は消えていません。誤りの型の台帳には、出所の無い文を書く型（捏造）があり、commit の前の検査で、出所の印が無い本人の言葉を止めています。

出典：GitHub の[誤りの型の台帳](https://github.com/uminomae/project-design-theory/blob/main/docs/rules/corrections.md)・[止める検査](https://github.com/uminomae/project-design-theory/blob/main/scripts/check-voice-source.py)

規模は、Gil の挙げる一万のエージェントとは桁が違います。呼び名は、群れと呼ばず、セッションと指揮役（司令塔）と呼んでいます。

## 6　積もった負債：Cyber - paying for 30+ years of security debt

<a id="ch-cyber"></a>

<!--OPEN-->

Gil は、この 30 年余りに安全をあまり気にせずに書かれたコードの負債（技術的負債）が、最新の LLM による攻撃で突かれる、と書きます。攻めが群れで速まるので、守りにも群れが要る、とも書きます。

負債と呼ばれるものは、技術的負債のほかにもあります。理解負債は、作ったものに理解が追いつかない差を指す語です。読み物「昔から積もった理解負債は、AI で清算されるのか」は、経営や組織の負債、心の負債、何世代も引き継がれてきた知識の負債まで、同じ形の負債を探っています。

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="../reader/comprehension-debt.html#cd-shape">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">昔から積もった理解負債は、AI で清算されるのか：負債の形で見ると、何が見えるのか</span><span class="reader-linkcard__sub">技術的負債・経営の負債・心の負債と理解負債が、同じ形に見えるかを考える章。五つの負債を同じ欄で並べた表は、別のページに置いている。読み物は、ここから知識の負債の清算まで探る。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/comprehension-debt.html#cd-shape</span></span>
</a>
</div>

同じ読み物で、pjdhiro は、数百年かけて積もった知識の負債に、AI が決着をつける時が来るかもしれない、と見ています。<!--出どころ:発言 2026-12-05-->

AI は矛と盾の両方だ、と pjdhiro は見ています。AI は負債を生み、返す力も生みます。Gil の、攻めの群れには守りの群れが要る、という見立てと同じ向きです。<!--出どころ:発言 2026-12-19-->

この repo では、論のコアは pjdhiro が自分で書いて理解を返し、周辺は AI に任せて借りたまま進んでいます。どこまで借りるかに正解の比率は無く、人とプロジェクトによって違う、と pjdhiro は見ています。<!--出どころ:発言 2026-12-19-->

それでも、どこまで借りるかは、おおむね、お金の負債のレバレッジ（借りて元手より大きく動くこと）と同じ考え方で整理できそうだ、と pjdhiro は見ています。たとえば、スタートアップや小さなプロジェクトで負債の額が小さいなら、あとで返せると踏んで、速さを取る、という整理です。<!--出どころ:発言 2026-12-20-->

ノート「AI と理解負債」は、返すか抱えるかで決めずに、どこで借りて進み、どこで返すかを全体で見る、と書いています。

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="ai-comprehension-debt.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">AI と理解負債：どこで借りて、どこで返すかを、全体で見る</span><span class="reader-linkcard__sub">元手・借り・返す力の形と、返せない分の置き方を詳しく書いたノート。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/ai-collab/ai-comprehension-debt.html</span></span>
</a>
</div>

コードの安全の負債そのものと、その攻めと守りは、この repo では扱っていません。

## 7　計画とシステム思考：Suddenly everything works

<a id="ch-systems"></a>

<!--OPEN-->

Gil は、二つの節で、計画とシステム思考を書いています。一つ目の節は、能力が伸びると、一つの分野が丸ごと急に切り替わることがある、と書きます。そのうえで、建築・計画・プロセス管理のように、システム思考の要る分野で、AI の採り入れが 2027 年に 10 倍になる、と見ています。何の 10 倍かは、書いていません。

二つ目の節は一文で、AI の面白い進みの一部は、AI をプロセスやシステム思考の問題に当てることから出てくる、と書きます。二つの節は、システム思考とは何か、人が何を受け持つかを書いていません。

pjdhiro は、元記事の中で、この二つの節をいちばん重要と見ています。<!--出どころ:発言 2026-12-20--> この repo は、建築・計画・プロセス管理のような、システム思考の要る分野のやり方を書くつもりで作っている、とも見ています。<!--出どころ:発言 2026-12-20--> AI がシステム思考で推論できるようになったとき、人の側が何をするかを、この repo に書いているつもりだ、とも見ています。<!--出どころ:発言 2026-12-20-->

この repo の役立て方は、三つあります。

一つめは、進め方そのものを構想することです。概念ページ「プロジェクトデザインとは」は、計画が助けにも縛りにもなると見て、いつ、何を見て、誰が進め方を書き換えるかまで、先に構想しておく見方を置いています。

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="../reader/what-is-project-design.html#なぜ進め方までデザインするのか">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">プロジェクトデザインとは：なぜ、進め方までデザインするのか</span><span class="reader-linkcard__sub">計画が助けにも縛りにもなることと、進め方を誰がいつ書き換えるかまで構想する見方。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/what-is-project-design.html#なぜ進め方までデザインするのか</span></span>
</a>
</div>

二つめは、AI に読み込ませて、推論の前提にすることです。このサイトと GitHub の原稿を AI に読み込ませると、pjdhiro の見方と判断の基準を、推論の前提に使えます。

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="../reader/about.html#ai-に読ませて使う">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">このサイトについて：AI に読ませて使う</span><span class="reader-linkcard__sub">サイトと原稿を AI に読み込ませ、見方と判断の基準を推論の前提に使う入口。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/about.html#ai-に読ませて使う</span></span>
</a>
</div>

三つめは、人の判断をどこに残すかを見ることです。42 日の記録では、Claude の推奨と pjdhiro の判断のずれは、構想で 71%、設計で 60% と高く、実行で 15%、フィードバックと改善で 3% と低くなりました。何を範囲にし、どう組むかを決める所で、判断が分かれました。

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="ai-42days-2.html#2-ai-が回した所と人が判断した所">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">AI 協働 42 日の進め方：AI の弱点を使い、コアは自分で書く：2　AI が回した所と、人が判断した所</span><span class="reader-linkcard__sub">セッションの記録をフローの段に当て、Claude の推奨と pjdhiro の判断のずれを数えた表。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/ai-collab/ai-42days-2.html#2-ai-が回した所と人が判断した所</span></span>
</a>
</div>

では、AI がシステム思考で推論するようになったら、人の側には何が残るのか。この repo は、二つの見方を置いています。

一つは、記号情報処理と感情処理の分け方です。記号情報処理は、概論が情報処理と呼ぶ側で、入力・処理・出力をつなぎ、作業をプロセス図のようにつなぐ働きです。概論は、ガントチャートや WBS を、こちらの側に置いています。感情を受け止め、整理し、消化するくり返しは、感情処理の側です。二つは、並行して処理しながら、たがいに依存している、と pjdhiro は見ています（「[感情処理とは](../reader/emotional-processing.html)」）。<!--出どころ:付箋 i20261208142744zzv-->Claude の読みでは、AI の推論は、まず記号情報処理の側を引き受けるのかもしれません。

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="../reader/susumekata.html#コミュニケーションという分からない概念">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">プロジェクトデザイン論の入口 — 概論：一方で、コミュニケーションという、よく分からない概念がある</span><span class="reader-linkcard__sub">教科書どおりにはいかない所に、情報処理（記号情報処理）と並ぶ感情処理を置く節。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/susumekata.html#コミュニケーションという分からない概念</span></span>
</a>
</div>

もう一つは、自分の誤りを受け容れる量です。概念ページ「AI の時代に、差になるスキルは何か」は、もっともらしい答えを作る量は AI が引き受け、何を確かめ、どこを問い、崩れたものを手放して組み直すかが、人に残るかもしれない、と書いています。鍵になりそうなのは、自分の誤りを見なかったことにせず受け容れる量だ、という仮説です。

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="../reader/capacity-after-ai.html#鍵は受容か">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">AI の時代に、差になるスキルは何か：鍵は受容か</span><span class="reader-linkcard__sub">照らされた自分の誤りを受け容れる量が、人の差になるかもしれないという仮説。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/capacity-after-ai.html#鍵は受容か</span></span>
</a>
</div>

元記事の項目を一つずつ、この repo に当てると、次のようになります。

<div class="tablewrap"><table><tr><th>元記事の項目</th><th>この repo の事例</th><th>結果</th></tr><tr><td data-label="元記事の項目">急にモデルが動くようになった</td><td data-label="この repo の事例">いつから動くようになったかを記録した跡はありません。</td><td data-label="結果">当たらない</td></tr><tr><td data-label="元記事の項目">分野が丸ごと切り替わる・S 字の積み重ね</td><td data-label="この repo の事例">分野や市場の単位で数えた記録はありません。</td><td data-label="結果">当たらない</td></tr><tr><td data-label="元記事の項目">早く採り入れる 1% が勝つ</td><td data-label="この repo の事例">3 章で照らしました。</td><td data-label="結果">3 章</td></tr><tr><td data-label="元記事の項目">科学（生物学・物理・材料・ロボット）</td><td data-label="この repo の事例">扱っていません。</td><td data-label="結果">当たらない</td></tr><tr><td data-label="元記事の項目">建築</td><td data-label="この repo の事例">物の建築は扱っていません。</td><td data-label="結果">当たらない</td></tr><tr><td data-label="元記事の項目">計画</td><td data-label="この repo の事例">計画とは何か、なぜ外れるとされているかを、概念ページにまとめています。AI と進めたときのずれの数は、上の三つめのとおりです。</td><td data-label="結果">事例がある</td></tr><tr><td data-label="元記事の項目">プロセス管理</td><td data-label="この repo の事例">上の一つめのとおりです。どの状況ならどの組み合わせ、という確かな規則は、まだ立っていません。</td><td data-label="結果">事例がある</td></tr><tr><td data-label="元記事の項目">システム思考</td><td data-label="この repo の事例">部分どうしの関係と全体を見る考え方、という定義があります。フローの図では、下の端に全体（システム）を置いています。はね返りを描くような道具や、鍛え方の節はありません。</td><td data-label="結果">定義はある。道具は無い</td></tr><tr><td data-label="元記事の項目">AI をプロセスやシステムの問題に当てる</td><td data-label="この repo の事例">42 日の commit 5,007 件のうち 1,721 件は、一つの変更で、作るものと作り方を同時に直しています（42 日の記録のノート）。「進め方を、実行の中の気づきで直す」という論の主張は、42 日の跡で通りました。主張が外れる場面の少ない、緩いテストです。Gil の言う当て方と同じものかは、元記事に定義が無いので決まりません。</td><td data-label="結果">事例がある</td></tr><tr><td data-label="元記事の項目">10 倍になる</td><td data-label="この repo の事例">比べる前の数を持っていません。</td><td data-label="結果">測っていない</td></tr><tr><td data-label="元記事の項目">群れ</td><td data-label="この repo の事例">5 章で見たとおり、群れと呼ぶほどには自動化していません。</td><td data-label="結果">当たらない</td></tr></table></div>

<details><summary>詳しく — 表の行のつながる先と、S 字の読み</summary>

計画の行は、概念ページ「計画とは」の、計画が外れる理由を並べた節につながります。

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="../reader/plan.html#計画はなぜ外れるとされているか">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">計画とは：計画は、なぜ外れるとされているか</span><span class="reader-linkcard__sub">厄介な問題・計画錯誤・参照クラス予測など、計画が外れる理由を並べた節。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/plan.html#計画はなぜ外れるとされているか</span></span>
</a>
</div>

システム思考の定義は、Love駆動開発から分けたページ「入力を整える」の、思考の類型の欄にあります。

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="../reader/ldd-input.html#ldd-thinking">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">Love駆動開発：入力を整える：デザインは、どこに関わるか</span><span class="reader-linkcard__sub">思考の類型の欄で、システム思考を、部分どうしの関係と全体を見る考え方として置いた節。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/ldd-input.html#ldd-thinking</span></span>
</a>
</div>

作り方を作る、という AI の当て方は、フローの図の入れ子に当たります。

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="../reader/design-flow.html#作業の中の入れ子メタ">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">プロジェクトデザインのフロー：作業の中の入れ子（メタ）</span><span class="reader-linkcard__sub">やり方そのものにもフィードバックする入れ子と、下の端の全体（システム）。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/design-flow.html#作業の中の入れ子メタ</span></span>
</a>
</div>

論の五つの主張を 42 日の跡に当てたテストでは、三つが通り、落ちた主張はありませんでした。主張の多くはこの作業を見ながら書かれたので、落ちにくいテストです。

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="ai-42days-3.html#1-論の主張を42-日の跡でテストする">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">AI 協働 42 日をデザインフローに照らす：論の主張を跡でテストし、ほかの視点で見直す：1　論の主張を、42 日の跡でテストする</span><span class="reader-linkcard__sub">論の主張を書いた日より後の跡で、通るか・決まらないかを見た表。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/ai-collab/ai-42days-3.html#1-論の主張を42-日の跡でテストする</span></span>
</a>
</div>

Claude の読みを一つ置きます。S 字の積み重ねは、この repo の仕組みの育ち方に似ているかもしれません。42 日の記録のノートの 6 章によると、12 月 9 日から、前の仕組みの直しが 8 割に届く前後に、次の仕組みが生まれています。似ているのは、一つの伸びが落ち着く前後に次の伸びが始まる形だけで、市場や分野の切り替わりのことまでは言っていません。

</details>

どれも、今の AI と組んだ記録と仮説です。外の人が使って役立ったかは、まだ確かめていません。急に動くようになったか、10 倍になったかは、この repo の記録からは言えません。

## 8　統治：Governance of agents a big thing

<a id="ch-gov"></a>

<!--OPEN-->

Gil は、会社の中でエージェントのための柵（ガードレール）を作ることが、セキュリティの中の新しい分野になる、と書きます。2027 年には初めの製品が見える、という見立てです。

この repo にも、Claude の作業の柵があります。一つは、公開してはいけないものを守る柵です。非公開の repo を読むこと、取り消せない git の操作、公開の repo に非公開の材料や本人の発言の原文を入れることを、設定と git の仕掛けが止めます。もう一つは、決まりの誤りを止める柵です。返事を日本語で書くことや、本人の見方の文に出どころの印を付けることを、作業を止めて確かめます。

決まりは、まず文で書き、次に確かめの文を足し、最後に Claude の作業を止める仕組み（hook）にします。同じ型の誤りが 3 回を超えたら、文で注意するのをやめ、検査か作業の順番に変えます。決まりの元は、判断の基準を書く見方の台帳と、Claude がくり返す誤りを書く誤りの型の台帳です。

<details><summary>注 — 台帳の数</summary>

どちらも作業の初日に置きました。見方の台帳は 42 日で 769 回直されました（[42 日の記録のノート](ai-42days-1.html#7-ふつうの設計とどこが違ったか)）。12 月 16 日には、毎回読む短い「芯」を切り出しました。

</details>

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="ai-42days-3.html#3-ほかの視点で見る">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">AI 協働 42 日をデザインフローに照らす：論の主張を跡でテストし、ほかの視点で見直す：3　ほかの視点で見る</span><span class="reader-linkcard__sub">決まりが文から確かめの文へ、作業を止める仕組みへと固くなった跡を、日付で並べた表。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/ai-collab/ai-42days-3.html#3-ほかの視点で見る</span></span>
</a>
</div>

この repo の柵は、会社の多くのエージェントでなく、一人と少ないセッションのための柵です。Claude Code の hook と許可の設定の上に自分で書いていて、統治の製品は使っていません。柵が何回 Claude を止めたかは、数えていません。

## 9　透明さ：Increasing transparency

<a id="ch-transparency"></a>

<!--OPEN-->

Gil は、AI で科学の論文の誤りや不正を調べることが、今 X の上で起きている、と書きます。エージェントの群れなら、面倒で誰も追わない情報も探し出せるので、情報のプライバシーを守ることは難しく、大事になる、という見立てです。

論文の誤りを AI で調べる項目は、6 章の読み物の問いとつながります。この読み物は、AI が古い記録を探し、いまの説明と照らし合わせる助けになる、と書きます。

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="../reader/comprehension-debt.html#cd-settle">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">昔から積もった理解負債は、AI で清算されるのか：AI は、何世代も積もった負債を清算するのか</span><span class="reader-linkcard__sub">文字や印刷で引き継がれてきた知識の負債と、AI がそれを照らし合わせる助けになることを書いた章。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/comprehension-debt.html#cd-settle</span></span>
</a>
</div>

AI も間違えます。ただ、そもそも人は完全に信頼できるものだったのか、という疑いを、pjdhiro は持っています。この repo は、人も AI も間違えたり嘘をついたりするものだ、という前提で対処している、と pjdhiro は見ています。<!--出どころ:発言 2026-12-20-->たとえば、引用は、AI の答えも二次の文献も、原典の本文まで照らしてから載せます。

この repo は履歴ごと公開しているので、本人が出すと決めていない言葉や非公開の材料は、commit の前の機械の点検と目の点検で止めます。原典の PDF は載せず、書誌と取得先を書きます。

出典：GitHub の[公開の点検の文書](https://github.com/uminomae/project-design-theory/blob/main/docs/PUBLISH-CHECK.md)

論文の誤りを大きな規模で調べることや、群れで情報を探すことは、この repo ではしていません。

## 10　AI の好み：AI Taste

<a id="ch-taste"></a>

<!--OPEN-->

Gil は、AI が人に代わって道具を選ぶようになると、その選びに三つの好みが出る、と書きます。人に易しいもの、人に良く AI に易しいもの、エージェントがほかのエージェントのために作ったもの、の三つです。AI が問いを解くやり方にも、人と違う好みがある、と書きます。

この repo は、人が読むページを、AI にも読みやすく作っています。各ページに、ページの種類と、UML（プログラムの組み立てを図で描く書き方）の印を置き、サイト全体の案内と、機械向けの要約も置いています。Gil の三つで言えば、人に良く AI に易しいものに近い、と Claude は整理しています。

サイト全体の案内：[llms.txt](../llms.txt)

AI が問いを解くやり方は、7 章で、人の側に何が残るかとして見ました。AI が人に代わって道具を選ぶ場面は、この repo では確かめていません。

## 11　時間のずれと楽観：Time displacement & optimism

<a id="ch-time"></a>

<!--OPEN-->

Gil は、小説『Lady of Mazes』を引き、今の AI のまわりでは、違う時代の社会が重なって生きている、と書きます。99% は一、二年前に、1% は今に、ごく少数は未来に生きている、という見立てです。そのうえで、危うさを越えていけば、未来に楽観的になってよい、と結びます。

<details><summary>詳しく — 小説『Lady of Mazes』と今の似ている所</summary>

Karl Schroeder の小説（2005 年）です。小説の世界では、いくつもの現実が、同じ空間に重なって住んでいます。それぞれの現実の文化は、仕組みで、互いに混ざらないように保たれています。同じ所にいても、人によって住んでいる現実が違う、という世界です。Gil は、この重なりを、違う時代の社会の重なりと読みます。

出典：[Publishers Weekly の書評](https://www.publishersweekly.com/9780765312198)・[Strange Horizons の書評](https://strangehorizons.com/non-fiction/reviews/lady-of-mazes-by-karl-schroeder/)

</details>

当ててみると、この repo に小さな規模で当たるのは、AI を前提にした組み立て（3 章）、評価（4 章）、作業の柵（8 章）、AI が読む入口（10 章）などです。群れと呼ぶほどの自動化（5 章）と、コードの安全の負債の攻めと守り（6 章）は当たりません。時間のずれで言えば、AI を前提に組まれていますが、新しいモデルに先に触れる側ではありません。

まだ分からないことも残っています。AI と速く作るほど、作ったものに理解が追いつかない差（理解負債）が増えます。それを返す力が追いついているかは、まだ測れていません。

この repo は、先の見立てを、当てるためでなく、構えを置くために読んでいます。どこで借りてどこで返すかを、来た未来に合わせて組み直していきます。

## この使い方が働く条件

<!--OPEN-->

このやり方は、次の道具の上で動いています。同じ道具が無ければ、ハーネスは別の形で組むことになります。

<div class="tablewrap"><table><tr><th>道具</th><th>このやり方での役</th></tr><tr><td data-label="道具">Claude Code</td><td data-label="このやり方での役">Claude が手元で作業する道具。毎回読む指示・禁じる操作の設定・Claude の動きの前後に走る hook を持ち、多くのセッションを並べて動かす</td></tr><tr><td data-label="道具">git</td><td data-label="このやり方での役">履歴の置き場。作業ごとの写し（worktree）と、commit の前に走る検査を持つ</td></tr><tr><td data-label="道具">GitHub</td><td data-label="このやり方での役">公開の repo の置き場。GitHub Actions が検査を回し、GitHub Pages がサイトを出す</td></tr><tr><td data-label="道具">Claude のアーティファクト</td><td data-label="このやり方での役">付箋を並べたような指示のページ。pjdhiro が指示を書き、指揮役のセッションが読んで返す</td></tr></table></div>

状況の条件もあります。どんな場なら理解負債を多く借りられ、どんな場では減らすことになるのかは、「[AI と理解負債](ai-comprehension-debt.html#この使い方が働く条件)」の章「この使い方が働く条件」にあります。

## 段階によって、このやり方はどう読まれるか

<!--OPEN-->

🚧 工事中です。

## AI がこのページを使うとき

<!--OPEN-->

<a id="ks-ai"></a>このページは、AI に読ませて使うこともできます。<a class="info-i" href="#ks-ai-howto" aria-label="AI に読ませる使い方について"></a>

<details id="ks-ai-howto" data-peek hidden><summary>AI に読ませる使い方</summary>

たとえば、このページの URL や原稿を Claude や ChatGPT に渡して、自分のプロジェクトで AI に任せる所と自分で持つ所を、AI と組み立てる相手をさせるときです。そのとき AI に守ってほしいことを、本文から抜き出して、次の畳みに並べています。

</details>

<details><summary>AI に守ってほしいこと</summary>

#### いつ使うか

- 自分のプロジェクトや repo を、AI の先の見立てに、項目ごとに照らしたいとき
- AI に任せる所と、人の判断を残す所を見直したいとき

#### 一つに丸めない

- 一事例です。平均して読まず、誰にでも当てはまる手順や、勧める方法として読まないでください
- 先の見立ては、当てるためでなく、構えを置くために読んでいます。AI の読みで、未来を言い切らないでください

#### 何を返すか

- 項目ごとに、当たる・当たらない・測っていないを分けて返し、当たらない項目を近い話で埋めません
- 原典や本人の記録に根拠の無い枠組みや名前を、作って足しません

#### 本人の言葉と、AI の説明を分ける

- 本人の見方は、文末で本人の見方だと分かるように書いています。ほかの文は、Claude が書いた説明です
- AI のまとめを、本人の言葉として書き戻しません

</details>

## 関連するページ

<!--OPEN-->

<a id="ks-links"></a>理解負債の読み物から順にたどると、この repo の見方がつながって見えます。

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="../reader/comprehension-debt.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">昔から積もった理解負債は、AI で清算されるのか</span><span class="reader-linkcard__sub">負債の二つの面と、全体で見る視点。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/comprehension-debt.html</span></span>
</a>
<a class="reader-linkcard glow-link" href="ai-comprehension-debt.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">AI と理解負債：どこで借りて、どこで返すかを、全体で見る</span><span class="reader-linkcard__sub">理解負債をどこで借りてどこで返すかを、詳しく書いたノート。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/ai-collab/ai-comprehension-debt.html</span></span>
</a>
<a class="reader-linkcard glow-link" href="ai-42days-2.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">AI 協働 42 日の進め方：AI の弱点を使い、コアは自分で書く</span><span class="reader-linkcard__sub">コアを自分で書き、周辺を AI に任せた手当て。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/ai-collab/ai-42days-2.html</span></span>
</a>
<a class="reader-linkcard glow-link" href="ai-42days-1.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">AI 協働 42 日の記録：「プロジェクトをデザインする方法」をデザインする</span><span class="reader-linkcard__sub">規約・検査・ページの種類という部品が、どう育ったか。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/ai-collab/ai-42days-1.html</span></span>
</a>
</div>

AI協働のやり方を書いたほかのノートは、ガイドのページに並べています。

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="shelf-ai-collab.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">AI協働のやり方 ノート集</span><span class="reader-linkcard__sub">プロジェクトデザイン論のサイトを作るプロジェクトで、AI とどう協働してきたかを書いたノートの一覧。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/ai-collab/shelf-ai-collab.html</span></span>
</a>
</div>

## 出典

<!--OPEN-->

このページが引いた、外の投稿と、サイトのページと記録です。commit の数は、repo の git の記録から数えました。

- [Elad Gil「AI 10X acceleration in 2027」（X）](https://x.com/eladgil/status/2133665154470683001)・[本人のブログの同じ文](https://blog.eladgil.com/p/ai-10x-in-2027)
- [昔から積もった理解負債は、AI で清算されるのか](../reader/comprehension-debt.html)
- [計画とは](../reader/plan.html)
- [AI 協働 42 日の進め方：AI の弱点を使い、コアは自分で書く](ai-42days-2.html)
- [AI 協働 42 日の記録：「プロジェクトをデザインする方法」をデザインする](ai-42days-1.html)
- [AI 協働 42 日をデザインフローに照らす：論の主張を跡でテストし、ほかの視点で見直す](ai-42days-3.html)
- [AI協働の進め方：pjdhiro と Claude が、このサイトを書くやり方](ai-collab.html)
- [このサイトの歩み：12 月 7 日から](site-history-2.html)
- [プロジェクトデザイン論の repo（git の記録・規約・台帳）](https://github.com/uminomae/project-design-theory)
