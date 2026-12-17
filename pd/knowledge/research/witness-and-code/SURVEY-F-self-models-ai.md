# #265 の調べ F：AI・ロボット・認知アーキテクチャで、自己の模型と自己の見張りを実際に作った試み

調べた日：2026-12-18。原典の PDF は本体の `.cache/raw/`（git の外）に `W265_…` の名で置いた。HTML で読んだもの（Lindsey 2025）は作業用の一時の場所で読み、保存していない。
頁の書き方：「p.」は誌・本の頁。「PDF の頁」は写しの PDF の通し番号（誌の頁と違うときに使う）。
「読み：」の行だけが Claude の読み。それ以外は原典の文に即して書いた。
「見る者の置き場所」の行の終わりの（分類：…）は、比べやすくするために Claude が四つ（層の中の状態／独立した見張りの仕組み／模型の外の値／置いていない）に振り分けたもので、原典の語ではない。
SURVEY-A・B にある論（Sloman・Dennett・Metzinger・Minsky・Graziano・Baars・Bach 2008・Lutz 2019・Sandved-Smith・Deane・Manjaly・Kavi・Idei・Wright・Prest・Ranatunga・Karunananda・Barendregt・Tal・髙橋・Bocardo・Ly）は重ねていない。
探す道具（`scripts/find-source.sh`）は、Unpaywall（連絡先のメールが無い）と CORE（キーが無い）を飛ばした。ほかの経路（Crossref・OpenAlex・Semantic Scholar・Europe PMC・Internet Archive・Wayback）は引いた。

---

## 一 ロボットの身体の自己模型

### 1. Bongard, J., Zykov, V. & Lipson, H. 2006「Resilient Machines Through Continuous Self-Modeling」

- 書誌：Science 314(5802), 1118–1121, 2006。DOI 10.1126/science.1133687（Crossref で確かめた）。
- 版・確かめ先：https://web.archive.org/web/20100623103110/http://www.cs.uvm.edu/~jbongard/2009_HCOL_195E/12_2a_Bongard_Resilient.pdf（Wayback の記録・元は第一著者 Bongard の Vermont 大学の授業の頁）。中身は誌の組版の PDF（出版社の版）。書誌との突き合わせは合った。保存：`W265_Bongard_2006_resilient_machines.pdf`
- 照合の状態：本文照合済（著者の授業の頁に置かれた出版社の版・Wayback の記録）
- 何を書いているか：四本脚の機械が、動かして感じた関係（actuation-sensation）から自分の構造を間接に推し、その自己模型で前に歩く動きを作る。候補の模型を複数持ち、模型どうしの予測が最も食い違う動きを選んで試し、その結果で模型を絞る。脚が欠けると、同じやり方で模型を直す。
- 鍵の文：
  - 「A four-legged machine uses actuation-sensation relationships to indirectly infer its own structure, and it then uses this self-model to generate forward locomotion.」（p.1118・要旨）— 四本脚の機械は、動かしと感じの関係から自分の構造を間接に推し、その自己模型で前進の歩きを作る。
  - 「our approach is based on the concept of multiple competing internal models and generation of actions to maximize disagreement between predictions of these models」（p.1119）— 競う複数の内部模型と、その予測の食い違いを最大にする動きを作ることに基づく。
  - 「there is no way for it to determine whether its current models have captured its body structure correctly…disagreement among the current model set…is a good indicator of model error」（p.1120）— 今の模型が体の構造を正しく捉えたかを確かめる手立ては無い。模型の組の中の食い違いが、模型の誤りのよい目安になる。
  - 「Although it is unlikely that organisms maintain explicit models such as those presented here…」（p.1121）— ここに示したような明示の模型を生き物が持つことはありそうにないが…
- どこまで言っているか：実物のロボット（モーター 8 つ）で、候補の模型 15 個・16 回の巡りで試した。生き物が同じ明示の模型を持つとは言わない（p.1121）。予測する自己模型を向きを持って探って得ることが「higher levels of machine cognition」に大きな役を果たす「may」と、推測の程度で結ぶ（p.1121）。意識・自己の感じには触れていない。
- 見る者の置き場所：模型を見張って正すのは、候補の模型の組と、その食い違いを測る手続き。機械の外の正解（本当の体）は機械には見えないと明記し、食い違いを代わりの目安にする。（分類：独立した見張りの仕組み）
- 実装か・理論か：実装（実物のロボット）
- 後退の止め方：模型の正しさを確かめる上の層を置かず、模型どうしの食い違いを、確かめの代わりの内部の目安として使う（p.1120）。見張る側をさらに見張る話は無い。
- 読み：「自分が正しいかを確かめる外の目は無い」と認めたうえで、複数の自分の模型の食い違いで代える。見る者の後退を、見る者を一つに定めないことで止めている、とも読める。

### 2. Kwiatkowski, R. & Lipson, H. 2019「Task-agnostic self-modeling machines」

- 書誌：Science Robotics 4(26), eaau9354, 2019（30 January 2019）。DOI 10.1126/scirobotics.aau9354（Crossref で確かめた）。
- 版・確かめ先：https://web.archive.org/web/20200709160902/https://robotics.sciencemag.org/content/robotics/4/26/eaau9354.full.pdf（Wayback の記録・元は出版社の頁）。出版社の今の頁は確認画面（403）を返した。書誌との突き合わせは合った。3 頁（FOCUS の短い記事）。頁は記事の中の頁。保存：`W265_Kwiatkowski_2019_task_agnostic_self_modeling.pdf`
- 照合の状態：本文照合済（出版社の版・Wayback の記録）
- 何を書いているか：ロボットの腕が、物理や自分の形の知識無しにでたらめに動いて（babbling）動きと感じの組を集め、深層学習で自己模型を作る。その自己模型を、作業ごとに学び直さずに、物を拾って置く・字を書くという別の作業に使う。部品を変形させると、模型と現実の食い違いから体の変化を見つけ、少しの追加のデータで模型を直す。
- 鍵の文：
  - 「by separating the self from the task, every future experience can be used to refine a common self-model, leading to continuous self-monitoring.」（p.1）— 自己を作業から切り分けると、先のどの経験も共通の自己模型を磨くのに使え、絶えざる自己の見張りにつながる。
  - 「Robot detects deformed body from model-reality inconsistency」（p.2・図 1 の手順 4）— ロボットは模型と現実の食い違いから、変形した体を見つける。
  - 「We conjecture that this separation of self and task may have also been the evolutionary origin of self-awareness in humans.」（p.2）— 自己と作業のこの切り分けが、人の自己意識の進化の起源でもあったかもしれない、と推測する。
- どこまで言っているか：実験は一本の腕。閉じた制御での誤差の中央値 0.6 cm、開いた制御（外の手がかり無しに自己模型だけで動く）での拾いの成功 44%（p.2）。人の自己意識の起源については「conjecture」「may」で述べるだけ。
- 見る者の置き場所：自己模型と現実の感覚の食い違いを見る手続きが、体の変化を見つける。見張りは自己模型を使う同じ系の中の比べ。（分類：層の中の状態〔予測と感覚の差〕）
- 実装か・理論か：実装（実物のロボットの腕）
- 後退の止め方：—（自己模型の正しさを誰が確かめるかの問いは立てていない。現実の感覚との食い違いで直す）
- 読み：「自己」を、作業から切り離して使い回せる部分として定めている。見る者の問いではなく、使い回しの効率の問いとして自己を置いている。

