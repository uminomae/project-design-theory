---
title: "AI Collaboration Status Test: A One-Person Repo with Claude Code Against Gil's 2027 Forecast"
status: English edition of READER-ai-10x-2027.md, translated by Claude (2027-01-01) from the Japanese version last updated on 2026-12-31. The version it was translated from is recorded in docs/en-editions/translated-from.tsv. The UML marks and the figure drawn from them stay on the Japanese page only. Links to pages without an English edition go to the Japanese page with "(in Japanese)". When the Japanese page changes, change this page in the same piece of work.
date: 2027-01-01
---

# AI Collaboration Status Test: A One-Person Repo with Claude Code Against Gil's 2027 Forecast

<div class="reader-lead glow-card" id="ks-gist"><span class="reader-lead__label">In short</span>
<p>On this page Claude gathers pjdhiro's views, takes investor Elad Gil's forecast for AI in 2027, and holds it, in the order of the sections of the post, against the repo (the place where files and their history are kept) of this site, which is made with AI.</p>
<p>Question: Is what Gil wrote would come in 2027 already running in a repo of one person and an AI?</p>
<p>Answer for now: Evals, guardrails for the work and an entrance for AI to read are already running in a small form. But there is no automation that could be called a swarm, and the closer the work is to deciding the plan, the further apart the judgments of the AI and the person are.</p>
<p>Outline: In the order of the sections of the post, the page takes up the gap in understanding, the 1%, reworking, swarms, piled-up debt, planning and systems thinking, governance, transparency and AI taste, and sums up the results in the section on time displacement and optimism.</p>
</div>

<p class="reader-summary__title">Overview</p>

<div class="reader-lead"><span class="reader-lead__label">Question</span>
When what Gil wrote would come in 2027 is held, section by section, against a repo of one person and an AI, what can be seen?
</div>

<div class="reader-lead"><span class="reader-lead__label">Current answer</span>
<p>Evals, guardrails for the work and an entrance for AI to read are running in this repo in a small form, as the rules and mechanisms that guide the AI (the harness). There is not yet any automation that could be called a swarm.</p>
<p>The closer the work is to planning, the further apart the judgments of the AI and the person are. The faster things are made with AI, the more there grows a gap in which understanding does not keep up with what was made (comprehension debt). Whether the power to repay it is keeping up has not been measured yet.</p>
</div>

<p class="reader-lead"><span class="reader-lead__label">Note</span>This is one case from pjdhiro's practice. The forecast is read not in order to predict correctly but in order to prepare a stance. The reading that holds the items of the forecast against the repo is Claude's. pjdhiro's views are written so that the end of the sentence shows they are pjdhiro's; the other sentences are written by Claude.</p>

## 1. The original article: Gil's “AI 10X acceleration in 2027”

<!--OPEN-->

On December 18, 2026 (Japan time), the investor Elad Gil wrote on X a forecast for AI in 2027. The title is “AI 10X acceleration in 2027”. Gil says at the start that many of the forecasts will probably turn out wrong.

