---
title: "What Is DITA?"
status: English edition of READER-dita.md, translated by Claude (2026-12-29, brought up to date on 2027-01-01) from the Japanese version last updated on 2026-12-31. The version it was translated from is recorded in docs/en-editions/translated-from.tsv. The UML marks and the figure drawn from them stay on the Japanese page only. Links to pages without an English edition go to the Japanese page with "(in Japanese)". When the Japanese page changes, change this page in the same piece of work.
date: 2026-12-29
---

# What Is DITA?

<div class="reader-lead glow-card" id="dita-gist"><span class="reader-lead__label">In short</span>
<p>On this page Claude, at pjdhiro's request, has looked into the original sources and explains DITA, a system whose specification is issued by OASIS, for writing technical documents divided into parts that have types.</p>
<p>Question: what kind of system is DITA, and what does it lay down rules for?</p>
<p>Answer for now: it is a system for writing technical documents divided into small parts that have types, then bundling them and reusing them.</p>
<p>Outline: the page first sets down a provisional definition, then looks at how it has been described, the history of the term, why it was needed and what is hidden in its shadow, and goes on to the five stages, what it shows within this site, and the stages of development.</p>
</div>

The result of applying DITA's types to the pages of this site is on the following page.

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="site-dita-en.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">Connecting This Site to DITA</span><span class="reader-linkcard__sub">The result of reading the public pages of this site with the types of DITA 1.3 and assigning one main type to each page.</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/site-dita-en.html</span></span>
</a>
</div>

<p class="reader-summary__title">Overview</p>

<p class="reader-lead"><span class="reader-lead__label">Question</span>What kind of system is DITA, and what does it lay down rules for?</p>

<div class="reader-lead"><span class="reader-lead__label">Current answer</span>
<p>It is a system for writing technical documents in XML. OASIS issues its specification. Each unit of information on one subject (a topic) is written as one of several types, such as concept, reference and task. Topics are bundled with a map and reused. New types can also be derived from existing types.</p>
</div>

<details><summary>Key points — definition, this page's viewpoint, conditions where it works</summary>

🚧 Under construction

</details>

## How can DITA be provisionally defined?

<!--OPEN-->

<div><p>This page provisionally defines DITA as a system for writing technical documents as topics that have types, in XML, and for bundling the topics with a map and reusing them. This is a shortened form of the definition in the specification and of the table of parts.</p></div>

## How has DITA been described?

<!--OPEN-->

<div><p>The specification (DITA 1.3) defines DITA as follows.</p><blockquote>"The Darwin Information Typing Architecture (DITA) is an XML-based architecture for authoring, producing, and delivering topic-oriented, information-typed content that can be reused and single-sourced in a variety of ways." (<a href="https://docs.oasis-open.org/dita/dita/v1.3/errata02/os/complete/part3-all-inclusive/archSpec/base/introduction-to-dita.html">§2.1</a>)</blockquote><p>The definition says that it is a system based on XML for writing, producing and delivering content that is gathered by subject and has information types, and that this content can be reused in various forms and more than one output can be made from a single source.</p><p>🚧 How it is described outside the specification is under construction</p></div>

## Where did the term DITA come from?

<!--OPEN-->

<div><p>DITA is short for Darwin Information Typing Architecture (<a href="https://docs.oasis-open.org/dita/dita/v1.3/errata02/os/complete/part3-all-inclusive/archSpec/base/introduction-to-dita.html">§2.1</a>). The specification is issued by OASIS, a standards organization, and what was read for this page is DITA 1.3 (errata02).</p><p>🚧 The origin of the name and the history of the versions before 1.3 are under construction</p></div>

## Why was the term DITA needed?

<!--OPEN-->

<div><p>The specification writes that DITA was designed to meet demands such as typing information, markup that expresses meaning, dividing into parts, reuse, and interchange (<a href="https://docs.oasis-open.org/dita/dita/v1.3/errata02/os/complete/part3-all-inclusive/archSpec/base/basic-concepts.html">§2.1.2</a>). It also mentions making outputs in several formats from a single source.</p><p>It is also designed so that new document types and new domains of information can be made from existing types (<a href="https://docs.oasis-open.org/dita/dita/v1.3/errata02/os/complete/part3-all-inclusive/archSpec/base/introduction-to-dita.html">§2.1</a>). The specification as a whole sets down a set of document types for writing and organizing information by subject, and the mechanisms for combining, extending and constraining types (<a href="https://docs.oasis-open.org/dita/dita/v1.3/errata02/os/complete/part3-all-inclusive/introduction/dita-release-overview.html">§1</a>).</p></div>

