# B. 瞑想・止観・仏教の心の分析を、計算・プログラム・模型の言葉で書いた先の試み（Issue #265 の調べの一部）

調べた日：2026-12-18。原典の PDF は本体の `.cache/raw/W265_*.pdf`（git の外）。台帳 `.cache/raw/find-ledger.md` に経路を残した。
鍵の文の頁は、それぞれの「確かめ先」に書いた版の頁（誌面の頁と違うときは断る）。

既に repo にある記録との重なり：`as/evidence/evidence-A02-prediction-and-awareness.md` 14 節（Lutz ら 2008・Laukkonen & Slagter 2021）、`evidence-A03-self-and-boundary.md` 3 節（Metzinger 2020 MPE・Gamma & Metzinger 2021）・7・8 節（Lutz 2008・Dahl ら 2015）。下の 2・3・6 は Lutz 2008 の FA の四つの段を前提にしており、7 は Metzinger の MPE の上に立つ。Laukkonen & Slagter 2021 は 10 の表で「シミュレーションなし」と分類されている。

大きく二つの流れがある：
- (A) アビダルマの分類そのものを、知識ベース・規則・確率過程・オントロジーで書く流れ（1・2・3・4・14）。
- (B) 予測符号化・能動的推論（自由エネルギー原理）の精度（precision）の語で、瞑想の段やはたらきを書く流れ（5〜13・15）。

---

### 1. Ranatunga 1996「On Computing Mental States」
- 書誌：Ranatunga, L. P. (1996). On Computing Mental States. *Malaysian Journal of Computer Science* 9(2), 43–53. 本文の頭の頁で確かめた。依頼にあった「Karunananda ら 1996」は誤り：OpenAlex・Semantic Scholar・本文とも著者は Ranatunga ひとり（ブルネイ・ダルサラーム大学）。Karunananda は本文の文献 [1]（Karunananda, A. S. "Computer modelling of thought processes", *Int. J. Computer Applications in Technology* 6(2/3), 1993）として引かれている。Crossref に DOI は無い。
- 確かめ先：https://mjcs.um.edu.my/index.php/MJCS/article/download/2998/1146/8460（雑誌のサイト・マラヤ大学。出版社の版）。pp.43–53 を全部読んだ。
- 照合の状態：本文照合済
- 何を書いているか：上座部のアビダンマの分類を Turbo Prolog の知識ベースにした。欲界の心（citta）のうち、凡夫が経験する 45 種を 7 つ組の事実 `toc(...)` で書き（善・不善・異熟・唯作、根の有無、受、邪見との相応など）、52 の心所を「常の心所」41 と「不定の心所」11 に分けて、心と心所の相応を規則で書く（`universal/2`・`particulars/2`・`immoral/2`・`beautiful/2`・`prob_i/2` など）。推論の機関で、ある心に共に生じる心所の集合を計算し（46 の集合）、ある心所（例：hatred）から共に生じうる集合を逆に引く（`coexist(X,L)`）。さらに心路（vīthi）の速行（javana）が善になるか不善になるかを二状態のマルコフ連鎖で書き、四度目の速行での確率と極限の確率を比べる。
- 鍵の文：
  - 「An expert system has been created based on the Theravada Buddhist theory of the mind to compute coexisting mental states of ordinary human beings.」（p.43 要旨）— 上座部の心の理論にもとづき、凡夫の共に生じる心の状態を計算するエキスパートシステムを作った。
  - 「Let us assume that the probability of next impulsion depends only on the current impulsion. Under this assumption, the above phases of impulsion represent two state Markov chain」（p.51）— 次の速行の確率は今の速行だけによると仮定すれば、速行の相は二状態のマルコフ連鎖になる。
  - 「it is reasonable to set PIBM = 20/42」（p.52）— 速行に伴いうる 42 の集合を等しく起こりうるとみなし、善の根を含む 20 から初めの確率を 20/42 と置く。
- 式・プログラムの形：一層の知識ベース（事実と規則）＋推論規則（`findall` で集める）。確率模型は状態 {0=善, 1=不善} の二状態マルコフ連鎖、遷移行列 T、P0(n) = P0(n−1)(1 − P01 − P10) + P10 の漸化式とその解（pp.51–52）。遷移確率は P01 < 0.5・P10 < 0.5 という条件だけで、値は表で試す（Table 1）。
- どこまで言っているか：模型は「一般の人間」（凡夫）にだけあてはまると断る（p.50 7.0 節）。欲界の心だけを扱い、凡夫が経験しない 9 種の唯作の心と、色界・無色界・出世間の心は外す（p.44）。確率は等確率の仮定と手で置いた遷移確率によるもので、データで確かめていない。神経回路網に移すことは今後の仕事と書く（p.52）。
- 見る者の置き場所：置いていない。mindfulness（念）は「beautiful」の心所の一つとして、善の心に共に生じる要素のリストに入るだけ（p.46）。心を選ぶ「決定（determining）」の段に「Freewill plays its part here」と書くが（p.50）、模型の中では善・不善の確率の値になっている。
- 読み：アビダンマの「心は一刹那に一つ、心所はその心に相応する」という形を、そのまま事実と規則に写したもの。分類の表を計算できる形にしたのであって、瞑想の手順を書いたものではない。

