# 調べの記録：知識工学の原典は、知識をどう分けているか

公開ページを「知識システム」と見立て、ページを知識の型で分け直す。その物差しを決める前に、知識工学の原典を一次で読んだ記録。物差しはまだ決めていない（決めるのは pjdhiro）。2026-12-16。

照合の状態の語は `docs/rules/sources.md` §3。頁は、刷られた頁か報告の頁。鍵の文は原文のまま短く写した。

## 1. 読めた原典

| 原典 | 確かめ先（誰が上げた版か） | 照合の状態 | 知識の分け方（原典の語） |
|---|---|---|---|
| Feigenbaum, E.A. 1977. The art of artificial intelligence: I. Themes and case studies of knowledge engineering. IJCAI-77, pp.1014–1029 | https://www.ijcai.org/Proceedings/77-2/Papers/092.pdf（出版者 IJCAI） | 本文照合済 | 系の部品：knowledge base・inference engine（ほかに human interface・explanation）。知識の性格：heuristic knowledge。知識の形：rule form・models・frame-like な表。domain knowledge と、その使い方の strategy（metarules） |
| Newell, A. 1981. The Knowledge Level. AI Magazine 2(2), 1–20. https://doi.org/10.1609/aimag.v2i2.99 | Wayback の記録（元は AAAI の PDF。2015-01-22 の写し） | 本文照合済 | 種類でなく水準を分ける：knowledge level と symbol level。Representation = Knowledge + Access |
| Clancey, W.J. 1985. Heuristic Classification. Stanford 技術報告 STAN-CS-85-1066 | https://files.eric.ed.gov/fulltext/ED264885.pdf（米国教育省 ERIC） | 本文照合済（技術報告の版） | 推論の型：data → data abstractions → heuristic match → solution abstractions → refinement → solutions。問題の型：CONSTRUCT と INTERPRET |
| Buchanan, B.G. & Shortliffe, E.H. (eds.) 1984. Rule-Based Expert Systems: The MYCIN Experiments. 1・17・28 章 | https://www.shortliffe.net/Buchanan-Shortliffe-1984/MYCIN%20Book.htm（編者のサイト） | 本文照合済（編者のサイトの版） | 部品：knowledge base・inference mechanism・user interface（図 1-1）。説明の五つの理由。meta-level knowledge と object-level knowledge |
| Clancey, W.J. 1984. Extensions to Rules for Explanation and Tutoring. 同書 29 章 pp.531–568 | 同上 | 本文照合済（編者のサイトの版） | heuristic な inference rule と、それを支える strategic・structural・support の三つ |
| Davis, R., Shrobe, H., Szolovits, P. 1993. What is a knowledge representation? AI Magazine 14(1), 17–33. https://doi.org/10.1609/aimag.v14i1.1029 | https://groups.csail.mit.edu/medg/ftp/psz/k-rep.html（著者の研究室） | 本文照合済（著者の研究室の版。頁なし、節の名で引く） | 種類でなく表現の五つの役割：surrogate・ontological commitments・fragmentary theory of intelligent reasoning・medium for efficient computation・medium of human expression |
| Studer, R., Benjamins, V.R., Fensel, D. 1998. Knowledge engineering: Principles and methods. Data & Knowledge Engineering 25, 161–197. https://doi.org/10.1016/s0169-023x(97)00056-6 | https://publikationen.bibliothek.kit.edu/189497/3003（KIT の機関リポジトリ、著者稿） | 本文照合済（著者稿。頁は著者稿の頁） | CommonKADS の Expertise Model の三層：domain・inference・task。作り方の見方が transfer から modeling へ移った。CommonKADS そのものは二次で読んだ |
| Swartout, W.R. 1981. Producing Explanations and Justifications of Expert Consulting Programs. MIT/LCS/TR-251 | Wayback の記録（元は MIT DSpace の PDF。2024-04-18 の写し） | 本文照合済（大学の機関リポジトリの版） | 説明を、何をしたか と なぜそれでよいか（justification）に分ける。後者に要る知識：domain model（facts）と domain principles |

## 2. 鍵の文

