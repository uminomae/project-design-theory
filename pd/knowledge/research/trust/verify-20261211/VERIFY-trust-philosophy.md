# 信頼とは：定義の原典の照合【哲学】

2026-12-11。概念ページ「信頼とは」のための照らし。照合の状態の語は `docs/rules/sources.md` §3 のとおり。
DOI はすべて Crossref の API で確かめた（記憶では書いていない）。引用は一文献につき 15 語以内を一つまで、ほかは要約。

経路の控え：`scripts/find-source.sh find` を Baier 1986・Jones 1996・Holton 1994 の DOI で回した（台帳は本体の `.cache/raw/find-ledger.md` に追記）。三つとも OpenAlex は oa_status=closed、Semantic Scholar に OA の PDF なし。Unpaywall（FIND_SOURCE_EMAIL なし）と CORE（キーなし）は飛ばした。Europe PMC は 503（分野外）。そのあとウェブ検索で著者・大学・出版社の写しを探した。ResearchGate・academia.edu は開いていない。

取った写し（本体の checkout の `.cache/raw/`、git の外）：
- `Holton_1994_Deciding_to_trust.pdf`（web.mit.edu、著者のサイト）
- `Jones_1996_Trust_Affective_Attitude.pdf`（www.cridaq.uqam.ca、大学の研究センターに置かれた JSTOR の写し）
- `Hardin_2002_Trust_and_Trustworthiness_ch1.pdf`（russellsage.org、出版社の見本の章。道具は表紙に年が無いので mismatch としたが、目で見て第 1 章「Trust」本体と確かめて名前を直した）
- `Fricker_2007_Epistemic_Injustice_ch1.pdf`（Middlebury の授業のサイト。OSO の印刷版。同じく目で確かめて名前を直した）

---

## 1. Baier, A. (1986). Trust and Antitrust. *Ethics* 96(2), 231–260.

- DOI：10.1086/292745（Crossref で確認。一致 1.00）
- 写し：出版社（journals.uchicago.edu）は有料。OpenAlex も closed。ウェブ検索で著者・大学・出版社の無料の写しは見つからなかった。
- **照合の状態：未照合（有料）**。中身は、本人の Tanner 講演（下の 2。講演の注 4 で、この論文の分析を展開していると本人が書いている）で本文照合済。この論文の頁は、Jones 1996・Holton 1994・SEP が引く頁での**二次経由**。
- 定義の要約（二次経由）：信頼と単なる依存（reliance）を分ける。信頼は、相手の自分への善意（goodwill）に頼ることで、相手の習慣や恐れ、自分に向いていない動機に頼るのは依存にとどまる（p.234、Jones 1996 p.18 が引用）。信頼は裏切られうる（単に期待が外れるのでなく）（p.235、SEP が引用）。信頼は三項の関係「A が B に大事なもの C を託す」として分析される（p.236、Jones 1996 p.17・Hardin 2002 p.9）。信頼は意志で決められない（p.244、Jones 1996 p.15–18）。
- 他の論との違い：善意を信頼の芯に置く「善意（will-based）の説」の起点（SEP §1.1）。託す（entrusting）こととしての分析で、相手に裁量を与え、その分の傷つきやすさを受け入れる点を立てた。

## 2. Baier, A. (1991). Trust. The Tanner Lectures on Human Values（Princeton, 1991-03-06〜08）

- DOI：なし（講演録。刊行は *The Tanner Lectures on Human Values* vol. 13, University of Utah Press, 1992。巻と社は Jones 1996 の注 2 による。刊行版の頁の範囲は確かめていない）
- 写し：https://tannerlectures.org/documents/baier92-1/ （Tanner Lectures の公式サイトの、講演録の全文のアクセシブル版 HTML。出版者側の公開）。検索で出た `tannerlectures.utah.edu/_resources/documents/a-to-z/b/baier92.pdf` は、この環境では SSL の検証で取れなかった（一度だけ）。
- **照合の状態：本文照合済**（公式サイトの HTML で全文を読んだ。HTML には刊行版の頁番号が無いので、位置は講演と注の番号で書く）
- 定義の要約：第 1 講演「Trust and Its Vulnerabilities」の初め（注 4 の前後）。信頼には、相手の善意と能力（competence）を信じる（たいてい暗黙の）信念の成分があり、それが相手の力の内に身を置き、自分の関心事に裁量を与える気持ちを支える。信頼は、相手が自分を害しうる力（それは自分の善の一部を世話する力と切り離せない）への傷つきやすさを受け入れることで、見張りや制裁の脅しに頼ることの代わりになる。短い言い回し：「Trust is accepted vulnerability to another's power to harm one」（第 1 講演、注 4 の直後）。
- 他の論との違い：1986 の分析に「能力」を明示して並べ、信頼は信念・感情・意図の組で、見せかけ（faked）がありうると言う（相手の脅しの優位に頼るだけの妻の例：依存はあるが信頼ではない）。第 2 講演「Sustaining Trust」は、信頼の網（trust comes in webs）と、それを保つ側の徳・原則（Scanlon の原則）の話。

