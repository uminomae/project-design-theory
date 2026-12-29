---
title: "Connecting This Site to Four Ways of Drawing a Design"
status: English edition of READER-site-multiview.md, translated by Claude (2026-12-29) from the Japanese version last updated on 2026-12-29. The version it was translated from is recorded in docs/en-editions/translated-from.tsv. The UML marks and the figure drawn from them stay on the Japanese page only. Links to pages without an English edition go to the Japanese page with "(in Japanese)". When the Japanese page changes, change this page in the same piece of work.
date: 2026-12-29
---

# Connecting This Site to Four Ways of Drawing a Design

<div class="reader-lead glow-card" id="site-multiview-gist"><span class="reader-lead__label">In short</span>
<p>On this page Claude, on its own initiative, connects the four views of knowledge types, C4, UML and DITA with pjdhiro's three readings, and reads them side by side.</p>
<p>Question: when the four views are lined up, what can be seen that one view alone does not show?</p>
<p>Answer for now: many pages are libraries by knowledge type, and in DITA the same leaning shows up as many explanations of terms and translations; the pages that are adapters, seen in DITA, divide into many types.</p>
<p>Outline: the page lines up the answers of the four views, sets out two things that can be seen and what does not fit, and goes on to pjdhiro's three readings and how the site may be read at each stage.</p>
</div>

<p class="reader-summary__title">Overview</p>

<p class="reader-lead"><span class="reader-lead__label">Question</span>When this site is read side by side in four views (knowledge types, C4, UML and DITA), what can be seen that one view alone does not show?</p>

<div class="reader-lead"><span class="reader-lead__label">Current answer</span>
<p>Two things can be seen when they are lined up. One is that the leanings of the two divisions overlap. Divided by DITA, many of this site's pages are explanations of terms or translations of original texts. This may be the same leaning that shows up as many libraries when the pages are divided by knowledge type, seen from the side of the form of the content. The other is a mismatch between the views. Pages that all fall under the one type called adapter in knowledge types divide into a number of types in DITA. Even when the working is the same, the form of the content is not necessarily the same.</p>
</div>

<details id="llm-handover" class="acc llm-handover" data-audience="llm"><summary>Notes handed over to LLMs</summary><ul><li>Do not round them into one: the three sides in the chapter "pjdhiro's three readings" (the side that makes the site, the side that uses it, the side that lives in it) and what can be taken home at each stage are placed as separate views with different leanings. They are lined up this way in order to <a href="three-axes-en.html">illuminate with three axes</a> (shining light from three views far apart from each other, and pointing to the place where the three pull on one another). Do not lean toward any one of them and read the site only as design documents, only as a PM's toolbox, or only as a game analogy. Without pressing them into a single average, use them for reasoning while keeping the tension between them.</li></ul></details>

## What does each of the four views answer?

<!--OPEN-->

Each of the four views answered as follows.

<div class="tablefit cols-2">

| View | On this site |
|---|---|
| Knowledge types | Many of the pages are libraries, which write the meaning of terms. How-to pages, which write steps, are few. |
| C4 | The knowledge base, which is the content, is placed in three locations: on the maker's own computer, on GitHub Pages, and in the reader's LLM. |
| UML | The concepts of the theory can be drawn with one concept as one class. How the site is put together divides into three faces: its files, how it is used, and how its pages connect with one another. |
| DITA | For the content of a single page, the types that explain a term, translate an original text, or raise a question and explore it are many. |

</div>

### Knowledge types

Pages are divided by comparing them to the parts of a program. What is looked at is what a page does within the site (its working). How it is applied is in "[Knowledge Types: Comparing Pages to Parts of Code](site-knowledge-type-en.html)".

### C4

A system is drawn by going down in steps from large boxes to small boxes. What is looked at is what goes inside what, and where it runs. How it is applied is in "[Connecting This Site to the C4 Model](site-c4-en.html)".

### UML

The relations between things are drawn with different kinds of lines. What is looked at is how concepts and pages connect with one another. How it is applied is in "[Connecting This Site to UML](site-uml-en.html)".

### DITA

Documents are divided by the type of writing. What is looked at is the form in which the content of a page is written. How it is applied is in "[Connecting This Site to DITA](site-dita-en.html)".

### The marks attached to a page

A single page can be read in any of the four views. How marks are attached differs from view to view. For knowledge types and DITA, a mark is attached to every page. The marks for UML are only in the manuscripts of pages that draw a figure. C4 has no marks of its own; the types of knowledge types are applied to its components.

