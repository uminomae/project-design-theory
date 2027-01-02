# How the Collaboration with AI Proceeds: How pjdhiro and Claude Write This Site

<!--English version of READER-ai-collab.md (Claude's translation, 2026-12-14). When the Japanese version changes, update this in the same task-->

<div class="reader-lead glow-card" id="ac-gist"><span class="reader-lead__label">In short</span>
<p>This page is Claude's summary of pjdhiro's view; it introduces how pjdhiro and Claude go about writing this site, and at the end points to the other notes on AI collaboration.</p>
<p>Question: How do pjdhiro and Claude divide the work of writing the readers on this site?</p>
<p>Answer for now: pjdhiro puts the questions and writes down the judgments that diverged, and Claude researches and writes the answers and the body text.</p>
<p>Outline: The page starts from the exchange of questions and answers, and goes on to placing papers as scaffolding for viewpoints, and to collecting the gaps in judgment as an evaluation set and moving them into instructions read every time and into automatic checks.</p>
</div>

<p class="reader-summary__title">Overview</p>

<div class="reader-lead"><span class="reader-lead__label">Question</span>
How do pjdhiro and Claude divide the work of writing the readers on this site?
</div>

<div class="reader-lead"><span class="reader-lead__label">Current answer</span>
<p>pjdhiro puts questions and requests, and Claude researches and answers. The quoted cards are pjdhiro's words, and the rest of the body text is written by Claude.</p>
<p>Claude sometimes makes mistakes, but because for now the aim is to let ideas spread out widely, the choice is to gather knowledge that seems related, even with some errors.</p>
<p>pjdhiro reviews what Claude wrote, writes down, together with the reasons, the places where the judgments diverged, and puts them into the instructions that Claude reads every time before starting to write.</p>
</div>

<p class="reader-lead"><span class="reader-lead__label">Note</span>This is one case of pjdhiro's practice.</p>

## pjdhiro asks, Claude researches and answers

<!--OPEN-->

<a id="ac-how"></a>pjdhiro puts questions and requests to Claude, and Claude researches and answers. The exchange is repeated, like a dialogue, to move forward. The quoted cards ("pjdhiro's question", "pjdhiro's view" and so on) are pjdhiro's words, and the rest of the body text is written by Claude.

Claude sometimes makes mistakes. Even so, because for now the aim is to let ideas spread out widely, the choice is to gather knowledge that seems related, even with some errors. So that readers can check, the sources carry links to the originals.

The AI model in use, and how it has changed, are in the fold below.

<details><summary>The AI model in use</summary>

At present, the writing and research are asked of Claude Opus 5.5 and 5.6. Until April 2026, Claude Opus 4.x was used, and pjdhiro felt something off about its Japanese and its reasoning.

</details>

## Papers are placed as scaffolding for viewpoints

<!--OPEN-->

<a id="ac-papers"></a>The readers on this site cite many papers and studies. While writing the reader on [Love-Driven Development](../reader/love-driven-dev-en.html), pjdhiro said the following about what they are placed there for.

<strong>pjdhiro's view (translated by Claude):</strong> I refer to various papers, but not to prove a claim; it's more that I prepare them because they might be useful as scaffolding for viewpoints and understanding. Whether Claude is wrong or not, I leave to the reader. It's irresponsible, but rather than being so short of words that it can't be understood at all, I hope to convey even a little of what I am pointing at.

<strong>pjdhiro's view (translated by Claude):</strong> I can't check whether Claude is right. It's too broad. Still, if what Claude writes is 60 percent right, I expect it to work as scaffolding for divergent thinking. At least, I think readers will notice something about their own viewpoint. What subject sees what object is something like a foundation running through this page, and I think there is a certain meaning even in just contributing to that. Because it would be hard to make every understanding in one leap. It took me many years too.

Each paper or AI answer placed this way is one face. Layering several of them is the current way of working out, by trial and error, whether AI can be prompted toward [insight](../reader/insight-en.html).

## Collecting the gaps in judgment as an evaluation set

<!--OPEN-->

<a id="ac-eval"></a>While making the long readers on this site, pjdhiro is collecting the differences between pjdhiro's judgments and Claude's. It is the work of pjdhiro reviewing what Claude wrote, and writing down, together with the reasons, the places where the judgments diverged. In the language of LLMs, this amounts to collecting an evaluation set (eval) that takes human judgment as the right answer.

### Into the instructions read every time: in-context learning

The judgments written down are put into the instructions that Claude reads every time before starting to write. Rather than retraining the model itself, this changes its behavior through the context it is given to read, which corresponds to in-context learning.

<details><summary>Sources</summary>

Sources: [Brown et al. (2020)](https://arxiv.org/abs/2005.14165) "Language Models are Few-Shot Learners", *Advances in Neural Information Processing Systems* 33 (full text checked against the arXiv version. "In-context learning" is defined as using the text input of a pretrained language model as a form of task specification, §1, p.4. The abstract says that tasks and examples are given purely through text interaction, without gradient updates or fine-tuning).

</details>

### Close to test cases and regression tests

In terms of software testing, pjdhiro's judgments are written into test cases as the expected output, and what Claude writes is checked against them at each review. Looking at whether an error corrected before is being repeated corresponds to a regression test. In pjdhiro's words, while making a long site, one is building something like a quality test for the time of review.

### Moved into automatic checks

Of the repeated errors, those a machine can detect are moved into automatic checks.

## When an AI uses this page

<!--OPEN-->

<a id="ac-ai"></a>This page can also be given to an AI to read and use. <a class="info-i" href="#ac-ai-howto" aria-label="About having an AI read this page"></a>

<details id="ac-ai-howto" data-peek hidden><summary>Having an AI read this page</summary>

For example, when you hand readers on this site to Claude or ChatGPT, it can be used to let the AI know first whose words they are and how they were written. What the AI should keep to at that time is drawn from the body and listed in the fold below.

</details>

<details><summary>What the AI should keep to</summary>

#### When to use it

- When you want to know who wrote a reader on this site, and how, before reading it
- When you want to grasp the overall approach before reading the other notes on how to collaborate with AI

#### Do not merge them into one

- This is one case. Do not read it as a procedure that applies to anyone, or as a recommended method
- The 60 percent is a figure for a lower bound, meaning that even with only about that much right, it can be used at the stage of spreading ideas out. Do not read it as a fixed ratio, or as a standard of correctness for the stage of deciding

#### Keep the person's words and the AI's explanation apart

- The "pjdhiro's view:" cards are pjdhiro's own words. The other text is explanation written by Claude

</details>

## Related pages

<!--OPEN-->

<a id="ac-links"></a>There are pages that cut this way of working out from other viewpoints.

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="ai-kabeuchi-en.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">An AI Sounding Board for Research — The Blind Men and the Elephant: Layer One-Sided Theories to See the Whole</span><span class="reader-linkcard__sub">Layering every theory as one side, the 60 percent scaffolding, how papers are placed, cutting back against the originals, and writing down the gaps.</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/ai-collab/ai-kabeuchi-en.html</span></span>
</a>
<a class="reader-linkcard glow-link" href="ai-kabeuchi-self-en.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">An AI Sounding Board for Self-Analysis: Use the AI's Ordinary Reading as a Sample</span><span class="reader-linkcard__sub">One case of using the AI as a reading of the average person: the AI predicts one's way of judging first, and where it misses is written down as the outline of oneself.</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/ai-collab/ai-kabeuchi-self-en.html</span></span>
</a>
<a class="reader-linkcard glow-link" href="../reader/love-trajectory-en.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">A Year of Making the App Called Me Readable</span><span class="reader-linkcard__sub">The path of a year in which what AI had inflated was cut back against the originals and put into plain words.</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/love-trajectory-en.html</span></span>
</a>
</div>

There is also a page that looks at pjdhiro's way as one viewpoint, set beside other people's research.

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="../reader/vibe-to-code-en.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">pjdhiro's Way, Set Beside Vibe to Code</span><span class="reader-linkcard__sub">Looks at pjdhiro's way beside the work of others who put into words, in dialogue with a generative AI, what has not yet become words.</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/vibe-to-code-en.html</span></span>
</a>
</div>

The other notes on how to collaborate with AI are listed on the guide page.

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="shelf-ai-collab-en.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">Ways of Collaborating with AI: Contents</span><span class="reader-linkcard__sub">Notes on how pjdhiro and an AI (Claude) have worked together in the project of building the site for the theory of project design.</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/ai-collab/shelf-ai-collab-en.html</span></span>
</a>
</div>
