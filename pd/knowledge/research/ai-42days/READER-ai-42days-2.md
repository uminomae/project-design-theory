# AI 協働 42 日の進め方：AI の弱点を使い、コアは自分で書く



<!--分類「AI 協働のやり方」のノート（カテゴリ 全体の進め方・42 日 2／3・2026-12-18。12-20 に事例から移した）。下書きは .cache/note-design（git に入らない）。本人の言葉は decisions.md の「出すと決めた本人の言葉」の「AI と 42 日の記録のノート」の行。新しい事実は足さない。初めて読者に出すかは pjdhiro が決める-->

<div class="reader-lead glow-card" id="ks-gist"><span class="reader-lead__label">ざっくりいうと</span>
<p>このページは、pjdhiro の見方を、Claude がまとめ、pjdhiro が AI と 42 日でサイトを作ったときの、AI の弱点を使い道に変える組み方を紹介しています。</p>
<p>問い：AI の弱点と、作る速さに理解が追いつかない差には、どう手当てするのでしょうか。</p>
<p>今のところの答え：論のコアは pjdhiro が自分で書き、周辺とレビューとくり返す誤りの扱いは AI と回しました。</p>
<p>骨格：理解負債への手当てと六つのやり方を表に並べ、セッションの記録 1,048 本をフローの図に当てて、AI が回した所と人が判断した所の分かれ方を数で見ます。</p>
</div>

AI 協働 42 日は、三つのノートに分けています。ほかの二つは、次のとおりです。

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="ai-42days-1.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">AI 協働 42 日の記録：「プロジェクトをデザインする方法」をデザインする</span><span class="reader-linkcard__sub">42 日の歩みを、時期ごとにフローの図に当ててたどる。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/ai-collab/ai-42days-1.html</span></span>
</a>
<a class="reader-linkcard glow-link" href="ai-42days-3.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">AI 協働 42 日をデザインフローに照らす：論の主張を跡でテストし、ほかの視点で見直す</span><span class="reader-linkcard__sub">論の主張のテストと、フローの図・ほかの視点からの見直し。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/ai-collab/ai-42days-3.html</span></span>
</a>
</div>

<p class="reader-summary__title">概要</p>

<div class="reader-lead"><span class="reader-lead__label">問い</span>
AI と組んで作るとき、AI の弱点と、作る速さに理解が追いつかない差（理解負債）に、どう手当てするか。
</div>

<div class="reader-lead"><span class="reader-lead__label">今の答え</span>
<p>AI には、平均的な読みをする・予想が外れる・同じ誤りをくり返す、といった弱点があります。サイトの AI 協働のノートは、その弱点を使い道に変えたやり方を、六つ書いています。</p>
<p>理解負債には、論のコアを pjdhiro が自分で書き、周辺を AI に任せることで手当てしました。</p>
<p>セッションの記録を数えると、書く・照らす・誤りを型にして直す所では、Claude の推奨がほぼ通っていたと読めます。何を範囲にし、どう組み、どこに置くかを決める所では、pjdhiro の判断が分かれることが多くありました。</p>
</div>

<p class="reader-lead"><span class="reader-lead__label">注意</span>pjdhiro の実践の一事例です。記録の数え方と、エフェクチュエーションの原則への当て方は、Claude の読みです。引用のカードが pjdhiro の言葉で、ほかの文は Claude が書いています。</p>

<!--UML:operations 理解負債 | pjdhiro | | | 案内だけ-->

<!--FIGURE:ai-42days-2-uml-->

## 1　理解負債への手当てと、六つのやり方

<!--OPEN-->

<!--UML:on AI の弱点-->

論の「プロジェクトデザインのフロー」の図（2 章で見ます）には、AI の部品がありません。その AI とどう組んだかを、理解負債から見ます。「<a href="../reader/comprehension-debt.html">昔から積もった理解負債は、AI で清算されるのか</a>」のページは、AI の時代に新しいのは、差が積もる速さと見つけにくさだ、という見方を紹介しています。この差への手当てを、pjdhiro はこう振り返っています。

<strong>pjdhiro の言葉：</strong>理解負債の恐怖に対して、Love駆動開発と呼びたいものβや心の現状分析などコアをしっかりと自身で文章を作るように構築し、論の周辺は AI に任せて、雲のように輪郭・外周は浅く・曖昧にした。<!--出どころ:decisions 2026-12-18-->

