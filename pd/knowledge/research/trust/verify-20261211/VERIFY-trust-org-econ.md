# 信頼とは：定義の原典の照合（組織論・経済学・ゲーム理論）

2026-12-11。「信頼とは」の概念ページのための、受け持ち【組織論・経済学・ゲーム理論】の照合の記録。repo のファイルは直していない。commit していない。

## やり方

- 道具：`scripts/find-source.sh find --cite …`（Crossref・OpenAlex・Semantic Scholar・Europe PMC。Unpaywall と CORE は連絡先とキーが無いので飛ばした。Europe PMC はこの回 503）。台帳は本体の `.cache/raw/find-ledger.md` に道具が追記した。止まったホスト（mycourses.aalto.fi・resolver.caltech.edu）は道具が `.cache/raw/find-hosts.tsv` に足した。
- 表に無い経路：ウェブ検索・Wayback の CDX と available・大学のリポジトリの頁（CaltechAUTHORS・Iowa・Chicago Unbound）・授業の頁。ResearchGate と academia.edu は開いていない。
- 取った PDF（本体の checkout、git の外）：`.cache/raw/trust_McAllister_1995_affect-cognition.pdf`・`.cache/raw/trust_Rousseau_1998_not-so-different.pdf`・`.cache/raw/trust_Mayer_1995_integrative-model.pdf`。どれも `fetch` で「書誌と合う」。pdftotext で文字にし、頁は誌面の頁番号（ヘッダ）で数えた。
- 引用は文献ごとに 15 語以内を一つまで。ほかは要約。

## 一覧

| # | 文献 | 照合の状態 | 一行の要約 |
|---|---|---|---|
| 1 | Mayer, Davis & Schoorman 1995 | 未照合（上げた人の分からない写しで読んだ。pp.712–713・717–720・724） | 信頼＝監視・統制と無関係に、相手の行為に対して脆弱になる「意思」。信頼に値すること（能力・善意・誠実）と、信頼と、関係でのリスクを取る行為を分ける |
| 2 | Rousseau, Sitkin, Burt & Camerer 1998 | 本文照合済（授業用の写し。権利は未確認。Wayback の記録） | 分野をまたいで、信頼は「相手への肯定的な期待にもとづき脆弱さを受け入れる意図からなる心の状態」。行為でも選択でもない。リスクと相互依存が必要条件 |
| 3 | McAllister 1995 | 本文照合済（大学の頁の写しの Wayback の記録） | 対人の信頼＝相手の言葉・行為・決定を確信し、それにもとづいて動く意思の程度。認知にもとづく信頼と情緒にもとづく信頼の二つ |
| 4 | Lewicki, McAllister & Bies 1998 | 二次資料のみ（Lewicki ら 2006 と Rousseau ら 1998 の紹介） | 信頼＝相手のふるまいへの確信ある肯定的な期待、不信＝確信ある否定的な期待。二つは別の次元で同時に高くも低くもなりうる |
| 5 | Berg, Dickhaut & McCabe 1995 | 二次資料のみ（Glaeser ら 2000・EconPort の紹介） | 投資ゲーム。送る額を信頼、返す額を互恵（信頼に値すること）として、行動で測る |
| 6 | Kosfeld ら 2005 | 本文照合済（repo の as/evidence に既にある） | 信頼ゲームの預け入れで信頼を測り、オキシトシンで増えたと報告。追試で出ていない |
| 7 | Glaeser ら 2000 | 本文照合済（repo の as/evidence に既にある） | 信頼ゲームの送る額を信頼、返す額を信頼に値することとして測る。態度の質問は信頼の行動を予測しない |
| 8a | Arrow 1972 | 未照合（有料） | 書誌だけ。DOI は確かめられなかった |
| 8b | Williamson 1993 | 二次資料のみ（Rousseau ら 1998, p.393 の一行の紹介）。本文は未照合（有料） | 経済学は信頼を計算的（Williamson）か制度的に見る、という紹介だけ |
| 8c | Edmondson（心理的安全性と信頼の区別） | 本文照合済（repo の psychological-safety の記録に既にある） | 時間の幅・焦点（相手を善意に解するか／自分が善意に解されるか）・水準（二者／集団）の三つで分ける |

---

## 1. Mayer, Davis & Schoorman (1995)

