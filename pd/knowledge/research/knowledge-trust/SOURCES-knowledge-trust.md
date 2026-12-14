# 知識と信頼をつなぐ概念の原典の調べ

2026-12-08。人間関係のスキルの読み物の節「知識は、人への信頼に乗って運ばれる」と、理解負債の読み物（`pd/knowledge/research/comprehension-debt/READER-comprehension-debt.md`）を結ぶ一文につながる概念の原典を、本文で照らした記録。あとで読み物に置くための材料で、この作業では公開ページを触っていない。規約は `docs/rules/sources.md`（§3・§4・§5・§8）と `.claude/skills/find-source/SKILL.md`。

- find-source の `find` で、DOI ごとに Crossref・OpenAlex・Semantic Scholar・Europe PMC・Wayback を引いた（台帳は本体の `.cache/raw/find-ledger.md`）。Unpaywall と CORE は、連絡先のメールとキーが無いので飛ばした。
- 書誌は Crossref と、写しの表紙（または著者のサイトの文献表）の二つで照らした。
- 引用は原文のまま短く、頁を添えた。訳は要旨で、原文の置き換えではない。
- 手元に取った PDF は、本体の `pd/knowledge/raw/` に置いた（git に入れない）。台帳 `pd/knowledge/raw/manifest.md` に P-080〜P-082 を足した。Hardwig の二本は文字の層の無い走査なので、macOS の文字認識で起こした文字（`.txt`）を同じ置き場に置き、引いた句は頁の画像と照らした。

## 照合の状態の一覧

| 出典 | 状態 | 読んだ写し |
|---|---|---|
| Hardwig 1985 *Journal of Philosophy* 82(7) | 本文照合済 | 著者のテネシー大学のサイトに置かれていた JSTOR の誌面（Wayback） |
| Hardwig 1991 *Journal of Philosophy* 88(12) | 本文照合済 | 同上 |
| Fonagy & Allison 2014 *Psychotherapy* 51(3) | 本文照合済（著者稿） | ユニバーシティ・カレッジ・ロンドンの機関リポジトリの著者稿（意識とはの A12 と同じ写し） |
| Wegner 1987（1986 とも）*Theories of Group Behavior* の章 | 本文照合済 | 著者のハーバード大学の研究室のサイトの誌面の走査 |
| Rozenblit & Keil 2002 *Cognitive Science* 26(5) | 本文照合済（著者稿） | PubMed Central の著者稿（NIH の公開の決まりによるもの） |
| Sloman & Fernbach 2017『The Knowledge Illusion』 | 未照合（書籍） | 無料で読める版を探していない（本は有料なので使わない。§5 の決まり 6）。代わりに同じ著者の OA の論文を読んだ（下の 5b） |
| Sloman, Patterson & Barbey 2021 *Frontiers in Systems Neuroscience* 15 | 本文照合済 | Europe PMC の全文 XML（PMC8566950・出版社の版・CC BY） |
| Sloman & Rabb 2016 *Psychological Science* 27(11) | 未照合（有料） | OA の写しが見つからない（OpenAlex は closed、Semantic Scholar は PDF なし、ウェブ検索一回） |
| Rabb, Fernbach & Sloman 2019 *Trends in Cognitive Sciences* 23(10) | 未照合（有料） | 同上（コロラド大学の記録も closed） |

---

## 束 A「負債のしくみの功罪」（pjdhiro の見立て）

この束の名前と、功と罪に分ける見方は pjdhiro のもので、原典の主張ではない。下の各節の「核の主張」は原典の側、「このサイトとのつながり」はこのサイトの側として分けて書く。

### 1. Hardwig 1985「Epistemic Dependence」