## Fine points hidden in the shadow of DITA

<!--OPEN-->

<div><p>DITA assumes the following parts.</p><div class="tablefit ks-stack"><table><tr><th>Part</th><th>What it is</th><th>Source</th></tr><tr><td>topic</td><td>A unit of information that has a title. Typically it can be understood by itself and used in many settings, though some topics depend on a parent topic. The body is optional. It is kept short enough to deal with one subject or answer one question</td><td><a href="https://docs.oasis-open.org/dita/dita/v1.3/errata02/os/complete/part3-all-inclusive/archSpec/base/topicdefined.html">§2.2.1.1</a></td></tr><tr><td>Information type</td><td>The type given to a topic (concept, reference, task and so on), so that different kinds of information are clearly distinguished</td><td><a href="https://docs.oasis-open.org/dita/dita/v1.3/errata02/os/complete/part3-all-inclusive/archSpec/base/information-typing.html">§2.2.1.4</a></td></tr><tr><td>map</td><td>A document that gathers topics and other resources into a structured collection. It sets down the hierarchy and the relationships between topics</td><td><a href="https://docs.oasis-open.org/dita/dita/v1.3/errata02/os/complete/part3-all-inclusive/archSpec/base/definition-of-ditamaps.html">§2.2.2.1</a></td></tr><tr><td>Specialization</td><td>A mechanism for formally deriving new element types and attributes from existing types (see “Rules for adding types” below)</td><td><a href="https://docs.oasis-open.org/dita/dita/v1.3/errata02/os/complete/part3-all-inclusive/archSpec/base/specialization.html">§2.5.3</a>, <a href="https://docs.oasis-open.org/dita/dita/v1.3/errata02/os/complete/part3-all-inclusive/archSpec/base/specialization-overview.html">§2.5.3.1</a></td></tr><tr><td>Reuse (conref, keys)</td><td>conref is a mechanism for reusing content, and can pull in content from another place. keys are a mechanism for referring to something indirectly, through a key that stands for it, and a key need not be defined before it is referred to</td><td><a href="https://docs.oasis-open.org/dita/dita/v1.3/errata02/os/complete/part3-all-inclusive/archSpec/base/conref.html">§2.4.2</a>, <a href="https://docs.oasis-open.org/dita/dita/v1.3/errata02/os/complete/part3-all-inclusive/archSpec/base/keys-core-concepts.html">§2.3.4.1</a></td></tr><tr><td>Conditional processing</td><td>Attributes such as @audience (the reader) put conditions on elements, and at processing time it is decided whether to include them, leave them out or flag them. Which of these is done is specified by a conditional processing profile</td><td><a href="https://docs.oasis-open.org/dita/dita/v1.3/errata02/os/complete/part3-all-inclusive/archSpec/base/condproc.html">§2.4.3</a>, <a href="https://docs.oasis-open.org/dita/dita/v1.3/errata02/os/complete/part3-all-inclusive/archSpec/base/conditional-processing-attributes.html">§2.2.4.2.1</a></td></tr><tr><td>subject scheme</td><td>A map that sets down the values allowed in attributes, and the definitions of subjects</td><td><a href="https://docs.oasis-open.org/dita/dita/v1.3/errata02/os/complete/part3-all-inclusive/archSpec/base/subject-scheme-maps-and-usage.html">§2.2.3</a></td></tr><tr><td>Language (@xml:lang)</td><td>Shows the language of the content of an element and (optionally) the region</td><td><a href="https://docs.oasis-open.org/dita/dita/v1.3/errata02/os/complete/part3-all-inclusive/archSpec/base/xmllang.html">§2.4.6.1</a></td></tr></table></div><p>The definitions of each type, and the way of adding types that the specification describes, are placed below. In the Japanese original, the translations are by Claude.</p></div>

### Definitions of each type

