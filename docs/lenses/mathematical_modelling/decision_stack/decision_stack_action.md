---
title: "The action"
subtitle: "GeoStack · lens 3 · the decision stack"
short_title: "The action"
description: "The second Spec level of the decision stack: which factor of the joint an action enters (the loss, the observation, the parameters or the transition) and when it is chosen."
label: "decision-stack-action"
date: "2026-12-20"
---

+++ {"part": "abstract"}

The action is the second Spec level of the [decision stack](#decision-stack): what an action can touch, and when it is chosen. An action $\vect{a}_t \in \mathcal{A}$ enters the joint {eq}`eq-decision-stack-joint` in one of four places: only the cost, the observation, the parameters, or the transition. Those four are one ladder: tasking and experimental design sit on the observation rung, and control on the transition. The level also fixes the information pattern: a plan chosen up front, or a choice made at each step from the latest belief.

+++

(decision-stack-action-where-it-sits)=
## Where it sits

**The action is the chosen part of the input.** The model stack's input $\vect{u}_t$ is given: the wind, the solar angle, the reanalysis. The action is the part we pick. The house registry lists a control under $\vect{u}$ too; this stack writes it $\vect{a}$, so that the joint shows which inputs follow from the belief.

**What it can touch decides what kind of problem it is.** An action that enters only the cost needs no model of its effect; one that enters the transition needs the model stack to predict what it does to the world, which is a harder thing to get right.

(decision-stack-action-example-four-slots-in-the-joint)=
### Example: four slots in the joint

*Where an action can enter, factor by factor*

:::{prf:assumption} A1 · The action is chosen from the belief
:label: asm-decision-stack-action-1

$\vect{a}_{t-1}$ depends on the data only through $q_{t-1}$, by the policy $\pi(\vect{a}_{t-1} \mid q_{t-1})$.
:::

:::{prf:assumption} A2 · Its effect is in the model
:label: asm-decision-stack-action-2

Each factor the action enters is written by the model stack, with the action as an input like any other.
:::

$$
p(\vect{x}_{0:T}, \vect{y}_{1:T}, \gvect{\theta} \mid \text{do}(\vect{a}_{0:T-1})) = \underbrace{p(\gvect{\theta} \mid \vect{a}_0)}_{\text{parameters}} p(\vect{x}_0) \prod_{t=1}^{T} \underbrace{p(\vect{x}_t \mid \vect{x}_{t-1}, \vect{a}_{t-1}, \gvect{\theta})}_{\text{transition}} \underbrace{p(\vect{y}_t \mid \vect{x}_t, \gvect{\theta}, \vect{a}_{t-1})}_{\text{observation}}
$$ (eq-decision-stack-action-slots)

with the forcing left out to keep the action in view. The $\text{do}$ marks an intervention: the actions are held fixed from outside, and the product says what each slot does with them. It is not the distribution conditioned on the actions a feedback policy took, because under A1 a later action carries information about the data that chose it; for that, keep the policy factors and use the joint {eq}`eq-decision-stack-joint`. An action that enters none of the three still enters the cost $\mathcal{J}_t(\vect{x}_t, \vect{a}_t)$. The slot on $\gvect{\theta}$ is for an action that changes a parameter itself, such as a retrofit; an experiment that only measures a parameter (the UAV twin's calibration loads) leaves its prior alone and enters the observation slot, $p(\vect{y}_t \mid \vect{x}_t, \gvect{\theta}, \vect{a}_{t-1})$, because it chooses which data are generated. Under A1 and A2 the observation slot is worth its value of information, the drop in expected cost that seeing $\vect{y}_t$ buys before it is seen; the transition slot is worth what it changes in the world.

(decision-stack-action-the-ladder)=
## The ladder

**Loss only.** A ship's route, an alert, a notification. The world and the data are untouched, so each step is the one-step rule on the current belief and there is no loop to plan.

**Observation.** Tasking a satellite, routing a glider, choosing which site to fly, and experimental design: a calibration load, a controlled release, a tracer. The next data depend on the choice; the world and its parameters do not. This is the value-of-information rung, and the [free-energy page](#lens-mathematical-modelling-free-energy)'s expected free energy $G(a)$ is one way to score it.

**Parameters.** A retrofit, a change of equipment, a new regulation. The action changes a parameter of the system for every step after it, not one state; measuring a parameter is not this rung but the one before, because it changes the data and leaves the parameter where it was.

**Transition.** Repairing a leak, a manoeuvre, opening a sluice gate. The next state depends on the choice: this is control, and the full loop of the [index figure](#fig-decision-stack-loop).

**Open loop or feedback, at every rung.** A fixed schedule of actions, chosen up front, is open loop; a choice made at each step from the latest belief is feedback. Feedback is never worse in expectation, and it costs a planning solve at every step.

**Its learnable version.** A learned action space: options or macro-actions that bundle many small actions into a few meaningful ones, so that the planner searches a smaller set.

(decision-stack-action-the-running-examples)=
## The running examples

| Rung | Methane plume | Sea-surface height |
|---|---|---|
| loss only | which operators to notify, on the current belief | ship routing on the forecast |
| observation | which sites to overfly, which scenes to task, or a controlled release of known rate to calibrate the retrieval | a glider's next waypoint, or a dye release to calibrate mixing |
| parameters | replacing a site's equipment, which lowers its emission rate for good | none: we cannot retune the ocean |
| transition | which sites get a repair crew | none: we cannot steer the ocean |

(decision-stack-action-failures)=
## Failures

**Over-constrained: the good action is not in the set.** A planner chooses the best of what it is offered. If crews are not an option, the best tasking policy still only finds leaks.

**Under-constrained: actions the model cannot predict.** An action enters a factor the model stack wrote without it in mind, and the planner exploits the error: the plan looks excellent inside the model and does nothing in the world. Every action that enters the transition needs its effect checked against the evaluation stack's [reference](#evaluation-stack-reference).

(decision-stack-action-from-the-data-side)=
## From the data side

**Choosing a covariate turns it into an intervention.** In jejjohnson's [game of dependencies](#model-stack-data-first) the covariates are given, and the model learns how the data depend on them. Once we choose a covariate, conditioning on it is no longer the same as setting it: data collected under one policy show how the world responded to the actions that policy took, not to the ones another policy would take. This is where the decision stack meets causal inference, taught in the [evidence course](#course-evidence).

(decision-stack-action-where-it-meets-the-other-levels)=
## Where this level meets the others

**With the model stack.** An action that enters the transition is a new input of the [process law](#model-stack-process-law) or the [conservation laws](#model-stack-conservation) (a repair is a sink); one that enters the observation is a new input of the observation line, written by [uncertainty](#model-stack-uncertainty).

**With the planning approximation.** An observation action is worthless to a planner that assumes the state is known, so the [planning approximation](#decision-stack-approximation) decides whether this rung can be used at all.
