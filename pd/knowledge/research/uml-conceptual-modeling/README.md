# UML で現実の社会・心・概念を書くときのやり方（調べの記録・2026-12-19）

公開のページではない。調べの記録。作成：Claude（Opus 5.5）。読者に指さない。

## 問い

コンピュータの言語では書きにくい現実の社会（人・関係・心・組織・概念）を UML で書くとき、どんなやり方が勧められ、何が戒められているか。あわせて、このサイトの UML の当て方（設計書 `site-about/DESIGN-page-kinds.md` §8・印 `<!--UML:…-->`・公開ページ「UML で見る」）を、そのやり方と照らす。

## 今のところの答え（Claude の整理）

- UML の仕様は、モデルが何かのモデルであることと、要素の意味（分類子は個体の集まりを述べる・汎化は実例の包含・関連は実例どうしのリンク・制約は真偽で評価する条件）を定める。現実のどの物を個体と見るか、種類をどう切るかは定めない（§1）。
- その空きを埋めるやり方は、三つの流れにまとまる：実務の概念モデル（視点を分ける・目的に要る所だけ描く）、存在論に基づく概念モデル（種類の種類を分ける・型と実例を分ける）、語彙の標準（語と概念を分ける・階層を推移で読まない）（§2〜§4）。三つは、関係を物として持つかで割れる（§5 の末尾）。
- このサイトの印は、語の言われ方・読み方を書いているのに、意味の定まった UML の要素（汎化・関連・制約・操作・実現）の名で書いている所が多い。混乱は 11 の型と、uml-2 の受け持ちの 1 つに分けた（§6）。直す案は 13（§7）。

## 読み方の約束

- 照合の状態の語は `docs/rules/sources.md` §3-7 にそろえる：本文照合済・抜粋のみ本文照合済・未照合（書籍／有料／確認画面）・書誌のみ確認。
- 頁は印刷の頁。HTML の文書は節の名か番号で示す。引用は写しの本文からそのまま（40 語以下）。
- 原典の写しは本体の checkout の `pd/knowledge/raw/`（git の外）に置いた。台帳 `pd/knowledge/raw/manifest.md` に P-099〜P-110 を足した。
- repo の行番号は、この記録を書いた時の枝（`4dfce2438`）のもの。

---

## §1 UML の仕様が言うこと・言わないこと

出典：Object Management Group. *OMG Unified Modeling Language (OMG UML), Version 2.5.1*. formal/2017-12-05, December 2017. https://www.omg.org/spec/UML/2.5.1/PDF 。台帳 P-098。状態：本文照合済。

| 節・頁 | 仕様の文（抜き書き） | ここで要る読み |
|---|---|---|
| §1 Scope p.1 | "tools for analysis, design, and implementation of software-based systems as well as for modeling business and similar processes." | 対象はソフトウェアの系と、業務とそれに似た過程。社会や心を書くことを禁じてはいないが、そのための意味は持たない。 |
| §6.3.1 p.12 | "A model is always a model of something… from a certain point of view and for a certain purpose." | 何の、どの視点の、何のためのモデルかを、使い手が決める。 |
| §6.3.1 p.12 | "A classifier describes a set of objects. An object is an individual with a state…" | クラスは個体の集まりを述べる。語の意味や言われ方の集まりではない。 |
| §6.3.1 p.12 | "UML models do not contain objects… such individuals are part of the domain being modeled." | 個体はモデルの外の、描かれる領域にある。どれを個体と見るかは言わない。 |
| §9.2.3.2 p.100 | "An instance of a Classifier is also an (indirect) instance of each of its generalizations." | 汎化は実例の包含。下位の実例は、そのまま上位の実例。 |
| §9.7.3 p.119–120 | isCovering・isDisjoint。既定は {incomplete, overlapping}。powertype は、実例が下位のクラスになるクラス。 | 下位の組は、実例の集まりの分け方。 |
| §11.5.3.1 p.198 | "An Association specifies a semantic relationship that can occur between typed instances." | 関連は実例どうしのリンクの型。文書が別の文書を指すことではない。 |
| §7.6.3 p.36 | Constraint は Boolean の ValueSpecification。偽なら "the realization of the model … is not valid." | 制約は、モデルが実現したときに真偽を問える条件。 |
| §7.7.3.1 p.38 | "A Dependency implies that the semantics of the clients are not complete without the suppliers… not in terms of their instances." | 依存は、モデルの要素どうしの、意味の上の頼り。実例の話ではない。«区別» を Dependency に付けるのは、この読みの範囲で無理が小さい。 |
| §9.6.3.1 p.116 | "An Operation may be directly invoked on instances of its featuringClassifiers." | 操作は、そのクラスの実例に対して呼ぶ振る舞い。行う者が要る。 |
| §10.4.3.1 p.171 | Interface は公開の機能と義務の契約。実現する BehavioredClassifier がその窓口を示す。 | 実現（Realization）は、振る舞いを持つものが契約を満たすこと。 |
| §9.8.3 p.127 | InstanceSpecification は、実例があることを表し、その全部か一部を述べる。 | 「同じ型の、時ごとの姿」を並べる道具ではない。 |
| §12.2.3.1 p.241 | Package は中身の名前の空間。要素を持つ（own）。 | uml-2 の受け持ち（§7 の末尾）。 |
| §15 p.373 | Activity は "organizational modeling for business process engineering" に使える。 | 人が行う手順は Activity で書く道がある。 |