- **書誌**：Mayer, R. C., Davis, J. H., & Schoorman, F. D. (1995). An integrative model of organizational trust. *Academy of Management Review*, 20(3), 709–734. DOI 10.2307/258792（Crossref で一致 1.00）。OpenAlex は 10.5465/amr.1995.9508080335 も挙げるが、Crossref では確かめていない。
- **読んだ写し**：https://makinggood.ac.nz/media/1270/mayeretal_1995_organizationaltrust.pdf 。JSTOR から 2014-01-06 にダウンロードされた誌面の PDF（JSTOR の表紙つき）。置き場は、マッセイ大学の修士（デザイン）の学生が作った個人のサイト（サイトの頁で確かめた）。個人が上げた写しで、権利は未確認。Wayback に 2015 年からの記録がある。ほかに、アアルト大学の授業の頁（mycourses.aalto.fi）にも写しがあるが、ログインで止まった。
- **照合の状態**：未照合（上げた人の分からない写しで読んだ。pp.712–713・717–720・724）。sources §5-8 の決まりで、個人の写しだけでは本文照合済にしない。as の A12 の記録では、要旨照合済（OpenAlex の要旨）。出版社か大学・著者の写しがあれば上げられる。
- **定義の要約**：
  - p.712「Definition of Trust」：信頼を、相手が自分にとって大事な行為をするだろうという期待にもとづいて、相手を監視・統制できるかとは無関係に、相手の行為に対して脆弱になる意思と定義する。Gambetta（1988）の定義に「脆弱さ」を足したもの、と書く。鍵の言い回し：「Trust is not taking risk per se, but rather it is a willingness to take risk」（p.712）。
  - pp.712–714：信頼を、協力・確信（confidence。Luhmann の区別）・予測可能性と分ける。協力は信頼なしにも起こりうる。予測できるだけでは、脆弱になる意思には足りない。
  - pp.717–720：信頼に値すること（trustworthiness）の三つの要因。能力（ある領域で影響を持てる技能・力量。領域ごと）・善意（自己の利得の動機を離れて、信頼する側によくしたいと思っていると信じられる程度）・誠実（信頼する側が受け入れられる原則に従っていると見えること）。三つは互いに関わりうるが、分けられる（p.720）。
  - p.724「Risk Taking in Relationship」：信頼する（脆弱になる意思）こと自体にはリスクが無く、リスクは信頼の行動（リスクを実際に取ること）にある。信頼と、信頼の行動（関係でのリスクテイク）と、その結果を分ける。信頼の傾向（propensity。p.715–716）は、相手を知る前の個人差。
- **他の論との違いで要る点**：信頼する側の「意思」（状態）と、信頼される側の「信頼に値すること」と、「行動」の三つを分けたのがこの論の芯。Rousseau ら（1998）はこれを受けて「心の状態」とまとめ、行為ではないとする。経済学の信頼ゲーム（Berg ら・Glaeser ら）が測っているのは、この区別では「関係でのリスクテイク」（行動）の側。Lewicki ら（1998）は、Mayer らの一次元の見方（信頼と不信が両端）と違い、不信を別の次元に置く（Lewicki ら 2006, p.992 の整理。下の 4）。

## 2. Rousseau, Sitkin, Burt & Camerer (1998)

- **書誌**：Rousseau, D. M., Sitkin, S. B., Burt, R. S., & Camerer, C. (1998). Not so different after all: A cross-discipline view of trust. *Academy of Management Review*, 23(3), 393–404. DOI 10.5465/amr.1998.926617（Crossref で一致 1.00）。JSTOR の stable 259285。特集「Introduction to Special Topic Forum」の序の論文。
- **読んだ写し**：https://web.archive.org/web/20261008145911/https://elearning.unite.it/pluginfile.php/356439/mod_resource/content/0/7.%20Camerer%20-%20Trust.pdf 。テラモ大学（イタリア）の授業の頁（Moodle）に置かれた、JSTOR の誌面の PDF の Wayback の記録（写しの日 2026-10-08）。誌名・巻号・頁・JSTOR の URL が見える出版社の版の組版。授業用の写しで、権利は未確認。元の頁は SSL の証明書で止まったので、Wayback で取った。CaltechAUTHORS の記録（著者の Camerer の大学）は書誌だけで、本文の写しは無かった。
- **照合の状態**：本文照合済（授業用の写し。権利は未確認）。sources §5-8 の表の「授業・個人の頁（大学のサーバー）：誌名・頁・DOI が見える出版社の版の PDF ならよい」に当てた。as の A12 の記録では「未照合（有料）」のまま。
- **定義の要約**：
  - p.395：分野を超えて共通する定義として、信頼を、相手の意図や行動への肯定的な期待にもとづいて、脆弱さを受け入れる意図からなる心の状態とする。鍵の言い回し：「Trust is not a behavior (e.g., cooperation), or a choice (e.g., taking a risk)」（p.395）。「見込まれた確率」「確信」「肯定的な期待」などの語は、同じ主題の言い換えだ、と書く。
  - p.395：リスクと相互依存の二つが、信頼が起こる必要条件だと、分野をまたいで合意がある。
  - p.393：経済学者は信頼を計算的（Williamson 1993）か制度的（North 1990）に見る、心理学者は信頼する側・される側の属性で見る、社会学者は関係の中の性質に見る、と整理する。
  - pp.398–400：抑止にもとづく信頼（それは信頼ではないという見方もある、と書く。p.399）・計算にもとづく信頼・関係にもとづく信頼・制度にもとづく信頼を並べる。信頼の「帯域」（bandwidth。信頼が及ぶ範囲の広さ）の考え。
