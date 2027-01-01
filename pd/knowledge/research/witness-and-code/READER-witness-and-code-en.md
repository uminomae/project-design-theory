---
title: "Connecting the Self to the Language of Computer Science"
status: English edition of READER-witness-and-code.md, translated by Claude (2026-12-29, brought up to date on 2027-01-01) from the Japanese version last updated on 2026-12-29. The version it was translated from is recorded in docs/en-editions/translated-from.tsv. The UML marks and the figure drawn from them stay on the Japanese page only. Links to pages without an English edition go to the Japanese page with "(in Japanese)". When the Japanese page changes, change this page in the same piece of work.
date: 2026-12-29
---

# Connecting the Self to the Language of Computer Science

<div class="reader-lead glow-card" id="wc-gist"><span class="reader-lead__label">In short</span>
<p>On this page Claude draws on the original sources to answer a question from pjdhiro, and connects the witness (the self that sees and is not seen) with accounts in computer science of programs that handle their own processing and of models of the self.</p>
<p>Question: if the self that sees, and is not itself seen, is written in the language of computer science, what happens?</p>
<p>Answer for now: once the act of seeing is written as a part of a system, a regress appears: is another part needed to see that part? How the regress is stopped differs from one account to another.</p>
<p>Outline: the page starts from where to place the self of the machine, reads the accounts in the order of the reflective tower, loops and fixed points, blind spots, models of meditation, and models that are built and run, and goes on to what comparing them shows.</p>
</div>

<p class="reader-summary__title">Overview</p>

<p class="reader-lead"><span class="reader-lead__label">Question</span>If the self that sees, and is not itself seen, is written in the language of computer science, what happens?</p>

<div class="reader-lead"><span class="reader-lead__label">Current answer</span>
<p>Read with this question, the accounts in computer science place the act of seeing in a processor one level up (a program that runs the program below it), in a separate object that represents the original object, in the upper layer of a model, in a value set from outside, and so on. The place differs from one account to another.</p>
<p>Whichever account is taken, once the act of seeing is written as a part, the question of a regress can be asked: is another part needed to see that part? There is more than one way of dealing with it: leaving the infinite levels as they are, placing one processor that cannot be seen outside the levels, closing with a loop or a fixed point, leaving a place that cannot be seen, and others.</p>
</div>

## Can the self that is seeing be written as a program?

<!--OPEN-->

<a id="wc-define"></a>In 1982 Brian Cantwell Smith made a language for programs that can reason about their own processing. Smith wrote that the aim of modelling reflection in a way that follows people's intuition rests on the following wish.

> "based on a vague desire to locate the self of the machine at some level or other" (Smith 1982, p.93)

This page asks again about this "where to place the self", starting from the definition in "[What Is the Witness?](witness.html)" (in Japanese). The witness is the activity of seeing, which is said to see thoughts, feelings, the body and the world without itself becoming something that is seen. From here on, this page calls this witness the "self".

Whether the witness is taken to be the same as the self differs by tradition. Sāṃkhya and Śaṅkara made the witness a name for the self. In Abhidharma and in Hume, even where there is seeing, it is not taken to be an unchanging self. This difference is left to the page on what the witness is.

When the self is written in computer science, the second half of the definition becomes the problem: "is not itself seen". A program is something written, so whatever is written becomes something that can be seen. As soon as the act of seeing has been written, the question arises whether something that sees it is needed. This page calls this question the regress.

<details><summary>Note — The range this page covers</summary>

This page compares only accounts from computer science. It does not use the accounts of computer science to decide what the self is. Many of the accounts gathered here were not trying to write about meditation or the sense of self. They met a question of the same shape while making mechanisms by which a program handles its own processing.

</details>

## The list — the accounts from computing, compared by two questions

<!--OPEN-->

<a id="wc-table"></a>The same two questions are put to every account. The first is where it places the act of seeing. The second is where it stops the regress, that is, the question of what sees the seeing.

<div class="tablefit cols-3">

