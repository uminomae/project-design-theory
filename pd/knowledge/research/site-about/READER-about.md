# このサイトについて - 目次

<div class="reader-lead glow-card" id="abt-gist"><span class="reader-lead__label">ざっくりいうと</span>
<p>このページは、pjdhiro の見方を Claude がまとめ、このサイトが何を書いているか、どこから読むとよいかを案内しています。</p>
<p>骨格：このサイトは何かと、作っている pjdhiro についてから始め、途中での使い方・作り方・読む前の注意を見て、外の物差しで測った結果と、AI に読ませて使う入口へと進みます。</p>
</div>

<p class="reader-summary__title">概要</p>

<p class="reader-lead"><span class="reader-lead__label">このページ</span>このサイトが何を書いているサイトか、どこから読むとよいかの道案内です。このサイトが何か・作っている pjdhiro はどんな人か・途中でどう使えるか・どう作っているかと、読む前の注意、このサイトを外の物差しで測った結果、AI に読ませて使う入口と、お問い合わせの入口を、ここにまとめています。</p>

## このサイトは何か

<!--OPEN-->
<!--UML:class このサイト-->
<!--UML:caller サイト-->
<!--UML:wip プロパティ | 確認待ち-->
<!--UML:wip メソッド | メソッドが無い・確認待ち-->

プロジェクトデザイン論を作り続けているサイトです。

目指しているのはプロジェクトデザイン論ですが、いまの形はガイドに近い、と pjdhiro は見ています。<!--出どころ:付箋 i20261224011644m6z-->

- いま（As-Is）：語や論を一枚ずつ説明するページと、そこへ案内する目次が中心のガイドです。知りたい所から引いて使えます。
- 目指す先（To-Be）：枠と語と流れがつながり、教科書のように通して読める論です。

ガイドを作ることは、論の部品をそろえることでもあります。目指す先の形も、作りながら変わっていくかもしれません。

このサイトは、人間の心や感情と呼ばれる所を、身体の中を流れる信号を受けて、ほかの形に変えて渡す処理として見ています（「[信号とは](signal.html)」「[情報処理とは](information-processing.html)」）。この処理には、記号情報処理と感情処理の二つの側面があります。このサイトは、とくに感情処理の側の語を、UML のクラス図の形で並べています（「[このサイトを、UML につなぐ](site-uml.html)」）。

定まったプロジェクトデザイン論はまだ無い、と見ているので、一般論と、pjdhiro 自身の場合の二つを並べて進めています。一般論の入口は「[プロジェクトデザイン概論](susumekata.html)」です。HOME は pjdhiro 自身の場合の側で、素朴な体験から出てきたものを、集めてつないだ目次です。

HOME の目次の背骨は Falling（引かれてなってしまうこと）・Being（起きていること）・Doing（やること）の三つです。pjdhiro のやり方（Love駆動開発）は、論の中で引く事例の一つです。創造の探索・意識とは・欠損駆動思考の三つの探究は、論が引く部品です。このサイトを作るプロジェクトそのものも、事例に引きます。

このサイトを作っている pjdhiro は、このサイトの置き方を、たとえで次のように書いています。

> ゴリラの意識を AI が翻訳できる世界なら、ゴリラ学は、かなりの箇所でゴリラが書いた方が良い面もあると思います。このサイトは、私の素朴な体験を、その一つの事例として置いています。

計画の立て方や問題解決の進め方のように、調べればすぐ読める知識は、後回しにしています。読者にとって、手に入りやすいからです。書いているのは、そうした知識を、どの場面で、何を手がかりに、どう当てたかです。このサイトに無いことは、要らないという意味ではありません。

このサイトのページの種類は、四つの見方で読んでいます。[ナレッジタイプ](knowledge-type.html)・[C4 モデル](c4-model.html)・[UML](uml.html)・[DITA](dita.html) です。見方ごとの当てはめは「[ページの種類の目次](site-architecture.html)」から読めます。
<!--UML:attr 四つの見方 | ナレッジタイプ・C4 モデル・UML・DITA。ページの種類を読むルール-->
<!--UML:assoc ナレッジタイプ | 一枚がどんな部品として働くかを見る | このサイト.四つの見方-->
<!--UML:assoc C4 モデル | 何が何に入り、どこで動くかを見る | このサイト.四つの見方-->
<!--UML:assoc UML | 論の概念と、そのつながりを見る | このサイト.四つの見方-->
<!--UML:assoc DITA | 一枚の中身の型と骨組みを見る | このサイト.四つの見方-->

