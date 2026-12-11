# 信頼の定義の原典の照合：心理学・発達と愛着・人と自動化（AI）・神経

- 日付：2026-12-11
- 受け持ち：「信頼とは」の概念ページのための、信頼の定義の原典の照合のうち、心理学・発達と愛着・人と自動化（AI）・神経
- 照合の状態の語は `docs/rules/sources.md` §3 のとおり。引用は一つの文献につき 15 語以内を一つまで。ほかは要約
- 道具：`scripts/find-source.sh find`（Crossref・OpenAlex・Semantic Scholar・Europe PMC・Wayback）。Unpaywall と CORE は、連絡先とキーが無いので飛ばした。Europe PMC は今日は 503 が多かった。Internet Archive は一時止まっていた時間があった
- 取った PDF は本体の checkout の `.cache/raw/trust-def/`（git の外）に置いた：`Lee_2004_trust-in-automation.pdf`・`Glikson_2020_trust-in-AI.pdf`・`Simpson_2007_psychological-foundations-of-trust.pdf`・`KingCasas_2005_getting-to-know-you.pdf`。find と fetch の記録は本体の `.cache/raw/find-ledger.md` に道具が足した
- repo のファイルは直していない。commit していない

## まとめの表

| # | 文献 | 照合の状態 | 一行の要約 |
|---|---|---|---|
| 1a | Erikson 1950 *Childhood and Society* | 本文照合済（OCR の文字で読んだ。Digital Library of India の写し。下の注意） | 基本的信頼は、外の与え手の同じさと続きにたよれること、と自分を信頼できることの両方。乳児期の自我の最初の課題（pp.219–221） |
| 1b | Erikson 1959 *Identity and the Life Cycle* | 未照合（書籍。Internet Archive は貸出と、上げた人の分からない写しだけ） | ― |
| 2 | Rotter 1967 | 二次資料のみ（小杉・山岸 1998 の引用。as の A12 のまま） | 他者の言葉・約束をあてにできるという、一般化された期待（原典 p.652 とされる） |
| 3 | Rempel, Holmes & Zanna 1985 | 要旨照合済（OpenAlex の要旨。A12 のまま） | 相手の動機への帰属で分けた三つの次元（予測できる・頼れる・信じる）。関係の育ちとともに順に現れる |
| 4 | Lee & See 2004 | 本文照合済（著者稿の印刷前の版。大学の研究室のサイトの写しの Wayback の記録） | 信頼は、不確かさと傷つきうる場面で、相手が自分の目標の達成を助けるという態度。依存は行動。較正・解像度・特定性で信頼の適切さを測る |
| 5 | Hoff & Bashir 2015 | 要旨照合済（OpenAlex と Europe PMC の要旨） | 自動化への信頼のばらつきを、気質・状況・学習の三層に分けた体系的レビュー（2002〜2013 の 127 研究） |
| 6 | Glikson & Woolley 2020 | 本文照合済（出版社の版の PDF。大学の教員の授業用の写しの Wayback の記録） | 定義は Mayer ら 1995 を採る。AI への信頼を認知的信頼と情動的信頼に分け、AI の表れ方（ロボット・仮想・埋め込み）と機械の知能の高さで整理 |
| 7 | King-Casas ら 2005 | 未照合（上げた人の分からない写しで読んだ。pp.78–83。学会の会場のサイトの写し） | 多回の信頼ゲームで、相手の互恵が次の信頼を予測し、受け手の尾状核の「信頼の意図」の反応が評判の形成につれて 14 秒前へ移る |
| 8 | Fonagy & Allison 2014 ほか（認識の信頼） | 本文照合済（既存の記録。照らし直していない） | 他者から伝えられた知識を、信頼でき・一般化でき・自分に関わるものとして受け取る構え |
| 9a | Simpson 2007 | 本文照合済（出版社の版。著者の大学のサイトの写しの Wayback の記録）。A12 の要旨照合済から上がる | 二者の信頼の過程の模型。負荷の試し（strain test）の場面で、相手が自分の利害より関係を取るのを見て信頼が育つ |
| 9b | Bowlby・Ainsworth（安全基地） | 本文照合済（既存の記録。場所だけ） | ― |

