---
title: "What Is UML?"
status: English edition of READER-uml.md, translated by Claude (2026-12-29, brought up to date on 2027-01-01) from the Japanese version last updated on 2026-12-31. The version it was translated from is recorded in docs/en-editions/translated-from.tsv. The UML marks and the figure drawn from them stay on the Japanese page only. Links to pages without an English edition go to the Japanese page with "(in Japanese)". When the Japanese page changes, change this page in the same piece of work.
date: 2026-12-29
---

# What Is UML?

<div class="reader-lead glow-card" id="uml-gist"><span class="reader-lead__label">In short</span>
<p>On this page Claude, at pjdhiro's request, has looked into the specification and explains UML, a language for drawing systems as diagrams, whose specification is issued by OMG.</p>
<p>Question: what kind of language is UML, and what does it set down?</p>
<p>Answer for now: it is a language for drawing systems as models. It sets down a set of terms and symbols, what they mean and how they are drawn.</p>
<p>Outline: the page first sets down a provisional definition, then looks at how it has been described, the history of the term, why it was needed and what is hidden in its shadow, and goes on to the five stages of creation, what it shows within this site, and how it might be received at different stages of development.</p>
</div>

The result of applying the elements and marks of UML to this site is on the following page.

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="site-uml-en.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">Connecting This Site to UML</span><span class="reader-linkcard__sub">The result of reading this site as a model of the concepts of the theory, and applying the elements and standard marks of UML 2.5.1 to its public pages.</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/site-uml-en.html</span></span>
</a>
</div>

<p class="reader-summary__title">Overview</p>

<p class="reader-lead"><span class="reader-lead__label">Question</span>What kind of language is UML, and what does it set down?</p>

<div class="reader-lead"><span class="reader-lead__label">Current answer</span>
<p>Short for Unified Modeling Language, it is a language for drawing systems as models, whose specification is issued by OMG (Object Management Group).</p>
<p>The specification sets down this language in three parts: the terms used in a model and how they are combined (abstract syntax), the meaning of each term (semantics), and the symbols that people read and how diagrams are drawn (notation). Its purpose is to provide system architects, software engineers and developers with tools for analyzing, designing and implementing software systems, and for modeling business and similar processes.</p>
</div>

<details><summary>Key points — definition, this page's viewpoint, conditions where it works</summary>

🚧 Under construction

</details>

## How can UML be provisionally defined?

<!--OPEN-->

<div><p>This site provisionally defines UML as a common language that sets down terms, meanings and symbols for drawing systems as models. This site borrows three things from it: the elements of class diagrams, to draw the concepts of Project Design Theory; the elements for drawing how the site is put together (its files and how it is used); and the standard marks (labels called stereotypes, which make the meaning of an element finer).</p></div>

## How has UML been described?

<!--OPEN-->

🚧 Under construction

## Where did the term UML come from?

<!--OPEN-->

