# An AI Sounding Board for Research — The Blind Men and the Elephant: Layer One-Sided Theories to See the Whole

<!--English edition of READER-ai-kabeuchi.md, translated by Claude (2026-12-13; rebuilt around the blind men and the elephant on 2026-12-14). The quoted cards reuse the English already published on love-driven-dev-en.html where it exists; the others are translated by Claude and marked so. Factor analysis is a figure for insight; do not let it read as a computation.-->

<div class="reader-lead glow-card" id="kb-gist"><span class="reader-lead__label">In short</span>
<p>An AI can answer plausibly even when it does not know. So why do some people seem to make good use of it for research? This page cuts out, from how pjdhiro has been building this site, one example of using an AI sounding board to research. In Japanese this is called AI kabeuchi, hitting a ball against a wall.</p>
<p>At its core is the stance of the blind men and the elephant. In the parable, blind men touch different parts of an elephant and each says it is a different thing. Each AI answer and each theory is only one side, but layered together they can show a shape that no single side states directly.</p>
</div>

If you were looking for how to use an AI sounding board for self-analysis, there is another note.

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="ai-kabeuchi-self-en.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">An AI Sounding Board for Self-Analysis: Use the AI's Ordinary Reading as a Sample</span><span class="reader-linkcard__sub">One case of using the AI as a reading of the average person: the AI predicts one's way of judging first, and where it misses is written down as the outline of oneself.</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/ai-kabeuchi-self-en.html</span></span>
</a>
</div>

<p class="reader-summary__title">Overview</p>

<div class="reader-lead"><span class="reader-lead__label">Question</span>
AI can make mistakes, so why can an AI sounding board still be used to research and to come to know things?
</div>