サイトの AI 協働のノートには、AI の弱点を使い道に変えたやり方が、六つ書かれています。表の真ん中の欄が、そのやり方です。

<table><tr><th>AI の弱点</th><th>使い道</th><th>ページと節</th></tr><tr><td>平凡さ：人の平均的な読みをする</td><td>書いた文を Claude に読ませ、その読みを、人の平均的な読みの見本にする。Claude が読み違えた所は、読者も読み違える所と見る</td><td><a href="ai-kabeuchi-self.html">AI 壁打ちで自己分析</a>「AI を、人の平均的な読みとして使う」</td></tr><tr><td>予想が外れる</td><td>Claude は、pjdhiro に判断を仰ぐ前に、答えの予想を記録に書いておく。外れた所を集める。外れは、本人が平均的な読みから離れている所を示す</td><td><a href="ai-kabeuchi-self.html">AI 壁打ちで自己分析</a>「聞く前に予想を書き、外れた所を残す」</td></tr><tr><td>一般論に丸める</td><td>AI が最初に取りやすい一般的な読みと、自分の論がそこに足す見方を、話題ごとに対にして書き、AI への申し送りにする（このサイトでは 32 の所）</td><td><a href="../reader/reading-directions.html">Claude から LLM への申し送り</a></td></tr><tr><td>当たるのは 6 割ほど</td><td>AI の答えを、考えを広げる先の手がかり（発散思考の足場）として使う。ほかの材料と重ねて見るので、外れがあっても役に立つ</td><td><a href="ai-kabeuchi.html">AI 壁打ちを調査に使う</a>「6 割ほどしか当たらなくても、足場になる」</td></tr><tr><td>言葉をそのまま受け取る（確率の鏡）</td><td>期待とずれた答えを、自分の言葉の曖昧さを見直す手がかりにする</td><td><a href="ai-kabeuchi.html">AI 壁打ちを調査に使う</a>・<a href="../reader/vibe-to-code.html">Vibe to Code と並べて見る、pjdhiro のやり方</a>「ずれは、自分の言葉を見直す手がかりにもなる」</td></tr><tr><td>同じ誤りをくり返す</td><td>判断のずれを、その理由と一緒に書き留め、毎回読む指示に入れる。くり返した誤りのうち、機械で見分けられるものは自動の検査に移す（誤りの型の台帳を 125 回直した）</td><td><a href="ai-collab.html">AI協働の進め方</a>「判断のずれを、評価セットとして集める」</td></tr></table>

外の AI のレビューは、三つの時期に固まっています。別の AI（Fable）には、11 月 17〜18 日に頼みました。ChatGPT（GPT-6.2 Astra）には、12 月 2〜4 日と 13〜14 日に頼んでいます。指摘は、原典で確かめてから直しました。そのあいだは、ページを足し、書き直す日が続いています。レビューについて、pjdhiro はこう見ています。<!--出どころ:decisions 2026-12-18-->

<strong>pjdhiro の言葉：</strong>レビューは発散に対する収束ですね。基本的に repo は発散的にやりますが、コアは念入りに、周辺はたまにレビューして収束させます。<!--出どころ:decisions 2026-12-18-->

コアの Love駆動開発の読み物は、11 月 9〜23 日に 355 回直されました。周辺の多くのページでは、そのページだけを直した回が、ページが入った日の前後と、レビューの時期に集まっています。

エフェクチュエーションは、熟練の起業家がどう決めているかを調べてまとめた論で、五つの原則を持ちます。その原則に当てると、AI の弱点を使い道に変える形は、驚きを機会にする「レモネード」に近い形です。外の AI と組む形は、早いうちに仲間と組む「クレイジーキルト」にも近い形です。

AI に任せた所と、pjdhiro が判断した所の分かれ方は、セッションの記録の数にも出ています。次の章で見ます。

## 2　AI が回した所と、人が判断した所

<!--OPEN-->

Claude は、作業ごとのセッションの記録を、git に入らない手元の置き場に書いてきました。その記録のうち、11 月 8 日から 12 月 18 日までの 1,048 本を、フローの図の所に当てました。「プロジェクトデザインのフロー」は、サイトに 12 月 9 日に載った図です。自分から作業を通って、環境へ出る流れを描いています。作業は、現状を分析する・構想する・設計する・実行する、の四つです。図は、前のノート「<a href="ai-42days-1.html">AI 協働 42 日の記録：「プロジェクトをデザインする方法」をデザインする</a>」に載せています。

