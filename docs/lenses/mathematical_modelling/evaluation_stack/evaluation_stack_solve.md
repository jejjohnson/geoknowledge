---
title: "The evaluation solve"
subtitle: "GeoStack · lens 3 · the evaluation stack"
short_title: "The evaluation solve"
description: "The Execute tier of the evaluation stack: the average over test cases with its interval, a paired contrast between two design points, and the rules by which costs compose along a pipeline."
label: "evaluation-stack-solve"
date: "2026-12-20"
---

+++ {"part": "abstract"}

The evaluation solve is the Execute tier of the [evaluation stack](#evaluation-stack): what runs every time a design point is scored. It runs the inference on $M$ test cases, scores each, and averages, so it is the outermost of the three nested loops of the [execute loop](#execute-loop). This page works a paired contrast between two design points with its interval, then the rules by which costs compose.

+++

(evaluation-stack-solve-where-it-sits)=
## Where it sits

**Each test case calls the inference solve.** Scoring one design point costs $M$ inference solves, and each of those costs $N$ model solves. More cases narrow the interval and cost linearly; the [proxy score](#evaluation-stack-proxy) is the way out.

**An average is not a verdict without its interval.** Two design points that differ by less than their intervals have not been told apart (the knowledge base's `paired_comparison`, `training_variability` and `multiple_comparisons`).

(evaluation-stack-solve-example-a-paired-contrast)=
### Example: a paired contrast between two design points

*Is design point a better than b, on the same test cases?*

:::{prf:assumption} A1 · Paired scores
:label: asm-evaluation-stack-solve-1

Both design points are scored on the same test cases, grouped into $M$ blocks of equal size; $d_m$ is the mean of the differences $s(a; i) - s(b; i)$ over the cases $i$ in block $m$. With blocks of unequal size, each $d_m$ is weighted by its block's size.
:::

:::{prf:assumption} A2 · Independent blocks
:label: asm-evaluation-stack-solve-2

The blocks are far enough apart (in time, in space) that the block differences $d_m$ are independent and identically distributed; the cases inside a block need not be.
:::

:::{prf:assumption} A3 · Enough blocks
:label: asm-evaluation-stack-solve-3

$M$ blocks are enough for the mean of the $d_m$ to be close to normal.
:::

$$
\begin{aligned} \hat{\Delta} &= \frac{1}{M} \sum_{m=1}^{M} d_m && \text{mean difference: A1} \\ \mathrm{SE}(\hat{\Delta}) &= \frac{s_d}{\sqrt{M}} && \text{its standard error: A2, A3} \end{aligned}
$$

with $s_d$ the sample standard deviation of the $M$ block differences, never of the individual cases: correlated cases inside a block carry less than one independent case each, and counting them separately shrinks the interval falsely. Pairing removes what the two design points share (a hard case is hard for both), so the interval is narrower than comparing two separate averages. A2 is the one autocorrelated fields break: tracks a day apart are not independent, so the unit of the interval is the block, not the track. The knowledge base's `residual_block_bootstrap` drops A3.

(evaluation-stack-solve-costs-compose)=
## Costs compose

**A pipeline's cost follows rules, one per criterion.** Each of the fourteen [criteria](#evaluation-stack-metric-the-criteria) carries a composition rule over two connectives: `then` (one step after another) and `for_each` (one step per item). Time adds under `then` and multiplies under `for_each`; memory takes the larger under `then`; differentiability holds only if every step has it. The evaluation solve applies the rules to give a design point its cost alongside its score.

| Criterion | under `then` | under `for_each` |
|---|---|---|
| time | sum | times the count |
| memory | maximum | times the workers run at once |
| differentiability | all | all |

(evaluation-stack-solve-the-running-examples)=
## The running examples

| Part | Sea-surface height | Methane plume |
|---|---|---|
| cases | $M$ withheld tracks, blocked by ten days | $M$ controlled releases |
| contrast | QG against a learned map, CRPS per track | two inversions, the rate's error per release |
| cost | ensemble members times assimilation windows | plumes times posterior draws |

(evaluation-stack-solve-checks)=
## Checks

**Paired, blocked, with its interval.** Every contrast reported with a standard error from blocked pairs.

**Many design points, one correction.** Comparing $K$ design points makes $K(K-1)/2$ contrasts; a correction for multiple comparisons keeps the false wins rare.

**Several seeds.** A trained design point is scored over training seeds, and the seed spread joins the interval.

(evaluation-stack-solve-where-it-meets-the-other-levels)=
## Where this level meets the others

**With the inference stack.** Each case calls the [inference solve](#inference-stack-solve), or the amortized posterior when there is one; amortizing is what makes $M$ large affordable.

**With the proxy.** The [proxy score](#evaluation-stack-proxy) stands in for this loop when it is too slow to run for every design point.
