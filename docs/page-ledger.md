# ページの台帳

<!-- 生成物。手で直さない。python3 scripts/page-ledger.py で作り直す。commit のたびには作り直さない（版と main は動き続ける）ので、見る前・SEO やレビューを記録したとき・セッションの終わりに作り直す。merge で食い違ったら、作り直して取る -->

作った日：2026-12-29（main は、そのときの手元の origin/main）。

公開のページごとに、版・main に出ている版・状態・検索・レビュー・しっくり感・SEO を一つに並べる（2026-12-14）。

- 版：ver. 1.xxx（`pd/scripts/reader_version.py`。正本とひな形に触れた commit で 0.001）。英語版は数えない。
- main：origin/main に出ている版。= は今の版と同じ、- は main に無い（手元の origin/main で見る）。
- 状態：ページの頭の「状態：」（工事中／推敲中・内容確定／随時更新中（ベータ版）ほか）。検索：○ 出す／× noindex。
- AI 全体・AI 差分・しっくり感：いちばん新しいものの版と日付（`pd/content/reviews.json`）。（+N）は、そのあと N 版進んだ。
- SEO：検索の入口として整え終えた日と版（`docs/page-ledger-seo.tsv`。`python3 scripts/page-ledger.py seo <ページ>` で足す）。物差しは `docs/seo-pages.md`。
- 形式：様式・文章量・表記と部品だけを見て、そろえ終えた日と版（`docs/page-ledger-form.tsv`。`python3 scripts/page-ledger.py form <ページ>` で足す）。中身のレビューではないので、帯の「最終レビュー」は進めない。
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

| ページ | 題 | 版 | main | 状態 | 検索 | AI 全体 | AI 差分 | しっくり感 | SEO | 形式 |
|---|---|---|---|---|---|---|---|---|---|---|
| `ai-10x-2027.html` | AI 協働状況のテスト：Claude Code と一人の repo を、Gil の 2027 年の見立てに照らす | 1.050 | = | 随時更新中（ベータ版） | ○ | 1.041・12-25（+9） | - | - | - | - |
| `ai-cherny-12.html` | AI 協働状況のテスト：一人の repo の作業を、Claude Code を作った Boris Cherny の 12 項目に照らす | 1.014 | = | 推敲中・内容確定 | ○ | 1.005・12-25（+9） | - | - | - | - |
| `ai-collab.html` | AI協働の進め方：pjdhiro と Claude が、このサイトを書くやり方 | 1.047 | = | 随時更新中（ベータ版） | ○ | 1.042・12-25（+5） | - | - | 12-16・1.016（+31） | - |
| `ai-comprehension-debt.html` | AI と理解負債：どこで借りて、どこで返すかを、全体で見る | 1.040 | = | 随時更新中（ベータ版） | ○ | 1.035・12-25（+5） | - | - | - | - |
| `ai-kabeuchi-self.html` | AI 壁打ちで自己分析：AI の平凡な読みを、自分を読む見本にする | 1.048 | = | 随時更新中（ベータ版） | ○ | 1.041・12-25（+7） | - | - | 12-14・1.007（+41） | - |
| `ai-kabeuchi.html` | AI 壁打ちを調査に使う — 群盲象を評す：一面ずつの論を重ねて、全体の形を見る | 1.069 | = | 随時更新中（ベータ版） | ○ | 1.062・12-25（+7） | - | - | 12-14・1.016（+53） | - |
| `asis-tobe-loops.html` | プロジェクトデザインフローの作り方 — デザインの方法を、どう作り、いつ見直すか | 1.035 | = | 随時更新中（ベータ版） | ○ | - | - | - | 12-26・1.029（+7） | - |
| `business-words.html` | Love駆動開発：事業の言葉を、心の言葉につなぐ | 1.050 | 1.052 | 随時更新中（ベータ版） | ○ | 1.039・12-25（+11） | - | - | 12-16・1.010（+40） | - |
| `creation-framework-use.html` | 創造の現状分析フレームワーク（やり方） — 物事のいまどこで何が起きているかを、三つの手順で見る | 1.035 | = | 随時更新中（ベータ版） | ○ | 1.026・12-25（+9） | - | - | 12-22・1.010（+26） | - |
| `creation-framework.html` | 創造の現状分析フレームワークとは — 物事が生まれる動きを、五つの語で見る枠 | 1.049 | = | 随時更新中（ベータ版） | ○ | 1.033・12-25（+16） | - | - | 12-22・1.006（+44） | - |
| `decision-guide.html` | 意思決定のやり方 — 決める前から決めたあとまでの、六つの動き | 1.011 | = | 随時更新中（ベータ版） | ○ | - | - | - | 12-26・1.006（+6） | - |
| `ldd-concept.html` | Love駆動開発の定義 — 何を駆動源と見て、何を指す名前か | 1.036 | 1.034 | 随時更新中（ベータ版） | ○ | 1.026・12-25（+10） | - | - | 12-21・1.002（+35） | - |
| `ldd-creation.html` | Love駆動開発：創造は、どんな形をしているのか | 1.035 | = | 随時更新中（ベータ版） | ○ | 1.027・12-25（+8） | - | - | 12-16・1.008（+27） | - |
| `ldd-physics.html` | Love駆動開発：物理と、構造はどこまで似ているか | 1.032 | = | 随時更新中（ベータ版） | ○ | 1.028・12-25（+4） | - | - | 12-16・1.010（+22） | - |
| `ldd-unconscious.html` | Love駆動開発：信頼や愛の感じは、どこから来るのか | 1.031 | = | 随時更新中（ベータ版） | ○ | 1.027・12-25（+4） | - | - | 12-16・1.008（+23） | - |
| `ldd-viewpoints.html` | Love駆動開発：五つの視点で見る | 1.047 | 1.048 | 随時更新中（ベータ版） | ○ | 1.039・12-25（+8） | - | - | 12-16・1.014（+33） | - |
| `love-driven-dev-refs.html` | Love駆動開発の出典の目次 | 1.035 | = | 随時更新中（ベータ版） | ○ | 1.030・12-25（+5） | - | - | 12-16・1.008（+27） | - |
| `love-driven-dev.html` | Love駆動開発と呼びたいもの β | 1.465 | 1.467 | 随時更新中（ベータ版） | ○ | 1.289・12-04（+176） | - | - | 12-14・1.378（+87） | 12-29・1.464（+1） |
| `love-trajectory.html` | 私というアプリを、読めるようにした一年 — AI と、自分のやり方を言葉にする | 1.046 | = | 随時更新中（ベータ版） | ○ | 1.006・12-03（+40） | 1.006→1.015・12-14（+31） | - | 12-13・1.015（+31） | - |
| `metadesign-names.html` | メタデザインを、名前で読み分ける — AI の時代に、だれが何をデザインするのか | 1.009 | = | 随時更新中（ベータ版） | ○ | - | - | - | 12-26・1.006（+4） | - |
| `metadesign.html` | メタデザインとは — デザインの進め方と、使う人が作り変えられる環境をデザインする | 1.014 | = | 随時更新中（ベータ版） | ○ | - | - | - | 12-26・1.004（+11） | - |
| `project-word-misreadings.html` | プロジェクトの語は、どこで取り違えられるか | 1.008 | = | 随時更新中（ベータ版） | ○ | 1.004・12-25（+4） | - | - | - | - |
| `psyche-asis-summary.html` | 心の現状分析手法（まとめ） | 1.044 | = | 随時更新中（ベータ版） | ○ | 1.038・12-25（+6） | - | 1.009・12-13（+35） | 12-22・1.037（+8） | - |
| `psyche-asis.html` | 心の現状分析手法（私の場合） — 現状分析のフレームワーク、pjdhiro の実践の一事例 | 1.311 | = | 随時更新中（ベータ版） | ○ | 1.283・12-25（+28） | - | 1.214・12-13（+97） | 12-22・1.270（+42） | - |
| `psyche-effectuation.html` | エフェクチュエーションを実際にやるときの、細かな知識 | 1.087 | = | 随時更新中（ベータ版） | ○ | 1.079・12-25（+8） | - | - | 12-16・1.038（+50） | - |
| `reading-directions.html` | Claude から LLM への申し送り | 1.083 | = | 随時更新中（ベータ版） | ○ | 1.075・12-25（+8） | - | - | 12-13・1.045（+38） | - |
| `saintification.html` | 聖人化：良い意味だけが残った言葉を集める | 1.013 | = | 随時更新中（ベータ版） | ○ | - | - | - | 12-26・1.009（+5） | - |
| `shelf-ai-collab.html` | AI協働のやり方の目次：プロジェクトデザイン論を作るプロジェクトで、AI と協働した記録 | 1.030 | = | 随時更新中（ベータ版） | ○ | 1.026・12-25（+4） | - | - | 12-20・1.023（+8） | - |
| `stage-descriptions.html` | クック＝グロイターの段階の記述 | 1.011 | = | 随時更新中（ベータ版） | ○ | 1.007・12-25（+4） | - | - | - | - |
| `susumekata.html` | プロジェクトデザイン論の目次 | 1.183 | = | 随時更新中（ベータ版） | ○ | 1.166・12-25（+17） | - | - | 12-13・1.134（+49） | - |
| `vibe-to-code.html` | Vibe to Code と並べて見る、pjdhiro のやり方 | 1.043 | = | 随時更新中（ベータ版） | ○ | 1.039・12-25（+4） | - | - | 12-13・1.015（+28） | - |
| `wef-2027-skills.html` | 2032 年に求められるスキルと、このサイトの読み物 — 『仕事の未来レポート2027』の 16 を、伸びる順に | 1.056 | = | 随時更新中（ベータ版） | ○ | - | - | - | 12-28・1.055（+1） | - |
| `what-is-interpersonal-skills.html` | 人間関係のスキルとは | 1.039 | = | 随時更新中（ベータ版） | ○ | 1.021・12-25（+18） | - | - | - | - |
| `what-is-project-design.html` | プロジェクトデザインとは — 語の使われ方と、一つの定義 | 1.022 | = | 随時更新中（ベータ版） | ○ | 1.010・12-25（+12） | - | - | 12-20・1.004（+19） | - |

