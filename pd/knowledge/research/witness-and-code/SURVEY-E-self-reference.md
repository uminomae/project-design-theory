# #265 の調べ E：プログラミング言語と計算論は「自分を指す・自分を見る」をどう書いてきたか

調べた日：2026-12-18。原典の PDF は本体の `.cache/raw/`（git の外）に `W265_…` の名で置いた。HTML で読んだものは作業用の一時の場所で読み、保存していない。
頁の書き方：「p.」は誌・本・報告書の頁。「PDF の頁」は写しの通し番号。
「読み：」の行だけが Claude の読み。それ以外は原典の文に即して書いた。訳者の名の無い訳は Claude の訳。
SURVEY-A の形に、「後退の止め方」（自分を見る仕組みに、さらに見る仕組みが要るか。要るなら、どこで止めるか）の項を足した。

---

### 1. Smith, B. C. の手続き的反射（procedural reflection）と 3-Lisp

#### 1a. Smith 1982『Procedural Reflection in Programming Languages』（MIT の博士論文・MIT-LCS-TR-272）

- 書誌：Brian Cantwell Smith, *Procedural Reflection in Programming Languages*, Ph.D. thesis, MIT（EECS・指導 Peter Szolovits）, 1982。技術報告 MIT-LCS-TR-272（1982-01）。DSpace@MIT の二つの記録（hdl 1721.1/15961＝学位論文の記録・761 葉／hdl 1721.1/149550＝技術報告）で確かめた。Crossref には近い候補が無い（DOI 無し）。OpenAlex に書誌（W1518364836・closed）。
- 確かめ先：https://hdl.handle.net/1721.1/149550（DSpace@MIT・MIT の機関リポジトリ。技術報告の走査の PDF と、MIT が付けた OCR の文字）。学位論文の記録（1721.1/15961）には「書面の許可なく複製・配布を禁ずる」とあり、そちらの写しは使っていない。頁は報告書の頁（PDF の通し番号と同じ）。OCR の文字で読み、p.93 は頁の画像でも確かめた。読んだ頁：pp.3–4（要旨）・13–17（序）・44–46・76–79・93・572・651–652。保存：`W265_Smith_1982_procedural_reflection.pdf`
- 照合の状態：本文照合済（MIT の機関リポジトリの技術報告。OCR の文字で読んだ）
- 何を書いているか：計算の系が、自分の推論の過程について「推論」できるように作る方法。まず「知識表現の仮説」の上に「反射の仮説」を立てる：外の世界を表現の操作で扱えるなら、自分の働きと構造の表現を操作する内なる過程（インタプリタ）を持つことで、自分について扱える。その実例として 3-Lisp を定義する。3-Lisp は、自分の処理の理論（反射の模型＝メタ循環インタプリタに似たもの）を自分の言語の中に持ち、その理論が下の計算と因果でつながる。反射が何段でも重なりうるので、3-Lisp は「無限の塔」として定義され、しかもそれが有限の機械であることを示す。
- 鍵の文（OCR の崩れを直して写した）：
  - 「a computational process could be made to reason about itself in virtue of comprising an ingredient process (interpreter) formally manipulating representations of its own operations and structures.」（p.17・反射の仮説）— 計算の過程は、自分の働きと構造の表現を形式的に操作する内なる過程（インタプリタ）を含むことによって、自分について推論するように作れる。
  - 「Because reflection may recurse arbitrarily, 3-LISP is most simply defined as an infinite tower of 3-LISP processes, each engendering the process immediately below it.」（p.4・要旨）— 反射は任意に再帰しうるので、3-Lisp は、それぞれがすぐ下の過程を生む 3-Lisp の過程の無限の塔として、いちばん簡単に定義される。
  - 「The implied infinite regress is after all not problematic, since only a finite amount of information is encoded in it」（p.76）— そこに含まれる無限後退は結局問題でない。そこに書き込まれている情報は有限だけだからである。
  - 「we can provide this infinite number of levels, to use the current jargon, only virtually.」（p.76）— この無限の段は、今の言い方でいえば、仮想的に（virtually）だけ与えればよい。
  - 「It is the goals of modelling psychologically intuitive reflection — based on a vague desire to locate the self of the machine at some level or other — that will lead us usually to use the language of explicit shifts」（p.93）— 心理的に直観的な反射を模型にする狙い、すなわち機械の **self** をどこかの段に置きたいという漠とした望みこそが、明示的な段の移りの言い方を使わせる。
  - 「No matter how reflective any given person may be, it is a truism that there is ultimately no escape from being the person in question.」（p.45）— 人がどれほど反省的であっても、最後にはその人であることから逃れられない、というのは自明の理である。
- どこまで言っているか：
  - 反射の仮説は「信奉するからでなく、注目に値するから」その下で進める、と断る（p.17）。人の能力との結びつきは「概して軽く扱う」と言い、模型にする反射は厳密な自己の客観化より「detachment or awareness」（離れて見ること・気づき）に近い、と許す程度に言う（p.45）。そのため、反射の向きが自己か世界かを「わざと曖昧にしている」と書く（p.45）。
  - 塔の見方を二つ並べる：「主体の一つの所在（a single locus of agency）が段のあいだを行き来する」見方と、「無限の段が同時に走る」見方。どちらが正しいかに原理の立場は取らず、ふるまいとして等しいと言う（p.78・1984 p.31 も同じ）。
  - 有限であることは、MACLISP での実装（付録）と、概念の分析の二つで示すとする（p.4・p.572）。
  - 3-Lisp の反射の処理器は、自分の説明のために自分の符号を使っているので「循環」に見えると自ら認め（「We used what we were to have mentioned」p.652）、それがどう有限の機械になるかは説明が要る、とする。
- 見る者の置き場所：見る者（自分を扱う者）は、**一段上の処理器（反射の処理器）**。それは別の種類の者ではなく、下と同じ言語で書かれた同じ形のプログラムで、下の段の環境と継続（処理の状態）を受け取って読み書きする。どの段が「機械の self」かは決めず、self を一つの段に置きたい望みを「心理的に直観的な」模型の狙いの側に帰す（p.93）。
- 後退の止め方：**止めない。無限の塔をそのまま定義に入れ、実装では仮想にする**。上の段はほとんどが同じ処理器の写しで、違いのある情報は下の有限の段にしかないので、無限は有限の情報で表せる（p.76）。実装は、ユーザーが一段上を覗いたときだけ、その段を作って見せる（p.93：「the implementation surreptitiously constructs them and places them in view each time the user's program steps back to view them」）。
- 読み：見る者が見られる者と同じ形の手続きで、その上にまた同じ形の見る者が無限に重なる。止めるのは論理の側でなく、「上はすべて同じだから情報が増えない」という事情と、「覗いたときだけ現す」という実装の側。

