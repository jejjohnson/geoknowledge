---
title: "The model stack"
subtitle: "GeoStack · lens 3 · the model stack"
short_title: "The model stack"
description: "Gupta's hypothesis ladder opened up: a model as a stack of assumptions, from the conservation laws to the uncertainty, run by a solve and replaced by an emulator, with a zoom at every level."
label: "model-stack"
date: "2026-12-20"
---

+++ {"part": "abstract"}

This page opens up Gupta's [hypothesis ladder](#model-stack-theory-first). A model is a stack of assumptions, after Hoshin Gupta: the conservation laws, the system architecture, the process law and the uncertainty, each a **Spec** level fixed before anything runs. Under them sit the **Execute** tier, the solve that runs the model every time, and the **Replace** tier, the emulator that is learned once to stand in for the solve. Each level gets a zoom (a ladder of choices, a learnable version, an error-against-cost front and two ways to fail) and the same two running examples, sea-surface height and a methane plume. This page stays in words and the level pages carry the equations; [jejjohnson's game of dependencies](#model-stack-data-first) is the route through the same stack from the data side. The model stack is one of three peer stacks; the [overview](#three-stacks) sets them side by side, with the two routes and the model anatomy where they meet.

+++

(model-stack-a-zoom-at-every-level)=
## A zoom at every level

Each level, opened up, looks the same. It has a **ladder of choices** from the weakest commitment to the strongest. It has a **learnable version**, which is where machine learning enters that level. It has a **front of error against cost**, scored against the same reference. And it can fail in Gupta's two ways. What differs is what climbs the ladder.

:::{figure}
:label: fig-model-stack-zoom-every-level
:no-subfigures:

```{image} ../../../images/lens_model_stack/zoom_every_level-light.svg
:class: gs-only-light
:alt: Gupta's stack with a zoom at every level. Conservation laws: mass only up to derived invariants; learnable as hard constraints. Architecture: lumped up to 3D and finer steps; learnable as coarse-graining or meshes. Process law: constant up to memory, Beucler's zoom; learnable closures. Uncertainty: deterministic up to stochastic closures and parameter fields, the game of dependencies; learnable fields. Solve: closed form up to adaptive steps; the emulator replaces it in a tier of its own.
```

```{image} ../../../images/lens_model_stack/zoom_every_level-dark.svg
:class: gs-only-dark
:alt: Gupta's stack with a zoom at every level. Conservation laws: mass only up to derived invariants; learnable as hard constraints. Architecture: lumped up to 3D and finer steps; learnable as coarse-graining or meshes. Process law: constant up to memory, Beucler's zoom; learnable closures. Uncertainty: deterministic up to stochastic closures and parameter fields, the game of dependencies; learnable fields. Solve: closed form up to adaptive steps; the emulator replaces it in a tier of its own.
```

Gupta's stack as the spine, with a zoom at every level, drawn generically. Each ladder runs from the weakest commitment to the strongest; each level also has a learnable version, which is where machine learning enters that level. Each level is chosen given the ones above it, and each zoom has its own front of error against cost.
:::

Two zooms already have names. {cite:t}`beucler2025pareto` zoom into the process law: they take one learnable closure and ask what it sees, how far it reaches in space and time, and how nonlinear it is, then measure each choice on a Pareto front. jejjohnson's game of dependencies zooms into the architecture's heterogeneity: how far each parameter is allowed to differ, from one global value through partial pooling to a field $\theta(\vect{s}, t)$. And the emulator of the cost plane is not a rung of the solve but the tier below it, Replace: it takes the solve's place.

(model-stack-what-this-stack-adds)=
## What this stack adds

**The two routes have a page each, and the model anatomy is on the overview.** [Gupta's hypothesis ladder](#model-stack-theory-first) is the theory-first route, with the two ways a rung fails; [the game of dependencies](#model-stack-data-first) is the data-first one; [four stacks, two routes](#three-stacks) draws them meeting at the anatomy. This page opens each level.

**The solve and the emulator are now two tiers.** The lens says the solve is not a hypothesis: verify it. The emulator that replaces it is one, which is why the cost plane scores it against the simulator. Splitting Execute from Replace keeps both statements true without a footnote.

**Where the earlier views went.** Beucler's added value and Pareto front: the $H_\text{PP}$ zoom. jejjohnson's game of dependencies: the backbone, a page of its own; the assumption ladder and the model anatomy it reaches are on the overview, and its pooling move is on the $H_\text{SA}$ page. The design plane: a tool for placing the learnable piece at any level; it is drawn first on the $H_\text{PP}$ page. The emulator: the Replace tier, which ties this page to the inference stack's amortized posterior and to the [cost plane](#cost-plane).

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
| $H_\text{PP}$ | Gaussian spreads $\sigma_\text{cross}(s_\text{down})$, $\sigma_\text{alt}(s_\text{down})$ from a stability class | spreads by travel time | a subgrid closure | the spreads: a table, a fitted curve, or a learned function of the wind's variance? |
| $H_\text{UN}$ | $\gvect{\varepsilon}$ and the priors on $Q$ and the spreads | $\gvect{\varepsilon}$ and the priors on $Q$ and the spreads | unknown boundary layer and surface | fixed spreads, or random ones? |
| solve | closed form | ODESolve | PDESolve | how fine a step for the puffs; how long a run for LES? |
| replace | not needed | a learned footprint | a learned LES footprint | the emulator $\hat{\vect{g}}(\gvect{\theta}_\text{met}; \gvect{\theta}_\text{emu})$ (`FootprintEmulator`), trained on which winds? |

The steady plume fails by over-constraining at $H_\text{SA}$ when the wind swings, and drags $Q$ with it. LES fails by under-constraining at $H_\text{UN}$ when the boundary layer is unknown: many flows fit one scene.

(model-stack-spec-the-levels)=
## Spec: the levels

*Each level page carries the equations for its own level; the overview stays in words.*

(model-stack-hcl-processes-and-invariants)=
### $H_\text{CL}$: processes and invariants

**Question.** What is the system, and what does it conserve?

**Its piece.** Constraints on the drift and the transition: the constraint line of the model anatomy, $c_\text{eq}(\vect{x}) = \vect{0}$: whatever the drift and the transition are, the solution keeps it. It owns no rung of the ladder; it narrows every rung's family.

**Ladder.** Mass only, then energy, momentum, derived invariants; which processes are in. The [Navier–Stokes, nine ways](https://jejjohnson.github.io/geoknowledge/navier-stokes) page is this ladder already for the ocean.

**Learnable version.** Hard constraints and equivariance in a network [@beucler2021constraints].

**From the data side.** Giving each sample of jejjohnson's game several variables, as channels, is this level's question asked of the data: which variables are in. What the data side never supplies is the conservation law itself; a joint density of SSH and currents knows they are correlated, not that geostrophy ties them.

**Front and failures.** Error against cost as processes are added; a process left out that matters, or one put in with nothing to constrain it.

**Level page.** [The conservation laws: a zoom on $H_\text{CL}$](#model-stack-conservation) opens this level: the budget of a box, what is kept (a budget, a relation, a bound, an invariant, a symmetry) against how hard it is kept (left out, a penalty, a projection, by construction), two runs that show what a broken law does, and the plume's flux budget as a law the inversion can use on its own.

(model-stack-hsa-architecture-and-resolution)=
### $H_\text{SA}$: architecture and resolution

**Question.** How are space and time carved up?

**Its piece.** What $\vect{x} \in \mathbb{R}^{D_x}$ is, the layout of its cells, and the times it is held at (steady or transient, and how often); the integration step $\Delta t$ belongs to the solve. It owns the Markov rung (through Mori–Zwanzig), static parameters and continuous time.

**Ladder.** Lumped, layers, a 2D field, a 3D field; then $\Delta x$ and how often the state is held.

**Heterogeneity, and pooling.** Starting from the architecture page's "resolve, classify or integrate", the grouped move of jejjohnson's game decides what groups of elements share: fully pooled (one set of parameters for all), partially pooled (parameters per group, drawn from one population) or non-pooled (nothing shared). Fully pooled over-constrains, non-pooled under-constrains, partially pooled is the middle Gupta's maximum-entropy rule aims at [@gelman2007].

**Learnable version.** Learned coarse-graining, graphs and meshes. Links across to numerical methods, Part II.

**Front and failures.** Where a finer grid stops paying; too coarse to hold the process, or too fine for the forcing we know.

**From the data side.** jejjohnson's game lands here twice: its grouped move, and its sample axis, what one sample is (a point, a block of time, a map, a patch or a cube).

**Level page.** [The architecture: a zoom on $H_\text{SA}$](#model-stack-architecture) opens this level: how the system is carved (the state, space, time, the edge), what the carving leaves behind (a closure, a memory, a noise), what the elements share, and two runs, one on how much of the past a coarse cell needs and one on carving against sharing.

(model-stack-hpp-the-process-law-beucler-s-zoom)=
### $H_\text{PP}$: the process law, Beucler's zoom

**Level page.** [The process law: a zoom on $H_\text{PP}$](#model-stack-process-law) opens this level: what a closure reads (the cell, another field, the neighbours, the past), how free its form is (a constant, a formula, a learned part in a kept form, a free map), where it enters the drift, and a run of fourteen closures on a toy atmosphere, scored offline and inside the model; then the eddy closure for sea-surface height and the widths of a plume.

**From the data side.** The game reaches this level when it adds dynamics, $p(\vect{x}_t \mid \vect{x}_{t-1}, \gvect{\theta})$. The statistician's transition is the whole drift at once, an autoregression or a learned map; the physicist splits it into a resolved $f$ and a closure $p$.

(model-stack-hun-noise-stochastic-closures-integrating-over-w)=
### $H_\text{UN}$: noise, stochastic closures, integrating over what is left

**Question.** What do we know we do not know?

**Its piece.** Every distribution in the model anatomy: the transition's spread around the drift (none, additive, multiplicative, a stochastic closure), the likelihood $p(\vect{y}_t \mid \vect{x}_t, \gvect{\theta})$, and every prior: $p(\gvect{\theta}, \vect{w})$, $p(\vect{x}_0)$. None of them is Gaussian unless chosen to be. It owns the observation rung of the ladder.

**Ladder.** Deterministic, additive noise, state-dependent noise, a distribution over what the architecture leaves unresolved (the architecture page's "integrate", linked back to it), stochastic closures.

**Learnable version.** Parameter fields with GP priors, stochastic closures, Gupta's random $K \sim p(K \mid X)$; in the stack, `ModelError`, `OUTurbulence`, the priors in `sesmax_param`.

**The maximum-entropy rule.** Add only as much structure as the evidence justifies: replace a fixed process form with random forms constrained only by what physics demands (bounded by mass balance, monotone where it must be), the minimally restrictive process laws of {cite:t}`gharari2021`. The outer loop already has it as [the maximum-entropy route](#lens-mathematical-modelling-maxent); the evaluation stack's attribution level uses it as a probe.

**From the data side.** This is where the game starts. Its first factor is the observation model $p(\vect{y}_n \mid \vect{x}_n)$, and its choice between strong and weak constraint, $p(\vect{x}_t \mid \vect{x}_0, \gvect{\theta})$ or $p(\vect{x}_t \mid \vect{x}_{t-1}, \gvect{\theta})$, is this level's transition, all its mass on the solve or a spread around it.

**Front and failures.** Calibration and sharpness against cost; a deterministic closure over-constrains, a distribution with nothing to pin its shape under-constrains.

**Level page.** [The uncertainty: a zoom on $H_\text{UN}$](#model-stack-uncertainty) opens this level: where the spread goes (the observation, the parameters, the start, the step) against what shape it has, who pays for a misfit, both tested on a toy in a forecast and in a filter, 4D-Var as one example of the score, and the maximum-entropy rule.

(model-stack-execute-the-model-solve)=
## Execute: the model solve

(model-stack-the-solve-numerical-schemes)=
### The solve: numerical schemes

**Question.** How is the model integrated in space and time?

**Its piece.** A scheme $\mathcal{M}_{\Delta t}$ that integrates the whole model anatomy over one step, $\vect{x}_{t+1} = \mathcal{M}_{\Delta t}(\vect{x}_t, \vect{u}_t; F, g, B, \gvect{\theta}, \vect{w})$: the drift $F$, plus a draw from the transition when it has spread, while it keeps the constraints $c_\text{eq}$ and the boundary conditions $B$; over a window when the memory part is on. Its numerical error folds into the transition.

**Ladder.** Closed form, explicit, implicit, adaptive steps; links across to the numerical methods lens, Part II.

**Learnable version.** A learned correction that repairs the scheme's own error and vanishes as the step and the grid are refined; one that survives refinement is an emulator or a closure, by the [membership tests](#membership-tests-learned-corrections).

**Verified, and recorded as verified.** The knowledge base keeps the evidence: a strategy's `checked` field names a test, in a repository at a fixed commit, that runs one implementation against another (the NumPy notation against the JAX one in the stack) and agrees. That is the Execute test made concrete: a solve is not judged against the world, only against the equations it claims to integrate.

**From the data side.** In the game, the model solve is the forward draw through the factorisation: each $\vect{x}_t$ from $p(\vect{x}_t \mid \vect{x}_{t-1}, \gvect{\theta})$, given the last. The filter or smoother pass that conditions on the data is the [inference solve](#inference-stack-solve), not this one.

**Front and failures.** Error against a reference solution per unit cost; a step too long for the fastest process, or a scheme that leaks what $H_\text{CL}$ conserves.

**Level page.** [The solve: the model stack's Execute tier](#model-stack-solve) opens this level: what the solve cuts short (the step, the derivative, the inner solve, the draws) against how its error is held, how accurate is accurate enough, what a bad solve does to a parameter, the run backwards for a gradient, and how to tell an error of the solve from an error of the model.

(model-stack-replace-the-emulator)=
## Replace: the emulator

(model-stack-the-emulator-hatf)=
### The emulator $\hat{f}$

**Question.** Can the solve be learned once and then skipped?

**Its piece.** A learned step, $\vect{x}_{t+1} = \hat{f}(\vect{x}_t; \gvect{\theta}_\text{emu})$, trained on runs of the solve, for example with a squared loss, $\gvect{\theta}_\text{emu}^\star = \mathrm{argmin} \mathbb{E}_{\vect{x}_t} \|\hat{f}(\vect{x}_t; \gvect{\theta}_\text{emu}) - \mathcal{M}_{\Delta t}(\vect{x}_t)\|^2$, which is the Gaussian choice; when the transition has spread, a learned transition $\hat{p}(\vect{x}_{t+1} \mid \vect{x}_t)$ is the emulator instead; or a whole map from inputs to an output, such as a footprint. For a coarse state, a step that reads a window of past states, the memory Mori–Zwanzig predicts. It stands in for every part of the model anatomy the solve kept, so whatever it does not learn (a constraint, a boundary, the source) it breaks.

**Ladder.** A linear or GP emulator, a single learned step, a rollout trained over many steps, a neural operator. The design plane on the $H_\text{PP}$ page places each one.

**Learnable version.** It is learnable by construction; the choice is what it is trained on and what structure it keeps. In the stack: `pipekit-cycle` `NeuralForward`, `plumax` `FootprintEmulator`, `geonnax` operators.

**From the data side.** Play jejjohnson's game on runs of the simulator instead of observations, and its moves are the emulator's ladder: a density of outputs, a conditional one (a GP emulator), then a learned transition (an autoregressive emulator).

**Front and failures.** Error against the simulator per unit cost; an emulator that drifts in a rollout, breaks a law the solver kept, or is asked about a regime it never saw. Its counterpart in the inference stack is the amortized posterior.

**Level page.** [The emulator: the model stack's Replace tier](#model-stack-emulator) opens this level: the emulator written as an operator beside the ODESolve it replaces, what it stands in for (a part, a step, a run, an output) against how it earns our trust (more runs, its own errors, what we know, a spread), the emulator inside an inference, when it pays, and the two examples there and back.