### 3. Kwiatkowski, R., Hu, Y., Chen, B. & Lipson, H. 2022「On the origins of self-modeling」

- 書誌：arXiv 2209.02010（2022）。arXiv の頁に、1910.01994 との文の重なりの注がある。誌の版は確かめていない。
- 版・確かめ先：https://arxiv.org/abs/2209.02010（著者が上げた版）。15 頁。保存：`W265_Kwiatkowski_2022_origins_of_self_modeling.pdf`
- 照合の状態：本文照合済（著者稿・arXiv）
- 何を書いているか：作業ごとに学ぶやり方と、作業から切り離した自己模型を一度作って使い回すやり方を比べ、自己模型の方が使い回しが効き、効率がよい、とする。その比べから、自己の模型の起源を考える。
- 鍵の文：
  - 要旨で、ねらいを「shed light on the origins of self-modeling, and ultimately self-awareness」と書く（PDF の頁 1）— 自己の模型の起源、ひいては自己意識の起源に光を当てる。
  - 「self-modeling separates the 'self' in a way that is more task-agnostic, reusable and efficient」（PDF の頁 8・結び）— 自己の模型は「自己」を、作業によらず、使い回せ、効率のよい形で切り分ける。
  - 同じ結びで、それが「may have contributed to the origin of self-awareness in humans」（PDF の頁 8）— 人の自己意識の起源に寄与したかもしれない。
- どこまで言っているか：人の自己意識への話は「may」の推測。計算の比べが示すのは、使い回しと効率の得。
- 見る者の置き場所：置いていない。自己は、作業から切り分けた予測の模型として扱われる。（分類：置いていない）
- 実装か・理論か：実装（模擬と計算の比べ）に基づく論
- 後退の止め方：—
- 読み：2 と同じ線で、「自己を切り分けると得がある」から「だから自己が生まれたかもしれない」へ進む。見る者には触れない。

### 4. Chen, B., Kwiatkowski, R., Vondrick, C. & Lipson, H. 2022「Fully body visual self-modeling of robot morphologies」

- 書誌：Science Robotics 7(68), 2022。DOI 10.1126/scirobotics.abn1944（Crossref で確かめた。Crossref の題は「Fully body…」）。
- 版・確かめ先：arXiv 2111.06389v2「Full-Body Visual Self-Modeling of Robot Morphologies」（著者が上げた版）。誌の版は読んでいない。頁は arXiv の版の頁。保存：`W265_Chen_2022_fullbody_visual_selfmodel_arxiv.pdf`
- 照合の状態：本文照合済（著者稿・arXiv。誌の版の文と同じかは未確認）
- 何を書いているか：ロボットが自分の体の三次元の形を、関節の角度を入れると空間のある点を体が占めるかを答える関数（陰に表した距離の場）として学ぶ。その自己模型を使って動きを計画し、予測の誤差の差から体の傷みを見つける。自己模型が持つ「今の自分の形」の信念を、人が見られる画にする。
- 鍵の文：
  - 「Internal computational models of physical bodies…These 'self-models' allow robots to consider outcomes of multiple possible future actions」（p.1）— 体の内部の計算の模型…この「自己模型」で、ロボットは先のいくつもの動きの結果を考えられる。
  - 「provide a real-time human-interpretable visualization of the robot's internal belief of its current 3D morphology…similar to our natural human ability to 'see in our minds eye'」（p.3）— ロボットの今の三次元の形についての内部の信念を、人が読める画にして実時間で示す。人が「心の目で見る」力に似る。
  - 「we can visualize and render the internal belief of the visual self-model」（p.10）— 視覚の自己模型の内部の信念を画にして描ける。
- どこまで言っているか：「心の目で見る」は人の力への「similar」というたとえ。ロボットが自分の信念を見ているとは言っていない。
- 見る者の置き場所：自己模型の信念を画として見るのは、人（研究者）。ロボットの中には、自己模型を見る別の層は置かれていない。（分類：模型の外〔外の人〕）
- 実装か・理論か：実装（実物のロボットの腕）
- 後退の止め方：—
- 読み：自己模型を作ったうえで、その中身を見る役は外の人に渡されている。見る者を系の外に置いたままの実装の例として並べられる。

### 5. Lanillos, P., Pages, J. & Cheng, G. 2020「Robot self/other distinction: active inference meets neural networks learning in a mirror」

- 書誌：Frontiers in Artificial Intelligence and Applications（ECAI 2020）、DOI 10.3233/faia200372（Crossref で確かめた。出版社の版は CC BY-NC）。
- 版・確かめ先：arXiv 2004.05473v1（著者が上げた版）。頁は arXiv の版の頁。保存：`W265_Lanillos_2020_self_other_mirror.pdf`
- 照合の状態：本文照合済（著者稿・arXiv）
- 何を書いているか：人型ロボット TIAGo が鏡の前で、見えている腕の動きが自分の出したものかを判断する。能動的推論（予測誤差を減らす推論と動き）と、混合密度のネットワークで学んだ感覚の予測を組み、予測の誤差が大きいほど「自分である」確からしさを下げる。
- 鍵の文：
  - 「answering the following question: am I generating these sensations?」（p.1）— 次の問いに答える：この感覚を生んでいるのは私か。
  - 「we describe self-recognition as a process that is built on top of body perception unconscious mechanisms」（p.1）— 自己の認識を、体の知覚の無意識の仕組みの上に組まれる過程として書く。
  - 「self/other distinction and self-recognition is possible to be implemented in artificial agents. Although it will not be a conscious cognitive process as described in humans or elephants」（p.6）— 自他の区別と自己の認識は人工の主体に作りうる。ただし人や象に書かれるような意識のある認知の過程ではない。
- どこまで言っているか：作ったものは意識のある過程ではない、と自ら限る（p.6）。
- 見る者の置き場所：「私か」の判断は、予測誤差から計る確からしさの値として系の中にある。（分類：層の中の状態〔予測誤差から計る値〕）
- 実装か・理論か：実装（実物の人型ロボット）
- 後退の止め方：—（判断する側を誰が見るかの問いは立てていない）
- 読み：「私」を、感覚の出どころについての確からしさの値に置き換えている。

---

## 二 能動的推論・予測処理の論（自己を推論の産物として置く）

### 6. Friston, K. 2018「Am I Self-Conscious? (Or Does Self-Organization Entail Self-Consciousness?)」

- 書誌：Frontiers in Psychology 9:579, 2018。DOI 10.3389/fpsyg.2018.00579。
- 版・確かめ先：出版社の PDF（CC BY）。保存：`W265_Friston_2018_am_i_self_conscious.pdf`
- 照合の状態：本文照合済（出版社の版）
- 何を書いているか：自由エネルギー原理の語で、自己組織化する系が自己意識を持つための条件を考える。自分の行いの帰結を模型に持つこと、自分と他を分ける生成模型を持つことを条件に挙げる。階層の模型では上の層には下の信念の統計だけが届くとし、透明さが失われる（自分の信念を信念として扱える）ことに触れる。
- 鍵の文：
  - 「consciousness is nothing more than inference about my future; namely, the self-evidencing consequences of what I could do」（p.1）— 意識は、私の未来についての推論にすぎない。私ができることの、自己を証拠立てる帰結。
  - 「the self-evidencing of motile creatures can only be elevated to self-consciousness if, and only if, they model the consequences of their actions」（p.5）— 動く生き物の自己の証拠立ては、自分の行いの帰結を模型に持つときに限って、自己意識に高まる。
  - 「possessing a generative model that can distinguish between self and another is necessary for self-consciousness」（p.7）— 自己と他を分けられる生成模型を持つことが、自己意識に要る。
