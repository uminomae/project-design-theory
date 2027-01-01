---
title: "What Is Subtraction?"
status: English edition of READER-subtraction-kinds.md, translated by Claude (2027-01-01) from the Japanese version last updated on 2026-12-31. The version it was translated from is recorded in docs/en-editions/translated-from.tsv. The UML marks and the figure drawn from them stay on the Japanese page only. Links to pages without an English edition go to the Japanese page with "(in Japanese)". When the Japanese page changes, change this page in the same piece of work.
date: 2027-01-01
---

# What Is Subtraction?

<div class="reader-lead glow-card" id="su-gist"><span class="reader-lead__label">In short</span>
<p>This page, written by Claude at pjdhiro's request, explains other forms of subtraction, which measure differences that ordinary subtraction gives as 0.</p>
<p>Question: with what kind of subtraction can one measure a difference that comes out as 0 in subtraction on the number line?</p>
<p>Answer for now: nine subtractions, such as roots, derivatives, commutators and set differences, each measure in their own form a difference that remains even when the ordinary subtraction of certain quantities gives 0.</p>
<p>Outline: from the difference of squared forms and roots, the page follows nine examples, among them derivatives, signed area, paths and commutators, and at the end compares how the subtraction of numbers and the difference of sets are defined.</p>
</div>

<p class="reader-summary__title">Overview</p>

<p class="reader-lead"><span class="reader-lead__label">Question</span>With what kind of subtraction can one measure a difference that comes out as 0 in subtraction on a single number line, or a difference that does not come out at all?</p>

<div class="reader-lead"><span class="reader-lead__label">Current answer</span>
In mathematics there are, besides ordinary subtraction, subtractions that take the difference in other ways, and this page looks at nine. Even when the difference of the squared forms is 0, the original numbers may be apart, as two different roots. When x is turned on a circle that encloses 0, its root does not come back after one turn, and comes back after two. Even when the difference of values is 0, the way of changing measured by the derivative may differ. Even when the difference of sizes is 0, if the directions differ the size of the difference remains. There may be area even when the definite integral is 0, and two waves that vanish when added are both there. A direction may have changed even when one is back at the same place, and there are numbers for which the difference made by swapping the order of multiplication (the commutator) does not become 0. The difference of sets keeps what is different, even when the difference of numbers is 0.
</div>

Ordinary subtraction takes the difference of two numbers on a single number line. The answer is one number, and if it is 0 one reads that there is no difference. Mathematics also has other forms of subtraction. This page looks at nine subtractions that measure a difference that comes out as 0 in subtraction on a single number line, or that does not come out at all. The first three are subtractions that bear on the chapters of Kesson-Driven Thinking. No knowledge of Mathematics III (an advanced mathematics course in Japanese high schools) is needed. If the imaginary axis and i are new to you, it will be easier to follow if you first read "<a href="rotation-multiplication-en.html">What Is the Multiplication of Rotations?</a>".

<details><summary>Key points — definition, this page's viewpoint, conditions where it works</summary>

🚧 Under construction.

</details>

## How can subtraction be provisionally defined?

<!--OPEN-->

🚧 Under construction.

## The difference of squared forms, and roots — the 0 where two roots coincide

<!--OPEN-->

The numbers that become 4 when squared are two: 2 and −2. Such numbers are called the roots (square roots) of 4.

The difference between two squared numbers can be written as the multiplication of two numbers.

a × a − b × b = (a + b) × (a − b)

For example, 5 × 5 − 3 × 3 = 16, and (5 + 3) × (5 − 3) = 8 × 2 = 16.

From this expression one can see that the difference of the squared forms becomes 0 when a + b or a − b is 0, that is, when b is a or −a. 3 and −3 both become 9 when squared. The difference of the squared forms is 0, but the original numbers are 6 apart. Even when the squared form is the same, there are two possible original numbers. These two are the two roots.

Let us look at the numbers that become x when squared (the roots of x) while changing x.

- If x is 4, the roots are 2 and −2. Both are on the number line (the real axis).
- If x is −4, the roots are 2i and −2i. Both are on the imaginary axis, and their value in the direction of the real axis is 0.
- If x is 0, the only root is 0. In mathematics, however, one counts it as two roots coinciding at 0 (a double root).

When x is moved from 4 through 0 to −4, the two roots come closer on the real axis, coincide as one at 0, turn 90 degrees from there, and move apart on the imaginary axis. The two roots coincide only at 0.

<div class="microworld glow-card" data-microworld="roots-merge" role="group" aria-label="Interactive figure: the 0 where two roots coincide">
<p class="mw-title">Move it and see — when x is moved from 4 to −4, the two roots</p>
<p class="mw-fallback">(This interactive figure runs on JavaScript. Where it does not run: x is moved on the real axis from 4 through 0 to −4. The two roots that become x when squared come closer on the real axis, coincide as one at 0, turn 90 degrees, and move apart on the imaginary axis.)</p>
</div>