## 読み物（noindex）

| ページ | 題 | 版 | main | 状態 | 検索 | AI 全体 | AI 差分 | しっくり感 | SEO | 形式 |
|---|---|---|---|---|---|---|---|---|---|---|
| `abilities.html` | 能力の目次 | 1.065 | = | 工事中 | × | 1.052・12-25（+13） | - | - | - | - |
| `about.html` | このサイトについて - 目次 | 1.063 | = | 工事中 | × | - | - | - | 12-13・1.017（+46） | - |
| `acceptance-names.html` | 受容と呼ばれるものを、深さのグラデーションにつなぐ | 1.014 | 1.013 | 工事中 | × | - | - | - | - | - |
| `acceptance.html` | 受容とは | 1.024 | 1.022 | 工事中 | × | - | - | - | - | - |
| `agile.html` | アジャイルとは | 1.016 | = | 工事中 | × | - | - | - | - | - |
| `ai-42days-1.html` | AI 協働 42 日の記録：「プロジェクトをデザインする方法」をデザインする | 1.023 | = | 工事中 | × | - | - | - | - | - |
| `ai-42days-2.html` | AI 協働 42 日の進め方：AI の弱点を使い、コアは自分で書く | 1.016 | = | 工事中 | × | - | - | - | - | - |
| `ai-42days-3.html` | AI 協働 42 日をデザインフローに照らす：論の主張を跡でテストし、ほかの視点で見直す | 1.023 | = | 工事中 | × | - | - | - | - | - |
| `ai-society.html` | AI 社会への変わり目の目次 | 1.035 | = | 工事中 | × | 1.006・12-03（+29） | 1.006→1.018・12-14（+17） | - | - | - |
| `analogy.html` | 類推とは | 1.041 | = | 工事中 | × | 1.004・12-02（+37） | 1.004→1.030・12-21（+11） | - | - | - |
| `angle-rotation.html` | 角度とは | 1.040 | = | 工事中 | × | 1.007・12-02（+33） | 1.033→1.034・12-22（+6） | - | - | - |
| `anshin.html` | 安心とは | 1.055 | 1.051 | 工事中 | × | 1.007・12-02（+48） | 1.007→1.017・12-14（+38） | - | - | 12-29・1.052（+3） |
| `anxiety.html` | 不安とは | 1.066 | 1.065 | 工事中 | × | 1.030・12-14（+36） | - | - | - | 12-29・1.066 |
| `beauty.html` | 美とは | 1.053 | 1.050 | 工事中 | × | 1.006・12-02（+47） | 1.006→1.018・12-14（+35） | - | - | - |
| `blind-men-elephant.html` | 群盲象を評すとは | 1.016 | 1.015 | 工事中 | × | - | - | - | - | - |
| `boundary-objects-ai.html` | 境界物の論を、AI と働く場につなぐ | 1.018 | = | 工事中 | × | - | - | - | - | - |
| `boundary-objects.html` | 境界物とは | 1.019 | = | 工事中 | × | - | - | - | - | - |
| `breath-filter.html` | 聞こえていなかった呼吸の音 | 1.036 | = | 随時更新中（ベータ版） | × | 1.011・12-02（+25） | 1.011→1.035・12-21（+1） | - | - | - |
| `business-design-syllabus.html` | Love駆動開発を、事業構想の授業につなぐ | 1.075 | = | 工事中 | × | 1.027・12-04（+48） | 1.027→1.041・12-14（+34） | - | - | - |
| `c4-model.html` | C4 モデルとは | 1.032 | = | 工事中 | × | - | - | - | - | - |
| `capacity-after-ai.html` | AI の時代に、差になるスキルは何か | 1.042 | = | 工事中 | × | 1.009・12-02（+33） | - | - | - | - |
| `cognitive-abilities.html` | 頭脳の能力の目次 | 1.050 | = | 工事中 | × | 1.046・12-25（+4） | - | - | - | - |
| `cognitive-surrender.html` | 認知の降伏とは | 1.044 | 1.042 | 工事中 | × | 1.010・12-13（+34） | - | - | - | 12-29・1.042（+2） |
| `compassion.html` | 慈悲とは | 1.021 | 1.018 | 工事中 | × | - | - | - | - | - |
| `competency-frameworks.html` | 公的な能力の枠組みで測った、このサイトの範囲 | 1.097 | = | 工事中 | × | 1.085・12-25（+12） | - | - | - | - |
| `complex-plane.html` | 複素平面の目次 | 1.067 | = | 工事中 | × | 1.061・12-25（+6） | 1.026→1.037・12-14（+30） | - | - | - |
| `comprehension-debt-term.html` | 理解負債とは | 1.070 | 1.068 | 工事中 | × | 1.058・12-25（+12） | - | - | - | - |
| `comprehension-debt.html` | 昔から積もった理解負債は、AI で清算されるのか | 1.278 | = | 工事中 | × | 1.014・12-02（+264） | - | 1.263・12-23（+15） | - | - |
| `conflict.html` | 葛藤とは | 1.016 | = | 工事中 | × | - | - | - | - | - |
| `consciousness-hypothesis.html` | 心と身体の間の仮説 | 1.020 | = | 工事中 | × | - | - | - | - | - |
| `consciousness.html` | 意識の定義 | 1.019 | 1.017 | 工事中 | × | - | - | - | - | - |
| `creation-definition-five-stages.html` | 創造の定義を、創造の5段階につなぐ | 1.008 | = | 工事中 | × | - | - | - | - | - |
| `creation-definition.html` | 創造の定義 | 1.014 | = | 工事中 | × | - | - | - | - | - |
| `creation-framework-patterns.html` | 創造の現状分析フレームワークの使い方：情報のデザインパターン | 1.002 | = | 工事中 | × | - | - | - | - | - |
| `creative-mind.html` | 創造的心理とは | 1.021 | 1.019 | 工事中 | × | - | - | - | - | - |
| `creative-thinking.html` | 創造的思考とは | 1.079 | = | 工事中 | × | 1.067・12-25（+12） | - | - | 12-14・1.037（+42） | - |
| `debt-shapes.html` | 技術・経営・心・理解の負債を、負債の形につなぐ | 1.016 | = | 工事中 | × | - | - | - | - | - |
| `debt.html` | 負債とは | 1.059 | 1.058 | 工事中 | × | 1.021・12-13（+38） | - | - | 12-09・1.012（+47） | 12-29・1.058（+1） |
| `decision-circle.html` | 決めることを、円と二つの軸で見る（仮案１） | 1.003 | = | 工事中 | × | - | - | - | - | - |
| `decision-making.html` | 意思決定とは | 1.062 | = | 工事中 | × | 1.009・12-02（+53） | 1.009→1.020・12-14（+42） | - | - | - |
| `decision-stopping.html` | 意思決定の五つの論を、止め時の問いにつなぐ | 1.005 | = | 工事中 | × | - | - | - | - | - |
| `defense-mechanisms.html` | 心理的防衛機制とは | 1.071 | = | 工事中 | × | 1.057・12-25（+14） | 1.010→1.028・12-14（+43） | - | - | - |
| `design-flow.html` | プロジェクトデザインのフローの目次 — 自分から、作業を通って環境へ出る流れ | 1.061 | = | 工事中 | × | 1.026・12-14（+35） | - | - | 12-09・1.007（+54） | - |
| `design-patterns.html` | デザインパターンとは | 1.014 | = | 工事中 | × | - | - | - | - | - |
| `design-rules.html` | プロジェクトデザインの方法の目次 | 1.015 | = | 工事中 | × | - | - | - | - | - |
| `design-words.html` | デザインの言葉の使い分けの目次 | 1.007 | = | 工事中 | × | - | - | - | - | - |
| `design.html` | デザインとは | 1.056 | = | 工事中 | × | 1.019・12-14（+37） | - | - | - | - |
| `development.html` | 開発とは | 1.015 | 1.012 | 工事中 | × | - | - | - | - | - |
| `developmental-stages.html` | 自我の発達段階とは | 1.117 | 1.115 | 工事中 | × | 1.102・12-25（+15） | - | - | - | - |
| `dita.html` | DITA とは | 1.031 | = | 工事中 | × | - | - | - | - | - |
| `effectuation.html` | エフェクチュエーションとは | 1.040 | = | 工事中 | × | - | - | - | - | - |
| `einstein-rosen-bridge.html` | アインシュタイン＝ローゼン橋とは | 1.036 | 1.035 | 工事中 | × | 1.002・12-02（+34） | 1.002→1.010・12-14（+26） | - | - | - |
| `emerging-abilities.html` | 能力とは：新しく注目されている能力 | 1.052 | 1.051 | 工事中 | × | 1.024・12-12（+28） | - | - | - | 12-29・1.051（+1） |
| `emotion-history.html` | 感情とは：感情は、どう言われてきたか | 1.029 | 1.026 | 工事中 | × | 1.003・12-12（+26） | - | - | - | 12-28・1.027（+2） |
| `emotion.html` | 感情とは | 1.051 | 1.050 | 工事中 | × | 1.012・12-10（+39） | 1.012→1.044・12-21（+7） | - | - | - |
| `emotional-contagion.html` | 情動伝染とは | 1.019 | 1.016 | 工事中 | × | - | - | - | - | - |
| `emotional-processing-mine.html` | 感情処理のプロセス | 1.013 | = | 工事中 | × | - | - | - | - | - |
| `emotional-processing.html` | 感情処理とは | 1.088 | = | 工事中 | × | 1.070・12-25（+18） | - | - | - | - |
| `empathy-interpersonal.html` | 共感を、人間関係のスキルにつなぐ | 1.011 | = | 工事中 | × | - | - | - | - | - |
| `empathy.html` | 共感とは | 1.081 | 1.080 | 工事中 | × | 1.035・12-14（+46） | - | - | - | - |
| `enneagram.html` | エニアグラムとは | 1.055 | 1.053 | 工事中 | × | 1.041・12-25（+14） | - | - | - | - |
| `euler-formula.html` | オイラーの式とは | 1.044 | = | 工事中 | × | 1.012・12-02（+32） | 1.012→1.038・12-21（+6） | - | - | - |
| `euler-unfolded.html` | オイラーの等式が、たたんだもの | 1.086 | = | 工事中 | × | 1.044・12-04（+42） | 1.044→1.053・12-14（+33） | - | - | - |
| `executive-functions.html` | 能力とは：実行機能と作業記憶 | 1.036 | = | 工事中 | × | 1.002・12-02（+34） | 1.002→1.027・12-21（+9） | - | - | - |
| `falling.html` | Falling とは | 1.072 | 1.071 | 工事中 | × | 1.036・12-13（+36） | - | - | - | 12-29・1.071（+1） |
| `fear-stages-personality.html` | 自我の発達段階と性格を、恐れにつなぐ | 1.057 | = | 随時更新中（ベータ版） | × | 1.026・12-14（+31） | - | - | 12-09・1.002（+55） | - |
| `fear-stages-use.html` | 恐れの見取りを、使うときに確かめること | 1.020 | = | 随時更新中（ベータ版） | × | - | - | - | - | - |
| `forgiveness-salvation.html` | 赦しと救いとは | 1.046 | 1.044 | 工事中 | × | 1.004・12-02（+42） | 1.004→1.014・12-14（+32） | - | - | - |
| `fundamental-theorem-of-algebra-analogy.html` | 代数学の基本定理から、構造の類似を考える | 1.036 | = | 工事中 | × | 1.006・12-02（+30） | 1.006→1.014・12-14（+22） | - | - | - |
| `fundamental-theorem-of-algebra.html` | 代数学の基本定理とは | 1.033 | = | 工事中 | × | 1.005・12-02（+28） | 1.005→1.029・12-21（+4） | - | - | - |
| `glossary.html` | 用語集 - 目次 | 1.085 | = | 工事中 | × | - | - | - | - | - |
| `good-self-destruction.html` | 良いの自滅 | 1.037 | = | 工事中 | × | 1.004・12-02（+33） | 1.004→1.013・12-14（+24） | - | - | - |
| `gravity-well.html` | 重力の井戸とは | 1.060 | 1.058 | 工事中 | × | 1.053・12-25（+7） | 1.016→1.024・12-14（+36） | - | - | - |
| `guide-charter.html` | 「プロジェクト憲章の作成」から引く、このサイトの目次 — 総務省の実践ガイドの四つのワークごとに、読むページを並べる | 1.004 | = | 工事中 | × | - | - | - | - | - |
| `guide-da.html` | Disciplined Agile から引く、このサイトの目次 — PMI の約束と目標ごとに、読むページを並べる | 1.005 | = | 工事中 | × | - | - | - | - | - |
| `guide-ds120.html` | DS-120 から引く、このサイトの目次 — デジタル庁の実践ガイドブックの Step ごとに、読むページを並べる | 1.008 | = | 工事中 | × | - | - | - | - | - |
| `guide-essence.html` | Essence から引く、このサイトの目次 — OMG の規格 Essence 1.2 の節ごとに、読むページを並べる | 1.006 | = | 工事中 | × | - | - | - | - | - |
| `guide-icb4.html` | ICB4 から引く、このサイトの目次 — IPMA の能力の要素ごとに、読むページを並べる | 1.004 | = | 工事中 | × | - | - | - | - | - |
| `guide-pm2.html` | PM² から引く、このサイトの目次 — 欧州委員会の PM² 概要の節ごとに、読むページを並べる | 1.004 | = | 工事中 | × | - | - | - | - | - |
| `guide-praxis.html` | Praxis Framework から引く、このサイトの目次 — 人に関わる項目ごとに、読むページを並べる | 1.004 | = | 工事中 | × | - | - | - | - | - |
| `guides-mind.html` | プロジェクトのガイドは、心の側をどこまで書いているか | 1.003 | = | 工事中 | × | - | - | - | - | - |
| `heart-sutra.html` | 般若心経とは | 1.038 | = | 工事中 | × | 1.006・12-14（+32） | - | - | - | - |
| `holding.html` | 抱持とは | 1.040 | 1.039 | 工事中 | × | 1.030・12-25（+10） | - | - | - | - |
| `human-information-processing.html` | 人の情報処理の語を、意識とはの地図につなぐ | 1.012 | = | 工事中 | × | - | - | - | - | - |
| `hypothesis-thinking.html` | 仮説思考とは | 1.025 | 1.023 | 工事中 | × | - | - | - | - | - |
| `influences.html` | 影響を受けた論 | 1.043 | 1.042 | 工事中 | × | - | - | - | - | - |
| `information-processing-patterns.html` | 情報処理のデザインパターン | 1.024 | = | 工事中 | × | 1.021・12-25（+3） | - | - | - | - |
| `information-processing.html` | 情報処理とは | 1.048 | = | 工事中 | × | 1.036・12-25（+12） | - | - | - | - |
| `inseparable-abilities.html` | 能力とは：思考・心理・身体知が分けられないところ | 1.042 | 1.041 | 工事中 | × | 1.014・12-12（+28） | - | - | - | 12-29・1.041（+1） |
| `insight.html` | 洞察とは | 1.018 | 1.016 | 工事中 | × | - | - | - | - | - |
| `intelligence-structure.html` | 知能とは | 1.033 | = | 工事中 | × | 1.002・12-02（+31） | 1.002→1.027・12-21（+6） | - | - | - |
| `interpersonal-abilities.html` | 人と関わる力の研究を、人間関係のスキルにつなぐ | 1.051 | = | 工事中 | × | 1.004・12-02（+47） | 1.004→1.036・12-21（+15） | - | - | - |
| `interpersonal-skills.html` | 人間関係のスキルの目次 | 1.068 | = | 工事中 | × | 1.062・12-25（+6） | 1.012→1.024・12-14（+44） | - | - | - |
| `interpretation.html` | 解釈とは | 1.018 | 1.015 | 工事中 | × | - | - | - | - | - |
| `intrinsic-motivation-misreadings.html` | 内発的動機の誤解を、欠けの駆動につなぐ | 1.033 | = | 工事中 | × | 1.024・12-25（+9） | - | - | - | - |
| `intrinsic-motivation.html` | 内発的動機とは | 1.071 | = | 工事中 | × | 1.064・12-23（+7） | 1.016→1.053・12-21（+18） | - | - | - |
| `julia-potential-hs.html` | 起業家の進み方と、ジュリア集合の式 | 1.028 | = | 工事中 | × | 1.004・12-02（+24） | 1.004→1.027・12-21（+1） | - | - | - |
| `julia-potential.html` | 起業家の漸化式と、ジュリア集合 | 1.218 | = | 工事中 | × | 1.177・12-14（+41） | - | - | - | - |
| `julia-set.html` | ジュリア集合とは | 1.021 | = | 工事中 | × | 1.014・12-25（+7） | - | - | - | - |
| `just-feeling.html` | ただ感じるとは | 1.013 | 1.010 | 工事中 | × | - | - | - | - | - |
| `kaken-map.html` | 科研費の審査区分で測った、このサイトの範囲 | 1.033 | = | 工事中 | × | 1.027・12-25（+6） | - | - | - | - |
| `knowledge-boundaries.html` | 知識の境目とは | 1.009 | = | 工事中 | × | - | - | - | - | - |
| `knowledge-map.html` | 間にある概念の目次 | 1.040 | = | 工事中 | × | 1.022・12-14（+18） | - | - | - | - |
| `knowledge-trust.html` | 知への信頼とは | 1.052 | = | 工事中 | × | 1.015・12-14（+37） | - | - | - | - |
| `knowledge-type.html` | ナレッジタイプとは | 1.027 | = | 工事中 | × | - | - | - | - | - |
| `kousou-guide.html` | 構想のやり方 | 1.002 | 1.001 | 工事中 | × | - | - | - | - | - |
| `kousou.html` | 構想とは | 1.086 | = | 工事中 | × | 1.042・12-14（+44） | - | - | - | - |
| `lack.html` | 欠けとは | 1.011 | 1.010 | 工事中 | × | - | - | - | - | - |
| `ldd-compare.html` | Love駆動開発：ほかの人の論と、どこが違って見えるか | 1.005 | = | 工事中 | × | - | - | - | - | - |
| `ldd-development.html` | Love駆動開発：開発という語を、この論につなぐ | 1.012 | 1.013 | 工事中 | × | - | - | - | - | - |
| `ldd-drivers.html` | Love駆動開発：経営学の駆動源を、この論につなぐ | 1.009 | 1.010 | 工事中 | × | - | - | - | - | - |
| `ldd-input.html` | Love駆動開発：入力を整える | 1.031 | = | 工事中 | × | - | - | - | - | - |
| `ldd-love.html` | Love駆動開発：Love と呼びたいもの | 1.022 | 1.021 | 工事中 | × | - | - | - | - | - |
| `ldd-practice.html` | Love駆動開発：鍛える・修行する | 1.010 | = | 工事中 | × | - | - | - | - | - |
| `leadership.html` | リーダーシップとは | 1.037 | = | 工事中 | × | - | - | - | - | - |
| `letting-design.html` | デザインさせる方法 — 人や AI に任せるとき、何を渡すか | 1.004 | = | 工事中 | × | - | - | - | - | - |
| `life-drivers.html` | 駆動源とは：人生の駆動源は、何として見られてきたか | 1.088 | = | 工事中 | × | 1.077・12-21（+11） | - | - | - | - |
| `listening-mind.html` | 話を聞いているあいだ、自分の心をどう保つか | 1.004 | 1.003 | 工事中 | × | - | - | - | - | - |
| `looking-closer.html` | 重力の井戸とは：細かく見ていくと、何が起きるか | 1.030 | = | 工事中 | × | 1.003・12-03（+27） | 1.003→1.027・12-21（+3） | - | - | - |
| `loss-first.html` | 何が失われないかを先に伝える | 1.011 | = | 工事中 | × | - | - | - | - | - |
| `love-history.html` | Love とは | 1.066 | = | 工事中 | × | 1.056・12-25（+10） | - | - | - | - |
| `man.html` | 数学の関数を、man の書き方につなぐ | 1.044 | = | 工事中 | × | 1.009・12-04（+35） | 1.009→1.037・12-21（+7） | - | - | - |
| `management-drivers.html` | 経営学の考え方は、どこまで効くか | 1.042 | = | 工事中 | × | 1.012・12-04（+30） | 1.012→1.036・12-21（+6） | - | - | - |
| `material-checklist.html` | 教材としての評価チェックシート | 1.030 | = | 工事中 | × | 1.003・12-04（+27） | 1.003→1.025・12-21（+5） | - | - | - |
| `meeting.html` | 会議とは | 1.019 | = | 工事中 | × | - | - | - | - | - |
| `metacognition.html` | メタ認知とは | 1.056 | = | 随時更新中（ベータ版） | × | 1.010・12-03（+46） | 1.010→1.041・12-21（+15） | - | 11-22・1.004（+52） | - |
| `method-conditions.html` | プロジェクト手法の適用条件 | 1.038 | = | 工事中 | × | 1.014・12-10（+24） | 1.014→1.035・12-21（+3） | - | - | - |
| `method-design.html` | プロジェクトの進め方をデザインする — どの管理手法を採るか | 1.048 | = | 工事中 | × | 1.008・12-10（+40） | 1.008→1.035・12-21（+13） | - | - | - |
| `method-frameworks.html` | 経営学の分析の枠組みを、いつ・どう使うか — 進め方を組むときの点検の道具として | 1.027 | = | 工事中 | × | 1.003・12-10（+24） | 1.003→1.026・12-21（+1） | - | - | - |
| `method-stages.html` | メンバーの自我の発達段階から、進め方をデザインする | 1.055 | = | 工事中 | × | 1.023・12-12（+32） | 1.023→1.047・12-21（+8） | - | - | - |
| `middle-voice.html` | 中動とは | 1.044 | 1.040 | 工事中 | × | 1.018・12-13（+26） | - | - | 12-01・1.006（+38） | 12-29・1.041（+3） |
| `mind-in-thinking.html` | 思考は心理の影響を受けるのか | 1.027 | = | 工事中 | × | - | - | - | - | - |
| `mind-state-words.html` | 心の状態で誤解される言葉の目次 | 1.060 | = | 工事中 | × | 1.055・12-25（+5） | 1.016→1.028・12-14（+32） | - | - | - |
| `mintzberg-schools.html` | ミンツバーグの学派を、駆動源と創造の流れにつなぐ | 1.046 | = | 工事中 | × | 1.011・12-02（+35） | 1.011→1.039・12-21（+7） | - | - | - |
| `negative-capability.html` | ネガティブ・ケイパビリティとは | 1.044 | 1.041 | 工事中 | × | 1.002・12-03（+42） | 1.002→1.033・12-21（+11） | - | - | - |
| `negotiation.html` | 交渉とは | 1.018 | = | 工事中 | × | - | - | - | - | - |
| `nemawashi.html` | 根回しとは | 1.017 | = | 工事中 | × | - | - | - | - | - |
| `ninja-mind.html` | 忍術の伝書に書かれた、心の持ち方 | 1.024 | = | 工事中 | × | 1.007・12-14（+17） | - | - | - | - |
| `no-road-ahead.html` | 時間とは：時間の向き - 僕の前に道はない | 1.059 | = | 工事中 | × | 1.021・12-04（+38） | 1.021→1.031・12-14（+28） | - | - | - |
| `nonaka-complement-hs.html` | やさしく読む 野中の知識創造 | 1.036 | = | 工事中 | × | 1.005・12-03（+31） | 1.005→1.033・12-21（+3） | - | - | - |
| `nonaka-complement.html` | 野中郁次郎の理想を目指すとき、どこに気をつけるか | 1.076 | = | 工事中 | × | 1.023・12-03（+53） | 1.023→1.039・12-14（+37） | - | - | - |
| `nondual.html` | 不二（非二元）とは | 1.073 | = | 工事中 | × | 1.062・12-25（+11） | - | - | - | - |
| `orthogonal-axis-tools.html` | 直交する軸とは | 1.042 | = | 工事中 | × | 1.005・12-01（+37） | 1.035→1.036・12-22（+6） | - | - | - |
| `peirce-love-abduction.html` | パースの創造的な愛とアブダクションを、Love と呼びたいものにつなぐ | 1.074 | = | 工事中 | × | 1.067・12-25（+7） | 1.023→1.036・12-14（+38） | - | 11-14・1.003（+71） | - |
| `personality.html` | 性格とは | 1.060 | 1.058 | 工事中 | × | 1.049・12-25（+11） | - | - | - | - |
| `plan.html` | 計画とは | 1.041 | = | 工事中 | × | 1.028・12-25（+13） | - | - | - | - |
| `production-apparatus.html` | 生産装置の変化 | 1.046 | 1.045 | 工事中 | × | 1.008・12-04（+38） | 1.008→1.019・12-14（+27） | - | - | 12-28・1.045（+1） |
| `project-guides.html` | ほかのガイドと、このサイト - 目次 | 1.013 | = | 工事中 | × | - | - | - | - | - |
| `project-management.html` | プロジェクトマネジメントとは | 1.039 | 1.037 | 工事中 | × | 1.003・12-12（+36） | - | - | - | 12-28・1.037（+2） |
| `project-pattern-adapter.html` | プロジェクトのデザインパターン：アダプター | 1.011 | 1.010 | 工事中 | × | - | - | - | - | - |
| `project-pattern-facade.html` | プロジェクトのデザインパターン：ファサード | 1.016 | = | 工事中 | × | - | - | - | - | - |
| `project-pattern-state.html` | プロジェクトのデザインパターン：ステート | 1.022 | = | 工事中 | × | - | - | - | - | - |
| `project.html` | プロジェクトとは | 1.038 | 1.035 | 工事中 | × | 1.005・12-12（+33） | - | - | - | 12-29・1.035（+3） |
| `protected-holes.html` | 恐れの種類とは | 1.057 | = | 工事中 | × | 1.050・12-25（+7） | - | - | - | - |
| `psyche-asis-loop.html` | 心の動きを、状態の移り変わりで見る（私の場合） | 1.030 | = | 工事中 | × | - | - | 1.022・12-28（+8） | - | - |
| `psyche-dynamics.html` | 力動とは | 1.005 | 1.002 | 工事中 | × | - | - | - | - | - |
| `psychological-safety-interpersonal.html` | 心理的安全性を、人間関係のスキルにつなぐ | 1.011 | = | 工事中 | × | - | - | - | - | - |
| `psychological-safety.html` | 心理的安全性とは | 1.090 | 1.088 | 随時更新中（ベータ版） | × | 1.077・12-23（+13） | 1.028→1.060・12-21（+30） | - | 11-14 | - |
| `psychological-well-being.html` | 心理的ウェルビーイングとは | 1.045 | 1.043 | 工事中 | × | 1.004・12-03（+41） | - | - | - | 12-28・1.043（+2） |
| `quantum-field-theory.html` | 場の量子論とは | 1.016 | = | 工事中 | × | - | - | - | - | - |
| `reasoning.html` | 推論とは | 1.064 | = | 工事中 | × | 1.020・12-02（+44） | 1.020→1.050・12-21（+14） | - | - | - |
| `requirements-definition.html` | 要件定義とは | 1.012 | 1.011 | 工事中 | × | - | - | - | - | - |
| `requirements-help.html` | 要件定義の標準を、このサイトにつなぐ | 1.011 | = | 工事中 | × | - | - | - | - | - |
| `rotation-multiplication.html` | 回転の掛け算とは | 1.042 | 1.041 | 工事中 | × | 1.007・12-01（+35） | 1.007→1.018・12-14（+24） | - | - | - |
| `self-acceptance.html` | 自己受容とは | 1.015 | 1.012 | 工事中 | × | - | - | - | - | - |
| `self-other-boundary.html` | 自他境界とは | 1.046 | 1.045 | 工事中 | × | 1.036・12-25（+10） | - | - | - | - |
| `self-realization.html` | 自己実現とは | 1.062 | = | 随時更新中（ベータ版） | × | 1.012・12-02（+50） | 1.012→1.049・12-21（+13） | - | 11-28・1.010（+52） | - |
| `self-stage-circle.html` | 能動・受動と Falling を、自他と認知の円に置く（試し） | 1.074 | = | 工事中 | × | 1.047・12-14（+27） | - | - | 12-02・1.008（+66） | - |
| `service-design-12-1.html` | サービス設計12箇条の第1条を、実際にやる | 1.022 | = | 工事中 | × | - | - | - | - | - |
| `service-design-12-2.html` | サービス設計12箇条の第2条を、実際にやる | 1.001 | - | 工事中 | × | - | - | - | - | - |
| `service-design-12.html` | サービス設計12箇条を、このサイトにつなぐ | 1.016 | = | 工事中 | × | - | - | - | - | - |
| `service12-lib.html` | サービス設計12箇条で使う、小さなやり方 | 1.008 | 1.007 | 工事中 | × | - | - | - | - | - |
| `shadow.html` | シャドーとは | 1.032 | = | 工事中 | × | - | - | - | - | - |
| `shape-of-debt.html` | 負債の形とは | 1.005 | = | 工事中 | × | - | - | - | - | - |
| `shelf-ai-society.html` | AI 社会の諸問題の目次 | 1.024 | = | 工事中 | × | 1.005・12-13（+19） | - | - | - | - |
| `shelf-love.html` | Love と駆動源の目次 | 1.059 | = | 工事中 | × | 1.032・12-13（+27） | - | - | - | - |
| `shelf-mind.html` | 心の動きの目次 | 1.073 | = | 工事中 | × | 1.046・12-14（+27） | - | - | - | - |
| `shelf-number.html` | 数と回転の目次 | 1.040 | = | 工事中 | × | 1.035・12-25（+5） | - | - | - | - |
| `shelf-org.html` | 経営学と金融の目次 | 1.051 | = | 工事中 | × | 1.018・12-13（+33） | - | - | - | - |
| `shelf-project-patterns.html` | プロジェクトのデザインパターンの目次 | 1.005 | = | 工事中 | × | - | - | - | - | - |
| `shelf-self.html` | 自我の目次 | 1.046 | = | 工事中 | × | 1.020・12-13（+26） | - | - | 12-01・1.006（+40） | - |
| `shelf-situation-analysis.html` | 現状分析のやり方の目次 | 1.004 | = | 工事中 | × | - | - | - | - | - |
| `shelf-translations.html` | 原典の日本語訳の目次 | 1.053 | = | 工事中 | × | 1.033・12-14（+20） | - | - | - | - |
| `shikan.html` | 止観とは | 1.043 | = | 工事中 | × | 1.003・12-02（+40） | 1.003→1.014・12-14（+29） | - | - | - |
| `signal.html` | 信号とは | 1.017 | 1.016 | 工事中 | × | - | - | - | - | - |
| `site-architecture.html` | ページの種類の目次 | 1.111 | = | 工事中 | × | - | - | - | - | - |
| `site-c4.html` | このサイトを、C4 モデルにつなぐ | 1.048 | = | 工事中 | × | - | - | - | - | - |
| `site-design-patterns.html` | このサイトを、デザインパターンにつなぐ | 1.024 | = | 工事中 | × | - | - | - | - | - |
| `site-dita.html` | このサイトを、DITA につなぐ | 1.044 | = | 工事中 | × | - | - | - | - | - |
| `site-evaluation.html` | サイトの評価の目次 | 1.042 | = | 工事中 | × | 1.037・12-25（+5） | - | - | - | - |
| `site-game-world.html` | このサイトを、ゲームワールドモデルにつなぐ | 1.015 | = | 工事中 | × | - | - | - | - | - |
| `site-grimoire.html` | このサイトを、魔導書につなぐ | 1.047 | = | 工事中 | × | - | - | - | - | - |
| `site-history-2.html` | このサイトの歩み：12 月 7 日から | 1.017 | = | 工事中 | × | - | - | - | - | - |
| `site-history.html` | このサイトの歩み：一つにまとめてからの一か月 | 1.020 | = | 工事中 | × | - | - | - | - | - |
| `site-knowledge-type.html` | ナレッジタイプ：ページをコードの部品にたとえる | 1.032 | = | 工事中 | × | - | - | - | - | - |
| `site-multiview.html` | このサイトを、四つの設計の描き方につなぐ | 1.021 | = | 工事中 | × | - | - | - | - | - |
| `site-uml.html` | このサイトを、UML につなぐ | 1.068 | = | 工事中 | × | - | - | - | - | - |
| `situation-analysis.html` | プロジェクトの現状分析の目次 — 手法を、何を見るかで分けて並べる | 1.034 | 1.033 | 工事中 | × | 1.008・12-13（+26） | - | - | - | 12-28・1.033（+1） |
| `society-stages.html` | 自我の発達段階とは：人類や社会に、発達段階はあるのか | 1.037 | 1.036 | 工事中 | × | 1.006・12-05（+31） | 1.006→1.033・12-21（+4） | - | - | - |
| `soft-skills.html` | ソフトスキル・非認知能力とは | 1.042 | = | 工事中 | × | 1.003・12-02（+39） | 1.003→1.034・12-21（+8） | - | - | - |
| `stages-defense.html` | 自我の発達段階と心理的防衛機制を、海の像につなぐ | 1.057 | = | 工事中 | × | 1.030・12-14（+27） | - | - | - | - |
| `stages-screener.html` | ものの見方の広さスクリーナー — 視座・メタ認知・インクルーシブを16問で確かめる | 1.041 | = | 工事中 | × | 1.011・12-04（+30） | 1.011→1.037・12-21（+4） | - | - | - |
| `state-loop-guide.html` | 心の状態遷移の目次 | 1.009 | = | 工事中 | × | - | - | - | - | - |
| `state-loop.html` | 心の状態遷移とは | 1.028 | 1.026 | 工事中 | × | - | - | - | - | - |
| `structural-similarity.html` | 構造類似とは | 1.015 | = | 工事中 | × | - | - | - | - | - |
| `subtraction-kinds.html` | 引き算とは | 1.042 | 1.041 | 工事中 | × | 1.008・12-02（+34） | 1.036→1.037・12-22（+5） | - | - | - |
| `surrounding-power.html` | 「個人の能力と思われている周囲の力」とは | 1.009 | 1.006 | 工事中 | × | - | - | - | - | - |
| `survival-trust-signals.html` | 生存と信頼の信号とは | 1.017 | 1.014 | 工事中 | × | - | - | - | - | - |
| `symbolic-processing.html` | 記号情報処理とは | 1.017 | 1.015 | 工事中 | × | - | - | - | - | - |
| `talent-management.html` | 人材管理と、このサイトの読み物 | 1.028 | = | 工事中 | × | - | - | - | - | - |
| `theory-frame.html` | プロジェクトデザインの枠 | 1.012 | = | 工事中 | × | - | - | - | - | - |
| `thinking-dispositions.html` | 能力とは：思考を動かす構えと体力 | 1.040 | = | 工事中 | × | 1.004・12-02（+36） | 1.004→1.034・12-21（+6） | - | - | - |
| `thinking.html` | 思考とは | 1.086 | = | 工事中 | × | 1.072・12-21（+14） | - | - | - | - |
| `three-and-seven.html` | なぜ 3 と 7 だけが特別なのか — 可除代数‑意識/組織仮説（読み物） | 1.058 | = | 工事中 | × | 1.019・12-01（+39） | 1.019→1.033・12-14（+25） | - | - | - |
| `three-axes.html` | 三つの軸で照らすとは | 1.027 | = | 工事中 | × | - | - | - | - | - |
| `time.html` | 時間とは | 1.024 | 1.023 | 工事中 | × | - | - | - | - | - |
| `to-james.html` | ジェームズに辿り着くまで | 1.045 | = | 随時更新中（ベータ版） | × | 1.015・12-02（+30） | 1.015→1.026・12-14（+19） | - | - | - |
| `trust-interpersonal.html` | 信頼を、人間関係のスキルにつなぐ | 1.010 | = | 工事中 | × | - | - | - | - | - |
| `trust.html` | 信頼とは | 1.072 | 1.073 | 工事中 | × | 1.039・12-21（+33） | - | - | - | - |
| `uml-overview.html` | UML 全体図 - 目次 | 1.006 | = | 工事中 | × | - | - | - | - | - |
| `uml.html` | UML とは | 1.036 | = | 工事中 | × | - | - | - | - | - |
| `unconscious.html` | 無意識とは | 1.009 | 1.008 | 工事中 | × | - | - | - | - | - |
| `unmeasured-abilities.html` | 頭の能力の、まだ測られていない所 | 1.012 | = | 工事中 | × | - | - | - | - | - |
| `unsupported-ability-models.html` | 能力とは：広く知られたが、測定で残らなかった分け方 | 1.035 | = | 工事中 | × | 1.002・12-02（+33） | 1.002→1.026・12-21（+9） | - | - | - |
| `value.html` | 価値とは | 1.020 | 1.017 | 工事中 | × | - | - | - | - | - |
| `via-vulnerability.html` | 脆弱性から、全体を知る | 1.042 | = | 工事中 | × | 1.037・12-25（+5） | - | - | - | - |
| `vulnerability-questions.html` | 脆弱性を見つめる問いと、使う先 | 1.013 | = | 工事中 | × | - | - | - | - | - |
| `vulnerability.html` | 脆弱性とは | 1.020 | 1.017 | 工事中 | × | - | - | - | - | - |
| `what-is-service-design-12.html` | サービス設計12箇条とは | 1.010 | = | 工事中 | × | - | - | - | - | - |
| `what-to-use-when.html` | 困りごとから引く目次 — やり方と見方のページを、場面ごとに並べる | 1.012 | = | 工事中 | × | - | - | - | - | - |
| `witness-and-code.html` | 自己を、計算機科学の言葉につなぐ | 1.015 | = | 工事中 | × | - | - | - | - | - |
| `witness.html` | 目撃者とは | 1.034 | = | 工事中 | × | - | - | - | - | - |
| `zen-circle-hs.html` | 禅の円を、高校の数学で読む | 1.054 | = | 工事中 | × | 1.020・12-01（+34） | 1.020→1.032・12-14（+22） | - | - | - |