- 書誌：Hardwig, J. (1985). Epistemic Dependence. *The Journal of Philosophy* 82(7), 335–349. DOI https://doi.org/10.2307/2026523 （Crossref は始めの頁 335 だけ。終わりの頁 349 は写しの表紙で確かめた）
- 読んだ写し：https://web.archive.org/web/20150616073629/http://web.utk.edu/~jhardwig/EpDep.pdf （著者が勤めたテネシー大学の個人のサイト `web.utk.edu/~jhardwig/` に置かれていた JSTOR の誌面の PDF。2015-06-16 の Wayback の記録。今の URL は 404）。JSTOR の表紙つき、誌面の頁 335–349 の全 16 頁。
- 読んだ頁：pp.335–349（全部）
- 状態：本文照合済
- 手元：`pd/knowledge/raw/hardwig-1985-epistemic-dependence.pdf`（P-080）

| 頁 | 原文（短い引用） | 要旨 |
|---|---|---|
| p.335 | "I believe too much; there is too much relevant evidence … intellect is too small and life too short." | 自分では証拠を持たないまま信じていることが、ほとんど限りなくある。人は有限で、全部を自分で確かめられない |
| p.336 | "rationality sometimes consists in refusing to think for one-self" | 素人は専門家より認識の上で劣る（その専門の事柄では）ので、自分で考えないことが合理的なことがある。論文の三つの部の二つめの主張 |
| p.336 | "one can have good reasons for believing a proposition if one has good reasons to believe that others have good reasons to believe it" | 定式「B は、A が p を信じる良い理由を持つと信じる良い理由を持つ」。これは p の真理の証拠ではない種類の良い理由だ、と書く |
| p.339 | "more is known that is relevant to the truth of one's beliefs than anyone could know by himself" | 複雑な文化では、一人で知りうる以上のことが知られている。B の信念を不合理とすると、知られていることが多い文化ほど個人の信念が不合理になる、という逆説になる |
| p.340 | "This is, I think, an extremely pervasive model of rationality" | 「自分で考えよ」を芯にした合理性の型は、ひどく広く行き渡っている。デカルトの方法的懐疑の下にあり、多くの認識論に暗に含まれる |
| p.340 | "this model provides us with a romantic ideal which is thoroughly unrealistic" | 「自分で考えよ」（カント）を芯にした合理性の型は、現実に合わない理想で、全部で自律を求めれば、かえって粗く確かめられていない信念を持つことになる |
| p.345 | "Could I then be said to know that a quark is a fundamental particle, though I don't even understand what I know?" | 理解していないことを知っていると言えるのか、という問い |
| p.348 | "someone can know "vicariously"—i.e., without possessing the evidence for the truth of what he knows, perhaps without even fully understanding what he knows" | 共同の研究では、証拠を持たずに、十分に理解もせずに「代わりに知る」ことを認めないと、研究が知識にならない |
| p.349 | "Perhaps D and E are not entitled to say, "I know that p," but only, "We know that p."" | もう一つの結論：知っているのは個人でなく共同体だとする道 |
| p.349 | "it reveals the extent to which even our rationality rests on trust" | この結論は、合理性さえ信頼に乗っていることを明かし、個人の自律と責任・平等と民主主義を脅かす。詳しくは別の機会に、と結ぶ（それが 1991 の論文） |

**核の主張（要約）**：素人が専門家に頼る「認識的依存」は、合理的な信念の欠けではなく、その一つの形である。知識の量が一人の手に余る社会では、自分で確かめることを全部に求めるほうが、かえって合理性を下げる。その代わり、知る人は、証拠を持たず、ときに理解もせずに知ることになるか、知る主体を個人から共同体へ移すかのどちらかを受け入れなければならない。

### 4a. Rozenblit & Keil 2002「The misunderstood limits of folk science: an illusion of explanatory depth」

