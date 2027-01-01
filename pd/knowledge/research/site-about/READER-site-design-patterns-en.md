---
title: "Connecting This Site to Design Patterns"
status: English edition of READER-site-design-patterns.md, translated by Claude (2026-12-29) from the Japanese version last updated on 2026-12-29. The version it was translated from is recorded in docs/en-editions/translated-from.tsv. The UML marks and the figure drawn from them stay on the Japanese page only. Links to pages without an English edition go to the Japanese page with "(in Japanese)". When the Japanese page changes, change this page in the same piece of work.
date: 2026-12-29
---

# Connecting This Site to Design Patterns

<div class="reader-lead glow-card" id="sdp-gist"><span class="reader-lead__label">In short</span>
<p>On this page Claude, in answer to a question from pjdhiro, looks into the pages and the programs of this site and describes how the site is made with the names of design patterns.</p>
<p>Question: where and how are design patterns used on this site?</p>
<p>Answer for now: the writer uses them in two places, in arranging the content and in the programs. Readers find names here for what comes up again and again in the mind and in creation, and for the steps of designing how a project proceeds.</p>
<p>Outline: the page first lists the 23, then uses an example to show how to tell apart three viewpoints that are easily mixed up. It goes on to actual cases in the content, the programs, and the theory and how-to, and ends with what does not fit.</p>
</div>

The explanation of design patterns themselves, and their history, are on another page.

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="design-patterns-en.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">What Is a Design Pattern?</span><span class="reader-linkcard__sub">A name given to a design problem met again and again, together with the way of solving it. Definition, how it has been described, and history</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/design-patterns-en.html</span></span>
</a>
<a class="reader-linkcard glow-link" href="site-architecture-en.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">Contents: Types of Pages</span><span class="reader-linkcard__sub">Guides to the types of pages, and to the pages that read this site through several ways of seeing</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/site-architecture-en.html</span></span>
</a>
</div>

<p class="reader-summary__title">Overview</p>

<p class="reader-lead"><span class="reader-lead__label">Question</span>Where and how are design patterns used on this site?</p>

<div class="reader-lead"><span class="reader-lead__label">Current answer</span>
<p>A design pattern is a name given to a design problem met again and again, together with the way of solving it. Here the 23 patterns that Gamma and three co-authors put together were compared with how this site is made.</p>
<p>Design patterns come up on this site in three ways, which overlap. One is about knowledge management: how the writer arranges the content. One is about coding: the writer writes the screens and mechanisms of the pages. One is about the reader consulting this site like a book of design patterns. The chapters too are divided into these three.</p>
<p>Only two were given a pattern's name in the design: Facade, for contents pages, and Adapter, which connects general concepts and outside theories. The others were solutions to troubles, worked out one by one, that turned out afterwards to have the same form as a pattern.</p>
<p>Once the names are known, how this site is made can be read with forms known in software as a clue.</p>
</div>

## The list of the 23 patterns

<!--OPEN-->

The 23 patterns are lined up by three viewpoints. The difference is who uses them, and to do what.

<div><div class="tablefit ks-stack"><table><thead><tr><th>Viewpoint</th><th>Who does what</th><th>Example</th></tr></thead><tbody><tr><td><b>① Arranging content</b></td><td>The writer divides pages and connects them</td><td><a href="shelf-mind.html">Contents: Movements of the Mind</a> (in Japanese)</td></tr><tr><td><b>② Programs</b></td><td>The writer makes the mechanism that turns manuscripts into pages and delivers them</td><td>The tools that draw figures, the single entry point for the checks</td></tr><tr><td><b>③ Theory and how-to</b></td><td>The reader takes home what is written, and uses it in their own situation</td><td><a href="design-flow.html">The Flow of Project Design</a> (in Japanese)</td></tr></tbody></table></div></div>

<div><p>Of the 23, 21 are used and 2 overlap only in part. The names of the patterns lead to the explanations below, and the cases lead to the places themselves. A link to a program opens that line in the version of December 24, 2026.</p></div>

### The 21 that are used

<div><p>One pattern is used in various places. Facade and Strategy, for example, are found in all three viewpoints. "What differs" at the end of a cell is where it differs from the definition of the pattern.</p><p>Facade, and Adapter in ①, are named as such in the design. The others have not been given the name, but work in the same form.</p></div>

