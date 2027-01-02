---
title: "How Entrepreneurs Move On, and the Julia Set Formula"
status: English edition of READER-julia-potential-hs.md, translated by Claude (2027-01-01) from the Japanese version last updated on 2026-12-29. The version it was translated from is recorded in docs/en-editions/translated-from.tsv. The UML marks and the figure drawn from them stay on the Japanese page only. Links to pages without an English edition go to the Japanese page with "(in Japanese)". When the Japanese page changes, change this page in the same piece of work.
date: 2027-01-01
---

# How Entrepreneurs Move On, and the Julia Set Formula

<div class="reader-lead glow-card" id="jh-gist"><span class="reader-lead__label">In short</span>
<p>At pjdhiro's request, Claude follows on this page the thread of the reader "The Entrepreneur's Recurrence Relation, and Julia Sets", using one figure that moves and as few of the words of mathematics as possible.</p>
<p>Question: if the entrepreneur's one step resembles the formula that draws a Julia set, where is the potential of God, love and beauty?</p>
<p>Answer for now: if the overlap of the points that remain on the edges of various c's is seen as the "I", the potential of God, love and beauty may also be on that edge.</p>
<p>Outline: the page starts from how entrepreneurs move on and from recurrence relations, applies meanings to the letters of the formula, looks at how following the formula forward gives a vortex and following it back gives an edge, and goes on to the field of God, love and beauty, and to the "I" that is held on the edge.</p>
</div>

The original reader is the following page.

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="julia-potential-en.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">The Entrepreneur's Recurrence Relation, and Julia Sets</span><span class="reader-linkcard__sub">A reader that applies the form that repeats the entrepreneur's one step to z → z² + c, the recurrence relation of Julia sets.</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/julia-potential-en.html</span></span>
</a>
</div>

<p class="reader-summary__title">Overview</p>

<p class="reader-lead"><span class="reader-lead__label">Question</span>Entrepreneurs seem to move on by repeating this: they try, go back if it does not work out, and when they find something, change the conditions and try again. If that one step resembles <code>z → z² + c</code>, the formula that draws a Julia set, where is the potential of God, love and beauty?</p>

<div class="reader-lead"><span class="reader-lead__label">Current answer</span>
<p>pjdhiro's way of seeing is that this one step resembles the formula <code>z → z² + c</code>. When this formula is repeated, with the <code>c</code> of the figure, the points part into those that scatter, those that close in on one point and those that remain on the edge. If the overlap of the points that remain on the edges of various <code>c</code>'s is seen as the "I", and <code>c</code> as what pjdhiro wants to call Love, the potential of God, love and beauty may also be on that edge.</p>
</div>

## How do entrepreneurs seem to move on?

<!--OPEN-->

<a id="jh-dfs"></a>People who start something new do not have a map from the beginning. They try with what they have at hand, go back if it does not work out, and try another path. When you try out a new way of practicing in a school club, you may be moving on in a similar way.

In programming, a shape in which forks in the road spread out like branches is called a "tree". A way of following it in which you go along one branch as far as you can, and if that does not work out go back to the fork just before and try the next branch, is called depth-first search (DFS). What happens, then, after you have followed one tree and found something? pjdhiro sees it like this.

<strong>pjdhiro's view (translated by Claude):</strong> When you find something at the end of a DFS (depth-first search), I think that from there you change the conditions and parameters, and the next search begins on a different tree. A DFS is nested inside a DFS. It isn't that you do one DFS and your life is over, is it?

<strong>From the place where something was found, a search begins again on the next tree, with changed conditions.</strong> It is a form in which the next search is inside a search. One moves on while holding, as experience, even what did not work out, and on the way back brings all the experience so far together.

About this way of keeping going without stopping, pjdhiro recalls the saying "doing business means never tiring of it" (*akinai wa akinai*). It is a play on words: in Japanese both "doing business" (商い) and "not getting tired of it" (飽きない) can be read *akinai*.

## The result of one step becomes the start of the next

<!--OPEN-->

<a id="jh-rec"></a>A repetition in which a rule is applied to the previous result to give the next is called, in mathematics, a recurrence relation. For example, "double the previous number" goes 1, 2, 4, 8, ….

Written in the simplest way, the entrepreneur's one step becomes the following repetition. It is a procedure pjdhiro wrote in imitation of the language of computers (pseudocode).

```
current_self = initial_self
while continuing:
  part_changed_by_meeting = meet_someone(current_self)
  current_self = current_self + part_changed_by_meeting
```