## 1. Erikson の基本的信頼（basic trust vs. basic mistrust）

### repo の中の既存の記録（grep の結果）

- `pd/knowledge/research/comprehension-debt/READER-comprehension-debt.md` 604 行：*Childhood and Society*（1950 初版）を、インド政府の事業 Digital Library of India のスキャン（https://archive.org/details/dli.ernet.19961 。原本は BITS Pilani の図書館）で、OCR の文字で読んでいる。ただし引いているのは親密と孤立・生殖性（pp.229・231）で、基本的信頼の節は照らしていない。
- `as/evidence/evidence-A12-trust-definition-and-long-motives.md` 45 行・509 行：「Erikson の基本的信頼の論（書籍）」は埋まらないものとして残っている。欠損駆動思考の調べでも書籍で読めていない、と書く。
- `as/evidence/evidence-A06-relationship-and-trust.md` 62 行：Erikson（1959）は本文照合済でないので論に立てていない。
- 本体の `.cache/raw/find-ledger.md`（2026-11-10 #105 組 B）：1950・1959 とも、Internet Archive は貸出だけ。HathiTrust は検索のみ。is.muni.cz の授業の PDF はログイン。IA に個人の写し（identity-and-the-life-cycle-erik-homburger-erikson-dr-furqan-library・権利未確認）。
- `pd/knowledge/research/psychological-well-being/READER-psychological-well-being.md` 78 行：Ryff & Keyes 1995 の中で Erikson (1959) の名が出るだけ（二次）。`READER-psychological-safety-en.md` 199 行は、たどった文献に Erikson が出ない、と書くだけ。
- `pd/knowledge/research/trust/` の 2026-03-26 の調べ（codex・chatgpt）は、Erikson の名と書誌を挙げるだけで、本文の照合は無い。

### 今回読んだもの（1950）

- 書誌：Erikson, E. H. (1950). *Childhood and Society*. New York: W. W. Norton. DOI なし（本）。
- 読んだ写し：Internet Archive の `dli.ernet.19961`。メタデータは「Source: Digital Library of India／Scanning Centre: C-DAC, Noida／Source Library: Central Library, Bits-Pilani」、出版者 W. W. Norton、1950。OCR の文字 https://archive.org/download/dli.ernet.19961/19961-Childhood%20And%20Society_djvu.txt で読んだ。
- 写しの性格：インド政府の事業（Digital Library of India）のスキャン。Internet Archive へ上げたのは個人の名のアカウント。1950 年の本で著作権は切れていない。comprehension-debt の READER はこの写しを公的機関の写しとして本文照合済にしている。それに合わせて「本文照合済（OCR の文字で読んだ）」と書くが、公開に出す前に、この写しを §5-8 の「公的機関」に入れてよいかを司令塔・pjdhiro が確かめるとよい。
- 照合の状態：本文照合済（OCR の文字で読んだ。pp.219–221。上の性格を添える）。

### 定義の要約（第 7 章「Eight Stages of Man」の 1「Trust vs. Basic Mistrust」、pp.219–221）

- 赤子の社会的な信頼の最初の現れは、飲む・眠る・出すことのたやすさ。最初の社会的な達成は、母が見えなくなっても過度の不安や怒りなしにいられること。母が「an inner certainty as well as an outer predictability」になったからだ、と書く（p.219）。
- 信頼の全体の状態は、外の与え手の同じさと続きにたよることを学んだだけでなく、自分の器官が衝動に対処できると自分を信頼できること、自分が与え手に警戒されないくらい信頼に値すると思えることを含む（p.220）。
- Benedek の confidence に重なるが、より素朴さと相互性があるので trust の語を選ぶ、と書く（p.220）。
- 基本的信頼と基本的不信の葛藤を解く型を固めることが自我の最初の課題で、母の世話の課題。信頼の量は食べ物や愛情の量でなく、母との関係の質で決まる。文化の生き方の枠の中での、赤子の必要への細やかな世話と、母自身の信頼に値する確かさの組み合わせ（p.221）。

