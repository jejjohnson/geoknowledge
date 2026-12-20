---
title: "The quantity"
subtitle: "GeoStack · lens 3 · the evaluation stack"
short_title: "Quantity"
description: "The quantity level of the evaluation stack: which functional of the answer the verdict rests on, targeted or emergent, a value, a relationship or a constraint, and why emergent skill is inherited."
label: "evaluation-stack-quantity"
date: "2026-12-20"
---

+++ {"part": "abstract"}

The quantity is the first level of the [evaluation stack](#evaluation-stack): the functional of the answer that the verdict rests on. It is targeted when it reads only what the inference stack's [target](#inference-stack-target) asked the data for, and emergent otherwise. Emergent skill is the clearest test of a Spec choice, because it is inherited rather than trained: an untargeted quantity is right only if what it reads is right, or if the structure forces it to be.

+++

(evaluation-stack-quantity-where-it-sits)=
## Where it sits

**A quantity is a functional of the answer.** Write the answer of an inference as $\vect{x}$ (a map, a rate, a trajectory) and the quantity as $q = G(\vect{x})$. The identity is the targeted field itself; a derivative, a spectrum, an extreme or a budget are others.

**Targeted or emergent is decided by the inference stack.** If $G$ reads only what $I_\text{target}$ asked the data for, and the score trained on it, the quantity is targeted. Anything else is emergent: a variable never fitted, a statistic never scored, a regime never seen.

**A value, a relationship or a constraint.** After Gupta, every quantity is one of three. A value is SSH at a withheld track. A relationship is SSH and the geostrophic currents it implies. A constraint is whether potential vorticity is conserved (`diagnostix` `pv_drift`). A score that looks only at values misses the other two.

(evaluation-stack-quantity-example-geostrophic-velocity)=
### Example: geostrophic velocity, emergent from a map of SSH

*A relationship the SSH score never trained on*

:::{prf:assumption} A1 · Geostrophic balance
:label: asm-evaluation-stack-quantity-1

At the scales mapped, the surface flow balances the pressure gradient set by the sea-surface height $\eta$, with gravity $g$ and Coriolis parameter $f$.
:::

:::{prf:assumption} A2 · Away from the equator
:label: asm-evaluation-stack-quantity-2

$f \neq 0$ over the region scored.
:::

$$
\vect{u}_g = \underbrace{\frac{g}{f}}_{\text{A2}} \underbrace{\hat{\vect{k}} \times \nabla \eta}_{\text{A1}}
$$

The currents read the gradient of $\eta$, so they weigh small scales that an SSH score barely sees. A map that wins on SSH can lose on currents, scored against drifters; a map whose Spec carries geostrophy (QG) gets the currents with the SSH.

(evaluation-stack-quantity-emergent-risk-a-heuristic)=
## Emergent risk, a heuristic

**The error of an emergent quantity is inherited.** As a heuristic, not a theorem: the risk on $G$ is the in-distribution risk on the parts of $\vect{x}$ that $G$ reads, magnified by how sharply it reads them, plus any structural bias the structure leaves on $G$.

*Emergent risk at a design point d, in environment ξ (a heuristic)*

$$
R_\text{em}(d \mid \xi) \approx \|\nabla G\|^2 R_\text{ID}^{(G)}(d \mid \xi) + B_\text{struct}^{(G)}(d, M_\text{true})
$$

Here $R_\text{ID}^{(G)}$ is the in-distribution risk on the components $G$ reads, and $B_\text{struct}^{(G)}$ the bias the structure leaves on $G$ against the true mechanism $M_\text{true}$. When the structure enforces $G$ (geostrophy built into QG), the second term vanishes. The [condition page](#evaluation-stack-condition) splits $R_\text{ID}$ itself.

(evaluation-stack-quantity-the-ladder)=
## The ladder

**The targeted field.** The quantity the inference fitted, scored on held-out cases.

**A derived variable.** Currents from SSH, a column mass from a concentration.

**A statistic.** A spectrum, a distribution, the effective resolution of a map [@ballarotta2019].

**Extremes.** The tail the mean score barely weighs.

**Behaviour.** Stability in a long rollout, budgets, invariants. GeoBench's [score families](#lens-geobench-scores) are the rungs from the second on.

(evaluation-stack-quantity-the-running-examples)=
## The running examples

| Rung | Sea-surface height | Methane plume |
|---|---|---|
| targeted | SSH at withheld tracks | the emission rate $Q$ |
| derived | geostrophic currents against drifters | the concentration where no pixel was observed |
| statistic | the wavenumber spectrum (`psd_score`) | the plume's extent |
| extremes | the strongest eddies | the largest emitters, scored on their own |
| behaviour | the drift of potential vorticity in a rollout (`pv_drift`) | the plume's mass budget |

(evaluation-stack-quantity-learnable-version)=
## Learnable version

**Learned features.** A distance in an embedding of the field sees structure a point-wise score misses, and is easy to game: a model can learn the features without the physics.

(evaluation-stack-quantity-failures)=
## Failures

**Only targeted quantities is over-generous.** Structural bias hides wherever the target does not look.

**A quantity the model cannot represent at all is over-strict.** It fails every design point and tells them apart not at all.

(evaluation-stack-quantity-where-it-meets-the-other-levels)=
## Where this level meets the others

**With the inference stack.** The quantity is defined against the target: what was targeted is in-distribution or out-of-distribution skill, everything else is emergent.

**With the model stack.** A quantity that $H_\text{CL}$ or $H_\text{SA}$ forces is where emergent skill comes from, and an emergent failure points at the level whose structure should have forced it.
