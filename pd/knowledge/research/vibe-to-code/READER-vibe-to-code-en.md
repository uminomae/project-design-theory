---
title: "pjdhiro's Way, Set Beside Vibe to Code"
status: English edition of READER-vibe-to-code.md, translated by Claude (2026-12-29, brought up to date on 2027-01-01) from the Japanese version last updated on 2026-12-30. The version it was translated from is recorded in docs/en-editions/translated-from.tsv. The UML marks and the figure drawn from them stay on the Japanese page only. Links to pages without an English edition go to the Japanese page with "(in Japanese)". When the Japanese page changes, change this page in the same piece of work.
date: 2026-12-29
---

# pjdhiro's Way, Set Beside Vibe to Code

<div class="reader-lead glow-card" id="vc-gist"><span class="reader-lead__label">In short</span>
<p>On this page Claude brings together pjdhiro's views and sets pjdhiro's way of working beside "Vibe to Code", a paper by Sato that studied designers in dialogue with a generative AI, using the paper as the point of comparison.</p>
<p>Question: what can be seen of pjdhiro's way of working when it is set beside the work of other people who put their intent into words in dialogue with a generative AI?</p>
<p>Answer for now: there are six places that look like overlaps, and the largest difference is that the paper does not ask what drives people (the driving source).</p>
<p>Outline: the page starts from the reason for setting the two side by side, reads what the paper studied and how, lines up six places that overlap and four that look like different faces, and goes on to what can be seen by lining them up.</p>
</div>

<p class="reader-summary__title">Overview</p>

<div class="reader-lead"><span class="reader-lead__label">Question</span>
What can be seen of pjdhiro's way of working when it is set beside the work of other people who, in dialogue with a generative AI, put into words what is not yet in words?
</div>

<div class="reader-lead"><span class="reader-lead__label">Current answer</span>
These look like overlaps: treating gaps with the AI as cues and not as things to repair; going back and forth between vague words and concrete words; having the AI put out the proposals while people keep the final decision; aligning what the words mean first when a conversation does not mesh; putting into words, within dialogue, what is not yet in words; and writing first the conditions under which something holds and the one case that does not fit. The places that look different can, it seems, all be lined up as faces of the same thing seen from different positions. The paper looks from outside at 30 minutes of five people, and pjdhiro records from inside more than a year of their own. The difference that looks largest is that the paper does not ask what drives people (the driving source), and that may be the very question pjdhiro is pursuing.
</div>

<p class="reader-lead"><span class="reader-lead__label">Caution</span>The paper does not mention pjdhiro. Setting the two side by side is Claude's reading. Apart from the words quoted in the original English, what the paper says is given here in Claude's words.</p>

## Why set it beside the work of other people?

<a id="vc-why"></a>When pjdhiro found this paper, they wrote the following and asked Claude to look into it.

<strong>pjdhiro's view (translated by Claude):</strong> I think the way of working resembles mine. I'd like to contrast the two.

After Claude had read the paper and lined up the two ways of working, pjdhiro said this about how to place this work.

<strong>pjdhiro's view (translated by Claude):</strong> I think this is work with a metacognitive position, for when I look objectively at my very way of making this repo. By contrast, it points to my way of working. Within the differences from others.

pjdhiro has been writing about their own way in the reader "[What I Want to Call Love-Driven Development β](love-driven-dev-en.html)". The material placed on pjdhiro's side on this page is drawn mainly from the chapter pages split off from that page and from "[How the Collaboration with AI Proceeds](../ai-collab/ai-collab-en.html)". There are parts of oneself that are hard to see from one's own side alone. Set beside someone else who is doing something similar, what is the same and what is different may become visible a little from outside.

## What did the paper study, and how?

<a id="vc-paper"></a>The paper is an exploratory qualitative study written by Sato, D., of the graduate school of knowledge science at the Japan Advanced Institute of Science and Technology (JAIST). It was placed on Jxiv, the preprint server of JST, in August 2026.

Its question concerns the stage that a theory of organizational knowledge (the SECI model of Ikujiro Nonaka and Hirotaka Takeuchi) calls "externalization", that is, the stage of putting into words knowledge that is hard to put into words (tacit knowledge). It asks how dialogue with a generative AI changes that stage.

Five designers with 11 to 20 years of practice in UI/UX were asked to make the section at the top of a web page in 30 minutes, giving a generative AI tool (Figma Make) nothing but written instructions in Japanese. While they worked they were asked to say aloud what they were thinking (think-aloud), and those words were analyzed.

What it found is mainly three things.

