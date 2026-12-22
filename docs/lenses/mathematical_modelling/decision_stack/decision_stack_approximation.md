---
title: "The planning approximation"
subtitle: "GeoStack · lens 3 · the decision stack"
short_title: "The planning approximation"
description: "The third Spec level of the decision stack: how much of the belief the planner carries into the future, from certainty equivalence to the full POMDP."
label: "decision-stack-approximation"
date: "2026-12-20"
---

+++ {"part": "abstract"}

The planning approximation is the third Spec level of the [decision stack](#decision-stack): how much of the belief the planner carries when it imagines the future. Planning exactly over beliefs is a partially observed Markov decision process (POMDP) [@kaelbling1998pomdp], and it is intractable for any state worth modelling. The rungs below it keep less of the belief: a point (certainty equivalence, as the UAV twin of {cite:t}`kapteyn2021digitaltwin` does), the belief now but not later (QMDP), one step of information, or a short horizon over sampled beliefs. It is to this stack what the [approximation](#inference-stack-approximation) is to the inference stack.

+++

(decision-stack-approximation-where-it-sits)=
## Where it sits

**It is Spec, not Execute.** Unlimited compute at plan time does not turn certainty equivalence into a POMDP: the plan it converges to is the best plan for a world whose state is known, and that is a different plan. By the [tier test](#membership-tests-the-tier-test), what still changes the answer in the limit is a commitment.

**It decides whether looking is ever worth it.** The value of an observation is the drop in expected cost it buys by changing the belief. A planner that does not carry the belief cannot see that drop.

(decision-stack-approximation-example-certainty-equivalence)=
### Example: certainty equivalence

*Planning on the most probable state, and what it cannot see*

:::{prf:assumption} A1 · The belief is replaced by a point
:label: asm-decision-stack-approximation-1

At plan time, $q_t$ is replaced by a point mass at its most probable value, $\hat{\vect{x}}_t = \mathrm{argmax}_{\vect{x}} q_t(\vect{x})$, and the parameters likewise.
:::

:::{prf:assumption} A2 · The future is planned as if observed
:label: asm-decision-stack-approximation-2

The planner treats every future state as known when it is reached: a Markov decision process on $\vect{x}$, not on $q$.
:::

$$
\vect{a}_t^\text{CE} = \mathrm{argmin}_{\vect{a}} \underbrace{\mathcal{J}_t(\hat{\vect{x}}_t, \vect{a})}_{\text{A1}} + \gamma \underbrace{\mathbb{E}_{p(\vect{x}_{t+1} \mid \hat{\vect{x}}_t, \vect{a})}[V^\text{MDP}_{t+1}(\vect{x}_{t+1})]}_{\text{A2}}
$$ (eq-decision-stack-approximation-ce)

where $V^\text{MDP}$ is the value of the fully observed problem. The UAV twin plans this way: it solves the MDP on the damage states by value iteration, then acts on the most probable damage. Under A1 and A2 an observation action changes no term of {eq}`eq-decision-stack-approximation-ce`, because a state taken as known has nothing left to learn. So certainty equivalence never chooses to look for the sake of looking, and its value of information is zero by construction. For linear dynamics, a quadratic cost and Gaussian noise, with an observation model the action does not change, it is exact (the separation principle); once the action chooses what is observed, as on the observation rung, it is not, because it puts no value on sensing; everywhere else it is a bet that the belief is narrow enough not to matter.

**QMDP keeps the belief now, not later.** Replace A1 by an average over $q_t$ but keep A2: $\vect{a}_t = \mathrm{argmin}_{\vect{a}} \mathbb{E}_{q_t}[\mathcal{J}_t(\vect{x}_t, \vect{a}) + \gamma \mathbb{E}[V^\text{MDP}_{t+1}(\vect{x}_{t+1})]]$. It hedges across states it is unsure of, but still assumes all doubt vanishes after one step, so it too never pays to look.

(decision-stack-approximation-the-ladder)=
## The ladder

**Certainty equivalence.** Plan on the point estimate. Cheap, and blind to information.

**QMDP.** Average the fully observed values over today's belief. It hedges, but it does not seek information.

**One step of information.** Score each action by the cost after one more observation, averaged over what that observation might show: the myopic value of information, or the expected free energy $G(a)$ of the [free-energy page](#lens-mathematical-modelling-free-energy) when the utility is information. The first rung that can choose to look.

**A receding horizon over sampled beliefs.** Plan a few steps ahead over sampled futures, each with its own updated belief, act on the first step, then plan again.

**The full POMDP.** Plan over the belief itself, for the whole horizon. Exact, and intractable beyond small discrete problems.

**Its learnable version.** A learned summary of the belief, a few numbers that the planner treats as the state, chosen so that planning on them loses little.

(decision-stack-approximation-the-running-examples)=
## The running examples

| Rung | Methane plume | Sea-surface height |
|---|---|---|
| certainty equivalence | rank sites by the posterior mean of $Q$ | send the glider to the analysed eddy edge |
| QMDP | rank sites by the expected repair value over the posterior of $Q$ | hedge the route across the ensemble's eddy positions |
| one step of information | fly where the posterior of $Q$ is wide and the decision could flip | sample where the ensemble spread is largest, as an observing-system simulation ranks it |
| receding horizon | plan a month of flights over intermittent leaks | plan a glider's next few days through the ensemble |

(decision-stack-approximation-failures)=
## Failures

**Over-confident: it never looks.** Certainty equivalence and QMDP treat information as free or worthless. A tasking policy built on them keeps flying the sites it already believes are large and never checks the ones it is unsure of.

**Unaffordable: the full POMDP.** The exact rung is right and cannot be run; the planning solve has to cut it down, and how it does that is the next level.

(decision-stack-approximation-from-the-data-side)=
## From the data side

**A narrow belief is not enough to make the rungs agree.** When the data pin the state down today, the belief is close to a point, but the noise in the transition can spread it again tomorrow, and today's action may decide whether that spread is seen. Certainty equivalence assumes the future state will be known, so it never pays to look; the POMDP does. The rungs agree only when neither future uncertainty nor what the action reveals can change the best action, as with a deterministic transition from a known state, or an action that enters only the cost. They part where the data are thin or the future is noisy, which is exactly where the decision is worth making carefully.

(decision-stack-approximation-where-it-meets-the-other-levels)=
## Where this level meets the others

**With the inference approximation.** A planner that uses only the posterior mode does not need the inference stack to return more. A planner that reasons about information needs the posterior's spread and, for a risk-averse utility, its tail.

**With the planning solve.** Each rung fixes the problem the [planning solve](#decision-stack-solve) solves: an MDP for the first two, a tree over sampled futures for the next two.