<div><div class="tablefit ks-stack cases four"><table><thead><tr><th>Pattern (aim)</th><th>① Arranging content</th><th>② Programs</th><th>③ Theory and how-to</th></tr></thead><tbody><tr><td><a href="#facade-giving-many-pages-one-entrance">Facade</a> (give one entrance to complicated content)</td><td>Contents pages: <a href="shelf-mind.html">Movements of the Mind</a> (in Japanese), <a href="shelf-ai-society.html">Problems of the AI Society</a> (in Japanese), <a href="site-architecture-en.html">Types of Pages</a><br>Entrance for AI: <a href="https://uminomae.github.io/project-design-theory/llms.txt">llms.txt</a><br>What differs: it only shows the way. Reading on is up to the reader</td><td><a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/scripts/check.sh#L15-L19">The single entry point</a> that runs some sixty checks at once</td><td>How-to: <a href="project-pattern-facade.html">A Design Pattern for Projects: Facade</a> (in Japanese)<br>Example of a result: <a href="design-flow.html#図の読み方">The Flow of Project Design</a> (in Japanese)</td></tr><tr><td><a href="#adapter-connecting-general-concepts-and-outside-theories-so-that-this-site-can-handle-them">Adapter</a> (change something whose interface does not match into the interface that is wanted)</td><td>Connecting outside theories: <a href="mintzberg-schools-en.html">Mintzberg's schools</a>, <a href="peirce-love-abduction-en.html">Peirce's creative love</a><br>Connecting terms: <a href="debt-shapes-en.html">the shape of debt</a>, <a href="intrinsic-motivation-misreadings-en.html">misreadings of intrinsic motivation</a></td><td>Turns the replies of eight search services into <a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/scripts/find_source.py#L427-L433">one form</a></td><td>How-to: <a href="project-pattern-adapter-en.html">A Design Pattern for Projects: Adapter</a><br>Connecting a borrowed structure to one's own question: <a href="fundamental-theorem-of-algebra-analogy-en.html#provisionally-applying-the-characters-of-the-formula">the solutions of an equation and the self</a>, <a href="analogy.html#類推は仮説をどこで生むか">heat and attraction</a> (in Japanese)<br>What differs: the answer that comes out is conjecture until it is checked</td></tr><tr><td><a href="#composite-a-contents-page-is-also-one-page">Composite</a> (treat the part and the whole in the same way)</td><td>A contents page inside a contents page: <a href="abilities-en.html">Contents: Abilities</a> → <a href="cognitive-abilities-en.html">Contents: Cognitive Abilities</a><br>The <a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/pd/pages.json#L5-L17">parts list</a> that counts either of them as one page<br>What differs: one page can be on several contents pages</td><td>—</td><td>—</td></tr><tr><td><a href="#strategy-preparing-several-ways-of-seeing-with-which-to-read-the-same-site">Strategy</a> (make ways of doing something into parts that can be exchanged)</td><td>Ways of seeing with which to read this site: <a href="site-c4-en.html">C4</a>, <a href="site-uml-en.html">UML</a>, <a href="site-dita-en.html">DITA</a><br>What differs: the reader chooses, not the writer</td><td>The <a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/pd/src/reader-microworlds.js#L2081-L2100">lookup table</a> that finds the way of drawing from the name of a figure. Example: <a href="euler-formula.html#同じ数を掛け続けると回り続けることがある">the point that goes on turning</a> (in Japanese)<br>The <a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/pd/src/bootstrap/shaders.js#L42-L52">place that chooses</a> the way of drawing the background to suit the user's machine</td><td>Two ways of matching: <a href="psyche-asis-en.html#nine-types--nine-levels--81-situations">the Enneagram</a> and <a href="psyche-asis-en.html#as-a-simpler-version--looking-at-stages-of-development">stages of development</a><br>What differs: the reader chooses, not the writer</td></tr><tr><td><a href="#observer-letting-everyone-know-that-the-language-has-changed">Observer</a> (when one thing changes, let those watching it know)</td><td>—</td><td>Switching the language in <a href="../ks/">Kesson-Driven Thinking</a>: the <a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/ks/src/i18n.js#L91-L93">place that sends the signal</a> and the <a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/ks/src/main/page-language.js#L68">place that listens</a><br>Turning points in the AI's work: <a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/.claude/settings.json#L33-L40">the start</a> and <a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/.claude/settings.json#L66-L78">before using a tool</a><br>What differs: who listens is decided beforehand</td><td>—</td></tr><tr><td><a href="#the-harness-rules-and-tools-for-working-with-ai">Command</a> (make a request into an object, and store or record it)</td><td>—</td><td>The <a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/cs/src/reports/index.js#L189-L199">place that registers</a> the command to open a window, and the <a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/cs/src/reports/generic-history.js#L213-L228">place that calls it</a><br>Keeps requests to ChatGPT in <a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/scripts/ask-chatgpt.sh#L103-L107">numbered files</a><br>The <a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/.claude/settings.json#L38-L39">commands to run</a> at the turning points are written down<br>What differs: there is no undoing</td><td>The <a href="stages-screener-en.html#reproduce-it-with-claude">request text</a> that the reader takes home and pastes into Claude<br>What differs: the command is ordinary text</td></tr><tr><td><a href="#chain-of-responsibility-passing-a-pressed-link-to-a-handler-that-can-take-it">Chain of Responsibility</a> (pass along in order until someone who can take it is reached)</td><td>—</td><td>The <a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/pd/src/reader-peek.js#L380-L406">handler of the small window</a> looks first at a link that was pressed. If it cannot take it, it goes to the <a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/pd/src/reader-flow.js#L69-L78">handler that moves to the place</a><br>What differs: it is the browser's mechanism that passes it along in order</td><td>—</td></tr><tr><td><a href="#mediator-gathering-the-opening-and-closing-of-windows-into-one-handler">Mediator</a> (gather the exchanges between objects into one go-between)</td><td>—</td><td>The <a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/pd/src/app/modal-router.js#L4">handler</a> in charge of the windows of HOME. Example: <a href="../index.html?about=">the overview window</a> (in Japanese)<br>The <a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/.claude/skills/weekly-review/SKILL.md?plain=1#L10-L16">control tower</a> of the weekly review<br>What differs: the work gathers in the go-between</td><td>—</td></tr><tr><td><a href="#the-background-pictures-a-shared-skeleton-with-parts-swapped-in">Template Method</a> (fix the skeleton of a procedure, and leave some of the steps to lower-level parts)</td><td>The format of "What Is …?" pages: <a href="debt.html">What Is Debt?</a> (in Japanese), <a href="uml-en.html">What Is UML?</a><br>What differs: it is a form in which the order of the parts is fixed</td><td>The <a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/cs/src/scene/core.js#L336-L369">skeleton</a> of the background pictures. The steps for each picture are <a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/cs/src/scene/scene-hold.js#L762-L772">swapped in</a><br>The <a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/.claude/skills/weekly-review/reviewer-common.md?plain=1#L1-L7">common rules</a> handed to the reviewers. Only the part each one covers is changed<br>What differs: functions and documents are passed, not inherited</td><td>Applying the <a href="fear-stages-personality-en.html#putting-the-same-three-questions-to-the-four-views-from-the-side-of-fear">same three questions</a> in the same order to four ways of seeing<br>What differs: it is the reader who answers</td></tr><tr><td><a href="#page-marks-adding-ways-of-reading-with-visitor">Visitor</a> (add new operations without changing how the elements are made)</td><td>—</td><td>Going around reading the marks on pages: <a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/pd/scripts/uml_form_marks.py#L509-L528">drawing figures</a>, <a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/pd/scripts/uml_form_marks.py#L540">writing out properties</a>, <a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/pd/scripts/uml_alt.py#L36">turning figures into sentences</a>, <a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/scripts/check-uml-marks.py#L81">checking</a><br>What differs: the pages are only read</td><td>—</td></tr><tr><td><a href="#proxy-going-to-fetch-only-when-pressed">Proxy</a> (stand in for the real thing, and connect when it is needed)</td><td>—</td><td>The small window that opens a passage of another page: <a href="mind-state-words.html#言葉ごとの受け取られ方">the links that open the features of the stages</a> (in Japanese)<br>The <a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/pd/src/reader-peek.js#L272-L281">place that goes to read</a> only when pressed<br>What differs: it shows only one passage</td><td>—</td></tr><tr><td><a href="#decorator-layering-onto-the-finished-page-one-by-one">Decorator</a> (add functions from outside without changing the original)</td><td>—</td><td>The <a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/pd/scripts/build-reader-lp.py#L2786-L2789">four functions</a> that layer things onto a page in order<br>What was layered: <a href="debt.html#db-gist">the frame of the overview</a> (in Japanese), <a href="psyche-asis-en.html#llm-handover">the notes for AI</a><br>What differs: the reader cannot take them off</td><td>—</td></tr><tr><td><a href="#builder-assembling-different-pages-by-the-same-procedure">Builder</a> (separate the procedure of assembling from what the finished thing looks like)</td><td>—</td><td>Hands <a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/pd/scripts/build-reader-lp.py#L70">the material for each page</a> to <a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/pd/scripts/build-reader-lp.py#L2584">the same procedure</a>. What was made: <a href="debt.html">What Is Debt?</a> (in Japanese), <a href="euler-formula.html">What Is Euler's Formula?</a> (in Japanese)<br>What differs: there is only one assembler</td><td>—</td></tr><tr><td><a href="#singleton-making-only-one-window-used-by-all">Singleton</a> (make only one, and let everyone use it)</td><td>—</td><td>The <a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/pd/src/ui/page-summary.js#L88-L102">place that makes only one</a> small window for overviews. Where it is used: "Overview" on the link cards, and <a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/pd/src/ui/design-flow.js#L211">the links in the figure</a> of <a href="design-flow.html">The Flow of Project Design</a> (in Japanese)<br>The <a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/pd/src/reader-peek.js#L429-L431">place that makes only one</a> window for enlarging figures<br>What differs: it is only one within the page that is open</td><td>—</td></tr><tr><td><a href="#interpreter-reading-a-one-line-mark-and-turning-it-into-a-figure">Interpreter</a> (fix the grammar of a small language, and read its sentences)</td><td>—</td><td><a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/pd/scripts/uml_class_marks.py#L44">How the marks are written</a> and the <a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/pd/scripts/uml_class_marks.py#L89">place that reads them</a>. The figure that was drawn: <a href="debt.html#fig-debt-definition">the definition of debt</a> (in Japanese)<br>What differs: a sentence cannot go inside a sentence</td><td>—</td></tr><tr><td><a href="#prototype-copying-the-original-figure-and-replacing-the-names">Prototype</a> (make something by duplicating a sample and changing it)</td><td>The figures of the <a href="site-game-world-en.html#reading-as-a-game-world-model">game world model</a> and the <a href="site-grimoire-en.html#reading-as-a-grimoire">grimoire</a>. The original figure is copied, and the names of the boxes are replaced<br>What differs: nothing is changed but the names of the boxes</td><td>The <a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/pd/src/reader-import.js#L59-L64">place that copies a passage and takes off the numbers</a><br>The <a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/ks/src/main/bootstrap.js#L46-L52">place that copies the camera and uses it in another scene</a><br>Where a copy appears: <a href="creation-framework-use-en.html#2-map-what-you-see-to-the-five-words-which-stage-is-it-now">the explanation of the five words</a><br>What differs: the copying itself is done by the browser and the 3D parts</td><td>—</td></tr><tr><td><a href="#memento-going-back-to-the-window-that-was-open-before">Memento</a> (keep the state at a certain time, and restore it later)</td><td>—</td><td>The <a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/pd/src/app/modal-router.js#L380-L390">place that brings the window back</a> when "Back" is pressed on HOME<br>The <a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/cs/src/main-graphic-mode-runtime.js#L18-L20">place that keeps</a> the settings of the background, and the <a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/cs/src/main-bootstrap.js#L41-L44">place that restores them</a><br>The <a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/scripts/sync-develop.sh#L94-L104">place that goes back to before the start</a> when branches collide<br>What differs: anyone can read the address. The backup of the branch is held by Git</td><td>—</td></tr><tr><td><a href="#iterator-going-on-to-the-next-without-returning-to-the-shelf">Iterator</a> (let things be followed in order without showing how they are made inside)</td><td>—</td><td>"Previous / Next" at the end of a page: at the bottom of the Japanese edition of <a href="abilities-en.html#looking-at-abilities">Contents: Abilities</a><br>The <a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/scripts/page-index.py#L95-L99">place that takes out the content of a page in order</a>, without needing to know how the tree is made<br>The <a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/pd/scripts/build-reader-lp.py#L3000-L3012">place that takes the previous and next from the shelf</a><br>What differs: only for pages that are on a shelf</td><td>—</td></tr><tr><td><a href="#the-background-pictures-a-shared-skeleton-with-parts-swapped-in">Bridge</a> (separate the abstraction from the implementation, so that each can be changed on its own)</td><td>One name, and many theories as its content: <a href="debt.html#負債はこれまでどう言われてきたか">debt</a> (in Japanese), <a href="intrinsic-motivation-en.html#how-has-intrinsic-motivation-been-spoken-of-so-far">intrinsic motivation</a><br>What differs: it does not connect one, but shows them side by side</td><td>Separates how the pictures are used (<a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/cs/src/main-bootstrap.js#L56-L72">the main screen</a>, <a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/cs/src/graphics-entry.js#L37-L59">embedding in a page</a>) from <a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/cs/src/scene-module-loader.js#L5-L13">the three pictures</a>. An example of embedding: <a href="../cs/reader/wave-vortex.html">the page on vortices</a> (in Japanese)<br>What differs: they are connected not by classes but by functions of the same name</td><td>—</td></tr><tr><td><a href="#the-background-pictures-a-shared-skeleton-with-parts-swapped-in">Factory Method</a> (leave the decision of what to make to a lower-level part)</td><td>—</td><td>The <a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/cs/src/scene/core.js#L357">place where the skeleton asks for the picture of the flow</a>. It is the side of each picture that makes it (<a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/cs/src/scene/scene.js#L335-L353">the first</a>, <a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/cs/src/scene/scene-hold.js#L113-L214">the second</a>)<br>What differs: functions are passed, not inherited</td><td>—</td></tr><tr><td><a href="#the-background-pictures-a-shared-skeleton-with-parts-swapped-in">Abstract Factory</a> (make parts that go together as a matching set)</td><td>—</td><td>The <a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/cs/src/scene/core.js#L104-L116">place that receives as a set</a> the functions that make the stars, the points and the flow for each picture. The sets passed: <a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/cs/src/scene/scene.js#L926-L935">the first</a>, <a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/cs/src/scene/scene-hold.js#L762-L772">the second</a><br>What differs: there is no factory class, only a set of functions</td><td>—</td></tr></tbody></table></div></div>

