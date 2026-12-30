# このサイトの歩み：12 月 7 日から

<div class="reader-lead glow-card" id="sh2-gist"><span class="reader-lead__label">ざっくりいうと</span>
<p>このページは、pjdhiro の依頼で Claude が、2026 年 12 月 7 日からのこのサイトの作業を、区切りごとに書き足して並べています。</p>
<p>骨格：はじめに 12 月 7 日からの量を見て、何をしていたかの出来事へと進みます。</p>
</div>

<p class="reader-summary__title">概要</p>

このサイトの作業を、2026 年 12 月 7 日から、出来事と量で短くたどります。区切りごとに書き足していきます。

12 月 17 日までの 11 日で、読み物と原典の訳のページは 133 本から 198 本になりました。英語版を増やし、ページの種類を設計し、作業の決まりを見直しました。

## 量

<!--OPEN-->

<a id="sh2-volume"></a>変更の記録（commit）は、12 月 17 日に数えた時点で、11 日で約 1,500 件でした。いちばん多い日は 12 月 14 日で、300 件近くありました。これは AI が作業を回した量で、人の手の量ではありません。

Claude の契約は Ultra、ChatGPT の契約は Pro 100 です。トークンは別に買っておらず、どちらもサブスクの範囲で使いました。Claude が使ったトークンは、12 月 17 日までの 11 日で約 89 億でした。その約 97% はキャッシュの読み込みで、書き出した分は約 3,000 万です。モデルは Claude Opus 5.5 がほとんどで、Haiku 5.5 と Sonnet 5.5 も少し使いました。

<figure class="glow-card reader-figure" id="sh2-pages" data-zoom data-zoom-title="読み物と原典の訳のページの数"><svg viewBox="0 0 360 225" xmlns="http://www.w3.org/2000/svg" role="img" class="fig-compact" aria-label="読み物と原典の訳のページの数を、日ごとに並べた棒の図。12 月 6 日は 133 本、7 日 137、8 日 142、9 日 145、10 日 150、11 日 154、12 日 156、13 日 173、14 日 185、15 日 185、16 日 191、17 日 198。"><line x1="28" y1="190" x2="350" y2="190" stroke="var(--mid)" stroke-width="1"/><g font-size="10" fill="var(--ink)"><rect x="34" y="90.2" width="20" height="99.8" fill="var(--navy)" fill-opacity="0.75"/><text x="44" y="84.2" text-anchor="middle">133</text><text x="44" y="208" text-anchor="middle" fill="var(--mid)">6</text><rect x="61" y="87.2" width="20" height="102.8" fill="var(--navy)" fill-opacity="0.75"/><text x="71" y="81.2" text-anchor="middle">137</text><text x="71" y="208" text-anchor="middle" fill="var(--mid)">7</text><rect x="88" y="83.5" width="20" height="106.5" fill="var(--navy)" fill-opacity="0.75"/><text x="98" y="77.5" text-anchor="middle">142</text><text x="98" y="208" text-anchor="middle" fill="var(--mid)">8</text><rect x="115" y="81.2" width="20" height="108.8" fill="var(--navy)" fill-opacity="0.75"/><text x="125" y="75.2" text-anchor="middle">145</text><text x="125" y="208" text-anchor="middle" fill="var(--mid)">9</text><rect x="142" y="77.5" width="20" height="112.5" fill="var(--navy)" fill-opacity="0.75"/><text x="152" y="71.5" text-anchor="middle">150</text><text x="152" y="208" text-anchor="middle" fill="var(--mid)">10</text><rect x="169" y="74.5" width="20" height="115.5" fill="var(--navy)" fill-opacity="0.75"/><text x="179" y="68.5" text-anchor="middle">154</text><text x="179" y="208" text-anchor="middle" fill="var(--mid)">11</text><rect x="196" y="73.0" width="20" height="117.0" fill="var(--navy)" fill-opacity="0.75"/><text x="206" y="67.0" text-anchor="middle">156</text><text x="206" y="208" text-anchor="middle" fill="var(--mid)">12</text><rect x="223" y="60.2" width="20" height="129.8" fill="var(--navy)" fill-opacity="0.75"/><text x="233" y="54.2" text-anchor="middle">173</text><text x="233" y="208" text-anchor="middle" fill="var(--mid)">13</text><rect x="250" y="51.2" width="20" height="138.8" fill="var(--navy)" fill-opacity="0.75"/><text x="260" y="45.2" text-anchor="middle">185</text><text x="260" y="208" text-anchor="middle" fill="var(--mid)">14</text><rect x="277" y="51.2" width="20" height="138.8" fill="var(--navy)" fill-opacity="0.75"/><text x="287" y="45.2" text-anchor="middle">185</text><text x="287" y="208" text-anchor="middle" fill="var(--mid)">15</text><rect x="304" y="46.8" width="20" height="143.2" fill="var(--navy)" fill-opacity="0.75"/><text x="314" y="40.8" text-anchor="middle">191</text><text x="314" y="208" text-anchor="middle" fill="var(--mid)">16</text><rect x="331" y="41.5" width="20" height="148.5" fill="var(--navy)" fill-opacity="0.75"/><text x="341" y="35.5" text-anchor="middle">198</text><text x="341" y="208" text-anchor="middle" fill="var(--mid)">17</text><text x="190" y="223" text-anchor="middle" fill="var(--mid)">12 月の日付</text></g></svg><figcaption>読み物と原典の訳のページの数（その日の終わり。17 日は数えた時点。英語版を含む）</figcaption></figure>

12 月 13 日と 14 日に、英語版がまとまって加わりました。

## 何をしていたか

<!--OPEN-->

<a id="sh2-what"></a>

<!--UML:instances このサイトの作業-->

- **12 月 10 日ごろ**：ページの版とレビューの行を、台帳から作るようにしました。読み物「心の現状分析手法」を置きました。
- **12 月 13〜14 日**：英語版を増やしました。検索での出方を見る道具をつなぎました。サイトのアーキテクチャのページと、AI協働のやり方の目次を置きました。
- **12 月 15〜17 日**：作業の決まりを見直し、毎回読む短い文書にまとめました。ページの種類を設計し、UML などの図にしました。HOME の頭の作りを見直し始めました。

<!--FIGURE:site-history-2-uml-->

それより前の一か月は、「[このサイトの歩み：一つにまとめてからの一か月](site-history.html)」にあります。

## このページについて

<a id="sh2-about"></a>このページは、区切りごとに書き足します。数は 2026 年 12 月 17 日に数えました。commit とページの数は、このサイトの変更の記録から数えました。トークンは、作業した計算機に残っている Claude Code の記録から数えたもので、ほかの場所で動かした分は入っていません。日付は日本時間です。作業の跡は、[GitHub の変更の記録](https://github.com/uminomae/project-design-theory/commits/develop/)にすべて残っています。
