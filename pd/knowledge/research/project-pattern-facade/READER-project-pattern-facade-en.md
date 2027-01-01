---
title: "A Design Pattern for Projects: Facade"
status: English edition of READER-project-pattern-facade.md, translated by Claude (2027-01-01) from the Japanese version last updated on 2026-12-29. The version it was translated from is recorded in docs/en-editions/translated-from.tsv. The UML marks and the figure drawn from them stay on the Japanese page only. Links to pages without an English edition go to the Japanese page with "(in Japanese)". When the Japanese page changes, change this page in the same piece of work.
date: 2027-01-01
---

# A Design Pattern for Projects: Facade

<div class="reader-lead glow-card" id="ppf-gist"><span class="reader-lead__label">In short</span>
<p>At pjdhiro's request Claude wrote this page, which gives a way of using Facade, one of the design patterns of software, as a method for designing how a project proceeds.</p>
<p>Question: To let even people who do not know everything inside get started on a complicated activity, what kind of entrance should be made, and how?</p>
<p>Answer for now: Raise the contrast and tell the important things apart, point them out one by one and say what each is, join relations with lines and give the lines names, and, with the places where lines gather as clues, put what sits right on top; it becomes the words of the entrance.</p>
<p>Outline: The page starts from why an entrance is attached, goes through six steps, an example of a handover, how to write the entrance sheet and an actual entrance, looks at the differences from other diagrams and at situations where it is not enough, and ends with how it may be read at each stage.</p>
</div>

<p class="reader-summary__title">Overview</p>

<p class="reader-lead"><span class="reader-lead__label">Question</span>Inside a project, many things are tangled together. People who have just joined, or people from another department, do not know where to look first. To let even people who do not know everything inside get started, what kind of entrance should be made, how should it be written, and how should it be connected to the contents?</p>

<div class="reader-lead"><span class="reader-lead__label">Current answer</span>
<p>In software design there is a method of placing one simple window in front of complicated contents. It is a <a href="design-patterns-en.html">design pattern</a> called Facade.</p>
<p>In a project, what corresponds to this window can be a table of contents made of a few words. The words of the entrance are not decided at the start; they are found while joining the things inside with lines. With the places where lines gather as clues, one chooses what sits right.</p>
<p>When the words that were found are put on top and the rest are hung below them, the result is a tree. Side lines that do not fit into the tree are not erased but kept as links.</p>
<p>Even with an entrance, the paths that go straight inside are not closed. The places where users get lost show where to say things again and where to join things again.</p>
</div>

<figure class="glow-card reader-figure" id="ppf-six" data-zoom data-zoom-title="The six steps"><img class="fig-compact fig-w30" src="../assets/img/project-pattern-facade-steps-en.svg" alt="A sketch of the six steps. One, reduce the noise, bring out the difference from the surroundings and raise the contrast. Two, point out the important things one by one and circle them. Three, join relations with lines. Four, give the lines names that say the relation. Five, repeat, and add a circle that was hidden. Six, lift up what sits right to the top, and keep the side lines as links. If the people who use it get lost, go back to two or three." width="640" height="900" loading="lazy"><figcaption>The six steps. Raise the contrast and draw circles, join them with lines, and put what sits right on top.</figcaption></figure>

## Why attach one entrance?

<!--OPEN-->

People who are handed the materials of a handover sometimes stop still in front of fifty files.

### What is lacking is where to look first

From a row of files one cannot read which to open first, or which has to do with which. Even if everything is explained, the listener does not yet know what is important. The longer the explanation, the later the start.

### Leave the contents as they are, and place a window in front

A university course handout explains the aim of Facade as preparing a simple, unified window for a complicated part (slide 62 of <a href="https://cmu-17-214.github.io/s2022/slides/20220419-design-patterns-tour.pdf">the Carnegie Mellon University slides</a>).

<div><div class="tablefit ks-stack"><table><thead><tr><th>Facade in software</th><th>In a project</th></tr></thead><tbody>
<tr><td>The inside is complicated, and the side that uses it cannot handle it</td><td>There is a lot involved, and a newcomer does not know where to look first</td></tr>
<tr><td>Place one simple window in front</td><td>Place in front a table of contents made of a few words</td></tr>
<tr><td>The contents stay as they are</td><td>The materials and rules stay as they are</td></tr>
<tr><td>Calling the window sets the work inside in motion</td><td>The entrance shows only the way. It is people who read, and people who move</td></tr>
</tbody></table></div></div>

