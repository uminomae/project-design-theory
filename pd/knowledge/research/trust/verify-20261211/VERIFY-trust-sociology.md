# 信頼の定義の照合：社会学・制度（2026-12-11）

「信頼とは」の概念ページのための照合。受け持ちは社会学・制度。照合の状態の語は `docs/rules/sources.md` §3 のとおり。引用は一つの文献につき 15 語以内を一つまで、ほかは要約。

## 探し方の記録

- 台帳（本体の `.cache/raw/find-ledger.md`）を先に読んだ。Möllering 2001 は 2026-11-10 に二度引かれていて、二度目に Wayback の CDX（www.mpifg.de）で `Mollering_sociology_trust.pdf` が候補に出ていたが、取っていなかった。今回それを取った。Yamagishi & Yamagishi 1994 は 2026-11-11 に「有料・OA の写し無し」とされていた。今回、著者の研究室のサイト（lynx.let.hokudai.ac.jp）を `--domain` で渡し、さらに Wayback の CDX で `members/yamagishi/scan/` の一覧を見て、`94me129.pdf` を見つけた。
- `find-source.sh find` を回したもの（台帳に追記済み）：Yamagishi & Yamagishi 1994（DOI 10.1007/bf02249397）、Levi & Stoker 2000（DOI 10.1146/annurev.polisci.3.1.475）。`fetch` で取ったもの：同じ二つ。
- Gambetta 1988 の二章と Möllering 2001 は、Wayback の CDX を手で引いて `curl` で一度だけ取った（台帳には載っていない）。先頭 `%PDF`・末尾 `%%EOF` と、頭の頁の題・著者を目で確かめた。
- 取った PDF は本体の `.cache/raw/` に置いた（git の外）：`Gambetta_1988_can_we_trust_trust.pdf`・`Luhmann_1988_familiarity_confidence_trust.pdf`・`Mollering_2001_nature_of_trust.pdf`・`Yamagishi_1994_trust_commitment.pdf`・`LeviStoker_2000_political_trust.pdf`。
- Internet Archive の高度な検索で本を引いた：Luhmann『Trust and Power』（trustpowertwowor0000luhm）・『Vertrauen』2000 年版（vertraueneinmech0000luhm）・Giddens『The Consequences of Modernity』（consequencesofmo00anth）は、どれも printdisabled（貸し出しだけ）。Simmel の二冊は、パブリックドメインの図書館の写しがあった。
- ResearchGate・academia.edu は開いていない。有料の頁には行っていない。

---

## 1a. Gambetta, D. (1988). Can We Trust Trust?

- **書誌**：Gambetta, D. (1988). Can we trust trust? In D. Gambetta (Ed.), *Trust: Making and Breaking Cooperative Relations* (pp. 213–237). Oxford: Basil Blackwell. 電子版：Department of Sociology, University of Oxford, 2000, chapter 13（PDF の頭の引用の書き方による。電子版の権利は Gambetta、© 2000）。DOI は無い（本の章。Crossref では確かめていない）。
- **読んだ写し**：Wayback の記録（元は Oxford 大学社会学科の電子版。著者が権利を持つ版）。https://web.archive.org/web/20060925043123/http://www.sociology.ox.ac.uk/papers/gambetta213-237.pdf （写しの日 2006-09-25）。今の sociology.ox.ac.uk の同じ URL は HTML を返し、PDF は無い。本文に `<<218>>` のように、1988 年の紙の版の頁が埋めてある。
- **照合の状態**：本文照合済（Wayback の記録。元は Oxford 大学社会学科の電子版）
- **定義の要約**：
  - 第 II 節（pp.217–218）：この本の寄稿で収れんした定義として、信頼（と、対になる不信）を、ある者が、他の者（たち）が特定の行為をするだろうと見積もる主観的確率の、特定の水準だとする。条件は二つ。その行為を見張れる前に（あるいは見張れるかにかかわらず）見積もること、そしてその見積もりが自分の行為に響く文脈であること（Dasgupta と Luhmann の章を挙げる）。短い言い回し："a particular level of the subjective probability"（p.217）。
  - 同じ節（p.218）：信頼は、0（完全な不信）から 1（完全な信頼）までの確率分布の上の閾値として見るのがよく、盲目の信頼・不信は、証拠を越えて極の値を保ち続ける構えだとする。信頼が要るのは、相手の行為が分からない・知りえないとき（無知・不確かさ）で、相手に裏切る自由があるとき（p.219）。
  - 第 II 節の終わり（p.219）の「In conclusion」の段は、その言い直し：人を信頼するとは、機会があっても相手が自分を害するように振る舞いそうにないと信じること。依頼文の「結びの定義」は、章の最後の節でなく、この第 II 節の定義と段の結びに当たる。章の最後の節（pp.232–235）は、信頼を信頼する（trust trust）理由、つまり協力を始めるために信頼を置いてみることの合理性を論じる。
