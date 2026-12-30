# ページの台帳

<!-- 生成物。手で直さない。python3 scripts/page-ledger.py で作り直す。commit のたびには作り直さない（版と main は動き続ける）ので、見る前・SEO やレビューを記録したとき・セッションの終わりに作り直す。merge で食い違ったら、作り直して取る -->

作った日：2026-12-30（main は、そのときの手元の origin/main）。

公開のページごとに、版・main に出ている版・状態・検索・レビュー・しっくり感・SEO を一つに並べる（2026-12-14）。

- 版：ver. 1.xxx（`pd/scripts/reader_version.py`。正本とひな形に触れた commit で 0.001）。英語版は数えない。
- main：origin/main に出ている版。= は今の版と同じ、- は main に無い（手元の origin/main で見る）。
- 状態：ページの頭の「状態：」（工事中／推敲中・内容確定／随時更新中（ベータ版）ほか）。検索：○ 出す／× noindex。
- AI 全体・AI 差分・しっくり感：いちばん新しいものの版と日付（`pd/content/reviews.json`）。（+N）は、そのあと N 版進んだ。
- SEO：検索の入口として整え終えた日と版（`docs/page-ledger-seo.tsv`。`python3 scripts/page-ledger.py seo <ページ>` で足す）。物差しは `docs/seo-pages.md`。
- 英語：- 英語版が無い／○ 今の日本語版から訳した／N 行 訳したあとに日本語の正本で変わった行の数（コメントは数えない）／? 元の版の記録が無い。元の版は `docs/en-editions/translated-from.tsv`、一覧は `python3 scripts/en-editions.py list`。
- しっくり感を待っているページの一覧は、手で書く `docs/page-ledger-shikkuri.md`（優先の高・低と、見てほしいところ）。
- 作り直すとき：Astra（ChatGPT）のレビューを記録したとき・pjdhiro のしっくり感を確かめたとき・SEO を済ませたときは、同じ commit で必ず作り直す。ほかに、見る前とセッションの終わり。

## 入口

| ページ | 状態 | 検索 | main | SEO |
|---|---|---|---|---|
| HOME `pd/index.html` | - | ○ | ≠ | 12-25 |
| 創造の探索 `cs/index.html` | - | ○ | = | 12-03 |
| 欠損駆動思考 `ks/index.html` | - | ○ | = | 12-16 |
| 意識とは `as/index.html` | - | ○ | = | 12-16 |

## 読み物（検索に出す）

| ページ | 題 | 版 | main | 状態 | 検索 | AI 全体 | AI 差分 | しっくり感 | SEO | 英語 |
|---|---|---|---|---|---|---|---|---|---|---|
| `ai-10x-2027.html` | AI 協働状況のテスト：Claude Code と一人の repo を、Gil の 2027 年の見立てに照らす | 1.050 | 1.055 | 随時更新中（ベータ版） | ○ | 1.041・12-25（+9） | - | - | - | - |
| `ai-cherny-12.html` | AI 協働状況のテスト：一人の repo の作業を、Claude Code を作った Boris Cherny の 12 項目に照らす | 1.015 | 1.014 | 推敲中・内容確定 | ○ | 1.005・12-25（+10） | - | - | - | ○ |
| `ai-collab.html` | AI協働の進め方：pjdhiro と Claude が、このサイトを書くやり方 | 1.047 | 1.052 | 随時更新中（ベータ版） | ○ | 1.042・12-25（+5） | - | - | 12-16・1.016（+31） | 14 行 |
| `ai-comprehension-debt.html` | AI と理解負債：どこで借りて、どこで返すかを、全体で見る | 1.041 | 1.040 | 随時更新中（ベータ版） | ○ | 1.035・12-25（+6） | - | - | - | ○ |
| `ai-kabeuchi-self.html` | AI 壁打ちで自己分析：AI の平凡な読みを、自分を読む見本にする | 1.048 | 1.051 | 随時更新中（ベータ版） | ○ | 1.041・12-25（+7） | - | - | 12-14・1.007（+41） | 25 行 |
| `ai-kabeuchi.html` | AI 壁打ちを調査に使う — 群盲象を評す：一面ずつの論を重ねて、全体の形を見る | 1.069 | 1.075 | 随時更新中（ベータ版） | ○ | 1.062・12-25（+7） | - | - | 12-14・1.016（+53） | 63 行 |
| `asis-tobe-loops.html` | プロジェクトデザインフローの作り方 — デザインの方法を、どう作り、いつ見直すか | 1.036 | 1.041 | 随時更新中（ベータ版） | ○ | - | - | - | 12-26・1.029（+8） | ○ |
| `business-words.html` | Love駆動開発：事業の言葉を、心の言葉につなぐ | 1.052 | 1.053 | 随時更新中（ベータ版） | ○ | 1.039・12-25（+13） | - | - | 12-16・1.010（+42） | 63 行 |
| `creation-framework-use.html` | 創造の現状分析フレームワーク（やり方） — 物事のいまどこで何が起きているかを、三つの手順で見る | 1.035 | = | 随時更新中（ベータ版） | ○ | 1.026・12-25（+9） | - | - | 12-22・1.010（+26） | 1 行 |
| `creation-framework.html` | 創造の現状分析フレームワークとは — 物事が生まれる動きを、五つの語で見る枠 | 1.049 | 1.051 | 随時更新中（ベータ版） | ○ | 1.033・12-25（+16） | - | - | 12-22・1.006（+44） | 92 行 |
| `decision-guide.html` | 意思決定のやり方 — 決める前から決めたあとまでの、六つの動き | 1.013 | 1.014 | 随時更新中（ベータ版） | ○ | - | - | - | 12-26・1.006（+8） | ○ |
| `ldd-concept.html` | Love駆動開発の定義 — 何を駆動源と見て、何を指す名前か | 1.034 | = | 随時更新中（ベータ版） | ○ | 1.026・12-25（+8） | - | - | 12-21・1.002（+33） | 40 行 |
| `ldd-creation.html` | Love駆動開発：創造は、どんな形をしているのか | 1.035 | = | 随時更新中（ベータ版） | ○ | 1.027・12-25（+8） | - | - | 12-16・1.008（+27） | 42 行 |
| `ldd-physics.html` | Love駆動開発：物理と、構造はどこまで似ているか | 1.032 | = | 随時更新中（ベータ版） | ○ | 1.028・12-25（+4） | - | - | 12-16・1.010（+22） | 21 行 |
| `ldd-unconscious.html` | Love駆動開発：信頼や愛の感じは、どこから来るのか | 1.031 | = | 随時更新中（ベータ版） | ○ | 1.027・12-25（+4） | - | - | 12-16・1.008（+23） | 47 行 |
| `ldd-viewpoints.html` | Love駆動開発：五つの視点で見る | 1.048 | = | 随時更新中（ベータ版） | ○ | 1.039・12-25（+9） | - | - | 12-16・1.014（+34） | 82 行 |
| `love-driven-dev-refs.html` | Love駆動開発の出典の目次 | 1.035 | = | 随時更新中（ベータ版） | ○ | 1.030・12-25（+5） | - | - | 12-16・1.008（+27） | 1 行 |
| `love-driven-dev.html` | Love駆動開発と呼びたいもの β | 1.467 | 1.469 | 随時更新中（ベータ版） | ○ | 1.289・12-04（+178） | - | - | 12-14・1.378（+89） | 1883 行 |
| `love-trajectory.html` | 私というアプリを、読めるようにした一年 — AI と、自分のやり方を言葉にする | 1.047 | = | 随時更新中（ベータ版） | ○ | 1.006・12-03（+41） | 1.006→1.015・12-14（+32） | - | 12-13・1.015（+32） | ○ |
| `metadesign-names.html` | メタデザインを、名前で読み分ける — AI の時代に、だれが何をデザインするのか | 1.010 | 1.009 | 随時更新中（ベータ版） | ○ | - | - | - | 12-26・1.006（+5） | ○ |
| `metadesign.html` | メタデザインとは — デザインの進め方と、使う人が作り変えられる環境をデザインする | 1.015 | 1.020 | 随時更新中（ベータ版） | ○ | - | - | - | 12-26・1.004（+12） | ○ |
| `project-word-misreadings.html` | プロジェクトの語は、どこで取り違えられるか | 1.009 | = | 随時更新中（ベータ版） | ○ | 1.004・12-25（+5） | - | - | - | ○ |
| `psyche-asis-summary.html` | 心の現状分析手法の目次 | 1.045 | = | 随時更新中（ベータ版） | ○ | 1.038・12-25（+7） | - | 1.009・12-13（+36） | 12-22・1.037（+9） | ○ |
| `psyche-asis.html` | 心の現状分析手法（私の場合） — 現状分析のフレームワーク、pjdhiro の実践の一事例 | 1.311 | 1.313 | 随時更新中（ベータ版） | ○ | 1.283・12-25（+28） | - | 1.214・12-13（+97） | 12-22・1.270（+42） | 224 行 |
| `psyche-effectuation.html` | エフェクチュエーションを実際にやるときの、細かな知識 | 1.088 | 1.089 | 随時更新中（ベータ版） | ○ | 1.079・12-25（+9） | - | - | 12-16・1.038（+51） | ○ |
| `reading-directions.html` | Claude から LLM への申し送り | 1.084 | = | 随時更新中（ベータ版） | ○ | 1.075・12-25（+9） | - | - | 12-13・1.045（+39） | ○ |
| `saintification.html` | 聖人化：良い意味だけが残った言葉を集める | 1.014 | 1.013 | 随時更新中（ベータ版） | ○ | - | - | - | 12-26・1.009（+6） | ○ |
| `shelf-ai-collab.html` | AI協働のやり方の目次：プロジェクトデザイン論を作るプロジェクトで、AI と協働した記録 | 1.030 | = | 随時更新中（ベータ版） | ○ | 1.026・12-25（+4） | - | - | 12-20・1.023（+8） | 16 行 |
| `stage-descriptions.html` | クック＝グロイターの段階の記述 | 1.012 | 1.011 | 随時更新中（ベータ版） | ○ | 1.007・12-25（+5） | - | - | - | ○ |
| `susumekata.html` | プロジェクトデザイン論の目次 — 概論 | 1.184 | = | 随時更新中（ベータ版） | ○ | 1.166・12-25（+18） | - | - | 12-13・1.134（+50） | ○ |
| `vibe-to-code.html` | Vibe to Code と並べて見る、pjdhiro のやり方 | 1.044 | = | 随時更新中（ベータ版） | ○ | 1.039・12-25（+5） | - | - | 12-13・1.015（+29） | ○ |
| `wef-2027-skills.html` | 2032 年に求められるスキルと、このサイトの読み物 — 『仕事の未来レポート2027』の 16 を、伸びる順に | 1.056 | 1.061 | 随時更新中（ベータ版） | ○ | - | - | - | 12-28・1.055（+1） | 220 行 |
| `what-is-interpersonal-skills.html` | 人間関係のスキルとは | 1.040 | 1.041 | 随時更新中（ベータ版） | ○ | 1.021・12-25（+19） | - | - | - | ○ |
| `what-is-project-design.html` | プロジェクトデザインとは — 語の使われ方と、一つの定義 | 1.022 | 1.023 | 随時更新中（ベータ版） | ○ | 1.010・12-25（+12） | - | - | 12-20・1.004（+19） | - |

