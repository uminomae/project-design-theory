# エニアグラムの文献の一覧（Alexander & Schnipke 2020 の参考文献 ＋ エニアグラム×パーソナリティ障害の文献）

作った日：2026-12-09。Claude が調べてまとめた文献の一覧で、「性格とは」（`READER-personality.md`）の調べの記録。手元に取った写しは `pd/knowledge/raw/`（git の外）にあり、台帳（`pd/knowledge/raw/manifest.md`）の P-083〜P-092 に書いた。一行の要約とパーソナリティ障害との関係は、読めた範囲だけで書いた（要旨だけのものはそう書いた）。

- 起点：Alexander, M. T., & Schnipke, B. D. (2020). The Enneagram: A Primer for Psychiatry Residents. *American Journal of Psychiatry Residents' Journal* 15(3), 2–5. DOI 10.1176/appi.ajp-rj.2020.150301（手元：`alexander-schnipke-2020-enneagram-primer.pdf`・`.txt`）
- 書誌は Crossref と OpenAlex で引き直した。DOI の無い本は Open Library の ISBN の記録で確かめた。DOI は記憶で書いていない。
- 道具：`scripts/find-source.sh`（batch・find・fetch）。台帳 `.cache/raw/find-ledger.md` と、止まるホストの一覧 `.cache/raw/find-hosts.tsv` には、道具が追記した。
- 飛ばした経路：Unpaywall（連絡先のメールを入れない決め）・CORE（キーが無い）。Semantic Scholar は 429 で飛んだものがある。

## 研究の状況（短く）

- **総説**：いちばん新しい系統的レビューは Hook et al.（Journal of Clinical Psychology 77(4), 2021。オンラインは 2020-12）。104 の独立した標本を見て、信頼性・妥当性の証拠は「まちまち」とまとめる。要旨によれば、Big Five とは理論どおりの関係が出る。一方、因子分析では九つより少ない因子になることが多く、ウイングや型の間の動きを支える研究はほとんど無い。本文は有料で手元に無く、要旨だけを読んだ。それより前の総説には Sutton（2012）と Newgent et al.（2002、ERIC）があり、どちらも手元にある。
- **パーソナリティ障害（PD）との関係をデータで調べた研究は、ごく少ない。** 本文か要旨で確かめられたのは次の三つ。
  1. Wagner（1980/1981 年の博士論文）と Wagner & Walker（1983）：Millon の尺度（Millon-Illinois Self-Report Inventory）で、九つの型のあいだに有意で、理論と合う差が出た。Newgent 2002 と Sutton 2012 の紹介と、1983 年の要旨で確かめた。博士論文と 1983 年の本文は手元に無い。
  2. Akça, Ilgın, Şahin Çam, Yanartaş（2024）：人格信念質問票（PBQ-SF。DSM の PD ごとの信念を測る）と、型・下位型の質問紙との正準相関。四つの関数が出た（下の表 B3）。
  3. Firoozan, Khosropour, Anari（2022）：依存性 PD と、早期不適応スキーマ・RHETI・MCMI-III の相関。型 2・4・5・6・9 が依存性 PD と関係する、と書く。載った雑誌の質は確かめが要る（下の表 B5）。
