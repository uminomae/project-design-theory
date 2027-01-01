---
title: "Connecting Test-Driven Development to “Naive Test-Driven Development”"
status: English edition of READER-project-tdd.md, translated by Claude (2027-01-01) from the Japanese version last updated on 2026-12-30. The version it was translated from is recorded in docs/en-editions/translated-from.tsv. The UML marks and the figure drawn from them stay on the Japanese page only. Links to pages without an English edition go to the Japanese page with "(in Japanese)". When the Japanese page changes, change this page in the same piece of work.
date: 2027-01-01
---

# Connecting Test-Driven Development to “Naive Test-Driven Development”

<div class="reader-lead glow-card" id="ptd-gist"><span class="reader-lead__label">In short</span>
<p>At pjdhiro's request, Claude explains on this page why a way of making things for which a test cannot be written beforehand, checking one thing at a time as in test-driven development, is called “naive test-driven development (test-driven development in which human judgment is the test).”</p>
<p>Question: can it still be called test-driven development when making something such as a diagram or wording, where it is impossible to write down in advance what would make it right?</p>
<p>Answer for now: this site will call it that. The person who judges whether it fits is there before anything is made, so this site takes that person's judgment as the test and calls the approach “naive test-driven development.”</p>
<p>Outline: the page defines the terms, shows the names of three ways of proceeding and where accounts from elsewhere fit in tables, applies them to the facade pattern, and looks at how people and tests guide design together before turning to the weak points.</p>
</div>

<p class="reader-summary__title">Overview</p>

<p class="reader-lead"><span class="reader-lead__label">Question</span><a href="test-driven-development.html">Test-driven development</a> (in Japanese) was originally a term for making programs. For addition on a calculator, a test is written beforehand that says “Enter 2 and 3 and the result is 5,” and the program is made to pass it. When giving handover materials the words of their entrance, it is impossible to write down in advance which words will fit. Even so, each choice can be checked and made again if it does not sit right. What should this way of proceeding be called?</p>

<div class="reader-lead"><span class="reader-lead__label">Current answer</span>
<p>This site will call it “naive test-driven development.” Like the original test-driven development, it proceeds by checking one thing at a time. The difference is that human judgment answers whether something fits in place of a written test.</p>
<p>One example is the way of finding the words of an entrance described in “<a href="project-pattern-facade.html">A Design Pattern for Projects: Facade</a>” (in Japanese).</p>
</div>

## Defining “naive test-driven development”

<!--OPEN-->

<a id="ptd-definition"></a><strong>“Naive test-driven development (test-driven development in which human judgment is the test)” is a way of proceeding when it is impossible to write down beforehand what would make something right. Human judgment serves as the test. Each time a decision is made, the result is examined and checked, and what is learned guides the next decision.</strong>

What to do and who does it are described in “[How to Practice “Naive Test-Driven Development”](naive-tdd.html)” (in Japanese).

“Human judgment serves as the test” means that in place of a written test, a person looks and decides whether something fits. The person making the judgment may be the person making the thing or someone else. For the words of an entrance, answers include “It sits right” and “The reader got lost.”

