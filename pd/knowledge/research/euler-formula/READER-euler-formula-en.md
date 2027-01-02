---
title: "What Is Euler's Formula?"
status: English edition of READER-euler-formula.md, translated by Claude (2027-01-01) from the Japanese version last updated on 2026-12-31. The version it was translated from is recorded in docs/en-editions/translated-from.tsv. The UML marks and the figure drawn from them stay on the Japanese page only. Links to pages without an English edition go to the Japanese page with "(in Japanese)". When the Japanese page changes, change this page in the same piece of work.
date: 2027-01-01
---

# What Is Euler's Formula?

<div class="reader-lead glow-card" id="eu-gist"><span class="reader-lead__label">In short</span>
<p>On this page Claude, at pjdhiro's request, looks into sources and explains Euler's formula, in the words of junior high school mathematics, as the formula of a point that turns on a circle.</p>
<p>Question: what does Euler's formula express?</p>
<p>Answer for now: Euler's formula is a formula that writes, in exponential form, the point that has turned by an angle θ on a circle of radius 1.</p>
<p>Outline: the page starts from how multiplying by the same number again and again turns, goes on to the waves of the shadow of a turning point and to the formula that places the angle in the exponent, and ends with how turning half a circle makes −1.</p>
</div>

<p class="reader-summary__title">Overview</p>

In a dialogue that was looking at the formulas of the complex plane in the light of human consciousness, pjdhiro said this.

<strong>pjdhiro's view (translated by Claude):</strong> I want to stop one-dimensional, number-line-like thinking.

<p class="reader-lead"><span class="reader-lead__label">Question</span>What does Euler's formula express? What motion does it show that does not happen in multiplication on the number line?</p>

<div class="reader-lead"><span class="reader-lead__label">Current answer</span>
On the number line, when one goes on multiplying by the same number, the size of the number goes on growing, or draws near to 0, or does not change. When one multiplies by a negative number, it goes back and forth between right and left across 0. When numbers are widened to the plane, going on multiplying by a number whose distance from 0 is 1 makes things neither larger nor smaller, and goes on turning them by the same angle each time. Euler's formula is mathematics that shows, in one formula, what does not happen in multiplication on the number line (going on turning by an angle other than a flip each time, without changing size). The two lengths made by dropping the shadow of the turning point onto the horizontal and vertical axes are cos θ and sin θ, and Euler's formula e<sup>iθ</sup> = cos θ + i sin θ writes, in exponential form, the point that has turned a distance θ along a circle of radius 1. When θ is made π, half a circle, it becomes e<sup>iπ</sup> + 1 = 0, and e, π, i, 1 and 0 each appear once.
</div>

<details><summary>Key points — definition, this page's viewpoint, conditions where it works</summary>

🚧 Under construction.

</details>

## How can Euler's formula be provisionally defined?

<!--OPEN-->

🚧 Under construction.

## Multiplying by the same number again and again may go on turning

<!--OPEN-->

<a id="eu-turn"></a>2³ is the number made by multiplying three 2s together: 2 × 2 × 2 = 8. The small number at the upper right (the exponent) expresses how many of the same number are multiplied together.

On the number line, let us go on multiplying 1 by the same number. If we go on multiplying by 2, it grows as 1, 2, 4, 8. If we go on multiplying by 0.5, it draws near to 0 as 1, 0.5, 0.25. If we go on multiplying by −1, it goes back and forth between right and left across 0 as 1, −1, 1, −1. All that can be done on the number line is to change the size and to flip the direction.

When numbers are widened to the plane, multiplication becomes "stretching, and turning". When one multiplies by a number whose distance from 0 is 2, the distance stretches to 2 times, and the point turns by the angle of that number. When one multiplies by a number whose distance from 0 is 1, the point neither stretches away nor draws in, and only turns. That multiplying by i turns by 90 degrees is explained step by step from the number line in the reader "[What Is the Multiplication of Rotations?](rotation-multiplication-en.html)".

Let us go on multiplying 1 by the number whose distance from 0 is 1 and whose angle is 30 degrees. The point turns by 30 degrees at a time on a circle of radius 1. Multiplied 12 times, it has turned 360 degrees in all, and returns to 1. However many times it is multiplied, the point goes neither outside nor inside the circle. That one goes on turning without growing even when multiplying by the same number again and again does not happen on the number line.

In the figure below, you can click the plane to decide the number to multiply by, and go on multiplying 1 by it many times.

<div class="microworld glow-card" data-microworld="euler-repeat" role="group" aria-label="Interactive figure: going on multiplying 1 by the same number">
<p class="mw-title">Try it — go on multiplying 1 by the same number</p>
<p class="mw-fallback">(This interactive figure runs on JavaScript. Where it does not run: when 1 goes on being multiplied by the number whose distance from 0 is 1 and whose angle is 30 degrees, the point turns by 30 degrees at a time on a circle of radius 1, and returns to 1 at the 12th time. When it goes on being multiplied by a number whose distance is 1.1 and whose angle is 30 degrees, the point spreads outward as it turns. With a number whose distance is 0.9 and whose angle is 30 degrees, it draws in toward 0 as it turns. When it goes on being multiplied by 2, the point only advances to the right on the number line.)</p>
</div>