| Account | Where the act of seeing is placed | Where the regress is stopped |
|---|---|---|
| Smith (3-Lisp) | In a processor one level up. It is a program of the same form, written in the same language as the one below | Does not stop it. Smith puts infinite levels into the definition, and says that the information is finite because the upper levels are all the same |
| Maes | In a separate object that represents the original object (a meta-object) | Levels are made only when needed, and an implicit processor written in another language is placed outside the levels |
| Watanabe and Yonezawa (ABCL/R) | In a meta-object, one for each object | Of the infinite levels, only the levels that are touched are made |
| Smalltalk-80 | self refers to the very receiver that has received a message and is acting | Following the class of each class leads to a loop between Metaclass and its own metaclass |
| Wand and Friedman | All the upper levels are gathered into one argument | The levels as a whole are written from outside, in one expression, as a fixed point |
| The fixed-point theorem | The program does not receive its own name from outside; it puts its own description into itself | It is settled all at once, as the solution of a condition that refers to itself |
| Von Neumann | No separate part examines the automaton. It reads a description of itself that it holds beforehand | It does not look at itself as it lives and moves; a description at rest takes the place of that |
| Thompson | The machine that reads its own source code is not written in that source code | The regress does not stop, however much the source code is checked. The question moves on to whether to trust the person who made the compiler |
| Schmidhuber (the Gödel machine) | In the part that searches for proofs. That part, too, is part of the code that can be rewritten | The levels are folded into one. What cannot be proved, and what changes when it is looked at, remain |
| Sandved-Smith et al. | In the states of the top layer of a three-layer model | A fourth layer is not placed |
| Idei et al. | In a value set from outside the model (the meta-prior W) | The value is moved by the experimenter; the model itself does not look at it |
| Kavi et al. | In a part that monitors, separate from the content | (This account does not raise the regress as a question) |
| Limanowski and Blankenburg | In the "final cause" at the very top of the hierarchy, which is not represented | At the highest level, no further representational node is placed |
| Bongard et al. (a robot with a self-model) | In a set of candidate models and the procedure that measures how far they disagree | No upper layer that checks the models is placed; the disagreement among the models serves as the guide |
| Sun et al. (CLARION) | In a metacognitive subsystem | It stops at one level; that level may be trained beforehand |
| Tani | No homunculus (little person) looking down from above is placed. The one who sees is contained in the inner loop of the interaction | Since no one who sees is stacked on top, the regress does not begin |
| Lindsey (introspection in language models) | Not in one location. The explanation taken as the most prosaic spreads it over many narrow circuits | (This account does not raise the regress as a question) |

</div>

This page put the table together from two questions. It is not the way any of the accounts divides things. The wording in the cells shortens the sentences of each original source to fit the questions.

## Handling oneself from one level up — the reflective tower

<!--OPEN-->

<a id="wc-tower"></a>These accounts write the act of seeing as a processor one level up. The regress appears in the form of a tower in which levels pile up without end.

### Smith

<a id="wc-smith"></a>The language Smith made in a doctoral dissertation of 1982 is 3-Lisp. Smith starts from the hypothesis that a computational process can reason about itself if it includes an inner process (an interpreter) that handles representations of its own operations and structures. Since reflection can be repeated over any number of levels, 3-Lisp is defined as an "infinite tower" in which each process engenders the process immediately below it.

> "The implied infinite regress is after all not problematic, since only a finite amount of information is encoded in it" (Smith 1982, p.76)

The reason is that the upper levels are all copies of the same processor, so only a finite number of levels at the bottom hold information that differs. The implementation makes the levels and puts them in view each time the user's program steps back to view them (p.93). As the sentence at the beginning shows, Smith does not decide which level is the self of the machine.

### Maes

<a id="wc-maes"></a>In 1987 Maes defined a reflective system as one "which is about itself in a causally connected way" (p.147). The sum of the structures that represent the system itself is called its self-representation. In Maes's design, each object comes with a meta-object that represents it. A meta-object is also an object, so it can have a further meta-object.

> "The technique that is used in order to avoid an infinite loop is that there is a second, implicit interpreter" (Maes 1987, p.152)