### 2. Karunananda 2002「Using an Eastern Philosophy for Providing a Theoretical Basis for Some Heuristics Used in Artificial Neural Networks」
- 書誌：Karunananda, A. S. (2002). *Malaysian Journal of Computer Science* 15(2), pp.28–33（本文の頭で確かめた。雑誌のサイトの citation_date は 2002/06/01、本文の頭は December 2002。号の月の食い違いは未解決）。
- 確かめ先：https://mjcs.um.edu.my/index.php/MJCS/article/download/6051/3762（雑誌のサイト・出版社の版）。要旨と 1〜3 節を読んだ。
- 照合の状態：本文照合済（読んだのは要旨と心路の節）
- 何を書いているか：仏教の心路（thought process）の考え、とくに有分心（bhavanga）から始まり有分心に終わる思いの流れを根拠に、人工ニューラルネットの経験則（入力層のニューロン数を入力の成分数にそろえる、初期の重みを小さくとる）に理論の裏づけを与えるという。
- 鍵の文：「It should be noted even without an input, thought process can continue in terms of a particular thought which is called "bhavanga"」（p.30 付近の 2 節）— 入力が無くても、有分心という特別な思いで心の流れは続く。
- どこまで言っているか：経験則を「支持する」と言う。実験やシミュレーションの検証は読んだ範囲に無い。
- 見る者の置き場所：置いていない（心路は思いの列で、それを見る者は出てこない）。
- 読み：心の分析を「計算の模型」にするのでなく、既にある計算の技法（ANN）の説明に仏教の心路を借りる向き。1・3 と同じ著者群の流れ。

### 3. Karunananda, Goldin, Rzevski, Fernando, Fernando 2015「On computing the behavior of the mind from an eastern philosophical perspective」
- 書誌：*International Journal of Design & Nature and Ecodynamics* 10(3), 224–232. DOI 10.2495/DNE-V10-N3-224-232（Crossref と本文の頭で確かめた）。依頼の「WIT Press の会議録」は誤り：WIT Press が出す雑誌（IJDNE）の論文。
- 確かめ先：https://www.witpress.com/Secure/ejournals/papers/DNE100304f.pdf（出版社 WIT Press の PDF。出版社の版）。全頁を読んだ。
- 照合の状態：本文照合済
- 何を書いているか：アビダンマ（Bodhi の Abhidhammattha Sangaha の英訳語）の 52 心所と 89 の心を、Protégé・OWL で計算オントロジー OntoBM にした。推論は Pellet。画面は「心所の窓（MFV）」と「心の窓（TV）」の二つ。心所を選ぶと、共に生じる心所が自動で選ばれ、許されない組み合わせ（貪と瞋など）は先に進めない。今後の仕事として「心のシミュレータ」とマルチエージェントを挙げる。
- 鍵の文：
  - 「the mind is identified as a conditional flow of thoughts that is characterized by 52 mental factors」（p.224 要旨）— 心は 52 の心所で特徴づけられる、条件づけられた思いの流れとみなす。
  - 「OntoBM has been designed with the principle that the mind can be modeled effectively through 52 mental factors as the basis for the whole modeling process.」（p.228）
  - 「researchers and scholars can also use OntoBM to experiment with the effect of modulation of mental factors on the formation of thoughts」（p.230）
- 形：オントロジー（クラスの木）＋ OWL の推論。時間や確率は無い。
- どこまで言っているか：「the results of experiments on OntoBM tested against the Abhidhamma text is encouraging」（p.230）。原典の分類と照らしたという意味で、心や脳のデータとの照合ではない。注釈は「still in progress」。
- 見る者の置き場所：置いていない。mindfulness は表 1 の「Universal beautiful」の 19 の一つ（p.227）。OntoBM を使う「研究者」がモデルの外にいて心所を選ぶ。
- 読み：1 と同じく、分類の表の計算化。1 の Prolog の規則を、20 年後にオントロジーの道具で書き直したものと読める。

### 4. Barendregt「The Abhidhamma Model of Consciousness and some of its Consequences」（2006）と講演スライド
- 書誌：2006 年の論文そのものは原典を特定できなかった（検索で出たのは Scribd の写しだけ）。読んだのは著者のサイトの講演スライド二つ：Barendregt, H. "Elements of Abhidhamma"（英語・20 頁・PDF の作成 2010-10）と "Abhidhamma"（オランダ語・2010-01-16 の講演）。ほかに "The Cover-Up Model of the Mind"（2004-09-25 Utrecht の講演スライド）。
- 確かめ先：https://ftp.cs.ru.nl/CSI/CompMath.Found/AbhidhammaTalkEng.pdf、https://www.cs.ru.nl/~henk/AbhidhammaHB16jan2010.pdf、https://ftp.cs.ru.nl/CSI/CompMath.Found/Coverup-model.pdf（どれもラドバウド大学の著者のサーバー。著者稿・講演スライド）。英語版を読んだ。
- 照合の状態：論文（2006）は未照合（原典が特定できない）。講演スライドは本文照合済（講演スライドとして）
- 何を書いているか：オランダ語版のスライドは、アビダンマを「公理」として書く。公理 1：意識は離散で、短い心（ceta）の列。公理 2：ある心の状態は心所（cetasika）の「カクテル」で決まる。公理 3：認知・情動の単位は心の列（vīthi）で、感覚の入力は 17、想起・名づけ・意味は 12。図では、時間の軸に心の点を並べ、その上に心所を和音のように並べる（「parallel input / sequence of chords」）。
- 鍵の文（英語版）：「[HB] this is not necessary if one considers that a cetasika is part of its parallel ceta [HB] and consider the cetasika to 'observe' via its ceta」（"Cetas: object & type" のスライド）— 心所は並行する心の一部とみなし、心所は心を通して「見る」と考える（[HB] は著者自身の解釈の印）。
- どこまで言っているか：講演で、検証や実装は無い。[HB] の印で、伝統の説と自分の解釈を分けている。
- 見る者の置き場所：別の「見る者」を立てず、心所（念もその一つ）が心の列に並行して走り、心を通して「見る」とする。
- 読み：Barendregt は論理学者（λ計算）で、5 以降の流れより前に、アビダンマを「離散の列＋並行する成分」という計算の形で読んでいる。Ly 2026（14）が先行として名を挙げる。2006 年の論文本体は別の経路で探す価値がある。