- **他の論との違いで要る点**：確率と閾値で書く、計算の側の定義。Luhmann の章が言う「信頼と confidence の区別は、確率の問いではない」（下の 1b、p.98）とは、同じ本の中で向きが違う。Gambetta 自身も、信頼を親しみ・友情・道徳と混ぜるなと Luhmann を引いて書く（p.232）。信頼が熱情（passion）の色を帯びることも認めるが、意図して起こせないものとして脇に置く（p.232）。

## 1b. Luhmann, N. (1988). Familiarity, Confidence, Trust: Problems and Alternatives

- **書誌**：Luhmann, N. (1988). Familiarity, confidence, trust: Problems and alternatives. In D. Gambetta (Ed.), *Trust: Making and Breaking Cooperative Relations* (pp. 94–107). Oxford: Basil Blackwell. 電子版：Oxford 大学社会学科, 2000, chapter 6。DOI は無い。
- **読んだ写し**：Wayback の記録（元は Oxford 大学社会学科の電子版）。https://web.archive.org/web/20050307212130/http://www.sociology.ox.ac.uk:80/papers/luhmann94-107.pdf （写しの日 2005-03-07）。紙の版の頁が埋めてある。
- **照合の状態**：本文照合済（Wayback の記録。元は Oxford 大学社会学科の電子版）
- **定義の要約**：
  - 親しみ（familiarity）と信頼を分ける。親しみは避けられない生の事実、信頼はリスクという特定の問題への解（p.95）。
  - confidence と trust は、どちらも裏切られうる期待を指す。confidence は、ほかの選び方を考えずに期待を持つ普通の状態で、裏切られたら外のせいにする。trust は、自分が先に関わる（ある行為を選ぶ）ことを前提にし、リスクの状況を前提にする。裏切られたら自分の選びを悔いる（pp.97–98）。短い言い回し："trust is a solution for specific problems of risk"（p.95）。
  - 二つの区別は、危険（danger）とリスク（risk）を分けられるかによる。分けるのは確率ではなく、裏切られる可能性が自分の前の振る舞いによるかどうか（p.98）。confidence は偶然と危険の状況で生まれ（p.99）、リスクは決定と行為の一部としてしか生まれない。何もしなければリスクは無い（p.100）。
  - 信頼は、リスクを取る決定を許す構え。近代の大きな機能の系は confidence と trust の両方に頼り、confidence が欠けると trust も欠けて、信頼を前提にした行動が締め出される（p.103）。信頼の試しと保ちは、前もってなされた構造による複雑性の縮減に頼る（pp.103–104）。
- **他の論との違いで要る点**：Gambetta の確率の定義と違い、「確率ではなく、帰属と自分の関わり」で分ける。Giddens の抽象システムへの信頼（下の 4）と、Yamagishi の confidence（下の 5。能力への期待の意）とは、同じ confidence の語で別のものを指す。概念ページで並べるときは語を原典ごとに分けて書く。

## 2. Luhmann, N. (1979). Trust and Power（原著 Vertrauen 1968）

- **書誌**：Luhmann, N. (1979). *Trust and Power: Two Works by Niklas Luhmann*. Chichester: Wiley（1988 の章の文献表 p.107 の書き方による）。原著 *Vertrauen: Ein Mechanismus der Reduktion sozialer Komplexität*（1968。Internet Archive の目録で 2000 年版の題を確かめた）。DOI は無い。
- **読んだ写し**：無し。Internet Archive は貸し出しだけ（trustpowertwowor0000luhm・vertraueneinmech0000luhm。どちらも printdisabled）。
- **照合の状態**：未照合（書籍。Internet Archive の貸し出しだけ）。言えるのは下の二次の範囲。
- **1988 の章と二次で言われている範囲**：
  - 1988 の章（本文照合済）：Luhmann は信頼の機能の問いを 1979 の本の主題として挙げる（p.94）。章の中でも、信頼の試しは前もっての複雑性の縮減に頼ると書く（pp.103–104）。「信頼＝複雑性の縮減」の言い切りそのものは、この章には無い。
  - Yamagishi & Yamagishi 1994（本文照合済）：Luhmann 1979・1988 の信頼を、環境の複雑性を減らす心理の仕組みとしての信頼と紹介する（p.131）。
  - Möllering 2001（本文照合済）：Luhmann 1979 の、信頼は一般化によって社会の複雑性を減らし、外の確かさを内の確かさで置き換えて不確かさへの耐性を上げる、という箇所（1979:26–27）と、信頼の内の基盤は認知の能力でなく系の内の「宙づり（Aufhebung）」にある、という箇所（1979:79）、情報を越え出る（überzogene Information、1979:32）を引く（pp.409–410）。原典の頁は Möllering の引用による二次経由。
