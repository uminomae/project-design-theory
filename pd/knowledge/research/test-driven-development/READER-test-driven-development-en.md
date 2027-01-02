---
title: "What Is Test-Driven Development?"
status: English edition of READER-test-driven-development.md, translated by Claude (2027-01-01) from the Japanese version last updated on 2026-12-30. The version it was translated from is recorded in docs/en-editions/translated-from.tsv. The UML marks and the figure drawn from them stay on the Japanese page only. Links to pages without an English edition go to the Japanese page with "(in Japanese)". When the Japanese page changes, change this page in the same piece of work.
date: 2027-01-01
---

# What Is Test-Driven Development?

<div class="reader-lead glow-card" id="tdd-gist"><span class="reader-lead__label">In short</span>
<p>At pjdhiro's request, Claude looked into the preface to a textbook, the syllabus for a tester qualification and explanations of the subject. This page explains the term test-driven development and what a test means in this context.</p>
<p>Question: what is test-driven development, and how does a test in this context differ from an ordinary software test?</p>
<p>Answer for now: it is a way of developing something one piece at a time, guided by the results of tests put in place before each piece is built. A test here checks how the work turned out and also determines what to do next.</p>
<p>Outline: the page gives provisional definitions of the two terms, then looks at how they have been described, their history and how they differ from similar terms. It goes on to what goes into a test, kinds of tests, kinds of test-driven development and how to distinguish them, and what tests cannot tell us. At the end there is one way of proceeding and a guide to methods described elsewhere. For a quick trial, start with <a href="#tdd-howto">How to do it</a>.</p>
</div>

<p class="reader-summary__title">Overview</p>

<p class="reader-lead"><span class="reader-lead__label">Question</span>In test-driven development, what “drives” development? Is a test here the same thing as an ordinary software test?</p>

<div class="reader-lead"><span class="reader-lead__label">Current answer</span>
<p>The term says that a test put in place before something is built drives development. For addition on a calculator, the expected result is decided in advance. “Enter 2 and 3 and the result is 5.” If what has been built fails the test, it is made to pass. Once it passes, the code may be tidied up without changing how the program behaves. Then the next test is chosen.</p>
<p>A test here is a kind of ordinary software test. It checks whether the result is as expected. What differs is when the test is put in place and how it is used. It is put in place before the work is done, and its answer determines what to do next.</p>
<p>The term has been described in a range of ways. The preface to the 2002 textbook by Kent Beck, who popularized it, gives both a broad description and two rules. In a 2023 article, Beck describes it as five steps. How this site distinguishes the kinds of test-driven development by name is covered in <a href="project-tdd-en.html">Connecting Test-Driven Development to “Naive Test-Driven Development”</a>.</p>
</div>

<details><summary>Key points — definitions, similar terms, what cannot be said</summary>

<div class="tablefit cols-2">