<div><p>These are the main ones among the topic types that the specification has. The types other than <code>topic</code> are made either by specializing the type each is based on or by putting constraints on it. A map is not a topic; it is a document that bundles topics.</p><div class="tablefit cols-5 ks-stack"><table><tr><th>Type</th><th>Base</th><th>Parts it has</th><th>Definition (original text)</th><th>In brief</th></tr><tr><td><code>topic</code></td><td>The base of all types</td><td>Title, short description, body, related links, nested topics</td><td>&quot;The element type &lt;topic&gt; is the base topic type from which all other topic types are specialized.&quot; (<a href="https://docs.oasis-open.org/dita/dita/v1.3/errata02/os/complete/part3-all-inclusive/archSpec/base/generictopics.html">§2.2.1.5</a>)</td><td>The specification writes that it is to be used only when the writer has no training in dividing information by type, or when no specialized type fits</td></tr><tr><td><code>concept</code></td><td>topic</td><td>The body (conbody). Paragraphs, lists, tables, figures and so on are placed, and after them sections and examples can be lined up. Once one section or example has been placed, only sections and examples can follow. These two cannot be nested</td><td>&quot;Concept topics are specialized from topic.&quot; / On the body: &quot;The &lt;conbody&gt; element holds the main body-level elements of the concept topic.&quot; (<a href="https://docs.oasis-open.org/dita/dita/v1.3/errata02/os/complete/part3-all-inclusive/archSpec/technicalContent/dita-concept-topic.html">§2.7.1.1</a>)</td><td>Background explanation for understanding</td></tr><tr><td><code>reference</code></td><td>topic</td><td>The body (refbody). Only tables, lists of properties of the thing described (properties), syntax (refsyn), sections and examples</td><td>&quot;Reference topics limit the body to tables (both simple and complex), property lists, syntax sections, generic sections, and examples.&quot; (<a href="https://docs.oasis-open.org/dita/dita/v1.3/errata02/os/complete/part3-all-inclusive/archSpec/technicalContent/dita-reference-topic.html">§2.7.1.2</a>)</td><td>Data to be looked up and used</td></tr><tr><td><code>general task</code></td><td>topic</td><td>The body (taskbody). Prerequisites, context, procedure (steps / a procedure without order / steps-informal, a procedure of looser form), result, example, and what follows afterwards. Prerequisites, context and sections can come in any order and any number. There can be at most one result, and it is placed before the example</td><td>&quot;It provides a less-strict content model for task-oriented information than was available previously.&quot; (<a href="https://docs.oasis-open.org/dita/dita/v1.3/errata02/os/complete/part3-all-inclusive/archSpec/technicalContent/dita-generic-task-topic.html">§2.7.1.3</a>)</td><td>A way of doing something, a procedure. The base of the strict task</td></tr><tr><td><code>task (strict)</code></td><td>General task with a constraint (strict taskbody) put on it. It is not a specialization</td><td>The parts come in a set order, such as prerequisites, context, procedure, result. The procedure (steps) has one or more step elements, and each step has a command (cmd). A procedure without order can also be used</td><td>&quot;The strict task-document type supports the development of instructions for the completion of a procedure.&quot; / &quot;The strict-task document type is built using the general-task information type combined with the strict taskbody constraint.&quot; (<a href="https://docs.oasis-open.org/dita/dita/v1.3/errata02/os/complete/part3-all-inclusive/archSpec/technicalContent/dita-task-topic.html">§2.7.1.4</a>)</td><td>A procedure whose parts are placed in a set order</td></tr><tr><td><code>troubleshooting</code></td><td>(this section does not state the base type)</td><td>The state (condition) → pairs of a cause and a remedy (troubleSolution: cause and remedy)</td><td>&quot;The troubleshooting topic type provides markup for corrective action information such as troubleshooting and alarm clearing.&quot; (<a href="https://docs.oasis-open.org/dita/dita/v1.3/errata02/os/complete/part3-all-inclusive/archSpec/technicalContent/dita-troubleshooting-topic.html">§2.7.1.6</a>)</td><td>The condition, cause and remedy of a problem</td></tr><tr><td><code>glossentry</code></td><td>(this section does not state the base type)</td><td>The term (glossterm) and the definition (glossdef)</td><td>&quot;Each glossary entry &lt;glossentry&gt; topic defines a single sense of one term.&quot; (<a href="https://docs.oasis-open.org/dita/dita/v1.3/errata02/os/complete/part3-all-inclusive/archSpec/technicalContent/dita-glossary-topic.html">§2.7.1.7</a>)</td><td>One meaning of one term</td></tr><tr><td><code>glossgroup</code></td><td>concept</td><td>Puts one or more glossentry topics in one file</td><td>&quot;The glossary group topic is a specialization of concept.&quot; (<a href="https://docs.oasis-open.org/dita/dita/v1.3/errata02/os/complete/part3-all-inclusive/archSpec/technicalContent/dita-glossarygroup-topic.html">§2.7.1.8</a>)</td><td>A bundle of glossary entries</td></tr><tr><td><code>map</code></td><td>(not a topic)</td><td>Nested topicref elements, topichead (a heading with only a title), and reltable (a table of relationships)</td><td>&quot;DITA maps are documents that organize topics and other resources into structured collections of information.&quot; (<a href="https://docs.oasis-open.org/dita/dita/v1.3/errata02/os/complete/part3-all-inclusive/archSpec/base/definition-of-ditamaps.html">§2.2.2.1</a>)</td><td>Lines up topics, and gives them hierarchy and relationships</td></tr></table></div><p>In the Japanese original, the translations are by Claude.</p></div>

