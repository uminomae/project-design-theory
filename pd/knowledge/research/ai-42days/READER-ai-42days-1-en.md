---
title: "42 Days of AI Collaboration, the Record: Designing the Way to Design a Project"
status: English edition of READER-ai-42days-1.md, translated by Claude (2027-01-01) from the Japanese version last updated on 2026-12-31. The version it was translated from is recorded in docs/en-editions/translated-from.tsv. The UML marks and the figure drawn from them stay on the Japanese page only. Links to pages without an English edition go to the Japanese page with "(in Japanese)". When the Japanese page changes, change this page in the same piece of work.
date: 2027-01-01
---

# 42 Days of AI Collaboration, the Record: Designing the Way to Design a Project

<div class="reader-lead glow-card" id="ks-gist"><span class="reader-lead__label">In short</span>
<p>On this page Claude gathers pjdhiro's views and presents, period by period, one case in which pjdhiro worked with AI for 42 days to make the very way a project proceeds.</p>
<p>Question: when the method for designing a project is itself made with AI, what takes shape, and in what order?</p>
<p>Answer for now: as what was being made and how it was made were fixed side by side, the design documents, the rules and the diagram of the whole all took shape after the work.</p>
<p>Outline: it starts from the premises set in the half year before, divides the 42 days into six periods and places them on the flow diagram, and goes on to the differences from ordinary design and the parts that have not yet become words of the theory.</p>
</div>

The 42 days of AI collaboration are divided into three notes. The other two are the following.

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="ai-42days-2-en.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">42 Days of AI Collaboration, the Approach: Use AI's Weak Points and Write the Core Yourself</span><span class="reader-linkcard__sub">How comprehension debt was handled, and six ways of turning AI's weak points to use.</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/ai-collab/ai-42days-2-en.html</span></span>
</a>
<a class="reader-linkcard glow-link" href="ai-42days-3-en.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">42 Days of AI Collaboration Against the Design Flow: Testing the Theory on the Trail, and Looking Again from Other Viewpoints</span><span class="reader-linkcard__sub">A test of the theory's claims, and a second look from the flow diagram and from other viewpoints.</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/ai-collab/ai-42days-3-en.html</span></span>
</a>
</div>

<p class="reader-summary__title">Overview</p>

<div class="reader-lead"><span class="reader-lead__label">Question</span>
When the method for designing a project was itself designed with AI over 42 days, what took shape, and in what order?
</div>

<div class="reader-lead"><span class="reader-lead__label">Current answer</span>
<p>What was being made (the pages of the site) and how it was made (the rules and checks for making the pages) were fixed side by side, at the same time.</p>
<p>The design documents, the rules and the diagram of the whole took shape later, alongside the work.</p>
<p>The way of making was divided into parts, namely rules, checks and page types, and has been put together to the point where it can be drawn in UML (a set notation for drawing how a program is put together).</p>
</div>

<p class="reader-lead"><span class="reader-lead__label">Note</span>This is one case from pjdhiro's practice. How things are placed on the flow diagram and how the periods are divided are Claude's reading. The quotation cards are pjdhiro's words; the other sentences are written by Claude.</p>

## The 42 days, and how to read this note

<!--OPEN-->

Project design is the activity of conceiving and designing the form of a project and the very way it proceeds, and of remaking them while proceeding. The introduction page of the site of Project Design Theory (below, the site) places this as its “provisional definition”. “Design” in this note is used in this sense too.

On November 7, 2026, pjdhiro, who writes the site, started a single repository (repo) on GitHub. A repo is a place where files and the history of their changes are kept. The site and its grounds were placed there. For the 42 days from then to December 18, pjdhiro wrote the theory in this repo together with an AI (Claude). pjdhiro puts these 42 days of work as follows.

<strong>pjdhiro's words (translated by Claude):</strong> For 42 days, in “a project to describe how to design the method of designing projects”, I did the work of “designing the method of designing projects”.

This theory has a diagram, “the flow of project design”, that draws how a project proceeds. When the history of changes (the git records) was laid along the flow of this diagram, much of the trail of the work could be read as following it. What was being made (the pages of the site) and how it was made (the rules and checks for making the pages) were being fixed side by side, at the same time.

The design documents were written on the 18th day after the work began, by putting in order the work done up to then. The way of making was divided into parts: rules, checks and page types. Those parts have been put together to the point where they can be drawn in UML (a set notation for drawing how a program is put together). pjdhiro sees the present state as follows.

