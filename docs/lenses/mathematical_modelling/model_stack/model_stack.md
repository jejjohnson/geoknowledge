---
title: "The model stack"
subtitle: "GeoStack · lens 3 · the model stack"
short_title: "The model stack"
description: "Gupta's hypothesis ladder opened up: a model as a stack of assumptions, from the conservation laws to the uncertainty, run by a solve and replaced by an emulator, with a zoom at every level."
label: "model-stack"
date: "2026-12-20"
---

+++ {"part": "abstract"}

This page opens up the lens's [hypothesis ladder](#lens-mathematical-modelling-ladder). A model is a stack of assumptions, after Hoshin Gupta: the conservation laws, the system architecture, the process law and the uncertainty, each a **Spec** level fixed before anything runs. Under them sit the **Execute** tier, the solve that runs the model every time, and the **Replace** tier, the emulator that is learned once to stand in for the solve. Each level gets a zoom (a ladder of choices, a learnable version, an error-against-cost front and two ways to fail) and the same two running examples, sea-surface height and a methane plume. The overview stays in words and the level pages carry the equations; [jejjohnson's game of dependencies](#model-stack-data-first) is the route through the same stack from the data side. The model stack is one of three peer stacks: the inference stack and the evaluation stack have the same shape and come in later pages.

+++

(model-stack-what-the-lenses-already-say)=
## What the lenses already say

**The ladder is already there.** [The ladder itself](#lens-mathematical-modelling-ladder), built top down and revised bottom up, with the stack's libraries on each rung. [Each rung in three of the applications](#lens-mathematical-modelling-each-rung-in-three-of-the-applications): ocean and DA, remote sensing, sources, with class names. [Architecture is more than resolution](#lens-mathematical-modelling-architecture-is-more-than-resolution), and [heterogeneity: resolve, classify or integrate](#lens-mathematical-modelling-heterogeneity-resolve-classify-or-integrate). And [The four steps](#lens-mathematical-modelling-revise) that infer each rung from data, and [diagnose, then revise](#lens-mathematical-modelling-diagnose), with Gupta's two failures.

What it does not have is a way to go deeper into one rung: what the choices are inside it, where machine learning enters, and how to tell whether a richer choice paid for itself. That is the zoom.

(model-stack-three-stacks-three-tiers)=
## Three stacks, three tiers

(fig-model-stack-three-stacks)=
::::{div}
:class: gs-figure

:::{div}
:class: gs-scroll

```{image} ../../../images/lens_model_stack/three_stacks-light.svg
:class: gs-only-light
:alt: Three stacks side by side, each in three tiers. Spec: the model stack has conservation laws, architecture, process law and uncertainty; the inference stack has the target, the score and the approximation; the evaluation stack has the quantity, the condition, the reference, the metric and the attribution. Execute: the model solve, the inference solve and the evaluation solve; the evaluation solve calls the inference solve once per test case, and the inference solve calls the model solve N times. Replace: the emulator, the amortized posterior and the proxy score.
```

```{image} ../../../images/lens_model_stack/three_stacks-dark.svg
:class: gs-only-dark
:alt: Three stacks side by side, each in three tiers. Spec: the model stack has conservation laws, architecture, process law and uncertainty; the inference stack has the target, the score and the approximation; the evaluation stack has the quantity, the condition, the reference, the metric and the attribution. Execute: the model solve, the inference solve and the evaluation solve; the evaluation solve calls the inference solve once per test case, and the inference solve calls the model solve N times. Replace: the emulator, the amortized posterior and the proxy score.
```
:::

:::{div}
:class: gs-figcap
The three stacks, each in three tiers, drawn generically. Spec fixes what is assumed before anything runs, Execute is what runs every time, Replace is what is learned or chosen once to stand in for Execute. The three Execute tiers are nested: evaluating one design point runs M estimates, and each estimate runs the model N times.
:::
::::

**Spec is Gupta's four layers.** Conservation laws, architecture, process law and uncertainty say what we assume about the system, from the widest commitment to the narrowest. None of them costs anything to run; each one rules out trajectories.

**Execute is the solve.** It turns the Spec into a trajectory or an ensemble, and it is the only tier that costs compute every time the model runs. The lens says it is not a hypothesis: it is verified against the equations.

**Replace is the emulator.** $\hat{f}$ is trained once on runs of the solve and stands in for it. Unlike the solve it is a hypothesis again, scored against the solver it replaced, which is why it gets a tier of its own rather than a rung on the solve's ladder.

(model-stack-a-zoom-at-every-level)=
## A zoom at every level

Each level, opened up, looks the same. It has a **ladder of choices** from the weakest commitment to the strongest. It has a **learnable version**, which is where machine learning enters that level. It has a **front of error against cost**, scored against the same reference. And it can fail in Gupta's two ways. What differs is what climbs the ladder.

(fig-model-stack-zoom-every-level)=
::::{div}
:class: gs-figure

:::{div}
:class: gs-scroll

```{image} ../../../images/lens_model_stack/zoom_every_level-light.svg
:class: gs-only-light
:alt: Gupta's stack with a zoom at every level. Conservation laws: mass only up to derived invariants; learnable as hard constraints. Architecture: lumped up to 3D and finer steps; learnable as coarse-graining or meshes. Process law: constant up to memory, Beucler's zoom; learnable closures. Uncertainty: deterministic up to stochastic closures and parameter fields, the game of dependencies; learnable fields. Solve: closed form up to adaptive steps; the emulator replaces it in a tier of its own.
```

```{image} ../../../images/lens_model_stack/zoom_every_level-dark.svg
:class: gs-only-dark
:alt: Gupta's stack with a zoom at every level. Conservation laws: mass only up to derived invariants; learnable as hard constraints. Architecture: lumped up to 3D and finer steps; learnable as coarse-graining or meshes. Process law: constant up to memory, Beucler's zoom; learnable closures. Uncertainty: deterministic up to stochastic closures and parameter fields, the game of dependencies; learnable fields. Solve: closed form up to adaptive steps; the emulator replaces it in a tier of its own.
```
:::

:::{div}
:class: gs-figcap
Gupta's stack as the spine, with a zoom at every level, drawn generically. Each ladder runs from the weakest commitment to the strongest; each level also has a learnable version, which is where machine learning enters that level.
:::
::::

Two zooms already have names. {cite:t}`beucler2025pareto` zoom into the process law: they take one learnable closure and ask what it sees, how far it reaches in space and time, and how nonlinear it is, then measure each choice on a Pareto front. jejjohnson's game of dependencies zooms into the architecture's heterogeneity: how far each parameter is allowed to differ, from one global value through partial pooling to a field $\theta(\vect{s}, t)$. And the emulator of the cost plane is not a rung of the solve but the tier below it, Replace: it takes the solve's place.

(model-stack-what-this-stack-adds)=
## What this stack adds

**Gupta's ladder, drawn.** Two figures from earlier drafts could join the ladder section on the lens page itself, because they draw what it says in words: each layer narrowing the trajectories a model allows, and the two failures.

(fig-model-stack-gupta-stack)=
::::{div}
:class: gs-figure

:::{div}
:class: gs-scroll

```{image} ../../../images/lens_model_stack/gupta_stack-light.svg
:class: gs-only-light
:alt: Gupta's stack of hypotheses: conservation laws, system architecture, process parameterization, uncertainty, then the solve. Each layer narrows the band of trajectories the model allows, and the solve turns what is left into one trajectory or an ensemble.
```

```{image} ../../../images/lens_model_stack/gupta_stack-dark.svg
:class: gs-only-dark
:alt: Gupta's stack of hypotheses: conservation laws, system architecture, process parameterization, uncertainty, then the solve. Each layer narrows the band of trajectories the model allows, and the solve turns what is left into one trajectory or an ensemble.
```
:::

:::{div}
:class: gs-figcap
A model as a stack of hypotheses, after {cite:t}`gupta2017horton`. Each layer adds information by ruling out trajectories; uncertainty keeps the spread we cannot justify removing; the solve turns what is left into trajectories. Drawn qualitatively.
:::
::::

(fig-model-stack-three-ensembles)=
::::{div}
:class: gs-figure

:::{div}
:class: gs-scroll

```{image} ../../../images/lens_model_stack/three_ensembles-light.svg
:class: gs-only-light
:alt: Three ensembles against the same data. A good model converges around the data. An over-constrained model is narrow and misses the data. An under-constrained model is so wide the data cannot narrow it.
```

```{image} ../../../images/lens_model_stack/three_ensembles-dark.svg
:class: gs-only-dark
:alt: Three ensembles against the same data. A good model converges around the data. An over-constrained model is narrow and misses the data. An under-constrained model is so wide the data cannot narrow it.
```
:::

:::{div}
:class: gs-figcap
The two ways a rung fails, after {cite:t}`gupta2017horton`, drawn qualitatively. Most real models are some of both.
:::
::::

**Start from the joint, not from an equation.** jejjohnson's [game of dependencies](#model-stack-data-first) is the backbone of the stack. Every model is the joint $p(\vect{x}_{0:T}, \vect{y}_{1:T}, \gvect{\theta} \mid \vect{u}_{0:T})$ after some rungs of a ladder of assumptions: the chain rule (still exact), then Markov, observations that depend only on the current state, static parameters, continuous time, and only last a drift that is a sum of parts. Gupta's levels are not terms in an equation; they are who owns each rung, and properties of the drift $F$, the noise $G$ and the state $\vect{x}$.

The figure is [drawn on the game-of-dependencies page](#fig-model-stack-assumption-ladder).

**Markov is the architecture's rung.** Coarse-grain a Markov system and Mori–Zwanzig gives the resolved state a memory and a noise; so $H_\text{SA}$, by choosing what is resolved, also chooses whether the next state needs only this one. Each level below says which rungs it owns, and carries a short paragraph from the data side.

**The ladder ends in an anatomy, not an equation.** What a model must still specify is a tendency, constraints, boundaries, an initial state and an observation, each part owned by a level. It is the equation we never know exactly, so the pages treat it as a checklist.

*The model anatomy: the general form we never know exactly*

$$
\begin{aligned} \partial_t \vect{x} &= f(\vect{x}) + p(\vect{x}, \vect{x}_{\lt t}, \vect{u}; \gvect{\theta}) + s(\vect{x}, \vect{u}; \vect{w}) + \int_0^t K(\vect{x}(t - \tau), \tau) \mathrm{d}\tau && \text{drift} \\ \vect{x}_t &\sim p(\vect{x}_t \mid \vect{x}_{\lt t}, \vect{u}, \gvect{\theta}, \vect{w}) && \text{transition} \\ \vect{0} &= g(\vect{x}) && \text{constraints} \\ \gamma(\vect{x}) &\ge \vect{0} && \text{inequalities} \\ B(\vect{x}) &= b(\vect{u}) \text{ on } \partial \Omega && \text{boundaries} \\ \vect{x}_0 &\sim p(\vect{x}_0) && \text{initial state} \\ \vect{y}_t &\sim p(\vect{y}_t \mid \vect{x}_t, \gvect{\theta}) && \text{observation} \\ (\gvect{\theta}, \vect{w}) &\sim p(\gvect{\theta}, \vect{w}) && \text{parameters} \end{aligned}
$$

Here $\vect{x}$ is the state on the architecture's grid, $\vect{x}_{\lt t}$ its history, $\vect{u}$ the forcing, $\gvect{\theta}$ and $\vect{w}$ parameters ($\gvect{\theta}$ includes those of the observation model), $f$ the resolved dynamics, $p$ the closure, $s$ the sources and sinks, $K$ a memory kernel, $g$ the constraints, $\gamma$ the inequalities (positivity, bounds), and $B$ and $b$ the boundary operator and its data on the boundary $\partial \Omega$. A $p$ with a bar is a density; the closure $p$ has a semicolon. The first line is the drift $F$, the deterministic part, and the pluses in it are bookkeeping, not a claim: any part may sit inside another (a closure inside an operator), and a coupled model is two of these exchanging fluxes through their boundaries. The transition is the distribution of the next state given the past, built around one step of the drift's solve; the observation is a likelihood, built around an observation operator $h$ when there is one. Neither is additive or Gaussian in general. Two common choices are examples, not the form: an additive model error, $\vect{x}_t = \Phi_{\Delta t}(\vect{x}_{t-1}) + G \gvect{\xi}_t$ with $\gvect{\xi}_t \sim \mathcal{N}(\vect{0}, \mat{I})$, which makes the transition a Gaussian centred on the solve with covariance $G G^\top$; and an additive observation error, $\vect{y}_t = h(\vect{x}_t) + \gvect{\varepsilon}_t$. A deterministic model is the transition that puts all its mass on the solve. It is a checklist of what a model must say, not a formula to fill in.

| Part | Its form | Owned by |
|---|---|---|
| resolved dynamics | $f(\vect{x})$ | $H_\text{CL}$, $H_\text{SA}$ |
| closure | $p(\vect{x}, \vect{x}_{\lt t}, \vect{u}; \gvect{\theta})$ | $H_\text{PP}$ |
| sources and sinks | $s(\vect{x}, \vect{u}; \vect{w})$, may read the state | the inputs $U$; where they enter, $H_\text{PP}$ |
| memory | $\int_0^t K \mathrm{d}\tau$ | $H_\text{SA}$ decides if it is needed (Mori–Zwanzig); $H_\text{PP}$ its form |
| transition | $p(\vect{x}_t \mid \vect{x}_{\lt t}, \vect{u}, \gvect{\theta}, \vect{w})$, around the drift's solve | $H_\text{UN}$ (its spread); the solve (its centre); its numerical error, the solve |
| constraints | $\vect{0} = g(\vect{x})$ | $H_\text{CL}$ |
| inequalities | $\gamma(\vect{x}) \ge \vect{0}$ | $H_\text{CL}$ |
| boundaries | $B(\vect{x}) = b(\vect{u})$ on $\partial \Omega$ | $H_\text{SA}$ (the domain); how forcing enters, $H_\text{PP}$ |
| initial state | $\vect{x}_0 \sim p(\vect{x}_0)$ | $H_\text{UN}$ (its prior); $I_\text{target}$ |
| observation | $p(\vect{y}_t \mid \vect{x}_t, \gvect{\theta})$, a likelihood | $H_\text{UN}$, read by $I_\text{score}$ |
| parameters | $p(\gvect{\theta}, \vect{w})$ | $H_\text{UN}$; their layout, $H_\text{SA}$ |
| coupling | two states exchanging fluxes | $H_\text{SA}$ (the coupling dial) |

**The solve and the emulator are now two tiers.** The lens says the solve is not a hypothesis: verify it. The emulator that replaces it is one, which is why the cost plane scores it against the simulator. Splitting Execute from Replace keeps both statements true without a footnote.

**Where the earlier views went.** Beucler's added value and Pareto front: the $H_\text{PP}$ zoom. jejjohnson's game of dependencies: the backbone, a page of its own with the assumption ladder, its pooling move on the $H_\text{SA}$ page. The design plane: a tool for placing the learnable piece at any level; it is drawn first on the $H_\text{PP}$ page. The emulator: the Replace tier, which ties this page to the inference stack's amortized posterior and to the lens's cost plane.

(model-stack-the-running-examples-level-by-level)=
## The running examples, level by level

The same two applications on every page. The rows are this stack's levels; the columns are the rungs of the model axis; the last column is the question the level's page asks.

(model-stack-example-sea-surface-height)=
### Example: sea-surface height

*Optimal interpolation, quasi-geostrophy, the primitive equations, and the emulator*

| Level | f₀ OI | f₁ QG | f_K PE | Zoom question |
|---|---|---|---|---|
| $H_\text{CL}$ | none: a statistical model | potential vorticity conserved | momentum, mass, heat, salt | 1.5-layer QG or the primitive equations? |
| $H_\text{SA}$ | one surface field on a grid | one or two layers on a β-plane | vertical levels | 1/4° or 1/12°; one layer or two; one eddy diffusivity $\kappa$, $\kappa_i$ per basin shrunk to a mean, or $\kappa(\vect{s}, t)$? |
| $H_\text{PP}$ | the covariance form and its length scales | advection of potential vorticity at the deformation radius, plus a subgrid eddy flux | mixing closures, an equation of state | the eddy-flux closure: linear, a local MLP, a 5×5 stencil, or with memory? |
| $H_\text{UN}$ | everything, as a stationary GP | the transition's spread; the tracks' likelihood | the transition's spread; the tracks' likelihood | a deterministic eddy forcing, or a stochastic one? |
| solve | closed form | PDESolve | PDESolve | leapfrog or a higher-order scheme; how long a step? |
| replace | not needed | a learned QG step | a learned PE step | a learned step $\vect{x}_{t+1} = \hat{f}(\vect{x}_t; \gvect{\theta}_\text{emu})$, stable over how long a rollout? |

OI fails by over-constraining at $H_\text{UN}$: stationarity smooths away the eddies between tracks. The primitive equations fail by under-constraining: surface data alone cannot fix the interior state or the mixing.

(model-stack-example-a-methane-plume)=
### Example: a methane plume

*A Gaussian plume, puffs, large-eddy simulation, and the emulator*

| Level | f₀ Gaussian plume | f₁ puffs | f_K LES | Zoom question |
|---|---|---|---|---|
| $H_\text{CL}$ | tracer mass from a point source | tracer mass | + momentum of the air | is the wind given, or solved for? |
| $H_\text{SA}$ | steady, no time | puffs as states in time | a 3D grid that resolves eddies | how fine a grid, how short a step; one emission factor per facility type, facility factors shrunk to it, or a free $Q_i(t)$? |
| $H_\text{PP}$ | Gaussian spreads $\sigma_y(x)$, $\sigma_z(x)$ from a stability class | spreads by travel time | a subgrid closure | the spreads: a table, a fitted curve, or a learned function of the wind's variance? |
| $H_\text{UN}$ | $\gvect{\varepsilon}$ only | $\gvect{\varepsilon}$ only | unknown boundary layer and surface | fixed spreads, or random ones? |
| solve | closed form | ODESolve | PDESolve | how fine a step for the puffs; how long a run for LES? |
| replace | not needed | a learned footprint | a learned LES footprint | the emulator $\hat{\vect{g}}(\gvect{\theta}_\text{met}; \gvect{\theta}_\text{emu})$ (`FootprintEmulator`), trained on which winds? |

The steady plume fails by over-constraining at $H_\text{SA}$ when the wind swings, and drags $Q$ with it. LES fails by under-constraining at $H_\text{UN}$ when the boundary layer is unknown: many flows fit one scene.

(model-stack-spec-the-levels)=
## Spec: the levels

*Each level page carries the equations for its own level; the overview stays in words.*

(model-stack-hcl-processes-and-invariants)=
### $H_\text{CL}$: processes and invariants

**Question.** What is the system, and what does it conserve?

**Its piece.** Constraints on the drift and the transition: the constraint line of the model anatomy, $\vect{0} = g(\vect{x})$: whatever the drift and the transition are, the solution keeps it. It owns no rung of the ladder; it narrows every rung's family.

**Ladder.** Mass only, then energy, momentum, derived invariants; which processes are in. The [Navier–Stokes, nine ways](https://jejjohnson.github.io/geoknowledge/navier-stokes) page is this ladder already for the ocean.

**Learnable version.** Hard constraints and equivariance in a network [@beucler2021constraints].

**From the data side.** Going from a univariate to a multivariate series in jejjohnson's game is this level's question asked of the data: which variables are in. What the data side never supplies is the conservation law itself; a joint density of SSH and currents knows they are correlated, not that geostrophy ties them.

**Front and failures.** Error against cost as processes are added; a process left out that matters, or one put in with nothing to constrain it.

**Level page.** [The conservation laws: a zoom on $H_\text{CL}$](#model-stack-conservation) opens this level: four dials (processes, constraints, invariants, symmetries), the budget in flux form, three ways to keep a constraint, and the plume's flux budget as a law the inversion can use on its own.

(model-stack-hsa-architecture-and-resolution)=
### $H_\text{SA}$: architecture and resolution

**Question.** How are space and time carved up?

**Its piece.** What $\vect{x} \in \mathbb{R}^{D_x}$ is, the layout of its cells, and the step $\Delta t$. It owns the Markov rung (through Mori–Zwanzig), static parameters and continuous time.

**Ladder.** Lumped, layers, a 2D field, a 3D field; then $\Delta x$ and $\Delta t$.

**Heterogeneity, and pooling.** Starting from the lens's "resolve, classify or integrate", the first move of jejjohnson's game decides what the elements share: fully pooled (one latent for all), partially pooled (a latent each, the parameters shared) or non-pooled (nothing shared). Fully pooled over-constrains, non-pooled under-constrains, partially pooled is the middle Gupta's maximum-entropy rule aims at [@gelman2007].

**Learnable version.** Learned coarse-graining, graphs and meshes. Links across to numerical methods, Part II.

**Front and failures.** Where a finer grid stops paying; too coarse to hold the process, or too fine for the forcing we know.

**From the data side.** Two moves of jejjohnson's game land here: pooling, and holding space as coordinates or as a field.

**Level page.** [The architecture: a zoom on $H_\text{SA}$](#model-stack-architecture) opens this level, with the pooling move drawn as graphs.

(model-stack-hpp-the-process-law-beucler-s-zoom)=
### $H_\text{PP}$: the process law, Beucler's zoom

**Level page.** [The process law: a zoom on $H_\text{PP}$](#model-stack-process-law) opens this level. The form of the drift $F$ where physics is silent: the closure, its memory, and how the parts combine, read against the model anatomy, with `sesmax-param`'s four terms as one convention beside four cases that do not add; Beucler's four sources as four dials on $p$; the stack's closures from `LinearDrag` to `NeuralTendency`; the design plane and the Pareto front; the eddy closure for sea-surface height and the dispersion widths of a plume.

**From the data side.** The game reaches this level when it adds dynamics, $p(\vect{z}_t \mid \vect{z}_{t-1}, \gvect{\theta})$. The statistician's transition is the whole drift at once, an autoregression or a learned map; the physicist splits it into a resolved $f$ and a closure $p$.

(model-stack-hun-noise-stochastic-closures-integrating-over-w)=
### $H_\text{UN}$: noise, stochastic closures, integrating over what is left

**Question.** What do we know we do not know?

**Its piece.** Every distribution in the model anatomy: the transition's spread around the drift (none, additive, multiplicative, a stochastic closure), the likelihood $p(\vect{y}_t \mid \vect{x}_t, \gvect{\theta})$, and every prior: $p(\gvect{\theta}, \vect{w})$, $p(\vect{x}_0)$. None of them is Gaussian unless chosen to be. It owns the observation rung of the ladder.

**Ladder.** Deterministic, additive noise, state-dependent noise, a distribution over what the architecture leaves unresolved (the lens's "integrate", linked back to the architecture page), stochastic closures.

**Learnable version.** Parameter fields with GP priors, stochastic closures, Gupta's random $K \sim p(K \mid X)$; in the stack, `ModelError`, `OUTurbulence`, the priors in `sesmax_param`.

**The maximum-entropy rule.** Add only as much structure as the evidence justifies: replace a fixed process form with random forms constrained only by what physics demands (bounded by mass balance, monotone where it must be), the minimally restrictive process laws of {cite:t}`gharari2021`. The lens already has it as [the maximum-entropy route](#lens-mathematical-modelling-maxent); the evaluation stack's attribution level uses it as a probe.

**From the data side.** This is where the game starts. Its first factor is the observation model $p(\vect{y}_n \mid \vect{z}_n)$, and its choice between strong and weak constraint, $p(\vect{z}_t \mid \vect{z}_0)$ or $p(\vect{z}_t \mid \vect{z}_{t-1}, \gvect{\theta})$, is this level's transition, all its mass on the solve or a spread around it.

**Front and failures.** Calibration and sharpness against cost; a deterministic closure over-constrains, a distribution with nothing to pin its shape under-constrains.

**Level page.** [The uncertainty: a zoom on $H_\text{UN}$](#model-stack-uncertainty) opens this level: four dials (noise, initial state, parameters, observation error) that share one blame budget, strong and weak constraint as minus the log joint, and the maximum-entropy rule.

(model-stack-execute-the-model-solve)=
## Execute: the model solve

(model-stack-the-solve-numerical-schemes)=
### The solve: numerical schemes

**Question.** How is the model integrated in space and time?

**Its piece.** A scheme $\Phi_{\Delta t}$ that integrates the whole model anatomy over one step, $\vect{x}_{t+1} = \Phi_{\Delta t}(\vect{x}_t, \vect{u}_t; F, g, B, \gvect{\theta})$: the drift $F$, plus a draw from the transition when it has spread, while it keeps the constraints $g$ and the boundary conditions $B$; over a window when the memory part is on. Its numerical error folds into the transition.

**Ladder.** Closed form, explicit, implicit, adaptive steps; links across to the numerical methods lens, Part II.

**Learnable version.** A learned correction inside a scheme that stays verified (a solver in the loop), short of replacing it.

**Verified, and recorded as verified.** The knowledge base keeps the evidence: a strategy's `checked` field names a test, in a repository at a fixed commit, that runs one implementation against another (the NumPy notation against the JAX one in the stack) and agrees. That is the Execute test made concrete: a solve is not judged against the world, only against the equations it claims to integrate.

**From the data side.** In the game, the solve is the factorisation itself: a filter or smoother pass through $p(\vect{z}_t \mid \vect{z}_{t-1}, \gvect{\theta})$, closed form when everything is linear and Gaussian (`gaussx` `kalman_filter`).

**Front and failures.** Error against a reference solution per unit cost; a step too long for the fastest process, or a scheme that leaks what $H_\text{CL}$ conserves.

**Level page.** [The solve: the model stack's Execute tier](#model-stack-solve) opens this level: four dials (time, space, draws from the transition, gradients), the stability limit, convergence, invariant and adjoint tests, checkpointed gradients, and numerical error as a distribution.

(model-stack-replace-the-emulator)=
## Replace: the emulator

(model-stack-the-emulator-hatf)=
### The emulator $\hat{f}$

**Question.** Can the solve be learned once and then skipped?

**Its piece.** A learned step, $\vect{x}_{t+1} = \hat{f}(\vect{x}_t; \gvect{\theta}_\text{emu})$, trained on runs of the solve, for example with a squared loss, $\gvect{\theta}_\text{emu}^\star = \mathrm{argmin} \mathbb{E}_{\vect{x}_t} \|\hat{f}(\vect{x}_t; \gvect{\theta}_\text{emu}) - \Phi_{\Delta t}(\vect{x}_t)\|^2$, which is the Gaussian choice; when the transition has spread, a learned transition $\hat{p}(\vect{x}_{t+1} \mid \vect{x}_t)$ is the emulator instead; or a whole map from inputs to an output, such as a footprint. For a coarse state, a step that reads a window of past states, the memory Mori–Zwanzig predicts. It stands in for every part of the model anatomy the solve kept, so whatever it does not learn (a constraint, a boundary, the source) it breaks.

**Ladder.** A linear or GP emulator, a single learned step, a rollout trained over many steps, a neural operator. The design plane on the $H_\text{PP}$ page places each one.

**Learnable version.** It is learnable by construction; the choice is what it is trained on and what structure it keeps. In the stack: `pipekit-cycle` `NeuralForward`, `plumax` `FootprintEmulator`, `geonnax` operators.

**From the data side.** Play jejjohnson's game on runs of the simulator instead of observations, and its rungs are the emulator's ladder: a density of outputs, a conditional one (a GP emulator), then a learned transition (an autoregressive emulator).

**Front and failures.** Error against the simulator per unit cost; an emulator that drifts in a rollout, breaks a law the solver kept, or is asked about a regime it never saw. Its counterpart in the inference stack is the amortized posterior.

**Level page.** [The emulator: the model stack's Replace tier](#model-stack-emulator) opens this level: four dials (what it replaces, its form, what it keeps, what it returns), training as a divergence with the squared loss as one example, one-step and rollout training, its error in the score, scoring against the solve, and when it pays.

(model-stack-where-the-stacks-touch)=
## Where the stacks touch

**Spec to Spec: the noise model is the likelihood.** $H_\text{UN}$ writes down the noise and the priors that the inference stack's score reads, so the two levels are revised together. And the evaluation stack's quantities are judged against what the system is assumed to conserve: a quantity that $H_\text{CL}$ or $H_\text{SA}$ forces is where emergent skill comes from.

**Execute to Execute: three nested loops.** The evaluation solve runs one estimate per test case, the inference solve runs the model solve once per iteration, and a gradient method runs its adjoint too, so one evaluated design point costs about M × N forward and adjoint runs. Each Replace tier removes one factor. The four ways out of that product are the lens's cost plane.