### Rules for adding types

<div><p>A new type is added by specializing an existing type. The specification sets down the way of adding types as follows.</p><ul><li>An added type is a kind of its base type (an "is a" relationship), and takes over the meaning and the default processing of the base type. A type derived from task is still a task (<a href="https://docs.oasis-open.org/dita/dita/v1.3/errata02/os/complete/part3-all-inclusive/archSpec/base/specialization-overview.html">§2.5.3.1</a>).</li><li>An added element may contain what the base element may contain, or a narrower range of it. Its attributes too are the same as those of the base, or a part of them (<a href="https://docs.oasis-open.org/dita/dita/v1.3/errata02/os/complete/part3-all-inclusive/archSpec/base/specialization-rules-elements.html">§2.5.3.4</a>). From this, this site reads the rules as follows: one does not make a place that the base type does not have, but gives a new name with a meaning to a place within the base type.</li><li>If one is only reducing the elements that are allowed, one uses a constraint, not a specialization (<a href="https://docs.oasis-open.org/dita/dita/v1.3/errata02/os/complete/part3-all-inclusive/archSpec/base/specialization-overview.html">§2.5.3.1</a>).</li><li>None of the existing types has to be used. But if one fits the content, the specification recommends using it, either as it is or as the base of a specialization (<a href="https://docs.oasis-open.org/dita/dita/v1.3/errata02/os/complete/part3-all-inclusive/archSpec/base/information-typing.html">§2.2.1.4</a>).</li></ul></div>

## Applied to the five stages of creation

<!--OPEN-->

🚧 Under construction. <a id="dita-five"></a>How DITA came about cannot be written yet. It can be read up to the point where writing so that each piece can be read by itself, and bundling the pieces into one flow, face each other, but no statement of what happens to the people who write or read has been found in the specification.

## What does DITA show within this site?

<!--OPEN-->

<div><p>This site sees one public HTML page as something that bundles several topics with types and puts them out as one page, and it assigns one main type to each page. It does not rewrite them in XML. The definitions of the types that this site derived from the base types by specialization, and their application to each page, are in "<a href="site-dita-en.html">Connecting This Site to DITA</a>".</p></div>

## How to do it

<!--OPEN-->

- **Bundle and reuse**: bundle with a map and reuse.
- **Derive a type**: derive it from an existing type.

What to do in what order is 🚧 under construction.

## How might it be received, depending on the stage of development?

<!--OPEN-->

It can be inferred that the term DITA may be received in different directions depending on the stage of development of the mind. The same phrase, "Let's write it in separate pieces, as in DITA", can sound like a mold that restricts freedom, like a format that is safe as long as one keeps to it, or like a way of opening more paths for the reader. The table below pairs, stage by stage, the statements of the original source with an inference from them.

<!--WORD-TABLE:dita-en-->

## Held questions

<!--OPEN-->

🚧 Under construction

## About this page

<div><p>The name, the purpose for which it was made and the parts were checked by opening the text of the sections given in the source column of the table, in the OASIS specification DITA 1.3 (errata02, part3 all-inclusive) (2026-12-17). The definitions of each type and the rules for adding types were moved from the adapter "<a href="site-dita-en.html">Connecting This Site to DITA</a>", and were checked again against the text of each section on 2026-12-18. In the Japanese original, the translations are by Claude. Claude is responsible for the text.</p></div>

## Sources

<div><ul><li>OASIS. Darwin Information Typing Architecture (DITA) Version 1.3, Errata 02, Part 3: All-Inclusive Edition. <a href="https://docs.oasis-open.org/dita/dita/v1.3/errata02/os/complete/part3-all-inclusive/introduction/dita-release-overview.html">§1</a>, <a href="https://docs.oasis-open.org/dita/dita/v1.3/errata02/os/complete/part3-all-inclusive/archSpec/base/introduction-to-dita.html">§2.1</a>, <a href="https://docs.oasis-open.org/dita/dita/v1.3/errata02/os/complete/part3-all-inclusive/archSpec/base/basic-concepts.html">§2.1.2</a> (for the other sections, see the source column of the table of parts, the definitions of each type, and the rules for adding types; read on 2026-12-17 and 12-18)</li></ul></div>