<strong>pjdhiro's words (translated by Claude):</strong> It is still partway, but I have brought it to a state where I can say I have designed it to some degree.

This note presents how those 42 days were done. Claude writes it on the basis of pjdhiro's words and the repo's records. It starts from the premises set in the half year before and divides the 42 days into six periods. It then follows the order in which the way of making was put together, placing it on the flow diagram. At the end it looks at the differences from ordinary design and at the parts that have not yet become words of the theory (Chapters 7 and 8). How the work with AI was arranged is set apart in the next note, “<a href="ai-42days-2-en.html">Use AI's Weak Points and Write the Core Yourself</a>”. That note lines up six ways in which AI's weak points were turned to use. The test of the theory's claims and the second look from other viewpoints are set apart in the third note, “<a href="ai-42days-3-en.html">Looking Again at the Trail of 42 Days Through the Flow and Other Viewpoints</a>”.

## Where does it fall when seen through the flow?

<!--OPEN-->

“The flow of project design” is a diagram that went up on the site on December 9. It draws a flow that starts from the self, passes through the work, and goes out to the environment. The work is of four kinds: analyzing the current state, envisioning, designing and executing. An arrow goes back from executing to designing. Inside the work, the same flow is nested. This note uses this diagram as a map for looking at the 42 days.

The chapters of the note are placed on the flow diagram.

<figure class="glow-card reader-figure reader-figure--zoom" data-zoom data-zoom-title="The base is “the flow of project design” (copied from the version of 2026-12-18)"><img src="../assets/img/ai-42days-flow-chapters-1-en.svg" alt="The diagram of the flow of project design laid faintly underneath, with short titles of Chapters 0 to 8 of the note placed where they fall" loading="lazy"><figcaption>The base is “the flow of project design” (copied from the version of 2026-12-18; the words on the nesting tag follow the present diagram). The circled numbers are the chapters of the note. The placing is Claude's reading.</figcaption></figure>

The entrance page of the site (HOME) lines up its sections in the order of the flow: naive experience, driving source, what is happening (Being), what is done (Doing), and how it is made. When the dates on which each page first came in are looked up in the git records, the places where writing began also moved in nearly this order, from left to right along the flow. The next table picks out the four stretches of time in which many pages came in. This is a different division from the six periods of the chapters.

<details><summary>Table: the four stretches in which many pages came in</summary>

<table><tr><th>Stretch</th><th>Where writing mainly began</th><th>For example (date it came in)</th></tr>
<tr><td>November 7–23</td><td>The driving source and the self (Love and driving sources, naive experience)</td><td>Love-Driven Development (11-07), the potential of Julia sets (11-20)</td></tr>
<tr><td>November 24–30</td><td>Words of the head and heart (what ability is, numbers and rotation), and words of the work (what conceiving is, what design is, the introduction)</td><td>The 10 pages under what ability is (11-25 to 27), the 10 pages on numbers and rotation (11-25 to 28)</td></tr>
<tr><td>December 6–10</td><td>Ways of Doing (management studies and finance)</td><td>The 4 pages on ways of proceeding (12-06), what a project is and what a plan is (12-07), how to analyze the current state (12-10)</td></tr>
<tr><td>December 13–18</td><td>The way of making (how it is made, and others)</td><td>The notes on AI collaboration (12-13 to 14), seeing the site with UML and C4 (12-16)</td></tr></table>

</details>

These 42 days were written in red onto the flow diagram. What is written in the frame of the self is taken from pjdhiro's words: that they write the core of the theory themselves and leave the periphery to AI. The full words are quoted in the next note, “Use AI's Weak Points and Write the Core Yourself”. The theory's flow diagram itself has no part for AI (Claude).

<figure class="glow-card reader-figure reader-figure--zoom" data-zoom data-zoom-title="The base is “the flow of project design” (copied from the version of 2026-12-18)"><img src="../assets/img/ai-42days-flow-main-en.svg" alt="The diagram of the flow of project design laid faintly underneath, with what falls on it in these 42 days written in red" loading="lazy"><figcaption>The base is “the flow of project design” (copied from the version of 2026-12-18; the words on the nesting tag follow the present diagram). What is written in red is Claude's reading.</figcaption></figure>

## 0. Prehistory: the half year in which the premises were set

<!--OPEN-->

