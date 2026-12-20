---
title: "The metric"
subtitle: "GeoStack · lens 3 · the evaluation stack"
short_title: "Metric"
description: "The metric level of the evaluation stack: what counts as wrong, from RMSE to proper scoring rules, calibration and the information a forecast gains, and the twelve criteria every design point is scored on."
label: "evaluation-stack-metric"
date: "2026-12-20"
---

+++ {"part": "abstract"}

The metric is the fourth level of the [evaluation stack](#evaluation-stack): what counts as wrong, and by how much. It ranges from a squared error on a point answer to proper scoring rules on a distribution, calibration, and the information a forecast gains. This page works the information gained by one Gaussian unknown, split into its shift and its change of width, and lists the twelve criteria the knowledge base scores every design point on.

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

**Information.** How much a forecast tells about the truth, beyond the baseline. These are GeoBench's [score families](#lens-geobench-scores), less the information family, which this page adds.

(evaluation-stack-metric-example-information-gained)=
### Example: the information a Gaussian forecast gains

*One unknown, split into its shift and its change of width*

:::{prf:assumption} A1 · Information as a divergence
:label: asm-evaluation-stack-metric-1

The information a forecast $a$ carries relative to a baseline $b$ is the divergence $\mathrm{KL}(a \| b)$.
:::

:::{prf:assumption} A2 · Gaussian forecast and baseline (a choice)
:label: asm-evaluation-stack-metric-2

$a = \mathcal{N}(\mu_a, \sigma_a^2)$ and $b = \mathcal{N}(\mu_b, \sigma_b^2)$, for one scalar unknown.
:::

$$
\mathrm{KL}(a \| b) = \underbrace{\frac{(\mu_a - \mu_b)^2}{2 \sigma_b^2}}_{\text{shift: A1, A2}} + \underbrace{\frac{1}{2} \left( \frac{\sigma_a^2}{\sigma_b^2} - 1 - \log \frac{\sigma_a^2}{\sigma_b^2} \right)}_{\text{width: A1, A2}}
$$

The first term is information that moved the answer; the second is information that sharpened it. Gupta's reading names three outcomes: information reduced (the forecast is sharper and right), increased (sharper and wrong, so it scores worse than the baseline against the truth), or shifted (the centre moved). A2 is a labelled choice: without it the divergence still exists, and the split holds only for the location and scale family.

(evaluation-stack-metric-the-twelve-criteria)=
## The twelve criteria

**Every design point is scored on more than accuracy.** The knowledge base's `kb/core/criteria.yaml` lists twelve criteria, each with a unit, a budget and a rule for how it composes along a pipeline. The [evaluation solve](#evaluation-stack-solve) uses those rules.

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

**Information gained.** The divergence above, against the baseline.

(evaluation-stack-metric-the-running-examples)=
## The running examples

| Rung | Sea-surface height | Methane plume |
|---|---|---|
| distance | RMSE at withheld tracks | the rate's relative error |
| by scale | the effective resolution from `psd_score` | the plume's extent against its mask |
| proper | CRPS of the ensemble at each track | CRPS of the posterior on $Q$ |
| calibration | coverage of the ensemble spread | coverage of the rate's interval on controlled releases |
| information | KL of the posterior map against climatology | KL of the rate's posterior against its prior |

(evaluation-stack-metric-failures)=
## Failures

**A score that is not proper.** It rewards hedging or over-confidence, and the ranking it gives follows the wrong design point.

**Accuracy alone.** A design point that wins on accuracy and costs a hundred times as much has not been compared.

(evaluation-stack-metric-where-it-meets-the-other-levels)=
## Where this level meets the others

**With the inference stack.** The score and the metric meet here: the same proper score can train and judge.

**With attribution.** The information family is what the [attribution](#evaluation-stack-attribution) level splits by model level.
