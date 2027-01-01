---
title: "What Is an Angle?"
status: English edition of READER-angle-rotation.md, translated by Claude (2027-01-01) from the Japanese version last updated on 2026-12-31. The version it was translated from is recorded in docs/en-editions/translated-from.tsv. The UML marks and the figure drawn from them stay on the Japanese page only. Links to pages without an English edition go to the Japanese page with "(in Japanese)". When the Japanese page changes, change this page in the same piece of work.
date: 2027-01-01
---

# What Is an Angle?

<div class="reader-lead glow-card" id="ar-gist"><span class="reader-lead__label">In short</span>
<p>On this page Claude, at pjdhiro's request, looks into sources and explains the concept of the angle as the quantity of how much something has turned.</p>
<p>Question: can the angle, which is learned at school in pieces over many years, be reread as one connected thread?</p>
<p>Answer for now: if one comes in from turning on the plane, everything from trigonometric ratios to e<sup>iθ</sup> lines up in one row as tools that handle an amount turned.</p>
<p>Outline: the page starts from seeing the angle as an amount turned, goes on to trigonometric ratios, trigonometric functions, radian measure, the multiplication of complex numbers and e<sup>iθ</sup>, and compares this with the order in which these are learned and with the history of definitions.</p>
</div>

<p class="reader-summary__title">Overview</p>

In a dialogue that was looking one by one at the formulas of the complex plane, when the e of Euler's formula was being followed as the joint between the world of the number line and the world of the plane, pjdhiro spoke as follows.

<strong>pjdhiro's view (translated by Claude):</strong> It is a matter of where one is looking at things from, though. If you think it through from the number line, it is hard to understand. After all, we are the ones who perceive a world with more dimensions than that. Starting from three dimensions is what's normal.

<p class="reader-lead"><span class="reader-lead__label">Question</span>Can the angle, which is learned at school in pieces over many years, be reread as one connected thread?</p>

<div class="reader-lead"><span class="reader-lead__label">Current answer</span>
On the plane, a rod of length 1 is turned around 0. The cos and sin of trigonometric ratios are the horizontal and vertical positions of the tip of the rod. Trigonometric functions are the waves drawn by the horizontal and vertical positions of the tip of a rod that goes on turning. Radian measure is measuring the amount turned by the distance along the circle. Multiplying by a complex number turns points on the plane. e<sup>iθ</sup> is the point that has advanced a distance θ along a circle of radius 1.
</div>

The explanation is written in words that can be read with junior high school mathematics. At each step it is added where in school the thing is learned. For what is written in detail on other pages, such as that the shadow of a point going around a circle becomes a wave, or why e<sup>iθ</sup> is a point on the circle, this page points to those pages.

<details><summary>Key points — definition, this page's viewpoint, conditions where it works</summary>

🚧 Under construction.

</details>

## How can the angle be provisionally defined?

<!--OPEN-->

🚧 Under construction.

## An angle is the quantity of how much something has turned

<!--OPEN-->

<a id="ar-turn"></a>An angle is a quantity that expresses how much something has turned around one point. The long hand of a clock turns 90 degrees in 15 minutes, 180 degrees in 30 minutes and 360 degrees in 1 hour. After turning 360 degrees it has made one full rotation and is back in its original direction. In elementary school arithmetic too (4th grade), one learns to grasp the size of an angle as the size of a rotation.

The angles of triangles and quadrilaterals can also be read as amounts turned. Suppose, for example, that you walk once around a polygon along its sides. Each time you come to a corner, you change your walking direction a little. The size of the change of direction is the exterior angle at that corner.

When you have gone around and returned to the starting point, your walking direction is also back to the original. So for a polygon with no dents (a convex polygon), all the exterior angles added together make 360 degrees. "The sum of the exterior angles of a polygon is 360 degrees", learned in junior high school, says that going once around makes one full rotation.

In junior high school one also learns the rotation of figures, in which a figure is turned around one point. Every point turns around the same center by the same angle. Turning does not change the shape or size of the figure.

## Trigonometric ratios are the horizontal and vertical positions of the tip of a turned rod

<!--OPEN-->