**言わないこと**：UML は、どの現実の物を個体とするか、型の種類（いつも当てはまる型か、関係や時で出入りする型か）、語と概念の区別を言わない。この空きは §2〜§4 の流れが埋める。

---

## §2 実務の概念モデル（Fowler・Daniels・Larman・Evans・Kent）

| 文献 | 状態 | 置き場 |
|---|---|---|
| Fowler, M. (2003). UmlMode; UmlAsSketch. martinfowler.com bliki. https://martinfowler.com/bliki/UmlAsSketch.html | 本文照合済（web） | 著者のサイト |
| Fowler, M. *UML Distilled*, Appendix B "Changes between UML Versions", pp.207–213. https://martinfowler.com/umlsupp/changes.pdf | 付録のみ本文照合済。本文 p.55 は未照合（書籍） | 著者のサイト |
| Daniels, J. (2002). Modeling with a Sense of Purpose. *IEEE Software* 19(1), 8–10. https://martinfowler.com/ieeeSoftware/purpose.pdf | 本文照合済 | 欄の編者のサイト |
| Fowler, M. (1997). Dealing with Roles. https://martinfowler.com/apsupp/roles.pdf | 本文照合済 | 著者のサイト |
| Fowler, M. (1997). Dealing with Properties. https://martinfowler.com/apsupp/properties.pdf | 本文照合済 | 著者のサイト |
| Fowler, M. Organization Structures（Accountability ほか。第 2 版の草稿）. https://martinfowler.com/apsupp/accountability.pdf | 本文照合済（草稿）。1997 年の本は未照合（書籍） | 著者のサイト |
| Evans, E. (2015). *Domain-Driven Design Reference*. CC BY 4.0. https://www.domainlanguage.com/wp-content/uploads/2016/05/DDD_Reference_2015-03.pdf | 本文照合済。2003 年の本は未照合（書籍） | 著者の会社のサイト |
| Larman, C. (2004). *Applying UML and Patterns*, 3rd ed. §1.5–1.6・§16.2・§16.10（InformIT の抜粋） | 抜粋のみ本文照合済。第 9 章は未照合（書籍） | 出版社のサンプル |
| Kent, W. (1978/1998). *Data and Reality*. 抜粋 http://www.bkent.net/Doc/darxrp.htm | 抜粋のみ本文照合済 | 著者のサイト |
| Eriksson, H.-E., & Penker, M. (2000). *Business Modeling with UML*. Wiley. | 未照合（書籍） | — |

要の文：

- Daniels p.8："far greater confusion surrounds the relationship between models of software and models of real-world situations." p.10：図ごとに "what kind of model this is part of and precisely what you're trying to depict" を示す。
- Larman §1.6："It does not superimpose a modeling perspective on these." 概念の視点は "describing things in a situation of the real world or domain of interest." §1.6：クラスの箱には "physical things, abstract concepts, software things, events" が入ってしまう。§16.10：概念の図の汎化は "the superclass is a superset and the subclass is a subset."
- Fowler, Roles p.5：主な OO 言語は "single, static classification" だが、現実の文は "multiple, dynamic classification" を要する。p.19：一つの型の描き方に固執しない。
- Fowler, Properties p.16：属性か対象かの線は "very blurred, and it really depends upon your view of things." p.11：誰がいつ決めたかを持つなら、属性を一つの対象に上げる。
- Fowler, Organization Structures p.3：多種で変わる人と組織の関係は、関係そのものを型つきの対象にする（Accountability）。p.17：要るまで使わない。
- Evans p.vi：モデルは "selected aspects of a domain" の抽象。"context" は語の意味を決める場。p.2：Bounded Context を明示する。p.29：文脈どうしは翻訳でつなぐ。
- Kent, Preface："these are all just maps." Ch.12："Data models are tools. They do not contain in themselves the "true" structure of information." 名詞のある物が箱になりやすい。

---

## §3 存在論に基づく概念モデル（Guizzardi・OntoUML・Atkinson & Kühne・Wand・Evermann）

