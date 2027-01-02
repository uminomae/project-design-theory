---
title: "Using the Current State Analysis Framework for Creation: Design Patterns for Information"
status: English edition of READER-creation-framework-patterns.md, translated by Claude (2027-01-01) from the Japanese version last updated on 2026-12-27. The version it was translated from is recorded in docs/en-editions/translated-from.tsv. The UML marks and the figure drawn from them stay on the Japanese page only. Links to pages without an English edition go to the Japanese page with "(in Japanese)". When the Japanese page changes, change this page in the same piece of work.
date: 2027-01-01
---

# Using the Current State Analysis Framework for Creation: design patterns for information

<div class="reader-lead glow-card" id="cfp-gist"><span class="reader-lead__label">In short</span>
<p>This page, written by Claude at pjdhiro's request, describes how to use the Current State Analysis Framework for Creation as a tool for design that uses design patterns.</p>
<p>Question: when stuck in a design, how can one find, among the many design patterns, one that seems to fit?</p>
<p>Answer for now: write in one sentence what is colliding with what right now, and look up the pattern close to that sentence.</p>
<p>Outline: the page looks briefly at the five words, goes on to the steps for searching, two examples, and a table for looking up the 23 patterns, and finally looks at where this framework and the patterns are alike.</p>
</div>

<p class="reader-summary__title">Overview</p>

<p class="reader-lead"><span class="reader-lead__label">Question</span>A design pattern gives a name to a pair: a design problem met again and again, and a way of solving it. Even if one remembers the names, the names do not tell which of them fits the trouble in front of one. How can one search for a pattern by starting from the trouble?</p>

<div class="reader-lead"><span class="reader-lead__label">Current answer</span>
<p>The Current State Analysis Framework for Creation is pjdhiro's framework of thinking, which looks at the movement by which things come into being with five words: field, wave, edge, vortex and bundle. Of these, the edge points to the border where different things meet and collide.</p>
<p>Where one is stuck in a design, there is a collision, such as "I want to change it, but I do not want to change it". Writing it as an edge, in one sentence, gives a clue for finding a pattern.</p>
<p>Whether the pattern found fits is checked with the vortex. One looks at whether the two that collided work as one while remaining distinguishable.</p>
<p>The 23 patterns brought together by Gamma and three others are for the design of programs. This page tries applying the same way of seeing to organizing information as well, such as documents and tables of contents.</p>
</div>

## Using the five words in design

<!--OPEN-->

<a id="cfp-words"></a>Here are the meanings of the five words and what to look at in design. What to look at in design was written by Claude.

<div class="tablefit cols-3 ks-stack">

| Word | Meaning | What to look at in design |
|---|---|---|
| Field | A stable state, like the sea before waves rise | The form that is working now without trouble |
| Wave | Differences arise in the field and rise as a sway | What has changed, or what one has come to want to change |
| Edge | The border where different things meet and collide | Which two things are both non-negotiable |
| Vortex | Rises as one whole. The two remain distinguishable, yet it is as if they were one | How the two work as one while both remain |
| Bundle | A gathering that remains as a new form. It becomes the next field | What remains, and what trouble it seems likely to bring next |

</div>

The five stages look like steps taken one after another, and they also look as if they happen at the same time. It cannot be said for certain either that they go in order or that they all run in parallel. In design, too, there is no need to start writing from the field. If the edge comes into view first, write from the edge.

## Steps for finding a pattern from the edge

<!--OPEN-->

<a id="cfp-steps"></a>The one who takes the steps is the person who designs. If one place of trouble is in view, the steps can begin. Each time one looks at one trouble, one goes around once.

### 1. Set the range — narrow it to the one place of trouble now

Do not look at the whole at once; narrow it to the one place where there is trouble now.

There is one question to check.

- Where has the work come to a stop now?

### 2. Write the edge — put the two that collide into one sentence

Apply the five words, and set the two that collide side by side, as in "I want to …, but I do not want to change …".

There is one question to check.

- Are the two both really non-negotiable?

### 3. Look it up in the table — find a close row

