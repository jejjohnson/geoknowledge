---
title: "The utility"
subtitle: "GeoStack · lens 3 · the decision stack"
short_title: "The utility"
description: "The first Spec level of the decision stack: what a good outcome costs or earns, for whom, over what horizon, and how risk is weighed."
label: "decision-stack-utility"
date: "2026-12-20"
---

+++ {"part": "abstract"}

The utility is the first Spec level of the [decision stack](#decision-stack): what a good outcome costs or earns, for whom, over how long, and how its risk is weighed. It is written as a stage cost $\mathcal{J}_t(\vect{x}_t, \vect{a}_t)$, a horizon, a discount and a risk measure. It is the most global choice of the stack, because every plan is only as good as the cost it minimises, and it is the level where the values of the people who act are written down.

+++

(decision-stack-utility-where-it-sits)=
## Where it sits

**It is the decision stack's score.** The inference stack's [score](#inference-stack-score) says how good a candidate explanation of the data is; the utility says how good a candidate action is, given what we believe. The two are different functions even when they look alike: a squared error can be both a likelihood and a cost, and the [membership tests](#membership-tests-the-decision-stack) send each to its own stack.

**It is not the evaluation metric.** The evaluation stack's [metric](#evaluation-stack-metric) judges a method after the fact; the utility drives the choice. A policy can be scored by a metric that differs from the cost it was planned on, and the gap between them is how gaming is caught.

(decision-stack-utility-example-the-expected-cost-over-a-horizon)=
### Example: the expected cost over a horizon

*The planning objective the rest of the stack minimises*

:::{prf:assumption} A1 · Costs add over steps
:label: asm-decision-stack-utility-1

The cost of a run is a sum of stage costs $\mathcal{J}_t(\vect{x}_t, \vect{a}_t) \in \mathbb{R}$, one per step, plus nothing at the end.
:::

:::{prf:assumption} A2 · A discount
:label: asm-decision-stack-utility-2

A cost $t$ steps away counts $\gamma^t$ times a cost now, with $0 < \gamma \le 1$.
:::

:::{prf:assumption} A3 · Risk neutral
:label: asm-decision-stack-utility-3

Uncertain outcomes are weighed by their mean, under the belief $q_0$ and the policy $\pi$.
:::

$$
\mathcal{J}(\pi) = \underbrace{\mathbb{E}_{q_0, \pi}}_{\text{A3}} \underbrace{\sum_{t=0}^{T-1}}_{\text{A1}} \underbrace{\gamma^t}_{\text{A2}} \mathcal{J}_t(\vect{x}_t, \vect{a}_t)
$$ (eq-decision-stack-utility-objective)

The expectation runs over everything the decision maker does not know: the state, the parameters, and the observations still to come, which the policy will react to. With $T = 1$ it is the judgement lens's expected loss {eq}`eq-lens-judgement-bayes`. Replacing A3 by a risk measure, the mean of the worst $\alpha$ fraction of outcomes (the conditional value at risk), gives A3′; it reads the tail of the belief rather than its centre, which is why it asks more of the [uncertainty](#model-stack-uncertainty) level.

(decision-stack-utility-the-ladder)=
## The ladder

**One step.** Act once on the current belief and pay once: the judgement lens's rule, and the case where nothing that happens next depends on the choice.

**A horizon and a discount.** Costs accrue over $T$ steps and later ones count less. The horizon is a commitment: a leak that grows for a year is invisible to a plan that looks one week ahead.

**A risk measure.** The mean is replaced by a quantile or a tail mean, for decisions where one bad outcome outweighs many good ones: a missed super-emitter, a flooded city.

**Several objectives with stated weights.** Emissions avoided against money spent against people's time; the weights say whose costs count and by how much, and the [decisions course](#course-decisions) makes them explicit rather than hiding them in a single number.

**A utility learned from choices.** When the weights are not known, they can be inferred from the decisions people made (inverse reinforcement learning). This is the level's learnable version, and its risk is learning what people did rather than what they should have done.

(decision-stack-utility-the-running-examples)=
## The running examples

| Rung | Methane plume | Sea-surface height |
|---|---|---|
| one step | fly or not, scored by the expected emissions found | sample here or not, scored by the expected variance removed |
| horizon | emissions over a season, with leaks that turn on and off | the day-5 forecast error of an eddy's position |
| risk | the tail: the chance of missing a super-emitter | the chance that a route meets an eddy it did not expect |
| stated weights | the regulator's tonnes against the operator's crews | the forecast's skill against ship time |
| learned | weights inferred from past repair decisions | (none in the stack) |

(decision-stack-utility-failures)=
## Failures

**Over-constrained: a cost that leaves out what people care about.** A policy optimises exactly what it is given. Score a tasking policy by detections and it flies where detections are easy rather than where emissions are large; this is Goodhart's law, taught in [decisions Part IV](#course-decisions-part-4).

**Under-constrained: a flat cost.** When many actions cost almost the same, the plan is decided by noise in the belief or in the solve, and it changes from run to run for no reason a person could defend.

(decision-stack-utility-from-the-data-side)=
## From the data side

**The utility says which part of the joint matters.** In jejjohnson's [game of dependencies](#model-stack-data-first) every dependency is added because the data show it; the utility adds a reason to care about one of them more than the rest. A quantity that changes neither the cost nor anything that will feed the cost later, through the transition or the observations, can be modelled crudely without changing any decision.

(decision-stack-utility-where-it-meets-the-other-levels)=
## Where this level meets the others

**With the target.** The [target](#inference-stack-target) needs the unknowns the cost reads and every unknown that predicts them or the data to come: a belief sufficient for the future costs, not only for today's. A velocity the cost never scores still decides where the next position lands. The digital twin's quantity of interest is the part the cost reads; the belief it is computed from is usually larger.

**With the action.** The cost is a function of the action, so the [action](#decision-stack-action) level decides what the cost can even be asked about.
