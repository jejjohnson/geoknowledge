---
title: "The proxy score"
subtitle: "GeoStack · lens 3 · the evaluation stack"
short_title: "The proxy score"
description: "The Replace tier of the evaluation stack: a cheap score that ranks design points as the full evaluation would, judged by rank agreement, and the knowledge base's basis ladder for cost claims."
label: "evaluation-stack-proxy"
date: "2026-12-20"
---

+++ {"part": "abstract"}

The proxy score is the Replace tier of the [evaluation stack](#evaluation-stack): a cheap score that stands in for the [evaluation solve](#evaluation-stack-solve). An offline score (a twin, a short window) is chosen rather than trained, so it only half meets the Replace test; a learned critic meets it in full. Either way it is judged by one thing, whether it ranks design points as the expensive score would. This page works that check, the rank agreement, then the basis ladder the knowledge base uses for the claims a proxy makes.

+++

(evaluation-stack-proxy-where-it-sits)=
## Where it sits

**A proxy ranks, it does not score.** Its value is in choosing among design points, so what it must keep is their order, not their scores. Accuracy on the line is the hope that the two agree across a family of models [@miller2021]; a Pareto front of error against cost is the use [@beucler2025pareto].

(evaluation-stack-proxy-example-rank-agreement)=
### Example: rank agreement

*Does the proxy order K design points as the full evaluation does?*

:::{prf:assumption} A1 · K design points scored twice
:label: asm-evaluation-stack-proxy-1

Each design point $k$ has a rank under the full score and a rank under the proxy, and $d_k$ is the difference of the two ranks.
:::

:::{prf:assumption} A2 · No ties
:label: asm-evaluation-stack-proxy-2

No two design points share a rank under either score.
:::

$$
\rho = \underbrace{1 - \frac{6 \sum_{k=1}^{K} d_k^2}{K(K^2 - 1)}}_{\text{A1, A2}}
$$

This is Spearman's rank correlation: one when the orders agree, minus one when they are reversed. With ties, the correlation of the ranks is computed directly. The full evaluation is still run on a few design points, to measure $\rho$; the proxy is trusted only where $\rho$ is high and on design points like the ones it was checked on.

(evaluation-stack-proxy-the-ladder)=
## The ladder

**An identical twin.** The cheapest proxy, and the one most likely to reward the inverse crime.

**A short window.** One assimilation window instead of a year.

**A coarse grid.** The same experiment at lower resolution.

**A learned critic.** A model trained to predict the full score from a design point, which meets the Replace test in full and needs its own check.

(evaluation-stack-proxy-the-basis-ladder)=
## The basis ladder

**A claim is only as good as its basis.** The knowledge base records how each cost claim is known: `illustrative`, `derived`, `cited`, `measured` or `data_dependent` (and, on three claims, `code_default` or `read`). A proxy is a claim of the first kind until its rank agreement is measured. Today the knowledge base holds 440 illustrative cost claims and 66 measured ones, so most of its costs are still proxies of this kind.

(evaluation-stack-proxy-the-running-examples)=
## The running examples

| Rung | Sea-surface height | Methane plume |
|---|---|---|
| twin | an OSSE from the same QG model | plumes simulated by the forward model |
| short | one season | one wind regime |
| coarse | a 1/4° grid instead of 1/12° | a coarse LES |
| critic | a network from the design to the CRPS | a network from the design to the rate's error |

(evaluation-stack-proxy-failures)=
## Failures

**A proxy that agrees on the easy design points.** Its $\rho$ is high where it was checked and low where it is used.

**A proxy that shares the inference's model.** The identical twin ranks design points by how well they invert their own forward model.

(evaluation-stack-proxy-where-it-meets-the-other-levels)=
## Where this level meets the others

**With the other Replace tiers.** The [emulator](#model-stack-emulator) and the [amortized posterior](#inference-stack-amortized) are checked against their solves; the proxy is checked against the evaluation solve by rank agreement.

**With the reference.** A proxy is often a cheaper reference, so the [twin ladder](#evaluation-stack-reference-the-ladder) is its ladder too.