- **理論の上での対応づけ**（データでは確かめていない）：Naranjo（1994）は、九つの型を DSM の分類に重ねた。Matise（2007）は DSM-IV の診断基準との対応を書き、Wagele（2012）は「DSM の物差しとしてのエニアグラム」を書いた。起点の論文もこの案を紹介する（p.4）。不健康な水準の型は DSM-5 の十の PD のどれかに対応する、というもので、例は型 3 と自己愛性 PD。そのうえで、逆は必ずしも成り立たない（自己愛性 PD の人が型 3 とは限らない）と書き、これからの研究の題として残している。Sutton（2012）は、Naranjo の対応づけは「まだ確かめられていない」と書く。
- **Big Five（NEO PI-R）との関係**：Newgent et al.（2004）が RHETI と NEO PI-R の相関を出した。Newgent 2002 の紹介によれば、型ごとに次のような関係が出ている。型 1 と誠実性、型 2 と外向性、型 3 と誠実性、型 4 と神経症傾向・開放性。Sutton（2012）は、Big Five を使った三つの研究をまとめている。
- **全体の見立て**：PD との対応は、臨床家の理論（Naranjo ほか）としては古くからある。データで調べたものは、ほとんど見つからなかった。あったのは、1983 年の Millon の尺度の研究と、2020 年代の二つの小さな横断研究（トルコの PBQ、イランの MCMI-III）だけ。DSM-5 の代替モデル（AMPD）や ICD-11 の次元モデルと、エニアグラムを直接比べた研究は、今回の検索（OpenAlex・Crossref）では見つからなかった。

---

## A. 起点の論文の参考文献（15 件）

