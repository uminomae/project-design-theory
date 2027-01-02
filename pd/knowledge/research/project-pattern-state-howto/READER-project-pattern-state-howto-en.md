---
title: "A Design Pattern for Projects: State"
status: English edition of READER-project-pattern-state-howto.md, translated by Claude (2027-01-01) from the Japanese version last updated on 2027-01-01. The version it was translated from is recorded in docs/en-editions/translated-from.tsv. The UML marks and the figure drawn from them stay on the Japanese page only. Links to pages without an English edition go to the Japanese page with "(in Japanese)". When the Japanese page changes, change this page in the same piece of work.
date: 2027-01-01
---

# A Design Pattern for Projects: State

<div class="reader-lead glow-card" id="psh-gist"><span class="reader-lead__label">In short</span>
<p>Claude wrote this page at pjdhiro's request. It describes how to use State, one of the software design patterns, as a method for designing how a project proceeds.</p>
<p>Question: What should be designed when a way of interacting that worked well yesterday no longer fits today?</p>
<p>Answer for now: Identify the current state with a statement of the form “... is ...” Draw the path between the current situation and the goal with circles and arrows. Decide how to respond in each state.</p>
<p>Outline: The page begins with why to distinguish states and what design cannot change. It then looks at seven steps, an example from <em>Run, Melos!</em>, examples of a service and a screen, and how this method came about. It ends with situations where the method falls short and where to use it.</p>
</div>

<p class="reader-summary__title" id="psh-what">What is the State pattern?</p>

<details id="psh-fig-what" data-peek hidden><summary>How to read the figure: The same request gets a different response depending on the state</summary>

- **Dotted outline**: The place for the current state. What goes inside changes.
- **Red arrows**: Transitions between states.
- **Provisional examples**: Claude made up the request and the two states. There are not always just two states.

</details>

<figure class="glow-card reader-figure"><p class="fig-title"><b>The same request gets a different response depending on the state</b> <a class="info-i" href="#psh-fig-what" aria-label="How to read the figure “The same request gets a different response depending on the state”"></a></p><!--psh-fig:what--><svg xmlns="http://www.w3.org/2000/svg" class="fig-compact fig-w30" viewBox="0 0 450 296" role="img" aria-label="The same person receives the same request, “Could you do this for me?” Within the person there is a place for the current state. When they have room to spare, they reply “Sure.” When they have no room to spare, they reply “I can't today.” They move back and forth between the two states."><text x="225" y="18" text-anchor="middle" font-size="13" fill="var(--ink)">Same request: “Could you do this for me?”</text><path d="M225 28L225 48" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><path d="M221.0 41.0L225 48L229.0 41.0" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><rect x="115" y="54" width="220" height="86" rx="6" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="225" y="76" text-anchor="middle" font-size="13" fill="var(--ink)">Same person</text><rect x="150" y="88" width="150" height="36" rx="6" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5" stroke-dasharray="4 4"/><text x="225.0" y="110.5" text-anchor="middle" font-size="12" fill="var(--ink)">Current state</text><text x="6" y="76" text-anchor="start" font-size="12" fill="var(--ink)">Unchanging</text><text x="6" y="92" text-anchor="start" font-size="12" fill="var(--ink)">owner</text><path d="M190 126L92 184" stroke="var(--ink)" stroke-opacity=".35" stroke-width="1.6" fill="none" stroke-dasharray="4 4"/><path d="M260 126L358 184" stroke="var(--ink)" stroke-opacity=".35" stroke-width="1.6" fill="none" stroke-dasharray="4 4"/><rect x="16" y="188" width="150" height="66" rx="6" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="91" y="212" text-anchor="middle" font-size="13" fill="var(--ink)">Room to spare</text><text x="91" y="238" text-anchor="middle" font-size="12" fill="var(--ink)">“Sure.”</text><rect x="284" y="188" width="150" height="66" rx="6" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="359" y="212" text-anchor="middle" font-size="13" fill="var(--ink)">No room to spare</text><text x="359" y="238" text-anchor="middle" font-size="12" fill="var(--ink)">“I can't today.”</text><path d="M174 210L276 210" style="stroke:var(--coral)" stroke-width="2" fill="none"/><path d="M269.0 214.0L276 210L269.0 206.0" style="stroke:var(--coral)" stroke-width="2" fill="none"/><path d="M276 234L174 234" style="stroke:var(--coral)" stroke-width="2" fill="none"/><path d="M181.0 230.0L174 234L181.0 238.0" style="stroke:var(--coral)" stroke-width="2" fill="none"/><text x="225" y="200" text-anchor="middle" font-size="13" style="fill:var(--coral)" font-weight="700">Transition</text><text x="225" y="284" text-anchor="middle" font-size="13" fill="var(--ink)">The response differs by state</text></svg><!--/psh-fig--></figure>

The State pattern is one of the <a href="design-patterns-en.html">design patterns</a> in software. The owner, which stays the same, and the state, which changes, are described separately. How to respond in each state is decided in advance.

For example, even when the same person is asked to do the same thing, the reply is “Sure” when they have room to spare and “I can't today” when they have no room to spare. The person stays the same, and the current state changes.

Writing them down separately makes it possible to consider three things. Which state is it in now? How should that state be met? What might change to allow a transition to the next state?

A program makes the transition as written. With a person or a project, the transition may not happen even when all the conditions are met.

<p class="reader-summary__title" id="overview">Overview</p>

<p class="reader-lead"><span class="reader-lead__label">Question</span>The same person may agree to do something yesterday and turn down the same request today. The same screen may be useful at one time and look empty at another. When the other party is still the same, what should be looked at and what should be decided in advance?</p>

<div class="reader-lead"><span class="reader-lead__label">Current answer</span>
<p>In a project, the State pattern can be used for people, services and screens. Gather the kinds of states and identify the current state. Next, list the resources and opportunities that bridge the gap between how things are now and how they are meant to be. Draw a diagram of how the states change.</p>
<p>The foundation is the <a href="creation-framework-en.html">five stages of creation</a>. This framework sees everything as coming into being through a succession of “field,” “wave,” “edge,” “vortex” and “bundle.” Choosing one subject and looking at it in more detail gives a model of states for that subject.</p>
<p>pjdhiro takes the view that no amount of design can bring about the transition itself.<!--出どころ:発言 2026-12-30--> What can be designed is what to put in place before the transition and how to respond afterward.</p>
</div>

