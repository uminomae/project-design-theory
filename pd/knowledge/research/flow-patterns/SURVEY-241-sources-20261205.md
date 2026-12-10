# 元になる論（#241）が回した出典の照合

- 作成：2026-12-05（Claude Opus 5.5）。Issue #243 の調べ。
- 何のための記録か：#241 の元になる論（`ANALYSIS-stages-to-components-20261205.md` の §7）が、本文を読めなかった・載せてよい写しが要るとして #243 に回した八本を、一次ソースで照らした結果。
- 読み方：
  - 「要点」の各行は、原典の記述と頁。英語は短い抜き出し。頁は、断りがなければ誌面の頁。
  - 「この記録の読み」と書いた所は、Claude が原典の記述を並べて推測したもの。原典の主張ではない。
- 材料と照合の状態：
  - 候補は ChatGPT の回答（本体の checkout の `.cache/chatgpt-review/box/flow243-241extra/01-reply.md`。git に入らない）。各本を Crossref で引き、取れた写しで照らした（照合日 2026-12-05）。食い違いは最後の節。
  - ResearchGate・academia.edu の写しは自動で取れないので、開いていない。
  - 手元の PDF の置き場：`.cache/raw/flow-patterns/`（本体の checkout。git に入らない。名前が `X_` で始まるもの）。
  - 照合の状態の語は `docs/rules/sources.md` §3。公開ページからは指さない（stance 2-7）。

| 節 | 照合の状態 | 本数 |
|---|---|---:|
| §1 | 本文照合済 | 4（うち 1 本は 1987 年の再録の版） |
| §2 | 要旨照合済 | 1 |
| §3 | 未照合（上げた人の分からない写しで読んだ） | 2 |
| §3 | 未照合（書誌だけ） | 1 |

## 0. 要点

- Moe ほか 2010・Kuhrmann ほか 2017・Kelley & Walker 1959・Royce 1970（1987 年の再録）は、機関リポジトリと、出版社の誌面の Wayback の写しで本文を読めた。ANALYSIS の §7 の「載せてよい写しが要る」のうち、Kelley & Walker と Royce はこれで足りる。
- Beck 1999 は、大学の授業の頁の写しでしか読めなかった。著者・IEEE の無料の版は見つからない。IEEE Computer の特集記事で、査読の論文ではない。
- Sarasvathy 2001 の要旨は、誌面の 243 頁に刷られている（"Causation rests on a logic of prediction"）。ただし読めた写しは、著者の勤め先の研究所に置かれた団体のサイトに上がった ProQuest の画像の写しで、上げた人が確かめられないので、未照合として扱う。
- Kuhnert & Lewis 1987 と McCauley ほか 2006（発達段階とリーダーのふるまいを結ぶ論）は、載せてよい写しが ResearchGate だけで、本文を読めていない。どの段がどの型のリーダーシップに当たるかは、この記録からは言えない。
- Kuhrmann ほか 2017：調べた 69 件の多くが、伝統的な工程を枠にしてアジャイルの実践を差し込む形で、混ぜ方は会社の規模・業種によらない（p.30・p.35 表 5）。
- Moe ほか 2010：個人の自律が高いまま自己管理のチームにしようとして、チームの成果が下がった事例（p.27。著者稿の頁。2026-12-06 に頁を直した）。

## 1. 本文照合済

