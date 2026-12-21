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

:::{figure}
:label: fig-model-stack-assumption-ladder
:no-subfigures:

```{image} ../../../images/lens_model_stack/assumption_ladder-light.svg
:class: gs-only-light
:alt: The assumption ladder. The joint distribution of states, observations and parameters given the forcing assumes nothing, and the chain rule factorises it exactly. The game of dependencies makes two assumptions: exogenous forcing, so the state does not drive what is called forcing, and observations that depend only on the current state. It stops there, with each state given its whole past. Below, three later choices, each optional and in any order: parameters fixed in time, how much past the transition reads (a window, Markov, or an augmented state), and continuous time. Each names what it throws away, the move of the game it belongs to and the level that owns it.
```

```{image} ../../../images/lens_model_stack/assumption_ladder-dark.svg
:class: gs-only-dark
:alt: The assumption ladder. The joint distribution of states, observations and parameters given the forcing assumes nothing, and the chain rule factorises it exactly. The game of dependencies makes two assumptions: exogenous forcing, so the state does not drive what is called forcing, and observations that depend only on the current state. It stops there, with each state given its whole past. Below, three later choices, each optional and in any order: parameters fixed in time, how much past the transition reads (a window, Markov, or an augmented state), and continuous time. Each names what it throws away, the move of the game it belongs to and the level that owns it.
```

The assumption ladder, drawn generically. The joint assumes nothing and the chain rule only rewrites it. The game makes two assumptions (orange): exogenous forcing, in its dynamic move, and observations that depend only on the current state, in its latent move. Its dynamic move ends there, with each state given its whole past. The rest are later choices, each optional and in any order, each owned by a level of the stack and tied to a move of the game. A model is the set of choices it made and why.
:::

**What the ladder is for.** Every model usually written as an equation (a 4D-Var cost, a Kalman filter, a QG run) is the joint after some of these choices, and each choice throws something away. The ladder names them, so that a model can be read as the list of what it assumed, and a failure traced to the choice that caused it. The game reaches the same joint from the data side and stops at the general form; the choices below are made later, when the data or the physics call for them.

**Exogenous forcing: the state does not drive the forcing.** It drops $\vect{u}$ from the parameters, the initial state and the observations, and keeps only the past forcing in each transition. It fails where the state feeds back on what was called forcing (a coupled ocean and atmosphere); then the variable belongs in $\vect{x}$, the architecture's coupling dial.

**Observations: each depends only on the current state.** $p(\vect{y}_t \mid \vect{x}_{0:T}, \vect{y}_{1:t-1}) = p(\vect{y}_t \mid \vect{x}_t, \gvect{\theta})$. The game's latent move, written per time, so the game has already made it. It fails when errors are correlated in time (an altimeter's orbit error along a pass) or the instrument integrates over a window. $H_\text{UN}$ owns it, and $I_\text{score}$ reads it as the likelihood.

**Static parameters: $\gvect{\theta}$, not $\gvect{\theta}_t$.** The grouped move of jejjohnson's game, fully pooled across times. It fails for a drag that changes with the season or a source that switches on and off.

**Memory: how much of the past the transition reads.** A window $\mathcal{T}_x^{(w)}$ of recent states, one state (Markov), or one state of a larger $\vect{x}$ that carries the past. Markov is true only when $\vect{x}$ is the full state; the next section says why it is the architecture's choice, not a free one.

**Continuous time: an SDE.** $\mathrm{d}\vect{x} = F(\vect{x}, \vect{u}, \gvect{\theta}, t) \mathrm{d}t + \mat{L}(\vect{x}, \gvect{\theta}) \mathrm{d}\vect{b}$, with a drift $F$, a noise rate $\mat{L}$ of any form and a Brownian motion $\vect{b}$, and the step $\Delta t$ left to the solve. It assumes the state moves smoothly, up to a Brownian noise.

