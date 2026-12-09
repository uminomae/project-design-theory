# pjdhiro の素朴体験の図（正本）

HOME の「pjdhiro の素朴体験」に置く図の正本です。骨格は、プロジェクトデザインのフローの図（`DESIGN-FLOW.md`）と同じにし、段のそばのラベルだけを、公開ページのカードにある pjdhiro の見方に替えています。プロジェクトデザイン論としてのリンクは `DESIGN-FLOW.md` の図に、素朴体験論としてのリンクはこの図に置きます（2026-12-09）。

## 書き方

- 書き方は `DESIGN-FLOW.md` の「書き方」と同じ。直したら `python3 -I pd/scripts/build-design-flow-json.py` で `pd/src/content/design-flow-naive.json` も作り直し、続けて `node pd/scripts/build-design-flow-static.mjs` で静的な写しを作り直す。
- 文字とリンクの表は、二つの列を足している。見出しは、小窓でカードの言葉の上に出す札（「見方」「体験」など。頭に「pjdhiro の」を付けて出す）。言葉は、行き先のカードの本文（公開ページのカードから写す。カードを直したら、ここも直す）。
- 置くのは、pjdhiro が公開すると決めた言葉（公開ページのカード）だけ。手元の対話は使わない。ラベルはカードの言葉を縮めたもので、本人の語を使い、作らない。
- 一つの段に限らない見方の入口（情報処理の「おそれから逆算する」）は、pjdhiro が決めた語をラベルにし、言葉の列は空ける（小窓は行き先の問い・今の答えの一文だけ。2026-12-10）。
- 骨格を `DESIGN-FLOW.md` と同じに保つ。ハンドラ・駆動源・環境は、長いラベルが入るように右へ 80 ずらしてある（viewBox の幅も 80 広い）。

## 図の設定

- viewBox：0 0 960 710
- minWidth：640
- 題（日本語）：pjdhiro の素朴体験
- 題（英語）：pjdhiro's naive experience
- 説明（日本語）：プロジェクトデザインのフローと同じ骨格の図に、pjdhiro の見方を置いたもの。自分の枠では、入力・処理・出力の段ごとに頭・心・身体の三つの円が重なり、自分の出力はハンドラ・ジョブ・作業（構想する・設計する・実行する）へ進み、そこから環境へ出る。上に駆動源（動機）がある。段のそばの緑のラベルは、公開ページのカードにある pjdhiro の言葉への入口で、押すとカードの言葉とページの概要を小窓で見せる。
- 説明（英語）：The same frame as the flow of project design, with pjdhiro's own views placed on it. Inside the self, head, heart, and body overlap at each stage of input, processing, and output; the self's output goes to the handler / job / work (envision, design, execute), and from there to the environment. Above sits the driving source (motive). The green labels by each stage lead to cards of pjdhiro's words on this site; clicking one shows the card and a summary of the page.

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
| rect | box | 680 | 363 | 100 | 170 | 8 |  |  |  |
| rect | box | 690 | 377 | 80 | 32 | 6 |  |  |  |
| rect | box | 690 | 431 | 80 | 32 | 6 |  |  |  |
| rect | box | 690 | 485 | 80 | 32 | 6 |  |  |  |
| rect | frame | 880 | 40 | 56 | 616 | 12 |  |  |  |
| rect | box | 662 | 62 | 136 | 64 | 8 |  |  |  |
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
| `M730 411 V428` |  |  |
| `M730 465 V482` |  |  |
| `M876 186 H332` | 2 | 環境からの入力（自分へ） |
| `M730 186 V359` | 2 | 環境からの入力（ハンドラへ） |
| `M770 128 V183` | 2 | 駆動源から入力へ |
| `M330 448 H676` | 2 | 自分の出力からハンドラへ |
| `M784 448 H876` | 2 | ハンドラから環境への出力 |
| `M330 673 H366` | 2 | 凡例 |

