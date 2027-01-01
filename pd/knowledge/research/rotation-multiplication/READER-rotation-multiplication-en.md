---
title: What Is the Multiplication of Rotations?
status: English edition of READER-rotation-multiplication.md, translated by Claude (2026-12-25, brought up to date on 2027-01-01) from the Japanese version last updated on 2026-12-31. The UML marks and the figure drawn from them stay on the Japanese page only. Links to pages without an English edition go to the Japanese page with "(in Japanese)". When the Japanese page changes, change this page in the same piece of work.
date: 2026-12-26
---

# What Is the Multiplication of Rotations?

<div class="reader-lead glow-card" id="ro-gist"><span class="reader-lead__label">In short</span>
<p>This page was written by Claude at pjdhiro's request; it explains, in order from the number line, the view that sees multiplication as rotation.</p>
<p>Question: In what sense is multiplication a rotation?</p>
<p>Answer for now: Multiplying by −1 turns by 180 degrees and multiplying by i turns by 90 degrees; rotations in solid space are calculated with quaternions, whose answers change with the order of multiplication.</p>
<p>Outline: The page begins from multiplying by −1 and the direction being reversed, goes on to i, to the imaginary axis, and to a value on an axis at right angles coming out as 0, and looks as far as turning a solid with quaternions.</p>
</div>

<p class="reader-summary__title">Overview</p>

<p class="reader-lead"><span class="reader-lead__label">Question</span>In what sense is multiplying a number a rotation?</p>

<div class="reader-lead"><span class="reader-lead__label">Current answer</span>
Multiplying a number by −1 or by i amounts to turning it around 0. How far it turns depends on the number one multiplies by. The numbers with i are lined up on the imaginary axis, which stands at right angles to the original number line (the real axis), and a point on the imaginary axis comes out as 0 when measured on the real axis.
</div>

<div class="tablefit cols-2">

| Number to multiply by | What happens |
|---|---|
| −1 | Turns by 180 degrees; the direction is reversed |
| i (the number that gives −1 when multiplied twice) | Turns by 90 degrees in the plane |
| Quaternions (numbers that use i, j and k) | Rotations in solid space can be calculated. Unlike in the plane, the answer changes with the order of multiplication |

</div>

In the other readers, the words "imaginary axis" and "multiplying by i turns by 90 degrees" appear. This page explains, in order from the number line, the view that sees multiplication as rotation. No knowledge of Mathematics III (a Japanese high-school course) is needed.

<details><summary>Key points — definition, this page's viewpoint, conditions under which it works</summary>

🚧 Under construction.

</details>

## How can the multiplication of rotations be provisionally defined?

<!--OPEN-->

🚧 Under construction.

## Multiplying by −1 reverses the direction

<!--OPEN-->

Multiplying 3 by −1 gives −3. On the number line, the distance from 0 stays 3, and only the direction is reversed.

This can be seen as having turned it by 180 degrees around 0. Multiply by −1 once more, and it turns another 180 degrees and comes back to 3.

<div class="microworld glow-card" data-microworld="neg-rotation" role="group" aria-label="Interactive: multiplying by −1 reverses the direction">
<p class="mw-title">Try it — multiply by −1, and the arrow turns</p>
<p class="mw-fallback">(This interactive figure runs on JavaScript. Where it does not run: multiply by −1 an arrow on the number line pointing from 0 to 3, and the arrow turns 180 degrees around 0 and points to −3. Its length stays 3. Multiply once more, and it turns another 180 degrees and comes back to 3.)</p>
</div>

## The number that gives −1 when multiplied twice, i

<!--OPEN-->

Divide 180 degrees into two turns, and one turn is 90 degrees. If there is a number that turns by 90 degrees when multiplied once, then multiplying by it twice turns by 180 degrees, which is the same as multiplying by −1. This number is written i. i × i = −1.

An ordinary number, multiplied by itself, gives 0 or more. i is not on the number line; it is a number outside the number line.

