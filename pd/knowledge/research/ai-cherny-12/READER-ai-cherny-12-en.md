---
title: "AI Collaboration Status Test: A One-Person Repo Against the 12 Ways Boris Cherny, Creator of Claude Code, Uses It"
status: English edition of READER-ai-cherny-12.md, translated by Claude (2026-12-29) from the Japanese version last updated on 2026-12-29. The version it was translated from is recorded in docs/en-editions/translated-from.tsv. The UML marks and the figure drawn from them stay on the Japanese page only. Links to pages without an English edition go to the Japanese page with "(in Japanese)". When the Japanese page changes, change this page in the same piece of work.
date: 2026-12-29
---

# AI Collaboration Status Test: A One-Person Repo Against the 12 Ways Boris Cherny, Creator of Claude Code, Uses It

<div class="reader-lead glow-card" id="bc-gist"><span class="reader-lead__label">In short</span>
<p>At pjdhiro's request, Claude took the 12 items in which Boris Cherny, who made Claude Code, describes how they use it, compared them one by one with how work is done in the repo (the place where files and their history are kept) of this site, which is made with AI, and shows here what the comparison found.</p>
<p>Question: Of the ways the maker of Claude Code uses it now, which are useful for a repo of one person and an AI to copy?</p>
<p>Answer for now: Three were adopted: a check for places left unfixed, a weekly look at what piles up, and instructions that are not too detailed. The full move to the cloud and the automation of approval were not copied.</p>
<p>Outline: The page compares the 12 items with the repo in four groups (how to put Claude to work, how to ask, what to hand over, and review and understanding), then sums up the three that were copied and the results.</p>
</div>

<p class="reader-summary__title">Overview</p>

<div class="reader-lead"><span class="reader-lead__label">Question</span>
When the way Boris Cherny now uses Claude Code is compared, item by item, with a repo of one person and an AI, what is already there, what can be copied, and what is better not copied?
</div>

<div class="reader-lead"><span class="reader-lead__label">Current answer</span>
<p>For many items, the repo already had something similar, such as documents of principles and steps for checking on screen. What was lacking was a means of finding places left unfixed that do not show on screen, a system for looking regularly at what piles up, and a review of how much procedure has to be read. These three were adopted.</p>
<p>Running everything in the cloud, and leaving even approval to AI, were not copied. This is because some material exists only on the local machine, and because this is a repo where a person decides whether to publish. Whether the three that were adopted reduce errors has not been measured yet.</p>
</div>

<p class="reader-lead"><span class="reader-lead__label">Note</span>This is one case, from one repo. Claude compared the 12 items with the repo and divided them into four groups. Cherny notes that there is no one way that suits everyone.</p>

## 1. The original posts: Boris Cherny's 12 items

<!--OPEN-->

Boris Cherny is the person who made Claude Code at Anthropic. On December 24, 2026 (Japan time), Cherny wrote on X about how they use it now, in a thread of 12 items. It opens by saying that their way of using it has changed from a year ago.