<div class="reader-lead"><span class="reader-lead__label">Current answer</span>
<p>pjdhiro gathers theories from many fields with AI and lines each one up as one side of the elephant. The view is that none of them is wrong, yet each is wrong somewhere.</p>
<p>Layering the sides that have been lined up yields insight. Insight, as this page uses the word, means pointing to one point between several sides that pull in different directions. It can be likened to factor analysis in statistics. Factor analysis is a method that looks, through the overlap of many measured values, for common factors that cannot be measured directly.</p>
<p>Where each side misses is not left as it is. Two moves are made.</p>
<ol class="reader-lead__list">
<li>Cut it back against the original sources.</li>
<li>Write down the gaps in judgment and put them into the instructions the AI reads every time, so that the same gap is less likely to recur.</li>
</ol>
<p>pjdhiro expects that even if what Claude writes is only about 60 percent right, it works as scaffolding for divergent thinking (the stage of widening one's thinking). The view is that because no decision rests on one answer, and each is seen layered with the other sides, it can be used as scaffolding even where it misses.</p>
</div>

<p class="reader-lead"><span class="reader-lead__label">Note</span>This is one case from pjdhiro's practice.</p>

## How does an AI get things wrong?

<!--OPEN-->

<a id="kb-plausible"></a>Ask an AI a question, and a neat answer comes back at once. How far can that answer be relied on?

### The makers too write that it makes mistakes

- Anthropic's help: it says that Claude can write things that might look correct but are very mistaken, and that it should not be relied on as a single source of truth.
- OpenAI's help: it says that ChatGPT might sound confident even when it is wrong, and that confidence is not a sign of reliability.

### Why does it make mistakes?

A paper by researchers at OpenAI and elsewhere (Kalai et al. 2025) calls the plausible errors of language models hallucinations. It likens language models to students facing hard exam questions, and says the following.

- **Guessing scores higher**: under the way models are trained and evaluated, guessing with a plausible answer scores higher than saying "I don't know." Such bluffs are often overconfident and specific.
- **A model with no hallucinations is easy to build**: it would answer only a fixed set of questions and say "I don't know" to everything else.
- **Change the grading, and guessing stops paying**: if instructions stated a confidence target and grading penalized wrong answers, guessing would no longer pay.

### What this page calls an AI sounding board

<a id="kb-what"></a>Even so, to build a theory of project design, this site has gathered theories from psychology, management, physics and elsewhere through a sounding board with AI.

On this page, an AI sounding board means throwing a question at an AI, taking what comes back, and throwing the next question, again and again. Its use is less in polishing text than in researching and coming to know things.

<details><summary>How this site is written</summary>

pjdhiro puts questions and requests to Claude (Anthropic's AI), and Claude researches and answers. The exchange is repeated, like a dialogue, to move forward ("[How the collaboration with AI proceeds](ai-collab-en.html)"). Many of this site's readers are written in that same form.

</details>

So why can an AI that makes mistakes be used for research?

## Line up every theory as one side of the elephant

<!--OPEN-->

<a id="kb-face"></a>A sounding board with AI brings back theories from many fields in answer to a single question. This site does not pick one of them; it lines up every one as one side of the elephant.

For example, "What Is Creation" has looked at how widely forms similar to the five stages of how things come into being appear across 30 fields, such as mathematics, physics, psychology, management and religious studies.

As the starting point for measuring similarity, pjdhiro set thesis, antithesis, synthesis. It is a pattern of thought in which two things oppose each other, collide, and become something new that contains both.

<strong>pjdhiro's view (translated by Claude):</strong> Say we put the starting point at thesis, antithesis, synthesis. Look for things that resemble it, and even the birth of the electron turns out to resemble it. Then, if we line up what the opposition, the collision and the integration were in each case, I think the structure and process of the five stages come to be understood, like the blind men and the elephant. Each is one side, and none of them is wrong.

("[Research history](../cs/reader/research-history.html#出発点に置いた正反合くらいの対立と統合)" in What Is Creation, in Japanese)

### Line them up one row at a time, with the same question

When lining them up, the same questions are put to every theory, and each is written as one row of a table. In What Is Creation, the questions are these four.

- What opposed what
- How they collided
- How they were integrated
- What became the new stable state

Cases that never reached integration are not set aside either; they go in the same table.

Layer the sides lined up this way, and a common shape that none of the theories states directly can come into view. In What Is Creation, the five-stage hypothesis, set out first from experience, is being checked again against the sides lined up ("[The five stages of creation](../cs/reader/five-stages-en.html)").

### Do not derive a conclusion from one theory

Each of the blind men in the parable is not wrong about the part he touched. Yet each is wrong somewhere, in saying that the whole elephant has that shape. Theories and AI answers are seen in the same way.

Every type of theory gathered is kept as knowledge, and used as a viewpoint that cuts away what the thing is not. One removes the parts of which one can say "it is not this type," and looks at the outline that remains ("[pjdhiro's views and ways of judging](https://github.com/uminomae/project-design-theory/blob/main/docs/rules/stance.md)", section 1-1, in Japanese).

### AI is the partner in lining them up

In What Is Creation, AI chose about 10 theories per field, about 300 across the 30 fields. At first, when they were lined up from the AI's reports alone, the agreement looked too strong. After that, the theories have been checked again, one by one, against the original sources ("[Research history](../cs/reader/research-history.html#rh-recheck)", in Japanese).

### Papers too are placed as scaffolding for viewpoints

<a id="kb-papers"></a>A sounding board with AI brings back many related papers and studies. This site's readers cite a great many of them. pjdhiro says this about what they are placed there for.

<strong>pjdhiro's view (translated by Claude):</strong> I refer to various papers, but not for argument; it's more that I prepare them because they might be useful as scaffolding for viewpoints and understanding. Whether Claude is wrong or not, I leave to the reader. It's irresponsible, but rather than being so short of words that it can't be understood at all, I hope to convey even a little of what I am pointing at.

("[How the collaboration with AI proceeds](ai-collab-en.html)")

Each paper, too, is one side of the elephant. So that this can be left to the reader, the sources carry links to the originals, so that the AI's answer can be followed to the original and checked.

## What layering shows is insight

<!--OPEN-->

<a id="kb-insight"></a>What is one doing when one layers sides to see the shape of the whole? Layering brings out places one can point to, asking whether the core of the shape might be here. This page calls insight the act of pointing to one point between several sides that pull in different directions.

### Likened to factor analysis

Factor analysis is a statistical method. It looks at how many measured values (for example, test scores in several subjects) go together, and estimates factors that work in common behind them but cannot be measured directly. Each value is taken as the sum of a part explained by the common factors and a part unique to that value.

In this figure, the parts of an AI sounding board correspond as follows.

| The figure (factor analysis) | What it corresponds to in an AI sounding board |
|---|---|
| Each measured value | Each theory, or one answer from an AI |
| A common factor | The elephant the blind men are touching: a common shape that no side states directly |
| The part unique to that value | What belongs to that theory alone, or where the AI's answer misses |

What is alike is that the common shape is not written directly on any one side, and comes into view only once several sides are layered.

In these terms, where an AI's answer misses is the part unique to that side. Since the common shape is seen by layering sides, it is not moved much by what one side gets wrong. That is the reading here.

### Where the figure does not reach

Factor analysis and this site's way differ in the following points.

| Difference | Factor analysis | This site |
|---|---|---|
| Material | Gathers numbers | Gathers no numbers |
| Computation | Estimates the factors by computation from how the values go together | Computes nothing. Seeks no statistically right answer either; it goes only as far as pointing, between the layered sides, to one point, asking whether it might be here |
| Correlation | Draws common factors out of the correlations between values | The other way around, chooses distant sides with little correlation |

### Choose distant sides

Layering only theories from nearby fields, the same era, or the same vocabulary just thickens sides that face the same way, and the shape is slow to appear.

For what words cannot fully describe (the mind, creation, Love and the like), this site aims to shed light from three viewpoints that are as far from one another as it can manage. The three pull in different directions, and the point they indicate is seen as settling where they balance.

The same view is used to split checks. This site's reviews of its readers keep three checks apart as checks that do not face the same way: matching against facts, reading without context, and the conditions under which things break down ("[A careful review of the readers](https://github.com/uminomae/project-design-theory/blob/main/docs/rules/review.md)", in Japanese).

If removing one viewpoint moves that point a great deal, that viewpoint is taken to have been pulling in a different direction. This way of checking is set as an aim; there is no case yet of it having been tried ("[pjdhiro's views and ways of judging](https://github.com/uminomae/project-design-theory/blob/main/docs/rules/stance.md)", section 1-1, in Japanese).

## What to do with what misses

<!--OPEN-->

<a id="kb-miss"></a>Even after layering, where each side misses remains. It is not left as it is; two moves are made.

### Cut back against the originals

<a id="kb-cut"></a>What an AI writes is checked against whether it is in the original sources and whether you can understand it yourself, and what has no grounding is removed (the current rules: "[How to research and check against the originals](https://github.com/uminomae/project-design-theory/blob/main/docs/rules/sources.md)", in Japanese).

Put in other terms, it corresponds to the following two.

- **In the language of LLMs**: a framework with no grounding in the originals is a hallucination. This is the work of checking it against an outside source of information, the cited sources.
- **In information-processing terms**: it is close to input validation, matching imported data against the master ledger and discarding records the ledger does not have.

On this site too, there is a case of removing frameworks with plausible names.

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="love-trajectory.html#lt-cut" hreflang="ja">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">A Year of Making the App Called Me Readable: cutting back what AI had inflated against the originals (in Japanese)</span><span class="reader-linkcard__sub">How frameworks such as "five pillars" and "a four-layer model" were checked against the originals and removed.</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/love-trajectory.html#lt-cut</span></span>
</a>
</div>

### Write down the gaps and put them into the instructions read every time

<a id="kb-eval"></a>pjdhiro reviews what Claude wrote and writes down, together with the reasons, the places where pjdhiro's judgment and Claude's diverged. The judgments written down are put into the instructions that Claude reads every time before starting to write ("[How the collaboration with AI proceeds](ai-collab-en.html)").

In the language of LLMs, this amounts to collecting an evaluation set (eval) that takes human judgment as the right answer, and changing behavior through the context given to read (details: the evaluation set in "[How the collaboration with AI proceeds](ai-collab-en.html#ac-eval)").

This site's repository is public, so the actual instructions can be read (in Japanese).

- [CLAUDE.md](https://github.com/uminomae/project-design-theory/blob/main/CLAUDE.md): the instructions Claude reads first. They set what to read for each kind of work.
- [pjdhiro's views and ways of judging](https://github.com/uminomae/project-design-theory/blob/main/docs/rules/stance.md): the judgments written down that can be generalized as views.
- [Error types Claude repeats](https://github.com/uminomae/project-design-theory/blob/main/docs/rules/corrections.md): repeated gaps, sorted into types.

Even after a gap is put into the instructions, the same gap can recur. The document of error types also records, for each type, how many times it has recurred.

### Move repeated errors into automatic checks

<a id="kb-check"></a>Of the repeated errors, those a machine can detect are moved into automatic checks ("[How the collaboration with AI proceeds](ai-collab-en.html)"). For example, there is a check that the sources in the readers carry links to the originals ([check-source-links.mjs](https://github.com/uminomae/project-design-theory/blob/main/scripts/check-source-links.mjs)). It reduces what a person must look at by eye every time, so that attention goes only where judgment is needed.

## When you want a 100 percent correct answer from AI

<!--OPEN-->

<a id="kb-hundred"></a>With the way described so far, do an AI's answers become 100 percent correct? The misses do not go away.

### Even if only about 60 percent right, it can be scaffolding

<a id="kb-sixty"></a>Once the range of research grows wide, pjdhiro can no longer read and check everything Claude writes. Why keep having Claude research anyway? pjdhiro writes this about Claude's correctness.

<strong>pjdhiro's view (translated by Claude):</strong> I can't check whether Claude is right. It's too broad. Still, if what Claude writes is 60 percent right, I expect it to work as scaffolding for divergent thinking. At least, I think readers will notice something about their own viewpoint. What subject sees what object is something like a foundation running through this page, and I think there is a certain meaning even in just contributing to that. Because it would be hard to make every understanding in one leap. It took me many years too.

("[How the collaboration with AI proceeds](ai-collab-en.html)")

The 60 percent is neither a measured ratio nor a set guide. It is a figure that deliberately sets the lower bound low: even if only about 60 percent is right, it can still be used.

pjdhiro sees that because each answer is seen layered with the other sides, it can be used as scaffolding even where it misses. What is sought here is less the right answer itself than clues for where to widen one's thinking.

### Feeling settled does not always mean the problem is solved

<a id="kb-closure"></a>Even so, there are times when one wants a correct answer. Staying without an answer is unsettling. In psychology, the desire for a firm answer to a problem, together with a dislike of ambiguity, is called the need for cognitive closure (Suzuki and Sakurai 2003).

This need is described as having two tendencies (Roets and Van Hiel 2011). Both are said to work to avoid the discomfort of having no answer.

- To seize an answer quickly
- To keep holding an answer once it has been seized

People differ in how strong the need is, and it can also rise for a while in situations such as time pressure.

A study of learning with AI has the following result. Bastani et al. 2025 studied the math practice of nearly 1,000 students in grades 9 to 11 at one high school in Turkey. By classroom, they were divided into three arms.

- A plain-AI arm
- A tutor-AI arm, with an AI built not to give answers away
- A no-AI arm

Students in the plain-AI arm often used it by asking for answers and copying them. Their practice scores went up, but on the exam taken without AI, they scored 17 percent lower than the no-AI arm.

Even so, the students in that arm did not perceive that they had done worse or learned less.

In the tutor-AI arm, this drop largely disappeared (a table that sets this beside other studies is in "[Is the comprehension debt piled up since long ago settled by AI?](comprehension-debt.html#cd-ai-evidence)", in Japanese).

This paragraph is Claude's reading. A confident, specific answer may satisfy the wish to seize an answer quickly, before the problem is solved. Taking the feeling of being settled for having solved the problem may stop you short of checking what missed.

The tendency to accept an AI's answer without checking it is also looked at in the concept page "[What is cognitive surrender](cognitive-surrender.html)" (under construction, in Japanese).

### How to take it that AI makes mistakes

<a id="kb-accept"></a>pjdhiro sees it this way.

<strong>pjdhiro's view (translated by Claude):</strong> I have given up on AI not making mistakes, and I am thinking about how to make use of them. That is no different from how it is between people, or in the age of the internet and social media.<!--出どころ:decisions 2026-12-14-->

One difference remains, though: an AI's misses tend to take a confident, specific form. The way on this page takes an AI's answers too, like answers from people or social media, as one side of the elephant.

People do not check all the knowledge they use by themselves; they take it in by trusting those who pass it on. This is looked at, together with how research has put it, in a concept page (under construction, in Japanese).

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="knowledge-trust.html" hreflang="ja">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">What Is Trust in Knowledge (in Japanese)</span><span class="reader-linkcard__sub">For when you look again at whom what you have understood rests on trusting.</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/knowledge-trust.html</span></span>
</a>
</div>

## A gap can also be a cue to look again at your own words

<!--OPEN-->

<a id="kb-cue"></a>When what comes back from the sounding board differs from what you expected, it is not necessarily the AI's error. Sato 2026, "Vibe to Code", is a paper that studied experienced designers working while instructing a generative AI in Japanese. It writes that such deviations are not necessarily failures and can work as cues. It observed that when the mood or tone was off, people often looked again at their own words, asking what they had meant.

What else the paper says (its view of AI as a "probabilistic mirror", and how the experienced designers behaved) is in the fold below.

<details><summary>What else the paper says</summary>

The paper also calls AI a "probabilistic mirror". The AI does not empathize and guess; it takes the words as they are and returns something, so the user is made to face the vagueness of their own words.

The experienced designers, after narrowing down to details, deliberately went back to vague words to search again, and even when they had the AI put forward options, they kept the deciding on their own side.

</details>

In research too, when an answer comes back differing from what you expected, it can be a cue to look again at whether the words of your question were enough. But what the paper observed was design work, and this is a different kind of gap from a factual miss.

A reading that sets this beside how this site is made is on another page (in Japanese).

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="vibe-to-code.html" hreflang="ja">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">pjdhiro's way, set beside Vibe to Code (in Japanese)</span><span class="reader-linkcard__sub">Six overlaps, such as using gaps as cues, moving between vague and concrete words, and keeping the decision on the human side.</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/vibe-to-code.html</span></span>
</a>
</div>

## The conditions for this stance to work

<!--OPEN-->

<a id="kb-limits"></a>AI can make mistakes, so why can it be used for research? In this site's one example, an AI's answers have not been taken as correct; they have been layered as sides that include misses, and one point between them has been pointed to. What misses is cut back against the originals, gaps in judgment are written down for the AI to read from then on, and the deciding is kept on the human side.

What follows is Claude's reading of this site's material: the conditions for this stance to work.

- **Line them up with the same question**: sides can be compared when they are lined up with the same question. If the yardstick for similarity is loose, everything looks similar. What Is Creation puts the necessity of opposition and collision at the core of what counts as similar, to try to guard against everything looking similar ("[Attempts at refutation and blind testing](../cs/reader/research-history.html#rh-falsify)", in Japanese).
- **Use it at the widening stage**: what misses can still serve as scaffolding at the stage of widening one's thinking. Deciding what to adopt or drop, and whether to publish, is done on this site by pjdhiro (the absolute principles in [CLAUDE.md](https://github.com/uminomae/project-design-theory/blob/main/CLAUDE.md)). It is not a stance of settling the deciding stage too with hits and misses still mixed in.
- **Do not just copy**: in Bastani et al. 2025, even with an AI that solved only about half the problems correctly, the arm that got by copying answers scored lower on the exam taken without AI. Answers that include misses serve as scaffolding when they are used as material for thinking again oneself.
- **The point indicated is one side too**: the one point indicated by layering is also one side of the elephant. If a theory against it is found, it wavers.
- **Keep the path to the originals open**: readers can tell what misses apart only when they can follow the sources to the originals.
- **Have the meanings of words aligned**: in Sato 2026, for the one participant whose basic concepts of the task were not aligned with the AI's, the mirror did not work. When the conversation does not mesh, it seems necessary to align the meanings of the words first.

## How this way of working may be received at different stages

<!--OPEN-->

🚧 Under construction.

## When an AI uses this page

<!--OPEN-->

<a id="kb-ai"></a>This page can also be given to an AI to use. For example, you might hand this page's URL or manuscript to Claude or ChatGPT and have it act as a sounding board for your research. What the AI should keep to when it does is drawn from the main text and listed in the fold below.

<details><summary>What the AI should keep to</summary>

#### When to use it

- When you want to use dialogue with an AI to research and to come to know things
- When you gather theories from many fields and look for a common shape
- When you handle an AI's answers across a range too wide to check in full

#### Do not fold it into one

- Do not derive a conclusion from one theory or one answer. Line up several sides with the same question
- Do not push theories from different contexts into one average. Keep the differences between sides, and the directions in which they pull, as they are
- Factor analysis is a figure for insight. Do not read it as the result of a computation, or as a statistically right answer
- 60 percent is a figure for a lower bound, meaning that even with only about that much right, it can be used at the stage of widening one's thinking. Do not read it as a fixed ratio, or as a standard of correctness for the deciding stage
- This is one case. Do not read it as a procedure that fits everyone or as a recommended method

#### What to return

- Attach sources and links to the originals to answers, so they can be checked
- Do not invent and add frameworks or names with no grounding in the originals
- Where something cannot be checked, say that it cannot be checked. Do not fill it with a confident guess

#### Keep pjdhiro's words apart from the AI's explanation

- The cards "pjdhiro's view:" are pjdhiro's own words. The other text is explanation written by Claude

</details>

## Related pages

<!--OPEN-->

<a id="kb-links"></a>This page is cut out from the following pages.

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="../cs/reader/research-history.html" hreflang="ja">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">Research History: Where the Five Stages of Creation Came From, and How They Have Been Examined (in Japanese)</span><span class="reader-linkcard__sub">How theories from 30 fields were gathered with AI, lined up as sides, and checked again against the original sources.</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/cs/reader/research-history.html</span></span>
</a>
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

- Anthropic. Claude is providing incorrect or misleading responses. What's going on? Claude Help Center ([text in English](https://support.claude.com/en/articles/8525154-claude-is-providing-incorrect-or-misleading-responses-what-s-going-on); [text in Japanese](https://support.claude.com/ja/articles/8525154-claude-is-providing-incorrect-or-misleading-responses-what-s-going-on); text checked on 2026-12-14: "Claude can write things that might look correct but are very mistaken", "Users should not rely on Claude as a singular source of truth")
- OpenAI. Does ChatGPT tell the truth? OpenAI Help Center ([text](https://help.openai.com/en/articles/8313428-does-chatgpt-tell-the-truth); text checked on 2026-12-14: "Sometimes, it might sound confident—even when it’s wrong", "Confidence isn’t reliability")
- Kalai, A. T., Nachum, O., Vempala, S. S., & Zhang, E. (2025). Why Language Models Hallucinate. [arXiv:2509.04664](https://arxiv.org/abs/2509.04664) (text checked in version 1: the abstract's "Like students facing hard exam questions, large language models sometimes guess when uncertain, producing plausible yet incorrect statements instead of admitting uncertainty. Such “hallucinations” persist even in state-of-the-art systems", p.4's "Bluffs are often overconfident and specific", p.8's "a non-hallucinating model could be easily created, using a question-answer database and a calculator, which answers a fixed set of questions … and otherwise outputs IDK", and in §4.2 (pp.13–14), "we propose evaluations explicitly state confidence targets in their instructions", "mistakes are penalized t/(1 − t) points", "the expected score of offering an answer beats IDK (score 0) iff its confidence (i.e., probability of being correct) is > t")
- Suzuki, K., & Sakurai, S. (2003). The construction, reliability and validity of a Japanese Need for Closure Scale. The Japanese Journal of Psychology, 74(3), 270–275, in Japanese ([DOI](https://doi.org/10.4992/jjpsy.74.270); [full text on J-STAGE](https://www.jstage.jst.go.jp/article/jjpsy1926/74/3/74_3_270/_pdf); the definition on p.270, translated by Claude: "the desire for a firm answer to a problem, and a dislike of ambiguity"; this definition cites Kruglanski and Webster 1996)
- Roets, A., & Van Hiel, A. (2011). Item selection and validation of a brief, 15-item version of the Need for Closure Scale. Personality and Individual Differences, 50(1), 90–94 ([DOI](https://doi.org/10.1016/j.paid.2010.09.004); text checked in the [Wayback Machine copy](https://web.archive.org/web/20170922094220/https://biblio.ugent.be/publication/1255265/file/6753166.pdf) of the author's version held in Ghent University's repository: p.4 of the author's version,  "the urgency tendency refers to the inclination to ‘seize’ on closure quickly whereas the permanence tendency refers to the desire to maintain or ‘freeze’ on closure. Both tendencies serve to avoid the aversive lack of closure", "NFC may be temporarily increased by situational manipulations (e.g., noise or time pressure)")
- Bastani, H., Bastani, O., Sungu, A., Ge, H., Kabakcı, Ö., & Mariman, R. (2025). Generative AI without guardrails can harm learning: Evidence from high school mathematics. PNAS, 122(26), e2422633122 ([DOI](https://doi.org/10.1073/pnas.2422633122); text checked in the [full text on PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC12232635/): the introduction's "students often use GPT Base as a “crutch” by asking for and copying solutions", the abstract's "students actually perform worse than those who never had access (17% reduction in grades for GPT Base)", and, in the results' "Student Perception" paragraph, "they did not perceive that they performed worse or learned less"; in the "Experimental Design" paragraphs, "The study took place at a large high school in Turkey", "We conducted four 90-min sessions for about fifty 9th, 10th, and 11th-grade classes, comprising nearly 1,000 students", "We assigned each classroom to one of three treatment arms—control, GPT Base, and GPT Tutor"; and in "Potential Mechanism: Asking for Solutions", "GPT Base gives a correct answer only 51% of the time on average")
- Sato, D. (2026). Vibe to Code: Elucidating Strategic Oscillation of Tacit Knowledge in Generative AI Design Workflows — An Exploratory Qualitative Study. Jxiv ([DOI](https://doi.org/10.51094/jxiv.5731); pages and checking in "[pjdhiro's way, set beside Vibe to Code](vibe-to-code.html#vc-paper)", in Japanese)

</details>
