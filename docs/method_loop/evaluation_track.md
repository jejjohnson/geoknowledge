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
The page builds on a proposal of 23 December 2026, [a scoring step for GeoBench](https://claude.ai/artifact/V2J9TKMKsPs9xZet8Bopni) (a private draft, so the link opens only for people it is shared with). What was **decided** says so. Everything else, the order of the steps included, is **suggested** and has not been agreed yet.
:::

(method-loop-evaluation-problem)=
## Why one number is not enough

GeoBench forecasts a map of Gulf Stream temperature ten days ahead. The method under test is off by 1.28 °C. A simple rival, where today's departure from the season fades at each spot's own rate, is off by 1.22 °C, so the rival wins. The numbers come from the [evidence file](https://github.com/jejjohnson/geoknowledge/blob/ec355d7a2279319116e0e53e6044a060176fa448/evidence/geobench/gulf_stream_temperature_forecast_v1.json), copied from GeoBench commit `eb27ba6`.

But a fading departure is also a flatter map, and squared error rewards flat maps. A sharp front in slightly the wrong place is charged twice, once where it is missing and once where it appears, which is known as the double penalty. So from these two numbers we can't tell whether the rival forecasts the front better or only flattens it.

The proposal tried this on 60 invented maps with a front, where we know what is wrong with each answer:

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

Here is the Gulf Stream forecast on its way along the track. It is the pilot, so most of it is still ahead of us.

:::{table} The Gulf Stream temperature forecast on the evaluation track.
:label: tbl-method-loop-evaluation-steps
| Step | What the step does | For the Gulf Stream | State |
| --- | --- | --- | --- |
| **A · Name the mistakes** | Say what would make an answer wrong for this question. GeoKnowledge sorts mistakes into [five families](#lens-geobench-scores), such as scale and representation. | The front is in the wrong place, or it is too smooth, or the error sits at one size of eddy | by hand |
| **B · Choose the scores** | One score decides, and a few more explain. Each comes with a prediction, written before anyone sees a value. | RMSE decides. Front displacement, sharpness and error by scale explain | first half works today |
| **C · Save the predictions** | Keep the method's maps, the rival's and the truth. | Ten-day forecasts for 2016 to 2019 | missing: only the scores are kept |
| **D · Score them** | Compute the scores in a step after the run. The rival gets the same scores as the method. | diagnostix already has the displacement and the error by scale | missing |
| **E · Give the verdict** | Win, tie or lose, by a rule fixed in advance. | Today the lower RMSE wins | works today, and [the rule is open](#method-loop-better) |
| **F · Write down what it saw** | Record which mistakes each score caught and which it missed, beside the method and beside the score. | Whether the rival forecasts the front or flattens it | missing: only the scores are copied back |
:::

**Why C and D are apart from the run.** Today each problem computes its own scores and throws the predictions away, so a new question about an old forecast means running the method again. With the predictions saved, it only means running step D again.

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

- **A pilot goes ahead,** on the Gulf Stream temperature forecast only. There are no results yet.
- **The scoring code may import diagnostix,** and no other GeoStack library, in one new folder of GeoBench.
- **The rule of one score per test is relaxed,** and open to challenge. The pilot starts with one score that decides, and up to three more that explain why a method won or lost.

The pilot compares rules for a win. Four come from the proposal, and the margin was added to the comparison the same day. All five are candidates, and none is agreed.

:::{table} Five candidate rules for a win. The margin can be added to any of the first three.
:label: tbl-method-loop-better-rules
| Rule | A method wins when | Main risk |
| --- | --- | --- |
| **One score** (today's) | it beats the rival on that score | it rewards a mistake the score can't see |
| **One score with a guard** | it also stays within a limit on a second score, such as sharpness | the limit is arbitrary |
| **Several scores, all required** | it beats the rival on each of them | good methods fail by chance |
| **No single verdict** | there is no win, only a profile of scores | every method can claim one |
| **A margin** | its gain is larger than the spread between the held-out years | with few years, a small real gain is missed |
:::

The margin answers a worry about chance. Two copies of the same method that differ only in random noise will beat each other on one score about half the time. The [GeoBench design](#lens-geobench-a-contrast-with-its-interval) already says that a win must clear the noise and that anything less is a tie, but the bench doesn't require it yet.

**Two more suggestions,** also not agreed:

- **The question chooses the score.** For the heat held in a region, RMSE is fair and some blur does little harm. For finding the front, displacement matters more.
- **"The same answer, much faster" needs the same scores.** That is the [second way into GeoStack](#method-loop-decisions). A fast copy of an ocean model could match its RMSE and still blur every front, so "the same" should mean the same on the explaining scores too.

Until this is settled, one score decides, and "better" on these pages means better on that score.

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

A rule decides every verdict, so its exam is harder. We suggest four checks:

- **Do the scores disagree** about the winner? If they never do, there is no reason to change the rule.
- **Is the disagreement real?** It should point the same way in most held-out years.
- **Does the rule get known cases right,** such as a front moved by one cell against one that is heavily smoothed?
- **How often does it find a winner by chance,** between two copies of the same method?

The first two need real data, and one problem with four held-out years can show that something is wrong but can't settle it for the whole bench. The last two use invented fields, and can be repeated as often as we need. The candidate rules and their limits are written down before the results, and "not enough evidence yet" is a valid answer.

If another rule wins, a person says yes first. Then the old verdicts are worked out again under the new rule, in a change of their own, because GeoKnowledge copies them. This is the third level of [How the loop improves itself](#method-loop-improves): the results change how we judge the next one.

(method-loop-evaluation-open)=
## Open questions

- **Which rule for a win?** The pilot reports what its evidence supports.
- **Who chooses the deciding score?** We suggest that the question in GeoKnowledge names the mistakes that matter, and the test card picks the score from them.
- **Do we go back to the old problems?** We suggest not before the pilot is done. The other problems keep their scores as they are.

:::{seealso}
The forecast's scores are on GeoBench's [results page](https://github.com/jejjohnson/geobench/blob/main/docs/kb/results.md), and its present rule is in the [toy test protocol](https://github.com/jejjohnson/geobench/blob/main/docs/toy/protocol.md). The rules for growing the benches are on [How each part grows](#method-loop-growth-benches).
:::