- 書誌：Rozenblit, L., & Keil, F. (2002). The misunderstood limits of folk science: an illusion of explanatory depth. *Cognitive Science* 26(5), 521–562. DOI https://doi.org/10.1207/s15516709cog2605_1 （Crossref 一致。PMC の頁にも同じ巻号頁と DOI）
- 読んだ写し：https://pmc.ncbi.nlm.nih.gov/articles/PMC3062901/ （PubMed Central の著者稿。NIHMS268518。PMC への公開は 2011-03-23。誌面の頁が無いので、節の名で示す）。Europe PMC の全文 XML の API は 500 を返し、PDF の版は確認画面で止まる（台帳）。HTML は 2026-12-08 に curl で一度取れた。
- 読んだ所：要旨、「1. Introduction」、「5. General discussion」（研究 1〜12 の中身は表 8 の要約で見た）
- 状態：本文照合済（著者稿）

| 所 | 原文（短い引用） | 要旨 |
|---|---|---|
| 要旨 | "People feel they understand complex phenomena with far greater precision, coherence, and depth than they really do" | 説明深度の錯覚（IOED）の定義 |
| 要旨 | "The illusion is far stronger for explanatory knowledge than many other kinds of knowledge, such as that for facts, procedures or narratives." | 錯覚は、事実・手順・物語の知識より、説明の知識で強い |
| 1. Introduction | "laypeople, unlike some scientists, usually remain unaware of the incompleteness of their theories" | 素人は、自分の素朴な理論が骨組みだけだと気づかないでいる。説明を求められる機会がまれなため |
| 1. Introduction | "One might then readily defer to experts (e.g., Putnam, 1975), but not be inclined to overestimate how much one knows." | 専門家に任せることと、自分の知識を多く見積もることは別。錯覚には、もう一歩（自分に知識を帰す）が要る |
| 5. General discussion | 研究 6 で、試されると前もって告げても錯覚は消えなかった（"Warning participants that they would be tested (in Study 6) was insufficient to eliminate the illusion"） | 錯覚は強固 |
| 5. General discussion | "It may therefore be quite adaptive to have the illusion that we know more than we do so that we settle for what is enough." | 全部の因果の鎖はつかめないので、粗い表象で足りるとして探究を止める働きとして、錯覚は適応的かもしれない |

**核の主張（要約）**：人は、仕組みの説明（装置や自然の現象）について、実際よりずっと深く分かっていると感じる。説明を書かせ、問いを当てると、自己評価は下がる。この錯覚は、事実・手順・物語の知識では小さいか、無い。見えている部品の多さが錯覚の強さを予測した。著者は、この錯覚が「足りるところで止まる」ための適応でありうる、とも書く。

### 4b. Sloman & Fernbach 2017『The Knowledge Illusion』と、代わりに読んだ同じ著者の論文

- 本の書誌：Sloman, S. A., & Fernbach, P. (2017). *The Knowledge Illusion: Why We Never Think Alone*. New York: Riverhead Books.（下の 2021 の論文の文献表で確かめた。本は開いていない）
- 本の状態：未照合（書籍）。本は有料なので使わない（sources §5 の決まり 6）。
- 代わりに、Sloman が共著の OA の論文で、同じ主張（知識の共同体）を本文で読んだ：

**Sloman, Patterson & Barbey 2021「Cognitive Neuroscience Meets the Community of Knowledge」**

- 書誌：Sloman, S. A., Patterson, R., & Barbey, A. K. (2021). Cognitive Neuroscience Meets the Community of Knowledge. *Frontiers in Systems Neuroscience* 15, 675127. DOI https://doi.org/10.3389/fnsys.2021.675127 （Crossref 一致）
- 読んだ写し：https://www.ebi.ac.uk/europepmc/webservices/rest/PMC8566950/fullTextXML （Europe PMC の全文 XML・出版社の版・CC BY）。頁が無いので節の名で示す。
- 読んだ所：「The Community of Knowledge and the Limits of the Individual」「The Main Event: Outsourcing」「Justification and Communal Norms」
- 状態：本文照合済

