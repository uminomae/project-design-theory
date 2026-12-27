# プロジェクトのデザインパターン：ステート

- 正本：`READER-project-pattern-state.md`（`pd/reader/project-pattern-state.html`・工事中・noindex・題は仮）
- 図：`pd/scripts/build-project-pattern-state-svg.py`。「する」「なってしまう」の二段の図は、中身を `CORE` に事例ごとに置き、広い版と狭い版を同じ関数で描く。事例を足すときは、ここに一つ足す
- 段階の表：`mind-state-words.json` の `method-project-pattern-state`
- 材料：`../class-model/STATE-parts.md`・`../class-model/RECORD-collaboration.md`

状態の名前は「いつも通り・揺れる・守る・抱える・変わる」（2026-12-27 に一つめの名を決めた）。`state-loop` で名前が替わったら、本文・表・図（`STATES`・`cards`・`CORE`）を合わせる。

はじめは、盛り込めるものをこの一枚に盛り込む。ほかのページとの重複は、後で整理する。

## 独立したページに分けるもの（案・Claude・2026-12-27）

### クラスに当たる概念

| 書く所 | 概念 | 独立ページ | いま書いてある所 |
|---|---|---|---|
| 人 | 守りたい穴 | ある：`protected-holes` | — |
| 人 | 自我の発達段階 | ある：`developmental-stages` | — |
| 人 | 固着 | 無い | `developmental-stages` の本文 |
| いまの状態 | 五つの状態の組 | ある：`state-loop` | — |
| いまの状態 | 守っている | ある：`defense-mechanisms` | — |
| いまの状態 | 揺れている | 近いものがある：`anxiety` | `state-loop` |
| いまの状態 | 抱えている | ある：`holding` | — |
| きっかけ | 圧 | 無い | `psyche-asis` の「要因に分ける」・`psyche-asis-loop` |
| きっかけ | 耐性 | 無い | 同じ |
| きっかけ | 支え | 無い | `state-loop`・`psyche-asis-loop` |
| きっかけ | 引かれること | 近いものがある：`falling` | この一枚の「引かれること、気づくこと、残してきたもの」 |
| きっかけ | 気づくこと | 近いものがある：`shikan` | 同じ・`acceptance-names`・`anxiety` |
| きっかけの奥 | 資源・心理資源 | 無い | この一枚の「圧・耐性・支えの奥に、資源を見る」 |
| いまの状態 | 囚われの強さ | 無い | `enneagram`・`psyche-asis`・この一枚 |
| 応じ方 | なってしまうこと | ある：`falling` | — |

### やり方

- 心の動きを、状態遷移図で書く手順。この一枚の「六つの手順」と、`psyche-asis-loop` の「自分の事例を、動かすとき」が重なっている。

### アダプタ

- 『走れメロス』の「間に合うか」への当てはめ。`state-loop`・`psyche-asis-loop` のメロスと重なっている。
- 『葬送のフリーレン』への当てはめ。守りが二つあり、旅でほどけたのは一つだけ、という読み。場面はアニメの紹介記事で確かめた。原作では未確認。
- 分かれ道の条件に、シャイン・ロジャーズ・マズローを当てる表。
- 状態遷移図を書く、AI との協働への当てはめ。
- As-Is/To-Be 分析への当てはめ。核は心の状態遷移で、これは使い道の一つ。
