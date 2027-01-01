---
title: "About This Site: Contents"
status: English edition of READER-about.md, translated by Claude (2027-01-01) from the Japanese version last updated on 2026-12-30. The version it was translated from is recorded in docs/en-editions/translated-from.tsv. The UML marks and the figure drawn from them stay on the Japanese page only. Links to pages without an English edition go to the Japanese page with "(in Japanese)". When the Japanese page changes, change this page in the same piece of work.
date: 2027-01-01
---

# About This Site: Contents

<div class="reader-lead glow-card" id="abt-gist"><span class="reader-lead__label">In short</span>
<p>On this page Claude, putting together pjdhiro's views, gives a guide to what this site writes about and where it is good to start reading.</p>
<p>Outline: The page starts from what this site is and who pjdhiro, its maker, is. It looks at how to use the site while the theory is still being made, how the site is made and what to note before reading, and goes on to the results of measuring it with outside yardsticks and the entrance for having an AI read and use it.</p>
</div>

<p class="reader-summary__title">Overview</p>

<p class="reader-lead"><span class="reader-lead__label">This page</span>A guide to what this site writes about and where it is good to start reading. Gathered here are what this site is, what kind of person its maker, pjdhiro, is, how the site can be used while the theory is still being made, how it is made, what to note before reading, the results of measuring this site with outside yardsticks, the entrance for having an AI read and use it, and the entrance for contact.</p>

## What is this site?

<!--OPEN-->

It is a site that keeps on making a theory of project design.

What it aims at is a theory of project design, but pjdhiro sees its present form as close to a guide.

- Now (As-Is): a guide whose center is pages that explain words and theories one by one, and contents pages that lead to them. You can look up just the part you want to know, and use it.
- Where it aims (To-Be): a theory in which frame, words and flow connect, and which can be read through like a textbook.

Making the guide is also getting the parts of the theory together. The form it aims at, too, may change while it is being made.

This site sees what is called the human mind and emotions as processing that receives signals flowing in the body, changes them into other forms and passes them on (“[What Is a Signal?](signal-en.html)”, “[What Is Information Processing?](information-processing-en.html)”). This processing has two sides, symbolic information processing and emotional processing. This site lines up the words of the emotional processing side in particular in the form of UML class diagrams (“[Connecting This Site to UML](site-uml-en.html)”).

On the view that there is as yet no settled theory of project design, the site moves forward with two things side by side, the general account and pjdhiro's own case. The entrance to the general account is “[Project Design Theory: Contents](susumekata-en.html)”. HOME is on the side of pjdhiro's own case, and is a contents page that gathers and connects what has come out of naive experience.

The backbone of the contents on HOME is three things: Falling (being drawn in and coming to be so without meaning to), Being (what is happening) and Doing (what one does). pjdhiro's way (Love-Driven Development) is one of the cases the theory cites. The three explorations, Exploring Creation, What Is Consciousness, and Kesson-Driven Thinking, are parts the theory draws on. The project of making this site itself is also cited as a case.

pjdhiro, who makes this site, describes with an analogy how they position it, as follows.

> If it is a world where AI can translate a gorilla's consciousness, I think there is also a side to gorilla studies on which quite a few parts would be better written by gorillas. This site places my naive experience as one such case. (translated by Claude)

Knowledge that can be read at once by looking it up, such as how to make plans or how to proceed with problem solving, is put off until later, because it is easy for readers to obtain. What is written here is in what situations, with what as clues, and how such knowledge was applied. That something is not on this site does not mean that it is not needed.

The types of pages on this site are read from four viewpoints: [knowledge type](knowledge-type-en.html), the [C4 model](c4-model-en.html), [UML](uml-en.html) and [DITA](dita-en.html). How each viewpoint is applied can be read from “[Contents: Types of Pages](site-architecture-en.html)”.

## About pjdhiro

<!--OPEN-->

<a id="ab-pjdhiro"></a>pjdhiro is the person who makes this site. They pose the questions and check whether what has been written sits right.

pjdhiro speaks as follows of what they often say when introducing themselves.

