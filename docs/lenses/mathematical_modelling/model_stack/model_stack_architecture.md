---
title: "The system architecture"
subtitle: "GeoStack · lens 3 · the model stack"
short_title: "Architecture"
description: "The architecture level of the model stack: seven dials, heterogeneity resolved, classified or integrated, pooling, and the Markov rung through Mori-Zwanzig."
label: "model-stack-architecture"
date: "2026-12-20"
---

+++ {"part": "abstract"}

Once the conservation laws say what is kept, the architecture says what an element is and how the elements differ: how space and time are carved up, which fields are carried, who talks to whom, and how far each parameter may vary from one element to the next. That last question is the grouped move of jejjohnson's game of dependencies, which has [a page of its own](#model-stack-data-first) as the data-side route through the whole stack; this page takes its grouped move, and its sample axis, what one sample is. The process law on the next level then fills each element with an equation.

+++

(model-stack-architecture-where-it-sits)=
## Where it sits

Gupta's [hypothesis ladder](#lens-mathematical-modelling-ladder) puts the architecture second, after the conservation laws and before the process forms. [Architecture is more than resolution](#lens-mathematical-modelling-architecture-is-more-than-resolution), below, lists the decisions this level holds; the dials after it turn that list into ladders, and the heterogeneity section opens the last of them.

