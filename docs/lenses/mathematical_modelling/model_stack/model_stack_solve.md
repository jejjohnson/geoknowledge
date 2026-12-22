---
title: "The solve"
subtitle: "GeoStack · lens 3 · the model stack"
short_title: "The solve"
description: "The Execute tier of the model stack: running the model the four rungs wrote down; what the solve cuts short, how its error is held, then their cross product, then the same run backwards, then sea-surface height and a methane plume, there and back."
label: "model-stack-solve"
date: "2026-12-22"
---

+++ {"part": "abstract"}

The solve runs the model that the four rungs of [Gupta's hypothesis ladder](#model-stack-theory-first) wrote down. It is not a rung: a scheme is judged against the equations, not against the world. This page writes the solve as an operator (PDESolve, ODESolve, SDESolve), and then asks two questions on their own: what the solve cuts short, and how the error is held. Then it crosses them, tests the choices on a toy atmosphere, runs the model backwards for its gradient, and takes sea-surface height and a methane plume through the solve and back.

+++

(model-stack-solve-where-it-sits)=
## Where the solve starts

**The four rungs end with an equation, and a computer cannot run it.** It can add and multiply a finite number of numbers. So the time derivative becomes a step, the gradient becomes a difference between two cells, and the solution we get is not quite the solution of what we wrote. Let $\vect{x}(t) \in \mathbb{R}^{D_x}$ be the exact solution of the model we wrote, and $\hat{\vect{x}}_t \in \mathbb{R}^{D_x}$ what the computer returns. For one observation $y$ with observation operator $h$, the misfit has two parts:

*The misfit of the model, and the misfit of its solve*

$$
\begin{aligned} d &= y - h(\hat{\vect{x}}_t) && \text{what we see} \\ &= y - h(\vect{x}(t)) && \text{the model is wrong} \\ &+ h(\vect{x}(t)) - h(\hat{\vect{x}}_t) && \text{the solve is wrong} \end{aligned}
$$ (eq-model-stack-solve-misfit)

The first part belongs to the four rungs, and only data can show it. The second has nothing to do with the ocean. We can make it as small as we like by paying more, and we can measure it without a single observation, by running the same equations again with a finer step.

This is why the solve is not a hypothesis, and why it should be the easiest part of a model to trust. In practice we see only the sum $d$. An error of the solve that nobody measured is blamed on a closure, or absorbed by a parameter. Most of this page is about telling the two apart.

:::::::{figure}
:label: fig-model-stack-solve-questions
:class: gs-figure
:no-subfigures:

::::::{grid} 1
:::::{div}
:class: gs-flow gs-flow-levels gs-mm-ladder

:::{div}
:class: gs-flow-title
What the solve cuts short · then how the error is held
:::

::::{div}
:class: gs-mm-rungs

:::{div}
:class: gs-step gs-step-physics
<span class="gs-name">The step</span>{span .gs-tags .gs-lvl}`$\Delta t$`<span class="gs-q">from ODESolve to a run: time moves in jumps</span><span class="gs-q">too long: it blows up, or it is quietly late</span>
:::

:::{div}
:class: gs-arrow
<span class="gs-arrow-label">the model asks for more</span>
:::

:::{div}
:class: gs-step gs-step-physics
<span class="gs-name">The derivative</span>{span .gs-tags .gs-lvl}`$\Delta x$`<span class="gs-q">from PDESolve to ODESolve: a gradient read from a few cells</span><span class="gs-q">too coarse: eddies fade, or fall behind</span>
:::

:::{div}
:class: gs-arrow
:::

:::{div}
:class: gs-step gs-step-physics
<span class="gs-name">The inner solve</span>{span .gs-tags .gs-lvl}`$N_k$`<span class="gs-q">an equation inside each step, solved by sweeps</span><span class="gs-q">too few: the largest scales are not finished</span>
:::

:::{div}
:class: gs-arrow
:::

:::{div}
:class: gs-step gs-step-physics
<span class="gs-name">The draws</span>{span .gs-tags .gs-lvl}`$N_e$`<span class="gs-q">a distribution carried by a few members</span><span class="gs-q">too few: the spread itself is noisy</span>
:::

:::{div}
:class: gs-arrow
:::

:::{div}
:class: gs-step gs-step-fit gs-step-dashed
<span class="gs-name">How the error is held</span>{span .gs-tags .gs-lvl}`$\hat{\vect{x}}_t - \vect{x}(t)$`<span class="gs-q">kept small, unable to blow up, keeping a property, measured as it runs</span><span class="gs-q">push it below the model's error, then stop</span>
:::

<span class="gs-mm-loop"><span class="gs-mm-loop-lab">refine the solve, and see if the misfit moves</span></span>
::::
:::::
::::::

The solve, drawn conceptually: four things it cuts short, and how the error is held. A misfit that moves when only the solve is refined was never about the ocean. The [same choices in the stack's libraries](#model-stack-solve-the-ladder-in-the-stack) are further down.
:::::::

(model-stack-solve-the-solve-as-an-operator)=
## The solve as an operator

Before we cut anything, let us name the thing that is computed. A solve is a map: it takes an equation, a state to start from, a first time and a last time, and it returns the state at the last time. For the ocean the state is a field $x(\vect{s}, t)$, with a value at every place $\vect{s}$, and the equation is a partial differential equation:

*The model we wrote is a PDESolve*

$$
\begin{aligned} \partial_t x &= \mathcal{F}[x; \gvect{\theta}] && \text{the equation, with its boundaries} \\ x(\cdot, t_1) &= \op{PDESolve}(\mathcal{F}, x(\cdot, t_0), t_0, t_1; \gvect{\theta}) && \text{a field in, a field out} \end{aligned}
$$ (eq-model-stack-solve-pdesolve)

The tendency $\mathcal{F}$ is an operator, because it takes derivatives in space: to know $\partial_t x$ here we need $x$ around here. Now we keep only $D_x$ values, one per cell, in a vector $\vect{x}_t \in \mathbb{R}^{D_x}$, and replace each derivative in space by differences between cells. Then $\mathcal{F}$ becomes an ordinary function $F: \mathbb{R}^{D_x} \to \mathbb{R}^{D_x}$, and what is left is an ordinary differential equation, a large one:

*On a grid, it becomes an ODESolve*

$$
\begin{aligned} \frac{\mathrm{d} \vect{x}}{\mathrm{d} t} &= F(\vect{x}; \gvect{\theta}) && \text{one equation per cell} \\ \vect{x}_{t_1} &= \op{ODESolve}(F, \vect{x}_{t_0}, t_0, t_1; \gvect{\theta}) && \text{a vector in, a vector out} \end{aligned}
$$ (eq-model-stack-solve-odesolve)

This is called the method of lines, and it is what nearly every ocean model does. So the PDE is not another kind of solver in the code. It is the same ODESolve, with an $F$ that knows about neighbours. (The forcing $\vect{u}$ is inside $\mathcal{F}$ and $F$, to keep the lines short.)

On this page, ODESolve without a subscript is the exact answer, and a subscript names the scheme that approximates it. A scheme only knows how to take one step, $\mathcal{M}_{\Delta t}$, so the whole run is that step applied $n$ times:

*In a computer, it is one step, many times*

$$
\begin{aligned} \op{ODESolve}_\text{RK4}(F, \vect{x}_{t_0}, t_0, t_1; \gvect{\theta}) &= (\mathcal{M}_{\Delta t} \circ \dots \circ \mathcal{M}_{\Delta t})(\vect{x}_{t_0}) && n \text{ times} \\ n &= \frac{t_1 - t_0}{\Delta t} && \text{the number of steps} \end{aligned}
$$ (eq-model-stack-solve-steps)

:::{figure}
:label: fig-model-stack-solve-operators
:no-subfigures:

```{image} ../../../images/lens_model_stack/solve_operators-light.svg
:class: gs-only-light
:alt: Three solves in a row. The equation we wrote is a PDESolve, which returns a field with a value at every point. Cutting the derivative, with a cell size, turns it into an ODESolve on a grid, which returns a vector with one value per cell. Cutting the step turns that into an ODESolve with a named scheme, here RK4, which is n steps.
```

```{image} ../../../images/lens_model_stack/solve_operators-dark.svg
:class: gs-only-dark
:alt: Three solves in a row. The equation we wrote is a PDESolve, which returns a field with a value at every point. Cutting the derivative, with a cell size, turns it into an ODESolve on a grid, which returns a vector with one value per cell. Cutting the step turns that into an ODESolve with a named scheme, here RK4, which is n steps.
```

From the equation to the computer, drawn generically. Each red arrow is a cut, and each cut has a size that we can refine.
:::

If the transition has a spread, there is noise in the equation, and the solve returns one random path instead of one answer:

*With noise, it is an SDESolve*

$$
\begin{aligned} \mathrm{d} \vect{x} &= F(\vect{x}; \gvect{\theta}) \mathrm{d}t + \mat{L} \mathrm{d}\vect{b} && \text{drift and noise} \\ \vect{x}_{t_1} &= \op{SDESolve}(F, \mat{L}, \vect{x}_{t_0}, t_0, t_1; \gvect{\theta}) && \text{one draw per call} \end{aligned}
$$ (eq-model-stack-solve-sdesolve)

with $\vect{b} \in \mathbb{R}^{D_w}$ a Brownian motion and $\mat{L} \in \mathbb{R}^{D_x \times D_w}$ the noise rate. With $\mat{L} = \mat{0}$ it is ODESolve again.

Which of them a model needs was decided on the rungs above. The [architecture](#model-stack-architecture) chose what the state is, and that settles most of it:

| The model | The state | What is run |
|---|---|---|
| a steady Gaussian plume | none | a formula, no solve |
| a train of puffs, released at $\vect{s}_0$ at the times $t_k$ | the centre of each puff, $\vect{s}_k(t) \in \mathbb{R}^2$ | $\op{ODESolve}(\vect{v}, \vect{s}_0, t_k, t)$, one per puff |
| the [toy atmosphere](#model-stack-process-law-the-forms-on-one-graph) | eight numbers | $\op{ODESolve}(F, \vect{x}_{t_0}, t_0, t_1; \gvect{\theta})$ |
| a plume on a grid | the methane column $c(\vect{s}, t)$ | $\op{PDESolve}(\mathcal{F}, c(\cdot, t_0), t_0, t_1; \gvect{\theta})$ |
| a quasi-geostrophic ocean | the potential vorticity $q(\vect{s}, t)$ | $\op{PDESolve}(\mathcal{F}, q(\cdot, t_0), t_0, t_1; \gvect{\theta})$ |
| the same ocean, when the step may err | the same | $\op{SDESolve}(F, \mat{L}, \vect{q}_{t_0}, t_0, t_1; \gvect{\theta})$, on the grid |

The toy is an ODE from the start, so it has no $\Delta x$ to refine. The two PDEs have both cuts, and this is where the trouble in the two examples below comes from.

(model-stack-solve-what-it-cuts-short)=
## What the solve cuts short

The derivative takes us from PDESolve to ODESolve, and the step from there to something a computer can run. Two more cuts sit inside: an equation to solve at every step, and the number of paths we draw. Each cut has a size, and the error goes to zero with it. By the [membership tests](#membership-tests) that is what makes it a part of the solve. If the error does not go away when we pay more, it is an assumption, and it belongs to a rung.

The cheapest solve cuts nothing. A Gaussian plume is a formula, and running it is one evaluation. Everything below starts when there is no formula.

(model-stack-solve-the-step)=
### The step

The tendency $F$ holds everything the rungs wrote (dynamics, closure and sources), and a scheme $\mathcal{M}_{\Delta t}$ takes the state from one time to the next. The simplest one, forward Euler, holds the tendency fixed over the step:

*One step, and what is left after many*

$$
\begin{aligned} \mathcal{M}_{\Delta t}(\vect{x}) &\approx \op{ODESolve}(F, \vect{x}, t, t + \Delta t; \gvect{\theta}) && \text{one step of any scheme} \\ \mathcal{M}_{\Delta t}(\vect{x}) &= \vect{x} + \Delta t F(\vect{x}) && \text{forward Euler} \\ \Vert \hat{\vect{x}}_t - \vect{x}(t) \Vert &= \mathcal{O}(\Delta t^q) && \text{the error at a fixed time } t \end{aligned}
$$ (eq-model-stack-solve-step)

The number $q$ is the order of the scheme. Euler has $q = 1$, so half the step gives half the error. The classical Runge–Kutta scheme (RK4) evaluates the tendency four times per step and has $q = 4$, so half the step gives a sixteenth.

This step is not the one of the [architecture](#model-stack-architecture), which chose the times at which the state is held. The solver takes as many small steps in between as it needs.

(model-stack-solve-stability-the-step-the-grid-allows)=
**There is also a limit.** An explicit scheme only looks at neighbouring cells, so nothing in the model may cross more than about one cell per step. This is the condition of {cite:t}`courant1928`. Diffusion has a limit of its own. With $v$ the fastest speed, $\nu$ the diffusivity and $\Delta x$ the grid spacing:

*The longest step an explicit scheme can take*

$$
\begin{aligned} \Delta t &\le C \frac{\Delta x}{v} && \text{advection} \\ \Delta t &\le C' \frac{\Delta x^2}{\nu} && \text{diffusion} \end{aligned}
$$ (eq-model-stack-solve-cfl)

where $C$ and $C'$ are numbers of order one or less that depend on the scheme. For an ocean model at 1/4° (cells of 25 km), the fastest thing is a surface gravity wave, which travels at 200 $\mathrm{m\ s^{-1}}$ over 4 km of water and allows a step of about two minutes. A quasi-geostrophic model has no such wave. Its limit is set by the currents, and for 1 $\mathrm{m\ s^{-1}}$ it is about seven hours. We removed those waves on the [conservation rung](#model-stack-conservation) for a physical reason, and here we collect the reward. It also explains why resolution is so expensive: with half the spacing we need half the step, so a map costs eight times more.

(model-stack-solve-the-derivative)=
### The derivative

A gradient is a limit, and a grid has no limit, only neighbours. Take a tracer $q$ (say the potential vorticity) carried by a current $v > 0$ along a line $s$ of cells. We can read the gradient on both sides of the cell, or only on the side the flow comes from:

*Two ways to read a gradient, and what each one really solves*

$$
\begin{aligned} v \frac{q_{i+1} - q_{i-1}}{2 \Delta x} &\approx v \partial_s q && \text{centred} \\ &+ \frac{v \Delta x^2}{6} \partial_s^3 q && \text{and waves that travel too slowly} \\ v \frac{q_i - q_{i-1}}{\Delta x} &\approx v \partial_s q && \text{upwind} \\ &- \frac{v \Delta x}{2} \partial_s^2 q && \text{and a diffusion nobody asked for} \end{aligned}
$$ (eq-model-stack-solve-modified)

The extra terms come from a Taylor expansion. They are worth more attention than the order of the scheme, because they tell us how the error will *look*. The upwind scheme does not solve the advection equation with a small error. It solves, very well, an advection equation with an extra diffusivity $\nu_\text{num} = v \Delta x / 2$. In a current of 20 $\mathrm{cm\ s^{-1}}$ on cells of 25 km this is 2500 $\mathrm{m^2\ s^{-1}}$, more than three times the 730 that the [process-law page](#model-stack-process-law-example-the-eddy-closure-for-sea-surface-height) rejected because it killed the eddies.

:::{figure}
:label: fig-model-stack-solve-eddy
:no-subfigures:

```{image} ../../../images/lens_model_stack/solve_eddy-light.svg
:class: gs-only-light
:alt: A section through an eddy after a current has carried it for ten days, for four schemes. First-order upwind leaves it 40 percent lower and much wider. The centred scheme keeps most of its height, leaves it about 20 km behind, and makes a trough of the wrong sign in its wake. Third order loses 7 percent, and fifth order lies on the exact curve.
```

```{image} ../../../images/lens_model_stack/solve_eddy-dark.svg
:class: gs-only-dark
:alt: A section through an eddy after a current has carried it for ten days, for four schemes. First-order upwind leaves it 40 percent lower and much wider. The centred scheme keeps most of its height, leaves it about 20 km behind, and makes a trough of the wrong sign in its wake. Third order loses 7 percent, and fifth order lies on the exact curve.
```

One eddy, about 100 km across, after a current of 20 $\mathrm{cm\ s^{-1}}$ has carried it for ten days over cells of 25 km. The equation is the same for every curve and says that the eddy should not change. Computed, with an exact step in time.
:::

**So one scheme damps, and the other one lags.** The first looks like a closure that is too strong. The second looks like a missing depth or a wrong current, and it leaves a trough in its wake that no process put there. Reading more cells helps both. With third order the eddy keeps 93% of its height, and with fifth order 98%.

(model-stack-solve-the-inner-solve)=
### The inner solve

Some steps contain an equation. In a quasi-geostrophic model we carry the potential vorticity $q$, but the current comes from the streamfunction $\psi$, and to get one from the other we must solve

*The equation inside each step*

$$
\nabla^2 \psi - \frac{\psi}{L_d^2} = q
$$ (eq-model-stack-solve-elliptic)

with $L_d$ the deformation radius ($q$ is here the anomaly, without the planetary part). Every cell of $\psi$ depends on every cell of $q$, so the solver has to pass information across the whole basin.

A simple iteration (Jacobi) passes it one cell per sweep. On a square of 120 by 120 cells with $L_d = 40$ km, 50 sweeps reduce the error a hundred times, because the second term forgets anything further away than a few $L_d$. Without that term (the depth-averaged flow) it takes 13,400 sweeps, and on a grid three times finer, 120,900. If we stop early, the small eddies are right and the largest gyres are not. A direct solve (a sine transform on a rectangle) or a multigrid method avoids this, by working on all scales at once.

The digits are cut short too. A number in single precision has seven of them, so adding a very small step to a large state loses the end of the step. This is rarely what limits a model, but we will see it in the runs.

(model-stack-solve-the-draws)=
### The draws

When the [transition has a spread](#model-stack-uncertainty-the-step), the solve has to carry a distribution, and usually it does so with $N_e$ members. The error of a mean falls like $1 / \sqrt{N_e}$, so 40 members leave 16% of the spread as noise, and half of that costs four times as many. Localisation and inflation, in the [inference stack](#inference-stack-solve), are there because this cut is hard to make smaller.

The noise also has to know the step. The simplest scheme for an SDESolve is Euler–Maruyama:

*One step of an SDESolve*

$$
\begin{aligned} \hat{\vect{x}}_{t + \Delta t} &= \hat{\vect{x}}_t + \Delta t F(\hat{\vect{x}}_t) && \text{the drift} \\ &+ \sqrt{\Delta t} \mat{L} \vect{z}_t && \text{the noise, } \vect{z}_t \sim \mathcal{N}(\vect{0}, \mat{I}) \end{aligned}
$$ (eq-model-stack-solve-euler-maruyama)

The square root is what makes the spread after a day the same for any step. With $\Delta t$ in its place the noise vanishes as we refine, and the model becomes more certain because the computer is faster. (The Gaussian draws come from the assumption of a white noise, which is a claim of the [uncertainty](#model-stack-uncertainty-noise-and-damping-come-in-pairs) and not of the solve.)

(model-stack-solve-how-the-error-is-held)=
## How the error is held

Now we fix what is cut and ask what we do about it. There are four stops, and they are not exclusive.

**It is kept small.** We take a high order or a fine cut and rely on the error going to zero. This is right for a short run. It promises nothing about what the error looks like while it is not zero.

**It cannot blow up.** An implicit step or a semi-Lagrangian one remains bounded however long it is, and upwind differences do on any grid (within the step limit), where centred ones can explode. This is bought with damping or with a lag, so it is easy to misuse: a scheme that is stable at any step will also run at a step that is far too long, and nothing will complain. Stable does not mean accurate.

**It keeps a property.** The error is there, but some statement holds exactly in spite of it. A finite volume keeps the total. The Jacobian of {cite:t}`arakawa1966` keeps energy and enstrophy, which is why [an ocean model can run for a century](#model-stack-conservation) with it. A limiter creates no new maximum. The property to ask for is one that the [conservation rung](#model-stack-conservation) named, and it is worth more in a long run than another order.

**It is measured as it runs.** Two estimates of different order are compared at every step, and the step is shortened when they disagree. The same can be done with sweeps (stop when the residual is small) and with cells (refine at the front). The error is then a number we chose. The price is that the cost is not known in advance, and that a gradient through the run also passes through these decisions.

(model-stack-solve-the-cross-product)=
## The cross product

:::{figure}
:label: fig-model-stack-solve-grid
:no-subfigures:

```{image} ../../../images/lens_model_stack/solve_grid-light.svg
:class: gs-only-light
:alt: What the solve cuts short against how the error is held. Down, the step, the derivative, the inner solve, the draws. Across, kept small, cannot blow up, keeps a property, measured as it runs. The step: RK4 with a short step; an implicit step; RK3 that adds no new extremes; a step set by its error. The derivative: centred, on more cells; first-order upwind; the Arakawa Jacobian; cells refined where it errs. The inner solve: a fixed number of sweeps; a direct solve; a projection onto no divergence; sweeps until it is small. The draws: 40 members; noise that scales with the step; members with the exact mean; draws until the mean settles.
```

```{image} ../../../images/lens_model_stack/solve_grid-dark.svg
:class: gs-only-dark
:alt: What the solve cuts short against how the error is held. Down, the step, the derivative, the inner solve, the draws. Across, kept small, cannot blow up, keeps a property, measured as it runs. The step: RK4 with a short step; an implicit step; RK3 that adds no new extremes; a step set by its error. The derivative: centred, on more cells; first-order upwind; the Arakawa Jacobian; cells refined where it errs. The inner solve: a fixed number of sweeps; a direct solve; a projection onto no divergence; sweeps until it is small. The draws: 40 members; noise that scales with the step; members with the exact mean; draws until the mean settles.
```

What the solve cuts short (down) against how its error is held (across), drawn generically. A code picks one cell or more in every row. The orange cells have a counterpart in the runs of this page.
:::

**One rule fills the grid: push the error of the solve well below the error of the model, and then stop.** Above that line we do not know what we are testing. Far below it, we pay for digits of a wrong equation. To use the rule we need both numbers, and we rarely look at them together.

(model-stack-solve-the-front-error-against-cost)=
### How accurate is accurate enough?

The toy atmosphere of the [process-law page](#model-stack-process-law-the-forms-on-one-graph) lets us look [@lorenz1996]. It has eight slow variables, closed with a cubic, and we know the truth from the full model with its fast variables. So we can measure the error of the model (coarse equations solved perfectly, against the truth) and the error of the solve (the same equations with a real step, against the perfect one).

:::{figure}
:label: fig-model-stack-convergence
:no-subfigures:

```{image} ../../../images/lens_model_stack/solve_work-light.svg
:class: gs-only-light
:alt: The error of four time steppers after half a time unit of the toy atmosphere, against the number of tendency evaluations, on logarithmic axes. Each falls along a straight line, steeper for a higher order. A horizontal line marks the error of the model itself, 14 percent of the climate's spread. In single precision RK4 stops falling near one part in a million.
```

```{image} ../../../images/lens_model_stack/solve_work-dark.svg
:class: gs-only-dark
:alt: The error of four time steppers after half a time unit of the toy atmosphere, against the number of tendency evaluations, on logarithmic axes. Each falls along a straight line, steeper for a higher order. A horizontal line marks the error of the model itself, 14 percent of the climate's spread. In single precision RK4 stops falling near one part in a million.
```

The error of the solve against its work, for four time steppers on the toy atmosphere. The slope of each line is the order of the scheme. The dashed line is what the model gets wrong with a perfect solve. Computed, on synthetic data (800 starts, after half a time unit).
:::

Every line has the slope it should have: 1.1, 2.0, 3.0 and 4.0 between steps of 0.01 and 0.005. This is the **convergence test**, and it is the first thing to run on any solver. A scheme that misses its slope has a bug, and so does one that loses it when a closure is added.

The dashed line is the part that a numerical analysis does not know about. With a perfect solve this model is wrong by 14% of the climate's spread after half a time unit. Let us ask for a solve that is ten times better than that. RK4 needs 32 evaluations of the tendency, RK3 48, the midpoint rule 80, and Euler about 1000. If we continue with RK4 to 400 evaluations, the solve becomes 27,000 times more accurate and the forecast stays at 14%. That computing time belongs to the closure, to more members, or to more cells.

In single precision the line stops at about $7 \times 10^{-7}$, since shorter steps only add more rounding. This is far below the model's error, and it explains why weather models can run in single precision.

There is one warning. This is a forecast of half a time unit. Over a long run, a small error that always has the same sign adds up, and there a scheme that keeps a property is the better choice.

(model-stack-solve-what-it-does-to-a-parameter)=
### What a bad solve does to a parameter

An error of the solve does not stay in the solve. We fit the cubic closure twice, each time through a solver, by asking the coarse model to land on the next state of the true run. One solver is accurate (RK4 with a step of 0.0025) and the other is Euler with a step of 0.0125. Then we run each closure with each solver:

| The closure was fitted through | Run with Euler, coarse | Run with RK4, fine |
|---|---|---|
| Euler, coarse | 28 | 23 |
| RK4, fine | 36 | **14** |

The numbers are errors after half a time unit, in percent of the climate's spread. Look at the first column. With the bad solver, the closure that was fitted through it wins (28 against 36), because it has learned to undo part of Euler's error. This looks like a success and it is a trap. When somebody later installs the good solver, the same closure gives 23, where 14 was available. At $X_k = 15$ it takes out a third more than the closure that was fitted through the good solver. It is no longer a statement about the atmosphere. It is a statement about the atmosphere and Euler.

This happens whenever a parameter is tuned inside a running model, which is the usual way. So a closure should be delivered with the name of its solver, and tuned again when the solver changes.

(model-stack-solve-gradients-and-their-memory)=
## The solve, run backwards

The [inference stack](#inference-stack-solve) needs more than a run. It has a misfit at the end of a window and asks which start would have made it smaller. For this it runs the model backwards. Let $\mat{F}_t \in \mathbb{R}^{D_x \times D_x}$ be the Jacobian of one step at time $t$ (the same one that [carries an error forwards](#eq-model-stack-uncertainty-propagation)), and $\gvect{\lambda}_t \in \mathbb{R}^{D_x}$ the gradient of the misfit with respect to the state at $t$:

*A gradient travels backwards through the transpose*

$$
\begin{aligned} \delta \vect{x}_{t + \Delta t} &= \mat{F}_t \delta \vect{x}_t && \text{forwards: where does a change go?} \\ \gvect{\lambda}_t &= \mat{F}_t^\top \gvect{\lambda}_{t + \Delta t} && \text{backwards: where did a misfit come from?} \end{aligned}
$$ (eq-model-stack-solve-adjoint)

One backward run gives the gradient for every cell of the start, and costs a few times a forward run. This is why 4D-Var is possible at all. There are three things that can go wrong.

**The transpose is not the transpose.** An adjoint written by hand can have a wrong sign in one boundary cell. The optimiser will still go down, only to the wrong place. The dot-product test finds it: for random $\delta \vect{x}$ and $\gvect{\lambda}$, the numbers $\langle \mat{F}_t \delta \vect{x}, \gvect{\lambda} \rangle$ and $\langle \delta \vect{x}, \mat{F}_t^\top \gvect{\lambda} \rangle$ have to agree to the last digits. For the toy's tendency they differ by 4 parts in $10^{15}$.

**It is the gradient of another run.** We can differentiate the scheme, or write the adjoint of the *equations* and then discretise that. The two agree only when the step goes to zero. On the toy, with the midpoint rule, they differ by 3.8% at a step of 0.025 and by 0.23% at 0.00625. The first is the exact gradient of what the computer did, and it is what automatic differentiation gives. The second is one more ODESolve, run from $t_1$ back to $t_0$. It is easier to derive, and it asks the optimiser to minimise one function with the slope of another.

**It needs the past.** $\mat{F}_t$ depends on the state at $t$, and we need the states in reverse order. For the regional map this is nothing. For a global ocean at 1/12° (4320 by 2160 cells, 75 levels and four variables, in double precision) one state is 22 GB, and a window of ten days with a step of five minutes has 2880 of them, or 64 TB. **Checkpointing** stores a few states and runs the model again between them. With $s$ stored states, and each step run again at most $r$ times, one can go back through $\binom{s + r}{s}$ steps [@griewank2000]. So 10 states and 5 repetitions are enough for 3003 steps, and the 64 TB become 220 GB.

There is a cheap alternative, which is to cut the gradient after the last few steps. This does not converge to the right gradient however long we run it, so it is not a cut of the solve. It is a choice, and the inference should know that it was made.

(model-stack-solve-the-whole-rung)=
## The whole solve

In the [model anatomy](#model-stack-data-first-the-general-form-the-model-anatomy) the four rungs own the lines. The solve owns none of them. It turns them into the one line that is run:

*The model anatomy: what the solve does with it*

$$
\begin{aligned} \partial_t \vect{x} &= f(\vect{x}) && \text{drift: resolved dynamics} \\ &+ p(\vect{x}, \vect{x}_{\lt t}, \vect{u}; \gvect{\theta}) && \text{drift: closure} \\ &+ S(\vect{x}, \vect{u}; \vect{w}) && \text{drift: sources} \\ &+ \int_0^t K(\vect{x}(t - \tau), \tau) \mathrm{d}\tau && \text{drift: memory} \\ \vect{x}_t &\sim \underbrace{p(\vect{x}_t \mid \vect{x}_{\lt t}, \vect{u}, \gvect{\theta}, \vect{w})}_{\text{computed here, from the drift}} && \text{transition} \\ c_\text{eq}(\vect{x}) &= \vect{0} && \text{constraints: kept by the scheme} \\ c_\text{ineq}(\vect{x}) &\le \vect{0} && \text{inequalities: kept by the scheme} \\ B(\vect{x}) &= b(\vect{u}) \text{ on } \partial \Omega && \text{boundaries: kept by the scheme} \\ \vect{x}_0 &\sim p(\vect{x}_0) && \text{initial state} \\ \vect{y}_t &\sim p(\vect{y}_t \mid \vect{x}_t, \gvect{\theta}) && \text{observation} \\ (\gvect{\theta}, \vect{w}) &\sim p(\gvect{\theta}, \vect{w}) && \text{parameters} \end{aligned}
$$

This is [the anatomy](#eq-model-stack-anatomy) with its lines annotated, and the symbols are defined there. The error of the solve has no line of its own, so whatever is left of it ends up in the transition. We can leave it there as a small bias, or say it out loud: a probabilistic solver returns a distribution over the solution instead of a point, and it is wider where the step is coarse [@hennig2015].

| The cut | Too coarse | Too fine | The misfit |
|---|---|---|---|
| the step | it explodes, or the phase is late | the forecast no longer changes | grows with the length of the run |
| the derivative | the scheme damps, or lags | cells that no observation can see | is largest for the smallest eddies |
| the inner solve | the largest scales are not finished | digits the next step throws away | is as large as the basin, and smooth |
| the draws | a noisy spread | members that repeat each other | changes when the seed changes |
| the adjoint | the slope of another function | — | the optimiser stops early |

(model-stack-solve-verified-and-recorded-as-verified)=
**The diagnosis is a second run.** Each rung above has a misfit with a face of its own: a pattern, a curve, a wrong size. The solve can borrow any of them, as the eddy showed. So we do not try to recognise it. We change the solve and nothing else, with half the step, or a finer grid with the same closure, and compare the two runs. *If the misfit moves, it was the solve, because nothing in the ocean knows about our step.* If it stays, the solve is cleared and the question goes up the ladder.

Three more tests need no observations either. A manufactured solution (we choose $\vect{x}(t)$, compute the source it needs, and ask the solver to return it) checks the code against a known answer. The invariants of the conservation rung check a long run. And the dot-product test checks the way back. When a strategy of the knowledge base has a `checked` field, it points at such a test, in a repository at a fixed commit.

(model-stack-solve-the-ladder-in-the-stack)=
### The solve in the stack's libraries

| Object | It cuts | The error is | Numbers to set |
|---|---|---|---|
| `integrix.march` `run`, `DiffraxForwardModel` | nothing yet: they are ODESolve | set by the scheme they are given | the scheme, $t_0$, and the steps or $t_1$ |
| `integrix.march` `RK4Classic` | the step | kept small, order 4 | 1: $\Delta t$ |
| `integrix.march` `RK3SSP` | the step | kept small, order 3, and no new extremes | 1: $\Delta t$ |
| `integrix.march` `LeapfrogRAFSolver` | the step | kept small; a filter removes the mode that alternates between steps [@asselin1972] | 2: $\Delta t$, the filter |
| `integrix.march` `IMEX_SSP2` | the step | cannot blow up in the implicit part | 1: $\Delta t$ |
| `integrix.march` `imex_stepsize_controller` | the step | measured as it runs | 2: the tolerances |
| `integrix.march` `SemiLagrangianSolver` | the step and the derivative | cannot blow up | 1: $\Delta t$ |
| `gridax.schemes` `Upwind`, `WENO` | the derivative | kept small, any odd order | 1: the order |
| `gridax` `arakawa_jacobian` | the derivative | keeps energy and enstrophy | 0 |
| `gridax.solvers` `solve_helmholtz_dst` | the inner solve | only rounding | 0 |
| `gridax.solvers` `MultigridSolver` | the inner solve | kept small, on every scale | the cycles and the levels |
| `integrix.march` `ODEFilter` | the step | returned as a spread | the prior and $\Delta t$ |
| `integrix.adjoint` `Checkpointed` | the memory of the way back | none | 1: the states to skip |

`integrix.march` `stable_step` returns the longest step that Euler may take for advection and diffusion together. `sesmax_experiment.monitor` `ConservationDriftMonitor` watches the invariants while a model runs, and `vardax` `assert_adjoint_calibrated` probes an adjoint with random vectors.

(model-stack-solve-where-a-learned-solve-sits)=
**A learned correction** inside a scheme [@um2020solver; @kochkov2021] is a part of the solve only if it vanishes when the step and the grid are refined. If it does not, it has learned something about the ocean and is a closure, or it has learned to imitate the solver and is an [emulator](#model-stack-emulator). The [membership tests](#membership-tests-learned-corrections) draw the lines, and the two-by-two table above shows why they matter.

(model-stack-solve-example-sea-surface-height)=
## Sea-surface height, through the solve and back

**There: a safe choice.** The [process-law page](#model-stack-process-law-example-the-eddy-closure-for-sea-surface-height) left us with a quasi-geostrophic model at 1/4° and a biharmonic closure, chosen because it leaves a 200 km wave with 96% of its height after ten days. Now we run it, one window between two passes at a time:

*The map, from one pass to the next*

$$
\begin{aligned} \mathcal{F}[q; \gvect{\theta}] &= -J(\psi, q) && \text{advection, with } \psi \text{ from the inner solve} \\ &- \nu_4 \nabla^4 q && \text{the closure} \\ &+ S(\vect{u}; \vect{w}) && \text{the wind} \\ q(\cdot, t_1) &= \op{PDESolve}(\mathcal{F}, q(\cdot, t_0), t_0, t_1; \gvect{\theta}) && t_1 = t_0 + 10 \text{ days} \end{aligned}
$$ (eq-model-stack-solve-ssh)

The step is easy, since the currents allow a few hours. For the advection of potential vorticity we take first-order upwind, which behaves well within that limit and never makes a new extreme.

**Back: the eddies are too weak again.** Every eddy has a residual with a single lobe, centred on it and with its sign. We have seen this face before, and it meant that the closure was too strong. So we do what that page taught us and reduce $\nu_4$. We halve it, then set it to zero, and the lobe is still there.

A parameter that has reached zero and still wants to go down is a sign. This time it does not say that the form is wrong, because there is no closure left to have a form. Something else takes the energy out.

So we do the second run. We switch the closure off, keep the equation, and change only how the gradient is read. If the lobe belongs to the ocean it will not move. For a wave of 200 km in a current of 20 $\mathrm{cm\ s^{-1}}$, after the ten days between two passes:

| The gradient is read with | Cells read | Height left at 1/4° | It is behind by | Height left at 1/12° |
|---|---|---|---|---|
| first-order upwind | 2 | 13% | 17 km | 49% |
| centred | 2 | 100% | 17 km | 100% |
| third-order upwind | 4 | 82% | 2 km | 99% |
| fifth-order upwind | 6 | **98%** | 0.3 km | 100% |

It moves. The scheme was taking out 87% of the wave while we were discussing whether the closure should take 4%. The other rows are just as useful:

- **A finer grid is the expensive answer.** At 1/12° the run costs 27 times more, and first-order upwind still loses half of the wave.
- **Centred differences trade one face for another.** The eddies keep their height and fall 17 km behind, so the residual has two lobes of opposite sign. On the [architecture page](#model-stack-architecture-example-a-map-of-sea-surface-height) that was the sign of a missing layer.
- **Third order is also a closure.** Its error is a biharmonic diffusion with $\nu_\text{num} = v \Delta x^3 / 12$, which is $2.6 \times 10^{11}\ \mathrm{m^4\ s^{-1}}$ here. This is almost six times the $\nu_4$ that we chose so carefully. Some models use this on purpose and drop the explicit closure. This is a fair choice, as long as somebody writes it down as one.

The revision is the fifth-order scheme, which reads four more cells and leaves the closure in charge of the damping. In the stack this is `Upwind` with an order of 5, in place of 1. The Arakawa Jacobian is the other candidate. It lags like the centred scheme, since it is one, but it keeps both invariants, so it is the one to use for a long run on a finer grid.

**When to go back up.** We repeat the second run with the new scheme. If fifth and seventh order give the same map, the solve has nothing more to say, and what remains of the lobes belongs to the rungs. Then $\nu_4$ has to be tuned again, because we moved it while the scheme was doing the damping.

(model-stack-solve-example-a-methane-plume)=
## A methane plume, through the solve and back

**There: from a formula to a grid.** We estimate the rate $Q$ of a leak from an image, as on the [uncertainty page](#model-stack-uncertainty-example-the-emission-rate-of-a-methane-plume). So far the plume was a formula and there was nothing to solve. A wind that turns, or a hill, has no formula, so we put the gas on a grid, with cells of 60 m like the pixels, and let the wind carry it:

*The plume on a grid*

$$
\begin{aligned} \partial_t c &= -\vect{v} \cdot \nabla c && \text{carried by the wind} \\ &+ \nu_\text{turb} \nabla^2 c && \text{mixed by the turbulence} \\ &+ Q \delta(\vect{s} - \vect{s}_0) && \text{the leak at } \vect{s}_0 \\ c(\cdot, t_1) &= \op{PDESolve}(\mathcal{F}, c(\cdot, t_0), t_0, t_1; Q, \nu_\text{turb}) && \text{the image at } t_1 \end{aligned}
$$ (eq-model-stack-solve-plume)

with $\mathcal{F}$ the right-hand side of the first three lines, $c$ the column mass of methane, a wind of $U = \Vert \vect{v} \Vert = 5\ \mathrm{m\ s^{-1}}$ and $\nu_\text{turb} = 75\ \mathrm{m^2\ s^{-1}}$, as before. We use first-order upwind, since a concentration should never be negative and this scheme guarantees it. To test it, we keep the wind steady, because then there is an exact solution to compare with.

**Back: the rate follows the wind direction.** Suppose the leak is steady at 1000 $\mathrm{kg\ h^{-1}}$ and that we see it on many days. On days with a westerly the estimate is 1007, and with a south-westerly it is 1197. The speed is the same, and so is the pixel noise. A wrong wind speed would show up against the speed. This residual follows an *angle*, and it repeats every 90 degrees.

:::{figure}
:label: fig-model-stack-solve-angle
:no-subfigures:

```{image} ../../../images/lens_model_stack/solve_angle-light.svg
:class: gs-only-light
:alt: The estimated rate of a leak of 1000 kilograms per hour against the angle between the wind and the grid. With first-order upwind it rises from 1007 when the wind follows the grid to 1197 on the diagonal. With third-order upwind and centred differences it stays within one percent of 1000.
```

```{image} ../../../images/lens_model_stack/solve_angle-dark.svg
:class: gs-only-dark
:alt: The estimated rate of a leak of 1000 kilograms per hour against the angle between the wind and the grid. With first-order upwind it rises from 1007 when the wind follows the grid to 1197 on the diagonal. With third-order upwind and centred differences it stays within one percent of 1000.
```

The rate that each scheme returns for the same steady leak, against the angle between the wind and the grid (cells of 60 m). Computed, on a synthetic plume with a known solution and no noise.
:::

A leak does not know how our grid is oriented. When the wind follows a row of cells, the false diffusion of the upwind scheme acts along the plume, where it does no harm. When the wind crosses the cells at an angle $\varphi$, a part of it acts across:

*The false mixing across the plume*

$$
\nu_\text{num} = \frac{U \Delta x}{2} (\cos \varphi \sin^2 \varphi + \sin \varphi \cos^2 \varphi), \text{ } 0 \le \varphi \le 90^\circ
$$ (eq-model-stack-solve-crosswind)

It is zero at 0° and 106 $\mathrm{m^2\ s^{-1}}$ on the diagonal, more than the turbulence we put in. The plume is then 275 m wide at 1 km instead of 173, and a template that is too wide [returns a rate that is too large](#eq-model-stack-architecture-class-switch).

The cheap revision is again a parameter. We could lower $\nu_\text{turb}$ to make room for the false mixing. On the diagonal even zero is not low enough, since 106 is already more than 75, and on the other days the plume would become too narrow. One value cannot serve two wind directions.

A 20% error looks harmless beside the [34% that the wind and the surface gave us](#fig-model-stack-uncertainty-pixels). But that error changes sign from day to day, and five passes took it to 15%. This one is never negative. If the wind visits all the angles equally, the average is 14% too high, however many days we wait.

| The revision | Rate on the diagonal | Unknowns |
|---|---|---|
| first-order upwind, 60 m | 1197 | the reference |
| first-order upwind, 20 m | 1094 | 9 times more |
| third-order upwind, 60 m | **1004** | the same |
| centred, 60 m | 993 | the same, and negative gas (up to 1.3% of the peak) |

Third order wins easily here. It can also go slightly negative on coarser cells (2% of the peak at 120 m), and a limiter prevents that. The other way out is to turn the grid with the wind, or to follow the gas instead of the cells, as the puffs of [the ladder page](#model-stack-theory-first-a-methane-plume) do. They have no grid to be diagonal to.

**When to go back up.** If the rate still follows the angle after the scheme is changed, look at the ground. Valleys have directions too, and then the residual is about the wind field, which is a question for the [architecture](#model-stack-architecture) and not for the solver.

(model-stack-solve-from-the-data-side)=
## Where the solve meets the game

**The [game of dependencies](#model-stack-data-first) meets the solve in its [dynamic move](#model-stack-data-first-dynamic).** Once each state is conditioned on the one before, somebody has to compute the next one, and a run is one draw through the factorisation, from the first state to the last. A statistician who learns the transition $p(\vect{x}_t \mid \vect{x}_{t-1})$ from data at daily steps has no $\Delta t$ to refine, and so no convergence test: the step is a part of the hypothesis. That is the practical difference between a model that is solved and one that is only stepped. Reading the data's transition as the solution of an equation gives us back the second run, and with it a way of telling a wrong model from a wrong computation.

(model-stack-solve-where-this-page-meets-the-other-levels)=
## Where the solve meets the other levels

**The [conservation laws](#model-stack-conservation) choose the scheme.** They name what must survive the cut, and they also decide which fast waves are left to limit the step.

**The [architecture](#model-stack-architecture) shares its grid with the solve.** Refining the grid changes the elements as well as the derivative, so the closure has to change too. This is why the second run keeps the closure fixed, or switches it off.

**The [process law](#model-stack-process-law) is tuned to its scheme**, whether or not anybody says so.

**The [uncertainty](#model-stack-uncertainty) should not be paying for the solve.** An error of the step that is really a bias of the scheme has the same sign every time, and widening a spread does not remove it.

**[The emulator](#model-stack-emulator)** learns from runs of the solve, false diffusion included, and cannot be better than they are.

**In the inference stack, this page is the inner loop.** The [inference solve](#inference-stack-solve) looks for the $\vect{x}_{t_0}$ or the $\gvect{\theta}$ that fits the data, and to try one it calls ODESolve. Every iteration costs one run forwards and, for a gradient, one backwards. The [execute loop](#execute-loop) multiplies them.
