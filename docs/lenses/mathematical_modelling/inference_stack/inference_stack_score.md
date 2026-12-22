---
title: "The score"
subtitle: "GeoStack · lens 3 · the inference stack"
short_title: "Score"
description: "The score level of the inference stack: how a candidate is judged against the data, from a Gaussian misfit through heavy tails and non-Gaussian likelihoods to scoring rules and simulators alone."
label: "inference-stack-score"
date: "2026-12-20"
---

+++ {"part": "abstract"}

The score is the second level of the [inference stack](#inference-stack): the function of a candidate and the data that says how good the candidate is. When a likelihood is trusted, the score is minus its log, plus the priors, and it is written down by the model stack's [uncertainty level](#model-stack-uncertainty). When none is trusted, a loss or a proper scoring rule takes its place. This page climbs that ladder, with the squared misfit as one labelled example, a heavy tail as another, and the CRPS as the scoring rule both the inference and the evaluation stacks can read.

+++

(inference-stack-score-where-it-sits)=
## Where it sits

**The score is minus the log of the joint, read as a function of the target.** The [uncertainty page](#model-stack-uncertainty-the-score-before-any-gaussian) writes the general score, one term per line of the model anatomy: the initial state, the transition, the likelihood and the parameters. The model stack owns those distributions; the inference stack reads them, and the score is the reading. Nothing in the general score is Gaussian; every Gaussian below is a labelled choice.

**The likelihood is where the data enter.** Of the four terms, only the likelihood $p(\vect{y}_t \mid \vect{x}_t, \gvect{\theta})$ holds the data, and its negative log is the data term of the score:

*The data term: minus the log-likelihood*

$$
\ell(\vect{x}_{1:T}, \gvect{\theta}) = -\sum_{t=1}^{T} \log p(\vect{y}_t \mid \vect{x}_t, \gvect{\theta})
$$

(inference-stack-score-example-the-squared-misfit)=
### Example: the squared misfit

*The Gaussian choice, term by term*

:::{prf:assumption} A1 · Gaussian errors
:label: asm-inference-stack-score-1

$\vect{y}_t \sim \mathcal{N}(h(\vect{x}_t), \gmat{\Sigma}_\varepsilon)$, the additive error $\vect{y}_t = h(\vect{x}_t) + \gvect{\varepsilon}_t$.
:::

:::{prf:assumption} A2 · A known covariance
:label: asm-inference-stack-score-2

$\gmat{\Sigma}_\varepsilon$ does not depend on $\vect{x}$ or $\gvect{\theta}$, so its log-determinant is a constant.
:::

$$
\ell(\vect{x}) = \underbrace{\frac{1}{2} \sum_t (\vect{y}_t - h(\vect{x}_t))^\top \gmat{\Sigma}_\varepsilon^{-1} (\vect{y}_t - h(\vect{x}_t))}_{\text{A1}} + \underbrace{\text{const}}_{\text{A2}}
$$

Drop A2 and a learned noise model enters, with the log-determinant back in the loss; drop A1 and the ladder below begins.

(inference-stack-score-the-ladder)=
## The ladder

**A diagonal Gaussian.** Each observation has its own variance and no error is shared. It is the cheapest score and the most common, and it counts every pixel as independent information.

**Correlated errors.** Errors along an altimeter track, or across a plume image, share a cause (an orbit error, a surface albedo), so $\gmat{\Sigma}_\varepsilon$ has off-diagonal terms. Ignoring them over-counts the data.

**A heavy tail.** A few retrievals are wrong for reasons the model does not know (a cloud edge, a glint). A Gaussian lets them pull the answer; a heavy-tailed likelihood lets them go.

**A non-Gaussian likelihood.** Counts, positive concentrations, detections that are only yes or no: the likelihood takes the shape of the measurement, a Poisson, a log-normal, a Bernoulli through a detection curve.

**A loss or a scoring rule.** When no likelihood is trusted, a loss $\ell$ still updates the prior, by generalised Bayes [@bissiri2016]:

*Generalised Bayes: a loss in place of a likelihood*

$$
q(\gvect{\theta}) \propto \exp(-w \ell(\gvect{\theta}; \vect{y})) p(\gvect{\theta})
$$

The weight $w$ sets how much the loss is worth against the prior; with $\ell$ minus a log-likelihood and $w = 1$, this is Bayes' rule.

**Only a simulator.** When the model can be run but its likelihood cannot be written, the score is learned from simulated pairs, which is simulation-based inference [@cranmer2020].

(inference-stack-score-example-a-heavy-tail-for-bad-retrievals)=
### Example: a heavy tail for bad retrievals

*A Student-t likelihood in place of the Gaussian*

:::{prf:assumption} A1 · Student-t errors
:label: asm-inference-stack-score-heavy-1

$\vect{y}_t \sim t_\nu(h(\vect{x}_t), \gmat{\Sigma}_\varepsilon)$ with $\nu > 0$ degrees of freedom and $D_y$ observations per time.
:::

:::{prf:assumption} A2 · A known scale and $\nu$
:label: asm-inference-stack-score-heavy-2

$\gmat{\Sigma}_\varepsilon$ and $\nu$ do not depend on the unknowns, so the normalising constant drops out.
:::

$$
\ell(\vect{x}) = \underbrace{\sum_t \frac{\nu + D_y}{2} \log [1 + \frac{1}{\nu} (\vect{y}_t - h(\vect{x}_t))^\top \gmat{\Sigma}_\varepsilon^{-1} (\vect{y}_t - h(\vect{x}_t))]}_{\text{A1}} + \underbrace{\text{const}}_{\text{A2}}
$$

A residual far outside the scale now costs its logarithm, not its square, so one bad retrieval cannot drag the answer. As $\nu \to \infty$ the score returns to the squared misfit above.

(inference-stack-score-proper-scoring-rules)=
## Proper scoring rules

**A forecast is a distribution, so it needs a score for distributions.** A scoring rule is proper when the forecast that minimises its expected value is the true distribution; it then rewards calibration and sharpness together, rather than one at the expense of the other [@gneiting2007]. The minus log-likelihood is one; the continuous ranked probability score is another, and it needs only samples of the forecast:

*The CRPS of a forecast F, from two independent draws X and X′*

$$
\mathrm{CRPS}(F, y) = \mathbb{E}_{F} |X - y| - \frac{1}{2} \mathbb{E}_{F} |X - X^{\prime}|
$$

The first term rewards a forecast near the observation; the second rewards spread, so the score is not won by a point. Its version for vectors and fields is the energy score. In the stack: `diagnostix` `crps` and `energy_score`, and the evaluation stack uses the same functions as its [metric](#evaluation-stack-metric).

(inference-stack-score-the-running-examples)=
## The running examples

| Rung | Sea-surface height | Methane plume |
|---|---|---|
| diagonal Gaussian | the tracks, each point its own variance (the 4D-Var choice) | each pixel its own retrieval error |
| correlated | errors along a track, from the orbit and the wet troposphere | a background correlated with surface albedo |
| heavy tail | flagged retrievals near the coast and the ice | artefacts over bright or dark surfaces |
| non-Gaussian | (none in common use) | detection or non-detection through a probability-of-detection curve (`plumax` `InstrumentPOD`) |
| scoring rule | the ensemble scored with `crps` and `energy_score` | the rate's predictive distribution against a controlled release |

(inference-stack-score-learnable-version)=
## Learnable version

**A learned noise model, or a learned likelihood.** The covariance can depend on the state, $\gmat{\Sigma}_\varepsilon(\vect{x}; \gvect{\phi})$, and the log-determinant then comes back into the score, so a model cannot buy a good fit by claiming large errors everywhere. Further along, a network can stand in for the whole likelihood, trained on simulated pairs. In the stack: `gaussx` `expected_log_likelihood` for a likelihood averaged over a Gaussian $q$.

(inference-stack-score-failures)=
## Failures

**Over-constrained: too tight a noise model.** Correlated errors counted as independent, or a variance too small, make the posterior overconfident and pull it towards the noise.

**Under-constrained: too loose a noise model.** A variance large enough to excuse any misfit lets the prior decide, and the data teach nothing. This level and $H_\text{UN}$ are revised together, because they are the same distribution seen from two sides.

(inference-stack-score-from-the-data-side)=
## From the data side

**In jejjohnson's game, the score is the first factor.** The game's observation model $p(\vect{y}_n \mid \vect{x}_n)$ is the likelihood, and it is written before any dependency is added. Every later move changes the prior terms of the score (the transition, the initial state, the parameters) and leaves this data term alone, which is why the likelihood can be revisited on its own, against held-out data.

(inference-stack-score-where-it-meets-the-other-levels)=
## Where this level meets the others

**With the uncertainty level.** $H_\text{UN}$ writes the likelihood and the priors; the score reads them. A change to one is a change to the other.

**With the target.** The score must be able to see what is targeted, through the marginal likelihood $p(\vect{y} \mid \gvect{\theta})$ once the other unknowns are integrated out. An unknown absent from the observation likelihood can still be learned through the latent variables it shapes (a pooled parameter is learned through the group effects that depend on it); only an unknown independent of every data-connected variable is learned from its prior alone.

**With the approximation.** The [approximation](#inference-stack-approximation) decides how much of the distribution the score defines is kept: its peak, its curvature, or all of it.