## The shadow of a turning point becomes a wave

<!--OPEN-->

<a id="eu-wave"></a>When light is cast from straight above on a point on a circle of radius 1, a shadow falls on the horizontal axis (the number line). When light is cast from straight to the side, a shadow falls on the vertical axis. When the point is at the place turned by the angle θ from 1, the length of the shadow on the horizontal axis is called cos θ (cosine theta), and the length of the shadow on the vertical axis is called sin θ (sine theta). When the shadow falls to the left of 0 or below it, a minus is attached to the length.

For example, when θ is 0 degrees the point is at 1, the horizontal shadow is 1 and the vertical shadow is 0. When θ is 90 degrees the point is at i, the horizontal shadow is 0 and the vertical shadow is 1. When θ is 180 degrees the point is at −1, the horizontal shadow is −1 and the vertical shadow is 0.

When the point goes on turning on the circle at the same speed, the horizontal shadow goes back and forth between 1 and −1. The vertical shadow goes back and forth in the same way, and moves 90 degrees behind the horizontal shadow. When the angle turned is put on the horizontal axis and the lengths of the shadows are lined up along it, the shape of a wave appears. These two waves are called the cos wave and the sin wave.

When the point is not on an axis, the lengths of the horizontal shadow and the vertical shadow (with the minus taken off) are the lengths of the two remaining sides of a right triangle whose hypotenuse is a radius of length 1. So, from the Pythagorean theorem, (cos θ)² + (sin θ)² = 1. When the point is on an axis, one shadow is 0 and the length of the other is 1, so the same formula holds.

<div class="microworld glow-card" data-microworld="euler-shadow" role="group" aria-label="Interactive figure: the shadow of a point turning on a circle draws a wave">
<p class="mw-title">Try it — the shadow of a point turning on a circle draws a wave</p>
<p class="mw-fallback">(This interactive figure runs on JavaScript. Where it does not run: when the point begins to turn on the circle from 1, the horizontal shadow (cos θ) goes back and forth from 1 to 0, −1, 0, 1, and the vertical shadow (sin θ) from 0 to 1, 0, −1, 0. Putting the angle turned on the horizontal axis and lining up the lengths of the shadows along it makes two waves, and the wave of the vertical shadow is 90 degrees behind the wave of the horizontal shadow.)</p>
</div>

## Euler's formula, which places the angle in the exponent

<!--OPEN-->

<a id="eu-formula"></a>Here one thing is changed in the way of measuring the angle. The circumference of a circle of radius 1 is 2π, about 6.28. Let us measure the angle turned by the distance the point has walked from 1 along the circle counterclockwise. When it has walked clockwise, a minus is attached to the distance.

90 degrees is the distance π/2, the 180 degrees of half a circle is the distance π, and the 360 degrees of a full circle is the distance 2π. From here on, θ is written in this distance.

Euler's formula is the following formula.

<p>e<sup>iθ</sup> = cos θ + i sin θ</p>

The cos θ + i sin θ on the right side is the point whose horizontal shadow is cos θ and whose vertical shadow is sin θ. That is, it is the point that has turned a distance θ from 1 along a circle of radius 1. The e on the left side is a number that is about 2.718. The formula says that this point on the circle can be written "e to the power iθ".

e to the power iθ cannot be read as "multiplying e iθ times". That it can be written in exponential form all the same is because the rule of exponents and the multiplication of turning numbers have the same form. Exponents have a rule that when powers of the same number are multiplied together, the exponents are added. For example, 2³ × 2² = 2⁵.

When turning numbers are multiplied together, the angles are added. When a number that turns by 30 degrees is multiplied by a number that turns by 60 degrees, it becomes a number that turns by 90 degrees. On the left side of Euler's formula too, e<sup>ia</sup> × e<sup>ib</sup> = e<sup>i(a + b)</sup>, and the distances turned are added within the exponent.

What kind of number e is, and why, when it is e, the angle turned becomes exactly the distance θ, is decided using calculus. The result can be seen in a figure as follows.

When θ is decided and n is made large, 1 + iθ/n is a number shifted ever so slightly (by just θ/n) vertically from 1, and its distance from 0 is almost 1. When 1 is multiplied by this number n times, the point turns little by little. As n is made larger, the place it arrives at draws near to the point at distance θ on the circle. That point is e<sup>iθ</sup>.

<div class="microworld glow-card" data-microworld="euler-compound" role="group" aria-label="Interactive figure: multiplying by 1 + iθ/n n times draws near to the point at distance θ on the circle">
<p class="mw-title">Try it — multiplying by 1 + iθ/n n times draws near to the point at distance θ on the circle</p>
<p class="mw-fallback">(This interactive figure runs on JavaScript. Where it does not run: θ is made π, half a circle, and 1 is multiplied by 1 + iπ/n n times. With n = 4 the place it arrives at is −2.32 + 1.2i, which is outside the circle. With n = 16 it is −1.35 + 0.05i, and with n = 100 it is −1.05; the larger n is made, the nearer it comes to −1 on the circle. −1 is e<sup>iπ</sup>.)</p>
</div>