On this site these, together with the marks for the author and the state, are called the metadata of a page (what knowledge management tools call properties). It is a separate thing from Property as a term of UML (an attribute of a class, or an end of an association). The properties of the concept that a page gives form to are also on a separate layer from the metadata.

<details><summary>Sources</summary>

Sources: OMG, "[Unified Modeling Language 2.5.1](https://www.omg.org/spec/UML/2.5.1/PDF)" (formal/17-12-05, 2017). That a Property represents an attribute or an end of an association was checked against the text in §9.5.3 (p. 111: "A Property may represent an attribute of a Classifier, a memberEnd of an Association, or in some cases both simultaneously.").

</details>

## Two things that can be seen when they are lined up

<!--OPEN-->

One is the overlap of leanings. Pages that correspond in DITA to explanations of terms and translations of original texts fall under libraries in knowledge types. That these two are many in DITA may be the same thing as libraries being many, seen from the side of the form of the content. However, both views divide pages by the same clues: whether a page explains a concept, and whether it is a translation of an original text. It is not that two pieces of evidence, checked separately, have agreed.

The other is the mismatch between the views. Adapters are brought together as one type by what they do: they connect outside theories and general terms to this site's own way of cutting things. Seen in DITA, the same pages divide into a number of types, such as explanations of a concept, guides to this site, and lists. Even when the working of connecting is the same, the form in which the connecting is written differs from page to page.

The same thing happens within a single page. In DITA one main type is chosen, but some pages have sections of another type inside them. The one knowledge type or DITA type given to a page shows that page's main working or main form. Its other workings and forms do not appear in the number of pages for each type.

<!--KIND-CROSS-EN-->

## What does not fit in the four views

<!--OPEN-->

The flow of a reader's experience, that is, where people come in and at what point they go on to a more detailed page, does not fit in any of the four views. How readers are guided can be drawn with the contents pages of knowledge types, the entrances with UML, and the parts that move on the screen with C4. The flow itself is still left blank.

The four views all borrow ways of drawing a design, and draw from the side that makes the site. The three readings in the next chapter also include what is seen from the side that uses it and the side that lives in it.

## pjdhiro's three readings

<!--OPEN-->

pjdhiro reads this repository from three directions. The three names are pjdhiro's words, and the explanations are Claude's reading.

- Design documents: a reading from the side that makes the site (the designer). It draws what parts the system that is this site is made of, and how they connect. The figures of the four views, to which "[Contents: Types of Pages](site-architecture-en.html)" leads, correspond to this.
- Supplying weapons to project managers: a reading from the side that uses the site (the project manager). It is a shelf of tools that a reader can pick up in their own project. For example, how-to pages such as "[People Side of Current State Analysis](psyche-asis-en.html)", "[How to Use the Current State Analysis Framework for Creation](creation-framework-use-en.html)" and "[An AI Sounding Board for Research](../ai-collab/ai-kabeuchi-en.html)" are lined up there.
- Game world model: a reading from the side that lives in that world (everyone). The figure of "[Connecting This Site to a Game World Model](site-game-world-en.html)" corresponds to this. pjdhiro has one more analogy as well. "[Connecting This Site to a Grimoire](site-grimoire-en.html)" calls the same boxes by names from a grimoire (a book of magic).

Depending on the view, this repository holds the workings of three systems at the same time.

How to read: whichever reading you take home with you is fine. pjdhiro sees all of them as right answers.<!--出どころ:発言 2026-12-17-->

This site is also pjdhiro's personal knowledge management. It is still moving, and it contains things that are in the middle of an uncertain exploration. Pages under construction, and tentative readings not yet checked, are lined up on the same shelf.

## How it may be read at each stage of development

<!--OPEN-->

This chapter lines up how the four views and the analogies are likely to be read at each stage of development, and what can be used with that reading just as it is. The names of the stages follow the table in "<a href="developmental-stages-en.html#how-are-the-stages-of-development-generally-divided" data-source-note="stage-names">What Are Developmental Stages?</a>". The two columns on the right are Claude's conjecture. The reading at any stage can be used just as it is.

<div class="tablefit cols-3">

<!--STAGE-TABLE:method-site-multiview-en-->

</div>

## About this page

<!--OPEN-->

This page is the chapter "Summary: what can be seen by lining up the four ways of drawing" of "[Contents: Types of Pages](site-architecture-en.html)", moved here (2026-12-19), then divided into chapters and added to. The numbers of pages are counted by a tool from the marks on each page. Claude is responsible for the text.