### 他の論との違いで要る点

- 信頼を、特定の相手への期待や態度（Rotter・Rempel・Lee & See）でなく、自我の発達の最初の課題として、世界の同じさ・続きへの内側の確かさとして書く。対象は人に限らず、「mere existence」への信頼（p.221）。
- 外の与え手への信頼と、自分への信頼（自分の器官・自分が信頼に値すること）が一つの状態に入っている。自分への信頼を含む点が、対人信頼・自動化への信頼の定義と違う。
- 「予測できること（predictability）」の語を、Rempel ら 1985 と同じく使うが、Erikson では内側の確かさと外の予測可能の対で書かれる。
- 1959 *Identity and the Life Cycle* は読めていない：未照合（書籍。Internet Archive は貸出と、上げた人の分からない写しだけ。台帳 2026-11-10）。今回は探し直していない。

## 2. Rotter (1967) 一般化された期待

- 書誌：Rotter, J. B. (1967). A new scale for the measurement of interpersonal trust. *Journal of Personality*, 35(4), 651–665. DOI 10.1111/j.1467-6494.1967.tb01454.x（Crossref で一致。2026-11-11 の台帳 A12-C03）。
- 今回試した経路：ウェブ検索（無料の写しなし。ResearchGate・academia.edu は開いていない）、OpenAlex（oa_status=closed・要旨なし）、PubMed（4865583。索引だけで、今回は頁がクッキーの確認で開けなかった）。2026-11-11 の find（Crossref・OpenAlex・Semantic Scholar・Europe PMC）でも無料の写しは無い。
- 照合の状態：二次資料のみ（小杉・山岸 1998, p.350 の引用。原典 p.652 とされる。as の A12 §2 のまま）。原典の英文は読めていない。
- 定義の要約（二次）：他者の言葉・約束・口頭や書面の言明があてにできるという、個人や集団の持つ期待（小杉・山岸 1998, p.350 による）。他者一般への期待として、尺度で測る（対人信頼尺度）。
- 他の論との違いで要る点：特定の相手でなく他者一般への一般化された期待（気質の見方）。Simpson 2007（p.264）は、信頼の研究の早い時期の「気質の（人に中心を置く）」見方の代表として Rotter（1971）を挙げ、1980 年代からの特定の相手への見方（Rempel ら）と対にする（下の 9a）。Lee & See 2004 も、人と人の信頼の論拠に Rotter 1967 を挙げる（著者稿 p.2）。

## 3. Rempel, Holmes & Zanna (1985) predictability・dependability・faith

- 書誌：Rempel, J. K., Holmes, J. G., & Zanna, M. P. (1985). Trust in close relationships. *Journal of Personality and Social Psychology*, 49(1), 95–112. DOI 10.1037/0022-3514.49.1.95（Crossref で一致。台帳 A12-C02）。
- 今回試した経路：ウェブ検索（本文の写しは見つからず。York 大学の頁の PDF は尺度の項目だけで論文ではない。Rempel 本人の 2025 年の Sydney Symposium の章 https://sydneysymposium.unsw.edu.au/2025/chapters/RempelSSSP2025.pdf は別の文献で、今回は開いていない）。OpenAlex の要旨を読み直した。
- 照合の状態：要旨照合済（OpenAlex の要旨。as の A12 §5 のまま）。本文：未照合（有料）。
- 定義の要約（要旨）：親しい関係の信頼の理論模型。相手の動機についての帰属の種類で、三つの次元を分ける。三つは関係の育ちの段階に沿って現れる。既に続いている組の調査で、信頼尺度の「predictability, dependability, and faith components represent distinct and coherent dimensions」が出た。愛と幸福は、faith（信じること）と、相手の内発的な動機への帰属に強く結びついた。
- 他の論との違いで要る点：信頼を、相手の動機への推論（帰属）として、関係の中で段階的に育つものとして書く。特定の相手への見方の起点（Simpson 2007, p.264）。Lee & See 2004 は、自動化への信頼の三つの基盤（performance・process・purpose）を、この系の対人の次元に対応させる（process は dependability と integrity に、purpose は faith と benevolence に近い。著者稿 pp.11–12）。

