---
title: "The learned policy"
subtitle: "GeoStack · lens 3 · the decision stack"
short_title: "The learned policy"
description: "The Replace tier of the decision stack: a map from the belief to an action, learned once by imitating the planner or by reinforcement learning, that stands in for the planning solve."
label: "decision-stack-policy"
date: "2026-12-20"
---

+++ {"part": "abstract"}

The learned policy is the Replace tier of the [decision stack](#decision-stack): a map from the belief to an action, $\pi(\vect{a} \mid q; \gvect{\phi})$, learned once and then used in place of the [planning solve](#decision-stack-solve). Each new decision is one pass, with no imagined futures and no inference solves inside them. Like the [emulator](#model-stack-emulator) and the [amortized posterior](#inference-stack-amortized), it is a hypothesis again: it is scored against the planner it replaced, by regret, and it inherits every Spec choice of the four stacks that made its training loops.

+++

(decision-stack-policy-where-it-sits)=
## Where it sits

**It pays the planning in advance.** The planning solve imagines K futures at every step, each with an inference solve inside. The learned policy runs those loops offline, on simulated scenarios, and then answers any new belief in one pass.

**The UAV twin already has one.** Its policy is a table from value iteration, computed before flight and looked up during it. A table is the simplest learned policy; it stops being one only when it has to be recomputed at every step.

(decision-stack-policy-example-imitating-the-planner)=
### Example: imitating the planner

*The policy trained on the planner's choices*

:::{prf:assumption} A1 · The planner is the teacher
:label: asm-decision-stack-policy-1

For any belief $q$, the planning solve returns an action $\vect{a}^\star(q)$, and that action is taken as correct.
:::

:::{prf:assumption} A2 · Beliefs from the loops the policy will meet
:label: asm-decision-stack-policy-2

The beliefs are drawn from simulated closed loops run under the policy being trained, $q \sim p_\pi(q)$, so that it learns from the states its own mistakes lead to.
:::

$$
\gvect{\phi}^\star = \mathrm{argmin}_{\gvect{\phi}} \underbrace{\mathbb{E}_{p_\pi(q)}}_{\text{A2}} [-\log \pi(\underbrace{\vect{a}^\star(q)}_{\text{A1}} \mid q; \gvect{\phi})]
$$ (eq-decision-stack-policy-imitation)

A2 is what separates this from plain regression on the planner's outputs: a policy trained only on the beliefs the planner visits drifts, at use, into beliefs it never saw, and its errors compound. Drawing them from the policy's own loops, and asking the planner what it would have done there, is the fix. Reinforcement learning drops A1: it minimises the expected cost {eq}`eq-decision-stack-utility-objective` directly over simulated loops, with no planner to copy, and so can do better than a planner that was itself approximate.

(decision-stack-policy-the-ladder)=
## The ladder

**A table.** One action per discrete belief, from value iteration: the UAV twin's policy.

**A feedback law.** A fixed map from the estimate to the action, such as a gain on the analysed state.

**A policy on the belief.** A network from $q_t$, or a summary of it, to an action: imitation or reinforcement learning on simulated loops.

**A policy on the data.** A network from the observations straight to the action, which skips the belief. It is the decision-side version of the amortized bypass on the [cost plane](#cost-plane): learning the inference and the decision at once, end to end.

(decision-stack-policy-checked-against-the-planner)=
## Checked against the planner

**Its reference is the planner, not the data.** Case by case, on held-out scenarios, the learned policy's realised cost is compared with the planner's, and the difference is its regret. Over many scenarios the comparison is a paired contrast, as on the evaluation stack's [solve](#evaluation-stack-solve).

**Where the planner cannot be run, the truth gives a bound, not a reference.** In simulation the hidden state of each scenario is known, so the best action given that state can be found and the policy's cost held against it. That comparator is clairvoyant: it sees what no belief-based policy can, so even the optimal policy shows a gap (guessing a fair coin costs one half on average, the clairvoyant nothing). The gap is a bound on the regret; the regret itself needs a reference policy solved under the same information as the learned one, such as a slower planner on a smaller case.

(decision-stack-policy-the-running-examples)=
## The running examples

| Rung | Methane plume | Sea-surface height |
|---|---|---|
| table | a weekly flight list per region from a small MDP | (none in the stack) |
| feedback law | fly every site whose posterior mean exceeds a threshold | steer the glider down the analysed gradient |
| policy on the belief | a tasking network trained on simulated basins | a sampling network trained on QG twins |
| policy on the data | a network from yesterday's scenes to today's flights | (none in the stack) |

(decision-stack-policy-failures)=
## Failures

**Outside the scenarios it was trained on.** A policy answers any belief, including beliefs unlike any in training, and it does not say when it is guessing. A new basin, a new regulation or a new satellite is a shift, and the evaluation stack's [condition level](#evaluation-stack-condition) is where it is tested.

**It games the cost.** A policy trained by reinforcement learning finds whatever the cost rewards, including what the cost forgot to forbid. The [utility](#decision-stack-utility) page's over-constrained failure is learned perfectly.

**It inherits every Spec choice of four stacks.** The model, the noise, the target, the utility and the action set are all baked into its training loops. A wrong one is learned perfectly, and no amount of training reveals it.

(decision-stack-policy-where-it-meets-the-other-levels)=
## Where this level meets the others

**With the amortized posterior.** The [amortized posterior](#inference-stack-amortized) maps data to a belief in one pass; the learned policy maps the belief to an action in one pass. Composed, they are the policy on the data.

**With the proxy score.** Evaluating a policy needs closed loops over many scenarios, which is the most expensive evaluation in the stacks; the evaluation stack's [proxy score](#evaluation-stack-proxy) is where a cheaper stand-in is chosen and checked.
