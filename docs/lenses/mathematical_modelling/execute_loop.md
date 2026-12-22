---
title: "The execute loop"
subtitle: "GeoStack · lens 3 · the four stacks"
short_title: "The execute loop"
description: "The three Execute tiers nested: an evaluation runs M estimates, each estimate runs N model solves, so cost is a product; wall two is that loop, and there are four ways out."
label: "execute-loop"
date: "2026-12-20"
---

+++ {"part": "abstract"}

Each stack has an Execute tier, a solve that runs every time, and the first three are nested: the evaluation solve runs the inference solve once per test case, and the inference solve runs the [model solve](#model-stack-solve) once per iteration, so their costs multiply. This page says why that product is wall ② of the [cost plane](#lens-mathematical-modelling-six), and how each way out of it is a change at one tier of one stack: keep both solves, emulate the model, cheapen the inference, or amortize it. When the result is acted on, the [decision stack](#decision-stack)'s planning solve adds a ring between the evaluation and the inference.

+++

(execute-loop-three-nested-loops)=
## Three nested loops

:::{figure}
:label: fig-model-stack-nested-loops
:no-subfigures:

```{image} ../../images/lens_model_stack/nested_loops-light.svg
:class: gs-only-light
:alt: Three nested loops. The evaluation solve runs M test cases. Each test case runs the inference solve, which takes N iterations. Each iteration runs the model solve forward and its adjoint backward. One evaluated design point costs about M times N forward and adjoint runs.
```

```{image} ../../images/lens_model_stack/nested_loops-dark.svg
:class: gs-only-dark
:alt: Three nested loops. The evaluation solve runs M test cases. Each test case runs the inference solve, which takes N iterations. Each iteration runs the model solve forward and its adjoint backward. One evaluated design point costs about M times N forward and adjoint runs.
```

The three Execute tiers, nested, drawn generically. Evaluating one design point runs $M$ estimates, each estimate runs $N$ iterations, and each iteration runs the model forward and, for a gradient method, backward. One design point costs about $M \times N$ forward and adjoint runs: the emulator shrinks each run, amortizing removes $N$, and a proxy removes most of $M$.
:::

**One evaluated design point costs a product of three counts.** M test cases, each one estimate; N iterations per estimate; one forward and one adjoint run of the model per iteration. The inner two are the loop this page is about, because they are what every single estimate pays. The outer one is why benchmarks are expensive, and why the [evaluation stack](#evaluation-stack) has a Replace tier of its own.

(execute-loop-the-decision-loop)=
## A fourth ring: the decision

**Acting on the result puts the planning solve between the evaluation and the inference.** To choose an action, the [planning solve](#decision-stack-solve) imagines K futures, and in each it updates the belief on an observation it might see: one estimate per future. Judging a policy runs it in closed loop over M scenarios of T steps each. The order of the calls becomes evaluation ⊃ decision ⊃ inference ⊃ model, and the cost of one evaluated policy is about M × T × K × N forward and adjoint runs.

**Each Replace tier still removes one factor.** The [emulator](#model-stack-emulator) makes each of the N runs cheap, the [amortized posterior](#inference-stack-amortized) removes N, and the [learned policy](#decision-stack-policy) removes K, usually the largest. A policy on the data, learned end to end, removes both K and N at once, which is the decision-side version of the amortized bypass.

(execute-loop-the-inner-loop)=
## The inner loop

:::{figure}
:label: fig-model-stack-execute-loop
:no-subfigures:

```{image} ../../images/lens_model_stack/execute_loop-light.svg
:class: gs-only-light
:alt: The execute loop. The inference solve proposes unknowns, the model solve runs forward, the score compares with the data, and for a gradient method the adjoint runs backward. The loop repeats N times, so one estimate costs N times a forward and an adjoint run.
```

```{image} ../../images/lens_model_stack/execute_loop-dark.svg
:class: gs-only-dark
:alt: The execute loop. The inference solve proposes unknowns, the model solve runs forward, the score compares with the data, and for a gradient method the adjoint runs backward. The loop repeats N times, so one estimate costs N times a forward and an adjoint run.
```

The execute loop, drawn generically. A gradient method runs the model forward and its adjoint backward on every iteration; an ensemble method or a derivative-free sampler runs the model forward many times instead. One estimate costs about $N$ forward and adjoint runs.
:::

**One iteration runs the whole model.** The inference solve proposes the unknowns, say an initial state and a parameter. The model solve runs forward through the window. The score compares the predicted observations with the data. For a gradient method, the adjoint runs backward through the same window and returns the gradient, at a cost of the same order as the forward run. Then the inference solve takes a step and the loop starts again.

**One block is the whole model anatomy, run once.** The forward run steps the tendency from the initial state, under the constraints and the boundary conditions, and maps each state through the observation operator to predicted observations; the adjoint runs back through the same parts. What the inference solve proposes are the parts of the [model anatomy](#model-stack-data-first-the-general-form-the-model-anatomy) left unknown: the initial state $\vect{x}_0$, the parameters $\gvect{\theta}$ and $\vect{w}$, and, under a weak constraint, every state along the window, since each step has a spread. The score is the observation line plus the priors, so one pass evaluates the joint $p(\vect{x}_{0:T}, \vect{y}_{1:T}, \gvect{\theta}, \vect{w} \mid \vect{u}_{0:T})$ at one point. Each rung the model climbed on the [assumption ladder](#model-stack-data-first) shows up here as a saving: Markov lets the solve step without a window, and a deterministic transition leaves $\vect{x}_0$ as the only state to infer.

**The cost of one estimate is a product.** It is the number of iterations times the cost of one forward run plus one adjoint run. An ensemble method has no adjoint but runs the model once per member; a sampler runs it, with its gradient, once per proposal, and needs many more proposals than an optimiser needs steps. Whichever solve we pick, the model solve sits inside it.

(execute-loop-wall-is-this-loop)=
## Wall ② is this loop

**The two walls on the [cost plane](#lens-mathematical-modelling-six-climb)'s climb are failures of different tiers.** Wall ① is caused by the model and felt by the [inference stack](#inference-stack)'s Spec: once the model is nonlinear in the unknowns, or its errors are not Gaussian (a choice of $H_\text{PP}$ or $H_\text{UN}$), the exact posterior is gone, and the approximation level has to give something up. Wall ② is an Execute failure of both stacks together: the model has become expensive enough that the loop no longer finishes in the time we have. A richer model raises the cost of every block; a richer approximation raises the number of blocks.

(execute-loop-the-four-ways-out)=
## The four ways out

:::{figure}
:label: fig-model-stack-four-ways-out
:no-subfigures:

```{image} ../../images/lens_model_stack/four_ways_out-light.svg
:class: gs-only-light
:alt: Four ways out of the execute loop, as the cost of one estimate. Keep both solves: many iterations of an expensive forward and adjoint run; the reference. Emulate the model solve: the same iterations, each run cheap. Cheapen the inference solve: fewer iterations or no adjoint, each run still expensive. Amortize: one pass of a learned posterior and no model run, after a one-off training cost.
```

```{image} ../../images/lens_model_stack/four_ways_out-dark.svg
:class: gs-only-dark
:alt: Four ways out of the execute loop, as the cost of one estimate. Keep both solves: many iterations of an expensive forward and adjoint run; the reference. Emulate the model solve: the same iterations, each run cheap. Cheapen the inference solve: fewer iterations or no adjoint, each run still expensive. Amortize: one pass of a learned posterior and no model run, after a one-off training cost.
```

The four ways out of the loop, schematic. Emulating shrinks each block, cheapening the inference shrinks their number, amortizing removes the loop and pays once, offline. The [cost plane](#cost-plane) is these four routes laid on two axes. Each block is one forward-plus-adjoint run and its width is the cost of that run; routes combine, so an emulator inside a cheaper solve is both.
:::

**Keep both solves.** Pay the product. This is the reference every other route is scored against, the oracle of the cost plane: the richest model we trust, with the most thorough inference we can afford once.

**Emulate the model solve.** Use the model stack's Replace tier: $\hat{f}$ makes every block cheap, and the loop runs as before. A whole-step emulator stands in for the drift, the transition, the constraints and the boundaries at once, and only the observation line and the priors stay as they were; a [hybrid](#model-stack-emulator-hybrid-replace-only-the-expensive-part) replaces only the expensive part and keeps the rest. It is now a hypothesis, scored against the solver it replaced, and the inference still has to be done.

**Cheapen the inference solve.** Stay inside the inference stack and move down a rung at the [approximation](#inference-stack-approximation) or the [solve](#inference-stack-solve): a Laplace fit instead of samples, an ensemble instead of an adjoint, fewer iterations from a better start. The model is untouched; the number of blocks shrinks.

**Amortize.** Use the inference stack's Replace tier, the [amortized posterior](#inference-stack-amortized): $q(\vect{x}, \gvect{\theta} \mid \vect{y}; \gvect{\nu})$ is trained once, offline, on simulated pairs, and each new estimate is one pass with no model run at all: it learns the way back from the observation line to the unknown parts of the model anatomy. The loop has been paid for in advance, so every Spec choice of both stacks is baked into it.

**The routes combine, and the cost plane lays them out.** Its rows are the model stack (simple, richer, complex, emulated); its columns are the inference stack (exact, thorough, cheap); amortized is the bypass. An emulator inside a cheaper solve is two routes at once. Amortizing the inverse is not emulating the forward model, as the [scientific ML lens](#lens-scientific-ml-sciml) says: the first removes the loop, the second only makes each pass through it cheap.

**Amortizing pays twice.** It removes N from every estimate, and so from every test case too: simulation-based calibration, which needs a posterior for each of thousands of simulated cases, is affordable only with an amortized posterior.

**Each route is judged by what it buys, not only what it saves.** Cost is one entry in a vector beside in-distribution, out-of-distribution and emergent skill and calibration, and the [evaluation stack](#evaluation-stack) is where that vector is defined.

(execute-loop-the-running-examples-route-by-route)=
## The running examples, route by route

| Route | Sea-surface height | Methane plume |
|---|---|---|
| keep both | a large-ensemble smoother or long chains through the primitive equations: thousands of runs, so only on a few cases | NUTS for $Q$ through the puff model; through LES the loop would not finish |
| emulate the model solve | a learned QG step inside the DA cycle (`pipekit-cycle` `NeuralForward` in a `DACycle`) | a learned footprint inside the inversion (`plumax` `FootprintEmulator`) |
| cheapen the inference solve | 4D-Var with the adjoint of QG (`IncrementalFourDVar`) and a Laplace spread at the analysis (`LaplaceCovariance`); a small-ensemble Kalman smoother (`filterax`) | a Laplace fit on $\log Q$; one least-squares solve when the footprint is fixed |
| amortize | `AmortizedPosterior`; 4DVarNet's learned descent (`FourDVarNet2D`), whose parts the [membership tests](#membership-tests-4dvarnet) sort | a network from an image to $Q$ |