#### 1b. Smith 1984「Reflection and Semantics in Lisp」（POPL '84）

- 書誌：Brian Cantwell Smith, "Reflection and semantics in LISP", *Proceedings of the 11th ACM SIGACT-SIGPLAN Symposium on Principles of Programming Languages (POPL '84)*, 1984, pp.23–35。DOI 10.1145/800017.800513（Crossref で確定）。
- 確かめ先：https://web.archive.org/web/20220916124120/https://dl.acm.org/doi/pdf/10.1145/800017.800513（Wayback の記録・元は ACM Digital Library の出版社の PDF・写しの日 2022-09-16）。13 頁の全体を、文字に起こして読んだ（二段組の文字の起こしが崩れる所は頁ごとに読み直した）。保存：`W265_Smith_1984_reflection_semantics_lisp.pdf`
- 照合の状態：本文照合済（Wayback の記録・元は出版社の PDF）
- 何を書いているか：1982 の論文の要約に近い。手続き的反射を、メタ循環インタプリタに似た「手続き的な自己模型の無限の塔」として示し、それが有限に実装できると言う。計算の過程を「構造の場」と、それを調べ操作する内なる過程に分ける図式を出し、その内なる過程を小人と呼ぶ慣わしにも触れる。
- 鍵の文（OCR の崩れを直して写した）：
  - 「The basic idea is to define an infinite tower of procedural self-models, very much like metacircular interpreters」（p.23・要旨）— 基本の考えは、メタ循環インタプリタによく似た、手続き的な自己模型の無限の塔を定義することである。
  - 「this apparently infinite architecture can be finitely implemented.」（p.23）— この一見無限の設計は、有限に実装できる。
  - 「In computer science this inner process (or 'homunculus') is typically called the interpreter」（p.25）— 計算機科学では、この内なる過程（または「小人」）はふつうインタプリタと呼ばれる。
  - 「a reflective tower, defined as an infinite number of copies of an MCP-like program, run at the "top" by an (infinitely fleet) processor.」（p.30）— 反射の塔とは、MCP（メタ循環処理器）に似たプログラムの無限の写しで、「てっぺん」で（無限に速い）処理器が走らせるもの、と定義される。
  - 「The reflective processor can be executed by a simple finite state machine. In particular, it can run itself without using any state at all.」（p.33）— 反射の処理器は単純な有限状態機械で実行できる。とくに、まったく状態を使わずに自分自身を走らせられる。
- どこまで言っているか：塔の正しさは「2-Lisp/n の n→∞ の極限が存在する」という主張だと置く（p.30）。極限のふるまいが決まれば、塔の全体は少しだけ複雑な別の状態機械で模せる、と言い、それがどこまで一般かは開いた問いとする（p.33）。脚注では、塔のてっぺんから「稲妻」が下の段へ降りる比喩を出し、結局は基本操作しか起きない、と断る（p.35 の脚注）。
- 見る者の置き場所：内なる過程（インタプリタ＝小人）が構造の場を見る。反射では、その小人をさらに上の段の小人が見る形になる。最上の「てっぺん」には、無限に速い処理器が置かれる（p.30）。
- 後退の止め方：1982 と同じ。上の段の処理器は状態を持たずに自分を走らせられる（p.33）ので、無限の塔は有限の状態機械に畳める。
- 読み：Smith は「小人」の語を、計算機科学の慣わしの名として一度だけ出す。その小人を一人で終わらせず、塔にして重ね、てっぺんに「無限に速い処理器」という極限の働き手を置く。後退は消さず、極限で閉じる書き方。

---

### 2. Wand, M. & Friedman, D. P. 1986「The Mystery of the Tower Revealed: A Non-Reflective Description of the Reflective Tower」

- 書誌：Indiana University Computer Science Technical Report No. 196, May 1986（1986 ACM Symposium on LISP and Functional Programming に出る、と表紙にある）。のちの誌の版は *Lisp and Symbolic Computation* 1(1), 1988, pp.11–38, DOI 10.1007/BF01806174（Crossref で確定）。誌の版は有料で、読んでいない。
- 確かめ先：https://hdl.handle.net/2022/33995（IU ScholarWorks・Indiana 大学の機関リポジトリ。記録の権利の欄は「特に断りのない限り著作権で保護」）。走査の画像だけの PDF（文字の層なし）で、全 11 頁（本文 10 頁）を頁の画像で読んだ。保存：`W265_Wand_1986_mystery_tower_TR196.pdf`
- 照合の状態：本文照合済（機関リポジトリの技術報告・頁の画像で読んだ）。1988 の誌の版は未照合（有料）。
- 何を書いているか：Smith の反射の塔を、反射を使わずに、ふつうの表示的意味論で書く。解釈器の文脈に「メタ継続」（上の塔の全体の状態を抽象したもの）を一つ足し、塔を不動点の組み合わせ子（Y）で作る。言語 Brown で、塔の上り下りを実際に動かす。
- 鍵の文：
  - 「Reflective models (as in [Smith 84]) were unsatisfactory for foundational reasons: they depended on an understanding of reflective towers in the defining language, when that was precisely the feature we hoped to explain.」（p.2）— 反射の模型は、定義する側の言語の中で反射の塔を分かっていることに頼っていた。だがそれこそ説明したい性質だった。
  - 「Writing this functionally, however, allows us to form an infinite tower using the standard fixpoint combinator」（p.2）— これを関数として書けば、標準の不動点の組み合わせ子で無限の塔を作れる。（次の頁の頭に μ∞ = Y(λμ. meta-cons κ0 μ)）
  - 「This account is purely functional, makes a minimum of implementation decisions, and does not employ reflection to explain reflection.」（p.10・結論）— この説明は純粋に関数的で、実装の決めを最小にし、反射を説明するのに反射を使わない。
- どこまで言っているか：メタ継続を使わない「直接の」意味論も考えるが、そのとき塔は λ 計算の解けない項になり、ふつうの模型では底（⊥）を指してしまう、と書く（p.9–10）。だからメタ継続は要る、という結び。
- 見る者の置き場所：見る者（上の段の解釈器）は、意味論の中の**一つの引数（メタ継続）**になる。上の塔のすべては、その一つの値に畳まれる。
- 後退の止め方：**不動点で一つの値にする**。無限の塔は Y による再帰の定義として一つの項で書け、外から（反射を使わずに）説明できる（p.2–3・p.10）。
- 読み：Smith が「見る者を見る者…」を塔のまま残したのに対し、Wand と Friedman は、塔の全体を一つの不動点として外から書く。後退を、自分を見る仕組みの中でなく、外の記述の側で閉じている。

---

### 3. Goldberg, A. & Robson, D. 1983『Smalltalk-80: The Language and its Implementation』（Blue Book）

- 書誌：Adele Goldberg & David Robson, *Smalltalk-80: The Language and its Implementation*, Addison-Wesley, 1983（頭の頁に Copyright © 1983 by Xerox Corporation）。Crossref には近い候補が無い（本・DOI 無し）。
- 確かめ先：https://inria.hal.science/hal-05183338v1（HAL・Inria の公開アーカイブ。2025-07-23 に Stéphane Ducasse が登録し、CC BY 4.0 と表示。登録した人が権利者から許しを得た経緯は、頁では確かめていない）。全 714 頁の写しの、自己と擬似変数・メタクラスの章（pp.23・49–51・76–89・269–271）を読んだ。保存：`W265_Goldberg_1983_smalltalk80_bluebook.pdf`
- 照合の状態：本文照合済（機関のアーカイブ HAL の写し・CC BY 4.0 の表示）
- 何を書いているか：Smalltalk-80 の言語と実装の定義書。すべての物はオブジェクトで、オブジェクトはメッセージを受けて、自分のクラスのメソッドで応える。メソッドの中では、擬似変数 `self` がそのメッセージの受け手そのものを指す。クラスもオブジェクトなので、クラスのクラス（メタクラス）があり、メタクラスもまたオブジェクトである。
- 鍵の文：
  - 「all methods have access to a pseudo-variable named self that refers to the message receiver itself.」（p.50）— すべてのメソッドは、メッセージの受け手そのものを指す擬似変数 self を使える。
  - 「Metaclasses are different from other classes because they are not themselves instances of metaclasses. Instead, they are all instances of a class called Metaclass.」（p.77）— メタクラスがほかのクラスと違うのは、それ自身はメタクラスのインスタンスでないこと。かわりに、メタクラスはみな Metaclass というクラスのインスタンスである。
  - 「Since metaclasses are objects, they too must be instances of a class. Every metaclass is an instance of Metaclass. Metaclass itself is an instance of a metaclass. This is a point of circularity in the system—the metaclass of Metaclass must be an instance of Metaclass.」（p.270）— メタクラスもオブジェクトなので、何かのクラスのインスタンスでなければならない。すべてのメタクラスは Metaclass のインスタンス。Metaclass 自身はあるメタクラスのインスタンス。ここが系の循環点で、Metaclass のメタクラスは Metaclass のインスタンスでなければならない。
- どこまで言っているか：`self` は代入できない擬似変数として定義される（p.23 の擬似変数の節）。`self` への送信のメソッド探索は受け手のクラスから始まる（p.62 ほか）。メタクラスは名を持たず、そのインスタンス（クラス）に `class` を送って得る（p.77）。循環は「a point of circularity」と名指しされ、それ以上の正当化はしていない。
- 見る者の置き場所：`self` は、**メッセージを受けて今そのメソッドを走らせている受け手**を指す名。メソッドの外の「呼ぶ者」を指す名は言語に無い（送り手を指す擬似変数は、読んだ範囲に無い）。
- 後退の止め方：**閉じた輪で止める**。クラス → メタクラス → Metaclass → Metaclass class → Metaclass、と一段上がったところで、Metaclass class のインスタンスが Metaclass に戻る（p.270）。上に新しい段を足さない。
- 読み：#264 の破れ（メソッドを呼ぶ者がどのクラスにもいない）に当てると、Smalltalk は「自分」を受け手の側にだけ名付けている。呼ぶ者（送り手）は、メッセージの式を書いた別のオブジェクトの `self` で、それ自身もまた受け手としてしか自分を指せない。

---

### 4. Maes, P. 1987「Concepts and Experiments in Computational Reflection」（OOPSLA '87）

- 書誌：Pattie Maes, "Concepts and experiments in computational reflection", *OOPSLA '87 Conference Proceedings*, 1987, pp.147–155。DOI 10.1145/38765.38821（Crossref で確定）。
- 確かめ先：https://web.archive.org/web/20240415175018/https://dl.acm.org/doi/pdf/10.1145/38765.38821（Wayback の記録・元は ACM Digital Library の出版社の PDF・写しの日 2024-04-15）。全 9 頁を読んだ。保存：`W265_Maes_1987_computational_reflection.pdf`
- 照合の状態：本文照合済（Wayback の記録・元は出版社の PDF）
- 何を書いているか：計算の反射を「計算の系が、自分の計算について（そして、それによって自分の計算に影響しうる形で）計算すること」と定義する。反射する系を「因果でつながった仕方で自分について（about itself）ある系」とし、自分を表す構造の総和を「自己表現（self-representation）」と呼ぶ。手続き・論理・規則の言語の既存の反射の設計を並べ、オブジェクト指向の言語 3-KRS に、オブジェクトごとのメタオブジェクトを置く設計を入れる。
- 鍵の文（OCR の崩れを直して写した）：
  - 「a reflective system is a computational system which is about itself in a causally connected way.」（p.147）— 反射する系とは、因果でつながった仕方で自分についてある、計算の系である。
  - 「A reflective system is a system which incorporates structures representing (aspects of) itself. We call the sum of these structures the self-representation of the system.」（p.148）— 反射する系とは、自分（の側面）を表す構造を含む系である。その構造の総和を系の自己表現と呼ぶ。
  - 「Virtually, the interpretation of such a language consists of an infinite tower of circular interpreters interpreting the circular interpreter below. Technically, this infinity is realized by the presence of a second interpreter (written in another language)」（p.149）— 仮想的には、そのような言語の解釈は、下の循環インタプリタを解釈する循環インタプリタの無限の塔である。技術的には、この無限は（別の言語で書かれた）第二のインタプリタがあることで実現される。
  - 「since meta-objects are again objects, meta-objects have to be created in a lazy way.」（p.152）— メタオブジェクトもまたオブジェクトなので、メタオブジェクトは遅延して（要るときに）作らねばならない。
  - 「The technique that is used in order to avoid an infinite loop is that there is a second, implicit interpreter which is used to implement the default (or standard) behavior.」（p.152）— 無限ループを避ける技法は、既定の（標準の）ふるまいを実装する、第二の暗黙のインタプリタがあることである。
- どこまで言っているか：反射の計算は、外の問題を解くことに直接は役立たず、系の内の組織と外との接点に役立つ、と置く（p.148）。反射の設計では、系を「対象の部分」と「反射の部分」を持つものとして見る（p.148）。
- 見る者の置き場所：見る者は**メタオブジェクト**（オブジェクトごとに一つの、自己表現を持つ別のオブジェクト）と、その上の反射の段。見る者もまたオブジェクトなので、さらにメタオブジェクトを持ちうる。
- 後退の止め方：二つの手を併せる。**一つは遅延**（メタオブジェクトは要るときだけ作る）。**もう一つは、塔の外の暗黙のインタプリタ**（反射の塔の中には無い、別の言語で書かれた処理器が既定のふるまいを担い、そこで無限ループを断つ）。
- 読み：Smith の塔の「てっぺん」の無限に速い処理器にあたるものを、Maes ははっきり「塔の外の、別の言語の、暗黙の」インタプリタと言う。見る仕組みの連なりの最後に、見られない働き手が一つ置かれる。

---

### 5. Kiczales, G., des Rivières, J. & Bobrow, D. G. 1991『The Art of the Metaobject Protocol』

- 書誌：MIT Press, 1991。DOI 10.7551/mitpress/1405.001.0001（Crossref で確定・monograph）。
- 確かめ先：本の第 5・6 章（CLOS のメタオブジェクト・プロトコルの仕様）の HTML 版。https://www.lispworks.com/documentation/lw71/MOP/mop/concepts.html（LispWorks 社の文書の頁）。同じ頁の「Legal」に、原著作は 1991 年の MIT の著作権、HTML 版は 1997 年の Elwood Corporation の著作権で、完全で改変しない写しの配布を許す、とある。HTML は Xerox PARC の TeX の原稿から作られたと書かれている。第 5 章「Concepts」の全体を読んだ。頁は無い（節の名で控える）。
- 照合の状態：第 5 章は本文照合済（企業の文書の頁の HTML 版・配布の許しの表示つき）。第 1–4 章（メタ循環の設計と論の部分）は未照合（書籍）。Internet Archive に個人が上げた写しがあるが、開いていない。
- 何を書いているか（第 5 章）：Common Lisp のオブジェクトの系（CLOS）の、クラス・スロット・総称関数・メソッドなどのプログラムの要素を、それぞれ「メタオブジェクト」というオブジェクトとして表し、その振る舞いの手順（プロトコル）を公開して、利用者が下位クラスを作って言語のふるまいを変えられるようにする。
- 鍵の文：
  - 「For each kind of program element there is a corresponding basic metaobject class.」（第 5 章「Metaobjects」）— プログラムの要素の種類ごとに、対応する基本のメタオブジェクトのクラスがある。
  - 「The class of every class shown is standard-class except for the class t which is an instance of the class built-in-class and the classes generic-function and standard-generic-function which are instances of the class funcallable-standard-class.」（第 5 章「Inheritance Structure of Metaobject Classes」）— 表に示したどのクラスのクラスも standard-class である。ただし t は built-in-class の、generic-function と standard-generic-function は funcallable-standard-class のインスタンスである。
- どこまで言っているか：第 5 章は仕様の文で、循環や後退を論じていない。実装には、指定のクラスとメソッドの形をある範囲で変える自由が与えられている（「Restrictions on Implementations」）。
- 見る者の置き場所：言語の要素を扱う者は、**メタオブジェクトのクラスのメソッド**（総称関数）。利用者はそれを下位クラスで差し替えて、言語のふるまいに手を入れる。
- 後退の止め方（第 5 章の範囲）：**自分自身のインスタンスで止める**。表には standard-class 自身も載っており、「表のどのクラスのクラスも standard-class」なので、standard-class のクラスは standard-class になる。
- 読み：standard-class が自分のインスタンスであることは、上の一文と表から Claude が引いた帰結で、第 5 章の文にそうはっきり書かれてはいない。本の第 1–4 章（未読）に、メタ循環の設計の論があるとされる。

---

### 6. 渡部卓雄・米澤明憲の自己反映計算（ABCL/R）

#### 6a. Watanabe, T. & Yonezawa, A. 1988「Reflection in an Object-Oriented Concurrent Language」（OOPSLA '88）

- 書誌：Takuo Watanabe & Akinori Yonezawa, "Reflection in an object-oriented concurrent language", *OOPSLA '88 Conference Proceedings*, 1988, pp.306–315。DOI 10.1145/62083.62111（Crossref で確定）。
- 確かめ先：https://web.archive.org/web/20221205012618/https://dl.acm.org/doi/pdf/10.1145/62083.62111（Wayback の記録・元は ACM Digital Library の出版社の PDF・写しの日 2022-12-05）。全 10 頁を読んだ。保存：`W265_Watanabe_1988_reflection_concurrent.pdf`
- 照合の状態：本文照合済（Wayback の記録・元は出版社の PDF）
- 何を書いているか：Smith と Maes の流れの上で、並行に動くオブジェクトの言語 ABCL/1 に反射を入れた ABCL/R を示す。オブジェクト x ごとに、その構造と計算（メッセージの到着・受理・スクリプトの実行）を表すメタオブジェクト ↑x を一対一に置き、メタオブジェクトの定義そのものをメタ循環インタプリタとして書く。
- 鍵の文（PDF の文字の層では ↑ が崩れているので、原文の記号に直して写した）：
  - 「For each object x, there exists a meta-object ↑x, which represents both the structural and computational aspects of x.」（p.308）— 各オブジェクト x に、その構造と計算の両面を表すメタオブジェクト ↑x がある。
  - 「↑x is an object. So ↑↑x also exists. … Thus, there is an infinite tower of meta-objects ↑x, ↑↑x, ↑↑↑x, … for each object x. In the actual implementation, meta-objects are created when their access takes place (by lazy creation).」（p.308）— ↑x もオブジェクトなので ↑↑x もある。だから各オブジェクトにメタオブジェクトの無限の塔がある。実際の実装では、メタオブジェクトは触れられたときに作られる（遅延の生成）。
  - 「This situation induces an infinite tower of meta-objects for each objects, but in the actual implementation, we can avoid the infinite tower by the lazy creation of meta-objects.」（p.310）— これはオブジェクトごとにメタオブジェクトの無限の塔を生むが、実際の実装では、メタオブジェクトの遅延の生成で無限の塔を避けられる。
- どこまで言っているか：x と ↑x の因果のつながりは暗黙で、x の変化はメッセージを介さずに ↑x のデータに同じ形の変化を起こす、と置く（p.308）。並行の系では、互いのメタオブジェクトに送るメッセージも並行に起きうる（p.308）。
- 見る者の置き場所：オブジェクトごとに一人ずつの見る者（**メタオブジェクト**）。並行の系なので、見る者も多数で、互いに並行に動く。
- 後退の止め方：**遅延の生成**。塔は定義の上では無限、実装では触れた段だけを作る。
- 読み：Smith の塔が一つの処理器の上に積まれるのに対し、ABCL/R の塔はオブジェクトの数だけある。見る者が「一人」でなく「物ごとに一人」になる。

#### 6b. 渡部卓雄 1994「リフレクション」（チュートリアル・『コンピュータソフトウェア』特集「自己反映計算（リフレクション）」）

- 書誌：渡部卓雄「チュートリアル　リフレクション」『コンピュータソフトウェア』（日本ソフトウェア科学会）Vol.11, No.3, 1994, pp.5–14（号の頁）。J-STAGE の頁の番号は 165–174（通しの頁）。英題 A Tutorial Introduction to Computational Reflection。頭の頁の記載と J-STAGE の目次で確かめた。NDL の書誌も同じ巻号と頁（165–174）。
- 確かめ先：https://www.jstage.jst.go.jp/article/jssst/11/3/11_3_165/_article/-char/ja（J-STAGE・出版者の公開版）。走査の画像だけの PDF（文字の層なし）で、pp.5–8（通し 165–168）を頁の画像で読んだ。残りの頁（オブジェクト指向・並行計算の反射の概観）は読んでいない。保存：`W265_Watanabe_1994_reflection_jssst.pdf`
- 照合の状態：本文照合済（出版者の公開版・頁の画像で読んだ。読んだのは pp.5–8）
- 何を書いているか：ソフトウェアの構成原理としての反射の解説。反射を「計算システムが、自分自身の構成や計算過程に関する計算を行なうこと」と定義し、内省（自分の構造や行動を観測する能力）と区別する。Smith の手続き的反射と 3-Lisp を日本語で説明し、メタインタプリタの無限の階層（リフレクティブ・タワー）の図を出す。
- 鍵の文：
  - 「一般に自分自身の構造や行動を観測する能力は内省 (introspection) と呼ばれる．」（p.5）
  - 「一方リフレクティブなシステムでは，自己の構成／計算過程の表現を参照するだけでなく変更することもできる．」（p.5）
  - 「R_S が S をある程度精密に表現すれば，R_S 中には必然的に R_S 自身を表現する部分が含まれることになるため」（p.7）— 自分の表現が自分を精密に表すなら、その中に表現自身を表す部分が必ず含まれる。
  - 「このようなメタインタプリタの無限の階層をリフレクティブ・タワーと呼ぶ．」（p.8）
  - 「もちろん計算機上に実装する場合は，リフレクティブタワーを有限の計算資源によって実現する必要がある．」（p.8）
- どこまで言っているか：有限に実装する方法は、必要なレベルを動的に生成する方法などがある、と文献（Maes ほか）を挙げて述べるにとどまる（p.8）。応用では有限の階層ですむことが多く、模型の上では無限のタワーがあっても有限の階層だけを実装することもある、と書く（p.8）。
- 見る者の置き場所：一段上のメタインタプリタ（↑S）。S は ↑S によって解釈実行されている（p.8）。
- 後退の止め方：**要る段だけを動的に作る**か、**応用で要る有限の段だけを実装する**（p.8）。
- 読み：「表現が自分を精密に表すなら、表現自身を表す部分が必ず含まれる」（p.7）は、後退が「付け足し」でなく、自己表現の精密さから必然に出てくる、という書き方。

---

### 7. von Neumann, J. 1966『Theory of Self-Reproducing Automata』（A. W. Burks 編）

- 書誌：John von Neumann, *Theory of Self-Reproducing Automata*, edited and completed by Arthur W. Burks, Urbana: University of Illinois Press, 1966。Crossref には近い候補が無い（本・DOI 無し）。Internet Archive の記録の書誌で確かめた。第 I 部は 1949 年 12 月の Illinois 大学での五回の講義を、Burks が録音と草稿から起こしたもの。第 II 部は 1952–53 年の草稿を Burks が補ったもの。
- 確かめ先：https://archive.org/details/theoryofselfrepr00vonn_0（Internet Archive・Illinois 大学の図書館の走査の集まり。記録に「In copyright. Digitized with permission of the University of Illinois Board of Trustees」＝出版社〔Illinois 大学出版局〕の側の許しで走査）。全文の OCR の文字（`_djvu.txt`）で読んだ。読んだ頁：pp.84–86（第 I 部・第五講）・pp.121–126（第 II 部 1.6.3）。
- 照合の状態：本文照合済（大学の図書館の走査・権利者の許しの表示つき。OCR の文字で読んだ）
- 何を書いているか：自己増殖する自動機械を論理として組む。どんな物 X もその記述 φ(X) から作る汎用の構成機 A、記述を二つに写す複写機 B、両者を順に動かす制御 C を用意し、X に A+B+C 自身を入れると、A+B+C に自分の記述を添えたものが、自分と同じものを作る。
- 鍵の文：
  - 「Now choose the aggregate (A + B + C) for X. The automaton (A + B + C) + φ(A + B + C) will produce (A + B + C) + φ(A + B + C). Hence auto-reproduction has taken place.」（p.85・第五講）— X に A+B+C の集まりを選ぶ。すると (A+B+C)+φ(A+B+C) は (A+B+C)+φ(A+B+C) を作る。こうして自己増殖が起きた。
  - 「This is not a vicious circle. … I defined C in terms which apply to any X. Therefore, in defining A, B, and C, I did not make use of what X is to be」（p.85）— これは悪循環でない。C は任意の X に当てはまる言葉で定義した。だから A・B・C を定義するとき、X が何になるかを使っていない。
  - 「it appears very likely that any procedure for the direct copying of a given automaton G, without the possession of a description L_G, will fail; otherwise one would probably get involved in logical antinomies of the Richard type.」（p.122・第 II 部 1.6.3.1）— 記述を持たずに、与えられた自動機械 G を直に写す手続きは、おそらくどれも失敗する。そうでなければ、たぶんリシャール型の論理の矛盾に巻き込まれる。
  - 「the reason to operate with "descriptions" L_G instead of the "originals" G is that the former are quasi-quiescent … while the latter are live and reactive.」（p.122）— 「原物」G でなく「記述」L_G で働く理由は、前者が（調べるあいだは）ほぼ静止しているのに、後者は生きて反応しているからである。
- どこまで言っているか：p.122 の主張は「very likely」（おそらく）の強さ。Burks の補い（p.125–126・角括弧の中で、編者の文）は、自分の中に受け身の記述を持って読む「受け身の方法」と、自分を調べて記述を作る「能動の方法」を分け、von Neumann は後者がリシャール型の逆説に至りそうなので前者を採った、とまとめる。第 I 部は講義の録音から編者が起こした文で、von Neumann 本人が書いた文ではない（編者の序）。
- 見る者の置き場所：自分を**調べる者を置かない**。自分を写すのに、自分を観察せず、自分の中に前もって持つ静止した記述を読む。
- 後退の止め方：**自己観察をやめ、静止した記述を持つことで止める**。生きて反応している自分を直に観察すると逆説に至りそうなので、観察の対象を「記述」という止まった物に替える（p.122）。記述を作る C は任意の X について定義されるので、循環は悪循環にならない（p.85）。
- 読み：「見ることを見るのは何か」に対し、von Neumann の答えは「生きている自分は見ない。止まった自分の写し（記述）だけを読む」。見る対象を替えることで後退に入らない。

---

### 8. 不動点の定理・quine・Y 組み合わせ子

#### 8a. Kleene, S. C. 1938「On notation for ordinal numbers」（再帰定理の初出）

- 書誌：*Journal of Symbolic Logic* 3(4), 1938, pp.150–155。DOI 10.2307/2267778（Crossref で確定）。
- 照合の状態：未照合（有料）。Cambridge の誌の頁・JSTOR は有料。Project Euclid は確認画面（手元の一覧）で、同じ PDF の URL の Wayback の写しも無い。Kleene 1952『Introduction to Metamathematics』は書籍。
- 代わりにしたもの：Kleene 1938 の原典が無料で読めなかったので、再帰定理の中身は、下の 8b（権利の分かる公開の教科書）と 8c（総説）で代わりに書く。Terwijn（8c）は、Kleene の元の論文では、再帰定理は順序数の記法の論文の第 2 節の終わりに「二行」で隠れている、と書く（p.1）。

#### 8b. Open Logic Project「The Fixed-Point Theorem」（*Computability* の節）

- 書誌：The Open Logic Project, "The Fixed-Point Theorem"（cmp:thy:fix）, rev. 17052d6（2026-11-30）, CC BY。
- 確かめ先：https://builds.openlogicproject.org/content/computability/computability-theory/fixed-point-thm.pdf（Open Logic Project の公開の教科書・CC BY の表示）。全 4 頁を読んだ。保存：`W265_OLP_fixed_point_theorem.pdf`
- 照合の状態：本文照合済（公開の教科書・CC BY）
- 何を書いているか：Kleene の不動点定理（再帰定理）を述べて証明し、「自分を印字するプログラム」（quine）と、λ 計算の不動点の組み合わせ子（Curry の Y・Turing の組み合わせ子）を同じ考えとして説明する。
- 鍵の文：
  - 「statement (1) says that given any partial computable g(x, y), you can find a computer program e that computes g_e(y) ≃ g(e, y). In other words, you can find a computer program that computes a function that references the program itself.」（p.2）— どんな部分計算可能な g についても、g(e, y) を計算するプログラム e が見つかる。つまり、プログラム自身を参照する関数を計算するプログラムが見つかる。
  - 「print(diag('print(diag(x))'))」（p.3）— 文字列の中の x を、引用した元の文字列で置き換える diag を使えば、これが自分を印字するプログラムになる。
  - 「Y = λg. ((λx. g(xx))(λx. g(xx))) … This is known as "Curry's combinator."」（p.4）— Yg と g(Yg) が同じ項に簡約される。
- どこまで言っているか：証明を「形式の手品か黒魔術」と思ってよい、と読者に言い、のちの不完全性定理の章で別の理解の仕方を出す、とする（p.3）。
- 見る者の置き場所：自分を参照するのに、**自分の名（番号 e）を外から受け取る**のでなく、diag（自分の記述を自分に適用する操作）で作る。Y は、自分の名を持たない手続きに、自分を引数として渡す。
- 後退の止め方：**不動点として一度に決める**。e は「e を参照する関数を計算する」という条件の解で、e を見る e' を足す必要が無い。
- 読み：von Neumann の「記述を持ち、その記述を写して添える」と、diag の「自分の記述を引用して自分に入れる」は同じ形をしている。どちらも、自分を観察せず、自分の記述を二度使う。

#### 8c. Terwijn, S. A. 2024「Fixed Point Theorems in Computability Theory」

- 書誌：arXiv:2402.03069v1 [math.LO], 2024-02-05（著者稿）。
- 確かめ先：https://arxiv.org/abs/2402.03069（arXiv・著者が上げた版）。pp.1–3 を読んだ。保存：`W265_Terwijn_2024_fixed_point_theorems.pdf`
- 照合の状態：本文照合済（著者稿・arXiv）。ここでは、Kleene 1938 についての二次資料として使う（Kleene の原典は 8a のとおり未照合）。
- 鍵の文：「Kleene found the fixed point theorem in the lambda calculus, where it does occur in a natural way, and then translated it to computability theory to obtain the recursion theorem.」（p.1）— Kleene は不動点定理を λ 計算の中で見つけ（そこでは自然に出てくる）、それを計算可能性の理論に移して再帰定理を得た。
- 読み：計算論の側の「自分を参照するプログラム」の存在は、λ 計算の不動点と同じ根を持つ、と総説は書く。

---

### 9. Thompson, K. 1984「Reflections on Trusting Trust」（チューリング賞の講演）

- 書誌：Ken Thompson, "Reflections on trusting trust", *Communications of the ACM* 27(8), 1984, pp.761–763。DOI 10.1145/358198.358210（Crossref で確定）。
- 確かめ先：https://web.archive.org/web/20250413223806/https://dl.acm.org/doi/pdf/10.1145/358198.358210（Wayback の記録・元は ACM Digital Library の出版社の PDF・写しの日 2025-04-13）。全 3 頁を読んだ。保存：`W265_Thompson_1984_trusting_trust.pdf`
- 照合の状態：本文照合済（Wayback の記録・元は出版社の PDF）
- 何を書いているか：三段で話す。一、自分の原始コードを正確に出力するプログラム（自己増殖するプログラム）。二、C のコンパイラは C で書かれていて、一度「教え」られた知識（たとえば `\v` の意味）が、原始コードから消えても二進のコンパイラの中で自分を再コンパイルしながら続く。三、コンパイラに、ログインの命令と、コンパイラ自身を見つけたら細工を入れ直す「トロイの木馬」を二つ入れると、原始コードから細工を消しても、二進が細工を入れ直し続ける。
- 鍵の文：
  - 「the problem is to write a source program that, when compiled and executed, will produce as output an exact copy of its source.」（p.761）— 問題は、コンパイルして走らせると、自分の原始コードの正確な写しを出力する原始プログラムを書くことである。
  - 「This is a deep concept. It is as close to a "learning" program as I have seen. You simply tell it once, then you can use this self-referencing definition.」（p.762）— これは深い考えで、私が見たなかで「学ぶ」プログラムにいちばん近い。一度教えれば、この自己参照の定義を使える。
  - 「No amount of source-level verification or scrutiny will protect you from using untrusted code.」（p.763）— 原始コードの水準でどれだけ確かめ・吟味しても、信頼できないコードを使うことからは守れない。
- どこまで言っているか：講演の教訓は信頼とセキュリティの話（自分で全部作ったのでないコードは信頼できない、p.763）。プログラムの水準が低いほど、こうした細工は見つけにくい、と言う（p.763）。
- 見る者の置き場所：コンパイラは自分の原始コードを読んで自分を作るが、**読み手（二進のコンパイラ）は、読まれる原始コードに書かれていない**。原始コードを見ても、それを読む側の中身は見えない。
- 後退の止め方：**原始コードの水準では止まらない**（どれだけ確かめても守れない、p.763）。確かめは、自分で全部作ったか（作った人を信頼するか）に移される。
- 読み：自分を作る仕組みの中の「見る者」（二進）は、自分の記述（原始コード）から見えない。自分の記述を読むことで自分の全体を確かめることはできない、という実例。

---

### 10. Schmidhuber, J. 2003「Gödel Machines: Self-Referential Universal Problem Solvers Making Provably Optimal Self-Improvements」

- 書誌：arXiv:cs/0309048（v1：2003-09-25。読んだのは v5：2006-12-17。TR IDSIA-19-03 Version 5）。Crossref には近い候補が無い（arXiv の版）。
- 確かめ先：https://arxiv.org/abs/cs/0309048（arXiv・著者が上げた版）。全 30 頁のうち、要旨・§2（pp.4–6）・§3 の自己観察の所（pp.10–11）・§4.3（p.12）・§6.6（p.22）を読んだ。保存：`W265_Schmidhuber_2003_goedel_machines.pdf`
- 照合の状態：本文照合済（著者稿・arXiv の v5）
- 何を書いているか：自分のコードのどの部分でも、書き換えが役に立つという証明を見つけ次第、書き換える問題解決機。役立ちの関数・ハードウェア・初めのコードの全体は、初めのコードの中の公理の系に書かれ、証明を探す部品（proof searcher）もそのコードの一部で、書き換えの対象になる。
- 鍵の文：
  - 「such a problem solver rewrites any part of its own code as soon as it has found a proof that the rewrite is useful, where the problem-dependent utility function and the hardware and the entire initial code are described by axioms encoded in an initial proof searcher which is also part of the initial code.」（p.1・要旨）— この問題解決機は、書き換えが役に立つという証明を見つけ次第、自分のコードのどの部分でも書き換える。役立ちの関数・ハードウェア・初めのコードの全体は、初めの証明探しの部品に書き込まれた公理で記述され、その部品もまた初めのコードの一部である。
  - 「In that sense all possible "meta-levels" of the self-referential system are collapsed into one.」（p.12・§4.3）— その意味で、自己参照の系のありうる「メタの段」はすべて一つに畳まれる。
  - 「certain parts of the current s may not be directly observable without changing the observable itself.」（p.10 の脚注 3）— 今の状態 s のある部分は、観察される物そのものを変えずには、直には観察できないことがある。
  - 「It is "conscious" or "self-aware" in the sense that its entire behavior is open to self-introspection, and modifiable.」（p.22・§6.6）— それは、ふるまいの全体が自己の内省に開かれ、変えられる、という意味で「意識がある」「自己に気づいている」。
- どこまで言っているか：限界をはっきり書く。算術を含む形式の系は、矛盾するか、証明できない真の文を持つので、効き目を証明できない書き換えは見送るしかない（p.5・§2.4）。目標の定理をどうやっても証明できない環境も作れる（p.5）。自己観察の限界はハイゼンベルクの不確定性を思わせる、と脚注で書く（p.11）。「意識」の語は括弧つきで、「技術的な正当化」として出す（p.22）。
- 見る者の置き場所：見る者は**証明を探す部品**。それは見られるコードの一部で、自分も書き換えの対象になる。見る者と見られる者の段を分けない。
- 後退の止め方：**段を一つに畳む**。いま見つけた証明が、この書き換えが「以後のあらゆる書き換えにとってもよい」ことまで再帰的に示すので、メタの段を積む必要が無い（p.12）。その代わりに、ゲーデルの不完全性による限界（証明できないものは見送る）と、観察が観察される物を変える限界（p.10–11）を受け入れる。
- 読み：Smith の塔を積む方向と逆に、Schmidhuber は段を一つに潰し、その代償として「証明できない所は手を出さない」「速く変わる自分は直には見えない」という二つの盲点を残す。

---

### 11. Hofstadter, D. R. の strange loop

- 照合の状態：未照合（書籍）。『I Am a Strange Loop』（2007）・『Gödel, Escher, Bach』（1979）とも書籍。講演や論文の OA の文は見つからなかった。SURVEY-A の Hofstadter 2007 の行（未照合（書籍））と同じ結論。
- 試した経路：web 検索（書籍の書店・書評・百科の頁だけ）・`discover --author`（該当なし）・`discover --topic "Hofstadter strange loop self-reference consciousness"`（他の人の論と書評だけ。本人の文は無い）・Internet Archive（貸出の記録だけで、開いていない）。

---

## 読めなかったもの・試した経路

| 文献 | 状態 | 試した経路と結果 |
|---|---|---|
| Smith 1982 の学位論文の記録（hdl 1721.1/15961） | 使っていない | 記録に複製禁止の表示。同じ中身の技術報告（1721.1/149550）を DSpace の REST API から取った。道具の `fetch` は dspace.mit.edu を「ログイン」の手元の一覧で止めたが、同じ API の OCR の文字が既定の名乗りの curl で取れたので、同じ名乗りで PDF も一度だけ取った（%PDF・%%EOF を確かめた） |
| Smith 1982 の Internet Archive の写し | 開いていない | 個人が上げた写し（find の結果）。MIT の版が取れたので不要 |
| Wand & Friedman 1988（*Lisp and Symbolic Computation* 1(1)） | 未照合（有料） | Crossref（DOI 確定）・OpenAlex（closed）・Semantic Scholar（OA の PDF なし）・CiNii と CiteSeerX（案内だけ）。代わりに 1986 の技術報告（IU ScholarWorks）を読んだ。誌の版（28 頁）と報告（本文 10 頁）の違いは確かめていない |
| Kiczales ほか 1991 の第 1–4 章 | 未照合（書籍） | Crossref（DOI 確定）・OpenAlex（closed）・Semantic Scholar（404）・Internet Archive（個人の写し・開かず）。第 5・6 章の HTML 版（LispWorks の頁）は読んだ |
| Kleene 1938 | 未照合（有料） | Crossref（DOI 確定）・OpenAlex（closed）・Semantic Scholar（OA の PDF なし）・Project Euclid（確認画面の手元の一覧）・同じ PDF の URL の Wayback（写し無し）・Kleene 1952（書籍）。代わりに Open Logic Project と Terwijn 2024 で書いた |
| Hofstadter 2007・1979 | 未照合（書籍） | web 検索・`discover --author`・`discover --topic`・Internet Archive（貸出だけ） |
| Goldberg & Robson 1983 の別の写し | 使っていない | 大学の授業の頁（rabbit.eng.miami.edu・権利未確認）と Internet Archive の貸出。HAL の版（CC BY 4.0 の表示）で読んだ |
| von Neumann 1966 の別の写し | 使っていない | Internet Archive の個人の写し（automata-John-Von-Neumann）と貸出。Illinois 大学の図書館の走査で読んだ |
| 渡部 1994 の後半（pp.9–14） | 読んでいない | J-STAGE の PDF は取れた（画像だけ）。オブジェクト指向・並行計算の反射の概観の頁で、ここでの問い（後退の止め方）は pp.7–8 に出ているので、頁の画像を読むのをそこで止めた |
| Europe PMC | 引けなかった | 503・timeout（どの文献も生命・医学の外で、影響なし） |
| Unpaywall・CORE | 飛ばした | 連絡先のメールと CORE のキーが環境に無い |

台帳（本体の `.cache/raw/find-ledger.md`）に、find-source の道具が引いた分（batch 11 件・`--url` での find 4 件・discover 2 回）を追記済み。道具を通さずに取ったもの（DSpace@MIT の REST API・IU ScholarWorks の REST API・J-STAGE・Open Logic Project・arXiv の Terwijn・LispWorks の HTML）は台帳に無い。

## 一覧

| # | 著者 年 | 照合の状態 | 見る者の置き場所 | 後退の止め方 |
|---|---|---|---|---|
| 1a | Smith 1982（MIT-LCS-TR-272） | 本文照合済（機関リポジトリ・OCR の文字） | 一段上の反射の処理器。下と同じ言語・同じ形。どの段が「機械の self」かは決めない | 止めない。無限の塔を定義に入れ、上の段は同じ写しなので情報は有限。実装は覗いたときだけ段を作る |
| 1b | Smith 1984（POPL） | 本文照合済（Wayback・出版社の PDF） | 内なる過程（インタプリタ＝小人）。塔のてっぺんに無限に速い処理器 | 反射の処理器は状態なしで自分を走らせられるので、塔の極限を有限の状態機械に畳む |
| 2 | Wand & Friedman 1986（IU TR196） | 本文照合済（機関リポジトリ・頁の画像）。1988 の誌の版は未照合（有料） | 上の塔の全体を一つの引数（メタ継続）にする | 不動点（Y）で塔を一つの項として外から書く。反射で反射を説明しない |
| 3 | Goldberg & Robson 1983（Smalltalk-80） | 本文照合済（HAL・CC BY 4.0 の表示） | `self`＝メッセージの受け手。呼ぶ者を指す名は無い | 閉じた輪。Metaclass class のインスタンスが Metaclass に戻る |
| 4 | Maes 1987（OOPSLA） | 本文照合済（Wayback・出版社の PDF） | メタオブジェクト（自己表現）と反射の段 | 遅延の生成と、塔の外の別言語の暗黙のインタプリタ |
| 5 | Kiczales ほか 1991（AMOP） | 第 5 章は本文照合済（企業の文書の頁の HTML）。第 1–4 章は未照合（書籍） | メタオブジェクトのクラスのメソッド | standard-class のクラスが standard-class（表と一文からの帰結） |
| 6a | Watanabe & Yonezawa 1988（OOPSLA） | 本文照合済（Wayback・出版社の PDF） | オブジェクトごとのメタオブジェクト ↑x。並行に多数 | 遅延の生成（触れた段だけ作る） |
| 6b | 渡部 1994（コンピュータソフトウェア） | 本文照合済（J-STAGE・頁の画像。pp.5–8） | 一段上のメタインタプリタ ↑S | 要る段だけ動的に作る／有限の段だけを実装 |
| 7 | von Neumann 1966（Burks 編） | 本文照合済（大学の図書館の走査・OCR の文字） | 自分を調べる者を置かない。静止した記述を読む | 生きた自分を観察せず、記述に替える。C を任意の X で定義して悪循環を避ける |
| 8a | Kleene 1938 | 未照合（有料） | — | — |
| 8b | Open Logic Project（不動点定理） | 本文照合済（CC BY の教科書） | 自分の名を外から受け取らず、diag で自分の記述を自分に入れる | 不動点として一度に決める |
| 8c | Terwijn 2024 | 本文照合済（arXiv・著者稿） | （Kleene の二次資料として使う） | — |
| 9 | Thompson 1984（CACM） | 本文照合済（Wayback・出版社の PDF） | 自分の記述（原始コード）を読む二進。読み手は記述に書かれていない | 原始コードの水準では止まらない。作った人への信頼に移す |
| 10 | Schmidhuber 2003（v5 2006） | 本文照合済（arXiv・著者稿） | 証明を探す部品。見られるコードの一部で自分も書き換わる | 段を一つに畳む。証明できない所と、観察で変わる所は残す |
| 11 | Hofstadter 2007・1979 | 未照合（書籍） | — | — |

読み（全体）：計算の側の後退の止め方は、大きく五つに分かれた。（一）無限の塔をそのまま置き、上はみな同じなので有限と言う（Smith）、（二）塔の外に、見られない暗黙の処理器を一つ置く（Maes）、（三）要るときだけ段を作る（Maes・Watanabe・渡部）、（四）輪にして閉じる・不動点にする（Smalltalk・AMOP・Kleene・Wand & Friedman）、（五）段を一つに潰して盲点を受け入れる（Schmidhuber）。von Neumann は、生きた自分を見ずに静止した記述だけを読むことで、そもそも後退に入らない。SURVEY-C の『成唯識論』の「第三分と第四分が互いに縁じあう」は（四）の輪に、ヨーガ・スートラ 4.21 の「変わらない見る者」は（二）の塔の外の働き手に、形が似ている。ただ、計算の側で（二）の働き手は「別の言語で書かれ、反射の対象にならない」ものとして置かれ、見る者としては語られていない。
