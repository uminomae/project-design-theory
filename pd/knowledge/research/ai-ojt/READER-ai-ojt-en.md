---
title: "On-the-Job Training for AI: A Seven-Week Case Study of Putting the Facade Pattern Way of Working into Words"
status: English edition of READER-ai-ojt.md, translated by Claude (2027-01-01) from the Japanese version last updated on 2026-12-31. The version it was translated from is recorded in docs/en-editions/translated-from.tsv. The UML marks and the figure drawn from them stay on the Japanese page only. Links to pages without an English edition go to the Japanese page with "(in Japanese)". When the Japanese page changes, change this page in the same piece of work.
date: 2027-01-01
---

# On-the-Job Training for AI: A Seven-Week Case Study of Putting the Facade Pattern Way of Working into Words

<div class="reader-lead glow-card" id="oj-gist"><span class="reader-lead__label">In short</span>
<p>This is a record of the <strong>seven weeks</strong> (November 7–December 25, 2026) when pjdhiro, the creator of this site, taught the AI Claude how they design (giving it <strong>OJT</strong>, on-the-job training) as they built the Project Design Theory site together. OJT means teaching someone while doing the actual work.</p>
<p>Question: <strong>How can AI be taught</strong> a way of designing that comes intuitively?</p>
<p>Answer for now: Hand over an example, explain the structure and rules in words, have the AI make one page at a time, and revise it. Through this repetition, <strong>the form remains, and the judgments are still in progress</strong>.</p>
<p>Outline: At the heart of this site is a page called Love-Driven Development, which sets out pjdhiro's view. This article follows the work <strong>scene by scene</strong>, from singling out that view as a concept to writing it up on a page and making it the entry point to the site. No single viewpoint can fully describe any of these scenes. So the scenes are described from <strong>several viewpoints</strong>, including OJT, object orientation and knowledge management.</p>
</div>

<a id="oj-work"></a>

<details id="oj-fig-work" data-peek hidden><summary>How to read the diagram: The work done over seven weeks</summary>

- **Red outline**: The central page on Love-Driven Development. It went from a long reader to a short entry point.
- **Navy outlines**: Pages for the words singled out. There are many more. These four are examples.
- **Lines**: Relationships between pages. The connections have been simplified for the diagram.

</details>

<figure class="glow-card reader-figure"><p class="fig-title"><b>The work done over seven weeks</b> <a class="info-i" href="#oj-fig-work" aria-label="How to read the diagram “The work done over seven weeks”"></a></p><svg xmlns="http://www.w3.org/2000/svg" class="fig-compact fig-w30" viewBox="0 0 450 450" role="img" aria-label="Four pictures show the work done over seven weeks. 1 There was one long reader. 2 Words such as reassurance, empathy, conceiving and trust were singled out from it, each on a page of its own. 3 Lines connected the pages. 4 The original page became a short entry point, with the other pages linked beneath it. For each page, pjdhiro handed over an example and the rules, Claude made a page and sent it back, and pjdhiro revised it."><text x="6" y="18" text-anchor="start" font-size="13" fill="var(--ink)">1　There was one long reader</text><rect x="74" y="32" width="62" height="118" rx="4" style="fill:var(--white);stroke:var(--coral)" stroke-width="1.5"/><path d="M81 43H129M81 51H129M81 59H129M81 67H119M81 75H129M81 83H129M81 91H129M81 99H119M81 107H129M81 115H129M81 123H129M81 131H119M81 139H129" stroke="var(--ink)" stroke-opacity=".35" stroke-width="2" fill="none"/><path d="M170 90H226M220 86L226 90L220 94" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><text x="236" y="18" text-anchor="start" font-size="13" fill="var(--ink)">2　Give each word its own page</text><rect x="246" y="32" width="62" height="118" rx="4" style="fill:var(--white);stroke:var(--coral)" stroke-width="1.5"/><path d="M253 43H301M253 51H301M253 59H301M253 67H291M253 75H301M253 83H301M253 91H301M253 99H291M253 107H301" stroke="var(--ink)" stroke-opacity=".35" stroke-width="2" fill="none"/><rect x="372" y="32" width="56" height="25" rx="4" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="400.0" y="49.0" text-anchor="middle" font-size="8.6" fill="var(--ink)">Reassurance</text><rect x="372" y="63" width="56" height="25" rx="4" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="400.0" y="80.0" text-anchor="middle" font-size="9.6" fill="var(--ink)">Empathy</text><rect x="372" y="94" width="56" height="25" rx="4" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="400.0" y="111.0" text-anchor="middle" font-size="9.6" fill="var(--ink)">Conceiving</text><rect x="372" y="125" width="56" height="25" rx="4" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="400.0" y="142.0" text-anchor="middle" font-size="9.6" fill="var(--ink)">Trust</text><path d="M312 44H366M312 75H366M312 106H366M312 137H366" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none" stroke-dasharray="4 4"/><path d="M337 158V180H113V194M109 188L113 194L117 188" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><text x="6" y="214" text-anchor="start" font-size="13" fill="var(--ink)">3　Connect the pages with lines</text><path d="M74 245H136M46 257V304M164 257V304M74 304L136 257" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><rect x="18" y="232" width="56" height="25" rx="4" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="46.0" y="249.0" text-anchor="middle" font-size="8.6" fill="var(--ink)">Reassurance</text><rect x="136" y="232" width="56" height="25" rx="4" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="164.0" y="249.0" text-anchor="middle" font-size="9.6" fill="var(--ink)">Empathy</text><rect x="18" y="304" width="56" height="25" rx="4" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="46.0" y="321.0" text-anchor="middle" font-size="9.6" fill="var(--ink)">Conceiving</text><rect x="136" y="304" width="56" height="25" rx="4" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="164.0" y="321.0" text-anchor="middle" font-size="9.6" fill="var(--ink)">Trust</text><path d="M200 281H226M220 277L226 281L220 285" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><text x="236" y="214" text-anchor="start" font-size="13" fill="var(--ink)">4　Original page: a short entry</text><rect x="312" y="226" width="62" height="34" rx="4" style="fill:var(--white);stroke:var(--coral)" stroke-width="1.5"/><path d="M319 237H367M319 245H367M319 253H367" stroke="var(--ink)" stroke-opacity=".35" stroke-width="2" fill="none"/><path d="M343 260L263 304M343 260L315 304M343 260L367 304M343 260L419 304" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><rect x="226" y="304" width="62" height="25" rx="4" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="257.0" y="321.0" text-anchor="middle" font-size="8.6" fill="var(--ink)">Reassurance</text><rect x="290" y="304" width="50" height="25" rx="4" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="315.0" y="321.0" text-anchor="middle" font-size="8.6" fill="var(--ink)">Empathy</text><rect x="342" y="304" width="50" height="25" rx="4" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="367.0" y="321.0" text-anchor="middle" font-size="8.6" fill="var(--ink)">Conceiving</text><rect x="394" y="304" width="50" height="25" rx="4" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="419.0" y="321.0" text-anchor="middle" font-size="8.6" fill="var(--ink)">Trust</text><path d="M6 352H444" stroke="var(--ink)" stroke-opacity=".3" stroke-width="1"/><text x="6" y="374" text-anchor="start" font-size="13" fill="var(--ink)">What each did for every page</text><rect x="6" y="388" width="170" height="50" rx="8" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.6"/><text x="91.0" y="408" text-anchor="middle" font-size="13" fill="var(--ink)">pjdhiro</text><text x="91.0" y="427" text-anchor="middle" font-size="11" fill="var(--ink)">Gives example and rules, fixes</text><rect x="280" y="388" width="164" height="50" rx="8" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.6"/><text x="362.0" y="408" text-anchor="middle" font-size="13" fill="var(--ink)">Claude</text><text x="362.0" y="427" text-anchor="middle" font-size="11" fill="var(--ink)">Makes a page, sends it back</text><path d="M182 404H274M268 400L274 404L268 408" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><path d="M274 424H182M188 428L182 424L188 420" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><text x="228" y="398" text-anchor="middle" font-size="12" fill="var(--ink)">Hands over</text><text x="228" y="442" text-anchor="middle" font-size="12" fill="var(--ink)">Sends back</text></svg></figure>

<p class="reader-summary__title">Overview</p>

<div class="reader-lead"><span class="reader-lead__label">Question</span>
<p>How did pjdhiro teach the AI Claude the way they intuitively go about designing?</p>
</div>

<div class="reader-lead"><span class="reader-lead__label">Current answer</span>
<p>The way to teach was to <strong>show how it was done and have Claude try it</strong>. Given the page structure and an example, Claude went on to make one page after another with the same chapter structure and the same way of drawing diagrams. A person still checks the judgments about what to single out and what to connect it to, one page at a time.</p>
<p>What pjdhiro taught was the <strong>Facade pattern</strong>. It is a way of putting a simple entry point in front of complicated material. Single out a concept, write up its contents, connect it with lines, and put an entry point in place.</p>
<p>In the course of teaching, the way pjdhiro had been designing intuitively also took the form of words and diagrams (<strong>externalization</strong>).</p>
</div>

<p class="reader-lead"><span class="reader-lead__label">Note</span>This is one case on one site. The quotation boxes bearing pjdhiro's name contain their own words. Claude wrote the surrounding text, arranged the events and restated them from each viewpoint.</p>

<a id="oj-map"></a>This article follows the work from the beginnings of the Love-Driven Development page to the point when it became the entry point to the site. In the map below, the left column shows the scenes in the work, and the right column shows the viewpoints added as each scene is described.

<details id="oj-fig-map" data-peek hidden><summary>How to read the diagram: A map of this article</summary>

- **Vertical sequence**: The chapters of the article. Select a chapter to go to it.
- **Red outlines**: Where the central concept, Love-Driven Development, was singled out and where it became the entry point.
- **Dots on the right**: At each dot, one viewpoint is added for restating the same scene.
- **Dotted line**: The viewpoints added carry over into the chapters that follow. All of them appear together in Chapter 11.

</details>

<figure class="glow-card reader-figure"><p class="fig-title"><b>A map of this article</b> <a class="info-i" href="#oj-fig-map" aria-label="How to read the diagram “A map of this article”"></a></p><svg xmlns="http://www.w3.org/2000/svg" class="fig-compact fig-w30" viewBox="0 0 450 592" role="img" aria-label="Map of the article. The sequence is 1 Curiosity about gravity, 2 Singling out Love-Driven Development, 3 Writing up the words needed, one page at a time, 4 Connecting pages with lines, 5 Naming the lines, 6 Grouping similar lines, 7 Making Love-Driven Development the entry point, 8 The lines are still being revised, 9 How was it made? 10 How was it taught and what remained? 11 Rearranging it from five viewpoints. The viewpoints added are OJT for AI in 2, object orientation in 3, test-driven development in 4, knowledge management in 5 and the facade pattern in 7. All of them appear together in 11."><text x="16" y="16" text-anchor="start" font-size="13" fill="var(--ink)">Flow of the work</text><text x="292" y="16" text-anchor="start" font-size="13" fill="var(--ink)">Viewpoints added</text><path d="M274 98V566H258" stroke="var(--ink)" stroke-opacity=".5" stroke-width="1.6" stroke-dasharray="5 4" fill="none"/><a href="#oj-know"><rect x="16" y="28" width="234" height="36" rx="8" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="28" y="51" text-anchor="start" font-size="13" fill="var(--ink)">1</text><text x="54" y="51" text-anchor="start" font-size="13" fill="var(--ink)">Curiosity about gravity</text></a><path d="M133 64V78M129 73L133 78L137 73" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><a href="#oj-contrast"><rect x="16" y="80" width="234" height="36" rx="8" style="fill:var(--white);stroke:var(--coral)" stroke-width="1.5"/><text x="28" y="103" text-anchor="start" font-size="13" fill="var(--ink)">2</text><text x="54" y="103" text-anchor="start" font-size="13" fill="var(--ink)">Single out Love-Driven Dev.</text></a><circle cx="274" cy="98" r="4" style="fill:var(--navy)"/><text x="290" y="103" text-anchor="start" font-size="13" fill="var(--ink)">OJT for AI</text><path d="M133 116V130M129 125L133 130L137 125" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><a href="#oj-point"><rect x="16" y="132" width="234" height="36" rx="8" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="28" y="155" text-anchor="start" font-size="13" fill="var(--ink)">3</text><text x="54" y="155" text-anchor="start" font-size="13" fill="var(--ink)">Each word on its own page</text></a><circle cx="274" cy="150" r="4" style="fill:var(--navy)"/><text x="290" y="155" text-anchor="start" font-size="13" fill="var(--ink)">Object orientation</text><path d="M133 168V182M129 177L133 182L137 177" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><a href="#oj-connect"><rect x="16" y="184" width="234" height="36" rx="8" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="28" y="207" text-anchor="start" font-size="13" fill="var(--ink)">4</text><text x="54" y="207" text-anchor="start" font-size="13" fill="var(--ink)">Connect pages with lines</text></a><circle cx="274" cy="202" r="4" style="fill:var(--navy)"/><text x="290" y="207" text-anchor="start" font-size="13" fill="var(--ink)">Test-driven development</text><path d="M133 220V234M129 229L133 234L137 229" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><a href="#oj-name"><rect x="16" y="236" width="234" height="36" rx="8" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="28" y="259" text-anchor="start" font-size="13" fill="var(--ink)">5</text><text x="54" y="259" text-anchor="start" font-size="13" fill="var(--ink)">Name the lines</text></a><circle cx="274" cy="254" r="4" style="fill:var(--navy)"/><text x="290" y="259" text-anchor="start" font-size="13" fill="var(--ink)">Knowledge management</text><path d="M133 272V286M129 281L133 286L137 281" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><a href="#oj-repeat"><rect x="16" y="288" width="234" height="36" rx="8" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="28" y="311" text-anchor="start" font-size="13" fill="var(--ink)">6</text><text x="54" y="311" text-anchor="start" font-size="13" fill="var(--ink)">Group similar lines</text></a><path d="M133 324V338M129 333L133 338L137 333" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><a href="#oj-lift"><rect x="16" y="340" width="234" height="36" rx="8" style="fill:var(--white);stroke:var(--coral)" stroke-width="1.5"/><text x="28" y="363" text-anchor="start" font-size="13" fill="var(--ink)">7</text><text x="54" y="363" text-anchor="start" font-size="13" fill="var(--ink)">Make it the entry point</text></a><circle cx="274" cy="358" r="4" style="fill:var(--navy)"/><text x="290" y="363" text-anchor="start" font-size="13" fill="var(--ink)">Facade pattern</text><path d="M133 376V390M129 385L133 390L137 385" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><a href="#oj-now"><rect x="16" y="392" width="234" height="36" rx="8" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="28" y="415" text-anchor="start" font-size="13" fill="var(--ink)">8</text><text x="54" y="415" text-anchor="start" font-size="13" fill="var(--ink)">The lines are still being revised</text></a><path d="M133 428V442M129 437L133 442L137 437" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><a href="#oj-made"><rect x="16" y="444" width="234" height="36" rx="8" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="28" y="467" text-anchor="start" font-size="13" fill="var(--ink)">9</text><text x="54" y="467" text-anchor="start" font-size="13" fill="var(--ink)">How was it made?</text></a><path d="M133 480V494M129 489L133 494L137 489" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><a href="#oj-ojt"><rect x="16" y="496" width="234" height="36" rx="8" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="28" y="519" text-anchor="start" font-size="13" fill="var(--ink)">10</text><text x="54" y="519" text-anchor="start" font-size="13" fill="var(--ink)">How taught, what remained</text></a><path d="M133 532V546M129 541L133 546L137 541" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><a href="#oj-take"><rect x="16" y="548" width="234" height="36" rx="8" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="28" y="571" text-anchor="start" font-size="13" fill="var(--ink)">11</text><text x="54" y="571" text-anchor="start" font-size="11.5" fill="var(--ink)">Rearrange it from five viewpoints</text></a></svg></figure>

