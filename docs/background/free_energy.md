---
title: "The cycle as free-energy minimisation"
subtitle: "GeoStack · background · mathematical modelling"
short_title: "Free energy"
description: "The modelling cycle read after Friston: the inner loop lowers the variational free energy for a fixed hypothesis, the outer loop compares hypotheses by its minimum, and the next observation is chosen by expected free energy."
label: "lens-mathematical-modelling-free-energy"
date: "2026-12-20"
---

The [modelling cycle](#lens-mathematical-modelling) has a second reading, after Karl Friston: every loop in it lowers one quantity, the variational free energy. This describes the cycle the lens already draws, not brains. As a theory of the brain the free-energy principle is debated; the lens uses only its mathematics, variational Bayes and expected free energy, which is not.

Symbols, as on the stack pages: $\vect{x}$ the state and $\gvect{\theta}$ the parameters (together, everything the [target](#inference-stack-target) leaves unknown), $\vect{y}$ the observations, $H$ a hypothesis (a rung of the [ladder](#lens-mathematical-modelling-ladder)), $p(\vect{y}, \vect{x}, \gvect{\theta} \mid H)$ the joint under it, $q(\vect{x}, \gvect{\theta})$ the belief about the unknowns, $a$ a choice of what to observe next, and $\tilde{p}(\vect{y})$ the outcomes the modeller prefers to see.

$$
F[q] = \mathbb{E}_{q}[\log q(\vect{x}, \gvect{\theta}) - \log p(\vect{y}, \vect{x}, \gvect{\theta} \mid H)]
$$

It is the free energy of the inference stack's [approximation level](#inference-stack-approximation), {eq}`eq-inference-stack-approximation-free-energy`, with the hypothesis written in: a divergence from $q$ to the posterior $p(\vect{x}, \gvect{\theta} \mid \vect{y}, H)$, minus the evidence $\log p(\vect{y} \mid H)$. $F$ is the negative evidence lower bound, and because the divergence is never negative, $F \geq -\log p(\vect{y} \mid H)$.

:::{table} The modelling cycle read as free-energy minimisation.
:label: tbl-lens-mathematical-modelling-free-energy
| Loop | What changes | What it does to $F$ |
| --- | --- | --- |
| Inner loop | the belief $q$, with $H$ fixed | lowers the divergence term: $q$ moves towards the posterior, which is what OI, 4D-Var and variational DA each do in their own approximation |
| Outer loop | the hypothesis $H$, one rung at a time | compares rungs by their minimum $F$, a bound on $-\log p(\vect{y} \mid H)$, the evidence the [maximum-entropy route](#lens-mathematical-modelling-maxent) ranks with |
| Revising the observing system | the next observation $a$, an action | chooses $a$ by the expected free energy $G(a)$ below |
| Step 5 of the [six-step cycle](#lens-mathematical-modelling-six) | the map from $\vect{y}$ to $q$ | [amortized inference](#inference-stack-amortized): perception learned once, then reused |
:::

The expected free energy $G(a)$ scores an observation before it is made. It is a different quantity from $F$, though the names are close.

$$
G(a) = -\mathbb{E}_{p(\vect{y} \mid a)}[\mathrm{KL}(q(\vect{x}, \gvect{\theta} \mid \vect{y}, a) \| q(\vect{x}, \gvect{\theta}))] - \mathbb{E}_{p(\vect{y} \mid a)}[\log \tilde{p}(\vect{y})]
$$

The [decision stack](#decision-stack) holds this as one rung of its [planning approximation](#decision-stack-approximation), for an action that changes only what is observed. The first term is the epistemic value: the information the observation is expected to add, which is Gupta's learning as a change in uncertainty, measured before the data arrive. The second is the pragmatic value: how much the expected outcome matches what the modeller wants to see. Pure active learning keeps only the first; a pure decision keeps only the second.

**Where it is taught.** [Scientific ML chapters 21 and 22](#course-scientific-ml-ch21) (learning as a change in uncertainty; free energy and active inference), [algorithms chapter 16](#course-algorithms-ch16) (choosing what to observe) and [decisions and incentives chapter 3](#course-decisions-ch3) (tasking by expected free energy).

**Where it doesn't fit.**

- **No tasking by expected free energy.** vardax's amortized posteriors and pyrox's variational fits minimise $F$ for inference; nothing in the stack chooses the next observation by $G$.