- **他の論との違いで要る点**：Mayer らの「脆弱になる意思」を「意図からなる心の状態」に言い換え、行為・選択と切り離す点がいちばん要る。経済学のゲームで測る「預ける行為」は、この定義では信頼の結果か原因であって、信頼そのものではない。一方で、計算的な信頼まで信頼に含めるかは、分野で揺れていると書いており、Williamson の「計算的なら信頼と呼ぶ必要はない」側と、制度・関係の側を一つの枠に並べる。

## 3. McAllister (1995)

- **書誌**：McAllister, D. J. (1995). Affect- and cognition-based trust as foundations for interpersonal cooperation in organizations. *Academy of Management Journal*, 38(1), 24–59. DOI 10.2307/256727（Crossref で一致 1.00。OpenAlex は 10.5465/256727 も挙げる）。
- **読んだ写し**：https://web.archive.org/web/20260524033121/https://web2-bschool.nus.edu.sg/wp-content/uploads/media_rp/publications/55f7k1423033645.pdf 。シンガポール国立大学ビジネススクールの研究業績の置き場（media_rp/publications）にある誌面の写しの、Wayback の記録（2026-05-24）。元の URL は今は 404。誌名・巻号・頁は見える。著者と NUS の関係は、この回は確かめていない。
- **照合の状態**：本文照合済（大学の頁の写しの Wayback の記録。pp.24–26・30–31・35–36）。
- **定義の要約**：
  - p.25：対人の信頼を、ある人が、相手の言葉・行為・決定を確信し、それにもとづいて動こうとする程度と定義する（Luhmann などを組み合わせたと書く）。鍵の言い回し：「confident in, and willing to act on the basis of」（p.25）。
  - pp.25–26：二つの形。認知にもとづく信頼は、相手の信頼性・頼りがい（能力・責任）についての「よい理由」にもとづく。情緒にもとづく信頼は、互いの気づかいと関心の、情の結びつきにもとづく。Rempel ら（1985）の dependability と faith の区別に対応させる。
  - pp.24・35–36：194 人の管理職・専門職の現場の調査。尺度は 11 項目（認知 6・情緒 5）。
  - pp.30–31：管理職どうしの仕事の関係では、ある程度の認知にもとづく信頼が、情緒にもとづく信頼の育つ前提になりうる、と論じる。
- **他の論との違いで要る点**：Mayer らの「意思」と違い、信念（確信）と行う意思の両方を含める。信頼の根を、能力の評価（認知）と、情の結びつき（情緒）の二つに分けたのが要。経済学の計算的な信頼は、このうち認知の側に近い。のちの総説で尺度の妥当性に批判がある、とウェブ検索で見たが（エクセター大学のリポジトリの論文）、本文は読んでいない。

## 4. Lewicki, McAllister & Bies (1998)

