---
title: "What Is a Design Pattern?"
status: English edition of READER-design-patterns.md, translated by Claude (2026-12-29) from the Japanese version last updated on 2026-12-29. The version it was translated from is recorded in docs/en-editions/translated-from.tsv. The UML marks and the figure drawn from them stay on the Japanese page only. Links to pages without an English edition go to the Japanese page with "(in Japanese)". When the Japanese page changes, change this page in the same piece of work.
date: 2026-12-29
---

# What Is a Design Pattern?

<div class="reader-lead glow-card" id="dp-gist"><span class="reader-lead__label">In short</span>
<p>On this page Claude answers a question from pjdhiro by looking into papers and talks of the time, and explains the concept of the design pattern and its history.</p>
<p>Question: what is it that design patterns give a name to?</p>
<p>Answer for now: they give a name to a pair, a design problem met again and again and the way of solving it.</p>
<p>Outline: the page sets down a provisional definition, looks at how design patterns have been described, their history and why a name for them was needed, and goes on to what they contain and how they are divided, what they are easily confused with, and how they are used on this site.</p>
</div>

Where they are used on this site is on the following page.

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="site-design-patterns-en.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">Connecting This Site to Design Patterns</span><span class="reader-linkcard__sub">The result of applying the 23 patterns from three viewpoints: arranging content, programs, and the theory and its methods</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/site-design-patterns-en.html</span></span>
</a>
</div>

<p class="reader-summary__title">Overview</p>

<p class="reader-lead"><span class="reader-lead__label">Question</span>What is it that design patterns give a name to?</p>

<div class="reader-lead"><span class="reader-lead__label">Current answer</span>
<p>When people design, they meet very similar problems again and again. A design pattern is a solution that has worked, written down together with the situations in which it can be used and what happens when it is used, and given a short name.</p>
<p>With a name, ideas about design can be conveyed to others without a long explanation. This way of thinking began in the design of buildings and towns, was tried in software in 1987, and spread through a book by four authors in 1994.</p>
</div>

<details><summary>Key points — definition, this page's viewpoint, conditions where it works</summary>

<div class="tablefit cols-2">

| Item | Content |
|---|---|
| Definition on this page | A pair of a design problem met again and again and the way of solving it, given a name and put into a form that can be handed to others |
| This page's viewpoint | It looks less at how clever the solutions are than at how giving them names made it possible to pass on experience |
| Conditions where it works | When the same problem has been met many times, and there is already a solution that has worked |

</div>

</details>

## How can design patterns be provisionally defined?

<!--OPEN-->

This site provisionally defines a design pattern as a pair of a design problem met again and again and the way of solving it, given a name and put into a form that can be handed to others.

In a paper of 1993, Gamma and three co-authors gave <a href="https://web.archive.org/web/2015/http://www.cs.duke.edu/courses/fall00/cps108/readings/patterns-orig.pdf">three essential parts of a pattern</a> (pp.2–3): an abstract description of how objects are combined, the design problem that it solves, and the consequences of using it. They write that a good name is vital, because it will become part of the design vocabulary (p.4).

Seen in an example from this site, it looks like this.

<div><div class="tablefit ks-stack"><table><thead><tr><th>Part</th><th>Example: <a href="site-design-patterns-en.html#proxy-going-to-fetch-only-when-pressed">Proxy</a></th></tr></thead><tbody><tr><td>Situation</td><td>There are many links that show a passage of another page, as in "<a href="mind-state-words.html#言葉ごとの受け取られ方" hreflang="ja">How words are misread by state of mind</a>" (in Japanese)</td></tr><tr><td>Problem</td><td>If every passage is loaded beforehand, the page becomes slow to load</td></tr><tr><td>Solution</td><td>Put a stand-in there, and <a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/pd/src/reader-peek.js#L272-L281">fetch the passage</a> when the link is pressed</td></tr><tr><td>Consequences</td><td>The page itself loads quickly. After pressing a link, one waits for the passage to load</td></tr></tbody></table></div></div>

## How have design patterns been described until now?

<!--OPEN-->