<a id="ar-ratio"></a>In high school Mathematics I, trigonometric ratios are learned as ratios of the sides of a right triangle. If the angle between the base and the hypotenuse of a right triangle is θ, the ratio of the height to the hypotenuse is sin θ, and the ratio of the base to the hypotenuse is cos θ.

Let us reread the same thing as a rod that turns on the plane. The foot of a rod of length 1 is fixed at 0. At first the rod points to the right, and its tip is at 1. This rod is turned counterclockwise around 0 by the angle θ.

The horizontal position of the tip of the turned rod is cos θ, and its vertical position is sin θ. If a line is dropped straight from the tip of the rod to the horizontal axis, the rod, the dropped line and the horizontal axis make a right triangle. The right triangle of trigonometric ratios was the shape that a turned rod drops onto the plane.

Since the length of the rod is 1, from the Pythagorean theorem (3rd year of junior high school), (cos θ)² + (sin θ)² = 1. It is the formula that writes, in horizontal and vertical positions, that the length of the rod does not change when it is turned.

In Mathematics I the trigonometric ratios are widened to the range from 0 to 180 degrees, and those of obtuse angles are also learned. Since a right triangle has no obtuse angle, here the trigonometric ratios are decided anew using the coordinates of the point at the end of a segment that extends from the origin (the commentary on the curriculum guidelines also gives this way of thinking as an example).

For example, the tip of a rod turned by 120 degrees is to the left of 0, so cos 120° is negative (−1/2). Read as a turning rod, the way of deciding stays one and the same before and after the widening.

In the figure below, when you choose θ, you can see the same rotation lined up in several ways of saying it. The ways of saying it that come out in later steps, by distance (radian measure) and by complex numbers, are shown together with them.

<div class="microworld glow-card" data-microworld="angle-faces" role="group" aria-label="Interactive figure: seeing one rotation in degrees, distance, horizontal and vertical, and complex numbers">
<p class="mw-title">Try it — see one rotation in degrees, distance, horizontal and vertical, and complex numbers</p>
<p class="mw-fallback">(This interactive figure runs on JavaScript. Where it does not run: when a rod of length 1 is turned by 60 degrees, its tip comes to horizontal 0.5, vertical about 0.87. The distance advanced along the circle is π/3 (about 1.05), and written as a complex number it is about 0.5 + 0.87i. When it is turned by 420 degrees, it has turned one full rotation and 60 degrees; the tip of the rod comes to the same place as at 60 degrees, but the distance is 7π/3 (about 7.33). −90 degrees means having turned 90 degrees the other way, and the tip of the rod comes to horizontal 0, vertical −1.)</p>
</div>

## Trigonometric functions are the waves drawn by the horizontal and vertical positions of the tip of a rod that goes on turning

<!--OPEN-->

<a id="ar-wave"></a>The angle of a triangle cannot become larger than 180 degrees. But an amount turned can be made as large as one likes. High school Mathematics II also handles angles over 360 degrees and negative angles (angles turned the other way). These are called general angles.

For example, 420 degrees is one full rotation and 60 degrees. The tip of the rod comes to the same place as at 60 degrees, but the amount turned is different. Here the angle returns from the angle of a figure to the quantity of how much something has turned.

When the rod goes on being turned at the same speed, the horizontal position of its tip (cos θ) goes back and forth between 1 and −1. The vertical position (sin θ) goes back and forth in the same way. Taking the amount turned θ horizontally and lining up those values, the shape of a wave appears. This is the graph of the trigonometric functions. The same shape repeats every 360 degrees because after one full rotation the tip of the rod is back at the same place.

How the horizontal and vertical positions of a point going around a circle draw waves can be seen in motion in the figure of the chapter "The shadow of a turning point becomes a wave" in the separate page "[What Is Euler's Formula?](euler-formula-en.html#eu-wave)".

## Radian measure is measuring the amount turned by distance

<!--OPEN-->

<a id="ar-radian"></a>The amount turned can also be measured not in degrees but by the distance advanced along the circle. The amount turned is expressed by the distance that the tip of the rod has advanced from 1 along a circle of radius 1. This is called radian measure, and it is learned in high school Mathematics II. The unit is the radian.

