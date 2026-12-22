---
title: "The inference solve"
subtitle: "GeoStack · lens 3 · the inference stack"
short_title: "The inference solve"
description: "The Execute tier of the inference stack: how the score is driven down or the posterior drawn from, by closed form, adjoint descent, ensembles or gradient samplers, and how to check that it converged."
label: "inference-stack-solve"
date: "2026-12-20"
---

+++ {"part": "abstract"}

The inference solve is the Execute tier of the [inference stack](#inference-stack): the iteration that finds the member of the [approximation](#inference-stack-approximation)'s family that the [score](#inference-stack-score) prefers, or draws from the posterior. It is not a hypothesis. Given unlimited compute it converges to the answer the levels above have already defined, so it is judged against that answer, not against the data. Every iteration runs the model solve, which is why this tier is the inner loop of the [execute loop](#execute-loop).

+++

(inference-stack-solve-where-it-sits)=
## Where it sits

**The solve computes; the levels above define.** The target, the score and the approximation together define one answer: the peak, the best Gaussian, or the posterior. The solve is how we reach it. Run it longer, with more members or more draws, and it comes closer; that is the [membership tests'](#membership-tests) mark of Execute.

**Every iteration runs the model.** A gradient method runs the model solve forward and its adjoint backward; an ensemble runs it once per member; a sampler runs it, with its gradient, once per proposal. The [execute loop](#execute-loop) counts the cost.

(inference-stack-solve-the-ladder)=
## The ladder

**Closed form.** When the posterior is in the family, one linear solve gives it: optimal interpolation, the Kalman filter, the methane rate with a fixed footprint ([examples on the approximation page](#inference-stack-approximation-example-optimal-interpolation-and-the-kalman-filter)).

**Descent with the adjoint.** Gauss–Newton or quasi-Newton steps on the score, with the gradient from one backward run. This is 4D-Var.

**Derivative-free ensembles.** An ensemble estimates the gain from its members' covariances, with no adjoint. This is the ensemble Kalman filter and smoother.

**Gradient samplers.** Hamiltonian moves with the gradient of the score, tuned by NUTS, draw from the posterior.

(inference-stack-solve-example-the-gradient-from-one-backward-run)=
### Example: the gradient from one backward run

*The adjoint of the squared misfit, under four assumptions*

:::{prf:assumption} A1 · The squared misfit
:label: asm-inference-stack-solve-1

The score's data term is the Gaussian one of the [score page](#inference-stack-score-example-the-squared-misfit), with a known $\gmat{\Sigma}_\varepsilon$.
:::

:::{prf:assumption} A2 · A deterministic, Markov transition
:label: asm-inference-stack-solve-2

$\vect{x}_{t+1} = \mathcal{M}_t(\vect{x}_t)$, with tangent linear model $\mat{F}_t = \partial \mathcal{M}_t / \partial \vect{x}_t$.
:::

:::{prf:assumption} A3 · A differentiable observation operator
:label: asm-inference-stack-solve-3

$h$ has Jacobian $\mat{H}_t = \partial h / \partial \vect{x}_t$ at each time.
:::

:::{prf:assumption} A4 · The initial state is the target
:label: asm-inference-stack-solve-4

The score is minimised over $\vect{x}_0$ alone (strong constraint); its background term adds its own gradient at the end.
:::

$$
\begin{aligned} \gvect{\lambda}_{T+1} &= \vect{0} && \text{start, at the end of the window: A2} \\ \gvect{\lambda}_t &= \mat{F}_t^\top \gvect{\lambda}_{t+1} + \mat{H}_t^\top \gmat{\Sigma}_\varepsilon^{-1} (h(\vect{x}_t) - \vect{y}_t) && \text{one step back: A1, A2, A3} \\ \nabla_{\vect{x}_0} \ell &= \gvect{\lambda}_0 && \text{gradient: A4} \end{aligned}
$$

The adjoint $\gvect{\lambda}_t$ runs backward from the end of the window, one step of $\mat{F}_t^\top$ per step of the model, so the whole gradient costs one backward run, about as much as the forward one. Here the misfit at time 0 is counted when there are data then; otherwise its term is zero. Drop A2 and the weak-constraint gradient adds a term per step for the model error; drop A3 and the adjoint cannot be written, which is where the ensembles come in.

(inference-stack-solve-example-the-ensemble-gain)=
### Example: the ensemble gain

*The Kalman update with covariances estimated from members*

:::{prf:assumption} A1 · A Gaussian update
:label: asm-inference-stack-solve-ens-1

The analysis is the linear Kalman update of the [approximation page](#inference-stack-approximation-example-optimal-interpolation-and-the-kalman-filter), applied to the forecast ensemble.
:::

:::{prf:assumption} A2 · Covariances from members
:label: asm-inference-stack-solve-ens-2

$\gmat{\Sigma}_{xy}$ and $\gmat{\Sigma}_{yy}$ are the sample covariances of the members' states and predicted observations.
:::

$$
\begin{aligned} \mat{G} &= \gmat{\Sigma}_{xy} (\gmat{\Sigma}_{yy} + \gmat{\Sigma}_\varepsilon)^{-1} && \text{gain: A2} \\ \vect{x}^{(e)}_{t \mid t} &= \vect{x}^{(e)}_{t \mid t-1} + \mat{G} (\vect{y} + \gvect{\varepsilon}^{(e)} - h(\vect{x}^{(e)}_{t \mid t-1})) && \text{update of member } e \text{: A1} \end{aligned}
$$

No adjoint and no tangent linear model: $h$ is only evaluated. The perturbed observations $\gvect{\varepsilon}^{(e)} \sim \mathcal{N}(\vect{0}, \gmat{\Sigma}_\varepsilon)$ keep the analysis spread right in the stochastic form. With few members, A2 is noisy; localisation and inflation repair it, and the [membership tests](#membership-tests-enkf-4d-var-and-nuts) sort which of those is Execute and which is model error in disguise. In the stack: `gaussx` `ensemble_kalman_gain`, and `filterax` for the filters and smoothers.

(inference-stack-solve-carrying-a-spread)=
### Example: carrying a spread through the model

*Four ways to propagate an error, from the cheapest to the most complete*

A filter, a smoother or a forecast has to move a distribution through the model, and not only a state. The [uncertainty page](#model-stack-uncertainty-propagation) writes this for any distribution, as an integral that we can rarely compute, and for the covariance of a small error, $\gmat{\Sigma}_{t+1} = \mat{F}_t \gmat{\Sigma}_t \mat{F}_t^\top + \gmat{\Sigma}_\eta$. In between there is a choice, with $D_x$ the size of the state and $N_e$ the number of members:

| Method | What it carries | Model runs per step | Where it fails |
|---|---|---|---|
| linearise | a mean and a covariance, through $\mat{F}_t$ | 1, and $D_x$ of the tangent model | when the error is large enough to feel the curvature |
| sigma points | a mean and a covariance, through chosen states | $2 D_x + 1$ | large states; a distribution with two peaks |
| an ensemble with a Gaussian update | $N_e$ members | $N_e$ | few members, so noisy covariances; a distribution with two peaks |
| Monte Carlo with weights (a particle filter) | $N_e$ weighted samples | $N_e$, which has to be very large | large states, where one sample takes all the weight |

For an ocean state of $10^6$ numbers the first two are out of reach unless they keep only a few directions, and this is why ensembles are so common. Keeping a few is not a bad idea, since [a model stretches some directions and forgets most of them](#fig-model-stack-uncertainty-growth).

The toy atmosphere on that page shows the cost of linearising. For a start error of 0.2% of the climate's spread it gives the right growth after one time unit (13.7 times, against 13.5 for an ensemble). For an error of 10% it still says 13.7, and the ensemble says 5.6. More computing does not repair this, so by the [membership tests](#membership-tests) linearising is also a choice of the [approximation](#inference-stack-approximation), while the number of members belongs to the solve.

(inference-stack-solve-checks)=
## Checked, not believed

**The solve is verified against its own levels.** A solve that stopped early, or a gradient that is wrong, gives a wrong answer that looks like a wrong model. So the checks are the solve's own: does the adjoint agree with the tangent linear model (`vardax` `assert_adjoint_calibrated`), did the descent converge, did the chains mix, does simulation-based calibration pass (`vardax` `simulation_based_calibration`, [@talts2018sbc]).

(inference-stack-solve-the-running-examples)=
## The running examples

| Rung | Sea-surface height | Methane plume |
|---|---|---|
| closed form | optimal interpolation (`OptimalInterpolation`) | weighted least squares with a fixed footprint |
| adjoint descent | 4D-Var on QG (`IncrementalFourDVar`, `StrongFourDVar`, `WeakFourDVar`) | gradients through the puff model |
| ensembles | an ensemble Kalman smoother (`filterax`) | (rare: one unknown needs no ensemble) |
| gradient samplers | (rare at ocean scale) | NUTS (`infer_emission_rate`) |

(inference-stack-solve-learnable-version)=
## Learnable version

**Learned descent.** A network proposes each step from the gradient and a memory, $\vect{x}^{(k+1)} = \vect{x}^{(k)} - g_\text{solver}(\nabla \ell(\vect{x}^{(k)}), \vect{c}^{(k)}; \gvect{\theta}_\text{solver})$, the inner solver of 4DVarNet [@fablet2021]. Run for a fixed number of steps and trained against reference fields, it no longer converges to anything the levels above define, so by the membership tests it has left Execute for Replace. In the stack: `vardax` `GradModulator`.

**Better solvers in the stack.** `argminax` (`gauss_newton`, `laplace_mode`, `safe_implicit_adjoint`) for the descent and its curvature, and `integrix` `to_diffrax_adjoint` for gradients through an ODE or PDE solve.

(inference-stack-solve-failures)=
## Failures

**A wrong adjoint, or a solve stopped short.** Both look like a wrong model, and both are found by the checks above, not by the data.

**Too few members, or too few draws.** An ensemble's covariance is noisy and collapses; a sampler's estimate is rough. Both vanish in the limit, so they are the solve's problem, not the approximation's.

(inference-stack-solve-from-the-data-side)=
## From the data side

**In jejjohnson's game, the solve is the pass through the factorisation.** A filter goes forward through $p(\vect{x}_t \mid \vect{x}_{t-1}, \gvect{\theta})$ and a smoother comes back; in closed form when everything is linear and Gaussian (`gaussx` `kalman_filter`, `rts_smoother`).

(inference-stack-solve-where-it-meets-the-other-levels)=
## Where this level meets the others

**With the model solve.** It runs the [model solve](#model-stack-solve) once per iteration, and its adjoint too for a gradient method. That product is wall ② of the cost plane.

**With the amortized posterior.** The [amortized posterior](#inference-stack-amortized) is trained once to stand in for this tier, and is scored against what it would have given.