<strong>The current self plus the part that changed by meeting someone becomes the next self.</strong> Because the next value is decided from the previous value, it has the form of a recurrence relation.

## What pjdhiro wants to call Love shifts things, like gravity

<!--OPEN-->

<a id="jh-drift"></a>Seeing this procedure, pjdhiro put their way of seeing like this.

<strong>pjdhiro's view (translated by Claude):</strong> A recurrence relation is like an entrepreneur. What I want to call Love drifts, like gravity. That is like the recurrence relation of a Julia set.

To drift is to be pushed by a current and shift little by little, as if floating. Just as gravity bends little by little the path along which things pass, <strong>the way of seeing is that what pjdhiro wants to call Love may be shifting the entrepreneur, at each step, in the same direction by the same amount.</strong>

## Trying it on the formula that draws a Julia set

<!--OPEN-->

<a id="jh-julia"></a>Let us put in, before the addition, one move, "multiply the current self by the current self", and replace what is added with something that pulls by the same amount at each step (what pjdhiro wants to call Love).

```
current_self = initial_self
while continuing:
  current_self = current_self × current_self + pull
```

Written in symbols, it is `z → z² + c`. Square the current `z`, add `c`, and make that the next `z`. `z` and `c` are each a number that can be shown as one point on a plane (a complex number). When a point is squared, its angle seen from the origin is doubled, and its distance from the origin is squared.

<strong>When this formula is repeated, the intricate shape that forms at the boundary between the points that scatter far away and the points that do not is the Julia set.</strong> This page calls this boundary the edge.

## Applying meanings, provisionally, to the letters of the formula

<!--OPEN-->

<a id="jh-assign"></a>The following meanings are provisionally applied to the letters of the formula.

<div class="tablefit">

| Letter of the formula | Meaning provisionally applied |
|---|---|
| `z` | The self in the entrepreneur's brain. Noticing and deciding are both included in the workings of that self |
| `z²` | The multiplication of self and self that happens in the brain |
| `+ c` | The force by which what pjdhiro wants to call Love, like gravity, pulls at each step in the same direction by the same amount |

</div>

<strong>That `z` is placed as the self in the brain was decided from the squaring.</strong> This is because, for a self to be multiplied by a self, there have to be several selves inside the entrepreneur to be multiplied together.

## The self may not be one

<!--OPEN-->

<a id="jh-self"></a>The view that the self is not one has a foothold in research on the brain. The neuroscientist Skipper and colleagues brought together 912 brain-imaging studies that looked into the self. When the processing related to the self was divided into 10 forms by how close the words of the studies' titles and abstracts were, there was no one place in the brain common to all the forms; Skipper and colleagues see processing related to the self as arising when systems scattered here and there in the brain combine, scene by scene (2026; a paper before peer review by specialists). Reading this, pjdhiro saw the squaring like this.

<strong>pjdhiro's view (translated by Claude):</strong> The self is not single. If so, my image is that self and self collaborate creatively, as if squaring.

<strong>What comes of two selves being multiplied together does not come out of either one self alone.</strong> Self and self may collaborate and give birth, in the next step, to what does not come out of one.

## Moved forward, a vortex; followed back, an edge

<!--OPEN-->

<a id="jh-fig"></a>Let us actually calculate. The `c` of the figure is a value chosen so that, near the one point the points close in on, they turn about 137.5° around that point at each step and close in by a factor of 0.97. 137.5° is an angle called the golden angle, the smaller of the two angles when one full round of a circle is divided by the golden ratio (about 1.618). It also comes out in the arrangement of sunflower seeds.

<figure class="glow-card reader-figure jh-figure"><canvas id="jh-cv" width="600" height="600" aria-label="A figure showing how the points placed by repeating z → z² + c forward swirl in a vortex and close in on one place; how the points followed back from there one step at a time scatter along an intricate boundary; and how points released all over a circle part into those that scatter and those that close in on one point, while the points placed on the edge remain on the edge"></canvas><div class="jh-ctrl" role="group" aria-label="Figure controls"><button type="button" id="jh-b-fwd">① Move forward</button><button type="button" id="jh-b-back">② Follow back</button><button type="button" id="jh-b-cloud">③ Release many points</button><button type="button" id="jh-b-reset">Start over</button></div><p class="jh-cap" id="jh-cap" aria-live="polite">Click "① Move forward", and the points given by repeating the formula from 0 are placed one by one.</p><p class="jh-legend" id="jh-legend"><span class="jh-dot" style="background:#e9c46a"></span>Points moved forward &emsp;<span class="jh-dot" style="background:#8fb3ff"></span>Points followed back</p></figure>

