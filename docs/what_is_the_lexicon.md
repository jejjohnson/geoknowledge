---
title: "What the Lexicon is"
subtitle: "It tells you which method answers your question"
short_title: "What the Lexicon is"
label: "what-is-the-lexicon"
description: "The Lexicon is a reference book for the computing methods behind geoscience: you bring a question, and it says which methods can answer it, why the others can't, and where the code is. This page says how it works and how GeoKnowledge, GeoStack and GeoBench fit together."
date: "2026-12-22"
keywords: ["lexicon", "introduction", "GeoKnowledge", "GeoStack", "GeoBench"]
---

The Lexicon is a reference book for the computing methods behind geoscience. You bring a question, and it says which methods can answer it, why the others can't, and where the code is.

::::::{figure}
:label: fig-lexicon-two-questions
:class: gs-figure
:no-subfigures:

:::::{grid} 1
::::{div}
:class: gs-lx-asks

<div class="gs-lx-ask"><span class="gs-flow-title">In everyday life</span><span class="gs-lx-q">“How cold is the morning air, in degrees?”</span>
<div class="gs-lx-m gs-lx-yes"><span class="gs-lx-mark">✓</span><span class="gs-name">A digital thermometer</span><span class="gs-q">Gives a number, and is quick to read.</span></div>
<div class="gs-lx-m gs-lx-yes"><span class="gs-lx-mark">✓</span><span class="gs-name">A glass thermometer</span><span class="gs-q">Gives a number, and is cheap to buy.</span></div>
<div class="gs-lx-m gs-lx-no"><span class="gs-lx-mark">✕</span><span class="gs-name">Your hand out of the window</span><span class="gs-q">Gives a feeling. You asked for degrees.</span></div></div>
<div class="gs-lx-ask"><span class="gs-flow-title">In the Lexicon</span><span class="gs-lx-q">“What does the sea level look like today, and how sure are we?”</span>
<div class="gs-lx-m gs-lx-yes"><span class="gs-lx-mark">✓</span><span class="gs-name">Kalman filter</span><span class="gs-q">Gives a map and how sure it is of each spot.</span></div>
<div class="gs-lx-m gs-lx-yes"><span class="gs-lx-mark">✓</span><span class="gs-name">Variational assimilation, Laplace version</span><span class="gs-q">Also gives both, by another route.</span></div>
<div class="gs-lx-m gs-lx-no"><span class="gs-lx-mark">✕</span><span class="gs-name">Plain variational assimilation</span><span class="gs-q">Gives a map only. You asked how sure we are.</span></div></div>
::::
:::::

The same choice twice. A method is turned down when it gives the wrong kind of answer, however good it is at something else.
::::::

## The problem it solves

You already know how to pick a way to measure the temperature. You know that a hand out of the window won't give you a number, so you don't consider it. Nobody has to tell you.

With satellites and ocean models it is much harder. There are dozens of methods, their names say little about when they work, and what they quietly assume is spread over papers, code and the heads of a few experts.

The Lexicon writes that knowledge down once, in the same form for every method: what it does, what it needs from you, what kind of answer it gives, what it costs, and what its name hides.

Because every entry has the same form, a program can compare them by fixed rules. So for each method it turns down, you also get the reason.

## Why it is called a Lexicon

It is organised like a language. Take the sentence “the thermometer measured the temperature of the cold morning air”. To understand it, you need words, rules for joining them, examples of people using them, and some facts about the world. Those are four books, and the Lexicon has the same four.

| Book | For the thermometer sentence | In the Lexicon |
|---|---|---|
| **Dictionary** | What “thermometer” and “measured” mean. | What each method does, and what it quietly assumes. |
| **Grammar** | A thermometer can measure a temperature. A temperature can't measure a thermometer. | Which steps can follow each other, so that one step's result is what the next one needs. |
| **Literature** | The weather reports and diaries where the sentence turns up. | Real questions, each broken into steps with a method for every step. |
| **Encyclopedia** | How accurate a thermometer is, and who found out. | What is known about each method's speed and accuracy, with the source. |