The method taught consists of seven steps. A diagram in the <a href="ai-ojt.html#fig-ai-ojt-uml" hreflang="ja">Japanese version</a> shows who carries out each step, what it is directed at and which page it leads to. The diagram below shows how the work was corrected and carried forward when a mismatch was noticed along the way. A glance at them is enough for now. Chapter 9 explains the names of the steps and how the fixes are made in the loops.

<div class="fig-thumbs">

<p class="fig-title"><b>On noticing a mismatch, fix from the small loop first, then return to the line and move on</b> <a class="info-i" href="#oj-fig-loops" aria-label="How to read the diagram “On noticing a mismatch, fix from the small loop first, then return to the line and move on”"></a></p>

<figure class="glow-card reader-figure" id="oj-loops-thumb" data-zoom data-zoom-title="On noticing a mismatch, fix from the small loop first, then return to the line and move on"><div><svg class="fig-wide" viewBox="0 0 660 470" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="From As-Is (the current state) at the lower left, a line rises diagonally to To-Be (where one wants to be) at the upper right. Somewhere on the way, a mismatch is noticed. Three loops leave that point and return to it. The small loop, 1, is fixing the design: fixing within the set method. If the same mismatch remains after the fix, one moves to the middle loop, 2, reviewing the design method, and fixes the methods and the ways of checking. If it still remains, one moves to the large loop, 3, reviewing how to review, and fixes how the method in 2 is made. The loops continue further in the same form. Once it is fixed, one goes back to the line and moves on again. The To-Be may also move; then, from the point of noticing, one heads for the To-Be that has moved."><defs><marker id="atl-w-ink" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="11" markerHeight="11" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0L10 5L0 10z" fill="var(--ink)"/></marker><marker id="atl-w-gold" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="12" markerHeight="12" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0L10 5L0 10z" fill="var(--gold)"/></marker><marker id="atl-w-navy" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="12" markerHeight="12" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0L10 5L0 10z" fill="var(--navy)"/></marker><marker id="atl-w-plum" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="12" markerHeight="12" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0L10 5L0 10z" fill="color-mix(in srgb, var(--navy) 50%, var(--coral))"/></marker><marker id="atl-w-coral" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="12" markerHeight="12" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0L10 5L0 10z" fill="var(--coral)"/></marker><marker id="atl-w-mid" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0L10 5L0 10z" fill="var(--mid)"/></marker></defs><g fill="none" stroke="var(--ink)" stroke-width="2"><path d="M40 342L161 281.5" marker-end="url(#atl-w-ink)"/><path d="M161 281.5L260 232"/><path d="M260 232L590 67" stroke-dasharray="6 5" marker-end="url(#atl-w-ink)"/></g><g fill="none" stroke="var(--coral)" stroke-width="2.6"><path d="M260 232A98 98 0 1 1 206.1 327.5" marker-end="url(#atl-w-coral)"/><path d="M206.1 327.5A98 98 0 0 1 260 232"/></g><g fill="none" stroke="color-mix(in srgb, var(--navy) 50%, var(--coral))" stroke-width="2.6"><path d="M260 232A66 66 0 1 1 223.7 296.3" marker-end="url(#atl-w-plum)"/><path d="M223.7 296.3A66 66 0 0 1 260 232"/></g><g fill="none" stroke="var(--navy)" stroke-width="2.6"><path d="M260 232A36 36 0 1 1 240.2 267.1" marker-end="url(#atl-w-navy)"/><path d="M240.2 267.1A36 36 0 0 1 260 232"/></g><g fill="none" stroke="var(--gold)"><path d="M260 232L368 56" stroke-width="2.4" marker-end="url(#atl-w-gold)"/><path d="M560 72Q500 44 456 46" stroke-width="2" stroke-dasharray="6 4" marker-end="url(#atl-w-gold)"/></g><circle cx="40" cy="342" r="5" fill="var(--ink)"/><circle cx="260" cy="232" r="8" fill="var(--gold)"/><rect x="424" y="226" width="232" height="54" rx="8" fill="color-mix(in srgb, var(--navy) 8%, var(--white))" stroke="var(--navy)" stroke-width="1.6"/><text x="466" y="248.0" font-size="15" font-weight="500" fill="var(--navy)">Fix the design</text><text x="466" y="268.0" font-size="13" fill="var(--mid)">Fix within the set method</text><path d="M446 284V305" stroke="var(--mid)" stroke-width="1.6" marker-end="url(#atl-w-mid)"/><text x="466" y="299.0" font-size="13" fill="var(--ink)">If the same mismatch remains</text><rect x="424" y="308" width="232" height="54" rx="8" fill="color-mix(in srgb, color-mix(in srgb, var(--navy) 50%, var(--coral)) 8%, var(--white))" stroke="color-mix(in srgb, var(--navy) 50%, var(--coral))" stroke-width="1.6"/><text x="466" y="330.0" font-size="14" font-weight="500" fill="color-mix(in srgb, var(--navy) 50%, var(--coral))">Review the design method</text><text x="466" y="350.0" font-size="13" fill="var(--mid)">Fix methods and checks</text><path d="M446 366V387" stroke="var(--mid)" stroke-width="1.6" marker-end="url(#atl-w-mid)"/><text x="466" y="381.0" font-size="13" fill="var(--ink)">If it still remains</text><rect x="424" y="390" width="232" height="54" rx="8" fill="color-mix(in srgb, var(--coral) 8%, var(--white))" stroke="var(--coral)" stroke-width="1.6"/><text x="466" y="412.0" font-size="15" font-weight="500" fill="var(--coral)">Review how to review</text><text x="466" y="432.0" font-size="13" fill="var(--mid)">Fix how 2’s method is made</text><path d="M446 449V467" stroke="var(--mid)" stroke-width="2.4" stroke-linecap="round" stroke-dasharray="0 7"/><text x="466" y="463" font-size="13" fill="var(--mid)">Continues in the same form</text><circle cx="347.7" cy="407.3" r="11" fill="var(--coral)"/><text x="347.7" y="412.3" text-anchor="middle" font-size="14" font-weight="500" fill="var(--white)">3</text><circle cx="319" cy="350.1" r="11" fill="color-mix(in srgb, var(--navy) 50%, var(--coral))"/><text x="319" y="355.1" text-anchor="middle" font-size="14" font-weight="500" fill="var(--white)">2</text><circle cx="292.2" cy="296.4" r="11" fill="var(--navy)"/><text x="292.2" y="301.4" text-anchor="middle" font-size="14" font-weight="500" fill="var(--white)">1</text><circle cx="446" cy="253" r="11" fill="var(--navy)"/><text x="446" y="258" text-anchor="middle" font-size="14" font-weight="500" fill="var(--white)">1</text><circle cx="446" cy="335" r="11" fill="color-mix(in srgb, var(--navy) 50%, var(--coral))"/><text x="446" y="340" text-anchor="middle" font-size="14" font-weight="500" fill="var(--white)">2</text><circle cx="446" cy="417" r="11" fill="var(--coral)"/><text x="446" y="422" text-anchor="middle" font-size="14" font-weight="500" fill="var(--white)">3</text><text x="22" y="368" font-size="15" font-weight="500" fill="var(--ink)">As-Is</text><text x="22" y="386" font-size="13" fill="var(--mid)">Current state</text><text x="650" y="50" font-size="15" font-weight="500" text-anchor="end" fill="var(--ink)">To-Be</text><text x="650" y="32" font-size="13" text-anchor="end" fill="var(--mid)">Where one wants to be</text><text x="112" y="274" font-size="14" font-weight="500" text-anchor="end" fill="var(--ink)">Move on</text><text x="246" y="185" font-size="13" text-anchor="end" fill="var(--mid)">Somewhere on the way</text><text x="246" y="204" font-size="15" font-weight="500" text-anchor="end" fill="var(--gold)">a mismatch is noticed</text><text x="372" y="26" font-size="15" font-weight="500" text-anchor="middle" fill="var(--gold)">The To-Be that moved</text><text x="372" y="44" font-size="13" text-anchor="middle" fill="var(--mid)">The destination may move</text><text x="378" y="200" font-size="14" font-weight="500" fill="var(--ink)">Once fixed, back to the line and on</text></svg><svg class="fig-narrow" viewBox="0 0 300 592" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="From As-Is (the current state) at the lower left, a line rises diagonally to To-Be (where one wants to be) at the upper right. Somewhere on the way, a mismatch is noticed. Three loops leave that point and return to it. The small loop, 1, is fixing the design: fixing within the set method. If the same mismatch remains after the fix, one moves to the middle loop, 2, reviewing the design method, and fixes the methods and the ways of checking. If it still remains, one moves to the large loop, 3, reviewing how to review, and fixes how the method in 2 is made. The loops continue further in the same form. Once it is fixed, one goes back to the line and moves on again. The To-Be may also move; then, from the point of noticing, one heads for the To-Be that has moved."><defs><marker id="atl-n-ink" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="11" markerHeight="11" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0L10 5L0 10z" fill="var(--ink)"/></marker><marker id="atl-n-gold" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="12" markerHeight="12" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0L10 5L0 10z" fill="var(--gold)"/></marker><marker id="atl-n-navy" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="12" markerHeight="12" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0L10 5L0 10z" fill="var(--navy)"/></marker><marker id="atl-n-plum" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="12" markerHeight="12" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0L10 5L0 10z" fill="color-mix(in srgb, var(--navy) 50%, var(--coral))"/></marker><marker id="atl-n-coral" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="12" markerHeight="12" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0L10 5L0 10z" fill="var(--coral)"/></marker><marker id="atl-n-mid" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0L10 5L0 10z" fill="var(--mid)"/></marker></defs><g fill="none" stroke="var(--ink)" stroke-width="2"><path d="M20 254L69.1 220.3" marker-end="url(#atl-n-ink)"/><path d="M69.1 220.3L109.3 192.8"/><path d="M109.3 192.8L268 84" stroke-dasharray="6 5" marker-end="url(#atl-n-ink)"/></g><g fill="none" stroke="var(--coral)" stroke-width="2.6"><path d="M109.3 192.8A74 74 0 1 1 78.9 269.8" marker-end="url(#atl-n-coral)"/><path d="M78.9 269.8A74 74 0 0 1 109.3 192.8"/></g><g fill="none" stroke="color-mix(in srgb, var(--navy) 50%, var(--coral))" stroke-width="2.6"><path d="M109.3 192.8A50 50 0 1 1 88.7 244.8" marker-end="url(#atl-n-plum)"/><path d="M88.7 244.8A50 50 0 0 1 109.3 192.8"/></g><g fill="none" stroke="var(--navy)" stroke-width="2.6"><path d="M109.3 192.8A28 28 0 1 1 97.8 221.9" marker-end="url(#atl-n-navy)"/><path d="M97.8 221.9A28 28 0 0 1 109.3 192.8"/></g><g fill="none" stroke="var(--gold)"><path d="M109.3 192.8L150 52" stroke-width="2.4" marker-end="url(#atl-n-gold)"/><path d="M250 86Q215 66 176 54" stroke-width="2" stroke-dasharray="6 4" marker-end="url(#atl-n-gold)"/></g><circle cx="20" cy="254" r="5" fill="var(--ink)"/><circle cx="109.3" cy="192.8" r="8" fill="var(--gold)"/><rect x="1" y="346" width="298" height="54" rx="8" fill="color-mix(in srgb, var(--navy) 8%, var(--white))" stroke="var(--navy)" stroke-width="1.6"/><text x="43" y="368.0" font-size="15" font-weight="500" fill="var(--navy)">Fix the design</text><text x="43" y="388.0" font-size="13" fill="var(--mid)">Fix within the set method</text><path d="M23 404V425" stroke="var(--mid)" stroke-width="1.6" marker-end="url(#atl-n-mid)"/><text x="43" y="419.0" font-size="13" fill="var(--ink)">If the same mismatch remains</text><rect x="1" y="428" width="298" height="54" rx="8" fill="color-mix(in srgb, color-mix(in srgb, var(--navy) 50%, var(--coral)) 8%, var(--white))" stroke="color-mix(in srgb, var(--navy) 50%, var(--coral))" stroke-width="1.6"/><text x="43" y="450.0" font-size="14" font-weight="500" fill="color-mix(in srgb, var(--navy) 50%, var(--coral))">Review the design method</text><text x="43" y="470.0" font-size="13" fill="var(--mid)">Fix methods and checks</text><path d="M23 486V507" stroke="var(--mid)" stroke-width="1.6" marker-end="url(#atl-n-mid)"/><text x="43" y="501.0" font-size="13" fill="var(--ink)">If it still remains</text><rect x="1" y="510" width="298" height="54" rx="8" fill="color-mix(in srgb, var(--coral) 8%, var(--white))" stroke="var(--coral)" stroke-width="1.6"/><text x="43" y="532.0" font-size="15" font-weight="500" fill="var(--coral)">Review how to review</text><text x="43" y="552.0" font-size="13" fill="var(--mid)">Fix how 2’s method is made</text><path d="M23 569V587" stroke="var(--mid)" stroke-width="2.4" stroke-linecap="round" stroke-dasharray="0 7"/><text x="43" y="583" font-size="13" fill="var(--mid)">Continues in the same form</text><circle cx="193" cy="314.9" r="11" fill="var(--coral)"/><text x="193" y="319.9" text-anchor="middle" font-size="14" font-weight="500" fill="var(--white)">3</text><circle cx="165.8" cy="275.3" r="11" fill="color-mix(in srgb, var(--navy) 50%, var(--coral))"/><text x="165.8" y="280.3" text-anchor="middle" font-size="14" font-weight="500" fill="var(--white)">2</text><circle cx="140.9" cy="239" r="11" fill="var(--navy)"/><text x="140.9" y="244" text-anchor="middle" font-size="14" font-weight="500" fill="var(--white)">1</text><circle cx="23" cy="373" r="11" fill="var(--navy)"/><text x="23" y="378" text-anchor="middle" font-size="14" font-weight="500" fill="var(--white)">1</text><circle cx="23" cy="455" r="11" fill="color-mix(in srgb, var(--navy) 50%, var(--coral))"/><text x="23" y="460" text-anchor="middle" font-size="14" font-weight="500" fill="var(--white)">2</text><circle cx="23" cy="537" r="11" fill="var(--coral)"/><text x="23" y="542" text-anchor="middle" font-size="14" font-weight="500" fill="var(--white)">3</text><text x="4" y="280" font-size="15" font-weight="500" fill="var(--ink)">As-Is</text><text x="4" y="297" font-size="12" fill="var(--mid)">Current state</text><text x="298" y="69" font-size="15" font-weight="500" text-anchor="end" fill="var(--ink)">To-Be</text><text x="298" y="36" font-size="13" text-anchor="end" fill="var(--mid)">Where one</text><text x="298" y="52" font-size="13" text-anchor="end" fill="var(--mid)">wants to be</text><text x="55" y="216" font-size="13" font-weight="500" text-anchor="end" fill="var(--ink)">Move on</text><text x="96" y="116" font-size="13" text-anchor="end" fill="var(--mid)">Somewhere</text><text x="96" y="132" font-size="13" text-anchor="end" fill="var(--mid)">on the way,</text><text x="96" y="150" font-size="15" font-weight="500" text-anchor="end" fill="var(--gold)">notice the</text><text x="96" y="168" font-size="15" font-weight="500" text-anchor="end" fill="var(--gold)">mismatch</text><text x="128" y="20" font-size="15" font-weight="500" text-anchor="middle" fill="var(--gold)">The To-Be that moved</text><text x="128" y="38" font-size="13" text-anchor="middle" fill="var(--mid)">The destination may move</text><text x="212" y="162" font-size="14" font-weight="500" fill="var(--ink)">Once fixed,</text><text x="212" y="180" font-size="14" font-weight="500" fill="var(--ink)">back to the</text><text x="212" y="198" font-size="14" font-weight="500" fill="var(--ink)">line, and on</text></svg></div><figcaption>The three loops when a mismatch is noticed</figcaption></figure>

