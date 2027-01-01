---
title: "42 Days of AI Collaboration Against the Design Flow: Testing the Theory on the Trail, and Looking Again from Other Viewpoints"
status: English edition of READER-ai-42days-3.md, translated by Claude (2027-01-01) from the Japanese version last updated on 2026-12-31. The version it was translated from is recorded in docs/en-editions/translated-from.tsv. The UML marks and the figure drawn from them stay on the Japanese page only. Links to pages without an English edition go to the Japanese page with "(in Japanese)". When the Japanese page changes, change this page in the same piece of work.
date: 2027-01-01
---

# 42 Days of AI Collaboration Against the Design Flow: Testing the Theory on the Trail, and Looking Again from Other Viewpoints

<div class="reader-lead glow-card" id="ks-gist"><span class="reader-lead__label">In short</span>
<p>On this page Claude gathers pjdhiro's views and looks again at the trail left by pjdhiro making a site with AI over 42 days, from three sides: the claims of the theory, the flow diagram, and other viewpoints.</p>
<p>Question: how does the trail of the 42 days look when seen from the theory's claims, the flow diagram and other viewpoints?</p>
<p>Answer for now: when five claims of the theory were held against the trail of the 42 days, three passed, and no claim failed.</p>
<p>Outline: it tests the theory's claims on the trail, sets what was made in git down onto the flow diagram, and looks again from other viewpoints such as effectuation.</p>
</div>

The 42 days of AI collaboration are divided into three notes. The other two are the following.

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="ai-42days-1-en.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">42 Days of AI Collaboration, the Record: Designing the Way to Design a Project</span><span class="reader-linkcard__sub">Follows the course of the 42 days, period by period, placed on the flow diagram.</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/ai-collab/ai-42days-1-en.html</span></span>
</a>
<a class="reader-linkcard glow-link" href="ai-42days-2-en.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">42 Days of AI Collaboration, the Approach: Use AI's Weak Points and Write the Core Yourself</span><span class="reader-linkcard__sub">How comprehension debt was handled, and six ways of turning AI's weak points to use.</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/ai-collab/ai-42days-2-en.html</span></span>
</a>
</div>

<p class="reader-summary__title">Overview</p>

<div class="reader-lead"><span class="reader-lead__label">Question</span>
How does the trail of the 42 days look when seen from the theory's claims, from the flow diagram, and from other viewpoints?
</div>

<div class="reader-lead"><span class="reader-lead__label">Current answer</span>
<p>When the theory's claims were held against the trail of the 42 days, no claim failed. But many of the claims were written while looking at this work, so it is a test that is hard to fail.</p>
<p>When what was made in git is set down onto the flow diagram and other viewpoints are layered on it, a trail can be seen: while what is made and how it is made were changed at the same time, the way of doing things was divided into parts and carried to the point where it can be drawn as diagrams.</p>
</div>

<p class="reader-lead"><span class="reader-lead__label">Note</span>This is one case from pjdhiro's practice. The verdicts of the test and how the viewpoints are applied are Claude's reading. The quotation cards are pjdhiro's words; the other sentences are written by Claude.</p>

## The 42 days, and how to read this note

<!--OPEN-->

This note is the third of the three into which the 42 days of AI collaboration are divided. The first is “<a href="ai-42days-1-en.html">42 Days of AI Collaboration, the Record: Designing the Way to Design a Project</a>”, and the second is “<a href="ai-42days-2-en.html">Use AI's Weak Points and Write the Core Yourself</a>”. For the 42 days from November 7 to December 18, 2026, pjdhiro made the site of Project Design Theory together with an AI (Claude). The two previous notes looked at the course of the 42 days and at how the work with AI was arranged. This note looks again at the trail of the 42 days from three sides: the theory's claims, the flow diagram, and other viewpoints.

“The flow of project design” is a diagram that went up on the site on December 9. It draws a flow that starts from the self, passes through the work, and goes out to the environment. The work is of four kinds: analyzing the current state, conceiving, designing and executing. An arrow goes back from executing to designing. In this note, the pages of the site are called “what is made”, and the rules and checks for making the pages are called “how it is made”. How it is made was divided into parts: rules, checks and page types.

## 1. Testing the theory's claims on the trail of the 42 days

<!--OPEN-->

The design specification of this repo writes that the making of this repo itself is also cited as a case for the theory. So the claims the theory writes were held against the trail of the 42 days. Only the trail after the day on which each claim was written is looked at.

