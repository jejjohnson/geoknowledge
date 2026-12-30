---
title: "The emulator"
subtitle: "GeoStack · lens 3 · the model stack"
short_title: "The emulator"
description: "The Replace tier of the model stack: a learned map that stands in for the solve; what it stands in for, how it earns our trust, then their cross product, then its place in an inference and when it pays, then sea-surface height and a methane plume, there and back."
label: "model-stack-emulator"
date: "2026-12-22"
---

+++ {"part": "abstract"}

The emulator is learned once from runs of [the solve](#model-stack-solve), and then it is called in its place. This page writes the emulator as an operator beside the ODESolve that it replaces, and then asks two questions on their own: what it stands in for, and how it earns our trust. Then it crosses them, tests the choices on a toy atmosphere, puts the emulator inside an inference, counts when it pays, and takes sea-surface height and a methane plume through an emulator and back.

+++

(model-stack-emulator-where-it-sits)=
## Where the emulator starts

**We can have a good model, a good solve, and no time to run it.** A forecast needs one run. An inversion needs hundreds (one or more per iteration), and a posterior needs thousands. This is wall ② of the [cost plane](#lens-mathematical-modelling-six). One way out is to run the solve a number of times in advance, fit a cheap map to those runs, and call the map from then on.

This adds a third part to the misfit of the [solve page](#eq-model-stack-solve-misfit). Let $\vect{x}(t) \in \mathbb{R}^{D_x}$ be the exact solution of the model we wrote, $\hat{\vect{x}}_t$ what the solve returns and $\tilde{\vect{x}}_t$ what the emulator returns. For one observation $y$ with observation operator $h$:

*The misfit, when an emulator is in the loop*

$$
\begin{aligned} d &= y - h(\tilde{\vect{x}}_t) && \text{what we see} \\ &= y - h(\vect{x}(t)) && \text{the model is wrong} \\ &+ h(\vect{x}(t)) - h(\hat{\vect{x}}_t) && \text{the solve is wrong} \\ &+ h(\hat{\vect{x}}_t) - h(\tilde{\vect{x}}_t) && \text{the emulator is wrong} \end{aligned}
$$ (eq-model-stack-emulator-misfit)

The new part differs from the one above it. The error of a solve goes away when we pay more at the moment we use it (a smaller step). The error of an emulator does not: the weights are fixed, and calling it twice returns the same answer. So the emulator is a hypothesis again. However, it is a hypothesis about the *solve* and not about the ocean, and this helps us a lot, because the solve is a thing we own. We can ask it any question, at any time, with no clouds and no noise.

:::::::{figure}
:label: fig-model-stack-emulator-questions
:class: gs-figure
:no-subfigures:

::::::{grid} 1
:::::{div}
:class: gs-flow gs-flow-levels gs-mm-ladder

:::{div}
:class: gs-flow-title
What the emulator stands in for · then how it earns our trust
:::

::::{div}
:class: gs-mm-rungs

:::{div}
:class: gs-step gs-step-physics
<span class="gs-name">A part</span>{span .gs-tags .gs-lvl}`$\hat{c}$`<span class="gs-q">one costly term, inside a solve that still runs</span><span class="gs-q">wrong: it leaks what the solve was keeping</span>
:::

:::{div}
:class: gs-arrow
<span class="gs-arrow-label">more of the solve disappears</span>
:::

:::{div}
:class: gs-step gs-step-physics
<span class="gs-name">A step</span>{span .gs-tags .gs-lvl}`$\hat{\mathcal{M}}_\tau$`<span class="gs-q">many small steps in one call, repeated in a loop</span><span class="gs-q">wrong: it reads its own errors, and drifts</span>
:::

:::{div}
:class: gs-arrow
:::

:::{div}
:class: gs-step gs-step-physics
<span class="gs-name">A run</span>{span .gs-tags .gs-lvl}`$\hat{\mathcal{M}}_T$`<span class="gs-q">from the start to the end in one jump</span><span class="gs-q">wrong: what it cannot predict fades away</span>
:::

:::{div}
:class: gs-arrow
:::

:::{div}
:class: gs-step gs-step-physics
<span class="gs-name">An output</span>{span .gs-tags .gs-lvl}`$\hat{g}$`<span class="gs-q">from the inputs to what we observe, with no state</span><span class="gs-q">wrong: only where nobody ran the solve</span>
:::

:::{div}
:class: gs-arrow
:::

:::{div}
:class: gs-step gs-step-fit gs-step-dashed
<span class="gs-name">How it earns our trust</span>{span .gs-tags .gs-lvl}`$\hat{\vect{x}}_t - \tilde{\vect{x}}_t$`<span class="gs-q">more runs, its own errors, what we already know, a spread</span><span class="gs-q">below the model's error, where it is asked</span>
:::

<span class="gs-mm-loop"><span class="gs-mm-loop-lab">run the solve once, where the emulator was asked</span></span>
::::
:::::
::::::

The emulator, drawn conceptually: four things it can stand in for, and how it earns our trust. A misfit that moves when the solve is put back was never about the ocean. The [same choices in the stack's libraries](#model-stack-emulator-in-the-stack) are further down.
:::::::

(model-stack-emulator-as-an-operator)=
## The emulator as an operator

The solve page ended with an operator: an equation, a start, a first time and a last time go in, and a state comes out. The emulator is another operator with the same output. We fix the length of time $\tau$ that one call covers, and learn the map from the start to the end:

*The solve, and the map that stands in for it*

$$
\begin{aligned} \vect{x}_{t + \tau} &= \op{ODESolve}(F, \vect{x}_t, t, t + \tau; \gvect{\theta}) && \text{the solve} \\ &= (\mathcal{M}_{\Delta t} \circ \dots \circ \mathcal{M}_{\Delta t})(\vect{x}_t) && n = \tau / \Delta t \text{ small steps} \\ \tilde{\vect{x}}_{t + \tau} &= \hat{\mathcal{M}}_\tau(\vect{x}_t, \gvect{\theta}; \gvect{\theta}_\text{emu}) && \text{the emulator, one call} \end{aligned}
$$ (eq-model-stack-emulator-operator)

There are two sets of parameters here, and they should not be confused. The parameters $\gvect{\theta} \in \mathbb{R}^{D_\theta}$ belong to the model (a diffusivity, a wind, an emission rate), and they are *inputs* of the emulator, because an inference will want to change them. The weights $\gvect{\theta}_\text{emu}$ belong to the emulator and say nothing about the ocean. (As before, the forcing $\vect{u}$ is inside $F$. The emulator needs it as an input too if it changes from run to run.)

Look at what is missing from the third line: the tendency $F$. The solve needs the equation every time, and the emulator has only seen what the equation did.

The weights come from $N$ runs of the solve, each with its own start and parameters:

*Training: match the solve, on runs that we choose*

$$
\begin{aligned} (\vect{x}^{(i)}, \gvect{\theta}^{(i)}) &\sim \pi && \text{where we run the solve} \\ \vect{x}_+^{(i)} &\sim p(\vect{x}_{t + \tau} \mid \vect{x}^{(i)}, \gvect{\theta}^{(i)}) && \text{one run from there} \\ \gvect{\theta}_\text{emu}^\star &= \arg\min_{\gvect{\theta}_\text{emu}} \frac{1}{N} \sum_{i=1}^{N} -\log \hat{p}(\vect{x}_+^{(i)} \mid \vect{x}^{(i)}, \gvect{\theta}^{(i)}; \gvect{\theta}_\text{emu}) && \text{the fit} \end{aligned}
$$ (eq-model-stack-emulator-training)

This is written for any distribution. The solve has a transition $p$, which is an SDESolve if there is noise and a single point if there is none, and the emulator has a transition $\hat{p}$ of its own. The fit brings the second close to the first (in the Kullback–Leibler divergence) at the places that $\pi$ visits. It promises nothing anywhere else, and this sentence will come back several times.

If $\hat{p}$ is a Gaussian with a fixed width around $\hat{\mathcal{M}}_\tau$, the loss is the familiar squared error:

*Example: the squared loss*

$$
-\log \hat{p}(\vect{x}_+ \mid \vect{x}, \gvect{\theta}; \gvect{\theta}_\text{emu}) = \frac{1}{2 \sigma^2} \Vert \vect{x}_+ - \hat{\mathcal{M}}_\tau(\vect{x}, \gvect{\theta}; \gvect{\theta}_\text{emu}) \Vert^2 + \text{const}
$$ (eq-model-stack-emulator-squared)

It is used so often that it hardly looks like a choice. It is one: the best answer under it is the *mean* of everything that could happen. We will see what this does to an eddy.

:::{figure}
:label: fig-model-stack-emulator-standin
:no-subfigures:

```{image} ../../../images/lens_model_stack/emulator_standin-light.svg
:class: gs-only-light
:alt: How an emulator is made. The solve is run once from N chosen starts and parameters. The pairs of start and end are used to fit the weights. The emulator, with its weights fixed, is then called thousands of times in place of the solve. A dashed arrow goes back from the emulator to the solve: one more run of the solve, where the emulator was asked, checks it.
```

```{image} ../../../images/lens_model_stack/emulator_standin-dark.svg
:class: gs-only-dark
:alt: How an emulator is made. The solve is run once from N chosen starts and parameters. The pairs of start and end are used to fit the weights. The emulator, with its weights fixed, is then called thousands of times in place of the solve. A dashed arrow goes back from the emulator to the solve: one more run of the solve, where the emulator was asked, checks it.
```

How an emulator is made and used, drawn generically. The solve is paid for once, on the left. The dashed arrow is the check that this page ends with.
:::

(model-stack-emulator-what-it-stands-in-for)=
## What the emulator stands in for

There are four stops, ordered by how much of the solve disappears.

(model-stack-emulator-hybrid-replace-only-the-expensive-part)=
### A part

The solve keeps running, and only one of its pieces is learned. This is called a hybrid:

*One step of a hybrid*

$$
\begin{aligned} \tilde{\vect{x}}_{t + \tau} &= \mathcal{M}_\tau^\text{cheap}(\vect{x}_t; \gvect{\theta}) && \text{a scheme that we can afford} \\ &+ \hat{c}(\vect{x}_t, \gvect{\theta}; \gvect{\theta}_\text{emu}) && \text{what it is missing, learned} \end{aligned}
$$ (eq-model-stack-emulator-hybrid)

The piece can be an operator that takes most of the time (the radiation in an atmosphere model, or the chemistry), or everything that a longer step gets wrong [@um2020solver; @kochkov2021]. The advection, the boundaries and the forcing remain as we wrote them.

There is one trap. What the scheme kept exactly survives only if $\hat{c}$ keeps it too. A free correction can create mass in its first step, and one that is written as the divergence of a flux cannot (the [conservation page](#model-stack-conservation) has the other ways).

A learned piece is not always an emulator. If it copies what the solve would have done, it is one. If it also makes up for scales that the grid cannot hold, then it has changed the model, and it is a [closure](#model-stack-process-law). The [membership tests](#membership-tests-learned-corrections) separate the two.

(model-stack-emulator-a-step)=
### A step

The emulator takes the state from $t$ to $t + \tau$ and is called in a loop, as a scheme would be. The gain is that $\tau$ is not limited by the [longest stable step](#eq-model-stack-solve-cfl), since nothing is being differenced. One call can cover six hours where the solve needs a step of five minutes.

The price is that after the first call the emulator reads its own output. It was trained on states from the solve, and its own states are slightly different, so the second error is made somewhere the training never went.

A variant runs the loop in a smaller space: an encoder compresses the state, the step is taken there, and a decoder brings it back. Linear modes (a reduced-order model) are the oldest version of this. The small space is one more thing that has to be right, because what the encoder drops, the loop cannot bring back.

Sometimes one state is not enough to decide the next. If the emulator sees only a part of what the solve carries (the surface and not the deep ocean, say), then it needs either the missing part or some memory, for the reasons on the [architecture page](#model-stack-architecture).

(model-stack-emulator-a-run)=
### A run

Here $\tau$ is the whole window $T$, and one call goes from the start to the end. There is no loop, so no error feeds itself. But the longer the jump, the less the start decides the end, and the more the answer depends on what the loss does with the part that cannot be known.

(model-stack-emulator-an-output)=
### An output

Often the inference never looks at the state. It wants the image of a plume for a given wind, or the height along a satellite track for a given set of parameters. Then we can learn that map directly:

*From the inputs to what is observed*

$$
\hat{g}(\gvect{\theta}; \gvect{\theta}_\text{emu}) \approx h(\op{ODESolve}(F, \vect{x}_{t_0}, t_0, t_1; \gvect{\theta}))
$$ (eq-model-stack-emulator-output)

This is where the word comes from: a statistician's emulator is a Gaussian process from a few inputs of a computer code to its output [@sacks1989; @ohagan2006]. With a handful of inputs, tens of runs can be enough. If the output is a map with thousands of pixels, one compresses the runs to a few principal components and puts a Gaussian process on each [@higdon2008]. It is the smallest problem of the four, and also the least reusable: change the instrument, and the emulator has to be trained again.

(model-stack-emulator-how-it-earns-trust)=
## How it earns our trust

Now we fix what is replaced, and ask why anybody should believe it. Four answers, and they are not exclusive.

(model-stack-emulator-trained-on-which-runs)=
**It is shown more runs.** The error falls with $N$, until the map is too small to hold any more. *Where* the runs are matters as much as how many there are, and here we have a freedom that is rare in our field. We do not wait for a satellite, we choose the experiment. A space-filling design covers the inputs evenly [@sacks1989]. After that, new runs are best spent where the emulator is asked and is unsure, which in an inversion means near the posterior and not over the whole prior.

(model-stack-emulator-one-step-or-a-rollout)=
**It is shown its own errors.** A loss over one call never shows the emulator the states it will produce itself. If we train through $n$ calls (a rollout), it is punished for errors that grow and forgiven for some that do not. The gradient then runs back through $n$ calls, with the same [memory problem](#model-stack-solve-gradients-and-their-memory) as an adjoint. For an emulator that is called only once, the counterpart is to leave some runs out of the training and predict them.

(model-stack-emulator-keeps-what-we-know)=
**It keeps what we know.** Some statements hold for every run, so there is no need to learn them. Every cell obeys the same rule. A velocity that comes from a streamfunction has no divergence. The resolved dynamics are known. Anything we build into the form is one thing less to learn from data, and it also holds outside the training range, where nothing else does [@beucler2021constraints].

(model-stack-emulator-says-when-it-is-unsure)=
**It says when it is unsure.** It returns a distribution: a Gaussian process has a width, several emulators can disagree, and a generative model draws whole states [@price2025gencast]. There are two different things to be unsure about. The emulator may have seen too few runs, and more runs would cure that. Or the end may really not follow from what it reads, and no number of runs will. A width is also a claim, and it can be as wrong as a mean, so it has to be tested on runs that were left out.

(model-stack-emulator-the-cross-product)=
## The cross product

:::{figure}
:label: fig-model-stack-emulator-grid
:no-subfigures:

```{image} ../../../images/lens_model_stack/emulator_grid-light.svg
:class: gs-only-light
:alt: What the emulator stands in for against how it earns our trust. Down, a part, a step, a run, an output. Across, shown more runs, shown its own errors, keeps what we know, says when it is unsure. A part: states from the whole climate; trained inside the running model; a flux, so nothing is lost; a correction that is drawn. A step: every forcing it may meet; trained on ten steps; the resolved dynamics; twenty emulators that disagree. A run: starts from every season; one day, chained ten times; waves that keep their height; a draw in place of a mean. An output: runs on calm days; tested on the runs left out; the same mass at every wind; a Gaussian process.
```

```{image} ../../../images/lens_model_stack/emulator_grid-dark.svg
:class: gs-only-dark
:alt: What the emulator stands in for against how it earns our trust. Down, a part, a step, a run, an output. Across, shown more runs, shown its own errors, keeps what we know, says when it is unsure. A part: states from the whole climate; trained inside the running model; a flux, so nothing is lost; a correction that is drawn. A step: every forcing it may meet; trained on ten steps; the resolved dynamics; twenty emulators that disagree. A run: starts from every season; one day, chained ten times; waves that keep their height; a draw in place of a mean. An output: runs on calm days; tested on the runs left out; the same mass at every wind; a Gaussian process.
```

What the emulator stands in for (down) against how it earns our trust (across), drawn generically. The orange cells have a counterpart in the runs of this page.
:::

**One rule fills the grid: replace as little as you can afford to, and train it where it will be asked.** The first half is about what can go wrong, because whatever is not replaced cannot be emulated badly. The second is about where it goes wrong.

(model-stack-emulator-how-good-is-good-enough)=
### How good is good enough?

We take the toy atmosphere of the [solve page](#model-stack-solve-the-front-error-against-cost) [@lorenz1996], eight variables with a cubic closure, and emulate its solve. One call covers $\tau = 0.05$ time units, for which the solve takes four RK4 steps. The forcing is an input, and the training runs have forcings between 16 and 22. (This solve is already cheap, so the toy tells us about errors and not about savings.)

We train three emulators. All of them are the same kind of network with one hidden layer, and they differ in what they are told:

- **Told nothing.** Eight numbers and the forcing go in, eight numbers come out.
- **Local, and shared.** Each cell reads its neighbours, and all the cells use the same map.
- **Keeps the dynamics.** A hybrid. One long RK4 step of the resolved tendency is computed as usual, and a local, shared map learns the rest (the closure, and the error of the long step).

:::{figure}
:label: fig-model-stack-emulator-runs
:no-subfigures:

```{image} ../../../images/lens_model_stack/emulator_runs-light.svg
:class: gs-only-light
:alt: The forecast error of three emulators of the toy atmosphere against the number of training states, on logarithmic axes. An emulator that is told nothing needs about 1000 states to get below the error of the model itself, 14 percent of the climate's spread. One that is local and shared by the cells needs about 300. One that keeps the resolved dynamics is at 3 percent with 30 states and reaches about 1 percent.
```

```{image} ../../../images/lens_model_stack/emulator_runs-dark.svg
:class: gs-only-dark
:alt: The forecast error of three emulators of the toy atmosphere against the number of training states, on logarithmic axes. An emulator that is told nothing needs about 1000 states to get below the error of the model itself, 14 percent of the climate's spread. One that is local and shared by the cells needs about 300. One that keeps the resolved dynamics is at 3 percent with 30 states and reaches about 1 percent.
```

The forecast error of three emulators against the number of training states, on the toy atmosphere. The dashed line is what the model itself gets wrong with a perfect solve. Computed, on synthetic data (1000 starts, forcings inside the training range).
:::

The bar is the same as for the solve: this model is wrong by 14% of the climate's spread even with a perfect solve, so we want to be well below that. The emulator that is told nothing needs about 1000 training runs to reach the line, and the local one about 300. The hybrid is at 2.8% with 30 runs and at 1.5% with 100. It is not because the kept part does the job alone. Without the learned part, it is wrong by 75%.

The two others stop near 11%, and more runs do not help. This is the network and not the data. With a hidden layer of 1000 units in place of 300, the one that is told nothing goes down to 3.5% (with all 10,000 states). So a large network with a lot of runs does learn the dynamics that we could have given it, and this is what the big weather emulators do with decades of reanalysis. We rarely have that many runs of our own model.

Then we ask the same three for a forcing of 24, a little outside the training runs:

| The emulator | Forcing 17 | Forcing 20 | Forcing 22, the edge | Forcing 24, outside |
|---|---|---|---|---|
| told nothing | 4.9 | 9.8 | 28 | 77 |
| local, and shared | 5.5 | 12 | 24 | 67 |
| keeps the dynamics | **0.6** | **1.2** | **2.5** | **10** |

The numbers are errors after half a time unit, in percent of the climate's spread. All of them get worse towards the edge and beyond it. The hybrid also does, but it starts so much lower that it is still usable outside.

(model-stack-emulator-trained-on-one-call-or-ten)=
### Trained on one call, or on ten

Next we take a small emulator on purpose (36 weights, a quadratic of the neighbours), so that it cannot fit everything and the loss decides what it gets right. We train it twice on the same 300 starts:

| Trained on | Error of one call | Error after ten calls | Runs that left the climate |
|---|---|---|---|
| one call | **5.6** | 50 | 71 of 1000 |
| ten calls | 7.8 | **36** | 1 of 1000 |
| the solve itself | | | 0 of 1000 |

The second one is worse at the thing the first was trained for, and better at everything we want it for. The last column is a run of 100 time units (2000 calls), after which 7% of the runs of the first emulator had gone to values that the atmosphere never visits. A low one-step error is easy to report, and it says little about this.

(model-stack-emulator-do-they-know)=
### Do they know when they are wrong?

We train the hybrid twenty times, each time with other random inner weights and another resample of 300 states. The mean of the twenty is the prediction, and their disagreement is the spread:

| Forcing | 17 | 20 | 22, the edge | 23 | 24 |
|---|---|---|---|---|---|
| the error of the mean, % | 2.2 | 4.4 | 7.3 | 11 | 17 |
| the spread of the twenty, % | 2.2 | 3.2 | 7.0 | 12 | 21 |

This works well here: the spread grows together with the error, also outside the training range. The reason is that the twenty emulators are free to go in different directions where no run holds them. But it only measures what they do not share. If all twenty have the same wrong form, they will agree with each other and be wrong together, and we will meet a case like this in the methane plume.

(model-stack-emulator-inside-an-inference)=
## The emulator inside an inference

An emulator that forecasts well is not yet one that inverts well. Two more things are needed.

(model-stack-emulator-its-slope)=
### Its slope

A gradient-based inversion never uses the value alone. It asks how the end moves when the start moves, and for an emulator that slope comes for free from automatic differentiation. It is the exact slope of the *emulator*. Nobody trained it to be the slope of the solve.

For the three emulators above (with all the training states) we compute the gradient of a misfit after ten calls with respect to the start, and compare it with the gradient through the solve:

| The emulator | Error of the forecast | Error of the gradient | Its angle to the right one |
|---|---|---|---|
| told nothing | 11% | 32% | 11° |
| local, and shared | 12% | 40% | 12° |
| keeps the dynamics | 1.2% | 3.7% | 1° |

In all three, the gradient is about three times worse than the forecast. An angle of 12° still goes downhill, so an optimiser will move, only not to quite the same place. This is why an emulator that is made for an inference should be scored on its Jacobian as well, and it can also be trained on it, since the adjoint of the solve gives us those slopes.

(model-stack-emulator-its-error-joins-the-score)=
### Its error, in the score

The [score](#model-stack-uncertainty) of an inference contains the transition of the model. If we put $\hat{p}$ in place of $p$ and change nothing else, we are inverting the emulator, and everything it gets wrong is charged to the unknowns. {cite:t}`kennedy2001` gave the remedy for a whole code: the emulator's uncertainty goes into the likelihood, so that the data are not asked to explain it.

*Example: for Gaussian errors, the two covariances add*

$$
\begin{aligned} \vect{x}_{t + \tau} &\sim \mathcal{N}(\hat{\mathcal{M}}_\tau(\vect{x}_t), \gmat{\Sigma}_\text{tot}) && \text{the transition, emulated} \\ \gmat{\Sigma}_\text{tot} &= \gmat{\Sigma}_\eta && \text{the model's own error} \\ &+ \gmat{\Sigma}_\text{emu} && \text{the emulator's, if independent and unbiased} \end{aligned}
$$ (eq-model-stack-emulator-score)

So a strong-constraint 4D-Var, which assumes $\gmat{\Sigma}_\eta = \mat{0}$, is no longer strong when an emulator runs inside it. There is always a $\gmat{\Sigma}_\text{emu}$. Leaving it out does not remove the error, it only removes the place where we could have written it down.

(model-stack-emulator-exact-again)=
### Sometimes, a better inference

There is one case where the emulator also makes the inference simpler. If the unknown enters linearly, and the emulator replaces only what multiplies it, the problem stays linear. For a leak of rate $Q$, with $\hat{\vect{g}} \in \mathbb{R}^{D_y}$ the emulated image of a unit leak, $\vect{y} = Q \hat{\vect{g}} + \gvect{\varepsilon}$, and with Gaussian noise the rate has a closed form. This is the "exact again" branch of the [cost plane](#cost-plane), and we use it below.

(model-stack-emulator-the-front-when-it-pays)=
## When it pays

An emulator is paid for in advance. With $C_\text{solve}$ the cost of the run that one call replaces, $C_\text{emu}$ the cost of the call, and $C_\text{fit}$ the cost of the training:

*The number of calls after which it pays*

$$
\begin{aligned} N_\text{calls} &= \frac{N C_\text{solve} + C_\text{fit}}{C_\text{solve} - C_\text{emu}} && \text{paid, over saved per call} \\ &\approx N && \text{if the fit and the calls are cheap} \end{aligned}
$$ (eq-model-stack-emulator-break-even)

The second line is easy to remember: **an emulator pays after about as many calls as it had training runs.** So the question is not how expensive the solve is, but whether we will ask more questions than we needed to ask for the training.

| | Training runs | Calls | It pays |
|---|---|---|---|
| one forecast | hundreds | 1 | never |
| the rate of a leak, from one image | 16 | 1 per image | from the 17th image |
| a 4D-Var, over ten days | 4000 | about 200 per map | from the 20th map |

(The 200 are 50 iterations, each with one run forwards and a gradient that costs about three more. The numbers are for illustration.) A map every day pays back in three weeks, and a single case study does not. This is also where keeping what we know turns into money, since the three curves of the [figure above](#fig-model-stack-emulator-runs) cross the line at fewer than 30, 300 and 1000 runs.

And the count starts again when the model changes. A new closure, a new grid or a new region means new runs. For the counterpart in the inference stack, the [amortized posterior](#inference-stack-amortized), the arithmetic is the same.

(model-stack-emulator-the-whole-tier)=
## The whole tier

In the [model anatomy](#eq-model-stack-anatomy) the four rungs own the lines, and the solve turns them into a transition. The emulator does not see the lines at all. It learns the result:

*The model anatomy: what is left of it in an emulator*

$$
\begin{aligned} \partial_t \vect{x} &= F(\vect{x}; \gvect{\theta}) && \text{drift: only what a hybrid keeps} \\ \vect{x}_{t + \tau} &\sim \hat{p}(\vect{x}_{t + \tau} \mid \vect{x}_t, \gvect{\theta}; \gvect{\theta}_\text{emu}) && \text{transition: learned here} \\ c_\text{eq}(\vect{x}) &= \vect{0} && \text{constraints: only if built in} \\ c_\text{ineq}(\vect{x}) &\le \vect{0} && \text{inequalities: only if built in} \\ B(\vect{x}) &= b(\vect{u}) \text{ on } \partial \Omega && \text{boundaries: only if built in} \\ \vect{y}_t &\sim p(\vect{y}_t \mid \vect{x}_t, \gvect{\theta}) && \text{observation: unchanged, or inside } \hat{g} \end{aligned}
$$

(model-stack-emulator-failures-at-this-level)=
Each stop has its own way to fail, and leaves its own misfit:

| It stands in for | It fails when | The misfit |
|---|---|---|
| a part | the learned piece leaks | a budget that no longer closes |
| a step | it reads its own errors | grows with the number of calls |
| a run | the end does not follow from the start | is largest for the smallest eddies |
| an output | it is asked where nobody ran the solve | follows an *input*, and starts at the edge of the training runs |

(model-stack-emulator-scored-against-the-solve)=
**The diagnosis is one more run of the solve.** On the solve page we changed the solve and looked at whether the misfit moved. Here we take the place where the emulator was asked (the start or the parameters that the inversion returned), run the real solve from there, and compare. *If the misfit moves, it was the emulator, because nothing in the ocean knows about our training set.* If it does not, the emulator is cleared for that case and we continue with the solve, and then up the ladder.

It costs one run after an inversion that saved hundreds, so there is no excuse for leaving it out. The run is not wasted either. It is a training run, at exactly the place where we need one.

Before the emulator is used at all, some tests on runs it has not seen are due: the error of one call, the error as the calls accumulate, the spectrum, the invariants over a long run, the slope, and the calibration if it returns a spread. The reference is always the solve. Scored against observations, the three parts of the misfit are mixed again, and a good score may only mean that two of them cancel.

(model-stack-emulator-in-the-stack)=
### The emulator in the stack's libraries

| Object | It stands in for | It earns trust by | To choose |
|---|---|---|---|
| `sesmax_param` `NeuralTendency` | a part: a tendency | training inside the running model | the network, the fields it reads |
| `sesmax_param` `LearnedViscosity` | a part: an eddy viscosity | keeping a form: a flux with a positive viscosity | the network |
| `pipekit_cycle` `NeuralForward` | a step | nothing yet: it wraps any learned map as a model | the map, and $\tau$ |
| `pipekit_jax` `Rollout`, `ScanCycle` | the loop around a step | | the number of calls |
| `pipekit_cycle` `LatentMap`, `ReducedOrderModel` | a step, in a smaller space | keeping the leading modes | how many |
| `geonnax` `UNet`, `FNO`, `SFNO`, `CNO` | a step or a run | the same rule in every cell (`SFNO`: on the sphere) | width, depth, modes |
| `pyrox_gp` `SurrogateGP`, `surrogate_fit` | an output: one number | a width that grows away from the runs | the kernel, the design |
| `plumax.lagrangian` `FootprintEmulator` | an output: a footprint | runs of the particle model | the network, the winds |

For the training, `pipekit_train` has `ParameterGrid` and `SimulationDataset` for the runs and `TrainingLoop` for the fit, and `sesmax_core.train` `rollout_loss` trains through many calls. For the tests, `diagnostix` has `isotropic_spectrum`, `crps`, `spread_skill` and `rank_histogram`, `sesmax_experiment.monitor` `ConservationDriftMonitor` watches the invariants, and `plumax.lagrangian` `emulator_relative_error` and `assert_emulator_calibrated` compare the emulated footprints with those of the particle model.

(model-stack-emulator-example-sea-surface-height)=
## Sea-surface height, through an emulator and back

**There: a ten-day jump.** The solve page left us with a quasi-geostrophic model at 1/4° and a fifth-order scheme. It is good, and a 4D-Var calls it hundreds of times per map. So we replace the run between two passes with one call. The emulator reads the map of today and returns the one in ten days:

*The map, from one pass to the next, in one call*

$$
\begin{aligned} q(\cdot, t_1) &= \op{PDESolve}(\mathcal{F}, q(\cdot, t_0), t_0, t_1; \gvect{\theta}) && \text{hundreds of small steps} \\ \tilde{\eta}(\cdot, t_1) &= \hat{\mathcal{M}}_T(\eta(\cdot, t_0); \gvect{\theta}_\text{emu}) && \text{one call, } T = 10 \text{ days} \end{aligned}
$$ (eq-model-stack-emulator-ssh)

with $\eta$ the sea-surface height. The model has two layers, but the satellite sees only the surface, so we give the emulator only the surface. We train it on 4000 runs with a squared loss.

**Back: the eddies are too weak, for the third time.** The residual has a single lobe on every eddy, with its sign. On the [process-law page](#model-stack-process-law-example-the-eddy-closure-for-sea-surface-height) this was the closure, and on the [solve page](#model-stack-solve-example-sea-surface-height) it was the scheme. This time we know what to do first. We run the solve from the same start, and its eddies keep their height. So it is the emulator.

Then we do what one does with a network, and train it on more runs. With 400, 4000 and 40,000 runs, a 200 km wave keeps 73%, 73% and 72% of its height.

An error that does not move when the training set grows a hundred times is not about the amount of data. The emulator has learned exactly what we asked for. The deep layer also carries the eddies, and the surface map does not show it, so two runs with the same surface end with their eddies in different places. The squared loss asks for the mean of them all, and the mean of an eddy in many places is a wide, low eddy. If the position is uncertain by $\sigma_s$ (with a Gaussian spread), a wave of wavelength $\lambda$ keeps

*The height that is left in a mean*

$$
\exp\left( -\frac{1}{2} \left( \frac{2 \pi \sigma_s}{\lambda} \right)^2 \right)
$$ (eq-model-stack-emulator-fade)

In our example the deep current varies by 3 $\mathrm{cm\ s^{-1}}$ from run to run, which over ten days is $\sigma_s = 26$ km. The formula gives 72% at 200 km and 27% at 100 km. The same has been seen in the first machine-learned weather models, which lose the smaller scales that a physical model keeps [@bonavita2024].

:::{figure}
:label: fig-model-stack-emulator-fade
:no-subfigures:

```{image} ../../../images/lens_model_stack/emulator_fade-light.svg
:class: gs-only-light
:alt: The height that an emulated sea-surface height map keeps after ten days, over the height in the solve, against the wavelength. One jump of ten days keeps 92 percent at 400 km, 73 percent at 200 km and 28 percent at 100 km. Ten jumps of one day keep 88 percent at 100 km and nearly everything above. A draw keeps the height at every wavelength.
```

```{image} ../../../images/lens_model_stack/emulator_fade-dark.svg
:class: gs-only-dark
:alt: The height that an emulated sea-surface height map keeps after ten days, over the height in the solve, against the wavelength. One jump of ten days keeps 92 percent at 400 km, 73 percent at 200 km and 28 percent at 100 km. Ten jumps of one day keep 88 percent at 100 km and nearly everything above. A draw keeps the height at every wavelength.
```

The height that each emulator leaves in a map after ten days, over the height in the solve. Computed, on synthetic maps along a line, with emulators fitted to 4000 runs.
:::

We can revise it in three ways:

| The revision | Height left at 200 km | At 100 km | Error of the map |
|---|---|---|---|
| one jump of ten days | 73% | 28% | **43%** |
| ten jumps of one day | 97% | 88% | 45% |
| a draw, in place of the mean | 100% | 100% | 60% |
| yesterday's map as a second input | 100% | 100% | 0 |

- **Shorter jumps keep the eddies.** In one day the position is uncertain by only 2.6 km, so almost nothing fades. But look at the last column. The eddies now have the right height and are in a slightly wrong place, and the error of the map goes *up*. If we choose by the error alone, we choose the faded map. This is why we also look at the spectrum.
- **A draw is honest and has the largest error.** Each draw is a map that the solve could have returned, and its error is $\sqrt{2}$ times that of the mean, because it is one guess against another. Many draws give both: their mean is the faded map, and each one of them has its eddies. This is the one to use if the inference can carry an ensemble.
- **The missing input removes the problem.** The current that we do not see has already moved the eddies since yesterday. With two maps the emulator can read it, and in this example (one steady current, no noise) nothing is left to be uncertain about. In a real ocean the gain is smaller, because the deep flow changes and the maps have errors. It is still the first thing to try, since it is the only one of the three that adds information.

So the revision is a step of one day that reads two maps, trained on ten of them in a row. We wanted to replace a run, and came back to replacing a step.

(Computed on synthetic maps along a line, with a steady current of 5 $\mathrm{cm\ s^{-1}}$ on top of the hidden one. For this problem the best squared-loss emulator is one number per wavelength, so we fitted exactly that, and a network could not have done better.)

**When to go back up.** If a step of one day with two maps still leaves the lobes, and the solve from the same start does not, the emulator is not finished. If both leave them, the emulator is cleared, and the question goes back to the scheme and to $\nu_4$.

(model-stack-emulator-example-a-methane-plume)=
## A methane plume, through an emulator and back

**There: sixteen runs.** We estimate the rate $Q$ of a leak from an image, as on the [solve page](#model-stack-solve-example-a-methane-plume). A Gaussian plume needs no emulator, since the formula is cheaper than anything we could learn. But over real terrain one image is a large-eddy simulation or a run of a particle model, takes hours, and depends on the wind of the day. So we emulate an *output*: the image of a unit leak, as a function of the wind speed $U$ and the turbulent diffusivity $\nu_\text{turb}$:

*The emulated image, and the rate it gives*

$$
\begin{aligned} \hat{\vect{g}}(U, \nu_\text{turb}; \gvect{\theta}_\text{emu}) &\approx \vect{g}(U, \nu_\text{turb}) && \text{the image of a unit leak} \\ \vect{y} &= Q \hat{\vect{g}} + \gvect{\varepsilon} && \text{the image we see} \\ \hat{Q} &= \frac{\hat{\vect{g}}^\top \vect{y}}{\hat{\vect{g}}^\top \hat{\vect{g}}} && \text{the rate, for equal pixel noise} \end{aligned}
$$ (eq-model-stack-emulator-plume)

We choose 16 runs that fill winds from 3 to 9 $\mathrm{m\ s^{-1}}$ and diffusivities from 40 to 120 $\mathrm{m^2\ s^{-1}}$, compress the images to six principal components, and put a Gaussian process on each. (The exact steady plume plays the role of the expensive run here, so that we know the truth.) Inside this range it is excellent, with an error in the rate of less than 1% (at $\nu_\text{turb} = 75$, as in the figure below).

**Back: the rate follows the wind.** The leak is steady at 1000 $\mathrm{kg\ h^{-1}}$. We see it on many days, and the estimates are fine on most of them. On the calm ones they are not: 1089 at 2 $\mathrm{m\ s^{-1}}$, 1213 at 1.5 and 1470 at 1.

Here one could easily go up the ladder too early. Calm days are difficult for physical reasons (the wind turns, the gas pools, and the steady plume is a poor assumption), and all of these are stories about the process law. But the residual starts at 3 $\mathrm{m\ s^{-1}}$, and the atmosphere has no reason to change there. *We* had a reason, because it is where our training runs stop. One run of the solve at 1.5 $\mathrm{m\ s^{-1}}$ returns 1000 and settles it.

:::{figure}
:label: fig-model-stack-emulator-winds
:no-subfigures:

```{image} ../../../images/lens_model_stack/emulator_winds-light.svg
:class: gs-only-light
:alt: The estimated rate of a leak of 1000 kilograms per hour against the wind speed, for three emulated templates. The training runs cover winds from 3 to 9 metres per second, and there all three return 1000 within one percent. Below 3, the emulator of 16 runs rises to 1089 at 2 and 1470 at 1 metre per second. The one that keeps the mass falls to 842. With three calm runs added it stays within 4 percent.
```

```{image} ../../../images/lens_model_stack/emulator_winds-dark.svg
:class: gs-only-dark
:alt: The estimated rate of a leak of 1000 kilograms per hour against the wind speed, for three emulated templates. The training runs cover winds from 3 to 9 metres per second, and there all three return 1000 within one percent. Below 3, the emulator of 16 runs rises to 1089 at 2 and 1470 at 1 metre per second. The one that keeps the mass falls to 842. With three calm runs added it stays within 4 percent.
```

The rate returned for a leak of 1000 $\mathrm{kg\ h^{-1}}$ by three emulated templates, against the wind speed. The shaded winds are the ones in the training runs. Computed, on a synthetic plume with no noise.
:::

**It did not warn us.** We chose a Gaussian process because it has a width, and at 1 $\mathrm{m\ s^{-1}}$ this width says that the rate is good to within 56 $\mathrm{kg\ h^{-1}}$. The error is 470. The width is computed from the kernel, which assumes that the plume changes as gently on calm days as it did in the runs. In fact it changes much faster, since the mass in the air goes like $1 / U$.

This suggests the first revision, which is free. All the gas that leaks has to pass through every section downwind (if we neglect the mixing along the wind):

*What every plume has to satisfy*

$$
U \int c \mathrm{d}n = Q
$$ (eq-model-stack-emulator-flux)

with $n$ the distance across the plume. So the image multiplied by $U$ changes much less with the wind than the image does. We emulate $U \vect{g}$ from the same 16 runs, and divide by the wind afterwards:

| Wind, $\mathrm{m\ s^{-1}}$ | 5 | 3 | 2 | 1.5 | 1 |
|---|---|---|---|---|---|
| 16 runs | 1001 | 1005 | 1089 | 1213 | 1470 |
| the same runs, mass kept | 1000 | 996 | 964 | 923 | 842 |
| three calm runs added | 1006 | 1006 | **1000** | **970** | **986** |

At 2 $\mathrm{m\ s^{-1}}$ the error goes from 9% to 4%, with no new run. It has changed sign, because the law fixes the mass and not the width of the plume. The second revision is to go and get the runs: three of them on calm days bring everything within 4%.

**The width has to be earned as well.** Suppose we could afford only 8 runs. We make 2000 images inside the training range, with noise on the pixels, and give a 90% interval for each rate:

| The interval contains | Covers the truth in | Half width |
|---|---|---|
| the pixel noise only | 43% | 1.3% |
| and the Gaussian process' own width | 55% | 1.8% |
| and the error on runs left out | **95%** | 5.4% |
| with the solve in place of the emulator | 90% | 1.3% |

The first line is what one gets by calling the emulator as if it were the solve. The second is what the theory recommends, and it is still far too narrow. For the third we leave out one of the 8 runs at a time, predict it from the other 7, and find an error in the rate of 3.2%. This costs no new run, and it is a bit too careful (seven runs are fewer than eight). So for the score, we prefer the emulator's error *measured* on runs it has not seen to the one it believes in. In both cases the variance enters multiplied by the unknown:

*The emulator's error, scaled by the rate*

$$
\vect{y} \mid Q \sim \mathcal{N}(Q \hat{\vect{g}}, \gmat{\Sigma}_\varepsilon + Q^2 \gmat{\Sigma}_g)
$$ (eq-model-stack-emulator-plume-score)

with $\gmat{\Sigma}_g$ the covariance of the error in $\hat{\vect{g}}$. The closed form for $\hat{Q}$ is then only an approximation, since the weights depend on $Q$ too. {cite:t}`fillola2023` built an emulator of this kind for the footprints of the NAME particle model, and `FootprintEmulator` is ours.

**When to go back up.** If one run of the solve on a calm day also misses the leak, the emulator is cleared. Then the calm days really are about the plume, and the question goes to the [process law](#model-stack-process-law).

(model-stack-emulator-from-the-data-side)=
## Where the emulator meets the game

**An emulator is the [game of dependencies](#model-stack-data-first), played on the runs of a model.** The data are now outputs of the solve, and the moves are the same: condition the output on the inputs, and we have the statistician's emulator. Condition each state on the one before, and we have a step. Share the rule between the cells, and it needs fewer runs. What changes is who deals the cards. With observations we take the pairs that nature gives us, with their noise and their gaps. With a solve we choose the inputs and see the whole state, and when we doubt a rule we can ask for one more pair.

This is also the difference between an emulator and a model learned from observations. Both can be the same network with the same loss. One is wrong when it disagrees with the solve, and the other when it disagrees with the ocean.

(model-stack-emulator-where-this-page-meets-the-other-levels)=
## Where the emulator meets the other levels

**[The solve](#model-stack-solve) is its teacher and its judge.** Whatever the solve gets wrong (the false diffusion of a scheme included) is copied, so the solve is checked first. And there is no use in an emulator that follows the solve more closely than the solve follows its equation.

**The [conservation laws](#model-stack-conservation) come back as a choice.** The solve kept them by construction, and the emulator keeps them only if somebody builds them in again.

**The [architecture](#model-stack-architecture) decides what the emulator may read.** The faded eddies came from a missing layer, not from a bad network.

**The [process law](#model-stack-process-law) is next door.** A learned closure changes the model and is scored against the world. An emulator keeps the model and is scored against its solve.

**The [uncertainty](#model-stack-uncertainty) has one more line to carry.** The emulator's error belongs in the score, with a size that was measured.

**In the inference stack, the [amortized posterior](#inference-stack-amortized) is its twin.** The emulator makes each run cheap and leaves the search as it is. The amortized posterior learns the answer of the search. Both are paid for once, both are trained on runs that we choose, and both need the thing they replaced to stay alive, so that somebody can check them.