Since the circumference of a circle of radius 1 is 2π (about 6.28), the 360 degrees of a full rotation is 2π, the 180 degrees of a half rotation is π, and 90 degrees is π/2. In the 1st year of junior high school the length of the arc of a sector was found by multiplying the circumference by the central angle/360. The length of the arc of a sector of radius 1 is, just as it is, the angle in radian measure.

The 360 of degrees is a number fixed by deciding to divide a full rotation into 360, and does not come out of the circle itself. The distance is a length that the circle itself has. In radian measure the amount turned and the distance advanced are the same number (for turning clockwise, a minus is attached to the distance).

For example, advancing a distance of 1 along a circle of radius 1 is turning about 57.3 degrees. That the amount turned can be put into formulas as a length is what comes to matter in the e<sup>iθ</sup> after this.

## Multiplying by a complex number turns a point

<!--OPEN-->

<a id="ar-complex"></a>A point on the plane can be stated by two things: its distance from 0, and the angle measured from the direction of 1. Complex numbers handle a point on the plane as one number. For example, the point at horizontal 0.5, vertical about 0.87 is the number that is about 0.5 + 0.87i. i is the number that gives −1 when multiplied by itself, and is the 1 of the vertical direction.

When complex numbers that are not 0 are multiplied together, the distances from 0 are multiplied and the angles are added (a difference of full rotations is seen as the same direction). So when a point is multiplied by a number whose distance from 0 is 1, its distance from 0 neither stretches nor shrinks, and it turns by the angle of that number. Since i is a number whose distance is 1 and whose angle is 90 degrees, multiplying by i turns every point by 90 degrees around 0.

In high school, complex numbers are learned in Mathematics II as answers of quadratic equations. It is in the complex number plane of Mathematics C that one learns to draw complex numbers as points on the plane and that multiplying turns them. An explanation that looks step by step at how multiplying by i turns by 90 degrees, starting from how multiplying by −1 makes the direction opposite, is in the reader "[What Is the Multiplication of Rotations?](rotation-multiplication-en.html)".

The tip of a rod of length 1 turned by θ can be written as a complex number as cos θ + i sin θ. When the point at angle a is multiplied by the point at angle b, it goes to the point at angle a + b. If this multiplication is calculated divided into horizontal and vertical, the following two formulas come out.

<p>cos(a + b) = cos a cos b − sin a sin b<br>sin(a + b) = sin a cos b + cos a sin b</p>

These are the addition theorems of trigonometric functions learned in Mathematics II. The addition theorems are formulas that write, in horizontal and vertical positions, that when one turns and then turns again, the amounts turned are added. You can check this by moving a and b in the figure below.

<div class="microworld glow-card" data-microworld="angle-add" role="group" aria-label="Interactive figure: turning, and turning again, adds the angles">
<p class="mw-title">Try it — turning, and turning again, adds the angles</p>
<p class="mw-fallback">(This interactive figure runs on JavaScript. Where it does not run: when the point at angle 30 degrees is multiplied by the point at angle 45 degrees, it goes to the point at angle 75 degrees. The horizontal position is cos 30° cos 45° − sin 30° sin 45°, about 0.26, and cos 75° is also about 0.26. The vertical position is sin 30° cos 45° + cos 30° sin 45°, about 0.97, and sin 75° is also about 0.97.)</p>
</div>

<details><summary>More — the calculation that gets the addition theorems from multiplication</summary>

(cos a + i sin a) × (cos b + i sin b) is calculated by multiplying out the brackets.

<p>cos a cos b + i cos a sin b + i sin a cos b + i² sin a sin b</p>

Since i² = −1, the last term becomes − sin a sin b. Divided into the terms without i (horizontal) and the terms with i (vertical), it becomes the following.

<p>(cos a cos b − sin a sin b) + i (sin a cos b + cos a sin b)</p>

On the other hand, the result of the multiplication is the point whose distance is 1 × 1 = 1 and whose angle is a + b, so it is cos(a + b) + i sin(a + b). Comparing horizontal with horizontal and vertical with vertical gives the two formulas of the addition theorems.