### 5. Lutz, Mattout, Pagnoni 2019「The epistemic and pragmatic value of non-action: a predictive coding perspective on meditation」
- 書誌：*Current Opinion in Psychology* 28, 166–171. DOI 10.1016/j.copsyc.2018.12.019（Crossref で確かめた）。依頼時に記憶で書いた DOI 10.1016/j.copsyc.2019.02.007 は別の論文（Barnhofer 2019）だった。
- 確かめ先：https://hal.science/hal-02173070v1/document（HAL に置かれた Elsevier の受理稿「Accepted Manuscript」。著者稿・機関リポジトリ。頁は PDF の頁で、誌面の頁ではない）。全頁を読んだ。
- 照合の状態：本文照合済（著者稿・受理稿）
- 何を書いているか：Lutz ら 2008 の集中瞑想（FA）の段（集中→心の迷い→気づき→戻す）を、能動的推論の語で言い直す。呼吸や姿勢への注意は「感覚の予測誤差に高い精度を置く心の行為（mental action）を含む方策を選ぶこと」とし、その結果、事前の信念の重みが下がる。心の迷いの間も姿勢・内受容の予測誤差は消えず、十分大きくなると「知覚の切り替え」が起こって迷いに気づく。行為しないこと（non-action）を、この往還の第四の面とする。
- 鍵の文：
  - 「this corresponds to the selection of a policy that includes the mental action of setting a high precision for the sensory prediction errors associated to the chosen attentional target and the prescribed bodily posture」（PDF p.9）
  - 「Explicit computational simulations and comparisons with experimental and phenomenological data will be critical to fully develop this approach.」（PDF p.4 要旨）— シミュレーションと実験・現象学のデータとの比較が欠かせない（＝まだしていない）。
- どこまで言っているか：「illustrative example」であって、計画を打ち出す文書ではないと断る（PDF p.6）。式もシミュレーションも無い。今後の課題として、自己と内受容・情動、他の技法（open monitoring）への広げを挙げる（PDF p.10）。
- 見る者の置き場所：別の見る者は立てない。迷いに気づくのは、FA の方策の事前の信念が残っていて、そこに予測誤差がたまることによる（PDF p.9）。透明な心的事象が「opacification」されて、構成された・無常なものとして見えるようになる、と Metzinger の語で書く（PDF p.9–10）。
- 読み：この流れの起点の一つ。「見ること」を精度の置き方（注意）と、残る事前の信念に分けて書き、見る者を立てない。10 の表 2 で「シミュレーションなし」と分類される。

### 6. Sandved-Smith, Hesp, Mattout, Friston, Lutz, Ramstead 2021「Towards a computational phenomenology of mental action: modelling meta-awareness and attentional control with deep parametric active inference」
- 書誌：*Neuroscience of Consciousness* 2021(1), niab018. DOI 10.1093/nc/niab018（Crossref と本文で確かめた）。
- 確かめ先：https://pure.uva.nl/ws/files/117719144/niab018.pdf（アムステルダム大学の UvA-DARE。中身は「Final published version」の出版社の PDF。CC BY-NC）。pp.1–16 を読んだ。
- 照合の状態：本文照合済
- 何を書いているか：部分観測マルコフ決定過程（POMDP）の能動的推論に「パラメトリックな深さ」を足し、三層の生成モデルを作る。第 1 層は知覚の状態（奇異刺激課題の刺激）、第 2 層は注意の状態（focused／distracted）で第 1 層の尤度の精度 γ_A(1) を決める、第 3 層はメタの気づきの状態で第 2 層の尤度の精度を決める。注意の切り替え（心の行為）は第 2 層での方策選択。シミュレーションで、集中と心の迷いの周期が出ること、メタの気づきが高いと迷いの時間が短くなることを示す。
- 鍵の文：
  - 「we cast mental action as policy selection over higher-level cognitive states and add a further hierarchical level to model meta-awareness states that modulate the expected confidence (precision) in the mapping between observations and hidden cognitive states」（p.1 要旨）
  - 「There is nothing special about these states, other than they generate outcomes at lower levels that speak—not to which state the world is in but—to the precision of beliefs about which state the world is in」（p.7）— この状態に特別なところはない。下の層に、世界の状態でなく、世界の状態についての信念の精度を語る出力を出すだけ。
  - 「with zero precision, the cognitive state is not consciously observed; however, it can still be inferred implicitly (and therefore experienced transparently)」（p.8）— 精度が零なら、その状態は意識的に観察されないが、暗に推論はされうる（透明に経験される）。
- 式・模型の形：三層の深い生成モデル（図 5）。各層に状態 s(i)、尤度 A(i)、遷移 B(i)、上の層の状態が下の層の尤度の精度 γ_A を決める。精度は「focused」γ=2.0、「distracted」γ=0.5 などで置く（p.8）。
- どこまで言っているか：第 3 層の状態の生成過程は、わかりやすさのために前半は高・後半は低と手で決めた（p.11。「could have let the generative model roam its meta-awareness states freely」が、結果が読みにくくなるので避けた）。今後はデータへの当てはめ（p.1）。ほかの心の行為には今は広げていない（p.13）。
- 見る者の置き場所：上の階層の状態（第 3 層の「meta-awareness states」）に置く。ただし著者は「特別なところはない」状態の一つとし、意味は下の層の精度を語ることにある（p.7）。脚注で、メタの気づきを「（第三次の）状態で、第二次の注意の状態について、その不透明さを可能にするもの」と定義する（p.1）。第 4 層は無い（そこで止める）。
- 読み：「見る者」を一段上の状態に置き、それを精度という一つの量の制御に縮めた。それ以上の層は置かないので、第 3 層を見るものはモデルに無い。これは 7 で著者自身が「ホムンクルスではない」と言い直す点につながる。

