---
title: "The uncertainty"
subtitle: "GeoStack · lens 3 · the model stack"
short_title: "Uncertainty"
description: "The uncertainty level of the model stack: the transition, initial state, parameters and likelihood as distributions sharing one blame budget, the general score and 4D-Var as one example."
label: "model-stack-uncertainty"
date: "2026-12-20"
---

+++ {"part": "abstract"}

The conservation laws, the architecture and the process law say what the model is; this level says what we admit we do not know about it, and writes that down as distributions. It owns the transition's spread around the drift, the prior on the initial state, the priors on the parameters and the likelihood of the observations, and it is the level the inference stack reads first: its distributions are the score. None of them has to be Gaussian or additive; those are choices, and this page names them as choices.

+++

(model-stack-uncertainty-where-it-sits)=
## Where it sits

Gupta's [hypothesis ladder](#lens-mathematical-modelling-ladder) puts the uncertainty level last, after the process forms, and the outer loop's [maximum-entropy route](#lens-mathematical-modelling-maxent) says how much structure to put in. This page does not repeat either; it turns the level into dials and ties it to the score.

**In the joint, this level writes the factors that are distributions.** The [game of dependencies](#model-stack-data-first) starts every model from the joint $p(\vect{x}_{0:T}, \vect{y}_{1:T}, \gvect{\theta} \mid \vect{u}_{0:T})$. Once the architecture has said what the variables are and the process law has given the drift, four kinds of factor are left: the prior on the initial state, the transition from one state to the next, the likelihood of the observations given the state, and the prior on the parameters. All four are this level's. On the assumption ladder it owns the observation rung (each observation depends only on the state at its time) and, with the process law, the convention of a drift that is a sum of parts, where it decides whether the transition's spread adds to the drift or does something else.

**In the model anatomy, it owns the four lines that are distributions.**

*The model anatomy: the lines this level owns are the distributions*

$$
\begin{aligned} \partial_t \vect{x} &= f(\vect{x}) && \text{drift: resolved dynamics} \\ &+ p(\vect{x}, \vect{x}_{\lt t}, \vect{u}; \gvect{\theta}) && \text{drift: closure} \\ &+ S(\vect{x}, \vect{u}; \vect{w}) && \text{drift: sources} \\ &+ \int_0^t K(\vect{x}(t - \tau), \tau) \mathrm{d}\tau && \text{drift: memory} \\ \vect{x}_t &\sim \underbrace{p(\vect{x}_t \mid \vect{x}_{\lt t}, \vect{u}, \gvect{\theta}, \vect{w})}_{\text{this level}} && \text{transition} \\ c_\text{eq}(\vect{x}) &= \vect{0} && \text{constraints} \\ c_\text{ineq}(\vect{x}) &\le \vect{0} && \text{inequalities} \\ B(\vect{x}) &= b(\vect{u}) \text{ on } \partial \Omega && \text{boundaries} \\ \vect{x}_0 &\sim \underbrace{p(\vect{x}_0)}_{\text{this level}} && \text{initial state} \\ \vect{y}_t &\sim \underbrace{p(\vect{y}_t \mid \vect{x}_t, \gvect{\theta})}_{\text{this level}} && \text{observation} \\ (\gvect{\theta}, \vect{w}) &\sim \underbrace{p(\gvect{\theta}, \vect{w})}_{\text{this level}} && \text{parameters} \end{aligned}
$$

This is {eq}`eq-model-stack-anatomy` with its lines annotated, and the symbols are [defined there](#model-stack-data-first-the-general-form-the-model-anatomy). The drift is the deterministic part; the transition is the distribution of the next state, built around one step of the drift's solve, and a deterministic model is the transition that puts all its mass on that step. The likelihood is built around an observation operator $h$ when there is one. Everything not underbraced is fixed by the levels above before this one starts.

| Line | What this level chooses | Read by |
|---|---|---|
| transition $p(\vect{x}_t \mid \vect{x}_{\lt t}, \vect{u}, \gvect{\theta}, \vect{w})$ | whether the model errs at all, and if so where, how much, with what shape, and whether the error grows with the state | the weak-constraint score; the ensemble spread |
| initial state $p(\vect{x}_0)$ | the background and how far the data may pull the state from it | the background term of the score; $I_\text{target}$ when $\vect{x}_0$ is inferred |
| likelihood $p(\vect{y}_t \mid \vect{x}_t, \gvect{\theta})$ | the instrument's error, what the model cannot represent at its resolution, their dependence and their tails | $I_\text{score}$, directly |
| parameters $p(\gvect{\theta}, \vect{w})$ | which parameters are random, their priors, and how the architecture's pooling ties them | $I_\text{target}$ when they are inferred |

(model-stack-uncertainty-the-score-before-any-gaussian)=
## The score, before any Gaussian

**The score is minus the log of this level's four lines.** Apply the chain rule to the joint, with the observation rung (each $\vect{y}_t$ depends only on $\vect{x}_t$) and static parameters, and minus its log is a sum of four terms, one per line:

*The general score: one term per line this level owns*

$$
\begin{aligned} -\log p(\vect{x}_{0:T}, \vect{y}_{1:T}, \gvect{\theta}, \vect{w} \mid \vect{u}) &= -\log p(\vect{x}_0) && \text{initial state} \\ &- \sum_{t=1}^{T} \log p(\vect{x}_t \mid \vect{x}_{\lt t}, \vect{u}, \gvect{\theta}, \vect{w}) && \text{transition} \\ &- \sum_{t=1}^{T} \log p(\vect{y}_t \mid \vect{x}_t, \gvect{\theta}) && \text{likelihood} \\ &- \log p(\gvect{\theta}, \vect{w}) && \text{parameters} \end{aligned}
$$ (eq-model-stack-uncertainty-score)

The transition conditions on $\vect{w}$ as well as $\gvect{\theta}$, because the sources $S(\vect{x}, \vect{u}; \vect{w})$ sit in the drift it is built around; leave $\vect{w}$ out and its posterior is its prior, whatever the data say. Nothing in it is Gaussian, additive or Markov yet. A heavy-tailed likelihood, a transition that only allows positive concentrations, a prior that is a learned network: each is a different term here, and the score is still this sum. The inference stack's $I_\text{score}$ reads exactly these terms.

(model-stack-uncertainty-example-4d-var)=
### Example: 4D-Var

*The general score under five numbered assumptions*

Weak-constraint 4D-Var is the general score above after five assumptions. Each is a choice about one line of the model anatomy, and each term of the cost below carries the label of the assumption that made it.

:::{prf:assumption} A1 · Markov
:label: asm-model-stack-uncertainty-1

The transition reads only the last state: $p(\vect{x}_t \mid \vect{x}_{\lt t}, \vect{u}, \gvect{\theta}, \vect{w}) = p(\vect{x}_t \mid \vect{x}_{t-1}, \vect{u}, \gvect{\theta}, \vect{w})$. This is the assumption ladder's Markov rung, owned by $H_\text{SA}$.
:::

:::{prf:assumption} A2 · Gaussian background
:label: asm-model-stack-uncertainty-2

The initial state is Gaussian around a background state: $\vect{x}_0 \sim \mathcal{N}(\gvect{\mu}_x, \gmat{\Sigma}_x)$, with $\gmat{\Sigma}_x \in \mathbb{R}^{D_x \times D_x}$.
:::

:::{prf:assumption} A3 · Gaussian transition around the solve
:label: asm-model-stack-uncertainty-3

Each state is Gaussian around one step of the solve: $\vect{x}_t \sim \mathcal{N}(\mathcal{M}_{\Delta t}(\vect{x}_{t-1}), \gmat{\Sigma}_\eta)$, with $\gmat{\Sigma}_\eta \in \mathbb{R}^{D_x \times D_x}$. Written as an equation, this is the additive model error $\vect{x}_t = \mathcal{M}_{\Delta t}(\vect{x}_{t-1}) + \gvect{\eta}_t$, $\gvect{\eta}_t \sim \mathcal{N}(\vect{0}, \gmat{\Sigma}_\eta)$.
:::

:::{prf:assumption} A4 · Gaussian likelihood around the observation operator
:label: asm-model-stack-uncertainty-4

Each observation is Gaussian around $h$ of the state: $\vect{y}_t \sim \mathcal{N}(h(\vect{x}_t), \gmat{\Sigma}_\varepsilon)$, with $\gmat{\Sigma}_\varepsilon \in \mathbb{R}^{D_y \times D_y}$. Written as an equation, this is the additive error $\vect{y}_t = h(\vect{x}_t) + \gvect{\varepsilon}_t$.
:::

:::{prf:assumption} A5 · Fixed parameters
:label: asm-model-stack-uncertainty-5

$\gvect{\theta}$ and $\vect{w}$ are known, so the parameter term $-\log p(\gvect{\theta}, \vect{w})$ is a constant and drops out.
:::

**A note on letters.** Data assimilation writes these three covariances as $\mat{B}$ (background), $\mat{Q}$ (model error) and $\mat{R}$ (observation error); the stack writes them $\gmat{\Sigma}_x$, $\gmat{\Sigma}_\eta$ and $\gmat{\Sigma}_\varepsilon$, after the variable each one belongs to, as the [house notation](../../../design/notation.md) does.

**The result.** Put A1 to A5 into the general score. Minus the log of a Gaussian is half a squared distance weighted by the inverse covariance, plus a constant, so each Gaussian line becomes one quadratic term:

*Weak-constraint 4D-Var in its state form [@tremolet2006], each term labelled by its assumptions*

$$
\begin{aligned} \mathcal{J}(\vect{x}_{0:T}) &= \frac{1}{2} \Vert \vect{x}_0 - \gvect{\mu}_x \Vert^2_{\gmat{\Sigma}_x^{-1}} && \text{background: A2} \\ &+ \frac{1}{2} \sum_{t=1}^{T} \Vert \vect{x}_t - \mathcal{M}_{\Delta t}(\vect{x}_{t-1}) \Vert^2_{\gmat{\Sigma}_\eta^{-1}} && \text{model error: A1, A3} \\ &+ \frac{1}{2} \sum_{t=1}^{T} \Vert \vect{y}_t - h(\vect{x}_t) \Vert^2_{\gmat{\Sigma}_\varepsilon^{-1}} && \text{observations: A4} \end{aligned}
$$

The unknown is the whole trajectory $\vect{x}_{0:T}$, and A5 is why no parameter appears in it. In the stack: `vardax` `WeakFourDVar`.

**Strong constraint replaces one assumption.** Keep A1, A2, A4 and A5, and replace A3 by its limit:

:::{prf:assumption} A3′ · The transition puts all its mass on the solve
:label: asm-model-stack-uncertainty-6

$\gmat{\Sigma}_\eta \to \mat{0}$, so $\vect{x}_t = \mathcal{M}_{\Delta t}(\vect{x}_{t-1})$ exactly, and every state is $\vect{x}_t = \mathcal{M}_{\Delta t}^{t}(\vect{x}_0)$.
:::

*Strong-constraint 4D-Var: A1, A2, A3′, A4, A5*

$$
\begin{aligned} \mathcal{J}(\vect{x}_0) &= \frac{1}{2} \Vert \vect{x}_0 - \gvect{\mu}_x \Vert^2_{\gmat{\Sigma}_x^{-1}} && \text{background: A2} \\ &+ \frac{1}{2} \sum_{t=1}^{T} \Vert \vect{y}_t - h(\mathcal{M}_{\Delta t}^{t}(\vect{x}_0)) \Vert^2_{\gmat{\Sigma}_\varepsilon^{-1}} && \text{observations: A1, A3}^{\prime}\text{, A4} \end{aligned}
$$

The middle term has become a constraint, so it leaves the cost and enters the observation term through $\mathcal{M}_{\Delta t}^{t}$, and the unknown is $\vect{x}_0$ alone. In the stack: `vardax` `StrongFourDVar`. Drop any one assumption and the general score still holds; only the 4D-Var form is lost. Drop A5 and a prior term on $\gvect{\theta}$ joins the cost, which is parameter estimation by state augmentation.

(model-stack-uncertainty-the-ladder-four-dials-one-blame-budget)=
## The ladder: four dials, one blame budget

:::{figure}
:label: fig-model-stack-uncertainty-dials
:no-subfigures:

```{image} ../../../images/lens_model_stack/uncertainty_dials-light.svg
:class: gs-only-light
:alt: The uncertainty level as four dials, each a ladder from no uncertainty to the richest. Transition: all its mass on the solve, additive white error, a space-time basis, state-dependent, a stochastic closure. Initial state: known, a Gaussian background, a kernel covariance, an ensemble, a learned prior. Parameters: fixed, a prior each, pooled, a field under a Gaussian process, a random form. Likelihood: Gaussian and diagonal, heteroscedastic, correlated, heavy-tailed, not built on an additive error.
```

```{image} ../../../images/lens_model_stack/uncertainty_dials-dark.svg
:class: gs-only-dark
:alt: The uncertainty level as four dials, each a ladder from no uncertainty to the richest. Transition: all its mass on the solve, additive white error, a space-time basis, state-dependent, a stochastic closure. Initial state: known, a Gaussian background, a kernel covariance, an ensemble, a learned prior. Parameters: fixed, a prior each, pooled, a field under a Gaussian process, a random form. Likelihood: Gaussian and diagonal, heteroscedastic, correlated, heavy-tailed, not built on an additive error.
```

The uncertainty level as four dials, drawn generically. Each row is one line of the model anatomy that is a distribution; moving right admits more that we do not know. Gaussian appears only as a rung, never as the form. The dials are not independent: a misfit can be paid for by any of the four terms of the score, and the distributions decide how it is shared. The orange row is the strong- or weak-constraint choice.
:::

**Transition: does the model err, and how?** At the left end the transition puts all its mass on the solve: the model is exact once its inputs are known, and the assimilation is strong constraint. Moving right, the next state is allowed to differ from the solve: first by an additive white error, then by an error with structure in space and time, then by one whose size depends on the state, so that it grows where the closure is active, and finally by a closure that is itself random. The last two are where this level meets the process law: a stochastic closure splits into a deterministic form, which belongs to $H_\text{PP}$, and a distribution, which belongs here.

**Initial state: how well do we know where it starts?** From known, to a Gaussian background with a covariance, to a covariance drawn from a kernel whose length scales are themselves parameters, to an ensemble that carries the spread in its members, to a learned prior that knows what a realistic state looks like.

**Parameters: which constants are random?** From fixed, to a prior on each one, to pooled priors that share strength across elements (the architecture's pooling move), to a field under a Gaussian-process prior, to the far end, where the form of a process law is itself drawn from a distribution. That last rung is the maximum-entropy rule below.

**Likelihood: what does the instrument, and the grid, get wrong?** From a Gaussian with one variance per instrument, to a variance per observation from a retrieval-error map, to errors correlated along a track or across bands, to heavy tails for artefacts and outliers, to a likelihood that is not built around an additive error at all (counts, detections, a positive quantity).

**The dials share one budget.** A misfit between model and data has to be paid for by one of the four terms of the score, and these four are the only places it can go. That is what makes this level different from the architecture's or the process law's dials: turning one changes what the others are asked to explain.

:::{figure}
:label: fig-model-stack-blame-budget
:no-subfigures:

```{image} ../../../images/lens_model_stack/blame_budget-light.svg
:class: gs-only-light
:alt: Who takes the blame for one misfit between model and data, as stacked bars. Strong constraint: the initial-state prior and the likelihood share it. Weak constraint: the transition takes part. With unknown parameters: the parameters take part too. With wide priors everywhere: the shares are equal and dashed, because the data cannot tell them apart.
```

```{image} ../../../images/lens_model_stack/blame_budget-dark.svg
:class: gs-only-dark
:alt: Who takes the blame for one misfit between model and data, as stacked bars. Strong constraint: the initial-state prior and the likelihood share it. Weak constraint: the transition takes part. With unknown parameters: the parameters take part too. With wide priors everywhere: the shares are equal and dashed, because the data cannot tell them apart.
```

Who takes the blame, drawn generically. A deterministic transition leaves two terms to pay for a misfit, so an error in the dynamics is pushed into the initial state; each term this level opens takes a share; with nothing pinned the data cannot tell the shares apart, which is the under-constrained failure. The bars are the initial-state prior $p(\vect{x}_0)$, the transition, the parameter prior $p(\gvect{\theta})$ and the likelihood; their widths are schematic, not computed.
:::

**A deterministic transition puts the whole bill on two terms.** With the transition on the solve and the parameters fixed, an error in the dynamics can only be paid for by the initial-state term or by the likelihood. The analysis is pulled off the observations to make a wrong model fit, and its spread is too narrow, because the error it should carry has no term to go in. This is the over-constrained failure at this level, and the inference stack's SSH example is it in practice.

**Opening every term is the opposite failure.** With wide distributions on all four, the data cannot tell a wrong initial state from a model error from a wrong parameter, and each term absorbs a share it was never shown. Calibration looks good; nothing is learned. The art of the level is to open the terms the evidence can separate, and no more.

(model-stack-uncertainty-the-likelihood-belongs-to-the-model-too)=
## The likelihood belongs to the model too

**Its spread has two sources, the instrument's and the grid's.** Write the truth at the observation's own scale as $\vect{y}^\star$. The likelihood has to cover both the gap between $\vect{y}$ and $\vect{y}^\star$, the instrument error, and the gap between $\vect{y}^\star$ and $h(\vect{x})$, the representativeness error; with an additive error, the usual example, $\gvect{\varepsilon} = (\vect{y} - \vect{y}^\star) + (\vect{y}^\star - h(\vect{x}))$. The representativeness error is what the model cannot represent at its resolution [@janjic2018]. An altimeter sees the small eddies a 1/4° grid does not hold; the difference is not the instrument's fault, and it is not white.

**Mori–Zwanzig puts the unresolved scales in two places.** The [architecture page](#model-stack-architecture) derives how a coarse state picks up memory and noise from the scales it dropped. The same scales reach the data as representativeness error. Counting them in both is not by itself double-counting: when the same unresolved scales move the state and the measurement, both errors are real, and what has to be modelled is their dependence (a cross-covariance between the transition's and the likelihood's errors, or a likelihood conditioned on the transition's error). Counting them twice as if independent is the double count, and the model is under-confident; counting them in neither is over-confident. How the two parts share them is this level's decision, and the knowledge base's principle that assimilated data are not independent of the analysis is the evaluation-side warning of the same thing.

(model-stack-uncertainty-noise-and-damping-come-in-pairs)=
## Noise and damping come in pairs

**Where fluctuation–dissipation holds, a noise term needs a matching dissipation.** When the full dynamics keeps an invariant measure and the projection averages under it, the Mori–Zwanzig memory and noise are tied by a fluctuation–dissipation relation (the [architecture page](#model-stack-architecture-markov-and-what-coarse-graining-leaves-behind) states the conditions), and the simplest closure that respects it is an Ornstein–Uhlenbeck process. For a velocity perturbation $u'$ with a Lagrangian time scale $\tau_L$ and a variance $\sigma_u^2$:

*An Ornstein–Uhlenbeck perturbation: the damping fixes the noise*

$$
\mathrm{d}u' = -\frac{u'}{\tau_L} \mathrm{d}t + \sqrt{\frac{2 \sigma_u^2}{\tau_L}} \mathrm{d}W
$$

Its stationary variance is $\sigma_u^2$ whatever $\tau_L$ is, because the noise amplitude was chosen to balance the damping. Choose the two separately and the variance drifts away from what the turbulence measured. In the model anatomy, the damping is part of the drift and the noise amplitude sets the transition's spread: they sit in two lines, and this level has to set them together. `plumax.gauss_puff` `OUTurbulence` perturbs puff positions this way.

(model-stack-uncertainty-integrate-heterogeneity-as-a-distribution)=
## Integrate: heterogeneity as a distribution

**The third option for heterogeneity lands here.** The architecture page's table offers to resolve heterogeneity on the grid, classify it into classes, or integrate over it. The first two are architecture. The third replaces one sub-grid value with a distribution over values, and the cell's tendency becomes an average: for a closure with a sub-grid parameter $\gvect{\theta}'$,

$$
\bar{p}(\vect{x}; \gvect{\theta}) = \int p(\vect{x}; \gvect{\theta}') p(\gvect{\theta}' \mid \gvect{\theta}) \mathrm{d}\gvect{\theta}'
$$

The distribution $p(\gvect{\theta}' \mid \gvect{\theta})$ is this level's, and its hyperparameters $\gvect{\theta}$ are what the data then inform. For the plume, it is a mixture over stability classes instead of one class picked per scene; for SSH, a distribution of eddy diffusivities within a cell.

(model-stack-uncertainty-the-maximum-entropy-rule)=
## The maximum-entropy rule

**Add only as much structure as the evidence justifies.** The [maximum-entropy route](#lens-mathematical-modelling-maxent) of the outer loop, from Gupta's 2017 Horton Lecture [@gupta2017horton] and the minimally restrictive process laws of {cite:t}`gharari2021`, is a rule for moving along all four dials: of the distributions that meet what we know, choose the one that assumes least [@jaynes1957].

*The rule*

$$
p^\star = \underset{p}{\mathrm{argmax}} \mathbb{H}[p] \text{ subject to } \mathbb{E}_p[c_k] = \bar{c}_k, \text{ } k = 1, \dots, N_k
$$ (eq-model-stack-uncertainty-maxent)

Here $\mathbb{H}[p]$ is the entropy and the $c_k$ are the $N_k$ constraints the physics or the data supply. With a known mean and variance, it gives a Gaussian; with only bounds, a uniform. At the far right of the parameter dial it acts on a whole process form: Gupta replaces a fixed flux curve with random curves $\phi(X)$ that obey only $0 \le \phi \le 1$ and are non-decreasing in $X$ (he writes the curve as $K$; it is $\phi$ here to keep $K$ for the memory kernel). The bounds are a form, so they are $H_\text{PP}$'s; the distribution over the curves that obey them is this level's.

**It is also a probe.** A model with maximum-entropy forms at one level bounds how much information that level can lose. The evaluation stack's attribution level uses it that way: the gap between the fixed form and the random one is what the fixed form cost.

(model-stack-uncertainty-where-a-learned-uncertainty-sits)=
## Where a learned uncertainty sits

**Each dial has a learnable end, and each keeps different structure.** A learned prior on the initial state (an autoencoder prior in `vardax`, such as `BilinAEPrior2D`, or the dynamics-aware `TemporalPrior`) knows what a realistic state looks like but says nothing about how sure it is. A learned observation-error model, a network that predicts $\sigma_i$ per pixel, keeps the Gaussian form and learns only the variance. A generative model of the whole likelihood or the whole transition keeps nothing. On the [design plane](#model-stack-process-law) they sit where their process-law counterparts do: structure falls as expressivity rises.

(model-stack-uncertainty-the-front-calibration-against-cost)=
## The front: calibration against cost

**This level is scored by calibration and sharpness, not only error.** A deterministic model has no spread to check; an uncertain one does, and it is judged on two things together: whether the truth falls inside the spread as often as the spread claims (calibration), and how narrow the spread is when it does (sharpness). Proper scores reward both: the CRPS for one variable, the energy score for a field, and the rank histogram for calibration alone [@gneiting2007]. In the stack: `diagnostix.skill` `crps`, `energy_score` and `rank_histogram`. The cost axis is the price of the spread: an ensemble of members, or every state of the window as an unknown.

(model-stack-uncertainty-failures-and-maximum-entropy-at-this-level)=
## Failures and maximum entropy at this level

This level is **over-constrained** when it is too sure: a strong constraint that blames the initial state for a model error, a diagonal $\gmat{\Sigma}_\varepsilon$ that counts correlated errors as independent information, a Gaussian likelihood for a retrieval with outliers. The symptom is an under-dispersed ensemble, a rank histogram shaped like a U.

It is **under-constrained** when it is unsure everywhere: wide priors on parts the data cannot separate, a transition so wide it explains any misfit, a model error with no structure that fits the data at every point. The symptom is a calibrated but useless spread, and parameters whose posteriors equal their priors.

(model-stack-uncertainty-the-running-examples)=
## The running examples

(model-stack-uncertainty-example-sea-surface-height)=
### Example: sea-surface height

*From strong-constraint 4D-Var to a model that admits its error*

| Part | Today | Richer | In the stack |
|---|---|---|---|
| transition | all its mass on the QG step: strong constraint, every map a QG run from the first | a Gaussian model error with a separable space-time basis, weak constraint | `vardax` `StrongFourDVar`, then `WeakFourDVar` with `ModelErrorBasis`; `sesmax_param` `ModelError` |
| initial state $p(\vect{x}_0)$ | a Gaussian background with a Matérn covariance | an ensemble; a learned prior | `kernellib` `Matern`; `pipekit_cycle` `EnsembleDACycle`; `vardax` `BilinAEPrior2D` |
| parameters | drag and diffusivity fixed | a prior on each leaf; then a drag field under a spatial prior, from the architecture page | `sesmax_param` `with_prior`, `WithPrior`, `priors` |
| likelihood | Gaussian and diagonal, one variance per mission | correlated along a track, with a representativeness term for the eddies the grid cannot hold | `pipekit_cycle` `ObservationNoise` |

*The transition of the richer rung, one choice: an additive, Gaussian model error in the drift*

$$
\begin{aligned} \partial_t \vect{x} &= F(\vect{x}) && \text{drift} \\ &+ \sum_{c=1}^{N_c} \sum_{d=1}^{N_d} \chi_c(t) A_{cd} \varphi_d(\vect{s}) && \text{model error} \\ A_{cd} &\sim \mathcal{N}(0, \sigma_c^2 \sigma_d^2) && \text{prior on its coefficients} \end{aligned}
$$

The time basis $\chi_c$ and the space basis $\varphi_d$ are fixed; the coefficients $A_{cd}$ are random, with a Kronecker prior that gives one scale per time mode and one per space mode. This is the form `sesmax_param` `ModelError` writes. It keeps the model error small, $N_c N_d$ unknowns instead of $D_x T$, which is what makes weak constraint affordable, and it stops the model error from fitting the data at every point, which is what keeps it from the under-constrained failure.

(model-stack-uncertainty-example-the-emission-rate-of-a-methane-plume)=
### Example: the emission rate of a methane plume

*From one Gaussian error to errors that know the retrieval*

| Part | Today | Richer | In the stack |
|---|---|---|---|
| transition | none: a steady plume has no steps, and is exact given its widths | puff positions perturbed by Ornstein–Uhlenbeck turbulence | `plumax.gauss_puff` `OUTurbulence` |
| initial state | none: a steady plume has no initial state | puffs start at the source; the background column becomes an unknown with a prior | — |
| parameters | a prior on $Q$, the source part's parameter | rates pooled across sources in a lognormal population; widths from a mixture over stability classes | `plumax.population` `LognormalMark`, `fit_lognormal_size_distribution` |
| likelihood | homoscedastic Gaussian, the simplest choice | a variance per pixel from the retrieval-error map; heavy tails near the detection floor | `plumax.gauss_plume` `GaussianNoise`, `HeteroscedasticNoise`, `StudentTNoise` |

*Example: the likelihood of the plume*

:::{prf:assumption} A1 · The plume shape is known
:label: asm-model-stack-uncertainty-7

$\vect{g}$ is the closed-form solution derived on the process-law page, so each pixel's likelihood is centred on $Q g_i$.
:::

:::{prf:assumption} A2 · Pixels are independent given $Q$
:label: asm-model-stack-uncertainty-8

The likelihood is a product over the $N_y$ pixels.
:::

:::{prf:assumption} A3 · One distribution per pixel
:label: asm-model-stack-uncertainty-9

, chosen from the ladder above: a Gaussian with its own variance $\sigma_i^2$, or a Student-t with $\nu$ degrees of freedom and scale $s_i$.
:::

$$
\vect{y} \sim \underbrace{\prod_{i=1}^{N_y}}_{\text{A2}} \underbrace{p(y_i \mid Q g_i)}_{\text{A1}}, \text{ with A3 either } y_i \sim \mathcal{N}(Q g_i, \sigma_i^2) \text{ or } y_i \sim t_\nu(Q g_i, s_i)
$$

Only A3 changes between the two. A per-pixel $\sigma_i$ stops dark or bright surfaces from counting as much as clean ones, and a Student-t error with $\nu$ degrees of freedom stops a few artefacts from dragging $Q$. For the plume, nearly all the uncertainty is in two lines, the likelihood and the prior on $Q$, which is why its inference can stay exact on the simplest rung.

(model-stack-uncertainty-from-the-data-side)=
## From the data side

**This is where jejjohnson's game starts.** Its first two moves are this level's: the parametric family $p(\vect{y}_n \mid \gvect{\theta})$, then the latent move's observation model $p(\vect{y}_n \mid \vect{x}_n)$, this level's observation line, before any dynamics exist. Its grouped move writes the parameter priors. And its choice between strong and weak constraint, on the transition $p(\vect{x}_t \mid \vect{x}_{\lt t}, \vect{u}_{\le t}, \gvect{\theta})$, is this level's transition dial: all its mass on the solve, or a spread around it. The game reaches the bottom of the stack first and the top last; Gupta's route does the opposite.

(model-stack-uncertainty-where-this-page-meets-the-other-levels)=
## Where this page meets the other levels

**With the architecture.** The resolution decides what is unresolved, and so what the transition's spread and the representativeness error have to carry; the pooling decides how the parameter priors are tied; the "integrate" option lands here.

**With the process law.** A stochastic closure is split between the two: the form is $H_\text{PP}$'s, the distribution is this level's. The design plane and the maximum-entropy rule are shared.

**With the inference stack.** Every distribution on this page is a term of the score. $I_\text{target}$ decides which of the unknowns it opens (the states along the window, the parameters) are inferred and which are integrated out.

**With the evaluation stack.** The reference level's noise floor is this level's observation error seen from the other side: a model cannot be scored more finely than the data it is scored against.
