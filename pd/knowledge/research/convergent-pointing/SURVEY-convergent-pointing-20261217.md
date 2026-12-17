# 偏りの違う見方を並べて、記号にしづらい概念を指すやり方：数学と方法論での言い方（調べの記録・2026-12-17）

Issue #263 の下調べ。対 LLM の指し示し方を、数学・方法論の語でどこまで正確に言えるかを、原典の本文で確かめた。読者に指さない記録。

## 確かめた事実

| 主張 | 判定 | 原典（本文を読んだ所） |
|---|---|---|
| 共通因子モデルでは、独自因子は互いに無相関で、共通因子とも無相関と仮定する | 正しい（仮定。同じ本の別の箇所では independent とも書き、語は揺れる） | Harman, H. H. (1967) *Modern Factor Analysis*, 2nd ed., Univ. of Chicago Press, §2.4–2.5. https://archive.org/details/ModernFactorAnalysis |
| 誤差の因子は検査どうしで無相関なので、検査ごとに一つずつ置く | 正しい | Thurstone, L. L. (1947) *Multiple-Factor Analysis*, Univ. of Chicago Press, ch. 3. https://archive.org/details/dli.ernet.17805 |
| 指標どうしの相関は、共通因子の負荷の積だけで決まり、独自因子は相関行列の対角にしか効かない | 正しい | Harman 式 2.27、Thurstone 式 31 |
| 指標が互いに無相関なら共通因子は出ない | 因子が一つのときだけ正しい。因子が二つ以上では、負荷の行が直交すれば共有していても無相関になりうる（反例 (1,1) と (1,−1) は Claude の計算） | ― |
| 局所独立（潜在の層を固定すると項目が独立）は、因子分析の独自因子の無相関に対応する | 条件付き。局所独立は完全な独立で、無相関より強い。Lazarsfeld は自分の理論を、因子分析を質的な材料に合わせたものと書く | Lazarsfeld, P. F. (1950) ch. 10–11, in Stouffer et al., *Measurement and Prediction*, Princeton UP, pp. 383, 469–471. https://archive.org/details/dli.ernet.4328 |
| 平均を引いた変数では、相関は二つの偏差ベクトルの角の余弦。相関 0 と直交は同じ（分散が 0 でないとき） | 正しい | Harman §4.9 |
| 同じ特性を、できるだけ違う方法で測った二つの試みの一致が妥当性。方法の独立は程度の問題 | 正しい（Claude が本文で確かめた） | Campbell, D. T. & Fiske, D. W. (1959) Convergent and discriminant validation by the multitrait-multimethod matrix. *Psychological Bulletin* 56(2), 81–105. doi:10.1037/h0046016, p. 83 |
| 概念は、一つでなく二つ以上の、できるだけ違う操作に移し、独立な測りが共に持つ所で最もよく表される。これを多重の操作主義・収束の操作主義・方法の三角測量と呼ぶ | 正しい（Claude が本文で確かめた） | 同 p. 100–101 |
| 因子得点は指標の一次結合。因子が一つなら Bartlett の推定は、偏りの分散の逆数に比例する重みの加重平均。単純平均になるのは負荷も独自分散も等しいときだけ | 条件付き（加重平均の形は式からの Claude の導出） | Harman ch. 16, §16.8 |
| 多様性予測定理（集団の誤差＝平均の個人誤差−予測の分散）は、平均がどれだけ真の値に近いかの話 | 正しい。指標の共分散を担う潜在の変数を見る話とは別 | Page, S. E. (2007) Making the Difference: Applying a Logic of Diversity. *Academy of Management Perspectives* 21(4), 6–20 |

Campbell & Fiske の二行のほかは、調べを任せた Claude のエージェントが本文を読んで確かめたもの。公開文に引く前に、引く行だけを読み直す。

読めなかったもの：Lawley & Maxwell (1971)・Lazarsfeld & Henry (1968)・Lord & Novick (1968)・Webb et al. (1966) *Unobtrusive Measures*・Denzin (1970) *The Research Act*・Page (2007) *The Difference*。「triangulation の語は Webb ほか 1966 が作った」という二次資料の言い方は、Campbell & Fiske 1959 がすでにその語を使っていることと食い違う。

## 言えること・言えないこと（Claude の整理）

- 言える：偏りが互いに無相関な見方を並べれば、見方どうしの一致は共通のものだけから来る。
- 言える：Campbell & Fiske の多重の操作主義は、記号にしづらい概念を、できるだけ違う複数の操作に移し、共に持つ所で表す、という形で、このやり方にいちばん近い。
- 言えない：因子分析は、多くの個体にわたる共変を使う。一つの概念を一度照らすだけでは相関は出ない。一回きりの対象には、因子分析より、収束（三角測量）のほうが当たる。
- 言えない：偏りが無相関なことは観測できず、仮定にとどまる。共通因子は決めきれず、推定しかできない。
- 言えない：「共通に残る」は、中身が重なる所でなく、共に変わる所のこと。
- 平均について：因子の推定も加重平均の形を取りうる。「平均に丸めない」と書くなら、「等しい重みの平均（一般・通説）に丸めない」の意味に限る。