Here "multiplying adds the angles" was used first. In the commentary on the curriculum guidelines, in the complex number plane of Mathematics C, that multiplying adds the angles is derived using the addition theorems handled in Mathematics II. It writes that, where Mathematics II has not been taken, care is needed, such as supplying the addition theorems. Both follow the same thing, from opposite directions.

</details>

## e to the power iθ is a point that advances along the circle

<!--OPEN-->

<a id="ar-euler"></a>When numbers that turn are multiplied, the angles are added. Exponents too have a rule of the same form. When powers of the same number are multiplied together, the exponents are added. For example, 2³ × 2² = 2⁵.

Since these two have the same form, one can think of writing a point going around the circle in exponential form. What corresponds exactly to the point cos θ + i sin θ, the tip of a rod of length 1 turned by the distance θ, is e<sup>iθ</sup>, with e as the base. e is a number that is about 2.718. This way of writing is Euler's formula e<sup>iθ</sup> = cos θ + i sin θ, and θ is the distance of radian measure.

e is learned in high school in Mathematics III. Euler's formula is not in the curriculum guidelines. What kind of number e is, and why, when it is e, the angle turned becomes exactly the distance θ, is in the chapter "Euler's formula, which places the angle in the exponent" in the separate page "[What Is Euler's Formula?](euler-formula-en.html#eu-formula)", together with a figure.

When the half rotation π is put into θ, the tip of the rod comes to −1, so e<sup>iπ</sup> = −1. Degrees, trigonometric ratios, trigonometric functions, radian measure and complex numbers, which have been learned separately, line up in this one formula as tools that handle an amount turned.

## The order of learning, and the order of this page

<!--OPEN-->

<a id="ar-order"></a>What has been reread on this page is lined up here, for elementary and junior high school in the order of school years, and for high school by the subjects in which it is learned (the order in which high school subjects are studied differs from school to school). The years and subjects follow the present curriculum guidelines of Japan.

<div class="tablefit cols-4 ks-stack">

| Where it is learned | What is learned | The face of the angle when learned | Read as an amount turned |
|---|---|---|---|
| Elementary school, 4th grade | The size of angles (degrees) | The size of a rotation | The amount turned around one point |
| Junior high school, 1st year | Moving figures (rotation), the length of the arc of a sector | A way of moving figures, the central angle | Rotation around one point, a distance proportional to the amount turned |
| Junior high school, 2nd year | The sums of the interior and exterior angles of polygons | The angles of figures | The 360 degrees of the sum of the exterior angles is the full rotation made in going once around |
| Junior high school, 3rd year | The Pythagorean theorem | The sides of a right triangle | That the length of the rod does not change when turned |
| High school, Mathematics I | Trigonometric ratios (from 0 to 180 degrees) | Ratios of the sides of a right triangle | The horizontal and vertical positions of the tip of a turned rod |
| High school, Mathematics II | General angles, radian measure, graphs of trigonometric functions, the addition theorems | Functions and their graphs | An amount turned that goes on growing, the distance along the circle, that when one turns and then turns again the amounts turned are added |
| High school, Mathematics II | Complex numbers | Answers of quadratic equations | Points on the plane (multiplying turns them) |
| High school, Mathematics C | The complex number plane | Points on the plane, multiplication and rotation | Multiplying adds the angles |
| High school, Mathematics III | e | A number used in differentiation | In e<sup>iθ</sup>, an amount turned is placed in the exponent |
| Outside the curriculum guidelines | Euler's formula | ― | The point that has advanced a distance θ along the circle |

</div>

At school, each time the face of the angle changes, it is learned as a new rule. Read as an amount turned, every step writes the same thing as the step before it in another way of saying it.

<details><summary>Sources — curriculum guidelines</summary>

The years and subjects were checked in the text of the curriculum guidelines of Japan's Ministry of Education (MEXT). Those for elementary and junior high school were announced in 2017, and those for high school in 2018. All are in Japanese.

- [小学校学習指導要領（平成 29 年告示） (Curriculum Guidelines for Elementary Schools, 2017)](https://www.mext.go.jp/content/20230120-mxt_kyoiku02-100002604_01.pdf): Arithmetic, 4th grade, on grasping the size of an angle as the size of a rotation (p.80 of the printed version)
- [中学校学習指導要領（平成 29 年告示） (Curriculum Guidelines for Junior High Schools, 2017)](https://www.mext.go.jp/content/20230120-mxt_kyoiku02-100002604_02.pdf): rotation and the length of the arc of a sector in the 1st year (p.67), properties of the angles of polygons in the 2nd year, the Pythagorean theorem in the 3rd year (p.74). Trigonometric ratios and trigonometric functions are not in the content of junior high school
- [高等学校学習指導要領（平成 30 年告示） (Curriculum Guidelines for High Schools, 2018)](https://www.mext.go.jp/content/20230120-mxt_kyoiku02-100002604_03.pdf): trigonometric ratios and their extension to obtuse angles in Mathematics I (p.92), complex numbers (p.93) and general angles, radian measure and trigonometric functions (pp.94–95) in Mathematics II, e in Mathematics III (p.96), the complex number plane in Mathematics C (p.101). The mathematics subject that everyone studies (the required subject) is Mathematics I, and how the other subjects are studied depends on the curriculum of the school. Euler's formula is not included
- [高等学校学習指導要領解説 数学編（平成 30 年告示） (Commentary on the Curriculum Guidelines for High Schools: Mathematics, 2018)](https://www.mext.go.jp/content/20260115-mxt_kyoiku02-100002620_04.pdf): the complex number plane was in Mathematics III in the previous curriculum guidelines and has now moved to Mathematics C (p.12). An example of thinking of the trigonometric ratios of obtuse angles by the coordinates of a point (Mathematics I, p.39), deriving the meaning in figures of the product of complex numbers by the addition theorems (Mathematics C, p.123)

</details>

## How has the angle been defined until now?

<!--OPEN-->

<a id="ar-defs"></a>Up to here the angle has been read as an amount turned. There is not just one definition of the angle. From the geometry of ancient Greece to today's textbooks of linear algebra and the International System of Units, the definitions that could be checked in the original sources are lined up here.

The *Elements* of Euclid of ancient Greece fixes a plane angle, in Definition 8 of Book 1, as the inclination to one another of two lines in a plane that meet one another and do not lie in a straight line. Heath, in the note attached to this English translation, takes the view that calling the angle an "inclination" was a new way of saying it by Euclid.

Heath also writes that before that, around the time of Aristotle, the angle seems to have been thought of as the bending of a line.

In ancient times there were other ways of saying it too. Heath's note gives, from the commentary of Proclus, the following definitions. Both include the case of solids as well as surfaces, and here the plane case is taken. Apollonius said that an angle is a contracting of a surface at one point under a broken line.

Carpus said that an angle is a quantity, namely the distance between the two lines that contain it. Whether the angle is a quantity, a quality or a relation was also discussed among philosophers. Proclus (here following the view of the teacher Syrianus) sums up that the angle partakes of all three.

In the arrangement of Schotten (1893) that Heath introduces, the definitions of modern textbooks fall, with one or two exceptions, broadly into three groups.

- The difference of direction between two straight lines
- The amount of rotation needed to turn one side to the position of the other side without leaving the plane
- The part of the plane held between two straight lines that meet at one point

The same note writes that most textbooks that take a definition other than the second (the amount of rotation) also add something about the tie between angle and rotation. The note sees in this a sign that the essence of the angle is deeply bound up with rotation.

The way of reading of this page corresponds to this second definition, the amount of rotation. The curriculum guidelines for elementary school arithmetic also hold, for the 4th grade, that the size of an angle is to be grasped as the size of a rotation.

The unit for measuring angles also has a definition. The document of the International System of Units (SI) makes the radian the unit of plane angle, and fixes 1 radian as the angle subtended at the center of a circle by an arc equal in length to the radius. As another definition it also gives the way of saying that a right angle is π/2 radians.

The same note cautions that from this definition it may look as if one can write rad = m/m (length divided by length), but that this way of writing can be misleading, since an angle is not a quantity of the same kind as other ratios of lengths.

It also writes that the radian is the unit of the phase angle too (the angle that expresses, for a repeating phenomenon, how far within one period it has advanced), and that in a repeating phenomenon the phase angle increases by 2π radians with each period. The degree is a unit outside the SI, and is fixed as 1° = (π/180) rad.

Textbooks of linear algebra fix the angle by an expression in vectors. Hefferon's textbook first applies, on the plane, the law of cosines to the triangle drawn by two vectors, and gets the expression for the angle. Then, so that the same expression can be used in higher dimensions where no picture can be drawn, it fixes the angle between two vectors u and v that are not 0 and have n real components by the following expression.

<p>θ = arccos( u・v / (|u| |v|) )</p>

u・v is the inner product, made by multiplying component with component and adding; |u| is the length of the vector. arccos s returns the angle whose cosine is s, in the range from 0 to π.

If either is the vector 0, the division in this expression cannot be done. In that case, Hefferon separately agrees, the angle is taken to be a right angle. Since the value of arccos is from 0 to π, the angle decided by this expression has no direction and does not become larger than a half rotation. Amounts that go on turning past 360 degrees, as general angles do, and negative angles belong to the way of saying it on the side that reads the angle as an amount of rotation.

The angle has been fixed from several sides: the inclination of two lines, the amount of rotation, a part of the plane, the inner product. The radian, the unit for measuring angles, is fixed by the arc and the radius of a circle. What can be said also differs in range from side to side. This page has lined up again the faces of the angle learned at school from one of those sides, that of the amount of rotation.

<details><summary>Sources — definitions of the angle</summary>

- Euclid, *Elements*, Book 1, Definitions 8 and 9, and the notes on them (translated with commentary by T. L. Heath, The Thirteen Books of Euclid's Elements, vol. 1, Cambridge University Press, 1908, p. 153 and pp. 176–180) ([copy on the Internet Archive](https://archive.org/details/bub_gb_UhgPAAAAIAAJ)). The English translation of the definitions was also checked against the [text of the Perseus Digital Library](http://www.perseus.tufts.edu/hopper/text?doc=Perseus:text:1999.01.0086:book=1:type=Def). The definitions of Apollonius and Carpus, the discussion of quantity, quality and relation, and the three groups of Schotten (1893) are all from Heath's notes; the originals of Proclus and Schotten have not been checked.
- Bureau International des Poids et Mesures, The International System of Units (SI), 9th edition 2019 (V4.01, June 2026) ([doi:10.59161/AUEZ1291](https://doi.org/10.59161/AUEZ1291), [PDF of the BIPM](https://www.bipm.org/documents/20126/41483022/SI-Brochure-9-EN.pdf)): note (b) of Table 4 (p. 134), the degree in Table 8 (p. 140).
- Jim Hefferon, Linear Algebra, 4th edition ([author's page](https://hefferon.net/linearalgebra/), [PDF](https://jheffero.w3.uvm.edu/linearalgebra/book.pdf)): Definition 2.7 of chapter 1, II.2, and the derivation from the law of cosines before it (pp. 43–46).
- [小学校学習指導要領（平成 29 年告示） (Curriculum Guidelines for Elementary Schools, 2017)](https://www.mext.go.jp/content/20230120-mxt_kyoiku02-100002604_01.pdf): Arithmetic, 4th grade, on grasping the size of an angle as the size of a rotation (p.80 of the printed version; in Japanese).

</details>

## Where did the word angle come from?

<!--OPEN-->

🚧 Under construction.

## Why was the word angle singled out?

<!--OPEN-->

🚧 Under construction.

## Fine points hidden in the shadow of the angle

<!--OPEN-->

🚧 Under construction.

## What does the angle refer to within project design?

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

<a id="ar-more"></a>The contents page for the pages that look one by one at mathematics in which complex numbers are involved is "[Contents: The Complex Plane](complex-plane-en.html)". The page that starts from the question of whether the Zen circle and the unit circle might be alike, and surveys the view running through all of these by lining them up again with the unit circle as the base, is "[What Euler's Identity Folded Up](euler-unfolded-en.html)".

The separate pages that can be read in this page's way of saying things are "[What Is Euler's Formula?](euler-formula-en.html)" and "[What Is the Fundamental Theorem of Algebra?](fundamental-theorem-of-algebra-en.html)". Turning in solid space is in the chapter on quaternions of the reader "[What Is the Multiplication of Rotations?](rotation-multiplication-en.html)".
