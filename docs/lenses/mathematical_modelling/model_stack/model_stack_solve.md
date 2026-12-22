---
title: "The solve"
subtitle: "GeoStack · lens 3 · the model stack"
short_title: "The solve"
description: "The Execute tier of the model stack: four dials (time, space, draws, gradients), stability, convergence, invariant and adjoint tests, checkpointed gradients, and numerical error inside the transition."
label: "model-stack-solve"
date: "2026-12-20"
---

+++ {"part": "abstract"}

The four Spec levels write the model down; the solve runs it. It is the one level that is not a hypothesis about the system: a scheme is judged against the equations it claims to integrate, not against the world, and it is verified rather than assumed. This page says what the solve computes in the model anatomy, which dials it turns, how it is checked, and what it costs the inference stack that calls it.

+++

(model-stack-solve-where-it-sits)=
## Where it sits

Gupta's [hypothesis ladder](#lens-mathematical-modelling-ladder) ends with the solve and says it is not a hypothesis: verify it. It sits in the innermost loop of every inference, run once per iteration. This page opens it.

**In the joint, the solve evaluates the transition.** The [game of dependencies](#model-stack-data-first) writes the model as the joint $p(\vect{x}_{0:T}, \vect{y}_{1:T}, \gvect{\theta} \mid \vect{u}_{0:T})$, and the factor that needs a computer is the transition $p(\vect{x}_t \mid \vect{x}_{\lt t}, \vect{u}, \gvect{\theta}, \vect{w})$. The solve computes the one-step map it is built around, and draws from it when it has a spread. On the assumption ladder, it is where the continuous-time rung is paid for: the architecture chose the times the state is held at, and the scheme chooses the step $\Delta t$ that gets there, as fine as the stability limit below demands.

**In the model anatomy, it is the centre of the transition, and its error belongs there too.** The solve is the map that turns the drift, the constraints and the boundaries into a step. How far that map is from the exact solution of the anatomy is the one error that is not a modelling choice, and it has no line of its own: it folds into the transition, as a bias the convergence tests bound or, with a probabilistic solver, as part of the transition's spread.

*One step of the solve, and its error*

$$
\begin{aligned} \vect{x}_{t+1} &= \mathcal{M}_{\Delta t}(\vect{x}_t, \vect{u}_t; \gvect{\theta}, \vect{w}) && \text{one step} \\ \Vert \mathcal{M}_{\Delta t}^{n}(\vect{x}_0) - \vect{x}(n \Delta t) \Vert &= \mathcal{O}(\Delta t^{q}) && \text{its error, for a fixed } n \Delta t \end{aligned}
$$

Here $\mathcal{M}_{\Delta t}$ integrates the drift $f + p + S + \int K$ over one step while it keeps the constraints $c_\text{eq}$ and the boundary conditions $B$, $\mathcal{M}_{\Delta t}^{n}$ is $n$ steps of it, $\vect{x}(t)$ is the exact solution of the drift from the same start, and $q$ is the scheme's order. When the transition puts all its mass on the step, this is the whole model run. When it has a spread, the solve also draws from it.

*Example: the Euler–Maruyama step*

:::{prf:assumption} A1 · The SDE rung
:label: asm-model-stack-solve-1

The state follows $\mathrm{d}\vect{x} = F(\vect{x}) \mathrm{d}t + \mat{L}(\vect{x}) \mathrm{d}\vect{b}$, with $F$ the drift, $\mat{L}$ the noise rate and $\vect{b}$ a Brownian motion, so the increments of the noise are Gaussian.
:::

:::{prf:assumption} A2 · Additive noise
:label: asm-model-stack-solve-2

$\mat{L}$ does not depend on $\vect{x}$: $\mat{L}(\vect{x}) = \mat{L}_\text{c}$.
:::

:::{prf:assumption} A3 · The noise frozen over a step
:label: asm-model-stack-solve-3

Over one step of length $\Delta t$, the noise is taken at the start of the step, the first-order choice.
:::

$$
\begin{aligned} \vect{x}_{t+1} &= \mathcal{M}_{\Delta t}(\vect{x}_t) && \text{the solve} \\ &+ \underbrace{\mat{L}_\text{c}}_{\text{A2}} \underbrace{\Delta \vect{b}_t}_{\text{A3}} && \text{the noise} \\ \Delta \vect{b}_t &\sim \mathcal{N}(\vect{0}, \Delta t \mat{I}) && \text{its increments: A1} \end{aligned}
$$

The Gaussian increments are the SDE rung's assumption, not the solve's; A2 and A3 are the solve's. A state-dependent $\mat{L}$ does not break the scheme: evaluated at the start of each step, $\mat{L}(\vect{x}_t)$ still gives a convergent Itô scheme, of strong order one half. A correction term (Milstein) is needed only for a higher strong order, or for a Stratonovich SDE converted to Itô form.

(model-stack-solve-the-ladder-four-dials)=
## The ladder: four dials

:::{figure}
:label: fig-model-stack-solve-dials
:no-subfigures:

```{image} ../../../images/lens_model_stack/solve_dials-light.svg
:class: gs-only-light
:alt: The solve as four dials. Time: closed form, explicit, strong-stability-preserving or leapfrog, implicit or IMEX, adaptive. Space: none, finite difference, finite volume, spectral, semi-Lagrangian. Draws from the transition: none, one per step, an ensemble, a probabilistic solver. Gradients: none, an adjoint by hand, automatic differentiation, a checkpointed adjoint.
```

```{image} ../../../images/lens_model_stack/solve_dials-dark.svg
:class: gs-only-dark
:alt: The solve as four dials. Time: closed form, explicit, strong-stability-preserving or leapfrog, implicit or IMEX, adaptive. Space: none, finite difference, finite volume, spectral, semi-Lagrangian. Draws from the transition: none, one per step, an ensemble, a probabilistic solver. Gradients: none, an adjoint by hand, automatic differentiation, a checkpointed adjoint.
```

The solve as four dials, drawn generically. Unlike the Spec levels, none of these choices is a hypothesis about the system: each is judged by how close it comes to the exact solution of the model it integrates, and at what cost. The orange dial is the one the inference stack pays for: one adjoint run per gradient.
:::

**Time: how a step is taken.** From a closed form that needs no step at all, to an explicit scheme (forward Euler, Runge–Kutta), to schemes built to keep a property (strong-stability-preserving Runge–Kutta, leapfrog with a Robert–Asselin filter [@asselin1972]), to implicit or IMEX schemes that take stiff terms implicitly, to adaptive steps chosen by an error estimate. In the stack: `integrix.march` `run`, `RK3SSP`, `RK4Classic`, `LeapfrogRAFSolver`, `IMEX_SSP2`, and `imex_solver` with `imex_stepsize_controller`.

**Space: how a derivative is taken.** From none (a lumped or closed-form model), to finite differences, to finite volumes that keep a flux form and so the conservation level's budget, to spectral methods, to semi-Lagrangian advection that follows the flow back along its characteristics. In the stack: `gridax` `arakawa_jacobian`, `upwind_flux`, `gridax.schemes` `Upwind`, and `integrix.march` `SemiLagrangianSolver`.

**Draws: what the solve does with the transition's spread.** From none, for a deterministic model, to one draw per step, to an ensemble of runs that carries the spread in its members, to a probabilistic solver that treats the numerical error itself as a distribution (below).

**Gradients: back through the run.** From none, to an adjoint written by hand, to automatic differentiation through the scheme, to a checkpointed adjoint that stores a few states and recomputes the rest. This is the dial the inference stack pays for: every gradient step of 4D-Var or NUTS is one forward run and one adjoint run.

(model-stack-solve-stability-the-step-the-grid-allows)=
## Stability: the step the grid allows

**An explicit scheme can step only as far as information travels in one cell.** For advection at speed $\Vert \vect{v} \Vert$ on a grid of spacing $\Delta x$, the Courant–Friedrichs–Lewy condition bounds the step [@courant1928]:

$$
\Delta t \le C \frac{\Delta x}{\max \Vert \vect{v} \Vert}
$$

with $C$ a constant of order one that depends on the scheme. Diffusion is stricter, $\Delta t \le C' \Delta x^2 / \kappa$, which is why a fine grid with an explicit diffusion can need a tiny step, and why IMEX schemes take the diffusion implicitly. `integrix.march` `stable_step` returns the largest stable forward-Euler step for advection and diffusion together. This is the cost link the architecture page promised: halving $\Delta x$ halves $\Delta t$, so a 2-D run at twice the resolution costs about eight times as much.

(model-stack-solve-verified-and-recorded-as-verified)=
## Verified, and recorded as verified

:::{figure}
:label: fig-model-stack-convergence
:no-subfigures:

```{image} ../../../images/lens_model_stack/convergence-light.svg
:class: gs-only-light
:alt: A convergence test, drawn schematically on log axes: the error at a fixed time against the step. Three schemes fall along straight lines of slope one, two and four. At large steps every scheme blows up past the stability limit; at small steps the error flattens at the round-off floor.
```

```{image} ../../../images/lens_model_stack/convergence-dark.svg
:class: gs-only-dark
:alt: A convergence test, drawn schematically on log axes: the error at a fixed time against the step. Three schemes fall along straight lines of slope one, two and four. At large steps every scheme blows up past the stability limit; at small steps the error flattens at the round-off floor.
```

A convergence test, drawn schematically. Halve the step, measure the error at a fixed time against a reference, and the slope on log axes is the scheme's order. A scheme that does not reach its order, or a solve whose order changes when a closure is added, has a bug; this is what the Execute test means in practice.
:::

**A convergence test checks the scheme's order.** Halve the step, compare with a reference run or a known solution, and the error should fall by $2^q$. A scheme that does not reach its order has a bug, and so does a solve whose order drops when a closure or a boundary is added. A manufactured solution makes the test exact: choose $\vect{x}(t)$, compute the source it needs, add that source, and check that the solve returns the chosen solution.

**The invariants the conservation level names are checked here.** A run that should keep energy and enstrophy is monitored for drift; `sesmax_experiment.monitor` `ConservationDriftMonitor` does it and can stop the run (the [conservation page](#model-stack-conservation) has the budgets).

**The adjoint is checked against the forward model.** For a tangent-linear model $\mat{F}$ and its adjoint $\mat{F}^\top$, the dot-product test asks that $\langle \mat{F} \delta \vect{x}, \gvect{\lambda} \rangle = \langle \delta \vect{x}, \mat{F}^\top \gvect{\lambda} \rangle$ for random $\delta \vect{x}$ and $\gvect{\lambda}$, to round-off. A wrong adjoint gives a wrong gradient that every optimiser follows quietly. In the stack: `vardax` `assert_adjoint_calibrated`, a random-vector probe of the same kind.

**The knowledge base keeps the evidence.** A strategy's `checked` field names a test, in a repository at a fixed commit, that runs one implementation against another and agrees. That is the Execute test made concrete: a solve is not judged against the world, only against the equations it claims to integrate.

(model-stack-solve-gradients-and-their-memory)=
## Gradients and their memory

**Reverse mode needs the forward states, in reverse order.** Storing every state of a run of $T$ steps costs memory in proportion to $T$; storing none costs a recomputation of the run for every step back. Checkpointing sits between: store every $k$-th state and recompute the steps between them, which with the binomial schedule of {cite:t}`griewank2000` brings the memory to the order of $\log T$ states for a recomputation cost of the same order. In the stack: `integrix.adjoint` `Checkpointed`. `Truncated` cuts the gradient after the last $k$ steps, which is cheaper and biased: a choice about the gradient, and one the inference stack should know it made.

**Differentiate the scheme, or the equations.** Differentiating the discrete scheme gives the exact gradient of what was computed; discretising the continuous adjoint equations gives a gradient of what should have been computed, which can disagree with the forward run at a coarse step. Automatic differentiation is the first by construction, and it is what makes the 4D-Var of the inference stack cheap to write.

(model-stack-solve-numerical-error-as-a-distribution)=
## Numerical error as a distribution

**The solve's error can be a term of the transition.** A probabilistic solver returns not a point but a distribution over the solution, whose spread reflects the step and the scheme [@hennig2015]. `integrix.march` `ODEFilter` does it with a Gaussian filter under an integrated Wiener prior, one choice among several. Read through the model anatomy, the numerical error then joins the transition's spread, inside the uncertainty page's transition term rather than as a term of its own, and a coarse step is no longer silently over-confident. It is the solve's version of the uncertainty page's point: the error is a distribution, and a point is one choice of it.

(model-stack-solve-where-a-learned-solve-sits)=
## Where a learned solve sits

**A learned correction inside the scheme sorts three ways.** A correction added to each step of a solver and trained through it [@um2020solver; @kochkov2021] belongs here only while it repairs the scheme's own error, so that it vanishes as the step and the grid are refined. If it keeps the Spec and learns to track the fine solve of it, it is a hybrid emulator, on the [emulator page](#model-stack-emulator); if it makes a coarser grid track a finer one, it stands in for physics and is a closure, $H_\text{PP}$. The [membership tests](#membership-tests-learned-corrections) give the rule.

(model-stack-solve-the-front-error-against-cost)=
## The front: error against cost

**A work-precision diagram is this level's front.** Plot the error at a fixed time against the cost of the run, for each scheme and step. A higher-order scheme costs more per step and needs fewer steps; the front says which wins at the accuracy the question needs. Below the accuracy of the model itself, a more accurate solve buys nothing: a solve need only be accurate to well below the model error the uncertainty level admits.

(model-stack-solve-failures-at-this-level)=
## Failures at this level

**Too long a step, or a scheme that leaks.** Past the stability limit the run blows up, which is easy to see; below it but too coarse, the run is stable and wrong, which is not. Leapfrog without a filter grows a computational mode that alternates between steps; a scheme that does not keep the invariants drifts over a long run; an adjoint that does not match the forward run returns a gradient that looks fine and points the wrong way. Unlike the Spec levels, none of these is over- or under-constrained: each is a bug, and each has a test.

(model-stack-solve-the-running-examples)=
## The running examples

(model-stack-solve-example-sea-surface-height)=
### Example: sea-surface height

*QG on a C-grid, stepped and differentiated*

| Dial | One choice | Richer | In the stack |
|---|---|---|---|
| time | leapfrog with a Robert–Asselin filter | a third-order SSP Runge–Kutta | `integrix.march` `LeapfrogRAFSolver`, `RK3SSP` |
| space | the Arakawa Jacobian on a C-grid, with PV inversion as an elliptic solve each step | the same, with an upwind advection of PV | `gridax` `arakawa_jacobian`, `ArakawaCGrid2D`; `sesmax_core` `pv_inversion` |
| draws | none: strong constraint | an ensemble, for an ensemble smoother | `pipekit_cycle` `EnsembleDACycle` |
| gradients | automatic differentiation through the window | a checkpointed adjoint for long windows | `integrix.adjoint` `Checkpointed`; `vardax` `assert_adjoint_calibrated` |

The step is set by the fastest Rossby waves and the eddy velocities at 1/4°, and the elliptic solve for $\psi$ is the most expensive part of each step. Going to 1/12° multiplies the cost of a run by about 27 in two dimensions plus time, which is the solve's half of wall ② on the cost plane.

(model-stack-solve-example-a-methane-plume)=
### Example: a methane plume

*No solve, an ODE, then a PDE*

| Rung | What is solved | Scheme | In the stack |
|---|---|---|---|
| f₀ Gaussian plume | nothing: the steady solution is in closed form | — | `plumax.operators` `GaussianPlume` |
| f₁ puffs | an ODE for each puff's centre, carried by the wind; widths grow with travel time | an explicit step for each centre | `plumax.operators` `GaussianPuff` |
| f_K LES | the flow and the tracer on a 3-D grid; the stack's nearest is the advection–diffusion PDE with a prescribed wind | a scheme for advection and diffusion, its step bounded by the CFL limit | `plumax.operators` `EulerianDispersion`; the stable step from `integrix.march` `stable_step` |

The plume shows why the solve is a rung on the model axis: the closed form costs one evaluation, the puffs a short ODE run, the field a PDE run whose step the wind and the grid fix. The inference that sits around each one changes with it, which is the cost plane's other half.

(model-stack-solve-from-the-data-side)=
## From the data side

**In jejjohnson's game, the model solve is the forward draw through the factorisation.** Once the game has a dynamic column, running the model means stepping through $p(\vect{x}_t \mid \vect{x}_{t-1}, \gvect{\theta})$, one draw (or one deterministic step) at a time, from $\vect{x}_0$; an ensemble of such runs is the draws dial above. Conditioning those steps on the data, a filter or a smoother pass such as the Kalman filter, is the [inference solve](#inference-stack-solve), which calls this one.

(model-stack-solve-where-this-page-meets-the-other-levels)=
## Where this page meets the other levels

**With the architecture.** The step and the grid are chosen there; the stability limit and the cost of a run are paid here.

**With the conservation laws.** What must be kept is named there; whether the scheme keeps it is checked here.

**With the uncertainty.** The draws dial is how a transition with spread is sampled; a probabilistic solver adds the numerical error to that spread.

**With the inference stack.** Every iteration of the inference solve calls this solve once forward and, for a gradient method, once backward; the gradients dial is its price.

**With the [emulator](#model-stack-emulator).** The emulator is trained on runs of this solve and scored against it; the solve's own error is the floor below which the emulator cannot be judged.