<details id="psh-fig-page" data-peek hidden><summary>How to read the figure: A map of this page</summary>

- **Vertical flow**: The order of the chapters. Press a chapter to open a small window for it. From there, the chapter can be opened.
- **Red outline**: The core of this page. The other chapters build on it.
- **Right column**: What the chapter explains.

</details>

<figure class="glow-card reader-figure"><p class="fig-title"><b>A map of this page</b> <a class="info-i" href="#psh-fig-page" aria-label="How to read the figure “A map of this page”"></a></p><!--psh-fig:page--><svg xmlns="http://www.w3.org/2000/svg" class="fig-compact fig-w30" viewBox="0 0 450 436" role="img" aria-label="A map of this page. The chapters proceed in this order: Why distinguish states? Design constraints. Steps. Example: Run, Melos! Example: A service and a screen. How this method came about. Situations where it falls short. Where to use it."><text x="16" y="16" text-anchor="start" font-size="13" fill="var(--ink)">Chapter</text><text x="268" y="16" text-anchor="start" font-size="13" fill="var(--ink)">What it explains</text><a href="#psh-why"><rect x="6" y="28" width="238" height="36" rx="6" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="125.0" y="50.5" text-anchor="middle" font-size="13" fill="var(--ink)">Why distinguish states?</text></a><text x="268" y="51" text-anchor="start" font-size="13" fill="var(--ink)">Person vs. current state</text><path d="M125 65L125 77" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><path d="M121.0 70.0L125 77L129.0 70.0" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><a href="#psh-constraint"><rect x="6" y="80" width="238" height="36" rx="6" style="fill:var(--white);stroke:var(--coral)" stroke-width="1.5"/><text x="125.0" y="102.5" text-anchor="middle" font-size="13" fill="var(--ink)">Design constraints</text></a><text x="268" y="103" text-anchor="start" font-size="13" fill="var(--ink)">What cannot be changed</text><path d="M125 117L125 129" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><path d="M121.0 122.0L125 129L129.0 122.0" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><a href="#psh-steps"><rect x="6" y="132" width="238" height="36" rx="6" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="125.0" y="154.5" text-anchor="middle" font-size="13" fill="var(--ink)">Steps</text></a><text x="268" y="155" text-anchor="start" font-size="13" fill="var(--ink)">Proceeding in seven steps</text><path d="M125 169L125 181" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><path d="M121.0 174.0L125 181L129.0 174.0" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><a href="#psh-melos"><rect x="6" y="184" width="238" height="36" rx="6" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="125.0" y="206.5" text-anchor="middle" font-size="13" fill="var(--ink)">Example: Run, Melos!</text></a><text x="268" y="207" text-anchor="start" font-size="13" fill="var(--ink)">Applied to a person's mind</text><path d="M125 221L125 233" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><path d="M121.0 226.0L125 233L129.0 226.0" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><a href="#psh-ux"><rect x="6" y="236" width="238" height="36" rx="6" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="125.0" y="258.5" text-anchor="middle" font-size="13" fill="var(--ink)">Example: A service and a screen</text></a><text x="268" y="259" text-anchor="start" font-size="13" fill="var(--ink)">Uses beyond the mind</text><path d="M125 273L125 285" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><path d="M121.0 278.0L125 285L129.0 278.0" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><a href="#psh-made"><rect x="6" y="288" width="238" height="36" rx="6" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="125.0" y="310.5" text-anchor="middle" font-size="13" fill="var(--ink)">How this method came about</text></a><text x="268" y="311" text-anchor="start" font-size="13" fill="var(--ink)">Where the steps came from</text><path d="M125 325L125 337" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><path d="M121.0 330.0L125 337L129.0 330.0" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><a href="#psh-limits"><rect x="6" y="340" width="238" height="36" rx="6" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="125.0" y="362.5" text-anchor="middle" font-size="13" fill="var(--ink)">Situations where it falls short</text></a><text x="268" y="363" text-anchor="start" font-size="13" fill="var(--ink)">When to leave it aside</text><path d="M125 377L125 389" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><path d="M121.0 382.0L125 389L129.0 382.0" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><a href="#psh-where"><rect x="6" y="392" width="238" height="36" rx="6" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="125.0" y="414.5" text-anchor="middle" font-size="13" fill="var(--ink)">Where to use it</text></a><text x="268" y="415" text-anchor="start" font-size="13" fill="var(--ink)">What to read next</text></svg><!--/psh-fig--></figure>

## Why distinguish states?

<!--OPEN-->

When a response changes, the first thought that comes to mind is to blame the other person's character or ability. Deciding that “this person is fickle” gives no indication of what to do next.

### Distinguishing what stays the same from what changes

<a id="psh-why"></a>The aim of State is to allow behavior to change when the internal state changes. From the outside, it looks as though the object has become a different kind of thing (<a href="https://cmu-17-214.github.io/s2022/slides/20220419-design-patterns-tour.pdf">Carnegie Mellon University course materials</a>, slide number 95).

<div><div class="tablefit ks-stack"><table><thead><tr><th>State in software</th><th>In a project</th></tr></thead><tbody>
<tr><td>Describe the owner and the state separately</td><td>Describe the person, service or screen separately from its current state</td></tr>
<tr><td>Respond differently to the same call in each state</td><td>The same request or operation gets a different response in each state</td></tr>
<tr><td>Specify clearly how the transition to the next state takes place</td><td>Write down what changed when the transition took place. Leave what is unknown blank</td></tr>
<tr><td>The transition takes place as written</td><td>The transition may not take place even when all the conditions are met</td></tr>
</tbody></table></div></div>

Keeping the two separate turns “This is someone who says no” into “This person has no room to spare right now.” A next step comes into view. It is to look for the conditions under which the person will have room to spare again.

### The five stages of creation are the broadest state transition

<a id="psh-base"></a>States differ from one subject to another. So the starting point is the broadest way of looking at things, one that can be used for any subject.

pjdhiro sees the five stages of creation as the transitions between states of all things.<!--出どころ:発言 2026-12-30--> They use the same five words to look at how words, matter, emotions and the universe come into being.