- どこまで言っているか：理論の随想。必要条件を述べ、それで十分とは言わない。p.6 で、上の層に届くのは下の層の信念の統計・母数だけ、と書く。
- 見る者の置き場所：階層の上の層が、下の層の信念の統計を受け取る。見る者は、階層の中の上の層の推論として置かれる。（分類：層の中の状態）
- 実装か・理論か：理論
- 後退の止め方：上の層には下の層の「statistics or parameters」だけが届く（p.6）、という階層の作りで、無限の自己の写しを求めない。後退そのものを主題にした文は読んだ範囲には無い。
- 読み：見る者を、階層のどこかの層の推論として置き、自他を分ける模型を持つことを条件にする。「私」は推論の中身として扱われる。

### 7. Limanowski, J. & Blankenburg, F. 2013「Minimal self-models and the free energy principle」

- 書誌：Frontiers in Human Neuroscience 7:547, 2013。DOI 10.3389/fnhum.2013.00547。
- 版・確かめ先：出版社の PDF（CC BY）。保存：`W265_Limanowski_2013_minimal_self_models_FEP.pdf`
- 照合の状態：本文照合済（出版社の版）
- 何を書いているか：Metzinger の最小の現象的自己（MPS）の考えを、自由エネルギー原理の階層の生成模型に当てはめる。自己模型の透明さ（模型であると系に分からないこと）が、自己模型の論理から起きる無限後退を避けている、という Metzinger の議論を引き、階層の最上位には表す節がもう無い、と図で示す。
- 鍵の文：
  - 「the conceptualization of MPS can be well mapped onto a hierarchical generative model furnished by the FEP」（p.1）— MPS の考えは、自由エネルギー原理の与える階層の生成模型によく写せる。
  - 透明さは「greatly reduces computational load within the system by efficiently avoiding an infinite regression that would otherwise arise from the logical structure of self-modeling」（p.7）— 自己模型の論理の作りから起きるはずの無限後退を避け、系の計算の負荷を大きく減らす。
  - 「the final cause (the self) is completely transparent. Note that at this (highest) level, there is no further representational node」（p.8・図 1 の説明）— 最後の原因（自己）は完全に透明である。この（最上の）層には、それ以上表す節が無い。
- どこまで言っているか：理論と総説。p.7 は Friston ほか 2012 の「I can never conceive of what it is like to be me, because that would require the number of recursions I can physically entertain, plus one」も引く。これは Limanowski の中での引用で、Friston ほか 2012 の原典では照らしていない（二次経由）。
- 見る者の置き場所：自己は階層の最上の「最後の原因」で、表す節を持たず、透明。（分類：模型の外の値〔表されない最上位〕）
- 実装か・理論か：理論
- 後退の止め方：透明さ（模型を模型と見ない）と、最上位にそれ以上の表す節を置かないこと（p.7・p.8）。
- 読み：後退の止め方を、はっきり言葉にした論。「見る者は表されない」ことが、作りの上の止め具になっている。

### 8. Apps, M. A. J. & Tsakiris, M. 2014「The free-energy self: A predictive coding account of self-recognition」

- 書誌：Neuroscience & Biobehavioral Reviews 41, 85–97, 2014。DOI 10.1016/j.neubiorev.2013.01.029（Crossref で確かめた）。
- 版・確かめ先：Oxford 大学の機関リポジトリ ORA の著者稿（受理稿・CC BY-NC）。44 頁。頁は PDF の頁。保存：`W265_Apps_2014_free_energy_self.pdf`
- 照合の状態：本文照合済（著者の受理稿・大学の機関リポジトリ。誌の版の頁は未照合）
- 何を書いているか：自分の顔や体を自分と認める働き（自己の認識）を、予測符号化で説明する。多くの感覚の入力をまとめて、自分の体を「最も自分らしい」ものとしてベイズ的に推す。
- 鍵の文：
  - 「In this account one's body is processed in a Bayesian manner as the most likely to be 'me'」（PDF の頁 3・要旨）— この説明では、自分の体はベイズ的に、最も「私」らしいものとして処理される。
  - 「Such associations will be probabilistic such that one's own body is the most likely to be one's own.」（PDF の頁 33）— そうした結びつきは確率的で、自分の体が最も自分のものらしい、となる。
- どこまで言っているか：自己の認識（自分の体・顔を自分と認めること）に範囲を限る。見る主体の問いは扱わない。
- 見る者の置き場所：置いていない。「私」は推論の答え（最も確からしい原因）として扱う。（分類：置いていない）
- 実装か・理論か：理論（神経の知見の総説）
- 後退の止め方：—
- 読み：5 の Lanillos と同じく、「私」を確率の答えに置く。見る側は問わない。

### 9. Hohwy, J. & Michael, J. 2017「Why should any body have a self?」

- 書誌：F. de Vignemont & A. Alsmith (eds), *The Body and the Self, Revisited*, MIT Press（写しの頭の記載は「forthcoming 2017」）。本の章の DOI 10.7551/mitpress/10462.003.0020。PsyArXiv の DOI 10.31234/osf.io/fm4cr。
- 版・確かめ先：OSF（PsyArXiv）に著者が上げた原稿。36 頁。頁は PDF の頁。本の版は読んでいない。保存：`W265_Hohwy_2017_why_any_body_self.pdf`
- 照合の状態：本文照合済（著者稿・PsyArXiv。本の版の頁は未照合）
- 何を書いているか：予測誤差の最小化の枠で、自己を「行動の、体の中にある深く隠れた原因」について推した模型として説く。その模型は自分自身をも表すという意味で特別であり、では自分を表す模型がどう正確でいられるか、という脅かしを立てる。答えとして、幼いころから人は他の主体に主体の模型を当て、自分をその模型に合わせていく、という正の帰還の輪を出す。
- 鍵の文：
  - 「The theory is that the self is an inferred model of endogenous, deeply hidden causes of behavior.」（PDF の頁 1）— 自己とは、行動の、内にあって深く隠れた原因について推した模型である。
  - 「how can a self-model be accurate if it represents itself?」（PDF の頁 2）— 自分を表す自己模型が、どうして正確でありうるのか。
  - 「the self-model represents the circular character of the causal flow.」（PDF の頁 15）— 自己模型は、原因の流れの循環の性格そのものを表す。
  - 「The mechanism proposed here is circular, but not viciously so.」（PDF の頁 23）— ここに出す仕組みは循環しているが、悪い循環ではない。
- どこまで言っているか：理論。循環を認めたうえで、それが悪い循環でない理由を、子どもの不正確な予測でも始まる正の帰還（他者の模型を当て、自分を合わせ、もっと分かりやすくなる）で説く（PDF の頁 23）。
- 見る者の置き場所：自己は推した模型であり、見る者は推論する系（予測誤差を減らす脳）として置かれる。自己模型を見る別の層は置かない。（分類：層の中の状態）
- 実装か・理論か：理論
- 後退の止め方：自己を表すことの循環を、他者との間の正の帰還の輪で支える。循環は「not viciously so」と言う（PDF の頁 23）。
- 読み：後退を上へ積む向きで止めるのでなく、他者との往き来で輪にして止める。止め具を系の中でなく、人と人の間に置いている。