<div class="microworld glow-card" data-microworld="i-rotation" role="group" aria-label="Interactive: multiplying by i turns by 90 degrees">
<p class="mw-title">Try it — multiply by i, and it turns by 90 degrees</p>
<p class="mw-fallback">(This interactive figure runs on JavaScript. Where it does not run: multiply by i an arrow on the number line pointing from 0 to 1, and the arrow turns 90 degrees around 0 and points straight above 0. This is i, and it is outside the number line. Multiply by i once more, and it turns another 90 degrees and points to −1.)</p>
</div>

## The imaginary axis — an axis standing at right angles to the original number line

<!--OPEN-->

The numbers with i (i, 2i, 3i, …) are lined up straight above 0, at right angles to the original number line. This axis is called the imaginary axis, and the original number line is called the real axis. The two axes make a plane, and each point of the plane is a number. Multiply by i, and every point turns 90 degrees around 0.

<div class="microworld glow-card" data-microworld="complex-plane" role="group" aria-label="Interactive: the plane of the real axis and the imaginary axis">
<p class="mw-title">Try it — a point of the plane, and its horizontal and vertical values</p>
<p class="mw-fallback">(This interactive figure runs on JavaScript. Where it does not run: the point at 2 on the horizontal real axis and 1 on the vertical imaginary axis is the number 2 + i. Multiply this point by i, and it turns 90 degrees around 0 and moves to the point at −1 horizontally and 2 vertically, −1 + 2i.)</p>
</div>

## A value on the axis at right angles is 0 on the original axis

<!--OPEN-->

3i is the point 3 away from 0, straight above it. Measured on the real axis, it comes out as 0, the place reached by dropping straight down from this point to the real axis.

<div class="microworld glow-card" data-microworld="project-to-real" role="group" aria-label="Interactive: measuring on the real axis">
<p class="mw-title">Try it — raise the arrow, and measure it on the real axis</p>
<p class="mw-fallback">(This interactive figure runs on JavaScript. Where it does not run: an arrow of length 3 is raised from the real axis toward the imaginary axis. Measured at the point dropped straight down to the real axis, the value gets smaller little by little from 3, and becomes 0 at 90 degrees, straight up. The length of the arrow stays 3.)</p>
</div>

### A slanted arrow is measured with cos

Raise the arrow, and although its length is the same, the value measured on the real axis gets smaller. This value is found by length × cos(angle). cos (cosine) is the proportion of the length that remains on the real axis when one drops straight down to it from a slanted arrow.

Since cos 90 degrees = 0, an arrow standing straight up is 0 on the real axis. For a refresher on cos and sin as the horizontal and vertical position of the tip of a turned rod, see the chapter on trigonometric ratios of "[What is an angle?](angle-rotation.html#ar-ratio)" (in Japanese).

### It is similar to the height of a mountain on a map

It is similar to measuring the height of a mountain on a map. Height is the direction standing at right angles to the plane of the map. The mountain is there, but since the map has no direction of height, the part climbed straight up comes out as 0 on the map.

<div class="microworld glow-card" data-microworld="map-mountain" role="group" aria-label="Interactive: a map and a mountain">
<p class="mw-title">Try it — change the height of the mountain, and the view from above does not show the height</p>
<p class="mw-fallback">(This interactive figure runs on JavaScript. Where it does not run: a mountain seen from the side is placed above, and the mountain seen from above (a map) below. Change the height of the mountain, and in the view from the side the height changes. The view from above is the same at any height, and the height cannot be known from it.)</p>
</div>

When the other readers write "there is a value on the imaginary axis, and yet it is 0", they point to this form.

## Turning a solid — quaternions

<!--OPEN-->

The rotations so far were rotations in a plane. In a plane, the center of turning is the one point 0, and the direction of turning is only clockwise or counterclockwise. Whether one turns 30 degrees and then 60 degrees, or 60 degrees and then 30 degrees, the destination is the same 90 degrees.