### 7. Sandved-Smith 2024/2025「A Computational Model of Minimal Phenomenal Experience (MPE)」
- 書誌：Preprints.org、DOI 10.20944/preprints202411.0649（v1 2024、v2 2025-01-21、v3 あり）。**プレプリント（査読前）**。Crossref で v1 を確かめた。読んだのは v2（DOI 10.20944/preprints202411.0649.v2、頭の頁で確かめた）。
- 確かめ先：preprints.org の PDF は 403（確認画面）。https://web.archive.org/web/20260108173453/https://www.preprints.org/frontend/manuscript/2c5592c69907b50f46348753274b894b/download_pub（Wayback の記録・2026-01-08 の写し・元は Preprints.org（MDPI）の著者の掲出。CC BY 4.0）。全頁を読んだ。頁は原稿の「x of 21」。
- 照合の状態：本文照合済（プレプリント v2。v3 は未照合（確認画面））
- 何を書いているか：Metzinger の MPE（「純粋な意識」）の現象の特徴（メタの気づき・平静・努力の無さ・非概念・時間の無さ・「ゼロ人称の視点」）を、能動的推論の生成モデルのパラメータの置き方に一つずつ写す。6 では尤度の精度だけにあったパラメトリックな深さを、ほかのパラメータにも広げ、エージェントが自分のモデルのパラメータを観測するとする。「気づきの気づき」を、経験が起こる「認識の空間」（可能な事後分布の空間）のモデルとする。
- 鍵の文：
  - 「The proposed model suggests that MPE arises when an agent achieves very low free energy through self-directed awareness and modulation of their generative model, particularly by emphasising awareness of awareness itself.」（p.1 of 21 要旨）
  - 「The misunderstanding to address is the idea that hierarchical inference creates a separate 'higher perspective', or internal homunculus.」（p.6 of 21）— 階層の推論が、別の「高い視点」、内なるホムンクルスを作るという考えは誤解。続けて、すべての層の信念を含む一つの変分密度があり、すべて同時に経験される、と書く。
  - 「the computational hypothesis put forward here, for the source of the first-person perspective, is that the agent explains away this source of uncertainty by attributing its cause to the agent itself」（p.12 of 21）— 一人称の視点の源は、自分のパラメータの動きから来る予測できない観測を「自分」という抽象の原因に帰して片づけることだ、という仮説。
  - 「The simulation implementation and results are outside the scope of this paper」（p.16 of 21 付録 A）
- 式・模型の形：6 の三層を引き継ぐ。第 3 層は「気づきの度合いについての気づき」の状態推論（図 2・表 1）。ゼロ人称の視点は「自分のモデル化の過程（生成モデルのパラメータ）の精確なモデル」で、「自分」という抽象の原因に頼らなくてよい状態とする（p.15 of 21 の結論の箇条）。
- どこまで言っているか：主張は「pragmatic rather than metaphysical」（p.2 of 21）。シミュレーションは無く、付録に実装の筋と神経の予測だけ。10 の表 2 でも「No, but formalization through POMDP」。倫理の注で、感覚を持つ機械を作らないよう形式の記述にとどめたと書く（p.18 of 21）。
- 見る者の置き場所：第 3 層の状態に「気づきの気づき」を置くが、それを別の視点とは読まず、一つの変分密度の中の信念の一部とする。「私」は、自分のパラメータの動きを説明する事後の「内的原因の概念」として置き、MPE ではそれが要らなくなる。
- 読み：6 で一段上に置いた見る者を、同じ著者が「ホムンクルスではなく、同じ一つの密度の中」と言い直している。見る者・私を、モデルの中の推論の産物として扱う立場がはっきり書かれている。

### 8. Deane, Miller, Wilkinson 2020「Losing Ourselves: Active Inference, Depersonalization, and Meditation」
- 書誌：*Frontiers in Psychology* 11, 539726. DOI 10.3389/fpsyg.2020.539726（Crossref で確かめた）。種別「HYPOTHESIS AND THEORY」。依頼時に記憶で書いた DOI 10.3389/fpsyg.2020.01784 は別の論文（Mao ら 2020）だった。
- 確かめ先：https://www.frontiersin.org/articles/10.3389/fpsyg.2020.539726/pdf（出版社の版・CC BY）。全頁を読んだ。
- 照合の状態：本文照合済
- 何を書いているか：自己を「アロスタシスの制御の模型（ACM）」とし、自己を「自己を証拠立てる結果の内なる原因についての推論」とする。離人症は、アロスタシスの制御を失ったという推論。瞑想（とくに FA）の無我の経験は、逆に、行為しない方策の間に、精度の割り当て（例：かゆみ→かく）が行為者の関与なしに起こるのを系が観察することで、自分を自己と推論するいつもの手がかり（行為と結果の対応）が崩れる、とする。情動の価（valence）が「opaque」になると渇愛が弱まる。
- 鍵の文：
  - 「The central thesis of this view is that the self is understood as an inference about endogenous causes of self-evidencing outcomes.」（p.2）
  - 「Crucially, as the system observes these precision allocations occurring independently of agentive engagement (due to the non-action policy currently being engaged), the usual means of inferring itself as a self … is disrupted」（p.10）
  - 「This account of self-modeling as mechanistically intertwined with affectivity is, at present, a theoretical proposal.」（p.6）
- どこまで言っているか：理論の提案。計算の実装は Hesp ら 2019 が「proof of principle」を示したと述べるだけで、この論文にシミュレーションは無い（p.6。10 の表 2 でも「No」）。
- 見る者の置き場所：自己は「上の階層の推論」（自分の行為のモデルへの確信の推論。精度の調整に使う）に置く（p.6）。瞑想で観察するのは「the system」で、主語は系そのもの。見る者を別に立てない。仏教の無我（anattā）を、本文で明示して引く（p.10–12）。
- 読み：見る者を立てず、「私」を推論の結果（行為と結果の対応から立つもの）とする点で 7 と同じ向き。違いは、私の推論の手がかりを情動の価とアロスタシスに置く点。

