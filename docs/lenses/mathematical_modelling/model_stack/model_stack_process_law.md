---
title: "The process law"
subtitle: "GeoStack · lens 3 · the model stack"
short_title: "Process law"
description: "The process-law level of the model stack: the closure, Beucler and co-authors' four sources of added value as dials, the design plane, and the Pareto front of error against cost."
label: "model-stack-process-law"
date: "2026-12-20"
---

+++ {"part": "abstract"}

Once the conservation laws say what the system is and the architecture says what an element is, the process law says what happens inside each element: the equation that stands in for everything the grid cannot resolve. It is where the parameters are born. This page zooms into that one choice, with {cite:t}`beucler2025pareto` as the guide and the stack's own closures as the ladder.

+++

(model-stack-process-law-where-it-sits)=
## Where it sits

The lens page's [hypothesis ladder](#lens-mathematical-modelling-ladder) already lists the process forms each application uses. On the assumption ladder of [the game of dependencies](#model-stack-data-first), this level owns the form of the drift where the physics does not pin it: what the closure is, whether it remembers, and how the parts combine. Written with no assumption about how the parts combine, a model is the model anatomy, the general form we never know exactly:

*The model anatomy: the general form we never know exactly*

$$
\begin{aligned} \partial_t \vect{x} &= f(\vect{x}) + p(\vect{x}, \vect{x}_{\lt t}, \vect{u}; \gvect{\theta}) + s(\vect{x}, \vect{u}; \vect{w}) + \int_0^t K(\vect{x}(t - \tau), \tau) \mathrm{d}\tau && \text{drift} \\ \vect{x}_t &\sim p(\vect{x}_t \mid \vect{x}_{\lt t}, \vect{u}, \gvect{\theta}, \vect{w}) && \text{transition} \\ \vect{0} &= g(\vect{x}) && \text{constraints} \\ \gamma(\vect{x}) &\ge \vect{0} && \text{inequalities} \\ B(\vect{x}) &= b(\vect{u}) \text{ on } \partial \Omega && \text{boundaries} \\ \vect{x}_0 &\sim p(\vect{x}_0) && \text{initial state} \\ \vect{y}_t &\sim p(\vect{y}_t \mid \vect{x}_t, \gvect{\theta}) && \text{observation} \\ (\gvect{\theta}, \vect{w}) &\sim p(\gvect{\theta}, \vect{w}) && \text{parameters} \end{aligned}
$$

Here $\vect{x}$ is the state on the architecture's grid, $\vect{x}_{\lt t}$ its history, $\vect{u}$ the forcing, $\gvect{\theta}$ and $\vect{w}$ parameters ($\gvect{\theta}$ includes those of the observation model), $f$ the resolved dynamics, $p$ the closure, $s$ the sources and sinks, $K$ a memory kernel, $g$ the constraints, $\gamma$ the inequalities (positivity, bounds), and $B$ and $b$ the boundary operator and its data on the boundary $\partial \Omega$. A $p$ with a bar is a density; the closure $p$ has a semicolon. The first line is the drift $F$, the deterministic part, and the pluses in it are bookkeeping, not a claim: any part may sit inside another (a closure inside an operator), and a coupled model is two of these exchanging fluxes through their boundaries. The transition is the distribution of the next state given the past, built around one step of the drift's solve; the observation is a likelihood, built around an observation operator $h$ when there is one. Neither is additive or Gaussian in general. Two common choices are examples, not the form: an additive model error, $\vect{x}_t = \Phi_{\Delta t}(\vect{x}_{t-1}) + G \gvect{\xi}_t$ with $\gvect{\xi}_t \sim \mathcal{N}(\vect{0}, \mat{I})$, which makes the transition a Gaussian centred on the solve with covariance $G G^\top$; and an additive observation error, $\vect{y}_t = h(\vect{x}_t) + \gvect{\varepsilon}_t$. A deterministic model is the transition that puts all its mass on the solve. It is a checklist of what a model must say, not a formula to fill in.

**This level owns the parts physics does not pin.** The closure $p$ above all, with its history and the forcing it reads; the form of the memory kernel $K$ when the architecture says one is needed; and where the forcing enters, as a source, through a boundary or as a coefficient. The table says who owns each part, with both running examples.