## 原典の訳

| ページ | 題 | 版 | main | 状態 | 検索 | AI 全体 | AI 差分 | しっくり感 | SEO | 形式 |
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

版は数えない（訳した日本語版の版はページに手で書く）。main：= 同じ・≠ 違う・- 無い。

| ページ | 題 | main | 状態 | 検索 | SEO | 形式 |
|---|---|---|---|---|---|---|
| `business-words-en.html` | Love-Driven Development: Where are the words of business misunderstood? | = | Updated over time (beta) | ○ | 12-16 | - |
| `creation-framework-en.html` | Current State Analysis Framework for Creation: Seeing What Is Taking Shape in Five Words | = | Updated over time (beta) | ○ | 12-26 | - |
| `creation-framework-use-en.html` | How to Use the Current State Analysis Framework for Creation: Seeing What Is Happening Now, and Where, in Three Steps | = | Updated over time (beta) | ○ | 12-26 | - |
| `creative-thinking-en.html` | What Is Creative Thinking? | = | Updated over time (beta) | ○ | 12-14 | - |
| `gravity-love-en.html` | Isn't love like gravity? — A center that does not move, where nothing is, that cannot be seen from itself, and yet turns everything | = | Under construction | × | - | - |
| `influences-en.html` | Theories and Books That Influenced pjdhiro | ≠ | Under construction | × | - | - |
| `influences-psychology-en.html` | Theories and Books That Influenced pjdhiro | = | - | × | - | - |
| `insight-en.html` | What Is Insight? | = | Under construction | × | - | - |
| `intrinsic-motivation-en.html` | What Is Intrinsic Motivation? | = | Under construction | × | - | - |
| `ldd-compare-en.html` | Love-Driven Development: Where It Looks Different from Other People's Theories | = | Under construction | × | - | - |
| `ldd-concept-en.html` | Definition of Love-Driven Development — What it sees as the driving source, and what the name points to | = | Under construction | × | - | - |
| `ldd-creation-en.html` | Love-Driven Development: What shape does creation take? | = | Updated over time (beta) | ○ | 12-16 | - |
| `ldd-development-en.html` | Love-Driven Development: How It Sees Development | = | Under construction | × | - | - |
| `ldd-drivers-en.html` | Love-Driven Development: What Has Management Studies Seen as the Driving Source? | = | Under construction | × | - | - |
| `ldd-input-en.html` | Love-Driven Development: Arranging the Input | = | Under construction | × | - | - |
| `ldd-love-en.html` | Love-Driven Development: What I Want to Call Love | = | Under construction | × | - | - |
| `ldd-physics-en.html` | Love-Driven Development: How far does it resemble physics in structure? | = | Updated over time (beta) | ○ | 12-16 | - |
| `ldd-practice-en.html` | Love-Driven Development: Training and Practice | = | Under construction | × | - | - |
| `ldd-unconscious-en.html` | Love-Driven Development: What is the unconscious? | = | Updated over time (beta) | ○ | 12-16 | - |
| `ldd-viewpoints-en.html` | Love-Driven Development: Seen from five viewpoints | = | Updated over time (beta) | ○ | 12-16 | - |
| `love-driven-dev-en.html` | What I Want to Call Love-Driven Development β | = | Updated over time (beta) | ○ | 12-14 | - |
| `love-driven-dev-refs-en.html` | What I Want to Call Love-Driven Development: Sources and references | = | Updated over time (beta) | ○ | 12-16 | - |
| `management-drivers-en.html` | How Far Do the Ideas of Management Studies Work? | = | Under construction | × | - | - |
| `mintzberg-schools-en.html` | Mintzberg's Schools, Seen Through Driving Sources and the Flow of Creation | = | Under construction | × | - | - |
| `psyche-asis-en.html` | People Side of Current State Analysis: Five Views of the Mind | = | Updated over time (beta) | ○ | 12-22 | - |
| `psychological-safety-en.html` | What Is Psychological Safety | = | Updated over time (beta) | × | 11-14 | - |
| `rotation-multiplication-en.html` | What Is the Multiplication of Rotations? | = | Under construction | × | - | - |
| `three-and-seven-en.html` | Why Are Only 3 and 7 Special? — The Division Algebra–Consciousness/Organization Hypothesis | = | Under construction | × | - | - |
| `wef-2027-skills-en.html` | Skills Required in 2032, and the Readers of This Site: 16 Skills from the Future of Jobs Report 2027 | = | Updated over time (beta) | ○ | 12-28 | - |
| `ai-collab-en.html` | How the Collaboration with AI Proceeds: How pjdhiro and Claude Write This Site | ≠ | Updated over time (beta) | ○ | 12-16 | - |
| `ai-kabeuchi-en.html` | An AI Sounding Board for Research — The Blind Men and the Elephant: Layer One-Sided Theories to See the Whole | ≠ | Updated over time (beta) | ○ | 12-14 | - |
| `ai-kabeuchi-self-en.html` | An AI Sounding Board for Self-Analysis: Use the AI's Ordinary Reading as a Sample | = | Updated over time (beta) | ○ | 12-14 | - |
| `shelf-ai-collab-en.html` | Ways of Collaborating with AI: A Collection of Notes from the project of building a theory of project design | ≠ | Updated over time (beta) | ○ | 12-20 | - |
