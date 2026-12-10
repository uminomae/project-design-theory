# 経営学の分析の枠組み（MBA の枠組み）の原典と、その検証・批判の論文の照合

- 作成：2026-12-05（Claude Opus 5.5）。Issue #243（親 #240）の調べ。
- 何のための記録か：#241 の管理手法のデザインの論が、経営学の分析の枠組み（7S・3C・ジョブ理論ほか）を論拠に使えるかを見るため。枠組みごとに、原典（または早い掲載例）と、それを検証・批判した論文を一次ソースで照らした。
- 読み方：
  - 「要点」の各行は、原典の記述と頁。英語は短い抜き出し。頁は、断りがなければ誌面の頁。写しが独自の頁を振るものは「PDF p.」と書いた。
  - 「この記録の読み」と書いた所は、Claude が原典の記述を並べて推測したもの。原典の主張ではない。
  - 見出しの末尾の〔7S・原典〕などは、ChatGPT の回答の表の行（枠組みと、a 原典・初期／b 検証・批判の別）。回答と突き合わせるために残した。〔添え〕は、回答の表の中のリンクで添えられていた論文。
  - 見出しの題は、照らした結果に題を書き留めたものだけに付けた。ほかは、枠組みと役（原典・検証など）を書いた。
- 材料と照合の状態：
  - 候補は ChatGPT の回答（本体の checkout の `.cache/chatgpt-review/box/flow243-mba/01-reply.md`。git に入らない）の全行と、表の中のリンクで添えられていた論文。合わせて 67 本（Oestreicher は 2011 年の誌の版と 2009 年の会議稿を別に数えた）。照合日 2026-12-05。食い違いは最後の節。
  - 書誌：DOI のある 61 本は Crossref ですべて実在し、誌名・巻・号・頁は回答の表と合った。違いは四つだけ（Pervan ほかの年、Kim & Mauborgne の Crossref の著者、Porter 1985 の DOI の中身、Puyt ほかの年と巻号。各本の行に書いた）。DOI の無い行は、各本の行に確かめ方を書いた。
  - 手元の PDF の置き場：`.cache/raw/flow-patterns/`（本体の checkout。git に入らない。名前が `M_` で始まるもの）。
  - 照合の状態の語は `docs/rules/sources.md` §3。公開ページからは指さない（stance 2-7）。

| 節 | 照合の状態 | 本数 |
|---|---|---:|
| §1 | 本文照合済 | 21（うち 3 本は画像だけの PDF で頭の頁だけ。1 本は 2009 年の会議稿） |
| §2 | 要旨照合済・二次資料のみ | 24（二次資料のみは 0） |
| §3 | 未照合（上げた人の分からない写しで読んだ） | 5 |
| §3 | 未照合（有料） | 7 |
| §3 | 未照合（確認画面） | 2 |
| §3 | 未照合（書誌だけ） | 8 |
| §4 | 見つからない | 0 |

## 0. 要点

- 重点の三つで、「7S を揃えると客観的な業績が上がるか」「3C で業績が良くなるか」「ジョブで分けると従来の細分化より予測が良いか」を直接見た論文は、照らした中に無かった。
  - 7S：原典（Waterman ほか 1980）の確かめ方は、教育・ワークショップ・実地の問題解決で試して "it seems to work" と書くだけ（p.17）。七つが揃うことは同僚の言葉として引くが、測っていない（p.26）。検証の候補 Alasmari 2026 は、自己評価の尺度と自己評価の業績の関連を見たもの（要旨）。
  - 3C：大前の EMJ 版（1982）は有料で読めない。Boxer & Wensley 1986 の大前への言及は一文の付記で、検証ではない（PDF p.10）。Siroosnezhad & Bohlooli 2014 は自己評価の業績との回帰で、誌の質に疑いがあり、論拠にしない。
  - ジョブ理論：本文を読めた三本は、手順の提案（Lucassen ほか 2018）、機会スコアを一文で退けた手順の試し（Thelen ほか 2024, p.79）、話題をあとから JTBD の次元に写した関連の分析（Deshpande & Prentice 2026）で、ジョブ理論の予測そのものを確かめてはいない。
- ほかの枠組みの検証では、支持が弱い・条件つきという結果が目立つ（この記録の読み）。BCG マトリクスを使った人の 87 %が利益の低い案を選んだ（Armstrong & Brodie 1994, 要旨〔本文〕）。取引費用は不確実性と業績の支持が低い（David & Han 2004, p.39〔本文〕）。下からの攻めの技術が企業を破壊するのはまれ（Sood & Tellis 2011, p.339〔本文〕）。顕著性と財務の業績の関係は "no support"（Agle ほか 1999, p.507〔頭の頁だけ〕）。正に結び付いたのは、エフェクチュエーションの三つの原則（Read ほか 2009, p.573〔本文〕）と、知覚で測った五つの力（Pervan ほか 2018〔本文〕）。
- この記録の読み：#241 の論で使えそうなのは、枠組みが「何を見るか」の定義（原典の記述）までで、「使うと業績が良くなる」の裏付けには、照らした中のどれも足りない。
- 数を読むときの注意：本文照合済 21 のうち、van Waterschoot & Van den Bulte・Mitchell ほか・Agle ほかの三本は画像だけの PDF で、読めたのは頭の頁（要旨の部分）だけ。要点はその範囲に限った。Oestreicher は 2009 年の会議稿を読んだもので、2011 年の誌の版は書誌も見つからない。
- 数を読むときの注意：授業の頁・学生の論文の付録の写しで読んだ五本（Hill & Westbrook・Newbert・Stabell & Fjeldstad・Leonard-Barton・Tushman & O'Reilly）は「未照合（上げた人の分からない写しで読んだ）」。Newbert の 53 %、Hill & Westbrook の 50 社などの数は、その写しの上の数。
- 数を読むときの注意：Alasmari 2026 の CFI .85・TLI .83 は要旨に無く、確かめられなかった。要旨で確かめたのは β=0.25, R²=0.06 まで。

## 1. 本文照合済