| # | 書誌・DOI | 手元 | 一行の要約 | パーソナリティ障害との関係（確かめた範囲だけ） |
|---|---|---|---|---|
| 1 | Riso, D. R., & Hudson, R. (1999). *The Wisdom of the Enneagram*. Bantam Books. DOI 無し（OpenAlex W585504985・ISBN 9780553378207） | 無い | 九つの型と、健康から不健康までの九つの水準を書いた入門の本 | 本文は読めていない。起点の論文は、RHETI の出どころとして引く |
| 2 | Naranjo, C. (1994). *Character and Neurosis: An Integrative View*. Gateways/IDHHB. DOI 無し（ISBN 9780895560667） | 無い | 精神科医の Naranjo が、九つの型を性格神経症として書いた本 | 起点の論文と Sutton 2012 によれば、型をストレスの下での DSM の PD に重ねた。Sutton は「まだ確かめられていない」と書く。本文は読めていない |
| 3 | Chestnut, B. (2013). *The Complete Enneagram*. She Writes Press. DOI 無し（Open Library：ISBN-10 1938314549） | 無い | 九つの型と 27 の下位型の本 | 本文は読めていない |
| 4 | Daniels, D. (2011). The nine personality types, according to the Enneagram. *Psychotherapy Networker*（ウェブの記事） | ある（Wayback 2022-10-24 の写しの HTML：`daniels-2011-nine-personality-types-wayback.html`） | 精神科医の Daniels が、九つの型を、中心となる信念と注意の向きで短く書いた記事 | 記事は「どの型も、他の型より健康・不健康ということはない」と書く。PD への対応づけは書いていない |
| 5 | Sutton, A. (2012). But is it real? A review of research on the Enneagram. *Enneagram Journal* 5, 5–20. DOI 無し（Crossref・OpenAlex に DOI は無い。OpenAlex W2285853554） | ある（`sutton-2012-enneagram-research-review.pdf`。Wayback 2019-10-15 の写しで、元は Manchester Metropolitan 大学の機関リポジトリ。誌面の頁 5–20 が入っている） | エニアグラムの心理学の研究（信頼性・妥当性・Big Five）の総説 | Naranjo の DSM との対応づけは、検証されていないと書く。Wagner の Millon の尺度での研究を紹介する。専門家どうしの型の判定の一致は、DSM-IV の診断の一致と同じくらいだと書く |
| 6 | Wagele, E. (2012). The Enneagram as a standard for the DSM. *Psychology Today*（ブログ、2012-12-04） | 無い | 題からは、DSM の物差しとしてエニアグラムを使う提案 | **本文は読めていない**ので書かない。起点の論文は、DSM とエニアグラムを結ぶ議論の出典として引く |
| 7 | Matise, M. (2007). The enneagram: An innovative approach. *Journal of Professional Counseling: Practice, Theory & Research* 35(1), 38–58. DOI 10.1080/15566382.2007.12033832 | 無い | カウンセリングにエニアグラムを組み込む手引き | 要旨だけを読んだ。DSM-IV の診断基準とエニアグラムの対応を含む、とある。中身は読めていない |
| 8 | Wagner, J. P. (1980/1981). *A Descriptive, Reliability, and Validity Study of the Enneagram Personality Typology*. 博士論文, Loyola University Chicago. DOI 無し（OpenAlex W2575161296・eCommons luc_diss/2109） | 無い | 390 人で、型の安定性と、MBTI・Millon の尺度との関係を調べた最初の実証研究 | Newgent 2002 の紹介によれば、九つの型の間に Millon の尺度で有意な差が出た（併存的妥当性）。予測的妥当性は偶然よりは良いが、支持はされなかった |
| 9 | Newgent, R. A., Parr, P. E., Newman, I., & Wiggins, K. K. (2004). The Riso-Hudson Enneagram Type Indicator: Estimates of reliability and validity. *Measurement and Evaluation in Counseling and Development* 36(4), 226–237. DOI 10.1080/07481756.2004.11909744 | 無い | 287 人で、RHETI の内的一貫性と、NEO PI-R との関係を調べた | 要旨には PD が無い。Big Five との関係は、Newgent 2002（手元）に同じ研究の数字がある |
| 10 | American Psychiatric Association (2013). *Diagnostic and Statistical Manual of Mental Disorders* (5th ed.). DOI 10.1176/appi.books.9780890425596 | 無い | 精神疾患の診断の手引き | 第 II 部に十の PD、第 III 部に代替モデル（AMPD）。起点の論文は、AMPD がエニアグラムに似ていると書く（特性と、健康・不健康の水準） |
| 11 | Daniels, D., Saracino, T., Fraley, M., Christian, J., & Pardo, S. (2018). Advancing ego development in adulthood through study of the Enneagram system of personality. *Journal of Adult Development* 25(4), 229–241. DOI 10.1007/s10804-018-9289-x | ある（`daniels-2018-enneagram-ego-development.pdf`。出版社の版、CC BY） | エニアグラムの講座を受けた人の自我発達（Loevinger の段階）が上がったかを調べた | PD は扱っていない |
| 12 | Kang, M. J. (2015). Effects of Enneagram program for self-esteem, interpersonal relationships, and GAF in psychiatric patients. *Journal of Korean Academy of Psychiatric and Mental Health Nursing* 24(2), 116–126. DOI 10.12934/jkpmhn.2015.24.2.116 | ある（`kang-2015-enneagram-program-psychiatric.pdf`。Wayback 2018-07-24 の写しで、元は KoreaMed Synapse の PDF。韓国語で、英語の要旨がある） | 精神科の患者 46 人で、8 回のエニアグラムの講座が自尊感情・対人関係・GAF を上げた（非同等の対照群） | 対象は DSM-IV-TR で診断された精神科の患者で、PD に限らない。PD ごとの分析は無い |
| 13 | Tapp, K., & Engebretson, K. (2010). Using the Enneagram for client insight and transformation: A type eight illustration. *Journal of Creativity in Mental Health* 5(1), 65–72. DOI 10.1080/15401381003627277 | 無い | 型 8 の例で、臨床でのエニアグラムの使い方を示す | 要旨に PD は出てこない |
| 14 | Wyman, P. (1998). Integrating the MBTI and the Enneagram in psychotherapy: The core self and the defense system. *Journal of Psychological Type* 46, 28–40. DOI 無し（Crossref・OpenAlex に無い） | 無い | MBTI を「中心の自己」、エニアグラムを「防衛の仕組み」とする心理療法の枠組み | Sutton 2012 の紹介によれば、裏づけの証拠は示していない。PD との関係は分からない |
| 15 | Chestnut, B. (2008). Understanding the development of personality type: Integrating object relations theory and the Enneagram system. *Enneagram Journal* 1, 22–51. DOI 無し（Crossref・OpenAlex に無い） | 無い | 対象関係論で型の発達を説明する | 本文は読めていない |