### Moe, N. B., Dingsøyr, T. & Dybå, T.（2010）A teamwork model for understanding an agile team: A case study of a Scrum project
- 書誌：*Information and Software Technology* 52(5), 480–491. [doi:10.1016/j.infsof.2009.11.004](https://doi.org/10.1016/j.infsof.2009.11.004)（Crossref で確認）
- 査読：はい（学術誌。事例研究）
- 読んだ写し：[hdl 11250/2430479](https://hdl.handle.net/11250/2430479)（著者の所属する SINTEF の登録。ノルウェーの機関リポジトリ。頭の頁に Preprint とある著者稿、全 37 頁）
- 照合の状態：本文照合済（機関リポジトリの著者稿。頁は著者稿の頁）
- 要点（著者稿の頁）：
  - 9 か月の現地調査で、Scrum を入れた一つのチームを Dickinson & McIntyre のチームワークのモデルで読む（p.2）。
  - モデルの要素は、コミュニケーション・チームへの向き・チームのリーダーシップ・見合い・フィードバック・助け合い・調整（p.7、表 1 は p.9）。
  - 自律には個人の水準とチームの水準があり、ぶつかりうる（p.6 "autonomy on the individual level may conflict"）。
  - 事例では、個人の自律が高いまま自己管理のチームにしようとして、チームの成果が下がった。リーダーシップは分かち持たれず、Scrum マスターが指図と管理に寄った（p.27）。
  - 専門が分かれすぎると、見合い・フィードバック・助け合いが減る（p.27）。モデルに信頼と共有のメンタルモデルを足すべきだとする（p.29–30）。

### Kuhrmann, M. ほか（2017）Hybrid software and system development in practice: waterfall, scrum, and beyond
- 書誌：*Proceedings of the 2017 International Conference on Software and System Process*（ICSSP 2017）, 30–39. [doi:10.1145/3084100.3084104](https://doi.org/10.1145/3084100.3084104)（Crossref で確認）
- 査読：はい（国際会議の本論文。大学の表紙に Peer reviewed version とある）
- 読んだ写し：[Queen's University Belfast の機関リポジトリ](https://pureadmin.qub.ac.uk/ws/files/178889830/HELENA_ICSSP_paper.pdf)（査読後の著者稿。頁番号が刷られていないので、誌面の頁に読み替えた）
- 照合の状態：本文照合済（機関リポジトリの著者稿）
- 要点（誌面の頁に読み替えた値）：
  - 国際調査 HELENA の 69 件の回答を分析する（p.30・p.31）。
  - 多くの組み合わせは、伝統的な工程モデルを枠にして、細かいアジャイルの実践を差し込む形（p.30）。
  - 使っているやり方（n=69）：Scrum 53.6%、Waterfall/Phase Model 34.8%、反復開発 55.1%、コードレビュー 69.6%、Kanban 23.2%、V-Model 系 20.3%、XP 10.1%（p.34 図 2）。
  - 会社の規模で分けても混ぜて使っている（p.35 表 5）。
  - 全社の標準の工程に従う 52.2%、事業部ごと 20.3%、残り 27.5% はプロジェクトごとに選ぶ（p.36 表 9）。83.9% が、組み合わせは経験と過去のプロジェクトからの学びで生まれたと答えた（p.36 表 10）。

### Kelley, J. E., Jr. & Walker, M. R.（1959）Critical-path planning and scheduling
- 書誌：*Papers presented at the December 1-3, 1959, eastern joint IRE-AIEE-ACM computer conference*, 160–173. [doi:10.1145/1460299.1460318](https://doi.org/10.1145/1460299.1460318)（Crossref で確認）
- 査読：会議の発表論文。当時の査読の有無は確かめられない。
- 読んだ写し：[Wayback の記録（元は ACM Digital Library の誌面 PDF。2024-08-17）](https://web.archive.org/web/20240817013427/https://dl.acm.org/doi/pdf/10.1145/1460299.1460318)（出版社の誌面）
- 照合の状態：本文照合済（出版社の誌面 PDF の Wayback の写し）
- 要点：
  - 大きな技術のプロジェクトで、多くの部門の活動を一つの目的へ合わせることを、経営の大きな問題とする（p.160）。
  - 計画（何をどの順で）と日程（費用を考えた時刻表）を分け、仕事を矢印でつないだ図でプロジェクトを表す（p.161）。
  - 余裕の無い仕事の列を critical path と呼び、その遅れが全体の完了を遅らせる（p.163）。
  - 仕事ごとに普通の所要時間と詰めたときの所要時間・費用を置き、費用と工期の釣り合いを解く（p.164–166）。duPont での試しの適用を報告する（p.168 以降）。

### Royce, W. W.（1970）Managing the development of large software systems
- 書誌：初出は IEEE WESCON（1970 年 8 月）1–9 頁（再録の 328 頁の脚注で確認）。Crossref に DOI は無い。読んだのは ICSE '87（Proceedings of the 9th International Conference on Software Engineering, 1987）の再録 328–338 頁。
- 査読：いいえ（会議の技術発表。1987 年の版は再録）
- 読んだ写し：[Wayback の記録（元は ACM Digital Library の ICSE '87 再録の PDF。2025-05-31）](https://web.archive.org/web/20250531211246/https://dl.acm.org/doi/pdf/10.5555/41765.41801)（出版社の誌面）
- 照合の状態：本文照合済（1987 年の再録の版。1970 年の初出の版面は見ていない）
- 要点（1987 年の再録の頁）：
  - 小さな仕事なら分析と書くことの二段で足りるが、大きな仕事をそれだけで組むと失敗する（p.328）。
  - 要件から運用まで段を並べる案を示し、それを "risky and invites failure" と書く（p.329）。最後の試験で初めて分かることが多く、大きな作り直しになる（p.329）。
  - 直し方の五つ：設計を先に（p.331）、設計を文書にする（p.332）、二度作る（p.334）、試験を計画し管理する（p.335）、顧客を巻き込む（p.335）。

## 2. 要旨照合済

### Kuhnert, K. W. & Lewis, P.（1987）Transactional and Transformational Leadership: A Constructive/Developmental Analysis
- 書誌：*Academy of Management Review* 12(4), 648–657. [doi:10.2307/258070](https://doi.org/10.2307/258070)（Crossref で確認。Crossref の頁は 648 だけで、657 は JSTOR の目次の値。学会の DOI 10.5465/amr.1987.4306717 は同じ論文へ転送される）
- 査読：はい（理論の論文）
- 読んだ写し：本文は読めていない。OpenAlex は非公開。載せてよい写しは ResearchGate だけ（自動で取れない）。
- 照合の状態：要旨照合済（OpenAlex が収める出版社の要旨）
- 要点（要旨から。頁は付けられない）：
  - Burns（1978）と Bass（1985）の取引型・変革型リーダーシップを、構成的発達理論で読み直す。
  - リーダーの発達の違いが、取引型か変革型かの違いを生むと説き、三段の発達モデルを出す。
  - どの段がどの型に当たるかの中身は、本文を読まないと書けない。

## 3. 未照合

### Beck, K.（1999）Embracing change with extreme programming
- 書誌：*Computer* 32(10), 70–77. [doi:10.1109/2.796139](https://doi.org/10.1109/2.796139)（Crossref で確認）
- 査読：いいえ（IEEE Computer の特集記事。業界向け）
- 読んだ写し：Kent State University の授業の頁の誌面 PDF（70〜77 頁）。著者・IEEE の無料の版は見つからない。
- 照合の状態：未照合（上げた人の分からない写しで読んだ）
- 要点（その写しの上で）：
  - ウォーターフォール→反復→XP の移りを図 1 に描く（p.70）。ウォーターフォールは、変更の費用が時とともに上がるという測りへの、筋の通った応えだったとする（p.70）。
  - 計画・分析・設計を、開発の間ずっと少しずつ行う（p.70）。実践として、計画ゲーム・小さなリリース・ペアプログラミング・顧客の同席などを並べる（p.71）。

### Sarasvathy, S. D.（2001）Causation and Effectuation: Toward a Theoretical Shift from Economic Inevitability to Entrepreneurial Contingency
- 書誌：*Academy of Management Review* 26(2), 243–263. [doi:10.2307/259121](https://doi.org/10.2307/259121)（Crossref で確認。学会の DOI 10.5465/amr.2001.4378020 は同じ論文へ転送される）
- 査読：はい（理論の論文）
- 読んだ写し：[Wayback の記録（元は effectuation.org。2012-10-31）](https://web.archive.org/web/20121031190132/http://effectuation.org/sites/default/files/research_papers/amr01-inevitability-to-contingency.pdf)。著者の勤め先の大学（Darden）の研究所に置かれた団体のサイトに上がった、ProQuest の画像の写し（全 21 頁）。上げた人は確かめられない。
- 照合の状態：未照合（上げた人の分からない写しで読んだ）
- 要旨が刷られた版：はい。誌面の 243 頁、題と著者名・所属の直下に要旨が刷られている（"Causation rests on a logic of prediction"）。
- 要点（その写しの上で）：
  - 会社や市場を作ることの説明には effectuation が要る（p.243 要旨）。
  - causation は結果を与えられたものとして手段を選び、effectuation は手段を与えられたものとして、作れる結果の中から選ぶ（p.245）。料理人の例で示す（p.245）。
  - 二つは人の推論の中で重なり合って起こるが、説明のために対に置く（p.245）。

### McCauley, C. D., Drath, W. H., Palus, C. J., O'Connor, P. M. G. & Baker, B. A.（2006）The use of constructive-developmental theory to advance the understanding of leadership
- 書誌：*The Leadership Quarterly* 17(6), 634–653. [doi:10.1016/j.leaqua.2006.10.006](https://doi.org/10.1016/j.leaqua.2006.10.006)（Crossref で確認）
- 査読：はい（レビュー論文）
- 読んだ写し：本文・要旨とも読めていない。出版社は 403、OpenAlex は非公開、Crossref に要旨なし、著者の勤め先 CCL の頁に PDF は無い。載せてよい写しは ResearchGate だけ（自動で取れない）。
- 照合の状態：未照合（書誌だけ）

## 4. ChatGPT の回答と食い違った所

- Kelley & Walker 1959：回答は民間の会社のサイトの写しを挙げた。こちらは ACM の誌面の Wayback の写しで読んだ。
- Royce 1970：回答は授業の頁の写しを挙げた。こちらは ACM の ICSE '87 再録の Wayback の写しで読んだ。回答の「WESCON Technical Papers 14」の巻次は確かめていない。
- Sarasvathy 2001：回答は民間の研究所のサイトの写しを挙げた。こちらはそれを開かず、effectuation.org の写しで同じ誌面を確かめた。
- Kuhnert & Lewis 1987：回答は「657 頁の著者略歴まで確認」と書くが、ResearchGate の版で、こちらでは確かめられない。