- **他の論との違いで要る点**：信頼を個人の見積もりでなく、系が複雑性に耐えるための機能として書く。Möllering は、Luhmann が Simmel の「知の弱い帰納」の側は受け継いだが、信仰に似た要素の側は明示していないと読む（pp.408–410）。

## 3. Simmel, G. の信頼

### 3-1. Simmel, G. (1908). Soziologie

- **書誌**：Simmel, G. (1908). *Soziologie: Untersuchungen über die Formen der Vergesellschaftung*. Leipzig: Duncker & Humblot。第 5 章「Das Geheimnis und die geheime Gesellschaft」。DOI は無い（パブリックドメイン）。
- **読んだ写し**：Internet Archive の、トロント大学の図書館の写し（パブリックドメイン。コレクション university_of_toronto）。https://archive.org/details/soziologieunters00simmuoft 。OCR の文字（`_djvu.txt`）で読んだ。
- **照合の状態**：本文照合済（OCR の文字で読んだ。パブリックドメインの図書館の写し）
- **定義の要約**（pp.346–347）：信頼は、人についての知の前か後の形で、社会の内でもっとも大事な総合の力の一つ。信頼は、実際の行為の土台にできるほど確かな、未来の振る舞いについての仮説で、仮説として、人について知ることと知らないことの間の中間の状態にある。すべてを知る者は信頼の必要が無く、まったく知らない者は理にかなって信頼することさえできない。短い言い回し："ein mittlerer Zustand zwischen Wissen und Nichtwissen"（p.346）。
  - 同じ頁の注：知と無知の外にある、もう一つの型の信頼がある。人が人を「信じる」こと（宗教の信仰の類）で、経験にも仮説にも媒介されない心の最初の振る舞い。人への信頼には、知や推測の後押しが要るが、社会の形の信頼にも、この感情の、神秘的な「信」が混ざっているかもしれない（pp.346–347 の注）。

### 3-2. Simmel, G. (1900). Philosophie des Geldes

- **書誌**：Simmel, G. (1900). *Philosophie des Geldes*. Leipzig: Duncker & Humblot（初版。題の頁の OCR で確かめた）。DOI は無い。
- **読んだ写し**：Internet Archive の、図書館の本の写し（Google のスキャン。コレクション americana。パブリックドメイン）。https://archive.org/details/philosophiedesg03simmgoog 。OCR の文字で読んだ。
- **照合の状態**：本文照合済（OCR の文字で読んだ。パブリックドメインの図書館の写し。頁は OCR の頁の印で p.160。印の OCR が崩れている所があるので、頁は ±1 の恐れ）
- **定義の要約**（初版 p.160。Möllering が引く英訳 1990 では p.179）：農夫が今年も実ると信じて種をまくような信は、弱められた帰納の知にすぎない。短い言い回し："ein abgeschwächtes induktives Wissen"。しかし信用（Kredit）、人への信頼には、それに加えて、記述しにくい要素が入る。それは宗教の信仰にもっとも純粋に表れ、知の不完全な段階ではなく、知より少なくもあり多くもある心の状態で、挙げられる理由から生まれるが、理由から成り立つのではない。お金の持つ安心は、国家と社会の秩序への信頼のもっとも凝縮した形だとする。
- **依頼文との照らし合わせ**：「弱い帰納的知識」に当たる原語は、初版では「abgeschwächtes induktives Wissen」（弱められた帰納の知）。「知と無知の間」は Soziologie の側の言い方。二つは別の本。

### 3-3. Möllering, G. (2001). The Nature of Trust

