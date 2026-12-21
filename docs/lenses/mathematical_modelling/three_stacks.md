---
title: "Four stacks, two routes"
subtitle: "GeoStack · lens 3 · the four stacks"
short_title: "Overview: four stacks, two routes, Gupta's ladder"
description: "The overview of the mathematical modelling lens's stacks: the model, inference, evaluation and decision stacks in three tiers, two routes to one model, the model anatomy, and Gupta's hypothesis ladder."
label: "three-stacks"
date: "2026-12-20"
---

+++ {"part": "abstract"}

A model is fitted and judged as well as written down. This page lays out four peer stacks, the **model stack**, the **inference stack**, the **evaluation stack** and the **decision stack**, each in three tiers: **Spec**, what is assumed before anything runs; **Execute**, the solve that runs every time; and **Replace**, what is learned once to stand in for the solve. The model stack can be built by two routes, Gupta's hypothesis ladder from the physics down and jejjohnson's game of dependencies from the data up, and both end in the same model anatomy. [The model stack](#model-stack) opens each level into a page; the [execute loop](#execute-loop) and the [membership tests](#membership-tests) serve all four stacks.

+++

(model-stack-what-the-lenses-already-say)=
## What the lenses already say

**The ladder is already there.** The [modelling cycle](#lens-mathematical-modelling) sends a systematic misfit to the outer loop, and the [outer loop](#outer-loop) climbs Gupta's ladder: [diagnose](#lens-mathematical-modelling-diagnose) a misfit with Gupta's two failures, then [four inferences](#lens-mathematical-modelling-revise) that infer each rung from data. The [cost plane](#cost-plane) says how cheaply each candidate can be run. The ladder itself is [below](#lens-mathematical-modelling-ladder), with the stack's libraries and the applications' choices on each rung.

What it does not have is a way to go deeper into one rung (what the choices are inside it, where machine learning enters, and how to tell whether a richer choice paid for itself), or a place for the inference and the evaluation that every rung is fitted and judged by, and for the decisions it is used for. The four stacks are both.

(model-stack-three-stacks-three-tiers)=
## Four stacks, three tiers

:::{figure}
:label: fig-model-stack-three-stacks
:no-subfigures:

```{image} ../../images/lens_model_stack/four_stacks-light.svg
:class: gs-only-light
:alt: Four stacks side by side, each in three tiers. Spec: the model stack has conservation, architecture, process law and uncertainty; the inference stack has the target, the score and the approximation; the evaluation stack has the quantity, the condition, the reference, the metric and the attribution; the decision stack has the utility, the action and the planning approximation. Execute: the model, inference, evaluation and planning solves; the evaluation solve runs the planning solve over M scenarios, the planning solve imagines K futures, each running the inference solve, which runs the model N times. Replace: the emulator, the amortized posterior, the proxy score and the learned policy.
```

```{image} ../../images/lens_model_stack/four_stacks-dark.svg
:class: gs-only-dark
:alt: Four stacks side by side, each in three tiers. Spec: the model stack has conservation, architecture, process law and uncertainty; the inference stack has the target, the score and the approximation; the evaluation stack has the quantity, the condition, the reference, the metric and the attribution; the decision stack has the utility, the action and the planning approximation. Execute: the model, inference, evaluation and planning solves; the evaluation solve runs the planning solve over M scenarios, the planning solve imagines K futures, each running the inference solve, which runs the model N times. Replace: the emulator, the amortized posterior, the proxy score and the learned policy.
```

The four stacks, each in three tiers, drawn generically. Spec fixes what is assumed before anything runs, Execute is what runs every time, Replace is what is learned or chosen once to stand in for Execute. The Execute tiers are nested: evaluating a policy runs $M$ scenarios, each step of a scenario plans over $K$ imagined futures, and each future runs an estimate of $N$ model runs; with the action fixed, the decision ring drops out and an evaluation runs $M$ estimates directly.
:::

**In the model stack, Spec is Gupta's four layers.** Conservation laws, architecture, process law and uncertainty say what we assume about the system, from the widest commitment to the narrowest. None of them costs anything to run; each one rules out trajectories.

**Execute is the solve.** It turns the Spec into a trajectory or an ensemble, and it is the only tier that costs compute every time the model runs. The lens says it is not a hypothesis: it is verified against the equations.

**Replace is the emulator.** $\hat{f}$ is trained once on runs of the solve and stands in for it. Unlike the solve it is a hypothesis again, scored against the solver it replaced, which is why it gets a tier of its own rather than a rung on the solve's ladder.

**The [inference stack](#inference-stack) has the same shape.** Its Spec says what we ask of the data: the target (which unknowns the data inform), the score (how a candidate is judged against the data) and the approximation (which family the answer is kept in). Its Execute tier is the inference solve, an optimiser, a filter or a sampler, and its Replace tier is the amortized posterior $q(\vect{x}, \gvect{\theta} \mid \vect{y}; \gvect{\nu})$, trained once on simulated pairs.

**So does the evaluation stack.** [Its Spec](#evaluation-stack) says how the result is judged: the quantity, the condition the cases are drawn under, the reference they are held against, the metric and the attribution of the verdict to the levels of the model stack. Its Execute tier is the evaluation solve, an average over test cases, and its Replace tier is a proxy score that stands in for it.

**And so does the decision stack.** [Its Spec](#decision-stack) says what is done with the belief: the utility (what a good outcome costs or earns), the action (which factor of the joint it enters) and the planning approximation (how much of the belief the planner carries). Its Execute tier is the planning solve, and its Replace tier is a learned policy. It is the only stack in which part of the input is chosen rather than given, which is what closes the modelling cycle into a digital twin.

**Which tier and which stack a component belongs to is a test.** The [membership tests](#membership-tests) give one question per tier and one per level, and run seven awkward cases through them.

(three-stacks-two-routes-to-one-model)=
## Two routes to one model

**Gupta's route and jejjohnson's game climb the same ladder.** Gupta's levels decide the rungs from physics, from the top of the stack down. [jejjohnson's game of dependencies](#model-stack-data-first) ([the original](https://jejjohnson.github.io/research_journal_v2/geo-toc-god/)) decides them from the data, adding a dependency only when the data show it. They meet on the same factorised joint.

:::{figure}
:label: fig-model-stack-two-routes
:no-subfigures:

```{image} ../../images/lens_model_stack/two_routes-light.svg
:class: gs-only-light
:alt: Two routes through the model stack. On the left, from physics, top-down, after Gupta: conservation, architecture, process law, uncertainty. On the right, from data, bottom-up, the game of dependencies: a parametric density, a latent, groups, conditioning on time, space and covariates, then dynamics. Both arrive at the same factorised joint in the middle: each state given its past, the forcing and the parameters; each observation given its state; and a prior on the parameters.
```

```{image} ../../images/lens_model_stack/two_routes-dark.svg
:class: gs-only-dark
:alt: Two routes through the model stack. On the left, from physics, top-down, after Gupta: conservation, architecture, process law, uncertainty. On the right, from data, bottom-up, the game of dependencies: a parametric density, a latent, groups, conditioning on time, space and covariates, then dynamics. Both arrive at the same factorised joint in the middle: each state given its past, the forcing and the parameters; each observation given its state; and a prior on the parameters.
```

Two routes through the model stack, drawn generically. Gupta's builds down from what the system must obey; jejjohnson's game builds up from what the data depend on. Both end at the same factorised joint, in the same letters: $\vect{x}$ the state, $\vect{u}$ the forcing, $\gvect{\theta}$ the parameters; how far down the ladder each goes is a choice. On the left, each level rules out trajectories the physics forbids; on the right, each move adds one dependency the data show. Neither route has to end in a sum.
:::

**Start from the joint, not from an equation.** jejjohnson's [game of dependencies](#model-stack-data-first) is the backbone of the stack. Every model is the joint $p(\vect{x}_{0:T}, \vect{y}_{1:T}, \gvect{\theta} \mid \vect{u}_{0:T})$ after some rungs of a ladder of assumptions: the chain rule (still exact), then exogenous forcing and observations that depend only on the current state, where the game stops, then later choices in any order: static parameters, how much memory, continuous time. A drift that is a sum of parts is a convention of the process law, not a rung. Gupta's levels are not terms in an equation; they are who owns each rung, and properties of the drift $F$, the noise rate $\mat{L}$ and the state $\vect{x}$.

The figure is [drawn on the game-of-dependencies page](#fig-model-stack-assumption-ladder).

**Markov is the architecture's rung.** Coarse-grain a Markov system and Mori–Zwanzig gives the resolved state a memory and a noise; so $H_\text{SA}$, by choosing what is resolved, also chooses whether the next state needs only this one. Each level below says which rungs it owns, and carries a short paragraph from the data side.

(three-stacks-the-model-anatomy)=
## The model anatomy

**The ladder ends in an anatomy, not an equation.** What a model must still specify is a tendency, constraints, boundaries, an initial state and an observation, each part owned by a level. It is the equation we never know exactly, so the pages treat it as a checklist.

The anatomy is written out as {eq}`eq-model-stack-anatomy` on the [game-of-dependencies page](#model-stack-data-first-the-general-form-the-model-anatomy), with its symbols and a table of which level owns each part.

(three-stacks-gupta-s-hypothesis-ladder)=
## Gupta's hypothesis ladder

**Gupta's ladder is the model stack's Spec tier.** {cite:t}`gupta2017horton` writes a model as a stack of hypotheses, from the widest commitment to the narrowest: the [conservation laws](#model-stack-conservation) ($H_\text{CL}$), the [system architecture](#model-stack-architecture) ($H_\text{SA}$), the [process law](#model-stack-process-law) ($H_\text{PP}$) and the [uncertainty](#model-stack-uncertainty) ($H_\text{UN}$). Under them sit [the solve](#model-stack-solve), which runs them, and [the emulator](#model-stack-emulator), which replaces the solve. The two figures draw it: each layer narrowing the trajectories a model allows, and the two ways a rung fails. The [ladder in the stack's libraries](#lens-mathematical-modelling-ladder) below puts the libraries on each rung, and [each rung in three of the applications](#lens-mathematical-modelling-each-rung-in-three-of-the-applications) names the choices the applications make there.

:::{figure}
:label: fig-model-stack-gupta-stack
:no-subfigures:

```{image} ../../images/lens_model_stack/gupta_stack-light.svg
:class: gs-only-light
:alt: Gupta's stack of hypotheses: conservation laws, system architecture, process parameterization, uncertainty, then the solve. Each layer narrows the band of trajectories the model allows, and the solve turns what is left into one trajectory or an ensemble.
```

```{image} ../../images/lens_model_stack/gupta_stack-dark.svg
:class: gs-only-dark
:alt: Gupta's stack of hypotheses: conservation laws, system architecture, process parameterization, uncertainty, then the solve. Each layer narrows the band of trajectories the model allows, and the solve turns what is left into one trajectory or an ensemble.
```

A model as a stack of hypotheses, after {cite:t}`gupta2017horton`. Each layer adds information by ruling out trajectories; uncertainty keeps the spread we cannot justify removing; the solve turns what is left into trajectories. Drawn qualitatively.
:::

:::{figure}
:label: fig-model-stack-three-ensembles
:no-subfigures:

```{image} ../../images/lens_model_stack/three_ensembles-light.svg
:class: gs-only-light
:alt: Three ensembles against the same data. A good model converges around the data. An over-constrained model is narrow and misses the data. An under-constrained model is so wide the data cannot narrow it.
```

```{image} ../../images/lens_model_stack/three_ensembles-dark.svg
:class: gs-only-dark
:alt: Three ensembles against the same data. A good model converges around the data. An over-constrained model is narrow and misses the data. An under-constrained model is so wide the data cannot narrow it.
```

The two ways a rung fails, after {cite:t}`gupta2017horton`, drawn qualitatively. Most real models are some of both. Dots are observations; the band is what the model allows after its hypotheses and their uncertainty.
:::

**Each level opens into a page.** Every level page has the same zoom: a ladder of choices, a learnable version, an error-against-cost front and Gupta's two failures, on the same two running examples, sea-surface height and a methane plume. [The model stack](#model-stack) lays the levels side by side.

(lens-mathematical-modelling-ladder)=
### The ladder in the stack's libraries

**Built from the top down, revised from the bottom up.** Each rung adds information by restricting the trajectories the model can make. A misfit is revised at the lowest rung that can explain it, and the loop climbs only when that rung cannot; that climb is the [outer loop](#outer-loop). The rungs are where the other lenses meet: the top two are [numerical-methods](#lens-numerical-methods) chapters 8 to 10, the next two are parts I and II of [scientific ML](#lens-scientific-ml), and the solution procedure is numerical methods again. The figure puts the stack's libraries on each rung.

:::::::{figure}
:label: fig-lens-mathematical-modelling-4
:class: gs-figure
:no-subfigures:

::::::{grid} 1
:::::{div}
:class: gs-flow gs-flow-levels gs-mm-ladder

:::{div}
:class: gs-flow-title
Built top down · revised bottom up
:::

::::{div}
:class: gs-mm-rungs

:::{div}
:class: gs-step gs-step-physics
<span class="gs-name">Conservation laws</span>{span .gs-tags .gs-lvl}`$H_\text{CL}$`<span class="gs-q">control volume, what is conserved</span><span class="gs-libs">geophysix · gridax terms</span><span class="gs-libs">sesmax · radtrax · plumax models</span>
:::

:::{div}
:class: gs-arrow
<span class="gs-arrow-label">restricts trajectories</span>
:::

:::{div}
:class: gs-step gs-step-physics
<span class="gs-name">System architecture</span>{span .gs-tags .gs-lvl}`$H_\text{SA}$<span class="gs-badge gs-mm-flag">4</span>`<span class="gs-q">scale, dimension, structure, classes</span><span class="gs-libs">gridax grids · layers, modes</span><span class="gs-libs">source and stability classes</span>
:::

:::{div}
:class: gs-arrow
:::

:::{div}
:class: gs-step gs-step-describe
<span class="gs-name">Process forms</span>{span .gs-tags .gs-lvl}`$H_\text{PP}$<span class="gs-badge gs-mm-flag">3</span>`<span class="gs-q">closures at the architecture's scale</span><span class="gs-libs">drag, diffusivity, plume rise</span><span class="gs-libs">geonnax · pyrox-gp functions</span>
:::

:::{div}
:class: gs-arrow
:::

:::{div}
:class: gs-step gs-step-fit
<span class="gs-name">Uncertainty</span>{span .gs-tags .gs-lvl}`$H_\text{UN}$`<span class="gs-q">inputs, structure, the data's errors</span><span class="gs-libs">radtrax NoiseModel · priors</span><span class="gs-libs">filterax model error</span>
:::

:::{div}
:class: gs-arrow
:::

:::{div}
:class: gs-step gs-step-plain gs-step-dashed
<span class="gs-name">Solution procedure</span><span class="gs-tags"><span class="gs-lvl">solve</span></span><span class="gs-q">verify it; it is not a hypothesis</span><span class="gs-libs">integrix · NM ch. 20–24</span>
:::

:::{div}
:class: gs-arrow
:::

:::{div}
:class: gs-step gs-step-fit
<span class="gs-name">Parameters and state</span>{span .gs-tags .gs-lvl}`$\gvect{\theta}, \vect{x}$`<span class="gs-q">the inner loop</span><span class="gs-libs">filterax · vardax · argminax</span>
:::

<span class="gs-mm-loop"><span class="gs-mm-loop-lab">revise upward, one rung at a time</span></span>
::::
:::::
::::::

Each rung holds the ones above it fixed. Inference gets harder going up: parameters and state are a search over values, process forms a search over equations, architecture a search over structures that the wrong closures confound. The outer loop's [four inferences](#lens-mathematical-modelling-revise) write each search as an equation. The solution procedure is dashed because it is verified, not inferred; unverified numerics look like structural error.
:::::::

(lens-mathematical-modelling-each-rung-in-three-of-the-applications)=
### Each rung in three of the applications

| Rung | Ocean and DA | Remote sensing | Sources |
|---|---|---|---|
| **Conservation laws** $H_\text{CL}$ | which equations: barotropic or baroclinic QG, shallow water, plane or sphere (`BarotropicQG`, `BaroclinicQG`, `NonlinearShallowWater2D`, `SphericalSWM`) | absorption only (`BeerLambert`), or scattering, or emission; what the column conserves | a steady plume, transient puffs or Eulerian transport (`GaussianPlume`, `GaussianPuff`, `EulerianDispersion`); mass balance for the IME (`IMEEstimate`) |
| **Architecture** $H_\text{SA}$ | resolution, eddy-permitting or resolving; how many layers (`StratificationProfile`), layers or modes (`ModalTransform`); closed basin or open boundaries | the column's layers (`layers_from_levels`, `afgl_us_standard`); the band set and spectral sampling; the footprint; per pixel or per scene; surface classes | point or area source (`GaussianSource`, `SurfaceFluxSource`); one source or many; stack height; a prescribed wind (`to_prescribed_wind`) or a coupled one |
| **Process forms** $H_\text{PP}$ | bottom drag linear or quadratic (`LinearDrag2D`, `QuadraticDrag2D`); harmonic or biharmonic viscosity (`gridax` `diffuse`, `biharmonic`); forcing as a field or a reduced basis (`BasisForcing`); a learned closure (`geonnax`) | the surface, Lambertian or a Legendre series in wavenumber (`Lambertian`, `PolynomialAlbedo`); the band form (`BandInstrument`); the line shape in the cross-section tables | the dispersion widths σ by Pasquill–Gifford or Briggs (`calculate_pg_dispersion`, `get_dispersion_params`); plume rise (`BriggsPlumeRise`); eddy diffusivity (`EddyDiffusivity`) |
| **Uncertainty** $H_\text{UN}$ | background and model error ($\gmat{\Sigma}_x$, $\gmat{\Sigma}_\eta$), observation and representativeness error ($\gmat{\Sigma}_\varepsilon$); ensembles in `filterax` | instrument noise (`NoiseModel`: `DiagonalNoise`, `SNRNoise`); the matched filter's background covariance; structured noise is a gap ([applications](#app-application-stack) note 6) | the wind's error; turbulence as a stochastic process (`OUTurbulence`); emission and population priors (`LognormalMark`, `LognormalParetoMark`); detection probability (`LogLogisticPOD`) |
| **Solution** `solve` | steppers and the elliptic solve (`integrix.march`, `gridax.solvers`) | spectral quadrature through the response matrix (`response_matrix`); Jacobians by autodiff | Eulerian resolution against the analytic plume; quadrature over a population (`integrix.expect`) |
| **Parameters, state** $\gvect{\theta}, \vect{x}$ | the initial state; drag, viscosity and wind amplitude (`SeasonalWindForcing`) | the column enhancement; albedo coefficients; the spectral shift δ (`BandInstrument`) | the emission rate $Q$ in kg h⁻¹ (`infer_emission_rate`); the source location; a wind scaling |

(model-stack-where-the-stacks-touch)=
## Where the stacks touch

**Spec to Spec: the noise model is the likelihood.** $H_\text{UN}$ writes down the noise and the priors that the inference stack's score reads, so the two levels are revised together. And the [evaluation stack's quantities](#evaluation-stack-quantity) are judged against what the system is assumed to conserve: a quantity that $H_\text{CL}$ or $H_\text{SA}$ forces is where emergent skill comes from.

**Execute to Execute: nested loops.** The evaluation solve runs one estimate per test case, the inference solve runs the model solve once per iteration, and a gradient method runs its adjoint too, so one evaluated design point costs about M × N forward and adjoint runs. When the result is acted on, the planning solve sits between the first two: it imagines K futures at every step, each an estimate. Each Replace tier removes one factor. The four ways out of that product are the [cost plane](#cost-plane).

The [execute loop](#execute-loop) draws the nested loops, says why their product is wall ② of the cost plane, and lays out the four ways out of it.