## 4. Lee & See (2004) 信頼の較正・解像度、態度としての信頼と行動としての依存

- 書誌：Lee, J. D., & See, K. A. (2004). Trust in automation: Designing for appropriate reliance. *Human Factors*, 46(1), 50–80. DOI 10.1518/hfes.46.1.50.30392（Crossref で一致。出版社の頁の表記は 10.1518/hfes.46.1.50_30392）。
- 読んだ写し：オハイオ州立大学の認知システム工学研究室（CSEL）のサイトに置かれていた著者稿の Wayback の記録（2017-08-29）https://web.archive.org/web/20170829141251/http://csel.eng.ohio-state.edu/productions/intel/research/trust/Lee%20&%20See%20Trust%20Review.pdf 。頭に「Human Factors (In press)」、著者の所属はアイオワ大学。39 頁の原稿で、誌面の頁は無いので原稿の頁で書く。今のサイトは証明書の不一致で開けなかった。ほかに、アアルト大学の授業の頁の写し（mycourses.aalto.fi・誌面に見えるが授業用で、ログインの恐れ）があったが、開いていない。
- 写しの性格：著者稿（印刷前の版）。上げたのは著者の大学でなく、別の大学の研究室。§5-8 の「大学（研究室）に置かれた写し」に当たる。
- 照合の状態：本文照合済（著者稿。大学の研究室のサイトの写しの Wayback の記録。頁は原稿の頁）。
- 定義の要約：
  - 信頼は、不確かさと傷つきうること（vulnerability）で特徴づけられる場面で、ある行為者（agent）が個人の目標の達成を助けるだろう、という態度（著者稿 p.2・p.6 で同じ定義）。行為者は自動化でも人でもよい。
  - 信念→態度→意図→行動の枠で、「trust is an attitude and reliance is a behavior」（著者稿 p.5）。信頼は信念と、依存する意図のあいだに立つ。信頼を意図や行動として扱うと、作業負荷や自信など、ほかの要因の効果と混ざる（同）。
  - 適切な信頼は、較正（calibration：信頼と自動化の能力の一致。超えれば過信、足りなければ不信）、解像度（resolution：信頼の判断が能力の違いをどれだけ細かく見分けるか）、特定性（specificity：機能ごと・時間ごとに信頼が分かれているか）で書く（著者稿 p.7）。
  - 信頼の基盤は performance（何をするか）・process（どう動くか）・purpose（なぜ作られたか）（著者稿 pp.11–12）。信頼は分析的・類推的・情動的の三つの過程で形づくられ、情動の過程の影響が大きい（著者稿 p.14）。
- 他の論との違いで要る点：信頼（態度）と依存（行動）を分けることが芯。対人の信頼の定義（Rotter・Rempel・Mayer ら）を、人でない行為者に広げ、目標の達成に向いた関係として書く。「適切さ」（較正）という、信頼の量でなく合い方の物差しを足した点が、他の心理学の定義に無い。要旨は、組織・社会学・対人・心理・神経の見方から信頼を見渡すと書く（著者稿 p.1）。

## 5. Hoff & Bashir (2015) 気質・状況・学習の三層

