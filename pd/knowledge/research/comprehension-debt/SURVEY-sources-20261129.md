# 理解負債は、昔からあったのか：出典の調べ（2026-11-29）

読み物 `READER-comprehension-debt.md` の出典を探した記録。調べたのは Claude（エージェント五つに分けて回し、報告を読み物の書き手が読んで使うものを選んだ）。有料の手段は使っていない。状態の語は `docs/rules/sources.md` §3。

## 読み物で使ったもの

| 文献 | 写し | 状態 | 使った所 |
|---|---|---|---|
| Gorman 2025-09-30「Comprehension Debt: The Ticking Time Bomb of LLM-Generated Code」 | 著者のブログ。当日の Wayback（20250930125313） | 本文照合済 | AI が生むコードに語を結びつけた、確かめられた最も早い使い方（2026-12-02 の照合で、語そのものの早い使い方は下の Ko 2017 と分かり、直した）。日付は記事の表示・Wayback の最初の写し・Hacker News の投稿（2025-09-30 10:37 UTC）で確かめた |
| Ko 2017「A three-year participant observation of software startup software evolution」ICSE-SEIP pp.3–12（DOI 10.1109/ICSE-SEIP.2017.29） | 著者の大学の頁の PDF（faculty.washington.edu/ajko）。Crossref で書誌を確認 | 本文照合済 | Claim 4 の節で comprehension debt の語を使う（技術者の頭の中の像と実装の振る舞いのずれ）。ソフトウェアでの早い使い方。2026-12-02 に ChatGPT のレビューの指摘で見つけ、足した |
| Gorman 2025-10-26「The AI-Ready Software Developer #10 – Comprehension Debt」 | 著者のブログ。2025-10-29 の Wayback にも同じ文 | 本文照合済 | 「an accelerant」・抑える手立て（小さく刻む・読みやすいコード・速い自動テスト） |
| Osmani 2026-03-14「Comprehension Debt - the hidden cost of AI generated code.」 | 著者のブログ | 本文照合済 | 定義（コードの量と理解の量の差）・技術的負債は摩擦として表に出る |
| Storey 2026 arXiv:2603.22106「From Technical Debt to Cognitive and Intent Debt」（v4） | 著者が arXiv に置いた版 | 本文照合済 | 加速の文・Naur の「theory of the system」 |
| Storey 2026-02-09 ブログ「How Generative and Agentic AI Shift Concern from Technical Debt to Cognitive Debt」 | 著者のブログ | 本文照合済 | 図「Technical debt lives in the code; cognitive debt lives in developers' minds」 |
| Ahmad 2026 arXiv:2604.13277「Comprehension Debt in GenAI-Assisted Software Engineering Projects」 | 著者が arXiv に置いた版（HTML v1） | 本文照合済 | 技術的負債との三つの違い（どこに・見えるか・どう積もるか）。語を Gorman 2025 に帰している |
| Cunningham 1992「The WyCash Portfolio Management System」（OOPSLA '92 Experience Report） | 著者のサイト c2.com の全文。DOI 10.1145/157709.157715（Crossref。OOPS Messenger 4(2) の記録 10.1145/157710.157715 もある） | 本文照合済 | 負債のたとえ・利息・書き直しで返す |
| Naur 1985「Programming as Theory Building」 | Cockburn 2002 の付録への再録。ウィスコンシン大学の教員の頁の PDF | 本文照合済（再録。1985 年の誌面の頁は未確認） | 再録 p.231（理論は文書を超える）・p.234（プログラムの死と蘇り） |
| Kegan 2000「What "form" transforms?」 | Illeris 編 2009 の第 3 章の再録（少し縮めた版）。バース大学の教員の頁の写しの Wayback（2025-01-21） | 本文照合済（再録。2000 年の初出の頁は未確認） | 再録 pp.40・45・46・49・51–52 |
| Debold「…How the Self Evolves with Robert Kegan」*What Is Enlightenment?* 第 22 号 | 発行元のサイトの頁の Wayback（2003-07-02）。一頁目だけ | 本文照合済 | 周りに形づくられる構えは現代の生活に足りない |
| Wilber『Kosmic Karma and Creativity』抜粋 A（Part I・II・III-2・IV-1） | Shambhala が運営した著者のサイトの Wayback（2006） | 本文照合済 | 含まないと解離と抑圧・さもなければ病理・後の波が正すが代価が大きい・段階ごとに病理。Part I・II・IV は瞬間の受け継ぎと文化の波の段。III-2 は一人一人が段階を一から上ることに触れるが、段階ごとの病理の中身を論じた段ではない（2026-11-29 のレビューで直した） |
| プラトン『パイドロス』274e・275a（Burnet の校訂） | Perseus | 本文照合済 | φάρμακον が二度出る |
| ジョウエット訳（Gutenberg #1636）・ファウラー訳（Loeb 1925） | gutenberg.pglaf.org のミラー・Perseus | 本文照合済 | 「specific」「elixir」 |
| Christensen「Disruptive Innovation」 | 生産装置の変化の読み物で照合済のもの（IxDF の百科の第 17 章） | 本文照合済（生産装置の変化の照合） | 表のイノベーションのジレンマの列 |

## 読み物に使わなかったもの