## Not back after one turn — angles and 720 degrees

<!--OPEN-->

A difference of [angles](angle-rotation.html) (in Japanese) returns to 0 at 360 degrees. The direction at 10 degrees and the direction at 370 degrees are the same direction.

Yet there are things that do not come back after one turn. They are the roots of the previous section.

Start x at 4 and take it slowly once around a circle of radius 4 centered at 0. If, among the roots that become x when squared, we follow the one that started from 2, the root turns only half a turn (180 degrees), and when the full turn is finished it arrives at −2. It has become the other root. Only after x goes around once more does it come back to 2. To come back, two turns (720 degrees) are needed.

<div class="microworld glow-card" data-microworld="root-720" role="group" aria-label="Interactive figure: a root that is not back after one turn">
<p class="mw-title">Move it and see — when x goes twice around a circle that encloses 0, the root goes around once</p>
<p class="mw-fallback">(This interactive figure runs on JavaScript. Where it does not run: when x starts at 4 and is turned around 0, the root that started from 2 turns through only half the angle. When x has gone around once the root arrives at −2, and after two turns (720 degrees) it comes back to 2. When x is turned on a ring that does not enclose 0 (center 3, radius 1.5), the root sets out from about 1.2, draws a small ring, and comes back after one turn.)</p>
</div>

This is because the root turns through only half the angle of x. If x is taken once around a small ring that does not enclose 0, the root comes back to the original root. If you press "Use a ring that does not enclose 0" in the figure, you can see the movement of x, started from 1.5 on a ring with center 3 and radius 1.5, and of its root (which starts from about 1.2).

What decides the difference is whether the 0 where the two roots coincide is inside the ring. The quantities called spinors in physics are also known not to come back after a rotation of 360 degrees, but to come back after 720 degrees.

## The same value, and a different way of changing — derivatives

<!--OPEN-->

Consider the two expressions y = x and y = x × x. When x is 1, y is 1 in both. The difference of values is 0.

But how much y increases when x is increased a little differs. y = x increases by as much as x has increased. y = x × x, near x = 1, increases by about 2 times as much as x has increased.

Finding the way of increasing at a certain point (the slope) is called differentiation. The slope at x = 1 is 1 for y = x, and 2 for y = x × x. Though the difference of values is 0, the difference of slopes is 1.

## The difference of sizes, and the size of the difference

On the number line, consider an arrow that goes 3 to the right from 0 and an arrow that goes 3 to the left from 0. In numbers, they are 3 and −3.

The length (size) of both arrows is 3. If we take the difference of the sizes, 3 − 3 = 0.

If we take the difference of the two arrows first and then measure its size, 3 − (−3) = 6, so it is 6.

With the same two arrows, turning them into sizes first and then subtracting gives 0, and subtracting first and then turning the result into a size gives 6. If one looks only at sizes, the difference in direction disappears.

The same happens on the plane. For an arrow of 3 to the right and an arrow of 3 straight up (3i on the imaginary axis), the difference of sizes is 0. The size of the difference of the two arrows (the distance between their tips) is about 4.24 (3 × √2).

The figure below lines up the two orders on the number line. The tip of the other arrow can be moved with the handle.

<div class="microworld glow-card" data-microworld="magnitude-vs-difference" role="group" aria-label="Interactive figure: the difference of sizes and the size of the difference">
<p class="mw-title">Take a look — 3 to the right and 3 to the left: the difference of sizes is 0, the size of the difference is 6</p>
<p class="mw-fallback">(This interactive figure runs on JavaScript. Where it does not run: arrows of 3 to the right and 3 to the left are lined up on the number line. If they are turned into sizes first and then subtracted, 3 − 3 = 0; if they are subtracted first and then turned into a size, 3 − (−3) = 6, and the tips of the two are 6 apart.)</p>
</div>

## Cancelling above and below — signed area

Consider the graph of y = x where x goes from −1 to 1. The triangle above the x axis and the triangle below it both have an area of 1/2.

The definite integral ∫₋₁¹ x dx is found by adding the area above the x axis and subtracting the area below it. 1/2 − 1/2 = 0.

The area between the graph and the x axis is 1 when the two are added. Even when the definite integral is 0, it is not that there is no area. The parts above and below cancel each other.

## Vanishing when overlaid — phase shift

Consider the wave y = sin x and the wave y = sin(x + π), which is the first shifted by half a period (π, that is, 180 degrees). The two have the same form, with peaks and troughs in opposite positions. This shift is called a phase shift.

Since sin(x + π) = −sin x, adding the two gives sin x + sin(x + π) = 0 for every x.