### 9. Manjaly & Iglesias 2020「A Computational Theory of Mindfulness Based Cognitive Therapy from the "Bayesian Brain" Perspective」
- 書誌：*Frontiers in Psychiatry* 11, 404. DOI 10.3389/fpsyt.2020.00404（Crossref で確かめた）。種別「HYPOTHESIS AND THEORY」。
- 確かめ先：https://www.frontiersin.org/articles/10.3389/fpsyt.2020.00404/pdf（出版社の版・CC BY）。全頁を読んだ。
- 照合の状態：本文照合済
- 何を書いているか：MBCT の三つの柱を予測符号化の語に写す。(i) being mode：事前の信念の上からの影響が下がり、感覚（尤度）が知覚を左右する推論のしかた。注意が順方向の結合を変調して感覚の精度を上げることで生じる。(ii) 脱中心化（decentering）：知覚の階層そのものでなく、その上のメタ認知の層で起こる。予測誤差の大きさについてのメタ認知の予測の精度が下がること。(iii) 反応性の低下：事前の信念の精度が下がること。
- 鍵の文：
  - 「the being mode would correspond to a perceptual inference style where the top-down influence of prior beliefs is reduced and the percept is dominated by the bottom-up influences of "raw" sensations (i.e., the likelihood)」（p.9）
  - 「this process of decentering would not occur within the perceptual inference hierarchy itself, but at a higher (metacognitive) level where prediction errors within the perceptual hierarchy are monitored」（p.10）
  - 「Clearly, so far, the above accounts of MBCT are speculative and purely theoretical.」（p.11）
- 式の形：予測符号化の信念更新の式（予測誤差に精度の重みをかける）を一つ示すだけで、「conceptual analysis」にとどめ、数式は最小にすると断る（p.2）。図 7：知覚の階層＋最上位のメタ認知の層（内側前頭前野に仮に当てる）。
- どこまで言っているか：思弁で、検証できる予測（fMRI の有効結合など）を表で出す（p.11–12, 図 9）。シミュレーションは無い。
- 見る者の置き場所：知覚の階層の上の「メタ認知の層」（予測誤差の大きさを見張る層）に置く。「私」に当たるのは、自分の制御・行為者性についての高い層の信念で、being mode の間にその精度が下がる（p.10 図 7）。
- 読み：6 と同じく「見る者＝上の層」だが、実装でなく概念の図。脱中心化を「見る層の信念が緩むこと」とする点が特徴。

### 10. Tal, Wright, Prest, Sandved-Smith, Sacchet 2025「Active Inference, Computational Phenomenology, and Advanced Meditation: Toward the Formalization of the Experience of Meditation」
- 書誌：*Neuroscience and Biobehavioral Reviews*（2025）, DOI 10.1016/j.neubiorev.2025.106539（OpenAlex の discover で引いた。巻・頁は出版社の版で未確認）。総説。
- 確かめ先：https://osf.io/pm5y2/download（OSF の著者稿。49 頁。出版社の版との差は未確認）。要旨・表 1・表 2・限界の節を読んだ。
- 照合の状態：本文照合済（著者稿）
- 何を書いているか：予測処理・能動的推論で瞑想を書いた模型を表 1（枠組み・対象の現象・仕組み）と表 2（シミュレーションの有無・予測）に並べる。共通点は精度の重みづけ。初期の模型は内受容や対象への上からの注意、後の模型は階層の層ごとの精度の付け替え。
- 鍵の文：「A key limitation in current approaches is the lack of empirical validation and parameter fitting. Systematic simulations and parameter explorations are largely absent from the computational phenomenology of meditation literature」（PDF p.27）
- 表 2 から（PDF pp.47–48）：シミュレーション「あり」は Sandved-Smith ら 2021（6）、Moye & van Vugt 2021（PRIMS で FA の周期と反芻の習慣）、Idei ら 2024（12）、Deane & Demekas 2024（格子の世界の POMDP）、Prest 2025（11）。「なし」は Farb ら 2015、Jamieson 2016、Velasco 2017、Pagnoni & Guareschi 2017、Pagnoni 2019、Lutz ら 2019（5）、Manjaly & Iglesias 2020（9）、Deane ら 2020（8）、Laukkonen & Slagter 2021、Sandved-Smith 2024（7。「No, but formalization through POMDP」）、Mago ら 2024、Laukkonen ら 2025 など。
- どこまで言っているか：総説で、自前の模型は無い。
- 見る者の置き場所：（総説なので無し）表 1 で、Sladky 2024 は「MPE はメタの気づきと上からの制御で層を足していくと起こり、自己モデル（system-A）が弱まる」、Mago ら 2024 は「精度が階層の最下層に寄り、モデルの構造そのものを再帰的に認める」とまとめられる（PDF p.46）。
- 読み：この流れの全体の目録として使える。表 2 の「シミュレーションの有無」は、それぞれの模型がどこまで言っているかを比べる軸になる。