| 文献 | 状態 | 置き場 |
|---|---|---|
| Guizzardi, G. (2005). *Ontological Foundations for Structural Conceptual Models*. PhD thesis, University of Twente. https://ris.utwente.nl/ws/files/6042428/thesis_Guizzardi.pdf | 本文照合済 | 大学リポジトリ |
| OntoUML specification（Read the Docs, latest, 2026-12-19 に取得）. https://ontouml.readthedocs.io/en/latest/ | 本文照合済（節の名） | 公式の文書サイト |
| Guizzardi, G. ほか (2022). UFO: Unified Foundational Ontology. *Applied Ontology* 17(1), 167–210. DOI 10.3233/AO-210256 | 未照合（確認画面） | — |
| Guizzardi, G. ほか (2015). Towards ontological foundations for conceptual modeling: The UFO story. *Applied Ontology* 10(3–4). DOI 10.3233/AO-150157（頁は要確認） | 未照合（OA の写しが無い） | — |
| Guizzardi, R., Franch, X., Guizzardi, G., & Wieringa, R. (2013). Using a Foundational Ontology to Investigate the Semantics Behind the Concepts of the i* Language. iStar 2013, CEUR Vol-978. https://ris.utwente.nl/ws/files/5294263/Guizzardi13using.pdf | 本文照合済（PDF の頁） | 大学リポジトリ |
| Atkinson, C., & Kühne, T. (2003). Model-Driven Development: A Metamodeling Foundation. *IEEE Software* 20(5), 36–41. 著者稿 https://homepages.ecs.vuw.ac.nz/~tk/publications/papers/mda-foundation.pdf | 本文照合済（著者稿の頁） | 著者のサイト |
| Atkinson, C., & Kühne, T. (2001). The Essence of Multilevel Metamodeling. «UML» 2001, LNCS 2185（編者・頁は要確認）. 著者稿 https://homepages.ecs.vuw.ac.nz/~tk/publications/papers/essence.pdf | 本文照合済（著者稿の頁） | 著者のサイト |
| Wand, Y., Storey, V. C., & Weber, R. (1999). An ontological analysis of the relationship construct in conceptual modeling. *ACM TODS* 24(4), 494–528. DOI 10.1145/331983.331989 | 本文照合済（Wayback の写し） | 出版社の版 |
| Evermann, J. (2003). *Using Design Languages for Conceptual Modelling: The UML Case*. PhD thesis, UBC. | 本文照合済（Wayback の写し） | 大学リポジトリ |
| Evermann & Wand (2005) の二本（RE 10(2)・IEEE TSE 31(1)） | 未照合（有料）。博士論文で代えた | — |

要の文：

- Guizzardi p.107：UML には "no modeling constructs that represent the ontological categories specializing Substantial Universal." 素の class は kind・role・phase を分けない。
- Guizzardi p.102–104：Student のような型は、同じ個体が出入りする反剛性の型。role は外との関係で決まり、phase は内の性質で決まる。Postulate 4.3（p.103）：剛性の型を反剛性の型の下に置かない。
- Guizzardi p.213：思い・技能・信念・意図は、担い手に依存する mode。p.236：雇用・婚姻・約束は、両者を仲立ちする relator。p.258–260：UML の関連クラスは "construct overload"。
- OntoUML「Motivation」：構文として正しい図でも "the difference between an object and a relationship, or between an entity type and its instances" を隠せる。「Relationship between OntoUML and UML Class Diagrams」：領域の型と関係を "describe" し、ソフトウェアのクラスを "prescribe" しない。「Multi-Level Theory」：型の型の性質を個体に付けない。
- R. Guizzardi ほか 2013 PDF p.3：意図は行為者の心の状態で、目的はその命題の中身。目的をタスクや資源に分解できない。
- Atkinson & Kühne 2003 著者稿 p.4：言語の実例化（この箱は UML の Class）と、領域の実例化（Lassie は Collie）を分ける。p.6："it does not make sense to say that Lassie is a Breed." 型の型を上位クラスにしない。
- Wand ほか p.509：規則 1 "Things are represented only as instances." p.510：関係を物に上げない。出来事を物にしない。いずれも "conceptual (domain) modeling" の話で、設計の話ではない。p.509：規則は "propositions to be tested empirically."
- Evermann p.9：OO の構文は業務の領域では "possess no real-world semantics." p.43：仕事・注文・場所は物ではないので object にしない。p.53：能力は属性にしない。

---

## §4 語彙の標準（SKOS・SBVR・BMM）

| 文献 | 状態 | 置き場 |
|---|---|---|
| Miles, A., & Bechhofer, S. (eds.) (2009). *SKOS Reference*. W3C Recommendation. https://www.w3.org/TR/2009/REC-skos-reference-20090818/ | 本文照合済（節の番号） | W3C |
| Isaac, A., & Summers, E. (eds.) (2009). *SKOS Primer*. W3C Working Group Note. https://www.w3.org/TR/2009/NOTE-skos-primer-20090818/ | 本文照合済（節の番号） | W3C |
| OMG. *SBVR* 1.5, formal/19-10-02 (2019). | 書誌のみ確認（確認画面） | — |
| OMG. *BMM* 1.3, formal/15-05-19 (2015). | 書誌のみ確認（確認画面） | — |

要の文：

- SKOS Reference §1.3："SKOS is not a formal knowledge representation language." 階層や関連は "cannot be reliably interpreted as either formal axioms or facts about the world."
- §3.1：概念は "an idea or notion; a unit of thought."、その切り方は主観による。§3.5.1：SKOS の概念と OWL のクラスを同じとは言わない。
- §8.6.6："skos:broader is not a transitive property." §8.1：related は、どちらも他方より一般ではない、つながり。
- §5.1：優先の名・別名・隠れた名を分ける。
- Primer §2.1：概念は "independent of the terms used to label them." §2.3.1：基本の SKOS は "instance-class and part-whole relationships" を区別しない。§4.7：総称・部分と全体・個体とクラスを分ける。§2.4：definition は意味の全部、scopeNote は使い方の範囲。

---

## §5 やり方の行（勧めと戒め）

行は一つのやり方。出典は代表で、全部ではない。

