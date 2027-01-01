---
title: "Connecting Math Functions to the Style of Man Pages"
status: English edition of READER-man.md, translated by Claude (2026-12-29, brought up to date on 2027-01-01) from the Japanese version last updated on 2026-12-29. The version it was translated from is recorded in docs/en-editions/translated-from.tsv. The UML marks and the figure drawn from them stay on the Japanese page only. Links to pages without an English edition go to the Japanese page with "(in Japanese)". When the Japanese page changes, change this page in the same piece of work.
date: 2026-12-29
---

# Connecting Math Functions to the Style of Man Pages

<div class="reader-lead glow-card" id="man-gist"><span class="reader-lead__label">In short</span>
<p>On this page Claude, at pjdhiro's request, connects functions in mathematics with the way man pages (the manuals for computer commands) are written, and makes a manual entry for each function.</p>
<p>Question: when a function in mathematics is written in the form of a manual entry, like a computer command, what comes into view?</p>
<p>Answer for now: with exp(z), default values that are in place without being written in the formula come into view, such as the axis of rotation and the order of multiplication.</p>
<p>Outline: the page settles the order of the headings of an entry, writes exp(z) in that form, and lists the entries that are not written yet.</p>
</div>

<p class="reader-summary__title">Overview</p>

At the end of the page "[What Euler's identity folded up](euler-unfolded-en.html#eo-help)", Claude added what had been unfolded on that page to the manual entry for the function exp. On reading that entry, pjdhiro said this.

<strong>pjdhiro's view (translated by Claude):</strong> I'd like something where you gather descriptions like this and call them up as the man of humankind. It's humor, but wouldn't it be good for an LLM?

man is an arrangement in which, when you type something like "man exp" on a computer, the manual entry for that command or function comes up. This page lines up functions in mathematics so that they can be looked up in that form. At present one entry, exp(z), is written.

<p class="reader-lead"><span class="reader-lead__label">Question</span>Would it not be handy if functions in mathematics, too, could be looked up in a manual, like computer commands? When they are written in the form of such an entry, what comes into view?</p>

<div class="reader-lead"><span class="reader-lead__label">Current answer</span>
When a function is written in the form of a manual entry, default values that are in place without being written in the formula come into view. For exp(z), these are the axis of rotation and the order of multiplication. As long as the function is used only on the plane, nothing goes wrong if they are left unwritten, so ordinary manuals tend not to write them. The entries are written in plain text only, and each makes sense on its own, so both people and AI (LLMs) can look them up.
</div>

## How to read an entry

<!--OPEN-->

<a id="man-howto"></a>Every entry uses the following headings, in this order. Headings that a function does not need are left out, and headings that only that function needs (such as "Period" for exp) are added.

<div class="tablefit cols-2">

| Heading | What is written |
|---|---|
| First line | The name of the function, what it takes and what it returns |
| Definition | The formula or rule that determines the function |
| What it does | What the returned value does on the plane or the number line |
| Assumptions (defaults left out) | What is in place without being written in the formula. As long as the function is used only on the plane, nothing goes wrong if it is left unwritten, so ordinary manuals tend not to write it |
| Examples | The value put in, and the value returned |
| Where it is used | Situations in which the function has been used |
| Cautions | Points that are easily misread |
| See also | Functions that are good to look up together |
| Pages to read in detail | Pages within this site that explain the function |

</div>

## exp(z)

<!--OPEN-->

<a id="man-exp"></a>This is the exponential function for complex numbers. Euler's identity, e<sup>iπ</sup> + 1 = 0, corresponds to the single line saying that when iπ is put into this function, −1 is returned.

This entry takes the form of additions to something that came before. What came before is content written, in separate places, in the longer explanations of mathematical libraries and textbooks (Exp in the Wolfram Language, man exp(3) in C, textbooks of complex analysis and so on).

To that was added what was unfolded on the page "[What Euler's identity folded up](euler-unfolded-en.html#eo-help)". <span class="help-add">The colored lines</span> are the additions.

<pre class="help-doc" id="man-exp-doc"><b>exp(z)</b>
  Takes a complex number z and returns e to the power z.

  Definition
    e ≈ 2.71828. For a real number x, e^x is the limit of (1 + x/n)^n as n is made larger without end.
    For a complex number z too, e^z can be defined as the limit of the same formula, (1 + z/n)^n.

  For complex numbers
    If z = a + ib (a and b real), then e^z = e^a (cos b + i sin b).
    e^a is the magnitude, and cos b + i sin b is a direction of magnitude 1 (the angle b is the phase).