- **書誌**：Möllering, G. (2001). The nature of trust: From Georg Simmel to a theory of expectation, interpretation and suspension. *Sociology*, 35(2), 403–420. DOI 10.1017/s0038038501000190（台帳の Crossref の照合と一致。PDF の頭の頁にも誌名・巻号・頁）。
- **読んだ写し**：Wayback の記録（元は著者が当時いた Max Planck 社会研究所 www.mpifg.de の著者の頁。誌面の版の PDF。頭に © 2001 BSA Publications）。https://web.archive.org/web/20071218224432/http://www.mpifg.de/people/gm/downloads/Mollering_sociology_trust.pdf （写しの日 2007-12-18）。
- **照合の状態**：本文照合済（Wayback の記録。元は著者の所属機関のサイトの、誌面の版）
- **定義の要約**：
  - 信頼を三つの要素の心の過程として書く：期待（過程の終わりの状態。好ましければ信頼、好ましくなければ不信）・解釈（生活世界の経験が与える「よい理由」）・suspension（p.403 の要旨、p.417 の結び）。
  - suspension は、不確かさと無知を括弧に入れ、解釈の知をいっとき「確か」にして、期待への跳躍を可能にする仕組み（p.414。Giddens 1991 を挙げる）。短い言い回し："the mechanism that brackets out uncertainty and ignorance"（p.414）。Simmel の「信仰に似た要素」をこの語で置き直す。解釈と suspension は信頼の中でいつも組み合わさり、跳躍は解釈が導いた所からしかできない（p.414）。
  - 信頼の働きの結果（リスクを取ること・協力・関係・社会関係資本）を信頼と取り違えるなと書く（p.403、p.415）。
- **Simmel についての二次の読み**（Simmel は上の 3-1・3-2 で原典を読んだので、ここは読みの参照）：Simmel は、弱い帰納の知と「さらなる要素」（信仰に似たもの）で信頼を書く、と読む（pp.406–407）。Luhmann・Lewis & Weigert・Giddens に Simmel の糸が続くとする（pp.408–411）。
- **repo の既存の照合**：`pd/knowledge/research/love-driven-dev/AUDIT-trust-accumulation-20261111.md` の 46 行目は Möllering **2006**（本）の suspension を ks #216 の調べから書いていて、2001 の論文の本文照合ではない。2001 の論文の本文照合は、この記録が初めて。
- **他の論との違いで要る点**：Gambetta の確率の定義（期待の水準）を、過程の「期待」の段だけに当たるものとし、そこへ至る跳躍を別に立てる。Luhmann の機能の書き方とは、同じ suspension（Aufhebung）の語を Luhmann 1979:79 からも拾って結ぶ。

## 4. Giddens, A. (1990). The Consequences of Modernity

- **書誌**：Giddens, A. (1990). *The Consequences of Modernity*. Cambridge: Polity Press（Stanford University Press も同年。出版社の頁では確かめていない）。DOI は確かめていない。
- **読んだ写し**：無し。Internet Archive は貸し出しだけ（consequencesofmo00anth。printdisabled）。
- **照合の状態**：未照合（書籍。Internet Archive の貸し出しだけ）。下は二次資料のみ（Möllering 2001 の紹介）。
- **二次で言われている範囲**（Möllering 2001, pp.410–411）：Giddens（1984）は、信頼をまず存在論的安心（ontological security）と基本的信頼の問題として、Erikson と Goffman から書いた。1990 年の本では Simmel–Luhmann の糸（弱い帰納の知と、人と系の区別）を受け、Simmel の信仰に似た要素の箇所を引く（1990:26–27）。信頼、とくに抽象システムへの信頼は、ぼんやりした部分的な理解の上に立つとする。弱い帰納の知と違い、信頼は還元できない「信」の質をもつ関わりへの跳躍を前提にする（1991:19）。伝統の社会では、能動の跳躍より、習いとして受け入れることが多かった（1990:90）。後の時代は能動の信頼が要るとする（1994:186–187）。頁はどれも Möllering の引用による二次経由。
- **他の論との違いで要る点**：信頼の対象を人から抽象システム（専門家の系・貨幣など）に広げる点で、Luhmann の confidence の領分と重なる。ここで「抽象システムへの信頼」の定義の文と ontological security の定義の文を公開文に載せるには、原典の本文が要る。今は載せられない。

## 5. Yamagishi, T., & Yamagishi, M. (1994). Trust and commitment in the United States and Japan