The two ledgers that appear in the table were put in place on the first day. The ledger of ways of seeing is where the standards of judgment are written down, so that AI can judge in the same way as pjdhiro. The ledger of error types is where the errors AI repeats are written down, divided into types. On December 16, a “core” to be read every time was cut out of the ledger of ways of seeing.

<div class="tablefit ks-stack"><table>
<thead><tr><th>Claim of the theory (date written)</th><th>Trail after that day</th><th>Result</th></tr></thead>
<tbody>
<tr><td>Both the project itself and how it proceeds are corrected by what is noticed while executing (11-29)</td><td>Of the 2,011 commits from 11-30 to 12-18, 807 changed what is made and how it is made together in one commit. On all 19 days on which how it is made was touched, what is made was touched too</td><td>Passes</td></tr>
<tr><td>Feedback is given to the way of doing things itself too (11-29)</td><td>The ledger of error types was changed 125 times. The plan for reviewing the rules and the cutting out of the core came in</td><td>Passes</td></tr>
<tr><td>Where to land is decided within the dialogue, so it is not decided beforehand (11-22)</td><td>Every attempt to draw a picture of the whole comes after 11-22</td><td>Passes</td></tr>
<tr><td>The four kinds of work are not read as the skeleton of a fixed procedure (12-10)</td><td>There are both places where a plan was written first and then carried out (the reading that goes forward in order) and places where the core was cut out afterward from the ledger of ways of seeing, which had been changed 769 times (the reading that goes back)</td><td>Undecided (both readings stand)</td></tr>
<tr><td>When the driving source is Love, the whole of it is Love-Driven Development (12-09)</td><td>It does not remain in the git records</td><td>Cannot be checked</td></tr>
</tbody></table></div>

No claim failed. But many of the claims were written while looking at the work of these 42 days. That makes this test hard to fail. There is not yet a test that holds them against another project.

## 2. Setting what was made, and the trail of thinking, down onto the flow

<!--OPEN-->

What was made in git in the 42 days is set down onto the flow diagram. pjdhiro sees what was made in git and the 42 days of work as follows.

<strong>pjdhiro's words (translated by Claude):</strong> What was made in git is the knowledge that design needs.<br>The symbolic information that was committed is what the way of designing needs, and I, its maker, am carrying out design at this very moment. Claude is the implementer of the way of designing.<br>It's confusing, but it is 100% project design. The commits, git, the content of the dialogue, what Claude generates, the inputs and the outputs and the results.<br>Is it project design as an object, or project design as execution? It's confusing, but if you can separate them, it is 100% material.

<figure class="glow-card reader-figure reader-figure--zoom" data-zoom data-zoom-title="Figure"><img src="../assets/img/ai-42days-flow-knowledge-en.svg" alt="The flow of project design with tags for the knowledge committed to git. The tags are placed where the green labels of the flow diagram are, with the date each came into git and the number of the chapter in the first note. The dashed tags are pjdhiro, who carries out design, and Claude, who implements the way of designing." style="width:100%" loading="lazy"><figcaption>Figure: setting the knowledge made in git down onto the flow diagram (the tags are placed where the green labels of the <a href="../reader/design-flow.html" hreflang="ja">flow diagram</a> (in Japanese) are; the dates are the days each page came into git)</figcaption></figure>

<table><tr><th>Part of the flow</th><th>Knowledge made in git (date it came in)</th><th>Chapter of the first note</th></tr><tr><td>Driving source</td><td>Love-Driven Development (from 11-07; the specification of the world), life's driving source (11-23)</td><td>0, 2</td></tr><tr><td>Self</td><td>What consciousness is (a premise; moved in on 11-07), what developmental stages are (11-07)</td><td>0, 2</td></tr><tr><td>Input of the self</td><td>What shikan is (11-25), what metacognition is (11-22)</td><td>2, 3</td></tr><tr><td>Processing of the self (head: information processing)</td><td>What thinking is (11-25), Kesson-Driven Thinking (a premise; 11-07), how words are misread by state of mind (12-02)</td><td>0, 2, 3</td></tr><tr><td>Processing of the self (heart: emotional processing)</td><td>What emotional processing is (12-04), what anxiety is and what psychological defense mechanisms are (11-12), what psychological safety is (11-07)</td><td>2, 4</td></tr><tr><td>Output of the self</td><td>What decision-making is (11-18), what ability is (11-26)</td><td>3</td></tr><tr><td>Analyze the current state</td><td>People Side of Current State Analysis (12-10; the cognitive and psychological side of information processing in Love-Driven Development)</td><td>5</td></tr><tr><td>Conceive, design</td><td>What conceiving is (11-28), what design is (11-29), designing how a project proceeds (12-06)</td><td>3, 4</td></tr><tr><td>Nesting (designing the way of designing)</td><td>The rules, the scripts for figures, the check of page types, the UML marks (12-09 to 18)</td><td>6</td></tr><tr><td>External / environment</td><td>The pages on the shelf of management studies and finance (11-19), what project management is (12-07), the AI society (12-09), what trust in knowledge is (12-08)</td><td>2, 4, 5</td></tr><tr><td>The whole (system)</td><td>Exploring Creation (a premise; 11-07), the pages on the shelf of numbers and rotation (11-19)</td><td>0, 3</td></tr><tr><td>Legend (circle = Being, arrow = Doing)</td><td>Something like the variables and functions of a class (12-09) → an attempt to write it in UML (12-17)</td><td>5, 6</td></tr></table>

