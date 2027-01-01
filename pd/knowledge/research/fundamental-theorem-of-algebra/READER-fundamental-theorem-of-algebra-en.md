---
title: "What Is the Fundamental Theorem of Algebra?"
status: English edition of READER-fundamental-theorem-of-algebra.md, translated by Claude (2027-01-01) from the Japanese version last updated on 2026-12-31. The version it was translated from is recorded in docs/en-editions/translated-from.tsv. The UML marks and the figure drawn from them stay on the Japanese page only. Links to pages without an English edition go to the Japanese page with "(in Japanese)". When the Japanese page changes, change this page in the same piece of work.
date: 2027-01-01
---

# What Is the Fundamental Theorem of Algebra?

<div class="reader-lead glow-card" id="ft-gist"><span class="reader-lead__label">In short</span>
<p>On this page Claude, at pjdhiro's request, looks into sources and explains the fundamental theorem of algebra, in the words of junior high school mathematics, as the way the answers of an equation line up on the plane.</p>
<p>Question: what does the fundamental theorem of algebra say about the number of answers of an equation?</p>
<p>Answer for now: if numbers are widened to the plane, the answers of an equation of degree n, counting overlaps, always come to n in all.</p>
<p>Outline: the page starts by finding the answers of x² + 1 = 0 above and below the number line, and goes on to how the number of answers is the same as the degree, and how the answers of zⁿ = 1 divide the circle into n equal parts.</p>
</div>

<p class="reader-summary__title">Overview</p>

In a dialogue that was looking at the formulas of the complex plane in the light of human consciousness, pjdhiro said this.

<strong>pjdhiro's view (translated by Claude):</strong> I want to stop one-dimensional, number-line-like thinking.

<p class="reader-lead"><span class="reader-lead__label">Question</span>When the answers of an equation are searched for only on the number line, there may not be enough of them. What does the fundamental theorem of algebra say about the number of answers?</p>

<div class="reader-lead"><span class="reader-lead__label">Current answer</span>
<code>x² + 1 = 0</code> has no answer on the number line. A squared number does not become smaller than 0, so when 1 is added it does not reach 0. When numbers are widened to the plane, two become the answers: <code>i</code>, straight above 0, and <code>−i</code>, straight below. The fundamental theorem of algebra is mathematics that shows, in its plainest form, that thinking only with the number line leaves answers lacking. When the answers of an equation are searched for only on the number line, there may be no answer, or there may be fewer answers than the degree. An equation that has terms up to x multiplied together n times (an equation of degree n), once widened to the plane of complex numbers, has exactly n answers, counting overlaps. This is called the fundamental theorem of algebra. To look for the answers, no numbers beyond the plane are needed. With <code>zⁿ = 1</code>, the answers line up on a circle at places turned by the same angle each time.
</div>

<details><summary>Key points — definition, this page's viewpoint, conditions where it works</summary>

🚧 Under construction.

</details>

## How can the fundamental theorem of algebra be provisionally defined?

<!--OPEN-->

🚧 Under construction.

## x² + 1 = 0 has answers above and below the number line

<!--OPEN-->

<a id="ft-two"></a>A number on the number line, when squared, becomes 0 or more. 3 × 3 = 9, (−3) × (−3) = 9, and 0 × 0 = 0. So wherever x is on the number line, x² + 1 is 1 or more and does not become 0. If one searches only on the number line, x² + 1 = 0 has no answer.

When numbers are widened to the plane, there is a number i that gives −1 when multiplied by itself. Multiplying by i is turning by 90 degrees around 0. Multiplying by i twice turns by 180 degrees, so it is the same as multiplying by −1. Multiplying by −i turns by 90 degrees the other way. Multiplying by −i twice also turns by 180 degrees, so −i too gives −1 when multiplied by itself.

So x² + 1 = 0 at x = i and x = −i. The two answers line up one each straight above and straight below the 0 of the number line. That multiplying by i turns by 90 degrees is explained step by step from the number line in the reader "[What Is the Multiplication of Rotations?](rotation-multiplication-en.html)".

In the figure below, when you click the plane to choose x, it shows where x² and x² + 1 are.

<div class="microworld glow-card" data-microworld="fta-square-plus-one" role="group" aria-label="Interactive figure: where x² + 1 is when x is chosen">
<p class="mw-title">Try it — when you choose x, where is x² + 1?</p>
<p class="mw-fallback">(This interactive figure runs on JavaScript. Where it does not run: when x is moved on the number line from −1.5 to 1.5, x² + 1 goes back and forth between 1 and 3.25 and does not reach 0. When x is placed at i, straight above 0, x² becomes −1 and x² + 1 becomes 0. When it is placed at −i, straight below 0, x² + 1 becomes 0 too.)</p>
</div>

## The number of answers is the same as the degree

<!--OPEN-->

<a id="ft-count"></a>What is handled here is an equation in which an expression made by multiplying powers of x by numbers and adding them (a polynomial) is set equal to 0. When the right side is made 0 and like terms are put together, then among the terms that remain without vanishing, the greatest number of times x is multiplied together is called the degree of the equation. For example, x² + x = x², when put together, is x = 0, so it is of degree 1.

x² + 1 = 0 is of degree 2, and x³ − 1 = 0 is of degree 3. The fundamental theorem of algebra says that an equation of degree n, with n 1 or more, has exactly n answers among the complex numbers.

When counting the number of answers, overlapping answers are counted too. For example, x² − 2x + 1 = 0 can be written (x − 1) × (x − 1) = 0, so the only answer is 1. This 1 is counted as 2, as two of the same answer overlapping.