<div><div class="tablefit ks-stack"><table><thead><tr><th>Scope</th><th>Subject</th><th>Words for distinguishing states</th></tr></thead><tbody>
<tr><td>Broadest</td><td>Everything</td><td>Field, wave, edge, vortex, bundle</td></tr>
<tr><td>One level more detailed</td><td>A person's mind</td><td>“Fear,” the strength of the “grip,” and so on</td></tr>
<tr><td>One level more detailed</td><td>A screen</td><td>The amount of content, the outcome of communication, and so on</td></tr>
</tbody></table></div></div>

The five words are easier to understand by analogy with seawater. “Field” is the calm sea before waves rise. “Wave” is where differences arise and there is fluctuation. “Edge” is the boundary where different things meet and collide. “Vortex” is where a single whole takes shape. “Bundle” is where several vortices appear in the same era; when they affect one another and a form remains, it becomes the next field.

The broad view applies to everything. For that very reason, it can be too coarse to distinguish the two things at hand. At that point, words suited to the subject are added.

There are also differences from State. In State, there is one state at any given time. The five stages of creation can look as though they proceed in order. They can also look as though they happen at the same time. Only the aspect that looks like a sequence can be drawn in a diagram. The names of the more detailed states have yet to be matched one by one with the five words.

## Design constraints — The transition itself cannot be brought about

<!--OPEN-->

<a id="psh-constraint"></a>A vortex sometimes forms between waves. Water can be gathered together. Its flow can also be dammed. Stirring it by hand can produce a similar vortex. But when and where a vortex will arise between the waves cannot be decided in advance.

pjdhiro sees a transition between states as something like this vortex. They take the view that no amount of design can bring it about. This constraint applies to the design of everything, including the human mind.<!--出どころ:発言 2026-12-30-->

### A constraint and also a resource

For pjdhiro, this constraint is like a theorem in mathematics or a law of physics. For project design, it is both a constraint and a resource.<!--出どころ:発言 2026-12-30-->

For example, the fact that water flows downhill cannot be changed. Even so, a waterwheel placed downstream can grind grain into flour. This is a way of making use of something that cannot be changed while leaving it as it is. Unlike the flow of water, a transition between states cannot be counted on to happen at any particular time. Even so, a space can be left open to receive it when it happens.

<details><summary>Note — The limits of the analogy</summary>

The waterwheel is Claude's analogy. The resemblance to a law lies in the fact that the designer cannot change it to suit their purposes. The analogy does not imply that the time of the transition can be calculated.

</details>

### Going down to the point where nothing more can be changed and turning back

<a id="psh-turn"></a>If the transition cannot be brought about, does design serve any purpose? pjdhiro sees the point where nothing more can be changed as a turning point rather than a dead end.<!--出どころ:発言 2026-12-30-->

<details id="psh-fig-turn" data-peek hidden><summary>How to read the figure: Going down, turning back and returning</summary>

- **Left and right**: What can be designed. The left is before the transition, the right after it.
- **Red outline**: What cannot be changed. This is the turning point.
- **Up and down**: An analogy for depth. The order indicates neither good or bad nor difficulty.

</details>

<figure class="glow-card reader-figure"><p class="fig-title"><b>Going down, turning back and returning</b> <a class="info-i" href="#psh-fig-turn" aria-label="How to read the figure “Going down, turning back and returning”"></a></p><!--psh-fig:turn--><svg xmlns="http://www.w3.org/2000/svg" class="fig-compact fig-w30" viewBox="0 0 450 274" role="img" aria-label="On the left is the way down. Put something in place before the desired state. Put something in place even earlier. This can be designed. At the bottom is the transition between states. It cannot be brought about, so wait and see. On the right is the way back. Look at the current state and respond. Make use of what was put in place. This too can be designed."><text x="90" y="18" text-anchor="middle" font-size="13" fill="var(--ink)">Going down (designable)</text><text x="360" y="18" text-anchor="middle" font-size="13" fill="var(--ink)">Returning (designable)</text><rect x="6" y="34" width="150" height="32" rx="6" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="81.0" y="54.5" text-anchor="middle" font-size="12" fill="var(--ink)">Put more in place earlier</text><path d="M90 70L112 92" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><path d="M104.2 89.9L112 92L109.9 84.2" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><rect x="46" y="98" width="150" height="32" rx="6" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="121.0" y="118.5" text-anchor="middle" font-size="12" fill="var(--ink)">Put it in place beforehand</text><path d="M140 134L176 170" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><path d="M168.2 167.9L176 170L173.9 162.2" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><rect x="130" y="176" width="190" height="66" rx="6" style="fill:var(--white);stroke:var(--coral)" stroke-width="1.5"/><text x="225" y="200" text-anchor="middle" font-size="13" style="fill:var(--coral)" font-weight="700">Transition between states</text><text x="225" y="224" text-anchor="middle" font-size="12" fill="var(--ink)">Can't be caused. Wait and see.</text><path d="M274 170L310 134" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><path d="M307.9 141.8L310 134L302.2 136.1" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><rect x="254" y="98" width="150" height="32" rx="6" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="329.0" y="118.5" text-anchor="middle" font-size="12" fill="var(--ink)">See the state and respond</text><path d="M338 92L360 70" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><path d="M357.9 77.8L360 70L352.2 72.1" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><rect x="294" y="34" width="150" height="32" rx="6" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="369.0" y="54.5" text-anchor="middle" font-size="12" fill="var(--ink)">Use what was put in place</text><text x="225" y="264" text-anchor="middle" font-size="13" fill="var(--ink)">Turn back</text></svg><!--/psh-fig--></figure>

1. **Go down**: Consider what would be good to have in place before the desired state and put it there. Put something in place even earlier. When it is put in place, there is no way to know whether it will work later.
2. **Turn back**: Reach the point where nothing further can be controlled. This is the transition between states.
3. **Return**: Look at the state after the transition and take in afresh what was put in place. This resembles the way a hint planted earlier in a story pays off later.

A similar form appears in programming. The program calls itself from within itself and goes down, stacking up unfinished work. Once it reaches the bottom, it returns, finishing the work in the reverse order from the one in which it was stacked up. This is called recursion. The difference lies at the bottom. The person writing the program decides where the bottom is. In design, the bottom is encountered as the point where nothing more can be changed. What was put in place may not come back in a neat reverse order.

