---
title: "What Is an Orthogonal Axis?"
status: English edition of READER-orthogonal-axis-tools.md, translated by Claude (2027-01-01) from the Japanese version last updated on 2026-12-31. The version it was translated from is recorded in docs/en-editions/translated-from.tsv. The UML marks and the figure drawn from them stay on the Japanese page only. Links to pages without an English edition go to the Japanese page with "(in Japanese)". When the Japanese page changes, change this page in the same piece of work.
date: 2027-01-01
---

# What Is an Orthogonal Axis?

<div class="reader-lead glow-card" id="oa-gist"><span class="reader-lead__label">In short</span>
<p>On this page Claude, at pjdhiro's request, checks original sources and the mathematics, explains the concept of an orthogonal axis, and lines up in a list the tools that handle one.</p>
<p>Question: were the natural logarithm and e, from the very start, tools for handling an orthogonal axis?</p>
<p>Answer for now: no circle is found in the origin of the name, but in mathematics e bears on the orthogonal axis as the base that makes 1 the speed of turning in the right-angled direction that i gives rise to.</p>
<p>Outline: from how the question began and the history of the "natural" logarithm, the page looks at the circle and the hyperbola, the workings of i and e, and the nature of the vertical unit, follows the tools and where they came from, and at the end compares what orthogonality is decided on the basis of.</p>
</div>

<p class="reader-summary__title">Overview</p>

<p class="reader-lead"><span class="reader-lead__label">Question</span>Were the natural logarithm and e, from the very start, tools for handling the axis orthogonal to the plane of the circle? What other tools are there that handle an orthogonal axis?</p>

<div class="reader-lead"><span class="reader-lead__label">Current answer</span>
Checked against original sources, the name "natural" was used as a pair with the "tabular" logarithm, whose base is 10. In the same supplement Mercator also used this logarithm for the quadrature of the hyperbola. Later Euler explained, as the reason for the name, that it can express the quadrature of the hyperbola. In the places checked in the texts of those who gave the name, no mention of circles or imaginary numbers is found, and it was after the name had come into use that this logarithm was tied to the arc of the circle by imaginary numbers. In mathematics, what gives rise to the right-angled direction is i, and e is the base that makes the speed of turning in that direction exactly 1. Besides the imaginary axis of the complex numbers, there are many tools that handle an axis crossing the number line at a right angle, such as the three imaginary axes of the quaternions and the turning arrows of alternating current.
</div>

At the head of each passage a mark is placed to show which of the following it is: <span class="step-mark">View</span> (pjdhiro's question, and this page's reading), <span class="step-mark step-mark--math">In mathematics</span> and <span class="step-mark step-mark--math">In history</span>. The "plain words" lines in the list of tools are rewordings written by Claude for people who do not come in by way of the number line, and are not meant as assertions of mathematics. Translations from the original sources are by Claude.

"Orthogonal" has a different meaning for each tool. Besides the ordinary right angle (Euclidean orthogonality), there are the orthogonality of time and space (Minkowski orthogonality) and the orthogonality of functions to each other. Position and momentum are a "pair" that is something other than orthogonal (a symplectic pair). The list also says which meaning of orthogonality it is, or whether it is a pair.

A review of how multiplying by i turns by 90 degrees and multiplying by −1 turns by 180 degrees is in the readers "[What Is the Multiplication of Rotations?](rotation-multiplication-en.html)" and "[What Is an Angle?](angle-rotation-en.html)".

<details><summary>Key points — definition, this page's viewpoint, conditions where it works</summary>

🚧 Under construction.

</details>

## How can an orthogonal axis be provisionally defined?

<!--OPEN-->

🚧 Under construction.

## How the question began: on hearing the name "natural"

<!--OPEN-->

<a id="oa-start"></a>At the close of the reader "[What Euler's Identity Folded Up](euler-unfolded-en.html)" a question remains: what was the origin of e coming to be called the "base of the natural logarithm"? Claude looked into that origin and answered that the natural logarithm was found from the area under the hyperbola y = 1/x (this answer was lacking in places, as the next chapter shows). At that point pjdhiro asked the following.

<strong>pjdhiro's question (translated by Claude):</strong> Wasn't that, from the very start, a tool for handling the plane? For handling the axis orthogonal to the plane of the circle. Like the imaginary axis.

pjdhiro then goes on to speak of the grouping under which to look at this question.

<strong>pjdhiro's view (translated by Claude):</strong> Looking at them under the grouping of tools that handle an orthogonal axis is very important. Also for the sake of people who do not feel at home in a number-line view of the world.

This page lines up tools under this grouping. Along with that, it lines up facts that give the question a footing, from the two sides of history and mathematics. On the side of history, it looks at whether those who gave the name wrote about circles or an orthogonal axis. On the side of mathematics, it looks at what e and i each do.

## The "natural" logarithm, and the area of the hyperbola

<!--OPEN-->

<a id="oa-name"></a><span class="step-mark step-mark--math">In history</span>They are lined up here in the order that could be checked against original sources.

- The first logarithms were numbers that Napier (1614) attached to the sines of a circle. The definition has the form "the logarithm of each sine is the number that …", and the tables are made of columns that line up sines and logarithms. Imaginary numbers do not appear.
- After that, it was found that the area under a hyperbola does the work of a logarithm. Saint-Vincent (1647) showed that if the divisions along the asymptote are in geometric progression, the areas of the segments of the hyperbola are equal. De Sarasa (1649) wrote that those areas "can stand in for logarithms".
- The name "natural" logarithm appears in Mercator's supplement (1668), as a "small table for turning natural logarithms into tabular ones". "Natural" was a word paired with the "tabular" logarithm, whose base is 10. In the same supplement Mercator shows by examples the quadrature of the hyperbola using this logarithm. In the same year Collins, in a text introducing a book by Gregory, writes of the logarithm of the hyperbola.
- Euler wrote e as "the number whose hyperbolic logarithm is 1" (a letter of 1731, and the *Mechanica*, 1736). In §122 of the *Introductio in analysin infinitorum* (1748) Euler writes that logarithms with this base are called "natural, or hyperbolic, logarithms", because they can express the quadrature of the hyperbola.