| 節 | 原文（短い引用） | 要旨 |
|---|---|---|
| The Community of Knowledge and the Limits of the Individual | "my knowledge often depends on what others know even in the absence of any knowledge transfer from them to me" | 知識が伝わらなくても、自分の知識は他者の知っていることに頼っている |
| 同 | "The best explanation for our tendency to overestimate how much we know is that we confuse what others know for what we know (Wilson and Keil, 1998)." | 知っていると多く見積もるのは、他者の知識を自分の知識と取り違えるからだ、という説明（Wilson & Keil 1998 に拠る。原典は読んでいない） |
| 同 | "even a shallow understanding … can give us valuable practical information" ／ "so long as our limited understanding is properly anchored elsewhere" | 浅い理解でも、どこかにきちんと錨が下りていれば役に立つ（Goldman 1999 を引いて） |
| The Main Event: Outsourcing | "often we do not know whom we are outsourcing to, or even that we are doing it" | 理解の外注は、相手も、外注していることも知らずに起きることが多い。外注できることは有利で、必要でもある |
| 同 | "The problem was that the younger members of the tribe had outsourced their knowledge to others who were no longer available." | 疫病で年長の知る人が亡くなり、極北のイヌイットの集団が道具の作り方を失った例（Henrich 2015 に拠る）。外注は、知る人がいなくなると弱みになる |
| Justification and Communal Norms | "most of an individual's knowledge is just more or less shallow understanding … along with a more-or-less precise pointer to expert knowledge (Rabb et al., 2019)" | 個人の知識の多くは、浅い理解と、専門家の知識への指し手（pointer）でできている |

**核の主張（要約）**：人の認知は個人の頭の中で完結せず、共同体に分かれて置かれた知識に頼っている（知識の共同体）。人は、他者の知識を自分のものと取り違えるので、自分の知識を多く見積もる。外注は有利で必要だが、知る人がいなくなれば共同体ごと知識を失う。

### 束 A のこのサイトとのつながり

- 理解負債の読み物の節「誰から借りているのか」（`#cd-put`）は、理解を時間から借りる形と、頼ってくれる人の信用から借りる形を並べている。Hardwig 1985 の定式（A が分かっていると信じる良い理由で、B が p を信じる）は、理解を人から借りる形の、認識論の側の言い方として並べられる。ただし Hardwig は、借りること（依存）を負債とは呼んでいない。合理性の一つの形として書いている。
- 同じ読み物の節「「誰かが分かっているはず」が退くと、どうなるのか」は、知識の貸し手への信頼を「誤りではない、すべてを確かめられない人が知識の中で暮らすための一つの形」と書いている。Hardwig 1985（p.339・p.340）と Sloman ら 2021（外注は有利で必要）は、この見方と同じ向きの原典として置ける。
- 貸し手が退いたあと、という節の問いには、Sloman ら 2021 のイヌイットの例（知る人がいなくなり、外注していた知識ごと失う）が、原典の側の一つの例として並べられる。ただしこれは Henrich 2015 からの孫引きで、Henrich の原典は読んでいない。
- 功と罪に分けるなら（pjdhiro の見立ての語）：功の側に Hardwig 1985（依存は合理的）、Rozenblit & Keil 2002（錯覚は「足りるところで止まる」働きでありうる）、Sloman ら 2021（外注は有利で必要）。罪の側に、Rozenblit & Keil 2002（骨組みだけの理解に気づかない）、Sloman ら 2021（他者の知識を自分のものと取り違える・相手も外注していることも知らない）。罪の側の「取り違え」を主張しているのは Sloman ら 2021（Wilson & Keil 1998 に拠る）で、Rozenblit & Keil 2002 自身は、専門家に任せることと多く見積もることを別のこととして書いている（1. Introduction）。読み物に書くときは、この二つを一つの原典の主張にしない。
- Hardwig 1985 の「理解していないことを知る」（p.345・p.348）は、理解負債の「理解しないまま使う」と近い。ただし Hardwig は、それを認めるか、知る主体を共同体に移すかの二つを、読者に選ばせる形で残している（p.345・p.349）。どちらかを Hardwig の結論として書かない。