| # | やり方 | 勧め | 戒め | 出典 |
|---|---|---|---|---|
| R1 | 何の領域の、どの視点のモデルかを先に決める | 図ごとに視点（概念・仕様・実装）と描く物を書く | ソフトウェアのモデルと現実のモデルを取り違える | UML §6.3.1 p.12・Daniels p.8, p.10・Larman §1.6・Evermann p.9 |
| R2 | 語と概念と物を分ける | 語は名（label）、概念は思考の単位、物は領域の個体 | 名詞があるから箱にする | SKOS Primer §2.1・SKOS Ref §5.1・Kent Ch.12・Atkinson & Kühne 2003 p.5 |
| R3 | 汎化は実例の包含としてだけ使う | 下位のどの実例も上位の実例か、で確かめる | 継承・言い方の並び・部分と全体を汎化で書く | UML §9.2.3.2 p.100・Larman §16.10・Guizzardi p.101・SKOS Primer §2.3.1 |
| R4 | 型と実例を分ける。型の型は上位にしない | 個体は InstanceSpecification、型の型は powertype か別の段 | 「Lassie は Breed」と書く。個体を下位クラスにする | Atkinson & Kühne 2003 p.4, p.6・OntoUML Multi-Level・UML §9.7.3 |
| R5 | 型の種類を分ける（kind・role・phase） | 関係で出入りする型は role、時で変わる型は phase | 剛性の型を反剛性の型の下に置く。単一・静的な分類だけで書く | Guizzardi p.102–104・Fowler Roles p.5・OntoUML Rigidity |
| R6 | 社会の関係を描く | 婚姻・雇用・約束は relator（関係を仲立ちする物）として描く | 関連クラス一つに二つの意味を負わせる | Guizzardi p.236, p.258–260・OntoUML «relator»・Fowler Organization Structures p.3 |
| R6' | 同じ所の、逆の勧め | 関係は相互の性質。関連と関連クラスの属性で描き、物にしない | 関係・出来事を物に上げる | Wand ほか p.510・Evermann p.46 |
| R7 | 心のものを描く | 信念・意図・技能は担い手に依存する mode | 目的を物にしてタスクに分解する。能力を属性にする | Guizzardi p.213・OntoUML Aspects・R. Guizzardi 2013 p.3・Evermann p.53 |
| R8 | 属性と対象の線は見方で引く | 誰がいつ決めたかを持つなら対象に上げる | 何でも入る汎用の属性に逃げる | Fowler Properties p.11, p.16 |
| R9 | 階層と関連を分ける | broader と related を混ぜない | broader を推移で辿って推論する | SKOS Ref §8.1, §8.6.6 |
| R10 | 定義と注を分ける | definition は意味の全部、scopeNote は使い方の範囲 | 注を世界の事実として読む | SKOS Primer §2.4・SKOS Ref §1.3 |
| R11 | 語の意味は文脈で決まる | 文脈（Bounded Context）を明示し、文脈どうしは翻訳でつなぐ | 一つの統一モデルを無理に作る | Evans p.vi, p.2, p.29・SKOS Ref §10.1 |
| R12 | 全部を描かない | 関心のある状況に要る所だけ描く | 網羅しようとして読めなくなる | Fowler UmlAsSketch・Daniels p.8・Fowler Organization Structures p.8 |
| R13 | 地図と土地を分ける | モデルは道具で、選んだ一面 | 記法に合わない現実を些末として捨てる | Kent Preface, Ch.12・Evans p.vi |
| R14 | 人が行う手順は Activity で | 業務の過程は Activity で描ける | 行う者のいない操作をクラスに付ける | UML §15 p.373, §9.6.3.1 p.116 |

**割れている所**：R6 と R6'。Fowler と Guizzardi は関係を物（対象・relator）として持つことを勧め、Wand–Storey–Weber と Evermann は現実の記述としてはこれを禁じる。どちらも、関係の線一本では足りないことは一致する。

---

## §6 この repo の混乱の型

印の数（pd・cs・as・ks の md を grep。2026-12-19）：assoc 240・class 92・constraint 200・distinct 69・general 18・genset 61・instance 9。

