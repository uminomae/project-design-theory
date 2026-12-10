# 年齢・学年・経歴ごとの、成人の自我発達段階の分布（論文の照合）

- 作成：2026-12-05（Claude Opus 5.5）。Issue #243 の調べ。
- 何のための記録か：#241（管理手法のデザインの一つめのモジュール）の元になる論（`ANALYSIS-stages-to-components-20261205.md`）が、集まりの年齢・経歴から、多い段階の目安を引くための材料。
- 流れ：ChatGPT に、年齢・学年・経歴ごとの段階の分布を載せた査読論文を挙げてもらい（`.cache/chatgpt-review/box/flow243-stage-dist/01-reply.md`。本体の checkout の手元にあり、git に入らない）、挙がった 25 本を一本ずつ原典で照らした。この記録は、その照らした結果だけをまとめる。
- 読み方：
  - 「原典」の数・頁は、論文の表と本文のまま写した。英語は短い抜き出し。
  - 「この記録の読み」と書いた所は、Claude が原典の数を並べて推測したもの。どの原典も、集まりの年齢・経歴から段階の目安を引くやり方を書いていない。
  - 段階の名前は、集まりの多くの人の特徴の目安として使う。一人ひとりを判定する札にしない。
  - 段階の記号：Loevinger の文章完成法（WUSCT）の E3＝自己保護、E4＝同調（順応）、E5＝自己意識（専門家）、E6＝良心（達成者）、E7＝個人主義（多元）、E8＝自律（戦略家）。古い記号では I-2＝衝動、Δ＝自己保護、I-3＝同調、I-3/4＝自己意識、I-4＝良心、I-4/5＝個人主義、I-5＝自律。括弧の中の呼び名は、repo の「発達段階とは」（`pd/knowledge/research/developmental-stages/READER-developmental-stages.md`）の対照による。Kegan の主客面接（SOI）は別の物差しで、`4/3` は第 4 の構造が優勢になった移行の評定。
- 材料と照合の状態：
  - 照合の状態の語は `docs/rules/sources.md` §3。載せてよい写しは §5 の決まり 8。
  - 査読の確かでない誌・捕食的と言われる出版社の誌は、その旨を書き、論拠にしない。
  - 取った PDF の置き場：`.cache/raw/flow-patterns/`（本体の checkout の手元。git に入らない）。
  - 著者が ResearchGate に上げた写しを手で保存した三本（Cohn 1991・Syed & Seiffge-Krenke 2013・Loevinger ほか 1985）は、`pd/knowledge/raw/` に置き（git に入らない）、台帳 `pd/knowledge/raw/manifest.md` に載せた。2026-12-05 に本文で照らした。
- 公開ページからは指さない（stance 2-7）。

## 0. 要点

- 分布は、誰を測ったかで大きく変わる。同じ「管理職」でも、米国の管理職・監督者 497 人は専門家（E5）と達成者（E6）に寄り、自分から研究や研修に加わった人・著者の支援先・後期の段階で選んだ人の標本は後ろの段階に寄る（Cook-Greuter 2013, p.19 の Table 3・Merron ほか 1987, p.278・Rooke & Torbert 1998・Brown 2012, p.565）。
- 日本の学年ごとの分布では、小学生から中学 1 年は衝動（I-2）、中学 2 年から高校 1 年は自己保護（Δ）、高校 2・3 年は自己意識（I-3/4）がいちばん多い（大野 2002, p.151 の Table 6）。
- 青年期の後期から成人期の前期では、どの研究でも一番多いのは自己意識（E5）か良心（E6）か、Kegan の第 3 から第 4 の範囲だった（Westenberg & Gjerde 1999, p.244・齋藤ほか 2013, p.104・竹井ほか 1999, p.172）。1970 年代の米国の大学生の平均も、おおむね自己意識と良心の間（4＝同調・6＝良心の物差しで 5.0〜6.4）で、4 年間でほとんど変わらない（Loevinger ほか 1985, pp.954–955 の Table 4・5）。同じ 14〜24 歳でも伸び方は四通りに分かれ、伸びは成人形成期に鈍る（Syed & Seiffge-Krenke 2013, p.378）。
- WUSCT の性差（女子が上）は、中学・高校の年齢で大きく、大学で縮み、年長の大人では消える（Cohn 1991, p.260 の Table 3）。
- 中年の大学卒の女性と、年長の父親では、良心（E6）と自己意識（E5）が多い（Lilgendahl ほか 2013, p.409・Stelle & Sheehan 2011, Table 2）。
- 管理職・専門職の標本の多くは小さく、自分から加わった人か、研究者の人脈で集めた人。最多は、校長 20 人で良心（E6）、管理職研修の 67 人で Kegan の 4、MBA の管理職 49 人で Goal-oriented（E6 にあたる）、オーストラリアのリーダー育成の参加者 374 人で良心（E6）67.4% だった（Gilbride ほか 2021, 表 2・Strang & Kuhnert 2009, p.428・Merron ほか 1987, p.278・Vincent ほか 2013 の研究を収めた著者の博士論文, p.106 の Table 3.2）。日本の新卒の入社者と、日本の管理職を、同じ物差しで測った分布の論文は見つからなかった。
- よく引かれる Rooke & Torbert（2005, HBR）の管理職の数は、論文の中では二次の形でしか出ず、母集団の書き方が論文ごとに違う（§6）。
- この記録の読み：集まりの段階の目安は、年齢だけでなく、学歴・集め方・物差し（WUSCT・SOI・LDP）を合わせて引く。数は「その条件の集まりでは多い」までで、ほかの集まりの割合には写さない。

## 1. すでに repo で本文照合済の分布

`pd/knowledge/research/developmental-stages/READER-developmental-stages.md` で本文照合済のもの。ここでは読み直さず、そのファイルを指す（`sources.md` §4-5）。

- Cook-Greuter（2013）*Nine Levels of Increasing Embrace in Ego Development*（刷り前の版）：p.19 の Table 3。米国の大人 4,510 人では専門家 36.5%・達成者 29.7% が多い。同じ表に、米国の管理職・監督者 497 人（専門家 47.8%・達成者 34.8%）、英国の管理職・コンサルタント 535 人、自分で申し込んだ国際の 3,397 人の列がある。
- Cook-Greuter（2004）Making the case for a developmental perspective. *Industrial and Commercial Training* 36(7)：pp.278–279 の Table I。同じ 4,510 人の分布を Torbert の呼び名で載せる。大人のおよそ 75〜80% が慣習の段階。
- 佐々木正宏（1981）SCT による女子青年の自我発達の測定（教育心理学研究 29(2)）と、男子青年の自我発達（東京大学教育学部紀要 21）：女子は 15 歳で同調、23 歳で良心が最多。男子は 14〜19 歳で同調、22〜23 歳で自己意識が最多（どれも各 20 人。p.151 の TABLE 7・p.187 の表 4）。
- 大野和男（1997）子どもは自分の成長をどのように感じているのか（心理学研究 68(2)）：小 5〜高 3 の 799 人。p.98 の Table 2。小学生は衝動、中学で自己保護が増え、高校で自己意識が三割前後。

## 2. 年齢・経歴ごとに、本文照合済の論文から言える多い段階

各行は「標本の条件 → 多い段階（出典・表・頁）」。数は §1 と §3 の各項のまま。§4 の要旨照合済・二次資料のみのものは入れない。

