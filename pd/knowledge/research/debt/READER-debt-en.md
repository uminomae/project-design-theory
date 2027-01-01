---
title: "What Is Debt?"
status: English edition of READER-debt.md, translated by Claude (2027-01-01) from the Japanese version last updated on 2026-12-31. The version it was translated from is recorded in docs/en-editions/translated-from.tsv. The UML marks and the figure drawn from them stay on the Japanese page only. Links to pages without an English edition go to the Japanese page with "(in Japanese)". When the Japanese page changes, change this page in the same piece of work.
date: 2027-01-01
---

# What Is Debt?

<div class="reader-lead glow-card" id="db-gist"><span class="reader-lead__label">In short</span>
<p>On this page Claude, looking into sources, answers a question from pjdhiro and explains the concept of debt through the eyes of accounting and the eyes of finance.</p>
<p>Question: What kind of promise is debt, and why does it look both like a burden to pay back and like leverage for moving ahead?</p>
<p>Answer for now: Debt is a promise to receive first and hand over later. It can be read as looking like a burden to pay back through the eyes of accounting, and like leverage that shares out future value through the eyes of finance.</p>
<p>Outline: The page first places a provisional definition, looks at how debt has been described and at the history of the word, passes through how it looks when compared from several sides, and goes on to the five stages of creation and to what it means within project design.</p>
</div>

<p class="reader-summary__title">Overview</p>

<p class="reader-lead"><span class="reader-lead__label">Question</span>What kind of promise is debt, and between whom? Why does it look both like a burden to pay back and like leverage for moving ahead?</p>

<div class="reader-lead"><span class="reader-lead__label">Current answer</span>
<p>Debt is a promise between a lender and a borrower. The borrower receives first and hands over a fixed amount later. Through the eyes of accounting, it looks like an amount the borrower will pay back some day. Through the eyes of finance, it looks like a promise to share out uncertain future value between the lender and the shareholders. The lender takes the certain side, which has a ceiling; the shareholders take the uncertain side, which has a floor.</p>
<p>This page reads it this way: the same promise may look like a burden to pay back or like leverage, depending on which side it is seen from.</p>
</div>

<details><summary>Key points — definition of the word, this page's viewpoint, conditions where it works</summary>

<div class="tablefit cols-2">

| Item | Content |
|---|---|
| This page's definition of the word | Debt is what is promised between a lender and a borrower when the borrower receives first and promises to hand over a fixed amount later. When the value ahead is uncertain, debt becomes a line that says where in its range to cut, and what to hand to whom |
| This page's viewpoint | Debt is seen not only from the borrower's side but as one relationship between lender and borrower, through the eyes of accounting and the eyes of finance |
| Conditions where it works | When the word "debt" comes up, it gives a foothold for checking not only the side of paying back but also the side of leverage, and who is bearing what |

</div>

</details>

## How can debt be provisionally defined?

<!--OPEN-->

<a id="db-dictionary"></a>In dictionaries, and in a discussion paper that sets out the thinking of accounting, debt (負債, *fusai*) is written of as follows (translated by Claude).

<div class="tablefit cols-2">

| Whose definition | Definition of debt |
|---|---|
| A Japanese dictionary (*Dejitaru Daijisen*) | To borrow money or goods from others and take on the duty to pay them back; also, what is borrowed in this way. Borrowed money. An obligation. |
| A Japanese dictionary (*Seisenban Nihon Kokugo Daijiten*) | To borrow money or things from others and take on the duty to pay them back; also, what is borrowed in this way. What one owes. A loan. Borrowed property. Borrowed coin. Borrowed money. *Fuzai* (負財). |
| Accounting (Accounting Standards Board of Japan, "Conceptual Framework of Financial Accounting") | An obligation, as a result of past transactions or events, to give up or hand over economic resources that the reporting entity controls, or the equivalent of such an obligation |

</div>

<details><summary>Sources</summary>

