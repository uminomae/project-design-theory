---
title: "Knowledge Types: Comparing Pages to Parts of Code"
status: English edition of READER-site-knowledge-type.md, translated by Claude (2026-12-29) from the Japanese version last updated on 2026-12-29. The version it was translated from is recorded in docs/en-editions/translated-from.tsv. The UML marks and the figure drawn from them stay on the Japanese page only. Links to pages without an English edition go to the Japanese page with "(in Japanese)". When the Japanese page changes, change this page in the same piece of work.
date: 2026-12-29
---

# Knowledge Types: Comparing Pages to Parts of Code

<div class="reader-lead glow-card" id="skt-gist"><span class="reader-lead__label">In short</span>
<p>Here pages are sorted into kinds by comparing them to the parts of a program. On this page Claude, on its own initiative, applies those kinds to this site's public pages, counts the pages of each kind, and checks how well the kinds fit.</p>
<p>Question: if pages are parts of a program, which parts are the most numerous?</p>
<p>Answer for now: library pages, which explain what terms mean, are the most numerous at more than half, and how-to pages, which set out steps to follow, are fewer than one in ten.</p>
<p>Outline: the page first says what kind of system this site is read as, then shows the number of pages of each kind, and goes on to whether the kinds fit and what does not fit.</p>
</div>

<p class="reader-summary__title">Overview</p>

<p class="reader-lead"><span class="reader-lead__label">This page</span>The kinds into which the public pages are divided, by comparing them to the parts of a program, are called knowledge types. The kinds are given in two layers. Layer 1 is which part of the site a page is (its place). Layer 2 is what it does within that part (its working). They are written at the head of every public page as the HTML marks <code>pd-knowledge-type</code> (layer 2) and <code>pd-knowledge-place</code> (layer 1). The parent page is <a href="site-architecture-en.html">Contents: Types of Pages</a>.</p>

<p class="reader-lead"><span class="reader-lead__label">Question</span>If pages are parts of a program, which parts are the most numerous?</p>

<div class="reader-lead"><span class="reader-lead__label">Current answer</span>
<p>Library pages, which explain what terms mean, are numerous, and how-to pages, which set out steps to follow, are few (<!--KIND-LEAD-EN-->). Every public page has been given a kind, and the number of pages in Other, which fit none of the kinds, is <!--KIND-OTHER-->. Whether the lines between the kinds are drawn rightly has not been checked yet.</p>
</div>

## What kind of system is this read as?

<!--OPEN-->

<div><p>Knowledge types are a view that compares files to the parts of a program. This site is not an ordinary program, so this chapter first sets out how it is read as one. All of the knowledge types stand on this reading.</p><div class="tablefit ks-stack"><table><tr><th>Question</th><th>The reading in this view</th></tr><tr><td>What system is it?</td><td>The public pages are read as <b>a system in which a human or an LLM agent reads them and does work on the basis of what was read</b></td></tr><tr><td>What is the code?</td><td>The pages themselves. <b>Code written in natural language for humans and LLMs</b>. One page is seen as one part</td></tr><tr><td>What is a page close to?</td><td><b>A library</b>. A how-to written with the names of concepts does not run unless the reader has the content of what it calls</td></tr><tr><td>What is installing?</td><td>The reader coming to have the knowledge</td></tr><tr><td>Who uses it?</td><td>Readers. Both humans and LLM agents</td></tr><tr><td>How the parts are divided</td><td>One page is given a <b>knowledge type</b> in two layers. Layer 1 is the place (explanation, design documents, main body, originals, tools, outside). Layer 2 is the working within that place (contents page, how-to, standard library, self-made library and so on), and one is given by the main content. The meaning is read from the two as a pair. An English edition has the same knowledge type as the Japanese page it comes from</td></tr><tr><td>How it is kept</td><td>Layer 2 as the mark <code>pd-knowledge-type</code> and layer 1 as the mark <code>pd-knowledge-place</code> are put into all of the public HTML. Pages without them are stopped by a check</td></tr><tr><td>What it does not handle</td><td>The relations of making files, placing them and where they run (taken care of by UML and C4). The type of a page and its framework (taken care of by DITA)</td></tr></table></div><p>The meaning is read from the two as a pair. For example, even for the same test code, within the design documents it is a page that inspects the site with an outside yardstick, and within the explanation it is a warning about misreadings, to be checked before reading. The important thing to look for in dividing is whether there is a procedure. Library pages do not write how to do things, and are called from how-to pages.</p></div>