## 3. Jones, K. (1996). Trust as an Affective Attitude. *Ethics* 107(1), 4–25.

- DOI：10.1086/233694（Crossref で確認。一致 1.00。同題の 2005 年の再録〔*Personal Virtues*, DOI 10.1007/978-0-230-20409-6_11〕と別）
- 写し：https://www.cridaq.uqam.ca/IMG/pdf/Jones_K._1996._Trust_as_an_Affective_Attitude_Daniel_Weinstock.pdf — ケベック大学モントリオール校（UQAM）の研究センター CRIDAQ のサーバーに置かれた、JSTOR から落とした出版社の版（2009 年の JSTOR の表紙つき。誌名・巻・頁が見える）。ファイル名に教員の名があり、授業・セミナー用に置かれたものと見える。**授業用の写し。権利は未確認**。出版社の DOI を並べる。
- **照合の状態：本文照合済**（sources §5「写しの性格」の表：大学のサーバーの授業用の写しで、誌名・頁の見える出版社の版の PDF。性格を添える）
- 定義の要約：p.4（I 節）と p.5–7（II-A「The Basic Model」）。信頼は、相手の善意と能力が二人の関わりの範囲に及ぶという「楽観（optimism）」の態度と、相手が「自分が当てにされている」という思いに直接・好意的に動かされるという期待の、二つから成る。楽観は信念でなく、情動の説に沿った、相手の「見え方」（注意の向け方・解釈の傾き）として捉える（pp.4, 11 付近）。楽観は全体でなく領域ごと（p.7）。不信は善意と能力への悲観（p.7）。短い言い回し：「an attitude of optimism that the goodwill and competence of another」（p.4）。
- 他の論との違い：Baier に負うと注 2 で明記（信頼と依存の区別・能力・見せかけ）。違いは III 節：Baier の「託す」モデルでは、託すが信頼しない場合があり、善意への確信が見えなくなる（pp.17–18）。信頼を信念でなく情動的な態度とするので、意志では持てないが育てられ、証拠に抗う信念を生むことを説明でき、証拠主義の外に置ける（pp.5, 15–16）。「直接」の限定で、報復を恐れて動くのを当てにする「単なる依存」と分ける（p.9）。SEP によると Jones は後に善意の説を捨て、信頼に応える（trust-responsive）説へ移った（Jones 2012a）。

## 4. Hardin, R. (2002). *Trust and Trustworthiness*. New York: Russell Sage Foundation.

- DOI：Crossref の書誌検索では本そのものの DOI は出なかった（出たのは書評 10.1007/s11615-003-0046-8 など）。JSTOR の本の頁は https://www.jstor.org/stable/10.7758/9781610442718 （10.7758/9781610442718 を Crossref では確かめていないので、DOI としては書かない）。
- 写し：https://www.russellsage.org/sites/default/files/hardin_Trust_chapter1_pdf.pdf — 出版社（Russell Sage Foundation）のサイトが置く第 1 章「Trust」（pp.1–27、27 頁）。**出版社の版**（見本の章）。
- **照合の状態：本文照合済**（第 1 章だけ。ほかの章は読んでいない）
- 定義の要約：p.1。「あなたを信頼する」とは、たいてい、その文脈であなたが自分に対して信頼に足ると思うこと。代表は「包み込まれた利益（encapsulated interest）」：相手は二人の関係が続くことに価値を置くので、自分の利益の中に私の利益を取り込み、それを重んじる理由をもつ。p.5：「Your trust is your expectation that my interests encapsulate yours」。p.7・p.9–10：信頼は一般に三項の関係（A が B を X について信頼する。Baier 1986 と Luhmann を引く）で、知識・信念と同じ認知の概念であり、選んで持つものでも行動でもない。
- 他の論との違い：信頼を「相手が信頼に足ると信じる認知」とし、信頼と信頼に足ること（trustworthiness）を分けて、規範的な要素は信頼でなく信頼に足ることの側の話だと言う（p.6）。Baier の Kant の散歩の例（p.234）を引き、関係の継続だけでなく相手の側のコミットメントが要るとする（p.5）。SEP はこれを動機の説のうち自己利益の説に分け、信頼と単なる依存（信頼性）を分けられないという批判（性差別的な雇い主の例）を載せる（SEP §1.1）。SEP は「risk-assessment」の説の例にも Hardin 2002: 28 を挙げる。

