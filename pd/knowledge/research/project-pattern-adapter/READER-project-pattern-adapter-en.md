---
title: "A Design Pattern for Projects: Adapter"
status: English edition of READER-project-pattern-adapter.md, translated by Claude (2027-01-01) from the Japanese version last updated on 2026-12-29. The version it was translated from is recorded in docs/en-editions/translated-from.tsv. The UML marks and the figure drawn from them stay on the Japanese page only. Links to pages without an English edition go to the Japanese page with "(in Japanese)". When the Japanese page changes, change this page in the same piece of work.
date: 2027-01-01
---

# A Design Pattern for Projects: Adapter

<div class="reader-lead glow-card" id="ppa-gist"><span class="reader-lead__label">In short</span>
<p>This page, written by Claude at pjdhiro's request, describes how to use Adapter, one of the design patterns of software, as a way of designing how a project proceeds.</p>
<p>Question: to connect people or knowledge whose words and ways of seeing differ, without rewriting either side, what should be designed?</p>
<p>Answer for now: tell whether the two sides are looking at the same thing from different places, or whether separate things have the same shape; then place a table of correspondence in between, and check it on a small scale.</p>
<p>Outline: it begins with why something is placed in between and what connects the two sides, looks at five steps, one example, an example from a real museum, and situations where Adapter is not enough, and ends with how the page may be read at each stage.</p>
</div>

<p class="reader-summary__title">Overview</p>

<p class="reader-lead"><span class="reader-lead__label">Question</span>People whose words and ways of seeing differ gather in a project. Sometimes one also wants to borrow knowledge from another field. To connect them without rewriting either side, what should be designed?</p>

<div class="reader-lead"><span class="reader-lead__label">Current answer</span>
<p>In software design there is a way of putting one part between things whose interfaces do not match, so that both can be used as they are. It is a <a href="design-patterns.html" hreflang="ja">design pattern</a> (in Japanese) called Adapter.</p>
<p>In a project, a table of correspondence can be placed as what corresponds to this part. It is a table that writes what the words of one side correspond to on the other side.</p>
<p>Two ways of seeing support the table. If the two sides are looking at one and the same thing from different places, it is the shape of <a href="blind-men-elephant.html" hreflang="ja">the blind men and the elephant</a> (in Japanese). If the way things are connected looks as if it overlaps between separate things, it is the shape of <a href="structural-similarity.html" hreflang="ja">structural similarity</a> (in Japanese). If it is neither, the table cannot be made.</p>
<p>Even when the two are connected, the answer that comes out is not necessarily right. This way of working goes as far as listing the places that do not correspond, and checking by passing something small through.</p>
</div>

## Why place one thing in between?

<!--OPEN-->

When people cannot make themselves understood to each other, the first thing that comes to mind is to make the words the same. If everyone uses the same terms, it looks as if there would be fewer misunderstandings.

But words are made to fit each kind of work. The people of a shop say "the line", and the people who make programs say "the number of items to process". If the words are moved toward one side, the side that moved may lose fine distinctions it has been using in its work. Even when definitions are made the same, the same word is sometimes taken as a different thing ("[Where Are the Words of a Project Mistaken for Something Else?](project-word-misreadings-en.html)").

In the thinking of Adapter, both sides are left as they are, and one thing is placed in between.

<div><div class="tablefit ks-stack"><table><thead><tr><th>Adapter in software</th><th>In a project</th></tr></thead><tbody>
<tr><td>The interfaces of the side that uses and of the thing it wants to use do not match</td><td>Words and ways of seeing do not match between people or fields</td></tr>
<tr><td>One part is put in between</td><td>A table of correspondence is placed in between</td></tr>
<tr><td>The original things are not rewritten</td><td>The other side's words, and the borrowed knowledge, are left as they are</td></tr>
<tr><td>It converts just as was decided</td><td>People read it and use it. The answer reached through the connection is a guess until it is checked</td></tr>
</tbody></table></div></div>

Project design takes as its object not only the content of a project but also the design of the very way it proceeds ("[The Frame of Project Design](theory-frame.html)", in Japanese). Deciding whom to connect with whom, and by what, is part of designing how things proceed. Adapter is one of the patterns that can be used for that design.

## What is connecting the two sides?

<!--OPEN-->

<a id="ppa-core"></a>A table of correspondence does not work just by lining up two sets of words. There has to be a reason why the left and the right may be put in the same row. That reason can be thought of in two parts.