- 日本の小学 5・6 年・中学 1 年（公立、1992 年頃）→ 衝動（I-2）。小 5 65.8%・小 6 63.3%・中 1 50.0%（大野 2002, p.151 の Table 6）。
- 日本の中学 2 年〜高校 1 年（公立）→ 自己保護（Δ）。中 2 28.3%・中 3 45.8%・高 1 30.8%。ただし中 2 は I-2 27.4%・I-3 25.5% と近く、高 1 は I-3/4 26.9% と近い（大野 2002, p.151 の Table 6）。
- 日本の高校 2・3 年（公立）→ 自己意識（I-3/4）。高 2 32.4%・高 3 33.9%（大野 2002, p.151 の Table 6）。
- 日本の中学・高校の年齢の女子・男子（東京近郊、1979〜1981 年）→ 同調。女子 15 歳で 7/20、男子 14〜19 歳で 8/20（佐々木 1981。§1）。
- カナダの 7〜9 年生（農村・小さな町）→ 7・8 年は自己保護（Δ）39/116・48/119、9 年は自己意識（I-3/4）33/99（Gfellner 1986, p.152 の Table II）。
- WUSCT の研究をまとめた青年（男女別の平均の位置）→ 年少の青年は自己保護と同調の間、年長の青年は同調と自己意識の間。どちらも女子が一段上（Cohn 1991, pp.260–261。人数の分布ではない）。
- ドイツ西部の 14・15 歳（98 人）→ 平均は同調の近く（14 歳 4.37・15 歳 4.22）。17 歳は自己意識（5.00）（Syed & Seiffge-Krenke 2013, p.377 の Table 1・p.376。平均で、人数の分布ではない）。
- 日本の大学生（国立大学、40 人）→ Kegan の第 3 から第 4 の範囲に 38/40。4/3 以上は 13/40（齋藤ほか 2011, p.46 の Table 4-1・4-2）。
- 日本の理学療法学科 3 年（高校卒で入学した人）→ 自己意識（I-3/4）。男 57.1%・女 76.0%（竹井ほか 1999, p.172 の本文。誌の査読は不明）。
- カナダの大学 1 年 → 良心（I-4）41/98（Gfellner 1986, p.152 の Table II）。
- WUSCT の研究をまとめた大学 1 年 → 男女とも同調と良心の間（Cohn 1991, p.261。平均の位置）。
- 米国の大学生（1970 年代。工科の大学と、中西部の私立のリベラルアーツの大学）→ 平均は 4＝同調・6＝良心の物差しで 5.0〜6.4。工科の大学の男は入学時 5.3〜5.6、私立の大学の女は 6.1〜6.4。1 年から 4 年への変わりは小さい（Loevinger ほか 1985, pp.954–955 の Table 4・5。平均だけで、段階の分布は載せない）。
- 日本の 20〜30 代（愛媛と関西、1987 年）→ 女は 20 歳以降、同調（I-3）と自己意識（I-3/4）が大半（渡部・山本 1989, p.291 の本文。図 1 は帯グラフで、数は書かれていない）。
- 米国の 23 歳（同じ人を 14 歳から追った 97 人）→ 自己意識（E5）42/97、次に良心（E6）31/97（Westenberg & Gjerde 1999, p.244 の Table 4）。
- ドイツ西部の 24 歳（同じ 98 人。職業訓練 42%・就業 39%・在学 16%）→ 平均 5.49 で、自己意識と良心の間。軌跡は四つで、著者が成人形成期にも伸びが続いたとするのは moderate progression の 32/98（Syed & Seiffge-Krenke 2013, pp.376–378）。
- 日本の 25〜35 歳（著者の知人と紹介、学歴は高めに寄る）→ Kegan の 4/3 以上が 27/40（齋藤ほか 2013, p.104 の Table 3）。
- 米国の大人一般（18〜82 歳、4,510 人）→ 専門家 36.5%・達成者 29.7%（Cook-Greuter 2013, p.19 の Table 3。§1）。
- 米国の大学卒の女性、43 歳と 61 歳（同じ 79 人）→ 良心（E6）。43 歳 25/79（自己意識 23・個人主義 20 と近い）、61 歳 35/79（Lilgendahl ほか 2013, p.409 の Table 1）。
- 米国の白人の父親、52〜80 歳（96 人）→ 自己意識（E5）43%・良心（E6）38%（Stelle & Sheehan 2011, Table 2）。
- MBA の在学生・修了者でフルタイムの管理職・専門職（米国、平均 31 歳、49 人）→ Goal-oriented（E6 にあたる）19/49。著者は標本が後の段階に寄ると書く（Merron ほか 1987, p.278 の表 1）。
- 米国の管理職・監督者（497 人）→ 専門家 47.8%・達成者 34.8%（Cook-Greuter 2013, p.19 の Table 3。§1）。
- オーストラリアの地域のリーダー育成・管理職研修の参加者（374 人、平均 40 歳、大学卒 75%）→ 良心（E6）252/374（67.4%）、次に自己意識 57（15.2%）・個人主義 52（13.9%）（Vincent ほか 2013 の研究を収めた著者の博士論文, p.106 の Table 3.2）。
- 管理職の研修の参加者（米国アトランタ、雇い主の派遣、平均 46 歳、67 人）→ Kegan の物差しの LDL 4 が 32、LDL 3 が 28（Strang & Kuhnert 2009, p.428 の表 5）。
- 国際的に組織で働くリーダー（Harthill が 2005〜2015 年に測った 5,000 人。集め方は書かれていない）→ Achiever 55%・Individualist 26%（Rooke 2018, p.5 の表 1。依頼された記事で、内部の査読だけ）。
- 学校長（イングランド、20 人、研究者の人脈と SNS で集め、後半は経験の長い人を意図して足した）→ 良心（Conscientious）8・個人主義（Individualist）7・自己意識（Self-Aware）5（Gilbride ほか 2021, 表 2）。
- CEO（著者らが相談役として関わった 10 組織）→ Strategist 4・Achiever 3 ほか。Strategist 以後が 5/10（Rooke & Torbert 1998, 表 4）。著者の支援先なので、CEO 一般の分布ではない。
- ソーシャルワーカー（米国ウィスコンシン州、10 人）→ 学士の実務家 5 人は Kegan の第 3、研修の講師 5 人は第 4 か、その先への移行（Trimberger & Bugenhagen 2015, pp.20–21）。
- 性別：WUSCT の性差（女子が上）は、7〜12 年で重みつき g 0.48〜0.70、大学 1 年 0.25、大学 2〜4 年 0.13、平均 38〜74 歳 −0.07（Cohn 1991, p.260 の Table 3）。この記録の読み：大人の集まりでは、男女で段階の目安を分けなくてよい。
- 女性起業家（ドイツ・アイルランド）は、出版社に問題があるので、ここには入れない（§3-2 の Schneider ほか 2019）。
- 日本の新卒の入社者・日本の管理職（一般社員・課長・部長・役員を同じ物差しで比べたもの）の分布を示した論文は見つからなかった（§5）。

## 3. 本文照合済

### 3-1. 年齢・学年・成人期