<!--FIGURE:about-definition-->

## pjdhiro について

<!--OPEN-->

<a id="ab-pjdhiro"></a>pjdhiro はこのサイトを作っている人です。問いを出し、書かれた文章がしっくり来るかを確かめています。

自己紹介でよく言うことを pjdhiro は次のように話しています。

<strong>pjdhiro の体験：</strong>私は自己紹介で家政婦さんみたいなことが得意ですとよく言いますね。プロジェクトをリードする人材に対し、未来のビジョンを持ち、到達までの構想と計画をもち、不確実性を貫通するような予測と信念を持つ力強い人というイメージがあると思っていて、そのような方ではないので誤解しないように。不確実性には（現場に行く＋判断し適応する）を後置再帰でやってるだけのシンプルなプロセスかもしれません。<!--出どころ:発言 2026-12-27-->

Claude が式に書くと次のようになります。

```
進む(n) =
  判断し適応する(現場(n), 進む(n + 1))
```

n は何番目の現場かを表します。右側には、次の現場へ進む `進む(n + 1)` がまた入っています。だから、先の現場から戻ってくるまで、ここでの判断は終わりません。

たとえば三つ目の現場で折り返すなら、1、2、3 と進み、3、2、1 と戻りながら判断し適応します。1 つ目の現場は、2 つ目と 3 つ目で分かったことも合わせて判断することになります。戻りながらまとめるこの形が後置再帰です。