---

## 束 B「心理」（pjdhiro の見立て）

### 2. Fonagy & Allison 2014「The role of mentalizing and epistemic trust in the therapeutic relationship」

- 書誌：Fonagy, P., & Allison, E. (2014). The role of mentalizing and epistemic trust in the therapeutic relationship. *Psychotherapy* 51(3), 372–380. DOI https://doi.org/10.1037/a0036505 （Crossref 一致）
- 読んだ写し：https://discovery.ucl.ac.uk/1428567/1/Fonagy_and_Allison_Mentalizing_in_the_therapeutic_relationship_FINAL_180214_template_Applied.pdf （ユニバーシティ・カレッジ・ロンドンの機関リポジトリの著者稿・27 頁。誌面の頁が無いので著者稿の頁で書く）
- 読んだ頁：著者稿 pp.1–12
- 状態：本文照合済（著者稿）
- 重なり：意識とはの記録 `as/evidence/evidence-A12-trust-definition-and-long-motives.md` の「4. 認識の信頼」で、同じ写しを本文照合済にしている（台帳 `as/knowledge/raw/manifest.md` の A12-S10）。この記録では、そこで控えていない知識の伝わり方の所を足して読んだ。

| 頁 | 原文（短い引用） | 要旨 |
|---|---|---|
| 著者稿 p.2 | "epistemic trust (trust in the authenticity and personal relevance of interpersonally transmitted information)" | 認識的信頼：人から人へ伝えられる情報の、本物であることと自分に関わることへの信頼 |
| 著者稿 p.2 | "The very experience of having our subjectivity understood – of being mentalized – is a necessary trigger for us to be able to receive and learn from the social knowledge" | 自分の主観を分かってもらう経験が、社会の知識を受け取って学ぶための引き金になる |
| 著者稿 p.4 | "an individual's willingness to consider new knowledge from another person as trustworthy, generalizable, and relevant to the self" | 認識的信頼の定義（A12 でも控えた） |
| 著者稿 pp.4–5 | "attachment may mediate the reliable transmission of knowledge from one generation to the next" | 愛着が、世代から世代への知識の確かな伝わりを仲立ちするのかもしれない |
| 著者稿 p.5 | "human communication is an evolutionary product of the requirement to transmit cognitively opaque cultural knowledge" | 自然な教え（Csibra & Gergely 2009）の理論の紹介：人の伝え合いは、中身が見通せない文化の知識を伝える必要から進化した |
| 著者稿 p.7 | "encoding the information with the authority but not the person of the communicator" | 明示の合図（ostensive cues）は警戒を解き、情報を、伝えた人の人柄でなく権威とともに覚えさせる |
| 著者稿 p.8 | "an "epistemic superhighway"—an evolutionarily protected mechanism that signals readiness to acquire knowledge" | 認識的信頼は、知識を受け取る用意を開く「認識の高速道路」 |
| 著者稿 p.10 | "the chronic lack of trust that we describe here as epistemic hypervigilance" | 信頼が開かないと、確かめを際限なく求める「認識の過剰な警戒」になる |
| 著者稿 p.10 | "secure attachment is unlikely to be necessary for generating epistemic trust but it may be sufficient to do so" | 安定した愛着は、認識的信頼に必要ではないが、十分かもしれない |

**核の主張（要約）**：人が他者から知識を受け取るには、その情報を信頼でき、一般に当てはまり、自分に関わるものとして受け取る構え（認識的信頼）が要る。それは、人が既定で持つ警戒（認識の警戒）を、愛着や、自分を分かってもらう経験（メンタライジング）が解くことで開く。開かないと、警戒が過剰になり、確かめを求め続けて学べなくなる。理論の段で、著者らはこの多くが確かめを待つと別の論文で書いている（A12 の記録の Fonagy ら 2017）。

**このサイトとのつながり**：

