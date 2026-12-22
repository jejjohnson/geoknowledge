---
title: "Gupta's hypothesis ladder"
subtitle: "GeoStack · lens 3 · the model stack"
short_title: "Gupta's hypothesis ladder"
description: "Gupta's hypothesis ladder: build a model from what the system must obey, one hypothesis at a time, and revise it from the bottom up; each rung on its own, then the whole ladder, then where it meets the game of dependencies."
label: "model-stack-theory-first"
date: "2026-12-21"
---

+++ {"part": "abstract"}

Gupta's hypothesis ladder [@gupta2017horton] builds a model from the physics down: the conservation laws, the system architecture, the process law and the uncertainty, each a hypothesis that rules out trajectories the ones above it still allowed. Read the other way, it is the order a model is revised in: a misfit goes to the lowest rung that can explain it, and the loop climbs only when that rung cannot. This page is the theory-first route through the model stack, as the [game of dependencies](#model-stack-data-first) is the data-first one. It takes each rung on its own, then the whole ladder, then runs sea-surface height and a methane plume down it and back up, and ends where the ladder meets the game, at the joint. The joint, the assumption ladder and the model anatomy are on the [overview](#three-stacks).

+++

(three-stacks-gupta-s-hypothesis-ladder)=
## Where the ladder starts