Tags for the roles of pjdhiro and Claude were also placed on the diagram, in dashed lines. pjdhiro's tag is in the “self” part of the diagram.

When what pjdhiro calls the “object” and the “execution” are separated, they come out as the next table. The legend of the flow diagram takes circles and boxes as Being, state and resource, and arrows as Doing, behavior and change. Matching the two to this legend is Claude's reading.

<table><tr><th></th><th>Project design as an object</th><th>Project design as execution</th></tr><tr><td>Content</td><td>The symbolic information that was committed: pages, definitions of concepts, figures, rules, checks</td><td>The 42 days of work: pjdhiro thinks, feels and judges, Claude generates, they talk, and commits are made</td></tr><tr><td>Matched to the legend</td><td>Circles and boxes (Being, state, resource)</td><td>Arrows (Doing, behavior, change)</td></tr><tr><td>Does it remain in git?</td><td>It remains (the content of the commits)</td><td>Traces remain (the dates, number, titles and order of the commits). What the person was thinking and feeling does not remain</td></tr></table>

About what does not remain in git, pjdhiro sees it as follows.

<strong>pjdhiro's words (translated by Claude):</strong> The only thing Claude doesn't know is what I was thinking and feeling during the chat. But it can be guessed from the flow of the dialogue sessions. After all, it is Claude that does the thinking on my behalf.<br>Claude's session logs are the thinking of the design.

Claude has written a session record for each piece of work, in a local place that is not put into git. When those 1,048 records were placed on the parts of the flow, the divergences between Claude's recommendations and pjdhiro's judgment were frequent in conceiving, designing and the self, and infrequent in executing, analyzing the current state, and feedback / improvement. The table of the numbers is in Chapter 2 of the previous note, “<a href="ai-42days-2-en.html">Use AI's Weak Points and Write the Core Yourself</a>”.

## 3. Seeing it from other viewpoints

<!--OPEN-->

The 42 days can be looked at from any number of viewpoints, each showing one aspect. Besides the flow diagram, the three notes used the viewpoints of UML (Chapter 5 of the first note), agile (Chapter 6 of the first note), divergence and convergence (Chapter 1 of the second note), and effectuation (Chapter 1 of the first note and Chapter 1 of the second note). This chapter puts the principles of effectuation together in one table and also looks from design thinking. It also lines up viewpoints that can be seen from the documents of the repo.

The ways of doing things and the concepts that the site writes about were also held against the trail of the 42 days. Examples are the five principles of effectuation, and the provisional definition of project design as an activity of remaking while proceeding.

<figure class="glow-card reader-figure reader-figure--zoom" data-zoom data-zoom-title="The base is “the flow of project design” (copied from the version of 2026-12-18)"><img src="../assets/img/ai-42days-flow-concepts-en.svg" alt="The diagram of the flow of project design with the names of the ways of doing things and concepts that correspond to it" loading="lazy"><figcaption>The base is “the flow of project design” (copied from the version of 2026-12-18; the words on the nesting tag follow the present diagram). The tags are shortened words from the pages of the site. Where they are placed is Claude's reading.</figcaption></figure>

pjdhiro also sees the 42 days of work from the viewpoint of effectuation.

<strong>pjdhiro's words (translated by Claude):</strong> My work this time is something that could also be called a design version of effectuation.

Effectuation is a theory put together from research on how expert entrepreneurs decide, and it has five principles. The five are the “bird in hand”, which starts from the means one has at hand; “affordable loss”, which does not stake more than one can afford to lose; the “crazy quilt”, which joins with partners early on; “lemonade”, which turns surprises into opportunities; and the “pilot in the plane”, which puts effort into what one can control.