In solid space (three dimensions), there are more ways of turning. Think of a book held in the hand. A book can be tipped forward, it can be tilted sideways, and it can be turned to face another way while lying on the desk. The axis of turning has three directions, and any direction in between can also be used as the axis.

### i, j, k and quaternions

To turn a solid, three numbers corresponding to the i of the plane are used. They are written i, j and k. Each of them gives −1 when multiplied twice.

i × i = −1, j × j = −1, k × k = −1

In solid space there is no simple correspondence, as there is in the plane, by which multiplying by i once turns by 90 degrees.

A number that combines four things, 1 and these i, j and k, is called a quaternion. The direction of the axis and the angle of the turn determine one quaternion, and with that quaternion the orientation of the solid can be calculated. Quaternions are also used in games, when a character or the viewpoint is turned.

### The answer changes with the order of multiplication

i × j = k, j × i = −k

Even with the same i and j, the answer changes depending on which is multiplied first. The destination of rotations of a solid also changes with their order. Tipping a book forward by 90 degrees and then turning it 90 degrees to the right, and turning it 90 degrees to the right and then tipping it forward by 90 degrees, end with different faces toward the front.

<div class="microworld glow-card" data-microworld="quaternion-order" role="group" aria-label="Interactive: the destination changes with the order">
<p class="mw-title">Try it — even with the same two rotations, the orientation changes with the order</p>
<p class="mw-fallback">(This interactive figure runs on JavaScript. Where it does not run: the cube on the left is turned "90 degrees forward, then 90 degrees to the right", and the cube on the right "90 degrees to the right, then 90 degrees forward". Even with the same two rotations, when the order is changed, a different face ends up at the front.)</p>
</div>

<details><summary>Note — k and −k stand for the same rotation</summary>

As rotations of a solid, the answers of i × j and j × i (k and −k) stand for one and the same rotation, because a quaternion and its negative represent the same rotation. What changes its destination with the order is a rotation like those in the example of the book.

</details>

## How has the multiplication of rotations been described until now?

<!--OPEN-->

🚧 Under construction.

## Where did the term multiplication of rotations come from?

<!--OPEN-->

🚧 Under construction.

## Why was the term multiplication of rotations singled out?

<!--OPEN-->

🚧 Under construction.

## Fine points hidden in the shadow of the multiplication of rotations

<!--OPEN-->

🚧 Under construction.

## What does the multiplication of rotations refer to within project design?

<!--OPEN-->

🚧 Under construction.

## How to do it

<!--OPEN-->

- **Multiplying by −1**: turning by 180 degrees and reversing the direction.
- **Multiplying by i**: turning by 90 degrees.

What to do in what order is 🚧 under construction.

## Held questions

<!--OPEN-->

🚧 Under construction.

## Readers in which the words of this page appear

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="love-driven-dev-en.html">
<img class="reader-linkcard__thumb" src="../assets/ogp/love-driven-dev-dark.jpg" alt="" width="1200" height="630" loading="lazy">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">What I Want to Call Love-Driven Development β</span><span class="reader-linkcard__sub">In the chapter "When signals and thoughts part, one feels a lack", the bodily sense of Kesson-Driven Thinking is likened to "an intuition that has a value on the imaginary axis and yet is 0 in cognition".</span><span class="reader-linkcard__url">project-design-theory/reader/love-driven-dev-en.html</span></span>
</a>
<a class="reader-linkcard glow-link" href="three-and-seven-en.html">
<img class="reader-linkcard__thumb" src="../assets/thumbs/project-design.jpg" alt="" width="720" height="378" loading="lazy">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">Why Are Only 3 and 7 Special?</span><span class="reader-linkcard__sub">Looks at the number of people, using the different ways in which real numbers, complex numbers and quaternions turn.</span><span class="reader-linkcard__url">project-design-theory/reader/three-and-seven-en.html</span></span>
</a>
</div>

## About this page

<!--OPEN-->

🚧 Under construction.

## Sources

<!--OPEN-->

🚧 Under construction.