## How it gets from your question to a method

There are three moves. Only the first one needs someone to interpret what you meant. The other two are fixed rules, so the same form always gets the same methods.

### 1. Read the question

A person or an AI assistant looks for the most similar question already in the Lexicon, by the words the two share. Then they fill in a short form: what you want, what you have, what is true of your data, and your limits. A program checks the form and asks about anything missing.

It is like asking “do you want degrees, or just whether to wear a coat?”

### 2. Split it into steps

Each step has one verb, something it takes in and something it gives out. The steps usually come with the stored question. The program checks that they join up: what one step gives has to be what the next one takes, down to the units.

It is like “hang the thermometer outside, wait, then read it”.

### 3. Look up the methods

Every method is filed under the verb it carries out. So for a step that says “retrieve”, the program takes every method filed under “retrieve”, and puts each one through four checks.

| The check | If the answer is no |
|---|---|
| **Does it give the kind of answer you asked for?** | It is the wrong answer, however fast it is. |
| **Do we know the facts it relies on?** | It waits until you say whether they are true. |
| **Can it use what you have?** | Nothing connects your data to it. |
| **Does it fit your time and memory?** | It would work, but not here. |

It is like turning to “measure” and finding every way to measure.

The methods that pass are joined into complete plans, one method per step. The program adds up what each plan costs, and drops the ones that go over your limits as a whole.

(lexicon-three-projects)=
## How GeoKnowledge, GeoStack and GeoBench fit together

Knowing about a method, having it, and trusting it are three different things, so each one has its own project. The Lexicon is the part of GeoKnowledge that you open and read.

::::::{figure}
:label: fig-lexicon-three-projects
:class: gs-figure
:no-subfigures:

:::::{grid} 1
::::{div}
:class: gs-flow gs-lx-three

<div class="gs-gb-loop"><div class="gs-step gs-step-describe"><span class="gs-name">GeoKnowledge</span><span class="gs-lx-role">Knows which method to use, and why</span><span class="gs-q"><b>Thermometer:</b> the book that explains thermometers, and when to use which.</span><span class="gs-q"><b>Sea level map:</b> says the Kalman filter fits the question, and that it assumes you know how wrong your forecast and your satellite are.</span></div>
<div class="gs-arrow"><span class="gs-arrow-label">which method</span></div>
<div class="gs-step gs-step-physics"><span class="gs-name">GeoStack</span><span class="gs-lx-role">Does the work</span><span class="gs-q"><b>Thermometer:</b> the thermometer itself.</span><span class="gs-q"><b>Sea level map:</b> the software libraries. One of them, gaussx, has the code for the Kalman filter's central step.</span></div>
<div class="gs-arrow"><span class="gs-arrow-label">the code to run</span></div>
<div class="gs-step gs-step-fit"><span class="gs-name">GeoBench</span><span class="gs-lx-role">Checks that it works</span><span class="gs-q"><b>Thermometer:</b> a glass of ice water. You know it is 0 °C, so you can see if the thermometer is right.</span><span class="gs-q"><b>Sea level map:</b> a made-up ocean whose sea level we know everywhere. The method only sees what a satellite would see, and we score its map.</span></div>
<span class="gs-gb-loop-line gs-gb-loop-up"><span class="gs-gb-loop-label">the score goes back as evidence</span></span></div>
::::
:::::

