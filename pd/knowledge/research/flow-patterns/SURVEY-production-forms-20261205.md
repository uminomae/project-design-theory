# 社会の生産の形と、人数が制約になる業態か（論文の照合）

- 作成：2026-12-05（Claude Opus 5.5）。Issue #243 の調べ。
- 何のための記録か：#241 の論で、状況分析の一つの視点として、生産の形（工業の製造業・ソフトウェア・生成 AI）と、人数が事業の制約になる業態かを大まかに出すための材料。
- 読み方：
  - 「要点」の各行は、原典の記述と頁（HTML の全文で頁の無いものは節）。英語は短い抜き出し。
  - 「この記録の読み」と書いた所は、Claude が原典の記述を並べて推測したもの。原典の主張ではない。
  - 見出しの末尾の（A1）などは、ChatGPT の回答の欄の名前。回答と突き合わせるために残した。
- 材料と照合の状態：
  - 候補は ChatGPT の回答（本体の checkout の `.cache/chatgpt-review/box/flow243-production/01-reply.md`。git に入らない）の 19 本。各本を Crossref と出版社の頁で引き、取れた写しで照らした（照合日 2026-12-05）。
  - 出典は論文（査読誌・査読のある会議論文）に限った。Woodward（1965）と Burns & Stalker（1961）は本なので、出典にしない。その代わりに、Burns 本人が同じ調査を論じた査読誌の論文（Burns 1962）と、Woodward の追試の論文（Collins & Hull 1986）を照らした。Woodward 本人が同じ調査を報告した査読誌の論文は、ChatGPT の回答でも見つかっていない。
  - ワーキングペーパー（NBER・SSRN・arXiv）だけのものは「論文でない」とし、§5 に分けて置いた。論拠にしない。
  - 手元の PDF の置き場：`.cache/raw/flow-patterns/`（本体の checkout。git に入らない）。
  - 頁の書き方：雑誌の頁が分かるものは「p.」、著者稿・原稿は PDF の頁で「PDF p.」。
  - 照合の状態の語は `docs/rules/sources.md` §3。公開ページからは指さない（stance 2-7）。

| 節 | 照合の状態 | 本数 |
|---|---|---:|
| §1 | 本文照合済 | 11 |
| §2 | 要旨照合済 | 4 |
| §3 | 未照合 | 1 |
| §4 | 見つからない | 0 |
| §5 | 論文でない（論拠にしない。要旨照合済） | 3 |

## 0. 要点

- 製造業の技術と組織：監督者一人が受け持つ人数の、生産方式ごとの差は、その下にある規模と作業の複雑さの効果によるもので、技術そのものの説明力は小さい（Collins & Hull 1986、要旨）。有機的な組織ほど革新が多いが、それが一番効くのは小規模・高技術の工場だった（Hull & Hage 1982、要旨）。
- 生成 AI の効き方は、仕事が AI の得意な範囲の内か外かで正にも負にもなる。範囲内の課題では完了が 12.2% 増え、範囲外の課題では正答の割合が約 19 ポイント下がった（Dell'Acqua ほか 2026a、§4・図 5）。
- 伸びは、経験の浅い人・技能の低い人に大きい。顧客対応（Brynjolfsson ほか 2025, p.889）、文章作成（Noy & Zhang 2023, PDF p.5）、ソフトウェア開発（Cui ほか 2026, PDF p.3）で揃っている。
- 人数の代わりに一番近い証拠は、AI を使う一人が AI を使わない二人組と同じ水準の質だった、という実験（Dell'Acqua ほか 2026b, p.1217・p.1225）。ただし一日のワークショップで、二人組までの比較（p.1223）。
- 一人・少人数の会社については、理論の論文（確認と判断が一人に集まることが限界、Retkoceri ほか 2026）と、間接の実証（AI 企業の多い都市ほど一人会社の登記が増える、Liu & Yang 2026。小規模事業者への AI の助言は平均では売上・利益に効かない、Otis ほか 2026）だけだった。
- **人数を一定にして売上が伸び続けたことを示す査読論文は、候補の中に無かった。** 人数と事業の拡大をともに測った一番近いもの（Kim & Conti 2026）はワーキングペーパーで、論拠にしない（§5）。
- 数を読むときの注意：ソフトウェアの事業の利益率（Suarez ほか 2013）と、産業の労働分配率（Autor ほか 2020）は、どちらも人数でなく金額の比率。「一人当たり」の数としては読めない。
- この記録の読み：状況分析の視点としては、「生産の形」を一つの札で決めるより、仕事が定型か・例外が多いか（Perrow 1967 の軸。要旨）、AI の得意な範囲の内か、確認と判断を誰が担うか、を分けて見るほうが、照らした論文に合う。