**A drift that is a sum of parts is a convention, not a rung.** Writing $F = f(\vect{x}) + p(\vect{x}; \gvect{\theta}) + S(\vect{u}; \vect{w})$ with a constant noise amplitude is what `sesmax-param` chooses. It is convenient, because one part can be swapped and the rest kept, and it is a strong assumption about the form of $F$: an eddy viscosity sits inside an operator, multiplicative noise scales the tendency, wind stress enters through a boundary. It belongs to the process law, and the [process-law page](#model-stack-process-law) keeps it as one convention among others; the [model anatomy](#model-stack-data-first-the-general-form-the-model-anatomy) below writes the parts without it.

(model-stack-data-first-markov-is-a-consequence-of-the-architecture)=
## Markov is a consequence of the architecture

**Coarse-grain a Markov system and the result is not Markov.** {cite:t}`mori1965` and {cite:t}`zwanzig1961` showed that projecting a Markov system onto resolved variables $\bar{\vect{x}}$ gives an exact equation with three parts: a Markov term, a memory of the resolved past, and a noise from the unresolved initial state [@chorin2002].

*Mori–Zwanzig: what coarse-graining leaves behind*

$$
\frac{\mathrm{d}\bar{\vect{x}}}{\mathrm{d}t} = \underbrace{M(\bar{\vect{x}}(t))}_{\text{Markov}} + \underbrace{\int_0^t K(\bar{\vect{x}}(t - \tau), \tau) \mathrm{d}\tau}_{\text{memory}} + \underbrace{\gvect{\eta}(t)}_{\text{unresolved}}
$$

Here $M$ is the resolved drift, $K$ the memory kernel and $\gvect{\eta}$ the noise from what the projection dropped. The split is exact and exactly additive, because it is made on a linear operator that acts on functions of the state; the [architecture page](#model-stack-architecture) derives it, with its caveats (the kernel is in general nonlinear in the history, and the noise is the deterministic evolution of the unresolved initial state). So the Markov rung is a statement about $H_\text{SA}$: resolve everything and it holds; coarsen, and the model must either keep a memory (a window of past states in the closure) or augment the state with a variable that stands for the past, so that the bigger state is Markov again.

**For SSH, the past eddies are the memory.** A 1/4° model does not resolve the smaller eddies, and their past activity shapes the large-scale flow now. One answer is to carry the eddy energy as an extra prognostic variable, as the GEOMETRIC parameterization does [@mak2018]: state augmentation, so that the larger state is Markov again.

**This closes a gap on the process-law page.** Beucler's temporal dial, a closure that reads a window of past steps, did not fit a closure $p(\vect{x}; \gvect{\theta})$ that reads only the present. On the ladder it fits at once: it is a model that did not climb the Markov rung.

(model-stack-data-first-the-general-form-the-model-anatomy)=
## The general form: the model anatomy

**The ladder ends, for most geophysical models, in a set of parts rather than one equation.** After the joint and the rungs a model chose, what is left to specify is its anatomy: a tendency, constraints, boundaries, an initial state and an observation. Nobody knows the true one; every model is a guess at each line.

*The model anatomy: the general form we never know exactly*

$$
\begin{aligned} \partial_t \vect{x} &= f(\vect{x}) + p(\vect{x}, \vect{x}_{\lt t}, \vect{u}; \gvect{\theta}) + S(\vect{x}, \vect{u}; \vect{w}) + \int_0^t K(\vect{x}(t - \tau), \tau) \mathrm{d}\tau && \text{drift} \\ \vect{x}_t &\sim p(\vect{x}_t \mid \vect{x}_{\lt t}, \vect{u}, \gvect{\theta}, \vect{w}) && \text{transition} \\ c_\text{eq}(\vect{x}) &= \vect{0} && \text{constraints} \\ c_\text{ineq}(\vect{x}) &\le \vect{0} && \text{inequalities} \\ B(\vect{x}) &= b(\vect{u}) \text{ on } \partial \Omega && \text{boundaries} \\ \vect{x}_0 &\sim p(\vect{x}_0) && \text{initial state} \\ \vect{y}_t &\sim p(\vect{y}_t \mid \vect{x}_t, \gvect{\theta}) && \text{observation} \\ (\gvect{\theta}, \vect{w}) &\sim p(\gvect{\theta}, \vect{w}) && \text{parameters} \end{aligned}
$$ (eq-model-stack-anatomy)

Here $\vect{x}$ is the state on the architecture's grid, $\vect{x}_{\lt t}$ its history, $\vect{u}$ the forcing, $\gvect{\theta}$ and $\vect{w}$ parameters ($\gvect{\theta}$ includes those of the observation model), $f$ the resolved dynamics, $p$ the closure, $S$ the sources and sinks, $K$ a memory kernel, $c_\text{eq}$ the constraints, $c_\text{ineq}$ the inequalities (positivity, bounds, written as $c_\text{ineq} \le 0$), and $B$ and $b$ the boundary operator and its data on the boundary $\partial \Omega$. A $p$ with a bar is a density; the closure $p$ has a semicolon. The first line is the drift $F$, the deterministic part, and the pluses in it are bookkeeping, not a claim: any part may sit inside another (a closure inside an operator), and a coupled model is two of these exchanging fluxes through their boundaries. The transition is the distribution of the next state given the past, built around one step of the drift's solve; the observation is a likelihood, built around an observation operator $h$ when there is one. Neither is additive or Gaussian in general. Two common choices are examples, not the form: an additive model error, $\vect{x}_t = \mathcal{M}_{\Delta t}(\vect{x}_{t-1}) + \gvect{\eta}_t$ with $\gvect{\eta}_t \sim \mathcal{N}(\vect{0}, \gmat{\Sigma}_\eta)$, which makes the transition a Gaussian centred on the solve with covariance $\gmat{\Sigma}_\eta$; and an additive observation error, $\vect{y}_t = h(\vect{x}_t) + \gvect{\varepsilon}_t$. A deterministic model is the transition that puts all its mass on the solve. It is a checklist of what a model must say, not a formula to fill in.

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

The [process-law page](#model-stack-process-law) has the same table with both running examples, and the four-term form of `sesmax-param` as one convention inside it.

**Gupta's route and jejjohnson's game climb the same ladder.** Gupta's levels decide the rungs from physics, from the top of the stack down; jejjohnson's game decides them from the data, adding a dependency only when the data show it. They meet on the same factorised joint.

The figure is [drawn on the overview](#fig-model-stack-two-routes).

**A note on letters.** jejjohnson's notebook writes $\vect{z}$ for the latent and $\vect{x}$ for the covariates, the machine-learning convention. This page uses the stack's letters from the [notation registry](../../../design/notation.md), as every other page of the lens does: $\vect{x}$ for the state, the unobserved quantity the data are about, and $\vect{u}$ for the covariates, the exogenous input that is never inferred. The registry keeps $\vect{z}$ for a latent with no physical meaning of its own (the code of a VAE, EOF coefficients), and the hidden variable here is the physical state: sea-surface height on a grid, a methane field.

(model-stack-data-first-the-game-one-axis-at-a-time)=
## The game, one axis at a time

The game has two axes, and each is worth reading on its own before they are crossed. **The dependency axis** says what the joint of the data is allowed to depend on: a parameter, a hidden variable, a group, an input, the past. **The sample axis** says what one sample $n$ is: a point, a block of time, a map, a patch or a cube. The first decides which factors the joint has; the second decides how much of the data sits inside one of them.

(model-stack-data-first-the-dependency-axis)=
### The dependency axis

With $\mathcal{D} = \{\vect{y}_n\}_{n=1}^{N}$ the $N$ samples, each move adds one dependency to their joint. Every move keeps the ones before it.

**Parametric: no hidden variable.** The samples are independent draws from one family, and $\gvect{\theta}$ is everything there is to learn.

*Parametric: one family for every sample*

$$
p(\mat{Y}, \gvect{\theta}) = p(\gvect{\theta}) \prod_{n=1}^{N} p(\vect{y}_n \mid \gvect{\theta})
$$ (eq-model-stack-dependency-parametric)

For SSH at one tide gauge it is a climatology, one distribution of the anomaly; for methane, one distribution of the background column. It lands on $H_\text{UN}$: the family and its prior are the whole model. In the model anatomy only the observation line and the parameter line are on.

**Latent: the truth apart from the instrument.** A hidden variable $\vect{x}_n$ per sample, which the observation measures with error.

*Latent: a hidden variable per sample*

$$
p(\mat{Y}, \mat{X}, \gvect{\theta}) = p(\gvect{\theta}) \prod_{n=1}^{N} p(\vect{y}_n \mid \vect{x}_n) p(\vect{x}_n \mid \gvect{\theta})
$$ (eq-model-stack-dependency-latent)

This is the bridge from the parametric move. Integrating the latent out gives back a density of the data, $p(\vect{y}_n \mid \gvect{\theta}) = \int p(\vect{y}_n \mid \vect{x}_n) p(\vect{x}_n \mid \gvect{\theta}) \mathrm{d}\vect{x}_n$, so a latent is how a family too narrow for the data is made richer: a discrete $\vect{x}_n$ makes a mixture (a plume pixel or a background pixel), a continuous one a noisy truth (the sea surface behind an altimeter's noise). It is also the first time the model says what the data are about, which is why the hidden variable is the state $\vect{x}$. It lands on $H_\text{UN}$, which owns both factors; in the model anatomy the observation line becomes a likelihood around a state, and $p(\vect{x}_n \mid \gvect{\theta})$ stands where the initial-state line will be.

**Grouped: what the samples share.** The samples fall into groups $g \in \mathcal{G}$, and the parameters may differ between groups. There are three ways to hold them, set by what sits outside the plate over the groups.

*Fully pooled: one set of parameters for every group*

$$
p(\mat{Y}, \mat{X}, \gvect{\theta}) = p(\gvect{\theta}) \prod_{g \in \mathcal{G}} \prod_{n \in g} p(\vect{y}_n \mid \vect{x}_n) p(\vect{x}_n \mid \gvect{\theta})
$$ (eq-model-stack-pooling-full)

*Non-pooled: parameters per group, nothing shared*

$$
p(\mat{Y}, \mat{X}, \gvect{\theta}) = \prod_{g \in \mathcal{G}} p(\gvect{\theta}_g) \prod_{n \in g} p(\vect{y}_n \mid \vect{x}_n) p(\vect{x}_n \mid \gvect{\theta}_g)
$$ (eq-model-stack-pooling-none)

*Partially pooled: parameters per group, drawn from one population*

$$
p(\mat{Y}, \mat{X}, \gvect{\theta}) = p(\gvect{\theta}_\text{pop}) \prod_{g \in \mathcal{G}} p(\gvect{\theta}_g \mid \gvect{\theta}_\text{pop}) \prod_{n \in g} p(\vect{y}_n \mid \vect{x}_n) p(\vect{x}_n \mid \gvect{\theta}_g)
$$ (eq-model-stack-pooling-partial)

Here $g$ indexes the groups, $\mathcal{G}$ is the set of them, and $\gvect{\theta}_\text{pop}$ are the parameters of the population the $\gvect{\theta}_g$ are drawn from; $\gvect{\theta}$ collects all of them. The population is any distribution: a Gaussian with a mean and a scale is one example, not the form. A group is a set of samples that differ along an axis the samples do not cover: sites, seasons, basins, facilities. It lands on $H_\text{SA}$'s heterogeneity, with $H_\text{UN}$'s priors, and the [architecture page](#model-stack-architecture) draws the three forms as graphs. jejjohnson's notebook's conclusion lives on this move: it is almost always better to pool partially, because sharing a population while keeping parameters per group leaves room to model how the parameters themselves move.

**Conditioned: on time, space and other variables.** Each hidden variable now depends on inputs: the time and place of its sample, and any other variable, which enters as a covariate in $\vect{u}$.

*Conditioned: the hidden variable given its inputs*

$$
p(\mat{Y}, \mat{X}, \gvect{\theta} \mid \vect{t}, \mat{S}, \mat{U}) = p(\gvect{\theta}) p(\mat{X} \mid \vect{t}, \mat{S}, \mat{U}, \gvect{\theta}) \prod_{n=1}^{N} p(\vect{y}_n \mid \vect{x}_n)
$$ (eq-model-stack-dependency-conditioned)

Here $\vect{t}$, $\mat{S}$ and $\mat{U}$ stack the times, coordinates and covariates of the $N$ samples. Two readings sit inside it. When the prior factorises, $\prod_n p(\vect{x}_n \mid t_n, \vect{s}_n, \vect{u}_n, \gvect{\theta})$, it is a regression: a mean that follows the inputs, residuals independent. When it does not, its covariance in $(t, \vect{s})$ lets a sample at one place and time inform another, and that is what turns scattered observations into a map. The covariates are the forcing $\vect{u}$, Gupta's inputs $U$: something that drives the state and is not driven by it, which is why the joint conditions on them rather than giving them a density. It lands on the inputs, with $H_\text{PP}$ deciding where they enter (a source, a boundary, a coefficient) and $H_\text{SA}$'s coupling dial deciding whether a variable is a covariate or part of $\vect{x}$. In the model anatomy, $\vect{u}$ enters through $S(\vect{x}, \vect{u}; \vect{w})$, through $B(\vect{x}) = b(\vect{u})$, or inside $p$.

**Dynamic: each state given its past.** Order the samples in time and let each state depend on the ones before it, from an initial state $\vect{x}_0$.

*Dynamic: each state given its whole past*

$$
p(\mat{Y}, \mat{X}, \gvect{\theta} \mid \mat{U}) = p(\gvect{\theta}) p(\vect{x}_0 \mid \gvect{\theta}) \prod_{t=1}^{T} p(\vect{y}_t \mid \vect{x}_t) p(\vect{x}_t \mid \vect{x}_{\lt t}, \vect{u}_{\le t}, \gvect{\theta})
$$ (eq-model-stack-dependency-dynamic)

This is the chain rule's transition, with only the forcing rung climbed, and the game stops here on purpose. How much of the past the transition reads is a modelling choice made later, on the [assumption ladder](#model-stack-data-first-the-assumption-ladder): a window $\mathcal{T}_x^{(w)}$ of recent states, or one state (Markov), or one state of a larger, augmented $\vect{x}$. [Mori–Zwanzig](#model-stack-data-first-markov-is-a-consequence-of-the-architecture) says why the choice is not free.

Whatever the past it reads, $H_\text{UN}$ decides whether the transition has a spread. **Strong constraint:** all its mass on the solve, so every state is a deterministic function of $\vect{x}_0$, the forcing and $\gvect{\theta}$, and observing the states still informs both; it is strong-constraint 4D-Var (`vardax` `StrongFourDVar`). **Weak constraint:** a spread around the solve, so the model error joins the unknowns; it is weak-constraint 4D-Var or a filter (`WeakFourDVar`, `gaussx` `kalman_filter`). The move lands on $H_\text{SA}$ (how much past), $H_\text{PP}$ (the form of the drift), the solve (which integrates it over a step) and $H_\text{UN}$ (the spread). In the model anatomy, the drift and transition lines switch on, with the initial-state line as $p(\vect{x}_0 \mid \gvect{\theta})$.

**One joint, several questions: forecast, filter and reanalysis.** The dynamic move fixes the joint, not what is asked of it. A forecast asks for $p(\vect{x}_t \mid \vect{y}_{1:t-1})$, a filter for $p(\vect{x}_t \mid \vect{y}_{1:t})$, and a reanalysis for $p(\vect{x}_t \mid \vect{y}_{1:T})$, every state given every observation, before and after it; the estimates are written $\vect{x}_{t \mid t-1}$, $\vect{x}_{t \mid t}$ and $\vect{x}_{t \mid T}$. Which one is wanted is the [target level](#inference-stack-target) of the inference stack, not a move of the game. Every such joint also has full conditionals that read both sides: even with one step of memory, $p(\vect{x}_t \mid \vect{x}_{\lt t}, \vect{x}_{\gt t}) \propto p(\vect{x}_t \mid \vect{x}_{t-1}) p(\vect{x}_{t+1} \mid \vect{x}_t)$. That is a property of the joint, not a new move. What differs is writing the prior in time two-sided from the start, as a covariance in $t$ (a Gaussian process in time, a Markov random field) rather than as a transition: that is the conditioned move.

(model-stack-data-first-the-sample-axis)=
### The sample axis

**What one sample is decides how much dependence is modelled jointly.** Every dataset here is the observable field $y(\vect{s}, t)$ seen at some places and times, and a sample $\vect{y}_n$ is a piece cut out of it. Inside a sample, everything is one vector with one joint distribution; between samples, the dependency axis decides what is shared. A bigger sample models more of the dependence inside it, and its edge is an independence assumption: until the dynamic move, two samples depend on each other only through what they share. Each figure below draws the field as a grid, places down and times across, with sample $n$ in orange and another sample in blue: what differs between the two is the axis the dependency axis can group along and look back along.

**Point: one place, one time.** The sample is the field at one place and one time.

*Point: a scalar at a coordinate*

$$
y_n = y(\vect{s}_n, t_n) \in \mathbb{R}
$$ (eq-model-stack-sample-point)

For SSH it is one along-track anomaly from an altimeter; for methane, one TROPOMI pixel's column. Samples differ in both place and time, so every dependence between them, in space or in time, has to come from the dependency axis: a covariance in $(t, \vect{s})$ or a transition. This is the shape of scattered observations before any gridding, and the natural input of a model written as a function of its coordinates.

:::{figure}
:label: fig-model-stack-sample-point
:no-subfigures:
:width: 70%

```{image} ../../../images/lens_model_stack/sample_point-light.svg
:class: gs-only-light
:alt: One sample is one place at one time. A grid of places down and times across; sample n is one cell, and another sample is a cell at a different place and time.
```

```{image} ../../../images/lens_model_stack/sample_point-dark.svg
:class: gs-only-dark
:alt: One sample is one place at one time. A grid of places down and times across; sample n is one cell, and another sample is a cell at a different place and time.
```

A point: one cell of the field. Samples differ in place and time.
:::

**Temporal block: one site over a block of times.** The sample is the record of one site over a block $\mathcal{T}^{(b)}$ of times.

*Temporal block: a series at one site*

$$
\vect{y}_n = y(\vect{s}_n, \mathcal{T}^{(b)}) \in \mathbb{R}^{N_{\mathcal{T}^{(b)}}}
$$ (eq-model-stack-sample-temporal-block)

For SSH it is a tide-gauge record; for methane, the emission record of one facility. The dependence in time sits inside the sample; samples differ by site, so the groups are groups of sites, and the past the model can see is the block (how much of it each step reads is still a choice). This is the shape of station data and of a per-facility time series.

:::{figure}
:label: fig-model-stack-sample-temporal-block
:no-subfigures:
:width: 70%

```{image} ../../../images/lens_model_stack/sample_temporal_block-light.svg
:class: gs-only-light
:alt: One sample is one site over a block of times. A grid of places down and times across; sample n is a row segment at one site, and another sample is the same block of times at another site.
```

```{image} ../../../images/lens_model_stack/sample_temporal_block-dark.svg
:class: gs-only-dark
:alt: One sample is one site over a block of times. A grid of places down and times across; sample n is a row segment at one site, and another sample is the same block of times at another site.
```

A temporal block: a row of the field. Samples differ by site.
:::

**Spatial block: the whole domain at one time.** The sample is the field on every observed place $\mat{S}_y$ at one time, the vector the [registry](../../../design/notation.md) writes $\vect{y}_t = y(\mat{S}_y, t)$.

*Spatial block: a map at one time*

$$
\vect{y}_n = y(\mat{S}_y, t_n) \in \mathbb{R}^{N_{\Omega_y}}
$$ (eq-model-stack-sample-spatial-block)

For SSH it is a daily gridded map; for methane, a whole scene. The dependence in space sits inside the sample; samples differ by time, so the groups are groups of times (seasons) and the past is the maps before it. This is the shape most data assimilation works on: the state $\vect{x}_t$ on the grid, one map per step.

:::{figure}
:label: fig-model-stack-sample-spatial-block
:no-subfigures:
:width: 70%

```{image} ../../../images/lens_model_stack/sample_spatial_block-light.svg
:class: gs-only-light
:alt: One sample is the whole domain at one time. A grid of places down and times across; sample n is a full column, and another sample is the next column.
```

```{image} ../../../images/lens_model_stack/sample_spatial_block-dark.svg
:class: gs-only-dark
:alt: One sample is the whole domain at one time. A grid of places down and times across; sample n is a full column, and another sample is the next column.
```

A spatial block: a column of the field. Samples differ by time.
:::

**Patch: part of the domain at one time.** The sample is the field on a patch $\Omega^{(p)}$ of the domain, with coordinates $\mat{S}^{(p)}$, at one time.

*Patch: a tile at one time*

$$
\vect{y}_n = y(\mat{S}^{(p)}, t_n) \in \mathbb{R}^{N_{\Omega^{(p)}}}
$$ (eq-model-stack-sample-patch)

For SSH it is a tile of a map; for methane, a tile around a facility. Only the local dependence in space sits inside the sample; samples differ in place and time, so the groups are groups of places and the past is the earlier patches. Patches may overlap. This is the shape of a training crop and of a local analysis domain, and the reason a model trained on tiles can be run on a domain of any size.

:::{figure}
:label: fig-model-stack-sample-patch
:no-subfigures:
:width: 70%

```{image} ../../../images/lens_model_stack/sample_patch-light.svg
:class: gs-only-light
:alt: One sample is a patch of the domain at one time. A grid of places down and times across; sample n is a short column segment, and another sample is a segment at another place and time.
```

```{image} ../../../images/lens_model_stack/sample_patch-dark.svg
:class: gs-only-dark
:alt: One sample is a patch of the domain at one time. A grid of places down and times across; sample n is a short column segment, and another sample is a segment at another place and time.
```

A patch: part of a column. Samples differ in place and time.
:::

**Cube: a patch over a window of times.** The sample is the field on a patch over a window $\mathcal{T}^{(w)}$ of times.

*Cube: a tile with its history*

$$
\vect{y}_n = y(\mat{S}^{(p)}, \mathcal{T}^{(w)}) \in \mathbb{R}^{N_{\mathcal{T}^{(w)}} N_{\Omega^{(p)}}}
$$ (eq-model-stack-sample-cube)

For SSH it is a tile over the last days of maps; for methane, a tile over its last revisits. Local dependence in both space and time sits inside the sample; samples differ in place and window, so the groups are groups of places, and the past the model can see is the window. This is the shape that puts a stretch of the past inside the sample: how much of it each step reads, and whether the cube depends on what came before its window, are still choices.

:::{figure}
:label: fig-model-stack-sample-cube
:no-subfigures:
:width: 70%

```{image} ../../../images/lens_model_stack/sample_cube-light.svg
:class: gs-only-light
:alt: One sample is a patch over a window of times. A grid of places down and times across; sample n is a rectangle of places and times, and another sample is a rectangle at another place over the same window.
```

```{image} ../../../images/lens_model_stack/sample_cube-dark.svg
:class: gs-only-dark
:alt: One sample is a patch over a window of times. A grid of places down and times across; sample n is a rectangle of places and times, and another sample is a rectangle at another place over the same window.
```

A cube: a patch over a window. Samples differ in place and window.
:::

**Variables are a channel of every sample.** A sample may carry $N_{\mathcal{V}_y}$ variables (SSH and SST, or methane and the wind), which multiplies its size; conditioning one variable on another is then the conditioned move, with the other variable in $\vect{u}$. That is where the old univariate and multivariate rows went: they were the structure that lets the game condition on variables, as it conditions on time and space.

| Sample $n$ | Shape | Samples differ in | SSH | Methane |
|---|---|---|---|---|
| point | $y_n \in \mathbb{R}$ | place and time | one along-track anomaly | one TROPOMI pixel |
| temporal block | $\vect{y}_n \in \mathbb{R}^{N_{\mathcal{T}^{(b)}}}$ | site | a tide-gauge record | the emission record of one facility |
| spatial block | $\vect{y}_n \in \mathbb{R}^{N_{\Omega_y}}$ | time | a daily map | a whole scene |
| patch | $\vect{y}_n \in \mathbb{R}^{N_{\Omega^{(p)}}}$ | place and time | a tile of a map | a tile around a facility |
| cube | $\vect{y}_n \in \mathbb{R}^{N_{\mathcal{T}^{(w)}} N_{\Omega^{(p)}}}$ | place and window | a tile over the last days | a tile over its last revisits |

Each shape counts the set it covers ($N_A = \vert A \vert$, as the registry writes every size); a block partitions time, a window may overlap others, and a patch is to space what a window is to time. The sample axis lands on $H_\text{SA}$: what a sample is, is the architecture's "what is an element". In the model anatomy it sets the domain the state of one sample lives on, and so its boundary $\partial \Omega$.

(model-stack-data-first-the-game-on-two-axes)=
## The cross product

**Each cell is one model: a sample shape, and the dependencies the game has added.** Crossing the two axes gives the grid.

:::{figure}
:label: fig-model-stack-game-grid
:no-subfigures:

```{image} ../../../images/lens_model_stack/game_grid-light.svg
:class: gs-only-light
:alt: The game of dependencies as a grid. Down: what one sample is, a point, a temporal block, a spatial block, a patch and a space-time cube. Across: the dependency, parametric, latent, grouped, conditioned, and dynamic in its general form. Each cell says what the model assumes. Under each column, the level of the model stack it lands on. The temporal-block and cube cells of the dynamic column are highlighted: their past sits inside the sample.
```

```{image} ../../../images/lens_model_stack/game_grid-dark.svg
:class: gs-only-dark
:alt: The game of dependencies as a grid. Down: what one sample is, a point, a temporal block, a spatial block, a patch and a space-time cube. Across: the dependency, parametric, latent, grouped, conditioned, and dynamic in its general form. Each cell says what the model assumes. Under each column, the level of the model stack it lands on. The temporal-block and cube cells of the dynamic column are highlighted: their past sits inside the sample.
```

jejjohnson's game as a grid, drawn generically. Down, a bigger sample, so more dependence is modelled inside it; across, one more dependency. Each sample may carry several variables as channels. In the orange cells the sample spans time, so the past it can see sits inside it. The dynamic column stays general: a finite window or Markov is a later choice.
:::

**One rule fills the grid: share and look back only along what differs between samples.** A temporal block is one site over time, so its groups are groups of sites and the past it can see is inside the block. A spatial block is the whole map at one time, so its groups are groups of times (seasons) and its past is the maps before it. A patch or a cube is a place, so its groups are groups of places; a cube also covers a window, so the past it can see is inside it. Whatever a sample covers is modelled jointly inside it, and the dependency axis only acts on what is left.

**Where the sample spans time, the past it can see is bounded by the shape.** In the temporal-block and cube cells of the dynamic column, the block or the window is the stretch of past available inside one sample. It is not yet a memory assumption: inside it the transition can still read one step or all of them, and treating the sample as independent of what came before its first time is a truncation, a choice of its own. A spatial block or a patch reads its past across samples, and there the window or the Markov rung is a choice in the same way.

**The cells say what is assumed; the methods that fit them are a separate question.** The grid is the model stack's: which factors the joint has. How a cell is fitted belongs to the inference stack, and one cell admits several methods. Some common ones:

| Cell | Some methods that fit it | In the stack |
|---|---|---|
| point, conditioned | Gaussian-process regression, optimal interpolation, a neural field | `vardax` `OptimalInterpolation` |
| spatial block, latent | EOFs, probabilistic PCA, a variational autoencoder | |
| any row, grouped | hierarchical Bayes | `plumax.population` `fit_lognormal_size_distribution` |
| temporal block, dynamic | a state-space model, a Kalman filter or smoother | `gaussx` `kalman_filter` |
| spatial block, dynamic | strong- and weak-constraint 4D-Var | `vardax` `StrongFourDVar`, `WeakFourDVar` |
| patch or cube, conditioned or dynamic | a convolutional network on tiles, a learned scheme over a window | |

(model-stack-data-first-every-move-lands-on-a-level)=
## Every move lands on a level

| Move | Form | Lands on | Part of the model anatomy |
|---|---|---|---|
| parametric | $p(\vect{y}_n \mid \gvect{\theta})$ | $H_\text{UN}$ | the observation and parameter lines |
| latent | $p(\vect{y}_n \mid \vect{x}_n) p(\vect{x}_n \mid \gvect{\theta})$ | $H_\text{UN}$ | the observation line as a likelihood around a state; a prior on $\vect{x}$ |
| grouped: fully, partially or non-pooled | $p(\gvect{\theta}_g \mid \gvect{\theta}_\text{pop})$, or one $\gvect{\theta}$, or a $\gvect{\theta}_g$ each | $H_\text{SA}$ heterogeneity, with $H_\text{UN}$ priors | the layout of $\gvect{\theta}$, $\vect{w}$ and $\mat{L}$, and of the prior $p(\vect{x}_0)$ |
| conditioned | $p(\mat{X} \mid \vect{t}, \mat{S}, \mat{U}, \gvect{\theta})$ | the inputs; $H_\text{PP}$ where they enter; $H_\text{SA}$'s coupling | $\vect{u}$, in $S$, $b(\vect{u})$ or $p$ |
| dynamic | $p(\vect{x}_t \mid \vect{x}_{\lt t}, \vect{u}_{\le t}, \gvect{\theta})$ | $H_\text{SA}$, $H_\text{PP}$, and the solve | the drift and transition lines |
| strong or weak constraint | all the mass on the solve, or a spread around it | $H_\text{UN}$ | the transition |
| a window or Markov (later) | the past the transition reads | $H_\text{SA}$ | Markov sets $K = 0$ |
| the sample | a point, a block, a patch or a cube | $H_\text{SA}$: what an element is | the domain $\Omega$ of one sample, and its boundary $\partial \Omega$ |
| variables as channels | $N_{\mathcal{V}_y}$ per sample | $H_\text{CL}$: which quantities are in (which are prognostic, $H_\text{SA}$) | what $\vect{x}$ carries, in every part |

**What the physics route adds, and what the game adds.** Gupta's route brings the form of $F$, which no density of the data can suggest: conservation, a balance, an invariant. The game brings the dependence structure, written out factor by factor, and an explicit prior on every unknown, which a physics model often leaves implicit. Where the physics is strong, the game confirms it rung by rung; where it is weak, the game still reaches a model, with a learned or statistical transition in place of a physical $F$.

(model-stack-data-first-sea-surface-height-from-the-data-side)=
## Sea-surface height, from the data side

The same destination as the overview's SSH example, reached from the other end. The data are along-track SSH anomalies from altimetry, $y_n$ at $(t_n, \vect{s}_n)$.

The samples are points; mapping them onto a grid makes the state a spatial block, one map per time.

| Move | Model | The model anatomy | What it is in practice | In the stack |
|---|---|---|---|---|
| parametric | $p(y_n \mid \gvect{\theta})$ over every track point | no state yet; $\gvect{\theta}$ the parameters of one distribution of the anomaly | a climatology | — |
| latent | $y_n$ a noisy measurement of a true $x_n$ | a state per point, and a likelihood around it, $h$ the identity at the track points | the sea surface apart from the altimeter's noise | — |
| grouped | $\gvect{\theta}_g$ per basin, drawn from one population | the prior's parameters per basin | a basin seen rarely borrows from the rest | — |
| conditioned on $(t, \vect{s})$ | $p(\mat{X} \mid \vect{t}, \mat{S}, \gvect{\theta})$ with a space-time covariance | no tendency; with a Gaussian prior and a Gaussian likelihood around $\mat{H} \vect{x}$, the choice that makes it OI | optimal interpolation, the method behind the operational maps [@bretherton1976] | `vardax` `OptimalInterpolation` |
| conditioned on the wind | the wind as $\vect{u}$ | the wind entering through $S$ (or $B$ with a resolved surface) | a map that follows the wind | `SeasonalWindForcing` as $u$ |
| dynamic, strong | every map a QG run from the first | the eddy closure's anatomy from the process-law page with a deterministic transition: everything follows from $\vect{x}_0$ | strong-constraint 4D-Var | `vardax` `StrongFourDVar` |
| dynamic, weak | $p(\vect{x}_t \mid \vect{x}_{\lt t}, \vect{u}_{\le t}, \gvect{\theta})$ with model error, forced by the wind | the same with a spread around each step: the model error joins the unknowns | weak-constraint 4D-Var, or a Kalman smoother for the reanalysis [@tremolet2006] | `vardax` `WeakFourDVar`; `gaussx` `kalman_filter` |

**The physicist arrives at the same place from above.** Starting from QG ($H_\text{CL}$, $H_\text{SA}$), adding an eddy closure ($H_\text{PP}$) and a model error ($H_\text{UN}$), forced by the wind, observed through the tracks: the last row of the table. The two routes differ in what they trust on the way. The statistician's OI has no dynamics, so it cannot carry an eddy between passes; the physicist's strong-constraint QG has no error, so it cannot correct a wrong closure. The weak-constraint model at the meeting point has both.

**The methane plume plays the same game.** Grouped: an emission rate per facility, drawn from one population, lognormal in `plumax.population` `fit_lognormal_size_distribution` (one choice of population, not the form); a temporal block per facility, its rate over time (`infer_emission_timeseries`); conditioned on the wind, which enters through the plume shape $\vect{g}$ in a likelihood centred on $Q \vect{g}$. The plume never gets a dynamic column of its own: the physics gives $\vect{g}$ in closed form, which is the physics route winning early. In the model anatomy, that closed form is the advection–diffusion tendency made steady and slender, with $Q$ in the source part $S$; the [process-law page](#model-stack-process-law) derives it, and pooling the rates pools a parameter of $S$.

(model-stack-data-first-what-the-game-gives-the-three-stacks)=
## What the game gives the three stacks

**A route when the physics is weak.** For land extremes, a new tracer or a sensor without a forward model, the game is how a model gets built at all, and the levels it lands on say what a later physics model would have to replace.

**A benchmark for attribution.** The evaluation stack's attribution level needs a flexible model that bounds what the data can tell us. The game's model at the same rung, with the same data shape and dependency, is that benchmark: a physics model that loses to it at its own rung has lost information on the way.

**A curriculum.** The rows and columns are an order for teaching: parametric, latent, grouped, conditioned, then dynamic, on samples of growing size. jejjohnson's notebook already ties tutorials to the rows (global mean surface temperature, one weather station in Spain, then several stations and variables).

**An inference stack for free.** Each cell is a joint distribution, so $I_\text{target}$ is whatever is unobserved in it, $I_\text{score}$ is its factor $p(\vect{y}_n \mid \vect{x}_n)$, and moving into the grouped column adds the population $\gvect{\theta}_\text{pop}$ to what can be targeted.

(model-stack-data-first-from-the-data-side-level-by-level)=
## From the data side, level by level

Each level page leads with the rungs it owns and carries a short paragraph read from jejjohnson's game: the [architecture page](#model-stack-architecture) (grouping, and what one sample is) and the [process-law page](#model-stack-process-law) (the transition as the closure) carry it now, and the overview's level outlines carry one each.
