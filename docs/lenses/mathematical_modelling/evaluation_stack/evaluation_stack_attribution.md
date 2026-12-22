---
title: "The attribution"
subtitle: "GeoStack · lens 3 · the evaluation stack"
short_title: "Attribution"
description: "The attribution level of the evaluation stack: which level of the model lost the information the data held, after Nearing and Gupta, and how the answer feeds the outer loop."
label: "evaluation-stack-attribution"
date: "2026-12-20"
---

+++ {"part": "abstract"}

The attribution is the fifth level of the [evaluation stack](#evaluation-stack): which level of the model lost the information. After Nearing and Gupta, the data hold a fixed amount of information about what is predicted; a model can only lose some of it, and the loss can be split between the levels of the [model stack](#model-stack). That split is what Gupta's outer loop needs to choose which hypothesis to revise.

+++

(evaluation-stack-attribution-where-it-sits)=
## Where it sits

**A score says how wrong; attribution says where.** The total loss, the loss split between the data and the model, the loss per level and the loss per process are the rungs. Each one needs more runs than the last.

(evaluation-stack-attribution-example-the-information-bound)=
### Example: the data set the ceiling

*Information lost by a model, against what the inputs held*

:::{prf:assumption} A1 · Information as mutual information
:label: asm-evaluation-stack-attribution-1

What the inputs $u$ tell about the observed outcome $y$ is the mutual information $I(y; u)$, and what a model's prediction $\hat{y}$ tells is $I(y; \hat{y})$.
:::

:::{prf:assumption} A2 · The model reads only the inputs
:label: asm-evaluation-stack-attribution-2

$\hat{y}$ is a function of $u$ (and of parameters fitted elsewhere), so $y \to u \to \hat{y}$ is a Markov chain.
:::

$$
I(y; u) = \underbrace{I(y; \hat{y})}_{\text{kept: A1}} + \underbrace{(I(y; u) - I(y; \hat{y}))}_{\text{lost} \geq 0 \text{: A2}}
$$

The data processing inequality under A2 makes the lost part non-negative, so $I(y; u)$ is a ceiling no model passes [@nearing2015]. It is estimated without a model, from the data alone (a flexible regression from $u$ to $y$ stands in for it), and the gap is the room a better model has.

(evaluation-stack-attribution-loss-by-level)=
## Loss by level

**Swap one level at a time.** Run the model with one level replaced by a more flexible version (the process law by a learned closure, the architecture by a finer one) and score each. With $\hat{y}_\ell$ the prediction when level $\ell$ is relaxed, the information that level lost is

*Information lost at level ℓ*

$$
\Delta I_\ell = I(y; \hat{y}_\ell) - I(y; \hat{y})
$$

A large $\Delta I_\ell$ points at the level to revise [@nearing2018]. The split is not unique when levels interact (the order of the swaps matters), which is the same caveat as any sequential attribution. The rule that chooses the relaxed version is the max-entropy rule on the [uncertainty page](#model-stack-uncertainty) [@gharari2021].

(evaluation-stack-attribution-the-running-examples)=
## The running examples

| Rung | Sea-surface height | Methane plume |
|---|---|---|
| total | $I$(withheld SSH; map) against $I$(withheld SSH; all tracks) | $I$(metered rate; estimate) |
| data or model | a flexible map from the same tracks | a flexible regression from the image to the rate |
| per level | QG against a learned closure, a finer grid | Gaussian plume against LES-trained widths |
| per process | wind forcing, eddy closure | dispersion, background, retrieval |

(evaluation-stack-attribution-failures)=
## Failures

**A ceiling estimated badly.** Mutual information is hard to estimate in many dimensions; a biased ceiling misplaces the gap.

**Swaps that change two levels at once.** The loss is then credited to the wrong level.

(evaluation-stack-attribution-where-it-meets-the-other-levels)=
## Where this level meets the others

**With the model stack.** This level is the only one whose output is a change to the model: it feeds the [outer loop](#outer-loop): [diagnose, then revise](#lens-mathematical-modelling-diagnose), and not the nested loops of the [execute loop](#execute-loop).

**With the metric.** It splits the [information family](#evaluation-stack-metric-the-families) of the metric by level.
