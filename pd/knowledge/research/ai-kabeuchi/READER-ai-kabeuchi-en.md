# One Way to Use AI as a Sounding Board: If It Is 60 Percent Right, It Can Scaffold Divergent Thinking

<!--English edition of READER-ai-kabeuchi.md, translated by Claude (2026-12-13). The quoted cards reuse the English already published on love-driven-dev-en.html where it exists; the others are translated by Claude and marked so.-->

<div class="reader-lead glow-card" id="kb-gist"><span class="reader-lead__label">In short</span>
<p>You throw a question at an AI and widen your thinking from what comes back. In Japanese this is called AI kabeuchi, hitting a ball against a wall. This page is one example of using it to research and to come to know things, cut out from how pjdhiro has been building this site.</p>
<p>At its core is a stance: do not ask the AI's answers to be right in full. If they are 60 percent right, they can serve as scaffolding for widening your thinking.</p>
<p>If you were looking for how to use an AI sounding board for self-analysis, see the other note, "<a href="ai-kabeuchi-self-en.html">One Way to Use an AI Sounding Board for Self-Analysis: Putting into Words, with AI, a Way of Working Only I Could Read</a>".</p>
</div>

<p class="reader-summary__title">Overview</p>

<div class="reader-lead"><span class="reader-lead__label">Question</span>
When you cannot check whether an AI's answers are right, how can you use an AI sounding board to research and to come to know things?
</div>

<div class="reader-lead"><span class="reader-lead__label">Current answer</span>
<p>pjdhiro expects that if what Claude writes is 60 percent right, it works as scaffolding for divergent thinking.</p>
<p>Even with some errors, knowledge that seems related is gathered widely, and papers are placed not as argument but as scaffolding for viewpoints.</p>
<p>For what misses, the sources carry links to the originals so readers can check too, frameworks with no grounding in the originals are cut, and gaps in judgment are written down and put into the instructions Claude reads every time.</p>
<p>A gap is not only something to erase; it can also be a cue to look again at one's own words.</p>
</div>

<p class="reader-lead"><span class="reader-lead__label">Note</span>This is one case from pjdhiro's practice. The quoted cards are pjdhiro's words, and the rest is written by Claude. The page is built only from what is in this site's manuscripts and rules, and from the sources cited there.</p>

## What this page calls an AI sounding board

<!--OPEN-->

<a id="kb-what"></a>On this page, an AI sounding board means throwing a question at an AI, taking what comes back, and throwing the next question, so that the back-and-forth lets you check and widen your own thinking.

Many of the readers on this site are written in that very form. How they are written is in the fold below.

<details><summary>How this site is written</summary>