| 文献 | 状態 | 理由・次の手 |
|---|---|---|
| Kegan 1994 *In Over Our Heads* | 未照合（書籍）。Internet Archive は貸出だけ、HathiTrust は search-only、Google Books は見本なし | 本の問いは、Kegan 2000 の p.40 の本人のまとめで書いた。第四の段階に届かない大人の割合の数は、Kegan 本人の文で見つからなかった（学生新聞の記者の地の文にだけある 58% は使わない） |
| Toffler 1970 *Future Shock* | 未照合（上げた人の分からない写しで読んだ）。Internet Archive に個人のアカウントが上げた Bantam 版 | 定義（序文）・information overload（第 16 章の節の見出し。語は G. A. Miller・J. G. Miller を引く）・対処（第 17 章「Coping with Tomorrow」・第 18 章「Education in the Future Tense」の cope-ability）を読んだが、載せてよい写しでない。出版社・大学の版か、Random House 1970 の頁で確かめ直す |
| Toffler 1965「The Future as a Way of Life」*Horizon* 7(3) | 未照合（確認画面）。Internet Archive の号のスキャンは貸出だけ | 語を 1965 年に作ったことは本の序文で本人が言っている |
| Derrida「La pharmacie de Platon」（1968・1972）／Johnson 訳 1981 | 未照合（書籍）。Internet Archive は貸出だけ。Monoskop の PDF は個人が上げたもの | 薬と毒の両方として読む節は工事中。英文の要旨で読める Urbonienė 2009（Problemos 76、DOI 10.15388/Problemos.2009.0.1932。本文はリトアニア語）は二次資料のみ |
| LSJ の φάρμακον の項 | 未照合（確認画面）。Perseus は 403、Logeion は本文が描かれなかった | 薬と毒の両義を辞書で確かめるときに引き直す |
| Wilber *Integral Psychology* 2000 第 8 章 pp.92–94（支点ごとの病理） | 未照合（上げた人の分からない写しで読んだ） | 個人の発達段階の病理を本人が書いた箇所。載せてよい写しが見つかれば、理解しないまま超えると、何が残るのかの章に足す |
| Wilber *Sex, Ecology, Spirituality* 1995 の二十の原則 | 未照合（書籍） | 第三者のサイトの一覧だけ読んだ |
| Gorman 2025-01-11「The LLM in the Room」 | 本文照合済 | 今の本文に comprehension debt の一文があるが、Wayback の 2025-01〜2026-02 の写しには無く、2026-03-08 の更新で足されたもの。初出に使わない |
| Lyu ほか arXiv:2607.10856 | 本文照合済 | エージェントの生成するコードで積み上がる、の文。読み物では Gorman と Storey で足りたので使わなかった |
| Alakmeh ほか 2026（Storey が comprehension debt の用例として引く） | 未照合（原典が特定できない）。「To appear」 | — |

## 2010 年代の使い方

Hacker News の検索で 2025-09-30 より前は 0 件、Web の検索でも 2025 年より前の使い方は出なかった。SNS・書籍・論文の全文検索まではしていないので、無いとは言い切れない。

2026-12-02 の照合で、Ko 2017（上の表）が同じ語をソフトウェアで使っていると分かった。Web の検索で落としていたので、「2025 年より前は 0 件」は誤りとして直す。Ko 2017 より前の使い方は、まだ探していない。

## 追加（2026-11-29・pjdhiro が渡した Osmani の X の記事から芋づるで）

| 文献 | 写し | 状態 | 使った所 |
|---|---|---|---|
| Osmani 2026-11-03「Critical thinking when agents do the work」（X の記事） | X の本文（ブラウザで開いた） | 本文照合済 | 任せ方の帯（offloading・deferral・surrender）・理解負債はこうして積もる・要るときに理解を作り直す・語は Jeremy Twei が作ったという帰属 |
| Jeremy（@jeremytwei）2026-01-26 世界時の X の投稿 | X の本文（ブラウザで開いた） | 本文照合済 | Karpathy への問いかけで語を使う。Gorman 2025-09-30 より四か月ほど遅い。定義の文は無い |
| Osmani 2026-01-28「The 80% Problem in Agentic Coding」 | 著者の Substack | 本文照合済 | Twei に帰した最初の文。Osmani のブログ（2026-03-14）と O'Reilly 版（2026-04-13）は作った人を書いていない |
| Shaw & Nave 2026「Thinking—Fast, Slow, and Artificial…the Rise of Cognitive Surrender」PsyArXiv DOI 10.31234/osf.io/yk25n_v1 | 著者が置いた OSF の PDF（v20260111） | 本文照合済（査読前。SSRN 版 10.2139/ssrn.6097646 は開けず、同じ版か未確認） | 定義・オフロードとの違い・三つの実験（N = 1,372）・誤りに従った 73.2% |
| Huang ほか 2025-12-02「How AI is transforming work at Anthropic」 | Anthropic の公式の頁 | 本文照合済 | 監督の逆説 |
| Clark の delegating と cooperating の区別 | TIME 2026-05-04 の記者の地の文（Pillay「Are We Losing Our Minds to AI?」） | 二次資料のみ | 使わない。Clark 2025 *Nature Communications* 16, 4627（DOI 10.1038/s41467-025-59906-9、Europe PMC で本文照合済）には、この対も「mutual amplification」の語も無い |

