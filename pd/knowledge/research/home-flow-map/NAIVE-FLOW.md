# pjdhiro の素朴体験の図（正本）

HOME の「pjdhiro の素朴体験」に置く図の正本です。骨格は、プロジェクトデザインのフローの図（`DESIGN-FLOW.md`）と同じにし、段のそばのラベルだけを、公開ページのカードにある pjdhiro の見方に替えています。プロジェクトデザイン論としてのリンクは `DESIGN-FLOW.md` の図に、素朴体験論としてのリンクはこの図に置きます（2026-12-09）。

## 書き方

- 書き方は `DESIGN-FLOW.md` の「書き方」と同じ。直したら `python3 -I pd/scripts/build-design-flow-json.py` で `pd/src/content/design-flow-naive.json` も作り直し、続けて `node pd/scripts/build-design-flow-static.mjs` で静的な写しを作り直す。
- 文字とリンクの表は、二つの列を足している。見出しは、小窓でカードの言葉の上に出す札（「見方」「体験」など。頭に「pjdhiro の」を付けて出す）。言葉は、行き先のカードの本文（公開ページのカードから写す。カードを直したら、ここも直す）。
- 置くのは、pjdhiro が公開すると決めた言葉（公開ページのカード）だけ。手元の対話は使わない。ラベルはカードの言葉を縮めたもので、本人の語を使い、作らない。
- 一つの段に限らない見方の入口（情報処理の「おそれから逆算する」）は、pjdhiro が決めた語をラベルにし、言葉の列は空ける（小窓は行き先の問い・今の答えの一文だけ。2026-12-10）。
- 骨格（形・矢印・リンクでない文字・viewBox）は書かない。図の設定の「骨格」の md（`DESIGN-FLOW.md`）から取るので、二枚の図で違うのはリンクだけになる。ここに書くのはリンクの行だけ。骨格の文字のうち、リンクに付く前置き（「Love の場合＝」）は「骨格から外す文字」に書いて外す。長いラベルは、骨格を変えずに、字の大きさと置き場で収める（2026-12-10）。
- 素朴体験にかかる札（リンク）を前景に出し、骨格を下地として淡くする（2026-12-13）。図の設定の「下地の淡さ」が形と矢印の淡さ、「下地の文字の淡さ」がリンクでない文字の淡さの上限（0〜1）。札は、サイトの色の `--gold` の太字で、地の色の縁取りを付けて上に描く（`pd/src/ui/design-flow.js` の focus）。プロジェクトデザインのフローの図（`DESIGN-FLOW.md`）には書かず、今までの描き方のまま。

## 図の設定

- 骨格：DESIGN-FLOW.md
- 骨格から外す文字：Love の場合＝
- 下地の淡さ：0.4
- 下地の文字の淡さ：0.6
- 題（日本語）：pjdhiro の素朴体験
- 題（英語）：pjdhiro's naive experience
- 説明（日本語）：プロジェクトデザインのフローと同じ骨格の図に、pjdhiro の見方を置いたもの。自分の枠では、入力・処理・出力の段ごとに頭・心・身体の三つの円が重なり、自分の出力は作業（現状を分析する・構想する・設計する・実行する）へ進み、そこから環境へ出る。上に駆動源がある。段のそばの金色のラベルは、公開ページのカードにある pjdhiro の言葉への入口で、押すとカードの言葉とページの概要を小窓で見せる。
- 説明（英語）：The same frame as the flow of project design, with pjdhiro's own views placed on it. Inside the self, head, heart, and body overlap at each stage of input, processing, and output; the self's output goes to the work (analyze, envision, design, execute), and from there to the environment. Above sits the driving source. The gold labels by each stage lead to cards of pjdhiro's words on this site; clicking one shows the card and a summary of the page.

## 文字とリンク

### 上の端（素朴体験論と駆動源）