## 文字とリンク

### 上の端（素朴体験論と駆動源）

| 日本語 | 英語 | 行き先 | x | y | xEn | 字 | 英字 | 太さ | 寄せ | 淡さ | 役 | 見出し | 言葉 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Love駆動開発と呼びたいもの（素朴体験論）↗ | Love-Driven Dev (naive-experience theory)↗ | reader/love-driven-dev.html | 480 | 24 |  | 13 |  | 700 | middle |  |  |  |  |
| 駆動源 | Driving source |  | 730 | 82 |  | 13 |  | 700 | middle |  |  |  |  |
| 動機 | `Motive` |  | 730 | 99 |  | 11 |  |  | middle | 0.85 |  |  |  |
| 保身の嘘も、内発的動機↗ | Even self-protective lies are intrinsic motivation↗ | reader/intrinsic-motivation.html#誤解-1-成長に向かう良い動きだけが内発的動機 | 730 | 117 |  | 9 |  |  | middle |  |  | 見方 | 私が内発的動機の問題点は、理想イメージだけしか受け付けない誤解にあります。保身の嘘を楽しむ動きも内発的動機に入り、そのせいで失敗し、学び、成長することも、あり得るし、発達としてはあり得る。誤解の理由は、善悪判断が入ることだと思っています。 |

### 自分

