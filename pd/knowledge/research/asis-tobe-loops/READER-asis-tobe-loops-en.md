---
title: "How the Project Design Flow Is Made — How to Make a Design Method, and When to Review It"
status: English edition of READER-asis-tobe-loops.md, translated by Claude (2026-12-29, brought up to date on 2027-01-01) from the Japanese version last updated on 2026-12-31. The version it was translated from is recorded in docs/en-editions/translated-from.tsv. The UML marks and the figure drawn from them stay on the Japanese page only. Links to pages without an English edition go to the Japanese page with "(in Japanese)". When the Japanese page changes, change this page in the same piece of work.
date: 2026-12-29
---

# How the Project Design Flow Is Made

<div class="reader-lead glow-card" id="atl-gist"><span class="reader-lead__label">In short</span>
<p>This page, written by Claude on the basis of pjdhiro's view, explains with diagrams how a project design flow is made and how it is remade.</p>
<p>Question: how is a design flow made?</p>
<p>Answer for now: it is made by repeating three things: pointing out what matters, one thing at a time; connecting the things pointed out; and giving names to the connections.</p>
<p>Outline: the page first shows what it is about with a three-level diagram, then goes on to how to tell the three levels apart, the flow of making, what it takes to do it, and an example.</p>
</div>

<p class="reader-summary__title">Overview</p>

This page deals with how the project design flow is made. From here on, it is called “how the design flow is made” for short. Of the three kinds of design on this site, it corresponds to the top one, 3 (how the design flow is made).