| 日本語 | 英語 | 行き先 | x | y | xEn | 字 | 英字 | 太さ | 寄せ | 淡さ | 役 | 見出し | 言葉 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Love駆動開発と呼びたいもの（素朴体験論）↗ | Love-Driven Dev (naive-experience theory)↗ | reader/love-driven-dev.html | 440 | 24 |  | 13 |  | 700 | middle |  |  |  |  |
| 人生という<br>プロジェクトの駆動源は？↗ | What drives<br>the project called life?↗ | reader/life-drivers.html#overview | 650 | 42 |  | 10 |  |  | middle |  |  | 問い | 人生というプロジェクトの駆動源は？ |
| 場が渦を巻くように<br>生まれてくる↗ | Born as the field swirls<br>into a vortex↗ | reader/falling.html#なぜfalling-という語が切り出されたのか | 650 | 112 |  | 9 |  |  | middle |  |  | 体験 | …私が作ろうとしているようで、場が渦を巻くように生まれてくる。私なのか環境なのかがわからないほど駆動源を複数感じる。因果なのか。相関なのか。 |
| そもそも、<br>私たちは成長を<br>意図的に<br>できてきたの<br>でしょうか？↗ | Have we ever<br>grown on<br>purpose?↗ | reader/ldd-development.html#ldd-grow-age | 723 | 50 |  | 9 | 8 |  |  |  |  | 見方 | そもそも、私たちは成長を意図的にできてきたのでしょうか？生まれた時からずっと。成人しても、子育てに学び、顧客のクレームに学び、ずっと、意図せず成長し、そして望まないのに老化していく。 |
| 私が気づいて<br>いない私と<br>私の周りの環境<br>によって開発<br>されていく…↗ | Developed by<br>a me I don't<br>notice, and my<br>surroundings…↗ | reader/ldd-development.html#love駆動開発では開発されていく側にも立つ | 723 | 112 |  | 9 | 8 |  |  |  |  | 見方 | 私が気づいていない私と私の周りの環境によって開発されていく　という現象なんです。主体は私ですが。 |

### 自分