### 11. Prest 2026「Toward a Computational Phenomenology of Meditative Deconstruction: 'Letting Go' and the Deconstruction of Experience With Active Inference」
- 書誌：*Neural Computation* 38(7), 1261–1298. DOI 10.1162/neco.a.1534（Crossref で確かめた）。
- 確かめ先：https://osf.io/evfg3/download（PsyArXiv の著者稿。題が誌面と少し違う：「Towards a computational phenomenology of meditative deconstruction: modelling 'letting go' …」。版と頁は誌面と違う）。要旨・模型の節・限界の節を読んだ。
- 照合の状態：本文照合済（著者稿・プレプリント）
- 何を書いているか：「手放す（letting go）」を、生成モデルのある層の、隠れ状態についての信念の精度を下げることとする。三層の POMDP：第 1 層は顔の特徴と価、第 2 層は顔の種類と目の位置、第 3 層は価の文脈（「気分が悪い／大丈夫」）と直前の行為。価が悪くなりすぎると第 3 層で「手放す」方策を選ぶ。シミュレーションで、概念の弱まり・反応の弱まり・短い時間尺度の知覚が出ることを示す。コードは GitHub に置く。
- 鍵の文：「the phenomenology of deconstruction … naturally emerges from the dynamics of hierarchical inference when the deconstructive notion of letting go is cast as a reduction in belief precision over hidden states at a specific level of the generative model」（p.1 要旨）
- どこまで言っているか：三層だけで、パラメータは手で置いた探索的なもので学習は無い（「proof-of-concept」、限界の節 p.23）。
- 見る者の置き場所：手放すかを選ぶのは第 3 層の方策で、そこに「気分が悪いと信じている」状態がある（p.13）。見る者・メタの気づきは独立には置いていない。
- 読み：止観で言えば「止」に近い面（緊張を解く）を一つの操作（精度を下げる）にした模型。見る者を置かずに、方策の選択として書く。

### 12. Prest & Berryman 2026「Towards an Active Inference Account of Deep Meditative Deconstruction」
- 書誌：*Neuroscience of Consciousness*（2026）niag053. DOI 10.1093/nc/niag053（OpenAlex・find で引いた。巻は未確認）。
- 確かめ先：https://osf.io/d3gpf/download（PsyArXiv の著者稿・CC BY）。要旨・結びを読んだ。
- 照合の状態：要旨照合済（本文は結びと限界だけ読んだ）
- 何を書いているか：仏教瞑想の「defabrication」（作られたものを解いていくこと）を、執着・嫌悪に伴う心の緊張を繰り返し手放すことで、推論が階層の下へ下へと移る計算の過程とする。禅定（jhāna）・平静・静けさ、さらに滅（cessation）を、最下層の信念の精度が足りなくなって意識的な推論が無くなることとする。
- 鍵の文：「We recognise our account is merely a first step in integrating AIF, phenomenology and Buddhist understandings.」（PDF p.25）／「Future research could develop a computational model of meditative deconstruction under AIF, formalising and simulating its dynamics.」（同）
- どこまで言っているか：概念の提案でシミュレーションは無い（11 がその実装）。現象の証拠が熟達者の報告に限られることを限界とする。
- 見る者の置き場所：置いていない。自己と同一化への影響は「今後の課題」とする（PDF p.25）。
- 読み：止の深まりを「階層を下る」一つの向きで書く。観（見ること）の側は書いていない。

### 13. Kavi, Friedman, Patow 2026「Recognizing Mind Wandering: A Computational Phenomenology of Focused-Attention Meditation」
- 書誌：arXiv:2607.14833（v2、2026-11-11）。**プレプリント**。
- 確かめ先：https://arxiv.org/pdf/2607.14833（arXiv・著者の掲出）。要旨・図・限界の節を読んだ。
- 照合の状態：本文照合済（プレプリント。読んだのは要旨・構成図・限界・対応表の注）
- 何を書いているか：呼吸の FA の周期（Breath Focus・Mind Wandering・Meta Awareness・Redirect Attention）を、三層の構成で書く。心の内容を「thoughtseeds」と呼び、大規模脳ネットワークの模擬の活動から推論され、容量の限られた global workspace を争う。第 3 層「Metacognition」に、段階的な「monitor」を内容と別に置き、迷いの気づきを離散の出来事として出す。気づきは迷いがまだ workspace を占めている間に始まりうる、などを示す。
- 鍵の文：「a separate graded monitor supports discrete recognition of lapses」（p.1 要旨）／「The model thus separates access to distracting content, monitoring of attention and recognition of a lapse」（同）
- 仏教との関係：アビダンマの「一つの心は一つの対象をとる」を、workspace の単一の内容への接近の「contemplative parallel」とする（p.4）。随眠（anusaya）・種子（bīja）・阿頼耶識は類比にとどめ、限界を断る（p.45）。「It does not claim that these sources prescribe the four-phase computational cycle.」（p.43）
- 見る者の置き場所：第 3 層に、内容と別の「monitor」を置く（見る者を独立の部品として立てる）。
- 読み：6 が見る者を精度の制御に縮めたのに対し、ここは見る・気づく・戻すを別の部品に分ける。仏教の語は対応表で「動機づけ・記述」の役に限っている。

### 14. Idei, Suzuki, Yamashita 2024「Awareness of being: A computational neurophenomenological model of mindfulness, mind-wandering, and meta-attentional control」
- 書誌：PsyArXiv プレプリント DOI 10.31234/osf.io/stxu6（Crossref で確かめた）。OpenAlex は出版の版として *Neuroscience of Consciousness* niag046 を挙げる（未確認）。著者は国立精神・神経医療研究センターと北海道大学（日本の研究者）。
- 確かめ先：https://osf.io/stxu6/download（PsyArXiv の著者稿・プレプリント。行番号つき）。要旨・方法の一部・考察の終わりを読んだ。
- 照合の状態：本文照合済（プレプリント）
- 何を書いているか：自由エネルギー原理にもとづく階層の再帰型ニューラルネット（MBH-RNN）のエージェントで、内受容・固有受容・外受容の予測処理をつなぐ。安静のシミュレーションで、「being」モード（今の内受容に注意）と「doing」モード（感覚運動のループ）の切り替えが出る。変分自由エネルギーの精度項と複雑さ項の釣り合いを決める「メタ事前分布（meta-prior）W」をメタ注意のパラメータとし、これを動かすとマインドフルネスの状態（「deep-being」）が再現される。
- 鍵の文：「we introduced a meta-attentional parameter called meta-prior W which determines the balance between the negative accuracy and complexity terms」（p.15）／「since meta-attention to the meta-prior may lead to references to the system itself (the totality of all its behaviors or modes), it may result in self-referentiality and epistemic openness」（pp.39–40）
- どこまで言っているか：純粋な気づきについては「further studies are warranted」（p.40）。W は実験者が動かすパラメータで、エージェントが自分で決めるのではない（p.7 で「parametrically manipulate」）。
- 見る者の置き場所：パラメータ（メタ事前分布 W）に置く。モデルの中の状態でなく、外から設定する値。考察で、W へのメタ注意が系自身への参照・自己言及になりうると見通す。
- 読み：日本の研究者による、シミュレーションまで行った数少ない例。見る者を「パラメータ」に置く点が 6（上の層の状態）・13（別の部品）と違う。

