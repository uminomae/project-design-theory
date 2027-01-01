---
title: "How to Practice “Naive Test-Driven Development”"
status: English edition of READER-naive-tdd.md, translated by Claude (2027-01-01) from the Japanese version last updated on 2026-12-29. The version it was translated from is recorded in docs/en-editions/translated-from.tsv. The UML marks and the figure drawn from them stay on the Japanese page only. Links to pages without an English edition go to the Japanese page with "(in Japanese)". When the Japanese page changes, change this page in the same piece of work.
date: 2027-01-01
---

# How to Practice “Naive Test-Driven Development”

<div class="reader-lead glow-card" id="ntd-gist"><span class="reader-lead__label">In short</span>
<p>At pjdhiro's request, Claude describes what is done in “naive test-driven development” and who does it.</p>
<p>Question: How should one go about making something when what would make it right cannot be written down in advance?</p>
<p>Answer for now: Decide on one thing, have a person look at it and check it, then use what was learned to decide what comes next.</p>
<p>Outline: The page lays out the three steps, follows them through the old story behind the word “polishing,” then looks at who takes the steps and where they are used.</p>
</div>

<p class="reader-summary__title">Overview</p>

<p class="reader-lead"><span class="reader-lead__label">Question</span>For some things, such as a single character in a poem or the wording of a table of contents, what would make them right cannot be written down in advance. What can be done, and in what order, to check them as they are made?</p>

<div class="reader-lead"><span class="reader-lead__label">Current answer</span>
<p>Before starting, decide who will make it and who will look at it and judge it. Each time the maker decides on one thing, the judge looks at it and says whether it fits. That answer determines whether to revise the same thing or move on to the next one.</p>
<p>The definition of “naive test-driven development” and the reason for calling it that are in <a href="project-tdd-en.html#ptd-definition">Connecting Test-Driven Development to “Naive Test-Driven Development”</a>.</p>
</div>

## The three steps

<!--OPEN-->

<a id="ntd-steps"></a>The numbers show the approximate order. The steps may overlap, and one may go back. Before starting, though, decide who will judge and what they will look at, and write this down in one sentence. If that decision comes after the work is done, what to look at may end up being chosen to suit what was made.

### 1　Decide on one thing — Keep it small and choose just one

The maker decides on just one thing and puts it in a form that can be seen. If it is a word, write it down. If it is a shape, draw it. Leave the rest undecided for now or keep it as it was.

The question for checking is this one.

- Is it small enough to tell what needs fixing if it does not fit?

### 2　Look and check — Does it fit?

The judge looks at what was decided on or tries it out. The judge then gives one of three answers: it fits, it does not fit, or it is still unclear. If the judge can say why, they add a few words.

The questions for checking are these two.

- Is the person chosen before the work began the one looking at it?
- If the reason cannot be put into words, has it been left that way? Or has a reason been forced into being?

### 3　Use what was learned to decide what comes next — Revise or move on?

What happens next depends on the answer.

- **It fits**: Settle on it and move on to the next thing.
- **It does not fit**: Put something else in the same place and look again.
- **It is still unclear**: Change how it is checked or who looks at it, then look again. It is also fine to set it aside and decide on something else first.

The questions for checking are these two.

- Is what was learned from the answer being used to decide what comes next?
- Is there anything left to decide? If there is nothing left, stop.

## Example — Following the steps through the old story behind “polishing”

<!--OPEN-->

<a id="ntd-case"></a>Reworking a piece of writing over and over is called “polishing” (推敲, *suikō*). The word comes from this story about Jia Dao, a poet of the Tang dynasty. Claude applied the steps to the story.

### The story

While riding a donkey, Jia Dao came up with two lines of poetry. “A bird roosts in a tree in the pond, and a monk knocks at a gate under the moon.”

But he could not settle on one character. Does the monk “push” (推) the gate or “knock” (敲) at it? The lines make sense with either character. On the donkey, Jia Dao made the motion of pushing the gate, then the motion of knocking at it. So absorbed was he that he wandered into the procession of the governor of the capital and was seized by officials.