In the left column of [the table of the 23 patterns](#cfp-table), look for a row close to the sentence written. If several rows are close, choose one, and keep the other candidates too.

There is one question to check.

- Is it the way of colliding that is close, not the wording?

### 4. Check with the vortex — do they work as one while the two remain?

Try applying the chosen pattern to the place of trouble.

There are two questions to check.

- Do the two work as one while remaining distinguishable?
- Would it be enough simply to remove one of them? If so, a pattern may not be needed.

### 5. Set down the insight — write down the next edge

The form that has come about becomes a bundle, and then the next field.

There is one question to check.

- What edge does that form seem likely to give rise to next?

### Why the edge is looked at first

In <a href="https://www.artima.com/articles/how-to-use-design-patterns">an article of 2005</a>, Gamma recommends not putting patterns in from the start, but using them once the problem has started to become clear. The order of looking at the edge first points in the same direction as this recommendation.

### An example from a program — changing the payment company

This is an example made up by Claude.

- Field: the order screen calls the payment system of the present company, and it works.
- Wave: it has been decided to change to another company. The new system is called in a different way.
- Edge: the way of calling that the order screen expects and the way the new system is called do not match. One wants to rewrite neither of them.
- Vortex: one thing is placed between them, and it changes the way of calling. The two work as one payment while staying different. This is the Adapter row of the table.
- Bundle: the form placed in between remains, and becomes the starting point the next time the company is changed. If two companies come to be used at the same time, a new edge arises there again.

There is also a form that does not get that far. If branches saying "if it is the new company" are added here and there in the order screen, it works, but the two ways of calling remain in collision.

### An example from organizing information — giving handover documents an entrance

This, too, is an example made up by Claude.

- Field: there are about fifty work documents, and those used to them know which is where.
- Wave: a new person joins.
- Edge: one wants to leave the documents as intricate as they are, but the new person wants to begin simply.
- Vortex: the documents stay as they are, and a one-page table of contents with three words on it is placed in front. Those used to the documents can still open them directly, as before. This is the Facade row of the table.
- Bundle: the table of contents remains as a new form for looking over the work. As the documents increase, a next edge seems likely to arise: the table of contents and the content drift apart.

A form that does not get that far is to rewrite the documents as one short booklet and throw the originals away. It becomes simple, but the intricate content is what disappears.

## Looking up the 23 patterns from the edge

<!--OPEN-->

<a id="cfp-table"></a>The 23 patterns brought together by Gamma and three others are matched here with the edge and the vortex. Claude did the matching. The original does not write in the five words.

### Creating — how to make things

<div class="tablefit cols-3 ks-stack">

| What collides with what (edge) | Pattern | How the two become one while both remain (vortex) |
|---|---|---|
| The parts that form a set should match, but which set to use should not be fixed in advance | Abstract Factory | The interface for making them stays one and the same, while the whole set of parts can be swapped |
| The procedure of assembly should stay the same, but the result should vary | Builder | Things of different forms come out of one procedure |
| Things are made within a common flow, but what to make cannot be decided there | Factory Method | The flow is placed above and the judgment of what to make below, and they move as one continuous whole |
| The same thing is wanted, but with small changes | Prototype | A sample is copied, and the copy is altered |
| It should be usable from anywhere, but having two would be a problem | Singleton | Only one is made, and everyone uses it (hard to match with the vortex; see the note after the tables) |

</div>

### Assembling — how to combine things

<div class="tablefit cols-3 ks-stack">

| What collides with what (edge) | Pattern | How the two become one while both remain (vortex) |
|---|---|---|
| The interface of the part at hand and the interface that is required do not match | Adapter | Neither is rewritten; one thing in between changes the interface |
| Both the form seen by the user and the way it is made inside should be changeable independently | Bridge | The two are connected while kept apart, and work as one while being changed separately |
| A single thing and a collection of things are different, but they should be handled in the same way | Composite | The distinction between part and whole remains, and the way of handling becomes one |
| A function should be added, but the original thing should not be changed | Decorator | The original is wrapped from outside, and the wrapped whole is used in the same way as the original |
| The content is intricate, but it should be simple to use | Facade | The content stays as it is, and one entrance is added in front |
| Many fine-grained things are needed, but holding each one separately is too heavy | Flyweight | What is common is shared by all, and what differs from place to place is passed in when used |
| The real thing should be used, but it is far away, or heavy, or not everyone may be allowed to use it | Proxy | A stand-in takes its place with the same interface as the real thing, and connects to the real thing when needed |

</div>

### Behaving — how things work with one another

<div class="tablefit cols-3 ks-stack">

| What collides with what (edge) | Pattern | How the two become one while both remain (vortex) |
|---|---|---|
| Something is to be requested, but the side that requests does not know who can take it on | Chain of Responsibility | The request is passed along in order, and stops at the one who can take it on |
| The side that requests and the side that carries out should not be directly connected | Command | The request becomes a thing of its own, and can be stored up or recorded between the two |
| The short sentences people write and the procedure that runs a machine differ in form | Interpreter | A grammar is set, and the sentences are interpreted and run just as they were written |
| The things inside should be seen in order, but how the inside is made should not be shown | Iterator | The role of going through is placed separately, and things are received in order without knowing how the inside is made |
| They need to interact with one another, but if they are connected directly, they get tangled | Mediator | Each stays separate, and the interactions are gathered in one go-between |
| An earlier state should be restored, but the state inside should not be shown | Memento | The state is handed over for keeping without showing what is inside, and restored later |
| When one changes, the others should be brought in line, but none of them should reach into the inner workings of the others | Observer | The fact of the change is announced, and each adjusts by itself |
| It is one and the same thing, but its behavior differs with its state | State | The behavior is divided state by state, and from outside it is still used as one thing |
| The purpose is the same, but the way of doing it should be replaceable | Strategy | The way of doing it is made into a part, and swapped while the side that uses it stays as it is |
| The skeleton of the procedure does not change, but some steps differ from case to case | Template Method | Gaps are left in the skeleton, and the lower level fills in only the steps that differ |
| New operations should keep being added, but how the elements are made should not be changed | Visitor | The operations are gathered separately, and visit each element in turn to do their work |

</div>

<details><summary>Note — how far this can be said</summary>

- An edge could be written for every row. Since patterns are answers to design troubles in the first place, it can also be said that this is only to be expected. It is no proof that the five words are right.
- The one that is hard to match with the vortex is Singleton. Because only one is made, the form "the two remain distinguishable, yet it is as if they were one" is not clear.
- The intent of the patterns was checked in the list in the appendix of the four authors' <a href="https://web.archive.org/web/2015/http://www.cs.duke.edu/courses/fall00/cps108/readings/patterns-orig.pdf">1993 paper</a> and in <a href="https://cmu-17-214.github.io/s2022/slides/20220419-design-patterns-tour.pdf">course materials</a> of Carnegie Mellon University. In the 1993 paper, Facade is named Glue, Decorator is Wrapper, Singleton is Solitaire, and Visitor is Walker.
- There is no need to use all 23. Gamma gives trying to use them all as an example of bad use (the 2005 article).

</details>

## Where this framework and the patterns are alike

<!--OPEN-->

<a id="cfp-alike"></a>In the making of this framework, too, there are places that look like patterns. Four are given as clues for how to use the framework. It was not made by using patterns.

<div class="tablefit cols-3 ks-stack">

| Pattern it looks like | How it can be used in design | Notes |
|---|---|---|
| Facade | One can begin looking at intricate things with the five words as an entrance | It is not a typical example of Facade. It is a view that one might try using it that way |
| State | The question one asks can be changed according to which stage things appear to be in now | What a State diagram can draw is the side on which the stages look like steps taken one after another. The five stages also look as if they happen at the same time |
| Composite | Both the whole of a design and its parts can be looked at with the same five words | Settle on a single range to look at each time |
| Template Method | The skeleton of the procedure is fixed, and the content is filled in for each design | The five words do not always appear in order |

</div>

## Held questions

<!--OPEN-->

- Can an edge be written for every pattern because this way of seeing suits design? Or is it because any trouble at all can be written as an edge?
- Even when the sentence of the edge is the same, the pattern that fits sometimes differs. What separates them?
- Besides the 23, are there patterns to be found by starting from the organizing of information?

## About this page

<!--OPEN-->

This page was written by Claude at pjdhiro's request (2026-12-26). The five words are pjdhiro's, and their meanings were copied from the provisional definition of the five stages of creation. The view of using this framework as a tool for design is pjdhiro's. The way the steps are written, the two examples, and the matching with the 23 patterns were written by Claude, and there is no record yet of trying them in an actual design. Claude is responsible for the text.

<details><summary>Sources</summary>

- Gamma, E., Helm, R., Johnson, R., & Vlissides, J. (1993). [Design Patterns: Abstraction and Reuse of Object-Oriented Design](https://doi.org/10.1007/3-540-47910-4_21). *ECOOP ’93*, LNCS 707, 406–431. (Read in [a copy on a university course page](https://web.archive.org/web/2015/http://www.cs.duke.edu/courses/fall00/cps108/readings/patterns-orig.pdf))
- Le Goues, C., & Vasilescu, B. (2022). [A Quick Tour of all 23 GoF Design Patterns](https://cmu-17-214.github.io/s2022/slides/20220419-design-patterns-tour.pdf). Course materials, Carnegie Mellon University.
- Venners, B. (2005). [How to Use Design Patterns: A Conversation with Erich Gamma, Part I](https://www.artima.com/articles/how-to-use-design-patterns). Artima.

</details>