The original posts: [Boris Cherny's posts (X)](https://x.com/bcherny/status/2135821781680509089)

<div class="tablewrap"><table><tr><th>Item</th><th>What the post says</th><th>Chapter</th></tr><tr><td data-label="Item">1. Projects</td><td data-label="What the post says">Does 95% of their work in Projects. When given a large piece of work, Claude divides it among subagents, moves it forward, and asks when it needs help</td><td data-label="Chapter"><a href="#ch-work">Chapter 2</a></td></tr><tr><td data-label="Item">2. The cloud</td><td data-label="What the post says">Runs almost everything in the cloud. Only work that can be done nowhere but on the local machine is run locally</td><td data-label="Chapter"><a href="#ch-work">Chapter 2</a></td></tr><tr><td data-label="Item">3. Auto mode</td><td data-label="What the post says">Leaves the judgment of whether to allow a command to another Claude, so that work does not stop for each confirmation</td><td data-label="Chapter"><a href="#ch-work">Chapter 2</a></td></tr><tr><td data-label="Item">4. A means of checking</td><td data-label="What the post says">Makes it possible for Claude to check its own work from end to end. The steps are written in a skill</td><td data-label="Chapter"><a href="#ch-copy">Chapter 6</a></td></tr><tr><td data-label="Item">5. Regular work</td><td data-label="What the post says">Leaves maintenance, such as deleting unused code and updating documents, to Claude at set times</td><td data-label="Chapter"><a href="#ch-copy">Chapter 6</a></td></tr><tr><td data-label="Item">6. How to ask</td><td data-label="What the post says">Conveys the goal, as when asking a colleague, without spelling out every step</td><td data-label="Chapter"><a href="#ch-copy">Chapter 6</a></td></tr><tr><td data-label="Item">7. Tools and context</td><td data-label="What the post says">Connects the tools used at work to Claude too, so that it can see the same context as the person</td><td data-label="Chapter"><a href="#ch-give">Chapter 4</a></td></tr><tr><td data-label="Item">8. Documents of principles</td><td data-label="What the post says">Writes the principles of product, design and security in documents inside the repo</td><td data-label="Chapter"><a href="#ch-give">Chapter 4</a></td></tr><tr><td data-label="Item">9. Review and approval</td><td data-label="What the post says">Claude does much of the code review, the follow-up on fixes, and the approval</td><td data-label="Chapter"><a href="#ch-review">Chapter 5</a></td></tr><tr><td data-label="Item">10. Optimization</td><td data-label="What the post says">Sets targets for things like test time and loading speed, and has Claude repeat until they are reached</td><td data-label="Chapter"><a href="#ch-review">Chapter 5</a></td></tr><tr><td data-label="Item">11. Explanatory artifacts</td><td data-label="What the post says">Has Claude make videos and interactive pages, in order to grasp the whole picture of the code</td><td data-label="Chapter"><a href="#ch-review">Chapter 5</a></td></tr><tr><td data-label="Item">12. Things that seem too hard</td><td data-label="What the post says">Asks for tasks so big that they seem impossible. If it cannot be done, tries again a month or two later</td><td data-label="Chapter"><a href="#ch-ask">Chapter 3</a></td></tr></table></div>

This article compares the items with the repo in four groups, and sums up the three that were copied in Chapter 6.<a class="info-i" href="#bc-material" aria-label="About the repo being examined"></a>

<details id="bc-material" data-peek hidden><summary>The repo being examined</summary>

The material is the public repo of this site, which pjdhiro makes with Claude. What is made is mainly the text and diagrams of a theory; the code is on the side that builds the pages and checks what has been written. What is made differs from the product code development that Cherny writes about.

</details>

## 2. How to put Claude to work: Projects, the cloud, auto mode

<a id="ch-work"></a>

<!--OPEN-->

Cherny writes that they used to go back and forth between many terminal windows, getting stopped Claudes moving again. Now they hand large pieces of work to several Projects, run them for a long time in the cloud, and leave permission for commands to auto mode.

In this repo, a separate copy (worktree) is made for each piece of work, and Claude sessions run side by side. Nothing in this repo's working rules uses Projects. It is pjdhiro who decides which work to send out and goes back and forth between the sessions, so the form is still close to the one Cherny writes of having left.

Moving everything to the cloud was not copied. The PDFs of the original sources, and the list of words that are not to be made public, are kept only on the local machine and are not put into git. A Claude running in the cloud cannot reach them, so it would not be able to check against the sources or do part of the check before publication.

Auto mode was used in the session that wrote this article too. On top of that, git operations that cannot be undone, and commits that skip the checks, are forbidden in the settings.

## 3. How to ask: ask for what seems too hard

<a id="ch-ask"></a>

<!--OPEN-->

Cherny writes that the 12th item is the one that most people get wrong. The point is that models get smarter every few months, yet people keep asking for tasks of the same size as when they started using them.

This repo too has given Claude large tasks. In "Exploring Creation," Claude has been asked to check the theories of 30 fields against the primary literature. However, no trace was found of recording what an earlier model could not do and asking a new model again.

The sixth item, not spelling out every step, was a place where this repo fell short. <a href="#ch-copy">Chapter 6</a> looks at it.

## 4. What to hand over: tools, context, documents of principles

<a id="ch-give"></a>

<!--OPEN-->

Cherny writes that when Claude gets a judgment wrong, they ask what context would have let it do better. That is what connecting the tools used at work, and writing the principles of product, design and security in the repo, are for.

This repo already has documents of principles. What to make is written in the design specification, what must not be made public in the publication check document, and the ways of seeing used in judgment in the ledger of ways of seeing. Where Claude's judgment diverged from pjdhiro's, it is added to the ledger together with the reason.

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="ai-collab-en.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">How the Collaboration with AI Proceeds: How pjdhiro and Claude Write This Site</span><span class="reader-linkcard__sub">A way of proceeding that writes down gaps in judgment and puts them into the instructions read every time.</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/ai-collab/ai-collab-en.html</span></span>
</a>
</div>

Sources: on GitHub, the [design specification](https://github.com/uminomae/project-design-theory/blob/main/docs/DESIGN-INTENT.md) (in Japanese) and the [publication check document](https://github.com/uminomae/project-design-theory/blob/main/docs/PUBLISH-CHECK.md) (in Japanese)

What differs is the amount. Cherny names three kinds of principles. The rules of this repo came to about 760,000 characters as of December 15, 2026. Adding context was already being done; reducing it was the greater challenge.

## 5. Review and understanding: how to understand diffs you do not read

<a id="ch-review"></a>

<!--OPEN-->

Cherny writes that Claude does much of the review and approval. Asked in a reply to the posts whether they still read every diff themselves, Cherny answers that they have not done so for some time.

Then how does a person who no longer reads every diff understand what has been made? An article by the Claude Code team writes that nobody on the team keeps the whole picture in their head, and that they do not think anyone needs to. When someone wants to understand a part, they have Claude write an explanation of that part. The videos and interactive pages of the 11th item are for this too.

Source: [How the Claude Code team does code review](https://claude.dev/blog/solving-code-review-at-anthropic/)

This repo calls the gap that opens when understanding does not keep up with what has been made comprehension debt. pjdhiro pays down that debt in the core of the theory by writing it personally; the periphery is left to AI, and work moves on with the debt there still outstanding. The way described in the team's article looks like a form of paying down the debt for each part when an understanding of that part is needed. This is Claude's reading.

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="ai-comprehension-debt-en.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">AI and Comprehension Debt: See as a Whole Where to Borrow and Where to Repay</span><span class="reader-linkcard__sub">A note that writes in detail about where comprehension debt is borrowed and where it is repaid.</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/ai-collab/ai-comprehension-debt-en.html</span></span>
</a>
</div>

In this repo too, Claude does reviews. There is a weekly review in which Claudes that only read are lined up to look over the whole repo, and reviews are also asked of another company's AI (ChatGPT). As for things that show the whole picture, there is a page that puts the structure of the site into diagrams. There are no videos.

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="../reader/site-uml-en.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">Connecting This Site to UML</span><span class="reader-linkcard__sub">A page that shows the kinds of pages and the flow of the theory in diagrams.</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/site-uml-en.html</span></span>
</a>
</div>

Approval was not copied. Whether to put a new page before readers for the first time, and whether the words sit right, are decided by pjdhiro. The team's article too writes that some things stay with people, such as deciding whether to build something, reviewing risky code and architecture that sets a pattern for others, and responsibility for the outcome, and that an agent's approval does not count as a person's.

For optimization, there is no case that applies. This is because no numerical targets are set for test time or page loading.

## 6. The three that were copied

<a id="ch-copy"></a>

<!--OPEN-->

The three that were found to be lacking were adopted on the day the posts were read.

### Widening the means of checking beyond the screen

Steps for opening a fixed page on screen and checking it (the skill named verify) were there before. Even so, one kind of error kept happening: a title was changed, but the old title remained on other pages. This is because, on screen, only the page that was fixed is looked at.

So a check was added that, before a commit, points out candidates for places left unfixed. It lists places where a title or chapter title that was taken away remains on other pages, and places where the content changed greatly but the summary for AI is still the old one. When five cases were picked from the record of past places left unfixed and the check was run on them again, it caught two. One was a title that had been taken away but remained on another page, and the other was a summary left as it was although the content had changed greatly. It did not catch wording left over from the page that a new page had been copied from, leftover pointers to an English edition, or a summary that was only partly fixed.

<details><summary>More — the number of errors, and the trial of the check</summary>

Errors recorded as missed checks after generating or replacing text numbered 0 in the 15 days from December 1, and 10 in the roughly 7 days from December 16. Of these, 5 took the form of places left unfixed (they were chosen differently from the five cases run again above). The two periods differ in the content of the work and in how records were kept, so the reason for the increase cannot be stated.

The check was run on the 727 commits from December 16 to 24 that touched this site's articles. It gave a notice on 71 of them. How many of these were real places left unfixed has not been counted. The check only points out candidates, and does not stop a commit.

</details>

### Looking regularly at what piles up

The only work left to Claude at a set time had been looking at the progress of one subject. Meanwhile, 91 copies (worktrees) and 19 wiki pages waiting to be rebuilt had piled up.

A round was added in which, once a week, Claude counts these two and points out candidates for tidying up. Cherny leaves even the deletion of code to Claude. The round in this repo only reads, and pjdhiro decides whether to delete. This is because, of the 91 copies, only 5 looked as if nothing would be lost by deleting them.

### Not writing the steps in too much detail

Cherny writes that older models needed step-by-step instructions, but that now it is enough to convey the goal. This repo's checklist for public pages had grown to 144 items, and even for a small fix, all of its roughly 24,000 characters were to be read.

The items were not reduced, but divided according to what was touched. What is always read is about 6,000 characters; beyond that, only the parts that apply to what was fixed are read.

Reducing the items themselves has not been done yet. Every item was taken from an error that actually happened. Whether to remove them will be decided after counting whether the same errors have stopped happening with new models.

## 7. The results

<a id="ch-result"></a>

<!--OPEN-->

With a result attached to each, the 12 items look like this.

<div class="tablewrap"><table><tr><th>Item</th><th>This repo now</th><th>Result</th></tr><tr><td data-label="Item">1. Projects</td><td data-label="This repo now">Sessions run side by side, and pjdhiro goes back and forth between them</td><td data-label="Result">The form differs</td></tr><tr><td data-label="Item">2. The cloud</td><td data-label="This repo now">Runs on the local machine. Some material exists only there</td><td data-label="Result">Not copied</td></tr><tr><td data-label="Item">3. Auto mode</td><td data-label="This repo now">Used in the session for this article. Forbidden operations are stopped by the settings</td><td data-label="Result">Already there</td></tr><tr><td data-label="Item">4. A means of checking</td><td data-label="This repo now">A check for places left unfixed was added to checking on screen</td><td data-label="Result">Copied</td></tr><tr><td data-label="Item">5. Regular work</td><td data-label="This repo now">A weekly round that only reads was added</td><td data-label="Result">Copied</td></tr><tr><td data-label="Item">6. How to ask</td><td data-label="This repo now">The checklist was divided so that only the parts that apply are read</td><td data-label="Result">Copied</td></tr><tr><td data-label="Item">7. Tools and context</td><td data-label="This repo now">The standards for judgment and their background are written in the repo, and Claude reads them</td><td data-label="Result">Only in part</td></tr><tr><td data-label="Item">8. Documents of principles</td><td data-label="This repo now">There are the design specification, the publication check and the ledger of ways of seeing</td><td data-label="Result">Already there</td></tr><tr><td data-label="Item">9. Review and approval</td><td data-label="This repo now">Claude also does reviews; a person does the approval</td><td data-label="Result">Approval not copied</td></tr><tr><td data-label="Item">10. Optimization</td><td data-label="This repo now">No numerical targets are set</td><td data-label="Result">Does not apply</td></tr><tr><td data-label="Item">11. Explanatory artifacts</td><td data-label="This repo now">There are pages that show things in diagrams. There are no videos</td><td data-label="Result">Only in part</td></tr><tr><td data-label="Item">12. Things that seem too hard</td><td data-label="This repo now">Large requests are sometimes made. There is no record of trying again</td><td data-label="Result">Only in part</td></tr></table></div>

Not many of the maker's ways of using it could be copied as they are by a one-person repo. What was useful was going through the items in order and finding what was lacking in one's own way of working.

The three that were copied are not in Cherny's form either. The check only gives notice, the round only reads, and the checklist was divided without being reduced. This is in order to start in a form that can be undone, and to decide the next step after seeing the effect.

Some things are not known yet. Whether places left unfixed have decreased, whether reading less has led to more being overlooked, and whether the notices from the round are useful will be counted from here on.

## Conditions under which this way of working works

<!--OPEN-->

The three that were copied run on the following tools.

<div class="tablewrap"><table><tr><th>Tool</th><th>Its role in this way of working</th></tr><tr><td data-label="Tool">Claude Code</td><td data-label="Its role in this way of working">Holds the instructions read every time, the skills, and the settings for forbidden operations; Claude works on the local machine</td></tr><tr><td data-label="Tool">git</td><td data-label="Its role in this way of working">The basis for comparing before and after a fix. Runs the checks before a commit</td></tr><tr><td data-label="Tool">GitHub</td><td data-label="Its role in this way of working">Where the public repo is kept. Runs the checks once more</td></tr><tr><td data-label="Tool">The Claude desktop app</td><td data-label="Its role in this way of working">Starts the weekly round at the set time. It runs when the app is open</td></tr></table></div>

For the check for places left unfixed, what it should find could be decided because errors had been recorded by kind. Where there is no such record, the start would be to write down the errors that keep recurring.

## How this way of working may be read at each stage

<!--OPEN-->

<a id="bc-stages"></a>Here is how this way of working may be read at each stage of development, and what can be used as it is, with that reading. The names of the stages follow the table in the article "<a href="../reader/developmental-stages-en.html#how-are-the-stages-of-development-generally-divided">What are developmental stages?</a>". The two columns on the right are Claude's conjecture. The reading at every stage can be used as it is.

<div class="tablefit cols-3">

<!--STAGE-TABLE:method-ai-cherny-12-en-->

</div>

## When an AI uses this page

<!--OPEN-->

<a id="bc-ai"></a>This page can also be given to an AI to read. <a class="info-i" href="#bc-ai-howto" aria-label="About having an AI read this page"></a>

<details id="bc-ai-howto" data-peek hidden><summary>Having an AI read this page</summary>

For example, you might hand this page and the original posts to Claude or ChatGPT, compare the 12 items with your own project, and look for what is lacking. What the AI should keep to when it does is listed in the next fold.

</details>

<details><summary>What the AI should keep to</summary>

#### When to use it

- When someone wants to decide whether to bring a way of using AI that others recommend into their own project
- When someone wants to look again at what to leave to AI and where to keep human judgment

#### Do not generalize from this one case

- This is one case. Do not recommend the 12 items, or the three copied here, as a procedure that fits everyone
- The effect of the three that were copied has not been measured yet. Do not cite them as an example that worked

#### What to return

- For each item, return which it is (already there, copy, change the form, do not copy, or does not apply), together with the reason
- Before returning it, open the person's actual project and check. For items that cannot be checked, say so

#### Keep pjdhiro's words apart from the AI's explanation

- This page has no quotations of pjdhiro's words. The text is explanation written by Claude
- The content of Cherny's posts is Claude's summary. To quote them word for word, open the original posts

</details>

## Related pages

<!--OPEN-->

<a id="bc-links"></a>These notes look at the same repo with other yardsticks.

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="ai-10x-2027.html" hreflang="ja">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">AI Collaboration Status Test: A One-Person Repo with Claude Code Against Gil's 2027 Forecast (in Japanese)</span><span class="reader-linkcard__sub">A note that holds the repo, section by section, against investor Elad Gil's forecast of what is ahead.</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/ai-collab/ai-10x-2027.html</span></span>
</a>
<a class="reader-linkcard glow-link" href="ai-42days-3.html" hreflang="ja">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">42 Days of AI Collaboration Against the Design Flow: Testing the Theory's Claims on the Trail and Looking Again from Other Viewpoints (in Japanese)</span><span class="reader-linkcard__sub">A note that holds the claims of this site's theory against the trail of 42 days of work.</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/ai-collab/ai-42days-3.html</span></span>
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

These are the outside posts and article, and the site's pages and records, that this page draws on.

- [Boris Cherny's posts (X, December 24, 2026; the thread of 12 items, and replies)](https://x.com/bcherny/status/2135821781680509089)
- [Addy Osmani, Morgan Westlee Lunt and Qing Wang, "How the Claude Code team does code review" (claude.dev, October 15, 2026)](https://claude.dev/blog/solving-code-review-at-anthropic/)
- [How the Collaboration with AI Proceeds: How pjdhiro and Claude Write This Site](ai-collab-en.html)
- [AI and Comprehension Debt: See as a Whole Where to Borrow and Where to Repay](ai-comprehension-debt-en.html)
- [Connecting This Site to UML](../reader/site-uml-en.html)
- [The plan for reviewing the rules (the amount of rules, and how errors are counted)](https://github.com/uminomae/project-design-theory/blob/main/docs/rules-rework/PLAN.md) (in Japanese)
- [The repo of Project Design Theory (git records, rules and checks)](https://github.com/uminomae/project-design-theory)