<div><div class="tablefit ks-stack cases even"><table><thead><tr><th>Who (where to check)</th><th>What they said</th><th>Example they gave</th></tr></thead><tbody><tr><td>Beck and Cunningham (<a href="https://c2.com/doc/oopsla87.html">report of 1987</a>)</td><td>Something that leads a designer to ask the right questions at the right time. It lets the people who use a thing design it themselves</td><td>Five for designing screens, such as "Window Per Task" and "Short Menus"</td></tr><tr><td>Gamma and three co-authors (<a href="https://web.archive.org/web/2015/http://www.cs.duke.edu/courses/fall00/cps108/readings/patterns-orig.pdf">paper of 1993</a>, pp.1–2)</td><td>A mechanism for expressing design experience. It becomes a common vocabulary, and also a building block for putting together larger designs</td><td>MVC, a structure that separates the content from how it is shown. How it is shown can be chosen separately from the content</td></tr><tr><td>Norvig (<a href="https://norvig.com/design-patterns/design-patterns.pdf">talk of 1996</a>, slides 9–10)</td><td>In Lisp or Dylan, 16 of the 23 become simpler or invisible. It depends on which language one writes in</td><td><a href="site-design-patterns-en.html#the-harness-rules-and-tools-for-working-with-ai">Command</a>, <a href="site-design-patterns-en.html#strategy-preparing-several-ways-of-seeing-with-which-to-read-the-same-site">Strategy</a>, <a href="site-design-patterns-en.html#the-background-pictures-a-shared-skeleton-with-parts-swapped-in">Template Method</a> and <a href="site-design-patterns-en.html#page-marks-adding-ways-of-reading-with-visitor">Visitor</a>, in languages where functions can be handled as values</td></tr><tr><td>Alexander (<a href="https://www.patternlanguage.com/archive/ieee.html">talk of 1996</a>)</td><td>As a tool for exchanging ideas they are useful. The power to generate a coherent whole he has not yet seen much of in software patterns</td><td>Buildings built with their own patterns. Features here and there got better, perhaps the daylight or an entrance, but the buildings as wholes did not reach what had been aimed at</td></tr><tr><td>Gamma (<a href="https://www.artima.com/articles/how-to-use-design-patterns">article of 2005</a>)</td><td>Do not throw them into a design from the start. Put them in once there is trouble, while reworking the design</td><td>A story of someone who tried to use all 23 in one program and managed only 20</td></tr></tbody></table></div></div>

The word is the same, but where each one looks is different. Passing experience on to others, writing it down, what a language lacks, the coherence of the whole, and the time to use them are each one side of design patterns.

## Where did the term design pattern come from?

<!--OPEN-->

The "pattern language", born in architecture, moved to software.