| 日本語 | 英語 | 行き先 | x | y | xEn | 字 | 英字 | 太さ | 寄せ | 淡さ | 役 | 見出し | 言葉 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 自分 | Self |  | 26 | 60 |  | 14 |  | 700 |  |  |  |  |  |
| me は、I から見て乾いていた↗ | Seen from I, the me was dry↗ | reader/to-james.html#tj-composite | 64 | 60 |  | 11 |  |  |  |  |  | 見方 | 今のところ、me の側は、I から見て乾いていました。I 単独で暖かさを生んでいると思う論拠です。 |
| 頭・心・身体クラス（三つが重なって動く） | Head, heart, and body class (the three move overlapping) |  | 270 | 151 |  | 12 |  | 700 | middle | 0.7 |  |  |  |
| もう、健脚である必要がない↗ | No need for strong legs anymore↗ | reader/emerging-abilities.html#overview | 270 | 132 |  | 10 |  |  | middle |  |  | 見方 | 四元数の発見までは、一次元から積み上げる演繹力が必要でした。今、四元数が瞬時に計算される世の中で、四元数から演繹することは、能力の違いでなく状況の違いです。演繹力ではなく、前提を問う力の方が優先される。もう、健脚である必要がないように。 |
| 頭 | Head |  | 234 | 186 |  | 11 |  |  | middle | 0.75 |  |  |  |
| 心 | Heart |  | 306 | 186 |  | 11 |  |  | middle | 0.75 |  |  |  |
| 身体 | Body |  | 270 | 244 |  | 11 |  |  | middle | 0.75 |  |  |  |
| 頭 | Head |  | 234 | 306 |  | 11 |  |  | middle | 0.75 |  |  |  |
| 心 | Heart |  | 306 | 306 |  | 11 |  |  | middle | 0.75 |  |  |  |
| 身体 | Body |  | 270 | 364 |  | 11 |  |  | middle | 0.75 |  |  |  |
| 頭 | Head |  | 234 | 426 |  | 11 |  |  | middle | 0.75 |  |  |  |
| 心 | Heart |  | 306 | 426 |  | 11 |  |  | middle | 0.75 |  |  |  |
| 身体 | Body |  | 270 | 484 |  | 11 |  |  | middle | 0.75 |  |  |  |
| 入力 | Input |  | 200 | 212 |  | 13 |  | 600 | end | 0.7 |  |  |  |
| 処理 | Processing |  | 200 | 332 |  | 13 | 11 | 600 | end | 0.7 |  |  |  |
| 出力 | Output |  | 200 | 452 |  | 13 |  | 600 | end | 0.7 |  |  |  |
| ハズレも、後の意思決定に反映される↗ | Misses, too, shape later decisions↗ | reader/love-driven-dev.html#ldd-grow-age | 200 | 468 |  | 10 |  |  | end |  |  | 見方 | 深さ優先探索アルゴリズムのようなイメージです。ハズレを前提に全探索していくようなことがあると思います。完璧ではありません。しかし、後の意思決定に反映されます。言語でくくるなら「経験」や「失敗」と呼ばれたりします。開発に必要な資源という意味です。 |
| 認知 | Cognition |  | 420 | 179 |  | 11 |  |  | middle |  |  |  |  |
| 体と頭脳の信号 | Body–brain signals |  | 420 | 202 |  | 10 |  |  | middle | 0.85 |  |  |  |
| 瞑想は bzero()↗ | Meditation is bzero()↗ | reader/shikan.html#sk-pjdhiro | 340 | 228 |  | 10 |  |  |  |  |  | たとえ | 瞑想は C 言語の bzero() 関数、memset(0) のようなものです。変化があるかないかを識別しやすくする。雑念のようなものが立てる 1 をポーリングするような。止観はそんな感じです。 |
| 観る私と観られる私が同じになる↗ | The watching I and the watched I become one↗ | reader/metacognition.html#mc-self-object | 340 | 242 |  | 10 |  |  |  |  |  | 見方 | メタ認知とは、自分を分けていく作業でもあるはずです。止観して、自分の中を対象として指さすように観ていくと、最後に観察する私が残る。それすらも観ようとするところから、観る私と観られる私が同じになる。分けられなくなる。 |
| 生存とは別の、信頼の信号↗ | A trust signal, apart from survival↗ | reader/love-driven-dev.html#人は生存と信頼の信号で世界を切り取る | 340 | 256 |  | 10 |  |  |  |  |  | 見方 | 多分、人間には信頼の信号を処理するような系があって重視されてる。物質的な生存とは別の。自殺もできるくらい。 |
| 情報処理 | Information processing |  | 208 | 252 |  | 10 |  |  | end | 0.85 |  |  |  |
| おそれから逆算する↗ | Working back from fear↗ | reader/fear-stages-personality.html | 208 | 265 |  | 10 |  |  | end |  |  |  |  |
| 私を関数に、環境を引数に↗ | Me as the function, the environment as the argument↗ | reader/love-trajectory.html#lt-before | 208 | 278 |  | 10 |  |  | end |  |  | たとえ | 私自身を関数とし、環境や対象を引数として取り込むことで、内外の値を相互作用的に更新していくイメージです。 |
| 高い段階で生まれた言葉 ＞ 誤解の蔓延↗ | Words born at a high stage → spreading misreadings↗ | reader/production-apparatus.html#情報の生産で起きること | 208 | 291 |  | 9 |  |  | end |  |  | 見方 | 高い段階で生まれた言葉 ＞ 知りたい欲求と、唯一の正解として消化したい欲求を満たす解説サービス ＞ 顧客満足 ＞ 誤解の蔓延 ＞ 世界の進化にとって必要な停滞、ということではないかな。 |
| 群盲象を評す：どこをどうスライスしたか↗ | Blind men and an elephant: where each one sliced↗ | reader/mintzberg-schools.html#overview | 208 | 304 |  | 9 |  |  | end |  |  | 見方 | 群盲象を評す それはどこをどうスライスしてるかなんですよね。 |
| 分離したものを、非二元に包摂する↗ | Embrace what was split, non-dually↗ | reader/love-driven-dev.html#ldd-scenes | 208 | 317 |  | 10 |  |  | end |  |  | 見方 | ある概念を道具として利用するだけなら、理解のために“分解して明確にする”ことだけで足りるかもしれない。しかし、その概念が解決の道具としてふさわしいかは、分離したものを包摂するように抽象的、包摂的、非二元的に扱える方が多軸の視点で立体的に捉えることができる。 |
| 感情処理 | Emotional processing |  | 334 | 278 |  | 10 |  |  |  | 0.85 |  |  |  |
| 不安は、安心の逆でもない↗ | Anxiety is not the opposite of ease↗ | reader/anxiety.html#ほかの論は不安をどう定義してきたか | 334 | 291 |  | 10 |  |  |  |  |  | 見方 | 不安という感情はとても大事。安心の逆でもない。 |
| 脆弱性の数だけ、防衛の岩と渦↗ | As many rocks of defense and vortices as vulnerabilities↗ | reader/stages-defense.html#守りたい穴は五つに束ねられる | 334 | 304 |  | 10 |  |  |  |  |  | 見方 | 海面に、脆弱性の数だけ防衛の岩があって、その数だけ複雑な波と渦が現れる。いちばん大きな目立つ渦に、パーソナリティ障害の名前で呼びたいものが現れるだろうが、そのほかにもたくさんの渦があるだろう。パーソナリティ障害が併発するというのは、そういうことだと思います。 |
| 性格は、心理防衛の傾向とも↗ | Personality may be a tendency of defense↗ | reader/personality.html#overview | 334 | 317 |  | 10 |  |  |  |  |  | 見方 | 性格は、心理防衛の強弱・傾向とも言えます。人には、ある瞬間の心理パターン（感情処理ライブラリのメソッド・関数のような）があって、それを不断に用いている。同じような状況で同じパターンの処理がされているように見えるので性格と呼ばれる偏りになる。家や職場、年齢が上か下か、などで、性格の印象は異なるはずです。 |

