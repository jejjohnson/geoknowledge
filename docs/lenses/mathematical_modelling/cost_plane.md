---
title: "The cost plane"
subtitle: "GeoStack · lens 3 · the six-step cycle"
short_title: "The cost plane"
description: "The six-step cycle drawn as a plane of models against inference: each axis alone, the climb across two walls, then the moves that make a trusted method fast, with the six steps placed on it."
label: "cost-plane"
date: "2026-12-20"
---

+++ {"part": "abstract"}

The modelling cycle says which loop to run; the six-step cycle says how to make running it cheap. This page draws it as a plane: models down one axis, inference across the other. Climbing the model axis pushes a method across two walls, where exact inference breaks and where the runs become too slow; every way back to a fast method is a move on the plane, and each move is scored against the cell it left.

+++

(lens-mathematical-modelling-six)=
## From a line to a plane

The modelling cycle says which loop to run; the six-step cycle says how to make running it cheap. It used to be drawn as a line (simple model, inference, emulator, emulator inference, amortized), but two separate things change as the work goes on, the model and the inference, and they break at different moments. So we now draw it as a plane: each axis on its own first, then what happens when we climb the model axis, and last the whole plane with the ways to cut its cost. The six steps keep their numbers and their names; the [table below](#tbl-lens-mathematical-modelling-six) says where each sits on the plane. The plane is the cost side of the [three stacks](#three-stacks): its rows are choices on the model stack's Spec levels, its columns are the inference stack's [approximation](#inference-stack-approximation) and [solve](#inference-stack-solve), and its moves are the Replace tiers, the [emulator](#model-stack-emulator) and the [amortized posterior](#inference-stack-amortized).

Let $\gvect{\theta}$ be what is inferred (the state included), $f$ the forward model, $h$ the observation operator and $\gvect{\varepsilon}$ the observation error. The equation below is the [model anatomy](#model-stack-data-first-the-general-form-the-model-anatomy) reduced to two lines, a deterministic transition and an additive observation error, which every example on this page keeps.

$$
\vect{y} = h(f(\gvect{\theta})) + \gvect{\varepsilon}
$$

(lens-mathematical-modelling-six-model)=
## Axis one: the model

Each rung adds physics, so the model is more trusted and costs more to run. A rung is not a new project but a set of choices on the model stack's Spec levels; the [table after the two examples](#cost-plane-which-level-each-rung-revises) names the levels each step down revises. Off to the side sits the emulator $\hat{f}$: fitted once to runs of the complex model $f_K$, it is as cheap as the simple one, and only as good as its training. The two examples below write out each rung with its equations.

:::{figure}
:label: fig-lens-mathematical-modelling-model-axis
:no-subfigures:

```{image} ../../images/lens_mathematical_modelling/model_axis-light.svg
:class: gs-only-light
:alt: The model axis. A simple model, a richer one and a complex one, each with more processes and each costlier to run, from milliseconds to hours. Beside the complex model, an emulator fitted once to its runs, cheap again and scored against the model it copies.
```

```{image} ../../images/lens_mathematical_modelling/model_axis-dark.svg
:class: gs-only-dark
:alt: The model axis. A simple model, a richer one and a complex one, each with more processes and each costlier to run, from milliseconds to hours. Beside the complex model, an emulator fitted once to its runs, cheap again and scored against the model it copies.
```

The model axis. Green arrows add physics; the dashed arrow says the emulator is scored against the model it copies, on its inputs. Bar heights are illustrative orders of magnitude.
:::

Every rung of both examples follows the same template: the unknowns $\gvect{\theta}$, then the state (in closed form, or a solve of a right-hand side defined first), then the same observation equation.

(lens-mathematical-modelling-six-plume)=
### Example: a methane plume

The satellite measures the column enhancement at pixel $i$, at horizontal position $\vect{s}_i$ and overpass time $t_o$; the observation operator $h$ integrates the concentration $c$ over height.

$$
y_i = \int_0^\infty c(\vect{s}_i, s_\text{alt}, t_o) \mathrm{d}s_\text{alt} + \varepsilon_i
$$

Because $c$ is proportional to the emission rate $Q$, every rung reduces to the same form, $\vect{y} = Q \vect{g} + \gvect{\varepsilon}$, where $\vect{g}$ is the column a unit source would give. The rungs differ only in how $\vect{g}$ is computed and what it depends on.

**$f_0$ · Gaussian plume.** A steady wind of speed $u$ from direction $\varphi$, and a source at height $H$; coordinates $(s_\text{down}, s_\text{cross})$ are downwind and crosswind of the source, and $s_\text{alt}$ is height, rotated from the map by $\varphi$.

- *Unknowns.* $\gvect{\theta} = (Q, \varphi, a)$, with the crosswind spread $\sigma_\text{cross}(s_\text{down}) = a s_\text{down}^b$.
- *State.* Closed form, with the ground reflecting the plume back up:

$$
c(s_\text{down}, s_\text{cross}, s_\text{alt}) = \frac{Q}{2 \pi u \sigma_\text{cross} \sigma_\text{alt}} \exp\left(-\frac{s_\text{cross}^2}{2 \sigma_\text{cross}^2}\right) \left[ e^{-(s_\text{alt} - H)^2 / 2 \sigma_\text{alt}^2} + e^{-(s_\text{alt} + H)^2 / 2 \sigma_\text{alt}^2} \right]
$$

- *Observation.* The two vertical Gaussians integrate to $\sqrt{2 \pi} \sigma_\text{alt}$, so $H$ and $\sigma_\text{alt}$ drop out of the column. With $(s_{\text{down},i}, s_{\text{cross},i})$ the position of pixel $i$ in the wind frame:

$$
g_i(\varphi, a) = \frac{1}{\sqrt{2 \pi} u \sigma_\text{cross}(s_{\text{down},i})} \exp\left(-\frac{s_{\text{cross},i}^2}{2 \sigma_\text{cross}(s_{\text{down},i})^2}\right)
$$

$$
\vect{y} = Q \vect{g}(\varphi, a) + \gvect{\varepsilon}
$$

**$f_1$ · Gaussian puffs.** The wind $\vect{u}(\vect{s}, t)$ now varies in space and time (from a weather model), so there is no single direction. The source releases a puff at each time $t_k = k \Delta t$, which the wind carries and which grows with its age.

- *Unknowns.* $\gvect{\theta} = (Q, a)$, with the spread of puff $k$ at time $t$ equal to $\sigma_k(t) = a (t - t_k)^b$.
- *State.* Each puff centre moves with the wind, so the right-hand side is the wind itself; each centre is an ODE solve from the source, and the concentration is the sum of the puffs, released at the ground and reflected by it (the factor 2):

$$
F_\text{puff}(\vect{s}, t) = \vect{u}(\vect{s}, t)
$$

$$
\vect{s}_k(t) = \mathrm{ODESolve}(F_\text{puff}, \vect{s}_\text{src}, [t_k, t])
$$

$$
c(\vect{s}, z, t) = \sum_k \frac{2 Q \Delta t}{(2 \pi)^{3/2} \sigma_k^3} \exp\left(-\frac{\Vert \vect{s} - \vect{s}_k(t) \Vert^2 + z^2}{2 \sigma_k^2}\right)
$$

- *Observation.* Integrating over height turns each puff into a 2D Gaussian at the overpass time $t_o$:

$$
g_i(a) = \sum_k \frac{\Delta t}{2 \pi \sigma_k(t_o)^2} \exp\left(-\frac{\Vert \vect{s}_i - \vect{s}_k(t_o) \Vert^2}{2 \sigma_k(t_o)^2}\right)
$$

$$
\vect{y} = Q \vect{g}(a) + \gvect{\varepsilon}
$$

**$f_K$ · Large-eddy simulation.** The turbulence itself is resolved: the LES solves Navier–Stokes on a fine grid, driven by a large-scale forcing (mean wind, boundary-layer stability), and carries the tracer with it.

- *Unknowns.* $\gvect{\theta} = (Q, \gvect{\theta}_\text{met})$, with $\gvect{\theta}_\text{met}$ the forcing.
- *State.* The right-hand sides for the wind $\vect{u}$ and the concentration $c$, with $\gmat{\tau}_\text{sgs}$ and $\mat{K}_\text{sgs}$ the sub-grid stress and diffusivity, are stepped together on the grid:

$$
\begin{aligned} F_\vect{u}(\vect{u}) &= -(\vect{u} \cdot \nabla) \vect{u} && \text{advection} \\ &- \frac{1}{\rho_0} \nabla p && \text{pressure gradient} \\ &+ \nabla \cdot \gmat{\tau}_\text{sgs} && \text{sub-grid stress} \\ &+ \vect{F}(\gvect{\theta}_\text{met}) && \text{large-scale forcing} \end{aligned}
$$

$$
\begin{aligned} F_c(c, \vect{u}) &= -\vect{u} \cdot \nabla c && \text{advection} \\ &+ \nabla \cdot (\mat{K}_\text{sgs} \nabla c) && \text{sub-grid diffusion} \\ &+ Q \delta(\vect{s} - \vect{s}_\text{src}) && \text{source} \end{aligned}
$$

$$
(\vect{u}, c)_t = \mathrm{PDESolve}((F_\vect{u}, F_c), (\vect{u}, c)_0, [0, t])
$$

- *Observation.* The tracer equation is linear in $c$, so $c = Q c_1$, where $c_1$ is the run with a unit source; one $\vect{g}$ costs one LES run, hours on a GPU.

$$
g_i(\gvect{\theta}_\text{met}) = \int_0^\infty c_1(\vect{s}_i, z, t_o; \gvect{\theta}_\text{met}) dz
$$

$$
\vect{y} = Q \vect{g}(\gvect{\theta}_\text{met}) + \gvect{\varepsilon}
$$

**$\hat{f}$ · Emulator.** A GP or a CNN that returns the unit-source column directly, fitted once to LES runs over draws of the forcing.

- *Unknowns.* $\gvect{\theta} = (Q, \gvect{\theta}_\text{met})$, as for the LES.
- *State.* No solve: one pass of the network, whose weights $\gvect{\theta}_\text{emu}$ are fitted here with a squared loss, the Gaussian choice (the [emulator page](#model-stack-emulator) has the general form):

$$
\gvect{\theta}_\text{emu}^\star = \arg\min_{\gvect{\theta}_\text{emu}} \mathbb{E}_{\gvect{\theta}_\text{met}} \Vert \vect{g}(\gvect{\theta}_\text{met}) - \hat{\vect{g}}(\gvect{\theta}_\text{met}; \gvect{\theta}_\text{emu}) \Vert^2
$$

- *Observation.*

$$
\vect{y} = Q \hat{\vect{g}}(\gvect{\theta}_\text{met}; \gvect{\theta}_\text{emu}) + \gvect{\varepsilon}
$$

(lens-mathematical-modelling-six-ssh)=
### Example: sea-surface height

At time $t$ the altimeters sample the sea-surface height field $\eta(\vect{s}, t)$ along their tracks. Gridded, the field is the state $\vect{x}_t$, and the tracks are a linear operator $\mat{H}_t$.

$$
\vect{y}_t = \mat{H}_t \vect{x}_t + \gvect{\varepsilon}_t
$$

The rungs differ only in how $\vect{x}_t$ is produced from what we infer: a draw from a prior, or a model run forward from an initial state, written $\vect{x}_t = \mathcal{M}_t(\cdot)$.

**$f_0$ · Gaussian covariance (OI).** No dynamics: the SSH anomaly is a Gaussian random field over space and time, with length scales $\ell_s$ in space and $\ell_t$ in time.

- *Unknowns.* The maps themselves, $\gvect{\theta} = (\vect{x}_1, \dots, \vect{x}_T)$.
- *State.* No solve; the state is a draw from the prior.

$$
\vect{x}_{1:T} \sim \mathcal{N}(\vect{0}, \mat{K})
$$

$$
k(\Delta \vect{s}, \Delta t) = \sigma^2 \exp\left(-\frac{\Vert \Delta \vect{s} \Vert^2}{2 \ell_s^2} - \frac{\Delta t^2}{2 \ell_t^2}\right)
$$

- *Observation.* Linear in the unknowns.

$$
\vect{y}_t = \mat{H}_t \vect{x}_t + \gvect{\varepsilon}_t
$$

**$f_1$ · Quasi-geostrophic dynamics.** One and a half layers: potential vorticity $q$ is carried by the flow, with streamfunction $\psi$, deformation radius $L_d$ and the planetary vorticity gradient $\beta$ on a β-plane, $y$ the northward coordinate.

- *Unknowns.* The initial map, $\gvect{\theta} = \vect{x}_0$.
- *State.* The right-hand side advects $q$ with the flow, after an elliptic solve for $\psi$ over the whole domain; convert the map to potential vorticity, step it forward, and convert back:

$$
\psi(q) = (\nabla^2 - L_d^{-2})^{-1} (q - \beta y)
$$

$$
F_\text{QG}(q) = -J(\psi(q), q)
$$

$$
\vect{q}_0 = (\nabla^2 - L_d^{-2}) \frac{g}{f_0} \vect{x}_0 + \beta y
$$

$$
\vect{q}_t = \mathrm{PDESolve}(F_\text{QG}, \vect{q}_0, [0, t])
$$

$$
\vect{x}_t = \frac{f_0}{g} \psi(\vect{q}_t) = \mathcal{M}_t(\vect{x}_0)
$$

- *Observation.* The Jacobian $J$ makes $\mathcal{M}_t$, and so $\vect{y}$, nonlinear in $\vect{x}_0$.

$$
\vect{y}_t = \mat{H}_t \mathcal{M}_t(\vect{x}_0) + \gvect{\varepsilon}_t
$$

**$f_K$ · Primitive equations.** The full ocean model (NEMO, MITgcm): momentum, continuity, temperature, salinity and an equation of state.

- *Unknowns.* The full initial state, $\gvect{\theta} = \vect{x}_0 = (\vect{u}, T, S, \eta)_0$; the state now holds every variable, and $\mat{H}_t$ reads its sea-surface height.
- *State.* The right-hand side stacks one tendency per variable (momentum, for one); a basin run costs hours to days, and its adjoint as much again.

$$
\begin{aligned} F_\vect{u}(\vect{x}) &= -(\vect{u} \cdot \nabla) \vect{u} && \text{advection} \\ &- f \hat{\vect{z}} \times \vect{u} && \text{Coriolis} \\ &- \frac{1}{\rho_0} \nabla p && \text{pressure gradient} \\ &+ \vect{F} && \text{forcing} \end{aligned}
$$

$$
F_\text{PE}(\vect{x}) = (F_\vect{u}, F_T, F_S, F_\eta)(\vect{x})
$$

$$
\vect{x}_t = \mathrm{PDESolve}(F_\text{PE}, \vect{x}_0, [0, t])
$$

$$
\vect{x}_t = \mathcal{M}_t(\vect{x}_0)
$$

- *Observation.*

$$
\vect{y}_t = \mat{H}_t \mathcal{M}_t(\vect{x}_0) + \gvect{\varepsilon}_t
$$

**$\hat{f}$ · Emulator.** A network that steps the full state forward, fitted once to runs of the primitive equations, so a rollout replaces the solve. It keeps the whole state, since two states with the same SSH but different currents evolve differently.

- *Unknowns.* The full initial state, as for the primitive equations, $\gvect{\theta} = \vect{x}_0$.
- *State.*

$$
\vect{x}_{t+1} = \hat{f}(\vect{x}_t; \gvect{\theta}_\text{emu})
$$

$$
\vect{x}_t = \hat{f} \circ \dots \circ \hat{f}(\vect{x}_0) = \hat{\mathcal{M}}_t(\vect{x}_0)
$$

- *Observation.*

$$
\vect{y}_t = \mat{H}_t \hat{\mathcal{M}}_t(\vect{x}_0; \gvect{\theta}_\text{emu}) + \gvect{\varepsilon}_t
$$

(cost-plane-which-level-each-rung-revises)=
### Which level each rung revises

Each step down the model axis is one outer-loop move on the [hypothesis ladder](#lens-mathematical-modelling-ladder), and most touch more than one level. The emulator row is not a rung at all: it changes no hypothesis, it replaces the solve of $f_K$.

| Step | Methane plume | Sea-surface height |
|---|---|---|
| $f_0$ | steady flow ([$H_\text{SA}$](#model-stack-architecture)'s time dial at "steady"); dispersion widths from a stability class ([$H_\text{PP}$](#model-stack-process-law)) | no dynamics: nothing conserved, a field on a grid, and all the structure in a Gaussian covariance ([$H_\text{UN}$](#model-stack-uncertainty)) |
| $f_0 \to f_1$ | $H_\text{SA}$: steady to transient puffs, and the wind prescribed as a field $\vect{u}(\vect{s}, t)$ instead of one direction | [$H_\text{CL}$](#model-stack-conservation): potential vorticity is conserved; $H_\text{SA}$: one and a half layers; $H_\text{PP}$: drag and viscosity |
| $f_1 \to f_K$ | $H_\text{CL}$: momentum joins the tracer's mass; $H_\text{SA}$: a fine 3-D grid instead of puffs; $H_\text{PP}$: turbulence resolved, only a subgrid closure left | $H_\text{CL}$: momentum, continuity, heat and salt; $H_\text{SA}$: many levels, with temperature and salinity prognostic; $H_\text{PP}$: mixing and convection closures |
| $\hat{f}$ | Replace: an [emulator](#model-stack-emulator) of the LES's unit-source column | Replace: an emulator that steps the full state |

(lens-mathematical-modelling-six-inference)=
## Axis two: the inference

Given a model, there are four ways to get the posterior $p(\gvect{\theta} \mid \vect{y})$. Exact inference is cheap but only on offer when the model is linear and the errors Gaussian. Otherwise we approximate, either thoroughly (thousands of runs of $f$) or cheaply (tens of runs). Amortized inference, $q(\gvect{\theta} \mid \vect{y}; \gvect{\nu})$, pays a training cost once and then needs no run of $f$ at all per query. The point the line hid: the model decides which inference we are allowed to use, and that is where the two axes meet.

:::{figure}
:label: fig-lens-mathematical-modelling-inference-axis
:no-subfigures:

```{image} ../../images/lens_mathematical_modelling/inference_axis-light.svg
:class: gs-only-light
:alt: The inference axis. Exact inference, available only when the model is linear and Gaussian; thorough approximate inference, thousands of runs per query; cheap approximate inference, tens of runs; amortized inference, one pass and no runs per query after training once.
```

```{image} ../../images/lens_mathematical_modelling/inference_axis-dark.svg
:class: gs-only-dark
:alt: The inference axis. Exact inference, available only when the model is linear and Gaussian; thorough approximate inference, thousands of runs per query; cheap approximate inference, tens of runs; amortized inference, one pass and no runs per query after training once.
```

The inference axis. The red arrow ① is forced by the model (it stops being linear-Gaussian); the purple arrows are choices made to save time. Bars are the cost of one query once a model is fixed, illustrative.
:::

(lens-mathematical-modelling-six-climb)=
## Together: the climb and its two walls

Put the model on the vertical axis and the inference on the horizontal one. Climbing the model axis (the outer loop of the modelling cycle) pushes us across two walls. At ① the model goes nonlinear or non-Gaussian, so exact inference breaks and we move right. At ② one run, times the runs an inversion needs, becomes too slow for the archive. The cell just past ② is the **oracle**: the most trusted thing we can compute, on a handful of cases. We do not choose to cross the walls; the model pushes us across them. Wall ① is the inference stack's [approximation](#inference-stack-approximation) level giving up the exact posterior; wall ② is the [execute loop](#execute-loop-wall-is-this-loop): the inference solve runs the model solve once per iteration, so their costs multiply.

:::{figure}
:label: fig-lens-mathematical-modelling-climb
:no-subfigures:

```{image} ../../images/lens_mathematical_modelling/plane_climb-light.svg
:class: gs-only-light
:alt: The climb on the plane of models against inference. From the simple model with exact inference, down to a richer model still exact, across wall one into thorough approximate inference, then down across wall two to the complex model, the oracle. The rest of the plane is faded.
```

```{image} ../../images/lens_mathematical_modelling/plane_climb-dark.svg
:class: gs-only-dark
:alt: The climb on the plane of models against inference. From the simple model with exact inference, down to a richer model still exact, across wall one into thorough approximate inference, then down across wall two to the complex model, the oracle. The rest of the plane is faded.
```

The climb only; the faded parts come next. Rows are models, columns are how the posterior is computed, and the red dashed lines are the two walls.
:::

(lens-mathematical-modelling-six-plane)=
## Cutting the cost: three moves and a bypass

From the oracle, every way to go faster is a move away from it, and each is one of the four ways out of the [execute loop](#execute-loop-the-four-ways-out). Approximate the model (down: emulate $f$ and keep the inference), approximate the inference (right: keep $f$, cheapen $q$), or both (the diagonal). If the emulator is linear in the unknowns, with a Gaussian prior and Gaussian noise, the posterior is closed form again, so we cross wall ① backwards; a GP or a network that is nonlinear in the unknowns only makes approximate inference cheaper. Amortized inference skips the plane: trained once on simulations of $f_K$ or $\hat{f}$, it goes from $\vect{y}$ to a posterior, or straight to the prediction $\vect{z}$, in one pass.

:::{figure}
:label: fig-lens-mathematical-modelling-3
:no-subfigures:

```{image} ../../images/lens_mathematical_modelling/plane_full-light.svg
:class: gs-only-light
:alt: The full plane. From the oracle, emulate the model (down), cheapen the inference (right), or both (diagonal). An emulator linear in the unknowns returns to exact inference across wall one. Above the plane, amortized inference runs from the observations straight to the prediction in one pass, trained on simulations of the complex model or the emulator.
```

```{image} ../../images/lens_mathematical_modelling/plane_full-dark.svg
:class: gs-only-dark
:alt: The full plane. From the oracle, emulate the model (down), cheapen the inference (right), or both (diagonal). An emulator linear in the unknowns returns to exact inference across wall one. Above the plane, amortized inference runs from the observations straight to the prediction in one pass, trained on simulations of the complex model or the emulator.
```

The full plane. Green moves change the model, purple moves change the inference, red marks the two walls, and amber is the oracle that every cheaper cell and the bypass are scored against. Costs per query are illustrative orders of magnitude, not measured.
:::

Each learned or cheapened cell is scored against the cell that computes the same thing: the emulator against the simulator, on its inputs and Jacobians; every cheap inversion and the amortized map against the oracle, case by case, on the mean and on the spread. Moving away from the oracle, a query falls from hours to milliseconds, because training is paid once, up front.

:::{table} The six steps on the plane.
:label: tbl-lens-mathematical-modelling-six
| Step | On the plane | Trained on | Reference | Lives in | Mode in scientific ML |
|---|---|---|---|---|---|
| 1 · Simple model | the start cell, and the climb down the model axis to $f_K$ | nothing | — | `sesmax`, `plumax`, `radtrax` | — |
| 2 · Model-based inference | the oracle: $f_K$ with thorough approximate inference (exact only if the climb never crosses ①) | nothing | none: it is the **oracle** | `DACycle` with `filterax`, `vardax`, `pyrox` | estimation |
| 3 · Emulator | the move "emulate $f$", down to the $\hat{f}$ row | step-1 simulations | step 1, on inputs and Jacobians | `SimulationDataset`, `geonnax`, `ModelRegistry` | learning |
| 4 · Emulator-based inference | the $\hat{f}$ row: the same inference, a cheap one, or exact again | nothing new | step 2, case by case | `DACycle` with `NeuralForward` | estimation |
| 5 · Amortized inference | the bypass from $\vect{y}$ to a posterior or to $\vect{z}$ | step-1 simulations | step 2, and the truth | `pipekit-train` with `gauss_flows` or `pyrox`; `vardax` `AmortizedPosterior` | amortized |
| 6 · Improve | the scoring rule on every move: rerun, compare row by row, change one move | — | the cell it moved from | `pipekit-evaluate` `Benchmark`, `ReferenceRule`; lineage in `pipekit-experiment` | bilevel, when a step's parameters are learned through it |
| (new) · Cheapen the inference | the move right from the oracle: keep $f_K$, use a local or low-rank $q$ | nothing | step 2, case by case | `filterax` ensembles; `vardax` `IncrementalFourDVar`, `LaplaceCovariance`; `pyrox` `LaplaceInference` | estimation |
:::

Steps 3 and 4 may be skipped where the forward model is already cheap, as in plumax's Gaussian plume; step 2 may not.

**The usual faults.** An emulator scored against observations instead of the simulator; an amortized map trained on step 4's outputs, which distils that inversion and its errors; a learned step compared only with the step that taught it; only the mean compared, never the spread; a classical method that no longer runs, so nothing can be scored again.