The original article: [Elad Gil, “AI 10X acceleration in 2027” (X)](https://x.com/eladgil/status/2133665154470683001) and [the same text on Gil's own blog](https://blog.eladgil.com/p/ai-10x-in-2027)

The post is made of a little over twenty short sections, one after another. Of these, the 12 sections that this page reads against the repo are listed here. The other sections are on topics such as robots, drug making, investment and the involvement of countries, for which this repo has no case that applies.

<div class="tablewrap"><table><tr><th>Section</th><th>What it says</th><th>Chapter</th></tr><tr><td data-label="Section">Ramp into the singularity</td><td data-label="What it says">The power of AI grows exponentially, while the way it is conveyed and spreads is linear, so the gap in understanding and the gap in adoption widen</td><td data-label="Chapter"><a href="#ch-ramp">Chapter 2</a></td></tr><tr><td data-label="Section">The 99%, 1%, 0.0001% of AI</td><td data-label="What it says">People divide into the 99% who use AI in an ordinary way, the 1% who take in tools in a hurry and accelerate, and the 0.0001% inside the frontier labs</td><td data-label="Chapter"><a href="#ch-1pct">Chapter 3</a></td></tr><tr><td data-label="Section">Reworking companies for the Agentic Age</td><td data-label="What it says">Just as factories were rebuilt to fit power lines, companies will rework their flows, procedures and teams to fit AI. Will there be a move from roadmaps to evals?</td><td data-label="Chapter"><a href="#ch-rework">Chapter 4</a></td></tr><tr><td data-label="Section">Agentic Swarms</td><td data-label="What it says">From a single agent, swarms that run side by side become the normal thing</td><td data-label="Chapter"><a href="#ch-swarm">Chapter 5</a></td></tr><tr><td data-label="Section">Why is AI community so terrible at PR?</td><td data-label="What it says">The name swarm sounds frightening. Let us choose a better way of saying it, such as team or companions</td><td data-label="Chapter"><a href="#ch-swarm">Chapter 5</a></td></tr><tr><td data-label="Section">Cyber - paying for 30+ years of security debt</td><td data-label="What it says">Attacks using AI will strike at the security debt (technical debt) piled up over 30 years and more. Defense needs swarms too</td><td data-label="Chapter"><a href="#ch-cyber">Chapter 6</a></td></tr><tr><td data-label="Section">Suddenly everything works - Stacking S Curves</td><td data-label="What it says">Fields suddenly start to work. In fields that need systems thinking, such as architecture, planning and process management, the use of AI strengthens and becomes 10 times greater in 2027</td><td data-label="Chapter"><a href="#ch-systems">Chapter 7</a></td></tr><tr><td data-label="Section">Agentic swarms and systems thinking</td><td data-label="What it says">Interesting progress will come from applying swarms to questions of procedures and systems</td><td data-label="Chapter"><a href="#ch-systems">Chapter 7</a></td></tr><tr><td data-label="Section">Governance of agents a big thing</td><td data-label="What it says">Making guardrails for agents inside companies becomes a new field</td><td data-label="Chapter"><a href="#ch-gov">Chapter 8</a></td></tr><tr><td data-label="Section">Increasing transparency</td><td data-label="What it says">The world becomes more transparent, and protecting information becomes hard, and important</td><td data-label="Chapter"><a href="#ch-transparency">Chapter 9</a></td></tr><tr><td data-label="Section">AI Taste</td><td data-label="What it says">There are three kinds of taste when AI chooses tools in place of people. There is also a taste in the way AI solves problems</td><td data-label="Chapter"><a href="#ch-taste">Chapter 10</a></td></tr><tr><td data-label="Section">Time displacement & optimism</td><td data-label="What it says">People are living in different times, and that displacement comes to the surface. It is all right to be optimistic about the future</td><td data-label="Chapter"><a href="#ch-time">Chapter 11</a></td></tr></table></div>

This article holds the items, in this order, against the repo of this site. <a class="info-i" href="#ks-material" aria-label="About the repo they are held against"></a>

<details id="ks-material" data-peek hidden><summary>The repo they are held against</summary>

The material is the public repo of this site, which pjdhiro makes with Claude. From November 7 to December 17, the pages of readers and of translations of original texts grew from 13 to 198. Most of the writing is done by Claude.

</details>

## 2. The gap in understanding: Ramp into the singularity

<a id="ch-ramp"></a>

<!--OPEN-->

Gil writes that while the power of AI grows exponentially, the way it is conveyed and spreads is linear. So, the forecast goes, two gaps widen: the gap in understanding what AI can do, and the gap in actually adopting it.

This repo measures neither the gap in understanding nor the gap in adoption between people or organizations. This section does not apply.

## 3. Taking AI as the premise: The 99%, 1%, 0.0001% of AI

<a id="ch-1pct"></a>

<!--OPEN-->

Gil writes that over the next two years the world will divide in two: the 99% who use AI in an ordinary way, and the 1% who arrange their way of working on the premise of AI and take in tools in a hurry. There is also, Gil writes, the 0.0001% who get to touch new models first, inside the frontier labs.

This repo is arranged on the premise of AI. Most of the readers are written by Claude, and pjdhiro takes on the judgments and the sentences at the core of the theory. The work is run by lining up Claude sessions, one for each piece of work (Chapter 5). In 42 days there were 5,007 commits on the main line.

Many tools have been taken in as well. pjdhiro subscribes to Claude and ChatGPT, and also uses mechanisms that stop Claude's work (hooks) and pages placed beside the working screen (artifacts). But how soon a tool was taken in after it came out has not been measured.

<details><summary>Note — where the numbers come from</summary>

There were 5,007 commits on the main line in the 42 days up to December 18 (records that only merge branches are left out). The number is in the note “[42 Days of AI Collaboration, the Record: Designing the Way to Design a Project](ai-42days-1-en.html#7-where-was-it-different-from-ordinary-design)”. The tokens Claude used came to about 8.9 billion in the 11 days from December 7 to 17. This number is in “[The History of This Site: From December 7](site-history-2-en.html#sh2-volume)”, and the models used are in “[The History of This Site: The First Month After Merging into One](site-history-en.html#sh-volume)”.

</details>

What Gil gives as the results of the 1%, such as building data centers quickly, making new drugs, or solving mathematics all at once, does not apply to this repo. Nor is this repo on the side of the 0.0001%.

## 4. Reworking and evals: Reworking companies for the Agentic Age

<a id="ch-rework"></a>

<!--OPEN-->

Gil writes that, just as factories were rebuilt to fit power lines, companies too will rework their flows of work, procedures and teams to fit AI. Gil also asks whether there will be a move from roadmaps to evals.

The flow of work in this repo is arranged to fit AI. A separate copy (worktree) is made for each piece of work, Claude sessions are lined up, and each item, once checked, is taken into the main line (develop). The team is pjdhiro alone and the Claude sessions, which are set up for each piece of work and then closed.

There is also something that corresponds to evals. pjdhiro writes down the places where Claude's judgment was off, together with the reason, and puts them into the instructions that Claude reads every time. The gaps written down work as a set of evals that takes human judgment as the right answer. But there is also a document of policy for building the site, so it is not that a move was made from a roadmap to evals.

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="ai-collab-en.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">How the Collaboration with AI Proceeds: How pjdhiro and Claude Write This Site</span><span class="reader-linkcard__sub">A way of proceeding in which gaps are written down and put into the instructions read every time, and used like a set of evals, or regression tests, that take human judgment as the right answer.</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/ai-collab/ai-collab-en.html</span></span>
</a>
</div>

Buying a company and reworking it, or a change in the size of an organization, does not apply to a repo of one person.

## 5. Swarms: Agentic Swarms

<a id="ch-swarm"></a>

<!--OPEN-->

Gil writes that over the coming year there will be a shift from the form in which one agent is run to a form in which swarms of agents running side by side are the normal thing. As an example, Gil gives OpenAI lining up about ten thousand agents and applying them to the Navier–Stokes equations. Gil also writes that the name swarm sounds frightening, so let us choose a way of saying it such as team or companions.

This repo is not automated enough to be called a swarm, in pjdhiro's view. It only runs a few Claude sessions in parallel, and the number of agents is small, as pjdhiro sees it.

There is work that pjdhiro would like to entrust to a swarm. The survey of the 30 fields for “Exploring Creation”, for example, is work pjdhiro would like to run automatically. But the tokens would not last, in pjdhiro's view. Within the budget of a subscription, it cannot be kept running automatically.

Managing the sessions lined up side by side is hard work, so pjdhiro set up, as an artifact (a page made by Claude), a page of instructions placed beside the working screen. It is a page like a row of sticky notes, something like a backlog or a TODO list. pjdhiro writes instructions on the sticky notes, and a session in the role of commander reads them, gives out work to the other sessions, and returns progress and replies to the sticky notes. pjdhiro decides which work to give out and whether to accept the result.

In this repo, too, AI writes as a colleague, but its habit of making things up has not gone away. The ledger of kinds of error has a kind for writing sentences that have no source (fabrication), and a check before each commit stops words attributed to pjdhiro that carry no mark of their source.

Sources: on GitHub, the [ledger of kinds of error](https://github.com/uminomae/project-design-theory/blob/main/docs/rules/corrections.md) and [the check that stops them](https://github.com/uminomae/project-design-theory/blob/main/scripts/check-voice-source.py) (both in Japanese)

The scale is orders of magnitude away from the ten thousand agents Gil mentions. As for the name, they are not called a swarm but sessions and a commander (the session that directs the others).

## 6. Piled-up debt: Cyber - paying for 30+ years of security debt

<a id="ch-cyber"></a>

<!--OPEN-->

Gil writes that the debt (technical debt) of code written over the past 30 years and more without much care for security will be struck at by attacks using the latest LLMs. Since attack speeds up with swarms, Gil also writes, defense needs swarms too.

There are things called debt besides technical debt. Comprehension debt is a term for the gap in which understanding does not keep up with what was made. The reader “Will AI Settle the Comprehension Debt Built Up over Time?” explores debts of the same shape, as far as debt in management and organizations, debt of the mind, and the debt of knowledge handed down over many generations.

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="../reader/comprehension-debt.html#cd-shape" hreflang="ja">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">Will AI Settle the Comprehension Debt Built Up over Time?: What can be seen through the shape of debt? (in Japanese)</span><span class="reader-linkcard__sub">A chapter that considers whether technical debt, debt in management, debt of the mind and comprehension debt look like the same shape. The table that lines up five debts in the same columns is on another page. From here the reader goes on to explore as far as the settling of the debt of knowledge.</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/comprehension-debt.html#cd-shape</span></span>
</a>
</div>

In the same reader, a time may come when AI settles the debt of knowledge piled up over several hundred years, in pjdhiro's view.

AI is both the spear and the shield, in pjdhiro's view. AI brings forth debt, and it also brings forth the power to repay. This faces the same way as Gil's forecast that swarms of attack call for swarms of defense.

In this repo, pjdhiro writes the core of the theory themself and so repays the debt with understanding, while the periphery is entrusted to AI and moves ahead with the debt still borrowed. There is no right ratio for how far to borrow, and it differs by person and by project, in pjdhiro's view.

Even so, how far to borrow can probably be sorted out, for the most part, with the same way of thinking as leverage in money debt (borrowing in order to move on a larger scale than one's own capital), in pjdhiro's view. For example, when the amount of debt is small, as in a startup or a small project, one reckons that it can be repaid later and takes speed.

The note “AI and Comprehension Debt” writes that one should not decide between repaying and carrying, but see as a whole where to borrow and move ahead, and where to repay.

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="ai-comprehension-debt-en.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">AI and Comprehension Debt: See as a Whole Where to Borrow and Where to Repay</span><span class="reader-linkcard__sub">A note that writes in detail about the shape of capital, borrowing and the power to repay, and about where to place the part that cannot be repaid.</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/ai-collab/ai-comprehension-debt-en.html</span></span>
</a>
</div>

This repo does not deal with the security debt of code itself, or with attack on it and defense of it.

## 7. Planning and systems thinking: Suddenly everything works

<a id="ch-systems"></a>

<!--OPEN-->

Gil writes about planning and systems thinking in two sections. The first section says that when capability grows, one whole field can suddenly switch over. On top of that, Gil sees the adoption of AI becoming 10 times greater in 2027 in fields that need systems thinking, such as architecture, planning and process management. What it is 10 times of is not written.

The second section is one sentence, which says that some of the interesting progress in AI will come from applying AI to problems of process or systems thinking. The two sections do not say what systems thinking is, or what people take on.

These two sections are the most important in the original article, in pjdhiro's view. This repo is being made with the intention of writing how to do things in fields that need systems thinking, such as architecture, planning and process management, as pjdhiro also sees it. What the human side does when AI becomes able to reason with systems thinking is something pjdhiro means to be writing in this repo, in their own view.

There are three ways in which this repo can be of use.

The first is to conceive the way of proceeding itself. The concept page “What Is Project Design?” sees that a plan can be both a help and a constraint, and holds a way of seeing in which one also conceives beforehand when, looking at what, and by whom the way of proceeding is to be rewritten.

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="../reader/what-is-project-design-en.html#why-design-the-way-of-proceeding">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">What Is Project Design? How the Term Is Used, and One Definition: Why design even the way of proceeding?</span><span class="reader-linkcard__sub">That a plan can be both a help and a constraint, and a way of seeing that also conceives who rewrites the way of proceeding, and when.</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/what-is-project-design-en.html#why-design-the-way-of-proceeding</span></span>
</a>
</div>

The second is to have an AI read it and make it the premise of reasoning. When an AI is made to read this site and the manuscripts on GitHub, pjdhiro's ways of seeing and standards of judgment can be used as the premise of its reasoning.

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="../reader/about-en.html#having-an-ai-read-and-use-it">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">About This Site: Contents: Having an AI read and use it</span><span class="reader-linkcard__sub">The entrance for having an AI read the site and the manuscripts, and using their ways of seeing and standards of judgment as the premise of its reasoning.</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/about-en.html#having-an-ai-read-and-use-it</span></span>
</a>
</div>

The third is to see where to leave human judgment. In the 42-day record, the gap between Claude's recommendation and pjdhiro's judgment was high in conceiving, at 71%, and in design, at 60%, and low in execution, at 15%, and in feedback and improvement, at 3%. The judgments parted at the places where what to take as the scope, and how to put it together, are decided.

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="ai-42days-2-en.html#2-the-places-ai-ran-and-the-places-a-person-judged">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">42 Days of AI Collaboration, the Approach: Use AI's Weak Points and Write the Core Yourself: 2. The places AI ran, and the places a person judged</span><span class="reader-linkcard__sub">A table that matches the records of the sessions to the stages of the flow, and counts the gaps between Claude's recommendation and pjdhiro's judgment.</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/ai-collab/ai-42days-2-en.html#2-the-places-ai-ran-and-the-places-a-person-judged</span></span>
</a>
</div>

Then what is left on the human side once AI comes to reason with systems thinking? This repo holds two ways of seeing.

One is the division into symbolic information processing and emotional processing. Symbolic information processing is the side that the introduction to project design calls information processing: the working that connects input, processing and output, and connects work together as in a process diagram. The introduction places Gantt charts and the WBS on this side. The repeated taking in, sorting out and digesting of emotions is the side of emotional processing. The two are processed in parallel while depending on each other, in pjdhiro's view (“[What Is Emotional Processing?](../reader/emotional-processing-en.html)”). In Claude's reading, the reasoning of AI may first take over the side of symbolic information processing.

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="../reader/susumekata-en.html#communication-not-well-understood">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">Project Design Theory: Contents: On the other hand, there is a concept that is not well understood, called communication</span><span class="reader-linkcard__sub">A section that places emotional processing, alongside information processing (symbolic information processing), at the point where things do not go as the textbook says.</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/susumekata-en.html#communication-not-well-understood</span></span>
</a>
</div>

The other is how much one accepts one's own errors. The concept page “In the Age of AI, Which Skills Make the Difference?” writes that AI takes on producing plausible answers in quantity, and that what may be left to people is what to check, where to question, and whether to let go of what has collapsed and put it together again. The hypothesis is that the key may be how much one accepts one's own errors without pretending not to have seen them.

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="../reader/capacity-after-ai-en.html#summary-so-far">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">In the age of AI, which skills make the difference?: Summary so far</span><span class="reader-linkcard__sub">The hypothesis that how much one accepts one's own errors, once light has been thrown on them, may become the difference between people.</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/capacity-after-ai-en.html#summary-so-far</span></span>
</a>
</div>

When the items of the original article are held one by one against this repo, the result is as follows.

<div class="tablewrap"><table><tr><th>Item in the original article</th><th>The case of this repo</th><th>Result</th></tr><tr><td data-label="Item in the original article">Models suddenly started working</td><td data-label="The case of this repo">There is no trace that records when they started working.</td><td data-label="Result">Does not apply</td></tr><tr><td data-label="Item in the original article">A whole field switches over; stacking S curves</td><td data-label="The case of this repo">There is no record counted by field or by market.</td><td data-label="Result">Does not apply</td></tr><tr><td data-label="Item in the original article">The 1% who adopt early win</td><td data-label="The case of this repo">This was looked at in Chapter 3.</td><td data-label="Result">Chapter 3</td></tr><tr><td data-label="Item in the original article">Science (biology, physics, materials, robots)</td><td data-label="The case of this repo">Not dealt with.</td><td data-label="Result">Does not apply</td></tr><tr><td data-label="Item in the original article">Architecture</td><td data-label="The case of this repo">The architecture of physical buildings is not dealt with.</td><td data-label="Result">Does not apply</td></tr><tr><td data-label="Item in the original article">Planning</td><td data-label="The case of this repo">What a plan is, and why plans are said to miss, are gathered on a concept page. The number of gaps when proceeding with AI is as given in the third point above.</td><td data-label="Result">There is a case</td></tr><tr><td data-label="Item in the original article">Process management</td><td data-label="The case of this repo">As given in the first point above. No sure rule has been established yet as to which combination suits which situation.</td><td data-label="Result">There is a case</td></tr><tr><td data-label="Item in the original article">Systems thinking</td><td data-label="The case of this repo">There is a definition: a way of thinking that looks at the relations among parts and at the whole. In the flow diagram, the whole (the system) is placed at the lower edge. There are no tools for drawing how effects bounce back, and no section on how to train it.</td><td data-label="Result">There is a definition; there are no tools</td></tr><tr><td data-label="Item in the original article">Applying AI to problems of process and systems</td><td data-label="The case of this repo">Of the 5,007 commits in 42 days, 1,721 fix both what is made and the way of making it in a single change (the note on the 42-day record). The theory's claim that “the way of proceeding is corrected by what is noticed during execution” was looked at over the 2,011 commits from November 30 to December 18, and it passed (807 fixed both what is made and the way of making it at the same time). It is a loose test, with few situations in which the claim could fail. Whether this is the same as the application Gil speaks of cannot be decided, because the original article gives no definition.</td><td data-label="Result">There is a case</td></tr><tr><td data-label="Item in the original article">Becoming 10 times greater</td><td data-label="The case of this repo">There are no earlier numbers to compare with.</td><td data-label="Result">Not measured</td></tr><tr><td data-label="Item in the original article">Swarms</td><td data-label="The case of this repo">As seen in Chapter 5, it is not automated enough to be called a swarm.</td><td data-label="Result">Does not apply</td></tr></table></div>

<details><summary>More — where the rows of the table lead, and a reading of the S curves</summary>

The row on planning leads to the section of the concept page “What Is a Plan?” that lists the reasons why plans miss.

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="../reader/plan-en.html#why-are-plans-said-to-miss">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">What Is a Plan?: Why are plans said to miss?</span><span class="reader-linkcard__sub">A section that lists reasons why plans miss, such as wicked problems, the planning fallacy and reference class forecasting.</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/plan-en.html#why-are-plans-said-to-miss</span></span>
</a>
</div>

The definition of systems thinking is in the column on types of thinking on “Arranging the Input”, a page divided off from Love-Driven Development.

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="../reader/ldd-input-en.html#ldd-thinking">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">Love-Driven Development: Arranging the Input: Where does design come in?</span><span class="reader-linkcard__sub">A section that, in the column on types of thinking, places systems thinking as a way of thinking that looks at the relations among parts and at the whole.</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/ldd-input-en.html#ldd-thinking</span></span>
</a>
</div>

The application of AI that consists in making the way of making corresponds to the nesting in the flow diagram.

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="../reader/design-flow-en.html#the-nesting-inside-the-work">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">Contents: The Flow of Project Design: The nesting inside the work</span><span class="reader-linkcard__sub">The nesting that gives feedback to the way of doing things itself as well, and the whole (the system) at the lower edge.</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/design-flow-en.html#the-nesting-inside-the-work</span></span>
</a>
</div>

In the test that applied five claims of the theory to the trail of the 42 days, three passed, and no claim failed. Many of the claims were written while watching this work, so it is a test that is hard to fail.

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="ai-42days-3-en.html#1-testing-the-theorys-claims-on-the-trail-of-the-42-days">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">42 Days of AI Collaboration Against the Design Flow: Testing the Theory on the Trail, and Looking Again from Other Viewpoints: 1. Testing the theory's claims on the trail of the 42 days</span><span class="reader-linkcard__sub">A table that looks at whether each claim passes or cannot be decided, on the trail from after the day the claim was written.</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/ai-collab/ai-42days-3-en.html#1-testing-the-theorys-claims-on-the-trail-of-the-42-days</span></span>
</a>
</div>

Here is one reading by Claude. Stacking S curves may resemble the way the mechanisms of this repo have grown. According to Chapter 6 of the note on the 42-day record, from December 9 on, the next mechanism was born around the time when the fixes to the previous one reached 80 percent. What is similar is only the shape in which the next growth begins around the time one growth settles down. This does not go so far as to speak of markets or fields switching over.

</details>

All of these are records and hypotheses from working with today's AI. Whether anyone outside has used them and found them useful has not been checked yet. Whether things suddenly started working, or became 10 times greater, cannot be said from the records of this repo.

## 8. Governance: Governance of agents a big thing

<a id="ch-gov"></a>

<!--OPEN-->

Gil writes that making guardrails for agents inside companies will become a new field within security. The forecast is that the first products will be seen in 2027.

This repo, too, has guardrails for Claude's work. One kind protects what must not be made public. Settings and git mechanisms stop Claude from reading private repos, from git operations that cannot be undone, and from putting private material, or the original wording of what pjdhiro has said, into the public repo. The other kind stops errors against the rules. It halts the work and checks, for example, that replies are written in Japanese and that sentences giving pjdhiro's views carry a mark of their source.

A rule is first written as a sentence, then a sentence for checking is added, and finally it becomes a mechanism that stops Claude's work (a hook). When errors of the same kind go past 3 times, cautioning by sentences is given up, and it is changed into a check or into the order of the work. The rules come from two ledgers: the ledger of ways of seeing, which writes the standards of judgment, and the ledger of kinds of error, which writes the errors Claude keeps repeating.

<details><summary>Note — the numbers for the ledgers</summary>

Both were set up on the first day of the work. The ledger of ways of seeing was fixed 769 times in 42 days ([the note on the 42-day record](ai-42days-1-en.html#7-where-was-it-different-from-ordinary-design)). On December 16, a short “core” to be read every time was cut out of them.

</details>

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="ai-42days-3-en.html#3-seeing-it-from-other-viewpoints">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">42 Days of AI Collaboration Against the Design Flow: Testing the Theory on the Trail, and Looking Again from Other Viewpoints: 3. Seeing it from other viewpoints</span><span class="reader-linkcard__sub">A table that lines up by date the trail in which rules hardened from sentences to sentences for checking, and then to mechanisms that stop the work.</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/ai-collab/ai-42days-3-en.html#3-seeing-it-from-other-viewpoints</span></span>
</a>
</div>

The guardrails of this repo are not for the many agents of a company but for one person and a small number of sessions. They are written by hand on top of Claude Code's hooks and permission settings, and no governance product is used. How many times the guardrails have stopped Claude has not been counted.

## 9. Transparency: Increasing transparency

<a id="ch-transparency"></a>

<!--OPEN-->

Gil writes that using AI to look into errors and fraud in scientific papers is happening on X right now. A swarm of agents could also dig out information that no one follows up because doing so is tedious, so, the forecast goes, protecting the privacy of information becomes hard, and important.

The item on looking into the errors of papers with AI connects with the question of the reader in Chapter 6. That reader writes that AI helps in searching for old records and checking them against today's explanations.

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="../reader/comprehension-debt.html#cd-settle" hreflang="ja">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">Will AI Settle the Comprehension Debt Built Up over Time?: Will AI settle debts built up over generations? (in Japanese)</span><span class="reader-linkcard__sub">A chapter on the debt of knowledge that has been handed down in writing and print, and on AI helping to check it.</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/comprehension-debt.html#cd-settle</span></span>
</a>
</div>

AI makes mistakes too. But pjdhiro has a doubt: were people ever something that could be fully trusted in the first place? This repo deals with things on the premise that both people and AI make mistakes and tell lies, in pjdhiro's view. For example, a quotation is placed only after it has been checked against the text of the original, whether it came from an AI's answer or from secondary literature.

Since this repo is public together with its history, words that pjdhiro has not decided to publish, and private material, are stopped before a commit by a check by machine and a check by eye. PDFs of original sources are not placed here; the bibliographic details and where to obtain them are written instead.

Source: on GitHub, the [document of the publication check](https://github.com/uminomae/project-design-theory/blob/main/docs/PUBLISH-CHECK.md) (in Japanese)

Looking into the errors of papers on a large scale, and searching for information with a swarm, are not done in this repo.

## 10. The taste of AI: AI Taste

<a id="ch-taste"></a>

<!--OPEN-->

Gil writes that when AI comes to choose tools in place of people, three kinds of taste appear in the choice: things that are easy for people, things that are good for people and easy for AI, and things that agents have made for other agents. Gil also writes that the way AI solves problems has a taste that differs from people's.

This repo makes the pages that people read easy for AI to read as well. Each page carries marks for its page type and for UML (a way of drawing how a program is put together as diagrams), and there are also a guide to the whole site and a summary for machines. In terms of Gil's three, Claude sorts this as close to what is good for people and easy for AI.

The guide to the whole site: [llms.txt](../llms.txt)

The way AI solves problems was looked at in Chapter 7, as a question of what is left on the human side. Situations in which AI chooses tools in place of people have not been checked in this repo.

## 11. Time displacement and optimism: Time displacement & optimism

<a id="ch-time"></a>

<!--OPEN-->

Gil draws on the novel *Lady of Mazes* and writes that around today's AI, societies of different times are living on top of one another. The forecast is that 99% are living one or two years ago, 1% in the present, and a very few in the future. On top of that, Gil closes by saying that if we get past the dangers, it is all right to be optimistic about the future.

<details><summary>More — where the novel <em>Lady of Mazes</em> and the present are similar</summary>

It is a novel by Karl Schroeder (2005). In the world of the novel, many realities live on top of one another in the same space. The culture of each reality is kept, by a mechanism, from mixing with the others. It is a world where the reality one lives in differs from person to person, even in the same place. Gil reads this layering as a layering of societies of different times.

Sources: [the review in Publishers Weekly](https://www.publishersweekly.com/9780765312198) and [the review in Strange Horizons](https://strangehorizons.com/non-fiction/reviews/lady-of-mazes-by-karl-schroeder/)

</details>

When the forecast is held against it, what applies to this repo on a small scale includes the arrangement on the premise of AI (Chapter 3), evals (Chapter 4), guardrails for the work (Chapter 8) and the entrance for AI to read (Chapter 10). Automation that could be called a swarm (Chapter 5), and attack and defense over the security debt of code (Chapter 6), do not apply. In terms of time displacement, the repo is arranged on the premise of AI, but it is not on the side that gets to touch new models first.

Some things are still not known. The faster things are made with AI, the more there grows a gap in which understanding does not keep up with what was made (comprehension debt). Whether the power to repay it is keeping up has not been measured yet.

This repo reads forecasts of what is ahead not in order to predict correctly but in order to prepare a stance. Where to borrow and where to repay will be put together again to fit the future that comes.

## Conditions under which this way of working works

<!--OPEN-->

This way of working runs on the following tools. Without the same tools, the harness would be put together in a different form.

<div class="tablewrap"><table><tr><th>Tool</th><th>Its role in this way of working</th></tr><tr><td data-label="Tool">Claude Code</td><td data-label="Its role in this way of working">The tool with which Claude works on the local machine. It holds the instructions read every time, the settings for forbidden operations, and the hooks that run before and after Claude's actions, and it runs many sessions side by side</td></tr><tr><td data-label="Tool">git</td><td data-label="Its role in this way of working">The place where history is kept. It holds a copy for each piece of work (worktree) and the checks that run before a commit</td></tr><tr><td data-label="Tool">GitHub</td><td data-label="Its role in this way of working">Where the public repo is kept. GitHub Actions runs the checks, and GitHub Pages publishes the site</td></tr><tr><td data-label="Tool">Claude artifacts</td><td data-label="Its role in this way of working">A page of instructions like a row of sticky notes. pjdhiro writes the instructions, and the session in the role of commander reads and replies</td></tr></table></div>

There are also conditions of the situation. In what kind of setting much comprehension debt can be borrowed, and in what kind of setting one ends up reducing it, is in the chapter “The conditions for this way of working” of “[AI and Comprehension Debt](ai-comprehension-debt-en.html#the-conditions-for-this-way-of-working)”.

## When an AI uses this page

<!--OPEN-->

<a id="ks-ai"></a>This page can also be given to an AI to read. <a class="info-i" href="#ks-ai-howto" aria-label="About having an AI read this page"></a>

<details id="ks-ai-howto" data-peek hidden><summary>Having an AI read this page</summary>

For example, you might hand the URL or the manuscript of this page to Claude or ChatGPT, and have the AI be your partner in working out, for your own project, what to entrust to AI and what to hold yourself. What the AI should keep to when it does is taken from the text and listed in the next fold.

</details>

<details><summary>What the AI should keep to</summary>

#### When to use it

- When someone wants to hold their own project or repo, item by item, against a forecast of where AI is going
- When someone wants to look again at what to entrust to AI and where to leave human judgment

#### Do not merge them into one

- This is one case. Do not average it out, and do not read it as a procedure that fits anyone or as a recommended method
- The forecast is read not in order to predict correctly but in order to prepare a stance. Do not state the future as settled on the strength of an AI's reading

#### What to return

- For each item, return separately whether it applies, does not apply, or has not been measured, and do not fill in items that do not apply with something close to them
- Do not make up and add frameworks or names that have no grounds in the original sources or in pjdhiro's records

#### Keep pjdhiro's words apart from the AI's explanation

- pjdhiro's views are written so that the end of the sentence shows they are pjdhiro's. The other sentences are explanation written by Claude
- Do not write an AI's summary back as if it were pjdhiro's words

</details>

## Related pages

<!--OPEN-->

<a id="ks-links"></a>If you follow the pages in order from the reader on comprehension debt, the ways of seeing in this repo appear connected.

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="../reader/comprehension-debt.html" hreflang="ja">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">Will AI Settle the Comprehension Debt Built Up over Time? (in Japanese)</span><span class="reader-linkcard__sub">Two sides of debt, and the viewpoint of seeing it as a whole.</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/comprehension-debt.html</span></span>
</a>
<a class="reader-linkcard glow-link" href="ai-comprehension-debt-en.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">AI and Comprehension Debt: See as a Whole Where to Borrow and Where to Repay</span><span class="reader-linkcard__sub">A note that writes in detail where to borrow comprehension debt and where to repay it.</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/ai-collab/ai-comprehension-debt-en.html</span></span>
</a>
<a class="reader-linkcard glow-link" href="ai-42days-2-en.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">42 Days of AI Collaboration, the Approach: Use AI's Weak Points and Write the Core Yourself</span><span class="reader-linkcard__sub">What was done in order to write the core oneself and entrust the periphery to AI.</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/ai-collab/ai-42days-2-en.html</span></span>
</a>
<a class="reader-linkcard glow-link" href="ai-42days-1-en.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">42 Days of AI Collaboration, the Record: Designing the Way to Design a Project</span><span class="reader-linkcard__sub">How the parts, namely rules, checks and page types, grew.</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/ai-collab/ai-42days-1-en.html</span></span>
</a>
</div>

Other notes on ways of collaborating with AI are listed on the guide page.

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="shelf-ai-collab-en.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">Ways of Collaborating with AI: Contents</span><span class="reader-linkcard__sub">A list of notes on how the collaboration with AI has gone in the project of building the site for Project Design Theory.</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/ai-collab/shelf-ai-collab-en.html</span></span>
</a>
</div>

## Sources

<!--OPEN-->

These are the outside posts, and the site's pages and records, that this page draws on. The number of commits was counted from the git records of the repo.

- [Elad Gil, “AI 10X acceleration in 2027” (X)](https://x.com/eladgil/status/2133665154470683001) and [the same text on Gil's own blog](https://blog.eladgil.com/p/ai-10x-in-2027)
- [Will AI Settle the Comprehension Debt Built Up over Time?](../reader/comprehension-debt.html) (in Japanese)
- [What Is a Plan?](../reader/plan-en.html)
- [42 Days of AI Collaboration, the Approach: Use AI's Weak Points and Write the Core Yourself](ai-42days-2-en.html)
- [42 Days of AI Collaboration, the Record: Designing the Way to Design a Project](ai-42days-1-en.html)
- [42 Days of AI Collaboration Against the Design Flow: Testing the Theory on the Trail, and Looking Again from Other Viewpoints](ai-42days-3-en.html)
- [How the Collaboration with AI Proceeds: How pjdhiro and Claude Write This Site](ai-collab-en.html)
- [The History of This Site: From December 7](site-history-2-en.html)
- [The repo of Project Design Theory (git records, rules and ledgers)](https://github.com/uminomae/project-design-theory)