**In the joint, the architecture fixes how the variables are laid out.** The [game of dependencies](#model-stack-data-first) starts every model from the joint $p(\vect{x}_{0:T}, \vect{y}_{1:T}, \gvect{\theta} \mid \vect{u}_{0:T})$ and a ladder of assumptions. The architecture writes no equation; it decides what each symbol in the joint is: the state $\vect{x} \in \mathbb{R}^{D_x}$ with $D_x = N_{\mathcal{V}_x} N_{\mathcal{P}_x} N_{\Omega_x}$ (variables times levels times cells), the times $t$ at which it is held (the solve's step $\Delta t$ fits below them), which subsystems are stacked into $\vect{x}$ and which arrive as forcing $\vect{u}$, and the index set $\mathcal{I}$ over which the parameters are laid out, $\gvect{\theta} = \{\gvect{\theta}_i\}_{i \in \mathcal{I}}$.

**It also owns three rungs of the ladder.** Static parameters, because pooling across time is a pooling choice. Continuous time, because whether time is carved at all, and how finely the state is held in it, is a carving choice; the step that integrates between those times is the solve's. And Markov, the one that is easiest to miss: Mori–Zwanzig says a Markov system projected onto coarser variables is no longer Markov, and picks up a memory of the scales it dropped and a noise from them. Resolve everything and the next state needs only this one; coarsen, and the model must keep a memory or add a state variable that stands for the past. So every resolution choice on this page is also a choice about memory.

The section after the dials derives it.

**Two jobs, one level.** The first is carving: what one element is (a cell, a layer, a puff, a catchment) and how elements are joined. The second is heterogeneity: whether two elements share a parameter, borrow from each other, or go their own way. Gupta puts both on this level because both are fixed before any process form is chosen, and both decide what the model can tell apart.

| What the architecture fixes | Symbol | Example | In the stack |
|---|---|---|---|
| the state's axes and size | $D_x = N_{\mathcal{V}_x} N_{\mathcal{P}_x} N_{\Omega_x}$ | one streamfunction, two layers, 256 × 256 cells | `gridax` `ArakawaCGrid2D`, `ArakawaCGrid3D`; `sesmax_core` `StratificationProfile` |
| the time resolution | when the state is held | steady, or hourly, or daily maps | the solve's step $\Delta t$ fits below it, bounded by stability |
| the coupling | what is in $\vect{x}$, what is in $u$ | a wind prescribed to the plume | `sesmax_core.vertical` `multilayer` lifts a 2-D operator to layers |
| the parameters' layout | $\mathcal{I}$, and how $\gvect{\theta}_i$ are tied | one drag, six stability classes, a rate per source | `plumax.gauss_puff` `get_pg_params`; `plumax.population` `fit_lognormal_size_distribution` |

**The parameters are artifacts of the architecture too.** The process-law page says $\gvect{\theta}$ only exists once the form of $p$ is chosen. It is just as true one level up: there is no "drag in the Gulf Stream" until the architecture has a Gulf Stream element, and no "Pasquill class D width" until it has classes.

(lens-mathematical-modelling-architecture-is-more-than-resolution)=
## Architecture is more than resolution

Gupta names scale, dimension and spatial structure, lumped against distributed. The applications add more decisions on the same rung:

- **Dimension and vertical structure.** 2-D or 3-D; levels, layers or modes; how the column is cut.
- **Time structure.** Steady or transient: one plume, a train of puffs, or a run through time; a snapshot retrieval or a time series.
- **Coupling.** Which subsystems talk, and one way or both: a wind prescribed to the plume, or a plume fed back to the wind.
- **Domain and boundaries.** Closed or open; nested; plane or sphere.
- **Which variables are prognostic.** What the state is, and what is diagnosed from it; [conservation](#model-stack-conservation) says which quantities exist at all.
- **How heterogeneity is represented.** Resolve it, classify it, or integrate over it: [the table below](#lens-mathematical-modelling-heterogeneity-resolve-classify-or-integrate).

(model-stack-architecture-the-ladder-seven-dials-on-one-architecture)=
## The ladder: seven dials on one architecture

That list of decisions becomes a set of dials, each a ladder from the coarsest choice to the richest. Six carve; the seventh, heterogeneity, is the pooling move of jejjohnson's game.

:::{figure}
:label: fig-model-stack-architecture-dials
:no-subfigures:

```{image} ../../../images/lens_model_stack/architecture_dials-light.svg
:class: gs-only-light
:alt: The architecture level as seven dials, each a ladder from the coarsest choice to the richest. Dimension: lumped, a column, a 2-D field, layers or modes, 3-D. Resolution: coarse, eddy-permitting, eddy-resolving. Time: steady, a train of puffs, a run through time. Coupling: prescribed, one way, both ways. Domain: closed, open, nested, on the sphere. State: one prognostic field, a few, every field. Heterogeneity: fully pooled, partially pooled, non-pooled.
```

```{image} ../../../images/lens_model_stack/architecture_dials-dark.svg
:class: gs-only-dark
:alt: The architecture level as seven dials, each a ladder from the coarsest choice to the richest. Dimension: lumped, a column, a 2-D field, layers or modes, 3-D. Resolution: coarse, eddy-permitting, eddy-resolving. Time: steady, a train of puffs, a run through time. Coupling: prescribed, one way, both ways. Domain: closed, open, nested, on the sphere. State: one prognostic field, a few, every field. Heterogeneity: fully pooled, partially pooled, non-pooled.
```

The architecture level as seven dials, drawn generically. Unlike Beucler's dials on a closure, these are not independent: a 3-D state forces a vertical coupling, and a transient run needs a time step. The orange dial is heterogeneity, and its ladder is the pooling move of jejjohnson's game of dependencies. The first six carve the system into elements; the last says what the elements share.
:::

**Dimension: how many axes.** Lumped, where the whole system is one element (a catchment as one bucket, a plume as one number $Q$); a column; a 2-D field; layers or vertical modes; full 3-D. Gupta's lumped against distributed is the two ends.

**Resolution: $\Delta x$, and how often the state is held.** The grid spacing decides which processes are resolved and which are left to the process law, and, by Mori–Zwanzig, how much memory the resolved state needs. It is the dial everyone turns first, and the one that most often stops paying: a map at 1/12° is no sharper than its data allow.

**Time: steady or transient.** One steady plume, a train of puffs released in turn, or a run through time. A steady architecture has no $\Delta t$ and no initial state. That is not what lets the Gaussian plume be inverted in closed form: the column is linear in $Q$, which is just as true of the puffs, and a Gaussian prior and likelihood do the rest (the [approximation page](#inference-stack-approximation) writes it out).

**Coupling: who talks to whom.** A subsystem can be prescribed (its state arrives as forcing $u$), coupled one way, or coupled both ways (its state joins $\vect{x}$). The plume never feeds back on the wind; an ocean model with an interactive atmosphere would.

**Domain: where it ends.** Closed, open with boundary conditions, nested in a coarser model, or on the sphere. Every open boundary is a forcing the architecture has to be told.

**State: what is prognostic.** Which fields are stepped and which are diagnosed from them. QG carries potential vorticity and diagnoses the streamfunction and SSH from it with `sesmax_core` `pv_inversion`; a primitive-equation model carries velocity, temperature and salinity.

**Heterogeneity: what the elements share.** The next two sections.

**Unlike Beucler's dials, these are not independent.** On the process-law page the four dials could be turned one at a time and each drop in error attributed to one of them. Here a 3-D state forces a vertical coupling, a transient run needs a step that the resolution bounds, and a finer grid adds elements that heterogeneity then has to tie together. The dials are a checklist of what was decided, not a basis to search along.

(model-stack-architecture-markov-and-what-coarse-graining-leaves-behind)=
## Markov, and what coarse-graining leaves behind

The Markov rung belongs to this level, and the reason is a derivation worth having on the page: Mori–Zwanzig ([@zwanzig1961; @mori1965], in the form of {cite:t}`chorin2002`). It starts from a model that is Markov in its full state and asks what the resolved part of it obeys.

**First, make the dynamics linear by watching functions of the state.** Take a full model $\mathrm{d}\vect{x} / \mathrm{d}t = F(\vect{x})$, nonlinear in general. Instead of the state, follow any observable $\phi(\vect{x})$, such as the SSH at one point or the mean over a coarse cell. Its evolution is linear in $\phi$, even when $F$ is not:

*The Koopman, or Liouville, view*

$$
\partial_t \phi = \mathcal{L} \phi, \text{ } \mathcal{L} \phi = F(\vect{x}) \cdot \nabla_{\vect{x}} \phi, \text{ } \phi(t) = e^{t \mathcal{L}} \phi
$$

Here $\mathcal{L}$ is the generator of the flow: it acts on functions, and it is linear because the derivative of a sum of observables is the sum of their derivatives.

**Then split what is resolved from what is not.** Choose a projection $\mathcal{P}$ onto the functions of the resolved variables, for SSH the large-scale flow on a 1/4° grid, and let $\mathcal{Q} = \mathcal{I} - \mathcal{P}$ be the rest. For a linear operator, the Dyson (or Duhamel) identity splits the evolution exactly:

*The exact split*

$$
\partial_t e^{t \mathcal{L}} \phi = \underbrace{e^{t \mathcal{L}} \mathcal{P} \mathcal{L} \phi}_{\text{Markov}} + \underbrace{\int_0^t e^{(t - s) \mathcal{L}} \mathcal{P} \mathcal{L} e^{s \mathcal{Q} \mathcal{L}} \mathcal{Q} \mathcal{L} \phi \mathrm{d}s}_{\text{memory}} + \underbrace{e^{t \mathcal{Q} \mathcal{L}} \mathcal{Q} \mathcal{L} \phi}_{\text{``noise''}}
$$

The first term is a function of the resolved state now. The second weights the resolved history by a kernel, $e^{s \mathcal{Q} \mathcal{L}} \mathcal{Q} \mathcal{L}$, which is how the unresolved scales carry the past forward. The third is the evolution of the unresolved part on its own, the orthogonal dynamics.

**The split is exactly additive, and the additivity comes from linearity.** $\mathcal{P} + \mathcal{Q} = \mathcal{I}$ splits any linear operator into a sum with nothing left over. It does not come from the physics, and it does not make the problem easier: the three pieces together are as hard as the full model.

**Four caveats make it honest.** The memory kernel is in general nonlinear in the history; a convolution $\int K(t - \tau) \bar{\vect{x}}(\tau) \mathrm{d}\tau$ is a linearised special case, the one the earlier drafts showed. The "noise" is not random: it is the deterministic evolution of the unresolved initial state $\mathcal{Q} \vect{x}_0$, which we call noise because we do not know it. It is not independent of the memory either: the kernel is $\mathcal{P} \mathcal{L}$ applied to the noise's own evolution. Whether that forces a nonzero memory depends on more than the split: when the full dynamics keeps an invariant measure and $\mathcal{P}$ is the conditional expectation under it (the Hamiltonian, statistical-mechanics setting), the kernel is the noise's autocorrelation, a fluctuation–dissipation relation, and a closure that models one and ignores the other is inconsistent. Outside that setting the pairing is an assumption to state, not an identity: a resolved $x$ driven by a decaying, centred unresolved $z$ ($\dot{x} = z$, $\dot{z} = -z$) has noise and no memory. And $\mathcal{P}$ is a choice: what counts as resolved is exactly the architecture's decision, so every resolution on this page decides how much memory and how much "noise" the model has to supply.

**Where the three pieces land in the model anatomy.** Start from a full model that is Markov and deterministic, $\partial_t \vect{x} = F(\vect{x})$, with everything it knows in $F$. Choose $\mathcal{P}$, and the coarse model's anatomy fills three of its parts from the split: the Markov term is the coarse $f$ plus a closure $p$ that reads only the present, the memory term is $\int_0^t K \mathrm{d}\tau$, and the orthogonal dynamics is the transition's spread around the drift, which an additive model noise $\gvect{\eta}_t$ writes in its simplest form. That is why the anatomy keeps a slot for each: memory and noise are not assumptions added to a model, they are what coarse-graining any Markov model leaves behind. The constraint, boundary and observation lines pass through the projection, and the initial state becomes $\mathcal{P} \vect{x}_0$ alone, with the rest of $\vect{x}_0$ now feeding the noise.

**It is the Reynolds decomposition one level up.** Writing $\vect{v} = \bar{\vect{v}} + \vect{v}'$ is exact and additive, and it produces an exact Reynolds-stress term $\overline{\vect{v}' \vect{v}'}$; closing that term is the whole problem of turbulence modelling. Mori–Zwanzig does the same for time: the split is exact, closing the memory and the noise is the problem.

**For SSH at 1/4°, the pieces have names.** $\mathcal{P}$ keeps the large-scale flow. The eddies the grid cannot hold come back twice: as memory, the effect of past eddy activity on today's mean flow, and as "noise", eddies seeded by small-scale initial conditions we never observed. An eddy closure approximates both. GEOMETRIC carries the eddy energy as a prognostic variable [@mak2018], which turns the memory into a larger state that is Markov again; a stochastic closure approximates the noise. A model that chooses the first rung of the ladder without either has assumed the eddies have no past and no surprises.

(model-stack-architecture-heterogeneity-where-it-goes-then-how-far-it-reac)=
## Heterogeneity: where it goes, then how far it reaches

The first question is where heterogeneity goes: resolve it on the grid, down to the spacing; classify it, so that members of a class share parameters; or integrate over it, as a distribution of sub-grid states. The table below sets the three side by side, and its closing line is the key to this page: classes are architecture, not parameters.

(lens-mathematical-modelling-heterogeneity-resolve-classify-or-integrate)=
### Heterogeneity: resolve, classify or integrate

| Strategy | It assumes | Examples | It fails when |
|---|---|---|---|
| **Resolve** | heterogeneity is explicit down to the grid spacing; below it is a closure's job | an eddy-resolving ocean; 30 m pixels; an Eulerian plume (`EulerianDispersion`) | it costs too much, or the data cannot constrain each cell: under-constrained |
| **Classify** | members of a class share parameters; classes are the units of the model | hydrologic response units; plant functional types; land-cover and surface classes; water masses; Pasquill–Gifford stability classes A to F (`get_pg_params`); source sectors (`LandfillIntensity`) | the class boundaries are wrong, or variance within a class matters: over-constrained |
| **Integrate** | heterogeneity is a distribution over sub-grid states or functions | Gupta's conductivity, a distribution $p(K)$ over sub-grid values; stochastic turbulence (`OUTurbulence`); emission populations (`LognormalMark`, `MixtureLognormalMark`); stochastic parameterisations | the distribution's shape is itself a strong hypothesis |

Classes are architecture, not parameters. Choosing six stability classes, or one surface class per land-cover type, decides what the model can distinguish before any parameter is fitted, and a misfit that follows the classes says the classes are wrong.

**The table leaves the second question open: how far does a parameter reach?** Classifying says the six stability classes have six widths. It does not say whether those six widths know about each other, whether they may drift through the day, or whether they vary within a class from one site to the next. That is a separate choice, made on the index set $\mathcal{I}$, and it is the grouped move of jejjohnson's game of dependencies.

(model-stack-architecture-pooling-the-first-move-of-jejjohnson-s-game)=
## Pooling: the grouped move of jejjohnson's game

jejjohnson's [game of dependencies](#model-stack-data-first) starts from the raw joint distribution of the data and adds one dependency at a time. Its grouped move decides what groups of samples share, and that is this level's heterogeneity question. The [game-of-dependencies page](#model-stack-data-first-the-dependency-axis) writes out the three forms: fully pooled, {eq}`eq-model-stack-pooling-full`; partially pooled, {eq}`eq-model-stack-pooling-partial`; and non-pooled, {eq}`eq-model-stack-pooling-none`. Here they are drawn as graphs.

:::{figure}
:label: fig-model-stack-pooling-plates
:no-subfigures:

```{image} ../../../images/lens_model_stack/pooling_plates-light.svg
:class: gs-only-light
:alt: Three ways to pool across groups, as graphs. In every form each sample n has a hidden variable x_n and an observation y_n, inside a plate over the samples of a group g, inside a plate over the groups. Fully pooled: one parameter θ outside both plates, shared by every group. Partially pooled: a parameter θ_g per group, drawn from a population parameter θ_pop outside the plates. Non-pooled: a parameter θ_g per group, nothing shared.
```

```{image} ../../../images/lens_model_stack/pooling_plates-dark.svg
:class: gs-only-dark
:alt: Three ways to pool across groups, as graphs. In every form each sample n has a hidden variable x_n and an observation y_n, inside a plate over the samples of a group g, inside a plate over the groups. Fully pooled: one parameter θ outside both plates, shared by every group. Partially pooled: a parameter θ_g per group, drawn from a population parameter θ_pop outside the plates. Non-pooled: a parameter θ_g per group, nothing shared.
```

jejjohnson's three pooled forms as graphs, drawn generically. A dashed plate repeats what is inside it, the inner one once per sample of a group, the outer one once per group; the shaded node is observed. Pooling decides what sits outside the plate over the groups and is therefore shared.
:::

**The three forms differ in what sits outside the plate over the groups.** Every sample keeps its own $\vect{x}_n$ in all three. Fully pooled puts the parameters outside, so every group reads the same $\gvect{\theta}$. Non-pooled puts them inside, so each group has its own $\gvect{\theta}_g$, and nothing one group learns helps another. Partially pooled keeps a $\gvect{\theta}_g$ per group inside and a population $\gvect{\theta}_\text{pop}$ outside: each group's parameters are its own, but all are drawn from one population that every group helps to learn.

**In the model anatomy, the plates sit over its parts.** The latent $\vect{x}_n$ is the state of sample $n$, a whole trajectory once there are dynamics, entering through the initial state $\vect{x}_0 \sim p(\vect{x}_0)$ and the tendency. The parameters are those of the closure, the sources, the transition and the likelihood, collected in $\gvect{\theta}$ and $\vect{w}$. And $p(\vect{y}_n \mid \vect{x}_n)$ is the observation line, the likelihood $p(\vect{y}_t \mid \vect{x}_t, \gvect{\theta})$. Pooling is decided part by part: the SSH example below pools the drag inside $p$ while every cell keeps its own state, and the methane example pools the source strength inside $S$ while every plume keeps its own wind.

**The ends are Gupta's two failures.** Fully pooled is over-constrained: it ignores the heterogeneity the data could see, and its misfit follows the sites. Non-pooled is under-constrained: a parameter per element, and too few data to pin each one. jejjohnson's notebook's conclusion, that partial pooling is almost always the better choice, is the middle Gupta's maximum-entropy rule aims at: share exactly as much as the evidence supports.

:::{figure}
:label: fig-model-stack-partial-pooling
:no-subfigures:

```{image} ../../../images/lens_model_stack/partial_pooling-light.svg
:class: gs-only-light
:alt: Partial pooling drawn generically. Eight sites, each with an estimate from its own data alone, the no-pooling estimates, with error bars that are wide where a site has few data. A horizontal line marks the complete-pooling estimate, one value for every site. Arrows pull each site estimate towards the line, further where its error bar is wider: the partial-pooling estimates.
```

```{image} ../../../images/lens_model_stack/partial_pooling-dark.svg
:class: gs-only-dark
:alt: Partial pooling drawn generically. Eight sites, each with an estimate from its own data alone, the no-pooling estimates, with error bars that are wide where a site has few data. A horizontal line marks the complete-pooling estimate, one value for every site. Arrows pull each site estimate towards the line, further where its error bar is wider: the partial-pooling estimates.
```

What partial pooling does, drawn generically. Each site's estimate moves towards the shared one by an amount set by how little its own data say; a site with much data barely moves. How far each site moves is learned from the data through the shared $\gvect{\theta}$: full pooling moves every site onto the dashed line, no pooling moves none.
:::

**Partial pooling leaves room for the parameters to move.** That is the reason jejjohnson's notebook gives for it: with a population shared and the parameters per group, the next moves of the game (conditioning on time, space and other variables, then dynamics) have somewhere to go. What one sample is, a point, a block of time, a map, a patch or a cube, lands on this level too: it is the game's other axis, and it decides how much of the data is modelled jointly inside one sample (the [game's page](#model-stack-data-first-the-sample-axis) has the five shapes).

**The game meets the resolve, classify or integrate table at every cell.** Classify is fully pooled within a class and non-pooled across classes; partial pooling across classes softens the wall, so a class becomes a prior and not a partition. Integrate is the game played below the element, over sub-grid states. Resolve is non-pooled at the grid spacing, unless a prior in space ties the cells, which is the game's conditioned move.

(model-stack-architecture-the-ladder-in-the-stack)=
## The ladder in the stack

GeoStack carries most rungs of both halves of this level, mostly in `plumax`, where the architecture changes between operators while the observation equation stays the same.

| Dial | Rung | In the stack |
|---|---|---|
| time | steady → puffs → particles → a field | `plumax.operators` `GaussianPlume`, `GaussianPuff`, `LagrangianDispersion`, `EulerianDispersion` |
| dimension | a 2-D field → layers | `sesmax_core.vertical` `multilayer`, `sesmax_core` `StratificationProfile`; `geophysix.seawater` `reduced_gravity` for one and a half layers |
| resolution | a fine grid → a coarse one nested in it | `functax.transfer` `coarsen_grid`; `gridax` `ArakawaCGrid1D`, `2D`, `3D` |
| heterogeneity | classify: six stability classes | `plumax.gauss_puff` `get_pg_params` |
| heterogeneity | fully pooled: one rate | `plumax.gauss_puff` `infer_emission_rate` |
| heterogeneity | partial pooling: sources drawn from one population | `plumax.population` `fit_lognormal_size_distribution` (hierarchical Bayes), `LognormalMark` |
| heterogeneity | + time: a rate per release | `plumax.gauss_puff` `infer_emission_timeseries` |
| heterogeneity | + space: a parameter field under a GP prior | not yet as a model parameter; the GP priors in `pyrox` are the pieces |

(model-stack-architecture-where-a-learned-architecture-sits)=
## Where a learned architecture sits

**Every dial has a learnable version.** Resolution: a learned coarse-graining, an operator $\mat{R}$ fitted rather than a block average. Dimension and state: a learned latent space, where the encoder of an autoencoder decides what an element is and $D_z$ replaces $D_x$; this is why a latent emulator only sorts once you know how it is scored. Domain and coupling: graphs and meshes whose edges are learned. Heterogeneity: classes found by clustering (learned response units in place of hand-drawn ones), and the shared parameters $\gvect{\theta}$ of a partially pooled model, which are learned from the data by definition.

**A learned architecture costs structure.** On the design plane of the [process-law page](#model-stack-process-law), it moves a model down the structure axis further than a learned closure does, because what it gives up is the meaning of an element. A learned latent element is not a cell; nothing conserved over a cell is conserved over it, unless $H_\text{CL}$ is imposed again in the latent space.

(model-stack-architecture-the-front-what-each-dial-bought)=
## The front: what each dial bought

**Score each dial by error against cost, holding the rest.** For resolution the reference is a finer run, coarse-grained; the front flattens where the data or the forcing, not the grid, limit the answer. For pooling the cost is the number of free parameters, and partial pooling has a natural count: the effective number of parameters, between one (fully pooled) and $|\mathcal{I}|$ (non-pooled), which held-out error per element turns into a front. The rung to keep is where held-out error on new elements (a new site, a new region) stops dropping.

**Held-out elements are the right test.** Partial pooling makes a prediction no other rung makes: a new element draws its latent from $p(\vect{x}_n \mid \gvect{\theta})$. A split that holds out whole elements scores exactly that, which is the evaluation stack's condition level with the elements as the blocks.

(model-stack-architecture-failures-and-maximum-entropy-at-this-level)=
## Failures and maximum entropy at this level

An architecture is **over-constrained** when it cannot represent what the data see: too coarse a grid, too few layers, a steady plume in a gusting wind, classes whose boundaries are in the wrong place, one parameter where the sites differ. The sign is a misfit that follows the elements: residuals stratified by class or by site, which the outer loop's [diagnosis table](#lens-mathematical-modelling-diagnose) points at this level. It is **under-constrained** when it carves finer than the data constrain: a parameter per cell, a field with no prior, a grid finer than the forcing is known.

**Architecture is the hardest level to estimate**, as the outer loop's [step 4](#lens-mathematical-modelling-revise-architecture) says, because a wrong closure can make a right architecture look wrong. Gupta's answer, written up by {cite:t}`gharari2021`, is to average the process laws out: compare candidate architectures with random closures drawn from the least informative distribution that still obeys the physics, so that only the architecture is being compared. The evaluation stack's attribution level uses the same move in the other direction: relax $H_\text{SA}$ alone, and the information gained is what the architecture was losing.

(model-stack-architecture-the-running-examples)=
## The running examples

(model-stack-architecture-example-a-map-of-sea-surface-height)=
### Example: a map of sea-surface height

*QG under altimetry tracks*

| Dial | Today | Richer | What it buys |
|---|---|---|---|
| dimension | one and a half layers: one active layer over a deep one at rest | two or three layers, or vertical modes from a stratification profile | baroclinic eddies, and a surface signal that is not all first mode |
| resolution | 1/4° | 1/12°, eddy-resolving | small eddies, if the tracks can see them: a mapped field's effective resolution runs from about 100 km at high latitudes to several hundred near the equator [@ballarotta2019] |
| time | a run through a window of days | the same | — |
| domain | a closed box | open boundaries nested in a global product | eddies that enter the region, and a boundary to estimate |
| heterogeneity | one bottom drag $r$, fully pooled | a drag per region (boundary current, interior) partially pooled; then $r(\vect{s})$ under a spatial prior | damping that follows the topography, without a free parameter per cell |

In the model anatomy, this is the eddy closure of the [process-law page](#model-stack-process-law) with the bottom drag as the closure $p$ and its coefficient turned into a field over position $\vect{s}$. The constraint (PV inversion), the boundary, the initial state and the observation are unchanged, and memory stays off.

*The rung that would be new: a drag field held by a prior*

$$
\partial_t q = -J(\psi, q) \underbrace{- r(\vect{s}) \nabla^2 \psi}_{p(q; \gvect{\theta})} + S(\vect{u}; \vect{w}), \text{ } \log r(\vect{s}) \sim \mathcal{GP}(\log \bar{r}, k_s)
$$

This is the drift line; the transition and the likelihood are those of the process-law page. The log keeps the drag positive; the length scale of $k_s$ is the pooling, short where the drag may change from one cell to the next and long where one value should hold across a basin.

(model-stack-architecture-example-the-emission-rate-of-a-methane-plume)=
### Example: the emission rate of a methane plume

*From one source to a population*

| Dial | Today | Richer | What it buys |
|---|---|---|---|
| time | a steady plume, `GaussianPlume` | puffs, then particles, then a field: `GaussianPuff`, `LagrangianDispersion`, `EulerianDispersion` | a wind that changes during the overpass |
| coupling | the wind prescribed | the same: a plume never feeds back on the wind | — |
| heterogeneity, classify | six stability classes, A to F | widths from measured turbulence, which the process-law page treats as leaving this level | no class boundary to get wrong |
| heterogeneity, pooling | one rate $Q$ per scene | rates of many sources from one lognormal population; then a rate per release, $Q_i(t)$ | a rate for a source seen once, borrowed from the rest; an intermittent source told from a steady one |

In the model anatomy, each source is the plume of the [process-law page](#model-stack-process-law): steady, solved in closed form, observed through a likelihood centred on $Q \vect{g}$. The rate $Q$ is a parameter of the source part $S$. What this level adds is an index $j$ over sources and a prior that ties their rates together.

*Partial pooling across sources*

$$
\log Q_j \sim \mathcal{N}(\mu_Q, \tau_Q^2), \text{ } \vect{y}_j \sim p(\vect{y}_j \mid Q_j \vect{g}_j), \text{ } j = 1, \dots, J
$$

Each source $j$ keeps the plume's likelihood, centred on $Q \vect{g}$, with its own plume shape $\vect{g}_j \in \mathbb{R}^{N_{\Omega_y}}$. What changes is the architecture above it: the $J$ rates are no longer separate unknowns but draws from one population with median $e^{\mu_Q}$ and spread $\tau_Q$, which is what `fit_lognormal_size_distribution` fits. A weak plume, seen once, then gets a rate near the population's rather than a wide interval of its own.

(model-stack-architecture-from-the-data-side)=
## From the data side

**On the data-side route, this level is one move and one axis of jejjohnson's game.** The grouped move decides what groups of samples share, and the sample axis decides what one sample is: a point $(t_n, \vect{s}_n)$, a block of time, a map, a patch or a cube. A statistician reaches this level after a parametric density and a latent, and before any dynamics, so the architecture is fixed before there is a drift to carry it, which is the same order as Gupta's.

(model-stack-architecture-where-this-page-meets-the-other-levels)=
## Where this page meets the other levels

**With the conservation laws, on symmetries.** A symmetry is a law of the system and lives on the [conservation page](#model-stack-conservation); the architecture is where it is usually broken, by a grid that is not isotropic or a domain with walls.

**Above, the conservation laws.** What $H_\text{CL}$ conserves is conserved over an element, so the carving decides where the budget closes. A learned latent element breaks this unless the law is imposed again.

**Below, the process law.** The architecture hands the process law its elements and its parameter layout. A width per stability class is a process law on a classified architecture; a learned width from turbulence features removes the classes, which is why the process-law page flags that rung as leaving its level.

**Beside it, uncertainty.** Pooling fixes which unknowns are shared and how; the shape of the shared distribution (Gaussian, lognormal, a GP with a given kernel) is a prior, and priors belong to $H_\text{UN}$. The uncertainty page links back here for the structure and keeps the shapes.

**Across, the inference stack.** Partial pooling adds the shared $\gvect{\theta}$ to what $I_\text{target}$ can ask for: the population's median and spread, not only each source's rate. And a population of sources is where amortizing pays, because the same inference runs once per source.