記録ごとに、その回がフローのどの所の作業だったかを当てました。メタは、設計の仕方を設計する所です。今のフローの図では、「入れ子」の札の所に当たります。一回の作業は、ふつう二つか三つの所にまたがるので、当たる所は全部数えています。記録の「ずれ」の節も数えました。ずれは、Claude の推奨や予想と、pjdhiro の判断が違った所です。

<table><tr><th>フローの所</th><th>当たった記録</th><th>ずれ</th><th>ずれ÷記録</th></tr><tr><td>駆動源</td><td style="text-align:right">73</td><td style="text-align:right">28</td><td style="text-align:right">38％</td></tr><tr><td>自分（頭・心）</td><td style="text-align:right">129</td><td style="text-align:right">95</td><td style="text-align:right">74％</td></tr><tr><td>現状を分析する</td><td style="text-align:right">395</td><td style="text-align:right">50</td><td style="text-align:right">13％</td></tr><tr><td>構想する</td><td style="text-align:right">248</td><td style="text-align:right">177</td><td style="text-align:right">71％</td></tr><tr><td>設計する</td><td style="text-align:right">136</td><td style="text-align:right">81</td><td style="text-align:right">60％</td></tr><tr><td>実行する</td><td style="text-align:right">497</td><td style="text-align:right">77</td><td style="text-align:right">15％</td></tr><tr><td>フィードバック・改善</td><td style="text-align:right">195</td><td style="text-align:right">6</td><td style="text-align:right">3％</td></tr><tr><td>メタ</td><td style="text-align:right">199</td><td style="text-align:right">83</td><td style="text-align:right">42％</td></tr><tr><td>外部・環境</td><td style="text-align:right">240</td><td style="text-align:right">79</td><td style="text-align:right">33％</td></tr></table>

ずれの割合は、実行と分析とフィードバック・改善で低く、構想・設計・自分で高くなっています。書く・照らす・誤りを型にして直す所では、Claude の推奨がほぼ通っていて、Claude が回していたと読めます。何を範囲にし、どう組み、どこに置くかを決める所では、pjdhiro の判断が Claude の推奨と分かれることが多くありました。駆動源は、当たった記録が 73 と少ないものの、ずれた所では、作業の向きを本人が戻していたと読めます。

同じ数を、記録の日付で五つの期間に切って並べます。章の時期とは別の切り方です。表の「分析」は現状を分析する、「外部」は外部・環境です。「頭」と「心」は、自分（頭・心）を二つに分けたものです。

<table><tr><th>期間</th><th>記録</th><th>多かった作業</th><th>ずれが多かった所</th></tr><tr><td>11-08〜11</td><td style="text-align:right">200</td><td>実行 78・分析 77</td><td>構想 29・メタ 12</td></tr><tr><td>11-12〜20</td><td style="text-align:right">259</td><td>実行 132・分析 81</td><td>構想 32・心 11・メタ 11</td></tr><tr><td>11-21〜28</td><td style="text-align:right">233</td><td>分析 120・実行 109</td><td>構想 31・外部 30・心 18</td></tr><tr><td>11-29〜12-06</td><td style="text-align:right">202</td><td>実行 108・外部 73・分析 72</td><td>構想 51・頭 48</td></tr><tr><td>12-07〜18</td><td style="text-align:right">154</td><td>実行 70・分析 45・メタ 43</td><td>構想 34・メタ 27</td></tr></table>

どの期間でも、ずれがいちばん多かったのは構想でした。

<details><summary>注 — 数え方</summary><p>記録を五つに分け、五つの Claude（以下、係）が分けて読みました。各記録で読んだのは、題・要点の頭・「ずれ」の節です。所の当て方は Claude の読みです。ずれの数え方は係ごとに少し違います（場面で数えた係、項目で数えた係、主な所一つで数えた係）。一つの作業を親と子の記録に分けて書いた所では、同じずれが二度数えられた所も数件あります。数は、おおよその形として読んでください。記録の中身は公開していません。ここに出したのは、数と当て方だけです。期間の分け目は記録の日付で切り、11-29 の記録は 11-29〜12-06 に数えました。11-29 の日付の引き継ぎの二本だけは、11-21〜28 に数えています。</p></details>