- 書誌：Hoff, K. A., & Bashir, M. (2015). Trust in automation: Integrating empirical evidence on factors that influence trust. *Human Factors*, 57(3), 407–434. DOI 10.1177/0018720814547570（Crossref で一致。Crossref の年はオンライン先行の 2014、巻号は 2015）。
- 今回試した経路：find（Crossref・OpenAlex は closed・Semantic Scholar に OA の PDF なし・Europe PMC は 503）、Wayback CDX（ideals.illinois.edu は題の語が当たっただけの別の文献 4 件。experts.illinois.edu は 504）、ウェブ検索（無料の写しなし。イリノイ大学の研究者の頁は書誌だけ）。
- 照合の状態：要旨照合済（OpenAlex と Europe PMC の要旨で、同じ文を確かめた）。本文：未照合（有料）。
- 定義の要約（要旨）：2002 年 1 月〜2013 年 6 月の、人が自動化と目標のために関わる実験の研究を体系的に見渡し、101 本・127 研究を入れた。人と自動化の信頼に「three layers of variability」（気質の信頼・状況の信頼・学習された信頼）があるとし、模型にまとめた。信頼は、人が自動化にたよる意思をしばしば決める変数、と背景に書く。信頼と依存の結びつきの強さを変える環境の条件も挙げる。
- 他の論との違いで要る点：信頼の定義を新しく立てる論ではなく、信頼のばらつきの出どころを層に分ける論。気質の層は Rotter の一般化された期待の系に、学習の層は Lee & See の較正の系に重なる（この重なりは今回の見立てで、本文で確かめていない）。Glikson & Woolley 2020（p.630）は、技術への信頼は新しい技術への肯定の偏りから始まり、誤りに会うにつれて下がりうる、という Hoff & Bashir の論を紹介する（二次）。

## 6. Glikson & Woolley (2020) AI への人の信頼

- 書誌：Glikson, E., & Woolley, A. W. (2020). Human trust in artificial intelligence: Review of empirical research. *Academy of Management Annals*, 14(2), 627–660. DOI 10.5465/annals.2018.0057（Crossref で一致）。
- 読んだ写し：コロラド大学ボルダー校の教員の授業用のフォルダ（leeds-faculty.colorado.edu/dahe7472/OB 2022/）に置かれた PDF の Wayback の記録（2026-10-01）https://web.archive.org/web/20261001132213/https://leeds-faculty.colorado.edu/dahe7472/OB%202022/glickson%202021.pdf 。頭の頁に誌名・巻号・頁・DOI があり、出版社の組版の版。今のサイトは証明書の問題で取れなかった。
- 写しの性格：授業用の写し。権利は未確認。ただし誌名・頁・DOI の見える出版社の版の PDF なので、スキルの表の「授業・個人の頁」の行により本文照合済としてよい。
- 照合の状態：本文照合済（出版社の版。授業用の写しの Wayback の記録）。
- 定義の要約：
  - 自前の定義は立てず、Mayer ら 1995 の定義（相手を監視・統制できなくても、相手が自分に大事な行為をするという期待に基づき、相手の行為に対して傷つきうることを受け入れる意思）を採る。人と人に限らないので技術にも当てられるから、と書く（p.630）。
  - 組織の研究は信頼を合理的な評価の構成概念としてきたが、情動にも左右されるとして、McAllister 1995 に倣い、認知的信頼（相手の頼れること・能力の知覚に基づく）と情動的信頼を分ける（p.630）。
  - 要旨：AI の表れ方（ロボット・仮想・埋め込み）と機械の知能の高さを信頼の前の条件とし、具体性（tangibility）・透明性・信頼性・即応性（immediacy）が認知的信頼に、「the role of AI's anthropomorphism specifically for emotional trust」を見た（p.627）。信頼の測り方のばらつきと、短期・少数・実験への偏りを限界に挙げる（同）。
- 他の論との違いで要る点：定義は組織の論（Mayer ら）から借り、AI の側の性質で信頼を整理する。Lee & See・Hoff & Bashir と同じく、低すぎる信頼は不使用、高すぎる信頼は誤用につながる、と書く（p.630）。認知と情動の二つに分ける点が、Lee & See の三つの過程（分析・類推・情動）と比べられる。

## 7. King-Casas ら (2005) 尾状核と信頼の意図

