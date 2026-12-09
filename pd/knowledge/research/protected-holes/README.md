# 恐れの種類とは

正本は `READER-protected-holes.md`。生成は `pd/scripts/build-reader-lp.py`（ひな形 `pd/scripts/reader-protected-holes-template.html`）→ `pd/reader/protected-holes.html`。工事中（noindex・`creativeWorkStatus: Draft`）。見方の軸を試すための叩き台で、HOME・棚・サイトマップ・llms には載せない。

## 起点

`docs/rules/stance.md` 1-4 の止観の行の下（2026-12-07）：本人は、段階でなく、性格・気質・恐れの種類で分けた細かな見取り（リソの型 × レベルの 81 通りのようなもの）で心を見ている。段階で分けるのは数ある視点の一つ。この見方を置く概念ページとして作った。判断のページで選ばれた形は `docs/rules/decisions.md` の「恐れの種類とは」の行。

## 言い方の出所

- 守りたい穴の語と海の像：「発達段階と心理的防衛機制」（`pd/knowledge/research/defense-mechanisms/READER-stages-defense.md`）の冒頭のカード。カードの言葉は写しただけで、言い換えていない。
- リソの実践での使い方のカード：「性格とは」（`pd/knowledge/research/personality/READER-personality.md`）の第三部のカード。
- 併発のカード：「発達段階と心理的防衛機制」のカード。（リソで十分のカードは、2026-12-08 にページを短くしたときに外した。各段階に五種類の仮説のカードも、同じ日に外した。このカードは pjdhiro の言葉でなく、Claude の調べから出た仮の見立てだった。2026-12-10 に帰属を直した）
- 新しい発言は写していない。

## 載せていないもの（本で確かめてから入れる）

- 型ごと・レベルごとの現れの要約と、升のまわりで目立つ渦の呼び名（パーソナリティ障害の名）。材料は `pd/knowledge/research/defense-mechanisms/ANALYSIS-riso-grid-20261122.md` にあるが、pjdhiro が手元の本で確かめるまで公開文に出さない。章「型とレベルを掛けた見取り」に枠だけを工事中で置いた。
- 未照合のもの（Core Dynamics の表・カーンバーグ・マックウィリアムズ・PDM-2 ほか）は本文の根拠にしていない。

## 置いているもの

- 概念ページの部品の順に章を並べ、部品の見出しの直後に `<!--CP:…-->` を置いた。五段階で見る章は、当てはめを保留にした。
- 章「発達の段階と性格は、恐れでどうつながるか」の対応表（2026-12-08）：五つの穴を行に、段階の側（クック＝グロイター 2013 の主な不安。訳は `mind-state-words.json` の items）と性格の側（アレクサンダーとシュニプケ 2020 の根の恐れ。訳は「性格とは」の表）を列に置いた。行への当て方は言葉の重なりによる Claude の当てで、語の重ならない欄は「推測」と書き、当てられない欄は「まだ当てていない」とした。パーソナリティ障害の名と、リソの対応の表（Table 14.3）は入れていない。
- 段階の受け取られ方の表は `mind-state-words.json` の `protected-holes`（`<!--WORD-TABLE:protected-holes-->`）。まとめのページには出さない（`summary: false`。工事中の叩き台のため）。
- 図を入れる所は `<!--FIGURE:protected-holes-three-cuts-->` と `<!--FIGURE:protected-holes-levels-move-->`（頼む文は `concept-figures.json`。status は none）。