- **書誌**：Yamagishi, T., & Yamagishi, M. (1994). Trust and commitment in the United States and Japan. *Motivation and Emotion*, 18(2), 129–166. DOI 10.1007/bf02249397（Crossref と一致。今回の `find` でも確かめた）。著者の所属：山岸俊男 北海道大学、山岸みどり 大阪国際大学（p.129）。
- **読んだ写し**：Wayback の記録（元は著者の研究室のサイト、北海道大学 lynx.let.hokudai.ac.jp の山岸の頁の `scan/` の下。誌面のスキャン、38 頁＝pp.129–166 と頁数が合う）。https://web.archive.org/web/20030418071625/http://lynx.let.hokudai.ac.jp:80/members/yamagishi/scan/94me129.pdf （写しの日 2003-04-18）。文字の層が無い画像の PDF なので、頁の画像で読んだ。読んだ頁：pp.129–133。
- **照合の状態**：本文照合済（著者の研究室のサイトの、誌面のスキャンの Wayback の記録。頁の画像で読んだ）
- **定義の要約**：
  - 要旨（p.129）：信頼を、相手についての不完全な情報を評価するときの認知の偏り（cognitive bias）とし、安心（assurance）を、相手に協力的に振る舞わせる誘因の構造の知覚として分ける。信頼は、相手の協力が保証された、互いに縛り合う関係から人が出ていくのを助ける、という仮説。
  - pp.131–132：Barber（1983）に従い、相手の能力への期待を confidence、善意と悪意の無さへの期待を trust と呼ぶ。安心は、相手の善意以外の理由（誘因）で好ましい振る舞いを期待すること。短い言い回し："assurance is based on the knowledge of the incentive structure"（p.132）。例として、取引の相手が自分のマフィアとのつながりを知っていて裏切らない場合を、安心はあるが信頼は無い状態とする。
  - p.131：信頼を「環境の複雑性を減らす心理の仕組み」とする包括的な定義（Luhmann 1979・1988 ほか）は、日本語の「信用」「信頼」には当てはまらないとし、信頼を他者と組織への信頼に限り、社会的不確実性が生む問題への解とする。p.133：社会的不確実性は、相手の意図を見抜けず、相手に不正直に振る舞う誘因があるとき（損失のリスクがある）に生じる。
- **repo の既存の照合**：`as/evidence/evidence-A12-trust-definition-and-long-motives.md` の論 3 では、1994 は「有料で無料の写しは見つからず、二次資料のみ（小杉・山岸 1998 の紹介）」。今回、著者の研究室のサイトの Wayback の記録で本文を読めた。A12 の記録の状態を改めるかは、頼む側の判断（この記録では repo を直していない）。
- **他の論との違いで要る点**：
  - 語の衝突：ここの confidence は「能力への期待」で、Luhmann 1988 の confidence（選びを考えない期待、危険の側）とは別物。日本語で「安心」と書くとき、Yamagishi の assurance（誘因の構造による期待）と、Luhmann の confidence や Giddens の ontological security の訳語の「安心」とが混ざりやすい。概念ページでは原語を添える。
  - Luhmann を「複雑性を減らす仕組み」と紹介しつつ、自分たちはそれより狭く、社会的不確実性への解として信頼を置く、と自ら距離を書いている（p.131）。

## 6. 余力の分

### 6-1. Levi, M., & Stoker, L. (2000). Political trust and trustworthiness

- **書誌**：Levi, M., & Stoker, L. (2000). Political trust and trustworthiness. *Annual Review of Political Science*, 3, 475–507. DOI 10.1146/annurev.polisci.3.1.475（Crossref で確かめた）。
- **読んだ写し**：Wayback の記録（元は出版社 Annual Reviews の PDF。写しの日 2022-06-10）。https://web.archive.org/web/20220610094451/https://www.annualreviews.org/doi/pdf/10.1146/annurev.polisci.3.1.475 。`fetch` の突き合わせは「書誌と合う」。
- **照合の状態**：本文照合済（Wayback の記録。元は出版社の PDF。sources §5-8 の決まりで確かめ先にしてよい）
- **定義の要約**（p.476、DEFINITIONS の節）：信頼の語は争われているが、最小の合意はあるとして、信頼は関係的で、自分を害し裏切る力のある個人・集団・制度に、自分を傷つきうる立場に置くこと、とする。短い言い回し："Trust is relational"（p.476）。信頼はめったに無条件でなく、特定の相手と特定の領域に与えられる。二値でも程度でも書け、どちらでもない状態もありうる。信頼の判断は行為を促し、相手の信頼に値すること（trustworthiness）についての信念を映す。信頼に値することは、約束を守る・相手を気遣う・誘因が合うことによる、相手の利益のために振る舞う関わりと、任される領域での能力、の二つの次元をもつ。
- **他の論との違いで要る点**：相手の側の性質（trustworthiness）を、信頼する側の判断（trust）と分けて定義する。信頼に値することの次元に「誘因が合うこと」を入れている点で、Yamagishi が信頼から外して安心に回したもの（誘因の構造）を、信頼に値することの側に含める。