<details><summary>More — e, and "multiplying by 1 + x/n n times"</summary>

e is a number decided as follows. Multiply together n copies of 1 + 1/n. For n = 1 it is 2, for n = 2 it is 1.5 × 1.5 = 2.25, for n = 12 about 2.613, for n = 100 about 2.705. As n is made larger, this value draws near to one number, 2.71828…. That number is e. It is the same as calculating how many times the original amount a deposit becomes after 1 year, when it bears 100% interest a year and the interest is added in n installments.

In the same way, the number that the product of n copies of 1 + x/n draws near to as n is made larger is written e<sup>x</sup>. When x is 2 or 3, the number decided in this way is the same as the number made by multiplying two or three e's together. With this way of deciding, iθ can also be put into x.

1 + iθ/n is the point at horizontal 1, vertical θ/n. When n is large enough, from the Pythagorean theorem, its distance from 0 is only very slightly larger than 1, and the angle it turns is, in distance, almost θ/n. Multiplied n times, the angles turned are added and become almost θ. The distance is the product of n copies of a number very slightly larger than 1, but as n is made larger it draws near to 1. For example, when θ = π, it is 1.05 at n = 100 and 1.005 at n = 1000. So the place it arrives at draws near to the point at distance θ on the circle of radius 1.

With positive numbers other than e too, if "the number to the power iθ" is decided in the same way, it becomes a point that turns on the circle. But the angle it turns does not agree with the distance θ. For example, 2 to the power iθ turns, in distance, by about 0.69 times θ. It is only with e that the angle turned agrees exactly with the distance θ.

The derivation often used in textbooks writes e<sup>x</sup>, cos θ and sin θ as expressions that go on adding powers of x or θ without limit (power series), puts iθ into x, and compares them. To state it rigorously, with either derivation, one needs a tool for confirming that there is just one value that is drawn near to as n is made larger (the limit). This page does not use that tool.

</details>

## Turning half a circle makes −1, and adding 1 makes 0

<!--OPEN-->

<a id="eu-identity"></a>Put the distance of half a circle, π, into the θ of Euler's formula. When the point turns half a circle from 1, it arrives at −1. The horizontal shadow is −1 and the vertical shadow is 0, so cos π = −1 and sin π = 0. So e<sup>iπ</sup> = −1. Adding 1 to both sides gives the following formula. This formula is called Euler's identity.

<p>e<sup>iπ</sup> + 1 = 0</p>

If you choose "θ = π" in the figure above and make n larger, you can see the place the point arrives at draw near to −1. In this formula the following five numbers each appear once.

<div class="tablefit">

| Number | What kind of number | What it is doing in this formula |
|---|---|---|
| e | About 2.718. The number that the product of n copies of 1 + 1/n draws near to as n is made larger | Writes the turning point in exponential form |
| i | The number that gives −1 when multiplied by itself. Multiplying by it turns by 90 degrees | Expresses, within the exponent, turning instead of stretching |
| π | About 3.14. The distance of half a circle of radius 1 | The distance turned. Half a circle |
| 1 | The number that changes nothing when one multiplies by it | The place where the turning begins. The number added to the −1 arrived at after turning half a circle |
| 0 | The number that changes nothing when one adds it | The place arrived at by adding. The center of the circle |

</div>

## How has Euler's formula been described until now?

<!--OPEN-->

🚧 Under construction.

## Where did the term Euler's formula come from?

<!--OPEN-->

🚧 Under construction.

## Why was the term Euler's formula singled out?

<!--OPEN-->

🚧 Under construction.

## Fine points hidden in the shadow of Euler's formula

<!--OPEN-->

🚧 Under construction.

## What does Euler's formula refer to within project design?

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

<a id="eu-more"></a>The answers of z<sup>n</sup> = 1 (the points that divide the circle into n equal parts), seen in the separate page "[What Is the Fundamental Theorem of Algebra?](fundamental-theorem-of-algebra-en.html)", can be written with Euler's formula as e<sup>2πik/n</sup> (k = 0, 1, …, n − 1).

The page that starts from the question of whether the Zen circle and the unit circle might be alike, lines things up again with the quaternions as the base, and opens up what Euler's identity had folded up, is "[What Euler's Identity Folded Up](euler-unfolded-en.html)". The parts that become visible when the same rotation is set beside the numbers that turn solid space (the quaternions), namely the axis of turning, dividing it half and half to the two sides, and the order of multiplying, are also in the supplement of that page.

That mathematicians have called Euler's identity beautiful, and research that looked into the activity of the brain when mathematicians see a formula and feel it to be beautiful, are in the chapter "The equation that mathematicians have called the most beautiful" of the reader "[What Is Beauty?](beauty-en.html#bt-euler)".

The manual entry for the function exp, which returns e<sup>z</sup> (definition, premises, examples, where it is used, cautions, related items), is in "[Connecting Math Functions to the Style of Man Pages](man-en.html#man-exp)".

Other mathematics in which complex numbers are involved is lined up in the contents page "[Contents: The Complex Plane](complex-plane-en.html)".
