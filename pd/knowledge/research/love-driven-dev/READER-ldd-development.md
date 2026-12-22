---
title: Love駆動開発：開発とは
issue: #277
status: 読み物「Love駆動開発と呼びたいもの β」を目次と部品に分ける設計（PLAN-split-into-parts.md）の §5 の順 6。開発という語の概念ページ（標準ライブラリ・pdTerm）を立て、第七部の章「開発とは、何を指すか」を、概念ページの部品の順に組み直して移した（2026-12-23）。節「Love駆動開発は、やり方の名前なのか」は、Love駆動開発の定義のページにある。
date: 2026-12-23
---

<div class="reader-lead glow-card" id="ldv-gist"><span class="reader-lead__label">ざっくりいうと</span>
<p>このページは、pjdhiro の問いと見方を Claude がまとめ、辞書と研究に照らして、開発という概念を解説しています。</p>
<p>問い：開発とは、何を指すのでしょうか。</p>
<p>今のところの答え：意図して進めるものも、意図しないまま育つものも、変わっていくものも、開発に入れます。</p>
<p>骨格：辞書での言われ方から始め、意図・コントロール・意識を研究に照らし、プロジェクトや創造との関係を見て、一旦の定義と、その広さを置きます。</p>
</div>

<p class="reader-summary__title">概要</p>

<p class="reader-lead"><span class="reader-lead__label">問い</span>「事業開発」という言葉は、事業を意図して起こし、思うように進めていく行為を思わせます。開発は、本当にそのように進んでいるのでしょうか。</p>

<div class="reader-lead"><span class="reader-lead__label">今の答え</span>
<p>構想し、計画し、実行する、という並びは、起きていることの中から、人が意識して関われるところを取り出して書いたものです。このページでは、その並びに書かれていない過程も含めた全体を、開発と呼びます。</p>
</div>

<!--UML:class 開発-->

<!--FIGURE:ldd-development-definition-->

## 開発は、これまでどう言われてきたか

<!--CP:sayings-->
<!--OPEN-->

国語辞典の「開発」は、森林や荒れ地を切り開いて田畑にすること、天然資源を生かして産業を興すこと、新しい技術や製品を考え出して実用化すること、知恵や能力を引き出すこと、を指します。ここに挙げた語義では、人が主語に立ち、土地や資源や製品を意図して変えていく行為として書かれています。同じ辞書には、物事が開き始まる、という語義も並んでいます。
<!--UML:attr 辞書の語義 | 人が土地や資源や製品を変えていく行為。物事が開き始まる意味もある | 教科書の事実-->

## 開発という語は、どこから来たか

<!--CP:origin-->
<!--OPEN-->

古い使い方には、別の向きも残っています。古くは「かいほつ」とも読まれ（同じ辞書は、明治十年前後から「かいはつ」が普通になったと見ています）、『正法眼蔵』には、修行者が典座に「開発せられて大悟せり」という用例があります。人が開き導かれる側に立つ使い方です。英語の develop も、他動詞では開発、自動詞では発展を意味する、と百科事典は書いています。

## なぜ、開発という語が切り出されたのか

<!--CP:why-cut-out-->
<!--OPEN-->

辞書に挙げられた語義の多くは、人が意図して変えていく行為でした。pjdhiro は、計画どおりに進める、という当たり前を、こう問い直しています。

<a id="ldd-development"></a><strong>pjdhiro の問い：</strong>たとえば、事業開発という作業は、本当に意図し、コントロールされ、意識的に可能でしょうか？

構想し、計画し、実行する、という並びは、起きていることの中から、人が意識して関われるところを取り出して書いたものです。その並びが進んでいる同じ時間に、並びに書かれていない過程も進んでいます。その中には、まだ起きていない、起きるであろうことや、起きるかもしれないことも入っています。

🚧 この語が、どんな文脈の中で今の使い方になったのかは、工事中です。

## 開発は、意図し、コントロールされ、意識的に進むのか

<!--CP:research-->
<!--OPEN-->

<a id="ldd-development-research"></a>研究の側から見ると、意図・コントロール・意識の三つとも、言葉が思わせるほど確かではなさそうです。