### 渡部雅之・山本里花（1989）文章完成法による自我発達検査の作成―LoevingerのWU-SCTの翻案とその簡易化
- 書誌：教育心理学研究 37(3), 286–292. [doi:10.5926/jjep1953.37.3_286](https://doi.org/10.5926/jjep1953.37.3_286)（JaLC・Crossref で確認）
- 査読：はい（査読誌。「資料」の欄）
- 読んだ写し：[J-STAGE](https://www.jstage.jst.go.jp/article/jjep1953/37/3/37_286/_article/-char/ja)（出版社＝日本教育心理学会の公開版）
- 照合の状態：本文照合済
- 要点（頁つき）：
  - 標本（pp.288–289）：愛媛県の公立の小 5・6、中 2、高 1、大阪・奈良・滋賀の国立大学生（主に 3・4 年）、成人（20・30 代と 40 代以上）。有効 612 人（女 333・男 279）。1987 年 6〜7 月。
  - TABLE 3（p.289）：女 小 48・中 41・高 64・大 51・20〜30 代 71・40 代以上 58。男 小 45・中 45・高 89・大 36・20〜30 代 30・40 代以上 34。
  - 図 1（p.291）は男女別・年齢群別の分布の帯グラフで、段階ごとの数・百分率は書かれていない。
  - 本文（p.291）：女は大学生まで上の段階の比率が増え、成人群では I-3 が増える。「20歳以降はI‑3,I‑3/4段階が大半を占める」。男は高校生で I-4 が現れ、40 代以上で I-3 以下がいなくなる。
  - 著者の注意（pp.288, 291）：高校は「その地区の有名進学校」、高校・大学生は「いわゆる一流校から抽出」。成人群の母集団が男女で違うので、性差とは断定できない。

### P. M. Westenberg・P. F. Gjerde（1999）Ego Development during the Transition from Adolescence to Young Adulthood: A 9-Year Longitudinal Study
- 書誌：Journal of Research in Personality 33(2), 233–252. [doi:10.1006/jrpe.1999.2248](https://doi.org/10.1006/jrpe.1999.2248)（Crossref で確認）
- 査読：はい
- 読んだ写し：[academia.edu 107369506](https://www.academia.edu/107369506/Ego_Development_during_the_Transition_from_Adolescence_to_Young_Adulthood_A_9_Year_Longitudinal_Study)（上げたアカウントは共著者 Per F. Gjerde の名と所属。本人が上げたかは頁の表示より先は確かめられない。中身は出版社の組版）
- 照合の状態：本文照合済（共著者の名のアカウントの写し）
- 要点（頁つき）：
  - 標本（pp.239–240）：Block and Block の縦断研究。米国の都市部、社会階層はまちまち。14 歳と 23 歳の両方を受けた 98 人のうち、14 歳で E7 から 23 歳で E3 へ下がった男 1 人を除いた 97 人。
  - 測定（p.240）：14 歳は青年版（Form 2-77）、23 歳は成人版（Form 81）。
  - Table 4（p.244）：14 歳 E3 31・E4 40・E5 24・E6 2。23 歳 E3 4・E4 11・E5 42・E6 31・E7 8・E8 1。
  - 最頻（pp.240–241）：14 歳は女 E4・男 E3。23 歳は女 E5 と E6、男 E5。下がったのは 97 人中 2 人（pp.244–245）。
  - 要旨：the Self-aware level represents a developmental ''hurdle''

### B. M. Gfellner（1986）Ego Development and Moral Development in Relation to Age and Grade Level during Adolescence
- 書誌：Journal of Youth and Adolescence 15(2), 147–163. [doi:10.1007/BF02141735](https://doi.org/10.1007/BF02141735)（Crossref で確認）
- 査読：はい
- 読んだ写し：[academia.edu 53379870](https://www.academia.edu/53379870/Ego_development_and_moral_development_in_relation_to_age_and_grade_level_during_adolescence)（上げたアカウントは著者 Barbara Gfellner の名。中身は出版社の版のスキャン）
- 照合の状態：本文照合済（著者の名のアカウントの写し）
- 要点（頁つき）：
  - 標本（pp.150–151）：12〜21 歳の 517 人。7〜12 年生（10 年生なし）と大学 1 年。カナダ中西部の三つの農村と一つの小さな町の学校と、大学の心理学の授業から、自分から加わった人。
  - Table II（p.152）の最多：7 年 Δ 39/116、8 年 Δ 48/119、9 年 I-3/4 33/99、11 年 I-3/4 28/62、12 年 I-4 11/23、大学 I-4 41/98。大学では I-4/5 17・I-5 13 もいる。
  - 分母が Table I と Table II で少し違う（7 年 117 と 116、11 年 61 と 62、大学 97 と 98）。
  - 著者の注意：高校の上の学年からは中退による選抜的な脱落がある（考察の節。写しの文字では頁を特定できなかった）。社会経済的地位が高いほど 1〜2 年早く段階に達する（要旨）。

### 齋藤信・亀田研・杉本英晴・平石賢二（2013）Keganの構造発達理論に基づく青年期後期・成人期前期における自己の発達―Eriksonの心理社会的危機との関連
- 書誌：発達心理学研究 24(1), 99–110. [doi:10.11201/jjdp.24.99](https://doi.org/10.11201/jjdp.24.99)（JaLC で確認）
- 査読：はい（原著）
- 読んだ写し：J-STAGE の PDF（出版社＝日本発達心理学会の公開版）
- 照合の状態：本文照合済
- 要点（頁つき）：
  - 標本（p.102）：青年期後期＝国立大学の学部生 40 人（2011 年稿と同じ人）。成人期前期＝25〜35 歳 40 人（著者の知人かその紹介）。Table 2 では学歴が高めに寄る（大学院卒 15・四大卒 21 など）。
  - Table 3（p.104）：4/3 以上は青年期後期 13/40、成人期前期 27/40。得点 3 から 4 の範囲は 38 と 39。成人期前期の内訳は 3＝2・3(4)＝4・3/4＝7・4/3＝10・4(3)＝8・4＝8・5/4＝1。
  - 年齢と SOI の順位相関 rs＝.38（p<.001。p.105 の Table 4）。
  - 著者の注意（p.109）：参加者の構成に偏りがある。横断研究で、縦断の結果とは区別が要る。

### J. P. Lilgendahl・R. Helson・O. P. John（2013）Does Ego Development Increase During Midlife? The Effects of Openness and Accommodative Processing of Difficult Events
- 書誌：Journal of Personality 81(4), 403–416. [doi:10.1111/jopy.12009](https://doi.org/10.1111/jopy.12009)（Crossref で確認）
- 査読：はい
- 読んだ写し：[academia.edu 104243264](https://www.academia.edu/104243264/Does_Ego_Development_Increase_During_Midlife_The_Effects_of_Openness_and_Accommodative_Processing_of_Difficult_Events)（上げたアカウントは第三著者 Oliver John の名）
- 照合の状態：本文照合済（著者の名のアカウントの写し）
- 要点（頁つき）：
  - 標本（pp.406–407）：Mills Longitudinal Study。1935〜39 年生まれ、大学 4 年で初めて調べた女性のうち、43 歳と 61 歳の両方で WUSCT を受けた 79 人。白人 76 人。
  - Table 1（p.409）43 歳：Impulsive 1・Self-protective 1・Conformist 3・Self-aware 23・Conscientious 25・Individualistic 20・Autonomous 6。61 歳：Conformist 以下 0・Self-aware 7・Conscientious 35・Individualistic 27・Autonomous 10。上昇 37・不変 36・低下 6。
  - 平均は上がった、t(78)＝5.10、d＝.57（p.409）。
  - 著者の注意（pp.412–413）：標本が小さく、大学教育を受けた特定の年代の女性に偏る。

### 大野和男（2002）Loevingerによる自我発達理論に基づいた青年期における学年差・性差の検討
- 書誌：発達心理学研究 13(2), 147–157. [doi:10.11201/jjdp.13.147](https://doi.org/10.11201/jjdp.13.147)（JaLC で確認）
- 査読：はい（原著）
- 読んだ写し：[J-STAGE](https://www.jstage.jst.go.jp/article/jjdp/13/2/13_KJ00001023917/_article/-char/ja)（出版社の公開版）
- 照合の状態：本文照合済
- 要点（頁つき）：
  - 標本（p.149）：公立の小 5〜高 3 の 799 人（男 391・女 408）。学校を通じて頼んだ。地域は書かれていない。
  - 測定（pp.149–150）：WUSCT 36 項目を、中・高の男女版と小学生版の 4 種に作った。原版の手引きで採点。
  - Table 6（p.151）学年別の %（I-2／Δ／Δ/3／I-3／I-3/4）：小 5 65.8/20.3/3.8/10.1/—、小 6 63.3/25.0/5.0/6.7/—、中 1 50.0/17.6/10.8/21.6/—、中 2 27.4/28.3/6.6/25.5/12.3、中 3 29.2/45.8/6.3/13.5/5.2、高 1 22.3/30.8/4.6/15.4/26.9、高 2 21.9/22.9/8.6/14.3/32.4、高 3 13.2/30.6/7.4/14.9/33.9。
  - Table 7（男）・Table 8（女）（p.152）：I-3/4 は女で中 2（24.5%）、男で高 1（19.7%）に初めて出る。
  - 論文の中の数の食い違い：Table 7・8 の最後の「%」の行は、どちらも Table 6 の全体の行（33.0/28.0/6.8/15.9/16.0）と同じ数。男女別の表に全体の数が入っていて、原表の写し誤りの恐れがある。
  - 1997 年稿との関わり：本文は大野（1997）を引く（p.155）。この記録の読み：§1 の 1997 年稿（`READER-developmental-stages.md` の記述）も分析は 799 人で、中学の自己保護の 17.6→45.8% は 2002 年稿の Table 6 の中 1・中 3 の Δ と同じ数なので、同じデータの恐れが高い。1997 年稿は今回読み直していないので、確かめてはいない。二つを別の研究として数えない。
  - 著者の注意（p.155）：高 3 までで、その後の変化は調べていない。

### 竹井仁・池田由美・柳澤健（1999）文章完成法による医療系短期大学生の自我発達測定（第1報）―測定法の検討
- 書誌：東京保健科学学会誌 2(2), 168–175. [doi:10.24531/jjhs.2.2_168](https://doi.org/10.24531/jjhs.2.2_168)（JaLC で確認）
- 査読：不明（「研究と報告」の欄。誌面から査読の有無を確かめられなかった）
- 読んだ写し：[J-STAGE](https://www.jstage.jst.go.jp/article/jjhs/2/2/2_KJ00001519847/_article/-char/ja)（出版社の公開版）
- 照合の状態：本文照合済
- 要点（頁つき）：
  - 標本（p.171）：東京都立保健科学大学の理学療法学科 3 年 117 人（男 32・女 85）。短大・大学卒で入った人は男 4・女 6。
  - 測定（p.171）：渡部・山本の WY-SCT。統合的段階は自律的段階に含めた 8 段階。
  - 結果（p.172。表でなく本文の文）：実習前、高校卒だけで、男 Δ 3.6%・Δ/3 10.7%・I-3 28.6%・I-3/4 57.1%・I-4 0%。女 Δ 0%・Δ/3 6.3%・I-3 11.4%・I-3/4 76.0%・I-4 6.3%。
  - 著者の注意（pp.172–173）：短大・大学卒が少ないので高校卒だけで比べた。男の回答の単純さが、段階をやや低くした一因かもしれない。

### 齋藤信・杉本英晴・亀田研・平石賢二（2011）大学生における自己の構造発達―Keganの構造発達理論に基づいて
- 書誌：青年心理学研究 23(1), 37–54. [doi:10.20688/jsyap.23.1_37](https://doi.org/10.20688/jsyap.23.1_37)（JaLC で確認）
- 査読：はい（原著）
- 読んだ写し：[J-STAGE](https://www.jstage.jst.go.jp/article/jsyap/23/1/23_KJ00008019733/_article/-char/ja/)（出版社の公開版）
- 照合の状態：本文照合済
- 要点（頁つき）：
  - 標本（p.42）：国立大学の学部生 40 人（男女 20 人ずつ）。1 年 3・2 年 20・3 年 4・4 年 13。教育学部 27 ほか。2007 年。
  - Table 4-1（p.46）：得点 3 から 4 の範囲に 38 人。3/2 と 5/4 が 1 人ずつ。
  - Table 4-2（p.46）：4/3 以上は 1・2 年 5/23、3・4 年 8/17、計 13/40。
  - Table 4-3（p.46）：ニュージーランドの大学生 58 人（Kroger & Green 2004）では高群 25/58。日本は高群 32%、NZ は 43%。
  - 著者の注意（p.50）：3→4 と 4→5 のどちらの移行と読むかで、評定者の見解が分かれる場合がある。

### C. D. Stelle・N. W. Sheehan（2011）Exploring Paternal Maturity in the Relationships between Older Fathers and Adult Children
- 書誌：International Journal of Aging and Human Development 72(1), 45–65. [doi:10.2190/AG.72.1.c](https://doi.org/10.2190/AG.72.1.c)（Crossref で確認）
- 査読：はい
- 読んだ写し：[PMC3677600](https://pmc.ncbi.nlm.nih.gov/articles/PMC3677600/)（NIH の著者稿＝公的機関）
- 照合の状態：本文照合済
- 要点（節つき。PMC の版に頁は無い）：
  - 標本（Methodology）：コネチカット州。退職者の会・退役軍人の会・教会などから募った。207 部配って 130 部が戻り、分析は 96 人。全員白人。Table 1：平均 67.4 歳（52〜80）。大卒 31%・大学院 25%。
  - 測定：WUSCT の男性用 Form 81 の 18 項目。項目合計を段階に換算。
  - Table 2：Conformist 8%・Self-aware 43%・Conscientious 38%・Individualistic 9%・Autonomous 2%。
  - 著者の注意（Limitations）：自分から加わった人の偏り。標本が小さく、一般化に限りがある。

### L. D. Cohn（1991）Sex Differences in the Course of Personality Development: A Meta-Analysis
- 書誌：Psychological Bulletin 109(2), 252–266. [doi:10.1037/0033-2909.109.2.252](https://doi.org/10.1037/0033-2909.109.2.252)（Crossref で確認）
- 査読：はい
- 読んだ写し：[ResearchGate 21327904](https://www.researchgate.net/publication/21327904_Sex_differences_in_the_course_of_personality_development_A_meta-analysis)（著者 Lawrence Cohn が上げた写し。pjdhiro が手で保存）。中身は出版社（APA）の誌面で、頁は誌面の頁。
- 照合の状態：本文照合済（著者が上げた誌面の写し）
- 要点（頁つき）：
  - 材料（p.257）：1970 年から 1987 年 4 月までの、WUSCT を使った研究。男女の片方だけの標本・臨床の標本・人口の情報の無いものなどを除いた。
  - 結果（p.257）：65 研究から独立した効果量 113。女子が有意に上の標本は 39、男子が有意に上は 2。
  - Table 3（p.260。年齢のそろった群。重みつき g で、正は女子が上）：5〜6 年 −0.20、7 年 0.48、8 年 0.63、9 年 0.60、10 年 0.63、11 年 0.58、12 年 0.70、大学 1 年 0.25、大学 2〜4 年 0.13、平均 22〜35 歳 0.21、平均 38〜74 歳 −0.07。年齢の混ざった群でも、12〜15 歳 0.55 から 23〜43 歳 0.12 へ下がる。
  - 7〜12 年をまとめると重みつき g＝0.61。女子の平均は男子の 73% より上（p.259）。
  - 段階の位置（pp.260–261。60 標本・4,598 人の男女別の平均から）：年少の青年の多くは自己保護と同調の間で、女子が少なくとも一段上。年長の青年は同調と自己意識の間で、ここでも女子が一段上。大学 1 年は男女とも同調と良心の間。
  - 著者の注意（p.261）：大人の標本の 4 割は夫婦か同居の組で、組では性差がほぼ無い（g＝0.006）。組のほうが年上なので、年齢による減りか、似た人どうしの組かは分けられない。大学 1 年での急な減りは標本の違いだけでは説明できない、とする。
  - 要旨："disappeared entirely among older men and women"（p.252）

### M. Syed・I. Seiffge-Krenke（2013）Personality Development from Adolescence to Emerging Adulthood: Linking Trajectories of Ego Development to the Family Context and Identity Formation
- 書誌：Journal of Personality and Social Psychology 104(2), 371–384. [doi:10.1037/a0030070](https://doi.org/10.1037/a0030070)（Crossref で確認）
- 査読：はい
- 読んだ写し：[ResearchGate 230868828](https://www.researchgate.net/publication/230868828_Personality_Development_From_Adolescence_to_Emerging_Adulthood_Linking_Trajectories_of_Ego_Development_to_the_Family_Context_and_Identity_Formation)（第一著者 Moin Syed が上げた写し。pjdhiro が手で保存）。中身は出版社（APA）の誌面で、頁は誌面の頁。
- 照合の状態：本文照合済（著者が上げた誌面の写し）
- 要点（頁つき）：
  - 標本（p.375）：ドイツの縦断研究の 145 人から、両親のそろった家族で、データのそろった 98 人（68%）。全員が西部に住み、家族の 52% が中流。開始時は 7 年生。14・15・17・24 歳の四回。24 歳では職業訓練 42%・就業 39%・在学 16%。
  - 測定（p.375）：WUSCT。子は 14・15・17 歳で青年版（Form 2-77）、24 歳で成人版（Form 81）。両親は子が 15 歳のときに成人版。
  - Table 1（p.377）：子の平均は 14 歳 4.37・15 歳 4.22・17 歳 5.00・24 歳 5.49。両親は母 4.17・父 4.12。本文（p.376）は、14・15 歳は同調の近く、17 歳は自己意識、24 歳は自己意識と良心の間で、10 年で平均 1.12 段上がった、両親は同調の少し上、と書く。
  - 四つの軌跡（p.378。成長の係数は Table 3、形は Figure 1（p.379））：normative stable 48 人（49%）、moderate progression 32 人（33%）、rapid progression 13 人（13%）、stable low 5 人（5%）。moderate progression のほかは、成人形成期に伸びが止まりかける。
  - 軌跡に男女差は無く、社会経済的地位・24 歳の就業の別による違いも無かった（p.378）。
  - rapid progression の群は、家族の Personal Growth の得点と、両親の自我発達の得点が高かった（p.378）。
  - 著者の注意（p.381）：標本が小さく、まれな軌跡（下がる型など）を見逃しうる。16 歳から 24 歳の間に測っていない。
  - Figure 1（p.379）の横軸は「Age 16」と書くが、本文の測定は 17 歳（p.375）。

### J. Loevinger・L. D. Cohn・L. P. Bonneville・C. D. Redmore・D. D. Streich・M. Sargent（1985）Ego Development in College
- 書誌：Journal of Personality and Social Psychology 48(4), 947–962. [doi:10.1037/0022-3514.48.4.947](https://doi.org/10.1037/0022-3514.48.4.947)（Crossref で確認）
- 査読：はい
- 読んだ写し：[ResearchGate 19171617](https://www.researchgate.net/profile/Lawrence-Cohn/publication/19171617_Ego_Development_in_College/links/5ebdcbffa6fdcc90d675544e/Ego-Development-in-College.pdf)（共著者 Lawrence Cohn が上げた写し。pjdhiro が手で保存）。中身は出版社（APA）の誌面で、頁は誌面の頁。
- 照合の状態：本文照合済（著者が上げた誌面の写し）
- 要点（頁つき）：
  - 標本（pp.950–951）：教育課程を改めた工科の大学（Tech）の 1974〜1979 年卒と、中西部の大都市の、主にリベラルアーツの私立大学（MU）の 1977〜1979 年卒。入学時の無作為標本（MU は層別）を、1 年の初め・2 年の終わり・4 年の終わりに測った。Tech の女子は全員に頼んだ。
  - 物差し（Table 4・5 の注）：4＝同調、6＝良心。表 4〜6 は平均と検定だけで、段階ごとの人数の分布は載せない。
  - Table 4（p.954。Tech。1 年→2 年→4 年）：男 1976 年卒 56 人 5.3→5.8→5.7、1977 年卒 36 人 5.3→5.6→5.7、1978 年卒 67 人 5.3→5.4→5.5、1979 年卒 47 人 5.6→5.3→5.5。女 1975・76 年卒 19 人 5.0→6.0→5.9、1977 年卒 8 人 5.8→6.1→6.0、1978 年卒 23 人 5.5→5.6→5.8、1979 年卒 35 人 5.5→5.2→5.3。1974・1975 年卒（男）は入学時の測り方が悪く、入学時の値が低く出た恐れがある（p.954・p.956）。
  - Table 5（p.955。MU）：男 1978 年卒 76 人 5.9→5.9→6.0、1979 年卒 63 人 5.7→5.8→5.9。女 1978 年卒 62 人 6.1→6.1→5.9、1979 年卒 34 人 6.4→6.2→6.1。一つずつの差はどれも有意でない。
  - Table 6（p.955。1 年から 4 年への変化をまとめた検定）：Tech の男は有意に上がり（p＝.009）、MU の女は有意に下がった（p＝.007）。Tech の女・MU の男は有意でない。
  - 学校での違い（pp.958–959）：MU の女は入学時に良心を少し上回り、4 年の終わりには男と区別がつかない。上がり方は Tech のほうが大きいが、入学時も卒業時も MU のほうが高い。1970 年代を通じた入学年の違い（コホートの効果）ははっきりしない。
  - 前の研究の紹介（p.948）：Holt（1980）の 16〜26 歳の確率標本では、大学に行かない人も、大学に行った人も、最頻は自己意識（conscientious-conformist）。

### 3-2. 管理職・経営者・起業家・専門職

### D. Rooke・W. R. Torbert（1998）Organizational Transformation as a Function of CEOs' Developmental Stage
- 書誌：Organization Development Journal 16(1), 11–28, 1998（写しの表紙の表記。Crossref に DOI なし）
- 査読：誌は査読つきとされる実務寄りの誌。この号の査読の手順は確かめていない。
- 読んだ写し：[Boston College の eScholarship@BC](http://hdl.handle.net/2345/4410)（大学の機関リポジトリ）
- 照合の状態：本文照合済
- 要点（頁つき。誌の頁の印字が無いので PDF の枚数）：
  - 標本：著者らが相談役・アクションリサーチャーとして関わった 10 組織（営利 5・非営利 5、従業員 5〜1,019 人）の CEO 10 人。段階は WUSCF。年齢は書かれていない。
  - 表 4（PDF 8 枚目）の CEO 欄（原表の呼称）：Strategist 4・Magician 1・Technician 1・Achiever 3・Diplomat 1。Strategist 以後 5、それより前 5。
  - 相談役 4 人：All four of the consultants measured at the Strategist stage or later（PDF 9 枚目）。
  - 背景の一文（PDF 6 枚目）：Torbert（1991）で測った 500 人を超える管理職のうち、Strategist は 10%。
  - 著者の注意：研究は後から振り返って始めた。CEO と相談役の世界観が合うときに変わる、という対立仮説を自分で挙げている。

### N. Gilbride・C. James・S. Carr（2021）School Principals at Different Stages of Adult Ego Development
- 書誌：Educational Management Administration & Leadership 49(2), 234–250. [doi:10.1177/1741143220903724](https://doi.org/10.1177/1741143220903724)（Crossref で確認）
- 査読：はい（SAGE の査読誌。リポジトリの記録も refereed）
- 読んだ写し：[グロスターシャー大学の機関リポジトリ](https://eprints.glos.ac.uk/7953/)の受理稿
- 照合の状態：本文照合済（受理稿）
- 要点（頁は受理稿の頁）：
  - 標本（p.6）：イングランドの小学校・中等学校の校長 20 人。年齢帯 30〜40／40〜50／50〜60。WUSCT を 2 人で採点。The sample was developed opportunistically。研究者の人脈と SNS で集め、終わり近くで、後の段階の人がいそうな経験の長い校長を意図して探した。
  - 表 2（p.6）の個票を数えると：Self-Aware 5・Conscientious 8・Individualist 7。
  - 著者の注意（p.17）：標本が小さく、そのため三つの段階しか出なかったかもしれない。

### S. E. Strang・K. W. Kuhnert（2009）Personality and Leadership Developmental Levels as Predictors of Leader Performance
- 書誌：The Leadership Quarterly 20(3), 421–433. [doi:10.1016/j.leaqua.2009.03.009](https://doi.org/10.1016/j.leaqua.2009.03.009)（Crossref で確認）
- 査読：はい
- 読んだ写し：leaderslyceum.com の PDF の Wayback の写し（2025-01-13。元は著者の Karl Kuhnert が名を連ねる研修会社のサイト。中身は出版社の組版）
- 照合の状態：本文照合済（著者の一人が名を連ねる会社のサイトの写し）
- 要点（頁つき）：
  - 標本（p.424）：アトランタの相談会社が行う幹部研修の参加者 67 人。費用は雇い主、参加は任意。男 70%、平均 46.13 歳。manager 7・director 14・vice president 25・president 1・officer 4・記録なし 16。
  - 測定：Lahey ほか（1988）の主客面接の手法で約 1 時間。人を率いる経験を話してもらう。
  - 表 5（p.428）：LDL 2＝2・LDL 3＝28・LDL 4＝32・LDL 5＝5。移行の人は主な段階に入れた（p.425）。
  - 論文の中の食い違い：本文は同じ分析を「Table 4」と呼び、表の番号がずれる。
  - 著者の注意：リーダーシップの研修に入った人は a unique subsection of leaders かもしれない（p.431）。検出力 .74 の小さな標本（p.427）。

### K. Merron・D. Fisher・W. R. Torbert（1987）Meaning Making and Management Action
- 書誌：Group & Organization Studies 12(3), 274–286. [doi:10.1177/105960118701200304](https://doi.org/10.1177/105960118701200304)（Crossref で確認）
- 査読：はい（SAGE の誌）
- 読んだ写し：[Boston College の eScholarship@BC](http://hdl.handle.net/2345/4248)（大学の機関リポジトリ。表 1 は頁の画像で読んだ）
- 照合の状態：本文照合済
- 要点（頁つき）：
  - 標本（p.277）：49 人。MBA 修了者 21・夜間 MBA の学生 23・ほかの大学院の夜間学生 5。全員が企業・政府・教育機関でフルタイムの管理職か専門職。平均 31 歳（表 1 では 31.4）、男 29・女 20。段階は Loevinger の SCT。
  - 表 1（p.278）の人数：Analytic 13・Goal-oriented 19・Relativistic 11・Self-defining 6。
  - 対応（p.276）：Analytic＝conformist/conscientious（E5）、Goal-oriented＝conscientious（E6）、Relativistic＝conscientious/autonomous（E7）、Self-defining＝autonomous（E8）。
  - 論文の中の数の食い違い：表 1 の百分率（26・40・20・14%）は、人数からの計算（26.5・38.8・22.4・12.2%）と合わない。ここでは原表のまま書く。
  - 著者の注意（p.278）：The sample was skewed toward the later developmental positions。フィードバックと引き換えの研究なので、後の段階の人が集まりやすかったかもしれない。p.276：他の研究では管理職の 80% 以上が analytic と goal-oriented。

### B. C. Brown（2012）Leading Complex Change with Post-Conventional Consciousness
- 書誌：Journal of Organizational Change Management 25(4), 560–575. [doi:10.1108/09534811211239227](https://doi.org/10.1108/09534811211239227)（Crossref で確認）
- 査読：はい（Emerald の査読誌）
- 読んだ写し：著者 Barrett Brown 本人のサイトに置かれた出版社版の PDF（表紙に Emerald Author Access）
- 照合の状態：本文照合済（著者本人のサイト・出版社版）
- 要点（頁つき）：
  - 標本（pp.565–566）：推薦で集めた、大きな持続可能性の取り組みを設計・実施した中堅・上級の人 32 人。WUSCT の変形版で測り、後の三つの段階の 13 人を本研究の標本にした：Strategist 6・Alchemist 5・Ironist 2。平均 43.6 歳。
  - 32 人のうち残る 19 人の段階は書かれていない。分布の材料にはならない。
  - 表 I：Rooke & Torbert 2005 ほかの数を「US adults, n=4,510」として組み合わせて載せる（§6）。

### D. Rooke（2018）Transformational Leadership Capabilities for Medical Leaders
- 書誌：BMJ Leader 2(1), 3–6. [doi:10.1136/leader-2017-000041](https://doi.org/10.1136/leader-2017-000041)（Crossref で確認）
- 査読：Provenance and peer review: Commissioned; internally peer reviewed（p.6）。依頼された記事で、外の査読はない。
- 読んだ写し：出版社の PDF の Wayback の写し（2023-09-21。元は出版社の版）
- 照合の状態：本文照合済（Wayback の記録。元は出版社の PDF）
- 要点（頁つき）：
  - 標本：Harthill（著者の会社）が 2005〜2015 年に測った、国際的に組織で働く 5,000 人のリーダー。集め方・国・職位・年齢は書かれていない。
  - 表 1（p.5）：Diplomat 1・Expert 13・Achiever 55・Individualist 26・Strategist 5・Alchemist 0.2（%。Opportunist の行は無く、計 100.2）。
  - 分布を読むときの注意は書かれていない。検査の提供元の顧客の数で、母集団からの抽出ではない（この記録の読み）。

### G. Trimberger・M. J. Bugenhagen（2015）A New Look at an Old Issue: A Constructive-Development Approach to Professional Boundaries
- 書誌：Journal of Social Work Values and Ethics 12(1), 13–28, 2015（PDF の表記。Crossref に DOI なし）
- 査読：誌のサイトに編集委員会と論文の審査の手引きの頁はあるが、査読の明示は取れなかった。
- 読んだ写し：[誌のサイトの PDF](https://www.jswve.org/wp-content/uploads/2015/01/10-012-104-JSWVE-2015.pdf)
- 照合の状態：本文照合済（誌のサイトの写し）
- 要点（頁つき）：
  - 標本（p.18）：米国ウィスコンシン州のソーシャルワーカー 10 人、28〜55 歳、全員が直接の実務 5 年以上。学士の実務家 5 人（卒業生名簿から。somewhat of a convenience sample）と、州の倫理の研修の講師 5 人（雪だるま式）。
  - 段階（SOI、pp.20–21）：主に第 3 が 5 人。講師 5 人はより複雑な見方へ移っていて、1 人は第 5 の兆し、残る 4 人は部分的か全面的に第 4。本文は「第 3 の 5 人＝実務家」と明記しないが、講師以外の 5 人と読める。
  - 著者の注意（pp.21–22）：自分から応募した人は、その主題に強い思いを持つことが多い。一般化は不適切。

### K. Schneider・J. Möhring・U. Proskunina（2019）Ego Development and Innovation Orientation of Women Entrepreneurs in Germany and Ireland
- 書誌：Journal of Entrepreneurship Education 22(2), 2019（出版社の頁の表記。Crossref に DOI なし。頁は「1–312」と出て、号全体の頁らしい）
- 査読：形の上では Research article。ただし出版社 Allied Business Academies は、捕食的と言われる出版社（旧 Beall のリストの Allied Academies と同じ系列とされる）。**捕食的と言われる出版社の誌なので、論拠にしない。**
- 読んだ写し：[出版社のサイトの全文 HTML](https://www.abacademies.org/articles/ego-development-and-innovation-orientation-of-women-entrepreneurs-in-germany-and-ireland-8127.html)
- 照合の状態：本文照合済（出版社のサイトの全文）。査読の質は保証されない。
- 要点（節「Results」。HTML のため頁は無い）：
  - 標本：ドイツとアイルランドの、従業員を 1 人以上雇う女性起業家 306 人（ドイツ 200・アイルランド 106）、23〜70 歳（平均 44）。WUSCT 18 項目で有効 297 人。集め方は convenience sampling（団体・SNS・メール・掲示板）。
  - 表 4（ドイツ／アイルランド）：E3 10／2、E4 34／7、E5 75（38.5%）／27、E6 51／42（41.2%）、E7 20／16、E8 5／8。計 195／102。
  - 表 3（全体、有効百分率）：E3 4.0・E4 13.8・E5 34.3・E6 31.3・E7 12.1・E8 4.4。
  - 論文の中の数の食い違い：ドイツの E5 は、表 4 で 38.5%（38.50）、本文で 38.7% と書かれ、論文の中で合わない。表 3 は有効 297＋欠け 10＝307 で、総数 306 と合わない。
  - 表 5：Rooke & Torbert 2005 の管理職を n=497 として写す（§6）。
  - 著者の注意：期待度数 5 未満の升があるので、カイ二乗は記述としてだけ読む。

### N. Vincent・L. Ward・L. Denson（2013）Personality Preferences and Their Relationship to Ego Development in Australian Leadership Program Participants
- 書誌：Journal of Adult Development 20(4), 197–211. [doi:10.1007/s10804-013-9171-9](https://doi.org/10.1007/s10804-013-9171-9)（Crossref で確認）
- 査読：はい
- 読んだ写し：誌面の論文の本文は取れなかった。Adelaide 大学の機関リポジトリの論文の記録（hdl 2440/81830）は、書誌と要旨だけでファイルが無い。読んだのは、第一著者 Niki Vincent の博士論文 *Evolving Consciousness in Leaders*（Adelaide 大学, 2014）の[第 3 章（同じ研究の版）](https://digital.library.adelaide.edu.au/server/api/core/bitstreams/9731554f-aa77-42e3-8823-22ef7df3a611/content)（同じリポジトリの [hdl 2440/87864](https://hdl.handle.net/2440/87864)。著者本人の論文を大学が公開）。章の要旨は論文の要旨と同じ文で始まるが、文と頁は誌面と違いうる。頁は博士論文の頁。
- 照合の状態：本文照合済（著者の博士論文の章の版。誌面の版は読めていない）
- 要点（博士論文の頁）：
  - 標本（pp.101–102）：オーストラリアの地域のリーダー育成 11 プログラムから 337 人と、大学の運営する管理職研修 2 プログラムから 37 人、計 374 人。女性 50%、18〜61 歳（平均 40 歳）。大学卒 75%、修士・博士 26%。都市部 61%。
  - 測定（pp.102–103）：WUSCT の半分の版。段階の決め方は Cook-Greuter（1999）の改めた規則。
  - Table 3.2（p.106。プログラムの始めの段階）：E4 7（1.9%）・E5 57（15.2%）・E6 252（67.4%）・E7 52（13.9%）・E8 6（1.6%）。
  - 本文（pp.105–106）：段階は E4 から E8 まで。分布は Cook-Greuter（2004）の管理職の大人と似る、とする。男女の差は無かった。
  - 著者の注意（p.117）：自己意識より前の段階がほとんどいないので、結果をそこへ広げられない。大人一般には一般化できない。

### 3-3. 物差しと標本の読み方

### W. R. Torbert・R. Livne-Tarandach（2009）Reliability and Validity Tests of the Harthill Leadership Development Profile in the Context of Developmental Action Inquiry Theory, Practice and Method
- 書誌：Integral Review 5(2), 133–151, December 2009（PDF の柱の表記。Crossref に DOI なし）
- 査読：不明（誌は査読つきのオンライン誌を名乗るが、この論文が査読を経たかは書かれていない）。著者が自分の検査の妥当性を述べる論文で、Harthill は検査の提供元。
- 読んだ写し：[integral-review.org の PDF](https://www.integral-review.org/issues/vol_5_no_2_torbert_reliability_and_validity_tests_of_the_harthill_leadership_development_profile.pdf)（掲載誌の公開版）
- 照合の状態：本文照合済
- 要点（頁つき）：
  - p.134：Loevinger の 3 と 4 の間に Expert を置き、「most of our samples」で最も多いのがこの段階。後期の段階は the latest (and rarest) action-logics。
  - p.135：2005〜2008 年に採点した 891 件の LDP。Harthill に検査を頼んだ人の回答で、母集団からの抽出ではない。
  - p.137：二重採点は、後慣習の回答を全部含み、後期の段階を意図して厚くしている。
  - p.145：891 件を Achiever 以前 830 件と Individualist 以降 61 件に分けた（後慣習は約 6.8%）。
  - pp.139–140：Merron ほか（1987）の MBA 49 人で、Strategist は他の段階の半分ほど。

### T. O'Fallon・N. Polissar・M. B. Neradilek・T. Murray（2020）The Validation of a New Scoring Method for Assessing Ego Development Based on Three Dimensions of Language
- 書誌：Heliyon 6(3), e03472. [doi:10.1016/j.heliyon.2020.e03472](https://doi.org/10.1016/j.heliyon.2020.e03472)（Crossref で確認）
- 査読：はい
- 読んだ写し：[PMC7090352](https://pmc.ncbi.nlm.nih.gov/articles/PMC7090352/)（出版社の公開版を PMC に置いたもの）
- 照合の状態：本文照合済
- 要点（節つき）：
  - 3.1・3.3：約 750 件から 142 件を選び、73 件は段階と採点者ごとに層をつくって選んだ。
  - 3.2：データは Pacific Integral（著者 O'Fallon の関わる組織）に検査を頼んだ人・組織のもの。19〜69 歳、平均約 40 歳。
  - 3.1 の注：ごく粗い見積りで、Tier 1・2 は成人全体の約 98%、専門職の 92%（Cook-Greuter 2004・Torbert & Livne-Tarandach 2009 を引く）。Pacific Integral の顧客では Tier 3 が約 25%。
  - Tier 3 は CG/L と STAGES の段階が一対一に対応せず、CG/L で 5.0 を超える検査がとても少ない。
  - 5.2（限界）：書く検査は言葉の達者な人に有利かもしれない。
  - この記録の読み：上の段階の出現率は、検査を頼んだ顧客か成人一般かで、約 25% と約 2% ほど違う。

## 4. 要旨照合済・二次資料のみ

### R. R. Holt（1980）Loevinger's Measure of Ego Development: Reliability and National Norms for Male and Female Short Forms
- 書誌：Journal of Personality and Social Psychology 39(5), 909–920. [doi:10.1037/0022-3514.39.5.909](https://doi.org/10.1037/0022-3514.39.5.909)（Crossref で確認）
- 査読：はい
- 読んだ写し：要旨は APA PsycNet（出版社）。表の数は Thomas Binder の博士論文（ベルリン自由大学）の Tab. 10 の再録で、Wayback の写し（2024-06-30）から読んだ。Holt の本文は有料で読んでいない。
- 照合の状態：要旨照合済。表の数は二次資料のみ（Binder の博士論文の再録）
- 要点：
  - 要旨：12 項目の短縮版を、大学と非大学の米国人 966 人の確率標本に実施。最頻は Self-Aware。
  - 再録の Tab. 10（Binder p.97。出典は Holt の p.916）：I-3/4 は大学群 男 41%・女 39%、非大学群 男 34%・女 41%。非大学群では I-3 も 26%。
  - 年齢の幅は、要旨が 16〜26 歳、Binder の本文が 16〜25 歳と書き、食い違う。Loevinger ほか（1985, p.948）も 16〜26 歳と書き、大学に行かない人も行った人も最頻は自己意識（conscientious-conformist）と紹介する。

### A. Al-Owidha・K. E. Green・J. Kroger（2009）On the Question of an Identity Status Category Order: Rasch Model Step and Scale Statistics Used to Identify Category Order
- 書誌：International Journal of Behavioral Development 33(1), 88–96. [doi:10.1177/0165025408100110](https://doi.org/10.1177/0165025408100110)（Crossref で確認）
- 査読：はい
- 読んだ写し：SAGE の頁の要旨だけ（出版社）。無料の本文は見つからない。
- 照合の状態：要旨照合済。表 1 の数は未照合（有料）
- 要点：
  - 要旨：Marcia の同一性地位の並びを、Loevinger の自我発達と Kegan の段階に照らし、Rasch モデルで調べた。
  - 標本（ニュージーランド・132 人・18〜25 歳）と表 1 の数は照らせていない。有料なので参考にしない（`sources.md` §5 の決まり 6）。

## 5. 未照合・見つからない

- 日本の新卒の入社者を、入社のときに WUSCT・LDP・SOI のどれかで測り、段階ごとの人数を載せた査読論文：見つからなかった（ChatGPT の回答も「確認できなかった」と書く）。
- 日本の一般社員・課長・部長・役員を、同じ物差しで比べた分布の表：見つからなかった。
- コンサルタントを、独立した職業の母集団から抽出した分布：見つからなかった。
- Rooke & Torbert（2005, HBR）：論文でないので出典にしない（§6）。

## 6. Rooke & Torbert（2005, HBR）の管理職の数の扱い

- HBR の記事は論文でないので、この記録の出典にしない。その数は、照らした論文の中では二次の形でしか出てこない。
- Rooke & Torbert（1998）は、2005 年の分布の表を載せない。載せるのは、Torbert（1991）で測った 500 人を超える管理職のうち Strategist は 10%、の一文だけ（PDF 6 枚目）。
- Schneider ほか（2019）の表 5 は、Rooke & Torbert（2005）の管理職を n=497 として、E3〜E9 で 5・12・38・30・10・4・1% と写す。
- Brown（2012）の表 I は、同じ 5・12・38・30・10・>4・1% を「US adults, n=4,510」として、Cook-Greuter 2004・Rooke & Torbert 2005 ほかから組み合わせて載せる。
- 二つの論文が、同じ数を「管理職 497 人」と「米国の大人 4,510 人」という違う母集団として書いている。
- この記録の読み：Cook-Greuter（2013）の Table 3（§1）では、4,510 人の列と、米国の管理職・監督者 497 人の列（専門家 47.8%・達成者 34.8%）は別の数で載っている。上の 5・12・38・30・10・4・1% は、どちらの列とも一字ずつは合わない。どの母集団の数かは、原典の側で確かめられていない。
- Rooke（2018）の 5,000 人（Harthill の 2005〜2015 年）は、別の後の標本で、Expert 13%・Achiever 55% と、2005 年の数（Expert 38・Achiever 30）とは大きく違う。二つをつなぐ記述は無い。

## 7. ChatGPT の回答と食い違った所

回答は `.cache/chatgpt-review/box/flow243-stage-dist/01-reply.md`（本体の checkout の手元。git に入らない）。本文を読めた論文では、段階ごとの人数・割合はほとんど原表と一字ずつ合った。食い違ったのは次の所。

- Rooke & Torbert（1998）：段階の呼称が違う。原表は Technician・Achiever で、回答の「Expert 1、Executive 3」は原表に無い。人数（1・1・3・4・1）は合う。回答の「著者版 PDF」は、上げた人の分からない置き場で、確かめられない。大学のリポジトリで読める。
- Schneider ほか（2019）：回答は「掲載誌本文・確信度 高」とするが、出版社が捕食的と言われることに触れていない。頁「1–25」は確かめられない。本文の 38.7% と表の 38.5% の食い違いにも触れていない。
- Strang & Kuhnert（2009）：回答の「職務向けに調整した主客面接」は言い過ぎ。論文が書くのは、Lahey ほかの手法で、人を率いる話にカードを寄せたこと。回答が挙げた置き場は今は無く、Wayback の写しだけ。
- Vincent ほか（2013）：回答の表 2 の数（E4＝7・E5＝57・E6＝252（67.4%）・E7＝52・E8＝6）は、著者の博士論文の Table 3.2（p.106）と合う。誌面の表の番号（表 2）と頁は、誌面が読めず確かめていない。回答の「著者版」（academia.edu）は確認画面で止まり、上げた人を確かめられない。
- Rooke（2018）：回答は Achiever 55%・Individualist 26% だけを書き、Expert 13・Strategist 5 などが抜けている。
- Trimberger & Bugenhagen（2015）：回答の「現場実務家 5 人は全員主に第 3」は、本文が明記せず、講師以外の 5 人と読める、まで。
- Merron ほか（1987）：人数は合う。回答は表の百分率に触れないが、表の百分率は人数からの計算と合わない（§3-2）。
- Holt（1980）：回答は年齢を 16〜26 歳とするが、Binder の再録は 16〜25 歳と書く。Loevinger ほか（1985, p.948）は 16〜26 歳と書く。Holt の本文は読めていない。
- Westenberg & Gjerde（1999）：回答は「同一 97 人」とだけ書くが、除いた 1 人（14 歳で E7 の男）がいる。
- 竹井ほか（1999）：回答は男 32 人・女 85 人の上に 57.1%・76.0% を書くが、割合は高校卒だけのもので、表でなく本文の文の数。
- Lilgendahl ほか（2013）：数は合う。回答は E8 の 6→10 人、Conformist 以下の 5→0 人に触れていない。
- 大野（2002）：回答の「1997 年稿と同じデータで、独立した追試には数えない」は、§3-1 のとおり同じデータの恐れが高いが、1997 年稿の本文と突き合わせてはいない。回答は Table 7・8 の % の行の写し誤りに触れていない。
- 齋藤ほか（2011）：回答は学年の人数の偏り（1 年 3 人・3 年 4 人）に触れていない。
- Cohn（1991）・Syed & Seiffge-Krenke（2013）・Loevinger ほか（1985）：著者が上げた写しで本文を読み、回答の数（65 研究・9,000 人超・効果量 113、軌跡の人数 48・32・13・5、MU の 1978 年卒の男 76 人 5.9→6.0・女 62 人 6.1→5.9）は原典と合った。回答は、Syed の図 1 の横軸が「Age 16」で本文の 17 歳と合わないことと、Loevinger の表が平均だけで段階の分布を載せないことに触れていない。
- Al-Owidha ほか（2009）：回答の表 1 の数（57・37・13/61 など）は、本文が読めず照らせていない。
- O'Fallon ほか（2020）：回答と食い違いは無い。回答に無いが、上の段階の出現率は、検査を頼んだ顧客（約 25%）と成人一般の粗い見積り（約 2%）で大きく違う。