Before the 42 days there was half a year of preparation. In that half year, pjdhiro was setting the premises of the theory. pjdhiro looks back on it as follows.

<strong>pjdhiro's words (translated by Claude):</strong> To describe something systematically, it is hard to write and hard to read unless you proceed deductively. I had to set premises as the starting point.<br>Creation: the creation of existence, in which both the universe and psychological phenomena are born. Of all things.<br>Consciousness: the apparatus that interprets all things. And that signals like trust end up crossing into it.<br>I had to define these premises of matter and mind. In spring the models were weak, tokens were short, and there was a limit.<br>And then for half a year, just as I had drawn the structure of creation with the image of quantum theory, I defined LOVE with the image of the theory of relativity. With this driving source as the premise, the footing was in place, so I think I went ahead deductively all at once.

The traces of the three premises in the quotation (creation, consciousness, Love) remain on the following pages of the site.

<table><tr><th>Premise</th><th>Trace on the site</th></tr><tr><td>Creation (the side of matter)</td><td>“<a href="https://uminomae.github.io/project-design-theory/cs/reader/research-history.html" hreflang="ja">How the Research on the Five Stages of Creation Came About</a>” (in Japanese) writes that quantum fields lie at the origin of the idea of the five stages</td></tr><tr><td>Consciousness (the side of mind)</td><td>“<a href="https://uminomae.github.io/project-design-theory/as/">What Is Consciousness</a>” writes that people cut out the world with signals of survival and trust. The Love-Driven Development reader calls the mind an interpreting apparatus</td></tr><tr><td>Love (the driving source)</td><td>“<a href="../reader/love-driven-dev-en.html">Love-Driven Development</a>” sets what pjdhiro wants to call Love beside gravity, and draws it with the curving of spacetime in general relativity and the picture of a gravity well</td></tr></table>

The survey of 30 fields in Exploring Creation was first done widely by AI. The dates of the records gather in February to April 2026. Because the reports had been written without reading the original sources, they were checked again one by one against the originals from November.

## 1. November 7: starting by merging four sites into one

<!--OPEN-->

Until then there were four separate sites: Project Design Theory, Exploring Creation, What Is Consciousness, and Kesson-Driven Thinking. On November 7, pjdhiro merged the four into one repo. The policy was not to remake them from nothing but to copy their present state and update it.

On the same day, a plan for the making and two ledgers were put in place. The ledger of ways of seeing is where the standards of judgment are written down, so that AI can judge in the same way as pjdhiro. The ledger of error types is where the errors AI repeats are written down, divided into types. A mechanism for checking the content before publication also came in on the same day.

Effectuation is a theory put together from research on how expert entrepreneurs decide, and it has five principles. The form of starting from the four sites at hand can be read by applying the principle of the “bird in hand”, which starts from the means one has at hand. Keeping the repos of the original four sites private instead of deleting them is close in form to “affordable loss”, which does not stake more than one can afford to lose.

<figure class="glow-card reader-figure reader-figure--zoom" data-zoom data-zoom-title="Parts up to period 1"><img src="../assets/img/ai-42days-flow-p1-en.svg" alt="Diagram of the parts of the way of making. The parts that had come in by period 1 are drawn dark, and the parts that came in during this period are shown with a red frame" loading="lazy"><figcaption>Parts up to period 1. The red frames are the parts that came in during this period (pjdhiro, Claude, the rules, the plan and specifications, the checks). The faint parts do not exist yet. The sorting is Claude's proposal.</figcaption></figure>

What was put in place on the first day was, on the side of what is made, the four sites, and, on the side of how it is made, the plan, the two ledgers and the check before publication.

## 2. From November 7: writing Love-Driven Development

<!--OPEN-->

The central reader is “What I Want to Call Love-Driven Development”, whose name has already appeared (below, Love-Driven Development). It puts pjdhiro's way of doing things together as a way of seeing that looks from what one is moved by (the driving source). On November 7–8, the entrances of the other sites were fitted to the line of this reader, and the reader was rebuilt in the form of questions and answers.

This reader was changed 619 times in the 42 days. Of these, 355 changes gather in the 15 days of November 9–23. In terms of the flow, this is “executing”: writing Love, the driving source.

On November 17–18, another AI (Fable) was asked to review the reader part by part, and what was learned was added to the ledgers. In terms of the flow, this is “feedback / improvement”, which goes back from executing to designing.

