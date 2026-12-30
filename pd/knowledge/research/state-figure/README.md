# 物語の文章から、心の状態遷移の図を描く（試作）

物語の文章を貼って押すと、心の状態遷移の図（SVG）が出るアプリの材料。まだ公開ページは無い。土台のモデルは「恐れと囚われの状態遷移モデル」（`../state-loop/`）、図の形の手本は「メロスの心の状態遷移」（`../state-loop-cases/`）。

| 役 | 置き場 |
|---|---|
| 図の部品。値の検査・状態の名前・広い版と狭い版の SVG | `pd/src/state-figure.js` |
| Claude に渡す文。値の JSON だけを返させる | `ask-figure.txt` |
| 見本の値。`state-core.json` の場面の値から起こした | `sample-melos.json`・`sample-frieren.json` |
| 試作の画面（非公開のアーティファクトのもと） | `docs/tools/state-figure-app.html` |
| 試験 | `node --test pd/scripts/state-figure.test.mjs` |

## 決めていること

- Claude には値だけを返させ、図はコードが描く。状態の名前も、値からコードが決める（`build-state-core-svg.py` の `judge` と同じ決まり）。
- 値は、恐れ・囚われ・耐性・圧・支えの五つ。欠けたら描かずに、欠けた所を返す。
- 読めない値は「読めない」、名前の付かない組は「名前が無い」と、図の中に見せる。
- 『走れメロス』と『葬送のフリーレン』の図の正本は、いまも `build-state-core-svg.py` が描く。この部品は、それを置き換えない。

## 直すとき

- 値の見分け方は、`../project-pattern-state/ask-state.txt` と同じ。どちらかを直したら、もう片方も見る。
- `state-core.json` の場面の値を直したら、見本の値も直す（試験が落ちて知らせる）。見本の耐性の段（足りている・ぎりぎり・尽きる）は正本に無いので、正本の文から Claude が付けた。
- 試作のアーティファクトには、`state-figure-app.html` を `index.html` の名で、`state-figure.js`・`ask-figure.txt`・`sample-melos.json` と一緒に置く。

## まだ決まっていないこと

- 読者への載せ方。リンクで開いたほかの人の画面では、アーティファクトの中から Claude を呼べない（2026-12-30 に公式の説明で確かめた）。