- When the mood or tone of the output was off from what they expected, people often looked again at their own words, asking what they had wanted to say (this was less common when the gap was in structure).
- The experienced designers did not only make their instructions finer. They switched to a form of consultation, such as asking for three options, and kept the final decision for themselves.
- After narrowing down as far as color codes and numerical sizes, the experienced designers deliberately went back to vague words, such as asking for more of the momentum of a startup, searched again, and then narrowed down again. The paper calls this Strategic Oscillation.

There was one person who said they felt like giving up by now, and who gradually lost the will to go on with the work (the paper treats this as a case of disengagement). That person kept adding details of operation, such as numerical specifications, and kept placing the cause of things not going well on the side of the AI's understanding. What that person meant by "LP" (landing page) and what the AI took it to mean never came to match.

<details><summary>More — key sentences of the paper</summary>

- A gap is not necessarily a failure: "such deviations are not necessarily “failures.” Rather, they can function as “cues”" (p.3).
- Gaps in mood and deep reflection: in rounds where only meaning, mood or tone was off, reflection on one's own words and premises appeared in 7 out of 10; in rounds where only structure, layout or technical detail was off, in 1 out of 6 (Table 9, p.37). The paper says that it cannot speak of cause, and that this is a descriptive tendency (p.38). A representative remark, made by one of the participants, is "Actually, what did I mean by ‘modern’?" (p.30).
- Going back is searching again: the return to vague words after reaching numbers worked not as a retreat but as an "exploration restart" (p.44). The participant with 20 years of experience said that going back and forth several times to raise the precision suits them better than settling the details from the start (p.46).
- A “probabilistic mirror”: the AI does not empathize and guess. It takes the words as they are and returns an output interpreted by probability. The person using it is therefore made to face the vagueness and the unspoken premises of their own words (pp.47–48). However, in the one person whose basic concept of the task was not aligned with the AI, this mirroring did not occur (pp.47–48).
- The conclusion: if tacit knowledge is "knowledge that cannot be verbalized without dialogue with an appropriate other", then AI, precisely because it cannot be predicted, may become a catalyst for reflection that dialogue between people alone does not reach (p.58).

</details>

<details><summary>Sources</summary>