- **書誌**：Lewicki, R. J., McAllister, D. J., & Bies, R. J. (1998). Trust and distrust: New relationships and realities. *Academy of Management Review*, 23(3), 438–458. DOI 10.2307/259288（Crossref で一致 1.00。OpenAlex は 10.5465/amr.1998.926620 も挙げる）。
- **読んだもの**：原典の無料の写しは見つからなかった（OpenAlex は closed、CiteSeerX の案内の頁だけ。出版社の頁は 403）。代わりに読んだのは次の二つ。
  - Lewicki, R. J., Tomlinson, E. C., & Gillespie, N. (2006). Models of interpersonal trust development. *Journal of Management*, 32(6), 991–1022. DOI 10.1177/0149206306294405（PDF の頭の頁の表示で確かめた。Crossref では引いていない）。読んだ写し：https://www.teletrust.de/fileadmin/_migrated/content_uploads/Lewicki__Tomlinson__Gillespie_2006_Models_of_interpersonal_Trust.pdf （ドイツの団体のサイトに置かれた SAGE の PDF。上げた人と権利は未確認）。読んだ頁：pp.992・1002–1003。
  - Rousseau ら（1998）の紹介（pp.394–395・399–400）。
- **照合の状態**：二次資料のみ（Lewicki ら 2006 と Rousseau ら 1998 の紹介）。原典は未照合（有料）。
- **定義の要約（二次経由）**：
  - Lewicki ら 2006, p.1002 が引く原典 p.439 の定義：信頼は相手のふるまいへの確信ある肯定的な期待、不信は確信ある否定的な期待。鍵の言い回し（二次経由）：「confident negative expectations regarding another's conduct」（Lewicki ら 2006, p.1002 が原典 p.439 として引く）。
  - 同 p.1002：信頼と不信は、それぞれ低から高への別の連続体で、互いに独立と見る。低い信頼は高い不信と同じでなく、前者はためらい、後者は恐れ・疑い・警戒を呼ぶ。同じ関係の中で、ある事柄では信頼し、別の事柄では不信を持ちうる（帯域）。
  - 同 p.992：一次元の見方（信頼と不信を両端に置く。Mayer らなど）と、二次元の見方（Lewicki ら 1998）を分けて整理する。
- **他の論との違いで要る点**：不信を、信頼の低さではなく別の次元に置くこと。Mayer ら・Rousseau らは不信を独立に扱わない。概念ページで「信頼の反対は何か」を書くなら、ここが要る。原典を読めていないので、公開文には載せられない（sources §3-3）。原典の本文を確かめるには、JSTOR か出版社の版が要る。

## 5. Berg, Dickhaut & McCabe (1995)

- **書誌**：Berg, J., Dickhaut, J., & McCabe, K. (1995). Trust, reciprocity, and social history. *Games and Economic Behavior*, 10(1), 122–142. DOI 10.1006/game.1995.1027（Crossref で一致 1.00）。
- **読んだもの**：原典の無料の写しは見つからなかった（OpenAlex は closed。アイオワ大学のリポジトリの記録は書誌だけで、ファイルは無い）。代わりに読んだのは次の二つ。
  - Glaeser ら（2000）の本文（下の 7 の写し）。pp.812・821 で、Berg らのゲームをもとにしたことと、違う点（約束の条件・相手が誰かを知っていること）を書く。
  - EconPort（ジョージア州立大学の実験経済学の教材のサイト）の紹介頁の Wayback の記録：https://web.archive.org/web/20240228131922/http://www.econport.org/content/handbook/trustreciprocity/experiments/TRSHistory.html 。
- **照合の状態**：二次資料のみ（Glaeser ら 2000 と EconPort の紹介）。原典は未照合（有料）。
- **定義の要約（二次経由）**：
  - EconPort の紹介：二人とも 10 ドルを持ち、先手が匿名の後手に送った額は 3 倍になり、後手がいくら返すかを決める一回きりのゲーム。評判・契約・罰の仕組みを除くため、二重盲検の匿名にした。自己の利得だけを見る理論の予測は「送らない」だが、32 人の先手のうち 30 人が正の額を送った（平均 5.16 ドル）。過去の参加者の結果を見せる「社会の履歴」の条件を足した。
  - Glaeser ら 2000, p.812：送る額を信頼の自然な測り、送った額を一定にしたうえで返す額を信頼に値すること（trustworthiness）の測りとする。
- **他の論との違いで要る点**：信頼を、心の状態でなく、行動（お金を預ける額）で測る。Mayer らの区別では、これは「関係でのリスクテイク」にあたり、信頼そのものと行動を分ける組織論と、測り方の水準が違う。送る額には、信頼のほかに、利他・危険への構えも混ざりうる（この点を論じた Cox 2004 などは読んでいない）。

## 6. Kosfeld, Heinrichs, Zak, Fischbacher & Fehr (2005)