### 15. Wright, Sanguinetti, Young, Sacchet 2023「Uniting Contemplative Theory and Scientific Investigation: Toward a Comprehensive Model of the Mind」（Thin Model）
- 書誌：*Mindfulness* 14(5), 1088–1101. DOI 10.1007/s12671-023-02101-y（Crossref と本文で確かめた）。
- 確かめ先：https://link.springer.com/content/pdf/10.1007/s12671-023-02101-y.pdf（出版社の版・CC BY）。要旨と 2〜3 節を読んだ。
- 照合の状態：本文照合済（読んだのは要旨と仏教の教説を訳す節）
- 何を書いているか：五取蘊・六識・縁起を科学の語に訳し、機能主義・唯物論・還元主義の「Thin Model」にまとめる。縁起を「goal-seeking and feedback mechanism」とし、自己の気づきが知覚のデータから育つ筋を与えるとする。禅定の報告を神経科学の仮説に変える例を示す。
- 鍵の文：「DO describes a goal-seeking and feedback mechanism that completes the model of an autopoietic mind … as well as giving an account of how self-awareness develops from perceptual data」（pp.1090–1091）
- どこまで言っているか：模型の優先を主張するものではないと断る（p.1089）。計算の式・実装は無く、機能の図。
- 見る者の置き場所：自己の気づきは、縁起のフィードバックの中で知覚のデータから育つもの（立てられた見る者ではない）。
- 読み：計算の言葉というより「機能主義の模型」の言葉。10 の著者群（Sacchet）と重なる。

### 16. 髙橋徹・荻島大凱 2021「マインドフルネスのメカニズムの予測符号化モデルに基づく理解」
- 書誌：『心理学評論』64(3), 295–317（本文の頭で確かめた）。
- 確かめ先：https://www.jstage.jst.go.jp/article/sjpr/64/3/64_295/_pdf/-char/ja（J-STAGE・出版社の版）。要旨と、Manjaly & Iglesias を紹介する節・まとめを読んだ。
- 照合の状態：本文照合済（読んだのは要旨・該当の節）
- 何を書いているか：日本語の総説。マインドフルネスの特徴を (1) 能動的推論より知覚的推論で予測誤差を減らす、(2) 注意で感覚の入力の精度を上げる、(3) 過去の経験に重みを置かず事前の予測の精度を下げる、とまとめる。脱中心化は、Manjaly & Iglesias に従い、知覚の層を制御する高次のメタ認知の層で起こると紹介する（PDF p.13 ＝ 誌面 p.307）。
- 鍵の文：「mindfulness is characterized by (1) predominantly minimizing prediction errors via perceptual inference … (2) increasing the precision of sensory input by attention, and (3) decreasing the precision of prior predictions by not weighting past experiences」（p.295 英文要旨）
- どこまで言っているか：理論の検討が始まったばかりで、実証の研究はほとんど無いと書く（誌面 p.311 付近）。自前の模型・シミュレーションは無い。
- 見る者の置き場所：9 と同じ（メタ認知の層）を紹介する。
- 読み：日本語で読める、この流れの数少ない整理。

### 17. Bocardo 2016「Is the Human Mind a Turing Machine? An Alternative View of Mind from Abhidhamma」（反対側の論）
- 書誌：*Journal of Consciousness Exploration & Research* 7(6), 416–425（本文の頭で確かめた）。
- 確かめ先：https://jcer.com/index.php/jcj/article/download/569/587（雑誌のサイト）。要旨を読んだ。
- 照合の状態：要旨照合済
- 何を書いているか：心をチューリング機械とみる前提に、アビダンマの心の見方から異を唱える。語の意味は受（感じ）に条件づけられて再帰的に決まらない、心と心所の数は神経細胞の数を超えうる、と論じる。
- どこまで言っているか：哲学の論考。
- 見る者の置き場所：論じていない（読んだ範囲）。
- 読み：アビダンマを計算で書く試みに対する「書けない側」の論として、並べる価値がある。

### 18. Ly & Aquarius 2026「The Wheel That Unwinds the Wheel: The Abhidhamma as Executable Process-Specification」
- 書誌：Zenodo, concept DOI 10.5281/zenodo.21947259（読んだ版 10.5281/zenodo.24038324、2026-11-07）。著者の一人は AI（本文に開示）。Study Note。CC0。
- 確かめ先：https://zenodo.org/records/24038324/files/abhidhamma-executable-process-specification.pdf（Zenodo。だれでも上げられる場。著者自身の掲出と本文に書くが、確かめていない）。要旨を読んだ。
- 照合の状態：要旨照合済（Zenodo の写し・権利は CC0 と本文に書く）
- 何を書いているか：アビダンマを「心の過程の仕様（process specification）」と読み、型のついた刹那の心的出来事が 24 の縁（paccaya）のもとで一つずつ生じるとする。そこから AI のアラインメント評価の研究計画を引く（有分心を最小文脈の評価に、心路を介入の時機の分類に、など）。疑似コードや状態機械は本文に無い（語の検索で 0 件）。先行として Barendregt 2006・Karunananda ら 2015・Lou 2017 を挙げる。
- 鍵の文：「The claim defended here is not that the Abhidhamma secretly describes computers.」（要旨）
- どこまで言っているか：「discloses readings, findings and research directions, not a mechanism」と自ら断る。
- 見る者の置き場所：読んだ範囲（要旨）では、念（sati）を「aligned-only capability」の型として扱う、とだけ書く。
- 読み：計算の模型ではなく、計算の語での読み替えの宣言。査読も無い。並べるなら参考の扱い。