- 人間関係のスキルの読み物の節「知識は、人への信頼に乗って運ばれる」は、この原典がいちばん直に当たる。Fonagy & Allison は、知識が人から人へ伝わるには、受け取る側の信頼の構えが要る、と書く。その構えが、人を分かってもらう経験で開くという主張は、関係のスキルが知識の伝わりの前提になる、という向きで読める。
- 同じ読み物の節「心の守りの動きが、情報の受け取り方を変える」には、認識の過剰な警戒（著者稿 p.10）が、守りの側から情報を受け取れなくなる形として並べられる。
- 同じ読み物の節「関係の足場になる信頼と安心は、一つのものではない」「信頼と安心の上で、理解を借りる」と、心理的安全性の読み物（`pd/knowledge/research/psychological-safety/`）とのつながりは、Claude の見立てで、原典は心理的安全性を論じていない。Fonagy & Allison の場は、子と養育者、患者と治療者の二人の関係で、チームや職場の論ではない。
- 注意：原典の epistemic trust は、Hardwig 1991 の trust（証言する人の人柄への信頼）とは別の文脈の語。Hardwig は哲学の認識論、Fonagy & Allison は発達と臨床の理論。二つを同じ概念として書かない。並べるなら「知識が人を通って伝わるとき、受け取る側の信頼が要る」という一点でだけ並べる。

### 1'. Hardwig 1991「The Role of Trust in Knowledge」（束 A と B の橋）

1985 の論文の続き。束 A（依存のしくみ）と束 B（信頼）をつなぐ原典なので、ここに置く。

- 書誌：Hardwig, J. (1991). The Role of Trust in Knowledge. *The Journal of Philosophy* 88(12), 693–708. DOI https://doi.org/10.2307/2027007 （Crossref は始めの頁 693 だけ。終わりの頁 708 は写しの表紙で確かめた）
- 読んだ写し：https://web.archive.org/web/20150616073635/http://web.utk.edu/~jhardwig/RoleTrust.pdf （1985 と同じ著者のサイトに置かれていた JSTOR の誌面。2015-06-16 の Wayback の記録）。全 17 頁。
- 読んだ頁：pp.693–708（全部。pp.702–706 の Blais のゲーム理論への反論と研究不正の例は、論の筋だけ）
- 状態：本文照合済
- 手元：`pd/knowledge/raw/hardwig-1991-role-of-trust.pdf`（P-081）

| 頁 | 原文（短い引用） | 要旨 |
|---|---|---|
| p.693 | "In most disciplines, those who do not trust cannot know" | 多くの分野で、信頼しない者は知ることができない |
| p.694 | "the trustworthiness of members of epistemic communities is the ultimate foundation for much of our knowledge" | 知識の土台という比喩を使うなら、多くの知識の最後の土台は、認識の共同体の人たちが信頼に値すること |
| p.697 | "Knowing, then, is often not a privileged psychological state. If it is a privileged state at all, it is a privileged social state." | 知ることは、心の状態でなく、社会の状態のことが多い |
| p.699 | "Thus, the blindness of A's knowledge that p" | 証言に頼る知識は、正当化に要る理由を自分が持たない、という意味で盲目 |
| p.700 | "The reliability of A's belief depends on the reliability of B's character." | 受け取る人の信念の確かさは、伝える人の人柄（正直さ・腕・念入りさ・自分の知識を見誤らないこと）の確かさに頼る |
| p.700 | "In short, A must TRUST B … And B must be TRUSTWORTHY" | 受け取る人は信頼し、伝える人は信頼に値しなければならない |
| p.707 | "For the alternative to trust is, often, ignorance." | 信頼を減らすように仕組みを作り直すと、多くは無知になる |
| p.707 | "Trust in one's epistemic colleagues is not, then, a necessary evil. It is a positive value … provided only that this trust is not too often abused." | 同僚への信頼は必要悪ではなく、有限な心の共同体の積極的な価値。ただし濫用が多すぎないかぎり |
| p.708 | "then knowledge depends on morality and epistemology also requires ethics" | 知識が証言する人の道徳的な人柄への信頼に乗るなら、認識論は倫理を要する |

