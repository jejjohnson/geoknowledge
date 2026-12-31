---
title: "How the loop improves itself"
subtitle: "GeoKnowledge · the method loop"
short_title: "How the loop improves itself"
label: "method-loop-improves"
description: "Three levels at which the method loop can get better, told through a sea level forecast: a better answer, a better start and a better way of working, with a score of the predictions GeoBench made on real data and the traps of learning from our own results."
date: "2026-12-22"
keywords: [self-improvement, predictions, calibration, data assimilation, GeoBench]
---

[The method loop](#method-loop) takes a new method, tests it against a rival, and keeps what we learned. This page asks for one thing more: that each trip round makes the next trip better.

:::{note} A draft, with its state marked
What runs today was checked in the repositories on 22 December 2026. The three steps, the guards marked missing and the open questions are suggestions, and none of them has been agreed.
:::

(method-loop-improves-levels)=
## Three levels of better

Think of a sea level forecast. Every day it takes in new altimeter tracks and corrects the map. That can get better in three ways, and the loop has the same three.

:::{table} The three levels, in a forecast and in the loop.
:label: tbl-method-loop-improves-levels
| Level | In a sea level forecast | In the loop | Today |
| --- | --- | --- | --- |
| **1. A better answer** | Today's map, corrected with today's tracks | Taking out the effect of height cut the error of the Spain map from 3.6 °C to 1.1 °C | works today |
| **2. A better start** | Today's map is where tomorrow's forecast begins | The winner becomes the next one to beat, and losses are kept | by hand |
| **3. A better way of working** | Past misses show the error settings were wrong, so every later map improves | Past results change what we try next, and how we test it | **missing** for the most part |
:::

**Only the third one is "recursive self-improvement".** The first two make better maps. The third makes a better map-maker. One such change came on 23 December 2026: a pilot showed that luck alone won half the time, so a win now needs [a margin](#method-loop-better).

::::{figure}
:label: fig-method-loop-levels
:no-subfigures:

```{image} ../images/method_loop/levels-light.svg
:class: gs-only-light
:alt: Choose what to try, run it round the loop, compare the prediction with the score. Every result is kept, and the winner becomes the next rival: level 2. The same surprise twice changes a rule, which changes how the next thing is chosen: level 3. That last path is dashed, because it is missing today.
```

```{image} ../images/method_loop/levels-dark.svg
:class: gs-only-dark
:alt: Choose what to try, run it round the loop, compare the prediction with the score. Every result is kept, and the winner becomes the next rival: level 2. The same surprise twice changes a rule, which changes how the next thing is chosen: level 3. That last path is dashed, because it is missing today.
```

Solid paths happen today, mostly by hand; dashed ones are missing. It is the same shape as a forecast system: a single misfit updates the state, and a misfit that keeps coming back means the system itself needs changing.
::::

[The filter that improves itself](#bg-self-improving-filter) works the same idea through on a small simulated ocean, where every part of it can be measured.

(method-loop-improves-today)=
## What already runs

Level 3 isn't empty: two small pieces of it are there, the first two rows.

:::{table} The pieces of level 3, and their state.
:label: tbl-method-loop-improves-today
| Piece | What it does now | State |
| --- | --- | --- |
| **Timings feed the ranking** | GeoBench times a method, and GeoKnowledge uses that when it ranks methods by speed. 66 costs work this way | works today |
| **Reviews teach the reviewer** | When a code review misses something, the rule is to add it to the review checklist | works today |
| **Scores sit beside a method** | GeoKnowledge shows them as a note. They don't move a method up or down, on purpose: a score is only true of the data it came from | works today |
| **Predictions are written first** | Each test on real data says beforehand what should pass and fail. A wrong guess stays in the file, with the reason | works today |
| **The predictions are scored** | Nobody adds them up. The saved results count every one "as expected", because a wrong guess is corrected before it is counted | missing |
| **The next test is chosen from the record** | A person chooses, from a list of candidates. The weekly search for gaps was off when this was checked, and was agreed on 25 December 2026 | by hand |
| **A repeated mistake changes a rule** | The rule for code reviews has no twin for the bench | missing |
:::

(method-loop-improves-guesses)=
## What our own guesses already say

So we added them up. The first 11 problems on real data held **40 predictions made before the first run, and 30 came out right.** The kind of test matters much more than the total:

::::{figure}
:label: fig-method-loop-guesses
:no-subfigures:

```{image} ../images/method_loop/guesses-light.svg
:class: gs-only-light
:alt: Break a setting on purpose, 7 of 7 right. Ask where the method should be weak, 7 of 7. Will the method pass, 14 of 20. Learn from thin or lopsided data, 2 of 6.
```

```{image} ../images/method_loop/guesses-dark.svg
:class: gs-only-dark
:alt: Break a setting on purpose, 7 of 7 right. Ask where the method should be weak, 7 of 7. Will the method pass, 14 of 20. Learn from thin or lopsided data, 2 of 6.
```

One dot per prediction, in the first 11 problems on real data, counted from GeoBench's [scenarios](https://github.com/jejjohnson/geobench/tree/ae44c5e7fd227b156b49a5ec9844f77288945bcb/configs/scenarios). Every prediction, what was found and the group we put it in are in [`predictions.json`](https://github.com/jejjohnson/geoknowledge/blob/main/docs/images/method_loop/predictions.json).
::::

Read as a forecaster would, that says three things.

- **We know how to break a method.** With 14 out of 14 in the first two groups, those tests still guard against mistakes in the code, but they no longer teach us much.
- **We are a little too hopeful about methods.** Six of the 20 we backed did not pass. Three of those were on Gulf Stream temperature, where a method built on spatial patterns lost to a simple rival that follows each spot through time.
- **We don't know when thin data hurts.** We expected winter days alone to spoil the rain forecast for the whole year, and they didn't. Fifteen recent years were enough to beat a forecast that ignores warming.

**This needs care.** Forty is a small number, many share the same data, and we drew the four groups after seeing which guesses were wrong. It is a hunch for the next tests to check. We left out six tests that were added after a first run. All six went as expected, which is what we would hope when the answer is half known.

### The Argo float has run since

Two more problems came in after we drew those groups: temperature and salinity with depth, from one Argo float. They add 13 predictions made beforehand, and 7 came out right, which makes **37 of 53** in all. So the hunch met new data once:

- **Breaking a setting** kept its record. A coarse thermometer and a length scale too short both failed, as we said.
- **Thin data** stayed a toss-up, one right of two. We expected learning from ten depths to hurt the spline, and it still beat straight lines, by 23 % in squared error. Learning from eight profiles did do worse.
- **Asking where the method should be weak** lost its perfect record. Two tests we expected to fail both passed.
- **Backing a method** did badly: three of the four we backed fell short.

(method-loop-improves-steps)=
## Three steps to level 3

All of this section is suggested. The order matters, because each step needs the one before.

### 1. Score the guesses

Give each prediction a chance instead of a yes or no: "80 % sure it passes". Then count, for each kind of test, how often 80 % came true. This is what a weather service does with its rain forecasts, and it costs one number per test.

The guess also needs its own line that is never edited. Today a right guess and a corrected one can look the same in the saved results.

### 2. Let the record pick the next test

In the [decision stack](#decision-stack) this is the **policy**: what to do next, given what we believe. Ours would be simple. Among tests that are small enough, pick the one that

- would **change what we do**, whichever way it comes out,
- is of a kind we **guess badly**, or have never tried,
- and **costs least**.

The Argo float was the first choice by that rule: a shape of data we had never tried, and a question about thin data, where we guess worst. It was also a good choice, since six of its thirteen predictions surprised us. A test with a length scale ten times too short would come last.

### 3. Turn a repeated mistake into a rule

One surprise stays a result. When the same surprise comes twice, it becomes a proposed rule, and the maintainer says yes or no. We may have the first one:

:::{admonition} A first candidate
**The surprise, twice:** on Gulf Stream temperature, spatial patterns lost to a simple rival that knows how each spot changes in time. Once when filling clouds (1.59 °C against 1.07 °C), once when forecasting ten days ahead (1.28 °C against 1.22 °C).

**The rule it suggests:** any test on a map that changes in time has a rival that follows each spot on its own.

**Before it becomes a rule:** both came from the same box of ocean, so it should be tried on another one. The ten-day forecast was also decided by squared error, which favours flat maps. [The pilot](#method-loop-better) checked: both maps were equally flat, so flatness does not explain the loss.
:::

(method-loop-improves-traps)=
## How it could fool itself

A loop that learns from its own scores can learn to please itself. Data assimilation has the same trouble: a filter that grows too sure stops listening to the observations, and drifts away while reporting tiny errors. [The filter page](#bg-self-improving-filter-homework) shows one doing exactly that.

:::{table} Four traps and their guards.
:label: tbl-method-loop-improves-traps
| The trap | What it looks like here | The guard | State |
| --- | --- | --- | --- |
| **Trying until something wins** | Test ten versions on the same 149 stations, and keep the best | Test the winner on data it never met. For Spain, another country | by hand |
| **Exams that grow familiar** | After many rounds, every method has been shaped by the same records | Keep some records locked, and open them once, at the end | missing |
| **Easy exams** | We pick tests we expect to pass, and the scores look better and better | Something must fail in every test, and step 2 favours tests we guess badly | works today, for the first half |
| **Rules that write themselves** | A loop that changes its own pass marks can always pass | A new rule needs a person's yes, and says which results led to it | by hand |
:::

**How to know it is working:** our guesses get better on kinds of test we used to get wrong, and on data nobody has seen. Rising scores alone don't show it.

(method-loop-improves-open)=
## Open questions

- **Shall we start with the guesses?** We suggest yes. It is the cheapest step, and the other two need it. It would mean one new line per test in GeoBench, and a table that adds them up.
- **Which records stay locked?** We suggest none of the five we have, since they have all been used. Lock the next one that is big enough to split, before anyone looks at it.

:::{seealso}
The predictions count as made beforehand because the scenario files say so; for the two Gulf Stream problems the history shows it too. The scores are on GeoBench's [results page](https://github.com/jejjohnson/geobench/blob/main/docs/kb/results.md).
:::
