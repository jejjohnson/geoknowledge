---
title: "The game of dependencies"
subtitle: "GeoStack · lens 3 · the model stack"
short_title: "The game of dependencies"
description: "jejjohnson's game of dependencies: start from the joint distribution of the data, add one dependency at a time, and read every model as the assumptions it climbed."
label: "model-stack-data-first"
date: "2026-12-20"
---

+++ {"part": "abstract"}

jejjohnson's game of dependencies ([research notebook](https://jejjohnson.github.io/research_journal_v2/geo-toc-god/)) starts from the raw joint distribution of the data and adds one dependency at a time. Read the other way, it is a ladder of assumptions: the joint assumes nothing, and every model is the set of rungs it climbed. Gupta's levels then say who owns each rung. This page is that ladder, with jejjohnson's equations for the moves, Mori–Zwanzig for why the Markov rung is not free, and sea-surface height walked through.

+++

(model-stack-data-first-start-from-the-joint)=
## Start from the joint

**Nothing is assumed until the joint is factorised.** With states $\vect{x}_{0:T}$, observations $\vect{y}_{1:T}$, parameters $\gvect{\theta}$ and forcing $\vect{u}_{0:T}$, the whole model is one distribution:

*The joint*

$$
p(\vect{x}_{0:T}, \vect{y}_{1:T}, \gvect{\theta} \mid \vect{u}_{0:T})
$$

Here $\gvect{\theta}$ stands for every static parameter, both the closure's $\gvect{\theta}$ and the sources' $\vect{w}$, which the model anatomy below writes apart. The chain rule rewrites it without losing anything: each state given all that came before, each observation given everything.

*The chain rule, still exact*

$$
p(\vect{x}_{0:T}, \vect{y}_{1:T}, \gvect{\theta} \mid \vect{u}_{0:T}) = p(\gvect{\theta} \mid \vect{u}_{0:T}) p(\vect{x}_0 \mid \gvect{\theta}, \vect{u}_{0:T}) \prod_{t=0}^{T-1} p(\vect{x}_{t+1} \mid \vect{x}_{0:t}, \vect{u}_{0:T}, \gvect{\theta}) \prod_{t=1}^{T} p(\vect{y}_t \mid \vect{x}_{0:T}, \vect{y}_{1:t-1}, \vect{u}_{0:T}, \gvect{\theta})
$$

Every factor still sees the whole forcing record. **The first rung is about the forcing.** Taking it as exogenous and non-anticipating drops $\vect{u}$ from the parameters, the initial state and the observations, and keeps only the past forcing $\vect{u}_{0:t}$ in each transition; it is an assumption, not a consequence of the chain rule, and it fails where the state feeds back on what was called forcing (a coupled ocean and atmosphere). Every equation a model is usually written as, a 4D-Var cost, a Kalman filter, a QG run, a sum of tendencies, is this joint after that rung and some rungs of the ladder below.

(model-stack-data-first-the-assumption-ladder)=
## The assumption ladder

(fig-model-stack-assumption-ladder)=
::::{div}
:class: gs-figure

:::{div}
:class: gs-scroll

```{image} ../../../images/lens_model_stack/assumption_ladder-light.svg
:class: gs-only-light
:alt: The assumption ladder. The joint distribution of states, observations and parameters given the forcing assumes nothing. The chain rule factorises it exactly. Then each rung is a choice: Markov, keeping only the current state; observations that depend only on the current state; parameters fixed in time; continuous time, an SDE with a drift F and a noise G; and separable, the drift as a sum of parts. Each rung names what it throws away and the level of the stack that owns it.
```

```{image} ../../../images/lens_model_stack/assumption_ladder-dark.svg
:class: gs-only-dark
:alt: The assumption ladder. The joint distribution of states, observations and parameters given the forcing assumes nothing. The chain rule factorises it exactly. Then each rung is a choice: Markov, keeping only the current state; observations that depend only on the current state; parameters fixed in time; continuous time, an SDE with a drift F and a noise G; and separable, the drift as a sum of parts. Each rung names what it throws away and the level of the stack that owns it.
```
:::

:::{div}
:class: gs-figcap
The assumption ladder, drawn generically. The joint assumes nothing and the chain rule only rewrites it; every rung below the dashed line is a structural choice, owned by a level of the stack. A model is the set of rungs it climbed and why.
:::
::::

