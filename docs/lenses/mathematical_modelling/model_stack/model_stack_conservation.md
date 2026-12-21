---
title: "The conservation laws"
subtitle: "GeoStack · lens 3 · the model stack"
short_title: "Conservation laws"
description: "The conservation level of the model stack: what the system is and what it must obey, as four dials, the budget in flux form, three ways to keep a constraint, and the plume flux budget."
label: "model-stack-conservation"
date: "2026-12-20"
---

+++ {"part": "abstract"}

Before anything is carved into elements or closed with a process law, this level says what the system is and what it must obey: which quantities are in, which are conserved, which relations hold at every instant, and what the model may not depend on. It owns no rung of the assumption ladder. It narrows every rung's family instead: whatever the other levels choose, they choose it inside what this level allows.

+++

(model-stack-conservation-where-it-sits)=
## Where it sits

Gupta's [hypothesis ladder](#lens-mathematical-modelling-ladder) puts the conservation level first, and the [Navier–Stokes, nine ways](https://jejjohnson.github.io/geoknowledge/navier-stokes) page already walks the ocean's version of it, from mass alone to the full equations. This page does not repeat that walk; it says what the level fixes in the joint and in the model anatomy, and how hard a model can be made to keep it.

**In the joint, this level decides what the variables are about.** The [game of dependencies](#model-stack-data-first) starts every model from the joint $p(\vect{x}_{0:T}, \vect{y}_{1:T}, \gvect{\theta} \mid \vect{u}_{0:T})$. Before the architecture says how $\vect{x}$ is laid out, this level says what it can hold: a tracer, a velocity, a temperature, a salinity, and what each must obey. Which of them the model carries as prognostic state is the architecture's choice. It also removes states: a state that breaks a constraint has zero probability, whatever the other factors say.

**In the model anatomy, it owns three things.** The form of the resolved dynamics $f$, written as the divergence of a flux so that the total only changes through the boundary and the sources; the constraint line $c_\text{eq}(\vect{x}) = \vect{0}$; and the invariants every other part must leave alone. It also decides which sources $S$ exist at all, though not their form.

*The model anatomy: what this level fixes*

$$
\begin{aligned} \partial_t \vect{x} &= \underbrace{f(\vect{x})}_{-\nabla \cdot \mathcal{F}(\vect{x})} + p(\vect{x}, \vect{x}_{\lt t}, \vect{u}; \gvect{\theta}) + S(\vect{x}, \vect{u}; \vect{w}) + \int_0^t K(\vect{x}(t - \tau), \tau) \mathrm{d}\tau && \text{drift} \\ \vect{x}_t &\sim p(\vect{x}_t \mid \vect{x}_{\lt t}, \vect{u}, \gvect{\theta}, \vect{w}) && \text{transition} \\ \underbrace{c_\text{eq}(\vect{x})}_{\text{this level}} &= \vect{0} && \text{constraints} \\ \underbrace{c_\text{ineq}(\vect{x})}_{\text{this level}} &\le \vect{0} && \text{inequalities} \\ B(\vect{x}) &= b(\vect{u}) \text{ on } \partial \Omega && \text{boundaries} \\ \vect{x}_0 &\sim p(\vect{x}_0) && \text{initial state} \\ \vect{y}_t &\sim p(\vect{y}_t \mid \vect{x}_t, \gvect{\theta}) && \text{observation} \\ (\gvect{\theta}, \vect{w}) &\sim p(\gvect{\theta}, \vect{w}) && \text{parameters} \end{aligned}
$$

This is {eq}`eq-model-stack-anatomy` with its lines annotated, and the symbols are [defined there](#model-stack-data-first-the-general-form-the-model-anatomy); $\mathcal{F}$ is the flux of the conserved quantity. Integrate the drift over the domain and the flux divergence becomes a boundary integral, which is the statement of conservation:

*The budget: the total changes only through the boundary and the sources*

$$
\frac{\mathrm{d}}{\mathrm{d}t} \int_\Omega \vect{x} \mathrm{d}V = -\oint_{\partial \Omega} \mathcal{F}(\vect{x}) \cdot \vect{n} \mathrm{d}A + \int_\Omega s \mathrm{d}V
$$

Here $\vect{n}$ is the outward normal of the boundary $\partial \Omega$. The other parts of the anatomy keep the budget only if they are written to: a closure written as a flux divergence, $p = -\nabla \cdot \mathcal{F}_\text{sub}(\vect{x}; \gvect{\theta})$, moves the quantity around without creating any; a closure written as a free tendency, such as `NeuralTendency`, may create or destroy it.

(model-stack-conservation-the-ladder-four-dials)=
## The ladder: four dials

:::{figure}
:label: fig-model-stack-conservation-dials
:no-subfigures:

```{image} ../../../images/lens_model_stack/conservation_dials-light.svg
:class: gs-only-light
:alt: The conservation level as four dials. Processes: tracer mass, then momentum, heat and salt, chemistry or phase change. Constraints: ignored, a penalty, a projection, by construction. Invariants the solve keeps: none, mass, energy, enstrophy. Symmetries: none, translation, rotation, reflection.
```

```{image} ../../../images/lens_model_stack/conservation_dials-dark.svg
:class: gs-only-dark
:alt: The conservation level as four dials. Processes: tracer mass, then momentum, heat and salt, chemistry or phase change. Constraints: ignored, a penalty, a projection, by construction. Invariants the solve keeps: none, mass, energy, enstrophy. Symmetries: none, translation, rotation, reflection.
```

The conservation level as four dials, drawn generically. Unlike the architecture's dials, these narrow what every other level may choose: a closure, a noise or an emulator that breaks a constraint kept here is wrong whatever it scores. The first dial says what the system is; the other three say how hard the model is made to respect it. The orange one is the dial a learned model turns: the same law, kept softly or exactly.
:::

**Processes: what the system is.** From one tracer's mass, to momentum, to heat and salt, to chemistry or phase change. Each step adds a variable to $\vect{x}$ and a balance equation to the tendency. This is the dial the Navier–Stokes page climbs, and the one jejjohnson's game turns from the data side when it moves from a univariate to a multivariate series.

**Constraints: how a law is kept.** The same law can be ignored, kept softly by a penalty, kept exactly after each step by a projection, or kept by a form that cannot break it. The next section draws the three.

**Invariants: what the solve keeps.** The continuous equations may conserve mass, energy and enstrophy; a discretisation keeps only what it was built to keep. Arakawa's Jacobian keeps both the energy and the enstrophy of two-dimensional flow on the grid [@arakawa1966]; a naive centred difference keeps neither and blows up over a long run. The choice is made in the solve, but what must be kept is decided here.

**Symmetries: what the model may not depend on.** The physics is the same if the domain is shifted, rotated or mirrored, up to what the boundaries and the Earth's rotation break. A model that respects a symmetry needs no data to learn it. Symmetries live on this level because they are laws of the system, but they are seen from two other sides too: the [architecture](#model-stack-architecture) keeps or breaks them through its grid and its domain, and the [process law](#model-stack-process-law) keeps them in a closure that is equivariant, one that rotates when the flow rotates.

(model-stack-conservation-three-ways-to-keep-a-constraint)=
## Three ways to keep a constraint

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

Three ways to keep a constraint, drawn generically. The curve is the set of states that obey it. A penalty trades the constraint against the fit, so it is kept only as well as its weight allows; a projection keeps it exactly after each step; a form that obeys it by construction, such as a velocity written from a streamfunction, never leaves it.
:::

**A penalty trades the law against the fit.** Add the constraint to the loss with a weight $\lambda$:

$$
\mathcal{L}(\vect{x}) = \ell(\vect{x}) + \lambda \Vert c_\text{eq}(\vect{x}) \Vert^2
$$

where $\ell$ is the misfit. The constraint is kept only as well as $\lambda$ allows, and a large $\lambda$ makes the problem stiff. It is the easiest to add to a learned model and the weakest guarantee.

**A projection keeps it exactly after each step.** Take a free step, then move to the nearest state that obeys the constraint. For a linear constraint $c_\text{eq}(\vect{x}) = \mat{A} \vect{x} - \vect{b}$, with $\mat{A} \in \mathbb{R}^{D_c \times D_x}$:

$$
\Pi(\vect{x}) = \vect{x} - \mat{A}^\top (\mat{A} \mat{A}^\top)^{-1} (\mat{A} \vect{x} - \vect{b})
$$

Incompressibility, $\nabla \cdot \vect{v} = 0$, is a linear constraint, so a pressure solve projects onto it exactly, at one elliptic solve per step. A nonlinear constraint has no such one-shot projection: one step of the formula on its linearisation leaves a residual, so the step is repeated (a Gauss–Newton projection, or a constrained solve) until the residual is below a tolerance that is checked.

**A form can keep it by construction.** Write the velocity from a streamfunction, $\vect{v} = (-\partial_y \psi, \partial_x \psi)$, and $\nabla \cdot \vect{v} = 0$ holds for any $\psi$; write a closure as a flux divergence and it conserves the total for any flux. Nothing is checked because nothing can break. The same idea gives Gaussian-process priors that only produce divergence-free fields: `kernellib` `DivergenceFree`, and `Helmholtz` for a curl-free plus a divergence-free part. For networks, {cite:t}`beucler2021constraints` compare a penalty with a constrained output layer and report that the layer keeps the law to within machine precision without losing accuracy.

**Inequalities are the anatomy's second constraint line.** A concentration cannot go negative, a fraction stays between zero and one, a viscosity is not below zero. These are constraints too, $c_\text{ineq}(\vect{x}) \le \vect{0}$ (positivity is $c_\text{ineq}(\vect{x}) = -\vect{x}$), written as their own line of the model anatomy beside the equalities $c_\text{eq}(\vect{x}) = \vect{0}$, and they are kept in the same three ways: a penalty, a clip after each step, or a form such as a softplus or a positive-definite flux limiter.

(model-stack-conservation-where-a-learned-model-sits)=
## Where a learned model sits

**This level is the structure axis of the design plane.** On the [process-law page](#model-stack-process-law), the design plane places a learned closure by how rich a map it can draw and how much is fixed before it sees data. Everything fixed by construction here moves a model down that axis: `LearnedViscosity` keeps the stress form and a viscosity that cannot go negative, so it cannot create energy; `NeuralTendency` keeps nothing, and can. The same choice faces every learned piece at every level, the emulator most of all.

(model-stack-conservation-the-front-what-each-law-bought)=
## The front: what each law bought

**Error against cost as processes are added, and drift against cost as laws are kept.** Adding a process costs a variable and an equation and pays when the process matters at the scale of the question. Keeping a law costs a projection or a more careful scheme and pays over long runs, where an unkept law drifts. The stack monitors that drift directly: `sesmax_experiment.monitor` `ConservationDriftMonitor` tracks the invariants of a run and can stop it, and `EnergyGrowthMonitor` flags jumps in energy between chunks.

(model-stack-conservation-failures-at-this-level)=
## Failures at this level

This level is **over-constrained** when a law it imposes is wrong at the model's scale: a balance that holds for the large scales imposed on a field that has small ones, a rigid lid that forbids the fast surface waves, a closed domain where mass leaves through the boundary.

It is **under-constrained** when a law that holds is left out: a learned model that creates mass, an emulator whose energy grows without bound, a process put in with nothing in the data to constrain it. The first kind fails slowly and the diagnostics catch it; the second can score well on short tests and fail on long ones.

(model-stack-conservation-the-running-examples)=
## The running examples

(model-stack-conservation-example-sea-surface-height)=
### Example: sea-surface height

*Potential vorticity in QG, the full balances in the primitive equations*

| Dial | f₁ QG | f_K PE | In the stack |
|---|---|---|---|
| processes | potential vorticity, advected by the flow it induces | momentum, mass, heat and salt, with an equation of state | `sesmax_core` `StratificationProfile` |
| constraints | PV inversion; SSH and velocity in geostrophic balance with $\psi$ | hydrostatic balance, incompressibility | `sesmax_core` `pv_inversion`; `sesmax_ocean.checks` `check_pv_inversion`; `gridax` `geostrophic_velocity` |
| invariants | energy and enstrophy, kept on the grid by the Arakawa Jacobian | energy and tracer content, up to the scheme | `gridax` `arakawa_jacobian`; `sesmax_ocean.eval` `kinetic_energy`, `total_enstrophy` |
| checked by | drift of energy and enstrophy over a run | the energy budget and its residual | `sesmax_experiment.monitor` `ConservationDriftMonitor`; `sesmax_ocean.qg` `spectral_energy_budget` |

*What the 1.5-layer QG model conserves, with no closure, no forcing and a deterministic transition*

$$
E = \frac{1}{2} \int_\Omega \left( \Vert \nabla \psi \Vert^2 + \frac{\psi^2}{L_d^2} \right) \mathrm{d}A, \text{ } Z = \frac{1}{2} \int_\Omega q^2 \mathrm{d}A, \text{ } \frac{\mathrm{d}E}{\mathrm{d}t} = \frac{\mathrm{d}Z}{\mathrm{d}t} = 0
$$

With $q = \nabla^2 \psi - \psi / L_d^2 + \beta y$ from the constraint line and $\psi$ constant on the walls, the Jacobian $J(\psi, q)$ moves energy $E$ and enstrophy $Z$ around but conserves both. Once the eddy closure, the wind and a spread in the transition are on, the two budgets have sources and sinks, and the closure's job on the process-law page can be stated as a budget: it should drain enstrophy at the grid scale without draining the energy the eddies feed back into the mean flow.

(model-stack-conservation-example-the-emission-rate-of-a-methane-plume)=
### Example: the emission rate of a methane plume

*Tracer mass, and a law the inversion can use directly*

| Dial | Gaussian plume and puffs | LES | In the stack |
|---|---|---|---|
| processes | methane mass only; the wind is given | + the momentum of the air | `plumax.operators` `GaussianPlume`, `EulerianDispersion` |
| constraints | a concentration that cannot be negative, kept by the closed form | incompressible air; positivity left to the advection scheme | — |
| invariants | the flux through every cross-section downwind equals $Q$ | total methane mass, up to the boundaries | `plumax.coupled` `column_mass_to_delta_vmr` for the column mass |

*Example: the budget of a steady plume*

Integrate the tracer equation over a cross-section of the plume at a distance $s_\text{down}$ downwind of the source, under four assumptions:

:::{prf:assumption} A1 · Steady
:label: asm-model-stack-conservation-1

$\partial_t c = 0$.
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

A1 removes the tendency, A3 makes the crosswind and vertical fluxes integrate to zero over the section, A4 leaves only the advective flux through it, and A2 takes $U$ out of the integral. What is left is that the flux through every cross-section is the emission rate:

$$
Q = \underbrace{\int_{-\infty}^{\infty} \int_0^\infty U c(s_\text{down}, s_\text{cross}, s_\text{alt}) \mathrm{d}s_\text{alt} \mathrm{d}s_\text{cross}}_{\text{A1, A3, A4}} = \underbrace{U \int_{-\infty}^{\infty} \Delta \Omega(s_\text{down}, s_\text{cross}) \mathrm{d}s_\text{cross}}_{\text{A2}}
$$

The column enhancement $\Delta \Omega = \int c \mathrm{d}s_\text{alt}$ is what a satellite measures, so this law gives $Q$ from the image and the wind alone, with no closure at all: the cross-sectional flux method, and the integrated mass enhancement method of {cite:t}`varon2018` is its cousin. It is this level doing inference on its own, and a check on any plume model, whose widths may be wrong but whose flux may not.

(model-stack-conservation-from-the-data-side)=
## From the data side

**The game reaches this level, and only half of it.** Giving each sample of jejjohnson's game several variables, as channels, is this level's question asked of the data: which variables are in. What the data never supply is the law itself. A joint density of SSH and currents knows they are correlated, not that geostrophy ties them; a learned transition that fits the data can still create mass. So the game, played alone, reaches the variables and has to borrow the laws from here.

(model-stack-conservation-where-this-page-meets-the-other-levels)=
## Where this page meets the other levels

**With the architecture.** The constraints are written for the continuous system; the architecture decides on which grid and with which staggering they are kept (`gridax` `ArakawaCGrid2D` places the variables so that the discrete divergence and the discrete Jacobian keep their identities).

**With the process law.** A closure written as a flux divergence inherits conservation; one written as a free tendency does not. That is the structure axis of the design plane.

**With the uncertainty.** A transition with spread breaks a conservation law unless it is built to keep it: an additive model error on a tracer, the simplest choice, creates and destroys mass at random. The [uncertainty page](#model-stack-uncertainty)'s model error should live in the same flux form, or be projected.

**With the solve and the emulator.** The solve keeps the invariants this level names, and is verified on them; the emulator that replaces it is scored on them, because an emulator that drifts in energy fails a long rollout however well it scores one step.