This second interpreter is written in another language and takes care of the default behavior (p.149, p.152). Meta-objects are made only when they are needed (p.152).

### Watanabe and Yonezawa

<a id="wc-abclr"></a>ABCL/R (1988), by Takuo Watanabe and Akinori Yonezawa, put the same mechanism into a language of objects that run concurrently. Each object x has a meta-object ↑x. Since ↑x is also an object, there is also ↑↑x, and the tower becomes infinite.

In the implementation, only the meta-objects that are touched are made (p.308). Smith's tower is built on top of one processor, whereas in ABCL/R there are as many towers as there are objects.

In a tutorial of 1994, Watanabe writes in one sentence where the regress comes from (written in Japanese; the translation is Claude's).

> If R_S represents S with some degree of precision, then R_S will necessarily contain a part that represents R_S itself (Watanabe 1994, p.7)

The more precisely a system's representation of itself represents the system, the more that representation comes to contain a part that represents the representation itself. The regress is not a problem added afterward; it comes out of the attempt at a precise self-representation.

<details><summary>Note — What the accounts in this chapter do not say</summary>

The accounts in this chapter write about mechanisms by which a program reads and writes its own processing. They do not write about awareness or the sense of self. Smith gives notice that the connection with human reflection is, on the whole, treated lightly, and goes only so far as to allow that the reflection being modelled is close to "detachment or awareness" (Smith 1982, p.45).

</details>

<details><summary>Sources</summary>

- Smith, B. C. (1982). *Procedural Reflection in Programming Languages*. MIT-LCS-TR-272 ([technical report at DSpace@MIT](https://hdl.handle.net/1721.1/149550); pp.4, 17, 45, 76, 93. The quotation in the first chapter is from the same work).
- Maes, P. ([1987](https://doi.org/10.1145/38765.38821)). Concepts and experiments in computational reflection. *OOPSLA '87 Conference Proceedings*, 147–155 ([publisher's PDF in the Wayback record](https://web.archive.org/web/20240415175018/https://dl.acm.org/doi/pdf/10.1145/38765.38821); pp.147–152).
- Watanabe, T., & Yonezawa, A. ([1988](https://doi.org/10.1145/62083.62111)). Reflection in an object-oriented concurrent language. *OOPSLA '88 Conference Proceedings*, 306–315 ([publisher's PDF in the Wayback record](https://web.archive.org/web/20221205012618/https://dl.acm.org/doi/pdf/10.1145/62083.62111); p.308).
- Watanabe, T. (渡部卓雄) (1994). チュートリアル　リフレクション [Tutorial: Reflection]. 『コンピュータソフトウェア』 [Computer Software], 11(3), 5–14 ([J-STAGE](https://www.jstage.jst.go.jp/article/jssst/11/3/11_3_165/_article/-char/ja); pp.5–8; in Japanese).

</details>

## Putting the self in without piling up levels — loops and fixed points

<!--OPEN-->

<a id="wc-loop"></a>These accounts put the self inside itself, without piling up levels that see. The regress is closed all at once with a loop or a fixed point.

### Smalltalk-80

<a id="wc-smalltalk"></a>In Smalltalk-80 everything is an object, and objects receive messages and respond. Inside a method, the word self refers to the very receiver of that message (Goldberg & Robson 1983, p.50).

A class is also an object, so there is a class of a class (a metaclass). A metaclass is also an object, so every metaclass is an instance of a class called Metaclass.

> "This is a point of circularity in the system—the metaclass of Metaclass must be an instance of Metaclass." (Goldberg & Robson 1983, p.270)

Following the levels leads to a loop: Metaclass is an instance of its own metaclass, and that metaclass is an instance of Metaclass. No new level is added on top. The book that defines the language only names this circularity, and gives no further reason for it.

### Wand and Friedman

<a id="wc-wand"></a>In 1986 Wand and Friedman rewrote Smith's tower without using reflection. Smith's explanation depended on reflective towers being understood already in the language that does the defining. The two write that this was precisely the feature they hoped to explain (p.2).

They gather all the upper levels into one argument (a meta-continuation), and write the infinite tower as a single term by means of an expression that makes a fixed point (Y) (pp.2–3). In the conclusion they say that this account "does not employ reflection to explain reflection" (p.10).

### The fixed-point theorem

<a id="wc-fixpoint"></a>The fixed-point theorem of computability theory (Kleene's recursion theorem) shows that a program that computes a function referring to the program itself can always be found.

The textbook of the Open Logic Project explains its consequence with a program that prints itself. Suppose the language has a function diag, which replaces x in a string with a quotation of the original string. Then the following one line is a program that prints itself (p.3).

```
print(diag('print(diag(x))'))
```

This program does not receive its own name from outside. It quotes its own description and puts it into itself. No other program that looks at it is needed.

### Von Neumann

<a id="wc-vonneumann"></a>Von Neumann's self-reproducing automaton has the same shape. Von Neumann prepares a constructing machine A, which makes any thing from its description, a copying machine B, which copies descriptions, and a control C, which runs the two. When the description of A+B+C itself is attached to A+B+C, it makes one more of the same thing (p.85).

> "the reason to operate with "descriptions" L_G instead of the "originals" G is that the former are quasi-quiescent … while the latter are live and reactive." (von Neumann 1966, p.122)

Von Neumann writes that any procedure for copying an automaton directly, without a description of it, very likely fails; otherwise one would probably get involved in logical antinomies (p.122). Because the automaton reads a description at rest, with no separate part that examines it, it does not enter the regress.

<details><summary>Note — What the accounts in this chapter do not say</summary>

Programs of fixed points and self-reproduction refer to themselves and copy themselves. They are not accounts of seeing oneself and becoming aware. Part I of von Neumann's book is text that the editor wrote up from recordings of lectures. The claim on p.122 goes only as far as "it appears very likely".

</details>

<details><summary>Sources</summary>

- Goldberg, A., & Robson, D. (1983). *Smalltalk-80: The Language and its Implementation*. Addison-Wesley ([copy at HAL](https://inria.hal.science/hal-05183338v1); pp.50, 77, 270).
- Wand, M., & Friedman, D. P. (1986). The mystery of the tower revealed: A non-reflective description of the reflective tower. Indiana University Computer Science Technical Report No. 196 ([IU ScholarWorks](https://hdl.handle.net/2022/33995); pp.2–3, 10).
- The Open Logic Project. The Fixed-Point Theorem ([PDF of the open textbook](https://builds.openlogicproject.org/content/computability/computability-theory/fixed-point-thm.pdf), CC BY; pp.2–4).
- von Neumann, J. (1966). *Theory of Self-Reproducing Automata* (A. W. Burks, Ed.). University of Illinois Press ([scan from the University of Illinois library at the Internet Archive](https://archive.org/details/theoryofselfrepr00vonn_0); pp.85, 122).

</details>

## Not all of the self can be seen — leaving a blind spot

<!--OPEN-->

<a id="wc-blind"></a>In these accounts, even if a mechanism for seeing oneself is made, a place that cannot be seen remains. The regress stops by accepting the place that cannot be seen.

### Thompson

<a id="wc-thompson"></a>In the Turing Award lecture of 1984, Thompson gave the example of a compiler that rebuilds itself. The compiler reads its own source code and makes itself. Thompson showed that a binary compiler that has been tampered with can put the tampering back in each time it rebuilds itself, even after the tampering has been removed from the source code.

> "No amount of source-level verification or scrutiny will protect you from using untrusted code." (Thompson 1984, p.763)

The machine on the reading side is not written in the source code that is read. However much one reads one's own description, one cannot check the whole of the self that is reading.

### Schmidhuber

<a id="wc-goedel"></a>Schmidhuber's Gödel machine (2003) rewrites any part of its own code as soon as it finds a proof that the rewrite is useful. The part that searches for proofs is also part of the code that can be rewritten.

> "In that sense all possible "meta-levels" of the self-referential system are collapsed into one." (Schmidhuber 2003, p.12)

In exchange for folding the levels into one, Schmidhuber writes of two limits. One is that a rewrite whose benefit cannot be proved has to be passed over (p.5). The other is that certain parts of the current state may not be directly observable, because observing them changes the very thing observed (footnote on p.10).

<details><summary>Note — What the accounts in this chapter do not say</summary>

The lesson of Thompson's lecture is about trust and security. It is not about the self. Schmidhuber writes that the machine is "conscious" in the sense that its entire behavior is open to self-introspection, but as a word in quotation marks, limited to a technical way of speaking (p.22).

</details>

<details><summary>Sources</summary>

- Thompson, K. ([1984](https://doi.org/10.1145/358198.358210)). Reflections on trusting trust. *Communications of the ACM*, 27(8), 761–763 ([publisher's PDF in the Wayback record](https://web.archive.org/web/20250413223806/https://dl.acm.org/doi/pdf/10.1145/358198.358210); pp.761–763).
- Schmidhuber, J. (2003). Gödel machines: Self-referential universal problem solvers making provably optimal self-improvements. [arXiv:cs/0309048](https://arxiv.org/abs/cs/0309048) (v5; pp.1, 5, 10–12, 22).

</details>

## Writing meditation and the self as models

<!--OPEN-->

<a id="wc-models"></a>These accounts write awareness in meditation, or the sense of self, with a model of the brain as something that predicts (active inference). Where in the model the act of seeing is placed differs from one account to another.

### Sandved-Smith et al.

<a id="wc-sandved"></a>Sandved-Smith et al. (2021) built and ran a three-layer computational model of focused-attention meditation, in which the mind wanders, one notices it, and it wanders again. The first layer is perception, the second layer is the state of attention (focused or wandering), and the third layer is the state of meta-awareness. The state of an upper layer sets the certainty (precision) of the layer below.

> "There is nothing special about these states, other than they generate outcomes at lower levels that speak … to the precision of beliefs" (Sandved-Smith et al. 2021, p.7)

The act of seeing is placed in the states of the third layer. There is no fourth layer, so nothing in the model sees the third layer.

### Idei et al.

<a id="wc-idei"></a>Idei et al. (2024) reproduced states of mindfulness with a model in the same line. What corresponds to the act of seeing (meta-attention) is not a state inside the model but a value that the experimenter moves from outside (the meta-prior W) (p.7, p.15). In the discussion, the authors look ahead to the possibility that attention to this value could become a reference to the system itself (pp.39–40).

### Kavi et al.

<a id="wc-kavi"></a>Kavi et al. (2026) write the cycle of focusing on the breath as a three-layer model. In the third layer they place a part that monitors (a monitor), separate from the content, and it signals the recognition that the mind has wandered as a single event (p.1).

### Limanowski and Blankenburg

<a id="wc-limanowski"></a>Limanowski and Blankenburg (2013) placed the self at the very top of the hierarchy. There, however, nothing is represented.

> "the final cause (the self) is completely transparent. Note that at this (highest) level, there is no further representational node" (Limanowski & Blankenburg 2013, p.8)

The two cite Metzinger's argument that not seeing the model as a model (transparency) is what avoids the infinite regress that ought to arise from a self-model (p.7).

<details><summary>Note — What the accounts in this chapter do not say</summary>

The movement of the third layer in Sandved-Smith et al. was set by hand, high in the first half and low in the second, for ease of reading (p.11). About pure awareness, Idei et al. write that "further studies are warranted" (p.40). Kavi et al. keep the correspondence with Buddhist terms to an analogy, and give notice that they do not claim that the original texts lay down this cycle of focusing on the breath (p.43). The versions of Kavi et al. and Idei et al. read here are preprints, from before peer review; Idei et al. has since appeared in a journal (2026).

</details>

<details><summary>Sources</summary>

- Sandved-Smith, L., Hesp, C., Mattout, J., Friston, K., Lutz, A., & Ramstead, M. J. D. ([2021](https://doi.org/10.1093/nc/niab018)). Towards a computational phenomenology of mental action: Modelling meta-awareness and attentional control with deep parametric active inference. *Neuroscience of Consciousness*, 2021(1), niab018 ([open version at the University of Amsterdam](https://pure.uva.nl/ws/files/117719144/niab018.pdf); pp.7–8, 11).
- Idei, H., Suzuki, K., & Yamashita, Y. ([2024](https://doi.org/10.31234/osf.io/stxu6)). Awareness of being: A computational neurophenomenological model of mindfulness, mind-wandering, and meta-attentional control. PsyArXiv (preprint; [authors' manuscript at OSF](https://osf.io/stxu6/download); pp.7, 15, 39–40). Later published in *Neuroscience of Consciousness*, [2026](https://doi.org/10.1093/nc/niag046), niag046.
- Kavi, Friedman, & Patow (2026). Recognizing mind wandering: A computational phenomenology of focused-attention meditation. [arXiv:2607.14833](https://arxiv.org/abs/2607.14833v2) (preprint v2; pp.1, 43).
- Limanowski, J., & Blankenburg, F. ([2013](https://doi.org/10.3389/fnhum.2013.00547)). Minimal self-models and the free energy principle. *Frontiers in Human Neuroscience*, 7, 547 (publisher's version, CC BY; pp.7–8).

</details>

## Building and running models of the self

<!--OPEN-->

<a id="wc-robots"></a>These are attempts that actually built, on robots or computers, models of oneself or mechanisms that monitor oneself.

### Bongard et al.

<a id="wc-bongard"></a>The four-legged robot of Bongard et al. (2006) inferred the shape of its own body from the relation between moving its legs and what it sensed. It holds a number of candidate models, tries the movement on which the predictions of the models disagree most, and narrows the models down.

> "there is no way for it to determine whether its current models have captured its body structure correctly" (Bongard et al. 2006, p.1120)

Instead, the disagreement within the set of models is taken as a good guide to the error of the models (p.1120). It goes forward without placing an outside eye that checks for correctness, by not settling on a single model of itself.

### Sun et al.

<a id="wc-clarion"></a>Sun et al. (2006) built into the cognitive architecture CLARION a metacognitive subsystem that monitors, directs and changes the processes of the other subsystems (p.329). There is no upper layer that monitors this subsystem. The subsystem, they say, may be trained before the task (p.333).

### Tani

<a id="wc-tani"></a>Jun Tani put a neural network in which prediction and perception are intertwined onto a mobile robot, and showed that the learning goes back and forth between a stable phase and an unstable phase (1998). Tani writes that the homunculus that looks down at the representation from the top can be removed from the system (page 6 of the PDF). On that basis, Tani interprets self-consciousness as follows (written in Japanese; the translations are Claude's).

> In the stable phase, all the processes go forward automatically and smoothly, and there the chance for the self to be made explicit is lost (Tani 1999, p.27)

> Failures of prediction, and contradictions, can be interpreted as bringing into presence the question "What am I?", that is, self-consciousness (Tani 1999, pp.27–28)

Tani sets a limit of their own: the "self" and "consciousness" of what was built cannot go beyond the range of metaphor (1999, p.28). The report of 1998 sets this interpretation side by side with descriptions of meditation.

### Lindsey

<a id="wc-lindsey"></a>Lindsey (2025) inserted the representation of a concept into the inside of a large language model, and tested whether the model could notice it and say so. Lindsey writes that success was limited, and that failures of introspection remain the norm. As for the mechanism, Lindsey writes that there is no evidence of one large mechanism that does the seeing, and takes as the "most prosaic explanation" one in which many separate circuits each support a narrow introspection (section "Possible Mechanisms").

<details><summary>Note — What the accounts in this chapter do not say</summary>

Bongard et al. do not say that living things hold the same explicit models (p.1121). What Sun et al. made is a simulation of the numbers from experiments with people, and it does not touch on consciousness or the sense of self. Lindsey sets the limit that the results do not speak directly to the question of consciousness as phenomenal experience (section "Implications").

</details>

<details><summary>Sources</summary>

- Bongard, J., Zykov, V., & Lipson, H. ([2006](https://doi.org/10.1126/science.1133687)). Resilient machines through continuous self-modeling. *Science*, 314(5802), 1118–1121 ([publisher's version in the Wayback record](https://web.archive.org/web/20100623103110/http://www.cs.uvm.edu/~jbongard/2009_HCOL_195E/12_2a_Bongard_Resilient.pdf); pp.1118–1121).
- Sun, R., Zhang, X., & Mathews, R. ([2006](https://doi.org/10.1016/j.cogsys.2005.09.001)). Modeling meta-cognition in a cognitive architecture. *Cognitive Systems Research*, 7(4), 327–338 ([publisher's version in the Wayback record](https://web.archive.org/web/20160306223536/http://www.cogsci.rpi.edu/~rsun/sun-csr2006-f.pdf); pp.329, 333).
- Tani, J. (1998). An interpretation of the "self" from the dynamical systems perspective: A constructivist approach. Sony Computer Science Laboratory Technical Report SCSL-TR-98-18 ([the author's technical report in the Wayback record](https://web.archive.org/web/20060211172232/http://www.bdc.brain.riken.go.jp:80/~tani/papers/SCSL-TR-98-018.pdf); pages 6 and 25–28 of the PDF).
- Tani, J. (谷淳) (1999). 自己および自己意識の問題への構成論的アプローチ [A constructivist approach to the problems of the self and self-consciousness]. 『日本ロボット学会誌』 [Journal of the Robotics Society of Japan], 17(1), 25–28 ([J-STAGE](https://www.jstage.jst.go.jp/article/jrsj1983/17/1/17_1_25/_pdf/-char/ja); pp.25–28; in Japanese).
- Lindsey, J. (2025). [Emergent introspective awareness in large language models](https://transformer-circuits.pub/2025/introspection/index.html). *Transformer Circuits Thread* (sections "Defining Introspection", "Possible Mechanisms" and "Implications").

</details>

## What comparing them shows

<!--OPEN-->

<a id="wc-findings"></a>When the table in the list is read against the phrase "is not itself seen" in the definition of the witness, the accounts from computing handle this phrase in three ways.

The first approach leaves no place that is not seen. In Smith's tower, every level can be seen from one level up. In exchange, the levels become infinite.

The second approach leaves exactly one place that is not seen. Maes's implicit interpreter is outside the reflective tower, and is not handled from within the tower. At the highest level of Limanowski and Blankenburg, nothing is represented. The W of Idei et al. is moved from outside the model. All of them stop the regress by placing a single thing that is not seen at the very back of the chain of mechanisms that see.

The third approach accepts, as a limit, that a place that cannot be seen remains. Thompson's machine on the reading side, and the parts in Schmidhuber that change when they are looked at, correspond to this.

The approaches that close with a loop or a fixed point (Smalltalk, Wand and Friedman, the fixed-point theorem) differ from all three of these. They do not pile levels that see on top but put their own description into themselves, and so get by without dividing the one who sees from what is seen. Tani does not let the regress arise, by not placing anyone who looks down in the first place.

<details><summary>Note — The limits of this reading</summary>

The division into three ways is this page's reading. None of the original sources sets these three side by side. The page does not close at three; if there are other approaches, they will be added. Nor does it say that the accounts from computing are saying the same thing as the witness. What is similar is the shape of stopping the regress.

</details>

## Held questions

<!--OPEN-->

- One approach leaves a single place that is not seen; another places no one who looks down in the first place. The witness, too, is spoken of in two ways: as kept separate from what is seen, and as no longer two once the separation has been made. How do the two approaches overlap with these two ways of speaking, and where do they not?
- How far is Tani's stable phase, in which "the chance for the self to be made explicit is lost", similar to resting in the witness, and at what point does it begin to differ?
- In models of computation, is placing the act of seeing in an outside value the same thing as the person who uses the model being outside the model?

## About this page

<!--OPEN-->

This page connects accounts from computer science through one question: where to place the witness (the self, on this page). Only accounts whose original text was read and checked are given here. Accounts that could not be read (books, and things that have to be paid for) are not included. The quotations from English sources are in their original wording. The translations of the quotations from Japanese are Claude's, and have not been reviewed by a person. Claude is responsible for the text.