### Waterman, Peters & Phillips（1980）Structure Is Not Organization〔7S・a 原典〕
- 書誌：*Business Horizons* 23(3), 14–26. [doi:10.1016/0007-6813(80)90027-0](https://doi.org/10.1016/0007-6813(80)90027-0)（Crossref で確認）
- 査読：誌は Indiana 大学の経営誌。実務者向けの論考で、査読の記録は確かめていない
- 読んだ写し：[https://tompeters.com/docs/Structure_Is_Not_Organization.pdf](https://tompeters.com/docs/Structure_Is_Not_Organization.pdf)（共著者 Peters 本人のサイト。誌面の写し）
- 照合の状態：本文照合済
- 要点（頁つき）：
  - p.17：組織の変化は、構造・戦略・システム・スタイル・スキル・スタッフと "superordinate goals"（上位の目標）の関係で決まるとする。頭韻は覚えやすくするためと明記する。
  - p.17：確かめ方は、教育・ワークショップ・実地の問題解決で試し、"it seems to work" と書くだけ。
  - p.18：要素は互いにつながり、一つだけを進めるのは難しい、と主張する。
  - p.26：七つの針が同じ向きなら組織化された会社だ、という同僚の言葉を引く。整合の主張だが、測ってはいない。

### Boxer & Wensley（1986）The Need for Middle-out Development of Marketing Strategy〔3C・b① 批判〕
- 書誌：*Journal of Management Studies* 23(2), 189–204. [doi:10.1111/j.1467-6486.1986.tb00419.x](https://doi.org/10.1111/j.1467-6486.1986.tb00419.x)（Crossref で確認）
- 査読：はい
- 読んだ写し：[https://www.asymmetricleadership.com/wp-content/uploads/pdfs/m_out.pdf](https://www.asymmetricleadership.com/wp-content/uploads/pdfs/m_out.pdf)（著者 Boxer の会社のサイト。組み直した著者版で、誌面の頁番号は無い）
- 照合の状態：本文照合済（著者版。頁は PDF の頁）
- 要点（頁つき）：
  - PDF p.1（要旨）：中間の管理者には、4P でなく、顧客・競争相手・チャネル（3Cs）の相互作用を扱う枠組みが要る、と論じる。
  - PDF p.10：3Cs は Law（1983）の Customers, Channels and Competitors に拠る。大前の戦略の三角形に触れ、"the concept of channel remains undeveloped in his book" と一文で記す。
  - PDF p.8・p.11：論の中心は、4P の枠組みが流通チャネルを独立した担い手として扱えないことへの批判。
  - データによる検証は無い。概念の論文。

### Siroosnezhad Charandabi & Bohlooli（2014）Investigation and Prioritizing the Key Factors of Success in SMEs〔3C・b② 実証〕
- 書誌：*Research Journal of Recent Sciences* 3(2), 31–34（2014 年 2 月、ISSN 2277-2502）。PDF の頭の頁で確かめた。Crossref には無く、DOI も無い
- 査読：誌は査読ありと名乗る（ISCA）。ただし誌の質に疑いがある。**論拠にしない**
- 読んだ写し：[https://www.isca.me/rjrs/archive/v3/i2/5.ISCA-RJRS-2013-255.pdf](https://www.isca.me/rjrs/archive/v3/i2/5.ISCA-RJRS-2013-255.pdf)（出版社）
- 照合の状態：本文照合済
- 要点（頁つき）：
  - p.31（要旨）：Tabriz の菓子企業。母集団 104 社のうち、82 の質問紙を分析した。二つの質問紙・54 問・5 件法で、業績も質問紙で測った。
  - p.32：大前の 3C（顧客・自社・競争）を、成功の鍵の要因として据える。
  - p.33–34：重回帰と Friedman 検定。β は顧客への焦点 0.37・自社の資源 0.32・競争相手 0.30 で、順位も同じ。
  - p.33：回帰係数 0.76 が分散の 76 %を説明する、と書く。R と R² を取り違えている。要旨では顧客への焦点の影響係数を 3.37 と書き、表の 0.37 と食い違う。

### Oestreicher（2009 の会議稿）Segmentation & the Jobs-to-be-done Theory〔ジョブ理論・a② 概念化〕
- 書誌：Sixteenth Annual South Dakota International Business Conference の会議稿（2009）。回答の表の JMDC 5(2), 103–121（2011）は §3 に別に数えた
- 査読：会議稿の査読は不明
- 読んだ写し：[https://eprints.worc.ac.uk/701/1/Segmentation%26JTBD_Theory_CEIB.pdf](https://eprints.worc.ac.uk/701/1/Segmentation%26JTBD_Theory_CEIB.pdf)（Worcester 大学のリポジトリ）
- 照合の状態：本文照合済（2009 の会議稿）
- 要点（頁つき）：
  - p.2（要旨）：測りやすい属性での市場の細分化への批判を、ジョブ理論から述べる。
  - STP と対比した概念の提案で、データは無い。

### Lucassen ほか（2018）Jobs-to-be-Done Oriented Requirements Engineering: A Method for Defining Job Stories〔ジョブ理論・b① 方法批判〕
- 書誌：REFSQ 2018, LNCS 10753, 227–243. [doi:10.1007/978-3-319-77243-1_14](https://doi.org/10.1007/978-3-319-77243-1_14)（Crossref で確認）
- 査読：はい（査読つきの会議）
- 読んだ写し：[https://research-portal.uu.nl/ws/files/55518395/Lucassen2018_Chapter_Jobs_to_be_DoneOrientedRequire.pdf](https://research-portal.uu.nl/ws/files/55518395/Lucassen2018_Chapter_Jobs_to_be_DoneOrientedRequire.pdf)（Utrecht 大学のリポジトリ。Springer の誌面の版）
- 照合の状態：本文照合済
- 要点（頁つき）：
  - p.227（要旨）：ジョブストーリーには学問の土台が無く、使える手順も無い。手順をまとめ、一社の事例に当てた。
  - p.239：評価は、プロダクトマネージャー一人と、マーケター三人・開発者二人との話し合い。欠点は、顧客の参加が多いことと、時間がかかりすぎること。開発者には抽象的すぎた。
  - p.240：113 のジョブストーリーのうち、問題の状況を書いたのは 31.9 %（36）だけ。
  - p.240："JTBD is not a unique and clear framework"。ジョブ・ストーリー・望む成果を面接からどう導くかの手引きが無く、確かめる方法も無い。

### Thelen ほか（2024）Exploring Outcome-driven Innovation for the Responsible Design of Electric Two-wheelers〔ジョブ理論・b② 方法批判〕
- 書誌：*Journal of Innovation Management* 12(2), 74–90. [doi:10.24840/2183-0606_012.002_0004](https://doi.org/10.24840/2183-0606_012.002_0004)（Crossref で確認）
- 査読：はい（OA の査読誌、CC BY）
- 読んだ写し：[https://ijooes.fe.up.pt/index.php/jim/article/download/2183-0606_012.002_0004/879](https://ijooes.fe.up.pt/index.php/jim/article/download/2183-0606_012.002_0004/879)（出版社）
- 照合の状態：本文照合済
- 要点（頁つき）：
  - p.77–78：オンラインの調べで二つのジョブを測った。通勤・通学は N=206、電池の扱いは N=121。便宜の標本。
  - p.79：Ulwick の機会スコア（重要度 + max(重要度 − 満足度, 0)）は、尺度がまとまらず計算が恣意的だとして使わない。Katz（2008）の市場機会の地図に倣い、重要度と満足度の平均で四つの象限に分けた。二つのやり方を比べてはいない。
  - p.83：限界は、ジョブを二つに絞ったこと。

### Deshpande & Prentice（2026）Jobs-to-be-done meets mobile banking: what makes customers recommend〔ジョブ理論・b③ 実証〕
- 書誌：*Cogent Business & Management* 13(1), 2616110. [doi:10.1080/23311975.2026.2616110](https://doi.org/10.1080/23311975.2026.2616110)（Crossref で確認）
- 査読：はい（OA の査読誌）
- 読んだ写し：[https://www.tandfonline.com/doi/full/10.1080/23311975.2026.2616110](https://www.tandfonline.com/doi/full/10.1080/23311975.2026.2616110)（出版社の全文の HTML。頁番号が無いので節で書く）
- 照合の状態：本文照合済
- 要点（節つき）：
  - §3：インドの二つの銀行（HDFC・ICICI）のアプリのレビュー 297,116 件（158,178 件と 138,938 件）。LDA の話題を手で JTBD の次元に写し、専門家二人で一致を見た。
  - §3：推薦の意図の代わりに星の数（1〜5）を使い、順序ロジットとプロビットで分析した。
  - §5：信頼性・ユーザー中心の設計・速さ・安全・評判は、二つの銀行とも支持された。支える仕組み（H3）は ICICI だけで有意、HDFC では有意でなかった。
  - §6.3：限界は、二つの銀行、英語だけ、合併の時期と重なったこと。
  - JTBD は、話題を解釈して仮説を組む枠に使われている。JTBD をほかの理論と比べて確かめてはいない。

### Andersen（2026）〔PEST・PESTEL・b 総説・批判〕
- 書誌：*Futures* 184, 103914. [doi:10.1016/j.futures.2026.103914](https://doi.org/10.1016/j.futures.2026.103914)（Crossref で確認）
- 査読：はい
- 読んだ写し：DTU（デンマーク工科大学）のリポジトリにある掲載版
- 照合の状態：本文照合済
- 要点（頁つき）：
  - PDF p.4：Mintzberg ほかに拠る四つの批判を整理する。外部の決定論に偏ること、内部の能力を見落とすこと、予測の力が無いこと、情報が多すぎて単純にしすぎること。最後の批判が、点検表になって優先順位が付けられない、という論点。

### Pervan, Ćurak & Pavić Kramarić（2018）〔ファイブフォース・b 実証〕
- 書誌：*International Journal of Financial Studies* 6(1), 4. [doi:10.3390/ijfs6010004](https://doi.org/10.3390/ijfs6010004)（Crossref で確認。Crossref の年は 2017〔2017-12-27 にオンライン〕、巻は 6〔2018〕）
- 査読：はい
- 読んだ写し：EconStor（ZBW の機関リポジトリ）にある出版社の版
- 照合の状態：本文照合済
- 要点：
  - 要旨：クロアチアの小さな製造業 118 社を、構造方程式モデルで調べた。業界の特性（五つの力）とダイナミック・ケイパビリティは、どちらも業績に有意に効き、ケイパビリティのほうが大きかった。
  - 五つの力は、経営者の知覚の 5 件法で測った潜在変数。最も効いたのは、業界の中の競争と、買い手の交渉力。

### Wernerfelt（1984）〔資源ベース論・a① 原典〕
- 書誌：*Strategic Management Journal* 5(2), 171–180. [doi:10.1002/smj.4250050207](https://doi.org/10.1002/smj.4250050207)（Crossref で確認）
- 査読：はい
- 読んだ写し：MIT にある著者本人の頁（JSTOR の写し）
- 照合の状態：本文照合済
- 要点（頁つき）：
  - 資源の側から企業を見る。p.173 から、資源の位置の障壁（"resource position barrier"）を論じる。

### Armstrong & Brodie（1994）〔BCG マトリクス・b 検証〕
- 書誌：*International Journal of Research in Marketing* 11(1), 73–84. [doi:10.1016/0167-8116(94)90035-3](https://doi.org/10.1016/0167-8116(94)90035-3)（Crossref で確認）
- 査読：はい
- 読んだ写し：Wharton にある著者の postprint
- 照合の状態：本文照合済（著者稿）
- 要点：
  - 要旨：6 か国、27 回、1,015 人の実験。BCG マトリクスを示された人の 64 %、使って分析した人の 87 %が、明らかに利益の低い案を選んだ。
  - 序：先行の Capon ほか（1987）では、BCG を使う会社のほうが資本の利益率が低かった。

### Pleshko & Heiens（2008）〔アンゾフの成長マトリクス・b 検証〕
- 書誌：*Journal of Targeting, Measurement and Analysis for Marketing* 16(2), 108–114. [doi:10.1057/jt.2008.2](https://doi.org/10.1057/jt.2008.2)（Crossref で確認）
- 査読：はい
- 読んだ写し：Springer の PDF（出版社。無料で読める）
- 照合の状態：本文照合済
- 要点（頁つき）：
  - p.108（要旨）：アンゾフの四つの選択を九つに広げた。金融サービスで、最も保守的な浸透・飽和の型の ROA が、攻める三つの型より有意に高かった。

### van Waterschoot & Van den Bulte（1992）〔4P・b 批判〕
- 書誌：*Journal of Marketing* 56(4), 83–93. [doi:10.1177/002224299205600407](https://doi.org/10.1177/002224299205600407)（Crossref で確認）
- 査読：はい
- 読んだ写し：Wharton の共著者の頁にある JSTOR の写し。**画像だけの PDF で文字の層が無く、読めたのは頭の頁（p.83）だけ**
- 照合の状態：本文照合済（p.83 の頭の頁だけ）
- 要点（p.83 だけ）：
  - 4P の分類は、販売促進を「ほかに当たらないもの」として否定の形で定めている。互いに重ならないことも、全体を尽くすことも満たさない。Hunt の基準で評価し、改めた分類を出す。

### Kim & Mauborgne（2005）〔ブルーオーシャン・a 原典〕
- 書誌：*California Management Review* 47(3), 105–121. [doi:10.1177/000812560504700301](https://doi.org/10.1177/000812560504700301)（Crossref で確認。Crossref の著者は Kim だけ。誌面には二人の名前がある）
- 査読：はい
- 読んだ写し：UC Berkeley の図書館にある号全体の PDF
- 照合の状態：本文照合済
- 要点（頁つき）：
  - p.105–106：赤い海と青い海を定める。
  - PDF p.112 から：戦略キャンバスと四つの行動を示す。

### Sood & Tellis（2011）〔破壊的イノベーション・b 検証〕
- 書誌：*Marketing Science* 30(2), 339–354. [doi:10.1287/mksc.1100.0617](https://doi.org/10.1287/mksc.1100.0617)（Crossref で確認）
- 査読：はい
- 読んだ写し：著者 Tellis 本人のサイトにある JSTOR の写し
- 照合の状態：本文照合済
- 要点（頁つき）：
  - p.339（要旨）：七つの市場の 36 の技術を調べた。下からの攻めの技術は、既存の企業も新しく入る企業と同じくらい出している。古い技術より安くない。企業を破壊することはまれで、破壊は永続しない。

### Read, Song & Smit（2009）〔エフェクチュエーション・b メタ分析〕
- 書誌：*Journal of Business Venturing* 24(6), 573–587. [doi:10.1016/j.jbusvent.2008.02.005](https://doi.org/10.1016/j.jbusvent.2008.02.005)（Crossref で確認）
- 査読：はい
- 読んだ写し：effectuation.org（理論の提唱者たちの研究の集まり。著者の側）にある誌面の版
- 照合の状態：本文照合済
- 要点（頁つき）：
  - p.573（要旨）：JBV の論文のデータを、9,897 のベンチャーについてまとめた。三つの原則が、新しい事業の業績と正に結び付いた。

### Mitchell, Agle & Wood（1997）〔ステークホルダーの顕著性・a 原典〕
- 書誌：*Academy of Management Review* 22(4), 853–886. [doi:10.5465/amr.1997.9711022105](https://doi.org/10.5465/amr.1997.9711022105)（Crossref で確認）
- 査読：はい
- 読んだ写し：著者 Mitchell 本人のサイト。**画像だけの PDF で、読めたのは頭の頁（p.853）だけ**
- 照合の状態：本文照合済（p.853 の頭の頁だけ）
- 要点（p.853 だけ）：
  - 権力・正当性・緊急性の三つの属性から、ステークホルダーの型を立てる。

### Agle, Mitchell & Sonnenfeld（1999）〔ステークホルダーの顕著性・b 実証〕
- 書誌：*Academy of Management Journal* 42(5), 507–525. [doi:10.5465/256973](https://doi.org/10.5465/256973)（Crossref で確認）
- 査読：はい
- 読んだ写し：著者 Mitchell 本人のサイト。**画像だけの PDF で、読めたのは頭の頁（p.507）だけ**
- 照合の状態：本文照合済（p.507 の頭の頁だけ）
- 要点（p.507 だけ）：
  - 米国の大企業の CEO 80 人。属性と顕著性の関係は強く支持された。顕著性と財務の業績の関係は "no support" だった。

### Kaplan & Norton（1996）〔バランスト・スコアカード・a② 定式化〕
- 書誌：*California Management Review* 39(1), 53–79. [doi:10.2307/41165876](https://doi.org/10.2307/41165876)（Crossref で確認）
- 査読：はい
- 読んだ写し：UC Berkeley の図書館にある号全体の PDF
- 照合の状態：本文照合済（誌面 p.53 から）
- 要点：照らした結果に、中身の要点は書き留めていない。

### Coase（1937）〔取引費用・a 原典〕
- 書誌：*Economica* 4(16), 386–405. [doi:10.1111/j.1468-0335.1937.tb00002.x](https://doi.org/10.1111/j.1468-0335.1937.tb00002.x)（Crossref で確認）
- 査読：はい（照らした結果の扱い）
- 読んだ写し：Wiley の Free Access の全文 HTML（出版社）
- 照合の状態：本文照合済
- 要点（節つき）：
  - §II：価格の仕組みを使うことにも費用がある、という論（"costs—of using the price mechanism"）。

### David & Han（2004）〔取引費用・b 系統的レビュー〕
- 書誌：*Strategic Management Journal* 25(1), 39–58. [doi:10.1002/smj.359](https://doi.org/10.1002/smj.359)（Crossref で確認）
- 査読：はい
- 読んだ写し：McGill 大学にある誌面の版
- 照合の状態：本文照合済
- 要点（頁つき）：
  - p.39（要旨）：63 本の論文の 308 の検定を見た。資産の特殊性は支持された。不確実性と業績は支持が低く、操作化も割れている。

## 2. 要旨照合済・二次資料のみ

二次資料のみは無い。査読は、断りの無いものは学術誌の論文（照らした結果の扱い）。

### Alasmari（2026）Self-perceived organizational performance … using the McKinsey 7-S model〔7S・b 実証〕
- 書誌：*Acta Psychologica* 269, 107451. [doi:10.1016/j.actpsy.2026.107451](https://doi.org/10.1016/j.actpsy.2026.107451)（Crossref で確認。PubMed 42456367）
- 査読：はい（Elsevier の査読誌。OA、CC BY）
- 読んだ写し：PubMed の要旨だけ。本文は、ScienceDirect の PDF・頁（自動の取得でもアプリのブラウザでも 403）、OpenAlex・DOAJ・Semantic Scholar（ScienceDirect のほかに置き場が無い）、Europe PMC（PMC の版が無い）、Wayback（写しが無い）で取れなかった
- 照合の状態：要旨照合済（本文は未照合（確認画面））
- 要点（要旨から）：
  - 自閉症の教育機関の職員 250 人に、35 項目（7S の各要素に五項目）を聞いた横断の調べ。
  - 組織の種類・地域・役職では差が無かった。
  - 共有された価値は、自己評価の業績の指標と正に関連した（β=0.25, R²=0.06）。戦略・システム・スタッフ・スキルも正に関連し、構造とスタイルは有意でなかった。
  - 見たのは自己評価どうしの関連。客観的な業績や、整合の効果は見ていない。七つの因子の構造の検定は要旨に無い。

### Norton & Pine（2009）Unique experiences: disruptive innovations offer customers more "time well spent"〔ジョブ理論・a① 初期の紹介〕
- 書誌：*Strategy & Leadership* 37(6), 4–9. [doi:10.1108/10878570911001435](https://doi.org/10.1108/10878570911001435)（Crossref で確認）
- 査読：業界寄りの誌。要旨は "written by leading brand experience consultants" と書く
- 読んだ写し：ResearchGate の頁の要旨。Pine が上げた全文はあるが、ファイルの取得は許しが要るので取っていない。OpenAlex・Semantic Scholar では closed、Wayback には写しが無い
- 照合の状態：要旨照合済
- 要点（要旨から）：
  - 体験の事業で市場を破壊した企業は、機能のジョブより、感情や社会のジョブと "time well spent" に注力した。
  - 過去 30 年の事例を見直したもので、検証ではない。

### Puyt, Lie & Madsen（2025）From SOFT approach to SWOT analysis〔SWOT・添え〕
- 書誌：*Journal of Management History* 31(2), 333–373. [doi:10.1108/JMH-05-2023-0047](https://doi.org/10.1108/JMH-05-2023-0047)（Crossref で確認。年は 2025）
- 査読：はい
- 読んだ写し：要旨だけ。OA（CC BY）だが、Emerald は確認画面、Twente 大学のファイルは HTML が返った
- 照合の状態：要旨照合済
- 要点（要旨から）：1960〜80 年の SOFT のやり方から SWOT が出てきた過程を、史料から組み直す。

### Healey（1994）〔PEST・PESTEL・a 初期〕
- 書誌：*European Business Review* 94(3), 3–8. [doi:10.1108/09555349410055555](https://doi.org/10.1108/09555349410055555)（Crossref で確認）
- 読んだ写し：要旨だけ。著者の ResearchGate は試していない
- 照合の状態：要旨照合済
- 要点（要旨から）：東欧の開放から生まれる機会と脅威を問う。p.3 で PEST を明示しているかは確かめていない。

### Porter（1986）〔バリューチェーン・a 初期展開〕
- 書誌：*California Management Review* 28(2), 9–40. [doi:10.2307/41165182](https://doi.org/10.2307/41165182)（Crossref で確認）
- 読んだ写し：OpenAlex の要旨
- 照合の状態：要旨照合済
- 要点（要旨から）：活動の配置と調整で、国際的な戦略を考える。

### Porter（1985）Technology and competitive advantage〔バリューチェーン・添え〕
- 書誌：*Journal of Business Strategy* 5(3), 60–78. [doi:10.1108/eb039075](https://doi.org/10.1108/eb039075)（Crossref で確認）
- 読んだ写し：要旨だけ
- 照合の状態：要旨照合済
- 要点：題は上のとおり。本の章の転載だという印は確かめていない。

### Barney（1995）〔VRIO・a② 原典〕
- 書誌：*Academy of Management Executive* 9(4), 49–61. [doi:10.5465/ame.1995.9512032192](https://doi.org/10.5465/ame.1995.9512032192)（Crossref で確認）
- 読んだ写し：OpenAlex の Executive Overview。全文は有料
- 照合の状態：要旨照合済
- 要点（要旨から）：SWOT の内側（強み・弱み）を分析する道具がまだ育っていない、という問題から始まる。VRIO の四つの問いの語は、要旨では確かめられない。

### Hamel（1991）〔コア・コンピタンス・a 初期展開〕
- 書誌：*Strategic Management Journal* 12(S1), 83–103. [doi:10.1002/smj.4250120908](https://doi.org/10.1002/smj.4250120908)（Crossref で確認）
- 読んだ写し：要旨だけ。UBC の URL は自分自身への転送を繰り返して開けない
- 照合の状態：要旨照合済
- 要点（要旨から）：九つの国際提携を調べ、パートナーから学ぶ力の差が交渉力を変える、とした。

### Ansoff（1958）〔アンゾフの成長マトリクス・a 原典〕
- 書誌：*Management Science* 4(4), 392–414. [doi:10.1287/mnsc.4.4.392](https://doi.org/10.1287/mnsc.4.4.392)（Crossref で確認）
- 照合の状態：要旨照合済
- 要点（要旨から）：多角化の案を、質の段階と量の段階の二段で評価するやり方。四つの象限の図そのものではない。

### Dess & Davis（1982）〔ポーターの基本戦略・a 初期の実証〕
- 書誌：*Academy of Management Proceedings* 1982(1), 7–11. [doi:10.5465/ambpp.1982.4976401](https://doi.org/10.5465/ambpp.1982.4976401)（Crossref で確認）
- 照合の状態：要旨照合済
- 要点（要旨から）：分散した業界の 22 社で、三つの基本戦略があるかを調べた。

### Campbell-Hunt（2000）〔ポーターの基本戦略・b メタ分析〕
- 書誌：*Strategic Management Journal* 21(2), 127–154. [doi:10.1002/(SICI)1097-0266(200002)21:2<127::AID-SMJ75>3.0.CO;2-1](https://doi.org/10.1002/(SICI)1097-0266(200002)21:2%3C127::AID-SMJ75%3E3.0.CO;2-1)（Crossref で確認）
- 照合の状態：要旨照合済
- 要点（要旨から）：コストと差別化は、戦略を分ける高い水準の軸として働く。型の業績についての命題は、まだ支持されていない。

### Smith（1956）〔STP・a 原典〕
- 書誌：*Journal of Marketing* 21(1), 3–8. [doi:10.1177/002224295602100102](https://doi.org/10.1177/002224295602100102)（Crossref で確認）
- 読んだ写し：OpenAlex の要旨（頭の段落だけ）
- 照合の状態：要旨照合済
- 要点：照らした結果に、中身の要点は書き留めていない。

### Sharp, Dawes & Victory（2024）〔STP・b 批判〕
- 書誌：*Journal of Retailing and Consumer Services* 76, 103566. [doi:10.1016/j.jretconser.2023.103566](https://doi.org/10.1016/j.jretconser.2023.103566)（Crossref で確認）
- 読んだ写し：要旨だけ。OA だが、ScienceDirect と大学のリポジトリは自動で開けなかった
- 照合の状態：要旨照合済
- 要点（要旨から）：ブランドの競争の経験則が、STP の理論と矛盾する、と示す。

### Kotler & Zaltman（1971）〔4P・a 初期〕
- 書誌：*Journal of Marketing* 35(3), 3–12. [doi:10.1177/002224297103500302](https://doi.org/10.1177/002224297103500302)（Crossref で確認）
- 照合の状態：要旨照合済
- 要点：4P の明示は確かめていない。

### Burke, van Stel & Thurik（2016）〔ブルーオーシャン・b 検証〕
- 書誌：*International Review of Entrepreneurship* 14(2), 123–146。DOI 無し。Erasmus 大学のリポジトリの頁で書誌を確かめた
- 読んだ写し：Erasmus 大学のリポジトリの頁。PDF は自動の取得で HTML が返った
- 照合の状態：要旨照合済
- 要点（要旨から）：小売の店の型の平均のデータで、ブルーオーシャンと競争の考えを比べた。新しい市場の空間ができることは支持された。競争の力が一時の利益を削るが遅いので、革新した者には超過の利益を得る期間がある。

### van Capelleveen ほか（2026）〔ビジネスモデル・キャンバス・b 総説〕
- 書誌：*Heliyon* 12(15), e45536. [doi:10.1016/j.heliyon.2026.e45536](https://doi.org/10.1016/j.heliyon.2026.e45536)（Crossref で確認）
- 読んだ写し：OpenAlex の要旨
- 照合の状態：要旨照合済
- 要点（要旨から）：2015〜2024 年の査読研究 125 本を整理した。工程は、準備・進行・繰り返し・確かめの四つの塊に分かれる。

### Christensen & Bower（1996）〔破壊的イノベーション・a 原典〕
- 書誌：*Strategic Management Journal* 17(3), 197–218. [doi:10.1002/(SICI)1097-0266(199603)17:3<197::AID-SMJ804>3.0.CO;2-U](https://doi.org/10.1002/(SICI)1097-0266(199603)17:3%3C197::AID-SMJ804%3E3.0.CO;2-U)（Crossref で確認）
- 照合の状態：要旨照合済
- 要点（要旨から）：ディスク・ドライブの業界の調べ。既存の顧客の要求が資源の配分を決め、新しい市場向けの単純な技術が遅れる。

### Cordova-Pozo & Rouwette（2023）〔シナリオ・プランニング・b 総説のレビュー〕
- 書誌：*Futures* 149, 103153. [doi:10.1016/j.futures.2023.103153](https://doi.org/10.1016/j.futures.2023.103153)（Crossref で確認）
- 読んだ写し：要旨だけ。Radboud のリポジトリの PDF は HTML が返った
- 照合の状態：要旨照合済
- 要点（要旨から）：先の総説が挙げた三つの課題（概念の混乱、方法の混沌、効果の証拠の乏しさ）が、一部は解けつつある。

### Ipsmiller, Brouthers & Dikova（2019）〔リアル・オプション・b 総説〕
- 書誌：*European Management Review* 16(1), 55–68. [doi:10.1111/emre.12324](https://doi.org/10.1111/emre.12324)（Crossref で確認）
- 読んだ写し：要旨だけ。WU のリポジトリは HTML が返った
- 照合の状態：要旨照合済
- 要点（要旨から）：経営者の特性や、複数の不確実性の相互作用といった問いに、まだ答えが無い。

### Teece & Pisano（1994）〔ダイナミック・ケイパビリティ・a 初期定式化〕
- 書誌：*Industrial and Corporate Change* 3(3), 537–556. [doi:10.1093/icc/3.3.537-a](https://doi.org/10.1093/icc/3.3.537-a)（Crossref で確認）
- 読んだ写し：誌の版は要旨だけ。IIASA（公的機関）にある同じ題の WP-94-103（1994 年 10 月）の本文は読んだが、誌の版ではない
- 照合の状態：要旨照合済（誌の版）。WP の本文を読んだが、本数は要旨照合済に数えた
- 要点：照らした結果に、中身の要点は書き留めていない。

### Fainshmidt ほか（2016）〔ダイナミック・ケイパビリティ・b メタ分析〕
- 書誌：*Journal of Management Studies* 53(8), 1348–1380. [doi:10.1111/joms.12213](https://doi.org/10.1111/joms.12213)（Crossref で確認）
- 照合の状態：要旨照合済
- 要点（要旨から）：補正した相関は 0.296。技術の動きが激しい業界ほど強い、という予測は支持されなかった。

### Junni ほか（2013）〔両利きの経営・b メタ分析〕
- 書誌：*Academy of Management Perspectives* 27(4), 299–312. [doi:10.5465/amp.2012.0015](https://doi.org/10.5465/amp.2012.0015)（Crossref で確認）
- 照合の状態：要旨照合済
- 要点（要旨から）：両利きと業績の正の関連は、文脈と方法の選び方に大きく左右される。製造業でない業界と、分析の水準が高いときに強い。

### Lawrence & Lorsch（1967）〔コンティンジェンシー理論・a 初期定式化〕
- 書誌：*Administrative Science Quarterly* 12(1), 1–47. [doi:10.2307/2391211](https://doi.org/10.2307/2391211)（Crossref で確認）
- 照合の状態：要旨照合済
- 要点：照らした結果に、中身の要点は書き留めていない。

### Van de Ven, Ganco & Hinings（2013）〔コンティンジェンシー理論・b 総説〕
- 書誌：*Academy of Management Annals* 7(1), 393–440. [doi:10.5465/19416520.2013.774981](https://doi.org/10.5465/19416520.2013.774981)（Crossref で確認）
- 読んだ写し：要旨だけ。Zenodo の写しは上げた人が分からない（owner id 13380）ので、読んでいない
- 照合の状態：要旨照合済
- 要点：照らした結果に、中身の要点は書き留めていない。

## 3. 未照合

### 3-1. 未照合（上げた人の分からない写しで読んだ）

本文は開いたが、授業の頁・学生の論文の付録に置かれた写しで、上げた人が個人・不明。本文の要点は書くが、論拠にするには載せてよい写しで読み直す。

#### Hill & Westbrook（1997）〔SWOT・b 実証・批判〕
- 書誌：*Long Range Planning* 30(1), 46–52. [doi:10.1016/S0024-6301(96)00095-7](https://doi.org/10.1016/S0024-6301(96)00095-7)（Crossref で確認）
- 読んだ写し：FTMS College の授業の資料（Anglia Ruskin 大学の教材の写し。上げた人は個人・不明）
- 照合の状態：未照合（上げた人の分からない写しで読んだ。p.46–）
- 要点（頁つき。写しの上で）：
  - p.46：50 社のうち 20 社で SWOT を使い、コンサルタント 14 社が関わった。
  - 項目は平均 40 を超え、記述は一般的で、優先順位が無く、検証も無かった。
  - 後の段階で出力を使った会社は無かった。

#### Stabell & Fjeldstad（1998）〔バリューチェーン・b 批判・拡張〕
- 書誌：*Strategic Management Journal* 19(5), 413–437. [doi:10.1002/(SICI)1097-0266(199805)19:5<413::AID-SMJ946>3.0.CO;2-C](https://doi.org/10.1002/(SICI)1097-0266(199805)19:5%3C413::AID-SMJ946%3E3.0.CO;2-C)（Crossref で確認）
- 読んだ写し：Widya Mandala 大学のリポジトリにある学生の論文の付録（Lampiran）に入っていた誌面の写し。上げた人は個人
- 照合の状態：未照合（上げた人の分からない写しで読んだ。p.413–）
- 要点（写しの上で）：Thompson の三つの型に拠って、価値のチェーン・ショップ・ネットワークを示す。

#### Newbert（2007）〔資源ベース論・b 実証研究の総説〕
- 書誌：*Strategic Management Journal* 28(2), 121–146. [doi:10.1002/smj.573](https://doi.org/10.1002/smj.573)（Crossref で確認）
- 読んだ写し：Frankfurt UAS の授業の Moodle。上げた人は個人・不明
- 照合の状態：未照合（上げた人の分からない写しで読んだ。p.121 と表）
- 要点（写しの上で）：
  - p.121（要旨）：支持は "only modest support" で、独立変数と理論の取り方で大きく変わる。
  - 表：55 本の論文の 549 の検定のうち、292（53 %）が支持された。

#### Leonard-Barton（1992）〔コア・コンピタンス・b 事例研究・批判〕
- 書誌：*Strategic Management Journal* 13(S1), 111–125. [doi:10.1002/smj.4250131009](https://doi.org/10.1002/smj.4250131009)（Crossref で確認）
- 読んだ写し：Illinois 大学の教員の授業の頁にある JSTOR の写し。上げた人は個人・不明
- 照合の状態：未照合（上げた人の分からない写しで読んだ）
- 要点（写しの上で）：中核の能力が、新しい開発では硬直性（"core rigidities"）に変わる、という主題。

#### Tushman & O'Reilly（1996）〔両利きの経営・a 初期定式化〕
- 書誌：*California Management Review* 38(4), 8–29. [doi:10.2307/41165852](https://doi.org/10.2307/41165852)（Crossref で確認）
- 読んだ写し：MIT の授業の頁にある ProQuest の印刷。上げた人は個人・不明
- 照合の状態：未照合（上げた人の分からない写しで読んだ。p.8 だけ）
- 要点：照らした結果に、中身の要点は書き留めていない。

### 3-2. 未照合（有料）

- **Ohmae（1982）The Strategic Triangle: A New Perspective on Business Unit Strategy**〔3C・a 著者による学術誌版〕：*European Management Journal* 1(1), 38–48. [doi:10.1016/S0263-2373(82)80016-9](https://doi.org/10.1016/S0263-2373(82)80016-9)（Crossref で確認）。査読は不明（本からの翻案の記事）。OpenAlex は closed（RePEc の行も ScienceDirect へのリンク）、Crossref に要旨が無い、Semantic Scholar・Wayback に写しが無い、著者の公式サイトは本の書誌だけ。照合の状態：未照合（有料）。
- **Stait（1972）**〔SWOT・a 初期〕：*Industrial and Commercial Training* 4(7), 325–330. [doi:10.1108/eb003232](https://doi.org/10.1108/eb003232)（Crossref で確認）。業界誌寄りの研修の誌で、査読は不明。Crossref の要旨は頭の段落だけで、SWOT の語は出てこない。OpenAlex では有料。照合の状態：未照合（有料。要旨の頭の段落だけ）。
- **Porter（1980）**〔ファイブフォース・a 著者による初期定式化〕：*Financial Analysts Journal* 36(4), 30–41. [doi:10.2469/faj.v36.n4.30](https://doi.org/10.2469/faj.v36.n4.30)（Crossref で確認）。業界誌寄りで、査読は不明。OpenAlex にも Crossref にも要旨が無い。照合の状態：未照合（有料）。
- **Hedley（1977）**〔BCG マトリクス・a 初期〕：*Long Range Planning* 10(1), 9–15. [doi:10.1016/0024-6301(77)90042-5](https://doi.org/10.1016/0024-6301(77)90042-5)（Crossref で確認）。要旨が無い。照合の状態：未照合（有料）。
- **MacNulty（1977）**〔シナリオ・プランニング・a 企業計画での初期定式化〕：*Futures* 9(2), 128–138. [doi:10.1016/0016-3287(77)90005-2](https://doi.org/10.1016/0016-3287(77)90005-2)（Crossref で確認）。要旨が無い。照合の状態：未照合（有料）。
- **Myers（1977）**〔リアル・オプション・a 原典〕：*Journal of Financial Economics* 5(2), 147–175. [doi:10.1016/0304-405X(77)90015-0](https://doi.org/10.1016/0304-405X(77)90015-0)（Crossref で確認）。UT Dallas の授業の頁に写しがあるが、読んでいない。照合の状態：未照合（有料）。
- **Gregory（1993）**〔バランスト・スコアカード・a① 初期紹介〕：*International Journal of Production Economics* 30–31, 281–296. [doi:10.1016/0925-5273(93)90099-7](https://doi.org/10.1016/0925-5273(93)90099-7)（Crossref で確認）。照合の状態：未照合（有料）。

### 3-3. 未照合（確認画面）

- **Fritscher & Pigneur（2010）**〔ビジネスモデル・キャンバス・a 初期〕：TAMODIA 2009, LNCS 5963, 28–43. [doi:10.1007/978-3-642-11797-8_3](https://doi.org/10.1007/978-3-642-11797-8_3)（Crossref で確認）。Lausanne 大学の serval と iris の二つとも、PDF でなく HTML を返した。要旨も無い。照合の状態：未照合（確認画面）。
- **Taylor, Moore & Amonsen（1994）**〔普及・キャズム・b〕：*Journal of Business Research* 31(2–3), 155–162. [doi:10.1016/0148-2963(94)90079-5](https://doi.org/10.1016/0148-2963(94)90079-5)（Crossref で確認）。Deep Blue は確認画面を返し、要旨も無い。照合の状態：未照合（確認画面）。

### 3-4. 未照合（書誌だけ）

- **Oestreicher（2011）**〔ジョブ理論・a② 概念化〕：回答の表では *Journal of Marketing Development and Competitiveness* 5(2), 103–121。Crossref・Web の検索で掲載が見つからない（econbiz は確認画面）。書誌そのものも確かめられていない。2009 年の会議稿は §1。照合の状態：未照合（書誌だけ）。
- **Ryan & Gross（1943）・Rogers（1958）**〔普及・キャズム・a〕：Crossref の検索に無い（DOI が無い）。Cornell の頁は開いていない。照らした結果の本数では「書誌だけ」に数えたが、書誌そのものも確かめていない。照合の状態：未照合（書誌だけ）。（2 本）
- **Kotler & Levy（1969）**〔4P・添え〕：*Journal of Marketing* 33(1), 10–15. [doi:10.1177/002224296903300103](https://doi.org/10.1177/002224296903300103)（Crossref で確認）。照合の状態：未照合（書誌だけ）。
- **Durand（1972）**〔シナリオ・プランニング・添え〕：*Futures* 4(4), 325–330. [doi:10.1016/0016-3287(72)90051-1](https://doi.org/10.1016/0016-3287(72)90051-1)（Crossref で確認）。照合の状態：未照合（書誌だけ）。
- **Hoque（2014）**〔バランスト・スコアカード・b 総説〕：*British Accounting Review* 46(1), 33–59. [doi:10.1016/j.bar.2013.10.003](https://doi.org/10.1016/j.bar.2013.10.003)（Crossref で確認）。アテネ経済商科大学の授業の頁はログインの頁を返した。要旨も取れない。照合の状態：未照合（書誌だけ）。
- **Nørreklit（2000）**〔バランスト・スコアカード・添え〕：*Management Accounting Research* 11(1), 65–88. [doi:10.1006/mare.1999.0121](https://doi.org/10.1006/mare.1999.0121)（Crossref で確認）。照合の状態：未照合（書誌だけ）。
- **Sarasvathy（2001）**〔エフェクチュエーション・a 原典〕：*Academy of Management Review* 26(2), 243–263. [doi:10.5465/amr.2001.4378020](https://doi.org/10.5465/amr.2001.4378020)（Crossref で確認）。Oldenburg 大学の授業の資料の写しは 23 MB で途中で切れていて、文字にできなかった。照合の状態：未照合（書誌だけ）。

## 4. 見つからない

無し（0 本）。

## ChatGPT の回答と食い違った所

回答の結びは、重点の三つで「7 要素の整合を高めると客観業績が上がるか」などを直接比べた査読研究は確認できなかった、と書く。この点は照らした結果と合う。食い違ったのは次の所。

1. **7S の検証（Alasmari 2026）**：回答の「確認的因子分析で CFI .85・TLI .83、七因子構造への支持は限定的（表 6）」は要旨に無く、本文が読めないので確かめられない。要旨にあるのは自己評価の業績との回帰だけ。回答の頭の「いずれも該当箇所を無料で読めます」に対し、ScienceDirect は自動の取得でもアプリのブラウザでも 403 だった。
2. **3C の批判（Boxer & Wensley 1986）**：「原著を名指しして流通チャネルの扱いを批判した論文」は強すぎる。大前への言及は一文の付記で（PDF p.10）、批判の中心は 4P。著者たちの 3Cs にチャネルが入るのは合うが、Law（1983）からの借用。
3. **ジョブ理論**：
   - Norton & Pine 2009 の写しを「共著者 Pine が公開した本文」とするのは、ResearchGate に Pine が上げたもので、読むにはファイルの取得が要る。
   - Thelen ほか 2024 の「機会スコアが合算する根拠を問う」はおおむね合う。ただし一文で退けて Katz（2008、査読の無い白書）に倣っただけで、二つのやり方を比べてはいない（p.79）。
   - Deshpande & Prentice 2026 の「信頼性・速度と星評価との関連を 2 行で確認」は狭すぎる。仮説は六つで、五つは両方の銀行で、一つは片方だけで支持された（§5）。「理論の検証」と読むと強すぎる。
4. **Oestreicher（2011, JMDC）**：誌の版の書誌が見つからない。確かめられたのは 2009 年の会議稿だけ。
5. **書誌の細かい違い**：Pervan ほかは Crossref の年が 2017、巻は 6（2018）。Kim & Mauborgne 2005 は Crossref の著者が Kim だけ。Porter 1985 の DOI（10.1108/eb039075）は JBS の Technology and competitive advantage で、回答の言う「原著の章を転載した記事」の印は確かめていない。Puyt ほかは 2025 年、31(2), 333–373。
6. **要旨で確かめられなかった記述**：Healey 1994 の「p.3 で PEST を明示」、Barney 1995 の VRIO の四つの問い、Kotler & Zaltman 1971 の 4P の明示は、要旨では確かめられない。
7. **写しの性格**：回答が「掲載版」とした次の写しは、出版社・著者・機関の版でない。
   - 授業の頁の写し：Hill & Westbrook（FTMS）、Newbert（Frankfurt の Moodle）、Leonard-Barton（Illinois の授業）、Tushman & O'Reilly（MIT の授業）、Hoque（アテネの eclass）、Sarasvathy（Oldenburg の授業）。
   - 学生の論文の付録：Stabell & Fjeldstad（Widya Mandala）。
   - Hamel の UBC の URL は、転送を繰り返して開けない。
   - Van de Ven ほかの Zenodo の写しは、上げた人が分からない（回答も「登録者の身元は未確認」と書く）。
