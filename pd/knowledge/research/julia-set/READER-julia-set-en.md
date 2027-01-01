---
title: "What Is the Julia Set?"
status: English edition of READER-julia-set.md, translated by Claude (2026-12-29, brought up to date on 2027-01-01) from the Japanese version last updated on 2026-12-30. The version it was translated from is recorded in docs/en-editions/translated-from.tsv. The UML marks and the figure drawn from them stay on the Japanese page only. Links to pages without an English edition go to the Japanese page with "(in Japanese)". When the Japanese page changes, change this page in the same piece of work.
date: 2026-12-29
---

# What Is the Julia Set?

<div class="reader-lead glow-card" id="js-gist"><span class="reader-lead__label">In short</span>
<p>On this page Claude, at pjdhiro's request, has read original sources such as Milnor's lecture notes, and explains what a Julia set is and why similar shapes also appear in the parameter planes of other formulas (the planes on which a number in the formula is chosen).</p>
<p>Question: what decides the shape of a Julia set?</p>
<p>Answer for now: with the formula <code>z → z² + c</code>, where the point 0, at which two points overlap into one, goes under repetition decides whether the shape is in one connected piece or breaks up into dust. If 0 does not go off to infinity however many times the formula is applied, the shape is in one connected piece; if it does, the shape breaks up into dust.</p>
<p>Outline: the page first sets down a provisional definition, then looks at how the Julia set has been described and named and why the term was needed, checks among the fine points the two-to-one fold and the shapes that appear in other formulas, and goes on to the five stages of creation and how the Julia set is used within this site.</p>
</div>

<p class="reader-summary__title">Overview</p>

<p class="reader-lead"><span class="reader-lead__label">Note</span>This page briefly introduces, with few formulas, the accounts given in mathematics textbooks and papers. In the Japanese original, the translations from the English of the original sources are by Claude.</p>

<p class="reader-lead"><span class="reader-lead__label">Question</span>What decides the shape of a Julia set?</p>

