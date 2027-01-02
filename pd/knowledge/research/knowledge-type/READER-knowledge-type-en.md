---
title: "What Is a Knowledge Type?"
status: English edition of READER-knowledge-type.md, translated by Claude (2026-12-29, brought up to date on 2027-01-01) from the Japanese version last updated on 2026-12-31. The version it was translated from is recorded in docs/en-editions/translated-from.tsv. The UML marks and the figure drawn from them stay on the Japanese page only. Links to pages without an English edition go to the Japanese page with "(in Japanese)". When the Japanese page changes, change this page in the same piece of work.
date: 2026-12-29
---

# What Is a Knowledge Type?

<div class="reader-lead glow-card" id="kt-gist"><span class="reader-lead__label">In short</span>
<p>On this page Claude, checking against sources, sums up pjdhiro's view and explains the term knowledge type, which this site set up.</p>
<p>Question: what about a page does its knowledge type tell, and how are the types divided?</p>
<p>Answer for now: it is a kind given to a page by comparing it to a part of a program. It is given in two layers: which part of the site the page is, and what it does within that part. Whether the page has a procedure is an important thing to look for.</p>
<p>Outline: the page first places a provisional definition, and goes on to how the term has been described and its history, why it was needed, how it differs from neighboring views, what is hidden in its shadow, the five stages, its meaning within the site, the stages of development, and the boundary between fact and analogy.</p>
</div>

How many pages there are of each kind, across all the pages of this site, is on the following page.

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="site-knowledge-type-en.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">Knowledge Types: Comparing Pages to Parts of Code</span><span class="reader-linkcard__sub">The kinds into which the public pages are divided by comparing them to the parts of a program, and the number of pages of each.</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/site-knowledge-type-en.html</span></span>
</a>
</div>

<p class="reader-summary__title">Overview</p>

<p class="reader-lead"><span class="reader-lead__label">Question</span>What about a page does its knowledge type tell, and how are the types divided?</p>

<div class="reader-lead"><span class="reader-lead__label">Current answer</span>
<p>It is a kind given to one page by comparing it to a part of a program. It is given in two layers. Layer 1 is which part of the site the page is (a place, such as explanation, design documents, main body or tools). Layer 2 is what the page does within that place (its working, such as serving as a contents page, a how-to, a library or test code). An important thing to look for in dividing is whether there is a procedure. How-to pages, which give a procedure, are seen as calling library pages, which explain what a term means.</p>
</div>

<details><summary>Key points — definition, this page's viewpoint, conditions where it works</summary>

🚧 Under construction

</details>

## How can a knowledge type be provisionally defined?

<!--OPEN-->

