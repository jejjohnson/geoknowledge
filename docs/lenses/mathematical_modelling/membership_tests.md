---
title: "Which level? Membership tests for the four stacks"
subtitle: "GeoStack · lens 3 · the four stacks"
short_title: "Membership tests"
description: "One test per tier and one per level of the four stacks, then seven awkward cases (4DVarNet, stochastic closures, latent emulators, hybrids, learned corrections to a coarse solve, GP emulators, EnKF against 4D-Var and NUTS) sorted by them."
label: "membership-tests"
date: "2026-12-20"
---

+++ {"part": "abstract"}

Where does a component belong? This page gives one test per tier (Spec, Execute, Replace) and one per level of the [model stack](#model-stack), the [inference stack](#inference-stack) and the [evaluation stack](#evaluation-stack), in the spirit of `sesmax-param`'s two questions for a term (does it read the state, and is its form ours to choose?). Then it runs seven awkward cases through them. Five sort cleanly once they are split into their parts; two show a boundary that depends on what a component is doing rather than what it is, and they are flagged.

+++

(membership-tests-the-tier-test)=
## The tier test

(fig-model-stack-tier-test)=
::::{div}
:class: gs-figure

:::{div}
:class: gs-scroll

```{image} ../../images/lens_model_stack/tier_test-light.svg
:class: gs-only-light
:alt: The tier test as three questions. First: does it stand in for a solve, trained once on that solve's outputs and scored against it? Yes: Replace. No: second question, with unlimited compute at use time, would changing it still change the answer? Yes: Spec. No: Execute. Inside Spec, a third question: is it about the system (the model stack), about what we ask of the data (the inference stack), about how we judge the result (the evaluation stack), or about what we do with the belief (the decision stack).
```

```{image} ../../images/lens_model_stack/tier_test-dark.svg
:class: gs-only-dark
:alt: The tier test as three questions. First: does it stand in for a solve, trained once on that solve's outputs and scored against it? Yes: Replace. No: second question, with unlimited compute at use time, would changing it still change the answer? Yes: Spec. No: Execute. Inside Spec, a third question: is it about the system (the model stack), about what we ask of the data (the inference stack), about how we judge the result (the evaluation stack), or about what we do with the belief (the decision stack).
```
:::

:::{div}
:class: gs-figcap
The tier test, drawn generically. Question ① takes out what learns to skip a solve; ② separates what defines the answer from what computes it; ③ says which stack a Spec item belongs to.
:::
::::

**Replace is asked about first, because it fools the second question.** An emulator's error does not shrink if we give it more compute when we use it, so on question ② alone it would look like Spec. That is half right: the emulator is a hypothesis again, and it is scored like one. But what it is scored against is the solve it replaced, not the data, and that is what question ① asks.

**Question ② is the infinite-compute test.** Imagine unlimited compute at use time: more iterations, more ensemble members, a finer time step, longer chains. What still changes the answer under that limit is a commitment, so it is Spec. What stops mattering in the limit only decided how close and how fast we got there, so it is Execute. The test also tells us what each tier is scored against: Spec against data (through the evidence), Execute against the exact answer of its Spec, Replace against the Execute it stands in for.

**Question ③ splits Spec into the four stacks.** A statement about the system (what it conserves, how it is laid out, its laws, what we do not know about it) belongs to the model stack. A statement about what we ask of the data (which unknowns, judged how, kept in what shape) belongs to the inference stack. A statement about how we judge the result (which quantity, under which condition, against which reference, by which metric, attributed to which level) belongs to the evaluation stack. A statement about what is done with the belief (what is valued, which factor an action enters, how much of the belief a plan carries) belongs to the decision stack.

(membership-tests-the-level-tests)=
## The level tests

Each level is tested given the ones above it, in the same order as the stacks, from what to how. The last column says where a near miss goes instead. The knowledge base keeps these tests with each level in `kb/core/levels.yaml`, and a strategy says which levels it passes with its `places` field.

(membership-tests-the-model-stack)=
### The model stack

| Level | Belongs here if… | Near miss, and where it goes |
|---|---|---|
| $H_\text{CL}$ | it would hold for every closure, grid and parameter value we would consider | a conservation law that only one closure respects: that closure's property, so $H_\text{PP}$ |
| $H_\text{SA}$ | it decides what the state is: which of the quantities $H_\text{CL}$ admits are carried as prognostic variables, on which cells, at which times, and over which index a parameter is allowed to vary | the time step: a choice of the solve unless the process lives at that step, so Execute |
| $H_\text{PP}$ | `sesmax-param`'s two questions: it reads the state, and its form is ours to choose | a term that reads the state but whose form is fixed by $H_\text{CL}$ (advection): $f$, not $p$ |
| $H_\text{UN}$ | it is a distribution over something we chose not to pin down | the shape of a state-dependent amplitude: a deterministic form, so $H_\text{PP}$ |
| model solve | it fails question ②: its error goes to zero as $\Delta t$ and $\Delta x$ shrink, measured against the equations above | a correction that survives the limit: it is modelling physics, so $H_\text{PP}$ |
| emulator | it passes question ①: trained on runs of the model solve, and keeps the Spec of what it replaced | a learned model that changes the Spec (a coarser grid with a learned closure): a new rung of Spec, not Replace ([learned corrections](#membership-tests-learned-corrections)) |

(membership-tests-the-inference-stack)=
### The inference stack

| Level | Belongs here if… | Near miss, and where it goes |
|---|---|---|
| target | it sits to the left of the bar: the data are asked to inform it, rather than it being fixed | a parameter fixed at a value tuned elsewhere: model Spec, at the level that holds it |
| score | it is the function of a candidate and the data that says how good the candidate is | the noise covariance inside it: written down by $H_\text{UN}$, read by the score |
| approximation | it passes question ②: it says which family the answer lives in, and unlimited compute would not change that family | the ensemble size or the chain length: these vanish in the limit, so Execute |
| inference solve | it fails question ②: more compute brings the answer closer to the one the approximation defines | a fixed number of learned steps: they do not converge to anything, so Replace |
| amortized | it passes question ①: trained once on simulated pairs, scored against the posterior the solve would give | a learned warm start the solve then refines: Execute keeps the last word, so it is part of the solve |

(membership-tests-the-evaluation-stack)=
### The evaluation stack

| Level | Belongs here if… | Near miss, and where it goes |
|---|---|---|
| quantity | it is the functional of the answer that the verdict rests on | the quantity the inference fitted: that is the target, which the quantity is defined against |
| condition | it says which cases are drawn, and how far they are from the training ones | the number of cases: it vanishes in the limit, so Execute |
| reference | it says what the answer is held against, and how that errs, fixed before the scores are run | a reference made by the method's own model: still a reference, but the inverse crime, so only the computation is scored |
| metric | it says, per case, what counts as wrong | the loss the model was trained on: the inference stack's score, even when it is the same function |
| attribution | it says how the verdict is split across the levels of the model stack, fixed before the scores are run | the maximum-entropy rule it uses as a probe: a rule for building a level, so model Spec, $H_\text{UN}$ |
| evaluation solve | it fails question ②: more test cases bring the estimate closer to the score its Spec defines | a fixed short rollout used in place of a long one: Replace |
| proxy | it passes the first half of question ①: it stands in for the evaluation solve and is scored against it, by rank agreement | an offline score used as the verdict itself, with no check against the online one: then it is a metric choice, so Spec |

**The proxy only half meets question ①.** An offline score is chosen, not trained, so this is the one tier where the test strains. A learned critic meets it in full.

(membership-tests-the-decision-stack)=
### The decision stack

| Level | Belongs here if… | Near miss, and where it goes |
|---|---|---|
| utility | it is the cost a plan minimises: the stage cost, the horizon, the discount and the risk measure | the score that judges a policy after the fact: an evaluation metric, even when it is the same function |
| action | it is chosen by us, from the belief, and it enters the cost, the observation, the parameters or the transition | an input we are given and cannot choose (the wind, a reanalysis): the model stack's forcing $\vect{u}$ |
| planning approximation | it passes question ②: it says what stands in for planning over beliefs, and unlimited compute at plan time would not change that | the depth of the search or the number of sampled futures: these vanish in the limit, so Execute |
| planning solve | it fails question ②: more compute brings the plan closer to the one the approximation defines | a fixed map from belief to action used without search: Replace |
| learned policy | it passes question ①: trained once on simulated loops, scored by regret against the planner it replaced | a learned value estimate inside a search that still decides: the search keeps the last word, so it is part of the solve |

(membership-tests-the-hard-cases)=
## The hard cases

Each case is run through the three questions, then the level tests. The verdict says where it lands and whether the sort was clean.

(membership-tests-4dvarnet)=
### 4DVarNet

**It lands in three places at once.** The learned prior (`vardax` `BilinAEPrior2D` and kin) states what a plausible field looks like, so on question ② it is Spec: a learned term in the score, standing where a background covariance would. The learned descent (`GradModulator`) runs a fixed number of steps and is trained against reference fields, not against the minimum of its own cost; more steps do not converge to anything it defines, so by the solve test's near miss it is Replace. Its approximation is a point.

**Flag: the parts are not separable after training.** The prior and the solver are trained together, end to end, so the prior is only defined through the solver that uses it. The tests sort the components, but a wrong answer from 4DVarNet cannot be blamed on Spec or on Replace from the outside. That is the general price of end-to-end training.

(membership-tests-stochastic-closures-hpp-or-hun)=
### Stochastic closures: $H_\text{PP}$ or $H_\text{UN}$?

**Split by what is random.** A stochastic closure has a drift and an amplitude that read the state, and a noise that does not. The drift and the form of the amplitude pass the $H_\text{PP}$ test (they read the state, their form is ours); the distribution of the noise passes the $H_\text{UN}$ test. In `sesmax-param` the split already exists: a closure such as `LearnedViscosity` sits in $p$, and `ModelError` with its separable prior sits in the transition of the model anatomy, as the spread around the drift. Gupta's random flux $K \sim p(K \mid X)$ splits the same way: the constraints (mass balance, $0 \le K \le 1$, and a flux $K X$ that never decreases with $X$) are $H_\text{PP}$, the distribution over the curves that obey them is $H_\text{UN}$. Gupta's further choice, a $K$ that itself never decreases, is a stronger $H_\text{PP}$ form, as the [process-law page](#model-stack-process-law-failures-and-maximum-entropy-at-this-level) says.

**Clean, with one convention.** The rule is "every deterministic form is $H_\text{PP}$, every distribution is $H_\text{UN}$". A multiplicative noise therefore has its amplitude function on one level and its randomness on the other. That is a convention rather than a discovery, and it is the one these pages keep.

(membership-tests-learned-coarse-graining-hsa-or-replace)=
### Learned coarse-graining: $H_\text{SA}$ or Replace?

**Ask whether the Spec changed.** A learned restriction from a fine grid to a coarse one decides what the state is, so it is $H_\text{SA}$. A coarse model with a closure trained on the subgrid residual of fine runs (`sesmax_param.residual`) is a new $H_\text{SA}$ plus a new $H_\text{PP}$, solved by a verified solver: it is a new rung of Spec, even though its training data are simulations. Training on simulations does not make something Replace; standing in for a solve while keeping its Spec does.

**Flag: the latent emulator is both.** An encoder to a latent space, a learned step there, and a decoder back is a learned $H_\text{SA}$ (the encoder) wrapped around an emulator (the step). If the latent step is scored only against the fine solve, the whole thing is Replace; if the latent step is a law we solve and verify, it is Spec plus Execute. The tests sort it, but only once we know how it is scored, which the architecture alone does not say.

(membership-tests-hybrid-physics-and-neural-closures)=
### Hybrid physics and neural closures

**Clean: the network is $p$, the physics is $f$.** In the drift of the [model anatomy](#model-stack-data-first-the-general-form-the-model-anatomy) with only $f$ and $p$ on, $\partial_t \vect{x} = f(\vect{x}) + p(\vect{x}; \gvect{\theta})$, with $p$ a network (`NeuralTendency`), the network reads the state and its form is ours, so it is $H_\text{PP}$; the resolved dynamics are $H_\text{CL}$ and $H_\text{SA}$; the solve is still Execute. Training it online, through the solver, is an inference problem: target $\gvect{\theta}$ (learning or bilevel), a score over trajectories, a solve through the adjoint.

**Two near misses the tests catch.** A constraint built into the network so that every closure conserves a quantity [@beucler2021constraints] passes the $H_\text{CL}$ test, not $H_\text{PP}$. And a learned correction inside a scheme splits three ways, by [the rule below](#membership-tests-learned-corrections).

(membership-tests-learned-corrections)=
### Learned corrections to a coarse solve

**Ask what survives refinement, and what the correction is scored against.** A network added to each step of a coarse solver can land in three places, and one rule sorts them:

| A learned correction $\hat{c}$ added to a coarse step that… | Lands in | What it is |
|---|---|---|
| vanishes as $\Delta t, \Delta x \to 0$: it fixes the scheme's own error | Execute | the solve's learnable version |
| keeps the same Spec and is trained to track the fine solve of that Spec | Replace | a hybrid emulator |
| stands in for physics a coarser architecture never holds | $H_\text{PP}$ | a new closure, a new rung of Spec |

**Clean, once the Spec is named.** A correction that makes a coarser grid track a finer run, as in {cite:t}`kochkov2021`, changes the architecture, so it is the third case: a closure, scored like one. A correction that lets a long step on the same grid mimic many short ones is the second. One that only repairs truncation error is the first. The [solve](#model-stack-solve) and [emulator](#model-stack-emulator) pages use this rule.

(membership-tests-gp-emulators-and-exact-inference)=
### GP emulators and exact inference

**The GP is Replace; its variance becomes part of the score.** A GP trained on simulator runs and used in place of the solve passes question ①. Its predictive variance is new uncertainty that neither stack's Spec had: it adds to the noise model, so the score's covariance becomes $\gmat{\Sigma}_\varepsilon + \gmat{\Sigma}_\text{emu}(\gvect{\theta})$ [@kennedy2001]. That is an arrow from the model stack's Replace tier into the inference stack's score, and the [emulator page](#model-stack-emulator) draws it.

**Flag: "exact again" needs a condition.** The cost plane has a route where an emulator makes inference exact again. The tests show when that is true. A GP emulator gives a Gaussian likelihood at every $\gvect{\theta}$, but if $\gvect{\theta}$ enters it nonlinearly the posterior over $\gvect{\theta}$ is still not Gaussian, so the approximation level is unchanged. Exactness comes back only where the unknowns enter linearly: a linear emulator, or the methane case where $Q$ multiplies an emulated footprint $\hat{\vect{g}}$. The emulator page's [plume example](#model-stack-emulator-example-a-methane-plume) carries that condition, and drops it the moment the footprint's own error is carried.

(membership-tests-enkf-4d-var-and-nuts)=
### EnKF, 4D-Var and NUTS

| Level | 4D-Var | EnKF | NUTS |
|---|---|---|---|
| target | the initial state of a window, $p(\vect{x}_0 \mid \vect{y}_{1:T})$ | each state as it comes, $p(\vect{x}_t \mid \vect{y}_{1:t})$ | whatever is asked, often $\gvect{\theta}$ (for the plume, $Q$) |
| score | a Gaussian misfit with a background term | the same Gaussian misfit, one step at a time | any differentiable log density |
| approximation | a point (MAP), and a Laplace Gaussian at it | a Gaussian, through a linear update | none in the limit: samples converge to the posterior |
| solve | Gauss–Newton with the adjoint | a Monte Carlo ensemble, no adjoint | Hamiltonian moves with gradients |

**Clean, and it shows the target differs too.** 4D-Var and the EnKF differ at every level but the score, and NUTS can read that same score. Under question ②, 4D-Var with unlimited iterations still gives a point and a Gaussian at it, and the EnKF with unlimited members still gives the linear update, so both carry an approximation; NUTS with unlimited draws gives the posterior. The EnKF and 4D-Var also ask for different targets, a filter against a window, which the usual "ensemble or variational" framing hides.

**Flag: inflation does two jobs.** Covariance inflation in an ensemble filter fixes the collapse of a finite ensemble, which vanishes with more members (Execute), and it also stands in for model error, which does not (it is $H_\text{UN}$ in disguise). The tests sort it by the job it is doing in a given system, not by its name. Localisation splits the same way, by what happens in the limit: a taper relaxed as the ensemble grows only repairs sampling error and is Execute, while a fixed taper kept however many members there are changes the answer, so it is a commitment of the approximation, Spec.
