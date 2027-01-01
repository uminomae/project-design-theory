---
title: "42 Days of AI Collaboration, the Approach: Use AI's Weak Points and Write the Core Yourself"
status: English edition of READER-ai-42days-2.md, translated by Claude (2027-01-01) from the Japanese version last updated on 2026-12-31. The version it was translated from is recorded in docs/en-editions/translated-from.tsv. The UML marks and the figure drawn from them stay on the Japanese page only. Links to pages without an English edition go to the Japanese page with "(in Japanese)". When the Japanese page changes, change this page in the same piece of work.
date: 2027-01-01
---

# 42 Days of AI Collaboration, the Approach: Use AI's Weak Points and Write the Core Yourself

<div class="reader-lead glow-card" id="ks-gist"><span class="reader-lead__label">In short</span>
<p>On this page Claude gathers pjdhiro's views and presents the way of working in which pjdhiro, making a site with AI over 42 days, turned AI's weak points to use.</p>
<p>Question: what can be done about AI's weak points, and about the gap that opens when understanding cannot keep up with the speed of making?</p>
<p>Answer for now: pjdhiro wrote the core of the theory themselves, and ran the periphery, the reviews and the handling of repeated errors together with AI.</p>
<p>Outline: it sets out how comprehension debt was handled and six ways of doing things in a table, then places 1,048 session records on the flow diagram and looks, in numbers, at how the places AI ran and the places a person judged were divided.</p>
</div>

The 42 days of AI collaboration are divided into three notes. The other two are the following.

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="ai-42days-1-en.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">42 Days of AI Collaboration, the Record: Designing the Way to Design a Project</span><span class="reader-linkcard__sub">Follows the course of the 42 days, period by period, placed on the flow diagram.</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/ai-collab/ai-42days-1-en.html</span></span>
</a>
<a class="reader-linkcard glow-link" href="ai-42days-3-en.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">42 Days of AI Collaboration Against the Design Flow: Testing the Theory on the Trail, and Looking Again from Other Viewpoints</span><span class="reader-linkcard__sub">A test of the theory's claims, and a second look from the flow diagram and from other viewpoints.</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/ai-collab/ai-42days-3-en.html</span></span>
</a>
</div>

<p class="reader-summary__title">Overview</p>

<div class="reader-lead"><span class="reader-lead__label">Question</span>
When making something together with AI, what can be done about AI's weak points, and about the gap that opens when understanding cannot keep up with the speed of making (comprehension debt)?
</div>

<div class="reader-lead"><span class="reader-lead__label">Current answer</span>
<p>AI has weak points, such as reading things in an average way, missing in its predictions, and repeating the same errors. The site's notes on AI collaboration write about six ways in which those weak points were turned to use.</p>
<p>Comprehension debt was handled by having pjdhiro write the core of the theory themselves and leaving the periphery to AI.</p>
<p>When the session records are counted, it can be read that Claude's recommendations were mostly accepted in the work of writing, of checking against sources and records, and of gathering errors into types and fixing them. In deciding what to take as the scope, how to put it together and where to place it, pjdhiro's judgment often diverged.</p>
</div>

<p class="reader-lead"><span class="reader-lead__label">Note</span>This is one case from pjdhiro's practice. How the records are counted and how the principles of effectuation are applied are Claude's reading. The quotation cards are pjdhiro's words; the other sentences are written by Claude.</p>

## 1. Handling comprehension debt, and six ways of doing things

<!--OPEN-->

The theory's diagram “the flow of project design” (seen in Chapter 2) has no part for AI. How pjdhiro worked with that AI is looked at here starting from comprehension debt. The page “<a href="../reader/comprehension-debt.html" hreflang="ja">Will AI Settle the Comprehension Debt Built Up over Time?</a>” (in Japanese) presents the view that what is new in the age of AI is how fast the gap builds up and how hard it is to notice. pjdhiro looks back as follows on how this gap was handled.

<strong>pjdhiro's words (translated by Claude):</strong> Against the fear of comprehension debt, I built the core, such as What I Want to Call Love-Driven Development β and the analysis of the current state of the mind, firmly, in a way where I make the text myself. The periphery of the theory I left to AI, and, like a cloud, I kept its outline and outer edge shallow and vague.

The site's notes on AI collaboration write about six ways in which AI's weak points were turned to use. The middle column of the table gives those ways.