| 日本語 | 英語 | 行き先 | x | y | xEn | 字 | 英字 | 太さ | 寄せ | 淡さ | 役 | 見出し | 言葉 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| メタ認知は自己の対象化であり…↗ | Metacognition is objectifying the self…↗ | reader/developmental-stages.html#ds-growth | 306 | 60 | 258 | 11 | 10 |  |  |  |  | 見方 | 例えば　メタ認知は自己の対象化であり他者視点取得はとある自我の発達段階にとって成長を意味するが、その段階に到達している人は停滞を意味する。などの既存理論の効く範囲を特定していけますね。 |
| 感覚と心理と思考はセットで…↗ | Sensation, psyche, and thought come as a set…↗ | reader/inseparable-abilities.html#overview | 270 | 132 |  | 10 |  |  | middle |  |  | 見方 | 感覚と心理と思考はセットで☯️（陰陽）だと思うから、分けづらい。 |
| 期待は裏切られてからキックオフ↗ | Kickoff comes after<br>expectations are betrayed↗ | reader/trust.html#ldd-expect | 200 | 176 |  | 10 |  |  | end |  |  | 見方 | 新田信也は、「期待は悪か」という問いを立てて、答えています。私も経験から同意していて、期待は裏切られてからがキックオフだと思う。そのあとに人は、絶望したり、他責したり、受容したりします。 |
| 感情は食事と排泄のよう↗ | Emotions: like eating and excreting↗ | reader/emotional-processing-mine.html#epm-metaphor | 334 | 278 |  | 10 | 9 |  |  |  |  | たとえ | この流れは、生命活動における食事と排泄のように、感情を取り込み、内的に処理し、不必要なものを排出して新たなエネルギーに変える循環として例えることができます。また、計算機に例えることもできます。私自身を関数とし、環境や対象を引数として取り込むことで、内外の値を相互作用的に更新していくイメージです。 |
| …ずっとデバッグしてる。自分を。↗ | …I keep debugging. Myself.↗ | reader/love-driven-dev.html#ldd-debug | 270 | 530 |  | 10 |  |  | middle |  |  | 見方 | 野心的で創造的なことをするために、ずっとデバッグしてる。自分を。リファクタリングのような、「“私”というアプリ」の挙動一致を目指すコードのような。テスト駆動開発とも。それは、セキュリティを高めてるとも言える。侵入してこないように。ハックされないよう。リアルが。 |
| 「考えて決める」だけの行動の軸と<br>直交するように、存在の虚軸があるかもしれない。↗ | Orthogonal to the axis of only “thinking and deciding,”<br>there may be an imaginary axis of being.↗ | reader/gravity-love.html#gl-hypothesis | 270 | 550 |  | 10 |  |  | middle |  |  | 見方 | 「考えて決める」だけの行動の軸と直交するように、存在の虚軸があるかもしれない。コサイン 90 度のような、ゼロの点。 |
| me は、I から見て乾いていた↗ | Seen from I, the me was dry↗ | reader/to-james.html#tj-composite | 64 | 60 |  | 11 |  |  |  |  |  | 見方 | 今のところ、me の側は、I から見て乾いていました。I 単独で暖かさを生んでいると思う論拠です。 |
| 多軸の価値を z 方向に押す↗ | Pushing many-axis values along z↗ | reader/ldd-input.html#ldd-scenes | 200 | 481 |  | 10 |  |  | end |  |  | 見方 | 私の個性として、営利と非営利の両方を睨んでる。ファイナンスと会計は基礎として持っています。また、レーダーチャートのような多軸の価値をz方向に押すようにプロジェクトの意思決定をする。価値に対する価値観が少し多軸かもしれません。 |
| 起業家自身を回転させる↗ | Rotating the entrepreneur themself↗ | reader/julia-potential.html#jp-square | 200 | 494 |  | 10 |  |  | end |  |  | 見方 | 起業家自身を回転させる、とは、周囲から見ると、「人に会って決める」を繰り返す、のようなシンプルな繰り返しに見える。でもそれは、認知できるものとしてそうで、実際は認知し得ないものも含まれるし、その存在は言語化できずに、認知されるものだけが切り取られる。 |
| 瞑想は bzero()↗ | Meditation is bzero()↗ | reader/shikan.html#sk-pjdhiro | 340 | 228 |  | 10 |  |  |  |  |  | たとえ | 瞑想は C 言語の bzero() 関数、memset(0) のようなものです。変化があるかないかを識別しやすくする。雑念のようなものが立てる 1 をポーリングするような。止観はそんな感じです。 |
| 観る私と観られる私が同じになる↗ | Watcher and watched become one↗ | reader/metacognition.html#mc-self-object | 340 | 242 |  | 10 |  |  |  |  |  | 見方 | メタ認知とは、自分を分けていく作業でもあるはずです。止観して、自分の中を対象として指さすように観ていくと、最後に観察する私が残る。それすらも観ようとするところから、観る私と観られる私が同じになる。分けられなくなる。 |
| 生存とは別の、信頼の信号↗ | A trust signal, apart from survival↗ | reader/survival-trust-signals.html#ldd-signals | 340 | 256 |  | 10 |  |  |  |  |  | 見方 | 多分、人間には信頼の信号を処理するような系があって重視されてる。物質的な生存とは別の。自殺もできるくらい。 |
| おそれから逆算する↗ | Working back from fear↗ | reader/fear-stages-personality.html | 208 | 291 |  | 10 |  |  | end |  |  |  |  |
| 群盲象を評す：どこをどうスライスしたか↗ | Blind men and an elephant↗ | reader/mintzberg-schools.html#overview | 208 | 304 |  | 9 |  |  | end |  |  | 見方 | 群盲象を評す それはどこをどうスライスしてるかなんですよね。 |
| 分離したものを、非二元に包摂する↗ | Embrace what was split, non-dually↗ | reader/ldd-input.html#ldd-scenes | 208 | 317 |  | 10 |  |  | end |  |  | 見方 | ある概念を道具として利用するだけなら、理解のために“分解して明確にする”ことだけで足りるかもしれない。しかし、その概念が解決の道具としてふさわしいかは、分離したものを包摂するように抽象的、包摂的、非二元的に扱える方が多軸の視点で立体的に捉えることができる。 |
| 不安は、安心の逆でもない↗ | Anxiety is not the opposite of ease↗ | reader/anxiety.html#ほかの論は不安をどう定義してきたか | 334 | 291 |  | 10 |  |  |  |  |  | 見方 | 不安という感情はとても大事。安心の逆でもない。 |
| 脆弱性の数だけ、防衛の岩と渦↗ | Rocks and vortices of defense↗ | reader/stages-defense.html#一歩目はパーソナリティ障害の分類で入る | 334 | 304 |  | 10 |  |  |  |  |  | 見方 | 海面に、脆弱性の数だけ防衛の岩があって、その数だけ複雑な波と渦が現れる。いちばん大きな目立つ渦に、パーソナリティ障害の名前で呼びたいものが現れるだろうが、そのほかにもたくさんの渦があるだろう。パーソナリティ障害が併発するというのは、そういうことだと思います。 |
| 性格は、心理防衛の傾向とも↗ | Personality as defense tendency↗ | reader/personality.html#overview | 334 | 317 |  | 10 |  |  |  |  |  | 見方 | 性格は、心理防衛の強弱・傾向とも言えます。人には、ある瞬間の心理パターン（感情処理ライブラリのメソッド・関数のような）があって、それを不断に用いている。同じような状況で同じパターンの処理がされているように見えるので性格と呼ばれる偏りになる。家や職場、年齢が上か下か、などで、性格の印象は異なるはずです。 |
| 安心は不安と共にあることだと思う↗ | I think ease coexists with anxiety↗ | reader/nondual.html#nd-morita | 334 | 330 |  | 10 |  |  |  |  |  | 見方 | 安心は不安と共にあることだと思う。 |

