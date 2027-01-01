---
title: "Contents: The Method of Project Design"
status: English edition of READER-design-rules.md, translated by Claude (2027-01-01) from the Japanese version last updated on 2026-12-29. The version it was translated from is recorded in docs/en-editions/translated-from.tsv. The UML marks and the figure drawn from them stay on the Japanese page only. Links to pages without an English edition go to the Japanese page with "(in Japanese)". When the Japanese page changes, change this page in the same piece of work.
date: 2027-01-01
---

# Contents: The Method of Project Design

<div class="reader-lead glow-card" id="dru-gist"><span class="reader-lead__label">In short</span>
<p>On this page Claude, at pjdhiro's request, gathers and lines up what is used when making a method of project design and when making it over again, and shows where to start reading.</p>
<p>Outline: the page first shows with a three-level diagram what it is a contents page of, then goes on in order to the whole of how the method is made, what each thing is, how things bear on each other, and methods from outside that help with both, and looks at records of trying it.</p>
</div>

<p class="reader-summary__title">Overview</p>

This contents page gathers what is used when making a method of project design and when making it over again. Of the three kinds of design on this site, it corresponds to the top one, 3 (how the design flow is made).

<figure class="glow-card reader-figure" id="dru-levels"><p class="fig-title"><b>What this contents page gathers belongs to level 3 of the three (how the design flow is made)</b></p><svg class="fig-compact" viewBox="0 -39 340 727" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="A three-level loop diagram. Level 3 carries the mark “This page”. As the mismatch between the design and reality grows, it is noticed more often. Noticing leads to more of each of these: 1 fixing the design, 2 reviewing the design method, 3 reviewing how to review. Reviewing at 3 increases 2, reviewing at 2 increases 1, and fixing at 1 reduces the mismatch. Reviewing at 2 also leads to the mismatch being noticed more often. The three levels correspond to the three kinds of design this site deals with. 1 is the design of AI collaboration (agile, AI, GitHub, static site generator). 2 is the project design flow, the ways and steps of conceiving, drawing up and designing; inside it is 2.1, where the way of making stays the same, the design flow is used to fix the design flow, and the path returns to the design flow. 3 is how the design flow is made: what to point out, and how to connect it. When this changes, the design flow changes. Here it is called Facade. The same form continues further up."><defs><marker id="atl-l-ink" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="11" markerHeight="11" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0L10 5L0 10z" fill="var(--ink)"/></marker><marker id="atl-l-navy" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="11" markerHeight="11" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0L10 5L0 10z" fill="var(--navy)"/></marker><marker id="atl-l-plum" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="11" markerHeight="11" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0L10 5L0 10z" fill="color-mix(in srgb, var(--navy) 50%, var(--coral))"/></marker><marker id="atl-l-coral" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="11" markerHeight="11" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0L10 5L0 10z" fill="var(--coral)"/></marker><marker id="atl-l-gold" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="11" markerHeight="11" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0L10 5L0 10z" fill="var(--gold)"/></marker></defs><text x="43" y="-23" font-size="13" fill="var(--mid)">The same form continues upward</text><path d="M24 -1V-31" stroke="var(--mid)" stroke-width="2.4" stroke-linecap="round" stroke-dasharray="0 7"/><rect x="1" y="5" width="232" height="123" rx="8" fill="color-mix(in srgb, var(--coral) 8%, var(--white))" stroke="var(--coral)" stroke-width="1.6"/><circle cx="24" cy="26" r="11" fill="var(--coral)"/><text x="24" y="31" text-anchor="middle" font-size="14" font-weight="500" fill="var(--white)">3</text><text x="43" y="32" font-size="16" font-weight="500" fill="var(--coral)">Review how to review</text><text x="13" y="56" font-size="13" font-weight="500" fill="var(--ink)">How the design flow is made</text><rect x="153" y="-8" width="78" height="23" rx="11.5" fill="var(--coral)"/><text x="192" y="8" text-anchor="middle" font-size="13" font-weight="500" fill="var(--white)">This page</text><text x="13" y="75" font-size="13" fill="var(--ink)">What to point out, how to connect.</text><text x="13" y="94" font-size="13" fill="var(--ink)">When this changes, the flow</text><text x="13" y="113" font-size="13" fill="var(--ink)">changes (here: Facade)</text><path d="M24 131V181" fill="none" stroke="var(--ink)" stroke-width="2" marker-end="url(#atl-l-ink)"/><path d="M16 150h16M16 155h16" stroke="var(--ink)" stroke-width="2"/><text x="43" y="160" font-size="13" fill="var(--ink)">+ more reviews of the method</text><rect x="1" y="184" width="232" height="157" rx="8" fill="color-mix(in srgb, color-mix(in srgb, var(--navy) 50%, var(--coral)) 8%, var(--white))" stroke="color-mix(in srgb, var(--navy) 50%, var(--coral))" stroke-width="1.6"/><circle cx="24" cy="205" r="11" fill="color-mix(in srgb, var(--navy) 50%, var(--coral))"/><text x="24" y="210" text-anchor="middle" font-size="14" font-weight="500" fill="var(--white)">2</text><text x="43" y="211" font-size="15" font-weight="500" fill="color-mix(in srgb, var(--navy) 50%, var(--coral))">Review the design method</text><text x="13" y="235" font-size="13" font-weight="500" fill="var(--ink)">Project design flow</text><text x="13" y="254" font-size="13" fill="var(--ink)">How to conceive, draw up, design</text><path d="M100 261V278" fill="none" stroke="color-mix(in srgb, var(--navy) 50%, var(--coral))" stroke-width="2" marker-end="url(#atl-l-plum)"/><rect x="13" y="281" width="172" height="50" rx="6" fill="var(--white)" stroke="color-mix(in srgb, var(--navy) 50%, var(--coral))" stroke-width="1.4"/><text x="21" y="302" font-size="14" font-weight="500" fill="color-mix(in srgb, var(--navy) 50%, var(--coral))">2.1</text><text x="47" y="302" font-size="13" fill="var(--ink)">Same way of making</text><text x="22" y="321" font-size="13" fill="var(--ink)">The flow fixes the flow</text><path d="M187 306H192Q200 306 200 298V262" fill="none" stroke="color-mix(in srgb, var(--navy) 50%, var(--coral))" stroke-width="2" marker-end="url(#atl-l-plum)"/><path d="M24 344V394" fill="none" stroke="var(--ink)" stroke-width="2" marker-end="url(#atl-l-ink)"/><path d="M16 363h16M16 368h16" stroke="var(--ink)" stroke-width="2"/><text x="43" y="373" font-size="13" fill="var(--ink)">+ more fixes to the design</text><rect x="1" y="397" width="232" height="103" rx="8" fill="color-mix(in srgb, var(--navy) 8%, var(--white))" stroke="var(--navy)" stroke-width="1.6"/><circle cx="24" cy="418" r="11" fill="var(--navy)"/><text x="24" y="423" text-anchor="middle" font-size="14" font-weight="500" fill="var(--white)">1</text><text x="43" y="424" font-size="16" font-weight="500" fill="var(--navy)">Fix the design</text><text x="13" y="448" font-size="13" font-weight="500" fill="var(--ink)">Design of AI collaboration</text><text x="13" y="467" font-size="13" fill="var(--ink)">Agile, AI, GitHub,</text><text x="13" y="486" font-size="13" fill="var(--ink)">static site generator</text><path d="M24 503V553" fill="none" stroke="var(--ink)" stroke-width="2" marker-end="url(#atl-l-ink)"/><text x="43" y="532" font-size="13" fill="var(--ink)">− less mismatch</text><rect x="1" y="556" width="140" height="58" rx="8" fill="color-mix(in srgb, var(--ink) 8%, var(--white))" stroke="var(--ink)" stroke-width="1.6"/><text x="71" y="581" font-size="15" font-weight="500" text-anchor="middle" fill="var(--ink)">Design–reality</text><text x="71" y="601" font-size="15" font-weight="500" text-anchor="middle" fill="var(--ink)">mismatch</text><rect x="196" y="556" width="143" height="58" rx="8" fill="color-mix(in srgb, var(--gold) 8%, var(--white))" stroke="var(--gold)" stroke-width="1.6"/><text x="267" y="581" font-size="15" font-weight="500" text-anchor="middle" fill="var(--gold)">Notice the</text><text x="267" y="601" font-size="15" font-weight="500" text-anchor="middle" fill="var(--gold)">mismatch</text><path d="M144 585H193" fill="none" stroke="var(--ink)" stroke-width="2" marker-end="url(#atl-l-ink)"/><text x="167" y="576" font-size="15" font-weight="500" text-anchor="middle" fill="var(--ink)">+</text><path d="M254 553V447Q254 439 246 439H236" fill="none" stroke="var(--navy)" stroke-width="2.2" marker-end="url(#atl-l-navy)"/><path d="M298 553V210Q298 202 290 202H236" fill="none" stroke="color-mix(in srgb, var(--navy) 50%, var(--coral))" stroke-width="2.2" marker-end="url(#atl-l-plum)"/><path d="M320 553V45Q320 37 312 37H236" fill="none" stroke="var(--coral)" stroke-width="2.2" marker-end="url(#atl-l-coral)"/><path d="M236 230H268Q276 230 276 238V553" fill="none" stroke="var(--gold)" stroke-width="2.2" stroke-dasharray="6 4" marker-end="url(#atl-l-gold)"/><circle cx="254" cy="506" r="11" fill="var(--white)" stroke="var(--navy)" stroke-width="1.4"/><text x="254" y="510.5" font-size="12" font-weight="500" text-anchor="middle" fill="var(--navy)">B1</text><circle cx="298" cy="443" r="11" fill="var(--white)" stroke="color-mix(in srgb, var(--navy) 50%, var(--coral))" stroke-width="1.4"/><text x="298" y="447.5" font-size="12" font-weight="500" text-anchor="middle" fill="color-mix(in srgb, var(--navy) 50%, var(--coral))">B2</text><circle cx="320" cy="343" r="11" fill="var(--white)" stroke="var(--coral)" stroke-width="1.4"/><text x="320" y="347.5" font-size="12" font-weight="500" text-anchor="middle" fill="var(--coral)">B3</text><circle cx="276" cy="383" r="11" fill="var(--white)" stroke="var(--gold)" stroke-width="1.4"/><text x="276" y="387.5" font-size="12" font-weight="500" text-anchor="middle" fill="var(--gold)">R</text><text x="244" y="535" font-size="13" text-anchor="end" fill="var(--ink)">Noticing: +</text><text x="1" y="642" font-size="13" fill="var(--ink)">B1–B3: loops that shrink the mismatch</text><text x="1" y="664" font-size="13" fill="var(--ink)">R: more reviews, more noticing, more reviews</text></svg></figure>

How to read the diagram, and how to tell the three levels apart, are in “[How the Project Design Flow Is Made](asis-tobe-loops-en.html#atl-loop)”.

<p class="reader-lead"><span class="reader-lead__label">Question</span>How should a project be envisioned, and how should it be designed? And the method for doing so: how is it made, and how should it be made over again?</p>

Lined up here are pages that bear on how the method of designing a project is itself made. They are of many kinds: agreements, named ways of solving, ways of seeing, and records. They are not called by one name all together; for each, the word that fits it is used (how to choose is in “<a href="design-words-en.html#dw-table" data-peek-remote data-peek-mark="dw-rule">telling similar words apart</a>”, which opens in a pop-up window). Each can be read on its own.

If you were looking for which management method to choose and how to combine them, there is “[Designing How a Project Proceeds](method-design-en.html)”.

If you were looking for a method you can use, starting from what is troubling you, there is “[What to Use When](what-to-use-when-en.html)”.

If you were looking for the meaning of metadesign, a word that points to designing the way of proceeding in design, there is “[What Is Metadesign?](metadesign-en.html)”.

## The whole of how the method is made

<!--OPEN-->

These are the diagram that draws the method, and how that diagram is made. The steps for making it can be read one by one on the Facade page.

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="design-flow-en.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">Contents: The Flow of Project Design</span><span class="reader-linkcard__sub">A diagram that draws the flow of conceiving, designing and executing. On this site, this is the method whose making is being asked about.</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/design-flow-en.html</span></span>
</a>
<a class="reader-linkcard glow-link" href="asis-tobe-loops-en.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">How the Project Design Flow Is Made</span><span class="reader-linkcard__sub">How to make the diagram above itself, and how to make it over again. One repeats pointing out, connecting and naming.</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/asis-tobe-loops-en.html</span></span>
</a>
<a class="reader-linkcard glow-link" href="project-pattern-facade-en.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">A Design Pattern for Projects: Facade</span><span class="reader-linkcard__sub">When it is not yet in view what matters, one points things out one at a time, joins them with lines, gives names, and finds the words that become the entrance.</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/project-pattern-facade-en.html</span></span>
</a>
<a class="reader-linkcard glow-link" href="tdd-guide-en.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">Contents: Test-Driven Development in Project Design</span><span class="reader-linkcard__sub">Settle one thing, have a person look and check it, then settle the next. A guide to what this way of proceeding means, its steps, and examples.</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/tdd-guide-en.html</span></span>
</a>
</div>

## What is it? — Defining concepts

<!--OPEN-->

One takes out one thing that matters and points out in words what it is, that is, what it comes down to. When it cannot be fully said in a word, the following two ways of seeing can be used. In the diagram of how the design flow is made, this corresponds to the box “Point out”.

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="blind-men-elephant-en.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">The Blind Men and the Elephant</span><span class="reader-linkcard__sub">When different answers stand side by side, one checks whether they are touching different places of one and the same thing.</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/blind-men-elephant-en.html</span></span>
</a>
<a class="reader-linkcard glow-link" href="three-axes-en.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">What Is Illuminating with Three Axes?</span><span class="reader-linkcard__sub">What a single word cannot fully point to is pointed to from three ways of seeing that are far from one another.</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/three-axes-en.html</span></span>
</a>
</div>

## How do they bear on each other? — Describing relations

<!--OPEN-->

One writes where the two things taken out overlap and how they bear on each other. When they do not connect as they are, one places a correspondence between them. In the diagram of how the design flow is made, this corresponds to the boxes “Connect” and “Adapter”.

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="structural-similarity-en.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">What Is Structural Similarity?</span><span class="reader-linkcard__sub">When separate things look alike, one tells apart where they overlap and what is not being claimed.</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/structural-similarity-en.html</span></span>
</a>
<a class="reader-linkcard glow-link" href="project-pattern-adapter-en.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">A Design Pattern for Projects: Adapter</span><span class="reader-linkcard__sub">Two things whose words and ways of seeing differ are connected by placing a table of correspondences between them, without rewriting either.</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/project-pattern-adapter-en.html</span></span>
</a>
</div>

## Methods from outside that help with both

<!--OPEN-->

These are methods from other fields that can be used both when settling what something is and when writing how things bear on each other.

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="design-patterns-en.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">What Is a Design Pattern?</span><span class="reader-linkcard__sub">A name given to a pair: a design problem met again and again, and the way of solving it. The original explanations of Facade and Adapter are here.</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/design-patterns-en.html</span></span>
</a>
<a class="reader-linkcard glow-link" href="uml-en.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">What Is UML?</span><span class="reader-linkcard__sub">A language for drawing, with fixed symbols, what to make into one box and what relation to write on a line. Writing it out sometimes brings vague places to light.</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/uml-en.html</span></span>
</a>
<a class="reader-linkcard glow-link" href="ldd-input-en.html#ldd-thinking">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">Love-Driven Development: Arranging the Input: Types of Thinking, and Design Rules</span><span class="reader-linkcard__sub">Baldwin and Clark's design rules. What is decided in advance so that the parts, even when designed separately, work as one when they are connected.</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/ldd-input-en.html#ldd-thinking</span></span>
</a>
</div>

## Records of trying it

<!--OPEN-->

- [Connecting, in a Somewhat Object-Oriented Way, What I Wrote over 42 Days as If in One Stroke](https://uminomae.github.io/project-design-theory/blog/posts/2026-12-24-one-stroke-42days.html) (a blog article, in Japanese): the story of when pjdhiro went about connecting the concepts they had written down over time. It tells where they could connect them and where they stumbled.
- [42 Days of AI Collaboration, the Record: Designing the Way to Design a Project](../ai-collab/ai-42days-1-en.html) (a record): it follows, period by period, what took shape in what order while what was being made and the way of making it were lined up and corrected together.
- [Connecting This Site to Design Patterns](site-design-patterns-en.html) (a rereading; under construction): it reads how this site is built through the names of design patterns.

## About this page

This page was written by Claude at pjdhiro's request (2026-12-25). pjdhiro decided that its scope is designing the method of project design, that it gathers what belongs to the third level, and that it does not settle on one umbrella name. pjdhiro also chose to divide the chapters along the diagram of how the design flow is made. The chapter titles, which page goes in which chapter, and the one-line descriptions are Claude's proposals. Claude is responsible for the text.