The added wave is 0 everywhere. Even so, the two waves are both there. If the shift of one of them is changed, the added wave is again no longer 0.

## Back at the same place, with the direction changed — paths

On a flat sheet of paper, if one goes around somewhere and returns to the starting point, taking care not to change the direction of an arrow, the arrow points in the same direction as when it set out.

On the surface of a sphere it is different. At the north pole, turn an arrow lying along the surface of the sphere in some direction. Carrying it so as not to change its direction along the surface, go down along a meridian to the equator, go a quarter of the way around the earth along the equator, and return along a meridian to the north pole. The arrow that has come back is turned 90 degrees from when it set out.

Since one is back at the same place, the difference of position is 0. Even so, a difference remains in the direction. This difference is decided by how the region enclosed by the path is curved. The change of direction that remains after going around and returning is called holonomy.

## The difference made by the order of multiplication — the commutator

In the multiplication of numbers, the answer is the same even if the order is changed. 2 × 3 − 3 × 2 = 0.

As seen in "<a href="rotation-multiplication-en.html">What Is the Multiplication of Rotations?</a>", in the quaternions, which calculate rotations in three dimensions, i × j = k and j × i = −k. Swapping the order and subtracting gives i × j − j × i = k − (−k) = 2k, which is not 0.

The difference between two things multiplied in swapped order (AB − BA) is called the commutator. The commutator is a subtraction that measures how much difference the order makes. For ordinary numbers (real numbers and complex numbers), it is always 0.

## How many are missing, and what is missing — the difference of sets

Suppose there are an apple, a mandarin and grapes in a basket. In another basket there are an apple and grapes.

Compared by the subtraction of numbers, 3 − 2 = 1: one is missing. Compared by the difference of sets, what is in the first basket and not in the second is the mandarin.

If the contents of the baskets are an apple and a mandarin, and an apple and grapes, the difference of numbers is 2 − 2 = 0. The difference of sets, taken from the first basket, is the mandarin, and taken from the second, the grapes. Even when it is 0 as a difference of numbers, what is different remains.

## How has subtraction been defined until now?

<!--OPEN-->

<a id="su-defs"></a>Up to here the page has looked at nine forms of subtraction. The ordinary subtraction they start from has not been fixed by only one way of defining it either. From the geometry of ancient Greece, to arithmetic and mathematics in Japanese schools, to university textbooks, the ways of defining it that could be checked in the original sources are lined up here.

The *Elements* of Euclid of ancient Greece places, at the beginning of Book 1, ideas that everyone accepts before any proof (common notions). The third of them says, in Heath's English translation, that if equals be subtracted from equals, the remainders are equal.

Here subtraction appears as taking away and looking at what remains. It is placed not as a definition of subtraction itself but as a shared understanding about taking away.

Arithmetic in Japanese elementary schools teaches subtraction as the inverse calculation of addition. The commentary on the national curriculum by Japan's Ministry of Education (MEXT) writes, for the first grade, that subtraction is the inverse operation of addition, and that situations such as finding the remainder and finding the difference are dealt with.

Finding the remainder is the situation of taking away and asking what remains; finding the difference is the situation of asking how two numbers differ. In finding the difference, one uses the operation of matching the things of two groups one to one and counting those that could not be matched.

The commentary writes that this operation is to be linked to the operation of taking the smaller away from the larger to find the remainder, so that pupils understand that the result is the same. The same commentary also writes of subtraction as the operation of finding the number of elements of one set when one set is divided into two.

In mathematics at Japanese junior high schools, negative numbers are brought in, and the way of defining subtraction widens. The commentary on the curriculum writes that, within the range of 0 and positive numbers, addition can always be done, but subtraction cannot always be done.

The range of numbers is therefore widened to negative numbers, and the commentary gives, as the merits of positive and negative numbers, that subtraction can then always be done, and that addition and subtraction can be expressed in a unified way. For example, 3 − 2 is a subtraction if "−" is seen as the symbol of subtraction, but it can be written (+3) + (−2), and seen as an addition if "−" is seen as a sign.

University textbooks of linear algebra make this view the definition. Axler's textbook writes −α for the one and only complex number that becomes 0 when added to the complex number α, and defines β − α as β + (−α). For vectors too, it defines w − v as w + (−v). Here subtraction is fixed not as an independent calculation but as adding the thing that makes 0 when added.

The difference of sets uses the same symbol, but the way of defining it differs. Hammack's textbook defines the difference of the sets A and B as A − B = {x : x ∈ A and x ∉ B}, that is, the collection of things that are in A and not in B. Here the way of defining by adding the thing that makes 0 when added does not appear.