| Part | Its form | Owned by | SSH | Methane |
|---|---|---|---|---|
| resolved dynamics | $f(\vect{x})$ | $H_\text{CL}$, $H_\text{SA}$ | the QG Jacobian $J(\psi, q)$ and $\beta$ | advection of $c$ by the wind |
| closure | $p(\vect{x}, \vect{x}_{\lt t}, \vect{u}; \gvect{\theta})$ | $H_\text{PP}$ | the eddy flux of potential vorticity | the dispersion widths $\sigma_y$, $\sigma_z$ |
| sources and sinks | $s(\vect{x}, \vect{u}; \vect{w})$, may read the state | the inputs $U$; where they enter, $H_\text{PP}$ | wind stress from the relative wind, $\vect{u}_\text{air} - \vect{u}_\text{ocean}$ | the source $Q \delta(\vect{r} - \vect{r}_s)$; a decay $-\lambda c$ |
| memory | $\int_0^t K \mathrm{d}\tau$ | $H_\text{SA}$ decides if it is needed (Mori–Zwanzig); $H_\text{PP}$ its form | past eddy activity at 1/4° | none for a steady plume; puffs carry their own history |
| transition | $p(\vect{x}_t \mid \vect{x}_{\lt t}, \vect{u}, \gvect{\theta}, \vect{w})$, around the drift's solve | $H_\text{UN}$ (its spread); the solve (its centre) | the QG step, deterministic, or with a stochastic eddy forcing | turbulent puff motion, `OUTurbulence`; its numerical error, the solve |
| constraints | $\vect{0} = g(\vect{x})$ | $H_\text{CL}$ | the inversion $q \to \psi$; incompressibility | mass conserved by the transport |
| inequalities | $\gamma(\vect{x}) \ge \vect{0}$ | $H_\text{CL}$ | layer thicknesses stay positive, in a layered model | $c \ge 0$, kept by the closed form |
| boundaries | $B(\vect{x}) = b(\vect{u})$ on $\partial \Omega$ | $H_\text{SA}$ (the domain); how forcing enters, $H_\text{PP}$ | wind stress at the surface; no flow through the coast; open boundaries | reflection at the ground (the image source of the Gaussian plume) |
| initial state | $\vect{x}_0 \sim p(\vect{x}_0)$ | $H_\text{UN}$ (its prior); $I_\text{target}$ | the state at the start of the window, what 4D-Var solves for | the background column before the release |
| observation | $p(\vect{y}_t \mid \vect{x}_t, \gvect{\theta})$, a likelihood | $H_\text{UN}$, read by $I_\text{score}$ | sampling along the tracks, with the altimeter's error | the column retrieval around $Q \vect{g}$, with the retrieval's error |
| parameters | $p(\gvect{\theta}, \vect{w})$ | $H_\text{UN}$; their layout, $H_\text{SA}$ | drag, diffusivity, wind-stress coefficients | the rate $Q$, the widths |
| coupling | two states exchanging fluxes | $H_\text{SA}$ (the coupling dial) | ocean and atmosphere, if the wind is not prescribed | none: the wind is prescribed |

**Two questions place a part.** Does it read the state? Is its form ours to choose? A part that does both is a closure and lives on this page. A forcing that does not read the state is an input; one that does (a drag on the relative wind) is a closure on the forcing.

**The parameters are artifacts of the form.** Gupta's point holds exactly at $p$: $\gvect{\theta}$ only exists once the form of $p$ is chosen. Swap `LinearDrag` for `QuadraticDrag` and $r$ is gone, replaced by $C_d$.

(model-stack-process-law-one-convention-sesmax-param-s-four-terms)=
### One convention: sesmax-param's four terms

`sesmax-param` writes the tendency as four parts that add, $\mathrm{d}\vect{x} / \mathrm{d}t = f(\vect{x}) + p(\vect{x}; \gvect{\theta}) + u(t; \vect{w}) + \gvect{\eta}(t)$, with `LinearDrag`, `Smagorinsky` and `NeuralTendency` as closures, `BasisForcing` and `SeasonalWindForcing` as forcing, and `ModelError` as model error. In the model anatomy's letters, $u(t; \vect{w})$ is the source $s$ when it does not read the state and $\gvect{\eta}(t)$ is an additive, state-independent model error, the simplest transition around the drift. Read against the model anatomy, it is the drift line and a transition after four choices: no memory (the Markov rung), a closure that reads only the present state, a forcing that does not read the state, and an additive noise that does not depend on it. It has no constraint, boundary, initial-state or observation line, because those live elsewhere in the stack. It is a good convention for swapping one closure for another, and it is one rung of the ladder, not the stack's general form.

(model-stack-process-law-when-the-parts-do-not-add)=
### When the parts do not add