### 作業と、入力・出力

| 日本語 | 英語 | 行き先 | x | y | xEn | 字 | 英字 | 太さ | 寄せ | 淡さ | 役 | 見出し | 言葉 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| バックミラーだけ見ながら車を運転するなら、恐怖…↗ | Driving with only the rear-view mirror: fear…↗ | reader/no-road-ahead.html#nr-plan | 650 | 610 |  | 10 |  |  | middle |  |  | 見方 | バックミラーだけ見ながら車を運転するなら、恐怖ですからね。計画の必要性をマクルーハンで解くと、そういうことかなと。怖いからなんとかしたい、という支配欲や防衛。 |
| 現場に一冊だけ持っていくなら↗ | If I could take only one book to the site↗ | reader/stages-defense.html#overview | 650 | 565 |  | 10 |  |  | middle |  |  | 見方 | もしもプロジェクトの現場に一冊だけ本を持っていくとしたら、リソのエニアグラムのタイプごとに9段階の健全度での特徴的な現象が記載されている本を選びます。 |
| 心の<br>現状分析↗ | Analyzing the<br>mind's<br>current state↗ | reader/psyche-asis.html | 590 | 336 |  | 9 | 8 |  | end |  |  |  |  |
| 構想は、<br>叡智かも、<br>心理防衛かも↗ | Envisioning:<br>wisdom, or<br>defense↗ | reader/business-words.html#ldd-housekeeper | 590 | 408 |  | 9 |  |  | end |  |  | 見方 | 構想は叡智のような素晴らしいものかもしれない、ただの心理防衛かもしれない、行動の先に生まれるかもしれない。 |
| DFS が、条件を<br>変えて連続する↗ | DFS after DFS,<br>new conditions↗ | reader/julia-potential.html#jp-rec-out | 590 | 496 |  | 9 | 8 |  | end |  |  | 見方 | DFS（深さ優先探索）の先で見つけたら、そこから、条件やパラメータを変えて、次の探索が違うツリーに対して始まるんじゃないかな。DFS に DFS が入れ子になっている、ということです。DFS を一回やって人生が終わり、ではないよね。 |
| 思考や心理にも、脆弱性↗ | Minds are vulnerable too↗ | reader/capacity-after-ai.html#ca-site | 656 | 229 |  | 10 |  |  |  |  |  | 見方 | 思考や心理にも脆弱性があります。不安を煽って買わせる消費や、期待を煽るバズワード。そうしたものに、他者の侵入を許してきた。人類に共通するものなのかもしれません。いずれにせよ、取り繕いはいずれバレてくる。IT だけの話ではなさそうです。「Love駆動開発」は、そうした脆弱性を見つけるウイルス検知プログラムのように役立てばと願って作っていました。まずは私自身をデバッグしつつ。 |
| 致命的に差がつくのは、自我の発達段階と防衛機制↗ | The fatal gap: stages and defenses↗ | reader/nonaka-complement.html#nk-mind | 650 | 595 |  | 10 |  |  | middle |  |  | 見方 | 私が心理のところでたくさん細かく書いたのは、その誤解が大きく効くからだと思います。人生を生きるのに、量子論や相対性理論は浅い解説記事でも十分で、判断を間違わないし、経営学の知見はコンサルティングなどのサービスに溢れている。一方で、致命的に差がつくのは、自我の発達段階と防衛機制で、受け止め方も解釈も真逆になる。むしろ、野中が説明しないので、私が探索せざるを得なかったのが、精神分析論と発達理論という感じです。 |

### 環境の側の見方

| 日本語 | 英語 | 行き先 | x | y | xEn | 字 | 英字 | 太さ | 寄せ | 淡さ | 役 | 見出し | 言葉 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 創造とは、波間の渦のよう↗ | Creation is like a vortex between waves↗ | cs/reader/wave-vortex.html | 792 | 639 |  | 11 |  |  | end |  |  | 直観 | 「宇宙が海の渦のような現象でできている」「創造とは波間の渦のよう」 |
| 禅は、単位円のようなものを表す↗ | Zen expresses something like the unit circle↗ | reader/euler-unfolded.html#eo-zen | 792 | 653 |  | 10 |  |  | end |  |  | 見方 | 禅は単位円のようなものを表してると、勝手に思ってた。 |