---

## 三 認知アーキテクチャのメタ認知・メタ推論

### 10. Sun, R., Zhang, X. & Mathews, R. 2006「Modeling meta-cognition in a cognitive architecture」

- 書誌：Cognitive Systems Research 7(4), 327–338, 2006。DOI 10.1016/j.cogsys.2005.09.001（Crossref で確かめた）。
- 版・確かめ先：https://web.archive.org/web/20160306223536/http://www.cogsci.rpi.edu/~rsun/sun-csr2006-f.pdf（Wayback の記録・元は第一著者 Sun の RPI の頁）。中身は誌の組版（出版社の版）。書誌との突き合わせは合った。今の置き場は 404。保存：`W265_Sun_2006_metacognition_CLARION.pdf`
- 照合の状態：本文照合済（著者の頁に置かれた出版社の版・Wayback の記録）
- 何を書いているか：認知アーキテクチャ CLARION に、メタ認知の下位系（MCS）を組み込む。MCS は動きの系（ACS）とほかの系の働きを見張り、向け、変える。見張りの置き場（monitoring buffer）には、結論の強さと、ほかの結論に比べた相対の強さが入る。人の実験（感触の「温かさ」の評定、知識の無さからの推論）を模擬する。
- 鍵の文：
  - 「The role of the MCS is to monitor, direct, and modify the operations of the ACS dynamically as well as the operations of all the other subsystems.」（p.329）— MCS の役は、ACS とほかのすべての下位系の働きを、動的に見張り、向け、変えること。
  - 「This subsystem may be pre-trained before the simulation of any particular task (to capture evolutionary pre-wired instincts or previously acquired knowledge and skills).」（p.333）— この下位系は、どの作業の模擬より前に学ばせておいてよい（進化で組み込まれた本能や、前に得た知と技を写すため）。
  - 「the issue of whether there is a separate and standalone meta-cognitive process, according to CLARION, is a red herring.」（p.336）— 別に立つメタ認知の過程があるかという問いは、CLARION から見ると的外れである。
  - 「Thus, they may be viewed either as separate or as integrated.」（p.337）— だから、別とも、一つに組まれたとも見られる。
- どこまで言っているか：作ったのは人の実験の数値の模擬。意識・自己の感じには触れない。ACT-R・SOAR との違いを、作りに組み込まれたメタ認知があるかで述べる（p.336）。
- 見る者の置き場所：見張りは一つの下位系（MCS）として作りの中にあり、ほかの系と絶えず結び合う。MCS を見張る上の層は無い。（分類：独立した見張りの仕組み。ただし著者は「別とも一つとも見られる」と書く）
- 実装か・理論か：実装（計算機の模擬）
- 後退の止め方：MCS をさらに見張る層を置かず、MCS は前もって学ばせておく（p.333）。メタ認知を別の過程と見るか一つと見るかを、どちらにも見られるとして問いを畳む（p.336–337）。後退そのものを論じた文は無い。
- 読み：見張りを一段だけ置き、その一段は前もって与える。積み上げの止め方を、設計者が一段で止めたものとして読める。

### 11. Cox, M. T. & Raja, A.「Metareasoning: A manifesto」（BBN Technical Memo TM-2028）

- 書誌：写しの頭の記載は「BBN Technical Memo, BBN TM-2028」「Manifesto Draft」、各頁の足に「12/14/2007」。Crossref の DOI は無い（技術の覚え書き）。同じ二人の本の章「Metareasoning: An Introduction」（Cox & Raja (eds), *Metareasoning: Thinking about Thinking*, MIT Press, 2011, pp.3–14、DOI 10.7551/mitpress/8069.003.0003・Crossref で確かめた）は読めなかった（下の表）。
- 版・確かめ先：https://web.archive.org/web/20080905073447/http://www.mcox.org/Metareasoning/Manifesto/manifesto.pdf（Wayback の記録・元は第一著者 Cox のサイト）。7 頁。保存：`W265_Cox_Raja_2007_metareasoning_manifesto.pdf`
- 照合の状態：本文照合済（著者のサイトの草稿・Wayback の記録。書誌は写しの記載だけで、目録では確かめていない）
- 何を書いているか：行動と知覚の輪（地の層＝する、対象の層＝推論する）の上に、推論を制御し見張るメタの層を置く図式を示す。メタ推論を、メタの層の制御と、推論の内観による見張りの二つから成るとする。内観の見張りの例として Meta-AQUA（推論の跡を構造にしてメタの層へ渡し、失敗の説明から学びの目標を作る）を挙げる。最後に、自分の模型（model of self）を持つべきだとし、それを AI の課題として投げかける。
- 鍵の文：
  - 「Metareasoning is the process of reasoning about this reasoning cycle. It consists of both the meta-level control of computational activities and the introspective monitoring of reasoning」（p.1）— メタ推論は、この推論の輪について推論する過程。計算の活動のメタの層での制御と、推論の内観による見張りから成る。
  - 「At the meta-level, an agent must have a model of itself to represent the products of experience and to mediate the choices effectively at the object level.」（p.6）— メタの層で、主体は経験の産物を表し、対象の層の選択をうまく取り持つために、自分の模型を持たねばならない。
  - 「few researchers have attempted to implement the full spectrum of computation implied in a comprehensive model of self」（p.6）— 自己の包括的な模型が含む計算の全体を作ろうとした研究者は少ない。
- どこまで言っているか：草稿の宣言。自己の模型の全体はまだ作られていないとし、問いとして投げる（p.6–7）。
- 見る者の置き場所：見る者はメタの層（内観の見張り）。地の層・対象の層・メタの層の三つの段の、上の段。（分類：独立した見張りの仕組み〔メタの層〕）
- 実装か・理論か：理論（研究の宣言。実装の例として Meta-AQUA を引く）
- 後退の止め方：—（メタの層の上をどうするかは、この草稿では論じていない。図はメタの層で終わる）
- 読み：図そのものが三段で止まっている。後退を問いとして立てず、段の数を決めて置いている。

### 12. Cox, M. T., Alavi, Z., Dannenhauer, D., Eyorokon, V., Munoz-Avila, H. & Perlis, D. 2016「MIDCA: A Metacognitive, Integrated Dual-Cycle Architecture for Self-Regulated Autonomy」