<div class="tablefit cols-4 ks-stack">

| Equation | Degree | Answers on the number line | Answers once widened to the plane |
|---|---|---|---|
| x² − 1 = 0 | 2 | 1 and −1 | 1 and −1 (both on the number line) |
| x² + 1 = 0 | 2 | None | i and −i |
| x² − 2x + 1 = 0 | 2 | 1 | 1, two overlapping |
| x³ − 1 = 0 | 3 | 1 | 1, and the two points turned from 1 by 120 degrees and 240 degrees |
| x⁴ − 1 = 0 | 4 | 1 and −1 | 1, i, −1, −i |

</div>

If one searches only on the number line, there may be fewer answers than the degree. Once widened to the plane, the answers are never lacking.

That the plane is enough is also something this theorem says. x² + 1 = 0 asked for a number outside the number line. But even if numbers with i attached are used as the numbers in the equation (the coefficients), there is no equation that asks for a number outside the plane. From the number line to the plane one has to widen once, but there is no need to widen beyond the plane.

<details><summary>More — why there is always an answer (only the way of thinking)</summary>

Here only the way of thinking behind there being at least one answer is set down. The left side of the equation is seen as an expression that gives a value when a number is put into x. Suppose that the left side is not 0 when x = 0 (if it is 0, then 0 is already an answer).

Take x once around a large circle centered at 0. When the circle is large enough, the value of the left side is almost decided by the term in which n copies of x are multiplied together. When n copies of x are multiplied together, the angle turned becomes n times as large. So while x goes once around the circle, the value of the left side draws a ring that goes n times around 0.

Next, make the circle smaller and smaller and shrink it to the single point 0. The ring drawn by the values also changes shape, and in the end shrinks to one point (the value of the left side when x = 0). For the ring that went n times around 0 to become one point that does not enclose 0, somewhere on the way the ring has to pass over 0. There the left side becomes 0, and one answer is found.

Once one answer is found, the left side can be divided by (x − that answer), and the degree lowered by one. Repeating the same thing n times gives n answers in all.

To state it rigorously, one needs a tool for confirming that, as the circle is shrunk, the ring of values changes shape little by little without breaking or jumping (that it is continuous), and that while the ring changes shape without passing over 0, the number of times it goes around 0 does not change. This page does not use that tool. This theorem says that there are answers, but does not say how to find them.

</details>

## The answers of zⁿ = 1 divide the circle into n equal parts

<!--OPEN-->

<a id="ft-circle"></a>With x² + 1 = 0, the two answers were divided above and below the number line. If we look at the numbers z for which multiplying n copies of z together gives 1, that is, at the answers of zⁿ = 1, the way the divided answers line up can be seen more clearly. Here a number of the plane is written z.

Multiplication of complex numbers is stretching, and turning. When one goes on multiplying by a number whose distance from 0 is larger than 1, the result stretches each time. With a number whose distance is smaller than 1, it shrinks. So a number that brings 1 back to 1 when one multiplies by it n times is a number whose distance from 0 is exactly 1; multiplying by it neither stretches nor shrinks, and only turns.

For a number that only turns to bring 1 back to 1 when one multiplies by it n times, it is enough that the angles turned add up to exactly some number of full circles (some multiple of 360 degrees). So the answers are the n points on the circle of radius 1 that start from 1 and are turned by 360 ÷ n degrees from one point to the next. These n points divide the circle into n equal parts.

If n = 2 the answers are 1 and −1, both on the number line. When n is 3 or more, only 1 remains on the number line (1 and −1, if n is even), and the other answers go outside the number line.

<div class="microworld glow-card" data-microworld="fta-roots-of-unity" role="group" aria-label="Interactive figure: multiplying by a point on the circle n times returns to 1">
<p class="mw-title">Try it — multiplying by a point on the circle n times returns to 1</p>
<p class="mw-fallback">(This interactive figure runs on JavaScript. Where it does not run: when n = 3, the answers of z³ = 1 are three, 1 and the points turned from 1 by 120 degrees and 240 degrees, and they divide the circle into 3 equal parts. When 1 is multiplied 3 times by the point at 120 degrees, it turns by 120 degrees each time, 360 degrees in all, and returns to 1. When n is increased, the points of the answers divide the circle more finely.)</p>
</div>

## How has the fundamental theorem of algebra been described until now?

<!--OPEN-->

🚧 Under construction.

## Where did the term fundamental theorem of algebra come from?

<!--OPEN-->

🚧 Under construction.

## Why was the term fundamental theorem of algebra singled out?

<!--OPEN-->

🚧 Under construction.

## Fine points hidden in the shadow of the fundamental theorem of algebra

<!--OPEN-->

🚧 Under construction.

## What does the fundamental theorem of algebra refer to within project design?

<!--OPEN-->

🚧 Under construction.

## Held questions

<!--OPEN-->

🚧 Under construction.

## About this page

<!--OPEN-->

🚧 Under construction.

## What to read after this

<!--OPEN-->

<a id="ft-more"></a>The page that provisionally applies the characters of the fundamental theorem of algebra to human consciousness and the driving source of a project is "[Thinking About Structural Similarity from the Fundamental Theorem of Algebra](fundamental-theorem-of-algebra-analogy-en.html)".

The formula that writes, in exponential form, a point that turns on a circle by the same angle each time is in the separate page "[What Is Euler's Formula?](euler-formula-en.html)".

Other mathematics in which complex numbers are involved is lined up in the contents page "[Contents: The Complex Plane](complex-plane-en.html)".
