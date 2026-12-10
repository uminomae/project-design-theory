# 進め方を選ぶ前の状況分析の枠組み（論文の照合）

- 作成：2026-12-05（Claude Opus 5.5）。Issue #243 の調べ。
- 何のための記録か：#241 の論で、進め方の部品を組む前に、状況（不確実性・複雑さ・規模・重要度・人の水準・文化）を見立てる枠組みの材料。
- 読み方：
  - 「要点」の各行は、原典の記述と頁。英語は短い抜き出し。頁は、断りがなければ誌面の頁。写しが独自の頁を振るものは「写しの頁」と書いた。
  - 「この記録の読み」と書いた所は、Claude が原典の記述を並べて推測したもの。原典の主張ではない。
  - 見出しの末尾の（A1）などは、ChatGPT の回答の欄の名前。回答と突き合わせるために残した。回答に無く、照合で足したものは（B 追加）と書いた。
- 材料と照合の状態：
  - 候補は ChatGPT の回答（本体の checkout の `.cache/chatgpt-review/box/flow243-situation/01-reply.md`。git に入らない）の全行と、照合で足した二本。各本を Crossref で引き、取れた写しで照らした（照合日 2026-12-05）。食い違いは最後の節。
  - 前の調べのメモ（本体の checkout の `.cache/research/flow-patterns/situation-analysis.md`。git に入らない）で本文を読んだ Boehm 2002・Cockburn 2000 は、読み直していない。§4 にメモを指して一行ずつ挙げた。
  - 出典は論文（査読誌・査読のある会議論文）に限った。本（Boehm & Turner 2004）は五つの要因を確かめるためだけに読み、論の出典にしない。
  - 手元の PDF の置き場：`.cache/raw/flow-patterns/`（本体の checkout。git に入らない。名前が `S_` で始まるもの）。
  - 照合の状態の語は `docs/rules/sources.md` §3。公開ページからは指さない（stance 2-7）。

| 節 | 照合の状態 | 本数 |
|---|---|---:|
| §2 | 本文照合済 | 3（ほかに本 1） |
| §3 | 要旨照合済・二次資料のみ | 8 |
| §4 | 未照合 | 5（ほかにメモを指すもの 2） |
| §4 | 見つからない | 0 |

## 0. 要点

- 状況のどの面を見るかは、枠組みごとに違う（早見は §1。並べ方はこの記録の読み）。
- 選び方の規則は、原典自身がまだ確立していないと書く。Pich ほか 2002 は、いつどれを使うかの正確な規則は "currently unknown"、理論は実証でまだ確かめていない（p.1020〜1021。未照合の写し）。Shenhar 2001 は研究を "exploratory" とする（要旨）。
- 実際に選ばれている手法の群を分けた状況の要因は、規模・用途分野・重要度の一部などわずかだった（Klünder ほか 2020, p.1〜2〔本文〕）。選んだあとの成果は扱っていない。
- 効き目の条件を調べた実証は、要求の変化と統制の型の組み合わせ（Maruping ほか 2009, p.393〔本文〕）、チームの経験・人数・目標の明確さ・利害関係者の関与（Serrador & Zadeh〔要旨〕）、安全が要る場では反復型より増分型（Heeager & Nielsen 2018〔本文〕）を挙げる。
- 人の水準を状況の面に入れるのは、Boehm & Turner の本の Personnel の軸（Cockburn の水準の割合。本の記述）と、Hersey & Blanchard の部下の maturity。後者の実証の支持は弱い（§5）。
- 数を読むときの注意：本文照合済は 3 本だけ。枠組みの柱になる Boehm & Turner 2003・Shenhar 2001・Howell ほか 2010・Perrow 1967 は、どれも本文を読めていない。論の要の根拠には、本文照合済のものを先に使う。
- 数を読むときの注意：Joslin & Müller 2015 の 22.3%、Gemino ほか 2021 の R² は横断の調査の数で、要旨で確かめた範囲。

## 1. 早見：どの枠組みが状況のどの面を見るか

この記録の読み。原典の語を、状況の面ごとに寄せた。括弧は照合の状態。