- 書誌：Proceedings of the AAAI Conference on Artificial Intelligence 30(1), 2016（AAAI-16、pp.3712–3718）。DOI 10.1609/aaai.v30i1.9886（Crossref で確かめた）。
- 版・確かめ先：出版社（ojs.aaai.org）の PDF。7 頁。保存：`W265_Cox_2016_MIDCA.pdf`
- 照合の状態：本文照合済（出版社の版）
- 何を書いているか：対象の層（認知の輪：知覚・解釈・目標の評価／意図・計画・実行）と、同じ形のメタの層（メタ認知の輪）の二つの輪を持つアーキテクチャ MIDCA 1.3 を作る。メタの輪は、対象の層の推論の跡（trace）を受け取って見張り、対象の層を変える目標を立てる。物理のロボット（ROS）にもつないだ。
- 鍵の文：
  - 「We claim that for a system to exhibit self-regulated autonomy, however, it must have a model of itself in addition to the usual model of the world.」（p.3712）— 系が自己調整する自律を示すには、ふつうの世界の模型に加えて、自分の模型を持たねばならない、と主張する。
  - 「At the meta-level, the cycle achieves goals that change the object level. That is, the metacognitive 'perception' components introspectively monitor the processes and mental state changes at the cognitive level.」（p.3713）— メタの層では、輪は対象の層を変える目標を果たす。メタ認知の「知覚」の部品が、認知の層の過程と心の状態の変化を内観で見張る。
  - 将来の課題として「the important and non-trivial problem of deciding when to run the metacognitive layer」（p.3717・結び）— メタ認知の層をいつ動かすかを決めるという、大事で自明でない問題。
- どこまで言っているか：メタの輪は「early results」の段階（p.3712）。メタの層をいつ動かすかは未解決と書く。
- 見る者の置き場所：見る者はメタの輪。対象の層と同じ形の輪を、もう一段上に置く。（分類：独立した見張りの仕組み〔二重の輪の上の輪〕）
- 実装か・理論か：実装（公開した実装・模擬の世界と ROS のロボット）
- 後退の止め方：輪は二つで止める。メタの輪をさらに見張る輪は無い。いつメタの層を動かすかは課題として残す（p.3717）。
- 読み：11 の図式を、同じ形の輪を二つ重ねる形で作ったもの。段の数は二で、三段目を置かないことが止め具になっている。

---

## 四 Bach の後の書き物（SURVEY-A は 2008 年の写しだけ）

### 13. Bach, J. 2019「Phenomenal Experience and the Perceptual Binding State」

- 書誌：AAAI Spring Symposium「Towards Conscious AI Systems」（TOCAIS 2019）、CEUR Workshop Proceedings Vol-2287, paper 29。
- 版・確かめ先：http://ceur-ws.org/Vol-2287/paper29.pdf（出版する側の OA の頁）。8 頁。保存：`W265_Bach_2019_perceptual_binding_state.pdf`
- 照合の状態：本文照合済（出版する側の版）
- 何を書いているか：心を、生体の制御の模型の集まりとして書く。自己は、生体の調整の動きの模型であり、主体（agent）ではない、とする。意識の体験は、注意の中身の模型であり、注意を取り持つ「指揮者（conductor）」が作る、生体の模擬した自己模型の一部だとする。
- 鍵の文：
  - 「the self is a model of the regulation dynamics of that organism. The self is also not an agent. It is a passenger to all the activities performed by the organism」（p.4）— 自己は、その生体の調整の動きの模型である。自己は主体でもない。生体の行うすべての活動の乗客である。
  - 「a physical system cannot be conscious, only a simulation can」（p.4）— 物理の系は意識を持てない。模擬だけが持てる。
  - 「Reflexive consciousness is the memory of the experience of that access, i.e. a model of the self as a system that has access to its own experience」（p.6）— 反省の意識は、その到達の体験の記憶、つまり自分の体験に届く系としての自己の模型である。
  - 「what is listening?…conscious experience is a model of the contents of our attention: it is virtual, a component of the organism's simulated self model, and produced by an attentional conductor」（p.7）— 何が聞いているのか。…意識の体験は注意の中身の模型であり、仮想で、生体の模擬した自己模型の部品で、注意の指揮者が作る。
- どこまで言っているか：提案（アーキテクチャの素描）。実装の結果は示さない。
- 見る者の置き場所：「何が聞いているのか」に対し、聞く者を、注意の指揮者が作る自己模型の部品（仮想のもの）として答える。（分類：層の中の状態〔模擬の中の部品〕）
- 実装か・理論か：理論（アーキテクチャの提案）
- 後退の止め方：反省の意識を「到達の体験の記憶」とし、見る者をさらに見る者でなく、記憶された模型として置く（p.6）。後退という語は使っていない。
- 読み：見る者を模擬の中に入れ、物理の系そのものには置かない。見る者を「乗客」と呼ぶ点が、自己を主体から外す書き方としてはっきりしている。
- 同じ著者の関連：Bach & Verdicchio 2018「What kind of machine is the mind?」（EasyChair、DOI 10.29007/k6f4、`W265_Bach_2018_what_kind_of_machine.pdf`）も読んだが、自己の話ではないので外した。Bach 2018「Cortical Conductor Theory」（Springer）は有料で読んでいない。

### 14. Gabora, L. & Bach, J. 2024（arXiv 2407.10978）

- 書誌：arXiv 2407.10978（2024）。一般向けの要約（The Academic 誌向け）。
- 版・確かめ先：著者が上げた arXiv の版。保存：`W265_Gabora_Bach_2024_creative_agency_selfhood.pdf`
- 照合の状態：本文照合済（著者稿・arXiv）
- 何を書いているか：今の AI は自己を持たない道具だとし、自己を「境界を持ち、自己組織し、自己を保つ主体」と定める。自己触媒のネットワークで AI に自己を持たせる道を提案する。
- 鍵の文：
  - 「Currently, AI does not possess self-hood at any level…they are not selves but tools」（p.2）— 今の AI はどの層でも自己を持たない。…自己でなく道具である。
  - 自己の定め「a bounded, self-organizing, self-preserving agent」（p.2）— 境界を持ち、自己組織し、自己を保つ主体。
  - 提案した道について「to our knowledge, this has not been carried out」（p.5）— 知る限り、まだ行われていない。
- どこまで言っているか：提案だけで、実装は無いと明記（p.5）。
- 見る者の置き場所：置いていない。自己を、自分を保つ組織の性質として定める。（分類：置いていない）
- 実装か・理論か：理論（提案）
- 後退の止め方：—
- 読み：13 で自己を「主体ではない乗客」と書いた著者が、ここでは自己を「主体（agent）」と定めている。語の使い方が二つの書き物で違う。

---

## 五 大規模言語モデルの内観と、意識の目印

### 15. Butlin, P., Long, R. ほか 2023「Consciousness in Artificial Intelligence: Insights from the Science of Consciousness」

- 書誌：arXiv 2308.08708v3（22 Aug 2023）、CC BY-NC-SA。Crossref に DOI は無い。
- 版・確かめ先：著者が上げた arXiv の版。88 頁。保存：`W265_Butlin_2023_consciousness_in_AI.pdf`
- 照合の状態：本文照合済（著者稿・arXiv）
- 何を書いているか：意識の科学の理論（再帰処理・グローバルワークスペース・高次の理論・注意スキーマ・予測処理・主体性と身体性）から「目印（indicator properties）」を引き出し、今の AI の系がそれを満たすかを当てる。自己に関わる目印として、メタ認知の見張り（HOT-2・3）、注意の状態の予測の模型（AST-1）、出力と入力の結びつきの模型（AE-2）を挙げる。
- 鍵の文：
  - 「Our analysis suggests that no current AI systems are conscious, but also suggests that there are no obvious technical barriers to building AI systems which satisfy these indicators」（p.1）— 今の AI の系に意識のあるものは無いが、目印を満たす系を作るのに明らかな技術の壁も無い。
  - 「HOT-2: Metacognitive monitoring distinguishing reliable perceptual representations from noise」（p.31）— メタ認知の見張りが、信頼できる知覚の表しと雑音を分ける。
  - 「AST-1: A predictive model representing and enabling control over the current state of attention」（p.34）— 今の注意の状態を表し制御を可能にする予測の模型。
  - 仮想のげっ歯類について、方針が「outputs from a self-model, which would (perhaps implicitly) represent information about stable properties of its body」（p.62）を受け取りうる — 体の安定した性質の情報を（おそらく陰に）表す自己模型の出力。
