---
title: "What Is Quantum Field Theory?"
status: English edition of READER-quantum-field-theory.md, translated by Claude (2026-12-29, brought up to date on 2027-01-01) from the Japanese version last updated on 2026-12-29. The version it was translated from is recorded in docs/en-editions/translated-from.tsv. The UML marks and the figure drawn from them stay on the Japanese page only. Links to pages without an English edition go to the Japanese page with "(in Japanese)". When the Japanese page changes, change this page in the same piece of work.
date: 2026-12-29
---

# What Is Quantum Field Theory?

<div class="reader-lead glow-card" id="qft-gist"><span class="reader-lead__label">In short</span>
<p>On this page Claude, at pjdhiro's request, has read David Tong's lecture notes in the original and explains where, in quantum field theory, particles are thought to come from.</p>
<p>Question: where do particles such as electrons and photons (the particles of light) come from?</p>
<p>Answer for now: quantum field theory takes as its starting point fields that are spread out through space, and pictures particles as ripples (excitations) of a quantized field.</p>
<p>Outline: the page first sets down a provisional definition, then looks at how the theory has been described and named, why this framework was needed and its fine points, and goes on to the five stages of creation and how the theory is used within this site.</p>
</div>

<p class="reader-summary__title">Overview</p>

<p class="reader-lead"><span class="reader-lead__label">Note</span>This page briefly introduces the standard account found in physics textbooks, without using formulas.</p>

<p class="reader-lead"><span class="reader-lead__label">Question</span>Where do particles such as electrons and photons (the particles of light) come from?</p>

