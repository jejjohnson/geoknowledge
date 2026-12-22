---
title: "The approximation"
subtitle: "GeoStack · lens 3 · the inference stack"
short_title: "Approximation"
description: "The approximation level of the inference stack: how much of the posterior is kept, from a point through Laplace, variational families and ensembles to samples, and which choices stay biased however much compute they get."
label: "inference-stack-approximation"
date: "2026-12-20"
---

+++ {"part": "abstract"}

The approximation is the third Spec level of the [inference stack](#inference-stack): which family the answer is kept in. A point keeps the peak, a Laplace Gaussian keeps the peak and its curvature, a variational family keeps the best member it holds, and samples keep the whole shape. It is a Spec level, not a solve, because unlimited compute does not change the family: a Laplace fit run forever is still a Gaussian. This page climbs that ladder, with the Laplace approximation, optimal interpolation and the Kalman filter, and the methane rate as labelled examples.

+++

(inference-stack-approximation-where-it-sits)=
## Where it sits

**The posterior is defined by the target and the score; the approximation decides how much of it we keep.** Write the posterior of the target as $p(\vect{x} \mid \vect{y})$, with $\vect{x}$ standing for every unknown the [target](#inference-stack-target) picked. The approximation replaces it with a stand-in $q$: a point $\hat{\vect{x}}$, a Gaussian at it, the best member of a family, or draws $\{\vect{x}^{(s)}\}_{s=1}^{S}$. For a family, "best" means the smallest free energy:

*The variational free energy: a divergence to the posterior, minus the evidence*

$$
F[q] = \mathrm{KL}(q \| p(\vect{x} \mid \vect{y})) - \log p(\vect{y})
$$ (eq-inference-stack-approximation-free-energy)

Minimising $F$ over $q$ in a family minimises the divergence, because the evidence does not depend on $q$. When the family holds the posterior, the minimum is the posterior itself.

**It is Spec, not Execute, by the infinite-compute test.** The [membership tests](#membership-tests) ask whether unlimited compute at use time would still change the answer. More iterations of a Laplace fit still give a Gaussian; more draws of a sampler give the posterior. So the family is a commitment, and the solve that finds its best member is a separate level.

(inference-stack-approximation-the-ladder)=
## The ladder

**A point.** The maximum a posteriori estimate, the peak of the posterior. It answers "where", and says nothing about "how sure".

**A Gaussian at the peak.** The Laplace approximation: the peak and the curvature there. It is the cheapest spread, and it inherits the peak's single mode.

**The best Gaussian, or an ensemble.** Variational inference with a Gaussian family chooses the Gaussian that minimises $F$, which need not sit at the peak; an ensemble carries a Gaussian in its members' mean and covariance.

**A flow.** A learned transport from a simple distribution keeps skewness, bounds and several modes, at the cost of training it.

**Samples.** Draws from the posterior itself. They keep the whole shape, and come as close as asked with more draws.

(inference-stack-approximation-example-the-laplace-approximation)=
### Example: the Laplace approximation

*A Gaussian at the peak, from three assumptions*

:::{prf:assumption} A1 · One mode
:label: asm-inference-stack-approx-1

The posterior $p(\vect{x} \mid \vect{y})$ has a single peak, at $\hat{\vect{x}} = \arg\min_{\vect{x}} -\log p(\vect{x} \mid \vect{y})$.
:::

:::{prf:assumption} A2 · Quadratic near it
:label: asm-inference-stack-approx-2

$-\log p(\vect{x} \mid \vect{y})$ is well described by its second-order Taylor expansion about $\hat{\vect{x}}$, where the gradient vanishes.
:::

:::{prf:assumption} A3 · Positive curvature
:label: asm-inference-stack-approx-3

The Hessian $\mat{H} = \nabla^2 [-\log p(\vect{x} \mid \vect{y})]$ at $\hat{\vect{x}}$ is positive definite.
:::

$$
q(\vect{x}) = \mathcal{N}(\underbrace{\hat{\vect{x}}}_{\text{A1}}, \underbrace{\mat{H}^{-1}}_{\text{A2, A3}})
$$

The Hessian is of the whole negative log posterior, prior included, not of the likelihood alone. In the stack: `vardax` `LaplaceCovariance`, and `GaussNewtonHessian` for its Gauss–Newton form.

(inference-stack-approximation-example-optimal-interpolation-and-the-kalman-filter)=
### Example: optimal interpolation and the Kalman filter

*Three assumptions that make the posterior Gaussian exactly, and a fourth that runs it in time*

:::{prf:assumption} A1 · A Gaussian prior
:label: asm-inference-stack-approx-oi-1

The state $\vect{x} \in \mathbb{R}^{D_x}$ has a Gaussian prior, $\vect{x} \sim \mathcal{N}(\gvect{\mu}_x, \gmat{\Sigma}_x)$, with background mean $\gvect{\mu}_x \in \mathbb{R}^{D_x}$ and background covariance $\gmat{\Sigma}_x \in \mathbb{R}^{D_x \times D_x}$, both in state space.
:::

:::{prf:assumption} A2 · A linear observation operator
:label: asm-inference-stack-approx-oi-2

$h(\vect{x}) = \mat{H} \vect{x}$, with $\mat{H} \in \mathbb{R}^{D_y \times D_x}$.
:::

:::{prf:assumption} A3 · A Gaussian likelihood
:label: asm-inference-stack-approx-oi-3

The observations $\vect{y} \in \mathbb{R}^{D_y}$ satisfy $\vect{y} \sim \mathcal{N}(\mat{H} \vect{x}, \gmat{\Sigma}_\varepsilon)$, with observation-error covariance $\gmat{\Sigma}_\varepsilon \in \mathbb{R}^{D_y \times D_y}$, in observation space.
:::

$$
\begin{aligned} \vect{x} \mid \vect{y} &\sim \mathcal{N}(\gvect{\mu}_{x \mid y}, \gmat{\Sigma}_{x \mid y}) && \text{posterior} \\ \gvect{\mu}_{x \mid y} &= \gvect{\mu}_x + \mat{G} (\vect{y} - \mat{H} \gvect{\mu}_x) && \text{its mean} \\ \gmat{\Sigma}_{x \mid y} &= (\mat{I} - \mat{G} \mat{H}) \gmat{\Sigma}_x && \text{its covariance} \\ \mat{G} &= \gmat{\Sigma}_x \mat{H}^\top (\mat{H} \gmat{\Sigma}_x \mat{H}^\top + \gmat{\Sigma}_\varepsilon)^{-1} && \text{gain} \end{aligned}
$$

Here $\mat{G} \in \mathbb{R}^{D_x \times D_y}$ is the gain, which maps an innovation in observation space to a correction in state space; $\gvect{\mu}_{x \mid y} \in \mathbb{R}^{D_x}$ is the analysis (posterior) mean and $\gmat{\Sigma}_{x \mid y} \in \mathbb{R}^{D_x \times D_x}$ the analysis covariance. Under A1 to A3 the posterior is Gaussian exactly, so the approximation level is empty: this is optimal interpolation (`vardax` `OptimalInterpolation`). Add one more assumption and it runs in time:

:::{prf:assumption} A4 · A linear, Gaussian, Markov transition
:label: asm-inference-stack-approx-oi-4

$\vect{x}_t \sim \mathcal{N}(\mat{F} \vect{x}_{t-1}, \gmat{\Sigma}_\eta)$, with the linear model $\mat{F} \in \mathbb{R}^{D_x \times D_x}$ and the model-error covariance $\gmat{\Sigma}_\eta \in \mathbb{R}^{D_x \times D_x}$.
:::

Then the forecast of the last analysis, $\mathcal{N}(\mat{F} \gvect{\mu}_{x \mid y}, \mat{F} \gmat{\Sigma}_{x \mid y} \mat{F}^\top + \gmat{\Sigma}_\eta)$, is Gaussian and is the next step's A1, and repeating the update step by step is the Kalman filter (`gaussx_infer` `kalman_filter`). Drop A2 and the analysis is no longer Gaussian; drop A4 and the forecast is not. That is where the EnKF, 4D-Var and the rungs above begin.

(inference-stack-approximation-example-the-methane-rate)=
### Example: the methane rate in one solve

*The emission rate in one solve*

:::{prf:assumption} A1 · The footprint is fixed
:label: asm-inference-stack-approx-methane-1

The plume shape $\vect{g} \in \mathbb{R}^{D_y}$ is known (wind, stability and source location given), so the observation is linear in $Q$.
:::

:::{prf:assumption} A2 · A Gaussian prior on the rate
:label: asm-inference-stack-approx-methane-2

$Q \sim \mathcal{N}(\mu_Q, \tau_Q^2)$.
:::

:::{prf:assumption} A3 · A Gaussian likelihood
:label: asm-inference-stack-approx-methane-3

$\vect{y} \sim \mathcal{N}(Q \vect{g}, \gmat{\Sigma}_\varepsilon)$, with $\gmat{\Sigma}_\varepsilon \in \mathbb{R}^{D_y \times D_y}$.
:::

$$
\begin{aligned} Q \mid \vect{y} &\sim \mathcal{N}(m, s^2) && \text{posterior} \\ \frac{1}{s^2} &= \underbrace{\frac{1}{\tau_Q^2}}_{\text{A2}} + \underbrace{\vect{g}^\top \gmat{\Sigma}_\varepsilon^{-1} \vect{g}}_{\text{A1, A3}} && \text{its precision: prior, then data} \\ m &= s^2 (\underbrace{\frac{\mu_Q}{\tau_Q^2}}_{\text{A2}} + \underbrace{\vect{g}^\top \gmat{\Sigma}_\varepsilon^{-1} \vect{y}}_{\text{A1, A3}}) && \text{its mean: prior, then data} \end{aligned}
$$

Drop A1, and the wind or the source location joins the target: $\vect{g}$ depends on the unknowns, wall ① is crossed and the methods above it are needed. Drop A2 or A3 and the posterior is no longer Gaussian, though with $Q$ the only unknown it is still one-dimensional and cheap. Note that `FootprintEmulator` replaces the model solve, not the inference one; it keeps A1 and is still followed by an inversion.

(inference-stack-approximation-biased-in-the-limit-or-not)=
## Biased in the limit, or not

**The knowledge base judges every method on one question: does it stay biased however much compute it is given?** Its [`approximation`](https://github.com/jejjohnson/geoknowledge/blob/main/kb/core/criteria.yaml) criterion scores 1 for a point, a Laplace or a variational $q$, which optimise over a family that need not hold the posterior, and 0 for samplers, which come as close as asked with more draws. A request that needs an answer exact in the limit budgets 0, which rules out the first rungs before any cost is compared. The exact rung is the exception that costs nothing: where the posterior is in the family, as in optimal interpolation, the approximation is empty.

(inference-stack-approximation-the-running-examples)=
## The running examples

| Rung | Sea-surface height | Methane plume |
|---|---|---|
| a point | the 4D-Var analysis | the best-fit rate |
| a Gaussian at the peak | `LaplaceCovariance`, `GaussNewtonHessian` at the analysis | a Laplace fit on $\log Q$, which keeps $Q > 0$ |
| best Gaussian or ensemble | an ensemble of analyses (`EnsembleCovariance`) | Gaussian VI on $\log Q$ |
| a flow | a learned map over eddy positions | a skewed rate when the plume is faint |
| samples | (rare at ocean scale) | NUTS (`infer_emission_rate`) |
| exact | optimal interpolation (`OptimalInterpolation`), the maps behind the operational products | the closed form above, when the footprint is fixed |

(inference-stack-approximation-learnable-version)=
## Learnable version

**Richer families, and ensembles of them.** A flow is a learned family; an ensemble of variational fits from different starts covers several modes at once. In the stack: `pyrox` `MeanFieldGuide`, `FullRankGuide` and `EnsembleVI`.

(inference-stack-approximation-failures)=
## Failures

**Over-constrained: too narrow a family.** A Laplace or mean-field $q$ is too narrow when the posterior has two modes or a long tail; an eddy that could sit in two places becomes one eddy, sure of itself.

**Under-constrained: a family the data cannot fill.** A flow with more freedom than the data and the prior constrain, or a sampler that has not mixed, looks wider or narrower at random. Calibration against cost is the front, and simulation-based calibration (`vardax` `simulation_based_calibration`) is the check [@talts2018sbc].

(inference-stack-approximation-from-the-data-side)=
## From the data side

**In jejjohnson's game, the approximation is how much of the latent's posterior is carried forward.** A filter that keeps only a mean and a covariance at each step is the Gaussian rung; a particle filter keeps samples. The game's dynamics move is exact only where the next step's prior stays in the family, which is the fourth assumption of the Kalman filter above.

(inference-stack-approximation-where-it-meets-the-other-levels)=
## Where this level meets the others

**With the score.** The approximation keeps some of what the [score](#inference-stack-score) defines. A Laplace fit reads only its value, gradient and curvature at one point.

**With the solve.** The [inference solve](#inference-stack-solve) finds the best member of the family. 4D-Var and the EnKF share a Gaussian score but not the family (a point and a Laplace Gaussian against a Gaussian through a linear update); 4D-Var and NUTS can share the score and the gradients and differ in the family.
