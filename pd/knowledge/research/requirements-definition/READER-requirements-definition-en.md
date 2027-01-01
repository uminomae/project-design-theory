---
title: "What Is Requirements Definition?"
status: English edition of READER-requirements-definition.md, translated by Claude (2027-01-01) from the Japanese version last updated on 2026-12-31. The version it was translated from is recorded in docs/en-editions/translated-from.tsv. The UML marks and the figure drawn from them stay on the Japanese page only. Links to pages without an English edition go to the Japanese page with "(in Japanese)". When the Japanese page changes, change this page in the same piece of work.
date: 2027-01-01
---

# What Is Requirements Definition?

<div class="reader-lead glow-card" id="req-gist"><span class="reader-lead__label">In short</span>
<p>On this page Claude looks into standards and public guides to answer pjdhiro's question, and explains the term requirements definition (<em>yōken teigi</em>).</p>
<p>Question: what is it that one does in requirements definition, and what do the standards in general use decide?</p>
<p>Answer for now: it is the work of writing down what the thing to be made has to satisfy, in a form the people involved can agree on, and the standards decide the content of that work and what is written.</p>
<p>Outline: from a provisional definition the page goes on to an overview of the standards, looks at how the words divide, at examples of what is written, and at how requirements that cannot be fully decided are handled, and checks where it overlaps with project design.</p>
</div>

<p class="reader-summary__title">Overview</p>

<p class="reader-lead"><span class="reader-lead__label">Question</span>What is it that one does in requirements definition? What standards are there in general use, and what does each decide? Can making a requirements definition generally be called project design?</p>

<div class="reader-lead"><span class="reader-lead__label">Current answer</span>
<p>Requirements definition is the work of drawing out the wishes and needs of the people involved, writing down what the thing to be made has to satisfy, and agreeing on it. In the 2019 guide of IPA (the Information-technology Promotion Agency, Japan), it is the name of a process between planning and basic design. The English term requirements engineering points to a wide range that includes managing changes in requirements.</p>
<p>When international standards, bodies of knowledge, a certification and public guides are lined up, then, within the range whose text could be read, the work of drawing out, analyzing, writing, checking and managing is nearly common to them. How much is included, and what is written, differ from standard to standard.</p>
<p>No standard that treats requirements definition and project design as the same thing was found in the range looked into. The two overlap where the content and scope of the thing to be made are decided. Schedule, cost and team structure are placed elsewhere by the three whose placing could be confirmed (SWEBOK, IPA and the Digital Agency).</p>
</div>

<details><summary>Key points — definition, standards, differences between the words, how it relates to project design</summary>

<div class="tablefit cols-2">

| Item | Content |
|---|---|
| This page's provisional definition | The work of drawing out from the people involved what the thing to be made or changed has to satisfy, writing it down in a form they can agree on, and correcting it when it changes |
| Kinds of standards | An international standard (ISO/IEC/IEEE 29148), bodies of knowledge (SWEBOK, BABOK, PMI), a certification (IREB CPRE), Japanese public guides (the Common Frame, IPA, the Digital Agency) |
| *Yōbō*, *yōkyū* and *yōken* | In the division used by IPA's 2026 guide, *yōbō* (wishes) are hopes and troubles, *yōkyū* (demands) are what one wants to realize, and *yōken* (requirements) are matters that must be realized. In English, any of them can be called a requirement |
| When it cannot be fully decided | There are such ways of handling it as writing down what is not decided, adding to it in each short stretch, and making the rules for changes first |
| How it relates to project design | They overlap in the content and scope of the thing to be made. Schedule, cost and team structure are elsewhere in the three standards that could be confirmed |

</div>

</details>

## How can requirements definition be provisionally defined?

<!--OPEN-->

<a id="req-definition"></a>This page provisionally places requirements definition as follows.

**Requirements definition is the work of drawing out from the people involved what the thing to be made or changed has to satisfy, writing it down in a form they can agree on, and correcting it when it changes.**

This definition is a foothold taken from where the standards lined up in the next chapter overlap. "Agree" rests on IPA's guide and the Common Frame, and "correcting it when it changes" on IREB and SWEBOK. Some Japanese guides call it requirements definition only up to finishing the writing and handing it to the next process.