**The four-term sum is an assumption, and four common cases break it.**

**A closure inside an operator.** An eddy viscosity is not a term beside the physics; it is a coefficient inside it, $\partial_t \vect{v} = \dots + \nabla \cdot (\nu(\vect{x}; \gvect{\theta}) \nabla \vect{v})$. In the model anatomy, $p$ sits inside the operator of $f$. `Smagorinsky` and `LearnedViscosity` are written as tendencies, but what is chosen is $\nu$, and swapping it changes the operator.

**Multiplicative noise.** Stochastically perturbed parameterization tendencies scale the closure by a random pattern, $F = f(\vect{x}) + (1 + e(\vect{s}, t)) p(\vect{x}; \gvect{\theta})$ [@buizza1999], so the noise grows where the closure is active, and $G$ depends on $\vect{x}$. In the model anatomy, the transition no longer has a fixed spread around the drift: its spread scales with the closure, so it is a distribution whose width depends on the state.

**Forcing through a boundary.** Wind stress enters the ocean as a condition at the surface, $\nu \partial_z \vect{v} = \gvect{\tau} / \rho_0$ at $z = 0$, not as a source. It becomes a source term $\gvect{\tau} / (\rho_0 H)$ only once the architecture has a top layer of depth $H$. In the model anatomy, it is the boundary line $B(\vect{x}) = b(\vect{u})$, not the source $s$.

**Parameters inside the physics.** The Gaussian plume's concentration is $Q / (2 \pi U \sigma_y \sigma_z)$ times a Gaussian in $y / \sigma_y$ and $z / \sigma_z$: the rate multiplies, the widths sit in an exponent, and no term can be split off as "the closure". QG's $\beta$ sits inside the resolved dynamics the same way. In the model anatomy, the plume is a solution, not a tendency: the methane example below derives it from the full form.

**Which rung a model sits on is part of its process law.** A model that claims the four-term form should say so; one that cannot be written that way is not worse, it has climbed one rung fewer.

**When a finer model exists, the closure has a target.** Coarse-grain the fine state with an operator $\mat{R} \in \mathbb{R}^{D_x \times D_\text{fine}}$. What the coarse model misses is the subgrid tendency, which `sesmax_param.residual` computes:

*The target a parameterization tries to reproduce*

$$
\gvect{\Pi}(\vect{x}_\text{fine}) = \mat{R} F_\text{fine}(\vect{x}_\text{fine}) - F_\text{c}(\mat{R} \vect{x}_\text{fine})
$$

**In the model anatomy, the target is three parts at once.** Give the coarse model the fine model's sources, constraints, boundaries and observation, coarse-grained, and run both without noise. Then $\gvect{\Pi}$ is everything the coarse tendency is missing: the closure $p$, the memory $\int K$ and the "noise" of the unresolved initial state, which [Mori–Zwanzig](#model-stack-architecture) separates and the target lumps together. A closure that reads only the present, fitted to $\gvect{\Pi}$, asks $p$ to carry all three; the temporal dial below and a stochastic closure give the other two their own parts back. The target needs no separable form either: it is whatever the coarse drift misses.

The ladder below is a ladder of choices for the closure, and every rung is scored against $\vect{s}$.

(model-stack-process-law-the-ladder-four-dials-on-one-closure)=
## The ladder: four dials on one closure

{cite:t}`beucler2025pareto` ask why a richer closure does better and split the answer into four sources of added value. On one closure, each source is one dial.

(fig-model-stack-closure-dials)=
::::{div}
:class: gs-figure

:::{div}
:class: gs-scroll

```{image} ../../../images/lens_model_stack/closure_dials-light.svg
:class: gs-only-light
:alt: One closure at one grid cell, with Beucler's four dials: which input fields it sees, how many neighbouring cells it reads, how many past steps it remembers, and how nonlinear the map from those inputs to the flux is.
```

```{image} ../../../images/lens_model_stack/closure_dials-dark.svg
:class: gs-only-dark
:alt: One closure at one grid cell, with Beucler's four dials: which input fields it sees, how many neighbouring cells it reads, how many past steps it remembers, and how nonlinear the map from those inputs to the flux is.
```
:::

:::{div}
:class: gs-figcap
One closure at one grid cell, drawn generically. Each of Beucler's four sources of added value is one dial on it: which fields it reads, how many neighbours, how many past steps, and how nonlinear the map is.
:::
::::