## 1. 本文照合済

### Burns（1962）Des fins et des moyens dans la direction des entreprises. Politique intérieure et pathologie de l'organisation（A1）
- 書誌：*Sociologie du travail* 4(3), 209–229. [doi:10.3406/sotra.1962.1102](https://doi.org/10.3406/sotra.1962.1102)（Crossref で確認）
- 査読：はい（学術誌の論文）。1962 年当時の審査のやり方は確かめていない。
- 読んだ写し：FGV の雑誌 *Revista de Administração de Empresas* が載せたポルトガル語訳「Política interna e patologia da organização」[https://periodicos.fgv.br/rae/article/download/40799/39559/84262](https://periodicos.fgv.br/rae/article/download/40799/39559/84262)（機関（FGV）の雑誌の OA）。編集部の注に、Sociologie du Travail 1962 年の第 4 年 3 号 209–229 頁に仏語で出た論文を、著者の許しを得て載せる、原文は英語、とある（訳 p.168）。出版社の電子化（Persée）は照合日に 503（保守中）で、仏語の原文は読めていない。
- 照合の状態：本文照合済（訳）。頁は RAE の訳の頁。
- 要点（頁つき）：
  - 注 1 で Burns & Stalker（1961）の第 5・6 章（77–125 頁）を挙げ、それまでの研究のまとめから始める（訳 p.168）。
  - 機械的な組織は比較的安定した状況に、有機的な組織は不安定な状況に合う。この二つの理念型を、技術と商業の変化が速い電子産業の調査から立てた（訳 p.169）。
  - 英国の電子産業の会社の多くは機械的な組織のまま始まり、新しい状況への反応は、組織図に沿って職務をより厳密に定め直すことだった。これを機械的な組織の病理の形と呼ぶ（訳 pp.171–172）。
  - 環境が変わっても機械的から有機的に移らない理由を、個人の会社への関与が仕事の組織だけでなく、社内政治と地位の争い（昇進）にもあることに求める（三つの関与の理論、訳 p.175 以降）。

### Brynjolfsson, Li & Raymond（2025）Generative AI at Work（B1）
- 書誌：*The Quarterly Journal of Economics* 140(2), 889–942. [doi:10.1093/qje/qjae044](https://doi.org/10.1093/qje/qjae044)（Crossref で確認。オンラインは 2025-02-04）
- 査読：はい（学術誌。謝辞に匿名の査読者）
- 読んだ写し：[MIT 経済学部のサイトの PDF](https://economics.mit.edu/sites/default/files/2026-11/GenerativeAIatWork_qjae044.pdf)（大学。中身は OUP の掲載版）
- 照合の状態：本文照合済
- 要点（頁つき）：
  - 顧客対応の担当者 5,172 人に、生成 AI の会話の助手が時期をずらして入った（p.889）。
  - 1 時間に解決する件数で測った生産性が、平均 15% 上がった（p.889。原文 "by 15% on average"）。
  - 経験が浅く技能の低い人は、速さも質も上がった。最も経験があり技能の高い人は、速さが少し上がり、質が少し下がった（p.889）。
  - AI が上手な人のやり方を広めることで、経験の浅い人の学習を早めた、と読む（p.897–899 付近、pp.929–930）。

### Noy & Zhang（2023）Experimental evidence on the productivity effects of generative artificial intelligence（B2）
- 書誌：*Science* 381(6654), 187–192. [doi:10.1126/science.adh2586](https://doi.org/10.1126/science.adh2586)（Crossref で確認）
- 査読：はい（学術誌）
- 読んだ写し：[著者 Noy のサイトの PDF](https://shakkednoy.com/Noy%20Zhang%20NBER%20SI.pdf)（著者稿。Science の形の原稿で、行番号が付く）
- 照合の状態：本文照合済（著者稿。頁は PDF の頁）
- 要点（頁つき）：
  - 職種に合わせた文章作成の課題を大卒の専門職 453 人に出し、半分に ChatGPT を使わせた（PDF p.1、p.3）。
  - 平均の時間は 40% 減り、質は 18% 上がった（PDF p.1）。
  - 人の間の差が縮まり、もとの点が低かった人ほど伸びた（PDF p.5。原文 "Inequality between workers decreased"、PDF p.1）。

### Dell'Acqua, McFowland, Mollick ほか（2026a）Navigating the Jagged Technological Frontier（B3）
- 書誌：*Organization Science* 37(2), 403–423. [doi:10.1287/orsc.2025.21838](https://doi.org/10.1287/orsc.2025.21838)（Crossref で確認。2026 年 3 月号。著者 9 人）
- 査読：はい（学術誌）
- 読んだ写し：[INFORMS の全文 HTML](https://pubsonline.informs.org/doi/10.1287/orsc.2025.21838)（出版社の OA）
- 照合の状態：本文照合済（HTML なので頁は無い。節で示す）
- 要点（節つき）：
  - BCG のコンサルタント 758 人の事前登録した実験。AI なし・GPT-4・GPT-4 と使い方の説明、の三つに無作為に分けた（要旨）。
  - AI の得意な範囲の 18 の課題では、完了した課題が 12.2% 多く、25.1% 速く、質も高かった（要旨、§4 の表 5）。
  - 範囲の外に置いた経営の課題では、正答の割合が対照群の約 84.5% に対し、AI 群は 60% と 70.6%。合わせて約 19 ポイント下がった（§4・図 5）。
  - 見た目に同じ難しさの課題でも、AI で良くも悪くもなる。範囲の外では AI が人の仕事を悪くする（序論・考察）。

### Dell'Acqua, Ayoubi, Lifshitz, Sadun ほか（2026b）The Cybernetic Teammate: A Field Experiment on Generative AI and Teamwork（B4）
- 書誌：*Organization Science* 37(4), 1217–1242. [doi:10.1287/orsc.2025.20702](https://doi.org/10.1287/orsc.2025.20702)（Crossref で確認。2026 年 7 月号。著者 11 人）
- 査読：はい（学術誌。改稿 2025-11-17・2026-03-26 の記録がある）
- 読んだ写し：[共著者 Sadun のサイトの PDF](https://www.raffaellasadun.com/papers/dellacqua-et-al-2026-cybernetic-teammate.pdf)（著者。中身は INFORMS の掲載版で、CC BY 4.0）
- 照合の状態：本文照合済
- 要点（頁つき）：
  - P&G の 791 人を、一人か二人組か、AI ありかなしかの 2×2 に無作為に分けた。本物の製品開発の課題（p.1217）。
  - AI を使う一人は、AI を使わない二人組と同じ水準の質だった（p.1217。原文 "individuals with AI matched the performance of teams without AI"）。
  - AI なしの二人組は AI なしの一人より +0.24 SD、AI ありの一人は +0.37 SD、AI ありの二人組は +0.39 SD（p.1225）。
  - AI があると、研究開発と営業の専門の偏りが減り、釣り合った案になった。気持ちの面の良い反応も増えた（p.1217）。
  - 範囲：一日のオンラインのワークショップで、参加者は 826 人（分析は 791 人）（p.1223）。組織の面の限界は著者も書いている（p.1236）。

### Cui, Demirer, Jaffe, Musolff, Peng & Salz（2026）The Effects of Generative AI on High-Skilled Work（B5補）
- 書誌：*Management Science* 72(11), 9408–9420. [doi:10.1287/mnsc.2025.00535](https://doi.org/10.1287/mnsc.2025.00535)（Crossref で確認。2026 年 11 月号。著者 6 人）
- 査読：はい（学術誌。Crossref の要旨に受理の記録）
- 読んだ写し：[MIT 経済学部のサイトの PDF](https://economics.mit.edu/sites/default/files/inline-files/draft_copilot_experiments.pdf)（大学）。2025 年 2 月の原稿で、掲載版ではない。INFORMS の頁は確認画面で開けず、掲載版の要旨は Crossref で読んで原稿と照らした（数は同じ）。
- 照合の状態：本文照合済（原稿。掲載版の本文は未読。頁は PDF の頁）
- 要点（頁つき）：
  - Microsoft・Accenture・Fortune 100 の匿名の一社の、三つの無作為の実験。会社がふだんの業務として行った（PDF p.1）。
  - 三つを合わせた 4,867 人で、AI を使う開発者の完了した課題が 26.08%（標準誤差 10.3%）増えた（PDF p.1。掲載版の要旨も同じ）。
  - 経験の浅い開発者ほど使い始めが多く、伸びも大きい（PDF p.1）。新しく入った人・下の職位では課題の完了が上がり、長く勤めた人・上の職位では上がらない（PDF p.3）。

### Retkoceri, Hossan & Wolfs（2026）Reconceptualizing the Business Model Canvas for the AI-Augmented Solo Venture（C1）
- 書誌：*Administrative Sciences* 16(11), 538. [doi:10.3390/admsci16110538](https://doi.org/10.3390/admsci16110538)（Crossref で確認。2026-11-02）
- 査読：はい（MDPI の査読誌）。受付 2026-09-14、改稿 10-06、受理 10-07 で、受付から受理まで約 3 週間。
- 読んだ写し：[MDPI の全文 HTML](https://www.mdpi.com/2076-3387/16/11/538)（出版社の OA）
- 照合の状態：本文照合済（HTML なので頁は無い。節で示す）
- 要点（節つき）：
  - 一人の起業家を、外の技術と、仕事を区切った人の力をまとめる役と見る。AI で能力を広げることの限界の条件として、一人で確認する詰まり（"single-human review bottleneck"）を置く（要旨）。
  - この詰まりは、仕事の量・例外の頻度・仕事の重さ・確認の手間が組み合わさって生じる能力の制約で、どの会社でも同じ水準で生じるわけではない。定型で重くない流れなら多く自動化でき、あいまいで重い仕事では早く限界が来る（考察）。
  - 二つの例（§5.5）は、実在の会社でも実地のデータでもない、作った例（"hypothetical"）。
  - 概念の論文で、主張は経験的に確かめる必要があり、AI で組織・従業員・人の責任が要らなくなった証拠ではない、と著者が書く（結論）。

### Liu & Yang（2026）The Emergence of One-Person Companies as Human–AI Socio-Technical Systems（C2）
- 書誌：*Systems* 14(8), 994. [doi:10.3390/systems14080994](https://doi.org/10.3390/systems14080994)（Crossref で確認。2026-08-14）
- 査読：はい（MDPI の査読誌。受付 2026-07-06、受理 08-13）
- 読んだ写し：[MDPI の全文 HTML](https://www.mdpi.com/2079-8954/14/8/994)（出版社の OA。CC BY）
- 照合の状態：本文照合済（HTML なので頁は無い。節で示す）
- 要点（節つき）：
  - 一人会社（OPC）を、創業者・雇った人・AI の代理が仕事を分ける「1 + N + AI」の仕組みと見る。地域の AI の環境の密度が閾値を越えると、一人で価値の連鎖の全部を担える、という仕事のモデルを立てた（要旨）。
  - 中国の主要 35 都市・2019–2024 年（推定は N = 205）。都市の AI 企業の数が 1% 増えると、OPC の新設が約 1.06% 増える。Bartik の操作変数でも頑健（要旨、§4）。
  - 対象は会社法の「自然人一人の有限責任会社」の登記で、略式の一人起業やフリーランスではない（§1、§4.2）。
  - 限界：OPC の存続と成長は設計の外。登記の数は「1 + N + AI」の広い形の控えめな下限。生成の代理が育ったのはデータの最後の数年だけ（§6.4）。

### Otis, Clarke, Delecourt, Holtz & Koning（2026）The Uneven Impact of Generative Artificial Intelligence on Entrepreneurial Performance（C3）
- 書誌：*Management Science*、オンライン掲載 2026-07-10（Articles in Advance。巻・号・頁は Crossref にも無い）. [doi:10.1287/mnsc.2024.06909](https://doi.org/10.1287/mnsc.2024.06909)（Crossref で確認）
- 査読：はい（学術誌）
- 読んだ写し：[INFORMS の全文 HTML](https://pubsonline.informs.org/doi/10.1287/mnsc.2024.06909)（出版社の OA）
- 照合の状態：本文照合済（HTML なので頁は無い。節で示す）
- 要点（節つき）：
  - ケニアの小規模事業の起業家 640 人。半分に WhatsApp で GPT-4 の経営の助手を使わせた。期間は 2023 年 5 月末〜11 月初めの約 5 か月（§1）。
  - 売上・利益の平均の効果は、効果なしを退けられない（要旨・§1）。
  - もとの業績が低い人は AI でほぼ 10% 悪くなり、高い人は 15% を超えて良くなったかもしれない。差は、AI に聞いた問いや助言の中身でなく、どの助言を実行したかから来る（要旨）。
  - 成果は、事業者が自分で答えた週・月の利益と売上を、前に 3 回・後に 4 回集めて指標にした（§3.3）。雇用の人数は成果にしていない。

### Suarez, Cusumano & Kahl（2013）Services and the Business Models of Product Firms: An Empirical Analysis of the Software Industry（C5）
- 書誌：*Management Science* 59(2), 420–435. [doi:10.1287/mnsc.1120.1634](https://doi.org/10.1287/mnsc.1120.1634)（Crossref で確認）
- 査読：はい（学術誌）
- 読んだ写し：[MIT の DSpace の著者の最終稿](https://dspace.mit.edu/entities/publication/02e8eeb4-2acb-4ca5-860b-8bba58002736)（大学・機関リポジトリ。hdl 1721.1/87623。CC BY-NC-SA）
- 照合の状態：本文照合済（著者の最終稿。頁は PDF の頁）
- 要点（頁つき）：
  - 対象はパッケージソフトの会社（SIC 7372）、1990–2006 年（PDF p.3）。
  - 売上のうちサービスの割合と営業利益率の関係は、凸の非線形（PDF p.3。原文 "a convex, non-linear relationship"）。
  - 製品の売上がとても高い会社が最も利益率が高く、サービスが増えると利益率は下がる。サービスが売上の過半に達すると、さらに足すサービスは利益に正に効きはじめる（PDF p.3）。
  - 産業が成熟したという説明だけでは、データを説明しきれない（PDF p.3）。
  - 人数（従業員）は変数にしていない。

### Autor, Dorn, Katz, Patterson & Van Reenen（2020）The Fall of the Labor Share and the Rise of Superstar Firms（C6）
- 書誌：*The Quarterly Journal of Economics* 135(2), 645–709. [doi:10.1093/qje/qjaa004](https://doi.org/10.1093/qje/qjaa004)（Crossref で確認）
- 査読：はい（学術誌。謝辞に匿名の査読者 5 人）
- 読んだ写し：[MIT 経済学部のサイトの PDF](https://economics.mit.edu/sites/default/files/publications/Autor%20et%20al_2020_The%20Fall%20of%20the%20Labor%20Share%20and%20t.pdf)（大学。中身は OUP の掲載版）
- 照合の状態：本文照合済
- 要点（頁つき）：
  - 米国の経済センサスの 1982 年以降の企業のデータを使う（p.645）。
  - 技術や国際化で売上が各産業の最も生産性の高い会社に寄ると、集中が上がる。そうした「スーパースター企業」は値上げ幅が高く、付加価値に占める労働の分が低い（p.645）。
  - 七つの予測を確かめる。売上の集中が上がる、集中が最も上がった産業で労働分配率が最も下がる、下がり方は各社の平均の低下より会社の間の付け替えで起きる、など（pp.645–646）。
  - 付録の表には、部門ごとの一人当たりの売上などの指標もある（PDF p.46）。
  - 労働分配率は金額の比率で、従業員の数とは別の指標。

## 2. 要旨照合済・二次資料のみ

### Collins & Hull（1986）Technology and Span of Control: Woodward Revisited（A2a）
- 書誌：*Journal of Management Studies* 23(2), 143–164. [doi:10.1111/j.1467-6486.1986.tb00417.x](https://doi.org/10.1111/j.1467-6486.1986.tb00417.x)（Crossref で確認）
- 査読：はい（学術誌）
- 読んだ写し：Wiley の頁の要旨。ResearchGate の PDF は 403 で開けず、ほかに OA の写しは見つからなかった（Crossref・OpenAlex・Semantic Scholar）。
- 照合の状態：要旨照合済
- 要点（要旨）：
  - ニュージャージー州の製造業 95 社の生産部門を調べた。
  - 一線の監督者の統制の幅と、Woodward の技術の複雑さの尺度との曲線の関係は、追試でたびたび出てきた。これを説明しようとした。
  - 生産方式で分けたときの統制の幅の違いは、その下にある規模（size）と作業の複雑さ（task complexity）の効果による。
  - 技術（生産方式で測っても、機械の自動化度で測っても）は、統制の幅の違いをほとんど説明しない（原文 "explained little variation"）。

### Hull & Hage（1982）Organizing for Innovation: Beyond Burns and Stalker's Organic Type（A2b）
- 書誌：*Sociology* 16(4), 564–577. [doi:10.1177/0038038582016004006](https://doi.org/10.1177/0038038582016004006)（Crossref で確認）
- 査読：はい（学術誌）
- 読んだ写し：[SAGE の要旨の頁](https://journals.sagepub.com/doi/abs/10.1177/0038038582016004006)（本文は有料。要旨の頁に本文の注 1・2 が出ていた）
- 照合の状態：要旨照合済
- 要点（要旨と注）：
  - 米国の 110 の工場で、有機的なモデルの特徴が革新の頻度とどれだけ相関するかを調べた（要旨）。
  - 社会技術の構造が機械的より有機的なほど、革新の頻度が高い（要旨）。
  - ただし有機的な設計の決まりが一番よく効くのは「小規模・高技術」のすき間で、最善の組み方は一つではない（要旨）。
  - 大規模で複雑でない仕事をする 16 社では、生産の決定の集権が革新の頻度と +.70 で相関した（注 1）。標本の工場はみな従業員 100 人を超える（注 2）。

### Perrow（1967）A Framework for the Comparative Analysis of Organizations（A3）
- 書誌：*American Sociological Review* 32(2), 194–（Crossref は始めの頁だけ）. [doi:10.2307/2091811](https://doi.org/10.2307/2091811)（Crossref で確認）
- 査読：はい（学術誌）
- 読んだ写し：要旨を OpenAlex で読んだ。ChatGPT が挙げた ResearchGate の写しは 403 で開けなかった。
- 照合の状態：要旨照合済
- 要点（要旨）：
  - 組織を技術（原材料に施す仕事）で捉える。技術には、別々に変わる二つの面がある。扱う例外の数と、探索が分析できる手順かどうか。
  - 例外が多く探索が分析できないものが非定型、例外が少なく分析できるものが定型。残りの組み合わせが職人型と技術者型。
  - 仕事の構造（統制と調整、管理の三つの層）は技術によって変わり、社会の構造は技術と仕事の構造に結びつく。
  - 競い合う組織理論は、それぞれ特定の技術の組織にだけ当てはまる、と見れば使い分けられる。

### Hietala, Kontio, Jokinen & Pyysiäinen（2004）Challenges of Software Product Companies: Results of a National Survey in Finland（C4）
- 書誌：*10th International Symposium on Software Metrics, 2004. Proceedings*, 232–243. [doi:10.1109/METRIC.2004.1357906](https://doi.org/10.1109/METRIC.2004.1357906)（Crossref で確認）
- 査読：はい（会議の論文。Aalto 大学の研究の頁が査読のある会議論文と書く。照合日に確認）
- 読んだ写し：IEEE Xplore の頁の要旨と、そこで読めた序論の頭（本文は要ログイン）。CiteSeerX の URL は Wayback の 404 へ転送され、typeset.io は 403。OpenAlex・Semantic Scholar は closed。
- 照合の状態：要旨照合済
- 要点（要旨）：
  - フィンランドのソフトウェア製品の会社がどう育ってきたかを調べた、全国の調べ。
  - 成長の一番の難しさは技術でなく、経営とマーケティング。
  - 一番大事な改善は、製品化の度合いと、人の力の水準を上げること。若い会社には、他社とつながる力が大事。
  - 序論の頭：ソフトウェアはほぼゼロの限界費用で複製できるが、実際は顧客ごとの手直しがあり、届ける費用がゼロになることはまれ。

## 3. 未照合

### Miller, Glick, Wang & Huber（1991）Understanding Technology-Structure Relationships: Theory Development and Meta-Analytic Theory Testing（A2c）
- 書誌：*Academy of Management Journal* 34(2), 370–399. [doi:10.2307/256447](https://doi.org/10.2307/256447)（Crossref で確認。Crossref にあるのは JSTOR の DOI。著者・年・巻・号・頁は回答と一致）
- 査読：はい（学術誌）
- 読んだ写し：無し。AOM の頁も JSTOR の頁も確認画面で止まった。OpenAlex の要旨は頭の一文で切れている。
- 照合の状態：未照合（確認画面）。書誌は確定。
- 要点：頭の一文だけ読めた。技術と構造の関係のモデルは、ふつう技術の変数一つ・構造の変数一つ・条件の変数一つに限られる、という書き出し。業種の混ぜ方や分析の単位についての中身は確かめていない。

## 4. 見つからない

- 無し。2025〜2026 年の論文も含め、19 本とも Crossref（arXiv は DataCite）と出版社の頁で実在を確かめた。

## 5. 論文でない（ワーキングペーパー・プレプリント。論拠にしない）

査読誌・査読のある会議への掲載が確かめられなかったもの。中身の確かめは要旨までにとどめた。

### Peng, Kalliamvakou, Cihon & Demirer（2023）The Impact of AI on Developer Productivity: Evidence from GitHub Copilot（B5）
- 書誌：arXiv:2302.06590. [doi:10.48550/arXiv.2302.06590](https://doi.org/10.48550/arXiv.2302.06590)（DataCite の登録で確認。Crossref には無い。Crossref を題で引いても掲載誌の版は無かった）
- 査読：いいえ（arXiv のプレプリント）
- 読んだ写し：[arXiv](https://arxiv.org/abs/2302.06590)（著者が置いた）
- 照合の状態：要旨照合済
- 要点（PDF pp.1–2）：JavaScript で HTTP サーバーを作る一つの課題で、Copilot を使う群は 55.8% 速く終えた（95% 信頼区間 21〜89%）。経験の少ない人・年長の人・一日に長くプログラムを書く人ほど得をした。

### Hoffmann, Boysel, Nagle, Peng & Xu（2024）Generative AI and the Nature of Work（B6）
- 書誌：SSRN. [doi:10.2139/ssrn.5007084](https://doi.org/10.2139/ssrn.5007084)（Crossref で確認。同じ題の 10.2139/ssrn.5046259 もある）。HBS Working Paper 25-021。Crossref を題で引いても掲載誌の版は無かった。
- 査読：いいえ（ワーキングペーパー）
- 読んだ写し：[HBS の PDF](https://www.hbs.edu/ris/Publication%20Files/25-021_491efe26-e444-4e02-b58e-f27300cde12f.pdf)（大学。2025-04-18 の版）
- 照合の状態：要旨照合済
- 要点（要旨・PDF p.3）：Copilot を使えるようになると、開発者はコーディングへ時間を移し、プロジェクト管理から離れる。理由は、共同より一人の作業が増えたこと、活用より探索が増えたこと。著者は組織の階層が平らになる余地を読む。

### Kim & Conti（2026）Generative AI and Venture Scaling（C補）
- 書誌：SSRN. [doi:10.2139/ssrn.7036700](https://doi.org/10.2139/ssrn.7036700)（Crossref で確認。Crossref を題で引いても掲載誌の版は無かった）
- 査読：いいえ（ワーキングペーパー）
- 読んだ写し：SSRN の頁は確認画面で開けなかった。要旨は Crossref の記録で読んだ。
- 照合の状態：要旨照合済
- 要点（要旨）：
  - 事業の拡大では、外への産出を増やすには人とお金を同じだけ増やす必要がある、という難しさがあり、それを生成 AI がどう変えるかを見る。
  - 米国のソフトウェアの新興企業の 2018–2024 年のパネル。ChatGPT の公開を軸にした差の差の推定。
  - 生成 AI を入れても、採用と資金調達には有意な効果が無い。代わりに、補い合う技術の導入、サイトへの訪問、商用化の速さが伸びる。
  - 総人員は変わらないが、若手の職から上の職へ構成が移り、社内の昇進が増える。成果の指標は訪問と商用化で、売上の額ではない。

## ChatGPT の回答と食い違った所

回答は `.cache/chatgpt-review/box/flow243-production/01-reply.md`（本体の checkout。git に入らない）。

- Burns（1962）：回答は Persée の仏語の誌面を挙げたが、照合日は 503 で開けず、FGV のポルトガル語訳で読んだ。1961 年の共著の第 5・6 章への参照は、訳で確かめた。
- Collins & Hull（1986）：回答は「共著者 Paul Collins が ResearchGate に置いた誌面 PDF」とするが、403 で開けず、上げた人も中身も確かめていない。回答の「生産部門の規模」は、要旨では "size" とだけあり、何の規模かは確かめていない。
- Miller ほか（1991）：回答の DOI 10.5465/256447 は Crossref の API では見つからず、Crossref にあるのは 10.2307/256447（doi.org では後者へ転送される）。回答の要約の中身は確かめられていない。
- Perrow（1967）：回答の頁「194–208」は、Crossref が始めの頁しか持たないので確かめられない。回答の挙げた写しは、ResearchGate で別の人（Etzioni）の別の題の項目に置かれた JSTOR の写しで（回答自身もそう書く）、開けなかった。開けたとしても上げた人の分からない写しになる。
- Hietala ほか（2004）：回答の「図 7：製品の売上が 100 万ユーロを超える会社群で、一人当たりの売上が 10 万ユーロを超えた」は、本文を読めず確かめられない。回答の挙げた CiteSeerX の URL は開けなかった。
- Cui ほか（2026）：回答は「著者稿 PDF」とするが、読めたのは受理より前の 2025 年 2 月の原稿。数は掲載版の要旨と同じ。
- Dell'Acqua ほか（2026b）：食い違いは無い。ただし「人数の代わり」の証拠になるのは、二人組まで・一日の課題という範囲。
- Liu & Yang（2026）：回答の「従業員ゼロ・売上・各社の AI 利用はこの指標からは分からない」は、登記の指標なので測っていないのは確か。ただし §6.4 が限界として書くのは、存続・成長と法の形の範囲で、回答の文をそのまま書いているのではない。
- Hoffmann ほか（2024）：回答の挙げた共著者の業績書（Management Science で修正・再投稿の段階）は開いていない。
- Kim & Conti（2026）：要旨の「若手の職が減り、上の職が増える」構成の移りを、回答は書いていない。
- 見つからなかったもの：回答も、Woodward 本人の査読誌の論文と、従業員ゼロまたは一定の同じ会社を追って AI の導入後に売上が続けて増えたことまで確かめた研究を、見つけていない。この記録の照合でも同じだった。