- 不確実性・変化：Shenhar 2001 の技術の不確実性の四つの水準〔要旨〕。Howell ほか 2010 の uncertainty とその帰結〔要旨〕。Pich ほか 2002 の情報の足り方（曖昧さ）〔未照合〕。Boehm & Turner の本の Dynamism（要求の変更率）〔本〕。Maruping ほか 2009 の要求の変化〔本文〕。
- 複雑さ：Shenhar 2001 のシステムの複雑さの三つの水準〔要旨〕。Howell ほか 2010 の complexity〔要旨〕。Pich ほか 2002 の complexity〔未照合〕。Serrador & Zadeh の複雑さ〔要旨〕。
- 規模：Boehm & Turner の本の Size（人数）〔本〕。Klünder ほか 2020 の project/product size〔本文〕。Serrador & Zadeh のチームの大きさ〔要旨〕。Cockburn 2000 の人数（前のメモ）。
- 重要度：Boehm & Turner の本の Criticality（欠陥の影響による損失）〔本〕。Howell ほか 2010 の criticality〔要旨〕。Klünder ほか 2020 の criticality の一部〔本文〕。Heeager & Nielsen 2018 の safety-critical〔本文〕。Cockburn 2000 の重要度の四つの帯（前のメモ）。
- 人の水準：Boehm & Turner の本の Personnel（Cockburn の水準の割合）〔本〕。Serrador & Zadeh のチームの経験〔要旨〕。Hersey & Blanchard の部下の maturity（検証と批判は §5）。Boehm 2002 の Developers の行（前のメモ）。
- 文化・統治・統制：Boehm & Turner の本の Culture（chaos と order）〔本〕。Joslin & Müller 2015 の統治〔要旨〕。Maruping ほか 2009 の統制の型〔本文〕。Howell ほか 2010 の team empowerment〔要旨〕。
- 急ぎ：Howell ほか 2010 の urgency〔要旨〕。Pich ほか 2002 の、急ぎかどうかで学ぶか並べて試すかを分ける見方〔未照合〕。
- 目標の明確さ・利害関係者の関与：Serrador & Zadeh〔要旨〕。Gemino ほか 2021 は利害関係者の成功を成果の側に置く〔要旨〕。
- Perrow 1967 は本文を読めておらず、どの面を見るかをここでは書かない。

## 2. 本文照合済