pjdhiro looks back as follows on what was written in the Love-Driven Development reader.

<strong>pjdhiro's words (translated by Claude):</strong> First, in describing my way of doing things, I wrote something like the specification of the world. In Love-Driven Development. Matter, mind and so on.<br>I had to define the various words and concepts tied to it, like a library.

When the headings of <a href="../reader/love-driven-dev-en.html">the reader</a> are divided by what they describe, they come out as follows.

<table><tr><th>What is described</th><th>Headings of the reader (a selection)</th></tr><tr><td>The side of matter</td><td>What shape does creation take? / What comes into view when Love is laid over gravity? / How far does it resemble physics in structure?</td></tr><tr><td>The side of mind</td><td>People cut out the world with signals of survival and trust / Signals well up from inside the body / What is the unconscious? / The mind has mechanisms to protect itself / What looks threatening changes with the stage of development</td></tr><tr><td>The driving source</td><td>What I want to call Love / That is the driving source of projects</td></tr><tr><td>The way of doing things</td><td>What does development point to? / Where does design come in? / What changes when the input is arranged? / How does one train it, how does one practice?</td></tr></table>

The definitions of words and concepts became concept pages, one page each. A concept page is a page that defines a single word, under a title of the form “What Is …?”. The pages of the site have types whose names are taken from the parts of a program (Chapter 5 looks at them). The type of a page that defines a word is “library”. Of the 78 pages that appear in the diagram of the site seen in Chapter 6, 53 are libraries. They break down as follows.

<table><tr><th>Type of library</th><th>What it defines</th><th>Pages</th></tr><tr><td>Standard library</td><td>Words that are also used elsewhere, as defined on this site</td><td>36</td></tr><tr><td>Self-made library</td><td>pjdhiro's words</td><td>8</td></tr><tr><td>External library</td><td>Theories from outside</td><td>9</td></tr></table>

The name of the type “library” first appears in the records on December 16. But of the 36 standard library pages, 25 had been born before that: 14 of them on November 7–23, when Love-Driven Development was being written, and 11 between November 24 and December 6.

For the definitions, it was not enough to decide what words mean. pjdhiro continues as follows.

<strong>pjdhiro's words (translated by Claude):</strong> To clear up misunderstandings of words and concepts, I also had to explain things that are not only symbol processing by the brain, such as how things are taken at each developmental stage, and that knowledge flows through trust.

The pages that give those explanations were born scattered over the whole 42 days.

<details><summary>Table: the days on which the pages that clear up misunderstandings were born</summary>

<table><tr><th>Date</th><th>Page or section</th></tr><tr><td>11-07</td><td><a href="../reader/developmental-stages-en.html">What Are Developmental Stages?</a> (from the earlier repo)</td></tr><tr><td>11-09</td><td>The section “What looks threatening changes with the stage of development” in Love-Driven Development</td></tr><tr><td>11-22</td><td><a href="../reader/stages-defense-en.html">Reading Ego Development Stages and Defense Mechanisms Through the Image of the Sea</a> and <a href="../reader/metacognition.html" hreflang="ja">What Is Metacognition</a> (in Japanese)</td></tr><tr><td>12-02</td><td><a href="../reader/mind-state-words.html" hreflang="ja">How Words Are Misread by State of Mind</a> (in Japanese)</td></tr><tr><td>12-08</td><td><a href="../reader/knowledge-trust-en.html">What Is Trust in Knowledge?</a> and <a href="../reader/cognitive-surrender.html" hreflang="ja">What Is Cognitive Surrender?</a> (in Japanese)</td></tr><tr><td>12-11</td><td><a href="../reader/trust.html" hreflang="ja">What Is Trust</a> (in Japanese)</td></tr><tr><td>12-13</td><td><a href="../reader/business-words-en.html">Love-Driven Development: Where Are the Words of Business Misunderstood?</a></td></tr><tr><td>12-17</td><td>The section on how this way of doing things is read at each stage, in Love-Driven Development</td></tr><tr><td>12-18</td><td><a href="../reader/intrinsic-motivation-misreadings.html" hreflang="ja">Misreadings of Intrinsic Motivation, Read Through the Drive of Lack</a> (in Japanese)</td></tr></table>

</details>