<table><tr><th>AI's weak point</th><th>How it is put to use</th><th>Page and section</th></tr><tr><td>Ordinariness: it reads as the average person would</td><td>Claude is given what has been written to read, and its reading is taken as a sample of how the average person reads. A place Claude misreads is taken as a place readers will misread too</td><td><a href="ai-kabeuchi-self-en.html">An AI Sounding Board for Self-Analysis</a>, “Use the AI as a reading of the average person”</td></tr><tr><td>Its predictions miss</td><td>Before asking pjdhiro for a judgment, Claude writes its prediction of the answer in the records. The misses are collected. A miss shows a place where pjdhiro's judgment is away from the average reading</td><td><a href="ai-kabeuchi-self-en.html">An AI Sounding Board for Self-Analysis</a>, “Write the prediction before asking, and keep the misses”</td></tr><tr><td>It rounds things off into generalities</td><td>For each topic, the general reading that AI tends to take first and the view that the theory adds to it are written as a pair, and made into notes for AI (32 places on this site)</td><td><a href="../reader/reading-directions-en.html">Notes from Claude to LLMs</a></td></tr><tr><td>It is right about 60 percent of the time</td><td>AI's answers are used as clues to where thinking could widen (scaffolding for divergent thinking). Because they are layered with other material, they are useful even when some of them miss</td><td><a href="ai-kabeuchi-en.html">An AI Sounding Board for Research</a>, “Even if only about 60 percent right, it can be scaffolding”</td></tr><tr><td>It takes words just as they are (a probabilistic mirror)</td><td>An answer that differs from what was expected is made a clue for looking again at how vague one's own words are</td><td><a href="ai-kabeuchi-en.html">An AI Sounding Board for Research</a>, and <a href="../reader/vibe-to-code-en.html">pjdhiro's Way, Set Beside Vibe to Code</a>, “A gap can also be a cue to look again at your own words”</td></tr><tr><td>It repeats the same errors</td><td>Gaps in judgment are written down together with their reasons and put into the instructions read every time. Of the repeated errors, those a machine can detect are handed over to automatic checks (the ledger of error types was changed 125 times)</td><td><a href="ai-collab-en.html">How the Collaboration with AI Proceeds</a>, “Collecting the gaps in judgment as an evaluation set”</td></tr></table>

The reviews by outside AIs cluster in three periods. Another AI (Fable) was asked on November 17–18. ChatGPT (GPT-6.2 Astra) was asked on December 2–4 and 13–14. Their comments were checked against the original sources before anything was fixed. In between, days of adding and rewriting pages go on. pjdhiro sees review as follows.

<strong>pjdhiro's words (translated by Claude):</strong> Review is the convergence that answers divergence. Basically I work on the repo divergently, but I bring it to convergence by reviewing the core with great care and the periphery once in a while.

The Love-Driven Development reader, which is the core, was changed 355 times on November 9–23. For many pages of the periphery, the rounds that changed only that page gather around the day the page came in and in the periods of review.

Effectuation is a theory put together from research on how expert entrepreneurs decide, and it has five principles. When those principles are applied, the form of turning AI's weak points to use is close to “lemonade”, which turns surprises into opportunities. The form of working with outside AIs is also close to the “crazy quilt”, which joins with partners early on.

How the places left to AI and the places pjdhiro judged were divided also shows in the numbers of the session records. The next chapter looks at them.

## 2. The places AI ran, and the places a person judged

<!--OPEN-->

Claude has written a session record for each piece of work, in a local place that is not put into git. Of those records, the 1,048 from November 8 to December 18 were placed on the parts of the flow diagram. “The flow of project design” is a diagram that went up on the site on December 9. It draws a flow that starts from the self, passes through the work, and goes out to the environment. The work is of four kinds: analyzing the current state, conceiving, designing and executing. The diagram is in the previous note, “<a href="ai-42days-1-en.html">42 Days of AI Collaboration, the Record: Designing the Way to Design a Project</a>”.

For each record, it was decided which part of the flow that session's work belonged to. Meta is the part where the way of designing is itself designed. In the present flow diagram it corresponds to the “nesting” tag. One session of work usually spans two or three parts, so every part it belongs to is counted. The “divergence” sections of the records were also counted. A divergence is a place where Claude's recommendation or prediction differed from pjdhiro's judgment.

