---
title: "What Is the C4 Model?"
status: English edition of READER-c4-model.md, translated by Claude (2026-12-29, brought up to date on 2027-01-01) from the Japanese version last updated on 2026-12-31. The version it was translated from is recorded in docs/en-editions/translated-from.tsv. The UML marks and the figure drawn from them stay on the Japanese page only. Links to pages without an English edition go to the Japanese page with "(in Japanese)". When the Japanese page changes, change this page in the same piece of work.
date: 2026-12-29
---

# What Is the C4 Model?

<div class="reader-lead glow-card" id="c4m-gist"><span class="reader-lead__label">In short</span>
<p>On this page Claude, at pjdhiro's request, has looked into the original source and explains the C4 model, a method made by Simon Brown for turning the design of software into diagrams.</p>
<p>Question: what does the C4 model draw, and what kind of method is it?</p>
<p>Answer for now: it is a method that divides how software is built into levels of different detail, and draws a diagram at each level that is useful.</p>
<p>Outline: the page first sets down a provisional definition, then looks at how it has been described, the history of the term, why it was needed and what is hidden in its shadow, and goes on to the five stages, what it draws within this site, and the stages of development.</p>
</div>

The diagrams that apply it to this site are on the following page.

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="site-c4-en.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">Connecting This Site to the C4 Model</span><span class="reader-linkcard__sub">This site, seen as software that is loaded into an LLM agent and used there, drawn with the diagrams of the C4 model.</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/site-c4-en.html</span></span>
</a>
</div>

<p class="reader-summary__title">Overview</p>

<p class="reader-lead"><span class="reader-lead__label">Question</span>What does the C4 model draw, and what kind of method is it?</p>

<div class="reader-lead"><span class="reader-lead__label">Current answer</span>
<p>It is a method, made by Simon Brown, for turning the design (architecture) of software into diagrams. It divides how the software is built into the levels software system, container, component and code, and draws a diagram at each level. Not every level has to be drawn, only those that are useful. It does not call for a fixed notation, and recommends, among other things, giving each diagram a title and a key.</p>
</div>

<details><summary>Key points — definition, this page's viewpoint, conditions where it works</summary>

🚧 Under construction

</details>

## How can the C4 model be provisionally defined?

<!--OPEN-->

<div><p>This page provisionally defines the C4 model as a method that divides how software is built into the levels software system, container, component and code, and draws it with a diagram at each level that is useful. This is a shortened form of the introduction on the official site and of the table of parts.</p></div>

## How has the C4 model been described?

<!--OPEN-->

<div><p>The official site (c4model.com) is written by the person who made the model (<a href="https://c4model.com/">c4model.com</a>). Its top page introduces the C4 model as follows.</p><blockquote>"The C4 model is an easy to learn, developer friendly approach to software architecture diagramming" (<a href="https://c4model.com/">c4model.com</a>)</blockquote><p>It is introduced as a way of drawing diagrams of software design that is easy to learn and suited to developers.</p><p>🚧 How it is described outside the official site is under construction</p></div>

## Where did the term C4 model come from?

<!--OPEN-->

<div><p>The C4 model was made by Simon Brown, a software architect (<a href="https://c4model.com/faq">/faq</a>). The name C4 comes from the four diagrams at its center: (system) context, containers, components and code (<a href="https://c4model.com/diagrams">/diagrams</a>).</p><p>The questions and answers page of the official site says that an exact date is hard to settle, and then writes that its roots go back to around 2006–2009 and that the name C4 was first used at the beginning of 2011. The fourth type of diagram was at first called classes, and was renamed code in 2015–2016 (<a href="https://c4model.com/faq">/faq</a>).</p></div>

## Why was the term C4 model needed?

<!--OPEN-->

<div><p>The C4 model was made to help software development teams describe and communicate their design (<a href="https://c4model.com/introduction">/introduction</a>).</p><p>The introduction page of the official site gives problems that are common in the diagrams developers draw. For example, the notation (color coding and shapes) is not explained, or levels of abstraction are mixed. The aim of the C4 model, it writes, is to raise the level of maturity of design diagrams. It puts the way of doing so as making "maps of your code" at different levels of detail (<a href="https://c4model.com/introduction">/introduction</a>).</p></div>

## Fine points hidden in the shadow of the C4 model

<!--OPEN-->

<div><p>The C4 model assumes the following parts.</p><div class="tablefit ks-stack"><table><tr><th>Part</th><th>What it is</th><th>Source</th></tr><tr><td>Abstractions in levels</td><td>software system → container → component → code. People (person) use the software system</td><td><a href="https://c4model.com/abstractions">/abstractions</a></td></tr><tr><td>Diagrams in levels</td><td>Four diagrams matched to the four levels. The name C4 comes from context, containers, components and code (see “Kinds of diagrams, and what is recommended” below)</td><td><a href="https://c4model.com/diagrams">/diagrams</a></td></tr><tr><td>Supporting diagrams</td><td>Three: system landscape, dynamic and deployment (see “Kinds of diagrams, and what is recommended” below)</td><td><a href="https://c4model.com/diagrams">/diagrams</a></td></tr><tr><td>Independent of notation</td><td>It does not call for a fixed notation (see “The thinking on extension” below)</td><td><a href="https://c4model.com/diagrams/notation">/diagrams/notation</a></td></tr><tr><td>Abstractions come first</td><td>The official site calls the C4 model an “abstraction-first” way of drawing diagrams</td><td><a href="https://c4model.com/abstractions">/abstractions</a></td></tr></table></div><p>The definitions of each level, the kinds of diagrams, and the ways of extending that the official site describes are placed below. In the Japanese original, the translations are by Claude.</p></div>

