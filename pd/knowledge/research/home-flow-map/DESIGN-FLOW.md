# デザインフローの図（正本）

HOME の「デザインのフロー」に置く図の正本です。概論と Love駆動開発の小窓、図の独立ページ（`reader/design-flow.html`）も、同じ図を描きます。

## 書き方

- 図を直すときは、この md だけを直す。直したら `python3 -I pd/scripts/build-design-flow-json.py` で `pd/src/content/design-flow.json` を作り直し、続けて `node pd/scripts/build-design-flow-static.mjs` で静的な写しを作り直す。`scripts/check.sh` は、JSON と写しが食い違えば止める。
- 手元の作業ページ（本体の checkout の `dialogues/2026-12-09-flow-merge-map.html`・git に入らない）は、JSON から `node dialogues/build-flow-map.mjs` で作り直す写しで、正本ではない。
- 文字の前後の空白を残したい欄は、`` ` `` で囲む（囲みは JSON に入らない）。
- 座標は図の中の点（左上が 0。幅 880・高さ 640）。空の欄は、描く JS の既定の値になる。
- 文字とリンクの表の列：x・y は文字の位置、xEn は英語の画面だけの x。字は文字の大きさ、英字は英語の画面だけの大きさ。太さは文字の太さ（700 が太字）。寄せは start（既定）・middle・end。淡さは 0〜1。役の sample は凡例の見本。行き先（サイトの根から見たページ）を書いた行は緑のリンクになり、押すとまずモーダルで行き先の概要を見せる。
- 置き方の決まり（どのページを図に置くか、どこに置くか）は、`pd/index.html` の `<head>` のコメント「HOME の組み立ての決まり」の流れの図の段にある。

## 図の設定

- viewBox：0 0 880 640
- minWidth：600
- 題（日本語）：デザインフロー
- 題（英語）：Design flow
- 説明（日本語）：デザインフローの図。自分の枠では、入力・処理・出力の段ごとに頭・心・身体の三つの円が重なり、段から次の段へ三本の矢印が進む。自分の出力はハンドラ・ジョブ・作業（構想する・設計する・実行する）へ進み、そこから出力として環境へ出る。環境からの入力は、自分にもハンドラにも入る。上に駆動源（動機）があり、駆動源が Love の場合が Love駆動開発。環境と自分は同じ高さの枠で、あいだの下の端に、創造とはなどの全体にかかる見方を置く。円と箱は Being（状態）、矢印は Doing（入出力・処理）。緑のラベルはサイトのページへのリンク。
- 説明（英語）：The design flow. Inside the self, the three circles of head, heart, and body overlap at each stage of input, processing, and output, and three arrows lead from one stage to the next. The self's output goes to the handler / job / work (envision, design, execute), which sends output to the environment. Input from the environment reaches both the self and the handler. Above sits the driving source (motive); when it is Love, the whole is Love-Driven Dev. The self and the environment are frames of the same height, and at the bottom edge between them sit views that cover the whole, such as creation. Circles and boxes are Being (state); arrows are Doing (input/output, processing). Green labels link to pages on this site.

## 形

| 形 | 役 | x | y | w | h | rx | cx | cy | r |
|---|---|---|---|---|---|---|---|---|---|
| rect | frame | 14 | 40 | 500 | 548 | 12 |  |  |  |
| circle |  |  |  |  |  |  | 246 | 191 | 34 |
| circle |  |  |  |  |  |  | 294 | 191 | 34 |
| circle |  |  |  |  |  |  | 270 | 225 | 34 |
| circle |  |  |  |  |  |  | 246 | 311 | 34 |
| circle |  |  |  |  |  |  | 294 | 311 | 34 |
| circle |  |  |  |  |  |  | 270 | 345 | 34 |
| circle |  |  |  |  |  |  | 246 | 431 | 34 |
| circle |  |  |  |  |  |  | 294 | 431 | 34 |
| circle |  |  |  |  |  |  | 270 | 465 | 34 |
| rect | box | 550 | 206 | 100 | 170 | 8 |  |  |  |
| rect | box | 560 | 220 | 80 | 32 | 6 |  |  |  |
| rect | box | 560 | 274 | 80 | 32 | 6 |  |  |  |
| rect | box | 560 | 328 | 80 | 32 | 6 |  |  |  |
| rect | frame | 800 | 40 | 56 | 548 | 12 |  |  |  |
| rect | box | 525 | 62 | 150 | 64 | 8 |  |  |  |
| rect | legend | 26 | 598 | 22 | 14 | 3 |  |  |  |

## 矢印

| 道筋 | 太さ | 注 |
|---|---|---|
| `M246 225 V273` |  |  |
| `M294 225 V273` |  |  |
| `M270 259 V307` |  |  |
| `M246 345 V393` |  |  |
| `M294 345 V393` |  |  |
| `M270 379 V427` |  |  |
| `M600 254 V271` |  |  |
| `M600 308 V325` |  |  |
| `M796 146 H520 V186 H332` | 2 | 環境からの入力（自分へ） |
| `M600 146 V202` | 2 | 環境からの入力（ハンドラへ） |
| `M640 128 V143` | 2 | 駆動源から入力へ |
| `M330 448 H520 V291 H546` | 2 | 自分の出力からハンドラへ |
| `M654 336 H796` | 2 | ハンドラから環境への出力 |
| `M330 605 H366` | 2 | 凡例 |

## 文字とリンク

### 上の端（概論と駆動源）

| 日本語 | 英語 | 行き先 | x | y | xEn | 字 | 英字 | 太さ | 寄せ | 淡さ | 役 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| プロジェクトデザインとは（概論）↗ | What is project design? (Introduction)↗ | reader/susumekata.html | 440 | 24 |  | 13 |  | 700 | middle |  |  |
| Love の場合＝ | `When it is Love: ` |  | 586 | 52 |  | 11 |  |  | end |  |  |
| Love駆動開発↗ | Love-Driven Dev↗ | reader/love-driven-dev.html | 588 | 52 |  | 11 |  |  |  |  |  |
| 駆動源 | Driving source |  | 600 | 82 |  | 13 |  | 700 | middle |  |  |
| 動機 | `Motive` |  | 600 | 99 |  | 11 |  |  | middle | 0.85 |  |
| Love と駆動源を見るページ↗ | Love and driving sources↗ | reader/shelf-love.html | 600 | 117 |  | 9 |  |  | middle |  |  |
| 人生の駆動源↗ | Life drivers↗ | reader/life-drivers.html | 682 | 82 |  | 10 |  |  |  |  |  |

### 自分

| 日本語 | 英語 | 行き先 | x | y | xEn | 字 | 英字 | 太さ | 寄せ | 淡さ | 役 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 自分 | Self |  | 26 | 60 |  | 14 |  | 700 |  |  |  |
| 意識とは（as）↗ | Consciousness (as)↗ | as/ | 64 | 60 |  | 11 |  |  |  |  |  |
| 自我を見るページ↗ | The ego↗ | reader/shelf-self.html | 190 | 60 |  | 11 |  |  |  |  |  |
| 発達段階と Falling の図↗ | Stages and Falling↗ | reader/self-stage-circle.html | 306 | 60 | 258 | 11 |  |  |  |  |  |
| 頭・心・身体クラス（三つが重なって動く） | Head, heart, and body class (the three move overlapping) |  | 270 | 151 |  | 12 |  | 700 | middle | 0.7 |  |
| 能力とは↗ | Abilities↗ | reader/abilities.html | 270 | 132 |  | 10 |  |  | middle |  |  |
| 頭 | Head |  | 234 | 186 |  | 11 |  |  | middle | 0.75 |  |
| 心 | Heart |  | 306 | 186 |  | 11 |  |  | middle | 0.75 |  |
| 身体 | Body |  | 270 | 244 |  | 11 |  |  | middle | 0.75 |  |
| 頭 | Head |  | 234 | 306 |  | 11 |  |  | middle | 0.75 |  |
| 心 | Heart |  | 306 | 306 |  | 11 |  |  | middle | 0.75 |  |
| 身体 | Body |  | 270 | 364 |  | 11 |  |  | middle | 0.75 |  |
| 頭 | Head |  | 234 | 426 |  | 11 |  |  | middle | 0.75 |  |
| 心 | Heart |  | 306 | 426 |  | 11 |  |  | middle | 0.75 |  |
| 身体 | Body |  | 270 | 484 |  | 11 |  |  | middle | 0.75 |  |
| 入力 | Input |  | 200 | 212 |  | 13 |  | 600 | end | 0.7 |  |
| 処理 | Processing |  | 200 | 332 |  | 13 | 11 | 600 | end | 0.7 |  |
| 出力 | Output |  | 200 | 452 |  | 13 |  | 600 | end | 0.7 |  |
| 意思決定とは↗ | Decision-making↗ | reader/decision-making.html | 200 | 468 |  | 10 |  |  | end |  |  |
| 認知 | Cognition |  | 420 | 179 |  | 11 |  |  | middle |  |  |
| 体と頭脳の信号 | Body–brain signals |  | 420 | 202 |  | 10 |  |  | middle | 0.85 |  |
| 止観とは↗ | Shikan↗ | reader/shikan.html | 340 | 228 |  | 10 |  |  |  |  |  |
| 発達段階とは↗ | Developmental stages↗ | reader/developmental-stages.html | 340 | 242 |  | 10 |  |  |  |  |  |
| メタ認知とは↗ | Metacognition↗ | reader/metacognition.html | 340 | 256 |  | 10 |  |  |  |  |  |
| 情報処理 | Information processing |  | 208 | 278 |  | 10 |  |  | end | 0.85 |  |
| 思考とは↗ | Thinking↗ | reader/thinking.html | 208 | 291 |  | 10 |  |  | end |  |  |
| 欠損駆動思考（ks）↗ | Lack-driven thinking (ks)↗ | ks/ | 208 | 304 |  | 10 |  |  | end |  |  |
| 感情処理とは↗ | Emotional processing↗ | reader/emotional-processing.html | 334 | 278 |  | 10 |  |  |  |  |  |
| 不安とは↗ | Anxiety↗ | reader/anxiety.html | 334 | 291 |  | 10 |  |  |  |  |  |
| 心理的防衛機制とは↗ | Defense mechanisms↗ | reader/defense-mechanisms.html | 334 | 304 |  | 10 |  |  |  |  |  |
| 心の動きを見るページ↗ | `Movements of the mind↗` | reader/shelf-mind.html | 334 | 317 |  | 10 |  |  |  |  |  |

### ハンドラと、入力・出力

| 日本語 | 英語 | 行き先 | x | y | xEn | 字 | 英字 | 太さ | 寄せ | 淡さ | 役 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ハンドラ・ジョブ・作業 | Handler / job / work |  | 600 | 392 |  | 12 | 11 | 700 | middle |  |  |
| プロジェクトとは↗ | Project↗ | reader/project.html | 600 | 408 |  | 10 |  |  | middle |  |  |
| 構想する | Envision |  | 600 | 241 |  | 12 | 11 | 700 | middle |  |  |
| 設計する | Design |  | 600 | 295 |  | 12 | 11 | 700 | middle |  |  |
| 実行する | Execute |  | 600 | 349 |  | 12 | 11 | 700 | middle |  |  |
| 構想とは↗ | Envisioning↗ | reader/kousou.html | 656 | 268 |  | 10 |  |  |  |  |  |
| デザインとは↗ | Design↗ | reader/design.html | 712 | 268 | 732 | 10 |  |  |  |  |  |
| プロジェクトマネジメントとは↗ | Project management↗ | reader/project-management.html | 656 | 284 |  | 9 |  |  |  |  |  |
| 入力 | Input |  | 728 | 136 |  | 11 |  | 600 | middle |  |  |
| 自分にも、ハンドラにも | to the self and the handler |  | 580 | 140 | 604 | 10 |  |  | middle | 0.7 |  |
| リクエスト | Request |  | 606 | 170 |  | 11 |  |  |  |  |  |
| AI 社会の諸問題↗ | Problems of the AI society↗ | reader/shelf-ai-society.html | 606 | 184 |  | 10 |  |  |  |  |  |
| 出力 | Output |  | 728 | 326 |  | 11 |  | 600 | middle |  |  |
| アウトプット | Outputs |  | 728 | 352 |  | 10 |  |  | middle |  |  |
| アウトカム | Outcomes |  | 728 | 366 |  | 10 |  |  | middle |  |  |
| 環境適応（経営学・PMBOK など） | Adaptation (management, PMBOK) |  | 600 | 423 |  | 9 |  |  | middle |  |  |
| 経営学は、どこまで効くか↗ | How far management works↗ | reader/management-drivers.html | 600 | 438 |  | 10 |  |  | middle |  |  |
| 経営学と金融を見るページ↗ | `Management science and finance↗` | reader/shelf-org.html | 600 | 453 |  | 10 |  |  | middle |  |  |

### 環境

| 日本語 | 英語 | 行き先 | x | y | xEn | 字 | 英字 | 太さ | 寄せ | 淡さ | 役 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 環境 | Environment |  | 828 | 64 |  | 15 | 9 | 700 | middle |  |  |

### 環境の側の見方（駆動源のそば・環境の枠のそば）

| 日本語 | 英語 | 行き先 | x | y | xEn | 字 | 英字 | 太さ | 寄せ | 淡さ | 役 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Falling とは↗ | Falling↗ | reader/falling.html | 682 | 98 |  | 10 |  |  |  |  |  |
| 創造とは（cs）↗ | Creation (cs)↗ | cs/ | 792 | 540 |  | 11 |  |  | end |  |  |
| 数と回転を見るページ↗ | Numbers and rotation↗ | reader/shelf-number.html | 792 | 558 |  | 10 |  |  | end |  |  |

### 凡例

| 日本語 | 英語 | 行き先 | x | y | xEn | 字 | 英字 | 太さ | 寄せ | 淡さ | 役 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 箱・円＝Being（状態） | Boxes and circles = Being (state) |  | 54 | 610 |  | 12 |  |  |  |  |  |
| 矢印＝Doing（入出力・処理） | Arrows = Doing (input/output, processing) |  | 374 | 610 |  | 12 |  |  |  |  |  |
| ページ名↗ | Page name↗ |  | 26 | 632 |  | 12 |  |  |  |  | sample |
| ＝サイトのページ（押すと開く） | = a page on this site (click to open) |  | 100 | 632 |  | 12 |  |  |  |  |  |
