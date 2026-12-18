# pjdhiro のしっくり感で見てもらうページ

pjdhiro が自分のしっくり感でレビューすべきページを、ここに一行ずつ足す（手で書く正本。2026-12-14 に手元の `.cache/` から git に移した）。pjdhiro のしっくり感を確かめたら、「済み」の欄に日付を書き、`pd/content/reviews.json` に記録して（`pd/scripts/review_log.py`）、台帳 `docs/page-ledger.md` を `python3 scripts/page-ledger.py` で作り直し、同じ commit に入れる。

優先の欄：
- **高**：pjdhiro が先に見ると決めたページ。
- **低**：まだ pjdhiro のしっくり感を確かめていないページの既定。足すときは、とくに言われなければ低で入れる。

## 高

| 足した日 | ページ | 正本 | いまの状態 | 見てほしいところ | 済み |
|---|---|---|---|---|---|
| 2026-12-14 | 人材管理と、このサイトの読み物（`pd/reader/talent-management.html`） | `pd/knowledge/research/talent-management/READER-talent-management.md` | develop f97d71df5（レビューの高・中を直し、案 A で要点の畳みと出典の章を足した）。noindex。main には未送 | 働きごとの判定（見極める＝候補、ほか三つ＝確か）がしっくりくるか／「並べて見えること」の読み（当たるページが集まるのは心の側の説明）／Love駆動開発の見立てを引いた段の置き方 | |
| 2026-12-14 | リーダーシップとは（`pd/reader/leadership.html`） | `pd/knowledge/research/leadership/READER-leadership.md` | develop 89de53e81 の時点で ver. 1.003。概念ページ。工事中・noindex。作業は leadership-concept のセッション | 一旦の定義（集団が目指すものへ向かうように、集団の内から人に働きかけ、人の動きと関わりをまとめる働き）がしっくりくるか／言われ方の並べ方 | |
| 2026-12-14 | AI 壁打ちを調査に使う（`pd/ai-collab/ai-kabeuchi.html`・英語版 `ai-kabeuchi-en.html`）。AI協働のやり方 ノート集のノート | `pd/knowledge/research/ai-kabeuchi/READER-ai-kabeuchi.md`（英語版 `READER-ai-kabeuchi-en.md`） | ver. 1.028。随時更新中・検索に出す。13 回めのレビューの直しまで main 済み（a3a8062be）。Google に登録済み | Claude が書いた章の頭とカードへのつなぎ（主張→例→カードの前提）が、カードの趣旨に合うか／因子分析と比べた表／AI を作っている会社のヘルプの引き方 | |
| 2026-12-14 | AI 壁打ちで自己分析（`pd/ai-collab/ai-kabeuchi-self.html`・英語版 `ai-kabeuchi-self-en.html`）。同じノート集のノート | `pd/knowledge/research/ai-kabeuchi-self/READER-ai-kabeuchi-self.md`（英語版 `READER-ai-kabeuchi-self-en.md`） | ver. 1.010。随時更新中・検索に出す。main 済み（a04a83c45）。Google にインデックス登録をリクエストした（日英・12-14） | Claude が repo を読んで「自己分析として働いている」と読んだ所の取り出し方と、その読みがしっくりくるか／カードの置き場 | |
| 2026-12-14 | AI協働の進め方（`pd/ai-collab/ai-collab.html`・英語版 `ai-collab-en.html`）。同じノート集のノート | `pd/knowledge/research/ai-collab/READER-ai-collab.md`（英語版 `READER-ai-collab-en.md`） | ver. 1.013。随時更新中・検索に出す。main 済み（a04a83c45）。Love駆動開発の巻末の節 `#ldd-collab` から分けた独立の正本 | 題（今の節題を活かした Claude の案）／サイト全体に当たる所と、Love駆動開発に残した所の分け方 | |
| 2026-12-14 | エフェクチュエーションを実際にやるときの、細かな知識（`pd/reader/psyche-effectuation.html`）。概念ページ「エフェクチュエーションとは」から指すノート | `pd/knowledge/research/psyche-effectuation/READER-psyche-effectuation.md` | ver. 1.009（develop 57e4e2c86。原則ごとに、問い・一般の知識・頼める人・このサイトでは〔やり方と説明に分けた〕の表で、関わる知識の在りかを案内する形に組み直した。成功の正解を示さない）。main は ver. 1.006 まで出ている。日本語だけ・工事中・noindex | 「pjdhiro は…と見ています」の三か所（意思決定の論・駆動源の表に結んだ内面の謎・やっている人の一人として中から書く）の言い方／違う層の章と「このサイトの地図で見ると」の置き方／原則ごとの表の Claude の読みとずれ／表の主旨を先に定め直す（12-15 に、主旨を定めずに作った表と分かった）。最初の印象のカードは置かない（12-15） | |
| 2026-12-18 | 内発的動機とは（`pd/reader/intrinsic-motivation.html`）。標準ライブラリ | `pd/knowledge/research/intrinsic-motivation/READER-intrinsic-motivation.md` | main 3f2219092。工事中・noindex。12-18 に二枚に分け、誤解の章を下のページへ移した。ChatGPT のレビューは予約帳（`docs/tools/chatgpt-review-queue.md`）で待ち | 定義と、このサイトでの読み（欠けの駆動が生む渦の一つ）。章「よくある誤解」の解説の段とカードが、分けた先へ迷わず渡せるか | |
| 2026-12-18 | 内発的動機の誤解を、欠けの駆動で解く（`pd/reader/intrinsic-motivation-misreadings.html`）。アダプタ・新しいページ | `pd/knowledge/research/intrinsic-motivation/READER-intrinsic-motivation-misreadings.md` | main 3f2219092。工事中・noindex。ChatGPT のレビューも待ち | 七つの誤解の立て方と、今の答え（理想の向きだけを内発的動機と呼ぶところで誤解が起き、善悪の判断が源泉）。読者に出してよいか | |
| 2026-12-18 | このサイトのページの種類（`pd/reader/site-architecture.html`） | `pd/knowledge/research/site-about/READER-site-architecture.md` | develop 3294afbb8 の時点で ver. 1.071。工事中・noindex。main には送らない | おまけ「ゲームワールドモデルで読む」の辞書の名前（Claude の案：世界の案内・攻略法・世界の仕様・ステータス画面ほか）。あわせて、魔導書の章と二つのたとえを別々に並べた形と、まとめの章 |  |

## 低

まだ pjdhiro のしっくり感を確かめていないページを、ここに入れる。

| 足した日 | ページ | 正本 | いまの状態 | 見てほしいところ | 済み |
|---|---|---|---|---|---|