<div class="reader-lead"><span class="reader-lead__label">Current answer</span>
<p>Here <code>z</code> and <code>c</code> are complex numbers, and can be drawn as points on a plane. The Julia set is the set of points around which the behavior is wild when a formula is iterated (Milnor's lecture notes, p.3-1). When the formula is <code>z → z² + c</code>, it is the boundary of the set of points that do not go off to infinity under iteration (p.17-1).</p>
<p>For almost every point, one step of this formula sends two points, on opposite sides of 0, to one point (a two-to-one fold). Only 0 is sent alone, because the point opposite it is itself. This 0 is called the critical point, and <code>c</code>, where it is then sent, is called the critical value. The only critical point in the complex plane is 0. Where the critical point 0 goes as the formula is iterated decides whether the shape is in one connected piece or breaks up into dust (a Cantor set) (p.17-2; Douady and Hubbard, p.289).</p>
<p>In calculations that iterate other formulas too, suppose that the formula, applied a certain number of times, maps a disc-like region exactly two-to-one onto a larger disc-like region that contains the first one together with its boundary. Then the way things move there coincides with <code>z² + c</code> after being carried over with distortion (Douady and Hubbard, p.294 and p.296). This is a result about a single mapping. Now consider such mappings lined up by one number (a family), and call the plane on which that number is chosen the parameter plane. There are examples in which copies of the Mandelbrot set appear in that plane, and Douady and Hubbard write that this often happens (p.292). Whether it becomes a single copy depends on the conditions of the family (p.328).</p>
</div>

<details><summary>Key points — definition, this page's viewpoint, degree of certainty</summary>

<div class="tablefit cols-2">

| Item | Content |
|---|---|
| Definition on this page | The set of points around which the behavior is wild when a formula is iterated. For <code>z² + c</code>, the boundary of the set of points that do not go off to infinity under iteration |
| This page's viewpoint | It approaches what decides the shape through one observation: if a formula, applied a certain number of times, is two-to-one on a disc-like region, the points there can move in the same way as under <code>z² + c</code> |
| Degree of certainty | The statements on mathematics in the text are results from textbooks and papers; what those sources give as conjectures is marked as such. The application to the five stages of creation is Claude's provisional one |

</div>

</details>

## How can the Julia set be provisionally defined?

<!--OPEN-->

<a id="js-definition"></a>This page provisionally places the Julia set as follows. The defining sentences are a proposal that Claude put together from chapters 3 and 17 of Milnor's lecture notes.

**The Julia set is the set of points around which, however closely one looks, the behavior is wild when a formula is iterated. If the formula is a polynomial of degree 2 or more, such as <code>z → z² + c</code>, it is the boundary of the set of points that do not go off to infinity under iteration (the filled Julia set).**

The exact definition in the lecture notes uses the term normal family. A family of mappings is normal if, from every infinite sequence of mappings in it, one can pick out a subsequence that converges (locally uniformly) to a limit. If the sequence of iterated mappings forms a normal family around a point, that point belongs to the Fatou set. If it does not, the point belongs to the Julia set (p.3-1).

The lecture notes, prefacing it with "Roughly speaking", put this in other words: whether the behavior around the point is tame or wild (p.3-1). The word wild on this page is taken from there; the Japanese original uses Claude's translation of it.

## How has the Julia set been described until now?

<!--OPEN-->

<a id="js-sayings"></a>This chapter looks at how the Julia set has been described through examples, figures, and the plane for choosing <code>c</code>. The simplest example is when <code>c</code> is 0, that is, the formula that only squares. Points inside the circle of radius 1 approach 0 under iteration. Points outside it go off to infinity. The circle of radius 1 between them is the Julia set (Milnor's lecture notes, p.3-1).

When the formula changes, the shape changes. Figure 1 of the lecture notes lines up a single closed curve, scattered dust, and a branching, tree-like shape (pp.3-2–3-3).

In a Julia set, the shape around a point that is not a critical point corresponds, by a way of mapping that preserves angles (a conformal mapping), to the shape around the point it is sent to by the formula. The lecture notes call this self-similarity (p.3-4).

The set on the plane for choosing <code>c</code> (the parameter plane) is the Mandelbrot set. A Julia set is a shape on the plane of <code>z</code>, and the Mandelbrot set is a shape on the plane of <code>c</code>. The Mandelbrot set is the set of <code>c</code> for which the filled Julia set contains 0, and this is the same as the set of <code>c</code> for which the filled Julia set is in one connected piece (Appendix F, p.F-1).

That the shape of the Mandelbrot set also appears in the parameter planes of other formulas is taken up in videos for a general audience too. It is in the chapter "Hidden Mandelbrot" (from 16:25) of the following video.

<figure class="reader-video"><div class="reader-video__frame"><iframe src="https://www.youtube-nocookie.com/embed/LqbZpur38nw?start=985" title="Video: Beyond the Mandelbrot set, an intro to holomorphic dynamics (3Blue1Brown, YouTube)" loading="lazy" allow="accelerometer; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe></div><figcaption>Video: “<a href="https://www.youtube.com/watch?v=LqbZpur38nw&t=985s">Beyond the Mandelbrot set, an intro to holomorphic dynamics</a>” (3Blue1Brown, YouTube)</figcaption></figure>

## Where did the name Julia set come from?

<!--OPEN-->

<a id="js-origin"></a>The name comes from the mathematician Gaston Julia. Except for one very simple case studied by Cayley, nothing was known about how the iteration of formulas behaves over the whole plane until 1906, when Pierre Fatou showed a startling example. After the First World War, Fatou and Julia studied it in depth.

The lecture notes write that the most fundamental contributions were those of Fatou himself. Julia received the grand prize of the Paris Academy of Sciences in 1918 for this work (Milnor's lecture notes, p.3-1).

The lecture notes write that the choice of which of the two sets to name after Julia and which after Fatou is rather arbitrary. The name Julia set is firmly established, but the Fatou set is also called by other names, such as the stable set (p.3-1).

The name Mandelbrot set was given by Douady and Hubbard in their work of 1982 (Appendix F, p.F-1).

## Why was the term Julia set needed?

<!--OPEN-->

<a id="js-why"></a>How the iteration of a formula behaves near a point that does not move (a fixed point) was already well studied by the end of the 19th century. How it behaves over the whole plane, however, was hardly known at all (Milnor's lecture notes, p.3-1).

In Fatou's example of 1906, almost every point approaches 0 under iteration, and yet the exceptional points formed a Cantor set and stayed away from 0. The lecture notes write that this example aroused great interest (p.3-1).

After the First World War, Fatou and Julia studied this behavior of the whole in depth (p.3-1). After giving this history, the lecture notes define things by dividing the points of the plane (the Riemann sphere, with the point at infinity added) into two kinds, points where the behavior is tame and points where it is wild (p.3-1).

With a name for the set of wild points, it may be that the whole of the iteration can be studied as the shape of that set. In the case of polynomials, the set of wild points corresponds to the boundary of the set of points that do not go off to infinity under iteration.

<details><summary>Note — on the reason for the name</summary>

That having a name may make it possible to study the whole of the iteration as a shape is Claude's own view. The lecture notes do not write why the name was given.

</details>

## Fine points hidden in the shadow of the Julia set

<!--OPEN-->

<a id="js-details"></a>Beneath the single phrase two-to-one fold, there are fine points. Here are six that were checked in the original sources. Applying the formula once is called "iterating forward", and returning to the value one before is called "going back".

- **One step is two-to-one at almost every point.** With a quadratic polynomial, for almost every value <code>w</code> there are two points that are sent to it (Milnor's lecture notes, p.3-1; with a polynomial of degree d, there are d). For <code>z² + c</code>, the two points sent to <code>w</code> are <code>+√(w − c)</code> and <code>−√(w − c)</code>. Only when <code>w</code> is <code>c</code> do the two overlap at 0 (this can be confirmed by calculation). Douady and Hubbard also call 0 the critical point of this formula (p.289).
- **The Julia set never leaves the Julia set, whether one iterates forward or goes back.** The point reached by iterating forward from a point of the Julia set, and the points reached by going back from it, both belong to the Julia set (Milnor's lecture notes, Lemma 3.1, p.3-1).
- **Where the critical point goes decides between one connected piece and dust.** If the points reached by iterating forward from the critical point 0 do not go off to infinity, both the filled Julia set and the Julia set are in one connected piece. If they do, both break up into uncountably many pieces (Milnor's lecture notes, Theorem 17.3, p.17-2). For <code>z² + c</code>, the set of those pieces is a Cantor set (Douady and Hubbard, p.289). The Mandelbrot set is the set of the <code>c</code> for which the Julia set is in one connected piece (Appendix F, p.F-1).
- **There are examples in which copies of the Mandelbrot set also appear in the parameter planes of other formulas, when those formulas are two-to-one in the same way somewhere in their iteration.** For example, Douady and Hubbard showed that there is a copy of the Mandelbrot set in the parameter plane of the calculation that looks for the roots of a cubic equation by Newton's method. It is a single copy: a part of this plane corresponds one-to-one with the Mandelbrot set, continuously in both directions (is homeomorphic to it) (p.292). Curry, Garnett and Sullivan also studied the same family independently and obtained similar figures (p.289). The condition for a single mapping to move points somewhere in the same way as a quadratic polynomial is that there is a place where a disc-like region is mapped, with degree 2, onto a disc-like region that contains the first one together with its boundary (p.294). Whether a single copy appears in the parameter plane depends on the conditions of the family in which those mappings are lined up (p.328).
- **Small copies are scattered over the places where the behavior changes suddenly.** In a family that lines up fractional formulas (rational functions) by one number, places such as those where, however closely one looks, the number of attracting periodic orbits does not become constant are called the bifurcation locus (McMullen, p.1). The bifurcation locus, unless it is empty, contains copies of the boundary of the Mandelbrot set of some degree d (the one for the formula that adds <code>c</code> to the d-th power of <code>z</code>), copies whose distortion can be made as small as one likes (Theorems 1.1 and 4.3). However close to whichever point of the bifurcation locus one looks, there are small copies (Corollary 1.2). The bifurcation locus does not contain a single open disc of the plane. Even so, unless it is empty, the degree to which it spreads (its Hausdorff dimension) is 2, the same as the plane (p.1; Corollary 1.6). Inside the Mandelbrot set itself, too, small grains resembling the main body are scattered (Douady and Hubbard, p.289).
- **A Julia set also appears at the border in a model of phase transitions.** There is a model called the Potts model on a hierarchical lattice, in which grains are placed on a special lattice. Each grain takes one of q states (Peitgen and Richter, p.112). When this lattice is looked at again one level more coarsely, the number <code>x</code>, which corresponds to temperature, changes to its next value by a fractional formula (p.115). <code>x</code> is considered with its range widened to the complex numbers (p.114). This one step of looking at the lattice again is the two-to-one formula <code>((x + q − 1)/(x − 1))²</code> iterated twice (p.124; that it is two-to-one can be confirmed by calculation). When the step of looking at the lattice again is iterated, some values approach 1 and some approach ∞. 1 is the point that corresponds to the hot phase, and ∞ the point that corresponds to the cold phase (p.124). The boundary shared by the two regions is the Julia set (p.116). That the two regions correspond directly to the two phases is written as a conjecture (p.116). When q is 4, this boundary is a single closed curve, and it crosses the axis of positive real numbers at exactly one point, which is the point of the phase transition (p.129). In the parameter plane where q is moved as a complex number, shapes that look like copies of the Mandelbrot set can also be seen, but that they are copies is written as a conjecture (p.120 and p.124). The way the lattice is made is far from real materials, and Peitgen and Richter themselves caution that its meaning as physics is doubtful (p.111 and p.112). The connection between this model and Julia sets was shown in a paper by Derrida, De Seze and Itzykson (1983). The three derived that the set of (complex) values of <code>x</code> that make a formula called the partition function 0 becomes this Julia set in the limit where the lattice is made infinitely large (Derrida et al., p.562 and p.563). Peitgen and Richter place the same thing as a conjecture, and make it a question for which q it holds (p.116 and p.117). Derrida et al. also write that, on ordinary lattices, it is quite possible that this shape does not remain (p.560).

There are four limits to the fourth and fifth points.

- First, the copies are not congruent but distorted. The degree d of McMullen's copies is not necessarily 2; in a generic family, d is 2 (McMullen, Corollary 4.4).
- Second, McMullen's theorem is about families of fractional formulas lined up holomorphically over the unit disc, and if the bifurcation locus is empty there are no copies. In algebraic families, bifurcation occurs except in trivial families and a very limited set of exceptional families (Theorems 1.1 and 1.9, Corollary 1.10).
- Third, even in a family that lines up mappings that behave like quadratic polynomials, there are cases where the set on the parameter plane (the parameters for which the filled Julia set is in one connected piece) is empty, and cases where it takes a shape that covers the Mandelbrot set many times over. When that set is compact, it becomes a single copy (homeomorphic) when the degree with respect to the parameter is 1 (Douady and Hubbard, p.328).
- Fourth, Douady and Hubbard write that this way of appearing is very general, and then say that copies appear "often" (p.292).

<details><summary>More — why copies appear in the parameter plane of Newton's method</summary>

The example of Douady and Hubbard is the cubic <code>(z − 1)(z + 1/2 + λ)(z + 1/2 − λ)</code>. Its roots are looked for by Newton's method, starting from 0. When each λ is colored by which root the calculation converges to, and the λ for which it converges to no root are painted white, a shape that closely resembles the Mandelbrot set appears in white in the region enlarged in Figure 4 (p.289 and p.292). That the λ belonging to the copy are painted white is confirmed on p.337.

At the center of the white place, 0 is a critical point of Newton's method, and the calculation iterated three times behaves like <code>z²</code> near 0. A small neighborhood of 0 fits inside itself after three calculations. A slightly larger neighborhood <code>U</code> covers <code>U</code> after three calculations. Even if λ is moved a little, it remains true that <code>U</code> is covered, and the way things move there becomes like <code>z² + c</code> (p.292).

Douady and Hubbard made the words "behave like" exact with the notion of a polynomial-like mapping. It is a proper holomorphic mapping that maps a region <code>U'</code>, of the same shape as a disc, with degree d onto a region <code>U</code>, also of the same shape as a disc, that contains <code>U'</code> together with its boundary. The regions need not be true circles (pp.294–295). The Straightening Theorem says that such a mapping is hybrid equivalent to a polynomial of the same degree (Theorem 1, p.296). A hybrid equivalence is a quasiconformal carrying-over that, near the filled Julia set, makes the iterations correspond as they are, and that, on the filled Julia set, does not distort very small shapes (p.296).

</details>

<details><summary>More — seeing the two-to-one fold in numbers</summary>

This is seen with <code>z → z²</code>, where <code>c</code> is set to 0. 2 and −2 are both sent to 4. i and −i are both sent to −1. Every point, together with the point opposite it, is sent to one point, two at a time. Only 0 is sent to 0 alone, because the point opposite it is itself. This is the critical point.

Even when <code>c</code> is added, it does not change that two are sent to one. Adding <code>c</code> only shifts the place they are sent to. In the plane, the point where the two overlap is always 0.

</details>

🚧 Other fine points are under construction.

## Applied to the five stages of creation

<!--OPEN-->

<a id="js-five-stages"></a>Field, wave, edge, vortex and bundle are five words this site uses to look at how creation proceeds. In the analogy "Julia sets" on the concept page "[Current State Analysis Framework for Creation](creation-framework-en.html#cf-julia)", the Julia set is applied to these five words. It was Claude who applied it; the original sources do not use these five stages.

## What does the Julia set refer to within this site?

<!--OPEN-->

<a id="js-in-site"></a>This site draws on the Julia set in the following places.

- [The Entrepreneur's Recurrence Relation, and Julia Sets](julia-potential-en.html): a page that reads an entrepreneur's path in terms of the iteration of the formula <code>z → z² + c</code>
- [An entrepreneur's path and the Julia set formula](julia-potential-hs.html) (in Japanese): the same reading, put into a form that can be read with high school mathematics
- [Contents: The Complex Plane](complex-plane.html) (in Japanese): it places the Julia set third among seventeen mathematical topics that involve complex numbers
- [Current State Analysis Framework for Creation](creation-framework-en.html): as one of the analogies, it is applied to the five words

## How might it be received, depending on the stage of development?

<!--OPEN-->

It can be inferred that the term Julia set may be received in different directions depending on the stage of development of the mind. The same phrase, "It is like a Julia set", can sound like words meant to confuse, like a mathematical term that should be used correctly, or like a metaphor for seeing where things divide. The table below pairs, stage by stage, the statements of the original source with an inference from them.

<!--WORD-TABLE:julia-set-en-->

## Held questions

<!--OPEN-->

- In the parameter plane of what kind of family does a single copy of the Mandelbrot set appear? The original source writes "often", but how wide is that?

## About this page

Claude read and checked, in the text itself, chapter 3, chapter 17 and Appendix F of J. Milnor's lecture notes "Dynamics in One Complex Variable" (v1 on arXiv); the introduction, chapter 1, chapter 4 and section 1 of chapter 6 of the paper by A. Douady and J. H. Hubbard (1985); chapters 1 and 4 of the paper by C. T. McMullen (2000); the text of the paper by B. Derrida, L. De Seze and C. Itzykson (1983); and the relevant pages of the survey by H.-O. Peitgen and P. H. Richter (1985). The page numbers for McMullen are those of the preprint on the author's site. The title and chapters of the video were checked against the video's information on YouTube. The content of the video is not used as a source for the text of this page. How the Julia set is used within this site was compiled by Claude from the public pages. The defining sentences are Claude's proposal and are waiting for pjdhiro's judgment.

## Sources

<details><summary>Sources</summary>

- Milnor, J. (1990). *Dynamics in One Complex Variable: Introductory Lectures* (Stony Brook IMS Preprint 1990/5; partially revised version of September 1991). [arXiv math/9201272v1](https://arxiv.org/abs/math/9201272). Places drawn on: the definition and Lemma 3.1 in chapter 3 (p.3-1); Figure 1 (pp.3-2–3-3); self-similarity (p.3-4); the definition and Lemma 17.1 in chapter 17 (p.17-1); Theorem 17.3 (p.17-2); Appendix F (p.F-1)
- Douady, A., & Hubbard, J. H. (1985). On the dynamics of polynomial-like mappings. *Annales scientifiques de l'École Normale Supérieure*, 4e série, 18(2), 287–343. [Numdam](http://www.numdam.org/item/10.24033/asens.1491/). Places drawn on: the introduction (p.289 and p.292); the definition in chapter 1 (p.294); Theorem 1 (p.296); section 4 of chapter 4 (p.328); the confirmation of the copy in Figure 4 (p.337)
- McMullen, C. T. (2000). The Mandelbrot set is universal. In Tan Lei (Ed.), *The Mandelbrot Set, Theme and Variations* (London Mathematical Society Lecture Note Series 274, pp. 1–18). Cambridge University Press. [DOI 10.1017/cbo9780511569159.003](https://doi.org/10.1017/cbo9780511569159.003); [preprint on the author's site](https://people.math.harvard.edu/~ctm/papers/home/text/papers/muniv/muniv.pdf). Places drawn on (pages of the preprint): the definition of the bifurcation locus (p.1); Theorem 1.1 and Corollary 1.2 (p.2); Corollary 1.6, Theorem 1.9 and Corollary 1.10 (p.3); Theorem 4.3 and Corollary 4.4 (pp.13–14)
- Derrida, B., De Seze, L., & Itzykson, C. (1983). Fractal structure of zeros in hierarchical models. *Journal of Statistical Physics, 33*(3), 559–569. [DOI 10.1007/BF01018834](https://doi.org/10.1007/BF01018834); [copy of the journal pages on HAL](https://hal.science/hal-03285930/document). Places drawn on: that it does not necessarily remain on ordinary lattices (p.560); that the limit of the set of zeros is the Julia set (p.562 and p.563)
- Peitgen, H.-O., & Richter, P. H. (1985). The Mandelbrot set in a model for phase transitions. In *Arbeitstagung Bonn 1984* (Lecture Notes in Mathematics 1111, pp. 111–135). Springer. [DOI 10.1007/BFb0084587](https://doi.org/10.1007/BFb0084587); [copy on the site of the Max Planck Institute for Mathematics](https://people.mpim-bonn.mpg.de/zagier/files/doi/10.1007/BFb0084581/chapter06.pdf). Places drawn on: its limits as physics (p.111 and p.112); widening temperature to the complex numbers (p.114); the step of looking at the lattice again more coarsely (p.115); the boundary of the two regions (p.116); the enlargement of the parameter plane (p.120); formula 21 and Conjecture 1.7 (p.124); the case where q is 4 (p.129)
- 3Blue1Brown. "[Beyond the Mandelbrot set, an intro to holomorphic dynamics](https://www.youtube.com/watch?v=LqbZpur38nw)" (YouTube)

</details>