| Item | What it means |
|---|---|
| Test-driven development | A way of developing something guided by the results of tests put in place before it is built ([definition](#tdd-definition)) |
| A test in this context | Something that compares the result decided in advance with the actual result and determines what to do next ([definition](#tdd-test)) |
| Similar terms | Automated testing, developer testing, test-first ([differences](#tdd-neighbors)) |
| What cannot be said | Even if all the tests pass, it cannot be said that there are no errors |

</div>

</details>

## How can test-driven development be provisionally defined?

<!--OPEN-->

<a id="tdd-definition"></a>This page provisionally defines test-driven development as follows.

**Test-driven development is a way of developing something one piece at a time by setting out in a test what would count as correct before building it, then following the results of the test.**

On three points, this definition draws on the following accounts.

- <strong>The test determines which way to go:</strong> The syllabus for the ISTQB software tester qualification lists test-driven development as one way of using tests to guide development. It also says that the test is written first.
- <strong>Results come back between decisions:</strong> In the preface to his 2002 textbook, Beck writes that working code gives feedback between one decision and the next.
- <strong>One at a time:</strong> In Beck's 2023 steps, just one situation is chosen from a list of situations to check and turned into a test.

This one sentence leaves some parts of test-driven development out.

- <strong>Tidying up:</strong> Many of the accounts cited also include a step after the test passes to revise the code without changing its behavior (refactoring) or to remove duplication. In Beck's 2023 steps, this is optional.
- <strong>Running automatically:</strong> Beck and Takuto Wada, who translated Beck's article into Japanese, describe tests as automated tests that run as programs.
- <strong>What happens before development proceeds by testing:</strong> This sentence leaves that open. For example, one way of proceeding is to spend a week designing on paper and then proceed by testing. Beck writes that this too is test-driven development.

### What is a test in test-driven development?

<a id="tdd-test"></a>Test is a broad term. Here the provisional definition is limited to its working in test-driven development.

**A test in test-driven development is something that takes the expected result for the next thing to be built, decided in advance, compares it with the actual result and reports whether the two match. That answer determines what to do next.**

Here it is alongside ordinary software testing.

<div class="tablefit ks-stack">

| What to look at | Ordinary software testing | A test in test-driven development |
|---|---|---|
| When is it put in place? | At any stage of development | Before building |
| What is it for? | To check whether the software behaves as expected | To check whether the result is as expected and use the answer to decide what to do next |
| What does a mismatch mean? | Something has been found that does not behave as expected | Something has been found that has yet to be built or needs to be rebuilt |

</div>

The result can also determine what comes next in ordinary testing. In test-driven development, the test is put in place before building, and this is done for each piece.

The column “A test in test-driven development” describes what the test does between the time it is written and the time something is built to pass it. A test that has passed stays in place afterward. When the next piece is built or the code is tidied up, it checks whether anything that passed before has broken. There it does the same job as in the “Ordinary software testing” column.

<details><summary>Note — where the table comes from</summary>

The “Ordinary software testing” column is based on the introduction to the testing chapter of SWEBOK, a guide to the body of knowledge in software engineering. SWEBOK describes testing as selecting a finite number of situations from a usually infinite range of behaviors, running the software and checking whether it behaves as expected. The row “When is it put in place?” draws on the same introduction's explanation that testing is involved at every stage of development. Claude chose how to divide up the points to look at. SWEBOK also covers tests in test-driven development under software testing.

</details>

## How has test-driven development been described?

<!--OPEN-->

<a id="tdd-sayings"></a>The same name can cover a wider or narrower range of things.

<div class="tablefit ks-stack">

| Who | How they described it | What they see as central |
|---|---|---|
| Beck (preface to the 2002 textbook) | Awareness of the gap between making a decision and getting feedback during programming, and techniques for managing that gap | The gap between making a decision and getting feedback |
| Beck (the two rules in the same preface) | Automated tests drive development. Write new code only when an automated test fails, and remove duplication | When new code may be written and what to remove |
| Beck (“Canon TDD,” 2023) | Make a list of situations, turn one into a working test, build enough to pass all the tests including the earlier ones, tidy up if needed, and repeat until the list is empty | The sequence of five steps |
| ISTQB (2024 syllabus) | Test cases guide coding in place of extensive design. Write the test first, write code to satisfy it, then tidy up both | Guiding development |

</div>

The “gap” is, for example, the time between deciding how to implement addition on a calculator and finding out that it gives 5 (an example supplied by Claude).

Techniques for managing the gap are a broad description. The two rules and the five steps are narrower descriptions that specify what to do. This page's provisional definition is broader than the five steps because it leaves out tidying up. The distinction between broad and narrow descriptions and the column “What they see as central” are Claude's reading. In the 2023 article, Beck himself writes that he had thought he had made it as clear as possible in the textbook too.

In the same article, Beck writes that if a different way of proceeding works well, it is fine, though it is not test-driven development as set out in the steps. He also writes that criticizing something that differs from the steps does not amount to criticizing test-driven development. Wada writes that as the name spread, its meaning grew diluted and discussions began to go at cross-purposes. The named kinds are covered in [What kinds of test-driven development are there?](#tdd-kinds)

## Where did the term test-driven development come from?

<!--OPEN-->

<a id="tdd-origin"></a>This chapter looks at the history of the method. Beck describes what he did as rediscovering it. He writes that this happened no earlier than 1994 and that by October 1995 he was showing it to others. The textbook came out in 2002. Its title is *Test-Driven Development: By Example*.

Writing tests before building something predates this name. Larman and Basili trace the history of building something incrementally through repeated cycles. The practice of working in cycles goes back to quality control work in the 1930s. It was also used in developing the X-15 aircraft in the 1950s. Some of those with that experience joined the US crewed spaceflight program, Project Mercury. In this project in the early 1960s, software was built in short iterations of about half a day. Before each small addition, tests were planned and written.

Opposing views also appeared. In 2014, David Heinemeier Hansson wrote an article titled “TDD is dead. Long live testing.” He rejects writing tests first on the grounds that it harms the design. He keeps automated tests.

In a follow-up article six days later, he writes about what he uses to decide instead. He acknowledges that difficulty testing can point to poor design. He judges whether the design has improved by whether it is clearer than before. He also writes that design should guide testing, rather than testing guiding design. This means that the design indicates which layers to test more thoroughly. His position is that tests can be added once the design is satisfactory.

<a id="tdd-name"></a>It was not possible to establish who first used the name “test-driven development.” Tracing the English expression *test-driven* through surviving posts in online discussion forums turns up the following in order.

<div class="tablefit cols-2">

| When | Expressions found |
|---|---|
| August 2000 | test driven programming and test driven design |
| October 2001 | Test Driven Development. Two people use it in separate forums |
| February 2002 | A discussion group bearing this name is formed |
| November 2002 | Beck's textbook uses it in the title |

</div>

Both writers in 2001 use the name without explaining it. It may have been familiar before then. No record from the time was found in which Beck wrote that he had coined the name. The rediscovery mentioned earlier concerns the method, not the name.

<details><summary>Note — scope of the search</summary>

The search covered part of Usenet (a network of message boards at the time), a 2002 snapshot of C2 Wiki, a shared notebook for programmers, archived Yahoo! groups, and the preface and acknowledgments of Beck's textbook. The posts on the message board for the language Smalltalk and in the former Yahoo! group for extreme programming could not be read. Earlier examples may be there.

</details>

## Why was the term test-driven development singled out?

<!--OPEN-->

<a id="tdd-why"></a>In the preface, Beck describes test-driven development as a way of dealing with fear during programming. According to Beck, when people grow afraid while working on something difficult with no end in sight, they hesitate, become less willing to talk and begin to avoid feedback.

Beck likens a passing test to the ratchet used when hauling a heavy bucket up from a well. With a ratchet, it is possible to take a rest partway up.

The test here supports the person doing the work in moving on to the next step. This use of a test may have needed a name of its own (this page's reading).

## How does it differ from similar terms?

<!--OPEN-->

<a id="tdd-neighbors"></a>Three terms are easily confused with it. In Wada's account, all three are necessary for test-driven development, but they are insufficient on their own.

<div class="tablefit ks-stack">

| Term | What it refers to | How it differs from test-driven development |
|---|---|---|
| Automated testing | Tests written as programs using testing tools | Includes tests written by anyone at any time. They need not be put in place before building |
| Developer testing | Tests written by the people who build the software themselves | Includes tests written after the software is built |
| Test-first | Writing tests before building | Says nothing about proceeding one piece at a time or tidying up |

</div>

The three names each pick out a part of test-driven development from a different angle. What is used to check the work? Who writes the test? When is it written?

Claude drew up the comparison in the “How it differs” column and this way of looking at the terms based on Wada's explanation. Wada also writes that, if Beck's view is respected, it would be a mistake to call just these three things “test-driven development.” The distinctions vary from book to book. SWEBOK lists test-driven development as another name for test-first programming.

## What lies hidden under test-driven development?

<!--OPEN-->

Under this one name, the page looks separately at what goes into a test, the kinds of tests and development, what is left to human judgment, comparisons of accounts, the axes for distinguishing the kinds, research on what works and what cannot be said.

### What goes into a test?

<a id="tdd-details"></a>Several things come under the single word “test.” Here they are divided into four. Suppose the task is to build addition into a calculator.

<div class="tablefit cols-3">

| What goes into it | What it is | Example |
|---|---|---|
| Situation | What is entered and what state the system is in | Enter 2 and 3 |
| Expected result | What would count as correct. Decided before building | The result is 5 |
| What makes the judgment | A person or machine that determines whether the results match (a test oracle) | A program that compares the number returned with 5 |
| Answer | Match or mismatch. Sometimes it cannot be decided | Mismatch, since addition has yet to be built |

</div>

In this example, the first answer is “mismatch.” Addition is then built, and if the answer changes to “match,” the work moves on to the next situation. Sometimes the answer is “match” from the start, as with a test added to keep existing behavior from breaking.

The division into four is Claude's arrangement. The points that a test oracle can be a person or a machine and that a decision may be impossible come from SWEBOK. This applies to tests in general. Accounts that describe tests in test-driven development as automated tests were covered in the [provisional definition](#tdd-definition).

### What kinds of tests are there?

<a id="tdd-test-kinds"></a>There are many kinds of software tests. The ones listed here show differences in what they look at.

<div class="tablefit cols-2">

| Test | What it looks at |
|---|---|
| Acceptance test | Whether the software meets the needs and expectations of its users |
| Regression test | Whether the software still passes previously passed tests after a change, or behaves the same way as the previous version |
| Test that captures current behavior | How the software actually behaves now |
| Test that checks whether the program stops unexpectedly | Things that apply to most programs, such as whether they stop partway through |
| Exploratory testing | A person learns while using the software, thinks about what to try next and judges whether anything they find is unusual |

</div>

“Test that checks whether the program stops unexpectedly” is this page's name for it. There is no established name here.

<a id="tdd-characterization"></a>Michael Feathers introduces the test that captures current behavior (Characterization Test). Before fixing a program whose inner workings are poorly understood, the actual behavior is recorded without judging whether it is correct. After the fix, it is possible to tell whether the behavior has changed.

In his steps for test-driven development, Beck lists copying the answer returned by what has been built straight into the expected result as a mistake. This gives no independent check. Feathers's method also copies the answer returned, but the situation differs. It captures the behavior of a program whose inner workings are unknown before it is fixed (Claude put the two side by side). Feathers writes that this can feel like cheating. He sees value in being able to tell right away whether the behavior has changed.

What determines whether the results match varies by test. A survey of research on test oracles by Barr and colleagues divides the research into four kinds.

- Checking against a formal specification
- Drawing on other things, such as documentation or an earlier version
- Relying on things that go without saying, such as the program not stopping partway through
- Trying to reduce the effort involved when a machine cannot make the judgment and a person has to look

A criterion may move from one category to another. The paper says that a criterion drawn from something else can over time become a criterion in a specification.

The way of distinguishing kinds of test-driven development is covered in [What distinguishes the kinds?](#tdd-axis)

### How much is decided by tests and where does human judgment take over?

<a id="tdd-judge"></a>Some aspects of what is being built can be decided by tests. Others are left to human judgment. How much falls to each depends on what is being built. For a membership registration screen, the work can be divided into four.

<div class="tablefit cols-4 ks-stack">

| How a match or mismatch is decided | On the registration screen | Can it be written in advance? | Is it a test? |
|---|---|---|---|
| A machine decides | A submission with the name left blank cannot go through | Yes | A test |
| A person checks against conditions set in advance | Are the elements arranged as in the sample? | Yes | A test |
| A person judges whether it is good | Does it give a good impression? Does it feel good to use? | What to look at can be written down. The answer cannot | Human judgment, not a test |
| It cannot be decided at the time | Will members stay for a long time with this screen? | A prediction can be written down. The answer comes later | Cannot yet be decided |

</div>

The “Is it a test?” column applies this page's definition in [What is a test?](#tdd-test). The first two count as tests because the expected result can be decided in advance and compared with the actual result during the work. In the fourth case, even if a prediction can be written in advance, no answer comes back during the work.

<a id="tdd-ab"></a>For aspects of the fourth case that show up in numbers within a few weeks, there is also a way to check early. This is A/B testing. Users are randomly divided into two groups. One group sees the current screen and the other sees the new screen. The two are compared using the same measure, such as the proportion of users who complete registration.

The 2009 paper by Kohavi and colleagues describes the following. The term test-driven development does not appear.

- <strong>What to decide in advance:</strong> Those involved agree on what to measure before the trial. Measures related to longer-term goals, such as the number of return visits, are also included.
- <strong>How long the trial lasts:</strong> Usually a few weeks.
- <strong>What can be learned:</strong> Which is better and by how much. The reason remains unknown.

All four can be mixed together on a single screen. In work on the screen and how it feels to use, the last two are looked at after the screen is built.

Some parts of usability evaluation are also said to remain in human hands. In 2001, Ivory and Hearst surveyed a wide range of ways to automate usability evaluation. They see automated evaluation as a supplement to human evaluation that cannot take its place. They also write that subjective measures such as user satisfaction are difficult to predict by automated methods.

The kind of work also makes a difference. In 1973, Rittel and Webber compared problems in urban and policy planning with the problems scientists and engineers had mainly dealt with.

- <strong>Problems scientists and engineers had mainly dealt with:</strong> What needs to be done is clear, and it is possible to tell whether the problem has been solved.
- <strong>Planning problems:</strong> Answers are judged as good or bad rather than right or wrong. Judgments also differ from person to person. There is no immediate test and no definitive test.

This is a rough distinction between the two kinds of work. Human judgment still has a place in engineering. Some aspects of building a screen can also be decided by tests.

<details><summary>Note — where the division into four comes from</summary>

The division into four is Claude's arrangement. The points that a person or a machine can make the judgment and that a decision may be impossible come from SWEBOK. In SWEBOK, however, an inability to decide means that the test result does not establish whether there is a match. It covers more than cases where time has to pass before the answer is known. Claude also supplied the registration screen example. Ivory and Hearst's survey dates from 2001 and does not include evaluation by today's AI.

</details>

### What kinds of test-driven development are there?

<a id="tdd-kinds"></a>Several ways of proceeding have names of their own within test-driven development or close to it. The ones found are listed here.

A program works through several components calling one another. The first two approaches differ in whether the other components are real or stand-ins when one component is checked.

<div class="tablefit cols-2">

| Kind | What sets it apart |
|---|---|
| Classical school | Check the component connected to real components wherever possible. Use stand-ins such as mocks only when the real components are difficult to work with |
| Mockist school | Always replace other components that perform a conspicuous function, such as sending email, with mocks (a kind of stand-in) for the check |
| Acceptance test-driven development (ATDD) | People in different roles, such as users, developers and testers, create tests based on acceptance criteria before building |
| Behavior-driven development (BDD) | The desired behavior is written in everyday language that those involved can understand |
| Evaluation-driven development | Evaluations that measure what an AI agent is expected to be able to do are created first. Programs, AI and people are used for scoring |
| Visual TDD | Situations to check for a screen component are written down first. A person looks to see whether the appearance matches the design sample |

</div>

In all six, what needs to be satisfied is decided before building. In some, a person checks whether there is a match. In evaluation-driven development, an expert may look at the result and score it (Claude compared the six).

The article that evaluation-driven development comes from does not describe it as a kind of test-driven development. It is listed alongside test-driven development because creating the evaluation first is similar.

The ISTQB syllabus says that tests in acceptance test-driven development may be run manually. Visual TDD is introduced as a way of proceeding when a design sample is available. Situations such as “when there are no posts in the comments section” are written down first. A person then looks to see whether the screen in that situation matches the sample.

<details><summary>Note — where the table comes from</summary>

- Classical and mockist schools: based on Fowler's explanation. He also writes that many mockists dislike these labels.
- Acceptance test-driven development: in SWEBOK, it is part of test-driven development in the broad sense. In the ISTQB syllabus, it is listed side by side with test-driven development, together with behavior-driven development.
- Behavior-driven development: Fowler writes that it grew out of the mockist school. North, who started it, saw many misunderstandings of test-driven development as coming from the word “test” and renamed it using “behavior.”
- Evaluation-driven development: the term appears in an article by Anthropic.
- Visual TDD: based on Coleman's introduction. The situations are drawn up together in advance. Whether to proceed one at a time is left open. This differs from Beck's 2023 steps.

</details>

### Comparing accounts on the same points

<a id="tdd-compare"></a>A few accounts have been added to those covered so far, bringing the total to seventeen. They are lined up on the same points in the table below, which opens on request.

- <strong>Where the kinds divide:</strong> The differences show up in what the result is compared with and when that is decided. The distinctions are covered in [What distinguishes the kinds?](#tdd-axis)
- <strong>What guides design:</strong> Among the accounts found, none said that design was unnecessary. What differs is how much weight is given to tests and how much to people.

<details><summary>Table — comparing seventeen accounts on the same points</summary>

Reading down the columns “What is it compared with to check for a match?” and “When is that decided?” shows where the kinds divide. The last column lists what each account says guides design. Design here means deciding how a program is used and how it is built internally.

<div class="tablefit cols-6 ks-stack">

| Account | What is it compared with to check for a match? | When is that decided? | Who or what tells the difference? | What is checked? | What guides design? |
|---|---|---|---|---|---|
| Project Mercury (early 1960s) | Tests written in advance | Before each small addition | Not stated | Software | Not stated |
| Beck's broad description (2002) | Not stated | Not stated | Not stated | Decisions made during programming | What guides design is not stated. Design can be done on paper first, followed by development guided by tests |
| Beck's two rules (2002) | Automated tests | Before writing code | A machine | The program | The design grows incrementally as results come back from working code. The program is built from separate components to make testing easier |
| Beck's five steps (2023) | Results written into automated tests | Before writing code | A machine | Program behavior | How the program is used is decided mainly when writing tests. Its internal structure is decided when tidying up |
| Martin's three laws (2014) | A failing unit test (a test of a component) | Before writing code | A machine | Program components | Tests lead to a design in which components are kept separate. About once an hour, a person looks at the whole and decides where to draw the boundaries |
| Shore's textbook (2nd edition) | Tests and predictions of what will happen when the program runs | Tests before writing code. Predictions before running the program | A machine handles the tests. A person compares the results with the predictions | Program behavior | Writing tests leads to design from the user's point of view |
| ISTQB syllabus (2024) | Test cases | Before writing code | Not stated | The program | Test cases guide coding in place of extensive design |
| Classical school | Results written into tests | Before writing code | A machine | A component. The other components are real wherever possible | Tests give less guidance than in the mockist school. A common way of proceeding is to decide what the components that deal with the subject matter need before designing the screen |
| Mockist school | The way calls are made, as written into tests | Before writing code | A machine | A component. The other components are stand-ins | Even the interactions with other components are decided when writing tests |
| Acceptance test-driven development | Tests based on acceptance criteria | Before building the feature | A machine or a person | The functionality users need | What guides design is not stated. Tests are created from acceptance criteria as design proceeds |
| Behavior-driven development | Behavior written in everyday language | Before building | A machine | Component behavior and the functionality users need | Behavior that does not fit the pattern for test names can suggest that it belongs in another component |
| Evaluation-driven development | Evaluations that measure what the agent is expected to be able to do | Before the agent can do it | A machine, AI or a person | How the AI performs | Not stated |
| Visual TDD | A design sample | Before building | The human eye | The screen's appearance | Not stated. A sample of the screen design is already available |
| Test that captures current behavior | Results returned by the current program | Captured by running the program before fixing it | A machine | Current behavior | Not stated |
| REPL-driven design | Not stated. The program is run with production data and the output is examined | No mention of writing anything in advance | A person | The result of a function | An idea is tried out first to check whether it fits |
| A/B testing (Kohavi and colleagues, 2009) | The current and new versions are compared using the same measure | What to measure is decided before the trial. Which is better is decided afterward | Users' actions are counted and statistics are used to see whether there is a difference | Whether the new version is better than the current one | Program design is not discussed. Trial results are a major factor in deciding product plans |
| Hansson's two articles (2014) | Whether the design is clearer than before | Not stated. Tests are added once the design is satisfactory | A person can be understood to judge the design. A machine handles the tests added later | Program design and the behavior of the system as a whole | Decisions are made in pursuit of clarity. The design guides which parts to test more thoroughly |

</div>

“Not stated” means that the information was not found in the text read.

In the design column, many accounts describe designing incrementally while building in place of doing all the design in advance. Judging by which side is emphasized, ISTQB falls on the side of tests guiding design and Hansson on the side of people deciding.

Some accounts describe both. Martin writes that tests lead to a design in which components are kept separate. He also writes that about once an hour a person pauses the work to decide where the boundaries lie in the whole. Beck writes that the program is built from separate components to make testing easier. He also writes that how the program is used is decided when writing tests. In Shore's account, writing tests leads people to design from the user's point of view. This division is Claude's reading.

In his 2023 article, Beck lists talking about design as a single thing as the first misunderstanding. He distinguishes the design of how the program is used from the design of its internal structure. In the steps, what is decided when writing tests is mainly how the program is used. The internal structure is decided when tidying up.

The following three accounts were added to the table.

- <strong>Martin's three laws:</strong> The rules call for writing a failing test first and writing just enough code to pass it.
- <strong>Shore's textbook:</strong> It says that when it is difficult to think ahead, a trial version is built to explore the possibilities and then rebuilt using test-driven development.
- <strong>REPL-driven design:</strong> A REPL is a tool that gives a result as soon as a line is entered. The work proceeds by trying things out there. Martin compares this with test-driven development and writes that next time he will go back to test-driven development.

Claude chose the points of comparison. The contents were taken from the text of each original source (see “Sources” below). The point about keeping components separate in Martin's design column comes from his 2020 article on REPL-driven design. The classical and mockist schools are described in Fowler's article.

</details>

### How are screens, images and videos checked?

<a id="tdd-visual"></a>It is difficult to put into words what would count as correct for the appearance of a screen, an image or a video. Of seven ways of checking, some had something to compare against in advance and others did not. If there is something to compare against, such as a previous photograph or the original video, the differences are examined. If there is nothing to compare against, a person looks and decides.

<details><summary>Table — seven ways of checking and examples</summary>

The methods are divided into those for program screens and those for images and videos, then lined up on the same points. The accounts of image and video evaluation are outside test-driven development. They are included as examples of ways for people to check by looking. Storybook, Playwright and Jest are tools for checking screens and programs. ITU-T is an international organization that sets standards for telecommunications.

<div class="tablefit cols-5 ks-stack">

| Way of checking | What is it compared with to check for a match? | When is that decided? | Who or what tells the difference? | What is checked? |
|---|---|---|---|---|
| Test-driven development for screens (Shubin 2015) | Rules for the position and size of components written from a sketch | Before building the screen | A machine | Screen layout |
| Comparing screenshots (Storybook guide) | A previously approved screenshot | After a person first checks it visually against the design | A machine finds differences. A person decides whether the change was intentional | The screen's appearance |
| Comparing with previous output (Playwright and Jest) | A screenshot or output from the first run | On the first run | A machine finds differences. A person decides whether the change was intentional | The screen's appearance or the output |
| Looking at the screen's appearance (introduction to Koskela 2007) | Not stated | Not stated | The human eye | How colors and shapes are rendered and how elements are arranged |
| Watching the original video first, then the video to be rated (ITU-T Recommendation P.910) | The original video | Available before evaluation | A person | How much worse it looks than the original |
| Watching videos one at a time and scoring them (ITU-T Recommendation P.910) | Nothing is shown for comparison | When watched | A person | Video quality on a five-point scale from “excellent” to “bad” |
| Choosing the better of two videos (evaluation of AI-generated videos, Zhang and colleagues 2024) | The other video. What to look at is decided in advance | When watched | A person | Image quality, naturalness of movement, whether the video matches the prompt, preference and other points |

</div>

There are examples of treating the appearance of a screen separately. The introduction to Koskela's textbook says that the inner workings are built with ordinary test-driven development and that rendering and layout are usually best checked by eye. If tests specify even the fine details of positioning on a screen, a slight change in appearance can break many tests. The introduction also gives examples of checking the overall layout or a small, clearly defined piece of rendering with tests.

Comparing with a previous screenshot or output shows whether something has changed. Whether the first screen was good has to be checked separately. Jest's explanation says that this method does not guide how the program is built.

When people watch videos, there are ways to avoid relying on one person's answer. For viewing in a room with standardized conditions, P.910 calls for scores from at least 24 people per video. In the evaluation of AI-generated videos, five people watched each pair. On all six points examined, the answers of those who had read the guide and examples beforehand agreed more closely than those of people who had yet to read them.

The arrangement of the table is Claude's. For Koskela's textbook, the publisher's introduction to Chapter 8 and the questions it provides were read. The chapter itself could not be read. Zhang and colleagues' paper was read partway through the section reporting the evaluation results.

</details>

### What distinguishes the kinds?

<a id="tdd-axis"></a>This page divides the kinds into three according to <strong>where the answer to what would count as correct is to be found before building</strong>. This view combines two points from the two tables folded away above, what the result is compared with and when that is decided. This made it possible to place most accounts in one group.

<div class="tablefit ks-stack">

| Where the answer is | Way of proceeding | Accounts that fit |
|---|---|---|
| Written down | The desired result is written down before building or provided as a sample | Project Mercury, Beck's two rules, Beck's five steps, Martin's three laws, Shore's textbook, the ISTQB syllabus, classical school, mockist school, acceptance test-driven development, behavior-driven development, evaluation-driven development, Visual TDD, test-driven development for screens |
| In something that already exists | A copy of the previous or original item is kept for comparison | [Test that captures current behavior](#tdd-characterization), comparing screenshots, comparing with previous output, watching the original video first, then the video to be rated |
| Nowhere yet | It becomes clear when something is built and looked at | REPL-driven design, Hansson's view of design, looking at the screen's appearance, watching videos one at a time and scoring them, choosing the better of two videos |

</div>

The third group includes both cases where the answer does not yet exist and cases where the account says nothing about writing the answer in advance. REPL-driven design is the latter.

A/B testing does not fit into a single group. How much the proportion has to rise for the new version to be adopted can be written down in advance. If the aim is to check that nothing has changed after rebuilding, the answer for comparison is in the current version. What kind of screen will raise the proportion remains unknown until users try it. A/B testing spans all three groups depending on what is being checked.

Hansson's account takes the side that rejects test-driven development. It is included in this group because he judges the quality of the design by whether it has become clearer than before. Claude reads this as a person making the judgment. The tests added later do not fall into this group.

One account fits nowhere. Beck's broad description leaves open where the answer is.

In the material read, apart from Beck's broad description, every account that called itself test-driven development fell into the “Written down” group. Martin compares REPL-driven design, where the answer is left unwritten in advance, with test-driven development as a separate way of proceeding. Shore places building a trial version to explore the possibilities before test-driven development. Feathers's article also leaves the name test-driven development out of its description of tests that capture current behavior. The introduction to Koskela's textbook likewise distinguishes checking the screen's appearance by eye from the parts built using test-driven development.

One account comes close. Coleman writes that when only what goes on the screen is written down in advance and the result is checked by eye, the screen tends to be built naturally in the style of test-driven development. The method he names Visual TDD is the one that provides a sample in advance.

Even in the third group, what to look at can be decided in advance. When people are asked to choose the better video, they are told beforehand what to look at, such as image quality and naturalness of movement. What is missing in advance is the answer to which one is right.

The three can also be mixed within a single account or piece of work. Even in an evaluation comparing two videos, the prompt is already there for the question of whether the video matches it. When in doubt, take out one thing to check at a time and look at where the answer is.

For example, suppose an old summary table is being rebuilt. “The total must match the invoice” can be written down before building. To check whether the same numbers come out as in the previous table, the numbers are copied from that table for comparison. Whether the new table is easy to read remains unknown until it is built.

The answer can also move during the work. If the reason that could only be expressed as “hard to read” comes to be put into words as “must fit on one screen,” it can be written down in advance next time.

The other points did not divide the accounts up well. Dividing them by whether a machine or a person tells the difference puts acceptance test-driven development and evaluation-driven development in both groups. Dividing them by whether a test is put in place before changing the code puts tests that state the desired result and tests that capture current behavior in the same group.

<details><summary>Note — where this axis comes from</summary>

Claude drew the axis and the division into three from the comparison tables. The fourfold division in the paper by Barr and colleagues discussed above also provided a clue. In the method of comparing screenshots, a person checks just the first screenshot against the design. Here the method was grouped by how comparisons are made afterward. Watching the original video first, then the video to be rated, was placed in the second group because there is an original to compare against. It also spans the third group because a person scores how much worse the video has become.

</details>

What each is called on this site is covered in [Which ones fit?](project-tdd-en.html#ptd-scope).

### What makes the difference?

<a id="tdd-evidence"></a>In a 2018 review of research, Karac and Turhan write that working on small, clearly defined tasks at short, regular intervals has a more favorable effect on quality and productivity than the order in which tests are written. Among the studies they cite are one involving 39 practitioners and their own experiment comparing different ways of describing the task.

A table in the same article lists six reviews of earlier research. Five report an improvement in quality. The remaining one reports an improvement or no change. On productivity, four find the result inconclusive and two point toward a decline. Karac and Turhan conclude that, at least compared with other iterative ways of proceeding, there is no solid evidence that test-driven development is always better.

They also cite research showing that the steps were often left unfollowed. Of the projects that said they used test-driven development, 12% followed the steps. In another study that recorded the work as it happened, even when tests were written first, the shape of the program to be built had been considered before the tests were written.

### What cannot be said even if every test passes

<a id="tdd-limits"></a>Even if all the tests pass, it cannot be said that there are no errors. SWEBOK cites Dijkstra's observation that testing can establish the presence of errors but cannot establish their absence. The ISTQB syllabus also says that testing everything is impossible except in very simple cases.

Sometimes the same fault cannot be reproduced. Beck writes that subtle faults arising when several processes run at once cannot reliably be reproduced by running the program. He also relies on human judgment for security.

Some situations are hard to think of. The people who build Amazon's cloud reported an error that could lead to data loss when failures and recoveries coincided with other operations in a particular order. It had slipped through design reviews, code reviews and tests. It was found when the design was expressed mathematically and checked with a tool.

How to handle what cannot be checked is covered in [How to handle what cannot be checked](project-tdd-en.html#ptd-testable).

## Applied to the five stages of creation

<!--OPEN-->

<a id="tdd-five"></a>The time from putting a single test in place until it passes and work moves on to the next one might be read as the process of the “[Five Stages of Creation](https://uminomae.github.io/project-design-theory/cs/reader/five-stages-en.html)” (field, wave, edge, vortex, bundle). Here the stages are applied to adding addition to a calculator. Claude made this comparison.

<div class="tablefit cols-3">

| Five stages | In test-driven development | On the calculator |
|---|---|---|
| Field | What works now. All the earlier tests pass | A number appears on the screen when it is entered |
| Wave | One more thing comes to be wanted that is not there yet | It would be nice to be able to add numbers too |
| Edge | The result decided on in advance and the actual result come up against each other and differ | 5 is supposed to appear, but it doesn't |
| Vortex | Something that matches the result decided on begins to work as a whole | Entering 2 and 3 gives 5 |
| Bundle | The earlier tests and the new test all pass. This becomes the next field | Numbers appear and addition works too. Subtraction can come next |

</div>

In this view, putting the test in place first amounts to making the discrepancy visible before building anything. When work gets stuck, this might offer a clue to where things stand.

- <strong>When no discrepancy is visible:</strong> What would count as correct may not have been decided yet.
- <strong>When the discrepancy persists and nothing moves forward:</strong> What was decided on all at once may be too big.
- <strong>When a test that passed before fails again:</strong> The new part conflicts with something that was already there. This can be read as being at the edge again.

The stages can look as though they follow one another in order or happen at the same time. Sometimes the test passes from the start and no discrepancy appears. Sometimes the discrepancy remains unresolved and work stops.

## Where does this connect with project design?

<!--OPEN-->

<a id="tdd-site"></a>For things like a project's diagrams or wording, where the expected result cannot be written down in advance, a way of making them while checking one thing at a time is covered in [Connecting Test-Driven Development to “Naive Test-Driven Development”](project-tdd-en.html).

This site also uses “test code” as the name of a type of page that describes checks to make before or during use (“[What Is a Knowledge Type?](knowledge-type-en.html)”). This is different from the tests on this page.

## How might it be received, depending on the stage of development?

<!--OPEN-->

<a id="tdd-stages"></a>When someone recommends writing a test before building something, what the recommendation is taken to mean may differ depending on the person's stage of development.

What follows is a conjecture made on this page. Each row pairs it with the description it draws on by the developmental researcher Cook-Greuter. The full set of features for each stage is in “<a href="stage-descriptions-en.html#stage-features" data-peek-remote>Features of the stages</a>”.

<div id="tdd-stages-table" data-peek-title="How &quot;test-driven development&quot; is received">

<!--WORD-TABLE:test-driven-development-en-->

</div>

Even if a team agrees to “write the test first”, its members may talk past each other if some hear this as a rule to follow and others hear it as one way of proceeding among several they can choose from.

## How to do it

<!--OPEN-->

<a id="tdd-howto"></a>What is done in test-driven development can be divided into four parts.

- <strong>Put the test in place first:</strong> Before building anything, write down what would count as correct.
- <strong>Build it to match the test:</strong> Compare the expected result with the actual result. If they differ, build it so they match.
- <strong>Tidy up:</strong> Revise the way the code is written without changing how it works. This is optional.
- <strong>Decide what comes next:</strong> Look at the result that comes back and choose the next test.

The external pages listed at the end of this chapter describe in detail how to proceed with each part.

Here is one way to do it, with steps for making something in conversation with an LLM. This is used for things like wording or diagrams, where what would count as correct cannot be written down in advance.

A person looks at the result and decides whether it fits. Under the definition in “[What is a test?](#tdd-test)” on this page, a person's judgment when the answer cannot be written down in advance falls outside the scope of a test. This site counts that judgment as a test too and calls the approach “[naive test-driven development](project-tdd-en.html#ptd-scope) (test-driven development in which a person's judgment is the test)”. Claude proposed the wording of the steps.

<details class="ps-sub" id="howto-llm" data-peek><summary>Make it with an LLM, looking and checking</summary><ol><li>Before asking, decide who judges and what they look at. Write it in one sentence, such as “Can a first-time reader choose the place they need?”</li><li>Have the LLM make just one small thing. For example, just one heading.</li><li>The person decided on looks at it and gives back one of “It sits right,” “It does not sit right” or “I don't know yet.” If they can say why, they add a word about it.</li><li>Keep the question and the answer given in a file that the LLM will read next. Until it sits right, have the same thing revised with that as a clue. Once it sits right, ask for the next one. It ends when there is nothing left to ask for.</li></ol><p><strong>What stays in hand</strong><br>The record of questions and answers, and what to ask for next.</p></details>

Choose from the external pages according to what you want to know.

- <strong>To read the basic steps in Japanese:</strong> Takuto Wada, “[【翻訳】テスト駆動開発の定義](https://t-wada.hatenablog.jp/entry/canon-tdd-by-kent-beck) [Translation: The Definition of Test-Driven Development]”. This gives a translation of Kent Beck's five steps and the translator's commentary.
- <strong>To read about the way of proceeding in a textbook:</strong> Shore and Warden, “[Test-Driven Development](https://www.jamesshore.com/v2/books/aoad2/test-driven_development)” (in English). This is one section of the book, made publicly available by the authors. It gives five steps and an example.
- <strong>To add tests to a program that already works:</strong> Feathers, “[Characterization Testing](https://michaelfeathers.silvrback.com/characterization-testing)” (in English). This explains how to write tests that capture current behavior.
- <strong>To write tests in terms of scenarios:</strong> North, “[Introducing BDD](https://dannorth.net/blog/introducing-bdd/)” (in English). This explains why “test” was renamed “behavior” and how to write scenarios.
- <strong>To check how a screen looks:</strong> Coleman, “[Visual Test Driven Development](https://www.chromatic.com/blog/visual-test-driven-development/)” (in English). The approach is to write out the scenarios first and then check by eye whether the screen matches the reference design.
- <strong>To check how well an AI agent performs:</strong> Anthropic, “[Demystifying evals for AI agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents)” (in English). This covers the steps for creating evaluations and three kinds of grading.

## Held questions


- Is there an account that calls a person's judgment a test when the expected result cannot be put into words before making something?
- In “one thing at a time”, how big can that one thing be and still have the work count as test-driven development?

## How this page was made

<!--OPEN-->

Claude is responsible for the text of this page. The sources were checked by reading the relevant passages in the publicly available texts. Claude drafted the wording of the two provisional definitions.

## Sources

<!--OPEN-->

- Beck, K. (2002). *Test-Driven Development: By Example*. Addison-Wesley (published November 2002. The copyright notice gives 2003). Preface ([publisher's sample PDF](https://ptgmedia.pearsoncmg.com/images/9780321146533/samplepages/0321146530.pdf)). Passages cited: p.ix (the two rules, feedback between decisions), p.xi (fear, the analogy of the ratchet), p.xii (the gap and the techniques, a week of design on paper, bugs that cannot be reproduced, security and human judgment)
- Beck, K. “[Canon TDD](https://newsletter.kentbeck.com/p/canon-tdd)” (2023-12-11). Passages cited: opening (that it is fine to proceed differently, what the criticism is directed at), the steps (including the mistake of copying the value returned), the section on the history
- 和田卓人 “[【翻訳】テスト駆動開発の定義](https://t-wada.hatenablog.jp/entry/canon-tdd-by-kent-beck) [Translation: The Definition of Test-Driven Development]” (2024-03-08). Passages cited: the translator's commentary (the dilution of the meaning, the three things that are necessary but insufficient, the error in naming)
- ISTQB (2024). *Certified Tester Foundation Level Syllabus* v4.0.1 ([PDF](https://www.istqb.org/wp-content/uploads/2024/11/ISTQB_CTFL_Syllabus_v4.0.1.pdf)). Passages cited: section 1.3 (not everything can be tested), section 2.1.3 (development in which tests are written first, acceptance test-driven development, behavior-driven development. Tests remain in place and support later changes), section 4.5.3 (people in different roles decide in advance, tests may be run manually)
- IEEE Computer Society. *Guide to the Software Engineering Body of Knowledge* v4.0a (2026) ([PDF](https://ieeecs-media.computer.org/media/education/swebok/swebok-v4.pdf)). Passages cited: the explanation of acceptance test-driven development in chapter 1, chapter 4, section 4.16 (test-first), the introduction to chapter 5 (definition of testing), 1.2.7 (test oracle), 1.2.8 (what testing cannot show), 2.1.4 (acceptance testing), 2.2.5 and 6.1.2 (tests in test-driven development)
- Usenet posts (archived in Google Groups). Early examples of the name: [test driven programming](https://groups.google.com/g/comp.software.extreme-programming/c/EU7FSxqmnGw/m/IrTqQ5kr6CEJ) (2000-08-14), [test driven design](https://groups.google.com/g/comp.software.extreme-programming/c/3a14vRk5vsk/m/WMHlyt49PA8J) (2000-08-23), [Peter van Rooijen](https://groups.google.com/g/comp.object/c/qbPzdu7Qt18/m/kUBFfOC_2Z0J) (2001-10-18), [Dave Astels](https://groups.google.com/g/comp.lang.java.programmer/c/dyE3gKO2pVk/m/o6OjCP0n5VQJ) (2001-10-23). Dates are as displayed in Japan time
- Yahoo! Groups “[testdrivendevelopment](http://web.archive.org/web/20020604034649/http://groups.yahoo.com/group/testdrivendevelopment/)” (archived copy from June 2002). Passage cited: date of creation (2002-02-07)
- Larman, C., & Basili, V. R. (2003). [Iterative and Incremental Development: A Brief History](https://doi.org/10.1109/MC.2003.1204375). *Computer*, 36(6), 47–56. Passage cited: the section on the period before 1970
- Barr, E. T., Harman, M., McMinn, P., Shahbaz, M., & Yoo, S. (2015). [The Oracle Problem in Software Testing: A Survey](https://doi.org/10.1109/TSE.2014.2372785). *IEEE Transactions on Software Engineering*, 41(5), 507–525 ([authors' publicly available version](https://earlbarr.com/publications/testoracles.pdf)). Passages cited: sections 1 and 3.1 (the four categories of research), the beginning of section 6 (criteria that apply to most programs), the beginning of section 5 (how derived criteria can shift), section 5.3 (regression testing)
- Feathers, M. “[Characterization Testing](https://michaelfeathers.silvrback.com/characterization-testing)” (2016-08-08). Passages cited: how to write tests that capture current behavior, why this can seem like cheating and what makes it worthwhile
- Martin, R. C. “[The Cycles of TDD](https://blog.cleancoder.com/uncle-bob/2014/12/17/TheCyclesOfTDD.html)” (2014-12-17). Passage cited: the three laws
- Martin, R. C. “[REPL Driven Design](https://blog.cleancoder.com/uncle-bob/2020/05/27/ReplDrivenDesign.html)” (2020-05-27). Passages cited: the way of proceeding by trying things out with production data, the comparison with test-driven development
- Shore, J., & Warden, S. “[Test-Driven Development](https://www.jamesshore.com/v2/books/aoad2/test-driven_development)” in *The Art of Agile Development* (2nd edition) (authors' publicly available version). Passages cited: the section on how to proceed, comparing the result with the prediction, building something to explore the possibilities and then rebuilding it
- Hansson, D. H. “[TDD is dead. Long live testing.](https://dhh.dk/2014/tdd-is-dead-long-live-testing.html)” (2014-04-23). Passages cited: why he rejects writing tests first, the tests he keeps
- Hansson, D. H. “[Test-induced design damage](https://dhh.dk/2014/test-induced-design-damage.html)” (2014-04-29). Passages cited: judging design by its clarity, whether design or tests provide the guidance, when to add tests
- Shubin, I. “[Visual Test-Driven Development For Responsive Interface Design](https://www.smashingmagazine.com/2015/04/visual-test-driven-development-responsive-interface-design/)” (2015-04-07). Passage cited: the section on drawing a sketch and writing tests
- Storybook “[Visual testing in Storybook](https://storybook.js.org/tutorials/ui-testing-handbook/react/en/visual-testing/)” (UI Testing Handbook). Passages cited: checking by eye, comparing screenshots
- Playwright “[Visual comparisons](https://playwright.dev/docs/test-snapshots)”. Passage cited: how the first screenshot is made
- Jest “[Snapshot Testing](https://jestjs.io/docs/snapshot-testing)”. Passages cited: how the first snapshot is made, the question and answer about the relationship to test-driven development
- Koskela, L. (2007). *Test Driven: Practical TDD and Acceptance TDD for Java Developers*. Manning. Chapter 8 ([publisher's introduction](https://www.manning.com/preview/test-driven/chapter-8)). Passages cited: the introduction to the chapter and the set of questions
- ITU-T (2023). [Recommendation P.910](https://www.itu.int/rec/T-REC-P.910-202310-S): *Subjective video quality assessment methods for multimedia applications* (October 2023 edition. A newer edition is now available). Passages cited: 8.1 (the method of viewing videos one at a time), the section on the method of comparing with the original video, 10.1 (number of participants)
- Zhang, T., et al. (2024). [Rethinking Human Evaluation Protocol for Text-to-Video Models](https://arxiv.org/abs/2406.08845). arXiv:2406.08845v4. Passages cited: section 1, sections 4.1–4.3 (aspects considered, how selections are made, number of participants, agreement among answers)
- Rittel, H. W. J., & Webber, M. M. (1973). [Dilemmas in a General Theory of Planning](https://doi.org/10.1007/BF01405730). *Policy Sciences*, 4, 155–169. Passages cited: the comparison of the two kinds of problems, the third and fourth properties of planning problems
- Ivory, M. Y., & Hearst, M. A. (2001). [The State of the Art in Automating Usability Evaluation of User Interfaces](https://webtango.berkeley.edu/papers/ue-survey/p470-ivory.pdf). *ACM Computing Surveys*, 33(4), 470–516. Passages cited: section 1 and the discussion near the end of what automated evaluation cannot capture
- Fowler, M. “[Exploratory Testing](https://martinfowler.com/bliki/ExploratoryTesting.html)” (2019-11-18). Passage cited: the explanation of exploratory testing
- Fowler, M. “[Mocks Aren't Stubs](https://martinfowler.com/articles/mocksArentStubs.html)” (2007-01-02). Passage cited: the section “Classical and Mockist Testing” (the two schools, behavior-driven development)
- North, D. “[Introducing BDD](https://dannorth.net/blog/introducing-bdd/)” (2006). Passages cited: why “test” was renamed “behavior”, how to write scenarios
- Anthropic “[Demystifying evals for AI agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents)” (2026-01-09). Passages cited: the recommendation to use evaluation-driven development, the three kinds of grading
- Coleman, T. “[Visual Test Driven Development](https://www.chromatic.com/blog/visual-test-driven-development/)” (2017-05-04). Passages cited: the sections “Visual Testing” and “Visual TDD”
- Karac, I., & Turhan, B. (2018). [What Do We (Really) Know about Test-Driven Development?](https://doi.org/10.1109/MS.2018.2801554) *IEEE Software*, 35(4), 81–85. Passages cited: p.82 (table summarizing the research), p.83 (comparison of intervals and order, the study of 39 people, the authors' own experiment, 12%), p.84 (thinking about the shape of the program in advance, the lack of firm evidence)
- Kohavi, R., Longbotham, R., Sommerfield, D., & Henne, R. M. (2009). [Controlled Experiments on the Web: Survey and Practical Guide](https://doi.org/10.1007/s10618-008-0114-1). *Data Mining and Knowledge Discovery*, 18, 140–181. Passages cited: section 1 (dividing participants into two groups for comparison), 3.1 (choosing a measure), 3.5.3 (using a test to check that nothing changes after rebuilding), 3.6 (the reason remains unknown, the duration of the test), 6.3 (agreeing on a measure in advance, when no difference appears, when a difference appears but the change is rejected, using results in planning)
- Cook-Greuter, S. R. (2013). [Nine Levels of Increasing Embrace in Ego Development: A Full-Spectrum Theory of Vertical Growth and Meaning Making](https://web.archive.org/web/20140928135208/http://www.cook-greuter.com/Cook-Greuter%209%20levels%20paper%20new%201.1%2714%2097p%5B1%5D.pdf) (prepublication version made publicly available by the author). Passages cited: those for which page numbers are given in the table of stages
- Newcombe, C., Rath, T., Zhang, F., Munteanu, B., Brooker, M., & Deardeuff, M. (2014). Use of Formal Methods at Amazon Web Services. Amazon.com document ([PDF](https://6826.csail.mit.edu/2019/papers/formal-methods-amazon.pdf)). Passages cited: the section “First Big Success at Amazon” (the error that slipped through), the section on writing the design in mathematical form
