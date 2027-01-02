---
title: "The Entrepreneur's Recurrence Relation, and Julia Sets"
status: English edition of READER-julia-potential.md, translated by Claude (2026-12-29) from the Japanese version last updated on 2026-12-28. The version it was translated from is recorded in docs/en-editions/translated-from.tsv. The UML marks and the figure drawn from them stay on the Japanese page only. Links to pages without an English edition go to the Japanese page with "(in Japanese)". When the Japanese page changes, change this page in the same piece of work.
date: 2026-12-29
---

# The Entrepreneur's Recurrence Relation, and Julia Sets

<figure class="jp-hero" data-zoom data-zoom-title="A picture pjdhiro made with generative AI (Google's Gemini)"><img src="../assets/img/julia-post-order.webp" alt="A picture made with generative AI (Google's Gemini). Against a navy-blue universe, glowing golden fractal branches spread in a spiral, overlapped by a line of points closing in on the center and by a curved grid. At the upper left are four lines of pseudocode in English, “function walk(z, c, n)”, which repeat z → z² + c with post-order recursion; the last line says “gather on the way back”. It is not a figure calculated from the formula" width="1024" height="572"><figcaption>A picture pjdhiro made with generative AI (Google's Gemini). It is not a figure calculated from the formula.</figcaption></figure>

<div class="reader-lead glow-card" id="jp-gist"><span class="reader-lead__label">In short</span>
<p>On this page, at pjdhiro's request, Claude iterates the formula one step at a time to check it, and thinks through pjdhiro's way of seeing, which applies the steps an entrepreneur takes to the formula that draws Julia sets.</p>
<p>Question: If the entrepreneur's one step resembles the formula of a Julia set, where in that formula is the potential of God, love and beauty?</p>
<p>Answer for now: Suppose that in each step two selves within one person act on each other, as if multiplied together, and that what pjdhiro wants to call Love shifts the result by a constant force. Then the field of possibility may be something like the edge of a Julia set.</p>
<p>Outline: The page starts by seeing the entrepreneur's action as a nested depth-first search and applies it to the recurrence relation of Julia sets. It then goes through the potential that comes into view when the formula is followed backward, and through beauty and the entrepreneur's energy, and finally rereads the formula from the initial intuition.</p>
<p>There is also <a href="julia-potential-hs-en.html">an easy explanation for high-school students</a>, read while moving one figure.</p>
</div>

<p class="reader-summary__title">Overview</p>

Applying the steps an entrepreneur takes to the formula of a Julia set may sound far-fetched. About the effect of reading this page, pjdhiro sees it as follows.

<strong>pjdhiro's view (translated by Claude):</strong> I don't deny that this is a far-fetched kind of argument. That I am trying to fit things to a Julia set is, if anything, exactly right, and through that I want to do divergent thinking. It is divergence not as a goal but as the next foothold. I reasoned with an image of abduction as something whose precision is about halfway between delusion and deduction. I thought that process might become a foothold for you.

The starting point is the following way of seeing by pjdhiro.

<strong>pjdhiro's view (translated by Claude):</strong> A recurrence relation is like an entrepreneur. What I want to call Love drifts, like gravity. That is like the recurrence relation of a Julia set.

This page applies the entrepreneur's one step to `z → z² + c`, the formula that draws Julia sets. It provisionally places `z` as the self in the entrepreneur's brain (noticing and deciding are also included in its workings), `z²` as the multiplication of self and self that happens in the brain, and `c` as the gravity of what pjdhiro wants to call Love.

<p class="jp-peek-chips"><a href="#jp-about-julia"><img src="../assets/img/julia-thumb.png" alt="" width="96" height="96">What is a Julia set?</a></p>

<figure class="glow-card reader-figure jp-fig" id="jp-about-julia" data-peek data-peek-dock="What is a Julia set?" data-peek-thumb="../assets/img/julia-thumb.png" data-peek-title="What is a Julia set?" hidden>
<p class="jp-fig__title">What is a Julia set?</p>
<div class="jp-stage"><canvas id="jp-intro-cv" width="520" height="660" aria-label="An animation that shows, scene by scene, how a Julia set comes to be. One c is chosen; starting from 0, squaring and adding c is repeated; the points that go far away and the points that do not are painted in different colors, and their edge is the Julia set. When one step is reversed, a point splits into two, and the points gather on the boundary. When c changes, the shape changes"></canvas><p class="jp-stage__no" id="jp-intro-no">1 / 8</p><p class="jp-stage__cap" id="jp-intro-cap" aria-live="polite">Both z and c are numbers that can be shown as one point on a plane (complex numbers). First, we choose one c.</p></div>
<div class="jp-media" role="group" aria-label="Playback controls"><button type="button" id="jp-intro-reset" class="jp-media__icon" aria-label="From the start" title="From the start"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 5h2.4v14H6zM19 5v14L9 12z"/></svg></button><button type="button" id="jp-intro-play" class="jp-media__play" aria-pressed="false" aria-label="Play" title="Play / pause"><svg class="jp-media__on" viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5v14l11-7z"/></svg><svg class="jp-media__off" viewBox="0 0 24 24" aria-hidden="true"><path d="M7 5h3.6v14H7zM13.4 5H17v14h-3.6z"/></svg></button><button type="button" id="jp-intro-back" class="jp-media__word">One scene back</button><button type="button" id="jp-intro-step" class="jp-media__word">One scene forward</button></div>
<figcaption>A Julia set is a shape that appears when a simple formula such as <code>z → z² + c</code> is repeated. It is named after the French mathematician Gaston Julia. The definition, and the reason similar shapes also appear in the maps of other formulas, are on the concept page “<a href="julia-set-en.html">What Is the Julia Set</a>”. How squaring works can be seen by hand in the figure “<a href="#jp-sq">Moving the square by hand</a>”, and one stage of going back can be seen by hand in the chapter “<a href="#jp-back">Following the Julia set backward</a>”. The figure was calculated and drawn on this page (calculation by Claude). Sources: J. Milnor (1990) "<a href="https://arxiv.org/abs/math/9201272">Dynamics in One Complex Variable: Introductory Lectures</a>" (checked against the text on arXiv). That the edge of the set of points that do not go far away under repetition (the filled Julia set) is the Julia set is Lemma 17.1 in §17 (p.17-1). The definition of the Mandelbrot set (the set of <code>c</code> for which the values iterated from 0 do not go far away, in which case the shape is in one connected piece) is in Appendix F (p.F-1).</figcaption>
</figure>

<figure class="reader-video" id="jp-reference-video"><div class="reader-video__frame"><iframe src="https://www.youtube-nocookie.com/embed/wjWa7iUuq1A" title="Reference video: “Left of Centre - A Julia Set Fractal Zoom” (Maths Town, YouTube)" loading="lazy" allow="accelerometer; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe></div><figcaption>Reference video: “<a href="https://www.youtube.com/watch?v=wjWa7iUuq1A">Left of Centre - A Julia Set Fractal Zoom</a>” (Maths Town, YouTube)</figcaption></figure>

<a id="jp-main-q"></a>From this way of seeing, the following question arose.

<strong>pjdhiro's question (translated by Claude):</strong> Isn't something like a Julia set the potential of God, love and beauty?

Potential here is, in pjdhiro's words, “a possibility, something one would want to call a field”.

<div class="reader-lead"><span class="reader-lead__label">Current answer</span>
<p>We see something like the multiplication of self and self as happening within the entrepreneur's one step. If the self is not one, then the selves being multiplied may themselves be the possibility that has not yet taken shape. If we see the entrepreneur as making decisions with what pjdhiro wants to call Love as the driving source, the field of that possibility may be something like a Julia set. This is the theme of this page. The page approaches that field from the definition of beauty, and places the hypothesis that beauty may be close to the entrepreneur's energy.</p>

<p>As the formula is iterated, three things come into view: a constant force (<code>c</code>), a vortex-like trajectory that tries to close in on one place, and a point, never reached, that attracts that trajectory. What drives the entrepreneur may be two faces of Love: the constant force and the point never reached. What is constant is the way of working, adding the same amount at each step; the value of <code>c</code>, of what pjdhiro wants to call Love, may not be fixed to one. The “I” is what is formed as a horizontally long cloud inside the line of radius 2 (the cloud in the circle), as the edge points of the many possible <code>c</code> overlap. It is barely held together by points that have neither scattered outward nor closed in on the one point. The Julia set is the name of a constellation, given so as to gaze at that trajectory, and the potential of God, love and beauty may be what is felt at its edge.</p>

<p>The first half applies the variables of the formula to the entrepreneur, the second half reads the behavior of the formula as God, love and beauty, and at the end the same formula is reread from the initial intuition.</p>
</div>

<!--PART:Part 1|The entrepreneur's action is like a nested depth-first search-->

## Depth-first search continues, nesting from the place where something is found

<!--OPEN-->

<a id="jp-recurrence"></a><a id="jp-dfs"></a>How does an entrepreneur decide and move forward? Written in the simplest way, it is the following repetition. This is pseudocode written by pjdhiro.

```
# The entrepreneur's recurrence relation 1: the entrepreneur's one step
current_self = initial_self
while continuing:
  part_changed_by_meeting = meet_someone(current_self)
  current_self = current_self + part_changed_by_meeting
```

The current self plus the part that changed by meeting someone becomes the next self. Because the next value is decided from the previous value, it has the form of a recurrence relation.

<details><summary>More — seeing a recurrence relation one step at a time with the Fibonacci numbers (figure)</summary>

For example, the Fibonacci numbers start from 1, 1, with the rule “add the previous two”. They go 1 + 1 = 2, 1 + 2 = 3, 2 + 3 = 5, and the same rule is applied again to the value that came out. Try moving one step at a time in the figure below.

<figure class="glow-card reader-figure jp-fig" id="jp-rec">
<p class="jp-fig__title">Recurrence relation: apply a rule to the previous values to get the next value (the Fibonacci numbers)</p>
<p class="jp-fig__label">▶ plays; “One step forward” moves one step at a time</p>
<canvas id="jp-rec-cv" width="900" height="240" aria-label="A number line from 0 to 100. Starting from 1, 1, it jumps in arcs to the value that is the sum of the previous two"></canvas>
<div class="jp-media" role="group" aria-label="Playback controls"><button type="button" id="jp-rec-reset" class="jp-media__icon" aria-label="From the start" title="From the start"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 5h2.4v14H6zM19 5v14L9 12z"/></svg></button><button type="button" id="jp-rec-play" class="jp-media__play" aria-pressed="false" aria-label="Play" title="Play / pause"><svg class="jp-media__on" viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5v14l11-7z"/></svg><svg class="jp-media__off" viewBox="0 0 24 24" aria-hidden="true"><path d="M7 5h3.6v14H7zM13.4 5H17v14h-3.6z"/></svg></button><button type="button" id="jp-rec-step" class="jp-media__word">One step forward</button></div>
<p class="jp-fig__readout jp-fig__readout--pre" id="jp-rec-chain">a₁ = 1　→　a₂ = 1</p>
<p class="jp-fig__readout" id="jp-rec-out">The figure is drawn by JavaScript in the page.</p>
<figcaption>a₁, a₂, a₃ … are the first value, the second value, the third value, and so on. Every value is the sum of the two values before it.</figcaption>
</figure>

</details>

### What is inside one step is like a depth-first search

Seen from outside, it looks as if meeting people is simply being repeated. What is inside that one step? pjdhiro's way of seeing began with a single remark, made when real options came up in conversation.

<strong>pjdhiro's experience (translated by Claude):</strong> When the viewpoint of real options came up in conversation, I once asked someone who doesn't write programs, on the spur of the moment, about the difference between recursive and iterative functions: “Have you ever written post-order recursion?” Like coming back from the far side while integrating, as if picking up the threads of foreshadowing. Not just plain recursion. At that moment I remembered the saying “doing business means never tiring of it” (*akinai wa akinai*). That led on to the concept of holding.

<strong>pjdhiro's view (translated by Claude):</strong> I think the reason one wants to write it as recursion is that it is a process like a depth-first search. The iteration when handling a tree, and the trial and error in it. I think what I wanted to say was the attitude of entrepreneurs and researchers, of doing it with simple honesty and without tiring of it.

Depth-first search is a procedure for following forks that have the shape of a tree. Having chosen one branch, you go as deep as you can; if it is a dead end, or what you tried does not work out (a miss), you go back to the previous fork and move on to the next branch you have not tried yet.

### When something is found, on to the next tree with changed conditions

Then, when you follow one tree and find something, what happens after that?

<strong>pjdhiro's view (translated by Claude):</strong> When you find something at the end of a DFS (depth-first search), I think that from there you change the conditions and parameters, and the next search begins on a different tree. A DFS is nested inside a DFS. It isn't that you do one DFS and your life is over, is it?

### Doing business means never tiring of it: written as nested recursion

Let us widen “meet someone” in recurrence relation 1 into the form of this nested depth-first search, and write it as a tree and as pseudocode under the name “doing business means never tiring of it”. (In Japanese, the word for “doing business” and the phrase for “not getting tired of it” sound the same: *akinai*. Here it means keeping at it, even after a miss.) The post-order recursion pjdhiro mentioned is a way of writing in which you first dive as deep as you can go, and then, as you come back, gather up what was beyond. The figure and the pseudocode were written by Claude.

<figure class="glow-card reader-figure" id="jp-akinai" data-zoom data-zoom-title="“Doing business means never tiring of it”, drawn as a tree of nested depth-first search"><svg viewBox="0 0 480 280" role="img" aria-label="“Doing business means never tiring of it”, drawn as a tree of nested depth-first search. The small tree on the left is followed deeply; the branches that miss are marked with a cross, and one goes back. From the star at the place where something is found, the next tree stands up with changed conditions; there too are misses and a star, and yet another tree stands up" xmlns="http://www.w3.org/2000/svg" style="display:block;width:100%;height:auto"><defs><marker id="akn-b" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="#5b6476"/></marker></defs><rect x="0" y="0" width="480" height="280" rx="10" fill="#ffffff"/><text x="12" y="24" font-family="Noto Sans JP, sans-serif" font-size="13" font-weight="700" fill="#1d2433">“Doing business means never tiring of it” as nested DFS</text><g stroke-width="2.4" stroke-linecap="round"><line x1="60" y1="70" x2="30" y2="130" stroke="#24407a"/><line x1="60" y1="70" x2="90" y2="130" stroke="#24407a"/><line x1="90" y1="130" x2="75" y2="190" stroke="#24407a"/><line x1="90" y1="130" x2="105" y2="190" stroke="#24407a"/><line x1="215" y1="110" x2="190" y2="170" stroke="#c4573f"/><line x1="215" y1="110" x2="240" y2="170" stroke="#c4573f"/><line x1="240" y1="170" x2="225" y2="230" stroke="#c4573f"/><line x1="240" y1="170" x2="255" y2="230" stroke="#c4573f"/><line x1="360" y1="150" x2="340" y2="210" stroke="#9a7d0a" stroke-dasharray="3 3"/><line x1="360" y1="150" x2="380" y2="210" stroke="#9a7d0a" stroke-dasharray="3 3"/></g><g fill="none" stroke="#5b6476" stroke-width="1.3" stroke-dasharray="4 3"><path d="M115,186 Q175,186 209,120" marker-end="url(#akn-b)"/><path d="M235,226 Q300,228 353,158" marker-end="url(#akn-b)"/></g><circle cx="60" cy="70" r="5.5" fill="#24407a"/><circle cx="90" cy="130" r="4" fill="#24407a"/><circle cx="240" cy="170" r="4" fill="#c4573f"/><circle cx="215" cy="110" r="5.5" fill="#c4573f"/><circle cx="360" cy="150" r="5.5" fill="#9a7d0a"/><g stroke="#5b6476" stroke-width="2"><line x1="24" y1="124" x2="36" y2="136"/><line x1="36" y1="124" x2="24" y2="136"/><line x1="69" y1="184" x2="81" y2="196"/><line x1="81" y1="184" x2="69" y2="196"/><line x1="184" y1="164" x2="196" y2="176"/><line x1="196" y1="164" x2="184" y2="176"/><line x1="249" y1="224" x2="261" y2="236"/><line x1="261" y1="224" x2="249" y2="236"/></g><path d="M105,181 l2.9,6 6.6,1 -4.8,4.6 1.1,6.6 -5.8,-3.1 -5.8,3.1 1.1,-6.6 -4.8,-4.6 6.6,-1 z" fill="#9a7d0a"/><path d="M225,221 l2.9,6 6.6,1 -4.8,4.6 1.1,6.6 -5.8,-3.1 -5.8,3.1 1.1,-6.6 -4.8,-4.6 6.6,-1 z" fill="#9a7d0a"/><text x="60" y="56" text-anchor="middle" font-family="Noto Sans JP, sans-serif" font-size="11" fill="#24407a">try(current place)</text><text x="215" y="96" text-anchor="middle" font-family="Noto Sans JP, sans-serif" font-size="11" fill="#c4573f">try on a tree with changed conditions</text><text x="360" y="136" text-anchor="middle" font-family="Noto Sans JP, sans-serif" font-size="11" fill="#9a7d0a">try on yet another tree</text><text x="400" y="232" font-family="Noto Sans JP, sans-serif" font-size="13" fill="#9a7d0a">…</text><text x="240" y="256" text-anchor="middle" font-family="Noto Sans JP, sans-serif" font-size="10.5" fill="#5b6476">× miss (go back to the next branch; what was tried remains)　★ found</text><text x="240" y="272" text-anchor="middle" font-family="Noto Sans JP, sans-serif" font-size="11" fill="#1d2433">Miss: next branch. Find: next tree. Not stopping is “never tiring of it”</text></svg><figcaption>“Doing business means never tiring of it”, drawn as a tree of nested depth-first search. In the pseudocode below, a <code>try</code> started from the root of a tree corresponds to following that one tree. On a miss (×), you go back to the next branch; when you find something (★), the next <code>try</code> begins on the next tree, with changed conditions. Drawn by Claude.</figcaption></figure>

```
# Doing business means never tiring of it (a recursion that widens the entrepreneur's recurrence relation 1)
function try(current_place):
  experience = empty
  for next_move in possible_moves(current_place):
    result = do(next_move)
    add_to(experience, result)                            # misses too, still held
    if is_miss(result):
      continue                                            # go back to the next branch
    if found_something(result):
      add_to(experience, try(tree_with_changed_conditions(result)))  # next search on a different tree
      break
    add_to(experience, try(result))                       # deeper along this branch
  return gather(current_place, experience)                # coming back, as if picking up the threads
```

The possible moves are taken from the means at hand. What was tried, misses included, is held as experience. If the result is neither a miss nor something found, `try` is applied once more to the result that came out, and that branch is followed deeper. When something is found, the next `try` begins on a different tree with changed conditions. Because the single form (structure) called “try” is applied again and again, one wants to write it as a function that calls itself (recursion).

Because this is post-order recursion, `gather` on the last line runs only after every `try` sent ahead has come back. The misses, and what was found on a different tree, are carried forward without deciding their meaning on the spot; on the way back they are gathered into one, as if picking up the threads of foreshadowing.

It is a way of writing in which connections that could not be seen on the way ahead come into view when one returns from the far side. On a miss, go back to the next branch; when you find something, go on to the next tree; and each time you return, gather it up again. Continuing this without stopping is “never tiring of it”.

<details><summary>More — keeping hold without hurrying to an answer (holding)</summary>

The part about moving on while holding things without deciding their meaning looks as if it overlaps with “holding” (*hōji*), which pjdhiro remembered from the talk of post-order recursion. Holding is a word of “[Kesson-Driven Thinking](https://uminomae.github.io/project-design-theory/ks/)”: when you notice a lack or a sense of something being off, you do not give an answer right away but keep it as a question. The definition, and what supports it, are gathered on a separate page, “[What Is Holding (Hōji)?](holding-en.html)”.

</details>

Might the entrepreneur's action not be something like this nested depth-first search?

## Supplement: other views in management studies that see decision-making as a tree

<!--OPEN-->

<a id="jp-others"></a>Besides post-order recursion, management studies has several views that think of decision-making by drawing it as a tree. They are touched on lightly here as a supplement. The figure below shows trees of the same shape seen from three positions.

<figure class="glow-card reader-figure" id="jp-trees" data-zoom data-zoom-title="Trees of the same shape, seen from three positions"><div class="jp-trees"><svg viewBox="0 0 260 270" role="img" aria-label="The first tree. The whole tree is drawn, all eight points at the far ends are compared by estimate, and one path from the root is chosen and drawn thick" xmlns="http://www.w3.org/2000/svg"><rect x="0" y="0" width="260" height="270" rx="10" fill="#ffffff"/><text x="12" y="22" font-family="Noto Sans JP, sans-serif" font-size="13" font-weight="700" fill="#1d2433">① Compare the whole tree</text><text x="12" y="40" font-family="Noto Sans JP, sans-serif" font-size="10.5" fill="#5b6476">Decision tree, real options, causation</text><g stroke="#9aa3b5" stroke-width="1.4"><line x1="130" y1="70" x2="70" y2="120"/><line x1="130" y1="70" x2="190" y2="120"/><line x1="70" y1="120" x2="40" y2="170"/><line x1="70" y1="120" x2="100" y2="170"/><line x1="190" y1="120" x2="160" y2="170"/><line x1="190" y1="120" x2="220" y2="170"/><line x1="40" y1="170" x2="25" y2="220"/><line x1="40" y1="170" x2="55" y2="220"/><line x1="100" y1="170" x2="85" y2="220"/><line x1="100" y1="170" x2="115" y2="220"/><line x1="160" y1="170" x2="145" y2="220"/><line x1="160" y1="170" x2="175" y2="220"/><line x1="220" y1="170" x2="205" y2="220"/><line x1="220" y1="170" x2="235" y2="220"/></g><g stroke="#24407a" stroke-width="3.2" stroke-linecap="round"><line x1="130" y1="70" x2="190" y2="120"/><line x1="190" y1="120" x2="160" y2="170"/><line x1="160" y1="170" x2="175" y2="220"/></g><g fill="#24407a"><circle cx="130" cy="70" r="5"/><circle cx="70" cy="120" r="4"/><circle cx="190" cy="120" r="4"/><circle cx="40" cy="170" r="4"/><circle cx="100" cy="170" r="4"/><circle cx="160" cy="170" r="4"/><circle cx="220" cy="170" r="4"/><circle cx="25" cy="220" r="4"/><circle cx="55" cy="220" r="4"/><circle cx="85" cy="220" r="4"/><circle cx="115" cy="220" r="4"/><circle cx="145" cy="220" r="4"/><circle cx="175" cy="220" r="5.5"/><circle cx="205" cy="220" r="4"/><circle cx="235" cy="220" r="4"/></g><text x="130" y="252" text-anchor="middle" font-family="Noto Sans JP, sans-serif" font-size="11" fill="#24407a">Compare all the far ends by estimate, choose</text></svg><svg viewBox="0 0 260 270" role="img" aria-label="The second tree. Partway into a tree of the same shape is a point for a person walking. Only a few moves ahead around the point are dark and visible; beyond that are faint dotted lines. At one point a few moves ahead, the person has stopped, taking it as good enough" xmlns="http://www.w3.org/2000/svg"><rect x="0" y="0" width="260" height="270" rx="10" fill="#ffffff"/><text x="12" y="22" font-family="Noto Sans JP, sans-serif" font-size="13" font-weight="700" fill="#1d2433">② See a few moves ahead in a maze</text><text x="12" y="40" font-family="Noto Sans JP, sans-serif" font-size="10.5" fill="#5b6476">Simon (satisficing)</text><g stroke="#d9dde5" stroke-width="1.2" stroke-dasharray="3 3"><line x1="130" y1="70" x2="190" y2="120"/><line x1="190" y1="120" x2="160" y2="170"/><line x1="190" y1="120" x2="220" y2="170"/><line x1="40" y1="170" x2="25" y2="220"/><line x1="40" y1="170" x2="55" y2="220"/><line x1="100" y1="170" x2="85" y2="220"/><line x1="100" y1="170" x2="115" y2="220"/><line x1="160" y1="170" x2="145" y2="220"/><line x1="160" y1="170" x2="175" y2="220"/><line x1="220" y1="170" x2="205" y2="220"/><line x1="220" y1="170" x2="235" y2="220"/></g><circle cx="70" cy="120" r="58" fill="#c4573f" fill-opacity="0.06" stroke="#c4573f" stroke-width="1" stroke-dasharray="4 3"/><g stroke="#9aa3b5" stroke-width="1.4"><line x1="70" y1="120" x2="40" y2="170"/><line x1="70" y1="120" x2="100" y2="170"/></g><g stroke="#c4573f" stroke-width="3.2" stroke-linecap="round"><line x1="130" y1="70" x2="70" y2="120"/><line x1="70" y1="120" x2="100" y2="170"/></g><g fill="#d9dde5"><circle cx="190" cy="120" r="4"/><circle cx="160" cy="170" r="4"/><circle cx="220" cy="170" r="4"/><circle cx="25" cy="220" r="4"/><circle cx="55" cy="220" r="4"/><circle cx="85" cy="220" r="4"/><circle cx="115" cy="220" r="4"/><circle cx="145" cy="220" r="4"/><circle cx="175" cy="220" r="4"/><circle cx="205" cy="220" r="4"/><circle cx="235" cy="220" r="4"/></g><circle cx="130" cy="70" r="4" fill="#9aa3b5"/><circle cx="40" cy="170" r="4" fill="#24407a"/><circle cx="70" cy="120" r="6.5" fill="#c4573f"/><path d="M100,160 l2.9,6 6.6,1 -4.8,4.6 1.1,6.6 -5.8,-3.1 -5.8,3.1 1.1,-6.6 -4.8,-4.6 6.6,-1 z" fill="#9a7d0a"/><text x="112" y="186" font-family="Noto Sans JP, sans-serif" font-size="11" fill="#9a7d0a">enough</text><text x="130" y="252" text-anchor="middle" font-family="Noto Sans JP, sans-serif" font-size="11" fill="#c4573f">Choose a good-enough path in view and stop</text></svg><svg viewBox="0 0 260 270" role="img" aria-label="The third picture. A small tree is followed deeply, and the branches that miss are marked with a cross. From the star at the place where something is found, the next tree stands up with changed conditions; there too are a miss and a star, and yet another tree stands up" xmlns="http://www.w3.org/2000/svg"><rect x="0" y="0" width="260" height="270" rx="10" fill="#ffffff"/><text x="12" y="22" font-family="Noto Sans JP, sans-serif" font-size="13" font-weight="700" fill="#1d2433">③ From a finding to the next tree</text><text x="12" y="40" font-family="Noto Sans JP, sans-serif" font-size="10.5" fill="#5b6476">Effectuation, nested depth-first search</text><g stroke-width="2.4" stroke-linecap="round"><line x1="50" y1="62" x2="28" y2="104" stroke="#24407a"/><line x1="50" y1="62" x2="74" y2="104" stroke="#24407a"/><line x1="142" y1="126" x2="120" y2="168" stroke="#c4573f"/><line x1="142" y1="126" x2="166" y2="168" stroke="#c4573f"/><line x1="222" y1="190" x2="204" y2="228" stroke="#9a7d0a" stroke-dasharray="3 3"/><line x1="222" y1="190" x2="242" y2="228" stroke="#9a7d0a" stroke-dasharray="3 3"/></g><g fill="none" stroke="#5b6476" stroke-width="1.2" stroke-dasharray="4 3"><path d="M80,100 Q120,96 136,120"/><path d="M172,164 Q206,160 217,184"/></g><path d="M136,120 l-6,-2 3,-5 z" fill="#5b6476"/><path d="M217,184 l-6,-2 3,-5 z" fill="#5b6476"/><circle cx="50" cy="62" r="5" fill="#24407a"/><circle cx="142" cy="126" r="5" fill="#c4573f"/><circle cx="222" cy="190" r="5" fill="#9a7d0a"/><g stroke="#5b6476" stroke-width="2"><line x1="22" y1="98" x2="34" y2="110"/><line x1="34" y1="98" x2="22" y2="110"/><line x1="114" y1="162" x2="126" y2="174"/><line x1="126" y1="162" x2="114" y2="174"/></g><path d="M74,95 l2.9,6 6.6,1 -4.8,4.6 1.1,6.6 -5.8,-3.1 -5.8,3.1 1.1,-6.6 -4.8,-4.6 6.6,-1 z" fill="#9a7d0a"/><path d="M166,159 l2.9,6 6.6,1 -4.8,4.6 1.1,6.6 -5.8,-3.1 -5.8,3.1 1.1,-6.6 -4.8,-4.6 6.6,-1 z" fill="#9a7d0a"/><text x="14" y="128" font-family="Noto Sans JP, sans-serif" font-size="10.5" fill="#5b6476">miss, go back</text><text x="88" y="90" font-family="Noto Sans JP, sans-serif" font-size="10.5" fill="#5b6476">next tree</text><text x="180" y="156" font-family="Noto Sans JP, sans-serif" font-size="10.5" fill="#5b6476">next tree</text><text x="130" y="252" text-anchor="middle" font-family="Noto Sans JP, sans-serif" font-size="11" fill="#9a7d0a">A finding starts a tree with new conditions</text></svg></div><figcaption>Trees of the same shape, seen from three positions. ① draws the whole tree first, compares all the far ends by estimate, and chooses one path (thick line). ② looks from the person walking inside the tree (the red point). Only a few moves ahead are visible (inside the circle), and when a good-enough path is found, the person stops there. ③ goes deep, goes back on a miss (×), and when something is found (the star), searches again from there on the next tree, with changed conditions. There is not one tree from the beginning; the trees stand up as one moves on. Claude drew this figure from the content of the theories; it is not a copy of a figure in any of them.</figcaption></figure>

① is the view that takes the future as predictable, draws the whole tree first, compares the far ends and chooses one path (decision tree, real options, causation). ② and ③ are views that move on while walking inside the tree (Simon's maze, effectuation). Which theory is placed at which position was assigned by this page.

pjdhiro sees it as follows.

<strong>pjdhiro's view (translated by Claude):</strong> Something like an entrepreneur's exploratory effectuation also looks like a tree structure to me. The structure doesn't change: like a DFS (depth-first search), you change your aims as you go, meet people, notice things, make commitments. What Sarasvathy says could probably also be shown as a tree, as a nested DFS. They differ in what position they look at the tree from and how, and to me they all look like the blind men describing the elephant.

<strong>pjdhiro's view (translated by Claude):</strong> How do you do the search? Do you do an exhaustive search, taking the future side as something predictable? Or do you proceed with a nested DFS, as if the future is made? I think all the theories, Simon's maze included, can be written together this way.

<details><summary>More — if the future can be predicted, search the whole tree and choose (decision tree, real options, causation)</summary>

<a id="jp-full"></a>① in the figure is the view that draws the tree first, taking the future as something that can be estimated.

A decision tree draws a decision in the shape of a tree, lines up the paths that can be chosen at each fork, and estimates what lies beyond each. Everything up to the far ends is compared by estimate, and for each fork where you choose, it is decided which path to take, so it is a way of proceeding that searches the whole tree (exhaustive search). Decision-making is sometimes seen as something that proceeds like this, and perhaps there are quite a few people who take it to be the correct way to proceed.

Real options in management studies also use the same tree, and estimate the worth of the right to choose, further on, to continue, to stop or to expand. What Sarasvathy calls causation is a way of proceeding that decides first on the effect one wants to create, and compares and chooses the means to reach it by expected return. Sarasvathy sums up the underlying logic of causation as: to the extent that we can predict the future, we can control it (2001). What they have in common is that all of them treat the future side as something that can be estimated. On this page, that is placed at ① in the shape of a tree.

<details id="jp-tree"><summary>More — decision trees and real options (figures)</summary>

A decision tree is a method that draws a decision in the shape of a tree and estimates the path to choose. A square is a point where you choose, and a circle is a point that branches by chance. Beyond a circle, you write what can happen and its probability. You place estimated values at the far ends of the tree and, working from the back, add them weighted by probability at the circles, take the larger at the squares, and fold back to the root.

<figure class="glow-card reader-figure" data-zoom data-zoom-title="An example of a decision tree"><div style="overflow-x:auto"><svg style="display:block;min-width:560px" viewBox="0 0 600 268" role="img" aria-label="An example of a decision tree. From the square “Decide” point come two lines, invest (pay 100) and do not invest. Beyond invest is the circle “Chance” point, giving 180 with probability 0.5 and 60 with probability 0.5. Folding the expected values from the back gives 0.5×180 + 0.5×60 − 100 = 20, which is larger than not investing (0), so invest is chosen" xmlns="http://www.w3.org/2000/svg"><rect x="0" y="0" width="600" height="268" rx="10" fill="#ffffff"/><line x1="48" y1="130" x2="240" y2="70" stroke="#5b6476" stroke-width="1.5"/><line x1="48" y1="130" x2="240" y2="215" stroke="#5b6476" stroke-width="1.5"/><line x1="258" y1="70" x2="430" y2="36" stroke="#5b6476" stroke-width="1.5"/><line x1="258" y1="70" x2="430" y2="108" stroke="#5b6476" stroke-width="1.5"/><rect x="31" y="121" width="18" height="18" fill="#ffffff" stroke="#24407a" stroke-width="2"/><circle cx="249" cy="70" r="9" fill="#ffffff" stroke="#c4573f" stroke-width="2"/><text x="30" y="160" font-family="Noto Sans JP, sans-serif" font-size="12" fill="#24407a" text-anchor="start">Decide</text><text x="232" y="98" font-family="Noto Sans JP, sans-serif" font-size="12" fill="#c4573f" text-anchor="start">Chance</text><text x="66" y="72" font-family="Noto Sans JP, sans-serif" font-size="13" fill="#1d2433" text-anchor="start">Invest (−100)</text><text x="120" y="196" font-family="Noto Sans JP, sans-serif" font-size="13" fill="#1d2433" text-anchor="start">Do not invest</text><text x="282" y="40" font-family="Noto Sans JP, sans-serif" font-size="12" fill="#5b6476" text-anchor="start">Goes well 0.5</text><text x="266" y="124" font-family="Noto Sans JP, sans-serif" font-size="12" fill="#5b6476" text-anchor="start">Does not go well 0.5</text><text x="440" y="40" font-family="Noto Sans JP, sans-serif" font-size="14" fill="#1d2433" text-anchor="start" font-weight="700">180</text><text x="440" y="112" font-family="Noto Sans JP, sans-serif" font-size="14" fill="#1d2433" text-anchor="start" font-weight="700">60</text><text x="250" y="219" font-family="Noto Sans JP, sans-serif" font-size="14" fill="#1d2433" text-anchor="start" font-weight="700">0</text><text x="20" y="250" font-family="Noto Sans JP, sans-serif" font-size="12" fill="#24407a" text-anchor="start">Folding from the back: 0.5 × 180 + 0.5 × 60 − 100 = 20. Larger than 0, so “Invest” is chosen</text></svg></div><figcaption>An example of a decision tree. The numbers are examples for explanation, and discounting over time is left out (calculation by Claude).</figcaption></figure>

Real options look at the same tree from the side of the right to choose further on. If you can wait instead of deciding right now, the circle of chance opens first, and you can choose at the square after seeing the result. Because you can invest only when things are good, you can avoid the loss on the bad side. The idea of real options is to estimate the worth of this “being able to choose further on” by likening it to a call option in finance (the right to buy later at a set price).

<figure class="glow-card reader-figure" data-zoom data-zoom-title="The same investment as above, decided after waiting one year"><div style="overflow-x:auto"><svg style="display:block;min-width:660px" viewBox="0 0 700 280" role="img" aria-label="An example of real options. The same investment is decided after waiting one year and learning the result. At the chance point after waiting, if it is good (probability 0.5) you invest and get 80, and if it is bad (probability 0.5) you stop and get 0. Because you invest only when it is good, the expected value is 0.5×80 + 0.5×0 = 40. The difference of 20 from investing right now (20) is the worth of the right to wait" xmlns="http://www.w3.org/2000/svg"><rect x="0" y="0" width="700" height="280" rx="10" fill="#ffffff"/><rect x="31" y="121" width="18" height="18" fill="#ffffff" stroke="#24407a" stroke-width="2"/><line x1="48" y1="130" x2="180" y2="130" stroke="#5b6476" stroke-width="1.5"/><circle cx="189" cy="130" r="9" fill="#ffffff" stroke="#c4573f" stroke-width="2"/><line x1="198" y1="130" x2="300" y2="64" stroke="#5b6476" stroke-width="1.5"/><line x1="198" y1="130" x2="300" y2="196" stroke="#5b6476" stroke-width="1.5"/><rect x="300" y="55" width="18" height="18" fill="#ffffff" stroke="#24407a" stroke-width="2"/><rect x="300" y="187" width="18" height="18" fill="#ffffff" stroke="#24407a" stroke-width="2"/><line x1="318" y1="64" x2="430" y2="36" stroke="#5b6476" stroke-width="1.5"/><line x1="318" y1="64" x2="430" y2="92" stroke="#5b6476" stroke-width="1.5"/><line x1="318" y1="196" x2="430" y2="168" stroke="#5b6476" stroke-width="1.5"/><line x1="318" y1="196" x2="430" y2="224" stroke="#5b6476" stroke-width="1.5"/><text x="60" y="120" font-family="Noto Sans JP, sans-serif" font-size="13" fill="#1d2433" text-anchor="start">Wait one year</text><text x="172" y="158" font-family="Noto Sans JP, sans-serif" font-size="12" fill="#c4573f" text-anchor="start">Chance</text><text x="205" y="86" font-family="Noto Sans JP, sans-serif" font-size="12" fill="#5b6476" text-anchor="start">Good 0.5</text><text x="205" y="190" font-family="Noto Sans JP, sans-serif" font-size="12" fill="#5b6476" text-anchor="start">Bad 0.5</text><text x="440" y="40" font-family="Noto Sans JP, sans-serif" font-size="13" fill="#1d2433" text-anchor="start" font-weight="700">Invest 180 − 100 = 80</text><text x="440" y="96" font-family="Noto Sans JP, sans-serif" font-size="13" fill="#1d2433" text-anchor="start">Stop 0</text><text x="440" y="172" font-family="Noto Sans JP, sans-serif" font-size="13" fill="#1d2433" text-anchor="start">Invest 60 − 100 = −40</text><text x="440" y="228" font-family="Noto Sans JP, sans-serif" font-size="13" fill="#1d2433" text-anchor="start" font-weight="700">Stop 0</text><text x="20" y="262" font-family="Noto Sans JP, sans-serif" font-size="12" fill="#24407a" text-anchor="start">Invest only when good: 0.5 × 80 + 0.5 × 0 = 40. The 20 gained over investing now (20) is the worth of waiting</text></svg></div><figcaption>The same investment as above, decided after waiting one year. The worth of the right to wait is 20. The numbers are examples for explanation (calculation by Claude).</figcaption></figure>

Both have the same form: draw the tree first and choose by estimate. What differs between the two examples is whether you can wait one year with the investment and choose after seeing the result. A square where you choose further on can also be placed inside a decision tree.

The examples in the figures, and the explanations in this fold of the procedures of decision trees and real options, were written from the training-time knowledge of the LLM (Claude) that wrote this page, and have not been checked against primary sources. What Sarasvathy and co-author wrote about real options and causation is checked against the originals in the fold just below, “Prior research — real options and causation”.

</details>

<details><summary>Prior research — real options and causation</summary>

In a table in the 2001 paper, Sarasvathy set causation and effectuation side by side. In causation, the effect is given first, and the means to create that effect are compared and chosen by expected return. The underlying logic is that to the extent that we can predict the future, we can control it. The table distinguishes causation, which turns its eyes to the predictable aspects, from effectuation, which turns its eyes to the aspects of an unpredictable future that we ourselves can control.

About real options, Sarasvathy and Dew cite the argument that sees entering a new market as buying an option on being involved in that market (Miller and Folta, 2002) as one of the views that search among possible markets and choose (2005). In one of the conjectures in the 2001 paper, Sarasvathy wrote that in financial decisions, entrepreneurs (people who proceed by effectuation) are less likely than traditional decision makers to use long-term planning or net present value analyses, and that at most they would probably use informal versions of real options.

<p><b>Original text</b></p>

- Sarasvathy p.251 (Table 1, Underlying logic): causation "To the extent we can predict future, we can control it" / effectuation "To the extent we can control future, we do not need to predict it"
- Sarasvathy p.251 (Table 1, Nature of unknowns): causation "Focus on the predictable aspects of an uncertain future" / effectuation "Focus on the controllable aspects of an unpredictable future"
- Sarasvathy p.251 (Table 1, Decision-making selection criteria): "Help choose between means to achieve the given effect" / "Selection criteria based on expected return"
- Sarasvathy and Dew p.537: "Miller and Folta (2002) take a similar view in 'Option value and entry timing' where they describe a firm's decision to enter a new product or geographic market in terms of purchasing an option on being involved in the market."
- Sarasvathy p.261: "In financial decisions, in contrast to traditional decision makers, effectuators are less likely to use long-term planning or net present value (NPV) analyses; instead, they are likely to be focused on the short term and, at most, to use informal versions of real options."

In the Japanese original of this page, the translations are by Claude.

Sources: Sarasvathy (2001) "Causation and Effectuation", *Academy of Management Review* 26(2):243–263 (checked against the text; [copy of the printed pages placed by effectuation.org](https://effectuation.org/hubfs/Journal%20Articles/2016/06/amr01-inevitability-to-contingency-1.pdf); pp.251, 261) / Sarasvathy & Dew (2005) "New market creation through transformation", *Journal of Evolutionary Economics* 15(5):533–565 (checked against the text; [copy in the institutional repository of the Naval Postgraduate School](https://hdl.handle.net/10945/41240); p.537)

</details>

</details>

<details><summary>More — if the future is made, walk through the inside of the tree (Simon's maze, effectuation)</summary>

<a id="jp-effectuation"></a>② and ③ in the figure are views from the position of walking inside the tree.

In a 1956 paper, Simon described the space in which an organism lives as a system of forks, like a maze. The organism can see only a few moves ahead, and does not search out the best path but chooses a path that satisfies it well enough (satisficing). When you are inside the tree, you cannot see the whole of the tree.

Sarasvathy studied the decision-making of entrepreneurs and wrote about effectuation, side by side with causation (2001). It is a way of proceeding that puts the means at hand first and chooses among the effects that can be created with those means. You decide first how much you can afford to lose, try as many things as possible with limited means, and sometimes make use of unexpected events along the way to remake the aim itself. The underlying logic is written as: to the extent that we can control the future, we do not need to predict it. It is a view in which we ourselves shape an unpredictable future.

<details><summary>Prior research — Simon's maze, and an example of effectuation</summary>

Simon takes each fork as a point of choice, and calls choosing one branch and going to the next fork one “move”. The organism can see a few moves ahead, and if there is food within them, it can choose the path that leads there. The conclusion of the paper sums up that, since the organism has neither the senses nor the wits to discover an “optimal” path, what was considered is a mechanism that follows a satisficing path, one that satisfies all its needs at some level.

In Sarasvathy's example, a person who set out to open a curry restaurant first tries lunch deliveries for several weeks. If it turns out that what pleases people is the person's own character and talk rather than the food, that person may move on not to a restaurant but to writing books and giving talks. It is a view of handling failures rather than avoiding them.

<p><b>Original text</b></p>

- Simon (section Perceptual Powers, Storage Capacity, and Survival): "It is convenient to describe the organism's life space not as a continuous surface, but as a branching system of paths, like a maze, each branch point representing a choice point."
- Simon (conclusion): "we are concerned only with finding a choice mechanism that will lead it to pursue a 'satisficing' path"
- Sarasvathy p.245 (definition): "Causation processes take a particular effect as given and focus on selecting between means to create that effect. Effectuation processes take a set of means as given and focus on selecting between possible effects that can be created with that set of means."
- Sarasvathy p.252 (affordable loss): "Effectuation predetermines how much loss is affordable and focuses on experimenting with as many strategies as possible with the given limited means."
- Sarasvathy p.247 (the curry restaurant example): "after a few weeks of trying to build the lunch business, she might discover that the people who said they enjoyed her food did not really enjoy it"
- Sarasvathy p.259 (failure): "The normative aspects of effectuation, if any, for the creation of successful firms would have to do with the 'management' of failures rather than with their avoidance."
- Sarasvathy and Dew p.538: "the transformation of current realities into new possibilities rather than search (however bounded or unbounded) and selection within exotic regions of the unknown."

In the Japanese original of this page, the translations are by Claude. The analogies of the tree and of depth-first search are pjdhiro's; the figure in the 2001 paper has arrows spreading like a fan from the means at hand to each of the effects that can be created (p.253).

Sources: Simon (1956) "Rational choice and the structure of the environment", *Psychological Review* 63(2):129–138 (checked against the text; [PDF of the reprint published by SAGE](https://uk.sagepub.com/sites/default/files/upm-binaries/25239_Chater~Vol_1~Ch_03.pdf); the page numbers are those of the reprint, so places are given by section name) / Sarasvathy (2001) "Causation and Effectuation", *Academy of Management Review* 26(2):243–263 (checked against the text; [copy of the printed pages placed by effectuation.org](https://effectuation.org/hubfs/Journal%20Articles/2016/06/amr01-inevitability-to-contingency-1.pdf); pp.245, 247, 252, 253, 259) / Sarasvathy & Dew (2005) "New market creation through transformation", *Journal of Evolutionary Economics* 15(5):533–565 (checked against the text; [copy in the institutional repository of the Naval Postgraduate School](https://hdl.handle.net/10945/41240); p.538; the figure of the cycle that goes from means to interacting with people and accumulating commitments is on p.543)

</details>

</details>

<details><summary>More — ② and ③ overlap in that the tree is not searched to the end</summary>

<strong>pjdhiro's view (translated by Claude):</strong> The rat that stops partway through Simon's maze, the branching and deciding of effectuation that switch over at a so-so stage, and a DFS beginning at the end of a DFS: I think they all point to the same thing.

Simon's organism stops searching once it finds a path that satisfies it well enough. A person who proceeds by effectuation tries things within what they can afford to lose, and sometimes remakes the aim itself in response to events along the way. A nested depth-first search, at the place where something is found, moves on to the next tree with changed conditions. The three look as if they overlap in that one tree is not searched to the end.

</details>

<details><summary>More — changing things rather than searching and choosing (Sarasvathy and Dew)</summary>

Sarasvathy and Dew later saw new markets as being born from changing the realities at hand (transformation), rather than from searching through all possible markets and choosing (search and selection) (2005). The picture in which the next tree stands up from what was found looks as if it overlaps with this view of transformation too. In Love-Driven Development as well, pjdhiro includes coming undone, moving away and coming back in development, and puts that image in terms of depth-first search (“[Love-Driven Development: Connecting the Word “Development” to This Theory](ldd-development-en.html#ldd-development-when)”).
</details>

What comes into view when these three trees are lined up again along the direction of time, past, now and future, is seen in [What Is Time?: The Direction of Time — There Is No Road Ahead of Me](no-road-ahead-en.html#nr-search).

<!--TURN-->We have seen the entrepreneur's action as something like a nested depth-first search. Next, we apply the form that repeats that one step to a formula.<!--/TURN-->
<!--PART:Part 2|It is like the recurrence relation of a Julia set-->

## The entrepreneur's recurrence relation 2: the form of the recurrence relation of a Julia set

<!--OPEN-->

<a id="jp-rec-def"></a>The entrepreneur's recurrence relation 1 in Part 1 was a repetition in which the result of one step becomes the start of the next step. About that repetition of one step, pjdhiro saw the following.

<strong>pjdhiro's view (translated by Claude):</strong> When I added to the repetition of one step a c that is like gravity, called Love, and took nonduality into account, it resembled the recurrence relation of a Julia set.

Before the addition in recurrence relation 1, let us put in a move that multiplies the current self by the current self, and replace what is added with something that pulls by the same amount at each step (what pjdhiro wants to call Love). We call this the entrepreneur's recurrence relation 2.

```
# The entrepreneur's recurrence relation 2: the multiplication of self and self
current_self = initial_self
while continuing:
  current_self = current_self × current_self + pull
```

Written in symbols, it becomes the formula of the card, `z → z² + c`. The current value `z` squared, plus `c`, is the next value. The same thing is then done to the value that came out. Written for a computer, it is the following repetition.

```
# z → z² + c, forward
z = 0
while up_to_the_chosen_number_of_steps:
  z = z*z + c
```

<details><summary>More — where in the formula the “nonduality” of the card falls</summary>

Nonduality here means that two things can be told apart and yet cannot be cut apart. The card's “took nonduality into account” falls, in pjdhiro's reading, on two places in the formula. One is `z`: a number shown as one point on a plane holds two components, horizontal and vertical, in one number (the next chapter). The other is when one step is reversed: because there are two square roots, one point splits into two copies, a half turn apart around 0. pjdhiro sees this as something like ☯ (Part 3, “[Following the Julia set backward](#jp-back)”).

</details>

The formula has three places: `z`, `z²` and `c`. The chapters that follow look, one by one, at what in the entrepreneur each corresponds to.

## z is the self in the entrepreneur's brain

<!--OPEN-->

<a id="jp-z"></a><b>Hypothesis: `z` is the self in the entrepreneur's brain.</b> Noticing and deciding are both included in the workings of that self.

As to what in the entrepreneur `z` corresponds to, several ways of placing it were tried back and forth. Where this arrived was to decide from the square. In the next chapter, `z²` is read as the multiplication of self and self that happens inside the entrepreneur. To multiply self and self, the selves to be multiplied are needed inside the entrepreneur. So `z` is placed as the self in the entrepreneur's brain. If the self is not one, `z` is an overlap of a number of selves in the brain.

The `z` of the formula is a number shown as one point on a plane (a complex number), and has two components, one in the horizontal direction (the real axis) and one in the vertical direction (the imaginary axis). This page assigns what can be cognized to the horizontal direction, and what cannot be cognized to the vertical direction. The self in the brain, too, may have a face the person is aware of and a face the person is not aware of.

<details><summary>More — the trail of thinking about what z is</summary>

At first, `z` was placed as the entrepreneur's thinking, psyche and action. It is a way of putting it that includes both noticing and deciding. It was placed on the side of workings, not as a name for the person as such, because pjdhiro saw commonly used names such as “philosophy” and “DNA” as follows.

<strong>pjdhiro's view (translated by Claude):</strong> Things like philosophy or DNA, it can be anything, but aren't they concepts that cut out only the real axis, only what can be cognized? As with the vortices between the waves, isn't the existence of the waves other than the vortices left out? That is the face that cannot be cognized.

The vortex and the wave in “the vortices between the waves” are words that “[Exploring Creation](https://uminomae.github.io/project-design-theory/cs/?lang=en)” places in the five stages of creation (field, wave, edge, vortex, bundle).

After placing it that way, pjdhiro asked the following at the point of the square.

<strong>pjdhiro's question (translated by Claude):</strong> It would be good if we could find an action of real-world entrepreneurs that fits the square of z. The psychological side is fine too.

Looking for something that fits `z²`, several readings were tried back and forth. Do a number of selves overlap in the brain? Do the side one is aware of and the side one is not aware of, like what Jung calls the ego and the shadow, make one step together? Does the spiral of knowledge that Ikujiro Nonaka saw in organizations also happen within one person? (All of these are in the folds at the end of the next chapter.) After going back and forth, the hypothesis that there may be more than one self in the brain was placed, and `z` was placed anew as the self in the entrepreneur's brain.

</details>

<details><summary>More — what are numbers on a plane (complex numbers)? (figure)</summary>

`z` is not an ordinary number but a number shown as one point on a plane (a complex number). Ordinary numbers line up on a single number line. Complex numbers extend in the vertical direction (the imaginary axis) as well as in the horizontal direction (the real axis). The point reached by moving `x` horizontally and `y` vertically is written `x + yi`. `i` is the number that becomes −1 when squared, and stands for one unit in the vertical direction.

<figure class="glow-card reader-figure jp-fig" id="jp-cplx">
<p class="jp-fig__title">Complex numbers: one point on the plane holds two components at once, horizontal and vertical</p>
<div class="jp-fig__grid jp-fig__grid--one"><div class="jp-fig__panel"><p class="jp-fig__label">Click the figure and that point becomes z</p><canvas id="jp-cplx-cv" width="480" height="480" aria-label="A plane with a horizontal axis (the real axis) and a vertical axis (the imaginary axis). From the clicked point z, lines are drawn for the horizontal component and the vertical component"></canvas></div></div>
<p class="jp-fig__readout" id="jp-cplx-out">The figure is drawn by JavaScript in the page.</p>
<figcaption>The golden line is the horizontal component (in the direction of the real axis), and the red line is the vertical component (in the direction of the imaginary axis). One point holds the two components at once.</figcaption>
</figure>

</details>

pjdhiro sees the initial value as varying with each entrepreneur, each situation and each era. The figures on this page are one example, started from 0.

## The square of z is the multiplication of self and self in the brain

<!--OPEN-->

<a id="jp-square"></a><b>Hypothesis: `z²` is the multiplication of self and self that happens in the entrepreneur's brain.</b>

The foothold is a neuroscience preprint which holds that the brain's processing related to the self has no single core (the fold “Prior research — is the self an overlap of many?”). Reading it, pjdhiro saw the square as follows.

<strong>pjdhiro's view (translated by Claude):</strong> The self is not single. If so, my image is that self and self collaborate creatively, as if squaring.

If the self is not one, then the part in which two selves are multiplied with each other does not come out of either one of them alone. It can be read as self and self collaborating and giving birth, in the next step, to something that one alone would not produce.

In the formula, if `z` is written as the overlap of two selves, `a + b`, the `2ab` in `(a + b)² = a² + 2ab + b²` corresponds to that part (“[Applying the multiplication of self and self to the formula](#jp-self-calc)”, inside the fold “A reading that was explored: Jung's ego and shadow” at the end of the chapter).

From that placement, pjdhiro also sees the following.

<strong>pjdhiro's view (translated by Claude):</strong> If it is the multiplication of self and self in the brain, then the “selves” in the brain are the possibility, aren't they.

<details><summary>More — squaring is also turning oneself by oneself</summary>

In the formula, when `z` is multiplied by `z`, `z` turns by its own angle and stretches or shrinks by its own size (the figure is “[Moving the square by hand](#jp-sq)”). pjdhiro also sees this as moving on as if turning oneself by oneself.

<strong>pjdhiro's view (translated by Claude):</strong> How about the viewpoint of moving on as if rotating oneself and oneself?

How does that rotation look from outside?

<strong>pjdhiro's view (translated by Claude):</strong> To rotate the entrepreneur themselves looks, to the people around them, like a simple repetition such as repeating “meet someone and decide”. But that is so as far as what can be cognized goes; in reality what cannot be cognized is included too, and its existence can't be put into words, so only what is cognized gets cut out.

</details>

<details class="acc" id="jp-about-nonaka" data-peek data-peek-dock="What is Nonaka's knowledge creation?" hidden><summary>More — what is Ikujiro Nonaka's knowledge creation?</summary>

The management scholar Ikujiro Nonaka discussed the process by which organizations give birth to new knowledge. The theory is widely known through *The Knowledge-Creating Company* (1995; Japanese translation 『知識創造企業』, 1996), written with Hirotaka Takeuchi. Following Polanyi's distinction, Nonaka divides knowledge into explicit knowledge, which can be passed to others in set words, and tacit knowledge, which is rooted in the person and hard to put into words, and holds that new knowledge is born from the two continually converting into each other (1994). There are four kinds of conversion: socialization (from tacit to tacit), externalization (from tacit to explicit), combination (from explicit to explicit) and internalization (from explicit to tacit), called SECI from their initials. Going round the four does not make a circle that returns to the same place but a spiral, which grows larger as it rises from the individual to the group and to the organization, write Nonaka and co-authors (2000).

Nonaka also touches on the exchange of the two kinds of knowledge within one person. An individual's knowledge expands through the exchange between the knowledge of experience and the knowledge of rationality (1994), and internalization is a psychological process of the individual (2009), Nonaka writes. That the spiral also repeats inside one person is this page's reading, put together from these materials in Nonaka's theory.

Sources: Nonaka (1994) "[A Dynamic Theory of Organizational Knowledge Creation](https://doi.org/10.1287/orsc.5.1.14)", *Organization Science* 5(1):14–37 (checked against the text; [copy of the printed pages placed on a University of Kentucky course page (Wayback)](https://web.archive.org/web/20261009125025/https://www.uky.edu/~gmswan3/EDC608/Nonaka_1994.pdf); pp.16, 20, 22) / Nonaka, Toyama & Konno (2000) "[SECI, Ba and Leadership: a Unified Model of Dynamic Knowledge Creation](https://doi.org/10.1016/S0024-6301(99)00115-6)", *Long Range Planning* 33(1):5–34 (checked against the text; [copy of the printed pages placed on the site of a research project of the Norwegian Museum of Science and Technology](https://tingene.tekniskmuseum.no/images/PDF/Litteratur_MK/SECI_Ba_and_Leadership_a_Unified_Model.pdf); pp.7, 9, 10, 12, 14, 15, 19) / Nonaka & Toyama (2003) "[The knowledge-creating theory revisited: knowledge creation as a synthesizing process](https://doi.org/10.1057/palgrave.kmrp.8500001)", *Knowledge Management Research & Practice* 1(1):2–10 (checked against the text; [copy of the printed pages placed on the page of a faculty member of the Vienna University of Economics and Business (Wayback)](https://web.archive.org/web/20130512161449/http://www.ai.wu.ac.at:80/~kaiser/birgit/Nonaka-Papers/The-knowledge-creation-theory-revisited-2003.pdf); p.4) / Nonaka & von Krogh (2009) "[Tacit Knowledge and Knowledge Conversion: Controversy and Advancement in Organizational Knowledge Creation Theory](https://doi.org/10.1287/orsc.1080.0412)", *Organization Science* 20(3):635–652 (checked against the text; [copy of the printed pages placed on the page of a faculty member of the Vienna University of Economics and Business (Wayback)](https://web.archive.org/web/20120712130320/http://www.ai.wu.ac.at/~kaiser/birgit/Nonaka-Papers/tacit-knowledge-and-knowledge-conversion-2009.pdf); p.643) / Nonaka & Takeuchi (2021) "[Humanizing strategy](https://doi.org/10.1016/j.lrp.2021.102070)", *Long Range Planning* 54(4):102070 (checked against the text; [full text on PubMed Central](https://pmc.ncbi.nlm.nih.gov/articles/PMC9753931/); section From knowledge to wisdom)

</details>

<details><summary>Prior research — is the self an overlap of many?</summary>

- Skipper et al. (2026, preprint before peer review): when 912 brain-imaging papers that studied the processing of the self were gathered and reanalyzed, there was no place common to all the brain maps, which were divided into 10 forms; no common core was found for processing related to the self. It was described as coalitions that brain systems spread across the brain form from moment to moment. “Self” is held to be a name given to the combinations in which the systems work together ([full text on bioRxiv](https://www.biorxiv.org/content/10.64898/2026.11.12.766263v1.full))
- Gallagher (2013): the self is a pattern put together from aspects such as the body, emotion, what is between people, narrative and the situation one is placed in, and emerges from the dynamic interaction among the aspects ([paper](https://www.frontiersin.org/articles/10.3389/fnhum.2013.00443/full))
- Gallagher and Daly (2018): the aspects are not an additive list; when one aspect is acted on, it reaches the other aspects too, and beyond a certain threshold the other aspects also change ([paper](https://www.frontiersin.org/articles/10.3389/fpsyg.2018.00664/full))
- Hermans et al. (2017): the self is a place where many “I” positions exchange and compete, from which positions and coalitions that were not there before can be born ([paper](https://link.springer.com/article/10.1007/s12124-016-9370-6))

What is borrowed is the part that sees the self as an overlap of more than one, and the part in which the overlapping ones change each other and give birth to something new. Applying that to the entrepreneur's one step, and seeing it in the cross term of the square, is this page's hypothesis. All of these were checked against the text. In the Japanese original of this page, the translations are by Claude.

</details>

<details><summary>More — a reading that was explored: Jung's ego and shadow</summary>

<a id="jp-shadow"></a>About the reading of the ego and the shadow, pjdhiro puts the current provisional viewpoint this way.

<strong>pjdhiro's view (translated by Claude):</strong> Suppose one is not aware of Jung's shadow. z is oneself seen objectively. Inside, suppose, are the ego and the shadow. One is not aware of that. That is the viewpoint I was thinking from just now. One thing is that the rotation differs from one's self-recognition. One goes on in directions one never expected. The other is that one comes to notice a new self as 2ab. Through separation and subsumption. Noticing self-renewal may be this. The square of z differs by the square of a, the square of b, and 2ab. What I mean is: doesn't one look back on such things, analyze oneself, and notice growth? This is my current provisional viewpoint.

If self-recognition sees only the side of the ego, the actual steps drift away from the estimate. When one looks back on that gap, a self one was not aware of comes into view; that is the reading (the calculation applied to the formula is in the fold below).

Jung's word shadow itself is gathered on the concept page “[What Is the Shadow (Jung)?](shadow-en.html)”.

<details id="jp-self-calc" data-peek><summary>More — applying the multiplication of self and self to the formula</summary>

If the square is read as the multiplication of self and self, `z` is seen as two selves overlapping. Written `z = a + b`, the square becomes `z² = a² + b² + 2ab`. `a²` and `b²` are the parts in which each turns itself. `2ab` is the part in which the two are multiplied with each other, and does not come out of either one alone.

The viewpoint from the side of the self one is not aware of (the shadow) can also be applied to the formula (the application is Claude's reading, and provisional). In `z = a + b`, place `a` as the ego (the side the person thinks of as themselves) and `b` as the shadow (the side the person is not aware of). If self-recognition sees only `a`, the estimate of the next step is `a²`, which differs from the actual step `z² = a² + b² + 2ab` by `b² + 2ab`. Seen in terms of direction, squaring doubles the angle, so a small gap between the directions of `a` and `a + b` also doubles each time (you can check this by shifting the angle a little in the figure [Moving the square by hand](#jp-sq)). As it is repeated, one may go on in a direction one never expected.

Here `2ab` is the term in which the ego and the shadow are multiplied. When, after finishing one step, one looks back on the difference from the estimate, the `b` one was not aware of may come into view in a form multiplied with the ego. What pjdhiro describes, looking back, analyzing oneself and noticing growth, could be applied to seeing this difference.

</details>

</details>

<details><summary>More — a reading that was explored: does Ikujiro Nonaka's spiral also happen within one person?</summary>

Ikujiro Nonaka saw that within organizations, knowledge that is not in words and knowledge put into words take turns and draw a spiral (the fold “[What is Ikujiro Nonaka's knowledge creation?](#jp-about-nonaka)”). About that, pjdhiro sees the following.

<strong>pjdhiro's view (translated by Claude):</strong> That is about organizations, but it may happen inside one entrepreneur too. Fractally.

</details>

## c pulls by the same amount at each step

<!--OPEN-->

<a id="jp-drift"></a>“What I want to call Love drifts, like gravity”, in the way of seeing at the beginning, corresponds to `c` in the formula. To drift is to be pushed by a current and shift little by little, as if floating along.

<b>Hypothesis: `c` is the gravity of what pjdhiro wants to call Love.</b> At each step, it pulls in the same direction by the same amount. What is constant is this way of working, adding the same amount at each step. The value of `c` itself is placed as not being fixed to one. The whole of the map of `c` (the Mandelbrot set) is the field of values that what pjdhiro wants to call Love can take (the chapter “[The “I” of the cloud in the circle may not be limited to entrepreneurs](#jp-general)” in Part 5).

“[What I Want to Call Love-Driven Development β](love-driven-dev-en.html)” is a reader that places what moves people and projects (the driving source) as [what pjdhiro wants to call Love](ldd-love-en.html). pjdhiro placed that thing they want to call Love at the `c` of the recurrence relation.

In terms of the tree in Part 1, it is what is added by the same amount every time, at each step of meeting people, noticing and making commitments. Its base is a view that asks how alike Love and gravity are in structure (the reader “[Isn't love like gravity?](gravity-love-en.html)”).

<strong>pjdhiro's view (translated by Claude):</strong> Isn't love like gravity? Isn't that like c?

If the self in the brain only turns itself by itself, the value of the formula turns around the origin, and only its distance from the origin changes. When `c` is added, the value shifts every time in the same direction by the same amount. Even if the shift at each step is small, over the repetition it decides whether the value goes endlessly far outward or remains without going out. It can be likened to something like gravity, which pulls things in the same way and bends their path little by little.

<details><summary>More — why gravity, the driving source that remains a mystery, and drift without good or evil</summary>

pjdhiro sees what moves the entrepreneur as remaining a mystery in the theory of effectuation. `c` is that driving source, still a mystery, placed in the formula as something added from outside the cycle at each step.

As for why gravity, pjdhiro speaks from the number of signs.

<strong>pjdhiro's view (translated by Claude):</strong> As a concept in physics that has only a plus sign, isn't that (gravity) the most famous one, for now? Among the things that have been confirmed.

Electric force has a direction of attraction and a direction of repulsion, but mass, the source of gravity, has only one sign as far as is known. The place in the formula that corresponds to a single sign is seen as this: `c` is always added and never subtracted. Even when a value carries a −, as in `c` = −1 or −0.8 + 0.16i, that only shows the direction of the pull (left or down), and at each step the same amount is added in that direction.

In Love-Driven Development, pjdhiro sees the same drive as drifting in the direction of what is called results, in the direction of money, honor and power, and in the direction of things that do not turn into money, such as knowledge and descendants. Every direction is seen not as good or evil but as an equal manifestation (a view quoted in “[Love-Driven Development: Connecting the Driving Sources of Management Studies to This Theory](ldd-drivers-en.html#ldd-drift)”). In the formula, too, there are no good values and bad values of `c`. A different `c` only leaves a different shape.

</details>

The mathematics of the formula itself is seen in the chapter “[Seen from mathematics](ldd-viewpoints-en.html#ldd-math)” of “Love-Driven Development: Seen from five viewpoints”. A provisional idea that applies this placement to decision-making is in “[Seeing the Act of Deciding with a Circle and Two Axes: Provisional Idea 1](decision-circle-en.html)”.

## Seeing the formula one step at a time, with numbers on the plane

<!--OPEN-->

<a id="jp-origin"></a>Let us apply the hypotheses placed in this part to calculation on the plane. Write `z = x + iy`, and assign `x` to the component that can be cognized and `y` to the component that cannot be cognized. Squared, it becomes `z² = (x² − y²) + 2ixy`, and into the cognizable component of the next step, the square of the component that cannot be cognized, `y²`, enters by being subtracted.

What cannot be cognized may, while remaining unseen, be changing what is seen next. The working of the square can be seen by moving it by hand in the fold below.


<details><summary>More — moving the square by hand: the angle doubles, the distance is squared, and z and −z go to the same place (figure)</summary>

In the formula, squaring has two workings. One is that it doubles the angle of a point on the plane as seen from the origin, and squares its distance from the origin. A value whose distance is smaller than 1 becomes smaller still, and one whose distance is larger than 1 becomes larger still. The other is that it sends two values in opposite directions, `z` and `−z`, to one and the same value (two-to-one). From the value after squaring, one cannot tell which of the two it came from.

<figure class="glow-card reader-figure jp-fig" id="jp-sq" data-peek data-peek-dock="Moving the square by hand">
<p class="jp-fig__title">Moving the square by hand: the angle doubles, the distance is squared, and z and −z go to the same place</p>
<div class="jp-fig__grid jp-fig__grid--one"><div class="jp-fig__panel"><p class="jp-fig__label">Drag the point z, and z² (red) moves</p><canvas id="jp-sq-cv" class="jp-fig__drag" width="480" height="480" aria-label="On a plane, a circle of distance 1 is drawn with a dotted line. A point z that can be dragged, its square z², and the point −z on the opposite side of the origin are shown with lines from the origin and arcs of the angles"></canvas></div></div>
<div class="jp-media" role="group" aria-label="Controls for repeating the square"><button type="button" id="jp-sq-back" class="jp-media__icon" aria-label="Back to the initial z" title="Back to the initial z"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 5h2.4v14H6zM19 5v14L9 12z"/></svg></button><button type="button" id="jp-sq-iter" class="jp-media__play" aria-pressed="false" aria-label="Repeat the square" title="Repeat the square / pause"><svg class="jp-media__on" viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5v14l11-7z"/></svg><svg class="jp-media__off" viewBox="0 0 24 24" aria-hidden="true"><path d="M7 5h3.6v14H7zM13.4 5H17v14h-3.6z"/></svg></button><button type="button" id="jp-sq-once" class="jp-media__word">Square once more</button></div>
<div class="jp-fig__btns"><button type="button" id="jp-sq-play" aria-pressed="false">Take z once around</button><button type="button" id="jp-sq-neg" aria-pressed="true">See −z too (two-to-one)</button></div>
<div class="jp-fig__sliders">
<label class="jp-fig__slider"><span>Angle of z <output for="jp-sq-a">30°</output></span><input type="range" id="jp-sq-a" min="0" max="359" step="1" value="30"></label>
<label class="jp-fig__slider"><span>Distance of z from the origin <output for="jp-sq-r">0.80</output></span><input type="range" id="jp-sq-r" min="0.1" max="1.6" step="0.01" value="0.8"></label>
</div>
<div class="jp-fig__group"><p class="jp-fig__glabel">Try adding c too</p>
<div class="jp-fig__btns" role="group" aria-label="Whether to add c"><button type="button" data-sqc="0,0" aria-pressed="true">Do not add c</button><button type="button" data-sqc="-0.8,0.16" aria-pressed="false">Add c = −0.8 + 0.16i</button></div></div>
<p class="jp-fig__readout jp-fig__readout--pre" id="jp-sq-out">The figure is drawn by JavaScript in the page.</p>
<figcaption>The arcs are angles measured counterclockwise from the horizontal axis (blue is z, red is z²). The red arc is always twice the blue arc. When you move the angle slider, z² turns at twice the speed of z. When the distance slider is made smaller than 1, z² closes in on the origin, and when it is made larger than 1, z² moves away. Click “Take z once around”, and while z goes around once, z² goes around twice (the faint lines are the traces). The hollow point −z is the point on the opposite side of the origin; squared, it goes to the same z² as z. When z has gone half a turn and come to the position of −z, z² has gone exactly once around and returned to the same place. Click “Add c”, and from z² a point (golden) appears, shifted by a set length in a set direction. This is the next value, z² + c. Click “Square once more”, and the current z² becomes the next z, and its square appears (when c is being added, z² + c is the next z). The gray points and dotted lines are the z's so far. When c is not added, starting inside the circle of distance 1 closes in on the origin, and starting outside goes far away.</figcaption>
</figure>

</details>

<!--TURN-->We have placed a hypothesis at each place in the formula and seen one step on the plane. Next, we interpret the behavior of that formula.<!--/TURN-->

<!--PART:Part 3|What potential comes into view when the formula is followed backward?-->

<!--PARTLEAD-->

<a id="jp-question"></a>Having placed `z²` and `c` this way in Part 2, pjdhiro raised the following question.

<strong>pjdhiro's question (translated by Claude):</strong> Suppose there is something that is the square of the action of the entrepreneur (the person who moves a project forward), and that it is pulled by the force of Love. Then what kind of potential was the result of the entrepreneur's action in the first place?

Part 3 looks at this question, and at the question in the overview ([Isn't something like a Julia set the potential of God, love and beauty?](#jp-main-q)), by following the same formula backward. If we place the trail of the self in the entrepreneur's brain, shifting step by step, as points on the plane one after another (on this page this is called “iterating forward”), where does it arrive, and what comes out when we go back from there?

<!--/PARTLEAD-->

## Following the Julia set backward

<!--OPEN-->

<a id="jp-back"></a>One step of the formula can also be reversed by one stage (the rule that reverses one step is called the inverse map here; because there are two answers, in mathematics they are called the two branches of the inverse map). After subtracting `c`, take the square root (`√`). Just as there are two numbers that give 4 when squared, 2 and −2, there are two square roots, plus and minus.

When the entrepreneur's recurrence relation 2 is extended in the direction of following it backward, it becomes a formula that gives the previous self from the current self.

```
# The entrepreneur's recurrence relation 2, followed backward (the inverse map)
while continuing:
  previous_self = ±√(current_self − pull)    # there are two answers
```

Because this reverses [the doubling of the angle by the square](#jp-sq), the square root halves the angle. The minus square root is a copy of the other one, rotated by a half turn around 0.

The figure below shows that one stage, one step at a time. The left side of the figure is the map for choosing `c`, the Mandelbrot set (the map in “[What is a Julia set?](#jp-about-julia)”). In the background of the figure on the right, the two copies are drawn faintly, like the yin-yang sign (☯).

<figure class="glow-card reader-figure jp-fig" id="jp-fold" data-peek>
<p class="jp-fig__title">One stage of going back: shift the circle back by c, split it in two with ±√, and fold</p>
<div class="jp-fig__grid jp-fig__grid--fold">
<div class="jp-fig__panel"><p class="jp-fig__label">Map for choosing c (click inside the black shape and c changes)</p><canvas id="jp-fold-c" width="300" height="260" aria-label="The Mandelbrot set. The place clicked inside the black shape becomes c"></canvas></div>
<div class="jp-fig__panel"><p class="jp-fig__label">Go back from the circle of size 2, one step at a time (click ▶ or “One step forward”)</p><div class="jp-stage"><canvas id="jp-fold-cv" width="520" height="600" aria-label="Going back from the circle of size 2 one stage at a time, in three steps: the translation by − c, the √ that halves the angle, and the half-turn copy. The colors show where on the previous curve each part came from. A faint yin-yang sign is in the background"></canvas><p class="jp-stage__cap" id="jp-fold-cap" aria-live="polite">The figure is drawn by JavaScript in the page.</p></div></div>
</div>
<div class="jp-media" role="group" aria-label="Playback controls"><button type="button" id="jp-fold-reset" class="jp-media__icon" aria-label="From the start" title="From the start"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 5h2.4v14H6zM19 5v14L9 12z"/></svg></button><button type="button" id="jp-fold-play" class="jp-media__play" aria-pressed="false" aria-label="Play" title="Play / pause"><svg class="jp-media__on" viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5v14l11-7z"/></svg><svg class="jp-media__off" viewBox="0 0 24 24" aria-hidden="true"><path d="M7 5h3.6v14H7zM13.4 5H17v14h-3.6z"/></svg></button><button type="button" id="jp-fold-back" class="jp-media__word">Undo one step</button><button type="button" id="jp-fold-step" class="jp-media__word">One step forward</button></div>
<div class="jp-fig__btns" role="group" aria-label="Examples of c"><button type="button" data-fc="-0.79,0.13">c = −0.79 + 0.13i</button><button type="button" data-fc="-0.123,0.745">c = −0.12 + 0.75i</button><button type="button" data-fc="golden">Golden-angle c</button><button type="button" data-fc="-0.8,0.16">c = −0.8 + 0.16i</button><button type="button" data-fc="-1,0">c = −1</button><button type="button" data-fc="0,0">c = 0 (stays a circle)</button></div>
<p class="jp-fig__readout jp-fig__readout--pre" id="jp-fold-out">The figure is drawn by JavaScript in the page.</p>
<figcaption>Going back from the circle of size 2 one stage at a time, with the backward stage <code>±√(w − c)</code>. One stage has three steps, “− c”, “√” and “−√”, and the caption inside the figure tells what happened in that step. The colors show where on the first circle the point came from; places of the same color came from the same place on the first circle. The colors can be followed only up to the shallow stages; in the deep stages, the limit on the number of points that represent the circle turns the colors into one. The faint gray line is the shape before that step. The yin-yang sign (☯) drawn faintly in the background is laid over the place in pjdhiro's view above (√ halves the angle and shrinks everything into the right half, and the half-turn copy of −√ fills the left half).</figcaption>
</figure>

As more stages are added, the circle is folded more finely and closes in on the shape of the Julia set.

<details><summary>More — how to read the figure: going back in three steps per stage, the circle is folded</summary>

This figure was newly drawn on this page, following the way of showing in Steven Wittens's “[How to Fold a Julia Fractal](https://acko.net/blog/how-to-fold-a-julia-fractal/)” (2013). With moving figures, Wittens shows how the circle that contains the points turns into the shape of a Julia set as it is folded one stage at a time in the backward direction.

A point on the circle splits into two each time it goes back one stage, and the two points face each other across 0. One full round of the previous curve is copied once onto the right half and once onto the left half, and the circle winds around itself and is folded. The pinches and the bulges become finer with each stage.

The “√” of the second step is the principal value of the square root, and the curve is cut along the line that extends left from 0 (the negative real axis). The inside of the curve is the set of points that do not exceed size 2 even when iterated forward by the number of stages gone back, and as stages are added it closes in on the set of points that do not go far away under repetition (the filled Julia set). When the stages become deep, the line is drawn fainter, because it cannot follow the boundary all the way into the depths of its fine inlets (its curls) and cuts across them. The shape can be seen from the filling of the inside.

The first `c` of the figure, −0.79 + 0.13i, is inside the black shape of the map on the left, near the rim of the round bulb just to the left of the main body. Because the shape is in one connected piece, the curve stays a single one however many stages are added. Because it is near the rim, the pattern of the boundary curls in as if drawing vortices. The curls start to come into view after about 20 stages (the figure goes up to 30 stages). The shape is almost the same as the thumbnail of “What is a Julia set?” at the top of the page (`c` = −0.8 + 0.16i). That −0.8 + 0.16i is slightly outside the black shape. Iterated forward from 0, it exceeds size 2 at the 39th step, so at the 39th stage the curve is cut into two, and the points that do not go far away break into fragments (within this figure's 30 stages, it stays a single curve).

</details>

## Iterated forward, the values make a vortex; going back, they make the shape of the Julia set

<!--OPEN-->

<a id="jp-vortex"></a>The commonly seen picture of a Julia set takes the points of the plane one by one as starting points, repeats the formula, and colors them according to whether they fly far away (it can be seen in the fold at the end of the chapter). It is a picture of exhaustive search, trying every point. In this chapter, the values `z₀, z₁, z₂…` iterated forward from the single point 0 (red) are the trail of walking one path.

When, from that one red point, the same formula is followed backward one stage at a time, the going back becomes a tree. It is a different tree from the search tree of Part 1, a tree in the backward direction. What comes into view when the two trees are lined up along the direction of time is in [What Is Time?: The Direction of Time — There Is No Road Ahead of Me](no-road-ahead-en.html#nr-back).

<figure class="glow-card reader-figure jp-fig" id="jp-btree">
<p class="jp-fig__title">The tree of going back: from the one red point, each stage splits into two, +√ and −√</p>
<div class="jp-fig__grid jp-fig__grid--btree">
<div class="jp-fig__panel"><p class="jp-fig__label">The tree (the root is the one red point; the left branch is +√, the right branch is −√). Click a point and the path from the root appears</p><canvas id="jp-btree-t" width="560" height="380" aria-label="The tree of going back. The root is the one red point, and at each stage every point splits into two branches, +√ and −√. The path actually taken is the thick red line"></canvas></div>
<div class="jp-fig__panel"><p class="jp-fig__label">The same points placed on the plane (the edge of the pale shape is the boundary, the Julia set)</p><canvas id="jp-btree-p" width="420" height="420" aria-label="The points gone back to, placed on the plane. Shallow stages are navy and deep stages are gold; the deeper the stage, the closer to the edge of the pale shape"></canvas></div>
</div>
<div class="jp-media" role="group" aria-label="Controls for going back"><button type="button" id="jp-btree-reset" class="jp-media__icon" aria-label="From the start" title="From the start"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 5h2.4v14H6zM19 5v14L9 12z"/></svg></button><button type="button" id="jp-btree-play" class="jp-media__play" aria-pressed="false" aria-label="Play" title="Play / pause"><svg class="jp-media__on" viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5v14l11-7z"/></svg><svg class="jp-media__off" viewBox="0 0 24 24" aria-hidden="true"><path d="M7 5h3.6v14H7zM13.4 5H17v14h-3.6z"/></svg></button><button type="button" id="jp-btree-back" class="jp-media__word">Undo one stage</button><button type="button" id="jp-btree-step" class="jp-media__word">Go back one stage</button></div>
<div class="jp-fig__btns" role="group" aria-label="Examples of c"><button type="button" data-bc="-0.79,0.13" aria-pressed="true">c = −0.79 + 0.13i</button><button type="button" data-bc="golden" aria-pressed="false">Golden-angle c</button><button type="button" data-bc="-0.123,0.745" aria-pressed="false">c = −0.12 + 0.75i</button></div>
<p class="jp-fig__readout jp-fig__readout--pre" id="jp-btree-out">The figure is drawn by JavaScript in the page.</p>
<figcaption>The root is the one red point <code>z₅</code>, iterated forward 5 steps from 0. Each time we go back one stage, every point splits into two, <code>+√(w − c)</code> and <code>−√(w − c)</code> (only when <code>w = c</code> do the two overlap at 0), and the k-th stage has 2 to the power k points, counting overlaps. The tree goes to 5 stages, and on the plane the same points are placed up to 10 stages (navy is shallow, gold is deep). The thick red line is the path actually taken forward, and at 5 stages it arrives at the starting 0. The other branches are possible previous values that the path did not pass through, and the deeper the stage, the closer they come to the edge of the pale shape (the boundary, the Julia set). Click a point of the tree or of the plane, and that point and its path of +√ and −√ from the root appear. Calculation by Claude.</figcaption>
</figure>

The first `c` of the tree figure, −0.79 + 0.13i, is in the bulb just to the left of the heart shape; iterated forward, the values close in while going back and forth between two points. The figure below changes `c` to the golden-angle `c`, which makes a vortex when iterated forward, lays this going back over the red vortex of the forward direction in one picture, and deepens the stages to 100.

<figure class="glow-card reader-figure jp-fig" id="jp-lab" data-peek>
<p class="jp-fig__title">Forward, a vortex; backward, the boundary: iterate the same formula forward from 0, then go back from that one point</p>
<div class="jp-fig__grid">
<div class="jp-fig__panel"><p class="jp-fig__label">Map for choosing c (click and c changes)</p><canvas id="jp-lab-c" width="300" height="260" aria-label="The Mandelbrot set. The place clicked becomes c"></canvas></div>
<div class="jp-fig__panel"><p class="jp-fig__label">Values iterated forward from 0 (red), and branches going back from one red point (navy to gold). Click the figure to change the red point where going back starts</p><canvas id="jp-lab-1" width="420" height="420" aria-label="The trajectory of the values iterated forward, and the points gone back to from one of them, splitting in two at each stage. The path actually taken is the thick red line"></canvas></div>
</div>
<div class="jp-media" role="group" aria-label="Playback controls"><button type="button" id="jp-lab-reset" class="jp-media__icon" aria-label="From the start" title="From the start"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 5h2.4v14H6zM19 5v14L9 12z"/></svg></button><button type="button" id="jp-lab-play" class="jp-media__play" aria-pressed="false" aria-label="Play" title="Play / pause"><svg class="jp-media__on" viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5v14l11-7z"/></svg><svg class="jp-media__off" viewBox="0 0 24 24" aria-hidden="true"><path d="M7 5h3.6v14H7zM13.4 5H17v14h-3.6z"/></svg></button><button type="button" id="jp-lab-back" class="jp-media__word">Undo one step</button><button type="button" id="jp-lab-step" class="jp-media__word">One step forward</button></div>
<div class="jp-fig__btns"><button type="button" id="jp-lab-deeper">Go back one stage deeper</button><button type="button" id="jp-lab-bg" aria-pressed="false">Lay the commonly seen Julia set picture over it, faintly</button></div>
<p class="jp-fig__readout jp-fig__readout--pre" id="jp-lab-out">The figure is drawn by JavaScript in the page.</p>
<div class="jp-fig__group"><p class="jp-fig__glabel">See with a set c</p>
<div class="jp-fig__btns"><button type="button" data-lc="golden">c turning by the golden angle (137.5°)</button><button type="button" data-lc="-0.1248,0.6152">c turning by 120°</button><button type="button" data-lc="-1,0">c = −1</button><button type="button" data-lc="-0.123,0.745">c = −0.12 + 0.75i</button><button type="button" data-lc="-0.8,0.16">c = −0.8 + 0.16i</button><button type="button" data-lc="0.3,0">c = 0.3 (goes outside)</button></div></div>
<div class="jp-fig__group"><p class="jp-fig__glabel">Change the numbers of steps and stages</p>
<div class="jp-fig__sliders">
<label class="jp-fig__slider"><span>Steps forward (the point where going back starts) <output for="jp-lab-n">100</output></span><input type="range" id="jp-lab-n" min="0" max="200" step="1" value="100"></label>
<label class="jp-fig__slider"><span>Stages back <output for="jp-lab-d">100</output></span><input type="range" id="jp-lab-d" min="0" max="100" step="1" value="100"></label>
</div></div>
<details class="jp-fig__group jp-fig__fold"><summary class="jp-fig__glabel">Choose c yourself</summary>
<p class="jp-fig__glabel">Choose by the angle of turning and the rate of closing in, or by the real part and imaginary part of c. Whichever you move, the other follows.</p>
<div class="jp-fig__sliders">
<label class="jp-fig__slider"><span>Angle turned at each step <output for="jp-lab-deg">137.5°</output></span><input type="range" id="jp-lab-deg" min="0" max="360" step="0.1" value="137.5"></label>
<label class="jp-fig__slider"><span>Rate of closing in at each step <output for="jp-lab-r">0.970</output></span><input type="range" id="jp-lab-r" min="0.5" max="0.995" step="0.005" value="0.97"></label>
<label class="jp-fig__slider"><span>Real part of c <output for="jp-lab-re">−0.378</output></span><input type="range" id="jp-lab-re" min="-2.25" max="0.75" step="0.001" value="-0.378"></label>
<label class="jp-fig__slider"><span>Imaginary part of c <output for="jp-lab-im">0.562</output></span><input type="range" id="jp-lab-im" min="-1.3" max="1.3" step="0.001" value="0.562"></label>
</div></details>
<figcaption>Forward starts from 0, with 100 steps at first and 200 steps at most. When the distance from the origin exceeds 2, it is taken as having gone outside, and stops. Going back starts from one red point (the value of the last step placed; the navy point). Up to 11 stages, both +√ and −√ are followed at every stage; beyond that, each path follows only one of the two, chosen each time. At first it goes back 100 stages. As for the colors, navy is shallow and gold is deep. The thick red line is the single way that follows the values actually passed through going forward (the step before, the step before that, and so on). Calculation by Claude.</figcaption>
</figure>

<details><summary>Check by moving it by hand — move it like this, and it looks like this</summary>

- Set the stages back to 0 and click “Go back one stage deeper” several times: from the navy point, the branches split in two at each stage. The thick red line (the path actually taken) is only one way; the other branches leave the vortex and spread outward, and at about 8 stages the shape of the boundary comes into view.
- Set the stages back to 100 again: at stages deeper than 12, the golden points scatter finely just inside the boundary (the red point where going back started is a point that closes in on the one point, so the points gone back to do not land exactly on the boundary either). It can be seen that the deeper one goes back, the closer one comes to the same boundary, wherever one starts from.
- Lower “Steps forward” to about 12: the value at the 100th step almost overlaps the one point it closes in on, and the path actually taken overlaps that point too and cannot be seen. When the number of steps is lowered, the thick red line is seen as a path that goes back up the vortex toward 0.
- Click another point of the red vortex in the figure, or move “Steps forward”: whichever step's value one goes back from, everything other than the one way of the actual path scatters to the same boundary.
- Click “From the start” and then “Play”: the red points are placed one step at a time, and close in on one place, drawing a vortex. The going back is redrawn each time from the value of the last step.
- “Lay the commonly seen Julia set picture over it, faintly”: you can check that the points of the deep stages overlap the edge of that picture.
- Open the fold “Choose c yourself” and bring the angle of turning near 120° or 90°: the points closing in line up in roughly three or four lines. At the golden angle (137.5°), the lines do not line up, and the points scatter in a way close to the arrangement of sunflower seeds.
- Bring the rate of closing in near 1: closing in becomes slower, the turns of the vortex increase, and the shape of the boundary changes too.
- On the map on the left, click outside the black shape (or “c = 0.3”): the red goes outside, and the branches gone back to scatter like dust that is not in one connected piece.

</details>

### Forward, a vortex; going back, scattered to the boundary

Moving forward, the red points close in little by little while turning around one place. This is the vortex. They close in on one point when `c` is inside the main body of the Mandelbrot set (the large heart shape); with the `c` of this figure, they turn as they close in, so it becomes a vortex (there are also `c`'s, such as `c` = 1/8, that close in without turning).

The points keep closing in, but they do not stop. The one point they close in on is read, tentatively, not as a place of stopping but as a place that remains as a shape without going outside, even under repetition.

Going back, the path splits into two at each stage, and at about 8 stages the points scatter to the boundary, the Julia set. The path actually taken is only one of them.

Though it is the same formula, it takes a completely different shape depending on whether one moves forward or goes back.

### The path the entrepreneur took, and the paths that could have been

Before the figure was drawn, pjdhiro had been picturing a different shape. The rereading from that shape is in Part 5, “[The initial intuition, and the framework rebuilt from it](#jp-intuition)”.

Looking at this figure, pjdhiro raised the following question.

<strong>pjdhiro's question (translated by Claude):</strong> What does the relation between the trajectory of this vortex and the Julia set mean? I want to read that by intuition.

The red iterated forward is the trail of the self in the entrepreneur's brain shifting step by step, and can be read as the one path actually taken. Going back, there are two possible previous values at each stage.

pjdhiro sees the entrepreneur as moving on as if drawing a vortex, and sees that, had they come by a different route, that vortex might have been a trajectory like a Julia set. The branches other than the thick red line may be paths that were not cognized, and they scatter to the boundary, the Julia set.

### Reading it in the words of Love-Driven Development

The reading is not decided as one, so the current readings are lined up.

- Remaining and going far away: in the repetition that adds `c`, remaining without going outside can be matched with a relationship continuing and taking shape, and going far outward with scattering and being cut off.
- Driving source: it is `c` that decides the shape of the boundary. With the same `c`, going back from almost any value closes in on the same boundary (there are exceptions that do not move, as when going back from 0 with `c = 0`).
- Field: the boundary is the place that seems about to go far away and yet does not, and the place where the paths not cognized scatter. In an article in 2025, pjdhiro saw it as “the soil where creation is born”.
- Vortex: the vortex iterated forward may be the vortex that “[Exploring Creation](https://uminomae.github.io/project-design-theory/cs/?lang=en)” places among the five stages, pjdhiro sees. In Part 5, the word vortex is reread by dividing it into the visible shape made by placing the values of `z` (the vortex of the trajectory) and the vortex of the five stages (a dissipative structure) (the [passage on the analogy of the sea](#jp-sea) in Part 5).

<details><summary>More — the commonly seen picture of a Julia set, and other c's (map for choosing c)</summary>

The commonly seen picture of a Julia set can also be seen here. Click `c` on the map on the left, or move the real part and imaginary part of `c` with the sliders below, and the shape that remains with that `c` appears on the right. How the points gather on the boundary when going back can be seen in the figure “Forward, a vortex; backward, the boundary” in the main text.

<figure class="glow-card reader-figure jp-fig" id="jp-paint">
<p class="jp-fig__title">The commonly seen picture of a Julia set: choose one c, try the points of the plane one by one, and color them by whether they go far away</p>
<div class="jp-fig__grid">
<div class="jp-fig__panel"><p class="jp-fig__label">Map for choosing c (the plane of c). Click and c changes</p><canvas id="jp-mand" width="520" height="460" aria-label="The Mandelbrot set. The place clicked becomes c"></canvas></div>
<div class="jp-fig__panel"><p class="jp-fig__label">The shape that remains with that c (the plane of z)</p><canvas id="jp-julia" width="520" height="460" aria-label="The filled Julia set of the chosen c"></canvas></div>
</div>
<div class="jp-fig__btns" role="group" aria-label="Examples of c"><button type="button" data-jc="0,0">c = 0 (circle)</button><button type="button" data-jc="-1,0">c = −1</button><button type="button" data-jc="-0.378,0.562">Golden-angle c</button><button type="button" data-jc="-0.123,0.745">c = −0.12 + 0.75i</button><button type="button" data-jc="-0.8,0.16">c = −0.8 + 0.16i</button><button type="button" data-jc="0.3,0">c = 0.3 (outside the map)</button></div>
<div class="jp-fig__sliders">
<label class="jp-fig__slider"><span>Real part of c <output id="jp-cre-out">−0.800</output></span><input type="range" id="jp-cre" min="-2.25" max="0.75" step="0.001" value="-0.8"></label>
<label class="jp-fig__slider"><span>Imaginary part of c <output id="jp-cim-out">0.160</output></span><input type="range" id="jp-cim" min="-1.3" max="1.3" step="0.001" value="0.16"></label>
</div>
<p class="jp-fig__readout" id="jp-readout">The figure is drawn by JavaScript in the page.</p>
<figcaption>On the left is the set of <code>c</code> (the Mandelbrot set) for which repeating <code>z → z² + c</code> from 0 does not go far away. On the right, for the chosen <code>c</code>, are the points that do not go far away under repetition (dark) and the points that do (the paler, the sooner they go). When <code>c</code> is placed outside the map, the shape is not in one connected piece but breaks into fragments.</figcaption>
</figure>

</details>

<details><summary>Sources</summary>

Sources: J. Milnor (1990) "[Dynamics in One Complex Variable: Introductory Lectures](https://arxiv.org/abs/math/9201272)" (lecture notes of the Institute for Mathematical Sciences at Stony Brook; the revised version of September 1991; checked against the text on arXiv). That repeatedly gathering the points that are sent to a point of the Julia set comes close to every part of the Julia set (Theorem 3.9), and the way of drawing pictures that uses this, are on p.3-6. The values of the figure (c ≈ −0.378 + 0.562i, size of the fixed point 0.485, rotation of 137.5° and factor of 0.970 at each step, maximum size of the values iterated forward 0.725) were calculated by Claude.

</details>

## Are the driving source and the field not separate things?

<!--OPEN-->

What can be checked with the formula goes only as far as this: the shape of the boundary one goes back to is decided for each `c`. From here we go outside the formula. If we see the entrepreneur as making decisions with what pjdhiro wants to call Love as the driving source, that field may be something like a Julia set. With that hypothesis, we approach the question at the head of Part 3.

<a id="jp-idea"></a>pjdhiro sorts out the thread of the question as follows.

<strong>pjdhiro's view (translated by Claude):</strong> The entrepreneur moves on, as if rotating themselves, with what can be cognized and what cannot. In bodily sense, that is driven by something like God, beauty and love. That comes out of a potential like a Julia set. Something like that, maybe.

`c`, which pulls at each step, and the boundary, whose shape that `c` decides, may not be separate things. “Driven by” and “comes out of a potential” in the thread of the question could be read as laid over this relation. The question at the beginning, “Isn't something like a Julia set the potential of God, love and beauty?”, may also be readable from this overlap.

<!--TURN-->We laid the driving `c` and the boundary where the shape comes out over the one thread of the question. Next, we approach this field once more, from the side of beauty.<!--/TURN-->
<!--PART:Part 4|Beauty may be close to the entrepreneur's energy-->

## Entering from the definition of beauty, approaching what drives the entrepreneur

<!--OPEN-->

<a id="jp-four"></a>Two questions remained in Part 3. What does the relation between the vortex iterated forward and the boundary gone back to, the Julia set, mean? What kind of potential was the result of the entrepreneur's action in the first place? pjdhiro set out to approach these two by entering from the definition of beauty. When deciding this, pjdhiro was also looking at where it would lead.

<strong>pjdhiro's view (translated by Claude):</strong> Beauty may be close to the entrepreneur's energy.

This part states this hypothesis. Does beauty not come out of a place where beauty and fearfulness are mixed together? Is the field it comes out of not the same as the field God and love come out of, and does it not have a shape like a Julia set?

If so, does the shape of the field of a project driven by love not also come from there, and does the same shape not appear at every size? If that is so, beauty may be close to the energy that drives the entrepreneur. There are leaps in between.

<details><summary>More — where this hypothesis came from (the five stages of creation, and 30 fields of study)</summary>

Looking at Julia sets, pjdhiro got the idea of the five stages of creation (field, wave, edge, vortex, bundle). Afterward, as theories in 30 fields of study were examined in “[Exploring Creation](https://uminomae.github.io/project-design-theory/cs/?lang=en)”, similar structures came to be found in various fields of study. The hypothesis of this part is an idea that extends from there.

</details>

## Does beauty come out of a place where it is mixed with fearfulness?

<a id="jp-awe"></a><a id="jp-awe-ground"></a>First, where does beauty come from? The entrance was the vortex of a sunflower.

<strong>pjdhiro's hypothesis (translated by Claude):</strong> The golden-ratio vortex of a sunflower feels beautiful. The golden ratio is also one of the definitions of beauty. Its potential is the shape of a Julia set. Depending on who looks, that also feels frightening or ugly. The interpretation is that beauty comes out of a place where beauty, ugliness and fear are mixed together.

The arrangement of sunflower seeds can be drawn with a formula that places them one by one, each turned by the golden angle (about 137.5°) (Vogel's formula, in the fold below). The first `c` of the figure in Part 3 is a value chosen so that the values iterated forward turn by this angle. About the relation between the vortex and the boundary, which remained as a question in Part 3, pjdhiro sees what lies behind the vortex (the potential) as the shape of the Julia set, which comes out when the same formula is followed back.

<figure class="glow-card reader-figure jp-fig" id="jp-golden">
<p class="jp-fig__title">The golden-angle vortex and the arrangement of a sunflower: they turn by the same angle, and only the way the distance changes differs</p>
<div class="jp-fig__grid">
<div class="jp-fig__panel"><p class="jp-fig__label">Vortex: values iterated forward with the golden-angle c (enlarged around the one point they close in on)</p><canvas data-g="2" width="420" height="420" aria-label="A line of points that turns 137.5 degrees and shrinks by a factor of 0.97 at each step"></canvas></div>
<div class="jp-fig__panel"><p class="jp-fig__label">Sunflower: how the seeds are arranged (golden angle, distance √n)</p><canvas data-g="3" width="420" height="420" aria-label="An arrangement of seeds that turns 137.5 degrees for each one and spreads outward"></canvas></div>
</div>
<figcaption>In the figure of the vortex, as the points close in on the one point, the angle turned at each step approaches 137.5° and the rate of shrinking approaches a factor of 0.97 (the first few steps are off). The points farther out are older. In the figure of the sunflower, counting from the center outward, each one turns 137.5° and spreads at distance √n. In real flowers the outer florets are older (the direction of counting is the reverse of the order in which the flower grows), so, as in the figure of the vortex, the outer ones are older, and the angle is the same too. What differs is how the distance changes: in the figure of the vortex it shrinks by a factor of about 0.97 at each step as it closes in, and in the figure of the sunflower it grows in proportion to √n.</figcaption>
</figure>

<details><summary>More — what are the golden ratio and the golden angle?</summary>

The golden ratio is the ratio at which, when a line is divided into a long part and a short part, the ratio of the whole to the long part equals the ratio of the long part to the short part. Its value is (1 + √5) ÷ 2, about 1.618. It has long been spoken of as one of the beautiful ratios. The golden angle is the smaller of the two angles when the 360° of a full circle is divided by the golden ratio: 360° ÷ 1.618², about 137.5°.

</details>

<details><summary>More — the formula that draws the arrangement of a sunflower (Vogel's formula)</summary>

The arrangement of the florets (seeds) on the head of a sunflower has been drawn with Vogel's formula. It places the n-th floret counted from the center outward in the direction n × 137.5°, at a distance from the center proportional to √n. A book of research on drawing the forms of plants by calculation writes that this way of numbering is the reverse of the actual age of the florets. That is, the outer florets are older.

Sources: Prusinkiewicz & Lindenmayer (1990) [*The Algorithmic Beauty of Plants*](https://algorithmicbotany.org/papers/abop/abop.pdf), Springer (checked against the text; the electronic edition published by the authors' laboratory [University of Calgary]; Chapter 4, pp.100–101; Vogel's formula 4.1, and that the numbering is the reverse of the age of the florets).

</details>

In front of temples, churches and works of art, one sometimes feels awe even though they are beautiful. pjdhiro speaks of the impression on seeing the shape of a Julia set as follows.

<strong>pjdhiro's experience (translated by Claude):</strong> The impression I feel when I see the shape of a Julia set, something like beauty, fear, ominousness, is close to the image I felt when I saw things like Christian paintings. From this similarity in my own sense, it could also be called something I want to call God, something like awe, a being one can rely on and yet a being one fears. This is the foothold.

Reading the passage where the 18th-century thinker Burke wrote that, before the power of God, people rejoice, if they do, with trembling, pjdhiro said the following.

<strong>pjdhiro's experience (translated by Claude):</strong> I think the expression for when one feels this in the body might be close to splitting. An intense regression comes out in the body. For example, fear of heights, or chills.

<details><summary>More — what is splitting? (Klein)</summary>

Splitting here is what the psychoanalyst Klein calls splitting. It is a movement of the mind that holds one and the same person divided into a good side and a bad side, so that from one person a reliable image and a frightening image come out as a pair.

</details>

<details><summary>Prior research — writings that saw beauty and fearfulness within one experience</summary>

- Rilke, *Duino Elegies* (1923): beauty is nothing but the beginning of the terrible ([transcription at Zeno.org](http://www.zeno.org/Literatur/M/Rilke,+Rainer+Maria/Gedichte/Duineser+Elegien/Die+erste+Elegie))
- Burke, *A Philosophical Enquiry into the Origin of Our Ideas of the Sublime and Beautiful* (1757): beauty comes from qualities that cause love, and the sublime from what is terrible. Before the power of God, people rejoice, if they do, with trembling ([scan of the first edition](https://archive.org/details/enqphilosophical00burkrich); [scan of the text after its enlargement](https://archive.org/details/harvardclassicso0024char))
- Otto, *The Idea of the Holy* (1917): the experience of the holy is a harmony of contrasts, between a dread that makes one draw back and a fascination that attracts ([scan of the 13th edition](https://archive.org/details/dasheiligeuberda00otto); [scan of the English translation](https://archive.org/details/ideaofholyinquir0000otto_k1y1))
- Ishizu and Zeki (2014): when the results of an experiment on the sublime are compared with earlier experiments on beauty, separate brain systems seem to be involved in the sublime and in beauty. At the same time, photographs felt to be sublime can be felt as beautiful or as ugly ([paper](https://doi.org/10.3389/fnhum.2014.00891))
- Klein (1946): splitting is a defense against anxiety, and idealization comes out as a pair with the fear of persecution ([PEP-Web record](https://pep-web.org/browse/document/IJP.027.0099A))
- Carhart-Harris et al. (2014): the hypothesis that regressed states of cognition, such as the psychedelic state and dreams, may be at the boundary between order and disorder (criticality). That archetypal themes rise to consciousness in dreams, psychosis and altered states of consciousness is introduced by citing Jung ([paper](https://doi.org/10.3389/fnhum.2014.00020))
- Research in which the beauty of mathematical formulas works in the same place in the brain as the beauty of pictures and music is seen in the reader “[What Is Beauty?](beauty-en.html#bt-euler)”.

All of these were checked against the text. In the Japanese original of this page, the translations are by Claude.

</details>

## Is a shape resembling a Julia set the field that God, love and beauty come out of?

<a id="jp-form"></a>If beauty comes out mixed with fearfulness, what shape does the place it comes out of have? We go looking in nature for shapes that resemble a Julia set.

<strong>pjdhiro's hypothesis (translated by Claude):</strong> It would be good to look for things that resemble the shape of a Julia set and list them. Landforms, plants, chemical reactions, cells and so on. In fact, what gets listed is the shapes in the natural world that have no judgment of good or evil.

None of the shapes named is a shape that someone made by judging good and bad. The shape of a Julia set, too, appears without good or bad, at the boundary of the place that remains without going outside when the formula is repeated.

<p class="reader-lead"><span class="reader-lead__label">Under construction</span>The part that lists shapes in nature resembling a Julia set has not been written yet.</p>

<a id="jp-potential"></a>The talk of shapes moves on to God and love. pjdhiro had been looking at the makeup of the mind that comes to feel a being called God from Jung's archetypes (types of images that arise in common in the minds of many people). Following on from that, the hypothesis came together as follows.

<strong>pjdhiro's hypothesis (translated by Claude):</strong> Something like a Julia set is a field of potential like God or love, and from there images like archetypes arise, and things called beauty are born. They are the same in the sense that one's heart is drawn to them.

The core of the hypothesis is that God, love and beauty are the same in that they all attract the heart, and that the field from which what attracts comes out may have a shape like a Julia set.

This page has provisionally placed `c` as the gravity of what pjdhiro wants to call Love, which pulls by the same amount at each step. The expression “attract the heart” looks as if it points in the same direction as this working of `c`. It can be read this way: where one has been attracted, if an image arises it is called an archetype, and if the heart is moved it is called beauty.

<details><summary>Prior research — writings on what attracts, and on the shape of its field</summary>

- Sacco, Marks-Tarlow and Beitman (2024): the beauty of the Mandelbrot set lies at its boundary, and its spanning of the real and the imaginary numbers complements Jung's idea of the conscious and the unconscious ([paper](https://doi.org/10.32388/JK522A.2))
- Marks-Tarlow (2010): fractals occupy the boundary, and divide and connect at the same time. Winnicott's potential space can be modeled by fractal boundaries ([paper](https://www.museumofplay.org/app/uploads/2022/01/3-1-article-fractal-self-at-play.pdf))
- L. Kauffman (2005): the form that repetition arrives at (a fixed point) is a token of repeated involvement in which the observer and the world are not separated ([paper](https://doi.org/10.1108/03684920510575780); [PDF on the author's university page](http://homepages.math.uic.edu/~kauffman/Eigen.pdf))
- Aristotle, *Metaphysics*, Book Λ, Chapter 7: the first mover, without moving, produces motion by being loved ([English translation at MIT](http://classics.mit.edu/Aristotle/metaphysics.12.xii.html))
- Whitehead, *Process and Reality* (1929): God is the “lure for feeling”, and, seen in the primordial aspect, is the unlimited conceptual realization of the absolute wealth of potentiality ([scan](https://archive.org/details/processrealityes00whit_1))

All of these were checked against the text. In the Japanese original of this page, the translations are by Claude.

</details>

## If beauty, God and love are the same, what is the shape of a project's field?

<a id="jp-source"></a>If God, love and beauty come out of one field that attracts the heart, how does this connect with the field of a project?

<strong>pjdhiro's hypothesis (translated by Claude):</strong> If beauty, God and love point to the same thing, and if a project is what is driven by love, then the shape of its field is born from the Julia set, which is the potential of beauty. It is a hypothesis with quite a leap in it, though.

Love-Driven Development places what moves a project (the driving source) as what pjdhiro wants to call Love. The previous chapter placed God, love and beauty as the same in that they can all attract the heart. Here, two “if”s are stacked on that, to connect it to the shape of a project's field.

The part “if beauty, God and love are the same” also has footholds in the classics: classics that laid the three under one name, classics that tied love and beauty to begetting, and philosophers who wrote of love as a vortex or a circular movement.

<details><summary>Prior research — classics that laid beauty, God and love in one, and tied them to begetting and to vortices</summary>

- Pseudo-Dionysius, *The Divine Names*, Chapter 4 (around the end of the 5th to the 6th century): calls God by the names Good, Beauty and Love. Beauty is called “beauty” because it calls all things to itself, and all things are moved by longing for the beautiful and the good ([scan of Rolt's translation, 1920](https://archive.org/details/dionysiusareopag00dion); section 7 p.95, section 10 pp.99–102; not checked against the Greek original)
- Plato, *Symposium*: what lovers aim at is begetting in beauty. One who looks at beautiful things in their order suddenly sees, at the end, beauty itself ([Jowett's translation](http://classics.mit.edu/Plato/symposium.html); the passage of Diotima's speech)
- Empedocles (5th century BCE): when Love has reached the center of the vortex, all things come together and become one ([Burnet's English translation](https://en.wikisource.org/wiki/Early_Greek_Philosophy/Empedokles_of_Akragas); fragment 35, p.211)
- Peirce, “Evolutionary Love” (1893): the movement of love is circular; pushing what it has created out into independence and drawing it into harmony are within one impulse ([the original with a facing Japanese translation](../translations/peirce-evolutionary-love-ja.html); p.177; the reader “[Peirce's creative love and abduction, connected to what pjdhiro wants to call Love](peirce-love-abduction-en.html#pa-love)”)

What is borrowed is the part that lays the three over one source, the part that ties love and beauty to begetting, and the part that writes of love as a vortex or a circular movement. Seeing the shape of that source as something like a Julia set, and laying it over the vortex of the formula, is this page's hypothesis. All of these were checked against the text. In the Japanese original of this page, the translations are by Claude.

</details>

## If the shape is the same at every size, it appears everywhere

<a id="jp-scale"></a>If the hypotheses so far held in the same shape even when the size is changed, what would happen?

<strong>pjdhiro's hypothesis (translated by Claude):</strong> If that hypothesis were self-similar at every scale, Julia sets would appear everywhere: in the field of the universe, in the background where light is excited, and so on. It is a hypothesis for why creation was reported in 30 domains.

Self-similarity is the property that, when a part is enlarged, the same shape as the whole is seen. The boundary of the Julia set for the golden-angle `c` chosen on this page also goes on showing intricate patterns however much it is enlarged (there are also `c`'s for which no pattern appears when enlarged, like the circle of `c` = 0 and the line segment of `c` = −2).

If the shape of the field of beauty, God and love is the same at every size, the same shape will appear everywhere, from something as large as the universe to the small movements of a person's mind. pjdhiro also sees the entrepreneur, the organization and society as fractal, with the minute psychological elements inside the entrepreneur similar in the same shape. It is a view in which, once something that fits is found at one size, it can be applied to and read at other sizes too.

Within mathematics there are examples in which similar shapes also appear in other formulas. When the calculation that looks for the solutions of a cubic equation by Newton's method is lined up on a map by the number that moves the places of the solutions, copies of the Mandelbrot set appear on that map (Douady and Hubbard, 1985).

However, the reason is not self-similarity under change of size. It is that a part of the repeated formula folds a disc-like region over two-to-one in the same way as `z² + c`. What resembles the hypothesis of this chapter goes only as far as the same shape appearing in another place. Details are on the concept page “[What Is the Julia Set?](julia-set-en.html)”.

In the chapter “[Seeing the formula one step at a time, with numbers on the plane](#jp-sq)”, this page has seen the two-to-one that sends `z` and `−z` to one place. Since copies appearing in other formulas also come from the same two-to-one folding, the two may be connected at one place. This is Claude's reading, not something that has been confirmed.

Close to the part “the same shape at every size” is the view, in the East Asian classics, that the whole enters into the part, and there is also a researcher who tied creation, found everywhere, to the name of God.

<details><summary>Prior research — the form in which the whole enters into the part, and creation found everywhere</summary>

- Fazang, *Essay on the Golden Lion* (華厳金師子章, 7th–8th century): in each single hair there are boundless lions, and these again enter into a single hair. The way they are layered upon layer without end is likened to the jewels of Indra's net ([CBETA page](https://cbetaonline.dila.edu.tw/zh/T45n1880_p0665c23); the text as quoted in the commentary by Jingyuan of the Song [Taishō Tripiṭaka T45 No.1880]; p.665c23–27)
- S. Kauffman, *Reinventing the Sacred* (2008): puts forward the view that God is a name we choose to give to the ceaseless creativity in the natural universe, the biosphere and human culture ([the Edge page “Breaking the Galilean Spell”](https://www.edge.org/conversation/stuart_a_kauffman-breaking-the-galilean-spell); an excerpt of the preface and Chapter 1; the pages of the book were not checked)

What is borrowed is the form in which the whole enters into the part, and the view that applies the name of God to creation found everywhere. Laying these over this chapter's hypothesis, that the same shape appears at every size, is this page's hypothesis. All of these were checked against the text. In the Japanese original of this page, the translations are by Claude.

</details>

## Then love may be so too

<!--OPEN-->

<a id="jp-entrepreneur"></a>Beauty may be close to the entrepreneur's energy. To this hypothesis, placed at the head of the part, pjdhiro adds the following.

<strong>pjdhiro's view (translated by Claude):</strong> Then love may be so too.

If love is close to the entrepreneur's energy, this conclusion connects with the reader “[What I Want to Call Love-Driven Development β](love-driven-dev-en.html)”. Love-Driven Development places what moves people and projects (the driving source) as what pjdhiro wants to call Love, and looks at how projects proceed. The question of this page is an attempt to see the shape of the field that this driving source comes out of as a Julia set.

This page has provisionally placed `c` as the gravity of what pjdhiro wants to call Love, and has seen it as what pulls the self in the entrepreneur's brain at each step (the driving source). The chapter “[c pulls by the same amount at each step](#jp-drift)” touched on pjdhiro's view that in the theory of effectuation, what moves the entrepreneur remains a mystery.

The hypothesis of this part is a view that tries placing, at that mystery, the same thing as beauty, God and love. When an entrepreneur is attracted by something and starts to move, what attracts may be the same as when the heart is drawn to something beautiful. The conclusion can be read that way.

“In bodily sense, that is driven by something like God, beauty and love”, in the thread of the question in the chapter “[Are the driving source and the field not separate things?](#jp-idea)”, can be read as saying this conclusion from the side of the entrepreneur's bodily sense.

<!--TURN-->We approached the question from the side of beauty. Next, we read the same formula once more, from the shape pjdhiro had first pictured.<!--/TURN-->

<!--PART:Part 5|Reading once more, from the initial intuition-->

<!--PARTLEAD-->

<a id="jp-again"></a>Parts 1 to 4 took the path along which the self in the entrepreneur's brain shifts step by step (the vortex) as the walk of the entrepreneur's mind, placed hypotheses, and explored the driving source, the field and beauty. That way of proceeding differed from the shape pjdhiro had first pictured, and pjdhiro had a sense of something being off.

Part 5 reads the same formula `z → z² + c` once more, from that sense. First it places the framework and the conclusion, and then it checks the rows of the framework one by one.

<!--/PARTLEAD-->

## The initial intuition, and the framework rebuilt from it

<!--OPEN-->

<a id="jp-intuition"></a>After seeing the figure in Part 3, “Forward, a vortex; backward, the boundary”, pjdhiro spoke of the shape pictured before the figure was drawn, as follows.

<strong>pjdhiro's view (translated by Claude):</strong> At first I thought it would turn out to be something like convergence, what is left other than the energy that diverged and flew apart. Something like selection and survival. As the root of that, something like this: from a Julia-set-like potential of the energy of ejaculation in sex, one point reaches the egg convergently. I thought that we live toward death while diffusing the energy of the brain called the self, as if it were gushing out. While feeling, barely, as an ego, as if yesterday's self were the same as today's self. While replacing the body's cells and its water, the body that makes up the ego, the nerves of the brain, the signals and all sorts of things, barely keeping the one point called “I”. I think I wanted to describe us as living things that diffuse such energy.

And then pjdhiro adds the following.

<strong>pjdhiro's view (translated by Claude):</strong> I am still keeping that intuition, but this time I went with Claude in a direction that was not that one. I feel it was less my control than that Claude's understanding was that way.

### The framework in one passage, and a table for each place in the formula

From the side of this intuition, the formula was reread by iterating many points forward all at once, and summed up in the framework passage below. Claude wrote it, and pjdhiro answered that it sat right.

<div class="reader-lead" id="jp-spine"><span class="reader-lead__label">The framework in one passage</span>
The energy of the brain called the self is released, at each step, across the whole plane. What goes beyond a circle of a certain radius diverges and does not remain, and what falls inside closes in, turning, on a point it never reaches.

That one point is the Love that cannot be reached and yet attracts, created by the Love that is constant like gravity (<code>c</code>), and it may be an other that cannot be confirmed, like the mother at the far end of the umbilical cord. The path iterated from the origin (0) also heads for that one point.

What can go on remaining, without scattering or shrinking, is only what was on the edge that surrounds that one point; and when there are many possible <code>c</code>'s, their edge points overlap and form a cloud inside the circle of radius 2.

That cloud-like circle may be the “I”. The edge is something <code>c</code> has created, and at the same time a place that goes on being there under repetition and gives birth to <code>z</code>; and from right beside every one of its points, a path leads out that connects to the one point.
</div>

<a id="jp-spine-table"></a>The framework of this passage is lined up for each place in the formula. The middle column is the application to the intuition, placed provisionally. The right column is what is certain in the formula.

<div class="tablefit cols-3">

| Place in the formula | Application to the intuition (provisional) | What is certain in the formula |
|---|---|---|
| `z` (each point of the cloud of starting points) | The selves in the brain. Grains of energy, and possibility | One point on the plane |
| The cloud of starting points | The initial values. The original field. It may be like a field in the true sense, like the field of the universe (in the analogy of the sea, the sea). The image of the energy of ejaculation is an analogy for the root of the intuition, not a name for the cloud of starting points | Scattered initial values. They may be released from anywhere |
| One step `z → z² + c` | Forward, toward death. No going back | Repetition in one direction |
| Going beyond the circle of the radius | Divergence. Energy that does not remain. Selection | Radius 2 is a dividing line that can be used for any `c` of size 2 or less. When points are released evenly over the whole area inside the circle, 84% go beyond it. With this `c`, the points that remain reach, within the calculated range, to about 1.41 from the origin (those beyond 1.47 do not come back) |
| `c` | Within Love, the force that is constant like gravity. What is constant is the way of working, adding the same amount at each step; the value is not fixed to one | Added by the same amount at each step. It decides the position of the one point and the shape of the edge together |
| The one point inside | Within Love, the force that cannot be reached and yet attracts, the force of yearning. Something like the North Star or a black hole. Otherness like the mother at the far end of the umbilical cord; intersubjectivity | A point that does not move, returning to itself in one step (`f(z*) = z*`). Everything inside closes in on it, but almost all of it never reaches it in a finite number of steps |
| The vortex of the trajectory of the points inside | The shape in which what is not I closes in on the other that is never reached (the one point). Not the shape in which the “I” is kept | It shrinks while turning and does not stay around the one point (a point 0.25 from the one point is at 0.0005 after 200 steps) |
| 0 | What it points to is not interpreted yet | The point where `z` and `−z` are folded into one. The path iterated from here always closes in on the one point |
| The edge (the Julia set) | Fluctuation and edge. A place where one may feel God or beauty. On the brink. It is something `c` has created, and also a place that gives birth to `z` (the inverse map) | Decided by `c` alone; the common boundary of the set that scatters and the set that closes in. In one step or in going back, the edge stays the edge |
| The points of the edge | The points that can go on forming the cloud in the circle, without scattering or shrinking. Barely kept, while being replaced | The points are replaced at each step, and without approaching the one point, only the shape called the edge is kept. It surrounds the one point from every direction |
| The inside surrounded by the edge (the filled Julia set) | Another potential. A part of it ends up converging | The set of points that do not scatter under repetition. Its edge is the Julia set. All the points inside close in on the one point, and the points of the edge do not |
| `√` (one stage of going back) | Going back from a point of the edge, the previous `z` is born. The edge is a place that gives birth to `z` (the inverse map). It is separate from the original field (the cloud of starting points) | One stage back gives two, `±√(z − c)`. The points gone back to from a point of the edge are also on the edge, and as the going back is repeated they come as close as one likes to every point of the edge |
| The cloud in the circle (the many possible `c`'s, inside the line of radius 2) | What may be the “I” (the I in the broad sense; the range drawn with one `c` is the I in the narrow sense). The edge points of the many possible parameters (`c`) overlap and form a horizontally long cloud inside the line of radius 2. It is not the trajectory one `z` follows but the overlap of the edges that could have been. Outside the circle is the universe, the whole. It is not fixed to one point, and when confirmed it is fixed to one point (possibly the same structure as the electron cloud in quantum theory) | It does not appear in the figure of one `c`. When many `c`'s that do not diverge are taken and their edges are overlapped, the cloud takes a horizontally long shape, about 2 in the direction of the real axis and about 1.2 in the direction of the imaginary axis. Radius 2 is a line the cloud cannot go beyond, and only two points touch the circle, ±2 for `c = −2` |

</div>

Where in the figure the rows of the table fall is drawn into an overview map. The overview map is a single picture in which the cloud in the circle, the overlap of many `c`'s, is laid semi-transparently under the figure seen with one `c`. The cloud in the circle appears only when many `c`'s are overlapped.

<figure class="glow-card reader-figure jp-fig" id="jp-mapfig">
<p class="jp-fig__title">Overview map: where in the figure the rows of the table fall</p>
<div class="jp-fig__panel"><canvas id="jp-map-cv" width="560" height="560" aria-label="The plane of z → z² + c. A single picture in which the cloud in the circle, the overlap of many c's, is laid semi-transparently under the figure of one c (the golden angle). The pale gray shape is the filled Julia set of the one c, the navy points on its edge are the Julia set, the gray dotted circle is the range the remaining points reach (radius 1.41), the red is the trajectory of z iterated from 0, the golden star is the one point never reached, and the gray diamond is c. The cloud of navy points laid beneath is the overlap of the edges of 400 c's, the cloud in the circle that may be the I, and it fits, in a horizontally long shape, inside the navy dotted circle of radius 2. Only two points, ±2, touch the circle. Beneath it is a pale gray shading, the overlap of the filled Julia sets of the same c's"></canvas></div>
<div class="jp-fig__group"><p class="jp-fig__glabel">See with one c (the golden angle)</p>
<div class="jp-fig__btns" role="group" aria-label="What to show with one c"><button type="button" data-map="all" aria-pressed="true">All</button><button type="button" data-map="star" aria-pressed="false">The point never reached</button><button type="button" data-map="orbit" aria-pressed="false">Trajectory of z (vortex of the trajectory)</button><button type="button" data-map="cloud" aria-pressed="false">Edge (the Julia set)</button><button type="button" data-map="filled" aria-pressed="false">Inside surrounded by the edge (the filled Julia set)</button><button type="button" data-map="c" aria-pressed="false">c</button><button type="button" data-map="reach" aria-pressed="false">Range the remaining points reach</button></div></div>
<div class="jp-fig__group"><p class="jp-fig__glabel">Overlap many c's</p>
<div class="jp-fig__btns" role="group" aria-label="What to show by overlapping many c's"><button type="button" data-map="many" aria-pressed="false">The cloud in the circle that may be the I (edges of many c's)</button><button type="button" data-map="manyfilled" aria-pressed="false">Filled Julia sets of many c's</button></div></div>
<figcaption>The formula is <code>z → z² + c</code>. The <code>c</code> of the figure <b>seen with one c</b> is the golden-angle <code>c</code> (about −0.378 + 0.562i). Click a button, and only that one is shown dark. The golden star is the one point that returns to itself in one step (about −0.358 + 0.328i), the row “The one point inside” of the table. The red is the trajectory of <code>z</code> iterated 300 steps from 0, closing in on the star while turning (the rows “The vortex of the trajectory of the points inside” and “0”). The navy points are points on the edge (the Julia set), the rows “The edge” and “The points of the edge”. They were taken by going back, many times over, from one point to its previous point. The pale gray shape is the inside surrounded by the edge (the filled Julia set), the row “The inside surrounded by the edge”. The dotted circle is the range that the points remaining with this <code>c</code> reach; its radius is the farthest distance (1.41) from the origin to the calculated edge points. The gray diamond is <code>c</code>, and the constant force added at each step is shown with a dotted line, as a direction from 0. The cloud of navy points laid semi-transparently beneath is made by <b>overlapping many c's</b>: the Mandelbrot set (the set of <code>c</code> for which the path iterated from 0 does not scatter) was estimated by not having scattered within 500 steps, 400 <code>c</code>'s were taken from it, and 300 edge points of each were overlapped. This is the row “The cloud in the circle”. The cloud is horizontally long and, within the range of the points taken, reaches only to about 1.2 in the direction of the imaginary axis. In the direction of the real axis it reaches to ±2, the two ends for <code>c = −2</code> (the 400 <code>c</code>'s overlapped in the figure do not include <code>c = −2</code>, so there it reaches to about 1.75). The navy dotted circle has radius 2, the line the cloud cannot go beyond. Only two points, ±2, touch the circle. The pale gray shading beneath it is the overlap of the filled Julia sets of the same 400 <code>c</code>'s, and its darkness is the proportion of the <code>c</code>'s that contain that point. In “All” the two are laid faintly; press a button and only that thing is shown dark. The written labels are the application (provisional) in the framework table. The figure is drawn by JavaScript in the page (calculation by Claude).</figcaption>
</figure>

<div class="reader-lead"><span class="reader-lead__label">Conclusion (provisional)</span>
Read from the side of the initial intuition, the “I” may be what is formed, inside the line of radius 2, as a horizontally long cloud, by the overlap of the edge points of the many possible parameters (<code>c</code>) (the cloud in the circle). Seen with one <code>c</code>, what can go on remaining is the edge points between scattering beyond the circle and shrinking to the one point, and the points keep being replaced.

The one point that the edge surrounds may be the Love that cannot be reached and yet attracts, created by the Love that is constant like gravity (<code>c</code>). To put it in one phrase, in pjdhiro's words, “the being that I feel as I is something of the Julia set that what I want to call Love draws”.
</div>

### Restated in the analogy of the sea

<a id="jp-sea"></a>This framework is written in the analogy of the universe and physics (the field of the universe, a point never reached like the North Star, the electron cloud). pjdhiro sees restating the same framework in the analogy of the sea as closer to themselves.

<strong>pjdhiro's view (translated by Claude):</strong> A vortex is better than the North Star. Because it gives birth to a viewpoint: a vortex may swirl because there is something at the center, but also because there is fluctuation around it. I want to say it is not at the center but in the surroundings. Rather than a cloud between divergence and convergence, a vortex is closer to me.

The analogy of the sea is a way of seeing at the base of pjdhiro's theory, and pjdhiro makes it their basic viewpoint. “[Exploring Creation](https://uminomae.github.io/project-design-theory/cs/?lang=en#model-section)” sees creation in five stages (field, wave, edge, vortex, bundle). 

- The field is a state like a stable sea before waves rise.
- The wave is the situation changing, with differences parting and facing each other.
- The edge is the border where different things meet and collide.
- The vortex is two things coming together as if they were one, even though they can be told apart.
- The bundle is a gathering that remains as a new form, and that in turn becomes the next field.

The five stages look as if they go step by step, and also as if they happen at the same time. It cannot be said outright that they proceed in order, nor that all of them run in parallel.

Let us restate the framework in this way of seeing. The cloud of starting points (the field of the universe) corresponds to the sea. Being released at each step, and dividing into what scatters beyond the circle and what remains, corresponds to waves rising and differences parting.

The edge (the Julia set) is the border where the direction of scattering and the direction of closing in collide. The “I” (the cloud in the circle), restated in the analogy of the sea, may be a vortex that stands up, wound by the fluctuation of the edge.

The card's “cloud between divergence and convergence” is the cloud of points that remain on the edge, not the cloud in the circle. The reading is that what makes the vortex swirl may be not the one point at the center but the fluctuation around it.

What is certain in the formula is that the border of the place where the inside points close in (the place that does not go outside under repetition) is the edge, a gathering of points that neither scatter nor close in on that one point, and that `c` decides both the position of the one point they close in on and the shape of the edge.

Two meanings overlap in the word vortex. One is the visible shape seen in the figure of Part 3, in which the points iterated forward close in on one point while turning (the vortex of the trajectory).

The other is the vortex of the five stages of creation, a form kept while energy comes in and goes out. pjdhiro sees this one as close to what Prigogine called a dissipative structure (“[The course of the research](../cs/reader/research-history-en.html#the-five-stages-as-a-hypothesis)”).

For example, the flame of a candle goes on standing in the same shape only while wax and air come in, and heat, light and the burnt gases go out. The contents keep being replaced, and only the form is kept.

The initial intuition's “while replacing the body's cells and its water … and all sorts of things, barely keeping the one point called ‘I’” looks as if it overlaps with a vortex like this flame. The vortex applied to the “I” is not the vortex of the trajectory but this one.

The three analogies light the same framework from different directions.

<div class="tablefit cols-3">

| Analogy | What it shows | What in the framework it corresponds to |
|---|---|---|
| The universe and physics | The whole, and the point never reached | The universe outside the circle, the one point inside, the cloud in the circle |
| The sea (the five stages of creation) | The vortex that the surrounding fluctuation winds | The sea (field); dividing into what scatters and what remains (wave); the edge; the “I” (vortex) |
| The candle flame (a dissipative structure) | A form kept while energy comes in and goes out | The “I”, which is released and scatters, and is kept while its contents are replaced |

</div>

Parts 1 to 4 read the boundary as the field from which what drives the entrepreneur comes out, and moved on to beauty. Part 5 reads the same boundary as the place of the points that remain between scattering and shrinking and go on forming the cloud in the circle that may be the “I”. These are two readings of the same formula. The four chapters that follow check, one by one, these rows of the table: going beyond the circle, the edge points and the cloud in the circle, the one point inside, and the edge.

<details><summary>More — the initial intuition was a picture of iterating many points forward all at once</summary>

What differs from Parts 1 to 4 is the number of starting points and the direction of iterating. Part 3 made its protagonist the one path iterated forward from the single starting point 0, and the branches going back from there. What the intuition draws looks like a picture of iterating many starting points forward all at once. Most scatter outward and do not remain, and those that remain close in on one point. The direction, too, is not going back (where one came from) but forward (toward death).

This picture is on the side of “the commonly seen picture of a Julia set” in the fold of Part 3. That was the picture that iterates forward from each point of the plane, one by one, and colors them by whether they go far away. Tentatively, it can be read that the center of gravity of the intuition may have been on the side that Parts 1 to 4 set aside.

The cloud of starting points is, in the formula, the scattered initial values. pjdhiro sees it as perhaps “the initial values, or something like a field in the true sense, like the field of the universe”. The image of the energy of ejaculation in the card is an analogy that came out as the root of this intuition, not a name for the cloud of starting points itself.

The placement of `z` also differs from Part 2. The chapter “[The square of z is the multiplication of self and self in the brain](#jp-square)” in Part 2 placed `z` as one point in which two selves overlap (`z = a + b`), and read what comes from the multiplication (`2ab`) as happening within one `z`. The framework table places each point of the cloud of starting points as the selves in the brain, and the points are not multiplied with each other.

</details>
## What goes beyond the circle scatters, and the inside shrinks to one point

<!--OPEN-->

<a id="jp-cast"></a><b>The table row “Going beyond the circle of the radius”: divergence. Energy that does not remain. Selection.</b> In the formula, to diverge means that the distance from the origin goes beyond a circle of a certain radius (here, 2). When points are released uniformly from within the circle of radius 2, about 84% go beyond the circle and scatter, and 16% remain. Those that remain are inside the edge, and all close in on the same one point (points exactly on the edge do neither, but a point released at random almost never lands there).

In the figure below, with the same golden-angle `c` as in Part 3, many points are iterated forward all at once.

<figure class="glow-card reader-figure jp-fig" id="jp-castfig">
<p class="jp-fig__title">Release, and what scatters and what remains: iterate many points forward all at once</p>
<div class="jp-fig__grid jp-fig__grid--cast"><div class="jp-fig__panel"><p class="jp-fig__label">Click the figure to release a cloud of points around that place</p><canvas id="jp-cast-cv" width="520" height="520" aria-label="On the plane of z → z² + c, the circle of radius 2 and the place that remains without going outside (the pale gray shape) are drawn. As the released cloud of points is iterated forward one step at a time, the points that went beyond the circle fade and disappear outward, and the points that remained close in while turning around the one point marked with a white ring"></canvas></div></div>
<div class="jp-media" role="group" aria-label="Playback controls"><button type="button" id="jp-cast-reset" class="jp-media__icon" aria-label="Release the same cloud again" title="Release the same cloud again"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 5h2.4v14H6zM19 5v14L9 12z"/></svg></button><button type="button" id="jp-cast-play" class="jp-media__play" aria-pressed="false" aria-label="Play" title="Play / pause"><svg class="jp-media__on" viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5v14l11-7z"/></svg><svg class="jp-media__off" viewBox="0 0 24 24" aria-hidden="true"><path d="M7 5h3.6v14H7zM13.4 5H17v14h-3.6z"/></svg></button><button type="button" id="jp-cast-step" class="jp-media__word">One step forward</button></div>
<p class="jp-fig__readout jp-fig__readout--pre" id="jp-cast-out">The figure is drawn by JavaScript in the page.</p>
<div class="jp-fig__group"><p class="jp-fig__glabel">Release from a set place</p>
<div class="jp-fig__btns" role="group" aria-label="Where to release"><button type="button" data-cast="fill" aria-pressed="true">Release all over the inside of the circle of radius 2</button><button type="button" data-cast="edge" aria-pressed="false">Release only points on the edge</button><button type="button" data-cast="near" aria-pressed="false">Release from right beside the edge</button><button type="button" data-cast="in" aria-pressed="false">Release from the inside</button><button type="button" data-cast="zero" aria-pressed="false">Release from right beside 0</button></div></div>
<div class="jp-fig__sliders">
<label class="jp-fig__slider"><span>Size of the cloud released by a click (radius) <output for="jp-cast-r">0.080</output></span><input type="range" id="jp-cast-r" min="0.005" max="0.4" step="0.005" value="0.08"></label>
</div>
<figcaption>The formula is the same as in Part 3, <code>z → z² + c</code>, and <code>c</code> is the golden-angle <code>c</code> (about −0.378 + 0.562i). The circle of thin line has radius 2; points beyond it are taken as “scattered” and flow outward while fading (radius 2 is a dividing line that can be used for any <code>c</code> of size 2 or less). The pale gray shape is the place that does not go beyond radius 2 under repetition (the filled Julia set), and its edge is the Julia set. Gold is the points that remain, and red is those among them that have come within 0.01 of the one point (the white ring). The points on the edge are points very close to the edge, taken by going back 60 stages from 1 (1 itself is not on the edge, and scatters in 4 steps). Because the rounding errors of the calculation also grow at each step near the edge, they start to come off after 40 steps. In the formula, the points of the edge go on staying on the edge. Calculation by Claude.</figcaption>
</figure>

Which ones remain is decided not by whether the starting point is good or bad but by whether it was inside the shape `c` had decided beforehand. The place where what remains and what does not remain divide, with no judgment of good or evil, may be close to the word selection.

<details><summary>More — the one point that what remains closes in on, and the momentum of what scatters</summary>

Those that remain, wherever they came from, close in while turning around the same one point (about −0.358 + 0.328i), and as they approach the point, they come to turn by almost 137.5° at each step and to close in by a factor of almost 0.97. This one point is the point that returns to itself in one step (the fixed point), and is decided by `c` alone: `z* = (1 − √(1 − 4c)) / 2`. Near the one point, the way of turning and the way of closing in at each step are also decided by `c`, and the golden-angle `c` is a value chosen so that they become 137.5° and a factor of 0.97. The points keep closing in, but almost none of them arrives at the one point and stops in a finite number of steps (there are also exceptions, such as `−z*`, which arrives in one step).

Radius 2 is used as the yardstick for whether a point scatters because, if the size of `c` is 2 or less, whatever goes beyond 2 does not come back, for any `c` (Claude's estimate; in the fold of the chapter “[Only what was on the edge can remain as a cloud in the circle](#jp-cloud)”). Radius 2 is also a dividing line for drawing pictures. The points that remain with one `c` reach only farther inside than that. With the golden-angle `c`, the calculated edge points are within about 1.41 of the origin, and those beyond 1.47 no longer come back.

The momentum of what scatters outward can be measured, in mathematics, by a quantity called Green's function. It is exactly 0 on the place that does not go far away under repetition (the filled Julia set), and at outside points it doubles at each step. What scatters goes on scattering while accelerating.

Sources: J. Milnor (1990) "[Dynamics in One Complex Variable: Introductory Lectures](https://arxiv.org/abs/math/9201272)" (checked against the text on arXiv). That Green's function is 0 on the filled Julia set, and that it is multiplied by the degree (here 2) at each step, are in Lemma 17.1 of §17 and the definition before it (p.17-1). The proportions, the position of the one point, the numbers for the way of turning and of closing in, and 1.41 and 1.46 were calculated by Claude (1.41 is the farthest distance of the edge points from the origin; 1.46 is the size at the border where `|z|² − |c| > |z|` begins to hold, more precisely 1.463).

</details>

<details><summary>More — how pjdhiro, looking at the figure, matched it with three things</summary>

Partway through the work, looking at the figure in which released points scatter and remain, pjdhiro tried matching it with three things as follows. The three rows of the framework, the one point, the edge and the cloud in the circle, grew from here.

<strong>pjdhiro's view (translated by Claude):</strong> The one point they close in on, I might feel as the pull of Love. The boundary, the Julia set, I might feel as field, fluctuation and edge, and feel God or beauty there. Not the one point, but the circle of the range drawn with a radius as the synthesis of many points, may be me.

</details>

## Only what was on the edge can remain as a cloud in the circle

<!--OPEN-->

<a id="jp-cloud"></a><b>The table rows “The points of the edge” and “The cloud in the circle”: the cloud in the circle may be the “I”, and only the points of the edge can go on forming that cloud.</b> What is certain in the formula is that, because a point on the edge (the Julia set) is mapped in one step to a point on the edge, it neither scatters nor shrinks to the one point, and goes on being on the edge. Most points move along the edge at each step (there are also points that do not move, and points that go round the same places), and even as the points are replaced, the shape called the edge is kept.

pjdhiro speaks of the circle in this row as follows.

<strong>pjdhiro's view (translated by Claude):</strong> Divergence refers to having gone beyond the circle of the range of a certain radius. Only what was on the edge of the Julia set can compose the range of that circle like a cloud. That is what I mean.

This can be checked with “Release only points on the edge” in the figure. The points that were outside go beyond the circle and scatter, and the points that were inside shrink to the one point, so only the points that were on the edge go on remaining. The initial intuition's “while replacing the body's cells and its water … and all sorts of things, barely keeping the one point called ‘I’” looks as if it overlaps with this property, in which the shape called the edge is kept while the points are replaced.

### The cloud in the circle appears because there are many c's

In the figure of one `c`, the cloud in the circle does not appear. The points that remain with one `c` without closing in on the one point are on the edge of that `c`, and with the golden-angle `c` they reach, within the calculated range, only to about 1.41 from the origin. When `c` changes, both the shape of the edge and the position of the one point the edge surrounds change.

“The cloud in the circle that may be the I (edges of many c's)” in the overview map takes 400 `c`'s that did not diverge within 500 steps and overlaps their edges. The points of the edges form a horizontally long cloud inside the line of radius 2.

The cloud reaches at most 2 in the direction of the real axis (about 1.75 among the points taken here), 1.3 to 1.4 in the direction of 45°, and about 1.2 in the direction of the imaginary axis, and does not fill the circle of radius 2. Only two points touch the circle: the two ends, ±2, of the edge of `c = −2` (the line segment from −2 to 2).

Radius 2 is not the shape of the cloud but the line the cloud cannot go beyond. The cloud is dense at around 0.75 to 1.25 from the origin, and thin in the middle and on the outside.

With the formula that does not add `c`, `z → z²` (`c = 0`), all points closer to the origin than 1 close in on 0, and all points farther than 1 scatter. Only the points on the circle of radius 1 go on remaining; they stay at size 1 and turn, their angle doubling at each step. The edge is a single circle with neither intricacy nor shading, and does not become a cloud.

After also looking at the cloud in the circle with the tools used to study living things and nerves (the detours below), while talking about what `c` might correspond to, pjdhiro said the following.

<strong>pjdhiro's view (translated by Claude):</strong> It could also be called a reason for the creation of life. Without c, the I of the circle of radius 2, like a cloud of probability, couldn't be filled up, could it. Also the cause for becoming an I other than what diverged. Rather than the driving source of life, it seems to me like a constraint by which it ends up becoming life.

In the formula, too, which points remain without scattering was decided, before any good or bad of the starting point, by whether they were inside the shape `c` had decided (the chapter “[What goes beyond the circle scatters, and the inside shrinks to one point](#jp-cast)”). `c` may be readable as working less as a force that pushes the “I” from outside than as a condition that decides beforehand the shape of what remains without scattering.

### The range one c reaches, and where the cloud reaches

On learning that the range reached by the points that remain with one `c` (1.41) and the place reached by the cloud of the overlapped edges of many `c`'s (2) are different sizes, pjdhiro said the following.

<strong>pjdhiro's view (translated by Claude):</strong> It struck me as a vagueness of outline that could be put as 1.41 being the I in the narrow sense and 2 the I in the broad sense. I think it is hard to draw a clear-cut line between divergence and convergence. … Less quantum theory than something probabilistic, I suppose.

With one `c`, which points scatter and which remain is decided by the starting point. The boundary is clear-cut, but it is finely intricate without end.

When many `c`'s are taken, whether a point at a certain place remains without scattering changes with `c`. The darkness in “Filled Julia sets of many c's” in the overview map is the proportion in which the point at that place remains without scattering when `c` is taken uniformly. Near the origin it almost always remains, and the farther out, the harder it is to remain.

This is the darkness of the inside surrounded by the edge (another potential, in the table row “The inside surrounded by the edge”). The shading of the cloud in the circle is separate from that: it is the density with which the edge points of the possible `c`'s overlap at that place.

It is dense at around 0.75 to 1.25 from the origin, and thin in the middle and on the outside. The probability pjdhiro speaks of may be readable as this one, the overlap of the edges that could have been.

<details><summary>More — the numbers when many c's are overlapped, and radius 2</summary>

For `c`, the Mandelbrot set (the set of `c` for which the path iterated from 0 does not scatter) was estimated by not having scattered within 500 steps, and 400 were taken from it so that equal areas contain equal numbers. A few `c`'s that would scatter if iterated longer may be mixed in. When 300 edge points of each are taken and overlapped, the `c`'s whose edge reaches beyond 1.5 from the origin are 48 of the 400, one goes beyond 1.75, and none reaches 2. What reaches 2 is only the two ends, ±2, of the edge for `c = −2` (the line segment from −2 to 2 on the real axis).

When, instead of the edge, the sets that include the inside surrounded by the edge (the filled Julia sets) are overlapped for the same 400 `c`'s, the middle is dark and it becomes paler toward the outside. The proportion of `c`'s that contain a point is 94% up to 0.5 from the origin, 13% at 1 to 1.25, and 0.04% at 1.5 to 1.75. “Filled Julia sets of many c's” in the overview map is this darkness. Both fit inside the circle of radius 2.

Radius 2 has two faces. One is a dividing line for drawing pictures. The commonly seen picture of a Julia set iterates points forward and colors them as scattered once they leave a sufficiently large circle (lecture notes, Appendix G, p.G-1). The other is the estimate that, if the size of `c` is 2 or less, whatever goes beyond 2 from the origin does not come back, for any `c`. If `|z| > 2` and `|c| ≤ 2`, then `|z² + c| ≥ |z|² − |c| ≥ |z|² − |z| = |z|(|z| − 1)`, and at each step the point goes farther away by a factor of at least `|z| − 1` (which is larger than 1) (calculation by Claude; an estimate of the same form is in the proof of Lemma 8.7 of the lecture notes, p.8-8). So the points that remain, for the many `c`'s, do not go outside the line of radius 2. Only two points, ±2, touch the line. If `|z| = 2`, then `|z² + c| ≥ 4 − |c| ≥ 2`, and equality holds only when `|c| = 2` and in the direction `c = −z²`. Within the Mandelbrot set, only `c = −2` has `|c| = 2` (calculation by Claude).

Sources: J. Milnor (1990) "[Dynamics in One Complex Variable: Introductory Lectures](https://arxiv.org/abs/math/9201272)" (checked against the text on arXiv). The way of drawing is in Appendix G (p.G-1). The numbers were calculated by Claude (the way of taking `c` and the way of taking points are the same as in the overview map).

</details>

<details><summary>More — the field of values of Love, and the connected I</summary>

The chapter “[c pulls by the same amount at each step](#jp-drift)” in Part 2 placed the value of `c` as not being fixed to one, and the whole of the map of `c` (the Mandelbrot set) as the field of values that what pjdhiro wants to call Love can take. How the edge changes when `c` is changed within that field was checked at three places.

The first is the size of the I in the narrow sense. The farthest distance from the origin that the edge of one `c` reaches differs with each `c`. When 3000 `c`'s are taken from the Mandelbrot set, equal numbers for equal areas, and measured, the smallest is 1, for `c = 0` (the edge is the circle of radius 1), and the largest is 2, for `c = −2` (the edge is the line segment from −2 to 2). The median is 1.32, and eighty percent fall within 1.14 to 1.60. The 1.41 of the golden-angle `c` is one value among these. For `c = −1` it becomes 1.618 (the golden ratio). The outline of the I in the narrow sense may change from 1 to 2 depending on the value of Love.

The second is the breadth of `c` for which the edge can be in one connected piece. If the path iterated from 0 does not scatter, both the edge and the inside including the edge (the filled Julia set) are in one connected piece. If it scatters, both divide into uncountably many fragments (due to Fatou and Julia; Theorem 17.3 of the lecture notes). Since the set of `c` for which the path iterated from 0 does not scatter is the Mandelbrot set, the `c`'s that can keep a connected edge are exactly the Mandelbrot set. Within it, the table row “The one point inside” holds as it stands in the main body (the main cardioid), about 78% of the area (on the rim of the main body, too, there are some that likewise close in on one point, such as `c` = 1/4). In about 13%, the inside points close in while going back and forth between two points, and in most of the rest they go around three or more points. Among the `c`'s on the edge of the Mandelbrot set, there are some, such as `c = i`, that have no inside surrounded by the edge and only the edge is there, and some, such as `c = 1/4`, that have an inside. In the formula, “a connected I is there” and “the value of Love is inside the Mandelbrot set” are the same condition. In about eighty percent of the field of values of Love, the “I” surrounds one other that is never reached, and in the rest it goes around and surrounds several others in turn; it may be readable that way.

The third is when `c` moves at each step. The fold of the chapter “[The “I” of the cloud in the circle may not be limited to entrepreneurs](#jp-general)” checked that, when `c` is moved, points that were on the edge of one `c` cannot stay on the edge. When the iteration is done by taking `c` anew at each step within radius 0.002 around the golden-angle `c`, 1296 of 2000 edge points of the one `c` scatter in 25 steps. By contrast, for 2000 points taken by following the same sequence of `c`'s backward from the edge points at the 25th step (points of the moving edge), 0 scatter and 0 shrink to the one point, and they kept an average distance of 1.04 from the origin. It is the same when `c` is moved as far as radius 0.1. In mathematics too, an edge (a Julia set) is defined for each sequence of `c`'s, and under iteration edge is mapped to edge (Brück 2001). If every `c` has size 1/4 or less, that edge is in one connected piece. Even when `c` moves, the points on the edge that moves along with it keep being mapped to the next edge, so they do not scatter. During the 25 steps calculated, none shrank to the one point either. The “I” may not be keeping a set form, but staying without scattering or shrinking while changing form along with the moving `c`.

Sources: J. Milnor (1990) "[Dynamics in One Complex Variable: Introductory Lectures](https://arxiv.org/abs/math/9201272)" (checked against the text on arXiv). That there are only two cases, the edge and the inside being in one connected piece or dividing into uncountably many fragments, is Theorem 17.3 (p.17-2). R. Brück (2001) "[Geometric properties of Julia sets of the composition of polynomials of the form z² + c_n](https://doi.org/10.2140/pjm.2001.198.347)", *Pacific Journal of Mathematics* 198(2), 347–372 (checked against the text of the [PDF published by MSP](https://msp.org/pjm/2001/198-2/pjm-v198-n2-p06-s.pdf)). The definition of the edge for a sequence of `c`'s is on p.347, that edge is mapped to edge on p.348, and that it is in one connected piece for size 1/4 or less on p.351 (cited there as a result of another paper). The numbers were calculated by Claude. The `c`'s were taken from within the Mandelbrot set, equal numbers for equal areas (3000 for the I in the narrow sense, 20,000 for the division of the inside). The division of the inside was counted by the number of steps, within 64, in which a point returns to where it was, after iterating 4000 steps from 0.

</details>

<details><summary>More — the points of the edge stay on the edge, and the points inside shrink to one point</summary>

A Julia set is mapped to itself in one step, and also returns to itself when going back one stage (it is fully invariant). So the points on the edge stay on the edge even when iterated forward. The edge of the set of points that do not go far away under repetition (the filled Julia set) is the Julia set.

When 4000 points on the edge are iterated forward, during 40 steps the size of the cloud stays at about 1.07 without changing, and not one of them closes in on the one point. A cloud of radius 0.2 on the inside becomes about 0.0003 in size in 200 steps, and does not remain as a cloud.

Sources: J. Milnor (1990) "[Dynamics in One Complex Variable: Introductory Lectures](https://arxiv.org/abs/math/9201272)" (checked against the text on arXiv). That the Julia set is fully invariant is Lemma 3.1 (p.3-1), and that it is the edge of the filled Julia set is Lemma 17.1 (p.17-1). The numbers were calculated by Claude.

</details>

<details><summary>More — the table row “The vortex of the trajectory of the points inside”: the vortex of the trajectory is the shape in which what is not I closes in on one point</summary>

When starting to read from the side of the initial intuition, Claude had applied “the same I while being replaced” to the vortex in which the inside points turn around the one point. pjdhiro said that this gave them a sense of something being off.

In the formula, the inside points do not go on staying around the one point but shrink. A point 0.25 from the one point shrinks while turning, to 0.19 in 10 steps, 0.05 in 50 steps, 0.011 in 100 steps and 0.0005 in 200 steps. The points on the edge go on being at about 0.3 to 1.9 from the one point, and do not close in on it. Most of the points keep jumping irregularly within that range. It is the points of the edge that are kept while being replaced. The vortex of the trajectory inside can perhaps be read as the shape in which what is not I closes in on one point.

Part 3 read the vortex iterated forward as perhaps the vortex that “[Exploring Creation](https://uminomae.github.io/project-design-theory/cs/?lang=en)” places among the five stages. Two readings stand side by side for the same vortex.

</details>

<details><summary>A detour — where the cloud in the circle and quantum theory look similar</summary>

After reading the cloud in the circle as the “I”, pjdhiro said the following.

<strong>pjdhiro's view (translated by Claude):</strong> This cloud-like circle is me, and that is like quantum theory.

Quantum theory is placed here not as grounds but as something that looks similar. Even so, the possibility that they have the same structure is kept. pjdhiro gives the reason as follows.

<strong>pjdhiro's view (translated by Claude):</strong> On two points, that they deal with the same object, the universe, and that they use the tools of mathematics and detected signals, the ways of cutting things out should come to resemble each other.

There are three places that look similar. The quantum theory side is textbook explanation summed up by Claude.

- The electron cloud: an electron in an atom is drawn not as one point going around the nucleus but as a spread (a cloud) of where it is likely to be found. The shape of the cloud is decided by the potential the nucleus makes and by the state of the electron. The cloud in the circle, too, is a spread that neither shrinks to one point nor goes outside the circle of radius 2.
- Where it is is not fixed to one place: a particle in quantum theory is treated, until it is checked, as a spread that cannot be said to be in one place. With the “I” as a cloud, too, it cannot be said which point of the cloud is I.
- When checked, it is fixed to one point: when it is checked, the spread becomes a result at one point. Right beside the edge, the slightest difference decides it as one of the two, scattering or closing in.

</details>

<details><summary>A detour — where the cloud in the circle and living things and nerves look similar</summary>

The points of the edge that form the cloud in the circle are replaced at each step, and only the shape called the edge is kept. Nor do they close in on one point and settle there. With the tools used to study living things and nerves, too, similar shapes have been drawn. Here as well they are placed not as grounds but as the same thing looked at with different tools. Because the sizes of time are completely different, two are lined up separately.

About the replacement of the body's matter (time on the scale of days and weeks), two writers draw a similar shape.

- Schoenheimer (1942) wrote that not only fuel but even the matter of the body's structure is in a steady state of rapid flow. The analogy drawn on is a military regiment. People enter and leave and the faces keep changing, but the size and the makeup of the regiment are kept.
- Thompson (2004) wrote that a living thing is not bound at any moment to its own material makeup, but for the same reason must change, because to stop is death.

This looks as if it faces the same direction as the shape called the edge being kept while the points of the edge are replaced.

About the minute moments of the nerves (time on the scale of milliseconds to seconds), Varela (1999) wrote that in the brain and behavior there is no state of stopping and staying. The system does not stay in one place but is within a movement that “approaches, touches and slips away”, Varela says. Varela rejects models that describe the brain's movement by a place where it closes in on one point and settles. The direction resembles the form of the formula, in which the inside points close in on one point and most points of the edge keep jumping without scattering or shrinking. However, this is about the movement of consciousness at this very moment, and its scale of time differs from that of the “I” of the cloud in the circle.

There are also places that do not look similar. The replacement of the body is supported by a flow in which food comes in and waste goes out. The edge of the formula is only mapped to the edge, both in one step and in going back; there are no points that join the edge from outside and none that leave the edge. The coming and going of matter and energy is not there on the edge of the formula.

Sources: R. Schoenheimer (1942) *The Dynamic State of Body Constituents* (Harvard University Press; [copy at the Wellcome Collection](https://wellcomecollection.org/works/ac5fuk72); the steady state of flow is on p.3, the regiment analogy on pp.64–65). E. Thompson (2004) "Life and mind: From autopoiesis to neurophenomenology" ([doi:10.1023/B:PHEN.0000048936.73339.dd](https://doi.org/10.1023/B:PHEN.0000048936.73339.dd); p.389 of the [copy on the author's site](https://web.archive.org/web/20240507113058/https://evanthompson.me/wp-content/uploads/2012/11/pcs-life-and-mind.pdf)). F. J. Varela (1999) "The Specious Present: A Neurophenomenology of Time Consciousness" (*Naturalizing Phenomenology*, Stanford University Press; §V.3 and §VI.2 of the [HTML version of Varela's laboratory](https://web.archive.org/web/20011107173736/http://www.ccr.jussieu.fr:80/varela/human_consciousness/article02.html)). In the Japanese original of this page, the translations are by Claude.

</details>

## The one point inside may be the Love that cannot be reached and yet attracts

<!--OPEN-->

<a id="jp-star"></a><b>The table rows “The one point inside” and “`c`”: the one point is, within Love, the force that cannot be reached and yet attracts. `c` is, within Love, the force that is constant like gravity.</b> What is certain in the formula is that the position of the one point is decided by `c` alone, and that although everything inside closes in on it, almost all of it never reaches it in a finite number of steps (there are also exceptions, such as `−z*`, which arrives in one step).

These two rows were placed from the following words of pjdhiro.

<strong>pjdhiro's view (translated by Claude):</strong> c is, within Love, the force that is constant like gravity. The one point is, within Love, the force that can't be reached and yet attracts, the force of yearning. It may be something like the North Star, or something like a black hole. The center can't be confirmed. Like the ouroboros, it may be about an otherness that feels as if it were connected from the crown of the head like an umbilical cord, felt when the I that sees and the I that is seen fuse. It may be good to go on interpreting it as intersubjectivity or as the mother.

`c` is what makes the one point, but the one point is not `c` itself. The relation seems to be that the force constant like gravity creates the one point that is never reached.

Restated in the analogy of the sea, this one point may correspond to the eye of a vortex. The eye of a vortex can be likened to a place where it is not that something is there drawing in the water, but where the surrounding flow winds and it looks still. In the formula, too, the one point is where the movement of one step is exactly 0, and no pulling force comes out from there. Every point is moved by the same one step (square, and add `c`).

<details><summary>More — the table row “0”: the path iterated from 0 always closes in on the one point</summary>

One step sends `z` and `−z` to the same place. The point where those two overlap exactly into one (the critical point) is 0, and for the quadratic `z² + c` it is only 0. When there is an attracting point, the set of what closes in on that point (the basin) contains at least one critical point. So the path iterated from 0 closes in on that one point. With the golden-angle `c`, it comes within 0.001 of the one point in 188 steps from 0. The red vortex of Part 3 is this path.

Sources: J. Milnor (1990) "[Dynamics in One Complex Variable: Introductory Lectures](https://arxiv.org/abs/math/9201272)" (checked against the text on arXiv). Theorem 6.6 (p.6-4). The number of 188 steps was calculated by Claude.

</details>

<details><summary>More — the North Star, and the mother at the far end of the umbilical cord</summary>

At first pjdhiro held the interpretation of this one point as: “I don't know the interpretation of closing in on one point. It may be something like a black hole, or it may be a principal point that makes up the I.” The one point is, as its name says, a point that does not move (a fixed point), and has a form close to the North Star.

The analogy of the umbilical cord is one pjdhiro has used in speaking of the stability felt beyond metacognition (“the stability of being connected without confirming”, in “[Love-Driven Development: What I Want to Call Love](ldd-love-en.html#ldd-love-umbilical)”). There pjdhiro also says, “a fetus probably does not recognize that there is a mother in the first place”. It has the same form as “The center can't be confirmed.”

</details>

## The edge is something created, and also a place that gives birth to z

<!--OPEN-->

<a id="jp-field-made"></a><b>The table rows “The edge” and “`√`”: it is something `c` has created, and also a place that gives birth to `z` (the inverse map).</b> What is certain in the formula is that the shape of the edge is decided by `c` alone and is the common boundary of the set that scatters and the set that closes in, and that the edge goes on being the edge both in one step and in going back.

pjdhiro was holding, as undecided, whether the edge is “the field itself, or something the field has created”. Seeing the two faces of what is certain in the formula, pjdhiro chose not one or the other but that both hold at the same time. After that, pjdhiro divided the word field in writing as follows.

<strong>pjdhiro's view (translated by Claude):</strong> The inverse map is the place that gives birth to z. There is another, the original field. This is a point that tends to get confused.

The field face of the edge is the place where the previous `z` is born when one goes back (the inverse map), the place that gives birth to `z`. The original field corresponds to the cloud of starting points (the field of the universe; in the analogy of the sea, the sea).

Right beside every point of the edge, too, there are points that close in on the one point. The “I” on the edge never goes to the one point, and yet wherever it is, a path that connects to the one point leads out from right beside it. Do “cannot be reached and yet attracts” and “connected like an umbilical cord” not both take this form?

<details><summary>More — checking the two faces of the edge with the formula</summary>

<div class="tablefit cols-2">

| Item | Content |
|---|---|
| The face of something created | The shape of the edge is decided by `c` alone. The edge is the boundary of the set that scatters outward, and also the boundary of the set that closes in on the one point inside. `c` creates it as the place where the two directions, scattering and closing in, meet |
| The face of a place that gives birth to `z` | Going back one stage from a point of the edge, two previous `z`'s (`±√(z − c)`) are born, and they too are on the edge. From whichever one point of the edge one goes back, as the going back is repeated, the points born come as close as one likes to every point of the edge. The edge is mapped to the edge in one step, and even as the points are replaced, the place called the edge is there as it is |

</div>

That it is the boundary of the set that scatters outward means that the Julia set is the edge of the filled Julia set. That the boundary of the set that closes in on the one point inside is contained in the Julia set, and further that this boundary is the whole of the Julia set, are written in a theorem and a problem of the lecture notes (the latter is a claim placed in the lecture notes as a problem for the reader to solve). That beside every point of the edge there are points that close in on the one point comes from the latter. That going back from any one point of the edge comes as close as one likes to every point of the edge is also the way the figure in Part 3 draws the edge.

Sources: J. Milnor (1990) "[Dynamics in One Complex Variable: Introductory Lectures](https://arxiv.org/abs/math/9201272)" (checked against the text on arXiv). The edge of the filled Julia set is Lemma 17.1 (p.17-1), that the boundary of a basin is contained in the Julia set is Theorem 3.3 (p.3-4), that the boundary of the whole basin is the whole of the Julia set is Problem 3-2 (p.3-6), full invariance is Lemma 3.1 (p.3-1), and that the points gone back to come close to every point of the edge is Theorem 3.9 (p.3-6).

</details>

<details><summary>A detour — places where two are tied and decided together, and quantum entanglement</summary>

Right beside the edge, the slightest difference decides between scattering and closing in, and at the moment it is decided, the other possibility is gone. pjdhiro saw this as “maybe something like quantum entanglement”. Quantum entanglement is a relation in which, it is said, even when two particles are far apart, checking one also decides the result of the other, for example when the two are measured in the same direction (textbook explanation summed up by Claude). Here too, quantum theory is placed as something that looks similar, and the possibility that they have the same structure is kept.

Looking within the formula for places where two are tied and decided together, two are found. One is the pair `z` and `−z`: because the two are sent to the same place in one step (`f(−z) = f(z)`), their destination is always the same, however far apart they are on the plane. The other is the two branches of going back (`±√`): at the moment it is decided which one the previous value was, the other is gone. Before it is decided, the two are there as a pair, as half-turned copies of the same shape (☯).

These two are the same one step seen from the front and from the back. Iterated forward, the two, `z` and `−z`, are folded into one place; going back, that one opens into two, `+√` and `−√`. The two that are folded and the two that open are the same pair. And the place where this pair overlaps exactly into one is 0, and the path iterated from there heads for the one point that is never reached.

</details>

## The “I” of the cloud in the circle may not be limited to entrepreneurs

<!--OPEN-->

<a id="jp-general"></a><b>The places in the formula applied to the entrepreneur hold for people in general almost as they are. And the cloud in the circle does not appear, to begin with, in the figure of one `c`.</b> The initial intuition that Part 5 reread was an image of a living thing that lives while replacing its cells, water, brain nerves and signals, barely keeping the one point called “I”, and from the beginning it was not limited to entrepreneurs.

After reading the cloud in the circle as the “I”, pjdhiro said they wanted to look into whether this could be widened to people in general, other than entrepreneurs. At that time pjdhiro called the drawing of the “I” of the cloud in the circle “an effort of having seen the ego objectively”, and adds the following about what that means.

<strong>pjdhiro's view (translated by Claude):</strong> To add to what I mean by seeing the I objectively: I meant that I tried to think within the frame of mathematics, to close in on the I by something other than what I felt. That is a bit different from naive experience, this trying to fit it to a Julia set. Though I am steering the hypothesis so that it matches my bodily sense.

The formula of a Julia set is one frame for closing in on the I with a tool different from what is felt. When that frame is applied to a person who is not an entrepreneur, the readings of the places in the formula hardly change.

`z` is the selves in the brain, and `z²` is the multiplication of self and self. `c` is what pjdhiro wants to call Love; the way of working, adding the same amount at each step, is constant, and the value is not fixed to one.

The one point inside is an other that cannot be reached and yet attracts, and the analogy of the mother at the far end of the umbilical cord may be closer to an image of people in general, who are all born from a mother, than to the entrepreneur. The edge and the points of the edge, the cloud of starting points, and scattering beyond the circle were not described in terms that apply only to entrepreneurs either.

### What needs to be reread is what is inside one step

Parts 1 and 2 applied the one step to the repetition of meeting people, noticing and making commitments. For people in general, that one step is widened to the daily repetitions of life, such as living with family, working and learning. The formula, and the way of working in which `c` is added by the same amount at each step, are the same. The nested depth-first search, and doing business means never tiring of it, can be read as forms in which the repetition of that one step appeared, especially visibly, in the scene of the entrepreneur.

### The cloud in the circle does not appear in the figure of one c

The chapter “[c pulls by the same amount at each step](#jp-drift)” in Part 2 placed what is constant as the way of working, adding the same amount at each step, and the value of `c` as not being fixed to one. The cloud in the circle appears only when the edges of many `c`'s are overlapped, and does not appear in the figure of one `c`.

Drawn with one `c`, what comes out in the figure goes only as far as one edge and the range it reaches (1.41 for the golden-angle `c`). The vagueness of outline that pjdhiro put as 1.41 being the I in the narrow sense and 2 the I in the broad sense corresponds to this. The range drawn with one `c` is the I in the narrow sense, and the cloud in the circle, the overlap of the edges of the possible `c`'s, is the I in the broad sense.

The many `c`'s are read as the `c`'s that could have been. The cloud in the circle is not the trajectory one `z` follows but the overlap of the edges that could have been, something like probability or possibility.

<details><summary>More — when c moves, the points of the edge are not kept</summary>

Whether the cloud in the circle could be read as the trajectory that one `z` follows while changing `c` was checked with the formula. When 2000 edge points of the golden-angle `c` (taken by going back to the previous point many times over) are iterated forward, if `c` is not changed, 0 points scatter in 25 steps (because of rounding in the calculation, they start to come off after 40 steps). When `c` is moved on a small circle of radius 0.002 so as to go around once in 200 steps, 1298 scatter in 25 steps and about 20 more after that, and the remaining 682 had all closed in to within 0.05 of the one point by 200 steps. When it was moved with radius 0.03, too, 1244 scattered and the rest closed in on the one point. When `c` is moved this way, points that were on the edge of one `c` could not stay on the edge. This is why the cloud in the circle is read not as a trajectory but as the overlap of the edges that could have been. When the edge itself is moved along with the moving `c`, the points are kept (the fold “More — the field of values of Love, and the connected I” in the chapter “[Only what was on the edge can remain as a cloud in the circle](#jp-cloud)”). The numbers were calculated by Claude.

</details>

### Returned to the side of the driving source

Returned to the side of the driving source, this reading becomes two things. One is that an entrepreneur's business, raising a family and being pulled toward knowledge can all be placed as manifestations of the same one step with different `c`'s. Asking what drives the entrepreneur widens, as it is, into asking what drives people to the projects of life, family and society.

The other is that the “I” that I feel to be driven may not be something that can be drawn only within one person's driving source. If the driving source is looked for only inside one person, the “I” on the side of being driven goes out of sight.

<details><summary>More — lining up theories of the ego and the self as different tools</summary>

About the ego and the self, many theories since long ago have described, each with its own tools, what I feel to be I. In the view that all of them are looking at one side of the same thing, the faces found within the image of the cloud in the circle are lined up. The way of lining them up is this page's doing.

<div class="tablefit cols-2">

| Theory | The face found within the image of the cloud in the circle |
|---|---|
| James's me | Writes that the line between me and mine is hard to draw, and that a person's self is the sum total of what they can call their own. The cloud in the circle, too, when many `c`'s are overlapped, becomes not a clear-cut edge but a shading with dense places and thin places |
| James's identity | Writes that the sense of being the same self (the sense of personal identity) comes from the sense of resemblance and of continuity, and that when these can no longer be felt, the sense of being the same self is also gone. This stands side by side with the shape called the edge being kept even as the points of the edge are replaced |
| The Upanishads and Shankara | Write that the seer of seeing is not seen, and that the thought “I” is also on the side of what is seen. The cloud in the circle is a drawn figure, and the one who sees is not on the plane of the figure |
| Jung's ego and self | Writes that the ego is the center of the field of consciousness, and the self is the subject of the whole, including the unconscious, and encompasses the ego. The cloud in the circle may be drawing a spread on the side of the self rather than the ego |
| Cook-Greuter's ego development | Writes that with each stage the outline of what one identifies with as I widens, and that a later stage is not better than an earlier one. The form resembles the vagueness of outline between 1.41 and 2 |
| Dennett's center of narrative gravity | Writes that the self is an abstraction like a center of gravity, and not a point in the brain. However, it places the self at the center of gravity (the center). The image of the cloud in the circle places at the center (the one point inside) not the “I” but the other that is never reached |

</div>

Placing at the center not the “I” but the other that is never reached is how it looks when viewed with this formula, and is the part that is this page's hypothesis.

</details>

<details><summary>Sources — theories of the ego and the self</summary>

- James, *The Principles of Psychology* (1890), Chapter 10: [Chapter 10 at psychclassics](http://psychclassics.yorku.ca/James/Principles/prin10.htm). The line between me and mine is on p.291, the sum total of what one can call one's own on p.291, and the sense of identity on pp.334–335.
- *Brihadaranyaka Upanishad* 3.4.2 (the seer of seeing is not seen), and Shankara, *Upadeshasahasri*, verse part 15.16 (the thought “I” is also something seen): both checked against the original text at GRETIL ([Upanishad](https://gretil.sub.uni-goettingen.de/gretil/1_sanskr/1_veda/4_upa/brupsb3u.htm); [Shankara](https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/html/sa_zaMkara-upadezasAhasrI.htm)).
- C. G. Jung, *Psychological Types* (trans. H. G. Baynes, 1923), Chapter 11 “Definitions”, “Ego”: [Internet Archive](https://archive.org/details/psychological_types) p.540.
- S. R. Cook-Greuter (2013) *Nine Levels of Increasing Embrace in Ego Development*: [copy of the version that was on the author's site](https://web.archive.org/web/20140928135208/http://www.cook-greuter.com/Cook-Greuter%209%20levels%20paper%20new%201.1%2714%2097p%5B1%5D.pdf). The widening of the outline of identification is on p.16 and p.51, and that a later stage is not better on p.17 and p.87.
- D. C. Dennett (1992) "The Self as a Center of Narrative Gravity": [the author's copy](https://web.archive.org/web/20200818022302id_/https://ase.tufts.edu/cogstud/dennett/papers/selfctr.pdf). That the self is a theorist's fiction (p.3 of the copy), and that looking for it in the brain is a category mistake (p.8 of the copy).

In the Japanese original of this page, the translations are by Claude.

</details>

<!--TURN-->From the side of the initial intuition, we checked the rows of the framework one by one, and widened the “I” of the cloud in the circle to people in general. Next, we place an entrance for having AI think about whether there is a foothold in the talk of prime numbers, where the same complex plane and unit circle appear.<!--/TURN-->
<!--PART:Part 6 (under construction)|Having AI think with the Riemann hypothesis-->

<!--PARTFOLD:Read the unpolished text-->

<!--PARTLEAD-->
<a id="jp-riemann"></a>Up to Part 5, what drives the entrepreneur was read with only the formula of a Julia set. Part 6 is an entrance that compares the waves of the prime numbers with the waves of a Julia set, and tries applying them to the reading of what drives the entrepreneur. For the rest, the idea is to have AI think about it.
<!--/PARTLEAD-->

## If it is related to the prime numbers, could it be a foothold?

<!--OPEN-->

<p class="reader-lead"><span class="reader-lead__label">Under construction</span>This part is an entrance for widening the thinking. All the matches in the tables are placed provisionally.</p>

pjdhiro felt that one stage of going back through a Julia set (`√`) and the real part 1/2 of the Riemann hypothesis seem to be related. Both are about the complex plane, something like the unit circle appears in both, and 1 becomes a special point (when the line of real part 1/2 is mapped, it becomes the unit circle with only 1 missing; the Julia set of `c = 0` is the unit circle, and contains 1). What arose from there is the following question.

<strong>pjdhiro's question (translated by Claude):</strong> If it is related to the prime numbers, could it be a foothold?

We compare the two by the properties of waves, and try applying them to this page's reading of the driving source. First, three clues are placed.

- **What the Riemann hypothesis is trying to do**: to say exactly how far the prime numbers are lined up away from the average. In 1859 Riemann obtained a formula that expresses the number of primes up to a given number by the zeros of the zeta function. The Riemann hypothesis is the conjecture that the real parts of the zeros (those that are not trivial) are all 1/2. Its being correct is the same as the deviation of the number of primes from the average (`Li(x)`) staying within a size of about `√x` multiplied by `log x`.
- **Complex numbers**: at a zero whose real part is 1/2, `ρ = 1/2 + iγ`, it can be divided as `x^ρ = √x · x^{iγ}`. `√x` is the size, and `x^{iγ}` is the part that turns while staying at size 1.
- **The unit circle and stereographic projection**: when the vertical line of real part 1/2 is mapped by `t = s/(s − 1)`, it becomes the unit circle with only 1 removed. Taking one point out of a circle and opening it into a line has the same form as stereographic projection. pjdhiro once likened the fact that, in the stereographic projection of quaternions, only the one point where the light is placed is not projected, to “a light cannot shine on itself” (the article “[Dialogue: dividing the indivisible universe and merging it — the nothing at the center, and the Bon dance](https://uminomae.github.io/pjdhiro/2025-05-14-dimension/)” (in Japanese)).

The three clues also appear at the same places within the formula of this page. `√` is the power 1/2, and the real part 1/2 of the zeros appears in the size of the waves, `√x`. One stage of going back through a Julia set also subtracts `c` and then takes `√`.

If `c = 0`, starting from anything other than 0 and repeating the going back, the size closes in on 1 and the points gather on the unit circle. With the `c` of this page, going back makes the shape of the edge (the Julia set) appear (the chapter “[Following the Julia set backward](#jp-back)”), and that edge, seen from outside, is a mapping of the unit circle.

<details><summary>Sources</summary>

Sources: E. Bombieri "[Problems of the Millennium: the Riemann Hypothesis](https://www.claymath.org/wp-content/uploads/2022/05/riemann.pdf)" (the Clay Mathematics Institute's description of the problem; checked against the text). The statement of the Riemann hypothesis is on p.1, and its equivalence with the deviation in the number of primes on p.4. That the edge becomes a mapping of the unit circle is Theorem 17.3 (p.17-2) and Corollary 17.4 and Theorem 17.5 (p.17-3) of J. Milnor (1990) "[Dynamics in One Complex Variable: Introductory Lectures](https://arxiv.org/abs/math/9201272)". The mapping by `t = s/(s − 1)` was calculated by Claude.

</details>

## The waves of the prime numbers, and the waves of a Julia set

<!--OPEN-->

<a id="jp-waves"></a>In both there are waves that turn. On the side of the prime numbers, each zero of the zeta function adds one wave to the way the primes line up. On the side of the Julia set, `z` turns at each step.

The two waves are lined up property by property. In both columns, each cell is something certain in the formula (for the primes column, if the Riemann hypothesis is correct; the spacing of the zeros in the row “How the rule is seen” is a conjecture separate from the Riemann hypothesis, and not yet proved). The way the rows are lined up is a matching made to compare the two.

<div class="tablefit cols-3">

| Property of the waves | The waves of the prime numbers | The waves of a Julia set (the `c` of this page) |
|---|---|---|
| What turns | For each zero `1/2 + iγ`, `x^{iγ}` turns | `z` turns at each step. Near the one point, by about 137.5° (the golden angle) each time |
| The size of the waves | The strength of each wave differs with each zero, but all grow by the same yardstick, `√x`, and the part `x^{iγ}` turns while staying at size 1. Measured by the yardstick `√x`, there are no waves that vanish and none that swell | It divides into three by place. Outside the circle they swell and scatter, near the one point they shrink by a factor of 0.97 each time, and only on the edge (the Julia set) is the momentum of scattering outward still 0, with neither scattering nor shrinking |
| Outside the circle | Not there from the beginning. If the Riemann hypothesis fails (if there is a zero whose real part is not 1/2), the deviation no longer stays within the width of about `√x` multiplied by `log x`. Bombieri writes that the distribution of the primes would be greatly disturbed | It is there. But under repetition it is carried outward and does not remain |
| How the swaying remains | The deviation from the average keeps swaying in both directions, and does not vanish | The points on the edge do not approach the one point, and many keep jumping irregularly (there are also points that do not move, and points that go round the same places) |
| How the rule is seen | The way the spacings between the zeros are correlated is conjectured to match that of the eigenvalues of random matrices | The jumping on the edge becomes, in the angle seen from outside, merely a doubling of the angle at each step |

</div>

Lined up, the difference between the two becomes clear. If the Riemann hypothesis is correct, the prime numbers can be read as a system in which all the waves are on the edge. A Julia set is a system in which the edge is thin and almost all points scatter or shrink. With the `c` of this page, when points were released evenly over the inside of the circle of radius 2, 84% scattered (the chapter “[What goes beyond the circle scatters, and the inside shrinks to one point](#jp-cast)”).

Within Julia sets, there is also a place closest to the waves of the prime numbers. The `c` of this page was a value that turns by about 137.5° (the golden angle) around the one point and closes in by a factor of 0.97 each time.

When this 0.97 is made 1 (`c` is roughly −0.391 + 0.587i), the points near the one point neither close in nor scatter, and keep turning around the one point.

This is an example of the theorem that, when the angle of rotation is “hard to divide evenly”, like the golden ratio, a disc that simply keeps turning (a Siegel disc) forms around the one point. However, this is only when the factor at each step is exactly 1; if it is off even slightly, the points near the one point change to either closing in or moving away.

Even when the factor is 1, for some angles no disc forms (`c = 1/4` and others). The waves of the prime numbers differ in that none of the waves, it is conjectured, is off.

<details><summary>Sources</summary>

E. Bombieri "[Problems of the Millennium: the Riemann Hypothesis](https://www.claymath.org/wp-content/uploads/2022/05/riemann.pdf)" (checked against the text). That the deviation keeps swaying in both directions, and that the distribution of the primes would be greatly disturbed if there were a zero off the line, are on p.4; the conjecture that the correlation of the spacings between the zeros matches that of the eigenvalues of random matrices (in the limit of large matrices) is on p.9. J. Milnor (1990) "[Dynamics in One Complex Variable: Introductory Lectures](https://arxiv.org/abs/math/9201272)" (checked against the text). That the momentum of scattering outward is 0 on the edge (Green's function is 0) is in §17 (p.17-1), that it becomes a doubling movement in the angle seen from outside is Corollary 17.4 and Theorem 17.5 (p.17-3), and the disc that keeps turning is in §8 (pp.8-2 to 8-4). The `c` with 0.97 made 1, and the distance at which the points stay (points placed 0.25 from the one point stayed at about 0.2 to 0.43 from it for 200,000 steps; the width changes with the direction in which they are placed), were calculated by Claude.

</details>

## Reading the two waves from the side of the driving source

<!--OPEN-->

<a id="jp-waves-drive"></a>This page has read `c` as the constant force of what pjdhiro wants to call Love, the one point never reached that `c` makes as the Love that attracts with yearning, and the horizontally long cloud that the edges of the many possible `c`'s form, overlapping, inside the line of radius 2 as the “I” (Part 5). Lining up the waves of the prime numbers may add one more way of seeing to that reading. The middle column is the reading of Part 5, and the right column is a reading tried from the side of the prime numbers (provisional).

<div class="tablefit cols-3">

| Place | The reading from the side of the Julia set (Part 5) | Read from the side of the prime numbers (provisional) |
|---|---|---|
| Attempts, possibility | Almost all the released points scatter or shrink to one point. What remains is only what was on the edge | If the Riemann hypothesis is correct, there are no waves off the line from the beginning. Every attempt keeps sounding while keeping its size |
| Deviation from the estimate | Divides into three: running wild (scattering), vanishing (shrinking to one point), and keeping on sounding (remaining on the edge) | Only keeps on sounding. It does not vanish, but it does not run wild either |
| Driving source | `c` decides the shape first, and whether something remains is decided by whether it was inside that shape | It is conjectured that everything is on the circle, but why that is so (and whether it really is so in the first place) has not yet come into view. The reason that cannot be seen may lie on the side of the driving source |
| Hidden direction | The component that cannot be cognized (the imaginary axis), while remaining unseen, changes the next step | Seen only in the one direction that can be cognized, it is irregular; when the hidden direction is added, it may be seen as overlapping waves |

</div>

### With one dimension too few, the reason cannot be seen

When starting to think about this question, pjdhiro named three things, waves, the unit circle and dimension, and said that of these, dimension was the most important to them. The “hidden direction” in the last row of the table is about that dimension.

<strong>pjdhiro's view (translated by Claude):</strong> If complex numbers are involved, what is called the properties of waves comes out. In addition, if 1 on the real axis is special in the Riemann hypothesis, the unit circle may be involved. More important, there are things that can't be solved in a state with one dimension fewer (stereographic projection). With both Julia sets and prime numbers, when the dimensions are insufficient, you can't tell what it is about. Turning from that, in the mind and in social phenomena too, there may be something that can be derived by structural similarity.

In mathematics, with one dimension too few, it is often less that something “cannot be solved” than that “why it is so cannot be seen”. The points of the edge on this page are one such case. Most of the points on the edge keep jumping irregularly without approaching the one point.

But when one coordinate that is not drawn in the figure of the plane is added, the angle seen from outside, that jumping becomes a movement on the unit circle that merely doubles the angle at each step (the row “How the rule is seen” in the table above). The rule can be written in one line. Even so, when the angle keeps being doubled, a slight difference at the start spreads twofold at each step, so the destination cannot be read.

The way the prime numbers line up also looks irregular when seen on a single number line. When one direction, that of the complex numbers, is added, it comes to be seen as an overlap of waves that keep turning.

<details><summary>More — a formula that breaks for no reason on the number line</summary>

For example, consider the formula `1/(1 + x²)`. On the number line, `x²` is 0 or more, so the denominator `1 + x²` is always 1 or more, and the formula is smooth everywhere. However, when this formula is expanded into the form of a sum, `1 − x² + x⁴ − x⁶ + …`, it can no longer be used where the size of `x` is 1 or more. For example, with `x = 2` it becomes `1 − 4 + 16 − 64 + …`, which runs wilder the more is added, and does not return to the original value (1/5). On the number line, no reason can be found for its breaking at 1.

The reason is seen when `x` is widened to the numbers of the plane (complex numbers). When the numbers that become −1 when squared, `i` and `−i`, are put in, `1 + i² = 1 − 1 = 0`, and the denominator becomes 0. Where the denominator is 0, the value of the formula becomes endlessly large, and the formula breaks. The expansion in the form of a sum can be used only inside the circle centered on 0 whose radius is the distance to the nearest “place where it breaks”. Both `i` and `−i` are at distance 1 from 0, so the usable range is the inside of the circle of radius 1. The number line crosses this circle at −1 and 1, so when one looks only along the number line, it seems to break suddenly at 1 for no reason. The reason it breaks was outside the number line, in the direction of the imaginary axis.

</details>

### The entrepreneur's walk too, when one direction is added

This way of seeing seems to connect with the way of seeing in Part 2 of this page. pjdhiro saw the entrepreneur's walk as follows.

<strong>pjdhiro's view (translated by Claude):</strong> To rotate the entrepreneur themselves looks, to the people around them, like a simple repetition such as repeating “meet someone and decide”. But that is so as far as what can be cognized goes; in reality what cannot be cognized is included too, and its existence can't be put into words, so only what is cognized gets cut out.

The entrepreneur's walk, too, seen only from the side that can be cognized, looks like a simple repetition or an irregular detour. When one direction that cannot be cognized is added, it may come to be seen as a wave that keeps sounding while turning. If it is the same as the points of the edge, then even if the rule beneath it came into view, the destination may still not be readable.

Laying the irregularity of the waves of the prime numbers over the brink-like edge of the Julia set, pjdhiro sees the entrepreneur's walk as follows.

<strong>pjdhiro's view (translated by Claude):</strong> The entrepreneur may walk with what is, at first glance, an irregularity like that of prime numbers, and yet, while catching the amplitude of the waves of the imaginary axis, in a balance that barely holds.

Seen from outside, the entrepreneur's walk is irregular, like the way the prime numbers line up. At times it looks like childish detours or acting haphazardly, and at times like merely repeating the same thing with simple honesty (“[Doing business means never tiring of it](#jp-akinai)” in Part 1).

But beneath that, the entrepreneur may be walking while sensing the size of the waves on the side that cannot be cognized (the imaginary axis). If the waves become too large, one scatters outward, and if they become too small, one shrinks to one point, so one moves along the edge between them, in a balance that barely holds.


## Do beauty and awe appear at chosen places?

<!--OPEN-->

<a id="jp-chosen"></a>The shapes of the Julia sets seen so far do not appear with just any `c`. Rereading Part 6, pjdhiro asked the following.

<strong>pjdhiro's question (translated by Claude):</strong> In the first place, with Julia sets, the place where a Julia set holds has implicitly been chosen, hasn't it? If it were taken at random, wouldn't there be places without chaos too? This time, parameters that make one feel beauty and awe have been deliberately chosen, like the golden angle, haven't they?

That is so, and the shapes on this page are chosen twice.

The first time is `c`. When `c` is chosen at random from within the circle of radius 2, for about 88% the Julia set is not in one connected piece but becomes a dust of uncountably many separate bits. Only for the remaining 12% or so, which fall in the Mandelbrot set, does it take a shape in one connected piece.

The `c` of this page is chosen, even within that, in a thin band just inside the rim of the main body (the large heart shape) (the band where the factor of closing in on the one point at each step is 0.97 to 1, within 3% of the 1 at the rim, about 6% of the `c`'s that give a shape in one connected piece).

The angle of turning was also chosen to be the golden angle, the same as for sunflower seeds (the chapter “[Does beauty come out of a place where it is mixed with fearfulness?](#jp-awe)” in Part 4). The end of the band, 1, is where the disc that keeps turning forms, seen in the chapter “[The waves of the prime numbers, and the waves of a Julia set](#jp-waves)”, and was the place closest to the waves of the prime numbers. That a shape came out that is beautiful and somehow makes one feel awe is also because it was chosen.

The second time is the starting point. Even when `c` is decided, if points of the plane are released at random, 84% scatter outward and the rest close in on the one point (the chapter “[What goes beyond the circle scatters, and the inside shrinks to one point](#jp-cast)” in Part 5).

Irregular movement (chaos) happens only on the edge (the Julia set). With the `c` of this page, the edge has no area, so it practically never happens that a point released at random falls exactly on the edge. If chosen at random, it is normal to fall in a place without chaos.

This page has read `c` as the force of what pjdhiro wants to call Love. The shape that makes one feel beauty and awe may have appeared because that force was chosen near the border between being and not being in one connected piece (the edge of the Mandelbrot set).

There is also research arguing that the beauty of the Mandelbrot set lies at its boundary (the paper by Sacco et al. in the fold “Prior research — writings on what attracts, and on the shape of its field” in Part 4). Applied to what drives the entrepreneur, a walk that is beautiful and makes one feel awe may not be born from just any force, but only from places close to the border between a force that scatters and a force that merely closes in on one point.

And it was also the side of the person looking, who feels the shape as beautiful, that chose that place. As in the conclusion (the chapter “[Tying three stars together and feeling the whole](#jp-close)”), where the lines of a constellation are drawn by the person looking, here too the projection of the person looking enters in.

<details><summary>More — the proportions when c is chosen at random (calculation)</summary>

Points were placed inside the circle of radius 2 on a grid of 2000 by 2000 (about 3.14 million points), and, taking each as `c`, those that did not go beyond radius 2 when iterated 3000 steps from 0 were counted as `c`'s that fall in the Mandelbrot set. 12.0% of the inside of the circle did (about 1.51 in area, which agrees with the known value). Of the `c`'s that did, the main body (the `c`'s that close in on a point that returns in one step) was 78%, and the thin band where the speed of closing in is 0.97 to 1 was 6.1%. The area of the main body is about 1.178, which agrees with 3π/8, given by the formula. The numbers were calculated by Claude.

When `c` is outside the Mandelbrot set, the Julia set is in uncountably many separate bits, and when it is inside, it is in one connected piece.

Sources: J. Milnor (1990) "[Dynamics in One Complex Variable: Introductory Lectures](https://arxiv.org/abs/math/9201272)" (checked against the text). The dividing point between one connected piece and separate bits is Theorem 17.3 (p.17-2), and the definition of the Mandelbrot set is Appendix F (p.F-1).

</details>

### The prime numbers are on the edge without being chosen

If the beauty of a Julia set came from choosing, what about the prime numbers? About the prime numbers, pjdhiro sees the following.

<strong>pjdhiro's view (translated by Claude):</strong> The prime numbers may be a definition of beauty and awe. One may feel them as a being as mysterious as God. Either way, they may be related to God and beauty, which are the theme.

The prime numbers have no knob that can be chosen. There is neither `c` nor a starting point; the prime numbers are decided from the beginning. Even so, the formula of the zeta function has a symmetry in which, when `s` and `1 − s` are swapped, it returns to the same form except for a set multiplying factor (the functional equation), and the line of real part 1/2 is the mirror line of that symmetry. The Riemann hypothesis is the conjecture that the zeros (those that are not trivial) are all on that mirror line.

With Julia sets, the beautiful edge was seen only after the person looking chose `c` and placed points on the edge. With the prime numbers, though no one has chosen, the edge (the mirror line) is decided from the beginning by the symmetry of the formula, and the zeros look as if they line up there (all of them, if the Riemann hypothesis is correct). Being on the edge without being chosen is what differs from Julia sets, where one chooses and searches for the edge, and may be what is felt as a being as mysterious as God.

Part 4 looked for the field of God, love and beauty from the place where the shape of a Julia set makes one feel beauty and fearfulness at the same time. What has come into view in Part 6 is that it was at a chosen edge that this shape appears, and that with the prime numbers that edge is there without being chosen. Then where is the force that drives the entrepreneur placed? This is left as a question.

<details><summary>More — the symmetry of the zeta function (the functional equation)</summary>

The zeta function `ζ(s)` has a formula by which, when `s` is replaced with `1 − s`, it returns to the same value except for a set multiplying factor (the functional equation). When `s` is replaced with `1 − s`, the real part `σ` moves to `1 − σ`. The line whose real part is exactly 1/2 moves to itself as a line, but the points on the line are swapped top and bottom, and the only point that does not move is `s = 1/2`. When it is further moved to `1 − s̄`, with the sign of the imaginary part changed (`s̄` is `s` with the sign of its imaginary part changed), only the points on the line of real part 1/2 do not move, each and every one. In that sense, this line is the mirror of the symmetry.

Sources: E. Bombieri "[Problems of the Millennium: the Riemann Hypothesis](https://www.claymath.org/wp-content/uploads/2022/05/riemann.pdf)" (checked against the text). The functional equation is formula (1) on p.1.

</details>

<!--TURN-->We compared the waves of the prime numbers with the waves of a Julia set, applied them to the reading of the driving source, and saw that beauty and awe appear at chosen places. Finally, we lay the two readings up to Part 5 over each other and answer the question at the beginning.<!--/TURN-->



<!--PART:Conclusion-->

## Tying three stars together and feeling the whole

<!--OPEN-->

<a id="jp-close"></a>This page has gazed in two ways at the points placed by iterating the same formula, `z → z² + c`. Parts 1 to 4 saw that values iterated forward from one starting point become a vortex closing in on one point, and that, going back, the branches scatter to the boundary; they read that boundary as the field from which what drives the entrepreneur comes out, and placed that beauty may be close to the entrepreneur's energy.

Part 5 iterated many points forward all at once, and saw that they divide into those that scatter, those that close in on the one point never reached, and those that go on remaining on the edge. And it read the cloud in the circle, the horizontally long cloud that the edge points of many `c`'s form inside the line of radius 2, as the “I”.

pjdhiro likens what was in view through the two readings to a constellation.

<strong>pjdhiro's view (translated by Claude):</strong> I may have gazed, as if making a constellation, at my projection, at my interpretation of the world, at what the thing called the unconscious, which I don't feel to be me, is feeling, and at what kind of structure the driving source I want to call Love has. Laying it over these three, the constant force called C, a trajectory like a vortex trying to converge on one place, and a certain one point that seems to attract that trajectory, as if I were feeling the whole, the universe, called the circle of the radius.

All three stars are there in the formula. `c` is added by the same amount at each step (the chapter “[c pulls by the same amount at each step](#jp-drift)”).

The trajectory iterated from 0 closes in on the one point while turning (the chapter “[Iterated forward, the values make a vortex; going back, they make the shape of the Julia set](#jp-vortex)”). The one point is decided by `c` alone, and almost nothing that closes in on it reaches it in a finite number of steps (the chapter “[The one point inside may be the Love that cannot be reached and yet attracts](#jp-star)”).

The circle of radius 2 is the border beyond which nothing comes back, for any `c` of size 2 or less. The cloud in the circle, the overlap of the edges of many `c`'s, fits, horizontally long, inside that line, and only two points, ±2, touch the line (the chapter “[Only what was on the edge can remain as a cloud in the circle](#jp-cloud)”).

The stars are there, and the lines of the constellation are drawn by the person looking. In the way the lines are drawn, the projection of the person looking, and what the unconscious is feeling, come out. But that one cannot help drawing the lines may be because one is attracted to the distant one point. If pjdhiro, too, was gazing while attracted, like the trajectory of `z`, to the one point never reached, then the person looking is also within the same movement as the shape being looked at.

pjdhiro sees that projection as follows.

<strong>pjdhiro's view (translated by Claude):</strong> Projection happens. For better or worse. How to make use of it is what I'm doing this time, I suppose.

Those who came before may have been doing the same thing. Seeking what one wants to call Love, with yearning, they used mathematics, physics and every kind of thing.

Among these, one can surmise, they may have used projection too as one of the tools. What those who came before have placed at each of the person, the one point never reached, love, the driving source and the field of the universe is lined up from their writings in the reader “[What Is a Driving Source?: What has been seen as the driver of a life?](life-drivers-en.html#ld-spine)”.

How is the “I” there, between that whole and the three stars? pjdhiro sees it as follows.

<strong>pjdhiro's view (translated by Claude):</strong> The cloud is me, and outside the radius is the universe, the whole. The cloud called I can also be called what is other than “the outside universe, which is other than me”. It is as if I am formed by something like atmospheric pressure called the universe. It is as if I exist between the energy that diverges and the energy that converges. I become what is other than that by what has diverged, and become what is other than that by what has converged; I am something like a moment barely held between things that are not me.

pjdhiro speaks of the name given to this constellation as follows.

<strong>pjdhiro's view (translated by Claude):</strong> I saw the trajectory of z under the constellation name Julia set. As a psychological description: looking for Julia, feeling the distant one point, I was gazing with yearning, as if attracted. I suppose.

To the question of the subtitle, “Is what drives the entrepreneur a potential of God, love and beauty, like a Julia set?”, this page answers as follows. What drives the entrepreneur may be two faces of Love: the constant force (`c`), and the one point never reached that it makes. What is constant is the way of working, adding the same amount at each step, and the value of `c` may not be fixed to one.

The trajectory iterated from 0 takes a vortex-like shape that tries to close in on the one point (the vortex of the trajectory). Parts 1 to 4 read it as the path that the self in the entrepreneur's brain actually took, and Part 5 read it as the shape in which what is not I closes in on the one point.

What has scattered outward is taken into the universe outside the circle. The “I” is barely held between things that are not I, as the horizontally long cloud (the cloud in the circle) that the edge points, which neither scattered nor closed in, form inside the line of radius 2 as they overlap across the many possible `c`'s.

The Julia set is the name of a constellation, given so as to gaze at that trajectory, and the potential of God, love and beauty may be what is felt at the edge of that constellation. The conclusion of Part 4, “[Then love may be so too](#jp-entrepreneur)”, can be read here as the two faces of Love.

<!--TURN-->We laid the two readings over each other and answered the question at the beginning. Finally, the hypotheses placed at each place in the formula are lined up in the two readings.<!--/TURN-->

<!--PART:Back matter-->

## The hypotheses placed at each place in the formula

<!--OPEN-->

<a id="jp-gaps"></a>This page has placed, for each place in the formula, a hypothesis about what in the entrepreneur it corresponds to. The reading of Parts 1 to 4 and the reading of Part 5 are lined up place by place.

<p class="reader-summary__title">The reading of Parts 1 to 4: one path, and the boundary gone back to</p>

<b>The entrepreneur's recurrence relation: two formulas that can be called recurrence relations were made the foothold.</b> 1 is the formula that adds the part that changed by meeting someone (Part 1), and 2 is the formula that puts in the multiplication of self and self (Part 2). From 1 it was widened to the recursion that gathers up on the way back, as if picking up the threads of foreshadowing (post-order recursion, Part 1), and from 2 to the inverse map that follows it backward (Part 3).

<b>One step (`→`): the repetition of meeting people, noticing and making commitments.</b> The entrepreneur's action was seen as something like a nested depth-first search, moving from the place where something is found to the next tree with changed conditions (Part 1).

<b>`z`: the self in the entrepreneur's brain.</b> It was placed that way in order to read the square as the multiplication of self and self. The face that can be cognized was assigned to the real axis, and the face that cannot be cognized to the imaginary axis (the chapter “[z is the self in the entrepreneur's brain](#jp-z)”).

<b>`z²`: the multiplication of self and self that happens in the entrepreneur's brain.</b> The part in which the two are multiplied with each other (`2ab`) does not come out of either one self alone. For the multiplication with the self one is not aware of (the shadow), it was matched with being looked back on as the difference from the estimate (the chapter “[The square of z is the multiplication of self and self in the brain](#jp-square)”).

<b>`c`: the gravity of what pjdhiro wants to call Love.</b> It was matched with something that pulls at each step in the same direction by the same amount, and that has only one sign. What is constant is that way of working, and the value was placed as not being fixed to one (the chapter “[c pulls by the same amount at each step](#jp-drift)”).

<b>The boundary: the field of potential from which what drives the entrepreneur comes out.</b> Part 4 read it as the field of the potential of God, love and beauty, and placed that beauty may be close to the entrepreneur's energy (Parts 3 and 4). Of these, what lies between shapes often seen in nature and beauty, and the “if” of whether beauty, God and love point to the same thing, are hypotheses placed with their leaps still in them.

<p class="reader-summary__title">The reading of Part 5: iterate many points forward, and what scatters and what remains</p>

The reading of Part 5 is lined up, for each place in the formula, in the [table](#jp-spine-table) of the chapter “[The initial intuition, and the framework rebuilt from it](#jp-intuition)”. It differs from the reading of Parts 1 to 4 in three places.

<b>One step (`→`): iterated forward, toward death, without going back.</b> The starting point, too, was not the single 0; many points were released all at once (the chapter “[The initial intuition, and the framework rebuilt from it](#jp-intuition)”).

<b>The boundary: the place that remains between scattering and shrinking, and forms the cloud in the circle that may be the “I”.</b> Parts 1 to 4 read the boundary as the field from which what drives the entrepreneur comes out.

Part 5 saw the edge as something `c` has created and also a place that gives birth to `z`, and read the horizontally long cloud (the cloud in the circle) that the points remaining there, neither scattering nor shrinking, form inside the line of radius 2, overlapping across the many possible `c`'s, as the “I” (the I in the broad sense; the range drawn with one `c` is the I in the narrow sense) (the chapter “[Only what was on the edge can remain as a cloud in the circle](#jp-cloud)”).

<b>`c`: two faces, the constant force and the one point never reached.</b> Love was placed as divided into the force that is constant like gravity (`c`) and the one point it creates, which cannot be reached and yet attracts (the chapter “[The one point inside may be the Love that cannot be reached and yet attracts](#jp-star)”).

The conclusion tied the three, `c`, the vortex-like trajectory and the one point never reached, together like a constellation, and read the Julia set as the name of a constellation given so as to gaze at the trajectory of `z` (the chapter “[Tying three stars together and feeling the whole](#jp-close)”).

## Held questions

<!--OPEN-->

- When the mathematical fact that similar shapes appear from two-to-one folding is borrowed to look at things outside mathematics, how far can they be said to be similar?
- What does the critical point, where two overlap into one, correspond to outside mathematics, and is there anything that corresponds to it?

## Primary sources, and the order to read them

<a id="jp-reading"></a>Of the literature read for this page, what to read first is lined up in the order for reading it yourself. Each has a copy that can be read for free.

<div class="tablefit cols-2">

| Item | Content |
|---|---|
| 1. Read the starting point of the question | pjdhiro's article “[Following a yin-yang Julia set backward](https://uminomae.github.io/pjdhiro/20250531julia/)” (in Japanese) (2025). It has a video of following it backward, and a ☯ figure |
| 2. Read the entrepreneur's repetition | The paper by Sarasvathy and Dew (2005, [institutional repository of the Naval Postgraduate School](https://hdl.handle.net/10945/41240)). The figure of the cycle that goes from means to interacting with people and accumulating commitments is on p.543 |
| 3. Read the mathematics of the formula | Milnor's lecture notes ([arXiv](https://arxiv.org/abs/math/9201272)). Theorem 3.9, that the points gone back to come close to everywhere on the boundary, is on p.3-6 |
| 4. Read about beauty and fearfulness | Rilke's First Elegy ([Zeno.org](http://www.zeno.org/Literatur/M/Rilke,+Rainer+Maria/Gedichte/Duineser+Elegien/Die+erste+Elegie)). The first few lines are enough. Then look at results from the measuring side in the paper by Ishizu and Zeki (2014, [the publisher's open version](https://doi.org/10.3389/fnhum.2014.00891)) |
| 5. Read about the boundary, and regression and spiritual experience | The paper by Carhart-Harris et al. (2014, [the publisher's open version](https://doi.org/10.3389/fnhum.2014.00020)). The section on criticality and the section on spiritual experience |
| 6. Read theories that tie the shapes of nature and the boundary to the mind | Marks-Tarlow “[The Fractal Self at Play](https://www.museumofplay.org/app/uploads/2022/01/3-1-article-fractal-self-at-play.pdf)” (2010). The passage on the boundary and potential space is on pp.43–44. Then see how the boundary and archetypes are put together in the paper by Sacco et al. (2024, [Qeios](https://doi.org/10.32388/JK522A.2)) |
| 7. Read theories that lay beauty, God and love over each other | Pseudo-Dionysius, *The Divine Names*, Chapter 4 (trans. Rolt, 1920, [Internet Archive](https://archive.org/details/dionysiusareopag00dion)). The passage where beauty calls things to itself is section 7, and the passage where all things are moved by longing for the beautiful and the good is section 10 |

</div>

<details><summary>How the sources were checked</summary>

The introductions to prior research are summaries written by Claude from reading the originals. The classics were read in public-domain transcriptions and scans of books, and the page and section numbers are those of each edition. The papers were read in the text made public by the publishers and in copies placed on the authors' pages. Klein's paper was checked in a reprint made with the permission of the society and the author's heirs (a 1996 journal; [PMC3330415](https://pmc.ncbi.nlm.nih.gov/articles/PMC3330415/) of the U.S. National Library of Medicine). The link goes to the record of the original paper's publisher (PEP-Web). For Peirce's paper, what was checked in this site's facing translation is used. In the Japanese original of this page, the translations from English, German and classical Chinese are all by Claude. The values in the figures were calculated by Claude.

</details>