**The blind men and the elephant: looking at the same thing from different places.** In this story about one elephant, the person who touched a leg says it is like a pillar, and the person who touched an ear says it is like a winnowing basket ("[The Blind Men and the Elephant](blind-men-elephant.html)", in Japanese). The answers differ, but there is one elephant. If the people of the shop and the people who make programs are talking about lunchtime at the same shop, it is this shape.

**Structural similarity: separate things have the same shape.** What builds up in code and what remains in the mind are separate things. Even so, the course of events, in which gaps that were put off build up and come to the surface in situations of pressure, looks as if it overlaps ("[What Is Structural Similarity?](structural-similarity.html)", in Japanese). When one wants to borrow the knowledge of one field in another, it is this shape.

The two differ both in how they connect and in what the places that do not correspond mean.

<div><div class="tablefit ks-stack"><table><thead><tr><th>What to look at</th><th>The blind men and the elephant</th><th>Structural similarity</th></tr></thead><tbody>
<tr><td>What is on the two sides</td><td>Separate sides of one and the same thing</td><td>Separate things</td></tr>
<tr><td>What connects one row of the table</td><td>The same thing, which both sides are touching</td><td>The way things are connected, which overlaps on both sides</td></tr>
<tr><td>What the places that do not correspond tell</td><td>It may be a side that one of them has not touched yet</td><td>The difference between the two things. A place that must not be copied over</td></tr>
<tr><td>What to check first</td><td>Whether they are really talking about the same thing</td><td>How far they overlap, and from where they differ</td></tr>
</tbody></table></div></div>

The two sometimes work together. The same example can sometimes be read as either shape ("[Examples that are hard to tell apart](structural-similarity.html#ss-hard-case)", in Japanese). If they are mistaken for each other, one may come to believe that separate things are the same thing, or go ahead separately although it is the same thing that is being talked about.

Why Adapter can do without rewriting either side can also be explained from here. In the shape of the blind men and the elephant, the words of each side speak of one side of the thing. In the shape of structural similarity, the words of each side are about its own thing. In either case, there is no need to decide that the words of one are right and to correct the other.

## Five steps

<!--OPEN-->

<a id="ppa-steps"></a>The person who carries out the steps is the person who designs the project. They are used when people are talking past each other, or when one wants to borrow knowledge from another field.

### 1. Write down both sides — each in its own words

Write down what the side that uses is asking for, and what the side that hands over can provide now, each in its own words. Do not rephrase yet.

There are two questions to check.

- What does the side that uses need to have in hand in order to go on to the next thing?
- What is the side that hands over providing now, and in what words?

### 2. Look for the joint — the same thing, or the same shape?

Tell whether the two sides are talking about the same thing, or whether separate things have the same shape ("[What is connecting the two sides?](#ppa-core)"). When they are separate things, compare not how they look or the words but the way things are connected. The working by which what is known on one side is carried over to the other, with the overlap as the clue, has been studied as analogy ("[What Is Analogy?](analogy.html)", in Japanese).

There are three questions to check.

- Are the two sides talking about one and the same thing?
- If they are separate things, do both sides have the same order, or the same relation of cause and effect?
- Is it perhaps that only the names are alike, and the relations differ?

If they are not talking about the same thing and no overlapping shape is found either, stop here. If a table is forced, the two look connected, and the disagreement is hidden.

### 3. Make the table — what is matched to what

Write the words of one side on the left, and what they are matched to on the right. Write one per row, and leave a note that the matching is provisional.

There are two questions to check.

- Is one word matched to two things?
- When the people of the two sides look at it, can each recognize their own words?

### 4. List what is left over — the places that do not correspond

Line up what did not go into the table, without erasing it. When not one place that does not correspond is found, something may have been overlooked.

There are two questions to check.

- What is there on one side only, with nothing on the other side to match it?
- If things go ahead with it dropped, who will be in trouble?

### 5. Pass something small through — try just one case, and correct the table

Use the table for just one exchange. See whether the side that uses was able to go on to the next thing, and correct the table.

There are two questions to check.

- Was the side that uses able to use what was handed over without an explanation?
- Did the answer that came out agree with what actually happened?

## Example — the shop's "line" and the makers' "number of items"

<!--OPEN-->

<a id="ppa-example"></a>The five steps are traced with one example. It is a situation in which the manager of a restaurant asks someone to make an ordering system. This is an example made by Claude, not a record of real events.