| 型 | 中身 | repo の行（例） | 当たるやり方 |
|---|---|---|---|
| T1 | 何の領域のモデルかが決まっていない。語の言われ方の網なのに、個体の集まりのクラスと書く | `site-about/DESIGN-page-kinds.md:53`（「論の概念のモデル。一つの概念が一つのクラス」）・:718 | R1・R2 |
| T2 | 下位の組（genset）を、言い方・出典・分野の並びに使う。下位は上位の実例の部分集合でない | `trust/READER-trust.md:45`・`time/READER-time.md:63`・`plan/READER-plan.md:50`・`project-management/READER-project-management.md:48`・設計書 :724・:751 | R3・R11 |
| T3 | 個体（一つの経典・一つの言語・一つの定理）をクラスにし、汎化で「〜の一つ」を書く | `heart-sutra/READER-heart-sutra.md:19-20`（般若心経 general 般若経）・`uml/READER-uml.md:17,21`・`dita/READER-dita.md:16,21`・`c4-model/READER-c4-model.md:16,20`・`enneagram/READER-enneagram.md:15,341`・euler-formula:21・fundamental-theorem-of-algebra:21・einstein-rosen-bridge:18 | R4 |
| T4 | ページの題・問いをクラスの名にする | `emotion/READER-emotion-history.md:24`（「感情は、どう言われてきたか」）・`life-drivers/READER-life-drivers.md:27`・`love-driven-dev/READER-ldd-viewpoints.md:16`・inseparable-abilities:31・euler-unfolded:14・fundamental-theorem-of-algebra-analogy:17 | R2 |
| T5 | 関連を「本文が指す・つながりがある」に使う。実例どうしのリンクでない | 設計書 :755・`trust/READER-trust.md:731-733`。関連の相手が class の名でないのが 102 本（12-18 の作業） | R9・R6 |
| T6 | 制約を「〜と読まない」という読み方の注意に使う。真偽を問える条件でない | 設計書 :750・`trust/READER-trust.md:36`。200 件 | R10 |
| T7 | 属性に定義・主張を入れ、記述の種類（確かさ）を属性の印にする | `psychological-safety/READER-psychological-safety.md:39`・`falling/READER-falling.md:16-20`・設計書 :747 | R8・R10・R7 |
| T8 | やり方を、概念のクラスの操作にする。行う者がいない | 設計書 :761・`psyche-effectuation/READER-psyche-effectuation.md:70`・`via-vulnerability/READER-vulnerability-questions.md:19` | R14・R7 |
| T9 | 記録で、同じ物の時ごとの姿を別々の実例として並べる。影響を受けた本は役（role）を負う個体 | 設計書 :782・`love-trajectory/READER-love-trajectory.md:42`・to-james:24・influences-management:5 | R5・R4 |
| T10 | 一つの図・一つの設計で、視点（概念・仕様・実装）を混ぜる | 設計書 :53（概念のモデルと組み立ての両方）・:718（«manifest»）・`site-about/READER-site-uml.md` の組み立てのクラス図（原稿・script・ページ・ナレッジタイプ・読み物・英語版が一枚。英語版は汎化と «Trace» の両方） | R1 |
| T11 | Interface と Realization を「見方の約束と、それを満たす行」に使う。満たす者は振る舞いを持たない | 設計書 :780・site-uml:46・site-dita:45・site-c4:56・mintzberg-schools:21 ほか 11 枚 | R1・R14 |
| T12 | Package（目次）の持ち主 | uml-2 の受け持ち（§7 の末尾） | — |

足す見込み：公開ページ「UML で見る」（`site-about/READER-site-uml.md:53,55`）は「このサイトが足した印は «区別» と記述の種類だけ」と書く。実際には、標準の要素（汎化・関連・制約・操作・実現）に、このサイトだけの意味を負わせている。印を足していなくても、意味を足している。設計書 :687 の「要素の名は借りたもの」の断りは、設計書の中にだけある。

---

## §7 直す案

判断のページで「直す／確かめてから／直さない」を選んでもらう。選ばれるまで、この記録と台帳の外の repo のファイルは変えない。

| 案 | 中身 | 型 | 大きさ |
|---|---|---|---|
| P1 | 何のモデルかを一文で決める。「語と概念の網（SKOS に近い）」か「世界の現象の概念モデル」か。決めた側で、ほかの案の向きが決まる | T1・T10 | 大 |
| P2 | genset「言い方」を下位クラスでなく、定義・言い方の並び（SKOS の definition・altLabel、DDD の文脈ごとの意味）として書く | T2 | 大 |
| P3 | 個体の概念の general を、実例（instanceOf）に直す。般若心経は般若経の一つの実例 | T3 | 中 |
| P4 | 題・問いのクラスの名を、概念の名にする | T4 | 小 |
| P5 | assoc を UML の Association と言わず、「related（つながり）」と名乗り直す | T5 | 大 |
| P6 | constraint「〜と読まない」を、Comment か scopeNote（使い方の注）にする | T6 | 中 |
| P7 | 属性の定義と記述の種類を、Comment か definition にする | T7 | 中 |
| P8 | やり方の操作の持ち主を、行う者（役）にするか、Activity にする | T8 | 中 |
| P9 | 記録の instances を、同じ物の phase（時の相）か状態として書く | T9 | 中 |
| P10 | 図ごとに視点（概念・組み立て）を一行で書き、一枚に混ぜない | T10 | 中 |
| P11 | Interface・Realization の読みを「たとえ」と明記するか、外す | T11 | 中 |
| P12 | 公開ページの「足した印は二つだけ」の文を直し、標準の要素にこのサイトの意味を負わせた所を挙げる | 足す見込み | 小 |
| P13 | OntoUML の印（kind・role・phase・relator・mode）を入れるか | T3・T8・T9 | 大 |

大きい案の上から三つ：P1（何のモデルかを決める）・P2（言い方の genset をやめる）・P3（個体と型を分ける）。P1 が決まらないと、P2・P5・P6・P7 の向きは決まらない。

**uml-2 とぶつかる所**：uml-2 の commit `8f62c697c`・`e64b0e562`・`defbae094`（develop にある）は、設計書 §8.3 に「目次の読み方：Package」を足した。サイト全体を一つの Model とし、それがページも目次も持つ。目次は ElementImport で中身を取り込み、入れ子にしない。持ち主と入れ子は pjdhiro が 2026-12-19 に決めた。残りは「詰め中」。設計書 :687 の「要素の名は借りたもの」の断りにも、目次の Package だけは UML の定義に合わせて読む、という例外が入った。ぶつかるのは三つ。