**核の主張（要約）**：チームで行う研究や証明では、誰一人として結論の証拠を全部は持たない。それでも知識だと言うなら、知識は、証言する人の正直さと認識の上の人柄への信頼に乗っている。信頼は知識の欠けでなく土台であり、それを減らそうとすると無知になる。だから知識は倫理に頼る。

**このサイトとのつながり**：読み物の一文「知識は、人への信頼に乗って運ばれる」に、いちばん近い原典の言い方。p.693・p.694・p.707 が、そのまま足場になる。束 A の「借りる」の側からは、信用を借りる形（理解負債の `#cd-put`）で、借りる相手の人柄が損の行き先を決める、という読みに、p.700 が原典の側の言い方を与える。ただし Hardwig の場は科学者の共同体で、顧客や社会への損の移しは論じていない。

---

## 束 C「プロジェクトデザインの組織形成の必要性」（pjdhiro の見立て）

### 3. Wegner 1987（1986）「Transactive Memory: A Contemporary Analysis of the Group Mind」

- 書誌：Wegner, D. M. (1987). Transactive Memory: A Contemporary Analysis of the Group Mind. In B. Mullen & G. R. Goethals (Eds.), *Theories of Group Behavior* (pp. 185–208). New York: Springer. DOI https://doi.org/10.1007/978-1-4612-4634-3_9
  - 年の揺れ：Crossref は 1987（published-print 1987・頁 185–208・Springer New York）。著者の研究室のサイトの文献表は「Wegner, D. M. (1986)… In B. Mullen & G. R. Goethals (Eds.), Theories of group behavior (pp. 185-208). New York: Springer-Verlag.」と 1986 で書く（https://dtg.sites.fas.harvard.edu/DANWEGNER/wjh/tm.htm 、2026-12-08 に確かめた）。写しの頭の頁に年は刷られていない。どちらの年も、同じ本の同じ章を指す。DOI に合わせるなら 1987。編者の名は著者のサイトの文献表だけで確かめた（Crossref に編者の項が無い）。
- 読んだ写し：https://dtg.sites.fas.harvard.edu/DANWEGNER/pub/Wegner%20Transactive%20Memory.pdf （著者のハーバード大学の研究室のサイトの、誌面の走査。昔の置き場 `wjh.harvard.edu/~wegner/pdfs/` から移ったもの）。24 頁、誌面の頁 185–208。走査では、誌面の p.189 と p.190 の順が入れ替わっている。頁は各頁の柱の数で書く。
- 読んだ頁：pp.185–199、206（結び）。pp.199–206 の、組織と集団の思考への当てはめは見出しと筋だけ
- 状態：本文照合済
- 手元：`pd/knowledge/raw/wegner-1987-transactive-memory.pdf`（P-082）