## 5. McLeod, C. Trust. *Stanford Encyclopedia of Philosophy*（初出 2006-02-20、大きな改訂 2020-08-10、著者 Carolyn McLeod）

- DOI：なし（SEP）。URL：https://plato.stanford.edu/entries/trust/
- 写し：SEP の公式の頁（OA）。
- **照合の状態：本文照合済**（§1〜1.2 と §2 の一部を読んだ。SEP は事典なので、ここに出る各論者の説は SEP にとっては二次の要約）
- 定義の要約：§1。信頼は、信頼に足ってほしいと望む相手への「態度」で、信頼に足ることは「性質」。信頼の条件は三つ：(1) 相手に対して傷つきやすくありうること（とくに裏切りに）、(2) 相手がそれをする能力に頼ること、(3) 相手がそれをする気があることに頼ること。多くの哲学者にとって信頼は依存（reliance）の一種だが単なる依存ではなく、依存に「何か足されたもの」（Hawley 2014）で、その中身に論争がある。短い言い回し：「trust is a kind of reliance although it is not mere reliance」（§1）。
- 信頼と単なる依存の区別：依存は期待が外れる（disappointed）だけだが、信頼は裏切られうる（Baier 1986: 235）。目覚まし時計に頼れても、壊れて裏切られはしない。例外として「治療的な信頼」（McGeer 2008 ほか）。
- 信頼の対象の条件（相手が満たすもの）：能力（領域ごと。Jones 1996: 7）と、する気（動機）。三項の関係（Hardin 2002: 9 の「A trusts B to do X」、Baier の「A trusts B with valued item C」、領域 D）。動機の扱いで説が分かれる：
  - 危険の見積もりの説（Hardin 2002: 28、Gambetta）：信頼と単なる依存を分けない。
  - 動機の説（§1.1）：自己利益（Hardin の encapsulated interests）／善意（Baier、Jones の初期）／道徳的な誠実さ・責務・徳（McLeod 2002、Nickel 2007、Potter 2002）。
  - 動機によらない説（§1.2）：Holton 1994 の参加者の構え、Walker 2006 の規範的な期待、信頼に応える説（Jones 2012a、Faulkner、McGeer & Pettit 2017）。
- 他の論との違いで要る点：善意は信頼に足ることの必要条件でも十分条件でもない、という批判の三つ（信用詐欺師〔Holton 1994: 65〕・望まれない信頼・善意でも価値が合わない〔Jones 1996: 10〕）と、それへの手直し（Cogley 2012 の「善意を負っている」という規範的な期待、Jones の当てにされていることへの応答）を一つの節にまとめている。不信の害（証言の知識を失う）で M. Fricker 2007 を挙げる（§2）。

## 6a. Holton, R. (1994). Deciding to trust, coming to believe. *Australasian Journal of Philosophy* 72(1), 63–76.

- DOI：10.1080/00048409412345881（Crossref で確認。一致 1.00）
- 写し：https://web.mit.edu/holton/www/pubs/Trust.pdf — 著者の MIT のサイトの著者稿（頭に「From: Australasian Journal of Philosophy 72 (1994), pp.63-76」）。**著者のサイトの写し**。誌面の頁番号は無いので、節の名で書く。
- **照合の状態：本文照合済**（著者のサイトの写し。頁は誌面と違う）
- 定義の要約：節「Trust and Reliance」。Baier の「善意への依存」は信頼の十分条件でも必要条件でもない（詐欺師は善意に頼るが信頼していない、仲の冷えた夫婦の一方は善意なしに子の世話を信頼できる）。信頼と依存の違いは、相手に対して Strawson の言う「参加者の構え（participant stance）」に近いものをとることにある：頼ることに加え、外れれば裏切りを、守られれば感謝を感じる用意がある。短い言い回し：「It is the stance that make the difference between reliance and trust」（原文のまま）。冒頭：信頼は決められる場合があり、信頼するのに信じている必要はない（目隠しで倒れる遊び、窃盗の前歴のある店員）。
- 他の論との違い：Baier（善意）・Jones（情動、信頼は意志で持てない）と違い、信頼を決めることができるとし、信念を要件にしない。SEP は「動機によらない説」の代表に置き、批判（裏切りの反応が何で正当化されるかを説明しない〔Jones 2004、Nickel 2007〕、参加者の構えでも信頼でない依存がある〔Hawley 2014〕）を載せる。