1. P1・P10：一つの Model がページ（組み立ての物）と概念（論の物）を両方持つ。持ち主の決めは戻さない。P10 は、その Model の中で図ごとに視点を書く案として出す。
2. T12：Package の中身の読み方（リストと説明の分け方など）は uml-2 の「詰め中」。この記録は名指しだけにする。
3. P12：目次の Package が UML の定義どおりに読む例外になったので、「借りた名」と「定義どおりの名」が設計書の中で混ざり始めた。P12 の直しは、この境目をどう見せるかと一緒に決めることになる。

---

## §8 未照合の一覧と、保存を頼む表

| 文献 | わけ | 頼み |
|---|---|---|
| OMG SBVR 1.5 formal/19-10-02 | www.omg.org の確認画面 | ブラウザで https://www.omg.org/spec/SBVR/1.5/PDF を保存し、`pd/knowledge/raw/omg-2019-sbvr-1.5.pdf` に置く |
| OMG SBVR 1.5 Annex K formal/19-10-10 | 同じ | 同じ仕様の一覧から保存し、`pd/knowledge/raw/omg-2019-sbvr-1.5-annex-k.pdf` に置く |
| OMG BMM 1.3 formal/15-05-19 | 同じ | https://www.omg.org/spec/BMM/1.3/PDF を保存し、`pd/knowledge/raw/omg-2015-bmm-1.3.pdf` に置く |
| Guizzardi ほか 2022 UFO | 確認画面・証明書の誤り（5 経路） | 当面は OntoUML 仕様書で代える |
| Guizzardi ほか 2015 UFO story | OA の写しが無い | 同じ |
| Evermann & Wand 2005 の二本 | 有料 | 博士論文で代えた |
| Fowler *Analysis Patterns*（1997）・*UML Distilled* 本文・Larman 第 9 章・Eriksson & Penker・Evans（2003） | 書籍 | 手元に本があれば頁を照らす |

---

## §9 網からモデルへ、段階的に移れるか（不二の点検・2026-12-19）

向き：語と概念の網（SKOS に近い）から、世界の現象のモデル（OntoUML に近い）へ、順に移る。気がかりは、不二（二つが見分けられるのに切り離せない）の扱いで、網とモデルのあいだに断絶が起きないか。

### 点検の物差し

不二のページ（`nondual/READER-nondual.md`）が置いた形を、三つの言い方にした。

1. 二つは見分けられる（区別は残る）。
2. 二つは切り離せない。片方だけを取り出せない（「それぞれはそれぞれの構成要素として一つ」）。
3. 二つと、間に立つ一つのまとまり（渦）は、ほとんど同時で、順に起きる段とは限らない。

### 移る先の構文ごとの結果

| 構文 | 出典 | 不二と | わけ |
|---|---|---|---|
| UML の汎化の組 | UML §9.7.3 p.119–120 | 合う | 既定は {incomplete, overlapping}。一つの物が両方の下位に入ってよい |
| SKOS の related・broader | SKOS Ref §8.1・§8.6.6 | 合う | related は対称で、どちらも他方より一般でない。形式の意味を持たない |
| 一つの物は、ちょうど一つの種類に属す | Guizzardi p.100 Postulate 4.2："must instantiate exactly one CM-Type representing an ultimate Substance Sortal." | ぶつかる | 地衣（藻と菌の共同の体）、紙の表と裏を、どの一つの種類に入れるかを迫る |
| 物（substantial）は、ほかに依存せずにある | OntoUML「Substantials」："does not depend on any other entity in order to exist." | ぶつかる | 2 の「切り離せない」を、物どうしの間で書く構文が無い |
| 依存・部分は一方向 | OntoUML の «mediation»・«characterization»（asymmetric）、Parthood（irreflexivity, asymmetry） | ぶつかる | 互いが互いの形をつくる（盃と顔）を、片向きの線でしか書けない |
| phase は、互いに素で漏れの無い組に置く | OntoUML «phase» の Constraints："must be defined in a partition, i.e., a disjoint and complete generalization set"・Guizzardi p.109 | ぶつかる | 縁と渦、動と静を phase にすると、時の前後で切り分ける読みになる。3 に逆らう |
| relator（関係を仲立ちする物） | OntoUML «relator»・Guizzardi p.236 | 半分合う | 間に立つ一つのまとまりを物として持てる。ただし relator が二つに依存するだけで、二つは relator に依存しない |
| 関係を物にしない | Wand ほか p.510・Evermann p.46 | ぶつかる | 渦（間に立つまとまり）を物として持てない |

### 判定

段階的に移れる。条件は一つ：モデルは網の上に足す層にして、網を置き換えない。

- 網の層（今の印と SKOS に近い読み）は、どのページにも残す。不二の対は、この層にだけ置く。
- モデルの層は、個体がはっきりした物（本・人・ページ・記録）から足す。種類の一意・一方向の依存・互いに素な phase を求める構文は、不二の対に当てない。
- 断絶が起きるのは、不二の対にモデルの層の構文を当てた所。そこは網に戻す、と決めておけば、移る途中で止まっても、網のままで読める。

### LLM にとっての気がかり（Claude の見立て。確かめていない）

モデルの層の構文（種類・互いに素・phase）は、「A ではなく B」の排他の読みを誘うかもしれない。網の層を残し、モデルの層の印に「一つの視点」の断り（記述の種類 «視点の論理» など）を添えると、その読みを抑えられるかもしれない。確かめるには、印を読ませた LLM の要約を、移る前と後で比べる。