<span class="step-mark step-mark--math">In history</span>In the places checked in the texts of those who gave the name, no mention of circles or imaginary numbers is found. Sentences tying the circle and the natural logarithm by imaginary numbers come out after the name had been given.

- Johann Bernoulli (a letter of 1702) wrote that "imaginary logarithms should be taken as sectors of a real circle".
- Cotes (1714) expressed the arc of a circle as the "measure" of an imaginary ratio multiplied by √−1. Just before this Cotes adds "in an inexplicable way". Written as a formula of today, it corresponds to ix = ln(cos x + i sin x) (as the principal value).
- Euler wrote, in §138 of the *Introductio in analysin infinitorum*, e<sup>+v√−1</sup> = cos v + √−1 sin v. This means that the base e of the natural logarithm placed in §122 was tied, within the same book, to the sine and cosine of the circle.

<span class="step-mark">View</span>The "from the very start" of pjdhiro's question can be read in two ways. One is whether those who gave the name intended it so. The other is whether the tool itself had such a nature to begin with. For the first reading, as the order above shows, no source is found within the range checked. For the second reading, there is the mathematics of the next two chapters. Under which reading the question is to be held is left open.

<details><summary>Sources</summary>

Translations from the original sources are by Claude. Many of the quotations were checked against the OCR text of the copies.

