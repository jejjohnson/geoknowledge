---
title: "The target"
subtitle: "GeoStack · lens 3 · the inference stack"
short_title: "Target"
description: "The target level of the inference stack: which parts of the model anatomy the data are asked to inform, from the initial state to a whole level of the model stack, and how to tell when the data can separate them."
label: "inference-stack-target"
date: "2026-12-20"
---

+++ {"part": "abstract"}

The target is the first and most global choice of the [inference stack](#inference-stack): which unknowns the data are asked to inform. Everything left of the bar in a posterior is a target; everything right of it is fixed. This page reads the target off the [model anatomy](#model-stack-data-first-the-general-form-the-model-anatomy), as a ladder from the initial state to a whole level of the model stack, and says how to tell when the data can separate what we ask of them.

+++

(inference-stack-target-where-it-sits)=
## Where it sits

**The target is the part of the joint we refuse to fix.** The model stack writes the joint $p(\vect{x}_{0:T}, \vect{y}_{1:T}, \gvect{\theta}, \vect{w} \mid \vect{u}_{0:T})$. The inference stack conditions it on the data, and the target is what stays to the left of the bar. With everything unknown it is the full posterior:

*The full target: every state and every parameter*

$$
p(\vect{x}_{0:T}, \gvect{\theta}, \vect{w} \mid \vect{y}_{1:T}, \vect{u}_{0:T}) \propto p(\vect{x}_{0:T}, \vect{y}_{1:T}, \gvect{\theta}, \vect{w} \mid \vect{u}_{0:T})
$$

Every narrower target is this one with some unknowns fixed or integrated out. Fixing one moves it to the model stack, at the level that owns it; integrating one out keeps its uncertainty but stops asking the data about it.

**The model stack decides what can be a target.** A deterministic transition (strong constraint) makes every state a function of $\vect{x}_0$, so the target shrinks to $p(\vect{x}_0, \gvect{\theta}, \vect{w} \mid \vect{y}_{1:T})$. A transition with spread (weak constraint) makes every state an unknown. The architecture's pooling decides whether a parameter is one number, one per element, or a field. The target only picks from what the model stack has laid out.

(inference-stack-target-the-ladder)=
## The ladder

**The initial state.** The data inform where the system starts, and the model carries it forward. This is strong-constraint 4D-Var; optimal interpolation, with no dynamics, targets the map itself.

**Then shared parameters.** A diffusivity, a drag coefficient, an emission rate: one value that every step and every observation depends on. These are the scientific ML lens's estimation targets.

**Then parameters that vary in space and time.** $\gvect{\theta}_i$ per element, then $\gvect{\theta}(t)$, then $\gvect{\theta}(\vect{s}, t)$. This is jejjohnson's game of dependencies read as a choice of target: how far each parameter is allowed to differ, with partial pooling in the middle. The [architecture page](#model-stack-architecture) draws the three pooling forms.

**Then model error.** Weak constraint makes the transition's spread an unknown at every step, so the data can blame the model rather than only the start.

**Then a level of the model stack.** At the far end the unknown is a hypothesis $H$ itself, ranked by its evidence. This is Gupta's [outer loop](#outer-loop), whose [four inferences](#lens-mathematical-modelling-revise) climb this far, and it is how the model stack is revised from data.

*The evidence of a hypothesis: the parameters integrated out*

$$
p(\vect{y} \mid H) = \int p(\vect{y} \mid \gvect{\theta}, H) p(\gvect{\theta} \mid H) \mathrm{d}\gvect{\theta}
$$ (eq-inference-stack-target-evidence)

**Learning and bilevel targets are rungs of the same ladder.** When the unknown is the weight of a network inside the model (a closure $p$ trained online), the target is a parameter like any other, but it is shared across every case. When the unknown is chosen to make another inference work well, the target is bilevel: an outer target judged through an inner one.

(inference-stack-target-example-the-target-shrinks-under-strong-constraint)=
### Example: the target shrinks under strong constraint

*Two assumptions that turn a posterior over trajectories into one over a start*

:::{prf:assumption} A1 · A deterministic transition
:label: asm-inference-stack-target-1

The transition puts all its mass on the solve: $\vect{x}_t = \mathcal{M}_{0 \to t}(\vect{x}_0; \gvect{\theta})$.
:::

:::{prf:assumption} A2 · Known parameters
:label: asm-inference-stack-target-2

$\gvect{\theta}$ and $\vect{w}$ are fixed at values set elsewhere.
:::

$$
p(\vect{x}_{0:T} \mid \vect{y}_{1:T}) \propto \underbrace{\delta(\vect{x}_{1:T} - \mathcal{M}_{0 \to 1:T}(\vect{x}_0))}_{\text{A1}} \underbrace{p(\vect{x}_0) \prod_{t=1}^{T} p(\vect{y}_t \mid \mathcal{M}_{0 \to t}(\vect{x}_0))}_{\text{A1, A2: a posterior over } \vect{x}_0 \text{ alone}}
$$

The target is the initial state alone, and every error of the model has to be paid for by it. Drop A1 and the model error joins the target (weak constraint, the [uncertainty page](#model-stack-uncertainty-example-4d-var)); drop A2 and the parameters join it, which is where identifiability starts to bite.

(inference-stack-target-can-the-data-separate-them)=
## Can the data separate them?

**A target is only as good as its identifiability.** Two unknowns that move the predicted observations the same way cannot both be learned from those observations: a larger emission rate and a slower wind both make a denser plume. The posterior then has a ridge, and the data trade one unknown against the other.

**The local test is the averaging kernel.** At the analysis, compare the curvature the data add with the curvature the prior already had. Where the data add little, the posterior is held by the prior, not learned; with a flat prior those directions have a near-zero eigenvalue and the posterior is a ridge. The averaging kernel $\partial \hat{\vect{x}} / \partial \vect{x}$ says how much of a change in the truth the estimate would see, and its trace, the degrees of freedom for signal, counts how many directions the data inform. In the stack: `argminax.diagnose` `averaging_kernel`, `degrees_of_freedom` and `information_content`; the [approximation page](#inference-stack-approximation) uses the same curvature for the Laplace spread.

**The global test is the evidence.** Adding an unknown always fits better; the evidence $p(\vect{y} \mid H)$ pays for it by integrating it out, so a target that is too rich for the data loses. In the stack: `gaussx` `log_marginal_likelihood` for Gaussian models, and `argminax.diagnose` `evidence` for its Laplace estimate at a minimum.

(inference-stack-target-the-running-examples)=
## The running examples

| Rung | Sea-surface height | Methane plume |
|---|---|---|
| initial state | $\vect{x}_0$ of the window (`StrongFourDVar`) | not needed: the plume is steady |
| shared parameters | the eddy closure's $\gvect{\theta}$, learned through the cycle | the rate $Q$ (`infer_emission_rate`) |
| in space and time | an eddy diffusivity $\kappa(\vect{s}, t)$ | $Q(t)$ (`infer_emission_timeseries`); per-facility rates, pooled by type |
| model error | each step's spread (`WeakFourDVar`) | none for a steady plume; turning the wind into an unknown is a richer target, not model error |
| a level | QG against the primitive equations, by evidence | a Gaussian plume against puffs, by evidence |

**For SSH, the usual target is too small.** Strong-constraint 4D-Var asks the tracks only about $\vect{x}_0$, so a QG error is blamed on the start and the analysis is pulled off the data.

**For the plume, the usual target is too large.** Asking one scene for $Q$, the wind and the source location at once runs straight into the rate-and-wind ridge; the wind is better taken from a reanalysis and the source from the image, so that $Q$ is the only unknown.

(inference-stack-target-failures)=
## Failures

**Over-constrained: too few unknowns.** Every error is blamed on the ones left, so they are biased and their spread is too narrow.

**Under-constrained: too many unknowns.** The data trade one against another, so the posterior is a ridge and each marginal is wide. The fix is a prior that carries real information, partial pooling, or a smaller target, not a better solver.

(inference-stack-target-from-the-data-side)=
## From the data side

**In jejjohnson's game, the target is the latent.** The latent is the state $\vect{x}$, whatever the data do not show directly, and each move across the grid adds something to infer: a latent per observation, a latent that depends on time and space, a latent with dynamics. Pooling decides whether the parameters are targets per element or shared ones; the target level is where that decision is turned into a posterior.

(inference-stack-target-where-it-meets-the-other-levels)=
## Where this level meets the others

**With the model stack.** It picks from what the model stack lays out, and every unknown it fixes moves back there.

**With the score.** The [score](#inference-stack-score) is the function the target is judged by; a richer target needs a score that can see it.

**With the evaluation stack.** The evaluation stack's [quantity](#evaluation-stack-quantity) is defined against the target: skill on what was targeted is in-distribution or out-of-distribution, and skill on anything else is emergent.
