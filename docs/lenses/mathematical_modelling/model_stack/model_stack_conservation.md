---
title: "The conservation laws"
subtitle: "GeoStack · lens 3 · the model stack"
short_title: "Conservation laws"
description: "The first rung of Gupta's hypothesis ladder: what a model counts, what it may not make or lose, and how hard it is held to that; each question on its own, then their cross product, then sea-surface height and a methane plume, there and back."
label: "model-stack-conservation"
date: "2026-12-21"
---

+++ {"part": "abstract"}

The conservation laws are the first rung of [Gupta's hypothesis ladder](#model-stack-theory-first), $H_\text{CL}$: what the system is made of, and what it may not make or lose. This page starts from the budget of a box, then asks two questions on their own: what is kept, and how hard it is kept. Then it crosses them, runs two small experiments, and takes sea-surface height and a methane plume through the rung and back.

+++

(model-stack-conservation-where-it-sits)=
## Where this rung starts

**A conservation law is bookkeeping.** Draw a box around a piece of ocean and count the water in it. If the count changes, water crossed a wall or was put in (rain) or taken out (evaporation). Nothing else can change it, and we know this before we know anything about eddies, wind or friction. This is why Gupta puts the rung first: it is the commitment we are most sure of, and it needs no data and no closure.

Write $x(\vect{s}, t)$ for the amount of the conserved quantity per unit volume, $\mathcal{F}$ for its flux (amount per unit area and time) and $S$ for its source (amount per unit volume and time). For any fixed box $V$ inside the domain $\Omega$, with outward normal $\vect{n}$ on its walls $\partial V$:

*The budget of a box: what is stored changes only through the walls and the sources*

$$
\underbrace{\frac{\mathrm{d}}{\mathrm{d}t} \int_V x \mathrm{d}V}_{\text{storage}} = \underbrace{-\oint_{\partial V} \mathcal{F} \cdot \vect{n} \mathrm{d}A}_{\text{through the walls}} + \underbrace{\int_V S \mathrm{d}V}_{\text{sources}}
$$ (eq-model-stack-conservation-budget)

:::{figure}
:label: fig-model-stack-conservation-budget
:no-subfigures:

```{image} ../../../images/lens_model_stack/conservation_budget-light.svg
:class: gs-only-light
:alt: The budget of a box. Left, one box: a flux in through one wall, a flux out through the other, a source inside, and the storage that changes to balance them. Right, the same box cut into five cells: each flux between two cells leaves one and enters the next, so only the two outer walls are left in the sum.
```

```{image} ../../../images/lens_model_stack/conservation_budget-dark.svg
:class: gs-only-dark
:alt: The budget of a box. Left, one box: a flux in through one wall, a flux out through the other, a source inside, and the storage that changes to balance them. Right, the same box cut into five cells: each flux between two cells leaves one and enters the next, so only the two outer walls are left in the sum.
```

The budget of a box. Left, what is stored changes only through the walls and the source. Right, the same box cut into cells: every inner flux is subtracted from one cell and added to the next, so it drops out of the total whatever its value, right or wrong.
:::

The right side of the figure is the most useful fact on this page. Every inner flux cancels in the sum, so the total is kept *whatever the inner fluxes are*. A flux can come out of an untrained network and the total is still right. The error is in where the quantity is, never in how much of it there is.

The budget holds for every box, however small, so the divergence theorem turns it into an equation at a point:

*The same budget at a point, in flux form*

$$
\partial_t x = -\nabla \cdot \mathcal{F} + S
$$ (eq-model-stack-conservation-flux-form)

This is what the rung hands to the rest of the ladder: the tendency is a flux divergence plus a source. What the flux is, it leaves to the [process law](#model-stack-process-law), on a grid the [architecture](#model-stack-architecture) chooses.

**A law restricts the trajectories; it does not choose one.** In the letters of the [ladder page](#model-stack-theory-first), $H_\text{CL}$ sits after the bar of [the joint](#eq-model-stack-theory-first-joint). Taken alone, it cuts away every trajectory that breaks the law and keeps the relative odds of the rest:

*Conditioning on the laws: the trajectories that break them get zero probability*

$$
p(\vect{x}_{0:T} \mid \vect{u}_{0:T}, H_\text{CL}) \propto p(\vect{x}_{0:T} \mid \vect{u}_{0:T}) \prod_{t=0}^{T} \vect{1}[c_\text{eq}(\vect{x}_t) = \vect{0}] \vect{1}[c_\text{ineq}(\vect{x}_t) \le \vect{0}]
$$ (eq-model-stack-conservation-restrict)

Here $\vect{x}_t \in \mathbb{R}^{D_x}$ is the state at step $t$, $\vect{u}_{0:T}$ the forcing, $c_\text{eq}$ and $c_\text{ineq}$ the equalities and the inequalities the state must obey, and $\vect{1}[\cdot]$ is one where the condition holds and zero elsewhere (for an equality, the density restricted to the surface where it holds). A budget is an equality of this kind between two steps rather than at one. What goes inside the brackets is the first question, what is kept. Whether the bracket is really a zero or one, or something softer, is the second, how hard it is kept.

:::::::{figure}
:label: fig-model-stack-conservation-questions
:class: gs-figure
:no-subfigures:

::::::{grid} 1
:::::{div}
:class: gs-flow gs-flow-levels gs-mm-ladder

:::{div}
:class: gs-flow-title
What is kept · then how hard
:::

::::{div}
:class: gs-mm-rungs

:::{div}
:class: gs-step gs-step-physics
<span class="gs-name">A budget</span>{span .gs-tags .gs-lvl}`$\partial_t x = -\nabla \cdot \mathcal{F} + S$`<span class="gs-q">what is counted, and how its total may change</span><span class="gs-q">rules out: making or losing it inside the box</span>
:::

:::{div}
:class: gs-arrow
<span class="gs-arrow-label">fewer trajectories left</span>
:::

:::{div}
:class: gs-step gs-step-physics
<span class="gs-name">A relation</span>{span .gs-tags .gs-lvl}`$c_\text{eq}(\vect{x}) = \vect{0}$`<span class="gs-q">what ties the variables together at every instant</span><span class="gs-q">rules out: variables that move apart</span>
:::

:::{div}
:class: gs-arrow
:::

:::{div}
:class: gs-step gs-step-physics
<span class="gs-name">A bound</span>{span .gs-tags .gs-lvl}`$c_\text{ineq}(\vect{x}) \le \vect{0}$`<span class="gs-q">which values are possible at all</span><span class="gs-q">rules out: negative mass</span>
:::

:::{div}
:class: gs-arrow
:::

:::{div}
:class: gs-step gs-step-physics
<span class="gs-name">An invariant</span>{span .gs-tags .gs-lvl}`$\mathrm{d}E / \mathrm{d}t = 0$`<span class="gs-q">what the motion keeps without being told to</span><span class="gs-q">rules out: energy from nowhere</span>
:::

:::{div}
:class: gs-arrow
:::

:::{div}
:class: gs-step gs-step-physics
<span class="gs-name">A symmetry</span>{span .gs-tags .gs-lvl}`$f(R \vect{x}) = R f(\vect{x})$`<span class="gs-q">what the law cannot depend on</span><span class="gs-q">rules out: a law that changes with the map's orientation</span>
:::

:::{div}
:class: gs-arrow
:::

:::{div}
:class: gs-step gs-step-fit gs-step-dashed
<span class="gs-name">How hard each is kept</span>{span .gs-tags .gs-lvl}`$\beta_\text{pen}$`<span class="gs-q">left out, a penalty, a projection, by construction</span><span class="gs-q">as hard as we are sure of the law</span>
:::

<span class="gs-mm-loop"><span class="gs-mm-loop-lab">read the residual of the budget</span></span>
::::
:::::
::::::

The conservation rung, drawn conceptually: five things a model can be made to keep, and for each of them how hard. A misfit comes back through the residual of the budget, what is left when storage, fluxes and sources are added up. The [same rung with the stack's libraries](#model-stack-conservation-the-rung-in-the-libraries) is further down.
:::::::

(model-stack-conservation-what-is-kept)=
## What is kept

Five kinds of statement are often all called "the conservation laws". They are worth telling apart, because they fail differently and are kept by different means.

(model-stack-conservation-a-budget)=
### A budget: what is counted

The first choice is the quantity. A plume model counts methane, a shallow-water model counts water and momentum, and quasi-geostrophy (QG) counts one thing only, the potential vorticity. Each quantity brings a budget like {eq}`eq-model-stack-conservation-flux-form` and at least one variable to carry it. The [Navier–Stokes, nine ways](../../../background/navier_stokes.md) page walks the ocean's list from mass alone to the full equations.

Once a quantity is counted, every other part of the model has to respect the count, and the closure is the part that tends to forget. Written as a flux divergence, $p = -\nabla \cdot \mathcal{F}_\text{sub}(\vect{x}; \gvect{\theta})$, it moves the quantity between cells and cannot change the total. Written as a free tendency, one number per cell, it can create the quantity with nothing to pay for it.

A budget is also the first check on any data. Suppose the sea surface over a box of 1000 km by 1000 km rises by 10 cm in ten days. The storage term is $0.1 \times 10^{12} / (8.64 \times 10^5) \approx 1.2 \times 10^5\ \mathrm{m^3\ s^{-1}}$, so about 0.12 Sv more must flow in than out. If the currents on the same map do not converge by that much, one of the two is wrong, and we know it without a model of either.

A budget is over-constrained when we close one that is open, a basin with a strait modelled as a bathtub. It is under-constrained when a quantity that matters is not counted: a plume model that takes the wind as given has no objection to a wind that no atmosphere could sustain.

(model-stack-conservation-a-relation)=
### A relation: what holds at every instant

Some laws have no time derivative. Water is nearly incompressible, so $\nabla \cdot \vect{v} = 0$ at every instant. The large-scale current balances the pressure, so the sea-surface height gives the streamfunction, $\psi = g \eta / f_0$, with $g$ the gravity and $f_0$ the Coriolis parameter. In QG the potential vorticity $q$ and the streamfunction are tied by

$$
c_\text{eq}(q, \psi) = \nabla^2 \psi - \frac{\psi}{L_d^2} + \beta y - q = 0
$$ (eq-model-stack-conservation-inversion)

where $L_d$ is the deformation radius, $\beta$ the change of the Coriolis parameter with latitude and $y$ the distance north. Knowing $q$ everywhere gives $\psi$ everywhere, by an elliptic solve.

A relation usually comes from a budget with something fast taken out. Sound waves and fast surface waves cross the basin in minutes or hours; we let them act instantly, and what is left of their budget is a relation. This is why a relation removes variables rather than adding them: a map of SSH and currents in geostrophic balance has the information of one map and not three.

So a relation is over-constrained exactly where the fast part matters. Geostrophy fails near the equator, where $f_0$ goes to zero, and at the small scales a wide-swath altimeter sees, where internal tides move the sea surface. It is under-constrained when SSH and velocity are mapped separately and the two maps disagree.

(model-stack-conservation-a-bound)=
### A bound: which values are possible

A concentration cannot be negative, and a sea-ice fraction stays between zero and one. These are the inequalities $c_\text{ineq}(\vect{x}) \le \vect{0}$, and positivity is the case $c_\text{ineq}(\vect{x}) = -\vect{x}$. They are not conservation laws in the strict sense, but they interact with one: setting every negative value to zero adds mass each time. They also restrict the distribution of the state, since a Gaussian background around a methane field that is zero almost everywhere breaks the bound before any observation is used. Choosing a positive family belongs to the [uncertainty](#model-stack-uncertainty).

A bound is over-constrained when it is put on the estimate instead of the truth. A methane enhancement retrieved with noise *should* be negative in half of the empty pixels, and clipping them turns noise with zero mean into a positive emission. It is under-constrained when an advection scheme undershoots next to a sharp plume and hands the chemistry a negative concentration.

(model-stack-conservation-an-invariant)=
### An invariant: what follows from the laws

Nobody writes the energy into a QG model. It has one equation, for the potential vorticity, and yet with no closure, no forcing and $\psi = 0$ on the walls it keeps two numbers:

*Energy and enstrophy, kept by the 1.5-layer QG equation*

$$
\begin{aligned} E &= \frac{1}{2} \int_\Omega \left( \Vert \nabla \psi \Vert_2^2 + \frac{\psi^2}{L_d^2} \right) \mathrm{d}A && \text{energy} \\ Z &= \frac{1}{2} \int_\Omega q^2 \mathrm{d}A && \text{enstrophy} \\ \frac{\mathrm{d}E}{\mathrm{d}t} &= 0 && \text{energy is kept} \\ \frac{\mathrm{d}Z}{\mathrm{d}t} &= 0 && \text{enstrophy is kept} \end{aligned}
$$ (eq-model-stack-conservation-energy-enstrophy)

Both follow from the shape of the advection term, the Jacobian $J(\psi, q) = \partial_x \psi \partial_y q - \partial_y \psi \partial_x q$: integrated over the domain against $\psi$ it gives zero, which is the energy, and against $q$ it gives zero as well, which is the enstrophy. A flow that has to keep both cannot send its energy to small scales, so the energy goes to larger ones [@fjortoft1953], and this is why eddies merge and grow instead of breaking up.

An invariant is a consequence, so nothing in the code protects it: the equation on the grid keeps whatever its discrete Jacobian happens to cancel. {cite:t}`arakawa1966` found a combination of three simple forms that cancels both sums exactly. We ran the same decaying eddies twice, once with the Jacobian written with centred differences and once with Arakawa's.

:::{figure}
:label: fig-model-stack-conservation-two-jacobians
:no-subfigures:

```{image} ../../../images/lens_model_stack/conservation_two_jacobians-light.svg
:class: gs-only-light
:alt: Energy (solid) and enstrophy (dashed) of the same quasi-geostrophic flow, over their starting values. With the centred Jacobian the enstrophy doubles within three eddy crossings, the energy follows, and the run blows up; with the Arakawa Jacobian both stay at one for the whole run.
```

```{image} ../../../images/lens_model_stack/conservation_two_jacobians-dark.svg
:class: gs-only-dark
:alt: Energy (solid) and enstrophy (dashed) of the same quasi-geostrophic flow, over their starting values. With the centred Jacobian the enstrophy doubles within three eddy crossings, the energy follows, and the run blows up; with the Arakawa Jacobian both stay at one for the whole run.
```

Two invariants, kept by one grid scheme and lost by the other: energy (solid) and enstrophy (dashed). Quasi-geostrophic eddies on a 64 by 64 doubly periodic grid with no closure and no forcing, so both should stay at one. One eddy crossing is an eddy's wavelength over the root-mean-square velocity. Computed, on synthetic eddies, with `gridax` `arakawa_jacobian` and with centred differences.
:::

Both schemes are second-order accurate, and over one step it is hard to tell them apart. With centred differences the enstrophy doubles after 2.3 eddy crossings and then the run is lost. With Arakawa's Jacobian it has moved by less than one part in a million after 24. For eddies of 200 km in currents of 20 cm/s, that is a model whose enstrophy has doubled within a month against one still going after nine.

An invariant is over-constrained when it is kept in a model whose job is to lose it. The real ocean dissipates enstrophy at scales we cannot resolve, and a coarse model that keeps all of it fills with noise at the grid scale. It is under-constrained in the run above, where nothing was wrong with the physics and the scheme still made energy.

(model-stack-conservation-a-symmetry)=
### A symmetry: what the law cannot depend on

The physics of an eddy does not change if we shift the map or turn it. For a tendency $f$ and an operation $R$ on the state (a shift, a rotation), this reads $f(R \vect{x}) = R f(\vect{x})$: turning the map and then stepping gives the same answer as stepping and then turning.

Symmetries sit on this rung because, for a flow without friction, Noether's theorem ties each continuous symmetry to something the flow keeps. A law that is the same today and tomorrow keeps the energy; one that is the same a kilometre to the east keeps the eastward momentum. Fluids have one more: the motion does not care which parcel is called which, and that freedom gives the conservation of potential vorticity [@salmon1988]. So saying what a system is indifferent to and saying what it conserves are two ways of making one hypothesis.

A symmetry is over-constrained when we impose one the system has lost. The change of the Coriolis parameter with latitude breaks the shift to the north, and a coastline breaks the shift to the east as well. It is under-constrained when a network has to learn from data that north and east are the same physics, which it does only approximately and only for the orientations it was shown.

(model-stack-conservation-three-ways-to-keep-a-constraint)=
## How hard it is kept

Choosing a law is half of the hypothesis. The other half is how firmly the model is held to it. It can be left out, and then the data have to teach it. Otherwise there are three ways to put it in.

:::{figure}
:label: fig-model-stack-keep-constraint
:no-subfigures:

```{image} ../../../images/lens_model_stack/keep_constraint-light.svg
:class: gs-only-light
:alt: Three ways to keep a constraint, each with the same curve standing for the states that obey it. A penalty pulls a step towards the curve and ends near it. A projection takes a free step and then moves the state back onto the curve along the shortest path. By construction, the step moves along the curve and never leaves it.
```

```{image} ../../../images/lens_model_stack/keep_constraint-dark.svg
:class: gs-only-dark
:alt: Three ways to keep a constraint, each with the same curve standing for the states that obey it. A penalty pulls a step towards the curve and ends near it. A projection takes a free step and then moves the state back onto the curve along the shortest path. By construction, the step moves along the curve and never leaves it.
```

Three ways to keep a law, drawn generically. The curve is the set of states that obey it.
:::

(model-stack-conservation-a-penalty)=
### A penalty: the law as one more observation

Add the residual of the law to the cost, with a weight $\beta_\text{pen}$:

$$
\mathcal{J}(\vect{x}) = \ell(\vect{x}) + \beta_\text{pen} \Vert c_\text{eq}(\vect{x}) \Vert_2^2
$$ (eq-model-stack-conservation-penalty)

where $\ell$ is the misfit to the data and $c_\text{eq}(\vect{x}) \in \mathbb{R}^{D_c}$ the residual. Read as a probability, $\exp(-\beta_\text{pen} \Vert c_\text{eq}(\vect{x}) \Vert_2^2)$ is a Gaussian likelihood: the penalty pretends that an instrument measured the residual, read zero, and had an error variance of $1 / (2 \beta_\text{pen})$. So the weight says how large a violation we would believe. If geostrophy holds to about 10% at the scales of our map, that number sets $\beta_\text{pen}$.

A penalty is right for a law that is only roughly true. It is wrong for a law that is exact, because the model will trade a little mass for a little fit, and raising the weight to forbid the trade makes the optimisation stiff.

(model-stack-conservation-a-projection)=
### A projection: break it, then repair it

Take a free step, then move to the nearest state that obeys the law. For a linear law $\mat{A} \vect{x} = \vect{b}$, with $\mat{A} \in \mathbb{R}^{D_c \times D_x}$ and $\vect{b} \in \mathbb{R}^{D_c}$:

*A projection, and who pays for it*

$$
\Pi(\vect{x}) = \vect{x} - \gmat{\Sigma}_x \mat{A}^\top (\mat{A} \gmat{\Sigma}_x \mat{A}^\top)^{-1} (\mat{A} \vect{x} - \vect{b})
$$ (eq-model-stack-conservation-projection)

"Nearest" needs a distance, and that is the matrix $\gmat{\Sigma}_x \in \mathbb{R}^{D_x \times D_x}$. The expression is the mean of a Gaussian with covariance $\gmat{\Sigma}_x$ after it is told that the law holds exactly. The covariance decides who pays for the repair: components we are less sure of pay more. The textbook projection takes $\gmat{\Sigma}_x = \mat{I}$ and never says so, and [the tracer runs](#model-stack-conservation-the-budget-kept-in-four-ways) show how much that matters.

Incompressibility is the classic case: a pressure solve is this projection, at the cost of one elliptic solve per step. A nonlinear law has no one-shot formula, so we linearise it, project, and repeat until the residual is below a tolerance.

(model-stack-conservation-by-construction)=
### By construction: variables that cannot break it

The strongest way is to change what the model is written in. Write the velocity from a streamfunction, $\vect{v} = (-\partial_y \psi, \partial_x \psi)$, and it has no divergence for any $\psi$ at all. Write a tendency as a flux divergence and the total is kept for any flux. Pass a viscosity through a softplus and it is positive for any input. Nothing is checked because nothing can break.

The price is that no amount of data will show that the law was wrong, because every state that would show it has been removed. {cite:t}`beucler2021constraints` built conservation of energy and mass into the last layers of a network that emulates convection, without losing accuracy. Those laws are exact. Had they been approximate, the same layers would have been a mistake the training could not see.

(model-stack-conservation-the-cross-product)=
## The cross product

**Each cell is one hypothesis: a law, and how hard the model is held to it.** A model picks one cell in every row, and the rows are independent: a shallow-water model may keep its mass by construction and let its energy drift.

:::{figure}
:label: fig-model-stack-conservation-how-hard
:no-subfigures:

```{image} ../../../images/lens_model_stack/conservation_how_hard-light.svg
:class: gs-only-light
:alt: What is kept against how hard it is kept. Down, the budget, a relation, a bound, an invariant, a symmetry. Across, left out, a penalty, a projection, by construction. Budget: the total drifts, its drift is charged, the total is put back, every term is a flux. Relation: the residual grows, is charged, the nearest state that obeys, variables that always obey. Bound: crossed, charged, clipped, a map into the range. Invariant: it drifts, its drift is charged, rescaled to its first value, the scheme cancels it exactly. Symmetry: learned from data if at all, disagreement is charged, averaged over the rotations, a form that turns with the flow.
```

```{image} ../../../images/lens_model_stack/conservation_how_hard-dark.svg
:class: gs-only-dark
:alt: What is kept against how hard it is kept. Down, the budget, a relation, a bound, an invariant, a symmetry. Across, left out, a penalty, a projection, by construction. Budget: the total drifts, its drift is charged, the total is put back, every term is a flux. Relation: the residual grows, is charged, the nearest state that obeys, variables that always obey. Bound: crossed, charged, clipped, a map into the range. Invariant: it drifts, its drift is charged, rescaled to its first value, the scheme cancels it exactly. Symmetry: learned from data if at all, disagreement is charged, averaged over the rotations, a form that turns with the flow.
```

What is kept (down) against how hard it is kept (across), drawn generically. The orange cells are the ones this page runs: the invariant with [two Jacobians](#fig-model-stack-conservation-two-jacobians) above, and the budget in [all four ways](#fig-model-stack-conservation-four-ways) below.
:::

**One rule fills the grid: hold the model to a law as hard as you are sure of it, at the model's scale.** A law that is exact there is kept by construction. A law that is nearly true is a penalty, with the violation we would believe as its error. A law we doubt is left out and checked afterwards. The common mistakes are a penalty on the mass budget, which is exact, and geostrophy built into a model that is asked for internal tides.

(model-stack-conservation-the-budget-kept-in-four-ways)=
### The budget, kept in four ways

We take a tracer that drifts and spreads around a ring of 128 cells, and give a model 40 noisy pairs of a state and the state one step later (the noise is 1% of a puff's peak). The model is the smallest learned one there is: each cell's next value is a weighted sum of its five neighbours, with the weights $w_k$ fitted by least squares. For this model the law is one line,

$$
\sum_n c_{t+1,n} = \left( \sum_k w_k \right) \sum_n c_{t,n}
$$ (eq-model-stack-conservation-stencil)

where $c_{t,n}$ is the concentration in cell $n$ at step $t$: the mass is kept when the five weights add up to one, and only then. We fit the weights with the law left out, with a penalty on $\sum_k w_k - 1$, with the free weights and a projection after each step, and with the step written as a difference of fluxes. Then we run each for 300 steps.

:::{figure}
:label: fig-model-stack-conservation-four-ways
:no-subfigures:

```{image} ../../../images/lens_model_stack/conservation_four_ways-light.svg
:class: gs-only-light
:alt: A learned tracer step with its budget kept in four ways, run for 300 steps. Left, the total mass over the start: left out, it grows to 2.4; with a penalty, to 1.6; with a projection or by construction it stays at one. Right, the last state against the truth: left out, the puff is too tall; the projection keeps the total but its background is negative everywhere away from the puff; by construction the background is zero and the puff is too flat.
```

```{image} ../../../images/lens_model_stack/conservation_four_ways-dark.svg
:class: gs-only-dark
:alt: A learned tracer step with its budget kept in four ways, run for 300 steps. Left, the total mass over the start: left out, it grows to 2.4; with a penalty, to 1.6; with a projection or by construction it stays at one. Right, the last state against the truth: left out, the puff is too tall; the projection keeps the total but its background is negative everywhere away from the puff; by construction the background is zero and the puff is too flat.
```

One learned step, its budget kept in four ways, then run for 300 steps. Left, the total mass over its starting value (the projection and the flux form lie on each other). Right, the last state. Computed, on synthetic data; the projection shares the missing mass evenly between the cells.
:::

After one step, all four have the same error, 0.0025 of the puff's starting peak. After 300 steps, the model with the law left out has 2.4 times the mass it started with. Its weights add up to 1.0029 instead of one, an error nobody would notice, and $1.0029^{300}$ does the rest. The penalty, with the weight we gave it, halves the error in the sum and still ends with 55% too much mass.

The projection and the flux form both keep the total, and their states are very different. The projection removes the extra mass evenly from all the cells, so by the end the empty part of the ring holds a concentration of $-0.10$: the budget is perfect and the answer has negative methane in it. This is the covariance in {eq}`eq-model-stack-conservation-projection` at work, since $\gmat{\Sigma}_x = \mat{I}$ says we are as unsure of the empty cells as of the puff. If each cell pays in proportion to what it holds, nothing goes negative, and the error at the last step falls from 0.114 to 0.063, about the same as the flux form's 0.060.

And the flux form is not right either. Its puff is too flat, because the noise in the inputs biased the fitted fluxes towards too much mixing. A conserved total says how much tracer there is and nothing about where, and that error has to be fixed in the [process law](#model-stack-process-law).

(model-stack-conservation-the-front-what-each-law-bought)=
### What each choice costs

A penalty costs a weight to set and a stiffer fit. A projection costs a solve at every step. A form that keeps the law by construction usually costs the least compute, but every other part of the model has to be written in it too: add one free tendency to a model in flux form and the guarantee is gone.

What a law buys is mostly length. The four tracer models were equal at one step and very different at 300, so a law is worth the most in long rollouts and wherever the data are few. For a single short forecast with plenty of data we may not see the difference, and a test that only scores one step will not tell us.

(model-stack-conservation-where-a-learned-model-sits)=
### Where a learned model sits

Every learned piece of a model sits in one of these cells, whether or not anyone chose it. A network that returns a free tendency, `sesmax_param` `NeuralTendency`, is in the first column for every row. `LearnedViscosity` is further to the right: a softplus makes its viscosity positive and a stress divergence turns it into a tendency, so in a periodic box it keeps momentum and never adds kinetic energy, whatever its weights. That is also its limit. Real eddies return some energy to the large scales (backscatter), and this closure cannot represent it however much data it sees.

This is the structure axis of the [design plane](#model-stack-process-law) on the process-law page: moving right leaves fewer functions the closure could be, and so needs less data to pin it.

(model-stack-conservation-the-whole-rung)=
## The whole rung

In the [model anatomy](#model-stack-data-first-the-general-form-the-model-anatomy), the rung owns the form of the resolved dynamics and the two constraint lines. It also decides which sources exist, though not their form:

*The model anatomy: what this rung fixes*

$$
\begin{aligned} \partial_t \vect{x} &= \underbrace{f(\vect{x})}_{-\nabla \cdot \mathcal{F}(\vect{x})} && \text{drift: resolved dynamics} \\ &+ p(\vect{x}, \vect{x}_{\lt t}, \vect{u}; \gvect{\theta}) && \text{drift: closure} \\ &+ S(\vect{x}, \vect{u}; \vect{w}) && \text{drift: sources} \\ &+ \int_0^t K(\vect{x}(t - \tau), \tau) \mathrm{d}\tau && \text{drift: memory} \\ \vect{x}_t &\sim p(\vect{x}_t \mid \vect{x}_{\lt t}, \vect{u}, \gvect{\theta}, \vect{w}) && \text{transition} \\ \underbrace{c_\text{eq}(\vect{x})}_{\text{this rung}} &= \vect{0} && \text{constraints} \\ \underbrace{c_\text{ineq}(\vect{x})}_{\text{this rung}} &\le \vect{0} && \text{inequalities} \\ B(\vect{x}) &= b(\vect{u}) \text{ on } \partial \Omega && \text{boundaries} \\ \vect{x}_0 &\sim p(\vect{x}_0) && \text{initial state} \\ \vect{y}_t &\sim p(\vect{y}_t \mid \vect{x}_t, \gvect{\theta}) && \text{observation} \\ (\gvect{\theta}, \vect{w}) &\sim p(\gvect{\theta}, \vect{w}) && \text{parameters} \end{aligned}
$$

This is [the anatomy](#eq-model-stack-anatomy) with its lines annotated, and the symbols are defined there. The rung owns no step of the [assumption ladder](#model-stack-data-first-the-assumption-ladder). It narrows every step instead: the other rungs choose their window, closure and noise among the ones that keep these lines true.

| What is kept | In the model anatomy | What it rules out | Over-constrained | Under-constrained |
|---|---|---|---|---|
| a budget | $f$ as a flux divergence; which $S$ exist | making or losing the quantity inside the domain | an open budget closed | a quantity that matters is not counted |
| a relation | $c_\text{eq}(\vect{x}) = \vect{0}$ | variables that move apart | imposed where the fast part matters | maps that contradict each other |
| a bound | $c_\text{ineq}(\vect{x}) \le \vect{0}$ | impossible values | put on a noisy estimate | undershoots passed on |
| an invariant | a property of $f$ and of the solve | energy from nowhere | kept where the ocean dissipates | a scheme that makes energy |
| a symmetry | a property of $f$ and $p$ | a law that depends on the map's orientation | imposed where a coast breaks it | learned from too few orientations |

**The two failures look different here than on the rungs below.** An over-constrained law shows at once, as a misfit that no parameter removes and that has the shape of the missing term: a trend, an offset, a flux through the wall we closed. An under-constrained one hides until the run is long enough for a small leak to add up. So the first is found by looking at residuals, and the second only by adding up a budget.

(model-stack-conservation-the-rung-in-the-libraries)=
### The rung in the stack's libraries

| What is kept | A projection, or a solve | By construction | Checked by |
|---|---|---|---|
| a budget | — | `gridax` `divergence`, `diffusive_fluxes`; `plumax` `advection_tendency` in flux form | `sesmax_experiment.monitor` `ConservationDriftMonitor` |
| a relation | `sesmax_core` `pv_inversion`, `pressure_from_divergence`; `gridax` `geostrophic_velocity` | `gridax` `grad_perp` (a velocity from a streamfunction); `kernellib` `DivergenceFree`, `Helmholtz` for a Gaussian-process prior | `sesmax_ocean.checks` `check_pv_inversion` |
| a bound | — | `gridax` flux limiters (`minmod`, `mc`); the softplus in `sesmax_param` `LearnedViscosity` | — |
| an invariant | — | `gridax` `arakawa_jacobian` | `sesmax_ocean.eval` `kinetic_energy`, `total_enstrophy`; `sesmax_experiment.monitor` `EnergyGrowthMonitor` |
| a symmetry | — | — | — |

The penalty has no column because it is one more term in a cost. The dashes are gaps or one-line operations. The clearest gap is the last row: there is no equivariant network in the stack today, so a symmetry is either kept by a formula such as an isotropic viscosity or learned.

(model-stack-conservation-example-sea-surface-height)=
## Sea-surface height, through the rung and back

**There: choosing the laws.** The data are along-track SSH anomalies and the goal is a daily map, as on the [ladder page](#model-stack-theory-first-sea-surface-height). SSH makes the first question concrete, because the height of the sea surface *is* a budget: the volume of water in a column. We could count volume and momentum and get shallow water, fast waves included. For a daily map of eddies we do not want the waves, so we take the balanced version and count one thing, the potential vorticity.

| What is kept | The choice for the map | What it rules out | How hard, and why |
|---|---|---|---|
| a budget | potential vorticity $q$, changed only by advection, the wind's curl and drag | an eddy that appears with nothing to feed it | by construction, $\partial_t q = -J(\psi, q) + p + S$ |
| a relation | $q$ and $\psi$ tied by {eq}`eq-model-stack-conservation-inversion`; SSH by $\eta = f_0 \psi / g$ | currents that disagree with the map | by a solve, exact on the grid; true to about the Rossby number |
| a bound | none | | |
| an invariant | energy and enstrophy, {eq}`eq-model-stack-conservation-energy-enstrophy` | eddies that grow on their own | by construction, with the Arakawa Jacobian |
| a symmetry | the shift to the east, away from coasts; $\beta$ breaks the shift to the north | eddies that behave differently at two longitudes | by a uniform grid |

Once the wind, the drag and an eddy closure are switched on, energy and enstrophy become budgets with sources and sinks. This gives the closure a job that can be written down: drain the enstrophy at the grid scale, and do not drain the energy with it.

**Back: reading the residual.** Suppose we run the model for a year without data, and it loses energy faster than the drag and the closure say it should. We add up storage minus every source and sink we know, and look at what is left (`sesmax_ocean.qg` `spectral_energy_budget` does this scale by scale).

We start from what is cheapest to check. If the residual is there with the wind, the drag and the closure all turned off, the solve is leaking, as the centred Jacobian did. If it appears with the closure, the closure was probably written as a free tendency. If it sits along the edges, the open boundary is letting eddies out and we did not count the flux. Only when all three are clean is the law itself in question.

There is one SSH misfit that does reach the law. Suppose the residual between the map and the altimeter is the same everywhere, rises in summer and falls in winter. No eddy looks like this. The water is warming and expanding: with a thermal expansion coefficient of $2 \times 10^{-4}\ \mathrm{K^{-1}}$, one degree of warming over the top 100 m lifts the surface by 2 cm. Our model counts volume instead of mass (the Boussinesq approximation, which most ocean models make), so its mean sea level cannot move. {cite:t}`greatbatch1994` showed that the missing part is, to a good approximation, a single number per time step, uniform over the domain, which can be computed from the density and added to the sea level afterwards.

So the revision is small, a new quantity to keep track of (the heat) and one number added to the map, but it is a revision of $H_\text{CL}$. On the ladder page the climb stopped at the architecture. This misfit goes past it: no viscosity, better closure or second layer without heat will raise the sea level. Without this rung in the list, the offset would most likely be absorbed by the background or the altimeter's bias, and the map would look right for the wrong reason.

(model-stack-conservation-example-the-emission-rate-of-a-methane-plume)=
## A methane plume, through the rung and back

**There: a law that does the inference on its own.** The data are column enhancements in one satellite scene and the goal is the emission rate $Q$ of a facility, as on the [ladder page](#model-stack-theory-first-a-methane-plume). We count one thing, the mass of methane, and that budget is enough to get the answer with no closure at all.

Take the concentration $c$, with $s_\text{down}$, $s_\text{cross}$ and $s_\text{alt}$ the downwind, crosswind and vertical coordinates, and draw a box around the source whose far wall cuts the plume at a distance $s_\text{down}$. Four assumptions simplify its budget:

:::{prf:assumption} A1 · Steady
:label: asm-model-stack-conservation-1

$\partial_t c = 0$, so nothing is stored in the box.
:::

:::{prf:assumption} A2 · A uniform wind along $s_\text{down}$
:label: asm-model-stack-conservation-2

$U$ does not vary across the section.
:::

:::{prf:assumption} A3 · Closed edges
:label: asm-model-stack-conservation-3

The crosswind and vertical fluxes vanish far from the plume, and the ground lets nothing through.
:::

:::{prf:assumption} A4 · Slender
:label: asm-model-stack-conservation-4

Diffusion along the wind is small beside advection.
:::

A1 removes the storage, A3 closes every wall but the far one, and A4 leaves only advection through that wall. So what the source puts in has to come out through the section, and A2 takes the wind out of the integral:

*Every section of the plume carries the emission rate*

$$
\begin{aligned} Q &= \underbrace{\int_{-\infty}^{\infty} \int_0^\infty U c(s_\text{down}, s_\text{cross}, s_\text{alt}) \mathrm{d}s_\text{alt} \mathrm{d}s_\text{cross}}_{\text{A1, A3, A4}} \\ &= \underbrace{U \int_{-\infty}^{\infty} \Delta \Omega(s_\text{down}, s_\text{cross}) \mathrm{d}s_\text{cross}}_{\text{A2}} \end{aligned}
$$ (eq-model-stack-conservation-cross-section)

The column enhancement $\Delta \Omega = \int_0^\infty c \mathrm{d}s_\text{alt}$ (one symbol, in $\mathrm{kg\ m^{-2}}$) is what the satellite measures. The dispersion widths are nowhere in this equation: how the plume spreads changes the shape of every section and the sum of none. This is the cross-sectional flux method, and the integrated mass enhancement of {cite:t}`varon2018` is its close relative, a budget of the whole plume instead of one section.

In numbers, a facility emitting $1000\ \mathrm{kg\ h^{-1}}$, or $0.28\ \mathrm{kg\ s^{-1}}$, in a wind of $5\ \mathrm{m\ s^{-1}}$ has $0.28 / 5 = 0.056$ kg of methane in each metre of plume. Spread over a Gaussian section with a width $\sigma_\text{cross}$ of 100 m, that is $2.2 \times 10^{-4}\ \mathrm{kg\ m^{-2}}$ at the centre, about 2% of the methane already in the column.

| What is kept | The choice for the plume | What it rules out | How hard, and why |
|---|---|---|---|
| a budget | methane mass, one source, no sink | a plume that gains or loses mass downwind | by construction in the Gaussian plume; in flux form in `EulerianDispersion` |
| a relation | none in the plume; incompressible air in a large-eddy simulation | | a projection, the pressure solve |
| a bound | $c \ge 0$ | negative methane | by the closed form for the state; not imposed on the retrieved pixels |
| an invariant | the flux through every section, {eq}`eq-model-stack-conservation-cross-section` | sections that disagree | a consequence of the budget under A1 to A4 |
| a symmetry | reflection about the plume's axis | a plume that leans to one side | by the closed form; broken by a turning wind |

**Back: reading the residual.** The law says every section gives the same $Q$. Suppose we compute it at several distances and it falls: 790 $\mathrm{kg\ h^{-1}}$ near the source, 350 $\mathrm{kg\ h^{-1}}$ further out. Is the law wrong? Methane does have a sink, but it lives about nine years in the atmosphere and takes 2000 s to blow 10 km, so the fraction lost on the way is under one part in $10^5$. The budget is safe, and the leak is in how we did the counting.

The first suspect is the mask. A section is usually summed over the pixels above a detection threshold, and as the plume widens it gets fainter, so more of its edges fall below. With a threshold of $10^{-4}\ \mathrm{kg\ m^{-2}}$ and the plume above, the pixels that pass hold 79% of the mass where $\sigma_\text{cross}$ is 100 m, and 35% where it is 200 m. These are the 790 and 350 we started from, out of a true 1000, with nothing wrong but the mask.

If the sections still disagree without a mask, the assumptions come next. A wrong wind moves every section by the same factor and would not explain a trend, but a plume that rises into faster wind would. The last suspect is A1, the steady state. A section at 10 km carries what left the source half an hour before the overpass, so with a source that switches on and off the sections *should* disagree, and what they show is the history of $Q$. The budget still holds, now with its storage term:

$$
\int_\Omega c(\vect{s}, t) \mathrm{d}V = \int_0^t Q(t') \mathrm{d}t'
$$ (eq-model-stack-conservation-puffs)

as long as the release started at $t = 0$ and nothing has left the scene. That is a train of puffs, `GaussianPuff` in place of `GaussianPlume`, the same [architecture revision](#model-stack-theory-first-a-methane-plume) as on the ladder page. For SSH the residual changed the law. For the plume the law did not move, and because it did not, it could tell us which of the things below it was wrong.

(model-stack-conservation-from-the-data-side)=
## Where conservation meets the game

**The game of dependencies reaches half of this rung.** When [the game](#model-stack-data-first) gives each sample several variables, it is asking this rung's first question: what is counted. The data can answer it, up to a point. A joint density of SSH and currents will find that the two are strongly related, and the residuals will show when a variable is missing.

What the data cannot supply is the word "always". A density fitted to a thousand maps of SSH and currents will lie close to a thin surface, which is geostrophy seen from outside. The density says that the samples have been close to it so far; the law says that every map will be, including the ones from a regime nobody has sampled. The tracer runs make the same point: forty pairs of states gave weights that sum to 1.0029, a very good estimate of one, and it was still not one.

So the traffic goes both ways. The rung gives the game the ability to extrapolate. The game gives the rung a test: add up the budget on the data and see whether what is left looks like noise. If it has a pattern, something is missing, either from the budget or from what we count. [Gupta's page](#model-stack-theory-first-where-the-ladder-meets-the-game) reads the same meeting line by line.

(model-stack-conservation-where-this-page-meets-the-other-levels)=
## Where this rung meets the other levels

**The [architecture](#model-stack-architecture) decides where the walls are.** It picks the cells of the grid and the domain whose boundary the outer fluxes cross. It also decides whether the inner fluxes still cancel on the grid, which is what a staggered grid is for: `gridax` `ArakawaCGrid2D` puts the velocities on the walls, where the fluxes are.

**The [process law](#model-stack-process-law) decides what the inner fluxes are.** This rung asks only that the closure be a flux, and where it is, the closure can be as wrong as it likes without touching the total.

**The [uncertainty](#model-stack-uncertainty) can undo all of it in one line.** Add a model error $\gvect{\eta}_t \sim \mathcal{N}(\vect{0}, \gmat{\Sigma}_\eta)$ to each step, the usual choice in weak-constraint 4D-Var and in a filter, and the total takes a random kick of variance $\vect{1}^\top \gmat{\Sigma}_\eta \vect{1}$, with $\vect{1} \in \mathbb{R}^{D_x}$ the vector of ones (for cells of equal volume). The noise keeps the budget only when $\gmat{\Sigma}_\eta \vect{1} = \vect{0}$, which is what we get by putting the noise on the fluxes instead of on the state. An assimilation update can break the law in the same way, unless the background covariance knows about the total.

**[The solve](#model-stack-solve) and [the emulator](#model-stack-emulator) are checked against this rung.** The invariants are the best test of a solver we have, because they need no reference solution. An emulator should be scored on its budget over a long rollout, and not only on the error of one step.