- どこまで言っているか：計算機能主義を作業の仮説として置く（理論を正しいと言わない）。結論は「suggests」。
- 見る者の置き場所：メタ認知の見張りの仕組み（HOT-2）は、一次の状態に「正確」の札を付ける高次の表しを出す（p.31）。見る者は見張りの仕組みとして置かれる。（分類：独立した見張りの仕組み）
- 実装か・理論か：理論の報告（既存の系への当てはめを含む）
- 後退の止め方：—（「regress」の語は本文に無い）
- 読み：自己の模型・メタ認知の見張りを「意識の目印」の一つとして並べるが、見る者を問いにはしていない。

### 16. Binder, F. J. ほか 2024「Looking Inward: Language Models Can Learn About Themselves by Introspection」

- 書誌：arXiv 2410.13787v1（17 Oct 2024）。Crossref に候補は無い。
- 版・確かめ先：著者が上げた arXiv の版。保存：`W265_Binder_2024_looking_inward.pdf`
- 照合の状態：本文照合済（著者稿・arXiv）
- 何を書いているか：内観を、学習のデータに無く、内部の状態から来る知を得ることと定める。モデル M1 が自分のふるまいについての問いに、M1 のふるまいで学んだ別のモデル M2 より正しく答えるかを試し、M1 が勝つことを示す（Llama-3-70B で GPT-4o より 17% 上など）。
- 鍵の文：
  - 「We define introspection as acquiring knowledge that is not contained in or derived from training data but instead originates from internal states.」（p.1）— 内観を、学習のデータに含まれずそこから導けない、内部の状態から来る知を得ることと定める。
  - 「A natural hypothesis for one mechanism underlying introspection is self-simulation…However, our primary focus here is on testing for introspective access」（p.4）— 内観の仕組みの一つは自己の模擬だという仮説が自然だが、ここで主に試すのは内観による到達があるか。
- どこまで言っているか：長い出力や、分布の外の作業では失敗する、と限る。仕組みは「potential mechanism」として自己の模擬を挙げるだけ（p.12）。
- 見る者の置き場所：内観するのはモデル自身。自分についての問いに自分で答える、という外から測れる形に置き換える。（分類：置いていない〔ふるまいで測る〕）
- 実装か・理論か：実装（実験。GPT-4・GPT-4o・Llama-3 を微調整）
- 後退の止め方：—
- 読み：見る者を、自分について他者より正しく言えるか、という比べの結果に置き換えている。

### 17. Lindsey, J. 2025「Emergent Introspective Awareness in Large Language Models」

- 書誌：Transformer Circuits Thread（Anthropic）、published October 29th, 2025。
- 版・確かめ先：https://transformer-circuits.pub/2025/introspection/index.html（出版する側の HTML）。頁が無いので節の名で示す。保存していない（一時の場所で読んだ）。
- 照合の状態：本文照合済（出版する側の版・HTML）
- 何を書いているか：Claude のモデルの活性に、ある概念の表しを差し込み（concept injection）、モデルがそれに気づいて言えるかを試す。内観の四つの基準（正確さ・根拠づけ・内部性・メタ認知の表し）を立てる。
- 鍵の文：
  - 四つ目の基準：自己の報告は「must derive from an internal metacognitive representation…of the state itself」（節「Defining Introspection」）— その状態そのものについての内部のメタ認知の表しから出ていなければならない。
  - 「Demonstrating metacognitive representations is difficult to do directly, and we do not do so in this work.」（同じ節）— メタ認知の表しを直に示すのは難しく、この仕事では示していない。
  - 「The abilities we observe are highly unreliable; failures of introspection remain the norm.」— 見た力は信頼が低く、内観の失敗がふつうのままである。
  - 仕組みについて、モデルの「思い」の大域の表しの証拠は無く、「most prosaic explanation」は、それぞれ狭い内観の力を支える多くの別の回路、とする（節「Possible Mechanisms」）。
- どこまで言っているか：Opus 4.1 で成功は試行のおよそ 20%。結果は、ある種の到達の意識（access consciousness）の証拠と「arguably」解しうるが、現象的な意識の問いには「do not directly speak」と限る（節「Implications」）。
- 見る者の置き場所：一つの見る者（大域の表し）の証拠は無く、狭い働きの多くの回路として置く見方を最もありふれた説明とする。（分類：置いていない〔多くの狭い回路に散らす〕）
- 実装か・理論か：実装（実験）
- 後退の止め方：—
- 読み：見る者を一つの場所に置かず、多くの小さな回路に散らす説明を、最もありふれたものとして出している。

---

## 六 日本語の構成論の書き物

### 18. Tani, J. 1998「An Interpretation of the "Self" From the Dynamical Systems Perspective: A Constructivist Approach」

- 書誌：写しの頭の記載は「Sony Computer Science Laboratory Technical Report: SCSL-TR-98-18」「To appear in Journal of Consciousness Studies, 5(5-6), 1998」「October 19, 1998」。誌の版は Crossref・OpenAlex に候補が無く、目録で確かめていない。
- 版・確かめ先：https://web.archive.org/web/20060211172232/http://www.bdc.brain.riken.go.jp:80/~tani/papers/SCSL-TR-98-018.pdf（Wayback の記録・元は著者の理化学研究所の頁）。31 頁。頁は PDF の頁。保存：`W265_Tani_1998_SCSL_TR_98_018.pdf`
- 照合の状態：本文照合済（著者の技術報告・Wayback の記録。誌の版は未照合）
- 何を書いているか：下からの知覚と上からの予測が絡む再帰型ニューラルネットワークを実物の移動ロボットに積み、学習が安定の相と不安定の相を自ずと行き来することを示す。不安定の相で、予測と知覚の衝突に注意が向くときに「自己意識」が立つ、と解する。Varela・Hayward の瞑想（止観）の記述、Heidegger の金槌の例、松野の「内部観測者」と並べる。
- 鍵の文：
  - 「we can exclude the "homunculus" from the systems which attempts to look down at the representation from the top and to manipulate the elements of the representation.」（PDF の頁 6）— 表しを上から見下ろし、その要素を操る「小人」を、系から除ける。
  - 「This observer is called the "internal observer" since it is included in the internal loop of the interactions.」（PDF の頁 25・松野と郡司の見方の紹介）— この観測者は、相互作用の内の輪に含まれるので「内部観測者」と呼ばれる。
  - 「in the steady phase, the "self-consciousness" is diminished substantially since there are no conflicts to which the system's attention needs to be directed.」（PDF の頁 26）— 安定の相では、系の注意が向くべき衝突が無いので、「自己意識」は大きく減る。
  - 「the structure of the "self" corresponds to the dynamical structure of the system and that the "self" is made aware when the unsteady phase appears」（PDF の頁 28・結び）— 「自己」の作りは系の力学の作りに対応し、不安定の相が現れるとき「自己」が気づかれる。