### 小さく始める試しの候補

- 試し 1：般若心経のページ。経典は一つの物（本文）なので、モデルの層で「般若経の一つ」（実例）と書ける。中身の「色と空」は不二の対なので、網の層に残す。二つの層が一枚で並ぶかを見る。
  - 作った（2026-12-19）：印 `individual 般若経 | …` を足し、真ん中の箱を実例「般若心経 : 般若経」に、つながりと空の読みの並びを網の層に描いた（設計書 §8.5 に 🚧 試しの一行）。pjdhiro の判定はしっくりくる。
- 試し 2：影響を受けた本のページ（influences-management・influences-psychology）。本は一つの物で、「影響を与えた本」は役（role）。不二の対を含まない。
  - 作った（2026-12-19）：influences-management の一枚だけ。印を `instances 影響を受けた本 | 上から読む順 | 本 | pjdhiro が影響を受けてきた` にし、図の頭に «role» 影響を受けた本 → «kind» 本 の汎化と、役を決める関わりを描いた。一冊ずつは本の実例。分野の組は網の層（下位クラスではない）。関わりの文はページの冒頭の文から取った。influences-psychology の「論」は、一つと数えられる物かが分からないので入れていない。
  - 直した（2026-12-19）：頭の段（«role» → «kind»）は、本の一種であることが題から明らかで、人が読むものにならない（pjdhiro）。図からは外し、印の欄・図のプロパティ（LLM が読む）・uml-model.json にだけ残した。図は試しの前と同じに戻った。

どちらも、設計書 §8 の印の決まり（class・general・instance）に手を入れることになる。uml-2 が §8.3 を直している最中なので、§8 を触る時期は uml-2 と合わせる。

### 戻せる形に保つ（2026-12-19 に決めた進め方）

試しは develop で進め、いつでも試しの前に戻せる形に保つ。

- 試しは一枚ずつ、一つの commit にする。仕組み（印・描き方）と、そのページの直しを同じ commit に入れる。
- 試しの commit は、下の表に一行ずつ足す。戻すときは、表の下から順に `git revert <commit>` を回し、`python3 pd/scripts/build-reader-lp.py` で図とページを作り直す。表の commit は、ほかの直しを含まないので、戻してもほかのページは変わらない。
- 試しの印 `individual` を使うページは、表に載ったページだけにする。広げる前に、表と判定を見る。
- 試し 1 は、develop の cc34d8dc6 の上で `git revert --no-commit ce2b3c75e` を当て、ぶつかりなく戻り、作り直しと check-uml-marks.py が通ることを確かめた（2026-12-19。確かめたあと取り消した）。
- main には、ほかの直しと一緒に出ることがある。出たあとでも、develop で revert して送り直せば戻る。