- **既にある照合の記録**：`as/evidence/evidence-A09-signal-kinds.md` の「### 11. オキシトシンと信頼（Kosfeld ら 2005、Walum ら 2016、Nave ら 2015、Declerck ら 2020）」（380 行目あたり。表は 76 行目）。原典の台帳は `as/knowledge/raw/manifest.md` の A09-S27（279 行目）。
- **書誌**（記録のまま）：Kosfeld, M., Heinrichs, M., Zak, P. J., Fischbacher, U., & Fehr, E. (2005). Oxytocin increases trust in humans. *Nature*, 435(7042), 673–676. DOI 10.1038/nature03701（Crossref と一致と記録にある）。
- **読んだ写し**（記録のまま）：チューリッヒ大学の機関リポジトリ（ZORA）の著者稿の Wayback の記録（2024-03-28）。著者稿 pp.1–5。
- **照合の状態**：本文照合済（記録のまま。この回は読み直していない。sources §4-5）。
- **要約**（記録から）：信頼ゲームで投資する側の預け入れを信頼の測りとし、鼻からのオキシトシンで平均 17% 高かった（群ごとに 29 人、片側 p = .029）。相手のいない同じ危険の課題では差が無く、人との間の危険を受け入れる意欲に働く、と解釈した。事前登録の追試（Declerck ら 2020、要旨まで）で効果は出ず、分野の検出力の低さが指摘されている（Walum ら 2016）。
- **他の論との違いで要る点**：Berg らの行動の測りを使い、信頼を「社会的なリスクを受け入れる意欲」に寄せて読む。心の状態（Rousseau ら）と行動の測りのあいだを、生物の側から結ぼうとした研究で、結果は再現されていない。

## 7. Glaeser, Laibson, Scheinkman & Soutter (2000)

- **既にある照合の記録**：`as/evidence/evidence-A12-trust-definition-and-long-motives.md` の「### 2. 一般の信頼の尺度と、測り方への批判（Rotter 1967・1980、Glaeser ら 2000、Evans & Revelle 2008、Hoang ら 2024）」（91 行目あたり。書誌は 99 行目、照合の状態は 103 行目）。原典の台帳は `as/knowledge/raw/manifest.md` の A12-S05（373 行目）。手元の PDF は本体の `as/knowledge/raw/A12_Glaeser_2000_measuring-trust.pdf`。
- **書誌**（記録のまま）：Glaeser, E. L., Laibson, D. I., Scheinkman, J. A., & Soutter, C. L. (2000). Measuring trust. *Quarterly Journal of Economics*, 115(3), 811–846. DOI 10.1162/003355300554926。
- **読んだ写し**（記録のまま）：ハーバード大学の機関リポジトリ（DASH）の誌面の組版の写しの Wayback の記録（2020-11-12）。
- **照合の状態**：本文照合済（記録のまま）。この回は、Berg らの二次として pp.812・821 だけを手元の PDF で読み直した。
- **要約**：送る額を信頼、返す額を信頼に値することとして、質問紙と実験を組み合わせて測る（p.812）。一般の社会調査の信頼の質問は、信頼の行動より、信頼に値する行動のほうを予測した（pp.811・813）。
- **他の論との違いで要る点**：「信頼」と「信頼に値すること」を行動の水準で分けて測った点は、Mayer らの trust／trustworthiness の区別に対応する。態度の質問と行動が合わないことは、心の状態としての定義（Rousseau ら）と行動の測り（Berg ら）が、同じものを指しているとは限らないことを示す。

## 8. 余力のぶん

### 8a. Arrow (1972) Gifts and Exchanges

- **書誌**：Arrow, K. J. (1972). Gifts and exchanges. *Philosophy & Public Affairs*, 1(4), 343–362。巻号と頁は、ウェブ検索で出た二次の書誌（Singer 1973 の参考文献・AcaWiki）で二つ揃ったが、原典の頁では見ていない。DOI：AcaWiki は 10.2307/2265097 を挙げるが、Crossref はその DOI を「Resource not found」と返した。確かめられなかったので使わない。Crossref に出たのは再録の版：Arrow, K. J. (1982). Gifts and exchanges. In *Medicine and Moral Philosophy*（Princeton University Press）, pp.139–158, DOI 10.1515/9781400853564.139（Crossref の検索で出た。中身は開いていない）。
- **読んだもの**：無し。道具は Crossref・OpenAlex とも近い候補なし、Internet Archive も該当なし。ウェブ検索でも無料の写しは見つからなかった。
- **照合の状態**：未照合（有料）。
- **注意**：「信頼は社会の仕組みの潤滑油」という言い回しは、よく Arrow の 1974 年の本（The Limits of Organization）に帰される。1972 年の論文の文かは、この回は確かめていない（未照合（記憶））。頼みの文の「1972 の潤滑油」は、帰属を確かめるまで書かない。