</div>

<!--PART:Part 1|From the beginnings of Love-Driven Development to its becoming the entry point-->

<!--PARTLEAD-->

There is one main sequence. To write about <strong>Love-Driven Development</strong> (pjdhiro's view at the heart of the site), each concept needed was given a page of its own, the pages were connected with lines, and Love-Driven Development was placed at the top again to serve as the entry point. This article follows the work as it went when things went well, arranged in an order that is easy to follow. In practice, the work went back and forth. The failures that actually occurred are described in the folds for each scene. How the AI was taught is one way of looking at this sequence.

From here on, a page is called a “circle” and a relationship between pages a “line.” Words such as “point out” and “connect” at the beginning of the chapter titles are names given to the steps afterward. They can be passed over for now. Chapter 9 explains them together.

After each scene, the same scene is restated from another viewpoint. The viewpoints are introduced gradually. Each is added where the scene makes it easy to understand. Once added, a viewpoint continues to be used in later scenes wherever it applies.

<!--/PARTLEAD-->

## 1　Understand what it is — Curiosity about gravity, with no practical use in mind

<!--OPEN-->
<a id="oj-know"></a>

pjdhiro had been curious about gravity for a long time before the seven weeks began. This was gravity in the sense used in physics. They were studying it without any practical use in mind.

This curiosity led to Love-Driven Development. Love-Driven Development is a way of looking at things that seeks to go one step further in exploring why goals, motivation and conceiving arise. pjdhiro built it up from their own plain experience, so they call it a theory of plain experience.

## 2　Raise the contrast — “Love is like gravity” singled out Love-Driven Development

<!--OPEN-->
<a id="oj-contrast"></a>

Curiosity about gravity led to the realization that “Love is like gravity.” In the schematic diagram of this realization, the center of gravity stays still and cannot be seen from one's own side, yet it keeps everything around it revolving (in actual celestial bodies, the center also moves a little). The question is whether Love might have something like this about it too. Here, Love refers to more than romantic love.

What was settled there was a viewpoint: what drives people and projects. This site calls it the “<strong>driving source</strong>.” The concept singled out from this viewpoint was Love-Driven Development.

At first, Love-Driven Development was one long reader of about 33,000 characters. All this took place before the seven weeks began. The work of the seven weeks began with this one page.

Every part is written from the viewpoint of what drives it.

#### Adding a viewpoint: OJT for AI

The same scene can be described in other words. The first viewpoint is <strong>OJT for AI</strong>. OJT means teaching someone while doing the actual work. The focus is on what was handed over, what came back and how it was corrected.

In this scene, what was handed over was the viewpoint of looking at things from the driving source. It was conveyed in words and written down in the rules (a document setting out the agreements Claude reads at the start of the work). When Claude starts the next task, reading the rules makes it possible to start writing from the same viewpoint.

<details><summary>What went wrong in practice — The reader was restructured as a discussion of management studies</summary>

On November 9, Claude tried to restructure the reader as a discussion of management studies. pjdhiro was looking at the driving source, and management studies was one of the fields where it applied. So “Do not restructure it as a discussion of management studies” was added to the rules, and the reader returned to its original line of thought.

</details>

## 3　Point out — Writing the contents of the class called Love-Driven Development in one continuous stroke

<!--OPEN-->
<a id="oj-point"></a>

As the contents of Love-Driven Development were written out, words such as “reassurance,” “trust” and “conceiving” came up that needed to be explained first. pjdhiro took them out one by one as concepts. Each concept taken out became a page of its own.

Before they were singled out, they were <strong>one continuous whole</strong>. So the order in which they were singled out can also be traced along a single line. “<strong>One continuous stroke</strong>” refers to this sense.

<details id="oj-fig-cut" data-peek hidden><summary>How to read the figure: Circles singled out in one continuous stroke</summary>

- **Circles**: One for each page. The figure shows a selection of 17 pages. Love-Driven Development in the center was the first concept singled out.
- **Red dotted line**: The order in which the 16 surrounding pages came into being, from “Reassurance” on November 12 through December 11.
- **Provisional**: The positions of the circles and the order of pages created on the same day.

</details>

<figure class="glow-card reader-figure" data-zoom data-zoom-title="Circles singled out in one continuous stroke"><p class="fig-title"><b>Circles singled out in one continuous stroke</b> <a class="info-i" href="#oj-fig-cut" aria-label="How to read the figure “Circles singled out in one continuous stroke”"></a></p><svg xmlns="http://www.w3.org/2000/svg" class="fig-compact fig-w30" viewBox="0 0 450 510" role="img" aria-label="The concepts are circled and arranged on a plane, with a line tracing the order of the continuous stroke"><g stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.8" fill="none"></g><path d="M118 46C138 44 197 34 236 36C275 38 324 44 352 58C380 72 408 104 404 122C400 140 329 149 330 166C331 183 397 200 408 222C419 244 409 279 394 300C379 321 317 329 318 346C319 363 398 381 400 400C402 419 362 445 330 458C298 471 246 480 206 478C166 476 120 462 92 446C64 430 37 402 38 380C39 358 99 339 100 316C101 293 48 269 42 240C36 211 62 157 66 140" fill="none" style="stroke:var(--coral)" stroke-width="2.5" stroke-dasharray="7 5"/><ellipse cx="118" cy="46" rx="45" ry="18" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="118" y="51" text-anchor="middle" font-size="12" fill="var(--ink)">Reassurance</text><ellipse cx="236" cy="36" rx="32" ry="18" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="236" y="41" text-anchor="middle" font-size="12" fill="var(--ink)">Anxiety</text><ellipse cx="352" cy="58" rx="32" ry="18" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="352" y="63" text-anchor="middle" font-size="12" fill="var(--ink)">Defense</text><ellipse cx="404" cy="122" rx="35" ry="18" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="404" y="127" text-anchor="middle" font-size="12" fill="var(--ink)">Thinking</text><ellipse cx="330" cy="166" rx="39" ry="18" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="330" y="171" text-anchor="middle" font-size="12" fill="var(--ink)">Inference</text><ellipse cx="408" cy="222" rx="29" ry="18" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="408" y="227" text-anchor="middle" font-size="12" fill="var(--ink)">Shikan</text><ellipse cx="394" cy="300" rx="42" ry="18" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="394" y="305" text-anchor="middle" font-size="12" fill="var(--ink)">Conceiving</text><ellipse cx="318" cy="346" rx="38" ry="18" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="318" y="351" text-anchor="middle" font-size="12" fill="var(--ink)">Design</text><ellipse cx="400" cy="400" rx="42" ry="20" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="400" y="405" text-anchor="middle" font-size="12" fill="var(--ink)"><tspan x="400" dy="-6">Emotional</tspan><tspan x="400" dy="14">processing</tspan></text><ellipse cx="330" cy="458" rx="32" ry="18" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="330" y="463" text-anchor="middle" font-size="12" fill="var(--ink)">Emotion</text><ellipse cx="206" cy="478" rx="52" ry="18" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="206" y="483" text-anchor="middle" font-size="12" fill="var(--ink)">Project</text><ellipse cx="92" cy="446" rx="23" ry="18" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="92" y="451" text-anchor="middle" font-size="12" fill="var(--ink)">Plan</text><ellipse cx="38" cy="380" rx="23" ry="18" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="38" y="385" text-anchor="middle" font-size="12" fill="var(--ink)">Debt</text><ellipse cx="100" cy="316" rx="42" ry="18" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="100" y="321" text-anchor="middle" font-size="12" fill="var(--ink)"><tspan x="100" dy="-6">Trust in</tspan><tspan x="100" dy="14">knowledge</tspan></text><ellipse cx="42" cy="240" rx="32" ry="18" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="42" y="245" text-anchor="middle" font-size="12" fill="var(--ink)">Holding</text><ellipse cx="66" cy="140" rx="26" ry="18" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="66" y="145" text-anchor="middle" font-size="12" fill="var(--ink)">Trust</text><ellipse cx="208" cy="250" rx="94" ry="27" style="fill:var(--white);stroke:var(--coral)" stroke-width="2.5"/><text x="208" y="255" text-anchor="middle" font-size="15" fill="var(--ink)">Love-Driven Development</text></svg></figure>

Claude wrote the text on many of the pages. What pjdhiro handed over was the <strong>page structure</strong>, specifying which chapters to write and in what order, and the following three questions.

- Can it be pointed to as one thing?
- Can its properties and workings be stated?
- Does it connect with anything else?

#### Adding a viewpoint: Object orientation

The second viewpoint is <strong>object orientation</strong>. It began as a way of writing programs in which things are divided into groups and assembled. Each group is called a <strong>class</strong>. A class has <strong>things it has (properties)</strong> and <strong>things it does (methods)</strong>. Of the three questions above, what the second calls properties are the properties here, and its workings are the methods.

In this scene, each concept taken out is a class. For the class “Conceiving,” one property is the “driving source” (what drives that act of conceiving), and one method is “to conceive.” As the contents were written out, another concept came up, and it too became a class.

#### From the viewpoints so far

<strong>In terms of OJT for AI</strong>, what was handed over was a completed page as a model, the order of the chapters and the three questions. Claude was asked to make one page at a time, and each page was corrected. When the corrections were recorded in the model and the rules, Claude went on making pages with the same chapter structure.

The viewpoints themselves can also be seen as classes. In OJT for AI, the things it has include models and rules, and the things it does are “show,” “have someone try” and “correct.” From here on, after each scene is restated in prose, the things each viewpoint has and the things it does are brought together in a two-column table in a fold.

<details><summary>What went wrong in practice — One page swelled to about 200,000 characters</summary>

More text kept being added to the reader even as words were being singled out for pages of their own. By December 11, the single page had reached about 200,000 characters. That day, the chapter on trust was moved to a separate page. On December 13, chapters on creation, the unconscious and other subjects were moved to separate pages.

</details>

<details><summary>In summary — What each viewpoint had and did in this scene</summary>

<div class="tablefit ks-stack">
<table><thead><tr><th>Viewpoint</th><th>What it had (properties)</th><th>What it did (methods)</th></tr></thead><tbody><tr><td><strong>OJT for AI</strong></td><td>Model: a completed page. Rules: the order of the chapters and the three questions</td><td><strong>Show how it is done and have Claude try</strong>: Claude was asked to make one page at a time, and each page was corrected</td></tr><tr><td><strong>Object orientation</strong></td><td>Classes: each of the concepts taken out. Example of a property: the “driving source” of conceiving</td><td><strong>Write the contents</strong>: each concept that came up in the contents was also made into a class</td></tr></tbody></table>
</div>

</details>

<details><summary>Example of a request — The first page</summary>

Claude reconstructed the request below from the page structure at the time. In place of X, put a word you often use but get stuck on when you try to explain it to someone.

Please make a page titled “What is X?” Put the chapters in the following order.

1. How has it been described so far?
2. A provisional definition
3. How might different people take it?
4. What does it look like when these are placed side by side?
5. Questions still unresolved

Use only sources whose main text you have read and checked. Make it clear when something is a conjecture.

From the second page on, you can hand over the completed first page as a model.

</details>

## 4　Connect — UML was supposed to be “a simple edit”

<!--OPEN-->
<a id="oj-connect"></a>

Other circles appear in the contents of a circle. These relationships were made visible as lines.

The lines were drawn in <strong>UML</strong> (a standard notation for drawing diagrams of classes and their connections). pjdhiro later looked back on what they had expected before starting.

<strong>pjdhiro's look back (translated by Claude):</strong> I thought it would be a simple edit, just organizing the content using object orientation.<!--出どころ:発言 2026-12-23-->

In practice, editing alone was not enough. The work involved deciding, one page at a time, what to treat as a single group and what to connect it to.

Claude draws a diagram for one page at a time. pjdhiro checks whether the connections are right, then moves on to the next page.

<details id="oj-fig-line" data-peek hidden><summary>How to read the figure: The same circles after the lines were drawn</summary>

- **Lines**: The associations recorded in UML among these 17 pages as of December 24.
- **Circles without lines**: No associations had yet been recorded for these circles.

</details>

<figure class="glow-card reader-figure" data-zoom data-zoom-title="The same circles after the lines were drawn"><p class="fig-title"><b>The same circles after the lines were drawn</b> <a class="info-i" href="#oj-fig-line" aria-label="How to read the figure “The same circles after the lines were drawn”"></a></p><svg xmlns="http://www.w3.org/2000/svg" class="fig-compact fig-w30" viewBox="0 0 450 510" role="img" aria-label="Lines drawn between the same circles"><g stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.8" fill="none"><path d="M118 46L236 36"/><path d="M118 46L208 250"/><path d="M236 36L352 58"/><path d="M352 58L400 400"/><path d="M404 122L330 166"/><path d="M404 122L400 400"/><path d="M408 222L208 250"/><path d="M394 300L318 346"/><path d="M394 300L208 250"/><path d="M318 346L92 446"/><path d="M318 346L208 250"/><path d="M400 400L408 222"/><path d="M400 400L208 250"/><path d="M330 458L400 400"/><path d="M100 316L66 140"/><path d="M100 316L400 400"/><path d="M66 140L208 250"/></g><ellipse cx="118" cy="46" rx="45" ry="18" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="118" y="51" text-anchor="middle" font-size="12" fill="var(--ink)">Reassurance</text><ellipse cx="236" cy="36" rx="32" ry="18" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="236" y="41" text-anchor="middle" font-size="12" fill="var(--ink)">Anxiety</text><ellipse cx="352" cy="58" rx="32" ry="18" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="352" y="63" text-anchor="middle" font-size="12" fill="var(--ink)">Defense</text><ellipse cx="404" cy="122" rx="35" ry="18" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="404" y="127" text-anchor="middle" font-size="12" fill="var(--ink)">Thinking</text><ellipse cx="330" cy="166" rx="39" ry="18" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="330" y="171" text-anchor="middle" font-size="12" fill="var(--ink)">Inference</text><ellipse cx="408" cy="222" rx="29" ry="18" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="408" y="227" text-anchor="middle" font-size="12" fill="var(--ink)">Shikan</text><ellipse cx="394" cy="300" rx="42" ry="18" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="394" y="305" text-anchor="middle" font-size="12" fill="var(--ink)">Conceiving</text><ellipse cx="318" cy="346" rx="38" ry="18" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="318" y="351" text-anchor="middle" font-size="12" fill="var(--ink)">Design</text><ellipse cx="400" cy="400" rx="42" ry="20" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="400" y="405" text-anchor="middle" font-size="12" fill="var(--ink)"><tspan x="400" dy="-6">Emotional</tspan><tspan x="400" dy="14">processing</tspan></text><ellipse cx="330" cy="458" rx="32" ry="18" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="330" y="463" text-anchor="middle" font-size="12" fill="var(--ink)">Emotion</text><ellipse cx="206" cy="478" rx="52" ry="18" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="206" y="483" text-anchor="middle" font-size="12" fill="var(--ink)">Project</text><ellipse cx="92" cy="446" rx="23" ry="18" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="92" y="451" text-anchor="middle" font-size="12" fill="var(--ink)">Plan</text><ellipse cx="38" cy="380" rx="23" ry="18" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="38" y="385" text-anchor="middle" font-size="12" fill="var(--ink)">Debt</text><ellipse cx="100" cy="316" rx="42" ry="18" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="100" y="321" text-anchor="middle" font-size="12" fill="var(--ink)"><tspan x="100" dy="-6">Trust in</tspan><tspan x="100" dy="14">knowledge</tspan></text><ellipse cx="42" cy="240" rx="32" ry="18" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="42" y="245" text-anchor="middle" font-size="12" fill="var(--ink)">Holding</text><ellipse cx="66" cy="140" rx="26" ry="18" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="66" y="145" text-anchor="middle" font-size="12" fill="var(--ink)">Trust</text><ellipse cx="208" cy="250" rx="94" ry="27" style="fill:var(--white);stroke:var(--coral)" stroke-width="2.5"/><text x="208" y="255" text-anchor="middle" font-size="15" fill="var(--ink)">Love-Driven Development</text></svg></figure>

As the lines are drawn, some pairs turn up that cannot be connected as they are. A translator is placed between the two. This arrangement is called the <strong>Adapter pattern</strong>.

One page had already used this arrangement before the seven weeks began. It connected the ten schools of strategy distinguished by the management scholar Mintzberg to Love-Driven Development. Neither was rewritten. A table was placed between them listing what corresponded to the driving source in each school.

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="../reader/mintzberg-schools-en.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">Connecting Mintzberg's Schools to Driving Sources and the Flow of Creation</span><span class="reader-linkcard__sub">An example of an adapter. A table for each school and the places where it was unclear what fit where.</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/mintzberg-schools-en.html</span></span>
</a>
</div>

#### Adding a viewpoint: Test-driven development

The third viewpoint is <strong>test-driven development</strong>. This too began as a way of writing programs. In the original method, the conditions for getting it right (the test) are written first. The program is then built a little at a time so that it passes the test.

This article uses the term broadly for a way of proceeding in which one decision is made at a time, checked to see whether it is right, and what is learned guides the next decision.

In this scene, the decision concerns a line on one diagram. The connection is checked. If it is right, the work moves on to the next one. If it is wrong, the line is redrawn. Looking at all the lines together also serves as a check.

#### From the viewpoints so far

<strong>In terms of OJT for AI</strong>, what was handed over was the notation called UML and the question “Does it connect with anything else?” Claude makes one page, and pjdhiro looks it over and corrects it. Through this repetition, which things to connect to which is also conveyed little by little.

<strong>In terms of object orientation</strong>, this is the scene in which the relationships between classes were written down. These relationships include “This is a kind of that” and “This has that.”

<details><summary>What went wrong in practice — The diagrams had a consistent form, but the concepts were unconnected</summary>

On December 17, after trying it one page at a time, Claude added diagrams to the remaining 37 pages in one batch that same day. The diagrams were neatly laid out.

But when all the lines were brought together the next day, the lines representing “This is a kind of that” hardly connected any of the site's concepts to one another. Of the 18 lines, 3 connected concepts on the site to one another. The remaining 15 led to different words. There were also 16 lines leading to Love-Driven Development at the center, but their destination, Love-Driven Development, had been left out of the diagram.

The question “Does it connect with anything else?” had been handed over, but Claude had not checked whether the connections worked. Love-Driven Development was added to the diagram. The work was no longer entrusted to Claude in batches, and the pages went back to being checked one at a time.

</details>

<details><summary>In summary — What each viewpoint had and did in this scene</summary>

<div class="tablefit ks-stack">
<table><thead><tr><th>Viewpoint</th><th>What it had (properties)</th><th>What it did (methods)</th></tr></thead><tbody><tr><td><strong>OJT for AI</strong></td><td>Notation: UML. Rule: the question “Does it connect with anything else?”</td><td><strong>Have Claude try and correct the result</strong>: Claude was asked to draw a diagram for one page at a time</td></tr><tr><td><strong>Object orientation</strong></td><td>Relationships between classes: “This is a kind of that” and “This has that”</td><td><strong>Write down the relationships</strong>: they were drawn as lines in UML</td></tr><tr><td><strong>Test-driven development</strong></td><td>What was decided: a line on one diagram. Test: is the connection right?</td><td><strong>Check one at a time</strong>: if it is right, move on to the next one. If it is wrong, redraw the line</td></tr></tbody></table>
</div>

</details>

## 5　Name — When a line gets a name, it becomes a sentence

<!--OPEN-->
<a id="oj-name"></a>

Give each line a name. The name of the line puts into words how another circle that appears inside a circle relates to it there. For example, conceiving has a property called the “driving source.” This means what drives the conceiving. The value of that property can be what pjdhiro wants to call Love.

Drawn as a line, this is the first row of the following table. It can be read as “The driving source of conceiving can be what pjdhiro wants to call Love.”

<div class="tablefit ks-stack">
<table><thead><tr><th>Circle</th><th>Name of the line</th><th>Circle</th></tr></thead><tbody><tr><td>Conceiving</td><td>Driving source</td><td>What pjdhiro wants to call Love</td></tr><tr><td>Project design</td><td>What its form and way of proceeding are designed for</td><td>Project</td></tr></tbody></table>
</div>

How to tell a good name from one that falls short was written into the rules. A program (a check) was put in place to flag departures from the rules.

#### Adding a viewpoint: Knowledge management

The fourth viewpoint is <strong>knowledge management</strong>. It means organizing the knowledge in one person's head so that others can use it too. Knowledge that has become second nature and is hard to put into words is called <strong>tacit knowledge</strong>. Putting it into words is called <strong>externalization</strong>.

In this scene, what had been in someone's head about “how things connect” was put into words, one line at a time. A line for which no words come to mind shows where understanding is still missing.

#### From the viewpoints so far

<strong>In terms of OJT for AI</strong>, what was handed over was the rules for writing names and the check.

<strong>In terms of object orientation</strong>, the name of a line shows which property of one class holds another class. Conceiving, for example, can have what pjdhiro wants to call Love as its “driving source.”

<strong>In terms of test-driven development</strong>, the criteria for getting it right are written into the rules in advance. Starting with the next line written, the check compares each line against those criteria. In Chapter 4, a person looked and checked. Here, the answer written down in advance becomes the test. This site calls this “test-driven development where the answer decided in advance is the test.”

<details><summary>What went wrong in practice — Directions to pages got mixed in with the names of lines</summary>

Among the names Claude wrote for the lines were directions to pages, such as “the central reader.” With names like these, the relationship between the two concepts is hard to read. On December 24, the names were rewritten to express relationships between concepts, such as “ideas about emotional processing flow into it.” The rules and the check were put in place then.

</details>

<details><summary>In summary — What each viewpoint had and what it did in this scene</summary>

<div class="tablefit ks-stack">
<table><thead><tr><th>Viewpoint</th><th>What it had (properties)</th><th>What it did (methods)</th></tr></thead><tbody><tr><td><strong>OJT for AI</strong></td><td>Rules: how to write the names of lines. A check that flags departures from the rules</td><td><strong>Explain it in words</strong>: handed it over in a form that could be read again during the next task</td></tr><tr><td><strong>Object orientation</strong></td><td>A property of conceiving: driving source</td><td><strong>Name the property</strong>: wrote down what role another class had within the class</td></tr><tr><td><strong>Test-driven development</strong></td><td>Test: how to tell the difference, written down first (the answer decided in advance)</td><td><strong>Check against the answer</strong>: the check flags departures from the rules for writing names</td></tr><tr><td><strong>Knowledge management</strong></td><td>What was in someone's head about “how things connect”</td><td><strong>Externalization</strong>: put it into words, one line at a time</td></tr></tbody></table>
</div>

</details>

## 6　Repeat — Give similar lines a single name

<!--OPEN-->
<a id="oj-repeat"></a>

Pointing out, connecting and naming take more than one pass. Repeat the cycle each time a page is added.

Similar lines turn up as the cycle repeats. Lines ran from several pages to the same place, each worded a little differently. For example, the pages on conceiving, planning and other topics all had lines with different names leading to the same point about stages of ego development: “Even the same words are received differently depending on a person's stage of development.”

Since the lines all said the same thing, they were given a single name.

<details id="oj-fig-merge" data-peek hidden><summary>How to read the diagram: Give similar lines a single name</summary>

- **Top and bottom**: Before and after the revision on December 23.
- **Pages shown**: Four of the seven pages where overlapping lines were removed and replaced with a single name.
- **Project mgmt.**: The page on “Project Management.”
- **Stages of ego development**: A way of looking at differences in what can be seen as an object by dividing them into stages. All four pages had lines leading here on the question “Might even the same words be received differently depending on the stage?”
- **Reception by stage**: The shared name put in place after the lines with different names were removed. The name of the page on stages of ego development stayed the same.

</details>

<figure class="glow-card reader-figure" data-zoom data-zoom-title="Give similar lines a single name"><p class="fig-title"><b>Give similar lines a single name</b> <a class="info-i" href="#oj-fig-merge" aria-label="How to read the diagram “Give similar lines a single name”"></a></p><svg xmlns="http://www.w3.org/2000/svg" class="fig-compact fig-w30" viewBox="0 0 450 480" role="img" aria-label="Before the revision, one line ran from each of four circles to the stages of ego development. The lines had similar wording. After the revision, the four circles connect to a single name, Reception by stage."><text x="10" y="18" font-size="13" font-weight="700" fill="var(--ink)">Before the revision</text><g stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"><path d="M58 50H306L372 119"/><path d="M58 96H306L372 119"/><path d="M58 142H306L372 119"/><path d="M58 188H306L372 119"/></g><ellipse cx="58" cy="50" rx="48" ry="18" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="58" y="55" text-anchor="middle" font-size="13" fill="var(--ink)">Conceiving</text><text x="116" y="44" font-size="12" fill="var(--ink)">Reach varies with how time is seen</text><ellipse cx="58" cy="96" rx="48" ry="18" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="58" y="101" text-anchor="middle" font-size="13" fill="var(--ink)">Planning</text><text x="116" y="90" font-size="12" fill="var(--ink)">Sounds different at each stage</text><ellipse cx="58" cy="142" rx="48" ry="18" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="58" y="147" text-anchor="middle" font-size="13" fill="var(--ink)">Project</text><text x="116" y="136" font-size="12" fill="var(--ink)">Word is received differently by stage</text><ellipse cx="58" cy="188" rx="48" ry="18" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="58" y="193" text-anchor="middle" font-size="13" fill="var(--ink)">Project mgmt.</text><text x="116" y="182" font-size="12" fill="var(--ink)">Words are received differently</text><ellipse cx="385" cy="119" rx="60" ry="18" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="385" y="124" text-anchor="middle" font-size="13" fill="var(--ink)"><tspan x="385" dy="-6">Stages of ego</tspan><tspan x="385" dy="14">development</tspan></text><text x="10" y="258" font-size="13" font-weight="700" fill="var(--ink)">After the revision</text><g stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"><path d="M58 290H220L330 359"/><path d="M58 336H220L330 359"/><path d="M58 382H220L330 359"/><path d="M58 428H220L330 359"/></g><ellipse cx="58" cy="290" rx="48" ry="18" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="58" y="295" text-anchor="middle" font-size="13" fill="var(--ink)">Conceiving</text><ellipse cx="58" cy="336" rx="48" ry="18" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="58" y="341" text-anchor="middle" font-size="13" fill="var(--ink)">Planning</text><ellipse cx="58" cy="382" rx="48" ry="18" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="58" y="387" text-anchor="middle" font-size="13" fill="var(--ink)">Project</text><ellipse cx="58" cy="428" rx="48" ry="18" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="58" y="433" text-anchor="middle" font-size="13" fill="var(--ink)">Project mgmt.</text><ellipse cx="345" cy="359" rx="82" ry="18" style="fill:var(--white);stroke:var(--coral)" stroke-width="1.5"/><text x="345" y="364" text-anchor="middle" font-size="13" fill="var(--ink)">Reception by stage</text></svg></figure>

How to tell which lines to group under one name and which to keep was written into the rules and handed over to Claude. Group together lines that say the same thing as lines on other pages. Keep lines that say something specific to that concept.

Repetition reduces the number of lines as well as adding to it. This also brings into view the circles where lines come together.

#### From the viewpoints so far

<strong>In terms of OJT for AI</strong>, the revision was put into words that could be used again on the next task and handed over. What was handed over was how to tell which lines to group together and which to keep.

<strong>In terms of object orientation</strong>, the same relationship had been written in slightly different words in several classes. These were brought together so that the same thing would only have to be written once.

<strong>In terms of knowledge management</strong>, when the same thing is scattered across different places in different words, it looks like several separate topics to the reader. Giving them a single name makes it clear that they are the same topic.

In this scene, it was hard to single out anything that clearly corresponded to test-driven development.

<details><summary>In summary — What each viewpoint had and what it did in this scene</summary>

<div class="tablefit ks-stack">
<table><thead><tr><th>Viewpoint</th><th>What it had (properties)</th><th>What it did (methods)</th></tr></thead><tbody><tr><td><strong>OJT for AI</strong></td><td>Rules: how to tell which lines to group together and which to keep</td><td><strong>Explain it in words</strong>: put a single revision into words that could be used again and handed them over</td></tr><tr><td><strong>Object orientation</strong></td><td>The same relationship scattered across several classes</td><td><strong>Bring together</strong>: made it unnecessary to write the same relationship many times</td></tr><tr><td><strong>Knowledge management</strong></td><td>The same thing written in different words here and there</td><td><strong>Organize</strong>: gave it a single name throughout</td></tr></tbody></table>
</div>

</details>

## 7　Lift — Put what feels right on top and reconnect the rest

<!--OPEN-->
<a id="oj-lift"></a>

The circles where lines came together provided a clue. What went at the top of the site as a whole was Love-Driven Development, the concept singled out at the beginning. It was the circle where the most UML lines came together.

The number of lines alone does not decide what goes at the top. The decision comes after trying it there and seeing whether it feels right.

<details id="oj-fig-lift" data-peek hidden><summary>How to read the diagram: Put Love-Driven Development at the top</summary>

- **Lower circles**: Four of the 40 pages directly connected to Love-Driven Development in the December 29 diagram.
- **Solid lines**: Lines from what was put at the top to what hangs below it.
- **Dotted lines**: Horizontal lines connecting the items below to one another. The words are the names given to the UML lines.
- **Shikan (stopping and seeing)**: A practice of quieting the mind and seeing things as they are.

</details>

<figure class="glow-card reader-figure" data-zoom data-zoom-title="Put Love-Driven Development at the top"><p class="fig-title"><b>Put Love-Driven Development at the top</b> <a class="info-i" href="#oj-fig-lift" aria-label="How to read the diagram “Put Love-Driven Development at the top”"></a></p><svg xmlns="http://www.w3.org/2000/svg" class="fig-compact fig-w30" viewBox="0 0 450 224" role="img" aria-label="Love-Driven Development is at the top. Four items hang below it: trust, psychological safety, emotional processing and shikan (stopping and seeing). The three dotted lines connecting the four items below are named Between team and pair, Can one say what one thinks? and Actions that settle and notice."><g stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"><path d="M225 32L54 128"/><path d="M225 32L168 128"/><path d="M225 32L282 128"/><path d="M225 32L396 128"/></g><g stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" stroke-dasharray="5 4" fill="none"><path d="M54 146Q111 196 156 146"/><path d="M180 146Q225 232 270 146"/><path d="M294 146Q339 196 396 146"/></g><ellipse cx="225" cy="32" rx="92" ry="18" style="fill:var(--white);stroke:var(--coral)" stroke-width="1.5"/><text x="225" y="37" text-anchor="middle" font-size="13" fill="var(--ink)">Love-Driven Development</text><ellipse cx="54" cy="128" rx="50" ry="18" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="54" y="133" text-anchor="middle" font-size="13" fill="var(--ink)">Trust</text><ellipse cx="168" cy="128" rx="50" ry="18" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="168" y="133" text-anchor="middle" font-size="13" fill="var(--ink)"><tspan x="168" dy="-6">Psychological</tspan><tspan x="168" dy="14">safety</tspan></text><ellipse cx="282" cy="128" rx="50" ry="18" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="282" y="133" text-anchor="middle" font-size="13" fill="var(--ink)"><tspan x="282" dy="-6">Emotional</tspan><tspan x="282" dy="14">processing</tspan></text><ellipse cx="396" cy="128" rx="50" ry="18" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="396" y="133" text-anchor="middle" font-size="13" fill="var(--ink)">Shikan</text><text x="92" y="192" text-anchor="middle" font-size="12" fill="var(--ink)">Between team and pair</text><text x="225" y="212" text-anchor="middle" font-size="12" fill="var(--ink)">Can one say what one thinks?</text><text x="350" y="192" text-anchor="middle" font-size="12" fill="var(--ink)">Actions that settle and notice</text></svg></figure>

The form of the page changed too. Love-Driven Development had been a long reader of about 200,000 characters at its longest. It became a contents page of about 25,000 characters. The main text of most chapters went onto separate pages, leaving the chapter titles, brief introductions and links to the destinations. This is the entry point.

Whether a first-time visitor can choose where to go from the chapter titles alone has yet to be checked.

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="../reader/project-pattern-facade-en.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">A Design Pattern for Projects: Facade</span><span class="reader-linkcard__sub">Questions to check when lifting something up, an example of handing over responsibility for a summer festival, and how to write a single entry page.</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/project-pattern-facade-en.html</span></span>
</a>
<a class="reader-linkcard glow-link" href="../reader/love-driven-dev-en.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">What I Want to Call Love-Driven Development β</span><span class="reader-linkcard__sub">The entry page after it was lifted up.</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/love-driven-dev-en.html</span></span>
</a>
</div>

#### Adding a viewpoint: The facade pattern

The fifth viewpoint is the <strong>Facade pattern</strong>. It is a way of building something by putting a single, simple entry point in front of complicated contents. This term too comes from software design. The entry point is called a <strong>facade</strong>.

In this scene, Love-Driven Development became the entry point. The pages with the contents remain as they were behind it.

Looking back, each scene from Chapter 1 onward turned out to be a step in making this entry point. Chapter 9 looks at those steps.

#### From the viewpoints so far

<strong>In terms of OJT for AI</strong>, what to put at the top was also written into the rules as a step: “Put what feels right on top.” A person looks and decides what feels right.

<strong>In terms of object orientation</strong>, Love-Driven Development became the topmost class. It contains classes such as trust, empathy and conceiving.

<strong>In terms of test-driven development</strong>, choose one term to put at the top, see whether it feels right, and decide what to do next. The answer cannot be written in advance. So here, unlike in Chapter 5, human judgment is the test, as it was in Chapter 4. This site calls this way of proceeding “naive test-driven development.”

<strong>In terms of knowledge management</strong>, the accumulated pages gained an entry point. It is where first-time visitors start looking for what they need.

<details><summary>What went wrong in practice — A term that did not fit and a step that left something out</summary>

There were other places besides Love-Driven Development where a term was chosen to go at the top. On the pages about abilities, “What Is Thinking?” initially served as the guide, with reasoning and other topics listed beneath it. Checking the definitions showed that thinking and the abilities of the brain did not mean the same thing. A grouping called “What has been considered an ability of the brain” was then created, and “What Is Thinking?” was moved beneath it.

The wording of the step also left something out at first. Claude wrote “Put the place where lines gather on top.” This reads as though counting the lines would settle the matter. After a review of the work records and a check with pjdhiro, the wording was changed on December 25 to “Put what feels right on top.”

</details>

<details><summary>In summary — What each viewpoint had and what it did in this scene</summary>

<div class="tablefit ks-stack">
<table><thead><tr><th>Viewpoint</th><th>What it had (properties)</th><th>What it did (methods)</th></tr></thead><tbody><tr><td><strong>OJT for AI</strong></td><td>Rules: the step worded as “Put what feels right on top”</td><td><strong>Explain it in words</strong>: put the method into words and handed it over</td></tr><tr><td><strong>Object orientation</strong></td><td>Topmost class: Love-Driven Development. What it contains: classes such as trust, empathy and conceiving</td><td><strong>Assemble</strong>: arranged it to contain other classes</td></tr><tr><td><strong>Test-driven development</strong></td><td>What was decided: the term to put at the top. Test: whether it feels right</td><td><strong>Choose one and check</strong>: try it there, and if it does not feel right, change what goes at the top</td></tr><tr><td><strong>Knowledge management</strong></td><td>The accumulated pages and their entry point</td><td><strong>Organize for use</strong>: made it possible for first-time visitors to look for what they need too</td></tr><tr><td><strong>Facade pattern</strong></td><td>Entry point (facade): Love-Driven Development. Contents behind it: the other pages</td><td><strong>Put an entry point in place</strong>: put what felt right on top and reconnected the others beneath it</td></tr></tbody></table>
</div>

</details>

## 8　Where things stand now — Checking the lines in the diagram and redrawing them

<!--OPEN-->
<a id="oj-now"></a>

In the “UML Overview Map” of December 29, after the seven weeks, Love-Driven Development was directly connected to 40 pages. The lines have continued to be redrawn since then.

<details id="oj-fig-overall" data-peek hidden><summary>How to read the diagram: UML Overview Map</summary>

- **Dots**: Each dot represents one page on a concept or a method.
- **Lines**: The associations written in UML for each page.
- **Center**: Within the set connected by lines, the class with the smallest total when the numbers of lines to follow to reach each of the other classes are added up. This is determined by calculation.
- **Inside and outside**: How many lines it takes to get there from the center. This is not a ranking by importance.
- **Current lines**: The diagram uses the lines that exist now, so the numbers may differ from those in the text.
- **Where else to see it**: A diagram built the same way also appears under “Find by word” on the site's first page (HOME).

</details>

<figure class="glow-card reader-figure"><p class="fig-title"><b>UML Overview Map</b> <a class="info-i" href="#oj-fig-overall" aria-label="How to read the diagram “UML Overview Map”"></a></p><div data-uml-overview-embed="uml"><p>The diagram appears on screens where JavaScript runs. The list of terms is in <a href="../reader/uml-overview-en.html">UML Overview Map - Contents</a>.</p></div></figure>

The site also has classes apart from those written in one continuous stroke to describe Love-Driven Development. These include explanations of how this site is built and how to collaborate with AI. At present, they are not connected to Love-Driven Development.

The diagram is now being used to find places where lines break off and lines that should not connect. The contents or the rules are then revised.

A <strong>rule for making connections</strong> has also been drawn up. A line is a candidate if the relationship can be stated in one sentence using only words from the main text of the pages. pjdhiro checks each pair and decides whether to draw the line. The lines in the diagram will change from here on.

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="../reader/uml-overview-en.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">UML Overview Map - Contents</span><span class="reader-linkcard__sub">A single diagram connecting pages on concepts and methods with lines.</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/uml-overview-en.html</span></span>
</a>
</div>

#### From the five viewpoints

<strong>In terms of OJT for AI</strong>, Claude proposes lines and pjdhiro decides whether to draw them. The whole task has yet to be entrusted to Claude.

<strong>In terms of object orientation</strong>, this is a scene in which all the classes and their relationships are viewed in a single diagram. It also shows which classes are still unconnected.

<strong>In terms of test-driven development</strong>, the rule for making connections is the answer written down first. Check the lines in the diagram against it and correct any that fall short.

<strong>In terms of knowledge management</strong>, knowledge that has been written down grows outdated if left as it is. Keep it usable by continuing to revise the connections.

<strong>In terms of the facade pattern</strong>, the work continues after the entry point is in place. Pages that cannot be reached from what was put at the top are being reconnected.

<details><summary>In summary — What each viewpoint had and what it did in this scene</summary>

<div class="tablefit ks-stack">
<table><thead><tr><th>Viewpoint</th><th>What it had (properties)</th><th>What it did (methods)</th></tr></thead><tbody><tr><td><strong>OJT for AI</strong></td><td>What was entrusted to Claude: proposing lines. What was left to pjdhiro: deciding whether to draw them</td><td><strong>Have Claude try it and check</strong>: pjdhiro looks at each pair and decides</td></tr><tr><td><strong>Object orientation</strong></td><td>All the classes and relationships</td><td><strong>Survey the whole</strong>: view it in a single diagram</td></tr><tr><td><strong>Test-driven development</strong></td><td>Test: the rule for making connections (the answer decided in advance) and the diagram</td><td><strong>Check against the answer</strong>: find places where lines break off and lines that should not connect</td></tr><tr><td><strong>Knowledge management</strong></td><td>All the connected pages</td><td><strong>Maintain</strong>: revise outdated connections and keep the pages usable</td></tr><tr><td><strong>Facade pattern</strong></td><td>What was put at the top and the circles still unconnected</td><td><strong>Return to “Connect”</strong>: reconnect the rest</td></tr></tbody></table>
</div>

</details>

<!--PART:Part 2|Looking back, it turned out to be a case of metadesign-->

## 9　So how was it made? — There was no plan, and the work went back and forth between two things

<!--OPEN-->
<a id="oj-made"></a>

The titles of Chapters 1–7 began with the names of steps, such as “Connect” and “Name.” Where did these names come from?

The site's HOME page has a diagram showing how project design proceeds, the project design flow. Around the time Love-Driven Development was put in place as an entry point, pjdhiro asked Claude about that diagram.

<strong>pjdhiro's question (translated by Claude):</strong> So how did I make that design flow?<!--出どころ:発言 2026-12-25-->

To answer this question, Claude looked back over the records of the work and drew a diagram of how the flow was made, checking with pjdhiro along the way. The project design flow is also one of the entry points placed in front of the complicated material behind it. When the process of making it was drawn out, the steps were the same as those taken in Chapters 1–7 to make Love-Driven Development an entry point. Here is the diagram.

<details id="oj-fig-make" data-peek hidden><summary>How to read the diagram: how the flow was made</summary>

- **Box with a navy border**: the first step.
- **Red boxes**: what the maker does. Except for the adapter, these became the names of the steps.
- **Red line**: the path of repetition. It became the sixth step, “Repeat.”
- **Dashed gold lines**: the paths back when a halt is noticed.
- **Adapter**: included under “Connect” in the steps.

</details>

<figure class="glow-card reader-figure"><p class="fig-title"><b>The design flow of the “project design flow”</b> <a class="info-i" href="#oj-fig-make" aria-label="How to read this flow diagram"></a></p><div><div class="df-scroll" style="overflow-x:auto;max-width:100%;-webkit-overflow-scrolling:touch"><svg class="df-svg" viewBox="0 0 340 684" role="img" aria-labelledby="dfm-t dfm-d" style="display:block;width:100%;min-width:0px;max-width:26rem;margin:0 auto;height:auto"><title id="dfm-t">The design flow of the “project design flow”</title><desc id="dfm-d">The flow of making a design flow. First, understand what it is. Next, reduce the noise and bring out the difference from the surroundings to raise the contrast. This is to put it into words. Then point out one important thing at a time, say what it is, and connect related things with lines. Sometimes things connect directly, and sometimes an adapter is placed between them to connect them by translating and interpreting. Once the connection is made, give the line the name of the relation. After naming it, go back to pointing out and repeat. Use the places where lines gather as a clue and put what feels right on top for now. For the rest, go back to connecting and connect them to what is on top. If something does not fit, go back to pointing out. Once the rest are connected, the design flow is complete. When something cannot be pointed out or connected, go back to understanding what it is. When the result does not feel right, go back to lifting and change what goes on top.</desc><style>.df-link:hover text,.df-link:focus text{text-decoration:underline}.df-link:focus{outline:none}.df-link:focus-visible text{text-decoration:underline;text-decoration-thickness:2px}</style><defs><marker id="dfm-ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0L10,5L0,10z" fill="var(--df-do, #c8402a)"/></marker><marker id="dfm-ah-ink" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="11" markerHeight="11" markerUnits="userSpaceOnUse" orient="auto"><path d="M0,0L10,5L0,10z" fill="var(--ink, #0f172a)"/></marker><marker id="dfm-ah-gold" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="11" markerHeight="11" markerUnits="userSpaceOnUse" orient="auto"><path d="M0,0L10,5L0,10z" fill="var(--gold, #8a7040)"/></marker><marker id="dfm-ah-coral" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="11" markerHeight="11" markerUnits="userSpaceOnUse" orient="auto"><path d="M0,0L10,5L0,10z" fill="var(--coral, #b04050)"/></marker></defs><rect x="34" y="1" width="196" height="54" rx="8" fill="color-mix(in srgb, var(--ink, #0f172a) 8%, var(--white, #fff))" stroke="var(--ink, #0f172a)" stroke-width="1.6"/><rect x="34" y="91" width="196" height="54" rx="8" fill="color-mix(in srgb, var(--coral, #b04050) 8%, var(--white, #fff))" stroke="var(--coral, #b04050)" stroke-width="1.6"/><rect x="34" y="181" width="196" height="54" rx="8" fill="color-mix(in srgb, var(--coral, #b04050) 8%, var(--white, #fff))" stroke="var(--coral, #b04050)" stroke-width="1.6"/><rect x="34" y="271" width="196" height="54" rx="8" fill="color-mix(in srgb, var(--coral, #b04050) 8%, var(--white, #fff))" stroke="var(--coral, #b04050)" stroke-width="1.6"/><rect x="140" y="359" width="156" height="54" rx="8" fill="color-mix(in srgb, var(--coral, #b04050) 8%, var(--white, #fff))" stroke="var(--coral, #b04050)" stroke-width="1.6"/><rect x="34" y="447" width="196" height="54" rx="8" fill="color-mix(in srgb, var(--coral, #b04050) 8%, var(--white, #fff))" stroke="var(--coral, #b04050)" stroke-width="1.6"/><rect x="34" y="537" width="196" height="54" rx="8" fill="color-mix(in srgb, var(--coral, #b04050) 8%, var(--white, #fff))" stroke="var(--coral, #b04050)" stroke-width="1.6"/><rect x="34" y="627" width="196" height="54" rx="8" fill="color-mix(in srgb, color-mix(in srgb, var(--navy, #2e3a6e) 50%, var(--coral, #b04050)) 8%, var(--white, #fff))" stroke="color-mix(in srgb, var(--navy, #2e3a6e) 50%, var(--coral, #b04050))" stroke-width="1.6"/><path d="M132 58V88" fill="none" stroke="var(--ink, #0f172a)" stroke-width="2.2" marker-end="url(#dfm-ah-ink)"/><path d="M132 148V178" fill="none" stroke="var(--ink, #0f172a)" stroke-width="2.2" marker-end="url(#dfm-ah-ink)"/><path d="M132 238V268" fill="none" stroke="var(--ink, #0f172a)" stroke-width="2.2" marker-end="url(#dfm-ah-ink)"/><path d="M132 504V534" fill="none" stroke="var(--ink, #0f172a)" stroke-width="2.2" marker-end="url(#dfm-ah-ink)"/><path d="M132 594V624" fill="none" stroke="var(--ink, #0f172a)" stroke-width="2.2" marker-end="url(#dfm-ah-ink)"/><path d="M68 328V444" fill="none" stroke="var(--ink, #0f172a)" stroke-width="2.2" marker-end="url(#dfm-ah-ink)"/><path d="M200 328V356" fill="none" stroke="var(--ink, #0f172a)" stroke-width="2.2" marker-end="url(#dfm-ah-ink)"/><path d="M200 416V444" fill="none" stroke="var(--ink, #0f172a)" stroke-width="2.2" marker-end="url(#dfm-ah-ink)"/><path d="M233 208H240Q248 208 248 200V44Q248 36 240 36H233" fill="none" stroke="var(--gold, #8a7040)" stroke-width="2.2" stroke-dasharray="6 4" marker-end="url(#dfm-ah-gold)"/><path d="M233 286H322Q330 286 330 278V26Q330 18 322 18H233" fill="none" stroke="var(--gold, #8a7040)" stroke-width="2.2" stroke-dasharray="6 4" marker-end="url(#dfm-ah-gold)"/><path d="M31 474H28Q20 474 20 466V224Q20 216 28 216H31" fill="none" stroke="var(--coral, #b04050)" stroke-width="2.2" marker-end="url(#dfm-ah-coral)"/><path d="M233 556H308Q316 556 316 548V320Q316 312 308 312H233" fill="none" stroke="var(--coral, #b04050)" stroke-width="2.2" marker-end="url(#dfm-ah-coral)"/><path d="M31 564H14Q6 564 6 556V208Q6 200 14 200H31" fill="none" stroke="var(--gold, #8a7040)" stroke-width="2.2" stroke-dasharray="6 4" marker-end="url(#dfm-ah-gold)"/><path d="M233 654H240Q248 654 248 646V588Q248 580 240 580H233" fill="none" stroke="var(--gold, #8a7040)" stroke-width="2.2" stroke-dasharray="6 4" marker-end="url(#dfm-ah-gold)"/><text x="46" y="24" font-size="16" font-weight="500" fill="var(--ink, #0f172a)">Understand what it is</text><text x="46" y="44" font-size="13" fill="currentColor">Pages on philosophy, etc.</text><text x="46" y="114" font-size="16" font-weight="500" fill="var(--coral, #b04050)">Raise the contrast</text><text x="46" y="134" font-size="13" fill="currentColor">Cut noise, show differences</text><text x="46" y="204" font-size="16" font-weight="500" fill="var(--coral, #b04050)">Point out</text><text x="46" y="224" font-size="13" fill="currentColor">Say what each thing is</text><text x="46" y="294" font-size="16" font-weight="500" fill="var(--coral, #b04050)">Connect</text><text x="46" y="314" font-size="13" fill="currentColor">Link related things with lines</text><text x="152" y="382" font-size="16" font-weight="500" fill="var(--coral, #b04050)">Adapter</text><text x="152" y="402" font-size="13" fill="currentColor">Translate and interpret</text><text x="46" y="470" font-size="16" font-weight="500" fill="var(--coral, #b04050)">Name</text><text x="46" y="490" font-size="13" fill="currentColor">Name the line for the relation</text><text x="46" y="560" font-size="16" font-weight="500" fill="var(--coral, #b04050)">Lift</text><text x="46" y="580" font-size="13" fill="currentColor">Put what feels right on top</text><text x="46" y="650" font-size="16" font-weight="500" fill="color-mix(in srgb, var(--navy, #2e3a6e) 50%, var(--coral, #b04050))">Design flow</text><text x="46" y="670" font-size="13" fill="currentColor">How to conceive, design, etc.</text><text x="256" y="114" font-size="13" fill="currentColor"><tspan x="256">Cannot</tspan><tspan x="256" dy="16.25">point out</tspan></text><text x="240" y="278" font-size="12" fill="currentColor">Cannot connect</text><text x="27" y="352" font-size="13" fill="currentColor"><tspan x="27">Re-</tspan><tspan x="27" dy="16.25">peat</tspan></text><text x="75" y="388" font-size="13" fill="currentColor"><tspan x="75">Connect</tspan><tspan x="75" dy="16.25">directly</tspan></text><text x="244" y="470" font-size="13" fill="currentColor"><tspan x="244">Connect the</tspan><tspan x="244" dy="16.25">rest to what</tspan><tspan x="244" dy="16.25">is on top</tspan></text><text x="14" y="524" font-size="13" fill="currentColor">Does not fit</text><text x="256" y="614" font-size="13" fill="currentColor"><tspan x="256">Does not</tspan><tspan x="256" dy="16.25">feel right</tspan></text></svg></div></div></figure>

Following the diagram yielded seven steps.

1. <strong>Understand what it is</strong>: get to know what you intend to write about and what is related to it. Come back here when you cannot point something out or cannot connect it.
2. <strong>Raise the contrast</strong>: decide where to look from and bring out the difference from the surroundings.
3. <strong>Point out</strong>: pick out one important thing, say what it is, and draw a circle around it.
4. <strong>Connect</strong>: draw lines between related circles.
5. <strong>Name</strong>: write the name of the relation on each line. Read the circle, line and circle in sequence, and they form a sentence.
6. <strong>Repeat</strong>: go through pointing out, connecting and naming once more.
7. <strong>Lift</strong>: put one thing that feels right on top and reconnect the other circles beneath it.

The scenes in this article were also arranged in the order of these steps. In practice, the work went back and forth, and the steps were named afterward.

From the start, the idea was to make a site with an entry point and to hand the structure and rules over to the AI as the work proceeded. But there was no plan for how to proceed.

Tracing the pages and the records of revisions, what was done comes down to two things.

- <strong>Defining concepts:</strong> decide what something is and what it has. These are the scenes in Chapters 2 and 3.
- <strong>Describing relations:</strong> use lines and words to write how two things are related. These are the scenes in Chapters 4 and 5. The adapter pattern also belongs here.

The two form a continuous process. As what something has is written down, another concept comes up. Trying to write how it relates to that concept brings the work back to deciding once again “what it is.”

“Repeat” is this movement back and forth. “Lift” also means putting one thing on top and going back and forth in the same way once more. The way the facade pattern works consists of repeatedly defining concepts and describing relations.

As the work went on, the way of making it also took shape. The next diagram shows how to make a fix when a mismatch is noticed on the way from the current state (As-Is) to where one wants to be (To-Be). If the small loop does not fix it, move to the next larger loop.

<details id="oj-fig-loops" data-peek hidden><summary>How to read the diagram: on noticing a mismatch, fix from the small loop first, then return to the line and move on</summary>

- **Diagonal line**: the path from the current state to where one wants to be. The solid line shows how far the work has come, and the dashed line shows the way ahead.
- **Point along the way**: where a mismatch was noticed (the difference between what was designed and what actually happened).
- **Size of the loop**: how much is reviewed. It does not indicate how long the review takes or how great its effect is.
- **Loops taken**: not all three loops are taken every time. If the small loop does the job, the work moves straight on.

</details>

<figure class="glow-card reader-figure"><p class="fig-title"><b>On noticing a mismatch, fix from the small loop first, then return to the line and move on</b> <a class="info-i" href="#oj-fig-loops" aria-label="How to read the diagram “On noticing a mismatch, fix from the small loop first, then return to the line and move on”"></a></p><svg class="fig-wide" viewBox="0 0 660 470" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="From As-Is (the current state) at the lower left, a line rises diagonally to To-Be (where one wants to be) at the upper right. Somewhere on the way, a mismatch is noticed. Three loops leave that point and return to it. The small loop, 1, is fixing the design: fixing within the set method. If the same mismatch remains after the fix, one moves to the middle loop, 2, reviewing the design method, and fixes the methods and the ways of checking. If it still remains, one moves to the large loop, 3, reviewing how to review, and fixes how the method in 2 is made. The loops continue further in the same form. Once it is fixed, one goes back to the line and moves on again. The To-Be may also move; then, from the point of noticing, one heads for the To-Be that has moved."><defs><marker id="atl-w-ink" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="11" markerHeight="11" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0L10 5L0 10z" fill="var(--ink)"/></marker><marker id="atl-w-gold" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="12" markerHeight="12" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0L10 5L0 10z" fill="var(--gold)"/></marker><marker id="atl-w-navy" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="12" markerHeight="12" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0L10 5L0 10z" fill="var(--navy)"/></marker><marker id="atl-w-plum" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="12" markerHeight="12" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0L10 5L0 10z" fill="color-mix(in srgb, var(--navy) 50%, var(--coral))"/></marker><marker id="atl-w-coral" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="12" markerHeight="12" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0L10 5L0 10z" fill="var(--coral)"/></marker><marker id="atl-w-mid" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0L10 5L0 10z" fill="var(--mid)"/></marker></defs><g fill="none" stroke="var(--ink)" stroke-width="2"><path d="M40 342L161 281.5" marker-end="url(#atl-w-ink)"/><path d="M161 281.5L260 232"/><path d="M260 232L590 67" stroke-dasharray="6 5" marker-end="url(#atl-w-ink)"/></g><g fill="none" stroke="var(--coral)" stroke-width="2.6"><path d="M260 232A98 98 0 1 1 206.1 327.5" marker-end="url(#atl-w-coral)"/><path d="M206.1 327.5A98 98 0 0 1 260 232"/></g><g fill="none" stroke="color-mix(in srgb, var(--navy) 50%, var(--coral))" stroke-width="2.6"><path d="M260 232A66 66 0 1 1 223.7 296.3" marker-end="url(#atl-w-plum)"/><path d="M223.7 296.3A66 66 0 0 1 260 232"/></g><g fill="none" stroke="var(--navy)" stroke-width="2.6"><path d="M260 232A36 36 0 1 1 240.2 267.1" marker-end="url(#atl-w-navy)"/><path d="M240.2 267.1A36 36 0 0 1 260 232"/></g><g fill="none" stroke="var(--gold)"><path d="M260 232L368 56" stroke-width="2.4" marker-end="url(#atl-w-gold)"/><path d="M560 72Q500 44 456 46" stroke-width="2" stroke-dasharray="6 4" marker-end="url(#atl-w-gold)"/></g><circle cx="40" cy="342" r="5" fill="var(--ink)"/><circle cx="260" cy="232" r="8" fill="var(--gold)"/><rect x="424" y="226" width="232" height="54" rx="8" fill="color-mix(in srgb, var(--navy) 8%, var(--white))" stroke="var(--navy)" stroke-width="1.6"/><text x="466" y="248.0" font-size="15" font-weight="500" fill="var(--navy)">Fix the design</text><text x="466" y="268.0" font-size="13" fill="var(--mid)">Fix within the set method</text><path d="M446 284V305" stroke="var(--mid)" stroke-width="1.6" marker-end="url(#atl-w-mid)"/><text x="466" y="299.0" font-size="13" fill="var(--ink)">If the same mismatch remains</text><rect x="424" y="308" width="232" height="54" rx="8" fill="color-mix(in srgb, color-mix(in srgb, var(--navy) 50%, var(--coral)) 8%, var(--white))" stroke="color-mix(in srgb, var(--navy) 50%, var(--coral))" stroke-width="1.6"/><text x="466" y="330.0" font-size="14" font-weight="500" fill="color-mix(in srgb, var(--navy) 50%, var(--coral))">Review the design method</text><text x="466" y="350.0" font-size="13" fill="var(--mid)">Fix methods and checks</text><path d="M446 366V387" stroke="var(--mid)" stroke-width="1.6" marker-end="url(#atl-w-mid)"/><text x="466" y="381.0" font-size="13" fill="var(--ink)">If it still remains</text><rect x="424" y="390" width="232" height="54" rx="8" fill="color-mix(in srgb, var(--coral) 8%, var(--white))" stroke="var(--coral)" stroke-width="1.6"/><text x="466" y="412.0" font-size="15" font-weight="500" fill="var(--coral)">Review how to review</text><text x="466" y="432.0" font-size="13" fill="var(--mid)">Fix how 2’s method is made</text><path d="M446 449V467" stroke="var(--mid)" stroke-width="2.4" stroke-linecap="round" stroke-dasharray="0 7"/><text x="466" y="463" font-size="13" fill="var(--mid)">Continues in the same form</text><circle cx="347.7" cy="407.3" r="11" fill="var(--coral)"/><text x="347.7" y="412.3" text-anchor="middle" font-size="14" font-weight="500" fill="var(--white)">3</text><circle cx="319" cy="350.1" r="11" fill="color-mix(in srgb, var(--navy) 50%, var(--coral))"/><text x="319" y="355.1" text-anchor="middle" font-size="14" font-weight="500" fill="var(--white)">2</text><circle cx="292.2" cy="296.4" r="11" fill="var(--navy)"/><text x="292.2" y="301.4" text-anchor="middle" font-size="14" font-weight="500" fill="var(--white)">1</text><circle cx="446" cy="253" r="11" fill="var(--navy)"/><text x="446" y="258" text-anchor="middle" font-size="14" font-weight="500" fill="var(--white)">1</text><circle cx="446" cy="335" r="11" fill="color-mix(in srgb, var(--navy) 50%, var(--coral))"/><text x="446" y="340" text-anchor="middle" font-size="14" font-weight="500" fill="var(--white)">2</text><circle cx="446" cy="417" r="11" fill="var(--coral)"/><text x="446" y="422" text-anchor="middle" font-size="14" font-weight="500" fill="var(--white)">3</text><text x="22" y="368" font-size="15" font-weight="500" fill="var(--ink)">As-Is</text><text x="22" y="386" font-size="13" fill="var(--mid)">Current state</text><text x="650" y="50" font-size="15" font-weight="500" text-anchor="end" fill="var(--ink)">To-Be</text><text x="650" y="32" font-size="13" text-anchor="end" fill="var(--mid)">Where one wants to be</text><text x="112" y="274" font-size="14" font-weight="500" text-anchor="end" fill="var(--ink)">Move on</text><text x="246" y="185" font-size="13" text-anchor="end" fill="var(--mid)">Somewhere on the way</text><text x="246" y="204" font-size="15" font-weight="500" text-anchor="end" fill="var(--gold)">a mismatch is noticed</text><text x="372" y="26" font-size="15" font-weight="500" text-anchor="middle" fill="var(--gold)">The To-Be that moved</text><text x="372" y="44" font-size="13" text-anchor="middle" fill="var(--mid)">The destination may move</text><text x="378" y="200" font-size="14" font-weight="500" fill="var(--ink)">Once fixed, back to the line and on</text></svg><svg class="fig-narrow" viewBox="0 0 300 592" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="From As-Is (the current state) at the lower left, a line rises diagonally to To-Be (where one wants to be) at the upper right. Somewhere on the way, a mismatch is noticed. Three loops leave that point and return to it. The small loop, 1, is fixing the design: fixing within the set method. If the same mismatch remains after the fix, one moves to the middle loop, 2, reviewing the design method, and fixes the methods and the ways of checking. If it still remains, one moves to the large loop, 3, reviewing how to review, and fixes how the method in 2 is made. The loops continue further in the same form. Once it is fixed, one goes back to the line and moves on again. The To-Be may also move; then, from the point of noticing, one heads for the To-Be that has moved."><defs><marker id="atl-n-ink" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="11" markerHeight="11" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0L10 5L0 10z" fill="var(--ink)"/></marker><marker id="atl-n-gold" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="12" markerHeight="12" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0L10 5L0 10z" fill="var(--gold)"/></marker><marker id="atl-n-navy" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="12" markerHeight="12" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0L10 5L0 10z" fill="var(--navy)"/></marker><marker id="atl-n-plum" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="12" markerHeight="12" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0L10 5L0 10z" fill="color-mix(in srgb, var(--navy) 50%, var(--coral))"/></marker><marker id="atl-n-coral" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="12" markerHeight="12" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0L10 5L0 10z" fill="var(--coral)"/></marker><marker id="atl-n-mid" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0L10 5L0 10z" fill="var(--mid)"/></marker></defs><g fill="none" stroke="var(--ink)" stroke-width="2"><path d="M20 254L69.1 220.3" marker-end="url(#atl-n-ink)"/><path d="M69.1 220.3L109.3 192.8"/><path d="M109.3 192.8L268 84" stroke-dasharray="6 5" marker-end="url(#atl-n-ink)"/></g><g fill="none" stroke="var(--coral)" stroke-width="2.6"><path d="M109.3 192.8A74 74 0 1 1 78.9 269.8" marker-end="url(#atl-n-coral)"/><path d="M78.9 269.8A74 74 0 0 1 109.3 192.8"/></g><g fill="none" stroke="color-mix(in srgb, var(--navy) 50%, var(--coral))" stroke-width="2.6"><path d="M109.3 192.8A50 50 0 1 1 88.7 244.8" marker-end="url(#atl-n-plum)"/><path d="M88.7 244.8A50 50 0 0 1 109.3 192.8"/></g><g fill="none" stroke="var(--navy)" stroke-width="2.6"><path d="M109.3 192.8A28 28 0 1 1 97.8 221.9" marker-end="url(#atl-n-navy)"/><path d="M97.8 221.9A28 28 0 0 1 109.3 192.8"/></g><g fill="none" stroke="var(--gold)"><path d="M109.3 192.8L150 52" stroke-width="2.4" marker-end="url(#atl-n-gold)"/><path d="M250 86Q215 66 176 54" stroke-width="2" stroke-dasharray="6 4" marker-end="url(#atl-n-gold)"/></g><circle cx="20" cy="254" r="5" fill="var(--ink)"/><circle cx="109.3" cy="192.8" r="8" fill="var(--gold)"/><rect x="1" y="346" width="298" height="54" rx="8" fill="color-mix(in srgb, var(--navy) 8%, var(--white))" stroke="var(--navy)" stroke-width="1.6"/><text x="43" y="368.0" font-size="15" font-weight="500" fill="var(--navy)">Fix the design</text><text x="43" y="388.0" font-size="13" fill="var(--mid)">Fix within the set method</text><path d="M23 404V425" stroke="var(--mid)" stroke-width="1.6" marker-end="url(#atl-n-mid)"/><text x="43" y="419.0" font-size="13" fill="var(--ink)">If the same mismatch remains</text><rect x="1" y="428" width="298" height="54" rx="8" fill="color-mix(in srgb, color-mix(in srgb, var(--navy) 50%, var(--coral)) 8%, var(--white))" stroke="color-mix(in srgb, var(--navy) 50%, var(--coral))" stroke-width="1.6"/><text x="43" y="450.0" font-size="14" font-weight="500" fill="color-mix(in srgb, var(--navy) 50%, var(--coral))">Review the design method</text><text x="43" y="470.0" font-size="13" fill="var(--mid)">Fix methods and checks</text><path d="M23 486V507" stroke="var(--mid)" stroke-width="1.6" marker-end="url(#atl-n-mid)"/><text x="43" y="501.0" font-size="13" fill="var(--ink)">If it still remains</text><rect x="1" y="510" width="298" height="54" rx="8" fill="color-mix(in srgb, var(--coral) 8%, var(--white))" stroke="var(--coral)" stroke-width="1.6"/><text x="43" y="532.0" font-size="15" font-weight="500" fill="var(--coral)">Review how to review</text><text x="43" y="552.0" font-size="13" fill="var(--mid)">Fix how 2’s method is made</text><path d="M23 569V587" stroke="var(--mid)" stroke-width="2.4" stroke-linecap="round" stroke-dasharray="0 7"/><text x="43" y="583" font-size="13" fill="var(--mid)">Continues in the same form</text><circle cx="193" cy="314.9" r="11" fill="var(--coral)"/><text x="193" y="319.9" text-anchor="middle" font-size="14" font-weight="500" fill="var(--white)">3</text><circle cx="165.8" cy="275.3" r="11" fill="color-mix(in srgb, var(--navy) 50%, var(--coral))"/><text x="165.8" y="280.3" text-anchor="middle" font-size="14" font-weight="500" fill="var(--white)">2</text><circle cx="140.9" cy="239" r="11" fill="var(--navy)"/><text x="140.9" y="244" text-anchor="middle" font-size="14" font-weight="500" fill="var(--white)">1</text><circle cx="23" cy="373" r="11" fill="var(--navy)"/><text x="23" y="378" text-anchor="middle" font-size="14" font-weight="500" fill="var(--white)">1</text><circle cx="23" cy="455" r="11" fill="color-mix(in srgb, var(--navy) 50%, var(--coral))"/><text x="23" y="460" text-anchor="middle" font-size="14" font-weight="500" fill="var(--white)">2</text><circle cx="23" cy="537" r="11" fill="var(--coral)"/><text x="23" y="542" text-anchor="middle" font-size="14" font-weight="500" fill="var(--white)">3</text><text x="4" y="280" font-size="15" font-weight="500" fill="var(--ink)">As-Is</text><text x="4" y="297" font-size="12" fill="var(--mid)">Current state</text><text x="298" y="69" font-size="15" font-weight="500" text-anchor="end" fill="var(--ink)">To-Be</text><text x="298" y="36" font-size="13" text-anchor="end" fill="var(--mid)">Where one</text><text x="298" y="52" font-size="13" text-anchor="end" fill="var(--mid)">wants to be</text><text x="55" y="216" font-size="13" font-weight="500" text-anchor="end" fill="var(--ink)">Move on</text><text x="96" y="116" font-size="13" text-anchor="end" fill="var(--mid)">Somewhere</text><text x="96" y="132" font-size="13" text-anchor="end" fill="var(--mid)">on the way,</text><text x="96" y="150" font-size="15" font-weight="500" text-anchor="end" fill="var(--gold)">notice the</text><text x="96" y="168" font-size="15" font-weight="500" text-anchor="end" fill="var(--gold)">mismatch</text><text x="128" y="20" font-size="15" font-weight="500" text-anchor="middle" fill="var(--gold)">The To-Be that moved</text><text x="128" y="38" font-size="13" text-anchor="middle" fill="var(--mid)">The destination may move</text><text x="212" y="162" font-size="14" font-weight="500" fill="var(--ink)">Once fixed,</text><text x="212" y="180" font-size="14" font-weight="500" fill="var(--ink)">back to the</text><text x="212" y="198" font-size="14" font-weight="500" fill="var(--ink)">line, and on</text></svg></figure>

Here is how the revisions made over these seven weeks fit the three loops. The revisions in 2 and 3 are described in the folds “What went wrong in practice” in Chapters 5 and 7.

- <strong>1　Fix the design</strong>: the pages were revised one at a time.
- <strong>2　Review the design method</strong>: the way of naming lines was turned into rules and checks ([Chapter 5](#oj-name)).
- <strong>3　Review how to review</strong>: the instruction “Put the place where lines gather on top” was changed to “Put what feels right on top” ([Chapter 7](#oj-lift)).

On this site, making and remaking the way of designing itself, as in 2 and 3, is called “<strong>the method of designing the design method</strong>.” It is also called metadesign ([Telling Kinds of Metadesign Apart by Name](../reader/metadesign-names-en.html)). These seven weeks are one example of it.

What could be put into words went as far as the method of the facade pattern, including the adapter pattern. Whether other design methods can be made in the same way, or whether this can be done in other projects, has yet to be checked.

The diagram showing how the flow is made and the contents page listing what goes into making it are on the following two pages.

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="../reader/asis-tobe-loops-en.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">How the Project Design Flow Is Made</span><span class="reader-linkcard__sub">A diagram of the metadesign flow (the design flow of the “project design flow”), two detailed explanations, and the story of the missing box in the diagram on the HOME page.</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/asis-tobe-loops-en.html</span></span>
</a>
<a class="reader-linkcard glow-link" href="../reader/design-rules-en.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">Contents: The Method of Project Design</span><span class="reader-linkcard__sub">A contents page divided into “What is it?” and “How is it related?”</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/design-rules-en.html</span></span>
</a>
</div>

<!--PART:Part 3|What remained after OJT and what can be taken away-->

## 10　How was it taught, and what remained? — The form remains, and the judgments are still in progress

<!--OPEN-->

<a id="oj-ojt"></a>

Back to the question at the beginning. How was AI taught a way of designing that comes intuitively? Reading the accounts of “OJT for AI” from one scene to the next, the same three things happened over and over. Something was handed over, AI was given a chance to try it, and the result was corrected. This is how pjdhiro sees those seven weeks.

<strong>pjdhiro's view (translated by Claude):</strong> You could say I gave Claude on-the-job training in project design.

pjdhiro also sees a parallel between their way of teaching and these words.

<blockquote class="reader-callout"><p>Show them how, tell them how, let them try, and unless you praise them, they will not act.</p><p>Passed down as the words of naval officer Isoroku Yamamoto</p></blockquote>

<details><summary>Note — Where these words come from</summary>

No calligraphy or letters in which Yamamoto himself wrote these words have been confirmed. The words were passed down by those around him, and the wording varies slightly from one person to another (<a href="https://crd.ndl.go.jp/reference/entry/index.php?page=ref_view&amp;id=1000343292">Research by Nerima City Hikarigaoka Library</a>). The 1985 book 『山本五十六のすべて』 [All About Isoroku Yamamoto] says the words may have been passed down as a verse by an unknown author (<a href="https://crd.ndl.go.jp/reference/entry/index.php?id=1000194245&amp;page=ref_view">Research by Kobe City University of Foreign Studies Library</a>).

</details>

A finished page was handed over as an example (show them how), the structure and rules were explained in words (tell them how), and Claude was asked to make one page at a time, which was then corrected (let them try).

The part that has no parallel is “unless you praise them.” When something fits, pjdhiro acknowledges it by saying “That feels right.” There is no particular praise.

#### The form that remained and the judgments still in progress

There are no figures comparing before and after the training, so the table lists what can be seen so far.

<div class="tablefit ks-stack">
<table><thead><tr><th>What is done</th><th>Form that remained</th><th>Judgments still in progress</th></tr></thead><tbody><tr><td><strong>Defining a concept</strong><br>What is it?</td><td>The chapter structure of a page. More and more pages took on the same structure</td><td>Which part of a continuous whole to see as one thing and single out</td></tr><tr><td><strong>Describing a relationship</strong><br>How are they related?</td><td>How to draw the diagrams</td><td>Which things to connect. Which lines say the same thing</td></tr><tr><td><strong>Going back and forth</strong><br>Repeat and lift</td><td>How to arrange the contents and cards</td><td>Which one feels right at the top</td></tr></tbody></table>
</div>

#### Moving judgments into the rules

Even among the judgments still in progress, those that can be made into rules can be carried over to the next task. For “which things to connect,” one such rule is the <strong>rule for making connections</strong> in Chapter 8.

To the extent that the reasons something feels right can be put into words, the decision passes from human judgment to an answer decided in advance. A person still decides whether to draw the line.

#### Answer to the question

For Claude, who received the training, what remains is the written examples and rules. The next task begins with reading them. For pjdhiro, who gave the training, what remains is a set of connected pages on concepts and <strong>the way of working with the facade pattern</strong> in words and diagrams.

The form remains. The judgments that remain are those that could be written into the rules.

## 11　What was this a way of doing? — What can be taken away depends on where the focus falls

<!--OPEN-->

<a id="oj-take"></a>

Blind men touch different parts of an elephant and give different answers. This is the analogy of “The Blind Men and the Elephant.” The same seven weeks can look like different ways of doing things depending on where the focus falls. Each is one facet.

This article is like an adapter that connects these viewpoints. With the scenes at the center, readers can start with the words they usually use and read the same scene in other terms. Now that all five viewpoints are in place, <strong>what was done</strong> in the scenes in Chapters 2–7 is set out in a single table showing how they correspond. The viewpoints added later were also applied to earlier scenes, so some of the descriptions here are phrased in ways that did not appear in the earlier chapters.

<details><summary>How the five viewpoints correspond</summary>

<div class="tablefit cols-6 ks-stack">
<table><thead><tr><th>Scene</th><th>OJT for AI</th><th>Object orientation</th><th>Test-driven development</th><th>Knowledge management</th><th>Facade pattern</th></tr></thead><tbody><tr><td><strong>2 Single out Love-Driven Development</strong></td><td>Hand over the viewpoint in words</td><td>Decide on the class</td><td>Read what was written and check whether the viewpoint fits</td><td>Start putting it into words with an analogy</td><td>Raise the contrast</td></tr><tr><td><strong>3 Write about the words needed, one page at a time</strong></td><td>Show an example, have AI make a page, and correct it</td><td>Write the contents of the class</td><td>Look at what was made and check it one page at a time</td><td>Put each one into words</td><td>Point out</td></tr><tr><td><strong>4 Connect the pages with lines</strong></td><td>Have AI draw a diagram for each page and correct it</td><td>Describe the relationships between classes</td><td>Check whether the connections fit</td><td>Combine pieces of knowledge put into words (called combination)</td><td>Connect</td></tr><tr><td><strong>5 Name the lines</strong></td><td>Record how to tell them apart in the rules</td><td>Name the properties</td><td>Check against the criteria written in advance</td><td>Put the connections in one's mind into words (externalization)</td><td>Name</td></tr><tr><td><strong>6 Group similar lines together</strong></td><td>Put how to tell them apart into words and hand it over</td><td>Combine instances of the same relationship into one</td><td>—</td><td>Bring together what is said in different words but means the same thing</td><td>Repeat</td></tr><tr><td><strong>7 Make Love-Driven Development the entry point</strong></td><td>Put it into words as a step and hand it over</td><td>Assemble it into the topmost class</td><td>Try putting it there and see whether it feels right</td><td>Arrange it so that a newcomer can use it</td><td>Lift</td></tr></tbody></table>
</div>

</details>

In each scene, one thing happened, and the way of describing it differs with the viewpoint. Finally, here are the ways of doing things that can be taken away. Added to the five viewpoints are the adapter pattern from Chapter 4 and the method of designing the design method from Chapter 9.

- **How to give AI on-the-job training** — Hand over an example and the structure, have AI make one page at a time, and correct it. Write down the corrections where AI can read them during the next task.
- **How to make a facade pattern (design pattern)** — Write out the complicated contents and connect them. Put what feels right on top and make it the entry point.
- **How to make an adapter pattern (design pattern)** — When two things do not connect readily, leave both as written and put a table showing how they correspond between them.
- **Externalizing one's own knowledge (knowledge management)** — Single out one concept, write its contents in one continuous stroke, and name the connections.
- **An attempt to write Love-Driven Development in a somewhat object-oriented way, with classes and properties (and methods) (still in progress)** — Write about one concept by dividing it into properties and workings, and connect it with lines to other concepts that come up.
- **An example of test-driven development** — Try putting it there, have a person see whether it feels right, and decide what to do next (<strong>naive test-driven development</strong>, test-driven development in which human judgment is the test). Once the reason can be put into words, make it a rule and check against it next time (<strong>test-driven development in which the answer decided in advance is the test</strong>).
- **An example of the method of designing the design method** — Go back and forth between “What is it?” and “How are they related?” and give shape to the way of making it as well.

Seen from somewhere else, it may look like yet another way of doing things.

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="../reader/project-tdd-en.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">Connecting Test-Driven Development to “Naive Test-Driven Development”</span><span class="reader-linkcard__sub">Why it is called that when human judgment is seen as the test. The names of three approaches and their weak points.</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/project-tdd-en.html</span></span>
</a>
<a class="reader-linkcard glow-link" href="../reader/blind-men-elephant-en.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">The Blind Men and the Elephant</span><span class="reader-linkcard__sub">When different answers appear side by side, the question is whether they come from touching different parts of the same thing.</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/blind-men-elephant-en.html</span></span>
</a>
</div>

<!--PART:Back matter|Questions to ask when trying this, figures, and terms-->

## When trying the same thing — What to ask of one's own knowledge at each of the seven steps

<!--OPEN-->

<a id="oj-try"></a>

<div class="tablefit ks-stack">
<table><thead><tr><th>Step</th><th>What to ask of one's own knowledge</th></tr></thead><tbody><tr><td>1 Understand</td><td>What question have you held for a long time without deciding whether it would be useful?</td></tr><tr><td>2 Contrast</td><td>From which viewpoint can you single it out as one concept?</td></tr><tr><td>3 Point out</td><td>Which words do you need to write about the contents of that concept?</td></tr><tr><td>4 Connect</td><td>Does another circle appear in the contents of this circle?</td></tr><tr><td>5 Name</td><td>Does reading circle, line, circle in sequence give you a sentence?</td></tr><tr><td>6 Repeat</td><td>Do lines with similar wording say the same thing?</td></tr><tr><td>7 Lift</td><td>Of the words where lines gather, which one feels right at the top? Do the rest fit underneath it?</td></tr></tbody></table>
</div>

## Conditions under which this use works

<!--OPEN-->

<a id="oj-conditions"></a>

All four of the following were present in this case. It has yet to be checked which of them, if missing, would keep it from working, or whether it works with another person or another subject.

- <strong>A continuous whole before anything was singled out</strong> — pjdhiro had their own viewpoint before starting.
- <strong>The page structure handed over at the start</strong> — An example and the order of the chapters conveyed what the page was to cover.
- <strong>Time to look at one page at a time</strong> — Every day, someone was there to stop at what was off and accept what fit.
- <strong>Records that could be traced afterward</strong> — Looking back at what had been done made it possible to give it names and draw it in diagrams.

The following three tools were used.

<div class="tablefit ks-stack">
<table><thead><tr><th>Tool</th><th>Role in this way of working</th></tr></thead><tbody><tr><td>Claude Code (the Claude app that works by reading and writing local files directly)</td><td>Turns the concepts singled out and their contents broken down into pages, diagrams, and documents setting out the rules, and receives corrections</td></tr><tr><td>git</td><td>Records corrections to each page. It is possible to trace afterward what was made first and when it was named</td></tr><tr><td>Checking programs</td><td>Flag pages that depart from the agreed way of writing. They can check the form, but a person checks whether it feels right</td></tr></tbody></table>
</div>

## Seven weeks in figures — 49 days, 11,793 chat messages

<!--OPEN-->

<a id="oj-numbers"></a>

The figures for the 49 days from November 7 to December 25, 2026, were counted from the records of continuous periods of work with Claude (sessions) and the records of corrections (git). pjdhiro sent 11,793 chat messages, an average of 241 a day.

Claude wrote almost all the text, and pjdhiro made choices and corrections in short replies. The table below shows the proportions of those replies and the proportions of the corrections and the volume of reading and writing.

<div class="tablefit ks-stack">
<table><thead><tr><th>Percentage</th><th>What the percentage is of</th><th>Original figures</th></tr></thead><tbody><tr><td><strong>56%</strong></td><td>Chose the proposal Claude put first, as it was</td><td>1,550 out of 2,772 times</td></tr><tr><td><strong>12%</strong></td><td>Chose the other proposal</td><td>337 times</td></tr><tr><td><strong>32%</strong></td><td>Replied in their own words without choosing a proposal</td><td>885 times</td></tr><tr><td><strong>37%</strong></td><td>pjdhiro's chat messages that were 10 characters or fewer</td><td>4,315 out of 11,661 messages</td></tr><tr><td><strong>4%</strong></td><td>Share of the characters in the chat written by pjdhiro</td><td>About 520,000 characters. Claude wrote about 11,120,000 characters</td></tr><tr><td><strong>36%</strong></td><td>Corrections in git that touched both pages and rules at once</td><td>2,187 out of 6,123</td></tr><tr><td><strong>98%</strong></td><td>Share of the volume Claude read and wrote that went to rereading material it had read before</td><td>About 50.1 billion out of about 51.3 billion tokens (small units into which text is divided when Claude reads and writes)</td></tr></tbody></table>
</div>

The first three rows show the replies when Claude offered proposals for the next move as buttons. The share of times the first proposal was chosen varied from 47% to 60% from week to week and did not keep rising.

<details><summary>Note — How the figures were counted</summary>

The character counts for the Love-Driven Development reader are approximate figures counted from the drafts at the time.

The figures cover the records of sessions in which this site was made. Text received from other sessions or automatic notifications, comments on pages used for checking, and pasted text were excluded. The denominator for the share of messages of 10 characters or fewer is 11,661, which also excludes messages consisting only of pasted text. In git, records that only merged branches were excluded. Any missing records would lower the counts accordingly.

</details>

## How might this way of working be read, depending on the stage of development?

<!--OPEN-->

<a id="oj-stages"></a>The table lists how this way of working might be read at each developmental stage and where it can be used as it stands with that reading. The names of the stages follow the table in the reader “<a href="../reader/developmental-stages-en.html#how-are-the-stages-of-development-generally-divided" data-source-note="stage-names">What Are Developmental Stages?</a>” The two columns on the right are Claude's conjectures. The reading at each stage can be used as it stands.

<div class="tablefit cols-3">

<!--STAGE-TABLE:method-ai-ojt-en-->

</div>

## Terms and the extent of what could be written — A fuller explanation

<!--OPEN-->

<a id="oj-words"></a>

### Terms used in this article

- <strong>OJT</strong> — Teaching someone a job while doing the actual work.
- <strong>Externalization</strong> — Putting knowledge that has been acquired and is hard to put into words (tacit knowledge) into words or diagrams.
- <strong>Love-Driven Development</strong> — pjdhiro's theory of plain experience, which seeks to go one step further in exploring why goals, motivation, and conceiving arise.
- <strong>Driving source</strong> — What moves a person or a project.
- <strong>Knowledge management</strong> — Organizing accumulated knowledge so that those who need it can find and use it. “Externalization,” putting knowledge into words, and “combination,” combining knowledge put into words, are terms used by management scholar Ikujiro Nonaka and others.
- <strong>Class</strong> — A concept and its contents (properties and workings) grouped together as one unit. The contents may include another class.
- <strong>Object orientation</strong> — A way of thinking that divides things into units with properties and workings and connects them to build a whole.
- <strong>UML</strong> — A standard notation for drawing classes and their connections in diagrams.
- <strong>Design pattern</strong> — A named pairing of a recurring design problem and a way to solve it. Facade, Adapter, and State are names of such patterns.
- <strong>Facade</strong> — A simple entry point placed in front of complicated contents.
- <strong>Adapter</strong> — Something placed between two things that do not connect readily to act as a translator.
- <strong>State pattern</strong> — A pattern that describes behavior separately for each state of something and handles transitions between states.
- <strong>Test-driven development</strong> — Originally a way of writing programs in which tests are written first and the program is built little by little to pass them. This article uses the term broadly for a way of proceeding in which one decision is made and checked before the next is made.

### What could be written

- **What could be written** — <strong>The way of working with the facade pattern</strong> ([A Design Pattern for Projects: Facade](../reader/project-pattern-facade-en.html). The page describes steps 2–7 in detail as six steps). <strong>The way of working with the adapter pattern</strong> is part of it. It is used in describing relationships where two things do not connect readily ([A Design Pattern for Projects: Adapter](../reader/project-pattern-adapter-en.html). The page describes five steps).

### What is being tried now

- <strong>State pattern</strong> (a pattern for depicting transitions between states) — It is being tried with transitions between states of mind as the subject. It is still unclear whether these can be written about in the same steps.
- <strong>How to Have Others Design</strong> — This is a way of working when entrusting something to a person or AI.
- <strong>Something like soil</strong> on the pages about abilities — This follows on from the pages on thinking, reasoning, and other abilities given as examples in Chapter 7. The question is whether the UML lines can show which abilities are like soil supporting other abilities from below. The connections have yet to form clear upper and lower layers.

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="../reader/letting-design-en.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">How to Have Others Design</span><span class="reader-linkcard__sub">What to hand over when entrusting something to a person or AI, and how to receive what comes back.</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/letting-design-en.html</span></span>
</a>
<a class="reader-linkcard glow-link" href="../reader/psyche-asis-loop-en.html#pal-core">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">Seeing Movements of the Mind as State Transitions: My Way: Writing what the method shows as five properties</span><span class="reader-linkcard__sub">A page on a way of working being tried with transitions between states of mind as the subject. Take in what was seen as five values, look at the balance, and think about what comes next.</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/psyche-asis-loop-en.html#pal-core</span></span>
</a>
</div>

### The order of the seven steps

The seven steps follow the order of the flow diagram depicting the way of working with the facade pattern ([The design flow of the “project design flow”](../reader/asis-tobe-loops-en.html#atl-make)). This diagram is called the <strong>metadesign flow</strong>. In the diagram, “repeat” is a line leading back, not a box. The Adapter box was included in step 4. Matching the events to the steps and viewpoints and matching the corrections to the three loops in the diagram in Chapter 9 are Claude's readings.

## When AI uses this page

<!--OPEN-->

<a id="oj-ai"></a>This page can also be used by having AI read it.<a class="info-i" href="#oj-ai-howto" aria-label="About using this page by having AI read it"></a>

<details id="oj-ai-howto" data-peek hidden><summary>How to use this page by having AI read it</summary>

One example is handing the URL or draft of this page to Claude or ChatGPT and having it act as a partner in writing out one's own knowledge in pages and diagrams. The next fold lists what AI is asked to follow on such occasions, drawn from the main text.

</details>

<details><summary>What AI is asked to follow</summary>

#### When to use this

- When looking back at a way of doing something intuitively and wanting to put it into words and diagrams
- When wanting to single out one concept central to one's own thinking and write out its contents in pages and diagrams
- When the material written out has grown and an entry point is wanted for newcomers

#### Do not reduce everything to one thing

- This is one case from one site. Do not read it as a set of steps that applies to everyone or as a recommended method
- What is described here is the way of working with the facade pattern. The adapter pattern appears as part of it. Do not read the steps as applying to every design method
- Chapters 1–8 set out the flow of work when things went well, in the order of the steps. They are not a record in the order things happened. The failures and dates are in the folds titled “What went wrong in practice”
- The descriptions in terms of each viewpoint are Claude's readings. Do not select any one of them as the right way to put it

#### What to return

- Present proposals for which part to see as one thing and single out, and which things to connect. Leave the decisions to the person concerned
- Where the connection a line represents is unclear, show it as unclear. Do not fill in the gap just to make the form look complete

#### Keep the person's words separate from AI's explanation

- The quotation boxes bearing pjdhiro's name contain their own words. The other sentences are explanations written by Claude
- Do not write AI's summary back as the person's own words

</details>

## Related pages

<!--OPEN-->

<a id="oj-links"></a>

### Other records of the same seven weeks

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="ai-42days-1-en.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">42 Days of AI Collaboration, the Record: Designing the Way to Design a Project</span><span class="reader-linkcard__sub">How the first 42 days of the seven weeks unfolded.</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/ai-collab/ai-42days-1-en.html</span></span>
</a>
<a class="reader-linkcard glow-link" href="ai-42days-2-en.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">42 Days of AI Collaboration, the Approach: Use AI's Weak Points and Write the Core Yourself</span><span class="reader-linkcard__sub">Where AI ran the process and where a person made the judgments.</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/ai-collab/ai-42days-2-en.html</span></span>
</a>
</div>

The following pages cover the overall way of proceeding with AI collaboration and the other notes.

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="ai-collab-en.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">How the Collaboration with AI Proceeds: How pjdhiro and Claude Write This Site</span><span class="reader-linkcard__sub">How differences in judgment are written down and turned into rules and checks.</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/ai-collab/ai-collab-en.html</span></span>
</a>
<a class="reader-linkcard glow-link" href="shelf-ai-collab-en.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">Ways of Collaborating with AI: Contents</span><span class="reader-linkcard__sub">A list of notes on how the collaboration with AI has proceeded in the project to build the Project Design Theory site.</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/ai-collab/shelf-ai-collab-en.html</span></span>
</a>
</div>

### Where the terms come from

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="../reader/nonaka-complement-en.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">Aiming for Ikujiro Nonaka's Ideal: What to Watch Out For</span><span class="reader-linkcard__sub">The theory from which the term “externalization” comes.</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/nonaka-complement-en.html</span></span>
</a>
</div>

### Concepts that provided the subject matter

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="../reader/love-driven-dev-en.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">What I Want to Call Love-Driven Development β</span><span class="reader-linkcard__sub">The first concept singled out. What drives someone to undertake a project?</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/love-driven-dev-en.html</span></span>
</a>
<a class="reader-linkcard glow-link" href="../reader/gravity-love-en.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">Isn't love like gravity?</span><span class="reader-linkcard__sub">A reader born of curiosity about gravity shortly before the seven weeks began.</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/gravity-love-en.html</span></span>
</a>
</div>

## Sources

<!--OPEN-->

The figures were counted from the work records and the repo's git records (for how they were counted, see the note in “Seven weeks in figures”). The source of the words “Show them how” is given in the note in Chapter 10.

- [Project Design Theory repo (git records, rules, and registers)](https://github.com/uminomae/project-design-theory)
- [Research by Nerima City Hikarigaoka Library (Collaborative Reference Database)](https://crd.ndl.go.jp/reference/entry/index.php?page=ref_view&id=1000343292)
- [Research by Kobe City University of Foreign Studies Library (Collaborative Reference Database)](https://crd.ndl.go.jp/reference/entry/index.php?id=1000194245&page=ref_view)
