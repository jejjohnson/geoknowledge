---
title: "The decision stack"
subtitle: "GeoStack · lens 3 · the decision stack"
short_title: "The decision stack"
description: "What is done with the belief: the utility, the action and the planning approximation as Spec, the planning solve as Execute, the learned policy as Replace; the action closes the modelling cycle, as in a digital twin."
label: "decision-stack"
date: "2026-12-20"
---

+++ {"part": "abstract"}

The decision stack is the fourth of the [stacks](#three-stacks): what is done with the belief the [inference stack](#inference-stack) returns. The other three take every input as given; here part of the input is chosen, from the belief, and it changes what happens or what is seen next. Its **Spec** tier has three levels, the utility (what is valued), the action (what it can touch) and the planning approximation (how much of the belief the planner keeps). Its **Execute** tier is the planning solve, and its **Replace** tier is the learned policy. The digital twin of {cite:t}`kapteyn2021digitaltwin` is this stack on top of the other three, and the hub's modelling cycle closed by one arrow.

+++

(decision-stack-one-arrow-closes-the-loop)=
## One arrow closes the loop

**The modelling cycle already holds three of the four parts.** The [hub's cycle](#fig-lens-mathematical-modelling-2) splits the real-world system into a modelling track and an observing track, which meet at compare and feed the inner and the outer loop. A digital twin splits it the same way: a physical state that is never seen whole, a digital state that we chose to write down, and the observations that link them [@kapteyn2021digitaltwin]. What the cycle lacks is the return path from the belief to the world. The figure draws the cycle again with that path.

(fig-decision-stack-loop)=
::::{div}
:class: gs-figure

<div style="overflow-x:auto">
<div class="gs-flow gs-flow-levels gs-railed gs-mm-cycle gs-dt-loop">
<div><div class="gs-step gs-step-plain"><span class="gs-name">Real-world system</span><span class="gs-q"><b>Truth</b>: the physical state, never seen whole</span></div><span class="gs-rail gs-rail-decide" style="left:-48px;top:50%;bottom:0"></span><span class="gs-stub gs-stub-decide gs-stub-hr" style="left:-48px;right:100%;top:50%"></span></div>
<div class="gs-split gs-split-arms"><span class="gs-split-l"></span><span class="gs-split-r"></span><span class="gs-arm-lab gs-arm-lab-l">modelling</span><span class="gs-arm-lab gs-arm-lab-r">observing</span><span class="gs-rail gs-rail-decide" style="left:-48px;top:0;bottom:0"></span><span class="gs-rail gs-rail-dash" style="right:-22px;top:12px;bottom:0"></span><span class="gs-stub gs-stub-dash gs-stub-hl" style="left:calc(75% + 4px);right:-22px;top:12px"></span></div>
<div class="gs-pair"><div class="gs-step gs-step-assemble"><span class="gs-name">Model</span><span class="gs-q"><b>Transition</b>: how the twin's state moves on, given the forcing and the action</span></div><div class="gs-step gs-step-data"><span class="gs-name">Observations</span><span class="gs-q"><b>Likelihood</b>: how the data depend on the state, and on where we chose to look</span></div><span class="gs-rail gs-rail-decide" style="left:-48px;top:0;bottom:0"></span><span class="gs-rail" style="left:-22px;top:50%;bottom:0"></span><span class="gs-stub gs-stub-hr" style="left:-22px;right:100%;top:50%"></span><span class="gs-rail gs-rail-dash" style="right:-22px;top:0;bottom:0"></span><span class="gs-rail gs-rail-decide gs-rail-dash" style="right:-48px;top:50%;bottom:0"></span><span class="gs-stub gs-stub-decide gs-stub-dash gs-stub-hl" style="left:100%;right:-48px;top:50%"></span></div>
<div class="gs-join gs-join-arms"><span class="gs-join-head"></span><span class="gs-arm-lab gs-arm-lab-l">predictions</span><span class="gs-arm-lab gs-arm-lab-r">observations</span><span class="gs-rail gs-rail-decide" style="left:-48px;top:0;bottom:0"></span><span class="gs-rail" style="left:-22px;top:0;bottom:0"></span><span class="gs-rail gs-rail-dash" style="right:-22px;top:0;bottom:0"></span><span class="gs-rail gs-rail-decide gs-rail-dash" style="right:-48px;top:0;bottom:0"></span></div>
<div><div class="gs-step gs-step-orch"><span class="gs-name">Compare</span><span class="gs-q"><b>Evidence</b>: how well the forecast predicted the new data</span></div><span class="gs-rail gs-rail-decide" style="left:-48px;top:0;bottom:0"></span><span class="gs-rail" style="left:-22px;top:0;bottom:0"></span><span class="gs-rail gs-rail-dash" style="right:-22px;top:0;bottom:0"></span><span class="gs-rail gs-rail-decide gs-rail-dash" style="right:-48px;top:0;bottom:0"></span><span class="gs-rail-lab gs-rail-lab-up" style="right:calc(100% + 27px)">the belief is the next prior</span><span class="gs-rail-lab" style="left:calc(100% + 27px)">outer loop: the ladder</span></div>
<div class="gs-split gs-split-arms"><span class="gs-split-l"></span><span class="gs-split-r"></span><span class="gs-arm-lab gs-arm-lab-l">random</span><span class="gs-arm-lab gs-arm-lab-r">systematic</span><span class="gs-rail gs-rail-decide" style="left:-48px;top:0;bottom:0"></span><span class="gs-rail" style="left:-22px;top:0;bottom:0"></span><span class="gs-rail gs-rail-dash" style="right:-22px;top:0;bottom:0"></span><span class="gs-rail gs-rail-decide gs-rail-dash" style="right:-48px;top:0;bottom:0"></span></div>
<div class="gs-pair"><div class="gs-step gs-step-fit"><span class="gs-name">Inner loop</span><span class="gs-q"><b>Belief</b>: what we now think the state and the parameters are</span></div><div class="gs-step gs-step-plain"><span class="gs-name">Outer loop</span><span class="gs-q"><b>Ladder</b>: which rung to revise: noise, closures, architecture, laws, or the observing system</span></div><span class="gs-rail gs-rail-decide" style="left:-48px;top:0;bottom:0"></span><span class="gs-rail" style="left:-22px;top:0;height:50%"></span><span class="gs-stub" style="left:-22px;right:100%;top:50%"></span><span class="gs-rail gs-rail-dash" style="right:-22px;top:0;height:50%"></span><span class="gs-stub gs-stub-dash" style="left:100%;right:-22px;top:50%"></span><span class="gs-rail gs-rail-decide gs-rail-dash" style="right:-48px;top:0;bottom:0"></span><span class="gs-rail-lab gs-rail-lab-up gs-rail-decide" style="right:calc(100% + 53px)">control: the action changes the system</span><span class="gs-rail-lab gs-rail-decide" style="left:calc(100% + 53px)">tasking: the action changes what is seen</span></div>
<div class="gs-arrow gs-arrow-l"><span class="gs-rail gs-rail-decide" style="left:-48px;top:0;bottom:0"></span><span class="gs-rail gs-rail-decide gs-rail-dash" style="right:-48px;top:0;bottom:0"></span><span class="gs-arrow-label" style="left:calc(25% + 8px)">the belief</span></div>
<div><div class="gs-step gs-step-decide"><span class="gs-name">Decide</span><span class="gs-q"><b>Policy</b>: which action to take, given the belief: planned each time, or learned once</span></div><span class="gs-rail gs-rail-decide" style="left:-48px;top:0;height:50%"></span><span class="gs-stub gs-stub-decide" style="left:-48px;right:100%;top:50%"></span><span class="gs-rail gs-rail-decide gs-rail-dash" style="right:-48px;top:0;height:50%"></span><span class="gs-stub gs-stub-decide gs-stub-dash" style="left:100%;right:-48px;top:50%"></span></div>
</div>
</div>

:::{div}
:class: gs-figcap
The modelling cycle of the hub, closed by a decision. The grey rails are the hub's: the belief becomes the next prior, and a systematic misfit climbs the ladder. The two plum rails are new: control carries the action into the real-world system, tasking carries it into what is observed. Without the decide box this is the three stacks; with it, it is the digital-twin graph of {cite:t}`kapteyn2021digitaltwin`.
:::
::::

**In symbols, the joint gains one factor, the policy.** The forcing $\vect{u}_t$ stays exogenous, like the wind on QG. The action $\vect{a}_t \in \mathcal{A}$ is the part of the input that we choose, from the belief $q_t(\vect{x}_t, \gvect{\theta}) = p(\vect{x}_t, \gvect{\theta} \mid \vect{y}_{1:t}, \vect{a}_{0:t-1})$, which is the inference stack's filtering target:

$$
p(\vect{x}_{0:T}, \vect{y}_{1:T}, \gvect{\theta}, \vect{a}_{0:T-1} \mid \vect{u}_{0:T-1}) = p(\gvect{\theta}) p(\vect{x}_0) \prod_{t=1}^{T} \underbrace{p(\vect{x}_t \mid \vect{x}_{t-1}, \vect{u}_{t-1}, \vect{a}_{t-1}, \gvect{\theta})}_{\text{transition}} \underbrace{p(\vect{y}_t \mid \vect{x}_t, \gvect{\theta}, \vect{a}_{t-1})}_{\text{observation}} \underbrace{\pi(\vect{a}_{t-1} \mid q_{t-1})}_{\text{policy}}
$$ (eq-decision-stack-joint)

**Drop the policy and it is the joint the other stacks start from.** With the actions fixed from outside (an intervention), the policy factor drops out and {eq}`eq-decision-stack-joint` is the joint of the [game of dependencies](#model-stack-data-first), with the actions folded into the inputs. With a one-step horizon and no effect on the world, the decision is the judgement lens's rule {eq}`eq-lens-judgement-bayes`, which is why the action takes that lens's letter. The house registry lists a chosen control under $\vect{u}$; this stack writes the chosen part $\vect{a}$, so that what we pick and what we are given stay apart.

(decision-stack-a-zoom-at-every-level)=
## A zoom at every level

Each level opens up the way it does in the other stacks: a **ladder** from the weakest commitment to the strongest, a **learnable version**, a **front**, and Gupta's two ways to fail. The front here is decision value against cost: a plan can be accurate about the world and still choose badly, so the score is the loss that the decisions incur, not the error of the belief they were made on.

(fig-decision-stack-zoom)=
::::{div}
:class: gs-figure

:::{div}
:class: gs-scroll

```{image} ../../../images/lens_model_stack/decision_zoom-light.svg
:class: gs-only-light
:alt: The decision stack with a zoom at every level. Utility: one step, then a horizon with discounting, then a risk measure, then weights stated for several objectives. Action: a loss-only action, then one that changes the observation, then the parameters, then the transition. Planning approximation: certainty equivalence, QMDP, one-step value of information, a receding horizon, then the full POMDP. Planning solve: closed form, enumeration, tree search, model-predictive control with the adjoint. Replace: the learned policy.
```

```{image} ../../../images/lens_model_stack/decision_zoom-dark.svg
:class: gs-only-dark
:alt: The decision stack with a zoom at every level. Utility: one step, then a horizon with discounting, then a risk measure, then weights stated for several objectives. Action: a loss-only action, then one that changes the observation, then the parameters, then the transition. Planning approximation: certainty equivalence, QMDP, one-step value of information, a receding horizon, then the full POMDP. Planning solve: closed form, enumeration, tree search, model-predictive control with the adjoint. Replace: the learned policy.
```
:::

:::{div}
:class: gs-figcap
The decision stack with a zoom at every level, drawn generically. Each ladder runs from the weakest commitment to the strongest; each level has a learnable version, and the last tier replaces the planning solve outright.
:::
::::

The order runs from what to how, as in the other stacks. The utility is the most global choice, because it says what a good outcome is; the action says what we can do about it; the approximation says how much of the belief the plan uses; the solve only decides how fast we reach the plan the levels above define.

(decision-stack-the-digital-twin-graph)=
## The digital-twin graph, read through the stacks

**Every node of the digital twin but one already has an owner.** {cite:t}`kapteyn2021digitaltwin` write a digital twin as a dynamic decision network, a dynamic Bayesian network with decision nodes, and demonstrate it on a structural twin of an unmanned aerial vehicle whose wing takes damage in flight. Their rows are the nodes and factors of that graph; the last column is where each lives here.

| Their node or factor | In the UAV twin | Where it lives in the stacks |
|---|---|---|
| physical state $S_t$ | the wing as it is | the truth $\vect{x}^\star_t$; the [reference](#evaluation-stack-reference) stands in for it |
| digital state $D_t$ | damage parameters, kept "simple enough to enable tractable estimation" | the model stack's $\vect{x}_t$ and $\gvect{\theta}$; simpler than $S_t$ by the coarse-graining of the [architecture](#model-stack-architecture) |
| dynamics $p(D_t \mid D_{t-1}, U_{t-1})$ | how damage grows under a 2g or a 3g manoeuvre | the transition of the [model anatomy](#model-stack-data-first-the-general-form-the-model-anatomy), with the action as an input |
| assimilation $p(O_t \mid D_t)$ | 24 strain gauges given the damage | the observation likelihood, written by [uncertainty](#model-stack-uncertainty) |
| update, dynamics × assimilation | a predictor and a corrector | the [inference stack](#inference-stack): the filtering target, solved by sum-product, exact because the damage states are discrete |
| quantity of interest $p(Q_t \mid D_t)$ | strain, modal frequencies | the [target](#inference-stack-target) and the evaluation [quantity](#evaluation-stack-quantity) |
| reward $R_t$ | an error term, a health margin and a control cost | the error term is an evaluation [metric](#evaluation-stack-metric); the health margin and the control cost are the [utility](#decision-stack-utility) |
| control $U_t$ and policy | a manoeuvre chosen from the belief | new: the [action](#decision-stack-action) |
| planning as an MDP on MAP estimates | plan as if the damage were known | new: the [planning approximation](#decision-stack-approximation), its first rung |
| value iteration | the policy computed offline, then looked up | new: the [planning solve](#decision-stack-solve), and its table is a [learned policy](#decision-stack-policy) |
| calibration, then a frozen stiffness | experiments as actions, then a static parameter | the static-$\gvect{\theta}$ rung of the assumption ladder; an experiment is an observation action, chosen for what it says about $\gvect{\theta}$ |
| one model library, a digital state per asset | a fleet of twins | pooling in jejjohnson's [game of dependencies](#model-stack-data-first) |

**The new arrow is small on the page and large in what it changes.** Once the action depends on the belief, the data are no longer collected independently of the model: what we see next depends on what we believed and chose. Every stack still holds, but the evaluation of a fitted model now has a closed-loop cousin, the evaluation of a policy.

(decision-stack-the-running-examples-level-by-level)=
## The running examples, level by level

The same two applications as on every page. The rows are this stack's levels; the columns are the simplest choice and a richer one; the last column is the question the level's page asks.

(decision-stack-example-a-methane-plume)=
### Example: a methane plume

*Which sites to fly, and which to send a crew to.* This is the running example of the [decisions and incentives course](#course-decisions), a notification policy for the Permian, seen from inside the model.

| Level | Simplest | Richer | Zoom question |
|---|---|---|---|
| utility | tonnes of methane avoided, priced, minus the cost of flights and crews | a penalty for a missed super-emitter; the regulator's and the operator's weights stated apart | whose costs count? |
| action | which sites to overfly this week (observation) | and which to send a leak-detection-and-repair crew to (transition: a repair takes the site's $Q$ to near zero) | does looking or fixing come first? |
| approximation | rank sites by the posterior mean of $Q$ (certainty equivalence) | rank by the value of information: fly where the posterior of $Q$ is wide and the decision could flip | is a wide posterior worth a flight? |
| solve | a greedy knapsack each week | a receding horizon over intermittent leaks | how far ahead does a leak's on and off pattern matter? |
| replace | none in the stack | a tasking policy learned on simulated basins | trained on which leak populations? |

(decision-stack-example-sea-surface-height)=
### Example: sea-surface height

*Where to send the gliders.* We cannot steer the Gulf Stream, so every action here changes only what we see or what we lose.

| Level | Simplest | Richer | Zoom question |
|---|---|---|---|
| utility | the posterior variance of SSH over a target box | the day-5 forecast error of an eddy's position, minus ship time | is the map or the forecast the product? |
| action | a glider's next waypoint (observation) | ship routing on the forecast (loss only); no rung reaches the transition | which factor can we touch at all? |
| approximation | one step of variance reduction, as an observing-system simulation experiment would rank it | the expected free energy over a sampled ensemble, several steps ahead | does a glider's path need lookahead? |
| solve | choose among a few headings with the ensemble Kalman filter's gain | path optimisation through the ensemble, MPC-style | adjoint, or ensemble? |
| replace | none in the stack | a sampling policy learned on QG twins | does it transfer to a real eddy field? |

(decision-stack-spec-the-levels)=
## Spec: the levels

*Each level page carries the equations for its own level; this page stays in words.*

(decision-stack-dutility-what-is-valued)=
### $D_\text{utility}$: what is valued

**Question.** What does a good outcome cost or earn, for whom, and over how long?

**Its piece.** The stage cost $\mathcal{J}_t(\vect{x}_t, \vect{a}_t)$, the horizon $T$ and the discount $\gamma$, and how risk is weighed: the mean, a quantile, or the mean of the worst tail.

**Ladder.** One step (the judgement lens), then a discounted sum over a horizon, then a risk measure, then several objectives with their weights stated, then a utility learned from the choices people made.

**Front and failures.** Over-constrained: a cost that leaves out what people care about, which the policy then games. Under-constrained: a flat cost, where many actions tie and the choice is noise.

**Level page.** [The utility](#decision-stack-utility) opens this level.

(decision-stack-daction-what-an-action-can-touch)=
### $D_\text{action}$: what an action can touch

**Question.** Which factor of the joint does the action enter, and when is it chosen?

**Its piece.** The action set $\mathcal{A}$, its slot in {eq}`eq-decision-stack-joint`, and the information pattern: a plan fixed up front, or a choice made at each step from the latest belief.

**Ladder.** Loss only, then the observation, then the parameters, then the transition: each rung puts the action into one more factor. Tasking and experimental design share the observation rung; control is the transition.

**Front and failures.** Over-constrained: an action set too narrow to hold the good action. Under-constrained: actions whose effect the model stack cannot predict, which a planner will exploit.

**Level page.** [The action](#decision-stack-action) opens this level.

(decision-stack-dapprox-what-of-the-belief-planning-keeps)=
### $D_\text{approx}$: what of the belief planning keeps

**Question.** When the planner imagines the future, how much of the belief does it carry?

**Its piece.** The stand-in for planning over beliefs, a partially observed Markov decision process (POMDP) [@kaelbling1998pomdp], which is exact and in general intractable.

**Ladder.** Certainty equivalence (plan on the most probable state, as the UAV twin does), then QMDP, then the one-step value of information, then a receding horizon over sampled beliefs, then the full POMDP.

**Front and failures.** Certainty equivalence is over-confident in a precise way: it never pays to look, because a state taken as known has nothing left to learn. It is to this level what a point estimate is to the inference stack's [approximation](#inference-stack-approximation).

**Level page.** [The planning approximation](#decision-stack-approximation) opens this level.

(decision-stack-execute-the-planning-solve)=
## Execute: the planning solve

(decision-stack-the-planning-solve)=
### The planning solve

**Question.** How is the expected cost over the horizon driven down?

**Its piece.** The iteration on the Bellman equation, by enumeration, tree search over sampled futures, or model-predictive control (MPC) through the model's adjoint. Each imagined future runs an inference solve, and each inference solve runs the model.

**Front and failures.** Decision value reached per model run. A horizon cut too short is myopic; a planner that trusts an emulator past its training range finds actions that work only in the emulator.

**Level page.** [The planning solve](#decision-stack-solve) opens this level: the Bellman equation, MPC as 4D-Var run forwards, and control as inference.

(decision-stack-replace-the-learned-policy)=
## Replace: the learned policy

(decision-stack-the-learned-policy)=
### The learned policy

**Question.** Can the planning be learned once and then skipped?

**Its piece.** A map $\pi(\vect{a} \mid q; \gvect{\phi})$ from the belief to an action, trained by imitating the planner or by reinforcement learning on simulated loops. The UAV twin's value-iteration table is already one.

**Front and failures.** Regret against the planner it replaced, per unit cost. It fails outside the scenarios it was trained on, and it inherits every Spec choice of all four stacks, wrong ones included.

**Level page.** [The learned policy](#decision-stack-policy) opens this level.

(decision-stack-where-the-stacks-touch)=
## Where it touches the other stacks

**The utility picks the target.** The [target](#inference-stack-target) needs only what can change the decision: the twin's quantity of interest is exactly that, and it can shrink the inference a great deal.

**Risk needs tails.** A utility that weighs the worst outcomes reads the far tail of the belief, so the [uncertainty](#model-stack-uncertainty) level and the inference [approximation](#inference-stack-approximation) have to get the tail right, not only the spread.

**Evaluation gains a closed loop.** The [metric](#evaluation-stack-metric) adds regret and realised cost, and a policy is judged over scenarios rather than test cases. A model can score worse on error and still decide better.

**The outer loop gets a stopping rule.** A richer rung of the model stack is worth fitting only if it could change the action: the value of information of the model itself.

**Revising the observing system was already a decision.** The expected free energy $G(a)$ on the [free-energy page](#lens-mathematical-modelling-free-energy) chooses the next observation; it is this stack with an observation action and an information utility, one rung of the [planning approximation](#decision-stack-approximation).

**The Execute tiers nest one deeper.** Evaluation runs a policy over M scenarios, the planning solve imagines K futures at each step, and each future runs the inference solve, N model runs: evaluation ⊃ decision ⊃ inference ⊃ model. The [execute loop](#execute-loop-the-decision-loop) adds that ring.