### 取れなかったもの：試した所と、止まった理由

| # | 試した所 | 止まった理由 |
|---|---|---|
| 1 | Crossref（近い候補なし）・OpenAlex（本の記録だけ）・Internet Archive | 本。IA の 1 件は個人が上げた写しで、権利は未確認。ほかは貸出だけ。取らなかった |
| 2 | Crossref・OpenAlex・CiNii（所蔵の記録だけ）・Internet Archive | 本。OA の写しは無い |
| 3 | Crossref・OpenAlex・Internet Archive | 本。置き場は無い |
| 4 | psychotherapynetworker.org の Wayback の写し | 取れた（HTML） |
| 6 | psychologytoday.com（ブラウザの確認画面が返った）・Wayback（available API が 403、そのあと IA が一時停止していた） | 確認画面。ブラウザでの保存が要る |
| 7 | Crossref・OpenAlex（closed） | 有料（Taylor & Francis） |
| 8 | OpenAlex の置き場 ecommons.luc.edu（Cloudflare の確認画面で 403。ホストの一覧に足された）・同じ URL の Wayback（PDF の写しは無い） | 確認画面。OA だが、ブラウザでの保存が要る |
| 9 | Crossref・OpenAlex（closed） | 有料（Taylor & Francis）。同じ研究の一部は Newgent 2002（ERIC・手元）で読める |
| 10 | Crossref（DOI は確かめた） | 有料の本。取らない |
| 13 | Crossref・OpenAlex（closed） | 有料（Taylor & Francis） |
| 14 | Crossref・OpenAlex・Internet Archive（どれにも無い） | 置き場が無い |
| 15 | Crossref・OpenAlex・Internet Archive（どれにも無い） | 置き場が無い |

起点の論文の書誌との食い違いは二つある。#9 は、起点の書誌に巻 36(4) が抜けていて、Crossref では著者に Wiggins が加わる。#8 は、起点では 1980 年。Loyola の PDF の名前は 1981 年で、Newgent と Sutton も 1981 年として引く。

---

## B. エニアグラム × パーソナリティ障害・Big Five の文献（8 件）