### Definitions of each level

<div><p>The official site gives a definition for each abstraction. There are four levels: software system, container, component and code. A person is not a level, but is on the side that uses the system. In the Japanese original, "In brief" in the table below is Claude's translation and summary.</p><div class="tablefit ks-stack"><table><tr><th>Abstraction</th><th>Definition (original text)</th><th>In brief</th></tr><tr><td><code>person (the people who use it)</code></td><td>&quot;And people (actors, roles, personas, named individuals, etc) use the software systems that we build.&quot; (<a href="https://c4model.com/abstractions">/abstractions</a>)</td><td>Not a level, but the side that uses the system being built. Includes roles, personas and named people</td></tr><tr><td><code>software system</code></td><td>&quot;A software system is the highest level of abstraction and describes something that delivers value to its users&quot; (<a href="https://c4model.com/abstractions/software-system">/abstractions/software-system</a>)</td><td>The highest level. Something that delivers value to its users, whether or not they are human. In one way of looking at it, something that a single development team builds, owns and is responsible for</td></tr><tr><td><code>container</code></td><td>&quot;A container is something that needs to be running in order for the overall software system to work.&quot; (<a href="https://c4model.com/abstractions/container">/abstractions/container</a>) / &quot;In C4, a container is an application or a data store.&quot; (<a href="https://c4model.com/diagrams/container">/diagrams/container</a>)</td><td>An application or a data store that needs to be running for the system to work. It does not mean Docker (<a href="https://c4model.com/abstractions/container">/abstractions/container</a>)</td></tr><tr><td><code>component</code></td><td>&quot;a component is a grouping of related functionality encapsulated behind a well-defined interface.&quot; (<a href="https://c4model.com/abstractions/component">/abstractions/component</a>)</td><td>Related functions gathered behind a clear interface. Components cannot be deployed separately; the unit of deployment is the container</td></tr><tr><td><code>code</code></td><td>&quot;components are made up of one or more code elements constructed with the basic building blocks of the programming language that you’re using - classes, interfaces, enums, functions, objects, etc.&quot; (<a href="https://c4model.com/abstractions/code">/abstractions/code</a>)</td><td>The basic parts of a programming language that make up a component</td></tr></table></div><p>The definition of person was taken from one sentence on the abstractions page (/abstractions).</p></div>

### Kinds of diagrams, and what is recommended

<div><p>For the four central diagrams and the three supporting diagrams, the official site writes the scope, what is drawn, the audience, and whether the diagram is recommended for every team. In the Japanese original, the table is Claude's translation and summary.</p><div class="tablefit cols-5 ks-stack"><table><tr><th>Diagram</th><th>Scope</th><th>What is drawn</th><th>Audience</th><th>What C4 recommends</th></tr><tr><td>system context</td><td>One system</td><td>The system is a box in the middle, surrounded by the people who use it and the systems it connects to</td><td>Everyone, technical or not</td><td>Recommended</td></tr><tr><td>container</td><td>One system</td><td>Zooms in past the boundary of the system and draws the containers inside</td><td>Technical people</td><td>Recommended</td></tr><tr><td>component</td><td>One container</td><td>Draws the components inside the container</td><td>Architects and developers</td><td>Only when it is useful</td></tr><tr><td>code</td><td>One component</td><td>How the component is built in code</td><td>Architects and developers</td><td>Not recommended, except for the most important or complex components (tools can generate it)</td></tr><tr><td>system landscape</td><td>An organization, for example</td><td>The systems within the organization and the people who use them</td><td>Everyone</td><td>Recommended, especially for large organizations</td></tr><tr><td>dynamic</td><td>One feature or flow</td><td>The exchanges that take place while the software is running</td><td>Everyone</td><td>Not recommended. To be used sparingly, only for showing complicated exchanges or patterns that stand out or repeat</td></tr><tr><td>deployment</td><td>One deployment environment</td><td>On which deployment target the instances of systems and containers run</td><td>Technical people</td><td>Recommended</td></tr></table></div><p>Sources: <a href="https://c4model.com/diagrams">/diagrams</a> and the page of each diagram (<a href="https://c4model.com/diagrams/system-context">system-context</a>, <a href="https://c4model.com/diagrams/container">container</a>, <a href="https://c4model.com/diagrams/component">component</a>, <a href="https://c4model.com/diagrams/code">code</a>, <a href="https://c4model.com/diagrams/system-landscape">system-landscape</a>, <a href="https://c4model.com/diagrams/dynamic">dynamic</a>, <a href="https://c4model.com/diagrams/deployment">deployment</a>). C4 writes that, for most teams, the system context and container diagrams are enough (original text: "the system context and container diagrams are sufficient for most software development teams.", <a href="https://c4model.com/diagrams">/diagrams</a>).</p></div>