| 試し | commit | 触ったもの | 判定 |
|---|---|---|---|
| 1 般若心経 | ce2b3c75e | 印 `individual`（uml_class_marks.py・uml_form_marks.py・uml_model.py）・設計書 §8.5 の一行・般若心経の正本・図・図の説明 | しっくりくる（pjdhiro・2026-12-19） |
| 2 影響を受けた経営学 | 9e74f9371 | instances の印の三つ目・四つ目の欄（種類・関わり。uml_form_marks.py・uml_class_marks.py の欄の数・uml_model.py）・設計書 §8.7 の一行・influences-management の正本・図・図の説明。頭の段は 737a30ff0 で外した（戻すときは 737a30ff0、9e74f9371 の順） | 頭の段を外した形で、しっくりくる（pjdhiro・2026-12-19） |
| 3 UML | 475f4db6c | 印 `individual`（一般の語「モデルの言語」を、UML が属す種類として描く）・設計書 §8.5 の一行の数・UML の正本・図・図の説明（図に無い制約の注の句も外した） | しっくりくる（pjdhiro・2026-12-19） |
| 4 DITA | 882fa2e5c | 印 `individual`（一般の語「文書の仕組み」を、DITA が属す種類として描く）・設計書 §8.5 の一行の数・DITA の正本・図・図の説明（図に無い制約の注の句も外した） | しっくりくる（pjdhiro・2026-12-20） |
| 5 C4 モデル | d02506d1c | 印 `individual`（一般の語「設計の図の描き方」を、C4 モデルが属す種類として描く）・設計書 §8.5 の一行の数・C4 モデルの正本・図・図の説明（図に無い制約の注の句も外した） | しっくりくる（pjdhiro・2026-12-20） |
| 6 脆弱性を見つめる問い | 660e37576 | 行う人の欄と印 `on`（P8・T8。uml_practice_marks.py・uml_class_marks.py の欄の数・uml_form_marks.py・uml_model.py・check-uml-marks.py）・設計書 §8.6 の一行・やり方の正本・図・図の説明 | しっくりくる（pjdhiro・2026-12-23） |
| 7 創造の現状分析フレームワーク（やり方） | 0e7530dc4 | 動きの印 `flow`・`out`（R14。uml_practice_marks.py・uml_class_marks.py の欄の数・uml_form_marks.py・uml_model.py・check-uml-marks.py）・設計書 §8.6 の一行・やり方の正本・図・図の説明 | 一旦この形で進む。直す所はあとで出る見込み（pjdhiro・2026-12-23） |
| 8 感情処理 | 5d19c66aa | 全体と部分の印 `part`（uml_class_marks.py・uml_form_marks.py・uml_model.py・check-uml-marks.py）・設計書 §8.4 と §8.5・感情処理の正本（「〜の段」の関連 8 本を部分に移す）・図・図の説明 | 一旦この形で進む（pjdhiro・2026-12-23） |
| 8 の続き 部分の側の 8 枚 | f20fb7a22・6971e6940 | 部分の側の図に、全体の箱とひし形を描く（印は全体の側にだけ置き、道具が逆から引く）。関連の印 6 本と、置き所を二度言う性質を外した | しっくりくる（pjdhiro・2026-12-23） |
| 9 心の現状分析手法 | 4667d841c・d9a1253dd | 章を操作として読む形と、やり方のページ自身がクラスを形にする三つ目の欄「このページ」（uml_practice_marks.py・uml_class_marks.py・uml_form_marks.py・uml_model.py・check-uml-marks.py）・設計書 §8.6 の二行・やり方の正本・図・図の説明。重ねて使う見方も、便宜上、章の順に番号を付ける | しっくりくる（pjdhiro・2026-12-23） |
| 10 AI 壁打ちで自己分析 | f9be488d4 | 章の並びが行う順でないページの四つ目の欄「順なし」（uml_practice_marks.py・uml_class_marks.py・uml_form_marks.py・uml_model.py）・設計書 §8.6 の一行・やり方の正本・図・図の説明。決まりを書く章（結論を急がず、線を引くのは本人）は、操作に入れない | しっくりくる（pjdhiro・2026-12-23） |
| 11 AI 壁打ちを調査に使う | 2f62abbe1 | 章の中の小見出しを操作として読む形（uml_practice_marks.py）・設計書 §8.6 の一行・やり方の正本・図・図の説明。章の題が問いで、中の小見出しが操作を書いている章に使う | しっくりくる（pjdhiro・2026-12-23） |
| 12 AI協働の進め方 | 95a323071 | 行う人が二人のページ（人の形を二つ並べる。uml_practice_marks.py）・設計書 §8.6 の一行・やり方の正本・図・図の説明。どの操作を誰が行うかは、本文で決まらないものがあるので線で分けない | しっくりくる（pjdhiro・2026-12-23） |
| 13 プロジェクトの進め方をデザインする | 8fecdbf96 から 98c5e0425 まで | 一つの操作の向ける先をいくつも並べる形・本文のリンクも関連に読む五つ目の欄（uml_practice_marks.py・uml_class_marks.py・uml_model.py）・本文から概念ページへのリンク 6 枚。はじめは関連が 1 枚しか出ず、本文のリンクを黙って落としていた | しっくりくる（pjdhiro・2026-12-23） |
| 14 進め方のデザインの概略版とフル版 | a7c756ad1 | 印 `system` から、リンクをたどる階層でサイト全体を描くフル版（uml_system_map.py）・つながりの落ちを止める検査（check-uml-marks.py の 13 と 14）・設計書 §8.6 の二行 | しっくりくる（pjdhiro・2026-12-23） |
| 15 試し 10〜12 の三枚に、本文が指すページを出す | 0ee5ff23d | 三枚の五つ目の欄を「本文のリンク」に替え、概念ページのある語にリンク 8 本を足し、別の意味の語を `nolink` の印に書いた | しっくりくる（pjdhiro・2026-12-23） |
| 16 メンバーの自我の発達段階から、進め方をデザインする | dbf62a636 | 三つの章を順のある操作として読む・行う人は試し 13 と同じ語・概念ページのある語へのリンク 7 本（表の中だけにあったリンクを本文にも書き、正本と組み立ての図をそろえた） | しっくりくる（pjdhiro・2026-12-23） |
| 17 Love駆動開発のやり方の二枚（入力を整える・鍛える・修行する） | ce3f72f90 | 表の形のページでも、五つ目の欄「本文のリンク」で本文のリンクを関連に読む・行う人と向ける先・概念ページのある語へのリンク。関連は 5→37 枚と 3→15 枚 | しっくりくる（pjdhiro・2026-12-23） |
| 18 エフェクチュエーションの知識・AI と理解負債 | 0c87512f7 | 行う人の無かった二枚に、行う人と、操作ごとの向ける先を本文の語で出す | 取り込みを決めた（12-23）。語がしっくりくるかは、個別には確かめていない |
| 19 操作の図の線を、行き先ごとに色分けする | 45e4b3b9b | 行き先の箱と線を同じ色にする（十色を繰り返す） | 直す：数の少ない側に当てる（pjdhiro・2026-12-23） |
| 20 線の色を、数の少ない側に当てる | dfea0afb5 | 操作ごとに一色。操作の行の端に同じ色の印 | 決まりにする（pjdhiro・2026-12-23） |
| 21 色の決まりを、クラス図とフル版にも当てる | 8a819f265・22c2be45c | クラス図は線のまとまりごと、フル版は枝ごとに一色。設計書 §8.6 | フル版は、前の当て方（行き先のページの種類の色）に戻す（pjdhiro・2026-12-23）。クラス図はしっくりくる（pjdhiro・2026-12-23） |