<div><p>UML is short for Unified Modeling Language. The specification is issued by OMG (Object Management Group), and what this site borrows is version 2.5.1 (<a href="https://www.omg.org/spec/UML/2.5.1/About-UML">OMG's page on UML 2.5.1</a>).</p><p>According to the beginning of the specification, the initial versions (UML 1) came out of three object-oriented methods (Booch, OMT and OOSE): <span>"The initial versions of UML (UML 1) originated with three leading object-oriented methods (Booch, OMT, and OOSE)"</span> (<a href="https://www.omg.org/spec/UML/2.5.1/PDF">§1 (p.1)</a>). In version 2, the definitions of the abstract syntax and the meaning were made more precise, the language was divided into parts, and it became possible to draw large systems (<a href="https://www.omg.org/spec/UML/2.5.1/PDF">§1 (p.1)</a>).</p><p>In version 2.5, the specification was largely rewritten to make it easier to read, the foundation part that had until then been a separate document (UML Infrastructure) was removed, and the specification became a single document. The metamodel itself remains as it was in version 2.4.1, with some exceptions (<a href="https://www.omg.org/spec/UML/2.5.1/PDF">§6.1 (p.11)</a>).</p></div>

## Why was the term UML needed?

<!--OPEN-->

<div><p>The specification gives, as one of the main purposes of UML, making it possible to exchange models between tools that draw diagrams. The reason is that exchanging the content of models between tools in a meaningful way requires an agreement on meaning and syntax: <span>"to enable meaningful exchange of model information between tools, agreement on semantics and syntax is required."</span> (<a href="https://www.omg.org/spec/UML/2.5.1/PDF">§1 (p.1)</a>)</p><p>Taken together with the fact that UML 1 came out of three methods, it may be that a setting in which each method had its own terms and symbols called for a single agreement. The specification does not write about the history before that.</p></div>

## Fine points hidden in the shadow of UML

<!--OPEN-->

<div><p>The UML specification is made up of the following parts.</p><div class="tablefit ks-stack"><table><tr><th>Part</th><th>What it is</th><th>Source</th></tr><tr><td>Abstract syntax (metamodel)</td><td>The terms (modeling concepts) of UML, and their attributes, relationships and rules of combination. It is set down formally by a metamodel based on MOF. UML defines itself by using a part of itself</td><td><a href="https://www.omg.org/spec/UML/2.5.1/PDF">§1 (p.1), §6.2 (p.12)</a></td></tr><tr><td>Meaning (semantics)</td><td>An explanation, independent of technology, of how each term is to be realized by computers</td><td><a href="https://www.omg.org/spec/UML/2.5.1/PDF">§1 (p.1)</a></td></tr><tr><td>Notation</td><td>The symbols that people read, and the rules for combining them to draw different kinds of diagrams for each aspect of a system</td><td><a href="https://www.omg.org/spec/UML/2.5.1/PDF">§1 (p.1)</a></td></tr><tr><td>Three categories of model elements</td><td>Classifier, Event and Behavior. Categories for making statements about the individual things within the system being drawn</td><td><a href="https://www.omg.org/spec/UML/2.5.1/PDF">§6.3.1 (p.12)</a></td></tr><tr><td>Profile</td><td>A mechanism for adding limited extensions to the original metamodel, to fit it to a particular environment or domain</td><td><a href="https://www.omg.org/spec/UML/2.5.1/PDF">§12.4.7.1 (p.278)</a></td></tr><tr><td>Standard marks (Standard Profile)</td><td>A set of marks (stereotypes) that the specification has set down beforehand. For example, the marks put on files (Artifact) include «Document», <wbr>«Executable», <wbr>«File», <wbr>«Library», <wbr>«Script» and <wbr>«Source»</td><td><a href="https://www.omg.org/spec/UML/20161101/StandardProfile.xmi">StandardProfile.xmi</a>, <a href="https://www.omg.org/spec/UML/2.5.1/PDF">§22.3, Table 22.1 (pp.680–682)</a></td></tr><tr><td>Five types of conformance</td><td>Five ways of looking at whether a tool conforms to the specification: abstract syntax, concrete syntax, model interchange, diagram interchange, and semantics</td><td><a href="https://www.omg.org/spec/UML/2.5.1/PDF">§2 (p.3)</a></td></tr></table></div><p>The definitions of each element, and the ways of extending and the standard marks that the specification describes, are placed below.</p></div>

### Definitions of each element

<div><p>These are the UML elements often used when drawing how a site is put together. The defining sentences were taken from the description of each element in the machine-readable source of the specification (UML.xmi). The same sentences are also in the text of the PDF.</p><div class="tablefit ks-stack"><table><tr><th>Element</th><th>Definition (original text)</th><th>In brief</th></tr><tr><td><code>Artifact</code></td><td>An artifact is the specification of a physical piece of information that is used or produced by a software development process, or by deployment and operation of a system. Examples of artifacts include model files, source files, scripts, and binary executable files… (<a href="https://www.omg.org/spec/UML/20161101/UML.xmi">UML.xmi</a>)</td><td>A physical piece of information used or produced in the process of making something or while running it. Files, for example</td></tr><tr><td><code>Manifestation</code></td><td>A manifestation is the concrete physical rendering of one or more model elements by an artifact. (<a href="https://www.omg.org/spec/UML/20161101/UML.xmi">UML.xmi</a>)</td><td>An element of a model (a thing in the design) made concrete as a file</td></tr><tr><td><code>Deployment</code></td><td>A deployment is the allocation of an artifact or artifact instance to a deployment target. (<a href="https://www.omg.org/spec/UML/20161101/UML.xmi">UML.xmi</a>)</td><td>Assigning a file to the place where it is put</td></tr><tr><td><code>Node</code></td><td>A Node is computational resource upon which artifacts may be deployed for execution. (<a href="https://www.omg.org/spec/UML/20161101/UML.xmi">UML.xmi</a>)</td><td>A computing resource on which files are placed and run</td></tr><tr><td><code>UseCase</code></td><td>A UseCase specifies a set of actions performed by its subjects, which yields an observable result that is of value for one or more Actors or other stakeholders of each subject. (<a href="https://www.omg.org/spec/UML/20161101/UML.xmi">UML.xmi</a>)</td><td>A series of actions the system performs that gives a visible result of value to the people who use it</td></tr><tr><td><code>Actor</code></td><td>An Actor specifies a role played by a user or any other system that interacts with the subject. (<a href="https://www.omg.org/spec/UML/20161101/UML.xmi">UML.xmi</a>)</td><td>The role of a person or another system that interacts with the system</td></tr><tr><td><code>Package</code></td><td>A package is used to group elements, and provides a namespace for the grouped elements. (<a href="https://www.omg.org/spec/UML/20161101/UML.xmi">UML.xmi</a>)</td><td>Bundles elements, and gives the bundled elements a space for names</td></tr><tr><td><code>Dependency</code></td><td>A Dependency is a Relationship that signifies that a single model Element or a set of model Elements requires other model Elements for their specification or implementation. (<a href="https://www.omg.org/spec/UML/20161101/UML.xmi">UML.xmi</a>)</td><td>A relationship in which an element needs other elements in order to be specified or built</td></tr><tr><td><code>Usage</code></td><td>A Usage is a Dependency in which the client Element requires the supplier Element (or set of Elements) for its full implementation or operation. (<a href="https://www.omg.org/spec/UML/20161101/UML.xmi">UML.xmi</a>)</td><td>A Dependency in which one element needs the other in order to be fully implemented or to operate</td></tr><tr><td><code>Abstraction</code></td><td>An Abstraction is a Relationship that relates two Elements or sets of Elements that represent the same concept at different levels of abstraction or from different viewpoints. (<a href="https://www.omg.org/spec/UML/20161101/UML.xmi">UML.xmi</a>)</td><td>A relationship that ties together two things that represent the same concept at different levels of abstraction or from different viewpoints</td></tr></table></div></div>

### The thinking on extension

<div><p>UML can be extended to fit a particular setting or domain by means of profiles and marks (stereotypes).</p><ul><li>A profile sets down limited extensions to the original metamodel, and fits it to a particular setting or domain: <span>"A profile defines limited extensions to a reference metamodel with the purpose of adapting the metamodel to a specific platform or domain."</span> (<a href="https://www.omg.org/spec/UML/20161101/UML.xmi">UML.xmi</a>)</li><li>A mark (stereotype) sets down how an existing term of UML (a metaclass) may be extended, and makes it possible to use the terms and notation of a domain: <span>"A stereotype defines how an existing metaclass may be extended, and enables the use of platform or domain specific terminology or notation in place of, or in addition to, the ones used for the extended metaclass."</span> (<a href="https://www.omg.org/spec/UML/20161101/UML.xmi">UML.xmi</a>)</li><li>The specification has a set of marks set down beforehand (the Standard Profile), and a conforming tool must handle all of them: <span>"The Standard Profile specifies a set of predefined standard stereotypes. A conforming tool shall support all of the stereotypes in the Standard Profile."</span> (<a href="https://www.omg.org/spec/UML/2.5.1/PDF">§22.1 (p.679)</a>)</li></ul></div>

### Standard marks

<div><p>Among the marks that the Standard Profile sets down beforehand, these are the ones that apply to files and relationships.</p><div class="tablefit cols-4 ks-stack"><table><tr><th>Mark</th><th>Applies to</th><th>Definition (original text)</th><th>In brief</th></tr><tr><td><code>«File»</code></td><td>Artifact</td><td>A physical file in the context of the system developed. (<a href="https://www.omg.org/spec/UML/2.5.1/PDF">§22.3, Table 22.1 (pp.680–682)</a>)</td><td>A physical file within the system being made</td></tr><tr><td><code>«Document»</code></td><td>Artifact</td><td>A human-readable file. Subclass of «File». (<a href="https://www.omg.org/spec/UML/2.5.1/PDF">§22.3, Table 22.1 (pp.680–682)</a>)</td><td>A file that people read</td></tr><tr><td><code>«Script»</code></td><td>Artifact</td><td>A script file that can be interpreted by a computer system. Subclass of «File». (<a href="https://www.omg.org/spec/UML/2.5.1/PDF">§22.3, Table 22.1 (pp.680–682)</a>)</td><td>A file that a computer interprets and runs</td></tr><tr><td><code>«Derive»</code></td><td>Abstraction</td><td>Specifies a derivation relationship among model elements that are usually, but not necessarily, of the same type. A derived dependency specifies that the client may be computed from the supplier. … (<a href="https://www.omg.org/spec/UML/2.5.1/PDF">§22.3, Table 22.1 (pp.680–682)</a>)</td><td>A relationship in which one can be made from the other by computation. Usually it is between elements of the same type, but it need not be</td></tr><tr><td><code>«Refine»</code></td><td>Abstraction</td><td>Specifies a refinement relationship between model elements at different semantic levels, such as analysis and design. … The mapping may or may not be computable… (<a href="https://www.omg.org/spec/UML/2.5.1/PDF">§22.3, Table 22.1 (pp.680–682)</a>)</td><td>A relationship between elements written at different levels of meaning. The mapping between them cannot always be computed</td></tr><tr><td><code>«Trace»</code></td><td>Abstraction</td><td>Specifies a trace relationship between model elements or sets of model elements that represent the same concept in different models. … it is rarely computable and is usually informal. (<a href="https://www.omg.org/spec/UML/2.5.1/PDF">§22.3, Table 22.1 (pp.680–682)</a>)</td><td>A relationship in which the same concept is expressed in different models. The mapping is usually informal and can rarely be computed</td></tr></table></div><p>The standard marks that apply to Usage are the following five (<a href="https://www.omg.org/spec/UML/2.5.1/PDF">§22.3, Table 22.1 (pp.680–682)</a>).</p><ul><li>«Call»: an operation calls another operation.</li><li>«Send»: an operation sends a signal.</li><li>«Create»: a classifier (a class, for example) creates instances of another classifier.</li><li>«Instantiate»: operations of a classifier create instances of another classifier.</li><li>«Responsibility»: a promise or duty that an element bears in its relationship with other elements.</li></ul></div>

## Applied to the five stages of creation

<!--OPEN-->

🚧 Under construction. <a id="uml-five"></a>How UML came about cannot be written yet. The specification writes that three methods became its basis, but it does not write how the three collided and how they came together.

## What does UML show within this site?

<!--OPEN-->

<div><p>This site draws the concepts of Project Design Theory as UML classes. One concept is one class, and a concept page gives it form. The site and its repo are also seen as a system that makes and publishes documents, and three faces of that system are drawn: the relationships between files, how the system is used, and the relationships between pages. The repo is the place where the system is made, and the public site is the system that is running. Those who use it (Actors) are readers, LLMs, pjdhiro and Claude. The elements and marks used, and the application to each page, are in "<a href="site-uml-en.html">Connecting This Site to UML</a>".</p></div>

## How to do it

<!--OPEN-->

- **Draw a model**: draw the system as a model.

What to do in what order is 🚧 under construction.

## How might it be received, depending on the stage of development?

<!--OPEN-->

It can be inferred that the term UML may be received in different directions depending on the stage of development of the mind. The same phrase, "Draw it in UML", can sound like having tiresome rules imposed, like a test of correct notation, or like a request for a rough draft to talk over. The table below pairs, stage by stage, the statements of the original source with an inference from them.

<!--WORD-TABLE:uml-en-->

## Held questions

<!--OPEN-->

🚧 Under construction

## About this page

<div><p>The text of the specification was checked with a copy at hand of the PDF of version 2.5.1 issued by OMG (OMG Document Number: formal/2017-12-05). The page numbers are those printed in the specification. The set of standard marks was also checked against the machine-readable version (StandardProfile.xmi). The definitions of each element, the thinking on extension and the standard marks were moved from the adapter "<a href="site-uml-en.html">Connecting This Site to UML</a>", and were checked again sentence by sentence against the text of the PDF on 2026-12-18. Claude is responsible for the text.</p></div>

## Sources

<div><ul><li>Object Management Group. Unified Modeling Language, Version 2.5.1. <a href="https://www.omg.org/spec/UML/2.5.1/About-UML">https://www.omg.org/spec/UML/2.5.1/About-UML</a></li><li>Object Management Group (2017). OMG Unified Modeling Language (OMG UML), Version 2.5.1. OMG Document Number: formal/2017-12-05. <a href="https://www.omg.org/spec/UML/2.5.1/PDF">https://www.omg.org/spec/UML/2.5.1/PDF</a></li><li>Object Management Group. UML (machine-readable version). <a href="https://www.omg.org/spec/UML/20161101/UML.xmi">https://www.omg.org/spec/UML/20161101/UML.xmi</a></li><li>Object Management Group. UML StandardProfile (machine-readable version). <a href="https://www.omg.org/spec/UML/20161101/StandardProfile.xmi">https://www.omg.org/spec/UML/20161101/StandardProfile.xmi</a></li></ul></div>