**The ladder starts from what the system must obey, not from the data.** Before any observation is looked at, a modeller already knows things about the system: what it conserves, how it is carved into pieces, which processes move what between the pieces, and how sure any of that is. {cite:t}`gupta2017horton` writes a model as that stack of hypotheses, from the widest commitment to the narrowest: the [conservation laws](#model-stack-conservation) ($H_\text{CL}$), the [system architecture](#model-stack-architecture) ($H_\text{SA}$), the [process law](#model-stack-process-law) ($H_\text{PP}$) and the [uncertainty](#model-stack-uncertainty) ($H_\text{UN}$). Under them sit [the solve](#model-stack-solve), which runs them, and [the emulator](#model-stack-emulator), which replaces the solve. Together the four hypotheses are the model stack's Spec tier.

:::::::{figure}
:label: fig-model-stack-theory-first-ladder
:class: gs-figure
:no-subfigures:

::::::{grid} 1
:::::{div}
:class: gs-flow gs-flow-levels gs-mm-ladder

:::{div}
:class: gs-flow-title
Built top down · revised bottom up
:::

::::{div}
:class: gs-mm-rungs

:::{div}
:class: gs-step gs-step-physics
<span class="gs-name">Conservation laws</span>{span .gs-tags .gs-lvl}`$H_\text{CL}$`<span class="gs-q">what the system is, and what it keeps</span><span class="gs-q">rules out: trajectories that make or lose what is conserved</span>
:::

:::{div}
:class: gs-arrow
<span class="gs-arrow-label">each rung restricts the trajectories left</span>
:::

:::{div}
:class: gs-step gs-step-physics
<span class="gs-name">System architecture</span>{span .gs-tags .gs-lvl}`$H_\text{SA}$`<span class="gs-q">how space, time and the parameters are carved up</span><span class="gs-q">rules out: what the structure cannot hold</span>
:::

:::{div}
:class: gs-arrow
:::

:::{div}
:class: gs-step gs-step-describe
<span class="gs-name">Process law</span>{span .gs-tags .gs-lvl}`$H_\text{PP}$`<span class="gs-q">the equations the laws leave open, at the architecture's scale</span><span class="gs-q">rules out: unresolved fluxes of any other form</span>
:::

:::{div}
:class: gs-arrow
:::

:::{div}
:class: gs-step gs-step-fit
<span class="gs-name">Uncertainty</span>{span .gs-tags .gs-lvl}`$H_\text{UN}$`<span class="gs-q">what we know we do not know</span><span class="gs-q">keeps: the spread we cannot justify removing</span>
:::

:::{div}
:class: gs-arrow
:::

:::{div}
:class: gs-step gs-step-plain gs-step-dashed
<span class="gs-name">Solve</span><span class="gs-tags"><span class="gs-lvl">solve</span></span><span class="gs-q">turns what is left into a trajectory or an ensemble</span><span class="gs-q">verified against the equations, not the data</span>
:::

:::{div}
:class: gs-arrow
:::

:::{div}
:class: gs-step gs-step-fit
<span class="gs-name">Parameters and state</span>{span .gs-tags .gs-lvl}`$\gvect{\theta}, \vect{x}$`<span class="gs-q">the values, with every rung above fixed</span><span class="gs-q">the inner loop, and the first thing a misfit tries</span>
:::

<span class="gs-mm-loop"><span class="gs-mm-loop-lab">revise upward, one rung at a time</span></span>
::::
:::::
::::::

Gupta's hypothesis ladder, drawn conceptually. A model is built down it, the widest commitment first, each rung chosen given the ones above it; a misfit is revised up it, at the lowest rung that can explain it. The four hypotheses are the model stack's Spec tier; the solve is dashed because it is verified, not inferred. The [same ladder with the stack's libraries](#fig-lens-mathematical-modelling-4) is further down.
:::::::

**A hypothesis is information, and information is a restriction.** Each rung adds information by ruling out trajectories the rungs above it still allowed. A model with no hypothesis allows every trajectory and says nothing; a model with too many allows one trajectory and is almost surely wrong. The figure below draws the band of allowed trajectories narrowing down the ladder.

:::{figure}
:label: fig-model-stack-gupta-stack
:no-subfigures:

```{image} ../../../images/lens_model_stack/gupta_stack-light.svg
:class: gs-only-light
:alt: Gupta's stack of hypotheses: conservation laws, system architecture, process parameterization, uncertainty, then the solve. Each layer narrows the band of trajectories the model allows, and the solve turns what is left into one trajectory or an ensemble.
```

```{image} ../../../images/lens_model_stack/gupta_stack-dark.svg
:class: gs-only-dark
:alt: Gupta's stack of hypotheses: conservation laws, system architecture, process parameterization, uncertainty, then the solve. Each layer narrows the band of trajectories the model allows, and the solve turns what is left into one trajectory or an ensemble.
```

A model as a stack of hypotheses, after {cite:t}`gupta2017horton`. Each layer adds information by ruling out trajectories; uncertainty keeps the spread we cannot justify removing; the solve turns what is left into trajectories. Drawn qualitatively.
:::


**In the stack's letters, every hypothesis sits after the bar.** The game of dependencies writes a model as the joint of the states, the observations and the parameters given the forcing. Gupta's ladder says what that joint is conditioned on besides the forcing:

*The model under the four hypotheses, a guess at the true joint*

$$
p_\text{data}(\vect{x}_{0:T}, \vect{y}_{1:T} \mid \vect{u}_{0:T}) \approx \int p(\vect{x}_{0:T}, \vect{y}_{1:T}, \gvect{\theta} \mid \vect{u}_{0:T}, H_\text{CL}, H_\text{SA}, H_\text{PP}, H_\text{UN}) \mathrm{d}\gvect{\theta}
$$ (eq-model-stack-theory-first-joint)

Here $\vect{x}_{0:T}$ are the states, $\vect{y}_{1:T}$ the observations, $\gvect{\theta}$ every static parameter and $\vect{u}_{0:T}$ the forcing, as on the [overview](#model-stack-data-first-start-from-the-joint); $H_\text{CL}$, $H_\text{SA}$, $H_\text{PP}$ and $H_\text{UN}$ are the four hypotheses, each a choice rather than a variable. On the left is $p_\text{data}$, the joint the world actually draws states and observations from, which nobody knows; on the right is the model, the joint under the four hypotheses with its parameters integrated out. The truth has no $\gvect{\theta}$: parameters belong to the model, which is why they appear only on the right. Every rung is a bet on how to make the approximation good. Changing a rung changes the joint; the [outer loop](#outer-loop) treats the hypotheses as unknowns in their own right, and its [four inferences](#lens-mathematical-modelling-revise) move them one at a time from "assumed correct" to "inferred". The game fills in the factors of this joint; the ladder fills in what sits after its bar.

**A note on names.** Gupta calls the third rung the process parameterization, which is where the subscript of $H_\text{PP}$ comes from; the stack calls it the process law, because a parameterization suggests a choice of parameters and the rung is a choice of equation. The levels are not terms in an equation: each one is who decides some lines of the [model anatomy](#model-stack-data-first-the-general-form-the-model-anatomy), {eq}`eq-model-stack-anatomy`, and the rungs below say which.

(model-stack-theory-first-one-rung-at-a-time)=
## The ladder, one rung at a time

Each rung is worth reading on its own before the ladder is read as a whole. Every rung below answers one question, decides some lines of the model anatomy, rules out a kind of trajectory, and can fail in Gupta's two ways: **over-constrained**, a hypothesis stronger than the evidence (a narrow band that misses the data), and **under-constrained**, knowledge left out (a band so wide the data cannot narrow it). Each closes with the same two running examples, sea-surface height (SSH) and a methane plume, and the page that opens the level.

(model-stack-theory-first-conservation)=
### $H_\text{CL}$: what the system conserves

**The widest commitment.** The conservation laws say what the system is and what it keeps: mass only, then momentum and energy, then derived invariants such as potential vorticity. In the model anatomy they are the constraint line, $c_\text{eq}(\vect{x}) = \vect{0}$, and the inequalities, $c_\text{ineq}(\vect{x}) \le \vect{0}$, and they fix which equations the resolved dynamics $f$ comes from. They own no rung of the [assumption ladder](#model-stack-data-first-the-assumption-ladder); they narrow the family every other rung chooses from.

**What it rules out.** Every trajectory that creates or destroys what is conserved: a sea surface that gains volume with nothing flowing in, a plume whose integrated mass exceeds what the source emitted.

**How it fails.** Over-constrained when a law is imposed that the system does not keep at the model's scale (a closed budget for a basin that exchanges water through a strait). Under-constrained when a process that matters is left out, so the model has nothing to stop it drifting.

**On the running examples.** For SSH, conservation of potential vorticity, which is quasi-geostrophy (`BarotropicQG`, `BaroclinicQG`), or of momentum and mass, which is shallow water (`NonlinearShallowWater2D`). For the plume, conservation of tracer mass from a source: a steady plume, transient puffs or Eulerian transport (`GaussianPlume`, `GaussianPuff`, `EulerianDispersion`).

**Level page.** [The conservation laws: a zoom on $H_\text{CL}$](#model-stack-conservation).

(model-stack-theory-first-architecture)=
### $H_\text{SA}$: how the system is carved up

**What the state is.** Given the laws, the architecture says what $\vect{x} \in \mathbb{R}^{D_x}$ holds and how it is laid out: lumped, layers, a 2D or a 3D field; the resolution; the domain $\Omega$ and its boundary $\partial \Omega$; the times the state is held at; and how far the parameters may differ across the domain, from one value to a field. In the model anatomy it owns the domain of the boundary line, the layout of the parameters, the coupling between two states, and whether a memory term is needed at all (Mori–Zwanzig); on the assumption ladder it owns static parameters, the window or Markov choice and continuous time.

**What it rules out.** Every trajectory the grid cannot hold: an eddy smaller than two cells, a vertical shear in a model with one layer, a plume that changes in time in a steady model.

**How it fails.** Over-constrained when the structure is too simple for the process (one layer, so no baroclinic instability; a steady plume under a swinging wind). Under-constrained when the structure is finer than the forcing and the data can pin (a 3D field forced by a surface wind known only at 25 km).

**On the running examples.** For SSH, the resolution (eddy-permitting or eddy-resolving), how many layers (`StratificationProfile`), layers or modes (`ModalTransform`), a closed basin or open boundaries. For the plume, a point or an area source (`GaussianSource`, `SurfaceFluxSource`), one source or many, steady or in time, a prescribed wind or a coupled one.

**Level page.** [The architecture: a zoom on $H_\text{SA}$](#model-stack-architecture).

(model-stack-theory-first-process-law)=
### $H_\text{PP}$: the equations the physics leaves open

**The form of the drift where the laws are silent.** Given the laws and the architecture, some fluxes are still unwritten: what happens below the grid, how the surface reflects, how wide a plume spreads. The process law chooses their form. In the model anatomy it owns the closure $p(\vect{x}, \vect{x}_{\lt t}, \vect{u}; \gvect{\theta})$, the form of the memory kernel $K$ when the architecture says one is needed, where the forcing enters (in $S$, in $b(\vect{u})$ or in $p$), and how the parts of the drift combine. A drift written as a sum of parts is one convention it can choose, not the form.

**What it rules out.** Every trajectory whose unresolved fluxes do not follow the chosen form: a drag that is linear in the velocity rules out the quadratic response of a bottom boundary layer; Pasquill–Gifford widths rule out a plume that spreads faster than its stability class allows.

**How it fails.** Over-constrained when the form is too rigid for the process (a constant eddy viscosity for an ocean whose eddies backscatter energy). Under-constrained when the form is so flexible that the data at hand cannot pin it, which is where a learned closure fails if it is fitted on too little.

**On the running examples.** For SSH, bottom drag linear or quadratic (`LinearDrag2D`, `QuadraticDrag2D`), harmonic or biharmonic viscosity (`gridax` `diffuse`, `biharmonic`), or a learned eddy closure (`geonnax`). For the plume, the dispersion widths by Pasquill–Gifford or Briggs (`calculate_pg_dispersion`, `get_dispersion_params`), plume rise (`BriggsPlumeRise`), eddy diffusivity (`EddyDiffusivity`).

**Level page.** [The process law: a zoom on $H_\text{PP}$](#model-stack-process-law).

(model-stack-theory-first-uncertainty)=
### $H_\text{UN}$: what we know we do not know

**The narrowest commitment, and the one that keeps the spread.** The uncertainty rung says how much spread is left once the rungs above have ruled out what they can, and where it goes. In the model anatomy it owns every distribution: the transition's spread around the drift's solve (none, additive, state-dependent, a stochastic closure), the likelihood $p(\vect{y}_t \mid \vect{x}_t, \gvect{\theta})$, and the priors $p(\vect{x}_0)$ and $p(\gvect{\theta}, \vect{w})$. On the assumption ladder it owns the observation rung. None of these is Gaussian unless chosen to be.

**What it rules out, and what it keeps.** It is the only rung that can also add trajectories back: a model error lets the state leave the solve, a prior lets a parameter move. It rules out spread it has no reason for, and keeps the spread it cannot justify removing; [Gupta's maximum-entropy rule](#model-stack-uncertainty-the-maximum-entropy-rule) says how much to keep.

**How it fails.** Over-constrained when the model is trusted more than it deserves (a deterministic run, a strong constraint, an observation error too small). Under-constrained when the spread is so wide the data cannot narrow it (a boundary layer left free in a large-eddy simulation, so many flows fit one scene).

**On the running examples.** For SSH, the background and model error ($\gmat{\Sigma}_x$, $\gmat{\Sigma}_\eta$), the observation and representativeness error along the tracks ($\gmat{\Sigma}_\varepsilon$), ensembles in `filterax`. For the plume, the instrument noise (`NoiseModel`), the wind's error, turbulence as a stochastic process (`OUTurbulence`), and the priors on the emission rate (`LognormalMark`).

**Level page.** [The uncertainty: a zoom on $H_\text{UN}$](#model-stack-uncertainty).

(model-stack-theory-first-below-the-hypotheses)=
### Below the hypotheses: the solve, then the values

**The solve is not a rung.** It turns what the four hypotheses allow into one trajectory or an ensemble, and it is verified against the equations it claims to integrate, not inferred from data. A solve that leaks what $H_\text{CL}$ conserves, or a step too long for the fastest process, looks like a structural error, which is why it is checked before any rung above it is blamed. [The solve](#model-stack-solve) opens it; [the emulator](#model-stack-emulator), which replaces it, is a hypothesis again, scored against the solve.

**The values are the inner loop.** With every rung fixed, what is left is a search over the parameters $\gvect{\theta}$ and the state $\vect{x}$: the initial sea surface and the drag, or the emission rate $Q$ and a wind scaling. It is the easiest inference, a search over a vector space with gradients, and it is the first thing tried when a model misfits.


(lens-mathematical-modelling-ladder)=
## The whole ladder

**Built from the top down, revised from the bottom up.** Each rung is chosen given the ones above it, so a model is built in the ladder's order: the laws first, the uncertainty last. A misfit runs the other way. It is revised at the lowest rung that can explain it, starting from the values, and the loop climbs one rung only when the rung below cannot explain the misfit; that climb is the [outer loop](#outer-loop). Climbing costs more at every rung: the values are a search over numbers, the process law a search over equations, the architecture a search over structures that the wrong closures confound.

| Rung | Question | Decides in the model anatomy | Revised by | Over-constrained | Under-constrained |
|---|---|---|---|---|---|
| $H_\text{CL}$ | what is conserved | the constraints and inequalities; which equations $f$ comes from | rarely: Gupta's step (5) | a law the system does not keep at this scale | a process left out |
| $H_\text{SA}$ | how it is carved up | what $\vect{x}$ holds, the domain, the layout of $\gvect{\theta}$, coupling, whether memory is needed | [step 4](#lens-mathematical-modelling-revise-architecture) | too simple a structure | finer than the forcing can pin |
| $H_\text{PP}$ | which equations close it | the closure $p$, the form of $K$, where $\vect{u}$ enters | [step 3](#lens-mathematical-modelling-revise-process) | too rigid a form | too flexible for the data |
| $H_\text{UN}$ | how sure we are | the transition's spread, the likelihood, the priors | [step 1](#lens-mathematical-modelling-revise-data) for the data's errors; with each rung above for the rest | too sure | too vague |
| solve | how it is run | the scheme that integrates all of the above | verified, never revised by data | | |
| $\gvect{\theta}, \vect{x}$ | which values | the values inside every line | [step 2](#lens-mathematical-modelling-revise-values), the inner loop | | |

**Each rung revises one level of the model stack.** A revision at $H_\text{PP}$ is a change on the [process-law page](#model-stack-process-law)'s ladder of choices and nowhere else; a revision at $H_\text{SA}$ is a new carving or a new sharing on the [architecture page](#model-stack-architecture), and it usually forces the process law below it to be chosen again, because a closure is written at the architecture's scale. The uncertainty rung is revised with every rung above it: a new process law changes what is left unexplained, and so the spread around it. That coupling is why the [evaluation stack's attribution](#evaluation-stack-attribution) asks which level lost the information before the outer loop asks which to revise.

**The two failures are read from the model's spread against the data, in regression and in classification alike.** In regression, a good model's ensemble converges around the data; an over-constrained one is narrow and misses; an under-constrained one is so wide the data cannot narrow it. In classification the spread is how sure the classifier is of each class across the feature plane: a good classifier's boundary follows the classes and it grows unsure away from the data; an over-constrained one draws a boundary too rigid for the classes and is sure of it, so it misclassifies with confidence; an under-constrained one is sure only on the points it was given and unsure everywhere between them. The [diagnose step](#lens-mathematical-modelling-diagnose) tells them apart by how the posterior moved from the prior.

:::{figure}
:label: fig-model-stack-three-ensembles
:no-subfigures:

```{image} ../../../images/lens_model_stack/three_ensembles-light.svg
:class: gs-only-light
:alt: The two ways a model fails, in two rows. Regression: three ensembles against the same data; a good model converges around the data, an over-constrained one is narrow and misses it, an under-constrained one is so wide the data cannot narrow it. Classification: three classifiers on the same two moons, shaded by the probability of each class; a good one draws a boundary that follows the moons and grows unsure away from the data, an over-constrained one draws a straight boundary and is sure of it on both sides while misclassifying the tips of the moons, an under-constrained one is sure only right on the data points and unsure everywhere else, with a boundary that wanders.
```

```{image} ../../../images/lens_model_stack/three_ensembles-dark.svg
:class: gs-only-dark
:alt: The two ways a model fails, in two rows. Regression: three ensembles against the same data; a good model converges around the data, an over-constrained one is narrow and misses it, an under-constrained one is so wide the data cannot narrow it. Classification: three classifiers on the same two moons, shaded by the probability of each class; a good one draws a boundary that follows the moons and grows unsure away from the data, an over-constrained one draws a straight boundary and is sure of it on both sides while misclassifying the tips of the moons, an under-constrained one is sure only right on the data points and unsure everywhere else, with a boundary that wanders.
```

The two ways a rung fails, after {cite:t}`gupta2017horton`. Most real models are some of both. Top, regression: dots are observations, and the band is what the model allows after its hypotheses and their uncertainty. Bottom, classification on two moons: filled and open dots are the two classes in a plane of two features, the shading is the probability of each class (white is even odds), and the line is the decision boundary, where the two are equal. Both rows are fitted, not drawn: Gaussian-process regression and classification on synthetic data (a noisy curve, and a two-moons set), with a well-chosen kernel, a linear one and one with a far too short length scale, column by column; in the regression row the band is two predictive standard deviations.
:::

(model-stack-theory-first-the-ladder-in-the-libraries)=
### The ladder in the stack's libraries

**The conceptual ladder, with the stack's libraries on each rung.** The [ladder at the top of the page](#fig-model-stack-theory-first-ladder) says what each rung decides; this one says where GeoStack implements it, and the badges mark the outer-loop steps that revise a rung. The rungs are also where the other lenses meet: the top two are [numerical-methods](#lens-numerical-methods) chapters 8 to 10, the next two are parts I and II of [scientific ML](#lens-scientific-ml), and the solution procedure is numerical methods again. The figure puts the stack's libraries on each rung.

:::::::{figure}
:label: fig-lens-mathematical-modelling-4
:class: gs-figure
:no-subfigures:

::::::{grid} 1
:::::{div}
:class: gs-flow gs-flow-levels gs-mm-ladder

:::{div}
:class: gs-flow-title
Built top down · revised bottom up
:::

::::{div}
:class: gs-mm-rungs

:::{div}
:class: gs-step gs-step-physics
<span class="gs-name">Conservation laws</span>{span .gs-tags .gs-lvl}`$H_\text{CL}$`<span class="gs-q">control volume, what is conserved</span><span class="gs-libs">geophysix · gridax terms</span><span class="gs-libs">sesmax · radtrax · plumax models</span>
:::

:::{div}
:class: gs-arrow
<span class="gs-arrow-label">restricts trajectories</span>
:::

:::{div}
:class: gs-step gs-step-physics
<span class="gs-name">System architecture</span>{span .gs-tags .gs-lvl}`$H_\text{SA}$<span class="gs-badge gs-mm-flag">4</span>`<span class="gs-q">scale, dimension, structure, classes</span><span class="gs-libs">gridax grids · layers, modes</span><span class="gs-libs">source and stability classes</span>
:::

:::{div}
:class: gs-arrow
:::

:::{div}
:class: gs-step gs-step-describe
<span class="gs-name">Process forms</span>{span .gs-tags .gs-lvl}`$H_\text{PP}$<span class="gs-badge gs-mm-flag">3</span>`<span class="gs-q">closures at the architecture's scale</span><span class="gs-libs">drag, diffusivity, plume rise</span><span class="gs-libs">geonnax · pyrox-gp functions</span>
:::

:::{div}
:class: gs-arrow
:::

:::{div}
:class: gs-step gs-step-fit
<span class="gs-name">Uncertainty</span>{span .gs-tags .gs-lvl}`$H_\text{UN}$`<span class="gs-q">inputs, structure, the data's errors</span><span class="gs-libs">radtrax NoiseModel · priors</span><span class="gs-libs">filterax model error</span>
:::

:::{div}
:class: gs-arrow
:::

:::{div}
:class: gs-step gs-step-plain gs-step-dashed
<span class="gs-name">Solution procedure</span><span class="gs-tags"><span class="gs-lvl">solve</span></span><span class="gs-q">verify it; it is not a hypothesis</span><span class="gs-libs">integrix · NM ch. 20–24</span>
:::

:::{div}
:class: gs-arrow
:::

:::{div}
:class: gs-step gs-step-fit
<span class="gs-name">Parameters and state</span>{span .gs-tags .gs-lvl}`$\gvect{\theta}, \vect{x}$`<span class="gs-q">the inner loop</span><span class="gs-libs">filterax · vardax · argminax</span>
:::

<span class="gs-mm-loop"><span class="gs-mm-loop-lab">revise upward, one rung at a time</span></span>
::::
:::::
::::::

Each rung holds the ones above it fixed. Inference gets harder going up: parameters and state are a search over values, process forms a search over equations, architecture a search over structures that the wrong closures confound. The outer loop's [four inferences](#lens-mathematical-modelling-revise) write each search as an equation. The solution procedure is dashed because it is verified, not inferred; unverified numerics look like structural error.
:::::::

(lens-mathematical-modelling-each-rung-in-three-of-the-applications)=
### Each rung in three of the applications

| Rung | Ocean and DA | Remote sensing | Sources |
|---|---|---|---|
| **Conservation laws** $H_\text{CL}$ | which equations: barotropic or baroclinic QG, shallow water, plane or sphere (`BarotropicQG`, `BaroclinicQG`, `NonlinearShallowWater2D`, `SphericalSWM`) | absorption only (`BeerLambert`), or scattering, or emission; what the column conserves | a steady plume, transient puffs or Eulerian transport (`GaussianPlume`, `GaussianPuff`, `EulerianDispersion`); mass balance for the IME (`IMEEstimate`) |
| **Architecture** $H_\text{SA}$ | resolution, eddy-permitting or resolving; how many layers (`StratificationProfile`), layers or modes (`ModalTransform`); closed basin or open boundaries | the column's layers (`layers_from_levels`, `afgl_us_standard`); the band set and spectral sampling; the footprint; per pixel or per scene; surface classes | point or area source (`GaussianSource`, `SurfaceFluxSource`); one source or many; stack height; a prescribed wind (`to_prescribed_wind`) or a coupled one |
| **Process forms** $H_\text{PP}$ | bottom drag linear or quadratic (`LinearDrag2D`, `QuadraticDrag2D`); harmonic or biharmonic viscosity (`gridax` `diffuse`, `biharmonic`); forcing as a field or a reduced basis (`BasisForcing`); a learned closure (`geonnax`) | the surface, Lambertian or a Legendre series in wavenumber (`Lambertian`, `PolynomialAlbedo`); the band form (`BandInstrument`); the line shape in the cross-section tables | the dispersion widths σ by Pasquill–Gifford or Briggs (`calculate_pg_dispersion`, `get_dispersion_params`); plume rise (`BriggsPlumeRise`); eddy diffusivity (`EddyDiffusivity`) |
| **Uncertainty** $H_\text{UN}$ | background and model error ($\gmat{\Sigma}_x$, $\gmat{\Sigma}_\eta$), observation and representativeness error ($\gmat{\Sigma}_\varepsilon$); ensembles in `filterax` | instrument noise (`NoiseModel`: `DiagonalNoise`, `SNRNoise`); the matched filter's background covariance; structured noise is a gap ([applications](#app-application-stack) note 6) | the wind's error; turbulence as a stochastic process (`OUTurbulence`); emission and population priors (`LognormalMark`, `LognormalParetoMark`); detection probability (`LogLogisticPOD`) |
| **Solution** `solve` | steppers and the elliptic solve (`integrix.march`, `gridax.solvers`) | spectral quadrature through the response matrix (`response_matrix`); Jacobians by autodiff | Eulerian resolution against the analytic plume; quadrature over a population (`integrix.expect`) |
| **Parameters, state** $\gvect{\theta}, \vect{x}$ | the initial state; drag, viscosity and wind amplitude (`SeasonalWindForcing`) | the column enhancement; albedo coefficients; the spectral shift δ (`BandInstrument`) | the emission rate $Q$ in kg h⁻¹ (`infer_emission_rate`); the source location; a wind scaling |

(model-stack-theory-first-sea-surface-height)=
## Sea-surface height, down the ladder and back up

**Down: building the model.** The data are along-track SSH anomalies from altimetry; the goal is a daily map. The physicist starts from what the ocean must obey and adds one hypothesis at a time.

| Rung | Choice | What it rules out | In the model anatomy | In the stack |
|---|---|---|---|---|
| $H_\text{CL}$ | potential vorticity is conserved, away from forcing and dissipation: quasi-geostrophy | fast gravity waves, and any flow out of geostrophic balance | which equations $f$ comes from | `BarotropicQG` |
| $H_\text{SA}$ | one layer on a β-plane, at 1/12°, open boundaries | vertical shear, and eddies smaller than two cells | $\vect{x}$ the streamfunction on the grid; the boundary line on $\partial \Omega$ | `StratificationProfile`, `gridax` grids |
| $H_\text{PP}$ | biharmonic viscosity and quadratic bottom drag; the wind enters as a forcing field | any other form for the subgrid eddy flux and the drag | the closure $p$; $\vect{u}$ in $S$ | `biharmonic`, `QuadraticDrag2D`, `SeasonalWindForcing` |
| $H_\text{UN}$ | a Gaussian model error around each step; a Gaussian error along the tracks | spread the covariances do not allow | the transition's spread $\gmat{\Sigma}_\eta$; the likelihood with $\gmat{\Sigma}_\varepsilon$ | `filterax` model error |
| solve | a leapfrog step and an elliptic inversion | | the scheme $\mathcal{M}_{\Delta t}$ | `integrix.march`, `gridax.solvers` |
| $\gvect{\theta}, \vect{x}$ | the initial state, the viscosity and the wind's amplitude, by weak-constraint 4D-Var | | the values | `vardax` `WeakFourDVar` |

**Up: revising it.** Suppose the maps come out too smooth: between passes, the eddies lose energy faster than the next pass says they should, in every season. That is a systematic misfit, so it goes up the ladder one rung at a time.

1. **The data's errors.** Is the along-track error really independent? An altimeter's orbit error is correlated along a pass, so a diagonal $\gmat{\Sigma}_\varepsilon$ is over-constrained. A correlated error fixes the weight on each pass, not the loss of energy between them; the misfit stays.
2. **The values.** Lower the viscosity. The eddies live longer, but the small scales blow up before the large ones are right: no value of the parameter gives the right spectrum. The rung below cannot explain it.
3. **The process law.** Replace the biharmonic viscosity with a closure that can return energy to the large scales (a backscatter term, or a learned closure from `geonnax`). If the evidence for it is higher, the revision stops here.
4. **The architecture.** If no closure on one layer explains it, the structure is too simple: eddies in the open ocean draw their energy from baroclinic instability, which needs a vertical shear, which needs two layers. Moving to `BaroclinicQG` is an architecture revision, and it forces a new closure at the new scale, so step 3 is run again below it.

The conservation laws never move: QG stays QG. The [Navier–Stokes, nine ways](https://jejjohnson.github.io/geoknowledge/navier-stokes) page walks what moving them would mean.

(model-stack-theory-first-a-methane-plume)=
## A methane plume, down the ladder and back up

**Down: building the model.** The data are column enhancements in one satellite scene; the goal is the emission rate $Q$ of the facility. The physicist starts from tracer mass.

| Rung | Choice | What it rules out | In the model anatomy | In the stack |
|---|---|---|---|---|
| $H_\text{CL}$ | tracer mass is conserved, advected by a given wind and spread by turbulence | any plume that gains or loses mass downwind | which equations $f$ comes from | `GaussianPlume` |
| $H_\text{SA}$ | one point source at a known stack height, steady, a prescribed wind | a plume that changes in time, or comes from an area | the domain; the source as a point; no time | `GaussianSource`, `to_prescribed_wind` |
| $H_\text{PP}$ | Pasquill–Gifford widths from a stability class; Briggs plume rise | any other growth of the plume's width downwind | the closure, here the widths; $Q$ in the source $S$ | `calculate_pg_dispersion`, `BriggsPlumeRise` |
| $H_\text{UN}$ | the instrument noise per pixel; a lognormal prior on $Q$ | spread the noise model does not allow | the likelihood; the prior on $Q$ | `NoiseModel`, `LognormalMark` |
| solve | closed form | | the plume shape $\vect{g}$, with a likelihood centred on $Q \vect{g}$ | |
| $\gvect{\theta}, \vect{x}$ | the emission rate and a wind scaling | | the values | `infer_emission_rate` |

**Up: revising it.** Suppose the estimate of $Q$ for one facility changes from scene to scene far more than its noise allows, and the residuals show a plume that bends.

1. **The data's errors.** Is the noise per pixel independent? A bright surface leaves structure in the background that `SNRNoise` does not model. A structured noise model widens the estimate; it does not straighten the plume. (Structured noise is still a gap in the stack, [applications](#app-application-stack) note 6.)
2. **The values.** Refit $Q$ with the wind scaling free. A scaled wind changes how far the plume reaches, not which way it points; a bent plume pulls $Q$ with it.
3. **The process law.** Swap the widths for Briggs, or fit them. Wider or narrower, the plume is still straight.
4. **The architecture.** The steady plume is over-constrained: under a wind that swings within the hour, the plume is a train of puffs, each released into the wind at its time. Moving to `GaussianPuff` puts time back into the state, and the process law is chosen again below it, widths by travel time instead of by distance.

The conservation law holds throughout. A large-eddy simulation would revise it (the momentum of the air is solved for, not given), and it fails the other way: with the boundary layer unknown, many flows fit one scene.


(model-stack-theory-first-where-the-ladder-meets-the-game)=
## Where the ladder meets the game

**Both routes end at the same joint, and they fill different parts of it.** The game of dependencies starts from the data and adds factors to the joint; the ladder starts from the physics and decides what the joint is conditioned on, {eq}`eq-model-stack-theory-first-joint`. They meet on the [model anatomy](#model-stack-data-first-the-general-form-the-model-anatomy), {eq}`eq-model-stack-anatomy`: each line of it is reached by a move of the game and owned by a rung of the ladder. The [two routes figure](#fig-model-stack-two-routes) on the overview draws the meeting.

| Line of the model anatomy | The game's move that reaches it | The rung that owns it | What only the ladder brings |
|---|---|---|---|
| observation, a likelihood around a state | latent, {eq}`eq-model-stack-dependency-latent` | $H_\text{UN}$ | an observation operator $h$ from the instrument's physics |
| parameters and their prior | parametric and grouped, {eq}`eq-model-stack-pooling-partial` | $H_\text{UN}$; their layout, $H_\text{SA}$ | which parameters exist at all, and their units |
| what $\vect{x}$ carries | variables as channels | $H_\text{CL}$; which are prognostic, $H_\text{SA}$ | the laws that tie the variables together (geostrophy ties SSH to the currents) |
| the domain and one sample | the sample axis | $H_\text{SA}$ | a grid, a boundary and what crosses it |
| forcing, and where it enters | conditioned | the inputs; $H_\text{PP}$ where they enter | the form of the entry: a source, a boundary flux, a term in an operator |
| drift and transition | dynamic, $p(\vect{x}_t \mid \vect{x}_{\lt t}, \vect{u}_{\le t}, \gvect{\theta})$ | $H_\text{SA}$, $H_\text{PP}$, the solve | the form of $F$: conservation, a balance, an invariant |
| the transition's spread | strong or weak constraint | $H_\text{UN}$ | a reason for the spread (an unresolved process), not only its size |
| constraints and inequalities | none | $H_\text{CL}$ | all of it: no density of the data suggests a conservation law |

**What each route trusts on the way.** The ladder trusts the physics and arrives at a model whose every line has a reason, but it can arrive with a confident model of the wrong structure, and only a misfit sends it back up. The game trusts the data and adds a dependency only when the data show it, but it cannot invent a law the data do not reveal. The game's page reads [the same meeting from the data side](#model-stack-data-first-where-the-game-meets-the-ladder); on SSH they meet at weak-constraint 4D-Var, reached from the statistician's optimal interpolation by [adding dynamics](#model-stack-data-first-sea-surface-height-from-the-data-side) and from the physicist's QG by adding a model error.

**The meeting is where the outer loop works.** A rung revised from the top, a new closure, is checked against the data the game would have used; a dependency the game adds, a new group or a new input, is owned by a rung that has to make room for it. Where the physics is strong, the ladder gets there first and the game confirms it rung by rung; where it is weak (land extremes, a new tracer), the game gets there first and the rungs it lands on say what a later physics model has to replace.

(model-stack-theory-first-each-level-opens-into-a-page)=
## Each level opens into a page

Every level page has the same zoom: a ladder of choices, a learnable version, an error-against-cost front and Gupta's two failures, on the same two running examples. [The model stack](#model-stack) lays the levels side by side; the [conservation laws](#model-stack-conservation), the [architecture](#model-stack-architecture), the [process law](#model-stack-process-law) and the [uncertainty](#model-stack-uncertainty) open the four rungs, and [the solve](#model-stack-solve) and [the emulator](#model-stack-emulator) the two tiers below them.
