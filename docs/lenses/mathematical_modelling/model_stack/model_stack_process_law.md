---
title: "The process law"
subtitle: "GeoStack · lens 3 · the model stack"
short_title: "Process law"
description: "The third rung of Gupta's hypothesis ladder: the closure that stands in for what an element cannot resolve; what it reads, how free its form is, then their cross product, then sea-surface height and a methane plume, there and back."
label: "model-stack-process-law"
date: "2026-12-22"
---

+++ {"part": "abstract"}

The process law is the third rung of [Gupta's hypothesis ladder](#model-stack-theory-first), $H_\text{PP}$: the equation that stands in for everything an element cannot resolve. It is where the parameters are born. This page asks two questions on their own: what the closure reads, and how free its form is. Then it crosses them, tests fourteen closures on a toy atmosphere, and takes sea-surface height and a methane plume through the rung and back.

+++

(model-stack-process-law-where-it-sits)=
## Where this rung starts

**A process law is a guess at a term we cannot compute.** The [conservation laws](#model-stack-conservation) said that the tendency is a flux divergence plus a source. The [architecture](#model-stack-architecture) averaged that over elements and was left with [one term too many](#eq-model-stack-architecture-element): what the motion inside an element does to its mean. For an ocean model at 1/4° this is the stirring by every eddy smaller than about 100 km. The model has no variable for those eddies, so somebody has to write their effect as a function of the variables it does have. That function is the closure, $p$, and writing it is this rung.

When a finer model exists, we can compute what the closure is aiming at. Let $\vect{x}_\text{fine} \in \mathbb{R}^{D_\text{fine}}$ be the fine state, $\mat{R} \in \mathbb{R}^{D_x \times D_\text{fine}}$ the average over the coarse elements, $F_\text{fine}$ the fine tendency and $f$ the resolved dynamics of the coarse model:

*The subgrid tendency, and the hypothesis about it*

$$
\begin{aligned} \vect{p}_\text{sub} &= \mat{R} F_\text{fine}(\vect{x}_\text{fine}) - f(\mat{R} \vect{x}_\text{fine}) && \text{what the coarse model misses} \\ \vect{p}_\text{sub} &\approx p(\vect{x}, \vect{x}_{\lt t}, \vect{u}; \gvect{\theta}) && \text{the process law} \end{aligned}
$$ (eq-model-stack-process-law-target)

Here $\vect{x} = \mat{R} \vect{x}_\text{fine} \in \mathbb{R}^{D_x}$ is the coarse state, $\vect{x}_{\lt t}$ its past, $\vect{u}$ the forcing and $\gvect{\theta} \in \mathbb{R}^{D_\theta}$ the parameters. The first line is a fact about two models (`sesmax_param.residual` computes it). The second is a hypothesis, and it can fail in two places: the arguments of $p$ and its form.

**The parameters are artifacts of the form.** Until $p$ is written there is nothing to estimate. Write the bottom drag as `LinearDrag` and there is a rate $r$, in $\mathrm{s^{-1}}$. Write it as `QuadraticDrag` and $r$ is gone; there is a drag coefficient $C_d$ instead, with no units. No data set contains a value of $r$, only an ocean that slows down.

:::::::{figure}
:label: fig-model-stack-process-law-questions
:class: gs-figure
:no-subfigures:

::::::{grid} 1
:::::{div}
:class: gs-flow gs-flow-levels gs-mm-ladder

:::{div}
:class: gs-flow-title
What the closure reads · then how free its form is
:::

::::{div}
:class: gs-mm-rungs

:::{div}
:class: gs-step gs-step-physics
<span class="gs-name">The cell</span>{span .gs-tags .gs-lvl}`$p(\vect{x}_i)$`<span class="gs-q">the state here, now</span><span class="gs-q">rules out: a flux that depends on anything else</span>
:::

:::{div}
:class: gs-arrow
<span class="gs-arrow-label">the closure is told more</span>
:::

:::{div}
:class: gs-step gs-step-physics
<span class="gs-name">Another field</span>{span .gs-tags .gs-lvl}`$p(\vect{x}_i, \vect{u}_i)$`<span class="gs-q">a second variable, or the forcing</span><span class="gs-q">rules out: a cause that is in neither</span>
:::

:::{div}
:class: gs-arrow
:::

:::{div}
:class: gs-step gs-step-physics
<span class="gs-name">The neighbours</span>{span .gs-tags .gs-lvl}`$p(\vect{x}_{\mathcal{N}(i)})$`<span class="gs-q">gradients, and the scale of the flow</span><span class="gs-q">rules out: an effect from further away</span>
:::

:::{div}
:class: gs-arrow
:::

:::{div}
:class: gs-step gs-step-physics
<span class="gs-name">The past</span>{span .gs-tags .gs-lvl}`$p(\vect{x}, \vect{x}_{\lt t})$`<span class="gs-q">what the hidden scales were doing</span><span class="gs-q">rules out: a memory longer than the window</span>
:::

:::{div}
:class: gs-arrow
:::

:::{div}
:class: gs-step gs-step-fit gs-step-dashed
<span class="gs-name">How free the form is</span>{span .gs-tags .gs-lvl}`$\gvect{\theta}$`<span class="gs-q">a constant, a formula, a learned curve in a kept form, a free map</span><span class="gs-q">fix every part of the form we are sure of</span>
:::

<span class="gs-mm-loop"><span class="gs-mm-loop-lab">read the residual against the state</span></span>
::::
:::::
::::::

The process-law rung, drawn conceptually: four things a closure can read, and how free its form is. A misfit comes back as a curve, when the residual is plotted against what the closure did or did not read. The [same rung with the stack's libraries](#model-stack-process-law-the-ladder-in-the-stack) is further down.
:::::::

(model-stack-process-law-the-ladder-four-dials-on-one-closure)=
## What the closure reads

{cite:t}`beucler2025pareto` ask why one closure does better than another, and find four sources of added value. Three of them are about what the closure is given: more fields, more space and more time. The fourth is the form, and it has its own section below.

(model-stack-process-law-the-cell)=
### The cell

The least a closure can read is the state of its own cell. A linear drag, $p(\vect{v}) = -r \vect{v}$ with $\vect{v}$ the velocity, needs nothing else. This assumes that two cells with the same state have the same hidden motion inside them.

It is over-constrained when they do not: a current of 20 $\mathrm{cm\ s^{-1}}$ over a smooth bottom and over a ridge gets the same drag. It is hard to be under-constrained here, which is why it is a good place to start.

(model-stack-process-law-another-field)=
### Another field

The closure can also be told a second variable, or some of the forcing. The stress of the wind on the sea depends on the wind relative to the water, so a stress that reads the current as well as the wind takes energy out of eddies, and one that reads only the wind does not. For a plume, it can be the measured turbulence of the air instead of a stability class.

A field is worth adding when the residual follows it. It is under-constrained when the field merely goes along with the process in the training data: a closure given the latitude will use it as a stand-in for the Coriolis parameter, the stratification and the winds all at once, and it will be wrong when one of them changes and the latitude does not.

(model-stack-process-law-the-neighbours)=
### The neighbours

One cell has no gradient. Reading the cells around it gives the closure slopes and curvatures, and with them the notion of scale. A diffusion $\nu_2 \nabla^2 q$ of the potential vorticity $q$ reads the nearest cells, and a biharmonic one, $-\nu_4 \nabla^4 q$, the next ones as well. The wider stencil lets it tell a wave of two cells from an eddy of eight, and we will see [what that is worth](#fig-model-stack-process-law-damping) for a map of sea-surface height.

It is over-constrained when the cause is further away than the stencil: internal waves break far from where they were made. It is under-constrained when a network reads a wide patch and there are few independent patches to learn from.

(model-stack-process-law-the-past)=
### The past

The architecture page showed that [a coarse state has a memory](#model-stack-architecture-how-long-is-the-memory). That rung says whether the past is needed, and this one says how it is used. There are three ways: read a window of past states; write the integral with a kernel $K$; or carry the hidden part as one more variable, such as the energy of the unresolved eddies.

There is a simple reason why the past helps so much. If we know the coarse state and its neighbours now and a moment ago, we know the tendency. Take away the resolved part and what is left is what the closure *was*, and the hidden scales have not changed much since. This is also the danger. Inside a running model the past was made by the closure itself, so it learns from its own mistakes, as [the runs below](#model-stack-process-law-inside-the-model) suggest.

(model-stack-process-law-how-free-the-form-is)=
## How free its form is

Now we fix what the closure reads and ask how it turns that into a flux. There are four stops between a single number and a network.

**A constant.** The form is given by an argument, and one number is fitted: $-r \vect{v}$, $\nu_2 \nabla^2 q$. It is over-constrained when the number would have to change with the flow. A viscosity that is right for a quiet gyre is wrong for the jet beside it.

**A formula that follows the flow.** The coefficient itself depends on the state, by an argument about scales. Smagorinsky's viscosity is $\nu_S = (C_S \Delta)^2 \Vert \mat{S} \Vert$, with $\Delta$ the grid spacing and $\mat{S}$ the strain rate, so it is large where the flow is sheared and nearly zero where it is not. There is still one number, $C_S$. It fails when the scale argument does, for example in a flow that rotates fast.

**A learned part inside a kept form.** We keep what we are sure of and learn the rest. `LearnedViscosity` keeps the stress divergence and $\nu \ge 0$, and a network supplies $\nu$. Whatever the weights are, momentum is conserved and energy only goes out. That last part is also what it can get wrong, if the real eddies give some back.

**A free map.** `NeuralTendency` returns a tendency and promises nothing. Given enough fine runs it finds what the other three were not allowed to look for. Given a few, it finds the few.

(model-stack-process-law-the-forms-on-one-graph)=
### Four forms, one cell

We can see the difference on a model small enough to know the answer. {cite:t}`lorenz1996` wrote a toy atmosphere with eight slow variables $X_k$ around a latitude circle, each coupled to 32 fast ones. The coarse model keeps the slow ones, so the closure's target is the effect of the fast ones, and we know it exactly at every instant. Closing this model has been a test for parameterizations since {cite:t}`wilks2005`. We give the closure one input, $X_k$, and fit four forms to 8000 pairs.

:::{figure}
:label: fig-model-stack-process-law-closures
:no-subfigures:

```{image} ../../../images/lens_model_stack/process_law_closures-light.svg
:class: gs-only-light
:alt: The effect of the fast variables on one slow variable, against that variable, as a cloud of dots, with four fitted closures. A line, a cubic, a curve that never rises and a free map agree where there are dots, up to a slow variable of about 16. Past that the free map and the cubic turn upwards, and the other two keep falling.
```

```{image} ../../../images/lens_model_stack/process_law_closures-dark.svg
:class: gs-only-dark
:alt: The effect of the fast variables on one slow variable, against that variable, as a cloud of dots, with four fitted closures. A line, a cubic, a curve that never rises and a free map agree where there are dots, up to a slow variable of about 16. Past that the free map and the cubic turn upwards, and the other two keep falling.
```

One closure in four forms, all reading the same cell. Dots are the true effect of the fast variables (500 of them), and the dashed line is the largest $X_k$ in the training runs. Computed, on synthetic data: a line, a cubic, a learned curve that is only allowed to fall, and a free map (a regression on 300 random cosines).
:::

Where there are data, the last three can hardly be told apart. Past the dashed line they are four different theories of the atmosphere. The free map leaves the graph, and the cubic follows it more slowly. The curve that never rises was told a single fact, that a stronger slow variable is never damped less, and it goes on doing something sensible. The dots also have a spread that no curve through them can follow. That spread is what the cell does not know, and the only way to reduce it is to read more.

(model-stack-process-law-when-the-parts-do-not-add)=
## Where it enters

There is one more choice, which is easy to make without noticing. Most codes write the tendency as a sum with the closure as one of its terms, and `sesmax-param` does too:

*The convention of `sesmax-param`: four parts that add*

$$
\begin{aligned} \frac{\mathrm{d} \vect{x}}{\mathrm{d} t} &= f(\vect{x}) && \text{resolved dynamics} \\ &+ p(\vect{x}; \gvect{\theta}) && \text{closure} \\ &+ S(\vect{u}; \vect{w}) && \text{forcing} \\ &+ \gvect{\eta}(t) && \text{model error} \end{aligned}
$$ (eq-model-stack-process-law-four-terms)

(model-stack-process-law-one-convention-sesmax-param-s-four-terms)=
with $\vect{w}$ the parameters of the forcing and $\gvect{\eta}(t) \in \mathbb{R}^{D_x}$ an additive error. It is a good convention, because one closure can be swapped for another without touching the rest. It also assumes no memory, a forcing that does not read the state, and noise of the same size everywhere. Four common cases do not fit it:

| Where it enters | An example | What the sum gets wrong |
|---|---|---|
| inside an operator | an eddy viscosity, $\nabla \cdot (\nu(\vect{x}; \gvect{\theta}) \nabla \vect{v})$ | what is chosen is the coefficient $\nu$, and a free term beside $f$ loses the flux form |
| at the edge | wind stress, $\nu \partial_z \vect{v} = \gvect{\tau} / \rho_0$ at the surface | it is a source $\gvect{\tau} / (\rho_0 H)$ only once a top layer of depth $H$ is chosen |
| on the noise | perturbed tendencies, $(1 + e(\vect{s}, t)) p(\vect{x}; \gvect{\theta})$ [@buizza1999] | the noise is largest where the closure is active |
| inside the solution | the Gaussian plume's widths, in an exponent | there is no term to take out |

Here $\vect{v}$ is the velocity, $\gvect{\tau}$ the wind stress, $\rho_0$ the density of the water and $e$ a random pattern. A model that uses the sum should say so. One that cannot be written that way is not worse; it has made one assumption less.

(model-stack-process-law-the-cross-product)=
## The cross product

**Each cell is one hypothesis: what the closure is told, and how much of its form is fixed before it sees data.**

:::{figure}
:label: fig-model-stack-process-law-grid
:no-subfigures:

```{image} ../../../images/lens_model_stack/process_law_grid-light.svg
:class: gs-only-light
:alt: What a closure reads against how free its form is. Down, the cell, another field, the neighbours, the past. Across, a constant, a formula that follows the flow, a learned part inside a kept form, a free map. The cell: a linear drag; a quadratic drag; a curve that never rises; a network, cell by cell. Another field: a drag on the relative wind; widths from the turbulence; a learned drag coefficient; a network, with SST added. The neighbours: one viscosity; Smagorinsky; a learned viscosity; a convolution. The past: a fixed decay time; a carried eddy energy; a learned kernel that fades; a recurrent network.
```

```{image} ../../../images/lens_model_stack/process_law_grid-dark.svg
:class: gs-only-dark
:alt: What a closure reads against how free its form is. Down, the cell, another field, the neighbours, the past. Across, a constant, a formula that follows the flow, a learned part inside a kept form, a free map. The cell: a linear drag; a quadratic drag; a curve that never rises; a network, cell by cell. Another field: a drag on the relative wind; widths from the turbulence; a learned drag coefficient; a network, with SST added. The neighbours: one viscosity; Smagorinsky; a learned viscosity; a convolution. The past: a fixed decay time; a carried eddy energy; a learned kernel that fades; a recurrent network.
```

What a closure reads (down) against how free its form is (across), drawn generically. Each row may also read the rows above it. The orange cells have a counterpart in the [toy runs](#model-stack-process-law-the-front-what-each-dial-bought) below.
:::

**One rule fills the grid: let the closure read what the process depends on, and fix every part of the form you are sure of.** Reading and freedom do different jobs. More reading shrinks the spread around the curve, and more freedom bends the curve. The common mistake is to answer a residual that needs a new input with a bigger network on the old ones.

(model-stack-process-law-the-front-what-each-dial-bought)=
### What each choice bought

We fit fourteen closures to the toy atmosphere, and score each on a new run of the fine model. The error is a percentage of the target's own spread, so a closure that only knows the mean scores 100. Seven of them are enough to tell the story:

| It reads | Form | Numbers fitted | A new run | Fitted on 30 pairs | Stronger forcing | In the model, after one time unit |
|---|---|---|---|---|---|---|
| nothing | the mean | 1 | 100 | 101 | 100 | 148 |
| the cell | a line | 2 | 46 | 48 | 49 | 51 |
| the cell | a cubic | 4 | 40 | 44 | 55 | 41 |
| the cell | never rises | 17 | 39 | 45 | **42** | 36 |
| the cell | free | 302 | 39 | 69 | 207 | 36 |
| the cell and its neighbours | free | 306 | 31 | 64 | 136 | **32** |
| the neighbours and the past | free | 311 | **26** | 56 | 141 | 45 |

The first five rows change the form and nothing else. A straight line removes more than half of the error, the cubic buys a little, and past it freedom buys nothing: 302 numbers do no better than 17. The spread in the figure is a floor for anything that reads one cell. The last two rows go through that floor by reading more, to 31 and then to 26.

The middle columns are the price. With 30 pairs the free maps lose their advantage and more. With the forcing raised from 20 to 28, a climate the closures have not seen, 5% of the slow variables are larger than any in the training runs, and the free map's error is larger than the spread of the target or close to it (between 85 and 207 when we redraw its random cosines, while the other rows move far less). The curve that never rises goes from 39 to 42. This is one kind of free map, and a network would fail with a different curve, but nothing in its form would stop it from failing.

(model-stack-process-law-inside-the-model)=
### Inside the model

The last column runs the coarse model with each closure, from 100 starts, and compares it with the truth after one time unit (about five days, by Lorenz's scaling). There the error is over the climate's spread. The best closure on paper is not the best one here. The one that reads the neighbours and the past had the lowest error against the target, and it is beaten by the curve that never rises. We think this is the subtraction above at work: in training its past came from the fine model, and in the run it comes from itself. (A free map that reads the past of its own cell only cannot subtract the resolved part, and it forecasts well, at 34.)

So a closure needs two scores. Offline, against $\vect{p}_\text{sub}$, tells us whether it learned the target. Online, inside the coarse model, tells us whether it can be used. We can also train on the second one directly, by differentiating through the run, and this is the hybrid route of the [scientific ML lens](#lens-scientific-ml).

{cite:t}`beucler2025pareto` turn this into a procedure: keep every model that no other beats on both error and complexity, and walk that front from simple to complex. Each step names what the process needed. They then go back down it, and look for a short equation that does what the network did. For cloud cover, {cite:t}`grundner2024` found one with 11 fitted numbers and $R^2 = 0.94$, about what the networks reached. Our toy has the same ending with 17.

(model-stack-process-law-where-a-learned-closure-sits)=
### Where a learned closure sits

How free a form is has two parts: how rich a map it can draw, and how much is fixed before training. The design plane puts them on two axes.

:::{figure}
:label: fig-model-stack-design-plane
:no-subfigures:

```{image} ../../../images/lens_model_stack/design_plane-light.svg
:class: gs-only-light
:alt: The design plane: expressivity to the right, structure upward. The physical models sit along the top. Emulator families sit lower: dense MLP bottom right, dense linear bottom left, sparse and separable linear maps top left, CNN, graph networks and Fourier operators upper right, symbolic regression upper middle.
```

```{image} ../../../images/lens_model_stack/design_plane-dark.svg
:class: gs-only-dark
:alt: The design plane: expressivity to the right, structure upward. The physical models sit along the top. Emulator families sit lower: dense MLP bottom right, dense linear bottom left, sparse and separable linear maps top left, CNN, graph networks and Fourier operators upper right, symbolic regression upper middle.
```

The design plane. The physical rungs sit on the top band, because a law is the most structure a model can carry. Every emulator family sits below it; choosing one is choosing how much structure to give up. Positions are qualitative.
:::

`LearnedViscosity` and `NeuralTendency` use the same kind of network and sit far apart, because the first is held up by the stress form and the second by nothing. Weights that are shared, as in a convolution, also move a closure up: they fix that the law is the same everywhere. An interpretable closure is usually near the top left and an expensive one to the right. Where the error is smallest is not fixed. It moves down and to the right with more data, and up when the structure is true, which is what the columns of the table did.

(model-stack-process-law-the-plane-in-equations)=
### The plane in equations

Almost every family on the plane is the same sentence: an offset, plus a sum of weights times features. What changes is who chooses the features, and which weights are free. Let $y(\vect{s})$ be the output at a place $\vect{s}$ (the eddy tendency of a cell, say) and $x_d(\vect{s})$ the $D_x$ inputs there, for $d = 1, \dots, D_x$ (the SSH gradient, the shear, the wind). The offset is $\alpha$ and the weights are $\beta$.

**The features are the inputs.** The simplest map weighs each input. We can then share the weights through a few patterns, or let the output read other places $\vect{s}'$ and times $t'$ of one input $x$:

*Linear maps: along the left of the plane, from the bottom up*

$$
\begin{aligned} y(\vect{s}) &= \alpha + \sum_{d=1}^{D_x} \beta_d x_d(\vect{s}) && \text{linear regression} \\ y(\vect{s}) &= \alpha + \sum_{r=1}^{R} \beta_r \sum_{d=1}^{D_x} v_{rd} x_d(\vect{s}) && \text{low rank (EOF, DMD)} \\ y(\vect{s}, t) &= \alpha + \sum_{\vect{s}'} \sum_{t'} w_s(\vect{s}, \vect{s}') w_t(t, t') x(\vect{s}', t') && \text{separable} \end{aligned}
$$ (eq-model-stack-process-law-tour-linear)

The low-rank map has $R$ patterns $v_{rd}$ that every output shares, and only $R$ weights $\beta_r$ for each output. The separable one has a weight in space, $w_s$, times a weight in time, $w_t$.

**The features are fixed functions of the inputs.** The map bends, and it is still linear in $\beta$, so the fit is still a linear solve:

*Basis and kernel expansions: the middle of the plane*

$$
\begin{aligned} y(\vect{s}) &= \alpha + \sum_{b=1}^{N_b} \beta_b \phi_b(\vect{x}(\vect{s})) && \text{basis functions} \\ y(\vect{s}) &= \alpha + \sum_{b \in \mathcal{B}} \beta_b \phi_b(\vect{x}(\vect{s})) && \text{symbolic regression} \\ y(\vect{s}) &= \alpha + \sum_{n=1}^{N} \beta_n k(\vect{x}(\vect{s}), \vect{x}_n) && \text{GP predictive mean} \end{aligned}
$$ (eq-model-stack-process-law-tour-basis)

Here $\phi_b$ are $N_b$ functions we choose (powers, cosines) and $\mathcal{B}$ is a short list of them that the data picked, which is why the result can be read as an equation. For the Gaussian process (GP) there is one feature per training point $\vect{x}_n$: the kernel $k$ says how alike the new input and the old one are. Its weights are $\gvect{\beta} = (\mat{K}_{XX} + \sigma_\varepsilon^2 \mat{I})^{-1} (\vect{y} - \alpha \vect{1})$, with $\mat{K}_{XX} \in \mathbb{R}^{N \times N}$ the kernel between training points, $\vect{y} \in \mathbb{R}^N$ the training outputs and $\sigma_\varepsilon^2$ the noise variance.

**The features are learned.** Now the weights inside the features, $w$, and their offsets, $\gamma_b$, are fitted too. With $\sigma(\cdot)$ the activation, one hidden layer of each reads:

*Networks and neural operators: along the right of the plane*

$$
\begin{aligned} y(\vect{s}) &= \alpha + \sum_{b=1}^{N_b} \beta_b \sigma \left( \gamma_b + \sum_{d=1}^{D_x} w_{bd} x_d(\vect{s}) \right) && \text{dense network (MLP)} \\ y(\vect{s}) &= \alpha + \sum_{b=1}^{N_b} \beta_b \sigma \left( \gamma_b + \sum_{\vect{r}} \sum_{d=1}^{D_x} w_{bd}(\vect{r}) x_d(\vect{s} + \vect{r}) \right) && \text{convolution (CNN)} \\ y(\vect{s}) &= \alpha + \sum_{\vect{s}' \in \mathcal{N}(\vect{s})} g(\vect{x}(\vect{s}), \vect{x}(\vect{s}'), \vect{s}' - \vect{s}) && \text{graph network} \\ y(\vect{s}) &= \alpha + \sum_{b=1}^{N_b} \beta_b \sigma \left( \gamma_b + \sum_{d=1}^{D_x} \int_\Omega k_{bd}(\vect{s}, \vect{s}') x_d(\vect{s}') \mathrm{d}\vect{s}' \right) && \text{neural operator} \end{aligned}
$$ (eq-model-stack-process-law-tour-learned)

The dense network is the basis expansion with a basis that moves. The convolution adds a sum over the offsets $\vect{r}$ of a small stencil and uses the same $w$ at every place. The graph network does this on neighbours $\mathcal{N}(\vect{s})$ that need no grid, such as altimeter points, with a small network $g$ for each pair. The neural operator replaces the sum over cells by an integral with a learned kernel $k_{bd}$, so it is not tied to one grid. If that kernel depends only on $\vect{s} - \vect{s}'$, the integral is a product in wavenumber $\gvect{\kappa}$, and that is the Fourier neural operator:

*The integral of a Fourier neural operator*

$$
\int_\Omega k_{bd}(\vect{s} - \vect{s}') x_d(\vect{s}') \mathrm{d}\vect{s}' = \mathfrak{F}^{-1}[\mathfrak{F}[k_{bd}] \mathfrak{F}[x_d]](\vect{s})
$$ (eq-model-stack-process-law-tour-fourier)

where $\mathfrak{F}$ is the Fourier transform, and only the lowest wavenumbers are kept and learned.

**The law comes back at the top.** Any of these can be put inside a form we are sure of. The hard-constrained network returns a flux instead of a tendency, and the physical law has no free features left:

*The top of the plane*

$$
\begin{aligned} y(\vect{s}) &= -\nabla \cdot \mathcal{F}(\vect{s}; \gvect{\theta}) && \text{hard-constrained: } \mathcal{F} \text{ is any map above} \\ y(\vect{s}) &= \nu_2 \nabla^2 q(\vect{s}) && \text{a physical law: one weight, one known feature} \end{aligned}
$$ (eq-model-stack-process-law-tour-law)

So moving right gives the sum better features, and moving up ties its weights together. The [toy](#fig-model-stack-process-law-closures) stayed in the first two groups: the line is a linear regression, and the cubic, the curve that never rises and the free map are all basis functions. The free map had 300 cosines and nothing tied, and the curve that never rises had 14 steps and two end slopes whose weights all had to have the same sign.

(model-stack-process-law-failures-and-maximum-entropy-at-this-level)=
### Fix only what you are sure of

The curve that never rises is Gupta's maximum-entropy rule in its smallest form: impose what the physics says and nothing more. Gupta's own example is a flux $Y = K X$ down a gradient $X$. Mass balance needs $0 \le K \le 1$, and a larger gradient should not give a smaller flux, so $K X$ never decreases with $X$. Those two facts are the form, and everything else is left to the data. (That $K$ itself never decreases is a further assumption: $Y = X / (1 + X)$ grows with $X$ while its $K = 1 / (1 + X)$ falls.)

:::{figure}
:label: fig-model-stack-flux-three-ways
:no-subfigures:

```{image} ../../../images/lens_model_stack/flux_three_ways-light.svg
:class: gs-only-light
:alt: Three ways to write a flux Y = K X. Deterministic: one curve K of X. Maximum entropy: many random curves that obey 0 to 1 and never decrease. Free: any curve, including ones that leave 0 to 1 or decrease.
```

```{image} ../../../images/lens_model_stack/flux_three_ways-dark.svg
:class: gs-only-dark
:alt: Three ways to write a flux Y = K X. Deterministic: one curve K of X. Maximum entropy: many random curves that obey 0 to 1 and never decrease. Free: any curve, including ones that leave 0 to 1 or decrease.
```

Gupta's maximum-entropy parameterization of a flux $Y = K X$, drawn qualitatively. Mass balance needs $0 \le Y \le X$, so $0 \le K \le 1$; larger gradients give larger fluxes, drawn here with the further choice that $K$ itself does not decrease; heterogeneity below the element scale leaves $K$ random. The middle panel keeps those three and nothing else.
:::

That $K$ is random, because conditions inside an element differ, belongs to the [uncertainty](#model-stack-uncertainty). The [membership tests](#membership-tests-stochastic-closures-hpp-or-hun) draw the line: every deterministic form is $H_\text{PP}$, every distribution $H_\text{UN}$.

(model-stack-process-law-the-whole-rung)=
## The whole rung

In the [model anatomy](#model-stack-data-first-the-general-form-the-model-anatomy) the rung owns the closure, the form of the memory, and the place where the forcing enters:

*The model anatomy: what this rung fixes*

$$
\begin{aligned} \partial_t \vect{x} &= f(\vect{x}) && \text{drift: resolved dynamics} \\ &+ \underbrace{p(\vect{x}, \vect{x}_{\lt t}, \vect{u}; \gvect{\theta})}_{\text{this rung}} && \text{drift: closure} \\ &+ \underbrace{S(\vect{x}, \vect{u}; \vect{w})}_{\text{where it enters}} && \text{drift: sources} \\ &+ \underbrace{\int_0^t K(\vect{x}(t - \tau), \tau) \mathrm{d}\tau}_{\text{its form}} && \text{drift: memory} \\ \vect{x}_t &\sim p(\vect{x}_t \mid \vect{x}_{\lt t}, \vect{u}, \gvect{\theta}, \vect{w}) && \text{transition} \\ c_\text{eq}(\vect{x}) &= \vect{0} && \text{constraints} \\ c_\text{ineq}(\vect{x}) &\le \vect{0} && \text{inequalities} \\ B(\vect{x}) &= \underbrace{b(\vect{u})}_{\text{or here}} \text{ on } \partial \Omega && \text{boundaries} \\ \vect{x}_0 &\sim p(\vect{x}_0) && \text{initial state} \\ \vect{y}_t &\sim p(\vect{y}_t \mid \vect{x}_t, \gvect{\theta}) && \text{observation} \\ (\gvect{\theta}, \vect{w}) &\sim p(\gvect{\theta}, \vect{w}) && \text{parameters} \end{aligned}
$$

This is [the anatomy](#eq-model-stack-anatomy) with its lines annotated, and the symbols are defined there. Two questions place a part of a model on this rung. Does it read the state? Is its form ours to choose? A part with two yeses is a closure. A forcing that does not read the state is an input, and one that does (a stress on the relative wind) is a closure on the forcing.

| The choice | Over-constrained | Under-constrained | The residual follows |
|---|---|---|---|
| the cell | cells with the same state and different insides | rarely | a field the closure did not read |
| another field | the field that matters is left out | a field that only goes along with the cause | the field, when its link to the cause changes |
| the neighbours | the cause is outside the stencil | a wide patch, few independent ones | the scale of the flow |
| the past | a memory taken as absent | a window learned offline, fed by its own errors online | the lag |
| the form | a straight line through a curve | a map with nothing to hold it past the data | the state itself, as a curve |
| where it enters | a boundary flux spread over the interior | a free term that can make mass or energy | the edge, or the budget |

**The last column is the diagnosis.** A wrong architecture leaves a pattern with the shape of the missing element. A wrong process law leaves a *curve*: plot the residual against the state, and the data draw the closure we should have written. If the curve is flat and the spread remains, plot it against something the closure did not read. If no variable straightens it out, what is left goes to the [uncertainty](#model-stack-uncertainty). In the outer loop this is [step 3](#lens-mathematical-modelling-revise-process), after the values and before the architecture, and it compares forms by their evidence, with the parameters integrated out, because a best fit always favours the form with the most numbers.

(model-stack-process-law-the-ladder-in-the-stack)=
### The rung in the stack's libraries

| Closure | The form | It reads | How free | Free parameters |
|---|---|---|---|---|
| `LinearDrag` | $-r \vect{v}$ | the cell | a constant | 1: $r$ |
| `QuadraticDrag` | $-C_d \Vert \vect{v} \Vert \vect{v} / H$ | the cell | follows the flow | 1: $C_d$ |
| `HarmonicDiffusion` | $\nabla \cdot (\nu_2 \nabla q)$ | the neighbours | a constant | 1: $\nu_2$ |
| `BiharmonicDiffusion`, `Hyperviscosity` | $-\nu_4 \nabla^4 q$ | more neighbours | a constant | 1: $\nu_4$ |
| `Smagorinsky` | $\nabla \cdot (2 \nu_S \mat{E})$ | the neighbours | follows the flow | 1: $C_S$ |
| `LearnedViscosity` | $\nabla \cdot (2 \nu \mat{E})$, $\nu = \mathrm{softplus}(\mathrm{NN}(\vect{v}; \gvect{\theta}))$ | what the network reads | learned, form kept | 5 or more |
| `NeuralTendency` | $\mathrm{NN}(\vect{x}; \gvect{\theta})$ | what the network reads | free | 7 or more |
| `plumax` `calculate_pg_dispersion`, `calculate_briggs_dispersion_xyz` | the plume's widths against distance | the stability class | a table, or a formula | 6 per stability class |
| `tracerax` `langevin_step`, `TurbulenceModel` | a velocity that remembers itself | the turbulence, and its own past | follows the flow | 2 or more: $\sigma$, $\tau_L$ |

The last column counts the free parameters when each coefficient is one number for the whole domain. Any of them can also be a map, and then there is one per cell. The count of a network is open, so the table gives a minimum: one hidden layer with a single unit, which reads the two velocity components of one cell. With $N_b$ units, $D_\text{in}$ numbers read and $D_\text{out}$ numbers written, one hidden layer has

$$
\begin{aligned} D_\theta &= N_b (D_\text{in} + 1) && \text{into the hidden layer} \\ &+ D_\text{out} (N_b + 1) && \text{out of it} \end{aligned}
$$

free parameters. `LearnedViscosity` writes one number, so its minimum is $3 + 2 = 5$, and `NeuralTendency` writes one per velocity component, so its minimum is $3 + 4 = 7$. A more usual size, 16 units that read a 3 by 3 patch of both components ($D_\text{in} = 18$), needs 321 and 338. The two networks are close in size, so what separates them is the form that is kept, not the count.

The first seven are in `sesmax_param`, with $\mat{E}$ the strain that the stress acts on; `residual` there gives the target. The clearest gap is the row of the past: no eddy closure in the stack carries a memory, and only the particles do.

(model-stack-process-law-example-the-eddy-closure-for-sea-surface-height)=
## Sea-surface height, through the rung and back

**There: choosing the closure.** The [architecture page](#model-stack-architecture-example-a-map-of-sea-surface-height) left us with a quasi-geostrophic model in layers, at 1/12°, for one region. Now the same map is wanted for the whole basin. At 1/4° it costs 27 times less (three times fewer cells in each direction and a step three times longer), so we coarsen the grid. A closure is written for a grid, so it has to be chosen again.

The eddies that 1/12° resolved pass their enstrophy down to scales that 1/4° does not have, and something must take it out at the end of the grid. In each layer:

*The potential vorticity of one layer, with its closure*

$$
\begin{aligned} \partial_t q &= -J(\psi, q) && \text{drift: advection} \\ &+ \nu_2 \nabla^2 q && \text{drift: eddy closure, } p \\ &+ S(\vect{u}; \vect{w}) && \text{drift: wind, the source} \end{aligned}
$$ (eq-model-stack-process-law-ssh)

with $J$ the Jacobian and $\psi$ the streamfunction. The usual first choice is the constant one, which reads the nearest cells. We set $\nu_2$ so that the shortest wave the grid can carry, two cells or 50 km long, dies in a day. This gives $\nu_2 \approx 730\ \mathrm{m^2\ s^{-1}}$.

**Back: reading the residual.** Suppose the map is good on the day of a pass and gets worse until the next one, as it did on the architecture page. There, each eddy had a residual with two lobes of opposite sign, because it was in the wrong place. Here each has a single lobe, centred on the eddy and with its sign. The eddies are where they should be, and too weak. The loss is larger for small eddies than for large ones, so the residual follows the scale of the flow.

We can work out what the closure does to an eddy. A wave of wavelength $\lambda$ decays at the rate $\nu_2 (2 \pi / \lambda)^2$, and a biharmonic closure $-\nu_4 \nabla^4 q$ takes it out at $\nu_4 (2 \pi / \lambda)^4$. If both remove the 50 km wave in one day, the lifetimes are

*How long a wave of length λ lasts*

$$
\begin{aligned} t_2(\lambda) &= \left( \frac{\lambda}{50\ \mathrm{km}} \right)^2 \mathrm{days} && \text{Laplacian} \\ t_4(\lambda) &= \left( \frac{\lambda}{50\ \mathrm{km}} \right)^4 \mathrm{days} && \text{biharmonic} \end{aligned}
$$ (eq-model-stack-process-law-lifetimes)

:::{figure}
:label: fig-model-stack-process-law-damping
:no-subfigures:

```{image} ../../../images/lens_model_stack/process_law_damping-light.svg
:class: gs-only-light
:alt: The amplitude of a wave left after ten days, against its wavelength. Under a Laplacian diffusion a 200 km wave keeps 54 percent; under a biharmonic one 96 percent. Both remove a 50 km wave completely.
```

```{image} ../../../images/lens_model_stack/process_law_damping-dark.svg
:class: gs-only-dark
:alt: The amplitude of a wave left after ten days, against its wavelength. Under a Laplacian diffusion a 200 km wave keeps 54 percent; under a biharmonic one 96 percent. Both remove a 50 km wave completely.
```

What two dissipations leave of a wave after the ten days between two passes, on a grid of 25 km. Both are set to remove the shortest wave (50 km) in one day. Computed from the formula above.
:::

An eddy about 100 km across is half of a 200 km wave. Under the Laplacian it lasts 16 days and has lost nearly half of its height by the next pass. That is the single lobe.

We start with the cheapest revision, the value of $\nu_2$. To give this eddy 256 days we need a sixteenth of it, and then the 50 km wave lives for 16 days while enstrophy keeps arriving, and the map fills with noise at the grid scale. So one value cannot do both jobs. A parameter that needs two values at once is the sign that the form is wrong, in the same way that a value we know to be false was the sign of a wrong architecture.

The biharmonic form does both. It has one number as before, $\nu_4 \approx 4.6 \times 10^{10}\ \mathrm{m^4\ s^{-1}}$, and gives the eddy its 256 days. It bought them by reading two more cells on each axis, not with more freedom.

If the eddies are still too weak after that, no dissipation will help, however scale-selective, because all it can do is take. The real small eddies also give energy back to the large ones, and a closure that returns it is called backscatter [@jansen2014]. This is what the [two invariants](#model-stack-conservation-an-invariant) of the flow ask for: enstrophy goes to small scales and energy to large ones [@fjortoft1953]. The next candidates are therefore a backscatter term with an energy budget of its own (which is the row of the past), and a learned one from `geonnax`, trained on the 1/12° runs and scored inside the 1/4° model. We stop when the residual no longer follows the flow.

(model-stack-process-law-example-the-dispersion-widths-of-a-methane-plume)=
## A methane plume, through the rung and back

**There: from a closure to a width.** The [architecture page](#model-stack-architecture-example-the-emission-rate-of-a-methane-plume) ended with a stability class that jumped, and with the wish for a width computed from the measured turbulence. So we need a law for the width. The state is the concentration $c$, carried by a wind $U$ along $s_\text{down}$ and mixed sideways, along $s_\text{cross}$, by eddies the model does not have. The simplest closure is a flux down the gradient, with one diffusivity $\nu_\text{turb}$:

*A steady plume, and the width its closure turns into*

$$
\begin{aligned} U \partial_{s_\text{down}} c &= \nu_\text{turb} \partial_{s_\text{cross}}^2 c && \text{wind against mixing} \\ \sigma_\text{cross}^2 &= 2 \nu_\text{turb} \frac{s_\text{down}}{U} && \text{the crosswind width} \end{aligned}
$$ (eq-model-stack-process-law-plume)

The first line has already lost its other terms: the plume is steady, the mixing along the wind is small beside the wind, and there is no source except at the origin. Its solution is a Gaussian across the wind, so the closure is no longer a term anywhere. It has become the width. The turbulence gives the diffusivity: $\nu_\text{turb} = \sigma_v^2 \tau_L$, with $\sigma_v$ the spread of the crosswind velocity and $\tau_L$ the time over which it forgets itself. For $\sigma_v = 0.5\ \mathrm{m\ s^{-1}}$ and $\tau_L = 300\ \mathrm{s}$ this is 75 $\mathrm{m^2\ s^{-1}}$. In a wind of 5 $\mathrm{m\ s^{-1}}$ the plume is 173 m wide at 1 km.

**Back: reading the residual.** We fit the emission rate $Q$ separately in sections across the plume. A steady leak has the same rate in all of them. Suppose instead that a leak of 1000 $\mathrm{kg\ h^{-1}}$ comes out as 1250 at 1 km, 1180 at 2 km and 1040 at 10 km. No gas is being lost, and the wind and the class are the same for every section. The residual follows the distance from the source, and with it the age of the gas.

The [formula for a template of the wrong width](#eq-model-stack-architecture-class-switch) turns those rates into widths, and they say that the true plume is much narrower than ours near the source and nearly the same far away. {cite:t}`taylor1921` explains why. A parcel of gas keeps the velocity it was released with for a while. Until it forgets, it moves in a straight line, and its distance from the axis grows like time and not like the square root of time:

*The width when the velocity remembers itself*

$$
\begin{aligned} \sigma_\text{cross}^2(t) &= 2 \sigma_v^2 \tau_L^2 \left( \frac{t}{\tau_L} - 1 + e^{-t / \tau_L} \right) && \text{at age } t = s_\text{down} / U \\ \sigma_\text{cross} &\approx \sigma_v t && \text{young gas, } t \ll \tau_L \\ \sigma_\text{cross}^2 &\approx 2 \sigma_v^2 \tau_L t && \text{old gas, } t \gg \tau_L \end{aligned}
$$ (eq-model-stack-process-law-taylor)

:::{figure}
:label: fig-model-stack-process-law-widths
:no-subfigures:

```{image} ../../../images/lens_model_stack/process_law_widths-light.svg
:class: gs-only-light
:alt: The crosswind width of a plume against distance, on logarithmic axes. The width of Taylor (1921) grows in proportion to distance near the source and as its square root far away. A constant diffusivity taken from the turbulence is too wide near the source and agrees far away; one fitted at 1 km agrees there and is too narrow beyond.
```

```{image} ../../../images/lens_model_stack/process_law_widths-dark.svg
:class: gs-only-dark
:alt: The crosswind width of a plume against distance, on logarithmic axes. The width of Taylor (1921) grows in proportion to distance near the source and as its square root far away. A constant diffusivity taken from the turbulence is too wide near the source and agrees far away; one fitted at 1 km agrees there and is too narrow beyond.
```

The crosswind width against distance, for one diffusivity taken from the turbulence, the same form fitted at 1 km, and Taylor's formula. Computed from the formulas, with the wind and the turbulence of the text.
:::

At 1 km the gas is 200 s old, younger than $\tau_L$, and Taylor's width is 90 m where the constant diffusivity gave 173. At 10 km it is 505 against 548. The memory lasts 300 s, or 1.5 km of plume, and that is where the plume is brightest.

The cheap revision is again a value. A diffusivity of 20 $\mathrm{m^2\ s^{-1}}$ is right at 1 km, but at 5 km it returns 740 $\mathrm{kg\ h^{-1}}$ and at 10 km 690. We only moved the error downwind, so it is the form again. What was missing is an input, the age of the gas. Taylor's formula reads it and has no more numbers than before, since $\sigma_v$ and $\tau_L$ are both measured. (It describes the average plume. A single snapshot meanders and is narrower, and that difference is for the uncertainty.)

On a grid this is harder, because a cell holds gas of every age and there is no single $t$ to read. The memory then has to be carried by something that has an age: puffs, or particles that keep their own velocity, which is what `langevin_step` does. As on the architecture page, a memory can be read from the past or made part of the state. The [budget of a section](#model-stack-conservation-example-the-emission-rate-of-a-methane-plume) is again a good check, because no width appears in it.

(model-stack-process-law-from-the-data-side)=
## Where the process law meets the game

**The [game of dependencies](#model-stack-data-first) arrives here with its [dynamic move](#model-stack-data-first-dynamic).** Once it conditions each state on the ones before, $p(\vect{x}_t \mid \vect{x}_{\lt t}, \vect{u}, \gvect{\theta})$, it needs a map from the past to the next state. A statistician writes the whole of it at once, as an autoregression or a network. A physicist writes the part the laws give and guesses the rest. From the data side, a closure is the part of the transition that the physics could not write, and the two axes of this page are the two ways the statistician's map can be made richer.

The split has a practical use. In the toy, the resolved tendency is exact and the closure only has to learn the remainder, which is why a line with two numbers was already half of the answer. A map that learns everything has to spend data on the advection as well. The split also has a cost, because it is only as good as $f$: if the resolved part is wrong, the closure learns to correct it, and we would call that a process. [Gupta's page](#model-stack-theory-first-where-the-ladder-meets-the-game) reads the meeting line by line.

(model-stack-process-law-where-this-page-meets-the-other-lenses)=
## Where this rung meets the other levels

**The [conservation laws](#model-stack-conservation) restrict the form.** A closure written as a flux divergence cannot make the quantity, whatever it learned. A symmetry works in the same way, by a form that turns with the flow.

**The [architecture](#model-stack-architecture) sets the size of the job.** A closure is tuned to its elements, so changing the grid means choosing it again. When no closure fits, or one fits only at a value we know to be false, the question goes up to that rung.

**The [uncertainty](#model-stack-uncertainty) takes the spread.** What is left around the best curve is not zero, as the dots showed. A deterministic closure pretends that it is.

**[The solve](#model-stack-solve) has dissipation of its own.** An upwind scheme mixes like a viscosity nobody chose, so a closure is tuned to the scheme as well as to the grid. **[The emulator](#model-stack-emulator)** learns whatever closure its training runs had.

**In the inference stack, the closure is estimated with the state.** Its parameters can be part of the [target](#inference-stack-target). The subgrid tendency $\vect{p}_\text{sub}$ is never observed in the real ocean, so there the closure is learned through the solve, from what the altimeter sees.
