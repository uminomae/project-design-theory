# このサイトの歩み：一つにまとめてからの一か月

<div class="reader-lead glow-card" id="sh-gist"><span class="reader-lead__label">ざっくりいうと</span>
<p>このページは、pjdhiro の依頼で Claude が、2026 年 11 月 7 日に四つのサイトを一つにまとめてから、12 月 6 日までの一か月の作業を並べています。</p>
<p>骨格：まとめる前から始め、11 月 7 日の統合と一か月の量を見て、何をしていたかへと進みます。</p>
</div>

<p class="reader-summary__title">概要</p>

このサイトは 2026 年 11 月 7 日に、四つに分かれていたサイトを一つにまとめて始まりました。

そこから 12 月 6 日までの最初の一か月の作業を、出来事と量で短くたどります。書き手の主力は Claude Opus 5.5 で、読み物と原典の訳のページは 13 本から 133 本になりました。

## まとめる前

<!--OPEN-->

<a id="sh-before"></a>2026 年の初めから、pjdhiro は Claude（Opus 4.5・4.6）と作業の仕組みを組み、創造の探索・欠損駆動思考・意識とはを、別々のサイトで書いていました。夏には、Claude Fable 5 を書き手にして試す作業がありました。それまでの一年の流れは、読み物「[私というアプリを、読めるようにした一年](../reader/love-trajectory.html)」にあります。

## 11 月 7 日：一つにまとめた

<!--OPEN-->

<a id="sh-merge"></a>この日、プロジェクトデザイン論・創造の探索・意識とは・欠損駆動思考の四つを、一つのサイトにまとめました。前のサイトは非公開にして保管し、前の URL からは新しい場所へ送るようにしました。書き方の決まりも、この日から一つずつ入れ直しています。

## 一か月の量

<!--OPEN-->

<a id="sh-volume"></a>変更の記録（commit）は 30 日で 4,482 件でした。多い日は 1 日に 500 件を超えています。これは AI が作業を回した量で、人の手の量ではありません。

Claude の契約は Ultra、ChatGPT の契約は Pro 100 です。トークンは別に買っておらず、どちらもサブスクの範囲で使いました。Claude が使ったトークンは、30 日で約 325 億でした。その約 98% は、前に読んだ文脈を読み直す分（キャッシュの読み込み）で、書き出した分は約 1 億です。モデルは Claude Opus 5.5 がほとんどで、Fable 5.1・5.2、Opus 5、Sonnet 5.5、Haiku 5.5 も使いました。

<figure class="glow-card reader-figure" id="sh-pages" data-zoom data-zoom-title="読み物と原典の訳のページの数"><svg viewBox="0 0 360 220" xmlns="http://www.w3.org/2000/svg" role="img" class="fig-compact" aria-label="読み物と原典の訳のページの数を、週ごとに並べた棒の図。11-07 は 13 本、11-14 は 23 本、11-21 は 53 本、11-28 は 117 本、12-06 は 133 本。"><line x1="40" y1="190" x2="345" y2="190" stroke="var(--mid)" stroke-width="1"/><g font-size="12" fill="var(--ink)"><rect x="55" y="180.2" width="34" height="9.8" fill="var(--navy)" fill-opacity="0.75"/><text x="72" y="174.2" text-anchor="middle">13</text><text x="72" y="208" text-anchor="middle" fill="var(--mid)">11-07</text><rect x="113" y="172.8" width="34" height="17.2" fill="var(--navy)" fill-opacity="0.75"/><text x="130" y="166.8" text-anchor="middle">23</text><text x="130" y="208" text-anchor="middle" fill="var(--mid)">11-14</text><rect x="171" y="150.2" width="34" height="39.8" fill="var(--navy)" fill-opacity="0.75"/><text x="188" y="144.2" text-anchor="middle">53</text><text x="188" y="208" text-anchor="middle" fill="var(--mid)">11-21</text><rect x="229" y="102.2" width="34" height="87.8" fill="var(--navy)" fill-opacity="0.75"/><text x="246" y="96.2" text-anchor="middle">117</text><text x="246" y="208" text-anchor="middle" fill="var(--mid)">11-28</text><rect x="287" y="90.2" width="34" height="99.8" fill="var(--navy)" fill-opacity="0.75"/><text x="304" y="84.2" text-anchor="middle">133</text><text x="304" y="208" text-anchor="middle" fill="var(--mid)">12-06</text></g></svg><figcaption>読み物と原典の訳のページの数（その日の終わり。英語版を含む）</figcaption></figure>

ページは 11 月の終わりに大きく増えました。能力・思考・数学の読み物と、原典の訳がまとまって加わった時期です。

## 何をしていたか

<!--OPEN-->

<a id="sh-what"></a>

<!--UML:instances このサイトの作業-->

- **11 月前半**：創造の探索の 30 分野の調べを見直し、Love駆動開発の読み物を、問いと答えの形に組み直しました。
- **11 月半ば**：読み物に版の番号を付け、最初の英語版を置きました。
- **11 月後半**：原典の訳と、概念ページを増やしました。
- **12 月の初め**：ChatGPT にもレビューを頼むようにしました。ページの頭に、書いたモデル・レビュー・状態を並べる帯を置きました。

<!--FIGURE:site-history-uml-->

12 月 7 日からの作業は、「[このサイトの歩み：12 月 7 日から](site-history-2.html)」でたどっています。

## このページについて

<a id="sh-about"></a>数は 2026 年 12 月 17 日に数えました。commit とページの数は、このサイトの変更の記録から数えました。トークンは、作業した計算機に残っている Claude Code の記録から数えたもので、ほかの場所で動かした分は入っていません。日付は日本時間です。作業の跡は、[GitHub の変更の記録](https://github.com/uminomae/project-design-theory/commits/develop/)にすべて残っています。