### The paths that go straight inside are not closed

The same slides also write that there are both a form that hides the inside and a form that leaves it visible. For the entrance to a project, leaving it visible seems easier to use, because people who are used to it can open the materials they need directly.

Attaching an entrance is one part of designing how a project proceeds (“[The Frame of Project Design](theory-frame-en.html)”). What remains is which words to place at the entrance. They are found with the following six steps.

## The six steps

<!--OPEN-->

<a id="ppf-steps"></a>The one who carries out the steps is the person who designs the project. It is easier to proceed when there are both someone who knows the inside well and someone who sees it for the first time. A large sheet of paper and sticky notes are enough to start. What is made in one step is used in the next.

### 1. Raise the contrast: reduce the noise and bring out the difference from the surroundings

Make the important things stand out from what is around them. When everything is lined up in the same shade, one cannot tell what is important.

First, decide who the entrance is for and what it is meant to let them start, and write that on the paper. This becomes the background, and the difference shows between what is closely related and what is not. Next, spread out the materials and the records of discussions so that they can be seen at a glance, and move aside what has nothing to do with the aim. They need not be put neatly in order. Once the difference can be seen, one can go on to the next step.

This step is pjdhiro's adaptation, to fit here, of “setting the mind to 0” in *shikan* (stopping and seeing).