<figure class="glow-card reader-figure reader-figure--zoom" data-zoom data-zoom-title="Parts up to period 2"><img src="../assets/img/ai-42days-flow-p2-en.svg" alt="Diagram of the parts of the way of making. The parts that had come in by period 2 are drawn dark, and the parts that came in during this period are shown with a red frame" loading="lazy"><figcaption>Parts up to period 2. The red frame is the part that came in during this period (pages). The faint parts do not exist yet. The sorting is Claude's proposal.</figcaption></figure>

From the writing of Love-Driven Development, the foundation of what is made began to form: the central reader, and the definitions of the words used in it.

## 3. November 24–29: putting the design into words

<!--OPEN-->

On November 24, the 18th day, the design specification of the whole repo and the specification of the Love-Driven Development part were written. In both, the author field reads “Claude (putting the dialogue with pjdhiro in order)”.

On November 28–29, the concept pages on what conceiving is and what design is were written, along with the “provisional definition” of the introduction. It can be read that the words used for designing were being defined while designing. On November 29, a line on the nested form also came into the ledger of ways of seeing: one conceives, designs and executes the way of conceiving, and gives feedback to that way of doing things too.

In the same week, words on the side of the head and heart also came in as bundles. Of the 15 pages under what ability is, 10 came in on November 25–27, and of the 13 pages on numbers and rotation, 10 came in on November 25–28. On HOME, abilities are lined up in the section “What is done - Doing”, and numbers and rotation in the section “What is happening - Being”.

<figure class="glow-card reader-figure reader-figure--zoom" data-zoom data-zoom-title="Parts up to period 3"><img src="../assets/img/ai-42days-flow-p3-en.svg" alt="Diagram of the parts of the way of making. The parts that had come in by period 3 are drawn dark, and the parts that came in during this period are shown with a red frame" loading="lazy"><figcaption>Parts up to period 3. The red frame is the part that came in during this period (definitions of concepts). The faint parts do not exist yet. The sorting is Claude's proposal.</figcaption></figure>

In the last week of November, the design documents and the pages for the words used in design were written. Both were written after the work had begun.

## 4. December 1–8: holding it up to the light again, and writing the way of doing things

<!--OPEN-->

On December 2–4, the work was held up to the light again with outside eyes. ChatGPT (GPT-6.2 Astra) was asked to review the pages in order from the oldest, and its comments were checked against the original sources before anything was fixed. Like Fable's review in Chapter 2, this falls under “feedback / improvement”.

On December 6–8, the pages on ways of proceeding, which are lined up under “Management studies and finance” on HOME, came in. On the 6th, the 4 pages on designing how a project proceeds came in. On the 7th came what a project is and what a plan is, and on the 8th what debt is, what trust in knowledge is, and what cognitive surrender is. The page “<a href="../reader/method-design-en.html">Designing How a Project Proceeds</a>” writes that it includes in design both choosing a way of proceeding and fixing it while proceeding.

On December 7, the format of concept pages was decided. By December 18 there were 100 commits (records in git of one round of changes each) with “concept page” in the title.

The rule in which the format is written was also changed 16 times in the 12 days up to December 18. It was a back and forth: fixing the format while writing, then writing again in the fixed format.

<figure class="glow-card reader-figure reader-figure--zoom" data-zoom data-zoom-title="Parts up to period 4"><img src="../assets/img/ai-42days-flow-p4-en.svg" alt="Diagram of the parts of the way of making. The parts that had come in by period 4 are drawn dark, and the parts that came in during this period are shown with a red frame" loading="lazy"><figcaption>Parts up to period 4. No new parts came in during this period; the content of the pages grew. The faint parts do not exist yet. The sorting is Claude's proposal.</figcaption></figure>

While the work was being held up to the light with outside eyes, the words for writing how to proceed and the format of concept pages look to have begun to come together in this period.

## 5. December 9–17: turning it into diagrams

<!--OPEN-->

On December 9, the diagram “the flow of project design”, seen at the beginning, was drawn.

The next day, December 10, the page “<a href="../reader/situation-analysis.html" hreflang="ja">How to Analyze the Current State of a Project</a>” (in Japanese) was rewritten in the words of the diagram. Looking at the present state (As-Is) was matched to “analyzing the current state”, drawing the state one aims for (To-Be) to “envisioning”, and closing the gap to “designing”.

In the 4 days of December 10–13, the page “<a href="../reader/psyche-asis-en.html">People Side of Current State Analysis</a>” was changed 238 times. In terms of the flow diagram, this page falls where one “analyzes the current state” of the heart side of “the self”. This page is also a continuation of the words quoted in Chapter 2, “I also had to explain things that are not only symbol processing by the brain”. pjdhiro speaks of it as follows.

