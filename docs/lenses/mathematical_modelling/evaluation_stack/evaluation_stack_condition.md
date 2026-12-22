---
title: "The condition"
subtitle: "GeoStack · lens 3 · the evaluation stack"
short_title: "Condition"
description: "The condition level of the evaluation stack: how far the test cases are from the training ones, the bias-variance split of in-distribution risk, and the shift penalty that out-of-distribution skill adds."
label: "evaluation-stack-condition"
date: "2026-12-20"
---

+++ {"part": "abstract"}

The condition is the second level of the [evaluation stack](#evaluation-stack): which cases are drawn, and how far they are from the ones the model was trained or fitted on. It turns one score into several, in-distribution and out-of-distribution, and it decides whether a split leaks. This page writes the bias–variance split of in-distribution risk as a worked example, then the shift penalty as a heuristic on top of it.

+++

(evaluation-stack-condition-where-it-sits)=
## Where it sits

**The score is an average over a test distribution.** For a design point $d$ in an environment $\xi$, with a per-case score $s$ from the [metric](#evaluation-stack-metric):

*The score a condition defines*

$$
S(d \mid \xi) = \mathbb{E}_{(\vect{x}, \vect{y}) \sim p_\text{test}} s(d; \vect{x}, \vect{y})
$$

The condition is the choice of $p_\text{test}$ against $p_\text{train}$. When they are the same, the score is in-distribution; the further apart, the larger the shift $\Delta P$.

(evaluation-stack-condition-example-the-bias-variance-split)=
### Example: the bias–variance split

*In-distribution risk under squared loss, term by term*

:::{prf:assumption} A1 · Squared loss
:label: asm-evaluation-stack-condition-1

The per-case score is the squared error of a prediction $\hat{f}(\vect{x})$ of $y$.
:::

:::{prf:assumption} A2 · Additive noise
:label: asm-evaluation-stack-condition-2

$y = f^\star(\vect{x}) + \varepsilon$, with $\mathbb{E} \varepsilon = 0$ and $\mathrm{Var} \varepsilon = \sigma^2$, independent of everything else.
:::

:::{prf:assumption} A3 · A fresh test case
:label: asm-evaluation-stack-condition-3

$\hat{f}$ is fitted on a training set drawn independently of the test case, from the same distribution.
:::

$$
\mathbb{E} (y - \hat{f}(\vect{x}))^2 = \underbrace{(\mathbb{E} \hat{f}(\vect{x}) - f^\star(\vect{x}))^2}_{\text{bias}^2 \text{: A1, A3}} + \underbrace{\mathrm{Var} \hat{f}(\vect{x})}_{\text{variance: A1, A3}} + \underbrace{\sigma^2}_{\text{noise: A2}}
$$

Under A1 to A3 this split is exact [@geman1992]. A3 is the one a random split on autocorrelated fields breaks: a test track a day from a training track sees the same eddy, so the variance term is under-counted and every skill looks better than it is.

(evaluation-stack-condition-the-heuristic-split)=
## Where skill comes from, a heuristic

**The bias splits in two, and shift adds a penalty.** As a heuristic for reading where error comes from: the bias has an approximation part, which falls as the model gets more expressive, and a structural part, which is zero when the structure matches the true mechanism and a floor when it does not. The variance grows with the effective degrees of freedom and falls with the amount of data $N$. Under shift, a penalty appears that is small when the structure carrying the prediction still holds.

*In-distribution and out-of-distribution risk (a heuristic)*

$$
\begin{aligned} R_\text{ID}(d \mid \xi) &\approx B_\text{approx}(d) && \text{approximation bias} \\ &+ B_\text{struct}(d, M_\text{true}) && \text{structural bias} \\ &+ V(d, N) && \text{variance} \\ &+ \sigma^2 && \text{noise} \\ R_\text{OOD}(d \mid \xi) &\approx R_\text{ID}(d \mid \xi) && \text{in-distribution risk} \\ &+ P_\text{shift}(d, \Delta P, M_\text{true}) && \text{shift penalty} \end{aligned}
$$

**Gupta's two failures are two of these terms.** Over-constrained is the structural bias, a floor no data lowers; under-constrained is the variance. A risk that falls with $N$ is variance; one that does not points at a Spec level to revise.

(evaluation-stack-condition-the-ladder)=
## The ladder

**A random split.** Cheap, and it leaks on autocorrelated fields.

**A split blocked in time.** Test cases far enough from the training ones in time that they share no event.

**A held-out region.** Another basin, another facility.

**A new regime.** Another season, another stability class.

**A new instrument or climate.** Swath data instead of nadir tracks; a warmer ocean. The shift $\Delta P$ grows along the ladder.

(evaluation-stack-condition-the-running-examples)=
## The running examples

| Rung | Sea-surface height | Methane plume |
|---|---|---|
| random | tracks drawn at random (leaks) | simulated plumes like the training ones |
| blocked | one satellite withheld | plumes from other days |
| region | another basin | another facility type |
| regime | another season | new winds and stability classes |
| instrument | swath data | another satellite, or controlled releases |

(evaluation-stack-condition-learnable-version)=
## Learnable version

**Shift detectors.** A classifier trained to tell test cases from training ones estimates, through its odds, the density ratio $p_\text{test} / p_\text{train}$, and so how far each test case is from what was seen.

(evaluation-stack-condition-failures)=
## Failures

**A split that leaks over-states every skill.** The commonest failure, and the easiest to miss.

**A shift so large that no design point bridges it under-informs.** Every design point fails, and the condition ranks nothing.

(evaluation-stack-condition-where-it-meets-the-other-levels)=
## Where this level meets the others

**With the amortized posterior.** A new instrument or climate is the shift an [amortized posterior](#inference-stack-amortized) cannot see coming; this level is where it is tested.

**With the reference.** The condition says which cases; the [reference](#evaluation-stack-reference) says what each is held against.