**Markov: memory truncated to the current state.** $p(\vect{x}_{t+1} \mid \vect{x}_{0:t}, \cdot) = p(\vect{x}_{t+1} \mid \vect{x}_t, \cdot)$. True only when $\vect{x}$ is the full state; the next section says why it is the architecture's choice, not a free one.

**Observations: each depends only on the current state.** $p(\vect{y}_t \mid \vect{x}_{0:T}, \vect{y}_{1:t-1}) = p(\vect{y}_t \mid \vect{x}_t, \gvect{\theta}_\text{obs})$. It fails when errors are correlated in time (an altimeter's orbit error along a pass) or the instrument integrates over a window. $H_\text{UN}$ owns it, and $I_\text{score}$ reads it as the likelihood.

**Static parameters: $\gvect{\theta}$, not $\gvect{\theta}_t$.** Pooling across time, the first move of jejjohnson's game played along $t$. It fails for a drag that changes with the season or a source that switches on and off.

**Continuous time: an SDE.** $\mathrm{d}\vect{x} = F(\vect{x}, \vect{u}, \gvect{\theta}, t) \mathrm{d}t + G(\vect{x}, \gvect{\theta}) \mathrm{d}\vect{W}$, with a drift $F$ and a noise amplitude $G$ of any form, and the step $\Delta t$ left to the solve. It assumes the state moves smoothly, up to a Brownian noise.

**Separable: the drift as a sum of parts.** The parts of the model anatomy add, with no memory and a constant noise amplitude: $F = f(\vect{x}) + p(\vect{x}; \gvect{\theta}) + s(\vect{u}; \vect{w})$ and $G(\vect{x}, \gvect{\theta}) = G$, the convention `sesmax-param` chooses (it writes $s$ as $u(t; \vect{w})$ and $G \gvect{\xi}$ as $\gvect{\eta}(t)$). It is convenient, because one part can be swapped and the rest kept, and it is a strong assumption: an eddy viscosity sits inside an operator, multiplicative noise scales the tendency, wind stress enters through a boundary. The [process-law page](#model-stack-process-law) keeps it as one rung among others.

(model-stack-data-first-markov-is-a-consequence-of-the-architecture)=
## Markov is a consequence of the architecture

**Coarse-grain a Markov system and the result is not Markov.** {cite:t}`mori1965` and {cite:t}`zwanzig1961` showed that projecting a Markov system onto resolved variables $\bar{\vect{x}}$ gives an exact equation with three parts: a Markov term, a memory of the resolved past, and a noise from the unresolved initial state [@chorin2002].

*Mori–Zwanzig: what coarse-graining leaves behind*

$$
\frac{\mathrm{d}\bar{\vect{x}}}{\mathrm{d}t} = \underbrace{M(\bar{\vect{x}}(t))}_{\text{Markov}} + \underbrace{\int_0^t K(\bar{\vect{x}}(t - s), s) \mathrm{d}s}_{\text{memory}} + \underbrace{\gvect{\xi}(t)}_{\text{unresolved}}
$$

Here $M$ is the resolved drift, $K$ the memory kernel and $\gvect{\xi}$ the noise from what the projection dropped. The split is exact and exactly additive, because it is made on a linear operator that acts on functions of the state; the [architecture page](#model-stack-architecture) derives it, with its caveats (the kernel is in general nonlinear in the history, and the noise is the deterministic evolution of the unresolved initial state). So the Markov rung is a statement about $H_\text{SA}$: resolve everything and it holds; coarsen, and the model must either keep a memory (a window of past states in the closure) or augment the state with a variable that stands for the past, so that the bigger state is Markov again.

**For SSH, the past eddies are the memory.** A 1/4° model does not resolve the smaller eddies, and their past activity shapes the large-scale flow now. One answer is to carry the eddy energy as an extra prognostic variable, as the GEOMETRIC parameterization does [@mak2018]: state augmentation, so that the larger state is Markov again.

**This closes a gap on the process-law page.** Beucler's temporal dial, a closure that reads a window of past steps, did not fit a closure $p(\vect{x}; \gvect{\theta})$ that reads only the present. On the ladder it fits at once: it is a model that did not climb the Markov rung.

(model-stack-data-first-the-general-form-the-model-anatomy)=
## The general form: the model anatomy

**The ladder ends, for most geophysical models, in a set of parts rather than one equation.** After the joint and the rungs a model chose, what is left to specify is its anatomy: a tendency, constraints, boundaries, an initial state and an observation. Nobody knows the true one; every model is a guess at each line.

*The model anatomy: the general form we never know exactly*

$$
\begin{aligned} \partial_t \vect{x} &= f(\vect{x}) + p(\vect{x}, \vect{x}_{\lt t}, \vect{u}; \gvect{\theta}) + s(\vect{x}, \vect{u}; \vect{w}) + \int_0^t K(\vect{x}(t - \tau), \tau) \mathrm{d}\tau && \text{drift} \\ \vect{x}_t &\sim p(\vect{x}_t \mid \vect{x}_{\lt t}, \vect{u}, \gvect{\theta}, \vect{w}) && \text{transition} \\ \vect{0} &= g(\vect{x}) && \text{constraints} \\ \gamma(\vect{x}) &\ge \vect{0} && \text{inequalities} \\ B(\vect{x}) &= b(\vect{u}) \text{ on } \partial \Omega && \text{boundaries} \\ \vect{x}_0 &\sim p(\vect{x}_0) && \text{initial state} \\ \vect{y}_t &\sim p(\vect{y}_t \mid \vect{x}_t, \gvect{\theta}) && \text{observation} \\ (\gvect{\theta}, \vect{w}) &\sim p(\gvect{\theta}, \vect{w}) && \text{parameters} \end{aligned}
$$ (eq-model-stack-anatomy)

Here $\vect{x}$ is the state on the architecture's grid, $\vect{x}_{\lt t}$ its history, $\vect{u}$ the forcing, $\gvect{\theta}$ and $\vect{w}$ parameters ($\gvect{\theta}$ includes those of the observation model), $f$ the resolved dynamics, $p$ the closure, $s$ the sources and sinks, $K$ a memory kernel, $g$ the constraints, $\gamma$ the inequalities (positivity, bounds), and $B$ and $b$ the boundary operator and its data on the boundary $\partial \Omega$. A $p$ with a bar is a density; the closure $p$ has a semicolon. The first line is the drift $F$, the deterministic part, and the pluses in it are bookkeeping, not a claim: any part may sit inside another (a closure inside an operator), and a coupled model is two of these exchanging fluxes through their boundaries. The transition is the distribution of the next state given the past, built around one step of the drift's solve; the observation is a likelihood, built around an observation operator $h$ when there is one. Neither is additive or Gaussian in general. Two common choices are examples, not the form: an additive model error, $\vect{x}_t = \Phi_{\Delta t}(\vect{x}_{t-1}) + G \gvect{\xi}_t$ with $\gvect{\xi}_t \sim \mathcal{N}(\vect{0}, \mat{I})$, which makes the transition a Gaussian centred on the solve with covariance $G G^\top$; and an additive observation error, $\vect{y}_t = h(\vect{x}_t) + \gvect{\varepsilon}_t$. A deterministic model is the transition that puts all its mass on the solve. It is a checklist of what a model must say, not a formula to fill in.

**Each part has an owner.** The levels of the stack are not terms in this system; they are who decides each part, and which rungs of the ladder that decision climbs.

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

The [process-law page](#model-stack-process-law) has the same table with both running examples, and the four-term form of `sesmax-param` as one convention inside it.

**Gupta's route and jejjohnson's game climb the same ladder.** Gupta's levels decide the rungs from physics, from the top of the stack down; jejjohnson's game decides them from the data, adding a dependency only when the data show it. They meet on the same factorised joint.

(fig-model-stack-two-routes)=
::::{div}
:class: gs-figure

:::{div}
:class: gs-scroll

```{image} ../../../images/lens_model_stack/two_routes-light.svg
:class: gs-only-light
:alt: Two routes through the model stack. On the left, from physics, top-down, after Gupta: conservation, architecture, process law, uncertainty. On the right, from data, bottom-up, the game of dependencies: a density of the data, pooling, conditioning on time and space, dynamics, then covariates. Both arrive at the same factorised joint in the middle: each state given its past, the forcing and the parameters; each observation given its state; and a prior on the parameters.
```

```{image} ../../../images/lens_model_stack/two_routes-dark.svg
:class: gs-only-dark
:alt: Two routes through the model stack. On the left, from physics, top-down, after Gupta: conservation, architecture, process law, uncertainty. On the right, from data, bottom-up, the game of dependencies: a density of the data, pooling, conditioning on time and space, dynamics, then covariates. Both arrive at the same factorised joint in the middle: each state given its past, the forcing and the parameters; each observation given its state; and a prior on the parameters.
```
:::

:::{div}
:class: gs-figcap
Two routes through the model stack, drawn generically. Gupta's builds down from what the system must obey; jejjohnson's game builds up from what the data depend on. Both end at the same factorised joint, with the physicist's letters x and u standing for jejjohnson's z and covariates x; how far down the ladder each goes is a choice.
:::
::::

**A note on letters.** jejjohnson's page writes $\vect{z}$ for the latent state and $\vect{x}$ for covariates; the model stack writes $\vect{x}$ for the state and $\vect{u}$ for the forcing. The moves below keep jejjohnson's letters.

(model-stack-data-first-the-game-on-two-axes)=
## The game on two axes

**Down: the shape of the data.** A univariate time series, $y_n \in \mathbb{R}$; a multivariate one, $\vect{y}_n \in \mathbb{R}^{D_y}$; a multivariate spatiotemporal field, $\vect{y}_n \in \mathbb{R}^{D}$ with $D = D_y D_\Omega$ over $D_\Omega$ sites; and a field coupled to covariates $\vect{x}_n \in \mathbb{R}^{D_x}$. Each step down adds variables, then space, then something from outside.

**Across: the dependency modelled.** A density of the data with no conditioning; a density conditioned on time, and on space; a dynamic model, where each state depends on the one before. Each step across adds one conditional to the joint.

(fig-model-stack-game-grid)=
::::{div}
:class: gs-figure

:::{div}
:class: gs-scroll

```{image} ../../../images/lens_model_stack/game_grid-light.svg
:class: gs-only-light
:alt: The game of dependencies on two axes. Down: the shape of the data, from a univariate time series, to a multivariate one, to a multivariate spatiotemporal field, to one coupled to covariates. Across: the dependency modelled, from a density of the data, to a density conditioned on time and space, to a dynamic model in which each state depends on the last. Each cell is one model; under each column, the level of the model stack it lands on.
```

```{image} ../../../images/lens_model_stack/game_grid-dark.svg
:class: gs-only-dark
:alt: The game of dependencies on two axes. Down: the shape of the data, from a univariate time series, to a multivariate one, to a multivariate spatiotemporal field, to one coupled to covariates. Across: the dependency modelled, from a density of the data, to a density conditioned on time and space, to a dynamic model in which each state depends on the last. Each cell is one model; under each column, the level of the model stack it lands on.
```
:::

:::{div}
:class: gs-figcap
jejjohnson's game on its two axes, drawn generically. Each cell is a model of the joint distribution; the orange cell, a forced dynamic model of a field, is where the physics route arrives too. The labels under the columns are the levels each move lands on.
:::
::::

**Each cell is a set of rungs climbed.** The density column climbs none of the dynamic ones; the conditioned column conditions on time instead of on the past; the dynamic column climbs Markov, with or without the observation rung. Moving across a row is moving down the ladder.

**jejjohnson's notebook's conclusion holds on every row:** it is almost always better to partially pool, because sharing the parameters while keeping a latent per observation leaves room to model how the parameters themselves move.

(model-stack-data-first-the-moves)=
## The moves

(model-stack-data-first-density-how-much-to-share)=
### Density: how much to share

With $\mathcal{D} = \{\vect{y}_n\}_{n=1}^{N}$, $N = N_T$ observations, latents $\vect{z}_n \in \mathbb{R}^{D_z}$ and parameters $\gvect{\theta} \in \mathbb{R}^{D_\theta}$, the first move decides what is shared between observations.

*Fully pooled: one latent for every observation*

$$
p(\vect{y}, \vect{z}, \gvect{\theta}) = p(\gvect{\theta}) p(\vect{z} \mid \gvect{\theta}) \prod_{n=1}^{N} p(\vect{y}_n \mid \vect{z})
$$ (eq-model-stack-pooling-full)

*Non-pooled: nothing shared*

$$
p(\vect{y}, \vect{z}, \gvect{\theta}) = \prod_{n=1}^{N} p(\vect{y}_n \mid \vect{z}_n) p(\vect{z}_n \mid \gvect{\theta}_n) p(\gvect{\theta}_n)
$$ (eq-model-stack-pooling-none)

*Partially pooled: a latent each, the parameters shared*

$$
p(\vect{y}, \vect{z}, \gvect{\theta}) = p(\gvect{\theta}) \prod_{n=1}^{N} p(\vect{y}_n \mid \vect{z}_n) p(\vect{z}_n \mid \gvect{\theta})
$$ (eq-model-stack-pooling-partial)

**It lands on $H_\text{SA}$ and $H_\text{UN}$.** What is shared and what is per observation is the layout of the unknowns, an architecture decision; the shapes of $p(\vect{z}_n \mid \gvect{\theta})$ and $p(\gvect{\theta})$ are priors. The [architecture page](#model-stack-architecture) draws the three forms as graphs. In the model anatomy, the latent $\vect{z}_n$ is the state and $\gvect{\theta}$ the parameters of $p$, $s$ and the transition; there is no drift yet, only a prior $p(\vect{x})$ in place of the initial-state line, and the observation line.

(model-stack-data-first-condition-on-time-then-on-space)=
### Condition: on time, then on space

Add the time stamps $t_n \in \mathbb{R}^+$, and for a field the coordinates $\vect{s}_n \in \mathbb{R}^{D_s}$. The latent now depends on where and when it was observed. There are two ways to hold space.

*Coordinate-based: each observation at its own place and time*

$$
p(\mat{Y}, \vect{t}, \mat{S}, \mat{Z}, \gvect{\theta}) = p(\gvect{\theta}) p(\mat{Z} \mid \vect{t}, \mat{S}, \gvect{\theta}) \prod_{n=1}^{N} p(\vect{y}_n \mid \vect{z}_n)
$$

*Field-based: a whole field at each time*

$$
p(\mat{Y}, \vect{t}, \mat{Z}, \gvect{\theta}) = p(\gvect{\theta}) p(\mat{Z} \mid \vect{t}, \gvect{\theta}) \prod_{n=1}^{N} p(\vect{y}_n \mid \vect{z}_n), \text{ } \vect{y}_n \in \mathbb{R}^{D_\Omega D_y}
$$

The latent prior is joint, not a product over $n$: only the likelihood factorises, each $\vect{y}_n$ given its own $\vect{z}_n$. The prior's covariance in $(t, \vect{s})$ is what lets an observation at one place and time update the field at another.

**It lands on $H_\text{SA}$.** Coordinates against a field is the choice between scattered points and a grid, which is the architecture's "what is an element". A Gaussian process in $(t, \vect{s})$ is the coordinate-based form; a map per day is the field-based one. In the model anatomy, this move sets the domain $\Omega$ the state lives on; the tendency is still off, and the prior $p(\vect{x} \mid \gvect{\theta})$ now has a covariance in $(t, \vect{s})$.

(model-stack-data-first-dynamics-the-state-remembers)=
### Dynamics: the state remembers

The last move across makes each state depend on the one before, from an initial state $\vect{z}_0$.

In the model anatomy, this is where the drift and transition lines switch on, with the initial-state line as $p(\vect{z}_0 \mid \gvect{\theta})$. The transition is one step of the solve through $f$, $p$, $s$ and the boundaries, under the constraints.

*Strong constraint: every state follows from the first*

$$
p(\mat{Y}, \mat{Z}, \gvect{\theta}) = p(\gvect{\theta}) p(\vect{z}_0 \mid \gvect{\theta}) \prod_{t=1}^{T} p(\vect{y}_t \mid \vect{z}_t) p(\vect{z}_t \mid \vect{z}_0, \gvect{\theta})
$$

*Weak constraint: each state from the last, with room to err*

$$
p(\mat{Y}, \mat{Z}, \gvect{\theta}) = p(\gvect{\theta}) p(\vect{z}_0 \mid \gvect{\theta}) \prod_{t=1}^{T} p(\vect{y}_t \mid \vect{z}_t) p(\vect{z}_t \mid \vect{z}_{t-1}, \gvect{\theta})
$$

**It lands on $H_\text{PP}$, the solve and $H_\text{UN}$.** The transition $p(\vect{z}_t \mid \vect{z}_{t-1}, \gvect{\theta})$ is the Markov rung, and where the drift $F$ first appears, integrated by the solve over one step. Without the Markov rung, the transition reads a window, $p(\vect{z}_t \mid \vect{z}_{t-L:t-1}, \gvect{\theta})$, the memory Mori–Zwanzig predicts for a coarse state. Strong against weak is $H_\text{UN}$'s transition: one with all its mass on the solve makes every state a deterministic function of $\vect{z}_0$ and the parameters $\gvect{\theta}$ of the drift, so observing the states still informs $\gvect{\theta}$, which is strong-constraint 4D-Var (`vardax` `StrongFourDVar`); one with a spread around the solve is weak-constraint 4D-Var or a filter (`WeakFourDVar`, `gaussx` `kalman_filter`).

(model-stack-data-first-couple-something-from-outside)=
### Couple: something from outside

The last row down adds covariates $\vect{x}_n \in \mathbb{R}^{D_x}$, which every column then conditions on.

*The coupled dynamic model, weak constraint*

$$
p(\mat{Y}, \mat{X}, \mat{Z}, \gvect{\theta}) = p(\gvect{\theta}) p(\vect{z}_0 \mid \gvect{\theta}) \prod_{t=1}^{T} p(\vect{y}_t \mid \vect{z}_t) p(\vect{z}_t \mid \vect{x}_t, \vect{z}_{t-1}, \gvect{\theta})
$$

**It lands on the forcing.** jejjohnson's covariates are the forcing $\vect{u}$, Gupta's inputs $U$: something that drives the state and is not driven by it. Where it enters is $H_\text{PP}$'s choice: a source term, a boundary condition, or a coefficient. Whether a variable is a covariate or part of $\vect{z}$ is the architecture's coupling dial. In the model anatomy, jejjohnson's $\vect{x}_t$ is $\vect{u}$ and reaches the state through $s(\vect{x}, \vect{u}; \vect{w})$, through $B(\vect{x}) = b(\vect{u})$, or inside $p$.

(model-stack-data-first-every-move-lands-on-a-level)=
## Every move lands on a level

| Move | Form | Lands on | Part of the model anatomy |
|---|---|---|---|
| univariate → multivariate | $y_n \in \mathbb{R}$ → $\vect{y}_n \in \mathbb{R}^{D_y}$ | $H_\text{CL}$: which variables and processes are in | what $\vect{x}$ carries, in every part |
| fully, partially or non-pooled | what is outside the plate | $H_\text{SA}$ heterogeneity, with $H_\text{UN}$ priors | the layout of $\gvect{\theta}$, $\vect{w}$ and $G$, and of the prior $p(\vect{x}_0)$ |
| coordinate-based or field-based | $p(\mat{Z} \mid \vect{t}, \mat{S}, \gvect{\theta})$ or a field per $t_n$ | $H_\text{SA}$: points or a grid | the domain $\Omega$, and so the boundary $\partial \Omega$ |
| a dynamic model | $p(\vect{z}_t \mid \vect{z}_{t-1}, \gvect{\theta})$ | $H_\text{PP}$, and the solve | the drift and transition lines; Markov sets $K = 0$ |
| strong or weak constraint | $p(\vect{z}_t \mid \vect{z}_0, \gvect{\theta})$ or $p(\vect{z}_t \mid \vect{z}_{t-1}, \gvect{\theta})$ | $H_\text{UN}$ | the transition: all its mass on the solve, or a spread around it |
| covariates | $\vect{x}_n$ | the inputs; $H_\text{SA}$'s coupling | $\vect{u}$, in $s$, $b(\vect{u})$ or $p$ |
| the observation | $p(\vect{y}_n \mid \vect{z}_n)$ | $H_\text{UN}$'s noise, read by $I_\text{score}$ | the observation line, the likelihood $p(\vect{y}_t \mid \vect{x}_t, \gvect{\theta})$ |

**What the physics route adds, and what the game adds.** Gupta's route brings the form of $F$, which no density of the data can suggest: conservation, a balance, an invariant. The game brings the dependence structure, written out factor by factor, and an explicit prior on every unknown, which a physics model often leaves implicit. Where the physics is strong, the game confirms it rung by rung; where it is weak, the game still reaches a model, with a learned or statistical transition in place of a physical $F$.

(model-stack-data-first-sea-surface-height-from-the-data-side)=
## Sea-surface height, from the data side

The same destination as the overview's SSH example, reached from the other end. The data are along-track SSH anomalies from altimetry, $y_n$ at $(t_n, \vect{s}_n)$.

| Move | Model | The model anatomy | What it is in practice | In the stack |
|---|---|---|---|---|
| density | $p(\eta)$ over every track point | no tendency; one mean and one variance as the prior on $\vect{x}$; $h$ the identity at the track points | a climatology: one mean and one variance | — |
| pool | a mean and variance per region or per pass, sharing one $\gvect{\theta}$ | the same, the prior's mean and variance per region, drawn from one shared distribution | partial pooling across basins: a region seen rarely borrows from the rest | — |
| condition on $(t, \vect{s})$ | $p(\gvect{\eta} \mid \vect{t}, \mat{S}, \gvect{\theta})$, jointly Gaussian with a space-time covariance | no tendency; a Gaussian prior on the field $\vect{x}$ with a space-time covariance; a Gaussian likelihood around $\mat{H} \vect{x}$, which is the choice that makes it OI | optimal interpolation, the method behind the operational maps [@bretherton1976] | `vardax` `OptimalInterpolation` |
| dynamics, strong | $p(\vect{z}_t \mid \vect{z}_0, \gvect{\theta})$, every map a QG run from the first | the eddy closure's anatomy from the process-law page with a deterministic transition: everything follows from $\vect{x}_0$ | strong-constraint 4D-Var | `vardax` `StrongFourDVar` |
| dynamics, weak | $p(\vect{z}_t \mid \vect{z}_{t-1}, \gvect{\theta})$ with model error | the same with a spread around each step: the model error joins the unknowns | weak-constraint 4D-Var, or a Kalman smoother [@tremolet2006] | `vardax` `WeakFourDVar`; `gaussx` `kalman_filter` |
| couple | $p(\vect{z}_t \mid \vect{x}_t, \vect{z}_{t-1}, \gvect{\theta})$ with the wind as $\vect{x}_t$ | the wind as $\vect{u}$, entering through $s$ (or $B$ with a resolved surface) | a wind-forced weak-constraint state-space model | `SeasonalWindForcing` as $u$ |

**The physicist arrives at the same place from above.** Starting from QG ($H_\text{CL}$, $H_\text{SA}$), adding an eddy closure ($H_\text{PP}$) and a model error ($H_\text{UN}$), forced by the wind, observed through the tracks: the last row of the table. The two routes differ in what they trust on the way. The statistician's OI has no dynamics, so it cannot carry an eddy between passes; the physicist's strong-constraint QG has no error, so it cannot correct a wrong closure. The weak-constraint model at the meeting point has both.

**The methane plume plays the same game.** A density of emission rates over many sources, pooled into one lognormal population (`plumax.population` `fit_lognormal_size_distribution`); conditioned on time, a rate per release (`infer_emission_timeseries`); coupled to the wind, which enters through the plume shape $\vect{g}$ in a likelihood centred on $Q \vect{g}$. The plume never gets a dynamic column of its own: the physics gives $\vect{g}$ in closed form, which is the physics route winning early. In the model anatomy, that closed form is the advection–diffusion tendency made steady and slender, with $Q$ in the source part $s$; the [process-law page](#model-stack-process-law) derives it, and pooling the rates pools a parameter of $s$.

(model-stack-data-first-what-the-game-gives-the-three-stacks)=
## What the game gives the three stacks

**A route when the physics is weak.** For land extremes, a new tracer or a sensor without a forward model, the game is how a model gets built at all, and the levels it lands on say what a later physics model would have to replace.

**A benchmark for attribution.** The evaluation stack's attribution level needs a flexible model that bounds what the data can tell us. The game's model at the same rung, with the same data shape and dependency, is that benchmark: a physics model that loses to it at its own rung has lost information on the way.

**A curriculum.** The rows and columns are an order for teaching: density, then conditioning, then dynamics, on data of growing shape. jejjohnson's notebook already ties tutorials to the rows (global mean surface temperature, one weather station in Spain, then several stations and variables).

**An inference stack for free.** Each cell is a joint distribution, so $I_\text{target}$ is whatever is unobserved in it, $I_\text{score}$ is its factor $p(\vect{y}_n \mid \vect{z}_n)$, and moving from a pooled to a partially pooled cell adds the shared $\gvect{\theta}$ to what can be targeted.

(model-stack-data-first-from-the-data-side-level-by-level)=
## From the data side, level by level

Each level page leads with the rungs it owns and carries a short paragraph read from jejjohnson's game: the [architecture page](#model-stack-architecture) (pooling, coordinates against a field) and the [process-law page](#model-stack-process-law) (the transition as the closure) carry it now, and the overview's level outlines carry one each.