---

## 探して当たらなかった所（場所と検索語）

| 場所 | 検索語 | 結果 |
|---|---|---|
| OpenAlex（discover --topic --oa-only） | Abhidhamma computational model mind | 2015 Karunananda、2016 Bocardo、2026 Ly ほか。疑似コードや状態機械で書いたものは Ranatunga 1996（別に見つけた）のほか無し |
| OpenAlex | Buddhist psychology computer model thought process | 計算の模型は無し（心理療法・経済などの論） |
| OpenAlex | meditation computational model active inference | 10・6・5・8・11・12・13 などが出た（上に並べた） |
| OpenAlex | mindfulness reinforcement learning model | 強化学習で瞑想を書いた模型は無し。Taylor ら 2022（アプリの訓練と喫煙の強化学習の指標）は瞑想の模型でなく未読 |
| OpenAlex | Buddhist theory of mind artificial intelligence | Lou 2017（下の表）、Duckworth 2020 ほか論考。計算の模型は Lou だけ |
| Web 検索 | 止観 アルゴリズム 瞑想 計算論 モデル 論文 | 「止観」を計算で書いた日本語の論文は見つからず。鈴木孝則 2026（状態空間モデル。下の表で読めず）と ATR の「東洋瞑想ハンドブック」（未読） |
| Web 検索 | 唯識 情報処理 モデル 計算 アーラヤ識 コンピュータ 論文 | 唯識を情報処理・計算で書いた論文は見つからず（思想史・ユングとの比較・組織論の論） |
| Web 検索 | アビダルマ 心所 計算モデル OR プログラム OR コンピュータ 論文 J-STAGE | 見つからず。近いのは佐野靖夫の博士論文「初期アビダルマ論書における多変量構造解析」（立正大学、統計の解析。未読）と、1989 年の科研のパーリ語索引のプログラム |
| Web 検索 | 瞑想 疑似コード OR 状態遷移 OR マルコフ 仏教 心 モデル 論文 | 日本語では見つからず。JSAI2016 の日和・飯塚・廣安「脳機能情報による瞑想状態の検討」を読んだが、数息観の fMRI の解析で、瞑想の計算の模型ではない |
| Web 検索 | マインドフルネス 計算論的 モデル 自由エネルギー原理 瞑想 シミュレーション 日本語 | 日本語の模型は無し。16（髙橋・荻島 2021 総説）だけ |
| Web 検索 | 仏教 認知科学 計算 モデル 無我 予測符号化 論文 日本 | 日本語は 16 だけ。日本の研究者の英語の模型は 14（Idei ら） |

J-STAGE・CiNii Research の自前の検索画面は直接は叩いていない（Web 検索の結果に出た J-STAGE・機関リポジトリの頁まで）。

## 読めなかったもの・試した経路

| 文献 | 試した経路 | 状態 |
|---|---|---|
| Barendregt, H. (2006) "The Abhidhamma Model of Consciousness and some of its Consequences" | Web 検索（Scribd の写しだけ）→ 著者のサイト（ftp.cs.ru.nl・cs.ru.nl）で見つかったのは講演スライドだけ | 未照合（原典が特定できない）。講演スライドは 4 に記録 |
| Karunananda, A. S. (1993) "Computer modelling of thought processes", *IJCAT* 6(2/3), 135–140 | 1 と 3 の文献表で書誌だけ確かめた。OA の置き場は探していない | 未照合（書誌だけ） |
| Lou (2017) "A Novel Computer Simulation of the Mind Using Buddhist Theories", SSRN DOI 10.2139/ssrn.3026291 | find（Crossref で書誌を確定・OA の置き場は SSRN だけ）→ papers.ssrn.com は確認画面（403「Just a moment...」） | 未照合（確認画面） |
| Moye & van Vugt (2021) "A Computational Model of Focused Attention Meditation and Its Transfer to a Sustained Attention Task", *IEEE TAC* 12(2), 329–339, DOI 10.1109/TAFFC.2019.2908172 | find（IEEE は有料・グローニンゲン大学の research.rug.nl は確認画面）→ Wayback（--url）→ discover --author "Marieke van Vugt"（OA の写しは出なかった） | 未照合（有料・確認画面）。10 の表 2 では「PRIMS で FA と反芻の習慣をシミュレーション」と要約される（二次資料のみ・Tal ら 2025 の要約） |
| 鈴木孝則 (2026)「心的静穏化に至る二つの力学」早稲田大学 RIBA Working Paper 2026-006 | waseda.jp の PDF は確認画面 → Wayback の写し（2026-10-03）は PDF でない返事 | 未照合（確認画面）。Web 検索の要約では「信仰媒介型」と「自己観察型」の静穏化を状態空間モデルで比べるとあるが、本文を読んでいない |
| Sandved-Smith (2025) MPE の v3 | preprints.org は 403。v2 は Wayback で読んだ | v3 は未照合（確認画面） |
| Deane & Demekas (2024)、Sladky (2024)、Mago ら (2024)、Laukkonen, Friston, Chandaria (2025) "A beautiful loop"、Kavi ら (2025) Thoughtseeds（*Entropy*） | 10 の表と discover で名と要約を見ただけ。取りに行っていない | 二次資料のみ（Tal ら 2025 の表の要約）。とくに Deane & Demekas 2024 はシミュレーションあり・Laukkonen ら 2025 は「見る者」を再帰で書く理論で、次に読む候補 |
| 佐野靖夫 博士論文（初期アビダルマ論書の多変量構造解析） | Web 検索で名だけ | 未照合（書誌だけ） |