## 6b. Fricker, M. (2007). *Epistemic Injustice: Power and the Ethics of Knowing*. Oxford University Press. 第 1 章「Testimonial Injustice」（pp.9–29）

- DOI：章 10.1093/acprof:oso/9780198237907.003.0002（Crossref で確認：題 Testimonial Injustice・頁 9–29）。本 10.1093/acprof:oso/9780198237907.001.0001（写しの頭に印字。Crossref では引いていない）
- 写し：https://sites.middlebury.edu/enam0419/files/2019/12/testimonial-injustice-fricker.pdf — ミドルベリー大学の授業のサイトに置かれた、Oxford Scholarship Online の印刷版（OUP の著作権表示と「個人の利用のために一章を印刷してよい」の注つき）。**授業用の写し。権利は未確認**。出版社（OUP の Oxford Academic）は有料。
- **照合の状態：本文照合済**（授業用の写しだが、OSO の版で頁〔(p.n) の印〕・DOI が見える出版社の版。sources §5 の表の「授業・個人の頁」の行に当てた。性格を添える）。ただし本の他の章（第 2 章「Prejudice in the Credibility Economy」・第 4 章の徳の話）は読んでいない。
- 要約：§1.3（p.28）。証言の不正義の中心の例は、聞き手の「アイデンティティの偏見」のために話し手の信用（credibility）が不足させられること。短い言い回し：「the central case of testimonial injustice is identity‐prejudicial credibility deficit」（p.28）。信用の過剰・不足の二つの向き（§1.3、pp.17–18）。『アラバマ物語』の陪審の例で、偏見が黒人の証人への「認識の上の信頼（epistemic trust）」を壊すさまを書く（pp.24–26）。
- 他の論との違い：信頼そのものの定義でなく、証言を信じる（信用を与える）場面での偏見による不足を、話し手への不正として立てる。対人の信頼の論（Baier・Jones・Holton）が「信頼する側の態度」を問うのに対し、信頼を「与えない」ことの害を、知る者としての相手を傷つける倫理の問題として扱う。SEP は不信の害の文脈でこれを挙げる。

## 6c. Lagerspetz, O. (1998). *Trust: The Tacit Demand*. Springer Netherlands.

- DOI：10.1007/978-94-015-8986-4（Crossref で確認。book）
- **照合の状態：未照合（書誌だけ）**。余力の範囲で、写しの経路は引いていない（書籍。Springer の有料の本と見られるが、確かめていない）。

---

## まとめの表

| 文献 | 照合の状態 | 一行の要約 |
|---|---|---|
| Baier 1986 | 未照合（有料）。中身は Baier 1991 で本文照合済、頁は Jones・Holton・SEP の二次経由 | 信頼＝相手の善意への依存。単なる依存と違い裏切られうる。三項（A が B に C を託す） |
| Baier 1991 Tanner | 本文照合済（公式サイトの全文 HTML） | 信頼＝相手が自分を害しうる力への傷つきやすさの受容。善意と能力への信念を含む |
| Jones 1996 | 本文照合済（大学の授業用の写し。JSTOR 版、権利は未確認） | 信頼＝相手の善意と能力への情動的な楽観＋当てにされていることに直接動かされるという期待 |
| Hardin 2002 | 本文照合済（第 1 章だけ。出版社の見本の章） | 信頼＝相手が私の利益を自分の利益に包み込んでいるという期待。認知の概念・三項 |
| SEP Trust（McLeod 2020 改訂） | 本文照合済（SEP の公式の頁） | 信頼は依存の一種だが単なる依存でない。条件は裏切りへの傷つきやすさ・能力・する気。「足されたもの」で説が分かれる |
| Holton 1994 | 本文照合済（著者のサイトの著者稿） | 信頼＝依存＋参加者の構え（裏切りを感じる用意）。決めることができ、信念は要らない |
| Fricker 2007 第 1 章 | 本文照合済（大学の授業用の写し。OSO 版、権利は未確認） | 証言の不正義＝偏見による信用の不足。信頼を与えないことの害 |
| Lagerspetz 1998 | 未照合（書誌だけ） | ― |