| 頁 | 原文（短い引用） | 要旨 |
|---|---|---|
| p.186 | "A transactive memory system is a set of individual memory systems in combination with the communication that takes place between individuals" | 交換記憶の定義：個人の記憶の仕組みと、その間の伝え合いを合わせたもの（Wegner, Giuliano & Hertel 1985 から） |
| p.189 | "one person has access to information in another's memory by virtue of knowing that the other person is a location for an item" | 他者を「その項目の置き場」として知っていることで、他者の記憶の中の情報に届く |
| p.189 | "this interdependence produces a knowledge-holding system that is larger and more complex than either of the individuals' own memory systems" | この相互の依存が、どの個人の記憶より大きく複雑な、知識を持つ仕組みを生む |
| p.190 | "The transactive memory system, in short, is more than its individual component systems." | 交換記憶の仕組みは、部品である個人の仕組みの和より大きい |
| p.190 | 専門でない人も "is likely to have stored the main locations of information in the group" | 一人ひとりは中身を多く持たなくても、集団の中の情報の主な置き場は覚えている |
| p.192 | "Known experts in a domain are usually held responsible for the encoding." | 知られた専門家が、その分野の情報を受け持つ責任を負う |
| p.197 | "These various advantages … provide the impetus for the formation of many groups that would not even be formed otherwise." | 交換記憶の利点（他者の専門を得る・統合で新しい知識が生まれる・自分が眠っていても他者が処理する）が、それがなければ作られなかったはずの多くの集団を作る動機になる |
| p.197 | "Integration affirms the need to have a group in the first place" | 統合（違う置き場の情報を結んで新しい意味を見つけること）が、そもそも集団を持つ必要を確かめさせる |
| pp.197–198 | "The most obvious source of difficulty is the incomplete specification of paths of knowledge responsibility within the group." | 弱み：誰が何の専門かが決まっていない・専門家から情報が外れる流れの組織・専門が争われる、と情報が落ちる |
| p.206 | "places direct emphasis on the social organization of diversity rather than on the social destruction of diversity" | 結び：交換記憶は、皆が同じことを考える集団の心でなく、違う心を結ぶ社会の組み立てに目を向ける |

**核の主張（要約）**：集団は、全員が同じことを覚えるのでなく、「誰が何を知っているか」を覚え合い、伝え合いで結ぶことで、どの個人より大きな記憶の仕組みになる。その利点は、集団を作る動機にもなる。弱みは、知識の受け持ちの道筋が決まっていないときに情報が落ちること。

**このサイトとのつながり**：

- pjdhiro の見立て（誰が何を知っているかを分け持つことが、組織を作る理由になる）に、いちばん近い原典の文は p.197 の二つ（利点が集団を作る動機になる・統合が集団を持つ必要を確かめさせる）。ただし Wegner の例は主に夫婦・家族で、組織の例（pp.198–206）は、受け持ちの道筋の誤りの例として出る。「プロジェクトを作るには組織が要る」とは書いていない。読み物に置くときは、Wegner の主張は「交換記憶の利点が集団を作る動機を与える」まで、と範囲を守る。
- 概論の「プロジェクトとは」（`pd/knowledge/research/project/READER-project.md`）の節「プロジェクトを、何として見るか」で、組織として見る見方を書くとき、組織がなぜ要るかの一つの原典として置ける。
- 束 A とのつながり：Wegner の「置き場を知っていれば中身を持たなくてよい」（p.189・p.190）は、Sloman ら 2021 の「専門家の知識への指し手（pointer）」と同じ形を、集団の側から見たもの。Wegner は、それが崩れると（受け持ちの道筋の誤り、pp.197–198）情報が落ちる、と書く。理解負債の読み物の「「誰かが分かっているはず」が退くと」の節に、組織の側の例として並べられる。ここをつなぐのは Claude の見立て。

---

## 読めなかったもの・確かめていないこと

- Sloman & Fernbach 2017（本）：未照合（書籍）。本は有料なので使わない。同じ主張は Sloman ら 2021（OA）で読んだ。
- Sloman & Rabb 2016、Rabb, Fernbach & Sloman 2019：未照合（有料）。有料なので使わない。Sloman ら 2021 の引用で中身の向きを知るだけ（二次経由）。
- Wilson & Keil 1998・Henrich 2015・Csibra & Gergely 2009・Corriveau ら 2009：原典の中で引かれているだけで、読んでいない。読み物に書くときは、引いた原典の名を添えて、孫引きと分かるように書く。
- Wegner の章の pp.199–206：本文照合済の範囲に入れていない（筋だけ）。

## 更新の記録

- 2026-12-08：作った。Hardwig 1985・1991、Wegner 1987、Rozenblit & Keil 2002、Sloman ら 2021 を本文で照らし、Fonagy & Allison 2014 は意識とはの A12 の写しを読み直して足した。
