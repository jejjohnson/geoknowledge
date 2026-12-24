---
title: "The method loop"
subtitle: "GeoKnowledge · the method loop"
short_title: "The method loop"
label: "method-loop"
description: "How a new method travels through GeoKnowledge, GeoBench and GeoStack in six steps: taken apart, examined against a rival, built properly only if it earns its place, and written down win or lose."
date: "2026-12-22"
keywords: [methods, benchmarks, testing, convergence, GeoBench]
---

A new method is taken apart in GeoKnowledge, examined in GeoBench, and built properly in GeoStack only if it earns its place. Win or lose, the result is written down, and the winner becomes the one the next method is compared with.

:::{note} A draft, with its state marked
The loop is a proposal: we describe how we would like to work, on top of what the three projects already do. What was **decided** says so, with its date. What is **suggested** has not been agreed yet. Counts were read on 22 December 2026. What counts as "better" was [reopened, and partly settled](#method-loop-better), on 23 December.
:::

::::{figure}
:label: fig-method-loop
:no-subfigures:

```{image} ../images/method_loop/loop-light.svg
:class: gs-only-light
:alt: The loop. Step 1, take it apart, in GeoKnowledge. Step 2, set the exam, in GeoBench. Step 3, build it cheaply, from GeoStack parts or from scratch. Step 4, run it against a rival, in GeoBench. Step 5, build it properly, in GeoStack, then rerun step 4. Step 6, write it down, in GeoKnowledge. A method that loses goes straight from 4 to 6. Step 6 leads back to step 1. Papers, methods and questions enter at step 1, datasets at step 2.
```

```{image} ../images/method_loop/loop-dark.svg
:class: gs-only-dark
:alt: The loop. Step 1, take it apart, in GeoKnowledge. Step 2, set the exam, in GeoBench. Step 3, build it cheaply, from GeoStack parts or from scratch. Step 4, run it against a rival, in GeoBench. Step 5, build it properly, in GeoStack, then rerun step 4. Step 6, write it down, in GeoKnowledge. A method that loses goes straight from 4 to 6. Step 6 leads back to step 1. Papers, methods and questions enter at step 1, datasets at step 2.
```

The method loop. The colour says who does the step.
::::

Beside the loop runs a second track, for the exam itself: which scores we use, and what counts as a win. It has [a page of its own](#method-loop-evaluation).

Not everything goes all the way round. What arrived decides the route:

:::{table} The route each kind of arrival takes.
:label: tbl-method-loop-routes
| What arrived | Steps |
| --- | --- |
| A new method with a new piece | all six |
| A new mix of pieces we have | 1, 2, 3, 4, 6: no library code |
| A method that loses | 1, 2, 3, 4, 6: with the reason |
| A new dataset or test world | 2, 4, 6: old methods sit the new exam |
| A rewrite, to go faster | 5, then 4 again: the same scores, or an explanation |
| A paper we only want to remember | 1 only: it stays a claim, untested |
:::

(method-loop-one-method)=
## One method, step by step

Suppose we have daily counts of phytoplankton cells and want the bloom hidden behind the noise, with its uncertainty. {cite:t}`corenflos2023auxiliary` offer a new way to draw possible blooms, the auxiliary Kalman sampler. This is its trip round the loop.

:::{table} The auxiliary Kalman sampler on its way round the loop.
:label: tbl-method-loop-sampler
| Step | What the step does | What happened to the sampler |
| --- | --- | --- |
| **1 · Take it apart** | Split the method into pieces. For each one, find the nearest thing already in GeoKnowledge. Stop here if it is something we have under another name. | Two of its pieces are already in gaussx: a Kalman filter, and drawing a path backwards from it. The new piece is the accept-or-refuse step that joins them. |
| **2 · Set the exam** | Find a bench problem that asks the same question, or make one. Fix the pass mark, pick the rival, and include one case that *should* fail. One score [decides](#method-loop-better), and others may explain it. | 500 days of simulated counts, where the true bloom is known. To pass, the 90 % band must hold 85 to 95 % of the days. The rival is a Hamiltonian Monte Carlo sampler. The case that should fail assumes the bloom remembers ten times too long. |
| **3 · Build it cheaply** | Use GeoStack parts where they exist and plain code where they don't. Check it once against a known answer, so that a bug isn't mistaken for a bad idea. | Written from scratch in GeoBench. |
| **4 · Run it against a rival** | Four results are possible: it wins, ties, loses, or wins only in some conditions. The last is the most useful, because it says when to pick which. A tie counts as a win only if the method is measured to be much faster. Where the test has a few comparable parts, such as years, a win also has to clear [a margin over luck](#method-loop-better). | It is right: its band holds 90 % of the days, like the rival's. But for the same work (1,000 passes through the series) it gives 7.3 independent draws on a typical day against 10.2, and 0.8 on its worst day against 5.8. **It loses.** |
| **5 · Build it properly** | Move the new piece into the library that owns the idea, with its tests. Then repeat step 4 with the library code. | Skipped. |
| **6 · Write it down** | Record the scores, how realistic the test was, and what wasn't tested. | Filed as a method with no library code, "not planned", and one open door: it was made for graphics cards, and we haven't tested it on one. |
:::

It lost, so it stopped at the first gate, and that saved writing and maintaining library code nobody would pick. The record of the loss is worth keeping: the next person who finds the paper sees the answer in a minute.

### What the rerun after step 5 is for

Three bench problems already run both versions, the plain one in GeoBench and the library one in GeoStack. For the sea level map, the two agree to 13 decimals. For the methane plume of known strength, the plain version comes out 18 % too low and the library version 12 % too low. Both pass the 25 % limit, but they are not quite the same method. GeoKnowledge already lists the differences, such as how each measures the plume's length, and the rerun shows how much they add up to.

(method-loop-feeds)=
## What feeds the loop

The loop only turns if new things keep arriving. An exam needs three of them at once: **a question, a method and a truth** to mark the answer against.

::::{figure}
:label: fig-method-loop-feeds
:no-subfigures:

```{image} ../images/method_loop/feeds-light.svg
:class: gs-only-light
:alt: Three doors. Questions and methods enter through GeoKnowledge, truths through GeoBench. There are 162 questions, 134 of them with no exam; 253 methods, 219 of them never benched; and 5 real records, the rest simulated. All three meet in one exam. What the exam lacks is what to look for next, at any of the three doors.
```

```{image} ../images/method_loop/feeds-dark.svg
:class: gs-only-dark
:alt: Three doors. Questions and methods enter through GeoKnowledge, truths through GeoBench. There are 162 questions, 134 of them with no exam; 253 methods, 219 of them never benched; and 5 real records, the rest simulated. All three meet in one exam. What the exam lacks is what to look for next, at any of the three doors.
```

The three things an exam needs, and how many we hold. Not all 134 questions need a dataset: many, such as turning longitude and latitude into map metres, have one exact answer, and an ordinary test covers them.
::::

Four more pages follow from here, each its own line of thought. What a newcomer has to show before it comes in is on [How each part grows](#method-loop-growth). What comes out for other people is on [What the parts produce](#method-loop-products). How we judge an answer is on [The evaluation track](#method-loop-evaluation), with [the proposal](#method-loop-scoring-proposal) behind it, [the pilot](#method-loop-scoring-pilot) and [the verdicts it changed](#method-loop-margin-verdicts). How each trip round could make the next one better is on [How the loop improves itself](#method-loop-improves).

(method-loop-convergence)=
## Does "correct" mean we can skip convergence?

Partly, and it depends on what "correct" means. Take a patch of dye carried by a current. There are four things in play, and three gaps between them where something can go wrong. Each gap has its own kind of test.

::::{figure}
:label: fig-method-loop-gaps
:no-subfigures:

```{image} ../images/method_loop/gaps-light.svg
:class: gs-only-light
:alt: A chain of four: the code, the formula, the equation, the world. Between code and formula, correctness, checked by known answers and Lean proofs for every version of the code. Between formula and equation, convergence, checked once by halving the cell. Between equation and world, the bench, with a known truth and a rival, for every new kind of world.
```

```{image} ../images/method_loop/gaps-dark.svg
:class: gs-only-dark
:alt: A chain of four: the code, the formula, the equation, the world. Between code and formula, correctness, checked by known answers and Lean proofs for every version of the code. Between formula and equation, convergence, checked once by halving the cell. Between equation and world, the bench, with a known truth and a rival, for every new kind of world.
```

Three gaps, three tests. Passing one doesn't mean passing the next.
::::

**Where it holds:** convergence belongs to the formula, so it needs checking once. If a second version of the code is shown to match the same formula, by a proof or against the first version, it inherits the result.

**Where it breaks:** many correctness tests check a *property*, such as "the total amount of dye stays the same", and wrong code can have that property too. We tried it with four small versions of the dye problem, in one dimension on a ring, with a smooth dye and a smooth current.

::::{figure}
:label: fig-method-loop-convergence
:no-subfigures:

```{image} ../images/method_loop/convergence-light.svg
:class: gs-only-light
:alt: Error against the number of cells, 32 to 256, on log axes. The right code falls from 0.54 to 0.008 percent. The advective form falls from 6.7 to 0.84 percent. Reading the current one face off falls from 13.4 to 1.7 percent. A flux 10 percent too small stays at 10 percent.
```

```{image} ../images/method_loop/convergence-dark.svg
:class: gs-only-dark
:alt: Error against the number of cells, 32 to 256, on log axes. The right code falls from 0.54 to 0.008 percent. The advective form falls from 6.7 to 0.84 percent. Reading the current one face off falls from 13.4 to 1.7 percent. A flux 10 percent too small stays at 10 percent.
```

The largest error in the rate of change, as a share of the largest true rate. Computed by [`method_loop.py`](https://github.com/jejjohnson/geoknowledge/blob/main/notebooks/background/method_loop.py), on an invented dye and current.
::::

:::{table} Four versions of the dye problem, under two tests.
:label: tbl-method-loop-convergence
| Version | Is the total kept? | Error when the cells are halved |
| --- | --- | --- |
| Right | yes, exactly | 4 times smaller |
| Bug: current read one face off | yes, exactly | **only 2 times smaller, where we expect 4** |
| Bug: flux 10 % too small | yes, exactly | **stuck at 10 %** |
| Another formula (the advective form) | **no, it leaks 1 % per unit time at 256 cells** | 2 times smaller, as expected |
:::

Both bugs keep the total exactly, because whatever leaves one cell enters the next. A proof of conservation would pass them. The convergence test catches both, and so would a proof that the code equals the formula. The last row fails the other way round: it converges, and it doesn't conserve.

Which of these tests a given method needs is on [the page about growth](#method-loop-growth-tests).

(method-loop-record)=
## What the record should say

One label per method had been floated: proposed, benched, verified. The chain above says that is too few. A method can be proved in Lean and never have met a known truth, or do well on real data with no library code at all. We suggest three marks instead, one per gap. Here are five real methods marked that way.

:::{table} Five methods with the three suggested marks.
:label: tbl-method-loop-marks
| Method | Code matches formula | Formula approaches equation | Works in the world |
| --- | --- | --- | --- |
| **Transport of dye** (first-order upwind, gridax) | **Proved** on a few cells, in the Lean trial | **Measured** in gridax's slow tests | Never benched |
| **Sea level map** (optimal interpolation, gaussx) | **Run**: matches the plain version to 13 decimals | Nothing to converge | **Toy world**: recovers 80 % of the pattern, with honest error bars |
| **Methane plume flux** (integrated mass enhancement, plumax) | **Run**: differs in how it measures length | Not recorded | **Simulated plume**: 12 % too low, limit 25 % |
| **Filling gaps in a current record** (Kalman smoother, gaussx) | **Read** only: the bench ran its own plain version | Nothing to converge | **Real record** (Florida Current): error only 2 % smaller than a straight line's |
| **Auxiliary Kalman sampler** | No library code | **Measured**: 7.3 independent draws per 1,000 passes | **Simulated counts**: right, but loses to its rival |
:::

The first and last marks mostly exist already: GeoKnowledge records whether code was *not found*, *read* or *run*, and which bench run a method had. The middle one has no field, and "proved" has none yet either.

(method-loop-state)=
## What exists, and what is missing

**Works today**

- Taking a paper apart and filing its pieces, as three skills in GeoKnowledge.
- 28 bench problems. Each states what should pass and what should fail before it runs, and 13 of them use real records.
- Building from scratch: GeoBench runs a method in plain Python first. Three problems also run with GeoStack code.
- Six kinds of test in the libraries. Proofs are the newest, in gridax and radiomax so far.
- Scores copied back into GeoKnowledge, losses included. A person reviews them before any claim changes.

**Missing**

- **A finished meaning of "better".** The margin over luck is decided and in the bench, but whether to refuse a blurred map is open ([the evaluation track](#method-loop-better)).
- **The rule for getting into GeoStack.** It was decided on 22 December 2026 (below), but it isn't a working rule in any of the repositories yet.
- **A rival in every exam.** The GeoBench design asks for two, a floor (the cheapest thing that could work) and a bar (the best in use). A bench problem isn't required to name either.
- **A rule for growing each part.** GeoBench now has one for small real problems. The rules for the other parts are on [How each part grows](#method-loop-growth). Those that were only suggested there were agreed on 24 December 2026, all but two, and are not yet written into the repositories.
- **A way to find the exam.** Each problem names the question it answers, but step 1 doesn't look it up for us.
- **The three marks** on each entry.
- **Coverage.** 34 of 253 methods have been through the bench, and only 8 links to library code have been run there.

(method-loop-decisions)=
## Three things decided, two still open

**What earns a place in GeoStack? Decided, 22 December 2026.** There are two ways in. A method **beats today's method somewhere**, in at least one situation we can name. Or it **gives the same answer and error bars much faster**, within a set limit and at a measured lower cost. Being correct is not enough by itself. The second way is for fast copies of a slow method we trust, such as an emulator of an ocean model. How close is "the same", and how much is "much faster", still need numbers. Two details are suggested, not agreed: a method that answers something today's method can't also counts, and basic building blocks, such as a unit conversion, are exempt because they have no rival.

**How do new things come in? Decided, 22 December 2026.** Once a week, a search looks for papers and data that would fill a gap, and papers that look interesting are added by hand, gap or no gap. Small data comes first. The search was waiting for the rules on [How each part grows](#method-loop-growth), and was agreed with them on 24 December 2026.

**What counts as a win? Decided, 23 December 2026.** One score decides, and where a test has a few comparable parts, such as years or decades, the gain also has to be larger than its spread between them. The Spanish station maps keep the old rule for now. [The pilot](#method-loop-better) behind this left one thing open: whether a map that wins by being blurred should be refused.

**Three marks, or one label? Open.** We suggest three marks, with a one-word summary worked out from them for the Lexicon, so nobody types it by hand.

**Where does from-scratch code live? Open.** We suggest it stays in GeoBench, where it is today, even after the library version exists. The two then check each other, as they did for the methane plume.

:::{seealso}
The [system map](xref:geostack#system-map) shows what each of the three projects holds, and the [testing strategy](https://jejjohnson.github.io/geostack/testing-strategy) describes the kinds of test in the libraries. The counts come from GeoKnowledge and from GeoBench's [scenarios](https://github.com/jejjohnson/geobench/tree/main/configs/scenarios) and [results](https://github.com/jejjohnson/geobench/blob/main/docs/kb/results.md).
:::