### The 2 that overlap only in part

<div><p>These two share something with the patterns, but saying that they are "used" here would easily mislead.</p><div class="tablefit ks-stack cases four"><table><thead><tr><th>Pattern (aim)</th><th>① Arranging content</th><th>② Programs</th><th>③ Theory and how-to</th></tr></thead><tbody><tr><td><a href="#where-the-content-of-the-theory-looks-similar-to-the-23-patterns">State</a> (when the state inside changes, the behavior changes too)</td><td>—</td><td>The gate's answer changes with <a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/.githooks/pre-commit#L27-L44">whether the mark of the check is there and how old it is</a><br>What differs: it is checked inside one gate</td><td><a href="creation-framework-en.html#the-five-words-and-how-to-tell-which-one-fits">The five stages of creation</a>. The question to ask changes depending on which word fits what is seen<br>What differs: the five also look as if they were happening at the same time<br><a href="#sdp-state">The fear-and-grip state transition model</a>. The way of responding to the same question changes with the state of the mind<br>What differs: the mind does not shift as decided</td></tr><tr><td>Flyweight (support a large number of fine-grained objects by sharing)</td><td>The <a href="stage-descriptions-en.html#stage-features">features of the stages</a>, written in one place, are called from <a href="debt.html#段階によってどう受け取られうるか">What Is Debt?</a> (in Japanese) and others<br>What differs: the aim is to prevent discrepancies</td><td>Within one figure, <a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/pd/scripts/uml_trunk.py#L401-L402">the shape of the arrowhead</a> is written only once, and is <a href="https://github.com/uminomae/project-design-theory/blob/71452edb0388482c69231e8644970f571055605d/pd/scripts/uml_trunk.py#L366">called</a> from every line<br>What differs: the number is small, and whether it becomes lighter has not been measured</td><td>—</td></tr></tbody></table></div></div>

