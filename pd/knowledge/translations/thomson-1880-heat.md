# Heat（1880）— 原文と日本語訳

- 原典：William Thomson, "Heat", *The Encyclopædia Britannica: A Dictionary of Arts, Sciences, and General Literature*, 9th ed., vol. XI, Edinburgh: Adam and Charles Black, 1880, pp.554–589。題の下に「By SIR WILLIAM THOMSON.」とある（項の終わりに署名の頭文字は無い）。巻末の寄稿者の一覧にも「HEAT. Sir William Thomson, F.R.S., Professor of …」とある。著者はスコットランドの物理学者（1824–1907・のちの Lord Kelvin）で、このときグラスゴー大学の自然哲学の教授。
- 訳した範囲：項の全文（題・序・§1〜§83・表 I〜X・数学の付録 I〜XVII。212 段・脚注 50）。事典の一つの項なので、本の抜きとせず全文を訳した（`docs/rules/sources.md` §11 の 5）。
- この項を訳したわけ：パースは「進化的な愛」（1893）の注64 で「Thomson, himself, in his article *Heat* in the *Encyclopedia Britannica*, never once mentions the name of Clausius.」と書く（¶58 の、ランキンとクラウジウスが 1850 年に示した熱の力学的理論を、トムソンの手柄とする人々がいる、という文に付けた注。#175 の A43）。
- **クラウジウスの名を全文で確かめた結果**：誌面の画像で全 36 頁を通して見て、名（Clausius）は四か所に出る。パースの「一度も挙げていない」は、字のとおりには当たらない。
  1. p.570 の欄外の注（¶88）：「Called thermodynamic function by Rankine, called entropy by Clausius and subsequent writers.」（ランキンが熱力学関数と呼び、クラウジウスとその後の著者たちがエントロピーと呼んだもの）。
  2. p.579 の §76 の本文（¶138）：「Clausius and Maxwell have given us thermal conductivities of air and other gases, from their splendid development of the kinetic theory, …」（クラウジウスとマクスウェルは、気体の運動論のみごとな展開から、空気その他の気体の熱伝導率を与えた）。
  3. p.586 の表 VIII（熱伝導率・¶165）の典拠の欄：空気・酸素・窒素・一酸化炭素の四行をまとめて「Clausius and Maxwell, according to kinetic theory.」（続く炭酸・水素の行は「Do. do.」で受ける）。
  4. p.586 の表 IX（拡散率・¶166）の左段の典拠の欄：空気から水素までの六行をまとめて同じ一句。
  熱の本性についての考えの歩みと熱の動力学的当量を述べる §8・§9（pp.557–558・¶14〜¶21）には名が無い。そこでトムソンは、熱が運動であることをデーヴィーが 1799 年の著作で示したとし、ランフォードの実験を挙げ、熱の動力学的当量はジュールの実験で定まったと語る（脚注にジュールの論文の一覧）。温度の目盛りを熱力学で定める §33〜§67 では、カルノーの名（¶69 の欄外「Carnot’s thermodynamic …」）とランキンの名は出るが、クラウジウスの名は上の 1 の欄外の注だけである。パースの言い分は、熱の動力学的理論を誰が立てたかを語る所（§8・§9）に名が出ない、という意味でなら当たる。
- 原文：Internet Archive の走査（[`in.ernet.dli.2015.208654`](https://archive.org/details/in.ernet.dli.2015.208654)。Digital Library of India が Rashtrapati Bhavan の図書館の本を走査したもの・A. & C. Black, Edinburgh の刷り）から起こした（2026-11-25・#175）。頁と画像の対応は p = n − 28（p.554＝`page/n582`〜p.589＝`page/n617`）。米国の Charles Scribner's Sons の刷り（[`in.ernet.dli.2015.169347`](https://archive.org/details/in.ernet.dli.2015.169347)）も同じ頁・組・文言であることは、2026-11-18 に出た所と表の頁の画像で確かめてある（パースの対訳の注64 の訳注）。校正の済んだ文字起こしが無いので、OCR の文字（`2015.208654.The-Encyclopaedia_djvu.txt`。崩れが多く、式はほとんど読めない）を下敷きに、読む役（Claude のサブエージェント）が二段組の頁を段ごとに切った画像と一行ずつ照らして起こし訳の案を付け、照らす役が段ごとに照らした。式は照らす役が前後から計算して確かめ、表の数は一つずつ画像と照らした。pp.557–558 と p.575 は、原文を一字ずつ書き出すと API の出力の絞り込みで止められたので、OCR の文字を下書きにして、画像と食い違う所だけを直した。
- 直したのは次のとおり。頁の柱と行末で切れた語のつなぎ（頁をまたいで切れた語は `[p.N]` を挟んで残した）。OCR の文字の誤り。引用符は誌面の形（“ ” ‘ ’）にした。綴り（centre・vapour・connexion・formulæ）と小数点の中黒（272·85）は誌面のまま。斜体は `*…*`。式は HTML のタグ（`<i>`・`<sup>`・`<sub>`）で書いた。独立の行の式は、原文の畳みの中で前後に空の行を置いた。
- 欄外の見出し・注：誌面の外側の余白にある小さな字の見出しと注は、その段の原文の頭に `［欄外：…］` の形で置き、訳の頭にも同じ形で訳を置いた。図（fig. 1〜11）は起こさず、訳注に何の図かを書いた。表は行ごとに原文の行として置き、列を「｜」で区切った。上の行と同じことを示す誌面の印は「,,」に、「Do.」はそのままにした。
- 誌面の誤りと見たもの：原文は誌面のとおりに置き、訳注に「誌面のとおり。計算では〜」の形で書いた。主なもの：§30 の式で E と E′ が入れ替わる（¶63）、§47 の式 (9) の右辺の負の符号の落ち（¶86）、§58 の式 (35) の右辺の終わりの p/Π（計算では 1/Π）と同じ節の表の炭酸の行（M と補正の数が計算と合わない。どちらも ¶101）、§78 の 1/4000 for c（e の誤り）・h/n = 1/17（計算では約 1/11）・式 (6)（¶141・¶142）、表 B の地層の年数（¶154）、数学の付録の式 (1)・(6)・(12)・(15)〜(17)・(19)・(21)・(22)・(26)・(30)・(32)・(33)・(38)（¶170〜¶211）。計算で確かめたのは照らす役で、照らした範囲の外の誤りはありうる。
- **訳は Claude（AI）によるもの。** 2026-11-25 に訳した。既にある日本語訳を見ずに、英語の原文から付けた（#175）。**人の校閲はまだ。** 誤訳がありうる。引用や論拠には原文を使う。訳語は `README.md` の用語集（トムソンの表）でそろえた。`訳注：` の行は Claude の注。トムソンの書く史実と、彼が引く文（デーヴィー・ジュール・ルニョー・テイト・マクスウェル）は、引かれた本とは照らしていない。
- 段の見出しの頁は誌面の頁。段の途中で頁が変わるところは `[p.N]`。脚注は本文の該当の所に `[注N]` を置き、末尾にまとめた。

### ¶1　p.554

> HEAT
>
> BY SIR WILLIAM THOMSON.
>
> *Entered according to Act of Parliament of Canada, in the year* 1880, by WILLIAM THOMSON, Knt., *Glasgow, Scotland, in the office of the Minister of Agriculture.*

熱

ウィリアム・トムソン卿（Sir William Thomson）著

1880 年に、スコットランドのグラスゴーのナイト、ウィリアム・トムソンにより、カナダの議会の法に従って、農務大臣の役所に登録された。

訳注：三行は誌面で二つの段にまたがって中央に置かれた題・著者・登録の断り書き。題と著者名は大きな字、断り書きは小さい斜体（人名と「1880」「Knt.」は立体）。

### ¶2　p.554

> HEAT is a property of matter which first became known to us by one of six very distinct senses.

熱は物質のもつ性質（property of matter）であり、私たちはそれを、はっきり区別される六つの感覚の一つによって初めて知った。

訳注：誌面では最初の「H」が大きな飾り文字で、「EAT」が小さな大文字。

### ¶3　p.554

> § 1. *Sense of Heat.*—The sense of touch, as commonly meant, has two distinct objects—force and heat. If a person stretches out his hand till it meets anything solid, or holds it out while something solid is placed upon it, he experiences a sensation of force. He perceives resistance to the previous motion of his hand in one case, in the other case the necessity of resisting to prevent his hand from being forced downwards; the immediate object of this perception in each case is force.[注1] But there is another very distinct sensation, that of heat or cold, which he may or may not perceive in either of those cases, and which he may also perceive, still by what is commonly called the sense of touch, in other cases even when no sense of force is also experienced. Thus, in the first case, if the solid be a fixed can of warm water, or of iced water, the person perceives a sense of heat or of cold; and, supposing him to have performed the operation with his eyes shut, his mind is informed by the double sense of touch that his hand has met with a hot fixed body or a cold fixed body: in the other case he may perceive that a hot heavy solid, or a cold heavy solid, has been laid upon his hand. But if he dips his hand gently into a can of water, or if he holds it towards a fire, or if he exposes it to a gentle current of air, or waves it about through the air, he perceives heat or cold without any accompanying sense of force.

§ 1. **熱の感覚。**ふつうに言う触覚には、はっきり異なる二つの対象がある。力と熱である。人が手を伸ばして何か固いものに触れるとき、あるいは手を差し出していてその上に何か固いものを置かれるとき、その人は力の感覚を受ける。一方の場合には、それまでの手の動きに対する抵抗を感じ、もう一方の場合には、手が下へ押し下げられないよう抵抗しなければならないことを感じる。どちらの場合も、この知覚のじかの対象は力である。[注1] しかし、これとははっきり異なるもう一つの感覚がある。熱さや冷たさの感覚である。これは上のどちらの場合にも感じることもあれば感じないこともあり、また、ふつう触覚と呼ばれるものによって、力の感覚をまったく伴わないほかの場合にも感じることがある。たとえば一つめの場合に、その固いものが、据え付けられた温かい水の缶や氷水の缶であれば、その人は熱さや冷たさの感覚を受ける。そして目を閉じてこの動作をしたとすれば、その人の心は、触覚の二重の感覚によって、手が熱い据え付けられた物体か冷たい据え付けられた物体に出会ったことを知らされる。もう一つの場合には、熱く重い固体か、冷たく重い固体が手の上に置かれたことを感じるだろう。しかし、手を水の缶にそっと浸すとき、火のほうへ手をかざすとき、ゆるやかな空気の流れに手をさらすとき、あるいは手を空気の中で振り動かすときには、力の感覚をまったく伴わずに、熱さや冷たさを感じる。

訳注：「sense of heat or of cold」の「sense」は「感覚」とした。

### ¶4　p.554

> The earliest scientific thoughts respecting these sensations of heat and cold must have led to the true conclusion that there is some property of external matter on which the sensations depend, and a little advance into the natural philosophy of the subject has suggested and proved that this property is also possessed by the living body, and that the sensation of heat or cold in the hand, in the instances [p.555] referred to above, depends on the change produced in the hand in respect to this property by a change of circumstances which preceded the sensation. We now call heat the property of matter concerned in these sensations, and temperature a certain variable quality of matter varying according to its temporary condition in respect to heat.

熱さと冷たさのこれらの感覚についての最も早い科学的な考えは、外の物質に何かの性質があって、感覚はそれに依っている、という正しい結論に導いたにちがいない。そして、この主題の自然哲学（natural philosophy）に少し踏み込むと、この性質は生きた身体もまた持っていること、また上に挙げた例で [p.555] 手に起こる熱さや冷たさの感覚は、感覚に先立つ周りの状況の変化によって、手の中でこの性質について生じた変化に依っていることが、示唆され、証明された。私たちは今、これらの感覚にかかわる物質の性質を熱と呼び、熱についての一時的な状態に応じて変わる物質のある可変な質（quality）を温度（temperature）と呼ぶ。

### ¶5　p.555

> In the strictest modern scientific language (compare § 3 below) the word heat is used to denote something communicable from one body or piece of matter to another, and temperature a definite variable quality of matter, varying generally in any particular piece of matter when heat is communicated to it or taken from it, varying also as we shall see (§§ 8 and 9 below; also THERMODYNAMICS) in consequence of operations which can take place within the body itself, or which may be performed upon it from without, but which cannot be described as communication of heat to it or drawing off of heat from it.

最も厳密な今日の科学の言葉では（下の § 3 と比べよ）、熱という語は、一つの物体や物質の一片から別のものへ伝えることのできる何かを表すのに使われる。そして温度は、物質の定まった可変な質を表す。温度は、ある一片の物質に熱が伝えられたり、そこから熱が取られたりするとき、一般に変わる。また、あとで見るように（下の §§ 8 と 9、また項目「THERMODYNAMICS（熱力学）」）、物体そのものの内で起こりうる操作や、外から物体に加えられうる操作によっても変わる。ただしそれらの操作は、物体へ熱を伝えることとも、物体から熱を引き出すこととも言い表せない。

訳注：「THERMODYNAMICS」は誌面で小さな大文字の項目名（同じ事典の別の項への参照）。「communicate」は「伝える」とした。

### ¶6　p.555

> ［欄外：Sensible heat and latent heat.］§ 2. *Latent Heat.*—There are exceptional cases in which temperature does not vary in a mass of matter when heat is communicated to it from, or taken from it to, external matter. For instance, when the body is ice at the melting point, heat communicated to it does not raise its temperature; or if the body be water at the freezing point with ever so small a piece of ice in it (see MATTER, PROPERTIES OF), heat taken from it does not cause its temperature to fall; or if the whole mass considered be ice and water well mixed, heat may be either communicated to it or taken from it without altering its temperature; or if the body be water at the boiling point in the open air, heat very slowly communicated to it in however great quantities does not raise its temperature sensibly, but causes it to disappear by evaporation from its surface; or if the body be steam in a cylinder with a little water in the bottom and with a frictionless piston above it for roof (fig. 1), under atmospheric pressure, heat taken from it very slowly does not cool it until the whole steam has become condensed into water, and heat communicated to it very slowly does not warm it until the whole water has become evaporated into steam; or if the body be ice (or frozen water), in place of the liquid water of the last case, and if the pressure on the upper side of the piston, instead of atmospheric pressure of about 1033 grammes per square centimetre (14·7 ℔ per square inch), be anything less than <sup>1</sup>/<sub>30</sub>th of a gramme per square centimetre, the same statement will still apply with “ice” substituted for water. Black’s celebrated doctrine of latent heat is merely the declaration of a class of phenomena of which the preceding illustrations sufficiently indicate the character. Modern mysticism has been much exercised in respect to the terms sensible heat and latent heat, whether in decrying them, or in continuing to use them, but with aggravating haziness, instead of the clear wrongness of the old doctrine. It has become of late years somewhat the fashion to decry the designation of latent heat, because it had been very often stated in language involving the assumption of the materiality of heat.[注2] Now that we know heat to be a mode of motion, and not a material substance, the old “impressive, clear, and wrong” statements regarding latent heat, evolution and absorption of heat by compression, specific heats of bodies and quantities of heat possessed by them, are summarily discarded. But they have not yet been generally enough followed by equally clear and concise statements of what we now know to be the truth. A combination of impressions surviving from the old erroneous notions regarding the nature of heat with imperfectly developed apprehension of the new theory has somewhat liberally perplexed the modern student of thermodynamics with questions unanswerable by theory or experiment, and propositions which escape the merit of being false by having no assignable meaning. There is no occasion to give up either “sensible heat” or “latent heat”; and there is a positive need to retain the term latent heat, because if it were given up a term would be needed to replace it, and it seems impossible to invent a better. Heat given to a substance and warming it is said to be sensible in the substance. Heat given to a substance and not warming it is said to become latent. These designations express with perfect clearness the relation of certain material phenomena to our sensory perception of them. Thus when heat given to a quantity of water warms it, the heat becomes sensible to a hand held in the water. When a basin of warm water and a basin of water and ice are placed side by side, a hand dipped first in one and then in the other perceives the heat. If now the warm water be poured into the basin of ice and water, and stirred for a few seconds of time (unless there is enough of warm water to melt all the ice), the hand perceives no warmth; on the contrary, it perceives that the temperature is the same as it was in the basin of ice and water at the beginning. Thus the heat which was sensible in the basin of warm water has ceased to be sensible in the water that was in that basin, and has not become sensible in the other. It is therefore well said to have become latent.

［欄外：顕熱と潜熱。］§ 2. **潜熱。**物質の塊に外の物質から熱が伝えられても、あるいはそこから外の物質へ熱が取られても、温度が変わらない例外の場合がある。たとえば、物体が融ける点にある氷であれば、伝えられた熱はその温度を上げない。物体が凍る点にある水で、その中にほんの小さな氷のかけらでもあれば（項目「MATTER, PROPERTIES OF（物質の性質）」を見よ）、そこから取られた熱はその温度を下げない。考える塊の全体がよく混ざった氷と水であれば、温度を変えずに熱を伝えることも取ることもできる。物体が大気の中で沸く点にある水であれば、ごくゆっくり伝えられる熱は、どれほど大量でも、その温度を目に見えるほどには上げず、表面からの蒸発によって水を消していく。物体が、底に少しの水があり、屋根として摩擦の無いピストンを上に載せたシリンダーの中の水蒸気であれば（図 1）、大気の圧力のもとで、ごくゆっくり取られる熱は、水蒸気の全部が凝縮して水になるまでそれを冷やさず、ごくゆっくり伝えられる熱は、水の全部が蒸発して水蒸気になるまでそれを温めない。また、物体が前の場合の液体の水の代わりに氷（つまり凍った水）であり、ピストンの上の側の圧力が、1 平方センチメートルあたり約 1033 グラム（1 平方インチあたり 14·7 ポンド）の大気の圧力の代わりに、1 平方センチメートルあたり <sup>1</sup>/<sub>30</sub> グラムより小さいどんな値であっても、水を「氷」に置き換えて同じことが言える。ブラック（Black）の名高い潜熱（latent heat）の説は、上の例がその性格を十分に示している一群の現象を言い表したものにすぎない。今日の神秘主義は、顕熱（sensible heat）と潜熱という語について、それを非難するにせよ使い続けるにせよ、大いに心を砕いてきたが、古い説のはっきりした誤りの代わりに、いらだたしいほどのあいまいさをもってそうしてきた。ここ数年、潜熱という呼び名を非難するのがいくらか流行になっている。それは、潜熱がしばしば熱の物質性（materiality of heat）を前提とする言葉で述べられてきたからである。[注2] 熱が物質的な実体ではなく運動の一つの様式であることを私たちが知った今、潜熱、圧縮による熱の発生と吸収、物体の比熱（specific heat）、物体が持つ熱量（quantity of heat）についての、古い「印象的で、明快で、誤った」言明は、すっかり捨てられた。しかしそれに続いて、今私たちが真実と知っていることを同じくらい明快で簡潔に述べた言明が、まだ十分に広く出されていない。熱の本性についての古い誤った考えから生き残った印象と、新しい理論の不完全にしか育っていない理解とが組み合わさって、今日の熱力学を学ぶ者を、理論でも実験でも答えられない問いや、意味を割り当てられないために偽であるという取り柄さえ免れている命題で、かなりふんだんに悩ませてきた。「顕熱」も「潜熱」も捨てる必要はない。そして潜熱という語は、むしろ残しておく必要がある。もし捨てれば、それに代わる語が要るが、これよりよい語を作り出すことはできそうにないからである。物質に与えられてそれを温める熱は、その物質の中で顕（sensible）であると言う。物質に与えられてそれを温めない熱は、潜（latent）になると言う。これらの呼び名は、ある物質の現象と、それについての私たちの感覚による知覚との関係を、まったく明快に言い表す。たとえば、ある量の水に与えられた熱がそれを温めるとき、その熱は水の中に入れた手に感じられる（sensible）ものになる。温かい水の鉢と、水と氷の鉢を並べて置くと、手をまず一方に、次にもう一方に浸せば、その熱を感じる。いま温かい水を氷と水の鉢に注ぎ、数秒のあいだかき混ぜると（温かい水が氷を全部融かすほど多くない限り）、手は温かさを感じない。それどころか、温度は始めに氷と水の鉢にあったときと同じだと感じる。こうして、温かい水の鉢で感じられた熱は、その鉢にあった水の中でもう感じられなくなり、もう一方の中でも感じられるものにはなっていない。だから、それは潜になった、と言うのがふさわしいのである。

訳注：欄外の見出しは、誌面では右段の「There is no occasion to give up either “sensible heat” or」の行の脇にある。誌面のこの段の途中（左段の下）に図 1 がある（底に水を入れ、上にピストンを載せたシリンダーの断面の図。下に「Fig. 1.」）。「℔」はポンドの記号で、誌面のとおり。「<sup>1</sup>/<sub>30</sub>th」は誌面で小さい分数「1/30」に「th」が続く形。「MATTER, PROPERTIES OF」は小さな大文字の項目名。「sensible」は「顕（感じられる）」とし、熱の名としては「顕熱」とした。「Modern mysticism」は「今日の神秘主義」としたが、「近ごろの神秘めかした論じ方」とも訳せる。

### ¶7　p.555

> CALORIMETRY.

熱量測定

訳注：中央に立つ節の見出し（小さな大文字）。「calorimetry」は「熱量測定」とした。

### ¶8　p.555

> § 3. *Calorimetry by Latent Heat.*—The doctrine of latent heat leads us very smoothly to a most important measurement in thermal science, the measurement of quantities of this wonderful property of matter which we call heat; and this without our knowing anything of what the nature of heat is,—whether it be a subtle elastic fluid, or a state of motion, or possibly some modification of matter related to action of force. Without, in the first place, admitting into our minds any definite idea as to the nature of heat, we may agree to measure quantities of heat by quantities of ice melted into water without change of temperature. Thus if a kilogramme of ice is melted by a large quantity of water at a lukewarm temperature, or by a comparatively small quantity of very hot water, the same quantity of heat has certainly gone from the warm water to the ice in each case, supposing that the result in each case is the ice and warm water left all in a state of ice-cold water. The measurement of quantities of heat, whether thus by the melting of ice, or by any other means, received the name of “Calorimetry,” when the essence of heat was supposed to be a fluid, and this fluid called caloric. The name calorimetry is still by general consent retained to designate measurement of quantities of heat, as distinguished from thermometry, or [p.556] the measurement of temperature (§§ 10–67). As long as the truth or falsity of the materialistic hypothesis seemed an open question, the word caloric was held to imply the materiality of heat. Thus Davy, after discussing some of the fundamental dogmas of the “Calorists,” as he called them, and describing his own experiments, which proved beyond all doubt the falsity of their fundamental hypothesis that heat is matter, varied the statement of his conclusion by saying, “or caloric does not exist.” While accepting Davy’s conclusion, however, we need not accept this way of stating it; and as most of our best modern writers still use the word calorimetry, and as French writers have, in comparatively recent times, introduced the word “calorie” to designate a unit quantity of heat, it is decidedly convenient still to retain the name caloric to denote definitely the measurable essence of heat. This is convenient scientifically as tending to give precision to language and ideas respecting the two classes of measurement, calorimetry and thermometry; and it has the advantage of leaving the more popular word heat available for that somewhat lax general usage, from which we cannot altogether displace it, in which it may sometimes mean high temperature, as when we speak of great heat, or summer heat, or blood heat, sometimes a measurable quantity of heat, as in the term latent heat, and sometimes a branch of study or science dealing with the transference of heat by conduction and radiation, as in the title of Fourier’s great work *Théorie analytique de la Chaleur*, or the whole province of science concerned with heat, including calorimetry and thermometry, and conduction and radiation of heat, and generation of heat, and dynamical relations of heat, as in English titles of separate books such as Dixon’s, Balfour Stewart’s, and Maxwell’s, or of chapters or divisions of larger treatises, such as even the present article.

§ 3. **潜熱による熱量測定。**潜熱の説は、私たちをごくなめらかに、熱の科学で最も大切な測定の一つへ導く。私たちが熱と呼ぶ、物質のこの驚くべき性質の量の測定である。しかもそれは、熱の本性が何であるか、つまりそれが微細な弾性のある流体なのか、運動の状態なのか、あるいは力のはたらきにかかわる物質の何かの変容なのかを、何も知らずにできる。まず熱の本性について何の定まった考えも心に入れずに、熱量を、温度を変えずに水へと融けた氷の量で測ることに取り決めてよい。たとえば 1 キログラムの氷が、ぬるい温度の大量の水によって融かされても、比べて少ない量のとても熱い水によって融かされても、どちらの場合も結果として氷と温かい水が残らず氷のように冷たい水の状態になったとすれば、どちらの場合にも、確かに同じ熱量が温かい水から氷へ移ったのである。熱量の測定は、このように氷を融かすことによるにせよ、ほかの手段によるにせよ、熱の本質が流体であると考えられ、その流体が熱素（caloric）と呼ばれていたときに、「熱量測定（Calorimetry）」という名を受けた。熱量測定という名は、今も広く一致して、温度測定（thermometry）、すなわち [p.556] 温度の測定（§§ 10–67）と区別して、熱量の測定を表すのに残されている。物質説の仮説（materialistic hypothesis）が正しいか誤りかが決着していない問いと見えていたあいだは、熱素という語は熱の物質性を含むものとされていた。そこでデーヴィ（Davy）は、彼が「熱素論者（Calorists）」と呼んだ人々の根本の教えのいくつかを論じ、熱は物質であるという彼らの根本の仮説が誤りであることを疑いなく証明した自分の実験を述べたあとで、結論の言い方を変えて、「すなわち熱素は存在しない」と言った。しかし、デーヴィの結論を受け入れても、この言い方まで受け入れる必要はない。今日の最もすぐれた書き手の大半がまだ熱量測定という語を使っており、またフランスの書き手が比較的最近、熱の単位量を表すために「カロリー（calorie）」という語を取り入れたので、熱素という名を、熱の測ることのできる本質をはっきり表すものとして残しておくことは、たしかに便利である。これは、熱量測定と温度測定という二つの種類の測定についての言葉と考えを精密にする助けになるので、科学のうえで便利である。また、より通俗的な熱という語を、あのいくぶんゆるい一般の用法のために空けておけるという利点もある。その用法から熱という語をすっかり追い出すことはできない。その用法では、熱は、ときに高い温度を意味する。ひどい熱さ（great heat）、夏の暑さ（summer heat）、血の温かさ（blood heat）と言うときがそうである。ときに測ることのできる熱量を意味する。潜熱という語がそうである。ときに伝導と放射による熱の移動を扱う研究や科学の一分野を意味する。フーリエ（Fourier）の大著『熱の解析的理論（*Théorie analytique de la Chaleur*）』の題がそうである。あるいは、熱量測定と温度測定、熱の伝導と放射、熱の発生、熱の動力学的な関係を含む、熱にかかわる科学の領域の全体を意味する。ディクソン（Dixon）、バルフォア・スチュアート（Balfour Stewart）、マクスウェル（Maxwell）のものなど、独立した本の英語の題や、より大きな論著の章や部の題、それにこの項そのものの題でさえ、そうである。

訳注：「or caloric does not exist」の「or」は「言い換えれば」の意にとり「すなわち」とした。「materialistic hypothesis」は「物質説の仮説」としたが、「熱を物質とみる仮説」とも訳せる。「great heat, or summer heat, or blood heat」は、どれも英語では heat の語を使う例として挙げられている。

### ¶9　p.556

> ［欄外：Laplace and Lavoisier’s ice-calorimeter.］［欄外：Bunsen’s ice-calorimeter.］§ 4. *Calorimetry by Melting of Ice.*—Calorimetry was first practised by means of the melting of ice as explained above, and the first thermal unit, or unit quantity of heat, or “calorie,” although not then called calorie, was the quantity of heat required to melt unit weight of ice. This, for example, is the unit on which Fourier founds his reckoning illustratively when he explains the fundamental principles of his theory of the conduction of heat. Ice seems to have been first used for calorimetry by Wilcke, a Swede. For the systematic application of this method for the measurement of quantities of heat in various physical inquiries Laplace and Lavoisier constructed an instrument, the first to which the name of calorimeter was applied, and described it in the memoirs of the French Academy of Sciences for 1780.[注3] Though in the hands of Laplace and Lavoisier it gave good results, it had a great inconvenience, which with less careful and less scientific experimenters might lead to great inaccuracies, on account of the water adhering by capillary attraction to the broken ice, instead of draining away from it completely and showing exactly how much ice had been melted. To avoid this evil Sir John Herschel suggested that, instead of draining away the water from the ice, the water and ice should all be kept together, and the whole bulk measured. The diminution of bulk of the whole thus gives an accurate measurement of the quantity of ice melted, because ice melting into water comes to occupy just 91·675 per cent. of its original volume. This suggestion is admirably carried out by Bunsen[注4] in his ice-calorimeter, an instrument possessing also other novel features of remarkable beauty and scientific interest. It is particularly valuable for the measurement of small quantities of heat. Its inventor, for example, by means of it succeeded in making satisfactory determinations of the specific heats of some of those rarer metals, such as indium, of which only a few grammes have been obtained

［欄外：ラプラスとラヴォアジエの氷熱量計。］［欄外：ブンゼンの氷熱量計。］§ 4. **氷を融かすことによる熱量測定。**熱量測定は、上に説明したように、はじめ氷を融かすことによって行われた。そして最初の熱の単位（thermal unit）、すなわち熱の単位量、あるいは「カロリー」は、当時はまだカロリーと呼ばれていなかったが、単位重さの氷を融かすのに要る熱量であった。たとえばフーリエが、熱の伝導の理論の根本の原理を説明するとき、例として計算の土台に置いているのはこの単位である。氷を熱量測定に初めて使ったのは、スウェーデン人のヴィルケ（Wilcke）であったようである。さまざまな物理の研究で熱量を測るためにこの方法を系統立てて当てはめようと、ラプラス（Laplace）とラヴォアジエ（Lavoisier）は一つの器具を作った。熱量計（calorimeter）という名が当てられた最初のものであり、二人はそれを 1780 年のフランス科学アカデミーの紀要に記した。[注3] ラプラスとラヴォアジエの手ではよい結果を出したが、この器具には大きな不便があった。水が毛管引力（capillary attraction）によって砕いた氷にくっつき、氷からすっかり流れ出て、どれだけの氷が融けたかを正しく示すことをしないためである。そのため、注意の足りない、科学の心得の足りない実験者が使えば、大きな不正確さにつながりかねなかった。この難を避けるため、ジョン・ハーシェル卿（Sir John Herschel）は、水を氷から流し出すのでなく、水と氷を全部いっしょにしておき、全体のかさを測ることを提案した。そうすれば全体のかさの減りが、融けた氷の量の正確な測りを与える。氷は融けて水になると、もとの体積のちょうど 91·675 パーセントを占めるようになるからである。この提案は、ブンゼン（Bunsen）[注4] がその氷熱量計で見事に実現した。この器具は、ほかにも、目を見張るほど美しく科学のうえで興味深い新しい特徴を持っている。とりわけ少ない熱量を測るのに役に立つ。たとえば考案者自身が、これを使って、インジウムのように数グラムしか得られていない、あのまれな金属のいくつかの比熱を満足のいくように定めることに成功した

訳注：二つの欄外の見出しは、誌面ではそれぞれ「Laplace and Lavoisier constructed…」の行と「Bunsen in his ice-calorimeter…」の行の脇にある。段の終わり「obtained」のあとに句点が無いのは誌面のとおり（句点の脱けと見える）。「91·675」の「·」は誌面の小数点（中黒の高さの点）で、そのまま置いた。

### ¶10　p.556

> § 5. *Calorimetry by the Evaporation of Water.*—By another application of Black’s doctrine of latent heat, the evaporation of water may be used for calorimetry with great advantage in many scientific investigations. It is used generally in engineering practice, particularly for testing the heating power of different qualities of coal and the economy of various forms of furnaces. The thermal unit, which presents itself naturally in this system, is the quantity of heat required to evaporate unit weight of water when the pressure of the atmosphere as measured by the barometer is of some conventional standard amount, such as that called one atmosphere, or one atmo, being that for which the barometer, with its mercury column at zero centigrade (or the temperature at which ice melts), stands at 76 centimetres in the latitude of Paris, 48° 50′,[注5] or at
>
> 76 × (1 + ·00531 sin <sup>2</sup>48°50′)/(1 + ·00531 sin <sup>2</sup><i>l</i>)
>
> in any latitude <i>l</i>. This thermal unit (see THERMODYNAMICS) is, according to Regnault’s observations, equal to 6·8 times the ice-calorimetric unit.

§ 5. **水の蒸発による熱量測定。**ブラックの潜熱の説のもう一つの当てはめとして、水の蒸発を熱量測定に使うことができ、多くの科学の研究でたいへん有利である。工学の実地では一般に使われており、とくにさまざまな品質の石炭の加熱力や、さまざまな形の炉の経済性を試すのに使われる。この方式で自然に現れる熱の単位は、気圧計で測った大気の圧力が、ある取り決めた標準の値であるときに、単位重さの水を蒸発させるのに要る熱量である。その標準の値とは、たとえば 1 気圧（one atmosphere）、あるいは 1 アトモ（one atmo）と呼ばれるもので、水銀柱が摂氏 0 度（つまり氷が融ける温度）にあるとき、気圧計がパリの緯度 48° 50′ で 76 センチメートルを指す圧力である。[注5] あるいは、任意の緯度 <i>l</i> で

76 × (1 + ·00531 sin <sup>2</sup>48°50′)/(1 + ·00531 sin <sup>2</sup><i>l</i>)

センチメートルを指す圧力である。この熱の単位は（項目「THERMODYNAMICS」を見よ）、ルニョー（Regnault）の観測によれば、氷熱量計の単位の 6·8 倍に等しい。

訳注：式は誌面で中央の一行に分数の形で置かれ、「76 ×」のあとに、分子「(1 + ·00531 sin <sup>2</sup>48°50′)」・分母「1 + ·00531 sin <sup>2</sup><i>l</i>」の分数が続く。「sin <sup>2</sup>」は sin の二乗の意。「·00531」は誌面の書き方（0.00531）。「atmo」は誌面のとおりの語で、「アトモ」と音で写した。

### ¶11　p.556

> § 6. *Thermometric Calorimetry.*—The most prevalent mode of calorimetry in scientific investigation has been hitherto, however, neither that by the melting of ice, nor that by evaporation of water, nor indeed anything founded on the doctrine of latent heat at all. It has been founded on the elevation of temperature produced in water by the communication to it of the heat to be measured; and, for the sake of distinction from calorimetry by latent heat or otherwise, it may be called thermometric calorimetry. We can only consider it now in anticipation, as we have not yet reached the foundation of any thermometric scale; but even now we can see that, if in any way we fix upon any two particular determinate temperatures, the quantity of water warmed from the lower to the higher of them by the heat to be measured is a perfectly definite measure for the quantity of this heat. The two temperatures chosen for thermometric calorimetry are those marked 0° and 1° on the centigrade scale. The first of these we can understand at present, being the temperature at which ice melts under ordinary atmospheric pressure. The second is fully defined in §§ 35, 37, 51, 67. The quantity of heat required to raise unit mass of water (1 kilogramme, or 1 gramme, or 1 milligramme, or 1 ℔, as the case may be) from zero to 1° C. is called the thermal unit centigrade, and sometimes, especially by French writers, the “calorie.”

§ 6. **温度計による熱量測定。**しかし、これまで科学の研究で最も広く行われてきた熱量測定のやり方は、氷を融かすものでも、水を蒸発させるものでもなく、そもそも潜熱の説にもとづくものでもまったくなかった。それは、測ろうとする熱を水に伝えることで水に生じる温度の上がりにもとづいてきた。潜熱によるものやほかのものによる熱量測定と区別するために、これを温度計による熱量測定（thermometric calorimetry）と呼んでよい。私たちはまだどんな温度の目盛り（thermometric scale）の土台にも達していないので、今はこれを先取りして考えることしかできない。しかし今でも、何かのやり方で二つの特定の定まった温度を決めれば、測ろうとする熱によってそのうちの低いほうから高いほうまで温められる水の量が、この熱の量のまったく定まった測りになることはわかる。温度計による熱量測定のために選ばれる二つの温度は、摂氏の目盛りで 0° と 1° と記される温度である。一つめは、ふつうの大気の圧力のもとで氷が融ける温度であるから、今でも理解できる。二つめは §§ 35, 37, 51, 67 で十分に定める。単位質量の水（場合に応じて 1 キログラム、1 グラム、1 ミリグラム、あるいは 1 ポンド）を 0 度から 1° C. まで上げるのに要る熱量を、摂氏の熱の単位（thermal unit centigrade）と呼び、ときに、とくにフランスの書き手は「カロリー」と呼ぶ。

訳注：「℔」はポンドの記号で、誌面のとおり。「centigrade」は「摂氏」とした。

### ¶12　p.556

> § 7. *Comparison of Calorimetric Units.*—Observations by Prevostaye and Desains, and by Regnault, on the latent heat of fusion of ice, show it to be 79·25 thermal units centigrade, a result differing but little from Black’s original determination, which made it 142 thermal units Fahr.,—this being equal to 78·9 thermal units centigrade. Thus if one kilogramme of ice be put into 79¼ kilogrammes of water at 1° C., and left till the whole is melted (the process may be accelerated by not too violent stirring, § 9), the result will be 80¼ kilogrammes of water at 0° C.

§ 7. **熱量測定の単位の比べ。**プレヴォステ（Prevostaye）とデゼーン（Desains）による観測、およびルニョーによる観測は、氷の融解の潜熱が摂氏の熱の単位で 79·25 であることを示している。これは、ブラックの最初の決定とほとんど違わない。ブラックはそれを華氏の熱の単位で 142 とし、これは摂氏の熱の単位で 78·9 に等しい。したがって、1 キログラムの氷を 1° C. の水 79¼ キログラムの中に入れ、全部が融けるまで置いておくと（この過程は、激しすぎないかき混ぜで速めることができる。§ 9）、結果は 0° C. の水 80¼ キログラムになる。

訳注：「Fahr.」は Fahrenheit の略で「華氏」とした。人名「Prevostaye」は誌面のとおり。

### ¶13　p.556

> Regnault’s experiments on the latent heat of steam show that the quantity of heat required to convert into steam unit [p.557] mass of water at the boiling temperature, under standard atmospheric pressure (§ 5), is 536½ thermal units centigrade. This number, which is no doubt very accurate, differs but little from Watt’s final result, 960 thermal units Fahr. (equal to 533·3 thermal units centigrade), obtained by him, in a repetition in 1781 of experiments which he had commenced in 1765 at the invitation of Black, whose pupil he was.

水蒸気の潜熱についてのルニョーの実験は、標準の大気の圧力のもとで（§ 5）、沸く温度にある単位 [p.557] 質量の水を水蒸気に変えるのに要る熱量が、摂氏の熱の単位で 536½ であることを示している。この数は疑いなくきわめて正確であり、ワット（Watt）の最後の結果、華氏の熱の単位で 960（摂氏の熱の単位で 533·3 に等しい）とほとんど違わない。ワットはこの結果を、1765 年にブラックの誘いで始めた実験を 1781 年にくり返して得た。ワットはブラックの弟子であった。

### ¶14　p.557

> § 8. *Preliminary regarding the Nature of Heat.*—*Dynamical Calorimetry.*—From the dawn of science till the close of last century two rival hypotheses had been entertained regarding the nature of heat, each with more or less of plausibility, but neither on any sure experimental basis :—one that heat consisted of a subtle elastic fluid permeating through the pores or interstices among the particles of matter, like water in a sponge ; the other that it was an intestine commotion among the particles or molecules of matter. In the year 1799 Davy, in his first published work entitled *An Essay on Heat, Light, and Combinations of Light,*[注6] conclusively overthrew the former of these hypotheses, and gave good reason for accepting as true the latter, by his celebrated experiment of converting ice into water by rubbing two pieces of ice together, without communicating any heat from surrounding matter. A few years earlier Rumford had been led to the same conclusion, and had given very convincing evidence of it in his observation of the great amount of heat produced in the process of boring cannon in the military arsenal at Munich, and the experimental investigation on the excitation of heat by friction[注7] with which he followed up that observation. He had not, however, given a perfect logical demonstration of his conclusion, nor even quite a complete experimental basis on which it could be established with absolute certainty. According to the materialistic doctrine it would have been held that the heat excited by the friction was not *generated,*[注8] but was *produced,* squeezed out, or let flow out like honey from a broken honeycomb, from those parts of the solid which were cut or broken into small fragments, or rubbed to powder in the frictional process. If this were true, the very small fragments or powder would contain much less heat in them than an equal mass of continuous solid of the same substance as theirs. But unhappily the caloristic doctrine, besides its fundamental hypothesis, which we now know to be wrong, had given an absurd and illogical test for quantity of heat in a body, of which a not altogether innocuous influence still survives in our modern name “specific heat”; and Rumford actually, in trying to disprove the materialistic doctrine, was baffled by this sophism. That is to say, he measured the specific heat or “capacity for heat” of the powder, and he found that the powder took as much heat to warm it to a certain degree as did an equal mass of the continuous solid, and from this he concluded that the powder did not contain less heat than the continuous solid at the same temperature. This conclusion is so obviously unwarranted by the premises that it is difficult to imagine how Rumford could have for a moment put forward the “capacity for heat” experiment as proving it, or could have rested in the conclusion without a real proof, or at least the suggestion of a real proof. All that Rumford’s *argument* proved was that the fundamental hypothesis of the “calorists” and their other altogether gratuitous doctrine of equality of “specific heat” as a test for equality of whole quantities of heat in matter could not be both true ; and any one not inclined to give up the materialistic hypothesis might have cheerfully abandoned the minor doctrine, and remained unmoved by Rumford’s argument. If Rumford had but melted a quantity of the powder (or dissolved it in an acid), and compared the heat which it took with that taken by an equal weight of the continuous solid, he would have had no difficulty in proving that the enormous quantity of heat which he had found to be excited by the friction had not been squeezed, or rubbed, or pounded, out of the solid matter, but was really brought into existence, and therefore could not be a material substance. He might even, without experiment, have pointed out that, if the materialistic doctrine were true, it would follow that sufficiently long-continued pounding of any solid substance by pestle and mortar, whether by hand or by aid of machinery, would convert it into a marvellous powder possessing one or other of two properties about equally marvellous. Either the smallest quantity of it thrown into an acid would constitute a freezing mixture of unlimited intensity,—the longer it had been pounded, the more intense would be its frigorific effect on being dissolved,—or the powder would be incapable of being warmed by friction, because it had already parted with all the heat which friction could rub out of it. The real effect of Rumford’s argument seems to have been to salve the intellectual consciences of those who were not inclined to give up the materialistic doctrine, and to save them from the trouble of reading through Rumford’s paper and thinking for themselves, by which they would have seen that his philosophy was better than his logic, and would inevitably have been forced to agree with him in his conclusion. It is remarkable that Davy’s logic, too, was at fault, and on just the same point as Rumford’s, but with even more transparently logical fallaciousness, because his argument is put in a more definitely logical form.

§ 8. **熱の本性についての予備——動力学的な熱量測定（Dynamical Calorimetry）。**科学の夜明けから前世紀の終わりまで、熱の本性については二つの対立する仮説が抱かれてきた。どちらももっともらしさの程度はそれぞれにあったが、どちらも確かな実験の土台をもってはいなかった。一つは、熱は微細な弾性のある流体であって、海綿の中の水のように、物質の粒子のあいだの孔やすき間に染みわたっている、とするものである。もう一つは、熱は物質の粒子あるいは分子のあいだの内部の動揺（intestine commotion）である、とするものである。1799 年にデーヴィー（Davy）は、最初に公刊した著作『熱、光、および光の結合についての試論』（*An Essay on Heat, Light, and Combinations of Light*）[注6]において、前者の仮説を決定的に覆し、後者を真として受け入れるべき十分な理由を与えた。それは、周りの物質から熱を一切伝えることなく、二つの氷の塊をこすり合わせて氷を水に変えるという、名高い実験によってであった。その数年前、ランフォード（Rumford）も同じ結論に導かれており、ミュンヘンの軍の工廠で大砲の砲身をくり抜く工程で生じる多量の熱を観察し、その観察に続けて行った摩擦による熱の発生についての実験的研究[注7]によって、その結論の非常に説得力のある証拠を与えていた。しかし彼は、その結論の完全な論理的証明を与えてはいなかったし、絶対の確かさでそれを立てられるほど完全な実験の土台さえ与えてはいなかった。物質説（materialistic doctrine）に従えば、摩擦によって引き起こされた熱は*生成された*（generated）[注8]のではなく、摩擦の過程で切られたり小さなかけらに砕かれたり粉にすりつぶされたりした固体の部分から、*取り出された*（produced）、すなわち、しぼり出され、あるいは壊れた蜂の巣から蜜が流れ出るように流れ出させられたのだ、と考えられたであろう。もしこれが正しいなら、ごく小さなかけらや粉は、同じ物質でできた、切れ目のない固体の等しい質量よりも、ずっと少ない熱しか内に含まないはずである。ところが不幸にも、熱素説（caloristic doctrine）は、今では誤りであると分かっているその根本の仮説に加えて、物体の中の熱量を測る、ばかげた非論理的な目安を与えていた。その、まったく無害とは言えない影響は、今日の「比熱」（specific heat）という名にいまも残っている。そしてランフォードは、物質説を否定しようとして、実際にこの詭弁に阻まれたのである。すなわち彼は、粉の比熱、つまり「熱を容れる容量」（capacity for heat）を測り、粉をある度数だけ温めるのに、切れ目のない固体の等しい質量と同じだけの熱がいることを見いだした。そしてこのことから、粉は同じ温度の切れ目のない固体よりも少ない熱を含んではいない、と結論した。この結論は前提からまったく導かれないことが明らかであるから、ランフォードが一瞬でも「熱を容れる容量」の実験をその証明として持ち出しえたこと、あるいは本当の証明なしに、少なくとも本当の証明の示唆さえなしに、その結論に安んじていられたことは、想像しがたい。ランフォードの*議論*（argument）が証明したのは、「熱素論者」（calorists）の根本の仮説と、物質の中の熱の全量が等しいことの目安として「比熱」が等しいことを用いる、彼らのもう一つのまったく根拠のない説とが、両方とも真ではありえない、ということだけであった。そして、物質の仮説を捨てる気のない者なら誰でも、小さいほうの説を喜んで捨て、ランフォードの議論に動かされずにいられたであろう。もしランフォードが、粉のある量を融かして（あるいは酸に溶かして）、それに要する熱を、切れ目のない固体の等しい重さに要する熱と比べてさえいたなら、摩擦によって引き起こされると彼が見いだした莫大な量の熱は、固体の物質からしぼり出されたり、こすり出されたり、たたき出されたりしたのではなく、本当に新たに生じたものであり、したがって物質的な実体ではありえない、ということを、難なく証明できたであろう。彼は実験をしなくても、次のことを指摘することさえできたであろう。もし物質説が正しいなら、どんな固体の物質でも、手によってであれ機械の助けによってであれ、乳棒と乳鉢で十分に長くたたき続ければ、それは驚くべき粉に変わり、ほぼ同じくらい驚くべき二つの性質のどちらかをもつことになる、と。すなわち、その粉のごく少量を酸に投げ入れただけで、限りなく強い寒剤（freezing mixture）ができる——長くたたいたものほど、溶かしたときに冷やす効果が強くなる——か、あるいは、その粉は摩擦がこすり出しうる熱をすでにすべて手放してしまっているので、摩擦によって温めることができない、かのどちらかである。ランフォードの議論が実際にもたらした効果は、物質説を捨てる気のない人々の知的な良心をなだめ、ランフォードの論文を読み通して自分で考える手間から彼らを救ったことであったように見える。もし読み通して考えていれば、彼らは、ランフォードの哲学がその論理よりもすぐれていたことに気づき、否応なくその結論に同意させられたであろう。注目すべきことに、デーヴィーの論理もまた誤っており、しかもランフォードとまさに同じ点で誤っていた。ただしデーヴィーの議論はいっそうはっきりと論理の形に置かれているので、その論理の誤りはいっそう見えすいている。

### ¶15　p.557

> “Let heat be considered as matter, and let it be granted that the temperature of bodies cannot be increased unless their capacities are diminished from some cause, or heat added to them from some bodies in contact” ! !
>
> \*　\*　\*　\*　\*　\*　\*　\*

「熱を物質と考え、物体の温度は、その容量（capacities）が何かの原因で減るか、接している何かの物体から熱が加えられるかしなければ、上がりえない、と認めよう」！！

\*　\*　\*　\*　\*　\*　\*　\*

訳注：「！！」は誌面のとおり（引用のあとに著者が付けたもの）。星印の行は、誌面で引用の中略を示す行である。

### ¶16　p.557

> “*Experiment II.*—I procured two parallelepipedons of ice,[注9] of the temperature of 29°, 6 inches long, 2 wide, and ⅔ of an inch thick ; they were fastened by wires to two bars of iron. By a peculiar mechanism their surfaces were placed in contact and kept in a continued and violent friction for some minutes. They were almost entirely converted into water, which water was collected and its temperature ascertained to be 35° after remaining in an atmosphere of a lower temperature for some minutes. The fusion took place only at the plane of contact of the two pieces of ice, and no bodies were in friction but ice. From this experiment it is evident that ice by friction is converted into water, and, according to the supposition, its capacity is diminished ; but it is a well-known fact that the capacity of water for heat is much greater than that of ice, and ice must have an absolute quantity of heat added to it before it can be converted into water. Friction consequently does not diminish the capacities of bodies for heat.”—Davy’s *Essay on Heat, Light, and Combinations of Light,* pp. 10–12.

「**実験 II**。——私は、温度 29°、長さ 6 インチ、幅 2 インチ、厚さ ⅔ インチの、氷の平行六面体を二つ用意した[注9]。それらは針金で二本の鉄の棒に留めた。ある特別な仕掛けによって、それらの表面を接触させ、数分間、絶え間なく激しくこすり合わせた。それらはほとんどすべて水に変わり、その水を集め、それより低い温度の空気の中に数分置いたのちにその温度を確かめると、35° であった。融解は二つの氷の接触する面でだけ起こり、氷のほかには何も摩擦し合ってはいなかった。この実験から、氷は摩擦によって水に変わること、そして、仮定によれば、その容量は減るはずであることが明らかである。しかし、水の熱に対する容量は氷のそれよりずっと大きいこと、また氷は水に変わる前にある絶対量の熱を加えられなければならないことは、よく知られた事実である。したがって、摩擦は物体の熱に対する容量を減らさない。」——デーヴィー『熱、光、および光の結合についての試論』、10–12 頁。

訳注：温度は華氏（29° は氷点の少し下、35° は少し上）。parallelepipedons は「平行六面体」と訳した。capacity（capacities）は、ここでは熱素説の言う「熱を容れる容量」の意で「容量」とした。

### ¶17　p.557

> [Delete from “and, according to the supposition,” to “greater than that of ice” inclusive ; and delete the lame and impotent conclusion stated in the last eleven words. The residue constitutes an unanswerable demonstration of Davy’s negative proposition that heat is not matter.]

［「and, according to the supposition,」から「greater than that of ice」までを、その両端を含めて削れ。また、最後の十一語で述べられている、力のない、役に立たない結論を削れ。残りは、熱は物質ではないというデーヴィーの否定の命題の、反論の余地のない証明となる。］

訳注：削る範囲は前の段の「そして、仮定によれば、その容量は減るはずであること」から「氷のそれよりずっと大きいこと」まで、「最後の十一語」は原文の「Friction consequently does not diminish the capacities of bodies for heat」（訳では「したがって、摩擦は物体の熱に対する容量を減らさない」）に当たる。the lame and impotent conclusion は「力のない、役に立たない結論」と訳した。

### ¶18　p.557

> § 9. *Joule’s Dynamical Equivalent of Heat.*—It is remarkable that, while Davy’s experiment alone sufficed to overthrow the hypothesis that heat is matter, and Rumford’s, with the addition of just a little consideration of its relations to possibilities or probabilities of inevitable alternatives, did the same, fifty years passed before the scientific world became converted to their conclusion,—a remarkable instance of the tremendous efficiency of bad logic in confounding public opinion and obstructing true philosophic thought. [p.558] Joule’s great experiments from 1840 to 1849,[注10] creating new provinces of science in the thermodynamics of electricity, and magnetism, and electro-chemistry, recalled attention to Davy and Rumford’s doctrine regarding the nature of heat, and supplied several fresh proofs, each like Davy’s absolutely in itself complete and cogent, that heat is not a material substance, and each advancing with exact dynamical measurement on the way pointed out by Rumford in his measurement of the quantity of heat generated in a certain time by the action of two horses not urged to overwork themselves. The full conversion of the scientific world to the kinetic theory of heat took place about the middle of this century, and was no doubt an immediate consequence of Joule’s work, although Rumford and Davy’s demonstrative experiments, and the ingenious and penetrating speculations of Mohr, and Séguin, and Mayer, and the experimental thermodynamic measurements of Colding, all no doubt contributed to the result. Each of the several subjects of thermodynamic measurement undertaken by Joule gave him a means of estimating the quantity of work required to generate a certain quantity of heat ; but after several years of trials he was led to prefer to all others the direct method of simply stirring a quantity of water by a paddle, and measuring the quantity of heat produced by a measured quantity of work ; and this method he has accordingly used in all his experiments for the purpose of determining the “dynamical equivalent of heat” from the year 1845 to the present time. By this he found his final result of 1849,[注11] which was 772 Manchester foot-pounds for the quantity of work required to warm by 1° Fahr., at any temperature between 55° and 61° Fahr., 1 ℔ of water weighed in vacuum. In 1870 he commenced work for a fresh determination of the dynamical equivalent of heat at the request of the British Association, and the result was communicated to the Royal Society[注12] about the end of 1877, with the following preface :—

§ 9. **ジュールによる熱の動力学的当量（Joule’s Dynamical Equivalent of Heat）。**注目すべきことに、デーヴィーの実験だけで熱は物質であるという仮説を覆すのに十分であり、ランフォードの実験も、避けられない二者択一の可能性あるいは確からしさとの関係をほんの少し考え合わせれば、同じことをなしえたのに、科学の世界が彼らの結論に改宗するまでには五十年が過ぎた。これは、悪い論理が世論を混乱させ、真の哲学的な思考を妨げることにおいて、どれほど恐ろしく効き目をもつかの、著しい例である。[p.558] 1840 年から 1849 年にかけてのジュール（Joule）の大きな実験[注10]は、電気と磁気と電気化学の熱力学において科学の新しい領域を開き、熱の本性についてのデーヴィーとランフォードの説に再び注意を向けさせ、熱が物質的な実体ではないことの新しい証明をいくつも与えた。その証明はどれも、デーヴィーの証明のように、それだけで完全で説得力があり、またどれも、ランフォードが、過度に働かされない二頭の馬の働きによってある時間に生じた熱量を測ったときに指し示した道に沿って、正確な動力学的測定をもって進むものであった。科学の世界が熱の運動論（kinetic theory of heat）へ完全に改宗したのは今世紀の半ばごろであり、それは疑いなくジュールの仕事の直接の帰結であった。もっとも、ランフォードとデーヴィーの論証的な実験、モール（Mohr）、セガン（Séguin）、マイヤー（Mayer）の独創的で鋭い思弁、そしてコールディング（Colding）の熱力学の実験的測定も、疑いなくみなこの結果に寄与した。ジュールが手がけた熱力学的測定のいくつもの題目は、どれも、ある熱量を生じるのに要する仕事の量を見積もる手段を彼に与えた。しかし数年の試行ののち、彼はほかのすべての方法よりも、羽根車で水のある量をただかき混ぜ、測った量の仕事によって生じる熱量を測る、という直接の方法を好むようになった。そしてそれに従い、1845 年から今日まで、「熱の動力学的当量」（dynamical equivalent of heat）を定める目的のすべての実験に、この方法を用いてきた。これによって彼は 1849 年の最終の結果[注11]を得た。それは、真空中で量った水 1 ポンド（℔）を、華氏 55° から 61° までのどの温度においても華氏 1° だけ温めるのに要する仕事の量として、772 マンチェスター・フート・ポンドであった。1870 年に彼は英国学術協会（British Association）の求めに応じて、熱の動力学的当量を新たに定める仕事を始め、その結果は 1877 年の末ごろ、次の序文を添えて王立協会（Royal Society）[注12]に伝えられた。——

訳注：dynamical equivalent of heat は表の「熱の仕事当量」（mechanical equivalent of heat）と区別して「熱の動力学的当量」と訳した。「今世紀」は 19 世紀。Manchester foot-pounds は、マンチェスターでの重力のもとでのフート・ポンドの意で、「マンチェスター・フート・ポンド」とした。

### ¶19　p.558

> “The committee of the British Association on standards of electrical resistance having judged it desirable that a fresh determination of the mechanical equivalent of heat should be made by observing the thermal effects due to the transmission of electrical currents through resistances measured by the unit they had issued, I undertook experiments with that view, resulting in a larger figure (782·5, *Brit. Assoc. Report*, Dundee, 1867, p. 522) than that which I had obtained by the friction of fluids (772·6, *Phil. Trans.*, 1850, p. 82).

「電気抵抗の標準についての英国学術協会の委員会が、電流を、委員会の発行した単位で測った抵抗に通したときの熱の効果を観察することによって、熱の仕事当量（mechanical equivalent of heat）を新たに定めるのが望ましいと判断したので、私はその見地から実験を行い、私が流体の摩擦によって得ていた値（772·6、*Phil. Trans.*、1850 年、82 頁）よりも大きい値（782·5、*Brit. Assoc. Report*、ダンディー、1867 年、522 頁）を得た。

### ¶20　p.558

> “The only way to account for this discrepancy was to admit the existence of error either in my thermal experiments or in the unit of resistance. A committee, consisting of Sir William Thomson, Professor P. G. Tait, Professor Clerk Maxwell, Professor B. Stewart, and myself, were appointed at the meeting of the British Association in 1870 ; and with the funds thus placed at my disposal I was charged with the present investigation, for the purpose of giving greater accuracy to the results of the direct method.”

「この食い違いを説明する唯一の道は、私の熱の実験か、抵抗の単位か、どちらかに誤りがあることを認めることであった。サー・ウィリアム・トムソン（Sir William Thomson）、P. G. テイト教授（Tait）、クラーク・マクスウェル教授（Clerk Maxwell）、B. スチュアート教授（Stewart）、そして私からなる委員会が、1870 年の英国学術協会の会合で任命された。そして、こうして私の自由に任された資金によって、私は、直接の方法の結果にいっそうの精度を与える目的で、この研究を託されたのである。」

### ¶21　p.558

> The result of this final investigation of Joule’s is 772·43 Manchester foot-pounds for the quantity of heat required to warm from 60° to 61° Fahr. a pound of water weighed in vacuum, which is about 1/20th per cent. greater than the final result of 1849 expressed in the same terms. According to Regnault’s measurements[注13] of the thermal capacity of water at different temperatures from 0° to 230° C., it must be about ·08 per cent. greater at 60° Fahr. than at 32°. According to this, Joule’s thermodynamic result would be 771·81 Manchester foot-pounds, for the work required to warm a pound of water from 32° to 33° Fahr., or 1389·26 to warm a pound of water from 0° to 1° C. Reducing 1389·26 feet to metres, we have 423·437 metres. At Paris the force of gravity is about 4/100 per cent. less than in Manchester. Hence for about the middle of France and the southern latitudes of Germany, Joule’s result, according to the ordinary reckoning of French and German engineers, may be stated as 423·5 kilogramme-metres for the amount of work required to warm 1 kilogramme of water from 0° to 1° C. The force of gravity at Manchester is 981·34 dynes (centimetres per second). Multiplying 423·437 by this, we find accordingly 41,553,000 centimetre-dynes, or “ergs,” for the amount of work in C.G.S. measure required to warm 1 gramme of water from 0° to 1° C.

ジュールのこの最後の研究の結果は、真空中で量った水 1 ポンドを華氏 60° から 61° まで温めるのに要する熱量に対して 772·43 マンチェスター・フート・ポンドであり、これは 1849 年の最終の結果を同じ言い方で表したものより約 1/20 パーセント大きい。ルニョー（Regnault）による、0° から 230° C. までのさまざまな温度での水の熱容量の測定[注13]によれば、水の熱容量は華氏 60° では華氏 32° でよりも約 ·08 パーセント大きいはずである。これに従えば、ジュールの熱力学的な結果は、水 1 ポンドを華氏 32° から 33° まで温めるのに要する仕事として 771·81 マンチェスター・フート・ポンド、あるいは水 1 ポンドを 0° から 1° C. まで温めるのに 1389·26 となる。1389·26 フィートをメートルに直すと、423·437 メートルとなる。パリでは重力はマンチェスターより約 4/100 パーセント小さい。したがって、フランスのほぼ中部とドイツの南の緯度の地方では、ジュールの結果は、フランスとドイツの技術者の通常の勘定に従って、1 キログラムの水を 0° から 1° C. まで温めるのに要する仕事の量として 423·5 キログラム・メートルと述べることができる。マンチェスターでの重力は 981·34 ダイン（毎秒あたりのセンチメートル）である。423·437 にこれを掛けると、1 グラムの水を 0° から 1° C. まで温めるのに要する、C.G.S. の単位で測った仕事の量として、41,553,000 センチメートル・ダイン、すなわち「エルグ」を得る。

訳注：「·08」「772·43」などの中点は誌面の小数点のとおり。「981·34 dynes (centimetres per second)」は誌面のとおりで、1 グラムにはたらく重力をダインで表し、括弧は加速度の単位（毎秒毎秒のセンチメートル）を指すと読める。米国の Charles Scribner's Sons の刷りでは、この括弧は「centimetres per second per second」となっている。1/20、4/100 は誌面では分数の形。423·437 を 4/100 パーセント増すと計算では約 423·6 になるが、誌面は 423·5 である（誌面のとおり）。

### ¶22　p.558

> THERMOMETRY.

温度測定（THERMOMETRY）

訳注：誌面では、段のあいだの中央に小さな大文字で立つ節の見出しである。

### ¶23　p.558

> § 10. *Preliminary for Thermometry.*—*Sense of Heat* (*resumed from* § 1).—The sense of heat and cold is not simply dependent on the temperature of the body touched. If a person takes a piece of iron, or a stone, or a piece of wood, or a ball of worsted, or a quantity of finely carded cotton-wool, or of eider down, in his hand, or touches an iron column, or a stone wall, or a wooden beam, or a mass of wool or of down, he will perceive the iron cold, the stone cold, but less cold than the iron, the wood but slightly cold—much less cold than the stone, the wool or down decidedly warm.

§ 10. **温度測定のための予備——熱の感覚（§ 1 から再開）。**熱さと冷たさの感覚は、触れた物体の温度だけで決まるのではない。ある人が鉄の一片、石、木の一片、梳毛糸（worsted）の玉、細かく梳いた綿、あるいはケワタガモの綿毛（eider down）の一つかみを手に取るか、あるいは鉄の柱、石の壁、木の梁、羊毛や綿毛の塊に触れるなら、その人は、鉄を冷たいと感じ、石を冷たいが鉄ほどではないと感じ、木はわずかに冷たい——石よりずっと冷たくない——と感じ、羊毛や綿毛ははっきりと温かいと感じるであろう。

### ¶24　p.558

> We now know that if all the bodies before being touched were near one another in similar exposure, they must have been at the same temperature, and from the iron and stone being felt cold we know that this mean temperature is lower than the temperature of the hand. Each of the bodies touched must at the first instant have taken some heat from the hand, and therefore, if the perception were quick enough, all at the very instant of being touched would have seemed cold to the sense. The iron by its high thermal conductivity (§§ 76, 78, 80) keeps drawing off heat from the hand and lowering its temperature, till after many seconds of time an approximately permanent temperature is reached, which may be considerably lower than the temperature of the hand before contact, but somewhat higher than the previous temperature of the iron, because of the internal furnace (see THERMODYNAMICS) generating heat in the hand. A similar result, but in less time and with less ultimate lowering of temperature of the hand, takes place when stone is touched. When wood is touched its comparatively small conductivity (§ 76) allows its surface to be warmed again after the first few seconds, sometimes to a higher tem- [p.559] perature than that of the hand before contact ; and thus, if the sensation could be perfectly remembered, it would be perceived that the wood was first felt to be cold, and afterwards to be warm. This latter warmth is rendered very perceptible by first holding the hand in contact with a piece of wood, as for instance a mahogany table, for a considerable time, half a minute or more, and then suddenly removing it ; a sense of cold is immediately perceived in consequence of the exposure of the hand to the air. The foot is similarly sensitive. If, after holding a bare foot for some time in the air, it be placed on a varnished wooden floor, the floor is perceived to be cold, and if, after standing some time with it pressed to the floor, the foot be suddenly lifted, the air now seems cold by contrast. If a person walks with bare feet on a wooden floor, a continued sense of cold is experienced ; and if, immediately after doing so, he sits down, and holds his feet in the air, the air seems to be warm by contrast. The same sensations are perceived even on a carpeted floor, but much less markedly than on a plain wooden floor, and much less markedly on a plain wooden floor than on a varnished wooden floor, and much less markedly on a varnished wooden floor than on a stone floor. In the case of touching soft wool, or finely carded cotton-wool, or eider down, the first instantaneous sensation of cold is scarcely if at all perceived, and that which first provokes consciousness is the subsequent heating ; and it is very startling to find a body which we know to be ice-cold on a frosty day feeling positively warm to the first consciously perceptible sensation after it is touched. In this case the small thermal conductivity or great thermal resistance of the substance is such that heat is carried off by it from the hand slower than it was carried off by radiation and aerial convection (§§ 70, 71) before contact ; and thus, after the first momentary cooling of the hand by the initial cataract of heat from it to the cold body touched, in a small fraction of a second of time a higher temperature is attained by the hand than it had before contact.

いま私たちは、次のことを知っている。触れる前のすべての物体が互いに近くにあって似たようにさらされていたなら、それらは同じ温度にあったはずである。そして鉄と石が冷たく感じられることから、この平均の温度は手の温度より低いことが分かる。触れた物体はどれも、最初の瞬間には手からいくらかの熱を奪ったはずであり、したがって、もし知覚が十分に速ければ、どれも触れたまさにその瞬間には、感覚に冷たく思われたであろう。鉄は、その高い熱伝導率（§§ 76, 78, 80）によって、手から熱を奪い続けて手の温度を下げ、何秒も経ってから、ほぼ定まった温度に達する。その温度は、触れる前の手の温度よりかなり低いこともあるが、手の中で熱を生む内部の炉（「熱力学」〔THERMODYNAMICS〕の項を見よ）があるために、鉄のもとの温度よりはいくらか高い。石に触れたときも似た結果が生じるが、より短い時間で、手の温度の最終的な下がり方もより小さい。木に触れたときは、その比較的小さな伝導率（§ 76）のために、最初の数秒ののち木の表面は再び温められ、ときには触れる前の手の温度よりも [p.559] 高い温度にまでなる。したがって、もし感覚を完全に覚えていられるなら、木ははじめ冷たく、のちに温かく感じられたと知覚されるであろう。この後のほうの温かさは、まず手を木の一片、たとえばマホガニーの卓に、かなりの時間、三十秒あるいはそれ以上触れておき、それから急に離すと、はっきり感じられる。手が空気にさらされる結果、すぐに冷たさの感覚が知覚されるのである。足も同じように敏感である。素足をしばらく空気中に置いたのち、ニスを塗った木の床に置くと、床は冷たく知覚される。そして床に押し当ててしばらく立ったのち、足を急に持ち上げると、今度は空気が対比によって冷たく思われる。素足で木の床を歩くと、冷たさの感覚が続く。そしてそのすぐあとに座って足を空中に上げると、空気は対比によって温かく思われる。同じ感覚は絨毯を敷いた床の上でさえ知覚されるが、むき出しの木の床の上よりずっと目立たない。またむき出しの木の床の上では、ニスを塗った木の床の上よりずっと目立たず、ニスを塗った木の床の上では、石の床の上よりずっと目立たない。柔らかな羊毛、細かく梳いた綿、あるいはケワタガモの綿毛に触れる場合には、最初の瞬間の冷たさの感覚はほとんど、あるいはまったく知覚されず、最初に意識を呼び起こすのは、そのあとの温まりである。そして、霜の降りた日に氷のように冷たいと分かっている物体が、触れたあと最初に意識して知覚できる感覚では、はっきり温かく感じられるのは、たいへん驚くべきことである。この場合、その物質の熱伝導率が小さいこと、すなわち熱に対する抵抗が大きいことのために、その物質によって手から運び去られる熱は、触れる前に放射と空気の対流（§§ 70, 71）によって運び去られていた熱よりも遅い。したがって、手から冷たい物体への最初の熱の奔流（cataract）によって手が一瞬冷やされたのち、一秒のわずかな端数の時間のうちに、手は触れる前にもっていたよりも高い温度に達するのである。

### ¶25　p.559

> § 11. *Sense of Temperature.*—The sense of heat is in reality a somewhat delicate thermal test when properly used. Even an unskilled hand alternately dipped into two basins of water will, as we have found by experiment, detect a difference of temperature of less than a quarter of a degree centigrade; and there can be no doubt that bath and hospital attendants, and persons occupied with hot liquors in various manufactures, such as dyeing, can detect much smaller differences of temperature than that, and, what is still more remarkable, can remember permanently sensations of absolute temperature sufficiently to tell within less than a degree centigrade that the temperature of a bath, or a poultice, or dyeing liquor is “blood heat,” or “fever heat,” or some other definite temperature to which they have been accustomed.

§ 11. **温度の感覚。**熱の感覚は、正しく使えば、実はかなり繊細な熱の試験である。慣れていない手でも、二つの水の鉢に交互に浸せば、われわれが実験で確かめたところでは、摂氏の四分の一度に満たない温度の差を見分ける。浴場や病院の世話係、また染色のような種々の製造業で熱い液を扱う人々が、それよりずっと小さな温度の差を見分けられることは疑いない。さらに驚くべきことに、彼らは絶対的な温度の感覚（sensations of absolute temperature）を長く覚えておくことができ、浴槽や湿布や染液の温度が「血の温度（blood heat）」か「熱病の温度（fever heat）」か、あるいは慣れ親しんだほかの決まった温度かを、摂氏一度に満たない差で言い当てる。

訳注：「absolute temperature」はここでは熱力学的な絶対温度ではなく、二つを比べずに一つの温度そのものを感じ取る意味なので、「絶対的な温度」と訳した。「centigrade」は誌面のとおり小文字。

### ¶26　p.559

> ［欄外：An arbitrary centigrade scale founded on assuming the specific heat (§ 68) of water to be constant.］§ 12. *Thermometry by Sense of Heat—with arbitrary Centigrade Scale deduced from Mixtures of Hot and Cold Water.*—Without knowing anything of the nature of heat we might found a complete system of thermometry on the mixing of hot and cold water with no other thermoscope (§ 13) than our sense of heat, if we had but two definite constant temperatures of reference. These in practical thermometry are supplied by the melting-point of ice and the temperature of steam from water boiling in air at a definite pressure (the “atmo” or standard atmosphere, § 5). Thus, suppose perfectly abundant supplies of iced water and of water at the boiling temperature to be available, and suppose it to be desired to measure the temperature of a river, or lake, or sea. Take measured quantities of the boiling and of the ice-cold water, and mix them by trial until, tested by the hand, the mixture is found to have the same temperature as that of the mass of water of which the temperature is to be determined. Suppose, for example, the mixture giving the required temperature to consist of 86·6 parts by weight of ice-cold water, and 13·4 parts by weight of boiling water; the required temperature is 13·4 on a perfectly definite scale of thermometry in which the temperature of ice-cold water is called zero, that of boiling water 100, and other temperatures are reckoned according to the law of proportion of mixtures of water in the manner indicated by the example, and defined generally in § 31 below. For temperatures within the range of sensibility of the hand this method would give more accurate results than many common thermometers sold by instrument makers for ordinary popular purposes. It may be relied upon for absolute accuracy within <sup>2</sup>/<sub>10</sub>ths of a degree centigrade, provided the mixing of hot and cold water is performed with sufficiently large quantities of water, and with all proper precautions to obtain in that part of the process all the accuracy obtainable by the living thermoscope.

［欄外：水の比熱（§ 68）を一定と仮定して立てた、恣意的な百分目盛り。］§ 12. **熱の感覚による温度測定——湯と冷水の混合から導く恣意的な百分目盛り。**熱の本性について何も知らなくても、決まった一定の基準の温度が二つだけあれば、熱の感覚のほかに感温器（thermoscope）（§ 13）を持たずに、湯と冷水を混ぜることで温度測定の完全な体系を立てることができる。実地の温度測定では、この二つは氷の融点と、決まった圧力（「アトモ（atmo）」すなわち標準気圧、§ 5）の空気中で沸騰する水から出る水蒸気の温度とで与えられる。そこで、氷水と沸騰した温度の水とがいくらでも使えるとし、川や湖や海の温度を測りたいとする。沸騰した水と氷のように冷たい水とを量って取り、手で試して、混ぜたものが温度を知りたい水の塊と同じ温度になるまで、試しながら混ぜる。たとえば、求める温度を与える混合が、重さで 86·6 部の氷のように冷たい水と、重さで 13·4 部の沸騰した水とからなるとする。すると求める温度は、完全に定まった温度の目盛りの上で 13·4 である。この目盛りでは、氷のように冷たい水の温度を零、沸騰した水の温度を 100 と呼び、ほかの温度は、この例に示したやり方で水の混合の比例の法則によって数え、一般には下の § 31 で定める。手の感じ取れる範囲の温度については、この方法は、器械の製作者が普通の一般の用途に売る多くのありふれた温度計よりも正確な結果を与えるだろう。湯と冷水を混ぜる作業を十分に多量の水で行い、その工程のその部分で、生きた感温器が得られるかぎりの精度を得るためのあらゆる適切な用心をすれば、摂氏の 2/10 度以内の絶対的な精度を頼んでよい。

訳注：「thermoscope」は「感温器」と訳した（「温度の指示器」とも訳せる）。誌面の小数点は中黒（86·6）で、そのまま置いた。「centigrade」は「摂氏」と訳し、見出しと欄外の「Centigrade Scale」「centigrade scale」は「百分目盛り」とした。ここで立てる目盛りは、湯と冷水の混合の比で中間の度を定めるもので、ふつうの摂氏の温度計の目盛りとは定め方が違う。

### ¶27　p.559

> We shall see (§ 25) that with the most accurate mercury or air thermometers, made for scientific investigation and carefully tested, absolute determinations can scarcely be depended upon within <sup>1</sup>/<sub>10</sub>th of a degree centigrade. The method of mixtures with only the sensory thermoscope is not limited to the range of temperature directly perceptible with unimpaired sensibility; but when the temperature to be tested is beyond this range an indirect method must be followed, as thus:—

科学の研究のために作られ、念入りに試された最も正確な水銀温度計や空気温度計でも、絶対的な定め方は摂氏の 1/10 度以内ではほとんど頼めないことを、のちに見る（§ 25）。感覚の感温器だけを使う混合の方法は、感覚を損なわずに直接感じ取れる温度の範囲に限られない。しかし試す温度がこの範囲を越えるときは、次のような間接の方法によらなければならない。——

### ¶28　p.559

> A large quantity of water too warm for the hand is to be tested. Mix it with say twice its weight of ice-cold water, this giving a convenient temperature for the hand; then find by trial what proportions of ice-cold and boiling water give a mixture of the same temperature as tested by the hand; suppose these proportions to be 26·2 of boiling water and 73·8 of ice-cold water. The temperature of the mixture is by definition 26·2, and on the same principle the required temperature is three times this, or 78·6.

手には熱すぎる多量の水を試すとする。それを、たとえばその重さの二倍の氷のように冷たい水と混ぜると、手に都合のよい温度になる。次に、氷のように冷たい水と沸騰した水とをどんな割合で混ぜれば、手で試して同じ温度の混合になるかを、試しながら見つける。その割合が沸騰した水 26·2 に氷のように冷たい水 73·8 だったとする。混合の温度は定義によって 26·2 であり、同じ原理によって、求める温度はその三倍、すなわち 78·6 である。

### ¶29　p.559

> This system of thermometry is, however, strictly limited to the range between the freezing and boiling points of water, for we do not at present consider the possibilities (see articles STEAM; MATTER, PROPERTIES OF; THERMODYNAMICS) of obtaining and using thermometrically quantities of water below the freezing point and above the boiling point. It is described here, not only because it is very instructive in respect to the principles of thermometry, but because it is in point of fact the thermometric method used through a large range of processes not only in the arts but in scientific investigation. In many cases the hand is a more convenient and easy test than a common mercury thermometer, and it has just about the same sensibility, the commonest thermometers in popular use being in fact scarcely to be read to a quarter of a degree centigrade. In respect to accuracy a common cheap thermometer, though perhaps a degree or two wrong in its absolute indications, may still be used as an accurate indicator of equality of temperatures just as is the hand in the method of mixtures.

しかし、この温度測定の体系は、水の凝固点と沸点のあいだの範囲に厳しく限られる。凝固点より下や沸点より上の水を得て、温度測定に使う見込み（項「STEAM」「MATTER, PROPERTIES OF」「THERMODYNAMICS」を見よ）を、ここでは考えないからである。それをここで述べるのは、温度測定の原理についてたいへん教えるところが多いからだけでなく、実際に、技芸（arts）においても科学の研究においても、広い範囲の工程で使われている温度測定の方法だからである。多くの場合、手はありふれた水銀温度計よりも便利でたやすい試験であり、感度もほぼ同じである。一般に使われている最もありふれた温度計は、実際、摂氏の四分の一度まではほとんど読めないからである。精度について言えば、ありふれた安い温度計は、絶対的な指示ではたぶん一、二度狂っていても、混合の方法における手とちょうど同じように、温度が等しいことの正確な指示器としてはなお使える。

訳注：項の名は誌面で小さな大文字（STEAM; MATTER, PROPERTIES OF; THERMODYNAMICS）。「THERMODYNAMICS」は誌面で行末に「THERMODY-」「NAMICS」と分かれている。項の名は訳さず原綴りで置いた（「水蒸気」「物質の性質」「熱力学」の項）。「arts」は「工芸」とも訳せる。

### ¶30　p.559

> In many cases the hand is more convenient than the thermometer, in other cases the thermometer is more convenient than the hand, but in many cases the thermometer is applicable when the hand is not. When the quantities of water tested are abundant, the hand is always the quicker test, but there must be abundance of water to allow it to be satisfactorily and accurately applicable.

多くの場合、手は温度計より便利であり、ほかの場合には温度計が手より便利である。しかし多くの場合、手が使えないときにも温度計は使える。試す水の量が豊富なときは、手のほうが常に速い試験である。ただし、手を満足に正確に使えるためには、水が豊富になければならない。

### ¶31　p.559

> THERMOSCOPES DIFFERENTIAL AND INTRINSIC.
>
> *Differential Thermoscopes essentially continuous.—Intrinsic Thermoscopes discontinuous and continuous.—Single and Multiple Intrinsic Thermoscopes (discontinuous).—Continuous Intrinsic Thermoscopes.*

示差の感温器と内在的な感温器

**示差の感温器は本質的に連続的である。——内在的な感温器には不連続なものと連続的なものがある。——単一の内在的な感温器と多重の内在的な感温器（不連続）。——連続的な内在的な感温器。**

訳注：誌面では一行めが中央に立つ節の見出し（小さな大文字）で、その下に斜体の内容の目録がぶら下げの字下げで続く。「differential」は「示差の」、「intrinsic」は「内在的な」と訳した。

### ¶32　p.559

> ［欄外：Differential thermoscopes.］［欄外：Continuous thermoscopes.］§ 13. A thermoscope is an indicator of temperature. A differential thermoscope is a thermoscope which shows difference, or tests equality, of simultaneous temperatures in two places. Its action is essentially continuous, de- [p.560] pending on difference of temperature between the two places, and showing zero continuously when the temperatures of the two places are varied, provided they are kept exactly equal. Every kind of differential thermoscope, and of continuous intrinsic thermoscope, must be founded on some property of matter, continuously varying with the temperature, as density of a fluid under constant pressure, pressure of a fluid in constant volume, volume of the liquid part of a whole mass of liquid and solid kept in constant volume,[注14] steam-pressure of a solid or liquid,[注15] shape or density of an elastic solid under constant stress, stress of an elastic solid in a constant state of strain, viscosity of a fluid, electric current in a circuit of two metals with their junctions at unequal temperatures, electric resistance of a conductor, magnetic moment of a steel or loadstone magnet.

［欄外：示差の感温器。］［欄外：連続的な感温器。］§ 13. 感温器（thermoscope）とは温度の指示器である。示差の感温器（differential thermoscope）とは、二つの場所の同時の温度の差を示す、あるいはその等しさを試す感温器である。その働きは本質的に連続的であり、[p.560] 二つの場所の温度の差に依存し、二つの場所の温度を変えても、正確に等しく保たれているかぎり、連続して零を示す。どの種類の示差の感温器も、また連続的な内在的な感温器（continuous intrinsic thermoscope）も、温度とともに連続して変わる物質の何かの性質に基づかなければならない。たとえば、一定の圧力のもとでの流体の密度、一定の体積のなかの流体の圧力、一定の体積に保たれた液体と固体のひとかたまり全体のうちの液体の部分の体積[注14]、固体または液体の蒸気圧（steam-pressure）[注15]、一定の応力のもとでの弾性固体の形または密度、一定のひずみの状態にある弾性固体の応力、流体の粘性、二つの接合点を等しくない温度においた二種の金属の回路の電流、導体の電気抵抗、鋼の磁石または天然磁石の磁気モーメントである。

訳注：欄外の「Differential thermoscopes.」は p.559 の右段の脇に、「Continuous thermoscopes.」は p.560 の左段の脇（Every kind of … の行の辺り）にある。「steam-pressure」は水に限らない物質の蒸気の圧力を言う語で（注b）、「蒸気圧」と訳した。脚注の印は誌面では上付きの 1・2。

### ¶33　p.560

> Examples :—(1) Leslie’s differential air thermometer ; (2) steam-pressure differential thermometers (§§ 39–44 below) ; (3) Joule’s hydraulic and pneumatic differential thermoscopes (*Memoirs Chem. Soc.*, vol. iii. p. 201; *Proc. Lit. and Phil. Soc. Manchester*, vol. iii. p. 73 ; *Ibid.*, vol. vii. p. 35) ; (4) viscosity differential thermoscope (*Proceedings R.S.E.*, April 5, 1880) ; (5) thermo-electric differential thermometer ; (6) Siemens electric resistance differential thermometer ; (7) thermo-magnetic differential thermometer (see *Proceedings R.S.E.* for April 5, 1880).

例：（1）レスリー（Leslie）の示差の空気温度計、（2）蒸気圧による示差の温度計（下の §§ 39–44）、（3）ジュール（Joule）の水力式と空気式の示差の感温器（*Memoirs Chem. Soc.*, vol. iii. p. 201; *Proc. Lit. and Phil. Soc. Manchester*, vol. iii. p. 73 ; *Ibid.*, vol. vii. p. 35）、（4）粘性による示差の感温器（*Proceedings R.S.E.*, 1880 年 4 月 5 日）、（5）熱電気による示差の温度計、（6）ジーメンス（Siemens）の電気抵抗による示差の温度計、（7）熱磁気による示差の温度計（*Proceedings R.S.E.* の 1880 年 4 月 5 日の号を見よ）。

訳注：誌面では小さい活字の段で、前の段（§ 13 の続き）に添えた例の列である。thermoscope は「感温器」、thermometer は「温度計」と訳し分けた。differential は「示差の」とした。

### ¶34　p.560

> § 14. *Intrinsic Thermoscopes.*—An intrinsic thermoscope is an instrument capable of indicating one definite temperature or several definite temperatures, or all temperatures within the range of the instrument, whatever it may be—the temperature or temperatures indicated being intrinsically determined by the constitution of the instrument and indicated by some recognizable feature of the instrument which changes discontinuously or continuously, as the case may be, and which is always the same when the instrument is brought back again and again to the same temperature, whatever changes it may have experienced in the intervals. Discontinuous intrinsic thermoscopes show only a limited number of temperatures. A continuous intrinsic thermoscope shows any temperature whatever throughout the range of efficiency of the instrument, ideally any temperature whatever, though in practice every thermoscope is limited, some with both inferior and superior limit, as the mercury thermometer by the freezing of mercury at about – 39° C., and the bursting pressure of mercury-steam a little above + 360° C. ; others with only a superior limit, as metallic thermoscopes, whether thermo-elastic, or thermo-electric, or electric-resistance, or thermo-magnetic, by the melting of their substances at very high temperatures, or, in the case of the thermo-magnetic instrument, by the total or partial loss of its magnetism at some temperature much below the melting point of its substance.’ A continuous intrinsic thermoscope, when applied to a body whose temperature is changing, shows continuously every variation of temperature within its range of efficiency.

§ 14. **内在的な感温器。**内在的な感温器（intrinsic thermoscope）とは、一つの定まった温度、いくつかの定まった温度、あるいはその器具の範囲内のすべての温度を、それが何度であれ示すことのできる器具である。示される温度は、器具の構成によって内在的に定まり、器具のある見分けのつく特徴によって示される。その特徴は、場合に応じて不連続にあるいは連続に変わり、器具が何度も同じ温度に戻されるときには、その間にどんな変化を経ていても、いつも同じである。不連続な内在的な感温器は、限られた数の温度しか示さない。連続な内在的な感温器は、器具の有効な範囲の全体にわたって、どんな温度でも示し、理想的にはまったくどんな温度でも示す。ただし実際にはどの感温器にも限りがある。下と上の両方に限りのあるものがあり、たとえば水銀温度計は、およそ – 39° C. での水銀の凍結と、+ 360° C. を少し超えたところで水銀蒸気の圧力が器を破るほどになることとで限られる。上の限りだけのものもあり、金属の感温器は、熱弾性によるもの、熱電気によるもの、電気抵抗によるもの、熱磁気によるもののいずれも、その物質がごく高い温度で融けることで限られ、熱磁気の器具の場合には、その物質の融点よりずっと低いある温度で磁気の全部または一部を失うことで限られる。連続な内在的な感温器は、温度の変わっていく物体に当てると、その有効な範囲内の温度の変化をすべて連続に示す。

訳注：「substance.’」の後ろの「’」は誌面のとおり（汚れか、句読点の誤植と見える）。mercury-steam は、この項で steam を「蒸気」一般の意味で使う定義（§ 17）に従い「水銀蒸気」とした。

### ¶35　p.560

> § 15. *Discontinuous Intrinsic Thermoscopes.*—A single intrinsic thermoscope is a thermoscope which shows whether the temperature of the body to which it is applied is higher or lower than some one definite temperature depending on the intrinsic quality of the instrument.

§ 15. **不連続な内在的な感温器。**単一の内在的な感温器とは、当てた物体の温度が、器具の内在的な性質によって定まるある一つの定まった温度より高いか低いかを示す感温器である。

### ¶36　p.560

> Examples :—(1) a piece of ice, or of wax, or of fusible metal ; (2) an apparatus for boiling water or other liquid under a perfectly constant pressure ; (3) an apparatus for boiling water under the natural atmospheric pressure, and a barometer to measure exactly what the pressure is at the time.

例：（1）氷、蠟、あるいは易融金属のひとかけら、（2）水やほかの液体を、まったく一定の圧力のもとで沸かす装置、（3）水を自然の大気圧のもとで沸かす装置と、そのときの圧力がいくらかを正確に測る気圧計。

訳注：誌面では小さい活字の段である。

### ¶37　p.560

> A multiple intrinsic thermoscope might be made by preparing a graduated series of metallic alloys, numbering them in order of their melting points, and arranging them together conveniently for use. The temperature might be reckoned numerically, according to the number of the alloys that melt, when the whole series is exposed to the temperature to be tested. This discontinuous numerical reckoning of temperature is perfectly analogous to the Birmingham reckoning of wires and sheet metals by numbered gauges. Ideally it may be made infinitely nearly continuous by making a series of alloys with fine enough gradation of composition, but the method is in its essence discontinuous. It is useful for many special applications in science and in the arts, as for instance in that very fundamental one (§ 12) of giving one of the fixed points in the ordinary thermometric scale, the “ freezing point ” ; also in a form of safety valve for boilers or hot-water pipes, in which a plug fixed by solder is released by the melting of the solder when the temperature reaches a certain limit ; also an exceedingly useful guard against overheating in the flue of a stove, by which a stopper is allowed to fall by the melting of a leaden support, and stop the draught, before the temperature reaches the highest limit judged permissible.

多重の内在的な感温器は、段階をつけた一続きの合金を用意し、融点の順に番号を付け、使いやすいようにまとめて並べることで作れるだろう。その一続き全体を調べたい温度にさらしたとき、融ける合金の数に従って、温度を数で数えることができる。この不連続な数による温度の数え方は、針金の太さや金属板の厚さを番号の付いたゲージで数えるバーミンガムの数え方とまったく同じ類である。理想的には、組成の刻みの十分に細かい合金の列を作ることで、限りなく連続に近づけることができるが、この方法は本質において不連続である。これは科学と技術の多くの特別な用途に役立つ。たとえば、ふつうの温度の目盛りの定点の一つである「氷点」を与えるという、あのきわめて基本的な用途（§ 12）がそうである。また、ボイラーや温水管の安全弁の一つの形にも役立つ。そこでは、はんだで留めた栓が、温度がある限りに達するとはんだが融けて外れる。さらに、ストーブの煙道の過熱を防ぐ、たいへん役に立つ備えもある。そこでは、温度が許せると判断した最高の限りに達する前に、鉛の支えが融けて栓が落ち、通風を止める。

訳注：“ freezing point ” の引用符の内側の空きは誌面のとおり。

### ¶38　p.560

> § 16. *Continuous Intrinsic Thermoscopes.*—Continuity of indication requires, as said above (§ 13), choice of some property or properties of matter varying continuously with temperature, such as those enumerated in § 13. A continuous intrinsic thermoscope must have a feature, depending on the chosen property of matter, which shall vary with perfect continuity when the temperature is gradually changed, and shall always be the same when the instrument is brought to the same temperature again and again, whatever variation of temperature it may have experienced in the intervals. The accuracy of an intrinsic thermometer, whether discontinuous or continuous, depends upon permanence of quality of the material and of the mechanical constitution of the instrument, according to which the recognized feature shall always be very accurately the same for the same temperature. The sensibility or delicacy of a continuous intrinsic thermometer depends upon the recognizability of change in its indicating feature with very small change of temperature.

§ 16. **連続な内在的な感温器。**示し方が連続であるためには、上で述べたように（§ 13）、温度とともに連続に変わる物質の性質、たとえば § 13 に挙げたもののうちの、一つまたはいくつかを選ぶことが要る。連続な内在的な感温器は、選んだ物質の性質による特徴を持たねばならない。その特徴は、温度を少しずつ変えるとまったく連続に変わり、器具を何度も同じ温度にすると、その間にどんな温度の変化を経ていても、いつも同じでなければならない。内在的な温度計の正確さは、不連続なものでも連続なものでも、材料の性質と器具の機械的な構成が変わらないことにかかる。それによって、見分けられる特徴が、同じ温度ではいつもごく正確に同じになるのである。連続な内在的温度計の感度、すなわち鋭さは、ごく小さな温度の変化に対して、その示す特徴の変化が見分けられるかどうかにかかる。

### ¶39　p.560

> ［欄外：Steam, definition of.］［欄外：Manometric thermometry.］§ 17. The property of matter chosen as the foundation of almost all ordinary continuous intrinsic thermoscopes in common use is interdependence of the density, the temperature, and the pressure of a fluid. The only other thermoscopes which can be said to be in common use at all are “ metallic thermometers ” (see THERMOMETER ; MATTER, PROPERTIES OF) ; these depend upon the change of shape of a rigid elastic solid under a stated stress, or on the change of shape of a compound solid, composed of two elastic solids of different substances melted or soldered together. For the present we confine our attention to the former and much larger class of instruments. The general type of all those instruments, except the steam-pressure thermometer (§§ 39–46 below), is a glass measure, measuring the bulk of a fluid. To give the requisite practical sensibility to the measurement, the glass, except for the case of the constant-pressure gas thermometer (§§ 64–67 below) and of the steam-pressure thermometer, is made of a shape which may be generally described as a bottle with a long narrow neck. The body of the bottle, which may either be spherical or of an elongated form, is called the bulb, and the neck is called the tube or stem (stem we shall most frequently call it, to obviate ambiguities without circumlocutions). The thermometric fluid may be all liquid, as mercury, or oil, or alcohol, or ether, or glycerine and water ; or it may be all gas, as common air, or hydrogen, or carbonic acid ; or it may be partly liquid and partly steam (steam being a name which we shall invariably use to designate the less dense portion of a fluid substance at one temperature and pressure throughout, and in equilibrium, with two parts of different densities). This last case is different from the two preceding, in respect to the character of the thermometric indication : the whole volume of the thermometric substance may be changed from that of all liquid to that of all steam without changing the temperature or the pressure, and the pressure cannot be changed without changing the [p.561] temperature, provided the substance is kept in the double condition of part liquid and part steam ; in other words, in this case the pressure depends upon the temperature alone and is independent of the volume. In the steam-pressure thermometer, therefore, there is no delicate measuring of volume of the thermometric substance, and the vessel containing it is not in the shape of bulb and stem ; but the instrument consists essentially of a means of measuring the pressure of the thermometric substance, with a test that it is really in the twofold condition of part liquid and part steam, whether by seeing it through a glass containing-vessel, or by a proper hydraulic appliance for ascertaining that the pressure is not altered by rarefaction or condensation when the temperature is kept constant. Realized thermometers of this species, quite convenient for many practical purposes, with steam of sulphurous acid, of water, and of mercury, to serve for different ranges of temperature, from below – 30° C. to above + 520° C., are described in §§ 39–44 below.

［欄外：蒸気の定義。］［欄外：検圧の温度測定。］§ 17. ふつうに使われている連続な内在的な感温器のほとんどすべてが土台として選んでいる物質の性質は、流体の密度・温度・圧力が互いに依存し合うことである。ほかにいくらかでもふつうに使われていると言える感温器は「金属温度計」だけである（THERMOMETER および MATTER, PROPERTIES OF の項を見よ）。これは、決まった応力のもとでの剛い弾性固体の形の変化か、異なる物質の二つの弾性固体を溶かし合わせたりはんだで付けたりした複合の固体の形の変化による。ここでは前者の、ずっと大きな部類の器具だけに目を向ける。それらの器具のすべての一般の型は、蒸気圧温度計（下の §§ 39–46）を除いて、流体の体積（bulk）を量るガラスの計量器である。測定に実用上必要な感度を与えるため、ガラスは、定圧気体温度計（下の §§ 64–67）と蒸気圧温度計の場合を除いて、おおまかに言えば細長い首の付いた瓶と言える形に作られる。瓶の胴は、球形のことも細長い形のこともあり、球部（bulb）と呼ばれ、首は管（tube）または茎（stem）と呼ばれる（回りくどい言い方をせずにあいまいさを避けるため、たいていは茎と呼ぶことにする）。温度を測る流体は、すべて液体のこともあり、水銀、油、アルコール、エーテル、あるいはグリセリンと水などである。すべて気体のこともあり、ふつうの空気、水素、あるいは炭酸などである。また、一部が液体で一部が蒸気のこともある（蒸気〔steam〕とは、全体が一つの温度と圧力にあり、密度の異なる二つの部分が平衡にある流体の物質の、密度の小さい方の部分を指すのに、われわれがいつも用いる名である）。この最後の場合は、温度の示し方の性格において、前の二つと異なる。温度を測る物質の全体の体積を、温度も圧力も変えずに、すべて液体の体積からすべて蒸気の体積まで変えることができ、また、物質が一部は液体で一部は蒸気という二重の状態に保たれているかぎり、[p.561] 温度を変えずに圧力を変えることはできない。言いかえれば、この場合、圧力は温度だけによって決まり、体積にはよらない。それゆえ蒸気圧温度計では、温度を測る物質の体積を細かく量ることはなく、それを入れる容器も球部と茎の形をしていない。器具は本質的には、温度を測る物質の圧力を量る手段と、それがほんとうに一部は液体で一部は蒸気という二重の状態にあることを確かめる手立てとから成る。確かめるには、ガラスの容器を通して見るか、温度を一定に保ったとき、希薄にしたり凝縮させたりしても圧力が変わらないことを確かめる適当な水力の仕掛けを用いる。この種の温度計で実際に作られ、多くの実用の目的にたいへん便利なものとして、亜硫酸の蒸気、水蒸気、水銀蒸気を用い、– 30° C. より下から + 520° C. より上までの、異なる温度の範囲に使えるものが、下の §§ 39–44 に述べてある。

訳注：欄外の「Steam, definition of.」は p.560 右段の蒸気の定義の行の脇に、「Manometric thermometry.」は p.561 左段の上の、蒸気圧温度計の器具を述べる行の脇にある。steam は、この項が自分で定める意味（二相が平衡にあるときの密度の小さい方）に従い「蒸気」と訳し、水の場合に限らない（表の「水蒸気」は水に限る場合に用いる）。carbonic acid は当時の呼び名のまま「炭酸」とした。sulphurous acid も同じく「亜硫酸」とした。§ 17 の中では「§§ 39–46」と「§§ 39–44」が並んで出るのは誌面のとおり。

### ¶40　p.561

> § 18. In respect to general convenience for large varieties of uses, whether for scientific investigation, or for the arts, or for ordinary life, liquid thermometers are generally and with good reason preferred ; but the general preference of either mercury or spirits of wine for the liquid, which is so much the rule, is not (§ 20 below) so clearly reasonable. For ordinary uses in which the thermometer has to be moved about and placed in various positions, gas thermometers are much less convenient, because they require essentially an accurate measurement of pressure, and generally for this purpose a column of liquid. But when the thermometer is to be kept always in one position, as for instance when it is devoted to testing the temperature of the air in-doors or out of doors, Amonton’s air or gas thermometer is really as convenient and as easily read as any liquid thermometer can be : but even it, simple as it is, involves a triple division of the hermetically sealed space, with three different conditions of occupation,—one part occupied by the thermometric substance, another by the pressure-measuring vapourless liquid,[注16] and the third vacuous : and it is by so much the less simple than the liquid thermometer that in the liquid thermometer the enclosed space is divided into only two parts, one occupied by the thermometric liquid, and the other by its steam, with or without some admixture of common air. For accuracy the air or gas thermometer is superior, we might almost say incomparably superior, to the mercury thermometer, and, though in a much less degree, still decidedly superior to even the most accurate liquid thermometer, on account of the imperfect constancy of the glass containing-vessel.

§ 18. 科学の研究であれ、技術であれ、ふだんの暮らしであれ、さまざまな用途への全般の便利さの点では、液体温度計が一般に、またもっともな理由で好まれる。しかし、液体として水銀か酒精（spirits of wine）のどちらかを一般に好むことは、ほとんど決まりのようになっているが、それほどはっきりと理にかなってはいない（下の § 20）。温度計を持ち歩いてさまざまな位置に置かねばならないふつうの用途では、気体温度計はずっと不便である。気体温度計は本質的に圧力の正確な測定を要し、そのためにたいてい液柱を要するからである。しかし、温度計をいつも一つの位置に置いておくとき、たとえば屋内や屋外の空気の温度を調べることに充てるときには、アモントン（Amonton）の空気または気体の温度計は、どの液体温度計にも劣らず便利で読みやすい。ただし、それほど単純なものでも、密封した空間を三つに分け、三つの異なる満たし方を要する。一つの部分は温度を測る物質が占め、もう一つは圧力を量る蒸気の出ない液体が占め[注16]、三つめは真空である。この点で、それは液体温度計より単純でない。液体温度計では、閉じた空間はただ二つの部分に分かれ、一つは温度を測る液体が占め、もう一つはその蒸気が、ふつうの空気がいくらか混じるにせよ混じらないにせよ、占めるからである。正確さの点では、空気または気体の温度計は水銀温度計よりすぐれ、比べものにならないほどすぐれていると言ってもよいくらいである。また、程度はずっと小さいとはいえ、最も正確な液体温度計よりもはっきりすぐれている。ガラスの容器の一定さが不完全だからである。

訳注：誌面のこの所（p.561 左段の右寄り）に図がある（Fig. 2。水素〔HYDROGEN〕を入れた球部と、硫酸〔SULPHURIC ACID〕の液柱、その上のトリチェリの真空〔TORRICELLIAN VACUUM〕を持つ空気温度計の図。寸法の書き込みに「100 CM.」「10 CM.」「BORE ·3 CM.」、目盛りに 0・10・20・30・40）。「Amonton’s」は誌面のとおり（人名の綴りは Amontons とも書かれる）。

### ¶41　p.561

> § 19. If we were quite sure of the bulk measurement given by the glass bulb and tube, liquid thermometers would be quite as accurate as gas thermometers. For there is no difficulty in giving any required degree of sensibility to the instrument by making the bulb large enough ; and the quality of the liquid itself, hermetically sealed in glass, may be regarded as being as constant as anything we know of in the material world. But, alas for thermometry, the glass measure is not constant ! In fact, glass is a substance of very imperfect elasticity (ELASTICITY, § 4, vol. vii. p. 797) ; and it is found that the bulb of a thermometer is not always of the same volume at the same temperature, but that, on the contrary, it experiences uncertain changes exceedingly embarrassing in thermometry. In the course of a few months after a thermometer is filled and sealed, the bulb generally shrinks by some uncertain amount of from <sup>1</sup>/<sub>40000</sub> to <sup>1</sup>/<sub>20000</sub> of its bulk, sometimes even in the course of years to almost <sup>1</sup>/<sub>10000</sub>. This has been discovered by a gradual rising of the freezing point, in new mercury thermometers, generally as much as from ¼° to ½° C., sometimes to as much as 1°, which corresponds to a shrinkage of <sup>1·8</sup>/<sub>10000</sub>, as the bulk-expansion of mercury is when its temperature is raised from 0° to 100° C. (Table II. below) <sup>1</sup>/<sub>55·1</sub>, or ·01815, of its bulk at 0°. After a few months or a few years this progressive shrinkage ceases to be sensible ; but if the thermometer at any time is exposed to the temperature of boiling water or any higher temperature, an abrupt sub-permanent enlargement of the bulb is produced, and the freezing point, if tested for by placing the thermometer in ice and water, is found to be lowered ; then again for weeks or months or years there is a gradual shrinkage, as shown by a gradual rising of the freezing point when the thermometer is tested again and again by placing it in ice and water. A very delicate mercury thermometer, which has been kept for years at ordinary atmospheric pressures when out of use, and never when in experimental use exposed to any temperature higher than about 30° C., or much lower than the freezing point, becomes very constant, and probably may never show any change of as much as <sup>1</sup>/<sub>10</sub> of a degree C. in its freezing point or in its indication at any other absolutely definite temperature, within some such range as from – 20° or – 10° C. to + 30° or + 40° C. But the abrupt and irregular changes, produced by exposing the thermometer to temperatures much above or much below some such limited range as that, constitute a very serious difficulty in the way of accurate thermometry by the mercury-in-glass thermometer. [p.562] Although the greatest care has been bestowed by Regnault, Joule, and all other accurate thermometric experimenters to avoid error from this cause, we have still but little definite information as to its natural history in thermometers of different qualities of glass, different shapes of bulb, and constructed differently in respect to processes of glass-blowing, boiling the mercury, and sealing the stem. We do not even know whether the excess of the atmospheric pressure outside the bulb over the pressure due to mercury and Torricellian vacuum inside is influential sensibly, or to any considerable degree, in producing the gradual initial shrinkage. If it were so we might expect that the effect of heating the thermometer up to 100° or more at any time would be rather to produce an accelerated shrinkage for the time than what it is found to be, which is a return towards the original larger volume, followed by gradual shrinkage from day to day and week to week afterwards. A careful comparison between two thermometers constructed similarly in all respects, except sealing one of them with Torricellian vacuum and the other with air above the mercury, would be an important contribution to knowledge of this subject, interesting, not only in respect to thermometry, but also to that very fundamental question of physical science, the imperfect elasticity of solids (see ELASTICITY, § 4).

§ 19. ガラスの球部と管による体積の測定に十分に確信が持てるなら、液体温度計は気体温度計とまったく同じくらい正確であろう。球部を十分に大きくすれば、器具にどんな度合いの感度でも与えるのに難しさはなく、またガラスの中に密封した液体そのものの性質は、物質の世界でわれわれが知るどんなものにも劣らず一定と見なしてよいからである。しかし、温度測定にとっては残念なことに、ガラスの計量器は一定でない。実際、ガラスはきわめて不完全な弾性の物質であり（ELASTICITY, § 4, vol. vii. p. 797）、温度計の球部は同じ温度でいつも同じ体積であるわけではなく、むしろ温度測定にとってきわめて厄介な、定まらない変化を受けることがわかっている。温度計に液を満たして封じてから数か月のうちに、球部はたいてい、その体積の 1/40000 から 1/20000 ほどの定まらない量だけ縮み、ときには年を経るうちに 1/10000 近くにまでなる。これは、新しい水銀温度計で氷点が少しずつ上がることから見いだされた。上がる量はたいてい ¼° から ½° C. ほど、ときには 1° にも及び、それは 1·8/10000 の縮みに当たる。水銀の体積の膨張は、温度を 0° から 100° C. に上げるとき（下の表 II）、0° での体積の 1/55·1、すなわち ·01815 だからである。数か月か数年たつと、この進んでいく縮みは感じとれなくなる。しかし、温度計をいつであれ沸騰する水の温度か、それより高い温度にさらすと、球部に急な、半ば永続する膨らみが生じ、温度計を氷と水の中に置いて氷点を調べると、氷点が下がっているのが見いだされる。そしてまた何週間、何か月、何年にわたって少しずつの縮みが起こり、温度計を氷と水の中に置いて繰り返し調べると、氷点が少しずつ上がることでそれが示される。ごく鋭敏な水銀温度計で、使わないときには何年もふつうの大気圧のもとに保たれ、実験に使うときにも約 30° C. より高い温度や、氷点よりずっと低い温度にけっしてさらされなかったものは、たいへん一定になり、– 20° または – 10° C. から + 30° または + 40° C. くらいの範囲のうちで、その氷点においても、ほかのどんな完全に定まった温度での示度においても、おそらく摂氏の 1/10 度ほどの変化さえ示すことはないだろう。しかし、温度計をそのような限られた範囲よりずっと上やずっと下の温度にさらすことで生じる急で不規則な変化は、ガラス入りの水銀温度計による正確な温度測定にとって、きわめて重大な難しさとなる。[p.562] ルニョー（Regnault）、ジュール、そのほかすべての正確な温度測定の実験者たちが、この原因による誤差を避けるために最大の注意を払ってきたにもかかわらず、ガラスの質の異なる温度計、球部の形の異なる温度計、ガラス吹き・水銀の煮沸・茎の封じ方の手順の異なる作りの温度計におけるこの現象のなりゆき（natural history）について、われわれはいまだにはっきりした知識をほとんど持たない。球部の外の大気圧が、内の水銀とトリチェリの真空による圧力を上回る分が、初めの少しずつの縮みを生じるのに感じとれるほど、あるいはかなりの程度で効いているかどうかさえ、われわれは知らない。もしそうなら、温度計をいつであれ 100° かそれ以上に熱することの効果は、そのとき縮みを速めることになると予想されるだろう。ところが実際に見いだされるのは、もとの大きな体積へ戻る向きの変化と、そのあと日ごと週ごとに続く少しずつの縮みである。すべての点で同じように作り、ただ一方は水銀の上をトリチェリの真空にして封じ、もう一方は空気を入れて封じた二つの温度計を注意深く比べることは、この主題の知識への大切な寄与となろう。それは温度測定にとってだけでなく、物理科学のあのきわめて基本的な問い、すなわち固体の弾性の不完全さ（ELASTICITY, § 4 を見よ）にとっても興味深いものである。

訳注：分数は誌面では縦に組まれている。数を確かめると、1/55·1 ＝ ·01815 で、1° の上がりは ·01815/100 ≒ 1·8/10000 の縮みに当たり、誌面と合う。p.561 から p.562 へは段落を改めずに続く（p.562 の頭の行に字下げが無い）。natural history は、ここでは「（現象の）なりゆき・ふるまいの記録」の意味で「なりゆき」とした（「博物誌」とも訳せるが合わない）。

### ¶42　p.562

> § 20. The error of a thermometer due to irregular shrinkages and enlargements of the bulb is clearly the less the greater is the expansion of the thermometric fluid with the given change of temperature. By the investigation of § 30 we can calculate exactly how much the error is for any stated amount of abnormal change of bulk in the bulb. But it is enough at present to remark that for different liquids in the same or in similar bulbs the errors are very nearly in the inverse proportions of the expansions of the liquids. Now (Table III. below) in being warmed from 0° to 1° C. alcohol expands 6 times as much as mercury, methyl butyrate 7 times, and sulphuric ether 8½ times. Hence if irregular changes of bulk of the bulb leave, as they probably do in practice, an uncertainty of <sup>2</sup>/<sub>10</sub>ths of a degree in respect to absolute temperature by the best possible mercury-in-glass thermometers used freely at all temperatures from the lowest up to 100° C., the uncertainty from this cause will be reduced to <sup>1</sup>/<sub>30</sub>th of a degree by using alcohol, or <sup>1</sup>/<sub>35</sub>th by using methyl butyrate instead of mercury ; it may therefore, in a glass thermometer of alcohol or of the butyrate, be considered as practically annulled (§ 19) after a few weeks or months have passed, and the first main shrinkage is over.

§ 20. 球部の不規則な縮みと膨らみによる温度計の誤差は、明らかに、与えられた温度の変化に対する温度を測る流体の膨張が大きいほど小さい。§ 30 の考察によって、球部の体積の異常な変化が決まった量であるとき、誤差がいくらになるかを正確に計算できる。しかし今は、同じ球部、あるいは似た球部に入れた異なる液体では、誤差は液体の膨張にほぼ正確に反比例する、と述べれば足りる。さて（下の表 III）、0° から 1° C. まで温められるとき、アルコールは水銀の 6 倍、酪酸メチル（methyl butyrate）は 7 倍、硫酸エーテル（sulphuric ether）は 8½ 倍膨張する。それゆえ、最もよいガラス入りの水銀温度計を、いちばん低い温度から 100° C. までのあらゆる温度で自由に使ったとき、球部の体積の不規則な変化が、実際にもおそらくそうであるように、温度の絶対的な値について 2/10 度の不確かさを残すとすれば、水銀の代わりにアルコールを使えば、この原因による不確かさは 1/30 度に、酪酸メチルを使えば 1/35 度に減る。それゆえ、アルコールや酪酸メチルのガラス温度計では、数週間か数か月が過ぎて、初めの主な縮みが終われば、この不確かさは実際上なくなったと見なしてよい（§ 19）。

訳注：2/10 度を 6 で割ると 1/30 度、7 で割ると 1/35 度で、誌面と合う。sulphuric ether は当時の呼び名のまま「硫酸エーテル」とした。absolute temperature は、ここでは熱力学の絶対温度でなく、示度そのものの値（§ 12 の absolute accuracy と同じ意味）と読み、「温度の絶対的な値」とした。

### ¶43　p.562

> § 21. An alcohol-in-glass thermometer is easily made strong enough to bear a temperature of 100° C., as this gives by the pressure of the vapour an internal bursting pressure of not quite an atmosphere and a quarter in excess of the atmospheric pressure outside. The boiling point of methyl butyrate (Table III. below) is 102° C. ; a thermometer of it may therefore be used for temperatures considerably above 100° C., but how much above we cannot tell, as we have not experiments as yet on the pressure of its vapour at temperatures above its boiling point. The pressure of vapour of sulphuric ether (Table VI. below) is too great to allow a thermometer of this liquid sealed in glass to be used much above 60° or 70° C., but for low temperatures it makes a very valuable thermometer. It was used in 1850 by W. Thomson in finding by experiment the lowering of the freezing point of water, predicted theoretically (see THERMODYNAMICS) by J. Thomson in 1849 (*Trans. R. S. E.*), and gave a sensibility of 128 divisions to 1° C. Glass thermometers with ether, or chloroform (whose expansion is about 4 per cent. greater than that of ether), were used by Joule and W. Thomson in experiments[注17] on changes of temperature experienced by bodies moving through air, in one of which the sensibility was as great as 330 scale divisions to the 1° C. All these liquids and many others in the modern chemist’s repertory of oils and ethers and alcohols,. besides the superior sensibility which they give by their greater expansions, have a great advantage over mercury for some thermometric purposes in their smaller specific gravity. This allows the bulb to be larger, with less liability to break or to give disturbed readings through distortion by the weight of the contained liquid.

§ 21. ガラス入りのアルコール温度計は、100° C. の温度に耐えるだけ丈夫に作るのがたやすい。この温度では、蒸気の圧力によって、外の大気圧を 1 気圧と 4 分の 1 に少し足りないだけ上回る、内から破ろうとする圧力が生じるにすぎないからである。酪酸メチルの沸点は（下の表 III）102° C. である。それゆえ、その温度計は 100° C. をかなり上回る温度にも使えるが、どれほど上まで使えるかはわからない。沸点より上の温度でのその蒸気の圧力について、まだ実験が無いからである。硫酸エーテルの蒸気の圧力は（下の表 VI）大きすぎて、この液体をガラスに封じた温度計を 60° か 70° C. よりずっと上で使うことはできないが、低い温度ではたいへん価値のある温度計になる。それは 1850 年に W. トムソン（W. Thomson）が、J. トムソン（J. Thomson）が 1849 年に（*Trans. R. S. E.*）理論から予言した（THERMODYNAMICS の項を見よ）水の氷点の低下を、実験で見いだすのに用いたもので、1° C. に 128 目盛りという感度を与えた。エーテル、あるいはクロロホルム（その膨張はエーテルより約 4 パーセント大きい）を入れたガラス温度計は、ジュールと W. トムソンが、空気の中を動く物体の受ける温度の変化についての実験[注17]に用いた。そのうちの一つでは、感度が 1° C. に 330 目盛りにも達した。これらの液体のすべて、また今の化学者の手持ちの油・エーテル・アルコールのほかの多くのものは、より大きな膨張によって与えるすぐれた感度のほかに、比重がより小さいという点で、温度測定のある目的にとって水銀にまさる大きな利点を持つ。これによって球部を大きくでき、しかも割れたり、中の液体の重さによるゆがみで示度が乱れたりするおそれが少ない。

訳注：「alcohols,.」のコンマと点の重なりは誌面のとおり。

### ¶44　p.562

> § 22. Liquids which wet the glass have another great advantage over mercury in their smaller capillary attraction (see CAPILLARY ACTION, vol. v. p. 56 ; and MATTER, PROPERTIES OF) and in the constancy of their 180° angle of contact with the glass, instead of the much greater absolute intensity of capillary attraction in the mercury, and its very variable angle of contact, averaging about 45° when the mercury is rising, and about as much as 90° when it is falling. On account of these variations the bulb of the mercury thermometer is subjected to abrupt variations of pressure when the mercury is rising or falling. The greatest and least pressures due to this cause are experienced when the angle of contact is respectively least and greatest, and differ by the pressure due to a vertical column of mercury equal in height to the difference of depressions of mercury in a capillary tube of the same bore as the thermometer stem when the angle of contact is changing from one to the other of the supposed extreme values. Hence the mercury in a thermometer rises and falls by jerks very noticeable in a delicate thermometer when looked at with a lens of moderate magnifying power, or even with the naked eye. Dr Joule informs us that this defect is much greater in some thermometers than in others, and that he believes it is greatly owing to the tube being left unsealed for too long a time after the introduction of the mercury (by which it is to be presumed something of a film of oxide of mercury is left on the glass to reappear on the surface of the mercury when it sinks as it cools after the sealing of the end). In Joule’s own thermometers not the smallest indication has ever been detected of what he calls “ this untoward phenomenon, which is calculated to drive an observer mad, if he discovers it towards the close of a series of careful experiments.” Their admirable quality in this respect is no doubt due to the great care taken by the maker, Mr Dancer, under Joule’s own instructions, to have the mercury and the interior of the bulb and tube thoroughly clean, and to guard it from exposure to any “ matter in its wrong place ” until completion of the sealing. But no amount of care could possibly produce a mercury thermometer of moderate dimensions moving otherwise than by jerks of ever so many divisions, if its stem were of fine enough bore to give anything approaching to two or three hundred divisions to the centigrade degree.

§ 22. ガラスをぬらす液体は、水銀にまさるもう一つの大きな利点を持つ。毛管引力（capillary attraction）がより小さいこと（CAPILLARY ACTION, vol. v. p. 56、および MATTER, PROPERTIES OF の項を見よ）、そしてガラスとの接触角が 180° で一定であることである。これに対して水銀では、毛管引力の絶対の強さがずっと大きく、接触角がたいへん変わりやすく、水銀が上がっているときは平均して約 45°、下がっているときは 90° ほどにもなる。この変動のため、水銀温度計の球部は、水銀が上がったり下がったりするとき、圧力の急な変動を受ける。この原因による最大と最小の圧力は、接触角がそれぞれ最小と最大のときに生じ、その差は、温度計の茎と同じ内径の毛細管の中での水銀の押し下げ（depression）の、接触角が想定した両極端の値の一方から他方へ変わるときの差に等しい高さの、鉛直の水銀柱による圧力である。それゆえ温度計の中の水銀は、ぎくしゃくと跳ぶように上がり下がりし、それは鋭敏な温度計を中くらいの倍率のレンズで、あるいは肉眼ででさえ見ると、よく目につく。ジュール博士の知らせによれば、この欠点はある温度計ではほかよりずっと大きく、それは主として、水銀を入れたあと管を封じないまま長く置きすぎたためだと彼は考えている（それによって、おそらく酸化水銀の膜のようなものがガラスに残り、端を封じたあと冷えて水銀が下がるとき、水銀の表面にまた現れるのであろう）。ジュール自身の温度計では、彼が「この厄介な現象、注意深い一続きの実験の終わり近くになってそれに気づいたなら、観測者を狂わせかねないもの」と呼ぶものの兆しは、ほんのわずかも見つかったことがない。この点でのそのみごとな質は、作り手のダンサー（Dancer）氏が、ジュール自身の指示のもとで、水銀と球部と管の内側を徹底して清潔にし、封じ終えるまで「あるべきでない所にある物」にさらさないよう注意を尽くしたことによるのは疑いない。しかし、どれほど注意しても、中くらいの大きさの水銀温度計で、その茎の内径が摂氏の 1 度に二、三百目盛りに近いものを与えるほど細ければ、何目盛りもの跳びによらずに動くものを作ることは、とうていできないであろう。

訳注：“ this untoward … experiments.” の引用符の内側の空きも誌面のとおり。“matter in its wrong place” は「場違いな物」とも訳せる。

### ¶45　p.562

> § 23. One chief objection to the use of alcohol or other volatile liquid for the thermometric substance in ordinary glass thermometers is the liability to distillation of some of the liquid into the stem and head reservoir, unless the glass above the level of the liquid be kept at least as warm as the liquid. On this account a spirit thermometer is not suitable for being plunged into a space warmer than the surrounding atmosphere with the stem simply left to take the temperature to which it comes in the circumstances. But whether for elaborate experimental use, or for the most ordinary thermometric purposes, there is little difficulty in arranging to keep the part of the stem which is above the liquid surface somewhat warmer than at the liquid surface, and this suffices absolutely to prevent the evil of distillation. The only other objection of any grave validity[注18] [p.563] against the use of highly expansive liquids instead of mercury is the difficulty of allowing for the expansion of the liquid in the stem, if it is not at the same temperature as the bulb. With the same difference of temperatures in different parts of the instrument, the error on this account is clearly in simple proportion to the expansibility of the liquid ; and therefore, the residual error due to want of perfect accuracy in the data for the allowance will, generally speaking, be greater with the more expansive than with the less expansive liquid. But in every case in which the bulb and stem can all conveniently be kept at one temperature, a thermometer having for its thermometric substance some highly expansive oil or alcohol or ether, or other so-called organic liquid of perfectly permanent chemical constitution, cannot but be much more accurate and sensitive than the mercury thermometer, which has hitherto been used almost exclusively in thermometric work of the highest rank. We shall see (§§ 62 and 64–68) that the ultimate standard for thermometry, according to the absolute thermodynamic scale (§ 34), is practically attained by the use of hydrogen or nitrogen gas as the thermometric substance, but that for ordinary use a gas thermometer can scarcely be made as convenient as one in which the thermometric substance is a liquid. For practical thermometry of the most accurate kind it seems that the best plan will be to use as ordinary working standard thermometers highly sensitive thermometers constructed of some chosen “ organic ” liquid, and graduated according to the absolute thermodynamic scale, by aid of the thermodynamically corrected air thermometer (§ 62) used as ultimate standard of reference. The great convenience of the mercury thermometer in respect to freedom from liability to distillation and smallness of error on account of difference of temperature between the bulb and stem renders it the most convenient for a large variety of scientific and practical purposes in which the most minute accuracy or the most extreme sensibility is not required.

§ 23. ふつうのガラス温度計で、温度を測る物質にアルコールやほかの揮発しやすい液体を使うことへの一つの主な異論は、液体の水面より上のガラスを少なくとも液体と同じほど温かく保たないかぎり、液体の一部が茎と頭の溜めへ蒸留されるおそれがあることである。このため、酒精温度計は、まわりの大気より温かい所へ差し入れ、茎をそのときの成り行きでなる温度にただ任せておく、という使い方には向かない。しかし、念の入った実験に使うのであれ、ごくふつうの温度測定の目的であれ、茎のうち液面より上の部分を液面の所より少し温かく保つように手配するのは難しくなく、それで蒸留の害は完全に防げる。水銀の代わりに膨張の大きい液体を使うことへの、ほかに重い根拠のある異論[注18] [p.563] はただ一つ、茎の中の液体が球部と同じ温度でないとき、その膨張を見込んで補うことの難しさである。器具の各部の温度の差が同じなら、これによる誤差は明らかに液体の膨張率に単純に比例する。それゆえ、補いのための数値が完全に正確でないことによる残りの誤差は、おおまかに言えば、膨張の小さい液体より大きい液体のほうが大きいだろう。しかし、球部と茎をすべて都合よく一つの温度に保てる場合にはどれも、温度を測る物質として、膨張の大きい油・アルコール・エーテル、あるいは化学的な構成がまったく変わらないほかのいわゆる有機の液体を用いた温度計は、これまで最高級の温度測定の仕事にほとんどもっぱら使われてきた水銀温度計よりも、ずっと正確で鋭敏でないはずがない。われわれは（§§ 62 および 64–68 で）、熱力学的な絶対目盛り（§ 34）による温度測定の究極の標準は、温度を測る物質として水素か窒素の気体を用いることで実際上達せられること、しかしふつうの使用には、気体温度計を、温度を測る物質が液体であるものほど便利に作ることはまずできないことを見るだろう。最も正確な種類の実用の温度測定には、究極の参照の標準として用いる、熱力学的に補正した空気温度計（§ 62）の助けを借りて、熱力学的な絶対目盛りに従って目盛りを付けた、選んだ何かの「有機」液体で作ったたいへん鋭敏な温度計を、ふだんの作業用の標準温度計として使うのが最もよい策であろうと思われる。水銀温度計は、蒸留のおそれが無いことと、球部と茎の温度の差による誤差が小さいこととの点でたいへん便利なので、きわめて細かい正確さやこの上ない感度を要しない、科学と実用の多くの目的には最も便利なものとなる。

訳注：段の途中で p.562 右段から p.563 左段に移る所に [p.563] を置いた。allowing for は「見込んで補う」とした（「補正する」とも訳せる）。

### ¶46　p.563

> ［欄外：Regnault’s normal air thermometer］§ 24. Without any *thermodynamic* reason for preferring air to mercury as thermometric fluid, Regnault preferred it for two very good reasons. (1) Its expansion is 20 times that of mercury and 160 times the cubical expansion of glass, and therefore with air the error due to irregularity in the expansion of the glass is 20 times smaller than with mercury, and small enough to produce no practical defalcation from absolute accuracy in thermometry, as he found by elaborate and varied trials. So far as this is concerned, some highly expansive organic liquids would answer nearly as well as air for thermometric fluid, and would have the advantage of giving a thermometer much more easily used. (2) For an ultimate standard of reference air has the advantage over organic liquids generally, that different samples of it taken at different times, or in different parts of the world, and purified of water and carbonic acid[注19] by well-known and easily practised processes, are sufficiently uniform to give thermometric results between which the accordance is practically perfect, provided the thermometric plan according to which the different samples are used is the same, or as approximately the same as is easily secured in practice. Two plans for the thermometric use of air naturally present themselves :—(I.) augmentation of volume of air kept in constant pressure; and (II.) augmentation of pressure of air kept in constant volume. Regnault tried both plans, but found that he could only arrange his apparatus to give good results by the second, and on it therefore he founded what he called his “normal air thermometer.” For the sake of perfect definiteness he chose, as the density of the air in his normal thermometer, the density which air has when at the temperature of melting ice and under the pressure of one atmo. He adopted the centigrade scale in respect to the marking of the freezing and boiling points by 0° and 100°; and the principle which he assumed for the reckoning of other temperatures was to call equal those differences of temperature for which differences of pressure of the air in his normal thermometer are equal. Thus he was led to a definition of temperature expressed by the following formula :—
>
> <i>t</i>=100 (<i>p</i> − Π)/(<i>p</i><sub>100</sub> − Π) ,　.　.　.　.　.　.　.　(1),
>
> where Π denotes the pressure one atmo, and <i>p</i> and <i>p</i><sub>100</sub> the pressures of the air of the normal thermometer at the temperatures denoted by <i>t</i> and by 100 respectively, the latter being the temperature of steam issuing from water boiling under the pressure of one atmo. By the most accurate observations which he could make Regnault found for his “normal air” <i>p</i><sub>100</sub> = 1·3665 × Π. Hence his thermometric formula becomes
>
> <i>t</i>=100 (<i>p</i> − Π)/(·3665 × Π) =272·85(<i>p</i>/Π − 1)　.　.　.　.　(2).

［欄外：ルニョーの標準空気温度計］§ 24. ルニョー（Regnault）は、空気を水銀より温度計の流体として好む**熱力学的な**理由は何も持たずに、二つのたいへん良い理由から空気を選んだ。(1) 空気の膨張は水銀の 20 倍、ガラスの体膨張の 160 倍であり、したがって空気を使えば、ガラスの膨張の不規則さによる誤差は水銀のときより 20 分の 1 に小さくなる。それは、彼が念入りでさまざまな試験によって確かめたとおり、温度測定（thermometry）の絶対的な正確さから実際上の欠けを生まないほどに小さい。この点に限れば、膨張の大きい有機液体のいくつかは、温度計の流体として空気とほぼ同じほど役に立ち、しかもはるかに扱いやすい温度計を与えるという利点を持つだろう。(2) 最後の基準として、空気は有機液体一般より次の点で有利である。すなわち、違う時に、あるいは世界の違う所でとった空気の試料も、よく知られた手軽な処理で水と炭酸[注19]を除けば十分にそろっていて、それらから得られる温度の結果は実際上完全に一致する。ただし、それぞれの試料を使う温度測定の方式が同じであるか、実際にたやすく確保できる程度に近く同じであることを条件とする。空気を温度測定に使う方式としては、おのずと二つが考えられる。(I.) 圧力を一定に保った空気の体積の増加と、(II.) 体積を一定に保った空気の圧力の増加である。ルニョーは両方を試みたが、装置が良い結果を出すように組めたのは二つめの方式だけであったので、それに基づいて、彼が「標準空気温度計（normal air thermometer）」と呼んだものを作った。完全に定まった形にするために、彼は標準温度計の中の空気の密度（density）として、空気が融けつつある氷の温度で 1 アトモ（atmo）の圧力のもとにあるときの密度を選んだ。氷点と沸点を 0° と 100° で印す点では、彼は百分目盛り（centigrade scale）に従った。そして、ほかの温度を数えるために置いた原理は、標準温度計の中の空気の圧力（pressure）の差が等しくなる温度の差を、等しいと呼ぶことであった。こうして彼は、次の式で表される温度の定義に導かれた。

<i>t</i>=100 (<i>p</i> − Π)/(<i>p</i><sub>100</sub> − Π) ,　.　.　.　.　.　.　.　(1),

ここで Π は 1 アトモの圧力を表し、<i>p</i> と <i>p</i><sub>100</sub> はそれぞれ <i>t</i> と 100 で表される温度での標準温度計の空気の圧力であり、後者は 1 アトモの圧力のもとで沸騰する水から出る水蒸気（steam）の温度である。ルニョーは、できるかぎり正確な観測によって、彼の「標準空気」について <i>p</i><sub>100</sub> = 1·3665 × Π を得た。したがって彼の温度測定の式は次のようになる。

<i>t</i>=100 (<i>p</i> − Π)/(·3665 × Π) =272·85(<i>p</i>/Π − 1)　.　.　.　.　(2).

訳注：欄外の見出しは誌面で末の点が見えない（誌面のとおり）。小数点は誌面のとおり中黒の形（·3665）で置く。式 (1)・(2) は誌面では分数が上下に組まれている。

### ¶47　p.563

> ［欄外：Regnault’s comparison of thermometers.］§ 25. Regnault compared with his normal air thermometer thermometers on the same plan of constant volume, but with air at other than the normal density of 1 atmo, and with other gases than air; also air and gas thermometers on the plan of constant *apparent* volume as measured in a glass bulb and stem; also a thermometer founded simply on the dilatation of mercury; also thermometers of mercury in different kinds of glass, each graduated on the glass stem with divisions corresponding to exactly equal volumes of the bore; also *overflowing thermometers* (thermomètres à déversement), in which a bulb with a short piece of fine stem was perfectly filled with mercury at 0° and the quantity of mercury expelled by the high temperature to be measured was weighed, instead of being volumetrically measured by divisions of a long stem as in the ordinary thermometer.

［欄外：ルニョーによる温度計の比較］§ 25. ルニョーは、自分の標準空気温度計と、次の温度計を比べた。同じ体積一定の方式で、空気の密度を 1 アトモの標準の密度以外にしたもの、および空気以外の気体を使ったもの。ガラスの球部と管で測った**見かけの**体積を一定にする方式の空気と気体の温度計。水銀の膨張だけに基づく温度計。いろいろな種類のガラスに入れた水銀の温度計で、それぞれガラスの管に、管の内腔のちょうど等しい体積に当たる目盛りを刻んだもの。そして**溢出温度計**（overflowing thermometers・thermomètres à déversement）である。溢出温度計では、細い管を短く付けた球部を 0° で水銀で完全に満たし、測る高い温度で押し出された水銀の量を、ふつうの温度計のように長い管の目盛りで体積として測る代わりに、重さで量った。

訳注：括弧の中のフランス語は誌面で立体。

### ¶48　p.563

> The whole of this thermometric investigation is full of scientific interest, and abounds with results of great practical value in respect even of the minutest details of Regnault’s work. It will be found fully described in the first of his three volumes, entitled *Relation des Expériences entreprises par ordre de Monsieur le Ministre des Travaux Publics et sur la proposition de la Commission centrale des Machines à Vapeur pour Déterminer les Principales Lois et Données Numériques qui entrent dans le Calcul des Machines à Vapeur*, which were published at Paris in 1847, 1862, and 1870. Here we can but state some of the most important of the general conclusions :—

この温度測定の研究は、全体が科学的な興味に満ち、ルニョーの仕事のごく細かな点に至るまで、実用上たいへん価値のある結果にあふれている。その全容は、彼の三巻の書物の第一巻に記されている。題は『蒸気機関の計算に入る主な法則と数値を定めるために、公共事業大臣の命により、蒸気機関中央委員会の提案に基づいて行われた実験の報告』（*Relation des Expériences entreprises par ordre de Monsieur le Ministre des Travaux Publics et sur la proposition de la Commission centrale des Machines à Vapeur pour Déterminer les Principales Lois et Données Numériques qui entrent dans le Calcul des Machines à Vapeur*）で、パリで 1847 年、1862 年、1870 年に出た。ここでは、一般的な結論のうち最も重要なもののいくつかを述べることしかできない。

### ¶49　p.563

> (1) The air thermometers with pressure at 0° of from 44 to 149 centimetres of mercury agreed perfectly with the normal air thermometer calculated according to the same formula (2), and nearly the same numerical coefficient 272·85. A slightly larger value 272·98 (or ·0036632<sup>−1</sup>) gave the best agreement for the 44 c.m. pressure, and the somewhat smaller value 272·7 (or ·003667<sup>−1</sup>) for the pressure 149 c.m.

(1) 0° での圧力が水銀柱 44 センチメートルから 149 センチメートルまでの空気温度計は、同じ式 (2) により、ほぼ同じ数の係数 272·85 で計算すると、標準空気温度計と完全に一致した。44 c.m. の圧力ではわずかに大きい値 272·98（すなわち ·0036632<sup>−1</sup>）が、149 c.m. の圧力ではいくらか小さい値 272·7（すなわち ·003667<sup>−1</sup>）が、最もよく一致した。

### ¶50　p.563

> (2) The hydrogen gas thermometer, with pressure one atmo at 0°, and with its indications calculated according to [p.564] formula (2) but with a different numerical coefficient,[注20] agreed perfectly with the normal air thermometer from 0° to 325°.

(2) 0° で 1 アトモの圧力の水素ガス温度計は、その示度を [p.564] 式 (2) により、ただし別の数の係数[注20]で計算すると、0° から 325° まで標準空気温度計と完全に一致した。

### ¶51　p.564

> (3) The carbonic acid gas thermometer with pressure 46 c.m. at 0°, and its indications calculated with the coefficient 271·59 (·003682<sup>−1</sup>), agreed perfectly with the normal air thermometer from 0° to 308°.

(3) 0° で 46 c.m. の圧力の炭酸ガス温度計は、その示度を係数 271·59（·003682<sup>−1</sup>）で計算すると、0° から 308° まで標準空気温度計と完全に一致した。

### ¶52　p.564

> (4) The carbonic acid gas thermometer with pressure, at 0°, 74 centimetres (or nearly 1 atmo), calculated with the coefficient 270·64 (·003695<sup>−1</sup>) to make it agree with the normal air thermometer at 100°, gave numbers somewhat too large for all temperatures from 200° to 323°. The difference seemed to rise to a maximum at about 180°, when it was about ⅓°, and to diminish so as to be only about <sup>1</sup>/<sub>10</sub>° at the highest temperatures of the comparison. Two sulphurous acid gas thermometers, with pressures 59 c.m. and 75 c.m. at 0°, calculated with coefficients 263·6 (·003794<sup>−1</sup>) and 261·4 (·003825<sup>−1</sup>) respectively to make them agree at 100° with the normal air thermometer, each gave numbers too small for the higher temperatures by differences increasing gradually from ½° at 140° to 3° at 320°.

(4) 0° での圧力が 74 センチメートル（ほぼ 1 アトモ）の炭酸ガス温度計は、100° で標準空気温度計に合うように係数 270·64（·003695<sup>−1</sup>）で計算すると、200° から 323° までのすべての温度で、いくらか大きすぎる数を与えた。差は 180° 付近で最大になり、そのとき約 ⅓° で、それから減って、比べた最も高い温度では約 <sup>1</sup>/<sub>10</sub>° にすぎなくなったように見えた。0° での圧力が 59 c.m. と 75 c.m. の二つの亜硫酸ガス温度計は、100° で標準空気温度計に合うように、それぞれ係数 263·6（·003794<sup>−1</sup>）と 261·4（·003825<sup>−1</sup>）で計算すると、どちらも高い温度で小さすぎる数を与え、その差は 140° での ½° から 320° での 3° までしだいに増えた。

訳注：「200° から 323° まで」と「180° 付近で最大」は誌面のとおり。差が 180° 付近で最大なら、200° より下でも数は大きすぎたことになる。範囲を 200° からとしたわけは、この頁からはわからない。

### ¶53　p.564

> (5) Air and gas thermometers calculated according to differences of pressure of the gas kept at the same apparent volume (that is to say, with the bounding mercury column at a constant mark on the glass stem of the thermometer) gave numbers too small at the higher temperatures by differences gradually increasing up to 2¼° at 350° in the case of *Choisi le Roi* crystal, a hard glass without lead, and to as much as 3¼° in the case of ordinary glass.

(5) 同じ見かけの体積に保った（つまり、境をなす水銀柱を温度計のガラスの管の一定の印に置いた）気体の圧力の差によって計算した空気と気体の温度計は、高い温度で小さすぎる数を与えた。その差はしだいに増え、鉛を含まない硬いガラスであるショワジー・ル・ロワ（*Choisi le Roi*）のクリスタルでは 350° で 2¼° に、ふつうのガラスでは 3¼° にまで達した。

### ¶54　p.564

> In connexion with these observations Regnault remarks that the greatest cause of uncertainty in his air thermometry is the allowance for expansion of the glass. It was only by most carefully made special experiments[注21] on each particular bulb and tube, to determine its expansion throughout the range for which it was to be used, that he succeeded in obtaining the great accuracy which we find in his results, according to which the probable error, whether by his normal air thermometer, or by other air or gas thermometers of those stated above to agree with it perfectly, was not more than from ·1 to ·15 of a degree for any temperature up to 350°.

これらの観測に関連して、ルニョーは、彼の空気による温度測定で最も大きな不確かさのもとはガラスの膨張の補正であると述べている。彼の結果に見られる高い正確さを得られたのは、球部と管の一つ一つについて、使う範囲の全体にわたってその膨張を定めるために、きわめて念入りに行った特別の実験[注21]によってのみであった。その結果によれば、標準空気温度計でも、上で完全に一致すると述べたほかの空気や気体の温度計でも、確率誤差は 350° までのどの温度でも、1 度の ·1 から ·15 を超えなかった。

### ¶55　p.564

> (6) The mercury-in-glass thermometers which Regnault generally used for comparison with his normal air thermometer were overflowing thermometers, because he found that with such he could more easily obtain the very minute accuracy at which he aimed than with the ordinary volumetric thermometers; but the formula by which he calculated temperature from the overflowing thermometer was adapted to give exactly the same result as would have been obtained by the ordinary thermometer with divisions on the stem corresponding to equal volumes of the bore. It must be remembered, however, that this perfect agreement between the volumetric and overflowing thermometers would not be found unless the expansion of the bulb and tube were uniform and isotropic throughout.

(6) ルニョーが標準空気温度計と比べるのにふつう使ったガラス入り水銀温度計は、溢出温度計であった。ふつうの体積式の温度計より、溢出温度計のほうが、彼の狙ったきわめて細かな正確さを得やすいとわかったからである。ただし、溢出温度計から温度を計算する式は、管の内腔の等しい体積に当たる目盛りを管に付けたふつうの温度計で得られるはずの結果と、ちょうど同じ結果を与えるように合わせてあった。とはいえ、体積式の温度計と溢出温度計のこの完全な一致は、球部と管の膨張が全体にわたって一様で等方的でなければ見られないことを忘れてはならない。

### ¶56　p.564

> (7) The general results of Regnault’s comparisons of mercury thermometers with his normal air thermometer were given by himself in a diagram of curves from which the accompanying is copied on a reduced scale (fig. 3). It shows that at a temperature of 320° the independent mercury thermometer stands at 329·8°, the thermometer of mercury in Choisi le Roi crystal at 327·25°, and the thermometer of mercury in ordinary glass at 321·8°; and that the independent mercury thermometer and the mercury in Choisi le Roi crystal stand 10° higher than the normal air thermometer at the temperatures by it of 323° and 345° respectively.

(7) ルニョーが水銀温度計を標準空気温度計と比べた結果の全体は、彼自身が曲線の図で示しており、ここに添える図はそれを縮めて写したものである（図 3）。図によれば、320° の温度で、独立の水銀温度計は 329·8° を、ショワジー・ル・ロワのクリスタルに入れた水銀の温度計は 327·25° を、ふつうのガラスに入れた水銀の温度計は 321·8° を示す。また、独立の水銀温度計とショワジー・ル・ロワのクリスタルに入れた水銀は、標準空気温度計で測ってそれぞれ 323° と 345° の温度のときに、標準空気温度計より 10° 高く立つ。

訳注：誌面のこの所（p.564 右段）に図 3 がある。左右の縁に 0 から 350 ほどまでの温度、上下の縁に 10 から 0 までの差の目盛りを持つ方眼に、各温度計の示度の差を表す数本の曲線を描いた図である（曲線の名札は誌面で読めないほど小さい）。independent mercury thermometer は § 25 の「水銀の膨張だけに基づく温度計」を指す語で、「独立の水銀温度計」と訳す。

### ¶57　p.564

> ［欄外：Absolute expansion of mercury thermometer.］§ 26. The curve for the independent mercury thermometer is merely Regnault’s graphic representation of his experiments on the absolute expansion of mercury (*Relation des Expériences*, vol. i. p. 328). It shows that the addition of bulk given to the same mass of mercury under constant pressure by elevation of temperature is for the same difference of temperatures as indicated by his normal air thermometer regularly greater and greater the higher the temperature.

［欄外：水銀の絶対膨張による温度計］§ 26. 独立の水銀温度計の曲線は、ルニョーが水銀の絶対膨張について行った実験を、図に表したものにすぎない（『実験の報告』第一巻 p.328）。それによれば、一定の圧力のもとで同じ質量の水銀に温度を上げて与えられる体積の増しは、標準空気温度計で示される同じ温度の差について、温度が高いほど規則正しく大きくなる。

訳注：欄外の見出しは誌面で「thermo meter.」と行が分かれている。

### ¶58　p.564

> § 27. It is interesting to see by the diagram that at the high temperatures all the mercury thermometers keep nearer to the air thermometer than does the independent mercury thermometer, and that the mercury in ordinary soft glass keeps much nearer to the air thermometer than does the mercury in the hard Choisi le Roi glass. We infer that, still reckoning temperature by the air thermometer, we have regular augmentation of expansion at the high temperatures in all the different glasses, each greater than the augmentation of expansion of mercury, and that this augmentation is greater in the soft ordinary glass than in the hard Choisi le Roi glass, being in the ordinary glass great enough to overcompensate in the resulting thermometric indication the augmenting expansion of the mercury from 100° to 245°; while above 245° in the ordinary glass thermometer, and at all temperatures above 100° in the Choisi le Roi thermometer, the compensation is only partial. Between 0° and 100° the independent mercury thermometer stands regularly lower than the air thermometer by as great a difference as ·35° at 50°, where it is a maximum. The curves for the mercury-in-glass thermometers are not shown between 0° and 100°, but it is clear from the diagram that the Choisi le Roi thermometer must, like the independent mercury thermometer, stand lower than the air thermometer, but by a smaller difference, probably only about ·2° at 50°; and the ordinary glass thermometer higher than the air thermometer from 0° to 100° by a difference which may be ·2° or ·3° at 50°. This last inference from the diagram is confirmed by Regnault’s table of results facing page 227 of his first volume.

§ 27. 図を見ると、高い温度では、すべての水銀温度計が独立の水銀温度計より空気温度計の近くにとどまり、ふつうの軟らかいガラスに入れた水銀は、硬いショワジー・ル・ロワのガラスに入れた水銀よりずっと空気温度計の近くにとどまることがわかり、興味深い。ここから次のように推論する。温度を引き続き空気温度計で数えるとすると、高い温度では、どのガラスにも膨張の規則正しい増しがあり、そのどれもが水銀の膨張の増しより大きい。そしてこの増しは、硬いショワジー・ル・ロワのガラスより軟らかいふつうのガラスで大きい。ふつうのガラスでは、100° から 245° まで、温度計の示度の上で、水銀の増していく膨張を補って余りあるほど大きい。一方、ふつうのガラスの温度計では 245° より上で、ショワジー・ル・ロワの温度計では 100° より上のすべての温度で、補いは部分的にすぎない。0° と 100° のあいだでは、独立の水銀温度計は空気温度計より規則正しく低く立ち、その差は 50° で最大の ·35° に達する。ガラス入り水銀温度計の曲線は 0° と 100° のあいだでは示されていないが、図から明らかに、ショワジー・ル・ロワの温度計は、独立の水銀温度計と同じく空気温度計より低く立つはずで、ただし差はもっと小さく、50° でおそらく約 ·2° にすぎない。ふつうのガラスの温度計は 0° から 100° まで空気温度計より高く立ち、その差は 50° で ·2° か ·3° であろう。この最後の推論は、ルニョーの第一巻の 227 ページの向かいにある結果の表によって確かめられる。

### ¶59　p.564

> ［欄外：Ordinary scientific thermometer of mercury in glass.］§ 28. In the best modern thermometers the graduations are actually engraved on the glass; but in most popular thermometers, and in many for scientific investigation, they are on an attached scale of wood, or ivory, or brass, or paper. Some of the best popular thermometers are the German bath thermometers, in which the graduation is on a paper scale guarded by being enclosed in a wide glass tube hermetically sealed round the stem and over the bulb of the glass which contains the mercury, in the manner shown in fig. 4. [p.565] The graduation is clearer and more easily read in this kind of thermometer than in any other. The complete protection of the paper scale against damp and damage afforded by its hermetically sealed glass envelope gives a perennially enduring quality to this form of thermometer,[注22] such as is possessed by no others except those graduated on the glass; and the lightness of the paper renders its proper attachment to the inner stem, by gum or otherwise, thoroughly trustworthy, when once well done by the maker of the instrument. For scientific purposes the paper scale was too cheap, and common, and good, to satisfy the ideas of those instrument makers who in Germany and France substituted the heavy graduated slab of opal glass for the paper, while still adhering to the bath thermometer pattern in hermetically enclosing this scale in an outer containing glass tube,—very unnecessarily, as the glass scale, unlike the paper scale, does not require any such protection.

［欄外：ガラス入り水銀のふつうの科学用温度計］§ 28. 最上の現代の温度計では、目盛りはガラスにじかに刻まれている。しかし、たいていの一般向けの温度計や、科学の研究用の多くの温度計では、目盛りは木や象牙や真鍮や紙の、取り付けた目盛り板の上にある。一般向けで最上のものの一つはドイツの湯温計（bath thermometer）で、図 4 に示すように、目盛りは紙の目盛り板の上にあり、それを、水銀の入ったガラスの管のまわりと球部の上を覆って封じ切った太いガラス管の中に入れて守っている。[p.565] この種の温度計では、目盛りはほかのどの温度計よりはっきりして読みやすい。紙の目盛りは封じ切ったガラスの覆いで湿気と損傷から完全に守られるので、この形の温度計は、ガラスに目盛りを刻んだもののほかにはどれも持たない、いつまでも長もちする性質を得ている[注22]。また紙は軽いので、ゴムのりなどで内側の管にきちんと付けたものは、作り手が一度うまく付けさえすれば、十分に信頼できる。科学の用途には、紙の目盛りは安く、ありふれていて、しかも良すぎたため、ドイツとフランスのある器械職人たちの考えを満たさなかった。彼らは紙の代わりに乳白ガラスの重い目盛り板を使い、それでも湯温計の型にこだわって、この目盛り板を外側の容器のガラス管に封じ込めた。ガラスの目盛り板は、紙の目盛りと違って、そのような保護をまったく要しないのだから、これはまったく無用のことであった。

訳注：欄外の見出しは p.565 の左段、この段の後ろの部分（「For scientific purposes …」の行）の脇にある。誌面の p.564 右段のこの所に図 4（紙の目盛りをガラス管に封じたドイツの湯温計）が、p.565 左段の右脇に図 5（目盛りを管のガラスに刻んだ細長い温度計）がある。bath thermometer は「浴用温度計」とも訳せる。

### ¶60　p.565

> This is now, however, a thing of the past. At the present time all high-class scientific thermometers are graduated on the glass of the stem without any attached scale of other material. Except in respect to ease of reading the indications this simplest form is, both for popular and for scientific purposes, superior even to the German bath thermometer with hermetically sealed paper scale; and this will be the form intended when we speak of a mercury thermometer, or a spirit thermometer, or a liquid thermometer, without any special qualification.

しかし、これはもう過去のことである。今では、上等の科学用温度計はすべて、ほかの材料の目盛り板を付けずに、管のガラスに目盛りを刻んでいる。示度の読みやすさを除けば、この最も簡単な形は、一般向けにも科学の用途にも、紙の目盛りを封じ切ったドイツの湯温計にさえまさる。以下で特に断らずに水銀温度計、アルコール温度計（spirit thermometer）、液体温度計と言うときは、この形を指す。

### ¶61　p.565

> § 29. *Properties of Matter concerned in Liquid Thermometers.*—The indications of the liquid thermometer depend not only upon the expansion of the liquid with heat; they are seriously modified by the expansion experienced also by the containing solid. The instrument in fact consists of a glass measure measuring the bulk of a liquid. If the bulk of the hollow space in the glass and the bulk of the liquid expand by the same amount, the apparent bulk of the liquid as thus measured will remain unchanged. Now, supposing the glass to be perfectly homogeneous and isotropic (see art. ELASTICITY, §§ 38, 39, and chap. i. of Mathematical Theory), and the bulb to be free from internal strain, the glass will, when warmed uniformly, expand equally in all directions, and the volume of the hollow space will be altered in the same ratio as the volume of the glass itself. Hence the indications of the thermometer depend on a difference between the expansion of the glass and the expansion of the liquid.

§ 29. **液体温度計にかかわる物質の性質**液体温度計の示度は、液体が熱で膨張することだけで決まるのではない。容器である固体もまた膨張し、それによって示度は大きく変わる。この器械は、実のところ、液体の体積（bulk）を測るガラスの升である。ガラスの中の空所の体積と液体の体積が同じだけ膨張すれば、こうして測った液体の見かけの体積は変わらない。いま、ガラスが完全に均質で等方的であり（項目 ELASTICITY の §§ 38, 39 と、Mathematical Theory の第 1 章を見よ）、球部に内部のひずみが無いとすれば、ガラスは一様に温められたとき、どの向きにも等しく膨張し、空所の体積はガラスそのものの体積と同じ比で変わる。したがって温度計の示度は、ガラスの膨張と液体の膨張の差によって決まる。

訳注：小見出しは誌面で斜体。訳では太字で置く。ELASTICITY は誌面で小さな大文字。

### ¶62　p.565

> § 30. To define exactly the indications of a thermometer founded on the expansion of a fluid, let the volume of the bore of the stem between two consecutive divisions be called for brevity a *degree measure*. The degree measure is habitually made as nearly as possible equal throughout the scale in the best mercury-in-glass thermometers; and, as we shall see (§ 62), it ought to be so in an air thermometer to give indications agreeing with the absolute thermodynamic scale nearly enough for the most accurate practical thermometry. But in practical spirit-thermometers the divisions are made to correspond as nearly as may be to degrees of a standard mercury or air thermometer, and the degree measures are therefore (Table II. below) larger and larger from the lower to the upper end of the scale. For the purpose, however, of comparing the thermometric performances of different liquids, we shall suppose the degree measure to be of equal volume throughout the scale in each case.

§ 30. 流体の膨張に基づく温度計の示度を正確に定義するために、管の内腔の、隣り合う二つの目盛りのあいだの体積を、短く**度容積**（degree measure）と呼ぶことにする。最上のガラス入り水銀温度計では、度容積は目盛りの全体にわたってできるだけ等しく作るのが習いである。また、のちに見るように（§ 62）、空気温度計では、最も正確な実用の温度測定に足るほど熱力学的な絶対目盛り（absolute thermodynamic scale）に合う示度を与えるには、そうでなければならない。しかし実用のアルコール温度計では、目盛りはできるだけ標準の水銀温度計か空気温度計の度に合うように作られ、そのため度容積は（下の表 II）目盛りの下の端から上の端へ向かってしだいに大きくなる。しかし、いろいろな液体の温度計としての働きを比べるために、ここではどの場合も度容積が目盛りの全体にわたって等しい体積であると仮定する。

### ¶63　p.565

> Let N be the number of degree measures contained in the volume of the bulb and stem up to the point marked zero on the scale; and let D<sub><i>t</i></sub> denote the volume, at any temperature <i>t</i>, of the degree measure reckoned in absolute units of volume. The volume of the bulb and stem up to zero will be ND<sub><i>t</i></sub>. On the supposition of perfect isotropy and freedom from strain in the glass, N will be independent of the temperature and D<sub><i>t</i></sub>/D<sub>o</sub> will be the ratio of the volume of any portion of the glass at temperature <i>t</i> to its volume at the temperature called zero, if D<sub>o</sub> denote the volume of the degree measure when the glass is at this zero temperature. Let now L<sub><i>t</i></sub> and L<sub>o</sub> denote the volumes of the whole liquid in a thermometer at the two temperatures <i>t</i> and 0; we have L<sub>o</sub>=ND<sub>o</sub>. And if <i>s</i> be the number of scale divisions marking the place of the liquid surface in the thermometer tube, we have L<sub><i>t</i></sub>=(N+<i>s</i>)D<sub><i>t</i></sub>. Hence L<sub><i>t</i></sub>/L<sub>o</sub>=(1+<i>s</i>/N)D<sub><i>t</i></sub>/D<sub>o</sub>. Hence <i>s</i>=N((L<sub><i>t</i></sub>/L<sub>o</sub>)/(D<sub><i>t</i></sub>/D<sub>o</sub>) − 1). Hence, if E′<sub><i>t</i></sub> denote augmentation of bulk of the liquid, and E<sub><i>t</i></sub> augmentation of bulk of each degree-division of the stem, when temperature is raised from 0 to <i>t</i>, each reckoned in terms of the bulk at zero temperature, we have
>
> <i>s</i>=N((1+E<sub><i>t</i></sub>)/(1+E′<sub><i>t</i></sub>) − 1)= N (E<sub><i>t</i></sub> − E′<sub><i>t</i></sub>)/(1+E′<sub><i>t</i></sub>).

N を、目盛りの零の印までの球部と管の体積に含まれる度容積の数とし、D<sub><i>t</i></sub> を、任意の温度 <i>t</i> での度容積の体積を体積の絶対単位で数えたものとする。零までの球部と管の体積は ND<sub><i>t</i></sub> である。ガラスが完全に等方的でひずみが無いと仮定すれば、N は温度によらず、D<sub>o</sub> をガラスが零の温度にあるときの度容積の体積とすると、D<sub><i>t</i></sub>/D<sub>o</sub> は、ガラスの任意の部分の温度 <i>t</i> での体積と、零と呼ぶ温度での体積の比である。次に L<sub><i>t</i></sub> と L<sub>o</sub> を、温度計の中の液体全体の、二つの温度 <i>t</i> と 0 での体積とする。すると L<sub>o</sub>=ND<sub>o</sub> である。また <i>s</i> を、温度計の管の中で液面の位置を印す目盛りの数とすると、L<sub><i>t</i></sub>=(N+<i>s</i>)D<sub><i>t</i></sub> である。よって L<sub><i>t</i></sub>/L<sub>o</sub>=(1+<i>s</i>/N)D<sub><i>t</i></sub>/D<sub>o</sub>。よって <i>s</i>=N((L<sub><i>t</i></sub>/L<sub>o</sub>)/(D<sub><i>t</i></sub>/D<sub>o</sub>) − 1)。したがって、温度を 0 から <i>t</i> まで上げたときの、液体の体積の増しを E′<sub><i>t</i></sub>、管の一度ごとの目盛りの体積の増しを E<sub><i>t</i></sub> とし、どちらも零の温度での体積を単位として数えると、次を得る。

<i>s</i>=N((1+E<sub><i>t</i></sub>)/(1+E′<sub><i>t</i></sub>) − 1)= N (E<sub><i>t</i></sub> − E′<sub><i>t</i></sub>)/(1+E′<sub><i>t</i></sub>)

訳注：この段は誌面で小さな活字。添字の o は誌面で小さな o の形（零の温度を指す）。式の中の (L<sub><i>t</i></sub>/L<sub>o</sub>)/(D<sub><i>t</i></sub>/D<sub>o</sub>) は誌面では上下に組まれている。最後の式は誌面のとおり。計算では、L<sub><i>t</i></sub>/L<sub>o</sub>=1+E′<sub><i>t</i></sub>、D<sub><i>t</i></sub>/D<sub>o</sub>=1+E<sub><i>t</i></sub> を前の式に入れて <i>s</i>=N((1+E′<sub><i>t</i></sub>)/(1+E<sub><i>t</i></sub>) − 1)= N (E′<sub><i>t</i></sub> − E<sub><i>t</i></sub>)/(1+E<sub><i>t</i></sub>) になり、誌面の式は E と E′ が入れ替わっている。誌面の式のままでは、液体が管より多く膨張するとき <i>s</i> が負になる。直前の定義の E と E′ を入れ替えて読んでも、式と定義は合う。

### ¶64　p.565

> This is the formula for the ordinary liquid thermometer. It is also applicable to the constant pressure air thermometer, in which, with proper instrumental means to keep the pressure constant, air is allowed to expand or contract with elevation or depression of temperature, and its volume is measured in a properly shaped glass measuring vessel. We may arbitrarily determine to take <i>s</i> as the numeric for the temperature which is indicated by any one particular thermometer of this kind, for instance, a methyl butyrate thermometer, or an alcohol thermometer, or a mercury or an air thermometer. But if <i>s</i>=<i>t</i> for any one individual thermometer, it cannot be *exactly* so for any other. In the first advances towards accurate thermometry it was taken so for *the* mercury-in-glass thermometer, and by general consent it was continued so until it was found (§ 25) that different mercury-in-glass thermometers, each made with absolute accuracy, differ largely in their reckonings of temperature.

これが、ふつうの液体温度計の式である。この式は、圧力一定の空気温度計にもあてはまる。その温度計では、圧力を一定に保つ適当な器械の手だてを用い、空気を温度の上がり下がりにつれて膨張・収縮させ、その体積を適当な形のガラスの計量容器で測る。この種の特定の一つの温度計、たとえば酪酸メチルの温度計、アルコール温度計、水銀温度計、空気温度計のどれかが示す温度の数として、<i>s</i> をとると任意に決めてよい。しかし、ある一つの温度計について <i>s</i>=<i>t</i> とすれば、ほかのどの温度計についても**正確に**そうはなりえない。正確な温度測定へ向けた最初の歩みでは、**あの**ガラス入り水銀温度計についてそうとられ、皆の同意によってそのまま続けられた。それは、それぞれ絶対的な正確さで作られた別々のガラス入り水銀温度計が、温度の数え方で大きく食い違うことがわかる（§ 25）までであった。

訳注：誌面の斜体の *the* は、訳では「あの」を太字にして表す。

### ¶65　p.565

> ［欄外：Thermometer defined to make constant the specific heat of water.］§ 31. *Numerical Thermometry.*—In § 12 above, a perfectly definite and very simple basis for numerical thermometry was described, not as having been adopted in practice, but as an illustration of a very general principle upon which reckoning of temperature may be done in numbers. The principle is this. Two definite temperatures depending on properties of some particular substance or substances are first fixed upon and marked by two arbitrary numbers,—as, for instance, the temperature of melting ice marked zero, and the temperature of steam issuing from boiling water under atmospheric pressure of exactly one atmo, marked 100. Then any intermediate temperature <i>t</i> is obtained by taking <i>t</i> parts of water at 100° and (100 − <i>t</i>) parts at 0° and mixing them together. As said in § 12 this method is limited to temperatures at which liquid water can be obtained, and therefore practically it is only applicable between the melting point of ice and the boiling point of water, under ordinary atmospheric pressure.

［欄外：水の比熱を一定にするように定めた温度計］§ 31. **数による温度測定**上の § 12 では、数による温度測定のための、完全に定まった、たいへん簡単な土台を述べた。それは実際に採られたものとしてではなく、温度を数で数えることのできる、たいへん一般的な原理の例として述べたのである。その原理はこうである。まず、ある特定の物質（一つまたはいくつか）の性質による二つの定まった温度を選び、任意の二つの数で印す。たとえば、融けつつある氷の温度を零と印し、ちょうど 1 アトモの大気圧のもとで沸騰する水から出る水蒸気の温度を 100 と印す。すると、そのあいだの任意の温度 <i>t</i> は、100° の水を <i>t</i> 部と 0° の水を (100 − <i>t</i>) 部とって混ぜることで得られる。§ 12 で述べたように、この方法は液体の水が得られる温度に限られ、したがって実際には、ふつうの大気圧のもとでの氷の融点と水の沸点のあいだでしか使えない。

訳注：小見出しは誌面で斜体。訳では太字で置く。

### ¶66　p.565

> ［欄外：Thermometry by mixtures.］§ 32. Any other liquid of permanent chemical constitution might be used instead of water as the thermometric substance in thermometry founded on mixtures; so even might a powdered solid. Oil if used instead of water would have the advantage of being available for higher temperatures; but want of perfect definiteness and constancy of chemical constitution is a fatal disqualification for it as the fundamental thermometric substance for ther- [p.566] mometry by mixtures. Liquid mercury might be used with the advantage of being available for both higher and lower temperatures than water, through a much wider whole range indeed than either water or oil. For use as thermometric substance for the method of mixtures both water and mercury, in the conditions of approximate purity in which they are easily obtained in abundance, have a paramount advantage over all other liquids, in near enough approximation to perfect definiteness and constancy of constitution to give practically perfect thermometric results.

［欄外：混合による温度測定］§ 32. 混合に基づく温度測定では、化学的な組成の変わらない液体であれば、水の代わりにどれを温度測定の物質として使ってもよい。粉にした固体でさえよい。油を水の代わりに使えば、より高い温度まで使えるという利点がある。しかし、化学的な組成が完全には定まらず一定でないことは、混合による温度測定の [p.566] 根本の温度測定の物質としては、致命的な欠格である。液体の水銀を使えば、水より高い温度にも低い温度にも使え、実際、全体として水や油のどちらよりもずっと広い範囲で使えるという利点がある。混合の方法で温度測定の物質として使うには、水と水銀は、たやすく大量に得られるほどの近似的な純度の状態で、組成の完全な定まりと一定さに十分近く、実際上完全な温度測定の結果を与える点で、ほかのすべての液体にはるかにまさる。

### ¶67　p.566

> ［欄外：Different equally permissible thermometric assumptions.］［欄外：Each founded on a particular property of a particular substance.］§ 33. In §§ 12, 24, 25, 30, 31, 32, several distinct definitions of numerical reckoning of temperature have been given. In each of these the differences of temperature which are to be called equal are defined specially, and this is the essence of the thermometric scale in each case (the marking of 0° and 100° for the “freezing” and “boiling” points being common to all as a matter of practical usage and not an essential of the thermometric principle in any case). Thus in §§ 12, 31, and 32 differences of temperature are called equal which are produced by the communication of equal quantities of heat to a given quantity of the particular thermometric substance chosen—water, for example, or mercury; in other words (§ 68 below), this thermometric system is chosen so as to make the specific heat of a particular thermometric substance the same for all temperatures. Again in § 24 differences of temperature are called equal for which the differences of pressure are equal in air of the particular density which air has if its pressure is one atmo when its temperature is “freezing.” This is Regnault’s “normal thermometry.” In § 25 (1), (2), (3), (4), other reckonings of temperature differing essentially from this, though, as Regnault’s experiments proved, by but very small differences, are given simply by the substitution of air of other than Regnault’s normal density, and of other gases than air, for the air of Regnault’s normal thermometer. In § 25 (5) a thermometry founded on a complex coefficiency of change of pressure and volume of a gas and change of volume of some one particular glass vessel is defined and compared with Regnault’s normal thermometry; and in § 25 (6) and (7) the same is done for the ordinary mercury-in-glass thermometer, which depends on a coefficiency of glass and mercury leading to the reckoning of temperature defined in § 30. Again in § 26 and § 24 (I.) is indicated a system of thermometry founded on the absolute dilatation of some fluid, such as mercury or alcohol or butyrate of oxide of methyl or other permanent liquid or air, at some constant pressure, such as one atmo, with equal differences of temperature defined as those which give equal dilatations of the particular substance chosen as the thermometric fluid.

［欄外：等しく許される、いくつもの温度測定の仮定。］［欄外：どれも、ある特定の物質のある特定の性質に基づく。］§ 33. §§ 12, 24, 25, 30, 31, 32 では、温度を数で数えることについて、いくつかの別々の定義を与えてきた。そのどれにおいても、等しいと呼ぶべき温度の差がそれぞれ特別に定められており、これがそれぞれの場合の温度の目盛り（thermometric scale）の本質である（「氷点」と「沸点」に 0° と 100° を付けることは、実用上の慣わしとしてすべてに共通しているが、どの場合でも温度測定の原理の本質ではない）。すなわち、§§ 12, 31, 32 では、選んだ特定の温度測定の物質（たとえば水、あるいは水銀）の一定量に、等しい熱量（quantity of heat）を与えて生じる温度の差を、等しいと呼ぶ。言い換えれば（下の § 68）、この温度測定の体系は、ある特定の温度測定の物質の比熱（specific heat）が、すべての温度で同じになるように選ばれている。また § 24 では、空気の圧力が、その温度が「氷点」のときに 1 アトモ（atmo）であるような、特定の密度の空気において、圧力の差が等しくなる温度の差を、等しいと呼ぶ。これがルニョー（Regnault）の「標準の温度測定」である。§ 25 の (1), (2), (3), (4) では、これと本質的に異なる、ほかの温度の数え方が与えられている。ただし、ルニョーの実験が示したとおり、その違いはごく小さい。それらは、ルニョーの標準の温度計の空気の代わりに、ルニョーの標準の密度と異なる密度の空気や、空気以外の気体を置くだけで得られる。§ 25 (5) では、気体の圧力と体積の変化と、ある一つの特定のガラスの容器の体積の変化とが複合した係わり合いに基づく温度測定を定め、ルニョーの標準の温度測定と比べた。§ 25 (6) と (7) では、ふつうのガラスの中の水銀の温度計について同じことをした。この温度計は、ガラスと水銀の係わり合いに依っており、§ 30 で定めた温度の数え方に導く。さらに § 26 と § 24 (I.) では、水銀・アルコール・酪酸メチル（butyrate of oxide of methyl）、そのほかの変わらない液体、あるいは空気のような、ある流体の、一定の圧力（たとえば 1 アトモ）のもとでの絶対的な膨張に基づく温度測定の体系を示した。そこでは、温度測定の流体として選んだ特定の物質に等しい膨張を与える温度の差を、等しい温度の差と定めている。

訳注：「atmo」は誌面の語で、1 気圧にあたる圧力の単位の呼び名として「アトモ」と音で写した。「coefficiency」は「係わり合い（共同の作用）」と訳したが、「共働」とも訳せる。「§ 24 (I.)」は誌面ではローマ数字の I に見える（(1.) の意とも読める）。

### ¶68　p.566

> ［欄外：Preliminary for thermodynamic definition of temperature.］§ 34. Each of all these different definitions of temperature is founded on some particular property of a particular substance. A thermometer graduated to fulfil one of the definitions for one particular substance would not agree with another thermometer graduated according to the same definition for another substance, or according to some of the other definitions. A much more satisfactory foundation for thermometry is afforded by thermodynamic science, which (see THERMODYNAMICS) gives us a definition of temperature depending on certain thermodynamic properties of matter in such a manner that if a thermometer is graduated according to it from observation of one class of thermal effects in one particular substance, it will agree with a thermometer graduated according to the same thermodynamic law from the same class of effects in any other substance, or from the same or from some other class of effects in another substance. Thus we have what is called the absolute thermodynamic scale. This scale is now in modern thermal science the ultimate scale of reference for all thermometers of whatever kind (§ 67). It is defined in §§ 35 and 37 after the following preliminary. A piece of matter which we shall call the “thermometric body” or “thermometric substance” must be given, and at each instant it must be throughout at one temperature, whatever operations we perform upon it. For simplicity we shall suppose it to be of one substance throughout. It may be all solid, or it may be partly solid and the remainder gaseous (as the contents of a wholly frozen cryophorus[注23] or any other form of closed vessel full of ice and vapour of water, but with no air); or it may at one particular temperature in the course of its use be partly solid and partly liquid and partly gaseous (as the contents of a partially frozen cryophorus); or it may be partially liquid and partially gaseous (as the contents of an unfrozen cryophorus or of a “philosopher’s hammer”);[注24] or it may be all liquid; or it may be all gas; or it may be all fluid at a temperature above the Andrews “critical temperature.”[注25] If it be all solid it may be under any homogeneous stress (ELASTICITY, Mathematical Theory, part i., chap. i.); but in any case we suppose for simplicity the stress to be homogeneous throughout, and therefore if the thermometric body be partly solid and partly fluid, the stress in the solid as well as in the fluid must be *uniform pressure in all directions.* To avoid excluding the case of all solid from our statements, we shall use generally the word *stress*, which will mean normal pressure reckoned in number of units of force per unit of area in every case in which the whole or any part of the thermometric body is fluid, and will denote this or any other possible stress when the thermometric body is all solid.

［欄外：温度の熱力学的な定義のための前置き。］§ 34. これらの異なる温度の定義は、どれも、ある特定の物質のある特定の性質に基づいている。ある一つの特定の物質について、定義の一つを満たすように目盛りを付けた温度計は、同じ定義に従ってほかの物質について目盛りを付けた温度計とも、ほかの定義のどれかに従って目盛りを付けた温度計とも一致しない。温度測定のはるかに満足のいく基礎は、熱力学の学問が与える。熱力学は（「THERMODYNAMICS」〔熱力学〕の項を見よ）、物質のある熱力学的な性質に依る温度の定義を与える。その定義は、ある一つの特定の物質の、ある一つの種類の熱の効果を観測して、この定義に従って目盛りを付けた温度計が、同じ熱力学の法則に従って、ほかのどの物質の同じ種類の効果から目盛りを付けた温度計とも、また別の物質の同じ種類、あるいは別の種類の効果から目盛りを付けた温度計とも一致する、というしかたになっている。こうして、熱力学的な絶対目盛り（absolute thermodynamic scale）と呼ばれるものが得られる。この目盛りは、今日の熱の学問において、どんな種類の温度計にとっても、最終的に照らし合わせる基準の目盛りである（§ 67）。これを、次の前置きのあとで §§ 35 と 37 で定義する。「温度測定の物体」または「温度測定の物質」と呼ぶ一片の物質が与えられねばならない。そして、それにどんな操作を加えても、各瞬間にそれは全体が一つの温度になっていなければならない。簡単のため、それは全体が一つの物質でできているとする。それは全部が固体でもよく、一部が固体で残りが気体でもよい（完全に凍った寒冰器（cryophorus）[注23]の中身や、氷と水の蒸気（vapour）で満たされ空気を含まない、ほかのどんな形の閉じた容器の中身のように）。あるいは、使っている途中のある特定の温度で、一部が固体、一部が液体、一部が気体であってもよい（一部が凍った寒冰器の中身のように）。あるいは、一部が液体で一部が気体であってもよい（凍っていない寒冰器や「哲学者の槌（philosopher’s hammer）」の中身のように）[注24]。あるいは全部が液体でも、全部が気体でもよい。あるいは、アンドリューズ（Andrews）の「臨界温度」より上の温度で、全部が流体であってもよい[注25]。全部が固体なら、どんな一様な応力（stress）のもとにあってもよい（「ELASTICITY」〔弾性〕の項、Mathematical Theory〔数理の理論〕、第 i 部第 i 章）。しかし、どの場合でも、簡単のため、応力は全体にわたって一様であるとする。したがって、温度測定の物体の一部が固体で一部が流体なら、固体の中の応力も流体の中の応力も、*すべての方向に一様な圧力*でなければならない。全部が固体の場合を述べることから外さないように、*応力*という語を広く用いる。この語は、温度測定の物体の全部または一部が流体であるどの場合にも、単位面積あたりの力の単位の数で数えた垂直の圧力を意味し、温度測定の物体が全部固体のときには、これ、またはほかのありうる応力を表すものとする。

訳注：「cryophorus」は「寒冰器」と訳した（「クリオフォラス」と音で写すこともできる）。「philosopher’s hammer」は「哲学者の槌」と直訳した（「水槌」とも訳せる）。「stress」は「応力」と訳した。

### ¶69　p.566

> ［欄外：First definition:—by ratio of two temperatures.］［欄外：Carnot’s thermodynamic cycle generalized.］§ 35. (1) Alter the bulk or shape of the thermometric substance till it becomes warmer to any desired degree. (2) Keeping it now at this higher temperature, alter bulk or shape farther, and generate the heat which the substance takes to keep its temperature constant, by stirring water, or a portion of the substance itself, if it is partly fluid, and measure the quantity of work spent in this stirring. (3) Bring it back towards its original bulk and shape till it becomes cooled to its original temperature. (4) Keeping it at this temperature, reduce it to its original bulk and shape, carrying off, by a large quantity of water, the heat which it must part with to prevent it from becoming warmed. Find by a special experiment how much work must be done to give an equal amount of heat to an equal amount of water by stirring. Then the ratio of the first measured quantity of work to the second is the ratio of the higher temperature to the lower on the absolute thermodynamic scale.

［欄外：第一の定義。二つの温度の比による。］［欄外：カルノー（Carnot）の熱力学的なサイクルを一般にしたもの。］§ 35. (1) 温度測定の物質の体積（bulk）または形を変えて、望むだけ温かくなるようにする。(2) 今度はこの高い温度に保ったまま、体積または形をさらに変え、物質が温度を一定に保つために取り込む熱を、水を、あるいは物質が一部流体であればその物質自身の一部を、かき混ぜることで生み出し、このかき混ぜに費やした仕事（work）の量を測る。(3) もとの体積と形のほうへ戻していき、もとの温度まで冷えるところまでにする。(4) この温度に保ったまま、もとの体積と形に戻す。そのとき、物質が温まらないように手放さねばならない熱を、多量の水で運び去る。別の実験で、等しい量の水にかき混ぜによって等しい量の熱を与えるには、どれだけの仕事をしなければならないかを求める。すると、はじめに測った仕事の量と二つめの仕事の量の比が、熱力学的な絶対目盛りの上での、高い温度と低い温度の比である。

訳注：「bulk」は「体積」と訳した（「かさ」とも訳せる）。

### ¶70　p.566

> § 36. The following is equivalent to § 35, and is more convenient for analytical use. It is derived from § 35 by supposing the first and third operations to be so small that the ratio defined as the ratio of the two temperatures is infinitely nearly unity, and conversely § 35—our first form of definition of absolute temperature—may be derived from the second, which is to be now given, by passing through a finite range of temperature by successive infinitesimal steps, and applying the second definition to each step.

§ 36. 次のものは § 35 と同等であり、解析に用いるにはより便利である。これは § 35 から、第一と第三の操作をごく小さくして、二つの温度の比として定めた比が限りなく 1 に近くなるとすることで導かれる。逆に、§ 35（絶対温度の定義の第一の形）は、これから与える第二の形から、有限の温度の範囲を無限小の段を次々に踏んで通り、各段に第二の定義を当てはめることで導くことができる。

### ¶71　p.566

> ［欄外：Second definition of absolute temperature:—by ratio of an infinitesimal difference of temperatures to whole temperature.］§ 37. Let the thermometric body be infinitesimally warmed by stirring a portion or the whole of itself if it be partially or wholly fluid, or by stirring a quantity of fluid in space around it if it be all solid; and during the process let the stress upon the body be kept unchanged. The body expanding or contracting or changing its shape with the heat, as the case may be, does work upon the surrounding material by which its stress is maintained. [p.567] Find the ratio of the amount of work thus done to the amount of work spent in the stirring. For brevity we shall call this the work-ratio. Again, let the stress be infinitesimally increased, the thermometric body being now for the time enclosed in an impermeable envelope so that it may neither gain nor lose caloric. It will rise (or fall)[注26] in temperature in virtue of the augmentation of stress. *The ratio of this infinitesimal elevation of temperature to the whole absolute temperature is equal to the work-ratio multiplied into the ratio of the infinitesimal augmentation of stress to the whole stress.*

［欄外：絶対温度の第二の定義。温度の無限小の差と温度全体との比による。］§ 37. 温度測定の物体を、それが一部または全部流体であれば、その一部または全部をかき混ぜることで、全部固体であれば、まわりの空間にある流体をかき混ぜることで、無限小だけ温める。その過程のあいだ、物体にかかる応力は変えずに保つ。物体は熱によって、場合に応じて膨らみ、縮み、あるいは形を変え、その応力を保っているまわりの物質に仕事をする。[p.567] こうしてなされた仕事の量と、かき混ぜに費やした仕事の量との比を求める。簡単のため、これを仕事比（work-ratio）と呼ぶ。次に、温度測定の物体を、今度はしばらく、熱素（caloric）を得も失いもしないように、通さない覆いに閉じ込めて、応力を無限小だけ増す。物体は応力の増加によって温度が上がる（または下がる）[注26]。*この温度の無限小の上昇と絶対温度（absolute temperature）全体との比は、仕事比に、応力の無限小の増加と応力全体との比を掛けたものに等しい。*

訳注：「caloric」は訳語の表のとおり「熱素」と訳した。ここでは「熱」とほぼ同じ意味で使われている語とも読める。「work-ratio」は「仕事比」と訳した。

### ¶72　p.567

> § 38. To show how our definition of absolute temperature is to be applied in practice take the following examples. Example 1.—Any case in which the thermometric substance is part in one condition and the remainder in another of different density, as part solid and part vapour, or part solid and part liquid, or part liquid and part steam. In this last case, as explained above (§ 34), we suppose the stress to be uniform pressure in all directions.

§ 38. 絶対温度の私たちの定義を実際にどう当てはめるかを示すため、次の例をとる。例 1.　温度測定の物質の一部がある状態にあり、残りが密度の異なる別の状態にある、どんな場合でもよい。たとえば一部が固体で一部が蒸気、一部が固体で一部が液体、あるいは一部が液体で一部が蒸気（steam）の場合である。この最後の場合には、上で説明したとおり（§ 34）、応力はすべての方向に一様な圧力であるとする。

### ¶73　p.567

> Let <i>p</i> be its amount, and let <i>t</i> be the absolute temperature corresponding to this pressure. Let σ be the ratio of the density of the rarer to that of the denser portion, ρ the density of the rarer portion, and Jκ the quantity of work required to generate the heat taken to convert unit mass of the substance from the lower to the higher condition (κ the “latent heat” of transition from the lower to the higher condition per unit mass of the substance, and J the dynamical equivalent of the thermal unit in which κ is measured). The work done by the substance in passing from the denser to the rarer condition per unit volume of the latter is <i>p</i>(1 − σ), and the amount of work required to generate the heat taken in doing so is Jρκ. Hence the work-ratio of our second definition is
>
> <i>p</i>(1 − σ)/(Jρκ) , . . . . . . . . (1).
>
> Let now the pressure be increased by an infinitely small quantity <i>dp</i>, and, the substance being still in the two conditions but of uniform temperature throughout, let <i>dt</i> be the corresponding rise in temperature. We have by the definition (§ 37)
>
> <i>dt</i>/<i>t</i> = (<i>p</i>(1 − σ)/(Jρκ))(<i>dp</i>/<i>p</i>) = ((1 − σ)/(Jρκ))<i>dp</i> .
>
> Hence　(1/<i>t</i>) · (<i>dt</i>/<i>dp</i>) = (1 − σ)/(Jρκ) . . . . . . . . (2).
>
> Hence by integration
>
> log (<i>t</i>/<i>t</i><sub>0</sub>) = ∫<sub><i>p</i><sub>0</sub></sub><sup><i>p</i></sup> (1 − σ)<i>dp</i>/(Jρκ)
>
> or　<i>t</i> = <i>t</i><sub>0</sub>ϵ<sup>∫<sub><i>p</i><sub>0</sub></sub><sup><i>p</i></sup> (1 − σ) <i>dp</i>/(Jρκ)</sup> . . . . . (3).

その量（圧力）を <i>p</i> とし、この圧力に対応する絶対温度を <i>t</i> とする。疎な部分の密度と密な部分の密度との比を σ、疎な部分の密度を ρ とし、物質の単位質量を低い状態から高い状態へ変えるのに取り込む熱を生み出すのに要る仕事の量を Jκ とする（κ は、物質の単位質量あたりの、低い状態から高い状態への移り変わりの「潜熱（latent heat）」であり、J は、κ を測る熱の単位の動力学的当量である）。物質が密な状態から疎な状態へ移るときに、後者の単位体積あたりにする仕事は <i>p</i>(1 − σ) であり、そのときに取り込む熱を生み出すのに要る仕事の量は Jρκ である。したがって、第二の定義の仕事比は

<i>p</i>(1 − σ)/(Jρκ) , . . . . . . . . (1)

である。いま、圧力を無限に小さい量 <i>dp</i> だけ増し、物質はなお二つの状態にあるが全体が一様な温度であるとして、それに対応する温度の上昇を <i>dt</i> とする。定義（§ 37）により

<i>dt</i>/<i>t</i> = (<i>p</i>(1 − σ)/(Jρκ))(<i>dp</i>/<i>p</i>) = ((1 − σ)/(Jρκ))<i>dp</i>

が成り立つ。したがって

(1/<i>t</i>) · (<i>dt</i>/<i>dp</i>) = (1 − σ)/(Jρκ) . . . . . . . . (2)

したがって、積分して

log (<i>t</i>/<i>t</i><sub>0</sub>) = ∫<sub><i>p</i><sub>0</sub></sub><sup><i>p</i></sup> (1 − σ)<i>dp</i>/(Jρκ)

または

<i>t</i> = <i>t</i><sub>0</sub>ϵ<sup>∫<sub><i>p</i><sub>0</sub></sub><sup><i>p</i></sup> (1 − σ) <i>dp</i>/(Jρκ)</sup> . . . . . (3)

訳注：この段は誌面では小さい活字で組まれている。式 (3) の二つの式は、誌面では右の大括弧でまとめて一つの番号 (3) が付いている。指数関数の底は誌面では ϵ の形の字で印刷されている（自然対数の底 e を表す）。式 (1) の後ろのコンマは誌面のとおり。式はどれも誌面では分数の形に組まれている。

### ¶74　p.567

> ［欄外：Water-steam thermometer.］§ 39. Fig. 6 represents a thermometer constructed to show absolute temperature on the plan of example 1, § 38, realized for the case of water and vapour of water as thermometric substance. The containing vessel consists of a tube with cylindric bulb like an ordinary thermometer; but, unlike an ordinary thermometer, the tube is bent in the manner shown in the drawing. The tube may be of from 1 to 2 or 3 millims. bore, and the cylindrical part of the bulb of about ten times as much. The length of the cylindrical part of the bulb may be rather more than 1/100 of the length of the straight part of the tube. The contents, water and vapour of water, are to be put in and the glass hermetically sealed to enclose them, with the utmost precautions to obtain pure water as thoroughly freed from air as possible, after better than the best manner of instrument makers in making cryophoruses and water hammers. The quantity of water left in at the sealing must be enough to fill the cylindrical part of the bulb and the horizontal branch of the tube. When in use the straight part of the tube must be vertical with its closed end up, and the part of it occupied by the manometric water-column must be kept at a nearly enough definite temperature by a surrounding glass jacket-tube of iced water. This glass jacket-tube is wide enough to allow little lumps of ice to be dropped into it from its upper end, which is open. By aid of an india-rubber tube connected with its lower end, and a little movable cistern, as shown in the drawing, the level of the water in the jacket is kept from a few inches above to a quarter of an inch below that of the interior manometric column. Thus, by dropping in lumps of ice so as always to keep some unmelted ice floating in the water of the jacket, it is easy to keep the temperature of the top of the manometric water-column exactly at the freezing temperature. As we shall see presently, the manometric water below its free surface may be at any temperature from freezing to 10° C. above freezing without more than 1/40 per cent. of hydrostatic error. The temperature in the vapour-space above the liquid column may be either freezing or anything higher. It ought not to be lower than freezing, because, if it were so, vapour would condense as hoar frost on the glass, and evaporation from the top of the liquid column would either cryophoruswise (see LIQUID and THERMODYNAMICS) freeze the liquid there, or would cool it below the freezing point.

［欄外：水・水蒸気の温度計。］§ 39. 図 6 は、§ 38 の例 1 の考えに沿って、水と水の蒸気を温度測定の物質とする場合について作った、絶対温度を示す温度計を表している。入れ物は、ふつうの温度計のように、円筒形の球部をもつ管でできている。しかし、ふつうの温度計と違い、管は図に示したように曲げてある。管の内径は 1 から 2 あるいは 3 ミリメートル、球部の円筒の部分の内径はその約 10 倍でよい。球部の円筒の部分の長さは、管のまっすぐな部分の長さの 1/100 より少し長くてよい。中身の水と水の蒸気を入れ、ガラスを封じ切って閉じ込める。そのさい、寒冰器や水槌（water hammer）を作るときの器械職人のいちばんよいやり方よりもさらによいやり方で、できるかぎり空気を除いた純粋な水を得るよう、最大の注意を払う。封じるときに残しておく水の量は、球部の円筒の部分と、管の水平の枝を満たすのに足りるだけでなければならない。使うときには、管のまっすぐな部分を、閉じた端を上にして鉛直に立てねばならない。そして、そのうち検圧の水柱（manometric water-column）が占める部分は、まわりを囲む氷水のガラスの覆い管によって、十分に定まった温度に保たねばならない。このガラスの覆い管は、上端が開いていて、そこから小さな氷のかたまりを落とし入れられるだけの幅がある。下端につないだインドゴムの管と、図に示した小さな動かせる水槽を使って、覆い管の中の水の水位を、内側の検圧の水柱の水位より数インチ上から 4 分の 1 インチ下までのあいだに保つ。こうして、覆い管の水にいつも溶け残りの氷が浮いているように氷のかたまりを落とし入れていけば、検圧の水柱の頂の温度を、ちょうど氷点に保つのはたやすい。すぐあとで見るとおり、検圧の水は、その自由表面より下では、氷点から氷点より 10° C. 上までのどんな温度であっても、静水圧の誤差は 1/40 パーセントを超えない。液柱の上の蒸気の空間の温度は、氷点でも、それより高いどんな温度でもよい。氷点より低くてはならない。もしそうなら、蒸気がガラスに霜として凝り、液柱の頂からの蒸発が、寒冰器と同じしかたで（「LIQUID」〔液体〕と「THERMODYNAMICS」〔熱力学〕の項を見よ）そこの液体を凍らせるか、あるいは氷点より下に冷やすからである。

訳注：誌面のこの所（p.567 右段）に図 6 がある（水・水蒸気の温度計の全体の図。0.2 センチメートルの内径の温度計の管、0 から 80 までの目盛り、202.3 センチメートルと 316.9 センチメートルの寸法、4 センチメートルの球部、インドゴムの管と動かせる水槽を描く）。図 6 の寸法の数字のうち「316·9」は読み取りにくい（816·9 とも見える）。「manometric」は「検圧の」と訳した（「圧力計の」とも訳せる）。

### ¶75　p.567

> § 40. The chief object of keeping the top of the manometric column exactly at the freezing point is to render perfectly definite and constant the steam pressure in the space above it.

§ 40. 検圧の柱の頂をちょうど氷点に保ういちばんのねらいは、その上の空間の水蒸気の圧力を、まったく定まった一定のものにすることである。

### ¶76　p.567

> A second object of considerable importance when the bore of the tube is so small as one millimetre is to give constancy to the capillary tension of the surface of the water. The elevation by capillary attraction of ice-cold water in a tube of one millimetre bore is about 7 millims. The constancy of temperature provided by the surrounding iced water will be more than sufficient to prevent any perceptible error due to inequality of this effect. To avoid error from capillary attraction the bore of the tube ought to be very uniform, if it is so small as one millimetre. If it be three millimetres or more, a very rough approach to uniformity would suffice.

管の内径が 1 ミリメートルほどに小さいときに、かなり大事な第二のねらいは、水の表面の毛管の張力を一定にすることである。内径 1 ミリメートルの管の中の氷のように冷たい水が、毛管の引力によって上がる高さは約 7 ミリメートルである。まわりの氷水が与える温度の一定さは、この効果の不揃いによる目に見える誤差を防ぐのに十分すぎるほどであろう。毛管の引力による誤差を避けるには、管の内径が 1 ミリメートルほどに小さければ、内径はごく一様でなければならない。3 ミリメートル以上であれば、ごく大まかに一様に近ければ足りるであろう。

### ¶77　p.567

> A third object of the iced-water jacket, and one of much more importance than the second, is to give accuracy to the hydrostatic measurement by keeping the density of the water throughout the long vertical branch definite and constant. But the density of water at the freezing point is only 1/40 per cent. less than the maximum density, and is the same as the density at 8° C.; and therefore when 1/40 per cent. is an admissible error on our thermometric pressure, the density will be nearly enough constant with any temperature from 0° to 10° C. throughout the column. But on account of the first object mentioned above the very top of the water column must be kept with exceeding exactness at the freezing temperature.

氷水の覆いの第三のねらいは、第二のものよりずっと大事なもので、長い鉛直の枝の全体にわたって水の密度を定まった一定のものに保つことで、静水圧の測定を正確にすることである。ところで、氷点での水の密度は、最大の密度よりわずか 1/40 パーセント小さいだけであり、8° C. での密度と同じである。したがって、温度を測る圧力に 1/40 パーセントの誤差が許されるなら、柱の全体にわたって 0° から 10° C. までのどんな温度でも、密度は十分に一定であろう。しかし、上に述べた第一のねらいのために、水柱のいちばん頂は、きわめて正確に氷点に保たねばならない。

### ¶78　p.567

> § 41. In this instrument the “thermometric substance’ (§ 34) is the water and vapour of water in the bulb, or more properly speaking the portions of water and vapour [p.568] of water infinitely near their separating interface. The rest of the water is merely a means of measuring hydrostatically the fluid pressure at the interface. When the temperature is so high as to make the pressure too great to be conveniently measured by a water column, the hydrostatic measurement may be done, as shown in the annexed drawing (fig. 7), by a mercury column in a glass tube, surrounded by a glass water jacket not shown in the drawing, to keep it very accurately at some definite temperature so that the density of the mercury may be accurately known.

§ 41. この器械では、「温度測定の物質」（§ 34）は球部の中の水と水の蒸気である。もっと正しく言えば、水と水の蒸気のうち、[p.568] 両者を分ける境の面に限りなく近い部分である。残りの水は、境の面での流体の圧力を静水圧で測るための手段にすぎない。温度が高くて、圧力が大きすぎて水柱では都合よく測れないときには、添えた図（図 7）に示したとおり、ガラスの管の中の水銀柱によって静水圧の測定をしてよい。その水銀柱は、図には示していないガラスの水の覆いで囲み、ある定まった温度にごく正確に保って、水銀の密度が正確にわかるようにする。

訳注：「“thermometric substance’」の閉じの引用符は、誌面では一重の ’ になっている（誌面のとおり。” が正しいと見える）。

### ¶79　p.568

> The simple form of steam thermometer represented with figured dimensions in fig. 6 will be very convenient for practical use for temperatures from freezing to 60°. Through this range the pressure of water-steam, reckoned in terms of the balancing column of water of maximum density, increases (Table V.) from 6¼ to 202·3 centimetres; and for this therefore a tube of a little more than 2 metres will suffice. From 60° to 140° the pressure of steam now reckoned in terms of the length of a balancing column of mercury at 0° increases from 14·88 to 271·8 centimetres; and for this a tube of 280 centimetres may be provided. For higher temperatures a longer column, or several columns, as in the multiple manometer, or an accurate air pressure-gauge, or some other means, such as a very accurate instrument constructed on the principle of Bourdon’s metallic pressure-gauge, may be employed, so as to allow us still to use water and vapour of water as thermometric substance.

図 6 に寸法を付けて示した簡単な形の水蒸気の温度計は、氷点から 60° までの温度に対して、実用にごく便利であろう。この範囲では、水の水蒸気の圧力は、最大の密度の水のつり合いの柱で数えて、6¼ から 202·3 センチメートルまで増す（表 V）。したがって、これには 2 メートルより少し長い管で足りる。60° から 140° までは、水蒸気の圧力は、今度は 0° の水銀のつり合いの柱の長さで数えて、14·88 から 271·8 センチメートルまで増す。これには 280 センチメートルの管を用意すればよい。もっと高い温度には、もっと長い柱、あるいは多重の圧力計（multiple manometer）のようにいくつもの柱、あるいは正確な空気の圧力計、あるいはほかの手段、たとえばブルドン（Bourdon）の金属の圧力計の原理で作ったごく正確な器械を用いて、なお水と水の蒸気を温度測定の物質として使えるようにしてよい。

訳注：段の途中の誌面のこの所（p.568 左段）に図 7 がある（高い温度のための水蒸気の温度計。熱い水に浸した「STEAM」「WATER」の球部、2 センチメートルと 20 センチメートルの寸法、鉄の管で水と水銀の入った器につなぎ、内径 0.2 センチメートルのガラスの管とトリチェリの真空、280 センチメートルの寸法を描く）。

### ¶80　p.568

> ［欄外：High-pressure steam thermometer.］§ 42. At 230° C., the superior limit of Regnault’s high-pressure steam experiments, the pressure is 27·53 atmos, but there is no need for limiting our steam thermometer to this temperature and pressure. Suitable means can easily be found for measuring with all needful accuracy much higher pressures than 27 atmos. But at so high a temperature as 140°, vapour of mercury measured by a water column, as shown in the diagram (fig. 8), becomes available for purposes for which one millimetre to the degree is a sufficient sensibility. The mercury-steam-pressure thermometer, with pressure measured by water-column, of dimensions shown in the drawing, serves from 140° to 280° C., and will have very ample sensibility through the upper half of its scale. At 280° its sensibility will be about 4¾ centimetres to the degree! For temperatures above 280° sufficient sensibility for most purposes is obtained by substituting mercury for water in that simplest form of steam thermometer shown in fig. 6, in which the pressure of the steam is measured by a column of the liquid itself kept at a definite temperature. When the liquid is mercury there is no virtue in the particular temperature 0° C., and a stream of water as nearly as may be of atmospheric temperature will be the easiest as well as the most accurate way of keeping the mercury at a definite temperature. As the pressure of mercury steam is at all ordinary atmospheric temperatures quite imperceptible to the hydrostatic test when mercury itself is the balancing liquid, that which was the chief reason for fixing the temperature at the interface between liquid and vapour at the top of the pressure-measuring column when the balancing liquid was water (§ 40) has no weight in the present case; but, on the other hand, a much more precise definiteness than the ten degrees latitude allowed in the former case for the temperature of the main length of the manometric column is now necessary. In fact, a change of temperature of 2·2° in mercury at any atmospheric temperature produces about the same proportionate change of density as is produced in water by a change of temperature from 0° to 10°, that is to say, about 1/20 per cent.; but there is no difficulty in keeping, by means of a water jacket, the mercury column constant to some definite temperature within a vastly smaller margin of error than 2·2°, especially if we choose for the definite temperature something near the atmospheric temperature at the time, or the temperature of whatever abundant water supply may be available. If the vertical tube for the pressure-measuring mercury column be 830 centimetres long, the simple mercury-steam thermometer may be used up to 520° C., the highest temperature reached by Regnault in his experiments (Table V. below) on mercury-steam. By using an iron bulb and tube for the part of the thermometer exposed to the high temperature, and for the lower part of the measuring column to within a few metres of its top, with glass for the upper part to allow the mercury to be seen, a mercury-steam-pressure thermometer can with great ease be made which shall be applicable for temperatures giving pressures up to as many atmospheres as can be measured by the vertical height available. The apparatus may of course be simplified by dispensing with the Torricellian vacuum at the upper end of the tube, and opening the tube to the atmosphere, when the steam-pressure to be measured is so great that a rough and easy barometer observation gives with sufficient accuracy the air-pressure at the top of the measuring column. The easiest, and not necessarily in practice the least accurate, way of measuring very high pressures of mercury-steam will be by enclosing some air above the cool pressure-measuring column of mercury, and so making it into a compressed-air pressure-gauge, it being understood that the law of compression of the air under the pressures for which it is to be used [p.569] in the gauge is known by accurate independent experiments such as those of Regnault on the compressibility of air and other gases.

［欄外：高い圧力の水蒸気の温度計。］§ 42. ルニョーの高い圧力の水蒸気の実験の上限である 230° C. では、圧力は 27·53 アトモ（atmos）である。しかし、私たちの水蒸気の温度計をこの温度と圧力に限る必要はない。27 アトモよりずっと高い圧力を、必要なだけの正確さで測る適当な手段は、たやすく見つけられる。ところで、140° ほどの高い温度になると、図（図 8）に示したように水柱で測る水銀の蒸気が、1 度につき 1 ミリメートルで十分な感度であるような目的に使えるようになる。図に示した寸法の、水柱で圧力を測る水銀の蒸気圧の温度計は、140° から 280° C. まで役に立ち、目盛りの上半分の全体にわたって、ごく十分な感度をもつ。280° では、その感度は 1 度につき約 4¾ センチメートルにもなる。280° より上の温度には、図 6 に示したもっとも簡単な形の水蒸気の温度計、すなわち定まった温度に保った液体そのものの柱で水蒸気の圧力を測るものにおいて、水の代わりに水銀を置くことで、たいていの目的に十分な感度が得られる。液体が水銀のときには、0° C. という特定の温度に取り柄はなく、できるだけ大気の温度に近い水の流れを使うのが、水銀を定まった温度に保ついちばんたやすく、またいちばん正確なやり方であろう。水銀そのものがつり合いの液体であるときには、水銀の蒸気の圧力は、ふつうの大気の温度ではどこでも静水圧の検査にまったく感じられない。そのため、つり合いの液体が水であったときに、圧力を測る柱の頂の液体と蒸気の境の面の温度を定めたいちばんの理由（§ 40）は、いまの場合には重みをもたない。しかし他方では、検圧の柱の主な長さの部分の温度について、前の場合に許した 10 度の幅よりも、ずっと精密に定まっていることが、いまは必要である。実際、どんな大気の温度でも、水銀の 2·2° の温度の変化は、水の 0° から 10° への温度の変化が生むのとほぼ同じ割合の密度の変化、すなわち約 1/20 パーセントの変化を生む。しかし、水の覆いを使って、水銀柱を、2·2° よりはるかに小さい誤差の幅のうちで、ある定まった温度に一定に保つのに困難はない。とくに、その定まった温度として、そのときの大気の温度に近いもの、あるいは使える豊かな水の供給の温度を選べばそうである。圧力を測る水銀柱のための鉛直の管が 830 センチメートルの長さなら、簡単な水銀の蒸気の温度計は、ルニョーが水銀の蒸気についての実験（下の表 V）で達したもっとも高い温度である 520° C. まで使える。高い温度にさらされる温度計の部分と、測る柱の下の部分の、頂から数メートルのところまでに鉄の球部と管を使い、上の部分には水銀が見えるようにガラスを使えば、使える鉛直の高さで測れるだけの気圧の数までの圧力を与える温度に当てはまる水銀の蒸気圧の温度計を、ごくたやすく作れる。もちろん、測るべき蒸気の圧力が大きくて、大まかでたやすい気圧計の観測で、測る柱の頂の空気の圧力が十分な正確さで得られるときには、管の上端のトリチェリ（Torricelli）の真空をやめて、管を大気に開くことで、装置を簡単にしてよい。水銀の蒸気のごく高い圧力を測るいちばんたやすく、しかも実際には必ずしもいちばん不正確ではないやり方は、圧力を測る冷えた水銀柱の上にいくらかの空気を閉じ込め、それを圧縮空気の圧力計にすることであろう。ただし、その空気が [p.569] 圧力計の中で使われる圧力のもとでの空気の圧縮の法則が、空気やほかの気体の圧縮率についてのルニョーの実験のような、正確な独立の実験によって知られていることが前提である。

訳注：段の途中の誌面のこの所（p.568 右段）に図 8 がある（水柱で圧力を測る水銀の蒸気圧の温度計。熱い湯に浸した鉄の器の水銀、10 センチメートルの寸法、鉄の管でつないだ水と水銀の器、内径 0.2 センチメートルの管、220 センチメートルの寸法を描く）。「sensibility」は「感度」と訳した。

### ¶81　p.569

> § 43. The water-steam thermometer may be used, but somewhat precariously, for temperatures below the freezing point, because water, especially when enclosed and protected as the portion of it in the bulb of our thermometer is, may be cooled many degrees below its freezing point without becoming frozen: but, not to speak of the uncertainty or instability of this peculiar condition of water, the instrument would be unsatisfactory on account of insufficient thermometric sensibility for temperatures more than two or three degrees below the freezing point. Hence, to make a steam thermometer for such temperatures some other substance than water should be taken, and none seems better adapted for the purpose than sulphurous acid, which, in the apparatus represented with figured dimensions in the accompanying diagram (fig. 9), makes an admirably convenient and sensitive thermometer for temperatures from + 20° to something far below − 30°, as we see from the results of Regnault’s measurements (Table VI. below).

§ 43. 水蒸気温度計（water-steam thermometer）は、凝固点より下の温度にも使えなくはないが、やや心もとない。水は、とくにこの温度計の球部にある水のように閉じこめられ守られていると、凍らないまま凝固点より何度も下まで冷えることがあるからである。しかし、水のこの特別な状態が不確かで不安定であることは言わないとしても、凝固点より 2 度か 3 度以上低い温度では、温度を測る感度（thermometric sensibility）が足りないために、この器具は満足のいくものにならない。そこで、そのような温度のための蒸気温度計を作るには、水とは別の物質を用いるべきであり、その目的には亜硫酸（sulphurous acid）よりよく合うものはないと思われる。亜硫酸は、寸法を書き込んだ添えの図（図 9）に示す装置に入れると、+ 20° から − 30° よりずっと下までの温度について、見事に便利で感度のよい温度計になる。このことは、ルニョー（Regnault）の測定の結果（下の表 VI）からわかる。

訳注：誌面のこの段から次の段にかけて、右に図 9（亜硫酸ガスを封じた U 字の管と水銀柱で作る温度計。−30° から +20° の目盛り、長さ 246 cm・150 cm の書き込み、「SULPHUROUS ACID GAS」「MERCURY」の字、図の下に「Fig. 9.」）がある。sulphurous acid は誌面の語のまま「亜硫酸」と訳す。「亜硫酸ガス」とも訳せる。今の名では二酸化硫黄（SO<sub>2</sub>）で、水に溶かした亜硫酸のことではない。

### ¶82　p.569

> § 44. To sum up, we have in §§ 39 . . 43 a complete series of steam-pressure thermometers, of sulphurous acid, of water, and of mercury, adapted to give absolutely definite and highly sensitive thermometric indications throughout the wide range from something much below − 30° to considerably above 520° of the centigrade scale. The graduation of the scales of these thermometers to show absolute temperature is to be made by calculation from formula (3) of § 38, when the requisite experimental data, that is to say, the values of σ and ρκ for different values of *p* throughout the range for which each substance is to be used as thermometric fluid are available. Hitherto these requisites have not been given by direct experiment for any one of the three substances with sufficient accuracy for our thermometric purpose through any range whatever. Water, naturally, is the one for which the nearest approach to the requisite information has been obtained. For it Regnault’s experiments have given, no doubt with great accuracy, the values of *p* (the steam pressure) and of κ (the latent heat of steam per unit mass) for all temperatures reckoned by his normal air thermometer, which we now regard merely as an arbitrary scale of temperature, through the range from − 30° to + 230°. If he, or any other experimenter, had given us with similar accuracy through the same range the values of ρ (the density of steam) and σ (the ratio of the density of steam to the density of water in contact with it), for temperatures reckoned on the same arbitrary scale, we should have all the data from experiment required for the graduation of our water-steam thermometer to absolute thermodynamic scale. For it is to be remarked that all reckoning of temperature is eliminated from the second member of formula (3), and that in our use of it Regnault’s normal thermometer has merely been referred to for the values of ρκ and of 1 − σ, which correspond to stated values of *p*. The arbitrary constant of integration, *t*<sub>0</sub>, is truly arbitrary. It will be convenient to give it such a value that the difference of values of *t* between the freezing point of water and the temperature for which *p* is equal to one atmo shall be 100, as this makes it agree with the centigrade scale in respect to the difference between the numbers measuring the temperatures which on the centigrade scale are marked 0° and 100°. We shall see (§ 56 below) that indirectly by means of experiments on hydrogen gas this assignation of the arbitrary constant of integration would give 273 for the absolute temperature 0° C., and 373 for that of 100° C. Meantime, as said above, we have not the complete data from direct experiments even on water-steam for graduating the water-steam thermometer; but on the other hand we have, from experiments on air and on hydrogen and other gases, data which allow us to graduate indirectly any continuous intrinsic thermoscope (§ 19 above) according to the absolute scale; and we shall see that by thus indirectly graduating the water-steam thermometer, we learn the density of steam at different temperatures more accurately than it has hitherto been made known by any direct experiments on water-steam itself.

§ 44. まとめると、§§ 39 . . 43 で、亜硫酸・水・水銀の蒸気圧温度計（steam-pressure thermometer）のそろった系列が得られた。これらは、摂氏の目盛りで − 30° よりずっと下から 520° をかなり超えるところまでの広い範囲にわたって、まったく確定した、感度の高い温度の示し（thermometric indications）を与えるのに適している。これらの温度計の目盛りを絶対温度（absolute temperature）を示すように刻むことは、要る実験の資料、すなわち、それぞれの物質を温度を測る流体として使う範囲の全体で、*p* のいろいろな値に対する σ と ρκ の値が手に入れば、§ 38 の式 (3) から計算して行う。これまでのところ、三つの物質のどれについても、これらの要るものは、温度測定の目的に足りる精度では、どの範囲でも直接の実験から与えられていない。当然ながら、要る知見にもっとも近づいているのは水である。水については、ルニョーの実験が、− 30° から + 230° までの範囲で、彼の標準の空気温度計（normal air thermometer）で数えたすべての温度に対し、*p*（蒸気の圧力）と κ（単位質量あたりの水蒸気の潜熱）の値を、疑いなく高い精度で与えている。この空気温度計を、ここではただの任意の温度の目盛りとみなす。もし彼か、ほかの実験者が、同じ範囲で同じ精度により、同じ任意の目盛りで数えた温度に対して、ρ（蒸気の密度）と σ（蒸気の密度と、それに接する水の密度との比）の値を与えていたなら、水蒸気温度計に熱力学的な絶対目盛り（absolute thermodynamic scale）を刻むのに要る実験の資料は、すべてそろっていたはずである。というのは、式 (3) の右辺からは温度の数え方がすべて消えていること、そしてこの式を使うときに、ルニョーの標準の温度計は、*p* の定まった値に対応する ρκ と 1 − σ の値を知るために参照されたにすぎないことに、注意すべきだからである。積分の任意定数 *t*<sub>0</sub> は、本当に任意である。水の凝固点と、*p* が 1 アトモ（atmo）に等しくなる温度との間の *t* の値の差が 100 になるように、この定数の値を選ぶと便利であろう。そうすれば、摂氏の目盛りで 0° と 100° と記される二つの温度を測る数の差について、摂氏の目盛りと一致するからである。あとで（下の § 56）見るように、水素ガスについての実験によって間接に、積分の任意定数をこのように割り当てると、0° C の絶対温度として 273、100° C のそれとして 373 が得られる。一方、上で述べたとおり、水蒸気温度計に目盛りを付けるための、水蒸気そのものについての直接の実験による完全な資料は、まだ無い。しかし他方で、空気や水素その他の気体についての実験から、どの連続の内在的な感温器（continuous intrinsic thermoscope。上の § 19）にも、絶対目盛りに従って間接に目盛りを付けることのできる資料が得られている。そして、このように水蒸気温度計に間接に目盛りを付けることで、いろいろな温度での水蒸気の密度が、これまで水蒸気そのものについてのどの直接の実験で知られていたよりも正確にわかることを、あとで見るであろう。

訳注：「second member」は式の第二辺（右辺）。atmo は圧力の単位の名で、「気圧」とも訳せるが、ここでは原語の音のまま「アトモ」とした。thermoscope は「示温器」とも訳せる。ここでは「感温器」とそろえる。

### ¶83　p.569–570

> § 45. Merely viewed as a continuous intrinsic thermoscope, the steam thermometer, in one or other of the forms described above to suit different parts of the entire range from the lowest temperatures to temperatures somewhat above 520°, is no doubt superior in the conditions for accuracy specified in § 16 to every other thermoscope of any of the different kinds hitherto in use; and it may be trusted more surely for accuracy than any other as a thermometric standard when once it has been graduated according to the absolute scale, whether by practical experiments on steam, or indirectly by experiments on air or other gases. In fact, the use of steam-pressure measured in definite units of pressure, as a thermoscopic effect, in the steam thermometer is simply a continuous extension to every temperature of the principle already practically adopted for fixing the temperature which is called 100° on the centigrade scale; and it stands on precisely the same theoretical footing as an air thermometer, or a mercury-in-glass thermometer, or an alcohol thermometer, or a methyl butyrate thermometer, in respect to the graduation of its scale according to absolute temperature. Any one intrinsic thermoscope may be so graduated ideally by thermodynamic experiments on the substance itself without the aid of any other thermometer or any other thermometric substance; but the steam-pressure thermometer has the great practical advantage over all others, except the air thermometer, that these experiments are easily realizable with great accuracy instead of being, though ideally possible, hardly to be considered possible as a practical means of attaining to thermodynamic thermometry. In fact, for water-steam it is only the most easily obtained of experimental data, the measurement of the density of the steam at different pressures, that has not already been actually obtained by direct experiment. Whether or not, when this lacuna has been filled up by direct experiments, the data from water-steam alone may yield more accurate thermodynamic thermometry than we have at present from the hydrogen or nitrogen gas thermometer (§§ 64 . . 69 below), we are unable at present to judge. But when once we have the means, directly from itself, or indirectly from comparison with hydrogen or nitrogen or air thermometers, of graduating once for all a sulphurous acid steam thermometer, water-steam thermometer, or mercury-steam thermometer, that is to say, when once we have a table of the absolute thermodynamic temperatures corresponding to the different steam pressures of the substances sulphurous acid, water, and mercury, we have a much more accurate and more easily reproducible standard than either the air or gas thermometer of any form, or the mercury thermometer, or any liquid thermometer can give. [p.570] In fact, the series of steam thermometers for the whole range from the lowest temperatures can be reproduced with the greatest ease in any part of the world by a person commencing with no other material than a piece of sulphur and air to burn it in,[注27] some pure water, and some pure mercury, and with no other apparatus than can be made by a moderately skilled glass-blower, and with no other standard of physical measurement of any kind than an accurate linear measure. He may assume the force of gravity to be that calculated for his latitude, with the ordinary rough allowance for his elevation above the sea, and his omission to measure with higher accuracy the actual force of gravity in his locality can lead him into no thermometric error which is not incomparably less than the inevitable errors in the reproduction and use of the air thermometer, or of mercury or other liquid thermometers. ［欄外：Deville’s accurate pyrometer.］ In temperatures above the highest for which mercury-steam pressure is not too great to be practically available, nothing hitherto invented but Deville’s air thermometer with hard porcelain bulb suited to resist the high temperature is available for accurate thermometry.

§ 45. ただ連続の内在的な感温器として見るなら、蒸気温度計は、最も低い温度から 520° を少し超える温度までの全範囲の、それぞれの部分に合わせて上に述べたいずれかの形にすれば、§ 16 で挙げた精度の条件において、これまで使われてきたどの種類のほかの感温器よりも、疑いなくすぐれている。そして、蒸気についての実際の実験によってであれ、空気やほかの気体についての実験による間接の方法によってであれ、ひとたび絶対目盛りに従って目盛りを付けられれば、温度測定の標準として、ほかのどれよりも確かに精度を信頼できる。実際、蒸気温度計で、定まった圧力の単位で測った蒸気の圧力を感温の効果（thermoscopic effect）として使うことは、摂氏の目盛りで 100° と呼ばれる温度を定めるのに、すでに実地に採られている原理を、すべての温度へ連続に広げたものにすぎない。そして、絶対温度に従ってその目盛りを刻むことに関しては、空気温度計、ガラス管入りの水銀温度計、アルコール温度計、酪酸メチル温度計と、理論の上でまったく同じ足場に立っている。どの一つの内在的な感温器も、ほかの温度計やほかの温度を測る物質の助けを借りずに、その物質そのものについての熱力学の実験によって、理想的にはこのように目盛りを付けることができる。しかし蒸気圧温度計には、空気温度計を除くほかのすべてに対して、実地の上で大きな利点がある。すなわち、これらの実験が、理想としては可能でも熱力学的な温度測定に達する実際の手段としてはほとんど可能とみなせない、というのではなく、高い精度で容易に実現できるのである。実際、水蒸気について、直接の実験でまだ実際に得られていないのは、実験の資料のうち最も得やすいもの、すなわちいろいろな圧力での水蒸気の密度の測定だけである。直接の実験でこの欠け（lacuna）が埋められたとき、水蒸気だけからの資料が、いま水素や窒素の気体温度計（下の §§ 64 . . 69）から得ているものより正確な熱力学的な温度測定をもたらすかどうかは、いまのところ判断できない。しかし、亜硫酸の蒸気温度計、水蒸気温度計、水銀蒸気温度計に、それ自身から直接に、あるいは水素・窒素・空気の温度計との比較から間接に、一度で済むように目盛りを付ける手段をひとたび得れば、すなわち、亜硫酸・水・水銀という物質のいろいろな蒸気圧に対応する熱力学的な絶対温度の表をひとたび得れば、どの形の空気温度計や気体温度計、水銀温度計、どの液体温度計が与えうるものよりも、はるかに正確で、はるかに再現しやすい標準が手に入る。[p.570] 実際、最も低い温度からの全範囲のための蒸気温度計の系列は、一片の硫黄とそれを燃やす空気[注27]、いくらかの純粋な水、いくらかの純粋な水銀のほかに材料を持たず、ほどほどの腕のガラス吹き職人が作れるもののほかに器具を持たず、正確な長さの物差しのほかにはどんな種類の物理測定の標準も持たない人が、世界のどこででも、きわめて容易に作り直すことができる。重力の強さは、自分のいる緯度に対して計算した値とし、海抜の高さについて普通の粗い補正をしておけばよい。その土地の実際の重力の強さをより高い精度で測らなかったことで生じうる温度測定の誤差は、空気温度計や、水銀その他の液体の温度計を作り直し使うときに避けられない誤差に比べて、比べものにならないほど小さい。［欄外：ドヴィル（Deville）の精確な高温計。］水銀蒸気の圧力が実地に使えないほど大きくはならない最も高い温度より上では、高温に耐えるのに適した硬い磁器の球部を持つドヴィルの空気温度計のほかに、精確な温度測定に使えるものは、これまでに何も発明されていない。

訳注：p.569 の段の終わり「can give.」のあと、p.570 の頭の「In fact,」は字下げが無く、同じ段の続きである。p.569 右段の末の下に「XI. — 72」（巻の番号と折の印）がある。誌面では欄外の見出しは「hitherto invented but Deville’s …」の行の脇にあるが、文の切れ目に置いた。methyl butyrate は「酪酸メチル」。

### ¶84　p.570

> § 46. We have given the steam thermometer as our first example of thermodynamic thermometry because intelligence in thermodynamics has been hitherto much retarded, and the student unnecessarily perplexed, and a mere quicksand has been given as a foundation for thermometry, by building from the beginning on an ideal substance called perfect gas, with none of its properties realized rigorously by any real substance, and with some of them (see MATTER, LIQUID, STEAM) unknown, and utterly unassignable, even by guess. But after having been moved by this reason to give the steam-pressure thermometer as our first theoretical example, we have been led into the preceding carefully detailed examination of its practical qualities, and we have thus become convinced that though hitherto used in scientific investigations only for fixing the “boiling point,” and (through an inevitable natural selection) by practical engineers for knowing the temperatures of their boilers by the pressures indicated by the Bourdon gauge, it is destined to be of great service both in the strictest scientific thermometry and as a practical thermometer for a great variety of useful applications.

§ 46. 熱力学的な温度測定の最初の例として蒸気温度計を挙げたのは、次の理由による。これまで、完全気体（perfect gas）と呼ばれる理想の物質、すなわち、その性質のどれ一つとして現実の物質で厳密には実現されず、そのいくつか（「物質」「液体」「水蒸気」の項を見よ）は知られておらず、推測によってさえまったく割り当てられない物質を、はじめから土台にして組み立ててきたことで、熱力学の理解は大きく遅れ、学ぶ者は要らぬ混乱に陥り、温度測定の基礎としてただの流砂が与えられてきたのである。しかし、この理由に動かされて蒸気圧温度計を理論の最初の例として挙げたあと、私たちはその実用上の性質を、ここまでのように注意深く詳しく調べることに導かれた。そして、それによって次のことを確信するに至った。蒸気圧温度計は、これまで科学の研究では「沸点」を定めるためにだけ使われ、また（避けられない自然淘汰を通じて）実地の技術者たちによって、ブルドン圧力計（Bourdon gauge）の示す圧力からボイラーの温度を知るために使われてきたにすぎないが、最も厳密な科学の温度測定においても、多種多様な役に立つ用途のための実用の温度計としても、大いに役立つことになるはずである。

訳注：MATTER・LIQUID・STEAM は誌面では小さな大文字で、事典のほかの項の名を指す。

### ¶85　p.570

> § 47. Example 2 (including example 1).—Any case in which the stress is uniform pressure in all directions.

§ 47. 例 2（例 1 を含む）。応力があらゆる向きに一様な圧力であるような、どの場合も。

### ¶86　p.570

> ［欄外：Operation called adiabatic compression by Rankine.］ Let *p* and *v* denote the pressure and volume. The condition of the substance (single, double, or triple, as the case may be) is determinate when *p* and *v* are given, and it will therefore be spoken of shortly as the condition (*p*, *v*). Let *e* be the energy which must be communicated to the substance to bring it from any conveniently defined zero condition (*p*<sub>0</sub>, *v*<sub>0</sub>) to any condition whatever (*p*, *v*). Remark that *e* is a function of the two independent variables *p*, *v* to be found by experiment, and that the finding of it by experiment is a perfectly determinate practical problem, which can be carried out without the aid of any thermoscope, and without any consideration whatever relating to temperature. We shall see in fact that accurate practical solutions of it for many different substances have been obtained by experiment (see THERMODYNAMICS). The absolute temperature *t* is also a function of *p* and *v* to be also determined by experiment, according to the equivalent definitions of §§ 35 and 37. Let heat be communicated to the substance so as to cause its volume to increase by *dv*, the pressure being kept constant. The energy of the body will be augmented by
>
> (<i>de</i>/<i>dv</i>) · <i>dv</i>.
>
> At the same time the body in expanding and pressing out the matter around it does work to the extent of
>
> <i>p</i> . <i>dv</i>   (4).
>
> Hence the whole work required to generate the heat given to it amounts to
>
> (<i>de</i>/<i>dv</i> + <i>p</i>)<i>dv</i>   (5).
>
> Hence the ratio of (4) to (5), or
>
> <i>p</i>/(<i>de</i>/<i>dv</i> + <i>p</i>)   (6)
>
> is the “work-ratio” of § 37. Hence by the definition
>
> D<i>t</i>/<i>t</i> = (<i>dp</i>/<i>p</i>) <i>p</i>/(<i>de</i>/<i>dv</i> + <i>p</i>) = <i>dp</i>/(<i>de</i>/<i>dv</i> + <i>p</i>)   (7),
>
> where D*t* denotes the change of temperature produced by augmenting the pressure by *dp*, and at the same time preventing the substance from either giving heat to or taking heat from the surrounding matter. To express this last condition analytically, let *dv* be the augmentation of volume (negative, of course, if *dp* be positive) which it implies. The work done on the substance by the pressure from without is −*pdv*, and the energy of the substance is augmented by just this amount, because of the condition to be expressed. Hence
>
> (<i>de</i>/<i>dv</i>)<i>dv</i> + (<i>de</i>/<i>dp</i>)<i>dp</i> = − <i>pdv</i>   (8);
>
> whence
>
> <i>dv</i> = ((<i>de</i>/<i>dp</i>)/(<i>de</i>/<i>dv</i> + <i>p</i>))<i>dp</i>   (9).
>
> But
>
> D<i>t</i> = (<i>dt</i>/<i>dp</i>)<i>dp</i> + (<i>dt</i>/<i>dv</i>)<i>dv</i> ,
>
> and so we have
>
> D<i>t</i> = (<i>dt</i>/<i>dp</i> − ((<i>dt</i>/<i>dv</i>)(<i>de</i>/<i>dp</i>))/(<i>de</i>/<i>dv</i> + <i>p</i>))<i>dp</i>   (10).
>
> Eliminating D*t*/*dp* from this by (7) we find
>
> <i>t</i> = (<i>p</i> + <i>de</i>/<i>dv</i>)(<i>dt</i>/<i>dp</i>) − (<i>de</i>/<i>dp</i>)(<i>dt</i>/<i>dv</i>)   (11)

［欄外：ランキン（Rankine）が断熱圧縮（adiabatic compression）と呼んだ操作。］*p* と *v* で圧力と体積（volume）を表す。物質の状態（場合に応じて、一相・二相・三相のいずれか）は、*p* と *v* が与えられれば定まる。そこで、これを短く状態 (*p*, *v*) と呼ぶことにする。*e* を、適当に定めたゼロの状態 (*p*<sub>0</sub>, *v*<sub>0</sub>) から任意の状態 (*p*, *v*) へ物質を移すために、物質に与えなければならないエネルギー（energy）とする。*e* は、実験で求めるべき二つの独立変数 *p*, *v* の関数であり、実験でそれを求めることは、まったく確定した実地の問題であって、どんな感温器の助けも借りず、温度に関わるどんな考察もまったくせずに行えることに注意せよ。実際、多くの異なる物質について、この問題の精確な実地の解が実験で得られていることを見るであろう（「熱力学」の項を見よ）。絶対温度 *t* もまた *p* と *v* の関数であり、§§ 35 と 37 の同値な定義に従って、これも実験で定めるべきものである。圧力を一定に保ったまま、体積が *dv* だけ増えるように物質に熱を与えるとしよう。物体のエネルギーは

(<i>de</i>/<i>dv</i>) · <i>dv</i>

だけ増える。同時に、物体は膨張して周りの物質を押し出し、

<i>p</i> . <i>dv</i>   (4)

だけの仕事（work）をする。よって、物体に与えた熱を生み出すのに要る仕事の全体は

(<i>de</i>/<i>dv</i> + <i>p</i>)<i>dv</i>   (5)

となる。よって、(4) と (5) の比、すなわち

<i>p</i>/(<i>de</i>/<i>dv</i> + <i>p</i>)   (6)

が § 37 の「仕事比（work-ratio）」である。よって定義により

D<i>t</i>/<i>t</i> = (<i>dp</i>/<i>p</i>) <i>p</i>/(<i>de</i>/<i>dv</i> + <i>p</i>) = <i>dp</i>/(<i>de</i>/<i>dv</i> + <i>p</i>)   (7)

ここで D*t* は、圧力を *dp* だけ増し、同時に物質が周りの物質に熱を与えることも周りから熱を受け取ることもないようにしたときに生じる、温度の変化を表す。この最後の条件を解析的に書き表すために、それに伴う体積の増加を *dv* とする（*dp* が正なら、もちろん負である）。外からの圧力が物質にする仕事は −*pdv* であり、書き表すべき条件のために、物質のエネルギーはちょうどこの量だけ増える。よって

(<i>de</i>/<i>dv</i>)<i>dv</i> + (<i>de</i>/<i>dp</i>)<i>dp</i> = − <i>pdv</i>   (8)

これから

<i>dv</i> = ((<i>de</i>/<i>dp</i>)/(<i>de</i>/<i>dv</i> + <i>p</i>))<i>dp</i>   (9)

ところが

D<i>t</i> = (<i>dt</i>/<i>dp</i>)<i>dp</i> + (<i>dt</i>/<i>dv</i>)<i>dv</i>

であるから、

D<i>t</i> = (<i>dt</i>/<i>dp</i> − ((<i>dt</i>/<i>dv</i>)(<i>de</i>/<i>dp</i>))/(<i>de</i>/<i>dv</i> + <i>p</i>))<i>dp</i>   (10)

となる。これから (7) によって D*t*/*dp* を消すと

<i>t</i> = (<i>p</i> + <i>de</i>/<i>dv</i>)(<i>dt</i>/<i>dp</i>) − (<i>de</i>/<i>dp</i>)(<i>dt</i>/<i>dv</i>)   (11)

を得る。

訳注：この段から ¶89 までは誌面で小さい活字。p.570 右段の頭の「Hence the ratio」は字下げが無く、左段からの同じ段の続きである。欄外の見出しは右段の「where D*t* denotes …」の行の脇にある。式 (6) の番号は誌面でかすれているが (6) と読める。式 (7) の中ほどの *dp*/*p* と *p*/(…) の間には掛ける印が無く、並べて書いてある。式 (9) は誌面のとおり（右辺に負の符号が無い）。計算では、(8) を (<i>de</i>/<i>dv</i> + <i>p</i>)<i>dv</i> = −(<i>de</i>/<i>dp</i>)<i>dp</i> と移して <i>dv</i> = −((<i>de</i>/<i>dp</i>)/(<i>de</i>/<i>dv</i> + <i>p</i>))<i>dp</i> になる。(10) の括弧の中の負の符号はこの形から出ており、(10) と (7) から (11) も正しく出るので、(9) は負の符号の落ちた誤植と見える。「single, double, or triple」は物質が一つ・二つ・三つの相（たとえば水だけ、水と水蒸気、など）から成ることを指すと読み、「一相・二相・三相」と訳した。「単一・二重・三重」とも訳せる。D*t* の D は立体（斜体でない）。式 (4) の点は誌面のとおり「.」。

### ¶87　p.570

> § 48. This is a linear partial differential equation of the first order for the determination of *t*, supposing, as we do for the present, that *e* is a known function of *p* and *v*. The following graphical illustration of the well-known analytical process for finding the complete solutions of such equations shows exactly how much towards determination of temperature can be done with no other data from experiment than the values of <i>de</i>/<i>dv</i> and <i>de</i>/<i>dp</i> as functions of *p* and *v*, and what additional information is required to fully determine *t*.

§ 48. いまのところ仮定しているように *e* が *p* と *v* の既知の関数であるとすれば、これは *t* を定めるための一階の線形偏微分方程式である。このような方程式の完全な解を求める、よく知られた解析の手順を、次に図によって示す。これにより、*p* と *v* の関数としての <i>de</i>/<i>dv</i> と <i>de</i>/<i>dp</i> の値のほかに実験の資料が無いとき、温度を定めることにどこまで近づけるか、そして *t* を完全に定めるには何を知り足さなければならないかが、正確にわかる。

### ¶88　p.570–571

> ［欄外：Called thermodynamic function by Rankine, called entropy by Clausius and subsequent writers.］［欄外：Called adiabatics by Rankine isentropics by Willard Gibbs.］［欄外：Complete diagram of adiabatics drawn.］ First remark that (11) is the condition that 1/*t* be a factor rendering (<i>p</i> + <i>de</i>/<i>dv</i>)<i>dv</i> + (<i>de</i>/<i>dp</i>)<i>dp</i> a complete differential of a function[注28] of two independent variables *p* and *v*. Let φ be this function,—that is to say, let φ be such that
>
> <i>d</i>φ/<i>dv</i> = (1/<i>t</i>)(<i>p</i> + <i>de</i>/<i>dv</i>) , and <i>d</i>φ/<i>dp</i> = (1/<i>t</i>)(<i>de</i>/<i>dp</i>)
>
> or　<i>t</i> = (<i>p</i> + <i>de</i>/<i>dv</i>)/(<i>d</i>φ/<i>dv</i>) = (<i>de</i>/<i>dp</i>)/(<i>d</i>φ/<i>dp</i>)   (12).
>
> Then every solution of the differential equation
>
> <i>dp</i>/<i>dv</i> = − (<i>p</i> + <i>de</i>/<i>dv</i>)/(<i>de</i>/<i>dp</i>)   (13)
>
> renders φ constant; and conversely, every series of values of *p* and *v* which renders φ constant constitutes a solution of (13). Now this differential equation may be solved graphically by taking *p* and *v* as rectangular coordinates of a point in a plane, and drawing the whole series of curves which satisfy it as follows. Commence with any point and calculate for its values of *p* and *v* the value of the second member of (13). Draw through this point an infinitesimal line in the direction of the tangent to the curve given by the value so found for <i>dp</i>/<i>dv</i>. With the altered values of *p* and *v* corresponding [p.571] to the other end of this infinitesimal line, calculate a fresh value of <i>dp</i>/<i>dv</i>, and continue the curve in the slightly altered direction thus found, and so on. Take another point anywhere infinitesimally near this curve but not in it, and draw by a similar process the curve through it satisfying the equation. Take a third point infinitely near this second curve, and draw through it a third curve satisfying (13), and so on till the whole area of values *p*, *v*, possible for the substance in question, is filled with a series of curves one of which passes through, or infinitely nearly through, every point of the area. Assign arbitrarily a particular value of φ to each of these curves; then graphically find <i>d</i>φ/<i>dv</i> and <i>d</i>φ/<i>dp</i> for any or every value of *p* and *v*. Then either of the two second forms of equation (12) gives us explicitly a value of *t* for any values whatever of *p* and *v*.

［欄外：ランキンが熱力学関数（thermodynamic function）と呼び、クラウジウス（Clausius）とその後の著者たちがエントロピー（entropy）と呼んだもの。］［欄外：ランキンが断熱線（adiabatics）と呼び、ウィラード・ギブズ（Willard Gibbs）が等エントロピー線（isentropics）と呼んだもの。］［欄外：断熱線の完全な図を描く。］まず、(11) は、1/*t* が (<i>p</i> + <i>de</i>/<i>dv</i>)<i>dv</i> + (<i>de</i>/<i>dp</i>)<i>dp</i> を二つの独立変数 *p* と *v* のある関数[注28]の完全微分にする因子であるための条件であることに注意せよ。この関数を φ とする。すなわち、φ を次のようなものとする。

<i>d</i>φ/<i>dv</i> = (1/<i>t</i>)(<i>p</i> + <i>de</i>/<i>dv</i>) , and <i>d</i>φ/<i>dp</i> = (1/<i>t</i>)(<i>de</i>/<i>dp</i>)

or　<i>t</i> = (<i>p</i> + <i>de</i>/<i>dv</i>)/(<i>d</i>φ/<i>dv</i>) = (<i>de</i>/<i>dp</i>)/(<i>d</i>φ/<i>dp</i>)   (12)

すると、微分方程式

<i>dp</i>/<i>dv</i> = − (<i>p</i> + <i>de</i>/<i>dv</i>)/(<i>de</i>/<i>dp</i>)   (13)

のどの解も φ を一定にする。逆に、φ を一定にする *p* と *v* の値のどの系列も、(13) の解をなす。さて、この微分方程式は、*p* と *v* を平面上の点の直交座標にとり、これを満たす曲線の系列の全体を次のように描くことで、図によって解くことができる。任意の点から始め、その点の *p* と *v* の値に対して (13) の右辺の値を計算する。こうして <i>dp</i>/<i>dv</i> について求めた値で与えられる曲線の接線の向きに、この点を通る無限に短い線を引く。[p.571] この無限に短い線のもう一方の端に対応する、少し変わった *p* と *v* の値で、<i>dp</i>/<i>dv</i> の新しい値を計算し、こうして求めた少し変わった向きに曲線を続け、以下同様にする。この曲線の上にはないが、そのすぐ近くのどこかに別の点をとり、同様の手順で、その点を通って方程式を満たす曲線を描く。この二つめの曲線のすぐ近くに三つめの点をとり、その点を通って (13) を満たす三つめの曲線を描く。こうして、問題の物質にとってありうる *p*, *v* の値の領域全体が、その領域のどの点についても、その点を通るか、その点のごく近くを通るかする曲線が一つある、という曲線の系列で埋まるまで続ける。これらの曲線のそれぞれに、φ のある値を任意に割り当てる。そのうえで、*p* と *v* の任意の、あるいはすべての値について、<i>d</i>φ/<i>dv</i> と <i>d</i>φ/<i>dp</i> を図から求める。そうすれば、式 (12) の二つの第二の形のどちらもが、*p* と *v* の任意の値について *t* の値をはっきりと与える。

訳注：誌面では式 (12) の二行は右の大きな括弧でまとめられ、番号 (12) が一つ付いている。式 (13) の番号は誌面のとおり終わりの点が無い。三つの欄外の見出しは、それぞれ「First remark …」の行の脇、「renders φ constant …」の行の脇、「so found for <i>dp</i>/<i>dv</i>」の行の脇にあるが、段の頭にまとめた。「second member」は右辺、「the two second forms of equation (12)」は (12) の二行めの二つの形（*t* = … の二つ）を指すと読める。adiabatics は「断熱曲線」とも訳せる。

### ¶89　p.571

> ［欄外：Completed solution of differential equation for *t* with one arbitrary function.］［欄外：Arbitrary function of the analytical solution determined by experiment.］［欄外：Completed determination of absolute temperature from results of experiment.］ § 49. The solution for *t* thus obtained involves the arbitrary assumption of a particular value of φ for each one of the series of curves which we have determinately traced. Hence, to render *t* wholly determinate, something more must be given than *e* as a function of *p* and *v*. Now the only thing that can be given respecting temperature for any particular substance before we have a thermometric scale is the relation subsisting between *p* and *v* when the temperature is constant. This relation can, with merely a single-temperature-thermoscope (§ 15 above), in addition to dynamical instruments, be determined for some one particular temperature; and this, if *e* be known for every value of *p* and *v*, is the only additional knowledge required for the determination of *t* for every value of *p* and *v*. For let *p* = *f*(*v*) be the relation between *p* and *v* for some one particular temperature, *t*<sub>0</sub>. If by this we eliminate *p* from (12) we find
>
> <i>d</i>φ/<i>dv</i> = (1/<i>t</i><sub>0</sub>)[<i>f</i>(<i>v</i>) + <i>de</i>/<i>dv</i>]   (14);
>
> where <i>de</i>/<i>dv</i>, when *p* = *f*(*v*), becomes a known function of *v* alone. Hence by integration we find
>
> φ = (1/<i>t</i><sub>0</sub>)[F(<i>v</i>) + C]   (15),
>
> where F denotes a known function and C an arbitrary constant. Now trace the curve *p* = *f*(*v*) on our diagram. It must generally cut every one of the previously drawn determinate series of curves. Hence equation (15), with two arbitrarily assigned constants *t*<sub>0</sub> and C, gives determinately the value of φ for every one of the diagram of curves, and thus φ is determined for every value of *p* and *v*. Either of equations (12) then gives *t* determinately as a function of *p* and *v*, with only the value *t*<sub>0</sub> arbitrary. The information from experiment, regarding the properties of the thermometric substance, on which this determination is founded, consists of a knowledge of the relation between *p* and *v* for any one temperature, and of the value of *e* − *e*<sub>0</sub> for all values of *p*, *v*, (*e*<sub>0</sub> denoting the unknown value of *e* for some particular values *p*<sub>0</sub>*v*<sub>0</sub>). Although, theoretically, this information is attainable by purely dynamical operations and measurements, with no other thermal guidance or test than that afforded by a single-temperature-intrinsic-thermoscope (§ 15), the whole of it has not in fact been explicitly obtained for any one substance. But less than the whole of it suffices to make a perfect absolute thermometer of any given substance.

［欄外：一つの任意関数を含む、*t* についての微分方程式の完全な解。］［欄外：解析的な解の任意関数を実験で定める。］［欄外：実験の結果から絶対温度を完全に定める。］§ 49. このようにして得られる *t* の解には、確定的に描いた曲線の系列のそれぞれに φ のある値を割り当てるという、任意の仮定が含まれている。よって、*t* を完全に定めるには、*p* と *v* の関数としての *e* よりも多くのものが与えられなければならない。ところで、温度の目盛りを持つ前に、ある物質について温度に関して与えうるただ一つのものは、温度が一定のときに *p* と *v* の間に成り立つ関係である。この関係は、力学の器具に加えて、単一温度の感温器（single-temperature-thermoscope。上の § 15）だけがあれば、ある一つの特定の温度について定めることができる。そして、*e* が *p* と *v* のすべての値について知られていれば、これが、*p* と *v* のすべての値について *t* を定めるのに要る、ただ一つの追加の知識である。というのは、*p* = *f*(*v*) を、ある一つの特定の温度 *t*<sub>0</sub> における *p* と *v* の関係とする。これによって (12) から *p* を消すと

<i>d</i>φ/<i>dv</i> = (1/<i>t</i><sub>0</sub>)[<i>f</i>(<i>v</i>) + <i>de</i>/<i>dv</i>]   (14)

を得る。ここで <i>de</i>/<i>dv</i> は、*p* = *f*(*v*) のとき、*v* だけの既知の関数になる。よって積分により

φ = (1/<i>t</i><sub>0</sub>)[F(<i>v</i>) + C]   (15)

を得る。ここで F は既知の関数、C は任意定数である。さて、曲線 *p* = *f*(*v*) を先の図の上に描く。この曲線は、一般に、先に描いた確定した曲線の系列のどれとも交わるはずである。よって式 (15) は、任意に割り当てた二つの定数 *t*<sub>0</sub> と C とともに、図の曲線のそれぞれについて φ の値を確定的に与え、こうして φ が *p* と *v* のすべての値について定まる。そうすれば、式 (12) のどちらも、*t* を *p* と *v* の関数として確定的に与え、任意に残るのは *t*<sub>0</sub> の値だけである。この決定の基になる、温度を測る物質の性質についての実験からの情報は、ある一つの温度での *p* と *v* の関係の知識と、*p*, *v* のすべての値に対する *e* − *e*<sub>0</sub> の値（*e*<sub>0</sub> は、ある特定の値 *p*<sub>0</sub>*v*<sub>0</sub> に対する、知られていない *e* の値を表す）とから成る。理論の上では、この情報は、単一温度の内在的な感温器（§ 15）が与えるもののほかには熱についての手引きも検査も用いずに、純粋に力学的な操作と測定で得られるけれども、実際には、どの一つの物質についても、その全部がはっきりと得られたことはない。しかし、どの物質についても、完全な絶対温度計を作るには、その全部より少ないもので足りる。

訳注：三つの欄外の見出しは、それぞれ「§ 49. …」から「function.」まで、「knowledge required …」から「ment.」まで、「where F denotes …」の行から並ぶが、段の頭にまとめた。誌面では「*p*<sub>0</sub>*v*<sub>0</sub>」の間に読点が無い（誌面のとおり）。この段は誌面で小さい活字。

### ¶90　p.571

> § 50. For this purpose it is not necessary to find *t* for all values of *p* and *v*: it is enough to know it for all values mutually related in any manner convenient for thermometric practice. For example, if we could find *t* for every value of *v* with *p* constant at some one particular chosen value,—this would give a “constant pressure” absolute thermometer. Or again, if we find *t* for every value of *p* with *v* kept constant,—this would give us a “constant volume” absolute thermometer. Let us now examine into the restricted dynamic and thermoscopic investigations upon any particular substance, which will suffice to allow us to make of it a standard absolute thermometer of one or other of these species.

§ 50. この目的のためには、*p* と *v* のすべての値について *t* を求める必要はない。温度測定の実地に都合のよい何らかの仕方で互いに関係づけられた、すべての値について知れば足りる。たとえば、*p* をある一つの選んだ値に一定に保って、*v* のすべての値について *t* を求めることができれば、「定圧」の絶対温度計が得られる。あるいはまた、*v* を一定に保って、*p* のすべての値について *t* を求めれば、「定積」の絶対温度計が得られる。そこで、ある特定の物質から、これらの種類のどちらかの標準の絶対温度計を作れるようにするのに足りる、限られた力学的な調べと感温の調べ（dynamic and thermoscopic investigations）とを、これから調べてみよう。

### ¶91　p.571

> § 51. *Dynamical and thermoscopic investigation required to graduate, according to the absolute scale, a constant-pressure thermometer of any particular fluid.*—Let a large quantity of fluid be given, and let proper mechanical means be taken to cause it to flow slowly and uniformly through a pipe, in one short length of which there is a fixed porous plug. If, as is the case with common air, nitrogen, oxygen, carbonic acid, and no doubt many other gases, the fluid leaves the plug cooler than it enters it, let there be a paddle in the stream flowing from the plug, and let this paddle be turned so as to stir the fluid and cause the temperature, when the rapids are fairly past and the eddies due to the stirring subsided, to be the same as in the stream flowing towards the plug. When, as in the case of hydrogen and of all ordinary liquids, the fluid flows away from the plug warmer than it entered it, let a uniform stream of water be kept flowing in a separate canal outside the tube round a portion of it in which the internal flow is from the plug, and by this means let the temperature of the internal fluid be brought to equality with that which it had on entering the plug. By a separate thermodynamic experiment find how much work would have to be spent in stirring the external stream of water by a paddle to warm it as much as it is warmed by conduction from the internal fluid across the separating tube. Returning now to the internal fluid flowing towards and from the plug, let *p* + δ*p* be the pressure in the steady stream approaching the disturbed region, and *p* the pressure in the steady stream flowing from the disturbed region; and let δ*w* be the quantity of work done by the paddle per unit of mass of the fluid passing by, reckoned positive in the first case, that namely in which the paddle compensates a cooling effect experienced in passing through the porous plug. In the second case − δ*w* (in this case a positive quantity) must denote the work done by the paddle upon the supposed external stream of water in the separate thermodynamic experiment. It is to be reckoned per unit mass of the internal fluid, irrespectively of the rate of flow of the external water. Let *t* denote the temperature of the fluid according to the thermodynamic scale, and let δ*t* denote the infinitely small change of temperature which it must experience to produce an infinitesimal expansion from volume *v* to volume *v* + δ*v* under constant pressure. We have
>
> (<i>v</i>/<i>t</i>)(<i>dt</i>/<i>dv</i>) = 1/(1 + (1/<i>v</i>)(δ<i>w</i>/δ<i>p</i>))   (16).

§ 51. **ある流体の定圧温度計に、絶対目盛りに従って目盛りを付けるのに要る、力学的な調べと感温の調べ。**　多量の流体を用意し、適当な機械的手段で、それを管の中にゆっくり一様に流す。管の短い一区間には、固定した多孔質の栓（porous plug）がある。普通の空気・窒素・酸素・炭酸（carbonic acid）、そして疑いなくほかの多くの気体の場合のように、流体が栓に入るときより冷えて栓を出るなら、栓から流れ出る流れの中に羽根車（paddle）を置き、それを回して流体をかき混ぜ、急な流れの所を十分に過ぎ、かき混ぜによる渦がおさまったときの温度が、栓へ向かって流れる流れの温度と同じになるようにする。水素や、ふつうのすべての液体の場合のように、流体が栓に入ったときより温まって栓から流れ出るときは、管の外側で、内部の流れが栓から出ていく部分を取り巻く別の水路に一様な水の流れを流し続け、それによって内部の流体の温度を、栓に入るときに持っていた温度と等しくする。別の熱力学の実験によって、外の水の流れを羽根車でかき混ぜて、内部の流体から仕切りの管を通して伝導（conduction）で温められるのと同じだけ温めるには、どれだけの仕事を費やさなければならないかを求める。さて、栓に向かい栓から出ていく内部の流体に戻って、乱れた区域に近づく定常な流れの中の圧力を *p* + δ*p*、乱れた区域から流れ出る定常な流れの中の圧力を *p* とする。そして、通り過ぎる流体の単位質量あたりに羽根車のする仕事の量を δ*w* とし、第一の場合、すなわち多孔質の栓を通るときに受ける冷却の効果を羽根車が補う場合に、正と数える。第二の場合には、− δ*w*（この場合は正の量）は、別の熱力学の実験で、想定した外の水の流れに羽根車がする仕事を表すものとしなければならない。これは、外の水の流量にかかわらず、内部の流体の単位質量あたりで数える。*t* で熱力学的な目盛りによる流体の温度を表し、δ*t* で、一定の圧力のもとで体積 *v* から体積 *v* + δ*v* への無限に小さい膨張を生じさせるために流体が受けなければならない、無限に小さい温度の変化を表す。すると

(<i>v</i>/<i>t</i>)(<i>dt</i>/<i>dv</i>) = 1/(1 + (1/<i>v</i>)(δ<i>w</i>/δ<i>p</i>))   (16)

となる。

訳注：carbonic acid は誌面の語のまま「炭酸」と訳す。「炭酸ガス」とも訳せる。paddle は「かき混ぜ羽根」「パドル」とも訳せる。

### ¶92　p.571

> *Proof.*—Let *v* + δ*v*, *v*, and *e* + δ*e*, *e*, be respectively the amounts of the volume and of the energy of the fluid per unit mass, in the tranquil stream before and after passing the disturbed region. The work done by an ideal piston pressing the fluid in towards the disturbed region is (*p* + δ*p*)(*v* + δ*v*), and the work done by the emergent stream upon an ideal piston moving before it is *pv*, each reckoned per unit of mass, of the fluid. The whole work done on the fluid per unit mass by these ideal pistons is *p*δ*v* + *v*δ*p*; add to this δ*w* done by the paddle, and we find that, on the whole, an amount of work equal to *p*δ*v* + *v*δ*p* + δ*w* is done on the fluid in passing through the disturbed region. Hence *e* exceeds *e* + δ*e* by this amount; that is to say,
>
> − δ<i>e</i> = <i>p</i>δ<i>v</i> + <i>v</i>δ<i>p</i> + δ<i>w</i>   (17).
>
> Now the paddle and plug together act so as to render the temperatures equal in the tranquil streams at pressures *p* and *p* + δ*p*. But if there were change of temperature its analytical expression would be
>
> δ<i>t</i> = (<i>dt</i>/<i>dv</i>)δ<i>v</i> + (<i>dt</i>/<i>dp</i>)δ<i>p</i>   (18).
>
> Hence δ*v* and δ*p* are so proportioned as to make this vanish. That is to say, we have
>
> δ<i>v</i> = − ((<i>dt</i>/<i>dp</i>)/(<i>dt</i>/<i>dv</i>))δ<i>p</i>   (19);
>
> and we have
>
> δ<i>e</i> = (<i>de</i>/<i>dv</i>)δ<i>v</i> + (<i>de</i>/<i>dp</i>)δ<i>p</i> ;
>
> hence (17) divided by δ*p* becomes
>
> (<i>de</i>/<i>dv</i>) · (<i>dt</i>/<i>dp</i>)/(<i>dt</i>/<i>dv</i>) − <i>de</i>/<i>dp</i> = <i>p</i> (− <i>dt</i>/<i>dp</i>)/(<i>dt</i>/<i>dv</i>) + <i>v</i> + δ<i>w</i>/δ<i>p</i>   (20).
>
> Using this in (11) we find
>
> <i>t</i>/(<i>dt</i>/<i>dv</i>) = <i>v</i> + δ<i>w</i>/δ<i>p</i>   (21)
>
> Dividing (21) by *v*, and taking the reciprocal of both members, we have the equation (16) which was to be proved.

*証明。*　乱れた区域を通る前と後の静かな流れの中での、流体の単位質量あたりの体積をそれぞれ *v* + δ*v*, *v* とし、エネルギーをそれぞれ *e* + δ*e*, *e* とする。流体を乱れた区域の方へ押し込む理想的なピストンがする仕事は (*p* + δ*p*)(*v* + δ*v*) であり、出ていく流れがその前を動く理想的なピストンにする仕事は *pv* である。どちらも流体の単位質量あたりで数える。これらの理想的なピストンが単位質量あたりに流体にする仕事の全体は *p*δ*v* + *v*δ*p* である。これに羽根車のする δ*w* を加えると、全体として、乱れた区域を通る間に、*p*δ*v* + *v*δ*p* + δ*w* に等しい量の仕事が流体になされることがわかる。よって *e* は *e* + δ*e* をこの量だけ上回る。すなわち

− δ<i>e</i> = <i>p</i>δ<i>v</i> + <i>v</i>δ<i>p</i> + δ<i>w</i>   (17)

である。さて、羽根車と栓とは、ともに働いて、圧力 *p* と *p* + δ*p* の静かな流れの温度を等しくする。しかし、もし温度の変化があったなら、その解析的な表し方は

δ<i>t</i> = (<i>dt</i>/<i>dv</i>)δ<i>v</i> + (<i>dt</i>/<i>dp</i>)δ<i>p</i>   (18)

となるはずである。よって δ*v* と δ*p* は、これが消えるような割合になっている。すなわち

δ<i>v</i> = − ((<i>dt</i>/<i>dp</i>)/(<i>dt</i>/<i>dv</i>))δ<i>p</i>   (19)

である。また

δ<i>e</i> = (<i>de</i>/<i>dv</i>)δ<i>v</i> + (<i>de</i>/<i>dp</i>)δ<i>p</i>

であるから、(17) を δ*p* で割ると

(<i>de</i>/<i>dv</i>) · (<i>dt</i>/<i>dp</i>)/(<i>dt</i>/<i>dv</i>) − <i>de</i>/<i>dp</i> = <i>p</i> (− <i>dt</i>/<i>dp</i>)/(<i>dt</i>/<i>dv</i>) + <i>v</i> + δ<i>w</i>/δ<i>p</i>   (20)

となる。これを (11) に用いると

<i>t</i>/(<i>dt</i>/<i>dv</i>) = <i>v</i> + δ<i>w</i>/δ<i>p</i>   (21)

を得る。(21) を *v* で割り、両辺の逆数をとると、証明すべき式 (16) が得られる。

訳注：この段は誌面で小さい活字。「Now the paddle …」以下の行には字下げが無く、同じ段の続きである。式 (20) の右辺の第一項は、誌面では *p* のあとに分数の線があり、その分子の頭に負の符号が付いた形（*p* と、分子が −<i>dt</i>/<i>dp</i>、分母が <i>dt</i>/<i>dv</i> の分数との積）で組まれている。式 (21) の番号は誌面のとおり終わりの点が無い。「per unit of mass, of the fluid」の読点は誌面のとおり。この段で § 51 が終わり、p.572 は § 52 から始まる。

### ¶93　p.572

> § 52. Now if for any particular fluid at some one given pressure <i>p</i>, with infinitesimal excess δ<i>p</i> above this pressure for the higher pressure in the thermodynamic experiment, we find neither heating nor cooling effect in passing through the porous plug, the paddle has nothing to do; that is, δ<i>w</i> = 0. If, with always the same pressure <i>p</i>, but with different values of <i>v</i>, that is to say, with the fluid given at different temperatures, but with pressures infinitely nearly the same, we always find the same result, δ<i>w</i> = 0, it follows from (16) that for this particular fluid at the particular pressure of the experiment, and for all the temperatures of the experiment, we have
>
> (<i>v</i>/<i>t</i>)・(<i>dt</i>/<i>dv</i>) = 1 . . . . . . . . (22).
>
> Hence by integration
>
> <i>t</i> = C<i>v</i> . . . . . . . . . (23).

§ 52. さて、ある特定の流体について、ある一つの与えられた圧力 <i>p</i> で、熱力学的な実験の高い側の圧力をこの圧力より無限小の超過 δ<i>p</i> だけ高くしたとき、多孔質の栓（porous plug）を通り抜けるあいだに熱することも冷やすことも見いだされないなら、羽根車（paddle）にはする仕事が無い。すなわち δ<i>w</i> = 0 である。いつも同じ圧力 <i>p</i> のままで、ただし <i>v</i> の値を変えて、つまり流体を異なる温度で与え、ただし圧力は無限に近いほど同じにして、いつも同じ結果 δ<i>w</i> = 0 を見いだすなら、(16) から、この特定の流体について、実験の特定の圧力で、実験のすべての温度に対して、次が成り立つ。

(<i>v</i>/<i>t</i>)・(<i>dt</i>/<i>dv</i>) = 1 . . . . . . . . (22)

したがって積分により

<i>t</i> = C<i>v</i> . . . . . . . . . (23)

訳注：(22) は誌面では <i>v</i>/<i>t</i> と <i>dt</i>/<i>dv</i> の二つの分数を並べた形で、掛け算の記号は無い。「Hence by integration」の行は字下げが無く、同じ段の続きとして置いた。

### ¶94　p.572

> Hence we infer that with this fluid for thermometric substance, with the particular pressure of the experiment, and throughout the range of temperatures for which experiment has given us δ<i>w</i> = 0, absolute temperature is shown on a scale graduated and numbered in simple proportion to the whole volume of the fluid.

ここから次のことが推論される。この流体を温度測定の物質とし、実験の特定の圧力のもとで、実験が δ<i>w</i> = 0 を与えた温度の範囲の全体にわたって、絶対温度（absolute temperature）は、流体の体積の全体に単純に比例して目盛りを刻み番号を付けた目盛りの上に示される。

### ¶95　p.572

> § 53. If the thermodynamic test repeated for the same fluid at different pressures gives still the same result, we have, for all pressures and temperatures within the range for which the supposed result δ<i>w</i> = 0 has been found by the experiment.
>
> <i>t</i> = <i>f</i>(<i>p</i>)<i>v</i> . . . . . . . . (24);
>
> where <i>f</i>(<i>p</i>) denotes a quantity which depends only on the pressure of the fluid and is independent of its density.

§ 53. 同じ流体について異なる圧力で熱力学的な試験を繰り返しても、なお同じ結果が得られるなら、想定した結果 δ<i>w</i> = 0 が実験で見いだされた範囲の内のすべての圧力と温度について、次が成り立つ。

<i>t</i> = <i>f</i>(<i>p</i>)<i>v</i> . . . . . . . . (24)

ここで <i>f</i>(<i>p</i>) は、流体の圧力だけによって決まり、その密度にはよらない量を表す。

訳注：「by the experiment.」の後の句点は誌面のとおり（文の流れからはコンマが自然）。

### ¶96　p.572

> § 54. Joule and Thomson’s experiments on the thermal effects of fluids in motion[注29] showed that for pressures of from one to five or six atmos hydrogen gas, common air, nitrogen, oxygen, and carbonic acid, all somewhat approximately fulfil the condition of passing through the porous plug without change of temperature,—hydrogen much more approximately, carbonic acid much less approximately, than any of the others. Hence we infer that absolute temperature is somewhat approximately proportional to the volume of the fluid, if any one of these gases be used as the thermometric fluid in a constant-pressure thermometer. We shall presently see that the requisite correction of this statement for the case of hydrogen is so small as to be almost within the limits of accuracy of the most accurate thermometric usage.

§ 54. ジュールとトムソン（Joule and Thomson）による、運動する流体の熱的な効果についての実験[注29]は、一から五、六アトモ（atmo）までの圧力では、水素ガス・普通の空気・窒素・酸素・炭酸が、どれもいくらか近似的に、温度を変えずに多孔質の栓を通り抜けるという条件を満たすことを示した。水素はほかのどれよりもはるかによく近似的に満たし、炭酸はほかのどれよりもはるかに近似が悪い。ここから、これらの気体のどれか一つを定圧温度計の温度測定の流体に用いるなら、絶対温度は流体の体積にいくらか近似的に比例する、と推論される。水素の場合に、この言明に要る補正は、最も精密な温度測定の慣行の精度の限界にほとんど収まるほど小さいことを、まもなく見る。

訳注：「atmo」は圧力の単位の名で「アトモ」と訳した。「atmos」はその複数形で、誌面のとおり。「carbonic acid」は今の二酸化炭素にあたるが、誌面の語に合わせて「炭酸」とした。

### ¶97　p.572

> § 55. In the case of common air, nitrogen, oxygen, and carbonic acid, the experiments showed a slight cooling effect upon the fluid in passing through the porous plug; in the case of hydrogen, a much smaller heating effect. According to the rigorous dynamical form of our statement of § 51, we have no right to measure these heating and cooling effects on any scale of temperature, as we have not yet formed a thermometric scale. And it is interesting to remark that in point of fact the thermodynamic experiment described in that section involves the use of a differential thermoscope (§ 13) and not of any intrinsic thermoscope at all; and in respect to this requisite it may be contrasted with the thermodynamic investigation of § 49 previously, which involved the use, not of any continuous thermoscope, but only of a single-temperature intrinsic thermoscope (§ 14). Now, instead of reckoning on any thermometric scale the cooling effect or the heating effect of passage through the plug, we have to measure the quantity of work (δ<i>w</i>) required to annul it, in the case of the majority of gases; and in the case of hydrogen, instead of reckoning on any thermometric scale the heating effect, we have to measure − δ<i>w</i> as explained in § 51. The experiments as actually made by Joule and Thomson simply gave the cooling effects and heating effects shown by mercury thermometers in the tranquil stream towards and from the plug; but the very thermometers that were used had been used by Joule in his original experiments determining the dynamical equivalent of heat, and again in his later experiments by which for the first time the specific heat of air at constant pressure was measured with sufficient accuracy for our present purpose. Hence by putting together different experiments which had actually been made with those thermometers of Joule’s, the operation of measuring δ<i>w</i>, at all events for the case of air, was virtually completed. Thus according to our present view the mercury thermometers are merely used as a step in aid of the measurement of δ<i>w</i>, and their scales may be utterly arbitrary, provided we know the quantity of work required to raise unit mass of any of the fluids concerned through the particular differences of temperature actually shown by the thermometers in the Joule and Thomson experiment. The best way of doing this of course is to take advantage of the best measurements, that is to say Regnault’s, of the thermal capacity of air at constant pressure, and then to calculate according to Joule’s own measurement the dynamical equivalent of the heat required to warm water through one degree of his own thermometers.

§ 55. 普通の空気・窒素・酸素・炭酸の場合には、実験は、流体が多孔質の栓を通り抜けるあいだにわずかに冷える効果を示した。水素の場合には、それよりずっと小さな熱する効果を示した。§ 51 で述べた言明の厳密な動力学的な形に従うなら、これらの熱する効果と冷える効果を、どんな温度の目盛りの上で測る権利も我々には無い。まだ温度の目盛りを作っていないからである。そして興味深いことに、実際、その節で述べた熱力学的な実験は、示差の感温器（differential thermoscope・§ 13）を用いるのであって、内在的な感温器（intrinsic thermoscope）はまったく用いない。この必要なものの点で、この実験は、先の § 49 の熱力学的な考察と対比できる。そちらは、連続的な感温器を用いず、ただ一つの温度だけを示す内在的な感温器（§ 14）を用いた。さて、栓を通ることによる冷える効果や熱する効果を、何かの温度の目盛りの上で数える代わりに、気体の大多数の場合には、それを打ち消すのに要る仕事の量（δ<i>w</i>）を測らなければならない。水素の場合には、熱する効果を何かの温度の目盛りの上で数える代わりに、§ 51 で説明したように − δ<i>w</i> を測らなければならない。ジュールとトムソンが実際に行った実験は、栓に向かう静かな流れと栓から出る静かな流れの中の水銀温度計が示す、冷える効果と熱する効果をそのまま与えただけである。しかし、用いたまさにその温度計は、ジュールが熱の動力学的当量（dynamical equivalent of heat）を決めたはじめの実験で用いたものであり、また、定圧での空気の比熱を、いまの目的に十分な精度で初めて測った後の実験でも用いたものであった。したがって、ジュールのその温度計で実際に行われた異なる実験を合わせることで、δ<i>w</i> を測る作業は、少なくとも空気の場合には、事実上なしとげられていた。こうして、いまの見方では、水銀温度計は δ<i>w</i> を測るための助けの一段として用いられるにすぎず、その目盛りはまったく任意でよい。ただし、関わる流体のどれについても、ジュールとトムソンの実験で温度計が実際に示した特定の温度の差だけ単位質量を上げるのに要る仕事の量を知っていればである。そうする最善の方法は、もちろん、定圧での空気の熱容量（thermal capacity）の最善の測定、すなわちルニョー（Regnault）の測定を用い、それからジュール自身の測定に従って、水を彼自身の温度計の一度だけ温めるのに要る熱の動力学的当量を計算することである。


### ¶98　p.572

> § 56. Let K be the thermal capacity, pressure constant, of the fluid experimented on, J the dynamical equivalent of the thermal unit, and δ<i>t</i> the cooling effect (reckoned negative when the effect is *rise* of temperature), as measured by Joule’s thermometers. We have
>
> δ<i>w</i> = JKδ<i>t</i> . . . . . . . . (25).
>
> Hence (16) becomes
>
> (<i>v</i>/<i>t</i>)・(<i>dt</i>/<i>dv</i>) = 1/(1 + (JK/<i>v</i>)・(δ<i>t</i>/δ<i>p</i>)) . . . . . . (26).
>
> The experiment showed δ<i>t</i> to be simply proportional to δ<i>p</i> not merely for an infinitesimal difference of pressures but for pressures up to 5 or 6 atmos. For the case of hydrogen[注30] the heating effect observed amounted, per 100 inches of mercury, to ·100 of a degree centigrade at temperatures of 4° or 5° centigrade, and to ·155 of a degree centigrade at temperatures of from 89° to 93° centigrade. The investigation was not carried out in sufficient detail to give any law of variation of this effect with temperature, and it was not even absolutely proved to be greater for the higher than for the lower temperature. In the circumstances we may take the mean of the results for the higher and lower temperatures, say ·13 per 100 inches of mercury, or ·039 per atmo. Hence if Π denotes the force per unit of area in the pressure called “one atmo,” we have
>
> δ<i>t</i>/δ<i>p</i> = − ·039/Π ,
>
> (<i>v</i>/<i>t</i>)・(<i>dt</i>/<i>dv</i>) = 1/(1 − ·039 JK/Π<i>v</i>) . . . . . . . . (27).
>
> Hence
>
> <i>dt</i>/<i>t</i> = <i>dv</i>/(<i>v</i> − ·039JK/Π) ,
>
> which gives by integration
>
> <i>t</i> = C(<i>v</i> − ·039JK/Π) . . . . . . . (28).
>
> The arbitrary constant C depends on the unit adopted for temperature. Let this be such that the difference of temperature between freezing and boiling is 100 (which will make our arbitrary scale agree with the ordinary centigrade scale in respect to the difference between these two temperatures). Denote now by <i>t</i><sub>0</sub> the absolute temperature corresponding to 0° C. The absolute temperature corresponding to 100° C. will be <i>t</i><sub>0</sub> + 100. Denote also by <i>v</i><sub>0</sub> and <i>v</i><sub>100</sub>, for the same two temperatures, the bulks of unit mass of hydrogen at any constant pressure within the limits of Joule and Thomson’s experiments, say, from one to five or six atmos. Then by dividing the value of each member of (28) for 0° C. by the difference of its values for 0° and 100°, we find
>
> <i>t</i><sub>0</sub>/100 = (<i>v</i><sub>0</sub> − ·039JK/Π)/(<i>v</i><sub>100</sub> − <i>v</i><sub>0</sub>) . . . . . . (29).
>
> Hence
>
> <i>t</i><sub>0</sub> = (100/E)(1 − ·039JK/Π<i>v</i><sub>0</sub>) . . . . (30);
>
> [p.573] where E denotes the expansion of hydrogen, pressure constant, from 0° to 100° C. in terms of its volume at 0°, that is to say,
>
> E = (<i>v</i><sub>100</sub> − <i>v</i><sub>0</sub>)/<i>v</i><sub>0</sub> . . . . . . . . (31).
>
> Let V<sub>0</sub> denote what the volume would be at 0° C. if the pressure were Π instead of the actual pressure <i>p</i>. We have
>
> <i>t</i><sub>0</sub> = (100/E)(1 − (V<sub>0</sub>/<i>v</i><sub>0</sub>) ·039JK/ΠV<sub>0</sub>) . . . . (32).

§ 56. 実験した流体の定圧での熱容量を K、熱の単位の動力学的当量を J、ジュールの温度計で測った冷える効果を δ<i>t</i>（効果が温度の*上昇*のときは負に数える）とする。すると

δ<i>w</i> = JKδ<i>t</i> . . . . . . . . (25)

したがって (16) は次のようになる。

(<i>v</i>/<i>t</i>)・(<i>dt</i>/<i>dv</i>) = 1/(1 + (JK/<i>v</i>)・(δ<i>t</i>/δ<i>p</i>)) . . . . . . (26)

実験は、δ<i>t</i> が δ<i>p</i> に単純に比例することを、圧力の差が無限小のときだけでなく、5 ないし 6 アトモまでの圧力について示した。水素の場合[注30]、観測された熱する効果は、水銀柱 100 インチあたり、摂氏 4° ないし 5° の温度で摂氏 ·100 度、摂氏 89° から 93° の温度で摂氏 ·155 度であった。この調べは、この効果が温度によってどう変わるかの法則を与えるほど細かくは行われず、この効果が低い温度より高い温度のほうで大きいことさえ確実には示されなかった。この事情では、高い温度と低い温度の結果の平均、たとえば水銀柱 100 インチあたり ·13、すなわち 1 アトモあたり ·039 をとってよい。したがって、「1 アトモ（one atmo）」と呼ぶ圧力での単位面積あたりの力を Π で表すなら、次が成り立つ。

δ<i>t</i>/δ<i>p</i> = − ·039/Π ,

(<i>v</i>/<i>t</i>)・(<i>dt</i>/<i>dv</i>) = 1/(1 − ·039 JK/Π<i>v</i>) . . . . . . . . (27)

したがって

<i>dt</i>/<i>t</i> = <i>dv</i>/(<i>v</i> − ·039JK/Π) ,

これは積分により次を与える。

<i>t</i> = C(<i>v</i> − ·039JK/Π) . . . . . . . (28)

任意の定数 C は、温度に採る単位によって決まる。凝固点と沸点のあいだの温度の差が 100 になるように採ることにしよう（こうすると、我々の任意の目盛りは、この二つの温度のあいだの差の点で、普通の摂氏の目盛りと一致する）。いま 0° C. に対応する絶対温度を <i>t</i><sub>0</sub> で表す。100° C. に対応する絶対温度は <i>t</i><sub>0</sub> + 100 となる。また同じ二つの温度で、ジュールとトムソンの実験の範囲内、たとえば 1 アトモから 5、6 アトモまでの任意の一定の圧力のもとでの、水素の単位質量の体積（bulk）を <i>v</i><sub>0</sub> と <i>v</i><sub>100</sub> で表す。すると、(28) の各辺の 0° C. での値を、0° と 100° での値の差で割って、次を得る。

<i>t</i><sub>0</sub>/100 = (<i>v</i><sub>0</sub> − ·039JK/Π)/(<i>v</i><sub>100</sub> − <i>v</i><sub>0</sub>) . . . . . . (29)

したがって

<i>t</i><sub>0</sub> = (100/E)(1 − ·039JK/Π<i>v</i><sub>0</sub>) . . . . (30)

[p.573] ここで E は、定圧のもとで 0° から 100° C. までの水素の膨張を、0° での体積を単位として表したもの、すなわち

E = (<i>v</i><sub>100</sub> − <i>v</i><sub>0</sub>)/<i>v</i><sub>0</sub> . . . . . . . . (31)

である。圧力が実際の圧力 <i>p</i> でなく Π であったとしたときの 0° C. での体積を V<sub>0</sub> で表す。すると

<i>t</i><sub>0</sub> = (100/E)(1 − (V<sub>0</sub>/<i>v</i><sub>0</sub>) ·039JK/ΠV<sub>0</sub>) . . . . (32)

訳注：§ 56 は誌面で小さな活字の段で、p.573 の「Regnault finds」の字下げまで一つの段として続く。小数は誌面のとおり中黒の小数点（·039 は 0.039）で置いた。(26) の分母の (JK/<i>v</i>)・(δ<i>t</i>/δ<i>p</i>) は誌面では二つの分数を並べた形。(28) の番号の左の括弧は誌面で崩れて「\(28)」のように見えるが (28) として置いた。

### ¶99　p.573

> Regnault finds (*Expériences*, vol. ii. p. 122) that the value of K/ΠV<sub>0</sub> for hydrogen agrees within ½ per cent. with its value for common air; and for common air he finds K = ·238. Thus with 423·5 for the value of J in metres (§ 9 above) we find JK = 100·79 metres. And Regnault’s observations on the density of air give for ΠV<sub>0</sub> (or the height of the homogeneous atmosphere at 0° C.) 7990 metres. Hence for common air, and therefore also for hydrogen, JK/ΠV<sub>0</sub> = ·0126; and thus (32) becomes
>
> <i>t</i><sub>0</sub> = (100/E)(1 + <i>c</i>V<sub>0</sub>/<i>v</i><sub>0</sub>) . . . . . . . (33),
>
> with <i>c</i> = − ·00049 for hydrogen. For this gas expanding under constant pressure of one atmo Regnault found (*Expériences*, vol. i. p. 80) E = ·36613, which gives 100/E = 273·13. Hence (33), with <i>v</i><sub>0</sub> = V<sub>0</sub>, gives
>
> <i>t</i><sub>0</sub> = 273·00 . . . . . . . . (34);
>
> that is to say:—

ルニョーは（『実験』〔*Expériences*〕第 2 巻 122 ページ）、水素についての K/ΠV<sub>0</sub> の値が、普通の空気についての値と ½ パーセントの内で一致することを見いだしている。そして普通の空気について、彼は K = ·238 を見いだしている。そこで J の値をメートルで 423·5 とすると（上の § 9）、JK = 100·79 メートルを得る。また、空気の密度についてのルニョーの観測は、ΠV<sub>0</sub>（すなわち 0° C. での一様な大気の高さ）として 7990 メートルを与える。したがって、普通の空気について、またそれゆえ水素についても、JK/ΠV<sub>0</sub> = ·0126 であり、こうして (32) は次のようになる。

<i>t</i><sub>0</sub> = (100/E)(1 + <i>c</i>V<sub>0</sub>/<i>v</i><sub>0</sub>) . . . . . . . (33)

ここで水素については <i>c</i> = − ·00049 である。この気体が 1 アトモの一定の圧力のもとで膨張するとき、ルニョーは（『実験』第 1 巻 80 ページ）E = ·36613 を見いだした。これは 100/E = 273·13 を与える。したがって (33) は、<i>v</i><sub>0</sub> = V<sub>0</sub> として、次を与える。

<i>t</i><sub>0</sub> = 273·00 . . . . . . . . (34)

すなわち次のとおりである。

訳注：小さな活字の § 56 の中の、字下げで始まる段。ルニョーの書名は誌面で *Expériences* と略して斜体で挙げてあり、「『実験』」と訳した。

### ¶100　p.573

> ［欄外：Evaluation of ratio of the absolute temperature corresponding to 100° C. to the absolute temperature corresponding to 0° C.］§ 57. We conclude from Regnault’s observations on the expansion of hydrogen from 0° to 100° C. under a constant pressure of one atmo, and from the small heating effect discovered in Joule and Thomson’s experiments on the forcing of hydrogen through a porous plug, that the absolute temperature of melting ice is 273·00°, if the unit or degree of absolute temperature is so chosen as to make the difference one hundred between the temperatures of melting ice and of water with steam at one atmo of pressure.

［欄外：100° C. に対応する絶対温度と 0° C. に対応する絶対温度の比の値を求める］§ 57. 1 アトモの一定の圧力のもとでの 0° から 100° C. までの水素の膨張についてのルニョーの観測と、多孔質の栓に水素を押し通すジュールとトムソンの実験で見いだされた小さな熱する効果とから、次のように結論する。融ける氷と、1 アトモの圧力で水蒸気と共にある水との温度の差が百になるように絶対温度の単位すなわち度を選ぶなら、融ける氷の絶対温度は 273·00° である。

訳注：欄外の見出しは § 57 と § 58 の頭の脇にかけて置かれている。

### ¶101　p.573

> § 58. An almost identical number for that most important physical constant, the absolute temperature of melting ice, is obtained from observations on common air, and a not very different number from observations on carbonic acid, the only two gases besides hydrogen for which Regnault (*Expériences*, vol. i. p. 90) measured the expansion under constant pressure, and for which Joule and Thomson made their experiment on the thermal effect of passage through a porous plug. For each of these two gases the thermal effect observed was a lowering of temperature, and was found to vary at different temperatures very nearly in the inverse proportion of the square of the temperature C., by mercury thermometer, with 273 added. Hence nearly enough for use in the small term of the denominator of (26) we have, for air and carbonic acid,
>
> δ<i>t</i>/δ<i>p</i> = A(273/<i>t</i>)<sup>2</sup> <i>p</i>/Π . . . . . . . (35),
>
> where <i>t</i> denotes as before absolute temperature, and A the amount of the cooling effect per atmo of difference of pressures, on the two sides of the plug, at the temperature of melting ice. The values of A found for common air and carbonic acid are ·275 and 1·388. Regnault (*Expériences*, vol. ii. p. 126) finds JK/ΠV<sub>0</sub> greater for carbonic acid than for common air in the ratio of 1·39 to 1 on the average of temperatures from 0° to 210°. But he found also that the specific heat of carbonic acid varies greatly with the temperature; and, taking the mean of the values which he finds for it at 0° and 100°, p. 130, as the proper mean for our present purpose, we find for JK/ΠV<sub>0</sub>, a value 1·29 times its value for common air. From these experimental results we find by the mathematical process below (§ 61) still the same approximate formula (33), but with <i>c</i> = + ·0026 for common air and <i>c</i> = + ·0163 for carbonic acid. At constant pressure of one atmo Regnault’s measurements gave E = ·36706 for common air, and E = ·3710 for carbonic acid; and dividing 100 by these decimals we find respectively 272·44 and 269·5. The corrections on these numbers by formula (33) to give the absolute temperature of freezing are accordingly + ·70 and + 4·4, and the corresponding estimates for the required absolute temperature are 273·14 and 273·9. Bringing together the results in the three cases, we see them conveniently in the following table:—
>
> Name of Gas. ｜ Expansion at one atmo according to Regnault. E. ｜ Proper mean[注31] cooling-effect of forcing through porous plug per atmo according to Joule and Thomson. M. ｜ Uncorrected estimate of absolute temperature of melting ice. 100/E. ｜ Correction calculated from cooling-effect. (100/E) × (JK/ΠV<sub>0</sub>) M. ｜ Resulting estimate of absolute temperature of melting ice. <i>t</i><sub>0</sub>.
>
> Hydrogen ｜ ·36613 ｜ − 0°·039 ｜ 273·13 ｜ − 0°·13 ｜ 273·00
>
> Air ｜ ·36706 ｜ + 0°·208 ｜ 272·44 ｜ + 0°·70 ｜ 273·14
>
> Carbonic acid ｜ ·37100 ｜ + 1°·105 ｜ 269·5 ｜ + 4°·4 ｜ 273·9

§ 58. あの最も重要な物理定数、すなわち融ける氷の絶対温度について、ほとんど同じ数が普通の空気の観測から得られ、それほど違わない数が炭酸の観測から得られる。この二つは、水素のほかに、ルニョーが（『実験』第 1 巻 90 ページ）定圧のもとでの膨張を測り、かつジュールとトムソンが多孔質の栓を通る際の熱的な効果の実験を行った、ただ二つの気体である。この二つの気体のどちらについても、観測された熱的な効果は温度の低下であり、異なる温度では、水銀温度計による摂氏の温度に 273 を足したものの二乗にほぼ正確に反比例して変わることが見いだされた。したがって、(26) の分母の小さな項に用いるには十分な近さで、空気と炭酸について次が成り立つ。

δ<i>t</i>/δ<i>p</i> = A(273/<i>t</i>)<sup>2</sup> <i>p</i>/Π . . . . . . . (35)

ここで <i>t</i> は前と同じく絶対温度を表し、A は、融ける氷の温度で、栓の両側の圧力の差 1 アトモあたりの冷える効果の大きさを表す。普通の空気と炭酸について見いだされた A の値は ·275 と 1·388 である。ルニョーは（『実験』第 2 巻 126 ページ）、0° から 210° までの温度の平均で、JK/ΠV<sub>0</sub> が普通の空気より炭酸のほうが 1·39 対 1 の比で大きいことを見いだしている。しかし彼はまた、炭酸の比熱が温度によって大きく変わることも見いだした。そこで、彼が 0° と 100° で見いだした値（130 ページ）の平均を、いまの目的に適した平均として採ると、JK/ΠV<sub>0</sub> について、普通の空気での値の 1·29 倍の値を得る。これらの実験の結果から、下（§ 61）の数学的な手続きによって、やはり同じ近似の式 (33) を得るが、<i>c</i> は普通の空気について + ·0026、炭酸について + ·0163 となる。1 アトモの一定の圧力のもとで、ルニョーの測定は、普通の空気について E = ·36706、炭酸について E = ·3710 を与えた。100 をこれらの小数で割ると、それぞれ 272·44 と 269·5 を得る。凝固の絶対温度を与えるための、式 (33) によるこれらの数への補正は、したがって + ·70 と + 4·4 であり、求める絶対温度の対応する見積もりは 273·14 と 273·9 である。三つの場合の結果を集めると、次の表に見やすく示される。

気体の名 ｜ ルニョーによる 1 アトモでの膨張。E ｜ ジュールとトムソンによる、多孔質の栓に押し通すことの 1 アトモあたりの冷える効果の適切な平均[注31]。M ｜ 融ける氷の絶対温度の、補正しない見積もり。100/E ｜ 冷える効果から計算した補正。(100/E) × (JK/ΠV<sub>0</sub>) M ｜ 融ける氷の絶対温度の、結果としての見積もり。<i>t</i><sub>0</sub>

水素 ｜ ·36613 ｜ − 0°·039 ｜ 273·13 ｜ − 0°·13 ｜ 273·00

空気 ｜ ·36706 ｜ + 0°·208 ｜ 272·44 ｜ + 0°·70 ｜ 273·14

炭酸 ｜ ·37100 ｜ + 1°·105 ｜ 269·5 ｜ + 4°·4 ｜ 273·9

訳注：(35) の右辺の終わりは誌面のとおり <i>p</i>/Π。計算では 1/Π になる（水素の δ<i>t</i>/δ<i>p</i> = − ·039/Π と同じ形で、§ 60 も δ<i>t</i>/δ<i>p</i> は圧力によらないとして θ/Π と置き、§ 61 は θ = A(<i>t</i><sub>0</sub>/<i>t</i>)<sup>2</sup> とする）。表の数は誌面のとおり。計算では、炭酸の M は § 61 の ·756A から ·756 × 1·388 ≈ 1·049 になり（誌面 1·105）、補正の欄の式に JK/ΠV<sub>0</sub> = 1·29 × ·0126 と誌面の M = 1·105 を入れると約 4·8（<i>c</i> ≈ ·018）になる。誌面の <i>c</i> = + ·0163 と補正 + 4·4 は、1·29 × ·0126 ≈ ·0163 と合う。空気の補正は 272·44 × ·0126 × ·208 ≈ ·71（誌面 ·70）。段は p.573 の左段の下から右段の頭へ続く。表は誌面では見出しの行と三つの数の行から成り、見出しの語は誌面で行を割って組まれている（Expan- sion、Uncor- rected esti- mate など）のを繋いで置いた。炭酸の E は本文では ·3710、表では ·37100 で、誌面のとおり。水素の補正の欄の「− 0°·13」の度の印は誌面でにじんでいる。

### ¶102　p.573

> The close agreement of the results from hydrogen and common air is very satisfactory, and it is interesting to see it brought about with so large a correction calculated from the Joule and Thomson effect. It is also interesting to see the sevenfold larger correction of nearly 5° bringing so nearly the same result from the 1 per cent. larger expansion of carbonic acid. The ⅓ per cent. discrepance which remains between the results from carbonic acid and from hydrogen is not satisfactory, and requires explanation, particularly when we remark that, of five measurements by Regnault (*Expériences*, vol. i. p. 84) of the expansion of carbonic acid under constant pressure of one atmo, all lie within 1/5·7 per cent. of the mean number ·3710 which he has given, and we have taken, as his result.

水素と普通の空気からの結果がよく一致することは非常に満足のいくことであり、それがジュールとトムソンの効果から計算したこれほど大きな補正によってもたらされているのを見るのは興味深い。また、七倍大きい 5° 近い補正が、炭酸の 1 パーセント大きい膨張から、これほど近い同じ結果をもたらすのを見るのも興味深い。炭酸からの結果と水素からの結果のあいだに残る ⅓ パーセントの食い違いは満足のいくものではなく、説明を要する。とくに、1 アトモの一定の圧力のもとでの炭酸の膨張についてのルニョーの五つの測定（『実験』第 1 巻 84 ページ）が、すべて、彼が与え、我々が彼の結果として採った平均の数 ·3710 から 1/5·7 パーセントの内にあることに注意すると、そうである。

訳注：「discrepance」は誌面のとおりの綴り（今の discrepancy）。⅓ と 1/5·7 は誌面では分数の形で組まれている。

### ¶103　p.573

> Notwithstanding that the Joule and Thomson correction is so much greater for common air than for hydrogen, the result from common air is probably the most trustworthy of the three, because both Regnault’s experiments and Joule and Thomson’s were probably more accurate for air than for either of the other two gases. The true result to one place of decimals may therefore be considered as most probably being 273·1°, but the probability that it is nearer 273·1° than 273·0° is scarcely enough to make it worth while to use in any ordinary thermodynamic calculations any other number than 273°, which is exactly that found from hydrogen.

ジュールとトムソンの補正は水素より普通の空気のほうがはるかに大きいにもかかわらず、普通の空気からの結果が三つのうちでおそらく最も信頼できる。ルニョーの実験も、ジュールとトムソンの実験も、ほかの二つの気体のどちらより空気についてのほうがおそらく精確だったからである。したがって、小数第一位までの真の結果は、273·1° である見込みが最も大きいと考えてよい。しかし、それが 273·0° より 273·1° に近い見込みは、普通の熱力学の計算に、水素から見いだされた値にちょうど等しい 273° 以外の数を用いるに値するほどには、ほとんど大きくない。

### ¶104　p.573

> § 59. The real meaning of our result 273·1° for the absolute temperature of melting ice, expressed without any choice of degrees or units for temperature, is that the ratio of the temperature at which vapour of water has a pressure of one atmo to the temperature at which ice melts is 373·1/273·1. Still another way of saying the same thing, this time eliminating all numerical reckoning of temperature, is (see THERMODYNAMICS) as follows:—

§ 59. 融ける氷の絶対温度についての我々の結果 273·1° の本当の意味は、温度の度や単位を何も選ばずに言い表すなら、水の蒸気が 1 アトモの圧力を持つ温度と、氷が融ける温度との比が 373·1/273·1 だ、ということである。同じことのさらに別の言い方は、今度は温度の数による勘定をすべて除いて、次のとおりである（「熱力学」〔THERMODYNAMICS〕の項を見よ）。

訳注：THERMODYNAMICS は誌面で小さな大文字。同じ事典の別の項を指す。

### ¶105　p.573

> ［欄外：Determination of duty of perfect engine with source and refrigerator at those temperatures.］FOR EVERY HUNDRED UNITS OF HEAT CONVERTED INTO WORK BY A PERFECT THERMODYNAMIC ENGINE, 373·1 ARE TAKEN FROM THE SOURCE, AND 273·1 REJECTED TO THE REFRIGERATOR, IF THE TEMPERATURE OF THE SOURCE BE THAT AT WHICH STEAM OF WATER HAS A PRESSURE OF ONE ATMO, AND THE TEMPERATURE OF THE REFRIGERATOR THAT AT WHICH ICE MELTS.

［欄外：それらの温度に熱源と冷却器を置いた完全な機関の効率（duty）を決める］完全な熱力学的な機関によって仕事に変えられる熱の百単位ごとに、熱源から 373·1 単位が取られ、冷却器へ 273·1 単位が捨てられる。ただし、熱源の温度は水の蒸気が 1 アトモの圧力を持つ温度、冷却器の温度は氷が融ける温度とする。

訳注：この段は誌面で全体が小さな大文字で組まれ、強調の形になっている。「refrigerator」は熱を受け取る低温の側として「冷却器」と訳した。欄外の「duty」は機関の働きの度合いの意で、仮に「効率」と訳した。

### ¶106　p.573

> § 60. *Integration of differential equation* (26), § 56, *between volume and absolute temperature for a gas, derived from the Joule and Thomson experiment.*
>
> Returning to § 56 we may write equation (26) as follows:—
>
> <i>t</i>(<i>dv</i>/<i>dt</i>) − <i>v</i> = JK(δ<i>t</i>/δ<i>p</i>) . . . . . . . . (36).
>
> For each of the five gases experimented on, namely, common air, oxygen, nitrogen, carbonic acid, hydrogen, the experiment showed that, for all pressures up to five or six atmos, δ<i>t</i>/δ<i>p</i> was sensibly independent of the pressure, but that it varied very considerably with the temperature. Hence, if we put δ<i>t</i>/δ<i>p</i> = θ/Π, θ, which will [p.574] thus denote the cooling effect per atmo of differential pressure, is a function of the temperature, and is independent of the whole pressure. With this notation (36) becomes
>
> <i>t</i>(<i>dv</i>/<i>dt</i>) − <i>v</i> = (JK/Π)θ .
>
> This is a linear equation in <i>z</i> with a second member, if for a moment we put <i>z</i> = log <i>t</i>. Integrating it, and replacing <i>t</i>, we find, as the complete integral,
>
> <i>v</i> = <i>t</i>{<i>v</i><sub>0</sub>/<i>t</i><sub>0</sub> + (JK/Π)∫<sub><i>t</i><sub>0</sub></sub><sup><i>t</i></sup> θ<i>dt</i>/<i>t</i><sup>2</sup>} . . . . . . . (37).

§ 60. **ジュールとトムソンの実験から導いた、気体の体積と絶対温度のあいだの微分方程式 (26)（§ 56）の積分**

§ 56 に戻ると、式 (26) は次のように書ける。

<i>t</i>(<i>dv</i>/<i>dt</i>) − <i>v</i> = JK(δ<i>t</i>/δ<i>p</i>) . . . . . . . . (36)

実験した五つの気体、すなわち普通の空気・酸素・窒素・炭酸・水素のどれについても、実験は、5、6 アトモまでのすべての圧力で、δ<i>t</i>/δ<i>p</i> は圧力にほとんどよらないが、温度によってはかなり大きく変わることを示した。したがって δ<i>t</i>/δ<i>p</i> = θ/Π と置くなら、θ は、[p.574] こうして差の圧力 1 アトモあたりの冷える効果を表すことになり、温度の関数であって、全体の圧力にはよらない。この記法で (36) は次のようになる。

<i>t</i>(<i>dv</i>/<i>dt</i>) − <i>v</i> = (JK/Π)θ

これは、しばらく <i>z</i> = log <i>t</i> と置くなら、<i>z</i> についての、右辺（second member）を持つ線形の方程式である。これを積分し、<i>t</i> に戻すと、完全な積分（complete integral）として次を得る。

<i>v</i> = <i>t</i>{<i>v</i><sub>0</sub>/<i>t</i><sub>0</sub> + (JK/Π)∫<sub><i>t</i><sub>0</sub></sub><sup><i>t</i></sup> θ<i>dt</i>/<i>t</i><sup>2</sup>} . . . . . . . (37)

訳注：§ 60 の見出しは誌面で小さな活字の斜体で、式の番号 (26) と「§ 56,」だけが立体。「Returning to § 56」の行は字下げで始まり、ここから p.574 の (37) までが一つの段。「second member」は方程式の右辺のことで、未知の量を含まない項がある（非斉次の）方程式の意。

### ¶107　p.574

> § 61. *Expansions of different gases, pressure constant, calculated from the Joule and Thomson experiment.* We have from equation (37)
>
> (<i>v</i> − <i>v</i><sub>0</sub>)/<i>v</i><sub>0</sub> = ((<i>t</i> − <i>t</i><sub>0</sub>)/<i>t</i><sub>0</sub>){1 + (JK<i>t</i><sub>0</sub>/Π<i>v</i><sub>0</sub>)・(1/(1 − <i>t</i><sub>0</sub>/<i>t</i>))∫<sub><i>t</i><sub>0</sub></sub><sup><i>t</i></sup> θ<i>dt</i>/<i>t</i><sup>2</sup>} . . . (38).
>
> For each of the gases experimented on, except hydrogen, θ was found to vary nearly in the inverse ratio of <i>t</i><sup>2</sup>. Putting then θ = A(<i>t</i><sub>0</sub>/<i>t</i>)<sup>2</sup>, we find
>
> <i>t</i><sub>0</sub>∫<sub><i>t</i><sub>0</sub></sub><sup><i>t</i></sup> θ<i>dt</i>/<i>t</i><sup>2</sup> = ⅓A[1 − (<i>t</i><sub>0</sub>/<i>t</i>)<sup>3</sup>] .
>
> Hence, for these gases at pressures from 0 to 5 or 6 atmos, (38) becomes
>
> (<i>v</i> − <i>v</i><sub>0</sub>)/<i>v</i><sub>0</sub> = ((<i>t</i> − <i>t</i><sub>0</sub>)/<i>t</i><sub>0</sub>){1 + ⅓A(JK/Π<i>v</i><sub>0</sub>)[1 + <i>t</i><sub>0</sub>/<i>t</i> + (<i>t</i><sub>0</sub>/<i>t</i>)<sup>2</sup>]} . . (39).
>
> This shows that the “proper mean cooling effect” (M in the table of § 58) is
>
> ⅓[1 + <i>t</i><sub>0</sub>/(100 + <i>t</i><sub>0</sub>) + (<i>t</i><sub>0</sub>/(100 + <i>t</i><sub>0</sub>))<sup>2</sup>]A ,
>
> = ⅓(1 + 1/1·3663 + 1/1·3663<sup>2</sup>)A = ·756A ,
>
> which differs so little from
>
> ½(1 + 1/1·3663<sup>2</sup>)A = ·769A ,
>
> the arithmetic mean of the cooling effects at 0° and 100° C., that if we had simply taken the arithmetic mean for each of the other gases, as for want of knowing better we took it for hydrogen, the difference in the result would have been barely perceptible.

§ 61. **ジュールとトムソンの実験から計算した、定圧での異なる気体の膨張** 式 (37) から次を得る。

(<i>v</i> − <i>v</i><sub>0</sub>)/<i>v</i><sub>0</sub> = ((<i>t</i> − <i>t</i><sub>0</sub>)/<i>t</i><sub>0</sub>){1 + (JK<i>t</i><sub>0</sub>/Π<i>v</i><sub>0</sub>)・(1/(1 − <i>t</i><sub>0</sub>/<i>t</i>))∫<sub><i>t</i><sub>0</sub></sub><sup><i>t</i></sup> θ<i>dt</i>/<i>t</i><sup>2</sup>} . . . (38)

実験した気体のどれについても、水素を除いて、θ は <i>t</i><sup>2</sup> にほぼ反比例して変わることが見いだされた。そこで θ = A(<i>t</i><sub>0</sub>/<i>t</i>)<sup>2</sup> と置くと、次を得る。

<i>t</i><sub>0</sub>∫<sub><i>t</i><sub>0</sub></sub><sup><i>t</i></sup> θ<i>dt</i>/<i>t</i><sup>2</sup> = ⅓A[1 − (<i>t</i><sub>0</sub>/<i>t</i>)<sup>3</sup>]

したがって、0 から 5、6 アトモまでの圧力でのこれらの気体について、(38) は次のようになる。

(<i>v</i> − <i>v</i><sub>0</sub>)/<i>v</i><sub>0</sub> = ((<i>t</i> − <i>t</i><sub>0</sub>)/<i>t</i><sub>0</sub>){1 + ⅓A(JK/Π<i>v</i><sub>0</sub>)[1 + <i>t</i><sub>0</sub>/<i>t</i> + (<i>t</i><sub>0</sub>/<i>t</i>)<sup>2</sup>]} . . (39)

これは、「冷える効果の適切な平均」（§ 58 の表の M）が次であることを示す。

⅓[1 + <i>t</i><sub>0</sub>/(100 + <i>t</i><sub>0</sub>) + (<i>t</i><sub>0</sub>/(100 + <i>t</i><sub>0</sub>))<sup>2</sup>]A ,

= ⅓(1 + 1/1·3663 + 1/1·3663<sup>2</sup>)A = ·756A ,

これは、0° と 100° C. での冷える効果の算術平均

½(1 + 1/1·3663<sup>2</sup>)A = ·769A ,

とほとんど違わない。そのため、もしほかの気体のそれぞれについても、よりよいことを知らないために水素について採ったように単純に算術平均を採っていたとしても、結果の違いはかろうじて感じ取れる程度だったであろう。

訳注：§ 61 の見出しは誌面で斜体で、同じ行に本文が続く。(38)・(39) の波括弧は誌面では左右の大きな括弧で組まれている。·769A は誌面のとおり。計算では ½(1 + 1/1·3663<sup>2</sup>) ≈ ·768 になる（·756 は計算と合う）。

### ¶108　p.574

> § 62. Modifying (39) or (38) to suit any two temperatures, <i>t</i>, <i>t</i>′, we have
>
> (<i>v</i> − <i>v</i>′)/<i>v</i>′ = ((<i>t</i> − <i>t</i>′)/<i>t</i>′)(1 + (JK/Π<i>v</i>′)<i>m</i>) . . . . . . (40),
>
> <i>m</i> denoting the proper mean cooling effect per atmo in the Joule and Thomson experiment (to be reckoned as negative in the case of hydrogen or any other gas, if there is any other, in which the experiment shows a heating effect). This “proper mean” may be taken as the arithmetic mean of the values for <i>t</i> and <i>t</i>′, unless <i>t</i> − <i>t</i>′ considerably exceeds 100.

§ 62. (39) または (38) を任意の二つの温度 <i>t</i>、<i>t</i>′ に合うように直すと、次を得る。

(<i>v</i> − <i>v</i>′)/<i>v</i>′ = ((<i>t</i> − <i>t</i>′)/<i>t</i>′)(1 + (JK/Π<i>v</i>′)<i>m</i>) . . . . . . (40)

ここで <i>m</i> は、ジュールとトムソンの実験での 1 アトモあたりの冷える効果の適切な平均を表す（水素の場合、またほかにもあるなら、実験が熱する効果を示すほかの気体の場合には、負に数える）。この「適切な平均」は、<i>t</i> − <i>t</i>′ が 100 を大きく超えないかぎり、<i>t</i> と <i>t</i>′ での値の算術平均として採ってよい。

### ¶109　p.574

> To reduce (40) to numbers, let V<sub>0</sub> be the volume of unit mass of the gas when at the temperature of melting ice, and under one atmo of pressure. Regnault (vol. ii. p. 303) finds that the value of K/V<sub>0</sub> is within 1 per cent. the same for oxygen, nitrogen, and hydrogen as for common air. He also (vol. ii. pp. 224–226) finds K to be the same for common air at from 1 to 12 atmos; for hydrogen, 1 to 9; for carbonic acid, 1 to 37.

(40) を数に直すために、融ける氷の温度で 1 アトモの圧力のもとにあるときの、気体の単位質量の体積を V<sub>0</sub> とする。ルニョー（第 2 巻 303 ページ）は、K/V<sub>0</sub> の値が、酸素・窒素・水素について、普通の空気についての値と 1 パーセントの内で同じであることを見いだしている。彼はまた（第 2 巻 224–226 ページ）、K が、普通の空気については 1 から 12 アトモで、水素については 1 から 9 アトモで、炭酸については 1 から 37 アトモで同じであることを見いだしている。

### ¶110　p.574

> No doubt similar constancy would be found for oxygen and nitrogen. Hence, as above (§ 56), for common air we still have JK/ΠV<sub>0</sub> = ·0126, and thus (40) becomes
>
> (<i>v</i> − <i>v</i>′)/<i>v</i>′ = ((<i>t</i> − <i>t</i>′)/<i>t</i>′)(1 + (V<sub>0</sub>/<i>v</i>′) ·0126<i>m</i>) {for common air, oxygen, hydrogen, and nitrogen} . . (41).

酸素と窒素についても、同じような一定さが見いだされるに違いない。したがって、上（§ 56）と同じく、普通の空気について、やはり JK/ΠV<sub>0</sub> = ·0126 であり、こうして (40) は次のようになる。

(<i>v</i> − <i>v</i>′)/<i>v</i>′ = ((<i>t</i> − <i>t</i>′)/<i>t</i>′)(1 + (V<sub>0</sub>/<i>v</i>′) ·0126<i>m</i>) {普通の空気・酸素・水素・窒素について} . . (41)

訳注：(41) の「for common air, oxygen, hydrogen, and nitrogen」は、誌面では式の右に大きな波括弧でくくって四行に組まれている。

### ¶111　p.574

> If in this formula we take <i>t</i> and <i>t</i>′ for the temperatures of 100° C. and 0° C., (<i>v</i>–<i>v</i>′)/<i>v</i>′ becomes 100/273·1 or ·3662; and we therefore find
>
> E = ·3662(1 + (V<sub>0</sub>/<i>v</i><sub>0</sub>) ·0126<i>m</i>) . . . . . (42),
>
> which agrees with (33) above.

この式で <i>t</i> と <i>t</i>′ を 100° C. と 0° C. の温度とすると、(<i>v</i>–<i>v</i>′)/<i>v</i>′ は 100/273·1 すなわち ·3662 となる。したがって次を得る。

E = ·3662(1 + (V<sub>0</sub>/<i>v</i><sub>0</sub>) ·0126<i>m</i>) . . . . . (42)

これは上の (33) と合う。

### ¶112　p.574

> § 63. The values given by Joule and Thomson’s experiment for <i>m</i> are − 0·039° for hydrogen, + 0·208° for air, + 0·253° for oxygen, and + 0·249° for nitrogen.

§ 63. ジュールとトムソンの実験が <i>m</i> について与える値は、水素で − 0·039°、空気で + 0·208°、酸素で + 0·253°、窒素で + 0·249° である。

訳注：§ 63 から本文はふたたび大きな活字に戻る。

### ¶113　p.574

> From these and from the previous results for carbonic acid (§ 58) we have the following table for calculating the expansions from 0° C. to 100° C. of the gases named:—
>
> Name of Gas. ｜ Expansion under constant pressure (= E).
>
> Hydrogen ｜ ·3662 (1 − 0·00049 V<sub>0</sub>/<i>v</i><sub>0</sub>)
>
> Common air ｜ ·3662 (1 + 0·0026 V<sub>0</sub>/<i>v</i><sub>0</sub>)
>
> Oxygen ｜ ·3662 (1 + 0·0032 V<sub>0</sub>/<i>v</i><sub>0</sub>)
>
> Nitrogen ｜ ·3662 (1 + 0·0031 V<sub>0</sub>/<i>v</i><sub>0</sub>)
>
> Carbonic acid ｜ ·3662 (1 + 0·0163 V<sub>0</sub>/<i>v</i><sub>0</sub>) ｜ . . (43).

これらと、炭酸についての先の結果（§ 58）とから、名を挙げた気体の 0° C. から 100° C. までの膨張を計算するための次の表を得る。

気体の名 ｜ 定圧のもとでの膨張（= E）

水素 ｜ ·3662 (1 − 0·00049 V<sub>0</sub>/<i>v</i><sub>0</sub>)

普通の空気 ｜ ·3662 (1 + 0·0026 V<sub>0</sub>/<i>v</i><sub>0</sub>)

酸素 ｜ ·3662 (1 + 0·0032 V<sub>0</sub>/<i>v</i><sub>0</sub>)

窒素 ｜ ·3662 (1 + 0·0031 V<sub>0</sub>/<i>v</i><sub>0</sub>)

炭酸 ｜ ·3662 (1 + 0·0163 V<sub>0</sub>/<i>v</i><sub>0</sub>) ｜ . . (43)

訳注：誌面では、五つの行の式を右の大きな波括弧でくくり、まとめて式の番号 (43) を付けている。気体の名と式のあいだは点線でつながれている。

### ¶114　p.574

> These formulæ must be exceedingly near the truth for all pressures from 0 to 6 atmos, because within this range the thermal effects in the Joule and Thomson experiment were very approximately in simple proportion to the differences of pressure on the two sides of the plug. The following table of results calculated from (43) for several pressures of from 0 to 6 atmos is interesting as showing such different expansions for the different cases, determined by thermodynamic theory from Regnault’s measurements of specific heats and Joule and Thomson’s of their particular thermal effect, with absolutely no direct measurement of expansion except the one for common air at one atmo, shown as the third entry of column 5 in the table. The other five entries of column 5 show a fair amount of agreement between our theoretical results and the only direct measurements by Regnault. More of direct measurement, to allow a more extensive comparison, is very desirable.
>
> Name of Gas. ｜ Ratio of Bulk at 0° C. to Bulk supposing Pressure were 1 atmo at the same temperature. <i>v</i><sub>0</sub>/V<sub>0</sub>. ｜ Ratio of Density at 0° C. to Density supposing Pressure were 1 atmo at the same temperature. V<sub>0</sub>/<i>v</i><sub>0</sub>. ｜ Expansion, pressure constant, from 0° to 100° C. According to theory. ｜ Expansion, pressure constant, from 0° to 100° C. According to direct experiments by Regnault.
>
> Hydrogen ｜ ∞ ｜ 0 ｜ ·3662 ｜ ...
>
> ｜ 1 ｜ 1 ｜ ·3660 ｜ ·36613
>
> ｜ 1/3 ｜ 3 ｜ ·3657 ｜ ...
>
> ｜ 1/3·35 ｜ 3·35 ｜ ·3656 ｜ ·36616
>
> ｜ 1/6 ｜ 6 ｜ ·3651 ｜ ...
>
> Common Air ｜ ∞ ｜ 0 ｜ ·3662 ｜ ...
>
> ｜ 1 ｜ 1 ｜ ·3672 ｜ ·36706
>
> ｜ 1/3 ｜ 3 ｜ ·3691 ｜ ...
>
> ｜ 1/3·38 ｜ 3·38 ｜ ·3694 ｜ ·36954
>
> ｜ 1/6 ｜ 6 ｜ ·3719 ｜ ...
>
> Oxygen ｜ ∞ ｜ 0 ｜ ·3662 ｜ ...
>
> ｜ 1 ｜ 1 ｜ ·3674 ｜ ...
>
> ｜ 1/3 ｜ 3 ｜ ·3697 ｜ ...
>
> ｜ 1/6 ｜ 6 ｜ ·3732 ｜ ...
>
> Nitrogen ｜ ∞ ｜ 0 ｜ ·3662 ｜ ...
>
> ｜ 1 ｜ 1 ｜ ·3673 ｜ ...
>
> ｜ 1/3 ｜ 3 ｜ ·3696 ｜ ...
>
> ｜ 1/6 ｜ 6 ｜ ·3730 ｜ ...
>
> Carbonic Acid ｜ ∞ ｜ 0 ｜ ·3662 ｜ ...
>
> ｜ 1 ｜ 1 ｜ ·3721 ｜ ·37099
>
> ｜ 1/3 ｜ 3 ｜ ·3841 ｜ ...
>
> ｜ 1/3·316 ｜ 3·316 ｜ ·3859 ｜ ·38455
>
> ｜ 1/6 ｜ 6 ｜ ·4019 ｜ ...

これらの式は、0 から 6 アトモまでのすべての圧力について、真の値にきわめて近いに違いない。この範囲では、ジュールとトムソンの実験の熱的な効果は、栓の両側の圧力の差にごく近似的に単純に比例していたからである。0 から 6 アトモまでのいくつかの圧力について (43) から計算した結果の次の表は興味深い。これは、異なる場合についてこのように異なる膨張を示しており、それらは、ルニョーの比熱の測定と、ジュールとトムソンによる彼らの特定の熱的な効果の測定とから、熱力学の理論によって決めたものだからである。しかもその決定には、膨張を直接に測った値を、表の第 5 列の三つめに示した、1 アトモでの普通の空気のもの一つのほかは、まったく使っていない。第 5 列のほかの五つの値は、我々の理論的な結果と、ルニョーによる、ただそれだけしかない直接の測定とのあいだに、かなりの一致を示している。より広く比べられるよう、直接の測定がもっとあることが大いに望まれる。

気体の名 ｜ 0° C. での体積と、同じ温度で圧力が 1 アトモであるとしたときの体積との比。<i>v</i><sub>0</sub>/V<sub>0</sub> ｜ 0° C. での密度と、同じ温度で圧力が 1 アトモであるとしたときの密度との比。V<sub>0</sub>/<i>v</i><sub>0</sub> ｜ 0° から 100° C. までの、定圧での膨張。理論による ｜ 0° から 100° C. までの、定圧での膨張。ルニョーの直接の実験による

水素 ｜ ∞ ｜ 0 ｜ ·3662 ｜ ...

｜ 1 ｜ 1 ｜ ·3660 ｜ ·36613

｜ 1/3 ｜ 3 ｜ ·3657 ｜ ...

｜ 1/3·35 ｜ 3·35 ｜ ·3656 ｜ ·36616

｜ 1/6 ｜ 6 ｜ ·3651 ｜ ...

普通の空気 ｜ ∞ ｜ 0 ｜ ·3662 ｜ ...

｜ 1 ｜ 1 ｜ ·3672 ｜ ·36706

｜ 1/3 ｜ 3 ｜ ·3691 ｜ ...

｜ 1/3·38 ｜ 3·38 ｜ ·3694 ｜ ·36954

｜ 1/6 ｜ 6 ｜ ·3719 ｜ ...

酸素 ｜ ∞ ｜ 0 ｜ ·3662 ｜ ...

｜ 1 ｜ 1 ｜ ·3674 ｜ ...

｜ 1/3 ｜ 3 ｜ ·3697 ｜ ...

｜ 1/6 ｜ 6 ｜ ·3732 ｜ ...

窒素 ｜ ∞ ｜ 0 ｜ ·3662 ｜ ...

｜ 1 ｜ 1 ｜ ·3673 ｜ ...

｜ 1/3 ｜ 3 ｜ ·3696 ｜ ...

｜ 1/6 ｜ 6 ｜ ·3730 ｜ ...

炭酸 ｜ ∞ ｜ 0 ｜ ·3662 ｜ ...

｜ 1 ｜ 1 ｜ ·3721 ｜ ·37099

｜ 1/3 ｜ 3 ｜ ·3841 ｜ ...

｜ 1/3·316 ｜ 3·316 ｜ ·3859 ｜ ·38455

｜ 1/6 ｜ 6 ｜ ·4019 ｜ ...

訳注：表は誌面で、第 4 列と第 5 列の上に「Expansion, pressure constant, from 0° to 100° C.」という共通の見出しがかかり、その下に「According to theory.」と「According to direct experiments by Regnault.」が分かれている。ここでは共通の見出しを二つの列のそれぞれに付けた。気体ごとの数の行は、誌面では気体の名の右の大きな波括弧でまとめられている。本文の「column 5」は、気体の名を第 1 列と数えたときの最後の列にあたる。誌面の第 5 列で数のある所は六つ（水素の二つ・空気の二つ・炭酸の二つ）で、「...」は数の無い所。

### ¶115　p.574

> § 64. We are now quite prepared to make a practical working thermometer directly adapted to show temperature on the absolute thermodynamic scale through the whole range of temperature, from the lowest attainable by any means to the highest for which glass remains solid. It is to be remarked that our investigation of § 51, and all the deduced formulæ and relative calculations, are absolutely independent of the approximate fulfilment of Boyle’s law by the gases to which we have applied them, and are equally applicable without any approach to fulfilment of Boyle’s law; also that the only experimental data on which are founded our special numerical conclusions of §§ 59 to 63 are Regnault’s measurements of specific heats under constant pressures, and Joule and Thomson’s measurements of the thermal effect of forcing through a porous plug. From these experimental data alone we see by formula (38) of § 61 how to graduate a constant-pressure gas thermometer so that it shall show temperature on the absolute thermodynamic scale. Hence, notwithstanding the difficulty (§ 24 above) which Regnault found in the thermometric use of air or other gases on the system of constant pressure, and his practical preference for the constant-volume [p.575] air thermometer, it becomes of the highest importance to construct a practical constant-pressure gas thermometer. This we believe may be done by avoiding the objectionable expedient adopted by Pouillet and Regnault of allowing a portion (when high temperatures are to be measured the greater portion) of the whole gas to be pressed into a cool volumetric chamber out of the thermometric chamber proper by the expansion of the portion which remains in; and instead fulfilling the condition, stated, but pronounced practically impossible, by Regnault (*Expériences*, vol. i. pp. 168, 169), that the thermometric gas “shall, like the mercury of a mercury thermometer, be allowed to expand freely at constant pressure in a calibrated reservoir maintained throughout at one temperature.” We have accordingly designed a constant-pressure gas thermometer to fulfil this condition. It is represented in the accompanying drawing (fig. 10), and described in the following section.

§ 64. いまや我々は、どんな手段でも達しうる最も低い温度から、ガラスが固体のままでいる最も高い温度まで、温度の全範囲にわたって、熱力学的な絶対目盛りの上で温度を直接に示すように作られた、実用に働く温度計を作る用意がすっかり整った。注意すべきことに、§ 51 の我々の考察と、そこから導いた式と関係する計算のすべては、それを当てはめた気体がボイルの法則（Boyle’s law）をほぼ満たすかどうかにまったくよらず、ボイルの法則をまったく満たさない場合にも同じように当てはまる。また、§§ 59 から 63 までの我々の個々の数の結論の基になった実験のデータは、定圧のもとでの比熱についてのルニョーの測定と、多孔質の栓に押し通すことの熱的な効果についてのジュールとトムソンの測定だけである。これらの実験のデータだけから、§ 61 の式 (38) によって、定圧の気体温度計が熱力学的な絶対目盛りの上で温度を示すように目盛りを刻む方法がわかる。したがって、空気やほかの気体を定圧の方式で温度測定に用いることにルニョーが見いだした困難（上の § 24）と、彼が実用の上で定積の [p.575] 空気温度計を好んだことにもかかわらず、実用になる定圧の気体温度計を作ることが最も重要になる。これは、プイエ（Pouillet）とルニョーが採った好ましくない便法、すなわち、気体全体の一部（高い温度を測るときにはその大部分）を、本来の温度測定の室の中に残る部分の膨張によって、その室の外の冷たい体積測定の室へ押し出させるという便法を避けることによってできると我々は考える。そしてその代わりに、ルニョーが（『実験』第 1 巻 168、169 ページ）述べながら実際には不可能だと断じた条件、すなわち温度測定の気体が「水銀温度計の水銀のように、全体を一つの温度に保った目盛りの付いた容器の中で、一定の圧力のもとで自由に膨張させられる」という条件を満たすことによってである。我々はそれに従って、この条件を満たす定圧の気体温度計を設計した。それは添えた図（図 10）に示し、次の節で述べる。

訳注：「porous plug.」の後に小さな点のような印が見えるが、頁の下に対応する脚注は無く、汚れと見える。p.575 では段の後半の行が、右に置かれた図 10（定圧の気体温度計の図。「HYDROGEN」「MANOMETER」の字がある）の分だけ短く組まれている。図 10 は次の § 65 にかかる位置にある。「proper」は「本来の温度測定の室」と、室を限定する語として訳した。

### ¶116　p.575

> § 65. The vessel containing the thermometric fluid, which in this case is to be either hydrogen or nitrogen,[注32] consists in the main of a glass bulb and tube placed vertically with bulb up and mouth down ; but there is to be a secondary tube of much finer bore opening into the bulb or into the main tube near its top, as may be found most convenient in any particular case. The main tube which, to distinguish it from the secondary tube, will be called the volumetric tube, is to be of large bore, not less than 2 or 3 centimetres, and is to be ground internally to a truly cylindric form. To allow this to be done it must be made of thick, well-annealed glass like that of the French glass-barrelled air-pumps. The secondary tube, which will be called the manometric capillary, is to be of round bore, not very fine, say from half a millimetre to a millimetre diameter. Its lower end is to be connected with a mercury manometer to show if the pressure of the thermometric air is either greater or less than the definite pressure to which it is to be brought every time a thermometric measurement is made by the instrument. The change of volume required to do this for every change of temperature is made and measured by means of a micrometer screw[注33] lifting or lowering a long solid glass piston, fitting easily in the glass tube, and caulked air-tight by mercury between its lower end and an iron sole-plate by which the mouth of the volumetric tube is closed. To perform this mercury caulking, when the piston is raised and lowered, mercury is allowed to flow in and out through a hole in the iron sole-plate by an iron pipe, connected with two mercury cisterns at two different levels by branches each provided with a stopcock. When the piston is being raised the stopcock of the branch leading to the lower cistern is closed, and the other is opened enough to allow the mercury to flow up after the piston and press gently on its lower side, without entering more than infinitesimally into the space between it and the surrounding glass tube (the condition of the upper bounding surface of the mercury in this respect being easily seen by the observer looking at it through the glass tube). When the piston is being lowered the stopcock in the branch leading from the upper cistern is closed, and the one in the branch leading to the lower cistern is opened enough to let the mercury go down before the piston, instead of being forced to any sensible distance into the space between it and the surrounding tube, but not enough to allow it to part company with the lower surface of the piston. The manometer is simply a mercury barometer of the form commonly called a siphon barometer, with its lower end not open to the air but connected to the lower end of the manometric capillary. This connexion is made below the level of the mercury in the following manner. The lower end of the capillary widens into a small glass bell or stout tube of glass of about 2 centimetres bore and 2 centimetres depth, with its lip ground flat like the receiver of an air-pump. The lip or upper edge of the open cistern of the barometer (that is to say, the cistern which would be open to the atmosphere were it used as an ordinary barometer) is also ground flat, and the two lips are pressed together with a greased leather washer between them to obviate risk of breaking the glass, and to facilitate the making of the joint mercury tight. To keep this joint perennially good, and to make quite sure that no air shall ever leak in, in case of the interior pressure being at any time less than the external barometric pressure or being arranged to be so always, it is preserved and caulked by an external mercury-jacket not shown in the drawing. The mercury in the thus constituted lower reservoir of the manometer is above the level of the leather joint, and the space in the upper part of the reservoir over the surface of the mercury, up to a little distance into the capillary above, is occupied by a fixed oil or some other practically vapourless liquid. This oil or other liquid is introduced for the purpose of guarding against error in the reckoning of the whole bulk of the thermometric gas, on account of slight irregular changes in the capillary depression of the border of the mercury surface in the reservoir.

§ 65. 温度測定に使う流体（この場合は水素か窒素のどちらかとする）[注32]を入れる容器は、主に、ガラスの球と管とからなり、球を上に、口を下にして縦に置く。ただし、もう一本、ずっと細い内径の副管を設け、それを球か、主管の上端の近くかに開かせる。どちらにするかは、それぞれの場合に都合のよいほうを選べばよい。主管は、副管と区別するために容積の管（volumetric tube）と呼ぶことにするが、内径を大きく、2 センチメートルか 3 センチメートルを下らないものとし、内側を削って正しい円筒の形にする。そうできるように、フランスのガラス筒の空気ポンプのガラスのような、厚くてよく焼きなましたガラスで作らなければならない。副管は検圧の毛管（manometric capillary）と呼ぶことにするが、内径は丸く、あまり細くないもの、たとえば直径 0.5 ミリメートルから 1 ミリメートルとする。その下端は水銀圧力計につなぎ、温度測定の空気の圧力が、この器具で温度を測るたびにそこまで持ってくる決まった圧力より大きいか小さいかを示させる。温度が変わるたびにこれをするのに要る体積の変化は、マイクロメーターねじ[注33]で長い中実のガラスのピストンを上げ下げして作り、また測る。ピストンはガラス管の中で楽に動き、その下端と、容積の管の口をふさぐ鉄の底板とのあいだで、水銀によって空気が漏れないように目止めされている。この水銀の目止めをするために、ピストンを上げ下げするとき、水銀を、鉄の底板の穴を通して鉄の管で出し入れする。この管は枝分かれして、高さの違う二つの水銀槽につながり、枝にはそれぞれ活栓が付いている。ピストンを上げているときは、低いほうの槽に通じる枝の活栓を閉じ、もう一方を、水銀がピストンのあとを追って上がりその下面を軽く押す程度に開く。このとき水銀が、ピストンとそれを囲むガラス管とのあいだのすきまに、ごくわずかしか入り込まないようにする（この点での水銀の上の境の面のようすは、観測者がガラス管を通して見ればたやすくわかる）。ピストンを下げているときは、高いほうの槽から来る枝の活栓を閉じ、低いほうの槽に通じる枝の活栓を、水銀がピストンより先に下がる程度に開く。こうして水銀が、ピストンと囲む管とのすきまに目に見えるほど押し込まれないようにするが、ピストンの下面から離れてしまうほどには開かない。圧力計は、ふつうサイフォン気圧計と呼ばれる形の水銀気圧計にすぎないが、その下端は大気に開かず、検圧の毛管の下端につながっている。このつなぎは、水銀の水準より下で、次のようにして作る。毛管の下端は広がって、内径約 2 センチメートル・深さ 2 センチメートルほどの小さなガラスの鐘、すなわち太いガラスの管となり、その縁は空気ポンプの受け器のように平らに削ってある。気圧計の開いた槽（つまり、ふつうの気圧計として使うなら大気に開いているはずの槽）の縁、すなわち上の端も平らに削ってあり、二つの縁は、あいだに油を塗った革の座金をはさんで押し合わされる。これは、ガラスを割るおそれを避け、継ぎ目を水銀が漏れないようにしやすくするためである。この継ぎ目をいつまでもよく保ち、内側の圧力がいつか外の気圧より小さくなる場合、あるいはいつもそうなるように組まれている場合にも、空気がけっして漏れ入らないことを確かにするために、継ぎ目は、図には描いていない外側の水銀の覆いで守られ、目止めされている。こうしてできた圧力計の下の溜めの水銀は、革の継ぎ目の高さより上にあり、溜めの上の部分の水銀面の上の空間は、上の毛管に少し入った所まで、不揮発性の油か、そのほか実際上蒸気を出さない液体で満たされている。この油などの液体を入れるのは、溜めの水銀面の縁の毛管による沈み（capillary depression）が少し不規則に変わることで、温度測定の気体の全体の体積の勘定に誤りが入るのを防ぐためである。

訳注：誌面のこの所（左段の § 65 の右）に図がある（Fig. 10.—Constant-Pressure Hydrogen Thermometer.「定圧水素温度計」。球を上にした管・圧力計・二つの水銀槽と活栓・底板とピストンを描き、HYDROGEN・MANOMETER・MERCURY などの字と寸法の印がある）。「thermometric air」は、前で水素か窒素とした気体を「空気」と呼んでいるが、誌面のとおり。「fixed oil」は「不揮発性の油（脂肪油）」の意に取った。「caulk」は「目止めする」とした（「封じる」とも訳せる）。

### ¶117　p.575

> § 66. In the most accurate use of the instrument, the glass and mercury and oil of the manometer are all kept at one definite temperature according to some convenient and [p.576] perfectly trustworthy intrinsic thermoscope (§§ 15 and 16 above), by means of thermal appliances not represented in the drawing but easily imagined. This condition being fulfilled, the one desired pressure of the thermometric gas is attained with exceedingly minute accuracy by working the micrometer screw up or down until the oil is brought precisely to a mark upon the manometric capillary.

§ 66. この器具をいちばん精密に使うときは、圧力計のガラスと水銀と油を、すべて一つの決まった温度に保つ。その温度は、何か都合がよく、[p.576] まったく信頼できる内在的な感温器（intrinsic thermoscope。上の §§ 15 と 16）で定め、図には描いていないがたやすく思い描ける熱の装置で保つ。この条件が満たされれば、マイクロメーターねじを上げ下げして、油を検圧の毛管の上の印にきっちり合わせることで、温度測定の気体の、望む一つの圧力が、きわめて細かな精度で得られる。

### ¶118　p.576

> In fact, if the glass and mercury and oil are all kept rigorously at one constant temperature, the only access for error is through irregular variations in the capillary depressions in the borders of the mercury surfaces. With so large a diameter as the 2 centimetres chosen in the figured dimensions of the drawing, the error from this cause can hardly amount to 1/100 per cent. of the whole pressure, supposing this to be one atmo or thereabouts.

実際、ガラスと水銀と油をすべて厳密に一つの一定の温度（temperature）に保つなら、誤差の入り込む道は、水銀面の縁での毛管による下がり（capillary depression）の不規則な変わりだけである。図に寸法を記して選んだ 2 センチメートルほどの大きな直径であれば、この原因による誤差は、全体の圧力（pressure）を 1 アトモ（atmo）ほどとして、その 1/100 パーセントにもほとんど届かない。

訳注：「atmo」は誌面のとおり（気圧の単位の名として使われている）。

### ¶119　p.576

> For ordinary uses of our constant-pressure gas thermometer, where the most minute accuracy is not needed, the rule will still be to bring the oil to a fixed mark on the manometric capillary; and no precaution in respect to temperature will be necessary except to secure that it is approximately uniform throughout the mercury and containing glass, from lower to higher level of the mercury. The quantity of oil is so small that, whatever its temperature may be, the bringing of its free surface to a fixed mark on the capillary secures that the mercury surface below the oil in the lower reservoir is very nearly at one constant point relatively to the glass, much more nearly so than it could be made by direct observation of the mercury surface, at all events without optical magnifying power. Now if the mercury surface be at a constant point of the glass, it is easily proved that the difference of pressures between the two mercury surfaces will be constant, notwithstanding considerable variations of the common temperature of the mercury and glass, provided a certain easy condition is fulfilled, through which the effect of the expansion of the glass is compensated by the expansion of the mercury. This condition is that the whole volume of the mercury shall bear to the volume in the cylindric vertical tube from the upper surface to the level of the lower surface the ratio (λ − ⅓σ)/(λ − σ), where λ denotes the cubic expansion of the mercury, and σ the cubic expansion of the solid for the same elevation of temperature, it being supposed for simplicity of statement that the tube is truly cylindric from the upper surface to the level of the lower surface, and that the sectional area of the tube is the same at the two mercury surfaces. The cubic expansion of mercury is approximately seven times the cubic expansion of glass. Hence
>
> (λ − ⅓σ)/(λ − σ) = (7 − ⅓)/6 = 1·111.
>

この定圧の気体温度計（constant-pressure gas thermometer）を、ごく細かい精度の要らない普通の用途に使うときも、決まりは同じく、油を圧力計の毛管の定めた印まで持ってくることである。温度については、水銀とそれを入れたガラスの全体で、水銀の低い所から高い所まで、温度がほぼ一様であるよう確かめるほかに、用心は要らない。油の量はごく少ないので、その温度がどうであれ、油の自由表面を毛管の定めた印まで持ってくれば、下の溜めの油の下にある水銀面は、ガラスに対してほぼ一つの一定の点に来る。その近さは、水銀面をじかに見て合わせる場合、少なくとも光学的な拡大の力を使わない場合よりも、はるかに良い。さて、水銀面がガラスの一定の点にあるなら、水銀とガラスに共通の温度がかなり変わっても、二つの水銀面の間の圧力の差は一定であることが容易に示される。ただし、ある易しい条件が満たされていればであり、その条件によって、ガラスの膨張の効き目が水銀の膨張で打ち消される。その条件とは、水銀の全体積（volume）と、垂直な円筒の管の中で上の面から下の面の高さまでの体積との比が (λ − ⅓σ)/(λ − σ) になることである。ここで λ は水銀の体膨張（cubic expansion）、σ は同じ温度の上がりに対する固体の体膨張を表す。述べ方を簡単にするため、管は上の面から下の面の高さまで正しく円筒であり、管の断面積は二つの水銀面で同じであるとする。水銀の体膨張は、ガラスの体膨張のおよそ七倍である。それゆえ

(λ − ⅓σ)/(λ − σ) = (7 − ⅓)/6 = 1·111

訳注：「cubic expansion」は「体膨張」と訳した（「体積膨張」とも訳せる）。

### ¶120　p.576

> Hence the whole volume of the mercury is to be about 1·111 times the volume from its upper surface to the level of the lower surface; that is to say, the volume from the lower surface in the bend to the same level in the vertical branch is to be ⅑ of the volume in the vertical tube above this surface. A special experiment on each tube is easily made to find the quantity of mercury that must be put in to cause the pressure to be absolutely constant when the surface in the lower reservoir is kept at a fixed point relatively to the glass, and when the temperature is varied through such moderate differences of temperature as are to be found in the use of the instrument at different times and seasons.

それゆえ、水銀の全体積は、その上の面から下の面の高さまでの体積のおよそ 1·111 倍とすればよい。言いかえると、曲がりの所にある下の面から、垂直な枝の同じ高さまでの体積を、この面より上の垂直な管の中の体積の ⅑ とすればよい。下の溜めの面をガラスに対して定めた点に保ち、器械をいろいろな時と季節に使うときに出会うほどの穏やかな温度の差の範囲で温度を変えたとき、圧力がまったく一定になるには水銀をどれだけ入れればよいかは、管ごとに特別な実験をすれば容易に見つけられる。

### ¶121　p.576

> A sheet-iron can containing water or oil or fusible metal, with external thermal appliances of gas or charcoal furnace, or low-pressure or high-pressure steam heater, and with proper internal stirrer or stirrers, is fitted round the bulb and manometric tube to produce uniformly throughout the mass of the thermometric gas the temperature to be measured. This part of the apparatus, which will be called for brevity the heater, must not extend so far down the manometric tube that when raised to its highest temperature it can warm the caulking mercury to as high a temperature as 40° C., because at somewhat higher temperatures than this the pressure of vapour of mercury begins to be perceptible (see Table V. below), and would vitiate the thermometric use of the pure hydrogen or nitrogen of our thermometer. To secure sufficient coolness of the mercury it will probably be advisable to have an open glass jacket of cold water (not shown in the drawing) round the volumetric tube, 2 or 3 centimetres below the bottom of the heater, and reaching to about half a centimetre above the highest position of the bottom of the piston.

水か油か易融合金を入れた薄鉄板の缶を、球と圧力計の管のまわりに取り付ける。缶には、ガスや炭の炉、または低圧や高圧の水蒸気（steam）による加熱器といった外からの熱の仕掛けと、中をかき混ぜる適当な攪拌器を一つか二つ付け、測りたい温度を温度計の気体の全体に一様に生じさせる。器械のこの部分を、短く加熱器（heater）と呼ぶことにする。加熱器は、圧力計の管を下へ伸びすぎて、最も高い温度に上げたときに、封じの水銀を 40° C. ほどの高い温度まで温められるようであってはならない。これより少し高い温度では水銀の蒸気（vapour）の圧力が感じられるほどになり始め（下の表 V. を見よ）、この温度計の純粋な水素や窒素の温度測定（thermometry）への使い方を損なうからである。水銀を十分に冷たく保つには、加熱器の底から 2 か 3 センチメートル下で、ピストンの底の最も高い位置より半センチメートルほど上まで届く、冷たい水を入れた上の開いたガラスの覆い（図には描いていない）を、容積の管のまわりに置くのがおそらく良いであろう。

訳注：「caulking mercury」は「封じの水銀」と訳した（隙間をふさぐための水銀の意）。「volumetric tube」は「容積の管」と訳した（「体積を測る管」とも訳せる）。

### ¶122　p.576

> ［欄外：Conclusion of thermometry］§ 67. It seems probable that the constant-pressure hydrogen or nitrogen gas thermometer which we have now described may give even more accurate thermometry than Regnault’s constant-volume air thermometers (§ 24 above), and it seems certain that it will be much more easily used in practice.

［欄外：温度測定の結び］§ 67. いま述べた定圧の水素または窒素の気体温度計は、ルニョー（Regnault）の定積の空気温度計（上の § 24）よりも、さらに精確な温度測定を与えるかもしれないと思われる。そして実地では、はるかに使いやすいことは確かであると思われる。

### ¶123　p.576

> We have only to remark here further that, if Boyle’s law were rigorously fulfilled, thermometry by the two methods would be identical, provided the scale in each case be graduated or calculated so as to make the numerical reckoning of the temperature agree at two points,—for example, 0° C. and 100° C. The very close agreement which Regnault found among his different gas thermometers and his air thermometers with air of different densities (§ 25 above), and the close approach to rigorous fulfilment of Boyle’s law which he and other experimenters have ascertained to be presented by air and other gases used in his thermometers, through the ranges of density, pressure, and temperature at which they were used in these thermometers, renders it certain that in reality the difference between Regnault’s normal air thermometry and thermometry by our hydrogen gas constant-pressure thermometer must be exceedingly small. It is therefore satisfactory to know that for all practical purposes absolute temperature is to be obtained with very great accuracy from Regnault’s thermometric system by simply adding 273 to his numbers for temperature on the centigrade scale. It is probable that at the temperatures of 250° or 300° C. (or 523 or 573 absolute) the greatest deviation of temperature thus reckoned from correct absolute temperature is not more than half a degree.

ここではさらに次のことだけを述べておけばよい。もしボイル（Boyle）の法則が厳密に成り立つなら、二つのやり方による温度測定は、それぞれの目盛りを、二つの点、たとえば 0° C. と 100° C. で温度の数の読みが合うように刻むか計算しさえすれば、同じものになる。ルニョーが自分のいろいろな気体温度計どうしの間と、密度（density）の違う空気を使った空気温度計どうしの間で見いだしたごく近い一致（上の § 25）と、彼の温度計に使った空気などの気体が、それらの温度計で使われた密度・圧力・温度の範囲で、ボイルの法則の厳密な成り立ちにごく近いことを、彼やほかの実験者が確かめたこととから、実際には、ルニョーの標準の空気による温度測定と、この水素の気体による定圧の温度計による温度測定との差は、きわめて小さいに違いないと確かに言える。それゆえ、実用のすべての目的には、ルニョーの温度測定の体系の摂氏の目盛り（centigrade scale）の温度の数に 273 を足すだけで、絶対温度（absolute temperature）がきわめて高い精度で得られると知るのは、心強いことである。250° または 300° C.（絶対で 523 または 573）の温度で、こうして数えた温度の正しい絶対温度からのずれは、最も大きくても半度を越えないであろう。

### ¶124　p.576

> § 68. The thermometric scale being now thoroughly established in theory and practice (§§ 33–69 and §§ 18–30), we are prepared to define, without any ambiguity, the expressions thermal capacity and specific heat with reference to matter at any temperature and in any physical condition.

§ 68. 温度の目盛り（thermometric scale）が、いまや理論でも実地でも十分に定まったので（§§ 33–69 と §§ 18–30）、どんな温度の、どんな物理的な状態にある物質についても、熱容量（thermal capacity）と比熱（specific heat）という言い方を、少しのあいまいさもなく定める用意ができた。

訳注：「§§ 33–69」は誌面のとおり（この段が § 68 であるため、指す範囲は「§§ 33–67」か「§§ 33–66」かとも思われる）。

### ¶125　p.576

> ［欄外：“Their capacities” and “specific heats.”］*Definition* 1.—The thermal capacity of a body (whether it be a portion of matter homogeneous throughout or of homogeneous substance in two different conditions as liquid and steam, or solid and vapour of solid, or a piece of apparatus consisting of different parts as glass and metals, and containing as the case may be liquids or gases,—subject only to the condition that the whole matter considered is at one temperature) is the quantity of heat required to raise its temperature by one degree on the absolute thermodynamic scale.

［欄外：「その容量」と「比熱」］*定義* 1.——物体の熱容量とは、その温度を熱力学的な絶対目盛り（absolute thermodynamic scale）で一度上げるのに要る熱量（quantity of heat）である。ここで物体とは、全体にわたって一様な物質のひとまとまりでも、液体と蒸気、あるいは固体とその固体の蒸気のように二つの違う状態にある一様な物質でも、ガラスと金属のような違う部分からなり、場合によって液体や気体を入れた器械の一つでもよい。条件はただ一つ、考える物質の全体が一つの温度にあることである。

訳注：欄外の見出しは誌面のとおり「“Their capacities”」（本文の語からは “Thermal capacities” の誤植とも見える）。

### ¶126　p.576

> *Definition* 2.—The specific heat of a substance is the thermal capacity of a stated quantity of it. This stated quantity is generally understood to be the unit of mass, unless some other definite quantity is explicitly designated, as for instance the quantity of the substance which occupies unit of volume at some definite pressure and temperature, for instance, one atmo and temperature 273 absolute. It is of no consequence what unit of mass is chosen provided it be the same as that which is used in defining the thermal unit; but, unless the contrary be explicitly stated, we always understand one gramme as the unit of mass and the thermal unit as the quantity of heat [p.577] required to raise one gramme of water from 273 to 274 (compare § 6 above).

*定義* 2.——物質の比熱とは、その物質の定めた量の熱容量である。この定めた量は、ほかに決まった量、たとえば決まった圧力と温度（たとえば 1 アトモと絶対 273 の温度）で単位の体積を占める物質の量がはっきり指定されていない限り、ふつうは質量の単位と解される。どの質量の単位を選ぶかは、熱の単位（thermal unit）を定めるのに使うものと同じでありさえすれば、問題にならない。ただし反対のことがはっきり述べられていない限り、質量の単位はつねに 1 グラムとし、熱の単位は [p.577] 1 グラムの水を 273 から 274 まで上げるのに要る熱量とする（上の § 6 を比べよ）。

### ¶127　p.577

> § 69. There is scarcely any subject upon which more skilled labour in scientific laboratories, chemical and physical, has been spent than the measurement of specific heats, whether of solids, liquids, or gases. An ample and well-arranged table of results is to be found in Clarke’s *Constants of Nature*, a compilation of numerical results of scientific experiments made in all parts of the world by various observers and experimenters, a most valuable aid to scientific knowledge given to the world as No. 255 of the *Smithsonian Miscellaneous Collections*. It is most interesting as showing how very differently different substances behave in respect to constancy or variation of specific heat with temperature. Thus it shows that, according to the results of all the experimenters, the specific heats of all the substances experimented on, whether simple or compound, are very nearly constant at all events for ranges between − 10° and 200° or 300° C., except the three elementary substances, boron, carbon, silicon. The specific heats of these three have been found by F. Weber to vary greatly with temperature. Thus for diamond he finds the specific heat to be ·1 at 0° C. and ·27 at 206° C., or nearly threefold of the amount at 0°; at − 50° C. the specific heat is ·063; and at + 985° it is ·459 or about seven and a half times the specific heat at − 50° (a curious practical commentary, we may remark in passing, on the doctrine of the calorists on specific heat referred to in § 8 above). The specific heats of carbon in its other forms of graphite and charcoal through wide ranges of temperature according to the same observer, F. Weber, are particularly interesting and significant. The approximate equality of the product of specific heat into the atomic weight for the simple metals is interesting and important; no less so is the utter want of constancy and uniformity in the corresponding product for other substances, whether simple or compound. If we were to define a metal as a substance for which through the range of temperature from 0° to 250° C. the product of the specific heat into the atomic weight is not less than 5·86 and not greater than 6·93, we should include every substance commonly called a metal, and no substance not commonly called a metal, except phosphorus, and solid sulphur lately fused.

§ 69. 化学と物理学の研究室で、比熱（specific heat）の測定ほど多くの熟練した労力が注がれてきた主題は、ほとんど無い。固体についても、液体についても、気体についても、そうである。結果を豊富に、よく整えて並べた表が、クラーク（Clarke）『自然の定数』（*Constants of Nature*）にある。これは、世界の各地で、さまざまな観測者と実験者が行った科学実験の数値の結果をまとめたもので、『スミソニアン雑録集』（*Smithsonian Miscellaneous Collections*）の第 255 号として世に出された、科学の知識にとってきわめて貴重な助けである。この表は、比熱が温度とともに一定にとどまるか変わるかという点で、物質ごとにふるまいがいかに大きく違うかを示しており、たいへん興味深い。たとえばこの表から、すべての実験者の結果によれば、実験されたすべての物質の比熱は、単体であれ化合物であれ、少なくとも − 10° から 200° または 300° C. までの範囲ではほぼ一定であることがわかる。ただし、三つの元素、すなわちホウ素・炭素・ケイ素は例外である。この三つの比熱は、F. ヴェーバー（F. Weber）によって、温度とともに大きく変わることが見いだされた。たとえばダイヤモンドについて、彼は比熱を 0° C. で ·1、206° C. で ·27、つまり 0° での量のほぼ三倍と求めている。− 50° C. では比熱は ·063 であり、+ 985° では ·459、すなわち − 50° での比熱のおよそ七倍半である（ついでに言えば、これは上の § 8 で触れた、比熱についての熱素論者（calorists）の説に対する、奇妙な実地の注釈である）。同じ観測者 F. ヴェーバーによる、炭素のほかの形である黒鉛と木炭の、広い温度の範囲にわたる比熱は、とりわけ興味深く、意味が深い。単体の金属について、比熱と原子量の積がほぼ等しいことは、興味深く重要である。それに劣らず重要なのは、ほかの物質では、単体であれ化合物であれ、それに当たる積に一定さも一様さもまったく無いことである。もし金属を、0° から 250° C. までの温度の範囲で比熱と原子量の積が 5·86 より小さくなく 6·93 より大きくない物質、と定義するなら、ふつう金属と呼ばれる物質はすべて含まれ、ふつう金属と呼ばれない物質は、リンと、融かしたばかりの固体の硫黄を除いて、一つも含まれない。

訳注：小数点は誌面のとおり中黒（·1・5·86 など）で置いた。「product of specific heat into the atomic weight」の into は掛け算を言う古い言い方で、「比熱と原子量の積」と訳した。「calorists」は「熱素論者」と訳した。

### ¶128　p.577

> Some important results of Regnault’s regarding the specific heats of gases under constant pressure have been already quoted in §§ 56, 58, and 62 above. Further information from experiments aided by thermodynamic theory, regarding specific heats of gases and vapours under constant pressure and of gases in constant volume, will be found under the heading THERMODYNAMICS. To this also, and to the articles MATTER (PROPERTIES OF), LIQUID, and STEAM, the reader is referred for information respecting latent heats of liquefaction of solids and of evaporation of solids and liquids, also respecting the thermal capacity of a portion of homogeneous substance in two different states, such as the water-liquid and water-steam of an ordinary cryophorus or philosopher’s hammer, or of the sulphurous acid liquid and steam of a sulphurous acid steam thermometer (§ 43 above).

圧力が一定のもとでの気体の比熱についての、ルニョー（Regnault）の重要な結果のいくつかは、すでに上の §§ 56・58・62 で引いた。熱力学の理論に助けられた実験から得られる、圧力一定のもとでの気体と蒸気の比熱、および体積一定のもとでの気体の比熱についての、さらに詳しいことは、「熱力学」（THERMODYNAMICS）の項に見られる。固体の融解（liquefaction）の潜熱と、固体と液体の蒸発の潜熱についても、また、均質な物質のひとまとまりが二つの異なる状態にあるときの熱容量についても、読者はこの項と、「物質（の性質）」（MATTER (PROPERTIES OF)）・「液体」（LIQUID）・「水蒸気」（STEAM）の項を参照されたい。二つの異なる状態にあるときとは、たとえば、ふつうのクリオフォラス（cryophorus）や哲学者のハンマー（philosopher’s hammer）の中の液体の水と水蒸気、あるいは亜硫酸の蒸気温度計（上の § 43）の中の液体の亜硫酸とその蒸気のような場合である。

訳注：項の名は誌面で小さな大文字で組まれている。「steam」はここでは水に限らず「sulphurous acid … steam」にも使われており、亜硫酸の方は「蒸気」と訳した（「sulphurous acid steam thermometer」も「亜硫酸の蒸気温度計」とした）。「philosopher’s hammer」は「哲学者のハンマー」と直訳した（「水槌」とも訳せる）。

### ¶129　p.577

> TRANSFERENCE OF HEAT.

熱の移動

### ¶130　p.577

> ［欄外：…ans-|…ence|heat|con-|…ction.］ § 70. When two contiguous portions of matter are at different temperatures, heat is transferred from the warmer to the colder. This process is called conduction of heat.

［欄外：伝導による熱の移動］ § 70. 接し合う物質の二つの部分が異なる温度にあるとき、熱は温かい方から冷たい方へ移される。この過程を熱の伝導（conduction of heat）という。

訳注：欄外の見出しは誌面の左の端で字の頭が切れており、見える字だけを置いた（縦棒は行の切れ目）。「Transference of heat by conduction.」の形と見て訳した。

### ¶131　p.577

> ［欄外：…ra-|…tion.］［欄外：Light and radiant heat identical.］ When two bodies at different temperatures are separated by a transparent medium, such as air, or water, or glass, or ice, heat passes from the warmer to the colder irrespectively of the temperature of the intervening medium, except in so far as its transparency may in some slight degree be affected by the temperature. Thus the colder of the two bodies becomes actually heated above the temperature of the intervening medium if the warmer be kept above this temperature, and if heat is not otherwise drawn off from the colder body in greater quantity than the heat entering it from the warmer. This process of transference from one body to another body at a distance through an intervening medium is called radiation of heat. The condition of the intervening matter in virtue of which heat is thus transferred is called light; and radiant heat is light if we could but see it with the eye, and not merely discern with the mind, as we do, that it is perfectly continuous in quality with the species of radiant heat which we see with the material eye through its affecting the retina with the sense of light. Thus a white hot poker in a room perfectly darkened from all other lights is seen as a brilliant white light gradually becoming reddish and less bright, until it absolutely fades from vision in a dull red glow. Long after it has ceased to be visible to the eye, the fact that heat is being transferred from it to colder bodies all round it, or above it or below it, is proved by our sense of heat in a hand or face held near it on any side or above it or below it. By considering the whole phenomenon of the white hot mass, without much of experimental investigation, we judge that there is perfect continuity through the whole process, in the first part of which the radiant heat is visible and in the second part invisible to the human eye: and thorough experimental investigation confirms this conclusion. Thus radiant heat is brought under the undulatory theory of light, which in its turn becomes annexed to heat as a magnificent outlying province of the kinetic theory of heat.

［欄外：放射］［欄外：光と放射熱は同じものである］ 温度の異なる二つの物体が、空気・水・ガラス・氷のような透明な媒質で隔てられているとき、熱は、間にある媒質の温度にかかわりなく、温かい方から冷たい方へ移っていく。ただし、媒質の透明さが温度によっていくらか左右されうる限りでは、その分だけ違ってくる。したがって、温かい方の物体が間の媒質の温度より高く保たれ、冷たい方の物体から、温かい方から入ってくる熱より多くの熱がほかの道で奪われないならば、冷たい方の物体は、間の媒質の温度より実際に高く熱せられる。一つの物体から離れたところにあるもう一つの物体へ、間にある媒質を通して熱が移るこの過程を、熱の放射（radiation of heat）という。熱がこのように移されるもとになっている、間にある物質の状態を光（light）という。そして放射熱（radiant heat）は、もし私たちがそれを目で見ることさえできれば、光である。私たちは実際には、それが、網膜に光の感覚を起こすことで肉眼に見える種類の放射熱と、質において完全に連続していることを、心で見分けているにすぎない。たとえば、ほかの光をすっかり断って暗くした部屋の中で、白熱した火かき棒は、まばゆい白い光として見え、それがしだいに赤みを帯びて暗くなり、ついには鈍い赤い輝きとなって、すっかり見えなくなる。目に見えなくなってからも長いあいだ、それからまわりの、また上や下の、より冷たい物体へ熱が移されていることは、どの側からでも、上からでも下からでも、それに近づけた手や顔に私たちが熱を感じることで証される。白熱した塊の現象の全体を考えれば、さほどの実験の調べをしなくても、過程の全体にわたって完全な連続があると私たちは判断する。その過程の前の部分では放射熱は人の目に見え、後の部分では見えない。そして、徹底した実験の調べがこの結論を確かめる。こうして放射熱は光の波動説（undulatory theory of light）のもとに置かれ、その波動説がこんどは、熱の運動論（kinetic theory of heat）の壮大な辺境の領域として、熱に併せられる。

訳注：一つめの欄外の見出しは誌面の左の端で字の頭が切れており、見える字だけを置いた。「Radiation.」の形と見て訳した。二つめの欄外の見出しは右の欄外にある。「kinetic theory of heat」は訳語の表の「運動論」にそろえ「熱の運動論」とした（「熱の運動学的理論」とも訳せる）。「material eye」は「肉眼」と訳した。

### ¶132　p.577

> § 71. In this article we confine ourselves to a practical evaluation of rate of gain or loss of heat across the surface of an isolated solid placed in a medium such as air, and enclosed in a solid surface all at one temperature, as is approximately the case with the air and the floor, walls, and ceiling of an ordinary room. A rough approximation to the law of this action, founded on supposing the rate of motion to be in simple proportion to the excess of the temperature of the isolated solid above the temperature of the surrounding medium and enclosure was used by Fourier in those of his solutions in which surface emissivity or, as he called it, “Conductibilité extérieure,” is concerned. Without adopting any hypothesis, we define thermal emissivity as the quantity of heat per unit of time, per unit of surface, per degree of excess of temperature, which the isolated body loses in virtue of the combined effect of radiation and convection by currents of air. This definition does not involve the hypothesis of simple proportionality; and the surface emissivity is simply to be determined by experiment for any given temperature of the enclosure, and any given temperature of the isolated body. Dulong and Petit made elaborate experiments on this subject, but did not give any results in absolute measure.

§ 71. この項では、空気のような媒質の中に置かれ、全体が一つの温度にある固体の面に囲まれた、孤立した固体について、その表面を通して熱を得る速さ、または失う速さを、実用のために見積もることだけに限る。これは、ふつうの部屋の空気と床・壁・天井について、ほぼ成り立っている場合である。このはたらきの法則の粗い近似として、動きの速さが、孤立した固体の温度がまわりの媒質と囲いの温度を超える分に単純に比例すると仮定したものが、フーリエ（Fourier）によって、表面の放射率（surface emissivity）、彼の呼び方では「外部伝導率」（“Conductibilité extérieure”）が関わる解に用いられた。私たちは何の仮説も採らずに、熱の放射率（thermal emissivity）を、孤立した物体が放射と空気の流れによる対流（convection）とを合わせたはたらきによって失う熱量の、時間の単位あたり・面の単位あたり・温度の超過の一度あたりの量、と定義する。この定義は、単純な比例という仮説を含まない。表面の放射率は、囲いのどの温度についても、孤立した物体のどの温度についても、ただ実験で定められるべきものである。デュロン（Dulong）とプティ（Petit）はこの主題について念入りな実験を行ったが、絶対単位（absolute measure）での結果は何も示さなかった。

訳注：「the rate of motion」は誌面のとおり（文の流れからは熱の移る速さを言う）。「emissivity」は熱を放つ割合の意味で「放射率」と訳したが、ここでは放射と対流を合わせた熱の失い方を言っており、「放熱率」とも訳せる。

### ¶133　p.577–578

> So far as we know the first thoroughly trustworthy experiments giving emissivities in absolute measure were made in the laboratory of the natural philosophy class in the university of Glasgow by Mr D. Macfarlane, in a series of experiments on the cooling of a copper ball. The results are given in Table VII. The ball experimented on was 4 centimetres in diameter, and was suspended in the interior of a double-walled tin-plate vessel. The space between the double walls of this vessel was filled with water at the temperature of the air, and the interior surface was coated with lampblack. Two thermo-electric junctions, one at the centre of the ball the other in contact with the exterior surface of the enclosure, in circuit with a sensitive mirror galvanometer, served to measure the difference of temperatures between the centre of the ball and the exterior surface of the enclosure. By this arrangement the exterior junction was kept very uniformly at a tempera- [p.578] ture of 14° C., while the other had the varying temperature of the centre of the ball. Two sets of experiments were made. In one the ball had a bright surface, in the other it was coated with soot from the flame of a lamp, and in both the air was kept moist by a saucer of water placed in the interior of the tinplate enclosure. The results are given in terms of the number of units of heat lost per second, per square centimetre of surface of the copper, per degree of difference between the temperatures of the two junctions.

私たちの知る限り、放射率を絶対単位で与える、十分に信頼できる最初の実験は、グラスゴー大学の自然哲学の教室の実験室で、D. マクファーレン（D. Macfarlane）氏が、銅の球の冷え方についての一連の実験として行ったものである。結果は表 VII に示す。実験に用いた球は直径 4 センチメートルで、二重の壁をもつブリキの容器の内部に吊るされた。この容器の二重の壁の間は空気の温度の水で満たされ、内側の面には油煙（lampblack）が塗られた。二つの熱電対の接点の一つは球の中心に、もう一つは囲いの外側の面に接して置かれ、感度の高い鏡検流計とともに回路をなし、球の中心と囲いの外側の面との温度の差を測るのに用いられた。この仕組みによって、外側の接点はきわめて一様に 14° C. の [p.578] 温度に保たれ、もう一つの接点は球の中心の変わっていく温度をもった。実験は二組行われた。一つでは球の表面は磨かれて光っており、もう一つではランプの炎の煤で覆われていた。どちらでも、ブリキの囲いの内部に水を入れた皿を置いて、空気を湿ったままに保った。結果は、銅の表面の一平方センチメートルあたり、二つの接点の温度の差の一度あたり、一秒あたりに失われる熱の単位の数で与えられる。

訳注：「tin-plate」と「tinplate」の二つの綴りが同じ段にあり、どちらも誌面のとおり。

### ¶134　p.578

> § 72. Returning to the conduction of heat, we have first to say that the theory of it was discovered by Fourier and given to the world through the French Academy in his *Théorie Analytique de la Chaleur*,[注34] with solutions of problems naturally arising from it, of which it is difficult to say whether their uniquely original quality, or their transcendently intense mathematical interest, or their perennially important instructiveness for physical science, is most to be praised. Here we can but give the very slightest sketch of the elementary law of conduction in an isotropic substance, the mathematical expression for it in terms of orthogonal plane or curved coordinates, and a few of the elementary solutions in Fourier’s theory.

§ 72. 熱の伝導（conduction）に戻ると、まず言っておかなければならないのは、その理論はフーリエ（Fourier）が発見し、フランスのアカデミー（French Academy）を通じて、その著『熱の解析的理論』（*Théorie Analytique de la Chaleur*）[注34]によって世に出したということである。そこには、その理論から自然に生じる問題の解が添えられていた。それらの解について、比類のない独創性、際立って深い数学的な面白さ、物理科学にとっていつまでも変わらない教えの大きさのうち、どれを最も称えるべきかは言いにくい。ここでは、等方的な物質における伝導の基本の法則と、互いに直交する平面または曲面による座標でのその数学的な表し方、そしてフーリエの理論の基本の解のいくつかを、ごく簡単に描くことしかできない。

### ¶135　p.578

> § 73. Consider a slab of homogeneous solid bounded by two parallel planes. Let the substance be kept at two different temperatures over these parallel planes by suitable sources of heat and cold. For example, let one side be kept cold by a stream of cold water, or by a large quantity of ice and water in contact with it, and the other kept warm by a large quantity of warm water or by steam blown against it. Whatever particular plans of heater and refrigerator be adopted, care must be taken that the temperature be kept uniform over the whole, or over a sufficiently large area of each side of the slab, to render the isothermal surfaces sensibly parallel planes through the whole of the slab intercepted between the two calorimetric areas, and that the temperature at each side is prevented from varying with time. It will be found that heat must continually be applied at one side and removed from the other, to keep the circumstances in the constant condition thus defined. When this constant condition of surface temperature is maintained long enough, the temperature at every point of the slab settles towards a constant limiting value; and when this limiting value has been sensibly reached by every point of the slab, the temperature throughout remains sensibly constant so long as the surface temperatures are kept constant. In this condition of affairs the temperature varies continuously from one side of the slab to the other; and it is constant throughout each interior plane parallel to the sides; in other words, the isothermal surfaces are parallel planes. Let V and V′ be the temperatures in two of these isothermals and <i>a</i> the distance between them. The quotient (V − V′)/<i>a</i> is the average rate of variation of temperature per unit of length between these two isothermals. Let Q be the quantity of heat taken in per unit of time at a certain area A on one side, and emitted at the corresponding area of the other side of the slab, measured by proper calorimetrical appliances to these areas, which we shall call the calorimetric areas of the apparatus. It will generally be found that the value of the quotient (V − V′)/<i>a</i> is not the same for consecutive isothermal surfaces. For metals it is ascertained by experiment that it increases continuously from the cold side to the hot side of the slab. In other words, as we shall see presently, the thermal conductivity of the substance is not generally the same at different temperatures, and for metals it is smaller the higher the temperature.

§ 73. 二つの平行な平面で区切られた、一様な固体の板を考える。その物質を、適当な熱源と冷源によって、二つの平行な面の上でそれぞれ異なる温度に保つとする。たとえば、一方の側は冷たい水の流れによって、あるいはそれに接する多量の氷と水によって冷たく保ち、もう一方の側は多量の温かい水によって、あるいは吹きつける水蒸気（steam）によって温かく保つ。加熱器と冷却器にどのような仕組みを採るにしても、板の両側の全体で、あるいは各側の十分に広い面積で、温度が一様に保たれるよう注意しなければならない。それは、二つの熱量を測る面（calorimetric areas）にはさまれた板の部分の全体にわたって、等温面（isothermal surface）を実際上平行な平面にするためである。また、各側の温度が時間とともに変わらないようにしなければならない。こうして定めた一定の状態を保つには、一方の側で熱を絶えず加え、もう一方の側から取り去らなければならないことがわかる。表面の温度のこの一定の状態を十分長く保つと、板の各点の温度は一定の極限の値に落ち着いていく。そして板のすべての点がこの極限の値に実際上達すると、表面の温度が一定に保たれている限り、全体の温度は実際上一定のままである。この状態では、温度は板の一方の側からもう一方の側へ連続的に変わり、両側に平行な内部の各平面の上では一定である。言いかえれば、等温面は平行な平面である。これらの等温面のうちの二つの温度を V と V′、その間の距離を <i>a</i> とする。商 (V − V′)/<i>a</i> は、この二つの等温面の間での、単位の長さあたりの温度の変わり方の平均の割合である。一方の側のある面積 A で単位の時間あたりに取り込まれ、板のもう一方の側の対応する面積で出される熱量（quantity of heat）を Q とする。これは、それらの面積にあてがった適当な熱量測定の器具で測るもので、その面積を装置の熱量を測る面と呼ぶことにする。一般に、商 (V − V′)/<i>a</i> の値は、隣り合う等温面ごとに同じではないことがわかる。金属では、それが板の冷たい側から熱い側へ連続的に増すことが実験で確かめられている。言いかえれば、すぐあとで見るように、物質の熱伝導率（thermal conductivity）は一般に温度によって同じではなく、金属では温度が高いほど小さい。

訳注：誌面では最初の商は分数の形 V − V′ を <i>a</i> の上に置いて組まれている。V・V′・Q・A は誌面では立体、<i>a</i> は斜体。

### ¶136　p.578

> § 74. Circumstances being as described in § 73, the thermal conductivity of the substance between the isothermals <i>v</i> and <i>v</i>′ is the value of
>
> Q<i>a</i>/(A(<i>v</i> − <i>v</i>′)) . . . . . . . . . (1).
>
> It must be remembered that the temperatures <i>v</i>, <i>v</i>′ used in this definition are temperatures of the substance itself. Some experimenters have given largely erroneous results through assuming that the temperatures of the two sides of the slab were equal to those of the calorimetric fluids, such as warm water or steam on one side, and iced water or cold water, with its temperature measured by a thermometer, on the other side. To obtain correct results, the actual temperatures at two points in the conducting body itself must be ascertained by aid of suitable thermometers, or thermometers and differential thermoscopes, applied in such a way as not sensibly to disturb the isothermal surfaces. This, so far as we know, has not been done by any experimenter hitherto in attempting to measure thermal conductivity directly by the method indicated in the definition; and therefore if any results obtained by this method hitherto are trustworthy, it is only in a few cases,—cases in which, unless the substance experimented upon has been of such small conducting power, and the stirring of the calorimetric fluids on its two sides so energetic, that we can feel sure that the observed or assumed temperatures of these fluids, or of the portions of them of which the temperatures have been measured by thermometers, have not differed sensibly from the temperatures of the slab at its surfaces in contact with them.

§ 74. 状況が § 73 で述べたとおりであるとき、等温面 <i>v</i> と <i>v</i>′ の間の物質の熱伝導率は、次の値である。

Q<i>a</i>/(A(<i>v</i> − <i>v</i>′)) . . . . . . . . . (1)

この定義で使う温度 <i>v</i>、<i>v</i>′ は、物質そのものの温度であることを覚えておかなければならない。実験者の中には、板の両側の温度が熱量を測る流体の温度、たとえば一方の側の温かい水や水蒸気、もう一方の側の氷水や冷たい水（その温度は温度計で測る）の温度に等しいと仮定して、大きく誤った結果を出した者がある。正しい結果を得るには、伝導している物体そのものの中の二つの点での実際の温度を、適当な温度計、あるいは温度計と示差感温器（differential thermoscope）を使い、等温面をほとんど乱さないようなやり方で当てて、確かめなければならない。われわれの知る限り、定義に示した方法で熱伝導率を直接に測ろうとした実験者のうち、これを行った者はこれまでにいない。したがって、これまでこの方法で得られた結果に信頼できるものがあるとしても、それはわずかな場合に限られる。すなわち、実験した物質の伝導力がきわめて小さく、両側の熱量を測る流体のかき混ぜがきわめて強かったために、それらの流体の、あるいは温度計で温度を測った流体の部分の、観測された温度または仮定された温度が、それに接する板の表面の温度と目に見えるほどは違っていなかったと確信できる場合である。

訳注：誌面では式 (1) は分数の形で、Q<i>a</i> を A(<i>v</i> − <i>v</i>′) の上に置いて組まれている。§ 73 では大文字の V・V′、ここでは斜体の小文字 <i>v</i>・<i>v</i>′ で、誌面のとおり。「cases in which, unless … that we can feel sure …」の unless は文の筋に合わず、誌面のとおり置いた（意味の上では unless を除いて読む形で訳した）。conducting power は「伝導力」とした。

### ¶137　p.578

> § 75. What utter confusion has permeated scientific literature, from experiments on thermal conductivity vitiated through non-fulfilment of this condition, is illustrated by results quoted in Everett’s *Units and Physical Constants* (London, 1879), among which we find ·19 for the conductivity of copper according to Péclet, and 1·1 according to Ångström (which we now know to be correct). When we look to Péclet’s and Ångström’s own papers the confusion becomes aggravated. Péclet, in his *Mémoire sur la détermination des coefficients de conductibilité des métaux par la chaleur*,[注35] quotes old experiments of Clément, and others more recent of Thomas and Laurent, regarding which he gives certain details. Taking his information no doubt from Péclet’s paper, Ångström gives a statement[注36] for the conductivity of copper, according to experimenters who had preceded him, which, with the decimal point shifted two places to the left to reduce to C. G. S., is as follows :—
>
> Clément, .................................................. ｜ ·00231
> Thomas and Laurent, .............................. ｜ ·0122
> Péclet, ..................................................... ｜ ·178
>
> But Ångström did not notice that Péclet had stated the thickness of the plate experimented on by Clément to be between 2 and 3 millimetres. Péclet himself in his next sentence seems to have forgotten this when he compares the figure ·23 which he had calculated from Clément’s results, without taking account of the thickness of the plate, with 1·22 which he calculates from Thomas and Laurent’s experiments on copper, without stating any thickness for the tube of copper on which (instead of a flat plate) they had experimented. Thus we have no data for finding what their results really were in either Péclet’s or Ångström’s paper; but Péclet seems to show enough regarding it to let us now feel perfectly sure that it is only a question of [p.579] whether it is tens or hundreds of times too small. Omitting it then from the preceding statement, completing the correction by multiplying the ·0023 by 2½ (assuming the thickness of the plate to be 2½ millimetres, as Péclet says it was between 2 and 3) to give Clément’s result, and appending Ångström’s result, which we now know to be correct, we have the following statement for thermal conductivity of copper in C. G. S. units :—
>
> ·0057, according to Clément.
> ·178, ,, ,, Péclet.[注37]
> 1·1, ,, ,, Angström.

§ 75. この条件が満たされないために損なわれた熱伝導率の実験から、科学の文献にどれほどひどい混乱が行きわたっているかは、エヴェレット（Everett）『単位と物理定数』（*Units and Physical Constants*・ロンドン、1879 年）に引かれた結果によく表れている。そこには、銅の伝導率として、ペクレ（Péclet）によれば ·19、オングストローム（Ångström）によれば 1·1（これが正しいことは今ではわかっている）とある。ペクレとオングストロームの元の論文に当たると、混乱はさらにひどくなる。ペクレは「金属の熱伝導の係数の決定についての論文」（*Mémoire sur la détermination des coefficients de conductibilité des métaux par la chaleur*）[注35]で、クレマン（Clément）の古い実験と、それより新しいトマ（Thomas）とローラン（Laurent）の実験を引き、それらについていくつかの詳しいことを述べている。オングストロームは、疑いなくペクレの論文から情報を取って、自分より前の実験者たちによる銅の伝導率を記している[注36]。それを、C. G. S. に直すために小数点を二桁左へずらすと、次のとおりである。

Clément, .................................................. ｜ ·00231
Thomas and Laurent, .............................. ｜ ·0122
Péclet, ..................................................... ｜ ·178

ところがオングストロームは、ペクレが、クレマンの実験した板の厚さを 2 ミリメートルから 3 ミリメートルの間と述べていたことに気づかなかった。ペクレ自身も、次の文ではこのことを忘れていたらしい。そこで彼は、板の厚さを考えに入れずにクレマンの結果から計算した ·23 という数を、トマとローランの銅についての実験から計算した 1·22 と比べている。しかもトマとローランが（平らな板の代わりに）実験に使った銅の管の厚さは、何も述べていない。したがって、ペクレの論文にもオングストロームの論文にも、彼らの結果が実際どうだったかを求めるための資料はない。しかしペクレは、それについて、[p.579] 結果が数十倍小さすぎるのか数百倍小さすぎるのかの問題にすぎないと今では確信できるだけのことは示しているように見える。そこで、それ（トマとローランの結果）を先の記述から除き、·0023 に 2½ を掛けて（ペクレが 2 から 3 の間と言うので、板の厚さを 2½ ミリメートルと仮定して）クレマンの結果を出すという直しを済ませ、今では正しいとわかっているオングストロームの結果を添えると、C. G. S. の単位での銅の熱伝導率について、次の記述が得られる。

·0057、クレマンによる。
·178、　同、　ペクレ[注37]。
1·1、　同、　オングストローム。

訳注：誌面では三行の表の数の前に点線が引かれ、数は右に揃えられている。最後の表の「,, ,,」は「according to」をくり返す記号で、誌面のとおり置いた。最後の行の Angström は誌面で A に環が無く、ほかの所の Ångström と違うが、誌面のとおり。「it is only a question of whether it is tens or hundreds of times too small」の it は、文の流れから、トマとローランの結果を指すと読んだ。

### ¶138　p.579

> § 76. The comparison of these results is highly instructive. Clément’s result is two hundred times too small, and Péclet’s five times too small. Clément experimented by exposing one side of a plate of copper of a square metre surface and about two and a half millimetres thick to steam at 100° C., and the other side to water at 28° C. It was assumed that the difference of temperatures between the two sides was 72°. The difference really was about ·36 of a degree, as we know from the quantity of heat actually conducted through it in Clément’s experiment, indicated by the amount of steam which he found to be condensed into water. In fact, the amount of steam condensed did not differ sensibly from what it would have been if the copper plate had been infinitely thin, or its substance of infinite thermal conductivity. It is important in engineering, and in many of the arts and manufactures involving thermal processes, and particularly in that one of them of greater everyday value to the human race than all the others put together, cookery, to know that for copper or iron boilers, or steampipes, or pots or frying-pans, the transmission of heat from radiant burning coal or charcoal, or red or white hot fireclay or other solids, and from hot air in contact with them, on one side, to hot water or steam or oil or melted fat on the other side, or hot liquid or steam on one side and cool air on the other side, is for practical purposes sensibly the same as if the thermal conductivity of the metal were infinite, or its resistance to the transmission of heat nothing. The explanation is obvious to us now with the definite and sure knowledge regarding thermal conductivities of different substances and of matter in different conditions, solid, liquid, and gaseous, gained within the last twenty years. Ångström, Forbes, F. Neumann, and Tait have given, each one of them with thoroughly sufficient experimental evidence to leave no room to doubt the substantial accuracy of his results, absolute values for the thermal conductivities of copper and iron. Clausius and Maxwell have given us thermal conductivities of air and other gases, from their splendid development of the kinetic theory, which are undoubtedly trustworthy as somewhat close approximations to the true values, and which it is quite possible are more accurate than we can hope to see obtained from direct measurements of the conduction of heat through gases. J. T. Bottomley has given a trustworthy and somewhat closely accurate direct measurement of the thermal conductivity of water. From the results of these experimenters’ work, reduced to uniform C. G. S. reckoning in our table of thermal conductivities (Table VIII.), we see that the thermal conductivity of iron is 80 times, and that of copper 500 times that of water. The thermal conductivity of iron is 3500 times, and that of copper is 20,000 times that of air. Hence, although the water or air at the very interface of its contact with the metal is essentially at the same temperature as the metal, there must be great differences of temperature in very thin layers of the fluid close to the interface when there is large flux of heat through the metal, and the temperature of the fluid as measured by any practicable thermometer, or inferred from knowledge of the average temperature of the whole fluid, or from the temperatures of entering and leaving currents of fluid, may differ by scores of degrees from the actual temperature of the solid at the interface. It is remarkable that Péclet, while perceiving that Clément’s result was largely erroneous on this account, and improving the mode of experimenting by introducing a rotating mechanical stirrer to change very rapidly the fluid in contact with the solid, only multiplied Clément’s conductivity by 30 instead of by 200, which would have been necessary to annul the error. Notwithstanding his failure to obtain accurate results for metals, we have ventured to include his results for wood, and solids of lower conductivity than wood, in our table, because we perceive that he was alive to the necessity for very energetic stirring of the liquid, and the mechanical means which he adopted for it, though utterly insufficient for the case of even the least conductive of the metals, were probably not so for wood and solids of lower conductivity than wood; and because it is not probable that the complication of heat generated by the stirring (which Ångström suggests as an objection to Péclet’s method) was in any case sufficient to produce a sensible influence upon the experimental results.

§ 76. これらの結果を比べると、たいへん教えられるところが多い。クレマンの結果は二百倍小さすぎ、ペクレの結果は五倍小さすぎる。クレマンは、面積 1 平方メートル、厚さ約 2.5 ミリメートルの銅板の一方の側を 100° C. の水蒸気に、もう一方の側を 28° C. の水に当てて実験した。両側の温度の差は 72° と仮定された。実際の差は約 ·36 度であった。それは、クレマンの実験で凝縮して水になった水蒸気の量が示す、板を実際に伝わった熱量からわかる。実のところ、凝縮した水蒸気の量は、銅板が無限に薄かった場合、あるいはその物質の熱伝導率が無限であった場合の量と、目に見えるほどは違わなかった。工学において、また熱の過程を含む多くの技術と製造において、とりわけそれらのうちで、ほかのすべてを合わせたよりも人類にとって日々の価値の大きいもの、すなわち料理において、次のことを知っておくのは大切である。銅や鉄のボイラー、水蒸気の管、鍋やフライパンでは、一方の側の、放射する燃える石炭や木炭、赤熱や白熱した耐火粘土そのほかの固体、およびそれらに接する熱い空気から、もう一方の側の熱い水、水蒸気、油、溶けた脂へ、あるいは一方の側の熱い液体や水蒸気から、もう一方の側の冷たい空気へ、熱が伝わる具合は、実用の上では、金属の熱伝導率が無限である場合、つまり熱の伝わりに対する抵抗が無い場合と実際上同じである。そのわけは、この二十年の間に得られた、さまざまな物質の、また固体・液体・気体というさまざまな状態にある物質の熱伝導率についての、はっきりした確かな知識によって、今ではわれわれに明らかである。オングストローム、フォーブズ（Forbes）、F. ノイマン（F. Neumann）、テイト（Tait）は、それぞれ、自分の結果がおおむね正確であることを疑う余地を残さない十分な実験の証拠とともに、銅と鉄の熱伝導率の絶対値を与えた。クラウジウス（Clausius）とマクスウェル（Maxwell）は、気体の運動論（kinetic theory）のみごとな展開から、空気そのほかの気体の熱伝導率を与えた。それらは真の値にかなり近い近似として疑いなく信頼でき、気体を通る熱の伝導の直接の測定から得られると望める値より正確であることも十分ありうる。J. T. ボトムリー（J. T. Bottomley）は、水の熱伝導率の、信頼できるかなり正確な直接の測定を与えた。これらの実験者の仕事の結果を、われわれの熱伝導率の表（表 VIII）で一様な C. G. S. の数え方に直したものから、鉄の熱伝導率は水の 80 倍、銅のそれは 500 倍であることがわかる。鉄の熱伝導率は空気の 3500 倍、銅のそれは 20,000 倍である。したがって、金属に接するまさにその境の面では、水や空気は本質的に金属と同じ温度であるが、金属を通る熱の流れ（flux）が大きいときには、境の面に近いごく薄い流体の層の中に大きな温度の差がなければならない。そして、実際に使える温度計で測った流体の温度、あるいは流体の全体の平均の温度や、入ってくる流れと出ていく流れの温度から推し量った流体の温度は、境の面での固体の実際の温度と何十度も違うことがある。注目すべきことに、ペクレは、クレマンの結果がこのために大きく誤っていることに気づき、固体に接する流体をごく速く入れ替えるために回転する機械のかき混ぜ器を入れて、実験のやり方を改めたのに、クレマンの伝導率に掛けたのは 30 にすぎず、誤りを消すのに必要だったはずの 200 ではなかった。金属について正確な結果を得られなかったにもかかわらず、われわれはあえて、木と木より伝導率の低い固体についての彼の結果を表に入れた。それは、彼が液体をごく強くかき混ぜる必要に気づいていたことがわかり、そのために彼が採った機械の手段は、金属のうちで最も伝導しにくいものの場合にさえまったく足りなかったが、木と木より伝導率の低い固体にはおそらく足りていたからである。また、かき混ぜによって生じる熱の混入（オングストロームはこれをペクレの方法への反論として挙げている）が、どの場合にも実験の結果に目に見える影響を及ぼすほどであったとは考えにくいからである。

訳注：complication of heat generated by the stirring は「かき混ぜによって生じる熱の混入」とした。「熱が加わることによる面倒」とも訳せる。

### ¶139　p.579

> § 77. The first correct determinations of thermal conductivities were given by Forbes in his paper on the temperature of the earth, in the *Transactions of the Royal Society of Edinburgh* for 1846, as calculated from his observations of underground temperature at three localities in the neighbourhood of Edinburgh—the trap rock of Calton Hill, the sand of the Experimental Garden, and the sandstone of Craigleith Quarry—by an imperfect approximate method indicated by Poisson. A more complete analytical treatment of the observational results, analysed harmonically and interpreted by application of Fourier’s formula (equation (19) of Math. App.) to each term separately by W. Thomson, gave results (quoted in Table VIII. below) for the conductivities, which differed but little from Forbes’s approximate determinations.

§ 77. 熱伝導率の最初の正しい決定は、フォーブズが『エディンバラ王立協会紀要』（*Transactions of the Royal Society of Edinburgh*）1846 年の、地球の温度についての論文で与えた。それは、エディンバラ近くの三つの場所、すなわちカールトン・ヒル（Calton Hill）のトラップ岩、実験園（Experimental Garden）の砂、クレイグリース石切場（Craigleith Quarry）の砂岩での地中の温度の観測から、ポアソン（Poisson）の示した不完全な近似の方法で計算したものである。観測の結果を調和解析（harmonic analysis）し、各項に別々にフーリエの式（数学の付録の式 (19)）を当てて解釈するという、より完全な解析の扱いを W. トムソン（W. Thomson）が行い、伝導率についての結果（下の表 VIII に引く）を得たが、それはフォーブズの近似の決定とほとんど違わなかった。

訳注：誌面の *Royal Society* の間には点のような汚れが見えるが、語の区切りとして読んだ。Math. App. は項の終わりの数学の付録（Mathematical Appendix）を指す略で、「数学の付録」とした。

### ¶140　p.579

> ［欄外：Estimating and comparing the annual periodic variations of temperature at the depths of the thermometers］§ 78. It has always seemed to us that the best mode of experimenting on the conductivity of metals must, without doubt, be by an artificial imitation in a metallic bar, of the natural periodic variations of underground temperature, produced by periodically varied thermal appliances at one end of the bar. The effect of loss or gain of heat through the sides (or lateral surface) of the bar (ideally annullable by a coating of ideal varnish impermeable to heat) may be practically annulled by making the period of the variation small enough.

［欄外：温度計の深さでの温度の年の周期的な変わり方を見積もり、比べる］§ 78. 金属の伝導率を実験する最もよいやり方は、疑いなく、地中の温度の自然の周期的な変わり方を、金属の棒の中に人工的にまねることでなければならない、とわれわれには常に思われてきた。それは、棒の一端に置いた熱の器具を周期的に変えることで起こす。棒の側面（つまり横の面）を通じて熱が失われたり得られたりする影響は（理想としては、熱を通さない理想のワニスを塗れば消せる）、変わり方の周期を十分に短くすれば実際上消せる。

訳注：欄外の見出しは誌面ではこの段の脇に、§ 78 の書き出しから小さい字の段の頭にかけて置かれている。中身は § 77 の地中の温度の扱いに当たるようにも読めるが、誌面の位置のとおりここに置いた。

### ¶141　p.579

> Let <i>k</i> be the thermal conductivity of the substance and <i>c</i> its thermal capacity per unit bulk. Let <i>e</i> be the emissivity (§ 71) of its surface. Let the bar be circular-cylindric, and <i>r</i> the radius of its cross section. At time <i>t</i>, let <i>v</i> be the mean temperature in a cross section at distance <i>x</i> from the end, and <i>v</i>′ the surface temperature at the circular boundary of this section,—all temperatures being reckoned as differences from the temperature of the surrounding medium, called zero temporarily for brevity. The heat lost from the circumference of the bar between the cross sections <i>x</i> − ½<i>dx</i> and <i>x</i> + ½<i>dx</i> in time <i>dt</i> is <i>ev</i>′.2π<i>rdxdt</i>, and the heat conducted lengthwise, across the cross section <i>x</i>, in the same time, is π<i>r</i><sup>2</sup><i>dv</i>/<i>dx</i>. Hence we readily find (see Math. App. below) as the equation of conduction of heat along the bar, very approximately if <i>v</i>′ differs very little from <i>v</i> (that is to say, if the temperature is very nearly uniform throughout each cross section),
>
> <i>c</i><i>dv</i>/<i>dt</i> = <i>d</i>/<i>dx</i>(<i>k</i><i>dv</i>/<i>dx</i>) − (2<i>e</i>/<i>r</i>)<i>v</i>′ . . . . . . (1).
>
> To estimate <i>v</i>′, let <i>v</i>″ be the temperature at the centre of the cross section <i>x</i>, and let (−<i>dv</i>/<i>dr</i>)′ denote the rate of decrease of temperature from within outwards in the substance of the bar close to its surface. We have clearly
>
> <i>v</i>″ − <i>v</i>′ < <i>r</i>(−<i>dv</i>/<i>dr</i>)′ ;
>
> [p.580] and, because the emission is supplied by conduction from within,
>
> <i>ev</i>′ = <i>k</i>(−<i>dv</i>/<i>dr</i>)′ .
>
> Hence
>
> <i>v</i>″ − <i>v</i>′ < (<i>er</i>/<i>k</i>)<i>v</i>′.
>
> The value of <i>e</i> for a blackened globe hung within a hollow, with blackened bounding surface, is about 1/4000 according to Macfarlane’s experiments (Table VII. below), and considerably less for surfaces with any degree of polish. We may therefore take 1/4000 as a maximum value for <i>e</i>. The values of <i>k</i> for copper and iron at ordinary temperatures are, in C. G. S., approximately ·95 and ·18. Hence, if <i>r</i> = 5 cms. (or the diameter of the bar 10 cms., which is more than it is likely to be in any laboratory experiments), we find
>
> <i>v</i>″ − <i>v</i>′ < <i>v</i>′/880 for copper,
>
> and
>
> < <i>v</i>′/160 for iron.
>
> Hence the error will be practically nothing if we take <i>v</i>′ = <i>v</i>. Thus, and if we suppose <i>k</i> to be independent of temperature, (1) becomes
>
> <i>dv</i>/<i>dt</i> = (<i>k</i>/<i>c</i>)(<i>d</i><sup>2</sup><i>v</i>/<i>dx</i><sup>2</sup>) − (2<i>e</i>/<i>rc</i>)<i>v</i> . . . . . . . (2),
>
> or
>
> <i>dv</i>/<i>dt</i> = κ<i>d</i><sup>2</sup><i>v</i>/<i>dx</i><sup>2</sup> − <i>hv</i>,
>
> which is Fourier’s equation for the conduction of heat along a bar or the circumference of a thin ring. Its solution to express simple harmonic variations of temperature produced in an infinitely long bar by properly varied thermal appliances at one end is
>
> <i>v</i> = Rε<sup>−<i>gx</i></sup>cos(<i>nt</i> − <i>fx</i> + <i>e</i>) . . . . . (4),
>
> <i>n</i>, R, <i>e</i> being arbitrary constants,—the “speed,” the semi-range, and the epoch for <i>x</i> = 0; and <i>f</i>, <i>g</i> constants given by the formulæ
>
> <i>f</i> = √(1/2κ){(<i>n</i><sup>2</sup> + <i>h</i><sup>2</sup>)<sup>½</sup> − <i>h</i>}<sup>½</sup>
> <i>g</i> = √(1/2κ){(<i>n</i><sup>2</sup> + <i>h</i><sup>2</sup>)<sup>½</sup> + <i>h</i>}<sup>½</sup> . . . . (5).
>
> For iron and copper the values of <i>c</i> are respectively ·95 and ·845. Hence, with the previously used values of <i>k</i> for these metals, and with 1/4000 for <i>c</i>, we find κ = 1·1 for copper and κ = ·2 for iron; and for either, <i>h</i> = 1/1700<i>r</i> nearly enough.

物質の熱伝導率を <i>k</i>、単位の体積あたりの熱容量（thermal capacity）を <i>c</i> とする。その表面の放射率（emissivity・§ 71）を <i>e</i> とする。棒は円柱の形とし、その断面の半径を <i>r</i> とする。時刻 <i>t</i> に、端から距離 <i>x</i> の断面での平均の温度を <i>v</i>、その断面の円い縁での表面の温度を <i>v</i>′ とする。温度はすべて、まわりの媒質の温度からの差として数え、その媒質の温度を簡単のためにかりに零と呼ぶ。断面 <i>x</i> − ½<i>dx</i> と <i>x</i> + ½<i>dx</i> の間の棒の周りから時間 <i>dt</i> の間に失われる熱は <i>ev</i>′.2π<i>rdxdt</i> であり、同じ時間に断面 <i>x</i> を横切って長さの向きに伝わる熱は π<i>r</i><sup>2</sup><i>dv</i>/<i>dx</i> である。したがって、<i>v</i>′ が <i>v</i> とごくわずかしか違わないならば（つまり、各断面の全体で温度がほぼ一様ならば）、棒に沿った熱の伝導の式として、ごくよい近似で次の式がすぐに得られる（下の数学の付録を見よ）。

<i>c</i><i>dv</i>/<i>dt</i> = <i>d</i>/<i>dx</i>(<i>k</i><i>dv</i>/<i>dx</i>) − (2<i>e</i>/<i>r</i>)<i>v</i>′ . . . . . . (1)

<i>v</i>′ を見積もるために、断面 <i>x</i> の中心での温度を <i>v</i>″ とし、棒の表面の近くの物質の中で、内から外へ向かって温度が下がる割合を (−<i>dv</i>/<i>dr</i>)′ で表す。明らかに次が成り立つ。

<i>v</i>″ − <i>v</i>′ < <i>r</i>(−<i>dv</i>/<i>dr</i>)′

[p.580] また、表面から出ていく分は内からの伝導で補われるので、

<i>ev</i>′ = <i>k</i>(−<i>dv</i>/<i>dr</i>)′

したがって、

<i>v</i>″ − <i>v</i>′ < (<i>er</i>/<i>k</i>)<i>v</i>′

まわりを黒くした面で囲んだ空所の中につるした黒くした球の <i>e</i> の値は、マクファーレン（Macfarlane）の実験（下の表 VII）によれば約 1/4000 であり、少しでも磨いた面ではかなり小さい。したがって、<i>e</i> の最大の値として 1/4000 を取ってよい。常温での銅と鉄の <i>k</i> の値は、C. G. S. でおよそ ·95 と ·18 である。したがって、<i>r</i> = 5 cm（つまり棒の直径が 10 cm で、これはどの実験室の実験で使いそうな太さよりも大きい）ならば、次が得られる。

<i>v</i>″ − <i>v</i>′ < <i>v</i>′/880　銅について

また

< <i>v</i>′/160　鉄について

したがって、<i>v</i>′ = <i>v</i> と取っても誤差は実際上無い。こうして、さらに <i>k</i> が温度によらないと仮定すれば、(1) は次のようになる。

<i>dv</i>/<i>dt</i> = (<i>k</i>/<i>c</i>)(<i>d</i><sup>2</sup><i>v</i>/<i>dx</i><sup>2</sup>) − (2<i>e</i>/<i>rc</i>)<i>v</i> . . . . . . . (2)

あるいは

<i>dv</i>/<i>dt</i> = κ<i>d</i><sup>2</sup><i>v</i>/<i>dx</i><sup>2</sup> − <i>hv</i>

これは、棒に沿った、あるいは細い輪の周りに沿った熱の伝導についてのフーリエの式である。一端の熱の器具を適当に変えることで無限に長い棒の中に起こした、温度の単振動（simple harmonic variation）を表すその解は、次のとおりである。

<i>v</i> = Rε<sup>−<i>gx</i></sup>cos(<i>nt</i> − <i>fx</i> + <i>e</i>) . . . . . (4)

ここで <i>n</i>、R、<i>e</i> は任意の定数で、それぞれ「速さ」（speed）、振れ幅の半分（semi-range）、<i>x</i> = 0 での元期（epoch）である。また <i>f</i>、<i>g</i> は次の式で与えられる定数である。

<i>f</i> = √(1/2κ){(<i>n</i><sup>2</sup> + <i>h</i><sup>2</sup>)<sup>½</sup> − <i>h</i>}<sup>½</sup>
<i>g</i> = √(1/2κ){(<i>n</i><sup>2</sup> + <i>h</i><sup>2</sup>)<sup>½</sup> + <i>h</i>}<sup>½</sup> . . . . (5)

鉄と銅の <i>c</i> の値は、それぞれ ·95 と ·845 である。したがって、これらの金属について先に使った <i>k</i> の値と、<i>c</i> として 1/4000 を使うと、銅について κ = 1·1、鉄について κ = ·2 が得られ、どちらについても <i>h</i> = 1/1700<i>r</i> で十分によい。

訳注：小さい字で組まれた段で、§ 78 の本文の続きの数学の部分。段の途中の [p.580] は、p.579 の右段の終わりから p.580 の左段に移る所に置いた。長さの向きに伝わる熱は誌面では π<i>r</i><sup>2</sup><i>dv</i>/<i>dx</i> で、<i>k</i> も <i>dt</i> も無く、誌面のとおり。計算では、断面 <i>x</i> と <i>x</i> + <i>dx</i> の間の熱の出入りから式 (1) を出すには <i>k</i>π<i>r</i><sup>2</sup>(<i>dv</i>/<i>dx</i>)<i>dt</i>（向きを入れれば −<i>k</i>π<i>r</i><sup>2</sup>(<i>dv</i>/<i>dx</i>)<i>dt</i>）になる。<i>v</i>″ − <i>v</i>′ < <i>v</i>′/880・<i>v</i>′/160 は誌面のとおり。<i>er</i>/<i>k</i> に <i>e</i> = 1/4000・<i>r</i> = 5 と、ここに挙げた <i>k</i> = ·95・·18 を当てると 1/760・1/144 になり、880・160 は <i>k</i> の代わりに 1·1・·2（あとの κ の値）を当てた数と合う。式の番号は (1)・(2) のあと、番号の無い式を挟んで (4) に飛び、(3) は誌面に無い。「with 1/4000 for <i>c</i>」は誌面のとおり。前の文で <i>e</i> の最大の値を 1/4000 としており、<i>h</i> = 2<i>e</i>/<i>rc</i> に <i>e</i> = 1/4000 を当てると銅（<i>c</i> = ·845）で 1/(1690<i>r</i>)、鉄（<i>c</i> = ·95）で 1/(1900<i>r</i>) になって「1/1700<i>r</i>」と合うので、<i>e</i> の誤植と見える。κ = <i>k</i>/<i>c</i> は銅で ·95/·845 ≒ 1·12、鉄で ·18/·95 ≒ ·19 で、誌面の 1·1・·2 と合う。(5) は (4) を (2) に入れた <i>g</i><sup>2</sup> − <i>f</i><sup>2</sup> = <i>h</i>/κ、2<i>fg</i> = <i>n</i>/κ から出る形と合う。(4) の <i>e</i> は放射率の <i>e</i> と同じ字で元期を表し、誌面のとおり。指数の底は誌面で ε と組まれている。式 (5) の二つの式は、誌面では右の大きな括弧でまとめて一つの番号 (5) を付けている。cms. は誌面のとおりで、訳では cm とした。

### ¶142　p.580

> Suppose, for example, <i>r</i> = 2 cm., this makes <i>h</i> = 1/3400; and suppose the period to be 32 m. (the greatest of those chosen by Ångström), this makes <i>n</i> = 2π/(60 × 32), or roughly <i>n</i> = 1/310 and <i>h</i>/<i>n</i> = 1/17. Now when <i>h</i>/<i>n</i> is small, we have approximately
>
> <i>f</i> = √(<i>n</i>/2κ) · (1 − ½<i>h</i>/<i>n</i>),
> <i>g</i> = √(<i>n</i>/2κ) · (1 + ½<i>h</i>/<i>n</i>);
>
> and therefore with the assumed numbers
>
> <i>f</i> = √(<i>n</i>/2κ)(1 − 1/34), and <i>g</i> = √(<i>n</i>/2κ) · (1 + 1/34),
>
> by which we see that the propagation of the variation of temperature is but little affected by the lateral surface emissivity. Little as this effect is, it is very perfectly eliminated by the relation
>
> <i>fg</i> = 2<i>n</i>/κ . . . . . . . . . (6),
>
> which we find from (5).

たとえば <i>r</i> = 2 cm とすると、<i>h</i> = 1/3400 となる。また周期を 32 分（オングストロームが選んだ周期のうちで最も長いもの）とすると、<i>n</i> = 2π/(60 × 32)、つまりおよそ <i>n</i> = 1/310、<i>h</i>/<i>n</i> = 1/17 となる。さて、<i>h</i>/<i>n</i> が小さいときには、近似として次が成り立つ。

<i>f</i> = √(<i>n</i>/2κ) · (1 − ½<i>h</i>/<i>n</i>)
<i>g</i> = √(<i>n</i>/2κ) · (1 + ½<i>h</i>/<i>n</i>)

したがって、仮定した数を使うと、

<i>f</i> = √(<i>n</i>/2κ)(1 − 1/34)、また <i>g</i> = √(<i>n</i>/2κ) · (1 + 1/34)

これから、温度の変わり方の伝わりは、横の面の放射率によってわずかしか影響されないことがわかる。この影響はわずかであるが、(5) から得られる次の関係によって、ごく完全に除かれる。

<i>fg</i> = 2<i>n</i>/κ . . . . . . . . . (6)

訳注：小さい字の段。32 m. は分（minutes）の意で、<i>n</i> の式の 60 × 32 による。<i>h</i> = 1/3400 は 1/1700<i>r</i> に <i>r</i> = 2 を当てた値で合い、<i>n</i> = 2π/1920 ≒ 1/306 も「およそ 1/310」と合う。<i>h</i>/<i>n</i> = 1/17 は誌面のとおり。計算では 310/3400 ≒ 1/11 になる。1/34 は誌面の 1/17 の半分で、計算からは約 1/22 になる。近似の式は (<i>n</i><sup>2</sup> + <i>h</i><sup>2</sup>)<sup>½</sup> ≒ <i>n</i> から出る形と合う。(6) の右辺は誌面では 2 の右に <i>n</i> と κ を上下に組んだ形で、2<i>n</i>/κ と起こした。誌面のとおり。計算では (5) の二つを掛けると <i>n</i>/2κ になる。

### ¶143　p.580

> It is convenient to remark that <i>g</i> is the rate of diminution of the Napierian logarithm of the range, and <i>f</i> the rate of retardation of the epoch (reckoned in radians) per centimetre of the bar. Were there no lateral emissivity these would be equal, and the diffusivity might be calculated from each separately. This was done by William Thomson in his analysis of the Edinburgh underground temperature observations. But in the propagation of periodic variation of temperature along a bar (as of electric potential along the conductor of a submarine cable) lateral emissivity (or imperfect insulation) augments the rate of diminution of the logarithm of the amplitude, and diminishes the rate of retardation of the phase, leaving the product of the two rates unaffected, and allowing the diffusivity to be calculated from it by (6). This was carried out for copper and iron by Ångström in Sweden, and the results communicated to the Royal Swedish Academy in January 1861. German and English editions of his paper have been published in Poggendorff’s *Annalen* for 1863, and the *Phil. Mag.* for 1863 (first half year). The details of the apparatus and of the actual experiments, in which Ångström had the assistance of Thalen, are sufficiently described in this paper,[注38] and in a subsequent paper (Pogg. *Annalen* for 1863, p. 428), to allow us to feel perfect confidence in the very approximate accuracy of the results. Hence we have included them in our Table.

ここで、<i>g</i> は振れ幅のネイピアの対数（自然対数）が棒の 1 センチメートルあたりに減る割合であり、<i>f</i> は元期（ラジアンで数える）が棒の 1 センチメートルあたりに遅れる割合であることに触れておくと便利である。横の放射が無ければ、この二つは等しく、拡散率（diffusivity）はそれぞれから別々に計算できる。ウィリアム・トムソン（William Thomson）は、エディンバラの地中の温度の観測の解析でこれを行った。しかし、棒に沿った温度の周期的な変わり方の伝わりでは（海底ケーブルの導線に沿った電位の伝わりと同じように）、横の放射（あるいは不完全な絶縁）は、振幅の対数が減る割合を増し、位相が遅れる割合を減らすが、二つの割合の積は変えずに残す。そのため、(6) によってその積から拡散率を計算できる。これを銅と鉄について行ったのがスウェーデンのオングストロームで、その結果は 1861 年 1 月にスウェーデン王立科学アカデミーに伝えられた。その論文のドイツ語版と英語版は、ポッゲンドルフ（Poggendorff）の『年報』（*Annalen*）1863 年と、『フィロソフィカル・マガジン』（*Phil. Mag.*）1863 年（前半）に出ている。装置と実際の実験の詳しいことは（実験ではオングストロームはタレーン（Thalen）の助けを得た）、この論文[注38]と、のちの論文（ポッゲンドルフの『年報』1863 年、428 ページ）に十分に書かれており、結果がきわめてよい近似で正確であることを全く信頼できる。そこで、われわれはそれらを表に入れた。

訳注：大きい字に戻る段で、§ 78 の続き。range は「振れ幅」、epoch は「元期」、retardation は「遅れ」とした。Thalen は誌面のとおり（ä の点が無い）。

### ¶144　p.580

> § 79. The question, Does thermal conductivity vary with temperature? was experimentally investigated by Forbes about thirty years ago; and in a first provisional statement of results communicated to the British Association at Belfast in 1852 it was stated that the thermal conductivity of iron is less at high temperatures than at low. Forbes’s investigation was conducted by an elaborate method of experimenting, in which the static temperature of a long bar of metal is observed after the example of the earlier experiments of Despretz, with a most important additional experiment and measurement by means of which the static result is reduced to give conductivity in absolute measure, and not merely as in Despretz’s experiments to give comparisons between the conductivities of different metals. In 1861 and 1865 Forbes published results calculated from his experiments, including the first determination of thermal conductivity of a metal (iron) in absolute measure, and a confirmation of his old result that the conductivity of iron diminishes with rise of temperature. Forbes’s bars have been inherited and further utilized, and bars of copper, lead, and other metals have been made and experimented upon according to the same method, by his successor in the university of Edinburgh, Professor Tait. The investigation was conducted partly with a view to test whether the electric conductivities and the thermal conductivities of different metals, more or less approximately pure, and of metallic alloys, are in the same order, and, further, if their thermal conductivities are approximately in the same proportion as their electric conductivities. The following results quoted from his paper on “Thermal and Electric Conductivity” (*Transactions R.S.E.*, 1878) are valuable as an important instalment, but expressly only an instalment. towards the answering of this interesting question:—

§ 79. 熱伝導率は温度によって変わるか、という問いは、およそ三十年前にフォーブズが実験で調べた。1852 年にベルファストで英国学術協会（British Association）に伝えた結果の最初の仮の報告では、鉄の熱伝導率は高い温度では低い温度より小さいと述べられた。フォーブズの研究は、手の込んだ実験のやり方で行われた。それは、デプレ（Despretz）の先の実験にならって、長い金属の棒の定常の温度（static temperature）を観測するもので、それにきわめて大切な追加の実験と測定を加え、その定常の結果から、デプレの実験のように異なる金属の伝導率を比べるだけでなく、伝導率を絶対単位（absolute measure）で出せるようにしたものである。1861 年と 1865 年に、フォーブズは実験から計算した結果を発表した。そこには、金属（鉄）の熱伝導率の絶対単位での最初の決定と、鉄の伝導率は温度が上がると小さくなるという彼の以前の結果の確認が含まれていた。フォーブズの棒は、エディンバラ大学での彼の後任であるテイト教授に受け継がれてさらに使われ、銅、鉛そのほかの金属の棒も作られて、同じ方法で実験された。この研究は、いくらかの程度に純粋な異なる金属や、金属の合金について、電気の伝導率と熱伝導率が同じ順に並ぶかどうか、さらに、熱伝導率が電気の伝導率とほぼ同じ比になっているかどうかを確かめることを、目的の一つとして行われた。「熱と電気の伝導率」（Thermal and Electric Conductivity・『エディンバラ王立協会紀要』（*Transactions R.S.E.*）1878 年）の論文から引く次の結果は、この興味深い問いに答えるための大切な一部として価値がある。ただし、はっきりと一部にすぎないものとして示されている。

訳注：「an instalment. towards」の点は、誌面のとおり（コンマの誤植と見える）。

### ¶145　p.580

> “Taking the inferior copper (‘Copper C’) as unit both for thermal and for electric conductivity, we find the following table of conductivities at ordinary temperatures, with the rough results as to specific gravity and specific heat referred to in § 15 above :—
>
> ｜ Thermal. ｜ Electric.
> Copper, Crown .................................... ｜ 1·41 ｜ 1·729
> ,, C. ......... .................... ................... ｜ 1·00 ｜ 1·000
> Forbes’s iron ...................................... ｜ 0·29 ｜ C·264
> Lead ........................................................ ｜ 0·12 ｜ 0 149
> German silver ..................................... ｜ 0·14 ｜ 0·117

「質の劣る銅（『銅 C』）を熱と電気の両方の伝導率の単位とすると、常温での伝導率について次の表が得られる。上の § 15 で触れた、比重と比熱についての大まかな結果も添える。

｜ 熱 ｜ 電気
銅、クラウン（Crown） .................................... ｜ 1·41 ｜ 1·729
同、C. ......... .................... ................... ｜ 1·00 ｜ 1·000
フォーブズの鉄 ...................................... ｜ 0·29 ｜ C·264
鉛 ........................................................ ｜ 0·12 ｜ 0 149
洋銀（German silver） ..................................... ｜ 0·14 ｜ 0·117

訳注：テイトの論文からの引用で、誌面では小さい字で組まれている。引用を閉じる引用符はこの段には無く、p.581 の頭の次の段（“The agreement of these numbers …”）に続く。表には比重と比熱の列は無く、誌面のとおり。鉄の電気の列の C·264 は 0·264 の、鉛の電気の列の 0 149 は 0·149 の刷りの崩れと見えるが、誌面のとおり置いた。「,,」は上の行の Copper をくり返す記号。

### ¶146　p.581

> “The agreement of these numbers is by no means so close as is generally stated; but this is no longer remarkable, for it is well known that the electric conductivity of all pure metals alters very much with the temperature, while we have seen that as regards thermal conductivity there is but slight change with either copper or lead, though there is a large change with iron. This accords with some results of my own on the electric conductivity of iron at high temperatures (*Proc. R.S.E.*, 1872–73, p. 32), and with the results of the repetition of these experiments by a party of my laboratory students.”—*Proc. R.S.E.*, 1875–76, p. 629.

「これらの数の一致は、ふつう言われているほどには決して近くない。しかし、これはもはや意外なことではない。すべての純粋な金属の電気伝導率は温度によって大きく変わることがよく知られている一方で、熱伝導率については、銅でも鉛でも変化はわずかで、鉄では変化が大きいことを、われわれは見てきたからである。このことは、高い温度での鉄の電気伝導率についての私自身のいくつかの結果（*Proc. R.S.E.*, 1872–73, p. 32）とも、私の実験室の学生の一団がこれらの実験を繰り返した結果とも合う。」（*Proc. R.S.E.*, 1875–76, p. 629）

訳注：前の頁から続く、テイト（Tait）の論文からの引用（小さい活字）の、二つめの段である。*Proc. R.S.E.* は『エディンバラ王立協会紀要』（Proceedings of the Royal Society of Edinburgh）の略で、略のまま残した。

### ¶147　p.581

> § 80. The absolute values of Tait’s results for the five metals of the preceding list are given in C. G. S. units in our general table. As to change of conductivity with temperature there is a discrepance between the results of Ångström’s and Tait’s experiments. Tait finds but little difference in the conductivity of copper through the wide range of temperatures from 0° to 300° C., and that difference an augmentation instead of a diminution at the high temperatures as shown in the following results (where *t* is measured from 0° C.):[注39]—
>
> Copper, Crown ｜ 0·076 (1+0·0004<i>t</i>)
> ,, C. ｜ 0·054 (1+0·00055<i>t</i>)
> Iron ｜ 0·015 (1—0·00144<i>t</i>)
>
> On the other hand, Ångström finds for copper from experiments described in his second paper referred to above, at mean temperatures of from 28°·8 to 71°·5 C., results which reduced to C.G.S. are as follows:—
>
> Copper ｜ ·982 (1 − ·001519<i>t</i>)
> Iron ｜ ·199 (1 − ·002874<i>t</i>)

§ 80. 前の一覧の五つの金属についてのテイト（Tait）の結果の絶対値は、われわれの総まとめの表に C. G. S. 単位で示してある。伝導率が温度とともに変わることについては、オングストローム（Ångström）の実験の結果とテイトの実験の結果のあいだに食い違いがある。テイトは、0° から 300° C. までの広い温度の範囲で、銅の伝導率にほとんど違いを見いださず、しかもその違いは、次の結果に示すように、高い温度で減るのでなく増えている（ここで *t* は 0° C. から測る）[注39]。

Copper, Crown ｜ 0·076 (1+0·0004<i>t</i>)

,, C. ｜ 0·054 (1+0·00055<i>t</i>)

Iron ｜ 0·015 (1—0·00144<i>t</i>)

これに対して、オングストロームは、上に挙げた彼の二つめの論文に述べた実験から、28°·8 から 71°·5 C. までの平均温度で、銅について、C.G.S. に直すと次のようになる結果を得ている。

Copper ｜ ·982 (1 − ·001519<i>t</i>)

Iron ｜ ·199 (1 − ·002874<i>t</i>)

訳注：表の行の名は「銅（クラウン）」「同（C）」「鉄」で、原文のまま置いた。誌面の行は名と数のあいだを点線でつなぐ。二行めの「,,」は上の行と同じことを示す印である。テイトの銅（クラウン）と鉄の数を銅（C）の数で割ると 1·41・0·28 となり、§ 79 の引用の表の熱の列（1·41・0·29）とほぼ合う。鉄の行の「1—0·00144<i>t</i>」は誌面で長い棒に見えるとおりに置いた（引き算の符号）。discrepance は誌面のとおり（discrepancy の古い形）。

### ¶148　p.581

> From the admirable method of experimenting, and the care with which experiments were carried out by himself and Thalen, it is impossible for us to doubt the validity and somewhat closely approximate numerical truth of the result. On account of the discrepance from Tait’s results it is desirable that Ångström’s method should be carried out for copper through a much wider range of temperatures. This can be done with great ease from the lowest temperature obtainable by freezing mixtures to temperatures up to the melting point of copper, so excellently plastic is Ångström’s method. Our proposed extension of it is to be carried out by proper thermal appliances to the end of the bar which Ångström left to itself,—appliances by which in one series of experiments it may be kept constant at − 50° or − 60° C., in others left to itself to take nearly the atmospheric temperature, in others kept at high temperatures limited only by the melting temperature of copper, if the experimenter desires to go so far. We would also suggest that the thermo-electric method first introduced by Wiedemann and Franz in their experiments on the static temperature of bars or wires heated at one end and allowed to lose heat by convection and radiation from their sides, (which was rejected, not, we think, judiciously, by Ångström), might be used with advantage instead of the mercury thermometers inserted in holes in the bar in Ångström’s apparatus; or that, if thermometers are to be used, air thermometers in which the bulb of the thermometer is itself a very small hole in the bar experimented on, and the tube a fine-bore glass tube fitted to this hole, would be much preferable to the mercury thermometers hitherto employed in, we believe, all experiments except those of Wiedemann and Franz, on the conduction of heat along metallic bars.

実験の方法の見事さと、彼自身とタレーン（Thalen）が実験を行った注意深さからみて、その結果が妥当であり、数としてもかなり近く真に迫っていることを、われわれは疑うことができない。テイトの結果との食い違いがあるので、オングストロームの方法を、銅について、ずっと広い温度の範囲で行うことが望ましい。オングストロームの方法はそれほどみごとに融通がきくので、これは、寒剤（freezing mixtures）で得られるいちばん低い温度から銅の融点までの温度にわたって、たやすく行える。われわれの提案する拡張は、オングストロームが放っておいた棒の端に、適切な熱の装置を付けて行う。その装置によって、ある一連の実験では端を − 50° や − 60° C. に一定に保ち、別の実験では放っておいてほぼ大気の温度にさせ、さらに別の実験では、実験者がそこまで進みたいなら、銅の融点だけを限りとする高い温度に保つ。われわれはまた、次のことも勧めたい。ヴィーデマン（Wiedemann）とフランツ（Franz）が、一端を熱し、側面から対流と放射で熱を失わせた棒や針金の定常の温度についての実験で初めて取り入れた熱電気の方法（オングストロームはこれを退けたが、われわれの考えでは賢明ではなかった）を、オングストロームの装置で棒の穴に差し込んだ水銀温度計の代わりに使うと有利であろう。あるいは、温度計を使うのなら、温度計の球が、実験する棒にあけたごく小さな穴そのものであり、管がこの穴にはめた細い穴のガラス管である空気温度計のほうが、金属の棒に沿った熱の伝導についての、われわれの知るかぎりヴィーデマンとフランツのものを除くすべての実験で、これまで使われてきた水銀温度計よりずっと望ましいであろう。

訳注：discrepance は誌面のとおり。Thalen は誌面のとおり（スウェーデン語の綴りは Thalén）。static temperature は「定常の温度」と訳した（「静的な温度」とも訳せる）。plastic は「融通がきく」と訳した（「柔軟な」とも訳せる）。

### ¶149　p.581

> ［欄外：Diffusion of heat.］［欄外：Investigations of thermal conductivity by “uniform motion of heat.”］［欄外：By diffusion of heat.］§ 81. Fourier’s ninth chapter is entitled “De la Diffusion de la Chaleur.” The idea embodied in this title is the spreading of heat in a solid tending to ultimate equalization of temperature throughout it, instead of the transference of heat from one body to another by conduction through the solid considered. Though Fourier makes the special subject of his chapter on “Diffusion” the conduction of heat through an infinite solid, we may conveniently regard as coming under the several designations “Diffusion of Heat” every case of thermal conduction in which the heat conducted across any part of the solid has the effect of warming contiguous parts on one side of it, or of leaving contiguous parts on the other side cooler,—in other words, every case in which the temperature of the body through which the conduction of heat takes place is varying with time, as distinguished from what Fourier calls “Uniform Motion of Heat,” or the class of cases in which the temperature at every point of the body is constant. The experiments of Péclet, Despretz, Forbes and Tait, Wiedemann and Franz, were founded on the uniform conduction of heat across slabs or along bores, and their determinations of relative and absolute conductivities were made by comparing or by measuring absolutely quantities of heat that were *conducted out of the body tested.* On the other hand, it is the diffusion of heat that is used in the determinations of thermal conductivity in absolute measure by Forbes and William Thomson from the periodic variations of underground temperature; in those of Ångström, from his experiments on the spreading of periodic variations of temperature through bars of iron and copper, and a series of valuable experiments a year or two later by F. Neumann, applying the same general method to bars of brass, zinc, German silver, and iron; in experiments by F. Neumann on substances of lower conductivity (coal, cast sulphur, ice, snow, frozen earth, gritstone) formed into cubes or globes of 5 or 6 inches diameter, and heated uniformly, and then left to cool in an atmosphere of lower temperature, and from time to time during the cooling explored by thermo-electric junctions imbedded in them to show their internal distribution; in similar experiments on the cooling of globes of 14 cm. diameter of porphyritic trachyte by Ayrton and Perry in Japan; and in Kirchhoff and Hansemann’s recent experiments,[注40] to find the thermal conductivity of iron by the not well-chosen method of suddenly cooling one side of a cube of iron of 14 cm., and observing the temperatures by aid of thermo-electric junctions in several points of the line perpendicular to this side through its middle.

［欄外：熱の拡散］［欄外：「熱の一様な運動」による熱伝導率の研究］［欄外：熱の拡散による〔研究〕］§ 81. フーリエ（Fourier）の第九章は「熱の拡散について（De la Diffusion de la Chaleur）」と題されている。この題にこめられた考えは、ある物体から別の物体へ、考えている固体を通る伝導によって熱が移ることではなく、固体の中で熱が広がり、やがて固体全体の温度が等しくなろうとすることである。フーリエは「拡散」の章で、とくに無限に広い固体を通る熱の伝導を主題にしているが、われわれは、固体のどこかの部分を横切って伝わる熱が、その片側の隣り合う部分を温めたり、反対側の隣り合う部分を前より冷たくしたりするはたらきをもつ熱伝導のあらゆる場合を、「熱の拡散（Diffusion of Heat）」といういくつかの呼び名のもとに入れて考えると都合がよい。言いかえれば、熱の伝導が起こっている物体の温度が時間とともに変わっているあらゆる場合であり、フーリエが「熱の一様な運動（Uniform Motion of Heat）」と呼ぶもの、すなわち物体のどの点でも温度が一定である場合の類とは区別される。ペクレ（Péclet）、デプレ（Despretz）、フォーブズ（Forbes）とテイト、ヴィーデマンとフランツの実験は、板を横切る、あるいは穴に沿う、熱の一様な伝導に基づいており、彼らの相対的な伝導率や絶対的な伝導率の決定は、*調べる物体から外へ伝導された*熱量を比べるか、絶対的に測るかして行われた。これに対して、熱の拡散が使われているのは、次のような決定である。フォーブズとウィリアム・トムソン（William Thomson）が地下の温度の周期的な変動から絶対単位で熱伝導率を決めたもの。オングストロームが、鉄と銅の棒を通って温度の周期的な変動が広がることについての実験から決めたもの。その一、二年後に F. ノイマン（F. Neumann）が、同じ一般的な方法を真鍮・亜鉛・洋銀（German silver）・鉄の棒に当てはめた一連の貴重な実験。F. ノイマンが、伝導率のもっと低い物質（石炭・鋳た硫黄・氷・雪・凍った土・砂岩〔gritstone〕）を、直径 5 ないし 6 インチの立方体や球にし、一様に熱してから、もっと温度の低い大気の中で冷えるにまかせ、冷えるあいだに、ときどき、中に埋めこんだ熱電対の接点で内部の分布を探った実験。日本でエアトン（Ayrton）とペリー（Perry）が、斑状の粗面岩（porphyritic trachyte）でできた直径 14 cm. の球の冷え方について行った同様の実験。そして、キルヒホフ（Kirchhoff）とハンゼマン（Hansemann）の最近の実験[注40]。これは、14 cm. の鉄の立方体の一つの面を急に冷やし、その面の中央を通って面に垂直な線上のいくつかの点で、熱電対の接点の助けを借りて温度を観測するという、よく選ばれたとはいえない方法で、鉄の熱伝導率を求めようとしたものである。

訳注：欄外の見出しは誌面で三つあり、一つめは左段の § 81 の頭の脇に、二つめと三つめは右段の段の中ほどの脇にある。三つめの欄外は「〔熱伝導率の研究〕熱の拡散による」と、二つめに続けて読む形である。「several designations」は「いくつかの呼び名」と字のとおりに訳した（文意は「熱の拡散」の呼び名のもとに、の意と読める）。thermo-electric junctions は「熱電対の接点」と訳した（「熱電気の接合点」とも訳せる）。imbedded・sulphur は誌面のとおり。

### ¶150　p.581

> ［欄外：Thermal diffusivity.］§ 82. When the effect of heat conducted across any part of a body in heating the substance on one side or leaving the substance on the other side cooler is to be reckoned, it is convenient to measure the thermal conductivity in terms, not of the ordinary general gramme water-unit of heat, but of a special unit, the quantity required to raise unit bulk of the substance in 1°. In other words, if *k* be the conductivity in terms of any thermal unit, and *c* the thermal capacity of unit bulk of the substance, it is *k*/*c*, not merely *k*, that expresses the quantity of the substance on which the phenomenon chiefly depends. We therefore propose to give to *k*/*c* the name of thermal diffusivity (or simply diffusivity when heat is understood to be the subject), while still using the word thermal conductivity to denote the conducting power as defined in § 73, without restriction as to the thermal unit employed. It is interesting and important to remark that “diffusivity” is essentially to be reckoned in units of area per unit of time, that its “dimensions” are L<sup>2</sup>/T (see DIMENSIONS). Its regular C.G.S. reckoning is therefore in square centimetres per second. In the article DIFFUSION the relation between diffusion of heat and diffusion of matter is explained. We have added diffusion of electricity through a submarine cable, which has been shown[注41] to follow the same law as the [p.582] “linear” diffusion of heat, as Fourier calls the diffusion of heat when the isothermal surfaces are parallel planes. The curves of the following diagram and Tables A, B, and C show in a practically useful way the result in the course of the times noted, of from fractions of a second to thousands of millions of years, of linear diffusion of two different qualities in an infinite line from an initial condition in which there is sudden transition from one quality to the other, in the thoroughly practical cases specified in the accompanying explanations.

［欄外：熱の拡散率］§ 82. 物体のどこかの部分を横切って伝わる熱が、片側の物質を温めたり、反対側の物質を前より冷たくしたりするはたらきを見積もるときには、熱伝導率を、ふつうの一般的なグラムの水の熱の単位でなく、特別な単位、すなわち単位の体積（unit bulk）の物質の温度を 1° 上げるのに要る熱量で測ると都合がよい。言いかえれば、*k* をなんらかの熱の単位で表した伝導率とし、*c* をその物質の単位の体積の熱容量とすると、現象がおもに左右される、その物質についての量（quantity）を表すのは、ただの *k* ではなく *k*/*c* である。そこでわれわれは、*k*/*c* に熱の拡散率（thermal diffusivity）（熱が主題であるとわかっているときは、ただ拡散率〔diffusivity〕）という名を与えることを提案する。そして、熱伝導率という語は、使う熱の単位を限らずに、§ 73 で定義した伝導する力を表すのに引き続き使う。「拡散率」は本来、単位時間あたりの面積の単位で見積もるべきもので、その「次元」は L<sup>2</sup>/T である（DIMENSIONS の項を見よ）ことに注意するのは、興味深く大切である。したがって、C.G.S. でのきまった見積もりは、毎秒の平方センチメートルである。DIFFUSION の項では、熱の拡散と物質の拡散の関係を説明している。われわれは、海底電線（submarine cable）を通る電気の拡散を加えた。これは、[p.582] フーリエが、等温面が平行な平面であるときの熱の拡散を呼ぶ「線状の（linear）」熱の拡散と同じ法則に従うことが示されている[注41]。次の図の曲線と表 A・B・C は、いっしょに付けた説明に挙げた、まったく実際的な場合について、一つの性質から別の性質へ急に移る初めの状態から、無限の直線の中で二つの異なる性質が線状に拡散するとき、一秒の何分の一から数十億年までの記した時間のうちにどうなるかを、実際に役立つ形で示している。

訳注：段の終わり近くの「two different qualities」は「二つの異なる性質」と訳した（温度や溶けた物質の量などの、二つの異なる値の状態を指すと読める）。§ 73 と DIMENSIONS・DIFFUSION（事典の別の項）は誌面のとおり。誌面ではこの段のあとに図 11 がある（下の段）。

### ¶151　p.582

> Equation of No. 2 is
>
> <i>v</i> = σ/(2(πκ<i>t</i>)<sup>½</sup>) ε<sup>− <i>x</i><sup>2</sup>/4κ<i>t</i></sup> ;
>
> proved in Math. App. xii. (27). Curve No. 1 is found by quadrature from (2) thus—
>
> <i>y</i> = const. × ∫<i>v</i><i>dx</i>.
>
> FIG. 11.—Diagram of Diffusion.

No. 2 の式は

<i>v</i> = σ/(2(πκ<i>t</i>)<sup>½</sup>) ε<sup>− <i>x</i><sup>2</sup>/4κ<i>t</i></sup>

で、数学の付録 xii. の (27) で証明してある。曲線 No. 1 は、(2) から次のように求積で得られる。

<i>y</i> = const. × ∫<i>v</i><i>dx</i>

図 11. 拡散の図。

訳注：誌面のこの所に図がある（方眼の上に、上端に No. 1・No. 2 と記した二本の曲線を描いた拡散の図。No. 1 は一方の値から他方の値へなめらかに移る曲線、No. 2 はその変化の割合を表す釣鐘の形の曲線。右の縁に、幅を示す <i>b</i> の印がある）。「Equation of No. 2 is」から「∫<i>v</i><i>dx</i>」までは、図の左下の余白に小さい字で組まれている。図の題は図の下にある。(πκ<i>t</i>) の肩の数は誌面で潰れていて ½ と読んだ。ε は誌面の ϵ の形で、自然対数の底を表す。最後の式の ∫ は誌面で ƒ の形に見え、<i>dx</i> の x が欠けている。

### ¶152　p.582

> Curve No. 1 shows temperature; or quantity of substance in solution; or potential in the conductor of a submarine cable through which electricity is diffusing. Curve No. 2 shows rate per unit of distance of variation of the temperature, or of the quantity of substance in solution. Vertical ordinates are actual distances through the medium. Horizontal ordinates represent temperature or quantity of diffusing substances in No. 1 curve, and rate of variation of temperature or of diffusing substance or of electric potential in No. 2 curve.

曲線 No. 1 は、温度、または溶液の中の物質の量、または電気が拡散している海底電線の導体の電位を示す。曲線 No. 2 は、温度または溶液の中の物質の量が、距離の単位あたりに変わる割合を示す。縦の座標は、媒質を通る実際の距離である。横の座標は、No. 1 の曲線では温度または拡散する物質の量を、No. 2 の曲線では温度または拡散する物質または電位の変わる割合を表す。

訳注：図 11 の説明で、本文より小さい字で組まれている。ordinates は縦・横どちらにも使われていて、「座標」と訳した。

### ¶153　p.582

> *Diffusions.—Table A.*
>
> Substance. ｜ Time in Seconds from the commencement of the Diffusion until the Condition represented by the Curves on the Actual Scale (<i>b</i>=2 Centimetres) is reached.
> Carbonic acid through air ｜ 6·97 seconds.
> Heat through hydrogen ｜ ·89 of a second.
> ,, ,, copper ｜ ·93 ,,
> ,, ,, iron ｜ 5·5 seconds.
> ,, ,, air ｜ 6·25 ,,
> ,, ,, underground strata ｜ 100·0 ,,
> ,, ,, wood ｜ 770 ,,
> Common salt through water ｜ 87150 ,,
> Electricity through Suez-Aden cable ｜ 1·087 × 10<sup>−16</sup> of a second.
> ,, ,, Aden-Bombay cable ｜ 0·739 × 10<sup>−16</sup> ,,
> ,, ,, Persian Gulf cable ｜ 0·635 × 10<sup>−16</sup> ,,
> ,, ,, Atlantic cable ｜ 0·440 × 10<sup>−16</sup> ,,
> ,, ,, French Atlantic cable. ｜ 0·396 × 10<sup>−16</sup> ,,
> ,, ,, Direct U.S. cable ｜ 0·340 × 10<sup>−16</sup> ,,

**拡散。表 A**

物質 ｜ 拡散が始まってから、実際の目盛り（<i>b</i>=2 センチメートル）で曲線の表す状態に達するまでの、秒で表した時間

Carbonic acid through air ｜ 6·97 seconds.

Heat through hydrogen ｜ ·89 of a second.

,, ,, copper ｜ ·93 ,,

,, ,, iron ｜ 5·5 seconds.

,, ,, air ｜ 6·25 ,,

,, ,, underground strata ｜ 100·0 ,,

,, ,, wood ｜ 770 ,,

Common salt through water ｜ 87150 ,,

Electricity through Suez-Aden cable ｜ 1·087 × 10<sup>−16</sup> of a second.

,, ,, Aden-Bombay cable ｜ 0·739 × 10<sup>−16</sup> ,,

,, ,, Persian Gulf cable ｜ 0·635 × 10<sup>−16</sup> ,,

,, ,, Atlantic cable ｜ 0·440 × 10<sup>−16</sup> ,,

,, ,, French Atlantic cable. ｜ 0·396 × 10<sup>−16</sup> ,,

,, ,, Direct U.S. cable ｜ 0·340 × 10<sup>−16</sup> ,,

訳注：行の名は順に、空気を通る炭酸（二酸化炭素）、水素・銅・鉄・空気・地下の地層・木を通る熱、水を通る食塩、スエズ–アデン・アデン–ボンベイ・ペルシア湾・大西洋・フランス大西洋・合衆国直通の各電線を通る電気である。「,,」は上の行と同じ語を示す印。表は罫で囲まれ、名と数のあいだは点線でつなぐ。

### ¶154　p.582

> *Diffusions (Secular).—Table B.*
>
> Substance. ｜ Time in Years from the commencement of the Diffusion until the Condition represented by the Curves on the Scale of <i>b</i>=20 Kilometres, or 1,000,000 times the Actual Scale, is reached.
> Carbonic acid through air[注42] ｜ 220,000 years.
> Heat through hydrogen ｜ 28,000 ,,
> ,, ,, copper ｜ 29,000 ,,
> ,, ,, iron ｜ 174,000 ,,
> ,, ,, air ｜ 198,000 ,,
> ,, ,, underground strata[注43] ｜ 317,000 ,,
> ,, ,, wood ｜ 24,700,000 ,,
> Common salt through water[注44] ｜ 2,760,000,000 ,,

**拡散（長期）。表 B**

物質 ｜ 拡散が始まってから、<i>b</i>=20 キロメートル、すなわち実際の目盛りの 1,000,000 倍の目盛りで曲線の表す状態に達するまでの、年で表した時間

Carbonic acid through air[注42] ｜ 220,000 years.

Heat through hydrogen ｜ 28,000 ,,

,, ,, copper ｜ 29,000 ,,

,, ,, iron ｜ 174,000 ,,

,, ,, air ｜ 198,000 ,,

,, ,, underground strata[注43] ｜ 317,000 ,,

,, ,, wood ｜ 24,700,000 ,,

Common salt through water[注44] ｜ 2,760,000,000 ,,

訳注：Secular は「長期の」と訳した（「永年の」とも訳せる）。表 B の目盛りは表 A の 1,000,000 倍なので、時間は表 A の 10<sup>12</sup> 倍になる（1 年を約 3·156 × 10<sup>7</sup> 秒として、炭酸 6·97 秒は約 221,000 年、食塩 87150 秒は約 2,760,000,000 年で、誌面と合う）。地下の地層の行は誌面のとおり 317,000 年。計算では、表 A の 100·0 秒から約 3,170,000 年になり、桁が一つ違う。木の行は誌面のとおり 24,700,000 年。計算では、表 A の 770 秒から約 24,400,000 年になる。表の注 1–3 は表のすぐ下に組まれている（注42〜44）。

### ¶155　p.582

> *Table C.*
>
> Name of Cable. ｜ Time in Seconds from the commencement of the Diffusion until the Condition represented by the Curves on the Scale of <i>b</i>=1000 Nautical Miles, or 92,615,000 times the Actual Scale, is reached.
> Suez-Aden ｜ 0·932 of a second.
> Aden-Bombay ｜ 0·634 ,,
> Persian Gulf ｜ 0·545 ,,
> Atlantic ｜ 0·377 ,,
> French Atlantic ｜ 0·339 ,,
> Direct United States ｜ 0·292 ,,

**表 C**

電線の名 ｜ 拡散が始まってから、<i>b</i>=1000 海里、すなわち実際の目盛りの 92,615,000 倍の目盛りで曲線の表す状態に達するまでの、秒で表した時間

Suez-Aden ｜ 0·932 of a second.

Aden-Bombay ｜ 0·634 ,,

Persian Gulf ｜ 0·545 ,,

Atlantic ｜ 0·377 ,,

French Atlantic ｜ 0·339 ,,

Direct United States ｜ 0·292 ,,

訳注：電線の名は表 A と同じ（スエズ–アデン・アデン–ボンベイ・ペルシア湾・大西洋・フランス大西洋・合衆国直通）。

### ¶156　p.582

> § 83. The following tables contain useful information regarding various thermal properties of matter. Every known property of a piece of matter, except its gravity and its inertia, varies with variation of temperature. For further information respecting the effect of variation of temperature in causing changes in properties of matter reference is made to the articles ELASTICITY, ELECTRICITY. MAGNETISM, LIGHT, MATTER (PROPERTIES OF), &c.

§ 83. 次の表には、物質のさまざまな熱的な性質についての役に立つ知識をまとめてある。物質の一片の知られた性質は、重さと慣性を除いて、すべて温度が変わるとともに変わる。温度の変化が物質の性質に変化を起こすはたらきについてもっと知るには、ELASTICITY（弾性）、ELECTRICITY（電気）、MAGNETISM（磁気）、LIGHT（光）、MATTER (PROPERTIES OF)（物質の性質）などの項を見られたい。

訳注：「ELECTRICITY. MAGNETISM」の間の点は誌面のとおり（コンマの誤植と見える）。gravity は「重さ」と訳した（「重力」とも訳せる）。

### ¶157　p.582

> TABLE I.—*Linear Expansions of Solids.*[注45]
>
> Name. ｜ Mean Expansion per degree C. through Range stated ｜ Range.[注46] ｜ Authority.
> Silver ｜ ·00002120 ｜ 0° to 100° ｜ Muschenbröck.
> ,, ｜ ,, 1910 ｜ 0° ,, 100 ｜ Kupffer.
> ,, ｜ ,, 1943 ｜ 0° ,, 100° ｜ Matthiessen.
> Thallium ｜ ,, 3021 ｜ 40° ｜ ⎫
> Sulphur, Sicily ｜ ,, 6413 ｜ 40° ｜ ⎬ Fizeau.
> Selenium, cast ｜ ,, 3680 ｜ 40° ｜ ⎪
> Tellurium, ,, ｜ ,, 1675 ｜ 40° ｜ ⎭
> Lead ｜ ,, 2799 ｜ 0° to 100° ｜ Matthiessen.
> ,, ｜ ,, 2924 ｜ 40° ｜ Fizeau.
> Iron ｜ ,, 1156 ｜ 0° to 100° ｜ Borda.
> ,, ｜ ,, 1190 ｜ 0° ,, 100° ｜ Calvert, Johnson, and Lowe.
> Steel, annealed ｜ ,, 1220 ｜ 0° ,, 100° ｜ Muschenbröck.
> ,, French cast, tempered ｜ ,, 1322 ｜ 40° ｜ ⎫
> ,, French cast, annealed ｜ ,, 1101 ｜ 40° ｜ ⎬ Fizeau.
> ,, English cast, annealed ｜ ,, 1095 ｜ 40° ｜ ⎭
> Steel, soft ｜ ,, 103 ｜ … ｜ ⎫ Calvert, Johnson,
> Cast iron ｜ ,, 112 ｜ 0° to 100° ｜ ⎭ and Lowe.
> Cobalt, red by H. compressed ｜ ,, 1236 ｜ 40° ｜ ⎫ Fizeau.
> Nickel, red by H. compressed ｜ ,, 1279 ｜ 40° ｜ ⎭
> [p.583]
> Name ｜ Mean Expansion per degree. ｜ Range. ｜ Authority.
> Copper ｜ ·0000178 ｜ … ｜ Borda.
> ,, ｜ ,, 1866 ｜ 0° to 100° ｜ Matthiessen.
> ,, native L. Superior. ｜ ,, 169 ｜ 40° ｜ ⎫
> ,, commercial ｜ ,, 1678 ｜ 40° ｜ ⎪
> Ruthenium, semi-fused ｜ ,, 0963 ｜ 40° ｜ ⎬ Fizeau.
> Rhodium, semi-fused ｜ ,, 0850 ｜ 40° ｜ ⎭
> Palladium ｜ ,, 1104 ｜ … ｜ Matthiessen.
> ,, forged ｜ ,, 1176 ｜ 40° ｜ Fizeau.
> Platinum ｜ ,, 0857 ｜ 0° to 100° ｜ Borda.
> ,, ｜ ,, 0680 ｜ 0° ,, 100° ｜ Calvert, Johnson, and Lowe.
> ,, ｜ ,, 0886 ｜ 0° ,, 100° ｜ Matthiessen.
> Iridium ｜ ,, 0700 ｜ 40° ｜ ⎫ Fizeau.
> Osmium, semi-fused. ｜ ,, 0657 ｜ 40° ｜ ⎭
> Zinc ｜ ,, 2200 ｜ 0° to 100° ｜ Calvert, Johnson, and Lowe.
> ,, ｜ ,, 2976 ｜ 0° ,, 100° ｜ Matthiessen.
> ,, distilled ｜ ,, 2918 ｜ 40° ｜ Fizeau.
> Cadmium ｜ ,, 332 ｜ 0° to 100° ｜ Calvert, Johnson. and Lowe.
> ,, ｜ ,, 3159 ｜ 0° ,, 100° ｜ Matthiessen.
> ,, distilled ｜ ,, 3069 ｜ 40° ｜ ⎫
> Magnesium, cast ｜ ,, 2694 ｜ 40° ｜ ⎬ Fizeau.
> Indium, cast ｜ ,, 4170 ｜ 40° ｜ ⎪
> Arsenic, sublimed ｜ ,, 0559 ｜ 40° ｜ ⎭
> Antimony ｜ ,, 0980 ｜ 0° to 100° ｜ Calvert, Johnson, and Lowe.
> ,, ｜ ,, 1056 ｜ 0° to 100° ｜ Matthiessen.
> ,, along axis (Crystal.) ｜ ,, 1692 ｜ 40° ｜ ⎫
> ,, normal to axis (Crystal.) ｜ ,, 0882 ｜ 40° ｜ ⎬ Fizeau.
> ,, mean value (Crystal.) ｜ ,, 1152 ｜ 40° ｜ ⎭
> Bismuth ｜ ,, 133 ｜ 0° to 100° ｜ Calvert, Johnson, and Lowe.
> ,, ｜ ,, 1316 ｜ 0° ,, 100° ｜ Matthiessen.
> ,, along axis (Crystal.) ｜ ,, 1621 ｜ 40° ｜ ⎫
> ,, normal to axis (Crystal.) ｜ ,, 1208 ｜ 40° ｜ ⎬ Fizeau.
> ,, mean value (Crystal.) ｜ ,, 1346 ｜ 40° ｜ ⎭
> Gold, annealed ｜ ,, 1460 ｜ 0° to 100° ｜ Muschenbröck.
> ,, ,, ｜ ,, 138 ｜ 0° ,, 100° ｜ Calvert, Johnson, and Lowe.
> ,, ,, ｜ ,, 1470 ｜ 0° ,, 100° ｜ Matthiessen.
> ,, cast ｜ ,, 1443 ｜ 40° ｜ ⎫
> Carbon, diamond ｜ ,, 00000 ｜ −38°·8 ｜ ⎪
> ,, ,, ｜ ,, 00562 ｜ 0° ｜ ⎪
> ,, ,, ｜ ,, 00852 ｜ 20° ｜ ⎪
> ,, ,, ｜ ,, 01286 ｜ 50° ｜ ⎬ Fizeau.
> ,, graphite ｜ ,, 0786 ｜ 40° ｜ ⎪
> ,, gas carbon ｜ ,, 0540 ｜ 40° ｜ ⎪
> ,, anthracite ｜ ,, 2078 ｜ 40° ｜ ⎭
> Tin ｜ ,, 2840 ｜ 0° to 100° ｜ Muschenbröck.
> ,, ｜ ,, 273 ｜ 0° ,, 100° ｜ Calvert, Johnson, and Lowe.
> ,, ｜ ,, 2296 ｜ 0° ,, 100° ｜ Matthiessen.
> Aluminium, commercial ｜ ,, 222 ｜ 0° ,, 100° ｜ Calvert, Johnson, and Lowe.
> Fluor spar, CaF<sub>2</sub> ｜ ,, 19504 ｜ 0° ,, 100° ｜ Pfaff.
> Silver iodide, AgI, cylinder, precipitated and compressed— ｜ ｜ ｜ ⎫
> Lengthwise ｜ ,, 0166 ｜ 40° ｜ ⎪
> Transversely ｜ ,, 0122 ｜ 40° ｜ ⎪
> Mean value ｜ ,, 0137 ｜ 40° ｜ ⎬ Fizeau.
> Mercuric iodide, HgI<sub>2</sub> ｜ ,, 2387 ｜ 40° ｜ ⎪
> Lead iodide, PbI<sub>2</sub>. ｜ ,, 3359 ｜ 40° ｜ ⎪
> Cadmium iodide, CdI<sub>2</sub> ｜ ,, 2916 ｜ 40° ｜ ⎭
> Ice, H<sub>2</sub>O ｜ ·002941 ｜ … ｜ Heinrich.
> Hæmatite, Fe<sub>2</sub>O<sub>3</sub>, along axis ｜ ·00000829 ｜ 40° ｜ ⎫ Fizeau.
> Hæmatite, Fe<sub>2</sub>O<sub>3</sub>. normal to axis ｜ ,, 0836 ｜ 40° ｜ ⎭
> Magnetic oxide of iron, Fe<sub>3</sub>O<sub>4</sub> ｜ ,, 09540 ｜ 0° to 100° ｜ Pfaff.
> Name. ｜ Mean Expansion per degree. ｜ Range. ｜ Authority.
> Copper oxide, CuO ｜ − ·000000095 ｜ 0° ｜ ⎫
> ,, ,, ｜ ,, 000000 ｜ 4°·1 ｜ ⎪
> ,, ,, ｜ + ·000000136 ｜ 10° ｜ ⎪
> ,, ,, ｜ ,, 00597 ｜ 30° ｜ ⎪
> ,, ,, ｜ ,, 01059 ｜ 50° ｜ ⎬ Fizeau.
> Zinc oxide, ZnO, along axis ｜ ,, 0316 ｜ 40° ｜ ⎪
> Zincite, normal to axis ｜ ,, 0539 ｜ 40° ｜ ⎪
> Quartz, SiO<sub>2</sub>, along axis ｜ ,, 0781 ｜ 40° ｜ ⎪
> Quartz. SiO<sub>2</sub>, normal to axis ｜ ,, 1419 ｜ 40° ｜ ⎭
> Pyrite, FeS<sub>2</sub> ｜ ,, 10084 ｜ 0° to 100° ｜ ⎫
> Galena, PbS ｜ ,, 18594 ｜ 0° ,, 100° ｜ ⎬ Pfaff.
> Beryl, longit. axis ｜ ,, 017214 ｜ 0° ,, 100° ｜ ⎪
> ,, horiz. axis ｜ − ·0000001316 ｜ 0° ,, 100° ｜ ⎭
> Emerald, along axis. ｜ + ·00000106 ｜ 40° ｜ ⎫ Fizeau.
> ,, normal to axis ｜ ,, 0137 ｜ 40° ｜ ⎭
> Topaz, lesser horiz. axis ｜ ,, 08325 ｜ 0° to 100° ｜ ⎫
> Topaz, greater horiz. axis ｜ ,, 08362 ｜ 0° ,, 100° ｜ ⎪
> Topaz. vertical horiz. axis ｜ ,, 04723 ｜ 0° ,, 100° ｜ ⎬ Pfaff.
> Tourmaline, longit. axis ｜ ,, 09369 ｜ 0° ,, 100° ｜ ⎪
> Tourmaline, horiz. axis ｜ ,, 077321 ｜ 0° ,, 100° ｜ ⎪
> Garnet ｜ ,, 08478 ｜ 0° ,, 100° ｜ ⎭
> Glass tube ｜ ,, 083333 ｜ 0° ,, 100° ｜ Smeaton.
> ,, ,, ｜ ,, 08280 ｜ 0° ,, 100° ｜ Deluc.
> ,, rod ｜ ,, 086130 ｜ 0° ,, 100° ｜ ⎫
> ,, ｜ ,, 091827 ｜ 100° ,, 200° ｜ ⎬ Dulong and Petit.
> ,, ｜ ,, 101114 ｜ 200° ,, 300° ｜ ⎭
> ,, plate ｜ ,, 0890890 ｜ 0° ,, 100° ｜ ⎫
> ,, ,, crown ｜ ,, 087572 ｜ 0° ,, 100° ｜ ⎬ Lavoisier and Laplace.
> ,, ,, ,, ｜ ,, 089760 ｜ 0° ,, 100° ｜ ⎪
> ,, ,, ,, ｜ ,, 091751 ｜ 0° ,, 100° ｜ ⎭
> ,, white French ｜ ,, 08510 ｜ 0° ,, 100° ｜ …
> ,, tube ｜ ,, 09498 ｜ … ｜ Hagen.
> ,, soft Thuringian ｜ ,, 1195 ｜ … ｜ Weinhold.
> Wedgewood ware ｜ ,, 08813 ｜ 16°·6 to 100° ｜ ⎫ Daniell.
> ,, ,, ｜ ,, 08983 ｜ 16°·6 ,, 350° ｜ ⎭
> Bayeux porcelain ｜ ,, 165 ｜ 1000° ,, 1400° ｜ Deville and Troost.
> Platiniridium, one-tenth iridium ｜ ,, 0884 ｜ 40° ｜ Fizeau.
> Lead and tin, solder—2 lead, 1 tin ｜ ,, 2508 ｜ 0° to 100° ｜ Smeaton.
> Lead and antimony ｜ ,, 2033 ｜ 16°·6 ,, 100° ｜ ⎫ Daniell.
> Type metal ｜ ,, 1952 ｜ 16°·6 ,, 264° ｜ ⎭
> Zinc and tin—8 zinc, 1 tin ｜ ,, 2692 ｜ 0° ,, 100° ｜ ⎫
> Copper and tin—8 copper, 1 tin ｜ ,, 1817 ｜ 0° ,, 100° ｜ ⎬ Smeaton.
> Speculum metal ｜ ,, 1933 ｜ 0° ,, 100° ｜ ⎭
> Bronze, ¼ tin ｜ ,, 1844 ｜ 16°·6 to 100° ｜ ⎫
> ,, ,, ｜ ,, 2116 ｜ 16°·6 ,, 350° ｜ ⎬ Daniell.
> ,, ,, ｜ ,, 1737 ｜ 16°·6 ,, 957° ｜ ⎭
> Brass, cast ｜ ,, 1875 ｜ 0° ,, 100° ｜ ⎫ Smeaton.
> ,, wire ｜ ,, 1930 ｜ 0° ,, 100° ｜ ⎭
> ,, ｜ ,, 1783 ｜ 0° ,, 100° ｜ Borda.
> ,, English ｜ ,, 1893 ｜ 0° ,, 100° ｜ ⎫ Roy.
> ,, ,, ｜ ,, 1895 ｜ 0° ,, 100° ｜ ⎭
> ,, ｜ ,, 1859 ｜ 40° ｜ ⎫ Fizeau.
> Pewter ｜ ,, 2283 ｜ … ｜ ⎭
> ,, ｜ ,, 2033 ｜ 16°·6 to 100° ｜ ⎫ Daniell
> ,, ｜ ,, 1994 ｜ 16°·6 ,, 206° ｜ ⎭
> Paraffin, Rangoon ｜ ·00027854 ｜ 40° ｜ ⎫ Fizeau.
> Soft coal, Charleroi ｜ ·00002782 ｜ 40° ｜ ⎭
> Ebonite ｜ ,, 770 ｜ 16°·7 to 25°·3 ｜ ⎫ Kohlrausch.
> ,, ｜ ,, 842 ｜ 25°·3 ,, 35°·4 ｜ ⎭
> Deal wood ｜ Equal to Glass. ｜ … ｜ Roy.

表 I. **固体の線膨張**[注45]

名 ｜ 記した範囲での 1 摂氏度あたりの平均の膨張 ｜ 範囲[注46] ｜ 典拠

Silver ｜ ·00002120 ｜ 0° to 100° ｜ Muschenbröck.

,, ｜ ,, 1910 ｜ 0° ,, 100 ｜ Kupffer.

,, ｜ ,, 1943 ｜ 0° ,, 100° ｜ Matthiessen.

Thallium ｜ ,, 3021 ｜ 40° ｜ ⎫

Sulphur, Sicily ｜ ,, 6413 ｜ 40° ｜ ⎬ Fizeau.

Selenium, cast ｜ ,, 3680 ｜ 40° ｜ ⎪

Tellurium, ,, ｜ ,, 1675 ｜ 40° ｜ ⎭

Lead ｜ ,, 2799 ｜ 0° to 100° ｜ Matthiessen.

,, ｜ ,, 2924 ｜ 40° ｜ Fizeau.

Iron ｜ ,, 1156 ｜ 0° to 100° ｜ Borda.

,, ｜ ,, 1190 ｜ 0° ,, 100° ｜ Calvert, Johnson, and Lowe.

Steel, annealed ｜ ,, 1220 ｜ 0° ,, 100° ｜ Muschenbröck.

,, French cast, tempered ｜ ,, 1322 ｜ 40° ｜ ⎫

,, French cast, annealed ｜ ,, 1101 ｜ 40° ｜ ⎬ Fizeau.

,, English cast, annealed ｜ ,, 1095 ｜ 40° ｜ ⎭

Steel, soft ｜ ,, 103 ｜ … ｜ ⎫ Calvert, Johnson,

Cast iron ｜ ,, 112 ｜ 0° to 100° ｜ ⎭ and Lowe.

Cobalt, red by H. compressed ｜ ,, 1236 ｜ 40° ｜ ⎫ Fizeau.

Nickel, red by H. compressed ｜ ,, 1279 ｜ 40° ｜ ⎭

[p.583]

Name ｜ Mean Expansion per degree. ｜ Range. ｜ Authority.

Copper ｜ ·0000178 ｜ … ｜ Borda.

,, ｜ ,, 1866 ｜ 0° to 100° ｜ Matthiessen.

,, native L. Superior. ｜ ,, 169 ｜ 40° ｜ ⎫

,, commercial ｜ ,, 1678 ｜ 40° ｜ ⎪

Ruthenium, semi-fused ｜ ,, 0963 ｜ 40° ｜ ⎬ Fizeau.

Rhodium, semi-fused ｜ ,, 0850 ｜ 40° ｜ ⎭

Palladium ｜ ,, 1104 ｜ … ｜ Matthiessen.

,, forged ｜ ,, 1176 ｜ 40° ｜ Fizeau.

Platinum ｜ ,, 0857 ｜ 0° to 100° ｜ Borda.

,, ｜ ,, 0680 ｜ 0° ,, 100° ｜ Calvert, Johnson, and Lowe.

,, ｜ ,, 0886 ｜ 0° ,, 100° ｜ Matthiessen.

Iridium ｜ ,, 0700 ｜ 40° ｜ ⎫ Fizeau.

Osmium, semi-fused. ｜ ,, 0657 ｜ 40° ｜ ⎭

Zinc ｜ ,, 2200 ｜ 0° to 100° ｜ Calvert, Johnson, and Lowe.

,, ｜ ,, 2976 ｜ 0° ,, 100° ｜ Matthiessen.

,, distilled ｜ ,, 2918 ｜ 40° ｜ Fizeau.

Cadmium ｜ ,, 332 ｜ 0° to 100° ｜ Calvert, Johnson. and Lowe.

,, ｜ ,, 3159 ｜ 0° ,, 100° ｜ Matthiessen.

,, distilled ｜ ,, 3069 ｜ 40° ｜ ⎫

Magnesium, cast ｜ ,, 2694 ｜ 40° ｜ ⎬ Fizeau.

Indium, cast ｜ ,, 4170 ｜ 40° ｜ ⎪

Arsenic, sublimed ｜ ,, 0559 ｜ 40° ｜ ⎭

Antimony ｜ ,, 0980 ｜ 0° to 100° ｜ Calvert, Johnson, and Lowe.

,, ｜ ,, 1056 ｜ 0° to 100° ｜ Matthiessen.

,, along axis (Crystal.) ｜ ,, 1692 ｜ 40° ｜ ⎫

,, normal to axis (Crystal.) ｜ ,, 0882 ｜ 40° ｜ ⎬ Fizeau.

,, mean value (Crystal.) ｜ ,, 1152 ｜ 40° ｜ ⎭

Bismuth ｜ ,, 133 ｜ 0° to 100° ｜ Calvert, Johnson, and Lowe.

,, ｜ ,, 1316 ｜ 0° ,, 100° ｜ Matthiessen.

,, along axis (Crystal.) ｜ ,, 1621 ｜ 40° ｜ ⎫

,, normal to axis (Crystal.) ｜ ,, 1208 ｜ 40° ｜ ⎬ Fizeau.

,, mean value (Crystal.) ｜ ,, 1346 ｜ 40° ｜ ⎭

Gold, annealed ｜ ,, 1460 ｜ 0° to 100° ｜ Muschenbröck.

,, ,, ｜ ,, 138 ｜ 0° ,, 100° ｜ Calvert, Johnson, and Lowe.

,, ,, ｜ ,, 1470 ｜ 0° ,, 100° ｜ Matthiessen.

,, cast ｜ ,, 1443 ｜ 40° ｜ ⎫

Carbon, diamond ｜ ,, 00000 ｜ −38°·8 ｜ ⎪

,, ,, ｜ ,, 00562 ｜ 0° ｜ ⎪

,, ,, ｜ ,, 00852 ｜ 20° ｜ ⎪

,, ,, ｜ ,, 01286 ｜ 50° ｜ ⎬ Fizeau.

,, graphite ｜ ,, 0786 ｜ 40° ｜ ⎪

,, gas carbon ｜ ,, 0540 ｜ 40° ｜ ⎪

,, anthracite ｜ ,, 2078 ｜ 40° ｜ ⎭

Tin ｜ ,, 2840 ｜ 0° to 100° ｜ Muschenbröck.

,, ｜ ,, 273 ｜ 0° ,, 100° ｜ Calvert, Johnson, and Lowe.

,, ｜ ,, 2296 ｜ 0° ,, 100° ｜ Matthiessen.

Aluminium, commercial ｜ ,, 222 ｜ 0° ,, 100° ｜ Calvert, Johnson, and Lowe.

Fluor spar, CaF<sub>2</sub> ｜ ,, 19504 ｜ 0° ,, 100° ｜ Pfaff.

Silver iodide, AgI, cylinder, precipitated and compressed— ｜ ｜ ｜ ⎫

Lengthwise ｜ ,, 0166 ｜ 40° ｜ ⎪

Transversely ｜ ,, 0122 ｜ 40° ｜ ⎪

Mean value ｜ ,, 0137 ｜ 40° ｜ ⎬ Fizeau.

Mercuric iodide, HgI<sub>2</sub> ｜ ,, 2387 ｜ 40° ｜ ⎪

Lead iodide, PbI<sub>2</sub>. ｜ ,, 3359 ｜ 40° ｜ ⎪

Cadmium iodide, CdI<sub>2</sub> ｜ ,, 2916 ｜ 40° ｜ ⎭

Ice, H<sub>2</sub>O ｜ ·002941 ｜ … ｜ Heinrich.

Hæmatite, Fe<sub>2</sub>O<sub>3</sub>, along axis ｜ ·00000829 ｜ 40° ｜ ⎫ Fizeau.

Hæmatite, Fe<sub>2</sub>O<sub>3</sub>. normal to axis ｜ ,, 0836 ｜ 40° ｜ ⎭

Magnetic oxide of iron, Fe<sub>3</sub>O<sub>4</sub> ｜ ,, 09540 ｜ 0° to 100° ｜ Pfaff.

Name. ｜ Mean Expansion per degree. ｜ Range. ｜ Authority.

Copper oxide, CuO ｜ − ·000000095 ｜ 0° ｜ ⎫

,, ,, ｜ ,, 000000 ｜ 4°·1 ｜ ⎪

,, ,, ｜ + ·000000136 ｜ 10° ｜ ⎪

,, ,, ｜ ,, 00597 ｜ 30° ｜ ⎪

,, ,, ｜ ,, 01059 ｜ 50° ｜ ⎬ Fizeau.

Zinc oxide, ZnO, along axis ｜ ,, 0316 ｜ 40° ｜ ⎪

Zincite, normal to axis ｜ ,, 0539 ｜ 40° ｜ ⎪

Quartz, SiO<sub>2</sub>, along axis ｜ ,, 0781 ｜ 40° ｜ ⎪

Quartz. SiO<sub>2</sub>, normal to axis ｜ ,, 1419 ｜ 40° ｜ ⎭

Pyrite, FeS<sub>2</sub> ｜ ,, 10084 ｜ 0° to 100° ｜ ⎫

Galena, PbS ｜ ,, 18594 ｜ 0° ,, 100° ｜ ⎬ Pfaff.

Beryl, longit. axis ｜ ,, 017214 ｜ 0° ,, 100° ｜ ⎪

,, horiz. axis ｜ − ·0000001316 ｜ 0° ,, 100° ｜ ⎭

Emerald, along axis. ｜ + ·00000106 ｜ 40° ｜ ⎫ Fizeau.

,, normal to axis ｜ ,, 0137 ｜ 40° ｜ ⎭

Topaz, lesser horiz. axis ｜ ,, 08325 ｜ 0° to 100° ｜ ⎫

Topaz, greater horiz. axis ｜ ,, 08362 ｜ 0° ,, 100° ｜ ⎪

Topaz. vertical horiz. axis ｜ ,, 04723 ｜ 0° ,, 100° ｜ ⎬ Pfaff.

Tourmaline, longit. axis ｜ ,, 09369 ｜ 0° ,, 100° ｜ ⎪

Tourmaline, horiz. axis ｜ ,, 077321 ｜ 0° ,, 100° ｜ ⎪

Garnet ｜ ,, 08478 ｜ 0° ,, 100° ｜ ⎭

Glass tube ｜ ,, 083333 ｜ 0° ,, 100° ｜ Smeaton.

,, ,, ｜ ,, 08280 ｜ 0° ,, 100° ｜ Deluc.

,, rod ｜ ,, 086130 ｜ 0° ,, 100° ｜ ⎫

,, ｜ ,, 091827 ｜ 100° ,, 200° ｜ ⎬ Dulong and Petit.

,, ｜ ,, 101114 ｜ 200° ,, 300° ｜ ⎭

,, plate ｜ ,, 0890890 ｜ 0° ,, 100° ｜ ⎫

,, ,, crown ｜ ,, 087572 ｜ 0° ,, 100° ｜ ⎬ Lavoisier and Laplace.

,, ,, ,, ｜ ,, 089760 ｜ 0° ,, 100° ｜ ⎪

,, ,, ,, ｜ ,, 091751 ｜ 0° ,, 100° ｜ ⎭

,, white French ｜ ,, 08510 ｜ 0° ,, 100° ｜ …

,, tube ｜ ,, 09498 ｜ … ｜ Hagen.

,, soft Thuringian ｜ ,, 1195 ｜ … ｜ Weinhold.

Wedgewood ware ｜ ,, 08813 ｜ 16°·6 to 100° ｜ ⎫ Daniell.

,, ,, ｜ ,, 08983 ｜ 16°·6 ,, 350° ｜ ⎭

Bayeux porcelain ｜ ,, 165 ｜ 1000° ,, 1400° ｜ Deville and Troost.

Platiniridium, one-tenth iridium ｜ ,, 0884 ｜ 40° ｜ Fizeau.

Lead and tin, solder—2 lead, 1 tin ｜ ,, 2508 ｜ 0° to 100° ｜ Smeaton.

Lead and antimony ｜ ,, 2033 ｜ 16°·6 ,, 100° ｜ ⎫ Daniell.

Type metal ｜ ,, 1952 ｜ 16°·6 ,, 264° ｜ ⎭

Zinc and tin—8 zinc, 1 tin ｜ ,, 2692 ｜ 0° ,, 100° ｜ ⎫

Copper and tin—8 copper, 1 tin ｜ ,, 1817 ｜ 0° ,, 100° ｜ ⎬ Smeaton.

Speculum metal ｜ ,, 1933 ｜ 0° ,, 100° ｜ ⎭

Bronze, ¼ tin ｜ ,, 1844 ｜ 16°·6 to 100° ｜ ⎫

,, ,, ｜ ,, 2116 ｜ 16°·6 ,, 350° ｜ ⎬ Daniell.

,, ,, ｜ ,, 1737 ｜ 16°·6 ,, 957° ｜ ⎭

Brass, cast ｜ ,, 1875 ｜ 0° ,, 100° ｜ ⎫ Smeaton.

,, wire ｜ ,, 1930 ｜ 0° ,, 100° ｜ ⎭

,, ｜ ,, 1783 ｜ 0° ,, 100° ｜ Borda.

,, English ｜ ,, 1893 ｜ 0° ,, 100° ｜ ⎫ Roy.

,, ,, ｜ ,, 1895 ｜ 0° ,, 100° ｜ ⎭

,, ｜ ,, 1859 ｜ 40° ｜ ⎫ Fizeau.

Pewter ｜ ,, 2283 ｜ … ｜ ⎭

,, ｜ ,, 2033 ｜ 16°·6 to 100° ｜ ⎫ Daniell

,, ｜ ,, 1994 ｜ 16°·6 ,, 206° ｜ ⎭

Paraffin, Rangoon ｜ ·00027854 ｜ 40° ｜ ⎫ Fizeau.

Soft coal, Charleroi ｜ ·00002782 ｜ 40° ｜ ⎭

Ebonite ｜ ,, 770 ｜ 16°·7 to 25°·3 ｜ ⎫ Kohlrausch.

,, ｜ ,, 842 ｜ 25°·3 ,, 35°·4 ｜ ⎭

Deal wood ｜ Equal to Glass. ｜ … ｜ Roy.

訳注：行の名は順に、銀、タリウム、硫黄（シチリア産）、セレン（鋳たもの）、テルル（同）、鉛、鉄、鋼（焼きなましたもの）、同（フランスの鋳鋼・焼き入れしたもの）、同（フランスの鋳鋼・焼きなましたもの）、同（イギリスの鋳鋼・焼きなましたもの）、鋼（軟らかいもの）、鋳鉄、水素で還元して圧縮したコバルト、同じくニッケルである。「red by H.」は「reduced by hydrogen」の略と読める。「,,」は上の行と同じことを示す印で、数の列では先頭の「·0000」を、範囲の列では「to」を受ける（たとえば「,, 1910」は ·00001910）。典拠の列の ⎫⎬⎭ は、誌面で波括弧が複数の行をまとめて一つの典拠に掛けていることを示す。銀の二行めの範囲「100」に ° が無いのは誌面のとおり。Muschenbröck は誌面のとおり（ふつうの綴りは Musschenbroek）。鋼（軟らかいもの）の範囲は誌面で「…」（記載なし）。鋼（軟らかいもの）と鋳鉄の数「103」「112」など、Calvert, Johnson, and Lowe の行には桁が三つのものがあり（カドミウム 332、ビスマス 133、金 138、錫 273、アルミニウム 222）、ほかの行の四桁と違うが、誌面のとおりに置いた。表は p.583 の左段に続き、そこで見出しの行がもう一度組まれている（「Mean Expansion per degree.」と短い）。p.583 の行の名は順に、銅（スペリオル湖の自然銅・市販のもの）、ルテニウム・ロジウム（半ば溶かしたもの）、パラジウム（鍛えたもの）、白金、イリジウム、オスミウム、亜鉛（蒸留したもの）、カドミウム、マグネシウム・インジウム（鋳たもの）、ヒ素（昇華させたもの）、アンチモン・ビスマス（結晶の軸に沿って・軸に垂直に・平均）、金（焼きなましたもの・鋳たもの）、炭素（ダイヤモンド・黒鉛・ガス炭素・無煙炭）、錫、アルミニウム（市販のもの）、蛍石、ヨウ化銀（沈殿させて圧縮した円柱。長さの向き・横の向き・平均）、ヨウ化水銀、ヨウ化鉛、ヨウ化カドミウム、氷、赤鉄鉱（軸に沿って・軸に垂直に）、磁鉄鉱である。「(Crystal.)」は誌面で縦に組まれた「Crystal.」の字が三行を波括弧でまとめているのを、各行に添えて置いた。カドミウムの行の典拠「Calvert, Johnson. and Lowe.」のコンマが点になっているのは誌面のとおり。ダイヤモンドの一行めの範囲は誌面で潰れていて「−38°·8」と読んだ。赤鉄鉱の二行めの「Fe<sub>2</sub>O<sub>3</sub>.」の点も誌面のとおり。氷の値「·002941」は桁がほかと違うが、誌面のとおり。表は p.583 の右段にも続き、そこでも見出しの行が組まれ、木材（Deal wood）の行で終わる。右段の行の名は順に、酸化銅、酸化亜鉛（軸に沿って）・紅亜鉛鉱（軸に垂直に）、石英（軸に沿って・軸に垂直に）、黄鉄鉱、方鉛鉱、緑柱石（縦の軸・横の軸）、エメラルド（軸に沿って・軸に垂直に）、黄玉（小さいほうの横の軸・大きいほうの横の軸・縦の横の軸）、電気石（縦の軸・横の軸）、柘榴石、ガラス（管・棒・板・クラウン・フランスの白・管・チューリンゲンの軟らかいもの）、ウェッジウッドの焼き物、バイユーの磁器、白金イリジウム（イリジウム一割）、鉛と錫のはんだ（鉛 2・錫 1）、鉛とアンチモン、活字の合金、亜鉛と錫（亜鉛 8・錫 1）、銅と錫（銅 8・錫 1）、鏡の合金、青銅（錫 ¼）、真鍮（鋳たもの・針金・イギリス）、白目（しろめ）、パラフィン（ラングーン産）、軟らかい石炭（シャルルロワ産）、エボナイト、モミ・マツの板材（Deal wood）である。最後の行の数の列「Equal to Glass.」は「ガラスに等しい」。酸化銅と緑柱石とエメラルドの行の値の前の − と + は誌面のとおりで、負の膨張（縮み）を含む。「Topaz. vertical horiz. axis」「Quartz. SiO<sub>2</sub>」の点、「Wedgewood」の綴り（ふつうは Wedgwood）は誌面のとおり。Pewter の一行めの範囲は誌面で「…」。白いフランスのガラスの典拠は誌面で「…」。白目の二・三行めの典拠「Daniell」に点が無いのは誌面のとおり。Weinhold は誌面で「Weinhold」と読めるが n が潰れている。

### ¶158　p.584

> TABLE II.[注47]—*Cubical Expansions of Solids and Liquids.*
>
> Name. ｜ Mean Expansion per degree C. ｜ Range. ｜ Authority.
>
> Bromine ｜ ·001016027 ｜ − 7° ｜
>
> ,, ｜ ·001038186 ｜ 0° ｜ Pierre
>
> ,, ｜ ·001318677 ｜ +63° ｜
>
> Iodine, solid ｜ ·000235 ｜ ... ｜
>
> ,, upon fusion ｜ ·1682 ｜ ... ｜ Billet.
>
> ,, liquid ｜ ·000856 ｜ ... ｜
>
> Silver ｜ ·00005831 ｜ 0° to 100° ｜ Matthiessen.
>
> Sulphur, native ｜ ·000137 ｜ 0° ,, 13°·2 ｜
>
> ,, ｜ ·000223 ｜ 13°·2 ,, 50°·3 ｜
>
> ,, ｜ ·000259 ｜ 50°·3 ,, 78° ｜
>
> ,, ｜ ·000620 ｜ 78° ,, 96°·5 ｜ Kopp.
>
> ,, ｜ ·003097 ｜ 96°·5 ,, 109°·9 ｜
>
> ,, ｜ ·05002 ｜ In melting at 115°. ｜
>
> Lead ｜ ·000089 ｜ ... ｜
>
> ,, ｜ ·00008399 ｜ 0° to 100° ｜ Matthiessen.
>
> Iron ｜ ·0000355 ｜ 0° ,, 100° ｜ Dulong and Petit.
>
> ,, ｜ ·0000441 ｜ 0° ,, 300° ｜
>
> ,, ｜ ·000037 ｜ ... ｜ Kopp.
>
> Copper ｜ ·000055 ｜ 0° to 100° ｜ Playfair and Joule.
>
> ,, ｜ ·0000767 ｜ 0° ,, 100° ｜
>
> ,, ｜ ·000051 ｜ ... ｜ Kopp.
>
> ,, ｜ ·00004998 ｜ 0° ,, 100° ｜
>
> Palladium ｜ ·00003312 ｜ 0° ,, 100° ｜ Matthiessen.
>
> Platinum ｜ ·00002658 ｜ 0° ,, 100° ｜
>
> Zinc ｜ ·000089 ｜ ... ｜ Kopp.
>
> ,, ｜ ·00008928 ｜ 0° to 100° ｜ Matthiessen.
>
> Cadmium ｜ ·0000940 ｜ ... ｜ Kopp.
>
> Mercury ｜ ·00017905 ｜ 0° ｜
>
> ,, ｜ ·00017950 ｜ 10° ｜
>
> ,, ｜ ·00018001 ｜ 20° ｜
>
> ,, ｜ ·00018051 ｜ 30° ｜
>
> ,, ｜ ·00018102 ｜ 40° ｜
>
> ,, ｜ ·00018152 ｜ 50° ｜
>
> ,, ｜ ·00018203 ｜ 60° ｜
>
> ,, ｜ ·00018253 ｜ 70° ｜ Regnault.
>
> ,, ｜ ·00018304 ｜ 80° ｜
>
> ,, ｜ ·00018354 ｜ 90° ｜
>
> ,, ｜ ·00018405 ｜ 100° ｜
>
> ,, ｜ ·00018657 ｜ 150° ｜
>
> ,, ｜ ·00018909 ｜ 200° ｜
>
> ,, ｜ ·00019161 ｜ 250° ｜
>
> ,, ｜ ·00019413 ｜ 300° ｜
>
> ,, ｜ ·00019666 ｜ 350° ｜
>
> ,, ｜ ·0001812 ｜ 0° to 100° ｜ Matthiessen.
>
> Phosphorus ｜ ·000366 ｜ 8°·3 ,, 15°·8 ｜ Kopp.
>
> Name. ｜ Expansion per degree. ｜ Range. ｜ Authority.
>
> Antimony ｜ ·000033 ｜ ... ｜ Kopp.
>
> ,, ｜ ·00003167 ｜ 0° to 100° ｜ Matthiessen.
>
> Bismuth ｜ ·0000400 ｜ ... ｜ Kopp.
>
> Gold ｜ ·00004411 ｜ 0° to 100° ｜ Matthiessen.
>
> Diamond ｜ ·00000354 ｜ 40° ｜ Fizeau.
>
> Tin ｜ ·0000690 ｜ ... ｜ Kopp.
>
> Water, H<sub>2</sub>O ｜ − ·000034 ｜ 0° to 4° ｜ Weidner.
>
> ,, ｜ ·0002500 ｜ 4° ,, 50° ｜ Matthiessen.
>
> ,, ｜ ·0004496 ｜ 4° ,, 100° ｜
>
> Ice ｜ ·0001585 ｜ 0° ,, 1° ｜ Plücker and Geisler.
>
> Sulphur dioxide ｜ ·00202 ｜ 5° ,, 10° ｜ D’Andreéf.
>
> Carbon dioxide, liquid, CO<sub>2</sub> ｜ ·00475 ｜ −10° ,, 5° ｜
>
> ,, ,, ,, ｜ ·00492 ｜ − 5° ,, 0° ｜
>
> ,, ,, ,, ｜ ·00540 ｜ 0° ,, 5° ｜
>
> ,, ,, ,, ｜ ·00629 ｜ 5° ,, 10° ｜ D’Andreéf,
>
> ,, ,, ,, ｜ ·00789 ｜ 10° ,, 15° ｜
>
> ,, ,, ,, ｜ ·00975 ｜ 15° ,, 20° ｜
>
> ,, ,, ,, ｜ ·01277 ｜ 20° ,, 25° ｜
>
> ,, disulphide, CS<sub>2</sub> ｜ ·0011016 ｜ −50° ,, 0° ｜
>
> ,, ,, ,, ｜ ·00119625 ｜ 0° ,, 40° ｜ Muncke.
>
> ,, ,, ,, ｜ ·0012517 ｜ 0° ,, 70° ｜
>
> ,, ,, ,, ｜ ·0012366 ｜ 0° ,, 40° ｜
>
> ,, ,, ,, ｜ ·0013260 ｜ 0° ,, 80° ｜ Horn.
>
> ,, ,, ,, ｜ ·0014596 ｜ 0° ,, 120° ｜
>
> ,, ,, ,, ｜ ·0016608 ｜ 0° 180° ｜
>
> Copper oxide, CuO ｜ ·00000279 ｜ 40° ｜ Fizeau.
>
> Zinc, ZnO ｜ ·00001394 ｜ ｜
>
> Quartz, SiO<sub>2</sub> ｜ ·000040 ｜ ... ｜ Kopp.
>
> Emerald ｜ ·00000168 ｜ 40° ｜ Fizeau.
>
> Beryl ｜ ·00000105 ｜ 0° to 100° ｜
>
> Topaz ｜ ·00002137 ｜ 0° ,, 100° ｜
>
> Tourmaline ｜ ·00002181 ｜ 0° ,, 100° ｜ Pfaff.
>
> Garnet ｜ ·000025434 ｜ 0° ,, 100° ｜
>
> Analcime ｜ ·000027783 ｜ 0° ,, 100° ｜
>
> Idocrase ｜ ·00002700 ｜ 0° ,, 100° ｜ ......
>
> Zircon ｜ ·00002835 ｜ 0° ,, 100° ｜ ......
>
> Glass. white tube ｜ ·00002648 ｜ 0° ,, 100° ｜
>
> ,, ,, globule ｜ ·00002553 ｜ 0° ,, 100° ｜
>
> ,, green tube ｜ ·00002299 ｜ 0° ,, 100° ｜
>
> ,, ,, globule ｜ ·00002132 ｜ 0° ,, 100° ｜
>
> ,, Swedish tube ｜ ·00002363 ｜ 0° ,, 100° ｜
>
> ,, ,, globule ｜ ·00002426 ｜ 0° ,, 100° ｜
>
> ,, hard French tube ｜ ·00002142 ｜ 0° ,, 100° ｜ Regnault.
>
> ,, ,, ,, globule ｜ ·00002242 ｜ 0° ,, 100° ｜
>
> ,, crystal tube ｜ ·00002101 ｜ 0° ,, 100° ｜
>
> ,, ,, globule ｜ ·00002330 ｜ 0° ,, 100° ｜
>
> ,, globe ｜ ·00002326 ｜ 0° ,, 100° ｜
>
> ,, common tube ｜ ·00002579 ｜ 0° ,, 1° ｜

表 II[注47]　固体と液体の体膨張

名前 ｜ 1 摂氏の度あたりの平均の膨張 ｜ 範囲 ｜ 典拠

臭素 ｜ ·001016027 ｜ − 7° ｜

,, ｜ ·001038186 ｜ 0° ｜ Pierre

,, ｜ ·001318677 ｜ +63° ｜

ヨウ素、固体 ｜ ·000235 ｜ ... ｜

,, 融けるとき ｜ ·1682 ｜ ... ｜ Billet.

,, 液体 ｜ ·000856 ｜ ... ｜

銀 ｜ ·00005831 ｜ 0° to 100° ｜ Matthiessen.

硫黄、天然 ｜ ·000137 ｜ 0° ,, 13°·2 ｜

,, ｜ ·000223 ｜ 13°·2 ,, 50°·3 ｜

,, ｜ ·000259 ｜ 50°·3 ,, 78° ｜

,, ｜ ·000620 ｜ 78° ,, 96°·5 ｜ Kopp.

,, ｜ ·003097 ｜ 96°·5 ,, 109°·9 ｜

,, ｜ ·05002 ｜ 115° で融けるとき ｜

鉛 ｜ ·000089 ｜ ... ｜

,, ｜ ·00008399 ｜ 0° to 100° ｜ Matthiessen.

鉄 ｜ ·0000355 ｜ 0° ,, 100° ｜ Dulong and Petit.

,, ｜ ·0000441 ｜ 0° ,, 300° ｜

,, ｜ ·000037 ｜ ... ｜ Kopp.

銅 ｜ ·000055 ｜ 0° to 100° ｜ Playfair and Joule.

,, ｜ ·0000767 ｜ 0° ,, 100° ｜

,, ｜ ·000051 ｜ ... ｜ Kopp.

,, ｜ ·00004998 ｜ 0° ,, 100° ｜

パラジウム ｜ ·00003312 ｜ 0° ,, 100° ｜ Matthiessen.

白金 ｜ ·00002658 ｜ 0° ,, 100° ｜

亜鉛 ｜ ·000089 ｜ ... ｜ Kopp.

,, ｜ ·00008928 ｜ 0° to 100° ｜ Matthiessen.

カドミウム ｜ ·0000940 ｜ ... ｜ Kopp.

水銀 ｜ ·00017905 ｜ 0° ｜

,, ｜ ·00017950 ｜ 10° ｜

,, ｜ ·00018001 ｜ 20° ｜

,, ｜ ·00018051 ｜ 30° ｜

,, ｜ ·00018102 ｜ 40° ｜

,, ｜ ·00018152 ｜ 50° ｜

,, ｜ ·00018203 ｜ 60° ｜

,, ｜ ·00018253 ｜ 70° ｜ Regnault.

,, ｜ ·00018304 ｜ 80° ｜

,, ｜ ·00018354 ｜ 90° ｜

,, ｜ ·00018405 ｜ 100° ｜

,, ｜ ·00018657 ｜ 150° ｜

,, ｜ ·00018909 ｜ 200° ｜

,, ｜ ·00019161 ｜ 250° ｜

,, ｜ ·00019413 ｜ 300° ｜

,, ｜ ·00019666 ｜ 350° ｜

,, ｜ ·0001812 ｜ 0° to 100° ｜ Matthiessen.

リン ｜ ·000366 ｜ 8°·3 ,, 15°·8 ｜ Kopp.

名前 ｜ 1 度あたりの膨張 ｜ 範囲 ｜ 典拠

アンチモン ｜ ·000033 ｜ ... ｜ Kopp.

,, ｜ ·00003167 ｜ 0° to 100° ｜ Matthiessen.

ビスマス ｜ ·0000400 ｜ ... ｜ Kopp.

金 ｜ ·00004411 ｜ 0° to 100° ｜ Matthiessen.

ダイヤモンド ｜ ·00000354 ｜ 40° ｜ Fizeau.

スズ ｜ ·0000690 ｜ ... ｜ Kopp.

水、H<sub>2</sub>O ｜ − ·000034 ｜ 0° to 4° ｜ Weidner.

,, ｜ ·0002500 ｜ 4° ,, 50° ｜ Matthiessen.

,, ｜ ·0004496 ｜ 4° ,, 100° ｜

氷 ｜ ·0001585 ｜ 0° ,, 1° ｜ Plücker and Geisler.

二酸化硫黄 ｜ ·00202 ｜ 5° ,, 10° ｜ D’Andreéf.

二酸化炭素、液体、CO<sub>2</sub> ｜ ·00475 ｜ −10° ,, 5° ｜

,, ,, ,, ｜ ·00492 ｜ − 5° ,, 0° ｜

,, ,, ,, ｜ ·00540 ｜ 0° ,, 5° ｜

,, ,, ,, ｜ ·00629 ｜ 5° ,, 10° ｜ D’Andreéf,

,, ,, ,, ｜ ·00789 ｜ 10° ,, 15° ｜

,, ,, ,, ｜ ·00975 ｜ 15° ,, 20° ｜

,, ,, ,, ｜ ·01277 ｜ 20° ,, 25° ｜

二硫化炭素、CS<sub>2</sub> ｜ ·0011016 ｜ −50° ,, 0° ｜

,, ,, ,, ｜ ·00119625 ｜ 0° ,, 40° ｜ Muncke.

,, ,, ,, ｜ ·0012517 ｜ 0° ,, 70° ｜

,, ,, ,, ｜ ·0012366 ｜ 0° ,, 40° ｜

,, ,, ,, ｜ ·0013260 ｜ 0° ,, 80° ｜ Horn.

,, ,, ,, ｜ ·0014596 ｜ 0° ,, 120° ｜

,, ,, ,, ｜ ·0016608 ｜ 0° 180° ｜

酸化銅、CuO ｜ ·00000279 ｜ 40° ｜ Fizeau.

亜鉛、ZnO ｜ ·00001394 ｜ ｜

石英、SiO<sub>2</sub> ｜ ·000040 ｜ ... ｜ Kopp.

エメラルド ｜ ·00000168 ｜ 40° ｜ Fizeau.

緑柱石 ｜ ·00000105 ｜ 0° to 100° ｜

トパーズ ｜ ·00002137 ｜ 0° ,, 100° ｜

電気石 ｜ ·00002181 ｜ 0° ,, 100° ｜ Pfaff.

ざくろ石 ｜ ·000025434 ｜ 0° ,, 100° ｜

方沸石 ｜ ·000027783 ｜ 0° ,, 100° ｜

ベスブ石 ｜ ·00002700 ｜ 0° ,, 100° ｜ ......

ジルコン ｜ ·00002835 ｜ 0° ,, 100° ｜ ......

ガラス、白の管 ｜ ·00002648 ｜ 0° ,, 100° ｜

,, ,, 球 ｜ ·00002553 ｜ 0° ,, 100° ｜

,, 緑の管 ｜ ·00002299 ｜ 0° ,, 100° ｜

,, ,, 球 ｜ ·00002132 ｜ 0° ,, 100° ｜

,, スウェーデンの管 ｜ ·00002363 ｜ 0° ,, 100° ｜

,, ,, 球 ｜ ·00002426 ｜ 0° ,, 100° ｜

,, フランスの硬い管 ｜ ·00002142 ｜ 0° ,, 100° ｜ Regnault.

,, ,, ,, 球 ｜ ·00002242 ｜ 0° ,, 100° ｜

,, クリスタルの管 ｜ ·00002101 ｜ 0° ,, 100° ｜

,, ,, 球 ｜ ·00002330 ｜ 0° ,, 100° ｜

,, 球形の器 ｜ ·00002326 ｜ 0° ,, 100° ｜

,, ふつうの管 ｜ ·00002579 ｜ 0° ,, 1° ｜

訳注：誌面では表は左右二つに分かれて並び、右の半分にも見出しの行が繰り返される（右の見出しは「Expansion per degree.」で、左の「Mean Expansion per degree C.」と違う）。「,,」は上と同じの印で、誌面のとおり置く。典拠の欄は、誌面では中括弧で数行をまとめ、名をその括りの中ほどの行に一つだけ置く。ここでは名を誌面で印字された行に置いた。括りは次のとおり：Pierre は臭素の 3 行、Billet. はヨウ素の 3 行、Kopp.（硫黄）は硫黄の 6 行と鉛の 1 行目、Dulong and Petit. は鉄の 1・2 行目、Playfair and Joule. は銅の 1・2 行目、Matthiessen.（銅）は銅の 4 行目・パラジウム・白金、Regnault.（水銀）は水銀の 0° から 350° までの 16 行、Matthiessen.（水）は水の 2・3 行目、D’Andreéf,（二酸化炭素）は液体の二酸化炭素の 7 行、Muncke. と Horn. は二硫化炭素の 3 行と 4 行、40°（酸化銅と酸化亜鉛）は範囲の欄で 2 行をまとめる、Pfaff. は緑柱石から方沸石までの 5 行、Regnault.（ガラス）はガラスの 12 行。二酸化炭素の「·00629」「·00789」は誌面の活字が欠けて「·0υ629」「·00‾89」のように見え、前後の値の並びから読んだ。二酸化炭素の 1 行目の範囲「−10° ,, 5°」は誌面のとおり（次の行が「− 5°」から始まるので「−5°」の負号が落ちたものと見える）。二硫化炭素の最後の行の範囲「0° 180°」は誌面のとおりで、間の「,,」が無い。ガラスの最後の行の範囲「0° ,, 1°」は誌面のとおり（ほかの行に合わせれば「100°」と見える）。「Glass. white tube」のピリオド、「D’Andreéf」の綴り、二酸化炭素の典拠の後のコンマは誌面のとおり。人名の典拠は原綴りのまま置いた（ピエール Pierre、ビエ Billet、マティーセン Matthiessen、コップ Kopp、デュロンとプティ Dulong and Petit、プレイフェアとジュール Playfair and Joule、ルニョー Regnault、フィゾー Fizeau、ヴァイドナー Weidner、プリュッカーとガイスラー Plücker and Geisler、ムンケ Muncke、ホルン Horn、プファフ Pfaff）。「Zinc, ZnO」は誌面のとおりで、名は「亜鉛」だが式は酸化物（上の行に合わせれば「Zinc oxide」）なので、訳も字のとおり「亜鉛、ZnO」と置いた。「globule」は小さな球の形のガラス器、「globe」はそれより大きな球の器と読んで「球」「球形の器」とした。

### ¶159　p.584

> TABLE III.—*Expansions of Liquids.* Pierre, having measured the expansions of many different liquids, embodies the results in the empirical formula δ<sub><i>t</i></sub> = <i>at</i> + <i>bt</i><sup>2</sup> + <i>ct</i><sup>3</sup> where δ<sub><i>t</i></sub> represents the expansion of unit volume from 0° to <i>t</i>° cent., and <i>a</i>, <i>b</i>, <i>c</i> have the values given in the Table for the differen liquids specified. The substances and formulæ in quotation marks are quoted from Dixon’s *Heat*, Dublin, 1849.

表 III　液体の膨張。ピエール（Pierre）は、多くの異なる液体の膨張を測り、その結果を経験式 δ<sub><i>t</i></sub> = <i>at</i> + <i>bt</i><sup>2</sup> + <i>ct</i><sup>3</sup> にまとめた。ここで δ<sub><i>t</i></sub> は、単位の体積が 0° から摂氏 <i>t</i>° までに膨張する量を表し、<i>a</i>、<i>b</i>、<i>c</i> は、挙げたそれぞれの液体について表に示す値をとる。引用符の付いた物質と化学式は、ディクソン（Dixon）『熱』（*Heat*、ダブリン、1849 年）から引いたものである。

訳注：「differen」は誌面のとおりで、行末の「t」が落ちている（「different」）。表の題は中央に立つ見出しだが、すぐ下の説明の段と一つにした。

### ¶160　p.584

> ｜ Name of Liquid. ｜ Atomic Constitution. ｜ Temperature of Boiling Point. ｜ Observed Pressure of Boiling Point. ｜ Value of Coeff. <i>a</i>. ｜ Value of Coeff. <i>b</i>. ｜ Value of Coeff. <i>c</i>.
>
> ｜ ｜ ｜ ｜ mms. ｜ ｜ ｜
>
> 1 ｜ Oxide of ethyl ｜ (C<sub>2</sub>H<sub>5</sub>)<sub>2</sub>O ｜ 35°·5 ｜ 0·7558 ｜ 0·001 513 ｜ 0·000 002 36 ｜ 0·000 000 040 0
>
> 2 ｜ Ethylic alcohol ｜ C<sub>2</sub>H<sub>5</sub>HO ｜ 78°·3 ｜ 0·7580 ｜ 0·001 049 ｜ 0·000 001 75 ｜ 0·000 000 001 3
>
> 3 ｜ Methylic alcohol ｜ CH<sub>3</sub>HO ｜ 66°·3 ｜ 0·7590 ｜ 0·001 186 ｜ 0·000 001 56 ｜ 0·000 000 009 1
>
> 4 ｜ Amylic alcohol ｜ C<sub>5</sub>H<sub>11</sub>HO ｜ 131°·8 ｜ 0·7513 ｜ 0·000 890 ｜ 0·000 000 66 ｜ 0·000 000 011 8<sup>1</sup>
>
> ｜ ｜ ｜ ｜ ｜ 0·000 899 ｜ 0·000 000 69 ｜ 0·000 000 010 1<sup>2</sup>
>
> 5 ｜ Chloride of ethyl ｜ C<sub>2</sub>H<sub>5</sub>Cl ｜ 11°·0 ｜ 0·7580 ｜ 0·001 575 ｜ 0·000 002 81 ｜ 0·000 000 015 7
>
> 6 ｜ Bromide of ethyl ｜ C<sub>2</sub>H<sub>5</sub>Br ｜ 40°·7 ｜ 0·7571 ｜ 0·001 338 ｜ 0·000 001 50 ｜ 0·000 000 016 9
>
> 7 ｜ Iodide of ethyl ｜ C<sub>2</sub>H<sub>5</sub>I ｜ 70°·0 ｜ 0·7517 ｜ 0·001 142 ｜ 0·000 001 96 ｜ 0·000 000 006 2
>
> 8 ｜ Bromide of methyl ｜ CH<sub>3</sub>Br ｜ 13°·0 ｜ 0·7590 ｜ 0·001 415 ｜ 0·000 003 32 ｜ 0·000 000 113 8
>
> 9 ｜ Iodide of methyl ｜ CH<sub>3</sub>I ｜ 43°·8 ｜ 0·7502 ｜ 0·001 200 ｜ 0·000 002 16 ｜ 0·000 000 010 1
>
> 10 ｜ Formiate of ethyl ｜ C<sub>2</sub>H<sub>5</sub>CHO<sub>2</sub> ｜ 52°·9 ｜ 0·7520 ｜ 0·001 325 ｜ 0·000 002 86 ｜ 0·000 000 006 6
>
> 11 ｜ Acetate of ethyl ｜ C<sub>2</sub>H<sub>5</sub>C<sub>2</sub>H<sub>3</sub>O<sub>2</sub> ｜ 74°·1 ｜ 0·7665 ｜ 0·001 258 ｜ 0·000 002 96 ｜ 0·000 000 001 5
>
> 12 ｜ Butyrate of ethyl ｜ C<sub>2</sub>H<sub>5</sub>C<sub>4</sub>H<sub>7</sub>O<sub>2</sub> ｜ 119°·0 ｜ 0·7465 ｜ 0·001 203 ｜ 0·000 000 07 ｜ 0·000 000 022 6<sup>3</sup>
>
> ｜ ｜ ｜ ｜ ｜ 0·000 633 ｜ 0·000 012 76 ｜ 0·000 000 052 1<sup>4</sup>
>
> 13 ｜ Acetate of methyl ｜ CH<sub>3</sub>C<sub>2</sub>H<sub>3</sub>O<sub>2</sub> ｜ 59 ·5 ｜ 0·7612 ｜ 0·001 296 ｜ 0·000 002 91 ｜ 0·000 000 004 3
>
> 14 ｜ Butyrate of methyl ｜ CH<sub>3</sub>C<sub>4</sub>H<sub>7</sub>O<sub>2</sub> ｜ 102°·1 ｜ 0·7439 ｜ 0·001 240 ｜ 0·000 000 63 ｜ 0·000 000 013 1
>
> 15 ｜ Terchloride of phosphorus ｜ PCl<sub>3</sub> ｜ 78°·3 ｜ 0·7515 ｜ 0·001 129 ｜ 0·000 000 87 ｜ 0·000 017 923 6
>
> 16 ｜ Terbromide of phosphorus ｜ PBr<sub>3</sub> ｜ 175°·3 ｜ 0·7602 ｜ 0·000 847 ｜ 0·000 000 44 ｜ 0·000 000 002 5<sup>5</sup>
>
> ｜ ｜ ｜ ｜ ｜ 0·000 824 ｜ 0·000 000 91 ｜ 0·000 000 000 0<sup>6</sup>
>
> 17 ｜ Terchloride of arsenic ｜ AsCl<sub>3</sub> ｜ 133°·8 ｜ 0·7569 ｜ 0·000 979 ｜ 0·000 000 97 ｜ 0·000 000 001 8
>
> 18 ｜ Bichloride of tin ｜ SnCl<sub>2</sub> ｜ 115°·4 ｜ 0·7531 ｜ 0·001 133 ｜ 0·000 000 91 ｜ 0·000 000 007 6
>
> 19 ｜ Tetrachloride of titanium ｜ TiCl<sub>4</sub> ｜ 136°·0 ｜ 0·7623 ｜ 0·000 943 ｜ 0·000 001 35 ｜ 0·000 000 000 9
>
> 20 ｜ “ Terchloride of silicon ” ｜ “ SiCl<sub>3</sub>” ｜ 59°·0 ｜ 0·7601 ｜ 0·001 294 ｜ 0·000 002 18 ｜ 0·000 000 040 9
>
> 21 ｜ “ Terbromide of silicon ” ｜ “ SiBr<sub>3</sub>” ｜ 153°·4 ｜ 0·7625 ｜ 0·000 953 ｜ 0·000 000 76 ｜ 0·000 000 000 3
>
> 22 ｜ Bichloride of ethylene<sup>7</sup> ｜ C<sub>2</sub>H<sub>4</sub>Cl<sub>2</sub> ｜ 84°·9 ｜ 0·7619 ｜ 0·001 119 ｜ 0·000 001 05 ｜ 0·000 000 010 3
>
> 23 ｜ Bibromide of ethylene ｜ C<sub>2</sub>H<sub>4</sub>Br<sub>2</sub> ｜ 132°·6 ｜ 0·7569 ｜ 0·000 953 ｜ 0·000 001 32 ｜ 0·000 000 001 1<sup>8</sup>
>
> ｜ ｜ ｜ ｜ ｜ 0·001 017 ｜ 0·000 000 10 ｜ 0·000 000 008 8<sup>9</sup>
>
> 24 ｜ Bromine ｜ Br ｜ 63°·0 ｜ 0·7600 ｜ 0·001 038 ｜ 0·000 001 71 ｜ 0·000 000 005 4
>
> 25 ｜ Bisulphide of carbon ｜ CS<sub>2</sub> ｜ 47°·9 ｜ 0·7558 ｜ 0·001 140 ｜ 0·000 001 37 ｜ 0·000 000 019 1
>
> <sup>1</sup> From 15° to 80°. <sup>2</sup> From 80° to 131°·8. <sup>3</sup> From 13° to 90°. <sup>4</sup> From 90° to 118°. <sup>5</sup> From 0° to 100°. <sup>6</sup> From 100° to 175°·3. <sup>7</sup> For this liquid <i>t</i> is counted from 20°.09, its point of congelation. <sup>8</sup> From 20°·09 to 100°·16. <sup>9</sup> From 100°·16 to 132°·6.

｜ 液体の名 ｜ 原子の組成 ｜ 沸点の温度 ｜ 沸点で観測した圧力 ｜ 係数 <i>a</i> の値 ｜ 係数 <i>b</i> の値 ｜ 係数 <i>c</i> の値

｜ ｜ ｜ ｜ mms. ｜ ｜ ｜

1 ｜ エチルの酸化物 ｜ (C<sub>2</sub>H<sub>5</sub>)<sub>2</sub>O ｜ 35°·5 ｜ 0·7558 ｜ 0·001 513 ｜ 0·000 002 36 ｜ 0·000 000 040 0

2 ｜ エチルアルコール ｜ C<sub>2</sub>H<sub>5</sub>HO ｜ 78°·3 ｜ 0·7580 ｜ 0·001 049 ｜ 0·000 001 75 ｜ 0·000 000 001 3

3 ｜ メチルアルコール ｜ CH<sub>3</sub>HO ｜ 66°·3 ｜ 0·7590 ｜ 0·001 186 ｜ 0·000 001 56 ｜ 0·000 000 009 1

4 ｜ アミルアルコール ｜ C<sub>5</sub>H<sub>11</sub>HO ｜ 131°·8 ｜ 0·7513 ｜ 0·000 890 ｜ 0·000 000 66 ｜ 0·000 000 011 8<sup>1</sup>

｜ ｜ ｜ ｜ ｜ 0·000 899 ｜ 0·000 000 69 ｜ 0·000 000 010 1<sup>2</sup>

5 ｜ エチルの塩化物 ｜ C<sub>2</sub>H<sub>5</sub>Cl ｜ 11°·0 ｜ 0·7580 ｜ 0·001 575 ｜ 0·000 002 81 ｜ 0·000 000 015 7

6 ｜ エチルの臭化物 ｜ C<sub>2</sub>H<sub>5</sub>Br ｜ 40°·7 ｜ 0·7571 ｜ 0·001 338 ｜ 0·000 001 50 ｜ 0·000 000 016 9

7 ｜ エチルのヨウ化物 ｜ C<sub>2</sub>H<sub>5</sub>I ｜ 70°·0 ｜ 0·7517 ｜ 0·001 142 ｜ 0·000 001 96 ｜ 0·000 000 006 2

8 ｜ メチルの臭化物 ｜ CH<sub>3</sub>Br ｜ 13°·0 ｜ 0·7590 ｜ 0·001 415 ｜ 0·000 003 32 ｜ 0·000 000 113 8

9 ｜ メチルのヨウ化物 ｜ CH<sub>3</sub>I ｜ 43°·8 ｜ 0·7502 ｜ 0·001 200 ｜ 0·000 002 16 ｜ 0·000 000 010 1

10 ｜ ギ酸エチル ｜ C<sub>2</sub>H<sub>5</sub>CHO<sub>2</sub> ｜ 52°·9 ｜ 0·7520 ｜ 0·001 325 ｜ 0·000 002 86 ｜ 0·000 000 006 6

11 ｜ 酢酸エチル ｜ C<sub>2</sub>H<sub>5</sub>C<sub>2</sub>H<sub>3</sub>O<sub>2</sub> ｜ 74°·1 ｜ 0·7665 ｜ 0·001 258 ｜ 0·000 002 96 ｜ 0·000 000 001 5

12 ｜ 酪酸エチル ｜ C<sub>2</sub>H<sub>5</sub>C<sub>4</sub>H<sub>7</sub>O<sub>2</sub> ｜ 119°·0 ｜ 0·7465 ｜ 0·001 203 ｜ 0·000 000 07 ｜ 0·000 000 022 6<sup>3</sup>

｜ ｜ ｜ ｜ ｜ 0·000 633 ｜ 0·000 012 76 ｜ 0·000 000 052 1<sup>4</sup>

13 ｜ 酢酸メチル ｜ CH<sub>3</sub>C<sub>2</sub>H<sub>3</sub>O<sub>2</sub> ｜ 59 ·5 ｜ 0·7612 ｜ 0·001 296 ｜ 0·000 002 91 ｜ 0·000 000 004 3

14 ｜ 酪酸メチル ｜ CH<sub>3</sub>C<sub>4</sub>H<sub>7</sub>O<sub>2</sub> ｜ 102°·1 ｜ 0·7439 ｜ 0·001 240 ｜ 0·000 000 63 ｜ 0·000 000 013 1

15 ｜ 三塩化リン ｜ PCl<sub>3</sub> ｜ 78°·3 ｜ 0·7515 ｜ 0·001 129 ｜ 0·000 000 87 ｜ 0·000 017 923 6

16 ｜ 三臭化リン ｜ PBr<sub>3</sub> ｜ 175°·3 ｜ 0·7602 ｜ 0·000 847 ｜ 0·000 000 44 ｜ 0·000 000 002 5<sup>5</sup>

｜ ｜ ｜ ｜ ｜ 0·000 824 ｜ 0·000 000 91 ｜ 0·000 000 000 0<sup>6</sup>

17 ｜ 三塩化ヒ素 ｜ AsCl<sub>3</sub> ｜ 133°·8 ｜ 0·7569 ｜ 0·000 979 ｜ 0·000 000 97 ｜ 0·000 000 001 8

18 ｜ 二塩化スズ ｜ SnCl<sub>2</sub> ｜ 115°·4 ｜ 0·7531 ｜ 0·001 133 ｜ 0·000 000 91 ｜ 0·000 000 007 6

19 ｜ 四塩化チタン ｜ TiCl<sub>4</sub> ｜ 136°·0 ｜ 0·7623 ｜ 0·000 943 ｜ 0·000 001 35 ｜ 0·000 000 000 9

20 ｜ 「三塩化ケイ素」 ｜ 「SiCl<sub>3</sub>」 ｜ 59°·0 ｜ 0·7601 ｜ 0·001 294 ｜ 0·000 002 18 ｜ 0·000 000 040 9

21 ｜ 「三臭化ケイ素」 ｜ 「SiBr<sub>3</sub>」 ｜ 153°·4 ｜ 0·7625 ｜ 0·000 953 ｜ 0·000 000 76 ｜ 0·000 000 000 3

22 ｜ 二塩化エチレン<sup>7</sup> ｜ C<sub>2</sub>H<sub>4</sub>Cl<sub>2</sub> ｜ 84°·9 ｜ 0·7619 ｜ 0·001 119 ｜ 0·000 001 05 ｜ 0·000 000 010 3

23 ｜ 二臭化エチレン ｜ C<sub>2</sub>H<sub>4</sub>Br<sub>2</sub> ｜ 132°·6 ｜ 0·7569 ｜ 0·000 953 ｜ 0·000 001 32 ｜ 0·000 000 001 1<sup>8</sup>

｜ ｜ ｜ ｜ ｜ 0·001 017 ｜ 0·000 000 10 ｜ 0·000 000 008 8<sup>9</sup>

24 ｜ 臭素 ｜ Br ｜ 63°·0 ｜ 0·7600 ｜ 0·001 038 ｜ 0·000 001 71 ｜ 0·000 000 005 4

25 ｜ 二硫化炭素 ｜ CS<sub>2</sub> ｜ 47°·9 ｜ 0·7558 ｜ 0·001 140 ｜ 0·000 001 37 ｜ 0·000 000 019 1

<sup>1</sup> 15° から 80° まで。<sup>2</sup> 80° から 131°·8 まで。<sup>3</sup> 13° から 90° まで。<sup>4</sup> 90° から 118° まで。<sup>5</sup> 0° から 100° まで。<sup>6</sup> 100° から 175°·3 まで。<sup>7</sup> この液体では、<i>t</i> を、その凝固点である 20°.09 から数える。<sup>8</sup> 20°·09 から 100°·16 まで。<sup>9</sup> 100°·16 から 132°·6 まで。

訳注：表の下の 1〜9 の注は、誌面では表のすぐ下に二行で組まれた表の注で、ここでは表の段の終わりに置いた。番号 4・12・16・23 の液体は、係数を温度の範囲ごとに二組持ち、係数 <i>a</i> の欄で中括弧で二行をまとめる。見出し「Value of Coeff. <i>a</i>.」のあとに小さな点のような印があるが、注の印と対応するものが無く、汚れとも見える。番号 13 の沸点「59 ·5」は誌面のとおりで、度の記号が落ちている。番号 15 の係数 <i>c</i>「0·000 017 923 6」、注 7 の「20°.09」（ほかの所は「20°·09」）、注 4 の「118°」の度の記号が欠けて見えることは誌面のとおり。注 6 の番号は、誌面では活字が欠けて「°」のように見える。「mms.」は圧力の単位の行で、誌面では「Observed Pressure of Boiling Point.」の欄の頭にある（誌面のとおり。値は 0·75 ほどの数で、ミリメートルでなくメートルで書いた数に見える）。物質名は今の呼び方に寄せて訳し、「Oxide of ethyl」は字のとおり「エチルの酸化物」とした。「Bichloride of tin」（SnCl<sub>2</sub>）・「Terchloride of silicon」（SiCl<sub>3</sub>）なども、名と式は誌面のとおり置き、訳は字のとおり「二塩化スズ」「三塩化ケイ素」とした。「Oxide of ethyl」は今の名でジエチルエーテルに当たる。番号 18・20・21 は、沸点（115°·4・59°·0・153°·4）から、今の名で四塩化スズ（SnCl<sub>4</sub>）・四塩化ケイ素（SiCl<sub>4</sub>）・四臭化ケイ素（SiBr<sub>4</sub>）に当たり、誌面の式は当時の書き方による。

### ¶161　p.585

> TABLE IV.—*Density of Water.*
>
> Temp. ｜ Density. ｜ Temp. ｜ Density. ｜ Temp. ｜ Density.
>
> 0° ｜ ·999884 ｜ 13° ｜ ·999443 ｜ 35° ｜ ·99469
>
> 1 ｜ ·999941 ｜ 14 ｜ ·999312 ｜ 40 ｜ ·99236
>
> 2 ｜ ·999982 ｜ 15 ｜ ·999173 ｜ 45 ｜ ·99038
>
> 3 ｜ 1·000004 ｜ 16 ｜ ·999015 ｜ 50 ｜ ·98821
>
> 4 ｜ 1·000013 ｜ 17 ｜ ·998854 ｜ 55 ｜ ·98583
>
> 5 ｜ 1·000003 ｜ 18 ｜ ·998667 ｜ 60 ｜ ·98339
>
> 6 ｜ ·999983 ｜ 19 ｜ ·998473 ｜ 65 ｜ ·98075
>
> 7 ｜ ·999946 ｜ 20 ｜ ·998272 ｜ 70 ｜ ·97795
>
> 8 ｜ ·999899 ｜ 22 ｜ ·997839 ｜ 75 ｜ ·97499
>
> 9 ｜ ·999837 ｜ 24 ｜ ·997380 ｜ 80 ｜ ·97195
>
> 10 ｜ ·999760 ｜ 26 ｜ ·996879 ｜ 85 ｜ ·96880
>
> 11 ｜ ·999668 ｜ 28 ｜ ·996344 ｜ 90 ｜ ·96557
>
> 12 ｜ ·999562 ｜ 30 ｜ ·995778 ｜ 100 ｜ ·95866

表 IV　水の密度

温度 ｜ 密度 ｜ 温度 ｜ 密度 ｜ 温度 ｜ 密度

0° ｜ ·999884 ｜ 13° ｜ ·999443 ｜ 35° ｜ ·99469

1 ｜ ·999941 ｜ 14 ｜ ·999312 ｜ 40 ｜ ·99236

2 ｜ ·999982 ｜ 15 ｜ ·999173 ｜ 45 ｜ ·99038

3 ｜ 1·000004 ｜ 16 ｜ ·999015 ｜ 50 ｜ ·98821

4 ｜ 1·000013 ｜ 17 ｜ ·998854 ｜ 55 ｜ ·98583

5 ｜ 1·000003 ｜ 18 ｜ ·998667 ｜ 60 ｜ ·98339

6 ｜ ·999983 ｜ 19 ｜ ·998473 ｜ 65 ｜ ·98075

7 ｜ ·999946 ｜ 20 ｜ ·998272 ｜ 70 ｜ ·97795

8 ｜ ·999899 ｜ 22 ｜ ·997839 ｜ 75 ｜ ·97499

9 ｜ ·999837 ｜ 24 ｜ ·997380 ｜ 80 ｜ ·97195

10 ｜ ·999760 ｜ 26 ｜ ·996879 ｜ 85 ｜ ·96880

11 ｜ ·999668 ｜ 28 ｜ ·996344 ｜ 90 ｜ ·96557

12 ｜ ·999562 ｜ 30 ｜ ·995778 ｜ 100 ｜ ·95866

訳注：誌面では温度と密度の組が三つ横に並ぶ。ここでは一行に三組を左から順に置いた。

### ¶162　p.585

> TABLE V.—*Steam Pressures (in Centimetres of Mercury).*
>
> Water. ｜ ｜ Mercury. ｜ ｜ Sulphur. ｜
>
> Temp. ｜ Pressure. ｜ Temp. ｜ Pressure. ｜ Temp. ｜ Pressure.
>
> − 32° ｜ 0·03 ｜ 0° ｜ ·002 ｜ 390° ｜ 27·23
>
> − 30 ｜ 0·04 ｜ 10 ｜ ·003 ｜ 400 ｜ 32·90
>
> − 25 ｜ 0·06 ｜ 20 ｜ ·004 ｜ 410 ｜ 39·52
>
> − 20 ｜ 0·09 ｜ 30 ｜ ·005 ｜ 420 ｜ 47·21
>
> − 15 ｜ 0·14 ｜ 40 ｜ ·008 ｜ 430 ｜ 56·10
>
> − 10 ｜ 0·21 ｜ 50 ｜ ·011 ｜ 440 ｜ 66·31
>
> − 5 ｜ 0·31 ｜ 60 ｜ ·016 ｜ 450 ｜ 77·99
>
> 0 ｜ 0·46 ｜ 70 ｜ ·024 ｜ 460 ｜ 91·27
>
> 5 ｜ 0·65 ｜ 80 ｜ ·035 ｜ 470 ｜ 106·32
>
> 10 ｜ 0·92 ｜ 90 ｜ ·051 ｜ 480 ｜ 123·27
>
> 15 ｜ 1·27 ｜ 100 ｜ ·075 ｜ 490 ｜ 142·29
>
> 20 ｜ 1·74 ｜ 110 ｜ ·107 ｜ 500 ｜ 163·53
>
> 25 ｜ 2·35 ｜ 120 ｜ ·153 ｜ 510 ｜ 187·16
>
> 30 ｜ 3·15 ｜ 130 ｜ ·218 ｜ 520 ｜ 213·33
>
> 35 ｜ 4·18 ｜ 140 ｜ ·306 ｜ 530 ｜ 242·20
>
> 40 ｜ 5·49 ｜ 150 ｜ ·427 ｜ 540 ｜ 273·92
>
> 45 ｜ 7·14 ｜ 160 ｜ ·590 ｜ 550 ｜ 308·65
>
> Water. ｜ ｜ Mercury. ｜ ｜ Sulphur. ｜
>
> Temp. ｜ Pressure. ｜ Temp. ｜ Pressure. ｜ Temp. ｜ Pressure.
>
> 50° ｜ 9·20 ｜ 170° ｜ ·809 ｜ 560° ｜ 346·53
>
> 55 ｜ 11·75 ｜ 180 ｜ 1·100 ｜ 570 ｜ 387·71
>
> 60 ｜ 14·88 ｜ 190 ｜ 1·48
>
> 65 ｜ 18·69 ｜ 200 ｜ 1·99
>
> 70 ｜ 23·31 ｜ 210 ｜ 2·63
>
> 75 ｜ 28·85 ｜ 220 ｜ 3·47
>
> 80 ｜ 35·46 ｜ 230 ｜ 4·53
>
> 85 ｜ 43·30 ｜ 240 ｜ 5·88
>
> 90 ｜ 52·54 ｜ 250 ｜ 7·57
>
> 95 ｜ 63·38 ｜ 260 ｜ 9·67
>
> 100 ｜ 76·00 ｜ 270 ｜ 12·30
>
> 105 ｜ 90·64 ｜ 280 ｜ 15·52
>
> 110 ｜ 107·54 ｜ 290 ｜ 19·45
>
> 115 ｜ 126·94 ｜ 300 ｜ 24·22
>
> 120 ｜ 149·13 ｜ 310 ｜ 29·97
>
> 125 ｜ 174·39 ｜ 320 ｜ 36·87
>
> 130 ｜ 203·03 ｜ 330 ｜ 45·09
>
> 135 ｜ 235·37 ｜ 340 ｜ 54·83
>
> 140 ｜ 271·76 ｜ 350 ｜ 66·32
>
> 145 ｜ 312·55 ｜ 360 ｜ 79·77
>
> 150 ｜ 358·12 ｜ 370 ｜ 95·46
>
> 155 ｜ 408·86 ｜ 380 ｜ 113·96
>
> 160 ｜ 465·16 ｜ 390 ｜ 134·67
>
> 165 ｜ 527·45 ｜ 400 ｜ 158·80
>
> 170 ｜ 596·17 ｜ ·410 ｜ 186·37
>
> 175 ｜ 671·75 ｜ 420 ｜ 217·75
>
> 180 ｜ 754·64 ｜ 430 ｜ 253·30
>
> 185 ｜ 845·32 ｜ 440 ｜ 293·40
>
> 190 ｜ 944·27 ｜ 450 ｜ 338·44
>
> 195 ｜ 1051·96 ｜ 460 ｜ 388·81
>
> 200 ｜ 1168·90 ｜ 470 ｜ 444·94
>
> 205 ｜ 1295·57 ｜ 480 ｜ 507·24
>
> 210 ｜ 1432·48 ｜ 490 ｜ 576·13
>
> 215 ｜ 1580·13 ｜ 500 ｜ 652·03
>
> 220 ｜ 1739·04 ｜ 510 ｜ 725·34
>
> 225 ｜ 1909·70 ｜ 520 ｜ 826·50
>
> 230 ｜ 2092·64

表 V　蒸気の圧力（水銀柱のセンチメートルで）

水 ｜ ｜ 水銀 ｜ ｜ 硫黄 ｜

温度 ｜ 圧力 ｜ 温度 ｜ 圧力 ｜ 温度 ｜ 圧力

− 32° ｜ 0·03 ｜ 0° ｜ ·002 ｜ 390° ｜ 27·23

− 30 ｜ 0·04 ｜ 10 ｜ ·003 ｜ 400 ｜ 32·90

− 25 ｜ 0·06 ｜ 20 ｜ ·004 ｜ 410 ｜ 39·52

− 20 ｜ 0·09 ｜ 30 ｜ ·005 ｜ 420 ｜ 47·21

− 15 ｜ 0·14 ｜ 40 ｜ ·008 ｜ 430 ｜ 56·10

− 10 ｜ 0·21 ｜ 50 ｜ ·011 ｜ 440 ｜ 66·31

− 5 ｜ 0·31 ｜ 60 ｜ ·016 ｜ 450 ｜ 77·99

0 ｜ 0·46 ｜ 70 ｜ ·024 ｜ 460 ｜ 91·27

5 ｜ 0·65 ｜ 80 ｜ ·035 ｜ 470 ｜ 106·32

10 ｜ 0·92 ｜ 90 ｜ ·051 ｜ 480 ｜ 123·27

15 ｜ 1·27 ｜ 100 ｜ ·075 ｜ 490 ｜ 142·29

20 ｜ 1·74 ｜ 110 ｜ ·107 ｜ 500 ｜ 163·53

25 ｜ 2·35 ｜ 120 ｜ ·153 ｜ 510 ｜ 187·16

30 ｜ 3·15 ｜ 130 ｜ ·218 ｜ 520 ｜ 213·33

35 ｜ 4·18 ｜ 140 ｜ ·306 ｜ 530 ｜ 242·20

40 ｜ 5·49 ｜ 150 ｜ ·427 ｜ 540 ｜ 273·92

45 ｜ 7·14 ｜ 160 ｜ ·590 ｜ 550 ｜ 308·65

水 ｜ ｜ 水銀 ｜ ｜ 硫黄 ｜

温度 ｜ 圧力 ｜ 温度 ｜ 圧力 ｜ 温度 ｜ 圧力

50° ｜ 9·20 ｜ 170° ｜ ·809 ｜ 560° ｜ 346·53

55 ｜ 11·75 ｜ 180 ｜ 1·100 ｜ 570 ｜ 387·71

60 ｜ 14·88 ｜ 190 ｜ 1·48

65 ｜ 18·69 ｜ 200 ｜ 1·99

70 ｜ 23·31 ｜ 210 ｜ 2·63

75 ｜ 28·85 ｜ 220 ｜ 3·47

80 ｜ 35·46 ｜ 230 ｜ 4·53

85 ｜ 43·30 ｜ 240 ｜ 5·88

90 ｜ 52·54 ｜ 250 ｜ 7·57

95 ｜ 63·38 ｜ 260 ｜ 9·67

100 ｜ 76·00 ｜ 270 ｜ 12·30

105 ｜ 90·64 ｜ 280 ｜ 15·52

110 ｜ 107·54 ｜ 290 ｜ 19·45

115 ｜ 126·94 ｜ 300 ｜ 24·22

120 ｜ 149·13 ｜ 310 ｜ 29·97

125 ｜ 174·39 ｜ 320 ｜ 36·87

130 ｜ 203·03 ｜ 330 ｜ 45·09

135 ｜ 235·37 ｜ 340 ｜ 54·83

140 ｜ 271·76 ｜ 350 ｜ 66·32

145 ｜ 312·55 ｜ 360 ｜ 79·77

150 ｜ 358·12 ｜ 370 ｜ 95·46

155 ｜ 408·86 ｜ 380 ｜ 113·96

160 ｜ 465·16 ｜ 390 ｜ 134·67

165 ｜ 527·45 ｜ 400 ｜ 158·80

170 ｜ 596·17 ｜ ·410 ｜ 186·37

175 ｜ 671·75 ｜ 420 ｜ 217·75

180 ｜ 754·64 ｜ 430 ｜ 253·30

185 ｜ 845·32 ｜ 440 ｜ 293·40

190 ｜ 944·27 ｜ 450 ｜ 338·44

195 ｜ 1051·96 ｜ 460 ｜ 388·81

200 ｜ 1168·90 ｜ 470 ｜ 444·94

205 ｜ 1295·57 ｜ 480 ｜ 507·24

210 ｜ 1432·48 ｜ 490 ｜ 576·13

215 ｜ 1580·13 ｜ 500 ｜ 652·03

220 ｜ 1739·04 ｜ 510 ｜ 725·34

225 ｜ 1909·70 ｜ 520 ｜ 826·50

230 ｜ 2092·64

訳注：誌面では表は左段の下（水 −32° から 45°、水銀 0° から 160°、硫黄 390° から 550°）と右段の上（水 50° から 230°、水銀 170° から 520°、硫黄 560°・570°）に分かれ、右段にも見出しが繰り返される。ここでも二つに分けて置いた。水銀の「·410」は誌面のとおりで、温度の前に点のような印がある（410° と読める）。表の題の「Steam」は、水以外の水銀・硫黄の蒸気も含むので「蒸気」とした。

### ¶163　p.585

> TABLE VI.—*Steam Pressures.*
>
> Temperature. ｜ Essence of Turpentine, C<sub>10</sub>H<sub>6</sub> ｜ Ethyl Alcohol, C<sub>2</sub>H<sub>6</sub>O ｜ Benzine, C<sub>6</sub>H<sub>6</sub> ｜ Methyl Alcohol, CH<sub>4</sub>O ｜ Ethyl Iodide, C<sub>2</sub>H<sub>5</sub>I ｜ Phosphorus Chloride, PCl<sub>3</sub> ｜ Carbon Tetrachloride, CCl<sub>4</sub> ｜ Chloroform, CHCl<sub>3</sub> ｜ Acetone, C<sub>3</sub>H<sub>6</sub>O ｜ Silicon Chloride, SiCl<sub>4</sub> ｜ Carbon Bisulphide, CS<sub>2</sub> ｜ Ethyl Bromide, C<sub>2</sub>H<sub>5</sub>Br ｜ Ethyl Ether, C<sub>4</sub>H<sub>10</sub>O ｜ Boron Chloride, BCl<sub>3</sub> ｜ Cyanogen Chloride, ClCN ｜ Ethyl Chloride, C<sub>2</sub>H<sub>5</sub>Cl ｜ Sulphurous Acid, SO<sub>2</sub> ｜ Methylic Ether, C<sub>2</sub>H<sub>6</sub>O ｜ Methyl Chloride, CH<sub>3</sub>Cl ｜ Ammonia, NH<sub>3</sub> ｜ Sulphuretted Hydrogen, H<sub>2</sub>S ｜ Carbonic Acid, CO<sub>2</sub> ｜ Nitrous Oxide, N<sub>2</sub>O
>
> − 30° ｜ ... ｜ ... ｜ ... ｜ ·27 ｜ ... ｜ ... ｜ ... ｜ ... ｜ ... ｜ ... ｜ ... ｜ 3·22 ｜ ... ｜ 9·83 ｜ 6·83 ｜ 11·02 ｜ 28·75 ｜ 57·65 ｜ 57·90 ｜ 86·61 ｜ ... ｜ ... ｜ ...
>
> − 25 ｜ ... ｜ ... ｜ ... ｜ ·41 ｜ ... ｜ ... ｜ ... ｜ ... ｜ ... ｜ 1·97 ｜ ... ｜ 4·41 ｜ ... ｜ 12·57 ｜ 10·34 ｜ 14·50 ｜ 37·38 ｜ 71·61 ｜ 71·78 ｜ 110·43 ｜ 374·93 ｜ 1300·70 ｜ 1569·49
>
> − 20 ｜ ... ｜ ·33 ｜ ·58 ｜ ·63 ｜ .. ｜ .. ｜ ·98 ｜ ... ｜ ... ｜ 2·65 ｜ 4·73 ｜ 5·92 ｜ 6·89 ｜ 15·95 ｜ 14·82 ｜ 18·75 ｜ 47·95 ｜ 88·20 ｜ 88·32 ｜ 139·21 ｜ 443·85 ｜ 1514·24 ｜ 1758·66
>
> − 15 ｜ ... ｜ ·51 ｜ ·88 ｜ ·93 ｜ ... ｜ ... ｜ 1·35 ｜ ... ｜ ... ｜ 3·53 ｜ 6·16 ｜ 7·81 ｜ 8·93 ｜ 20·07 ｜ 20·36 ｜ 23·96 ｜ 60·79 ｜ 107·77 ｜ 107 92 ｜ 173·65 ｜ 519·65 ｜ 1758·25 ｜ 1968·43
>
> − 10 ｜ ... ｜ ·65 ｜ 1·29 ｜ 1·35 ｜ ... ｜ ... ｜ 1·85 ｜ ... ｜ ... ｜ 4·65 ｜ 7·94 ｜ 10·15 ｜ 11·47 ｜ 25·05 ｜ 27·05 ｜ 30·21 ｜ 76·25 ｜ 130·66 ｜ 130·96 ｜ 214·46 ｜ 608·46 ｜ 2034·02 ｜ 2200·80
>
> − 5 ｜ ... ｜ ·91 ｜ 1·83 ｜ 1·92 ｜ ... ｜ ... ｜ 2·48 ｜ ... ｜ ... ｜ 6·05 ｜ 10·13 ｜ 13·06 ｜ 14·61 ｜ 31·03 ｜ 35·02 ｜ 37·67 ｜ 94·69 ｜ 157·25 ｜ 157·87 ｜ 262·42 ｜ 706·60 ｜ 2344·13 ｜ 2457·92
>
> 0 ｜ ·21 ｜ 1·27 ｜ 2·53 ｜ 2·68 ｜ 4·19 ｜ 3·80 ｜ 3·29 ｜ ... ｜ ... ｜ 7·80 ｜ 12·79 ｜ 16·56 ｜ 18·44 ｜ 38·13 ｜ 44·41 ｜ 46·52 ｜ 116·51 ｜ 187·90 ｜ 189·10 ｜ 318·33 ｜ 820·63 ｜ 2690·66 ｜ 2742·10
>
> + 5 ｜ ... ｜ 1·76 ｜ 3·42 ｜ 3·69 ｜ 5·41 ｜ 4·91 ｜ 4·32 ｜ ... ｜ ... ｜ 9·96 ｜ 16·00 ｜ 20·72 ｜ 23·09 ｜ 46·50 ｜ 55·40 ｜ 56·93 ｜ 142·11 ｜ 222·99 ｜ 225·11 ｜ 383·03 ｜ 949·08 ｜ 3075·38 ｜ 3055·86
>
> 10 ｜ ·29 ｜ 2·42 ｜ 4·52 ｜ 5·01 ｜ 6·92 ｜ 6.29 ｜ 5·60 ｜ ... ｜ ... ｜ 12·59 ｜ 19·85 ｜ 25·74 ｜ 28·68 ｜ 56·29 ｜ 68·19 ｜ 69·11 ｜ 171·95 ｜ 262·90 ｜ 266·38 ｜ 457·40 ｜ 1089·63 ｜ 3499·86 ｜ 3401·91
>
> 15 ｜ ... ｜ 3·30 ｜ 5·89 ｜ 6·71 ｜ 8·76 ｜ 7·98 ｜ 7·17 ｜ ... ｜ ... ｜ 15·77 ｜ 24·41 ｜ 31·69 ｜ 35·36 ｜ 67·66 ｜ 83·03 ｜ 83·26 ｜ 206·49 ｜ 307·98 ｜ 313·41 ｜ 542·34 ｜ 1244·79 ｜ 3964·69 ｜ 3783 17
>
> 20 ｜ ·44 ｜ 4·45 ｜ 7·56 ｜ 8·87 ｜ 11·00 ｜ 10·05 ｜ 9·10 ｜ 16·05 ｜ 17·96 ｜ 19·59 ｜ 29·80 ｜ 38·70 ｜ 43·28 ｜ 80·75 ｜ 100·19 ｜ 99·62 ｜ 246·20 ｜ 358·60 ｜ 366·69 ｜ 638·78 ｜ 1415·15 ｜ 4471·66 ｜ 4202·79
>
> 25 ｜ ... ｜ 5·94 ｜ 9·59 ｜ 11·60 ｜ 13·69 ｜ 12·56 ｜ 11·43 ｜ 20·02 ｜ 22·63 ｜ 24·11 ｜ 36·11 ｜ 46·91 ｜ 52·59 ｜ 95·73 ｜ 119·98 ｜ 118·42 ｜ 291·60 ｜ 415·10 ｜ 426·74 ｜ 747·70 ｜ 1601·24 ｜ 5020·73 ｜ 4664·14
>
> 30 ｜ ·69 ｜ 7·85 ｜ 12·02 ｜ 15·00 ｜ 16·91 ｜ 15·56 ｜ 14·23 ｜ 24·75 ｜ 28·10 ｜ 29·45 ｜ 43·46 ｜ 56·45 ｜ 63·48 ｜ 112·75 ｜ 142·74 ｜ 139·90 ｜ 343·18 ｜ 477·80 ｜ 494·05 ｜ 870·10 ｜ 1803·53 ｜ 5611·90 ｜ 5170·85
>
> 35 ｜ ... ｜ 10·29 ｜ 14·93 ｜ 19·20 ｜ 20·71 ｜ 19·14 ｜ 17·55 ｜ 30·35 ｜ 34·52 ｜ 35·68 ｜ 51·97 ｜ 67·49 ｜ 76·12 ｜ 131·97 ｜ 168·87 ｜ 164·32 ｜ 401·48 ｜  ｜ 569·11 ｜ 1007·02 ｜ 2022·43 ｜ 6244·73 ｜ 5726·81
>
> 40 ｜ 1·08 ｜ 13·37 ｜ 18·36 ｜ 24·35 ｜ 25·17 ｜ 23·38 ｜ 21·48 ｜ 36·93 ｜ 42·01 ｜ 42·91 ｜ 61·75 ｜ 80·19 ｜ 90·70 ｜ 153·52 ｜ 198·80 ｜ 191·96 ｜ 467·02 ｜  ｜  ｜ 1159·53 ｜ 2258·25 ｜ 6918·44 ｜ 6335·98
>
> 45 ｜ ... ｜ 17·22 ｜ 22·41 ｜ 30·61 ｜ 30·38 ｜ 28·35 ｜ 26·08 ｜ 44·60 ｜ 50·75 ｜ 51·23 ｜ 72·95 ｜ 94·73 ｜ 107·42 ｜ 177·57 ｜ 232·98 ｜ 223·07 ｜ 540·35 ｜  ｜  ｜ 1328·73 ｜ 2495·43 ｜ 7631·46
>
> 50 ｜ 1·70 ｜ 21·99 ｜ 27·14 ｜ 38·17 ｜ 36·40 ｜ 34·14 ｜ 31·44 ｜ 53·50 ｜ 60·29 ｜ 60·75 ｜ 85·71 ｜ 111·28 ｜ 126·48 ｜ 204·22 ｜ 271·93 ｜ 257·94 ｜ 622·00 ｜  ｜  ｜ 1515·83 ｜ 2781·48
>
> 55 ｜ ... ｜ 27·86 ｜ 32·64 ｜ 47·22 ｜ 43·32 ｜ 40·85 ｜ 37·63 ｜ 63·77 ｜ 72·59 ｜ 71·54 ｜ 100·16 ｜ 130·03 ｜ 148·11 ｜ 233·62 ｜ 316·21 ｜ 296·84 ｜ 712·50 ｜  ｜  ｜ 1721·98 ｜ 3069·07
>
> 60 ｜ 2·65 ｜ 35·02 ｜ 39·01 ｜ 57·99 ｜ 51·22 ｜ 48·56 ｜ 44·74 ｜ 75·54 ｜ 86·05 ｜ 83·72 ｜ 116·45 ｜ 151·19 ｜ 172·50 ｜ 265·85 ｜ 366·42 ｜ 340·05 ｜ 812·38 ｜  ｜  ｜ 1948·21 ｜ 3374·02
>
> 65 ｜ ... ｜ 43·69 ｜ 46·34 ｜ 70·73 ｜  ｜ 57·39 ｜ 52·87 ｜ 88·97 ｜ 101·43 ｜ 97·37 ｜ 134·75 ｜ 174·95 ｜ 199·89 ｜ 301·02 ｜ 423·22 ｜ 387·85 ｜ 922·14 ｜  ｜  ｜ 2196·51 ｜ 3696·15
>
> 70 ｜ 4·06 ｜ 54·11 ｜ 54·74 ｜ 85·71 ｜  ｜ 67·42 ｜ 62·11 ｜ 104·21 ｜ 118·94 ｜  ｜ 155·21 ｜ 201·51 ｜ 230·49 ｜ 339·21 ｜ 487·32 ｜ 440·50 ｜  ｜  ｜  ｜ 2467·55 ｜ 4035·82
>
> 75 ｜ ... ｜ 66·55 ｜ 64·32 ｜ 103·21 ｜  ｜ 78·76 ｜ 72·57 ｜ 121·42 ｜ 138·76 ｜  ｜ 177·99 ｜ 231·07 ｜ 264·54 ｜ 380·48 ｜ 559·46 ｜ 498·27 ｜  ｜  ｜  ｜ 2763·00
>
> 80 ｜ 6·13 ｜ 81·29 ｜ 75·19 ｜ 123·85 ｜  ｜  ｜ 84·33 ｜ 140·76 ｜ 161·10 ｜  ｜ 203·25 ｜ 263·86 ｜ 302·28 ｜ 424·83 ｜  ｜ 561·41 ｜  ｜  ｜  ｜ 3084·31
>
> 85 ｜ ... ｜ 98·64 ｜ 87·46 ｜ 147·09 ｜  ｜  ｜ 97·51 ｜ 162·41 ｜ 186·18 ｜  ｜ 231·17 ｜ 300·06 ｜ 343·95 ｜ 472·01 ｜  ｜ 630·16 ｜  ｜  ｜  ｜ 3433·09
>
> 90 ｜ 9·06 ｜ 118·93 ｜ 101·27 ｜ 174·17 ｜  ｜  ｜ 112·23 ｜ 186·52 ｜ 214·17 ｜  ｜ 261·91 ｜ 339·89 ｜ 389·83 ｜  ｜  ｜ 704·75 ｜  ｜  ｜  ｜ 3810·92
>
> 95 ｜ ... ｜ 142·51 ｜ 116·75 ｜ 205·17 ｜  ｜  ｜ 128·69 ｜ 213·28 ｜ 245·28 ｜  ｜ 296·63 ｜ 383·55 ｜ 440·18 ｜  ｜  ｜ 785·39 ｜  ｜  ｜  ｜ 4219·57
>
> 100 ｜ 13·11 ｜ 169·75 ｜ 134·01 ｜ 240·51 ｜  ｜  ｜ 146·71 ｜ 242·85 ｜ 279·73 ｜  ｜ 332·51 ｜ 431·23 ｜ 495·33 ｜  ｜  ｜ 872·28 ｜  ｜  ｜  ｜ 4660·82
>
> 105 ｜ ... ｜ 201·04 ｜ 153·18 ｜ 280·63 ｜  ｜  ｜ 166·72 ｜ 275·40 ｜ 317·70 ｜  ｜ 372·72 ｜ 483·12 ｜ 555·62
>
> 110 ｜ 18·6 ｜ 236·76 ｜ 174·41 ｜ 325·96 ｜  ｜  ｜ 188·74 ｜ 311·10 ｜ 359·40 ｜  ｜ 416·41 ｜ 539·40 ｜ 621·46
>
> 115 ｜ ... ｜ 277·34 ｜ 197·82 ｜ 376·98 ｜  ｜  ｜ 212·91 ｜ 350·10 ｜ 405·00 ｜  ｜ 463·74 ｜ 600·24 ｜ 693·33
>
> 120 ｜ 25·7 ｜ 323·17 ｜ 223·54 ｜ 434·18 ｜  ｜  ｜ 239·37 ｜ 392·57 ｜ 454·69 ｜  ｜ 514·88 ｜ 665·80 ｜ 771·92
>
> 125 ｜ ... ｜ 374·69 ｜ 251·71 ｜ 498·05 ｜  ｜  ｜ 268·24 ｜ 438·66 ｜ 508·62 ｜  ｜ 569·97 ｜ 736·22
>
> 130 ｜ 34·9 ｜ 432·30 ｜ 282·43 ｜ 569·13 ｜  ｜  ｜ 299·69 ｜ 488·51 ｜ 566·97 ｜  ｜ 629·16 ｜ 811·65
>
> 135 ｜ ... ｜ 496·42 ｜ 315·85 ｜ 647·93 ｜  ｜  ｜ 333·86 ｜ 542·25 ｜ 629·87 ｜  ｜ 692·59 ｜ 892·19
>
> 140 ｜ 46·4 ｜ 567·46 ｜ 352·07 ｜ 733·71 ｜  ｜  ｜ 370·90 ｜ 600·02 ｜ 697·44 ｜  ｜ 760·40 ｜ 977·96
>
> 145 ｜ ... ｜ 645·81 ｜ 391·21 ｜ 830·89 ｜  ｜  ｜ 411·00 ｜ 661·92 ｜  ｜  ｜ 832·69
>
> 150 ｜ 60·5 ｜ 731·84 ｜ 433·37 ｜ 936·13 ｜  ｜  ｜ 454·31 ｜ 728·06 ｜  ｜  ｜ 909·59
>
> 155 ｜ 68·6 ｜ 825·92 ｜ 478·65 ｜  ｜  ｜  ｜ 501·02 ｜ 798·53
>
> 160 ｜ 77·5 ｜  ｜ 527·14 ｜  ｜  ｜  ｜ 551·31 ｜ 873·42
>
> 165 ｜  ｜  ｜ 568·30 ｜  ｜  ｜  ｜ 605·38 ｜ 952·78
>
> 170 ｜  ｜  ｜ 634·07 ｜  ｜  ｜  ｜ 663·44
>
> 175 ｜  ｜  ｜  ｜  ｜  ｜  ｜ 725·69
>
> 180 ｜  ｜  ｜  ｜  ｜  ｜  ｜ 792·35
>
> 185 ｜  ｜  ｜  ｜  ｜  ｜  ｜ 863·68
>
> 190 ｜  ｜  ｜  ｜  ｜  ｜  ｜ 939·90

表 VI　蒸気の圧力

温度 ｜ テレビン油、C<sub>10</sub>H<sub>6</sub> ｜ エチルアルコール、C<sub>2</sub>H<sub>6</sub>O ｜ ベンジン、C<sub>6</sub>H<sub>6</sub> ｜ メチルアルコール、CH<sub>4</sub>O ｜ ヨウ化エチル、C<sub>2</sub>H<sub>5</sub>I ｜ 塩化リン、PCl<sub>3</sub> ｜ 四塩化炭素、CCl<sub>4</sub> ｜ クロロホルム、CHCl<sub>3</sub> ｜ アセトン、C<sub>3</sub>H<sub>6</sub>O ｜ 塩化ケイ素、SiCl<sub>4</sub> ｜ 二硫化炭素、CS<sub>2</sub> ｜ 臭化エチル、C<sub>2</sub>H<sub>5</sub>Br ｜ エチルエーテル、C<sub>4</sub>H<sub>10</sub>O ｜ 塩化ホウ素、BCl<sub>3</sub> ｜ 塩化シアン、ClCN ｜ 塩化エチル、C<sub>2</sub>H<sub>5</sub>Cl ｜ 亜硫酸、SO<sub>2</sub> ｜ メチルエーテル、C<sub>2</sub>H<sub>6</sub>O ｜ 塩化メチル、CH<sub>3</sub>Cl ｜ アンモニア、NH<sub>3</sub> ｜ 硫化水素、H<sub>2</sub>S ｜ 炭酸、CO<sub>2</sub> ｜ 亜酸化窒素、N<sub>2</sub>O

− 30° ｜ ... ｜ ... ｜ ... ｜ ·27 ｜ ... ｜ ... ｜ ... ｜ ... ｜ ... ｜ ... ｜ ... ｜ 3·22 ｜ ... ｜ 9·83 ｜ 6·83 ｜ 11·02 ｜ 28·75 ｜ 57·65 ｜ 57·90 ｜ 86·61 ｜ ... ｜ ... ｜ ...

− 25 ｜ ... ｜ ... ｜ ... ｜ ·41 ｜ ... ｜ ... ｜ ... ｜ ... ｜ ... ｜ 1·97 ｜ ... ｜ 4·41 ｜ ... ｜ 12·57 ｜ 10·34 ｜ 14·50 ｜ 37·38 ｜ 71·61 ｜ 71·78 ｜ 110·43 ｜ 374·93 ｜ 1300·70 ｜ 1569·49

− 20 ｜ ... ｜ ·33 ｜ ·58 ｜ ·63 ｜ .. ｜ .. ｜ ·98 ｜ ... ｜ ... ｜ 2·65 ｜ 4·73 ｜ 5·92 ｜ 6·89 ｜ 15·95 ｜ 14·82 ｜ 18·75 ｜ 47·95 ｜ 88·20 ｜ 88·32 ｜ 139·21 ｜ 443·85 ｜ 1514·24 ｜ 1758·66

− 15 ｜ ... ｜ ·51 ｜ ·88 ｜ ·93 ｜ ... ｜ ... ｜ 1·35 ｜ ... ｜ ... ｜ 3·53 ｜ 6·16 ｜ 7·81 ｜ 8·93 ｜ 20·07 ｜ 20·36 ｜ 23·96 ｜ 60·79 ｜ 107·77 ｜ 107 92 ｜ 173·65 ｜ 519·65 ｜ 1758·25 ｜ 1968·43

− 10 ｜ ... ｜ ·65 ｜ 1·29 ｜ 1·35 ｜ ... ｜ ... ｜ 1·85 ｜ ... ｜ ... ｜ 4·65 ｜ 7·94 ｜ 10·15 ｜ 11·47 ｜ 25·05 ｜ 27·05 ｜ 30·21 ｜ 76·25 ｜ 130·66 ｜ 130·96 ｜ 214·46 ｜ 608·46 ｜ 2034·02 ｜ 2200·80

− 5 ｜ ... ｜ ·91 ｜ 1·83 ｜ 1·92 ｜ ... ｜ ... ｜ 2·48 ｜ ... ｜ ... ｜ 6·05 ｜ 10·13 ｜ 13·06 ｜ 14·61 ｜ 31·03 ｜ 35·02 ｜ 37·67 ｜ 94·69 ｜ 157·25 ｜ 157·87 ｜ 262·42 ｜ 706·60 ｜ 2344·13 ｜ 2457·92

0 ｜ ·21 ｜ 1·27 ｜ 2·53 ｜ 2·68 ｜ 4·19 ｜ 3·80 ｜ 3·29 ｜ ... ｜ ... ｜ 7·80 ｜ 12·79 ｜ 16·56 ｜ 18·44 ｜ 38·13 ｜ 44·41 ｜ 46·52 ｜ 116·51 ｜ 187·90 ｜ 189·10 ｜ 318·33 ｜ 820·63 ｜ 2690·66 ｜ 2742·10

+ 5 ｜ ... ｜ 1·76 ｜ 3·42 ｜ 3·69 ｜ 5·41 ｜ 4·91 ｜ 4·32 ｜ ... ｜ ... ｜ 9·96 ｜ 16·00 ｜ 20·72 ｜ 23·09 ｜ 46·50 ｜ 55·40 ｜ 56·93 ｜ 142·11 ｜ 222·99 ｜ 225·11 ｜ 383·03 ｜ 949·08 ｜ 3075·38 ｜ 3055·86

10 ｜ ·29 ｜ 2·42 ｜ 4·52 ｜ 5·01 ｜ 6·92 ｜ 6.29 ｜ 5·60 ｜ ... ｜ ... ｜ 12·59 ｜ 19·85 ｜ 25·74 ｜ 28·68 ｜ 56·29 ｜ 68·19 ｜ 69·11 ｜ 171·95 ｜ 262·90 ｜ 266·38 ｜ 457·40 ｜ 1089·63 ｜ 3499·86 ｜ 3401·91

15 ｜ ... ｜ 3·30 ｜ 5·89 ｜ 6·71 ｜ 8·76 ｜ 7·98 ｜ 7·17 ｜ ... ｜ ... ｜ 15·77 ｜ 24·41 ｜ 31·69 ｜ 35·36 ｜ 67·66 ｜ 83·03 ｜ 83·26 ｜ 206·49 ｜ 307·98 ｜ 313·41 ｜ 542·34 ｜ 1244·79 ｜ 3964·69 ｜ 3783 17

20 ｜ ·44 ｜ 4·45 ｜ 7·56 ｜ 8·87 ｜ 11·00 ｜ 10·05 ｜ 9·10 ｜ 16·05 ｜ 17·96 ｜ 19·59 ｜ 29·80 ｜ 38·70 ｜ 43·28 ｜ 80·75 ｜ 100·19 ｜ 99·62 ｜ 246·20 ｜ 358·60 ｜ 366·69 ｜ 638·78 ｜ 1415·15 ｜ 4471·66 ｜ 4202·79

25 ｜ ... ｜ 5·94 ｜ 9·59 ｜ 11·60 ｜ 13·69 ｜ 12·56 ｜ 11·43 ｜ 20·02 ｜ 22·63 ｜ 24·11 ｜ 36·11 ｜ 46·91 ｜ 52·59 ｜ 95·73 ｜ 119·98 ｜ 118·42 ｜ 291·60 ｜ 415·10 ｜ 426·74 ｜ 747·70 ｜ 1601·24 ｜ 5020·73 ｜ 4664·14

30 ｜ ·69 ｜ 7·85 ｜ 12·02 ｜ 15·00 ｜ 16·91 ｜ 15·56 ｜ 14·23 ｜ 24·75 ｜ 28·10 ｜ 29·45 ｜ 43·46 ｜ 56·45 ｜ 63·48 ｜ 112·75 ｜ 142·74 ｜ 139·90 ｜ 343·18 ｜ 477·80 ｜ 494·05 ｜ 870·10 ｜ 1803·53 ｜ 5611·90 ｜ 5170·85

35 ｜ ... ｜ 10·29 ｜ 14·93 ｜ 19·20 ｜ 20·71 ｜ 19·14 ｜ 17·55 ｜ 30·35 ｜ 34·52 ｜ 35·68 ｜ 51·97 ｜ 67·49 ｜ 76·12 ｜ 131·97 ｜ 168·87 ｜ 164·32 ｜ 401·48 ｜  ｜ 569·11 ｜ 1007·02 ｜ 2022·43 ｜ 6244·73 ｜ 5726·81

40 ｜ 1·08 ｜ 13·37 ｜ 18·36 ｜ 24·35 ｜ 25·17 ｜ 23·38 ｜ 21·48 ｜ 36·93 ｜ 42·01 ｜ 42·91 ｜ 61·75 ｜ 80·19 ｜ 90·70 ｜ 153·52 ｜ 198·80 ｜ 191·96 ｜ 467·02 ｜  ｜  ｜ 1159·53 ｜ 2258·25 ｜ 6918·44 ｜ 6335·98

45 ｜ ... ｜ 17·22 ｜ 22·41 ｜ 30·61 ｜ 30·38 ｜ 28·35 ｜ 26·08 ｜ 44·60 ｜ 50·75 ｜ 51·23 ｜ 72·95 ｜ 94·73 ｜ 107·42 ｜ 177·57 ｜ 232·98 ｜ 223·07 ｜ 540·35 ｜  ｜  ｜ 1328·73 ｜ 2495·43 ｜ 7631·46

50 ｜ 1·70 ｜ 21·99 ｜ 27·14 ｜ 38·17 ｜ 36·40 ｜ 34·14 ｜ 31·44 ｜ 53·50 ｜ 60·29 ｜ 60·75 ｜ 85·71 ｜ 111·28 ｜ 126·48 ｜ 204·22 ｜ 271·93 ｜ 257·94 ｜ 622·00 ｜  ｜  ｜ 1515·83 ｜ 2781·48

55 ｜ ... ｜ 27·86 ｜ 32·64 ｜ 47·22 ｜ 43·32 ｜ 40·85 ｜ 37·63 ｜ 63·77 ｜ 72·59 ｜ 71·54 ｜ 100·16 ｜ 130·03 ｜ 148·11 ｜ 233·62 ｜ 316·21 ｜ 296·84 ｜ 712·50 ｜  ｜  ｜ 1721·98 ｜ 3069·07

60 ｜ 2·65 ｜ 35·02 ｜ 39·01 ｜ 57·99 ｜ 51·22 ｜ 48·56 ｜ 44·74 ｜ 75·54 ｜ 86·05 ｜ 83·72 ｜ 116·45 ｜ 151·19 ｜ 172·50 ｜ 265·85 ｜ 366·42 ｜ 340·05 ｜ 812·38 ｜  ｜  ｜ 1948·21 ｜ 3374·02

65 ｜ ... ｜ 43·69 ｜ 46·34 ｜ 70·73 ｜  ｜ 57·39 ｜ 52·87 ｜ 88·97 ｜ 101·43 ｜ 97·37 ｜ 134·75 ｜ 174·95 ｜ 199·89 ｜ 301·02 ｜ 423·22 ｜ 387·85 ｜ 922·14 ｜  ｜  ｜ 2196·51 ｜ 3696·15

70 ｜ 4·06 ｜ 54·11 ｜ 54·74 ｜ 85·71 ｜  ｜ 67·42 ｜ 62·11 ｜ 104·21 ｜ 118·94 ｜  ｜ 155·21 ｜ 201·51 ｜ 230·49 ｜ 339·21 ｜ 487·32 ｜ 440·50 ｜  ｜  ｜  ｜ 2467·55 ｜ 4035·82

75 ｜ ... ｜ 66·55 ｜ 64·32 ｜ 103·21 ｜  ｜ 78·76 ｜ 72·57 ｜ 121·42 ｜ 138·76 ｜  ｜ 177·99 ｜ 231·07 ｜ 264·54 ｜ 380·48 ｜ 559·46 ｜ 498·27 ｜  ｜  ｜  ｜ 2763·00

80 ｜ 6·13 ｜ 81·29 ｜ 75·19 ｜ 123·85 ｜  ｜  ｜ 84·33 ｜ 140·76 ｜ 161·10 ｜  ｜ 203·25 ｜ 263·86 ｜ 302·28 ｜ 424·83 ｜  ｜ 561·41 ｜  ｜  ｜  ｜ 3084·31

85 ｜ ... ｜ 98·64 ｜ 87·46 ｜ 147·09 ｜  ｜  ｜ 97·51 ｜ 162·41 ｜ 186·18 ｜  ｜ 231·17 ｜ 300·06 ｜ 343·95 ｜ 472·01 ｜  ｜ 630·16 ｜  ｜  ｜  ｜ 3433·09

90 ｜ 9·06 ｜ 118·93 ｜ 101·27 ｜ 174·17 ｜  ｜  ｜ 112·23 ｜ 186·52 ｜ 214·17 ｜  ｜ 261·91 ｜ 339·89 ｜ 389·83 ｜  ｜  ｜ 704·75 ｜  ｜  ｜  ｜ 3810·92

95 ｜ ... ｜ 142·51 ｜ 116·75 ｜ 205·17 ｜  ｜  ｜ 128·69 ｜ 213·28 ｜ 245·28 ｜  ｜ 296·63 ｜ 383·55 ｜ 440·18 ｜  ｜  ｜ 785·39 ｜  ｜  ｜  ｜ 4219·57

100 ｜ 13·11 ｜ 169·75 ｜ 134·01 ｜ 240·51 ｜  ｜  ｜ 146·71 ｜ 242·85 ｜ 279·73 ｜  ｜ 332·51 ｜ 431·23 ｜ 495·33 ｜  ｜  ｜ 872·28 ｜  ｜  ｜  ｜ 4660·82

105 ｜ ... ｜ 201·04 ｜ 153·18 ｜ 280·63 ｜  ｜  ｜ 166·72 ｜ 275·40 ｜ 317·70 ｜  ｜ 372·72 ｜ 483·12 ｜ 555·62

110 ｜ 18·6 ｜ 236·76 ｜ 174·41 ｜ 325·96 ｜  ｜  ｜ 188·74 ｜ 311·10 ｜ 359·40 ｜  ｜ 416·41 ｜ 539·40 ｜ 621·46

115 ｜ ... ｜ 277·34 ｜ 197·82 ｜ 376·98 ｜  ｜  ｜ 212·91 ｜ 350·10 ｜ 405·00 ｜  ｜ 463·74 ｜ 600·24 ｜ 693·33

120 ｜ 25·7 ｜ 323·17 ｜ 223·54 ｜ 434·18 ｜  ｜  ｜ 239·37 ｜ 392·57 ｜ 454·69 ｜  ｜ 514·88 ｜ 665·80 ｜ 771·92

125 ｜ ... ｜ 374·69 ｜ 251·71 ｜ 498·05 ｜  ｜  ｜ 268·24 ｜ 438·66 ｜ 508·62 ｜  ｜ 569·97 ｜ 736·22

130 ｜ 34·9 ｜ 432·30 ｜ 282·43 ｜ 569·13 ｜  ｜  ｜ 299·69 ｜ 488·51 ｜ 566·97 ｜  ｜ 629·16 ｜ 811·65

135 ｜ ... ｜ 496·42 ｜ 315·85 ｜ 647·93 ｜  ｜  ｜ 333·86 ｜ 542·25 ｜ 629·87 ｜  ｜ 692·59 ｜ 892·19

140 ｜ 46·4 ｜ 567·46 ｜ 352·07 ｜ 733·71 ｜  ｜  ｜ 370·90 ｜ 600·02 ｜ 697·44 ｜  ｜ 760·40 ｜ 977·96

145 ｜ ... ｜ 645·81 ｜ 391·21 ｜ 830·89 ｜  ｜  ｜ 411·00 ｜ 661·92 ｜  ｜  ｜ 832·69

150 ｜ 60·5 ｜ 731·84 ｜ 433·37 ｜ 936·13 ｜  ｜  ｜ 454·31 ｜ 728·06 ｜  ｜  ｜ 909·59

155 ｜ 68·6 ｜ 825·92 ｜ 478·65 ｜  ｜  ｜  ｜ 501·02 ｜ 798·53

160 ｜ 77·5 ｜  ｜ 527·14 ｜  ｜  ｜  ｜ 551·31 ｜ 873·42

165 ｜  ｜  ｜ 568·30 ｜  ｜  ｜  ｜ 605·38 ｜ 952·78

170 ｜  ｜  ｜ 634·07 ｜  ｜  ｜  ｜ 663·44

175 ｜  ｜  ｜  ｜  ｜  ｜  ｜ 725·69

180 ｜  ｜  ｜  ｜  ｜  ｜  ｜ 792·35

185 ｜  ｜  ｜  ｜  ｜  ｜  ｜ 863·68

190 ｜  ｜  ｜  ｜  ｜  ｜  ｜ 939·90

訳注：誌面では見出しの欄の名は縦に組まれている。数の単位は表 VI には書かれていない。値の無い所は、「...」の印があるところはそのまま置き、印の無いところは空にした（行の終わりの空の欄は省いた）。ヨウ化エチルと塩化リンの −20 の行は、誌面では点が二つ「..」である。テレビン油の化学式「C<sub>10</sub>H<sub>6</sub>」は誌面のとおり（「C<sub>10</sub>H<sub>16</sub>」の 1 が落ちたものと見える）。塩化リンの 10 の行「6.29」は、点が中黒でなく下の点で組まれている（誌面のとおり）。塩化メチルの −15 の行「107 92」と亜酸化窒素の 15 の行「3783 17」は、点が落ちている（誌面のとおり）。塩化メチルの +5 の行「225·11」は、終わりの字が欠けて見え、「1」と読んだ。「Benzine」は今のベンゼン（C<sub>6</sub>H<sub>6</sub>）の式で書かれているので、訳は字に寄せて「ベンジン」とした（ベンゼンとも訳せる）。「Sulphurous Acid」「Carbonic Acid」は、式（SO<sub>2</sub>・CO<sub>2</sub>）に合わせれば二酸化硫黄・二酸化炭素とも訳せる。

### ¶164　p.586

> TABLE VII.—*Emissivity for Heat of Polished and Blackened Copper Surfaces.*
>
> Difference of Temperature. ｜ Amount of Heat lost per second per square centimetre of the surface per degree of difference of temperatures. Polished Surface. ｜ Amount of Heat lost per second per square centimetre of the surface per degree of difference of temperatures. Blackened Surface. ｜ Ratio.
>
> 5° ｜ ·000178 ｜ ·000252 ｜ ·707
>
> 10 ｜ ·000186 ｜ ·000266 ｜ ·699
>
> 15 ｜ ·000193 ｜ ·000279 ｜ ·692
>
> 20 ｜ ·000201 ｜ ·000289 ｜ ·695
>
> 25 ｜ ·000207 ｜ ·000298 ｜ ·694
>
> 30 ｜ ·000212 ｜ ·000306 ｜ ·693
>
> 35 ｜ ·000217 ｜ ·000313 ｜ ·693
>
> 40 ｜ ·000220 ｜ ·000319 ｜ ·693
>
> 45 ｜ ·000223 ｜ ·000323 ｜ ·690
>
> 50 ｜ ·000225 ｜ ·000326 ｜ ·690
>
> 55 ｜ ·000226 ｜ ·000328 ｜ ·690
>
> 60 ｜ ·000226 ｜ ·000328 ｜ ·690

表 VII　磨いた銅の面と黒くした銅の面の、熱の放射率（emissivity）

温度の差 ｜ 面の 1 平方センチメートルから、1 秒あたり、温度の差 1 度あたりに失われる熱量：磨いた面 ｜ 同じく：黒くした面 ｜ 比

5° ｜ ·000178 ｜ ·000252 ｜ ·707

10 ｜ ·000186 ｜ ·000266 ｜ ·699

15 ｜ ·000193 ｜ ·000279 ｜ ·692

20 ｜ ·000201 ｜ ·000289 ｜ ·695

25 ｜ ·000207 ｜ ·000298 ｜ ·694

30 ｜ ·000212 ｜ ·000306 ｜ ·693

35 ｜ ·000217 ｜ ·000313 ｜ ·693

40 ｜ ·000220 ｜ ·000319 ｜ ·693

45 ｜ ·000223 ｜ ·000323 ｜ ·690

50 ｜ ·000225 ｜ ·000326 ｜ ·690

55 ｜ ·000226 ｜ ·000328 ｜ ·690

60 ｜ ·000226 ｜ ·000328 ｜ ·690

訳注：誌面では「Amount of Heat lost …」の見出しが二つの欄（Polished Surface.・Blackened Surface.）にまたがって一つ置かれている。ここでは二つの欄の見出しのそれぞれに繰り返した。「Emissivity」は訳語の表に無く、「放射率」とした（「放射能」とも訳せるが、今の語とまぎれるので避けた）。比の欄は誌面のとおり。40° の行は計算では ·000220/·000319 ≒ ·690 で、誌面の「·693」と少し違う。

### ¶165　p.586

> TABLE VIII.—*Thermal Conductivities.*
>
> Substances. ｜ Conductivity. <i>k</i>. ｜ Authority.
>
> Copper ｜ 0·96 ｜ Ångström.
>
> Iron ｜ 0·20 ｜ Do.
>
> Air. ｜ 0·000049 ｜ Clausius and Maxwell, according to kinetic theory.
>
> Oxygen
>
> Nitrogen
>
> Carbonic oxide.
>
> Carbonic acid ｜ 0·000038 ｜ Do. do.
>
> Hydrogen ｜ 0·00034 ｜ Do. do.
>
> Stone, porphyritic trachyte ｜ ·00590 ｜ Ayrton and Perry, *Phil. Mag.*, 1878, first half-year, p. 241.
>
> Underground strata ｜ 0·005 ｜ Forbes and Wm. Thomson.
>
> Sandstone of Craigleith Quarry ｜ 0·01068 ｜ Do. do.
>
> Traprock of Calton Hill ｜ 0·00415 ｜ Do. do.
>
> Sand of Experimental Garden ｜ 0·00262 ｜ Do. do.
>
> Water ｜ 0·002 ｜ J. T. Bottomley.
>
> Fir, across fibres ｜ ·00026 ｜ Péclet, in Everett’s *Units and Physical Constants.*
>
> ,, along fibres ｜ ·00047 ｜ Do. do.
>
> Walnut, across fibres ｜ ·00029 ｜ Do. do.
>
> ,, along fibres ｜ ·00048 ｜ Do. do.
>
> Oak, across fibres ｜ ·00059 ｜ Do. do.
>
> Cork ｜ ·000029 ｜ Do. do.
>
> Hempen cloth, new ｜ 0·000144 ｜ Do. do.
>
> ,, ,, old ｜ 0·000119 ｜ Do. do.
>
> Writing paper, white ｜ 0·000119 ｜ Do. do.
>
> Grey paper, unsized ｜ 0·000094 ｜ Do. do.
>
> Calico (new), of all densities ｜ 0·000139 ｜ Do. do.
>
> Wool (carded), of all densities ｜ 0·000122 ｜ Do. do.
>
> Finely carded cotton wool ｜ 0·000111 ｜ Do. do.
>
> Eider down ｜ 0·000108 ｜ Do. do.

表 VIII　熱伝導率

物質 ｜ 伝導率 <i>k</i> ｜ 典拠

銅 ｜ 0·96 ｜ Ångström.

鉄 ｜ 0·20 ｜ Do.

空気 ｜ 0·000049 ｜ Clausius and Maxwell, according to kinetic theory.

酸素

窒素

一酸化炭素

炭酸 ｜ 0·000038 ｜ Do. do.

水素 ｜ 0·00034 ｜ Do. do.

石、斑状の粗面岩 ｜ ·00590 ｜ Ayrton and Perry, *Phil. Mag.*, 1878, first half-year, p. 241.

地下の地層 ｜ 0·005 ｜ Forbes and Wm. Thomson.

クレイグリース（Craigleith）の石切り場の砂岩 ｜ 0·01068 ｜ Do. do.

カルトン・ヒル（Calton Hill）のトラップ岩 ｜ 0·00415 ｜ Do. do.

実験園の砂 ｜ 0·00262 ｜ Do. do.

水 ｜ 0·002 ｜ J. T. Bottomley.

モミ、繊維を横切って ｜ ·00026 ｜ Péclet, in Everett’s *Units and Physical Constants.*

,, 繊維に沿って ｜ ·00047 ｜ Do. do.

クルミ、繊維を横切って ｜ ·00029 ｜ Do. do.

,, 繊維に沿って ｜ ·00048 ｜ Do. do.

カシ、繊維を横切って ｜ ·00059 ｜ Do. do.

コルク ｜ ·000029 ｜ Do. do.

麻布、新しいもの ｜ 0·000144 ｜ Do. do.

,, ,, 古いもの ｜ 0·000119 ｜ Do. do.

筆記用紙、白 ｜ 0·000119 ｜ Do. do.

灰色の紙、サイズ（にじみ止め）を引いていないもの ｜ 0·000094 ｜ Do. do.

キャラコ（新しいもの）、あらゆる密度 ｜ 0·000139 ｜ Do. do.

羊毛（梳いたもの）、あらゆる密度 ｜ 0·000122 ｜ Do. do.

細かく梳いた綿 ｜ 0·000111 ｜ Do. do.

アイダーダウン（ケワタガモの綿毛） ｜ 0·000108 ｜ Do. do.

訳注：空気・酸素・窒素・一酸化炭素の四行は、誌面では中括弧で一つにまとめられ、伝導率「0·000049」と典拠「Clausius and Maxwell, according to kinetic theory.」が四行に共通に一つ置かれる（典拠は「気体の運動論（kinetic theory）による、クラウジウス（Clausius）とマクスウェル（Maxwell）」）。ここでは一行目にだけ置いた。「Do.」「Do. do.」は上と同じの意で、誌面のとおり置く。典拠の人名は原綴りのまま置いた（オングストレーム Ångström、エアトンとペリー Ayrton and Perry、フォーブズとウィリアム・トムソン Forbes and Wm. Thomson、ボトムリー J. T. Bottomley、ペクレ Péclet、エヴェレット Everett）。典拠の文は、エアトンとペリーが「*Phil. Mag.*（『フィロソフィカル・マガジン』）、1878 年、上半期、241 頁」、ペクレが「エヴェレット『単位と物理定数』（*Units and Physical Constants*）の中の」である。「Air.」「Carbonic oxide.」のピリオドは誌面のとおり。「Carbonic acid」は、表 VI と同じく字に寄せて「炭酸」とした（今の二酸化炭素）。物質の行の終わりの点線は起こしていない。炭酸と水素の行の「Do. do.」は、上の「Clausius and Maxwell, according to kinetic theory.」を受ける。

### ¶166　p.586

> TABLE IX.—*Diffusivities (Thermal, Material, and Electric).*
>
> Substance. ｜ Thermal Conductivity. <i>k</i>. ｜ Thermal Capacity of Unit Bulk. <i>c</i>. ｜ Diffusivity. <i>k</i>/<i>c</i>. ｜ Authority.
>
> Copper ｜ 0·96 ｜ 0·845 ｜ 1·13 ｜ Ångström.
>
> Iron ｜ 0·20 ｜ 0·873 ｜ 0·22 ｜ Do. and Tait.
>
> Air. ｜ 0·0000049 ｜ 0·000307 ｜ 0·16 ｜ Clausius and Maxwell, according to kinetic theory.
>
> Oxygen
>
> Nitrogen
>
> Carbonic oxide.
>
> Carbonic acid ｜ 0·000038 ｜ 0·000428 ｜ 0·088 8
>
> Hydrogen ｜ 0·00034 ｜ 0·000307 ｜ 1·12
>
> Underground strata (rough average) ｜ 0·005 ｜ 0·5 ｜ 0·01 ｜ Forbes and W.Thomson.
>
> Wood ｜ 0·0005 ｜ 0 39 ｜ 0·001 3
>
> Water ｜ 0·002 ｜ 1·00 ｜ 0·002 2 ｜ J. T. Bottomley
>
> Substance. ｜ Thermal Conductivity. <i>k</i>. ｜ Thermal Capacity of Unit Bulk. <i>c</i>. ｜ Diffusivity. <i>k</i>/<i>c</i>. ｜ Authority.
>
> Traprock of Calton Hill ｜ 0·00415 ｜ ·5283 ｜ 0·007 86
>
> Sand of Experimental Garden. ｜ 0·00262 ｜ ·3006 ｜ 0·008 72 ｜ Forbes and W.Thomson.
>
> Sandstone of Craigleith Quarry ｜ 0·01068 ｜ ·4623 ｜ 0·023 11
>
> Gravel of Greenwich Observatory Hill ｜ ... ｜ ... ｜ 0·012 49 ｜ Everett, *Units and Phys. Constants*, p.101.
>
> Stone, porphyritic trachyte ｜ ·00590 ｜ 0·5738 ｜ 0·001 028 ｜ Ayrton and Perry, *Phil. Mag.*, 1878, first half-year, p. 241.

表 IX　拡散率（熱の・物質の・電気の）

物質 ｜ 熱伝導率 <i>k</i> ｜ 単位の体積の熱容量 <i>c</i> ｜ 拡散率 <i>k</i>/<i>c</i> ｜ 典拠

銅 ｜ 0·96 ｜ 0·845 ｜ 1·13 ｜ Ångström.

鉄 ｜ 0·20 ｜ 0·873 ｜ 0·22 ｜ Do. and Tait.

空気 ｜ 0·0000049 ｜ 0·000307 ｜ 0·16 ｜ Clausius and Maxwell, according to kinetic theory.

酸素

窒素

一酸化炭素

炭酸 ｜ 0·000038 ｜ 0·000428 ｜ 0·088 8

水素 ｜ 0·00034 ｜ 0·000307 ｜ 1·12

地下の地層（おおよその平均） ｜ 0·005 ｜ 0·5 ｜ 0·01 ｜ Forbes and W.Thomson.

木 ｜ 0·0005 ｜ 0 39 ｜ 0·001 3

水 ｜ 0·002 ｜ 1·00 ｜ 0·002 2 ｜ J. T. Bottomley

物質 ｜ 熱伝導率 <i>k</i> ｜ 単位の体積の熱容量 <i>c</i> ｜ 拡散率 <i>k</i>/<i>c</i> ｜ 典拠

カルトン・ヒルのトラップ岩 ｜ 0·00415 ｜ ·5283 ｜ 0·007 86

実験園の砂 ｜ 0·00262 ｜ ·3006 ｜ 0·008 72 ｜ Forbes and W.Thomson.

クレイグリースの石切り場の砂岩 ｜ 0·01068 ｜ ·4623 ｜ 0·023 11

グリニッジ天文台の丘の砂利 ｜ ... ｜ ... ｜ 0·012 49 ｜ Everett, *Units and Phys. Constants*, p.101.

石、斑状の粗面岩 ｜ ·00590 ｜ 0·5738 ｜ 0·001 028 ｜ Ayrton and Perry, *Phil. Mag.*, 1878, first half-year, p. 241.

訳注：誌面では表は左段の下から右段の上へ続き、右段にも見出しの行が繰り返される。典拠の欄の中括弧は次のとおり：「Clausius and Maxwell, according to kinetic theory.」（気体の運動論による、クラウジウスとマクスウェル）は空気から水素までの六行、右段の「Forbes and W.Thomson.」はトラップ岩・砂・砂岩の三行をまとめる。左段の空気から一酸化炭素までの四行は、熱伝導率・熱容量・拡散率の値を一つずつ共通に持つ（誌面では中括弧）。ここでは典拠と値を、括りの一行目か、誌面で印字された行に置いた。木の熱容量「0 39」は誌面のとおりで、点が落ちている。「Unit Bulk」は単位の体積と訳した。典拠の文は、エヴェレットが「エヴェレット『単位と物理定数』、101 頁」、エアトンとペリーが「*Phil. Mag.*、1878 年、上半期、241 頁」である。「W.Thomson」の詰まった組み、「Sand of Experimental Garden.」の終わりのピリオド（誌面では「den.·」と見える）は誌面のとおり。空気などの熱伝導率「0·0000049」は誌面のとおり。表 VIII では「0·000049」で、拡散率「0·16」も 0·000049/0·000307 から出るので、計算では 0·000049 になる。斑状の粗面岩の拡散率「0·001 028」は誌面のとおり。計算では ·00590/0·5738 ≒ 0·010 28 になる。水の拡散率「0·002 2」は誌面のとおりで、0·002/1·00 なら 0·002 になる。

### ¶167　p.586

> *Material Diffusivities.*
>
> Common salt, through water ｜ 0·000 011 6[注48] ｜ Fick.
>
> Cane sugar, through water ｜ 0·000 003 65 ｜ Voit.
>
> Caramel, through water at 10° C ｜ 0·000 000 54
>
> Albumen, through water at 13° C ｜ 0·000 000 73
>
> Cane sugar, through water at 9° C. ｜ 0·000 003 6 ｜ Prof. Mach of Prague, Imperial Academy of Sciences of Vienna. January 13, 1879.
>
> Water and common salt, through water at 5° C. ｜ 0·000 008 85
>
> Do. do. at 9° C. ｜ 0·000 010 6
>
> Hydrochloric acid, through water ｜ 0·000 020 2
>
> Potassium chloride, 10 % solution through water ｜ ·000 012 7
>
> Potassium bromide, ,, ,, ｜ ·000 013 1
>
> Potassium iodide, ,, ,, ｜ ·000 013 0
>
> Potassium nitrate, ,, ,, ｜ ·000 009 26
>
> Potassium carbonate, ,, ,, ｜ ·000 006 94
>
> Potassium sulphate, ,, ,, ｜ ·000 008 68
>
> Ammonium chloride, ,, ,, ｜ ·000 012 0
>
> Sodium bromide. ,, ,, ｜ ·000 009 95
>
> Sodium iodide, ,, ,, ｜ ·000 009 26
>
> Sodium chloride, ,, ,, ｜ ·000 009 72
>
> Sodium nitrate, ,, , ｜ ·000 006 94 ｜ T. Schuhmeister, *Wiener Sitzungsberichte*, April 3, 1879.
>
> Sodium carbonate, ,, ,, ｜ ·000 004 63
>
> Sodium sulphate. ,, ,, ｜ ·000 007 64
>
> Lithium bromide, ,, ,, ｜ ·000 009 26
>
> Lithium iodide, ,, ,, ｜ ·000 009 26
>
> Lithium chloride, ,, ,, ｜ ·000 008 10
>
> Calcium chloride, ,, ,, ｜ ·000 007 87
>
> Cupric chloride, ,, ,, ｜ ·000 004 98
>
> Copper sulphate, ,, ,, ｜ ·000 002 43
>
> Zinc sulphate, ,, ,, ｜ ·000 002 31
>
> Magnesium sulphate, ,, ,, ｜ ·000 003 24
>
> Carbonic acid and air ｜ 0·142 3
>
> Carbonic acid and hydrogen ｜ 0·555 6
>
> Oxygen and hydrogen ｜ 0·721 4
>
> Carbonic acid and oxygen ｜ 0·140 9
>
> Carbonic acid and carbonic oxide ｜ 0·140 6
>
> Carbonic acid and marsh gas ｜ 0·158 6 ｜ Loschmidt, Imperial Academy of Vienna, 10th March 1870, quoted from art. DIFFUSION, vol. vii. p. 216.
>
> Carbonic acid and nitrous oxide ｜ 0·098 3
>
> Sulphurous acid and hydrogen ｜ 0·480 0
>
> Oxygen and carbonic oxide ｜ 0·180 2
>
> Carbonic oxide and hydrogen ｜ 0·642 2

物質の拡散率

食塩、水の中を ｜ 0·000 011 6[注48] ｜ フィック（Fick）。

ショ糖、水の中を ｜ 0·000 003 65 ｜ フォイト（Voit）。

カラメル、10° C の水の中を ｜ 0·000 000 54

アルブミン、13° C の水の中を ｜ 0·000 000 73

ショ糖、9° C の水の中を ｜ 0·000 003 6 ｜ プラハのマッハ（Mach）教授、ウィーン帝国科学アカデミー、1879 年 1 月 13 日。

水と食塩、5° C の水の中を ｜ 0·000 008 85

同じく、9° C で ｜ 0·000 010 6

塩酸、水の中を ｜ 0·000 020 2

塩化カリウム、10 % の溶液、水の中を ｜ ·000 012 7

臭化カリウム、,, ,, ｜ ·000 013 1

ヨウ化カリウム、,, ,, ｜ ·000 013 0

硝酸カリウム、,, ,, ｜ ·000 009 26

炭酸カリウム、,, ,, ｜ ·000 006 94

硫酸カリウム、,, ,, ｜ ·000 008 68

塩化アンモニウム、,, ,, ｜ ·000 012 0

臭化ナトリウム、,, ,, ｜ ·000 009 95

ヨウ化ナトリウム、,, ,, ｜ ·000 009 26

塩化ナトリウム、,, ,, ｜ ·000 009 72

硝酸ナトリウム、,, , ｜ ·000 006 94 ｜ シューマイスター（T. Schuhmeister）、*Wiener Sitzungsberichte*（『ウィーン〔帝国科学アカデミー〕会議報告』）、1879 年 4 月 3 日。

炭酸ナトリウム、,, ,, ｜ ·000 004 63

硫酸ナトリウム、,, ,, ｜ ·000 007 64

臭化リチウム、,, ,, ｜ ·000 009 26

ヨウ化リチウム、,, ,, ｜ ·000 009 26

塩化リチウム、,, ,, ｜ ·000 008 10

塩化カルシウム、,, ,, ｜ ·000 007 87

塩化第二銅、,, ,, ｜ ·000 004 98

硫酸銅、,, ,, ｜ ·000 002 43

硫酸亜鉛、,, ,, ｜ ·000 002 31

硫酸マグネシウム、,, ,, ｜ ·000 003 24

炭酸と空気 ｜ 0·142 3

炭酸と水素 ｜ 0·555 6

酸素と水素 ｜ 0·721 4

炭酸と酸素 ｜ 0·140 9

炭酸と一酸化炭素 ｜ 0·140 6

炭酸と沼気 ｜ 0·158 6 ｜ ロシュミット（Loschmidt）、ウィーン帝国科学アカデミー、1870 年 3 月 10 日。項目「DIFFUSION（拡散）」、第 vii 巻、216 頁から引く。

炭酸と亜酸化窒素 ｜ 0·098 3

亜硫酸と水素 ｜ 0·480 0

酸素と一酸化炭素 ｜ 0·180 2

一酸化炭素と水素 ｜ 0·642 2

訳注：表 IX の続きで、中央に「*Material Diffusivities.*」の見出しが立つ。数の単位は表に書かれていない。典拠の中括弧は次のとおり：マッハはカラメルから塩酸までの六行、シューマイスターは塩化カリウムから硫酸マグネシウムまでの二十一行、ロシュミットは炭酸と空気から一酸化炭素と水素までの十行をまとめる。ここでは典拠を誌面で印字された行の辺りに置いた。塩の行の「,, ,,」は、一行目の「10 % solution」と「through water」を受ける上と同じの印で、行の終わりの「...」は点線である。誌面のとおり置いた（「Sodium nitrate」の行は二つめの印が「,」一つに見え、「Sodium bromide.」「Sodium sulphate.」はコンマでなくピリオド）。食塩の行の値の終わりの小さな「1」は脚注の印で、[注48] とした。「Imperial Academy of Sciences of Vienna」はウィーン帝国科学アカデミーとした。「marsh gas」は字のとおり「沼気」とした（メタンとも訳せる）。「Carbonic acid」「Sulphurous acid」は字に寄せて「炭酸」「亜硫酸」とした。シューマイスターの頭文字「T.」は誌面のとおり。同アカデミーの記録では J. Schuhmeister である。

### ¶168　p.586

> *Electric Diffusivities.*
>
> Name of Cable. ｜ Resistance per Nautical Mile in Ohms.<sup>1</sup> ｜ Reciprocal of the Resistance per Centimetre of length in electro-magnetic C.G.S. Measure. <i>k</i>. ｜ Electrostatic Capacity per Nautical Mile in Microfarads.<sup>2</sup> ｜ Electrostatic Capacity per Centimetre of length in electro-magnetic C.G.S. Measure. <i>c</i>. ｜ Diffusivity. <i>k</i>/<i>c</i>.
>
> Suez-Aden ｜ 10·42 ｜ ·0000178 ｜ 0·3580 ｜ 1·93×10<sup>−21</sup> ｜ 0·920×10<sup>16</sup>
>
> Aden-Bombay ｜ 7·02 ｜ ·0000264 ｜ 0·3610 ｜ 1·95×10<sup>−21</sup> ｜ 1·354×10<sup>16</sup>
>
> Persian Gulf Cable, 1864 ｜ 6·25 ｜ ·0000296 ｜ 0·3486 ｜ 1·88×10<sup>−21</sup> ｜ 1·575×10<sup>16</sup>
>
> Atlantic, 1865 ｜ 4·27 ｜ ·0000434 ｜ 0·3535 ｜ 1·908×10<sup>−21</sup> ｜ 2·274×10<sup>16</sup>
>
> French Atlantic, 1869 ｜ 3·16 ｜ ·0000586 ｜ 0·4295 ｜ 2·232×10<sup>−21</sup> ｜ 2·528×10<sup>16</sup>
>
> Direct Uuited States Cable ｜ 2·88 ｜ ·0000643 ｜ 0·4095 ｜ 2·211×10<sup>−21</sup> ｜ 2·909×10<sup>16</sup>
>
> <sup>1</sup> The ohm, or British Association unit of resistance, is equal to 10<sup>7</sup> electro-magnetic C.G.S. units. <sup>2</sup> One microfarad is one-millionth of the farad or British Association unit of electrostatic capacity, and is equal to 10<sup>−15</sup> electro-magnetic C.G.S. units of capacity.

電気の拡散率

ケーブルの名 ｜ 1 海里あたりの抵抗、オームで<sup>1</sup> ｜ 長さ 1 センチメートルあたりの抵抗の逆数、電磁 C.G.S. 単位で <i>k</i> ｜ 1 海里あたりの静電容量、マイクロファラドで<sup>2</sup> ｜ 長さ 1 センチメートルあたりの静電容量、電磁 C.G.S. 単位で <i>c</i> ｜ 拡散率 <i>k</i>/<i>c</i>

スエズ―アデン ｜ 10·42 ｜ ·0000178 ｜ 0·3580 ｜ 1·93×10<sup>−21</sup> ｜ 0·920×10<sup>16</sup>

アデン―ボンベイ ｜ 7·02 ｜ ·0000264 ｜ 0·3610 ｜ 1·95×10<sup>−21</sup> ｜ 1·354×10<sup>16</sup>

ペルシャ湾のケーブル、1864 年 ｜ 6·25 ｜ ·0000296 ｜ 0·3486 ｜ 1·88×10<sup>−21</sup> ｜ 1·575×10<sup>16</sup>

大西洋、1865 年 ｜ 4·27 ｜ ·0000434 ｜ 0·3535 ｜ 1·908×10<sup>−21</sup> ｜ 2·274×10<sup>16</sup>

フランス大西洋、1869 年 ｜ 3·16 ｜ ·0000586 ｜ 0·4295 ｜ 2·232×10<sup>−21</sup> ｜ 2·528×10<sup>16</sup>

合衆国直通ケーブル ｜ 2·88 ｜ ·0000643 ｜ 0·4095 ｜ 2·211×10<sup>−21</sup> ｜ 2·909×10<sup>16</sup>

<sup>1</sup> オーム、すなわち英国協会（British Association）の抵抗の単位は、電磁 C.G.S. 単位の 10<sup>7</sup> に等しい。<sup>2</sup> 1 マイクロファラドは、ファラド、すなわち英国協会の静電容量の単位の百万分の一であり、電磁 C.G.S. 単位の容量の 10<sup>−15</sup> に等しい。

訳注：表 IX の続きで、中央に「*Electric Diffusivities.*」の見出しが立つ。見出しの欄の名は縦に組まれている。1・2 の注は、誌面では表の右の端の欄に縦に組まれた表の注で、ここでは表の段の終わりに置いた。「Direct Uuited States Cable」は誌面のとおり（「United」の誤植）。ペルシャ湾のケーブルの「1·88×10<sup>−21</sup>」は、指数の字が欠けて見える（ほかの行に合わせて −21 と読んだ）。ケーブルの名は地名をつないだ名で、訳は「スエズ―アデン」の形にした。フランス大西洋の静電容量「2·232×10<sup>−21</sup>」は誌面のとおり。計算では 0·4295 マイクロファラドを 1 海里（185200 センチメートル）で割って 2·319×10<sup>−21</sup> になり、拡散率「2·528×10<sup>16</sup>」もこの値から出る。表の注 1 の「10<sup>7</sup>」は誌面のとおり。オームは電磁 C.G.S. 単位の 10<sup>9</sup> で、表の <i>k</i> もこれで計算すると合う（スエズ―アデンの行では、10·42 オームを 1 海里〔185200 センチメートル〕で割り、10<sup>9</sup> を掛けた値の逆数が ·0000178 になる）。

### ¶169　p.586

> TABLE X.—*Relative Diffusivities of different Substances through Water.*
>
> *Approximate times of equal diffusion of different substances.* ｜ *Authority.*
>
> Hydrochloric acid ｜ 1
>
> Chloride of sodium ｜ 2·33
>
> Sugar ｜ 7 ｜ Graham.
>
> Sulphate of Magnesia ｜ 7
>
> Albumen ｜ 49
>
> Caramel ｜ 98

表 X　いろいろな物質の、水の中での相対的な拡散率

いろいろな物質が同じだけ拡散するのにかかる、おおよその時間 ｜ 典拠

塩酸 ｜ 1

塩化ナトリウム ｜ 2·33

砂糖 ｜ 7 ｜ Graham.

硫酸マグネシア ｜ 7

アルブミン ｜ 49

カラメル ｜ 98

訳注：誌面では物質の名と数が点線でつながれて一つの欄に組まれている。ここでは名と数を分けて置いた。典拠「Graham.」（グレアム）は中括弧で六行をまとめる。「Sulphate of Magnesia」は字のとおり「硫酸マグネシア」とした（硫酸マグネシウムとも訳せる）。この表で項の本文の表は終わり、次の頁（p.587）から「MATHEMATICAL APPENDIX.」が始まる。

### ¶170　p.587

> MATHEMATICAL APPENDIX.

数学の付録

訳注：誌面では小さな大文字で、左段の頭の中央に立つ見出し。

### ¶171　p.587

> Let <i>v</i> be the temperature at any point P specified by ξ, η, ζ according to any system of three sets of plane or curved orthogonal surfaces used for co-ordinates. Let λ<i>d</i>ξ, μ<i>d</i>η, ν<i>d</i>ζ be the lengths of the edges of the infinitesimal rectangular parallelepiped having P for its centre, and its sides parts of the six surfaces ξ − ½<i>d</i>ξ, ξ + ½<i>d</i>ξ, η − ½<i>d</i>η, η + ½<i>d</i>η, ζ − ½<i>d</i>ζ, ζ + ½<i>d</i>ζ.

座標に用いる、平面または曲面の互いに直交する三組の面の任意の系によって ξ, η, ζ で指定される任意の点 P における温度を <i>v</i> とする。P を中心とし、六つの面 ξ − ½<i>d</i>ξ, ξ + ½<i>d</i>ξ, η − ½<i>d</i>η, η + ½<i>d</i>η, ζ − ½<i>d</i>ζ, ζ + ½<i>d</i>ζ の一部を側面とする無限小の直方体（parallelepiped）の稜の長さを、λ<i>d</i>ξ, μ<i>d</i>η, ν<i>d</i>ζ とする。

### ¶172　p.587

> The rates of variation of temperature per unit of length in the directions corresponding to the variations of ξ, η, ζ are respectively
>
> −(1/λ)(<i>dv</i>/<i>d</i>ξ) ,　−(1/μ)(<i>dv</i>/<i>d</i>η) ,　−(1/ν)(<i>dv</i>/<i>d</i>ζ)
>
> Hence the fluxes across three infinitesimal rectangles having their edges parallel to the three pairs of sides of the parallelepiped, and each having its centre at P, are respectively
>
> −(<i>k</i>/λ)(<i>dv</i>/<i>d</i>ξ) · μν<i>d</i>η<i>d</i>ζ ,　−(<i>k</i>/μ)(<i>dv</i>/<i>d</i>η)νλ<i>d</i>ζ<i>d</i>ξ ,　−(<i>k</i>/ν)(<i>dv</i>/<i>d</i>ζ)λμ<i>d</i>ξ<i>d</i>η .
>
> Hence the excess of the quantities of heat conducted in to the parallelepiped above those conducted out across the three pairs of faces is
>
> {(<i>d</i>/<i>d</i>ξ)(<i>k</i>(μν/λ)(<i>dv</i>/<i>d</i>ξ)) + (<i>d</i>/<i>d</i>η)(<i>k</i>(νλ/μ)(<i>dv</i>/<i>d</i>η)) + (<i>d</i>/<i>d</i>ζ)(<i>k</i>(λμ/ν)(<i>dv</i>/<i>d</i>ν))} <i>d</i>ξ<i>d</i>η<i>d</i>ζ ....(1).

ξ, η, ζ の変化に対応する方向の、長さの単位あたりの温度の変化の割合は、それぞれ

−(1/λ)(<i>dv</i>/<i>d</i>ξ) ,　−(1/μ)(<i>dv</i>/<i>d</i>η) ,　−(1/ν)(<i>dv</i>/<i>d</i>ζ)

である。ゆえに、稜が直方体の三組の側面に平行で、それぞれの中心が P にある三つの無限小の長方形を横切る熱の流れ（flux）は、それぞれ

−(<i>k</i>/λ)(<i>dv</i>/<i>d</i>ξ)・μν<i>d</i>η<i>d</i>ζ ,　−(<i>k</i>/μ)(<i>dv</i>/<i>d</i>η)νλ<i>d</i>ζ<i>d</i>ξ ,　−(<i>k</i>/ν)(<i>dv</i>/<i>d</i>ζ)λμ<i>d</i>ξ<i>d</i>η

である。ゆえに、三組の面を通って直方体に伝導で入る熱量が、出ていく熱量を上回る分は

{(<i>d</i>/<i>d</i>ξ)(<i>k</i>(μν/λ)(<i>dv</i>/<i>d</i>ξ)) + (<i>d</i>/<i>d</i>η)(<i>k</i>(νλ/μ)(<i>dv</i>/<i>d</i>η)) + (<i>d</i>/<i>d</i>ζ)(<i>k</i>(λμ/ν)(<i>dv</i>/<i>d</i>ν))} <i>d</i>ξ<i>d</i>η<i>d</i>ζ ....(1)

である。

訳注：式 (1) の第三項の最後の分母 <i>d</i>ν は誌面のとおり。計算では（式 (2) の第三項と同じく）<i>d</i>ζ になる。最初の流れの式の「·」も誌面のとおり。

### ¶173　p.587

> The effect of this gain of heat is to warm the matter of the parallelepiped at a rate per unit of time equal to the rate of gain of heat divided by <i>c</i>λμν<i>d</i>ξ<i>d</i>η<i>d</i>ζ, the thermal capacity of the matter.

この熱の得の効果は、直方体の中の物質を、熱を得る割合をその物質の熱容量 <i>c</i>λμν<i>d</i>ξ<i>d</i>η<i>d</i>ζ で割ったものに等しい、時間の単位あたりの割合で温めることである。

### ¶174　p.587

> Hence
>
> <i>dv</i>/<i>dt</i> = (1/(<i>c</i>λμν)) {(<i>d</i>/<i>d</i>ξ)(<i>k</i>(μν/λ)(<i>dv</i>/<i>d</i>ξ)) + (<i>d</i>/<i>d</i>η)(<i>k</i>(νλ/μ)(<i>dv</i>/<i>d</i>η)) + (<i>d</i>/<i>d</i>ζ)(<i>k</i>(λμ/ν)(<i>dv</i>/<i>d</i>ζ))} ...(2).

ゆえに

<i>dv</i>/<i>dt</i> = (1/(<i>c</i>λμν)) {(<i>d</i>/<i>d</i>ξ)(<i>k</i>(μν/λ)(<i>dv</i>/<i>d</i>ξ)) + (<i>d</i>/<i>d</i>η)(<i>k</i>(νλ/μ)(<i>dv</i>/<i>d</i>η)) + (<i>d</i>/<i>d</i>ζ)(<i>k</i>(λμ/ν)(<i>dv</i>/<i>d</i>ζ))} ...(2)

訳注：誌面では「Hence」の行が字下げされて立ち、その下に式 (2) が続く。前の段の続きとも読める。

### ¶175　p.587

> This, for the case of the uniform motion of heat (<i>dv</i>/<i>dt</i> = 0), was first given by Lamé, to whom the generalized system of curvilinear coordinates for a point is due (“Mémoire sur les Lois de l’Équilibre des Fluides Ethérés,” *Journal de l’École Polytechnique*, vol. iii., cahier xxiii.). He deduced it from Fourier’s equation [(3) below] in terms of plane rectangular coordinates by a laborious transformation. Equation (2) was first given, proved as above, as the direct expression of Fourier’s fundamental law of conduction, by W. Thomson (*Cambridge Mathematical Journal*, Nov. 1843).

これは、熱の一様な運動の場合（<i>dv</i>/<i>dt</i> = 0）について、ラメ（Lamé）が初めて与えたものである。点を表す一般化された曲線座標の系はラメによる（「エーテル流体の平衡の法則についての覚え書き」〔“Mémoire sur les Lois de l’Équilibre des Fluides Ethérés”〕、『エコール・ポリテクニーク紀要』〔*Journal de l’École Polytechnique*〕第 3 巻・第 23 分冊）。ラメはこれを、平面による直交座標で書いたフーリエの方程式（下の (3)）から、骨の折れる変換によって導いた。式 (2) は、上のように証明して、フーリエの伝導の基本法則を直接に表すものとして、W. トムソン（W. Thomson）が初めて与えた（『ケンブリッジ数学雑誌』〔*Cambridge Mathematical Journal*〕1843 年 11 月）。

訳注：「Ethérés」は誌面のとおり（É でなく E）。

### ¶176　p.587

> For plane rectangular coordinates we have λ = μ = ν = 1, and if we put <i>x</i>, <i>y</i>, <i>z</i> for ξ, η, ζ in this case, (2) becomes
>
> <i>dv</i>/<i>dt</i> = (1/<i>c</i>) {(<i>d</i>/<i>dx</i>)(<i>k</i>(<i>dv</i>/<i>dx</i>)) + (<i>d</i>/<i>dy</i>)(<i>k</i>(<i>dv</i>/<i>dy</i>)) + (<i>d</i>/<i>dz</i>)(<i>k</i>(<i>dv</i>/<i>dz</i>))} . . (3),
>
> which is Fourier’s celebrated fundamental equation. From it we may deduce by transformation the proper forms of the corresponding equation for polar coordinates ; but they are more easily got direct from the equation (2) for generalized coordinates. Thus for ordinary polar coordinates <i>r</i>, θ, φ we have, if we take these for ξ, η, ζ respectively,
>
> λ = 1, μ = <i>r</i>, ν = <i>r</i> sinθ .
>
> Hence (2) becomes
>
> <i>dv</i>/<i>dt</i> = (1/(<i>cr</i><sup>2</sup>)) {(<i>d</i>/<i>dr</i>)(<i>kr</i><sup>2</sup>(<i>dv</i>/<i>dr</i>)) + (1/sinθ)(<i>d</i>/<i>d</i>θ)(<i>k</i> sinθ(<i>dv</i>/<i>d</i>θ)) + (1/sin<sup>2</sup>θ)(<i>d</i>/<i>d</i>φ)(<i>k</i>(<i>dv</i>/<i>d</i>φ))} (4).

平面による直交座標では λ = μ = ν = 1 であり、この場合に ξ, η, ζ の代わりに <i>x</i>, <i>y</i>, <i>z</i> と置けば、(2) は

<i>dv</i>/<i>dt</i> = (1/<i>c</i>) {(<i>d</i>/<i>dx</i>)(<i>k</i>(<i>dv</i>/<i>dx</i>)) + (<i>d</i>/<i>dy</i>)(<i>k</i>(<i>dv</i>/<i>dy</i>)) + (<i>d</i>/<i>dz</i>)(<i>k</i>(<i>dv</i>/<i>dz</i>))} (3)

となる。これがフーリエの名高い基本方程式である。ここから変換によって、極座標についての対応する方程式の正しい形を導くことができる。しかし、それらは一般化された座標についての式 (2) から直接に得るほうがたやすい。たとえば通常の極座標 <i>r</i>, θ, φ では、これらをそれぞれ ξ, η, ζ に取れば

λ = 1, μ = <i>r</i>, ν = <i>r</i> sinθ

である。ゆえに (2) は

<i>dv</i>/<i>dt</i> = (1/(<i>cr</i><sup>2</sup>)) {(<i>d</i>/<i>dr</i>)(<i>kr</i><sup>2</sup>(<i>dv</i>/<i>dr</i>)) + (1/sinθ)(<i>d</i>/<i>d</i>θ)(<i>k</i> sinθ(<i>dv</i>/<i>d</i>θ)) + (1/sin<sup>2</sup>θ)(<i>d</i>/<i>d</i>φ)(<i>k</i>(<i>dv</i>/<i>d</i>φ))} (4)

となる。

### ¶177　p.587

> If <i>k</i> be constant, and we put <i>k</i>/<i>c</i> = κ, this becomes
>
> <i>dv</i>/<i>dt</i> = (κ/<i>r</i><sup>2</sup>) {(<i>d</i>/<i>dr</i>)(<i>r</i><sup>2</sup>(<i>dv</i>/<i>dr</i>)) + (1/sinθ)(<i>d</i>/<i>d</i>θ)(sinθ(<i>dv</i>/<i>d</i>θ)) + (1/sin<sup>2</sup>θ)(<i>d</i><sup>2</sup><i>v</i>/<i>d</i>φ<sup>2</sup>)} . (5);
>
> or
>
> <i>du</i>/<i>dt</i> = κ {<i>d</i><sup>2</sup><i>u</i>/<i>dr</i><sup>2</sup> + (1/sinθ)(<i>d</i>/<i>d</i>θ)(sinθ(<i>du</i>/<i>d</i>θ)) + (1/sin<sup>2</sup>θ)(<i>d</i><sup>2</sup><i>u</i>/<i>d</i>φ<sup>2</sup>)} where <i>u</i> = <i>vr</i> . . . . . . (6).

<i>k</i> が一定で、<i>k</i>/<i>c</i> = κ と置けば、これは

<i>dv</i>/<i>dt</i> = (κ/<i>r</i><sup>2</sup>) {(<i>d</i>/<i>dr</i>)(<i>r</i><sup>2</sup>(<i>dv</i>/<i>dr</i>)) + (1/sinθ)(<i>d</i>/<i>d</i>θ)(sinθ(<i>dv</i>/<i>d</i>θ)) + (1/sin<sup>2</sup>θ)(<i>d</i><sup>2</sup><i>v</i>/<i>d</i>φ<sup>2</sup>)} (5)

となる。あるいは

<i>du</i>/<i>dt</i> = κ {<i>d</i><sup>2</sup><i>u</i>/<i>dr</i><sup>2</sup> + (1/sinθ)(<i>d</i>/<i>d</i>θ)(sinθ(<i>du</i>/<i>d</i>θ)) + (1/sin<sup>2</sup>θ)(<i>d</i><sup>2</sup><i>u</i>/<i>d</i>φ<sup>2</sup>)}　ただし <i>u</i> = <i>vr</i> (6)

となる。

訳注：式 (6) は誌面では中括弧で二行（式と「where <i>u</i> = <i>vr</i>」）をくくり、番号 (6) を付ける。θ と φ の項に 1/<i>r</i><sup>2</sup> が無いのは誌面のとおり。計算では、(5) に <i>u</i> = <i>vr</i> を入れると、波括弧の中の第二項と第三項にそれぞれ 1/<i>r</i><sup>2</sup> が掛かる。

### ¶178　p.587

> If again we take for the coordinates <i>r</i>, φ, <i>z</i> (polar coordinates in the plane perpendicular to <i>z</i> being denoted by <i>r</i>, φ), we have λ = 1, μ = <i>r</i>, ν = 1, and so find
>
> <i>dv</i>/<i>dt</i> = (1/<i>c</i>) {(<i>d</i>/(<i>rdr</i>))(<i>kr</i>(<i>dv</i>/<i>dr</i>)) + (<i>d</i>/(<i>rd</i>φ))((<i>k</i>/<i>r</i>)(<i>dv</i>/<i>d</i>φ)) + (<i>d</i>/<i>dz</i>)(<i>k</i>(<i>dv</i>/<i>dz</i>))} . . (7).

また座標に <i>r</i>, φ, <i>z</i> を取れば（<i>z</i> に垂直な平面の中の極座標を <i>r</i>, φ で表す）、λ = 1, μ = <i>r</i>, ν = 1 であり、こうして

<i>dv</i>/<i>dt</i> = (1/<i>c</i>) {(<i>d</i>/(<i>rdr</i>))(<i>kr</i>(<i>dv</i>/<i>dr</i>)) + (<i>d</i>/(<i>rd</i>φ))((<i>k</i>/<i>r</i>)(<i>dv</i>/<i>d</i>φ)) + (<i>d</i>/<i>dz</i>)(<i>k</i>(<i>dv</i>/<i>dz</i>))} (7)

を得る。

### ¶179　p.587

> For the case of <i>k</i> constant we may take it outside the brackets in each of these equations, as we have already done in (4) ; thus (2) becomes
>
> <i>dv</i>/<i>dt</i> = (<i>k</i>/<i>c</i>)(<i>d</i><sup>2</sup><i>v</i>/<i>dx</i><sup>2</sup> + <i>d</i><sup>2</sup><i>v</i>/<i>dy</i><sup>2</sup> + <i>d</i><sup>2</sup><i>v</i>/<i>dz</i><sup>2</sup>) . . . . . . (8);
>
> or, with κ for <i>k</i>/<i>c</i>, the diffusivity (§§ 81, 82),
>
> <i>dv</i>/<i>dt</i> = κ(<i>d</i><sup>2</sup><i>v</i>/<i>dx</i><sup>2</sup> + <i>d</i><sup>2</sup><i>v</i>/<i>dy</i><sup>2</sup> + <i>d</i><sup>2</sup><i>v</i>/<i>dz</i><sup>2</sup>) . . . . . . (9).

<i>k</i> が一定の場合には、(4) ですでにしたように、これらの式のそれぞれで <i>k</i> を括弧の外に出してよい。こうして (2) は

<i>dv</i>/<i>dt</i> = (<i>k</i>/<i>c</i>)(<i>d</i><sup>2</sup><i>v</i>/<i>dx</i><sup>2</sup> + <i>d</i><sup>2</sup><i>v</i>/<i>dy</i><sup>2</sup> + <i>d</i><sup>2</sup><i>v</i>/<i>dz</i><sup>2</sup>) (8)

となる。あるいは、拡散率（diffusivity）<i>k</i>/<i>c</i> の代わりに κ を書けば（§§ 81, 82）

<i>dv</i>/<i>dt</i> = κ(<i>d</i><sup>2</sup><i>v</i>/<i>dx</i><sup>2</sup> + <i>d</i><sup>2</sup><i>v</i>/<i>dy</i><sup>2</sup> + <i>d</i><sup>2</sup><i>v</i>/<i>dz</i><sup>2</sup>) (9)

となる。

訳注：「as we have already done in (4)」は誌面のとおり。式 (4) では <i>k</i> は括弧の中にあり、外に出したのは式 (5) である。

### ¶180　p.587

> It is this restricted form which, with the further restriction that <i>c</i> be constant, is most generally recognized as Fourier’s equation of conduction, and it is for it, with these restrictions, that his brilliant solutions were given. These solutions are available for practical use by limiting the range of temperature within which any one solution is continuously applied to a range of temperature within which the values of <i>k</i> and <i>c</i> are each nearly enough constant. We may expect 10° or 20° C. on each side of the mean temperature to be practically not too wide a range for any case, judging from copper and iron (§ 80), the only substances for which hitherto we have any information as to variations of both <i>k</i> and <i>c</i> with temperature.

フーリエの伝導の方程式として最も広く認められているのは、この制限された形に、さらに <i>c</i> が一定という制限を加えたものである。そしてフーリエの見事な解は、これらの制限のもとでのこの式について与えられた。これらの解は、一つの解を続けて当てはめる温度の範囲を、<i>k</i> と <i>c</i> の値がそれぞれ十分に一定に近い温度の範囲に限ることで、実用に供することができる。<i>k</i> と <i>c</i> の両方の温度による変化について今までに何らかの知見があるのは銅と鉄だけであり（§ 80）、それから判断すれば、平均温度の両側に摂氏 10° か 20° ほどは、どの場合にも実際上広すぎない範囲と見てよいであろう。

### ¶181　p.587

> ［欄外：Fourier solutions］Each of the following expressions I. . . . . XVII. for <i>v</i> satisfies (9) or its equivalent (6), as the reader will readily verify for himself. The special condition corresponding to the peculiar character of the particular solution is specially noted in each case.

［欄外：フーリエの解］以下の <i>v</i> の式 I. …… XVII. のどれもが、(9) またはそれと同値な (6) を満たす。読者は自分でたやすく確かめられるであろう。それぞれの特殊解に固有の性格に対応する特別な条件は、場合ごとに特に記しておく。

### ¶182　p.587

> I. Instantaneous simple point-source ; a quantity Q of heat suddenly generated at the point (0, 0, 0) at time <i>t</i> = 0, and left to diffuse through an infinite homogeneous solid. EVERY OTHER SOLUTION IS OBTAINABLE FROM THIS BY SUMMATION.
>
> <i>v</i> = Q∊<sup>−<i>r</i><sup>2</sup>/4κ<i>t</i></sup>/(8π<sup>3/2</sup>(κ<i>t</i>)<sup>3/2</sup>)
>
> where　<i>r</i><sup>2</sup> = <i>x</i><sup>2</sup> + <i>y</i><sup>2</sup> + <i>z</i><sup>2</sup> . . . . . . . (10).
>
> Verify that ∫<sub>−∞</sub><sup>∞</sup>∫<sub>−∞</sub><sup>∞</sup>∫<sub>−∞</sub><sup>∞</sup><i>vdxdydz</i> = 4π∫<sub>0</sub><sup>∞</sup><i>vr</i><sup>2</sup><i>dr</i> = Q ; and that <i>v</i> = 0 when <i>t</i> = 0 ; unless also <i>x</i> = 0, <i>y</i> = 0, <i>z</i> = 0.

I. 瞬間の単純な点源。時刻 <i>t</i> = 0 に点 (0, 0, 0) で熱量 Q が突然に生じ、無限に広がる一様な固体の中を拡散するにまかされる場合。ほかのすべての解は、これから足し合わせによって得られる。

<i>v</i> = Q∊<sup>−<i>r</i><sup>2</sup>/4κ<i>t</i></sup>/(8π<sup>3/2</sup>(κ<i>t</i>)<sup>3/2</sup>)

ただし　<i>r</i><sup>2</sup> = <i>x</i><sup>2</sup> + <i>y</i><sup>2</sup> + <i>z</i><sup>2</sup> (10)

∫<sub>−∞</sub><sup>∞</sup>∫<sub>−∞</sub><sup>∞</sup>∫<sub>−∞</sub><sup>∞</sup><i>vdxdydz</i> = 4π∫<sub>0</sub><sup>∞</sup><i>vr</i><sup>2</sup><i>dr</i> = Q であること、また <i>t</i> = 0 のとき、<i>x</i> = 0, <i>y</i> = 0, <i>z</i> = 0 でもないかぎり <i>v</i> = 0 であることを確かめよ。

訳注：誌面では式 (10) の二行（<i>v</i> の式と <i>r</i><sup>2</sup> の式）を中括弧でくくって番号を付ける。指数の底は誌面で ∊ の形の字（自然対数の底）。「EVERY OTHER SOLUTION …」は誌面では小さな大文字で一行に立つ。

### ¶183　p.587

> Remark that
>
> <i>dv</i>/<i>dt</i> = 0 when <i>t</i> = <i>r</i><sup>2</sup>/6κ . . . . . . (11).

次のことに注意せよ。

<i>t</i> = <i>r</i><sup>2</sup>/6κ のとき <i>dv</i>/<i>dt</i> = 0 (11)

### ¶184　p.587

> II. Constant simple point-source, rate <i>q</i> :
>
> <i>v</i>[= <i>q</i>∫<sub>−∞</sub><sup>∞</sup><i>dt</i> ∊<sup>−<i>r</i><sup>2</sup>/4κ<i>t</i></sup>/(8π<sup>3/2</sup>(κ<i>t</i>)<sup>3/2</sup>)] = <i>q</i>/4π<i>r</i> . . . . (12).

II. 一定の単純な点源。割合は <i>q</i>。

<i>v</i>[= <i>q</i>∫<sub>−∞</sub><sup>∞</sup><i>dt</i> ∊<sup>−<i>r</i><sup>2</sup>/4κ<i>t</i></sup>/(8π<sup>3/2</sup>(κ<i>t</i>)<sup>3/2</sup>)] = <i>q</i>/4π<i>r</i> (12)

訳注：積分の下限 −∞ は誌面のとおり。計算では、<i>t</i> < 0 で (10) は意味を持たないので、下限は 0 になる（(13)・(14)・(16) の角括弧の積分も下限は 0）。また角括弧の積分を下限 0 で計算すると <i>q</i>/4πκ<i>r</i> になり、右辺の <i>q</i>/4π<i>r</i> とは κ の因数だけ違う（(14)・(16)・(17) の角括弧の積分と右辺のあいだも同じ）。

### ¶185　p.587

> The formula within the brackets shows how this obvious solution is derivable from (11).

角括弧の中の式は、この見やすい解が (11) からどのように導かれるかを示している。

訳注：「from (11)」は誌面のとおり。角括弧の中で時間について積分しているのは瞬間の点源の式 (10) である。

### ¶186　p.587

> III. Continued point-source ; rate per unit of time, at time <i>t</i>, an arbitrary function, <i>f</i>(<i>t</i>) :
>
> <i>v</i> = ∫<sub>0</sub><sup>∞</sup><i>d</i>χ<i>f</i>(<i>t</i> − χ) ∊<sup>−<i>r</i><sup>2</sup>/4κχ</sup>/(8π<sup>3/2</sup>(κχ)<sup>3/2</sup>) . . . . . (13).

III. 続く点源。時刻 <i>t</i> での時間の単位あたりの割合は任意の関数 <i>f</i>(<i>t</i>) である。

<i>v</i> = ∫<sub>0</sub><sup>∞</sup><i>d</i>χ<i>f</i>(<i>t</i> − χ) ∊<sup>−<i>r</i><sup>2</sup>/4κχ</sup>/(8π<sup>3/2</sup>(κχ)<sup>3/2</sup>) (13)

### ¶187　p.587

> IV. Time-periodic simple point-source, rate per unit of time at time <i>t</i>, <i>q</i> sin 2<i>nt</i> :
>
> <i>v</i>[= <i>q</i>∫<sub>0</sub><sup>∞</sup><i>d</i>χ sin2<i>n</i>(<i>t</i> − χ) ∊<sup>−<i>r</i><sup>2</sup>/4κχ</sup>/(8π<sup>3/2</sup>(κχ)<sup>3/2</sup>)] = (<i>q</i>/4π<i>r</i>) ∊<sup>−(κ<i>n</i>)<sup>½</sup><i>r</i></sup> sin [2<i>nt</i> − (κ<i>n</i>)<sup>½</sup><i>r</i>]　(14).
>
> Verify that <i>v</i> satisfies (6) ; also that −4π<i>r</i><sup>2</sup>(<i>dv</i>/<i>dr</i>) = <i>q</i> sin2<i>nt</i> where <i>r</i> = 0.

IV. 時間について周期的な単純な点源。時刻 <i>t</i> での時間の単位あたりの割合は <i>q</i> sin 2<i>nt</i> である。

<i>v</i>[= <i>q</i>∫<sub>0</sub><sup>∞</sup><i>d</i>χ sin2<i>n</i>(<i>t</i> − χ) ∊<sup>−<i>r</i><sup>2</sup>/4κχ</sup>/(8π<sup>3/2</sup>(κχ)<sup>3/2</sup>)] = (<i>q</i>/4π<i>r</i>) ∊<sup>−(κ<i>n</i>)<sup>½</sup><i>r</i></sup> sin [2<i>nt</i> − (κ<i>n</i>)<sup>½</sup><i>r</i>] (14)

<i>v</i> が (6) を満たすこと、また <i>r</i> = 0 のところで −4π<i>r</i><sup>2</sup>(<i>dv</i>/<i>dr</i>) = <i>q</i> sin2<i>nt</i> であることを確かめよ。

訳注：指数と正弦の中の (κ<i>n</i>)<sup>½</sup> は誌面のとおり。計算では、(6)（θ・φ によらない場合は <i>du</i>/<i>dt</i> = κ<i>d</i><sup>2</sup><i>u</i>/<i>dr</i><sup>2</sup>）を満たすのは (<i>n</i>/κ)<sup>½</sup> のときである。

### ¶188　p.587

> V. Instantaneous spherical surface source ; a quantity Q suddenly generated over a spherical surface of radius <i>a</i>, and left to diffuse outwards and inwards :
>
> <i>v</i> = Q(∊<sup>−(<i>r</i> − <i>a</i>)<sup>2</sup>/4κ<i>t</i></sup> − ∊<sup>−(<i>r</i> + <i>a</i>)<sup>2</sup>/4κ<i>t</i></sup>)/(8π<sup>½</sup><i>ar</i>(κ<i>t</i>)<sup>½</sup>) . . . . . (15).

V. 瞬間の球面の源。半径 <i>a</i> の球面の上に熱量 Q が突然に生じ、外へも内へも拡散するにまかされる場合。

<i>v</i> = Q(∊<sup>−(<i>r</i> − <i>a</i>)<sup>2</sup>/4κ<i>t</i></sup> − ∊<sup>−(<i>r</i> + <i>a</i>)<sup>2</sup>/4κ<i>t</i></sup>)/(8π<sup>½</sup><i>ar</i>(κ<i>t</i>)<sup>½</sup>) (15)

訳注：分母の π<sup>½</sup> は誌面のとおり。計算では、(10) を半径 <i>a</i> の球面の上で積分すると分母は 8π<sup>3/2</sup><i>ar</i>(κ<i>t</i>)<sup>½</sup> になり、こうして初めて <i>a</i> = 0 で (10) と一致し、4π∫<sub>0</sub><sup>∞</sup><i>vr</i><sup>2</sup><i>dr</i> = Q となる（(16)・(17) の角括弧の中の π<sup>½</sup> も同じ）。(κ<i>t</i>)<sup>½</sup> は計算と合う。

### ¶189　p.587

> To prove this most easily, verify that it satisfies (6) ; and farther verify that
>
> 4π∫<sub>0</sub><sup>∞</sup><i>vr</i><sup>2</sup><i>dr</i> = Q ;
>
> and that <i>v</i> = 0 when <i>t</i> = 0, unless also <i>r</i> = <i>a</i>.

これを最もたやすく証明するには、それが (6) を満たすことを確かめ、さらに

4π∫<sub>0</sub><sup>∞</sup><i>vr</i><sup>2</sup><i>dr</i> = Q

であること、また <i>t</i> = 0 のとき、<i>r</i> = <i>a</i> でもないかぎり <i>v</i> = 0 であることを確かめよ。

訳注：「farther」は誌面のとおり（further の意）。

### ¶190　p.587

> Remark that (15) becomes identical with (10) when <i>a</i> = 0 ; remark farther that (15) is obtainable from (10) by integration over the spherical surface.

<i>a</i> = 0 のとき (15) が (10) と一致することに注意せよ。さらに、(15) は (10) を球面の上で積分して得られることに注意せよ。

### ¶191　p.587

> VI. Constant spherical surface source ; rate per unit of time from the whole surface, <i>q</i> :
>
> <i>v</i>[= <i>q</i>∫<sub>0</sub><sup>∞</sup><i>dt</i> (∊<sup>−(<i>r</i> − <i>a</i>)<sup>2</sup>/4κ<i>t</i></sup> − ∊<sup>−(<i>r</i> + <i>a</i>)<sup>2</sup>/4κ<i>t</i></sup>)/(8π<sup>½</sup><i>ar</i>(κ<i>t</i>)<sup>½</sup>)]
>
> = <i>q</i>/4π<i>r</i> ,　where <i>r</i> > <i>a</i>
>
> and　= <i>q</i>/4π<i>a</i> ,　where <i>r</i> < <i>a</i> . . (16).

VI. 一定の球面の源。面全体からの時間の単位あたりの割合は <i>q</i> である。

<i>v</i>[= <i>q</i>∫<sub>0</sub><sup>∞</sup><i>dt</i> (∊<sup>−(<i>r</i> − <i>a</i>)<sup>2</sup>/4κ<i>t</i></sup> − ∊<sup>−(<i>r</i> + <i>a</i>)<sup>2</sup>/4κ<i>t</i></sup>)/(8π<sup>½</sup><i>ar</i>(κ<i>t</i>)<sup>½</sup>)]

= <i>q</i>/4π<i>r</i> 　ただし <i>r</i> > <i>a</i>

また　= <i>q</i>/4π<i>a</i> 　ただし <i>r</i> < <i>a</i> (16)

訳注：誌面では三行を中括弧でくくって番号 (16) を付ける。分母の π<sup>½</sup> は誌面のとおり（(15) の訳注）。

### ¶192　p.587

> The formula within the brackets shows how this obvious solution is derivable from (13).

角括弧の中の式は、この見やすい解が (13) からどのように導かれるかを示している。

訳注：「from (13)」は誌面のとおり。角括弧の中で時間について積分しているのは瞬間の球面の源の式 (15) である。

### ¶193　p.587

> VII. Time-periodic spherical surface source ; rate per unit of time, at time <i>t</i>, from whole surface, <i>q</i> sin 2<i>nt</i> :
>
> <i>v</i>[= <i>q</i>∫<sub>0</sub><sup>∞</sup><i>d</i>χ sin2<i>n</i>(<i>t</i> − χ)(∊<sup>−(<i>r</i> − <i>a</i>)<sup>2</sup>/4κχ</sup> − ∊<sup>−(<i>r</i> + <i>a</i>)<sup>2</sup>/4κχ</sup>)/(8π<sup>½</sup><i>ar</i>(κχ)<sup>½</sup>)] .
>
> = (A/<i>r</i>)∊<sup>−(κ<i>n</i>)<sup>½</sup><i>r</i></sup> sin[2<i>nt</i> − (κ<i>n</i>)<sup>½</sup><i>r</i> + B] ,　where <i>r</i> > <i>a</i> ,
>
> = (C/<i>r</i>){∊<sup>−(κ<i>n</i>)<sup>½</sup><i>r</i></sup>sin[2<i>nt</i> − (κ<i>n</i>)<sup>½</sup><i>r</i> + D] − ∊<sup>(κ<i>n</i>)<sup>½</sup><i>r</i></sup>sin[2<i>nt</i> + (κ<i>n</i>)<sup>½</sup><i>r</i> + D]}　where <i>r</i> < <i>a</i>　(17),
>
> where A B, C, D are constants determined by the conditions that
>
> <i>v</i><sub><i>r</i>><i>a</i></sub> − <i>v</i><sub><i>r</i><<i>a</i></sub> = 0,
>
> and　−4π<i>a</i><sup>2</sup>{(<i>dv</i>/<i>dr</i>)<sub><i>r</i>><i>a</i></sub> − (<i>dv</i>/<i>dr</i>)<sub><i>r</i><<i>a</i></sub>} = <i>q</i> sin2<i>nt</i>,
>
> when the two values of <i>r</i> exceed <i>a</i> and fall short of <i>a</i> by infinitely small differences. Verify that <i>v</i> satisfies (6). Also that <i>v</i> is finite when <i>r</i> = 0.

VII. 時間について周期的な球面の源。時刻 <i>t</i> での、面全体からの時間の単位あたりの割合は <i>q</i> sin 2<i>nt</i> である。

<i>v</i>[= <i>q</i>∫<sub>0</sub><sup>∞</sup><i>d</i>χ sin2<i>n</i>(<i>t</i> − χ)(∊<sup>−(<i>r</i> − <i>a</i>)<sup>2</sup>/4κχ</sup> − ∊<sup>−(<i>r</i> + <i>a</i>)<sup>2</sup>/4κχ</sup>)/(8π<sup>½</sup><i>ar</i>(κχ)<sup>½</sup>)]

= (A/<i>r</i>)∊<sup>−(κ<i>n</i>)<sup>½</sup><i>r</i></sup> sin[2<i>nt</i> − (κ<i>n</i>)<sup>½</sup><i>r</i> + B] 　ただし <i>r</i> > <i>a</i>

= (C/<i>r</i>){∊<sup>−(κ<i>n</i>)<sup>½</sup><i>r</i></sup>sin[2<i>nt</i> − (κ<i>n</i>)<sup>½</sup><i>r</i> + D] − ∊<sup>(κ<i>n</i>)<sup>½</sup><i>r</i></sup>sin[2<i>nt</i> + (κ<i>n</i>)<sup>½</sup><i>r</i> + D]}　ただし <i>r</i> < <i>a</i> (17)

ここで A, B, C, D は、二つの <i>r</i> の値が <i>a</i> を無限に小さな差で上回り、また下回るときに

<i>v</i><sub><i>r</i>><i>a</i></sub> − <i>v</i><sub><i>r</i><<i>a</i></sub> = 0

および

−4π<i>a</i><sup>2</sup>{(<i>dv</i>/<i>dr</i>)<sub><i>r</i>><i>a</i></sub> − (<i>dv</i>/<i>dr</i>)<sub><i>r</i><<i>a</i></sub>} = <i>q</i> sin2<i>nt</i>

となるという条件で決まる定数である。<i>v</i> が (6) を満たすことを確かめよ。また <i>r</i> = 0 のとき <i>v</i> が有限であることも確かめよ。

訳注：「A B, C, D」は誌面のとおり（A のあとのコンマが無い）。式 (17) は誌面では四行を中括弧でくくって番号を付ける。指数と正弦の中の (κ<i>n</i>)<sup>½</sup> は誌面のとおり。計算では (6) を満たすには (<i>n</i>/κ)<sup>½</sup> になる（(14) の訳注）。

### ¶194　p.587

> VIII. Fourier’s “Linear Motion of Heat” ; instantaneous plane-source ; quantity per unit surface, σ :
>
> <i>v</i> = σ∊<sup>−<i>x</i><sup>2</sup>/4κ<i>t</i></sup>/(2π<sup>½</sup>(κ<i>t</i>)<sup>½</sup>) . . . . . . . . . (18).

VIII. フーリエの「熱の線形運動」。瞬間の平面の源。面の単位あたりの量は σ である。

<i>v</i> = σ∊<sup>−<i>x</i><sup>2</sup>/4κ<i>t</i></sup>/(2π<sup>½</sup>(κ<i>t</i>)<sup>½</sup>) (18)

訳注：「熱の線形運動」（Linear Motion of Heat）は、一方向にだけ変わる熱の運動の意。

### ¶195　p.587

> Verify that this satisfies (9) for the case of <i>v</i> independent of <i>y</i> and <i>z</i>, and that [p.588]
>
> ∫<sub>−∞</sub><sup>∞</sup><i>vd</i>κ = σ.

これが、<i>v</i> が <i>y</i> と <i>z</i> によらない場合の (9) を満たすこと、また [p.588]

∫<sub>−∞</sub><sup>∞</sup><i>vd</i>κ = σ

であることを確かめよ。

訳注：積分の <i>d</i>κ は誌面のとおり。計算では <i>dx</i> である（(18) を <i>x</i> について −∞ から ∞ まで積分すると σ になる）。

### ¶196　p.588

> Remark that (18) is obtainable from (15) by putting Q/4π<i>a</i><sup>2</sup> = σ, and <i>a</i> = ∞ ; or directly from (10) by integration over the plane.

(18) は、(15) で Q/4π<i>a</i><sup>2</sup> = σ, <i>a</i> = ∞ と置いて得られること、あるいは (10) を平面の上で積分して直接に得られることに注意せよ。

### ¶197　p.588

> IX. “Linear Motion of Heat” ; time-periodic plane-source ; rate per unit of area, per unit of time, at time <i>t</i>, σ sin 2<i>nt</i> :
>
> <i>v</i>[= <i>q</i>∫<sub>0</sub><sup>∞</sup><i>d</i>χ sin 2<i>n</i>(<i>t</i> − χ) ∊<sup>−<i>x</i><sup>2</sup>/4κχ</sup>/(2π<sup>½</sup>(κχ)<sup>½</sup>)]
>
> = (σ/((2<i>n</i>)<sup>½</sup>2π))∊<sup>−<i>n</i><sup>½</sup><i>x</i></sup> sin(2<i>nt</i> − <i>n</i><sup>½</sup><i>x</i> − ¼π) where <i>x</i> > 0
>
> = (σ/((2<i>n</i>)<sup>½</sup>2π))∊<sup>+<i>n</i><sup>½</sup><i>x</i></sup> sin(2<i>nt</i> + <i>n</i><sup>½</sup><i>x</i> − ¼π) where <i>x</i> < 0 . (19).
>
> Verify that <i>v</i> satisfies <i>dv</i>/<i>dt</i> = κ(<i>d</i><sup>2</sup><i>v</i>/<i>dx</i><sup>2</sup>), which is what (9) becomes when <i>v</i> is independent of <i>y</i> and <i>z</i> ; also that
>
> −2π(<i>dv</i>/<i>dx</i>) = σ sin 2<i>nt</i> when <i>x</i> is infinitely small positive,
>
> and　+2π(<i>dv</i>/<i>dx</i>) = σ sin 2<i>nt</i> when <i>x</i> is infinitely small negative.

IX. 「熱の線形運動」。時間について周期的な平面の源。時刻 <i>t</i> での、面積の単位あたり・時間の単位あたりの割合は σ sin 2<i>nt</i> である。

<i>v</i>[= <i>q</i>∫<sub>0</sub><sup>∞</sup><i>d</i>χ sin 2<i>n</i>(<i>t</i> − χ) ∊<sup>−<i>x</i><sup>2</sup>/4κχ</sup>/(2π<sup>½</sup>(κχ)<sup>½</sup>)]

= (σ/((2<i>n</i>)<sup>½</sup>2π))∊<sup>−<i>n</i><sup>½</sup><i>x</i></sup> sin(2<i>nt</i> − <i>n</i><sup>½</sup><i>x</i> − ¼π)　ただし <i>x</i> > 0

= (σ/((2<i>n</i>)<sup>½</sup>2π))∊<sup>+<i>n</i><sup>½</sup><i>x</i></sup> sin(2<i>nt</i> + <i>n</i><sup>½</sup><i>x</i> − ¼π)　ただし <i>x</i> < 0 (19)

<i>v</i> が、<i>v</i> が <i>y</i> と <i>z</i> によらないときの (9) である <i>dv</i>/<i>dt</i> = κ(<i>d</i><sup>2</sup><i>v</i>/<i>dx</i><sup>2</sup>) を満たすこと、また

<i>x</i> が無限に小さな正の値のとき　−2π(<i>dv</i>/<i>dx</i>) = σ sin 2<i>nt</i>

<i>x</i> が無限に小さな負の値のとき　+2π(<i>dv</i>/<i>dx</i>) = σ sin 2<i>nt</i>

であることを確かめよ。

訳注：式 (19) は誌面では三行を中括弧でくくって番号を付ける。角括弧の中の係数 <i>q</i> は誌面のとおり（ここまでに定義が無い）。計算では、この積分が熱の方程式を満たし、源で −2κ(<i>dv</i>/<i>dx</i>) = <i>q</i> sin 2<i>nt</i>（<i>x</i> が正の側）となるので、下の −2π(<i>dv</i>/<i>dx</i>) = σ sin 2<i>nt</i> と合わせると <i>q</i> = κσ/π にあたる。右辺の指数と正弦の中の <i>n</i><sup>½</sup><i>x</i> も誌面のとおりで、計算では (<i>n</i>/κ)<sup>½</sup><i>x</i> になる。右辺の二行と下の二つの条件は、κ = 1 と置くと互いに合う。

### ¶198　p.588

> X. “Linear Motion of Heat” ; space-periodic simple harmonic solid source, with plane isothermal surfaces. Initial distribution, <i>v</i> = V sin α<i>x</i>, when <i>t</i> = 0. Solution for any value of <i>t</i>
>
> <i>v</i>[= V∫<sub>−∞</sub><sup>∞</sup><i>d</i>ξ sinα(<i>x</i> − ξ) ∊<sup>−ξ<sup>2</sup>/4κ<i>t</i></sup>/(2π<sup>½</sup>(κ<i>t</i>)<sup>½</sup>)] = V∊<sup>−κα<sup>2</sup><i>t</i></sup> sinα<i>x</i>　(20).
>
> Modifying the integral within the brackets to make it appear as an analytical expression belonging to the general theory of images, for the case of a single infinite row of images, and equating the result to the right-hand member, we see that
>
> (1/4κ<i>t</i>)∫<sub>0</sub><sup>2π/α</sup><i>d</i>ξ <sup>sin</sup><sub>cos</sub> α(<i>x</i> − ξ) Σ<sub><i>i</i>=−∞</sub><sup><i>i</i>=∞</sup> ∊<sup>−(ξ + 2<i>i</i>π/α)<sup>2</sup>/4κ<i>t</i></sup> = ∊<sup>−κα<sup>2</sup><i>t</i></sup> <sup>sin</sup><sub>cos</sub> α<i>x</i>　(21),
>
> <i>i</i> being any integer.

X. 「熱の線形運動」。空間について周期的な単純な調和の立体の源で、等温面は平面である。初めの分布は、<i>t</i> = 0 のとき <i>v</i> = V sin α<i>x</i>。任意の <i>t</i> の値に対する解は

<i>v</i>[= V∫<sub>−∞</sub><sup>∞</sup><i>d</i>ξ sinα(<i>x</i> − ξ) ∊<sup>−ξ<sup>2</sup>/4κ<i>t</i></sup>/(2π<sup>½</sup>(κ<i>t</i>)<sup>½</sup>)] = V∊<sup>−κα<sup>2</sup><i>t</i></sup> sinα<i>x</i> (20)

である。角括弧の中の積分を、像（images）の一般理論に属する解析的な式として、像が一列に無限に並ぶ場合の形に見えるように変形し、その結果を右辺と等しく置けば

(1/4κ<i>t</i>)∫<sub>0</sub><sup>2π/α</sup><i>d</i>ξ <sup>sin</sup><sub>cos</sub> α(<i>x</i> − ξ) Σ<sub><i>i</i>=−∞</sub><sup><i>i</i>=∞</sup> ∊<sup>−(ξ + 2<i>i</i>π/α)<sup>2</sup>/4κ<i>t</i></sup> = ∊<sup>−κα<sup>2</sup><i>t</i></sup> <sup>sin</sup><sub>cos</sub> α<i>x</i> (21)

であることがわかる。ここで <i>i</i> は任意の整数である。

訳注：「<sup>sin</sup><sub>cos</sub>」は、誌面で sin の下に cos を重ねて刷ったもので、sin と cos のどちらを取っても成り立つことを示す。式 (21) の係数 1/4κ<i>t</i> は誌面のとおり。計算では、(20) の角括弧の中の積分を周期 2π/α ごとに分けて足すので、係数は (20) と同じ 1/(2π<sup>½</sup>(κ<i>t</i>)<sup>½</sup>)（(23) の 1/(2(πκ<i>t</i>)<sup>½</sup>) と同じ）になる。

### ¶199　p.588

> It is obvious that for α we may substitute <i>j</i>α in the second member, and in the factor <sup>sin</sup><sub>cos</sub> α(<i>x</i> − ξ) under the integral sign of the first member, without altering it elsewhere, <i>j</i> being any integer : thus we have
>
> (1/4κ<i>t</i>)∫<sub>0</sub><sup>2π/α</sup><i>d</i>ξ <sup>sin</sup><sub>cos</sub> <i>j</i>α(<i>x</i> − ξ)S = ∊<sup>−κ<i>j</i><sup>2</sup>α<sup>2</sup><i>t</i></sup> <sup>sin</sup><sub>cos</sub> <i>j</i>α<i>x</i>
>
> where S = Σ<sub><i>i</i>=−∞</sub><sup><i>i</i>=∞</sup> ∊<sup>−(ξ + 2<i>i</i>π/α)<sup>2</sup>/4κ<i>t</i></sup> . . (22).

<i>j</i> を任意の整数として、右辺では α の代わりに <i>j</i>α を、左辺では積分記号の下の因子 <sup>sin</sup><sub>cos</sub> α(<i>x</i> − ξ) の中の α の代わりに <i>j</i>α を、ほかの所は変えずに置いてよいことは明らかである。こうして

(1/4κ<i>t</i>)∫<sub>0</sub><sup>2π/α</sup><i>d</i>ξ <sup>sin</sup><sub>cos</sub> <i>j</i>α(<i>x</i> − ξ)S = ∊<sup>−κ<i>j</i><sup>2</sup>α<sup>2</sup><i>t</i></sup> <sup>sin</sup><sub>cos</sub> <i>j</i>α<i>x</i>

ただし S = Σ<sub><i>i</i>=−∞</sub><sup><i>i</i>=∞</sup> ∊<sup>−(ξ + 2<i>i</i>π/α)<sup>2</sup>/4κ<i>t</i></sup> (22)

を得る。

訳注：式 (22) は誌面では二行を中括弧でくくって番号を付ける。係数 1/4κ<i>t</i> は (21) と同じく誌面のとおり（計算では 1/(2(πκ<i>t</i>)<sup>½</sup>)）。「second member」「first member」は、等号が一つの式なので右辺・左辺と訳した。

### ¶200　p.588

> XI. “Linear Motion of Heat” ; space-periodic arbitrary solid source, isothermals plane. Initial distribution, <i>v</i> = <i>f</i>(<i>x</i>), when <i>t</i> = 0, <i>f</i> denoting an arbitrary periodic function, period <i>l</i> ; so that <i>f</i>(<i>x</i> + <i>il</i>) = <i>f</i>(<i>x</i>), <i>i</i> being any integer. Two solutions (A), (B).

XI. 「熱の線形運動」。空間について周期的な任意の立体の源で、等温面は平面である。初めの分布は、<i>t</i> = 0 のとき <i>v</i> = <i>f</i>(<i>x</i>)。ここで <i>f</i> は周期 <i>l</i> の任意の周期関数を表し、<i>i</i> を任意の整数として <i>f</i>(<i>x</i> + <i>il</i>) = <i>f</i>(<i>x</i>) となる。解は二つある。(A)、(B)。

### ¶201　p.588

> (A) derived synthetically from (10) :
>
> <i>v</i> = (1/(2(πκ<i>t</i>)<sup>½</sup>))∫<sub>0</sub><sup><i>l</i></sup><i>d</i>ξ<i>f</i>(<i>x</i> − ξ)S . . . . . (23)[注49],
>
> where S = Σ<sub><i>i</i>=−∞</sub><sup><i>i</i>=∞</sup> ∊<sup>−(ξ + <i>il</i>)<sup>2</sup>/4κ<i>t</i></sup> . . . . . . (24).

(A) (10) から総合的に導いたもの。

<i>v</i> = (1/(2(πκ<i>t</i>)<sup>½</sup>))∫<sub>0</sub><sup><i>l</i></sup><i>d</i>ξ<i>f</i>(<i>x</i> − ξ)S (23)[注49]

ただし S = Σ<sub><i>i</i>=−∞</sub><sup><i>i</i>=∞</sup> ∊<sup>−(ξ + <i>il</i>)<sup>2</sup>/4κ<i>t</i></sup> (24)

訳注：「synthetically」は「総合的に」（解析的にでなく、既知の解を組み合わせて）と訳した。「合成によって」とも訳せる。

### ¶202　p.588

> (B) derived analytically and synthetically from (20).

(B) (20) から解析的かつ総合的に導いたもの。

### ¶203　p.588

> Find A<sub>0</sub>, A<sub>1</sub>, A<sub>2</sub>, ..., B<sub>1</sub>, B<sub>2</sub>, &c., by the harmonic analysis, to satisfy the condition
>
> <i>fx</i> = A<sub>0</sub> + A<sub>1</sub> cosθ + A<sub>2</sub> cos2θ + &c.
>
> + B<sub>1</sub> sinθ + B<sub>2</sub> sin2θ + &c.
>
> where　θ = 2π<i>x</i>/<i>l</i> . . . . (25).
>
> Then <i>v</i> = A<sub>0</sub> + Σ<sub><i>j</i>=1</sub><sup><i>j</i>=∞</sup> ∊<sup>−κ(2<i>j</i>π/<i>l</i>)<sup>2</sup><i>t</i></sup> (A<sub><i>i</i></sub> cos(2<i>j</i>π<i>x</i>/<i>l</i>) + B<sub><i>i</i></sub> sin(2<i>j</i>π<i>x</i>/<i>l</i>)) .　(26).

調和解析（harmonic analysis）によって、次の条件を満たす A<sub>0</sub>, A<sub>1</sub>, A<sub>2</sub>, ..., B<sub>1</sub>, B<sub>2</sub> などを求める。

<i>fx</i> = A<sub>0</sub> + A<sub>1</sub> cosθ + A<sub>2</sub> cos2θ + &c.

+ B<sub>1</sub> sinθ + B<sub>2</sub> sin2θ + &c.

ただし　θ = 2π<i>x</i>/<i>l</i> (25)

すると

<i>v</i> = A<sub>0</sub> + Σ<sub><i>j</i>=1</sub><sup><i>j</i>=∞</sup> ∊<sup>−κ(2<i>j</i>π/<i>l</i>)<sup>2</sup><i>t</i></sup> (A<sub><i>i</i></sub> cos(2<i>j</i>π<i>x</i>/<i>l</i>) + B<sub><i>i</i></sub> sin(2<i>j</i>π<i>x</i>/<i>l</i>)) (26)

である。

訳注：式 (25) は誌面では三行を中括弧でくくって番号を付ける。式 (26) の係数の添字 A<sub><i>i</i></sub>・B<sub><i>i</i></sub> は誌面のとおり。計算では、(25) の A<sub><i>j</i></sub> cos <i>j</i>θ・B<sub><i>j</i></sub> sin <i>j</i>θ の項がそれぞれ ∊<sup>−κ(2<i>j</i>π/<i>l</i>)<sup>2</sup><i>t</i></sup> の割合で減るので、A<sub><i>j</i></sub>・B<sub><i>j</i></sub> になる。

### ¶204　p.588

> XII. Uniform row of simple instantaneous plane sources. Two solutions (A) and (B).

XII. 単純な瞬間の平面の源が一様に並んだ列。解は二つある。(A) と (B)。

### ¶205　p.588

> (A), from XI. (A), (23) :
>
> <i>v</i> = (σ/(2(πκ<i>t</i>)<sup>½</sup>)) Σ<sub><i>i</i>=−∞</sub><sup><i>i</i>=∞</sup> ∊<sup>−(<i>x</i> + <i>il</i>)<sup>2</sup>/4κ<i>t</i></sup> . . . . . . . (27).

(A) XI. の (A)、(23) から。

<i>v</i> = (σ/(2(πκ<i>t</i>)<sup>½</sup>)) Σ<sub><i>i</i>=−∞</sub><sup><i>i</i>=∞</sup> ∊<sup>−(<i>x</i> + <i>il</i>)<sup>2</sup>/4κ<i>t</i></sup> (27)

### ¶206　p.588

> The No. 2 diffusion curve of § 82 is the representation of the first term (<i>i</i> = 0) of this formula.

§ 82 の拡散の 2 番の曲線は、この式の第一項（<i>i</i> = 0）を表したものである。

### ¶207　p.588

> (B), from XI. (B), (25) and (26) :
>
> <i>v</i> = (σ/<i>l</i>){1 + 2Σ<sub><i>j</i>=1</sub><sup><i>j</i>=∞</sup> ∊<sup>−κ(2<i>j</i>π/<i>l</i>)<sup>2</sup><i>t</i></sup> cos(2<i>j</i>π<i>x</i>/<i>l</i>)} . . (28).
>
> The comparison of these two solutions is very interesting physically, and useful arithmetically. To facilitate the comparison, put
>
> <i>l</i>/2(πκ<i>t</i>)<sup>½</sup> = <i>q</i>, and <i>x</i>/2(πκ<i>t</i>)<sup>½</sup> = <i>p</i> . . . . . . (29) ;
>
> the two solutions become
>
> <i>lv</i>/σ = <i>q</i>Σ<sub><i>i</i>=−∞</sub><sup><i>i</i>=∞</sup> ∊<sup>−π(<i>p</i> + <i>iq</i>)<sup>2</sup></sup> = 1 + 2Σ<sub><i>j</i>=−∞</sub><sup><i>j</i>=∞</sup> ∊<sup>−<i>i</i><sup>2</sup>π/<i>q</i><sup>2</sup></sup> cos(2<i>j</i>π<i>p</i>/<i>q</i>) .　(30).

(B) XI. の (B)、(25) と (26) から。

<i>v</i> = (σ/<i>l</i>){1 + 2Σ<sub><i>j</i>=1</sub><sup><i>j</i>=∞</sup> ∊<sup>−κ(2<i>j</i>π/<i>l</i>)<sup>2</sup><i>t</i></sup> cos(2<i>j</i>π<i>x</i>/<i>l</i>)} (28)

この二つの解を比べることは、物理的にたいへん興味深く、数の計算にも役に立つ。比べやすくするために

<i>l</i>/2(πκ<i>t</i>)<sup>½</sup> = <i>q</i>,　<i>x</i>/2(πκ<i>t</i>)<sup>½</sup> = <i>p</i> (29)

と置けば、二つの解は

<i>lv</i>/σ = <i>q</i>Σ<sub><i>i</i>=−∞</sub><sup><i>i</i>=∞</sup> ∊<sup>−π(<i>p</i> + <i>iq</i>)<sup>2</sup></sup> = 1 + 2Σ<sub><i>j</i>=−∞</sub><sup><i>j</i>=∞</sup> ∊<sup>−<i>i</i><sup>2</sup>π/<i>q</i><sup>2</sup></sup> cos(2<i>j</i>π<i>p</i>/<i>q</i>) (30)

となる。

訳注：式 (29) の最初の <i>l</i> は、誌面では上に線のある ī のようにも見える。式 (30) の第三辺の指数の <i>i</i><sup>2</sup> と、和の下限 <i>j</i> = −∞ は誌面のとおり。計算では、(28) に (29) を入れると κ(2<i>j</i>π/<i>l</i>)<sup>2</sup><i>t</i> = <i>j</i><sup>2</sup>π/<i>q</i><sup>2</sup> となるので、第三辺は 1 + 2Σ<sub><i>j</i>=1</sub><sup><i>j</i>=∞</sup> ∊<sup>−<i>j</i><sup>2</sup>π/<i>q</i><sup>2</sup></sup> cos(2<i>j</i>π<i>p</i>/<i>q</i>) になる（下限を −∞ とするなら、前の「1 + 2」が要らない）。

### ¶208　p.588

> The equation between the second and third member, virtually due originally to Fourier, is also an interesting formula of Jacobi’s, *Fundamenta Nova Theoriæ Functionum Ellipticarum*, as was long ago pointed out by Cayley.[注50] Each formula is a series which converges for every value of <i>t</i> however small or however great ; the first, (27), the more rapidly the less is <i>t</i> ; the second, (28), the more rapidly the greater is <i>t</i>. For the case of <i>t</i> = <i>l</i><sup>2</sup>/4κπ, and <i>x</i> = 0 (that is, <i>q</i> = 1 and <i>p</i> = 0), the two series become identical. For the more comprehensive case of <i>p</i> = 0, but <i>q</i> unrestricted, the comparison gives the following very curious arithmetical theorem—
>
> <i>q</i>(1 + 2(∊<sup>−π<i>q</i><sup>2</sup></sup> + ∊<sup>−4π<i>q</i><sup>2</sup></sup> + ∊<sup>−9π<i>q</i><sup>2</sup></sup> + &c.))/(1 + 2(∊<sup>−π/<i>q</i><sup>2</sup></sup> + ∊<sup>−4π/<i>q</i><sup>2</sup></sup> + ∊<sup>−9π/<i>q</i><sup>2</sup></sup> + &c.)) = 1 . . (31).
>
> When <i>t</i> ≦ <i>l</i><sup>2</sup>/4κπ (or <i>q</i> ≧ 1) the first solution (27) converges with so great suddenness that three terms suffice for most practical purposes ; when <i>t</i> ≧ <i>l</i><sup>2</sup>/4κπ (or <i>q</i> ≦ 1) the second solution (28) converges with so great suddenness that *one* term (after the constant first term) suffices for most practical purposes. Thus by using the solution (27) for all values of <i>t</i> from zero to something less than <i>l</i><sup>2</sup>/4κπ, and (28) for all values greater than the greatest for which (27) is used, we have an exceedingly rapid convergence and easy calculation to find <i>v</i> for any values of <i>x</i> and <i>t</i>. These formulæ, thus used, have been of great practical value in calculating what is now known as the arrival curve of signals through a submarine cable, and in designing instruments to record it automatically and allow its telegraphic meaning to be read, or without recording it to allow its meaning to be read by watching the motions of a spot of light. It is clear that (27) and (28) express the potential at a point at distance <i>x</i> from one end of a cable of length ½<i>l</i>, at time <i>t</i> from an instant when a quantity ½σ<i>c</i> of electricity has been suddenly communicated to that end of the cable, both ends being always kept insulated after that instant (as is done practically by an exceedingly short contact with one pole of a voltaic battery, the other being kept to earth). The value of <i>v</i> for <i>x</i> = ½<i>l</i>, and for all values of <i>t</i> from 0 to ∞ , represents the rise of the potential at the remote end towards the limiting value σ/<i>e</i>, towards which the potential rises throughout the conductor.

第二辺と第三辺のあいだの等式は、実質的にはもとはフーリエによるものであるが、ヤコビ（Jacobi）の『楕円関数論の新しい基礎』（*Fundamenta Nova Theoriæ Functionum Ellipticarum*）にある興味深い式でもある。このことはずっと前にケイリー（Cayley）が指摘している[注50]。どちらの式も、<i>t</i> がどれほど小さくても大きくても収束する級数である。第一の (27) は <i>t</i> が小さいほど速く、第二の (28) は <i>t</i> が大きいほど速く収束する。<i>t</i> = <i>l</i><sup>2</sup>/4κπ かつ <i>x</i> = 0（すなわち <i>q</i> = 1, <i>p</i> = 0）の場合には、二つの級数は同じものになる。<i>p</i> = 0 で <i>q</i> に制限を置かない、より広い場合には、比べることで次のたいへん奇妙な算術の定理が得られる。

<i>q</i>(1 + 2(∊<sup>−π<i>q</i><sup>2</sup></sup> + ∊<sup>−4π<i>q</i><sup>2</sup></sup> + ∊<sup>−9π<i>q</i><sup>2</sup></sup> + &c.))/(1 + 2(∊<sup>−π/<i>q</i><sup>2</sup></sup> + ∊<sup>−4π/<i>q</i><sup>2</sup></sup> + ∊<sup>−9π/<i>q</i><sup>2</sup></sup> + &c.)) = 1 (31)

<i>t</i> ≦ <i>l</i><sup>2</sup>/4κπ（すなわち <i>q</i> ≧ 1）のときは、第一の解 (27) がきわめて急に収束し、たいていの実用には三項で足りる。<i>t</i> ≧ <i>l</i><sup>2</sup>/4κπ（すなわち <i>q</i> ≦ 1）のときは、第二の解 (28) がきわめて急に収束し、たいていの実用には（定数の第一項のあとの）*一つの*項で足りる。こうして、<i>t</i> が 0 から <i>l</i><sup>2</sup>/4κπ より少し小さい値までのすべての値には解 (27) を、(27) を使う最大の値より大きいすべての値には (28) を使えば、収束はきわめて速く、任意の <i>x</i> と <i>t</i> の値について <i>v</i> を求める計算はたやすい。このように使ったこれらの式は、今では海底電信線（submarine cable）を通る信号の到着曲線（arrival curve）として知られるものを計算するのに、また、それを自動で記録してその電信の意味を読めるようにする器械や、記録せずに光の点の動きを見て意味を読めるようにする器械を設計するのに、実用上たいへん役に立ってきた。(27) と (28) が次のものを表すことは明らかである。長さ ½<i>l</i> の電信線の一方の端に、ある瞬間に量 ½σ<i>c</i> の電気を突然に与え、その瞬間からあとは両端をずっと絶縁しておく（実際には、ボルタ電池の一方の極にごく短く触れさせ、他方の極を接地しておくことで行う）。そのときの、その端から距離 <i>x</i> の点の、その瞬間から時間 <i>t</i> での電位である。<i>x</i> = ½<i>l</i> での <i>t</i> が 0 から ∞ までのすべての値に対する <i>v</i> の値は、遠い方の端の電位が、導体全体で電位が近づいていく極限の値 σ/<i>e</i> に向かって上がっていく様子を表している。

訳注：式 (31) の分子の第三項の指数は、誌面では「−·9π<i>q</i><sup>2</sup>」のように負号に点が付いて刷られている。不等号は誌面では等号の上に不等号を重ねた記号で、≦・≧ で起こした。最初の行は誌面では < の上に = を重ねた形（<i>t</i> ≦）、二つめは > の上に = を重ねた形（<i>t</i> ≧）。極限の値「σ/<i>e</i>」は誌面のとおり（斜体の e と刷られている）。計算では、(28) で <i>t</i> → ∞ とすると <i>v</i> → σ/<i>l</i> になる。

### ¶209　p.588

> XIII. (X. in three dimensions.) Space triple periodic solid source ; in other words <i>v</i> = V sin α<i>x</i> sin β<i>y</i> sin γ<i>z</i>, when <i>t</i> = 0. Solution for any value of <i>t</i>—
>
> <i>v</i>[= V∫<sub>−∞</sub><sup>∞</sup>∫<sub>−∞</sub><sup>∞</sup>∫<sub>−∞</sub><sup>∞</sup> <i>d</i>ξ<i>d</i>η<i>d</i>ζ sin α(<i>x</i> − ξ) sin β(<i>y</i> − η) sinγ(<i>z</i> − ζ) (−(ξ<sup>2</sup> + η<sup>2</sup> + ζ<sup>2</sup>)/4κ<i>t</i>)/(8π<sup>2/3</sup>(κ<i>t</i>)<sup>3/2</sup>)]
>
> = V sin α<i>x</i> sin β<i>y</i> sin γ<i>z</i>∊<sup>−κ(α<sup>2</sup> + β<sup>2</sup> + γ<sup>2</sup>)<i>t</i></sup> . . . . . . . . . . (32).
>
> Remark that, as an analytical expression for the present case of the general theory of triply-multiple images, the triple integral within the brackets may be written
>
> V∫<sub>0</sub><sup>2π/α</sup>∫<sub>0</sub><sup>2π/β</sup>∫<sub>0</sub><sup>2π/γ</sup> <i>d</i>ξ<i>d</i>η<i>d</i>ζ sinα(<i>x</i> − ξ) sinβ(<i>y</i> − η) sinγ(<i>z</i> − ζ) S/(8π<sup>3/2</sup>(κ<i>t</i>)<sup>3/2</sup>) ,
>
> where S = Σ<sub><i>i</i>=−∞</sub><sup><i>i</i>=∞</sup> Σ<sub><i>j</i>=−∞</sub><sup><i>j</i>=∞</sup> Σ<sub><i>k</i>=−∞</sub><sup><i>k</i>=∞</sup> ∊<sup>−{(ξ + 2<i>i</i>π/α)<sup>2</sup> + (η + 2<i>j</i>π/β)<sup>2</sup> + (ξ + 2<i>k</i>π/γ)<sup>2</sup>}/4κ<i>t</i></sup>　(33),
>
> <i>i</i>, <i>j</i>, <i>k</i>, being any positive or negative integers.

XIII. （三次元の X.）空間について三重に周期的な立体の源。言いかえれば、<i>t</i> = 0 のとき <i>v</i> = V sin α<i>x</i> sin β<i>y</i> sin γ<i>z</i>。任意の <i>t</i> の値に対する解は

<i>v</i>[= V∫<sub>−∞</sub><sup>∞</sup>∫<sub>−∞</sub><sup>∞</sup>∫<sub>−∞</sub><sup>∞</sup> <i>d</i>ξ<i>d</i>η<i>d</i>ζ sin α(<i>x</i> − ξ) sin β(<i>y</i> − η) sinγ(<i>z</i> − ζ) (−(ξ<sup>2</sup> + η<sup>2</sup> + ζ<sup>2</sup>)/4κ<i>t</i>)/(8π<sup>2/3</sup>(κ<i>t</i>)<sup>3/2</sup>)]

= V sin α<i>x</i> sin β<i>y</i> sin γ<i>z</i>∊<sup>−κ(α<sup>2</sup> + β<sup>2</sup> + γ<sup>2</sup>)<i>t</i></sup> (32)

である。三重の像の一般理論を今の場合に当てた解析的な式として、角括弧の中の三重積分は

V∫<sub>0</sub><sup>2π/α</sup>∫<sub>0</sub><sup>2π/β</sup>∫<sub>0</sub><sup>2π/γ</sup> <i>d</i>ξ<i>d</i>η<i>d</i>ζ sinα(<i>x</i> − ξ) sinβ(<i>y</i> − η) sinγ(<i>z</i> − ζ) S/(8π<sup>3/2</sup>(κ<i>t</i>)<sup>3/2</sup>)

ただし S = Σ<sub><i>i</i>=−∞</sub><sup><i>i</i>=∞</sup> Σ<sub><i>j</i>=−∞</sub><sup><i>j</i>=∞</sup> Σ<sub><i>k</i>=−∞</sub><sup><i>k</i>=∞</sup> ∊<sup>−{(ξ + 2<i>i</i>π/α)<sup>2</sup> + (η + 2<i>j</i>π/β)<sup>2</sup> + (ξ + 2<i>k</i>π/γ)<sup>2</sup>}/4κ<i>t</i></sup> (33)

と書けることに注意せよ。ここで <i>i</i>, <i>j</i>, <i>k</i> は正または負の任意の整数である。

訳注：式 (32) の角括弧の中の分数の分子は、誌面では −(ξ<sup>2</sup> + η<sup>2</sup> + ζ<sup>2</sup>)/4κ<i>t</i> が刷られているだけで、その底の ∊ が無い（誌面のとおり。計算では ∊<sup>−(ξ<sup>2</sup> + η<sup>2</sup> + ζ<sup>2</sup>)/4κ<i>t</i></sup>）。分母の π の指数も誌面では 2/3 と刷られている（誌面のとおり。計算では (20) の核を三つ掛けるので 8π<sup>3/2</sup>(κ<i>t</i>)<sup>3/2</sup>、(33) ではそう刷られている）。式 (33) は誌面では二行を中括弧でくくって番号を付ける。S の指数の第三項は誌面では ξ と刷られている（誌面のとおり。計算では、<i>z</i> の方向の像なので ζ + 2<i>k</i>π/γ になる）。

### ¶210　p.588

> XIV. and XV. (X. and XI. in three dimensions.) The formulæ may be written down by inspection ; from I., with X. and XI. for guides. The analytical theorem thus obtained, corresponding to (30), in three dimensions, is interesting to pure mathematicians.

XIV. と XV. （三次元の X. と XI.）式は、I. から、X. と XI. を手引きにして、見ただけで書き下せる。こうして得られる、(30) に対応する三次元の解析の定理は、純粋数学者には興味深い。

### ¶211　p.588

> XVI. Harmonic solutions. Any distribution of heat, whether in an infinite or in a bounded solid, which keeps its type unchanged in subsiding towards uniformity, when left without positive or negative sources, except such, essentially negative, as are required to fulfil a proper boundary condition, is called a harmonic distribution, provided the temperature does not increase to infinity in any direction. The boundary condition, if the solid is bounded, is essentially that the rate of emission from the surface at every point of it varies in simple proportion to the temperature, and at such a rate per 1° of temperature at each part of the surface as the solution requires. X. and XIII. are examples. The general condition for a harmonic solution is
>
> <i>v</i> = <i>f</i>(<i>t</i>)F(<i>x</i>, <i>y</i>, <i>z</i>) . . . . . . . . (34) ;
>
> and this tried in (9) gives [p.589]
>
> (1/<i>f</i>(<i>t</i>))(<i>df</i>(<i>t</i>)/<i>dt</i>) = κ(<i>d</i><sup>2</sup>F/<i>dx</i><sup>2</sup> + <i>d</i><sup>2</sup>F/<i>dy</i><sup>2</sup> + <i>d</i><sup>2</sup>F/<i>dz</i><sup>2</sup>)/F . . . . . . (35).
>
> The first member being independent of <i>x</i>, <i>y</i>, <i>z</i>, and the second being independent of <i>t</i>, the common value of the two must be independent of <i>x</i>, <i>y</i>, <i>z</i>, <i>t</i>, that is to say, must be an absolute constant. Let it be denoted by −ρ ; we have
>
> <i>f</i>(<i>t</i>) = C∊−ρ<i>t</i> . . . . . . . . (36),
>
> and <i>d</i><sup>2</sup>F/<i>dx</i><sup>2</sup> + <i>d</i><sup>2</sup>F/<i>dy</i><sup>2</sup> + <i>d</i><sup>2</sup>F/<i>dz</i><sup>2</sup> + (ρ/κ)F = 0 . . . . . . (37),
>
> or in terms of polar coordinates, by (6),
>
> <i>d</i><sup>2</sup>U/<i>dr</i><sup>2</sup> + (1/(<i>r</i><sup>2</sup> sinθ))(<i>d</i>/<i>d</i>θ)(sinθ(<i>d</i>U/<i>d</i>θ)) + (1/(<i>r</i><sup>2</sup> sin<sup>2</sup>θ))(<i>d</i><sup>2</sup>U/<i>d</i>φ<sup>2</sup>) + (ρ/κ)U = 0
>
> where　U = F/<i>r</i>.　(38).
>
> Of this we have a spherical harmonic solution,
>
> U = [Aφ<sub><i>i</i></sub>(<i>r</i>) + Bψ<sub><i>i</i></sub>(<i>r</i>)]S<sub><i>i</i></sub> . . . . . . . (39),
>
> where S<sub><i>i</i></sub> denotes a spherical surface-harmonic of order <i>i</i>, and φ<sub><i>i</i></sub>(<i>r</i>), ψ<sub><i>i</i></sub>(<i>r</i>), two particular solutions of the equation
>
> <i>d</i><sup>2</sup><i>u</i>/<i>dr</i><sup>2</sup> + [ρ/κ − <i>i</i>(<i>i</i> + 1)/<i>r</i><sup>2</sup>]<i>u</i> = 0 . . . . . . (40).
>
> Then (36) and (35) give finally
>
> <i>v</i> = ∊<sup>−ρ<i>t</i></sup> ((Aφ<sub><i>i</i></sub>(<i>r</i>) + Bψ<sub><i>i</i></sub>(<i>r</i>))/<i>r</i>)S<sub><i>i</i></sub> . . . . . . (41).
>
> This solution is in its generality applicable to an infinite solid occupying all space except a hollow round the origin. The solid may of course be bounded externally also by a finite closed surface. If there be no hollow, A/B must fulfil the condition that [Aφ<sub><i>i</i></sub>(<i>r</i>) + Bψ<sub><i>i</i></sub>(<i>r</i>)]/<i>r</i> is finite when <i>r</i> = 0. If there are two boundaries, concentric spherical surfaces, with their common centre at the origin of coordinates, the boundary condition obviously requires uniform emissivity over each, but not necessarily equal for the two. If the two emissivities be denoted by <i>h</i> and <i>h</i>′, and the radii of the surfaces by <i>a</i> (outer) and <i>a</i>′ (inner), the boundary conditions are
>
> <i>dv</i>/<i>dr</i> = −<i>hv</i>, when <i>r</i> = <i>a</i>
>
> and　<i>dv</i>/<i>dr</i> = <i>h</i>′<i>v</i>, when <i>r</i> = <i>a</i>′　. . . . . (42).
>
> From these we may find <i>h</i> and <i>h</i>′, so as to let the harmonic character of the solution be fulfilled in the subsidence. Or if <i>h</i> and <i>h</i>′ be given, we have in (41) two equations which determine the two unknown quantities A/B and ρ. Eliminating A/B, we thus find a single transcendental equation for ρ, which is proved to have no imaginary or negative roots, and an infinite number of real positive roots, each > κ<i>i</i>(<i>i</i> + 1)/<i>r</i><sup>2</sup>. In the case of <i>i</i> = 0, or temperature independent of φ and θ, (40) gives
>
> <i>u</i> = A cos <i>r</i>√(ρ/κ) + B sin <i>r</i>√(ρ/κ).
>
> For this case the transcendental equation for determining values for ρ is very simple, and its roots are calculated numerically with great ease. With the further restriction of no central hollow, we must have A = 0, so that <i>u</i>/<i>r</i> may be finite when <i>r</i> = 0. This case was fully investigated by Fourier, and very beautifully worked out in his fifth chapter. The more general problem of a solid sphere, with any given initial distribution of temperature, without the restriction of temperature independent of θ and φ, was solved first we believe by Poisson in the 11th chapter of his *Théorie Mathematique de la’Chaleur*, in terms of the formulæ (36), (38), (40) above.

XVI. 調和の解。無限の固体でも有界の固体でも、熱の分布が、正または負の源なしに（ただし、ふさわしい境界条件を満たすのに要る、本質的に負の源は除く）放っておかれたとき、一様さに向かって鎮まっていくあいだその型を変えずに保ち、しかも温度がどの方向にも無限に増えないならば、その分布を調和の分布（harmonic distribution）とよぶ。境界条件は、固体が有界ならば、本質的には、面のどの点でも面からの放出の割合が温度に単純に比例し、しかも面の各部で温度 1° あたり、解が求めるとおりの割合であることである。X. と XIII. がその例である。調和の解の一般の条件は

<i>v</i> = <i>f</i>(<i>t</i>)F(<i>x</i>, <i>y</i>, <i>z</i>) (34)

であり、これを (9) に当ててみると [p.589]

(1/<i>f</i>(<i>t</i>))(<i>df</i>(<i>t</i>)/<i>dt</i>) = κ(<i>d</i><sup>2</sup>F/<i>dx</i><sup>2</sup> + <i>d</i><sup>2</sup>F/<i>dy</i><sup>2</sup> + <i>d</i><sup>2</sup>F/<i>dz</i><sup>2</sup>)/F (35)

を得る。左辺は <i>x</i>, <i>y</i>, <i>z</i> によらず、右辺は <i>t</i> によらないので、両者に共通の値は <i>x</i>, <i>y</i>, <i>z</i>, <i>t</i> のどれにもよらない、すなわち絶対の定数でなければならない。それを −ρ で表せば

<i>f</i>(<i>t</i>) = C∊−ρ<i>t</i> (36)

および

<i>d</i><sup>2</sup>F/<i>dx</i><sup>2</sup> + <i>d</i><sup>2</sup>F/<i>dy</i><sup>2</sup> + <i>d</i><sup>2</sup>F/<i>dz</i><sup>2</sup> + (ρ/κ)F = 0 (37)

を得る。あるいは極座標で書けば、(6) によって

<i>d</i><sup>2</sup>U/<i>dr</i><sup>2</sup> + (1/(<i>r</i><sup>2</sup> sinθ))(<i>d</i>/<i>d</i>θ)(sinθ(<i>d</i>U/<i>d</i>θ)) + (1/(<i>r</i><sup>2</sup> sin<sup>2</sup>θ))(<i>d</i><sup>2</sup>U/<i>d</i>φ<sup>2</sup>) + (ρ/κ)U = 0

ただし　U = F/<i>r</i> (38)

となる。これについて、球の調和の解

U = [Aφ<sub><i>i</i></sub>(<i>r</i>) + Bψ<sub><i>i</i></sub>(<i>r</i>)]S<sub><i>i</i></sub> (39)

がある。ここで S<sub><i>i</i></sub> は <i>i</i> 次の球面調和関数（spherical surface-harmonic）を表し、φ<sub><i>i</i></sub>(<i>r</i>), ψ<sub><i>i</i></sub>(<i>r</i>) は方程式

<i>d</i><sup>2</sup><i>u</i>/<i>dr</i><sup>2</sup> + [ρ/κ − <i>i</i>(<i>i</i> + 1)/<i>r</i><sup>2</sup>]<i>u</i> = 0 (40)

の二つの特殊解を表す。すると (36) と (35) から、最後に

<i>v</i> = ∊<sup>−ρ<i>t</i></sup> ((Aφ<sub><i>i</i></sub>(<i>r</i>) + Bψ<sub><i>i</i></sub>(<i>r</i>))/<i>r</i>)S<sub><i>i</i></sub> (41)

を得る。この解は、その一般の形では、原点のまわりの空洞を除いて空間全体を占める無限の固体に当てはまる。もちろん固体は、外側を有限の閉じた面で区切られていてもよい。空洞が無ければ、A/B は、<i>r</i> = 0 のとき [Aφ<sub><i>i</i></sub>(<i>r</i>) + Bψ<sub><i>i</i></sub>(<i>r</i>)]/<i>r</i> が有限であるという条件を満たさなければならない。境界が二つあり、それが座標の原点を共通の中心とする同心の球面であれば、境界条件は明らかに、それぞれの面の上で放射率（emissivity）が一様であることを求める。ただし二つの面で等しい必要はない。二つの放射率を <i>h</i> と <i>h</i>′、面の半径を <i>a</i>（外側）と <i>a</i>′（内側）で表せば、境界条件は

<i>r</i> = <i>a</i> のとき　<i>dv</i>/<i>dr</i> = −<i>hv</i>

<i>r</i> = <i>a</i>′ のとき　<i>dv</i>/<i>dr</i> = <i>h</i>′<i>v</i> (42)

である。これらから、鎮まっていくあいだ解の調和の性格が保たれるように、<i>h</i> と <i>h</i>′ を求めることができる。あるいは <i>h</i> と <i>h</i>′ が与えられていれば、(41) に二つの未知の量 A/B と ρ を決める二つの方程式がある。A/B を消去すれば、ρ についての一つの超越方程式が得られ、それは虚の根も負の根も持たず、実の正の根を無限に多く持ち、そのどれもが κ<i>i</i>(<i>i</i> + 1)/<i>r</i><sup>2</sup> より大きいことが証明される。<i>i</i> = 0、すなわち温度が φ にも θ にもよらない場合には、(40) から

<i>u</i> = A cos <i>r</i>√(ρ/κ) + B sin <i>r</i>√(ρ/κ)

が得られる。この場合には、ρ の値を決める超越方程式はごく簡単で、その根は数値でたいへんたやすく計算できる。さらに中心に空洞が無いという制限を加えれば、<i>r</i> = 0 のとき <i>u</i>/<i>r</i> が有限であるように、A = 0 でなければならない。この場合はフーリエが十分に調べ、その第五章でたいへん見事に解き切った。初めの温度の分布が任意に与えられ、温度が θ と φ によらないという制限の無い、固体の球のより一般の問題は、私たちの信じるところでは、ポアソン（Poisson）がその『熱の数学的理論』（*Théorie Mathematique de la’Chaleur*）の第 11 章で、上の式 (36)、(38)、(40) を用いて初めて解いた。

訳注：式 (36) は誌面では「C∊−ρ<i>t</i>」と、−ρ<i>t</i> が指数の位置に上がらずに刷られている（誌面のとおり。(41) では ∊<sup>−ρ<i>t</i></sup>）。式 (38) は誌面では二行を中括弧でくくって番号を付ける。式 (38) の「U = F/<i>r</i>」は誌面のとおり。計算では、(37) の F を極座標に移して第一項が <i>d</i><sup>2</sup>U/<i>dr</i><sup>2</sup> の形になるのは U = <i>r</i>F のときで、(41) で (Aφ<sub><i>i</i></sub> + Bψ<sub><i>i</i></sub>)/<i>r</i> と割っているのもこれと合う。式 (42) は誌面では二行を中括弧でくくって番号を付ける。「we have in (41) two equations」は誌面のとおり。計算では、二つの方程式は (41) を境界条件 (42) に入れて得られる。書名の「Mathematique」（é が無い）・「la’Chaleur」（アポストロフィが入る）は誌面のとおり。「subsidence」は「鎮まっていくこと」と訳した（温度の差が減っていくこと）。

### ¶212　p.589

> XVII. The equation of the transference of heat in terms of columnar coordinates, (7) above, affords naturally another beautiful case of harmonic solution. Assume
>
> <i>v</i> = ∊<sup>−ρ<i>t</i></sup><i>u</i><sub><i>i</i></sub> <sup>sin</sup><sub>cos</sub> <i>i</i>φ <sup>sin</sup><sub>cos</sub> <i>mz</i> . . . . . . (43) ;
>
> we find by (7)
>
> <i>d</i><sup>2</sup><i>u</i><sub><i>i</i></sub>/<i>dr</i><sup>2</sup> + (1/<i>r</i>)(<i>du</i><sub><i>i</i></sub>/<i>dr</i>) + (ρ/κ − <i>m</i><sup>2</sup> − <i>i</i><sup>2</sup>/<i>r</i><sup>2</sup>)<i>u</i><sub><i>i</i></sub> = 0 . . . . (44).
>
> The treatment of this equation and its integral (obviously derivable by <i>i</i> differentiations from <i>u</i><sub>0</sub>, which is a Bessel’s function) for the full solution of the thermal problem is most interesting, and very instructive and suggestive in respect to pure analysis. It was splendidly worked out for the case of <i>m</i> = 0 and <i>i</i> = 0 by Fourier in his 6th chapter, “The Motion of Heat in a Solid Cylinder,” truly a masterpiece of art. When it was printed in 1821, and published after having with the rest of Fourier’s work been buried alive for fourteen years in the archives of the French Academy, and when Bessel found in it so thorough an investigation and so strikingly beautiful an application of the “Besselsche Function,” we can imagine the ordinary feeling towards those “qui ante nos nostra dixerunt” reversed into the pleasure of genuine admiration.

XVII. 円柱座標で書いた熱の移動の方程式、上の (7) からは、自然に、調和の解のもう一つの美しい場合が得られる。

<i>v</i> = ∊<sup>−ρ<i>t</i></sup><i>u</i><sub><i>i</i></sub> <sup>sin</sup><sub>cos</sub> <i>i</i>φ <sup>sin</sup><sub>cos</sub> <i>mz</i> (43)

と置けば、(7) によって

<i>d</i><sup>2</sup><i>u</i><sub><i>i</i></sub>/<i>dr</i><sup>2</sup> + (1/<i>r</i>)(<i>du</i><sub><i>i</i></sub>/<i>dr</i>) + (ρ/κ − <i>m</i><sup>2</sup> − <i>i</i><sup>2</sup>/<i>r</i><sup>2</sup>)<i>u</i><sub><i>i</i></sub> = 0 (44)

を得る。熱の問題を完全に解くための、この方程式とその積分（ベッセル関数である <i>u</i><sub>0</sub> から <i>i</i> 回の微分で導けることは明らかである）の扱いは、たいへん興味深く、純粋な解析にとっても大いに教えられ、示唆に富む。<i>m</i> = 0, <i>i</i> = 0 の場合については、フーリエがその第 6 章「固体の円柱の中の熱の運動」で見事に解き切った。まことに技芸の傑作である。それが 1821 年に印刷され、フーリエのほかの仕事とともにフランス・アカデミーの文書庫に十四年のあいだ生き埋めにされたのちに公刊されたとき、そしてベッセル（Bessel）がその中に、かくも徹底した研究と、「ベッセル関数」（“Besselsche Function”）のかくも際立って美しい応用とを見いだしたとき、「我らより先に我らの言葉を語った者たち」（“qui ante nos nostra dixerunt”）に向けるありふれた感情が、心からの賛嘆の喜びへと反転したことが想像できる。

訳注：「columnar coordinates」は円柱座標（式 (7) の <i>r</i>, φ, <i>z</i>）と訳した。「qui ante nos nostra dixerunt」はラテン語の句で、そのまま残し、訳を添えた。「Besselsche Function」は誌面のとおり（当時のドイツ語の綴り）。

### 注1　p.554

> The sense of smoothness and roughness to which physiologists have sometimes given the special name “tactile sense” is as clearly a sense of force as is what they call the muscular sense. The sense of roughness is a sense of force at places of application distributed over the skin of the finger, while in the muscular sense of force the place of application on a larger scale is distinguished by the position of the hand perceiving the force. The internal mechanism of tissue and nerves in one case and that of muscles in the other, through which the perception of places of application of force is obtained, are no doubt different, but the thing perceived is essentially the same—force—the complete discrimination of which involves magnitude of the force, its place of application, and its direction.

なめらかさと粗さの感覚に、生理学者はときに「触覚（tactile sense）」という特別な名を与えてきたが、それは彼らが筋肉の感覚（muscular sense）と呼ぶものと同じくらいはっきりと、力の感覚である。粗さの感覚は、指の皮膚に広がって分かれた作用点での力の感覚であり、一方、筋肉による力の感覚では、より大きな尺度での作用点が、力を感じる手の位置によって見分けられる。力の作用点の知覚を得るのに通る内の仕組みは、一方では組織と神経の、もう一方では筋肉のものであって、たしかに異なる。しかし知覚されるものは本質的に同じ、すなわち力である。力を完全に見分けるには、力の大きさ、その作用点、その向きが含まれる。

### 注2　p.555

> A hundred years ago those deeper philosophers who in their judgment anticipated, or tended to anticipate, what we now know to be the true theory of the nature of heat, had indeed good grounds to be jealous of even the phrase *latent heat.* Maxwell says—“It is worthy of remark that Cavendish, though one of the greatest chemical discoverers of his time, would not accept the phrase *latent heat.* He prefers to speak of the generation of heat when steam is condensed, a phrase inconsistent with the notion that heat is matter, and objects to Black’s term as relating ‘to an hypothesis depending on the supposition that the heat of bodies is owing to their containing more or less of a substance called the matter of heat; and, as I think Sir Isaac Newton’s opinion that heat consists in the internal motion of the particles of bodies much the most probable, I chose to use the expression *heat is generated*’ (*Phil. Trans.*, 1783, quoted by Forbes). We shall not now be in danger of any error if we use latent heat as an expression meaning neither more nor less than this:—
>
> “DEFINITION.—*Latent heat is the quantity of heat which must be communicated to a body in a given state in order to convert it into another state without changing its temperature.*”—Maxwell’s *Theory of Heat*, pp. 72, 73.

百年前、熱の本性について今私たちが真の理論と知っているものを、その判断において先取りした、あるいは先取りしかけていた、より深い哲学者たちは、*潜熱*という言い回しにさえ警戒するもっともな理由を持っていた。マクスウェルはこう言う。「キャヴェンディッシュ（Cavendish）は、その時代の最も偉大な化学の発見者の一人であったが、*潜熱*という言い回しを受け入れようとしなかったことは注目に値する。彼は、水蒸気が凝縮するときの熱の発生（generation）と言うほうを好んだ。これは熱が物質であるという考えと相いれない言い回しである。そして彼はブラックの語に、それが『物体の熱は、物体が熱の物質と呼ばれる実体を多く含むか少なく含むかによる、という仮定に依る仮説』にかかわるとして異を唱え、『また、熱は物体の粒子の内部の運動から成るというアイザック・ニュートン卿（Sir Isaac Newton）の意見がはるかに最もありそうだと私は思うので、私は*熱が発生する*という言い方を使うことにした』と言う（『フィロソフィカル・トランザクションズ（*Phil. Trans.*）』1783 年、フォーブズ（Forbes）の引用による）。今では、潜熱を、次のことより多くも少なくもない意味の言い方として使えば、何の誤りに陥るおそれもない。

「定義。――*潜熱とは、与えられた状態にある物体を、その温度を変えずに別の状態に変えるために、それに伝えなければならない熱量である。*」」――マクスウェル（Maxwell）『熱の理論（*Theory of Heat*）』72, 73 頁。

訳注：注は p.555 の左段の下から右段の下へ続く（右段の下で「of a substance called…」から）。「“DEFINITION.—」は誌面で字下げした新しい行から始まる。誌面では「Maxwell says—“It is worthy…」で開いた二重引用符を閉じる記号が見当たらない（「“DEFINITION.—…temperature.”」の閉じが一つあるだけ）。訳では、マクスウェルの引用が定義の終わりまで続くと読んで、終わりに閉じのかぎ括弧を二つ重ねた。キャヴェンディッシュの言葉の一重引用符は、誌面で「‘to an hypothesis」から「*heat is generated*’」まで一続き。訳では二つに分けて『』で示した。

### 注3　p.556

> The instrument itself is preserved in the *Conservatoire des Arts et Métiers* in Paris. It is described and explained in Maxwell’s *Theory of Heat*, chap. iii.

その器具そのものは、パリの国立工芸院（*Conservatoire des Arts et Métiers*）に保存されている。マクスウェル『熱の理論』第 3 章に記され、説明されている。

訳注：「in Maxwell’s」の「in」は誌面で活字が欠けて「i!」のように見えるが、「in」と起こした。

### 注4　p.556

> *Pogg. Ann.*, Sept. 1870, and *Phil. Mag.*, 871; Maxwell’s *Theory of Heat*, p. 61.

『ポッゲンドルフ年報（*Pogg. Ann.*）』1870 年 9 月、および『フィロソフィカル・マガジン（*Phil. Mag.*）』871；マクスウェル『熱の理論』61 頁。

訳注：「871」は誌面のとおり。年の「1871」の頭の「1」が欠けたものと見える。

### 注5　p.556

> This is chosen because all the most accurate experimental determinations depending on a conventional standard for atmospheric pressure, such as measurements of thermal expansions and specific heats of gases, of latent heat of melting solids in terms of a calorimetric unit depending on the centigrade thermometric scale, of latent heats of vapours, and thermal expansions of mercury and glass, and comparisons of mercury and air thermometers, are those of Regnault, and were made in Paris and calculated and given to the world according to an arbitrary standard atmosphere corresponding to 76 centimetres of mercury there.

これが選ばれるのは、大気の圧力の取り決めた標準に依る、最も正確な実験による決定が、すべてルニョーのものだからである。たとえば、気体の熱膨張と比熱の測定、摂氏の温度の目盛りに依る熱量測定の単位で表した、固体が融けるときの潜熱の測定、蒸気の潜熱の測定、水銀とガラスの熱膨張の測定、水銀温度計と空気温度計の比べなどである。それらはパリで行われ、その地で水銀 76 センチメートルに当たる、任意に取り決めた標準の大気圧に従って計算され、世に出された。

訳注：注の番号は誌面で「3」（p.556 の右段の下）。

### 注6　p.557

> Published in 1799 in *Contributions to Physical and Medical Knowledge, principally from the West of England,* collected by Thomas Beddoes, M.D., and republished in Dr Davy’s edition of his brother’s collected works, vol. ii., London, 1836.

1799 年に、トマス・ベドーズ（Thomas Beddoes, M.D.）の集めた『主としてイングランド西部からの、物理学と医学の知識への寄与』（*Contributions to Physical and Medical Knowledge, principally from the West of England*）に公刊され、デーヴィー博士（Dr Davy）が編んだその兄の著作集の第 2 巻（ロンドン、1836 年）に再録された。

### 注7　p.557

> “An Enquiry concerning the Source of Heat which is excited by Friction” (*Phil. Trans.*, abridged, vol. xviii. p. 286).

「摩擦によって引き起こされる熱の源についての研究」（*Phil. Trans.*、抄録版、第 18 巻、286 頁）。

### 注8　p.557

> Compare quotation from Cavendish, footnote, § 2 above.

上の § 2 の脚注にあるキャヴェンディッシュ（Cavendish）からの引用と比べよ。

### 注9　p.557

> “The result of the experiment is the same if wax, tallow, resin, or any substance fusible at a low temperature be used ; even iron may be fused by collision, as is evident by the first experiment.”

「蝋、獣脂、樹脂、あるいは低い温度で融ける何かの物質を用いても、実験の結果は同じである。鉄でさえ衝突によって融かすことができることは、最初の実験から明らかである。」

### 注10　p.558

> List of titles of, and references to, papers by Dr James Prescott Joule, F.R.S. :—
> “Description of an Electromagnetic Engine,” *Sturgeon Ann. Electr.*, ii., 1838, pp. 122–123 “Description of an Electromagnetic Engine,” *Sturgeon Ann. Electr.*, 1839, pp. 437–439. “On the use of Electromagnets made of Iron Wire for the Electromagnetic Engine,” *Sturgeon Ann. Electr.*, iv., 1839–40, pp. 58–62. “Investigations in Magnetism and Electromagnetism,” *Sturgeon Ann. Electr.*, iv., 1839–40, pp. 131–137. “Description of an Electromagnetic Engine,” *Sturgeon Ann. Electr.*, iv., 1839–40, pp. 203–205. “On Electromagnetic Forces,” *Sturgeon Ann. Electr* , iv., 1839–40, pp. 474–481 ; v., 1840, pp. 187–198, 470–472. “On the Production of Heat by Voltaic Electricity,” *Roy. Soc. Proc.*, iv.. 1840, pp. 280–282. “On the Heat evolved by Metallic Conductors of Electricity, and in the Cells of a Battery during Electrolysis,” *Phil. Mag* , xix., 1841. pp. 260–277 ; *Archives de l’Electr.*, ii., 1842, pp. 54–79 ; *Sturgeon Ann. Electr.*, viii., 1842, pp. 287–301. “On the Electric Origin of the Heat of Combustion,” *Brit. Assoc. Report*, 1842 (pt. 2), p. 31 ; *Archives de l’Électr.*, ii., 1842, pp. 80–102 ; *Phil. Mag.*, xx., 1842, pp. 98–113 ; *Sturgeon Ann. Electr.*, viii., 1842. pp. 302–315. “On the Electrical Origin of Chemical Heat,” *Phil. Mag.*, xxii., 1843, pp. 204–208 ; *Annal. de Chimie*, xvi., 1846, pp. 474–480 ; *Napoli Rendiconto*, iii., 1844, pp. 226–233. “On the Calorific Effects of Magneto-electricity, and on the Mechanical Value of Heat,” *Phil. Mag.*, xxiii., 1843, pp. 263–276, 347–355, 435–443 ; *Annal. de Chimie*, xxxiv., 1852, pp. 504–508 ; *Brit. Assoc. Report*, 1843 (pt. 2), p. 33. “On the Intermittent Character of the Voltaic Current in certain cases of Electrolysis, and on the Intensities of various Voltaic Arrangements,” *Phil. Mag.*, xxiv., 1844, pp. 106–115 ; *Archives de l’Électr.*, iv., 1844, pp. 269–275 ; “On Specific Heat,” *Phil. Mag.*, xxv., 1844, pp. 334–337. “On the Changes of Temperature produced by the Rarefaction and Condensation of Air,” *Roy. Soc. Proc.*, v., 1844, pp. 517–518 ; *Annal. de Chimie*, xxxv., 1852. pp. 118–120 ; *Phil. Mag.*, xxvi., 1845, pp. 369–383. “On the Mechanical Equivalent of Heat,” *Brit. Assoc. Report*, 1845 (pt. 2), p. 31. “On the Existence of an Equivalent Relation between Heat and the ordinary forms of Mechanical Power,” *Phil. Mag.*, xxvii., 1845, pp. 205–207. “On the Heat evolved during the Electrolysis of Water (1843), *Manchester Phil. Soc. Mem.*, vii , 1846, pp. 87–113. “On a new Theory of Heat,” *Manchester Phil. Soc. Mem* , vii., 1846, pp. 111–112. “On a new Method of ascertaining the Specific Heat of Bodies (1845),” *Manchester Phil. Soc. Mem.*, vii., 1846, pp. 559–573. “Expériences sur l’identité entre le calorique et la force mécanique,” *Paris Comptes Rendus*, xxv., 1847, pp. 309–324. “On the Theoretical Velocity of Sound,” *Phil. Mag.*. xxxi., 1847, pp. 114–115. “On the Mechanical Equivalent of Heat as determined by the Friction of Fluids,” *Phil. Mag.*, xxxi., 1847, pp. 173–176 ; *Brit. Assoc. Report*, 1847 (pt. 2), p. 55 ; *Poggen. Annal.*, lxxiii., 1848, pp. 479–484. “On the Mechanical Equivalent of Heat, and on the Constitution of Elastic Fluids,” *Brit. Assoc. Report*, 1848 (pt. 2), pp. 21–22. “On Shooting Stars,” *Phil. Mag.*, xxxii., 1848, pp. 349–351. “Sur l’équivalent mécanique du calorique,” *Paris Comptes Rendus*, xxviii., 1849, pp. 132–135.

ジェームズ・プレスコット・ジュール博士（Dr James Prescott Joule, F.R.S.）の論文の題と所在の一覧。—— 「電磁機関の説明」、*Sturgeon Ann. Electr.*, ii., 1838, pp. 122–123。「電磁機関の説明」、*Sturgeon Ann. Electr.*, 1839, pp. 437–439。「鉄の針金で作った電磁石を電磁機関に使うことについて」、*Sturgeon Ann. Electr.*, iv., 1839–40, pp. 58–62。「磁気と電磁気の研究」、*Sturgeon Ann. Electr.*, iv., 1839–40, pp. 131–137。「電磁機関の説明」、*Sturgeon Ann. Electr.*, iv., 1839–40, pp. 203–205。「電磁気の力について」、*Sturgeon Ann. Electr* , iv., 1839–40, pp. 474–481 ; v., 1840, pp. 187–198, 470–472。「ボルタ電気による熱の発生について」、*Roy. Soc. Proc.*, iv.. 1840, pp. 280–282。「電気の金属の導体と、電気分解のあいだの電池の槽とで生じる熱について」、*Phil. Mag* , xix., 1841. pp. 260–277 ; *Archives de l’Electr.*, ii., 1842, pp. 54–79 ; *Sturgeon Ann. Electr.*, viii., 1842, pp. 287–301。「燃焼の熱の電気的な起源について」、*Brit. Assoc. Report*, 1842 (pt. 2), p. 31 ; *Archives de l’Électr.*, ii., 1842, pp. 80–102 ; *Phil. Mag.*, xx., 1842, pp. 98–113 ; *Sturgeon Ann. Electr.*, viii., 1842. pp. 302–315。「化学的な熱の電気的な起源について」、*Phil. Mag.*, xxii., 1843, pp. 204–208 ; *Annal. de Chimie*, xvi., 1846, pp. 474–480 ; *Napoli Rendiconto*, iii., 1844, pp. 226–233。「磁気電気の熱を生む効果と、熱の力学的な値について」、*Phil. Mag.*, xxiii., 1843, pp. 263–276, 347–355, 435–443 ; *Annal. de Chimie*, xxxiv., 1852, pp. 504–508 ; *Brit. Assoc. Report*, 1843 (pt. 2), p. 33。「電気分解のある場合にボルタ電流がとぎれとぎれになることと、さまざまなボルタ電池の組み方の強さについて」、*Phil. Mag.*, xxiv., 1844, pp. 106–115 ; *Archives de l’Électr.*, iv., 1844, pp. 269–275。「比熱について」、*Phil. Mag.*, xxv., 1844, pp. 334–337。「空気を希薄にしたり凝縮させたりして生じる温度の変化について」、*Roy. Soc. Proc.*, v., 1844, pp. 517–518 ; *Annal. de Chimie*, xxxv., 1852. pp. 118–120 ; *Phil. Mag.*, xxvi., 1845, pp. 369–383。「熱の仕事当量について」、*Brit. Assoc. Report*, 1845 (pt. 2), p. 31。「熱と、ふつうの形の力学的な仕事とのあいだに、当量の関係があることについて」、*Phil. Mag.*, xxvii., 1845, pp. 205–207。「水の電気分解のあいだに生じる熱について（1843）」、*Manchester Phil. Soc. Mem.*, vii , 1846, pp. 87–113。「熱の新しい理論について」、*Manchester Phil. Soc. Mem* , vii., 1846, pp. 111–112。「物体の比熱を確かめる新しい方法について（1845）」、*Manchester Phil. Soc. Mem.*, vii., 1846, pp. 559–573。「熱と力学的な力が同じものであることについての実験」（仏語）、*Paris Comptes Rendus*, xxv., 1847, pp. 309–324。「音の速さの理論値について」、*Phil. Mag.*. xxxi., 1847, pp. 114–115。「流体の摩擦によって定めた熱の仕事当量について」、*Phil. Mag.*, xxxi., 1847, pp. 173–176 ; *Brit. Assoc. Report*, 1847 (pt. 2), p. 55 ; *Poggen. Annal.*, lxxiii., 1848, pp. 479–484。「熱の仕事当量と、弾性のある流体の構成について」、*Brit. Assoc. Report*, 1848 (pt. 2), pp. 21–22。「流れ星について」、*Phil. Mag.*, xxxii., 1848, pp. 349–351。「熱の仕事当量について」（仏語）、*Paris Comptes Rendus*, xxviii., 1849, pp. 132–135。

訳注：題だけを訳し、誌名・巻・年・頁は原文の綴りのまま置いた。Mechanical Equivalent of Heat は本文と同じく「熱の仕事当量」、Mechanical Power は「力学的な仕事」と訳した。
訳注：一覧の中の「“On the Heat evolved during the Electrolysis of Water (1843),」は、誌面では閉じる引用符が無い。「pp. 122–123」のあとにも句点が無い。「Roy. Soc. Proc., iv.. 1840」「Phil. Mag.. xxxi.」の重なった点、「Mem , vii.」の点の前の空き、「Archives de l’Electr.」の最初の一つにアクセントが無いことも、誌面のとおり。

### 注11　p.558

> Joule “On the Mechanical Equivalent of Heat,” *Philosophical Transactions* of 1850.

ジュール「熱の仕事当量について」、*Philosophical Transactions*（1850 年）。

### 注12　p.558

> “New Determination of the Mechanical Equivalent of Heat,” by James Prescott Joule, *Phil. Trans.* for 1878, pp. 365–383.

ジェームズ・プレスコット・ジュール「熱の仕事当量の新たな決定」、*Phil. Trans.*（1878 年）、365–383 頁。

### 注13　p.558

> *Relation des Expériences*. vol. i. p. 748, Paris, 1847.

『実験の報告』（*Relation des Expériences*）、第 1 巻、748 頁、パリ、1847 年。

### 注14　p.560

> This is the principle of the ordinary mercury or spirit thermometer.

これが、普通の水銀温度計やアルコール温度計（spirit thermometer）の原理である。

### 注15　p.560

> For definition of steam see § 17 below.

蒸気（steam）の定義は下の § 17 を見よ。

### 注16　p.561

> An instrument closely resembling that shown in the drawing (fig. 2), but with common air instead of hydrogen, was made for the writer of this article, by Casella, about fifteen years ago, and has been used for illustrations in the natural philosophy class in Glasgow university ever since. It is probably an exceedingly accurate air thermometer. When it was set up in the new lecture-room after the migration to its present locality in 1870, the tube above the manometric liquid column was cleared of air. To do this the instrument must be held in such a sloping position, with the closed end of the tube down, as to allow the bubble of air always found in it to rise and burst in the bulb. If now the instrument is placed in its upright position, the liquid refuses to leave the top of the tube, and it would remain filling the tube (probably, for ever ?) if left in that position. No violence of knocking which has been ventured to try to bring it down has succeeded. To bring it down a bubble of air must be introduced. The bubble must be very small, so that the pressure of the air which fills it may become insensible when this air expands into the space of the tube left above the manometric column after it descends to its proper thermoscopic position. Special experiments made for this article in September 1879 showed that in the nine years during which the instrument had remained undisturbed in the lecture-room a very sensible quantity of air (enough to render the temperature indication about 35° C. too low) had leaked from the bulb through the sulphuric acid into the tube above the liquid column. This air was eliminated, and the instrument reset up for use, an operation completed in a minute at any time if need be. Some careful experiments were then made by Mr Macfarlane to ascertain if the pressure of vapour or gas from the sulphuric acid, in the tube, was sensible, with a happily decisive result in the negative. The bulb was kept at a very constant temperature by cold water ; the uppermost few centimetres of the liquid column, and the whole of the tube above it, were heated to about 100° C. by steam blown through a glass jacket-tube, fitted round it for the purpose. The height of the manometric column remained sensibly unchanged ! Further experiments must be made to ascertain whether or not there is enough of variation of absorption of the air by the sulphuric acid with variation of temperature, and enough of the consequent variation of pressure in the bulb, to vitiate sensibly the thermometric use of the instrument. If, as seems improbable, the answer to this question be unhappily affirmative, a satisfactory negative might be found by substituting hydrogen for common air

図（fig. 2）に示したものによく似た器具で、水素の代わりにふつうの空気を入れたものが、およそ 15 年前にカゼラ（Casella）によってこの項の筆者のために作られ、それ以来グラスゴー大学の自然哲学の授業で例示に使われてきた。それはおそらくきわめて正確な空気温度計である。1870 年に今の所へ移ったあと、新しい講義室に据えたとき、検圧の液柱の上の管から空気を除いた。そうするには、器具を管の閉じた端を下にして傾け、管の中にいつも見られる空気の泡が上っていって球部で弾けるようにしなければならない。そこで器具をまっすぐ立てると、液体は管の頂から離れようとせず、そのままにしておけば管を満たしたままでいるだろう（おそらく、いつまでも？）。それを下ろそうとあえて試みた、どんな激しいたたき方もうまくいかなかった。それを下ろすには、空気の泡を一つ入れなければならない。泡はごく小さくなければならない。そうすれば、液柱が下がって温度を示す本来の位置に着いたあと、泡を満たす空気が液柱の上に残る管の空間に広がったとき、その空気の圧力が感じとれないほどになる。この項のために 1879 年 9 月に行った特別の実験で、器具が講義室で手を触れずに置かれていた 9 年のあいだに、かなりの量の空気（示す温度を約 35° C. 低くするほど）が、球部から硫酸を通って液柱の上の管へ漏れていたことがわかった。この空気を除き、器具を据え直して使えるようにした。この作業は、要るならいつでも 1 分で済む。それからマクファーレン（Macfarlane）氏が、管の中の、硫酸から出る蒸気や気体の圧力が感じとれるほどかどうかを確かめる注意深い実験をいくつか行い、さいわい、はっきりと否という結果を得た。球部は冷たい水でごく一定の温度に保ち、液柱のいちばん上の数センチメートルと、その上の管の全体を、そのために周りにはめたガラスの覆いの管に水蒸気を吹き通して約 100° C. に熱した。検圧の液柱の高さは、感じとれるほどには変わらなかった。さらに、温度の変化につれて硫酸が空気を吸い込む量が変わり、それに伴って球部の圧力が変わることが、器具を温度の測定に使うことを感じとれるほど損なうほどあるかどうかを確かめる実験をしなければならない。もし、ありそうにないことだが、この問いの答えが残念ながら然りであれば、ふつうの空気の代わりに水素を用いることで、満足な否が得られるかもしれない

訳注：脚注の終わりに句点が無いのは誌面のとおり（p.561 右段の脚注の最後の行で終わり、p.562 に続きは無い）。「(probably, for ever ?)」の疑問符の前の空きは誌面のとおり。脚注は p.561 左段の下から右段の下へ続く。manometric は「検圧の」とした。

### 注17　p.562

> *Phil. Trans.* for 1860, p. 325.

*Phil. Trans.* 1860 年、p. 325。

### 注18　p.562

> There is one other objection which, though often stated as very grave against the thermometric use of any other liquid than mercury, we do not admit to be so It is that when the temperature is rapidly sink- [p.563] ing, before becoming stationary, a little of the liquid lags behind the descending free surface, detained on the glass, and, trickling slowly down to rejoin the main column, must be waited for before the stationary temperature can be correctly read. We believe that if a fairly inviscid (or mobile) liquid such as alcohol or ether or butyrate of oxide of methyl be used, there will be practically *no time lost* from this cause, and certainly no accuracy lost when proper care is taken by the observer. The observer must be on his guard against a possibly false steadiness, through the falling of temperature being *momentarily* balanced in its effect on the free surface by the trickling down of liquid from the glass above, when the free surface is still above, or, it may be, has gone down to a little below, the true position for the final temperature.

水銀以外の液体を温度測定に使うことへのたいへん重い異論として、しばしば挙げられながら、われわれはそうとは認めない異論がもう一つある。それは、温度が速く下がって [p.563] いくとき、止まる前に、液体の少しがガラスに留められて、下がっていく自由表面に遅れ、ゆっくりしたたり落ちて主な液柱に戻るので、止まった温度を正しく読む前にそれを待たねばならない、というものである。アルコールやエーテルや酪酸メチル（butyrate of oxide of methyl）のような、かなり粘りの少ない（すなわち動きやすい）液体を使えば、この原因による*時間の損失*は実際上無く、観測者がしかるべき注意を払えば正確さの損失もたしかに無い、とわれわれは考える。観測者は、見かけの静止に用心しなければならない。それは、自由表面が最終の温度の真の位置よりまだ上にあるとき、あるいはひょっとすると少し下まで下がってしまったときに、温度の下がりが自由表面に及ぼす効果が、上のガラスからしたたり落ちる液体によって*一時的に*釣り合わされることで起こりうる。

訳注：「so It is」の間に句点が無いのは誌面のとおり（「so. It is」の誤植と見える）。脚注の印は誌面では本文の「validity²」の ² で、p.562 右段の下から p.563 左段の下へ続く。butyrate of oxide of methyl は本文の methyl butyrate と同じものとして「酪酸メチル」とした。

### 注19　p.563

> ¹ Henceforth, to avoid circumlocutions, the unqualified word “air” will be used to denote atmospheric air taken in any part of the world, and deprived of carbonic acid and whatever vapour of water it may have contained, by aid of hydrated lime, or caustic potash, or some other suitable reagent for removing the carbonic acid, and quicklime, or chloride of calcium, or sulphuric acid, or phosphoric acid, for removing the water.

以下では、回りくどさを避けるため、限定を付けない「空気」の語で、世界のどこでとった大気でもよいが、炭酸を除くための消石灰、苛性カリ、そのほかの適当な試薬と、水を除くための生石灰、塩化カルシウム、硫酸、リン酸によって、炭酸と、含んでいたかもしれない水蒸気（vapour of water）をすべて取り去ったものを表す。

### 注20　p.564

> ¹ Instead of the ·003665 of his normal air thermometer, Regnault states that for his hydrogen thermometer he used ·003652 (which would make the coefficient in formula (2) be 273·82 instead of 272·85). But this must surely be a mistake, as he found ·0036678 for the “coefficient of dilatation” of hydrogen calculated from its increase of pressure in constant volume, and ·0036613 for the coefficient of dilatation observed directly for hydrogen under constant pressures of from 1 to 4 atmos (pp. 78, 80, 91, 115, 116), and he nowhere speaks of having found any smaller value than ·003661 for hydrogen.

ルニョーは、水素温度計には、標準空気温度計の ·003665 の代わりに ·003652 を使ったと述べている（そうすると式 (2) の係数は 272·85 でなく 273·82 になる）。しかし、これはきっと誤りである。彼は、体積一定での圧力の増しから計算した水素の「膨張係数」として ·0036678 を、1 から 4 アトモまでの一定の圧力のもとで水素について直接観測した膨張係数として ·0036613 を得ており（pp. 78, 80, 91, 115, 116）、水素について ·003661 より小さい値を得たとはどこにも述べていないからである。

### 注21　p.564

> ² These experiments were made by finding the weight of mercury contained in each bulb and tube at several different temperatures throughout the range through which it was to be used, and thence calculating the bulks according to the density of mercury for the different temperatures found by his independent investigation of the absolute dilatation of mercury by the hydrostatic method, this method being independent of the expansion of the containing glass or other solid.

これらの実験は、それぞれの球部と管に入る水銀の重さを、使う範囲の全体にわたるいくつかの違う温度で求め、そこから体積を計算することで行った。体積の計算には、彼が水銀の絶対膨張を静水力学的な方法で別に調べて得た、それぞれの温度での水銀の密度を用いた。この方法は、容器であるガラスやほかの固体の膨張によらない。

### 注22　p.565

> ¹ Provided it is never exposed to “browning” temperatures (or temperatures high enough to produce partially destructive distillation of the paper). Instrument makers ignoring this caution have actually made it with graduation extending to such temperatures for kitchen use. The result is that it gets injured to the extent of partially browning the hermetically sealed paper, and befogging the inner surface of the glass envelope, by applying it to test the temperature of melted fat in cooking. For this purpose the simple scientific thermometer with graduation on the glass stem is proper.

ただし、「焦がす」温度（紙の一部を乾留させるほど高い温度）に決してさらさないかぎりである。この注意を無視した器械職人たちは、実際に、台所用としてそうした温度まで目盛りを延ばしたものを作った。その結果、料理で溶けた脂の温度を測るのに使うと、封じ切った紙が一部焦げ、ガラスの覆いの内面が曇るほどに傷む。この用途には、ガラスの管に目盛りを刻んだ簡単な科学用温度計がふさわしい。

### 注23　p.566

> See articles LIQUID. MATTER (PROPERTIES OF), and STEAM.

「LIQUID」〔液体〕、「MATTER (PROPERTIES OF)」〔物質（の性質）〕、「STEAM」〔水蒸気〕の項を見よ。

訳注：「LIQUID.」のあとのピリオドは誌面のとおり（コンマの意と見える）。

### 注24　p.566

> *Ibid.*

同上。

### 注25　p.566

> *Ibia.*

同上。

訳注：誌面のとおり。*Ibid.* の誤植と見える。

### 注26　p.567

> In the case of fall the elevation of temperature is to be regarded as negative; and in this case the “work-ratio” is negative also.

下がる場合には、温度の上昇は負と見なす。そしてこの場合には「仕事比」も負である。

### 注27　p.570

> ¹ Practically, the best ordinary chemical means of preparing sulphurous acid, as from sulphuric acid by heating with copper, might be adopted in preference to burning sulphur.

¹ 実際には、硫黄を燃やすよりも、亜硫酸を作るふつうの化学的な方法のうち最もよいもの、たとえば硫酸を銅とともに熱して作る方法を採ってもよい。

### 注28　p.570

> ² This function is of great importance in practical thermodynamics: multiplied by *t*<sub>0</sub>, it is equal to the excess of the energy of the substance above its motivity. Motivity (defined by Sir Wm. Thomson, *Proceedings R.S.E.*, 1879) is the amount of work obtainable by letting the substance pass from the state (*p*, *v*) in which it is given to the zero condition (*p*<sub>0</sub>, *v*<sub>0</sub>), without either taking in heat from or giving out heat to matter at any other temperature than *t*<sub>0</sub>. See THERMODYNAMICS.

² この関数は、実用の熱力学で非常に重要である。これに *t*<sub>0</sub> を掛けたものは、物質のエネルギーがその動力能（motivity）を上回る分に等しい。動力能（ウィリアム・トムソン卿〔Sir Wm. Thomson〕が『エディンバラ王立協会紀要』〔*Proceedings R.S.E.*〕1879 年で定義した）とは、物質を、与えられた状態 (*p*, *v*) からゼロの状態 (*p*<sub>0</sub>, *v*<sub>0</sub>) へ、*t*<sub>0</sub> 以外のどの温度の物質とも熱を受け取ることも与えることもなしに移すことで得られる仕事の量である。「熱力学」の項を見よ。

訳注：motivity は「動力」「原動力」とも訳せる。R.S.E. は Royal Society of Edinburgh の略。THERMODYNAMICS は誌面では小さな大文字。

### 注29　p.572

> <sup>1</sup> *Transactions Royal Society*, June 1853, June 1854, June 1860, and June 1862.

『王立協会紀要』（*Transactions Royal Society*）、1853 年 6 月、1854 年 6 月、1860 年 6 月、1862 年 6 月。

### 注30　p.572

> <sup>2</sup> Joule and Thomson, *Transactions Royal Society*, June 1860.

ジュールとトムソン、『王立協会紀要』、1860 年 6 月。

### 注31　p.573

> <sup>1</sup> Investigated in § 61 below.

下の § 61 で調べる。

訳注：表の見出しの「mean」に付いた印の注で、誌面では表のすぐ下に置かれている。

### 注32　p.575

> Common air is inadmissible because even at ordinary temperatures its oxygen attacks mercury. The film of oxide thus formed would be very inconvenient at the surface of the mercury caulking, round the base of the piston, and on the inner surface of the glass tube, to which it would adhere. Besides sooner or later the whole quantity of oxygen in the air must be diminished to a sensible degree by the loss of the part of it which combines with the mercury. So far as we know, Regnault did not complain of this evil in his use of common air in his normal air thermometer (see §§ 24, 25 above), nor in his experiments on the expansion of air (*Expériences*, vol. i.), though probably it has vitiated his results to some sensible degree. But he found it to produce such great irregularities when, instead of common air, he experimented on pure oxygen that from the results he could draw no conclusion as to the expansion of this gas (*Expériences*, vol. i. p. 77). Another reason for the avoidance of air or other gas containing free oxygen is to save the oil or other liquid which is interposed between it and the mercury of the manometer from being thickened or otherwise altered by oxidation.

ふつうの空気は使えない。ふつうの温度でも、その酸素が水銀を侵すからである。そうしてできる酸化物の膜は、ピストンの根もとを囲む水銀の目止めの面と、ガラス管の内面（膜はそこに付く）とで、たいへん具合が悪い。そのうえ、遅かれ早かれ、空気の中の酸素の全量が、水銀と化合した分を失うことで、感じられるほど減るにちがいない。われわれの知るかぎり、ルニョー（Regnault）は、標準の空気温度計（上の §§ 24, 25 を見よ）でふつうの空気を使ったときにも、空気の膨張の実験（*Expériences*, 第 1 巻）でも、この害を訴えていない。ただし、おそらくそれは、彼の結果をいくらか感じられるほど損なっている。しかし彼は、ふつうの空気の代わりに純粋な酸素で実験したとき、この害がたいへん大きな不規則を生むことを見いだし、その結果からこの気体の膨張について何の結論も引き出せなかった（*Expériences*, 第 1 巻 p. 77）。空気など遊離の酸素を含む気体を避けるもう一つの理由は、気体と圧力計の水銀とのあいだにはさむ油などの液体が、酸化で粘りが増したり、ほかに変わったりしないようにすることである。

### 注33　p.575

> This screw is to be so well fitted in the iron sole-plate as to be sufficiently mercury-tight without the aid of any soft material, under such moderate pressure as the greatest it will experience when the pressure chosen for the thermometric gas is not more than a few centimetres above the external atmospheric pressure. When the same plan of apparatus is used for investigation of the expansion of gases under high pressures, a greased leather washer may be used on the upper side of the sole in the screw-hole plate, to prevent mercury from escaping round the screw. It is to be remarked that in no case will a little oozing out of the mercury round the screw while it is being turned introduce any error at all into the thermometric result ; because the correctness of the measurement of the volume of the gas depends simply on the mercury being brought up into contact with the bottom of the piston, and not more than just perceptibly up between the piston and volumetric tube surrounding it.

このねじは、鉄の底板によくはめて、柔らかい詰め物の助けなしに、水銀が十分漏れないようにする。温度測定の気体に選ぶ圧力が外の気圧より数センチメートル高いだけのとき、ねじが受ける最大の圧力くらいの、ほどほどの圧力のもとでのことである。同じ組み方の装置を高い圧力のもとでの気体の膨張を調べるのに使うときは、ねじ穴の板の底の上側に、油を塗った革の座金を使って、水銀がねじのまわりから漏れ出ないようにしてもよい。注意しておくと、ねじを回しているあいだに水銀がねじのまわりから少しにじみ出ても、温度測定の結果にはどんな誤りもけっして入らない。気体の体積の測定の正しさは、ただ、水銀がピストンの底に触れるまで上げられ、ピストンとそれを囲む容積の管とのあいだには、かろうじてそれとわかる程度より上には入らないことだけにかかっているからである。

訳注：「the sole in the screw-hole plate」は誌面のとおり。「the screw-hole in the sole-plate」の意かと見えるが、直さずに訳した。

### 注34　p.578

> ¹ A translation into English by Freeman has been recently published, in 1 vol. 8vo, by the Cambridge University Press, 1879.

フリーマン（Freeman）による英訳が、最近、ケンブリッジ大学出版局（Cambridge University Press）から八折判一巻で出された（1879 年）。

訳注：1879 年は誌面のとおり。フリーマン訳の初版は 1878 年に出ている。

### 注35　p.578

> ² *Annales de Chimie et de Physique*, Paris, 1841.

『化学・物理学年報』（*Annales de Chimie et de Physique*）、パリ、1841 年。

### 注36　p.578

> ³ In Ångström’s own statement the unit quantity of heat is that required to raise 1000 grammes of water 1°. The conduction is reckoned per square metre of the copper plate per second of time, and the unit chosen for the rate of variation of temperature across the plate is 1° per millimetre. To reduce his numbers to the C. G. S. system we must therefore multiply by 10<sup>3</sup> × 10<sup>−4</sup> × 10<sup>−1</sup> = 10<sup>−2</sup>.

オングストローム自身の記述では、熱量の単位は 1000 グラムの水を 1° 上げるのに要する熱量である。伝導は銅板の 1 平方メートルあたり、時間の 1 秒あたりで数え、板を横切る温度の変わり方の割合の単位には 1 ミリメートルあたり 1° を選んでいる。したがって、彼の数を C. G. S. の体系に直すには、10<sup>3</sup> × 10<sup>−4</sup> × 10<sup>−1</sup> = 10<sup>−2</sup> を掛けなければならない。

### 注37　p.579

> ¹ This result was published by Péclet in 1853, in a work entitled *Nouveaux documents relatifs au chauffage et à la ventilation.*

この結果は、ペクレが 1853 年に『暖房と換気に関する新しい資料』（*Nouveaux documents relatifs au chauffage et à la ventilation*）と題する著作で発表した。

### 注38　p.580

> ¹ The first paper is marred unhappily by two or three algebraic and arithmetical errors. One algebraic error is very disturbing to a careful reader, and might even to a hasty judgment seem to throw doubt on the validity of the experimental use which is made of the formulæ. There is, however, no real foundation for any such doubt. The following little correction suffices to put the matter right. For the general term as printed in Ångström’s paper read
>
> ε<sup>−<i>xg<sub>i</sub></i>√<i>i</i></sup> sin(2<i>i</i>π<i>t</i>/T − <i>xg</i>′<sub><i>i</i></sub>√<i>i</i> + β′),
>
> with the following values for <i>g<sub>i</sub></i>, <i>g</i>′<sub><i>i</i></sub> :—
>
> <i>g<sub>i</sub></i> = √(√(π<sup>2</sup>/(K<sup>2</sup>T<sup>2</sup>) + H<sup>2</sup>/(4K<sup>2</sup><i>i</i><sup>2</sup>)) + H/(2K<i>i</i>)) ;
> <i>g</i>′<sub><i>i</i></sub> = √(√(π<sup>2</sup>/(K<sup>2</sup>T<sup>2</sup>) + H<sup>2</sup>/(4K<sup>2</sup><i>i</i><sup>2</sup>)) − H/(2K<i>i</i>)) ;
>
> instead of these formulæ without the <i>i</i>, as Ångström gives them. Here we see that <i>g<sub>i</sub>g</i>′<sub><i>i</i></sub> = π/KT ; and it is the product <i>g<sub>i</sub>g</i>′<sub><i>i</i></sub> that Ångström uses in his experimental application, not the separate values of either <i>g<sub>i</sub></i> or <i>g</i>′<sub><i>i</i></sub>. Hence no error is introduced by his having overlooked that <i>g<sub>i</sub></i> is not equal to <i>g</i><sub>1</sub> except for <i>i</i> = 1.

最初の論文は、残念なことに、代数と算術の誤りが二つか三つあって損なわれている。代数の誤りの一つは、注意深い読者をひどく戸惑わせるもので、急いで判断すると、式を実験に使うことの正しさに疑いを投げかけるようにさえ見えるかもしれない。しかし、そのような疑いには本当の根拠は無い。次の小さな直しで、事を正すのに足りる。オングストロームの論文に印刷された一般の項を、次のように読む。

ε<sup>−<i>xg<sub>i</sub></i>√<i>i</i></sup> sin(2<i>i</i>π<i>t</i>/T − <i>xg</i>′<sub><i>i</i></sub>√<i>i</i> + β′)

ここで <i>g<sub>i</sub></i>、<i>g</i>′<sub><i>i</i></sub> には次の値を当てる。

<i>g<sub>i</sub></i> = √(√(π<sup>2</sup>/(K<sup>2</sup>T<sup>2</sup>) + H<sup>2</sup>/(4K<sup>2</sup><i>i</i><sup>2</sup>)) + H/(2K<i>i</i>))
<i>g</i>′<sub><i>i</i></sub> = √(√(π<sup>2</sup>/(K<sup>2</sup>T<sup>2</sup>) + H<sup>2</sup>/(4K<sup>2</sup><i>i</i><sup>2</sup>)) − H/(2K<i>i</i>))

オングストロームが与えている、<i>i</i> の無い形の式の代わりにこれを使う。ここで <i>g<sub>i</sub>g</i>′<sub><i>i</i></sub> = π/KT であることがわかる。オングストロームが実験に当てはめて使うのは積 <i>g<sub>i</sub>g</i>′<sub><i>i</i></sub> であり、<i>g<sub>i</sub></i> と <i>g</i>′<sub><i>i</i></sub> の別々の値ではない。したがって、<i>i</i> = 1 のとき以外は <i>g<sub>i</sub></i> が <i>g</i><sub>1</sub> に等しくないことを彼が見落としたことによって、誤りは入らない。

訳注：誌面では内側の根号は π<sup>2</sup>/(K<sup>2</sup>T<sup>2</sup>) + H<sup>2</sup>/(4K<sup>2</sup><i>i</i><sup>2</sup>) の二つの項にかかり、外側の根号は全体にかかる。最後の文の初めの <i>g<sub>i</sub></i> は、誌面では添字が下がりきらず <i>gi</i> のように組まれている。

### 注39　p.581

> These results are, like those given above in this section, expressed in terms of the foot and minute, but the unit of heat employed is the amount of heat required to raise the temperature of a cubic foot of the substance by 1°. In other words, these results are “diffusivities” (§ 82) in square feet per minute.

これらの結果は、この節で上に挙げたものと同じく、フィートと分で表してあるが、使っている熱の単位は、その物質 1 立方フィートの温度を 1° 上げるのに要る熱量である。言いかえれば、これらの結果は、毎分の平方フィートで表した「拡散率」（§ 82）である。

### 注40　p.581

> Wiedemann’s (late Poggendorff’s) *Annalen*, 1880, No. 1.

ヴィーデマン（Wiedemann）の（もとポッゲンドルフ〔Poggendorff〕の）『年報（*Annalen*）』1880 年、第 1 号。

### 注41　p.581

> *Proc. Roy. Soc.*, May 1855, Wm. Thomson “On the Theory of the Electric Telegraph.”

*Proc. Roy. Soc.*（『王立協会紀要』）1855 年 5 月、ウィリアム・トムソン「電信の理論について（On the Theory of the Electric Telegraph）」。

### 注42　p.582

> Instructive as to the proportion of carbonic acid in air at different heights, proving its approximate uniformity due to convection, not to diffusion.

さまざまな高さの空気の中の炭酸の割合について教えるところがある。その割合がほぼ一様であるのは、拡散によるのでなく対流によることを示す。

訳注：表 B の行「Carbonic acid through air」に付いた、表の下の注 1。

### 注43　p.582

> Instructive as to geological theories respecting terrestrial temperature.

地球の温度にかかわる地質学の理論について教えるところがある。

訳注：表 B の行「underground strata」に付いた、表の下の注 2。

### 注44　p.582

> Instructive as to theories respecting the saltness of the sea.

海の塩からさにかかわる理論について教えるところがある。

訳注：表 B の行「Common salt through water」に付いた、表の下の注 3。

### 注45　p.582

> Abridged from Clarke’s *Constants of Nature.*

クラーク（Clarke）の『自然の定数（*Constants of Nature*）』から抜き出して縮めた。

訳注：表 I の題に付いた注 1。

### 注46　p.582

> Where only one number is given for the range in this and the following table, the corresponding statement is to be understood as applying through a small range on either side of the number stated.

この表と次の表で、範囲に数が一つだけ示してある所は、その記述が、示した数の両側の小さな範囲にわたって当てはまると解されたい。

訳注：表 I の見出し「Range.」に付いた注 2。

### 注47　p.584

> <sup>1</sup> Abridged from Clarke’s *Constants of Nature.*

クラーク（Clarke）『自然の定数』（*Constants of Nature*）から抜き出して縮めた。

### 注48　p.586

> <sup>1</sup> This result has been accidentally printed ·00000116 in some impressions of vol. vii. p. 217.

この結果は、第 vii 巻 217 頁のいくつかの刷りで、誤って ·00000116 と印刷された。

訳注：「vol. vii.」は、この事典（第 9 版）の第 7 巻の意と読める（表 IX の物質の拡散率の典拠にも「art. DIFFUSION, vol. vii.」とある）。

### 注49　p.588

> This is Fourier’s (<i>i</i>) of Art. 374 for the case of <i>f</i>(<i>x</i>) a periodic function.

これは、<i>f</i>(<i>x</i>) が周期関数の場合の、フーリエの第 374 項の (<i>i</i>) である。

訳注：括弧の中の字は斜体の <i>i</i>。誌面の脚注の印は ¹（式 (23) の番号に付く）。

### 注50　p.588

> *Quarterly Journal of Mathematics* for 1857 ; Note by Cayley on an article by W. Thomson, entitled “On the Calculation of Transcendents of the form, ∫<sub>0</sub><sup><i>x</i></sup>∊<sup>−<i>x</i><sup>2</sup></sup><i>f</i>(<i>x</i>)<i>dx</i>.”

『季刊数学雑誌』（*Quarterly Journal of Mathematics*）1857 年。W. トムソンの論文「∫<sub>0</sub><sup><i>x</i></sup>∊<sup>−<i>x</i><sup>2</sup></sup><i>f</i>(<i>x</i>)<i>dx</i> の形の超越関数の計算について」へのケイリーの覚え書き。

訳注：誌面の脚注の印は ²。