| # | 書誌・DOI | 手元 | 一行の要約 | パーソナリティ障害との関係（確かめた範囲だけ） |
|---|---|---|---|---|
| B1 | Hook, J. N., Hall, T. W., Davis, D. E., Van Tongeren, D. R., & Conner, M. (2021). The Enneagram: A systematic review of the literature and directions for future research. *Journal of Clinical Psychology* 77(4), 865–883. DOI 10.1002/jclp.23097（オンラインは 2020-12-17。PMID 33332604） | 無い（有料。OA の版は見つからない） | 104 の標本の系統的レビュー。信頼性・妥当性はまちまち。Big Five とは理論と合う関係がある。九つの因子は出にくく、ウイングや型の間の動きの裏づけは乏しい | 要旨だけを読んだ。要旨に PD の言葉は無い。本文で PD を扱っているかは未確認 |
| B2 | Wagner, J. P., & Walker, R. E. (1983). Reliability and validity study of a Sufi personality typology: The enneagram. *Journal of Clinical Psychology* 39(5), 712–717. DOI 10.1002/1097-4679(198309)39:5<712::AID-JCLP2270390511>3.0.CO;2-3 | 無い（有料） | 390 人。型の安定性と、MBTI・Millon の尺度での型ごとの違いを示し、135 項目の質問紙を作った | 要旨によれば、Millon の尺度で、型ごとに有意に異なり、理論と合う側面が出た。測ったのは Millon の人格の尺度で、PD の診断との対応ではない |
| B3 | Akça, E., Ilgın, S. E., Şahin Çam, C., & Yanartaş, Ö. (2024). Multivariate association between personality beliefs and Enneagram personality theory: A canonical correlation analysis. *Psychiatry and Behavioral Sciences* 14(4), 132–139. DOI 10.5455/pbs.20240923031422 | ある（`akca-2024-enneagram-personality-beliefs-cca.pdf`。出版社の版、CC BY-NC-SA。第一頁の上に、別の号〔2019;9(1-2)〕の頭の書きが残っている。誌面の作りの誤りらしい。なお Crossref の著者名は崩れていて、PDF の表記が正しい） | 203 人で、PBQ-SF（PD ごとの信念）と、型・下位型の質問紙（ETASI）の正準相関を見た | 四つの関数が出た。①型 3・8・5 は、境界性・依存性の信念と負、シゾイドの信念と正。②強迫性の信念は型 1・6。③演技性・自己愛性・反社会性の信念は型 2・3・7・8。④シゾイド・境界性・自己愛性の信念は、型 4 が主。下位型では、自己保存だけがシゾイドの信念と相関した。対象は健康な人で、測ったのは PD の診断ではなく信念 |
| B4 | Akça, E., Ilgın, S., & Yanartaş, Ö. (2023). Dimensional relationship between enneagram personality types and personality beliefs: A preliminary study. *Neuroscience Applied* 2, 102994. DOI 10.1016/j.nsa.2023.102994 | 無い（sciencedirect の確認画面。Elsevier の API は 429） | 題からは、B3 と同じグループの予備的な研究。学会の抄録の巻らしいが、未確認 | 本文は読めていない。OpenAlex に要旨が無い |
| B5 | Firoozan, T., Khosropour, F., & Mehdizade Zare Anari, A. (2022). The relationship of the Enneagram personality types and the early maladaptive schemas to dependent personality disorder. *Journal of Positive School Psychology* 6(7), 3474–3481. DOI 無し（OpenAlex W7220039041） | ある（`firoozan-2022-enneagram-dependent-pd.pdf`。雑誌のサイトの PDF） | テヘランの相談機関の利用者 120 人で、RHETI・早期不適応スキーマ（Young の短縮版）・MCMI-III の相関を見た | 型 2・4・5・6・9 と依存性 PD に有意な正の相関があり、ほかの型には無い、と書く。早期不適応スキーマも依存性 PD と関係する。**注意**：雑誌の査読の質は確かめていない。論じ方にも粗さがある。型 5 と依存性 PD の正の相関を報告したすぐ後に、型 5 は依存性 PD を持ちえないと書いている。重く引く前に確かめが要る |
| B6 | Newgent, R. A., Parr, P. E., & Newman, I. (2002). *The Enneagram: Trends in Validation*. ERIC ED468827 | ある（`newgent-2002-enneagram-trends-validation.pdf`。ERIC の全文） | 1980〜2000 年ごろの妥当性の研究の総説（Wagner、Thrasher、NEO PI-R ほか） | Wagner（1981）と Wagner & Walker（1983）の、Millon の尺度での結果を引いて紹介する。RHETI と NEO PI-R の型ごとの相関も書く |
| B7 | Scott, S. A. (2011). *An Analysis of the Validity of the Enneagram*. 博士論文, College of William & Mary. DOI 10.25774/w4-b0e9-4630（OpenAlex の記録。Crossref では引けなかった） | ある（`scott-2011-enneagram-validity.pdf`。大学の機関リポジトリ、197 頁） | 124 項目に書き直した RHETI で 6401 人を集めて因子分析した。九つの型に当たる九つの因子が出た、と報告する | PD は扱っていない。RHETI と NEO PI-R の関係の先行研究をまとめている |
| B8 | Ramos-Vera, C., Serpa Barrientos, A., Baños-Chaparro, J., Vallejos Saldarriaga, J., & Saintila, J. (2022). Enneagram typologies and healthy personality to psychosocial stress: A network approach. *Frontiers in Psychology* 13, 1051271. DOI 10.3389/fpsyg.2022.1051271 | ある（`ramos-vera-2022-enneagram-network-stress.pdf`。出版社の版、CC BY） | ペルーの大学生 859 人で、型と、心理社会的なストレスに対する健康な人格を、ネットワーク分析で見た。型 6・7・8 が中心 | PD は扱っていない。序論で、不健康な特徴が強まると不適応な対処が強まると論じ、CBT の不適応スキーマにつなぐ（理論の段） |