- Feigenbaum 1977 p.1017：「this knowledge is largely heuristic knowledge, experiential, uncertain -- mostly "good guesses" and "good practice," in lieu of facts and rigor.」
- Feigenbaum 1977 p.1017：「He knows more than he is aware of knowing.」
- Feigenbaum 1977 p.1018：「The interesting action arises from the knowledge base, not the inference engine.」
- Feigenbaum 1977 p.1028：「Explanation of the reasoning process is central to the interactive transfer of expertise to the knowledge base」
- Buchanan & Shortliffe 1984 1 章 p.4：「The knowledge base is the program's store of facts and associations it "knows" about a subject area」
- Buchanan & Shortliffe 1984 1 章 p.5：「We refer to the process of mapping an expert's knowledge into a program's knowledge base as knowledge engineering.」
- Clancey 1984（29 章）p.537：「relating it to strategic, structural, and support knowledge.」
- Clancey 1984 p.538：「Structural knowledge consists of abstractions that are used to index the domain knowledge.」
- Clancey 1984 p.538（図 29-5）：「three kinds of meta-level knowledge: knowledge for indexing, justifying, and invoking a MYCIN rule.」
- Clancey 1985 p.6：「A heuristic relation is uncertain, based on assumptions of typicality, and is sometimes just a poorly understood correlation.」
- Newell 1981 p.10：「Knowledge is to be characterized entirely functionally, in terms of what it does, not structurally」
- Davis ら 1993 Role III の節：「use-free expression is a defining characteristic of a declarative representation」
- Studer ら 1998 p.3：「knowledge acquisition is the collection of already existing knowledge elements, was wrong due to the important role of tacit knowledge」
- Studer ら 1998 p.9：「the three different types correspond to a static view, a functional view and a dynamic view」
- Swartout 1981 p.3：「the knowledge required to provide these justifications is needed only when the program is being written and does not appear in the code itself.」

## 3. 分け方の対照（原典の語のまま）

| 重なる所 | Feigenbaum 1977 | Buchanan & Shortliffe 1984 | Clancey 1984 | Clancey 1985 | Studer ら 1998（CommonKADS） | Swartout 1981 |
|---|---|---|---|---|---|---|
| 領域の中身 | domain-specific knowledge | facts and associations | structural（引くための抽象と分類） | 分類の階層・definitional な関係 | domain layer | domain model（facts） |
| 経験からの当てはめ | heuristic knowledge | judgmental rules・empirical associations | inference rule（heuristic） | heuristic match | inference layer の一つ | — |
| 進め方・順 | strategy・metarules | control of inference | strategic | inference strategies | task layer | — |
| わけ・根拠 | — | — | support | — | — | domain principles・justification |

ずれ：

- Newell 1981 と Davis ら 1993 は、知識の種類を分けていない。Newell は水準を、Davis らは表現の役割を分ける。表の横の軸でなく、表全体に掛かる見方。
- わけ・根拠の欄を立てるのは Clancey 1984 と Swartout 1981 だけ。CommonKADS の三層（Studer らの記述）には、独立した欄が無い。
- 宣言的・手続き的の区別を定義しているのは Davis ら 1993 だけ。

## 4. 知識システムの部品の語

| 部品 | 原典 |
|---|---|
| 知識ベース | Buchanan & Shortliffe 1984 1 章 p.4・Feigenbaum 1977 p.1018 |
| 推論の仕組み | Buchanan & Shortliffe 1984 1 章 p.4（control of inference）・Feigenbaum 1977 p.1016 |
| 知識の獲得 | Buchanan & Shortliffe 1984 1 章 p.5・Feigenbaum 1977 p.1017（knowledge engineer）・Studer ら 1998 p.3 |
| 説明の機能 | Feigenbaum 1977 pp.1018・1028・Buchanan & Shortliffe 1984 17 章 pp.336–337・Swartout 1981 p.3 |
| 使う人の窓口 | Buchanan & Shortliffe 1984 1 章 p.4 の図 1-1・Feigenbaum 1977 p.1017 |
| メタの知識 | Buchanan & Shortliffe 1984 28 章 p.507・Clancey 1984 p.538 |

## 5. 読めなかったもの

| 原典 | 状態 |
|---|---|
| Newell 1982. The Knowledge Level. Artificial Intelligence 18, 87–127 | 未照合（確認画面）。ScienceDirect と CMU のリポジトリが 403。代わりに同じ講演の AI Magazine 1981 の版を読んだ。異同は確かめていない |
| Clancey 1985. Heuristic Classification. Artificial Intelligence 27, 289–350 | 未照合（確認画面）。代わりに同じ年の技術報告を読んだ。異同は確かめていない |
| Wielinga, Schreiber, Breuker 1992. KADS. Knowledge Acquisition 4(1), 5–53 | 未照合（有料） |
| Schreiber ら 1994. CommonKADS. IEEE Expert 9(6), 28–37 | 未照合（有料と確認画面）。大学の頁が確認画面 |
| Swartout 1983. XPLAIN. Artificial Intelligence 21 | 未照合（確認画面）。代わりに 1981 の MIT 報告を読んだ |

CommonKADS は、提唱者の原典（Wielinga ら 1992・Schreiber ら 1994）が読めず、Studer ら 1998 の記述で代わりにしている。

## 6. 写しの置き場

取った PDF は、本体の checkout の `.cache/raw/knowledge-engineering/` に置いた（git の外）。