- どこまで言っているか：ロボットについての「the subjective mind」などは「metaphorically」使う、と断る（PDF の頁 2）。結論は「one of many possible interpretations」の一つと限る（PDF の頁 28）。
- 見る者の置き場所：上から見下ろす小人を作りから除き、観測者を相互作用の内の輪に含まれる「内部観測者」として置く（紹介として）。自己は力学の作りに対応する。（分類：置いていない〔上からの見る者は除く。内の輪の中〕）
- 実装か・理論か：実装（実物の移動ロボット）と解釈
- 後退の止め方：上から見る小人を初めから置かない（PDF の頁 6）。見る者を内の輪に含める（PDF の頁 25）。
- 読み：後退を、見る者を上に積まないことで初めから起こさない書き方。瞑想の記述（Hayward の「粒と場」の比喩）を、力学の作りに重ねている点で、この Issue の問いに近い。

### 19. 谷淳 1999「自己および自己意識の問題への構成論的アプローチ」

- 書誌：日本ロボット学会誌 17(1), 25–28, 1999。
- 版・確かめ先：J-STAGE の PDF（https://www.jstage.jst.go.jp/article/jrsj1983/17/1/17_1_25/_pdf/-char/ja・出版社の版）。保存：`W265_Tani_1999_jiko_kouseiron.pdf`
- 照合の状態：本文照合済（出版社の版）
- 何を書いているか：18 の英語の論の日本語の紹介。視覚を持つ移動ロボットの学習で、安定の相では自己が明らかになる機会が失われ、不安定の相の予測の裏切りが「私は何か？」の問いを現すと解する。
- 鍵の文：
  - 意識を「あたかも実存的実態として陽に記述してしまうこと」を誤りとする（p.25）。
  - 「認知主体のトップダウン的プロセスと環境客体からのボトムアップ的プロセスが密に相互作用しあい…初めて自己意識の問題がたち現れる」（p.25）
  - 安定の相：「すべてのプロセスがオートマティックにスムーズにすすみ,そこでは自己が明示化される機会は失われる」（p.27）
  - 不安定の相：「予測の裏切り,矛盾らは,「私は何か?」という問い,つまり自己意識を現前させると解釈できる」（pp.27–28）
  - 「構成論的につくり出される「自己」または「意識」は,常にメタファの範囲を越えられない」（p.28）
- どこまで言っているか：作ったものの「自己」「意識」はメタファを越えない、と自ら限る（p.28）。
- 見る者の置き場所：意識を実体として陽に書かず、上と下の過程の相互作用の中に立ち現れるものとして置く。（分類：置いていない〔相互作用に立ち現れる〕）
- 実装か・理論か：実装（実物の移動ロボット）と解釈
- 後退の止め方：見る者を実体として書かない（p.25）。
- 読み：自己意識が「明示化される機会は失われる」安定の相を、無い状態としてでなく、気づかれない状態として書いている。

### 20. 長井志江 2023「自由エネルギー原理と認知発達ロボティクス」

- 書誌：人工知能 38(6), 826–（7 頁）, 2023（特集「自由エネルギー原理と AI」）。
- 版・確かめ先：J-STAGE の PDF（出版社の版）。頁は PDF の頁（PDF の頁 1＝誌の p.826）。保存：`W265_Nagai_2023_FEP_CDR.pdf`
- 照合の状態：本文照合済（出版社の版）
- 何を書いているか：自由エネルギー原理を予測誤差の最小化として捉え直し、認知発達ロボティクスの研究（自己と他者の区別、模倣、神経の多様性）をその枠で並べる。発達の初めは自己と他者が分かれていない、とする。
- 鍵の文：
  - 「発達初期は自己と他者が未分化であり，乳幼児は自己の内部モデルを他者にも適用すると考えられる」（PDF の頁 2）
  - 「自己と他者を同化している点で前社会的行動である」（PDF の頁 2）
- どこまで言っているか：総説。自己そのものの定めや、見る者の問いは扱わない。
- 見る者の置き場所：置いていない。自己は、感覚運動の経験で得た内部モデルとして扱われる。（分類：置いていない）
- 実装か・理論か：総説（ロボットの実験の紹介を含む）
- 後退の止め方：—
- 読み：自己を、他者と分かれる前から始まる発達の産物として置く。9 の Hohwy の、他者との往き来で自己模型が育つという線と近い。

### 21. 浅田稔 2019「人工痛覚が導く意識の発達過程としての共感、モラル、倫理」

- 書誌：哲学 70（日本哲学会）、シンポジウム「人工知能・ロボットの哲学」、2019、22 頁（PDF の頁 1＝誌の p.14 と読める。PDF の頁 6 の足の頁が 19）。
- 版・確かめ先：J-STAGE の PDF（出版社の版）。保存：`W265_Asada_2019_jinkou_tsuukaku.pdf`
- 照合の状態：本文照合済（出版社の版）
- 何を書いているか：ロボットに痛覚の回路を入れることが、共感・道徳の発達、ひいては意識の発達の要だとする作業仮説を出す。自己の発達を、Neisser の五つの自己から、生態学的自己・対人的自己・社会的自己の三つにまとめ、発達の順に並べる。
- 鍵の文：
  - 「人工物が心のようなものをもつ可能性として、著者は痛覚が重要な必要条件と想定している」（p.19）
  - ロボカップの選手の学習で「自分が生成した運動の帰結を裏切らない知覚範囲を自己身体と定義した」（p.23）
  - 「社会的自己は意識の完成形とみなせる」（p.24）
- どこまで言っているか：「作業仮説」と明記する。四つの段階（痛みを感じる・他者の痛みを感じる・共感・道徳の原型）を作業仮説として並べ（p.19）、その実現の段階は読んだ範囲で確かめきっていない（二段組みの文字の抜き出しが乱れた）。
- 見る者の置き場所：置いていない。自己身体を「運動の帰結を裏切らない知覚範囲」として、外から測れる範囲で定める。（分類：置いていない）
- 実装か・理論か：理論（作業仮説）と、関わる実装の紹介
- 後退の止め方：—
- 読み：自己を、予測が裏切られない範囲として定める（p.23）。18・19 の谷が、裏切られるところで自己が現れるとしたのと、同じ予測の裏切りを逆の側から使っている。

### 22. 浅田稔 2010「認知発達ロボティクスによるパラダイムシフトは可能か？」

- 書誌：日本ロボット学会誌 28(4), 375–379, 2010（展望）。
- 版・確かめ先：J-STAGE の PDF（出版社の版）。保存：`W265_Asada_2010_CDR_paradigm.pdf`
- 照合の状態：本文照合済（出版社の版）
- 何を書いているか：認知発達ロボティクスの構成的な方法が、分野をまたぐ謎（自己を確立していく過程など）に道を開く、という展望。
- 鍵の文：
  - 「…相互作用を通じて，自己を確立していく過程は，コミュニケーションも含めて，発達心理，認知科学から社会学までも含む多くのミステリーを提供する」（p.375）
- どこまで言っているか：展望。自己の模型の作りは示さない。
- 見る者の置き場所：置いていない。（分類：置いていない）
- 実装か・理論か：展望
- 後退の止め方：—
- 読み：材料としては薄い。21 と、英語の総説 Asada ほか 2009（読めなかった）の入口として置いた。

---