Sato, D. (2026). Vibe to Code: Elucidating Strategic Oscillation of Tacit Knowledge in Generative AI Design Workflows — An Exploratory Qualitative Study. Jxiv ([DOI](https://doi.org/10.51094/jxiv.5731); [the Jxiv page](https://jxiv.jst.go.jp/index.php/jxiv/preprint/view/5731); checked in the text of the PDF of version 2 [2026-08-17, the manuscript before peer review as submitted to a journal]; CC BY-NC-ND 4.0). The same study appears under a changed title in the *International Journal of Human–Computer Interaction* (2026, ["From Vibe to Code—and Back"](https://doi.org/10.1080/10447318.2026.2755250)). What this page read is the Jxiv version.

</details>

## Where do they look like they overlap?

<a id="vc-common"></a>When what the paper found is set beside the way pjdhiro has been making this site, six places look like overlaps.

### Treating gaps as cues, not as things to repair

<a id="vc-gap"></a>In the paper, the AI's output being off from what was expected became the occasion for looking again at one's own words.

pjdhiro has reviewed what Claude writes and has written down, together with the reasons, the places where pjdhiro's judgment and Claude's judgment diverged ("[How the Collaboration with AI Proceeds](../ai-collab/ai-collab-en.html)"). What was written down goes into the instructions that Claude reads every time before starting to write. The gaps are treated less as something to erase than as material for the next judgment.

Love-Driven Development also sees the collision of different things as indispensable to the shape in which things are born ("[What shape does creation take?](ldd-creation-en.html)").

### Going back and forth between vague words and concrete words

<a id="vc-oscillation"></a>The experienced designers in the paper narrowed down to the concrete, then deliberately went back to vague words and searched again.

pjdhiro likens the way development proceeds to depth-first search.

<strong>pjdhiro's view (translated by Claude):</strong> The image is like a depth-first search algorithm. I think there is something like exhaustive search that assumes misses. It isn't perfect.

It is the form of going on to a dead end, coming back, and searching for the next path ("[Love-Driven Development: Connecting the Word “Development” to This Theory](ldd-development-en.html#ldd-development-when)"). In words, too, the core term of Love-Driven Development is left vague as what pjdhiro wants to call Love, and the words that point to it are likened to a finger pointing at the moon ([the parable of the finger pointing at the moon](ldd-concept-en.html#ldd-finger)). On the other hand, the instructions given to Claude are put into words in fine detail. A term held vague and sentences narrowed down finely seem to stand side by side within the same work.

### Having the AI put out proposals, and leaving the final decision to people

<a id="vc-consult"></a>The experienced designers in the paper switched to a form of consultation, asking for three options, and kept the choice for themselves. The participant with 20 years of experience was at first reluctant to switch, wanting to convey accurately what was in their head. The paper writes that an orientation toward control that comes from long experience ("control orientation") can also become a wall against that switch (p.42).

On this site, too, Claude researches and puts out proposals ("[How the Collaboration with AI Proceeds](../ai-collab/ai-collab-en.html)"). Love-Driven Development does not take the form of a procedure, because it comes from the view of dealing with things that cannot all be controlled (the chapter "[Is Love-Driven Development the name of a method?](ldd-concept-en.html#ldd-development-name)"). It may be looking at the same place as the paper does when it says that an orientation toward control can also become a wall.

### When a conversation does not mesh, aligning what the words mean first

<a id="vc-align"></a>The participant who lost the will to go on kept adding numbers while what they and the AI meant by "LP" still did not match. The paper puts forward, as a provisional proposition, that aligning what the words mean (the concepts) is needed before aligning the operations (p.48).

The reason pjdhiro went looking for words in various fields, such as physics, psychology and management studies, was also that conversations did not mesh.

<strong>pjdhiro's view (translated by Claude):</strong> Going to look in various fields was probably partly intellectual curiosity, and partly being drawn in like gravity, but the big thing was being troubled when conversations did not mesh. Because it got in the way, I looked for a common vocabulary; that is the background.

("[Why did pjdhiro go looking in many fields?](love-trajectory-en.html#lt-fields)")

### Putting into words, within dialogue, what is not yet in words

<a id="vc-tacit"></a>The paper concludes that, if tacit knowledge is knowledge that cannot be put into words without dialogue with an appropriate other, then AI, precisely because it cannot be predicted, may become a catalyst for reflection.

pjdhiro likens the work of this past year and more to an app called me.

<strong>pjdhiro's words (translated by Claude):</strong> It was work that could also be described as: the app called me was a black box, and I coded its behavior and functions in a new language as quality tests.

("[A Year of Making the App Called Me Readable](love-trajectory-en.html#lt-line)"). It is the work of putting into words, from its behavior, a self whose inside cannot be seen. An article on pjdhiro's blog (what pjdhiro observed, put into an article by Claude) also says that, since teaming up with AI, "I became 'the one who conveys intent'" (translated by Claude; [For those who use SaaS for knowledge management](https://uminomae.github.io/pjdhiro/20260210-llm-knowledge-management/), in Japanese).

### Writing first the conditions under which it holds, and the one case that does not fit

<a id="vc-conditions"></a>The paper first writes the conditions under which its own framework does not hold: when the AI's output is not off; when the habit or the ability to reflect is lacking, so that it is hard to proceed; when what the words mean cannot be shared (a provisional condition from one person's case); and outside Japanese, where the paper's way of sorting words by how fine-grained they are has not been checked. It states that this is not a model of the mind that holds everywhere (pp.11–12). It also goes deeply into the case of the one person who lost the will to go on, examining other explanations one by one in a table (pp.50–53).

Love-Driven Development carries a β in its title and is put as what pjdhiro wants to call Love, without asserting it outright. The papers it refers to are also placed as scaffolding for viewpoints, not to prove a claim ("[How the Collaboration with AI Proceeds](../ai-collab/ai-collab-en.html)").

<strong>pjdhiro's view (translated by Claude):</strong> I refer to various papers, but not to prove a claim; it's more that I prepare them because they might be useful as scaffolding for viewpoints and understanding.

The stance of putting conditions and limits first looks common to the two.

## Places that look like another face of the same thing

<a id="vc-faces"></a>The places that look different are also lined up as faces of the same thing seen from different positions, not by which is better.

### From outside, five people for 30 minutes; from inside, one person for more than a year

<a id="vc-outside-inside"></a>The paper looks at other people's work from outside, with two researchers assigning codes to the words spoken aloud and to the interviews held afterward.

pjdhiro looks at their own work from inside. The record of it (the history of changes, and the rules in which the gaps in judgment are written in general form) remains in this site's public place, and the course of the year can also be read on another page ("[A Year of Making the App Called Me Readable](love-trajectory-en.html)"). It can also be read this way: the loop that the paper watched from outside for 30 minutes at a time is one that pjdhiro has kept going through in their own work for more than a year, and recorded.

### What the mirror reflects

<a id="vc-mirror"></a>The paper called AI a “probabilistic mirror”. It means that, because the AI does not empathize and takes words as they are, the person using it is made to face the vagueness of their own words.

In the way this site is made, one more thing seems to be reflected in the mirror. pjdhiro sees Claude as an imitation of human beings, and sees that what Claude misunderstands, readers will also misunderstand with high probability, and so also uses Claude in the role of reviewer (2-8 of "[pjdhiro's views and ways of judging](https://github.com/uminomae/project-design-theory/blob/main/docs/rules/stance.md)" in this site's rules, in Japanese). The mirror may be reflecting both the vagueness of one's own words and the misreadings of other people.

### The area given to AI

<a id="vc-roles"></a>At the end of the paper, its author discloses that AI (Claude) was used only for editing the English manuscript (grammar, phrasing, formatting), and that the analysis, theory and interpretation are the author's own (p.58).

On this site, Claude researches and writes the body text, and pjdhiro's words are shown separately in quoted cards ("[How the Collaboration with AI Proceeds](../ai-collab/ai-collab-en.html)"). The area given to AI differs in breadth, but both are written in a form that lets the reader see who did what.

### Where to place the cause of a gap

<a id="vc-attribution"></a>In the paper, the four people for whom it went well placed the cause of the gaps on the side of their own words, and the one who lost the will to go on kept placing it on the side of the AI's understanding (p.44).

In pjdhiro's way, the gaps written down are named on the AI's side, as errors in what Claude wrote. What gets corrected, however, is the instructions that pjdhiro gives Claude every time. This is likened to a regression test: human judgment is written as the expected output, and it is checked whether an error corrected before is being repeated ("[How the Collaboration with AI Proceeds](../ai-collab/ai-collab-en.html)").

The cause does not seem to be placed on one side only, inside or outside; the work seems to turn with it placed on both. pjdhiro looks back as follows on entrusting their arguments to AI.

<strong>pjdhiro's view (translated by Claude):</strong> For me, this year of collaborating with AI was exactly a sense of reassurance between me and a boundless AI, the brain of the world. Connected by an umbilical cord, entrusting my arguments with reassurance.

("[How do reassurance and dependence differ from trust?](trust-en.html#ldd-safety)")

## What can be seen by lining them up?

<a id="vc-answer"></a>The paper's framework is a loop: expecting, running into a gap, reflecting, changing (ECRT). Read through the five stages of creation (field, wave, edge, vortex, bundle), running into a gap looks like the edge, where different things meet, and the words after the change look like the vortex. It may be possible to read it as one small change, from the self before noticing to the self that has noticed, happening again and again within the 30 minutes.

The paper writes of this under the name "externalization", the putting into words of tacit knowledge. It writes that the reasons the experienced designers switched to a form of consultation differed from person to person. One said that it was faster, and another said that the AI might have more options (pp.41–42).

But what drives people to this work in the first place is not part of the paper's question. That is the question of the driving source, which Love-Driven Development is pursuing, and it is where the two ways look furthest apart.

One more thing: the paper's conclusion goes as far as suggesting that AI may serve as a catalyst for reflection that dialogue between people alone does not reach. In pjdhiro's way, a public record that the two of them read and write (this site and the history of its changes) is placed between pjdhiro and Claude.

pjdhiro sees that the repo remembers, that they may be reading and rebuilding the memory inside themself, and that this resembles Claude, which does not remember across sessions (1-2 of "[pjdhiro's views and ways of judging](https://github.com/uminomae/project-design-theory/blob/main/docs/rules/stance.md)" in this site's rules, in Japanese). It also seems possible to see it as a third thing, the record, being added to dialogue with an other.

## Method and sources

<a id="vc-method"></a>Claude read version 2 of the paper on Jxiv (65 pages in all) in the text of the PDF, and noted down the method and the findings with page numbers. Claude then drew the material on the side of pjdhiro's way from the chapter pages split off from "[What I Want to Call Love-Driven Development β](love-driven-dev-en.html)", "How the Collaboration with AI Proceeds", the page on the course of the year, "What Is Trust", this site's rules and pjdhiro's blog, and lined up the places that look similar first and the places that look different after. The way of lining them up and the reading are Claude's.

<details><summary>Sources</summary>

- Sato, D. (2026). Vibe to Code: Elucidating Strategic Oscillation of Tacit Knowledge in Generative AI Design Workflows — An Exploratory Qualitative Study. Jxiv ([DOI](https://doi.org/10.51094/jxiv.5731); checked in the text of the PDF of version 2; CC BY-NC-ND 4.0)
- pjdhiro, 「ナレッジ管理に SaaS を使っている方へ」 (For those who use SaaS for knowledge management; 2026-02-10, [pjdhiro's blog](https://uminomae.github.io/pjdhiro/20260210-llm-knowledge-management/), in Japanese)

</details>
