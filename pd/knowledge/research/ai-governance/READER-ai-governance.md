# AI セキュリティを一人で組む：公開・非公開・手元を分け、出さないものは仕組みで止める



<!--分類「AI 協働のやり方」のノート（カテゴリ 全体の進め方・2026-12-19）。AI 10X のノートの組み直しで、統治（ガードレール）と公開の扱いを紹介するページが無かったので作った。事実は公開の repo の規約（docs/PUBLISH-CHECK.md・docs/BUILD-PLAN.md・docs/rules/stance.md・.claude/settings.json・.githooks・.github/workflows/check.yml）から取った。地の文の「と pjdhiro は見ています」の公開の理由（透明性）は、2026-12-19 の対話で本人が言った見方で、初めて読者に出す前に本人が言い回しを確かめる。初めて読者に出すかは pjdhiro が決める--><!--出どころ:発言 2026-12-19-->

<div class="reader-lead glow-card" id="ks-gist"><span class="reader-lead__label">ざっくりいうと</span>
<p>このページは、pjdhiro の見方を、Claude がまとめ、AI と作るサイトの元の文書を、履歴ごと公開しながら守るやり方を紹介しています。</p>
<p>問い：AI と全部を公開の場で作るとき、出さないものをどう守るのでしょうか。</p>
<p>今のところの答え：置き場を、公開・非公開・手元に分けます。出さないものは、人の注意でなく、commit の前に仕組みで止めます。</p>
<p>骨格：公開する理由から始め、置き場の分け方と、止める仕組みの重ね方を見て、仕組みで止まらない所に人の判断を残す、で結びます。</p>
</div>

<p class="reader-summary__title">概要</p>

<div class="reader-lead"><span class="reader-lead__label">問い</span>
AI と、サイトの元の文書（repo）を履歴ごと公開して作るとき、出さないものをどう守るか。
</div>

<div class="reader-lead"><span class="reader-lead__label">今の答え</span>
<p>置き場を四つに分けます。公開の repo、非公開の repo、ログインの要る非公開のサイト、git に入れない手元です。</p>
<p>出さないものは、Claude の作業の前・commit・push・取り込んだあとの四か所で、仕組みが止めます。止まらない所は書き出しておき、公開するかは pjdhiro が決めます。</p>
</div>

<p class="reader-lead"><span class="reader-lead__label">注意</span>pjdhiro の実践の一事例です。仕組みの数や名前は 2026 年 12 月 19 日の repo のものです。会社の決まりや法の求めを満たすための手順としてではなく、一人と AI の小さな場の工夫として読んでください。</p>

## 1　なぜ、履歴ごと公開して作るのか

<!--OPEN-->

このサイトは、pjdhiro と Claude が作っています。ページだけでなく、元の文書と、直してきた履歴も、GitHub で誰でも読めるようにしています。

公開する理由は、ほかの人と LLM への透明性だ、と pjdhiro は見ています。読む人は、どの文を Claude が書き、どの判断を pjdhiro がしたかを、履歴までたどって確かめられます。LLM も、この repo を知識として読み、出典を原典で照らせます。<!--出どころ:発言 2026-12-19-->

ただ、公開の repo では、一度入れたものは履歴に残ります。消しても、前の版は読めます。

このやり方は、失敗から始まりました。前の repo には、非公開の情報が git の履歴に入ってしまいました。そこで 2026 年 11 月 7 日に、中身を新しい公開の repo へ移し、前の repo は名前を変えて非公開にしました。

ここから、問いが一つ立ちます。AI が一日に百を超える commit を書く場で、出さないものを、どう守るか。

## 2　置き場を、四つに分ける

<!--OPEN-->

最初の手当ては、入れてはいけないものを、初めから別の場所に置くことです。公開の repo の中で隠すのでなく、置き場ごと分けます。

<div class="tablewrap"><table><tr><th>置き場</th><th>置くもの</th><th>誰が読めるか</th></tr><tr><td data-label="置き場">公開の repo とサイト</td><td data-label="置くもの">論・読み物・規約・調べの記録・直しの履歴</td><td data-label="誰が読めるか">誰でも。人も LLM も</td></tr><tr><td data-label="置き場">非公開の repo</td><td data-label="置くもの">公開しない材料と、それについての依頼</td><td data-label="誰が読めるか">pjdhiro と、その作業をする Claude</td></tr><tr><td data-label="置き場">ログインの要る非公開のサイト</td><td data-label="置くもの">著作権のある資料（買った本を読みやすくしたもの・訳）</td><td data-label="誰が読めるか">pjdhiro 一人</td></tr><tr><td data-label="置き場">git に入れない手元</td><td data-label="置くもの">原典の PDF・対話の原文・作業の途中の下書き</td><td data-label="誰が読めるか">pjdhiro の機械の上だけ</td></tr></table></div>