The points moved forward do not fly outside but swirl in a vortex and close in on one place. When the formula is followed back from the last point placed, at each stage the candidates for the one before split into two. This is because there are two square roots that undo the squaring, a plus and a minus. <strong>Follow back many stages, and most of the points scatter very near the edge, and the shape of the edge comes into view.</strong>

## The paths that could have been may be lined up on the edge

<!--OPEN-->

<a id="jh-paths"></a>Though the formula is the same, the shape is entirely different depending on whether one moves forward or follows back. Looking at this figure, pjdhiro raised the following question.

<strong>pjdhiro's question (translated by Claude):</strong> What does the relation between the trajectory of this vortex and the Julia set mean? I want to read that by intuition.

Applied to the entrepreneur, the points moved forward can be read as the traces of the self in the brain moving at each step, the single path actually taken. pjdhiro sees it that the entrepreneur moves on as if swirling in a vortex, and that, had they come by a different route, that vortex might have been a trajectory like a Julia set. <strong>Even though the path taken is one, when one goes back, countless other paths that could have been branch off, and they may be lined up on the edge.</strong>

## Isn't something like a Julia set the field of God, love and beauty?

<!--OPEN-->

<a id="jh-q"></a>Beyond the single path the entrepreneur actually walks, there is an edge where the paths that could have been are lined up. From this way of seeing, pjdhiro raised the following question.

<strong>pjdhiro's question (translated by Claude):</strong> Isn't something like a Julia set the potential of God, love and beauty?

Potential, in pjdhiro's words, is "a possibility, such that one wants to call it a field" (translated by Claude). It means something that has not yet taken shape but from which something can be born. <strong>The question is whether the field from which what drives the entrepreneur comes out might have a shape like an edge.</strong>

## Isn't beauty close to the entrepreneur's energy?

<!--OPEN-->

<a id="jh-beauty"></a>Let us come closer to this question from the definition of beauty. In front of temples, churches, works of art and so on, one sometimes feels awe though they are beautiful. When they decided to come closer from the side of beauty, pjdhiro was also looking at where it would lead.

<strong>pjdhiro's view (translated by Claude):</strong> Beauty may be close to the entrepreneur's energy.

Might beauty come out of a place where beauty and dread are mixed together? Might the field it comes out of be the same as the field God and love come out of, the same in that it draws the heart? <strong>If so, what is there when an entrepreneur is attracted by something and begins to move, and what is there when one's heart is drawn to something beautiful, may be the same.</strong>

## The first intuition was a picture of many points moved forward

<!--OPEN-->

<a id="jh-cloud"></a>Up to here, we have looked at the single path placed from the one starting point 0. Before the figure was drawn, pjdhiro had been picturing a different shape.

<strong>pjdhiro's view (translated by Claude):</strong> At first I thought it would turn out to be something like convergence, what is left other than the energy that diverged and flew apart. Something like selection and survival.

<strong>This intuition looks like a picture in which, when many points are moved forward all at once, most scatter outside and do not remain, and what remains closes in on one point.</strong> Click "③ Release many points" in the figure, and points are released all over a circle of radius 2, points on the edge (blue) are placed as well, and all are moved forward at once.

## What scatters, what closes in, and what remains on the edge

<!--OPEN-->

<a id="jh-three"></a>Points that go beyond the circle scatter outside and do not come back. Even inside the circle, points that are outside the edge go beyond the circle within some number of steps. Points that fell inside the edge swirl in a vortex and close in on one point, but most of them never reach that one point, however many steps are taken. <strong>What remains, neither scattering nor closing in, is only the points that were on the edge.</strong> Many of the points of the edge are replaced by others at each step, while only the shape called the edge is kept.

## Reading the cloud of the overlapping edges of various c's as the "I"

<!--OPEN-->

<a id="jh-me"></a>Looking at the figure in which released points scatter or remain, pjdhiro tried applying it like this.

<strong>pjdhiro's view (translated by Claude):</strong> The one point they close in on, I might feel as the pull of Love. The boundary, the Julia set, I might feel as field, fluctuation and edge, and feel God or beauty there. Not the one point, but the circle of the range drawn with a radius as the synthesis of many points, may be me.

What can go on remaining in the figure of a single `c` is only the points on the edge. Here, let it be placed that the value of `c` is not fixed to one, and that what is constant is the way of working, adding the same amount at each step. <strong>When the edges of the various possible `c`'s for which the points placed from 0 do not scatter are overlapped, a horizontally long shape like a cloud forms inside the circle of radius 2 (in the range Claude calculated by taking points, it reaches 2 horizontally and about 1.2 vertically from the origin). This cloud in the circle is read as the "I".</strong>