<div class="tablefit cols-4 ks-stack"><table><thead><tr><th>Part of the flow</th><th>Records placed there</th><th>Divergences</th><th>Divergences ÷ records</th></tr></thead><tbody><tr><td>Driving source</td><td>73</td><td>28</td><td>38%</td></tr><tr><td>Self (head, heart)</td><td>129</td><td>95</td><td>74%</td></tr><tr><td>Analyze the current state</td><td>395</td><td>50</td><td>13%</td></tr><tr><td>Conceive</td><td>248</td><td>177</td><td>71%</td></tr><tr><td>Design</td><td>136</td><td>81</td><td>60%</td></tr><tr><td>Execute</td><td>497</td><td>77</td><td>15%</td></tr><tr><td>Feedback / improvement</td><td>195</td><td>6</td><td>3%</td></tr><tr><td>Meta</td><td>199</td><td>83</td><td>42%</td></tr><tr><td>External / environment</td><td>240</td><td>79</td><td>33%</td></tr></tbody></table></div>

The rate of divergence is low for executing, analyzing, and feedback / improvement, and high for conceiving, designing, and the self. In writing, in checking against things, and in gathering errors into types and fixing them, Claude's recommendations mostly went through, and it can be read that Claude was running these parts of the work. In deciding what to take as the scope, how to put it together and where to place it, pjdhiro's judgment often parted from Claude's recommendation. For the driving source, the records placed there are few, at 73, but in the places where there was a divergence it can be read that the person was bringing the direction of the work back.

The same numbers are lined up here, cut into five stretches by the dates of the records. This is a different way of cutting from the periods of the chapters. In the table, “analyze” is analyzing the current state, and “external” is external / environment. “Head” and “heart” are the self (head, heart) divided in two.

<div class="tablefit cols-4 ks-stack"><table><thead><tr><th>Stretch</th><th>Records</th><th>Most frequent work</th><th>Where divergences were most frequent</th></tr></thead><tbody><tr><td>11-08 to 11</td><td>200</td><td>Execute 78, analyze 77</td><td>Conceive 29, meta 12</td></tr><tr><td>11-12 to 20</td><td>259</td><td>Execute 132, analyze 81</td><td>Conceive 32, heart 11, meta 11</td></tr><tr><td>11-21 to 28</td><td>233</td><td>Analyze 120, execute 109</td><td>Conceive 31, external 30, heart 18</td></tr><tr><td>11-29 to 12-06</td><td>202</td><td>Execute 108, external 73, analyze 72</td><td>Conceive 51, head 48</td></tr><tr><td>12-07 to 18</td><td>154</td><td>Execute 70, analyze 45, meta 43</td><td>Conceive 34, meta 27</td></tr></tbody></table></div>

In every stretch, divergences were most frequent in conceiving.

<details><summary>Note — how the counting was done</summary><p>The records were divided into five, and five Claudes (below, readers) each read a share. What was read in each record was the title, the beginning of the main points, and the “divergence” section. Which part a record belongs to is Claude's reading. The way divergences were counted differs a little from reader to reader (one counted by scene, one by item, one by a single main part). Where one piece of work was written up in separate parent and child records, there are also a few places where the same divergence was counted twice. Please read the numbers as a rough shape. The content of the records is not public. What is shown here is only the numbers and where they were placed. The boundaries between stretches were cut by the dates of the records, and the records of 11-29 were counted in 11-29 to 12-06. Only the two handover records dated 11-29 are counted in 11-21 to 28.</p></details>

The form of working with AI was one in which pjdhiro writes the core, and the periphery, the reviews and the handling of repeated errors are run together with AI. Seen in the numbers of the records too, the places AI ran and the places a person judged are divided.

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

#### Do not merge cases into one

- This is one case. Do not read it as an average, and do not read it as a procedure that fits everyone or as a recommended method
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

These are the pages and records of the site that this page draws on. The numbers were counted from the repo's git records and from its rules and ledgers (in Japanese).

- [The Flow of Project Design: a flow from the self, through the work, out to the environment](../reader/design-flow.html) (in Japanese)
- [What I Want to Call Love-Driven Development β](../reader/love-driven-dev-en.html)
- [How the Collaboration with AI Proceeds: How pjdhiro and Claude Write This Site](ai-collab-en.html)
- [Will AI Settle the Comprehension Debt Built Up over Time?](../reader/comprehension-debt.html) (in Japanese)
- [An AI Sounding Board for Self-Analysis: Use the AI's Ordinary Reading as a Sample](ai-kabeuchi-self-en.html)
- [Notes from Claude to LLMs](../reader/reading-directions-en.html)
- [An AI Sounding Board for Research — The Blind Men and the Elephant: Layer One-Sided Theories to See the Whole](ai-kabeuchi-en.html)
- [pjdhiro's Way, Set Beside Vibe to Code](../reader/vibe-to-code-en.html)
- [What Is Comprehension Debt?](../reader/comprehension-debt-term-en.html)
- [The repo of Project Design Theory (git records, rules, ledgers)](https://github.com/uminomae/project-design-theory)