**What it sees: feature assimilation.** The fields it reads at cell $i$ grow from $d$ to $d + 1$: one more field of the state, or one more input.

**How far it looks: spatial connectivity.** From the cell alone, $p(\vect{x}_i)$, to a stencil of radius $r$, $p(\vect{x}_{\mathcal{N}_r(i)})$, to the whole field.

**How long it remembers: temporal connectivity.** From the present step, $p(\vect{x}_{i,t})$, to a window, $p(\vect{x}_{i,t-L:t})$. A closure with a window has not climbed the Markov rung, and Mori–Zwanzig says why it may need to: the coarse state of a Markov system has a memory of the scales it dropped ([the game of dependencies](#model-stack-data-first) has the equation). The alternative is to carry the past in an extra state variable.

**How nonlinear: functional representation.** From a constant coefficient, to a linear map $\mat{W} \vect{x}_i$, to a polynomial, to a network.

**All four dials turn inside one part of the model anatomy, the closure $p(\vect{x}, \vect{x}_{\lt t}, \vect{u}; \gvect{\theta})$.** Feature assimilation chooses which fields of $\vect{x}$ and $\vect{u}$ it reads, spatial connectivity which cells of $\vect{x}$, temporal connectivity how much of $\vect{x}_{\lt t}$, and functional representation the form of $p$ itself. Turning the temporal dial moves work from the memory part $\int K$ into $p$, which is why the two share the history in the anatomy. The other parts stay those of the coarse model while the dials turn: $f$, $s$, $g$, $B$, $\vect{x}_0$ and $h$.

The dials are independent: Beucler et al. turn one at a time to attribute each drop in error to one source. That is what makes them a zoom and not a stack: unlike Gupta's levels, none of them is chosen given another.

(model-stack-process-law-the-ladder-in-the-stack)=
## The ladder in the stack

GeoStack already carries most of this ladder as terms in `sesmax_param`, so the page can be taught on code that runs. Read down the table: each row turns one more dial, or moves down the structure axis.

**Every row is one choice of $p$ in the model anatomy, with the rest held.** Memory is off and the transition is deterministic on every row ($K = 0$, all its mass on the solve); `ModelError` belongs to the transition and has no row here. The momentum closures act on the velocity $\vect{v}$, the diffusions on potential vorticity $q$.

| Closure | $p$ | Dial it turns | What stays fixed |
|---|---|---|---|
| `LinearDrag` | $p(\vect{v}) = -r \vect{v}$ | the baseline: one constant, local, no memory | everything but $r$ |
| `QuadraticDrag` | $p(\vect{v}) = -C_d \Vert\vect{v}\Vert \vect{v} / H$ | functional: nonlinear in the state | the form, one constant |
| `HarmonicDiffusion` | $p(q) = \nabla \cdot (\kappa \nabla q)$ | spatial: a nearest-neighbour stencil | down-gradient flux, one $\kappa$ |
| `BiharmonicDiffusion`, `Hyperviscosity` | $p(q) = -\kappa_4 \nabla^4 q$ | spatial: a wider stencil, scale-selective | the form, one constant |
| `Smagorinsky` | $p(\vect{v}) = \nabla \cdot (2 \nu_S \mat{E})$, $\nu_S = (C_S \Delta)^2 \Vert \mat{S} \Vert$ | functional: the coefficient depends on the flow | the stress form, $\nu \ge 0$, one $C_S$ |
| `LearnedViscosity` | $p(\vect{v}) = \nabla \cdot (2 \nu \mat{E})$, $\nu = \mathrm{softplus}(\mathrm{NN}(\vect{v}; \gvect{\theta}))$ | functional, learned; inputs and stencil set by the network | the stress form and $\nu \ge 0$ |
| `NeuralTendency` | $p(\vect{x}) = \mathrm{NN}(\vect{x}; \gvect{\theta})$ | all four, as far as the network allows | nothing |

The last two rows use the same kind of network and sit far apart. `LearnedViscosity` keeps the form of a stress divergence and a viscosity that cannot go negative, so it dissipates by construction; `NeuralTendency` keeps nothing. That gap is the structure axis of the design plane below.

(model-stack-process-law-where-a-learned-closure-sits)=
## Where a learned closure sits

The design plane places a closure by how rich a map it can draw (expressivity) and how much is fixed before it sees data (structure). Interpretability, cost and error are fields over it, not axes. On this page the plane describes $p$ alone, not the whole model.

(fig-model-stack-design-plane)=
::::{div}
:class: gs-figure

:::{div}
:class: gs-scroll

```{image} ../../../images/lens_model_stack/design_plane-light.svg
:class: gs-only-light
:alt: The design plane: expressivity to the right, structure upward. The physical models sit along the top. Emulator families sit lower: dense MLP bottom right, dense linear bottom left, sparse and separable linear maps top left, CNN, graph networks and Fourier operators upper right, symbolic regression upper middle.
```

```{image} ../../../images/lens_model_stack/design_plane-dark.svg
:class: gs-only-dark
:alt: The design plane: expressivity to the right, structure upward. The physical models sit along the top. Emulator families sit lower: dense MLP bottom right, dense linear bottom left, sparse and separable linear maps top left, CNN, graph networks and Fourier operators upper right, symbolic regression upper middle.
```
:::

:::{div}
:class: gs-figcap
The design plane. The physical rungs sit on the top band, because a law is the most structure a model can carry. Every emulator family sits below it; choosing one is choosing how much structure to give up. Positions are qualitative.
:::
::::

(fig-model-stack-design-fields)=
::::{div}
:class: gs-figure

:::{div}
:class: gs-scroll

```{image} ../../../images/lens_model_stack/design_fields-light.svg
:class: gs-only-light
:alt: Three fields over the design plane. Interpretability is highest top left and falls toward the bottom right. Cost of one evaluation rises to the right and toward the physical law at the top right. Error has no fixed shape: its minimum sits bottom right with plenty of data and weak theory, top right with little data and true structure, and a wrong structure leaves a floor.
```

```{image} ../../../images/lens_model_stack/design_fields-dark.svg
:class: gs-only-dark
:alt: Three fields over the design plane. Interpretability is highest top left and falls toward the bottom right. Cost of one evaluation rises to the right and toward the physical law at the top right. Error has no fixed shape: its minimum sits bottom right with plenty of data and weak theory, top right with little data and true structure, and a wrong structure leaves a floor.
```
:::

:::{div}
:class: gs-figcap
Three fields over the same plane, drawn qualitatively. Interpretability and cost have a fixed shape; error does not, so the best point moves with the data budget and with how true the structure is.
:::
::::

:::::{dropdown} The two axes, one at a time · expressivity, then structure
(fig-model-stack-expressivity-axis)=
::::{div}
:class: gs-figure

:::{div}
:class: gs-scroll

```{image} ../../../images/lens_model_stack/expressivity_axis-light.svg
:class: gs-only-light
:alt: The expressivity axis: affine maps, additive maps, basis or kernel expansions, deep compositions.
```

```{image} ../../../images/lens_model_stack/expressivity_axis-dark.svg
:class: gs-only-dark
:alt: The expressivity axis: affine maps, additive maps, basis or kernel expansions, deep compositions.
```
:::

:::{div}
:class: gs-figcap
The expressivity axis. It counts the shape of the map, not the number of parameters: an affine map with 10⁵ weights is still affine.
:::
::::

(fig-model-stack-structure-axis)=
::::{div}
:class: gs-figure

:::{div}
:class: gs-scroll

```{image} ../../../images/lens_model_stack/structure_axis-light.svg
:class: gs-only-light
:alt: The structure axis: free dense weights, sparse or low-rank, shared and local, separable or spectral, a physical law.
```

```{image} ../../../images/lens_model_stack/structure_axis-dark.svg
:class: gs-only-dark
:alt: The structure axis: free dense weights, sparse or low-rank, shared and local, separable or spectral, a physical law.
```
:::

:::{div}
:class: gs-figcap
The structure axis. Each step fixes something before training: which weights are zero, which are shared, how space and time factor, which quantity is conserved.
:::
::::
:::::

Beucler's sources are moves on this plane. Three move a closure; feature assimilation changes what it is given. A coupling that is shared, like a stencil or a recurrence, lifts the closure up the structure axis; the same coupling with dense weights does not.

(fig-model-stack-four-sources)=
::::{div}
:class: gs-figure

:::{div}
:class: gs-scroll

```{image} ../../../images/lens_model_stack/four_sources-light.svg
:class: gs-only-light
:alt: Beucler and co-authors' four sources of added value as moves. Feature assimilation changes the inputs. Functional representation moves right. Spatial and temporal connectivity move right, and also up when the new couplings are shared, as in a convolution or recurrence.
```

```{image} ../../../images/lens_model_stack/four_sources-dark.svg
:class: gs-only-dark
:alt: Beucler and co-authors' four sources of added value as moves. Feature assimilation changes the inputs. Functional representation moves right. Spatial and temporal connectivity move right, and also up when the new couplings are shared, as in a convolution or recurrence.
```
:::

:::{div}
:class: gs-figcap
The four sources of added value from {cite:t}`beucler2025pareto` as moves. Three move a model on the plane; feature assimilation changes what it is given. A coupling that is shared (a convolution, a recurrence) also lifts the model up the structure axis; the same coupling with dense weights does not.
:::
::::

(model-stack-process-law-the-front-what-each-dial-bought)=
## The front: what each dial bought

{cite:t}`beucler2025pareto` score a hierarchy of models by error and complexity (trainable parameters, and the number of inputs) and keep the ones no other model beats on both. Walking that front from simple to complex attributes each gain to one source; once a model is sparse enough to read, it says something about the process. In their cloud-cover case, {cite:t}`grundner2024` distilled the front into an equation with 11 trainable parameters at R² = 0.94, about what the neural networks reached.

(fig-model-stack-pareto-front)=
::::{div}
:class: gs-figure

:::{div}
:class: gs-scroll

```{image} ../../../images/lens_model_stack/pareto_front-light.svg
:class: gs-only-light
:alt: A Pareto front of error against cost. A baseline is cheap and inaccurate; each added source lowers the error and raises the cost; the most flexible model sets the ceiling; a distilled model sits near the ceiling at a fraction of the cost; dominated models sit above the front.
```

```{image} ../../../images/lens_model_stack/pareto_front-dark.svg
:class: gs-only-dark
:alt: A Pareto front of error against cost. A baseline is cheap and inaccurate; each added source lowers the error and raises the cost; the most flexible model sets the ceiling; a distilled model sits near the ceiling at a fraction of the cost; dominated models sit above the front.
```
:::

:::{div}
:class: gs-figcap
The Pareto front as the scoring rule, illustrative. Each step adds one source and is scored against the same reference; a distilled model with structure put back can sit near the ceiling at a fraction of its cost, and moves the front; the gap ΔE is what the structure cost.
:::
::::

For a closure in the stack, the same rule in four steps:

**Fix the reference.** The subgrid tendency $\gvect{\Pi}$ from a fine run, scored offline. Then the coarse model with the closure run forward against the coarse-grained fine run, scored online, because a closure that fits $\vect{s}$ can still drift or blow up in a rollout.

**Set the ceiling** with the freest closure, `NeuralTendency`: how small can the error get with this many fine runs?

**Turn one dial at a time** from the baseline, scoring each rung on the same cases. The dial that buys the drop names what the unresolved process needs.

**Distil.** Put structure back (a stress form, a sign, a sparse equation) and report the error it costs against the cost and readability it buys. Stop at the knee.

(model-stack-process-law-failures-and-maximum-entropy-at-this-level)=
## Failures and maximum entropy at this level

A process law is **over-constrained** when its form is wrong at this scale: a down-gradient diffusion where the unresolved eddies also push energy back up to the resolved scales, or a deterministic coefficient where the subgrid state is genuinely random. It is **under-constrained** when it is freer than the data: a `NeuralTendency` fitted to a few fine runs that matches $\vect{s}$ offline and is unstable online.

Gupta's maximum-entropy rule says how much form to impose: only what the physics justifies. His example is a flux $Y = K X$ down a gradient $X$. Mass balance needs $0 \le K \le 1$; larger gradients give larger fluxes, which asks only that $Y = K X$ never decreases with $X$. Gupta also takes $K$ itself never to decrease with $X$, which is a further assumption: $Y = X / (1 + X)$ grows with $X$ while its $K = 1 / (1 + X)$ falls. Mass balance and the monotone flux are the form; the monotone $K$ in the figure is that further choice. `LearnedViscosity` is the same move in the stack: it imposes the stress form and $\nu \ge 0$, and learns the rest. Gupta's third fact, that $K$ is random because conditions inside an element vary unseen, is the uncertainty level's job, on the $H_\text{UN}$ page.

(fig-model-stack-flux-three-ways)=
::::{div}
:class: gs-figure

:::{div}
:class: gs-scroll

```{image} ../../../images/lens_model_stack/flux_three_ways-light.svg
:class: gs-only-light
:alt: Three ways to write a flux Y = K X. Deterministic: one curve K of X. Maximum entropy: many random curves that obey 0 to 1 and never decrease. Free: any curve, including ones that leave 0 to 1 or decrease.
```

```{image} ../../../images/lens_model_stack/flux_three_ways-dark.svg
:class: gs-only-dark
:alt: Three ways to write a flux Y = K X. Deterministic: one curve K of X. Maximum entropy: many random curves that obey 0 to 1 and never decrease. Free: any curve, including ones that leave 0 to 1 or decrease.
```
:::

:::{div}
:class: gs-figcap
Gupta's maximum-entropy parameterization of a flux Y = K X, drawn qualitatively. Mass balance needs 0 ≤ Y ≤ X, so 0 ≤ K ≤ 1; larger gradients give larger fluxes, so K does not decrease; heterogeneity below the element scale leaves K random. The middle panel keeps exactly those three facts and nothing else.
:::
::::

(model-stack-process-law-the-running-examples)=
## The running examples

(model-stack-process-law-example-the-eddy-closure-for-sea-surface-height)=
### Example: the eddy closure for sea-surface height

*The subgrid flux of potential vorticity in QG*

QG at 1/4° does not resolve the smaller eddies, and the parameterization adds their effect on potential vorticity. Written as the model anatomy, the 1.5-layer model keeps five parts and switches the rest off:

*The eddy closure, as the model anatomy*

$$
\begin{aligned} \partial_t q &= \underbrace{-J(\psi, q)}_{f} + \underbrace{p(q; \gvect{\theta})}_{\text{closure}} + \underbrace{s(\vect{u}; \vect{w})}_{\text{wind}} && \text{drift} \\ q_t &\sim p(q_t \mid q_{t-1}, \vect{u}, \gvect{\theta}, \vect{w}) && \text{transition} \\ 0 &= \nabla^2 \psi - \psi / L_d^2 + \beta y - q && \text{constraint } g \\ \psi &= 0 \text{ on } \partial \Omega && \text{boundary } B \\ q(0) &= q_0 \sim p(q_0) && \text{initial state} \\ \vect{y}_t &\sim p(\vect{y}_t \mid \mat{H} \eta(\psi_t), \gvect{\theta}) && \text{observation} \end{aligned}
$$

**What is switched off, and why.** No memory ($K = 0$): rungs 0 to 5 read only the present, and rung 6 is where the closure takes part of the memory back. The transition is the QG step itself for strong-constraint 4D-Var, or a distribution around it for weak constraint, of which an additive Gaussian model error is the usual example. The observation is a likelihood centred on the SSH the tracks sample, of which a Gaussian along-track error is the usual example. The wind enters as a source $s$, the curl of the stress over the layer depth, only because the architecture has one active layer; with a resolved surface it is a boundary condition, as in "When the parts do not add". PV inversion is the constraint $g$, which turns $q$ into the streamfunction $\psi$; the walls of the closed box are the boundary; SSH $\eta$ is proportional to $\psi$ and the observation operator $\mat{H}$ samples it along the tracks. Nothing is coupled: the wind is given.

The target is the subgrid tendency of a 1/12° run coarse-grained to 1/4° (both resolutions illustrative).

| Rung | Parameterization $p$ | Dial turned | In the stack |
|---|---|---|---|
| 0 | none | the baseline | — |
| 1 | $\kappa \nabla^2 q$ | a constant on a stencil | `HarmonicDiffusion` |
| 2 | $-\kappa_4 \nabla^4 q$ | spatial: scale-selective | `BiharmonicDiffusion` |
| 3 | $\nabla \cdot (\kappa(\Vert\nabla q\Vert) \nabla q)$ | functional: a flow-dependent coefficient | the `Smagorinsky` pattern on $q$ |
| 4 | a network on $(q_i, \psi_i)$ at the cell | functional, learned, local | `NeuralTendency` |
| 5 | a network on a 5×5 stencil | spatial | `NeuralTendency` with a CNN |
| 6 | the same, on steps $t-L$ to $t$: the memory part, folded into $p$ | temporal | not yet |
| + | any rung, with SST as an input | feature assimilation | — |

(model-stack-process-law-example-the-dispersion-widths-of-a-methane-plume)=
### Example: the dispersion widths of a methane plume

*$\sigma_y$ and $\sigma_z$ in the Gaussian plume and puffs*

**From the model anatomy to the plume.** The state is the concentration $c$, with $x$, $y$ and $z$ here the downwind, crosswind and vertical coordinates. The Gaussian plume is the model anatomy after eight assumptions, one or two per line:

:::{prf:assumption} A1 · Advection by a given wind
:label: asm-model-stack-process-law-1

$f = -U \partial_x c$, with the wind $U$ forcing, not state.
:::

:::{prf:assumption} A2 · Turbulent diffusion as the closure
:label: asm-model-stack-process-law-2

$p = \partial_y (\kappa_y \partial_y c) + \partial_z (\kappa_z \partial_z c)$, the closure this page is about.
:::

:::{prf:assumption} A3 · A point source
:label: asm-model-stack-process-law-3

$s = Q \delta(\vect{r} - \vect{r}_\text{src})$, with the rate $Q$ among the source parameters $\vect{w}$.
:::

:::{prf:assumption} A4 · No memory, no noise
:label: asm-model-stack-process-law-4

$K = 0$, and the transition puts all its mass on the solve; there is no constraint line.
:::

:::{prf:assumption} A5 · A reflecting ground
:label: asm-model-stack-process-law-5

$\partial_z c = 0$ at $z = 0$, and $c \to 0$ far away, as the boundary line.
:::

:::{prf:assumption} A6 · Steady
:label: asm-model-stack-process-law-6

$\partial_t c = 0$, so the initial-state line drops out.
:::

:::{prf:assumption} A7 · Slender
:label: asm-model-stack-process-law-7

Diffusion along the wind is neglected beside advection.
:::

:::{prf:assumption} A8 · A column per pixel
:label: asm-model-stack-process-law-8

The observation operator $h$ integrates $c$ over height in each pixel, so $h$ is linear.
:::

**The result.** A1 to A7 make the equation linear in $c$ with $Q$ as its only forcing, so $c$ is linear in $Q$; with A8, $h(c)$ is too. The likelihood is centred on $Q \vect{g}$, with $\vect{g} = h(c) / Q$ the plume shape per unit emission. With a constant $\kappa_y$, the crosswind width is

*The closure, become a width: A1, A2, A6, A7 and a constant $\kappa_y$*

$$
\sigma_y^2(x) = \frac{2 \kappa_y x}{U}
$$

Add A9, a Gaussian, additive error, as one example of the likelihood, and the observation is the overview's $\vect{y} = Q \vect{g} + \gvect{\varepsilon}$. The closure has not gone; it has become the widths, and every rung of the ladder below replaces that one line.

The Gaussian plume's whole process law is two widths, $\sigma_y(x)$ and $\sigma_z(x)$, growing with distance downwind. The target is the spread of plumes simulated by LES, the f_K of the model axis.

| Rung | Widths | Dial turned | In the stack |
|---|---|---|---|
| 0 | a table by stability class A to F | the baseline | `calculate_pg_dispersion` |
| 1 | fitted curves per class | functional | `calculate_briggs_dispersion_xyz` |
| 2 | from measured turbulence, $\sigma(z)$ and $\tau_L(z)$ | feature assimilation: the wind's variance, not a class | `TurbulenceModel` (tracerax) |
| 3 | a learned function of those features and the wind's recent history | functional and temporal | not yet |
| 4 | a symbolic fit to rung 3 | distillation: structure put back | not yet |

Rung 2 is a different kind of step from the others: it replaces the stability class, which is an architecture decision (classes are architecture, as the lens page says), with a measured input. A process-law page has to say when a rung leaves its level.

(model-stack-process-law-from-the-data-side)=
## From the data side

**On [the game of dependencies](#model-stack-data-first), this level arrives with the dynamic move.** Once the game conditions each state on the last, $p(\vect{z}_t \mid \vect{z}_{t-1}, \gvect{\theta})$, it needs a transition, and a statistician writes the whole drift as one map: an autoregression, a Gaussian process in the state, a network. The physicist splits that map into a resolved part and a closure, by a sum or inside an operator. Read from the data side, a closure is the part of the transition the physics could not write, and the four dials on this page are the four ways the statistician's map could be made richer.

(model-stack-process-law-where-this-page-meets-the-other-lenses)=
## Where this page meets the other lenses

**With the conservation laws, on symmetries.** A symmetry is a law of the system and lives on the [conservation page](#model-stack-conservation); a closure keeps it by being equivariant, so a learned closure that rotates with the flow need not learn the rotation from data.

**Scientific ML**, Part I (bases, kernels, networks) for what a learned $p$ is built from, and Part IV (hybrid models) for training it inside the solved model.

**Numerical methods**, Part II, for the stencils a closure reads.

**The lens page's own [step 3, estimate the process forms](#lens-mathematical-modelling-revise-process)**, for inferring $H_\text{PP}$ from data. Inference stays there, as you asked.
