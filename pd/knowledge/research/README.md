# knowledge/research/

調査レポートのハブ。テーマ別にサブディレクトリを切って管理する。

チャットでの pjdhiro の発言の原文と場面は、この repo に置かない。各 README の発言の記録の節は、2026-11-28 に本体の checkout の手元の `dialogues/research-quotes/`（git に入らない）へ移し、元の場所には何を決めたかの一行だけを残した。

## 配置判断の経緯

当初 `techo/inquiry/` や `knowledge/pd/` 等が候補に挙がったが、project-design リポの `knowledge/research/` に集約する方針で確定（2026-03-31）。理由:

- 調査資産の一元管理（リポ横断の参照を避ける）
- テーマ別サブディレクトリで拡張性を確保

## サブディレクトリ

| ディレクトリ | 内容 |
|---|---|
| `uml-conceptual-modeling/` | UML で現実の社会・心・概念を書くときのやり方（2026-12-19・調べの記録。公開ページは無い）。UML 2.5.1 の仕様・実務の概念モデル・存在論に基づく概念モデル・SKOS を一次の文献で照らし、このサイトの UML の印の当て方の混乱を型に分け、直す案を並べた。`README.md` が正本 |
| `trust/` | 「信頼とは」（副題「分野ごとの言われ方を、並べて見る」・2026-12-11・工事中・noindex・骨組みだけ）。正本は `READER-trust.md`（`pd/reader/trust.html`）。分野ごとの言われ方の地図と照合の状態は `SURVEY-trust-map-20261211.md`、論ごとの照合の記録は `verify-20261211/`。ほかは 2026-03 の LLM の調査・深掘り（二次文献のレビューで、一次の照合を経ていない） |
| `design-thinking/` | design thinking 系の調査・深掘り・インデックス |
| `value/` | value 系の調査 |
| `origin-survey/` | 起源・語源調査 |
| `meta/` | テーマ横断メモ・評価メモ |
| `ninja/` | 個別テーマ外の作業メモ・補助資料 |
| `stages-screener/` | 自我発達ステージ簡易スクリーナー（STAGES の定義を借りた 16問×5択・pd#131）。README が正本 |
| `psychological-safety/` | 「心理的安全性とは」（pd#151）。調べの一巡目＝`SURVEY-00-first-pass.md`（原典照合の状態と主張の段の印つき） |
| `guides-mind/` | 「プロジェクトのガイドは、心の側をどこまで書いているか」（2026-12-24・アダプタ・工事中・noindex・#291）。正本は `READER-guides-mind.md`（`pd/reader/guides-mind.html`）。調べの記録は `SURVEY-guides-mind-20261224.md` |
| `anxiety/` | 「不安とは」（#135）。正本 `READER-anxiety.md`、新田信也の不安の定義の照合の記録は `README.md` |
| `forgiveness-salvation/` | 「赦しと救いとは」（付箋帳 i20261118234114cox）。正本 `READER-forgiveness-salvation.md`、照合の状態と張り先の決めは `README.md`。調べの記録は `love-driven-dev/SURVEY-forgiveness-salvation-20261119.md` |
| `anshin/` | 「安心とは」。正本 `READER-anshin.md`、安心の語が指してきたものの照合の記録は `SURVEY-01-what-anshin-points-to.md` |
| `peirce-love-abduction/` | 「パースの創造的な愛とアブダクションを、Love と呼びたいものにつなぐ」。正本 `READER-peirce-love-abduction.md`、読んだ原典と照合の状態・残したことは `README.md` |
| `creative-thinking/` | 「創造的思考とは」。正本 `READER-creative-thinking.md`、読んだ原典と照合の状態・残したことは `README.md` |
| `hypothesis-thinking/` | 「仮説思考とは」（工事中・#270）。創造的思考とはの第二部・第三部を移して立てた概念ページ。正本 `READER-hypothesis-thinking.md`、移した経緯と照合の状態は `README.md` |
| `beauty/` | 「美とは」。探索して追記していくページ。正本 `READER-beauty.md`、読んだ原典と照合の状態・追記の決まり・残したことは `README.md` |
| `julia-potential/` | 「起業家の漸化式と、ジュリア集合」（副題は「起業家を駆るものは、ジュリア集合のような、神・愛・美のポテンシャルか」）。漸化式のたとえの対話から立った問いと、問いが立った視点（漸化式は起業家のよう・Love は重力のようにドリフトする・それはジュリア集合の漸化式のよう）を解説する工事中の独立ページ。正本 `READER-julia-potential.md`、読んだ原典と照合の状態・残したことは `README.md` |
| `life-drivers/` | 「人生というプロジェクト」の駆動源の先行研究（2026-11-23 に始めた）。読み物の正本は `READER-life-drivers.md`（`pd/reader/life-drivers.html`・工事中・noindex）で、原典の本文で照らしたもの（プラトン『饗宴』・ショーペンハウアー §56–57 と第 44 章・ヘーゲル『精神哲学』§§430–436）だけを書き、ほかの視点は名だけを置く。材料の `STOCK-candidates-20261123.md` は、駆動源を何として見たかの 24 視点の第一巡で（視点どうしの含みと階層も仮に置く）、多くは未照合の検証の候補。場・揺らぎ・渦と、julia-potential の第五部の所で当てた |
| `to-james/` | 「ジェームズに辿り着くまで」（副題「ウォーミーな私の感覚と、乾いた呼吸音」・2026-11-24）。I と me の区別を体で感じた一回の気づきを、日記のように書き留めた読み物。正本は `READER-to-james.md`（`pd/reader/to-james.html`）。ジェームズの原典の照合は `william-james/README.md`、止観と禅の原典は `self-and-anatta/README.md` を使った |
| `me-unnoticed/` | 「見られる私（me）とは」（2026-11-25）の正本。ページは同じ日にしまった（生成の行・テンプレート・公開ページを外した）。カフカ『城』1926 初版・ジェームズ 1890 第 10 章の社会の自己・クーリー 1902 とミード 1934 の照合した段の置き場として残す。社会の me の一段は breath-filter の寄り道に写した |
| `breath-filter/` | 「聞こえていなかった呼吸の音」（副題「意識に昇る前の補正と、me」・2026-11-25・同じ日に公開）。正本は `READER-breath-filter.md`（`pd/reader/breath-filter.html`）。起きがけの呼吸の音から、体の信号が意識に昇る前に弱められ組み直されること（感覚の減衰・耳管・予測処理と内受容）と、me の芯は体の感じ（ジェームズ）を重ねる仮説の独立ページ。出典はどれも本文で照合 |
| `breath/` | 呼吸は、何と何の境目として取り上げられてきたか（2026-11-27・調べの記録。ほかの記録から呼び出すモジュール。公開ページは無い）。`SURVEY-breath-boundaries-20261127.md`：息と霊の語（ギリシア・ラテン・聖書・ウパニシャッド・荘子と孟子）・安般念と数息と調息・ヨーガ・スートラ・呼吸の生理学（自動と随意）・現象学・中動態・態が乱れる事例（摂食障害と呼吸）を、原典の文で並べた。二つの自分（stance 1-3）の足場。中動は 2026-12-04 に論の概念として使わないと決めた |
| `swedenborg-kant-goethe/` | スウェーデンボルグは、カントとゲーテのどこに触れたのか（付箋 i20261123203621y13・2026-11-25）。本人の文（カントの手紙・『視霊者の夢』・講義録・『純粋理性批判』、ゲーテの書評・『ファウスト』・手紙・『色彩論』）と、研究者の読み（Sewall 1900 の序・モリス 1902）を分けた照合の記録。読み物には組み込んでいない |
| `emotional-processing/` | 「感情処理とは」（副題「記号情報処理と並んで動く、もう一つの処理系」・2026-12-04・工事中・noindex）。正本は `READER-emotional-processing.md`（`pd/reader/emotional-processing.html`）。pjdhiro の言葉「感情処理」を、本人が 2025 年に書いた流れ（入力・処理・出力）と六つの要素、情報処理と感情処理に分けたコミュニケーションの流れ図（`pd/assets/img/emotional-processing-comflow.png`）からまとめ直す |
| `self-other-boundary/` | 「自他境界とは」（副題「自分の気持ちと人の気持ちを、分けて、分け合う」・2026-12-05・工事中・noindex）。正本は `READER-self-other-boundary.md`（`pd/reader/self-other-boundary.html`）。pjdhiro の言葉「自他境界」（2025 年は「心理的境界」）を、本人の書いたものと図から見て、自他の区別・愛着と自他の似かたの原典と並べる |
| `emotion/` | 「感情とは」（副題「体と、解釈と、感じられる気持ちのあいだ」・2026-12-05・工事中・noindex）。正本は `READER-emotion.md`（`pd/reader/emotion.html`）。感情について一般に言われてきた見方（ジェームズ＝ランゲ説・キャノン・二要因説・基本の感情・評価理論・円環と中核感情・構成された感情・ソマティック・マーカー・状態と感じと概念の区別）を、原典で照合して年の順に並べる。pjdhiro の見方は足していない。照合の記録は `README.md` |
| `falling/` | 「Falling とは」（副題「引かれてなってしまうことを扱うページの案内」・2026-12-05・工事中・noindex）。正本は `READER-falling.md`（`pd/reader/falling.html`）。Falling に関わるページへの案内で、論は足していない。Falling の説明の言い方は HOME（`pd/src/content/site-data.mjs` の section.falling）と概論（`READER-susumekata.md` の三つの視点の段）にそろえる |
| `protected-holes/` | 「恐れの種類とは」（副題「型と重さで、いまの心の状態を見直す」・2026-12-07・工事中・noindex・叩き台）。正本は `READER-protected-holes.md`（`pd/reader/protected-holes.html`）。心が守ろうとする弱いところ（守りたい穴）を定義する概念ページ。リソの九つの型・パーソナリティ障害の十の型を並べ（恐れから数え直した穴の種類は `fear-stages-personality/` の読み物を指す）、リソとハドソンの発達のレベルと掛けた見取りを、状態の見取りとして読む。型 × レベル × 障害の名の対応は、本で確かめてから入れる（今は枠だけ）。HOME・棚・サイトマップには載せない |
| `fear-stages-personality/` | 「恐れから、発達段階と性格をつないでみる」（2026-12-09・随時更新中・検索に出す探索中のノート）。正本は `READER-fear-stages-personality.md`（`pd/reader/fear-stages-personality.html`）。仮定と仮説を番号つきで先に置き、出どころと外れたと見るときを添え、その上で恐れを結び目に四つの見方をつなぐ。原典はほかの読み物で本文を確かめたものだけを引く。sitemap と llms の検索に出す節に入れた。HOME・棚には載せない |
| `psyche-asis/` | 「心の現状分析手法（私の場合） — 現状分析のフレームワーク、pjdhiro の実践の一事例」（2026-12-10・2026-12-11 に随時更新中にして検索に出す・素朴体験論）。正本は `READER-psyche-asis.md`（`pd/reader/psyche-asis.html`）。pjdhiro の心の現状分析のやり方を、本人の言葉を起点に、ほかの読み物で本文を確かめた材料で並べる。分析のあとの対処の章は工事中 |
| `debt/` | 「負債とは」（副題「貸し手と借り手の間に引かれた、一本の線」・2026-12-08・工事中・noindex・叩き台・題は仮）。正本は `READER-debt.md`（`pd/reader/debt.html`）。負債を、貸し手と借り手の間の約束として定義する概念ページ。会計の目と金融の目を並べ、先の価値 50〜150・借り 100 の数の例で、負債を不確かな幅に引いた一本の線と読む。確かさと不確かさ・恐れと欲・今と先・自分と他者・二つでない二つ・貸し手の信頼と借り手の梃子・今の自分と未来の自分の間を、仮説として並べる。図とマートンの読み方は `comprehension-debt/` の正本の章に一か所だけ置く。HOME・棚・サイトマップには載せない |
| `knowledge-trust/` | 「知への信頼とは」（副題「知識は、人への信頼に乗って流れる」・2026-12-08・工事中・noindex・題は仮）。正本は `READER-knowledge-trust.md`（`pd/reader/knowledge-trust.html`）。知識が人から人へ伝わるときに、受け取る人が伝える人を信じ、伝える人がその信頼に値する、という関係を定義する概念ページ。原典の照合の記録は `SOURCES-knowledge-trust.md`（Hardwig 1985・1991、Fonagy & Allison 2014、Rozenblit & Keil 2002、Sloman ら 2021、Wegner 1987） |
| `cognitive-surrender/` | 「認知の降伏とは」（副題「AI の出力を、確かめないまま受け取ること」・2026-12-08・工事中・noindex）。正本は `READER-cognitive-surrender.md`（`pd/reader/cognitive-surrender.html`）。AI の出力に判断と努力と責任を委ね、確かめないまま受け取る傾向（Shaw & Nave 2026）を定義する概念ページ。理解負債の読み物の第十一章の畳み「AI の出力を確かめられるか」の中身（オスマニの任せ方の帯・キーガンの主体と客体の借り方・ショウとネイヴの実験・鏡としての出力）と出典を移した。読み物には一文とリンクだけを残した |
| `holding/` | 「抱持とは」（標準ライブラリの概念ページ・2026-12-30 に自作ライブラリから替えた・工事中・noindex）。正本は `READER-holding.md`（`pd/reader/holding.html`）。一般の語としての抱持と、近い論の言い方。 |
| `holding-names/` | 『抱持を、「〇〇の抱持」につなぐ』（2026-12-30・アダプタ・名は仮・工事中・noindex）。正本は `READER-holding-names.md`（`pd/reader/holding-names.html`）。見立てとつなぎ替えの一覧は `PLAN-holding-names.md`。 |
| `unconscious/` | 「無意識とは」（副題「意識に上らずに動いている側」・2026-12-25・工事中・noindex）。正本は `READER-unconscious.md`（`pd/reader/unconscious.html`）。Love駆動開発の第四部の章を分けた概念ページ。フロイト（1915 年）とユング（1917 年）の言い方を並べ、夢の体験と研究を置く |
| `shadow/` | 「シャドーとは」（副題「意識が見ていない、心のもう一方の側」・2026-12-13・工事中・noindex）。正本は `READER-shadow.md`（`pd/reader/shadow.html`）。ユングの語、影（シャドー）を、パブリックドメインの英訳とクック＝グロイター（2013）で読めたところだけで置く。周りの節にペルソナとアニマ・アニムス |
| `leadership/` | 「リーダーシップとは」（副題「集団の内から、人に働きかけること」・2026-12-14・工事中・noindex）。正本は `READER-leadership.md`（`pd/reader/leadership.html`）。リーダーシップの語を、権利の切れた本と無料で読める論文で読めたところだけで置く。社会的影響力は、集団や組織の内と外に向く影響で分けて置く。照合の記録は `SOURCES-leadership.md` |
| `leadership-names/` | 『リーダーシップを、能力・行動・現象に読み分ける』（2026-12-29・アダプタ・工事中・noindex）。正本は `READER-leadership-names.md`（`pd/reader/leadership-names.html`）。 |
| `falling-names/` | 『Falling を、「〇〇な Falling」に読み分ける』（2026-12-30・アダプタ・名は仮・工事中・noindex）。正本は `READER-falling-names.md`（`pd/reader/falling-names.html`）。 |
| `effectuation/` | 「エフェクチュエーションとは」（副題「手元の手段から始めて、作れる結果を選ぶこと」・2026-12-14・工事中・noindex）。正本は `READER-effectuation.md`（`pd/reader/effectuation.html`）。エフェクチュエーションの語を、サラスバシーと共同研究者の論文で本文を読めたところだけで置く。心の現状分析手法と重ねた読みは `psyche-effectuation/` のノート。照合の記録は `SOURCES-effectuation.md` |
| `ninja-mind/` | 「忍術の伝書に書かれた、心の持ち方」（副題「萬川集海・正忍記・忍秘伝を、写本で読む」・2026-12-11・工事中・noindex）。正本は `READER-ninja-mind.md`（`pd/reader/ninja-mind.html`）。萬川集海・正忍記・忍秘伝の心の持ち方の条を、写本の画像で読んで書ごとに並べる。翻字の元の調べは、git に入らない手元の置き場（`pd/knowledge/raw/ninja/`） |
| `site-history/` | 「このサイトの歩み」の二つのページ（2026-12-17・工事中・noindex・日本語だけ）。`READER-site-history.md`（一つにまとめてからの一か月・11-07〜12-06・`pd/ai-collab/site-history.html`）と `READER-site-history-2.md`（12 月 7 日から・更新中・`pd/ai-collab/site-history-2.html`）。出来事と量で短くたどる |
| `time/` | 「時間とは」（副題「時間は、どう定義されてきたか」・2026-12-16・工事中・noindex・骨組みだけ）。正本は `READER-time.md`（`pd/reader/time.html`）。時間という語を定義する概念ページ。部品の見出しと印だけを置いた。子の読み物は `no-road-ahead/`（時間とは：時間の向き - 僕の前に道はない） |
| `insight/` | 「洞察とは」（副題「洞察は、どう言われてきたか」・2026-12-18・工事中・noindex・#271）。正本は `READER-insight.md`（`pd/reader/insight.html`）。洞察という語を定義する標準ライブラリの概念ページ。これまでの言われ方を原典で並べ、このサイトの使い方（言葉にし得ない所を指し示すやり方）を仮の定義として置く |
| `development/` | 「開発とは」（2026-12-23・工事中・noindex・#277）。正本は `READER-development.md`（`pd/reader/development.html`）。開発という語を定義する標準ライブラリの概念ページ。Love駆動開発での見方は `love-driven-dev/READER-ldd-development.md`（アダプタ） |
| `lack/` | 「欠けとは」（2026-12-23・工事中・noindex・#277）。正本は `READER-lack.md`（`pd/reader/lack.html`）。Love駆動開発の第三部の章「信号と考えがずれると、欠けを感じる」と第五部の畳みを移した自作ライブラリの概念ページ。欠損の定義の正本は `ks/knowledge/schema/core-definitions.md` |
| `agile/` | 「アジャイルとは」（副題「アジャイルとスクラムは、どこから来たか」・2026-12-18・工事中・noindex）。正本は `READER-agile.md`（`pd/reader/agile.html`）。アジャイルという語を定義する標準ライブラリの概念ページ。これまでの言われ方を原典で並べ、スクラムの名が竹内・野中 1986 の論文から受け継がれた経緯をたどる。原典の写しは本体の `.cache/raw/agile/`（git の外） |
| `requirements-definition/` | 「要件定義とは」（副題「世間の標準は、何を決めているか」・2026-12-27・工事中・noindex）。正本は `READER-requirements-definition.md`（`pd/reader/requirements-definition.html`）。世間の標準を同じ項目で並べる標準ライブラリの概念ページ。 |
| `test-driven-development/` | 「テスト駆動開発とは」（2026-12-28・工事中・noindex）。正本は `READER-test-driven-development.md`（`pd/reader/test-driven-development.html`）。その文脈でのテストの定義も持つ標準ライブラリの概念ページ。 |
| `requirements-help/` | 「要件定義の標準を、このサイトにつなぐ」（2026-12-27・アダプタ・工事中・noindex）。正本は `READER-requirements-help.md`（`pd/reader/requirements-help.html`）。標準の中身は `requirements-definition/` が持つ。 |
| `service-design-12/` | サービス設計12箇条の三枚（2026-12-28 に分けた・工事中・noindex）：概念ページ「サービス設計12箇条とは」、アダプタ「サービス設計12箇条を、このサイトにつなぐ」、やり方「サービス設計12箇条の第1条を、実際にやる」。正本と分け方は同じ置き場の `README.md`。DS-120 の Step ごとの目次は `similar-guides/` が持つ。 |
| `kousou-guide/` | 「構想のやり方」（2026-12-28・やり方・工事中・noindex）。正本は `READER-kousou-guide.md`（`pd/reader/kousou-guide.html`）。概念ページ「構想とは」のメソッド「構想する」の手順を持つ。 |
| `c4-model/`・`uml/`・`dita/`・`knowledge-type/` | 「C4 モデルとは」「UML とは」「DITA とは」「ナレッジタイプとは」（2026-12-17・工事中・noindex）。正本は各フォルダの `READER-*.md`（`pd/reader/c4-model.html`・`uml.html`・`dita.html`・`knowledge-type.html`）。「このサイトのページの種類」（`site-about/READER-site-architecture.md`）の四つの見方の、見方そのものを定義する概念ページ。このサイトへの当てはめは `site-about/READER-site-*.md`。C4・UML・DITA は標準ライブラリ、ナレッジタイプはこのサイトが立てた語なので自作ライブラリ。UML は仕様の本文（PDF）で照らせていない所を工事中にした |
| `design-patterns/` | 「デザインパターンとは」（2026-12-24・工事中・noindex・外部ライブラリ）。正本は `READER-design-patterns.md`（`pd/reader/design-patterns.html`）。このサイトへの当てはめは `site-about/READER-site-design-patterns.md` |
| `information-processing/` | 「情報処理とは」（副題「感情処理と並んで動く、記号の処理系」・2026-12-10・工事中・noindex・骨組みだけ）。正本は `READER-information-processing.md`（`pd/reader/information-processing.html`）。感情処理とはと対になる、情報処理を定義する概念ページ。部品の見出しと印だけを置いた。型の解説は `information-processing-patterns/` が受け持つ |
| `information-processing-patterns/` | 「情報処理のデザインパターン」（副題「記号の面から、処理の型を並べる」・2026-12-10・工事中・noindex・骨組みだけ）。正本は `READER-information-processing-patterns.md`（`pd/reader/information-processing-patterns.html`）。情報処理の型を、このサイトの情報処理・ソフトウェアのデザインパターン・認知科学の記号処理の三つの読み方を同じ重さで並べて解説する読み物。章は型ごと（仮） |
| `enneagram/` | 「エニアグラムとは」（副題「九つの型と根の恐れ、研究の評価、健全さのレベル」・2026-12-10・工事中・noindex）。正本は `READER-enneagram.md`（`pd/reader/enneagram.html`）。「性格とは」の第二部・第三部（エニアグラムの型・研究・パーソナリティ障害との似かた・健全さのレベル）を概念ページに分けた |
| `shikan/` | 「止観とは」（副題「止と観の来歴と、pjdhiro の止観」〔仮〕・2026-11-25・工事中・noindex）。正本は `READER-shikan.md`（`pd/reader/shikan.html`）。止と観を二つ一組に説く経（『増支部』2.31・4.170・『雑阿含経』464）、天台の智顗の『摩訶止観』（594 年の講義・三種止観・円頓止観の定義）と『天台小止観』、禅の『六祖壇経』の定慧一体と静けさへの戒め、pjdhiro の止観（bzero のたとえ・静かな海面・心で指さす）。ほかの読み物で止観に触れる所は、ここを指す（付箋 i20261125042552ukq） |
| `witness-and-code/` | 「止観のプログラミング言語的な記述（仮）」（#265・2026-12-18・reader/witness-and-code.html に組み立てた（noindex））。目撃者・心・「私」の感覚の言われ方（サーンキヤ・ヨーガ・スートラ・唯識の四分・陳那・アビダンマ・西田・デカルト・ヒューム・カント・サルトル・デイクマンほか）と、心・自己・瞑想を計算で書いた先の試み（Sloman・Dennett・Metzinger・アビダルマの知識ベース・能動的推論の瞑想の模型）を、原典で確かめて並べた。見る者の置き場所の表と、止観とはの下のアダプタの下書きは `README.md` |
| `witness/` | 「目撃者とは」の材料（2026-12-18・調べの記録と概念ページの下書き・公開のページではない）。ケン・ウィルバーの目撃者（Lion's Roar 1998・*The Eye of Spirit* の抜粋）と、sākṣin／witness の語の来歴（パーニニ・ウパニシャッド・サーンキヤと 1837 の英訳・シャンカラ・ラマナ・デイクマンほか）を原典で確かめて並べた。記録は `README.md`、下書きは `READER-witness.md` |
| `heart-sutra/` | 「般若心経とは」（副題「短い経は、どう読まれてきたか」・2026-12-12・工事中・noindex）。正本は `READER-heart-sutra.md`（`pd/reader/heart-sutra.html`）。玄奘訳を CBETA の行で段ごとに読み、中観・唯識・華厳・禅・真言の読みと、成り立ちの論争（Nattier・石井・張本・Attwood）を割れたまま並べる。照らしの記録は `SURVEY-sources-20261212.md` |
| `complex-plane/` | 「複素平面で考える」（副題「複素数が関わる、十七の法則」・2026-11-25・工事中・noindex・#204）。正本は `READER-complex-plane.md`（`pd/reader/complex-plane.html`）。複素数が関わる有名な数学十五の目次（分野で絞らない・stance 1-4）。独立ページは一つずつ別に作り、できたら表の名前をリンクにする |
| `thinking/` | 「思考とは」（2026-11-25・工事中・noindex・#206 の M1）。2026-11-27 に道案内をやめ、もとの「「考える」の語は、何を指してきたか」の正本を `READER-thinking.md` に移して単体のページにした。調べの記録は `README.md` |
| `cognitive-abilities/` | 「頭脳の能力とされてきたもの」（ガイド・2026-11-25・工事中・noindex・#206 の M3）。2026-11-27 に章を `intelligence-structure/`・`executive-functions/`・`unsupported-ability-models/` の正本へ移した。調べの記録（読んだ原典の照合の状態・鍵の文）は、この `README.md` に残す |
| `analogy/` | 「類推とは」（2026-11-26・工事中・noindex・#206 の M7）。調べの記録は `README.md`（読んだ原典の照合の状態・鍵の文・数の食い違い・照らせなかったもの・並べ方の決め）、正本は `READER-analogy.md`（`pd/reader/analogy.html`） |
| `emerging-abilities/` | 「新しく注目されている能力」（2026-11-26・工事中・noindex・#206 の M4）。調べの記録は `README.md`（仕事・教育・AI の側の原典の照合の状態・鍵の文・照らせなかったもの・並べ方）、正本は `READER-emerging-abilities.md`（`pd/reader/emerging-abilities.html`） |
| `thinking-dispositions/` | 「思考を動かす構えと体力」（2026-11-26・工事中・noindex・#208 の A3）。調べの記録は `README.md`（気質・構え・続ける構え・疲れの原典の照合の状態・鍵の文・照らせなかったもの・並べ方）、正本は `READER-thinking-dispositions.md`（`pd/reader/thinking-dispositions.html`） |
| `inseparable-abilities/` | 「思考・心理・身体知が分けられないところ」（2026-11-26・工事中・noindex・#208 の A2）。調べの記録は `README.md`（暗黙知・技能・身体化された認知・フェルトセンス・内受容・東洋の身体論・暗黙知の測り方と仕事の場の使われ方の原典の照合の状態・鍵の文・照らせなかったもの・並べ方）、正本は `READER-inseparable-abilities.md`（`pd/reader/inseparable-abilities.html`） |
| `soft-skills/` | 「ソフトスキル・非認知能力とは」（2026-11-26・工事中・noindex・#208 の A4）。調べの記録は `README.md`（照合の状態・鍵の文と頁・照らせなかったもの・A1 との切り分け）、正本は `READER-soft-skills.md`（`pd/reader/soft-skills.html`） |
| `interpersonal-abilities/` | 「人と関わる力の研究を、人間関係のスキルにつなぐ」（2026-11-26・工事中・noindex・#208 の A5）。調べの記録は `README.md`（読んだ原典の照合の状態・鍵の文・読まなかったもの・並べ方・指して写さないもの）、正本は `READER-interpersonal-abilities.md`（`pd/reader/interpersonal-abilities.html`） |
| `nonaka-papers/` | 野中郁次郎の論文（知識創造・SECI・場）の索引。書誌・原典へのリンク・ライセンスの見立てだけ（八本とも著作権が残り、本文は置かない）。`INDEX.md`（付箋帳 i20261120141240lud） |
| `nonaka-complement/` | 野中郁次郎の知識創造を Love駆動開発で補う独立の読み物（#183）。骨格の案 `PLAN-reader-20261121.md`、組み直しの計画 `PLAN-rebuild-20261121.md`、カードの出どころの扱いは `README.md`。材料は `nonaka-five-words/`・`nonaka-papers/` |
| `nondual/` | 「不二（非二元）とは」（最初の題は「見分けられるのに、切り離せないもの」、次に「非二元とは」「不二・非二元とは」）。非二元さを表したものを分野ごとに集め、随時追記していくページ。正本 `READER-nondual.md`、読んだ原典と照合の状態・追記の決まり・載せなかった候補は `README.md` |
| `decision-making/` | 「意思決定とは」（#176）。正本 `READER-decision-making.md`、読んだ原典と照合の状態・載せなかったもの・残したことは `README.md`、原典ごとの照合は `SURVEY-01`〜`06` |
| `decision-stopping/` | 「意思決定の五つの論を、止め時の問いにつなぐ」（2026-12-25・アダプタ・工事中・noindex・#293）。正本は `READER-decision-stopping.md`（`pd/reader/decision-stopping.html`）。問いのもとは `decision-guide/` |
| `via-vulnerability/` | 「脆弱性から、全体を知る」。正本 `READER-via-vulnerability.md`、一般化の下書き `DRAFT-knowing-through-vulnerability-20261117.md`。照合の記録は `love-driven-dev/SURVEY-self-via-vulnerability-20261117.md` |
| `empathy/` | 「共感とは」（#151）。正本 `READER-empathy.md`、読んだ原典と照合の状態・本文の「共感」の使い分けの一覧は `README.md`、原典ごとの照合は `SURVEY-01-classics.md`・`SURVEY-02-psychology.md` |
| `vibe-to-code/` | Sato「Vibe to Code」（Jxiv 5731・2026。生成 AI と対話してデザインの意図を言葉にする過程を、熟練のデザイナー 5 人で観た探索的な質的研究）を読んだ記録。読み物の正本は `READER-vibe-to-code.md`（`pd/reader/vibe-to-code.html`・「Vibe to Code と並べて見る、pjdhiro のやり方」・工事中・noindex・リンク元は未定）。書誌・照合の状態・方法と見つけたことの頁つきの控えは `README.md` |
| `capacity-after-ai/` | 読み物「AI の時代に、差になるスキルは何か」（`pd/reader/capacity-after-ai.html`・副題「判断力と、それを支える七つの力」・2026-11-25・工事中・noindex）の正本 `READER-capacity-after-ai.md`。道具が引き受けた量と差が移った先の歴史、AI で照らされる取り繕い、身体・思考・心の量、鍵は受容、このサイトが手伝えること。リンク元はトップの「AIに読ませる」の窓の D の節 |
| `peer-learning/` | ピア・ラーニング（教育）とペアプログラミングの原典の照合（付箋帳 i20261117142315hkb・Love駆動開発に置く前の調べ）。`SURVEY-peer-learning-pairprog-20261118.md` |
| `defense-mechanisms/` | 「心理的防衛機制とは」。正本 `READER-defense-mechanisms.md`。照合の記録は `psychological-safety/SURVEY-07-defense-maturity.md`（防衛の水準・パーソナリティ障害・職場のいじめ）と `SURVEY-09-personality-integration.md`（人格の重さと型を並べる論） |
| `subtraction-kinds/` | 「いろんな引き算」（欠損駆動思考の章「「私は引き算をしていた。数直線の外で。」」の前提知識）。正本 `READER-subtraction-kinds.md` |
| `summary-robustness/` | 公開ページを文脈の無い LLM に要約させ、要点が残るかを確かめた記録（#191）。README が入口 |
| `developmental-stages/` | 「発達段階とは」の調査ノート（pd#152）。段階ごとの不安・防衛・組織。pd#151 の足場 |
| `intrinsic-motivation/` | 内発的動機が前提にしている人の像（pd#154）。調べの一巡目＝`SURVEY-00-first-pass.md`（Ryan & Deci 2000・Cook-Greuter 2013 の自己保護の段は本文照合） |
| `boundary-objects-ai/` | 「境界物の論を、AI と働く場につなぐ」（2026-12-20・アダプタ・工事中・noindex）。正本は `READER-boundary-objects-ai.md`（`pd/reader/boundary-objects-ai.html`） |
| `shape-of-debt/` | 「負債の形とは」（2026-12-24・自作ライブラリ・工事中・noindex）。正本は `READER-shape-of-debt.md`（`pd/reader/shape-of-debt.html`）。五つの負債への当てはめは `debt-shapes/` |
| `project-pattern-adapter/` | 「プロジェクトのデザインパターン：アダプター」（2026-12-24・やり方・工事中・noindex）。正本は `READER-project-pattern-adapter.md`（`pd/reader/project-pattern-adapter.html`）。デザインパターンの定義は `design-patterns/`、このサイトでの使われ方は `site-about/` |
| `project-pattern-facade/` | 「プロジェクトのデザインパターン：ファサード」（2026-12-24・やり方・工事中・noindex）。正本は `READER-project-pattern-facade.md`（`pd/reader/project-pattern-facade.html`）。対になるやり方は `project-pattern-adapter/`、デザインパターンの定義は `design-patterns/` |
| `customer-journey/` | アダプタ「心の状態遷移を、カスタマージャーニーマップにつなぐ」（正本 `READER-journey-emotion-state.md`・2027-01-02・工事中）と、概念ページ「カスタマージャーニーとは」（正本 `READER-customer-journey.md`・2027-01-02・工事中）。原典の調べ・未読の書誌・種類の分け方・やり方と目次を作らないわけは `SURVEY-customer-journey.md` |
| `becoming/` | 概念ページ「生成とは」（正本 `READER-becoming.md`・2027-01-02・工事中・題は仮）と、アダプタ「生成の論を、創造の5段階につなぐ」（正本 `READER-becoming-five-stages.md`・2027-01-02・工事中）。分類・プロパティ・やり方の比べ・目次を作らないわけは `SURVEY-becoming.md` |
| `love-history/` | 「Love とは」（正本 `READER-love-history.md`）と、アダプタ「Love を、Love と呼びたいものにつなぐ」（2026-12-31・工事中・noindex・正本 `READER-love-adapter.md`・`pd/reader/love-adapter.html`）。愛の論 231 件の調べは `records/`、分類は `SURVEY-love.md`。 |
| `project-tdd/` | 『テスト駆動開発を、「素朴なテスト駆動開発」につなぐ』（2026-12-28・アダプタ・題は仮・工事中・noindex）。正本は `READER-project-tdd.md`（`pd/reader/project-tdd.html`）。 |
| `naive-tdd/` | 『「素朴なテスト駆動開発」のやり方』（2026-12-29・やり方・工事中・noindex）。ほかのやり方から呼び出すための小さなページ。正本は `READER-naive-tdd.md`（`pd/reader/naive-tdd.html`）。 |
| `state-loop-cases/` | 「二つの物語で、心の状態の移り変わりを見る」（2026-12-30・記録・工事中・noindex・題は仮）。正本は `READER-state-loop-cases.md`（`pd/reader/state-loop-cases.html`）。値と図の正本は `project-pattern-state/state-core.json` |
| `project-pattern-state-howto/` | 「プロジェクトのデザインパターン：ステート」（2026-12-30・やり方・工事中・noindex）。正本は `READER-project-pattern-state-howto.md`（`pd/reader/project-pattern-state-howto.html`）。対象を心に限らない、ステートの一般の手順を持つ |
| `project-pattern-state/` | やめたページ「プロジェクトのデザインパターン：ステート」（2026-12-30 に、中身を `psyche-asis-loop`・`state-loop`・`state-loop-cases`・`site-design-patterns` へ移した）。物語の値の正本 `state-core.json`、Claude に渡す文 `ask-state.txt`、戻さない決め（`README.md`）、取っておく部分（`RECORD-kept-parts.md`）は、いまもここが正本 |
| `creation-framework-patterns/` | 「創造の現状分析フレームワークの使い方：情報のデザインパターン」（2026-12-26・題は仮・やり方・工事中・noindex・ほかのページからリンクしない）。正本は `READER-creation-framework-patterns.md`（`pd/reader/creation-framework-patterns.html`）。縁（何と何がぶつかっているか）から GoF の 23 のパターンを引く |
| `asis-tobe-loops/` | 「プロジェクトデザインフローの作り方」（はじめの題は「As-Is から To-Be への途中で、ずれに気づいたら」・2026-12-24・自作ライブラリ・随時更新中）。正本は `READER-asis-tobe-loops.md`（`pd/reader/asis-tobe-loops.html`）。As-Is/To-Be 分析そのものの説明と来歴は `flow-patterns/READER-situation-analysis.md` |
| `design-words/` | 「デザインルールとかデザインパターンとか、言葉をどう使い分けるの？」（2026-12-25・工事中・noindex）。言葉の意味と、選ぶときの決まりの正本は `design-words.json`、文の正本は `READER-design-words.md`（`pd/reader/design-words.html`） |
| `design-rules/` | 「プロジェクトデザインの方法のデザイン」（2026-12-25・目次・工事中・noindex）。正本は `READER-design-rules.md`（`pd/reader/design-rules.html`）。三段のループ図の 3 に当たるやり方を集める目次。図の正本は `asis-tobe-loops/` と `pd/src/content/design-flow-make.json` |
| `what-to-use-when/` | 「こんなときは」（2026-12-26・目次・工事中・noindex）。正本は `READER-what-to-use-when.md`（`pd/reader/what-to-use-when.html`）。困りごとから、このサイトのやり方と見方のページを逆引きする目次 |
| `metadesign/` | 「メタデザインとは」（副題「デザインの進め方や環境を、デザインする」・2026-12-26・随時更新中・標準ライブラリ）。正本は `READER-metadesign.md`（`pd/reader/metadesign.html`）。読めた原典と、載せなかった原典のわけは `README.md` |
| `metadesign-names/` | 「メタデザインを、名前で読み分ける」（2026-12-26・随時更新中・アダプタ）。正本は `READER-metadesign-names.md`（`pd/reader/metadesign-names.html`）。用語の付け方の決まりは `README.md` |
| `letting-design/` | 「デザインさせる方法」（2026-12-26・やり方・工事中・noindex）。正本は `READER-letting-design.md`（`pd/reader/letting-design.html`） |
| `similar-guides/` | 「プロジェクトを設計する人のためのガイド」（2026-12-24・目次・工事中・noindex・#285）。正本は `READER-project-guides.md`（`pd/reader/project-guides.html`）。ガイドごとの目次から当たるページへつなぐ「〜から引く、このサイトの目次」は `READER-guide-*.md`（Essence・Disciplined Agile・ICB4・Praxis・PM²・DS-120・プロジェクト憲章の作成の七枚。`pd/reader/guide-*.html`）。調べの記録は `SURVEY-similar-guides-20261224.md` |
| `debt-shapes/` | 「技術・経営・心・理解の負債を、負債の形につなぐ」（2026-12-20・アダプタ・工事中・noindex）。正本は `READER-debt-shapes.md`（`pd/reader/debt-shapes.html`） |
