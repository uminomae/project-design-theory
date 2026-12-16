# 全部の公開 HTML に、ナレッジタイプの印を付ける計画（2026-12-16・Claude の案）

ナレッジタイプの分類（`DESIGN-page-kinds.md` §4・§5）を、repo の公開の HTML の全部に、印 `<meta name="pd-knowledge-type">` として付ける。印は HTML（雛形）の一か所だけに書き、別の表は持たない（`PLAN-knowledge-type-management.md`）。

## 0. 対象（2026-12-16 に数えた）

| 束 | 枚数 | 今の仕分け |
|---|---|---|
| pd（`check-page-kinds.py` が見る公開の HTML） | `count-page-kinds.py` の出力 | `CLASSIFY-html.tsv`（12-16 夕に破棄）に行がある（無いのは 時間とは の 1 枚） |
| cs・as・ks | 28 | まだ仕分けていない |

- pd の雛形：読み物と概念ページは `pd/scripts/reader-*-template.html`。雛形が見当たらないのは 3 枚（thinking-definitions・gravity-love・three-and-seven）で、どこに書くかを作業の始めに確かめる。原典の訳・転送・HOME・`content/`・`src/` の印をどこに書いているかも、同じく確かめる。
- cs・as・ks の HTML は、ページそのものが正本のものが多い。生成の道具があるかを、作業の始めに確かめる。

## 1. 先に決めること（pjdhiro・2026-12-16・案のとおりに決めた）

| 問い | 決めた |
|---|---|
| Q1 種類の外のページ（転送・404・しまったもの・開発用の見本・生成の記録）に、印を付けるか | 値 `outside` を付ける。全部のページに印があることを検査で見られる |
| Q2 英語版（*-en）の値 | 元の日本語のページと同じ値 |
| Q3 印だけを足す commit で、読み物の版（ver.）が全部 0.001 上がる。よいか | 一度だけなので、上げる。最終更新日も動く |
| Q4 サブの分類と親の印（`pd-knowledge-type-sub`・`pd-knowledge-parent`）も、今付けるか | 今はナレッジタイプの印だけ。サブと親は、要る場面が出てから |

## 2. pd に付ける（機械で写す）

今の仕分けから写す。写しの表は作業のあいだだけの一時のもので、残さない（正本は HTML の印）。

| 今の印（CLASSIFY） | 枚数 | ナレッジタイプの値 |
|---|---|---|
| map | 11 | `map` |
| site | 11 | `readme` |
| pjdhiro-method | 12 | `proc` |
| tool | 1 | `app` |
| reference | 2 | `own-lib`（Love駆動開発の依存の一覧） |
| 用語集 | 1 | `map` |
| source-translation | 28 | `ext-lib` |
| concept（概念ページ） | 47 | 自作の語の 5 枚は `own-lib`、ほかは `std-lib`（英語版は元と同じ） |
| reading（読み物） | 74 | 設計図書 §7.2 の仕分けのとおり（手順書は `proc`、テストコードは `test`、記録は `log` …）。§7.2 に無い行（英語版など）は元に合わせる |
| redirect・system・公開しない | 29＋1＋8 | `outside`（Q1） |
| 時間とは | 1 | 判断の仕方を当てる（案は `std-lib`） |

- 写したあと、数を種類ごとに数え直し、`scripts/count-page-kinds.py` の出力と比べる。合わないものは一枚ずつ見る。

## 3. 検査を広げる

- `scripts/check-page-kinds.py` に、ナレッジタイプの印を足す：公開の HTML の全部に `pd-knowledge-type` が一つあり、値が決まりの中にある。印の無いページは check.sh で止まる。
- 対象に cs・as・ks を足す。
- 新しいページは、印を付けないと入らない。Claude が判断の仕方を当てて付け、初めて出すかを聞くときに、種類も一緒に聞く。

## 4. cs・as・ks の 32 枚（案・Claude・2026-12-16）

数え直すと 32 枚だった（前の 28 は、しまったもの 4 枚を数えていなかった）。判断の仕方（設計図書 §5）の問いを全部当て、子は親に合わせる・親は目次でもよい、もあわせて当てた。創造とは・意識とは・欠損駆動思考は、このサイトが立てた見立てなので、その中の読み物は自作ライブラリの子とした。

