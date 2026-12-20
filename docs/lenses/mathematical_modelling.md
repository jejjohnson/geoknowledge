---
title: "Mathematical modelling"
subtitle: "GeoStack · lens 3 of 6 · 1 December 2026"
short_title: "3 · Mathematical modelling"
description: "The modelling cycle: two tracks meet at compare. A random misfit runs the inner loop, which re-estimates the state and the parameters. A systematic one runs the outer loop, which revises the model's hypotheses one rung at a time, or the observing system."
label: "lens-mathematical-modelling"
date: "2026-12-01"
---

+++ {"part": "abstract"}

The modelling cycle: two tracks meet at compare. A random misfit runs the inner loop, which re-estimates the state and the parameters. A systematic one runs the outer loop, which revises the model's hypotheses one rung at a time, or the observing system. Below it, the six-step cycle, drawn as a plane of models against inference, takes a model from simple to fast, and the hypothesis ladder, after Hoshin Gupta, says what the outer loop revises and how to tell which rung a misfit points at.

+++

:::{admonition} Taught in the courses
:class: seealso
The [mathematical modelling course](#course-modelling) teaches this lens on the Permian plume: the modelling cycle in [chapters 1](#course-modelling-ch1) and [7–9](#course-modelling-ch7), the hypothesis ladder in [chapter 9](#course-modelling-ch9), identifiability and sensitivity in [chapter 10](#course-modelling-ch10), twins, the oracle and validation designs in [chapters 11–13](#course-modelling-ch11), the six-step cycle in [chapters 14–17](#course-modelling-ch14) and three worked cycles in [chapters 18–20](#course-modelling-ch18). The physics courses' four-layer loop meets the ladder [below](#lens-mathematical-modelling-loop), and the free-energy reading is [scientific ML chapter 22](#course-scientific-ml-ch22).
:::

<div class="gs-legend" aria-label="Shelves">
<div><span class="gs-chip gs-describe"></span><span class="gs-k gs-describe">describe</span><span class="gs-who">mathax</span></div>
<div><span class="gs-chip gs-fit"></span><span class="gs-k gs-fit">fit</span><span class="gs-who">inferax, pyrox</span></div>
<div><span class="gs-chip gs-physics"></span><span class="gs-k gs-physics">physics</span><span class="gs-who">GeoNumerics</span></div>
<div><span class="gs-chip gs-data"></span><span class="gs-k gs-data">data</span><span class="gs-who">GeoStack (geotoolz)</span></div>
<div><span class="gs-chip gs-assemble"></span><span class="gs-k gs-assemble">assemble</span><span class="gs-who">GeoModels</span></div>
<div><span class="gs-chip gs-orch"></span><span class="gs-k gs-orch">orchestrate</span><span class="gs-who">pipekit</span></div>
<div><span class="gs-chip gs-chip-dash"></span><span class="gs-who">dashed, numbered: off the shelf the lens expects, or no library yet</span></div>
<div><span class="gs-badge gs-badge-d">D</span><span class="gs-who">handed to the data-engineering lens</span></div>
<div><span class="gs-badge gs-badge-p">P</span><span class="gs-who">has a probabilistic-numerics counterpart</span></div>
</div>

(fig-lens-mathematical-modelling-2)=
::::{div}
:class: gs-figure

<div style="overflow-x:auto">
<div class="gs-flow gs-flow-levels gs-railed gs-mm-cycle">
<div><div class="gs-step gs-step-plain"><span class="gs-name">Real-world system</span></div></div>
<div class="gs-split gs-split-arms"><span class="gs-split-l"></span><span class="gs-split-r"></span><span class="gs-arm-lab gs-arm-lab-l">modelling</span><span class="gs-arm-lab gs-arm-lab-r">observing</span><span class="gs-rail gs-rail-dash" style="right:-22px;top:12px;bottom:0"></span><span class="gs-stub gs-stub-dash gs-stub-hl" style="left:calc(75% + 4px);right:-22px;top:12px"></span></div>
<div class="gs-pair"><div class="gs-step gs-step-physics"><span class="gs-name">Equations</span><span class="gs-q">physical terms</span><span class="gs-libs">geophysix</span></div><div class="gs-step gs-step-data"><span class="gs-name">Measurements</span><span class="gs-tags"><span class="gs-badge gs-badge-d">D</span></span><span class="gs-q">read products</span><span class="gs-libs">geoproducts</span><span class="gs-libs">geocatalog</span></div><span class="gs-rail gs-rail-dash" style="right:-22px;top:0;bottom:0"></span></div>
<div class="gs-pair"><div class="gs-arrow"></div><div class="gs-arrow"></div><span class="gs-rail gs-rail-dash" style="right:-22px;top:0;bottom:0"></span></div>
<div class="gs-pair"><div class="gs-step gs-step-physics"><span class="gs-name">Discretised</span><span class="gs-q">operators</span><span class="gs-libs">gridax</span><span class="gs-libs">spectraldiffx</span></div><div class="gs-step gs-step-physics"><span class="gs-name">Retrievals</span><span class="gs-q">radiometry</span><span class="gs-libs">radiomax</span></div><span class="gs-rail gs-rail-dash" style="right:-22px;top:0;bottom:0"></span></div>
<div class="gs-pair"><div class="gs-arrow"></div><div class="gs-arrow"></div><span class="gs-rail gs-rail-dash" style="right:-22px;top:0;bottom:0"></span></div>
<div class="gs-pair"><div class="gs-step gs-step-assemble"><span class="gs-name">Model</span><span class="gs-q">predictions</span><span class="gs-libs">sesmax · radtrax</span><span class="gs-libs">plumax</span></div><div class="gs-step gs-step-data"><span class="gs-name">Regridded</span><span class="gs-tags"><span class="gs-badge gs-badge-d">D</span></span><span class="gs-q">observations</span><span class="gs-libs">geoops</span></div><span class="gs-rail" style="left:-22px;top:50%;bottom:0"></span><span class="gs-stub gs-stub-hr" style="left:-22px;right:100%;top:50%"></span><span class="gs-rail gs-rail-dash" style="right:-22px;top:0;bottom:0"></span><span class="gs-rail-lab" style="left:calc(100% + 27px)">outer loop: the ladder</span></div>
<div class="gs-join gs-join-arms"><span class="gs-join-head"></span><span class="gs-arm-lab gs-arm-lab-l">predictions</span><span class="gs-arm-lab gs-arm-lab-r">observations</span><span class="gs-rail" style="left:-22px;top:0;bottom:0"></span><span class="gs-rail gs-rail-dash" style="right:-22px;top:0;bottom:0"></span></div>
<div><div class="gs-step gs-step-orch"><span class="gs-name">Compare</span><span class="gs-tags"><span class="gs-badge gs-badge-d">D</span><span class="gs-badge gs-mm-flag">1</span></span><span class="gs-q">matchup, misfit, scores</span><span class="gs-libs">geocatalog.matchup</span><span class="gs-libs">pipekit-evaluate · diagnostix</span></div><span class="gs-rail" style="left:-22px;top:0;bottom:0"></span><span class="gs-rail gs-rail-dash" style="right:-22px;top:0;bottom:0"></span><span class="gs-rail-lab gs-rail-lab-up" style="right:calc(100% + 27px)">pipekit-cycle</span></div>
<div class="gs-split gs-split-arms"><span class="gs-split-l"></span><span class="gs-split-r"></span><span class="gs-arm-lab gs-arm-lab-l">random</span><span class="gs-arm-lab gs-arm-lab-r">systematic</span><span class="gs-rail" style="left:-22px;top:0;bottom:0"></span><span class="gs-rail gs-rail-dash" style="right:-22px;top:0;bottom:0"></span></div>
<div class="gs-pair"><div class="gs-step gs-step-fit"><span class="gs-name">Inner loop</span><span class="gs-q">state, parameters</span><span class="gs-libs">filterax · vardax</span><span class="gs-libs">pyrox-ssm</span><span class="gs-libs">argminax · pyrox</span></div><div class="gs-step gs-step-plain"><span class="gs-name">Outer loop</span><span class="gs-q">climb the ladder</span><span class="gs-libs">noise, closures,</span><span class="gs-libs">architecture, laws</span></div><span class="gs-rail" style="left:-22px;top:0;height:50%"></span><span class="gs-stub" style="left:-22px;right:100%;top:50%"></span><span class="gs-rail gs-rail-dash" style="right:-22px;top:0;height:50%"></span><span class="gs-stub gs-stub-dash" style="left:100%;right:-22px;top:50%"></span></div>
</div>
</div>

:::{div}
:class: gs-figcap
Data assimilation spans three repos (the model in pyrox-ssm, the algorithms in filterax and vardax, the loop in pipekit-cycle) because each piece sits on its own rung.
:::
::::

| Step | Libraries | Shelf |
|---|---|---|
| Equations | `geophysix` for the physical terms | physics |
| Discretised | `gridax`, `spectraldiffx` | physics |
| Model → predictions | `sesmax`, `radtrax`, `plumax` | assemble |
| Measurements | `geoproducts` reads them, `geocatalog` indexes them | data |
| Retrievals | `radiomax`: radiometry, spectral response, empirical retrievals | physics |
| Regridded → observations | `geoops` (reproject, resample) | data |
| Compare | `geocatalog.matchup` pairs predictions with observations in space and time; `pipekit-evaluate`, `diagnostix` score them | orchestrate ① |
| Inner loop | state: `filterax`, `vardax`, `pyrox-ssm`; parameters: `argminax`, `pyrox`; run by `pipekit-cycle` | fit |
| Outer loop | you climb the [hypothesis ladder](#lens-mathematical-modelling-ladder): the uncertainty, the process forms, the architecture or the conservation laws, or the observing system; no library compares structures yet ④ | people |

(lens-mathematical-modelling-modelling)=
### Where it doesn't fit

- **[1]** **Evaluation is split.** Compare uses both pipekit-evaluate and diagnostix; see [note 3 on the scientific-ML page](#lens-scientific-ml).
- **[?]** **One placement is my reading.** geoops as the regridding step on the observing track. The matchup under compare is confirmed: it is `geocatalog.matchup`, in the [data-engineering lens](#lens-data-engineering).

(lens-mathematical-modelling-six)=
### The six-step cycle: from a simple model to a fast one

The modelling cycle says which loop to run; the six-step cycle says how to make running it cheap. It used to be drawn as a line (simple model, inference, emulator, emulator inference, amortized), but two separate things change as the work goes on, the model and the inference, and they break at different moments. So we now draw it as a plane: each axis on its own first, then what happens when we climb the model axis, and last the whole plane with the ways to cut its cost. The six steps keep their numbers and their names; the [table below](#tbl-lens-mathematical-modelling-six) says where each sits on the plane.

Let $\gvect{\theta}$ be what is inferred (the state included), $f$ the forward model, $h$ the observation operator and $\gvect{\varepsilon}$ the observation error. The equation below is the [model anatomy](#model-stack-data-first-the-general-form-the-model-anatomy) reduced to two lines, a deterministic transition and an additive observation error, which every example on this page keeps.

$$
\vect{y} = h(f(\gvect{\theta})) + \gvect{\varepsilon}
$$

(lens-mathematical-modelling-six-model)=
#### Axis one: the model

Each rung adds physics, so the model is more trusted and costs more to run. Off to the side sits the emulator $\hat{f}$: fitted once to runs of the complex model $f_K$, it is as cheap as the simple one, and only as good as its training. The two examples below write out each rung with its equations.

(fig-lens-mathematical-modelling-model-axis)=
::::{div}
:class: gs-figure

:::{div}
:class: gs-scroll

```{image} ../images/lens_mathematical_modelling/model_axis-light.svg
:class: gs-only-light
:alt: The model axis. A simple model, a richer one and a complex one, each with more processes and each costlier to run, from milliseconds to hours. Beside the complex model, an emulator fitted once to its runs, cheap again and scored against the model it copies.
```

```{image} ../images/lens_mathematical_modelling/model_axis-dark.svg
:class: gs-only-dark
:alt: The model axis. A simple model, a richer one and a complex one, each with more processes and each costlier to run, from milliseconds to hours. Beside the complex model, an emulator fitted once to its runs, cheap again and scored against the model it copies.
```
:::

:::{div}
:class: gs-figcap
The model axis. Green arrows add physics; the dashed arrow says the emulator is scored against the model it copies, on its inputs. Bar heights are illustrative orders of magnitude.
:::
::::

Every rung of both examples follows the same template: the unknowns $\gvect{\theta}$, then the state (in closed form, or a solve of a right-hand side defined first), then the same observation equation.

(lens-mathematical-modelling-six-plume)=
##### Example: a methane plume

The satellite measures the column enhancement at pixel $i$, at horizontal position $\vect{s}_i$ and overpass time $t_o$; the observation operator $h$ integrates the concentration $c$ over height.

$$
y_i = \int_0^\infty c(\vect{s}_i, z, t_o) dz + \varepsilon_i
$$

Because $c$ is proportional to the emission rate $Q$, every rung reduces to the same form, $\vect{y} = Q \vect{g} + \gvect{\varepsilon}$, where $\vect{g}$ is the column a unit source would give. The rungs differ only in how $\vect{g}$ is computed and what it depends on.

**$f_0$ · Gaussian plume.** A steady wind of speed $u$ from direction $\varphi$, and a source at height $H$; coordinates $(\xi, \zeta)$ are downwind and crosswind of the source, rotated from the map by $\varphi$.

- *Unknowns.* $\gvect{\theta} = (Q, \varphi, a)$, with the crosswind spread $\sigma_\zeta(\xi) = a \xi^b$.
- *State.* Closed form, with the ground reflecting the plume back up:

$$
c(\xi, \zeta, z) = \frac{Q}{2 \pi u \sigma_\zeta \sigma_z} \exp\left(-\frac{\zeta^2}{2 \sigma_\zeta^2}\right) \left[ e^{-(z - H)^2 / 2 \sigma_z^2} + e^{-(z + H)^2 / 2 \sigma_z^2} \right]
$$

- *Observation.* The two vertical Gaussians integrate to $\sqrt{2 \pi} \sigma_z$, so $H$ and $\sigma_z$ drop out of the column. With $(\xi_i, \zeta_i)$ the position of pixel $i$ in the wind frame:

$$
g_i(\varphi, a) = \frac{1}{\sqrt{2 \pi} u \sigma_\zeta(\xi_i)} \exp\left(-\frac{\zeta_i^2}{2 \sigma_\zeta(\xi_i)^2}\right)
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
F_\vect{u}(\vect{u}) = -(\vect{u} \cdot \nabla) \vect{u} - \frac{1}{\rho_0} \nabla p + \nabla \cdot \gmat{\tau}_\text{sgs} + \vect{F}(\gvect{\theta}_\text{met})
$$

$$
F_c(c, \vect{u}) = -\vect{u} \cdot \nabla c + \nabla \cdot (\mat{K}_\text{sgs} \nabla c) + Q \delta(\vect{r} - \vect{r}_\text{src})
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
##### Example: sea-surface height

At time $t$ the altimeters sample the sea-surface height map $\gvect{\eta}_t$ along their tracks, a linear operator $\mat{H}_t$.

$$
\vect{y}_t = \mat{H}_t \gvect{\eta}_t + \gvect{\varepsilon}_t
$$

The rungs differ only in how $\gvect{\eta}_t$ is produced from what we infer: a draw from a prior, or a model run forward from an initial state, written $\gvect{\eta}_t = \mathcal{M}_t(\cdot)$.

**$f_0$ · Gaussian covariance (OI).** No dynamics: the SSH anomaly is a Gaussian random field over space and time, with length scale $L$ and time scale $T$.

- *Unknowns.* The maps themselves, $\gvect{\theta} = (\gvect{\eta}_1, \dots, \gvect{\eta}_T)$.
- *State.* No solve; the state is a draw from the prior.

$$
\gvect{\eta} \sim \mathcal{N}(\vect{0}, \mat{K})
$$

$$
k(\Delta \vect{s}, \Delta t) = \sigma^2 \exp\left(-\frac{\Vert \Delta \vect{s} \Vert^2}{2 L^2} - \frac{\Delta t^2}{2 T^2}\right)
$$

- *Observation.* Linear in the unknowns.

$$
\vect{y}_t = \mat{H}_t \gvect{\eta}_t + \gvect{\varepsilon}_t
$$

**$f_1$ · Quasi-geostrophic dynamics.** One and a half layers: potential vorticity $q$ is carried by the flow, with streamfunction $\psi$, deformation radius $L_d$ and the planetary vorticity gradient $\beta$ on a β-plane, $y$ the northward coordinate.

- *Unknowns.* The initial map, $\gvect{\theta} = \gvect{\eta}_0$.
- *State.* The right-hand side advects $q$ with the flow, after an elliptic solve for $\psi$ over the whole domain; convert the map to potential vorticity, step it forward, and convert back:

$$
\psi(q) = (\nabla^2 - L_d^{-2})^{-1} (q - \beta y)
$$

$$
F_\text{QG}(q) = -J(\psi(q), q)
$$

$$
\vect{q}_0 = (\nabla^2 - L_d^{-2}) \frac{g}{f_0} \gvect{\eta}_0 + \beta y
$$

$$
\vect{q}_t = \mathrm{PDESolve}(F_\text{QG}, \vect{q}_0, [0, t])
$$

$$
\gvect{\eta}_t = \frac{f_0}{g} \psi(\vect{q}_t) = \mathcal{M}_t(\gvect{\eta}_0)
$$

- *Observation.* The Jacobian $J$ makes $\mathcal{M}_t$, and so $\vect{y}$, nonlinear in $\gvect{\eta}_0$.

$$
\vect{y}_t = \mat{H}_t \mathcal{M}_t(\gvect{\eta}_0) + \gvect{\varepsilon}_t
$$

**$f_K$ · Primitive equations.** The full ocean model (NEMO, MITgcm): momentum, continuity, temperature, salinity and an equation of state.

- *Unknowns.* The full initial state, $\gvect{\theta} = \vect{x}_0 = (\vect{u}, T, S, \gvect{\eta})_0$.
- *State.* The right-hand side stacks one tendency per variable (momentum, for one); a basin run costs hours to days, and its adjoint as much again.

$$
F_\vect{u}(\vect{x}) = -(\vect{u} \cdot \nabla) \vect{u} - f \hat{\vect{z}} \times \vect{u} - \frac{1}{\rho_0} \nabla p + \vect{F}
$$

$$
F_\text{PE}(\vect{x}) = (F_\vect{u}, F_T, F_S, F_\eta)(\vect{x})
$$

$$
\vect{x}_t = \mathrm{PDESolve}(F_\text{PE}, \vect{x}_0, [0, t])
$$

$$
\gvect{\eta}_t = \mat{P}_\eta \vect{x}_t = \mathcal{M}_t(\vect{x}_0)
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
\gvect{\eta}_t = \mat{P}_\eta \hat{f} \circ \dots \circ \hat{f}(\vect{x}_0) = \hat{\mathcal{M}}_t(\vect{x}_0)
$$

- *Observation.*

$$
\vect{y}_t = \mat{H}_t \hat{\mathcal{M}}_t(\vect{x}_0; \gvect{\theta}_\text{emu}) + \gvect{\varepsilon}_t
$$

(lens-mathematical-modelling-six-inference)=
#### Axis two: the inference

Given a model, there are four ways to get the posterior $p(\gvect{\theta} \mid \vect{y})$. Exact inference is cheap but only on offer when the model is linear and the errors Gaussian. Otherwise we approximate, either thoroughly (thousands of runs of $f$) or cheaply (tens of runs). Amortized inference, $q(\gvect{\theta} \mid \vect{y}; \gvect{\nu})$, pays a training cost once and then needs no run of $f$ at all per query. The point the line hid: the model decides which inference we are allowed to use, and that is where the two axes meet.

(fig-lens-mathematical-modelling-inference-axis)=
::::{div}
:class: gs-figure

:::{div}
:class: gs-scroll

```{image} ../images/lens_mathematical_modelling/inference_axis-light.svg
:class: gs-only-light
:alt: The inference axis. Exact inference, available only when the model is linear and Gaussian; thorough approximate inference, thousands of runs per query; cheap approximate inference, tens of runs; amortized inference, one pass and no runs per query after training once.
```

```{image} ../images/lens_mathematical_modelling/inference_axis-dark.svg
:class: gs-only-dark
:alt: The inference axis. Exact inference, available only when the model is linear and Gaussian; thorough approximate inference, thousands of runs per query; cheap approximate inference, tens of runs; amortized inference, one pass and no runs per query after training once.
```
:::

:::{div}
:class: gs-figcap
The inference axis. The red arrow ① is forced by the model (it stops being linear-Gaussian); the purple arrows are choices made to save time. Bars are the cost of one query once a model is fixed, illustrative.
:::
::::

(lens-mathematical-modelling-six-climb)=
#### Together: the climb and its two walls

Put the model on the vertical axis and the inference on the horizontal one. Climbing the model axis (the outer loop of the modelling cycle) pushes us across two walls. At ① the model goes nonlinear or non-Gaussian, so exact inference breaks and we move right. At ② one run, times the runs an inversion needs, becomes too slow for the archive. The cell just past ② is the **oracle**: the most trusted thing we can compute, on a handful of cases. We do not choose to cross the walls; the model pushes us across them.

(fig-lens-mathematical-modelling-climb)=
::::{div}
:class: gs-figure

:::{div}
:class: gs-scroll

```{image} ../images/lens_mathematical_modelling/plane_climb-light.svg
:class: gs-only-light
:alt: The climb on the plane of models against inference. From the simple model with exact inference, down to a richer model still exact, across wall one into thorough approximate inference, then down across wall two to the complex model, the oracle. The rest of the plane is faded.
```

```{image} ../images/lens_mathematical_modelling/plane_climb-dark.svg
:class: gs-only-dark
:alt: The climb on the plane of models against inference. From the simple model with exact inference, down to a richer model still exact, across wall one into thorough approximate inference, then down across wall two to the complex model, the oracle. The rest of the plane is faded.
```
:::

:::{div}
:class: gs-figcap
The climb only; the faded parts come next. Rows are models, columns are how the posterior is computed, and the red dashed lines are the two walls.
:::
::::

(lens-mathematical-modelling-six-plane)=
#### Cutting the cost: three moves and a bypass

From the oracle, every way to go faster is a move away from it. Approximate the model (down: emulate $f$ and keep the inference), approximate the inference (right: keep $f$, cheapen $q$), or both (the diagonal). If the emulator is linear in the unknowns, with a Gaussian prior and Gaussian noise, the posterior is closed form again, so we cross wall ① backwards; a GP or a network that is nonlinear in the unknowns only makes approximate inference cheaper. Amortized inference skips the plane: trained once on simulations of $f_K$ or $\hat{f}$, it goes from $\vect{y}$ to a posterior, or straight to the prediction $\vect{z}$, in one pass.

(fig-lens-mathematical-modelling-3)=
::::{div}
:class: gs-figure

:::{div}
:class: gs-scroll

```{image} ../images/lens_mathematical_modelling/plane_full-light.svg
:class: gs-only-light
:alt: The full plane. From the oracle, emulate the model (down), cheapen the inference (right), or both (diagonal). An emulator linear in the unknowns returns to exact inference across wall one. Above the plane, amortized inference runs from the observations straight to the prediction in one pass, trained on simulations of the complex model or the emulator.
```

```{image} ../images/lens_mathematical_modelling/plane_full-dark.svg
:class: gs-only-dark
:alt: The full plane. From the oracle, emulate the model (down), cheapen the inference (right), or both (diagonal). An emulator linear in the unknowns returns to exact inference across wall one. Above the plane, amortized inference runs from the observations straight to the prediction in one pass, trained on simulations of the complex model or the emulator.
```
:::

:::{div}
:class: gs-figcap
The full plane. Green moves change the model, purple moves change the inference, red marks the two walls, and amber is the oracle that every cheaper cell and the bypass are scored against. Costs per query are illustrative orders of magnitude, not measured.
:::
::::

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

(lens-mathematical-modelling-ladder)=
## The hypothesis ladder: what the outer loop revises

After Hoshin Gupta's 2017 Horton Lecture. A model is not one hypothesis but a stack of them, each adding information by restricting the trajectories the model can make: the conservation laws, the system architecture, the process forms, and the uncertainty. They are built from the top down, and a misfit is revised from the bottom up: change the lowest rung that can explain it, and climb only when it cannot. The rungs are where the other lenses meet: the top two are [numerical-methods](#lens-numerical-methods) chapters 8 to 10, the next two are parts I and II of [scientific ML](#lens-scientific-ml), and the solution procedure is numerical methods again.

The [model stack](#model-stack) opens every rung into a page of its own, each with a ladder of choices, a learnable version, a front of error against cost and two ways to fail, on sea-surface height and a methane plume: the [conservation laws](#model-stack-conservation), the [system architecture](#model-stack-architecture), the [process law](#model-stack-process-law) and the [uncertainty](#model-stack-uncertainty), then the [solve](#model-stack-solve) that runs the model and the [emulator](#model-stack-emulator) that replaces it. [jejjohnson's game of dependencies](#model-stack-data-first) climbs the same stack from the data side, starting from the joint distribution and adding one assumption at a time. The model stack is one of three peer stacks, with an inference stack and an evaluation stack of the same shape; [Three stacks, two routes](#three-stacks) sets them side by side, the [execute loop](#execute-loop) says why their nested solves are wall ② of the cost plane, and the [membership tests](#membership-tests) say where a component belongs.

(fig-lens-mathematical-modelling-4)=
::::::{div}
:class: gs-figure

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

:::{div}
:class: gs-figcap
Each rung holds the ones above it fixed. Inference gets harder going up: parameters and state are a search over values, process forms a search over equations, architecture a search over structures that the wrong closures confound. The [four steps](#lens-mathematical-modelling-revise) below write each search as an equation. The solution procedure is dashed because it is verified, not inferred; unverified numerics look like structural error.
:::
::::::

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

(lens-mathematical-modelling-architecture-is-more-than-resolution)=
### Architecture is more than resolution

Gupta names scale, dimension and spatial structure, lumped against distributed. The applications add more decisions on the same rung:

- **Dimension and vertical structure.** 2-D or 3-D; levels, layers or modes; how the column is cut.
- **Time structure.** Steady or transient: one plume, a train of puffs, or a run through time; a snapshot retrieval or a time series.
- **Coupling.** Which subsystems talk, and one way or both: a wind prescribed to the plume, or a plume fed back to the wind.
- **Domain and boundaries.** Closed or open; nested; plane or sphere.
- **Which variables are prognostic.** What the state is, and what is diagnosed from it.
- **How heterogeneity is represented.** The table below: resolve it, classify it, or integrate over it.

(lens-mathematical-modelling-heterogeneity-resolve-classify-or-integrate)=
### Heterogeneity: resolve, classify or integrate

| Strategy | It assumes | Examples | It fails when |
|---|---|---|---|
| **Resolve** | heterogeneity is explicit down to the grid spacing; below it is a closure's job | an eddy-resolving ocean; 30 m pixels; an Eulerian plume (`EulerianDispersion`) | it costs too much, or the data cannot constrain each cell: under-constrained |
| **Classify** | members of a class share parameters; classes are the units of the model | hydrologic response units; plant functional types; land-cover and surface classes; water masses; Pasquill–Gifford stability classes A to F (`get_pg_params`); source sectors (`LandfillIntensity`) | the class boundaries are wrong, or variance within a class matters: over-constrained |
| **Integrate** | heterogeneity is a distribution over sub-grid states or functions | Gupta's conductivity, a distribution $p(K)$ over sub-grid values; stochastic turbulence (`OUTurbulence`); emission populations (`LognormalMark`, `MixtureLognormalMark`); stochastic parameterisations | the distribution's shape is itself a strong hypothesis |

Classes are architecture, not parameters. Choosing six stability classes, or one surface class per land-cover type, decides what the model can distinguish before any parameter is fitted, and a misfit that follows the classes says the classes are wrong.

(lens-mathematical-modelling-loop)=
### The four-layer loop on the same ladder

The physics courses teach every law through a [four-layer loop](#fig-course-physics-loop): the exact law, the limit that reduces it, the margin, the build, and back to whichever limit broke. Read against the ladder, the loop is the same structure seen from the engineering side. Its layer 2 is not one rung but three: a dimensionless switch picks which equations hold (Ro ≪ 1 gives QG, optical depth decides whether scattering stays), which structure the model takes (Bi ≪ 1 lumps a body into one temperature, a steady wind gives one plume instead of a train of puffs), and which closures stand in for what was dropped. The return arrow is the outer loop.

:::{table} The four-layer loop of the physics courses, read as rungs of the hypothesis ladder.
:label: tbl-lens-mathematical-modelling-loop
| Loop layer | Rung it fixes | What it decides | Taught in |
| --- | --- | --- | --- |
| 1 · Law | conservation laws $H_\text{CL}$ | the exact balance law: mass, momentum, energy, radiance | [physics, Part I](#course-physics-part-1) |
| 2 · Limit | conservation laws $H_\text{CL}$, architecture $H_\text{SA}$, process forms $H_\text{PP}$ | the reduced equations a switch allows; the structure (lumped or distributed, steady or transient, how many layers); the closures | every L2 chapter of [physics](#course-physics) |
| 3 · Margin | uncertainty $H_\text{UN}$ | the error budget, which is the likelihood the inner loop uses | [physical systems engineering, chapter 23](#course-physical-engineering-ch23) |
| 4 · Build | solution and parameters, $\gvect{\theta}$ and $\vect{x}$ | the solve, then the fit: size it, estimate it, verify it | every build step of [physical systems engineering](#course-physical-engineering) |
| Back to where layer 2 broke | the outer loop | a misfit the margin cannot explain revises the lowest rung that can | [physical systems engineering, chapter 27](#course-physical-engineering-ch27); [diagnose, then revise](#lens-mathematical-modelling-diagnose) |
:::

Two things follow. A reduced model is a choice on the ladder, not a different project: moving from QG to shallow water, or from absorption only to scattering, is one outer-loop step on the conservation-law rung, and the rows of [the table above](#lens-mathematical-modelling-each-rung-in-three-of-the-applications) already list where each application makes it. And "check where layer 2 broke" is this lens's diagnose step under another name: both send a systematic misfit up the ladder one rung at a time, never straight to the biggest model.

(lens-mathematical-modelling-revise)=
## Try to improve the hypothesis: four steps

Gupta's loop is: make a hypothesis, collect data, assess the likelihood, fix the hypothesis. Fixing it is four inferences, each harder than the last, and each moves one more hypothesis from "assumed correct" to "inferred". Read each equation by where its semicolon sits: what is left of it is searched, what is right of it is held fixed.

Symbols: $\mathcal{D}$ = {$\vect{u}_\text{obs}$, $\vect{y}_\text{obs}$} the data, inputs and observations; $\vect{x}$ the state and $\gvect{\mu}_x$ its prior (background) mean; $\gvect{\theta}$ the parameters; $h$ the observation operator and $\mat{J}_h$ its Jacobian; $\gmat{\Sigma}_x$ and $\gmat{\Sigma}_\varepsilon$ the prior and data-error covariances, and $\gmat{\Sigma}_y$ the covariance of the observations; $\vect{r}$ the residual (innovation); $H_\text{CL}$, $H_\text{SA}$, $H_\text{PP}$ and $H_\text{UN}$ the four hypotheses; $\mathcal{C}_\text{PP}$ a set of candidate process forms; $g$ a random process function. Gupta writes $L(\text{model} \mid \text{data})$ for the likelihood; here it is the density $p(\mathcal{D} \mid \text{model})$, and the semicolon carries his brace: everything after it is assumed correct. Shapes: $\vect{x}, \gvect{\mu}_x \in \mathbb{R}^{D_x}$, $\gvect{\theta} \in \mathbb{R}^{D_\theta}$, $\vect{y}_\text{obs}, \vect{r} \in \mathbb{R}^{D_y}$, $\mat{J}_h \in \mathbb{R}^{D_y \times D_x}$, $\gmat{\Sigma}_x \in \mathbb{R}^{D_x \times D_x}$ and $\gmat{\Sigma}_\varepsilon, \gmat{\Sigma}_y \in \mathbb{R}^{D_y \times D_y}$.

(lens-mathematical-modelling-revise-data)=
### 1 · Check the assumptions about the data

**Basic.** Does the likelihood reflect the stochastic nature of the information the data provides? It is written below in its Gaussian form, one choice among the likelihoods the [uncertainty page](#model-stack-uncertainty) lists.


$$
p(\vect{y}_\text{obs} \mid \vect{x}, \gvect{\theta};\ H_\text{UN}) = \mathcal{N}(\vect{y}_\text{obs};\ h(\vect{x}; \gvect{\theta}),\ \gmat{\Sigma}_\varepsilon)
$$

$$
\vect{r} = \vect{y}_\text{obs} - h(\gvect{\mu}_x)
$$

$$
\mathbb{E}_{p(\vect{y}_\text{obs})}[\vect{r}\vect{r}^\top] = \gmat{\Sigma}_y = \mat{J}_h \gmat{\Sigma}_x \mat{J}_h^\top + \gmat{\Sigma}_\varepsilon
$$

The likelihood is itself a hypothesis, the data's half of the uncertainty rung: Gaussian or not, which covariance, independent or correlated, with or without representativeness error. Check it before any search: the innovations $\vect{r}$ should be exactly as spread as the prior and the data errors together say, and the whitened residuals should look like white noise.

- **Search over:** the data's error model, nothing else.
- **Gupta's step:** maximise the likelihood $p(\mathcal{D} \mid \text{model})$, but only once it is honest.
- **In the stack:** `radtrax` `NoiseModel` (`DiagonalNoise`, `SNRNoise`); innovation statistics on the inner loop's outputs; structured noise is a gap (Sources, note 5).

(lens-mathematical-modelling-revise-values)=
### 2 · Estimate the parameters and the state

**Easiest.** Is there a state and a set of parameter values for which this model explains the data?


$$
\vect{x}^\star, \gvect{\theta}^\star = \mathrm{argmax}_{\vect{x}, \gvect{\theta}}\ p(\mathcal{D} \mid \vect{x}, \gvect{\theta};\ \underbrace{H_\text{UN}, H_\text{PP}, H_\text{SA}, H_\text{CL}}_{\text{assumed correct}}) p(\vect{x}, \gvect{\theta})
$$

Hold every hypothesis fixed, behind the semicolon, and search over all feasible values of the state and the parameters. This is the inner loop: a posterior over values, cheap because the space is a vector space and the gradient exists.

- **Search over:** the values of $\vect{x}$ and $\gvect{\theta}$.
- **Gupta's step:** search over all feasible values.
- **In the stack:** `filterax`, `vardax`, `pyrox-ssm` for the state; `argminax`, `pyrox` for the parameters; run by `pipekit-cycle`.

(lens-mathematical-modelling-revise-process)=
### 3 · Estimate the process forms

**Harder.** Which equation form, at this architecture's scale, explains the data once its parameters are integrated out?


$$
H_\text{PP}^\star = \mathrm{argmax}_{H_\text{PP} \in \mathcal{C}_\text{PP}}\ p(\mathcal{D} \mid H_\text{PP};\ H_\text{UN}, H_\text{SA}, H_\text{CL})
$$

$$
p(\mathcal{D} \mid H_\text{PP};\ \cdot) = \int p(\mathcal{D} \mid \vect{x}, \gvect{\theta}, H_\text{PP};\ \cdot) p(\vect{x}, \gvect{\theta} \mid H_\text{PP})\ \mathrm{d}\vect{x} \mathrm{d}\gvect{\theta}
$$

The process form moves to the left of the semicolon. Its parameters are integrated out rather than fitted, because parameters are artifacts of the equation chosen: comparing forms at their best-fit parameters rewards the one with the most knobs. The evidence of each candidate form is its score.

- **Search over:** equations, from a candidate set $\mathcal{C}_\text{PP}$.
- **Gupta's step:** re-read the literature, do more field work, try other guesses.
- **In the stack:** candidate forms from the ladder's table; the evidence from `argminax.diagnose` `evidence` (Laplace) or `pyrox-gp` `log_marginal_likelihood`; a learned closure in `geonnax` as one more candidate.

(lens-mathematical-modelling-revise-architecture)=
### 4 · Estimate the system architecture

**Harder still.** How do we tell the effects of the architecture from the effects of the parameterisation?


$$
H_\text{SA}^\star, H_\text{PP}^\star = \mathrm{argmax}\ p(\mathcal{D} \mid H_\text{SA}, H_\text{PP};\ H_\text{UN}, H_\text{CL})
$$

$$
p(\mathcal{D} \mid H_\text{SA};\ \cdot) = \mathbb{E}_{g \sim p_\text{ME}(g \mid H_\text{SA}, H_\text{CL})}[ p(\mathcal{D} \mid g, H_\text{SA};\ \cdot)]
$$

Architecture and process forms move left together, because a wrong closure can make a right architecture look wrong. Gupta's answer is the maximum-entropy route: average over random process functions $g$, drawn from the least informative distribution that still obeys the physics, so the closure no longer confounds the architecture. Each candidate then becomes a point on the performance–uncertainty plane.

- **Search over:** structures, that is candidate architectures with the closures averaged out.
- **Gupta's step:** Monte Carlo over functions, 10,000 cases or more.
- **In the stack:** no prior over constrained functions yet ③ and no tool that compares structures ④; emulators and amortized inference (the [six-step cycle](#lens-mathematical-modelling-six), steps 3 and 5) make the runs affordable.

(lens-mathematical-modelling-the-pattern)=
### The pattern

| Step | Inferred, left of the semicolon | Assumed correct, right of it | Searched over | Cost of one candidate |
|---|---|---|---|---|
| **1 · Basic** | the data's error model | the model | likelihood families and covariances | residual statistics |
| **2 · Easiest** | $\vect{x}, \gvect{\theta}$ | $H_\text{UN}$, $H_\text{PP}$, $H_\text{SA}$, $H_\text{CL}$ | a vector space, with gradients | one inversion |
| **3 · Harder** | $H_\text{PP}$ | $H_\text{UN}$, $H_\text{SA}$, $H_\text{CL}$ | a set of equations | one evidence: an inversion with its curvature, or an integral |
| **4 · Harder still** | $H_\text{SA}$, $H_\text{PP}$ | $H_\text{UN}$, $H_\text{CL}$ | a set of structures | an ensemble over random closures |
| **(5)** | $H_\text{CL}$ | $H_\text{UN}$ | conservation laws | Gupta notes that the same route could test them; it is rarely done |

(lens-mathematical-modelling-diagnose)=
## Diagnose, then revise: what a misfit says

Compare decides which rung to revise. Gupta's two failures frame it: a model is over-constrained when a hypothesis is stronger than the evidence (a tight band that misses the data) and under-constrained when knowledge is missing (a band so wide it says little); usually it is some of both. Learning is a change in uncertainty, not only a reduction: a posterior can narrow, widen or move, and each says something different about the hypotheses.

(fig-lens-mathematical-modelling-5)=
::::::{div}
:class: gs-figure

:::::{div}
:class: gs-pp

::::{div}
:class: gs-pp-panel gs-pp-reduced

:::{div}
:class: gs-pp-title
Reduced
:::

:::{div}
:class: gs-pp-sub
the posterior is narrower
:::

:::{div}
:class: gs-pp-plot
<span class="gs-pp-layer gs-pp-fill"></span><span class="gs-pp-layer gs-pp-prior"></span><span class="gs-pp-layer gs-pp-post"></span>
:::
::::

::::{div}
:class: gs-pp-panel gs-pp-increased

:::{div}
:class: gs-pp-title
Increased
:::

:::{div}
:class: gs-pp-sub
the prior was overconfident
:::

:::{div}
:class: gs-pp-plot
<span class="gs-pp-layer gs-pp-fill"></span><span class="gs-pp-layer gs-pp-prior"></span><span class="gs-pp-layer gs-pp-post"></span>
:::
::::

::::{div}
:class: gs-pp-panel gs-pp-shifted

:::{div}
:class: gs-pp-title
Shifted
:::

:::{div}
:class: gs-pp-sub
same width, moved
:::

:::{div}
:class: gs-pp-plot
<span class="gs-pp-layer gs-pp-fill"></span><span class="gs-pp-layer gs-pp-prior"></span><span class="gs-pp-layer gs-pp-post"></span>
:::
::::

:::{div}
:class: gs-pp-legend
{span}`<span class="gs-pp-sw-prior"></span>prior $p(\gvect{\theta})$`{span}`<span class="gs-pp-sw-post"></span>posterior $p(\gvect{\theta} \mid \mathcal{D})$`
:::
:::::

:::{div}
:class: gs-figcap
Score the change, not only the misfit: the KL divergence from prior to posterior, the change in entropy, and whether the posterior lies inside the prior. A widening is learning too: the prior was overconfident. The measures exist in `gauss_flows` (`kl_divergence`, `entropy`, `mutual_information`, and their Gaussianization estimators) and `gaussx` (`gaussian_kl_divergence`, `gaussian_entropy`); none is a scorer yet ②.
:::
::::::

| The misfit looks like | It says | Revise first | With |
|---|---|---|---|
| random and unbiased; the spread covers the observations | nothing structural is wrong | parameters and state: the inner loop | `filterax`, `vardax`, `argminax` |
| narrow and wrong: observations outside a tight spread | over-constrained: a hypothesis is too strong | uncertainty first (is the spread honest?), then process forms (a deterministic closure?), then architecture (missing heterogeneity) | spread–skill, rank histograms; a posterior shifted outside its prior |
| wide and right: the spread covers everything | under-constrained: knowledge is missing | more informative data, or a constraint the evidence justifies | expected information gain (`gauss_flows` `mutual_information`) |
| wrong in time: lagged peaks, the wrong recession or decay | a process form | process forms | compare forms by evidence (`argminax.diagnose` `evidence`, `pyrox-gp` `log_marginal_likelihood`) |
| wrong in some places or classes: one surface type, one stability class | heterogeneity unresolved or wrongly classified | architecture | residuals stratified by class |
| changes with the grid spacing $\Delta s$ or the time step $\Delta t$ | the solution, not a hypothesis | verify first | [numerical methods](#lens-numerical-methods) chapter 24 |
| a budget that does not close | a conservation law, or a non-conservative scheme | conservation laws, or finite volumes instead of differences | numerical methods chapters 8 and 13 |

(lens-mathematical-modelling-maxent)=
## Comparing hypotheses: the maximum-entropy route

Gupta's recipe for climbing the ladder without confounding the rungs: at each rung, add only as much information as the evidence justifies at the model's scale.

(fig-lens-mathematical-modelling-6)=
::::{div}
:class: gs-figure

:::{div}
:class: gs-mm-plane
<span class="gs-mm-pl-axis gs-mm-pl-yaxis" style="left:16.875%;top:13.571%;height:74.286%"></span><span class="gs-mm-pl-axis gs-mm-pl-xaxis" style="left:16.875%;top:87.857%;width:75.000%"></span><span class="gs-mm-pl-wh" style="left:62.125%;top:25.429%;width:15.750%"></span><span class="gs-mm-pl-wv" style="left:70.000%;top:19.000%;height:12.714%"></span><span class="gs-mm-pl-box" style="left:64.250%;top:21.429%;width:11.500%;height:7.857%"></span><span class="gs-mm-pl-name" style="left:79.250%;top:25.429%">A1</span><span class="gs-mm-pl-wh" style="left:44.375%;top:44.286%;width:13.375%"></span><span class="gs-mm-pl-wv" style="left:51.125%;top:37.143%;height:14.286%"></span><span class="gs-mm-pl-box" style="left:46.500%;top:39.714%;width:9.125%;height:9.286%"></span><span class="gs-mm-pl-name" style="left:59.250%;top:44.286%">A2</span><span class="gs-mm-pl-wh" style="left:26.625%;top:60.714%;width:12.500%"></span><span class="gs-mm-pl-wv" style="left:32.875%;top:48.286%;height:24.714%"></span><span class="gs-mm-pl-box" style="left:28.875%;top:50.857%;width:8.000%;height:19.571%"></span><span class="gs-mm-pl-name" style="left:40.375%;top:60.714%">A3</span><span class="gs-mm-pl-arrow" style="left:63.125%;top:30.714%;width:9.291%;transform:rotate(132.3deg)"></span><span class="gs-mm-pl-arrow" style="left:45.250%;top:50.000%;width:7.427%;transform:rotate(-173.2deg)"></span><span class="gs-mm-pl-target" style="left:16.875%;top:87.857%"></span><span class="gs-mm-pl-note" style="left:19.750%;top:14.571%">vague<br>under-constrained</span><span class="gs-mm-pl-note" style="right:10%;top:14.571%;text-align:right">vague and wrong</span><span class="gs-mm-pl-note" style="right:10%;bottom:12.571%;text-align:right">confident and wrong<br>over-constrained</span><span class="gs-mm-pl-note" style="left:20.625%;top:82.571%">target</span>{span .gs-mm-pl-lab .gs-mm-pl-xlab}`$-\log p(\mathcal{D})$, worse →`{span .gs-mm-pl-lab .gs-mm-pl-ylab}`ensemble entropy $\mathbb{H}$, vaguer →`
:::

:::{div}
:class: gs-figcap
Each candidate architecture is run with random process forms, then placed by its fit ($-\log p(\mathcal{D} \mid H_\text{SA})$) and the entropy of its ensemble, each with a bootstrap box. Rank with a proper score (the log score or CRPS penalises both bias and overdispersion); read the plane to see why one candidate wins. After Gupta's slide on inferring system architecture.
:::
::::

1. **Fix the conservation laws.** They are the rung we are most sure of.
2. **Replace every process form with random functions constrained by physics:** bounded by mass balance, monotone where a larger gradient must give a larger flux, stochastic because sub-element conditions differ ③.
3. **Compare architectures on the plane** by Monte Carlo over those functions: the closures no longer confound the architecture ④.
4. **Choose process forms by Bayes**, given the architecture.
5. **Estimate parameters and state**, given both: the inner loop.

**Three questions, three figures.** The modelling loop says which loop to run next. The ladder says what that loop revises. The [six-step cycle](#lens-mathematical-modelling-six) says how cheaply each candidate can be evaluated, and this is where it pays: Gupta ran 10,000 cases on a lumped model, and for an ocean or a radiance model that many runs needs step 3's emulator or step 5's amortized inference.

(lens-mathematical-modelling-where-the-slides-need-care)=
### Where the slides need care

- **"Information cannot be bad" holds only with the data's error model on the uncertainty rung.** Gupta adds it ("a hypothesis on data uncertainty"); the usable form is that there is no bad data, only a bad likelihood.
- **The maximum-entropy prior is not unique.** It depends on the base measure and on how the function is parameterised, so the minimal prior is itself a hypothesis.
- **A learned closure merges two rungs.** It picks the process form and its parameters together; the ladder is cleanest for physics-based models.

(lens-mathematical-modelling-where-it-doesnt-fit)=
### Where it doesn't fit

- **[2]** **Information measures are not scorers.** gauss_flows and gaussx compute entropy, KL divergence and mutual information, and pipekit-evaluate has a `Lens` for what kind of failure a score can see, but no scorer measures learning as a change in uncertainty. **Proposed:** Scorers for the KL divergence from prior to posterior, ensemble entropy and expected information gain; the last is also the value of information that [scientific-ML note 5](#lens-scientific-ml) finds missing.
- **[3]** **No priors over physics-constrained functions.** Random functions exist (GPs in pyrox-gp, kernels in kernellib), and so do monotone interpolants (functax `Pchip`, `Steffen`) and monotone couplings (gauss_flows), but nothing draws functions that are bounded, monotone and stochastic together. **Proposed:** A shape-constrained random-function prior in pyrox-gp, on kernellib's kernels.
- **[4]** **Nothing compares structures.** Evidence exists model by model (`argminax.diagnose` `evidence`, pyrox's marginal likelihoods), but no tool runs candidates side by side and places them on the plane. **Proposed:** Candidate structures as an axis of pipekit-evaluate's Benchmark, with lineage in pipekit-experiment.

(lens-mathematical-modelling-free-energy)=
## The cycle as free-energy minimisation

The modelling cycle has a second reading, after Karl Friston: every loop in it lowers one quantity, the variational free energy. This describes the cycle the lens already draws, not brains. As a theory of the brain the free-energy principle is debated; the lens uses only its mathematics, variational Bayes and expected free energy, which is not.

Symbols: $\vect{s}$ the hidden quantities (state and parameters), $\vect{o}$ the observations, $H$ a hypothesis (a rung of the ladder), $p(\vect{o}, \vect{s} \mid H)$ the generative model under it, $q(\vect{s})$ the belief about $\vect{s}$, $a$ a choice of what to observe next, and $\tilde{p}(\vect{o})$ the outcomes the modeller prefers to see.

$$
F[q] = \mathbb{E}_{q}[\log q(\vect{s}) - \log p(\vect{o}, \vect{s} \mid H)] = \mathrm{KL}(q(\vect{s}) \| p(\vect{s} \mid \vect{o}, H)) - \log p(\vect{o} \mid H)
$$

$F$ is the negative evidence lower bound. Because the divergence is never negative, $F \geq -\log p(\vect{o} \mid H)$.

:::{table} The modelling cycle read as free-energy minimisation.
:label: tbl-lens-mathematical-modelling-free-energy
| Loop | What changes | What it does to $F$ |
| --- | --- | --- |
| Inner loop | the belief $q$, with $H$ fixed | lowers the divergence term: $q$ moves towards the posterior, which is what OI, 4D-Var and variational DA each do in their own approximation |
| Outer loop | the hypothesis $H$, one rung at a time | compares rungs by their minimum $F$, a bound on $-\log p(\vect{o} \mid H)$, the evidence the [maximum-entropy route](#lens-mathematical-modelling-maxent) ranks with |
| Revising the observing system | the next observation $a$, an action | chooses $a$ by the expected free energy $G(a)$ below |
| Step 5 of the six-step cycle | the map from $\vect{o}$ to $q$ | amortized inference: perception learned once, then reused |
:::

$$
G(a) = -\mathbb{E}_{p(\vect{o} \mid a)}[\mathrm{KL}(q(\vect{s} \mid \vect{o}, a) \| q(\vect{s}))] - \mathbb{E}_{p(\vect{o} \mid a)}[\log \tilde{p}(\vect{o})]
$$

The first term is the epistemic value: the information the observation is expected to add, which is Gupta's learning as a change in uncertainty, measured before the data arrive. The second is the pragmatic value: how much the expected outcome matches what the modeller wants to see. Pure active learning keeps only the first; a pure decision keeps only the second.

**Where it is taught.** [Scientific ML chapters 21 and 22](#course-scientific-ml-ch21) (learning as a change in uncertainty; free energy and active inference), [algorithms chapter 16](#course-algorithms-ch16) (choosing what to observe) and [decisions and incentives chapter 3](#course-decisions-ch3) (tasking by expected free energy).

- **No tasking by expected free energy.** vardax's amortized posteriors and pyrox's variational fits minimise $F$ for inference; nothing in the stack chooses the next observation by $G$.

:::{admonition} Sources and status
:class: dropdown
Shelves as on the [Layer Map](https://jejjohnson.github.io/geostack/stack-layer-map) (geostack PR #331). "Inherited" marks libraries the stack uses but does not contribute to. The six-step cycle is from geostack's `six-step-cycle` skill. The hypothesis ladder, the kinds of learning and the maximum-entropy route follow H. V. Gupta, *Towards a General Theory of Learning with Models & Data*, the 2017 Robert E. Horton Lecture (Annual Meeting of the American Meteorological Society, Seattle).
:::
