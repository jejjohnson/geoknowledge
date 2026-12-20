---
title: "The planning solve"
subtitle: "GeoStack · lens 3 · the decision stack"
short_title: "The planning solve"
description: "The Execute tier of the decision stack: the Bellman equation driven down by enumeration, tree search or model-predictive control, which is 4D-Var run forwards."
label: "decision-stack-solve"
date: "2026-12-20"
---

+++ {"part": "abstract"}

The planning solve is the Execute tier of the [decision stack](#decision-stack): it finds the actions that drive down the expected cost the [utility](#decision-stack-utility) defines, under the [planning approximation](#decision-stack-approximation). Its iteration is the Bellman equation, solved by enumeration over a small set, by tree search over sampled futures, or by model-predictive control (MPC) through the model's adjoint. MPC is 4D-Var run forwards, with the action in place of the initial state, and it uses the same adjoint. Each imagined future runs an inference solve, and each inference solve runs the model, so this is the loop that wraps the other two.

+++

(decision-stack-solve-where-it-sits)=
## Where it sits

**It is verified, not assumed.** With unlimited compute, a deeper search and a longer optimisation bring the plan closer to the one its Spec defines; that is why it is Execute. Its error is measured against that plan, not against the world.

**It wraps the inference solve.** To ask what an action would buy, the planner imagines the observation it might see and updates the belief on it. Each imagined update is an inference solve, so the [execute loop](#execute-loop-the-decision-loop) gains a ring.

(decision-stack-solve-the-bellman-equation)=
## The Bellman equation

The value of a belief is the best one-step cost plus the discounted value of the belief that follows:

$$
V_t(q_t) = \min_{\vect{a} \in \mathcal{A}} \mathbb{E}_{q_t}[\mathcal{J}_t(\vect{x}_t, \vect{a})] + \gamma \mathbb{E}_{p(\vect{y}_{t+1} \mid q_t, \vect{a})}[V_{t+1}(q_{t+1})]
$$ (eq-decision-stack-bellman)

where $q_{t+1}$ is the belief after acting with $\vect{a}$ and seeing $\vect{y}_{t+1}$, and $V_T = 0$. With $T = 1$ it is the judgement lens's rule {eq}`eq-lens-judgement-bayes`. Every rung of the ladder below is a way of evaluating the right-hand side without enumerating every belief.

(decision-stack-solve-example-mpc-as-4d-var-run-forwards)=
### Example: MPC as 4D-Var run forwards

*The same adjoint, a different control variable*

:::{prf:assumption} A1 · Certainty equivalence over the horizon
:label: asm-decision-stack-solve-1

The plan starts from the analysis $\hat{\vect{x}}_0$ and runs the deterministic part of the transition, $\vect{x}_{t+1} = \mathcal{M}_t(\vect{x}_t, \vect{a}_t)$.
:::

:::{prf:assumption} A2 · Differentiable model and cost
:label: asm-decision-stack-solve-2

$\mathcal{M}_t$ and $\mathcal{J}_t$ have gradients in $\vect{x}$ and $\vect{a}$, and the actions are continuous.
:::

:::{prf:assumption} A3 · Receding horizon
:label: asm-decision-stack-solve-3

Only the first action is applied; the plan is solved again at the next step from the new analysis.
:::

$$
\vect{a}^\star_{0:H-1} = \mathrm{argmin}_{\vect{a}_{0:H-1}} \sum_{t=0}^{H-1} \gamma^t \mathcal{J}_t(\vect{x}_t, \vect{a}_t) \text{ subject to } \underbrace{\vect{x}_{t+1} = \mathcal{M}_t(\vect{x}_t, \vect{a}_t)}_{\text{A1}}, \underbrace{\vect{x}_0 = \hat{\vect{x}}_0}_{\text{A1, A3}}
$$ (eq-decision-stack-solve-mpc)

Strong-constraint 4D-Var minimises a cost over the initial state, subject to the same model, and gets its gradient from one adjoint run backwards. MPC minimises a cost over the actions, subject to the same model, and under A2 gets its gradient from the same adjoint. The two differ in which variable is free and in which way the window faces: 4D-Var looks back over observations already made, MPC looks forward over costs still to come. Reading $\exp(-\mathcal{J}_t)$ as a likelihood of a good outcome makes the analogy exact: planning becomes inference over actions, which is control as inference [@levine2018control].

(decision-stack-solve-the-ladder)=
## The ladder

**Closed form.** Linear dynamics, a quadratic cost and Gaussian noise give a feedback law from a Riccati equation; with one step and a few actions, the expected cost is computed for each and the smallest taken.

**Enumeration.** Value iteration over a small discrete set of states and actions, as the UAV twin solves its damage MDP.

**Tree search.** Sample futures, actions and observations, and back the values up a tree; it scales to beliefs because it only visits the ones a plan can reach.

**MPC through the adjoint.** Continuous actions and a differentiable model: gradient descent on {eq}`eq-decision-stack-solve-mpc`, re-solved each step.

**Its learnable version.** Learned heuristics inside the search: a value estimate at the leaves, or a prior over which actions to try first. Once the heuristic decides alone, with no search, it is the [learned policy](#decision-stack-policy).

(decision-stack-solve-the-running-examples)=
## The running examples

| Rung | Methane plume | Sea-surface height |
|---|---|---|
| closed form | fly or not at one site, two expected costs compared | (none: the routing problem is not linear-quadratic) |
| enumeration | a greedy knapsack over sites each week | choose among a few glider headings |
| tree search | flights planned over sampled leak histories | (none in the stack) |
| MPC | (none: the actions are discrete) | a glider path optimised through the QG adjoint |

(decision-stack-solve-checks-and-failures)=
## Checks and failures

**Check it against brute force where brute force is possible.** On a small problem, the planning solve must reproduce enumeration; a deeper search must not make the plan worse in expectation.

**A horizon cut too short is myopic.** A plan that looks one week ahead cannot see a leak that grows for a year; its error does not shrink with more search, only with a longer horizon, which is a Spec choice.

**A planner exploits its model.** It searches for the actions the model scores best, and so finds the model's errors before anything else does. With an [emulator](#model-stack-emulator) in the loop, an action outside the emulator's training range can look excellent and do nothing; emulator error enters through the transition, and the planner amplifies it.

(decision-stack-solve-where-it-meets-the-other-levels)=
## Where this level meets the others

**With the inference solve.** Both iterate on a cost through the same model and, for gradient methods, the same adjoint; the [inference solve](#inference-stack-solve) looks back over data, this one looks forward over costs.

**With the learned policy.** The planning solve runs at every step; the [learned policy](#decision-stack-policy) pays for it once, offline.