The governor was Han Yu, who was also known as a poet. Jia Dao explained that he had been unable to settle on one character and had lost sight of his surroundings. Han Yu stopped his horse, thought for a while, and answered, “The character for ‘knock’ is better.” The two rode back side by side, talking about poetry.

### How the story fits the steps

<div class="tablefit ks-stack">

| Step | First round: Jia Dao checks for himself | Second round: Han Yu takes a look |
|---|---|---|
| 1　Decide on one thing | Choose just the one character that tells what the monk does at the gate. The candidates are “push” (推) and “knock” (敲). Leave the other characters as they are. | The same character and the same two candidates |
| 2　Look and check | Try out the gestures. The answer is “It is still unclear.” | Han Yu thinks it over and answers, “The character for ‘knock’ is better.” |
| 3　Decide what comes next | The character is still undecided, and Jia Dao keeps wavering. | The choice is “knock” (敲). |

</div>

Which character would fit was not written down anywhere before the poem was made. The judgment of the person who looked at the character settled the choice. This is what it means for human judgment to serve as the test in this way of proceeding.

### What is missing from the story

- **Choosing the judge before starting**: It was by chance that Jia Dao could have Han Yu look. Had that been decided, he might have been able to have someone look sooner, without going on wavering by himself.
- **The reason**: The story does not say why Han Yu chose “knock” (敲). Even without a reason that can be put into words, the answer gives a clue about how to move on.

<details><summary>Sources</summary>

The story follows “賈忤旨” [Jia Goes Against the Emperor's Wishes] in volume 8 of 何光遠『鑑誡録』 [He Guangyuan, *A Record of Examples and Warnings*] ([original text on Chinese Wikisource](https://zh.wikisource.org/wiki/鑑誡錄/卷八)). The Japanese in the original page is Claude's translation, and the English here follows that Japanese. Much the same story appears in [volume 19 of the first collection](https://zh.wikisource.org/wiki/苕溪漁隱叢話/前集19) of 胡仔『苕渓漁隠叢話』 [Hu Zai, *Collected Remarks by the Fisherman Recluse of Tiao Creek*].

Whether this actually happened is unknown. In [volume 3](https://zh.wikisource.org/wiki/韻語陽秋/卷三) of 葛立方『韻語陽秋』 [Ge Lifang, *Critiques of Verse*], Ge Lifang raises a doubt: Han Yu should already have known Jia Dao.

</details>

## Who takes the steps?

<!--OPEN-->

<a id="ntd-who"></a>There are two roles.

<div class="tablefit cols-4 ks-stack">

| Role | What they do | Who or what can take the role | Examples |
|---|---|---|---|
| Maker | Decide on one thing. Use the answer to decide what comes next. | Anything with intelligence. It can be a person or an AI. | A project designer, an agent, and others |
| Judge | Look at it and say whether it fits. | A person | A project designer, a reader, and others |

</div>

The judge is a person because this way of proceeding uses human judgment as the test. One person may take both roles. What tends to happen then is described in “[Weak points](project-tdd-en.html#weak-points)”.

When readers judge, they are asked to try it out and report where they got lost.

## Where is it used?

<!--OPEN-->

<a id="ntd-where"></a>On this site, it is used on the following two pages.

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="project-pattern-facade-en.html#ppf-tdd">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">A Design Pattern for Projects: Facade: Go on while checking one thing at a time</span><span class="reader-linkcard__sub">This is used when finding the words for the entrance by checking them one at a time. It is not something that must always be used.</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/project-pattern-facade-en.html#ppf-tdd</span></span>
</a>
<a class="reader-linkcard glow-link" href="test-driven-development.html#tdd-howto">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">What Is Test-Driven Development?: How to do it (in Japanese)</span><span class="reader-linkcard__sub">These are the steps for having an LLM make something and a person look at it and check it.</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/test-driven-development.html#tdd-howto</span></span>
</a>
</div>

## About this page

<!--OPEN-->

Claude is responsible for the text of this page. Limiting the role of maker to something with intelligence, such as a person or an AI, and giving project designers, agents and readers as examples are based on pjdhiro's view.<!--出どころ:発言 2026-12-29--> Dividing the work into two roles, the questions to check, and the application to the old story are Claude's proposals. There is as yet no record of measuring how well these steps work.