AI と組む形は、コアを pjdhiro が書き、周辺とレビューとくり返す誤りの扱いを AI と回す形でした。記録の数で見ても、AI が回した所と、人が判断した所は分かれています。

## この使い方が働く条件

<!--OPEN-->

🚧 工事中です。

## 段階によって、このやり方はどう読まれるか

<!--OPEN-->

🚧 工事中です。

## AI がこのページを使うとき

<!--OPEN-->

<a id="ks-ai"></a>このページは、AI に読ませて使うこともできます。<a class="info-i" href="#ks-ai-howto" aria-label="AI に読ませる使い方について"></a>

<details id="ks-ai-howto" data-peek hidden><summary>AI に読ませる使い方</summary>

たとえば、このページの URL や原稿を Claude や ChatGPT に渡して、自分のプロジェクトの進め方を AI と組み立てる相手をさせるときです。そのとき AI に守ってほしいことを、本文から抜き出して、次の畳みに並べています。

</details>

<details><summary>AI に守ってほしいこと</summary>

#### いつ使うか

- AI と組んで、プロジェクトの進め方そのものを作るとき
- AI に任せる所と、自分で書く所の分け方に迷うとき

#### 一つに丸めない

- 一事例です。平均して読まず、誰にでも当てはまる手順や、勧める方法として読まないでください
- 42 日の作業が設計だったかどうかは、pjdhiro の問いとして置いています。AI の読みで結論づけないでください

#### 何を返すか

- フローの図や視点への当て方は、AI の読みとして示し、決めるのは本人に委ねます
- 原典や本人の記録に根拠の無い枠組みや名前を、作って足しません

#### 本人の言葉と、AI の説明を分ける

- 「pjdhiro の言葉：」のカードは、本人の言葉です。ほかの文は、Claude が書いた説明です
- AI のまとめを、本人の言葉として書き戻しません

</details>

## 関連するページ

<!--OPEN-->

<a id="ks-links"></a>AI 協働 42 日は、三つのノートに分けています。

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="ai-42days-1.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">AI 協働 42 日の記録：「プロジェクトをデザインする方法」をデザインする</span><span class="reader-linkcard__sub">42 日の歩みを、時期ごとにフローの図に当ててたどる。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/ai-collab/ai-42days-1.html</span></span>
</a>
<a class="reader-linkcard glow-link" href="ai-42days-3.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">AI 協働 42 日をデザインフローに照らす：論の主張を跡でテストし、ほかの視点で見直す</span><span class="reader-linkcard__sub">論の主張のテストと、フローの図・ほかの視点からの見直し。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/ai-collab/ai-42days-3.html</span></span>
</a>
</div>

AI協働のやり方を書いたほかのノートは、ガイドのページに並べています。

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="shelf-ai-collab.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">AI協働のやり方の案内</span><span class="reader-linkcard__sub">プロジェクトデザイン論のサイトを作るプロジェクトで、AI とどう協働してきたかを書いたノートの一覧。</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/ai-collab/shelf-ai-collab.html</span></span>
</a>
</div>

## 出典

<!--OPEN-->

このページが引いた、サイトのページと記録です。数は、repo の git の記録と、規約・台帳から数えました。

- [プロジェクトデザインのフローの案内 — 自分から、作業を通って環境へ出る流れ](../reader/design-flow.html)
- [Love駆動開発と呼びたいもの β](../reader/love-driven-dev.html)
- [AI協働の進め方：pjdhiro と Claude が、このサイトを書くやり方](ai-collab.html)
- [昔から積もった理解負債は、AI で清算されるのか](../reader/comprehension-debt.html)
- [AI 壁打ちで自己分析：AI の平凡な読みを、自分を読む見本にする](ai-kabeuchi-self.html)
- [Claude から LLM への申し送り](../reader/reading-directions.html)
- [AI 壁打ちを調査に使う — 群盲象を評す：一面ずつの論を重ねて、全体の形を見る](ai-kabeuchi.html)
- [Vibe to Code と並べて見る、pjdhiro のやり方](../reader/vibe-to-code.html)
- [理解負債とは](../reader/comprehension-debt-term.html)
- [プロジェクトデザイン論の repo（git の記録・規約・台帳）](https://github.com/uminomae/project-design-theory)