The manager says, "I want to make the lunchtime line shorter." The maker asks, "Which screens do you need?" The manager does not know about screens, and the maker does not know lunchtime at the restaurant.

<div><div class="tablefit ks-stack"><table><thead><tr><th>Step</th><th>In this example</th></tr></thead><tbody>
<tr><td>1. Write down both sides</td><td>Manager: that the lunchtime line becomes shorter. Maker: a screen for orders, and a notice to the kitchen</td></tr>
<tr><td>2. Look for the joint</td><td>The two are talking about lunchtime at the same restaurant (the blind men and the elephant). The movement of the restaurant and the system about to be made are separate things, but the order of receiving, making and handing over overlaps (structural similarity)</td></tr>
<tr><td>3. Make the table</td><td>The table below</td></tr>
<tr><td>4. List what is left over</td><td>Customers who see the line and leave are not recorded as orders. Conversation with the regulars, too, has nothing to match it on the side of the system</td></tr>
<tr><td>5. Pass something small through</td><td>Try it for the lunchtime of just one day. See whether the manager was able to look at the record and decide how to place people the next day</td></tr>
</tbody></table></div></div>

The table made in 3 is as follows.

<div><div class="tablefit ks-stack"><table><thead><tr><th>The manager's words</th><th>The maker's words</th></tr></thead><tbody>
<tr><td>The line</td><td>The number of orders not yet taken</td></tr>
<tr><td>We are short of hands</td><td>More orders are coming in than can be made in the same time</td></tr>
<tr><td>Calling out "It's ready!"</td><td>The notice that an order is done</td></tr>
</tbody></table></div></div>

The manager does not have to learn the terms for screens. The maker can think of "making the line shorter" by putting it as what is to be reduced. "Customers who see the line and leave", listed in 4, are missed if one looks only at the table. It becomes clear that another means is needed, such as having the people of the restaurant count how many stood in line.

## A real example — a museum and its collectors

<!--OPEN-->

<a id="ppa-museum"></a>At the beginning of the 20th century, at the Museum of Vertebrate Zoology of the University of California, Berkeley, biologists had amateur collectors gather specimens for them. Some of the collectors did not know the theories of biology.

The director, Grinnell, laid down in detail how specimens were to be collected, how labels were to be written and how records were to be kept in the field. There was also a form of a fixed shape for collectors to fill in when they obtained an animal. Theory was not made the same.

Even so, the information gathered by amateurs became something specialists could use for analysis. Star and Griesemer, who studied this case, write that what was made the same was not "what" or "why" but "how" (1989, pp. 406–407, 411).

<div><div class="tablefit ks-stack"><table><thead><tr><th>Role in Adapter</th><th>At the museum</th></tr></thead><tbody>
<tr><td>The side that uses</td><td>Biologists who want information they can use for analysis</td></tr>
<tr><td>The side that hands over</td><td>Collectors who catch animals in the field</td></tr>
<tr><td>What was placed in between</td><td>A fixed way of writing, and forms for records</td></tr>
</tbody></table></div></div>

There are also places that differ from Adapter. The collectors had to learn the way of writing. It is not that the side that hands over got by without changing at all. The two authors also write that the instructions must not be so complicated that they get in the way of the work in the field (p. 407). It may be that the smaller the burden on the side that hands over, the more readily what is placed in between is used.

Making the way of doing things the same was not enough, and other means too were needed for people in different positions to work together (p. 408). The two authors call these boundary objects.

Matching this to the roles in Adapter is this page's reading. The content of the paper is in "[What Are Boundary Objects?](boundary-objects.html)" (in Japanese).

## Situations where Adapter is not enough

<!--OPEN-->

<a id="ppa-limits"></a>The reason two sides do not connect is not necessarily a difference of words. The management scholar Carlile divided the boundaries across which knowledge is passed within an organization into three (2004, pp. 5–7; "[What Are Knowledge Boundaries?](knowledge-boundaries.html)", in Japanese). The column on the right is this page's attempt at matching whether Adapter can be used.

<div><div class="tablefit ks-stack"><table><thead><tr><th>What differs</th><th>Carlile's way of dealing with it</th><th>Can Adapter be used?</th></tr></thead><tbody>
<tr><td>Words</td><td>Transfer the knowledge</td><td>It can. Sometimes a list of words is enough</td></tr>
<tr><td>Meanings</td><td>Translate the knowledge</td><td>It suits this. The table of correspondence becomes a means of translating</td></tr>
<tr><td>Interests</td><td>Transform the knowledge</td><td>Not enough. Neither side can go ahead in its present form</td></tr>
</tbody></table></div></div>