非公開の repo は、公開の repo を置く作業の場所の外に置きます。公開の側で動く Claude には、そこを読むことも直すことも、設定で禁じています。公開の側に書いてよいのは、非公開の repo の名前と、課題の番号と題までです。中身は書きません。

著作権のある資料は、Cloudflare の非公開のサイト（pjdhiro-shelf）に、本棚のように置きます。Cloudflare Access という、ログインで通す人を絞る仕組みで、pjdhiro 一人だけを通します。公開のページには、本の題も中身も書きません。

原典の PDF は、公開の repo に載せません。代わりに、書誌と取得先を書きます。読む人は、取得先から原典を開いて確かめられます。

この章で言えたのは、守る仕組みの一つ目は、入れる前の置き分けだ、ということです。次の章は、それでも入りそうになったものを止める仕組みです。

## 3　止める仕組みを、四か所に重ねる

<!--OPEN-->

置き分けても、AI は材料を写したり、手元のパスを書き込んだりします。人が毎回読んで見張るのは、量の上で無理です。そこで、止める所を、作業の流れの四か所に重ねています。

一か所目は、Claude の作業の前と最中です。Claude Code の設定で、26 の操作を禁じています。履歴を書き換える push・作業の取り消し・非公開の置き場を読むことなどです。ほかに、hook（Claude の動きの前後に走る小さな検査）が 9 本あります。取り込みの手順の組み方や、返事の言葉などを見ます。

二か所目は、commit のときです。git の hook（commit や push の前に走る検査）の pre-commit が、入れようとしている中身を探します。探すのは、公開しない語の一覧にある語・手元のパス・鍵やトークンの形をした文字列・メールアドレスです。当たると、commit は止まります。公開しない語の一覧そのものは、git に入れません。

同じ commit のときに、commit-msg という hook が、commit の文を見ます。pjdhiro の発言の原文が写っていたら止めます。commit の文には、何を直したかと、決めた見方を一般にした一行だけを書きます。本人が出すと決めていない言葉を、公開の履歴に残さないためです。

三か所目は、サイトへ送る push のときです。pre-push が、公開の枝への push を、送る commit の一覧を見た印が無ければ止めます。

四か所目は、取り込んだあとです。GitHub Actions の検査が、開発の枝と公開の枝で、同じ形の点検を回します。手元の hook が走らなかった commit も、ここで拾います。非公開の repo では、GitHub Actions を自動では動かしません。

この章で言えたのは、止める仕組みは一つでなく、流れの四か所に重ねる、ということです。

## 4　仕組みで止まらない所を、書き出しておく

<!--OPEN-->

仕組みを重ねても、止まらない所は残ります。この repo では、それを規約に書き出しています。

- hook を飛ばす指定（`--no-verify`）を付けた commit と push
- GitHub のウェブの画面での取り込み
- クラウドで動く Claude のセッションの commit（手元の hook も、公開しない語の一覧も無い）
- 検査を走らせても、出たものを読まずに送ること

仕組みが見られるのは、形で決まるものだけです。語や形の一覧に無いもの、たとえば、ほかの人の私的な事情や、非公開の場の話の中身は、機械では見分けられません。そこは、材料を取り込むときに目で確かめ、迷うものは入れずに pjdhiro に聞きます。

公開するかの最後の判断も、仕組みには渡していません。新しいページを初めて読者に出すか、本人の言葉を出すかは、pjdhiro が決めます。

ここで見方が一つ変わります。守ることを、入れないことだけで考えると、公開の repo では AI は使いにくくなります。この repo では、履歴ごと見せることを先に決め、その前提で、入口に止める仕組みを置いています。止まらない所を書き出しておくのも、その一部です。

## 5　公開しながら守る

<!--OPEN-->

AI と全部を公開の場で作るとき、出さないものをどう守るか。この repo では、置き場を四つに分け、出さないものを流れの四か所で仕組みが止め、止まらない所に人の判断を残しています。

まだ分からないことも残っています。一つは、作業の量がもっと増えたとき、公開しない語の一覧のような手で足す仕組みが、追いつくかです。もう一つは、クラウドで動くセッションのように、手元の仕組みの外で書かれる量が増えたとき、どこで止めるかです。

## この使い方が働く条件

<!--OPEN-->

このやり方は、次の道具の上で動いています。同じ道具が無ければ、止める仕組みは別の形で組むことになります。

