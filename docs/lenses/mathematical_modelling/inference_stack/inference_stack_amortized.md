---
title: "The amortized posterior"
subtitle: "GeoStack · lens 3 · the inference stack"
short_title: "The amortized posterior"
description: "The Replace tier of the inference stack: a map from data to a posterior, trained once on simulated pairs, that stands in for the inference solve; what it is trained on, what it inherits, and how it is checked."
label: "inference-stack-amortized"
date: "2026-12-20"
---

+++ {"part": "abstract"}

The amortized posterior is the Replace tier of the [inference stack](#inference-stack): a map from data to a posterior, $q(\vect{x} \mid \vect{y}; \gvect{\nu})$, trained once on simulated pairs and then used in place of the [inference solve](#inference-stack-solve). Each new estimate is one pass, with no model run at all. Like the model stack's [emulator](#model-stack-emulator), it is a hypothesis again: it is scored against the inference it replaced, and it inherits every Spec choice of both stacks that made its training data.

+++

(inference-stack-amortized-where-it-sits)=
## Where it sits

**It pays the loop in advance.** The inference solve runs the model once per iteration for every new set of data. The amortized posterior runs the model only to make its training pairs, offline, and then answers any new $\vect{y}$ in one pass. The [execute loop](#execute-loop) shows what that buys: it removes N from every estimate, and so from every test case of an evaluation.

**It is trained on the joint, not on answers.** Draw an unknown from the prior and data from the model, and the pairs $(\vect{x}, \vect{y})$ are samples of the joint. Training asks $q$ to recover the first from the second.

(inference-stack-amortized-example-training-on-simulated-pairs)=
### Example: training on simulated pairs

*The amortized loss: a forward divergence, averaged over the data*

:::{prf:assumption} A1 · The training data come from the model
:label: asm-inference-stack-amortized-1

Pairs are drawn from the joint: $\vect{x} \sim p(\vect{x})$, then $\vect{y} \sim p(\vect{y} \mid \vect{x})$, with every Spec choice of the model stack and the score built in.
:::

:::{prf:assumption} A2 · One family for every data set
:label: asm-inference-stack-amortized-2

$q(\vect{x} \mid \vect{y}; \gvect{\nu})$ is one network, with weights $\gvect{\nu}$ shared across all $\vect{y}$.
:::

$$
\gvect{\nu}^\star = \underbrace{\mathrm{argmin}_{\gvect{\nu}}}_{\text{A2}} \underbrace{\mathbb{E}_{p(\vect{x}, \vect{y})}}_{\text{A1}} [-\log q(\vect{x} \mid \vect{y}; \gvect{\nu})]
$$

This is the expected divergence from the true posterior to $q$, $\mathbb{E}_{p(\vect{y})} \mathrm{KL}(p(\vect{x}, \gvect{\theta} \mid \vect{y}) \| q(\vect{x}, \gvect{\theta} \mid \vect{y}; \gvect{\nu}))$, up to a constant, so the best $q$ in the family is the posterior wherever the family can hold it. It needs only samples of the joint, never a likelihood that can be written down, which is why it is also the workhorse of simulation-based inference [@cranmer2020]. The other way round, minimising the free energy $F[q]$ for each $\vect{y}$ as in variational inference, needs the score and gives the same answer where the family holds the posterior. In the stack: `vardax` `AmortizedPosterior` and `amortized_train_step`.

(inference-stack-amortized-the-ladder)=
## The ladder

**A learned warm start.** The network proposes a starting point and the solve refines it. Execute keeps the last word, so by the [membership tests](#membership-tests) this is part of the solve, not Replace.

**A few learned steps.** A learned descent run for a fixed number of steps, such as 4DVarNet's: it still iterates, but no longer converges to anything the Spec defines.

**One pass to a point.** A network from data to an estimate, trained on pairs. Fast, and silent about its spread.

**One pass to a Gaussian.** A mean and a covariance per data set.

**One pass to a flow.** A conditional flow keeps the posterior's shape, bounds and modes.

(inference-stack-amortized-checked-against-the-solve)=
## Checked against the solve and the truth

**It has two references, neither of them the data.** Case by case, it is scored against the posterior of the inference it replaced, on the mean and on the spread. Over many simulated cases, where the truth is known, calibration is checked directly: the rank of the truth among the posterior draws should be uniform across cases. That check needs a posterior for each of thousands of cases, which is affordable only because the posterior is amortized; amortizing pays twice. In the stack: `vardax` `simulation_based_calibration` [@talts2018sbc] and `diagnostix` `calibration_ranks`.

(inference-stack-amortized-the-running-examples)=
## The running examples

| Rung | Sea-surface height | Methane plume |
|---|---|---|
| warm start | a learned first guess for 4D-Var | a first guess of $Q$ from the image |
| a few learned steps | 4DVarNet: a learned prior and a learned descent (`FourDVarNet2D`, `GradModulator`) | (none in the stack yet) |
| one pass to a point | a network from tracks to a map | a network from an image to $Q$ |
| one pass to a distribution | an amortized posterior over maps (`AmortizedPosterior`) | a conditional flow over $Q$ and the source |

(inference-stack-amortized-failures)=
## Failures

**Outside its training set.** It answers any $\vect{y}$, including data unlike any it was trained on, and it does not say when it is guessing. A new instrument, a new regime or a new climate is a distribution shift, and the evaluation stack's [condition level](#evaluation-stack-condition) is where it is tested.

**It inherits every Spec choice, wrong ones included.** The model, the noise model, the prior and the target are baked into the training pairs. A wrong one is learned perfectly, and no amount of training reveals it.

(inference-stack-amortized-from-the-data-side)=
## From the data side

**In jejjohnson's game, the amortized posterior is the game played backwards.** The game builds the joint forward, from latent to data; the amortized posterior learns the map back, from data to latent, on samples of that same joint. Every move of the game changes the pairs it is trained on.

(inference-stack-amortized-where-it-meets-the-other-levels)=
## Where this level meets the others

**With the emulator.** Amortizing the inverse is not emulating the forward model: the [emulator](#model-stack-emulator) makes each pass through the loop cheap, the amortized posterior removes the loop. An emulator can make the training pairs cheaper, at the price of its own error.

**With the evaluation stack.** Its Replace tier, the [proxy score](#evaluation-stack-proxy), plays the same part one loop further out.