### The thinking on extension

<div><p>In the official pages that were read (the sources cited below), no fixed mechanism for extension, such as the profiles of UML, was found. What those pages write is the following four points.</p><ul><li>The words for the levels may be changed, as long as everyone clearly understands them: "Feel free to modify the terminology that you use to describe software architecture at different levels of abstraction. Just make sure that everybody explicitly understands it." (<a href="https://c4model.com/abstractions/faq">/abstractions/faq</a>)</li><li>If it is really needed, a level may be added. But it is to be treated as an advanced move, and unless the added level is defined exactly, imprecise words lead one back to diagrams with ad hoc levels (<a href="https://c4model.com/abstractions/faq">/abstractions/faq</a>).</li><li>What C4 draws is the static structure that makes up a system. Other aspects are supplemented with UML, ER diagrams and so on (<a href="https://c4model.com/faq">/faq</a>). It also writes that something like UML may be better for documenting a library or a framework.</li><li>The notation is not fixed. Colors can be chosen freely too. But every diagram should have a key, and the type of each element should be stated (<a href="https://c4model.com/diagrams/notation">/diagrams/notation</a>).</li></ul><p>In the Japanese original, the translations are by Claude.</p></div>

## Applied to the five stages of creation

<!--OPEN-->

🚧 Under construction. <a id="c4-five"></a>How the C4 model came about cannot be written yet. It can be read up to the point where the whole seen from afar and the contents seen from close by face each other, but what rises from there cannot be said from the statements on the official site.

## What does the C4 model draw within this site?

<!--OPEN-->

<div><p>This site sees the whole repo as software that is installed into and used on a machine called an LLM agent, and draws it with the diagrams of the C4 model. In this reading, the code is already written in natural language, and when readers load the repo into their own LLM, that corresponds to installation. What is drawn is where the files are, what they go into and where they run; the content of the theory is not drawn. The whole of this reading, the five diagrams, and the application to each page are in "<a href="site-c4-en.html">Connecting This Site to the C4 Model</a>".</p></div>

## How to do it

<!--OPEN-->

- **Draw diagrams**: choose the levels that are useful, and draw a diagram for each.

What to do in what order is 🚧 under construction.

## How might it be received, depending on the stage of development?

<!--OPEN-->

It can be inferred that the term C4 model may be received in different directions depending on the stage of development of the mind. The same phrase, "Show it to me with the C4 model", can sound like a demand to show what is inside, like a rule that all four diagrams must be there, or like an invitation to move closer and farther to suit the other person. The table below pairs, stage by stage, the statements of the original source with an inference from them.

<!--WORD-TABLE:c4-model-en-->

## Held questions

<!--OPEN-->

🚧 Under construction

## About this page

<div><p>The name, the purpose for which it was made and the parts were checked by opening the text of six pages of the official site c4model.com (top, questions and answers, introduction, abstractions, diagrams, notation) (2026-12-17). The definitions of each level, the kinds of diagrams and the thinking on extension were moved from the page that applies the model, "Connecting This Site to the C4 Model", and were checked again by opening the abstraction page for each level, the page for each diagram, and the questions and answers page on abstractions (2026-12-18). In the Japanese original, the translations are by Claude. Claude is responsible for the text.</p></div>

## Sources

<div><ul><li>Simon Brown. C4 model (official site). <a href="https://c4model.com/">https://c4model.com/</a> (top), <a href="https://c4model.com/faq">/faq</a>, <a href="https://c4model.com/introduction">/introduction</a>, <a href="https://c4model.com/abstractions">/abstractions</a>, <a href="https://c4model.com/diagrams">/diagrams</a>, <a href="https://c4model.com/diagrams/notation">/diagrams/notation</a> (read on 2026-12-17). The pages for each level: <a href="https://c4model.com/abstractions/software-system">/abstractions/software-system</a>, <a href="https://c4model.com/abstractions/container">/abstractions/container</a>, <a href="https://c4model.com/abstractions/component">/abstractions/component</a>, <a href="https://c4model.com/abstractions/code">/abstractions/code</a>, <a href="https://c4model.com/abstractions/faq">/abstractions/faq</a>; the pages for each diagram: <a href="https://c4model.com/diagrams/system-context">system-context</a>, <a href="https://c4model.com/diagrams/container">container</a>, <a href="https://c4model.com/diagrams/component">component</a>, <a href="https://c4model.com/diagrams/code">code</a>, <a href="https://c4model.com/diagrams/system-landscape">system-landscape</a>, <a href="https://c4model.com/diagrams/dynamic">dynamic</a>, <a href="https://c4model.com/diagrams/deployment">deployment</a> (read on 2026-12-18)</li></ul></div>