Here, what serves as the test is there before anything is made. That is because the person who will judge is already there. What is missing beforehand is the answer to what would make it right. The answer comes when that person looks at what has been made. In terms of the table that divides what goes into a test into four parts (“[What goes into a test?](test-driven-development.html#tdd-details)” (in Japanese)), “what makes the judgment” is there beforehand, and the “expected result” cannot be written down beforehand.

On this page, “naive” means that it is possible to start without tools or automation.

Under the definition on the page “What Is Test-Driven Development?”, human judgment falls outside what counts as a test. That is because the expected result has not been decided beforehand. This site extends the use of the word *test* to include it.

The reason for checking after each decision is to shorten the gap between making a decision and finding out whether it was right. The focus on this gap comes from the preface to the 2002 textbook by Kent Beck, who popularized test-driven development (“[How has it been described?](test-driven-development.html#tdd-sayings)” (in Japanese)). Beck writes about programming. Extending this to making diagrams and choosing words, and allowing a person's [sense of fit](about.html#shikkuri) (in Japanese) to serve as a check, is this site's reinterpretation.

The names are kept separate to avoid confusion. Takuto Wada, who translated Beck's article into Japanese, writes that if Beck's view is respected, it would be a mistake to call writing automated tests or simply writing tests first “test-driven development” (“[How does it differ from similar terms?](test-driven-development.html#tdd-neighbors)” (in Japanese)).

### What is it useful for?

<a id="ptd-useful"></a>Even when making something for which a test cannot be written, the question can be asked, “When and how will it become clear whether the decision just made was right?” If there is no answer, one option is to make a smaller decision and check sooner.

## Which ways of proceeding fit?

<!--OPEN-->

<a id="ptd-scope"></a>“[What Is Test-Driven Development?](test-driven-development.html#tdd-axis)” (in Japanese) divides ways of proceeding into three according to where the answer to what would make something right can be found before it is made. This site distinguishes the three by the following names.

The names differ according to what serves as the test. In the first two, the answer or object to compare against is there before anything is made. In the third, there is no answer to compare against, and the person who will judge is already there. All three keep the same promise. The promise is to make one decision, check it, and use what is learned to make the next decision.

<div class="tablefit cols-5 ks-stack">

| Name | Where the answer is | How to check | When it does not fit | On this site |
|---|---|---|---|---|
| Test-driven development in which a predetermined answer is the test | Written down or provided as a sample before anything is made | Compare with the written result or the sample | Remake it to match | Usually called simply “test-driven development” |
| Test-driven development in which the previous version is the test | In what already exists | Compare with what was copied from the previous version | Check whether the change was intentional and correct it if it was not | Called by this name |
| Test-driven development in which human judgment is the test | Nowhere yet. The person who will judge is already there | A person looks and judges whether it is good | Choose again | Usually called “naive test-driven development” for short |

</div>

<a id="ptd-names"></a>The third name makes it clear what the test is, but it is long for everyday use. So it is usually called “naive test-driven development” for short. The long name is used when the three are compared side by side.

For a packed lunch, the first way is to pack it just as shown in a sample photo. The second is to compare the taste with the usual one and make it again. The third is to have someone eat it, ask whether it tastes good, and change what goes into the next one.

Even when there is a previous version, there are two ways to look at it. Checking whether it is the same as before falls under the second. Having a person decide whether it is better than before falls under the third.

Having a person look and check does not necessarily put it in the third group. Checking against a sample or conditions decided in advance falls under the first.

### Which accounts fit where?

<a id="ptd-sort"></a>The approaches lined up in “[Comparing accounts on the same points](test-driven-development.html#tdd-compare)” (in Japanese) and “[How are screens, images and videos checked?](test-driven-development.html#tdd-visual)” (in Japanese) are placed in the three groups. What goes into each group is the way of checking. These names apply when that way of checking is used to make things one at a time and what is learned guides the next decision.

<div class="tablefit cols-2">

| Name | Ways of checking that fit |
|---|---|
| A predetermined answer is the test | Project Mercury, Beck's two rules, Beck's five steps, Martin's three laws, Shore's textbook, ISTQB teaching materials, the classical school, the mockist school, acceptance test-driven development, behavior-driven development, evaluation-driven development, Visual TDD, test-driven development for screens |
| The previous version is the test | Tests that capture current behavior, comparing screenshots, comparing with previous output, watching the original video and then, right after it, the one being checked |
| Human judgment is the test | REPL-driven design, Hansson's view of design, visually inspecting the appearance of a screen, watching videos one at a time and scoring them, choosing the better of two videos |

</div>

A/B testing (a way of checking by giving users two versions and comparing the numbers) spans all three, so it is left out of this table. The reason is examined in “[What falls outside the three names](#ptd-ab).”

The original accounts do not call the approaches in the bottom two groups test-driven development. Some in the top group, such as Project Mercury and evaluation-driven development, are not called that either. In every case, it is this site that calls them so. One account has been found that describes visual checking as close to the practice of test-driven development (Coleman). The reason for leaving out Beck's broader wording is given in “[What distinguishes the types?](test-driven-development.html#tdd-axis)” (in Japanese).

Hansson wrote an article rejecting test-driven development. Judging the quality of a design by whether it has become clearer than before is close to “naive test-driven development,” while his refusal to call it test-driven development goes the other way. The two articles read here do not describe a way of proceeding in which each decision is followed by a check (“[Where did the term test-driven development come from?](test-driven-development.html#tdd-origin)” (in Japanese)).

### The approaches mix within a single piece of work

<a id="ptd-mix"></a>Some parts of what is being made can be decided by tests, and others are entrusted to human judgment (“[How much is decided by tests and where does human judgment take over?](test-driven-development.html#tdd-judge)” (in Japanese)). On a registration screen, “The form cannot be submitted if the name field is empty” makes a predetermined answer the test. For “Does it feel pleasant to use?”, human judgment is the test in this site's terminology. If the reason it feels unpleasant can be put into words during development, those words become the test from then on.

### What falls outside the three names

<a id="ptd-ab"></a>Some things fall outside the three names. A/B testing is one of them (“[How much is decided by tests and where does human judgment take over?](test-driven-development.html#tdd-ab)” (in Japanese)). For a registration screen, visitors are randomly assigned either the current screen or a screen with fewer input fields, and the proportions who complete registration are compared. How much the proportion must rise for the new version to be adopted can be written down beforehand. What kind of screen will raise it remains unknown until it is used.

The answer comes back differently from the way it does when “human judgment is the test.” With human judgment, someone looks and decides whether something fits. In A/B testing, the behavior of many people who have never been asked whether it is good is counted. A person looks at the numbers and decides whether to adopt it. This site leaves it spanning the three without settling on a single name.

A/B testing is seen as belonging to the family of test-driven development when it keeps the same promise as the three approaches. One decision is made and checked, and what is learned guides the next decision. According to the paper by Kohavi and colleagues, there are differences from written tests.

- <strong>When no difference appears:</strong> There may really be no difference, or too few people may have taken part to tell the difference. Nor can it be said that there is no harm.
- <strong>What can be learned:</strong> Which is better and by how much. The reason remains unknown.
- <strong>Taking a longer view:</strong> Some of this can be estimated by including measures such as the number of return visits.

People look into the reasons and what the numbers leave out.

<details><summary>Note — Where the condition for including it in the family comes from</summary>

The condition for including it in the family is Claude's own formulation. In a 2013 article, Barry O'Reilly gave test-driven development as one example of where experimental thinking applies. He gave A/B testing as an example of how to collect data. The direction of inclusion is the reverse of the one on this page. O'Reilly did not write that A/B testing is test-driven development.

</details>

The following fit none of the three and are also left out of the family of test-driven development.

<div class="tablefit cols-2">

| What falls outside | Reason |
|---|---|
| Having someone look at the finished work just once | What is learned goes unused in the next step |
| Adding only tests after the work is finished | During development, the checks played no part in deciding what came next |

</div>

## In the facade pattern

<!--OPEN-->

<a id="ptd-facade"></a>“[A Design Pattern for Projects: Facade](project-pattern-facade.html)” (in Japanese) describes how to find the words of an entrance placed in front of a complicated activity. Each of the six steps comes with questions for checking. Words are pointed out, connected by lines, and the lines are given names. This is repeated, and words that sit right are placed at the entrance.

Which words will sit right cannot be written down beforehand. A person looks and decides, so this falls under “human judgment is the test” among the three. Along the way, some checks use questions decided in advance, such as whether there are any lines that can only be labeled “is related to.”

Two tests come into play each time a line is drawn to connect two words. First, the line is checked against the rules already in place. If it fails to fit, the connection is redrawn. Next, a person looks at the line and decides whether it sits right. The rules fall under “a predetermined answer is the test,” and the person under “human judgment is the test.”

For example, when words are connected on [this site](about.html) (in Japanese), the rules of [knowledge types](knowledge-type-en.html), the [C4 model](c4-model-en.html), [UML](uml-en.html) and [DITA](dita-en.html) are called up. If it is impossible to say which of the two sides the name of the line is about, the connection is redrawn. A line may fit every rule and still fail to sit right. Sometimes the rules themselves are revised then.

Set alongside the steps of test-driven development that Kent Beck described in a 2023 article, the comparison looks like this.

<div class="tablefit ks-stack">

| In test-driven development | In the facade pattern | How far the resemblance goes |
|---|---|---|
| List the situations to check | Read the “questions for checking” of each step first | The questions are set from the start. Adding situations oneself is left undescribed |
| Turn one into a working test | Point out the words, connect them with a line, and see whether the line can be named | A person looks in place of a written test |
| Make it pass the test | If the words cannot be pointed out, the line cannot be named, or something does not sit right, rephrase the words or redraw the connection | Closely resembles it |
| Refine the form | Find words that were hidden by looking at lines with similar names, and redraw the diagram | Correcting and refining are not separated |
| Repeat until the list is empty | Move on if the diagram changes very little after another pass | The sign that it is time to stop differs |

</div>

For example, suppose an entrance is being made for handing over the neighborhood summer festival. “Venue” and “money” are joined by a line labeled “pay in advance.” If the words make sense when read together, the next line is drawn. If the only possible label is “is related to,” the connection is revisited on the spot.

Checking each line keeps the gap short. Reviewing the diagram after all the lines have been drawn means having to look for where things went wrong.

<details><summary>Note — Where the comparison comes from</summary>

Claude lined up the wording of the two pages and matched the steps. The comparison gives no measure of how well they work.

</details>

## People and tests guide design together

<!--OPEN-->

<a id="ptd-together"></a>Accounts from elsewhere differ in how much weight they give to tests or to people in guiding design. Some, like Beck and Martin, write about both (“[Comparing accounts on the same points](test-driven-development.html#tdd-compare)” (in Japanese)). This site, too, does not settle on one or the other, and takes the view that people and tests guide design together. That is because what a person decides after looking becomes the next question to check, and that question helps with the next decision.

For the entrance to the summer festival, suppose the word “venue” does not sit right. Thinking about why brings the question “Will first-time visitors be confused?” into words. Starting with the next word, that question can be applied first. A person looks again at what the question fails to uncover.

### Written questions and judgments resemble boundary objects

This working resembles that of [boundary objects](boundary-objects-en.html#what-kind-of-thing-is-a-boundary-object). Boundary objects are things that people in different positions recognize as the same things while using them for their own purposes. Star and Griesemer named them in a 1989 paper. Set side by side, the comparison looks like this.

<div class="tablefit cols-2">

| With boundary objects | With questions and judgments kept in writing |
|---|---|
| They are used with different meanings in different positions | For the person judging, they provide a point of reference for checking. For the person making something, they offer a clue to what needs fixing |
| They change to suit each setting | The person in charge of the venue applies the same question, “Will first-time visitors be confused?”, to directions. The person in charge of accounts applies it to how to pay |
| They are recognized as the same thing across settings | Because the question is written down, it can be used again later or by someone else |
| They emerge as people work together without anyone designing them | Questions that accumulate as judgments are made resemble this. Questions that come with the steps from the start do not |

</div>

The resemblance lies in the questions and judgments kept in writing. A judgment made on the spot and left unwritten never becomes something others can use.

### Naming what is kept in writing and used

<a id="ptd-boundary"></a><strong>Test-driven development driven by the test as a boundary object is a form of test-driven development in which human judgment is the test, the questions and judgments are kept in writing, and those in different positions use them for their own purposes.</strong>

The name calls it a boundary object, but the claim goes only as far as resemblance.

One example is an exchange in which a person asks AI for a proposal, the AI asks “Does it sit right?”, and the person answers. The question and the person's judgment remain in the record of the exchange. The person reads it again to check why they made that decision. The AI reads it when making the next proposal or picking up where the work left off. Both use the same record for different purposes. Between people, an example is having a successor read the handover materials and write down where they got lost. The predecessor uses the record when revising the next chapter, and the successor uses it when starting the job.

The record does no work simply by being there. It serves as a test when it is read again and used in making the next decision.

This name narrows the third group further. Tests used by people in different positions also occur in the first group, as in acceptance test-driven development. This name is not used for those. Even when a question kept in writing is applied to the next decision, a person gives the answer each time as to whether something fits. Where the conditions themselves have been put into words, that part moves to the first group.

The way of working of the facade pattern falls under the third group when its steps are followed. If the judgments made in answer to the questions are also kept in writing and used by others, this name applies too.

<details><summary>Note — Where the comparison with boundary objects comes from</summary>

The left column gives what appears in Star and Griesemer's paper. The right column gives Claude's reading of how it applies. The paper discusses neither tests nor exchanges with AI. Claude sketched only the form of the example of a record of an exchange, drawing on how this site is made. Among the things the paper lists as boundary objects, the field records (p.408) are seen as a close match. An application of the theory of boundary objects to settings of work with AI appears in “[Connecting the Theory of Boundary Objects to Settings of Work with AI](boundary-objects-ai-en.html).”

</details>

## Weak points

<!--OPEN-->

These are the weak points Claude sees. Because a person looks and decides, the answer fluctuates. Even when the same thing is examined, the answer can vary from day to day and from person to person. When the maker makes the judgment themselves, it can also be harder to notice where things have gone wrong. There are two ways to make up for this. One is to have someone seeing it for the first time use it too. The other is to write down and check what can be written down beforehand.

### How to handle what cannot be checked

<a id="ptd-testable"></a>Both test-driven development and “naive test-driven development” leave some things that cannot be checked (“[What cannot be said even if every test passes](test-driven-development.html#tdd-limits)” (in Japanese)). Even when human judgment serves as the check, some situations remain unseen.

It is hard to return a project to the same state and try again. When something that cannot be checked comes to light, the following are examples of how to handle it.

<div class="tablefit ks-stack">

| How to handle it | What to do | What to watch for |
|---|---|---|
| Limit the scope | Use it only where checks are possible and write down how far the checks went | Without a written record, it can look as though the rest was checked too |
| Supplement it with another approach | Besides running it to try it out, read it over or have someone familiar with the subject look at it | The supplementary checks can also miss things |
| Remake it in a form that is easier to check | Break a large question into parts small enough to check one at a time | Breaking it up makes the connections harder to see |
| Leave it open | Write down that it cannot yet be checked and keep an eye on it so it can be noticed | If it is forgotten, it is as though it never existed |

</div>

<details><summary>Note — Where the table comes from</summary>

Claude grouped the ways of handling these cases.

</details>

## Held questions

- How long can the gap between making a decision and checking it be for the approach still to be called “naive test-driven development”?
- Where can the time spent waiting for a sense of fit be distinguished from the time spent leaving something alone?
- If two people make the judgment and their answers differ, which one should be followed?
- Is test-driven development a way of proceeding that existed in other fields and was rediscovered in a form suited to programs?

## About this page

<!--OPEN-->

Claude is responsible for the text of this page. The following are based on pjdhiro's view: calling the way of working of the facade pattern a member of the family of test-driven development, distinguishing the names, the three names themselves, the name “driven by the test as a boundary object” that narrows the third group, seeing the record of an exchange as an example of it, and the view that people and tests guide design together.<!--出どころ:発言 2026-12-28-->Claude wrote the definition of “naive test-driven development,” and pjdhiro checked it. The judgments about which accounts fit where are Claude's proposal.

## Sources

The original sources on test-driven development and the paper by Kohavi and colleagues on A/B testing are listed in the sources for “[What Is Test-Driven Development?](test-driven-development.html)” (in Japanese). The original source on boundary objects is listed in the sources for “[What Are Boundary Objects?](boundary-objects-en.html)”. This page adds the following source.

- O'Reilly, B. “[How to Implement Hypothesis-Driven Development](https://barryoreilly.com/explore/blog/how-to-implement-hypothesis-driven-development/)” (2013-10-21). Passages used: the paragraph on experimental thinking and test-driven development, writing down what to look at when making a judgment before trying something out, and examples of ways to collect data.