## 読み物（noindex）

| ページ | 題 | 版 | main | 状態 | 検索 | AI 全体 | AI 差分 | しっくり感 | SEO | 英語 |
|---|---|---|---|---|---|---|---|---|---|---|
| `abilities.html` | 能力の目次 | 1.066 | = | 工事中 | × | 1.052・12-25（+14） | - | - | - | ○ |
| `about.html` | このサイトの目次 | 1.063 | 1.065 | 工事中 | × | - | - | - | 12-13・1.017（+46） | - |
| `acceptance-names.html` | 受容と呼ばれるものを、深さのグラデーションにつなぐ | 1.013 | 1.014 | 工事中 | × | - | - | - | - | - |
| `acceptance.html` | 受容とは | 1.022 | 1.024 | 工事中 | × | - | - | - | - | - |
| `agile.html` | アジャイルとは | 1.017 | 1.018 | 工事中 | × | - | - | - | - | ○ |
| `ai-42days-1.html` | AI 協働 42 日の記録：「プロジェクトをデザインする方法」をデザインする | 1.023 | 1.024 | 工事中 | × | - | - | - | - | - |
| `ai-42days-2.html` | AI 協働 42 日の進め方：AI の弱点を使い、コアは自分で書く | 1.016 | = | 工事中 | × | - | - | - | - | - |
| `ai-42days-3.html` | AI 協働 42 日をデザインフローに照らす：論の主張を跡でテストし、ほかの視点で見直す | 1.023 | = | 工事中 | × | - | - | - | - | - |
| `ai-society.html` | AI 社会への変わり目の目次 | 1.035 | = | 工事中 | × | 1.006・12-03（+29） | 1.006→1.018・12-14（+17） | - | - | - |
| `analogy.html` | 類推とは | 1.041 | 1.043 | 工事中 | × | 1.004・12-02（+37） | 1.004→1.030・12-21（+11） | - | - | - |
| `angle-rotation.html` | 角度とは | 1.040 | 1.042 | 工事中 | × | 1.007・12-02（+33） | 1.033→1.034・12-22（+6） | - | - | - |
| `anshin.html` | 安心とは | 1.051 | 1.055 | 工事中 | × | 1.007・12-02（+44） | 1.007→1.017・12-14（+34） | - | - | - |
| `anxiety.html` | 不安とは | 1.065 | 1.066 | 工事中 | × | 1.030・12-14（+35） | - | - | - | - |
| `beauty.html` | 美とは | 1.051 | 1.056 | 工事中 | × | 1.006・12-02（+45） | 1.006→1.018・12-14（+33） | - | - | ○ |
| `blind-men-elephant.html` | 群盲象を評すとは | 1.015 | 1.016 | 工事中 | × | - | - | - | - | - |
| `boundary-objects-ai.html` | 境界物の論を、AI と働く場につなぐ | 1.019 | = | 工事中 | × | - | - | - | - | ○ |
| `boundary-objects.html` | 境界物とは | 1.019 | 1.021 | 工事中 | × | - | - | - | - | - |
| `breath-filter.html` | 聞こえていなかった呼吸の音 | 1.036 | = | 随時更新中（ベータ版） | × | 1.011・12-02（+25） | 1.011→1.035・12-21（+1） | - | - | - |
| `business-design-syllabus.html` | Love駆動開発を、事業構想の授業につなぐ | 1.075 | 1.076 | 工事中 | × | 1.027・12-04（+48） | 1.027→1.041・12-14（+34） | - | - | - |
| `c4-model.html` | C4 モデルとは | 1.033 | 1.034 | 工事中 | × | - | - | - | - | ○ |
| `capacity-after-ai.html` | AI の時代に、差になるスキルは何か | 1.042 | 1.046 | 工事中 | × | 1.009・12-02（+33） | - | - | - | - |
| `cognitive-abilities.html` | 頭脳の能力の目次 | 1.051 | = | 工事中 | × | 1.046・12-25（+5） | - | - | - | ○ |
| `cognitive-surrender.html` | 認知の降伏とは | 1.042 | 1.045 | 工事中 | × | 1.010・12-13（+32） | - | - | - | - |
| `compassion.html` | 慈悲とは | 1.019 | 1.023 | 工事中 | × | - | - | - | - | ○ |
| `competency-frameworks.html` | 公的な能力の枠組みで測った、このサイトの範囲 | 1.097 | 1.099 | 工事中 | × | 1.085・12-25（+12） | - | - | - | - |
| `complex-plane.html` | 複素平面の目次 | 1.067 | = | 工事中 | × | 1.061・12-25（+6） | 1.026→1.037・12-14（+30） | - | - | - |
| `comprehension-debt-term.html` | 理解負債とは | 1.069 | 1.070 | 工事中 | × | 1.058・12-25（+11） | - | - | - | ○ |
| `comprehension-debt.html` | 昔から積もった理解負債は、AI で清算されるのか | 1.278 | 1.281 | 工事中 | × | 1.014・12-02（+264） | - | 1.263・12-23（+15） | - | - |
| `conflict.html` | 葛藤とは | 1.017 | 1.016 | 工事中 | × | - | - | - | - | ○ |
| `consciousness-hypothesis.html` | 心と身体の間の仮説 | 1.020 | 1.022 | 工事中 | × | - | - | - | - | - |
| `consciousness.html` | 意識の定義 | 1.017 | 1.020 | 工事中 | × | - | - | - | - | - |
| `creation-definition-five-stages.html` | 創造の定義を、創造の5段階につなぐ | 1.009 | = | 工事中 | × | - | - | - | - | ○ |
| `creation-definition.html` | 創造の定義 | 1.015 | = | 工事中 | × | - | - | - | - | ○ |
| `creation-framework-patterns.html` | 創造の現状分析フレームワークの使い方：情報のデザインパターン | 1.002 | = | 工事中 | × | - | - | - | - | - |
| `creative-mind.html` | 創造的心理とは | 1.019 | = | 工事中 | × | - | - | - | - | - |
| `creative-thinking.html` | 創造的思考とは | 1.079 | 1.081 | 工事中 | × | 1.067・12-25（+12） | - | - | 12-14・1.037（+42） | 145 行 |
| `debt-shapes.html` | 技術・経営・心・理解の負債を、負債の形につなぐ | 1.017 | = | 工事中 | × | - | - | - | - | ○ |
| `debt.html` | 負債とは | 1.058 | 1.060 | 工事中 | × | 1.021・12-13（+37） | - | - | 12-09・1.012（+46） | - |
| `decision-circle.html` | 決めることを、円と二つの軸で見る（仮案１） | 1.004 | 1.003 | 工事中 | × | - | - | - | - | ○ |
| `decision-making.html` | 意思決定とは | 1.062 | 1.070 | 工事中 | × | 1.009・12-02（+53） | 1.009→1.020・12-14（+42） | - | - | - |
| `decision-stopping.html` | 意思決定の五つの論を、止め時の問いにつなぐ | 1.006 | = | 工事中 | × | - | - | - | - | ○ |
| `defense-mechanisms.html` | 心理的防衛機制とは | 1.071 | 1.075 | 工事中 | × | 1.057・12-25（+14） | 1.010→1.028・12-14（+43） | - | - | - |
| `design-flow.html` | プロジェクトデザインのフローの目次 — 自分から、作業を通って環境へ出る流れ | 1.061 | 1.064 | 工事中 | × | 1.026・12-14（+35） | - | - | 12-09・1.007（+54） | - |
| `design-patterns.html` | デザインパターンとは | 1.015 | 1.014 | 工事中 | × | - | - | - | - | ○ |
| `design-rules.html` | プロジェクトデザインの方法の目次 | 1.015 | 1.026 | 工事中 | × | - | - | - | - | - |
| `design-words.html` | デザインの言葉の使い分けの目次 | 1.007 | = | 工事中 | × | - | - | - | - | - |
| `design.html` | デザインとは | 1.057 | 1.060 | 工事中 | × | 1.019・12-14（+38） | - | - | - | ○ |
| `development.html` | 開発とは | 1.013 | 1.017 | 工事中 | × | - | - | - | - | ○ |
| `developmental-stages.html` | 自我の発達段階とは | 1.116 | 1.117 | 工事中 | × | 1.102・12-25（+14） | - | - | - | ○ |
| `dita.html` | DITA とは | 1.032 | 1.033 | 工事中 | × | - | - | - | - | ○ |
| `effectuation.html` | エフェクチュエーションとは | 1.041 | 1.042 | 工事中 | × | - | - | - | - | ○ |
| `einstein-rosen-bridge.html` | アインシュタイン＝ローゼン橋とは | 1.035 | 1.037 | 工事中 | × | 1.002・12-02（+33） | 1.002→1.010・12-14（+25） | - | - | - |
| `emerging-abilities.html` | 能力とは：新しく注目されている能力 | 1.051 | 1.054 | 工事中 | × | 1.024・12-12（+27） | - | - | - | - |
| `emotion-history.html` | 感情とは：感情は、どう言われてきたか | 1.026 | 1.030 | 工事中 | × | 1.003・12-12（+23） | - | - | - | - |
| `emotion.html` | 感情とは | 1.050 | 1.052 | 工事中 | × | 1.012・12-10（+38） | 1.012→1.044・12-21（+6） | - | - | - |
| `emotional-contagion.html` | 情動伝染とは | 1.017 | 1.020 | 工事中 | × | - | - | - | - | ○ |
| `emotional-processing-mine.html` | 感情処理のプロセス | 1.014 | 1.013 | 工事中 | × | - | - | - | - | ○ |
| `emotional-processing.html` | 感情処理とは | 1.089 | 1.091 | 工事中 | × | 1.070・12-25（+19） | - | - | - | ○ |
| `empathy-interpersonal.html` | 共感を、人間関係のスキルにつなぐ | 1.012 | = | 工事中 | × | - | - | - | - | ○ |
| `empathy.html` | 共感とは | 1.080 | 1.082 | 工事中 | × | 1.035・12-14（+45） | - | - | - | - |
| `enneagram.html` | エニアグラムとは | 1.054 | 1.057 | 工事中 | × | 1.041・12-25（+13） | - | - | - | ○ |
| `euler-formula.html` | オイラーの式とは | 1.044 | 1.046 | 工事中 | × | 1.012・12-02（+32） | 1.012→1.038・12-21（+6） | - | - | - |
| `euler-unfolded.html` | オイラーの等式が、たたんだもの | 1.087 | = | 工事中 | × | 1.044・12-04（+43） | 1.044→1.053・12-14（+34） | - | - | ○ |
| `executive-functions.html` | 能力とは：実行機能と作業記憶 | 1.036 | 1.038 | 工事中 | × | 1.002・12-02（+34） | 1.002→1.027・12-21（+9） | - | - | - |
| `falling.html` | Falling とは | 1.072 | 1.073 | 工事中 | × | 1.036・12-13（+36） | - | - | - | ○ |
| `fear-stages-personality.html` | 自我の発達段階と性格を、恐れにつなぐ | 1.057 | 1.058 | 随時更新中（ベータ版） | × | 1.026・12-14（+31） | - | - | 12-09・1.002（+55） | - |
| `fear-stages-use.html` | 恐れの見取りを、使うときに確かめること | 1.020 | 1.021 | 随時更新中（ベータ版） | × | - | - | - | - | - |
| `forgiveness-salvation.html` | 赦しと救いとは | 1.044 | 1.048 | 工事中 | × | 1.004・12-02（+40） | 1.004→1.014・12-14（+30） | - | - | - |
| `fundamental-theorem-of-algebra-analogy.html` | 代数学の基本定理から、構造の類似を考える | 1.037 | = | 工事中 | × | 1.006・12-02（+31） | 1.006→1.014・12-14（+23） | - | - | ○ |
| `fundamental-theorem-of-algebra.html` | 代数学の基本定理とは | 1.033 | 1.035 | 工事中 | × | 1.005・12-02（+28） | 1.005→1.029・12-21（+4） | - | - | - |
| `glossary.html` | 用語の目次 | 1.085 | 1.098 | 工事中 | × | - | - | - | - | - |
| `good-self-destruction.html` | 良いの自滅 | 1.038 | = | 工事中 | × | 1.004・12-02（+34） | 1.004→1.013・12-14（+25） | - | - | ○ |
| `gravity-well.html` | 重力の井戸とは | 1.059 | 1.062 | 工事中 | × | 1.053・12-25（+6） | 1.016→1.024・12-14（+35） | - | - | ○ |
| `guide-charter.html` | 「プロジェクト憲章の作成」から引く、このサイトの目次 — 総務省の実践ガイドの四つのワークごとに、読むページを並べる | 1.004 | 1.005 | 工事中 | × | - | - | - | - | - |
| `guide-da.html` | Disciplined Agile から引く、このサイトの目次 — PMI の約束と目標ごとに、読むページを並べる | 1.005 | 1.006 | 工事中 | × | - | - | - | - | - |
| `guide-ds120.html` | DS-120 から引く、このサイトの目次 — デジタル庁の実践ガイドブックの Step ごとに、読むページを並べる | 1.008 | 1.009 | 工事中 | × | - | - | - | - | - |
| `guide-essence.html` | Essence から引く、このサイトの目次 — OMG の規格 Essence 1.2 の節ごとに、読むページを並べる | 1.006 | 1.007 | 工事中 | × | - | - | - | - | - |
| `guide-icb4.html` | ICB4 から引く、このサイトの目次 — IPMA の能力の要素ごとに、読むページを並べる | 1.004 | 1.005 | 工事中 | × | - | - | - | - | - |
| `guide-pm2.html` | PM² から引く、このサイトの目次 — 欧州委員会の PM² 概要の節ごとに、読むページを並べる | 1.004 | 1.005 | 工事中 | × | - | - | - | - | - |
| `guide-praxis.html` | Praxis Framework から引く、このサイトの目次 — 人に関わる項目ごとに、読むページを並べる | 1.004 | 1.005 | 工事中 | × | - | - | - | - | - |
| `guides-mind.html` | プロジェクトのガイドは、心の側をどこまで書いているか | 1.003 | = | 工事中 | × | - | - | - | - | - |
| `heart-sutra.html` | 般若心経とは | 1.039 | = | 工事中 | × | 1.006・12-14（+33） | - | - | - | ○ |
| `holding.html` | 抱持とは | 1.039 | 1.041 | 工事中 | × | 1.030・12-25（+9） | - | - | - | - |
| `human-information-processing.html` | 人の情報処理の語を、意識とはの地図につなぐ | 1.013 | = | 工事中 | × | - | - | - | - | ○ |
| `hypothesis-thinking.html` | 仮説思考とは | 1.023 | 1.027 | 工事中 | × | - | - | - | - | - |
| `influences.html` | 影響を受けた論 | 1.042 | 1.044 | 工事中 | × | - | - | - | - | 1 行 |
| `information-processing-patterns.html` | 情報処理のデザインパターン | 1.025 | = | 工事中 | × | 1.021・12-25（+4） | - | - | - | ○ |
| `information-processing.html` | 情報処理とは | 1.049 | 1.050 | 工事中 | × | 1.036・12-25（+13） | - | - | - | ○ |
| `inseparable-abilities.html` | 能力とは：思考・心理・身体知が分けられないところ | 1.041 | 1.044 | 工事中 | × | 1.014・12-12（+27） | - | - | - | - |
| `insight.html` | 洞察とは | 1.016 | 1.022 | 工事中 | × | - | - | - | - | 15 行 |
| `intelligence-structure.html` | 知能とは | 1.033 | 1.035 | 工事中 | × | 1.002・12-02（+31） | 1.002→1.027・12-21（+6） | - | - | - |
| `interpersonal-abilities.html` | 人と関わる力の研究を、人間関係のスキルにつなぐ | 1.052 | 1.053 | 工事中 | × | 1.004・12-02（+48） | 1.004→1.036・12-21（+16） | - | - | ○ |
| `interpersonal-skills.html` | 人間関係のスキルの目次 | 1.069 | 1.068 | 工事中 | × | 1.062・12-25（+7） | 1.012→1.024・12-14（+45） | - | - | ○ |
| `interpretation.html` | 解釈とは | 1.016 | 1.019 | 工事中 | × | - | - | - | - | ○ |
| `intrinsic-motivation-misreadings.html` | 内発的動機の誤解を、欠けの駆動につなぐ | 1.034 | = | 工事中 | × | 1.024・12-25（+10） | - | - | - | ○ |
| `intrinsic-motivation.html` | 内発的動機とは | 1.071 | 1.073 | 工事中 | × | 1.064・12-23（+7） | 1.016→1.053・12-21（+18） | - | - | 4 行 |
| `julia-potential-hs.html` | 起業家の進み方と、ジュリア集合の式 | 1.028 | = | 工事中 | × | 1.004・12-02（+24） | 1.004→1.027・12-21（+1） | - | - | - |
| `julia-potential.html` | 起業家の漸化式と、ジュリア集合 | 1.219 | = | 工事中 | × | 1.177・12-14（+42） | - | - | - | ○ |
| `julia-set.html` | ジュリア集合とは | 1.022 | 1.023 | 工事中 | × | 1.014・12-25（+8） | - | - | - | ○ |
| `just-feeling.html` | ただ感じるとは | 1.010 | 1.014 | 工事中 | × | - | - | - | - | - |
| `kaken-map.html` | 科研費の審査区分で測った、このサイトの範囲 | 1.033 | 1.034 | 工事中 | × | 1.027・12-25（+6） | - | - | - | - |
| `knowledge-boundaries.html` | 知識の境目とは | 1.009 | 1.011 | 工事中 | × | - | - | - | - | - |
| `knowledge-map.html` | 間にある概念の目次 | 1.040 | 1.041 | 工事中 | × | 1.022・12-14（+18） | - | - | - | - |
| `knowledge-trust.html` | 知への信頼とは | 1.053 | 1.054 | 工事中 | × | 1.015・12-14（+38） | - | - | - | ○ |
| `knowledge-type.html` | ナレッジタイプとは | 1.028 | 1.029 | 工事中 | × | - | - | - | - | ○ |
| `kousou-guide.html` | 構想のやり方 | 1.002 | = | 工事中 | × | - | - | - | - | ○ |
| `kousou.html` | 構想とは | 1.086 | 1.091 | 工事中 | × | 1.042・12-14（+44） | - | - | - | - |
| `lack.html` | 欠けとは | 1.012 | 1.015 | 工事中 | × | - | - | - | - | ○ |
| `ldd-compare.html` | Love駆動開発：ほかの人の論と、どこが違って見えるか | 1.005 | = | 工事中 | × | - | - | - | - | 4 行 |
| `ldd-development.html` | Love駆動開発：開発という語を、この論につなぐ | 1.013 | = | 工事中 | × | - | - | - | - | 5 行 |
| `ldd-drivers.html` | Love駆動開発：経営学の駆動源を、この論につなぐ | 1.010 | = | 工事中 | × | - | - | - | - | 10 行 |
| `ldd-input.html` | Love駆動開発：入力を整える | 1.031 | 1.034 | 工事中 | × | - | - | - | - | 39 行 |
| `ldd-love.html` | Love駆動開発：Love と呼びたいもの | 1.021 | = | 工事中 | × | - | - | - | - | 19 行 |
| `ldd-practice.html` | Love駆動開発：鍛える・修行する | 1.010 | = | 工事中 | × | - | - | - | - | 8 行 |
| `leadership.html` | リーダーシップとは | 1.038 | 1.039 | 工事中 | × | - | - | - | - | ○ |
| `letting-design.html` | デザインさせる方法 — 人や AI に任せるとき、何を渡すか | 1.005 | = | 工事中 | × | - | - | - | - | ○ |
| `life-drivers.html` | 駆動源とは：人生の駆動源は、何として見られてきたか | 1.088 | 1.090 | 工事中 | × | 1.077・12-21（+11） | - | - | - | - |
| `listening-mind.html` | 話を聞いているあいだ、自分の心をどう保つか | 1.003 | 1.006 | 工事中 | × | - | - | - | - | - |
| `looking-closer.html` | 重力の井戸とは：細かく見ていくと、何が起きるか | 1.031 | = | 工事中 | × | 1.003・12-03（+28） | 1.003→1.027・12-21（+4） | - | - | ○ |
| `loss-first.html` | 何が失われないかを先に伝える | 1.012 | 1.011 | 工事中 | × | - | - | - | - | ○ |
| `love-history.html` | Love とは | 1.066 | 1.068 | 工事中 | × | 1.056・12-25（+10） | - | - | - | - |
| `man.html` | 数学の関数を、man の書き方につなぐ | 1.045 | = | 工事中 | × | 1.009・12-04（+36） | 1.009→1.037・12-21（+8） | - | - | ○ |
| `management-drivers.html` | 経営学の考え方は、どこまで効くか | 1.042 | = | 工事中 | × | 1.012・12-04（+30） | 1.012→1.036・12-21（+6） | - | - | 3 行 |
| `material-checklist.html` | 教材としての評価チェックシート | 1.030 | = | 工事中 | × | 1.003・12-04（+27） | 1.003→1.025・12-21（+5） | - | - | - |
| `meeting.html` | 会議とは | 1.020 | 1.019 | 工事中 | × | - | - | - | - | ○ |
| `metacognition.html` | メタ認知とは | 1.056 | 1.064 | 随時更新中（ベータ版） | × | 1.010・12-03（+46） | 1.010→1.041・12-21（+15） | - | 11-22・1.004（+52） | - |
| `method-conditions.html` | プロジェクト手法の適用条件 | 1.039 | 1.038 | 工事中 | × | 1.014・12-10（+25） | 1.014→1.035・12-21（+4） | - | - | ○ |
| `method-design.html` | プロジェクトの進め方をデザインする — どの管理手法を採るか | 1.049 | 1.050 | 工事中 | × | 1.008・12-10（+41） | 1.008→1.035・12-21（+14） | - | - | ○ |
| `method-frameworks.html` | 経営学の分析の枠組みを、いつ・どう使うか — 進め方を組むときの点検の道具として | 1.027 | = | 工事中 | × | 1.003・12-10（+24） | 1.003→1.026・12-21（+1） | - | - | - |
| `method-stages.html` | メンバーの自我の発達段階から、進め方をデザインする | 1.056 | 1.060 | 工事中 | × | 1.023・12-12（+33） | 1.023→1.047・12-21（+9） | - | - | ○ |
| `middle-voice.html` | 中動とは | 1.040 | 1.044 | 工事中 | × | 1.018・12-13（+22） | - | - | 12-01・1.006（+34） | - |
| `mind-in-thinking.html` | 思考は心理の影響を受けるのか | 1.027 | 1.029 | 工事中 | × | - | - | - | - | - |
| `mind-state-words.html` | 心の状態で誤解される言葉の目次 | 1.060 | = | 工事中 | × | 1.055・12-25（+5） | 1.016→1.028・12-14（+32） | - | - | - |
| `mintzberg-schools.html` | ミンツバーグの学派を、駆動源と創造の流れにつなぐ | 1.046 | 1.047 | 工事中 | × | 1.011・12-02（+35） | 1.011→1.039・12-21（+7） | - | - | 62 行 |
| `negative-capability.html` | ネガティブ・ケイパビリティとは | 1.042 | 1.045 | 工事中 | × | 1.002・12-03（+40） | 1.002→1.033・12-21（+9） | - | - | ○ |
| `negotiation.html` | 交渉とは | 1.018 | 1.019 | 工事中 | × | - | - | - | - | - |
| `nemawashi.html` | 根回しとは | 1.018 | = | 工事中 | × | - | - | - | - | ○ |
| `ninja-mind.html` | 忍術の伝書に書かれた、心の持ち方 | 1.025 | 1.024 | 工事中 | × | 1.007・12-14（+18） | - | - | - | ○ |
| `no-road-ahead.html` | 時間とは：時間の向き - 僕の前に道はない | 1.060 | 1.059 | 工事中 | × | 1.021・12-04（+39） | 1.021→1.031・12-14（+29） | - | - | ○ |
| `nonaka-complement-hs.html` | やさしく読む 野中の知識創造 | 1.036 | = | 工事中 | × | 1.005・12-03（+31） | 1.005→1.033・12-21（+3） | - | - | - |
| `nonaka-complement.html` | 野中郁次郎の理想を目指すとき、どこに気をつけるか | 1.078 | 1.077 | 工事中 | × | 1.023・12-03（+55） | 1.023→1.039・12-14（+39） | - | - | ○ |
| `nondual.html` | 不二（非二元）とは | 1.073 | 1.075 | 工事中 | × | 1.062・12-25（+11） | - | - | - | - |
| `orthogonal-axis-tools.html` | 直交する軸とは | 1.042 | 1.044 | 工事中 | × | 1.005・12-01（+37） | 1.035→1.036・12-22（+6） | - | - | - |
| `peirce-love-abduction.html` | パースの創造的な愛とアブダクションを、Love と呼びたいものにつなぐ | 1.075 | = | 工事中 | × | 1.067・12-25（+8） | 1.023→1.036・12-14（+39） | - | 11-14・1.003（+72） | ○ |
| `personality.html` | 性格とは | 1.058 | 1.063 | 工事中 | × | 1.049・12-25（+9） | - | - | - | - |
| `plan.html` | 計画とは | 1.041 | 1.044 | 工事中 | × | 1.028・12-25（+13） | - | - | - | - |
| `production-apparatus.html` | 生産装置の変化 | 1.045 | 1.047 | 工事中 | × | 1.008・12-04（+37） | 1.008→1.019・12-14（+26） | - | - | - |
| `project-guides.html` | プロジェクトのガイドの目次 — ほかのガイドと、このサイト | 1.013 | 1.015 | 工事中 | × | - | - | - | - | - |
| `project-management.html` | プロジェクトマネジメントとは | 1.037 | 1.041 | 工事中 | × | 1.003・12-12（+34） | - | - | - | - |
| `project-pattern-adapter.html` | プロジェクトのデザインパターン：アダプター | 1.010 | 1.012 | 工事中 | × | - | - | - | - | - |
| `project-pattern-facade.html` | プロジェクトのデザインパターン：ファサード | 1.016 | 1.025 | 工事中 | × | - | - | - | - | - |
| `project-pattern-state.html` | プロジェクトのデザインパターン：ステート | 1.022 | 1.023 | 工事中 | × | - | - | - | - | - |
| `project.html` | プロジェクトとは | 1.035 | 1.041 | 工事中 | × | 1.005・12-12（+30） | - | - | - | - |
| `protected-holes.html` | 恐れの種類とは | 1.058 | = | 工事中 | × | 1.050・12-25（+8） | - | - | - | ○ |
| `psyche-asis-loop.html` | 心の動きを、状態の移り変わりで見る（私の場合） | 1.031 | = | 工事中 | × | - | - | 1.022・12-28（+9） | - | ○ |
| `psyche-dynamics.html` | 力動とは | 1.003 | 1.005 | 工事中 | × | - | - | - | - | ○ |
| `psychological-safety-interpersonal.html` | 心理的安全性を、人間関係のスキルにつなぐ | 1.012 | = | 工事中 | × | - | - | - | - | ○ |
| `psychological-safety.html` | 心理的安全性とは | 1.088 | = | 随時更新中（ベータ版） | × | 1.077・12-23（+11） | 1.028→1.060・12-21（+28） | - | 11-14 | 4 行 |
| `psychological-well-being.html` | 心理的ウェルビーイングとは | 1.043 | 1.046 | 工事中 | × | 1.004・12-03（+39） | - | - | - | - |
| `quantum-field-theory.html` | 場の量子論とは | 1.017 | = | 工事中 | × | - | - | - | - | ○ |
| `reasoning.html` | 推論とは | 1.064 | 1.066 | 工事中 | × | 1.020・12-02（+44） | 1.020→1.050・12-21（+14） | - | - | - |
| `requirements-definition.html` | 要件定義とは | 1.011 | 1.014 | 工事中 | × | - | - | - | - | - |
| `requirements-help.html` | 要件定義の標準を、このサイトにつなぐ | 1.011 | 1.014 | 工事中 | × | - | - | - | - | - |
| `rotation-multiplication.html` | 回転の掛け算とは | 1.041 | 1.043 | 工事中 | × | 1.007・12-01（+34） | 1.007→1.018・12-14（+23） | - | - | 4 行 |
| `self-acceptance.html` | 自己受容とは | 1.012 | 1.015 | 工事中 | × | - | - | - | - | - |
| `self-other-boundary.html` | 自他境界とは | 1.045 | 1.047 | 工事中 | × | 1.036・12-25（+9） | - | - | - | - |
| `self-realization.html` | 自己実現とは | 1.062 | 1.064 | 随時更新中（ベータ版） | × | 1.012・12-02（+50） | 1.012→1.049・12-21（+13） | - | 11-28・1.010（+52） | - |
| `self-stage-circle.html` | 能動・受動と Falling を、自他と認知の円に置く（試し） | 1.074 | 1.076 | 工事中 | × | 1.047・12-14（+27） | - | - | 12-02・1.008（+66） | - |
| `service-design-12-1.html` | サービス設計12箇条の第1条を、実際にやる | 1.022 | 1.025 | 工事中 | × | - | - | - | - | - |
| `service-design-12.html` | サービス設計12箇条を、このサイトにつなぐ | 1.016 | 1.018 | 工事中 | × | - | - | - | - | - |
| `service12-lib.html` | サービス設計12箇条で使う、小さなやり方 | 1.007 | 1.010 | 工事中 | × | - | - | - | - | - |
| `shadow.html` | シャドーとは | 1.033 | = | 工事中 | × | - | - | - | - | ○ |
| `shape-of-debt.html` | 負債の形とは | 1.006 | 1.007 | 工事中 | × | - | - | - | - | ○ |
| `shelf-ai-society.html` | AI 社会の諸問題の目次 | 1.024 | 1.027 | 工事中 | × | 1.005・12-13（+19） | - | - | - | - |
| `shelf-love.html` | Love と駆動源の目次 | 1.059 | = | 工事中 | × | 1.032・12-13（+27） | - | - | - | - |
| `shelf-mind.html` | 心の動きの目次 | 1.073 | = | 工事中 | × | 1.046・12-14（+27） | - | - | - | - |
| `shelf-number.html` | 数と回転の目次 | 1.040 | = | 工事中 | × | 1.035・12-25（+5） | - | - | - | - |
| `shelf-org.html` | 経営学と金融の目次 | 1.051 | 1.057 | 工事中 | × | 1.018・12-13（+33） | - | - | - | - |
| `shelf-project-patterns.html` | プロジェクトのデザインパターンの目次 | 1.005 | = | 工事中 | × | - | - | - | - | - |
| `shelf-self.html` | 自我の目次 | 1.046 | 1.047 | 工事中 | × | 1.020・12-13（+26） | - | - | 12-01・1.006（+40） | - |
| `shelf-situation-analysis.html` | 現状分析のやり方の目次 | 1.004 | 1.005 | 工事中 | × | - | - | - | - | - |
| `shelf-translations.html` | 原典の日本語訳の目次 | 1.053 | = | 工事中 | × | 1.033・12-14（+20） | - | - | - | - |
| `shikan.html` | 止観とは | 1.043 | 1.045 | 工事中 | × | 1.003・12-02（+40） | 1.003→1.014・12-14（+29） | - | - | - |
| `signal.html` | 信号とは | 1.017 | 1.019 | 工事中 | × | - | - | - | - | ○ |
| `site-architecture.html` | ページの種類の目次 | 1.112 | = | 工事中 | × | - | - | - | - | ○ |
| `site-c4.html` | このサイトを、C4 モデルにつなぐ | 1.049 | = | 工事中 | × | - | - | - | - | ○ |
| `site-design-patterns.html` | このサイトを、デザインパターンにつなぐ | 1.025 | 1.026 | 工事中 | × | - | - | - | - | ○ |
| `site-dita.html` | このサイトを、DITA につなぐ | 1.045 | = | 工事中 | × | - | - | - | - | ○ |
| `site-evaluation.html` | サイトの評価の目次 | 1.042 | 1.043 | 工事中 | × | 1.037・12-25（+5） | - | - | - | - |
| `site-game-world.html` | このサイトを、ゲームワールドモデルにつなぐ | 1.016 | = | 工事中 | × | - | - | - | - | ○ |
| `site-grimoire.html` | このサイトを、魔導書につなぐ | 1.048 | 1.047 | 工事中 | × | - | - | - | - | ○ |
| `site-history-2.html` | このサイトの歩み：12 月 7 日から | 1.017 | = | 工事中 | × | - | - | - | - | - |
| `site-history.html` | このサイトの歩み：一つにまとめてからの一か月 | 1.020 | = | 工事中 | × | - | - | - | - | - |
| `site-knowledge-type.html` | ナレッジタイプ：ページをコードの部品にたとえる | 1.033 | = | 工事中 | × | - | - | - | - | ○ |
| `site-multiview.html` | このサイトを、四つの設計の描き方につなぐ | 1.022 | 1.021 | 工事中 | × | - | - | - | - | ○ |
| `site-uml.html` | このサイトを、UML につなぐ | 1.069 | 1.071 | 工事中 | × | - | - | - | - | ○ |
| `situation-analysis.html` | プロジェクトの現状分析の目次 — 手法を、何を見るかで分けて並べる | 1.033 | 1.035 | 工事中 | × | 1.008・12-13（+25） | - | - | - | - |
| `society-stages.html` | 自我の発達段階とは：人類や社会に、発達段階はあるのか | 1.036 | 1.038 | 工事中 | × | 1.006・12-05（+30） | 1.006→1.033・12-21（+3） | - | - | - |
| `soft-skills.html` | ソフトスキル・非認知能力とは | 1.042 | 1.044 | 工事中 | × | 1.003・12-02（+39） | 1.003→1.034・12-21（+8） | - | - | - |
| `stages-defense.html` | 自我の発達段階と心理的防衛機制を、海の像につなぐ | 1.058 | = | 工事中 | × | 1.030・12-14（+28） | - | - | - | ○ |
| `stages-screener.html` | ものの見方の広さスクリーナー — 視座・メタ認知・インクルーシブを16問で確かめる | 1.042 | 1.041 | 工事中 | × | 1.011・12-04（+31） | 1.011→1.037・12-21（+5） | - | - | ○ |
| `state-loop-guide.html` | 心の状態遷移の目次 | 1.009 | = | 工事中 | × | - | - | - | - | - |
| `state-loop.html` | 心の状態遷移とは | 1.027 | 1.026 | 工事中 | × | - | - | - | - | ○ |
| `structural-similarity.html` | 構造類似とは | 1.016 | 1.015 | 工事中 | × | - | - | - | - | ○ |
| `subtraction-kinds.html` | 引き算とは | 1.041 | 1.043 | 工事中 | × | 1.008・12-02（+33） | 1.036→1.037・12-22（+4） | - | - | - |
| `surrounding-power.html` | 「個人の能力と思われている周囲の力」とは | 1.007 | 1.012 | 工事中 | × | - | - | - | - | ○ |
| `survival-trust-signals.html` | 生存と信頼の信号とは | 1.015 | 1.020 | 工事中 | × | - | - | - | - | ○ |
| `symbolic-processing.html` | 記号情報処理とは | 1.016 | 1.020 | 工事中 | × | - | - | - | - | ○ |
| `talent-management.html` | 人材管理と、このサイトの読み物 | 1.029 | = | 工事中 | × | - | - | - | - | ○ |
| `theory-frame.html` | プロジェクトデザインの枠 | 1.013 | 1.012 | 工事中 | × | - | - | - | - | ○ |
| `thinking-dispositions.html` | 能力とは：思考を動かす構えと体力 | 1.040 | 1.042 | 工事中 | × | 1.004・12-02（+36） | 1.004→1.034・12-21（+6） | - | - | - |
| `thinking.html` | 思考とは | 1.087 | = | 工事中 | × | 1.072・12-21（+15） | - | - | - | ○ |
| `three-and-seven.html` | なぜ 3 と 7 だけが特別なのか — 可除代数‑意識/組織仮説（読み物） | 1.058 | = | 工事中 | × | 1.019・12-01（+39） | 1.019→1.033・12-14（+25） | - | - | 3 行 |
| `three-axes.html` | 三つの軸で照らすとは | 1.028 | 1.029 | 工事中 | × | - | - | - | - | ○ |
| `time.html` | 時間とは | 1.024 | 1.025 | 工事中 | × | - | - | - | - | ○ |
| `to-james.html` | ジェームズに辿り着くまで | 1.045 | = | 随時更新中（ベータ版） | × | 1.015・12-02（+30） | 1.015→1.026・12-14（+19） | - | - | - |
| `trust-interpersonal.html` | 信頼を、人間関係のスキルにつなぐ | 1.011 | = | 工事中 | × | - | - | - | - | ○ |
| `trust.html` | 信頼とは | 1.075 | 1.074 | 工事中 | × | 1.039・12-21（+36） | - | - | - | ○ |
| `uml-overview.html` | UML 全体図の目次 | 1.006 | 1.009 | 工事中 | × | - | - | - | - | - |
| `uml.html` | UML とは | 1.037 | 1.038 | 工事中 | × | - | - | - | - | ○ |
| `unconscious.html` | 無意識とは | 1.009 | 1.011 | 工事中 | × | - | - | - | - | ○ |
| `unmeasured-abilities.html` | 頭の能力の、まだ測られていない所 | 1.013 | = | 工事中 | × | - | - | - | - | ○ |
| `unsupported-ability-models.html` | 能力とは：広く知られたが、測定で残らなかった分け方 | 1.035 | 1.037 | 工事中 | × | 1.002・12-02（+33） | 1.002→1.026・12-21（+9） | - | - | - |
| `value.html` | 価値とは | 1.018 | 1.021 | 工事中 | × | - | - | - | - | ○ |
| `via-vulnerability.html` | 脆弱性から、全体を知る | 1.043 | = | 工事中 | × | 1.037・12-25（+6） | - | - | - | ○ |
| `vulnerability-questions.html` | 脆弱性を見つめる問いと、使う先 | 1.014 | 1.013 | 工事中 | × | - | - | - | - | ○ |
| `vulnerability.html` | 脆弱性とは | 1.018 | 1.021 | 工事中 | × | - | - | - | - | ○ |
| `what-is-service-design-12.html` | サービス設計12箇条とは | 1.010 | 1.013 | 工事中 | × | - | - | - | - | - |
| `what-to-use-when.html` | 困りごとから引く、このサイトの目次 — やり方と見方のページを、場面ごとに並べる | 1.012 | 1.014 | 工事中 | × | - | - | - | - | - |
| `witness-and-code.html` | 自己を、計算機科学の言葉につなぐ | 1.016 | = | 工事中 | × | - | - | - | - | ○ |
| `witness.html` | 目撃者とは | 1.034 | 1.035 | 工事中 | × | - | - | - | - | - |
| `zen-circle-hs.html` | 禅の円を、高校の数学で読む | 1.054 | = | 工事中 | × | 1.020・12-01（+34） | 1.020→1.032・12-14（+22） | - | - | - |