## What do the standards in general use decide about requirements definition?

<!--OPEN-->

<a id="req-sayings"></a>*Dejitaru Daijisen* explains *yōken teigi* (requirements definition) as defining, in the development of software and information systems, the performance that is needed, the functions that should be implemented, and so on. It also writes that the stage before it is sometimes called *yōkyū teigi* (the definition of demands) and kept separate.

In practice, a number of organizations have gathered the content of this work into standards and guides. The table below is an overview of them.

<a id="req-standards"></a>

<div class="tablefit cols-5 ks-stack">

| Standard | Range covered | Work it decides | What is written | What it places elsewhere or does not decide |
|---|---|---|---|---|
| **ISO/IEC/IEEE 29148:2018** (international standard, 2nd edition)<br>The Japanese version is **JIS X 0166:2021** | System and software products and services. The whole life cycle | Defining requirements at three layers: business, stakeholder, and system and software. In addition, managing requirements | Requirements specifications for each layer (BRS, StRS, SyRS, SRS) and their content | Cannot be checked from the public abstract and table of contents |
| **SWEBOK Guide v4.0** (the body of knowledge of the IEEE Computer Society), the chapter on requirements | Software | Eliciting, analyzing, specifying, and validating. In addition, managing | A specification of requirements. It names ways of writing such as prose, acceptance criteria and models | It does not deal with requirements that constrain the project, such as cost, schedule and staffing, and points to the chapters on management and on process |
| **IREB CPRE** Foundation Level syllabus 3.3.0 (2026, an international certification) | Any kind of system. The main object at present is systems in which software plays a large part | Eliciting, documenting, validating and managing. Analysis and the resolution of conflicts are included in the work of eliciting | Requirements specifications, a product backlog, prototypes and others | It holds that there is no single way of proceeding that works everywhere, and asks that one be put together to fit the setting |
| **BABOK Guide v3** (IIBA's body of knowledge for business analysis) | Cannot be checked from the public figure and table of contents | Planning and monitoring, elicitation and collaboration, requirements life cycle management, strategy analysis, requirements analysis and design definition, solution evaluation | Four kinds of requirements: business, stakeholder, solution and transition. Business requirements can be applied to a whole enterprise, a part of the business, or a single initiative | Cannot be checked from the public figure and table of contents |
| **PMI**, *Requirements Management: A Practice Guide* | Most projects and programs | Shows the work of developing and managing requirements as tasks, knowledge and skills | Cannot be checked from the public introductory text | It leaves the broad treatment to the PMBOK Guide, and the fine practice to *Business Analysis for Practitioners* |
| **Common Frame 2013** (*Kyōtsū Frame*, IPA) | From the conception of software to development, operation, maintenance and disposal. Both those who order and those who develop | Defining the requirements of the business and the requirements asked of the system, and agreeing on them with stakeholders. As separate processes there are system requirements definition and software requirements definition | It does not decide standard deliverables | It does not decide kinds and formats of documents, the timing of processes, or the method of development |
| **IPA**, *Guide to requirements definition for users*, 2nd edition (2019) | Information systems of companies. Requirements definition carried out mainly by the side that uses the system | Acquiring, analyzing and documenting business demands, and specifying and confirming the demands for systematization. Also planning and monitoring the work of requirements definition itself | A requirements document, and the documents that support it: business flows, data, screens, non-functional matters and others | Making the systematization plan and the project plan is placed in the planning process before it |
| **Digital Agency** (Japan) DS-100, *Digital Government Standard Guidelines* (revised June 2026) | Information systems of the government | Making the functional and non-functional requirements clear on the basis of the business requirements, and fixing them before design and development | A requirements document (business requirements, functional requirements, non-functional requirements, a proposal for realization) | Goals, schedule, budget and team structure are placed in the project plan |

</div>

<details><summary>Note — how much was read in writing this table</summary>

- ISO/IEC/IEEE 29148 was checked in the public abstract of the standard. JIS X 0166 was checked in the table of contents, introduction and scope in the Japanese Standards Association's preview. The text of the standard has to be paid for.
- 29148 was reviewed and confirmed in 2024. ISO's page as of December 2026 says that it is expected to be replaced shortly by a draft revision (DIS).
- The BABOK Guide was checked in the public table of contents and the figure classifying requirements, and PMI's guide in the public introductory text.
- Common Frame 2013 was checked in IPA's overview document and in Appendix 1 of the *Guide to requirements definition for users*.
- For the other four, the relevant chapters of the text made public were read.

</details>

### The work common to the standards

<a id="req-flow"></a>When the flow of work is lined up across the standards whose text could be read, five kinds of work are nearly common (this page's reading). In parentheses are the names each standard uses.

<div class="tablefit cols-2">

| Work | What is done |
|---|---|
| Draw out | Gather the wishes and needs of the people involved, and the problems of the present state ("elicitation" in SWEBOK and IREB; *kakutoku*, acquisition, in IPA) |
| Analyze | Find overlaps and contradictions, adjust conflicts, and set priorities ("analysis" in SWEBOK; *bunseki*, analysis, in IPA. SWEBOK places priorities in a separate section) |
| Write | Write it down in a form that reaches the people who come after ("specification" in SWEBOK; "documentation" in IREB; *bunshoka*, documenting, and *shiyōka*, specifying, in IPA) |
| Check | See whether what was written has errors or omissions, and whether it fits the original purpose ("validation" in SWEBOK and IREB; *kenshō*, verification, and *datōsei kakunin*, validation, in IPA) |
| Manage | Keep the agreed requirements, and handle changes ("management" in SWEBOK and IREB; "requirements life cycle management" in BABOK) |

</div>

The five are not always finished once each, in order. SWEBOK writes of the work on requirements as a process that begins at the start of a project and often goes on being refined throughout the life of the software. The same chapter holds that the first four can also be seen as reaching agreement on what is to be made, and management as keeping that agreement over time.

## Where does the term requirements definition come from?

<!--OPEN-->

<a id="req-origin"></a>In *Dejitaru Daijisen*, *yōken* has two meanings: an important matter of business, and a necessary condition. The *yōken* of *yōken teigi* (requirements definition) corresponds to the second meaning (this page's reading).

How it is treated in the standards for information systems has moved as follows.

<div class="tablefit cols-2 ks-stack">

| Year | What happened |
|---|---|
| 2007 | IPA's "Common Frame 2007" newly places two processes, planning and requirements definition |
| 2008 | The international standard ISO/IEC 12207:2008 newly places a stakeholder requirements definition process. IPA explains that the requirements definition process of Common Frame 2007 corresponds to it |
| 2011 | The first edition of the international standard ISO/IEC/IEEE 29148 comes out. According to IPA, when 29148 was being developed, Common Frame 2007 and other materials were proposed from Japan |
| 2013 | "Common Frame 2013" takes in the content of the stakeholder requirements definition process of 12207 as its requirements definition process |
| 2018 | The 2nd edition of 29148 comes out. In 2021 the Japanese version, JIS X 0166, is revised to match it |

</div>

Who began to use the term *yōken teigi* (requirements definition) is 🚧 under construction.

## Why was the work of requirements definition singled out?

<!--OPEN-->

<a id="req-why"></a>IPA's overview explains that the Common Frame added planning and requirements definition in order to secure the quality of demands before development begins. The line of thought is that, because a system is made in order to make a business happen, the demands set out before one begins to make the system become important. It also writes that treating this lightly can lead to rework and rising costs.

IREB's syllabus gives four main reasons why requirements come to have omissions, vagueness and errors.

- People hurry and begin to make it at once.
- Talk does not get through between the people involved.
- People assume that requirements are understood without being said.
- Training and skill in handling requirements are lacking.

When those who make and those who use are separated, wishes are not conveyed if nothing is said. The term requirements definition may have given a name and a place to the work of handling the ways people talk past each other before they begin to make something (this page's reading).

### What do those who order and those who make each take on in requirements definition?

<a id="req-seventeen"></a>There is a guide that writes of talking past each other, narrowing it to the side that orders and the side that makes. It is "17 principles for tackling the move to IT from the furthest upstream", issued in 2006 by IPA's Software Engineering Center. "The furthest upstream" points to the steps before development begins, such as planning and requirements definition.

Article 1 is "The wishes of users and vendors conflict". The company that uses the system wants to work out the requirements at length, and yet wants the cost decided early. The company that makes it wishes for the opposite. The booklet writes that from this discrepancy come cases where development begins before the content is settled, and projects that end in the red.

On that basis it lines up, article by article, what the ordering side and the contracted side each do. Six articles close to requirements definition are taken out here. The others are left out.

<div class="tablefit cols-3 ks-stack">

| Article | What the ordering side does | What the contracted side does |
|---|---|---|
| Article 4<br>Do not go on to the next process without agreement among the stakeholders | Takes confirming agreement to be its own work | Helps with the task of confirming, but makes clear that it cannot take the responsibility |
| Article 9<br>Requirements definition is the responsibility of the ordering side | The business department and the IT department carry it forward together, step in step | Stands on the ordering side and supports it |
| Article 12<br>Requirements that are not expressed are not realized as a system | Strives to express the requirements completely, in documents and prototypes | Goes forward after getting confirmation, without reading between the lines |
| Article 13<br>For requirements not put into numbers, the yardstick differs from person to person | Works together to put into numbers the requirements that can be | The same |
| Article 14<br>There can be no requirements definition that says "the same as now" | Looks not only into the functions there are now but also into how they are used | Asks again about "the same as now" until it becomes concrete requirements |
| Article 17<br>Requirements definition comes with accountability | Explains the requirements correctly | Confirms with the ordering side the content it has understood |

</div>

<details><summary>Sources</summary>

Sources: [IPA/SEC, 「超上流から攻める IT 化の原理原則17ヶ条」 (17 principles for tackling the move to IT from the furthest upstream)](https://web.archive.org/web/20261116080128/https://www.ipa.go.jp/archive/publish/qv6pgp0000000xa0-att/000005109.pdf) (in Japanese; Articles 1, 4, 9, 12, 13, 14 and 17). The names of the articles are Claude's translation of the original names, and the two columns on what each side does were shortened by this page.

</details>

The division is that the side that orders decides, and the side that makes supports. But the explanation of Article 17 does not see it as something that can be decided completely without mistakes. Misjudgments and things one failed to hear do not go away, it writes, and making a system can also be called a process of clearing up such errors and omissions.

## How do wishes, demands, requirements, specifications and design divide?

<!--OPEN-->

<a id="req-words"></a>IPA's 2019 guide writes that there is no standard definition of *yōkyū* and *yōken*. This is because a note in the JIS X 0166 of the time (the 2014 edition) holds that the English word requirement is usually translated as either *yōkyū* or *yōken*.

On that basis, the guide decides to call *yōken* (requirements) those *yōkyū* (demands) that have been written down and agreed on with the people involved. IPA's 2026 guide adds *yōbō* (wishes) and divides them into three. The table below adds specification and design to that division into three, and lines them up with the handling of inquiries as the example.

<div class="tablefit cols-3 ks-stack" id="req-words-table">

| Word | What it refers to | Example |
|---|---|---|
| Wishes (*yōbō*) | Hopes, expectations, troubles | We want to handle inquiries faster |
| Demands (*yōkyū*) | What has been sorted out, on the basis of wishes, as what one wants to realize | We want to classify the content of inquiries |
| Requirements (*yōken*) | Demands made concrete and fixed as matters that must be realized | Inquiries shall be classified into 5 categories, and the department in charge shall be notified |
| Specification (*shiyō*) | Demands or requirements written down systematically | A document that gives the names of the categories and the conditions for notifying |
| Design (*sekkei*) | The agreed requirements worked out in detail into the technical requirements of the system and the requirements of the parts of the software | The screen for the categories, and the makeup of the mechanism that sends notifications |

</div>

<details><summary>Note — where the table comes from</summary>

The rows for wishes, demands and requirements rest on section 1.2 of IPA's *Handbook of requirements management in the age of AI* (2026). The explanation of specification rests on "requirements specification" in IREB's glossary, and that of design on the explanation of basic design in IPA's 2019 guide; this page shortened them. The examples for specification and design were added by Claude.

</details>

The border between requirements and design moves with the position one looks from. SWEBOK gives the example that a design decision by the person who decides the structure of the software (the architect) becomes a requirement for the team that makes the parts under that design.

### Does it point to the same range as the English term requirements engineering?

<a id="req-english"></a>The ranges do not overlap exactly.

<div class="tablefit cols-2">

| Term | Range it points to |
|---|---|
| *Yōken teigi* (requirements definition; Japanese guides) | The process between planning and basic design (IPA's 2019 guide). Or the process of defining the requirements of the business and the requirements asked of the system (the Common Frame, which does not decide its period or order) |
| requirements engineering | The whole of the approach of writing down and managing requirements (IREB's glossary). It also handles changes in requirements |
| requirements analysis | Analyzing the requirements that have been drawn out, in order to understand and write them. Also used as a synonym of requirements engineering (IREB's glossary) |

</div>

On the English side too, the names are divided. SWEBOK acknowledges that requirements engineering is a widely used term, and holds that the chapter on requirements does not use it.

IPA's 2026 guide writes that merely translating the Japanese *yōken teigi* as requirements definition does not let one tell it apart from *yōkyū teigi* (the definition of demands). It recommends showing, where needed, which layer the requirements belong to with words such as stakeholder or system.

## Into what are requirements divided when they are written?

<!--OPEN-->

<a id="req-details"></a>Under the one word requirements there are things of different kinds. The Digital Agency's standard guidelines decide that a requirements document contains business requirements, functional requirements, non-functional requirements and a proposal for realization. Applying the example of handling inquiries from the previous chapter to this division gives the following.

<div class="tablefit cols-3 ks-stack">

| Division | What is written | Example of handling inquiries |
|---|---|---|
| Business requirements | The content of the business that uses the information system | The department in charge takes over an inquiry received at the counter and answers it |
| Functional requirements | The functions the information system has | Classifies inquiries into 5 categories. Tells the department in charge the result. The person in charge can correct the category |
| Non-functional requirements | What the information system has besides its functions: performance, reliability, security, migration, training, operation and others | Tells the department in charge within 1 minute of receiving an inquiry. Limits those who can see the content to the people in charge. Evaluates the accuracy of the classification every month |
| Proposal for realization | A proposal for how it will be realized | Add a function for classifying to the service now used to manage inquiries |

</div>

<details><summary>Note — where the examples come from</summary>

The three functional requirements, and evaluating the accuracy of the classification every month, are examples in section 1.2 of IPA's *Handbook of requirements management in the age of AI*. The other examples, and which division each is applied to, were added by Claude. The figure of 1 minute, too, is there to show a way of writing.

</details>

There are other points that are easily misread.

- **A list of functions alone is not enough**: non-functional requirements include not only speed and safety but also migration, training and operation (the Digital Agency's standard guidelines).
- **There are layers from purpose to function**: IIBA's public figure divides why one makes the change (business requirements), what the people involved need (stakeholder requirements), and what the solution has (solution requirements). What is needed only when moving from the present state (transition requirements) is also placed separately.
- **There are two ways of checking**: *kenshō* (verification), which sees whether what was written satisfies the demands without omission or error, and *datōsei kakunin* (validation), which sees whether the demands themselves fit the purpose (IPA's 2019 guide).
- **Not all demands are made into requirements**: IPA's 2019 guide puts into requirements definition the work of setting priorities and deciding what to drop and what to put off.

## How are requirements that cannot be fully decided in advance handled?

<!--OPEN-->

<a id="req-unknown"></a>The standards do not always presuppose that all requirements are there at the start. IREB's syllabus places among its principles the idea that a change in requirements is not an accident but something normal. The ways of handling it can be read as divided into three (this page's reading).

<div class="tablefit cols-2" id="req-open">

| Way of handling it | Content |
|---|---|
| Write down that it is not decided | The Digital Agency's standard guidelines hold that undecided requirements can become a factor of risk, and ask that the requirements document make clear that they are undecided |
| Decide little by little | SWEBOK writes that in agile, each time one function is made, the work on requirements is done just when it is needed and just as much as is needed. IREB gives, as a guide for choosing an iterative way of proceeding, that many requirements are not known beforehand and emerge and grow within development |
| Decide first how changes are made | Common Frame 2007 puts into the requirements definition process, along with agreement on the requirements, setting the rules for when requirements are changed. The overview of 2013 also gives making the rules for changes beforehand as one of its main ideas |

</div>

There are also guides that ask strongly that everything be decided before going on. Article 3 of IPA's 17 articles is "Putting off the fixing of requirements that decide the success or failure of the project is strictly forbidden". It writes that they should be fixed even if the process has to be extended.

Article 16 of the same booklet writes that, for a new business with many uncertain things, one should consider making it larger in divided stages. Warning against putting off, and dividing into stages, stand side by side in one booklet. Telling which requirements decide success or failure seems to be the work that lies between the two (this page's reading).

There are settings, too, that suit the way of writing everything first. IREB gives, as guides for choosing a linear way of proceeding, cases where the people involved can state the requirements beforehand and cases where a basis is needed for a contract that places the work with an outside party.

The guides themselves have a caution against the reading that agile needs no requirements definition. IPA's 2019 guide writes that it is a misunderstanding to think that requirements definition is unnecessary when one cannot see what lies ahead, and that what such a situation means is that the way of proceeding used until now will not work well.

IREB's guide lines up Scrum's product backlog and a requirements specification as both being collections of requirements, although their names and handling differ.

The way of proceeding itself, making and checking in short stretches, is looked at in "[What Is Agile?](agile-en.html)".

## Applied to the five stages of creation

<!--OPEN-->

The application is on hold. It has not yet been judged whether requirements definition can be seen as one of the processes of the five stages of creation (field, wave, edge, vortex, bundle).

## Can making a requirements definition be called project design?

<!--OPEN-->

<a id="req-project-design"></a>It seems one can go as far as saying that requirements definition takes on a part of project design. One cannot say that the two are generally the same thing.

This site provisionally places project design as [the practice of conceiving, designing and, while moving forward, remaking the form of a project and the very way it proceeds](what-is-project-design.html#pjd-definition) (in Japanese). The table lines up where the standards deal with each of the form and the way of proceeding in this definition.

<div class="tablefit cols-3 ks-stack">

| What project design decides | Where it is placed in the standards | Overlap with requirements definition |
|---|---|---|
| Form: for what, and toward what results | In the Digital Agency's guidelines, requirements definition receives the goals set in the project plan. In IPA's, it receives what was set in planning, and also draws out goals within requirements definition. BABOK includes it among requirements, as business requirements | Differs from standard to standard |
| Form: what is made, and how far the scope goes | In the standards whose text could be read, the center of requirements definition (this page's reading) | Overlaps |
| Way of proceeding: schedule, cost, team structure | SWEBOK places it in chapters such as management, IPA in the planning process before, and the Digital Agency in the project plan. Common Frame 2007 also included requirements concerning schedule | Separate, in the three that could be confirmed |
| Way of proceeding: how the work of requirements definition is carried forward | IREB asks that it be put together to fit the setting. IPA puts the planning and monitoring of requirements definition into its guide | Overlaps within the range of the work of requirements definition |

</div>

The same can be seen from how the words are used. The uses gathered in "[What Is Project Design?](what-is-project-design.html#ps-prior)" (in Japanese) are the planning table of international cooperation, a subject in university education, methods of co-creation between companies and regions, and so on. None of them calls requirements definition project design.

What comes close is Löwy (2019), in software engineering. It separates the design of the system to be made from the design of the project that makes it, and calls the latter project design. In this division, requirements definition is work closer to the side of the system to be made (this page's reading).

Even so, the two cannot be cut apart. When what is to be made changes, schedule and team structure may change too. SWEBOK writes that the people involved need to understand that accepting a change means accepting either an effect on schedule or resources, or a change to other parts of the scope that matches it.

As the form comes into view in requirements definition, one corrects the way of proceeding, and as one corrects the way of proceeding, the requirements that can be decided change too. Seen as this going back and forth, requirements definition may be a place one passes through many times within project design (this page's reading).

Within this site, it is connected with the following pages.

- [Connecting the Standards of Requirements Definition to This Site](requirements-help-en.html) (under construction): lines up, standard by standard, how far each one's scope goes and the pages that can be read next. Places not yet touched on are listed as 🚧 under construction in [How far has the connecting gone?](requirements-help-en.html#rh-progress)
- [Connecting the 12 Principles of Service Design to This Site](service-design-12.html) (in Japanese) (under construction): rereads the twelve articles in the Digital Agency's chapter on planning in the words of this site.
- [What Is a Project?](project-en.html): looks at the undertaking with a time limit to which requirements definition gives form.
- [What is project management?](project-management.html) (in Japanese): in PMI's definition, meeting the requirements of the project is where it is headed.
- [What Is a Plan?](plan.html) (in Japanese): looks at the side of schedule and arrangements, and at why plans go off.
- [What Is Design?](design-en.html): looks at the working of deciding the shape of, and the path to, something that does not yet exist.

## How to do it

<!--OPEN-->

- **Draw out**: gather the wishes and needs of the people involved.
- **Analyze**: examine the demands gathered.
- **Write**: write them down in a form that can be agreed on.
- **Check**: see whether the demands written down are right.
- **Manage**: keep the agreement over time.

In what order to do what is 🚧 under construction.

## How might it be received, depending on the stage of development?

<!--OPEN-->

One can infer that the term requirements definition may be received as pointing in different directions, depending on the stage of development of the mind. The same one remark, "let's do the requirements definition", may sound like being pinned down to one's words, like filling in a prescribed document, or like setting up the questions together. The table below pairs, stage by stage, statements from the original source with what is inferred from them.

<!--WORD-TABLE:requirements-definition-en-->

## Held questions

<!--OPEN-->

- In work outside information systems (events, building organizations, education and so on), what is the work that corresponds to requirements definition called?
- Where can wishes that cannot be fully written as requirements be taken up?
- When the people who decide the requirements and the people who decide the way of proceeding are separate, how does the going back and forth between the two happen?

## About this page

This page was made by Claude, who looked into the standards in general use and lined them up under the same items, for readers who have never studied requirements definition systematically. For the standards, only what was confirmed in the text, abstracts and tables of contents made public is written. Detailed ways of proceeding are not copied out; the sources let readers go to the official pages. In the Japanese original, the translations of English materials are by Claude; on this English page, the wording taken from Japanese materials is Claude's translation. "This page's reading" is attached to Claude's conjectures. The provisional definition is a foothold taken from where the standards overlap.

## Sources

<details><summary>Sources</summary>

- ISO/IEC/IEEE 29148:2018 *Systems and software engineering — Life cycle processes — Requirements engineering* (2nd edition, November 2018. [Wayback record of ISO's page, December 23, 2026](https://web.archive.org/web/20261223200135/https://www.iso.org/standard/72089.html)). The abstract and the status of the edition were checked (on the public page).
- JIS X 0166:2021 『システム及びソフトウェア技術—ライフサイクルプロセス—要求エンジニアリング』 (Systems and software engineering — Life cycle processes — Requirements engineering) (the Japanese Standards Association's [public preview](https://webdesk.jsa.or.jp/preview/pre_jis_x_00166_000_000_2021_j_ed10_ch.pdf), in Japanese). The table of contents, foreword, introduction and scope were checked.
- IEEE Computer Society (2024) *Guide to the Software Engineering Body of Knowledge (SWEBOK Guide)*, Version 4.0, chapter 1, Software Requirements ([official page](https://www.swebok.org/). What was read is [the copy placed on a course page of Aalto University](https://mycourses.aalto.fi/pluginfile.php/2367766/mod_resource/content/3/swebok-v4.pdf)). Checked against the text (printed pages 1-2 to 1-8 and 1-10 to 1-18).
- IREB (2026) *CPRE Foundation Level Syllabus*, Version 3.3.0 ([official PDF](https://hub.ireb.org/media/pages/resources/cpre-foundation-level-syllabus/9c084b1cfd-1787039954/cpre_foundationlevel_syllabus_en_v.3.3.0.pdf); [list of materials](https://cpre.ireb.org/en/downloads-and-resources/downloads)). Checked against the text (pp. 11–12, 17–18, 20, 36–39).
- Glinz, M. (2025) *Glossary of Requirements Engineering Terminology*, Version 2.2.0, IREB ([official PDF](https://hub.ireb.org/media/pages/resources/cpre-glossary/bb302c52fe-1787039949/ireb_cpre_glossary_en_2.2.pdf)). Checked against the text (the entries requirement, requirements analysis, requirements engineering and requirements specification).
- Baumann, L., et al. (2026) *RE@Agile Primer: Syllabus and study guide*, Version 1.5.0, IREB ([official PDF](https://hub.ireb.org/media/pages/resources/cpre-agile-primer-syllabus-and-study-guide/c119b41aae-1787039990/ireb_cpre_re@agileprimersyllabusandstudyguide_en_v1.5.pdf)). Checked against the text (pp. 17–18, 30–31).
- IIBA (2021) "Requirements – Infograph" (a figure of the classification in section 2.3 of the BABOK Guide v3. [Official PDF](https://www.iiba.org/contentassets/38e412c7b77d456297d953de5bf5ca61/requirement-types-infograph.pdf)). Checked against the text. The names of the knowledge areas were checked in [the public table of contents of IIBA KnowledgeHub](https://www.iiba.org/knowledgehub/the-business-analysis-standard/).
- Project Management Institute, *Requirements Management: A Practice Guide* ([Wayback record of PMI's page, October 24, 2026](https://web.archive.org/web/20261024015140/https://www.pmi.org/standards/requirements-management)). The introductory text was checked.
- IPA/SEC (2013) 『共通フレーム 2013 の概説』 (Overview of Common Frame 2013) ([Wayback record](https://web.archive.org/web/20260624174539/https://www.ipa.go.jp/archive/files/000027415.pdf), in Japanese). Checked against the text (slides 5, 7, 9, 22, 32, 43, 46 and 47).
- IPA/SEC (2011) 『ソフトウェア開発の標準プロセス』 (Standard processes of software development) (an example of the provisions for the requirements definition process in Common Frame 2007, 2nd edition. [Wayback record](https://web.archive.org/web/20260925110253/https://www.ipa.go.jp/archive/files/000004771.pdf), in Japanese). Checked against the text (slides 15–16).
- IPA/SEC (2006) 『超上流から攻める IT 化の原理原則17ヶ条』 (17 principles for tackling the move to IT from the furthest upstream) ([Wayback record](https://web.archive.org/web/20261116080128/https://www.ipa.go.jp/archive/publish/qv6pgp0000000xa0-att/000005109.pdf), in Japanese). The whole booklet was checked against the text.
- IPA (2019) 『ユーザのための要件定義ガイド 第 2 版 要件定義を成功に導く 128 の勘どころ』 (Guide to requirements definition for users, 2nd edition: 128 key points that lead requirements definition to success) ([Wayback record](https://web.archive.org/web/20261124083002/https://www.ipa.go.jp/archive/publish/qv6pgp0000000wrt-att/000079352.pdf); [introductory page](https://www.ipa.go.jp/archive/publish/tn20191220.html), in Japanese). Checked against the text (pp. 10, 40, 63, 74–79, 82–83, 87–88, 474–475).
- IPA (2026) 『AI 時代の要求管理ハンドブック』 (Handbook of requirements management in the age of AI), Version 1.0.0 ([official PDF](https://www.ipa.go.jp/digital/kaihatsu/rqr7mi000000f5up-att/req-mgmt-hb.pdf), in Japanese). Checked against the text (the column on "Requirements" in international standards and *yōkyū* and *yōken* in the handbook; section 1.2).
- Digital Agency (2026) 『デジタル・ガバメント推進標準ガイドライン』 (Digital Government Standard Guidelines), DS-100, revised June 12, 2026 ([official PDF](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/e2a06143-ed29-4f1d-9c31-0f06fca67afc/54d8725e/20260715_resources_standard_guidelines_guideline_01.pdf), in Japanese). Checked against the text (Part 3, chapter 2, pp. 38–43; chapter 5, pp. 53–59; chapter 7, pp. 67–69).
- *Dejitaru Daijisen* (Shogakukan), "[要件定義](https://kotobank.jp/word/%E8%A6%81%E4%BB%B6%E5%AE%9A%E7%BE%A9-2137)" (requirements definition) and "[要件](https://kotobank.jp/word/%E8%A6%81%E4%BB%B6-652115)" (requirement) (Kotobank, in Japanese). Checked against the text.
- The sources for how the term project design is used, and for Löwy (2019), are in "[What Is Project Design?](what-is-project-design.html#ps-prior)" (in Japanese).

</details>