<div><p>This page provisionally places a knowledge type as a kind given to one page, in two layers, by comparing the page to a part of a program. Layer 1 is the place, and there are the following six.</p><div class="tablefit cols-4 ks-stack"><table><tr><th>Place</th><th>Value of the mark</th><th>What is written there</th><th>In terms of places in a repo</th></tr> <tr><td>Explanation</td><td><code>readme</code></td><td>What this site is, how to read it, and what is where</td><td><code>README.md</code> at the root</td></tr> <tr><td>Design documents</td><td><code>docs</code></td><td>The design and structure of the site itself, and its correspondence with outside frameworks</td><td><code>docs/</code></td></tr> <tr><td>Main body</td><td><code>src</code></td><td>Theory, terms, procedures, records</td><td><code>src/</code></td></tr> <tr><td>Originals</td><td><code>vendor</code></td><td>The very text of outside authors (translations and copies of originals). This site's readings are kept apart in notes</td><td><code>vendor/</code> (source brought in from outside)</td></tr> <tr><td>Tools</td><td><code>bin</code></td><td>Things that receive input and return a result</td><td><code>bin/</code> (things that can be run)</td></tr> <tr><td>Outside</td><td><code>outside</code></td><td>Redirects from old URLs, and so on</td><td>Outside the main body</td></tr></table></div><p>Layer 2 is the working, that is, what the page does in that place, and there are the following ten. The meaning is read in combination with layer 1. For example, the same test code is, within the design documents, a yardstick for checking the pages of the site, and, within the explanation, a caution to go through before reading, about ways the site may be misread.</p><div class="tablefit cols-4 ks-stack"><table><tr><th>Knowledge type</th><th>Value of the mark</th><th>Analogy in code</th><th>In terms of places in a repo</th></tr> <tr><td>Contents page</td><td><code>map</code></td><td>Facade (an entry point that shows the parts inside, put together). Includes the index of libraries (the glossary)</td><td>The <code>index</code> at the entrance (holds no content of its own; lists the pages under it)</td></tr> <tr><td>How-to</td><td><code>proc</code></td><td>Implementation (function body). A procedure is written in it</td><td>Function bodies in <code>src/</code></td></tr> <tr><td>Standard library</td><td><code>std-lib</code></td><td>The meaning of a general term. There is only a name, with no implementation</td><td>The standard library that comes with the language</td></tr> <tr><td>Self-made library</td><td><code>own-lib</code></td><td>Terms, tentative readings and hypotheses that this site set up</td><td>A <code>lib/</code> one wrote oneself</td></tr> <tr><td>External library</td><td><code>ext-lib</code></td><td>The terms and theories of outside authors, brought in. In the place for originals it is a translation or copy; in the main body it is a concept page that explains a term belonging to one theory</td><td>A library installed from outside (third party)</td></tr> <tr><td>Adapter</td><td><code>adapter</code></td><td>Connects outside theories and general terms so that they can be used with this site's way of cutting (how it divides things up)</td><td><code>adapters/</code> (the layer that connects things from outside)</td></tr> <tr><td>Test code</td><td><code>test</code></td><td>Things for checking: conditions before use, questions for readers to ask about their own case, misreadings to watch for, yardsticks</td><td><code>tests/</code></td></tr> <tr><td>Record</td><td><code>log</code></td><td>Logs of experience, work and reading, and results of having applied something once and checked it</td><td><code>logs/</code>, <code>CHANGELOG</code></td></tr> <tr><td>Other</td><td><code>other</code></td><td>Matches none of these</td><td>―</td></tr> <tr><td>Outside the kinds</td><td><code>outside</code></td><td>Redirects, 404, pages put away, samples for development, records of generation. Pairs with "outside" in layer 1</td><td>Outside the main body, such as redirects from old places</td></tr></table></div><p>The column "In terms of places in a repo" borrows the names of folders and files often seen in software repos, to make it easier to picture where a piece of information is placed. It is an analogy; these are not the names of actual folders.</p><p>An important thing to look for in dividing the kinds is whether there is a procedure. If it is not a procedure, it cannot be executed, however much knowledge is written. Library pages do not write how to do things; they are called from how-to pages. On the other hand, for people who are already doing it, they are useful as shared names attached to what those people are doing.</p></div>

## How has the knowledge type been described until now?

<!--OPEN-->

None applicable. This is a term that this site set up, and there are no earlier descriptions of it.

## Where did the term knowledge type come from?

<!--OPEN-->

<div><p>This is a term that this site set up in December 2026, when dividing the kinds of pages. The name combines knowledge and type.</p><p>🚧 Its relation to nearby terms (names of software parts, types of documents) is under construction</p></div>

## Why was the term knowledge type needed?

<!--OPEN-->

<div><p>The pages of this site have been divided by the names of containers: concept pages and reading pages. But the reading pages, too, are a mixture: some explain what a term means, some give a procedure, some only guide, and some are records. With the names of containers alone, it remains hard to tell which rules each page should keep. The knowledge type is a term set up as one filter for telling which rules apply to which pages, and for managing the pages. It is one of a number of ways of dividing, and is used side by side with the others.</p></div>

## How does it differ from neighboring views?

<!--OPEN-->

<div><p>This site reads the kinds of pages in four views. The knowledge type looks at what kind of part one page works as. The relations of making files, placing them and where they run are taken care of by the views of <a href="uml-en.html">UML</a> and the <a href="c4-model-en.html">C4 model</a>. The type of the content within one page, and its framework, are taken care of by the view of <a href="dita-en.html">DITA</a>.</p></div>

## Fine points hidden in the shadow of the knowledge type

<!--OPEN-->