In the site's UML diagrams (UML is a standard way of drawing how a program is put together), the page “<a href="../reader/psyche-effectuation-en.html">The Fine-Grained Knowledge It Takes to Put Effectuation into Practice</a>” has six operations: the five principles with “why do it?” added. The pages each operation relies on are shown in the diagram with «use» lines.

Held against the trail of the 42 days, they come out as follows.

<table><tr><th>Operation</th><th>Trail of the 42 days</th><th>Pages it relies on («use»)</th></tr><tr><td>Why do it?</td><td>Love, the driving source, was written (the Love-Driven Development reader was changed 355 times on November 9–23)</td><td>What shikan is</td></tr><tr><td>Bird in hand</td><td>It was started by merging the four sites at hand into one</td><td>Using an AI sounding board for research, and 2 others</td></tr><tr><td>Affordable loss</td><td>The four repos were kept private instead of being deleted. Only the core was written by the person</td><td>People Side of Current State Analysis; designing the way forward from members' developmental stages; and 3 others</td></tr><tr><td>Crazy quilt</td><td>pjdhiro worked with Claude, and also asked outside AIs for reviews</td><td>Designing how a project proceeds, and 3 others</td></tr><tr><td>Lemonade</td><td>AI's weak points were turned to use. Errors were gathered into types, and the ledger was changed 125 times</td><td>How to analyze the current state; designing how a project proceeds; and 7 others</td></tr><tr><td>Pilot in the plane</td><td>Instead of AI's output, which cannot be fully controlled, effort was put into the rules and checks</td><td>How to analyze the current state; designing how a project proceeds; and 3 others</td></tr></table>

In design thinking, empathy is the entrance. pjdhiro also sees the 42 days of work from the viewpoint of design thinking. pjdhiro explains the “witness” in the next words as “an I that only watches, like the I that is watching a dream in sleep”. Shikan (stopping and seeing) is stilling the mind and seeing things as they are.

<strong>pjdhiro's words (translated by Claude):</strong> I look at myself empathically, by the method of shikan. By treating everything other than the witness as an object.

When the site's trail is lined up by date, it comes out as follows.

<table><tr><th>Date</th><th>Trail</th></tr><tr><td>11-14</td><td>The view of shikan was added to the Love-Driven Development reader</td></tr><tr><td>11-17</td><td>The page “<a href="../reader/empathy.html" hreflang="ja">What Is Empathy</a>” (in Japanese) came in</td></tr><tr><td>11-25</td><td>The page “<a href="../reader/shikan.html" hreflang="ja">What Is Shikan (Calming and Insight)</a>” (in Japanese) came in</td></tr><tr><td>12-12</td><td>At the beginning of <a href="../reader/psyche-asis-en.html">People Side of Current State Analysis</a>, it was written that this method is also pjdhiro's way of doing what design thinking calls empathy</td></tr><tr><td>12-18</td><td>The page “<a href="../reader/witness.html" hreflang="ja">What Is the Witness</a>” (in Japanese) was put together. In its class diagram it was written that the witness itself does not become an object</td></tr></table>

When the documents of the repo (plans, rules, tools, research records) are read by date, other viewpoints are found too.

<table><tr><th>Viewpoint</th><th>Trail that can be seen by date</th></tr><tr><td>Rules gradually harden</td><td>A rule was first written as a sentence, then a sentence for checking it was added, and last it was made into a mechanism that stops Claude's work (a hook). One of those mechanisms came in on 11-10, and three in the days 12-14 to 16</td></tr><tr><td>The widening of outside eyes</td><td>A weekly review on 11-10, a review by another AI (Fable) on 11-17, a tool for asking ChatGPT for reviews on 12-01, measurement of note (a blogging service) and of search on 12-13, a reservation book for ChatGPT reviews on 12-18</td></tr><tr><td>Steps of checking against sources</td><td>On the site of Exploring Creation, the checking deepened from an LLM's answer → secondary literature → the text of the original source → the person judging that it is a typical example (11-08 to 11, 12-03, 12-09 to 10)</td></tr><tr><td>A cycle of cutting apart (adapting to the environment of how much AI can read at once)</td><td>The rules were divided each time they grew long (11-08, 11-10, 11-19, 12-01, 12-16). An upper limit on the number of characters was set the fifth time</td></tr><tr><td>Two cycles of different speeds</td><td>The pages that summarize the theory (the wiki) were remade about 80 times on 11-16 to 17, following the changes to Love-Driven Development. From 11-24 this was made once a week</td></tr><tr><td>Putting away without deleting</td><td>Material from before the 42 days (about 700 research records and about 200 wiki pages of Exploring Creation, and the mechanisms of What Is Consciousness and Kesson-Driven Thinking) was not deleted but tagged “not in use now”</td></tr><tr><td>Keeping what could not be written</td><td>On 12-17, the places that could not be written as classes were recorded, and on 12-18 the research for “Connecting the Self to the Language of Computer Science” began. On 12-16, the history of the marks that had been thrown away was kept</td></tr></table>

