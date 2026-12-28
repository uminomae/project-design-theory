---
file_id: EV-D08
domain: neuroscience
domain_id: D08
title: "神経科学：論ごとの照合の記録"
last_updated: 2026-12-24
status: reviewed
source_archive: "evidence/archive/pre-rerun-20260407/evidence/evidence-D08-neuroscience.md"
---

# 神経科学：論ごとの照合の記録

この記録の文責は Claude にあります。pjdhiro はここで扱う原典を読んでいません。本人の言葉が出てくる所は、Claude の要約への感想です。
この記録は AI（Claude Fable 5.1）が執筆し、AI（Claude Opus 5.6・Claude Opus 5.5）が直しています。

最終レビュー：ChatGPT（GPT-6.2 Astra）・2026-12-14（§1〜§8・§11）・版 [d7274779](https://github.com/uminomae/project-design-theory/blob/d7274779/cs/evidence/evidence-D08-neuroscience.md?plain=1)。そのあとに更新があります。

神経科学の論では、対立や衝突が過程の中に組み込まれている形が多いです。予測と入力のずれ、行動の出口を奪い合う経路どうしの競争、一つの受け手を引き込もうとする入力どうしの競い合い、がその例です。衝突の結末も一つではありません。ずれを減らすように内部の推定が組み替わる場合（Claude は統合と読む）、競争の片方が勝つ場合、二つの仮説を行き来し続ける場合（両眼視野闘争）、偽の推論が自分を養って固まる場合（統合失調症の妄想と幻覚。Fletcher & Frith の提案を Clark が紹介）、身体の調節の悪循環が別の状態に傾く場合（うつ。推測の段階の仮説）が、原典の中に並んで書かれています。

この分野には、2026-03-18 に LLM が生成した旧報告（「30 領域調査報告」の神経科学の日本語版・英語版・プレゼン版）がありました。原典と合わない所が見つかったので、2026-11-10 に公開をやめ、この記録に置き換えました。以下「報告」は、この旧報告を指します。報告は、このうち良い側だけを5段階に当てています。衝突は「波」に、選ぶ仕組みは「縁」に当て、病理や脅威は「健常な神経系を前提」「安全でなければ創造は始まらない」として過程の外に置いています。この記録は、報告が取り上げた 11 の論を、一次情報で確かめ直したものです。報告の一つ目（予測符号化・自由エネルギー原理）は二つの論（1 と 2）に分けたので、この記録の数え方では 12 の論です。

本文を読めた論は 9 で、すべて一面の表に並べています。一面の表と論ごとの節は、pjdhiro が創造の段階の典型例と判断した論と、Claude の判断で並べた論の二つに分けて置きます。pjdhiro が典型例と判断した論はまだありません。9 の論はどれも Claude の判断で並べた論に置いています。そのうち論 1（予測符号化）は、創造の段階の典型例でないと pjdhiro が判断しました（pjdhiro 2026-12-14）。

この記録に置くのは、読者が開ける URL で原典の本文を読める論だけです（pjdhiro 2026-12-04）。本文に当たれなかった三つの論（エナクティヴィズム・STDP・神経雪崩）は、2026-12-03 にこの記録から外しました（pjdhiro 2026-12-03）。

## 読み方

- この調査は、中心の問いと似た構造を書いている論を探すものです。似ていない論も多くあるはずですが、それがどれだけあるかは調べていません。ここに並ぶ論の数は、分野全体に対する割合ではありません。中心の問いに当たらない論は、該当しないものとして調査の対象から外しています（pjdhiro 2026-12-03）。
- 一次情報に挙げるのは、読者が開ける URL で本文を読めるものだけです。手元の写しだけのもの、有料・書籍・ログインの要る貸し出し・確認画面で開けないものは挙げません（pjdhiro 2026-12-03・12-04）。
- 照合の状態は四つで書く。本文照合済（原典の本文を読み、該当箇所を控えた）・要旨照合済（要旨まで）・二次資料のみ（精読ノートなど）・未照合。未照合には、読めなかった理由（書籍・有料・記憶 など）を括弧で添える。
- 論ごとの節の「旧報告から変わったこと」は、旧報告のどの記述が、原典と照らしてどう変わったかの控えです。判定は、一致・言い過ぎ・取り違え・帰属違い・付け足し・抜け・未判定で書きます。「抜け」は、原典にある衝突や至らない形を旧報告が落としていることです。日本語版・英語版・プレゼン版は旧報告の三つの版で、行の番号はその版の行です。「退避版」は 2026-04-07 までのこの分野の記録、「調べた跡」（phase5〜7）は旧報告を作る途中で LLM が出した下書き、「DR」は 2026-02 に LLM にさせた下調べを指します。どれも今は入口から外してあり、この記録の根拠にはしていません。
- 物理寄りの主張には、教科書（分野で確立した記述）・研究の一線（争いがある、または一つの研究が示した）・Claude の読み替え のどれかを添える。
- PMC の全文 XML で読んだものは、頁でなく節の名前を控えた。
- 5段階の定義は暫定なので、どの段に当てるかの判定は、この記録ではしていない。この記録では、対立・衝突・統合・新たな安定の読みだけを書く。

## 一面の表

照合の状態は調べ方の規約 §3 の四つで書きます。論の微細さは、その論が見ている単位の大きさです。ページ（ページの無い原典は節）は、論ごとの節に控えました。この表には、提唱者か同じ論の著者の本文を読めた論だけを置いています。この表で、原典の構造を対立・衝突・統合と呼ぶことと、括弧の中の並べ方の名（片方の勝利・固着など）は、Claude の読み替えです。自由エネルギー原理と予測処理（2）と内受容的推論（3）は、原典が結末の違う現象を分けて書いているので、現象ごとに行を分けています。表は 12 行で、論は 9 です。時間の幅は、原典で確かめられないので書いていません。

**pjdhiro が典型例と判断した論**

まだありません。

**Claude の判断で並べた論**

中心の問いに似た構造を書いていると Claude が判断して並べた論です。論 1（予測符号化）は、創造の段階の典型例でないと pjdhiro が判断しました。ほかの 8 の論は、まだ判断していません（pjdhiro 2026-12-14）。

| 論 | 対立 | 衝突 | 統合／新たな安定、または統合に至らずにどう終わったか | 論の微細さ | 照合の状態 |
|---|---|---|---|---|---|
| 1. 予測符号化（Rao & Ballard 1999） | 上位の領域が送る予測と、下位の領域の実際の活動 | 予測と入力のずれ（残差）が、順方向の結合で上位へ送られる | ずれを小さくするように推定と結合の重みが組み替わる。自然画像で学ぶと単純細胞に似た受容野が育ち、残差を運ぶ一部のニューロンに、同じ線分が受容野の外へ伸びると応答が下がる性質（エンドストッピング）が出る。至らない形は、読んだ頁に書かれていない | 視覚皮質の階層のモデル | 本文照合済（pp.79–80・83–86） |
| 2. 自由エネルギー原理（Friston 2010） | 生物と、無秩序に向かう傾向（驚きの長い平均、エントロピー） | 感覚入力が予測と食い違う | 二つの道で自由エネルギー（驚きの上限）を減らす。内部の推定を変えるか、行為で感覚入力を変えるか。生物は、価値のある少ない状態で多くの時を過ごす（p.133）。ずれが減らない形は、両眼視野闘争と妄想の行に分けて書いた（節 2） | 生物の行為者（動物や脳）。秩序の維持は多くの水準で見られる、と原典は書く（p.127） | 本文照合済（pp.127–130・132–133）。研究の一線 |
| 2. 両眼視野闘争（Clark 2013 が引く Hohwy ら 2008） | 左右の眼に入る別々の像を説明する二つの仮説 | どちらの仮説も入力の全部を説明できない | 統合に至らない。二つの半安定な状態を行き来し、勝った側のずれはそのつど減る。混じった像も短いあいだは現れるが安定しない。競争が起きる理由として「一つの場所には一つの物しかない」という事前の想定が挙がっている | 知覚 | 本文照合済（Clark pp.185・196） |
| 2. 妄想と幻覚（Clark 2013 §4.2） | 異常な誤差から生まれた信念と、その信念に形づくられた知覚 | 精度の重みづけが狂う | 悪い統合。偽の推論が自分に返って養い合い、妄想と幻覚が固まる（統合失調症の陽性症状についての提案として） | 一人 | 本文照合済（Clark p.197） |
| 3. 内受容的推論（Seth & Friston 2016） | 身体の状態についての予測と、身体から上がる信号 | 内受容の予測誤差 | 下りる予測が自律神経の反射を動かして身体を予測に合わせ、上がる信号が予測を直す。予測と信号は循環する因果で結ばれる、と著者は書く（内受容の予測と予測誤差には、支持も反証も直接の証拠はまだ無く、状況証拠は多い、と原典が書く）。至らない形（暴走から固着へ）は、うつと疲労の行に分けて書いた（節 3） | 身体と脳 | 本文照合済（PMC5062097、節「Interoceptive inference」） |
| 3. うつと疲労（Seth & Friston 2016・Barrett & Simmons 2015） | 事前の予測と、雑音の多くなった身体の信号 | 信号の重みが下がり、予測に頼るほど誤差が大きくなる | 推測の段階の仮説として、暴走から固着へ。正のフィードバックが回り、強まった誤差が内臓運動皮質の鈍さに勝つと（その点は個人差と領域間のつながりで変わる、と著者は推測する）、誤差を減らそうとして疲労と疾病行動が出て（著者の仮説）、その試みが極端になるとうつ・不安ほかの症候群に傾く。Seth & Friston は、身体を調節できないという信念から説明する別の版も並べる | 一人 | 本文照合済（PMC5062097 節「Depression and fatigue」、PMC4731102 節「Implications for illnesses」） |
| 4. 構成された情動（Barrett 2017） | 過去の経験から用意された、競合する複数のシミュレーション | 今の入力に最も似ているのはどれかを競う | 一つが選ばれて実行され、予測誤差で補われて知覚や情動の事例になる。勝ち負けと補い合いの両方がある | 一人 | 本文照合済（PMC5390700、節「An internal model is predictive, not reactive」「The theory of constructed emotion」） |
| 5. 前頭前野の統合理論（Miller & Cohen 2001） | 習慣で強い経路と、課題に合う弱い経路（ストループ課題の文字と色） | 行動の出口を奪い合う。勝つのは支えの強い経路 | 片方の勝利。課題が弱い側（色を答える）を求めるとき、前頭前野が目標を保ち続け、そのバイアスで弱い経路が勝つ。抑制は、競争に負けた側に起きる結果として書かれている | 一人、課題 | 本文照合済（pp.167・170–173・186・190–191） |
| 6. グローバル神経ワークスペース（Dehaene & Changeux 2011） | ワークスペースに入ろうとする複数の入力。外からの刺激と、自発の活動 | 上位の領域で、入力どうしが抑制を通じて競い合う。覚醒の信号が大きく自発の点火が次々に続くとき、外からの刺激の点火を妨げうる | 片方の勝利と共有。勝った表象が、刺激に関わる集団の反響として点火し、自分で続く反響の状態になる（さらに別の領域へ広く伝わることは、シミュレーションでは仮定）。図 7 の説明は、この集まりを一時的で準安定と書く（p.49）。至らない形として、ごく短い・弱い刺激の波は、反響を集められずに消える。刺激が強くても、別の刺激が同時に取り込まれていると、大域の相が乱されることがある。同じ刺激でも、自発の活動の揺らぎで、点火する試行と消える試行に分かれる | 一人。実験の総説とシミュレーション | 本文照合済（機関リポジトリの著者稿 pp.2・15・23–27・49）。研究の一線 |
| 7. 夢（Nir & Tononi 2010） | 外向きのネットワークと既定モードネットワーク。夢は下（感覚）から生まれるか上（願いや記憶）から生まれるか、の二説 | 二つの問いがある。外界から切り離される理由の候補として、二つのネットワークの拮抗が「可能性」として書かれている。夢の生まれ方では、二説が対立する | 夢の生まれ方の二説に対しては、原典は、二分そのものが誤りかもしれず、夢は多くの領域で同時に立ち上がる大域的なアトラクタかもしれない、と断る。しかし、手元のデータは夢の生まれ方に優先される向きがあるかもしれないことを示す、と続け、想像に近いかもしれないという証拠を並べる。至らない形は、読んだ節に書かれていない | 一人 | 本文照合済（PMC2814941、節「Why is the dreamer disconnected from the environment?」「Are dreams more like perception or imagination?」）。報告が引く Hobson ら 2000 は、旧報告の判定のために §4 を読んだ |
| 8. ポリヴェーガル理論（Porges 2009） | 系統的に新しい回路（社会的関与）と、古い回路（闘争・逃走、不動化） | 環境と内臓からの手がかりを、意識を要さずに安全・危険・命の危険に分ける（neuroception）。一部の人では、安全なのに危険と評価する食い違いも起きる | 片方の勝利。新しい回路をまず使い、安全を得られなければ古い回路を順に動員する（Jackson の解体の原理になぞらえた提案）。防御から社会的関与へ切り替えるには、安全と知覚されたとき、闘争・逃走・すくみを制御する、より原始的な辺縁系の構造を抑えることが要る、と書く | 一人と対人、系統発生 | 本文照合済（PMC3108032、節「The polyvagal theory: three phylogenetic response systems」「Consistency with Jacksonian dissolution」「Neuroception: contextual cueing of adaptive, maladaptive physiological states」。書籍の Porges 2011 は読めず、同じ著者の論文で代替）。研究の一線 |
| 11. 同期による通信（Fries 2015） | 一つの受け手に届こうとする複数の入力群 | 受け手の律動を引き込もうとする入力どうしの競い合い（短い興奮の窓と長い抑制の律動が、その仕組み） | 片方の勝利。ある入力群が受け手に興奮と続く抑制を起こし、受け手を引き込めた場合、ほかの入力は抑制で締め出される | 神経群 | 本文照合済（PMC4605134、節「The essence of CTC」「Gamma-band coherence renders communication selective」。原論文 Fries 2005 は読めず、同じ著者の総説で代替）。研究の一線 |

## 論ごとの節

**pjdhiro が典型例と判断した論**：まだありません。

**Claude の判断で並べた論**：次の 9 の節です。論 1（予測符号化）は、創造の段階の典型例でないと pjdhiro が判断しました。ほかの 8 の論は、まだ判断していません（pjdhiro 2026-12-14）。

### 1. 予測符号化（Rao & Ballard 1999）

**要旨**：視覚皮質の上位の領域が下位の活動を予測して逆方向に送り、下位は予測と実際の活動のずれ（残差）を順方向に送る、というモデル。自然画像で学ばせると単純細胞に似た受容野が育ち、残差を運ぶ一部のニューロンにエンドストッピングが出ました。

**一次情報**：Rao, R.P.N. & Ballard, D.H. (1999). Predictive coding in the visual cortex: a functional interpretation of some extra-classical receptive-field effects. *Nature Neuroscience* 2(1), 79–87. DOI: [10.1038/4580](https://doi.org/10.1038/4580)。台帳に行がある（「手元に保存した」）。共著者 Ballard の UT のページの PDF（https://www.cs.utexas.edu/~dana/nn.pdf 、9 頁。手元の PDF と同じもの）。書誌は Crossref・PDF の表紙・wiki で一致しました。

**読んだ頁**：p.79（要旨。"feedforward connections carry the residual errors between the predictions and the actual lower-level activities"）、p.80（"top-down information influences lower-level estimates, and bottom-up information influences higher-level estimates"）、pp.83–84（図 5。逆方向の結合を切ると、エンドストッピングを示した 28 のモデルニューロンのうち 23（82%）で消える）、p.85（予測符号化の考えはほかの領域にも当てはまるかもしれない、という結び）、p.86（方法。最適化の式には事前分布の項も入る、式 5）。

**照合の状態**：本文照合済。

**対立・衝突・統合の読み**：原典に書いてあるのは、予測とずれが同時に階層を行き来し、ずれを小さくするように推定と重みが変わること（p.80）。予測と入力を「対立」と呼ぶのは Claude の読み替えです。原典は対立の語を使わず、ずれを減らす計算として書いています。

**旧報告から変わったこと**：日本語版 94 行の「階層的なベイズ推論によって予測誤差を最小化する（Rao & Ballard 1999, Friston 2010）」は一致（Rao & Ballard は事後確率を最大にする推定として書く、p.80。最適化の式には事前分布の項も入る、p.86）。プレゼン版 47 行は Rao & Ballard を提唱者の欄に入れ、日本語版 72 行は入れていません（版の食い違い、低）。

### 2. 自由エネルギー原理（Friston 2010）と予測処理（Clark 2013）

**要旨**：生物は無秩序に向かう傾向に抗います。自由エネルギーは驚き（負の対数確率）の上限なので、自由エネルギーを減らせば驚きも減ります。減らす道は、内部の推定を変えることと、行為で感覚入力を変えることの二つ。精度は、下からの予測誤差と上からの予測の相対的な影響を決めます。Clark 2013 は、この枠組みを知覚・行為・注意の一つの説明として紹介し、両眼視野闘争・妄想・「暗い部屋の問題」を論じる総説です。

**一次情報**：

- Friston, K. (2010). The free-energy principle: a unified brain theory? *Nature Reviews Neuroscience* 11(2), 127–138. DOI: [10.1038/nrn2787](https://doi.org/10.1038/nrn2787)。著者の UCL のページの PDF（https://www.fil.ion.ucl.ac.uk/~karl/The%20free-energy%20principle%20A%20unified%20brain%20theory.pdf 、早期公開版（AOP）の 12 頁。頁は誌面の頁で控え、PDF の頁は p.1＝p.127 から順に対応する）。台帳に「Friston 2010」の行がある。
- Clark, A. (2013). Whatever next? Predictive brains, situated agents, and the future of cognitive science. *Behavioral and Brain Sciences* 36(3), 181–204. DOI: [10.1017/S0140525X12000477](https://doi.org/10.1017/S0140525X12000477)。台帳の「Clark 2013」の行の OA の URL（Cambridge Core の PDF、https://www.cambridge.org/core/services/aop-cambridge-core/content/view/33542C736E17E3D1D44E8D03BE5F4CD9/S0140525X12000477a.pdf 、73 頁。論評と応答を含む）。

**読んだ頁**：Friston p.127（"resist a natural tendency to disorder"）、p.128（自由エネルギーは驚きの上限）、p.129（"they can change sensory input by acting on the world or they can change their recognition density"）、p.130（ラプラス近似のもとでは、自由エネルギーは予測と感覚の差になる）、p.132（精度が予測誤差と予測の相対的な影響を決める）、p.133（"spend most of their time in a small number of valuable states"）。Clark p.185（両眼視野闘争。"No single hypothesis accounts for all the data, so the system alternates between the two semi-stable states"）、p.193（暗い部屋の問題）、p.196（「一つの場所には一つの物」という超事前分布）、p.197（"false inferences spiral and feed back upon themselves. Delusion and hallucination then become entrenched"）。

**照合の状態**：本文照合済。自由エネルギー原理は争いのある理論なので、研究の一線として扱います。

**対立・衝突・統合の読み**：

- 原典に書いてあること：自由エネルギーは、推定を変えるか、行為で入力を変えるかで減らされます（Friston p.129）。推定の分布をガウス分布と置く仮定（ラプラス近似）のもとでは、自由エネルギーは、予測と感覚の差になります（p.130）。ずれが減って落ち着く形にならない場合も書かれています。両眼視野闘争では二つの仮説を行き来し（Clark p.185）、予測誤差が誤って生じ、高く重み付けられると、偽の推論が固まる、という提案を Clark は紹介します（p.197）。
- Claude の読み替え：両眼視野闘争は、統合に至らずに片方の勝利が入れ替わり続ける形、つまり波として揺らいでいる形に読めます。妄想は、ずれを包んだつもりで固まった悪い統合に読めます。どちらも、同じ枠組みの中で書かれています。原典は妄想を、ふつうは実りのある形で働く同じ仕組みが、うまくいかないときの形として書いています（p.197）。

**旧報告から変わったこと**：

- 日本語版 100 行「この予測-誤差のサイクルは、シナプスレベルから生物体全体まで同型的に作動するとされ、フラクタル的な構造を持ちます」：未判定。Friston 2010 は階層の各段で同じ計算を置きますが、「フラクタル」の語は読んだ範囲にありません。退避版 66 行の scale の欄から来ています。言い過ぎの見込み（中）。
- 日本語版 98 行・プレゼン版 67 行・英語版 95 行「精度による重みづけが縁」：未判定（定義待ち）。精度は、原典ではどのずれを重く見るかを決める量（Friston p.132）。報告自身も「制御パラメータとしての性格が強い」と書いています。縁を接続や選択として読む形で、README が挙げる読み方のずれに当たります（中）。
- 英語版 49 行「ふだんは捨てられる誤差を問いとして拾う考えは、精度の低い予測誤差がふだん捨てられることに対応する」：付け足し。欠損駆動思考の旧い定義（「棄却される誤差」）を予測処理に結んでいます。報告に欠損駆動思考・抱持を持ち込まないという決め（README「規約で決めたこと」）と合いません（高）。
- 病理の扱い：日本語版 258 行（§7.5）は「本調査は健常な神経系を前提としています」と書き、精神疾患を次の課題に置きます。Clark 2013 §4.2 は妄想と幻覚を同じ枠組みの結末として書いています（p.197）。過程の外に置いている形で、中心の問いとずれます（中）。

### 3. 内受容的推論（Seth & Friston 2016、Barrett & Simmons 2015）

**要旨**：身体の状態は、深い生成モデルから下りる予測に従う自律神経の反射で整えられます。予測は身体を動かし、身体からの信号は予測を直します。うつと疲労は、雑音の多い信号と予測への頼りすぎが作る正のフィードバックとして説明されています（推測の段階の仮説と、原典自身が書いています）。

**一次情報**：

- Seth, A.K. & Friston, K.J. (2016). Active interoceptive inference and the emotional brain. *Phil. Trans. R. Soc. B* 371(1708), 20160007. DOI: [10.1098/rstb.2016.0007](https://doi.org/10.1098/rstb.2016.0007)。PMC5062097（Europe PMC の全文 XML。記事の頁は https://pmc.ncbi.nlm.nih.gov/articles/PMC5062097/ ）。
- Barrett, L.F. & Simmons, W.K. (2015). Interoceptive predictions in the brain. *Nature Reviews Neuroscience* 16(7), 419–429. DOI: [10.1038/nrn3950](https://doi.org/10.1038/nrn3950)。PMC4731102（NCBI の全文 XML、著者稿。記事の頁は https://pmc.ncbi.nlm.nih.gov/articles/PMC4731102/ ）。
- 台帳は Seth & Friston 2016・Barrett & Simmons 2015 を台帳の「Craig 2009」の行の代わりとして notes に書きます。台帳には、二つの論それぞれの行があります。

**読んだ節**：Seth & Friston の要旨、「Interoceptive inference」（"there is a circular causality, where neuronally encoded predictions about bodily states engage autonomic reflexes ... while interoceptive signals inform and update these predictions"）、「Depression and fatigue」（"this process could set up a positive feedback loop ... At some point, the ensuing dyshomoeostasis will tip over into fatigue and sickness behaviour"）。Barrett & Simmons の「Interoceptive sensation is largely prediction」「Implications for illnesses」（"This prediction error may then be ignored"、"the system tips into depression"）。

**照合の状態**：Seth & Friston 2016・Barrett & Simmons 2015 は本文照合済。

**対立・衝突・統合の読み**：原典では、予測と身体の信号は互いに直し合う循環で、片方だけが正しいとは書かれていません。うつの説明では、予測が誤差に勝ち続けることがかえって誤差を大きくし、ある点で別の状態に傾きます。Claude の読み替えでは、これは統合でなく、片方の勝利が暴走を経て固着に至る形です。傾く点が個人差で変わるという記述は、至るか至らないかの分かれ目の一つの例になります。

**旧報告から変わったこと**：

- 日本語版 104 行「前部島皮質がこれらの感覚の統合と意識化の中枢とされています（Craig 2009）」：未判定（Craig は未照合）。Seth & Friston は前部島皮質を、内受容の階層の上にある内臓運動の領域の一つとして書きます。「中枢」の言い方は読んだ範囲にありません（低）。
- 日本語版 104 行「自己感や身体所有感は…統合的な予測から生じる（Seth & Tsakiris 2018）」：未照合。
- 日本語版 108 行は島皮質での統合を縁に当て、プレゼン版 48 行は全段階、日本語版 73 行の表は場・波・渦に当てます。版の食い違い（中）。
- 英語版 67 行「この内受容の予測誤差が、予測と現実のずれを欠けとして受け取る主観的経験の身体的な基盤」：付け足し。欠損の定義に結んでいます（高。2 の 英語版 の項と同じ出どころ）。

### 4. 構成された情動（Barrett 2017）

**要旨**：脳は過去の経験を手がかりに、今の入力に何が最も似ているかに答える、競合する複数のシミュレーションを用意する、と Barrett は仮説として書きます。似ているかは、感覚の配列と、身体にとってのエネルギーの費用と見込まれる利益で測られ、どの候補にも行動の計画が伴います。その中から、身体の複数の系で生理の効率が保たれる見込みにもとづいて一つを選んで実行し、予測誤差が小さくなると予測が知覚や経験になります。情動の概念が使われたとき、その分類が情動の一つの事例になります。古典的な情動の理論は、刺激から反応への繰り返しとして説明するものも含めて、すべて疑わしくなる、と原典は書きます。

**一次情報**：Barrett, L.F. (2017). The theory of constructed emotion: an active inference account of interoception and categorization. *Social Cognitive and Affective Neuroscience* 12(1), 1–23. DOI: [10.1093/scan/nsw154](https://doi.org/10.1093/scan/nsw154)（Crossref では 2016 年のオンライン公開）。PMC5390700（全文 XML。記事の頁は https://pmc.ncbi.nlm.nih.gov/articles/PMC5390700/ ）。報告が挙げる書籍 Barrett (2017) *How Emotions Are Made* は台帳に行がある（「自動では取れない」、OA 版なし）。論文は書籍と同じ理論を述べるので、書籍の代わりに論として読みました。

**読んだ節**：「An internal model is predictive, not reactive」（"the brain prepares multiple competing simulations ... a brain uses pattern completion to decide among simulations and implement one of them"、"all classical theories of emotion are called into question"）、「The theory of constructed emotion」（"Once prediction error is minimized, a prediction becomes a perception or an experience"）。

**照合の状態**：論文は本文照合済。

**対立・衝突・統合の読み**：原典に書いてあるのは、競合するシミュレーションの中から一つが選ばれること、選ばれた予測が誤差で補われること。Claude の読み替えでは、ここには片方の勝利（選ばれる）と、予測と入力の補い合い（誤差で直される）の二つが重なっています。どちらを渦に当てるかは定義待ち。

**旧報告から変わったこと**：

- 日本語版 110 行の見出し「情動の構成理論（Barrett, Damasio, LeDoux）」、日本語版 112 行の Damasio（1994）・Frijda（1986）：帰属違い。Barrett は古典的な情動の理論を疑うと書いており（上の節）、ソマティック・マーカー仮説や Frijda の行動傾向の説を同じ「構成理論」に並べると、Barrett の問いを外すことになります（中）。Damasio と Frijda がどの立場かは未照合（記憶）。
- 日本語版 116 行「縁に対応する記述が薄い」：言い過ぎの反対の向き。原典には「競合するシミュレーション」がはっきり書かれています。衝突を縁とする言い換え（pjdhiro の「安定－変化－衝突－統合－新たな安定」）に照らすと、縁に当たりうる記述が見落とされています（中。判定は定義待ち）。

### 5. 前頭前野の統合理論（Miller & Cohen 2001）

**要旨**：認知制御は、目標とその手段を表す活動を前頭前野が保ち続けることから生まれる、と著者は提案します。その活動がバイアス信号を送り、脳の中の経路の競争を、課題に合う側へ傾けます。

**一次情報**：Miller, E.K. & Cohen, J.D. (2001). An integrative theory of prefrontal cortex function. *Annual Review of Neuroscience* 24, 167–202. DOI: [10.1146/annurev.neuro.24.1.167](https://doi.org/10.1146/annurev.neuro.24.1.167)。台帳の「Miller & Cohen 2001」の行の MIT の著者ページの PDF（https://ekmillerlab.mit.edu/wp-content/uploads/2025/06/Miller-Cohen-20011.pdf 、39 頁、表紙の書誌が一致）。

**読んだ頁**：p.167（要旨）、p.170（"the ability to select a weaker, task-relevant response"、"processing in the brain is competitive: Different pathways ... compete for expression in behavior, and the winners are those with the strongest sources of support"）、p.171（"the constellation of PFC biases—which resolves competition"）、p.172（"Repeated selection can strengthen the pathway ... and allow it to become independent of the PFC"）、p.173（"PFC representations must have a high capacity for multimodality and integration"）、p.186（"inhibition occurs because of local competition among conflicting representations"）、pp.190–191（"the allocation of control may depend on signals from the anterior cingulate cortex (ACC) that detect conflict in processing"、"conflict signals the need for the allocation of additional control"、"further work is needed to establish the causal relationship"）。

**照合の状態**：本文照合済。精読ノート（「Miller & Cohen 2001」）は pp.167–172 だけを読んでいます。ノートの引用のうち確かめたもの（p.170・p.171）は本文と一致しました。

**対立・衝突・統合の読み**：原典の芯は競争です。強い習慣の経路と弱いが課題に合う経路が出口を奪い合い、前頭前野のバイアスが勝ち負けを決めます（p.170–171）。弱い経路が勝つのは、課題が弱い側（色を答える）を求めるときです（p.170）。前頭前野の活動が引くと、習慣の反応に戻りやすい、と書かれています（p.172）。前頭葉に障害のある患者はこの課題が難しい、とも書かれています（p.170）。Claude の読み替えでは、これは統合でなく片方の勝利で、負けた側は抑えられます。繰り返すと選ばれた経路が強まり、やがて前頭前野の後押しが要らなくなりうる、という学習も書かれています（p.172）。原典は抑制を独立の仕組みでなく、競争の結果として書いています（p.186）。原典は、制御の割り当ては、処理の衝突を検出する前帯状皮質の信号によるのかもしれない、という研究を引き、競い合う単位が同時に活動する衝突は追加の制御の必要を知らせる、と書いています（pp.190–191）。その因果を確かめるにはさらに研究が要る、とも断っています（p.191）。原典の integration は、p.173 では、前頭前野の表象が脳のほかの領域の広い範囲の情報に届き、影響できなければならないことの言い換えとして出てきます。

**旧報告から変わったこと**：

- 日本語版 124 行「反応抑制は『反射的に処理せず保持する』機能であり、これは縁が持つ『まだ決まっていない状態を保持する』という構造的特徴と対応します」：取り違え。Miller & Cohen が保つのは「まだ決まっていない状態」でなく目標と規則で、その目的は競争に決着をつけることです（p.171・p.186）。「反射的に処理せず保持する」は抱持の旧い言い方で、調べた跡（phase5 の 70 行「縁（反応抑制=抱持）」、phase7 のパターン5）から本文に入りました（高）。
- 日本語版 120 行「反応抑制は rIFG・preSMA・STN のネットワークが担います（Aron et al. 2014）」を、表（日本語版 75 行）は Miller & Cohen の論として「縁・強い対応」にしている：帰属違い。反応抑制のネットワークは Aron らの論で、Miller & Cohen の論の芯ではありません（中）。Aron 2014 は未照合。
- 版の食い違い：日本語版 75 行は縁だけ、プレゼン版 50 行は波・縁・渦・束。

### 6. グローバル神経ワークスペース（Dehaene & Changeux 2011）

**要旨**：GNW のモデルによれば、入ってきた情報が、長い軸索を持つニューロンの網を通じて脳の多くの系に広く使えるようになったとき、意識に上ります（著者稿 p.2）。弱い刺激は点火に至らず消えます。同じ刺激でも、試行によって点火したりしなかったりします。

**一次情報**：Dehaene, S. & Changeux, J.-P. (2011). Experimental and theoretical approaches to conscious processing. *Neuron* 70(2), 200–227. DOI: [10.1016/j.neuron.2011.03.018](https://doi.org/10.1016/j.neuron.2011.03.018)。台帳に行がある。出版社の OA の URL（cell.com）は、自動の取得に確認画面が返り、取れませんでした。追記（2026-11-10）：意識とはの「予測と気づき」の記録が、HAL の著者稿（https://hal.science/hal-00717254v1/document 。表紙に誌名・巻・頁・DOI がある）で本文を読んでいたので、同じ著者稿で読みました。頁は著者稿の頁で、誌面の頁とは違います。

**読んだ頁**：著者稿の p.2（要旨。"the Global Neuronal Workspace (GNW) model according to which conscious access occurs when incoming information is made globally available to multiple brain systems"）、p.15（意識に上るかどうかは「all-or-none」で、上位の連合野での強い反響か、消えていく応答かに分かれる、という仮説と合う記録）、p.23（長い軸索の錐体細胞の一部がワークスペースをなす、という提案。"Our proposal is that"）、p.24（シミュレーションでは、上位の領域で入力どうしが抑制性の介在ニューロンを通じて競い合い、勝った表象が長距離の結合で広く伝わると仮定した）、p.24–25（刺激に関わる網の全体が、自分で続く反響の状態、「ignited」な状態に入る。ほかの領域への配信は "assumed (though not explicitly simulated)"、p.24）、p.26（ごく短い刺激や弱い刺激では、順方向の波が初めの段に見えるが、"it died out without triggering the late global activation, because it was not able to gather sufficient self-sustaining reverberant activation"）、p.26–27（自発の活動の揺らぎで、同じ刺激が試行によって点火したりしなかったりする。続いている自発の活動に対する、刺激の位相にもよる）、p.27（覚醒の信号が大きいと自発の点火が次々に続き、"can block ignition by incoming external stimuli"）、p.49（図 7 の説明。"self-supporting, reverberating, temporary, metastable, and distributed cell assembly"）。

**照合の状態**：本文照合済（機関リポジトリの著者稿）。2026-11-10 に、二次資料のみ（精読ノート）から上げました。

**対立・衝突・統合の読み**：原典は、上位の領域で入力どうしが抑制を通じて競い合うこと（p.24）、覚醒の信号が大きく自発の点火が次々に続くとき、外からの刺激の点火を妨げうること（p.27）、弱い刺激の波が、自分で続く反響を集められずに消えること（p.26）を書いています。Claude の読み替えでは、点火は一つの内容の勝利と全体での共有で、消える刺激は統合に至らない消散の形、分かれ目は反響が自分で続くかどうか、になります。p.24〜27 はシミュレーションの記述で、研究の一線です。精読ノートが挙げる統合失調症・麻酔・昏睡の所は、この記録では原典で確かめていません。

**旧報告から変わったこと**：

- 日本語版 76 行「閾値条件・部分的対応」と プレゼン版 51 行「横断的（閾値条件）・強い対応」：版の食い違い（高）。
- 日本語版 132 行「DMN が漂っている状態で活性化することから、場との対応が仮説として考えられます」：付け足し。DMN（Raichle et al. 2001）は Dehaene & Changeux の論の芯ではありません（低）。
- 日本語版 128 行の統合情報理論（Tononi 2008）：未照合。似た論文の Tononi 2004は台帳にありますが、報告は 2008 を引いています。

### 7. 夢（Nir & Tononi 2010）

**要旨（Nir & Tononi 2010）**：夢と覚醒の経験の似ている所と違う所を並べ、睡眠中の意識の水準を決めるもの、環境から切り離される理由、夢が知覚と想像のどちらに近いか、を論じる総説。夢は想像に近いかもしれない、という証拠を挙げます。

**一次情報**：

- Nir, Y. & Tononi, G. (2010). Dreaming and the brain: from phenomenology to neurophysiology. *Trends in Cognitive Sciences* 14(2), 88–100. DOI: [10.1016/j.tics.2009.12.001](https://doi.org/10.1016/j.tics.2009.12.001)。PMC2814941（NCBI の全文 XML、著者稿。記事の頁は https://pmc.ncbi.nlm.nih.gov/articles/PMC2814941/ ）。台帳の「Hobson ら 2000」の行の notes に代わりとして書かれています。
- Hobson, J.A., Pace-Schott, E.F. & Stickgold, R. (2000). Dreaming and the brain: toward a cognitive neuroscience of conscious states. *Behavioral and Brain Sciences* 23(6), 793–842. DOI: [10.1017/S0140525X00003976](https://doi.org/10.1017/S0140525X00003976)。Cambridge の特集号の PDF（https://static.cambridge.org/content/id/urn%3Acambridge.org%3Aid%3Aarticle%3AS0140525X00464022/resource/name/S0140525X00004027a.pdf 、329 頁。論評と応答を含む）。旧報告の判定のためだけに読みました。

**読んだ節**：「Phenomenology of dreams and their relation to brain activity」の記憶の項（Altered mnemonic processes）（"a dream is not like an episode of life being 'replayed'"）、「Why is the dreamer disconnected from the environment?」の節（"the putative antagonism between externally oriented cortical networks and internally oriented, default-mode networks"）、「Are dreams more like perception or imagination?」（Hobson の AIM モデルを、脳幹から生じる信号が視覚皮質を興奮させ、上位の領域が後でまとめる説として紹介。"it is possible that such a dichotomy is misguided, and dreams may be best conceptualized as global attractors"）。

**照合の状態**：題には Nir & Tononi（2010）だけを置いています。Nir & Tononi 2010 は本文照合済。報告が引く Hobson ら（2000）は、2026-12-14 に開ける写しを見つけ、旧報告の判定のために §4（pp.831–832）を本文照合しました。

**対立・衝突・統合の読み**：原典が書く対立は、外向きの網と内向きの網の拮抗（可能性として）と、夢の生まれ方をめぐる二説（Hobson の下からと Freud の上から）です。原典は二分を誤りかもしれないとし、多くの領域で同時に立ち上がる形を候補に挙げます。しかし、手元のデータは優先される向きがあるかもしれないことを示す、と続けます。予測と誤差の話は、読んだ範囲には出てきません。

**旧報告から変わったこと**：

- 日本語版 136 行「夢は、外的入力が遮断された状態での内部生成モデルの活動として理解されています（Hobson et al. 2000）」：一部一致・言い過ぎ。Hobson ら 2000 は、外からの感覚入力が遮られ、PGO 波など REM 睡眠の内からの出来事に置き換わって、感覚と情動の中枢を動かし、それが皮質に夢の組み立ての用意をさせる、と書きます（p.831。入力の源の軸は p.832）。外の入力が遮られた状態で内からの入力が働く、という所は一致します。「内部生成モデルの活動」の言い方は、読んだ §4 にありません。生成モデルとして夢を書くのは、後の Hobson & Friston の論文だと記憶しています（未照合）（中）。
- 日本語版 136 行「睡眠中の記憶再生は、記憶の固定と予測モデルの更新に寄与すると考えられています（Nir & Tononi 2010）」：帰属違い。Nir & Tononi の読んだ範囲に、記憶の固定や予測モデルの更新の主張はありません（「再生」ではないという文は、夢に出るエピソード記憶の話で、睡眠中の記憶の再活性化の話ではないので、根拠にしない）（高）。
- 日本語版 136 行「REM 睡眠中も予測的処理は作動し続け（Domhoff & Fox 2015）」：未照合。
- 版の食い違い：日本語版 77 行「場・波・部分的対応」、プレゼン版 52 行「場・波・渦・強い対応」。

### 8. ポリヴェーガル理論（Porges 2009）

**要旨**：自律神経系には、系統発生の順に並ぶ三つの反応の系があります。社会的なやりとり（有髄の迷走神経）、動員（闘争・逃走、交感神経）、不動化（無髄の迷走神経）。新しい回路は古い回路を抑えており、新しい回路をまず使い、安全を得られなければ古い回路を順に動員する、と提案します（Jackson の解体の原理になぞらえる）。危険の手がかりは、環境と内臓からの入力をもとに、意識を要さずに判断されます（neuroception）。

**一次情報**：

- Porges, S.W. (2009). The polyvagal theory: new insights into adaptive reactions of the autonomic nervous system. *Cleveland Clinic Journal of Medicine* 76(4 suppl 2), S86–S90. DOI: [10.3949/ccjm.76.s2.17](https://doi.org/10.3949/ccjm.76.s2.17)。PMC3108032（全文 XML、著者稿。記事の頁は https://pmc.ncbi.nlm.nih.gov/articles/PMC3108032/ ）。台帳に「Porges 2009」の行がある。

**読んだ節**：「The polyvagal theory: three phylogenetic response systems」（"Only mammals have a myelinated vagus"）、「Consistency with Jacksonian dissolution」（"higher (ie, phylogenetically newer) neural circuits inhibit lower ... 'when the higher are suddenly rendered functionless, the lower rise in activity'"、"the newest circuit is used first; if that circuit fails to provide safety, the older circuits are recruited sequentially"）、「Neuroception: contextual cueing of adaptive, maladaptive physiological states」（"if the environment is perceived as safe, inhibit the more primitive limbic structures that control fight, flight, or freeze behaviors"）、その下の「Environmental components of neuroception」（"appraises the environment as being dangerous even when it is safe"）、「Other contributors to neuroception」（"feedback from the viscera"）。

**照合の状態**：理論をまとめた Porges（2011）は書籍で読めなかったので、同じ著者の論文 Porges（2009）で代替しています。Porges 2009 は本文照合済。理論には、三つの系の進化の順（有髄の迷走神経は哺乳類だけ、という前提）を含めて争いがあり、研究の一線として扱います。

**対立・衝突・統合の読み**：原典に書いてあるのは、三つの系が階層をなし、状況の判断で上下が入れ替わることです。Claude の読み替えでは、これは統合でなく片方の勝利の形で、脅威のもとで古い回路が勝つことも、安全のもとで新しい回路が勝つことも、どちらも適応の反応として過程の中に書かれています。一部の人では、安全なのに危険と評価する食い違いが起き、闘争・逃走・すくみを支え、社会的関与を支えない生理状態になる、とも書かれています。動員の状態にあると、同じ働きかけに退避や攻撃で返すかもしれず、動員の回路を鎮めて社会的関与の系を戻すのはとても難しいかもしれない、とも書かれています。ほかに、内臓の状態の調節と顔・頭の筋の調節が結びついて、「統合された社会的関与のシステム」が哺乳類に現れた、という記述があります。節の見出しも「適応的・不適応的な生理状態」と並べています。

**旧報告から変わったこと**：

- 日本語版 146 行「安全でなければ探索が起きず、創造的プロセスが始まらない」、英語版 73 行・121 行「安全が無ければ何も保持できない」「安全なしには創造できない、という発見は教育・臨床・組織設計に直接の含意を持つ」：付け足し。Porges 2009 の読んだ範囲に、創造や探索の前提条件としての安全の主張はありません。脅威への反応を過程の外に置く書き方で、中心の問い（良いこと以外との衝突を包んで進むか）と向きが逆になります。英語版 は「発見」と書き、日本語版・プレゼン版 より強いです（高）。
- 日本語版 148 行「縁との対応は特に強く、社会的関与は『他者との境界で接し、影響し合う』構造そのものです」：言い過ぎ（中。判定は定義待ち）。
- 日本語版 144 行の三つの系の並べ方は、Porges 2009 と一致。
- 版の食い違い：日本語版 78 行「場・縁」、プレゼン版 53 行「場・波・縁・渦・束」。

### 11. 同期による通信（Fries 2015）

**要旨（Fries 2015）**：活動している神経群は律動的に同期しやすいです。ガンマの一周期では、興奮の窓は約 3 ms で、残りは抑制が占め、受け手の入力の利得は周期的に変わります。ある入力群が受け手に興奮と続く抑制を起こし、受け手を引き込めた場合、その入力が強く通り、ほかの入力は抑制で締め出されます。注意による選択はこの仕組みで実現される、という仮説。2005 年の初めの形は、双方向に結ばれた群どうしにゼロ位相の同期を置いていましたが、遠い領域でも遅れのある同期が見つかり、各方向が別々に引き込む形に改められました。

**一次情報**：

- Fries, P. (2015). Rhythms for cognition: communication through coherence. *Neuron* 88(1), 220–235. DOI: [10.1016/j.neuron.2015.09.034](https://doi.org/10.1016/j.neuron.2015.09.034)。PMC4605134（全文 XML、著者稿。記事の頁は https://pmc.ncbi.nlm.nih.gov/articles/PMC4605134/ ）。台帳の「Fries 2005」の行の notes に代わりとして書かれています。

**読んだ節**：「The essence of CTC」（"communication requires coherence"、"two neuronal groups in a lower visual area compete to communicate with one target group"）、「The new CTC」（"The ensuing inhibition essentially closes the door in front of other inputs"）、「Challenges for the original CTC hypothesis」（ゼロ位相の同期から向きのある同期への改め）、「Gamma-band coherence renders communication selective」（興奮と続く抑制を起こせた入力群が受け手を引き込む）、「Selective attention and stimulus salience modulate gamma-band synchronization frequency」（シータの一周期の残りまで選択を保ちうる、という推測）、「Theta-rhythmic gamma-band synchronization implements attentional sampling」。

**照合の状態**：この論の原論文は Fries（2005）ですが、無料で読める写しが見つからなかったので、同じ著者の後の総説 Fries（2015）で代替しています。Fries 2015 は本文照合済。Canolty ら 2006、Yamamoto ら 2014 は未照合。同期と通信の因果は研究の一線。

**対立・衝突・統合の読み**：原典に書いてあるのは、複数の入力群が一つの受け手を競い、位相の合った側が通り、ほかは抑制で締め出されることです。ガンマの周期は、興奮性の細胞が約 3 ms で局所の抑制性の細胞を起こし、その抑制が減ると次の周期が始まる、という繰り返しとして書かれています。Claude の読み替えでは、これは統合でなく片方の勝利です。勝った入力は数周期で受け手を引き込み、シータの一周期の残りまで選択を保ちうる、と著者は推測しています。勝ち負けは、シータの周期ごとに決まり直しうるものです。

**旧報告から変わったこと**：

- 日本語版 178 行・英語版 61 行「位相同期が縁、関係による選別」：未判定（定義待ち）。原典の芯は選別だが、その前にある競争（衝突）が報告に書かれていません（中）。
- 日本語版 180 行「異なる物理量でありながら、『関係が構造を生む』という同じパターンが現れる点が重要」、日本語版 200 行「縁の多重実装」：言い過ぎ。STDP（結合の長期の変化）と CTC（その時々の通りやすさ）は変わるものが違い、「構造」を配線の変化と読むなら「構造を生む」は CTC には当てはまりにくいです。Fries は、配線が変わらなくても同期が通信の形を変える、と提案します（中。Claude の読み替え）。
- 版の食い違い：日本語版 81 行「波・縁」、プレゼン版 56 行「場・波・縁・渦・束」。
