# One Way to Use AI as a Sounding Board: If It Is 60 Percent Right, It Can Scaffold Divergent Thinking

<!--English edition of READER-ai-kabeuchi.md, translated by Claude (2026-12-13). The quoted cards reuse the English already published on love-driven-dev-en.html where it exists; the others are translated by Claude and marked so.-->

<div class="reader-lead glow-card" id="kb-gist"><span class="reader-lead__label">In short</span>
<p>You throw a question at an AI and widen your thinking from what comes back. In Japanese this is called AI kabeuchi, hitting a ball against a wall. This page is one example of using it to research and to come to know things, cut out from how pjdhiro has been building this site.</p>
<p>At its core is a stance: do not ask the AI's answers to be right in full. If they are 60 percent right, they can serve as scaffolding for widening your thinking. What misses is cut back against the original sources, and the gaps are written down for next time.</p>
<p>Please read it as one case, not as a recommended method.</p>
</div>

<p class="reader-summary__title">Overview</p>

<div class="reader-lead"><span class="reader-lead__label">Question</span>
When you cannot check whether an AI's answers are right, how can you use an AI sounding board to research and to come to know things?
</div>

<div class="reader-lead"><span class="reader-lead__label">Current answer</span>
pjdhiro expects that if what Claude writes is 60 percent right, it works as scaffolding for divergent thinking. Even with some errors, knowledge that seems related is gathered widely, and papers are placed not as argument but as scaffolding for viewpoints. For what misses, the sources carry links to the originals so readers can check too, frameworks with no grounding in the originals are cut, and gaps in judgment are written down and put into the instructions Claude reads every time. A gap is not only something to erase; it can also be a cue to look again at one's own words.
</div>

<p class="reader-lead"><span class="reader-lead__label">Note</span>This is one case from pjdhiro's practice. The quoted cards are pjdhiro's words, and the rest is written by Claude. The page is built only from what is in this site's manuscripts and rules, and from the sources cited there.</p>

## What this page calls an AI sounding board

<a id="kb-what"></a>On this page, an AI sounding board means throwing a question at an AI, taking what comes back, and throwing the next question, so that the back-and-forth lets you check and widen your own thinking.