<div><div class="tablefit ks-stack years"><table><thead><tr><th>Year (where to check)</th><th>What happened</th></tr></thead><tbody><tr><td>1977 (<a href="https://www.patternlanguage.com/labyrinth/apl-tour1.html">introduction on the authors' site</a>)</td><td>The architect Alexander and his colleagues publish <em>A Pattern Language</em>. It lines up 253 patterns for towns, buildings and construction, so that the people who live there can design for themselves</td></tr><tr><td>1987 (<a href="https://c2.com/doc/oopsla87.html">report</a>)</td><td>Beck and Cunningham hand five patterns for designing screens to specialists in the application area. After one day of practice, they were able to write reasonable screen specifications</td></tr><tr><td>1990 (<a href="https://c2.com/ppr/wiki/WikiPagesAboutWhatArePatterns/HistoryOfPatterns.html">record by those involved</a>)</td><td>At a conference in Ottawa, Anderson holds a gathering called "Toward an Architecture Handbook". Gamma and Helm meet for the first time</td></tr><tr><td>1991 (<a href="https://c2.com/ppr/wiki/WikiPagesAboutWhatArePatterns/HistoryOfPatterns.html">record by those involved</a>)</td><td>Gamma and Helm begin writing a catalog of patterns in the summer. The four who would later write the book are all present at a workshop of a conference the same year</td></tr><tr><td>1992 (<a href="https://web.archive.org/web/2015/http://www.cs.duke.edu/courses/fall00/cps108/readings/patterns-orig.pdf">paper of 1993</a>, p.2 and reference 11)</td><td>Gamma's doctoral thesis becomes a book. The design patterns taken out of ET++, an application framework, become the starting point of the work of the four</td></tr><tr><td>1993 (<a href="https://web.archive.org/web/2015/http://www.cs.duke.edu/courses/fall00/cps108/readings/patterns-orig.pdf">paper</a>, Table 1 on p.3 and the list on p.13)</td><td>The four publish their first paper. 23 patterns are already lined up at this point</td></tr><tr><td>1994 (<a href="https://c2.com/ppr/wiki/WikiPagesAboutWhatArePatterns/HistoryOfPatterns.html">record by those involved</a>)</td><td>In August, PLoP, the first conference for bringing patterns together. The book by the four, <em>Design Patterns</em>, is ready in time for a conference in October</td></tr><tr><td>2009 (<a href="https://www.informit.com/articles/article.aspx?p=1404056">interview with three of them</a>)</td><td>Three of the authors look back on the book. Gamma presents notes from 2005 on how the authors would revise it: moving <a href="site-design-patterns-en.html#interpreter-reading-a-one-line-mark-and-turning-it-into-a-figure">Interpreter</a> and <a href="site-design-patterns-en.html#the-2-that-overlap-only-in-part">Flyweight</a> to a separate group, and adding Null Object and others. Gamma says he is in favor of dropping <a href="site-design-patterns-en.html#singleton-making-only-one-window-used-by-all">Singleton</a></td></tr></tbody></table></div></div>

In the 1993 paper there are four names different from today's: Glue, Wrapper, Solitaire and Walker. Comparing the descriptions, they seem to correspond to Facade, Decorator, Singleton and Visitor respectively. The names too may have been chosen again as the patterns were used.

The four are called the Gang of Four, and GoF is short for this.

## Why was the term design pattern needed?

<!--OPEN-->

There were already fixed notations and procedures for design. What was lacking was a form for passing on experience.

The four saw good designers as relying not only on rules of notation and procedure but on a large amount of experience (<a href="https://web.archive.org/web/2015/http://www.cs.duke.edu/courses/fall00/cps108/readings/patterns-orig.pdf">paper of 1993</a>, p.1). If that experience has no name, the next person has to find the same solution again from the beginning.

Alexander put written patterns in the place of knowledge that had until then been passed on between generations without anyone noticing. Rochat and Cunningham set out to borrow that form for the knowledge of software engineering (<a href="https://c2.com/doc/oopsla88.html">report of 1988</a>).

The trouble that the paper and the reports had in view may have been that a design that went well stays inside the person who made it.

## Fine points hidden in the shadow of design patterns

<!--OPEN-->

### The three groups of the 23 patterns

<div><div class="tablefit ks-stack cases even"><table><thead><tr><th>Group (what it helps with)</th><th>Patterns (with links to examples on this site)</th><th>Example on this site</th></tr></thead><tbody><tr><td><b>Creating</b> (Creational)<br>How to create objects</td><td><a href="site-design-patterns-en.html#the-background-pictures-a-shared-skeleton-with-parts-swapped-in">Abstract Factory</a>, <a href="site-design-patterns-en.html#builder-assembling-different-pages-by-the-same-procedure">Builder</a>, <a href="site-design-patterns-en.html#the-background-pictures-a-shared-skeleton-with-parts-swapped-in">Factory Method</a>, <a href="site-design-patterns-en.html#prototype-copying-the-original-passage-and-making-changes">Prototype</a>, <a href="site-design-patterns-en.html#singleton-making-only-one-window-used-by-all">Singleton</a></td><td>Builder: "<a href="debt.html" hreflang="ja">What is debt?</a>" (in Japanese) and "<a href="euler-formula.html" hreflang="ja">Euler's formula</a>" (in Japanese) are assembled by the same procedure</td></tr><tr><td><b>Assembling</b> (Structural)<br>How to combine objects</td><td><a href="site-design-patterns-en.html#adapter-connecting-general-concepts-and-outside-theories-so-that-this-site-can-handle-them">Adapter</a>, <a href="site-design-patterns-en.html#the-background-pictures-a-shared-skeleton-with-parts-swapped-in">Bridge</a>, <a href="site-design-patterns-en.html#composite-a-contents-page-is-also-one-page">Composite</a>, <a href="site-design-patterns-en.html#decorator-layering-onto-the-finished-page-one-by-one">Decorator</a>, <a href="site-design-patterns-en.html#facade-giving-many-pages-one-entrance">Facade</a>, <a href="site-design-patterns-en.html#the-2-that-overlap-only-in-part">Flyweight</a>, <a href="site-design-patterns-en.html#proxy-going-to-fetch-only-when-pressed">Proxy</a></td><td>Adapter: the page "<a href="mintzberg-schools-en.html">Mintzberg's Schools, Seen Through Driving Sources and the Flow of Creation</a>" connects an outside theory to this site's way of seeing</td></tr><tr><td><b>Behaving</b> (Behavioral)<br>How objects act on one another and divide responsibilities</td><td><a href="site-design-patterns-en.html#chain-of-responsibility-passing-a-pressed-link-to-a-handler-that-can-take-it">Chain of Responsibility</a>, <a href="site-design-patterns-en.html#the-harness-rules-and-tools-for-working-with-ai">Command</a>, <a href="site-design-patterns-en.html#interpreter-reading-a-one-line-mark-and-turning-it-into-a-figure">Interpreter</a>, <a href="site-design-patterns-en.html#iterator-going-on-to-the-next-without-returning-to-the-shelf">Iterator</a>, <a href="site-design-patterns-en.html#mediator-gathering-the-opening-and-closing-of-windows-into-one-handler">Mediator</a>, <a href="site-design-patterns-en.html#memento-going-back-to-the-window-that-was-open-before">Memento</a>, <a href="site-design-patterns-en.html#observer-letting-everyone-know-that-the-language-has-changed">Observer</a>, <a href="site-design-patterns-en.html#the-2-that-overlap-only-in-part">State</a>, <a href="site-design-patterns-en.html#strategy-preparing-several-ways-of-seeing-with-which-to-read-the-same-site">Strategy</a>, <a href="site-design-patterns-en.html#the-background-pictures-a-shared-skeleton-with-parts-swapped-in">Template Method</a>, <a href="site-design-patterns-en.html#page-marks-adding-ways-of-reading-with-visitor">Visitor</a></td><td>Iterator: the "Previous / Next" found at the bottom of the Japanese edition of "<a href="abilities-en.html#looking-at-abilities">Contents: Abilities</a>" and elsewhere</td></tr></tbody></table></div></div>

The aim of each one is in the list in "[Connecting This Site to Design Patterns](site-design-patterns-en.html)".

### What they are easily confused with

<div><div class="tablefit ks-stack years"><table><thead><tr><th>Something similar (example)</th><th>Difference from design patterns</th></tr></thead><tbody><tr><td>Framework (ET++, from which Gamma took out patterns)</td><td>It is written as a program, and becomes a base that runs as it is. A pattern is a way of thinking, and one writes it oneself each time it is used</td></tr><tr><td>Idiom (ways of writing C++ that Coplien collected in a book)</td><td>A concrete way of writing in one particular language. Patterns usually do not depend on the language</td></tr><tr><td>Pattern language (the <a href="https://www.patternlanguage.com/labyrinth/apl-tour1.html">253 patterns for towns and buildings</a> of Alexander and his colleagues)</td><td>Many patterns are connected, and lead a design from beginning to end. The four write that their own patterns are not yet as coherent as that</td></tr></tbody></table></div></div>

All three are based on chapter 5, "Related Work" (pp.9–10), of the <a href="https://web.archive.org/web/2015/http://www.cs.duke.edu/courses/fall00/cps108/readings/patterns-orig.pdf">paper of 1993</a>.

How they differ from words with similar names, such as design rules and design theory, is in "[Design rules, design patterns and the like: which word to use when](design-words.html)" (in Japanese).

### What this does not say

- It does not say that the more patterns are used, the better the design becomes. Gamma gives trying to use all 23 as an example of a poor way of using them (<a href="https://www.artima.com/articles/how-to-use-design-patterns">article of 2005</a>).
- Nor does it say that they are new inventions. The four put in their catalog only what had actually been used and had worked (<a href="https://web.archive.org/web/2015/http://www.cs.duke.edu/courses/fall00/cps108/readings/patterns-orig.pdf">paper of 1993</a>, p.2).

## Applied to the five stages of creation

<!--OPEN-->

The application is on hold. Whether design patterns can be seen as a process in one of the five stages of creation (field, wave, edge, vortex, bundle) has not yet been judged.

There are three statements that look as if they could be clues.

- **Their worth is seen only after trouble:** Gamma says that one probably appreciates a pattern only after feeling the pain of a design, such as a single change spreading its effects here and there (<a href="https://www.artima.com/articles/how-to-use-design-patterns">article of 2005</a>).
- **The same shape is found in separate places:** Most of the patterns in the catalog of the four have been used at least twice. They were either found independently or have been used in a variety of fields (<a href="https://web.archive.org/web/2015/http://www.cs.duke.edu/courses/fall00/cps108/readings/patterns-orig.pdf">paper of 1993</a>, p.2).
- **Gathering them does not always make a whole:** Alexander says that many of the pattern languages they made were collections of good ideas but did not generate coherent designs (<a href="https://www.patternlanguage.com/archive/ieee.html">talk of 1996</a>).

## How are design patterns used within this site?

<!--OPEN-->

On this site, three kinds of talk about design patterns overlap.

- **Arranging content:** This is about knowledge management. The writer uses them to decide the role of a page. A contents page is a Facade, and a page that connects a general concept or an outside theory is an Adapter.
- **Programs:** This is about coding. The writer assembles pages and makes the screen work. The small pop-up window has the same form as Proxy.
- **The theory and its methods:** This is about the reader consulting this site like a book of design patterns. The reader looks up names given to things that come up again and again, such as "[the shape of debt](shape-of-debt-en.html)".

How to tell the three apart, with actual examples, is in "[Three viewpoints that are easily mixed up](site-design-patterns-en.html#sdp-views)".

"[Design Patterns of Information Processing](information-processing-patterns-en.html)", which is under construction, is a page that looks for the patterns that appear many times in the information processing of people and projects. It is not an explanation of the 23 patterns.

## How might it be received, depending on the stage of development?

<!--OPEN-->

The same term "design pattern" may sound like something different depending on the stage of development of the person receiving it. Here the page looks at what the list of 23 patterns is likely to be received as when someone recommends it.

From here on is this page's inference. It is lined up row by row with the statements of Cook-Greuter, a researcher of development, that were used as its basis. All the features of each stage are in "<a href="stage-descriptions-en.html#stage-features" data-peek-remote>Features of the stages</a>".

<div id="dp-stages-table" data-peek-title="How &quot;design pattern&quot; is received">

<!--WORD-TABLE:design-patterns-en-->

</div>

Patterns were made as a common vocabulary for conveying ideas about design to one another. Even when people use the same names, if some hear them as rules to be kept and others as tools to be chosen, they may talk past each other.

Source: [Cook-Greuter (2013)](https://web.archive.org/web/20140928135208/http://www.cook-greuter.com/Cook-Greuter%209%20levels%20paper%20new%201.1%2714%2097p%5B1%5D.pdf) "Nine Levels of Increasing Embrace in Ego Development: A Full-Spectrum Theory of Vertical Growth and Meaning Making" (a pre-publication draft made public by the author). The page numbers are those printed in this draft. In the Japanese original, the translation is by Claude.

## Held questions

<!--OPEN-->

- As patterns are gathered, do they become a coherent whole?

<details><summary>More — where this question comes from</summary>

Alexander says that in the buildings built with their own patterns too, parts got better, but they did not reach what had been aimed at (<a href="https://www.patternlanguage.com/archive/ieee.html">talk of 1996</a>).

</details>

## How this page was made

The 1993 paper by the four was read in the Wayback record of a copy that had been placed on a course page of Duke University. The page numbers are those of that copy. The aims and groups of the 23 were checked against the table and list in the paper and against course materials of Carnegie Mellon University. The events from 1990 to 1994 are based on a record that those involved wrote afterwards. How design patterns may be received at each stage is Claude's inference, and has not been checked by asking people. Claude is responsible for the text.

## Sources

- Beck, K. & Cunningham, W. (1987). [Using Pattern Languages for Object-Oriented Programs](https://c2.com/doc/oopsla87.html). Technical Report CR-87-43.
- Rochat, R. & Cunningham, W. (1988). [The Vision of the Pattern Language of Programs](https://c2.com/doc/oopsla88.html).
- Gamma, E., Helm, R., Johnson, R. & Vlissides, J. (1993). [Design Patterns: Abstraction and Reuse of Object-Oriented Design](https://doi.org/10.1007/3-540-47910-4_21). ECOOP ’93, LNCS 707, 406–431. ([Copy on a university course page](https://web.archive.org/web/2015/http://www.cs.duke.edu/courses/fall00/cps108/readings/patterns-orig.pdf))
- Alexander, C. (1996). [The Origins of Pattern Theory](https://www.patternlanguage.com/archive/ieee.html). Record of a talk at OOPSLA ’96.
- Norvig, P. (1996). [Design Patterns in Dynamic Programming](https://norvig.com/design-patterns/design-patterns.pdf). Slides of a talk.
- Venners, B. (2005). [How to Use Design Patterns: A Conversation with Erich Gamma, Part I](https://www.artima.com/articles/how-to-use-design-patterns).
- O’Brien, L. (2009). [Design Patterns 15 Years Later](https://www.informit.com/articles/article.aspx?p=1404056).
- [History Of Patterns](https://c2.com/ppr/wiki/WikiPagesAboutWhatArePatterns/HistoryOfPatterns.html). Portland Pattern Repository (a wiki page written by those involved).
- [An Introduction to A Pattern Language, the Book](https://www.patternlanguage.com/labyrinth/apl-tour1.html). PatternLanguage.com.
- Cook-Greuter, S. R. (2013). [Nine Levels of Increasing Embrace in Ego Development](https://web.archive.org/web/20140928135208/http://www.cook-greuter.com/Cook-Greuter%209%20levels%20paper%20new%201.1%2714%2097p%5B1%5D.pdf). A pre-publication draft made public by the author.
- Le Goues, C. & Vasilescu, B. (2022). [A Quick Tour of all 23 GoF Design Patterns](https://cmu-17-214.github.io/s2022/slides/20220419-design-patterns-tour.pdf). Course material.