### 候補にしたが選ばなかったもの

- Saeidi et al.（2019・2020）：物質使用障害の患者と型（DOI 10.5812/jjhs.90424・10.5812/mejrh.98710）。PD ではないので外した。
- Yanartaş et al.（2022）：ETASI（型と下位型の質問紙）のトルコ語版の妥当性（DOI 10.21673/anadoluklin.1104082）。B3 が使った道具の出どころ。要るときに取る。
- Sutton（2007）：博士論文（White Rose eTheses）。Big Five との関係を含む。
- Lee（2002）：精神科看護へのエニアグラムの応用（DOI 10.12934/jkpmhn.2002.11.3.285、closed）。

---

## 手元に取った写し（台帳 `pd/knowledge/raw/manifest.md` の P-084〜P-092）

| 手元のファイル | 書誌 | 取得先と性格 | 状態の案 |
|---|---|---|---|
| sutton-2012-enneagram-research-review.pdf | Sutton (2012). But is it real? *Enneagram Journal* 5, 5–20 | Wayback 2019-10-15（元は e-space.mmu.ac.uk、機関リポジトリ） | 取得済。本文の一部を読んだ |
| daniels-2018-enneagram-ego-development.pdf | Daniels et al. (2018). *J Adult Dev* 25(4), 229–241. DOI 10.1007/s10804-018-9289-x | link.springer.com（出版社の版・CC BY） | 取得済。要旨を読んだ |
| kang-2015-enneagram-program-psychiatric.pdf | Kang (2015). *J Korean Acad Psychiatr Ment Health Nurs* 24(2), 116–126. DOI 10.12934/jkpmhn.2015.24.2.116 | Wayback 2018-07-24（元は synapse.koreamed.org） | 取得済。英語の要旨を読んだ |
| daniels-2011-nine-personality-types-wayback.html | Daniels (2011). *Psychotherapy Networker* のウェブの記事 | Wayback 2022-10-24 | 取得済。読んだ |
| akca-2024-enneagram-personality-beliefs-cca.pdf | Akça et al. (2024). *Psychiatry Behav Sci* 14(4), 132–139. DOI 10.5455/pbs.20240923031422 | doi.org から出版社の版（CC BY-NC-SA） | 取得済。要旨と考察の一部を読んだ |
| firoozan-2022-enneagram-dependent-pd.pdf | Firoozan, Khosropour, Anari (2022). *J Positive School Psychology* 6(7), 3474–3481 | journalppw.com（雑誌のサイト。誌の質は未確認） | 取得済。要旨と考察の一部を読んだ |
| newgent-2002-enneagram-trends-validation.pdf | Newgent, Parr, Newman (2002). ERIC ED468827 | files.eric.ed.gov | 取得済。Wagner と NEO PI-R の節を読んだ |
| scott-2011-enneagram-validity.pdf | Scott (2011). 博士論文, William & Mary | scholarworks.wm.edu（機関リポジトリ） | 取得済。要旨を読んだ |
| ramos-vera-2022-enneagram-network-stress.pdf | Ramos-Vera et al. (2022). *Front Psychol* 13, 1051271. DOI 10.3389/fpsyg.2022.1051271 | frontiersin.org（出版社の版・CC BY） | 取得済。要旨と序論の一部を読んだ |

ブラウザでの保存を頼む候補は三つ：#8 Wagner 1980（eCommons。OA だが確認画面）・#6 Wagele 2012（psychologytoday.com。確認画面）・B4 Akça 2023（sciencedirect。確認画面）。B1 Hook 2021 は有料で、有料の手段はとらない（sources §5-6）。