### Klünder, J. ほか（2020）Determining Context Factors for Hybrid Development Methods with Trained Models（C2）
- 書誌：ICSSP '20 の会議録, 61–70. [doi:10.1145/3379177.3388898](https://doi.org/10.1145/3379177.3388898)（Crossref で確認）
- 査読：はい（会議の論文）
- 読んだ写し：[https://researcher.itu.dk/ws/portalfiles/portal/85582747/2020_03_18_helena_criticality_web.pdf](https://researcher.itu.dk/ws/portalfiles/portal/85582747/2020_03_18_helena_criticality_web.pdf)（コペンハーゲン IT 大学のリポジトリ。著者の版で、頭に "posted here by permission of ACM" とある）
- 照合の状態：本文照合済（頁は写しの 1〜10）
- 要点（頁つき）：
  - HELENA の 829 件で、使われる手法を五つの群に分けた。どの群に入るかに有意に効いた状況の要因は、規模・用途分野などわずかだった（p.1 要旨）。
  - 効いたのは project/product size、target application domain、certain criticality factors（p.2）。
  - company size と distribution などは有意でない（p.7 Table 4・6）。
  - 調べたのは「何が選ばれているか」で、選んだあとの成果は扱っていない。

### Maruping, L. M., Venkatesh, V. & Agarwal, R.（2009）A Control Theory Perspective on Agile Methodology Use and Changing User Requirements（C3）
- 書誌：*Information Systems Research* 20(3), 377–399. [doi:10.1287/isre.1090.0238](https://doi.org/10.1287/isre.1090.0238)（Crossref で確認）
- 査読：はい
- 読んだ写し：[https://lmaruping.com/wp-content/uploads/2017/03/Maruping-Venkatesh-Agarwal-2009.pdf](https://lmaruping.com/wp-content/uploads/2017/03/Maruping-Venkatesh-Agarwal-2009.pdf)（第一著者のサイト。誌面の版）
- 照合の状態：本文照合済
- 要点（頁つき）：
  - 862 人・110 チームの現場の調査。品質の客観的な指標は四つ（bug severity と、component・coordinative・dynamic の複雑さ）（p.377）。
  - 見る状況は、要求の変化と統制の型。formal は outcome と behavior、informal は clan と self（p.379〜380）。
  - アジャイルは、要求の変化への対応として outcome control と組むと最も効く。self control と組むと、とくに要求の変化が大きいとき最も効かない（p.393）。
  - 裁量はチーム全体に与え、具体的な成果の目標と組むときに最も支えになる（p.393）。
  - 限界：一つの組織だけで、アジャイルは XP で測った（p.393）。

### Heeager, L. T. & Nielsen, P. A.（2018）A Conceptual Model of Agile Software Development in a Safety-Critical Context: A Systematic Literature Review（C4）
- 書誌：*Information and Software Technology* 103, 22–39. [doi:10.1016/j.infsof.2018.06.004](https://doi.org/10.1016/j.infsof.2018.06.004)（Crossref で確認）
- 査読：はい（体系的な総説）
- 読んだ写し：[https://pure.au.dk/ws/files/169238783/Heeager_2018_A_conceptual_model_of_agile.pdf](https://pure.au.dk/ws/files/169238783/Heeager_2018_A_conceptual_model_of_agile.pdf)（オーフス大学のリポジトリ。採択稿）
- 照合の状態：本文照合済（頁は写しの頁）
- 要点（写しの頁）：
  - 安全が要る開発での問題の場は四つ。軽い文書（35 本）、user story による柔らかい要求（33 本）、反復と増分のライフサイクル（37 本）、テストを先に書く過程（32 本）（p.11）。
  - 四つを結ぶ五つの関係がある（p.11）。
  - safety-critical には、反復型より増分型の方が合うようだ（"seems better suited"、p.2・p.19〜20）。

### 本：Boehm, B. & Turner, R.（2004）Balancing Agility and Discipline: A Guide for the Perplexed（A1 の補い）
- 書誌：Addison-Wesley。本で、論文ではない。
- 査読：本のため該当しない。
- 読んだ写し：[https://ptgmedia.pearsoncmg.com/images/9780321186126/samplepages/0321186125.pdf](https://ptgmedia.pearsoncmg.com/images/9780321186126/samplepages/0321186125.pdf)（出版社 Pearson の見本の頁。75 頁）
- 照合の状態：本文照合済（書籍。出版社の見本の頁）
- 扱い：五つの要因は、この本で確かめた。論文（*Computer* 2003。§4 の A1）は有料で本文未照合。本は出典にしない決まりなので、**論の出典にしない**。下は本の記述として分けて書く。
- 本の記述（本の頁）：
  - 要因は五つ。"five critical factors"、すなわち size・criticality・dynamism・personnel・culture。四つが一方の家に合い、一つが合わない案件は、危険の見立てと混ぜ方が要る（p.54）。
  - Table 2-4 は、要因ごとにアジャイルの家と計画駆動の家を見分ける（p.55）。
    - Size：小さい製品とチームならアジャイル、大きければ計画駆動。
    - Criticality：アジャイルは safety-critical で試されていない。
    - Dynamism：変化が激しければ simple design と refactoring。安定していれば前もって詳しく設計する。
    - Personnel：アジャイルは Cockburn の Level 2・3 が常に一定数いることを要し、Level 1B を使うのは危うい。
    - Culture：自由度が高い文化（thriving on chaos）か、方針と手順で役割が決まる文化（thriving on order）か。
  - Figure 2-2「Dimensions Affecting Method Selection」は、極座標の五つの軸（p.56）。物差しの目盛り（中心から外へ）は次のとおり。
    - Size（人数）：3・10・30・100・300
    - Criticality（欠陥の影響による損失）：Comfort・Discretionary Funds・Essential Funds・Single Life・Many Lives
    - Dynamism（要求の変更率、%／月）：50・30・10・5・1
    - Personnel：% Level 1B が 0・10・20・30・40、対になる % Level 2 and 3 が 35・30・25・20・15
    - Culture（% thriving on chaos vs. order）：90・70・50・30・10
  - 中心に近ければアジャイルの領分、外側なら計画駆動。片方に寄りつつ例外がある軸は、危険の元として扱う（p.56〜57）。
  - Dynamism と Personnel は「非対称」（p.56）。計画駆動は高い技能でも低い技能でも働くが、アジャイルは高い水準の人を多く要する（p.57）。

## 3. 要旨照合済・二次資料のみ

### Shenhar, A. J.（2001）One Size Does Not Fit All Projects: Exploring Classical Contingency Domains（A3）
- 書誌：*Management Science* 47(3), 394–414. [doi:10.1287/mnsc.47.3.394.9772](https://doi.org/10.1287/mnsc.47.3.394.9772)（Crossref で確認）
- 査読：はい
- 読んだ写し：本文は読めていない。ResearchGate の著者の写しと core.ac.uk は自動では取れず、Wayback にも無い。OpenAlex・Semantic Scholar は closed。
- 照合の状態：要旨照合済（Crossref に出版社が載せた要旨）。本文は未照合（有料）。
- 要点（要旨）：
  - 技術のプロジェクトを、技術の不確実性の四つの水準と、システムと下位システムの階層によるシステムの複雑さの三つの水準で分ける。
  - 指揮の側には、案件に合わせた進め方（"a more project-specific style"）を求める。
  - 研究は "exploratory"。

### Howell, D., Windahl, C. & Seidel, R.（2010）A Project Contingency Framework Based on Uncertainty and Its Consequences（A4）
- 書誌：*International Journal of Project Management* 28(3), 256–264. [doi:10.1016/j.ijproman.2009.06.002](https://doi.org/10.1016/j.ijproman.2009.06.002)（Crossref で確認）
- 査読：はい
- 読んだ写し：本文は読めていない。OpenAlex・Semantic Scholar は closed（Semantic Scholar では要旨も伏せてある）。Wayback にも無い。Elsevier は有料。
- 照合の状態：要旨照合済（manuscript.isc.ac の索引の写しの要旨）。本文は未照合（有料）。
- 要点（要旨）：
  - 五つの選択の要因は "uncertainty, complexity, urgency, team empowerment and criticality"。
  - 不確実性とその帰結を軸にした枠組みで、使い道は進め方の選択・調整・危険の見立て。

### Joslin, R. & Müller, R.（2015）Relationships between a Project Management Methodology and Project Success in Different Project Governance Contexts（A6）
- 書誌：*International Journal of Project Management* 33(6), 1377–1392. [doi:10.1016/j.ijproman.2015.03.005](https://doi.org/10.1016/j.ijproman.2015.03.005)（Crossref で確認）
- 査読：はい
- 読んだ写し：本文は読めていない。ResearchGate は自動では取れず、Wayback にも無い。BI Open には別の論文（2016 年）の記録だけ。OpenAlex・Semantic Scholar は closed。
- 照合の状態：要旨照合済（Semantic Scholar の要旨）。本文は未照合（有料）。
- 要点（要旨）：
  - 254 件の世界での横断調査。進め方の型（PMM）を当てはめることが、成功のばらつきの 22.3% を説明する。
  - 補わずに使えるほど十分な型の方が、成功が高い。
  - 統治は quasi-moderator として働く。
  - 見るのは状況そのものより、型の適用と網羅性（この記録の読み）。

### Serrador, P. & Zadeh, A. A.（2026。オンラインは 2025）When Agile Works: Unveiling the Secrets to Agile Success（C1）
- 書誌：*Engineering Management Journal* 38(5), 493–509. [doi:10.1080/10429247.2025.2516480](https://doi.org/10.1080/10429247.2025.2516480)（Crossref で確認）
- 査読：はい
- 読んだ写し：本文は読めていない。OpenAlex では hybrid OA だが、T&F は確認画面で、Wayback にも無い。ブラウザでの保存が要る。
- 照合の状態：要旨照合済（OpenAlex の要旨）
- 要点（要旨）：
  - 1,002 件の案件。アジャイルは従来の型より成功している。とくに、経験のあるチーム、利害関係者の関与が中から低、小さいチーム、目標が不明確な場合。
  - 複雑さが低く目標が明確な案件、関与が高い、大きいチーム、経験の浅いチームでは、効き目が限られる。

### Gemino, A., Horner Reich, B. & Serrador, P. M.（2021）Agile, Traditional, and Hybrid Approaches to Project Success: Is Hybrid a Poor Second Choice?（C5）
- 書誌：*Project Management Journal* 52(2), 161–175. [doi:10.1177/8756972820973082](https://doi.org/10.1177/8756972820973082)（Crossref で確認）
- 査読：はい
- 読んだ写し：本文は読めていない。ResearchGate は自動では取れない。SAGE は有料。OpenAlex は closed。機関の写しは見つからない。
- 照合の状態：要旨照合済（OpenAlex の要旨）
- 要点（要旨）：
  - 477 件の 52% がハイブリッド。0.21 < R² < 0.41。
  - ハイブリッドとアジャイルは、従来の型より利害関係者の成功を高め、予算・時間・範囲・品質は同じ。

### Thompson, G. & Glasø, L.（2018）Situational Leadership Theory: A Test from a Leader-Follower Congruence Approach（B3）
- 書誌：*Leadership & Organization Development Journal* 39(5), 574–591. [doi:10.1108/LODJ-01-2018-0050](https://doi.org/10.1108/LODJ-01-2018-0050)（Crossref で確認）
- 査読：はい
- 読んだ写し：本文は読めていない。ResearchGate は自動では取れず、Wayback にも無い。Emerald は有料。OpenAlex は closed。
- 照合の状態：要旨照合済（OpenAlex の要旨）
- 要点（要旨）：§5 にまとめた。

### Vecchio, R. P.（1987）Situational Leadership Theory: An Examination of a Prescriptive Theory（B 追加）
- 書誌：*Journal of Applied Psychology* 72(3), 444–451. [doi:10.1037/0021-9010.72.3.444](https://doi.org/10.1037/0021-9010.72.3.444)（Crossref で確認）
- 査読：はい
- 読んだ写し：なし。APA は有料。PsycNet は読み込まれない。OpenAlex・Semantic Scholar は closed。写しは見つからない。
- 照合の状態：要旨照合済（OpenAlex の要旨。途中で切れている）
- 要点（要旨）：§5 にまとめた。

### Graeff, C. L.（1983）The Situational Leadership Theory: A Critical View（B 追加）
- 書誌：*Academy of Management Review* 8(2), 285–291. [doi:10.5465/amr.1983.4284738](https://doi.org/10.5465/amr.1983.4284738)（Crossref で確認）
- 査読：はい
- 読んだ写し：なし。AOM は有料。OpenAlex は closed。Scribd は出どころ不明なので読まない。
- 照合の状態：要旨照合済（OpenAlex の要旨）
- 要点（要旨）：§5 にまとめた。

## 4. 未照合

### Boehm, B. & Turner, R.（2003）Using Risk to Balance Agile and Plan-Driven Methods（A1）
- 書誌：*Computer* 36(6), 57–66. [doi:10.1109/MC.2003.1204376](https://doi.org/10.1109/MC.2003.1204376)（Crossref で確認）
- 査読：*Computer* は IEEE Computer Society の誌（magazine 型）。この記事が査読を経たかは確かめていない。
- 読んだ写し：なし。回答の CiteSeerX の URL は Wayback へ転送され、その写しは 404。Wayback の available と CDX に記録なし。Crossref・OpenAlex・Semantic Scholar は closed。ResearchGate は 403、ほかは授業のスライドや学生の報告だけ。
- 照合の状態：未照合（有料）
- 扱い：五つの要因と物差しは、本（2004）の出版社の見本で確かめた（§2）。論文の図番号と頁は、本文を読むまで書かない。論の出典にしない。

### Perrow, C.（1967）A Framework for the Comparative Analysis of Organizations（A2）
- 書誌：*American Sociological Review* 32(2), 194–（Crossref に終わりの頁は無い）. [doi:10.2307/2091811](https://doi.org/10.2307/2091811)（Crossref で確認）
- 査読：はい（学会の学術誌）
- 読んだ写し：なし。JSTOR は有料。OpenAlex・Semantic Scholar は closed。core.ac.uk は確認画面で、Wayback にも無い。ResearchGate の第三者の写しは自動では取れない。Scribd は出どころが分からないので読まない。
- 照合の状態：未照合（有料）

### Pich, M. T., Loch, C. H. & De Meyer, A.（2002）On Uncertainty, Ambiguity, and Complexity in Project Management（A5）
- 書誌：*Management Science* 48(8), 1008–1023. [doi:10.1287/mnsc.48.8.1008.163](https://doi.org/10.1287/mnsc.48.8.1008.163)（Crossref で確認）
- 査読：はい（p.1021 の謝辞に、編者と三人の匿名の査読者がある）
- 読んだ写し：theisrm.org の写し（Institute of Strategic Risk Management。上げた人の性格は不明。誌面の組版で 16 頁）。SMU の機関リポジトリ（ink.library.smu.edu.sg/lkcsb_research/3506）が出版版を CC BY-NC-ND 4.0 で載せていることは、Wayback に残る案内の頁で確かめた。ただし PDF は確認画面で、Wayback に残るのも確認画面。SMU の PDF をブラウザで保存すれば、本文照合済に上げられる。
- 照合の状態：未照合（上げた人の分からない写しで読んだ。pp.1008〜1021）
- 要点（頁つき。上の写しによる）：
  - 見る面は、手元の情報の足り方（information adequacy）。情報が足りない形は二つ（p.1008 要旨、p.1013、p.1020）。
    - 曖昧さ（ambiguity）：世界の状態や行動の効果を知らない。unk-unks。
    - 複雑さ（complexity）：多くの変数が関わり合い、効果を分析しきれない。
  - 勧め（p.1017 Figure 2、p.1018 Figure 3）：
    - 情報が足りれば instructionism。計画・緩衝・危険の一覧・条件つきの手を使う。
    - unk-unks や複雑さには learning。全体の見通しと次の作業だけの詳しい計画、計画し直す余力、過程の評価。
    - または selectionism。並べて試し、事後に一番を選ぶ。
  - 始めの手順は、まず "map the project terrain"。わかっていることが足りるかを始めに確かめ、足りないのが曖昧さのためか複雑さのためかを見分ける（p.1017）。
  - 並べるのが高くつき、急ぎでなければ、一本で学ぶ。学ぶのが難しく、急ぎなら、並べて試す。ステージゲートの中で段ごとに混ぜてもよい（p.1020）。
  - 限界：いつどれを使うかの正確な規則は "currently unknown"。理論は実証でまだ確かめていない（p.1020〜1021）。

### Graeff, C. L.（1997）Evolution of Situational Leadership Theory: A Critical Review（B1）
- 書誌：*The Leadership Quarterly* 8(2), 153–170. [doi:10.1016/S1048-9843(97)90014-X](https://doi.org/10.1016/S1048-9843(97)90014-X)（Crossref で確認）
- 査読：はい（総説の論文）
- 読んだ写し：Yola の第三者のサイトの写しを、Wayback（2024-07-15 の記録）で取った。誌面ではなく**打ち直した写し**（14 頁、独自の頁）。Yola そのものは確認画面。
- 照合の状態：未照合（上げた人の分からない写しで読んだ。頁は写しの頁）
- 要点（写しの頁）：§5 にまとめた。

### Thompson, G. & Vecchio, R. P.（2009）Situational Leadership Theory: A Test of Three Versions（B2）
- 書誌：*The Leadership Quarterly* 20(5), 837–848. [doi:10.1016/j.leaqua.2009.06.014](https://doi.org/10.1016/j.leaqua.2009.06.014)（Crossref で確認）
- 査読：はい
- 読んだ写し：なし。StudyLib は 429。NLA University College の登録（NVA）に本文のファイルは無い。OpenAlex・Semantic Scholar は closed（要旨も伏せてある）。Elsevier は有料。
- 照合の状態：未照合（書誌だけ）

### 前のメモで本文を読んだもの（読み直していない）
- Boehm, B.（2002）Get Ready for Agile Methods, with Care. *Computer* 35(1), 64–69. [doi:10.1109/2.976920](https://doi.org/10.1109/2.976920)：中身はメモの §1（home ground の表 1 の七つの行、計画の量を危険で決める見方）。照合の状態：未照合（上げた人の分からない写しで読んだ。ミュンヘン工科大学の授業資料の写し）。メモは本文照合済としたが、授業の頁の写しなので、この記録の決まりではここに置く。
- Cockburn, A.（2000）Selecting a Project's Methodology. *IEEE Software* 17(4), 64–71. [doi:10.1109/52.854070](https://doi.org/10.1109/52.854070)：中身はメモの §3（人数と重要度の格子、四つの原則）。照合の状態：未照合（上げた人の分からない写しで読んだ。Rose-Hulman 工科大学の授業資料の写し）。メモは本文照合済としたが、同じ理由でここに置く。

### 見つからない
- 無し。全部 Crossref で書誌を確かめた。

## 5. 状況対応リーダーシップ（Hersey & Blanchard）の検証と批判

原典の記事（1969）の中身は、前のメモの §9。ここでは検証と批判の五本をまとめる。**本文照合済のものは無い。** 本文を読んだのは Graeff 1997 だけで、それも上げた人の分からない写し。

本文を読んだもの（未照合。上げた人の分からない写し。写しの頁）：

- Graeff 1997 が確かめたこと：理論の版の移り変わりを、概念の展開と公刊された実証研究に照らす（p.1）。
- Graeff 1997 が挙げる問題（p.1〜2）：
  - 論理の不整合と内部の不整合。
  - 概念の曖昧さ。とくに maturity（のちの readiness や development level）の測り方。
  - 不完全さ。
  - 版がいくつもあることの混乱。
- Graeff 1997 がまとめた実証（p.8〜9）：公刊された実証は五本で、"very limited support"。
  - Vecchio（1987）：低い maturity では支持。中ほどでは混合。**高い maturity では予測が支持されない**。
  - Norris & Vecchio（1992）：同様の結果。
  - Blank ほか（1990）と Goodson ほか（1989）：**支持されない**。
  - 結び："very weak support for the validity of SLT"。

要旨だけで確かめたもの：

- Vecchio 1987（要旨。途中で切れている）：14 の高校の教員 303 人。上司の型（consideration と initiating structure）、部下の maturity、成績、上司への満足、LMX の質を測った。結果（低い maturity でだけ支持、高い maturity では支持なし）は Graeff 1997 が二次で伝えるもので、本文では確かめていない。
- Graeff 1983（要旨）：仕事に関わる maturity を当てはめる仕組みの概念の曖昧さと、規範のモデルの問題が、実用を大きく狭める。LEAD という測りの道具にも問題がある。理論の批判で、実証ではない。
- Thompson & Glasø 2018（要旨）：ノルウェーの企業の上司と部下の調査。上司の評価と部下の自己評価が一致するとき、SLT の原則は支持される。**食い違うときに部下の自己評価を使え、という Blanchard の示唆は支持されない**。上司の評価の方がよい拠り所になる。

書誌だけのもの：

- Thompson & Vecchio 2009：中身は確かめていない（回答の数と結論は §7）。

この記録の読み：支持されなかったのは、高い maturity での予測、いくつかの研究での理論全体、部下の自己評価を拠り所にする示唆。低い maturity での予測と、上司と部下の見立てが一致するときの原則は、支持された報告がある。

## 6. 前のメモと食い違う所

メモは `.cache/research/flow-patterns/situation-analysis.md`（本体の checkout。git に入らない）。

- Boehm & Turner の五つの要因：メモ（§2）は二次資料だけで書いていた。本（2004）の出版社の見本で確かめた。人の軸の目盛りは、Cockburn の水準の割合（% Level 1B と % Level 2・3）。論文（2003）は今も未照合（有料）。
- Pich ほか 2002：
  - メモ（§7）が書いた三つの型（Variation・Foreseeable・Unforeseeable）は、2006 年のワーキングペーパー（De Meyer, Loch & Pich）のもの。2002 年の論文本体は、曖昧さと複雑さという情報の足り方の二つで立てている。
  - メモに無い限界（規則は未知・実証はまだ。p.1020〜1021）が本文にある。
  - 状態は、メモの要旨照合済から、未照合（上げた人の分からない写しで読んだ）に変わった。本文は読めたが、載せてよい写しでない。
- Perrow 1967：メモの未照合（書誌だけ）から、未照合（有料）に改めた。無料の写しは無い。
- Hersey & Blanchard の批判：メモ（§9）は Graeff 1983・Graeff 1997・Thompson & Vecchio 2009 を書誌だけとしていた。Graeff 1997 は本文（上げた人の分からない写し）、Graeff 1983 は要旨まで読めた。Vecchio 1987 と Thompson & Glasø 2018 を足した。
- Boehm 2002・Cockburn 2000：メモは本文照合済としたが、読んだのは授業資料の写し。この記録では未照合（上げた人の分からない写しで読んだ）として §4 に置いた。
- Shenhar 2001・Howell ほか 2010・Joslin & Müller 2015：メモと同じ要旨照合済のまま。中身の食い違いは無い。

## 7. ChatGPT の回答と食い違った所

回答は `.cache/chatgpt-review/box/flow243-situation/01-reply.md`（本体の checkout。git に入らない）。書誌は、Perrow の頁の終わりのほかは回答と合った。

- Boehm & Turner 2003（A1）：回答の「59 頁の Figure A・Table B」は確かめられない。回答の CiteSeerX の URL は Wayback へ転送され、その写しは 404。ほかの経路にも無料の本文は無い。五つの要因の図と表は、本（2004）の Table 2-4（p.55）と Figure 2-2（p.56）で確かめた。
- Perrow 1967（A2）：回答は 194–208 とするが、Crossref に終わりの頁は無い。
- Pich ほか 2002（A5）：回答は SMU の機関リポジトリを正規の版として挙げた。出版版を CC BY-NC-ND 4.0 で載せていることは確かめたが、PDF は確認画面の向こうで、Wayback に残るのも確認画面。本文は theisrm.org の写しで読んだ。
- Graeff 1997（B1）：回答は Yola の写しを「誌面 PDF」とするが、打ち直した 14 頁の写しで、頁番号も独自。誌面の頁では引けない。
- Maruping ほか 2009（C3）：回答の「進め方についてチームに与えられた裁量を変数とした」はずれている。変数は統制の型（formal＝outcome・behavior、informal＝clan・self）で、裁量（autonomy）は理屈の柱。結果は、要求の変化が大きいとき、アジャイルは outcome control と組むと最も効き、self control と組むと最も効かない（p.393）。
- Joslin & Müller 2015（A6）・Thompson & Vecchio 2009（B2）・Thompson & Glasø 2018（B3）・Serrador & Zadeh（C1）・Gemino ほか 2021（C5）：回答が本文から書いた細部は、本文で確かめられなかった（ResearchGate は 403、StudyLib は 429、T&F は確認画面）。
  - Thompson & Vecchio 2009 の「ノルウェーの 10 社・357 人・80 人」と「2007 年版は 1972 年版より弱い」は確かめていない。
  - Serrador & Zadeh の Exhibit 8・9、「30 人超」、追補の論文は確かめていない。要旨は、目標の明確さ・関与・経験も条件に挙げるが、回答は複雑さと人数だけを書いた。
  - Gemino ほか 2021 の「複雑さ等を考慮した分析」は、要旨には無い。