## The number of each kind

<details id="skt-i-kt" data-peek hidden><summary>How to read the figure of knowledge types</summary>

The upper row is the places of layer 1, and shows which part of the site it is. Below are the workings of layer 2. A box is a kind, and the number beside its title is the number of pages. In layer 2, the colored box is how-to, which has procedures. The dotted frame puts together the four kinds of libraries, which explain what terms mean: the three kinds counted as libraries in the overview, and the adapters. The arrows face the direction of guiding and calling. The numbers are counted, each time this page is remade, from the marks in the head of the <!--KIND-TOTAL--> public Japanese pages of pd. The <!--KIND-OUTSIDE--> pages outside the kinds, such as redirects and 404, are not included in this number, and are shown separately in the box at the right end. The numbers in layer 2 are totals over the pages in every place.

</details>

<p><b>Figure of knowledge types</b> <a class="info-i" href="#skt-i-kt" aria-label="About how to read the figure of knowledge types"></a></p>

<div><figure data-zoom data-zoom-title="Figure of knowledge types"><!--KIND-FIGURE-EN--></figure></div>

<div><p>The meaning of the kinds (the analogy with code), and the questions for judging which kind to give to a page, are in the concept page "<a href="knowledge-type-en.html">What Is a Knowledge Type?</a>". Here, the numbers from applying them to the public pages of this site are shown.</p><p><b>Layer 1: place</b></p><!--KIND-PLACES-EN--><p><b>Layer 2: working</b></p><!--KIND-ROLES-EN--> <p>The numbers are counted, each time this page is remade, from the marks of the <!--KIND-TOTAL--> public Japanese pages of pd. The <!--KIND-OUTSIDE--> pages outside the kinds are not included in this number. The numbers in layer 2 are totals over the pages in every place. For example, the pages in design documents are divided among contents page, adapter, test code and record. Outside and Outside the kinds are redirects, 404, things put away, samples for development and records of generation, and they always come as a pair. English editions are of the same kind as the page they come from, so they are not counted. The pages of Exploring Creation, What Is Consciousness and Kesson-Driven Thinking are not included either.</p></div>

## Does it fit?

<div><p>Every public page has been given a knowledge type. The number of pages in "Other", which fit none of the kinds, is <!--KIND-OTHER--> (the screener, a tool). This only says that few pages fit none of the kinds; it does not say whether the lines between the kinds are drawn rightly (see "What does not fit" below). Pages without the mark, and values outside the rules, are stopped by the check before publication.</p></div>

## What does not fit

<div><ul><li>Where the analogy fails: this is in the chapter "How far is it fact, and from where is it an analogy?" of the concept page "<a href="knowledge-type-en.html#how-far-is-it-fact-and-from-where-is-it-an-analogy">What Is a Knowledge Type?</a>".</li><li>Test code and record were sorted by Claude, who read the text. The line between these two is still rougher than for the other kinds. The line between test code and adapter is drawn by what one gets back on applying the page to something. If "in our words, this is how it reads" comes back, it is an adapter; if "it fits" or "it does not fit" comes back, it is test code. Test code is limited to pages used for checking; a page that reports the results of a check already made goes into record.</li><li>A page is an adapter if its metadata can state three things: the shared rule by which it groups things (this site's way of cutting), what it connects, and why they can be connected. An adapter may connect theories that look at one thing from different places (<a href="blind-men-elephant.html">The Blind Men and the Elephant</a>, in Japanese), or connect separate things in which an overlapping shape is seen (<a href="structural-similarity-en.html">structural similarity</a>). A page that explains a shape or a concept itself is on the side that is connected, so it is placed in a library.</li><li>The meaning of each pair of place and working has not been written out in full yet.</li><li>The lines between the kinds are rough. When a page fits two kinds, amount alone does not decide: the question and the answer at the start are examined to see which kind they face, and the page is given that one. Pages that cannot be settled this way are decided by pjdhiro, as examples that are hard to place.</li><li>This way of dividing is one of a number of ways of dividing. It is used as one filter for telling which rules apply to which pages, and for managing pages.</li></ul></div>

## About this page

<div><p>The kinds were copied into HTML marks from the sorting of 2026-12-16. The places of layer 1 were divided on 2026-12-17, and README and app, which had been in layer 2 until then, were moved to explanation and tools in layer 1. For the reading pages, Claude read the text and decided the kind. The numbers are counted from the marks with a tool. The values of the marks are compared with the list of rules by the check before publication.</p></div>
