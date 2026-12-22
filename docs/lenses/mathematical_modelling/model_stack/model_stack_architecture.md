---
title: "The system architecture"
subtitle: "GeoStack · lens 3 · the model stack"
short_title: "Architecture"
description: "The second rung of Gupta's hypothesis ladder: how a system is carved into elements, what the carving leaves behind, and what the elements share; then their cross product, then sea-surface height and a methane plume, there and back."
label: "model-stack-architecture"
date: "2026-12-21"
---

+++ {"part": "abstract"}

The system architecture is the second rung of [Gupta's hypothesis ladder](#model-stack-theory-first), $H_\text{SA}$: what an element of the model is, and how the elements differ. This page asks two questions on their own: how the system is carved, and what the elements share. Between them sits what every carving leaves behind, a closure, a memory and a noise. Then it crosses the two questions, runs two small experiments, and takes sea-surface height and a methane plume through the rung and back.

+++

(model-stack-architecture-where-it-sits)=
## Where this rung starts

**An architecture is a choice of what to average over.** The [conservation laws](#model-stack-conservation) gave us the budget of any box. Now we have to say which boxes. A 1/4° ocean model has one number for a piece of sea of about 25 km by 25 km, and whatever happens inside that piece is gone from the model before a single equation is written. The hypothesis is that those differences do not matter, or that something else will account for them.

Write $\Omega_i$ for element $i$ (a grid cell, a layer, a puff, a catchment), $\vert \Omega_i \vert$ for its volume and $x(\vect{s}, t)$ for the field the laws talk about. The model carries the element's mean, and the mean obeys an equation with one term too many:

*The mean of an element, and what its tendency is made of*

$$
\begin{aligned} \bar{x}_i(t) &= \frac{1}{\vert \Omega_i \vert} \int_{\Omega_i} x(\vect{s}, t) \mathrm{d}\vect{s} && \text{what the model carries} \\ \partial_t \bar{x}_i &= \underbrace{f(\bar{\vect{x}})_i}_{\text{the law, on the means}} + \underbrace{\overline{f(x)}_i - f(\bar{\vect{x}})_i}_{\text{what the carving left out}} && \text{how it changes} \end{aligned}
$$ (eq-model-stack-architecture-element)

Here $f$ is the tendency the laws give, $\bar{\vect{x}} \in \mathbb{R}^{N_\Omega}$ stacks the means of the $N_\Omega$ elements, and $\overline{f(x)}_i$ is the mean of the true tendency over element $i$. The second bracket is zero only when the law cannot tell a field from its mean, which for an ocean with eddies in it is never. The [process law](#model-stack-process-law) will have to guess that bracket. The architecture decides how big it is, and what the guess is allowed to look at.

The rung has a second half. Each element could have its own parameters, or all of them could use the same ones, and we fix that before any parameter is estimated. So there are two questions: how is the system carved, and what do the pieces share?

:::::::{figure}
:label: fig-model-stack-architecture-questions
:class: gs-figure
:no-subfigures:

::::::{grid} 1
:::::{div}
:class: gs-flow gs-flow-levels gs-mm-ladder

:::{div}
:class: gs-flow-title
How it is carved · then what the pieces share
:::

::::{div}
:class: gs-mm-rungs

:::{div}
:class: gs-step gs-step-physics
<span class="gs-name">The state</span>{span .gs-tags .gs-lvl}`$\vect{x}$ or $\vect{u}$`<span class="gs-q">what is stepped, and what is only told to the model</span><span class="gs-q">rules out: feedback on what is prescribed</span>
:::

:::{div}
:class: gs-arrow
<span class="gs-arrow-label">fewer states the model can tell apart</span>
:::

:::{div}
:class: gs-step gs-step-physics
<span class="gs-name">Space</span>{span .gs-tags .gs-lvl}`$\Omega_i$`<span class="gs-q">what one element is, and how many there are</span><span class="gs-q">rules out: anything smaller than an element</span>
:::

:::{div}
:class: gs-arrow
:::

:::{div}
:class: gs-step gs-step-physics
<span class="gs-name">Time</span>{span .gs-tags .gs-lvl}`$t \in \mathcal{T}_x$`<span class="gs-q">when the state is held, if it changes at all</span><span class="gs-q">rules out: anything that comes and goes in between</span>
:::

:::{div}
:class: gs-arrow
:::

:::{div}
:class: gs-step gs-step-physics
<span class="gs-name">The edge</span>{span .gs-tags .gs-lvl}`$\partial \Omega$`<span class="gs-q">where the system stops, and what crosses there</span><span class="gs-q">rules out: a cause outside, unless it is told</span>
:::

:::{div}
:class: gs-arrow
:::

:::{div}
:class: gs-step gs-step-describe gs-step-dashed
<span class="gs-name">What is left behind</span>{span .gs-tags .gs-lvl}`$p, K, \gvect{\eta}_t$`<span class="gs-q">a closure, a memory and a noise</span><span class="gs-q">handed to the rungs below</span>
:::

:::{div}
:class: gs-arrow
:::

:::{div}
:class: gs-step gs-step-fit
<span class="gs-name">What the pieces share</span>{span .gs-tags .gs-lvl}`$\gvect{\theta}_i$`<span class="gs-q">one value for all, one each, or one population</span><span class="gs-q">rules out: differences nobody allowed for</span>
:::

<span class="gs-mm-loop"><span class="gs-mm-loop-lab">read the residual by element</span></span>
::::
:::::
::::::

The architecture rung, drawn conceptually: four ways to carve, what they leave behind, and what the pieces share. A misfit comes back by asking which elements it follows. The [same rung with the stack's libraries](#model-stack-architecture-the-ladder-in-the-stack) is further down.
:::::::

(lens-mathematical-modelling-architecture-is-more-than-resolution)=
## How the system is carved

Resolution is the choice everyone thinks of first, and it is one of four. The four are not independent (a second layer needs something to pass between the layers, and a finer grid needs a shorter step), but each can be wrong on its own.

(model-stack-architecture-the-state)=
### The state: what is stepped, and what is told

The laws say which quantities exist. The architecture says which of them the model steps forward, which it works out from those, and which arrive from outside. QG steps one field, the potential vorticity, and works out the streamfunction and the sea-surface height (SSH) from it. The wind that drives it is forcing, $\vect{u}$: the model is told the wind, and the wind never hears back.

That is a hypothesis about coupling. It says that the ocean does not change the wind enough to matter, which is fair for a week and doubtful for a season. For a methane plume it is as good as exact. Moving the wind from $\vect{u}$ to $\vect{x}$ makes the coupling go both ways, and the model then needs a law for it, an initial value and an error.

The state is over-constrained when something that answers back is prescribed. It is under-constrained when a variable is carried that no observation sees and no law ties to the rest, so that it drifts wherever the prior lets it.

(model-stack-architecture-space)=
### Space: what one element is

An element can be the whole system (a catchment as one bucket, a plume as one number $Q$), a column, a cell of a 2-D field, a layer, or a cell of a 3-D field. Gupta calls the two ends lumped and distributed. The number of elements then sets the length of the state, $D_x = N_{\mathcal{V}_x} N_{\mathcal{P}_x} N_{\Omega_x}$: variables, times vertical levels, times cells.

We can put that number next to the data. Take a box of 10° by 10° with one layer and one variable. At 1/4° it has $40 \times 40 = 1600$ unknowns per day, and at 1/12° it has $120 \times 120 = 14{,}400$. One altimeter of the Jason type gives about 150 points in that box on an average day. So the data pin neither grid. The rest has to come from the dynamics, which carry information from one pass to the next, and from what the cells share.

The physics asks for a different number. An eddy has to be several cells wide before a grid can carry it, and its size follows the deformation radius $L_d$ [@hallberg2013]. At 35° north $L_d$ is around 35 km, which is one and a half cells at 1/4° and between four and five at 1/12°. The first grid permits eddies and gets them wrong, and the second resolves the larger ones.

Space is over-constrained when a process that matters is smaller than an element, or lives in a dimension the model does not have: one layer cannot have a current that changes with depth. It is under-constrained when the elements are finer than anything that could tell them apart. A map at 1/12° is no sharper than its data and its dynamics make it, and the effective resolution of mapped altimetry runs from about 100 km at high latitudes to several hundred near the equator [@ballarotta2019].

(model-stack-architecture-time)=
### Time: when the state is held

The first choice is whether there is time at all. A steady plume has no initial state and no step, and it is right as long as the wind and the source hold still while the gas crosses the scene: 5 km at 5 $\mathrm{m\ s^{-1}}$ takes 1000 s, so about 17 minutes. Past that, a train of puffs puts time back, each puff released into the wind of its own moment.

If there is time, the second choice is how often the state is held: hourly, daily, one map per window. This is not the solver's step. The [solve](#model-stack-solve) takes whatever step stability asks for, a few minutes perhaps, and nobody sees the states in between. A *held* state is one that can meet an observation and take a model error.

Time is over-constrained when the system changes between two held states or inside a steady one. It is under-constrained when the state is held more often than the forcing is known: an hourly ocean state driven by a daily wind has 23 hours that nothing speaks for.

(model-stack-architecture-the-edge)=
### The edge: where the system stops

Every model stops somewhere. The domain can be closed, open with values given at the boundary, nested in a coarser model that supplies them, or the whole sphere, which has no sides. An open boundary is a forcing we have to be told, the line $B(\vect{x}) = b(\vect{u})$ of the anatomy, and its errors travel inward. With eddies drifting west at 4 $\mathrm{km\ day^{-1}}$, an error at the eastern edge of a map is 120 km inside after a month.

The edge is over-constrained when we close a side that is open, and the eddies pile up against a wall that is not there. It is under-constrained when everything outside is left free: the boundary values can then explain any misfit near the edge, and the interior learns nothing from it.

(model-stack-architecture-markov-and-what-coarse-graining-leaves-behind)=
## What the carving leaves behind

The second bracket in {eq}`eq-model-stack-architecture-element` depends on what happens inside the elements, which the model no longer knows. Part of it can be guessed from the means. The rest comes back in two ways: the past starts to matter, and one state can have two different futures.

(model-stack-architecture-one-state-two-futures)=
### One coarse state, two futures

We take the tracer from the [conservation page](#model-stack-conservation-the-budget-kept-in-four-ways), which drifts and spreads around a ring of 128 cells. On those cells the next state follows exactly from this one. Now we keep only the means over wider cells of 16, and put a patch of tracer near the left wall of one of them, or its mirror image near the right wall.

:::{figure}
:label: fig-model-stack-architecture-twins
:no-subfigures:

```{image} ../../../images/lens_model_stack/architecture_twins-light.svg
:class: gs-only-light
:alt: Two tracer patches with the same coarse means, now and one step later. Left, one patch sits near the left wall of a wide cell and the other near its right wall; the means over the wide cells are the same. Right, after a drift of four fine cells, the first patch is still in the cell and the second has mostly crossed into the next, so the means differ.
```

```{image} ../../../images/lens_model_stack/architecture_twins-dark.svg
:class: gs-only-dark
:alt: Two tracer patches with the same coarse means, now and one step later. Left, one patch sits near the left wall of a wide cell and the other near its right wall; the means over the wide cells are the same. Right, after a drift of four fine cells, the first patch is still in the cell and the second has mostly crossed into the next, so the means differ.
```

One coarse state, two futures. Curves are the tracer on the fine cells, dashed lines the walls of the wide cells, and bars the means over them (drawn side by side, and three times larger). Left, now: the two patches have the same means. Right, one held step later: they do not. Computed.
:::

To the coarse model the two are one state. One step later, the first patch is still in its cell and 61% of the second has left. No function of the coarse state can give both answers, and that includes a neural network with all the data in the world.

What would help is yesterday. If the cell filled up a moment ago, the patch is near the wall it came in through. If it has been full for a while, the patch is about to leave. The past of the means says where inside the cell the tracer is, and so the coarse model has a use for memory that the fine one never had.

(model-stack-architecture-how-long-is-the-memory)=
### How long the memory is

We can measure this. Start the ring from random patches about two cells wide, and ask how well the next means can be predicted from the last one, two, up to six coarse states. Everything here is linear and Gaussian, so the best possible prediction has a formula, and the error below is what no model reading that much of the past can beat.

:::{figure}
:label: fig-model-stack-architecture-memory
:no-subfigures:

```{image} ../../../images/lens_model_stack/architecture_memory-light.svg
:class: gs-only-light
:alt: The error of the best possible prediction of the next coarse state, as a percentage of its spread, against how many past states it reads. On the fine cells the error is zero from one state on. With cells 8 wide it falls from 25 to near zero at two states. With cells 16 wide it falls from 37 to 15, 7 and under 1 at four states. An open dot at one state, for cells 16 wide with a slope carried beside each mean, sits at 8.
```

```{image} ../../../images/lens_model_stack/architecture_memory-dark.svg
:class: gs-only-dark
:alt: The error of the best possible prediction of the next coarse state, as a percentage of its spread, against how many past states it reads. On the fine cells the error is zero from one state on. With cells 8 wide it falls from 25 to near zero at two states. With cells 16 wide it falls from 37 to 15, 7 and under 1 at four states. An open dot at one state, for cells 16 wide with a slope carried beside each mean, sits at 8.
```

How much of the past a coarse state needs. The tracer moves four fine cells between two held states. The open dot reads one state, but a larger one: each wide cell carries its mean and a slope. Computed, on synthetic data.
:::

On the fine cells one state is enough, which is what Markov means. With cells 16 wide, a model that reads only the last state is wrong by 37% of the spread, and nothing below this rung can repair it. Reading two states brings it to 15%, three to 7%, and four to less than 1%. Four states is how long the tracer takes to cross a cell of 16 at four cells per state. We tried other speeds, and the memory was never longer than the crossing.

An eddy drifting at 4 $\mathrm{km\ day^{-1}}$ takes six days to cross a cell of 25 km, so a model of daily maps at 1/4° should expect to need some of those days.

There is another way out, the open dot in the figure. Give each wide cell a second number, a slope that says which side of it the tracer is on, and a single state brings the error from 37% to 8%. The memory went into a larger state. Ocean models do this too: GEOMETRIC carries the energy of the eddies it cannot see as a variable of its own [@mak2018].

(model-stack-architecture-the-exact-split)=
### The exact split: Mori–Zwanzig

The ring is a special case of a general result [@zwanzig1961; @mori1965], written here in the form of {cite:t}`chorin2002`. Take a full model $\mathrm{d}\vect{x} / \mathrm{d}t = F(\vect{x})$, and follow any number $\phi(\vect{x})$ computed from its state, for instance the mean over one coarse cell. Even when $F$ is nonlinear, the evolution of $\phi$ is linear in $\phi$:

*Following a function of the state makes the dynamics linear*

$$
\begin{aligned} \mathcal{L} \phi &= F(\vect{x}) \cdot \nabla_{\vect{x}} \phi && \text{the generator} \\ \partial_t \phi &= \mathcal{L} \phi && \text{the evolution} \\ \phi(t) &= e^{t \mathcal{L}} \phi && \text{its solution} \end{aligned}
$$ (eq-model-stack-architecture-koopman)

Now let $\Pi$ project onto the functions of the coarse state alone, and $\Pi_\perp = 1 - \Pi$ keep the rest. Choosing $\Pi$ is choosing the architecture. For a linear operator the evolution then splits exactly into three:

*What a coarse state obeys, exactly*

$$
\begin{aligned} \partial_t e^{t \mathcal{L}} \phi &= e^{t \mathcal{L}} \Pi \mathcal{L} \phi && \text{the present} \\ &+ \int_0^t e^{(t - \tau) \mathcal{L}} \Pi \mathcal{L} e^{\tau \Pi_\perp \mathcal{L}} \Pi_\perp \mathcal{L} \phi \mathrm{d}\tau && \text{memory} \\ &+ e^{t \Pi_\perp \mathcal{L}} \Pi_\perp \mathcal{L} \phi && \text{``noise''} \end{aligned}
$$ (eq-model-stack-architecture-mori-zwanzig)

The first line reads the coarse state now. In the [model anatomy](#model-stack-data-first-the-general-form-the-model-anatomy) it is the coarse $f$ and a closure $p$ that looks only at the present. The second reads the coarse past, and it is the integral with the kernel $K$. The third is the detail inside the elements at the start, evolving on its own. We call it noise because we do not know it, though nothing about it is random: in the figure on the ring, it is what is left after the window has told us all it can. An additive model noise $\gvect{\eta}_t$ is its simplest stand-in.

So the closure, the memory and the noise are what averaging any Markov model leaves behind, whether or not the modeller writes them down. A coarse model without a memory and without a noise has made two hypotheses: that its unresolved scales have no past, and no surprises.

The split is exact, but the three lines together are as hard as the full model. It is the Reynolds decomposition once more, where writing $\vect{v} = \bar{\vect{v}} + \vect{v}'$ costs nothing and the stress $\overline{\vect{v}' \vect{v}'}$ is the whole problem. The memory and the noise also come from the same hidden scales, and the [uncertainty page](#model-stack-uncertainty) says when the size of one fixes the other.

(model-stack-architecture-heterogeneity-where-it-goes-then-how-far-it-reac)=
## What the elements share

The elements are not all alike. The bottom is rough under one cell and smooth under the next, and one facility leaks a hundred times more than its neighbour. First we decide where those differences go, and then how far one element may learn from another.

(lens-mathematical-modelling-heterogeneity-resolve-classify-or-integrate)=
### Where the differences go: resolve, classify or integrate

| Strategy | It assumes | Examples | It fails when |
|---|---|---|---|
| **Resolve** | the differences are explicit down to the element; below it is a closure's job | an eddy-resolving ocean; 30 m pixels; an Eulerian plume (`EulerianDispersion`) | the data cannot constrain each element: under-constrained |
| **Classify** | members of a class are the same | hydrologic response units; plant functional types; water masses; the Pasquill–Gifford stability classes A to F (`get_pg_params`) | the class boundaries are wrong, or the spread within a class matters: over-constrained |
| **Integrate** | the differences are a distribution over sub-grid states | Gupta's conductivity, a distribution $p(K)$ over sub-grid values; stochastic turbulence (`OUTurbulence`); emission populations (`LognormalMark`) | the shape of the distribution is wrong, and it is a strong hypothesis |

Classes are architecture and not parameters. Choosing six stability classes decides what the model can distinguish before anything is fitted, and a misfit that follows the classes says that the classes are wrong.

(model-stack-architecture-pooling-the-first-move-of-jejjohnson-s-game)=
### How far a parameter reaches: pooling

Saying that there are six classes does not say whether their six widths know about each other. This is the grouped move of the [game of dependencies](#model-stack-data-first-grouped), and there are three answers: [one set of parameters](#eq-model-stack-pooling-full) for every group, [a set for each group](#eq-model-stack-pooling-none) on its own, or a set for each group [drawn from one population](#eq-model-stack-pooling-partial).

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

The three ways to pool, drawn generically. A dashed plate repeats what is inside it, the inner one once per sample and the outer one once per group; the shaded node is observed. What sits outside the plate over the groups is shared.
:::

The two ends are Gupta's two failures. Fully pooled is over-constrained: it cannot see differences the data show, and its residuals cluster by group. Non-pooled is under-constrained: a group seen once gets a value its one observation cannot pin. Partial pooling sits between them, and the data decide how close to either end. A group with many observations keeps its own value, and a group with few is pulled towards the population. It also does something neither end can: it predicts a group nobody has seen, by drawing its parameters from the population.

(model-stack-architecture-the-cross-product)=
## The cross product

**Each cell is one hypothesis: a kind of element, and what its elements share.**

:::{figure}
:label: fig-model-stack-architecture-sharing
:no-subfigures:

```{image} ../../../images/lens_model_stack/architecture_sharing-light.svg
:class: gs-only-light
:alt: How the system is carved against what the elements share. Down, a grid cell, a layer, a class, a time, a site. Across, fully pooled, partially pooled, non-pooled. Grid cell: one drag for the basin; a drag field, alike nearby; a drag per cell. Layer: one viscosity for the column; a profile, smooth in depth; a viscosity per layer. Class: the class does not matter; six widths around one curve; a width per class. Time: a steady rate; a rate that drifts; a rate per overpass. Site: one rate for every facility; rates from one population; a rate per facility.
```

```{image} ../../../images/lens_model_stack/architecture_sharing-dark.svg
:class: gs-only-dark
:alt: How the system is carved against what the elements share. Down, a grid cell, a layer, a class, a time, a site. Across, fully pooled, partially pooled, non-pooled. Grid cell: one drag for the basin; a drag field, alike nearby; a drag per cell. Layer: one viscosity for the column; a profile, smooth in depth; a viscosity per layer. Class: the class does not matter; six widths around one curve; a width per class. Time: a steady rate; a rate that drifts; a rate per overpass. Site: one rate for every facility; rates from one population; a rate per facility.
```

How the system is carved (down) against what the elements share (across), drawn generically. The orange row is the one this page [runs](#fig-model-stack-architecture-carving).
:::

**One rule fills the grid: carve for the process, share for the data.** The elements should be as small as the process needs, and the sharing as strong as the data need. The common mistake is to use the first to fix the second, and coarsen a grid because its parameters are noisy.

(model-stack-architecture-carving-against-sharing)=
### Carving against sharing, in one run

We take a section of the ocean whose bottom drag changes smoothly along it, by a factor of about 1.6 either way (a standard deviation of 0.5 in the logarithm). It is measured at 60 random places, each time with an error as large as the variation itself. We carve the section into 1 to 120 elements, give each one value, and estimate the values in four ways: fully pooled, non-pooled, and partially pooled twice, once with the elements drawn from one population in no order and once with neighbours alike.

:::{figure}
:label: fig-model-stack-architecture-carving
:no-subfigures:

```{image} ../../../images/lens_model_stack/architecture_carving-light.svg
:class: gs-only-light
:alt: The error of an estimated drag against the number of elements the section is carved into, for four ways of sharing. Fully pooled stays flat at 0.46. Non-pooled falls to 0.25 at 8 elements and climbs back to 0.47 at 120. One population falls to 0.25 at 8 and climbs to 0.42. Neighbours alike falls to 0.20 at 20 elements and stays there.
```

```{image} ../../../images/lens_model_stack/architecture_carving-dark.svg
:class: gs-only-dark
:alt: The error of an estimated drag against the number of elements the section is carved into, for four ways of sharing. Fully pooled stays flat at 0.46. Non-pooled falls to 0.25 at 8 elements and climbs back to 0.47 at 120. One population falls to 0.25 at 8 and climbs to 0.42. Neighbours alike falls to 0.20 at 20 elements and stays there.
```

The error of the estimated log drag against how finely the section is carved, for four ways of sharing. Root-mean-square error against the true curve, averaged over 200 synthetic sections of 60 measurements each. Computed; every shared fit sets its own hyperparameters by maximum marginal likelihood.
:::

With nothing shared, the error has a minimum. It falls as the elements get small enough to follow the drag, reaches 0.25 at 8 elements, and climbs again as each element is left with fewer measurements. At 120 elements it is as bad as using one value for the whole section. This is where the advice not to resolve more than the data can pin comes from, and it is good advice for a model that shares nothing.

When neighbours are alike the minimum is gone. The error falls to 0.20 by 20 elements and stays there up to 120, twice as many elements as measurements. The fit has learned how far a measurement reaches along the section, and cutting the section finer does not change that distance. So the physics can set the grid.

How we share matters as much as whether we do. Drawing the elements from one population with no order helps a little and then fails in the same way (0.42 at 120 elements), because it pulls a lonely element towards the mean of the section when the useful information is next door. It is the right choice for facilities, which have no neighbours in this sense, and the wrong one for cells.

(model-stack-architecture-the-front-what-each-dial-bought)=
### What each choice costs

Finer cells cost compute: halving the spacing in two dimensions gives four times the cells and, for a scheme limited by the flow, half the step, so eight times the work. Sharing costs little to run, but a length scale or a population is a hypothesis like any other, and a wrong one spreads an error from one element to the rest.

To see what a choice bought, hold out whole elements and not single observations: a facility, a region, a season. A model that shares nothing has no prediction there at all, and a partially pooled one is tested on exactly what it claims. This is the [condition level](#evaluation-stack-condition) of the evaluation stack.

(model-stack-architecture-where-a-learned-architecture-sits)=
### Where a learned model sits

A learned model has an architecture in this sense too. The patch of a transformer is an element, the past frames it reads are its memory, and weights shared across the domain are full pooling. An autoencoder goes further and learns the elements, with a latent $\vect{z} \in \mathbb{R}^{D_z}$ in place of $\vect{x}$. That has a price on the rung above: a latent coordinate is not a place, so nothing is conserved over it unless the law is imposed again after decoding.

(model-stack-architecture-failures-and-maximum-entropy-at-this-level)=
## The whole rung

In the [model anatomy](#model-stack-data-first-the-general-form-the-model-anatomy) the rung writes no term of its own. It decides what the symbols are:

*The model anatomy: what this rung fixes*

$$
\begin{aligned} \partial_t \underbrace{\vect{x}}_{\text{elements}} &= f(\vect{x}) && \text{drift: resolved dynamics} \\ &+ p(\vect{x}, \vect{x}_{\lt t}, \vect{u}; \gvect{\theta}) && \text{drift: closure} \\ &+ S(\vect{x}, \vect{u}; \vect{w}) && \text{drift: sources} \\ &+ \underbrace{\int_0^t K(\vect{x}(t - \tau), \tau) \mathrm{d}\tau}_{\text{needed or not}} && \text{drift: memory} \\ \underbrace{\vect{x}_t}_{\text{held when}} &\sim p(\vect{x}_t \mid \vect{x}_{\lt t}, \vect{u}, \gvect{\theta}, \vect{w}) && \text{transition} \\ c_\text{eq}(\vect{x}) &= \vect{0} && \text{constraints} \\ c_\text{ineq}(\vect{x}) &\le \vect{0} && \text{inequalities} \\ B(\vect{x}) &= b(\vect{u}) \text{ on } \underbrace{\partial \Omega}_{\text{the edge}} && \text{boundaries} \\ \vect{x}_0 &\sim p(\vect{x}_0) && \text{initial state} \\ \vect{y}_t &\sim p(\vect{y}_t \mid \vect{x}_t, \gvect{\theta}) && \text{observation} \\ (\gvect{\theta}, \vect{w}) &\sim p(\underbrace{\gvect{\theta}}_{\text{shared how}}, \vect{w}) && \text{parameters} \end{aligned}
$$

This is [the anatomy](#eq-model-stack-anatomy) with its symbols annotated, and they are defined there. Of the [assumption ladder](#model-stack-data-first-the-assumption-ladder) the rung owns three steps: parameters fixed in time (sharing across times), how much of the past the transition reads (the memory above), and continuous time (whether time is carved at all).

| The choice | In the model anatomy | Over-constrained | Under-constrained | The misfit follows |
|---|---|---|---|---|
| the state | $\vect{x}$ against $\vect{u}$ | something that answers back is prescribed | a variable nothing observes or ties down | the prescribed variable |
| space | $D_x$, and what an element is | the process is smaller than an element | elements nothing can tell apart | a scale, or a depth |
| time | when $\vect{x}_t$ is held | the system changes in between | held more often than the forcing is known | the lag |
| the edge | $\partial \Omega$ | an open side closed | the outside left free | the distance to the edge |
| the memory | $K$ needed or not | a coarse state taken as Markov | a window longer than the record can pin | the past of the residual itself |
| the sharing | the layout of $\gvect{\theta}$ | one value where the elements differ | a value each, with few data | the group |

**The last column is the diagnosis.** A wrong parameter is wrong everywhere in the same way, while a wrong architecture is wrong in a pattern, and the pattern has the shape of the element that was missing. So before revising we plot the residual by class, by layer, by lag and by distance to the edge, as the outer loop's [diagnosis table](#lens-mathematical-modelling-diagnose) asks.

It is still the hardest rung to revise, because a wrong closure can make a right architecture look wrong. {cite:t}`gharari2021` answer this by averaging the closures out: they compare architectures with process laws drawn at random among those the physics allows. In the outer loop this is [step 4](#lens-mathematical-modelling-revise-architecture), after the values and the process law.

(model-stack-architecture-the-ladder-in-the-stack)=
### The rung in the stack's libraries

| The choice | Rungs available | In the stack |
|---|---|---|
| the state | the wind prescribed | `plumax` `to_prescribed_wind`; `sesmax_core` `pv_inversion` for what is diagnosed |
| space, across | 1-D, 2-D and 3-D grids, and a coarse grid nested in a fine one | `gridax` `ArakawaCGrid1D`, `ArakawaCGrid2D`, `ArakawaCGrid3D`; `functax.transfer` `coarsen_grid` |
| space, in depth | one and a half layers, layers, modes | `geophysix.seawater` `reduced_gravity`; `sesmax_core` `StratificationProfile`, `ModalTransform`, `multilayer` |
| time | steady, puffs, particles, a field | `plumax.operators` `GaussianPlume`, `GaussianPuff`, `LagrangianDispersion`, `EulerianDispersion` |
| sharing: classes | six stability classes, a width each | `plumax.gauss_puff` `get_pg_params` |
| sharing: full | one emission rate | `plumax.gauss_puff` `infer_emission_rate` |
| sharing: partial | rates from one population; a rate per release | `plumax.population` `fit_lognormal_size_distribution`; `plumax.gauss_puff` `infer_emission_timeseries` |
| sharing: neighbours alike | a parameter field under a Gaussian-process prior | not yet as a model parameter; the priors in `pyrox` are the pieces |

The clearest gap is the last row, which is the one that did best in the run above.

(model-stack-architecture-example-a-map-of-sea-surface-height)=
## Sea-surface height, through the rung and back

**There: choosing the elements.** The data are along-track SSH anomalies and the goal is a daily map, as on the [ladder page](#model-stack-theory-first-sea-surface-height). The conservation rung left us with potential vorticity, $q$, tied to the streamfunction.

| The choice | For the map | What it rules out | Why |
|---|---|---|---|
| the state | $q$ is stepped, $\psi$ and SSH follow from it; the wind is told | an ocean that changes its wind | a map needs a week or two of memory, not a season |
| space | one and a half layers (an active one over a deep one at rest), at 1/12° | a current that changes with depth | $L_d$ is four to five cells wide |
| time | held daily | tides and fast waves | the goal is a daily map |
| the edge | open, nested in a global product | eddies that pile up at a wall | the region is a cut through a larger ocean |
| the sharing | one drag for the basin | rough and smooth bottoms | to be revised if the residuals follow the topography |

If they do, a drag per cell would be 14,400 unknowns. The run above says what to do instead, which is to make it a field whose neighbours are alike:

*A drag for every cell, held together by a prior*

$$
\begin{aligned} \partial_t q &= -J(\psi, q) && \text{drift: advection} \\ &- r(\vect{s}) \nabla^2 \psi && \text{drift: bottom drag, the closure } p \\ &+ S(\vect{u}; \vect{w}) && \text{drift: wind, the source} \\ \log r(\vect{s}) &\sim \mathcal{GP}(\log \bar{r}, k) && \text{the drag field} \end{aligned}
$$ (eq-model-stack-architecture-drag-field)

Here $J$ is the Jacobian, $r(\vect{s})$ the drag at position $\vect{s}$ and $\bar{r}$ its typical value. The logarithm keeps the drag positive, and the length scale of the kernel $k$ is the sharing.

**Back: reading the residual.** Suppose the map is good on the day of a pass and gets worse until the next one, and that every eddy has a residual of the same shape: two lobes of opposite sign, one on its western side and one on its eastern side. That is an eddy in the wrong place. The model's eddies are arriving late.

How late can be worked out. In a model with one moving layer, long waves and large eddies drift west at about $\beta L_d^2$, with $\beta$ the change of the Coriolis parameter with latitude. At 35° north that is $1.9 \times 10^{-11} \times (3.5 \times 10^4)^2 \approx 0.023\ \mathrm{m\ s^{-1}}$, or 2 $\mathrm{km\ day^{-1}}$. Suppose the altimeter sees them moving at twice that. After the ten days between two passes, the model's eddy is 20 km behind, which is more than two cells.

We start with what is cheapest. An orbit error is long and lies along the track, and it does not follow eddies. A different viscosity or drag makes the eddies weaker or stronger and leaves them just as late. One value does work: raise $L_d$ from 35 km to 50 km and the speed doubles, because it goes with the square. This is the trap on this rung. $L_d$ is something we can compute from temperature and salinity, and the water column says 35. A parameter that fits only at a value we know to be false is standing in for a part the model does not have.

The missing part is the depth. {cite:t}`chelton1996` saw this in the first years of TOPEX/Poseidon, waves moving faster than the standard theory outside the tropics, and {cite:t}`killworth1997` showed that much of the difference comes from the mean current changing with depth, which alters the potential vorticity the waves travel on. With a single moving layer, a mean current carries the long waves along and shifts their potential vorticity by amounts that cancel, so no current can speed them up. So the revision is a second and a third layer (`BaroclinicQG`), with $L_d$ back at the value the stratification gives. The closure is then chosen again, since it was tuned to one layer. The ladder page reached the same revision from another residual, eddies that lost their energy.

(model-stack-architecture-example-the-emission-rate-of-a-methane-plume)=
## A methane plume, through the rung and back

**There: from one source to a population.** The data are column enhancements around many facilities, some seen once and some many times, and the goal is the emission rate $Q$ of each.

| The choice | For the plumes | What it rules out | Why |
|---|---|---|---|
| the state | one number per facility, $Q_j$; the wind is told | a plume that changes the wind | the plume is a trace gas |
| space | a point source and a closed-form plume | an area source | the facility is smaller than a pixel |
| time | steady | a source or a wind that changes during the scene | 17 minutes to cross 5 km |
| the edge | open downwind | gas that comes back | the wind carries it out |
| the sharing | rates from one population; dispersion widths from six classes | a facility unlike any other | most facilities are seen once or twice |

The sharing is where this problem differs from a map. The facilities have no neighbours, so they are drawn from one population:

*Every facility keeps its rate, and all of them inform the population*

$$
\begin{aligned} \log Q_j &\sim \mathcal{N}(\mu_Q, \tau_Q^2) && \text{the population} \\ \vect{y}_j &\sim p(\vect{y}_j \mid Q_j \vect{g}_j) && \text{scene } j \end{aligned}
$$ (eq-model-stack-architecture-population)

Here $j = 1, \dots, J$ runs over the facilities, $\vect{y}_j \in \mathbb{R}^{N_{\Omega_y}}$ is the scene and $\vect{g}_j \in \mathbb{R}^{N_{\Omega_y}}$ the plume of a unit source, $e^{\mu_Q}$ is the median rate and $\tau_Q$ the spread of the logarithms.

In numbers, take a median of 100 $\mathrm{kg\ h^{-1}}$ and $\tau_Q = 1$, and suppose one overpass measures $\log Q$ with a standard error of 0.7 (about a factor of two). A facility estimated at 1000 $\mathrm{kg\ h^{-1}}$ from a single overpass keeps a weight of $1 / (1 + 0.7^2) = 0.67$ on its own data, and its pooled estimate is $100 \times 10^{0.67} \approx 470\ \mathrm{kg\ h^{-1}}$. If five overpasses average to the same 1000, the weight is 0.91 and the estimate about 810. So a single large value is read partly as luck until it is seen again.

**Back: reading the residual.** Now suppose one facility, watched through an afternoon, seems to drop its rate by 17% between two scenes half an hour apart, and other facilities in the region drop at the same time. What changed for all of them is the weather: the wind picked up, and the stability class went from B to C.

A plume fitted in shape is compared with a template whose width comes from the class. By Briggs's open-country formulas the crosswind width at 1 km is 153 m in class B and 105 m in class C. Suppose the true plume is 129 m wide in both scenes, halfway between. For a Gaussian section the fitted rate is off by a factor that depends only on the two widths:

*The rate a template of the wrong width returns*

$$
\frac{\hat{Q}}{Q} = \frac{\sqrt{2} \sigma_\text{class}}{\sqrt{\sigma_\text{class}^2 + \sigma_\text{true}^2}}
$$ (eq-model-stack-architecture-class-switch)

where $\sigma_\text{class}$ is the width of the template and $\sigma_\text{true}$ the width of the plume. This gives 1.08 in class B and 0.89 in class C, so a steady 1000 $\mathrm{kg\ h^{-1}}$ is reported as 1080 and then as 890. The leak did not change. The model has six kinds of weather, and the afternoon crossed from one to the next.

The cheap suspects do not explain it. The instrument noise is the same in both scenes, and refitting $Q$ is what produced the jump. Another set of formulas for the widths moves both numbers and keeps the step, since it has the same six classes. So the residual follows the class, and the class is the part to revise. We can soften the walls, with six widths drawn around one smooth curve, or remove them, with a width computed from measured turbulence, which hands the question to the [process law](#model-stack-process-law). In both cases a plume halfway between B and C gets a width halfway between.

The [budget of a section](#model-stack-conservation-example-the-emission-rate-of-a-methane-plume) is a good check here, because the width is nowhere in it. If the flux through a section does not jump when the class does, the jump was ours. And if the residual follows the lag along the plume instead of the class, it is time that was carved wrongly, and the plume becomes a [train of puffs](#model-stack-theory-first-a-methane-plume), as on the ladder page.

(model-stack-architecture-from-the-data-side)=
## Where the architecture meets the game

**The game of dependencies reaches this rung twice.** Its [grouped move](#model-stack-data-first-grouped) is the sharing, and its [sample axis](#model-stack-data-first-the-sample-axis) (what one sample is: a point, a block of time, a map, a patch or a cube) is the carving, done on the data instead of on the system. The two can disagree: a model on 1/12° cells that is trained on patches of 500 km cannot learn a dependence longer than the patch.

The data can also find what this rung got wrong, because an architecture fails in patterns and patterns are what the game looks for. A residual that is correlated from one pass to the next is a missing memory, and one that clusters by facility is a missing group. What the game cannot do is name the missing part. It would have found that the eddies are late, and added a dependence on the last few maps to correct for it. The second layer comes from the ladder. [Gupta's page](#model-stack-theory-first-where-the-ladder-meets-the-game) reads the same meeting line by line.

(model-stack-architecture-where-this-page-meets-the-other-levels)=
## Where this rung meets the other levels

**The [conservation laws](#model-stack-conservation) are kept over an element.** The carving decides where the walls of each budget are.

**The [process law](#model-stack-process-law) is written for these elements.** It fills the bracket in {eq}`eq-model-stack-architecture-element`, so a closure tuned at 1/4° is a closure for 1/4°, and changing the carving means choosing it again. This rung says whether it may read the past; the process law says how.

**The [uncertainty](#model-stack-uncertainty) takes what is left.** The detail inside the elements that neither the closure nor the memory explains becomes model error. The rung also decides that parameters are drawn from a population, and the uncertainty decides the population's shape: lognormal, Gaussian, or a Gaussian process with a given kernel.

**[The solve](#model-stack-solve) and [the emulator](#model-stack-emulator) inherit the elements.** The solve takes its own steps between the held states, and refining it does not refine the model. An emulator of a coarse model needs the same window of the past as the model does, so one that reads a single coarse state stops improving at some size, however much data it is given.

**In the inference stack, sharing changes the question.** With a population, the [target](#inference-stack-target) can be the median rate of a region as well as the rate of each facility, and the first is often known much better than any of the second.