<div><div class="tablefit ks-stack"><table><thead><tr><th>Where</th><th>Can it be designed?</th><th>What to do</th></tr></thead><tbody>
<tr><td>Before the transition</td><td>Yes</td><td>Put resources and opportunities in place</td></tr>
<tr><td>The transition</td><td>No</td><td>Wait. See whether the transition has taken place</td></tr>
<tr><td>After the transition</td><td>Yes</td><td>Respond in keeping with the current state. Take in afresh what was put in place</td></tr>
</tbody></table></div></div>

A screen that switches just as it was made to looks like an exception. The switching can indeed be designed. But a screen is made because something is hoped to happen in the person who looks at it. Whether someone who sees an empty list comes to want to keep records cannot be decided on the screen's side. When you find something that switches just as it was made to, look also at the state of the person beyond it.

## Steps

<!--OPEN-->

<a id="psh-steps"></a>The person who takes these steps is the person designing the project. The numbers give the approximate order. Steps may overlap, and you may go back to earlier ones.

<details id="psh-fig-steps" data-peek hidden><summary>How to read the figure: the seven steps</summary>

- **1–3**: Have words at hand for telling the states apart.
- **“Now” and “Later” in 4 and 5**: How things are now and how you want them to be.
- **Circles in 6 and 7**: States. The arrows show possible paths from one state to another.
- **Provisional items**: The names of the states in the example, the time left and the fatigue are examples Claude made up.

</details>

<figure class="glow-card reader-figure"><p class="fig-title"><b>The seven steps</b> <a class="info-i" href="#psh-fig-steps" aria-label="How to read the figure “The seven steps”"></a></p><!--psh-fig:steps--><svg xmlns="http://www.w3.org/2000/svg" class="fig-compact fig-w30" viewBox="0 0 450 576" role="img" aria-label="Follow the seven steps in small pictures. 1 Gather. List the kinds of states, such as having room to spare or being undecided. 2 Point out. Write one sentence: “Right now, there's no room to spare.” 3 Narrow down. Choose what determines the state, such as time left and fatigue. 4 Place. Set out how things are now and how you want them to be. Look at the gap and the time. 5 Dig. List the resources and opportunities that could fill the gap. 6 Draw. Draw circles and arrows and add ways of responding. 7 Trace. Follow one story and fix what doesn't fit. If the way of responding no longer fits, go back to an earlier step."><text x="6" y="18" text-anchor="start" font-size="13" fill="var(--ink)">1　Gather: list the kinds of states</text><rect x="10" y="34" width="80" height="27" rx="6" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="50.0" y="52.0" text-anchor="middle" font-size="11" fill="var(--ink)">Room to spare</text><rect x="98" y="34" width="80" height="27" rx="6" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="138.0" y="52.0" text-anchor="middle" font-size="12" fill="var(--ink)">Undecided</text><rect x="10" y="70" width="80" height="27" rx="6" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="50.0" y="88.0" text-anchor="middle" font-size="12" fill="var(--ink)">In a hurry</text><rect x="98" y="70" width="80" height="27" rx="6" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="138.0" y="88.0" text-anchor="middle" font-size="12" fill="var(--ink)">No room</text><path d="M200 66L230 66" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><path d="M223.0 70.0L230 66L223.0 62.0" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><text x="238" y="18" text-anchor="start" font-size="13" fill="var(--ink)">2　Point out: write one sentence</text><rect x="242" y="34" width="80" height="27" rx="6" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="282.0" y="52.0" text-anchor="middle" font-size="11" fill="var(--ink)">Room to spare</text><rect x="330" y="34" width="80" height="27" rx="6" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="370.0" y="52.0" text-anchor="middle" font-size="12" fill="var(--ink)">Undecided</text><rect x="242" y="70" width="80" height="27" rx="6" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="282.0" y="88.0" text-anchor="middle" font-size="12" fill="var(--ink)">In a hurry</text><rect x="330" y="70" width="80" height="27" rx="6" style="fill:var(--white);stroke:var(--coral)" stroke-width="1.5"/><text x="370.0" y="88.0" text-anchor="middle" font-size="12" fill="var(--ink)">No room</text><text x="326" y="118" text-anchor="middle" font-size="12" fill="var(--ink)">“Right now, there's no room to spare.”</text><path d="M326 126V134H94V146M90 140L94 146L98 140" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><text x="6" y="168" text-anchor="start" font-size="13" fill="var(--ink)">3　Narrow down: pick what matters</text><text x="10" y="206.5" text-anchor="start" font-size="12" fill="var(--ink)">Time left</text><path d="M72 202H180" stroke="var(--ink)" stroke-opacity=".35" stroke-width="1.6" fill="none"/><circle cx="102" cy="202" r="7" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="10" y="240.5" text-anchor="start" font-size="12" fill="var(--ink)">Fatigue</text><path d="M72 236H180" stroke="var(--ink)" stroke-opacity=".35" stroke-width="1.6" fill="none"/><circle cx="158" cy="236" r="7" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><path d="M200 216L230 216" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><path d="M223.0 220.0L230 216L223.0 212.0" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><text x="238" y="168" text-anchor="start" font-size="13" fill="var(--ink)">4　Place: now and as desired</text><path d="M276 237L374 199" stroke="var(--ink)" stroke-opacity=".35" stroke-width="1.6" fill="none" stroke-dasharray="4 4"/><circle cx="262" cy="242" r="15" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="262" y="246.5" text-anchor="middle" font-size="12" fill="var(--ink)">Now</text><circle cx="388" cy="194" r="15" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5" stroke-dasharray="4 4"/><text x="388" y="198.5" text-anchor="middle" font-size="10.5" fill="var(--ink)">Later</text><text x="350" y="242" text-anchor="start" font-size="12" fill="var(--ink)">Gap and time</text><path d="M326 276V284H94V296M90 290L94 296L98 290" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><text x="6" y="318" text-anchor="start" font-size="13" fill="var(--ink)">5　Dig: what fills the gap</text><path d="M44 387L142 349" stroke="var(--ink)" stroke-opacity=".35" stroke-width="1.6" fill="none" stroke-dasharray="4 4"/><circle cx="30" cy="392" r="15" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="30" y="396.5" text-anchor="middle" font-size="12" fill="var(--ink)">Now</text><circle cx="156" cy="344" r="15" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5" stroke-dasharray="4 4"/><text x="156" y="348.5" text-anchor="middle" font-size="10.5" fill="var(--ink)">Later</text><rect x="28" y="336" width="66" height="25" rx="6" style="fill:var(--white);stroke:var(--coral)" stroke-width="1.5"/><text x="61.0" y="353.0" text-anchor="middle" font-size="12" fill="var(--ink)">Resources</text><rect x="92" y="372" width="84" height="25" rx="6" style="fill:var(--white);stroke:var(--coral)" stroke-width="1.5"/><text x="134.0" y="389.0" text-anchor="middle" font-size="12" fill="var(--ink)">Opportunities</text><path d="M200 366L230 366" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><path d="M223.0 370.0L230 366L223.0 362.0" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><text x="238" y="318" text-anchor="start" font-size="13" fill="var(--ink)">6　Draw: circles, arrows, responses</text><path d="M276 379L313 354" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><path d="M309.4 361.2L313 354L305.0 354.6" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><path d="M339 354L376 379" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><path d="M368.0 378.4L376 379L372.4 371.8" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><circle cx="264" cy="388" r="13" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><circle cx="326" cy="344" r="13" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><circle cx="388" cy="388" r="13" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="264" y="416" text-anchor="middle" font-size="12" fill="var(--ink)">Response</text><text x="388" y="416" text-anchor="middle" font-size="12" fill="var(--ink)">Response</text><text x="344" y="340" text-anchor="start" font-size="12" fill="var(--ink)">Response</text><path d="M326 426V434H94V446M90 440L94 446L98 440" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><text x="6" y="468" text-anchor="start" font-size="13" fill="var(--ink)">7　Trace: check against one story</text><path d="M44 529L81 504" style="stroke:var(--coral)" stroke-width="2" fill="none"/><path d="M77.4 511.2L81 504L73.0 504.6" style="stroke:var(--coral)" stroke-width="2" fill="none"/><path d="M107 504L144 529" style="stroke:var(--coral)" stroke-width="2" fill="none"/><path d="M136.0 528.4L144 529L140.4 521.8" style="stroke:var(--coral)" stroke-width="2" fill="none"/><circle cx="32" cy="538" r="13" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><circle cx="94" cy="494" r="13" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><circle cx="156" cy="538" r="13" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5"/><text x="94" y="566" text-anchor="middle" font-size="12" fill="var(--ink)">Fix what doesn't fit</text><path d="M200 516L230 516" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><path d="M223.0 520.0L230 516L223.0 512.0" stroke="var(--ink)" stroke-opacity=".75" stroke-width="1.6" fill="none"/><rect x="238" y="488" width="206" height="60" rx="6" style="fill:var(--white);stroke:var(--navy)" stroke-width="1.5" stroke-dasharray="4 4"/><text x="341" y="513" text-anchor="middle" font-size="12" fill="var(--ink)">If the response no longer fits</text><text x="341" y="533" text-anchor="middle" font-size="12" fill="var(--ink)">Go back to an earlier step</text></svg><!--/psh-fig--></figure>