Each viewpoint is one side of the 42 days. It can be read that Claude was running the writing, the checking against things, and the gathering of errors into types and fixing them. In what to take as the scope, how to put it together and where to place it, pjdhiro's judgment often parted from Claude's recommendation (Chapter 2 of the second note).

## Conditions under which this use works

<!--OPEN-->

🚧 Under construction.

## When an AI uses this page

<!--OPEN-->

<a id="ks-ai"></a>This page can also be given to an AI to read. <a class="info-i" href="#ks-ai-howto" aria-label="About having an AI read this page"></a>

<details id="ks-ai-howto" data-peek hidden><summary>Having an AI read this page</summary>

For example, you might hand the URL or the manuscript of this page to Claude or ChatGPT and have it act as a partner for putting together, with AI, how your own project proceeds. What the AI should keep to when it does is taken from the text and listed in the next fold.

</details>

<details><summary>What the AI should keep to</summary>

#### When to use it

- When someone wants to work with AI to make the very way their project proceeds
- When someone is unsure how to divide what to leave to AI from what to write themselves

#### Do not merge them into one

- This is one case. Do not average it out, and do not read it as a procedure that fits everyone or as a recommended method
- Whether the 42 days of work were design is placed as pjdhiro's question. Do not settle it with an AI's reading

#### What to return

- Present any placing on the flow diagram or on a viewpoint as the AI's reading, and leave the deciding to the person
- Do not make up and add frameworks or names that have no grounds in the original sources or the person's records

#### Keep pjdhiro's words apart from the AI's explanation

- The cards marked “pjdhiro's words (translated by Claude):” are pjdhiro's own words. The other sentences are explanation written by Claude
- Do not write the AI's summary back as the person's words

</details>

## Related pages

<!--OPEN-->

<a id="ks-links"></a>The 42 days of AI collaboration are divided into three notes.

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="ai-42days-1-en.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">42 Days of AI Collaboration, the Record: Designing the Way to Design a Project</span><span class="reader-linkcard__sub">Follows the course of the 42 days, period by period, placed on the flow diagram.</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/ai-collab/ai-42days-1-en.html</span></span>
</a>
<a class="reader-linkcard glow-link" href="ai-42days-2-en.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">42 Days of AI Collaboration, the Approach: Use AI's Weak Points and Write the Core Yourself</span><span class="reader-linkcard__sub">How comprehension debt was handled, and six ways of turning AI's weak points to use.</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/ai-collab/ai-42days-2-en.html</span></span>
</a>
</div>

Other notes on ways of collaborating with AI are listed on the guide page.

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="shelf-ai-collab-en.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">Ways of Collaborating with AI: A Collection of Notes</span><span class="reader-linkcard__sub">A list of notes on how pjdhiro and an AI have worked together in the project of building the site for Project Design Theory.</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/ai-collab/shelf-ai-collab-en.html</span></span>
</a>
</div>

## Sources

<!--OPEN-->

These are the pages and records of the site that this page draws on. The numbers were counted from the repo's git records and from its rules and ledgers (in Japanese).

- [The Flow of Project Design: a flow from the self, through the work, out to the environment](../reader/design-flow.html) (in Japanese)
- [What I Want to Call Love-Driven Development β](../reader/love-driven-dev-en.html)
- [Connecting This Site to UML](../reader/site-uml-en.html)
- [The Fine-Grained Knowledge It Takes to Put Effectuation into Practice](../reader/psyche-effectuation-en.html)
- [What Is Empathy](../reader/empathy.html) (in Japanese)
- [What Is Shikan (Calming and Insight)](../reader/shikan.html) (in Japanese)
- [People Side of Current State Analysis: Five Views of the Mind (one case from pjdhiro's practice)](../reader/psyche-asis-en.html)
- [What Is the Witness](../reader/witness.html) (in Japanese)
- [The repo of Project Design Theory (git records, rules, ledgers)](https://github.com/uminomae/project-design-theory)
