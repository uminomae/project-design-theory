# プロジェクトのデザインパターン：ステート

- 正本：`READER-project-pattern-state.md`（`pd/reader/project-pattern-state.html`・工事中・noindex・題は仮）
- 図：`pd/scripts/build-project-pattern-state-svg.py`。物語の事例の図は `psyche-asis-loop` の側にあり、`pd/scripts/build-state-core-svg.py` が描く
- Claude に渡す文：`ask-state.txt`（ボタンと全文の畳みは `pd/scripts/ask_claude_markup.py` が組む）。もとの手順は `docs/tools/state-judge-prompt.md`
- 段階の表：`mind-state-words.json` の `method-project-pattern-state`
- 材料：`../class-model/STATE-parts.md`・`../class-model/RECORD-collaboration.md`

状態の名前は「いつも通り・揺れる・守る・抱える・変わる」（2026-12-27 に一つめの名を決めた）。`state-loop` で名前が替わったら、本文・表・図（`cards` と、`psyche-asis-loop/state-core.json`）を合わせる。

## 四枚の役目（2026-12-27 に分け直した）

| 種類 | ページ | 持つもの |
|---|---|---|
| 目次 | `state-loop-guide` | 行き先だけ |
| クラス | `state-loop` | 状態・移る原因・囚われの強さ・資源・「する」と「なってしまう」の意味 |
| アダプタ | `psyche-asis-loop` | 二つの物語の事例、As-Is/To-Be 分析とのつなぎ |
| やり方 | `project-pattern-state` | 六つの手順、書く所、足りない場面 |

同じ中身は一か所にだけ書き、ほかからはリンクで呼ぶ。

## 独立したページに分けるもの（案・Claude・2026-12-27）

### クラスに当たる概念

| 書く所 | 概念 | 独立ページ | いま書いてある所 |
|---|---|---|---|
| 人 | 守りたい穴 | ある：`protected-holes` | — |
| 人 | 自我の発達段階 | ある：`developmental-stages` | — |
| 人 | 固着 | 無い | `developmental-stages` の本文 |
| いまの状態 | 状態の定義と、名前の組 | ある：`state-loop` | — |
| いまの状態 | 守っている | ある：`defense-mechanisms` | — |
| いまの状態 | 揺れている | 近いものがある：`anxiety` | `state-loop` |
| いまの状態 | 抱えている | ある：`holding` | — |
| きっかけ | 圧 | 無い | `psyche-asis` の「要因に分ける」・`psyche-asis-loop` |
| きっかけ | 耐性 | 無い | 同じ |
| きっかけ | 支え | 無い | `state-loop`・`psyche-asis-loop` |
| きっかけ | 引かれること | 近いものがある：`falling` | `state-loop` の「何が、状態を動かすのか」 |
| きっかけ | 気づくこと | 近いものがある：`shikan` | 同じ・`acceptance-names`・`anxiety` |
| きっかけの奥 | 資源・心理資源 | 無い | `state-loop` の「圧・耐性・支えの奥に、資源を見る」 |
| いまの状態 | 囚われの強さ | 無い | `enneagram`・`psyche-asis`・`state-loop` |
| 応じ方 | なってしまうこと | ある：`falling` | — |

### アダプタ

- 状態遷移図を書く、AI との協働への当てはめ（いまはこの一枚の成果事例）。