<figure class="glow-card reader-figure" id="atl-loop"><p class="fig-title"><b>This page deals with level 3 of the three (how the design flow is made)</b> <a class="info-i" href="#atl-loop-reading" aria-label="How to read this loop diagram"></a></p><svg class="fig-compact" viewBox="0 -39 340 727" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="A three-level loop diagram. Level 3 carries the mark “This page”. As the mismatch between the design and reality grows, it is noticed more often. Noticing leads to more of each of these: 1 fixing the design, 2 reviewing the design method, 3 reviewing how to review. Reviewing at 3 increases 2, reviewing at 2 increases 1, and fixing at 1 reduces the mismatch. Reviewing at 2 also leads to the mismatch being noticed more often. The three levels correspond to the three kinds of design this site deals with. 1 is the design of AI collaboration (agile, AI, GitHub, static site generator). 2 is the project design flow, the ways and steps of conceiving, drawing up and designing; inside it is 2.1, where the way of making stays the same, the design flow is used to fix the design flow, and the path returns to the design flow. 3 is how the design flow is made: what to point out, and how to connect it. When this changes, the design flow changes. Here it is called Facade. The same form continues further up."><defs><marker id="atl-l-ink" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="11" markerHeight="11" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0L10 5L0 10z" fill="var(--ink)"/></marker><marker id="atl-l-navy" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="11" markerHeight="11" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0L10 5L0 10z" fill="var(--navy)"/></marker><marker id="atl-l-plum" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="11" markerHeight="11" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0L10 5L0 10z" fill="color-mix(in srgb, var(--navy) 50%, var(--coral))"/></marker><marker id="atl-l-coral" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="11" markerHeight="11" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0L10 5L0 10z" fill="var(--coral)"/></marker><marker id="atl-l-gold" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="11" markerHeight="11" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0L10 5L0 10z" fill="var(--gold)"/></marker></defs><text x="43" y="-23" font-size="13" fill="var(--mid)">The same form continues upward</text><path d="M24 -1V-31" stroke="var(--mid)" stroke-width="2.4" stroke-linecap="round" stroke-dasharray="0 7"/><rect x="1" y="5" width="232" height="123" rx="8" fill="color-mix(in srgb, var(--coral) 8%, var(--white))" stroke="var(--coral)" stroke-width="1.6"/><circle cx="24" cy="26" r="11" fill="var(--coral)"/><text x="24" y="31" text-anchor="middle" font-size="14" font-weight="500" fill="var(--white)">3</text><text x="43" y="32" font-size="16" font-weight="500" fill="var(--coral)">Review how to review</text><text x="13" y="56" font-size="13" font-weight="500" fill="var(--ink)">How the design flow is made</text><rect x="153" y="-8" width="78" height="23" rx="11.5" fill="var(--coral)"/><text x="192" y="8" text-anchor="middle" font-size="13" font-weight="500" fill="var(--white)">This page</text><text x="13" y="75" font-size="13" fill="var(--ink)">What to point out, how to connect.</text><text x="13" y="94" font-size="13" fill="var(--ink)">When this changes, the flow</text><text x="13" y="113" font-size="13" fill="var(--ink)">changes (here: Facade)</text><path d="M24 131V181" fill="none" stroke="var(--ink)" stroke-width="2" marker-end="url(#atl-l-ink)"/><path d="M16 150h16M16 155h16" stroke="var(--ink)" stroke-width="2"/><text x="43" y="160" font-size="13" fill="var(--ink)">+ more reviews of the method</text><rect x="1" y="184" width="232" height="157" rx="8" fill="color-mix(in srgb, color-mix(in srgb, var(--navy) 50%, var(--coral)) 8%, var(--white))" stroke="color-mix(in srgb, var(--navy) 50%, var(--coral))" stroke-width="1.6"/><circle cx="24" cy="205" r="11" fill="color-mix(in srgb, var(--navy) 50%, var(--coral))"/><text x="24" y="210" text-anchor="middle" font-size="14" font-weight="500" fill="var(--white)">2</text><text x="43" y="211" font-size="15" font-weight="500" fill="color-mix(in srgb, var(--navy) 50%, var(--coral))">Review the design method</text><text x="13" y="235" font-size="13" font-weight="500" fill="var(--ink)">Project design flow</text><text x="13" y="254" font-size="13" fill="var(--ink)">How to conceive, draw up, design</text><path d="M100 261V278" fill="none" stroke="color-mix(in srgb, var(--navy) 50%, var(--coral))" stroke-width="2" marker-end="url(#atl-l-plum)"/><rect x="13" y="281" width="172" height="50" rx="6" fill="var(--white)" stroke="color-mix(in srgb, var(--navy) 50%, var(--coral))" stroke-width="1.4"/><text x="21" y="302" font-size="14" font-weight="500" fill="color-mix(in srgb, var(--navy) 50%, var(--coral))">2.1</text><text x="47" y="302" font-size="13" fill="var(--ink)">Same way of making</text><text x="22" y="321" font-size="13" fill="var(--ink)">The flow fixes the flow</text><path d="M187 306H192Q200 306 200 298V262" fill="none" stroke="color-mix(in srgb, var(--navy) 50%, var(--coral))" stroke-width="2" marker-end="url(#atl-l-plum)"/><path d="M24 344V394" fill="none" stroke="var(--ink)" stroke-width="2" marker-end="url(#atl-l-ink)"/><path d="M16 363h16M16 368h16" stroke="var(--ink)" stroke-width="2"/><text x="43" y="373" font-size="13" fill="var(--ink)">+ more fixes to the design</text><rect x="1" y="397" width="232" height="103" rx="8" fill="color-mix(in srgb, var(--navy) 8%, var(--white))" stroke="var(--navy)" stroke-width="1.6"/><circle cx="24" cy="418" r="11" fill="var(--navy)"/><text x="24" y="423" text-anchor="middle" font-size="14" font-weight="500" fill="var(--white)">1</text><text x="43" y="424" font-size="16" font-weight="500" fill="var(--navy)">Fix the design</text><text x="13" y="448" font-size="13" font-weight="500" fill="var(--ink)">Design of AI collaboration</text><text x="13" y="467" font-size="13" fill="var(--ink)">Agile, AI, GitHub,</text><text x="13" y="486" font-size="13" fill="var(--ink)">static site generator</text><path d="M24 503V553" fill="none" stroke="var(--ink)" stroke-width="2" marker-end="url(#atl-l-ink)"/><text x="43" y="532" font-size="13" fill="var(--ink)">− less mismatch</text><rect x="1" y="556" width="140" height="58" rx="8" fill="color-mix(in srgb, var(--ink) 8%, var(--white))" stroke="var(--ink)" stroke-width="1.6"/><text x="71" y="581" font-size="15" font-weight="500" text-anchor="middle" fill="var(--ink)">Design–reality</text><text x="71" y="601" font-size="15" font-weight="500" text-anchor="middle" fill="var(--ink)">mismatch</text><rect x="196" y="556" width="143" height="58" rx="8" fill="color-mix(in srgb, var(--gold) 8%, var(--white))" stroke="var(--gold)" stroke-width="1.6"/><text x="267" y="581" font-size="15" font-weight="500" text-anchor="middle" fill="var(--gold)">Notice the</text><text x="267" y="601" font-size="15" font-weight="500" text-anchor="middle" fill="var(--gold)">mismatch</text><path d="M144 585H193" fill="none" stroke="var(--ink)" stroke-width="2" marker-end="url(#atl-l-ink)"/><text x="167" y="576" font-size="15" font-weight="500" text-anchor="middle" fill="var(--ink)">+</text><path d="M254 553V447Q254 439 246 439H236" fill="none" stroke="var(--navy)" stroke-width="2.2" marker-end="url(#atl-l-navy)"/><path d="M298 553V210Q298 202 290 202H236" fill="none" stroke="color-mix(in srgb, var(--navy) 50%, var(--coral))" stroke-width="2.2" marker-end="url(#atl-l-plum)"/><path d="M320 553V45Q320 37 312 37H236" fill="none" stroke="var(--coral)" stroke-width="2.2" marker-end="url(#atl-l-coral)"/><path d="M236 230H268Q276 230 276 238V553" fill="none" stroke="var(--gold)" stroke-width="2.2" stroke-dasharray="6 4" marker-end="url(#atl-l-gold)"/><circle cx="254" cy="506" r="11" fill="var(--white)" stroke="var(--navy)" stroke-width="1.4"/><text x="254" y="510.5" font-size="12" font-weight="500" text-anchor="middle" fill="var(--navy)">B1</text><circle cx="298" cy="443" r="11" fill="var(--white)" stroke="color-mix(in srgb, var(--navy) 50%, var(--coral))" stroke-width="1.4"/><text x="298" y="447.5" font-size="12" font-weight="500" text-anchor="middle" fill="color-mix(in srgb, var(--navy) 50%, var(--coral))">B2</text><circle cx="320" cy="343" r="11" fill="var(--white)" stroke="var(--coral)" stroke-width="1.4"/><text x="320" y="347.5" font-size="12" font-weight="500" text-anchor="middle" fill="var(--coral)">B3</text><circle cx="276" cy="383" r="11" fill="var(--white)" stroke="var(--gold)" stroke-width="1.4"/><text x="276" y="387.5" font-size="12" font-weight="500" text-anchor="middle" fill="var(--gold)">R</text><text x="244" y="535" font-size="13" text-anchor="end" fill="var(--ink)">Noticing: +</text><text x="1" y="642" font-size="13" fill="var(--ink)">B1–B3: loops that shrink the mismatch</text><text x="1" y="664" font-size="13" fill="var(--ink)">R: more reviews, more noticing, more reviews</text></svg></figure>

<details id="atl-loop-reading" data-peek hidden><summary>How to read this loop diagram</summary>

- The mark “This page” shows the level this page deals with.
- The + beside an arrow means that when the source increases, the target increases too. The − means that when the source increases, the target decreases. A double line marks a place where it takes time for the effect to appear.
- The arrows on the left show the order in which fixing proceeds. Reviewing the method alone does not reduce the mismatch. It is reduced when the design is fixed after that.
- The arrows on the right show where one goes after noticing the mismatch. If it remains after a fix, the level above is reviewed too. Noticing does not always mean that fixing begins.
- The three levels are the three kinds of design this site deals with. 1 is [AI collaboration](../ai-collab/shelf-ai-collab-en.html), design with a computational view of the world. 2 is the project design flow, the ways and steps of conceiving, drawing up and designing. 3 is how the design flow is made, which creates that design flow. When one asks of a lower level “How is that done?”, the level above is the answer. The “[design flow](design-flow-en.html)” is the diagram of the flow of project design on this site's HOME.
- 2.1 (the flow fixes the flow), inside 2 (the project design flow), was drawn nested because it does not go out to the level above but goes around within the same level. An example is improving the design flow by fixing its boxes, arrows and words.
- “[Facade](project-pattern-facade-en.html)” is originally a name used in software design. On this site it is the name for the following work: point out what matters one thing at a time, join the relations with lines, name the lines, repeat, and, using as a clue the things where many lines gather, choose what feels right and put it on top. pjdhiro gave this name afterward to the work of connecting and arranging what had been written over 42 days (the article “[Connecting, in a Somewhat Object-Oriented Way, What I Wrote over 42 Days as If in One Stroke](https://uminomae.github.io/project-design-theory/blog/posts/2026-12-24-one-stroke-42days.html)”, in Japanese).
- The + and − have not been confirmed by measurement. The small loop of 2.1 (the flow fixes the flow) shows going back and forth, not increase and decrease, so it has no + or −.

</details>

<p class="reader-lead"><span class="reader-lead__label">Question</span>This site's HOME has a diagram called the “<a href="design-flow-en.html">design flow</a>”, which draws the flow of project design. How, then, was this diagram itself made? And what does one change when one changes the way of making it?</p>

<p class="reader-lead"><span class="reader-lead__label">Current answer</span>What one does comes down to two things: defining concepts (what is it, and what does it have?) and describing relations (how are the two related?). As the two are repeated, the things where many lines gather come into view. With these as a clue, one chooses what feels right and puts it on top. On reaching something that cannot be pointed out or cannot be connected, one goes back to where one can understand what it is. When what is pointed out and how it is connected change, the design flow that results changes.</p>

## How to tell the three levels apart

<!--OPEN-->

The three levels in the diagram at the top differ in where one makes the fix after noticing a mismatch. 2.1 and 3 are told apart by whether the way of making changes.

<div class="tablefit ks-stack">

| Level | Way of making | What is fixed |
|---|---|---|
| 2.1 (the flow fixes the flow) | Stays the same | The design flow is used to fix the design flow |
| 3 (how the design flow is made) | Changes | What to point out, and how to connect it. When this changes, the design flow that results changes too |

</div>

3 (how the design flow is made) is easiest to see the first time, when there is no design flow yet. There is not yet a design flow to use for fixing, so one [creates](https://uminomae.github.io/project-design-theory/cs/) (in Japanese) with the way of making alone.

When the same mismatch remains after a fix, or one notices that it has happened before, that is a clue for moving to the level above. A short written record of what was fixed earlier makes this easier to notice.

### When to review the method itself

<a id="atl-when"></a>Suppose a method is written down and handed over, but nothing is written about when that method should be reviewed. The person who received it may then go on with a method that does not fit. In that case, someone who can spot that the method does not fit has to be there at all times. pjdhiro sees this as the same issue whether one is entrusting work to someone who reports to them or to AI.

Handing over only “review it when a problem occurs” does not start a review if the person cannot notice the signs that there is a problem. What one hands over is clues for noticing. The clues that appear on this page and on other pages are listed here, starting from those that are easiest to write down and hand over. The order is Claude's proposal.

<div class="tablefit cols-3 ks-stack">

| Clue | Where to review | Can it be written down and handed over? |
|---|---|---|
| The same mismatch comes up again after being fixed | Look at the method, not at the way of fixing | If earlier fixes are recorded, it can be noticed by counting |
| The flow has no box to connect to ([an example](#an-example-the-analyze-box-was-missing)) | See whether something is missing from the flow | One can ask people to write down where they stopped when trying to connect |
| Something cannot be pointed out or cannot be connected ([what it takes to do it](#what-it-takes-to-do-it)) | Go back to where one can understand what it is | People can report that they have got stuck. Finding out what it is they do not understand tends to be something to look at together |
| It does not feel right; [a sense that something is off](decision-circle-en.html) remains | Do not decide at once; keep it as a question | How to notice it and how to keep it can be written down (the first and fourth moves in “[How to Make a Decision](decision-guide-en.html)”). What does not feel right differs from person to person |

</div>

In the work of making this site with AI, the first clue has been made a rule by carrying it over to the way errors are counted. Similar errors are counted by type, and when errors of the same type have recurred more than three times, a proposal is made not to fix the text but to fix the mechanism for checking or the order of the work. The fourth is, for now, judged by pjdhiro.

What can be written down and handed over goes only as far as the clues for noticing. How long to keep a sense that something is off, and when to move on to a review, change with the situation, and pjdhiro sees no right answer to this. What comes after that is taken up by the loop in “[The Flow of Project Design](design-flow-en.html)”. Feedback comes back on what was put out into the environment; in response, the design is fixed, and the current state is analyzed again as well. When a project is solving a problem, this loop is run until the problem is solved.

What other theories have written about the time to review is set out in “[When to Stop Looking, Decide, and Revisit](decision-stopping-en.html)”.

### Supplement: seen in the order of moving forward

When the same three levels are placed along the way from the current state (As-Is) to where one wants to be (To-Be), they look as follows. 1 (the design of AI collaboration), 2 (the project design flow) and 3 (how the design flow is made) are the same levels as in the loop diagram above. This page is useful when making a fix in the largest loop, 3 (how the design flow is made).

<figure class="glow-card reader-figure" id="atl-figure"><p class="fig-title"><b>On noticing a mismatch, fix from the small loop first, then return to the line and move on</b> <a class="info-i" href="#atl-reading" aria-label="How to read this diagram"></a></p><svg class="fig-wide" viewBox="0 0 660 470" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="From As-Is (the current state) at the lower left, a line rises diagonally to To-Be (where one wants to be) at the upper right. Somewhere on the way, a mismatch is noticed. Three loops leave that point and return to it. The small loop, 1, is fixing the design: fixing within the set method. If the same mismatch remains after the fix, one moves to the middle loop, 2, reviewing the design method, and fixes the methods and the ways of checking. If it still remains, one moves to the large loop, 3, reviewing how to review, and fixes how the method in 2 is made. The loops continue further in the same form. Once it is fixed, one goes back to the line and moves on again. The To-Be may also move; then, from the point of noticing, one heads for the To-Be that has moved."><defs><marker id="atl-w-ink" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="11" markerHeight="11" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0L10 5L0 10z" fill="var(--ink)"/></marker><marker id="atl-w-gold" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="12" markerHeight="12" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0L10 5L0 10z" fill="var(--gold)"/></marker><marker id="atl-w-navy" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="12" markerHeight="12" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0L10 5L0 10z" fill="var(--navy)"/></marker><marker id="atl-w-plum" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="12" markerHeight="12" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0L10 5L0 10z" fill="color-mix(in srgb, var(--navy) 50%, var(--coral))"/></marker><marker id="atl-w-coral" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="12" markerHeight="12" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0L10 5L0 10z" fill="var(--coral)"/></marker><marker id="atl-w-mid" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0L10 5L0 10z" fill="var(--mid)"/></marker></defs><g fill="none" stroke="var(--ink)" stroke-width="2"><path d="M40 342L161 281.5" marker-end="url(#atl-w-ink)"/><path d="M161 281.5L260 232"/><path d="M260 232L590 67" stroke-dasharray="6 5" marker-end="url(#atl-w-ink)"/></g><g fill="none" stroke="var(--coral)" stroke-width="2.6"><path d="M260 232A98 98 0 1 1 206.1 327.5" marker-end="url(#atl-w-coral)"/><path d="M206.1 327.5A98 98 0 0 1 260 232"/></g><g fill="none" stroke="color-mix(in srgb, var(--navy) 50%, var(--coral))" stroke-width="2.6"><path d="M260 232A66 66 0 1 1 223.7 296.3" marker-end="url(#atl-w-plum)"/><path d="M223.7 296.3A66 66 0 0 1 260 232"/></g><g fill="none" stroke="var(--navy)" stroke-width="2.6"><path d="M260 232A36 36 0 1 1 240.2 267.1" marker-end="url(#atl-w-navy)"/><path d="M240.2 267.1A36 36 0 0 1 260 232"/></g><g fill="none" stroke="var(--gold)"><path d="M260 232L368 56" stroke-width="2.4" marker-end="url(#atl-w-gold)"/><path d="M560 72Q500 44 456 46" stroke-width="2" stroke-dasharray="6 4" marker-end="url(#atl-w-gold)"/></g><circle cx="40" cy="342" r="5" fill="var(--ink)"/><circle cx="260" cy="232" r="8" fill="var(--gold)"/><rect x="424" y="226" width="232" height="54" rx="8" fill="color-mix(in srgb, var(--navy) 8%, var(--white))" stroke="var(--navy)" stroke-width="1.6"/><text x="466" y="248.0" font-size="15" font-weight="500" fill="var(--navy)">Fix the design</text><text x="466" y="268.0" font-size="13" fill="var(--mid)">Fix within the set method</text><path d="M446 284V305" stroke="var(--mid)" stroke-width="1.6" marker-end="url(#atl-w-mid)"/><text x="466" y="299.0" font-size="13" fill="var(--ink)">If the same mismatch remains</text><rect x="424" y="308" width="232" height="54" rx="8" fill="color-mix(in srgb, color-mix(in srgb, var(--navy) 50%, var(--coral)) 8%, var(--white))" stroke="color-mix(in srgb, var(--navy) 50%, var(--coral))" stroke-width="1.6"/><text x="466" y="330.0" font-size="14" font-weight="500" fill="color-mix(in srgb, var(--navy) 50%, var(--coral))">Review the design method</text><text x="466" y="350.0" font-size="13" fill="var(--mid)">Fix methods and checks</text><path d="M446 366V387" stroke="var(--mid)" stroke-width="1.6" marker-end="url(#atl-w-mid)"/><text x="466" y="381.0" font-size="13" fill="var(--ink)">If it still remains</text><rect x="424" y="390" width="232" height="54" rx="8" fill="color-mix(in srgb, var(--coral) 8%, var(--white))" stroke="var(--coral)" stroke-width="1.6"/><text x="466" y="412.0" font-size="15" font-weight="500" fill="var(--coral)">Review how to review</text><text x="466" y="432.0" font-size="13" fill="var(--mid)">Fix how 2’s method is made</text><path d="M446 449V467" stroke="var(--mid)" stroke-width="2.4" stroke-linecap="round" stroke-dasharray="0 7"/><text x="466" y="463" font-size="13" fill="var(--mid)">Continues in the same form</text><circle cx="347.7" cy="407.3" r="11" fill="var(--coral)"/><text x="347.7" y="412.3" text-anchor="middle" font-size="14" font-weight="500" fill="var(--white)">3</text><circle cx="319" cy="350.1" r="11" fill="color-mix(in srgb, var(--navy) 50%, var(--coral))"/><text x="319" y="355.1" text-anchor="middle" font-size="14" font-weight="500" fill="var(--white)">2</text><circle cx="292.2" cy="296.4" r="11" fill="var(--navy)"/><text x="292.2" y="301.4" text-anchor="middle" font-size="14" font-weight="500" fill="var(--white)">1</text><circle cx="446" cy="253" r="11" fill="var(--navy)"/><text x="446" y="258" text-anchor="middle" font-size="14" font-weight="500" fill="var(--white)">1</text><circle cx="446" cy="335" r="11" fill="color-mix(in srgb, var(--navy) 50%, var(--coral))"/><text x="446" y="340" text-anchor="middle" font-size="14" font-weight="500" fill="var(--white)">2</text><circle cx="446" cy="417" r="11" fill="var(--coral)"/><text x="446" y="422" text-anchor="middle" font-size="14" font-weight="500" fill="var(--white)">3</text><text x="22" y="368" font-size="15" font-weight="500" fill="var(--ink)">As-Is</text><text x="22" y="386" font-size="13" fill="var(--mid)">Current state</text><text x="650" y="50" font-size="15" font-weight="500" text-anchor="end" fill="var(--ink)">To-Be</text><text x="650" y="32" font-size="13" text-anchor="end" fill="var(--mid)">Where one wants to be</text><text x="112" y="274" font-size="14" font-weight="500" text-anchor="end" fill="var(--ink)">Move on</text><text x="246" y="185" font-size="13" text-anchor="end" fill="var(--mid)">Somewhere on the way</text><text x="246" y="204" font-size="15" font-weight="500" text-anchor="end" fill="var(--gold)">a mismatch is noticed</text><text x="372" y="26" font-size="15" font-weight="500" text-anchor="middle" fill="var(--gold)">The To-Be that moved</text><text x="372" y="44" font-size="13" text-anchor="middle" fill="var(--mid)">The destination may move</text><text x="378" y="200" font-size="14" font-weight="500" fill="var(--ink)">Once fixed, back to the line and on</text></svg><svg class="fig-narrow" viewBox="0 0 300 592" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="From As-Is (the current state) at the lower left, a line rises diagonally to To-Be (where one wants to be) at the upper right. Somewhere on the way, a mismatch is noticed. Three loops leave that point and return to it. The small loop, 1, is fixing the design: fixing within the set method. If the same mismatch remains after the fix, one moves to the middle loop, 2, reviewing the design method, and fixes the methods and the ways of checking. If it still remains, one moves to the large loop, 3, reviewing how to review, and fixes how the method in 2 is made. The loops continue further in the same form. Once it is fixed, one goes back to the line and moves on again. The To-Be may also move; then, from the point of noticing, one heads for the To-Be that has moved."><defs><marker id="atl-n-ink" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="11" markerHeight="11" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0L10 5L0 10z" fill="var(--ink)"/></marker><marker id="atl-n-gold" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="12" markerHeight="12" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0L10 5L0 10z" fill="var(--gold)"/></marker><marker id="atl-n-navy" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="12" markerHeight="12" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0L10 5L0 10z" fill="var(--navy)"/></marker><marker id="atl-n-plum" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="12" markerHeight="12" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0L10 5L0 10z" fill="color-mix(in srgb, var(--navy) 50%, var(--coral))"/></marker><marker id="atl-n-coral" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="12" markerHeight="12" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0L10 5L0 10z" fill="var(--coral)"/></marker><marker id="atl-n-mid" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0L10 5L0 10z" fill="var(--mid)"/></marker></defs><g fill="none" stroke="var(--ink)" stroke-width="2"><path d="M20 254L69.1 220.3" marker-end="url(#atl-n-ink)"/><path d="M69.1 220.3L109.3 192.8"/><path d="M109.3 192.8L268 84" stroke-dasharray="6 5" marker-end="url(#atl-n-ink)"/></g><g fill="none" stroke="var(--coral)" stroke-width="2.6"><path d="M109.3 192.8A74 74 0 1 1 78.9 269.8" marker-end="url(#atl-n-coral)"/><path d="M78.9 269.8A74 74 0 0 1 109.3 192.8"/></g><g fill="none" stroke="color-mix(in srgb, var(--navy) 50%, var(--coral))" stroke-width="2.6"><path d="M109.3 192.8A50 50 0 1 1 88.7 244.8" marker-end="url(#atl-n-plum)"/><path d="M88.7 244.8A50 50 0 0 1 109.3 192.8"/></g><g fill="none" stroke="var(--navy)" stroke-width="2.6"><path d="M109.3 192.8A28 28 0 1 1 97.8 221.9" marker-end="url(#atl-n-navy)"/><path d="M97.8 221.9A28 28 0 0 1 109.3 192.8"/></g><g fill="none" stroke="var(--gold)"><path d="M109.3 192.8L150 52" stroke-width="2.4" marker-end="url(#atl-n-gold)"/><path d="M250 86Q215 66 176 54" stroke-width="2" stroke-dasharray="6 4" marker-end="url(#atl-n-gold)"/></g><circle cx="20" cy="254" r="5" fill="var(--ink)"/><circle cx="109.3" cy="192.8" r="8" fill="var(--gold)"/><rect x="1" y="346" width="298" height="54" rx="8" fill="color-mix(in srgb, var(--navy) 8%, var(--white))" stroke="var(--navy)" stroke-width="1.6"/><text x="43" y="368.0" font-size="15" font-weight="500" fill="var(--navy)">Fix the design</text><text x="43" y="388.0" font-size="13" fill="var(--mid)">Fix within the set method</text><path d="M23 404V425" stroke="var(--mid)" stroke-width="1.6" marker-end="url(#atl-n-mid)"/><text x="43" y="419.0" font-size="13" fill="var(--ink)">If the same mismatch remains</text><rect x="1" y="428" width="298" height="54" rx="8" fill="color-mix(in srgb, color-mix(in srgb, var(--navy) 50%, var(--coral)) 8%, var(--white))" stroke="color-mix(in srgb, var(--navy) 50%, var(--coral))" stroke-width="1.6"/><text x="43" y="450.0" font-size="14" font-weight="500" fill="color-mix(in srgb, var(--navy) 50%, var(--coral))">Review the design method</text><text x="43" y="470.0" font-size="13" fill="var(--mid)">Fix methods and checks</text><path d="M23 486V507" stroke="var(--mid)" stroke-width="1.6" marker-end="url(#atl-n-mid)"/><text x="43" y="501.0" font-size="13" fill="var(--ink)">If it still remains</text><rect x="1" y="510" width="298" height="54" rx="8" fill="color-mix(in srgb, var(--coral) 8%, var(--white))" stroke="var(--coral)" stroke-width="1.6"/><text x="43" y="532.0" font-size="15" font-weight="500" fill="var(--coral)">Review how to review</text><text x="43" y="552.0" font-size="13" fill="var(--mid)">Fix how 2’s method is made</text><path d="M23 569V587" stroke="var(--mid)" stroke-width="2.4" stroke-linecap="round" stroke-dasharray="0 7"/><text x="43" y="583" font-size="13" fill="var(--mid)">Continues in the same form</text><circle cx="193" cy="314.9" r="11" fill="var(--coral)"/><text x="193" y="319.9" text-anchor="middle" font-size="14" font-weight="500" fill="var(--white)">3</text><circle cx="165.8" cy="275.3" r="11" fill="color-mix(in srgb, var(--navy) 50%, var(--coral))"/><text x="165.8" y="280.3" text-anchor="middle" font-size="14" font-weight="500" fill="var(--white)">2</text><circle cx="140.9" cy="239" r="11" fill="var(--navy)"/><text x="140.9" y="244" text-anchor="middle" font-size="14" font-weight="500" fill="var(--white)">1</text><circle cx="23" cy="373" r="11" fill="var(--navy)"/><text x="23" y="378" text-anchor="middle" font-size="14" font-weight="500" fill="var(--white)">1</text><circle cx="23" cy="455" r="11" fill="color-mix(in srgb, var(--navy) 50%, var(--coral))"/><text x="23" y="460" text-anchor="middle" font-size="14" font-weight="500" fill="var(--white)">2</text><circle cx="23" cy="537" r="11" fill="var(--coral)"/><text x="23" y="542" text-anchor="middle" font-size="14" font-weight="500" fill="var(--white)">3</text><text x="4" y="280" font-size="15" font-weight="500" fill="var(--ink)">As-Is</text><text x="4" y="297" font-size="12" fill="var(--mid)">Current state</text><text x="298" y="69" font-size="15" font-weight="500" text-anchor="end" fill="var(--ink)">To-Be</text><text x="298" y="36" font-size="13" text-anchor="end" fill="var(--mid)">Where one</text><text x="298" y="52" font-size="13" text-anchor="end" fill="var(--mid)">wants to be</text><text x="55" y="216" font-size="13" font-weight="500" text-anchor="end" fill="var(--ink)">Move on</text><text x="96" y="116" font-size="13" text-anchor="end" fill="var(--mid)">Somewhere</text><text x="96" y="132" font-size="13" text-anchor="end" fill="var(--mid)">on the way,</text><text x="96" y="150" font-size="15" font-weight="500" text-anchor="end" fill="var(--gold)">notice the</text><text x="96" y="168" font-size="15" font-weight="500" text-anchor="end" fill="var(--gold)">mismatch</text><text x="128" y="20" font-size="15" font-weight="500" text-anchor="middle" fill="var(--gold)">The To-Be that moved</text><text x="128" y="38" font-size="13" text-anchor="middle" fill="var(--mid)">The destination may move</text><text x="212" y="162" font-size="14" font-weight="500" fill="var(--ink)">Once fixed,</text><text x="212" y="180" font-size="14" font-weight="500" fill="var(--ink)">back to the</text><text x="212" y="198" font-size="14" font-weight="500" fill="var(--ink)">line, and on</text></svg></figure>

<details id="atl-reading" data-peek hidden><summary>How to read this diagram</summary>

- The diagonal line is the path from the current state to where one wants to be. The part already covered is solid, and the part still ahead is dashed. The angle and the length were not decided by measurement.
- The length of the line corresponds to the gap (the difference between the current state and where one wants to be). It is visible from the time the line is drawn. The point along the way is the mismatch (the difference between what was designed and what actually happened). It is noticed after one has started to move. One may also notice that a mismatch is likely to happen before it has happened. This way of separating the two is Claude's proposal.
- The size of a loop is the breadth of what is reviewed. It is not the time taken or the size of the effect.
- The three loops do not always all go around. If the small loop is enough, one simply moves on.

</details>

## The flow of making

<!--OPEN-->

3 (how the design flow is made) arises from the question “How was that design flow made?” The answer for now is two things: defining concepts and describing relations. It is still unfinished.

<figure class="glow-card reader-figure" id="atl-make"><p class="fig-title"><b>The design flow of the “project design flow”</b> <a class="info-i" href="#atl-make-reading" aria-label="How to read this flow diagram"></a></p><div data-design-flow="make"></div></figure>

<details id="atl-make-reading" data-peek hidden><summary>How to read this flow diagram</summary>

<ul><li>The red boxes are what the maker does.</li><li>The red lines are the loops. After naming, go back to pointing out. After putting one thing on top, go back to connecting, and connect the rest to it.</li><li>The dashed gold lines lead back when you notice that something cannot be pointed out, cannot be connected or does not fit, or that the result does not feel right.</li><li>In “Raise the contrast”, noise is reduced so that what is pointed out stands apart from its surroundings. This box is for putting into words what something is; <a href="#atl-in-vortex">it does not mean that the contrast should always be raised</a>.</li><li>In “Point out”, one takes out one thing that matters and says what it is. When drawing on paper, each thing gets a circle of its own. This is different from a circle that groups several things together.</li><li>There are two ways of connecting: where things connect directly, and where an adapter is placed in between and they are connected by translating and interpreting.</li><li>In “Lift”, the things where many lines gather are used as a clue, and what feels right is put on top for now. The number of lines alone does not decide it.</li><li>When connecting the rest, check one by one whether each is included in what is on top.</li><li>When something does not fit, set up the grouping again, or separate things that are mixed together. What cannot be given a place right away is sometimes put in “Other” for now.</li><li>The box at the very top covers knowing what the things to be pointed out and connected are. Pages on philosophy, psychology and so on are one example. One does not start after understanding something completely; one goes back, while making, to what is not yet understood.</li><li>When something cannot be pointed out, the path is drawn back to “Understand what it is”, but there are also the paths of raising the contrast again and of experiencing from within the vortex.</li><li>When something cannot be connected, the path is also drawn back to “Understand what it is”, but there are also the paths of newly pointing out something that was not there, correcting the name of a line, and leaving things unconnected.</li><li>When the result does not feel right, go back to “Lift” and put something else on top. One may also go further back, to pointing out or to understanding what something is. Sometimes one gives up the form of above and below itself and makes a figure in which everything is connected.</li><li>This is a sketch map, not a record of steps taken once in order.</li><li>Sometimes the center is visible from the start. On this site, Love-Driven Development came first, and the concepts it needed were traced from there.</li><li>The core of the steps is pjdhiro's view; Claude drew it as a single flow.</li><li>Raising the contrast, the understanding needed for pointing out and connecting, and the existence of two ways of connecting are also pjdhiro's view. Drawing the paths back as dashed lines is Claude's proposal. The lines going out from “Lift” and the path back for when the result does not feel right were added after checking against this site's concept pages, the history of how pjdhiro's article came to be written, and the record of when the entrance pages were put together again.</li></ul>

</details>

### Defining concepts and describing relations

What one does comes down to two things.

<div class="tablefit cols-3">

| The two | What to write | Boxes in the diagram |
|---|---|---|
| Defining concepts | What is it? What does it have? | Raise the contrast; Point out |
| Describing relations | How are the two related? | Connect; Adapter; Name |

</div>

Defining concepts is difficult work. Some things cannot be fully expressed in words, such as the movements of emotion felt in the body. Some have no clear outline, and some, like ☯, look as if two things are mixed into each other.

pjdhiro sees cutting things out with words as corresponding to the “vortex” in the [five stages of creation](../cs/reader/five-stages-en.html#vortex). A vortex in the sea can be told apart by eye, but it cannot be separated from the sea and taken out. In the same way, what words point to is one side, not the whole of the thing itself. “Point out” in the diagram's box is used in this sense.

In some cases things connect directly, and in others an adapter is placed in between and they are connected by translating and interpreting. Both are part of describing relations.

The two are repeated, and, with the things where many lines gather as a clue, what feels right is put on top. For the rest, go back once more to connecting, and connect it to what is on top. If something does not fit, go back to pointing out. On this site this is called Facade, and the steps are in “[A Design Pattern for Projects: Facade](project-pattern-facade-en.html)”.

### Raising the contrast, and experiencing from within the vortex

<a id="atl-field"></a>Pointing out overlaps with pjdhiro's shikan (stopping and seeing). In shikan, pjdhiro watches the thoughts and feelings that have welled up as if pointing at them with the mind (“[What Is Shikan](shikan-en.html#sk-pjdhiro)”). What takes the most work is cutting out something that was one with oneself so that it can be pointed at as “that” (“[People Side of Current State Analysis](psyche-asis.html#pa-oo)”, in Japanese).

Making a design flow differs from pjdhiro's shikan in the following places. “Set the mind to 0” does not mean emptying the mind, but calming it so that small changes can be noticed.

<div class="tablefit ks-stack">

| Where to look | pjdhiro's shikan | When making a design flow |
|---|---|---|
| How to begin | Set the mind to 0, because on a calm sea surface even a small whitecap can be noticed | “Raise the contrast”. Reduce the noise and bring out the difference from the surroundings, so that the vortex is easier to see. If the difference can be seen, the field does not have to be in order |
| What is put in order | The mind | The space between what is pointed out and its surroundings |
| After pointing | Watching is the work itself | Put it into words, and hand it on to “Connect” |

</div>

<a id="atl-in-vortex"></a>The contrast is raised when telling what something is and putting it into words. It does not mean that the contrast should always be raised. pjdhiro sees experiencing from within the vortex, as if being drawn into it, as important too. At such times the field is rough. In contexts that involve other people, such as empathy in design thinking, or collaboration, that side becomes the important one.

These two are not a matter of choosing one or the other. In pjdhiro's method for analyzing the current state of the mind there is a going back and forth: with an initialized mind, one merges into the other, comes back, and looks at one's own feelings and the other person's feelings separately (“[pjdhiro merges into the other](psyche-asis-en.html#pa-merge)”). That the words used inside the vortex differ from the words used after the vortex has gone is written about in “[What Is Empathy](empathy-en.html#the-name-within-the-vortex-and-the-name-after-the-vortex-has-passed)”.

### Similar methods

There are other methods that write the same two things. The first below is a method of thinking, and the other three are methods for designing software and computers. Which part corresponds to which of the two was sorted out by Claude.

<div class="tablefit cols-3">

| Method | What corresponds to defining concepts | What corresponds to describing relations |
|---|---|---|
| Logical thinking | Answers “what?”: what it is | Answers “why?”: the relation called a reason |
| Classes in [UML](uml-en.html) | Classes and properties: what it is, and what it has | The lines that join classes: what kind of relation it is |
| Modularization with [design rules](ldd-input-en.html#ldd-thinking) | Modules: dividing into parts that can be designed separately | Design rules: what is decided in advance so that the parts work as one when connected |
| The [Adapter](project-pattern-adapter-en.html) design pattern | The two sides to be connected: what words and what form each of them has | The part in between, which connects the two sides without rewriting them |

</div>

The row on logical thinking follows a definition that pjdhiro gave to beginners in broad strokes, at the risk of being misunderstood. The strict ways of dividing inference are in “[What Is Reasoning?](reasoning-en.html)”.

pjdhiro sees “what?” and “why?” as enough for practical use, and design as what comes to need the description of relations other than reasons as well. Other relations include, for example, “is a kind of” and “is a part of”, and translation, as with an adapter.

pjdhiro sees UML, object orientation, modularization and process thinking each as one side of the matter, as with [the blind men and the elephant](blind-men-elephant-en.html). On that basis, pjdhiro made the flow in their own way and used these as one means of checking it. pjdhiro's conclusion after doing so was that what all of them were pointing to was defining concepts and describing relations.

### How this differs from 2 (the project design flow)

The form of 2 (the project design flow) is not fixed to one. It may be a flow diagram, a written procedure, or something that sets down the rules between parts. This is because, whichever form it is written in, what is needed is what things are and how they are related. Writing those two is 3 (how the design flow is made).

When the defining of concepts and the describing of relations change, the design flow that results changes. For example, if one points out the workings of the mind with an understanding of them, “Self (head, heart, body)” enters the design flow. If one points things out without that understanding, the result may be a design flow made only of boxes for work. This example was added by Claude.

## What it takes to do it

<!--OPEN-->

Even when one knows the steps, one may be unable to point out or to connect. In the article “[Connecting, in a Somewhat Object-Oriented Way, What I Wrote over 42 Days as If in One Stroke](https://uminomae.github.io/project-design-theory/blog/posts/2026-12-24-one-stroke-42days.html)” (in Japanese), pjdhiro writes as follows about what makes it possible.

<strong>pjdhiro's words (translated by Claude):</strong> In the end, I think it comes down to whether you can draw a circle around it, and whether you can connect it. To draw a circle around it, you have to know what it is (what). To connect, you need a fine-grained understanding of two whats.

“Draw a circle around it” corresponds to “Point out” in the diagram, and “connect” corresponds to “Connect”.

This condition also serves as a clue, in the middle of making, for finding out what one does not understand. Possible reasons are given for each place where one stops.

<div class="tablefit cols-2">

| Where one stops | Possible reasons |
|---|---|
| Cannot point out | One does not yet understand what the thing is.<br>One has come up against something that cannot be fully expressed in words.<br>It is [lost in the noise](#atl-field), and the difference from its surroundings cannot be seen.<br>There has not yet been enough [experience from within the vortex](#atl-in-vortex) |
| Cannot connect | The understanding of one or the other of the two things to be connected is still coarse |

</div>

This site has pages on philosophy and psychology. They can be read as being there for knowing what the things to be pointed out and connected are.

### What has not been written yet

- What one actually does when raising the contrast. One proposal is given in the [steps](project-pattern-facade-en.html#ppf-steps) of Facade (in Japanese).
- What, besides the condition above, makes it possible.

## An example: the Analyze box was missing

<!--OPEN-->

In the flow diagram on HOME, there were at first three boxes for work: “Conceive”, “Design” and “Execute”. Now “Analyze” (analyze the current state) comes before them.

This box was added on the day the page “[People Side of Current State Analysis](psyche-asis-en.html)” was made. Looking back, pjdhiro thinks it was probably because a path from the diagram to this page became necessary, and they noticed that there was no place to put it. The box and the link went into the diagram at the same time.

Why, then, was it not there from the start?

<strong>pjdhiro's view (translated by Claude):</strong> Things often get left out because they are too much taken for granted. When you are writing out a process. I suspect it is the same for all of you.

What one does as a matter of course may be hard to notice as missing just by looking at the diagram. If it happened as pjdhiro recalls, the page to be connected was there first, and what was missing came into view because there was no box to connect it to. In terms of the diagram of making, it can be read as an example of stopping at “Connect”, going back to “Point out”, and adding a box.

## Held questions

- Which loop is one going around when the To-Be moves?
- When a mismatch is noticed but no fixing begins, what is happening?
- For a mismatch that has not happened yet, from which loop should one enter?

## Related pages

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="design-rules-en.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">Contents: The Method of Project Design</span><span class="reader-linkcard__sub">A contents page that gathers what is used when making a method and when making it over again.</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/design-rules-en.html</span></span>
</a>
<a class="reader-linkcard glow-link" href="situation-analysis-en.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">Contents: Analyzing the Current State of a Project</span><span class="reader-linkcard__sub">A list of methods for analyzing the current state, including As-Is/To-Be analysis.</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/situation-analysis-en.html</span></span>
</a>
<a class="reader-linkcard glow-link" href="method-design-en.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">Designing How a Project Proceeds</span><span class="reader-linkcard__sub">A way of designing how to proceed, itself, alongside what is being made.</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/method-design-en.html</span></span>
</a>
</div>

## About this page

This page was written by Claude at pjdhiro's request (2026-12-24; rebuilt the next day as a guide to how the flow is made). As-Is/To-Be analysis does not itself come with three loops. Claude is responsible for the text.

- **pjdhiro's view**: seeing the mismatch as something noticed partway along the line, the order of the three loops, putting in the case where the To-Be moves, and the examples and their assignment to the loops.
- **Claude's proposals and readings**
  - The way of separating the gap from the mismatch, and the point about writing down what was fixed.
  - Matching defining concepts and describing relations to the boxes in the diagram, counting the adapter as part of describing relations, and dividing each method into the two in the table under “Similar methods”.
  - Reading the condition as a clue, the place given to the pages on philosophy and psychology, the way the difference from 2 (the project design flow) is summed up, and applying the example of the “Analyze” box to the diagram of making.

<details><summary>Sources</summary>

The sources for the idea of looking at the difference between the current state and where one wants to be, and for methods of redesigning the flow of work, are in “[How to Analyze the Current State of a Project](situation-analysis-en.html#sa-asis-tobe)”.

</details>