Three projects, one loop: GeoKnowledge knows, GeoStack does, GeoBench checks, and the score goes back into GeoKnowledge as evidence. The [system map](xref:geostack#system-map) draws each one in detail.
::::::

## One question, all the way through

Someone sees a methane plume in a satellite scene, and asks how much gas is coming out of it. Here is what happens to that question.

1. **GeoKnowledge** finds the closest stored question, and splits it into four steps: retrieve the methane, convert it to a mass, mask the plume, quantify the source.
2. **GeoKnowledge** looks up 17 methods for those steps. Five pass the checks, and one complete plan fits the limits.
3. **GeoStack** has the code for all four chosen methods, in two libraries, radtrax and plumax.
4. **GeoBench** runs the plan on a made-up plume of 500 kg per hour. Eight runs give between 390 and 457, inside the 25 % limit but always too low.
5. **GeoKnowledge** keeps those scores as evidence, so the next person sees the plan and the warning.

{button}`Read the full example <#lexicon-example>`

## What the check catches

A wrong assumption can be hard to notice. Going back to the sea level map, we mapped the same made-up ocean twice. The first time, the method was told the right size for the ocean's swirls. The second time, it was told they were twice as wide as they are.

::::::{figure}
:label: fig-lexicon-check-catches
:class: gs-figure
:no-subfigures:

:::::{grid} 1
::::{div}
:class: gs-lx-bars

<div class="gs-lx-bh">How much of the true pattern the map recovers</div>
<div class="gs-lx-bar"><span class="gs-lx-lab">Right assumption</span><span class="gs-lx-track"><span class="gs-lx-fill" style="width: 80%"></span></span><b>80 %</b></div>
<div class="gs-lx-bar gs-lx-bad"><span class="gs-lx-lab">Wrong assumption</span><span class="gs-lx-track"><span class="gs-lx-fill" style="width: 78%"></span></span><b>78 %</b></div>
<div class="gs-lx-bh">How big the real errors are, next to the errors it claims</div>
<div class="gs-lx-bar"><span class="gs-lx-lab">Right assumption</span><span class="gs-lx-track"><span class="gs-lx-fill" style="width: 42%"></span></span><b>1.05 times</b></div>
<div class="gs-lx-bar gs-lx-bad"><span class="gs-lx-lab">Wrong assumption</span><span class="gs-lx-track"><span class="gs-lx-fill" style="width: 82.4%"></span></span><b>2.06 times</b></div>
::::
:::::

Scenario `gulf_stream_like_field_v1`, a simulated field averaged over four random draws. The method is optimal interpolation, a close relative of the Kalman filter. The Kalman filter's own entry has not been checked against a known truth yet. The numbers come from the [evidence file](https://github.com/jejjohnson/geoknowledge/blob/0c1cd248fe98f4dbfe9a0b71984ffb5b9af21ca2/evidence/geobench/geostack/gulf_stream_like_field_v1.json), copied from GeoBench commit `74b102b`; the sizes of the errors are square roots of its calibration scores.
::::::

The two maps score almost the same, but the second one is about twice as wrong as it says it is. You would not see that by looking at the map, and it is the kind of thing a method's entry should warn you about.

## Where it stands today

As of December 2026, the Lexicon has an entry for 245 methods and 143 worked questions, on methane, the ocean, extremes, floods and more. GeoStack brings together 24 software libraries, and GeoBench has 11 made-up worlds to test methods on.

The Lexicon is much further along than the checking. Most methods have an entry but have not been through GeoBench, and most of the running times are estimates that we have not measured. Closing that gap, one method at a time, is the ongoing work.

## Where to go next

- [Open the Lexicon](https://jejjohnson.github.io/geoknowledge/lexicon.html): start from a question, or search for a method by name.
- [One question, all the way through](#lexicon-example): the methane question above, with every step shown.
- [The system map](xref:geostack#system-map): the three projects in detail, with more worked examples.
- [The knowledge base](#knowledge-base-hub): how the entries are designed, for someone who wants to read or write them.
- [GeoKnowledge](https://github.com/jejjohnson/geoknowledge), [GeoStack](https://github.com/jejjohnson/geostack) and [GeoBench](https://github.com/jejjohnson/geobench) on GitHub.