## Three viewpoints that are easily mixed up

<!--OPEN-->

<a id="sdp-views"></a>The three columns of the list are easily mixed up. How to tell them apart is followed here with two connected pages. They are "[What Is the Shape of Debt?](shape-of-debt-en.html)" and "[Connecting Technical, Management, Mind and Comprehension Debt to the Shape of Debt](debt-shapes-en.html)". How these two came to be is followed in order.

### Dividing, and connecting (①)

At first, one page held two things. One was the shape: a gap that was put off builds up, and comes to the surface in a situation where pressure is put on it. The other was about what each of five theories, on technology, management, the mind and so on, says. When they are mixed, even a person who only wants to know the shape ends up reading all five theories.

So the part about the shape was separated into "What Is the Shape of Debt?".

If they are only separated, the connection between the shape and the five theories is cut. What is more, the five theories use different words. The theory of technology says "interest", and the theory of the mind says "fixation". They cannot be lined up as they are.

So another page comes in between, one that maps the theories to the shape. It prepares the same headings for all of them, such as "How it builds up" and "When it comes to the surface", and puts the words of each theory under those headings.

<div><div class="tablefit ks-stack"><table><thead><tr><th>Shared heading</th><th>Words of the theory of technology</th><th>Words of the theory of the mind</th></tr></thead><tbody><tr><td>How it builds up</td><td>The time spent on code that is a little off becomes interest</td><td>Needs that have not been met hold the person back</td></tr><tr><td>When it comes to the surface</td><td>When there is too much of it and it gets out of hand</td><td>When, under stress, the person goes back to an earlier stage</td></tr></tbody></table></div></div>

Coming in between things whose interfaces have different shapes, and making them connect. This is the idea of Adapter in design patterns. Neither the page on the shape, nor a page on a theory such as [What Are Developmental Stages?](developmental-stages-en.html), has to be rewritten to suit the other.

What is being arranged here is where content is placed and how it is connected. It is about knowledge management: putting accumulated knowledge in order so that the people who need it can find it and use it. This is ①.

### Cutting out, and having it taken home (③)

What remained after the separation, "What Is the Shape of Debt?", has only what readers are meant to take home.

For that purpose, this page takes the circumstances of the company out of an example, that of a company that put two people in one post. What remains are questions such as "What was gained first?", "What was put off?", "When does it come to the surface?" and "How is it paid back?", and the name "the shape of debt".

As a story about a company, it would stay hard to use in other situations. Once it is only a shape, a person who has, for example, put off a decision in their own project can notice, "This may be the shape of debt."

Cutting out what happens again and again, giving it a name, and handing it to others. This closely resembles what the book of design patterns does. What has the form of a pattern is not how the page is placed, but what is written on it. This is ③.

### Turning a manuscript into a page and delivering it (②)

What has been decided so far is what to write and where. What was written is still a manuscript, text only (md), and has not become the page that the reader opens (HTML).

Until a manuscript becomes a page, the assembling program, and the rules and tools for working with AI (the harness), do their work. For "What Is the Shape of Debt?" the order was as follows.

<div><div class="tablefit ks-stack"><table><thead><tr><th>Order</th><th>What happens for "What Is the Shape of Debt?"</th><th>Pattern of the same form</th></tr></thead><tbody><tr><td>1</td><td>The three lines of marks placed in the manuscript, "start", "course" and "how to pay back", are read, and the figure at the top is drawn</td><td>Interpreter</td></tr><tr><td>2</td><td>When the manuscript and a template are handed over, the page is made by the same procedure as other pages</td><td>Builder</td></tr><tr><td>3</td><td>The frame of the overview and others are layered onto the finished page</td><td>Decorator</td></tr><tr><td>4</td><td>When one script is called, the checks for broken links and others all run</td><td>Facade</td></tr><tr><td>5</td><td>Before it is recorded, three gates check in order</td><td>None corresponds</td></tr></tbody></table></div></div>

This procedure does not change whether the page is about debt or about the mind. It is not about the content but about the parts of a program and how they work. It is about coding, and this is ②.

### Lining up the three

When the three viewpoints are applied to these two pages, they come out as follows.

<div><div class="tablefit cols-2 ks-stack"><table><thead><tr><th>Viewpoint</th><th>In these two pages</th></tr></thead><tbody><tr><td><b>① Arranging content</b></td><td>The part about the shape is separated, and <a href="debt-shapes-en.html">the page that maps the theories to it</a> connects it with the five theories</td></tr><tr><td><b>② Programs</b></td><td>A figure is drawn from marks, and the page is assembled and checked</td></tr><tr><td><b>③ Theory and how-to</b></td><td>The name <a href="shape-of-debt-en.html">the shape of debt</a>, and the questions, are taken home</td></tr></tbody></table></div></div>

This site is a guide that conveys how to design projects, and that guide is designed too. Because what is being designed is a guide to how to design, "design" and "pattern" come up both in talk about the making side and in talk about what is written.

### The boundary between ① and ③

The two most easily mixed up are ① and ③. This is because both are about pages, not programs.

The boundary is drawn at **whether it can still be used away from this site**.

<div><div class="tablefit ks-stack"><table><thead><tr><th></th><th>① Arranging content</th><th>③ Theory and how-to</th></tr></thead><tbody><tr><td>What has the form of a pattern</td><td>How things are placed and connected</td><td>What is written</td></tr><tr><td>Who uses it</td><td>The writer. Uses it to arrange this site</td><td>The reader. Uses it in their own project</td></tr><tr><td>Away from the site</td><td>It does not remain. Without pages to line up, a contents page does not work</td><td>It remains. If remembered, it can be used in other situations</td></tr><tr><td>Example of Facade</td><td><a href="shelf-mind.html">Contents: Movements of the Mind</a> (in Japanese). An entrance to many pages</td><td><a href="design-flow.html#図の読み方">The Flow of Project Design</a> (in Japanese). An entrance to a complicated activity</td></tr></tbody></table></div></div>

Even with the same Facade, a contents page is an entrance only within this site, while the flow is an entrance also when readers look at their own projects.