Carlile holds that when a boundary where interests differ is dealt with by transferring knowledge, disagreement and rigidity arise. It may be better, before making a table, to talk over which side lets go of what.

When fear is at work, too, a table alone may have difficulty reaching people. In that case, "[Say First What Will Not Be Lost](loss-first.html)" (in Japanese) comes first.

## Examples within this site

<!--OPEN-->

On this site there are pages that connect arguments from other fields by a shape they share. They are examples of connecting not person and person but knowledge and knowledge.

- [The Shape of Debt Across Code, Management, Mind and Comprehension](debt-shapes.html) (in Japanese): connects arguments whose words differ with a table of the same course of events
- [Thinking About Structural Similarity from the Fundamental Theorem of Algebra](fundamental-theorem-of-algebra-analogy.html) (in Japanese): provisionally matches the characters of mathematics to the question of driving sources. It also lists [the places that do not correspond](fundamental-theorem-of-algebra-analogy.html#当たらない所) (in Japanese)
- [Mintzberg's Schools, Seen Through Driving Sources and the Flow of Creation](mintzberg-schools-en.html): connects an outside argument to the angles of this site

Where Adapter and the other patterns are found on this site is in "[Connecting This Site to Design Patterns](site-design-patterns.html)" (in Japanese).

## How is this way of working read at different stages?

<!--OPEN-->

<a id="ppa-stages"></a>Not only the people to be connected but also the people who read about this way of working do not necessarily rest their eyes on the same places. Here is how this way of working may be read at each stage of development, and what can be used as it is, with that reading. The names of the stages follow the table in the reader "<a href="developmental-stages-en.html#how-are-the-stages-of-development-generally-divided" data-source-note="stage-names">What Are Developmental Stages?</a>". The two columns on the right are Claude's inference. The reading at every stage can be used as it is.

<div class="tablefit cols-3">

<!--STAGE-TABLE:method-project-pattern-adapter-en-->

</div>

## Held questions

<!--OPEN-->

- How long is it good to keep the table of correspondence in between? As it goes on being used, will the words of the two sides themselves perhaps change?
- When the parties to be connected grow to three or four, where does the line fall between what suits making a table for each pair and what suits deciding on one set of shared words?

## Related pages

<!--OPEN-->

These pages explain the two ways of seeing that connect the two sides, and the working by which an overlap is carried over through them.

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="blind-men-elephant.html" hreflang="ja">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">The Blind Men and the Elephant (in Japanese)</span><span class="reader-linkcard__sub">People who have touched separate places of one object hold different answers.</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/blind-men-elephant.html</span></span>
</a>
<a class="reader-linkcard glow-link" href="structural-similarity.html" hreflang="ja">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">What Is Structural Similarity? (in Japanese)</span><span class="reader-linkcard__sub">Between separate things, the way the parts are connected looks as if it overlaps.</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/structural-similarity.html</span></span>
</a>
<a class="reader-linkcard glow-link" href="analogy.html" hreflang="ja">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">What Is Analogy? (in Japanese)</span><span class="reader-linkcard__sub">How research has spoken of the working that overlays relations between things far apart.</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/analogy.html</span></span>
</a>
</div>

## About this page

<!--OPEN-->

This page was written by Claude at pjdhiro's request (2026-12-24). The five steps, the example of the restaurant and the table of how the page is read at each stage were made by Claude, and there is as yet no record of trying them in a real project. The example of the museum and the three boundaries were checked against the text of the originals on their respective concept pages. The history and bibliography of design patterns are in "[What Is a Design Pattern?](design-patterns.html)" (in Japanese). Claude is responsible for the text.

<details><summary>Sources</summary>

- Star, S. L., & Griesemer, J. R. (1989). [Institutional Ecology, ‘Translations’ and Boundary Objects](https://doi.org/10.1177/030631289019003001). *Social Studies of Science*, 19(3), 387–420.
- Carlile, P. R. (2004). [The Dynamics of Firm Knowledge and Competitive Advantage: A Framework and Case Example](https://warwick.ac.uk/fac/soc/wbs/conf/olkc/archive/oklc6/papers/carlile.pdf). Manuscript of a conference presentation.

</details>