Many of the readers on this site are written in that very form. pjdhiro puts questions and requests to Claude (Anthropic's AI), and Claude researches and answers. The exchange is repeated, like a dialogue, to move forward ("[How the collaboration with AI proceeds](love-driven-dev-en.html#ldd-collab)").

The use is less in polishing text than in researching and coming to know things. To build a theory of project design, this site has gathered theories from psychology, management, physics and elsewhere. That way of gathering is itself a sounding board with AI.

## If it is 60 percent right, it can be scaffolding

<a id="kb-sixty"></a>Once the range of research grows wide, what Claude writes can no longer be checked one item at a time. Why keep having Claude research anyway? pjdhiro writes this about Claude's correctness.

<strong>pjdhiro's view (translated by Claude):</strong>I can't check whether Claude is right. It's too broad. Still, if what Claude writes is 60 percent right, I expect it to work as scaffolding for divergent thinking. At least, I think readers will notice something about their own viewpoint. What subject sees what object is something like a foundation running through this page, and I think there is a certain meaning even in just contributing to that. Because it would be hard to make every understanding in one leap. It took me many years too.

("[How the collaboration with AI proceeds](love-driven-dev-en.html#ldd-collab)")

What is sought here is less the right answer itself than clues for where to widen one's thinking. The Love-Driven Development reader puts this stance as follows: Claude sometimes makes mistakes, but because for now the aim is to let ideas spread out widely, the choice is to gather knowledge that seems related, even with some errors.

The figure 60 percent appears on another page as well. On looking at how the mind protects itself, pjdhiro talks about how to take a first step with nothing to hold on to.

<strong>pjdhiro's view (translated by Claude):</strong>If, with nothing to hold on to for a first step, you are going to grab it with about 60 percent accuracy, I think it is good to go by the classification of personality disorders.

("[Developmental stages and psychological defense mechanisms](stages-defense.html#一歩目はパーソナリティ障害の分類で入る)", in Japanese)

The subjects differ, but both have the same shape: instead of waiting for everything to be right, grasp it at about 60 percent and make that the first step. Scaffolding is for building what comes next; it is not the finished building.

## Papers as scaffolding for viewpoints, not as argument

<a id="kb-papers"></a>A sounding board with AI brings back many related papers and studies. This site's readers cite a great many of them. pjdhiro says this about what they are placed there for.

<strong>pjdhiro's view (translated by Claude):</strong>I refer to various papers, but not for argument; it's more that I prepare them because they might be useful as scaffolding for viewpoints and understanding. Whether Claude is wrong or not, I leave to the reader. It's irresponsible, but rather than being so short of words that it can't be understood at all, I hope to convey even a little of what I am pointing at.

("[How the collaboration with AI proceeds](love-driven-dev-en.html#ldd-collab)")

So that this can be left to the reader, the sources carry links to the originals. Readers need not take the AI's answer as it is; they can follow it to the original and check.

## What to do with the 40 percent that misses

<a id="kb-miss"></a>Even if 60 percent is enough, what misses is not left alone. Here are three ways of handling it, cut out from how this site is made.

### Cut back against the originals

<a id="kb-cut"></a>AI sometimes writes frameworks with no grounding in the original sources. On this site too, in the spring of 2026, frameworks with plausible names such as "five pillars" and "a four-layer model" had been written. When Claude wrote an explanation by combining knowledge it remembered, pjdhiro said this.

<strong>pjdhiro's remark (translated by Claude):</strong>Those need to be researched from the literature.

From here began the work of checking whether something is in the originals and whether pjdhiro can understand it, and removing frameworks without grounding ("[Cut back against the originals](love-trajectory.html#lt-cut)", in Japanese). The strength of claims is cut too. When Claude wrote, flatly, that certain numbers were "optimal", this was said.

<strong>pjdhiro's remark (translated by Claude):</strong>Forcing a theory to win is embarrassing.

Claims came to stop at the level of "this may be so" ("[Written in plain words, dropping what did not fit](love-trajectory.html#lt-plain)", in Japanese). The current rules for research are in this site's "[How to research and check against the originals](https://github.com/uminomae/project-design-theory/blob/main/docs/rules/sources.md)" (in Japanese).

### Write down the gaps and put them into the instructions read every time

<a id="kb-eval"></a>pjdhiro reviews what Claude wrote and writes down, together with the reasons, the places where pjdhiro's judgment and Claude's diverged. The judgments written down are put into the instructions that Claude reads every time before starting to write ("[How the collaboration with AI proceeds](love-driven-dev-en.html#ldd-collab)").

In the language of LLMs, this amounts to collecting an evaluation set (eval) that takes human judgment as the right answer. Rather than retraining the model, it changes behavior through the context it is given to read, which corresponds to in-context learning (Brown et al. 2020). In programming terms, pjdhiro's judgments are test cases holding the expected output, and checking whether an error corrected before is being repeated is a regression test.

This site's repository is public, so the actual instructions can be read (in Japanese).

- [CLAUDE.md](https://github.com/uminomae/project-design-theory/blob/main/CLAUDE.md): the instructions Claude reads first. They set what to read for each kind of work.
- [pjdhiro's views and ways of judging](https://github.com/uminomae/project-design-theory/blob/main/docs/rules/stance.md): the judgments written down that can be generalized as views.
- [Error types Claude repeats](https://github.com/uminomae/project-design-theory/blob/main/docs/rules/corrections.md): repeated gaps, sorted into types.

The rule is that each line holds only a date and one line generalizing the view or rule that was decided, not the original wording of what was said.

### Move repeated errors into automatic checks

<a id="kb-check"></a>Of the repeated errors, those a machine can detect are moved into automatic checks ("[How the collaboration with AI proceeds](love-driven-dev-en.html#ldd-collab)"). For example, there is a check that a card with pjdhiro's words is not placed without a sentence saying why those words came up ([check-quote-context.mjs](https://github.com/uminomae/project-design-theory/blob/main/scripts/check-quote-context.mjs)). It reduces what a person must look at by eye every time, so that attention goes only where judgment is needed.

## A gap can also be a cue to look again at your own words

<a id="kb-cue"></a>When what comes back from the sounding board differs from what you expected, it is not necessarily the AI's error. A 2026 paper that studied experienced designers working while instructing a generative AI in Japanese (Sato 2026, "Vibe to Code") writes that such deviations are not necessarily failures and can work as cues. It observed that when the mood or tone was off, people often looked again at their own words, asking what they had meant.

The paper also calls AI a "probabilistic mirror". The AI does not empathize and guess; it takes the words as they are and returns something, so the user is made to face the vagueness of their own words. The experienced designers, after narrowing down to details, deliberately went back to vague words to search again, and even when they had the AI put forward options, they kept the deciding on their own side.

A reading that sets this beside how this site is made is on another page (in Japanese).

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="vibe-to-code.html" hreflang="ja">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">pjdhiro's way, set beside Vibe to Code (in Japanese)</span><span class="reader-linkcard__sub">Six overlaps, such as using gaps as cues, moving between vague and concrete words, and keeping the decision on the human side.</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/vibe-to-code.html</span></span>
</a>
</div>

## When it holds, and where it does not fit

<a id="kb-limits"></a>This stance seems to need a few conditions to work. What follows is Claude's reading of this site's material.

- **Use it at the widening stage**: 60 percent is enough at the stage of widening one's thinking. Deciding what to adopt or drop, and whether to publish, is done on this site by pjdhiro (the absolute principles in [CLAUDE.md](https://github.com/uminomae/project-design-theory/blob/main/CLAUDE.md)). It is not a stance of settling the deciding stage at 60 percent too.
- **Keep the path to the originals open**: readers can tell the missing 40 percent apart only when they can follow the sources to the originals.
- **Have the meanings of words aligned**: in Sato 2026, for the one participant whose basic concepts of the task were not aligned with the AI's, the mirror did not work. When the conversation does not mesh, it seems necessary to align the meanings of the words first.
- **It does not go in one leap**: in the card above, pjdhiro writes that it would be hard to make every understanding in one leap, and that it took pjdhiro many years too. Scaffolding does not become a building all at once.

## When an AI uses this page

<a id="kb-ai"></a>This page's manuscript can be loaded into an AI project or agent and used as context for a sounding board. This section gathers how to use it then, in the words of the main text.

### When to use it

- When you want to use dialogue with an AI to research and to come to know things
- When you handle an AI's answers across a range too wide to check in full

### Do not fold it into one

- 60 percent is a guide for the stage of widening one's thinking. Do not read it as a standard of correctness for the deciding stage
- This is one case. Do not read it as a procedure that fits everyone or as a recommended method

### What to return

- Attach sources and links to the originals to answers, so they can be checked
- Do not invent and add frameworks or names with no grounding in the originals
- Write estimates as estimates; do not make a theory win by stating it flatly

### Keep pjdhiro's words apart from the AI's explanation

- The cards "pjdhiro's view:" and "pjdhiro's remark:" are pjdhiro's own words. The other text is explanation written by Claude

## Related pages

<a id="kb-links"></a>This page is cut out from the following pages.

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="love-driven-dev-en.html#ldd-collab">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">What I Want to Call Love-Driven Development β: How the collaboration with AI proceeds</span><span class="reader-linkcard__sub">The 60 percent scaffolding, how papers are placed, and making gaps in judgment into an evaluation set.</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/love-driven-dev-en.html#ldd-collab</span></span>
</a>
<a class="reader-linkcard glow-link" href="love-trajectory.html" hreflang="ja">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">A Year of Making the App Called Me Readable (in Japanese)</span><span class="reader-linkcard__sub">The record of a year of cutting back what AI had inflated against the originals, and rewriting it in plain words.</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/love-trajectory.html</span></span>
</a>
<a class="reader-linkcard glow-link" href="about.html" hreflang="ja">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">About this site (in Japanese)</span><span class="reader-linkcard__sub">How to load the site's manuscripts into an AI as a knowledge base.</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/about.html</span></span>
</a>
</div>

## Sources

<a id="kb-refs"></a>

<details><summary>Sources</summary>

- Brown, T. B. et al. (2020). Language Models are Few-Shot Learners. *Advances in Neural Information Processing Systems* 33 ([arXiv](https://arxiv.org/abs/2005.14165); checked as in the sources of "[How the collaboration with AI proceeds](love-driven-dev-en.html#ldd-collab)")
- Sato, D. (2026). Vibe to Code: Elucidating Strategic Oscillation of Tacit Knowledge in Generative AI Design Workflows — An Exploratory Qualitative Study. Jxiv ([DOI](https://doi.org/10.51094/jxiv.5731); pages and checking in "[pjdhiro's way, set beside Vibe to Code](vibe-to-code.html#vc-paper)", in Japanese)

</details>
