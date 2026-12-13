# How the Collaboration with AI Proceeds: How pjdhiro and Claude Write This Site

<!--English version of READER-ai-collab.md (Claude's translation, 2026-12-14). When the Japanese version changes, update this in the same task-->

<div class="reader-lead glow-card" id="ac-gist"><span class="reader-lead__label">In short</span>
<p>The readers on this site are written in collaboration between pjdhiro and an AI (Claude). pjdhiro puts questions and requests, and Claude researches and answers. The exchange is repeated, like a dialogue, to move forward.</p>
<p>This page gathers how that collaboration proceeds. Other pages point here.</p>
</div>

<p class="reader-summary__title">Overview</p>

<div class="reader-lead"><span class="reader-lead__label">Question</span>
How do pjdhiro and Claude divide the work of writing the readers on this site?
</div>

<div class="reader-lead"><span class="reader-lead__label">Current answer</span>
pjdhiro puts questions and requests, and Claude researches and answers. The quoted cards are pjdhiro's words, and the rest of the body text is written by Claude. Claude sometimes makes mistakes, but because for now the aim is to let ideas spread out widely, the choice is to gather knowledge that seems related, even with some errors. pjdhiro reviews what Claude wrote, writes down, together with the reasons, the places where the judgments diverged, and puts them into the instructions that Claude reads every time before starting to write.
</div>

<p class="reader-lead"><span class="reader-lead__label">Note</span>This is one case of pjdhiro's practice. The quoted cards are pjdhiro's words, and the other text is written by Claude.</p>

## pjdhiro asks, Claude researches and answers

<a id="ac-how"></a>The readers on this site are written in collaboration between pjdhiro and an AI (Claude). pjdhiro puts questions and requests to Claude, and Claude researches and answers. The exchange is repeated, like a dialogue, to move forward. The quoted cards ("pjdhiro's question", "pjdhiro's view" and so on) are pjdhiro's words, and the rest of the body text is written by Claude.

Claude sometimes makes mistakes. Even so, because for now the aim is to let ideas spread out widely, the choice is to gather knowledge that seems related, even with some errors. So that readers can check, the sources carry links to the originals.

At present, the writing and research are asked of Claude Opus 5.5. Until April 2026, Claude Opus 4.x was used, and pjdhiro felt something off about its Japanese and its reasoning.

## Papers are placed as scaffolding for viewpoints

<a id="ac-papers"></a>The readers on this site cite many papers and studies. While writing the reader on Love-Driven Development, pjdhiro said the following about what they are placed there for.

<strong>pjdhiro's view (translated by Claude):</strong>I refer to various papers, but not for argument; it's more that I prepare them because they might be useful as scaffolding for viewpoints and understanding. Whether Claude is wrong or not, I leave to the reader. It's irresponsible, but rather than being so short of words that it can't be understood at all, I hope to convey even a little of what I am pointing at.

<strong>pjdhiro's view (translated by Claude):</strong>I can't check whether Claude is right. It's too broad. Still, if what Claude writes is 60 percent right, I expect it to work as scaffolding for divergent thinking. At least, I think readers will notice something about their own viewpoint. What subject sees what object is something like a foundation running through this page, and I think there is a certain meaning even in just contributing to that. Because it would be hard to make every understanding in one leap. It took me many years too.

## Collecting the gaps in judgment as an evaluation set

<a id="ac-eval"></a>While making the long readers on this site, pjdhiro is collecting the differences between pjdhiro's judgments and Claude's. It is the work of pjdhiro reviewing what Claude wrote, and writing down, together with the reasons, the places where the judgments diverged. In the language of LLMs, this amounts to collecting an evaluation set (eval) that takes human judgment as the right answer. The judgments written down are put into the instructions that Claude reads every time before starting to write. Rather than retraining the model itself, this changes its behavior through the context it is given to read, which corresponds to in-context learning.

Put another way, it is close to test cases and regression tests in programming. pjdhiro's judgments are written into test cases as the expected output, and what Claude writes is checked against them at each review. Looking at whether an error corrected before is being repeated corresponds to a regression test. Of the repeated errors, those a machine can detect are moved into automatic checks. In pjdhiro's words, while making a long site, one is building something like a quality test for the time of review.

<details><summary>Sources</summary>

Sources: [Brown et al. (2020)](https://arxiv.org/abs/2005.14165) "Language Models are Few-Shot Learners", *Advances in Neural Information Processing Systems* 33 (full text checked against the arXiv version. "In-context learning" is defined as using the text input of a pretrained language model as a form of task specification, §1, p.4. The abstract says that tasks and examples are given purely through text interaction, without gradient updates or fine-tuning).

</details>

## When an AI uses this page

<a id="ac-ai"></a>This page can also be given to an AI to read and use. For example, when you hand readers on this site to Claude or ChatGPT, it can be used to let the AI know first whose words they are and how they were written. This section lists, drawn from the body, what the AI should keep to at that time.

### When to use it

- When you want to know who wrote a reader on this site, and how, before reading it
- When you want to grasp the overall approach before reading the other articles on how to collaborate with AI

### Do not round it into one

- This is one case. Do not read it as a procedure that applies to anyone, or as a recommended method
- The 60 percent is a guide for the stage of spreading ideas out. Do not read it as a standard of correctness for the stage of deciding

### Keep the person's words and the AI's explanation apart

- The "pjdhiro's view:" cards are pjdhiro's own words. The other text is explanation written by Claude

## Related pages

<a id="ac-links"></a>There are pages that cut this way of working out from other viewpoints.

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="ai-kabeuchi-en.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">One Way to Use AI as a Sounding Board: If It Is 60 Percent Right, It Can Scaffold Divergent Thinking</span><span class="reader-linkcard__sub">The 60 percent scaffolding, how papers are placed, cutting back against the originals, and writing down the gaps.</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/ai-kabeuchi-en.html</span></span>
</a>
<a class="reader-linkcard glow-link" href="love-driven-dev-en.html#ldd-collab">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">What I Want to Call Love-Driven Development β: How the collaboration with AI proceeds</span><span class="reader-linkcard__sub">The long reader written with this approach.</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/love-driven-dev-en.html#ldd-collab</span></span>
</a>
</div>

The other articles on how to collaborate with AI are listed on the guide page.

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="shelf-ai-collab-en.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">Ways of Collaborating with AI</span><span class="reader-linkcard__sub">Articles on using AI to research and come to know things, including AI as a sounding board.</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/shelf-ai-collab-en.html</span></span>
</a>
</div>