<span class="help-add">  What it does</span>
<span class="help-add">    When the returned value is multiplied with other numbers, it stretches the whole plane about the origin by a factor of e^a and turns it counterclockwise by the angle b.</span>
<span class="help-add">    If a = 0, it only turns and does not stretch (the value moves on the circle of radius 1).</span>

<span class="help-add">  Why the base is e</span>
<span class="help-add">    If the base is a positive number c other than 1, c^(iθ) = e^(iθ ln c) (ln c is the real logarithm; the principal value of the power is taken) moves on the circle of radius 1 at speed |ln c|</span>
<span class="help-add">    (if c < 1 it goes the other way round; if c = 2 the speed is about 0.69).</span>
<span class="help-add">    Only when the base is e is the speed exactly 1 counterclockwise, so that θ is itself the (signed) distance along the circle.</span>
    Also, only when the base is e does differentiation give back the function itself (the derivative of e^x is e^x).

<span class="help-add">  Assumptions (defaults left out)</span>
<span class="help-add">    Axis of rotation: the depth direction, perpendicular to the plane. Complex numbers have no place to put an axis, so it does not appear in the formula.</span>
<span class="help-add">    Order of multiplication: with complex numbers the result is the same when the order is swapped, so the order does not appear in the formula.</span>
<span class="help-add">    To rotate in three dimensions, write the axis as a pure imaginary quaternion u of length 1 (u² = −1) and, with q = e^(uθ/2),</span>
<span class="help-add">    sandwich the pure imaginary quaternion v (the position): q on the left, q⁻¹ on the right (v' = q v q⁻¹).</span>
<span class="help-add">    There, swapping the order of multiplication can change the result.</span>
<span class="help-add">    The rotation itself comes back after one turn, θ = 2π, but the number that rotates, q, is −1 after one turn and returns to 1 only after two turns (θ = 4π).</span>

  Period
    e^(z + 2πi) = e^z. Each time one moves 2π in the imaginary direction, the same value comes back.
<span class="help-add">    Read as an amount of turning: 0 turns, 1 turn, 2 turns … all come to the same point.</span>
<span class="help-add">    So the inverse function, log, gives values that differ by 2πi for each turn made, and is not determined as a single value.</span>

  Examples
    exp(0) = 1　　exp(iπ) = −1　　exp(2πi) = 1
<span class="help-add">    exp(iπ) is half a turn, exp(2πi) is one turn. Halving the exponent turns one turn into half a turn.</span>
<span class="help-add">    Euler's identity, e^(iπ) + 1 = 0, is exp(iπ) = −1 with the −1 moved to the left side, so that 1 and 0 are also in the formula.</span>

<span class="help-add">  What it does not return</span>
<span class="help-add">    e^z is not 0 for any z (because e^z × e^(−z) = 1). The value is always finite.</span>

<span class="help-add">  On a sphere (stereographic projection)</span>
<span class="help-add">    Take a sphere of radius 1 and a plane that passes through its equator. Map each point of the plane to where the line joining it with the north pole meets the sphere, other than at the north pole. Then</span>
<span class="help-add">    0 comes to the south pole, and the circle of radius 1 comes to the equator. The one point ∞ added to the plane comes to the north pole.</span>
<span class="help-add">    Values with a = 0 (the circle of radius 1) go round the equator. As a becomes large without limit in the negative direction (a → −∞), e^z comes closer to 0 (the south pole);</span>
<span class="help-add">    as a becomes large without limit in the positive direction (a → +∞), it comes closer to ∞ (the north pole). It arrives at neither.</span>

<span class="help-add">  Read as a map (Mercator projection)</span>
<span class="help-add">    If z = a + ib is seen as a point on a ship's chart (Mercator projection) of a sphere of radius 1, exp translates the chart into the plane.</span>
<span class="help-add">    The horizontal b is taken as longitude, and the vertical a as log tan(π/4 + latitude/2) (both angles in radians).</span>
<span class="help-add">    The vertical a is translated into the magnitude e^a and the horizontal b into rotation, and horizontally every 2π points to the same place.</span>

  Where it is used
    Differential equations (where the rate of growth is proportional to the present amount), probability and statistics (the normal distribution).
    Waves, alternating-current circuits (phasors), signal processing (the Fourier transform), change over time in quantum theory, <span class="help-add">rotation in three dimensions (exp extended to quaternions)</span>.

  Cautions
    For complex numbers, (e^z)^w = e^(zw) does not always hold.
    For example, when z = 2πi and w = 1/2, the left side is (e^(2πi))^(1/2) = 1^(1/2),
    and the value ordinarily chosen (the principal value) is 1. The right side is e^(πi) = −1, so they disagree.
    The complex log in many libraries returns just one of the possible values (the principal value), settling on one choice of how many turns were made.
    The imaginary part of the principal value is greater than −π and at most π.
    In libraries that distinguish signed zeros, coming from the lower side of the negative real axis gives −π.
    log 0 is undefined.
    The real exp(x), in double precision, is too large to be expressed as a finite number when x is greater than about 709.78, and
    in the ordinary rounding mode (rounding to the nearest number), depending on the library, it either returns infinity (some also raise an overflow flag)
    or gives an overflow error. In other rounding modes, the largest finite number may be returned.
    Conversely, when x is smaller than about −745.13, in the ordinary rounding mode the result is too small and 0 is returned (underflow).

  See also
    log (the inverse function), sin, cos, powers<span class="help-add">, rotation by quaternions q v q⁻¹</span></pre>

<p>Pages to read in detail:</p>

- [Euler's formula](euler-formula.html) (in Japanese): explains, in words that can be read with junior high school mathematics, that e<sup>iθ</sup> is the point reached by going a distance θ round the circle of radius 1 (definition and explanation).
- [What Euler's identity folded up](euler-unfolded-en.html): starting from the question of whether the Zen circle and the unit circle are alike, it starts from the unit circle, then looks at the identity again in terms of quaternions to unfold it, and checks the assumptions (the axis of rotation, the order of multiplication, the rotating number that comes back after two turns) and the views on the sphere and on the map. The colored lines of this entry come from here.
- [What is an angle?](angle-rotation.html) (in Japanese): a review that reads an angle as an amount of turning.
- [Reading the Zen circle with high-school math](zen-circle-hs.html) (in Japanese): follows, with high school mathematics only, that the turning is counterclockwise at speed 1 only when the base is e, and the view on the sphere.

<details><summary>More — code for checking the numbers of the entry on the spot</summary>

Of the numbers in the entry above, those that can be checked by calculation are checked with JavaScript. Rewrite the code and press "Run" to try other values as well.

<div class="code-run">

```
// Write the complex number a + ib as the pair [a, b], and return e^(a+ib) = e^a (cos b + i sin b)
function exp([a, b]) {
  return [Math.exp(a) * Math.cos(b), Math.exp(a) * Math.sin(b)];
}
const r = (v) => v.map((x) => +x.toFixed(6) + 0); // + 0 turns −0 into 0

console.log("exp(iπ)  =", r(exp([0, Math.PI])));      // half a turn gives −1
console.log("exp(2πi) =", r(exp([0, 2 * Math.PI])));  // one turn gives 1

// Period: z and z + 2πi give the same value
console.log(r(exp([0.3, 1.2])), r(exp([0.3, 1.2 + 2 * Math.PI])));

// With base c, the signed speed on the circle (angular velocity) is ln c (negative means the other way round; the speed is its absolute value)
for (const c of [2, Math.E, 10, 0.5]) {
  console.log("base", +c.toFixed(4), "angular velocity", +Math.log(c).toFixed(4));
}

// (1 + z/n)^n comes closer to e^z as n is made larger (z = iπ)
function mul([a, b], [c, d]) { return [a * c - b * d, a * d + b * c]; }
for (const n of [4, 16, 100, 10000]) {
  let p = [1, 0];
  for (let k = 0; k < n; k++) p = mul(p, [1, Math.PI / n]);
  console.log("n =", n, r(p));
}

// The boundary of exp(x) that double precision can express
console.log("boundary x =", Math.log(Number.MAX_VALUE), Math.exp(709.79));
```

</div>

</details>

## Entries not written yet

<!--OPEN-->

<a id="man-todo"></a>The following entries are under construction.

- log(z) (under construction): the inverse function of exp. Values open out by the number of turns made.
- Repetition of z ↦ z² + c (under construction): the formula that draws Julia sets. The page "[The Entrepreneur's Recurrence Relation, and Julia Sets](julia-potential-en.html)" uses it.
- q v q⁻¹ (under construction): the formula that rotates in three dimensions with quaternions.