pjdhiro puts questions and requests to Claude (Anthropic's AI), and Claude researches and answers. The exchange is repeated, like a dialogue, to move forward ("[How the collaboration with AI proceeds](ai-collab-en.html)").

</details>

The use is less in polishing text than in researching and coming to know things. To build a theory of project design, this site has gathered theories from psychology, management, physics and elsewhere. That way of gathering is itself a sounding board with AI.

## If it is 60 percent right, it can be scaffolding

<!--OPEN-->

<a id="kb-sixty"></a>Once the range of research grows wide, what Claude writes can no longer be checked one item at a time. Why keep having Claude research anyway? pjdhiro writes this about Claude's correctness.

<strong>pjdhiro's view (translated by Claude):</strong>I can't check whether Claude is right. It's too broad. Still, if what Claude writes is 60 percent right, I expect it to work as scaffolding for divergent thinking. At least, I think readers will notice something about their own viewpoint. What subject sees what object is something like a foundation running through this page, and I think there is a certain meaning even in just contributing to that. Because it would be hard to make every understanding in one leap. It took me many years too.

("[How the collaboration with AI proceeds](ai-collab-en.html)")

What is sought here is less the right answer itself than clues for where to widen one's thinking.

## Papers as scaffolding for viewpoints, not as argument

<!--OPEN-->

<a id="kb-papers"></a>A sounding board with AI brings back many related papers and studies. This site's readers cite a great many of them. pjdhiro says this about what they are placed there for.

<strong>pjdhiro's view (translated by Claude):</strong>I refer to various papers, but not for argument; it's more that I prepare them because they might be useful as scaffolding for viewpoints and understanding. Whether Claude is wrong or not, I leave to the reader. It's irresponsible, but rather than being so short of words that it can't be understood at all, I hope to convey even a little of what I am pointing at.

("[How the collaboration with AI proceeds](ai-collab-en.html)")

So that this can be left to the reader, the sources carry links to the originals, so that the AI's answer can be followed to the original and checked.

## What to do with the 40 percent that misses

<!--OPEN-->

<a id="kb-miss"></a>

### Cut back against the originals

<a id="kb-cut"></a>What an AI writes is checked against whether it is in the original sources and whether you can understand it yourself, and what has no grounding is removed.

In the language of LLMs, a framework with no grounding in the originals is a plausible but unsupported output, what is called a hallucination. This is the work of checking it against an outside source of information, the cited sources. In information-processing terms, it is close to input validation: matching imported data against the master ledger and discarding records the ledger does not have.

On this site too, there is a case of removing frameworks with plausible names.

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="love-trajectory.html#lt-cut" hreflang="ja">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">A Year of Making the App Called Me Readable: cutting back what AI had inflated against the originals (in Japanese)</span><span class="reader-linkcard__sub">How frameworks such as "five pillars" and "a four-layer model" were checked against the originals and removed.</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/love-trajectory.html#lt-cut</span></span>
</a>
</div>

The current rules for research are in this site's "[How to research and check against the originals](https://github.com/uminomae/project-design-theory/blob/main/docs/rules/sources.md)" (in Japanese).

### Write down the gaps and put them into the instructions read every time

<a id="kb-eval"></a>pjdhiro reviews what Claude wrote and writes down, together with the reasons, the places where pjdhiro's judgment and Claude's diverged. The judgments written down are put into the instructions that Claude reads every time before starting to write ("[How the collaboration with AI proceeds](ai-collab-en.html)").

In the language of LLMs, this amounts to collecting an evaluation set (eval) that takes human judgment as the right answer, and changing behavior through the context given to read. The details are in the evaluation-set section of "[How the collaboration with AI proceeds](ai-collab-en.html#ac-eval)".

This site's repository is public, so the actual instructions can be read (in Japanese).

- [CLAUDE.md](https://github.com/uminomae/project-design-theory/blob/main/CLAUDE.md): the instructions Claude reads first. They set what to read for each kind of work.
- [pjdhiro's views and ways of judging](https://github.com/uminomae/project-design-theory/blob/main/docs/rules/stance.md): the judgments written down that can be generalized as views.
- [Error types Claude repeats](https://github.com/uminomae/project-design-theory/blob/main/docs/rules/corrections.md): repeated gaps, sorted into types.

The rule is that each line holds only a date and one line generalizing the view or rule that was decided, not the original wording of what was said.

### Move repeated errors into automatic checks

<a id="kb-check"></a>Of the repeated errors, those a machine can detect are moved into automatic checks ("[How the collaboration with AI proceeds](ai-collab-en.html)"). For example, there is a check that a card with pjdhiro's words is not placed without a sentence saying why those words came up ([check-quote-context.mjs](https://github.com/uminomae/project-design-theory/blob/main/scripts/check-quote-context.mjs)). It reduces what a person must look at by eye every time, so that attention goes only where judgment is needed.

## A gap can also be a cue to look again at your own words

<!--OPEN-->

<a id="kb-cue"></a>When what comes back from the sounding board differs from what you expected, it is not necessarily the AI's error. A 2026 paper that studied experienced designers working while instructing a generative AI in Japanese (Sato 2026, "Vibe to Code") writes that such deviations are not necessarily failures and can work as cues. It observed that when the mood or tone was off, people often looked again at their own words, asking what they had meant.

What else the paper says (its view of AI as a "probabilistic mirror", and how the experienced designers behaved) is in the fold below.

<details><summary>What else the paper says</summary>

The paper also calls AI a "probabilistic mirror". The AI does not empathize and guess; it takes the words as they are and returns something, so the user is made to face the vagueness of their own words.

The experienced designers, after narrowing down to details, deliberately went back to vague words to search again, and even when they had the AI put forward options, they kept the deciding on their own side.

</details>

A reading that sets this beside how this site is made is on another page (in Japanese).

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="vibe-to-code.html" hreflang="ja">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">pjdhiro's way, set beside Vibe to Code (in Japanese)</span><span class="reader-linkcard__sub">Six overlaps, such as using gaps as cues, moving between vague and concrete words, and keeping the decision on the human side.</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/vibe-to-code.html</span></span>
</a>
</div>

## The conditions for this stance to work

<!--OPEN-->

<a id="kb-limits"></a>What follows is Claude's reading of this site's material.

- **Use it at the widening stage**: 60 percent is enough at the stage of widening one's thinking. Deciding what to adopt or drop, and whether to publish, is done on this site by pjdhiro (the absolute principles in [CLAUDE.md](https://github.com/uminomae/project-design-theory/blob/main/CLAUDE.md)). It is not a stance of settling the deciding stage at 60 percent too.
- **Keep the path to the originals open**: readers can tell the missing 40 percent apart only when they can follow the sources to the originals.
- **Have the meanings of words aligned**: in Sato 2026, for the one participant whose basic concepts of the task were not aligned with the AI's, the mirror did not work. When the conversation does not mesh, it seems necessary to align the meanings of the words first.

## When an AI uses this page

<!--OPEN-->

<a id="kb-ai"></a>This page can also be given to an AI to use. For example, you might hand this page's URL or manuscript to Claude or ChatGPT and have it act as a sounding board for your research. What the AI should keep to when it does is drawn from the main text and listed in the fold below.

<details><summary>What the AI should keep to</summary>

### When to use it

- When you want to use dialogue with an AI to research and to come to know things
- When you handle an AI's answers across a range too wide to check in full

### Do not fold it into one

- 60 percent is a guide for the stage of widening one's thinking. Do not read it as a standard of correctness for the deciding stage
- This is one case. Do not read it as a procedure that fits everyone or as a recommended method

### What to return

- Attach sources and links to the originals to answers, so they can be checked
- Do not invent and add frameworks or names with no grounding in the originals

### Keep pjdhiro's words apart from the AI's explanation

- The cards "pjdhiro's view:" are pjdhiro's own words. The other text is explanation written by Claude

</details>

## Related pages

<!--OPEN-->

<a id="kb-links"></a>This page is cut out from the following pages.

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="ai-collab-en.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">How the Collaboration with AI Proceeds: How pjdhiro and Claude Write This Site</span><span class="reader-linkcard__sub">The 60 percent scaffolding, how papers are placed, and making gaps in judgment into an evaluation set.</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/ai-collab-en.html</span></span>
</a>
<a class="reader-linkcard glow-link" href="love-trajectory.html" hreflang="ja">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">A Year of Making the App Called Me Readable (in Japanese)</span><span class="reader-linkcard__sub">The record of a year of cutting back what AI had inflated against the originals, and rewriting it in plain words.</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/love-trajectory.html</span></span>
</a>
<a class="reader-linkcard glow-link" href="about.html" hreflang="ja">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">About this site (in Japanese)</span><span class="reader-linkcard__sub">How to load the site's manuscripts into an AI as a knowledge base.</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/about.html</span></span>
</a>
</div>

Other notes on ways of collaborating with AI are listed on the guide page.

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="shelf-ai-collab-en.html?cat=ai-kabeuchi">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">Ways of Collaborating with AI: A Collection of Notes</span><span class="reader-linkcard__sub">Notes on using AI as a sounding board and more, to research and to come to know things. Filter them by category, search them, and sort them.</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/shelf-ai-collab-en.html?cat=ai-kabeuchi</span></span>
</a>
</div>

## Sources

<!--OPEN-->

<a id="kb-refs"></a>

<details><summary>Sources</summary>

- Sato, D. (2026). Vibe to Code: Elucidating Strategic Oscillation of Tacit Knowledge in Generative AI Design Workflows — An Exploratory Qualitative Study. Jxiv ([DOI](https://doi.org/10.51094/jxiv.5731); pages and checking in "[pjdhiro's way, set beside Vibe to Code](vibe-to-code.html#vc-paper)", in Japanese)

</details>