- 書誌：King-Casas, B., Tomlin, D., Anen, C., Camerer, C. F., Quartz, S. R., & Montague, P. R. (2005). Getting to know you: Reputation and trust in a two-person economic exchange. *Science*, 308(5718), 78–83. DOI 10.1126/science.1108062（Crossref で一致）。
- 今回試した経路：find（OpenAlex は closed・Semantic Scholar に OA の PDF なし・Europe PMC は 503）、カリフォルニア工科大学の著者の記録（authors.library.caltech.edu/records/56chb-nv534。書誌だけでファイルなし）、ウェブ検索。
- 読んだ写し：カナダの研究機関 CIRANO のサイトにある、2005 年の Economic Science Association の会議の「philo_session」のフォルダの PDF https://cirano.qc.ca/ESA2005/philo_session/km3.pdf 。中身は Science の誌面（pp.74–83 の組版。前の論文の終わりの頁を含む 6 頁）。Wayback には無かった。
- 写しの性格：会議の会場のサイトに置かれた誌面の写し。上げた人と権利は未確認（著者・大学・出版社の置き場ではない）。
- 照合の状態：未照合（上げた人の分からない写しで読んだ。pp.78–83）。読んだのは要旨（p.78）・頭の段（p.78）・結果（pp.79–81）。
- 定義の要約：
  - 信頼は、強制のない場で、送り手が受け手に渡すお金の額として操作的に定義する（p.78。Berg らの信頼ゲームの系）。10 回続けて同じ二人が遊ぶ形にし、評判ができるのを見る。
  - 投資者の互恵（相手の返し方への応じ方）が、相手の次の信頼をいちばん強く予測した。受け手の脳では尾状核の頭だけが、善意の互恵に悪意の互恵より強く反応した（pp.78–79）。
  - その反応の大きさは、次の回の「intention to trust」と相関し、評判ができるにつれて、その反応の頂が相手の決定を見た後から見る前へ、14 秒前に移った（要旨・pp.80–81）。強化学習の報酬予測誤差の時間の移りに似る、と書く。
- 他の論との違いで要る点：信頼を態度や期待でなく、ゲームでの預け方という行動で定義し、脳の反応を「信頼の意図」と呼ぶ。Lee & See の分け方では、行動（依存）と意図の側を測っている。神経の論として、信頼を報酬の予測と学習の過程に重ねる。公開の確かめ先にするには、出版社・著者・大学の写しを別に探す必要がある（Science の著者稿は PMC に無かった）。

## 8. Fonagy の認識の信頼（epistemic trust）——場所だけ（照らし直していない）

- `pd/knowledge/research/knowledge-trust/SOURCES-knowledge-trust.md` 16 行・109 行：Fonagy & Allison 2014 *Psychotherapy* 51(3)、本文照合済（ユニバーシティ・カレッジ・ロンドンの機関リポジトリの著者稿 https://discovery.ucl.ac.uk/1428567/1/Fonagy_and_Allison_Mentalizing_in_the_therapeutic_relationship_FINAL_180214_template_Applied.pdf 。著者稿の頁）。
- `as/evidence/evidence-A12-trust-definition-and-long-motives.md` §4「認識の信頼」（159〜184 行）：Fonagy & Allison 2014（DOI 10.1037/a0036505・著者稿 pp.3–5・10）、Fonagy ら 2017（DOI 10.1186/s40479-017-0062-8・PMC5387344）、Campbell ら 2021（DOI 10.1371/journal.pone.0250264・PMC8051785）、Sperber ら 2010（DOI 10.1111/j.1468-0017.2010.01394.x・著者のサイトの出版社の版の Wayback の記録）。四本とも本文照合済。
- 定義（A12 の記録から）：他者から伝えられた新しい知識を、信頼でき・一般化でき・自分に関わるものとして考える意思（著者稿 p.4）。認識の警戒は身を守る疑い（著者稿 p.5）。愛着とは進化の上で別の過程（著者稿 p.5）。
- 他の論との違いで要る点：信頼の対象が人や機械の行為でなく、伝えられる知識。Erikson・Bowlby の愛着の系と結びつけるが、著者自身が二つを別の過程と書く。

## 9. 余力の分

### 9a. Simpson (2007) Psychological foundations of trust

