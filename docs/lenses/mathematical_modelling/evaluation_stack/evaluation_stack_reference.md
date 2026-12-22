---
title: "The reference"
subtitle: "GeoStack · lens 3 · the evaluation stack"
short_title: "Reference"
description: "The reference level of the evaluation stack: what an answer is held against, the noise floor a noisy reference sets, triple collocation, the twin ladder and the baseline a skill score needs."
label: "evaluation-stack-reference"
date: "2026-12-20"
---

+++ {"part": "abstract"}

The reference is the third level of the [evaluation stack](#evaluation-stack): what an answer is held against. It has three parts, the kind of truth (a twin, independent data, an intervention), its error model, and the baseline a skill is measured from. A reference with error of its own sets a noise floor under every score; this page derives that floor, then shows how three independent references estimate it without a truth.

+++

(evaluation-stack-reference-where-it-sits)=
## Where it sits

**Every score compares two things.** The answer is one; the reference is the other, and it is never the truth itself. GeoBench names [four truths](#lens-geobench-truths): the referee a twin was run from, an independent model, real truth from an intervention, and the data that the inference already saw. The last one is not independent (the knowledge base's `assimilated_data_not_independent`).

**The twin ladder orders the kinds of truth.** An identical twin, a fraternal twin, a hybrid, an observed intervention and independent data are GeoBench's [twin ladder](#lens-geobench-the-inverse-crime-and-the-twin-ladder); each rung is more realistic and less exactly known.

(evaluation-stack-reference-example-the-noise-floor)=
### Example: a noisy reference sets a noise floor

*Scoring against altimetry that has errors of its own*

:::{prf:assumption} A1 · Squared error
:label: asm-evaluation-stack-reference-1

The score is the mean squared difference between the answer $\hat{x}$ and the reference $r$.
:::

:::{prf:assumption} A2 · A reference with additive error
:label: asm-evaluation-stack-reference-2

$r = x + e_r$, with $\mathbb{E} e_r = 0$ and $\mathrm{Var} e_r = \sigma_r^2$.
:::

:::{prf:assumption} A3 · Independent errors
:label: asm-evaluation-stack-reference-3

The reference's error $e_r$ is independent of the answer's error $\hat{x} - x$.
:::

$$
\mathbb{E} (\hat{x} - r)^2 = \underbrace{\mathbb{E} (\hat{x} - x)^2}_{\text{A1}} + \underbrace{\sigma_r^2}_{\text{A2, A3}}
$$

A perfect answer still scores $\sigma_r^2$, the noise floor, and two answers whose errors are both below it are hard to tell apart. A3 breaks when the reference was assimilated: its error then sits inside the answer, the cross term is negative, and the score under-states the error. Proper scores against a noisy reference need the same correction for the reference's error [@ferro2017].

(evaluation-stack-reference-example-triple-collocation)=
### Example: triple collocation

*The error of each of three references, without a truth*

:::{prf:assumption} A1 · Three collocated measurements
:label: asm-evaluation-stack-reference-tc-1

$x_i = x + e_i$ for $i = 1, 2, 3$, each on the same scale as the truth $x$, with $\mathbb{E} e_i = 0$.
:::

:::{prf:assumption} A2 · Independent errors
:label: asm-evaluation-stack-reference-tc-2

The errors are independent of one another and of $x$.
:::

$$
\sigma_1^2 = \underbrace{\mathbb{E} (x_1 - x_2)(x_1 - x_3)}_{\text{A1, A2}}
$$

Expanding the product leaves $\mathbb{E} e_1^2$, because every cross term has mean zero under A2. Stoffelen built it for winds from a buoy, a scatterometer and a model [@stoffelen1998]; for SSH, altimetry, tide gauges and a model are the three. A shared scale is A1's hidden part, and calibrating it is the usual extension.

(evaluation-stack-reference-the-baseline)=
## The baseline

**A skill is a score against a baseline.** For a score $S$ that is better when smaller, the skill of a model $m$ against a baseline is

*The skill score*

$$
\mathrm{SS}_m = 1 - \frac{S_m}{S_\text{base}}
$$

so that zero is the baseline and one is perfect. Climatology, persistence and the operational product are the usual baselines (the knowledge base's `reference_forecast`). A skill score without its baseline named has no meaning.

(evaluation-stack-reference-the-ladder)=
## The ladder

**An identical twin.** The referee is the inference's own forward model; the inverse crime, and only a check of the code.

**A fraternal twin.** Another model, at another resolution, is the referee.

**A hybrid.** Real data are assimilated into the twin.

**An intervention.** A controlled release, with a known rate.

**Independent data.** Measurements the inference never saw, with their own error.

(evaluation-stack-reference-the-running-examples)=
## The running examples

| Part | Sea-surface height | Methane plume |
|---|---|---|
| truth | withheld altimeter tracks, drifters | controlled releases |
| error model | instrument error plus `representativeness_error` | the metered rate's uncertainty |
| baseline | the operational product (DUACS) | the inversion operators use now |

(evaluation-stack-reference-learnable-version)=
## Learnable version

**A learned error model of the reference.** Estimating the reference's error from collocations (triple collocation, or more references and a factor model) turns the noise floor into a number to subtract.

(evaluation-stack-reference-failures)=
## Failures

**Scoring against data the inference saw.** The score is optimistic and the comparison is not a test.

**Ignoring the reference's error.** Differences below the noise floor get ranked as if they were real.

(evaluation-stack-reference-where-it-meets-the-other-levels)=
## Where this level meets the others

**With the model stack.** The reference's error model is an $H_\text{UN}$ choice made for the reference instead of the model, and representativeness error is shared between the two.

**With the metric.** The [metric](#evaluation-stack-metric) decides how the comparison is scored; this level decides what it is a comparison with.
