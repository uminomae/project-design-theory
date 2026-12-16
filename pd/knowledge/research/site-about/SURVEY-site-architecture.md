# 調べのノート：サイトのアーキテクチャの語と標準

「サイトのアーキテクチャ」（READER-site-architecture.md）で使う語と標準を、原典で照らした記録（2026-12-14・付箋 i20261214114437cgr）。状態の語は docs/rules/sources.md の決まり。

| 語 | 出典・URL | 位置 | 状態 |
|---|---|---|---|
| Glue（後の Facade に当たると見る。論文はそう書いていない） | Gamma, Helm, Johnson, Vlissides 1993, ECOOP'93, LNCS 707, DOI 10.1007/3-540-47910-4_21。写し https://courses.cs.duke.edu/fall00/cps108/readings/patterns-orig.pdf （大学の授業ページの写し） | Appendix A, PDF p.13。"Glue defines a single point of access to objects in a subsystem." | 本文照合済（1993 の論文）。本 1994 は未照合（書籍） |
| Class | OMG UML 2.5.1 formal/2017-12-05 https://www.omg.org/spec/UML/2.5.1/PDF | §11.4.1 印刷 p.194 | 本文照合済（画面で読んだ） |
| Interface / InterfaceRealization | 同 | §10.4.3.1 p.171 / §10.5.6.1 p.177 | 本文照合済 |
| Realization の記法 | 同 | §7.7.4 PDF p.80〜81 | 本文照合済 |
| Package | 同 | §12.1 p.241 | 本文照合済 |
| Dependency / Usage «use» | 同 | §7.7.3.1・§7.7.3.2 p.38 | 本文照合済 |
| Profile / Stereotype | 同 | §12.3.1 p.252、§12.4.9.1 p.280、§12.4.9.5 | 本文照合済 |
| Comment（ノート） | 同 | §7.2.3.2・§7.2.4 p.22 | 本文照合済 |
| 標準プロファイル «Document» ほか | 同 | 表 22.1 p.680〜682 | 本文照合済 |
| C4：Software System / Container / Component / 四つの図 / Code は UML クラス図など | https://c4model.com/abstractions ・/abstractions/software-system ・/container ・/component ・/diagrams ・/diagrams/code | 各ページ | 本文照合済 |
| Transaction Script / Domain Model / Service Layer / Front Controller | https://martinfowler.com/eaaCatalog/ の各ページ | カタログの要約。本の本文は未照合（書籍） | 本文照合済（カタログ） |
| aspect・cross-cut | Kiczales ほか 1997 https://www.cs.ubc.ca/~gregor/papers/kiczales-ECOOP1997-AOP.pdf （著者側の写し） | §3, PDF p.8 | 本文照合済。"crosscutting concern" の語は論文に無い |
| Module（情報隠蔽） | Parnas 1972 CACM 15(12), DOI 10.1145/361598.361623。写し https://cse.sc.edu/~mgv/csce330f24/ParnasCriteria.pdf （大学の授業ページ） | 誌面 p.1056 | 本文照合済 |
| Layered architecture | Microsoft Application Architecture Guide 2nd ed. ch.3 | — | 二次資料のみ。使わない |

PDF の頁 ＝ 印刷の頁 ＋ 42（UML 2.5.1）。

## 準拠先の標準（2026-12-14 二回目）

| 名 | URL | 状態 |
|---|---|---|
| ISO/IEC/IEEE 42010:2022 | iso.org/standard/74393.html（確認画面）・IEEE 403 | 未照合（確認画面） |
| 42010 の解説（2011 版の概念モデル） | http://www.iso-architecture.org/42010/cm/ | 要旨照合済。運営者の名は明記なし |
| arc42 v9.1.3 | https://arc42.org/overview ・ https://docs.arc42.org/section-5/ ・ license CC BY-SA 4.0 | 本文照合済。12 節。§8 Crosscutting Concepts |
| C4 notation independent / container の定義 / FAQ（静的 HTML のサーバー側アプリは一つの container・arc42 との対応） | https://c4model.com/diagrams/notation ・ /abstractions/container ・ /faq | 本文照合済 |
| Kruchten 1995 4+1 | https://www.cs.ubc.ca/~gregor/teaching/papers/4+1view-architecture.pdf （UBC 授業ページの写し） | 本文照合済 |
| OASIS DITA 1.3 Part 3 Errata 02 | https://docs.oasis-open.org/dita/dita/v1.3/dita-v1.3-part3-all-inclusive.html | 本文照合済。topic §2.2.1.1・concept §3.10.1.1・task §3.10.2.1・reference §2.7.1.2（topic の節。§3.10.3.1 は要素の節で、文は「quick access to facts」。2026-12-16 に照らし直した）・glossentry §3.10.5.1.1・map §2.2.2.1 |
| Diátaxis | https://diataxis.fr/ | 本文照合済（ライセンスは GitHub の LICENSE.rst で CC BY-SA 4.0） |
| schema.org V30.1：WebSite・WebPage・CollectionPage・Article・TechArticle・HowTo・DefinedTerm・DefinedTermSet・LearningResource・isPartOf・hasPart・about・creativeWorkStatus | https://schema.org/<型名> | 本文照合済（LearningResource・creativeWorkStatus は pending） |
| Google の HowTo のリッチリザルト終了 | https://developers.google.com/search/blog/2023/08/howto-faq-changes | 本文照合済 |
| llms.txt v2.1 | https://llmstxt.org/ | 本文照合済（提案） |
| W3C SKOS Reference 2009 | https://www.w3.org/TR/skos-reference/ | 本文照合済。§3.1・§4.1 |
| TOGAF・ArchiMate | opengroup.org | 未照合（確認画面）。登録が要る |
| 情報アーキテクチャ（Rosenfeld・Morville） | — | 未照合（書籍） |