## 原典の訳

| ページ | 題 | 版 | main | 状態 | 検索 | AI 全体 | AI 差分 | しっくり感 | SEO | 英語 |
|---|---|---|---|---|---|---|---|---|---|---|
| `buckle-history-of-civilization-ja.html` | バックル『イギリス文明史』（1857）の、統計が示す規則性の所を、日本語で読む | 1.029 | = | 随時更新中（ベータ版） | × | 1.009・12-14（+20） | - | - | - | - |
| `carus-onslaught-on-necessity-ja.html` | ケーラス「パース氏の必然論への猛攻」を、日本語で読む | 1.029 | = | 随時更新中（ベータ版） | × | 1.009・12-14（+20） | - | - | - | - |
| `clausius-art-der-bewegung-ja.html` | クラウジウス「熱と呼ぶ運動の種類について」（1857）を、日本語で読む | 1.029 | = | 随時更新中（ベータ版） | × | 1.009・12-14（+20） | - | - | - | - |
| `clausius-bewegende-kraft-der-warme-ja.html` | クラウジウス「熱の動力について」（1850）を、日本語で読む | 1.029 | = | 随時更新中（ベータ版） | × | 1.009・12-14（+20） | - | - | - | - |
| `darwin-historical-sketch-ja.html` | ダーウィン「歴史的概略」（『種の起源』第 3 版の巻頭）を、日本語で読む | 1.030 | = | 随時更新中（ベータ版） | × | 1.009・12-14（+21） | - | - | - | - |
| `darwin-wallace-1858-ja.html` | ダーウィンとウォレスのリンネ協会の論文（1858）を、日本語で読む | 1.029 | = | 随時更新中（ベータ版） | × | 1.009・12-14（+20） | - | - | - | - |
| `draper-intellectual-development-ja.html` | ドレイパー『ヨーロッパの知的発展の歴史』（1863）の第 10 章「東方の信仰の時代」を、日本語で読む | 1.029 | = | 随時更新中（ベータ版） | × | 1.009・12-14（+20） | - | - | - | - |
| `hamilton-philosophy-of-the-unconditioned-ja.html` | ハミルトン「無条件者の哲学について」（1829）を、日本語で読む | 1.030 | = | 随時更新中（ベータ版） | × | 1.009・12-14（+21） | - | - | - | - |
| `helmholtz-erhaltung-der-kraft-ja.html` | ヘルムホルツ『力の保存について』（1847）を、日本語で読む | 1.029 | = | 随時更新中（ベータ版） | × | 1.009・12-14（+20） | - | - | - | - |
| `herapath-mathematical-physics-ja.html` | ヘラパス『数理物理学』（1847）の、気体の運動論の所を、日本語で読む | 1.031 | = | 随時更新中（ベータ版） | × | 1.010・12-14（+21） | - | - | - | - |
| `herschel-quetelet-probabilities-ja.html` | ハーシェル「ケトレーの確率論」（1850）を、日本語で読む | 1.032 | = | 随時更新中（ベータ版） | × | 1.011・12-14（+21） | - | - | - | - |
| `james-substance-and-shadow-ja.html` | ジェイムズ（父）『実体と影』の「創造的な愛」の所を、日本語で読む | 1.029 | = | 随時更新中（ベータ版） | × | 1.009・12-14（+20） | - | - | - | - |
| `kolliker-darwinsche-schopfungstheorie-ja.html` | ケリカー「ダーウィンの創造説について」（1864）を、日本語で読む | 1.030 | = | 随時更新中（ベータ版） | × | 1.010・12-14（+20） | - | - | - | - |
| `kronig-theorie-der-gase-ja.html` | クレーニッヒ「気体の理論の大要」（1856）を、日本語で読む | 1.032 | = | 随時更新中（ベータ版） | × | 1.012・12-14（+20） | - | - | - | - |
| `mandeville-grumbling-hive-ja.html` | マンデヴィル『蜂の寓話』（1714）の詩「ぶつぶつ言う蜂の巣」を、日本語で読む | 1.031 | = | 随時更新中（ベータ版） | × | 1.010・12-14（+21） | - | - | - | - |
| `mansel-limits-of-religious-thought-ja.html` | マンセル『宗教的思考の限界』（1858）の序文を、日本語で読む | 1.030 | = | 随時更新中（ベータ版） | × | 1.010・12-14（+20） | - | - | - | - |
| `maxwell-dynamical-theory-of-gases-ja.html` | マクスウェル「気体の動力学的理論の例解」（1860）を、日本語で読む | 1.029 | = | 随時更新中（ベータ版） | × | 1.009・12-14（+20） | - | - | - | - |
| `mill-examination-of-hamilton-ja.html` | ミル『ハミルトン哲学の検討』（1865）の第 VII 章を、日本語で読む | 1.030 | = | 随時更新中（ベータ版） | × | 1.009・12-14（+21） | - | - | - | - |
| `naegeli-abstammungslehre-ja.html` | ネーゲリ『由来論の機械論的・生理学的理論』（1884）の、序論と内的な原因の所を、日本語で読む | 1.029 | = | 随時更新中（ベータ版） | × | 1.009・12-14（+20） | - | - | - | - |
| `newcomb-political-economy-ja.html` | ニューカム『政治経済学原理』の利己心と慈善の所を、日本語で読む | 1.029 | = | 随時更新中（ベータ版） | × | 1.009・12-14（+20） | - | - | - | - |
| `peirce-evolutionary-love-ja.html` | パース「進化的な愛」を、日本語で読む | 1.061 | = | 随時更新中（ベータ版） | × | 1.039・12-14（+22） | - | - | - | - |
| `peirce-glassy-essence-ja.html` | パース「人間のガラスのような本質」を、日本語で読む | 1.030 | = | 随時更新中（ベータ版） | × | 1.009・12-14（+21） | - | - | - | - |
| `peirce-law-of-mind-ja.html` | パース「心の法則」を、日本語で読む | 1.032 | = | 随時更新中（ベータ版） | × | 1.011・12-14（+21） | - | - | - | - |
| `quetelet-lettres-probabilites-ja.html` | ケトレー『確率論についての書簡』（1846）の、平均と誤差の所を、日本語で読む | 1.030 | = | 随時更新中（ベータ版） | × | 1.009・12-14（+21） | - | - | - | - |
| `rankine-mechanical-action-of-heat-ja.html` | ランキン「熱の力学的作用について」（1850）を、日本語で読む | 1.032 | = | 随時更新中（ベータ版） | × | 1.010・12-14（+22） | - | - | - | - |
| `thomson-heat-ja.html` | トムソン「熱」（『ブリタニカ百科事典』第 9 版・1880）を、日本語で読む | 1.032 | = | 随時更新中（ベータ版） | × | 1.028・12-21（+4） | - | - | - | - |
| `weismann-significance-of-sexual-reproduction-ja.html` | ヴァイスマン「自然選択の理論における有性生殖の意味」（1886）を、日本語で読む | 1.033 | = | 随時更新中（ベータ版） | × | 1.012・12-14（+21） | - | - | - | - |
| `william-james-self-ja.html` | ウィリアム・ジェームズの「I と Me」を、原典で読む | 1.030 | = | 随時更新中（ベータ版） | × | 1.008・12-14（+22） | - | - | - | - |