三つを、順に見ます。

- **意図**：ミンツバーグとウォーターズ（1983 年）は、意図して実現した戦略、意図したが実現しなかった戦略、意図していなかったのに形をとった戦略（創発的戦略）を分けました。ミンツバーグは 1994 年に、戦略はどれも創発の性質をいくらか帯びる、とも書いています。
- **コントロール**：ナイト（1921 年）は、確率で見積もれる「リスク」と、確率さえ分からない「不確実性」を分けました。そして、事業の利潤はこの不確実性を引き受けるところから生まれる、と考えました。
- **意識**：ワイクら（1999 年）は、人は動き出してから、その結果を手がかりに、何が起きているのかを振り返って見いだす、と書きました。pjdhiro は、ここがジョブズのスピーチの「[点と点は、振り返ってつながる](love-driven-dev.html#ldd-dots)」に似ていると見ています。ワイクらの論文は、ワイクがくり返し引いてきた話も紹介しています。アルプスの吹雪で道を失ったハンガリーの小さな部隊が、一人の見つけた地図で落ち着き、地図を頼りに帰り着きます。送り出した中尉がその地図を見ると、ピレネー山脈の地図でした。ワイクは、道に迷ったときは、動き出させてくれるなら、どんな地図でもよい、と読んでいます。ただし、この話は、ノーベル賞学者のセント＝ジェルジが語ったものを、詩人ホルブが 1977 年に詩にしたもので、実際にあった出来事かどうかは確かめられていません（バスベルとグラハム、2006 年）。ウェグナー（1999 年・2003 年）は、「自分がやった」という感じそのものが、考えと行為の関係から心が推し量って組み立てる解釈かもしれない、と論じています。

こうして並べると、「事業開発」は、起きたことをあとから一本の物語に整えた呼び名、という面を持っているのかもしれません。同時に、ナイトの区別で見ると、事業は、確率さえ分からない先を引き受けながら進められてもいます。その物語に入らなかったもの、物語の手前で動いていたものを、このページは問います。同じ形は、一人の中でも、人の集まりでも、社会でも現れます。

### 意図した戦略と、意図されないまま実現した戦略

意図して進めるものと、意図しないまま形をとるものの両方を見る見方は、戦略の研究にもあります。ミンツバーグとウォーターズは、1983 年の章で、戦略の定義を四つ挙げました。そのうちの二つが、先に立てる計画としての戦略と、組織の決定や行動の流れに見られるパターンとしての戦略です。パターンとしての戦略は、意図に関わる定義ではなく、実現したこと、つまり組織で実際に起きたことに関わる定義だ、と二人は書いています。

二人は、この二つの定義を組み合わせて、三つの戦略を一枚の図に描きました。意図して、そのとおりに実現した戦略。意図したけれど、実現しなかった戦略。とくに意図されないまま、パターンとして実現した戦略（創発的戦略）です。

二人が追ったのは、会社、新聞社、大学、政府の機関のような組織の戦略です。pjdhiro が開発という言葉で指す範囲は、組織に限らず、一人の中の変化にも、家族にも、社会の動きにも及びます。
<!--UML:genset 言い方 | 辞書の開発・戦略の研究・このサイトの一旦の定義 | このサイトの一旦の定義-->

## 開発は、プロジェクトや創造と、どういう関係か

<!--CP:neighbors-->
<!--OPEN-->

<a id="ldd-development-relation"></a>では、開発は、プロジェクトや創造と、どういう関係にあるのでしょうか。

このページでは、三つは、一つの出来事に別々の側から触れた名前として読めます。元の読み物の最初の問いで、プロジェクトは生きることと並べて問われていて、事業に限らず、人生も家族も入ります。創造は、場 → 波 → 縁 → 渦 → 束 と進む、物事が生まれる形です。開発は、その形が駆動源に駆動されて進んでいくことです。どの名前も当たっていて、どれも全体ではないので、このページは三つの関係を一つに定めません。
<!--UML:assoc プロジェクト | 一つの出来事に、別の側から触れた名前-->
<!--UML:assoc 創造 | 一つの出来事に、別の側から触れた名前-->

<details><summary>詳しく — 一般に言う三つの関係と、このページの読み方</summary>

プロジェクトと計画の、今の所の定義は次のとおりです。詳しくは「[プロジェクトデザイン概論](susumekata.html#ps-definitions)」にあります。

- [プロジェクト](susumekata.html#ps-project)：独自の成果とその先の価値に向けて、始まりと終わりを区切って行う取り組みです。そのために人が一時的に集まる組み方として見ることも、先に立てる計画として見ることもあります。
- [計画](susumekata.html#ps-plan)：行う前に、目指すものと、そこへ向かう手段や順序を考えておくこと、またその考えの中身です。段階に分けて形式化した手続きは、計画の一つの形と見ます。

創造は、辞書では「新しいものを自分の考えや技術などで初めてつくりだすこと」と、「神が宇宙、万物をつくること」です。

三つは、入れ子のように置かれることがあります。たとえば製品開発のプロジェクトなら、プロジェクトは、始まりと終わりと目標のある計画の枠です。開発は、その中で新しいものを実用化していく行為で、創造は、新しいものを初めて生み出すことです。この置き方では、どれも、意図する主体（人、または神）の行為として語られます。

この段を読んで、pjdhiro は、計画という言葉のイメージが共有できないことを挙げました。

<a id="ldd-plan-word"></a><strong>pjdhiro の見方：</strong>「始まりと終わりと目標のある計画」というのが、初めて取り組む時の理想を指すのか、何年もやってきたルーチンなのか、計画という用語は心理的なものがあると思う。環境を支配したい、どこかに責任を置きたい、合意したいとか。誰しもがうっすら気づいていたことを、PMBOK7は、予測型と適応型として、現実に即した。都合の悪い人たちもいただろうに。例えるなら、人生というプロジェクトで、計画を立てることの意義を、それぞれがどう思っているんだろうか。当てにならないと思う自分もいれば、そうあってほしいと願うことでエネルギーになる人もいるだろう。

このページでは、人は行為の主語であるとともに、出来事の中で巻く一つの渦でもあります。区切りも違います。一般のプロジェクトは、始まりと終わりを区切ります。このページの表では、開発の始まりも終わりも一つには決まりません。「[創造とは](https://uminomae.github.io/project-design-theory/cs/)」の五段階では、束はまた次の場になり、統合に至らずに場へ戻ることもあります。創造とはは、五段階を、人の考えや技術に限らず、物質も現象も心も含めて、存在が生まれてくる過程として書いています。

</details>

## 開発の陰に隠れる細かな事柄

<!--CP:shadow-details-->
<!--OPEN-->

構想・計画・実行の並びからこぼれやすい所を、三つに分けて見ます。

### 開発は、いつ始まり、いつ終わるのか

構想し、計画し、実行する、という並びには、始まりと終わりを置くことができます。期日を決め、区切りを付けると、進み具合を確かめられます。けれど、その区切りは、起きていることの中から人が切り取って付けたものです。並びに書かれていない過程は、区切りの前から始まり、区切りのあとも続いています。

始まりは、多くの場合、あとから見えます。元の読み物の「[何がプロジェクトを動かしているのか](love-driven-dev.html#ldd-question)」の章で見たとおり、一人の中で準備がもう始まっていたかのように、振り返って点と点がつながることがあります。場が先に揺らいでいて、それに乗って動き出すこともあります。

終わりも、一つには決まりません。「創造とは」は、束を、渦どうしが影響し合い、新しい形として残る集まりと置き、それがまた次の場になる、と書いています。pjdhiro も、束には、完成や成果物の面と、方向や集まりとして次の場を支える面の、両方があると見ています。衝突が結びつきに至らず、片方が勝つことや、場に戻って次の対立を待つ状態になることもある、とも見ています。

ほどけたり、離れたり、戻ったりすることも、このページでは開発に入れます。

<a id="ldd-development-when"></a><strong>pjdhiro の見方：</strong>深さ優先探索アルゴリズムのようなイメージです。ハズレを前提に全探索していくようなことがあると思います。完璧ではありません。しかし、後の意思決定に反映されます。言語でくくるなら「経験」や「失敗」と呼ばれたりします。開発に必要な資源という意味です。

深さ優先探索は、一つの道を行き止まりまで進み、行き止まりなら手前に戻って次の道を探す、という探し方です。
<!--UML:attr 始まりと終わり | 一つには決まらない | 視点の論理-->

### 手順と、構想や計画への構え

pjdhiro は、手順の定義に、無意識にやってしまうことも含めています。暗黙のこと、非合理的なこと、感情や意欲も過程に入れ、心の準備のように定量化できないものも、手順に含めたいと考えています。

構想や計画について、pjdhiro は、構想も計画も意味がない、むしろ逆効果の場合もある、不要な場合もある、必要な場合もある、という構えでいます。構想や計画は人間の感情が欲するだけ、というくらいの視点も持っています。

この構えについて、pjdhiro は、当てる語を一つ挙げました。

<a id="ldd-taisho"></a><strong>pjdhiro の見方：</strong>これに関しては、対処という語が良いのではないかと思ってます。今のところ。

対処は、すでに起きたことだけに向くのではありません。pjdhiro は、構想を、起きていることだけでなく、起きるであろうことや、起きるかもしれないことまで含めて行うものと見ていて、まだ起きていないことへの対処を、不確実性への対処と言い表しています。

### 人生や家族というプロジェクトでも

開発は、事業に限りません。人生や家族というプロジェクトでも、一人の中でも、人の集まりでも、社会でも、構想・計画・実行の並びに書かれていない過程は進んでいます。pjdhiro のこの一年の作業も、その一例と読めます。分析のつもりで始めた作業の中で、書いていた本人のほうが変わっていきました（参考：[なぜこの問いに来たか — 背景と経緯](love-driven-dev.html#ldd-background)の「私というアプリ」）。

## 開発を、一旦どう定義するか

<!--CP:definition-->
<!--OPEN-->

ここまでで、辞書の「開発」の語義の多くが意図して進める行為を指すことと、その意図が言葉の思わせるほど確かではなさそうなことを見ました。では、開発を、一旦どう定義できるでしょうか。

このページは、意図して進めるものも、意図しないまま育つもの、変わっていくものも、開発に入れます。まだ起きていない、起きるであろうことや、起きるかもしれないことも入ります。動かしているつもりの人も、その全体の中にいます。pjdhiro は、そのことを次のように言います。
<!--UML:attr 指すもの | 意図して進めるものも、意図しないまま育つものも、変わっていくものも | 視点の論理-->
<!--UML:constraint 開発を、意図して進める部分だけと読まない-->

<strong>pjdhiro の見方：</strong>私が気づいていない私と私の周りの環境によって開発されていく　という現象なんです。主体は私ですが。

<a id="ldd-asis-tobe"></a>この見方を、今の姿（as-is）と目指す姿（to-be）を比べる分析の形を借りて、図にしてみます。そのときどきの私が思う私は、どの点でも、目的地へ向かっています。振り返って点と点をつなぐと、Love と呼びたいものに引き寄せられていた道が見えてきます。ギャップは、今と目的地の距離としてはじめからあるのでなく、そのときどきの向きと、あとから見える道とのあいだに生まれます。

<figure class="glow-card reader-figure" data-zoom data-zoom-title="その時は目的地へ、振り返ると引き寄せられていた（図は Claude が描いたもの）"><svg class="fig-wide" viewBox="0 0 680 380" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="四つの時点の点が左から並ぶ。どの点でも、短い点線の矢印は右上の目的地を指している。点どうしは、あとから一本の点の線でつながり、右下の、Love と呼びたいもののくぼみへ下りていく。三つめの点で、矢印と点の線のあいだの角にギャップの印がある。"><defs><marker id="ldd-asis-arrow" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M2 1L8 5L2 9" fill="none" stroke="var(--navy)" stroke-width="1.6"/></marker></defs><g fill="none" stroke="var(--coral)" stroke-width="1"><circle cx="572" cy="312" r="62" fill="var(--coral)" fill-opacity=".1" stroke-opacity=".35"/><circle cx="572" cy="312" r="38" stroke-opacity=".55"/><circle cx="572" cy="312" r="14" fill="var(--coral)" fill-opacity=".35"/></g><text x="676" y="244" text-anchor="end" font-size="15" fill="var(--coral)">Love と呼びたいもの</text><path d="M640,120 V82 l22,8 -22,8" fill="var(--navy)" stroke="var(--navy)" stroke-width="1.5"/><text x="676" y="142" text-anchor="end" font-size="16" fill="var(--navy)">目的地（to-be）</text><polyline points="80,140 220,160 350,205 470,260 556,302" fill="none" stroke="var(--ink)" stroke-width="1.8" stroke-dasharray="1 6" stroke-linecap="round"/><g stroke="var(--navy)" stroke-width="1.6" stroke-dasharray="4 3" marker-end="url(#ldd-asis-arrow)"><line x1="80" y1="140" x2="140" y2="138"/><line x1="220" y1="160" x2="280" y2="154"/><line x1="350" y1="205" x2="408" y2="188"/><line x1="470" y1="260" x2="516" y2="222"/></g><path d="M350,205 L398,191 A50,50 0 0 1 394,225 Z" fill="var(--gold)" fill-opacity=".25"/><path d="M398,191 A50,50 0 0 1 394,225" fill="none" stroke="var(--gold)" stroke-width="2.4"/><text x="416" y="240" font-size="16" font-weight="700" fill="var(--gold)">ギャップ</text><g fill="var(--ink)"><circle cx="80" cy="140" r="5"/><circle cx="220" cy="160" r="5"/><circle cx="350" cy="205" r="5"/><circle cx="470" cy="260" r="5"/></g><text x="80" y="120" text-anchor="middle" font-size="15" fill="var(--mute)">そのとき 1</text><text x="220" y="140" text-anchor="middle" font-size="15" fill="var(--mute)">2</text><text x="350" y="185" text-anchor="middle" font-size="15" fill="var(--mute)">3</text><text x="470" y="290" text-anchor="middle" font-size="15" fill="var(--mute)">4</text><text x="40" y="40" font-size="16" fill="var(--navy)">そのときの私が思う私（as-is）：どの点でも、目的地へ向かっている</text><text x="40" y="340" font-size="16" fill="var(--ink)">振り返ると：点と点がつながり、引き寄せられていた</text><text x="40" y="362" font-size="15" fill="var(--mute)">ギャップは、そのときどきの向きと、あとから見える道のあいだに生まれる</text></svg><svg class="fig-narrow" viewBox="0 0 360 720" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="四つの時点の点が上から下へ並ぶ。どの点でも、短い点線の矢印は左下の目的地を指している。点どうしは、あとから一本の点の線でつながり、右下の、Love と呼びたいもののくぼみへ下りていく。三つめの点で、矢印と点の線のあいだの角にギャップの印がある。"><defs><marker id="ldd-asis-arrow-n" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M2 1L8 5L2 9" fill="none" stroke="var(--navy)" stroke-width="1.6"/></marker></defs><text x="16" y="30" font-size="15" fill="var(--navy)">そのときの私が思う私（as-is）：</text><text x="16" y="52" font-size="15" fill="var(--navy)">どの点でも、目的地へ向かっている</text><g fill="none" stroke="var(--coral)" stroke-width="1"><circle cx="290" cy="520" r="56" fill="var(--coral)" fill-opacity=".1" stroke-opacity=".35"/><circle cx="290" cy="520" r="34" stroke-opacity=".55"/><circle cx="290" cy="520" r="13" fill="var(--coral)" fill-opacity=".35"/></g><text x="350" y="600" text-anchor="end" font-size="15" fill="var(--coral)">Love と呼びたいもの</text><path d="M40,560 V522 l22,8 -22,8" fill="var(--navy)" stroke="var(--navy)" stroke-width="1.5"/><text x="16" y="584" font-size="15" fill="var(--navy)">目的地（to-be）</text><polyline points="70,120 100,230 160,330 230,420 282,502" fill="none" stroke="var(--ink)" stroke-width="1.8" stroke-dasharray="1 6" stroke-linecap="round"/><g stroke="var(--navy)" stroke-width="1.6" stroke-dasharray="4 3" marker-end="url(#ldd-asis-arrow-n)"><line x1="70" y1="120" x2="69" y2="175"/><line x1="100" y1="230" x2="93" y2="285"/><line x1="160" y1="330" x2="138" y2="380"/><line x1="230" y1="420" x2="188" y2="455"/></g><path d="M160,330 L140,375.9 A50,50 0 0 0 190.7,369.5 Z" fill="var(--gold)" fill-opacity=".25"/><path d="M140,375.9 A50,50 0 0 0 190.7,369.5" fill="none" stroke="var(--gold)" stroke-width="2.4"/><text x="196" y="352" font-size="16" font-weight="700" fill="var(--gold)">ギャップ</text><g fill="var(--ink)"><circle cx="70" cy="120" r="5"/><circle cx="100" cy="230" r="5"/><circle cx="160" cy="330" r="5"/><circle cx="230" cy="420" r="5"/></g><text x="84" y="114" font-size="15" fill="var(--mute)">そのとき 1</text><text x="114" y="226" font-size="15" fill="var(--mute)">2</text><text x="172" y="322" font-size="15" fill="var(--mute)">3</text><text x="244" y="414" font-size="15" fill="var(--mute)">4</text><text x="16" y="636" font-size="15" fill="var(--ink)">振り返ると：点と点がつながり、</text><text x="16" y="658" font-size="15" fill="var(--ink)">引き寄せられていた</text><text x="16" y="684" font-size="15" fill="var(--mute)">ギャップは、そのときどきの向きと、</text><text x="16" y="706" font-size="15" fill="var(--mute)">あとから見える道のあいだに生まれる</text></svg><figcaption>その時は目的地へ、振り返ると引き寄せられていた（図は Claude が描いたもの）</figcaption></figure>

このページの「開発」は、駆動源を Love と呼びたいものに置き、人をその場の中に置きます。意図して進めることは、辞書の「開発」にも、このページの「開発」にも入っています。違うのは、意図して進める部分を開発の全体と見るか、全体の中から人が取り出せた一部と見るかです。

### このページでいう開発は、どこまで広いか

<a id="ldd-development-scope"></a>このページでいう開発の広さを、誰が、何を、いつ、どこで、なぜ、どのように、の六つで並べます。

<div class="tablefit cols-2">

| 問い | このページでいう開発 |
|---|---|
| 何を | 事業や製品に限らない。組織も、人生や家族というプロジェクトも、自分そのものも |
| 誰が | 一人でも、人の集まりでも、社会でも。作っている本人にも、自分が作っているのか、周りから生まれてきたのか、分からないことがある |
| いつ | 始まりも終わりも、一つには決まらない。構想が言葉になる前から。構想し、計画し、実行しているあいだも、その下で。起きるであろうことや、起きるかもしれないことに向けても |
| どこで | 職場にも、家庭にも、地域や社会にも。人と人のあいだでも、自分の中でも |
| なぜ | 問いは駆動源。元の読み物の前半では、Love と呼びたいものかもしれない、と答えた（[それが、プロジェクトの駆動源である](ldd-love.html#ldd-conclusion)） |
| どのように | 意図して進めることも、意図しないまま育ち、変わっていくこともある。言葉や数で書ける手順でも進む。無意識にやってしまうこと、暗黙のこと、非合理的なこと、感情や意欲、心の準備でも進む。不可抗力や、よく分からない出来事も積み重なる。先の分からないことへの対処（不確実性への対処）でも進む |

</div>

<details><summary>詳しく — 意図しないまま育つものも、開発に入れる</summary>

開発という言葉は、事業開発や製品開発のように、人が意図して何かをつくり、思うように進めていく行為として受け取れる言葉です。意図して進めることは、確かに開発に入ります。けれど、「[開発は、意図し、コントロールされ、意識的に進むのか](#ldd-development-research)」の章で見たとおり、意図も、コントロールも、意識も、言葉が思わせるほど確かではなさそうです。pjdhiro は、意図がなくても無意識のうちに開発されていくもの、成長していくもの、変化していくものも、開発に入れています。

この段を読んで、pjdhiro は、こう問いかけました。

<a id="ldd-grow-age"></a><strong>pjdhiro の見方：</strong>そもそも、私たちは成長を意図的にできてきたのでしょうか？生まれた時からずっと。成人しても、子育てに学び、顧客のクレームに学び、ずっと、意図せず成長し、そして望まないのに老化していく。

体は信号を受け取り、感情が動き、人と人との関係が変わり、場が揺らぎます。pjdhiro は、そこに不可抗力やよく分からない出来事も積み重なっている、と見ています。概念ページ「Love駆動開発の定義」の畳み「[構造か、視点か、原理か、プロセスか](ldd-concept.html#ldd-four-sides)」では、見えないものが、構想が言葉になったあとも、その下で動き続けている、と見ています。

</details>

## 創造の5段階にあてはめると

<!--CP:five-stages-->
<!--OPEN-->

🚧 工事中です。

## このサイトの中で、開発は何を指すか

<!--CP:in-this-site-->
<!--OPEN-->

「Love駆動開発」という名前の中では、駆動源は [Love と呼びたいもの](ldd-love.html)で、開発は、それに駆動されて進むものです。元の読み物で見たとおり、人はその場の中にいて、意図しきれず、コントロールしきれないまま動いています。
<!--UML:assoc Love駆動開発 | Love と呼びたいものに駆動されて進む-->

- Love駆動開発という語と、「〇〇駆動開発」という手法の名前との違い：「[Love駆動開発は、やり方の名前なのか](ldd-concept.html#ldd-development-name)」
- 開発の中で使われている言葉を、どう確かめるか：「[入力を整える](ldd-input.html#ldd-screen)」

## 発達の段階によって、どう受け取られうるか

<!--CP:stage-reception-->
<!--OPEN-->

🚧 工事中です。

## 保持論点

<!--CP:open-questions-->
<!--OPEN-->

- 人は、なぜ、過去とは違うものになろうとするのか（元の読み物の二つめの問い）。
- 作っているのは自分なのか、周りから生まれてきたのか。作っている本人にも分からないとき、どちらと見るのか。

## このページの作り方

<!--CP:how-made-->
<!--OPEN-->

このページは、読み物「Love駆動開発と呼びたいもの β」の第七部の章「開発とは、何を指すか」を移して、概念ページの部品の順に組み直したものです。前後の文脈は、元の読み物で読めます。

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="love-driven-dev.html">
<img class="reader-linkcard__thumb" src="../assets/ogp/love-driven-dev-dark.jpg" alt="" width="720" height="378" loading="lazy">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">Love駆動開発と呼びたいもの β</span><span class="reader-linkcard__sub">何に駆られてプロジェクトを行うのか。なぜ、過去とは違うものになろうとするのか。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/love-driven-dev.html</span></span>
</a>
</div>

## 出典

<!--CP:sources-->

<!--REF:経営学・起業研究-->

出典：Mintzberg & Waters (1983) "The Mind of the Strategist(s)", in S. Srivastva and Associates, *The Executive Mind*, Jossey-Bass, pp.58–83（[著者のサイトにある本のスキャン](https://mintzberg.org/sites/default/files/article/download/hm_the_mind_of_the_strategist.pdf)で本文照合済。三つの戦略の定義 p.60）／[Mintzberg (1994)](https://doi.org/10.1016/0024-6301(94)90185-6) "Rethinking Strategic Planning Part I", *Long Range Planning* 27(3):12–21（[著者のサイトにある誌面の PDF](https://mintzberg.org/sites/default/files/article/download/rethinking_strategic_planning_1.pdf) で本文照合済。戦略が創発の性質を帯びる箇所 p.19）／Knight (1921) *Risk, Uncertainty and Profit*（Liberty Fund の [Library of Economics and Liberty にあるパブリックドメインの全文](https://www.econlib.org/library/Knight/knRUP.html)で本文照合済。リスクと不確実性の区別は第 III 部第 8 章の段落 III.VIII.1、利潤と不確実性は第 III 部第 10 章の段落 III.X.33）／[Colville, Waterman & Weick (1999)](https://doi.org/10.1177/135050849961006) "Organizing and the Search for Excellence: Making Sense of the Times in Theory and Practice", *Organization* 6(1):129–148（[ミシガン大学の機関リポジトリにあった誌面の PDF の Wayback の記録](https://web.archive.org/web/20170820222352/https://deepblue.lib.umich.edu/bitstream/handle/2027.42/68948/10.1177_135050849961006.pdf?sequence=2)（2017 年 8 月 20 日）で本文照合済。Weick 1995 の p.55 を引く箇所 p.141、部隊と地図の話は pp.141–142 で Weick 1995 の p.54 を引く、どんな地図でもよいという読みは p.142）／[Basbøll & Graham (2006)](https://ephemerajournal.org/sites/default/files/6-2basboell-graham.pdf) "Substitutes for Strategy Research: Notes on the source of Karl Weick's anecdote of the young lieutenant and the map of the Pyrenees", *ephemera* 6(2):194–204（雑誌が公開している PDF で本文照合済。話の出どころがセント＝ジェルジの語りとホルブの 1977 年の詩であること、著者らの知る限り史実として確かめられていないことは p.196）／[Wegner & Wheatley (1999)](https://doi.org/10.1037/0003-066X.54.7.480) "Apparent mental causation", *American Psychologist* 54(7):480（[著者のハーバード大学の頁にあった誌面の PDF の Wayback の記録](https://web.archive.org/web/20051215153037/http://www.wjh.harvard.edu:80/%7Ewegner/pdfs/Wegner&Wheatley1999.pdf)（2005 年 12 月 15 日）で本文照合済。要旨 p.480）／[Wegner (2003)](https://doi.org/10.1016/S1364-6613(03)00002-0) "The mind's best trick", *Trends in Cognitive Sciences* 7(2):65（[同じ頁にあった誌面の PDF の Wayback の記録](https://web.archive.org/web/20051109055505/http://www.wjh.harvard.edu:80/~wegner/pdfs/Mind%27s_Best_Trick.pdf)（2005 年 11 月 9 日）で本文照合済。p.65）。

<!--REF:言葉と辞書-->

出典：[精選版 日本国語大辞典「開発（かいはつ）」](https://kotobank.jp/word/%E9%96%8B%E7%99%BA)①〜⑥と補注・「開発（かいほつ）」の用例（正法眼蔵）。物事が開き始まる語義は②、明治十年前後からの読みは補注／[デジタル大辞泉「開発」](https://kotobank.jp/word/%E9%96%8B%E7%99%BA)①〜③と補説／[日本大百科全書（ニッポニカ）「開発」](https://kotobank.jp/word/%E9%96%8B%E7%99%BA)の develop の段（どれもコトバンクの本文で照合済・2026-11-10）。

<!--REF:経営学・起業研究-->

出典：Mintzberg & Waters (1983) "The Mind of the Strategist(s)", in S. Srivastva and Associates, *The Executive Mind*, Jossey-Bass, pp.58–83（[著者のサイトにある本のスキャン](https://mintzberg.org/sites/default/files/article/download/hm_the_mind_of_the_strategist.pdf)で本文を照合。四つの定義 p.59、三つの戦略の図と定義 p.60、調べた組織 p.61）。

<!--REF:言葉と辞書-->

出典：デジタル大辞泉・精選版 日本国語大辞典[「創造」](https://kotobank.jp/word/%E5%89%B5%E9%80%A0)（コトバンクの本文で照合済・2026-11-10）。プロジェクトと計画の定義の原典は、[プロジェクトデザイン概論](susumekata.html#ps-definitions)の各章の畳み。

<!--REFS-PAGE:ldd-development.html-->