### ハンドラと、入力・出力

| 日本語 | 英語 | 行き先 | x | y | xEn | 字 | 英字 | 太さ | 寄せ | 淡さ | 役 | 見出し | 言葉 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ハンドラ・ジョブ・作業 | Handler / job / work |  | 730 | 549 |  | 12 | 11 | 700 | middle |  |  |  |  |
| 現場に一冊だけ持っていくなら↗ | If I could take only one book to the site↗ | reader/stages-defense.html#overview | 730 | 565 |  | 10 |  |  | middle |  |  | 見方 | もしもプロジェクトの現場に一冊だけ本を持っていくとしたら、リソのエニアグラムのタイプごとに9段階の健全度での特徴的な現象が記載されている本を選びます。 |
| 構想する | Envision |  | 730 | 398 |  | 12 | 11 | 700 | middle |  |  |  |  |
| 設計する | Design |  | 730 | 452 |  | 12 | 11 | 700 | middle |  |  |  |  |
| 実行する | Execute |  | 730 | 506 |  | 12 | 11 | 700 | middle |  |  |  |  |
| 構想は、ただの心理防衛かもしれない↗ | Envisioning may be mere defense↗ | reader/love-driven-dev.html#ldd-housekeeper | 675 | 414 |  | 10 |  |  | end |  |  | 見方 | 構想は叡智のような素晴らしいものかもしれない、ただの心理防衛かもしれない、行動の先に生まれるかもしれない。 |
| 計画も、おそれで違う意味に↗ | Plans, too, mean different things by fear↗ | reader/no-road-ahead.html#nr-plan-words | 675 | 428 |  | 10 |  |  | end |  |  | 見方 | 計画という言葉も、おそれによって違う意味になりそうですね。発達段階によって違う。 |
| DFS に DFS が入れ子↗ | DFS nested in DFS↗ | reader/julia-potential.html#jp-rec-out | 675 | 506 |  | 10 |  |  | end |  |  | 見方 | DFS（深さ優先探索）の先で見つけたら、そこから、条件やパラメータを変えて、次の探索が違うツリーに対して始まるんじゃないかな。DFS に DFS が入れ子になっている、ということです。DFS を一回やって人生が終わり、ではないよね。 |
| 入力 | Input |  | 825 | 176 |  | 11 |  | 600 | middle |  |  |  |  |
| 自分にも、ハンドラにも | to the self and the handler |  | 670 | 178 |  | 10 |  |  | middle | 0.7 |  |  |  |
| リクエスト | Request |  | 736 | 215 |  | 11 |  |  |  |  |  |  |  |
| 思考や心理にも、脆弱性↗ | Thought and mind have vulnerabilities too↗ | reader/capacity-after-ai.html#ca-site | 736 | 229 |  | 10 |  |  |  |  |  | 見方 | 思考や心理にも脆弱性があります。不安を煽って買わせる消費や、期待を煽るバズワード。そうしたものに、他者の侵入を許してきた。人類に共通するものなのかもしれません。いずれにせよ、取り繕いはいずれバレてくる。IT だけの話ではなさそうです。「Love駆動開発」は、そうした脆弱性を見つけるウイルス検知プログラムのように役立てばと願って作っていました。まずは私自身をデバッグしつつ。 |
| 出力 | Output |  | 830 | 438 |  | 11 |  | 600 | middle |  |  |  |  |
| アウトプット | Outputs |  | 830 | 464 |  | 10 |  |  | middle |  |  |  |  |
| アウトカム | Outcomes |  | 830 | 478 |  | 10 |  |  | middle |  |  |  |  |
| 環境適応（経営学・PMBOK など） | Adaptation (management, PMBOK) |  | 730 | 580 |  | 9 |  |  | middle |  |  |  |  |
| 致命的に差がつくのは、発達段階と防衛機制↗ | The fatal gap: stages and defenses↗ | reader/nonaka-complement.html#nk-mind | 730 | 595 |  | 10 |  |  | middle |  |  | 見方 | 私が心理のところでたくさん細かく書いたのは、その誤解が大きく効くからだと思います。人生を生きるのに、量子論や相対性理論は浅い解説記事でも十分で、判断を間違わないし、経営学の知見はコンサルティングなどのサービスに溢れている。一方で、致命的に差がつくのは、発達段階と防衛機制で、受け止め方も解釈も真逆になる。むしろ、野中が説明しないので、私が探索せざるを得なかったのが、精神分析論と発達理論という感じです。 |