- 書誌：Simpson, J. A. (2007). Psychological foundations of trust. *Current Directions in Psychological Science*, 16(5), 264–268. DOI 10.1111/j.1467-8721.2007.00517.x（Crossref で一致。台帳 A12-C04）。
- 読んだ写し：ミネソタ大学の教養学部の教員名簿（apps.cla.umn.edu）に置かれていた PDF の Wayback の記録（2017-08-09）https://web.archive.org/web/20170809105651/https://apps.cla.umn.edu/directory/items/publication/286626.pdf 。出版社の版（誌名・巻号・頁・APS の著作権の表示あり）。今の URL は大学の頭の頁へ転送されて無い。A12 の時（2026-11-11）は「有料か案内だけ」と出て、Wayback を引いていなかった。
- 写しの性格：著者の大学のサイトの出版社の版の、Wayback の記録。
- 照合の状態：本文照合済（出版社の版。著者の大学のサイトの写しの Wayback の記録。pp.264–266 を読んだ）。as の A12 では要旨照合済なので、A12 を直すときは上げられる。
- 定義の要約：
  - 信頼は、人の「loftiest hopes and aspirations with their deepest worries and fears」を突き合わせる（p.264）。愛着理論（Bowlby 1969）と Erikson（1963）の心理社会的発達の理論が、早い時期の信頼が大人の関係の土台になるという前提に立つ、と書く（同）。
  - 信頼の見方は二つ：早い時期の気質の見方（他者一般が頼れる・協力的だという一般の信念と態度。Deutsch 1973・Rotter 1971）と、1980 年代からの二者の見方（相互に依存する特定の相手への心理的な状態・向き。Rempel ら 1985）（p.264）。信頼は「私・あなた・X をすること」の三つの項の関数（pp.264–265）。
  - 四つの原理と二者の信頼の模型：負荷の試しの場面で相手が自分の利害に反して関係を取るか（動機の変換）を見て信頼を測る。そうした場面は日常に自然に起き、人は入り・変え・作りもする。愛着の向き・自尊心・自己の分化が信頼の育ちに効く。両者の気質と行為を見ないと分からない（p.265）。模型は、場面に入る→動機の変換と共同の決定→帰属・感情・見込み→信頼の知覚→安全の感じ（felt security）（p.266）。
- 他の論との違いで要る点：Rotter（気質）と Rempel（特定の相手）を一つの過程の模型にまとめ、愛着（安全の感じ）につなぐ。信頼を、確かめの場面を通る動的な過程として書く。

### 9b. Bowlby・Ainsworth の安全基地と信頼——場所だけ

- `pd/knowledge/research/love-driven-dev/READER-love-driven-dev.md`：第五部（899 行の部の頭。Love の前に信頼と安心を心理学の視点で分ける部）の章「愛着と信頼は、どう違うのか」（1494 行〜）。出典は 1516 行：Ainsworth & Bowlby (1991) *American Psychologist* 46(4):333–341（DOI 10.1037/0003-066X.46.4.333）。ストーニーブルック大学の愛着研究のサイトにあった打ち直しの写しの Wayback の記録（2005-05-14）で本文照合済。安全基地 pp.2・6、内的作業モデル pp.7–8 ほか（写しの頁）。
- 同じ READER の 1162 行（章「発達の段階で、何が脅威に見えるかが変わる」1118 行〜の出典）：Bowlby (1958) *International Journal of Psycho-Analysis* 39:350–373、本文照合済（Stony Brook 大学の愛着研究のサイトの組み直しの写し。写しの枚数で示す）。
- 同じ READER の章「信頼や愛の感じは、どこから来るのか」（993 行〜）・「信頼と似た感じは、なぜ見分けにくいのか」（1168 行〜）も、信頼と愛着を扱う。

## 公開に使う前に確かめること

- Erikson 1950 の写し（Digital Library of India、IA への上げ手は個人の名）を、§5-8 の公的機関の写しとして扱ってよいか。repo の先例（comprehension-debt の READER）は扱っている。
- King-Casas ら 2005 は、上げた人の分からない写ししか無い。公開の照合の記録（§3-3 b）に置くなら、URL で読めるので未照合のまま一面の表に置ける。読み物には載せない。
- Rotter 1967・Rempel ら 1985・Hoff & Bashir 2015 は本文が読めていない（有料）。読み物には載せない。Rempel 本人の 2025 年の章（Sydney Symposium）は、1985 の論を本人が振り返る OA の文献の候補で、今回は開いていない。