## 英語版

版は数えない。main：= 同じ・≠ 違う・- 無い。元の版：訳したときの日本語版。ずれ：そのあと日本語の正本で変わった行の数（○ は 0）。

| ページ | 題 | main | 状態 | 検索 | SEO | 元の版 | ずれ |
|---|---|---|---|---|---|---|---|
| `abilities-en.html` | Contents: Abilities | - | Under construction | × | - | 1.066 | ○ |
| `agile-en.html` | What Is Agile? | - | Under construction | × | - | 1.017 | ○ |
| `asis-tobe-loops-en.html` | How the Project Design Flow Is Made — How to Make a Design Method, and When to Review It | - | Updated over time (beta) | × | - | 1.036 | ○ |
| `beauty-en.html` | What Is Beauty? | - | Under construction | × | - | 1.051 | ○ |
| `boundary-objects-ai-en.html` | Connecting the Theory of Boundary Objects to Settings of Work with AI | - | Under construction | × | - | 1.019 | ○ |
| `business-words-en.html` | Love-Driven Development: Where are the words of business misunderstood? | ≠ | Updated over time (beta) | ○ | 12-16 | 1.003 | 63 行 |
| `c4-model-en.html` | What Is the C4 Model? | - | Under construction | × | - | 1.033 | ○ |
| `cognitive-abilities-en.html` | Contents: Cognitive Abilities | - | Under construction | × | - | 1.051 | ○ |
| `compassion-en.html` | What Is Compassion? | - | Under construction | × | - | 1.019 | ○ |
| `comprehension-debt-term-en.html` | What Is Comprehension Debt? | - | Under construction | × | - | 1.069 | ○ |
| `conflict-en.html` | What Is Conflict? | - | Under construction | × | - | 1.017 | ○ |
| `creation-definition-en.html` | Definitions of Creation | - | Under construction | × | - | 1.015 | ○ |
| `creation-definition-five-stages-en.html` | Telling Definitions of Creation and the Five Stages Apart by Name | - | Under construction | × | - | 1.009 | ○ |
| `creation-framework-en.html` | Current State Analysis Framework for Creation: Seeing What Is Taking Shape in Five Words | ≠ | Updated over time (beta) | ○ | 12-26 | 1.042 | 92 行 |
| `creation-framework-use-en.html` | How to Use the Current State Analysis Framework for Creation: Seeing What Is Happening Now, and Where, in Three Steps | ≠ | Updated over time (beta) | ○ | 12-26 | 1.034 | 1 行 |
| `creative-thinking-en.html` | What Is Creative Thinking? | ≠ | Updated over time (beta) | ○ | 12-14 | 1.057 | 145 行 |
| `debt-shapes-en.html` | The Shape of Debt Across Code, Management, Mind and Comprehension | - | Under construction | × | - | 1.017 | ○ |
| `decision-circle-en.html` | Seeing the Act of Deciding with a Circle and Two Axes (Provisional Idea 1) | - | Under construction | × | - | 1.004 | ○ |
| `decision-guide-en.html` | How to Make a Decision — Six Moves, from Before Deciding to After | - | Updated over time (beta) | × | - | 1.012 | ○ |
| `decision-stopping-en.html` | When to Stop Looking, Decide, and Revisit: Five Theories of Decision-Making | - | Under construction | × | - | 1.006 | ○ |
| `design-en.html` | What Is Design? | - | Under construction | × | - | 1.057 | ○ |
| `design-patterns-en.html` | What Is a Design Pattern? | - | Under construction | × | - | 1.015 | ○ |
| `development-en.html` | What Is Development? | - | Under construction | × | - | 1.013 | ○ |
| `developmental-stages-en.html` | What Are Developmental Stages? | - | Under construction | × | - | 1.116 | ○ |
| `dita-en.html` | What Is DITA? | - | Under construction | × | - | 1.032 | ○ |
| `effectuation-en.html` | What Is Effectuation? | - | Under construction | × | - | 1.041 | ○ |
| `emotional-contagion-en.html` | What Is Emotional Contagion? | - | Under construction | × | - | 1.017 | ○ |
| `emotional-processing-en.html` | What Is Emotional Processing? | - | Under construction | × | - | 1.089 | ○ |
| `emotional-processing-mine-en.html` | The Process of Emotional Processing | - | Under construction | × | - | 1.014 | ○ |
| `empathy-interpersonal-en.html` | Reading Empathy Through the Four Stages of Interpersonal Skills | - | Under construction | × | - | 1.012 | ○ |
| `enneagram-en.html` | What Is the Enneagram? | - | Under construction | × | - | 1.054 | ○ |
| `euler-unfolded-en.html` | What Euler's Identity Folded Up | - | Under construction | × | - | 1.087 | ○ |
| `falling-en.html` | What Is Falling? | - | Under construction | × | - | 1.072 | ○ |
| `fundamental-theorem-of-algebra-analogy-en.html` | Thinking About Structural Similarity from the Fundamental Theorem of Algebra | - | Under construction | × | - | 1.037 | ○ |
| `good-self-destruction-en.html` | The Self-Destruction of the Good | - | Under construction | × | - | 1.038 | ○ |
| `gravity-love-en.html` | Isn't love like gravity? — A center that does not move, where nothing is, that cannot be seen from itself, and yet turns everything | ≠ | Under construction | × | - | - | 6 行 |
| `gravity-well-en.html` | What Is a Gravity Well | - | Under construction | × | - | 1.059 | ○ |
| `heart-sutra-en.html` | What Is the Heart Sutra? | - | Under construction | × | - | 1.039 | ○ |
| `human-information-processing-en.html` | Connecting the Words of Human Information Processing to the Map of What Is Consciousness | - | Under construction | × | - | 1.013 | ○ |
| `influences-en.html` | Theories and Books That Influenced pjdhiro | ≠ | Under construction | × | - | 1.041 | 1 行 |
| `influences-psychology-en.html` | Theories and Books That Influenced pjdhiro | = | - | × | - | - | - |
| `information-processing-en.html` | What Is Information Processing? | - | Under construction | × | - | 1.049 | ○ |
| `information-processing-patterns-en.html` | Design Patterns of Information Processing | - | Under construction | × | - | 1.025 | ○ |
| `insight-en.html` | What Is Insight? | ≠ | Under construction | × | - | 1.006 | 15 行 |
| `interpersonal-abilities-en.html` | Connecting Research on Abilities for Relating to People with Interpersonal Skills | - | Under construction | × | - | 1.052 | ○ |
| `interpersonal-skills-en.html` | Contents: Interpersonal Skills | - | Under construction | × | - | 1.069 | ○ |
| `interpretation-en.html` | What Is Interpretation? | - | Under construction | × | - | 1.016 | ○ |
| `intrinsic-motivation-en.html` | What Is Intrinsic Motivation? | ≠ | Under construction | × | - | 1.067 | 4 行 |
| `intrinsic-motivation-misreadings-en.html` | Misreadings of Intrinsic Motivation, Read Through the Drive of Lack | - | Under construction | × | - | 1.034 | ○ |
| `julia-potential-en.html` | The Entrepreneur's Recurrence Relation, and Julia Sets | - | Under construction | × | - | 1.219 | ○ |
| `julia-set-en.html` | What Is the Julia Set? | - | Under construction | × | - | 1.022 | ○ |
| `knowledge-trust-en.html` | What Is Trust in Knowledge? | - | Under construction | × | - | 1.053 | ○ |
| `knowledge-type-en.html` | What Is a Knowledge Type? | - | Under construction | × | - | 1.028 | ○ |
| `kousou-guide-en.html` | How to Do Kōsō (Conceiving) | - | Under construction | × | - | 1.002 | ○ |
| `lack-en.html` | What Is Lack? | - | Under construction | × | - | 1.010 | ○ |
| `ldd-compare-en.html` | Love-Driven Development: Where It Looks Different from Other People's Theories | = | Under construction | × | - | 1.001 | 4 行 |
| `ldd-concept-en.html` | Definition of Love-Driven Development — What it sees as the driving source, and what the name points to | ≠ | Under construction | × | - | 1.024 | 40 行 |
| `ldd-creation-en.html` | Love-Driven Development: What shape does creation take? | ≠ | Updated over time (beta) | ○ | 12-16 | 1.001 | 42 行 |
| `ldd-development-en.html` | Love-Driven Development: How It Sees Development | ≠ | Under construction | × | - | 1.005 | 5 行 |
| `ldd-drivers-en.html` | Love-Driven Development: What Has Management Studies Seen as the Driving Source? | = | Under construction | × | - | 1.006 | 10 行 |
| `ldd-input-en.html` | Love-Driven Development: Arranging the Input | ≠ | Under construction | × | - | 1.024 | 39 行 |
| `ldd-love-en.html` | Love-Driven Development: What I Want to Call Love | ≠ | Under construction | × | - | 1.015 | 19 行 |
| `ldd-physics-en.html` | Love-Driven Development: How far does it resemble physics in structure? | ≠ | Updated over time (beta) | ○ | 12-16 | 1.024 | 21 行 |
| `ldd-practice-en.html` | Love-Driven Development: Training and Practice | ≠ | Under construction | × | - | 1.007 | 8 行 |
| `ldd-unconscious-en.html` | Love-Driven Development: What is the unconscious? | = | Updated over time (beta) | ○ | 12-16 | 1.001 | 47 行 |
| `ldd-viewpoints-en.html` | Love-Driven Development: Seen from five viewpoints | ≠ | Updated over time (beta) | ○ | 12-16 | 1.014 | 82 行 |
| `leadership-en.html` | What Is Leadership? | - | Under construction | × | - | 1.038 | ○ |
| `letting-design-en.html` | How to Have Others Design — What to Hand Over When Entrusting Design to People or AI | - | Under construction | × | - | 1.005 | ○ |
| `looking-closer-en.html` | What Is a Gravity Well: What Happens When You Look Ever Closer? | - | Under construction | × | - | 1.031 | ○ |
| `loss-first-en.html` | Say First What Will Not Be Lost | - | Under construction | × | - | 1.012 | ○ |
| `love-driven-dev-en.html` | What I Want to Call Love-Driven Development β | ≠ | Updated over time (beta) | ○ | 12-14 | 1.312 | 1883 行 |
| `love-driven-dev-refs-en.html` | What I Want to Call Love-Driven Development: Sources and references | ≠ | Updated over time (beta) | ○ | 12-16 | 1.029 | 1 行 |
| `love-trajectory-en.html` | A Year of Making the App Called Me Readable — Putting One's Own Way of Working into Words, with AI | - | Updated over time (beta) | × | - | 1.047 | ○ |
| `man-en.html` | Reading Math Functions in the Style of Man Pages | - | Under construction | × | - | 1.045 | ○ |
| `management-drivers-en.html` | How Far Do the Ideas of Management Studies Work? | ≠ | Under construction | × | - | 1.040 | 3 行 |
| `meeting-en.html` | What Is a Meeting? | - | Under construction | × | - | 1.020 | ○ |
| `metadesign-en.html` | What Is Metadesign? — Designing How Design Proceeds, and Environments That Users Can Remake | - | Updated over time (beta) | × | - | 1.015 | ○ |
| `metadesign-names-en.html` | Telling Kinds of Metadesign Apart by Name — In the Age of AI, Who Designs What? | - | Updated over time (beta) | × | - | 1.010 | ○ |
| `method-conditions-en.html` | Conditions for Applying Project Methods | - | Under construction | × | - | 1.039 | ○ |
| `method-design-en.html` | Designing How a Project Proceeds — Which Management Method to Take | - | Under construction | × | - | 1.049 | ○ |
| `method-stages-en.html` | Designing the Way Forward from Members' Developmental Stages | - | Under construction | × | - | 1.056 | ○ |
| `mintzberg-schools-en.html` | Mintzberg's Schools, Seen Through Driving Sources and the Flow of Creation | ≠ | Under construction | × | - | 1.042 | 62 行 |
| `negative-capability-en.html` | What Is Negative Capability? | - | Under construction | × | - | 1.042 | ○ |
| `nemawashi-en.html` | What Is Nemawashi? | - | Under construction | × | - | 1.018 | ○ |
| `ninja-mind-en.html` | How to Hold One's Mind, as Written in the Books of the Ninja Arts | - | Under construction | × | - | 1.025 | ○ |
| `no-road-ahead-en.html` | What Is Time?: The Direction of Time — There Is No Road Ahead of Me | - | Under construction | × | - | 1.060 | ○ |
| `nonaka-complement-en.html` | Aiming for Ikujiro Nonaka's Ideal: What to Watch Out For | - | Under construction | × | - | 1.077 | ○ |
| `peirce-love-abduction-en.html` | Connecting Peirce's Creative Love and Abduction with What pjdhiro Wants to Call Love | - | Under construction | × | - | 1.075 | ○ |
| `project-word-misreadings-en.html` | Where Do Project Words Get Misread? | - | Updated over time (beta) | × | - | 1.009 | ○ |
| `protected-holes-en.html` | What Are the Kinds of Fear? | - | Under construction | × | - | 1.058 | ○ |
| `psyche-asis-en.html` | People Side of Current State Analysis: Five Views of the Mind | ≠ | Updated over time (beta) | ○ | 12-22 | 1.209 | 224 行 |
| `psyche-asis-loop-en.html` | Seeing Movements of the Mind as State Transitions: My Way | - | Under construction | × | - | 1.031 | ○ |
| `psyche-asis-summary-en.html` | People Side of Current State Analysis: Contents Page | - | Updated over time (beta) | × | - | 1.045 | ○ |
| `psyche-dynamics-en.html` | What Are Psychodynamics? | - | Under construction | × | - | 1.003 | ○ |
| `psyche-effectuation-en.html` | The Fine-Grained Knowledge It Takes to Put Effectuation into Practice | - | Updated over time (beta) | × | - | 1.088 | ○ |
| `psychological-safety-en.html` | What Is Psychological Safety | ≠ | Updated over time (beta) | × | 11-14 | 1.082 | 4 行 |
| `psychological-safety-interpersonal-en.html` | Reading Psychological Safety Through the Four Stages of Interpersonal Skills | - | Under construction | × | - | 1.012 | ○ |
| `quantum-field-theory-en.html` | What Is Quantum Field Theory? | - | Under construction | × | - | 1.017 | ○ |
| `reading-directions-en.html` | Notes from Claude to LLMs | - | Updated over time (beta) | × | - | 1.084 | ○ |
| `rotation-multiplication-en.html` | What Is the Multiplication of Rotations? | = | Under construction | × | - | 1.040 | 4 行 |
| `saintification-en.html` | Saintification: Words That Kept Only Their Good Meaning | - | Updated over time (beta) | × | - | 1.014 | ○ |
| `shadow-en.html` | What Is the Shadow (Jung)? | - | Under construction | × | - | 1.033 | ○ |
| `shape-of-debt-en.html` | What Is the Shape of Debt? | - | Under construction | × | - | 1.006 | ○ |
| `signal-en.html` | What Is a Signal? | - | Under construction | × | - | 1.017 | ○ |
| `site-architecture-en.html` | Contents: Types of Pages | - | Under construction | × | - | 1.112 | ○ |
| `site-c4-en.html` | Connecting This Site to the C4 Model | - | Under construction | × | - | 1.049 | ○ |
| `site-design-patterns-en.html` | Connecting This Site to Design Patterns | - | Under construction | × | - | 1.025 | ○ |
| `site-dita-en.html` | Connecting This Site to DITA | - | Under construction | × | - | 1.045 | ○ |
| `site-game-world-en.html` | Connecting This Site to a Game World Model | - | Under construction | × | - | 1.016 | ○ |
| `site-grimoire-en.html` | Connecting This Site to a Grimoire | - | Under construction | × | - | 1.048 | ○ |
| `site-knowledge-type-en.html` | Knowledge Types: Comparing Pages to Parts of Code | - | Under construction | × | - | 1.033 | ○ |
| `site-multiview-en.html` | Connecting This Site to Four Ways of Drawing a Design | - | Under construction | × | - | 1.022 | ○ |
| `site-uml-en.html` | Connecting This Site to UML | - | Under construction | × | - | 1.069 | ○ |
| `stage-descriptions-en.html` | Cook-Greuter's Stage Descriptions | - | Updated over time (beta) | × | - | 1.012 | ○ |
| `stages-defense-en.html` | Reading Ego Development Stages and Defense Mechanisms Through the Image of the Sea | - | Under construction | × | - | 1.058 | ○ |
| `stages-screener-en.html` | Breadth-of-View Screener — Checking Standpoint, Metacognition and Inclusion with 16 Questions | - | Under construction | × | - | 1.042 | ○ |
| `state-loop-en.html` | What Are State Transitions of the Mind? | - | Under construction | × | - | 1.027 | ○ |
| `structural-similarity-en.html` | What Is Structural Similarity? | - | Under construction | × | - | 1.016 | ○ |
| `surrounding-power-en.html` | What Is the Power of the Surroundings Taken for Personal Ability? | - | Under construction | × | - | 1.007 | ○ |
| `survival-trust-signals-en.html` | Signals of Survival and Trust | - | Under construction | × | - | 1.015 | ○ |
| `susumekata-en.html` | Project Design Theory: Contents | - | Updated over time (beta) | × | - | 1.184 | ○ |
| `symbolic-processing-en.html` | What Is Symbolic Information Processing? | - | Under construction | × | - | 1.016 | ○ |
| `talent-management-en.html` | Talent Management, and the Readers of This Site | - | Under construction | × | - | 1.029 | ○ |
| `theory-frame-en.html` | The Frame of Project Design | - | Under construction | × | - | 1.013 | ○ |
| `thinking-en.html` | What Is Thinking? | - | Under construction | × | - | 1.087 | ○ |
| `three-and-seven-en.html` | Why Are Only 3 and 7 Special? — The Division Algebra–Consciousness/Organization Hypothesis | = | Under construction | × | - | 1.056 | 3 行 |
| `three-axes-en.html` | What Is Illuminating with Three Axes? | - | Under construction | × | - | 1.028 | ○ |
| `time-en.html` | What Is Time? | - | Under construction | × | - | 1.024 | ○ |
| `trust-en.html` | What Is Trust | - | Under construction | × | - | 1.074 | ○ |
| `trust-interpersonal-en.html` | Reading Trust Through the Four Stages of Interpersonal Skills | - | Under construction | × | - | 1.011 | ○ |
| `uml-en.html` | What Is UML? | - | Under construction | × | - | 1.037 | ○ |
| `unconscious-en.html` | What Is the Unconscious? | - | Under construction | × | - | 1.009 | ○ |
| `unmeasured-abilities-en.html` | What Has Not Yet Been Measured in Cognitive Abilities | - | Under construction | × | - | 1.013 | ○ |
| `value-en.html` | What Is Value? | - | Under construction | × | - | 1.018 | ○ |
| `via-vulnerability-en.html` | Knowing the Whole from Its Vulnerabilities | - | Under construction | × | - | 1.043 | ○ |
| `vibe-to-code-en.html` | pjdhiro's Way, Set Beside Vibe to Code | - | Updated over time (beta) | × | - | 1.044 | ○ |
| `vulnerability-en.html` | What Is Vulnerability | - | Under construction | × | - | 1.018 | ○ |
| `vulnerability-questions-en.html` | Questions for Looking at Vulnerability, and Where to Use Them | - | Under construction | × | - | 1.014 | ○ |
| `wef-2027-skills-en.html` | Skills Required in 2032, and the Readers of This Site: 16 Skills from the Future of Jobs Report 2027 | ≠ | Updated over time (beta) | ○ | 12-28 | 1.003 | 220 行 |
| `what-is-interpersonal-skills-en.html` | What Are Interpersonal Skills? | - | Updated over time (beta) | × | - | 1.040 | ○ |
| `witness-and-code-en.html` | Connecting the Self to the Language of Computer Science | - | Under construction | × | - | 1.016 | ○ |
| `ai-cherny-12-en.html` | AI Collaboration Status Test: A One-Person Repo Against the 12 Ways Boris Cherny, Creator of Claude Code, Uses It | - | Polishing, content settled | × | - | 1.015 | ○ |
| `ai-collab-en.html` | How the Collaboration with AI Proceeds: How pjdhiro and Claude Write This Site | ≠ | Updated over time (beta) | ○ | 12-16 | 1.034 | 14 行 |
| `ai-comprehension-debt-en.html` | AI and Comprehension Debt: See as a Whole Where to Borrow and Where to Repay | - | Updated over time (beta) | × | - | 1.041 | ○ |
| `ai-kabeuchi-en.html` | An AI Sounding Board for Research — The Blind Men and the Elephant: Layer One-Sided Theories to See the Whole | ≠ | Updated over time (beta) | ○ | 12-14 | 1.046 | 63 行 |
| `ai-kabeuchi-self-en.html` | An AI Sounding Board for Self-Analysis: Use the AI's Ordinary Reading as a Sample | ≠ | Updated over time (beta) | ○ | 12-14 | 1.029 | 25 行 |
| `shelf-ai-collab-en.html` | Ways of Collaborating with AI: A Collection of Notes from the project of building a theory of project design | ≠ | Updated over time (beta) | ○ | 12-20 | 1.003 | 16 行 |