### What you need before you begin

The following four things help you point out the state. You can borrow what you lack or work with someone else to make up for it.

<div class="tablefit ks-stack">

| What you need | If you lack it |
|---|---|
| **Reading and experience**: Knowing the kinds of states | Borrow from books on similar subjects or from what someone familiar with the subject has to say |
| **A method of current state analysis**: A framework for looking at the present | The “[Current State Analysis Framework for Creation](creation-framework-en.html)” works for any subject. For a closer look at the mind, see “[People Side of Current State Analysis: Five Views of the Mind](psyche-asis-en.html)” |
| **An object-oriented view**: Separating a thing (class), its characteristics (properties) and its actions (methods) | Write “what it is,” “what it is like” and “how it acts” in three separate fields |
| **Objectification of the self**: Looking at your own way of seeing from the outside too | Use “[What Is Shikan (Stopping and Seeing)?](shikan-en.html)” as a guide. If it is hard to do alone, look together with someone else |

</div>

### 1　Gather — List the kinds of states

First, choose one subject. Next, take a rough look at which of “field,” “wave,” “edge,” “vortex” or “bundle” it seems to be. If that lets you tell apart the differences in front of you, you can use the five words as they are. If they are too broad, use books, experience and records as guides to list the states the subject can take, and keep the ones you can use.

There are two questions to check.

- Are you filling in gaps with whatever comes to mind as the designer, without any material to go on?
- Has anyone actually seen that state?

### 2　Point out — Write “... is ...”

Write the current state in a sentence of the form “... is ...” Write the state separately from what is being done or what happened. “Is running” is an action. “Is cornered” is a state. A guide to telling them apart is whether the words can explain differences in the response to the same request. Even a phrase that looks like an action, such as “is protecting,” can be used as the name of a state if it can explain the difference.

There are two questions to check.

- Are you using an action or an event as the name of a state?
- Are you writing it as though it were an unchanging characteristic of the person or thing?

### 3　Narrow down — Choose just a few things that determine the state

Choose just a few of the things that make the states differ. These are the properties of the state. Write what changes little on the owner's side.

Finish adding and removing properties during this step. Once you have settled on them, leave them alone for a while. If you add or remove something every time a scene does not fit, it becomes hard to tell what you are checking.

There are two questions to check.

- Can you tell the states you gathered apart using only what you chose?
- Are you adding or removing something every time you come across a scene that does not fit?

### 4　Place — How things are now and how you want them to be

Place the respective states at two points in time, how things are now (As-Is) and how you want them to be (To-Be). If you cannot yet name the states, write down the present scene and the outcome you are aiming for. Between them, add the time available and the difference between the two (the gap). The goal may change along the way.

There are two questions to check.

- How long a span of time are you looking at? Are you mixing up a moment, a day and several years?
- Who wants things to be that way?

### 5　Dig — Resources and opportunities that fill the gap

Look at the interval between the two points in time from the inside and the outside separately. Inside are resources such as strength and time. Outside are opportunities such as someone who can help or a chance event. List burdens and obstacles in the same way.

There are two questions to check.

- What is available but still unused?
- Does the design go so far as to include “making the state shift”? If it does, rewrite that part in terms of what you can put in place before the shift.

### 6　Draw — Circles and arrows, and how to respond in each state