<div class="tablewrap"><table><tr><th>道具</th><th>このやり方での役</th></tr><tr><td data-label="道具">Claude Code</td><td data-label="このやり方での役">Claude が手元で作業する道具。禁じる操作の設定（deny）と、Claude の動きの前後に走る hook を持つ</td></tr><tr><td data-label="道具">git</td><td data-label="このやり方での役">履歴の置き場。commit と push の前に走る hook（pre-commit・commit-msg・pre-push）を持つ</td></tr><tr><td data-label="道具">GitHub</td><td data-label="このやり方での役">公開の repo と非公開の repo の置き場。公開の repo では、GitHub Actions が取り込んだあとの検査を回し、GitHub Pages がサイトを出す</td></tr><tr><td data-label="道具">Cloudflare</td><td data-label="このやり方での役">著作権のある資料を置く非公開のサイト（Cloudflare Pages）と、pjdhiro 一人だけを通すログイン（Cloudflare Access）</td></tr><tr><td data-label="道具">手元の機械</td><td data-label="このやり方での役">git に入れないもの（原典の PDF・対話の原文・公開しない語の一覧）の置き場</td></tr></table></div>

どんな状況で働き、どんな状況では働かないかは、🚧 工事中です。

## 段階によって、このやり方はどう読まれるか

<!--OPEN-->

🚧 工事中です。

## AI がこのページを使うとき

<!--OPEN-->

<a id="ks-ai"></a>このページは、AI に読ませて使うこともできます。<a class="info-i" href="#ks-ai-howto" aria-label="AI に読ませる使い方について"></a>

<details id="ks-ai-howto" data-peek hidden><summary>AI に読ませる使い方</summary>

たとえば、このページの URL や原稿を Claude や ChatGPT に渡して、自分の repo の置き場の分け方と、止める仕組みを、AI と組み立てるときです。そのとき AI に守ってほしいことを、本文から抜き出して、次の畳みに並べています。

</details>

<details><summary>AI に守ってほしいこと</summary>

#### いつ使うか

- AI と作る文書や repo を、公開しながら作りたいとき
- 公開してはいけないものが、AI の作業で混ざらないか心配なとき

#### 一つに丸めない

- 一人と AI の小さな場の一事例です。会社の決まりや法の求めを満たす手順として読まないでください
- 仕組みの数や名前は、2026 年 12 月 19 日の repo のものです

#### 何を返すか

- 置き場の分け方と、止める所の案を返し、何を出さないかは本人に決めてもらいます
- 仕組みで止まらない所を、案の中に必ず書き出します

#### 本人の言葉と、AI の説明を分ける

- 本人の見方をまとめた文は、文末で本人の見方だと分かるように書いています。ほかの文は、Claude が書いた説明です
- AI のまとめを、本人の言葉として書き戻しません

</details>

## 関連するページ

<!--OPEN-->

<a id="ks-links"></a>このやり方は、AI と作るこのサイトのほかの仕組みと組み合わせて動いています。

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="ai-collab.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">AI協働の進め方：pjdhiro と Claude が、このサイトを書くやり方</span><span class="reader-linkcard__sub">ずれを書き留め、決まりを仕組みに変えていく、全体の進め方。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/ai-collab/ai-collab.html</span></span>
</a>
<a class="reader-linkcard glow-link" href="ai-10x-2027.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">来年を当てずに、来年に構える — AI 10X の予想を読んで、この repo の先を空想する</span><span class="reader-linkcard__sub">AI を導く決まりと仕組みを、理解負債を返す力として見た事例。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/ai-collab/ai-10x-2027.html</span></span>
</a>
<a class="reader-linkcard glow-link" href="../reader/reading-directions.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">Claude から LLM への申し送り</span><span class="reader-linkcard__sub">公開した repo を、LLM が知識として読むときの注意。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/reading-directions.html</span></span>
</a>
</div>

AI協働のやり方を書いたほかのノートは、ガイドのページに並べています。

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="shelf-ai-collab.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">AI協働のやり方 ノート集</span><span class="reader-linkcard__sub">AI 壁打ちほか、AI を使って調べたり考えたりするやり方のノートの一覧。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/ai-collab/shelf-ai-collab.html</span></span>
</a>
</div>

## 出典

<!--OPEN-->

このページが引いた、公開の repo の規約と設定です。数は 2026 年 12 月 19 日の repo から数えました。

- [公開してよいかの点検（docs/PUBLISH-CHECK.md）](https://github.com/uminomae/project-design-theory/blob/develop/docs/PUBLISH-CHECK.md)
- [構築の方針（docs/BUILD-PLAN.md）](https://github.com/uminomae/project-design-theory/blob/develop/docs/BUILD-PLAN.md)
- [Claude Code の設定（.claude/settings.json）](https://github.com/uminomae/project-design-theory/blob/develop/.claude/settings.json)
- [git の hook（.githooks）](https://github.com/uminomae/project-design-theory/tree/develop/.githooks)
- [GitHub Actions の検査（.github/workflows/check.yml）](https://github.com/uminomae/project-design-theory/blob/develop/.github/workflows/check.yml)
- [プロジェクトデザイン論の repo（README）](https://github.com/uminomae/project-design-theory)