The contrast is raised in order to tell the words of the entrance apart. This does not mean that it is always good to raise it. In situations where one feels with the people who use it and the people involved, and moves together with them, what becomes more important is experiencing from within the vortex, as if being drawn into it. The difference between the two is written in “[Raising the contrast, and experiencing from within the vortex](asis-tobe-loops-en.html#atl-in-vortex)”.

There are two questions for checking.

- Who is this entrance for, and what is it meant to let them start?
- Looking over what has been spread out, is there any place that looks different from its surroundings? If everything looks the same, decide the aim of the entrance again.

### 2. Point out: say what it is, one by one

From the materials and records spread out, take out the important things one by one, and point out in words what each is. Draw a circle around the word that points it out. Put one thing in one circle. Neither the order nor which is large or small is decided yet.

Some things are hard to put into words: things one feels but cannot express, things whose outline is not clear, and things in which two seem mixed together. In those cases, place a provisional word and move on, and say it again while repeating. Why this is hard is written in “[Defining concepts and describing relations](asis-tobe-loops-en.html#defining-concepts-and-describing-relations)”.

There are three questions for checking.

- Which words will make the people who use the entrance stumble if they do not know them?
- If asked “What is that?”, how much of it can be put into words? Which part cannot be fully put into words?
- Are two or more things mixed in one circle? If they cannot be fully divided, has that been noted beside it?

### 3. Connect: join related things with lines

Look at the circled words and join the related ones with lines. When it becomes a diagram of lines, circles that connect to nothing also come into view.

Some things differ in words or ways of seeing and do not connect readily. In that case, do not force them together; place one adapter in between, and connect them by translating. How to make one is in “[A Design Pattern for Projects: Adapter](project-pattern-adapter-en.html)”.

There are three questions for checking.

- When one side changes, does the other change too?
- Is there any place that cannot be joined as it is and needs something in between to translate?
- Is a circle that does not connect something not needed, or is it that what lies in between has not been pointed out yet?

### 4. Name: give the lines names that say the relation

On each line write the name of the relation, such as “once set, can book” or “pay first”. A line with a name can be read as one sentence together with the circles at both ends. A line for which no name comes to mind may be a place where the relation is not understood yet.

There are two questions for checking.

- When circle, line and circle are read in a row, do they make a sentence that makes sense?
- Which are the lines on which one can only write “they are related”?

### 5. Repeat: go around the three once more

Look over the named lines and go around steps 2 to 4 once more. When many lines with the same name continue, something important that has not been pointed out yet may be hidden in that name. Point it out, draw a circle, and join the lines again.

There are two questions for checking.

- Have several lines with similar names appeared?
- After one more round, does the redrawn diagram hardly change? If it does not change, go on to the next step.

### 6. Lift up: put what sits right on top

With the circles where lines gather as clues, choose what sits right and put it on top for the time being. It is not decided by the number of lines alone. Then, with what was put on top as the head, go around the earlier steps once more.

- **Connect the rest to what is on top**: go back to 3. Check, for each remaining circle, under which of the things on top it falls, and hang it there.
- **It does not fit**: go back to 2. Set up the grouping again, or divide what is mixed in one circle. Things whose place cannot be decided right away are put for the time being under “Other”.
- **It does not sit right**: replace what was put on top.

When the rest fits, it becomes the tree of the entrance. The words lined up at the top are the entrance.

In a tree, one thing can be placed in only one spot. A line that straddles two branches falls outside the tree. These side lines are not erased but kept as links.

There are four questions for checking.

- Do the words lined up at the top sit right? If not, choose again, even if they have many lines.
- Reading only the words lined up at the top, can a newcomer choose the place that has what they need?
- Is there anything that has few lines but would cause trouble if it were dropped? If there is, place it at the entrance too.
- Which lines fell outside the tree?

Have a newcomer use the finished tree. If the place where they got lost is one where words are lacking, go back to 2; if it is one where a connection cannot be seen, go back to 3. If what that person wants to start differs from the aim of the entrance, go back to 1.

### Go on while checking one thing at a time

<a id="ppf-tdd"></a>Each time one word or line is decided, one looks and checks, and decides the next with what has been learned. This site calls this way of proceeding “[naive test-driven development (test-driven development in which human judgment is the test)](naive-tdd.html)” (in Japanese). Carrying out the six steps just as they are is one case of it.

It is not something that is always needed for making an entrance. If you know the inside well and have an idea of the words that will come on top, there is also an order in which the words are lined up first and the lines are joined afterward. Which way to proceed is chosen by the person who designs the project.

## Example: the handover of a summer festival

<!--OPEN-->

<a id="ppf-example"></a>In this scene, a person who has long run the neighborhood's summer festival hands it over to the next person. The example was made by Claude and is not a record of an actual event.

### The first round: seven circles

The two first wrote on the paper “the entrance for the next person to start preparing for next year”, and spread out on the desk the materials gathered so far. What had nothing to do with next year's preparations was moved aside.

From there they pointed out seven words and circled them: date, venue, permits, neighbors, partner shops, staff meals and staff roster. They also told each other what each one was, for example that “permits” are the notices filed in order to use the road.

When they joined them with lines and gave the lines names, names that tell of money coming in and going out, such as “pay first”, kept appearing. But there was no circle called “money”. Names that begin with “if it rains” or “if complaints come” kept appearing too.

### The second round: adding the two that were hidden

They pointed out “money” and “decisions on the day”, circled them, and joined the lines again.

<figure class="glow-card reader-figure" data-zoom data-zoom-title="The line diagram of the summer festival"><img class="fig-compact fig-w30" src="../assets/img/project-pattern-facade-network-en.svg" alt="The line diagram of the summer festival. Three lines each gather at three circles: Date, Money and Decisions on the day. From Date to Venue, “once set, can book”; to Permits, “once set, can apply”; to Neighbors, “once set, tell them”. From Money to Partner shops, “from here, it comes in”; to Venue, “pay first”; to Staff meals, “pay first”. From Decisions on the day to Staff roster, “if it rains, rearrange”; to Partner shops, “if it rains, contact”; to Neighbors, “if complaints come, respond”." width="640" height="800" loading="lazy"><figcaption>The redrawn line diagram. Nine lines gather, three each, at date, money and decisions on the day.</figcaption></figure>

### Lift up: three words become the entrance

The three where the lines gather sat right with the two of them as the words of the entrance. These three are put on top, and the rest are hung below them.

<figure class="glow-card reader-figure" data-zoom data-zoom-title="The entrance tree of the summer festival"><img class="fig-compact fig-w30" src="../assets/img/project-pattern-facade-tree-en.svg" alt="The entrance tree of the summer festival. Under “Set the date”: Permits, Venue (link to Handle the money) and Neighbors (link to Decide on the day). Under “Handle the money”: Staff meals and Partner shops (link to Decide on the day). Under “Decide on the day”: Staff roster." width="640" height="490" loading="lazy"><figcaption>The tree of the entrance. The three lines that straddle branches are kept as links.</figcaption></figure>

The next person can start from three words, without memorizing nine lines. Because the side lines are kept, they can notice that changing the venue also changes the money to be paid.

Of the three words, only one was among the first seven circles. If the table of contents had been decided at the start, what concerns money and decisions on the day might have stayed scattered here and there in the materials.

## Writing the entrance sheet

<!--OPEN-->

<a id="ppf-sheet"></a>Once the tree is made, turn it into one sheet to hand to a newcomer. If words are only lined up, the newcomer cannot choose which to open.

### There are five things to write

<figure class="glow-card reader-figure" data-zoom data-zoom-title="An example of the entrance sheet"><img class="fig-compact fig-w30" src="../assets/img/project-pattern-facade-sheet-en.svg" alt="An example of the entrance sheet for the summer festival. The numbers are: one, the entrance words; two, when to open it; three, where to go; four, the side links; five, the list of everything. Three boxes, “Set the date”, “Handle the money” and “Decide on the day”, are lined up, and at the very bottom is the list of materials." width="640" height="664" loading="lazy"><figcaption>The entrance sheet of the summer festival. The numbers correspond to the five below.</figcaption></figure>

1. **The words of the entrance**: let people choose by what they need to do now. “Handle the money” conveys what is done there better than “Money”.
2. **When to open it**: let people who do not know the inside match it against their own situation.
3. **Where to go**: write where the materials are kept, or whom to ask.
4. **Side links**: keep the relations that fell outside the tree. Write where they go together with the name of the line.
5. **A list of everything**: let people who are used to it go there directly.

Explanations of the contents are not copied to the entrance. If they are copied, then when the contents change, only the entrance is left behind, out of date.

### The same shape in different settings

<div><div class="tablefit ks-stack"><table><thead><tr><th>Setting</th><th>What becomes the entrance</th><th>The contents it is tied to</th></tr></thead><tbody>
<tr><td>Meeting</td><td>Two or three lines, shown at the start, on what is to be decided today</td><td>Each of the materials, and the record of what was decided before</td></tr>
<tr><td>Long document</td><td>The list of questions on the first page</td><td>The chapters where the answers are written</td></tr>
<tr><td>Handover</td><td>One sheet lining up what to do</td><td>Procedures, records, and whom to ask</td></tr>
</tbody></table></div></div>

This site's contents page “[Contents: Movements of the Mind](shelf-mind.html)” (in Japanese) has the same shape. It adds just one sentence beside each title and leaves the text to the page it leads to.

## An example of a result: the flow of project design

<!--OPEN-->

<a id="ppf-flow"></a>“[The Flow of Project Design](design-flow-en.html)” is one diagram of what is happening at the same time inside a project.

### Four words serve as the entrance

“Conceive” is drawn in the diagram as if it were one process. In reality, many things are referred to and called up within it (“[How to read the diagram](design-flow-en.html#how-to-read-the-diagram)”). The other three are the same.

<div><div class="tablefit ks-stack"><table><thead><tr><th>Role in Facade</th><th>In the flow</th></tr></thead><tbody>
<tr><td>The words of the entrance</td><td>Analyze the current state, conceive, design, carry out</td></tr>
<tr><td>The complicated contents</td><td>What is referred to and called up within the four words</td></tr>
<tr><td>The side lines</td><td>The arrows that go back from carrying out to designing, and to analyzing the current state</td></tr>
<tr><td>The paths that go straight inside</td><td>The green labels in the diagram. Pressing one opens the overview of its page</td></tr>
</tbody></table></div></div>

### People can talk over where they are now

Without knowing everything inside, one can begin, with four words, to look at where one's own project is now. For example, in a meeting that talks only about how to make something, people can talk over whether to go back to “conceive”.

Fitting this to the roles in Facade is this page's reading.

## Comparing forms for seeing the whole on one sheet

<!--OPEN-->

<a id="ppf-compare"></a>There are other forms, too, for seeing something complicated on one sheet. What things are lined up by differs from form to form.

<figure class="glow-card reader-figure" data-zoom data-zoom-title="Four forms for seeing the whole on one sheet"><img class="fig-compact fig-w30" src="../assets/img/project-pattern-facade-forms-en.svg" alt="Four forms for seeing the whole on one sheet. A WBS is a tree divided by what is made. A Gantt chart is bars lined up on an axis of time. A mind map is branches that spread outward from the center. A concept map is a diagram in which circles are joined by lines and the lines are given names." width="640" height="615" loading="lazy"><figcaption>The four forms. What things are lined up by differs.</figcaption></figure>

### When the way of lining up differs, what can be seen differs too

The columns on the right are this page's reading.

<div><div class="tablefit ks-stack"><table><thead><tr><th>Form</th><th>What becomes easier to see</th><th>What becomes harder to see</th></tr></thead><tbody>
<tr><td><b>WBS</b> (work breakdown structure)</td><td>The scope of the work. Omissions and overlaps</td><td>The order, and relations that straddle branches</td></tr>
<tr><td><b>Gantt chart</b></td><td>The schedule and the actual progress</td><td>The relations among pieces of work</td></tr>
<tr><td><b>Mind map</b></td><td>The spread of ideas that come to mind</td><td>By what relation things are connected</td></tr>
<tr><td><b>Concept map</b></td><td>What is connected with what, and how</td><td>Timing and progress</td></tr>
</tbody></table></div></div>

<details><summary>More — how the original sources explain the WBS, the Gantt chart and the mind map</summary>

#### WBS

NASA's handbook defines the WBS as a product-oriented tree that lists all the products needed to accomplish the objective (2021, p.9). When it is put together well, costs and schedules can be added up from the bottom without assigning one piece of work to two or more elements (p.10). The order of the work is decided on the side of the schedule, which is made on the basis of the WBS (p.46).

#### Gantt chart

Clark, who explained this chart in 1922, gives showing facts in their relation to time as its foremost working. One reason it is easy to read was that the lines do not cross one another (pp.3, 5). Since there are no crossing lines, in the form given in this book the relations among pieces of work do not appear in the chart.

#### Mind map

Davies, who wrote a paper comparing them, sees the mind map as mainly a diagram of association. While it lets ideas spread without being bound to a form, Davies gives as a weakness that the kinds of connection are limited to simple association (2011, pages 3–4 of the copy).

</details>

### The closest is the concept map

Its form is close to steps 2 to 4 of the six. Novak and Cañas explain it as a diagram in which concepts are enclosed in circles or boxes and joined by lines, and words that express the relation are attached to those lines. They also write that it often takes three or more redrawings to reach a good map (2008, “Introduction” and “Constructing Good Concept Maps”).

What differs is when one chooses what to put on top.

- **The way of the two authors**: the question the map answers is decided first, the concepts are lined up in order from the most general, and then the lines are drawn.
- **The six steps**: what to put on top is chosen after the lines are drawn.

Deciding first the question the map answers is close to deciding the aim of the entrance in step 1. When one knows the inside well and has an idea of what will come on top, the order of the two authors may be faster.

<details><summary>More — an example of a concept map used as an entrance</summary>

The example the two authors give is materials on NASA's exploration of Mars. They were made so that from one map named “Home” one could go to the maps below it and to various materials (“Capturing and Archiving Expert Knowledge”). Lines that join concepts far apart are called “cross-links”, and correspond to the side lines of step 6.

</details>

### Hand over from one to another, without settling on one

- When bringing out ideas: a mind map
- When deciding the scope of the work after the entrance has been found: a WBS
- When putting together the schedule: a Gantt chart

## Situations where Facade is not enough

<!--OPEN-->

<a id="ppf-limits"></a>An entrance does not reduce the contents. Sometimes it only makes them harder to see. In situations like the following, an entrance alone may not be enough.

<div><div class="tablefit ks-stack"><table><thead><tr><th>Situation</th><th>What is likely to happen</th><th>What to do</th></tr></thead><tbody>
<tr><td>Someone reads only the entrance and feels they have understood</td><td>They decide without knowing the complicated circumstances inside</td><td>Write at the entrance the places to open before deciding</td></tr>
<tr><td>The contents have changed</td><td>The words of the entrance and the contents disagree</td><td>Whoever fixes the contents looks at the entrance too. Go around once, starting from what people who got lost say</td></tr>
<tr><td>What people want to start differs from reader to reader</td><td>A single entrance fits no one</td><td>Attach two entrances to the same contents</td></tr>
<tr><td>The words of the entrance do not get through to the other person</td><td>They do not know which to choose</td><td>Place a table of correspondence in between (“<a href="project-pattern-adapter-en.html">Adapter</a>”)</td></tr>
<tr><td>The contents are too tangled with one another</td><td>Whichever entrance one goes in by, one ends up reading everything</td><td>Before attaching an entrance, look again at how the inside is divided</td></tr>
</tbody></table></div></div>

The first is especially hard to notice. When people go ahead feeling they have understood, the gap remains afterward (“[What Is Comprehension Debt?](comprehension-debt-term-en.html)”).

## How this way of working may be read at each stage

<!--OPEN-->

<a id="ppf-stages"></a>Even when the same steps are handed over, what catches the eye is likely to differ from reader to reader. Here is how this way of working may be read at each stage of development, and what can be used as it is, with that reading. The names of the stages follow the table in the reader “<a href="developmental-stages-en.html#how-are-the-stages-of-development-generally-divided" data-source-note="stage-names">What Are Developmental Stages?</a>”. The two columns on the right are Claude's inference. The reading at every stage can be used as it is.

<div class="tablefit cols-3">

<!--STAGE-TABLE:method-project-pattern-facade-en-->

</div>

## Held questions

<!--OPEN-->

- Is the place where lines gather really an important place? Or is it a place that the person who drew them knows well?
- Up to how many words can an entrance have, for a newcomer still to be able to choose?
- When the person who made the entrance and the person who uses it join the lines differently, from whose diagram is it good to make the entrance?

## Related pages

<!--OPEN-->

These are the pages on the other “design pattern for projects”, on the definition of a pattern, and on how patterns are used on this site.

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="project-pattern-adapter-en.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">A Design Pattern for Projects: Adapter</span><span class="reader-linkcard__sub">A way of connecting people or knowledge with different words or ways of seeing, without rewriting either side.</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/project-pattern-adapter-en.html</span></span>
</a>
<a class="reader-linkcard glow-link" href="design-patterns-en.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">What Is a Design Pattern?</span><span class="reader-linkcard__sub">A name given to a pair: a design problem met again and again, and the way of solving it.</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/design-patterns-en.html</span></span>
</a>
<a class="reader-linkcard glow-link" href="site-design-patterns-en.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">Connecting This Site to Design Patterns</span><span class="reader-linkcard__sub">A list that lines up the 23 patterns from three viewpoints: organizing the content, the programs, and the theory and ways of doing things.</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/site-design-patterns-en.html</span></span>
</a>
</div>

## About this page

<!--OPEN-->

Claude wrote this page at pjdhiro's request (2026-12-24). The core of the six steps, namely raise the contrast, point out, connect, name, repeat and lift up, is pjdhiro's. What to do when raising the contrast (write the aim of the entrance, spread out the materials, move aside what is unrelated), the questions for checking, the summer festival example, the five things to write on the entrance sheet, and the table of how it may be read at each stage were added by Claude, and there is as yet no record of trying them in a real project. The history of design patterns and the bibliographic details are in “[What Is a Design Pattern?](design-patterns-en.html)”. Claude is responsible for the text.

<details><summary>Sources</summary>

- Novak, J. D., & Cañas, A. J. (2008). [The Theory Underlying Concept Maps and How to Construct and Use Them](https://cmap.ihmc.us/docs/theory-of-concept-maps). Technical Report IHMC CmapTools 2006-01 Rev 2008-01. Institute for Human and Machine Cognition. (Read in the version on the site of the authors' institute. Since it has no page numbers, places are shown by section name)
- Davies, M. (2011). [Concept mapping, mind mapping and argument mapping: what are the differences and do they matter?](https://doi.org/10.1007/s10734-010-9387-6) *Higher Education*, 62(3), 279–301. (Read in [a copy of the version placed on PhilArchive](https://web.archive.org/web/20240224195952/https://philarchive.org/archive/DAVCMM))
- NASA (2021). [NASA Work Breakdown Structure (WBS) Handbook](https://www.nasa.gov/wp-content/uploads/2023/08/nasa-work-breakdown-structure-handbook.pdf). NASA/SP-20210023927.
- Clark, W. (1922). [The Gantt Chart: A Working Tool of Management](https://archive.org/details/cu31924004570853). New York: Ronald Press.

</details>