- Napier, *Mirifici logarithmorum canonis descriptio* (1614), Definition 6 of Book 1, chapter 1 (the logarithm of a sine) ([copy on the Internet Archive](https://archive.org/details/mirificilogarit00napi)).
- Saint-Vincent, *Opus geometricum quadraturae circuli et sectionum coni* (1647), Book 6 "On the hyperbola", Proposition 109 (volume 2, p. 586. The areas of segments of the hyperbola) ([copy on the Internet Archive, volume 2](https://archive.org/details/bub_gb_a2CNnQIklsgC)).
- De Sarasa, *Solutio problematis a R. P. Marino Mersenno Minimo propositi* (1649), "these areas can stand in for logarithms" ([copy on the Internet Archive](https://archive.org/details/bub_gb_X2BuaNIVZyMC)).
- Mercator, *Logarithmotechnia* (1668) ([copy on the Internet Archive](https://archive.org/details/bim_early-english-books-1641-1700_logarithmotechnia-_mercator-nicolaus_1668)), and the "small table for turning natural logarithms into tabular ones" on p. 761 of the supplement printed in the same year in [Philosophical Transactions vol. 3, no. 38, pp. 750–764](https://doi.org/10.1098/rstl.1668.0034) ([copy on the Internet Archive](https://archive.org/details/paper-doi-10_1098_rstl_1668_0034)).
- Collins's text introducing Gregory's book: the words "Hyperbolical Logarithme of the Numb. 2" in it, in [Philosophical Transactions vol. 3, no. 33, pp. 640–644](https://doi.org/10.1098/rstl.1668.0008) (1668) ([copy on the Internet Archive](https://archive.org/details/paper-doi-10_1098_rstl_1668_0008)).
- Euler's manuscript E853 of 1727/28, "for the number whose logarithm is 1, e is written" (from p. 800 of volume 2 of the posthumous works of 1862) ([Euler Archive](https://scholarlycommons.pacific.edu/euler-works/853/)).
- Euler's letter to Goldbach dated 25 November 1731 (letter XV, p. 58, in volume 1 of the correspondence edited by Fuss, 1843), "e here denotes the number whose hyperbolic logarithm is 1" ([copy on the Internet Archive](https://archive.org/details/bub_gb_ZT6u1fau4zUC)).
- Euler, *Mechanica*, volume 1 (1736), §171, "e is the number whose hyperbolic logarithm is 1" ([Euler Archive](https://scholarlycommons.pacific.edu/euler-works/15/)). *Introductio in analysin infinitorum*, volume 1 (1748), §122 (natural, or hyperbolic, logarithms) and §138 (e<sup>+v√−1</sup> = cos.v + √−1.sin.v) ([Euler Archive](https://scholarlycommons.pacific.edu/euler-works/101/)).
- An extract from Johann Bernoulli's letter dated 5 August 1702. Checked in volume 1 of the collected works of 1742, No. 70, p. 400 ([copy on the Internet Archive](https://archive.org/details/bub_gb_JIyE5FgkdscC)). The first printing of 1702 has not been checked.
- Cotes, "Logometria" ([Philosophical Transactions vol. 29, 1714](https://doi.org/10.1098/rstl.1714.0002), "in an inexplicable way" on p. 32) ([copy on the Internet Archive](https://archive.org/details/paper-doi-10_1098_rstl_1714_0002)).

</details>

## The circle and the hyperbola carry over to each other when y is replaced with iy

<!--OPEN-->

<a id="oa-hyper"></a><span class="step-mark">View</span>If the natural logarithm was found from the area of a hyperbola, it may have been, from the very start, a tool for handling figures on the plane. Let us line up the circle and the hyperbola under the same items.

<span class="step-mark step-mark--math">In mathematics</span>When the coordinates are widened to complex numbers and the y in the equation of the circle x² + y² = 1 is replaced with iy, it becomes the equation of the hyperbola x² − y² = 1. What carry over to each other are the two equations; it is not that real points move to real points. The two line up in the same form, as follows.

<div class="tablefit">

| Item | Circle | Hyperbola |
|---|---|---|
| Equation | x² + y² = 1 | x² − y² = 1 |
| Point on the curve | (cos θ, sin θ) | (cosh u, sinh u) |
| Area of the sector joined to the origin | θ/2 | u/2 |
| Name of θ and u | angle of the circle | angle of the hyperbola |
| How each carries over to the other | cos(iu) = cosh u, sin(iu) = i sinh u | cosh(iθ) = cos θ, sinh(iθ) = i sin θ |

</div>

The area under the hyperbola y = 1/x from 1 to t is ln t (t > 1. For 0 < t < 1 it takes a negative value, as a signed area). Only the logarithm whose base is taken as e agrees with this area just as it is. If the base is b, log<sub>b</sub> t = ln t / ln b, which is 1/ln b times the area.

If y = 1/x is reflected in the line y = x, then turned clockwise by 45 degrees, and its lengths are multiplied by 1/√2, it becomes the hyperbola x² − y² = 1. The point (t, 1/t) on y = 1/x then moves to (cosh(ln t), sinh(ln t)).

That is, the area ln t under y = 1/x becomes, just as it is, the angle u of the hyperbola. It is the same form as in the circle, where twice the area of the sector becomes the angle θ.

On the side of the circle too, the same natural logarithm measures the angle of the circle, as ln(cos θ + i sin θ) = iθ (principal value, −π < θ ≤ π). The natural logarithm is the logarithm that measures both the angle of the hyperbola and the angle of the circle without any extra constant.

<span class="step-mark step-mark--math">In history</span>That these two (that the same logarithm measures the angle of the hyperbola and the angle of the circle) were tied by one formula came, as seen in the previous chapter, after the name had been given.

<details><summary>More — turning y = 1/x to make x² − y² = 1</summary>

- For xy = 1, the area of the sector joining the origin with (1, 1) and (t, 1/t) equals the area ln t under the curve (the triangles at both ends each have an area of 1/2 and cancel each other).
- When xy = 1 is turned clockwise by 45 degrees it becomes X² − Y² = 2. When the lengths are further shrunk to 1/√2 times it becomes x² − y² = 1 (the area becomes 1/2 times). If it is turned and then shrunk without reflecting, the point (t, 1/t) comes to (cosh(ln t), −sinh(ln t)). If it is first reflected in the line y = x, it comes to (cosh(ln t), sinh(ln t)). What the reflection changes is only the direction (sign) of the angle; the size of the area does not change.
- When reflected, turned and shrunk, the point (t, 1/t) moves to x = (t + 1/t)/2, y = (t − 1/t)/2. These are cosh(ln t) and sinh(ln t) themselves.
- Because of the shrinking the area becomes 1/2 times, and the area of the sector becomes (ln t)/2. Since the area of the sector of the hyperbola is u/2, u = ln t.
- ln(cos θ + i sin θ) = iθ on the side of the circle holds when the principal value (−π < θ ≤ π) is taken. Adding 2π to θ gives the same point, so the values of the complex logarithm line up at every 2πi.

</details>

<details><summary>More — run this calculation on the spot and check it</summary>

It adds up the area with fine trapezoids and compares it with ln t, and sees whether the place where the point (t, 1/t) arrives when reflected, turned and shrunk is the same as cosh(ln t) and sinh(ln t).

<div class="code-run">

```
// Add up the area under y = 1/x from 1 to t with fine trapezoids
const area = (t, n = 100000) => {
  let s = 0;
  const h = (t - 1) / n;
  for (let k = 0; k < n; k++) {
    const x0 = 1 + k * h, x1 = x0 + h;
    s += ((1 / x0 + 1 / x1) / 2) * h;
  }
  return s;
};
for (const t of [2, 5, 10]) {
  // Where the point (t, 1/t) goes when reflected in the line y = x, turned clockwise by 45 degrees and shrunk to 1/√2 times
  const x = (t + 1 / t) / 2, y = (t - 1 / t) / 2;
  console.log("t =", t,
    "| area", area(t).toFixed(6), "ln t", Math.log(t).toFixed(6),
    "log2 t", Math.log2(t).toFixed(6),
    "| x² − y²", (x * x - y * y).toFixed(6),
    "| x", x.toFixed(6), "cosh(ln t)", Math.cosh(Math.log(t)).toFixed(6),
    "| y", y.toFixed(6), "sinh(ln t)", Math.sinh(Math.log(t)).toFixed(6));
}
```

</div>

</details>

## What gives rise to the right angle is i, and e makes the speed of turning 1

<!--OPEN-->

<a id="oa-role"></a>If e comes out in both the circle and the hyperbola, is it e that sets up the orthogonal axis? Let us look separately at what e and i each do.

<span class="step-mark step-mark--math">In mathematics</span>Differentiating e<sup>iθ</sup> by θ gives i e<sup>iθ</sup>. The direction of motion is the present position [multiplied by i](rotation-multiplication-en.html), that is, the direction turned by 90 degrees from the position, and the speed is 1. e<sup>iθ</sup> [turns on the unit circle at speed 1](euler-formula-en.html).

If the base is changed to b (b > 0, b ≠ 1), it becomes b<sup>iθ</sup> = e<sup>iθ ln b</sup> (when the principal value is taken). This too turns on the unit circle, but its speed is |ln b|. The only base that turns counterclockwise at speed 1 is e (1/e turns the other way at speed 1).

Divided as e<sup>x + iy</sup> = e<sup>x</sup> · e<sup>iy</sup>, the real direction x becomes the stretching and shrinking of size, and the imaginary direction y becomes rotation. The two work separately, on two axes that are orthogonal. But this dividing into size and rotation happens with any base c > 0 (c ≠ 1). It divides as c<sup>x + iy</sup> = c<sup>x</sup> · c<sup>iy</sup>, and only the angle turned becomes y ln c.

The generally well-known workings of the logarithm, that it turns multiplication into addition, and that an exponential curve becomes a straight line on a semi-logarithmic graph, also hold whether the base is 2 or 10. The difference between bases is only a constant multiple.

What happens only with e is that the scale comes out at exactly 1 (the slope of eˣ is exactly 1 at x = 0). That the speed of turning on the circle becomes 1, and that the angle of the hyperbola becomes u = ln t, are both expressions of the same "the scale comes out at 1".

To sum up, what gives rise to the right-angled direction is not e but i. The exponential function of e turns multiplying by i into a smooth flow. e is the base at which the speed of that flow is exactly 1.

<span class="step-mark">View</span>If this division of roles is applied to pjdhiro's question, the question may be reread as follows. This is this page's reading.

- It was i that set up the orthogonal axis; could it be that e is the tool that has gone on being called to the side of i, as the scale that measures motion in that orthogonal direction at "a speed of 1"?
- In both the area of the hyperbola and the rotation of the circle, e plays the same role (the scale that measures the angle without an extra constant). The name began to be used alongside the quadrature of the hyperbola, but could it be that the role of e was to measure two kinds of angle on the plane (the angle of the circle and the angle of the hyperbola) on the same scale?

Of neither reading can it be said that those who gave the name intended it so. Intention, and readings made afterwards, are kept apart.

<details><summary>More — checking on the spot the speed of turning when the base is changed</summary>

Taking b<sup>iθ</sup> = cos(θ ln b) + i sin(θ ln b), it divides the distance between the two points before and after moving along the unit circle, when θ is advanced a little, by the increase in θ (the smaller the increase, the closer this comes to the distance travelled divided by it).

<div class="code-run">

```
// The speed and direction in which b^{iθ} (principal value) of base b turns on the unit circle
for (const b of [2, Math.E, 10, 1 / Math.E]) {
  const p = (th) => [Math.cos(th * Math.log(b)), Math.sin(th * Math.log(b))];
  const d = 1e-6;
  const [x1, y1] = p(0), [x2, y2] = p(d);
  console.log("b =", b.toFixed(4),
    "| speed", (Math.hypot(x2 - x1, y2 - y1) / d).toFixed(4),
    "| |ln b|", Math.abs(Math.log(b)).toFixed(4),
    "|", y2 > 0 ? "counterclockwise" : "clockwise");
}
```

</div>

- If a branch other than the principal value is taken, b<sup>iθ</sup> is multiplied by e<sup>−2πnθ</sup> (n is an integer) and leaves the unit circle.
- log z = ln|z| + i arg z (z ≠ 0). The values of arg line up at every 2π (it is multivalued).

</details>

## By the nature of the vertical unit, it divides into turning, shifting and being stretched

<!--OPEN-->

<a id="oa-three"></a>In the previous chapter we saw that what gives rise to the right angle is i. Then, if vertical units of a different nature are placed instead of i, how does the meaning of multiplying by a power of e change?

<span class="step-mark step-mark--math">In mathematics</span>When one k is decided for the numbers a + b·k, one rule of multiplication on the plane is decided. The meaning of multiplying by e<sup>kθ</sup> divides into three cases, according to whether the square of k is −1, 0 or +1 (all three were made into 2-by-2 matrices and checked with numerical values).

<div class="tablefit cols-6 ks-stack">

| k² | Name | e<sup>kθ</sup> | When multiplied | Quantity kept | Meaning of "orthogonal" |
|---|---|---|---|---|---|
| −1 | Complex numbers (i) | cos θ + i sin θ | Rotation of the circle | a² + b² | Ordinary (Euclidean) orthogonality |
| 0 | Dual numbers (ε) | 1 + εθ | Shift (shear): (a + bε)(1 + εθ) = a + (b + aθ)ε | a² | Since the quantity kept does not measure the vertical direction, an ordinary angle is not determined |
| +1 | Split-complex numbers (j) | cosh θ + j sinh θ | Rotation of the hyperbola (the Lorentz transformation of relativity) | a² − b² | Orthogonality in Minkowski's sense (not Euclidean orthogonality) |

</div>

<b>Plain words:</b> even with the same "multiplying by a power of e", it divides into three, turning, shifting and being stretched, depending on how the vertical is treated in relation to the horizontal. The third, "being stretched", is a motion that stretches along one diagonal and shrinks along the other in the same proportion, and the area does not change. What decides which of these it becomes is not e but the nature of the vertical unit k.

<span class="step-mark step-mark--math">In history</span>It was Clifford (1873) who brought in a unit that becomes 0 when squared. Clifford writes of that unit ω as something that turns a rotation into a translation parallel to the axis of that rotation. It was a matter not of being orthogonal but of being parallel.

<details><summary>More — writing the three as 2-by-2 matrices</summary>

- See a + b·k as (a, b) lined up vertically. Multiplying by k corresponds to multiplying by [[0, −1], [1, 0]] if k² = −1, by [[0, 0], [1, 0]] if k² = 0, and by [[0, 1], [1, 0]] if k² = +1.
- e<sup>kθ</sup> becomes, respectively, [[cos θ, −sin θ], [sin θ, cos θ]] (rotation), [[1, 0], [θ, 1]] (shift), and [[cosh θ, sinh θ], [sinh θ, cosh θ]] (rotation of the hyperbola).
- The determinants are all 1. The quantities kept are, in order, a² + b², a² and a² − b².

</details>

<details><summary>Sources</summary>

- Clifford, "Preliminary Sketch of Biquaternions" (1873). Checked in the reprint in the *Mathematical Papers* of 1882 (from p. 181) ([copy on the Internet Archive](https://archive.org/details/mathematicalpap00clifgoog)).

</details>

## The tools that handle an orthogonal axis

<!--OPEN-->

<a id="oa-tools"></a>Tools are lined up here under pjdhiro's grouping. Each tool is written in two layers, one line in plain words and one line of mathematics. Since the meaning of "orthogonal" differs from tool to tool, which meaning of orthogonality it is is added at the end of the line of mathematics. What those who made them wrote is put together in the next chapter.

**1. Complex numbers and e<sup>iθ</sup> (the real axis and the imaginary axis)**

<b>Plain words:</b> to the straight line of numbers, one more line is added at a right angle. Multiplying by i changes the direction by 90 degrees. Multiplying by i twice turns by 180 degrees, and i times i is −1.

<span class="step-mark step-mark--math">In mathematics</span>i² = −1. Multiplying by e<sup>iθ</sup> = cos θ + i sin θ turns the plane by θ. The orthogonality is ordinary (Euclidean) orthogonality.

**2. Hyperbolic functions and the Lorentz transformation (time and space)**

<b>Plain words:</b> on a plane with time and space as its two axes, changing the speed is not a rotation of the circle but a "stretching rotation" along the hyperbola.

<span class="step-mark step-mark--math">In mathematics</span>Taking the speed of light as 1, t' = t cosh φ − x sinh φ, x' = −t sinh φ + x cosh φ. t² − x² is kept, and the speed is v = tanh φ. When changes of speed in the same direction are laid one on another, their φ (the rapidity) are added together. The orthogonality is orthogonality in Minkowski's sense.

**3. Quaternions and SU(2) (three imaginary axes)**

<b>Plain words:</b> not one but three right-angled lines are set up, at right angles to each other. By multiplying the three with each other, rotations in solid space can be written.

<span class="step-mark step-mark--math">In mathematics</span>i² = j² = k² = ijk = −1. With the unit quaternion q = cos(θ/2) + n sin(θ/2) (n is a pure imaginary quaternion of length 1), v ↦ q v q⁻¹ (v is a pure imaginary quaternion) is the rotation by θ around the axis n. q and −q give the same rotation (from SU(2) to the rotations of solid space, two correspond to one). q can also be written e<sup>nθ/2</sup>. The orthogonality is ordinary orthogonality.

**4. Phasors (alternating current)**

<b>Plain words:</b> a wave is seen as the shadow of a turning arrow. Differentiating is turning the arrow 90 degrees ahead and multiplying its length by ω. In a coil the voltage comes a quarter of a turn ahead of the current; in a capacitor, a quarter of a turn behind.

<span class="step-mark step-mark--math">In mathematics</span>v(t) = Re(V e<sup>iωt</sup>). Differentiating by time is multiplying by iω (ω > 0). In an ideal coil and an ideal capacitor the shift is ±90 degrees. The impedance is Z = R + iX (in engineering j is written instead of i). The orthogonality is ordinary orthogonality.

**5. The Fourier transform (time and frequency)**

<b>Plain words:</b> on a plane where the axis of time and the axis of frequency are placed at a right angle, the Fourier transform corresponds to turning that plane by a quarter. Turned four times, it returns to where it was.

<span class="step-mark step-mark--math">In mathematics</span>When normalized to be unitary, F⁴ is the identity, and F² is f(t) ↦ f(−t). The eigenvalues are 1, −i, −1 and i. That it is a rotation by 90 degrees is meant in the sense that, on the Wigner distribution, W<sub>Ff</sub>(t, ω) = W<sub>f</sub>(−ω, t) (with the convention e<sup>−iωt</sup>/√(2π)), and presupposes a way of taking the scales of t and ω that makes them even.

The orthogonality is the right angle between the axes of time and frequency on their plane, and has a different meaning from the orthogonality of functions to each other (that between the different functions e<sup>2πint/T</sup>, with n an integer, decided by integrating over an interval of length T).

**6. Phase space (position and momentum)**

<b>Plain words:</b> it is a plane whose two axes are "where it is" and "with how much momentum it is moving". The vibration of a spring becomes a point that goes around on this plane.

<span class="step-mark step-mark--math">In mathematics</span>The solution for H = (p² + q²)/2 (taking the mass and the angular frequency as 1) is q = cos t, p = −sin t, which goes clockwise around the (q, p) plane.

Hamilton's equations are d/dt (q, p) = J ∇H, and J = [[0, 1], [−1, 0]] satisfies J² = −I and plays the role of i as a clockwise rotation by 90 degrees (multiplying z = q + ip by −i). What stands in the place of orthogonality here is not the orthogonality of an inner product but a symplectic pair.

**7. Orthogonal coordinates and the inner product (the reason for choosing right-angled axes, not slanted ones)**

<b>Plain words:</b> if the axes are at a right angle, the horizontal quantity and the vertical quantity can be measured separately, without mixing with each other. If the axes are slanted, measuring one mixes in a little of the other.

<span class="step-mark step-mark--math">In mathematics</span>With a basis whose members have length 1 and are orthogonal to each other (an orthonormal basis), the components can be taken separately as v·e₁ and v·e₂, and the length is √(x² + y²). In slanted coordinates where the angle between the axes is α (length of the axes 1), the length is √(x² + y² + 2xy cos α), and the components mix, as v·e₁ = x + y cos α. The orthogonality is ordinary orthogonality.

**8. Wick rotation (turning time toward the imaginary direction)**

<b>Plain words:</b> the axis of time is turned by 90 degrees into an axis of the same kind as space, to make the calculation easier.

<span class="step-mark step-mark--math">In mathematics</span>Putting t = −iτ, e<sup>−iHt</sup> goes over to e<sup>−Hτ</sup>, and t² − x² to −(τ² + x²). It is handled not as a replacement of real variables but as an analytic continuation. If one looks only where τ and x are real, the way of measuring distance becomes, apart from the overall sign, that of ordinary orthogonality.

**9. The s = σ + iω of the Laplace transform (the axis of growing and shrinking and the axis of rotation)**

<b>Plain words:</b> whether it grows or decreases (horizontal) and whether it swings (vertical) are made the two axes of one plane.

<span class="step-mark step-mark--math">In mathematics</span>e<sup>st</sup> = e<sup>σt</sup> e<sup>iωt</sup>. It decreases for σ < 0 and increases for σ > 0, and the direction of ω is vibration. It is the e<sup>x + iy</sup> = e<sup>x</sup> · e<sup>iy</sup> of the earlier chapter made into a function of time. The orthogonality is ordinary orthogonality.

**10. Electromagnetic waves and the Riemann–Silberstein vector (the electric field and the magnetic field)**

<b>Plain words:</b> in a wave of light (a plane wave), the swing of electricity and the swing of magnetism are at a right angle to each other, and also at a right angle to the direction of travel. These two can be put together into one complex quantity.

<span class="step-mark step-mark--math">In mathematics</span>In a vacuum (where there is no charge or current), putting F = E + icB, the two curl equations among Maxwell's equations are put together into the one equation i ∂F/∂t = c ∇×F, and the two divergence equations into ∇·F = 0. The i here is not an axis of space but a mark that bundles two vectors. In a plane wave |E| = c|B|, and the electric field and the magnetic field are orthogonal, in the ordinary sense, to each other and to the direction of travel.

<details><summary>More — notes on the meaning of "orthogonal"</summary>

- Time and space (2 and 8): Minkowski orthogonality is orthogonality measured with t² − x², and is not an ordinary right angle. Putting w = ict, −c²t² + x² = x² + w², and the Lorentz transformation looks like a rotation of the (x, w) plane by the imaginary angle −iφ (the sign changes with how the direction is taken). This is a historical way of writing, not much used now.
- The Fourier transform (5): with the convention in which no coefficient is attached to the forward transform (∫ f e<sup>−iξx</sup> dx), F² = 2π × reflection. With the convention e<sup>+iξx</sup>, W<sub>Ff</sub>(t, ω) = W<sub>f</sub>(ω, −t). The sequence of eigenvalues (−i)ⁿ holds with the convention e<sup>−iξx</sup>/√(2π).
- Phase space (6): phase space has no inner product to begin with. One can speak of "90 degrees" only after choosing one scale, by H or the like. In the sense of quantum states, the position basis and the momentum basis are the opposite of orthogonal: they are "mutually unbiased bases", in which |⟨x|p⟩| is constant. The position representation and the momentum representation carry over to each other by the Fourier transform (e<sup>−ipx/ħ</sup>/√(2πħ)).
- Orthogonal coordinates (7): even if they are orthogonal, if the length is not 1 the component is v·e₁/|e₁|².
- Quaternions (3): q v q⁻¹ turns in the direction in which a right-handed screw is turned to make it advance in the direction of the axis n.

</details>

## Did those who made them write of an orthogonal axis?

<!--OPEN-->

<a id="oa-intent"></a>If the "from the very start" of pjdhiro's question is read as the intention of those who made the tools, what is to be looked at is whether an orthogonal axis is written of in their own texts.

<span class="step-mark step-mark--math">In history</span>What could be checked in the text of the original sources is lined up in order of year.

<div class="tablefit">

| Year | Person and tool | What is written in the text |
|---|---|---|
| 1614 | Napier, logarithms | Logarithms of sines. There is the circle (sines), but no imaginary numbers |
| 1637 | Descartes, *La Géométrie* | The two principal lines cross at a "given angle". Not limited to a right angle |
| 1647 | Saint-Vincent, segments of the hyperbola | With divisions in geometric progression, the areas are equal. No word for logarithm, no tie to the circle, no imaginary numbers |
| 1649 | De Sarasa | Makes the area of the hyperbola stand in for logarithms. No imaginary numbers |
| 1668 | Mercator, natural logarithms | "Natural" logarithms paired with "tabular" ones. The quadrature of the hyperbola. In the places looked at, no mention of circles or imaginary numbers |
| 1702 | Johann Bernoulli | Takes imaginary logarithms as sectors of a real circle |
| 1714 | Cotes, "Logometria" | Expresses the arc of a circle by the measure of an imaginary ratio ("in an inexplicable way") |
| 1731, 1736 | Euler, the letter e | e is the number whose hyperbolic logarithm is 1. In the places looked at, no circles or imaginary numbers |
| 1748 | Euler, *Introductio in analysin infinitorum* | In §122, the base e of natural, or hyperbolic, logarithms. In §138, ties e<sup>iv</sup> to the sine and cosine |
| 1799 | Wessel, "On the Analytical Representation of Direction" | Places, for +1, another unit "perpendicular" to it |
| 1831 | Gauss (Gauss's own announcement of the second paper on biquadratic residues) | Writes that if +1, −1 and √−1 had been called "direct, inverse and lateral units", there would have been no obscurity |
| 1835 | Hamilton, second essay "On a General Method in Dynamics" | The canonical equations. Rectangular coordinates and parallel axes are used for the position of bodies in space. Does not write that the axes of position and momentum are orthogonal |
| 1843 | Hamilton, letter to Graves | √−1 perpendicular to the line 1, and another imaginary unit perpendicular to that as well. Assigns the three coefficients to the rectangular coordinates of a point in space |
| 1873 | Clifford, sketch of biquaternions | ω turns a rotation into a translation parallel to the axis of that rotation. Not orthogonal but parallel |
| 1893 | Steinmetz, complex quantities in electrical engineering | Takes time as an angle; multiplying by j is turning the wave by 90 degrees |
| 1902 | Gibbs, *Elementary Principles in Statistical Mechanics* | Sees phase as a kind of extension in 2n dimensions. No word for orthogonal |
| 1907 | Silberstein | Calls the complex bundling of two vectors a Bivektor, and one whose components are perpendicular an "orthogonal Bivektor" |
| 1908 | Minkowski | Puts in √−1·t in place of t and handles the four axes symmetrically. In the paper, makes the transformation as a rotation by a purely imaginary angle |
| 1910 | Varićak | Calls the quantity of speed "twice the area of the hyperbolic sector" |
| 1911 | Robb | Calls the inverse hyperbolic tangent of v the rapidity |

</div>

<span class="step-mark step-mark--math">In history</span>Those who made the tools and wrote words for orthogonal, perpendicular, lateral or rotation in their texts were, for example, Wessel (1799), Gauss (1831), Hamilton (1835 and 1843), Clifford (1873; rotation), Steinmetz (1893), Silberstein (1907) and Minkowski (1908).

On the side where the name of the natural logarithm was given (1647–1736), no such words are found, in the places checked, in the sentences that explain logarithms.

<span class="step-mark step-mark--math">In history</span>In Varićak (1910) and Robb (1911), the form seen in the chapter on the circle and the hyperbola, "the area of the sector of the hyperbola becomes the angle", comes back as the scale of speed in relativity. The angle of the hyperbola that the natural logarithm was measuring has become the angle of the "stretching rotation" of the plane of time and space.

<details><summary>Sources</summary>

The texts of those who made each tool (translations by Claude). The side of the origin of the name (1614–1748) is in the fold of sources of the chapter above, "The 'natural' logarithm, and the area of the hyperbola".

- Descartes, *La Géométrie* (1637), Book 1 (the problem of Pappus). Checked in the reprint of 1886 ([copy on the Internet Archive](https://archive.org/details/lagomtrie00descuoft)). The pages of the 1637 edition have not been checked.
- Wessel, "Om Directionens analytiske Betegning" (On the Analytical Representation of Direction) (1799), Nye Samling (new collection) of the writings of the Royal Danish Society of Sciences, volume 5, from p. 469 ([copy on the Internet Archive](https://archive.org/details/nyesamlingafdetk5179kong)).
- Gauss, "direct, inverse and lateral units" in Gauss's own announcement (1831) of the second paper on biquadratic residues. *Werke*, volume 2, p. 178 (checked in a copy of the second printing of 1876) ([copy on the Internet Archive](https://archive.org/details/werkecarlf02gausrich)).
- Hamilton, second essay "On a General Method in Dynamics" (1835) ([transcription by David Wilkins](https://www.maths.tcd.ie/pub/HistMath/People/Hamilton/Dynamics/#SecondEssay)).
- Hamilton's letter to Graves dated 17 October 1843 ([transcription by David Wilkins](https://www.maths.tcd.ie/pub/HistMath/People/Hamilton/QLetter/QLetter.html). The base text is Philosophical Magazine 1844).
- Clifford (1873) is in the fold of sources of the chapter above, "By the nature of the vertical unit, it divides into turning, shifting and being stretched".
- Steinmetz, "Complex Quantities and Their Use in Electrical Engineering" (International Electrical Congress of 1893. From p. 33 of the proceedings published in 1894) ([copy on the Internet Archive](https://archive.org/details/proceedingsinte00chicgoog)).
- Gibbs, *Elementary Principles in Statistical Mechanics* (1902) ([copy on the Internet Archive](https://archive.org/details/elementaryprinci00gibbrich)).
- Silberstein, "Elektromagnetische Grundgleichungen in bivektorieller Behandlung" (The basic equations of electromagnetism in bivectorial treatment) ([Annalen der Physik 1907](https://doi.org/10.1002/andp.19073270313). The publisher's page may require payment. The formulas could not be read, as the characters in the copy were broken).
- Minkowski, the lecture "Raum und Zeit" (Space and Time) (1908. [Transcription on Wikisource](https://de.wikisource.org/wiki/Raum_und_Zeit_(Minkowski))), and the paper "Die Grundgleichungen für die elektromagnetischen Vorgänge in bewegten Körpern" (The basic equations for electromagnetic processes in moving bodies) (Göttinger Nachrichten, 1908. [Transcription on Wikisource](https://de.wikisource.org/wiki/Die_Grundgleichungen_f%C3%BCr_die_elektromagnetischen_Vorg%C3%A4nge_in_bewegten_K%C3%B6rpern); [copy on the Internet Archive](https://archive.org/details/nachrichten09klasgoog)).
- Varićak, "Anwendung der Lobatschefskijschen Geometrie in der Relativtheorie" (Application of Lobachevskian geometry in the theory of relativity) (1910. [Transcription on Wikisource](https://de.wikisource.org/wiki/Anwendung_der_Lobatschefskijschen_Geometrie_in_der_Relativtheorie)).
- Robb, *Optical Geometry of Motion* (1911) ([copy on the Internet Archive](https://archive.org/details/opticalgeometryo00robbuoft)).

</details>

## The question, still open

<!--OPEN-->

<a id="oa-open"></a><span class="step-mark">View</span>Let us return to the question of the beginning. Were the natural logarithm and e, from the very start, tools for handling the axis orthogonal to the plane of the circle?

What can be said up to here is the following two things. In history, the name "natural" was used as a pair with "tabular" logarithms, this logarithm was also used in the same supplement for the quadrature of the hyperbola, and later Euler explained the quadrature as the reason for the name; it was after that name had come into use that the logarithm was tied to the arc of the circle by imaginary numbers.

In mathematics, what gives rise to the right-angled direction is i, and e is the scale that measures motion in that direction at a speed of 1. On top of that, e measures the angle of the hyperbola and the angle of the circle on the same scale. The question is left open between these two.

<span class="step-mark">View</span>There are other open questions on this page.

- Whether tools that handle an orthogonal axis can also be lined up under the same grouping outside mathematics and physics (in the movements of the mind, or in matters of people and organizations).
- Which tool to show first so that it gets across most easily to people who do not feel at home in a number-line view of the world.
- How to tell apart, in plain words, the three meanings of "orthogonal" (ordinary orthogonality, Minkowski orthogonality, the orthogonality of functions) and the symplectic pair, which is something other than orthogonal.

## How has an orthogonal axis been defined until now?

<!--OPEN-->

<a id="oa-defs"></a>On this page "orthogonal" has come up in three settings: ordinary orthogonality, Minkowski orthogonality, and the orthogonality of functions to each other. The three differ in what orthogonality is decided on the basis of. From the geometry of ancient Greece to today's textbooks of linear algebra, and Minkowski's lecture as well, the definitions that could be checked in the original sources are lined up here.

<span class="step-mark step-mark--math">In history</span>Euclid's *Elements* fixes the right angle and the perpendicular in Definition 10 of Book 1. When a straight line is set up on a straight line and the two adjacent angles are equal, both angles are right angles. The straight line set up in that way is called a perpendicular to the original line. This definition decides the right angle not by a number for the size of the angle but by the two adjacent angles being equal.

According to Heath's note, the word for perpendicular, κάθετος, originally meant "let fall", and the image is of a line let fall to the ground, that is, the string of a plumb line. The same note reports, from Proclus, that in old times the perpendicular was spoken of as being in the manner of a gnomon. A gnomon is a rod set up at a right angle to the horizon.

The two principal lines that Descartes used in the problem of Pappus in *La Géométrie* cross at a "given angle", and are not limited to a right angle (the chronological table of the earlier chapter, "[Did those who made them write of an orthogonal axis?](#oa-intent)").

<span class="step-mark step-mark--math">In mathematics</span>Textbooks of linear algebra fix orthogonality by the inner product. Axler's textbook fixes it that two vectors u and v are orthogonal when their inner product ⟨u, v⟩ is 0. A note at the same place writes that the word orthogonal comes from the Greek word orthogonios, which means right-angled.

With the ordinary inner product on the plane, for two vectors that are not 0, ⟨u, v⟩ = |u| |v| cos θ (θ is the angle between the two vectors). For this reason, two vectors that are not 0 are orthogonal only when they are perpendicular in the ordinary sense.

From here Axler writes that one may think of orthogonal as a fancy word for perpendicular. Hefferon's textbook also holds that vectors with n components are orthogonal (perpendicular) to each other only when their inner product is 0. The definition that decides the angle from this inner product is in the chapter on definitions of the angle in "[What Is an Angle?](angle-rotation-en.html#ar-defs)".

<span class="step-mark step-mark--math">In mathematics</span>There is not just one inner product. Axler fixes an inner product as something that assigns one number to each pair of vectors and satisfies several properties. Two of the properties are that ⟨v, v⟩ ≥ 0 for every vector v, and that ⟨v, v⟩ = 0 only when v = 0.

From these two, the only vector orthogonal to itself is 0. The same textbook gives, as examples of inner products, one that multiplies the vectors component by component with positive weights and adds, and one that multiplies functions together and integrates. When the inner product is changed, what is orthogonal to what changes too.

Hefferon's textbook gives (1, −1) and (1, 1) as an example of vectors that are orthogonal. With the ordinary inner product, 1 − 1 = 0. If, for these two, the inner product is changed to one that puts a weight of 2 on the second component, it becomes 1 − 2 = −1, and they are not orthogonal.

<span class="step-mark step-mark--math">In mathematics</span>The orthogonality of functions to each other is also one case of this way of fixing it. Axler's textbook gives an example in which, for real-valued functions f and g continuous on the interval [−1, 1], ∫₋₁¹ f g is given as the inner product.

With this inner product, the inner product of the function x and the constant function 1 is ∫₋₁¹ t dt = 0, and the two are orthogonal. This integral becomes 0 because the area above the x axis and the area below it cancel each other, and that cancelling is looked at in the chapter "[Cancelling above and below — signed area](subtraction-kinds-en.html#cancelling-above-and-below--signed-area)" of the reader "What Is Subtraction?".

<span class="step-mark step-mark--math">In history</span>Minkowski, in the lecture "Space and Time" of 1908, fixes another orthogonality for vectors that have four components, of time and space. The lecture first uses the radius vector toward a point on a curved surface and the direction of a tangent at that point, and calls the two vectors "normal" (orthogonal) to each other.

It then writes the condition for this, in the components of the two vectors (x, y, z, t) and (x₁, y₁, z₁, t₁), as c²tt₁ − xx₁ − yy₁ − zz₁ = 0 (c is the speed of light).

<span class="step-mark step-mark--math">In mathematics</span>In this expression the signs of the time term and the space terms are opposite. If a vector in the direction in which light travels, for example (x, y, z, t) = (c, 0, 0, 1), is put into this expression as both of the two vectors, it becomes c² − c² = 0.

This vector, which is not 0, is orthogonal to itself. With the inner product of the textbooks, only 0 was orthogonal to itself. Minkowski orthogonality is an orthogonality decided by an expression that does not have this property, and has a different meaning from ordinary orthogonality.

Orthogonality has been fixed, in Euclid, by adjacent angles being equal, and in linear algebra by the inner product becoming 0. When the inner product is changed, what is orthogonal to what changes too.

Minkowski's expression also decides orthogonality by its becoming 0, but it differs from the inner product of the textbooks in that the direction of light is orthogonal even to itself. The three settings in which orthogonality has come up on this page can be read as differences in which expression is made 0.

<details><summary>Sources — definitions of orthogonality</summary>

- Euclid, *Elements*, Book 1, Definition 10, and the note on it (translated with commentary by T. L. Heath, The Thirteen Books of Euclid's Elements, vol. 1, Cambridge University Press, 1908, p. 153 and p. 181) ([copy on the Internet Archive](https://archive.org/details/bub_gb_UhgPAAAAIAAJ)). The English translation of the definition was also checked against the [text of the Perseus Digital Library](http://www.perseus.tufts.edu/hopper/text?doc=Perseus:text:1999.01.0086:book=1:type=Def). The meaning of the word κάθετος, and the "in the manner of a gnomon" handed down by Proclus, are from Heath's note; the original of Proclus has not been checked.
- Sheldon Axler, Linear Algebra Done Right, 4th edition, Springer, 2024 ([doi:10.1007/978-3-031-41026-0](https://doi.org/10.1007/978-3-031-41026-0), [PDF made public by the author](https://linear.axler.net/LADR4e.pdf)): definition of the inner product 6.2 (p. 183), examples of inner products 6.3 (p. 184), definition of orthogonal 6.10 and the note on the origin of the word (p. 187), 6.11 on 0 and orthogonality (p. 187), the example of the inner product of the functions x and 1, 6.34 (p. 202).
- Jim Hefferon, Linear Algebra, 4th edition ([author's page](https://hefferon.net/linearalgebra/), [PDF](https://jheffero.w3.uvm.edu/linearalgebra/book.pdf)): Corollary 2.8 and Example 2.9 of chapter 1, II.2 (p. 46).
- Minkowski, the lecture "Raum und Zeit" (Space and Time) (1908. S. 9 of Teubner, 1909. [Transcription on Wikisource](https://de.wikisource.org/wiki/Raum_und_Zeit_(Minkowski))). Translation by Claude.

</details>

## Where did the term orthogonal axis come from?

<!--OPEN-->

🚧 Under construction.

## Why was the term orthogonal axis singled out?

<!--OPEN-->

🚧 Under construction.

## Fine points hidden in the shadow of the orthogonal axis

<!--OPEN-->

🚧 Under construction.

## What does the orthogonal axis refer to within project design?

<!--OPEN-->

🚧 Under construction.

## About this page

<!--OPEN-->

🚧 Under construction.

## What to read after this

<!--OPEN-->

<a id="oa-more"></a>The reader that looks, from the Zen circle, for why e works so much on the unit circle is "[What Euler's Identity Folded Up](euler-unfolded-en.html)". This question arose in its closing chapter, "[Back to the Zen circle](euler-unfolded-en.html#eo-circle)".

That e<sup>iθ</sup> is a point going around on the circle is in the separate page "[What Is Euler's Formula?](euler-formula-en.html)", and how multiplying by −1 and by i turns is in the reader "[What Is the Multiplication of Rotations?](rotation-multiplication-en.html)". Other mathematics in which complex numbers are involved is lined up in the contents page "[Contents: The Complex Plane](complex-plane-en.html)".
