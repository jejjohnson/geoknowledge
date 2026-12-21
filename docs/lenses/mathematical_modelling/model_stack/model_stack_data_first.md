---
title: "The game of dependencies"
subtitle: "GeoStack · lens 3 · the model stack"
short_title: "The game of dependencies"
description: "jejjohnson's game of dependencies: start from the data, add one dependency at a time, and read every model as the assumptions it made; each axis on its own, then their cross product, then where the game meets Gupta's hypothesis ladder."
label: "model-stack-data-first"
date: "2026-12-21"
---

+++ {"part": "abstract"}

jejjohnson's game of dependencies ([research notebook](https://jejjohnson.github.io/research_journal_v2/geo-toc-god/)) builds a model from the data up: start from independent draws of one family, and add one dependency at a time, a hidden state, a group, an input, the past, only when the data show it. Read the other way, it is a list of assumptions: every model is the set of dependencies it added and the independence it kept. This page is the data-first route through the model stack, as [Gupta's hypothesis ladder](#model-stack-theory-first) is the theory-first one. It takes the dependency axis and the sample axis on their own, then their cross product, then plays sea-surface height and a methane plume up the game and back, and ends where the game meets the ladder, at the joint. The joint, the assumption ladder and the model anatomy are on the [overview](#three-stacks).

+++

(model-stack-data-first-where-the-game-starts)=
## Where the game starts

**The game starts from the data, not from what the system must obey.** Before any physics is chosen, a modeller can already ask what the data depend on: is one sample like another, is there a truth behind the instrument, do sites or seasons differ, does the value follow its place, its time or another variable, does it remember its past? jejjohnson's game asks those questions in order, from the strongest independence assumption to the weakest, and each answer adds one factor to the joint: a [parametric](#model-stack-data-first-parametric) family, a [latent](#model-stack-data-first-latent) state, [groups](#model-stack-data-first-grouped), [inputs](#model-stack-data-first-conditioned) and the [past](#model-stack-data-first-dynamic). Beside it runs a second question, [what one sample is](#model-stack-data-first-the-sample-axis), which decides how much of the data sits inside each factor.

:::::::{figure}
:label: fig-model-stack-data-first-game
:class: gs-figure
:no-subfigures:

::::::{grid} 1
:::::{div}
:class: gs-flow gs-flow-levels gs-mm-ladder

:::{div}
:class: gs-flow-title
Built up from the data · read back as assumptions
:::

::::{div}
:class: gs-mm-rungs

:::{div}
:class: gs-step gs-step-data gs-step-dashed
<span class="gs-name">The data</span>{span .gs-tags .gs-lvl}`$\mathcal{D}$`<span class="gs-q">samples of the observable field, cut to a shape</span><span class="gs-q">the sample axis: a point, a block, a patch or a cube</span>
:::

:::{div}
:class: gs-arrow
<span class="gs-arrow-label">each move adds one dependency</span>
:::

:::{div}
:class: gs-step gs-step-fit
<span class="gs-name">Parametric</span>{span .gs-tags .gs-lvl}`$p(\vect{y}_n \mid \gvect{\theta})$`<span class="gs-q">one family for every sample</span><span class="gs-q">assumes: the samples are independent draws</span>
:::

:::{div}
:class: gs-arrow
:::

:::{div}
:class: gs-step gs-step-fit
<span class="gs-name">Latent</span>{span .gs-tags .gs-lvl}`$p(\vect{y}_n \mid \vect{x}_n)$`<span class="gs-q">a truth behind the instrument</span><span class="gs-q">assumes: each observation sees only its own state</span>
:::

:::{div}
:class: gs-arrow
:::

:::{div}
:class: gs-step gs-step-physics
<span class="gs-name">Grouped</span>{span .gs-tags .gs-lvl}`$p(\gvect{\theta}_g \mid \gvect{\theta}_\text{pop})$`<span class="gs-q">what groups of samples share</span><span class="gs-q">assumes: groups are alike enough to borrow from</span>
:::

:::{div}
:class: gs-arrow
:::

:::{div}
:class: gs-step gs-step-describe
<span class="gs-name">Conditioned</span>{span .gs-tags .gs-lvl}`$p(\mat{X} \mid \vect{t}, \mat{S}, \mat{U})$`<span class="gs-q">the state given its place, time and inputs</span><span class="gs-q">assumes: the inputs drive the state, not the reverse</span>
:::

:::{div}
:class: gs-arrow
:::

:::{div}
:class: gs-step gs-step-describe
<span class="gs-name">Dynamic</span>{span .gs-tags .gs-lvl}`$p(\vect{x}_t \mid \vect{x}_{\lt t}, \vect{u}_{\le t})$`<span class="gs-q">each state given its whole past</span><span class="gs-q">stops here: a window or Markov is a later choice</span>
:::

<span class="gs-mm-loop"><span class="gs-mm-loop-lab">add the dependency the residuals still show</span></span>
::::
:::::
::::::

jejjohnson's game of dependencies, drawn conceptually. A model is built down it, from the strongest independence assumption to the weakest, each move keeping the ones above it; a misfit sends it back to the move whose dependency the residuals still carry. The colours are the levels of the model stack each move lands on: uncertainty for the first two, architecture for groups, process law for inputs and the past. The [same game with the stack's libraries](#fig-model-stack-data-first-libraries) is further down, and the [cross product](#fig-model-stack-game-grid) with the sample axis after the axes.
:::::::

**A dependency is information, and it is added, not removed.** Each move lets the data inform something the move before it treated as independent: a parameter shared across sites, a value at one place shared with its neighbour, a state shared with the next. A model with no dependency (independent draws of one family) says only what one sample looks like; a model with every dependency (one joint over everything) has nothing left to learn from, because the dataset is one sample of it. The game climbs between the two, one dependency at a time, and stops when the residuals carry none.

**In the stack's letters, the game fills in the factors of one joint.** Whatever the data are, the world draws states and observations from a joint nobody knows, $p_\text{data}$; the model is a guess at it, with its parameters integrated out:

*The model, a guess at the true joint*

$$
p_\text{data}(\vect{x}_{0:T}, \vect{y}_{1:T} \mid \vect{u}_{0:T}) \approx \int p(\vect{x}_{0:T}, \vect{y}_{1:T}, \gvect{\theta} \mid \vect{u}_{0:T}) \mathrm{d}\gvect{\theta}
$$ (eq-model-stack-data-first-joint)

Here $\vect{x}_{0:T}$ are the states, $\vect{y}_{1:T}$ the observations, $\gvect{\theta}$ every static parameter and $\vect{u}_{0:T}$ the forcing, as on the [overview](#model-stack-data-first-start-from-the-joint). The truth has no $\gvect{\theta}$; parameters belong to the model, which is why they appear only on the right. The data show only the observations, the $\vect{y}$-marginal of $p_\text{data}$, so every factor the game adds to the right is read off what the observations do. It is the same approximation as [Gupta's](#eq-model-stack-theory-first-joint) with the four hypotheses left off the bar: the ladder decides what the joint is conditioned on, the game decides which factors it has. The game reaches the joint the [overview](#model-stack-data-first-start-from-the-joint) writes, and makes two of the [assumption ladder](#model-stack-data-first-the-assumption-ladder)'s rungs on the way, exogenous forcing and observations that depend only on the current state; the rest are later choices, and why Markov is one of them, and not a free one, is [Mori–Zwanzig on the architecture page](#model-stack-architecture-markov-and-what-coarse-graining-leaves-behind). Where it stops is the [model anatomy](#model-stack-data-first-the-general-form-the-model-anatomy), {eq}`eq-model-stack-anatomy`.

**A note on letters.** jejjohnson's notebook writes $\vect{z}$ for the latent and $\vect{x}$ for the covariates, the machine-learning convention. This page uses the stack's letters from the [notation registry](../../../design/notation.md), as every other page of the lens does: $\vect{x}$ for the state, the unobserved quantity the data are about, and $\vect{u}$ for the covariates, the exogenous input that is never inferred. The registry keeps $\vect{z}$ for a latent with no physical meaning of its own (the code of a VAE, EOF coefficients), and the hidden variable here is the physical state: sea-surface height on a grid, a methane field.

(model-stack-data-first-the-game-one-axis-at-a-time)=
## The game, one axis at a time

The game has two axes, and each is worth reading on its own before they are crossed. **The dependency axis** says what the joint of the data is allowed to depend on: a parameter, a hidden variable, a group, an input, the past. **The sample axis** says what one sample $n$ is: a point, a block of time, a map, a patch or a cube. The first decides which factors the joint has; the second decides how much of the data sits inside one of them.

Every move on either axis below adds a factor, assumes something, lands on a level of the model stack, and can fail in Gupta's two ways, read from the data side. **Over-constrained** is a dependency left out: the model assumes independence the data do not have, and the residuals keep a structure the model cannot produce (correlated along a track, clustered by site, following the wind). **Under-constrained** is a dependency the data cannot pin: the move adds more freedom than there are samples to fix it, and the posterior stays where the prior put it. Each move closes with the same two running examples, sea-surface height (SSH) and a methane plume, and the page that opens its level.

(model-stack-data-first-the-dependency-axis)=
### The dependency axis

With $\mathcal{D} = \{\vect{y}_n\}_{n=1}^{N}$ the $N$ samples, each move adds one dependency to their joint. Every move keeps the ones before it.

(model-stack-data-first-parametric)=
#### Parametric: no hidden variable

**What it adds.** The samples are independent draws from one family, and $\gvect{\theta}$ is everything there is to learn.

*Parametric: one family for every sample*

$$
p(\mat{Y}, \gvect{\theta}) = p(\gvect{\theta}) \prod_{n=1}^{N} p(\vect{y}_n \mid \gvect{\theta})
$$ (eq-model-stack-dependency-parametric)

In the model anatomy only the observation line and the parameter line are on: the family and its prior are the whole model.

**What it assumes.** Every sample is exchangeable with every other: no order, no place, no group, nothing behind the observation but noise.

**How it fails.** Over-constrained when the family is too narrow for the data (a Gaussian for a background that is skewed by bright surfaces) or the samples are not exchangeable, which is every move below. Under-constrained when the family is so flexible that $N$ samples cannot pin it (a mixture with as many components as samples).

**On the running examples.** For SSH at one tide gauge, a climatology: one distribution of the anomaly. For methane, one distribution of the background column over a basin.

**Level page.** [The uncertainty](#model-stack-uncertainty): the family and its prior are $H_\text{UN}$.

(model-stack-data-first-latent)=
#### Latent: the truth apart from the instrument

**What it adds.** A hidden variable $\vect{x}_n$ per sample, which the observation measures with error.

*Latent: a hidden variable per sample*

$$
p(\mat{Y}, \mat{X}, \gvect{\theta}) = p(\gvect{\theta}) \prod_{n=1}^{N} p(\vect{y}_n \mid \vect{x}_n) p(\vect{x}_n \mid \gvect{\theta})
$$ (eq-model-stack-dependency-latent)

This is the bridge from the parametric move. Integrating the latent out gives back a density of the data, $p(\vect{y}_n \mid \gvect{\theta}) = \int p(\vect{y}_n \mid \vect{x}_n) p(\vect{x}_n \mid \gvect{\theta}) \mathrm{d}\vect{x}_n$, so a latent is how a family too narrow for the data is made richer: a discrete $\vect{x}_n$ makes a mixture (a plume pixel or a background pixel), a continuous one a noisy truth (the sea surface behind an altimeter's noise). It is also the first time the model says what the data are about, which is why the hidden variable is the state $\vect{x}$. In the model anatomy the observation line becomes a likelihood around a state, and $p(\vect{x}_n \mid \gvect{\theta})$ stands where the initial-state line will be.

**What it assumes.** Each observation sees only its own state, and the errors of two observations are independent given their states: the observation rung of the [assumption ladder](#model-stack-data-first-the-assumption-ladder).

**How it fails.** Over-constrained when the errors are not independent (an altimeter's orbit error, correlated along a pass) or the latent is too simple (two surface types where there are three). Under-constrained when the latent is as large as the data and its prior says nothing, so signal and noise cannot be told apart: any split of $\vect{y}_n$ between $\vect{x}_n$ and the error fits equally well.

**On the running examples.** For SSH, the sea surface apart from the altimeter's noise, or its few leading EOFs (then a $\vect{z}$, since EOF coefficients have no physical meaning of their own). For methane, a pixel that is plume or background, or the column enhancement behind the retrieval's noise.

**Level page.** [The uncertainty](#model-stack-uncertainty): $H_\text{UN}$ owns both factors.

(model-stack-data-first-grouped)=
#### Grouped: what the samples share

**What it adds.** The samples fall into groups $g \in \mathcal{G}$, and the parameters may differ between groups. There are three ways to hold them, set by what sits outside the plate over the groups.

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

Here $g$ indexes the groups, $\mathcal{G}$ is the set of them, and $\gvect{\theta}_\text{pop}$ are the parameters of the population the $\gvect{\theta}_g$ are drawn from; $\gvect{\theta}$ collects all of them. The population is any distribution: a Gaussian with a mean and a scale is one example, not the form. A group is a set of samples that differ along an axis the samples do not cover: sites, seasons, basins, facilities. The [architecture page](#model-stack-architecture-pooling-the-first-move-of-jejjohnson-s-game) draws the three forms as graphs. jejjohnson's notebook's conclusion lives on this move: it is almost always better to pool partially, because sharing a population while keeping parameters per group leaves room to model how the parameters themselves move.

**What it assumes.** The samples within a group are exchangeable, and, when partially pooled, the groups are exchangeable within the population: no group is known in advance to be unlike the rest.

**How it fails.** Over-constrained when the groups are fully pooled but differ (one eddy length scale for the Gulf Stream and the gyre interior), so the residuals cluster by group. Under-constrained when they are not pooled and a group has too few samples (a facility seen once gets a rate its one scene cannot pin). Partial pooling sits between the two, which is why it is the default.

**On the running examples.** For SSH, the prior's parameters per basin, so a basin seen rarely borrows from the rest. For methane, an emission rate per facility, drawn from one population of facilities.

**Level page.** [The architecture](#model-stack-architecture): $H_\text{SA}$'s heterogeneity says how far parameters may differ, with $H_\text{UN}$'s priors on the population.

(model-stack-data-first-conditioned)=
#### Conditioned: on time, space and other variables

**What it adds.** Each hidden variable now depends on inputs: the time and place of its sample, and any other variable, which enters as a covariate in $\vect{u}$.

*Conditioned: the hidden variable given its inputs*

$$
p(\mat{Y}, \mat{X}, \gvect{\theta} \mid \vect{t}, \mat{S}, \mat{U}) = p(\gvect{\theta}) p(\mat{X} \mid \vect{t}, \mat{S}, \mat{U}, \gvect{\theta}) \prod_{n=1}^{N} p(\vect{y}_n \mid \vect{x}_n)
$$ (eq-model-stack-dependency-conditioned)

Here $\vect{t}$, $\mat{S}$ and $\mat{U}$ stack the times, coordinates and covariates of the $N$ samples. Two readings sit inside it. When the prior factorises, $\prod_n p(\vect{x}_n \mid t_n, \vect{s}_n, \vect{u}_n, \gvect{\theta})$, it is a regression: a mean that follows the inputs, residuals independent. When it does not, its covariance in $(t, \vect{s})$ lets a sample at one place and time inform another, and that is what turns scattered observations into a map. In the model anatomy, $\vect{u}$ enters through $S(\vect{x}, \vect{u}; \vect{w})$, through $B(\vect{x}) = b(\vect{u})$, or inside $p$.

**What it assumes.** The covariates are the forcing $\vect{u}$, Gupta's inputs $U$: something that drives the state and is not driven by it, which is why the joint conditions on them rather than giving them a density. This is the exogenous-forcing rung of the assumption ladder.

**How it fails.** Over-constrained when the dependence on the inputs is too rigid: a regression whose residuals still correlate in space, or one length scale for an ocean whose eddies are small in one place and large in another. Under-constrained when it is so flexible that it interpolates the noise: a length scale shorter than the gap between tracks, which is the under-constrained column of the [two failures figure](#fig-model-stack-three-ensembles).

**On the running examples.** For SSH, a map in space and time from along-track points, which is optimal interpolation [@bretherton1976], and the wind as a covariate. For methane, the column enhancement given the wind at the overpass, through the plume's shape.

**Level page.** [The process law](#model-stack-process-law) decides where the inputs enter (a source, a boundary, a coefficient); the [architecture](#model-stack-architecture)'s coupling dial decides whether a variable is a covariate or part of $\vect{x}$.

(model-stack-data-first-dynamic)=
#### Dynamic: each state given its past

**What it adds.** Order the samples in time and let each state depend on the ones before it, from an initial state $\vect{x}_0$.

*Dynamic: each state given its whole past*

$$
p(\mat{Y}, \mat{X}, \gvect{\theta} \mid \mat{U}) = p(\gvect{\theta}) p(\vect{x}_0 \mid \gvect{\theta}) \prod_{t=1}^{T} p(\vect{y}_t \mid \vect{x}_t) p(\vect{x}_t \mid \vect{x}_{\lt t}, \vect{u}_{\le t}, \gvect{\theta})
$$ (eq-model-stack-dependency-dynamic)

This is the chain rule's transition, with only the forcing rung climbed, and the game stops here on purpose. How much of the past the transition reads is a modelling choice made later, on the [assumption ladder](#model-stack-data-first-the-assumption-ladder): a window $\mathcal{T}_x^{(w)}$ of recent states, or one state (Markov), or one state of a larger, augmented $\vect{x}$. [Mori–Zwanzig](#model-stack-architecture-markov-and-what-coarse-graining-leaves-behind) says why the choice is not free. In the model anatomy, the drift and transition lines switch on, with the initial-state line as $p(\vect{x}_0 \mid \gvect{\theta})$.

Whatever the past it reads, $H_\text{UN}$ decides whether the transition has a spread. **Strong constraint:** all its mass on the solve, so every state is a deterministic function of $\vect{x}_0$, the forcing and $\gvect{\theta}$, and observing the states still informs both; it is strong-constraint 4D-Var. **Weak constraint:** a spread around the solve, so the model error joins the unknowns; it is weak-constraint 4D-Var or a filter.

**What it assumes.** The samples have an order, and nothing later drives anything earlier; given the past and the forcing, a state needs nothing else.

**How it fails.** Over-constrained when the transition is trusted more than it deserves: a strong constraint with a wrong drift, which no observation can correct, or a transition that reads too little past for the state it carries (Markov on a coarse state, whose missing scales leave a memory). Under-constrained when the transition is so free that the record cannot pin it: a learned transition with no structure on a short record, or a model error so large that the dynamics carry nothing from one pass to the next.

**On the running examples.** For SSH, quasi-geostrophy carrying an eddy between passes, strong or weak. For methane, the emission rate of one facility over time, and the wind over the hour before the overpass.

**Level page.** The move lands on four: the [architecture](#model-stack-architecture) (how much past), the [process law](#model-stack-process-law) (the form of the drift), [the solve](#model-stack-solve) (which integrates it over a step) and the [uncertainty](#model-stack-uncertainty) (the spread).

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

**How it fails.** Over-constrained when the sample is too small for the dependence that matters: a patch smaller than an eddy, or a tile the plume runs out of, cuts a dependence at the sample's edge that the dependency axis then has to rebuild or lose. Under-constrained when the sample is so large that there are too few of them: a single map of a whole year is one sample, and the parameters shared between samples have nothing to be learned from.

**Level page.** [The architecture](#model-stack-architecture): what one sample is, and the domain it is modelled on.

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


(model-stack-data-first-built-up-revised-by-the-residuals)=
### Built up, revised by the residuals

**Built from the strongest independence down, revised by what the residuals still carry.** Each move keeps the ones before it, so a model is built in the game's order: one family first, the past last. A misfit runs the other way, but not one rung at a time as on [Gupta's ladder](#lens-mathematical-modelling-ladder): the residuals say which dependency is missing. Residuals correlated along a track point at the latent move's errors; residuals that cluster by site or season point at the groups; residuals that follow an input point at the conditioning; residuals correlated from one time to the next point at the past. The sample axis is revised the same way: a dependence cut at the sample's edge shows in the residuals near the edge.

| Move | Question | Assumes | Added when the residuals | Over-constrained | Under-constrained |
|---|---|---|---|---|---|
| parametric | what one sample looks like | exchangeable samples | are not from one family (skewed, heavy-tailed, several modes) | too narrow a family | a family the samples cannot pin |
| latent | what the data are about | each observation sees its own state | carry noise apart from the signal | correlated errors assumed independent | signal and noise not separable |
| grouped | what samples share | exchangeable groups | cluster by site, season or facility | groups pooled that differ | groups with too few samples |
| conditioned | what the state follows | exogenous inputs | follow a time, a place or a variable | too rigid a dependence | so flexible it fits the noise |
| dynamic | what the state remembers | nothing later drives the earlier | correlate from one time to the next | trusted drift, too little past | a free transition on a short record |
| the sample | what one sample is | independence across its edge | show a seam at the edge | too small for the dependence | too few samples |

(model-stack-data-first-the-game-in-the-libraries)=
### The game in the stack's libraries

**The conceptual game, with the stack's libraries on each move.** The [game at the top of the page](#fig-model-stack-data-first-game) says what each move adds; this one says where GeoStack implements it. Most moves are a prior in `pyrox` or an analysis in `vardax`, and the sample axis is `geopatcher`'s, which cuts a field into points, patches and cubes.

:::::::{figure}
:label: fig-model-stack-data-first-libraries
:class: gs-figure
:no-subfigures:

::::::{grid} 1
:::::{div}
:class: gs-flow gs-flow-levels gs-mm-ladder

:::{div}
:class: gs-flow-title
Built up from the data · read back as assumptions
:::

::::{div}
:class: gs-mm-rungs

:::{div}
:class: gs-step gs-step-data gs-step-dashed
<span class="gs-name">The data</span>{span .gs-tags .gs-lvl}`$\mathcal{D}$`<span class="gs-q">points, blocks, patches, cubes</span><span class="gs-libs">geopatcher SpatialPatcher · SpatioTemporalPatcher</span><span class="gs-libs">pipekit Window</span>
:::

:::{div}
:class: gs-arrow
<span class="gs-arrow-label">adds one dependency</span>
:::

:::{div}
:class: gs-step gs-step-fit
<span class="gs-name">Parametric</span>{span .gs-tags .gs-lvl}`$p(\vect{y}_n \mid \gvect{\theta})$`<span class="gs-q">one family, its prior</span><span class="gs-libs">plumax LognormalMark</span>
:::

:::{div}
:class: gs-arrow
:::

:::{div}
:class: gs-step gs-step-fit
<span class="gs-name">Latent</span>{span .gs-tags .gs-lvl}`$p(\vect{y}_n \mid \vect{x}_n)$`<span class="gs-q">mixtures, EOFs, a noisy truth</span><span class="gs-libs">geoops PixelwiseGMM · vardax eof_basis</span><span class="gs-libs">pyrox_gp LatentFactorGPPrior · radtrax NoiseModel</span>
:::

:::{div}
:class: gs-arrow
:::

:::{div}
:class: gs-step gs-step-physics
<span class="gs-name">Grouped</span>{span .gs-tags .gs-lvl}`$p(\gvect{\theta}_g \mid \gvect{\theta}_\text{pop})$`<span class="gs-q">partial pooling</span><span class="gs-libs">plumax.population fit_lognormal_size_distribution</span><span class="gs-libs">pyrox_ssm SharedPlusSiteMarkovGPPrior</span>
:::

:::{div}
:class: gs-arrow
:::

:::{div}
:class: gs-step gs-step-describe
<span class="gs-name">Conditioned</span>{span .gs-tags .gs-lvl}`$p(\mat{X} \mid \vect{t}, \mat{S}, \mat{U})$`<span class="gs-q">maps in space and time, regressions</span><span class="gs-libs">vardax OptimalInterpolation · pyrox_gp GPPrior</span><span class="gs-libs">geonnax NeuralFieldMLP</span>
:::

:::{div}
:class: gs-arrow
:::

:::{div}
:class: gs-step gs-step-describe
<span class="gs-name">Dynamic</span>{span .gs-tags .gs-lvl}`$p(\vect{x}_t \mid \vect{x}_{\lt t}, \vect{u}_{\le t})$`<span class="gs-q">filters, smoothers, 4D-Var</span><span class="gs-libs">gaussx kalman_filter · pyrox_lgm MarkovGP</span><span class="gs-libs">vardax StrongFourDVar · WeakFourDVar</span>
:::

<span class="gs-mm-loop"><span class="gs-mm-loop-lab">add the dependency the residuals show</span></span>
::::
:::::
::::::

Each move keeps the ones above it. The libraries are where a move is implemented, not the only way to fit it: one move admits several methods, and how it is fitted belongs to the inference stack. A strong- or weak-constraint 4D-Var needs a transition, which the physics route supplies (`sesmax`, `plumax`); the game supplies the factors around it.
:::::::

**The cells say what is assumed; the methods that fit them are a separate question.** The grid is the model stack's: which factors the joint has. How a cell is fitted belongs to the inference stack, and one cell admits several methods. Some common ones:

| Cell | Some methods that fit it | In the stack |
|---|---|---|
| point, conditioned | Gaussian-process regression, optimal interpolation, a neural field | `vardax` `OptimalInterpolation`, `pyrox_gp` `GPPrior`, `geonnax` `NeuralFieldMLP` |
| spatial block, latent | EOFs, probabilistic PCA, a variational autoencoder | `vardax` `eof_basis`, `pyrox_gp` `LatentFactorGPPrior` |
| any row, grouped | hierarchical Bayes | `plumax.population` `fit_lognormal_size_distribution` |
| temporal block, grouped and dynamic | a shared process plus one per site | `pyrox_ssm` `SharedPlusSiteMarkovGPPrior` |
| temporal block, dynamic | a state-space model, a Kalman filter or smoother | `gaussx` `kalman_filter`, `pyrox_lgm` `MarkovGP` |
| spatial block, dynamic | strong- and weak-constraint 4D-Var | `vardax` `StrongFourDVar`, `WeakFourDVar` |
| patch or cube, conditioned or dynamic | a convolutional network on tiles, a learned scheme over a window | `geopatcher` `SpatioTemporalPatcher` cuts the samples |

(model-stack-data-first-every-move-lands-on-a-level)=
### Every move lands on a level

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


(model-stack-data-first-sea-surface-height-from-the-data-side)=
## Sea-surface height, up the game and back

**Up: building the model.** The data are along-track SSH anomalies from altimetry, $y_n$ at $(t_n, \vect{s}_n)$; the goal is a daily map, the same destination as on [Gupta's ladder](#model-stack-theory-first-sea-surface-height), reached from the other end. The samples are points; mapping them onto a grid makes the state a spatial block, one map per time. The statistician starts from what the data depend on and adds one dependency at a time.

| Move | Model | The model anatomy | What it is in practice | In the stack |
|---|---|---|---|---|
| parametric | $p(y_n \mid \gvect{\theta})$ over every track point | no state yet; $\gvect{\theta}$ the parameters of one distribution of the anomaly | a climatology | — |
| latent | $y_n$ a noisy measurement of a true $x_n$ | a state per point, and a likelihood around it, $h$ the identity at the track points | the sea surface apart from the altimeter's noise | — |
| grouped | $\gvect{\theta}_g$ per basin, drawn from one population | the prior's parameters per basin | a basin seen rarely borrows from the rest | — |
| conditioned on $(t, \vect{s})$ | $p(\mat{X} \mid \vect{t}, \mat{S}, \gvect{\theta})$ with a space-time covariance | no tendency; with a Gaussian prior and a Gaussian likelihood around $\mat{H} \vect{x}$, the choice that makes it OI | optimal interpolation, the method behind the operational maps [@bretherton1976] | `vardax` `OptimalInterpolation` |
| conditioned on the wind | the wind as $\vect{u}$ | the wind entering through $S$ (or $B$ with a resolved surface) | a map that follows the wind | `SeasonalWindForcing` as $u$ |
| dynamic, strong | every map a QG run from the first | the eddy closure's anatomy from the process-law page with a deterministic transition: everything follows from $\vect{x}_0$ | strong-constraint 4D-Var | `vardax` `StrongFourDVar` |
| dynamic, weak | $p(\vect{x}_t \mid \vect{x}_{\lt t}, \vect{u}_{\le t}, \gvect{\theta})$ with model error, forced by the wind | the same with a spread around each step: the model error joins the unknowns | weak-constraint 4D-Var, or a Kalman smoother for the reanalysis [@tremolet2006] | `vardax` `WeakFourDVar`; `gaussx` `kalman_filter` |

**Back: revising it.** Suppose, as on the ladder, the maps come out too smooth: between passes, the eddies lose energy faster than the next pass says they should, in every season. The game reads the residuals for the dependency they still carry.

1. **Along a track: the latent move's errors.** The residuals are correlated along each pass, because an altimeter's orbit error is. Independent errors were over-constrained; a correlated error fixes the weight on each pass, not the loss of energy between them. The misfit stays.
2. **By basin: the groups.** The residuals are largest in the western boundary currents and smallest in the gyres. One eddy length scale and one model-error variance for every basin was over-constrained; partial pooling across basins fits the variance where the eddies are strong. The loss of energy between passes stays.
3. **From one time to the next: the past.** The residuals at one pass are correlated with the residuals at the next, at the same eddy: the model loses something the state does not carry. The dynamic move was general, but the transition chosen later read one step of a one-layer state, which is Markov on a coarse state, and [Mori–Zwanzig](#model-stack-architecture-markov-and-what-coarse-graining-leaves-behind) says a coarse state leaves a memory. Reading a window of past maps is one fix; augmenting the state is the other.

The game says the state is missing something; it does not say what. The physicist's answer is the lower layer: eddies in the open ocean draw their energy from baroclinic instability, which needs a vertical shear, which needs two layers. That is the [ladder's step 4](#model-stack-theory-first-sea-surface-height), an architecture revision, and the augmented state the game asked for. The routes meet there: the game finds that a dependency is missing, the ladder names it.

**The physicist arrives at the same place from above.** Starting from QG ($H_\text{CL}$, $H_\text{SA}$), adding an eddy closure ($H_\text{PP}$) and a model error ($H_\text{UN}$), forced by the wind, observed through the tracks: the last row of the table. The two routes differ in what they trust on the way. The statistician's OI has no dynamics, so it cannot carry an eddy between passes; the physicist's strong-constraint QG has no error, so it cannot correct a wrong closure. The weak-constraint model at the meeting point has both.

(model-stack-data-first-a-methane-plume)=
## A methane plume, up the game and back

**Up: building the model.** The data are column enhancements around one facility, over many satellite scenes; the goal is its emission rate $Q$, and the rates of the facilities around it. The statistician starts from the pixels.

| Move | Model | The model anatomy | What it is in practice | In the stack |
|---|---|---|---|---|
| parametric | $p(y_n \mid \gvect{\theta})$ over every pixel of the basin | no state yet; one distribution of the background column | the background, and a threshold above it | — |
| latent | $y_n$ a noisy measurement of an enhancement $x_n$, plume or background | a state per pixel, a likelihood around it with the instrument's noise | a plume mask, a retrieval's noise apart from the signal | `NoiseModel`, `PixelwiseGMM` |
| conditioned on the wind | the enhancement given the wind and the downwind distance, $Q \vect{g}$ | $Q$ in the source $S$; the wind in $\vect{u}$, through the plume shape $\vect{g}$ | an emission rate from one scene | `infer_emission_rate` |
| grouped | $Q_g$ per facility, drawn from one population | the source's parameters per facility | a facility seen once borrows from the basin | `plumax.population` `fit_lognormal_size_distribution` |
| dynamic | a temporal block per facility, its rate over time | the source's parameter moves in time | a rate that changes from one overpass to the next | `infer_emission_timeseries` |

The plume never gets a dynamic column for its field: the physics gives $\vect{g}$ in closed form, which is the physics route winning early. In the model anatomy, that closed form is the advection–diffusion tendency made steady and slender, with $Q$ in the source part $S$; the [process-law page](#model-stack-process-law) derives it, and pooling the rates pools a parameter of $S$. The population is lognormal in `plumax`, one choice of population, not the form.

**Back: revising it.** Suppose, as on the ladder, the estimate of $Q$ for one facility changes from scene to scene far more than its noise allows, and the residuals show a plume that bends.

1. **Over bright surfaces: the latent move's errors.** The residuals are structured where the surface is bright, so the noise per pixel is not independent. A structured noise model widens the estimate; it does not straighten the plume. (Structured noise is still a gap in the stack, [applications](#app-application-stack) note 6.)
2. **From one overpass to the next: the past.** Let $Q$ move in time, a temporal block per facility, pooled across facilities. The rate now changes between overpasses, but within one scene the plume still bends.
3. **With the wind's history: the conditioning.** The residuals follow the wind of the hour before the overpass, not the wind at it. The enhancement was conditioned on $\vect{u}_t$ when it depends on $\vect{u}_{\le t}$: the sample has to span time, a cube rather than a patch, and the conditioning has to read the wind's past.

The game says the plume remembers the wind; the physicist says how: a train of puffs, each released into the wind at its time, which is the [ladder's step 4](#model-stack-theory-first-a-methane-plume), `GaussianPuff` in place of `GaussianPlume`.

(model-stack-data-first-where-the-game-meets-the-ladder)=
## Where the game meets the ladder

**Both routes end at the same joint, and they fill different parts of it.** The game starts from the data and adds factors to the joint, {eq}`eq-model-stack-data-first-joint`; the [ladder](#model-stack-theory-first) starts from the physics and decides what the joint is conditioned on, {eq}`eq-model-stack-theory-first-joint`. They meet on the [model anatomy](#model-stack-data-first-the-general-form-the-model-anatomy), {eq}`eq-model-stack-anatomy`: each line of it is reached by a move of the game and owned by a rung of the ladder. The [two routes figure](#fig-model-stack-two-routes) on the overview draws the meeting, and the [ladder's page](#model-stack-theory-first-where-the-ladder-meets-the-game) reads the same meeting line by line from the physics side.

| Move of the game | The rung that owns it | What only the game brings | What only the ladder brings |
|---|---|---|---|
| parametric | $H_\text{UN}$ | a family read off the data, with a prior on every parameter | which parameters exist at all, and their units |
| latent | $H_\text{UN}$ | the noise apart from the signal, from the data's own structure | an observation operator $h$ from the instrument's physics |
| grouped | $H_\text{SA}$, with $H_\text{UN}$ priors | how far parameters differ, learned from the groups | why they differ (a stability class, a basin's stratification) |
| conditioned | the inputs; $H_\text{PP}$ where they enter | which inputs matter, and how much | the form of the entry: a source, a boundary flux, a term in an operator |
| dynamic | $H_\text{SA}$, $H_\text{PP}$, the solve | that the state remembers, and how far back | the form of $F$: conservation, a balance, an invariant |
| strong or weak constraint | $H_\text{UN}$ | the size of the model error the residuals leave | a reason for the spread (an unresolved process) |
| the sample | $H_\text{SA}$ | the shape the data come in, and where its edges cut | a grid, a boundary and what crosses it |
| none | $H_\text{CL}$ | | the constraints: no density of the data suggests a conservation law |

**What each route trusts on the way.** The game trusts the data and adds a dependency only when the residuals show it, so every factor it keeps has evidence; but it cannot invent a law the data do not reveal, and on both running examples it found that something was missing without saying what. The ladder trusts the physics and arrives at a model whose every line has a reason, but it can arrive with a confident model of the wrong structure. Where the physics is strong, the ladder gets there first and the game confirms it move by move; where it is weak (land extremes, a new tracer), the game gets there first and the rungs it lands on say what a later physics model has to replace.

(model-stack-data-first-what-the-game-gives-the-three-stacks)=
### What the game gives the three stacks

**A route when the physics is weak.** For land extremes, a new tracer or a sensor without a forward model, the game is how a model gets built at all, and the levels it lands on say what a later physics model would have to replace.

**A benchmark for attribution.** The evaluation stack's attribution level needs a flexible model that bounds what the data can tell us. The game's model at the same rung, with the same data shape and dependency, is that benchmark: a physics model that loses to it at its own rung has lost information on the way.

**A curriculum.** The rows and columns are an order for teaching: parametric, latent, grouped, conditioned, then dynamic, on samples of growing size. jejjohnson's notebook already ties tutorials to the rows (global mean surface temperature, one weather station in Spain, then several stations and variables).

**An inference stack for free.** Each cell is a joint distribution, so $I_\text{target}$ is whatever is unobserved in it, $I_\text{score}$ is its factor $p(\vect{y}_n \mid \vect{x}_n)$, and moving into the grouped column adds the population $\gvect{\theta}_\text{pop}$ to what can be targeted.

(model-stack-data-first-from-the-data-side-level-by-level)=
## From the data side, level by level

Each level page leads with the rungs it owns and carries a short paragraph read from jejjohnson's game: the [architecture page](#model-stack-architecture) (grouping, and what one sample is) and the [process-law page](#model-stack-process-law) (the transition as the closure) carry it now, and the overview's level outlines carry one each.
