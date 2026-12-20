---
title: "The inference stack"
subtitle: "GeoStack · lens 3 · the inference stack"
short_title: "The inference stack"
description: "How the data inform the unknowns: the target, the score and the approximation as Spec, the inference solve as Execute, the amortized posterior as Replace, with a zoom at every level."
label: "inference-stack"
date: "2026-12-20"
---

+++ {"part": "abstract"}

The inference stack is the second of the [four stacks](#three-stacks): how the data inform the unknowns of the [model stack](#model-stack). Its **Spec** tier has three levels, the target (what is inferred), the score (how a candidate is judged) and the approximation (what shape of posterior is kept). Its **Execute** tier is the inference solve, and its **Replace** tier is the amortized posterior, learned once to stand in for the solve. Each level gets a zoom and the same two running examples, sea-surface height and a methane plume; this page stays in words, and the level pages carry the equations.

+++

(inference-stack-a-zoom-at-every-level)=
## A zoom at every level

Each level opens up the same way as in the model stack. It has a **ladder** from the weakest commitment to the strongest. It has a **learnable version**. It has a **front**, now calibration against cost rather than error against cost, because what an inference method gets right or wrong is the spread as much as the centre. And it fails in Gupta's two ways: over-constrained gives a posterior that is too narrow and in the wrong place, under-constrained gives one so wide the data taught us nothing.

:::{figure}
:label: fig-model-stack-inference-zoom
:no-subfigures:

```{image} ../../../images/lens_model_stack/inference_zoom-light.svg
:class: gs-only-light
:alt: The inference stack with a zoom at every level. Target: the initial state, then parameters, then fields in space and time, then model error, then a whole level of the model stack. Score: a Gaussian misfit, correlated noise, a heavy tail, a non-Gaussian likelihood, then a scoring rule or a simulator only. Approximation: a point, Laplace, Gaussian VI or an ensemble, a flow, then samples. Inference solve: a closed-form solve, gradient descent with an adjoint, derivative-free ensembles, gradient samplers, then learned descent. Replace: the amortized posterior.
```

```{image} ../../../images/lens_model_stack/inference_zoom-dark.svg
:class: gs-only-dark
:alt: The inference stack with a zoom at every level. Target: the initial state, then parameters, then fields in space and time, then model error, then a whole level of the model stack. Score: a Gaussian misfit, correlated noise, a heavy tail, a non-Gaussian likelihood, then a scoring rule or a simulator only. Approximation: a point, Laplace, Gaussian VI or an ensemble, a flow, then samples. Inference solve: a closed-form solve, gradient descent with an adjoint, derivative-free ensembles, gradient samplers, then learned descent. Replace: the amortized posterior.
```

The inference stack with a zoom at every level, drawn generically. Each ladder runs from the weakest commitment (the least of the posterior kept, the least computed) to the strongest; each level has a learnable version, and the last tier replaces the solve outright. Each level is chosen given the ones above it, and each zoom has its own front of calibration against cost.
:::

The order runs from what to how. The target is the most global choice, because it decides what the question is; the solve is the most local, because it only decides how fast we get the answer the levels above have already defined. The same rule as Gupta's holds: each level is chosen given the ones above it.

(inference-stack-what-this-stack-adds)=
## What this stack adds

**Methods with the same name differ at one level and agree at the other.** Reading the familiar methods through the two levels shows it. The rows are methods; the second and third columns are where each sits.

| Method | Approximation | Inference solve | In the stack |
|---|---|---|---|
| Kalman filter, optimal interpolation | the exact Gaussian | one linear solve | `gaussx` `kalman_filter`, `vardax` `OptimalInterpolation` |
| 4D-Var | a point, then a Gaussian at it (Laplace) | descent with the adjoint | `vardax` `StrongFourDVar`, `IncrementalFourDVar`, `LaplaceCovariance` |
| Ensemble Kalman filter | a Gaussian | an ensemble, no adjoint | `filterax`, `gaussx` `ensemble_kalman_gain` |
| Variational inference | the best member of a family | stochastic gradients of the free energy | `pyrox` `MeanFieldGuide`, `FullRankGuide`, `EnsembleVI` |
| MCMC | samples | a gradient sampler (NUTS) | `plumax` `infer_emission_rate` |
| 4DVarNet | a point | a few steps of learned descent | `vardax` `FourDVarNet2D`, `GradModulator` |
| Amortized posterior | a family, as in VI | replaced: one pass | `vardax` `AmortizedPosterior` |

4D-Var and the EnKF share a Gaussian score and differ at every other level, the target included (a window against a filter); 4D-Var and NUTS can share the score and the adjoint gradient and differ in the approximation and the solve. 4DVarNet's parts land in three places, its learned prior in the score, its learned descent in Replace and its answer a point, as the [membership tests](#membership-tests-4dvarnet) show.

(inference-stack-the-running-examples-level-by-level)=
## The running examples, level by level

The same two applications on every page. The rows are this stack's levels; the columns are what the stack does today and a richer choice; the last column is the question the level's page asks.

(inference-stack-example-sea-surface-height)=
### Example: sea-surface height

*4D-Var on quasi-geostrophy, and its replacements*

| Level | Today | Richer | Zoom question |
|---|---|---|---|
| target | the initial state $\vect{x}_0$ of the window | + the model error in time (weak constraint, `WeakFourDVar`); + the eddy closure's $\gvect{\theta}$, learned through the cycle (bilevel) | which errors do we let the initial state take the blame for? |
| score | a Gaussian likelihood of the tracks and a Gaussian background, the choice 4D-Var makes | errors correlated along a track; a heavy tail for bad retrievals; the ensemble scored with `diagnostix` `crps` and `energy_score` | is the observation error really diagonal? |
| approximation | a Gaussian posterior at the analysis (`LaplaceCovariance`, `GaussNewtonHessian`) | an ensemble of analyses (`EnsembleCovariance`); samples | is one Gaussian enough when an eddy could sit in two places? |
| solve | 4D-Var with the adjoint of QG (`IncrementalFourDVar`) | an ensemble Kalman smoother (`filterax`), no adjoint | write the adjoint, or pay for the ensemble? |
| replace | 4DVarNet: a learned prior and a learned descent (`FourDVarNet2D`) | a full amortized posterior from tracks to a distribution over maps (`AmortizedPosterior`) | a few learned steps, or one pass? |

**The model it inverts is the eddy closure's model anatomy** on the [process-law page](#model-stack-process-law): strong constraint makes the transition deterministic and leaves the initial state as the only unknown; weak constraint gives each step a spread and makes every state an unknown. The score is minus the log of the likelihood of the tracks, of the transition and of the prior on the initial state, the background term; 4D-Var is the case where all three are Gaussian (the [uncertainty page](#model-stack-uncertainty) writes it out).

**Strong-constraint 4D-Var over-constrains at the target.** Any error in QG has to be explained by $\vect{x}_0$, so the analysis is pulled off the tracks and its Laplace spread is too narrow. A diagonal observation error over-constrains at the score in the same way, by counting correlated errors as independent information.

(inference-stack-example-a-methane-plume)=
### Example: a methane plume

*The emission rate from one scene, and its replacements*

| Level | Today | Richer | Zoom question |
|---|---|---|---|
| target | a constant emission rate $Q$ (`infer_emission_rate`) | $Q(t)$ (`infer_emission_timeseries`); the source location and the wind; dispersion parameters shared across plumes, pooled as in jejjohnson's game | is the wind given, or inferred with $Q$? |
| score | a Gaussian likelihood centred on $Q \vect{g}$, the simplest choice | retrieval errors that grow over dark or bright surfaces; a background correlated with albedo; a heavy tail for artefacts | which pixels does the score trust? |
| approximation | samples (NUTS) | or cheaper: the exact Gaussian when $Q$ is the only unknown; a Laplace fit on $\log Q$ | does $Q > 0$ matter for this plume? |
| solve | NUTS with gradients through the puff model | one weighted least-squares solve when $\vect{g}$ is fixed | how many puff runs does one estimate need? |
| replace | none in the stack yet | a network from an image to $Q$, as the scientific ML lens names it | trained on which simulated plumes? |

**The model it inverts is the plume's model anatomy,** made steady and solved in closed form on the [process-law page](#model-stack-process-law): $Q$ is a parameter of the source part, the wind is forcing, and the score is the observation line, a likelihood centred on $Q \vect{g}$. Targeting the wind turns forcing into an unknown; targeting $Q(t)$ makes the source time-dependent and brings the tendency back, through the puffs.

**The methane example shows the exact rung is real.** With the footprint fixed, a Gaussian prior and a Gaussian likelihood, the posterior of the emission rate is closed form; the [approximation page](#inference-stack-approximation-example-the-methane-rate) writes it out, assumption by assumption.

(inference-stack-spec-the-levels)=
## Spec: the levels

*Each level page carries the equations for its own level; this page stays in words.*

(inference-stack-itarget-what-the-data-must-inform)=
### $I_\text{target}$: what the data must inform

**Question.** Which unknowns, and at which level of the model stack, does the data decide?

**Its piece.** What stays to the left of the bar: the states and parameters of the model anatomy that we refuse to fix, from the initial state to a whole level of the model stack, ranked by its evidence.

**Ladder.** The state, then shared parameters, then parameters that vary in space and time, then model error, then a level of the model stack (Gupta's [outer loop](#outer-loop) and its [four inferences](#lens-mathematical-modelling-revise)).

**Front and failures.** Too few unknowns blames every error on the ones left (over-constrained); too many lets the data trade one against another (under-constrained, not identifiable).

**Level page.** [The target](#inference-stack-target) opens this level: the target read off the joint, how strong constraint shrinks it, and the averaging kernel and the evidence as the tests of what the data can separate.

(inference-stack-iscore-likelihood-loss-and-scoring-rule)=
### $I_\text{score}$: likelihood, loss and scoring rule

**Question.** How is a candidate judged against the data?

**Its piece.** Minus the log of the likelihood and the priors that $H_\text{UN}$ writes down; when no likelihood is trusted, a loss or a proper scoring rule.

**Ladder.** A diagonal Gaussian, correlated errors, a heavy tail, a non-Gaussian likelihood, then a scoring rule, then only a simulator.

**Front and failures.** Too tight a noise model is overconfident; too loose, and the data are ignored. This level and $H_\text{UN}$ are revised together.

**Level page.** [The score](#inference-stack-score) opens this level: the squared misfit and a heavy tail as labelled examples, generalised Bayes, and the CRPS.

(inference-stack-iapprox-what-shape-of-posterior-we-keep)=
### $I_\text{approx}$: what shape of posterior we keep

**Question.** How much of the posterior do we need: its peak, its spread, its shape?

**Its piece.** The stand-in $q$: a point, a Gaussian at it, the best member of a family, or samples.

**Ladder.** Point, Laplace, Gaussian VI or an ensemble, a flow, samples: the lens's [approximate](#lens-scientific-ml-step-approximate) families in order of how much shape they keep.

**Front and failures.** Calibration against cost. A Laplace or mean-field $q$ is too narrow when the posterior has two modes or a long tail.

**Level page.** [The approximation](#inference-stack-approximation) opens this level: the Laplace approximation, optimal interpolation and the Kalman filter, the methane rate in one solve, and which families stay biased in the limit.

(inference-stack-execute-the-inference-solve)=
## Execute: the inference solve

(inference-stack-the-inference-solve-optimise-or-sample)=
### The inference solve: optimise or sample

**Question.** How is the score driven down, or the posterior drawn from?

**Its piece.** The iteration: closed form, descent with the adjoint, derivative-free ensembles, or a gradient sampler. It runs the model solve every iteration.

**Front and failures.** Accuracy reached per model run. A wrong adjoint, or a solve stopped before it converged, both look like a wrong model.

**Level page.** [The inference solve](#inference-stack-solve) opens this level: the adjoint gradient and the ensemble gain as labelled examples, the checks, and learned descent.

(inference-stack-replace-the-amortized-posterior)=
## Replace: the amortized posterior

(inference-stack-the-amortized-posterior)=
### The amortized posterior

**Question.** Can the solve be learned once and then skipped?

**Its piece.** A map from data to a posterior, $q(\vect{x} \mid \vect{y}; \gvect{\nu})$, trained over simulated pairs.

**Front and failures.** Calibration against the inference it replaced, per unit cost. It fails outside the simulations it was trained on, and it inherits every Spec choice of both stacks, wrong ones included.

**Level page.** [The amortized posterior](#inference-stack-amortized) opens this level: training on simulated pairs, the ladder from a warm start to a conditional flow, and simulation-based calibration.