<strong>pjdhiro's words (translated by Claude):</strong> For that, I described my way of doing things, something like Love-Driven communication, in the form of an analysis of the current state of the mind. The cognitive and psychological side of information processing in Love-Driven Development.

The page itself has a trace of this. It writes that it sees this method as Love-Driven communication. It also writes that thinking runs on top of signals of body and mind that have been processed first. It compares this to the layers of a communication network and places thinking in the topmost layer.

On the side of the heart, there was also something that had gone unwritten. In the blog post of December 13, “<a href="https://uminomae.github.io/project-design-theory/blog/posts/2026-12-13-psyche-asis.html" hreflang="ja">I Have Put Together the Current State Analysis of the Mind (in My Case)</a>” (in Japanese), pjdhiro writes that they had wanted to tell people that debugging the mind matters, but had not been able to say it. This was because they felt that, in an information society, the psychological safety for talking about the emotional processing that bears on intelligence seemed low. The post goes on to say that, since AI now answers such things, they also thought, “maybe it's fine by now”.

On December 14–17, the pages themselves were given types. The types are compared to the parts of a program. For example, the type of a concept page is the “library” seen in Chapter 2. In a UML diagram, one concept page is drawn as one class (a mold for things). A page that writes a procedure (its type name on the site is “method”) corresponds to an operation of a class.

On each page, marks were placed that say which class or operation it corresponds to in UML. From those marks, how the site is put together was drawn as diagrams on the pages “Connecting This Site to UML” and “Connecting This Site to the C4 Model”. C4 is a way of drawing diagrams that draws a system in order from the largest parts.

In the git records, the word UML first appears on December 14. But pjdhiro had been writing their own way of doing things in the words of programming before that. The first version of the Love-Driven Development reader (November 7) writes that pjdhiro compares the work of the year up to then to refactoring an app called me. As names were given, functions were cut apart and made into modules, the structure became clear. The same version also writes that pjdhiro compares Love-Driven Development to test code.

On November 26, a line came into the ledger of ways of seeing saying that Doing and Being are less a classification than an xy plane (being and action). On December 9, a line came in saying that Being and Doing are something like the variables (state) and functions (input, output, processing) of a class. That was 8 days before December 17, when the UML marks and their check came in.

<figure class="glow-card reader-figure reader-figure--zoom" data-zoom data-zoom-title="Parts up to period 5"><img src="../assets/img/ai-42days-flow-p5-en.svg" alt="Diagram of the parts of the way of making. The parts that had come in by period 5 are drawn dark, and the parts that came in during this period are shown with a red frame" loading="lazy"><figcaption>Parts up to period 5. The red frames are the parts that came in during this period (page types and marks, the flow diagram). The faint parts do not exist yet. The sorting is Claude's proposal.</figcaption></figure>

In this period, the flow of the theory became the flow diagram, and how the site is put together became diagrams in UML and C4.

## 6. December 15–18: fixing the way of making, and layering the whole

<!--OPEN-->

On December 15, a plan was written for reviewing the rules themselves. The next day, the 16th, a “core” to be read every time was cut out of the ledger of ways of seeing, which had been changed 769 times during the 42 days. The core also writes how errors are to be handled. When an error of the same type happens more than three times, it is not left at fixing the wording; the checking mechanism or the order of the work is changed.

Among the commits of December 15–18, those that brought the marks or format of many pages into line all at once increased. Placed on the flow, it can be read that the weight moved from “executing”, which is writing, to “nesting” (where the flow fixes the flow), which is making the format and the checking mechanisms.

On December 17, a chapter for tools and a table listing them were added to the page “<a href="../reader/management-drivers-en.html">How Far Do the Ideas of Management Studies Work?</a>”. On the 18th they were taken out and the page was put back to its earlier form. This page writes that when one way of thinking is treated as the right answer that works in every situation, misreadings arise in the situations where it does not work. Taking out the chapter for tools can also be read as a change in line with this view.

After the analysis of the current state of the mind had been written, pjdhiro tried whether it could be written in UML.

<strong>pjdhiro's words (translated by Claude):</strong> Since I had been able to do that, I tried whether I could describe in UML Love-Driven Development, as a general theory that also includes adapting to the environment, and, within it, the information-processing system as signal processing, which is the communication part and also includes emotional processing.

