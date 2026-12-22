---
title: "Four stacks, two routes"
subtitle: "GeoStack · lens 3 · the four stacks"
short_title: "Overview: four stacks, two routes"
description: "The overview of the mathematical modelling lens's stacks: the model, inference, evaluation and decision stacks in three tiers, two routes to one model, and the joint, the assumption ladder and the model anatomy where they meet."
label: "three-stacks"
date: "2026-12-20"
---

+++ {"part": "abstract"}

A model is fitted and judged as well as written down. This page lays out four peer stacks, the **model stack**, the **inference stack**, the **evaluation stack** and the **decision stack**, each in three tiers: **Spec**, what is assumed before anything runs; **Execute**, the solve that runs every time; and **Replace**, what is learned once to stand in for the solve. The model stack can be built by two routes, [Gupta's hypothesis ladder](#model-stack-theory-first) from the physics down and [jejjohnson's game of dependencies](#model-stack-data-first) from the data up, each on a page of its own, and both end in the same model anatomy, written here. [The model stack](#model-stack) opens each level into a page; the [execute loop](#execute-loop) and the [membership tests](#membership-tests) serve all four stacks.

+++

(model-stack-what-the-lenses-already-say)=
## What the lenses already say

**The ladder is already there.** The [modelling cycle](#lens-mathematical-modelling) sends a systematic misfit to the outer loop, and the [outer loop](#outer-loop) climbs Gupta's ladder: [diagnose](#lens-mathematical-modelling-diagnose) a misfit with Gupta's two failures, then [four inferences](#lens-mathematical-modelling-revise) that infer each rung from data. The [cost plane](#cost-plane) says how cheaply each candidate can be run. The ladder itself has [a page of its own](#model-stack-theory-first), with each rung on its own, the stack's libraries and the applications' choices on each rung, and the running examples taken down it and back up.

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

**In the model stack, Spec is [Gupta's four layers](#model-stack-theory-first).** Conservation laws, architecture, process law and uncertainty say what we assume about the system, from the widest commitment to the narrowest. None of them costs anything to run; each one rules out trajectories.

**Execute is the solve.** It turns the Spec into a trajectory or an ensemble, and it is the only tier that costs compute every time the model runs. The lens says it is not a hypothesis: it is verified against the equations.

**Replace is the emulator.** $\hat{f}$ is trained once on runs of the solve and stands in for it. Unlike the solve it is a hypothesis again, scored against the solver it replaced, which is why it gets a tier of its own rather than a rung on the solve's ladder.

**The [inference stack](#inference-stack) has the same shape.** Its Spec says what we ask of the data: the target (which unknowns the data inform), the score (how a candidate is judged against the data) and the approximation (which family the answer is kept in). Its Execute tier is the inference solve, an optimiser, a filter or a sampler, and its Replace tier is the amortized posterior $q(\vect{x}, \gvect{\theta} \mid \vect{y}; \gvect{\nu})$, trained once on simulated pairs.

**So does the evaluation stack.** [Its Spec](#evaluation-stack) says how the result is judged: the quantity, the condition the cases are drawn under, the reference they are held against, the metric and the attribution of the verdict to the levels of the model stack. Its Execute tier is the evaluation solve, an average over test cases, and its Replace tier is a proxy score that stands in for it.

**And so does the decision stack.** [Its Spec](#decision-stack) says what is done with the belief: the utility (what a good outcome costs or earns), the action (which factor of the joint it enters) and the planning approximation (how much of the belief the planner carries). Its Execute tier is the planning solve, and its Replace tier is a learned policy. It is the only stack in which part of the input is chosen rather than given, which is what closes the modelling cycle into a digital twin.

**Which tier and which stack a component belongs to is a test.** The [membership tests](#membership-tests) give one question per tier and one per level, and run seven awkward cases through them.

(three-stacks-two-routes-to-one-model)=
## Two routes to one model

**Gupta's route and jejjohnson's game climb the same ladder.** [Gupta's hypothesis ladder](#model-stack-theory-first), the theory-first route, decides the rungs from physics, from the top of the stack down. [jejjohnson's game of dependencies](#model-stack-data-first), the data-first route, decides them from the data, adding a dependency only when the data show it. Each has a page of its own; they meet on the same factorised joint, written below.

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

**Start from the joint, not from an equation.** jejjohnson's [game of dependencies](#model-stack-data-first) is the backbone of the stack. Every model is the joint after some rungs of a ladder of assumptions. Gupta's levels are not terms in an equation; they are who owns each rung, and properties of the drift $F$, the noise rate $\mat{L}$ and the state $\vect{x}$. A drift that is a sum of parts is a convention of the process law, not a rung. The three sections below write the joint, the ladder and the model anatomy where it ends; each level page says which rungs it owns, and carries a short paragraph from the data side.

(model-stack-data-first-start-from-the-joint)=
### Start from the joint

**Nothing is assumed until the joint is factorised.** With states $\vect{x}_{0:T}$, observations $\vect{y}_{1:T}$, parameters $\gvect{\theta}$ and forcing $\vect{u}_{0:T}$, the whole model is one distribution:

*The joint*

$$
p(\vect{x}_{0:T}, \vect{y}_{1:T}, \gvect{\theta} \mid \vect{u}_{0:T})
$$

Here $\gvect{\theta}$ stands for every static parameter, both the closure's $\gvect{\theta}$ and the sources' $\vect{w}$, which the model anatomy below writes apart. The chain rule rewrites it without losing anything: each state given all that came before, each observation given everything.

*The chain rule, still exact*

$$
\begin{aligned} p(\vect{x}_{0:T}, \vect{y}_{1:T}, \gvect{\theta} \mid \vect{u}_{0:T}) &= p(\gvect{\theta} \mid \vect{u}_{0:T}) && \text{parameters} \\ &\times p(\vect{x}_0 \mid \gvect{\theta}, \vect{u}_{0:T}) && \text{initial state} \\ &\times \prod_{t=0}^{T-1} p(\vect{x}_{t+1} \mid \vect{x}_{0:t}, \vect{u}_{0:T}, \gvect{\theta}) && \text{transitions} \\ &\times \prod_{t=1}^{T} p(\vect{y}_t \mid \vect{x}_{0:T}, \vect{y}_{1:t-1}, \vect{u}_{0:T}, \gvect{\theta}) && \text{observations} \end{aligned}
$$

Every factor still sees the whole forcing record. **The first rung is about the forcing.** Taking it as exogenous and non-anticipating drops $\vect{u}$ from the parameters, the initial state and the observations, and keeps only the past forcing $\vect{u}_{0:t}$ in each transition; it is an assumption, not a consequence of the chain rule, and it fails where the state feeds back on what was called forcing (a coupled ocean and atmosphere). Every equation a model is usually written as, a 4D-Var cost, a Kalman filter, a QG run, a sum of tendencies, is this joint after that rung and some rungs of the ladder below.

(model-stack-data-first-the-assumption-ladder)=
### The assumption ladder

:::{figure}
:label: fig-model-stack-assumption-ladder
:no-subfigures:

```{image} ../../images/lens_model_stack/assumption_ladder-light.svg
:class: gs-only-light
:alt: The assumption ladder. The joint distribution of states, observations and parameters given the forcing assumes nothing, and the chain rule factorises it exactly. The game of dependencies makes two assumptions: exogenous forcing, so the state does not drive what is called forcing, and observations that depend only on the current state. It stops there, with each state given its whole past. Below, three later choices, each optional and in any order: parameters fixed in time, how much past the transition reads (a window, Markov, or an augmented state), and continuous time. Each names what it throws away, the move of the game it belongs to and the level that owns it.
```

```{image} ../../images/lens_model_stack/assumption_ladder-dark.svg
:class: gs-only-dark
:alt: The assumption ladder. The joint distribution of states, observations and parameters given the forcing assumes nothing, and the chain rule factorises it exactly. The game of dependencies makes two assumptions: exogenous forcing, so the state does not drive what is called forcing, and observations that depend only on the current state. It stops there, with each state given its whole past. Below, three later choices, each optional and in any order: parameters fixed in time, how much past the transition reads (a window, Markov, or an augmented state), and continuous time. Each names what it throws away, the move of the game it belongs to and the level that owns it.
```

The assumption ladder, drawn generically. The joint assumes nothing and the chain rule only rewrites it. The game makes two assumptions (orange): exogenous forcing, in its dynamic move, and observations that depend only on the current state, in its latent move. Its dynamic move ends there, with each state given its whole past. The rest are later choices, each optional and in any order, each owned by a level of the stack and tied to a move of the game. A model is the set of choices it made and why.
:::

**What the ladder is for.** Every model usually written as an equation (a 4D-Var cost, a Kalman filter, a QG run) is the joint after some of these choices, and each choice throws something away. The ladder names them, so that a model can be read as the list of what it assumed, and a failure traced to the choice that caused it. The game reaches the same joint from the data side and stops at the general form; the choices below are made later, when the data or the physics call for them.

**Exogenous forcing: the state does not drive the forcing.** It drops $\vect{u}$ from the parameters, the initial state and the observations, and keeps only the past forcing in each transition. It fails where the state feeds back on what was called forcing (a coupled ocean and atmosphere); then the variable belongs in $\vect{x}$, the architecture's choice of state.

**Observations: each depends only on the current state.** $p(\vect{y}_t \mid \vect{x}_{0:T}, \vect{y}_{1:t-1}) = p(\vect{y}_t \mid \vect{x}_t, \gvect{\theta})$. The game's latent move, written per time, so the game has already made it. It fails when errors are correlated in time (an altimeter's orbit error along a pass) or the instrument integrates over a window. $H_\text{UN}$ owns it, and $I_\text{score}$ reads it as the likelihood.

**Static parameters: $\gvect{\theta}$, not $\gvect{\theta}_t$.** The grouped move of jejjohnson's game, fully pooled across times. It fails for a drag that changes with the season or a source that switches on and off.

**Memory: how much of the past the transition reads.** A window $\mathcal{T}_x^{(w)}$ of recent states, one state (Markov), or one state of a larger $\vect{x}$ that carries the past. Markov is true only when $\vect{x}$ is the full state; [Mori–Zwanzig](#model-stack-architecture-markov-and-what-coarse-graining-leaves-behind) says why it is the architecture's choice, not a free one.

**Continuous time: an SDE.** $\mathrm{d}\vect{x} = F(\vect{x}, \vect{u}, \gvect{\theta}, t) \mathrm{d}t + \mat{L}(\vect{x}, \gvect{\theta}) \mathrm{d}\vect{b}$, with a drift $F$, a noise rate $\mat{L}$ of any form and a Brownian motion $\vect{b}$, and the step $\Delta t$ left to the solve. It assumes the state moves smoothly, up to a Brownian noise.

**A drift that is a sum of parts is a convention, not a rung.** Writing $F = f(\vect{x}) + p(\vect{x}; \gvect{\theta}) + S(\vect{u}; \vect{w})$ with a constant noise amplitude is what `sesmax-param` chooses. It is convenient, because one part can be swapped and the rest kept, and it is a strong assumption about the form of $F$: an eddy viscosity sits inside an operator, multiplicative noise scales the tendency, wind stress enters through a boundary. It belongs to the process law, and the [process-law page](#model-stack-process-law) keeps it as one convention among others; the [model anatomy](#model-stack-data-first-the-general-form-the-model-anatomy) below writes the parts without it.

(model-stack-data-first-the-general-form-the-model-anatomy)=
### The general form: the model anatomy

**The ladder ends, for most geophysical models, in a set of parts rather than one equation.** After the joint and the rungs a model chose, what is left to specify is its anatomy: a tendency, constraints, boundaries, an initial state and an observation. Nobody knows the true one; every model is a guess at each line.

*The model anatomy: the general form we never know exactly*

$$
\begin{aligned} \partial_t \vect{x} &= f(\vect{x}) && \text{drift: resolved dynamics} \\ &+ p(\vect{x}, \vect{x}_{\lt t}, \vect{u}; \gvect{\theta}) && \text{drift: closure} \\ &+ S(\vect{x}, \vect{u}; \vect{w}) && \text{drift: sources} \\ &+ \int_0^t K(\vect{x}(t - \tau), \tau) \mathrm{d}\tau && \text{drift: memory} \\ \vect{x}_t &\sim p(\vect{x}_t \mid \vect{x}_{\lt t}, \vect{u}, \gvect{\theta}, \vect{w}) && \text{transition} \\ c_\text{eq}(\vect{x}) &= \vect{0} && \text{constraints} \\ c_\text{ineq}(\vect{x}) &\le \vect{0} && \text{inequalities} \\ B(\vect{x}) &= b(\vect{u}) \text{ on } \partial \Omega && \text{boundaries} \\ \vect{x}_0 &\sim p(\vect{x}_0) && \text{initial state} \\ \vect{y}_t &\sim p(\vect{y}_t \mid \vect{x}_t, \gvect{\theta}) && \text{observation} \\ (\gvect{\theta}, \vect{w}) &\sim p(\gvect{\theta}, \vect{w}) && \text{parameters} \end{aligned}
$$ (eq-model-stack-anatomy)

Here $\vect{x}$ is the state on the architecture's grid, $\vect{x}_{\lt t}$ its history, $\vect{u}$ the forcing, $\gvect{\theta}$ and $\vect{w}$ parameters ($\gvect{\theta}$ includes those of the observation model), $f$ the resolved dynamics, $p$ the closure, $S$ the sources and sinks, $K$ a memory kernel, $c_\text{eq}$ the constraints, $c_\text{ineq}$ the inequalities (positivity, bounds, written as $c_\text{ineq} \le 0$), and $B$ and $b$ the boundary operator and its data on the boundary $\partial \Omega$. A $p$ with a bar is a density; the closure $p$ has a semicolon. The first four lines are the drift $F$, the deterministic part, and the pluses in it are bookkeeping, not a claim: any part may sit inside another (a closure inside an operator), and a coupled model is two of these exchanging fluxes through their boundaries. The transition is the distribution of the next state given the past, built around one step of the drift's solve; the observation is a likelihood, built around an observation operator $h$ when there is one. Neither is additive or Gaussian in general. Two common choices are examples, not the form: an additive model error, $\vect{x}_t = \mathcal{M}_{\Delta t}(\vect{x}_{t-1}) + \gvect{\eta}_t$ with $\gvect{\eta}_t \sim \mathcal{N}(\vect{0}, \gmat{\Sigma}_\eta)$, which makes the transition a Gaussian centred on the solve with covariance $\gmat{\Sigma}_\eta$; and an additive observation error, $\vect{y}_t = h(\vect{x}_t) + \gvect{\varepsilon}_t$. A deterministic model is the transition that puts all its mass on the solve. It is a checklist of what a model must say, not a formula to fill in.

**Each part has an owner.** The levels of the stack are not terms in this system; they are who decides each part, and which rungs of the ladder that decision climbs.

| Part | Its form | Owned by |
|---|---|---|
| resolved dynamics | $f(\vect{x})$ | $H_\text{CL}$, $H_\text{SA}$ |
| closure | $p(\vect{x}, \vect{x}_{\lt t}, \vect{u}; \gvect{\theta})$ | $H_\text{PP}$ |
| sources and sinks | $S(\vect{x}, \vect{u}; \vect{w})$, may read the state | the inputs $U$; where they enter, $H_\text{PP}$ |
| memory | $\int_0^t K \mathrm{d}\tau$ | $H_\text{SA}$ decides if it is needed (Mori–Zwanzig); $H_\text{PP}$ its form |
| transition | $p(\vect{x}_t \mid \vect{x}_{\lt t}, \vect{u}, \gvect{\theta}, \vect{w})$, around the drift's solve | $H_\text{UN}$ (its spread); the solve (its centre); its numerical error, the solve |
| constraints | $c_\text{eq}(\vect{x}) = \vect{0}$ | $H_\text{CL}$ |
| inequalities | $c_\text{ineq}(\vect{x}) \le \vect{0}$ | $H_\text{CL}$ |
| boundaries | $B(\vect{x}) = b(\vect{u})$ on $\partial \Omega$ | $H_\text{SA}$ (the domain); how forcing enters, $H_\text{PP}$ |
| initial state | $\vect{x}_0 \sim p(\vect{x}_0)$ | $H_\text{UN}$ (its prior); $I_\text{target}$ |
| observation | $p(\vect{y}_t \mid \vect{x}_t, \gvect{\theta})$, a likelihood | $H_\text{UN}$, read by $I_\text{score}$ |
| parameters | $p(\gvect{\theta}, \vect{w})$ | $H_\text{UN}$; their layout, $H_\text{SA}$ |
| coupling | two states exchanging fluxes | $H_\text{SA}$ (the coupling dial) |

The [process-law page](#model-stack-process-law-when-the-parts-do-not-add) takes the four-term form of `sesmax-param` as one convention, beside four cases that do not fit it.

(model-stack-where-the-stacks-touch)=
## Where the stacks touch

**Spec to Spec: the noise model is the likelihood.** $H_\text{UN}$ writes down the noise and the priors that the inference stack's score reads, so the two levels are revised together. And the [evaluation stack's quantities](#evaluation-stack-quantity) are judged against what the system is assumed to conserve: a quantity that $H_\text{CL}$ or $H_\text{SA}$ forces is where emergent skill comes from.

**Execute to Execute: nested loops.** The evaluation solve runs one estimate per test case, the inference solve runs the model solve once per iteration, and a gradient method runs its adjoint too, so one evaluated design point costs about M × N forward and adjoint runs. When the result is acted on, the planning solve sits between the first two: it imagines K futures at every step, each an estimate. Each Replace tier removes one factor. The four ways out of that product are the [cost plane](#cost-plane).

The [execute loop](#execute-loop) draws the nested loops, says why their product is wall ② of the cost plane, and lays out the four ways out of it.