For example, if A = {1, 2} and B = {2, 3}, then A − B = {1}. Even if B is joined to this, it is {1, 2, 3}, and does not return to A. In the subtraction of numbers, if the number subtracted is added to the difference, one returns to the original number.

<span class="step-mark">View</span>If, in the nine examples of this page, one looks at what "−" is subtracting, the differences become clear. The difference of squared forms, a × a − b × b, subtracts one squared value from another. The commutator AB − BA subtracts one product from another, where the two are multiplied in swapped order. The difference of sizes and the size of the difference are a difference in the order of subtraction and the operation of taking the size.

The example of derivatives subtracts one slope from another, and signed area subtracts the area below from the area above. The example of phase shift looks not at subtracting but at two values that vanish when added. The example of roots and the example of paths compare, before and after going around, at which root one is and in which direction one points. The difference of sets returns not a number but a collection of things.

Subtraction has been defined as the inverse of addition, as adding the thing that makes 0 when added, and as collecting what is in one and not in the other. Euclid's common notion places the equality of what remains after taking away as an idea everyone accepts.

If the way of defining differs, what can be said when there is "no" difference also differs. If the difference of numbers is 0, one can say that the two numbers are equal. If the difference of sets A − B is empty, what can be said goes only as far as this: everything in A is also in B.

<details><summary>Sources — definitions of subtraction</summary>

- Euclid, *Elements*, Book 1, Common Notion 3 (translated with commentary by T. L. Heath, The Thirteen Books of Euclid's Elements, vol. 1, Cambridge University Press, 1908, p. 155) ([copy on the Internet Archive](https://archive.org/details/bub_gb_UhgPAAAAIAAJ)).
- 文部科学省 (MEXT) 『小学校学習指導要領（平成 29 年告示）解説 算数編』 (Commentary on the Curriculum Guidelines for Elementary Schools [2017], Arithmetic) ([PDF by MEXT](https://www.mext.go.jp/content/20211102-mxt_kyoiku02-100002607_04.pdf), in Japanese): the meaning of subtraction in the first grade (p. 45); situations of subtraction, and the operation of dividing a set into two (p. 84).
- 文部科学省 (MEXT) 『中学校学習指導要領（平成 29 年告示）解説 数学編』 (Commentary on the Curriculum Guidelines for Junior High Schools [2017], Mathematics) ([PDF by MEXT](https://www.mext.go.jp/component/a_menu/education/micro_detail/__icsFiles/afieldfile/2019/03/18/1387018_004.pdf), in Japanese): that within the range of 0 and positive numbers subtraction cannot always be done (p. 21); the merits of positive and negative numbers, and seeing 3 − 2 as (+3) + (−2) (pp. 66–67).
- Sheldon Axler, Linear Algebra Done Right, 4th edition, Springer, 2024 ([doi:10.1007/978-3-031-41026-0](https://doi.org/10.1007/978-3-031-41026-0), [PDF made public by the author](https://linear.axler.net/LADR4e.pdf)): subtraction in Definition 1.5 (p. 4); subtraction of vectors, 1.28 (p. 15).
- Richard Hammack, Book of Proof, 3rd edition ([PDF made public by the author](https://richardhammack.github.io/BookOfProof/Main.pdf)): the difference of sets, Definition 1.5 (p. 18).

</details>

## Where did the word subtraction come from?

<!--OPEN-->

🚧 Under construction.

## Why was the word subtraction singled out?

<!--OPEN-->

🚧 Under construction.

## What does subtraction refer to within project design?

<!--OPEN-->

🚧 Under construction.

## How to do it

<!--OPEN-->

- **To subtract**: take the difference of two numbers.

In what order to do what is 🚧 under construction.

## Held questions

<!--OPEN-->

🚧 Under construction.

## Readers in which the words of this page appear

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="../ks/#ks-subtraction">
<img class="reader-linkcard__thumb" src="../assets/thumbs/project-design.jpg" alt="" width="720" height="378" loading="lazy">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">Kesson-Driven Thinking: "I was doing subtraction. Off the number line." (in Japanese)</span><span class="reader-linkcard__sub">The chapter "I was doing subtraction. Off the number line." looks at kesson not by subtraction on a single number line but by various subtractions.</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/ks/#ks-subtraction</span></span>
</a>
<a class="reader-linkcard glow-link" href="rotation-multiplication-en.html">
<img class="reader-linkcard__thumb" src="../assets/thumbs/project-design.jpg" alt="" width="720" height="378" loading="lazy">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">What Is the Multiplication of Rotations?</span><span class="reader-linkcard__sub">It explains, in order from the number line, the imaginary axis and i, and the order of multiplying quaternions.</span><span class="reader-linkcard__url">project-design-theory/reader/rotation-multiplication-en.html</span></span>
</a>
</div>

## About this page

<!--OPEN-->

🚧 Under construction.
