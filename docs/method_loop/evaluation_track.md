---
title: "The evaluation track"
subtitle: "GeoKnowledge · the method loop"
short_title: "The evaluation track"
label: "method-loop-evaluation"
description: "How GeoKnowledge, GeoBench and GeoStack judge an answer together: name the mistakes, choose the scores, save the predictions, score them apart from the run, and settle what counts as better."
date: "2026-12-23"
keywords: [evaluation, scores, benchmarks, double penalty, GeoBench, diagnostix]
---

[The method loop](#method-loop) asks whether a method beats its rival. This page asks what "beats" means, and who decides. It is a second track that runs beside the loop: the loop tests the methods, and the track tests how we judge them.

:::{note} A draft, with its state marked
The page builds on a proposal of 23 December 2026, [a scoring step for GeoBench](#method-loop-scoring-proposal). What was **decided** says so. Everything else, the order of the steps included, is **suggested** and has not been agreed yet.
:::

(method-loop-evaluation-problem)=
## Why one number is not enough

GeoBench forecasts a map of Gulf Stream temperature ten days ahead. The method under test is off by 1.28 °C. A simple rival, where today's departure from the season fades at each spot's own rate, is off by 1.22 °C, so the rival wins. The numbers come from the [evidence file](https://github.com/jejjohnson/geoknowledge/blob/ec355d7a2279319116e0e53e6044a060176fa448/evidence/geobench/gulf_stream_temperature_forecast_v1.json), copied from GeoBench commit `eb27ba6`.

But a fading departure is also a flatter map, and squared error rewards flat maps. A sharp front in slightly the wrong place is charged twice, once where it is missing and once where it appears, which is known as the double penalty. So from these two numbers we can't tell whether the rival forecasts the front better or only flattens it. [The pilot](#method-loop-evaluation-pilot) looked, and both maps turn out equally flat.

[The proposal](#method-loop-scoring-proposal) tried this on 60 invented maps with a front, where we know what is wrong with each answer:

:::{table} Two wrong answers under three scores. The numbers are the proposal's own trial, on invented maps.
:label: tbl-method-loop-better
| Score | Front moved by 83 km | Front smoothed |
| --- | --- | --- |
| **Typical error** (RMSE) | 1.99 °C | **1.05 °C, so it wins** |
| **How far the front is from its true place** | 83 km | 0 km |
| **How sharp the map is** (1 is right) | 1.00 | 0.62 |
:::

The error prefers the blurred map, and it can't say which of the two mistakes was made. The other two scores can.

(method-loop-evaluation-steps)=
## The track, step by step

::::{figure}
:label: fig-method-loop-evaluation
:no-subfigures:

```{image} ../images/method_loop/evaluation-light.svg
:class: gs-only-light
:alt: The evaluation track. Step A, name the mistakes, in GeoKnowledge. Step B, choose the scores, in GeoBench. Step C, save the predictions, in GeoBench. Step D, score them, in GeoBench with diagnostix. Step E, give the verdict, in GeoBench. Step F, write down what each score saw, in GeoKnowledge. Two dashed paths lead back. A mistake no score saw goes from F to A and asks for a new score. A rule that picks the wrong winner goes from F to E and has to change.
```

```{image} ../images/method_loop/evaluation-dark.svg
:class: gs-only-dark
:alt: The evaluation track. Step A, name the mistakes, in GeoKnowledge. Step B, choose the scores, in GeoBench. Step C, save the predictions, in GeoBench. Step D, score them, in GeoBench with diagnostix. Step E, give the verdict, in GeoBench. Step F, write down what each score saw, in GeoKnowledge. Two dashed paths lead back. A mistake no score saw goes from F to A and asks for a new score. A rule that picks the wrong winner goes from F to E and has to change.
```

The evaluation track. The colour says which project holds the step, and the dashed paths are how the track corrects itself.
::::

Here is the Gulf Stream forecast on its way along the track. It is the pilot, whose code and results came in with [GeoBench pull request 86](https://github.com/jejjohnson/geobench/pull/86). The last column is the state of the bench as a whole.

:::{table} The Gulf Stream temperature forecast on the evaluation track.
:label: tbl-method-loop-evaluation-steps
| Step | What the step does | For the Gulf Stream | State |
| --- | --- | --- | --- |
| **A · Name the mistakes** | Say what would make an answer wrong for this question. GeoKnowledge sorts mistakes into [five families](#lens-geobench-scores), such as scale and representation. | The front is in the wrong place, or it is too smooth, or the error sits at one size of eddy | by hand |
| **B · Choose the scores** | One score decides, and a few more explain. Each comes with a prediction, written before anyone sees a value. | RMSE decides. Front displacement, sharpness and error by scale explain | first half works today |
| **C · Save the predictions** | Keep the method's maps, the rival's and the truth. | Ten-day forecasts for 2016 to 2019 | in the pilot only |
| **D · Score them** | Compute the scores in a step after the run. The rival gets the same scores as the method. | Where the front is, how sharp the map is, and the error by wavelength | in the pilot only |
| **E · Give the verdict** | Win, tie or lose, by a rule fixed in advance. | The lower RMSE wins, if the gain is larger than its spread between years | works today: [the margin](#method-loop-better) is in the bench |
| **F · Write down what it saw** | Record which mistakes each score caught and which it missed, beside the method and beside the score. | The rival flattens the map as much as the method does | missing: only the scores are copied back |
:::

**Why C and D are apart from the run.** Outside the pilot, each problem computes its own scores and throws the predictions away, so a new question about an old forecast means running the method again. With the predictions saved, it only means running step D again.

### What each project holds

:::{table} The evaluation track across the three projects.
:label: tbl-method-loop-evaluation-projects
| Project | What it holds for evaluation | It does not hold |
| --- | --- | --- |
| **GeoKnowledge** | The theory: [what a score can see](#lens-geobench-scores), and [the evaluation stack](#evaluation-stack), which splits a judgement into the quantity, the condition, the reference, the metric and the attribution | numbers it did not get from the bench |
| **GeoBench** | The choice of scores for each problem, the predictions, the verdict and the rule behind it | score functions that others could use |
| **GeoStack** | The score functions, in diagnostix: scores of points, ensembles, scales, structure and physics, and tests of whether one method beats another by more than chance | any opinion about which score to use |
:::

(method-loop-better)=
## What counts as better?

**Decided, 23 December 2026:**

- **A win needs a margin over luck, where a problem is judged on a few comparable parts,** such as years or decades. The gain, averaged over the parts, has to be larger than its spread between them (one standard deviation).
- **The maps of the Spanish stations keep the old rule for now,** where the lower score wins. They are judged on many small squares, and the margin was only tested on four years.
- **The scoring code may import diagnostix,** and no other GeoStack library, in one new folder of GeoBench.
- **The rule of one score per test is relaxed,** and open to challenge. One score still decides, and others beside it explain why a method won or lost.

**Still open:** whether a map that wins by being blurred should be refused.

The bench applies the margin since [pull request 87](https://github.com/jejjohnson/geobench/pull/87), and [eight old wins no longer count](#method-loop-margin-verdicts).

(method-loop-evaluation-pilot)=
### What the pilot found

The pilot tried six rules on copies of one method, on invented fronts where we know the better answer, and on the ten-day Gulf Stream forecast. The rules, their limits and the way to choose between them were written down before any result. The maps, and all the scores, are on [the pilot's own page](#method-loop-scoring-pilot).

:::{table} Six rules for a win. The first column of numbers should be low and the second high. The numbers are in the [evidence file](https://github.com/jejjohnson/geoknowledge/blob/main/evidence/geobench/diagnostics/deciding_rules_v1.json), copied from GeoBench commit [`eb15a13`](https://github.com/jejjohnson/geobench/commit/eb15a138d01c7d52544523ab934e5b1e67c4bdd4).
:label: tbl-method-loop-better-rules
| Rule | A method wins when | A copy of the same method wins | The better answer wins | Verdict |
| --- | --- | --- | --- | --- |
| **One score** | it beats the rival on that score | 51 % | 100 % | the old rule, stays for the station maps |
| **With a margin** | its gain is also larger than its spread between years | **7 %** | **100 %** | **decided** |
| **With a guard** | its map is also at most 10 % flatter than the rival's | 51 % | 100 % | open |
| **With both** | it passes the margin and the guard | 7 % | 100 % | open, with the guard |
| **All three scores** | it beats the rival on error and on sharpness, and its front is no further off | 27 % | 63 % | refuses good answers |
| **Any one score** | it wins on whichever score it likes | 100 % | 100 % | everyone wins something |
:::

**Why the margin.** Two copies of one method differ only in random noise, yet under the old rule one of them "beats" the other about half the time. With the margin that drops to 7 %, and the better answer still wins every time. It's the same check as asking whether a trend in sea level is larger than its year-to-year wobble.

**Why the guard is still open.** The margin does nothing about blur. When the invented choice is a front moved by 83 km or a blurred one, the blur still wins every time, while a guard refuses it. The real forecast shows the same trade. The method beats keeping today's departure from the season by 11 % in squared error, but its map keeps only 70 % of the true slope, while the kept one has all of it (from the [forecast's own scores](https://github.com/jejjohnson/geoknowledge/blob/main/evidence/geobench/diagnostics/gulf_stream_temperature_forecast_v1.json)). The fading rival of the first section has a lower error still, and it keeps 70 % too. So a flat map is the price of a low error. Whether that price is fair depends on the question: it is for the heat in the box, and it isn't for finding the front. The guard waits for a question that asks for the front, and for a second record.

**Two suggestions,** not agreed yet:

- **The question chooses the score.** For the heat held in a region, RMSE is fair and some blur does little harm. For finding the front, displacement matters more.
- **"The same answer, much faster" needs the same scores.** That is the [second way into GeoStack](#method-loop-decisions). A fast copy of an ocean model could match its RMSE and still blur every front, so "the same" should mean the same on the explaining scores too.

So on these pages "better" means better on the one deciding score, and by more than the margin where the margin applies.

(method-loop-evaluation-new-score)=
## How a new score earns its place

A score can be wrong in the same way as a method, so we suggest that it takes an exam too. The rival is the score we already have.

1. **Name the mistake it sees** and the present scores miss. If there is none, we stop here.
2. **Test it on invented answers** whose mistakes we made ourselves, such as a front that was moved and a front that was smoothed. It has to tell them apart.
3. **Try it on a real problem.** If it always picks the same winner as the deciding score, it adds nothing there.
4. **Move it into diagnostix, with its tests,** if a second problem would use it. Until then it stays in GeoBench.
5. **Write down what it sees and what it doesn't** in GeoKnowledge, also when it fails.

The proposal's trial already failed two scores at step 2, which is a good reason to have it:

:::{table} Two scores that did not pass on the invented maps.
:label: tbl-method-loop-evaluation-failed
| Score | Front moved by 83 km | Front smoothed | What is wrong |
| --- | --- | --- | --- |
| **Displacement, measured on the temperature itself** | 0 km | 0 km | It misses the move. Measured on the gradient, it finds all 83 km |
| **Slope kept along the true front** (in GeoBench today) | 0.43 | 0.40 | It can't tell a moved front from a smoothed one |
:::

### And a new rule for "better"

A rule decides every verdict, so its exam is harder. We suggest four checks, and the margin went through all of them:

- **Do the scores disagree** about the winner? If they never do, there is no reason to change the rule.
- **Is the disagreement real?** It should point the same way in most held-out years.
- **Does the rule get known cases right,** such as a front moved by one cell against one that is heavily smoothed?
- **How often does it find a winner by chance,** between two copies of the same method?

The first two need real data, and one problem with four held-out years can show that something is wrong but can't settle it for the whole bench. The last two use invented fields, and can be repeated as often as we need. The candidate rules and their limits are written down before the results, and "not enough evidence yet" is a valid answer.

If another rule wins, a person says yes first, as happened for the margin. Then the old verdicts are worked out again under the new rule, in a change of their own, because GeoKnowledge copies them. This is the third level of [How the loop improves itself](#method-loop-improves): the results change how we judge the next one.

(method-loop-evaluation-open)=
## Open questions

- **Should blur be refused?** The pilot could not settle it. It needs a question that asks for the front, and a second record.
- **Does the margin work on many small parts?** It was tested on four years, not on the squares of the Spanish station maps.
- **Who chooses the deciding score?** We suggest that the question in GeoKnowledge names the mistakes that matter, and the test card picks the score from them.
- **Do the other problems get explaining scores too?** The margin reaches them now. Front position and sharpness are only scored in the pilot.

:::{seealso}
The forecast's scores are on GeoBench's [results page](https://github.com/jejjohnson/geobench/blob/main/docs/kb/results.md), and its rule today is in the [toy test protocol](https://github.com/jejjohnson/geobench/blob/main/docs/toy/protocol.md). The rules for growing the benches are on [How each part grows](#method-loop-growth-benches).
:::