| ページ | はいの問い | 案 | 迷い |
|---|---|---|---|
| `cs/index.html`（創造とは） | 4 目次・9 自作 | `map` | 五段階の図と 30 分野の記録への入口が主。自作ライブラリの親の目次（能力とはと同じ形） |
| `ks/index.html`（欠損駆動思考） | 4 目次・9 自作 | `map` | 同じ。調べ・devlog・跡への入口が主 |
| `as/index.html`（意識とは） | 9 自作・4 目次 | `own-lib`（pjdhiro・決めた） | 子の読み物が無く、本文（生存と信頼の軸）がこのページにある |
| `cs/reader/five-stages.html`・`-en` | 9 自作 | `own-lib` | 五段階の今の定義 |
| `cs/reader/creative-drivers.html` | 9 自作・（標準） | `own-lib` | 論を集めて当てるが、問いは五段階の駆動源で、親（創造とは）に合わせた。論の解説が主なら `std-lib` |
| `cs/reader/wave-vortex.html` | 9 自作（構造類似） | `own-lib` | 渦の直観を物理の歴史で確かめる探索のノート |
| `cs/reader/research-history.html` | 5 記録・9 自作 | `log`（pjdhiro・決めた） | 仮説が調べられてきた道のりが主 |
| `ks/connection-stability.html` | 9 自作・（標準） | `own-lib` | 欠損駆動思考の探究の一つ。親に合わせた |
| `ks/signal-layers.html` | 9 自作・（標準） | `own-lib` | 同じ |
| `cs/sources.html`（原典の台帳） | 4 目次・7 外部 | `map` | 材料の論文の索引（用語集と同じく、ライブラリの索引） |
| `cs/evidence/…/ref08_kelvin-1867_on-vortex-atoms_zapatopi.html` | 7 外部 | `ext-lib` | 原典の写し（1867）。公開に置いておくかは別に見る |
| `ks/devlog.html` | 5 記録 | `log` | 開発の記録を見せる窓 |
| `ks/consciousness.html`（意識の構造） | 2 アプリ・（試し） | `outside` | ページの中身がおかしく、試作を `ks/archive/consciousness.html` にしまい、もとの URL は入口へ送る転送にした（pjdhiro・2026-12-16・711f86d43）。転送のページは `outside` |
| `ks/threejs/01consciousness.html` | — | `outside` | 前の試作 |
| しまったもの 4 枚（`as/archive/…` 2・`cs/archive/dashboard.html`・`ks/archive/guides/meta-overview.html`） | 0 | `outside` | |
| 開発用 4 枚（`as/dev-components.html`・`cs/dev-components.html`・`ks/design-system.html`・`cs/clear-storage.html`） | 0 | `outside` | |
| devlog の表紙の生成 9 枚（`ks/content/devlog/prompts/session-00N-generator.html`） | 0 | `outside` | |

数：`own-lib` 7・`map` 3・`log` 2・`ext-lib` 1・`outside` 19（転送になった意識の構造を含む。書き込んだあとに数え直した。案のときの 8・17 は数え違い）。

迷いの大きかった三つのうち、as の入口は `own-lib`、調査の経緯は `log` に決めた（pjdhiro・2026-12-16）。意識の構造はしまって転送にした。ほかの 28 枚は案のとおりに書き込んだ。

書き込んだ（2026-12-16）：意識の構造を除く 31 枚に印を入れ、検査は cs・as・ks でも止める（値を決めていない意識の構造だけは `ROLE_PENDING` で知らせるだけ）。cs の読み物三本の値は、正本の front matter の `page:` の `role` に書き、生成で差し込む。五段階は雛形に書く。

## 5. 担い手と順

1. Q1〜Q4 を決める（済んだ・2026-12-16）。
2. pd に写す・検査を広げる（§2・§3）：別のセッション一つ。触るのは雛形と検査の道具で、ほかのセッションと重ならないようにする。生成・check.sh・公開ページの点検の表を通し、develop に入れる。
3. cs・as・ks（§4）：案はこの設計のセッションで出し、決まったら、§2 のセッションか別のセッションで書き込む。
4. 公開の見た目は変わらない。main へ送るときは、判断待ちのページ（時間とは など）を名指しで聞く。

## 6. 確かめ

- 種類ごとの数が、設計図書 §4 と合う。
- check.sh が、印の無いページ・決まりの外の値で止まる（試しに一枚外して見る）。
- 生成物の印と雛形の印が同じ。
