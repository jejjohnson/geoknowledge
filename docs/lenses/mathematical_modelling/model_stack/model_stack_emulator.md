---
title: "The emulator"
subtitle: "GeoStack · lens 3 · the model stack"
short_title: "The emulator"
description: "The Replace tier of the model stack: what a learned emulator replaces, four dials, training as a divergence, hybrids that replace only the expensive part, its error in the score, and when it pays."
label: "model-stack-emulator"
date: "2026-12-20"
---

+++ {"part": "abstract"}

The four Spec levels write the model down, the solve runs it, and the emulator is learned once from runs of the solve and then stands in for it. Unlike the solve it is a hypothesis again: it is judged against the solve it replaced, it covers only the runs it was trained on, and whatever part of the model anatomy it did not learn, it breaks. This page says what the emulator replaces in the model anatomy, which dials it turns, how it is trained and scored, and when it pays.

+++

(model-stack-emulator-where-it-sits)=
## Where it sits

The [cost plane](#lens-mathematical-modelling-six) puts the emulator in the row $\hat{f}$, the branch taken when the model is too slow to run inside an inference (wall ②). It is a tier of its own because it is learned or chosen once to stand in for Execute, and its error does not vanish with unlimited compute, so it is a hypothesis about the solve, not a verified scheme. The [solve page](#model-stack-solve) is the level it replaces; this page opens it.

**In the joint, the emulator replaces a factor, or a stretch of factors.** The [game of dependencies](#model-stack-data-first) writes the model as the joint $p(\vect{x}_{0:T}, \vect{y}_{1:T}, \gvect{\theta} \mid \vect{u}_{0:T})$, and the solve evaluates its transition $p(\vect{x}_t \mid \vect{x}_{\lt t}, \vect{u}, \gvect{\theta}, \vect{w})$. The emulator is a learned stand-in for that transition, or for a composition of many of its steps, with parameters $\gvect{\theta}_\text{emu}$ of its own that belong to no level of the system.

*The emulator, in general*

$$
\hat{p}(\vect{x}_{t+1} \mid \vect{x}_{t-k:t}, \vect{u}_t, \gvect{\theta}; \gvect{\theta}_\text{emu}) \approx p(\vect{x}_{t+1} \mid \vect{x}_{\lt t+1}, \vect{u}, \gvect{\theta}, \vect{w})
$$

Here $\hat{p}$ is the learned transition, $\vect{x}_{t-k:t}$ the window of $k + 1$ past states it reads (a coarse state needs more than one, the memory Mori–Zwanzig predicts on the [architecture page](#model-stack-architecture)), $\gvect{\theta}$ the model's parameters when the emulator takes them as inputs, and $\gvect{\theta}_\text{emu}$ the emulator's own weights. When the transition puts all its mass on the solve's step $\mathcal{M}_{\Delta t}$, the emulator is a learned map $\hat{\mathcal{M}}(\vect{x}_t, \vect{u}_t, \gvect{\theta}; \gvect{\theta}_\text{emu})$, a point, and $\hat{p}$ puts all its mass there too.

**Trained by matching the solve, in a divergence.** The general training problem asks the learned transition to put its mass where the solve's transition does, averaged over the states and inputs it will be asked about:

*Training, in general*

$$
\gvect{\theta}_\text{emu}^\star = \arg\min_{\gvect{\theta}_\text{emu}} \mathbb{E}_{(\vect{x}_t, \vect{u}_t, \gvect{\theta}) \sim \pi} \mathbb{E}_{\vect{x}_{t+1} \sim p} \left[ -\log \hat{p}(\vect{x}_{t+1} \mid \vect{x}_t, \vect{u}_t, \gvect{\theta}; \gvect{\theta}_\text{emu}) \right]
$$

Here $\pi$ is the training distribution, the runs of the solve that were paid for, and the inner draw is one step of the solve from each. Minimising this negative log-likelihood is minimising the expected Kullback–Leibler divergence from the solve's transition to the emulator's, up to a constant that does not depend on $\gvect{\theta}_\text{emu}$.

*Example: the squared loss*

:::{prf:assumption} A1 · A Gaussian emulator
:label: asm-model-stack-emulator-1

$\hat{p}(\vect{x}_{t+1} \mid \vect{x}_t; \gvect{\theta}_\text{emu}) = \mathcal{N}(\hat{\mathcal{M}}(\vect{x}_t; \gvect{\theta}_\text{emu}), \sigma^2 \mat{I})$, a mean map $\hat{\mathcal{M}}$ and a spread.
:::

:::{prf:assumption} A2 · A fixed, isotropic variance
:label: asm-model-stack-emulator-2

$\sigma^2$ is not learned and is the same for every component and every state.
:::

$$
-\log \hat{p}(\vect{x}_{t+1} \mid \vect{x}_t; \gvect{\theta}_\text{emu}) = \underbrace{\frac{1}{2 \sigma^2} \Vert \vect{x}_{t+1} - \hat{\mathcal{M}}(\vect{x}_t; \gvect{\theta}_\text{emu}) \Vert^2}_{\text{A1, A2}} + \text{const}
$$

That choice is common, and it is a choice: it asks for the conditional mean, which is why a squared-loss emulator of a chaotic flow blurs the small scales it cannot predict. Drop A2 and the emulator learns its own spread; drop A1 and the fourth dial below opens.

**In the model anatomy, it owns nothing and replaces everything the solve kept.** The solve turns the drift, the constraints and the boundaries into a step; the emulator learns that step from examples. Every line the solve kept by construction (a constraint $c_\text{eq}$, a boundary condition $B$, a source $S$ that enters at a known place) the emulator keeps only if it was built to, or learned to on the runs it saw. That is the third dial below.

(model-stack-emulator-the-ladder-four-dials)=
## The ladder: four dials

:::{figure}
:label: fig-model-stack-emulator-dials
:no-subfigures:

```{image} ../../../images/lens_model_stack/emulator_dials-light.svg
:class: gs-only-light
:alt: The emulator as four dials. What it replaces: one step, a window of steps, a whole run, inputs to an output, latent dynamics. Its form: linear, a Gaussian process, a network, a neural operator. What it keeps of the model anatomy: nothing, a penalty, a projection, by construction. What it returns: a point, a mean and a spread, an ensemble, a generative model.
```

```{image} ../../../images/lens_model_stack/emulator_dials-dark.svg
:class: gs-only-dark
:alt: The emulator as four dials. What it replaces: one step, a window of steps, a whole run, inputs to an output, latent dynamics. Its form: linear, a Gaussian process, a network, a neural operator. What it keeps of the model anatomy: nothing, a penalty, a projection, by construction. What it returns: a point, a mean and a spread, an ensemble, a generative model.
```

The emulator as four dials, each a ladder from simple to careful. The first says what part of the solve it takes the place of, the second what kind of map is learned, the third which lines of the model anatomy it still obeys, and the fourth whether it returns one state or a distribution over states. Every choice is judged against runs of the solve, not against the world. The orange dial is the one the inference stack reads: an emulator that returns a spread adds it to the score.
:::

**What it replaces: the span it stands in for.** One step of the solve, called in a loop; a window of past states, for a coarse state with memory; a whole run, from initial state and inputs to the trajectory; a map from inputs straight to an output the inference needs, such as a footprint or an observed field, with no state in between; or dynamics in a learned latent space, with an encoder and a decoder around it. In the stack: `pipekit_cycle` `NeuralForward` wraps a learned step as a `ForwardModel`, `pipekit_jax` `Rollout` and `ScanCycle` call it in a loop, and `pipekit_cycle` `LatentMap` and `ReducedOrderModel` hold the encoder, decoder and latent dynamics.

**Its form: the map that is learned.** From a linear map (a reduced-order model on a few modes, or a statistical linear regression of the step), to a Gaussian process, which returns a spread for free and needs few runs, to a network, to a neural operator that learns a map between fields and can be evaluated at another resolution. In the stack: `pyrox_gp` `SurrogateGP`; `geonnax` `UNet`, `FNO`, `SFNO`, `CNO`; `gaussx_infer` `LinearizedSDE` for a linear surrogate of an SDE.

**What it keeps: the anatomy's other lines.** From nothing, to a penalty that adds a constraint's residual to the loss, to a projection after each step back onto the constraint, to an architecture that cannot break it (a stream function emulated in place of a velocity, so the velocity is divergence-free by construction). These are the three ways the [conservation page](#model-stack-conservation) gives to keep a constraint, now applied to a learned step; {cite:t}`beucler2021constraints` showed the third for a climate closure.

**What it returns: a point or a distribution.** A point, which is a transition with all its mass in one place; a mean and a spread, the Gaussian choice; an ensemble of perturbed or separately trained emulators; or a generative model that draws whole states, as GenCast does for global weather [@price2025gencast]. This is the dial the inference stack reads: an emulator that returns a spread adds it to the score, below.

(model-stack-emulator-trained-on-which-runs)=
## Trained on which runs

**The emulator covers only what it saw.** Its training distribution $\pi$ is a design choice: which parameters, which inputs, which initial states, how long each run. The design of computer experiments is the statistics of that choice [@sacks1989]: space-filling designs for a few parameters, runs from a long trajectory for a state, and runs added where the emulator is least sure. In the stack: `pipekit_train` `ParameterGrid` and `SimulationDataset` make the pairs, `TrainingLoop` trains on them with a `Loss` such as `NLL` or `MSE`, and `pyrox_gp` `surrogate_fit` refits a GP as runs arrive, which is how an emulator chooses its own next run.

**The inference's posterior is where it must be right.** An emulator trained on the prior's spread of parameters can be poor where the posterior sits, and an emulator trained on today's climate is asked about another one. The training distribution is the evaluation stack's "as trained" condition, and a shift away from it is the evaluation stack's $\Delta P$.

(model-stack-emulator-one-step-or-a-rollout)=
## One step, or a rollout

**A one-step loss trains a step; a rollout loss trains a trajectory.** Trained on one step, an emulator is never shown its own errors, and when it is called in a loop it feeds them back to itself and drifts. Training on a rollout of $n$ steps against the solve's trajectory shows it those errors, at the cost of backpropagating through $n$ calls, which is the solve page's gradient dial again. In the stack: `sesmax_core.train` `rollout` and `rollout_loss`. The same idea, a learned piece trained through many steps of a solver, is the hybrid of the next section.

**The spectrum shows what a point emulator lost.** Squared-loss emulators of turbulent flows keep the large scales and smooth the small ones, and the loss alone does not say so. The isotropic spectrum of an emulated field against the solve's says it at once: `diagnostix.spectra` `isotropic_spectrum`. An emulator that returns a distribution can keep the small scales in its draws, which is the case for the fourth dial.

(model-stack-emulator-hybrid-replace-only-the-expensive-part)=
## Hybrid: replace only the expensive part

**An emulator need not replace the whole equation.** The first dial's spans all replace the solve whole, but an emulator can also stand in for one part of the drift and leave the rest to the verified scheme: the part that is expensive to compute, or the part that a coarse grid gets wrong. The model anatomy says where the cut goes. Replace the closure $p$ and it is a learned closure, the [process-law page](#model-stack-process-law)'s subject; replace a fine solve's effect on a coarse one, step by step, and it is a learned correction, which is Replace only while the Spec stays the same (a coarser grid makes it a closure, by the [membership tests](#membership-tests-learned-corrections)); replace one expensive operator, such as the radiation or the chemistry in a larger model, and it is an emulated module inside a physical one.

*A hybrid step: the scheme, plus a learned correction*

$$
\vect{x}_{t+1} = \mathcal{M}_{\Delta t}^\text{coarse}(\vect{x}_t, \vect{u}_t; \gvect{\theta}) + \hat{c}(\vect{x}_t, \vect{u}_t; \gvect{\theta}_\text{emu})
$$

Here $\mathcal{M}_{\Delta t}^\text{coarse}$ is the verified scheme on a coarse grid and $\hat{c}$ a learned correction, trained through many steps of the scheme so that the coarse run tracks a fine one [@um2020solver; @kochkov2021]. When the coarse grid is a coarser architecture than the fine run's, the [membership tests](#membership-tests-learned-corrections) make that correction a closure; the hybrid emulator proper keeps the Spec and replaces an expensive part of it. What the scheme keeps by construction survives only if the correction keeps it too: a correction written as a flux divergence, with the scheme's boundary conditions, conserves what the scheme conserves, and otherwise a projection of the corrected step restores it (the [conservation page](#model-stack-conservation)'s three ways). An unconstrained correction can break a budget in its first step. Built that way, the hybrid keeps the verified scheme's guarantees; the correction is a hypothesis, scored like any emulator. In the stack, a learned term of the drift is `sesmax_param` `NeuralTendency` or `LearnedViscosity`, stepped by an `integrix.march` scheme and trained through it with `sesmax_core.train` `rollout_loss`.

**The cut is a ladder of its own.** From one closure, to one operator, to the whole step, the emulator replaces more of the anatomy and keeps less: a hybrid can keep the constraints and boundaries the scheme keeps, when its correction is built to, and a whole-step emulator keeps only what its third dial gives it.

(model-stack-emulator-its-error-joins-the-score)=
## Its error joins the score

**An emulator inside an inference changes the joint it inverts.** The inference stack's general score is $-\log p(\vect{x}_0) - \sum_t \log p(\vect{x}_t \mid \vect{x}_{\lt t}, \vect{u}, \gvect{\theta}, \vect{w}) - \sum_t \log p(\vect{y}_t \mid \vect{x}_t, \gvect{\theta}) - \log p(\gvect{\theta}, \vect{w})$. Replace the transition with $\hat{p}$ and the score is the score of the emulated model, not of the model: what the emulator gets wrong, the inference attributes to the state or the parameters. {cite:t}`kennedy2001` wrote the remedy for a whole-run emulator: carry its uncertainty into the likelihood, so the data are not asked to explain an error the emulator made.

*Example: the emulator's spread in a Gaussian transition*

:::{prf:assumption} A1 · A Gaussian transition
:label: asm-model-stack-emulator-3

$\vect{x}_t \sim \mathcal{N}(\mathcal{M}_{\Delta t}(\vect{x}_{t-1}), \gmat{\Sigma}_\eta)$, the uncertainty page's A3.
:::

:::{prf:assumption} A2 · A Gaussian emulator error
:label: asm-model-stack-emulator-4

$\hat{\mathcal{M}}(\vect{x}) - \mathcal{M}_{\Delta t}(\vect{x}) \sim \mathcal{N}(\vect{0}, \gmat{\Sigma}_{\eta,\text{emu}})$, unbiased.
:::

:::{prf:assumption} A3 · Independent of the model error
:label: asm-model-stack-emulator-5

The emulator's error and the transition's spread do not correlate.
:::

$$
\vect{x}_t \sim \mathcal{N}(\hat{\mathcal{M}}(\vect{x}_{t-1}), \underbrace{\gmat{\Sigma}_\eta}_{\text{A1}} + \underbrace{\gmat{\Sigma}_{\eta,\text{emu}}}_{\text{A2, A3}})
$$

The emulator's spread adds to the model error of the [uncertainty page](#model-stack-uncertainty), and a strong-constraint 4D-Var ($\gmat{\Sigma}_\eta \to \mat{0}$) run on an emulator is a weak-constraint one in disguise, with $\gmat{\Sigma}_{\eta,\text{emu}}$ in the middle term. The general statement is the score above; this is one example of it.

**"Exact again" needs the emulator to keep the unknowns linear.** When the output is linear in the unknowns and the emulator replaces only what multiplies them, the inference around it can be closed form once more, the cost plane's "exact again" branch. The methane footprint is the case: emulate the footprint and the observation stays linear in the emission rate (below).

(model-stack-emulator-scored-against-the-solve)=
## Scored against the solve

**The solve is the emulator's reference, and the solve's error is its floor.** The tests that judge an emulator are run against fresh runs of the solve, held out from training: the error of one step; the error of a rollout as it grows; the spectrum; the drift of the invariants the conservation level names, with `sesmax_experiment.monitor` `ConservationDriftMonitor`; and, for an emulator that returns a distribution, calibration: `diagnostix.skill` `crps`, `energy_score`, `spread_skill` and `rank_histogram`. Below the solve's own numerical error, a more accurate emulator buys nothing. In the stack, the plume's emulator has its own checks: `plumax.lagrangian` `emulator_relative_error` and `assert_emulator_calibrated`.

**Out of distribution, it must say so or be caught.** A GP's spread grows away from its runs, which is a warning built in; a network's does not. An emulator used for a case outside $\pi$ is judged on held-out runs from that case, or it is not trusted there.

(model-stack-emulator-the-front-when-it-pays)=
## The front: when it pays

:::{figure}
:label: fig-model-stack-break-even
:no-subfigures:

```{image} ../../../images/lens_model_stack/break_even-light.svg
:class: gs-only-light
:alt: When an emulator pays, drawn schematically: total cost against the number of times the model is called. The solve is a steep line from the origin. The emulator starts high, at the cost of its training runs and its training, and rises slowly. The two cross at the break-even number of calls; past it the emulator is cheaper. Retraining for a new regime starts the emulator line again.
```

```{image} ../../../images/lens_model_stack/break_even-dark.svg
:class: gs-only-dark
:alt: When an emulator pays, drawn schematically: total cost against the number of times the model is called. The solve is a steep line from the origin. The emulator starts high, at the cost of its training runs and its training, and rises slowly. The two cross at the break-even number of calls; past it the emulator is cheaper. Retraining for a new regime starts the emulator line again.
```

When an emulator pays, drawn schematically. The solve costs the same for every call; the emulator costs its training runs and its training up front and little per call after that. Past the break-even number of calls it is cheaper, which is why it pays inside an inference that calls the model thousands of times, and pays again when the same emulator serves many cases. A regime it never saw sends it back to the solve for new runs.
:::

**An emulator is paid for up front and paid back per call.** Its cost is the training runs and the training; its saving is the difference between a run of the solve and a call of the emulator, once per call. Inside an inference that calls the model thousands of times, or across many cases that share one emulator, it pays quickly; for a single run it never does. The front at this level is error against the solve per unit cost of a call, read with the break-even point beside it. Its counterpart in the inference stack is the amortized posterior, which is paid for up front in the same way and pays back per case.

(model-stack-emulator-failures-at-this-level)=
## Failures at this level

**It drifts, it breaks a law, or it is asked about a regime it never saw.** A one-step emulator called in a loop drifts off the attractor, or blows up where the solve did not; an emulator that does not keep a constraint leaks mass or energy over a long run; and an emulator used outside its training distribution returns a confident wrong answer, the failure the solve cannot have. A fourth failure is quiet: an emulator inside an inference whose error the score does not carry, so the posterior is too narrow and centred in the wrong place. Unlike the solve's failures, none of these is a bug with a test that settles it; each is a hypothesis that held or did not on the runs that were checked.

(model-stack-emulator-the-running-examples)=
## The running examples

(model-stack-emulator-example-sea-surface-height)=
### Example: sea-surface height

*A learned QG step, rolled out and inverted*

| Dial | One choice | Richer | In the stack |
|---|---|---|---|
| what it replaces | one step of the QG solve, PV inversion included | a window of past states, for a coarser grid | `pipekit_cycle` `NeuralForward`; `pipekit_jax` `Rollout` |
| its form | a U-Net on the streamfunction | a Fourier neural operator | `geonnax` `UNet`, `FNO` |
| what it keeps | nothing beyond the boundary mask | a streamfunction output, so the velocity is geostrophic by construction | `gridax` `geostrophic_velocity` applied to its output |
| what it returns | a point, trained on a rollout | an ensemble, scored for calibration | `sesmax_core.train` `rollout_loss`; `diagnostix.skill` `spread_skill` |

The emulator is trained on runs of the QG solve at 1/4° and called inside a 4D-Var window, where its gradient is the adjoint for free. The checks are the solve's: the kinetic-energy spectrum at the small scales (`diagnostix.spectra` `isotropic_spectrum`), the energy and enstrophy drift over a long run, and the error of the analysis when the emulator replaces the solve inside the same inference. If the emulator returns a point, its error belongs in the transition's spread: strong constraint on an emulator is weak constraint, whether the cost says so or not.

(model-stack-emulator-example-a-methane-plume)=
### Example: a methane plume

*Not needed, then a footprint, then a learned field*

| Rung | What is emulated | Why | In the stack |
|---|---|---|---|
| f₀ Gaussian plume | nothing: the closed form is already cheap | an emulator would cost more than it saves | `plumax.operators` `GaussianPlume` |
| f₁ puffs, or particles | the footprint, from the meteorology and the receptor to one row of the source–receptor map | each footprint is a particle run; a campaign needs thousands | `plumax.lagrangian` `FootprintEmulator`, `train_footprint_emulator`, `emulated_footprint` |
| f_K LES | the footprint of an LES run, or of the stack's Eulerian run with a prescribed wind | one run takes hours; the inversion needs many winds | the same emulator, trained on other runs |

The footprint is the "inputs to an output" rung of the first dial: no state is stepped, and the emulator returns the map $\hat{\vect{g}}$ from emission to enhancement for one meteorology. The observation is then linear in the emission rate $Q$, so an inversion around it can stay closed form.

*Example: the rate from an emulated footprint*

:::{prf:assumption} A1 · The emulated footprint stands in for the true one
:label: asm-model-stack-emulator-6

$\hat{\vect{g}}$ is fixed for the case's meteorology, and its error is ignored.
:::

:::{prf:assumption} A2 · A Gaussian likelihood
:label: asm-model-stack-emulator-7

$\vect{y} \sim \mathcal{N}(Q \hat{\vect{g}}, \gmat{\Sigma}_\varepsilon)$, the additive $\vect{y} = Q \hat{\vect{g}} + \gvect{\varepsilon}$.
:::

:::{prf:assumption} A3 · A flat prior on $Q$
:label: asm-model-stack-emulator-8

The data alone set the rate.
:::

$$
\begin{aligned} \hat{Q} &= \frac{\hat{\vect{g}}^\top \gmat{\Sigma}_\varepsilon^{-1} \vect{y}}{\hat{\vect{g}}^\top \gmat{\Sigma}_\varepsilon^{-1} \hat{\vect{g}}} && \text{estimated rate} \\ \mathrm{Var}(\hat{Q}) &= \frac{1}{\hat{\vect{g}}^\top \gmat{\Sigma}_\varepsilon^{-1} \hat{\vect{g}}} && \text{its variance} \end{aligned}
$$

This is weighted least squares, the inference page's closed-form posterior with its prior made flat. It is "exact again" on the cost plane, and it holds only because the emulator replaced what multiplies the unknown, not the unknown. A1 is the assumption to drop first, and dropping it costs the closed form. With $\vect{g} = \hat{\vect{g}} + \delta\vect{g}$ and an independent Gaussian footprint error $\delta\vect{g} \sim \mathcal{N}(\vect{0}, \gmat{\Sigma}_g)$, marginalising it gives $\vect{y} \mid Q \sim \mathcal{N}(Q \hat{\vect{g}}, \gmat{\Sigma}_\varepsilon + Q^2 \gmat{\Sigma}_g)$: the emulator's error is scaled by the unknown rate, so both the weighting and the log-determinant depend on $Q$, and the estimate above is the error-ignored case, not the answer once the error is carried. {cite:t}`fillola2023` built such an emulator for the NAME particle model's footprints; `emulator_relative_error` and `assert_emulator_calibrated` check ours against the particle model's maps.

(model-stack-emulator-from-the-data-side)=
## From the data side

**In jejjohnson's game, the emulator is the game played on simulations.** Play it on runs of the solve instead of on observations and its rungs are the emulator's ladder: a density of outputs; a density conditioned on inputs, a GP emulator in the sense of {cite:t}`ohagan2006`; then a learned transition $\hat{p}(\vect{x}_{t+1} \mid \vect{x}_{0:t})$, an autoregressive emulator, often read with a window or one step, with pooling across groups of runs that share parameters. The letters are the stack's: $\vect{x}$ is the emulated state and $\vect{u}$ its inputs.

(model-stack-emulator-where-this-page-meets-the-other-levels)=
## Where this page meets the other levels

**With the solve.** The solve makes the training runs and is the reference the emulator is scored against; its numerical error is the emulator's floor.

**With the conservation laws.** What the solve kept by construction, the emulator keeps only by the third dial; the invariant checks are the same.

**With the uncertainty.** An emulator's error is one more term of the transition's spread, and the blame budget has to carry it, or the other terms pay.

**With the process law.** A learned closure replaces one term of the drift and keeps the solve around it; a whole-step emulator replaces the step, and a hybrid sits between them (above). The design plane on the [process-law page](#model-stack-process-law) places both.

**With the inference stack.** The emulator is the model the inference calls when the solve is too slow, and the amortized posterior $q(\gvect{\theta} \mid \vect{y}; \gvect{\nu})$ is its counterpart there: both are paid for once and both are hypotheses scored against what they replaced.