The records of that attempt, titled “Can This Site Be Written as a Collection of Classes?”, keep three attempts made on December 17. The material of the first attempt was “<a href="../reader/emotional-processing-en.html">What Is Emotional Processing?</a>” and “People Side of Current State Analysis”. It draws a line (generalization) that makes emotional processing a kind of information processing.

What could be written went as far as the names of classes, generalization, the names of properties, the names of operations, and the form of what they return. Three things that could not be written also remain in the records.

<ul><li>The five views of the People Side of Current State Analysis are not steps called in order; they are used on top of one another</li><li>The same thing appears both as a property and as a procedure, as with shikan (stilling the mind and seeing things as they are)</li><li>What is returned is not one value but three, a question, a hypothesis and one step, and these are not folded into one</li></ul>

The next day, December 18, research began for “<a href="../reader/witness-and-code.html" hreflang="ja">Connecting the Self to the Language of Computer Science</a>” (in Japanese).

Here we look back over the whole 42 days. The readers of the site and the translations of original texts grew from 13 on November 7 to 198 on December 17.

The mechanisms of the way of making also grew one by one. In the table, “the day 80% was done” is the day of the change that made up 80% of all the changes to that mechanism in the 42 days. From December 9 on, the next mechanism is born around the time the changes to the one before reach 80%.

<table><tr><th>Mechanism</th><th>Day it was born</th><th>Day 80% of the changes were done</th></tr><tr><td>The part that builds the flow diagram (a part for drawing)</td><td>12-09</td><td>12-10</td></tr><tr><td>Scripts that draw figures, and the rule for figures</td><td>12-12</td><td>12-13 to 15</td></tr><tr><td>The check of page types</td><td>12-15</td><td>12-18</td></tr><tr><td>The UML marks, and their check</td><td>12-17</td><td>12-18</td></tr></table>

The same form is there in November. The notebook in which pjdhiro wrote down places that caught them while reading had its last changes on November 16, and the next day it moved to a notebook of the next form.

On the side of the pages too, the peak in the number of changes moves from one page to another. The peaks moved in the following order.

<details><summary>Table: the order in which the peak of changes moved</summary>

<table><tr><th>Page with the peak of changes</th><th>Dates</th></tr><tr><td>The Love-Driven Development reader</td><td>November 9–17</td></tr><tr><td>Julia sets</td><td>November 20–23</td></tr><tr><td>Comprehension debt, and the introduction</td><td>December 3–9</td></tr><tr><td>People Side of Current State Analysis</td><td>December 10–13</td></tr></table>

</details>

A cycle of making something small and fixing it looks to be repeated both in the mechanisms and in the pages. It is close in form to the iteration in short cycles spoken of in agile development.

On December 18, the marks placed on each page were gathered by machine and layered into one diagram. From 78 pages, 53 concepts (the 53 libraries seen in Chapter 2) and 471 lines were gathered.

<figure class="glow-card reader-figure reader-figure--zoom" data-zoom data-zoom-title="Parts up to period 6"><img src="../assets/img/ai-42days-flow-p6-en.svg" alt="Diagram of the parts of the way of making. The parts that had come in by period 6 are drawn dark, and the parts that came in during this period are shown with a red frame" loading="lazy"><figcaption>Parts up to period 6. The red frame is the part that came in during this period (the layered diagram). The faint parts do not exist yet. The sorting is Claude's proposal.</figcaption></figure>

The parts that were in place on the 42nd day were layered onto the flow diagram.

<figure class="glow-card reader-figure reader-figure--zoom" data-zoom data-zoom-title="The base is “the flow of project design” (copied from the version of 2026-12-18)"><img src="../assets/img/ai-42days-flow-parts-en.svg" alt="The diagram of the flow of project design laid faintly underneath, with the parts of the way of making placed beside the work they correspond to" loading="lazy"><figcaption>The base is “the flow of project design” (copied from the version of 2026-12-18; the words on the nesting tag follow the present diagram). Where the parts are placed is Claude's reading. Claude «AI» is a part that is not in the flow diagram, so it was placed beside Execute.</figcaption></figure>

On the 42nd day, the parts of the way of making were layered into one diagram.

## 7. Where was it different from ordinary design?

<!--OPEN-->

On hearing “design”, what comes to Claude's mind first is how software is made. The requirements are decided, the design document is written, it is implemented, and it is tested. The design document comes before the implementation, and the rules are settled before the work.

