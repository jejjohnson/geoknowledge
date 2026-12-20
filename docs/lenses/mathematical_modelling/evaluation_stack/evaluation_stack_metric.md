---
title: "The metric"
subtitle: "GeoStack · lens 3 · the evaluation stack"
short_title: "Metric"
description: "The metric level of the evaluation stack: what counts as wrong, from RMSE to proper scoring rules, calibration and the information a forecast gains, and the fourteen criteria every design point is scored on."
label: "evaluation-stack-metric"
date: "2026-12-20"
---

+++ {"part": "abstract"}

The metric is the fourth level of the [evaluation stack](#evaluation-stack): what counts as wrong, and by how much. It ranges from a squared error on a point answer to proper scoring rules on a distribution, calibration, and the information a forecast gains. This page works the size of a Gaussian update, split into its shift and its change of width, then the log-score gain that says whether the update helped, and lists the fourteen criteria the knowledge base scores every design point on.

+++

(evaluation-stack-metric-where-it-sits)=
## Where it sits

**The metric scores one case.** It is the per-case score $s$ that the [condition](#evaluation-stack-condition) averages. For a point answer it is a distance; for a distribution it is a scoring rule, proper when the true distribution scores best in expectation [@gneiting2007].

**It can be the inference's score, or not.** The [score](#inference-stack-score) the inference trains on and the metric it is judged by are separate choices. When they are the same (CRPS for both), the evaluation tests generalisation; when they differ, it also tests whether the training score was the right one.

(evaluation-stack-metric-the-families)=
## The families

**Distances.** RMSE and normalised RMSE (`diagnostix` `nrmse_score`), on point answers.

**By scale.** Spectra and coherence (`psd_score`, `SpectralFlux`, `Coherence`), which read where in wavenumber the error sits.

**Proper scores.** CRPS and the energy score (`crps`, `energy_score`), which score a distribution and reward sharpness subject to calibration.

**Calibration.** Coverage, rank histograms and spread against skill (`coverage`, `rank_histogram`, `calibration_ranks`, `spread_skill`).

**Information.** How far a forecast moved from the baseline, and whether the move brought it closer to the truth. These are GeoBench's [score families](#lens-geobench-scores), less the information family, which this page adds.

(evaluation-stack-metric-example-information-gained)=
### Example: the size of a Gaussian update

*How far a forecast moved from its baseline, split into its shift and its change of width*

:::{prf:assumption} A1 · Update size as a divergence
:label: asm-evaluation-stack-metric-1

How far a forecast $a$ moved from a baseline $b$ (a prior, climatology) is the divergence $\mathrm{KL}(a \| b)$.
:::

:::{prf:assumption} A2 · Gaussian forecast and baseline (a choice)
:label: asm-evaluation-stack-metric-2

$a = \mathcal{N}(\mu_a, \sigma_a^2)$ and $b = \mathcal{N}(\mu_b, \sigma_b^2)$, for one scalar unknown.
:::

$$
\mathrm{KL}(a \| b) = \underbrace{\frac{(\mu_a - \mu_b)^2}{2 \sigma_b^2}}_{\text{shift: A1, A2}} + \underbrace{\frac{1}{2} \left( \frac{\sigma_a^2}{\sigma_b^2} - 1 - \log \frac{\sigma_a^2}{\sigma_b^2} \right)}_{\text{width: A1, A2}}
$$

The first term is the move of the centre; the second is the change of width, and it is positive for narrowing and widening alike. Gupta's three outcomes are read from the two terms: uncertainty reduced (the width term, with $\sigma_a < \sigma_b$), increased ($\sigma_a > \sigma_b$), or shifted (the shift term). A2 is a labelled choice: without it the divergence still exists, and the split holds only for the location and scale family.

**The divergence measures the update, not the skill.** It never sees the truth: with the baseline and the truth both $\mathcal{N}(0, 1)$, a forecast $\mathcal{N}(10, 1)$ has $\mathrm{KL}(a \| b) = 50$ and is far worse than the baseline. Whether the update helped is a score against the truth $x$, and the information-theoretic one is the log-score gain,

*The log-score gain against the truth*

$$
G(a, b) = \mathbb{E}_{x} \log a(x) - \mathbb{E}_{x} \log b(x)
$$

positive only when $a$ puts more density on what happened than $b$ does. The log score is proper [@gneiting2007], so $G$ is the information family's skill score, and the divergence is its diagnostic: a large move with a negative gain is an update that went the wrong way.

(evaluation-stack-metric-the-criteria)=
## The fourteen criteria

**Every design point is scored on more than accuracy.** The knowledge base's `kb/core/criteria.yaml` lists fourteen criteria, each with a unit, a budget and a rule for how it composes along a pipeline. The [evaluation solve](#evaluation-stack-solve) uses those rules.

| Group | Criteria |
|---|---|
| resources | time, memory, storage, io, latency, human effort |
| quality | accuracy, stability, robustness, sensitivity |
| guarantees | reproducibility, differentiability, splittability, approximation |

(evaluation-stack-metric-the-ladder)=
## The ladder

**RMSE.** A point distance, blind to the distribution.

**A skill score.** RMSE against the [reference's baseline](#evaluation-stack-reference-the-baseline).

**A score by scale.** The effective resolution of a map [@ballarotta2019].

**A proper scoring rule.** CRPS, the energy score.

**Calibration.** Coverage and rank histograms, which a sharp wrong forecast fails.

**Information gained.** The log-score gain against the baseline, with the divergence beside it to say how large the update was.

(evaluation-stack-metric-the-running-examples)=
## The running examples

| Rung | Sea-surface height | Methane plume |
|---|---|---|
| distance | RMSE at withheld tracks | the rate's relative error |
| by scale | the effective resolution from `psd_score` | the plume's extent against its mask |
| proper | CRPS of the ensemble at each track | CRPS of the posterior on $Q$ |
| calibration | coverage of the ensemble spread | coverage of the rate's interval on controlled releases |
| information | log-score gain of the posterior map over climatology at withheld tracks, with its KL from climatology | log-score gain of the rate's posterior over its prior on controlled releases, with its KL from the prior |

(evaluation-stack-metric-failures)=
## Failures

**A score that is not proper.** It rewards hedging or over-confidence, and the ranking it gives follows the wrong design point.

**Accuracy alone.** A design point that wins on accuracy and costs a hundred times as much has not been compared.

(evaluation-stack-metric-where-it-meets-the-other-levels)=
## Where this level meets the others

**With the inference stack.** The score and the metric meet here: the same proper score can train and judge.

**With attribution.** The information family is what the [attribution](#evaluation-stack-attribution) level splits by model level.