### 環境

| 日本語 | 英語 | 行き先 | x | y | xEn | 字 | 英字 | 太さ | 寄せ | 淡さ | 役 | 見出し | 言葉 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 環境 | Environment |  | 908 | 64 |  | 15 | 9 | 700 | middle |  |  |  |  |

### 環境の側の見方

| 日本語 | 英語 | 行き先 | x | y | xEn | 字 | 英字 | 太さ | 寄せ | 淡さ | 役 | 見出し | 言葉 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 創造とは、波間の渦のよう↗ | Creation is like a vortex between waves↗ | cs/reader/wave-vortex.html | 872 | 630 |  | 11 |  |  | end |  |  | 直観 | 「宇宙が海の渦のような現象でできている」「創造とは波間の渦のよう」 |

### 凡例

| 日本語 | 英語 | 行き先 | x | y | xEn | 字 | 英字 | 太さ | 寄せ | 淡さ | 役 | 見出し | 言葉 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 箱・円＝Being（状態） | Boxes and circles = Being (state) |  | 54 | 678 |  | 12 |  |  |  |  |  |  |  |
| 矢印＝Doing（入出力・処理） | Arrows = Doing (input/output, processing) |  | 374 | 678 |  | 12 |  |  |  |  |  |  |  |
| 見方↗ | View↗ |  | 26 | 700 |  | 12 |  |  |  |  | sample |  |  |
| ＝pjdhiro の言葉のカード（押すと開く） | = a card of pjdhiro's words (click to open) |  | 74 | 700 |  | 12 |  |  |  |  |  |  |  |