Draw the states as circles, connect them with arrows showing how they can shift, and name the arrows. Draw the circles and lines in the same way as in “[A Design Pattern for Projects: Facade](project-pattern-facade-en.html#ppf-steps)”. Here, give the lines a direction. The arrows show possible paths from one state to another. They do not promise that doing something will bring about the shift.

Once the diagram is ready, choose one request or operation to use across all the states. For each state, add what response is likely to come back and how you will respond in turn.

There are two questions to check.

- Can each arrow be read as “from where, what changes, to where”? Is it written in a way that could be read as “do this and the state will shift”?
- Can states with the same way of responding be combined into one?

### 7　Trace — Check against one story

Choose a story you know well or an actual case and trace it on the diagram from beginning to end. If you find something that does not fit, review the following in order.

1. The link between the original material and the names of the states
2. The span of time
3. Whether the subject is between two states
4. The properties of the states

The properties come last because changing them means reviewing the entire diagram.

There are two questions to check.

- Have you chosen only the scenes that suit you?
- Did you record what you could not show in the diagram as something you could not show?

## Example — *Run, Melos!*

<!--OPEN-->

<a id="psh-melos"></a>The focus is on the last day in Osamu Dazai's story. The account includes the ending.

Melos is captured by a king who cannot trust anyone and is sentenced to death. He is given three days to hold his younger sister's wedding and leaves his friend behind in his place. If he does not return by sunset on the third day, his friend will be killed.

The morning after the wedding, Melos leaves the village, scolding himself. By the halfway point, he is at ease enough to walk and sing again. But the bridge over the river has been washed away, bandits attack him, and his strength gives out at the foot of the mountain pass. At one point he gives up, thinking he no longer cares what happens. When he wakes from a doze and drinks some water, he starts running again and reaches the execution ground just before sunset. Melos confides in his friend that he gave up once.

### Trying the steps in order

<div><div class="tablefit ks-stack"><table><thead><tr><th>Step</th><th>In this story</th></tr></thead><tbody>
<tr><td>1　Gather</td><td>Borrow four names (as usual, shaken, protecting, holding). They come from the 81 situations used in <a href="psyche-asis-en.html#pa-81">People Side of Current State Analysis: Five Views of the Mind</a> (the nine personality types combined with the nine levels of health)</td></tr>
<tr><td>2　Point out</td><td>At the foot of the pass, Melos is “protecting.” He is shielding himself and keeping the pain at a distance</td></tr>
<tr><td>3　Narrow down</td><td>The owner is the person Melos. The state is viewed in terms of five things: “fear,” “grip,” “tolerance,” “pressure” and “support”</td></tr>
<tr><td>4　Place</td><td>How things are now is the morning when he walks and sings (provisionally seen as “as usual”). What he wants is to show the king that good faith exists. The time available is until sunset</td></tr>
<tr><td>5　Dig</td><td>What helps is sleep, a sip of water and being trusted. The burdens are the approaching sunset and his friend's life</td></tr>
<tr><td>6　Draw</td><td>The figure and table below</td></tr>
<tr><td>7　Trace</td><td>Tracing the story to the end shows that his strength returned and the “grip” loosened at separate points</td></tr>
</tbody></table></div></div>

The four names in 1 and the five items in 3 were settled on in “[What Is the Fear-and-Grip State Transition Model?](state-loop-en.html)” (under construction). This is one model for looking at the mind. For other subjects, different items are chosen.

<figure class="glow-card reader-figure" id="psh-melos-fig" data-zoom data-zoom-title="State transitions in Melos's mind (on the scale of a day)"><p class="fig-title"><b>State transitions in Melos's mind (on the scale of a day)</b> <a class="info-i" href="#psh-melos-reading" aria-label="How to read this figure"></a></p><img class="fig-wide" src="../assets/img/state-core-melos-en.svg" alt="The current state is at the lower left, the goal and outcome at the upper right. Circles are states, straight arrows are active movements, and dashed arrows are Falling. Walking and singing is as usual (provisional). His strength gives out and he is protecting at the foot of the pass. Hope arises and he starts running, but he is still protecting after the spring. In the evening sun he is holding. At the execution ground he confides in his friend and the grip loosens. The goal changes from “showing that good faith exists” to something larger." width="1280" height="720" loading="lazy"><img class="fig-narrow" src="../assets/img/state-core-melos-narrow-en.svg" alt="The current state is at the lower left, the goal and outcome at the upper right. Circles are states, straight arrows are active movements, and dashed arrows are Falling. Walking and singing is as usual (provisional). His strength gives out and he is protecting at the foot of the pass. Hope arises and he starts running, but he is still protecting after the spring. In the evening sun he is holding. At the execution ground he confides in his friend and the grip loosens. The goal changes from “showing that good faith exists” to something larger." width="430" height="1186" loading="lazy"><figcaption>How things are now is at the lower left, and how he wants them to be is at the upper right. The circles and arrows trace the way between them.</figcaption></figure>

<details id="psh-melos-reading" data-peek hidden><summary>How to read this figure</summary>

- Each circle shows the state at that time.
- The straight arrows show movements that he initiated himself. The dashed arrows show movements that had already happened by the time he noticed them.
- He can choose to act. He cannot decide whether that will take him to the next state.
- The dashed circle at the upper right is the initial goal. The goal also changed as he ran.
- The horizontal distance does not represent the length of time. How the states are applied is Claude's reading. They are not measured values.

</details>

The responses to the recurring question “Will he be in time?” are listed by state. The right-hand column shows how Claude thought a companion running alongside him might respond. These responses do not appear in the story.

<div><div class="tablefit ks-stack"><table><thead><tr><th>Current state</th><th>Response to “Will he be in time?” (quoted from the story, translated by Claude)</th><th>How someone beside him would respond</th></tr></thead><tbody>
<tr><td>As usual (on the road in the morning)</td><td>“There's no need to hurry so much. I'll walk slowly.”</td><td>Check the distance and time left together</td></tr>
<tr><td>Protecting (at the foot of the pass)</td><td>“I will be late.”</td><td>Give him water and time to rest without blaming him</td></tr>
<tr><td>Holding (in the evening sun)</td><td>“No, the sun hasn't set yet.”</td><td>Run alongside him without stopping him</td></tr>
</tbody></table></div></div>

The same words, “Keep going,” might reach him in the morning and weigh him down at the foot of the pass. That is why the ways of responding are written separately for each state.

### What cannot be moved and the turning point

At the foot of the pass, Melos did not get back on his feet of his own accord. When he had dozed and drunk some water, hope had arisen. No one made that moment happen. What returned here, though, was his strength. His state was still “protecting.”

It is in the evening sun that his state seems to have shifted to “holding.” The text does not tell where the shift took place. Here Melos says, “I run because I am trusted.” His friend had agreed at the outset to take his place and had been waiting. This can be read as Melos taking in anew, after the shift, what had been put in place at the outset.

### What this story leaves out

- **Only one day in one person's life was examined.** Changes that take years are covered in the other story in “[Following the Changes of the Mind in Two Stories](state-loop-cases-en.html)” (under construction).
- **No one designed the way the states shifted.** What happened in the story was put into a diagram afterward.

<details><summary>Sources</summary>

- 太宰治『走れメロス』 [*Run, Melos!*] ([Aozora Bunko](https://www.aozora.gr.jp/cards/000035/files/1567_14913.html))

</details>

## Example — A service and a screen

<!--OPEN-->

<a id="psh-ux"></a>The same steps are tried out on subjects other than the mind. These are the journey map in service design and the five states used in screen design.

- **Journey map**: This diagram puts the user's goals and actions in chronological order and adds thoughts and feelings to make a single story. The first thing to decide is whose experience it is and in what situation (<a href="https://www.nngroup.com/articles/customer-journey-mapping/">Nielsen Norman Group's explanation</a>).
- **Five screens**: The designer Hurff writes that a single screen can have up to five states: ideal, empty, error, partial and loading. Hurff recommends considering all five for every screen (<a href="https://www.oreilly.com/content/mechanics-interface-design">The mechanics of interface design</a>).

Neither was written as an example of the State pattern. Applying the steps to them is Claude's reading.

The service example uses Kenji Miyazawa's children's story *The Restaurant of Many Orders*. The ending is included. Two gentlemen lost in the mountains find a Western-style restaurant. Each time they open a door, they find a request to the customers written there: tidy your hair, put down your guns, rub on the cream. The two take these in a good light and do as they are told. At the request to rub salt well into their bodies, they realize that they are the ones who are going to be cooked.

<div><div class="tablefit ks-stack"><table><thead><tr><th>Step</th><th>Service: the customers in <i>The Restaurant of Many Orders</i></th><th>Screen: a list of shopping records</th></tr></thead><tbody>
<tr><td>1　Gather</td><td>Gather the restaurant's signs and the customers' words in the order they occurred. Borrow the same four names for the states as in <i>Run, Melos!</i></td><td>Borrow the five states as they are</td></tr>
<tr><td>2　Point out</td><td>The two going on through the doors are “protecting.” They keep taking the restaurant's requests in a good light</td><td>“This list is empty.”</td></tr>
<tr><td>3　Narrow down</td><td>The owner is the two customers, seen here as one person. The state is viewed in terms of five things: “fear,” “grip,” “tolerance,” “pressure” and “support”</td><td>The owner is the list screen. The state is viewed in terms of how much content there is and the result of the network request. Write the viewer's state separately</td></tr>
<tr><td>4　Place</td><td>How things are now is being lost in the mountains and hungry. What they want is to eat something. Along the way this changes to running away</td><td>From the first time the list is opened until all the records are in place</td></tr>
<tr><td>5　Dig</td><td>What helps is checking with each other what they have noticed, and the dogs and the hunter. The guns and glasses are things they give up themselves</td><td>A sample, brief guidance, a retry button</td></tr>
<tr><td>6　Draw</td><td>The figure below. The touchpoints with the restaurant and the states of mind are set out in two rows</td><td>Draw the screen for each state and the operation that triggers the transition</td></tr>
<tr><td>7　Trace</td><td>Tracing the story to the end shows that “protecting” lasted all the time things went according to the restaurant's plan</td><td>Try displaying the five screens in order</td></tr>
</tbody></table></div></div>

The shopping records are an example Claude made up.

<figure class="glow-card reader-figure" id="psh-ryouri-fig" data-zoom data-zoom-title="The Restaurant of Many Orders: touchpoints with the restaurant, and states of mind"><p class="fig-title"><b><i>The Restaurant of Many Orders</i>: touchpoints with the restaurant, and states of mind</b> <a class="info-i" href="#psh-ryouri-reading" aria-label="How to read this figure"></a></p><img class="fig-wide" src="../assets/img/state-touch-ryouriten-en.svg" alt="State transitions in the minds of the two gentlemen (on the scale of a day). The current state is at the lower left and the goal or outcome at the upper right. The lower row shows the touchpoints. Lost in the mountains is shaken, going on through the doors is protecting, the door with the salt is shaken, in front of the keyholes cannot be read, and in the grass is as usual. The goal changes from “eat something” to “run away.” There are 15 touchpoints with the restaurant." width="1620" height="1291" loading="lazy"><img class="fig-narrow" src="../assets/img/state-touch-ryouriten-narrow-en.svg" alt="State transitions in the minds of the two gentlemen (on the scale of a day). The current state is at the lower left and the goal or outcome at the upper right. The lower row shows the touchpoints. Lost in the mountains is shaken, going on through the doors is protecting, the door with the salt is shaken, in front of the keyholes cannot be read, and in the grass is as usual. The goal changes from “eat something” to “run away.” There are 15 touchpoints with the restaurant." width="430" height="3259" loading="lazy"><figcaption>A figure that sets out the touchpoints (exchanges) with the restaurant, in the order they occurred, under the states of mind moving toward the goal. The way of writing the touchpoints follows <a href="https://cjml.no/">CJML</a> v3.0 (© SINTEF), with the symbols replaced by words and the states of mind added. This figure is <a href="https://creativecommons.org/licenses/by-sa/4.0/deed.en">CC BY-SA 4.0</a>.</figcaption></figure>

<details id="psh-ryouri-reading" data-peek hidden><summary>How to read this figure</summary>

- The upper row shows the states of mind, moving from the current state at the lower left toward the goal at the upper right.
- The circles and squares in the lower row are the touchpoints with the restaurant. The color of the outline shows who started each one. The thick horizontal lines show the span over which one state continued.
- Of the touchpoints, those that departed from the restaurant's plan are shown separately. Claude read from the order of the signs how far the restaurant's plan extended.
- The characters' own words are quoted from the story and translated by Claude.
- The states of mind are Claude's reading. They are neither a diagnosis nor measured values.
- Things are set out in the order they occurred. The layout does not represent the length of time.

</details>

Up to the door with the perfume, the touchpoints go according to the restaurant's plan. The two also praise the restaurant in their own words: “This is a house with strict manners” and “They really do think of everything.” Looking only at the touchpoints and the words, it seems to be a service that is going well. When the row for the states of mind is added, the two can be read as “protecting” the whole time. Even when people look satisfied, their state may need to be checked separately.

Comparing the two shows that [what cannot be moved](#psh-constraint) appears differently in each. The switching of the screen can be built, but the desire to keep adding records cannot. The restaurant can put up its signs one after another, but it cannot decide at which sign the customers will notice that something is odd. The arrows are drawn to show what may happen, not what can be made to happen.

## How this method came about

<!--OPEN-->

<a id="psh-made"></a>The seven steps were not worked out in advance and then put to use. They were organized afterward from the sequence of events when pjdhiro and Claude made the “[fear-and-grip state transition model](state-loop-en.html)” (under construction).

The actual order differed from the numbering of the steps.

- **The kinds were already at hand.** pjdhiro had gathered knowledge through reading and used experience to select what was useful. These were personality types and stages of development. In conversation with Claude, these were narrowed down to two, “fear” and “grip.”<!--出どころ:発言 2026-12-30-->
- **The names came before the properties.** The names “shaken” and “protecting” were already in use. Only later were the five things that determine the state settled on.
- **At one point, there were too many.** The number of things that shift a state grew to seven. That was because another was added each time a situation failed to fit. It became unclear what was being checked. Once the number was kept at five, the two stories could be plotted on diagrams of the same form.
- **It was other people's eyes that noticed the discrepancies.** Much of what prompted the next step was someone pointing out, “That's not it.”

The difficulties at the time led to “Once you've decided, leave them alone for a while” in step 3 and “Check the properties last” in step 7. The account of how the five were chosen is in “[How the five properties were decided](state-loop-en.html#sl-props).”

This is the story of making one model. The same difficulties may not arise with other subjects.

## Situations where State falls short

<!--OPEN-->

<a id="psh-limits"></a>Dividing things into states can sometimes make more work.

<div class="tablefit ks-stack">

| Situation | What to do |
|---|---|
| There are only a few states. Or the way they change rarely varies | No diagram is needed. Even in software, the pattern is said to [potentially be overkill](https://refactoring.guru/design-patterns/state). One line for each way of responding is enough |
| Several states seem to overlap | Leave the state open and write down which two states it falls between |
| All that's needed is to choose a method, and the other party's state hasn't changed | Strategy fits better. The difference is described in “[Connecting This Site to Design Patterns](site-design-patterns-en.html#sdp-state)” |
| The words or ways of seeing don't match | Use an [Adapter](project-pattern-adapter-en.html) to put a table of correspondences between them |

</div>

When using State with a person, it's also important to keep the name of the state from becoming a judgment of that person. The name is a marker on the diagram. Telling someone “You're protecting yourself” may only make them strengthen their defenses.

## Where to use it

<!--OPEN-->

<a id="psh-where"></a>For the human mind, the following pages give more detailed steps and examples.

<div class="reader-linkcards">
<a class="reader-linkcard glow-link" href="psyche-asis-loop-en.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">Seeing Movements of the Mind as State Transitions: My Way (under construction)</span><span class="reader-linkcard__sub">Steps for taking in a state of mind as five values and drawing it on a diagram.</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/psyche-asis-loop-en.html</span></span>
</a>
<a class="reader-linkcard glow-link" href="creation-framework-use-en.html">
<span class="reader-linkcard__body"><span class="reader-linkcard__title">How to Use the Current State Analysis Framework for Creation</span><span class="reader-linkcard__sub">How to use the broadest way of seeing, which applies to any subject.</span><span class="reader-linkcard__url">uminomae.github.io/project-design-theory/reader/creation-framework-use-en.html</span></span>
</a>
</div>

In the course of designing, State is used to look closely at the states of the people and things involved, after the current state analysis of creation has given a broad view of the movement.

## Held questions

<!--OPEN-->

- How far may the number of kinds of states be increased?
- How can something like the five words, which can seem to unfold in sequence or to occur all at once, be drawn in a single diagram?

## About this page

<!--OPEN-->

Claude wrote this page at pjdhiro's request (2026-12-30). Claude is responsible for the text.

- **What pjdhiro set out**: Seeing the five stages of creation as the transitions between states of everything that exists. The transition itself cannot be made to happen, and that is the turning point. The sequence of gathering kinds, pointing out the state, placing states at two points in time, digging into the gap through resources and opportunities, and drawing a diagram. The four things needed before starting.
- **Claude's proposals**: Dividing the account into three parts, going down, turning around, and coming back. The comparison with recursion, the division into seven steps, adding how to respond to each state, the questions for checking, the examples of a service and a screen, and the application of the steps.

There is as yet no record of these steps being used from the outset in an actual project. The history of design patterns is in “[What Is a Design Pattern?](design-patterns-en.html).”

<details><summary>Sources</summary>

- Hurff, S. (2016). [The mechanics of interface design](https://www.oreilly.com/content/mechanics-interface-design). O'Reilly.
- SINTEF Digital (2026). [Customer Journey Modeling Language (CJML) v3.0](https://cjml.no/cjml/). CC BY-SA 4.0.
- Kaplan, K. (2016). [When and How to Create Customer Journey Maps](https://www.nngroup.com/articles/customer-journey-mapping/). Nielsen Norman Group.
- 宮沢賢治『注文の多い料理店』 [*The Restaurant of Many Orders*] ([Aozora Bunko](https://www.aozora.gr.jp/cards/000081/files/43754_17659.html))
- Refactoring.Guru. [State](https://refactoring.guru/design-patterns/state).
- 17-214, Carnegie Mellon University (2022). [Design Patterns Tour](https://cmu-17-214.github.io/s2022/slides/20220419-design-patterns-tour.pdf). Course materials.

</details>