<div class="reader-lead"><span class="reader-lead__label">Current answer</span>
<p>In quantum field theory, the field comes first, and particles are seen as something derived from the field. Only when the field is quantized does the concept of a particle emerge (Tong's lecture notes, chapter 0).</p>
<p>Photons, the particles of light, appear from the electromagnetic field, and electrons appear from the electron field. There is one field for each type of fundamental particle that appears in nature (same place).</p>
</div>

<details><summary>Key points — definition, this page's viewpoint, degree of certainty</summary>

<div class="tablefit cols-2">

| Item | Content |
|---|---|
| Definition on this page | A framework of physics that takes fields spread out through space as its starting point, quantizes the fields, and pictures particles as excitations of a field |
| This page's viewpoint | It looks only at where particles come from, and presents the standard textbook account, checked against the relevant sections of the original source |
| Degree of certainty | The statements on physics in the text are the standard textbook account. Claude's application of that account to the five stages of creation is provisional |

</div>

</details>

## How can quantum field theory be provisionally defined?

<!--OPEN-->

<a id="qft-definition"></a>This page provisionally places quantum field theory as follows. The defining sentences are a proposal that Claude put together from chapter 0 and section 2.4 of the lecture notes.

**Quantum field theory is a framework of physics that takes fields spread out through space as its starting point, quantizes the fields, and pictures particles as excitations of a field. There is one field for each type of fundamental particle. It can handle states in which the number of particles is not fixed.**

## How has quantum field theory been described until now?

<!--OPEN-->

<a id="qft-sayings"></a>David Tong, who wrote the lecture notes, has given a talk for a general audience. The title of the talk is "Quantum Fields: The Real Building Blocks of the Universe".

<figure class="reader-video"><div class="reader-video__frame"><iframe src="https://www.youtube-nocookie.com/embed/zNVQfWC_evg" title="Video: Quantum Fields: The Real Building Blocks of the Universe - with David Tong (The Royal Institution, YouTube)" loading="lazy" allow="accelerometer; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe></div><figcaption>Video: “<a href="https://www.youtube.com/watch?v=zNVQfWC_evg">Quantum Fields: The Real Building Blocks of the Universe - with David Tong</a>” (The Royal Institution, YouTube)</figcaption></figure>

The lecture notes begin from the difference between how electrons and light are treated in classical physics (physics before quantum theory). In classical physics, electrons were postulated to be the smallest parts of nature. Light was something derived from a field, as a ripple of the electromagnetic field (chapter 0).

In the quantum world, both electrons and light behave like waves and also like particles. Which, then, should be taken as the starting point, the particle or the field? Tong asks this question (chapter 0). The answer of the lecture notes is that the view that takes the field as the starting point is the most useful (chapter 0).

The lecture notes also quote the physicist Julian Schwinger: "When you begin with field equations, you operate on a level where the particles are not there from the start. It is when you solve the field equations that you see the emergence of particles" (section 5.3).

## Where did the name quantum field theory come from?

<!--OPEN-->

<a id="qft-origin"></a>In English it is called quantum field theory, abbreviated as QFT (chapter 0). In Japanese it is *ba no ryōshiron* (場の量子論).

As the name says, it is a theory that quantizes fields. Quantization is a procedure for making a quantum theory from the equations of classical physics. Chapter 2 of the lecture notes applies to fields the procedure that replaces the quantities of classical physics with operators (canonical quantization) (section 2.1).

🚧 When the name was first used, and by whom, is under construction.

## Why was quantum field theory needed?

<!--OPEN-->

<a id="qft-why"></a>Tong gives, as a motive continuing from classical physics, that a force is passed on through a field from what is near (locality). On top of that, Tong adds two answers to the question of why quantum field theory (chapter 0).

The first is that when quantum mechanics and special relativity are put together, the number of particles is no longer conserved. Particles are not things that were made at the beginning of the universe and have remained ever since. Particles are born and disappear. Attempts to rewrite the Schrödinger equation for a single particle so that it fits relativity all fail. A new framework was needed to handle states in which the number of particles is not fixed. That framework is quantum field theory (chapter 0).

The second is that particles of the same type are all exactly the same. Suppose we could compare a proton that came from a supernova 8 billion light years away with a proton made in an accelerator on Earth: the two would be exactly the same. Tong raises the explanation that they are the same because they are made from the same stuff filling the universe, and writes that something close to this is what happens. That stuff is the field of the proton. Seen in more detail, it is the quark field and the gluon field (chapter 0).

## Fine points hidden in the shadow of quantum field theory

<!--OPEN-->

<a id="qft-details"></a>Beneath the single phrase that particles appear from a field, there are fine distinctions. Here are five that were checked in the lecture notes. The first and second below are about fields without interaction.

- **A field can be written as a superposition of countless oscillations.** The simplest field, one without interaction (a free field), can be written as a superposition of countless simple harmonic oscillations, one for each momentum, whose frequency depends on that momentum. To quantize the field is to quantize those countless oscillations (section 2.1).
- **The vacuum is the state of lowest energy, with not a single particle in it.** When an operator that creates one particle (a creation operator) is applied to it, it becomes a state with one particle. When the operator is applied many times, it becomes a state with several particles (sections 2.3–2.4).
- **The spin of the field determines the nature of the particle.** When a field of spin 0 is quantized, particles of spin 0 appear (section 2.4). A field of spin 1/2 must be quantized as fermions. There is a theorem that fields of integer spin are quantized as bosons, and fields of half-integer spin as fermions (the spin-statistics theorem, section 5.2).
- **If the wrong way of quantizing is used, the theory does not hold up.** When a field of spin 1/2 is quantized in the same way as a field of spin 0, the energy no longer has a lowest level (sections 5.1–5.2). When it is quantized as fermions, two particles of the same kind can no longer enter the same state (the Pauli exclusion principle, section 5.2.1). It can be confirmed that a particle of this field, even at rest, has an intrinsic angular momentum of 1/2 (same place). This 1/2 is the value in the units ħ = c = 1, which the lecture notes set in section 0.1.
- **There is an unsolved question about the energy of the vacuum.** When it is calculated, the energy of the vacuum comes out infinite, and it is usually handled by resetting it to zero (section 2.3). But gravity should feel that energy too. The energy of the vacuum should show up as the cosmological constant. What corresponds to the observed cosmological constant is a value much smaller than the other scales of particle physics. Why does the zero-point energy of fields not act there, or, if it does, what cancels it so very precisely? Tong writes that no one knows the answer (the cosmological constant problem, section 2.3.1). On the other hand, differences in the energy of vacuum fluctuations can be measured as a force between two plates (the Casimir force). It was predicted in 1948 and observed 10 years later (section 2.3.2).

🚧 Other fine points are under construction.

## Applied to the five stages of creation

<!--OPEN-->

<a id="qft-five-stages"></a>In the analogy "Quantum field theory" on the concept page "[Current State Analysis Framework for Creation](creation-framework-en.html#cf-qft)", the textbook account of an electron being born from a field is applied to the five words field, wave, edge, vortex and bundle. Nothing in the account has been found that would correspond to the edge, and so that place is left empty. The lecture notes themselves are not written in five stages; it was Claude who matched the account to the five words.

## How is quantum field theory used within this site?

<!--OPEN-->

<a id="qft-in-site"></a>This site draws on quantum field theory in the following places. In each case the site only sees the structures as similar, and does not say that the same law is at work.

- [Current State Analysis Framework for Creation](creation-framework-en.html#cf-qft): in the analogy "Quantum field theory", the account of an electron being born from a field is applied to the five words
- [Love-Driven Development: What shape does creation take?](ldd-creation-en.html): the point that the name electron is a word people applied to a certain way a field vibrates is added to a passage on how names come to be given
- [What Is a Gravity Well: What Happens When You Look Ever Closer?](looking-closer-en.html): it draws on the account of how pairs of electrons and positrons around an electric charge screen that charge

## How might it be received, depending on the stage of development?

<!--OPEN-->

It can be inferred that the term quantum field theory may be received in different directions depending on the stage of development of the mind. The same explanation, "particles appear from a field", can sound like something that has nothing to do with daily life, like the territory of experts, or like a change in the way of seeing things. The table below pairs, stage by stage, the statements of the original source with an inference from them.

<!--WORD-TABLE:quantum-field-theory-en-->

## Held questions

<!--OPEN-->

- Why does the energy of the vacuum not show up in the cosmological constant at the size estimated?
- When the account that particles appear from a field is borrowed for looking at things outside physics, how far can one say the two are similar?

## How this page was made

Claude read and checked, in the text itself, chapter 0, section 2.1, sections 2.3–2.4 and sections 5.1–5.3 of David Tong's lecture notes "Quantum Field Theory". In the Japanese original, the translations from the English of the lecture notes are by Claude. The title and channel of the video were checked against the video's information on YouTube. The content of the video is not used as a source for the text of this page. How the theory is used within this site was compiled by Claude from the public pages. The defining sentences are Claude's proposal and are waiting for pjdhiro's judgment.

## Sources

<details><summary>Sources</summary>

- Tong, D. (2006–2007). *Quantum Field Theory* (lecture notes for the University of Cambridge Part III Mathematical Tripos). [Page of the lecture notes](https://davidtong.org/teaching/quantum-field-theory/). Places drawn on: chapter 0, Introduction (at the start of the PDF of chapter 1); section 2.1; section 2.3; section 2.3.1; section 2.3.2; section 2.4; sections 5.1–5.3
- The Royal Institution. "[Quantum Fields: The Real Building Blocks of the Universe - with David Tong](https://www.youtube.com/watch?v=zNVQfWC_evg)" (YouTube)

</details>