## Two faces of Love

<!--OPEN-->

<a id="jh-love"></a>pjdhiro looks at what they want to call Love by dividing it into two places in the formula. <strong>`c`, as the working that adds the same amount at each step, is the Love that is constant like gravity, and the one point that the points inside close in on is the Love that cannot be reached and yet attracts.</strong> The position of the one point closed in on is decided by `c` alone, so the relation seems to be that the constant Love is making the one point that cannot be reached.

## Joining three stars like a constellation

<!--OPEN-->

<a id="jh-stars"></a>A single path, and many points. What had been seen through the two views, pjdhiro likens to a constellation.

<strong>pjdhiro's view (translated by Claude):</strong> I may have gazed, as if making a constellation, at my projection, at my interpretation of the world, at what the thing called the unconscious, which I don't feel to be me, is feeling, and at what kind of structure the driving source I want to call Love has. Laying it over these three, the constant force called C, a trajectory like a vortex trying to converge on one place, and a certain one point that seems to attract that trajectory, as if I were feeling the whole, the universe, called the circle of the radius.

All three stars are there in the formula: `c`, added by the same amount at each step; the trajectory placed from 0 that turns and closes in on one point; and the one point, decided by `c` alone, that most of what closes in never reaches (there is a single point being closed in on when `c` has a value like the one in the figure; depending on `c`, the points go around several points in order instead of one). <strong>The stars are there, and the lines of the constellation are drawn by the person who looks.</strong> In how the lines are drawn, the thoughts and feelings of the person who looks come out, and also movements of the mind that even they do not notice.

## The "I" is barely held in between

<!--OPEN-->

<a id="jh-between"></a>Between that whole and the three stars, how is the "I" there? pjdhiro sees it like this.

<strong>pjdhiro's view (translated by Claude):</strong> The cloud is me, and outside the radius is the universe, the whole. The cloud called I can also be called what is other than "the outside universe, which is other than me". It is as if I am formed by something like atmospheric pressure called the universe. It is as if I exist between the energy that diverges and the energy that converges. I become what is other than that by what has diverged, and become what is other than that by what has converged; I am something like a moment barely held between things that are not me.

<strong>Neither what scattered outside nor what closed in on one point, but the overlap, over various `c`'s, of the points held on the edge between them may be the "I".</strong>

## Back to the first question

<!--OPEN-->

<a id="jh-back"></a>Isn't something like a Julia set the potential of God, love and beauty? The page has moved on from this question. <strong>What drives the entrepreneur may be two faces of Love: the force added by a constant working (`c`), and the point never reached that it makes.</strong> The Julia set is something like the name of a constellation given so as to gaze at that trajectory, and the potential of God, love and beauty may be a place felt on that edge.

<div class="reader-lead"><span class="reader-lead__label">A note for reading</span>
<p>These are facts of mathematics: when <code>z → z² + c</code> is repeated with the <code>c</code> of the figure, the points moved forward from 0 close in on one point, and most of the points followed back from there scatter very near the edge; the points of the plane part into those that scatter, those that close in and those that remain on the edge; and when the edges of the various <code>c</code>'s for which the points placed from 0 do not scatter are overlapped, they stay within radius 2. That the overlap becomes a horizontally long cloud is something Claude checked by calculation. Placing <code>z</code> as the self in the brain, <code>z²</code> as the multiplication of self and self and <code>c</code> as what pjdhiro wants to call Love, seeing the edge as the potential of God, love and beauty, seeing beauty as close to the entrepreneur's energy, and reading the cloud in the circle as the "I" are hypotheses put forward from pjdhiro's way of seeing. It may look far-fetched, but pjdhiro sees it as something they want to make a foothold for widening thought by trying to fit things together.</p>
</div>

<details><summary>Sources</summary>

- The original reader: [The Entrepreneur's Recurrence Relation, and Julia Sets](julia-potential-en.html). The figures and text are put together by Claude.
- Research on the self: Skipper et al. (2026) "The self" as shifting coalitions of brain systems in a continuous configuration space (bioRxiv. A paper before peer review by specialists. [Original](https://doi.org/10.64898/2026.11.12.766263)).
- Source for the mathematics: J. Milnor (1990) "[Dynamics in One Complex Variable: Introductory Lectures](https://arxiv.org/abs/math/9201272)". Which sentence corresponds to which lemma is in the sources for each chapter of the original reader.

</details>