<div><p><b>How to judge:</b> first decide the place in layer 1. If the page only redirects or is not public, it is outside; if it writes, for people who come for the first time, what the site is and how to read it, it is explanation; if it writes the design of the site itself or its correspondence with outside yardsticks, it is design documents; if it receives input and returns a result, it is tools; if it translates or copies the very text of an outside author, it is originals; if it is none of these, it is the main body. Next, decide layer 2, as the working within that place. Apply all of the following questions to the main content of the page. If one answer is "yes", that is its knowledge type. If two or more are, do not decide by amount alone, but examine which of them the question and answer at the opening of the page are directed at, and settle on one. What cannot be settled is decided by pjdhiro, as an example that is hard to judge. A child page takes the same kind as its parent only when both are libraries (standard or self-made). For a page made by moving a chapter out of a how-to, the kind is decided by its content. When a page on a tentative reading that this site set up is placed as a child under a standard library, that child stays a self-made library (for example, <a href="no-road-ahead-en.html">What Is Time: The Direction of Time – No Road Ahead of Me</a>). The parent may also be a contents page.</p><div class="tablefit ks-stack"><table><tr><th>No.</th><th>Question</th><th>If yes</th></tr> <tr><td>1</td><td>Is layer 1 outside?</td><td>Outside the kinds</td></tr> <tr><td>2</td><td>Is a sequence of actions to carry out (a procedure) the main content?</td><td>How-to</td></tr> <tr><td>3</td><td>Does it argue nothing itself, and only guide to other pages and list them?</td><td>Contents page</td></tr> <tr><td>4</td><td>Does it write what happened, with dates, or the result of having applied something once and checked it?</td><td>Record</td></tr> <tr><td>5</td><td>Are conditions before use, questions to ask about one's own case, or misreadings the main thing?</td><td>Test code</td></tr> <tr><td>6</td><td>Does it bring in the terms and theories of an outside author (translating or copying the text without rewriting it, or explaining, on a concept page, a term as belonging to one theory)?</td><td>External library</td></tr> <tr><td>7</td><td>Does it connect other people's theories or general terms with this site's way of cutting?</td><td>Adapter</td></tr> <tr><td>8</td><td>Does it explain what a term, a tentative reading or a hypothesis means?</td><td>Standard if it is a general term, self-made if this site set it up</td></tr> <tr><td>9</td><td>Matches none of these</td><td>Other</td></tr></table></div><p><b>The difference between standard and self-made:</b> a standard library and a self-made library have different rules for writing. A standard term has "how it has been described until now", and this site's reading is placed as one of the many implementations of that term. A self-made term does not have that, so the page writes what it was set up from, which part of a nearby standard term it uses, and where it differs.</p></div>

## Applied to the five stages of creation

<!--OPEN-->

🚧 Under construction. <a id="kt-five"></a>How a knowledge type comes about cannot be written yet. It is a term this site set up only in December 2026, and there is no record yet of what happens to the people who use it.

## What does the knowledge type refer to within this site?

<!--OPEN-->

<div><p>This site reads its public pages as a system in which a human or an LLM agent reads them and does work on the basis of what was read, and writes both layers at the head of every public page as HTML marks: <code>pd-knowledge-place</code> for layer 1 and <code>pd-knowledge-type</code> for layer 2. Pages without the mark, and values outside the rules, are stopped by the check before publication. How many pages there are of each kind, and what does not fit, are in "<a href="site-knowledge-type-en.html">Knowledge Types: Comparing Pages to Parts of Code</a>".</p></div>

## How might it be received, depending on the stage of development?

<!--OPEN-->

It can be inferred that the term knowledge type may be received in different directions depending on the stage of development of the mind. The same question, "What is the knowledge type of this page?", can sound like a tag for administration, like a classification with a right answer, or like an occasion to think about how the reader will use the page. The table below pairs, stage by stage, the statements of the original source with an inference from them.

<!--WORD-TABLE:knowledge-type-en-->

## How far is it fact, and from where is it an analogy?

<!--OPEN-->

<div><p>Pages are not executed like a machine. They work only when someone reads them. Nor is it determined, in the way a call in a program is, which page will be called. The same page works differently depending on the reader's knowledge. The names of program parts are an analogy for telling apart the workings of pages, and say no more than that.</p></div>

## Held questions

<!--OPEN-->

🚧 Under construction

## About this page

<div><p>The kinds, the values of the marks and the questions for judging were copied from what this site decided for dividing the kinds of pages. Claude is responsible for the text.</p></div>

## Sources

None applicable. This is a term that this site set up, and there is no outside original.