後置再帰は「[起業家の漸化式と、ジュリア集合](julia-potential.html#jp-akinai)」で読めます。現場に行って判断し適応する進め方は「[Love駆動開発：事業の言葉を、心の言葉につなぐ](business-words.html#ldd-housekeeper)」の構想の章で読めます。

<a id="ab-app"></a>二つの現状分析のやり方がどう育ってきたかも、自分を呼ぶ関数（再帰）で書けます。次の疑似コードは、pjdhiro と対話しながら Claude が組みました。意思決定を一つのアプリにたとえ、それを探しに行くと決断してからの 25 年を書いています。探し方は、一本の枝を深く進み、外れたら戻って次の枝へ進む、深さ優先探索です。

```
決断(意思決定アプリの探索)  # ここから始まる

意思決定アプリの探索(場, 道具):  # 深さ優先探索。まだ潜っている
  プロパティ: 経験, 道具, i
  for i in years:  # いま、i = 25
    打てる手(場, 道具) の 次の手 ごとに:
      判断する() → 現場に行く() → 判断する() → 細かく感じる() →
      判断する() → 適応と対処する() → 判断する()
      経験 に足す。まとまりが出てきた なら、道具 にも足す  # 外れも、抱えたまま
      外れ でなければ: 意思決定アプリの探索(次の場, 最新の道具)  # いま、ここ
  まとめる(経験)  # 戻りながら、伏線を回収するように
  print(i, 経験, 道具)  # 探索が一つ戻るごとに

出力
  i = 25 years
  経験 = 情動伝染, …
  道具 = 創造の現状分析 β, 心の現状分析 β, Opus 5.6
  他者も使えるやり方 = 創造の現状分析, 心の現状分析
```

いちばん外側の探索は、25 年たったいまも戻っていません。それでも、途中の枝が戻るたびに、そのときの経験と道具を出力できます。この動きを木に描くと、次の図になります。

<figure class="glow-card reader-figure" id="ab-dfs" data-zoom data-zoom-title="決断からの 25 年を、深さ優先探索の木で描いた図です"><svg viewBox="0 0 660 560" role="img" aria-label="決断からの 25 年を、深さ優先探索の木で描いた図。番号は進む順。1 の決断から始まり、2 は外れて、3 へ潜る。4 の先の 5 と 6 は外れて 4 が戻り、道具として創造の現状分析 β が出力される。7 で情動伝染を見つけて経験に足す。8 は外れて、9 へ潜る。10 の先の 11 と 12 は外れて 10 が戻り、道具として創造の現状分析 β と心の現状分析 β が出力される。いまは 13 で、道具に Opus 5.6 が加わり、他者も使える形で出した。1、3、7、9、13 の探索はまだ戻っていない" xmlns="http://www.w3.org/2000/svg" style="display:block;width:100%;height:auto"><defs><marker id="dda" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="#5b6476"/></marker></defs><rect x="0" y="0" width="660" height="560" rx="10" fill="#ffffff"/><line x1="250" y1="50" x2="150" y2="135" stroke="#9aa3b5" stroke-width="1.6"/><line x1="250" y1="50" x2="310" y2="135" stroke="#24407a" stroke-width="5"/><line x1="310" y1="135" x2="220" y2="220" stroke="#9aa3b5" stroke-width="1.6"/><line x1="220" y1="220" x2="175" y2="305" stroke="#9aa3b5" stroke-width="1.6"/><line x1="220" y1="220" x2="260" y2="305" stroke="#9aa3b5" stroke-width="1.6"/><line x1="310" y1="135" x2="370" y2="220" stroke="#24407a" stroke-width="5"/><line x1="370" y1="220" x2="320" y2="305" stroke="#9aa3b5" stroke-width="1.6"/><line x1="370" y1="220" x2="420" y2="305" stroke="#24407a" stroke-width="5"/><line x1="420" y1="305" x2="370" y2="390" stroke="#9aa3b5" stroke-width="1.6"/><line x1="370" y1="390" x2="325" y2="475" stroke="#9aa3b5" stroke-width="1.6"/><line x1="370" y1="390" x2="410" y2="475" stroke="#9aa3b5" stroke-width="1.6"/><line x1="420" y1="305" x2="480" y2="390" stroke="#24407a" stroke-width="5"/><line x1="480" y1="406" x2="480" y2="522" stroke="#5b6476" stroke-width="2" stroke-dasharray="3 5"/><path d="M214 201 Q226 146 290 133" fill="none" stroke="#5b6476" stroke-width="1.8" stroke-dasharray="6 4" marker-end="url(#dda)"/><path d="M364 371 Q362 318 400 306" fill="none" stroke="#5b6476" stroke-width="1.8" stroke-dasharray="6 4" marker-end="url(#dda)"/><circle cx="250" cy="50" r="15" fill="#ffffff" stroke="#24407a" stroke-width="2"/><text x="250" y="55" font-family="Noto Sans JP, sans-serif" font-size="14" font-weight="700" fill="#1d2433" text-anchor="middle">1</text><circle cx="150" cy="135" r="15" fill="#ffffff" stroke="#b3402a" stroke-width="2"/><text x="150" y="140" font-family="Noto Sans JP, sans-serif" font-size="14" font-weight="700" fill="#1d2433" text-anchor="middle">2</text><text x="150" y="168" font-family="Noto Sans JP, sans-serif" font-size="13" font-weight="700" fill="#b3402a" text-anchor="middle">外れ</text><circle cx="310" cy="135" r="15" fill="#ffffff" stroke="#24407a" stroke-width="2"/><text x="310" y="140" font-family="Noto Sans JP, sans-serif" font-size="14" font-weight="700" fill="#1d2433" text-anchor="middle">3</text><circle cx="220" cy="220" r="15" fill="#ffffff" stroke="#24407a" stroke-width="2"/><text x="220" y="225" font-family="Noto Sans JP, sans-serif" font-size="14" font-weight="700" fill="#1d2433" text-anchor="middle">4</text><circle cx="175" cy="305" r="15" fill="#ffffff" stroke="#b3402a" stroke-width="2"/><text x="175" y="310" font-family="Noto Sans JP, sans-serif" font-size="14" font-weight="700" fill="#1d2433" text-anchor="middle">5</text><text x="175" y="338" font-family="Noto Sans JP, sans-serif" font-size="13" font-weight="700" fill="#b3402a" text-anchor="middle">外れ</text><circle cx="260" cy="305" r="15" fill="#ffffff" stroke="#b3402a" stroke-width="2"/><text x="260" y="310" font-family="Noto Sans JP, sans-serif" font-size="14" font-weight="700" fill="#1d2433" text-anchor="middle">6</text><text x="260" y="338" font-family="Noto Sans JP, sans-serif" font-size="13" font-weight="700" fill="#b3402a" text-anchor="middle">外れ</text><circle cx="370" cy="220" r="15" fill="#ffffff" stroke="#24407a" stroke-width="2"/><text x="370" y="225" font-family="Noto Sans JP, sans-serif" font-size="14" font-weight="700" fill="#1d2433" text-anchor="middle">7</text><circle cx="320" cy="305" r="15" fill="#ffffff" stroke="#b3402a" stroke-width="2"/><text x="320" y="310" font-family="Noto Sans JP, sans-serif" font-size="14" font-weight="700" fill="#1d2433" text-anchor="middle">8</text><text x="320" y="338" font-family="Noto Sans JP, sans-serif" font-size="13" font-weight="700" fill="#b3402a" text-anchor="middle">外れ</text><circle cx="420" cy="305" r="15" fill="#ffffff" stroke="#24407a" stroke-width="2"/><text x="420" y="310" font-family="Noto Sans JP, sans-serif" font-size="14" font-weight="700" fill="#1d2433" text-anchor="middle">9</text><circle cx="370" cy="390" r="15" fill="#ffffff" stroke="#24407a" stroke-width="2"/><text x="370" y="395" font-family="Noto Sans JP, sans-serif" font-size="14" font-weight="700" fill="#1d2433" text-anchor="middle">10</text><circle cx="325" cy="475" r="15" fill="#ffffff" stroke="#b3402a" stroke-width="2"/><text x="325" y="480" font-family="Noto Sans JP, sans-serif" font-size="14" font-weight="700" fill="#1d2433" text-anchor="middle">11</text><text x="325" y="508" font-family="Noto Sans JP, sans-serif" font-size="13" font-weight="700" fill="#b3402a" text-anchor="middle">外れ</text><circle cx="410" cy="475" r="15" fill="#ffffff" stroke="#b3402a" stroke-width="2"/><text x="410" y="480" font-family="Noto Sans JP, sans-serif" font-size="14" font-weight="700" fill="#1d2433" text-anchor="middle">12</text><text x="410" y="508" font-family="Noto Sans JP, sans-serif" font-size="13" font-weight="700" fill="#b3402a" text-anchor="middle">外れ</text><circle cx="480" cy="390" r="15" fill="#ffd84a" stroke="#24407a" stroke-width="2"/><text x="480" y="395" font-family="Noto Sans JP, sans-serif" font-size="14" font-weight="700" fill="#1d2433" text-anchor="middle">13</text><path d="M623 50 H637 M630 50 V368 M623 368 H637" stroke="#e0a100" stroke-width="4" fill="none"/><path d="M593 220 H607 M600 220 V368 M593 368 H607" stroke="#e0a100" stroke-width="4" fill="none"/><text x="618" y="104" font-family="Noto Sans JP, sans-serif" font-size="14" font-weight="700" fill="#1d2433" text-anchor="end">創造の現状分析 β</text><text x="618" y="124" font-family="Noto Sans JP, sans-serif" font-size="13" font-weight="400" fill="#5b6476" text-anchor="end">25 年育ててきた</text><text x="588" y="262" font-family="Noto Sans JP, sans-serif" font-size="14" font-weight="700" fill="#1d2433" text-anchor="end">心の現状分析 β</text><text x="588" y="282" font-family="Noto Sans JP, sans-serif" font-size="13" font-weight="400" fill="#5b6476" text-anchor="end">情動伝染から 10 年</text><text x="276" y="46" font-family="Noto Sans JP, sans-serif" font-size="14" font-weight="700" fill="#1d2433" text-anchor="start">決断。ここから始まる</text><text x="276" y="66" font-family="Noto Sans JP, sans-serif" font-size="13" font-weight="400" fill="#5b6476" text-anchor="start">道具 ＝ 空</text><text x="394" y="212" font-family="Noto Sans JP, sans-serif" font-size="14" font-weight="700" fill="#1d2433" text-anchor="start">情動伝染を見つけた</text><text x="394" y="232" font-family="Noto Sans JP, sans-serif" font-size="13" font-weight="400" fill="#5b6476" text-anchor="start">経験 に足す</text><path d="M124 212 L200 218 M176 383 L350 389" stroke="#5b6476" stroke-width="1" fill="none"/><text x="12" y="216" font-family="Noto Sans JP, sans-serif" font-size="14" font-weight="700" fill="#1d2433" text-anchor="start">4 が戻る。print</text><text x="12" y="236" font-family="Noto Sans JP, sans-serif" font-size="13" font-weight="400" fill="#5b6476" text-anchor="start">道具 ＝ 創造の現状分析 β</text><text x="50" y="386" font-family="Noto Sans JP, sans-serif" font-size="14" font-weight="700" fill="#1d2433" text-anchor="start">10 が戻る。print</text><text x="50" y="406" font-family="Noto Sans JP, sans-serif" font-size="13" font-weight="400" fill="#5b6476" text-anchor="start">経験 ＝ 情動伝染, …</text><text x="50" y="426" font-family="Noto Sans JP, sans-serif" font-size="13" font-weight="400" fill="#5b6476" text-anchor="start">道具 ＝ 創造の現状分析 β,</text><text x="50" y="446" font-family="Noto Sans JP, sans-serif" font-size="13" font-weight="400" fill="#5b6476" text-anchor="start">心の現状分析 β</text><text x="500" y="424" font-family="Noto Sans JP, sans-serif" font-size="14" font-weight="700" fill="#1d2433" text-anchor="start">いま。まだ潜っている</text><text x="500" y="444" font-family="Noto Sans JP, sans-serif" font-size="13" font-weight="400" fill="#5b6476" text-anchor="start">道具 に Opus 5.6 を足す</text><text x="500" y="464" font-family="Noto Sans JP, sans-serif" font-size="13" font-weight="400" fill="#5b6476" text-anchor="start">他者も使える形で出した</text><text x="480" y="543" font-family="Noto Sans JP, sans-serif" font-size="13" font-weight="400" fill="#5b6476" text-anchor="middle">次の場へ</text></svg><figcaption>番号の順に進みます。外れたら戻って次の手へ、外れでなければ深くへ進みます。太い線は、まだ戻っていない探索です。枝の数と深さは、動きを見せるための例です。Claude が描いた図です。</figcaption></figure>

pjdhiro によると、[創造の現状分析](creation-framework.html)は、β（試しの版）のまま 25 年育ててきたものです。その途中で[情動伝染](emotional-contagion.html)を見つけ、そこから 10 年かけて[心の現状分析](psyche-asis.html)の β を出力しました。LLM（文章を扱う AI）の性能が上がり、Opus 5.6 が道具に加わったことで、二つを他者も使えるやり方として形にして出せた、と pjdhiro は見ています。<!--出どころ:発言 2027-01-02-->

pjdhiro の見方ややり方は次のページで読めます。

- [Love駆動開発と呼びたいもの β](love-driven-dev.html)：pjdhiro の自己紹介にあたる読み物です。素朴な体験を一人の事例のまま置いています。
- [創造の現状分析フレームワーク（やり方）](creation-framework-use.html)：目の前の物事のいまを、場・波・縁・渦・束の五つの語で見る、pjdhiro のやり方です。
- [心の現状分析手法（私の場合）](psyche-asis.html)：自分や目の前の人の心のいまを見る、pjdhiro の実践の一事例です。
- [影響を受けた論](influences.html)（一部が工事中）：pjdhiro が影響を受けてきた論と本を並べています。

本人が書く紹介の文は 🚧 工事中です。

## 論ができあがる途中での使い方

<!--OPEN-->

- 読者用の参考書：公開ページは、概説から独立ページへ、出典から原典へ辿れるように組んでいます。高校生向けの短い解説もあります。
- AI に読み込ませるもの：pjdhiro の見方と判断の基準を AI が読める形にした設定と、それが引く辞書（概念・式・論の説明書）を公開しています。自分の環境の設定を公開する dotfiles に近いものです。思考・心理・文章の誤解を見つけるチェッカーの一つとして、ほかのチェッカーと並べて使うことを想定しています。

## どう作っているか

<!--OPEN-->

<a id="ab-how"></a>文章の多くは、pjdhiro が問いを出し、Claude（Anthropic の AI）が調べて書いたものです。AIが執筆しているため間違いがある場合があります。作りながら直していて、変更の履歴はすべて GitHub に残っています。

作り方は、次のページにまとめています。

- [AI協働の進め方](../ai-collab/ai-collab.html)：pjdhiro と Claude の分担と、このサイトを書く進め方の全体です。
- [AI協働のやり方の目次](../ai-collab/shelf-ai-collab.html)：プロジェクトデザイン論のサイトを作るプロジェクトで、AI とどう協働してきたかを書いたノートの目次です。
- [このサイトの歩み](../ai-collab/site-history.html)：2026 年 11 月 7 日に四つのサイトを一つにまとめてからの作業を、出来事と量で短くたどります。

読み物の題の横の版（ver. 1.xxx）は、そのページの原稿が直されるたびに 0.001 上がります。ページの頭の「最終レビュー」には、誰がどの版をレビューしたかを書いています。レビューには、AI のモデルによるものと、pjdhiro の「しっくり感」があります。

<p id="shikkuri">「しっくり感」は、pjdhiro が読んで、おおむね良いと通したことです。細かな誤解は、ほかの文脈と、このサイトの元の文書（repo）全体の理解で補える範囲としました。完璧なレビューの印ではありません。</p>

## 読む前に

<!--OPEN-->

- [Claude から LLM への申し送り](reading-directions.html)：このサイトの文章には、一般的な見方を一つの面として残したまま、別の面を足している所がいくつもあります。このサイトを作る対話を重ねてきた Claude が、その所を一覧にして、あとから読む人と LLM に残したページです。
- [Love駆動開発と呼びたいもの β](love-driven-dev.html)：このサイトの中心の読み物です。

## このサイトを、外の物差しで測る

<!--OPEN-->

- [サイトの評価の目次](site-evaluation.html)（工事中）：このサイトを、国や国際機関などが出した公的な基準で測った結果を並べています。いまあるのは「[公的な能力の枠組みで測った、このサイトの範囲](competency-frameworks.html)」「[科研費の審査区分で測った、このサイトの範囲](kaken-map.html)」「[教材としての評価チェックシート](material-checklist.html)」の三つで、どれも工事中です。

## AI に読ませて使う

<!--OPEN-->

<strong>pjdhiro の見方：</strong>このサイトは、誰かが作った平均的なまとめではなく、異なる複数の軸の緊張から立ち上がる一次の座標系を Web 上に置き、AI がその交点を汲み取って対話に生かせるように整えていく試みです。<!--出どころ:発言 2026-12-13-->

このサイトの URL と、GitHub にある Markdown の原稿は、Claude の Projects、ChatGPT のプロジェクト、Gemini の Gems、各種 AI エージェントに読み込ませて、知識ベース（コンテキスト・AI ハーネス）として対話や推論に使えます。

pjdhiro の見方と判断の基準を、思考のフレーム（設定と辞書）として読み込み、推論のレンズ（前提の置き方）に使うものです。たとえば、人間関係のスキル（PMBOK 第 7 版）に当たる現状分析（内部要因と外部要因の切り分け）、自己分析とメタ認知、平均して読まない一事例としての読み方に使えます。

読む前の注意として、一般的な見方とこのサイトが足している面を分けて一覧にした「Claude から LLM への申し送り」（上の節）があり、各ページの頭には、AI が調べて書いたことと、レビューと状態を書いています。

- [この repo を知識として使うとき](https://github.com/uminomae/project-design-theory#この-repo-を知識として使うとき)：このサイトの元の文書（repo）を、LLM にレビューや調べの知識として読ませるときの入口です。repo の文書は一度には読めないので、最初に読む芯と、問いに合わせて辿る順が書いてあります。
- [AI に読ませる手順](../index.html?howto=)：手元の LLM（Claude・ChatGPT・Gemini など）に、このサイトを読ませて使うときのプロンプトの例です。
- [llms.txt](../llms.txt)：AI にこのサイトの組み立てを伝えるための案内です（英語）。
- [数学の関数を、man の書き方につなぐ](man.html)：数学の関数や式を、プログラムの説明書（man ページ）の形で並べたページです。
- 生の Markdown：各ページの頭の「正本：GitHub の原稿」から md を開けます。Projects や Gems にファイルとして入れるときは、`main/` のあとに repo の中のパスを続けた URL（例：`https://raw.githubusercontent.com/uminomae/project-design-theory/main/pd/knowledge/research/psyche-asis/READER-psyche-asis.md` ）で取れます。repo の組み立ては、[README](https://github.com/uminomae/project-design-theory#readme) の表にあります。

## 全体を見渡す

<!--OPEN-->

- [HOME](../index.html)：読み物とモジュールの目次です。
- [プロジェクトデザインのフローの目次](design-flow.html)（工事中）：このサイトの全体を、自分から作業を通って環境へ出る、一枚の流れの図にまとめています。
- [ページの種類の目次](site-architecture.html)（工事中）：このサイトの公開ページの種類と組み合わせを、四つの見方（ナレッジタイプ・C4 モデル・UML・DITA）で描いたページへの目次です。見方ごとに、このサイトへの当てはめのページへ案内します。
- [間にある概念の目次](knowledge-map.html)（工事中）：いくつかの領域のあいだに立ち、領域どうしをつなぐ概念を集めています。
- [プレゼン資料](../index.html?slides=)：このサイトの考え方を、スライドで短く見られます。
- [Wiki](../wiki/)：このサイトの言葉と概念を、項目ごとに引けます。
- [GitHub の repo](https://github.com/uminomae/project-design-theory)：このサイトのすべての文書と、変更の履歴です。

## お問い合わせ

<!--OPEN-->

[お問い合わせのフォーム](https://forms.gle/fC9a6KpPMYc7GUn39)からどうぞ。Google フォームが開きます。