## 読めなかったもの・試した経路

| 文献 | 照合の状態 | 試した経路 |
|---|---|---|
| Cox, M. T. 2005「Metacognition in computation: A selected research review」Artificial Intelligence 169(2), 104–141、DOI 10.1016/j.artint.2005.10.009 | 未照合（確認画面） | ① 出版社の sciencedirect の PDF（OpenAlex では bronze）→ 確認画面。② その URL の Wayback → PDF の写しは無い。③ 著者のサイト mcox.org の Wayback の全体（PDF 91 件）→ 再投稿の稿 `CoxAIJ-resubmit.pdf`（2008-07-26 の写し）があったが、写しそのものが途中で切れている（127 KB まで。生の写しも同じ）。④ Semantic Scholar・Europe PMC → OA の写し無し |
| Cox, M. T. & Raja, A. 2011「Metareasoning: An Introduction」MIT Press、DOI 10.7551/mitpress/8069.003.0003 | 未照合（書籍） | ① Crossref・OpenAlex → 閉じた案内の頁だけ。② Semantic Scholar → 該当無し。③ Internet Archive → 該当無し。④ 著者のサイトの Wayback → 本の章は無く、同じ二人の 2007 年の草稿「Metareasoning: A manifesto」があり、それを 11 として読んだ |
| Asada, M. ほか 2009「Cognitive Developmental Robotics: A Survey」IEEE TAMD 1(1), 12–34、DOI 10.1109/tamd.2009.2021702 | 未照合（有料） | ① Crossref・OpenAlex → closed。② Semantic Scholar → OA の PDF 無し。③ Europe PMC → 引けなかった（503）。④ 代わりに同じ著者の日本語の OA の書き物（21・22）を読んだ。著者のサイトの Wayback は試していない |
| Tani, J. 1998 の Journal of Consciousness Studies 5(5-6) の誌の版 | 未照合（有料） | ① Crossref・OpenAlex → 候補無し。② Semantic Scholar → OA の PDF 無し。③ Internet Archive → 該当無し。④ 著者の理研の頁の Wayback → 同じ論の技術報告（著者稿）があり、18 として読んだ。誌の版の文と同じかは未確認 |
| Bach, J. 2018「The Cortical Conductor Theory」（Springer） | 未照合（有料） | OpenAlex で閉じた版だけ。philpapers に白書があると OpenAlex に出たが、上げた人を確かめておらず読んでいない。同じ著者の 2019 年の OA の論（13）を読んだ |
| 横矢 2008「自己モデルの投影に基づくロボットによる他者発見と動作模倣」ヒューマンインタフェース学会論文誌 10(1) | 未照合（書誌だけ） | 候補に挙げたが取りに行っていない（時間の都合） |
| Friston ほか 2012 の「recursions…plus one」の文 | 二次資料のみ | Limanowski & Blankenburg 2013（7）の中の引用で読んだだけ。原典は取りに行っていない |

---

## 一覧

| # | 著者 年 | 照合の状態 | 実装か理論か | 見る者の置き場所 | 後退の止め方 |
|---|---|---|---|---|---|
| 1 | Bongard, Zykov, Lipson 2006 | 本文照合済 | 実装（ロボット） | 独立した見張りの仕組み（候補の模型の組と食い違いの測り） | 模型どうしの食い違いを、確かめの代わりの目安にする |
| 2 | Kwiatkowski, Lipson 2019 | 本文照合済 | 実装（ロボット） | 層の中の状態（予測と感覚の差） | — |
| 3 | Kwiatkowski ほか 2022 | 本文照合済 | 実装に基づく論 | 置いていない | — |
| 4 | Chen ほか 2022 | 本文照合済（arXiv の版） | 実装（ロボット） | 模型の外（信念の画を見る人） | — |
| 5 | Lanillos, Pages, Cheng 2020 | 本文照合済（arXiv の版） | 実装（ロボット） | 層の中の状態（予測誤差から計る値） | — |
| 6 | Friston 2018 | 本文照合済 | 理論 | 層の中の状態（階層の上の層） | 上には下の統計だけが届く |
| 7 | Limanowski, Blankenburg 2013 | 本文照合済 | 理論 | 模型の外の値（表されない最上位） | 透明さと、最上位に表す節を置かないこと |
| 8 | Apps, Tsakiris 2014 | 本文照合済（受理稿） | 理論 | 置いていない | — |
| 9 | Hohwy, Michael 2017 | 本文照合済（著者稿） | 理論 | 層の中の状態（推論する系） | 他者との正の帰還の輪（悪くない循環） |
| 10 | Sun, Zhang, Mathews 2006 | 本文照合済 | 実装（模擬） | 独立した見張りの仕組み（MCS。別とも一つとも） | 一段で止め、前もって学ばせる |
| 11 | Cox, Raja 2007（草稿） | 本文照合済（草稿） | 理論 | 独立した見張りの仕組み（メタの層） | —（図が三段で止まる） |
| 12 | Cox ほか 2016（MIDCA） | 本文照合済 | 実装 | 独立した見張りの仕組み（上の輪） | 輪を二つで止める |
| 13 | Bach 2019 | 本文照合済 | 理論 | 層の中の状態（模擬の中の部品・乗客） | 反省の意識を記憶された模型とする |
| 14 | Gabora, Bach 2024 | 本文照合済（arXiv） | 理論 | 置いていない | — |
| 15 | Butlin, Long ほか 2023 | 本文照合済（arXiv） | 理論の報告 | 独立した見張りの仕組み（HOT-2） | — |
| 16 | Binder ほか 2024 | 本文照合済（arXiv） | 実装（実験） | 置いていない（ふるまいで測る） | — |
| 17 | Lindsey 2025 | 本文照合済（HTML） | 実装（実験） | 置いていない（多くの狭い回路） | — |
| 18 | Tani 1998（技術報告） | 本文照合済（著者稿） | 実装と解釈 | 置いていない（上の小人を除く・内部観測者） | 上から見る者を初めから置かない |
| 19 | 谷 1999 | 本文照合済 | 実装と解釈 | 置いていない（相互作用に立ち現れる） | 見る者を実体として書かない |
| 20 | 長井 2023 | 本文照合済 | 総説 | 置いていない | — |
| 21 | 浅田 2019 | 本文照合済 | 理論（作業仮説） | 置いていない | — |
| 22 | 浅田 2010 | 本文照合済 | 展望 | 置いていない | — |
| — | Cox 2005 | 未照合（確認画面） | — | — | — |
| — | Cox, Raja 2011 | 未照合（書籍） | — | — | — |
| — | Asada ほか 2009 | 未照合（有料） | — | — | — |
| — | Tani 1998 の誌の版 | 未照合（有料） | — | — | — |
| — | Bach 2018 Cortical Conductor | 未照合（有料） | — | — | — |
| — | 横矢 2008 | 未照合（書誌だけ） | — | — | — |
| — | Friston ほか 2012 | 二次資料のみ | — | — | — |

読み：後退の止め方をはっきり書いたのは 1・6・7・9・10・12・13・18・19 の九つ。その形は、見る者を一段で止める（10・11・12）、見る者を表さない（7・19）、見る者を上に積まない（18）、他者との輪にする（9）、食い違いを目安にする（1）に分かれる。実装の多く（2・3・5・16・17）は、後退を問いとして立てていない。