The trail of these 42 days was different from that form. The design specification was written on the 18th day. The ledger of ways of seeing was changed 769 times. There are 5,007 commits, not counting the records that only join branches (merges). Of these, 1,721 fix what is made and how it is made at the same time, in one change. The diagram of the whole was built on the 42nd day from the marks on the parts. The design documents, the rules and the diagram of the whole all took shape later, alongside the work.

## 8. Parts that have not yet become words of the theory

<!--OPEN-->

The diagram of parts in Chapter 6 has parts that have not yet become words of the theory. Besides the AI part, the division of roles in which AI writes and a person judges is also written only in the rules. The same goes for the line in the rules that gathers errors into types and, when they are repeated (more than three times), turns them into checks. Raising the way of making of these 42 days into words of the theory may be the next round.

In the 42 days of work, the design documents, the rules and the diagram of the whole took shape later, alongside the work. The way of making was divided into parts and has been put together to the point where it can be drawn in UML.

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

#### Do not fold it into one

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
<a class="reader-linkcard glow-link" href="ai-42days-2-en.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">42 Days of AI Collaboration, the Approach: Use AI's Weak Points and Write the Core Yourself</span><span class="reader-linkcard__sub">How comprehension debt was handled, and six ways of turning AI's weak points to use.</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/ai-collab/ai-42days-2-en.html</span></span>
</a>
<a class="reader-linkcard glow-link" href="ai-42days-3-en.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">42 Days of AI Collaboration Against the Design Flow: Testing the Theory on the Trail, and Looking Again from Other Viewpoints</span><span class="reader-linkcard__sub">A test of the theory's claims, and a second look from the flow diagram and from other viewpoints.</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/ai-collab/ai-42days-3-en.html</span></span>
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

These are the pages and records of the site that this page draws on. The numbers were counted from the repo's git records and from its rules and ledgers. The records in the repo are in Japanese.

- [Project Design Theory: Contents](../reader/susumekata-en.html)
- [The Flow of Project Design: a flow from the self, through the work, out to the environment](../reader/design-flow.html) (in Japanese)
- [What I Want to Call Love-Driven Development β](../reader/love-driven-dev-en.html)
- [What Is a Knowledge Type?](../reader/knowledge-type.html) (in Japanese)
- [Connecting This Site to UML](../reader/site-uml.html) (in Japanese)
- [Connecting This Site to the C4 Model](../reader/site-c4.html) (in Japanese)
- [The History of This Site: The First Month After Merging into One](site-history-en.html)
- [The History of This Site: From December 7](site-history-2-en.html)
- [What Are Developmental Stages?](../reader/developmental-stages-en.html)
- [Reading Ego Development Stages and Defense Mechanisms Through the Image of the Sea](../reader/stages-defense-en.html)
- [What Is Metacognition](../reader/metacognition.html) (in Japanese)
- [How Words Are Misread by State of Mind](../reader/mind-state-words.html) (in Japanese)
- [What Is Trust in Knowledge?](../reader/knowledge-trust-en.html)
- [What Is Cognitive Surrender?](../reader/cognitive-surrender.html) (in Japanese)
- [What Is Trust](../reader/trust.html) (in Japanese)
- [Love-Driven Development: Where Are the Words of Business Misunderstood?](../reader/business-words-en.html)
- [Misreadings of Intrinsic Motivation, Read Through the Drive of Lack](../reader/intrinsic-motivation-misreadings.html) (in Japanese)
- [Designing How a Project Proceeds](../reader/method-design-en.html)
- [How to Analyze the Current State of a Project](../reader/situation-analysis.html) (in Japanese)
- [People Side of Current State Analysis: Five Views of the Mind (one case from pjdhiro's practice)](../reader/psyche-asis-en.html)
- [How Far Do the Ideas of Management Studies Work?](../reader/management-drivers-en.html)
- [What Is Emotional Processing?](../reader/emotional-processing-en.html)
- [Connecting the Self to the Language of Computer Science](../reader/witness-and-code.html) (in Japanese)
- [What Is Design?](../reader/design.html) (in Japanese)
- [The Fine-Grained Knowledge It Takes to Put Effectuation into Practice](../reader/psyche-effectuation-en.html)
- [The repo of Project Design Theory (git records, rules, ledgers)](https://github.com/uminomae/project-design-theory)
