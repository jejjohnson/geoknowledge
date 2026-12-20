---
title: "Three stacks, two routes"
subtitle: "GeoStack · lens 3 · the three stacks"
short_title: "Overview: three stacks, two routes, Gupta's ladder"
description: "The overview of the mathematical modelling lens's stacks: the model, inference and evaluation stacks in three tiers, two routes to one model, the model anatomy, and Gupta's hypothesis ladder."
label: "three-stacks"
date: "2026-12-20"
---

+++ {"part": "abstract"}

A model is fitted and judged as well as written down. This page lays out three peer stacks, the **model stack**, the **inference stack** and the **evaluation stack**, each in three tiers: **Spec**, what is assumed before anything runs; **Execute**, the solve that runs every time; and **Replace**, what is learned once to stand in for the solve. The model stack can be built by two routes, Gupta's hypothesis ladder from the physics down and jejjohnson's game of dependencies from the data up, and both end in the same model anatomy. [The model stack](#model-stack) opens each level into a page; the [execute loop](#execute-loop) and the [membership tests](#membership-tests) serve all three stacks.

+++

(model-stack-what-the-lenses-already-say)=
## What the lenses already say

**The ladder is already there.** [The ladder itself](#lens-mathematical-modelling-ladder), built top down and revised bottom up, with the stack's libraries on each rung. [Each rung in three of the applications](#lens-mathematical-modelling-each-rung-in-three-of-the-applications): ocean and DA, remote sensing, sources, with class names. [Architecture is more than resolution](#lens-mathematical-modelling-architecture-is-more-than-resolution), and [heterogeneity: resolve, classify or integrate](#lens-mathematical-modelling-heterogeneity-resolve-classify-or-integrate). And [The four steps](#lens-mathematical-modelling-revise) that infer each rung from data, and [diagnose, then revise](#lens-mathematical-modelling-diagnose), with Gupta's two failures.

What it does not have is a way to go deeper into one rung (what the choices are inside it, where machine learning enters, and how to tell whether a richer choice paid for itself), or a place for the inference and the evaluation that every rung is fitted and judged by. The three stacks are both.

(model-stack-three-stacks-three-tiers)=
## Three stacks, three tiers

(fig-model-stack-three-stacks)=
::::{div}
:class: gs-figure

:::{div}
:class: gs-scroll

```{image} ../../images/lens_model_stack/three_stacks-light.svg
:class: gs-only-light
:alt: Three stacks side by side, each in three tiers. Spec: the model stack has conservation laws, architecture, process law and uncertainty; the inference stack has the target, the score and the approximation; the evaluation stack has the quantity, the condition, the reference, the metric and the attribution. Execute: the model solve, the inference solve and the evaluation solve; the evaluation solve calls the inference solve once per test case, and the inference solve calls the model solve N times. Replace: the emulator, the amortized posterior and the proxy score.
```

```{image} ../../images/lens_model_stack/three_stacks-dark.svg
:class: gs-only-dark
:alt: Three stacks side by side, each in three tiers. Spec: the model stack has conservation laws, architecture, process law and uncertainty; the inference stack has the target, the score and the approximation; the evaluation stack has the quantity, the condition, the reference, the metric and the attribution. Execute: the model solve, the inference solve and the evaluation solve; the evaluation solve calls the inference solve once per test case, and the inference solve calls the model solve N times. Replace: the emulator, the amortized posterior and the proxy score.
```
:::

:::{div}
:class: gs-figcap
The three stacks, each in three tiers, drawn generically. Spec fixes what is assumed before anything runs, Execute is what runs every time, Replace is what is learned or chosen once to stand in for Execute. The three Execute tiers are nested: evaluating one design point runs M estimates, and each estimate runs the model N times.
:::
::::

**In the model stack, Spec is Gupta's four layers.** Conservation laws, architecture, process law and uncertainty say what we assume about the system, from the widest commitment to the narrowest. None of them costs anything to run; each one rules out trajectories.

**Execute is the solve.** It turns the Spec into a trajectory or an ensemble, and it is the only tier that costs compute every time the model runs. The lens says it is not a hypothesis: it is verified against the equations.

**Replace is the emulator.** $\hat{f}$ is trained once on runs of the solve and stands in for it. Unlike the solve it is a hypothesis again, scored against the solver it replaced, which is why it gets a tier of its own rather than a rung on the solve's ladder.

**The [inference stack](#inference-stack) has the same shape.** Its Spec says what we ask of the data: the target (which unknowns the data inform), the score (how a candidate is judged against the data) and the approximation (which family the answer is kept in). Its Execute tier is the inference solve, an optimiser, a filter or a sampler, and its Replace tier is the amortized posterior $q(\cdot \mid \vect{y}; \gvect{\nu})$, trained once on simulated pairs.

**So does the evaluation stack.** [Its Spec](#evaluation-stack) says how the result is judged: the quantity, the condition the cases are drawn under, the reference they are held against, the metric and the attribution of the verdict to the levels of the model stack. Its Execute tier is the evaluation solve, an average over test cases, and its Replace tier is a proxy score that stands in for it.

**Which tier and which stack a component belongs to is a test.** The [membership tests](#membership-tests) give one question per tier and one per level, and run seven awkward cases through them.

(three-stacks-two-routes-to-one-model)=
## Two routes to one model

**Gupta's route and jejjohnson's game climb the same ladder.** Gupta's levels decide the rungs from physics, from the top of the stack down. [jejjohnson's game of dependencies](#model-stack-data-first) ([the original](https://jejjohnson.github.io/research_journal_v2/geo-toc-god/)) decides them from the data, adding a dependency only when the data show it. They meet on the same factorised joint.

(fig-model-stack-two-routes)=
::::{div}
:class: gs-figure

:::{div}
:class: gs-scroll

```{image} ../../images/lens_model_stack/two_routes-light.svg
:class: gs-only-light
:alt: Two routes through the model stack. On the left, from physics, top-down, after Gupta: conservation, architecture, process law, uncertainty. On the right, from data, bottom-up, the game of dependencies: a density of the data, pooling, conditioning on time and space, dynamics, then covariates. Both arrive at the same factorised joint in the middle: each state given its past, the forcing and the parameters; each observation given its state; and a prior on the parameters.
```

```{image} ../../images/lens_model_stack/two_routes-dark.svg
:class: gs-only-dark
:alt: Two routes through the model stack. On the left, from physics, top-down, after Gupta: conservation, architecture, process law, uncertainty. On the right, from data, bottom-up, the game of dependencies: a density of the data, pooling, conditioning on time and space, dynamics, then covariates. Both arrive at the same factorised joint in the middle: each state given its past, the forcing and the parameters; each observation given its state; and a prior on the parameters.
```
:::

:::{div}
:class: gs-figcap
Two routes through the model stack, drawn generically. Gupta's builds down from what the system must obey; jejjohnson's game builds up from what the data depend on. Both end at the same factorised joint, with the physicist's letters x and u standing for jejjohnson's z and covariates x; how far down the ladder each goes is a choice.
:::
::::

**Start from the joint, not from an equation.** jejjohnson's [game of dependencies](#model-stack-data-first) is the backbone of the stack. Every model is the joint $p(\vect{x}_{0:T}, \vect{y}_{1:T}, \gvect{\theta} \mid \vect{u}_{0:T})$ after some rungs of a ladder of assumptions: the chain rule (still exact), then Markov, observations that depend only on the current state, static parameters, continuous time, and only last a drift that is a sum of parts. Gupta's levels are not terms in an equation; they are who owns each rung, and properties of the drift $F$, the noise $G$ and the state $\vect{x}$.

The figure is [drawn on the game-of-dependencies page](#fig-model-stack-assumption-ladder).

**Markov is the architecture's rung.** Coarse-grain a Markov system and Mori–Zwanzig gives the resolved state a memory and a noise; so $H_\text{SA}$, by choosing what is resolved, also chooses whether the next state needs only this one. Each level below says which rungs it owns, and carries a short paragraph from the data side.

(three-stacks-the-model-anatomy)=
## The model anatomy

**The ladder ends in an anatomy, not an equation.** What a model must still specify is a tendency, constraints, boundaries, an initial state and an observation, each part owned by a level. It is the equation we never know exactly, so the pages treat it as a checklist.

The anatomy is written out as {eq}`eq-model-stack-anatomy` on the [game-of-dependencies page](#model-stack-data-first-the-general-form-the-model-anatomy), with its symbols and a table of which level owns each part.

(three-stacks-gupta-s-hypothesis-ladder)=
## Gupta's hypothesis ladder

**Gupta's ladder is the model stack's Spec tier.** {cite:t}`gupta2017horton` writes a model as a stack of hypotheses, from the widest commitment to the narrowest: the [conservation laws](#model-stack-conservation) ($H_\text{CL}$), the [system architecture](#model-stack-architecture) ($H_\text{SA}$), the [process law](#model-stack-process-law) ($H_\text{PP}$) and the [uncertainty](#model-stack-uncertainty) ($H_\text{UN}$). Under them sit [the solve](#model-stack-solve), which runs them, and [the emulator](#model-stack-emulator), which replaces the solve. The lens states [the ladder itself](#lens-mathematical-modelling-ladder); the two figures draw it: each layer narrowing the trajectories a model allows, and the two ways a rung fails.

(fig-model-stack-gupta-stack)=
::::{div}
:class: gs-figure

:::{div}
:class: gs-scroll

```{image} ../../images/lens_model_stack/gupta_stack-light.svg
:class: gs-only-light
:alt: Gupta's stack of hypotheses: conservation laws, system architecture, process parameterization, uncertainty, then the solve. Each layer narrows the band of trajectories the model allows, and the solve turns what is left into one trajectory or an ensemble.
```

```{image} ../../images/lens_model_stack/gupta_stack-dark.svg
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

```{image} ../../images/lens_model_stack/three_ensembles-light.svg
:class: gs-only-light
:alt: Three ensembles against the same data. A good model converges around the data. An over-constrained model is narrow and misses the data. An under-constrained model is so wide the data cannot narrow it.
```

```{image} ../../images/lens_model_stack/three_ensembles-dark.svg
:class: gs-only-dark
:alt: Three ensembles against the same data. A good model converges around the data. An over-constrained model is narrow and misses the data. An under-constrained model is so wide the data cannot narrow it.
```
:::

:::{div}
:class: gs-figcap
The two ways a rung fails, after {cite:t}`gupta2017horton`, drawn qualitatively. Most real models are some of both.
:::
::::

**Each level opens into a page.** Every level page has the same zoom: a ladder of choices, a learnable version, an error-against-cost front and Gupta's two failures, on the same two running examples, sea-surface height and a methane plume. [The model stack](#model-stack) lays the levels side by side.

(model-stack-where-the-stacks-touch)=
## Where the stacks touch

**Spec to Spec: the noise model is the likelihood.** $H_\text{UN}$ writes down the noise and the priors that the inference stack's score reads, so the two levels are revised together. And the [evaluation stack's quantities](#evaluation-stack-quantity) are judged against what the system is assumed to conserve: a quantity that $H_\text{CL}$ or $H_\text{SA}$ forces is where emergent skill comes from.

**Execute to Execute: three nested loops.** The evaluation solve runs one estimate per test case, the inference solve runs the model solve once per iteration, and a gradient method runs its adjoint too, so one evaluated design point costs about M × N forward and adjoint runs. Each Replace tier removes one factor. The four ways out of that product are the lens's cost plane.

The [execute loop](#execute-loop) draws the three nested loops, says why their product is wall ② of the cost plane, and lays out the four ways out of it.