Separating the shape of debt into another page also follows this line. On a page that has not been separated, one page may correspond to both ① and ③.

## ① The writer uses them to arrange content

<!--OPEN-->

This is about knowledge management: how to arrange the content. What has the form of a pattern here is not a program but the role of a page. This site has more than two hundred reading pages, and the writer decides what each page is to take care of.

### Facade: giving many pages one entrance

Even when what they want to read is decided, first-time readers do not know which page it is on. A contents page such as [Contents: Movements of the Mind](shelf-mind.html) (in Japanese) writes which pages it lines up and why one would go there, and leaves the content to the pages it leads to.

That the pages inside can also be opened directly is the same as in Facade. What differs is that a contents page only shows the way, and it is the reader who reads on from there.

An entrance is placed for AI as well. [llms.txt](https://uminomae.github.io/project-design-theory/llms.txt) puts together, in one document that is easy for AI to read, what this site is and which page it is good to start reading from.

### Adapter: connecting general concepts and outside theories so that this site can handle them

General concepts and outside theories were not made to fit this site's way of seeing, so they cannot be used as they are within what this site says. An adapter page does not touch the original concept, and ties to it the interpretation on this site and its relations with other concepts. This page is one of them too.

<div><div class="tablefit ks-stack"><table><thead><tr><th>Role in Adapter</th><th>On this site</th><th>Example</th></tr></thead><tbody><tr><td>The side that uses it (Client)</td><td>The theory and pages of this site</td><td>Love-Driven Development and the flow of creation</td></tr><tr><td>The interface that is wanted (Target)</td><td>The angle of this site</td><td>What moves it, and which part of the flow of creation it is looking at</td></tr><tr><td>The original thing (Adaptee)</td><td>A general concept or an outside theory. It is not rewritten</td><td>Mintzberg's ten schools</td></tr><tr><td>What connects (Adapter)</td><td>The page that ties the interpretation and the relations to it</td><td><a href="mintzberg-schools-en.html">The page on Mintzberg's schools</a></td></tr></tbody></table></div></div>

### Strategy: preparing several ways of seeing with which to read the same site

For the same question, "how is this site made?", pages that answer with different ways of seeing, such as [the C4 model](site-c4-en.html), [UML](site-uml-en.html) and [DITA](site-dita-en.html), are prepared separately. The contents page "[Contents: Types of Pages](site-architecture-en.html)" lines up the ways of seeing, and readers can choose the one that suits what they want to know. Even when the way of seeing is changed, the site being read is the same.

### Composite: a contents page is also one page

When how this site is made is drawn as a UML class diagram, a contents page becomes "a kind of page" and, at the same time, "something that bundles pages" ("[Connecting This Site to UML](site-uml-en.html)"). Treating the part and the whole as the same kind of thing has the same form as the diagram of Composite.

This is why a contents page can be put inside a contents page. Inside the contents page "[Contents: Abilities](abilities-en.html)" is the contents page "[Contents: Cognitive Abilities](cognitive-abilities-en.html)". The search and the parts list of pages treat a contents page and a page with content alike, as one page.

Unlike the nesting of folders, one page can be on several contents pages.

### Bridge, and the pages on general terms

Pages on general terms, such as [What Are Psychological Defense Mechanisms?](defense-mechanisms.html) (in Japanese), are written with the view that the term is only a name, and that its content is in various theories. Placing the name and the content separately resembles Bridge, which separates the abstraction from the implementation.

Bridge connects one implementation when it runs. A page on a general term shows many theories side by side, and does not connect any one of them as the right answer. The Bridge in which all the roles are present is in "[The background pictures](#the-background-pictures-a-shared-skeleton-with-parts-swapped-in)" in ②.

### Prototype: copying the original figure and replacing the names

The figure in "[Reading as a game world model](site-game-world-en.html#reading-as-a-game-world-model)" was not drawn from scratch. The figure of the types of pages was copied, and only the names of the boxes were replaced with things like a world map and a strategy guide. The shapes and the numbers are those of the original figure, so by comparing the two one can see which name corresponds to which type.

## ② The writer uses them to write the programs of the site

<!--OPEN-->

This is about coding. What has the form of a pattern here is the parts of the programs. It has nothing to do with what is written on the pages. It is the use closest to the software design that the GoF book was looking at.

The programs divide into four by where they work.

<div><div class="tablefit ks-stack"><table><thead><tr><th>Where it works</th><th>What it does</th><th>Patterns that can be seen</th></tr></thead><tbody><tr><td>Screen and assembly</td><td>Makes pages from manuscripts, and makes the opened page work</td><td>Builder, Decorator, Proxy, Prototype, Singleton, Strategy, Mediator, Memento, Observer, Iterator, Command, Chain of Responsibility, Template Method, Factory Method, Abstract Factory, Bridge</td></tr><tr><td>Harness</td><td>The rules and tools for working with AI</td><td>Observer, Command, Facade, Adapter, Mediator, Template Method, Memento</td></tr><tr><td>Page marks</td><td>Hold, in a form machines can read, what kind of page it is and what it says</td><td>Interpreter, Visitor</td></tr><tr><td>What AI is given to read</td><td>Tells an AI that has come to read a page how to read it</td><td>Decorator</td></tr></tbody></table></div></div>

None of them was written by choosing a pattern from the start; the names are applied afterwards.

One representative of each place is looked at in turn. The other patterns of the screen and assembly are folded at the end of the chapter.

### Builder: assembling different pages by the same procedure

When a manuscript and a template are handed over for each page, the page is made by the same procedure. When the rules for the band at the top or for the contents are changed, fixing the side of the procedure and remaking the pages puts the change into every page alike.

### The harness: rules and tools for working with AI

This site is made together with an AI (Claude). So that the same cautions need not be said each time something is asked, rules and tools are built up around the AI's work. This combination is called the harness here.

**Working at turning points: Observer and Command**

The AI's work has turning points: starting, using a tool, finishing. The [settings](https://github.com/uminomae/project-design-theory/blob/main/.claude/settings.json) say what is to be run at which turning point. When a turning point comes, a signal is sent, and the registered tools run. This is Observer.

What is registered is the very command to be run. The side that sends the signal runs it without knowing what it does inside. This is the form of Command, which passes a request as an object.

**Checking in order: three gates**

Before changed content is recorded (commit), three gates look at it in order. They ask whether it is content that may be made public, whether pjdhiro's words have their source attached, and whether the check of public pages has been done. The gate where something is caught stops it there.

It looks similar to Chain of Responsibility, but the aim is different. Chain looks for one party who can take it. The three gates require that all of them be passed.

<details><summary>More — five others that can be seen in the harness (Facade, Adapter, Command, Mediator and Template Method, Memento)</summary>

**Calling one is enough: Facade**

There are some sixty checks. When the [single entry point for the checks](https://github.com/uminomae/project-design-theory/blob/main/scripts/check.sh) is called, all of them run, and at the end the names of those that failed are lined up. They can also be called directly, one by one.

**Putting different replies into the same form: Adapter**

The [tool](https://github.com/uminomae/project-design-theory/blob/main/scripts/find_source.py) that looks for papers asks eight search services. The form of the reply is different for each. There is a receiver for each one, and every reply is turned into the same form, "where it was found, where to go, whether it can be read for free", before being lined up.

**Keeping requests: Command**

When a review is asked of ChatGPT, the [request text](https://github.com/uminomae/project-design-theory/blob/main/scripts/ask-chatgpt.sh) is made into a numbered file and placed beside the reply. Which version was given to read, and what was asked, can be traced later.

**Dividing up the reading: Mediator and Template Method**

In the [review](https://github.com/uminomae/project-design-theory/blob/main/.claude/skills/weekly-review/SKILL.md) that sums up a week, several AIs read, each covering its own part. The readers do not talk with one another. The control tower gathers the reports, looks at the overlaps, and puts them together into one.

The readers are handed the same [document of rules](https://github.com/uminomae/project-design-theory/blob/main/.claude/skills/weekly-review/reviewer-common.md). How to read and the form of the report are fixed, and only the part covered is different. This is the form of Template Method, which fixes the skeleton of a procedure and leaves some of it to others.

**Going back to how it was before the start: Memento**

When a working branch is put back on top of a new version, it sometimes collides with other changes. When it collides, the [tool](https://github.com/uminomae/project-design-theory/blob/main/scripts/sync-develop.sh) goes back to how it was before the start, and tells which files collided.

</details>

### Page marks: adding ways of reading with Visitor

Every page carries marks for its type, who is responsible for the text, its state and so on. Pressing the small i beside the title shows some of them. The meaning of terms, and their connections with other terms, are also written in the manuscript as marks.

There are several tools that go around reading the marks: a tool that draws figures, a tool that turns the explanation of a figure into sentences, a tool that makes the parts list, and a tool that checks whether the rules are followed. Even when a new tool is added, the side of the pages does not need fixing. Adding operations without changing how the elements are made resembles Visitor.

The marks are divided according to this site's ways of seeing. [Knowledge types](site-knowledge-type-en.html) write the working of a page, [DITA](site-dita-en.html) writes the type of its content, and [UML](site-uml-en.html) writes the relations between concepts.

### What AI is given to read: layering a handover

This site is read not only by people but also by AI. In the assembly of a page, a fold called "Notes for LLMs" is layered onto the finished page. It holds cautions written for AI, so that the page is read without being mistaken. It is added without touching the text, so it is one case of Decorator.

### The other patterns of the screen and assembly

What is done where is in [the table of the list](#the-21-that-are-used). Here it is written how each one works.

<details><summary>More — where pages are assembled (Decorator, Interpreter)</summary>

### Decorator: layering onto the finished page, one by one

In the finishing of the assembly, functions that receive the finished page, add something and return it work one after another. The frame of the overview, the notes for LLMs, and the guide to the previous and next pages are layered in order. All of them have the form "receive a page, return a page", so they can be layered one after another.

### Interpreter: reading a one-line mark and turning it into a figure

The figures of the definition on "What Is …?" pages are not drawn by hand. When one line in a fixed way of writing, "this term has this property", is placed in the manuscript, the program reads it and turns it into a figure. When the text is fixed, the material of the figure can be fixed in the same place too.

</details>

<details><summary>More — what makes the screen work (nine, from Proxy to Chain of Responsibility)</summary>

### Proxy: going to fetch only when pressed

[How Words Are Misread by State of Mind](mind-state-words.html) (in Japanese) has many links that open a passage of another page in a small window. If all of them were loaded first, the page would become heavy. The other page is fetched only when its link is pressed. As long as the page with the link stays open, it is not fetched again for the second and later presses.

### Prototype: copying the original passage and making changes

In [How to Use the Current State Analysis Framework for Creation](creation-framework-use-en.html), the explanation of the five words can be read in a small window. The explanation is written in only one place, on another page. The small window copies that passage, takes off the numbers, and fixes where the links go before showing it. The original passage does not change.

### Singleton: making only one window, used by all

Pressing "Overview" in the corner of a link card opens the overview of the page it leads to in a small window. However many cards there are, there is one window. It is made when first pressed, and from the second time on the content of the same window is replaced. The links in the figure of [The Flow of Project Design](design-flow.html) (in Japanese) use this window too.

When another page is opened, the window is made again. It is only one within the page that is open.

### Strategy: swapping the way of drawing by the figure's name

Pages on mathematics, such as [What Is Euler's Formula?](euler-formula.html) (in Japanese), have figures that can be touched and moved. Only the name of the figure is written in the manuscript, and a lookup table finds the way of drawing from the name. All the ways of drawing work when called in the same way, so even when a new figure is added, the other figures do not need fixing.

### Mediator: gathering the opening and closing of windows into one handler

HOME has many windows: the overview, search, the way of proceeding, slides and others. If the windows exchanged things directly with one another, the other windows too would have to be fixed each time a window was added. So one handler is in charge of all the windows, and takes care of opening and closing them and of reading them again when the language is switched.

### Memento: going back to the window that was open before

When a window is opened on HOME, which window it is gets written into the address of the page (URL). When the browser's "Back" is pressed, the handler reads the address and brings back the window as it was then.

The original Memento makes what was kept invisible to others. Anyone can read the address, so it can also be handed to someone with that window still open.

### Observer: letting everyone know that the language has changed

On [the Kesson-Driven Thinking page](../ks/), Japanese and English can be switched on the spot. When they are switched, one signal is sent, and the parts that are listening to it change the text they take care of. The side that sends the signal does not know who is listening.

On HOME, the Mediator's handler receives the same switching all together. For the same trouble, two ways of solving are used.

### Iterator: going on to the next without returning to the shelf

Below a page that has been read to the end are "Previous" and "Next". Readers can follow the order without remembering which shelf they are on and at what place. The previous and next are taken out of the order of the shelf when the page is assembled.

### Chain of Responsibility: passing a pressed link to a handler that can take it

Among the in-page links of this site are ones that open in a small window and ones that move to the place. When a link is pressed, the handler of the small window looks first. If the link can be opened in a small window, that handler opens it and the matter ends there. If it cannot, the link passes to the handler that moves to the place.

The side that places the link does not need to care which handler takes it.

</details>

<details><summary>More — the background pictures (where four overlap)</summary>

### The background pictures: a shared skeleton, with parts swapped in

In the background of [the exploration of creation](../cs/) (in Japanese), pictures of stars and flows are moving. There are several pictures, and two of them are made from the same skeleton. Four patterns overlap here.

<div><div class="tablefit ks-stack"><table><thead><tr><th>What is done</th><th>Pattern of the same form</th></tr></thead><tbody><tr><td>The order of making a scene, placing stars and adding a flow is shared. The steps inside are swapped for each picture</td><td>Template Method</td></tr><tr><td>It only asks "make the picture of the flow", and the side of each picture decides what to make</td><td>Factory Method</td></tr><tr><td>The functions that make the stars, the points and the flow are passed as a set for each picture. Within a set, the look matches</td><td>Abstract Factory</td></tr><tr><td>How the pictures are used (as a large background, or <a href="../cs/reader/wave-vortex.html">embedded in a page</a> (in Japanese)) and the pictures can be changed separately</td><td>Bridge</td></tr></tbody></table></div></div>

In the book by the four, the form of leaving a step to others by using class inheritance appears often. Here it is left to others by passing functions.

</details>

## ③ The reader reads the theory and how-to as patterns

<!--OPEN-->

<a id="sdp-own"></a>What is looked at here is not how pages are made, but the theory and the how-to written on the pages. This site has pages that find what comes up again and again, give it a name and write it out.

The explanation of the GoF 23 themselves is in "[What Is a Design Pattern?](design-patterns-en.html)". What the pages of this chapter write about is not the design of software, but what comes up again and again in the mind, in creation, and in organizations and projects.

### Pages that give names and write things out

Gamma and three co-authors saw people who are good at design as relying on a large amount of experience (<a href="https://web.archive.org/web/2015/http://www.cs.duke.edu/courses/fall00/cps108/readings/patterns-orig.pdf">paper of 1993</a>, p.1). If experience is placed in a form that has a name, the next person does not have to find the same thing again from the beginning. The following pages look as if they were trying to do the same.

<div><div class="tablefit ks-stack"><table><thead><tr><th>Page</th><th>What comes up again and again</th><th>Name it has</th><th>Compared with a pattern</th></tr></thead><tbody><tr><td><a href="project-pattern-adapter-en.html">A Design Pattern for Projects: Adapter</a></td><td>People or knowledge with different words or ways of seeing do not connect as they are</td><td>Adapter. A GoF name</td><td>Writes the situation and the steps side by side with examples. It is not a software part; people carry it out</td></tr><tr><td><a href="project-pattern-facade.html">A Design Pattern for Projects: Facade</a> (in Japanese)</td><td>The inside is complicated, and people new to it do not know where to start looking</td><td>Facade. A GoF name</td><td>The same as Adapter. What becomes the entrance is a table of contents that lines up a few words</td></tr><tr><td><a href="creation-framework-en.html">Current State Analysis Framework for Creation</a></td><td>The movement in which things come into being. A sense that pjdhiro has used for 25 years, put into words</td><td>Field, wave, edge, vortex, bundle</td><td>These are words for seeing what is happening where; the way of solving is taken care of by <a href="creation-framework-use-en.html">the how-to page</a></td></tr><tr><td><a href="shape-of-debt-en.html">What Is the Shape of Debt?</a></td><td>A gap that was put off builds up, and comes to the surface in a situation where pressure is put on it</td><td>The shape of debt</td><td>Writes the situation, the course and how to pay back side by side with examples. The center is the shape of the problem, and how to pay back is short</td></tr><tr><td><a href="defense-mechanisms.html">What Are Psychological Defense Mechanisms?</a> (in Japanese)</td><td>Movements by which the mind protects itself from anxiety and pain</td><td>Projection, repression and so on. Names given by research in psychology</td><td>Many are unconscious movements, not ways of solving that one chooses and uses</td></tr><tr><td><a href="psyche-effectuation-en.html">The Fine-Grained Knowledge It Takes to Put Effectuation into Practice</a></td><td>How to start a business in a situation where what lies ahead cannot be read</td><td>Five principles, such as bird in hand. Names from an outside theory</td><td>What this site adds is the questions for when the principles are used, and where the knowledge is</td></tr><tr><td><a href="information-processing-patterns-en.html">Design Patterns of Information Processing</a></td><td>Ways of receiving, changing and passing on information</td><td>Receiving and decoding, changing, choosing and so on</td><td>A page under construction, on which only the names have been lined up first</td></tr></tbody></table></div></div>

Some of the names were given on this site, and some are borrowed from outside theories. The ones written as design patterns from the start are the top two and the last one.

What went into the list of the four was what had actually been used and had worked (<a href="https://web.archive.org/web/2015/http://www.cs.duke.edu/courses/fall00/cps108/readings/patterns-orig.pdf">paper of 1993</a>, p.2). Whether the names on the pages above are useful in other people's situations too is still being checked, page by page.

### Facade: looking over a complicated activity with four words

"[The Flow of Project Design](design-flow.html)" (in Japanese) makes one figure in which what is happening at the same time in a project can be looked over with four words: analyze the current state, conceive, design, execute. Without knowing everything inside, readers can begin with these four words to see where their own project is now.

The steps for making such an entrance in a project are in "[A Design Pattern for Projects: Facade](project-pattern-facade.html)" (in Japanese).

### Adapter: connecting a borrowed structure to one's own question

"[Thinking About Structural Similarity from the Fundamental Theorem of Algebra](fundamental-theorem-of-algebra-analogy-en.html#provisionally-applying-the-characters-of-the-formula)" is a page that borrows a structure from mathematics and thinks about a question that is hard to think about with only the words at hand. Placing a table of correspondence in between is what corresponds to Adapter. Unlike the Adapter of a program, the answer that comes out is conjecture until it is checked.

The steps for making a table of correspondence in a project are in "[A Design Pattern for Projects: Adapter](project-pattern-adapter-en.html)".

### State: writing the person and the present state separately

<a id="sdp-state"></a>The same person sometimes responds to the same thing, yesterday and today, as if they were a different person. "[What Is the Fear-and-Grip State Transition Model?](state-loop-en.html)" (under construction) does not put that change down to personality. It borrows the way of writing of State and writes the "person", who does not change easily, separately from the "present state", which is swapped.

Material for a university course explains the aim of State as making it possible to change the behavior when the state inside changes. From outside, it looks as if the thing had changed into another kind of thing. The example given is a network connection: the response to the same "open" and "close" differs depending on whether it is connected or closed (<a href="https://cmu-17-214.github.io/s2022/slides/20220419-design-patterns-tour.pdf">material from Carnegie Mellon University</a>, slides 95 and 97).

Material from another university gives three benefits: it stays easy to modify, long conditional branches decrease, and the way states shift becomes visible (<a href="https://www.cs.up.ac.za/cs/lmarshall/TDP/2014/Notes/L10_State.pdf">material from the University of Pretoria</a>, p. 4).

For movements of the mind, the "present state", which is swapped, is placed inside the "person", who does not change easily. When the question "Will he be in time?" reaches Melos in *Run, Melos!*, he answers in one way while he is as usual, and in another way while he is protecting. The person is the same; the state inside is swapped. The [figure](site-design-patterns.html#sdp-state) is on the Japanese page (in Japanese).

The words of software are read as follows.

<div><div class="tablefit ks-stack"><table><thead><tr><th>State in software</th><th>In movements of the mind</th></tr></thead><tbody>
<tr><td>The owner and the state are written separately</td><td>The person and the present state are written separately</td></tr>
<tr><td>It responds to the same call in a different way for each state</td><td>The person responds to the same question or event in a different way in each state</td></tr>
<tr><td>It looks as if it had changed into another kind of thing</td><td>It looks as if they were a different person</td></tr>
<tr><td>The way of moving to the next state is written explicitly</td><td>What changed for it to shift is written. Places that are not known are left empty</td></tr>
<tr><td>There is one state at any given time</td><td>One may be between two states. Write which of the two the person is closer to</td></tr>
<tr><td>What shifts it is the program that was written</td><td>Even if the person decides, and even if the people around give an order, it does not shift accordingly. It may come about when the conditions around the person, or of the body, have changed</td></tr>
</tbody></table></div></div>

The last row is where the two differ most. A program shifts as decided. The mind sometimes does not shift even when the conditions are met. In software, either the owner or the state may decide the next state (<a href="https://www.cs.up.ac.za/cs/lmarshall/TDP/2014/Notes/L10_State.pdf">material from the University of Pretoria</a>, pp. 5–6). For the mind, it cannot be placed wholly on either side; here it is taken to arise between the person and the environment.

Strategy, whose shape is very similar, swaps ways of doing something that reach the same aim (<a href="https://www.cs.up.ac.za/cs/lmarshall/TDP/2014/Notes/L10_State.pdf">material from the University of Pretoria</a>, p. 7). In State, one state shifts to the next (<a href="https://cmu-17-214.github.io/s2022/slides/20220419-design-patterns-tour.pdf">material from Carnegie Mellon University</a>, slide 96). Strategy fits when the talk is about choosing a way of doing something, and State fits when the way of responding has come to change.

The steps for drawing the figure oneself are in "[Six steps for drawing the movement of the mind](psyche-asis-loop-en.html#pal-draw)" (under construction), and examples applied to stories are in "[Following the changes of the mind in two stories](state-loop-cases.html)" (in Japanese, under construction).

### Strategy: reading several ways of doing something for the same purpose

Some how-to pages show, within a chapter, an alternative way of doing something. In the matching chapter of [People Side of Current State Analysis: Five Views of the Mind](psyche-asis-en.html), the way that uses the Enneagram and, as a simpler version, the way that looks at stages of development are lined up. Readers can choose the one that suits the material they have.

### Template Method: applying the same questions in the same order

On [the page that connects four ways of seeing from fear](fear-stages-personality-en.html#putting-the-same-three-questions-to-the-four-views-from-the-side-of-fear), three questions, what is feared, how it is protected against, and what can be seen when the protection is heavy, are applied to four ways of seeing in the same order. The order of the questions is fixed, and the answers differ for each way of seeing. Readers can apply the questions to other ways of seeing too, in the same order.

### Command: making a request into text and taking it home

[The Breadth-of-View Screener](stages-screener-en.html#reproduce-it-with-claude) has text to paste into Claude. How to put the questions and the rules for scoring are gathered in one text. Readers can take it home and hand it to Claude whenever they like.

### Where the content of the theory looks similar to the 23 patterns

The five stages of creation have forms that resemble the GoF patterns. There are only places that resemble them; they were not made by using patterns.

**State, and the five stages of creation**

The [Current State Analysis Framework for Creation](creation-framework-en.html) looks at things with five words: field, wave, edge, vortex and bundle. That the question to ask changes depending on which word fits what is seen resembles State, in which behavior changes depending on the state.

In State, however, there is one state at any given time. The five stages look both as if they went step by step and as if they were happening at the same time. What a diagram of State can draw is only the side that looks as if it went step by step.

**Composite, and the nesting of scales**

On this site, the five stages are seen as happening in a nested way. Within something that takes a long time there are five stages that take a shorter time, and both can be seen with the same words.

The range looked at in one go, however, is decided as one. This is because, if one looks without deciding the range, a vortex of a long time and a wave of a short time get mixed in one picture.

## What does not fit

<!--OPEN-->

- **Any of the names will correspond to something if one looks.** Among the 23, there was none without a single similar place. Corresponding is a separate matter from being useful. Gamma, one of the authors, gives trying to use all 23 as a poor way of using them, in an <a href="https://www.artima.com/articles/how-to-use-design-patterns">article of 2005</a>.
- **There are also places where it was decided not to apply one.** In [The Flow of Project Design](design-flow.html) (in Japanese), Strategy is not applied to the driving source. This is because it would come to look like something to be chosen and swapped. The names are given not to the whole site but to single places, one by one.
- **They are smaller than the original form.** The four showed patterns in a form that combines classes. Many of the programs of this site are written with functions and lookup tables, and do the same work in less. In a <a href="https://norvig.com/design-patterns/design-patterns.pdf">talk of 1996</a>, Norvig showed that 16 of the 23, for at least some of their uses, take a simpler form in Lisp or Dylan than in C++.
- **Collecting names does not show what the whole looks like.** Alexander, the architect whose thinking was the origin of the idea of patterns, asked in a <a href="https://www.patternlanguage.com/archive/ieee.html">talk of 1996</a> whether anyone had checked that a particular system of software patterns, taken as a system, generates a coherent program. The list on this page does not answer this question either.

## Standards for judging

What was counted as "used" is what corresponds to either of the following.

- It is given the pattern's name in the design.
- It has not been given the name, but it can be confirmed in a public page or program that it does what the pattern aims to do.

The places in ③ where the content of the theory looks similar are not counted as "used".

## About this page

The turning points of the harness are a mechanism that the AI tool (Claude Code) has, and what this site wrote is the content registered there. The judgment of which pattern corresponds is Claude's, except for the two that are named in the design. The aims of the patterns were checked against the list in the appendix of the <a href="https://web.archive.org/web/2015/http://www.cs.duke.edu/courses/fall00/cps108/readings/patterns-orig.pdf">paper of 1993</a> by the four, and against <a href="https://cmu-17-214.github.io/s2022/slides/20220419-design-patterns-tour.pdf">course material</a> of Carnegie Mellon University. The benefits of State, and how it differs from Strategy, were also checked against <a href="https://www.cs.up.ac.za/cs/lmarshall/TDP/2014/Notes/L10_State.pdf">course material</a> of the University of Pretoria (Marshall and Pieterse, 2014). The bibliography is in the sources of "[What Is a Design Pattern?](design-patterns-en.html)". Claude is responsible for the text.
