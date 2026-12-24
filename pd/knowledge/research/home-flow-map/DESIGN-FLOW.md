# プロジェクトデザインのフローの図（正本）

HOME の「プロジェクトデザインのフロー」に置く図の正本です。概論と Love駆動開発の小窓、図の独立ページ（`reader/design-flow.html`）も、同じ図を描きます。

## 書き方

- 図を直すときは、この md だけを直す。直したら `python3 -I pd/scripts/build-design-flow-json.py` で `pd/src/content/design-flow.json` を作り直し、続けて `node pd/scripts/build-design-flow-static.mjs` で静的な写しを作り直す。`scripts/check.sh` は、JSON と写しが食い違えば止める。
- 手元の作業ページ（本体の checkout の `dialogues/2026-12-09-flow-merge-map.html`・git に入らない）は、JSON から `node dialogues/build-flow-map.mjs` で作り直す写しで、正本ではない。
- 文字の前後の空白を残したい欄は、`` ` `` で囲む（囲みは JSON に入らない）。
- 座標は図の中の点（左上が 0。幅 880・高さ 710）。空の欄は、描く JS の既定の値になる。
- 文字とリンクの表の列：x・y は文字の位置、xEn は英語の画面だけの x。字は文字の大きさ、英字は英語の画面だけの大きさ。太さは文字の太さ（700 が太字）。寄せは start（既定）・middle・end。淡さは 0〜1。役の sample は凡例の見本。鍵は、ほかの図（自他と認知の円に重ねた図など）がこの語を引くための名で、この図の見た目には効かない（2026-12-12）。行き先（サイトの根から見たページ）を書いた行は緑のリンクになり、押すとまずモーダルで行き先の概要を見せる。
- 図の語（2026-12-10・pjdhiro）：凡例は Being・状態・資源／Doing・振る舞い・変化、自分の段は入力・処理・出力（投入・活動・産出）、環境から自分へは変化・イベント、枠は作業（中にフィードバック・改善の矢印と入れ子〔フローで、フローを直す〕の注記）、作業へは要求・環境へは応答、外部・環境、全体（システム）。英語は対応する短い語。
- 置き方の決まり（どのページを図に置くか、どこに置くか）は、`pd/index.html` の `<head>` のコメント「HOME の組み立ての決まり」の流れの図の段にある。

## 図の設定

- viewBox：0 0 880 710
- minWidth：600
- 題（日本語）：プロジェクトデザインのフロー
- 題（英語）：The flow of project design
- 説明（日本語）：プロジェクトデザインのフローの図。自分の枠では、入力・処理・出力（投入・活動・産出）の段ごとに頭・心・身体の三つの円が重なり、段から次の段へ三本の矢印が進む。外部・環境からの変化・イベントは、自分にも作業にも入る（作業へは要求として）。自分の出力は作業（現状を分析する・構想する・設計する・実行する）へ進み、そこから応答として環境へ出る。作業の中では、実行から設計へ、また現状の分析へ、フィードバック・改善の矢印が戻る。作業の中には、同じ流れが入れ子に入る（フローで、フローを直す）。上に駆動源があり、駆動源が Love の場合が Love駆動開発。環境と自分は同じ高さの枠で、あいだの下の端に、創造とはなどの全体（システム）を横断する見方を置く。円と箱は Being・状態・資源、矢印は Doing・振る舞い・変化。緑のラベルはサイトのページへのリンク。
- 説明（英語）：The flow of project design. Inside the self, the three circles of head, heart, and body overlap at each stage of input, processing, and output (inputs, activities, outputs), and three arrows lead from one stage to the next. Changes and events from the external environment reach both the self and the work (the work receives them as requests). The self's output goes to the work (analyze, envision, design, execute), which sends a response to the environment. Inside the work, feedback / improvement arrows return from execute to design and to analyze. The same flow nests inside the work (the flow improves the flow). Above sits the driving source; when it is Love, the whole is Love-Driven Dev. The self and the environment are frames of the same height, and at the bottom edge between them sit views that cross the whole (system), such as creation. Circles and boxes are Being / state / resource; arrows are Doing / behavior / change. Green labels link to pages on this site.

## 形

| 形 | 役 | x | y | w | h | rx | cx | cy | r |
|---|---|---|---|---|---|---|---|---|---|
| rect | frame | 14 | 40 | 500 | 616 | 12 |  |  |  |
| circle |  |  |  |  |  |  | 246 | 191 | 34 |
| circle |  |  |  |  |  |  | 294 | 191 | 34 |
| circle |  |  |  |  |  |  | 270 | 225 | 34 |
| circle |  |  |  |  |  |  | 246 | 311 | 34 |
| circle |  |  |  |  |  |  | 294 | 311 | 34 |
| circle |  |  |  |  |  |  | 270 | 345 | 34 |
| circle |  |  |  |  |  |  | 246 | 431 | 34 |
| circle |  |  |  |  |  |  | 294 | 431 | 34 |
| circle |  |  |  |  |  |  | 270 | 465 | 34 |
| rect | box | 595 | 309 | 127 | 230 | 8 |  |  |  |
| rect | box | 602 | 317 | 96 | 32 | 6 |  |  |  |
| rect | box | 602 | 371 | 96 | 32 | 6 |  |  |  |
| rect | box | 602 | 425 | 96 | 32 | 6 |  |  |  |
| rect | box | 602 | 479 | 96 | 32 | 6 |  |  |  |
| rect | frame | 800 | 40 | 56 | 616 | 12 |  |  |  |
| rect | box | 582 | 62 | 136 | 64 | 8 |  |  |  |
| rect | legend | 26 | 666 | 22 | 14 | 3 |  |  |  |

## 矢印

| 道筋 | 太さ | 注 |
|---|---|---|
| `M246 225 V273` |  |  |
| `M294 225 V273` |  |  |
| `M270 259 V307` |  |  |
| `M246 345 V393` |  |  |
| `M294 345 V393` |  |  |
| `M270 379 V427` |  |  |
| `M650 351 V368` |  |  |
| `M650 405 V422` |  |  |
| `M650 459 V476` |  |  |
| `M626 477 V460` |  | フィードバック・改善（作業の中で、実行から設計へ） |
| `M700 495 H714 V333 H701` |  | フィードバック・改善（作業の中で、実行から現状の分析へ） |
| `M796 186 H332` | 2 | 環境からの入力（自分へ） |
| `M650 186 V305` | 2 | 環境からの入力（作業へ・要求） |
| `M690 128 V183` | 2 | 駆動源から入力へ |
| `M330 448 H591` | 2 | 自分の出力から作業へ |
| `M726 448 H796` | 2 | 作業から環境への出力（応答） |
| `M330 673 H366` | 2 | 凡例 |

## 文字とリンク

### 上の端（概論と駆動源）

| 日本語 | 英語 | 行き先 | x | y | xEn | 字 | 英字 | 太さ | 寄せ | 淡さ | 役 | 鍵 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| プロジェクトデザインとは（概論）↗ | What is project design? (Introduction)↗ | reader/susumekata.html | 440 | 24 |  | 13 |  | 700 | middle |  |  |  |
| Love の場合＝ | `When it is Love: ` |  | 636 | 52 |  | 11 |  |  | end |  |  |  |
| Love駆動開発↗ | Love-Driven Dev↗ | reader/love-driven-dev.html | 638 | 52 |  | 11 |  |  |  |  |  |  |
| 駆動源 | Driving source |  | 650 | 82 |  | 13 |  | 700 | middle |  |  | driver |
| Love と駆動源を見るページ↗ | Love and driving sources↗ | reader/shelf-love.html | 650 | 117 |  | 9 |  |  | middle |  |  |  |
| 人生の駆動源↗ | Life drivers↗ | reader/life-drivers.html | 723 | 82 |  | 10 |  |  |  |  |  |  |

### 自分

| 日本語 | 英語 | 行き先 | x | y | xEn | 字 | 英字 | 太さ | 寄せ | 淡さ | 役 | 鍵 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 自分 | Self |  | 26 | 60 |  | 14 |  | 700 |  |  |  | self |
| 意識とは（as）↗ | Consciousness (as)↗ | as/ | 64 | 60 |  | 11 |  |  |  |  |  |  |
| 自我を見るページ↗ | The ego↗ | reader/shelf-self.html | 190 | 60 |  | 11 |  |  |  |  |  |  |
| 自我の発達段階と Falling の図↗ | Stages and Falling↗ | reader/self-stage-circle.html | 306 | 60 | 258 | 11 |  |  |  |  |  |  |
| 頭・心・身体（三つが重なって動く） | Head, heart, and body (the three move overlapping) |  | 270 | 151 |  | 12 |  | 700 | middle | 0.7 |  |  |
| 能力とは↗ | Abilities↗ | reader/abilities.html | 270 | 132 |  | 10 |  |  | middle |  |  |  |
| 頭 | Head |  | 234 | 186 |  | 11 |  |  | middle | 0.75 |  | head |
| 心 | Heart |  | 306 | 186 |  | 11 |  |  | middle | 0.75 |  | heart |
| 身体 | Body |  | 270 | 244 |  | 11 |  |  | middle | 0.75 |  | body |
| 頭 | Head |  | 234 | 306 |  | 11 |  |  | middle | 0.75 |  |  |
| 心 | Heart |  | 306 | 306 |  | 11 |  |  | middle | 0.75 |  |  |
| 身体 | Body |  | 270 | 364 |  | 11 |  |  | middle | 0.75 |  |  |
| 頭 | Head |  | 234 | 426 |  | 11 |  |  | middle | 0.75 |  |  |
| 心 | Heart |  | 306 | 426 |  | 11 |  |  | middle | 0.75 |  |  |
| 身体 | Body |  | 270 | 484 |  | 11 |  |  | middle | 0.75 |  |  |
| 入力 | Input |  | 200 | 212 |  | 13 |  | 600 | end | 0.7 |  | in |
| （投入） | (inputs) |  | 200 | 226 |  | 10 |  |  | end | 0.7 |  |  |
| 処理 | Processing |  | 200 | 332 |  | 13 | 11 | 600 | end | 0.7 |  | proc |
| （活動） | (activities) |  | 200 | 346 |  | 10 |  |  | end | 0.7 |  |  |
| 出力 | Output |  | 200 | 452 |  | 13 |  | 600 | end | 0.7 |  | out |
| （産出） | (outputs) |  | 200 | 466 |  | 10 |  |  | end | 0.7 |  |  |
| 意思決定とは↗ | Decision-making↗ | reader/decision-making.html | 200 | 481 |  | 10 |  |  | end |  |  |  |
| 変化・イベント | Change / event |  | 420 | 179 |  | 11 |  |  | middle |  |  | event |
| 身体や神経の信号 | Body and nerve signals |  | 420 | 202 |  | 10 |  |  | middle | 0.85 |  |  |
| 止観とは↗ | Shikan↗ | reader/shikan.html | 340 | 228 |  | 10 |  |  |  |  |  |  |
| 自我の発達段階とは↗ | Developmental stages↗ | reader/developmental-stages.html | 340 | 242 |  | 10 |  |  |  |  |  |  |
| メタ認知とは↗ | Metacognition↗ | reader/metacognition.html | 340 | 256 |  | 10 |  |  |  |  |  |  |
| 情報処理 | Information processing |  | 208 | 278 |  | 10 |  |  | end | 0.85 |  |  |
| 思考とは↗ | Thinking↗ | reader/thinking.html | 208 | 291 |  | 10 |  |  | end |  |  |  |
| 欠損駆動思考（ks）↗ | Lack-driven thinking (ks)↗ | ks/ | 208 | 304 |  | 10 |  |  | end |  |  |  |
| 心の状態で言葉はどう誤解されるのか↗ | How words are misread by state of mind↗ | reader/mind-state-words.html | 208 | 317 |  | 10 |  |  | end |  |  |  |
| 感情処理とは↗ | Emotional processing↗ | reader/emotional-processing.html | 334 | 278 |  | 10 |  |  |  |  |  |  |
| 不安とは↗ | Anxiety↗ | reader/anxiety.html | 334 | 291 |  | 10 |  |  |  |  |  |  |
| 心理的防衛機制とは↗ | Defense mechanisms↗ | reader/defense-mechanisms.html | 334 | 304 |  | 10 |  |  |  |  |  |  |
| 心の動きを見るページ↗ | `Movements of the mind↗` | reader/shelf-mind.html | 334 | 317 |  | 10 |  |  |  |  |  |  |
| 心理的安全性とは↗ | Psychological safety↗ | reader/psychological-safety.html | 334 | 330 |  | 10 |  |  |  |  |  |  |

### 作業と、入力・出力

| 日本語 | 英語 | 行き先 | x | y | xEn | 字 | 英字 | 太さ | 寄せ | 淡さ | 役 | 鍵 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 作業 | Work |  | 650 | 551 |  | 12 | 11 | 700 | middle |  |  | work |
| 現状を分析する | Analyze |  | 650 | 338 |  | 12 | 11 | 700 | middle |  |  | analyze |
| 構想する | Envision |  | 650 | 392 |  | 12 | 11 | 700 | middle |  |  | envision |
| 設計する | Design |  | 650 | 446 |  | 12 | 11 | 700 | middle |  |  | design |
| 実行する | Execute |  | 650 | 500 |  | 12 | 11 | 700 | middle |  |  | execute |
| 入れ子<br>（フローで、フローを直す） | Nesting: the flow<br>improves the flow |  | 658 | 523 |  | 9 |  |  | middle | 0.85 |  |  |
| フィードバック・<br>改善 | Feedback /<br>improvement |  | 591 | 474 |  | 9 |  |  | end |  |  |  |
| 構想とは↗ | Envisioning↗ | reader/kousou.html | 590 | 414 |  | 10 |  |  | end |  |  |  |
| デザインとは↗ | Design↗ | reader/design.html | 590 | 428 |  | 10 |  |  | end |  |  |  |
| 入力 | Input |  | 745 | 176 |  | 11 |  | 600 | middle |  |  |  |
| 要求 | Request |  | 656 | 215 |  | 11 |  |  |  |  |  | request |
| AI 社会の諸問題↗ | Problems of the AI society↗ | reader/shelf-ai-society.html | 656 | 229 |  | 10 |  |  |  |  |  |  |
| 出力 | Output |  | 761 | 438 |  | 11 |  | 600 | middle |  |  |  |
| 応答 | Response |  | 761 | 464 |  | 11 |  |  | middle |  |  | response |
| アウトプット | Outputs |  | 761 | 478 |  | 9 |  |  | middle | 0.85 |  | outputs |
| アウトカム | Outcomes |  | 761 | 490 |  | 9 |  |  | middle | 0.85 |  | outcome |
| 環境適応（経営学・PMBOK など） | Adaptation (management, PMBOK) |  | 650 | 580 |  | 9 |  |  | middle |  |  |  |
| 経営学と金融を見るページ↗ | `Management science and finance↗` | reader/shelf-org.html | 650 | 595 |  | 10 |  |  | middle |  |  |  |
| プロジェクトマネジメントとは↗ | Project management↗ | reader/project-management.html | 650 | 610 |  | 10 |  |  | middle |  |  |  |

### 環境

| 日本語 | 英語 | 行き先 | x | y | xEn | 字 | 英字 | 太さ | 寄せ | 淡さ | 役 | 鍵 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 外部・<br>環境 | External /<br>environment |  | 828 | 64 |  | 13 | 9 | 700 | middle |  |  | env |

### 環境の側の見方（駆動源のそば・環境の枠のそば）

| 日本語 | 英語 | 行き先 | x | y | xEn | 字 | 英字 | 太さ | 寄せ | 淡さ | 役 | 鍵 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Falling とは↗ | Falling↗ | reader/falling.html | 723 | 98 |  | 10 |  |  |  |  |  |  |
| 全体（システム） | The whole (system) |  | 792 | 624 |  | 10 |  |  | end | 0.85 |  |  |
| 創造とは（cs）↗ | Creation (cs)↗ | cs/ | 792 | 639 |  | 11 |  |  | end |  |  |  |
| 数と回転を見るページ↗ | Numbers and rotation↗ | reader/shelf-number.html | 792 | 653 |  | 10 |  |  | end |  |  |  |

### 凡例

| 日本語 | 英語 | 行き先 | x | y | xEn | 字 | 英字 | 太さ | 寄せ | 淡さ | 役 | 鍵 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 円・箱＝Being・状態・資源 | Circles and boxes = Being / state / resource |  | 54 | 678 |  | 12 |  |  |  |  |  |  |
| 矢印＝Doing・振る舞い・変化 | Arrows = Doing / behavior / change |  | 374 | 678 |  | 12 |  |  |  |  |  |  |
| ページ名↗ | Page name↗ |  | 26 | 700 |  | 12 |  |  |  |  | sample |  |
| ＝サイトのページ（押すと開く） | = a page on this site (click to open) |  | 100 | 700 |  | 12 |  |  |  |  |  |  |
