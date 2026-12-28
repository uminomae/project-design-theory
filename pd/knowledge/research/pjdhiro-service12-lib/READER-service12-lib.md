# サービス設計12箇条で使う、小さなやり方

<!-- 工事中（2026-12-28）。reader/service12-lib.html に組み立てる（noindex）。種類はやり方（proc）。条をまたいで呼び出す小さなやり方の、解説のページ。中身の正本は同じフォルダーの pjdhiro-service12-lib.json で、ここには書かない（組むのは pd/scripts/service12_lib_markup.py）。JSON に一件足したら、下の「小さなやり方」の章に、同じ名の見出しと印の組を足す（合わなければ組み立てが止まる）。条のページからは <!--S12:id--> で呼ぶ。人の話を聞くときの心の保ち方は listening-mind が持ち、ここには写さない -->

<div class="reader-lead glow-card" id="s12-gist"><span class="reader-lead__label">ざっくりいうと</span>
<p>このページは、サービス設計12箇条のやり方のページが呼び出す、小さなやり方を集めています。pjdhiro の依頼で、Claude が書きました。</p>
<p>問い：条が変わっても、くり返し使うやり方は何でしょうか。</p>
<p>今のところの答え：第1条から取り出したものがあります。ほかの条を作りながら、足していきます。</p>
<p>骨格：早見の表から小窓で開いて使います。表の下に、全部の中身を並べます。</p>
</div>

<p class="reader-summary__title">概要</p>

<p class="reader-lead"><span class="reader-lead__label">問い</span>十二の条を一つずつ手順にすると、同じようなやり方が、あちこちに出てきます。どうすれば、同じ説明を何度も読まずに使えるでしょうか。</p>

<div class="reader-lead"><span class="reader-lead__label">今の答え</span>
<p>二つ以上の条で使いそうなやり方のうち、このサイトのほかのページに見当たらなかったものを、一つずつ名前を付けて、ここに置きます。もうあるやり方は、条のページから、もとのページの当たる所を開きます。条のページからは、名前を押すと小窓で開きます。条ごとの事情は、呼ぶ側のページに書きます。</p>
</div>

<!--S12-INDEX-->

<!--UML:operations 12箇条の小さなやり方 | サービスを作る人 | このページ | 順なし | 案内だけ-->

<!--FIGURE:service12-lib-uml-->

<details id="llm-handover" class="acc llm-handover" data-audience="llm"><summary>LLM への申し送り事項</summary><ul><li>小さなやり方の分け方と名前は、Claude の案です。数は閉じていません。</li><li>一つずつは順に行うものではありません。要るものだけを、条の手順から呼び出します。</li></ul></details>

## 小さなやり方

<!--OPEN-->

### 気持ちから、推測に気づく

<!--UML:on いま湧いている気持ち-->

<!--S12-ITEM:guess-->

### 出どころを添えて、推測を分ける

<!--UML:on 分かっているつもりのこと-->

<!--S12-ITEM:source-->

### まだ聞いていない人を足す

<!--UML:on 関わる人の一覧-->

<!--S12-ITEM:missing-->

### ありうることを並べる

<!--UML:on 一つに決めかけた答え-->

<!--S12-ITEM:widen-->

### 見たことで、ありうることを書き直す

<!--UML:on 並べておいた、ありうること-->

<!--S12-ITEM:revise-->

### 見聞きしたことをつないで、課題に仮の名前を付ける

<!--UML:on 調べて分かったこと-->

<!--S12-ITEM:name-->

### 名前を替えて、直す先の違いを見る

<!--UML:on 課題に付けた名前-->

<!--S12-ITEM:whom-->

### 起きたことと、解釈を分けて書く

<!--UML:on 見たり聞いたりしたこと-->

<!--S12-ITEM:split-->

### 平均に隠れた一件を探す

<!--UML:on 平均や合計の数字-->

<!--S12-ITEM:outlier-->

### 確かめた線と、推測の線を分ける

<!--UML:on 原因と結果の線-->

<!--S12-ITEM:lines-->

## 人の話を聞くときは

<!--OPEN-->

<a id="s12-listening"></a>人の話を聞いているあいだの心の保ち方は、12箇条の外でも使います。「[話を聞いているあいだ、自分の心をどう保つか](listening-mind.html)」に分けて置き、条のページからは同じように小窓で開きます。

## 保持論点

- 一つの条にしか出てこないやり方は、条のページに残すのか、ここに移すのか。
- どこまで一般にすると、どの仕事にも当てはまるだけの言葉になってしまうのか。

## このページについて

<a id="s12-method"></a>「[サービス設計12箇条の第1条を、実際にやる](service-design-12-1.html)」と「[サービス設計12箇条の第2条を、実際にやる](service-design-12-2.html)」の手順から取り出しました。取り出し方と文は Claude の案で、実際の仕事の場では試していません。

十二の条の中身は「[サービス設計12箇条とは](what-is-service-design-12.html)」に、このサイトの言葉での読み方は「[サービス設計12箇条を、このサイトにつなぐ](service-design-12.html)」にあります。

## 出典

<!--OPEN-->

<a id="s12-sources"></a>

- デジタル庁（2026）『デジタル・ガバメント推進標準ガイドライン実践ガイドブック』DS-120（2026-06-12 改定）。利用者として挙げている人は pp.138–143（PDF の通し番号）。[公式の PDF](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/0af5ce68/20260715_resources_standard_guidelines_guideline_05.pdf)
- ほかの見方の出典は、リンク先のそれぞれのページにあります。
