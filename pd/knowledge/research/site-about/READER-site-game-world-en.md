---
title: "Connecting This Site to a Game World Model"
status: English edition of READER-site-game-world.md, translated by Claude (2026-12-29, brought up to date on 2027-01-01) from the Japanese version last updated on 2026-12-29. The version it was translated from is recorded in docs/en-editions/translated-from.tsv. The UML marks and the figure drawn from them stay on the Japanese page only. Links to pages without an English edition go to the Japanese page with "(in Japanese)". When the Japanese page changes, change this page in the same piece of work.
date: 2026-12-29
---

# Connecting This Site to a Game World Model

<div class="reader-lead glow-card" id="site-game-world-gist"><span class="reader-lead__label">In short</span>
<p>On this page Claude, on its own initiative, connects the game world model that pjdhiro speaks of with the types of pages on this site, and rereads the names of the types as names from the reference materials of this world.</p>
<p>Question: when this site is read as the reference materials of this world, what can the types of pages be called?</p>
<p>Answer for now: every type has a name in the reference materials that fits it. A contents page is a world map, a how-to page is a walkthrough, and a library is the specs of the world.</p>
<p>Outline: the page sets out the reading called the game world model, then places a figure with the names of the types replaced, and the table that serves as the dictionary for the replacement.</p>
</div>

<p class="reader-summary__title">Overview</p>

<p class="reader-lead"><span class="reader-lead__label">Question</span>When this site is read as a game world model (the reference materials that set out what this world is like), what can the types of pages be called?</p>

<div class="reader-lead"><span class="reader-lead__label">Current answer</span>
<p>Think of someone born without memory of a previous world, who feels their way toward knowing how this world works. When this site is read as reference materials for that person, a contents page corresponds to a world map, a how-to page to a walkthrough, a library to the specs of the world, and a record to a play record. The subject matter of the site (such as the signal processing of the mind and the emotions) corresponds to the laws of physics and the status specs of that world. This analogy looks from the side of a person who lives in the world and reads its specs. It does not go as far as saying how the pages are made or where they are placed.</p>
</div>

## Reading as a game world model

<!--OPEN-->

pjdhiro also reads this repository as a game world model. The name is pjdhiro's; the explanation and the dictionary below are Claude's reading. The repository is read as the reference materials of a world, with which someone born without memory of a previous world feels their way toward knowing how this world works. The subject matter of the site (such as the signal processing of the mind and the emotions) corresponds to the laws of physics and the status specs of that world.

This analogy looks from the side of a person who lives in the world and reads its specs. It does not go as far as saying how the pages are made or where they are placed (the figures of "[Connecting This Site to the C4 Model](site-c4-en.html)" and "[Connecting This Site to UML](site-uml-en.html)").

<details id="sa-i-gw" data-peek hidden><summary>How to read the game world model figure</summary>

This figure is the figure of knowledge types in "Knowledge Types: Comparing Pages to Parts of Code", with only the names of the boxes replaced by means of the table below. The shapes, the numbers and the explanatory sentences are the same as in the original figure. To the right of [ ] is the type of page before the replacement. Main body, Originals, Outside and Outside the kinds, which are not in the table, keep their original names.

</details>

<p><b>The game world model figure</b> <a class="info-i" href="#sa-i-gw" aria-label="About how to read the game world model figure"></a></p>

<!-- grimoire-figure-world -->

This is the table used for the replacement. On the left is the type of page, and in the middle is its name in the game world model.

<!-- grimoire-dict-world:start -->
<div class="tablefit cols-3">

| Type of page | Name in the game world model | What it does |
|---|---|---|
| Explanation | World guide | Writes, for someone who has just come to this world, what these reference materials are and how to read them |
| Design documents | Editorial policy | Writes how the reference materials are put together, and how they correspond to outside yardsticks |
| Tools | Status screen | Takes input and returns the present state |
| Contents page | World map | Shows what is where, and guides people to where they are going |
| How-to | Walkthrough | Writes the steps for getting through a situation by combining the specs of the world |
| Library | World specs | Writes how things such as the signal processing of the mind and the emotions work in this world, and the limits of that. Does not write steps |
| Standard | Widely known specs | Writes the meaning of general terms |
| Self-made | Specs found by the author | Writes the terms, tentative readings and hypotheses that this site has put forward |
| External | Others' spec documents | Brings in specs found by outside authors (copies of the spec documents, and explanations of the terms in those specs) |
| Adapter | Table for rereading specs | Puts specs found by others into the terms of these reference materials |
| Test code | Misreading check | Checks, before use, that the specs of the world are not being misread |
| Record | Play record | Records the road that has been walked, and what happened along it |

</div>
<!-- grimoire-dict-world:end -->

## About this page

<!--OPEN-->

The Japanese original of this page was an extra chapter, "Reading as a game world model", of "[Contents: Types of Pages](site-architecture-en.html)". It was moved here on 2026-12-19, and only the words that pointed to where a figure was (such as "above") were changed. The figure is made by a tool (pd/scripts/build-grimoire-figure.py) from the figure of "Knowledge Types: Comparing Pages to Parts of Code". Claude is responsible for the text.