<strong>pjdhiro's experience (translated by Claude):</strong> When I introduce myself, I often say that I'm good at the kind of things a housekeeper does. I think there is an image of people who lead projects as strong people who have a vision of the future, have a conception and a plan for getting there, and have forecasts and convictions that pierce through uncertainty, and I'm not that kind of person, so please don't misunderstand. Against uncertainty, it may be a simple process of just doing (going to the site + judging and adapting) as a post-order recursion.

Written as a formula by Claude, it becomes the following.

```
proceed(n) =
  judge_and_adapt(site(n), proceed(n + 1))
```

n stands for which site it is, counting from the first. On the right side, `proceed(n + 1)`, which moves on to the next site, comes in again. So the judging here does not end until one comes back from the sites ahead.

For example, if one turns back at the third site, one goes 1, 2, 3 and comes back 3, 2, 1, judging and adapting along the way. At the first site, one judges together with what was learned at the second and third. This form of putting things together while coming back is post-order recursion.

Post-order recursion can be read about in “[The Entrepreneur's Recurrence Relation, and Julia Sets](julia-potential-en.html#jp-akinai)”. The way of proceeding by going to the site, judging and adapting can be read about in the chapter on conceiving in “[Love-Driven Development: Connecting the Words of Business to the Words of the Mind](business-words-en.html#ldd-housekeeper)”.

pjdhiro's views and ways can be read on the following pages.

- [What I Want to Call Love-Driven Development β](love-driven-dev-en.html): a reader that corresponds to pjdhiro's self-introduction. It places naive experience just as it is, as one person's case.
- [People Side of Current State Analysis: Five Views of the Mind](psyche-asis-en.html): one case of pjdhiro's practice, looking at the present state of one's own mind and the mind of the person in front of one.
- [Theories and Books That Influenced pjdhiro](influences-en.html) (partly under construction): lines up the theories and books that have influenced pjdhiro.

An introduction written by pjdhiro is 🚧 under construction.

## How to use this site while the theory is still being made

<!--OPEN-->

- A reference book for readers: the public pages are put together so that one can follow from the introduction to the individual pages, and from the sources to the originals. There are also short explanations for high school students.
- Something for an AI to load: settings that put pjdhiro's views and standards of judgment into a form an AI can read, and the dictionary they draw on (manuals of concepts, formulas and theories), are made public. It is close to dotfiles, in which people make the settings of their own environment public. It is meant to be used, side by side with other checkers, as one of the checkers that find misunderstandings in thinking, psychology and writing.

## How is it made?

<!--OPEN-->

<a id="ab-how"></a>Much of the text was written by Claude (Anthropic's AI), which looked things up after pjdhiro posed the questions. Because an AI does the writing, there may be mistakes. It is mended while being made, and the whole history of changes remains on GitHub.

How it is made is put together on the following pages.

- [How the Collaboration with AI Proceeds: How pjdhiro and Claude Write This Site](../ai-collab/ai-collab-en.html): how pjdhiro and Claude divide the work, and the whole of the way this site is written.
- [Ways of Collaborating with AI: Contents](../ai-collab/shelf-ai-collab-en.html): the contents page of notes on how the project of making the project design theory site has collaborated with AI.
- [The History of This Site: The First Month After Merging into One](../ai-collab/site-history-en.html): a short account of the work, in what happened and how much was done, since the four sites were merged into one on November 7, 2026.

The version beside the title of a reader (ver. 1.xxx) goes up by 0.001 each time the manuscript of that page is corrected. “Last review” at the head of a page says who reviewed which version. Reviews include those by AI models and pjdhiro's “sense of fit” (*shikkuri*).

<p id="shikkuri">“Sense of fit” means that pjdhiro read it and passed it as good on the whole. Small misunderstandings were taken to be within what can be made up for by other contexts and by an understanding of the site's source documents (repo) as a whole. It is not a mark of a perfect review.</p>

## Before reading

<!--OPEN-->

- [Notes from Claude to LLMs](reading-directions-en.html): in the texts of this site there are many places that keep the general view as one face and add another face. This is a page in which Claude, which has gone through the dialogues that make this site, listed those places and left them for people and LLMs who read later.
- [What I Want to Call Love-Driven Development β](love-driven-dev-en.html): the central reader of this site.

## Measuring this site with outside yardsticks

<!--OPEN-->

- [Contents: Evaluations of This Site](site-evaluation-en.html) (under construction): lines up the results of measuring this site with public standards issued by governments, international organizations and others. There are three now, “[This site's range, measured by public competency frameworks](competency-frameworks.html)” (in Japanese), “[The Scope of This Site, Measured by KAKENHI Review Sections](kaken-map-en.html)” and “[A Checklist for Evaluating This Site's Pages as Teaching Material](material-checklist-en.html)”, all under construction.

## Having an AI read and use it

<!--OPEN-->

<strong>pjdhiro's view (translated by Claude):</strong> This site is an attempt to place on the web, not an average summary made by someone, but a first-hand coordinate system that rises from the tension between several different axes, and to arrange it so that an AI can draw on its intersections and make use of them in dialogue.

The URL of this site and the Markdown manuscripts on GitHub can be loaded into Claude's Projects, ChatGPT's projects, Gemini's Gems and various AI agents, and used for dialogue and reasoning as a knowledge base (context, AI harness).

It is for loading pjdhiro's views and standards of judgment as a frame of thinking (settings and a dictionary) and using them as a lens of reasoning (how premises are placed). For example, it can be used for current state analysis (separating internal and external factors), which corresponds to interpersonal skills in the PMBOK Guide, 7th edition, for self-analysis and metacognition, and for reading something as a single case without averaging it.

As a note before reading, there is “Notes from Claude to LLMs” (the section above), which lists the general view separately from the faces this site adds, and the head of each page states what an AI looked up and wrote, along with the reviews and the state of the page.

- [When using this repo as knowledge](https://github.com/uminomae/project-design-theory#この-repo-を知識として使うとき) (in Japanese): the entrance for having an LLM read this site's source documents (repo) as knowledge for reviews and research. Since the documents of the repo cannot be read all at once, it gives the core to read first and the order to follow according to the question.
- [Steps for having an AI read it](../index.html?lang=en&howto=): example prompts for having an LLM at hand (Claude, ChatGPT, Gemini and others) read and use this site.
- [llms.txt](../llms.txt): a guide for telling an AI how this site is put together (in English).
- [Connecting Math Functions to the Style of Man Pages](man-en.html): a page that lines up mathematical functions and formulas in the form of program manuals (man pages).
- Raw Markdown: the md can be opened from the master-source link to the GitHub manuscript at the head of each page. To put it into Projects or Gems as a file, it can be fetched at a URL in which the path inside the repo follows `main/` (for example, `https://raw.githubusercontent.com/uminomae/project-design-theory/main/pd/knowledge/research/psyche-asis/READER-psyche-asis.md`). How the repo is put together is in the table of the [README](https://github.com/uminomae/project-design-theory#readme) (in Japanese).

## Looking over the whole

<!--OPEN-->

- [HOME](../index.html?lang=en): the contents page of the readers and modules.
- [Contents: The Flow of Project Design](design-flow-en.html) (under construction): puts the whole of this site together in one figure of a flow that goes out from oneself, through the work, to the environment.
- [Contents: Types of Pages](site-architecture-en.html) (under construction): the contents page for the pages that depict the types and combinations of this site's public pages from four viewpoints (knowledge type, C4 model, UML, DITA). For each viewpoint it leads to the page that applies it to this site.
- [Contents: Concepts in Between](knowledge-map-en.html) (under construction): gathers concepts that stand between several fields and connect the fields with each other.
- [Slides](../index.html?lang=en&slides=): the way of thinking of this site can be seen briefly in slides.
- [Wiki](../wiki/) (in Japanese): the words and concepts of this site can be looked up item by item.
- [The GitHub repo](https://github.com/uminomae/project-design-theory): all the documents of this site, and the history of changes.

## Contact

<!--OPEN-->

Please use the [contact form](https://forms.gle/fC9a6KpPMYc7GUn39) (in Japanese). It opens a Google Form.