### 8b. Williamson (1993) Calculativeness, Trust, and Economic Organization

- **書誌**：Williamson, O. E. (1993). Calculativeness, trust, and economic organization. *Journal of Law and Economics*, 36(1, Part 2), 453–486. DOI 10.1086/467284（Crossref で一致 1.00。Chicago Unbound は vol.36 iss.2 art.14 と書く）。同じ号に、Craswell の論評（DOI 10.1086/467285）と Williamson の返答（DOI 10.1086/467286）がある（ウェブ検索の出版社の頁の題で見た。Crossref では引いていない）。
- **読んだもの**：原典の無料の写しは見つからなかった。Chicago Unbound の頁（Wayback 2023-02-20）は書誌の頁で、PDF の入口は無かった。出版社は有料。代わりに Rousseau ら（1998, p.393）の、経済学者は信頼を計算的（Williamson 1993）か制度的に見る、という一行の紹介だけを読んだ。
- **照合の状態**：二次資料のみ（Rousseau ら 1998, p.393 の紹介）。原典は未照合（有料）。
- **他の論との違いで要る点**：計算で説明できる協力を「信頼」と呼ぶことへの批判として、よく対比される論。中身（計算的な信頼という言い方は要らない、など）は、ウェブ検索の要約で見ただけで、原典で確かめていない。公開文には使えない。

### 8c. Edmondson の心理的安全性と信頼の区別

- **既にある照合の記録**：`pd/knowledge/research/psychological-safety/READER-psychological-safety.md` の章「信頼と心理的安全性は、どう違うのか」（357 行目。区別の段は 363 行目、出典は 373 行目）。英語版は `READER-psychological-safety-en.md` の「How do trust and psychological safety differ?」（369〜385 行目）。経路と保存は `SURVEY-01-origins.md` の 141〜142 行目、照らし合わせは `BIB-check.md` の 17〜18 行目。
- **書誌**（記録のまま）：Edmondson, A. C. (2002). Managing the risk of learning: Psychological safety in work teams. HBS Working Paper 02-062。HBS の公開の PDF。照合の状態は本文照合済（WP 版。pp.8–10）。Edmondson (1999) *ASQ* 44(2), 350–383, DOI 10.2307/2666999 は p.354 が本文照合済（心理的安全性は対人の信頼を含みつつそれを超える、と書く）。Edmondson & Lei (2014) は pp.24–25 が本文照合済。
- **要約**（記録から）：2002 年の WP で、信頼との違いを三点で書く。時間の幅（心理的安全性はごく近い先の対人の結果）、焦点（信頼は自分が相手を善意に解するか、心理的安全性は相手が自分を善意に解してくれるか）、分析の水準（信頼は主に二者、心理的安全性は集団）。三点の対比は 1999 年の論文には無く、2002 年に帰属する（BIB-check.md 18 行目）。
- **他の論との違いで要る点**：Mayer らの信頼は「自分が相手に対して脆弱になる意思」で、焦点は相手の側。心理的安全性は「自分が脆弱さを見せても大丈夫か」の、集団の雰囲気についての信念で、焦点が逆向き。概念ページで二つを並べるときは、2002 の WP を出典にする。

---

## 残ること

- Mayer ら 1995 と Lewicki ら 1998 は、出版社・大学・著者の写しがあれば本文照合済に上げられる。どちらも JSTOR か出版社の頁の保存が要る。Mayer らは、個人の写し（makinggood.ac.nz）とアアルト大学の授業の写し（ログイン）までは見つかった。
- Berg ら 1995・Williamson 1993・Arrow 1972 は有料で、無料の写しが見つからなかった。sources §5-6 のとおり、有料の手段は取らない。
- Rousseau ら 1998 は、as の A12 の記録では「未照合（有料）」のまま。この回に授業用の写しで本文を読めたので、A12 の記録をどうするかは頼む側の判断。
- 台帳（`manifest.md`）には行を足していない。足すなら、頼む側のセッションで。