### 6-2. Sztompka (1999)・Uslaner (2002)・Putnam

- この回は探していない（本で、受け持ちの主の文献を先にした）。状態は未照合（書籍）と見込むが、Internet Archive の目録も引いていないので、見込みとして書く。

---

## まとめ（状態の一覧）

| 文献 | 照合の状態 | 一行 |
|---|---|---|
| Gambetta 1988「Can We Trust Trust?」 | 本文照合済（Wayback の記録。元は Oxford 大学社会学科の電子版） | 信頼＝他者が特定の行為をすると見積もる主観的確率の特定の水準・閾値（pp.217–218） |
| Luhmann 1988「Familiarity, Confidence, Trust」 | 本文照合済（同上） | confidence は選ばない期待（危険・外への帰属）、trust は自ら関わるリスクの状況の期待（内への帰属）。分けるのは確率でない（pp.97–98） |
| Luhmann 1979『Trust and Power』 | 未照合（書籍。IA の貸し出しだけ） | 複雑性の縮減は、1988 の章（pp.103–104）・Yamagishi 1994（p.131）・Möllering 2001（pp.409–410）の紹介の範囲 |
| Simmel 1908『Soziologie』 | 本文照合済（OCR の文字で読んだ。PD の図書館の写し） | 信頼＝行為の土台にできるほど確かな未来の振る舞いの仮説で、知と無知の中間の状態。注に、知の外の「信」の型（pp.346–347） |
| Simmel 1900『Philosophie des Geldes』 | 本文照合済（OCR の文字で読んだ。PD の図書館の写し） | 弱められた帰納の知に、宗教の信仰に似た要素が加わったものとしての信用・信頼（初版 p.160） |
| Möllering 2001 | 本文照合済（Wayback の記録。元は著者の所属機関のサイトの誌面の版） | 期待・解釈・suspension の三要素。suspension＝不確かさと無知を括弧に入れ跳躍を可能にする仕組み（p.414） |
| Giddens 1990 | 未照合（書籍。IA の貸し出しだけ）。二次資料のみ（Möllering 2001, pp.410–411） | 抽象システムへの信頼は部分的な理解の上の、還元できない「信」の跳躍。存在論的安心は 1984 からの系 |
| Yamagishi & Yamagishi 1994 | 本文照合済（著者の研究室のサイトの誌面スキャンの Wayback の記録。頁の画像で読んだ） | 信頼＝相手の善意への期待（情報の評価の偏り）、安心＝誘因の構造の知による期待（pp.129・131–132） |
| Levi & Stoker 2000 | 本文照合済（Wayback の記録。元は出版社の PDF） | 信頼は関係的で、害しうる相手に自分を傷つきうる立場に置くこと。信頼に値することは関わりと能力の二次元（p.476） |
| Sztompka 1999・Uslaner 2002・Putnam | 探していない | ― |

## 頼む側への申し送り

- 語の衝突に注意：confidence は Luhmann（選ばない期待）と Yamagishi・Barber（能力への期待）で別物。「安心」は Yamagishi の assurance の訳語で、Luhmann の confidence・Giddens の ontological security とは別に書く。
- Gambetta の定義は第 II 節（p.217）にあり、章の最後の節ではない。
- as の A12 の記録の Yamagishi & Yamagishi 1994 は、二次資料のみから本文照合済へ上げられる（写しの URL は上）。直すかは頼む側で。
- 本体の台帳（`.cache/raw/find-ledger.md`）には、Yamagishi 1994 と Levi & Stoker 2000 の `find` を道具が追記した。Gambetta・Luhmann の章と Möllering 2001 は手で取ったので台帳に行が無い。原典の台帳（`manifest.md`）に足すかも頼む側で。