Sources: Shogakukan, *Dejitaru Daijisen* (デジタル大辞泉), "負債", sense 1, and *Seisenban Nihon Kokugo Daijiten* (精選版 日本国語大辞典), "負債" (both checked in the text on [Kotobank's page for "負債"](https://kotobank.jp/word/%E8%B2%A0%E5%82%B5-179159), 2026-12-08) / Accounting Standards Board of Japan (企業会計基準委員会) (2006), *[討議資料「財務会計の概念フレームワーク」](https://www.asb-j.jp/jp/wp-content/uploads/sites/4/begriff_20061228.pdf)* (Discussion Paper: Conceptual Framework of Financial Accounting), chapter 3, "Elements of financial statements", paragraph 5 (p.15; checked in the text). All in Japanese

</details>

<div class="reader-lead" id="db-definition"><span class="reader-lead__label">Provisional definition</span>
<p>Debt is what is promised between a lender and a borrower when the borrower receives first and promises to hand over a fixed amount later. When the value ahead is uncertain, debt becomes a line that says where in its range to cut, and what to hand to whom.</p>
</div>

<a id="db-example"></a>Let us look at an example in numbers. Suppose the value of a company at a later date will fall somewhere between 50 and 150, and the company has borrowed 100 and promised to pay back 100 on the due date.

<div class="tablefit cols-3">

| Value ahead | What the lender receives | What the shareholders receive |
|---|---|---|
| If 150 | 100 (the promised amount) | 50 (the rest) |
| If 100 | 100 | 0 |
| If 80 | 80 (takes over the company) | 0 (pays nothing more) |

</div>

The lender's share stops at a ceiling of 100. The shareholders' share stops at a floor of 0, and upward it grows as the value ahead grows. **It can be seen as drawing one line at 100 across the range from 50 to 150, and handing what is below the line to the lender and what is above it to the shareholders.**

## How has debt been described until now?

<!--OPEN-->

<a id="db-sayings"></a>How debt is described differs with the eyes that look at it. Here the eyes of accounting, the eyes of finance, and the way of speaking in software, which borrowed the word debt, are lined up.

The balance sheet of accounting lines up assets (what the money was used for) on the left, and debt and equity (where the money was gathered from) on the right. **Through the eyes of accounting, debt looks like an amount stacked on the right, to be paid back some day.**

The eyes of finance look at the same debt by placing it on top of the company's value ahead. In a 1974 paper the economist Robert Merton treated a company's debt as a promise to pay back a fixed amount on a fixed day, with the lenders taking over the company if it cannot pay, and showed that the shareholders' share takes the same formula as a call option (the right to buy at a fixed price).

A later paper, of which Merton was one of the authors, writes of a company's debt as debt with no danger of default, minus a put option (the right to sell at a fixed price) on the company's assets. **Seen from the borrowing side, the borrower has, along with the duty to pay back, a right as well: if things go wrong, to hand over the company and be done.**

On the side of software, the word debt has been borrowed as an analogy. The programmer Ward Cunningham, in a report of 1992, wrote that shipping first-time code is like going into debt. Comprehension debt, too, is a name that stands in this line (see: [What Is Comprehension Debt?](comprehension-debt-term-en.html)).

<details><summary>Sources</summary>

Sources: [Merton (1974)](https://doi.org/10.1111/j.1540-6261.1974.tb03058.x) "On the Pricing of Corporate Debt: The Risk Structure of Interest Rates", *The Journal of Finance* 29(2), pp.449–470 (text checked in the [Wayback record](https://web.archive.org/web/20230818151015/https://onlinelibrary.wiley.com/doi/pdfdirect/10.1111/j.1540-6261.1974.tb03058.x) [2023-08-18] of the PDF of the publisher's version; the promise is on pp.452–453, "the firm promises to pay a total of B dollars to the bondholders on the specified calendar date T", "in the event this payment is not met, the bondholders immediately take over the company"; the same formula as a call is on p.454, "This isomorphic price relationship between levered equity of the firm and a call option") / Gray, Merton & Bodie (2006) "A New Framework for Analyzing and Managing Macrofinancial Risks of an Economy", NBER Working Paper 12637 ([PDF at NBER](https://www.nber.org/papers/w12637.pdf); a company's debt is on p.12, "The debt of the corporate sector can be described as default-free debt combined with a short of a put option on corporate assets"; a company's balance sheet is in Figure 1 on p.5, "Debt (default-free value minus put option)", "Equity (call option on corporate assets)") / Cunningham (1992) "[The WyCash Portfolio Management System](http://c2.com/doc/oopsla92.html)", OOPSLA '92 Experience Report (checked in the full text on the author's site; "Shipping first time code is like going into debt."; the DOI is [10.1145/157709.157715](https://doi.org/10.1145/157709.157715)). The gist in the text is Claude's

</details>

## Where did the word debt come from?

<!--OPEN-->

<a id="db-origin"></a>🚧 Under construction. The history of the words 負債 (*fusai*, debt), 借方 (*karikata*, debit) and 貸方 (*kashikata*, credit) has not yet been looked into in original sources.

Among the words for lending and borrowing, the history of the English word credit (trust; a loan) can be checked in dictionaries. Credit comes from the Latin crēdere.

A Latin dictionary of 1879 writes that crēdere was originally a word of business, for lending, and that from there it widened to entrusting, relying on and believing. **Lending and believing stand side by side in one verb.**

The link between the words, however, is not evidence that lending and believing have the same form. Believing in a person does not give rise to a promise of repayment or a due date.

<details><summary>Sources</summary>

Sources: Skeat, *An Etymological Dictionary of the English Language*, 3rd edition (Clarendon Press, 1898), entry CREED ([copy at the Internet Archive](https://archive.org/details/etymologicaldict00skea_1); "Lat. credere, to believe", "credit (from Lat. pp. creditus)") / Lewis & Short, *A Latin Dictionary* (1879), entry crēdo ([edition at Perseus](https://www.perseus.tufts.edu/hopper/text?doc=Perseus:text:1999.04.0059:entry=credo); "Orig. belonging to the lang. of business, to give as a loan, to loan, lend", "to trust to or confide in a person or thing", "crēdĭtum, i, n., a loan"). The gist in the text is Claude's

</details>

## Why was the word debt singled out?

<!--OPEN-->

<a id="db-why"></a>🚧 Under construction. What was missing when the word debt came to be needed has not yet been looked into in original sources.

## Fine details hidden behind debt

<!--OPEN-->

<a id="db-shadow"></a>Beneath the one word debt there are a number of fine dividing points.

<details><summary>A detour — when the person buying stock borrows, and when the company borrows</summary>

<a id="db-margin"></a>The physician George Beard, in a book of 1881, also touched on the form of debt. Buying stock by putting up part of the price oneself and borrowing the rest (buying on margin) is worse for the nerves than ordinary gambling, Beard wrote. There are two reasons. An ordinary gambler usually stakes all that they have, whereas a person buying on margin exposes to danger far more than they have. And a person buying stock exposes to danger not only money but also their standing in commercial, social and religious life.

Compared with a company's debt, both use borrowing, but the borrower differs. In Beard's margin buying, the person buying the stock borrows; in Merton's promise, the company borrows. If the company borrows, the shareholders may lose the money they paid for the stock, but they do not pay in more to cover a shortfall on the due date. The weight of debt seems to change less with whether there is borrowing than with who borrows and who bears the shortfall. This comparison is this page's reading.

</details>

<details><summary>Sources</summary>

Sources: Beard, *American Nervousness: Its Causes and Consequences*, Putnam, 1881 (text checked in the [copy at the Internet Archive](https://archive.org/details/cu31924031269248) [Cornell University Library]; the two reasons about margin are on p.117, "the gambler risks usually all that he has; while the stock buyer risks very much more than he has", "Secondly. The stock buyer usually has a certain commercial, social, and religious position, which is thrown into the risk"). The bibliographic details of Merton are in the sources of the chapter "How has debt been described until now?" (that the shareholders do not have to pay in the shortfall is on p.453, "otherwise the equity holders would have to pay in additional money"). The gist in the text is Claude's

</details>

## What does it look like when compared from several sides?

<!--OPEN-->

<a id="db-facets"></a>This single line seems to be drawn in many "betweens".

### <span class="toc-sec"></span>Between the eyes of accounting and the eyes of finance

<a id="db-two-eyes"></a><figure class="glow-card reader-figure" data-cd-debt-3d data-zoom data-zoom-title="The balance sheet of accounting, and the same B and E placed on the company value V at the due date, with the profit and loss of shareholders and creditors"><div style="display:flex;flex-wrap:wrap;gap:1rem;justify-content:center;align-items:flex-start"><svg viewBox="0 0 250 270" xmlns="http://www.w3.org/2000/svg" role="img" class="fig-pair-sub" aria-label="The balance sheet of accounting. The left column is assets V, with V = B + E; it writes what was invested in (the uses). In the right column, debt B (the promise to pay back) is above and equity E (the money put in by shareholders) is below; it writes where the money was gathered from. An arrow for raising funds comes in from the right, and an arrow for investing goes out to the left."><defs><marker id="cd-acc-arrow" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M2 1L8 5L2 9" fill="none" stroke="var(--mid)" stroke-width="1.6"/></marker></defs><g font-size="11" fill="var(--ink)"><text x="125" y="14" text-anchor="middle" font-weight="bold">Accounting: money raised, invested</text><text x="60" y="34" text-anchor="middle" fill="var(--mid)">Left: uses</text><text x="140" y="34" text-anchor="middle" fill="var(--mid)">Right: sources</text><rect x="20" y="42" width="80" height="180" fill="none" stroke="var(--ink)" stroke-width="1.2"/><rect x="100" y="42" width="80" height="120" fill="var(--navy)" fill-opacity="0.18" stroke="var(--navy)" stroke-width="1.2"/><rect x="100" y="162" width="80" height="60" fill="var(--coral)" fill-opacity="0.25" stroke="var(--coral)" stroke-width="1.2"/><text x="60" y="80" text-anchor="middle">V = assets</text><text x="60" y="95" text-anchor="middle">= B + E</text><text x="140" y="80" text-anchor="middle">B = debt</text><text x="140" y="96" text-anchor="middle" fill="var(--mid)">promise to pay</text><text x="140" y="110" text-anchor="middle" fill="var(--mid)">(+ interest)</text><text x="140" y="186" text-anchor="middle">E = equity</text><text x="140" y="202" text-anchor="middle" fill="var(--mid)">money put in by</text><text x="140" y="215" text-anchor="middle" fill="var(--mid)">shareholders</text><line x1="240" y1="132" x2="186" y2="132" stroke="var(--mid)" stroke-width="1.4" marker-end="url(#cd-acc-arrow)"/><text x="214" y="124" text-anchor="middle" fill="var(--mid)">raised</text><line x1="96" y1="150" x2="30" y2="150" stroke="var(--mid)" stroke-width="1.4" marker-end="url(#cd-acc-arrow)"/><text x="62" y="142" text-anchor="middle" fill="var(--mid)">invested</text><text x="125" y="244" text-anchor="middle">Debt looks like an amount stacked</text><text x="125" y="259" text-anchor="middle">on the right, to pay back some day</text></g></svg><svg viewBox="0 0 360 420" xmlns="http://www.w3.org/2000/svg" role="img" class="fig-pair-main" aria-label="The figure of the view of finance. The horizontal axis is the company value at the due date, V = assets = B + E. At the top, along the horizontal axis, is a band in which 0 to B is debt B (principal and interest) and B to B + E is equity E. The band below it is the assets at the time of borrowing, V = B + E; V at the due date may become less or more than that. A vertical dotted line stands where V = B. Below are two lines of profit and loss. The upper line is the shareholders, in the shape of buying a call option: where V is smaller than B it is flat at the height of having lost the money put in, E, and does not go lower (limited liability); when V passes B it rises by the amount above, and it is open upward. The lower line is the creditors, in the shape of selling a put option: where V is smaller than B they lose the amount that falls short, and if V is 0 they lose all of B; when V passes B it is flat at a limited gain such as interest."><defs><marker id="cd-fin-arrow" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M2 1L8 5L2 9" fill="none" stroke="var(--mid)" stroke-width="1.6"/></marker><marker id="cd-fin-arrow-co" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M2 1L8 5L2 9" fill="none" stroke="var(--coral)" stroke-width="1.6"/></marker><marker id="cd-fin-arrow-nv" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M2 1L8 5L2 9" fill="none" stroke="var(--navy)" stroke-width="1.6"/></marker></defs><g font-size="11" fill="var(--ink)"><text x="190" y="14" text-anchor="middle" font-weight="bold">Finance: the balance sheet laid over V at the due date</text><rect x="60" y="26" width="110" height="30" fill="var(--navy)" fill-opacity="0.18" stroke="var(--navy)" stroke-width="1.2"/><rect x="170" y="26" width="44" height="30" fill="var(--coral)" fill-opacity="0.25" stroke="var(--coral)" stroke-width="1.2"/><text x="115" y="45" text-anchor="middle">B = principal + interest</text><text x="192" y="38" text-anchor="middle">E =</text><text x="192" y="51" text-anchor="middle">equity</text><rect x="60" y="56" width="154" height="26" fill="none" stroke="var(--ink)" stroke-width="1.2"/><text x="137" y="73" text-anchor="middle">When borrowed, V = B + E</text><rect x="214" y="56" width="108" height="26" fill="none" stroke="var(--mid)" stroke-width="1" stroke-dasharray="4 3"/><text x="268" y="73" text-anchor="middle" fill="var(--mid)">if it grows →</text><text x="190" y="98" text-anchor="middle" fill="var(--mid)">V at the due date may be less, or more</text><line x1="170" y1="104" x2="170" y2="236" stroke="var(--mid)" stroke-width="1" stroke-dasharray="4 3"/><line x1="170" y1="272" x2="170" y2="382" stroke="var(--mid)" stroke-width="1" stroke-dasharray="4 3"/><rect x="170" y="106" width="132" height="96" fill="var(--coral)" fill-opacity="0.12" stroke="var(--coral)" stroke-width="0.8" stroke-dasharray="4 3"/><line x1="60" y1="170" x2="312" y2="170" stroke="var(--mid)" stroke-width="0.8" stroke-dasharray="2 3"/><text x="54" y="174" text-anchor="end" fill="var(--mid)">0</text><polyline points="60,202 170,202 302,106" fill="none" stroke="var(--coral)" stroke-width="2.6" marker-end="url(#cd-fin-arrow-co)"/><text x="64" y="120" fill="var(--coral)">Shareholders</text><text x="64" y="134" fill="var(--coral)">= buying a call</text><text x="236" y="120" text-anchor="middle">Gain: open upward</text><text x="176" y="218">Loss: at most E (money put in)</text><text x="176" y="232">Limited liability</text><text x="115" y="248" text-anchor="middle">V &lt; B</text><text x="236" y="248" text-anchor="middle">B &lt; V</text><text x="170" y="266" text-anchor="middle" fill="var(--mid)">At the due date, B is paid first; E is the rest</text><rect x="60" y="292" width="110" height="80" fill="var(--navy)" fill-opacity="0.12" stroke="var(--navy)" stroke-width="0.8" stroke-dasharray="4 3"/><line x1="60" y1="292" x2="312" y2="292" stroke="var(--mid)" stroke-width="0.8" stroke-dasharray="2 3"/><text x="54" y="296" text-anchor="end" fill="var(--mid)">0</text><polyline points="60,372 170,292 302,292" fill="none" stroke="var(--navy)" stroke-width="2.6" marker-end="url(#cd-fin-arrow-nv)"/><text x="176" y="284" fill="var(--navy)">Creditors = selling a put</text><text x="176" y="310">Gain: limited (interest etc.)</text><text x="62" y="388">Loss: at most B (not recovered)</text><line x1="26" y1="372" x2="26" y2="110" stroke="var(--mid)" stroke-width="1.2" marker-end="url(#cd-fin-arrow)"/><text x="14" y="236" text-anchor="middle">gain</text><text x="14" y="250" text-anchor="middle">loss</text><line x1="60" y1="410" x2="322" y2="410" stroke="var(--mid)" stroke-width="1.2" marker-end="url(#cd-fin-arrow)"/><text x="181" y="404" text-anchor="middle">V = company value at the due date = assets = B + E</text></g></svg></div><figcaption>The balance sheet of accounting, and the same B and E placed on the company value V at the due date, with the profit and loss of shareholders and creditors. The sizes are made up to show the shape. To make the shape easier to see, interest is not included in the height of the lines, and the amount borrowed and the amount paid back on the due date are taken to be the same B. E is the equity at the time of borrowing (the difference between assets and debt), which in this example is the money the shareholders put in</figcaption></figure>

The figure is placed here in order to reset, for a moment, the image of debt in which the side of paying back comes up first. It lets one see at once the good side and the bad side, that is, who gains when things go well and who takes the loss when there is a shortfall.

The upper line in the finance figure is the profit and loss of the shareholders. The part that opens upward is the side of leverage, and the place where the loss stops at the money put in, E, is the floor. The lower line is the profit and loss of the people who lent (the creditors): their gain is limited to the interest, and they take the loss for the shortfall. **This page reads the eyes of accounting as overlapping the lower line, and the eyes of finance as overlapping the whole that combines the two lines.**

<details><summary>More — reading the figure from the top</summary>

In the view of finance, the B and E of the balance sheet of accounting are placed on the horizontal axis of V, the assets at the due date. At the due date, B is first paid to the creditors, and the rest becomes the shareholders' share. This is why the profit and loss of the shareholders and of the creditors can be drawn on the same horizontal axis.

The band at the very top is the right-hand side of the balance sheet (debt B and equity E) laid on its side, along the horizontal axis of the company value V at the due date. Leaving out interest, the assets at the time of borrowing are B + E. V at the due date grows if the business goes well and shrinks if it does not.

The vertical dotted line is where V equals B. Because the order of payment is fixed, the shape of the two parties' profit and loss changes depending on which side of the dotted line V falls.

The upper line is the shareholders' profit and loss. It draws the shareholders' share minus the money E they first put in. If V falls below B, their share is zero, and the loss stops at E and does not go lower (limited liability). If V goes above B, it rises by the amount above, and becomes a gain from the point where V passes B + E. In finance this shape is called buying a call option.

The lower line is the creditors' profit and loss. Even if V goes above B, they receive only up to B (principal and interest), and their gain is limited to the interest. Because interest is left out of the figure, this part is drawn flat at height 0. If V falls below B, they lose the amount by which it falls short, and if V is zero they recover none of B. This shape is called selling a put option.

Adding to the number example in the chapter on the definition that the money E the shareholders first put in was 40, it goes like this. If the assets at the due date are 150, 100 goes to the creditors and 50 to the shareholders; the shareholders put in 40 and get back 50, a gain of 10. If 100, then 100 goes to the creditors and 0 to the shareholders, and the shareholders lose 40. If 80, then 80 goes to the creditors and 0 to the shareholders, and 20 is lacking. The missing 20 becomes the creditors' loss, and the shareholders pay nothing more.

</details>

<details><summary>More — comparing with the formulas in the originals</summary>

Merton showed that the shareholders' share at the due date, Max[0, V − B] (V is the company value at the due date), is the same formula as a call option (the right to buy at a fixed price). The same share is the sum of V − B and Max[0, B − V]. V − B is the form of holding the company and bearing the duty to pay back B, and Max[0, B − V] is the same as the payoff of having bought a put option (the right to sell at a fixed price). The later paper of which Merton was one of the authors writes of debt as debt with no danger of default minus a put, and of the lending side as the side that sold this put. Reading the borrowing side as the buyer of the put is arithmetic from this formula, and is this page's reading.

The way out, by which one can hand over the company and be done if things go wrong, is not free either. Merton writes that the shareholders' share in a company that has borrowed is at least as risky as the whole company, and calls the amount by which the yield the lending side gets if paid as promised exceeds the yield without risk (R(τ) − r) a risk premium. This page reads this premium as the price of the floor, that is, the price of the way out.

</details>

### <span class="toc-sec"></span>Between certainty and uncertainty

<a id="db-certainty"></a>In the number example, the lender takes the certain side, with 100 as its ceiling, and the shareholders take the uncertain side, which grows as the value ahead grows. **Debt can be seen as a line that says where to cut the uncertainty and to whom to hand it.** The lender's certainty, however, is not complete either. If the value ahead is 80, the lender too can receive only 80.

### <span class="toc-sec"></span>Between now and ahead

<a id="db-now-later"></a>Debt is turning value ahead that does not yet exist into money now, and using it. **Between moving ahead and the burden coming into view, there is a gap in time.**

<figure class="glow-card reader-figure" data-zoom data-zoom-title="Until the due date one moves on without paying back; whether to pay or hand over is settled at the single point of the due date"><svg viewBox="0 0 360 262" xmlns="http://www.w3.org/2000/svg" role="img" class="fig-compact" aria-label="A figure with time on the horizontal axis and the company value V on the vertical axis. There is a horizontal dotted line at the height of the promised amount B. From now to the due date T is a colored band, the time of putting off repayment and moving ahead with leverage. During this time the company value goes up and down bit by bit. There is a vertical line at the due date T, where the settlement comes all at once. Two paths start from the same place: one ends above B at the due date, paying back and keeping the rest; the other ends below B, handing over the whole company."><defs><marker id="cd-time-arrow" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M2 1L8 5L2 9" fill="none" stroke="var(--mid)" stroke-width="1.6"/></marker></defs><rect x="40" y="30" width="190" height="180" fill="var(--navy)" fill-opacity="0.08"/><g fill="none" stroke="var(--mid)" stroke-width="1"><line x1="40" y1="210" x2="350" y2="210" marker-end="url(#cd-time-arrow)"/><line x1="40" y1="210" x2="40" y2="22" marker-end="url(#cd-time-arrow)"/></g><line x1="40" y1="130" x2="236" y2="130" stroke="var(--mid)" stroke-width="1" stroke-dasharray="4 3"/><line x1="230" y1="30" x2="230" y2="210" stroke="var(--ink)" stroke-width="2"/><polyline points="40,112 60,104 78,116 96,96 114,104 132,86 150,98 168,80 186,90 204,72 218,78 230,66" fill="none" stroke="var(--coral)" stroke-width="2.4"/><polyline points="40,112 58,122 76,110 94,128 112,120 130,142 148,134 166,156 184,148 202,170 216,164 230,182" fill="none" stroke="var(--navy)" stroke-width="2.4"/><circle cx="230" cy="66" r="4" fill="var(--coral)"/><circle cx="230" cy="182" r="4" fill="var(--navy)"/><g font-size="12" fill="var(--mid)"><text x="44" y="20">Company value V</text><text x="34" y="134" text-anchor="end">B</text><text x="348" y="226" text-anchor="end">time</text><text x="40" y="226" text-anchor="middle">now</text><text x="230" y="226" text-anchor="middle">due date T</text></g><g font-size="12" fill="var(--ink)"><text x="135" y="46" text-anchor="middle">Repayment is put off while</text><text x="135" y="60" text-anchor="middle">moving ahead with leverage</text><text x="135" y="200" text-anchor="middle" fill="var(--mid)">The value moves bit by bit</text><text x="238" y="46">Settled all at once</text><text x="240" y="70" fill="var(--coral)">If above: pay back</text><text x="240" y="84" fill="var(--coral)">and keep the rest</text><text x="240" y="178" fill="var(--navy)">If below: hand over</text><text x="240" y="192" fill="var(--navy)">the whole company</text></g><g font-size="11.5" fill="var(--mid)"><text x="16" y="250">The paths are made up, to show the shape</text></g></svg><figcaption>Until the due date one moves on without paying back; whether to pay or hand over is settled at the single point of the due date</figcaption></figure>

Until the due date, one moves on with repayment put off, and the company's value moves bit by bit. If, as in this example, there is no promise to pay along the way, the settlement comes all at once, at the single point of the due date.

Technical debt and comprehension debt do not have a fixed day for paying back. What this page wants to borrow here is that there can be a gap in time between moving ahead and the burden coming into view.

### <span class="toc-sec"></span>Between what one bears oneself and what others bear

<a id="db-self-other"></a>In the number example, when the value ahead is 80, the lender bears the missing 20. The shareholders may lose the money they put in, but they do not pay the shortfall as well. **The line of debt is also a line that says how far one bears things oneself and from where others bear them.**

### <span class="toc-sec"></span>If the shareholder and the lender are the same person

<a id="db-future-self"></a>So far, the shareholders and the creditors have been different people. The shareholders' loss stops at E (limited liability), and the part that falls short is taken by other people, the creditors.

<a id="db-same"></a>If one and the same person held all the shares and had also lent the company all the money it borrowed, the two lines would come together and become one. This is because the shareholders' share Max[0, V − B] and the creditors' share min[V, B] add up to V, whatever V is.

In terms of profit and loss, leaving out interest, it is V − (B + E), a slanting line with no bend. This addition is arithmetic from the two lines in the figure.

Coming together does not mean that the debt disappears. **Because there is no other person to take on the loss, everything, both what has grown and what has shrunk, comes back to that person.** If one asks who bears it, the answer becomes oneself.

<details><summary>Sources</summary>

Sources: The bibliographic details of Merton, and of the later paper of which Merton was one of the authors, are in the sources of the chapter "How has debt been described until now?". The places drawn on in this chapter are as follows. [Merton (1974)](https://doi.org/10.1111/j.1540-6261.1974.tb03058.x): the creditors' share at the due date, min[V, B], and the passage on whether to pay or hand over the company are on pp.452–453. That the shareholders' share Max[0, V − B] is the same as the formula for a call option is on p.454, "(10) and (11) are identical to the equations for a European call option on a non-dividend-paying common stock where firm value … corresponds to stock price and B corresponds to the exercise price". The riskiness is on p.463, "the equity of a levered firm must always be at least as risky as the firm". The premium for risk is on p.454, "It seems reasonable to call R(τ) − r a risk premium" (τ is the time left until the due date). Dividing it into a put, and reading the premium as the price of the floor, are this page's reading / [Gray, Merton & Bodie (2006)](https://www.nber.org/papers/w12637.pdf): the view that derives the shares of debt and equity from assets is on p.3, "the values of liabilities are derived from assets", "Default happens when assets cannot service debt payments"; p.12, "The debt of the corporate sector can be described as default-free debt combined with a short of a put option on corporate assets"; and Figure 4, "Debt (=Default-free value of debt minus implicit put option)", "Equity (Implicit call option)". The gist in the text is Claude's

</details>

## Applied to the five stages of creation

<!--OPEN-->

Applying it is on hold. Whether debt can be seen as one process rising up from a field has not yet been judged.

## What does debt refer to within project design?

<!--OPEN-->

<a id="db-site"></a>This site has been following the driving source of projects. If debt is leverage, one can ask why people go so far as to take on debt in order to move ahead. **This question is one side of the question of what moves a project.** The reader "[Will AI Settle the Comprehension Debt Built Up over Time?](comprehension-debt.html#cd-why)" (in Japanese) follows this question as a matter of comprehension debt and the growth of the mind.

Debt is one of what this site calls concepts in between: concepts that stand among several things and connect them while keeping their distinctions. At present it is placed between accounting and finance (see: [Contents: Concepts in Between](knowledge-map.html) (in Japanese)).

## How might it be received depending on the stage?

<!--OPEN-->

<a id="db-stages"></a>The word debt, too, may sound like borrowed money to pay back, or like leverage for moving ahead, depending on the stage of development of the person who receives it.

That the same word is received differently depending on the receiver's stage of development is the basic hypothesis that the reader pages on this site place. The features of each stage as a whole are in "<a href="stage-descriptions-en.html#stage-features" data-peek-remote>Features of the stages</a>".

Here that hypothesis is tried on the word debt. The table below lines up in pairs, one row per stage, the statements in the original source on which the inference was based (main anxieties and fears) and, inferred from them, which side of the word debt seems likely to be seen first. The order of the stages is not a ranking of better and worse (see: <a href="developmental-stages-en.html#the-stages-are-not-a-ranking-of-better-and-worse" data-peek-remote>The stages are not a ranking of better and worse</a>).

<div id="db-stages-table" data-peek-title="How &quot;debt&quot; is received">

<!--WORD-TABLE:comprehension-debt-en-->

</div>

When the inferences in the table are lined up, the word debt seems, at every stage, to touch what one does not want to lose at that time. Being abandoned, losing certainty, losing control, not fulfilling one's potential: these are the fears. For people at any stage, debt may be a word that reaches some part of their own fear. This reading is Claude's conjecture.

How people seem likely to deal with the gap itself, when they notice that they do not fully understand what they are using, is placed separately in the table in "[What Is Comprehension Debt?](comprehension-debt-term-en.html#cdt-gap-stages)".

### What pain is being unable to pay back received as, stage by stage?

<a id="db-shame"></a>Being unable to pay back is sometimes received not only as interest and collection but also as a feeling of shame or guilt. That tie remains inside words too.

The German word Schuld means both debt and guilt (blame). The philosopher Friedrich Nietzsche, in the second essay of *On the Genealogy of Morality* of 1887, wrote that Schuld (guilt), a central concept of morality, came out of the very material concept Schulden (debts) (§4).

Nietzsche goes on to write that in old arrangements the creditor was allowed to look down on a debtor who could not pay as someone beneath the creditor, and to mistreat them (§5). It is a view in which being unable to pay back was also to be placed on the side that is looked down on.

Whether that pain comes as shame or as guilt may also differ by stage. Cook-Greuter writes about shame and guilt, too, stage by stage.

| Stage | Cook-Greuter's statements | Applied to debt (this page's reading) |
|---|---|---|
| Conformist | Shame is a common response to breaking the rules and to undesired consequences of one's actions (p.32). The shame and embarrassment when "shoulds" are not fulfilled can be crushing (p.34) | Being unable to pay back comes as shame before one's group |
| Achiever | They may feel guilt even for consequences that were unintentional or unavoidable (p.48). Depression most often comes in the form of guilt for not having fulfilled their goals and ideals (p.50) | Being unable to pay back comes as guilt toward one's own goals |

That the one word Schuld says debt and guilt together also looks like the form in which one of these ways of receiving has remained inside a word. This overlaying is this page's reading.

<details><summary>Sources</summary>

Sources: [Cook-Greuter (2013)](https://web.archive.org/web/20140928135208/http://www.cook-greuter.com/Cook-Greuter%209%20levels%20paper%20new%201.1%2714%2097p%5B1%5D.pdf) "Nine Levels of Increasing Embrace in Ego Development" (checked in the text; the table is from pp.27, 34, 40, 50, 58, 72, 73, 85; the passages on shame and guilt are on p.32, "Shame is a common response to transgressions and for undesired consequences of one's actions"; p.34, "The sense of "shoulds" and "oughts" and sense of shame and embarrassment if those shoulds are not fulfilled can be crushing"; p.48, "They now may feel guilt for consequences of actions even when these were unintentional or unavoidable"; p.50, "Conscientious persons most often suffer depression in the form of guilt for not having fulfilled their goals and ideals"; page numbers are those printed in the paper) / Nietzsche, *Zur Genealogie der Moral. Eine Streitschrift*, 2nd edition (Leipzig: C. G. Naumann, 1892; first edition 1887), second essay (text checked in the [copy at the Internet Archive](https://archive.org/details/zurgenealogieder00niet) [a book of the University of North Carolina Library]). §4, "jener moralische Hauptbegriff „Schuld" seine Herkunft aus dem sehr materiellen Begriff „Schulden" genommen hat"; §5, "ein Wesen als ein „Untersich" verachten und misshandeln zu dürfen". The English translation is Samuel's *The Genealogy of Morals* (T. N. Foulis, 1913; [Project Gutenberg #52319](https://www.gutenberg.org/ebooks/52319), text checked in the copy at the mirror [gutenberg.pglaf.org](https://gutenberg.pglaf.org/5/2/3/1/52319/52319-0.txt)), where a translator's note says ""schuld" means both debt and guilt". The gist in the text is Claude's

</details>

## How far is it fact, and from where is it analogy?

<!--OPEN-->

<a id="db-metaphor"></a>Debt in accounting and finance is a duty fixed by contract or law (in accounting it also includes what is close to a legal duty). In borrowing like that of the number example, who receives what and who takes the loss are decided by the terms of the contract. The shares in the number example, too, can be calculated from that promise.

Technical debt, comprehension debt and debt that remains in the mind are names that borrowed this promise as an analogy. Cunningham, too, writes that shipping first-time code is "like" going into debt. **The lenders when one takes on comprehension debt (one's own future selves, and the people who rely on one) are not lenders under a contract.**

## Held questions

<!--OPEN-->

- In the analogies of technical debt and comprehension debt, who corresponds to the shareholders' side (the people who take what is above the line and hold the side of leverage)?
- Besides between accounting and finance, among what other things does the concept of debt stand?
- How is the rule of double-entry bookkeeping, by which one transaction is written on both the debit side and the credit side, written in the originals (such as Pacioli's book of 1494)?

<a id="db-views"></a>Next are pjdhiro's views (translated by Claude). They have not yet been checked against original sources, so they are placed here and not in the main text.

- In accounting, debt tends to be seen through a negative image, as borrowed money to be paid back some day, but in finance it is also leverage. The places where the word debt comes up may also be sources of value.
- Debt in accounting and in finance is easy to understand when read as a contrast between a conservative view that prepares for uncertainty from the side of loans that are never paid back, and a view of it as a creative arrangement of society that draws out a company's value by dividing up who takes on the loss.
- Debt raises the danger, so it is a cause of fear and also an expression of desire.
- Profit can be produced by quietly making customers or society carry the loss. No judgment of good or bad is made about this form.
- Is debt not a matter of the mind in the first place? Contracts, money and knowledge are seen as its expressions.
- The driving source that makes one want to move ahead even at the cost of taking on debt may be something that cannot be stopped, like Falling (see: [What Is Falling?](falling-en.html)) (as a conjecture).

## Related

<!--OPEN-->

- [Will AI Settle the Comprehension Debt Built Up over Time?](comprehension-debt.html) (in Japanese): a reader that applies the shape of debt to comprehension debt. To whom does the burden go, and why do people take on debt?
- [What Is Comprehension Debt?](comprehension-debt-term-en.html): the definition and history of the term comprehension debt
- [What Is the Shape of Debt?](shape-of-debt-en.html): borrows the promise called debt as an analogy and looks at what becomes of a gap that was put off
- [Connecting Technical, Management, Mind and Comprehension Debt to the Shape of Debt](debt-shapes-en.html): applies the shape of debt to technical debt, management and organizational debt, ego development, comprehension debt and the innovator's dilemma, and lines them up in tables with the same columns
- [Contents: Concepts in Between](knowledge-map.html) (in Japanese): a place for gathering this site's important concepts and thinking while sorting them

## About this page

pjdhiro decided to make debt an independent page as a concept separate from comprehension debt, to place debt between accounting and finance as a concept in between, and to put in the main text only what can be checked in original sources, with pjdhiro's views placed in the held questions. The title is provisional. The provisional definition and the number example were put together by Claude from Merton's promise. The figure of accounting and finance, the passage on the same person, the detour on margin buying and the history of credit were moved from the reader "Will AI Settle the Comprehension Debt Built Up over Time?". Only originals whose text could be read were used.

## Sources

They are in the "Sources" folds of each chapter.
