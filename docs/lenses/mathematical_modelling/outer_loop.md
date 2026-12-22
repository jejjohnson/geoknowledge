---
title: "The outer loop: diagnose, then revise"
subtitle: "GeoStack · lens 3 · the modelling cycle"
short_title: "The outer loop"
description: "What a systematic misfit says, Gupta's four inferences that move one hypothesis at a time from assumed to inferred, the maximum-entropy route that keeps the rungs from confounding each other, and the physics courses' four-layer loop read on the same ladder."
label: "outer-loop"
date: "2026-12-20"
---

+++ {"part": "abstract"}

When compare says a misfit is systematic, the modelling cycle runs its outer loop: it revises a hypothesis instead of re-estimating values. This page says how to read the misfit, how to infer each level of the [model stack](#model-stack) from data (Gupta's four inferences, each one harder than the last), how to compare structures without the closures confounding them (the maximum-entropy route), and how the physics courses' four-layer loop is the same structure seen from the engineering side.

+++

(outer-loop-where-it-sits)=
## Where it sits

**The outer loop is where the three stacks meet a misfit.** Its unknown is the last rung of the inference stack's [target ladder](#inference-stack-target), a level of the model stack itself, ranked by its evidence. Its accounting is the evaluation stack's [attribution level](#evaluation-stack-attribution): the information in the data, less the information each level of the model lost. And what it revises is one rung of [Gupta's hypothesis ladder](#lens-mathematical-modelling-ladder), the lowest one that can explain the misfit.

(lens-mathematical-modelling-diagnose)=
## Diagnose: what a misfit says

Compare decides which rung to revise. Gupta's two failures frame it: a model is over-constrained when a hypothesis is stronger than the evidence (a tight band that misses the data) and under-constrained when knowledge is missing (a band so wide it says little); usually it is some of both. Learning is a change in uncertainty, not only a reduction: a posterior can narrow, widen or move, and each says something different about the hypotheses. The evaluation stack's [metric page](#evaluation-stack-metric-example-information-gained) splits the divergence from prior to posterior into a shift term and a width term, which is how the three panels below are told apart, and its [attribution level](#evaluation-stack-attribution) says which level of the model lost the information.

:::::::{figure}
:label: fig-lens-mathematical-modelling-5
:class: gs-figure
:no-subfigures:

::::::{grid} 1
:::::{div}
:class: gs-pp

::::{div}
:class: gs-pp-panel gs-pp-reduced

:::{div}
:class: gs-pp-title
Reduced
:::

:::{div}
:class: gs-pp-sub
the posterior is narrower
:::

:::{div}
:class: gs-pp-plot
<span class="gs-pp-layer gs-pp-fill"></span><span class="gs-pp-layer gs-pp-prior"></span><span class="gs-pp-layer gs-pp-post"></span>
:::
::::

::::{div}
:class: gs-pp-panel gs-pp-increased

:::{div}
:class: gs-pp-title
Increased
:::

:::{div}
:class: gs-pp-sub
the prior was overconfident
:::

:::{div}
:class: gs-pp-plot
<span class="gs-pp-layer gs-pp-fill"></span><span class="gs-pp-layer gs-pp-prior"></span><span class="gs-pp-layer gs-pp-post"></span>
:::
::::

::::{div}
:class: gs-pp-panel gs-pp-shifted

:::{div}
:class: gs-pp-title
Shifted
:::

:::{div}
:class: gs-pp-sub
same width, moved
:::

:::{div}
:class: gs-pp-plot
<span class="gs-pp-layer gs-pp-fill"></span><span class="gs-pp-layer gs-pp-prior"></span><span class="gs-pp-layer gs-pp-post"></span>
:::
::::

:::{div}
:class: gs-pp-legend
{span}`<span class="gs-pp-sw-prior"></span>prior $p(\gvect{\theta})$`{span}`<span class="gs-pp-sw-post"></span>posterior $p(\gvect{\theta} \mid \mathcal{D})$`
:::
:::::
::::::

Score the change, not only the misfit: the KL divergence from prior to posterior, the change in entropy, and whether the posterior lies inside the prior. A widening is learning too: the prior was overconfident. The measures exist in `gauss_flows` (`kl_divergence`, `entropy`, `mutual_information`, and their Gaussianization estimators) and `gaussx` (`gaussian_kl_divergence`, `gaussian_entropy`); none is a scorer yet ([note 2](#lens-mathematical-modelling-where-it-doesnt-fit)).
:::::::

| The misfit looks like | It says | Revise first | With |
|---|---|---|---|
| random and unbiased; the spread covers the observations | nothing structural is wrong | parameters and state: the inner loop | `filterax`, `vardax`, `argminax` |
| narrow and wrong: observations outside a tight spread | over-constrained: a hypothesis is too strong | uncertainty first (is the spread honest?), then process forms (a deterministic closure?), then architecture (missing heterogeneity) | spread–skill, rank histograms; a posterior shifted outside its prior |
| wide and right: the spread covers everything | under-constrained: knowledge is missing | more informative data, or a constraint the evidence justifies | expected information gain (`gauss_flows` `mutual_information`) |
| wrong in time: lagged peaks, the wrong recession or decay | a process form | process forms | compare forms by evidence (`argminax.diagnose` `evidence`, `pyrox-gp` `log_marginal_likelihood`) |
| wrong in some places or classes: one surface type, one stability class | heterogeneity unresolved or wrongly classified | architecture | residuals stratified by class |
| changes with the grid spacing $\Delta s$ or the time step $\Delta t$ | the solution, not a hypothesis | verify first | [numerical methods](#lens-numerical-methods) chapter 24 |
| a budget that does not close | a conservation law, or a non-conservative scheme | conservation laws, or finite volumes instead of differences | numerical methods chapters 8 and 13 |

(lens-mathematical-modelling-revise)=
## Revise: four inferences

Gupta's loop is: make a hypothesis, collect data, assess the likelihood, fix the hypothesis. Fixing it is four inferences, each harder than the last, and each moves one more hypothesis from "assumed correct" to "inferred". Read each equation by where its semicolon sits: what is left of it is searched, what is right of it is held fixed. Every likelihood below is the likelihood term of the general score {eq}`eq-model-stack-uncertainty-score`; where one is written out, its form is labelled as a choice.

Symbols: $\mathcal{D}$ = {$\vect{u}_\text{obs}$, $\vect{y}_\text{obs}$} the data, inputs and observations; $\vect{x}$ the state and $\gvect{\mu}_x$ its prior (background) mean; $\gvect{\theta}$ the parameters; $h$ the observation operator and $\mat{J}_h$ its Jacobian; $\gmat{\Sigma}_x$ and $\gmat{\Sigma}_\varepsilon$ the prior and data-error covariances, and $\gmat{\Sigma}_y$ the covariance of the observations; $\vect{r}$ the residual (innovation); $H_\text{CL}$, $H_\text{SA}$, $H_\text{PP}$ and $H_\text{UN}$ the four hypotheses; $\mathcal{C}_\text{PP}$ a set of candidate process forms; $\phi$ a random process function, written as on the [uncertainty page](#model-stack-uncertainty-the-maximum-entropy-rule). Gupta writes $L(\text{model} \mid \text{data})$ for the likelihood; here it is the density $p(\mathcal{D} \mid \text{model})$, and the semicolon carries his brace: everything after it is assumed correct. Shapes: $\vect{x}, \gvect{\mu}_x \in \mathbb{R}^{D_x}$, $\gvect{\theta} \in \mathbb{R}^{D_\theta}$, $\vect{y}_\text{obs}, \vect{r} \in \mathbb{R}^{D_y}$, $\mat{J}_h \in \mathbb{R}^{D_y \times D_x}$, $\gmat{\Sigma}_x \in \mathbb{R}^{D_x \times D_x}$ and $\gmat{\Sigma}_\varepsilon, \gmat{\Sigma}_y \in \mathbb{R}^{D_y \times D_y}$.

(lens-mathematical-modelling-revise-data)=
### 1 · Check the assumptions about the data

**Basic.** Does the likelihood reflect the stochastic nature of the information the data provides? It is written below in its Gaussian form, one choice among the likelihoods the [uncertainty page](#model-stack-uncertainty) lists.


$$
p(\vect{y}_\text{obs} \mid \vect{x}, \gvect{\theta};\ H_\text{UN}) = \mathcal{N}(\vect{y}_\text{obs};\ h(\vect{x}; \gvect{\theta}),\ \gmat{\Sigma}_\varepsilon)
$$

$$
\vect{r} = \vect{y}_\text{obs} - h(\gvect{\mu}_x)
$$

$$
\begin{aligned} \mathbb{E}_{p(\vect{y}_\text{obs})}[\vect{r}\vect{r}^\top] &= \gmat{\Sigma}_y && \text{innovation covariance} \\ &= \mat{J}_h \gmat{\Sigma}_x \mat{J}_h^\top && \text{prior, seen by the instrument} \\ &+ \gmat{\Sigma}_\varepsilon && \text{observation error} \end{aligned}
$$

The likelihood is itself a hypothesis, the data's half of the uncertainty rung: Gaussian or not, which covariance, independent or correlated, with or without representativeness error. Check it before any search: the innovations $\vect{r}$ should be exactly as spread as the prior and the data errors together say, and the whitened residuals should look like white noise.

- **Search over:** the data's error model, nothing else.
- **Gupta's step:** maximise the likelihood $p(\mathcal{D} \mid \text{model})$, but only once it is honest.
- **In the stack:** `radtrax` `NoiseModel` (`DiagonalNoise`, `SNRNoise`); innovation statistics on the inner loop's outputs; structured noise is a gap ([applications](#app-application-stack) note 6).

(lens-mathematical-modelling-revise-values)=
### 2 · Estimate the parameters and the state

**Easiest.** Is there a state and a set of parameter values for which this model explains the data?


$$
\vect{x}^\star, \gvect{\theta}^\star = \mathrm{argmax}_{\vect{x}, \gvect{\theta}}\ p(\mathcal{D} \mid \vect{x}, \gvect{\theta};\ \underbrace{H_\text{UN}, H_\text{PP}, H_\text{SA}, H_\text{CL}}_{\text{assumed correct}}) p(\vect{x}, \gvect{\theta})
$$

Hold every hypothesis fixed, behind the semicolon, and search over all feasible values of the state and the parameters. This is the inner loop: a posterior over values, cheap because the space is a vector space and the gradient exists.

- **Search over:** the values of $\vect{x}$ and $\gvect{\theta}$.
- **Gupta's step:** search over all feasible values.
- **In the stack:** `filterax`, `vardax`, `pyrox-ssm` for the state; `argminax`, `pyrox` for the parameters; run by `pipekit-cycle`.

(lens-mathematical-modelling-revise-process)=
### 3 · Estimate the process forms

**Harder.** Which equation form, at this architecture's scale, explains the data once its parameters are integrated out?


$$
H_\text{PP}^\star = \mathrm{argmax}_{H_\text{PP} \in \mathcal{C}_\text{PP}}\ p(\mathcal{D} \mid H_\text{PP};\ H_\text{UN}, H_\text{SA}, H_\text{CL})
$$


The process form moves to the left of the semicolon. Its parameters are integrated out rather than fitted, because parameters are artifacts of the equation chosen: comparing forms at their best-fit parameters rewards the one with the most knobs. The evidence of each candidate form is its score: the target page's {eq}`eq-inference-stack-target-evidence` with $H = H_\text{PP}$, and with the state integrated out along with the parameters.

- **Search over:** equations, from a candidate set $\mathcal{C}_\text{PP}$.
- **Gupta's step:** re-read the literature, do more field work, try other guesses.
- **In the stack:** candidate forms from the ladder's table; the evidence from `argminax.diagnose` `evidence` (Laplace) or `pyrox-gp` `log_marginal_likelihood`; a learned closure in `geonnax` as one more candidate.

(lens-mathematical-modelling-revise-architecture)=
### 4 · Estimate the system architecture

**Harder still.** How do we tell the effects of the architecture from the effects of the parameterisation?


$$
H_\text{SA}^\star, H_\text{PP}^\star = \mathrm{argmax}\ p(\mathcal{D} \mid H_\text{SA}, H_\text{PP};\ H_\text{UN}, H_\text{CL})
$$

$$
p(\mathcal{D} \mid H_\text{SA};\ \cdot) = \mathbb{E}_{\phi \sim p_\text{ME}(\phi \mid H_\text{SA}, H_\text{CL})}[ p(\mathcal{D} \mid \phi, H_\text{SA};\ \cdot)]
$$

Architecture and process forms move left together, because a wrong closure can make a right architecture look wrong. Gupta's answer is the maximum-entropy route: average over random process functions $\phi$, drawn from the least informative distribution that still obeys the physics (the rule {eq}`eq-model-stack-uncertainty-maxent`), so the closure no longer confounds the architecture. Each candidate then becomes a point on the performance–uncertainty plane.

- **Search over:** structures, that is candidate architectures with the closures averaged out.
- **Gupta's step:** Monte Carlo over functions, 10,000 cases or more.
- **In the stack:** no prior over constrained functions yet (note 3) and no tool that compares structures (note 4); emulators and amortized inference (the [cost plane](#lens-mathematical-modelling-six), steps 3 and 5) make the runs affordable.

(lens-mathematical-modelling-the-pattern)=
### The pattern

| Step | Inferred, left of the semicolon | Assumed correct, right of it | Searched over | Cost of one candidate |
|---|---|---|---|---|
| **1 · Basic** | the data's error model | the model | likelihood families and covariances | residual statistics |
| **2 · Easiest** | $\vect{x}, \gvect{\theta}$ | $H_\text{UN}$, $H_\text{PP}$, $H_\text{SA}$, $H_\text{CL}$ | a vector space, with gradients | one inversion |
| **3 · Harder** | $H_\text{PP}$ | $H_\text{UN}$, $H_\text{SA}$, $H_\text{CL}$ | a set of equations | one evidence: an inversion with its curvature, or an integral |
| **4 · Harder still** | $H_\text{SA}$, $H_\text{PP}$ | $H_\text{UN}$, $H_\text{CL}$ | a set of structures | an ensemble over random closures |
| **(5)** | $H_\text{CL}$ | $H_\text{UN}$ | conservation laws | Gupta notes that the same route could test them; it is rarely done |

(lens-mathematical-modelling-maxent)=
## Comparing hypotheses: the maximum-entropy route

Gupta's recipe for climbing the ladder without confounding the rungs: at each rung, add only as much information as the evidence justifies at the model's scale. The rule itself, {eq}`eq-model-stack-uncertainty-maxent`, is on the [uncertainty page](#model-stack-uncertainty-the-maximum-entropy-rule); this section is the route it gives through the ladder.

:::::{figure}
:label: fig-lens-mathematical-modelling-6
:class: gs-figure
:no-subfigures:

::::{grid} 1
:::{div}
:class: gs-mm-plane
<span class="gs-mm-pl-axis gs-mm-pl-yaxis" style="left:16.875%;top:13.571%;height:74.286%"></span><span class="gs-mm-pl-axis gs-mm-pl-xaxis" style="left:16.875%;top:87.857%;width:75.000%"></span><span class="gs-mm-pl-wh" style="left:62.125%;top:25.429%;width:15.750%"></span><span class="gs-mm-pl-wv" style="left:70.000%;top:19.000%;height:12.714%"></span><span class="gs-mm-pl-box" style="left:64.250%;top:21.429%;width:11.500%;height:7.857%"></span><span class="gs-mm-pl-name" style="left:79.250%;top:25.429%">A1</span><span class="gs-mm-pl-wh" style="left:44.375%;top:44.286%;width:13.375%"></span><span class="gs-mm-pl-wv" style="left:51.125%;top:37.143%;height:14.286%"></span><span class="gs-mm-pl-box" style="left:46.500%;top:39.714%;width:9.125%;height:9.286%"></span><span class="gs-mm-pl-name" style="left:59.250%;top:44.286%">A2</span><span class="gs-mm-pl-wh" style="left:26.625%;top:60.714%;width:12.500%"></span><span class="gs-mm-pl-wv" style="left:32.875%;top:48.286%;height:24.714%"></span><span class="gs-mm-pl-box" style="left:28.875%;top:50.857%;width:8.000%;height:19.571%"></span><span class="gs-mm-pl-name" style="left:40.375%;top:60.714%">A3</span><span class="gs-mm-pl-arrow" style="left:63.125%;top:30.714%;width:9.291%;transform:rotate(132.3deg)"></span><span class="gs-mm-pl-arrow" style="left:45.250%;top:50.000%;width:7.427%;transform:rotate(-173.2deg)"></span><span class="gs-mm-pl-target" style="left:16.875%;top:87.857%"></span><span class="gs-mm-pl-note" style="left:19.750%;top:14.571%">vague<br>under-constrained</span><span class="gs-mm-pl-note" style="right:10%;top:14.571%;text-align:right">vague and wrong</span><span class="gs-mm-pl-note" style="right:10%;bottom:12.571%;text-align:right">confident and wrong<br>over-constrained</span><span class="gs-mm-pl-note" style="left:20.625%;top:82.571%">target</span>{span .gs-mm-pl-lab .gs-mm-pl-xlab}`$-\log p(\mathcal{D})$, worse →`{span .gs-mm-pl-lab .gs-mm-pl-ylab}`ensemble entropy $\mathbb{H}$, vaguer →`
:::
::::

Each candidate architecture is run with random process forms, then placed by its fit ($-\log p(\mathcal{D} \mid H_\text{SA})$) and the entropy of its ensemble, each with a bootstrap box. Rank with a proper score (the log score or CRPS penalises both bias and overdispersion); read the plane to see why one candidate wins. After Gupta's slide on inferring system architecture.
:::::

1. **Fix the conservation laws.** They are the rung we are most sure of.
2. **Replace every process form with random functions constrained by physics:** bounded by mass balance, monotone where a larger gradient must give a larger flux, stochastic because sub-element conditions differ (note 3).
3. **Compare architectures on the plane** by Monte Carlo over those functions: the closures no longer confound the architecture (note 4).
4. **Choose process forms by Bayes**, given the architecture.
5. **Estimate parameters and state**, given both: the inner loop.

**Three questions, three figures.** The [modelling cycle](#lens-mathematical-modelling) says which loop to run next. The [ladder](#lens-mathematical-modelling-ladder) says what that loop revises. The [cost plane](#lens-mathematical-modelling-six) says how cheaply each candidate can be evaluated, and this is where it pays: Gupta ran 10,000 cases on a lumped model, and for an ocean or a radiance model that many runs needs step 3's emulator or step 5's amortized inference.

(lens-mathematical-modelling-where-the-slides-need-care)=
## Where the slides need care

- **"Information cannot be bad" holds only with the data's error model on the uncertainty rung.** Gupta adds it ("a hypothesis on data uncertainty"); the usable form is that there is no bad data, only a bad likelihood.
- **The maximum-entropy prior is not unique.** It depends on the base measure and on how the function is parameterised, so the minimal prior is itself a hypothesis.
- **A learned closure merges two rungs.** It picks the process form and its parameters together; the ladder is cleanest for physics-based models.

(lens-mathematical-modelling-where-it-doesnt-fit)=
## Where it doesn't fit

- **[2]** **Information measures are not scorers.** gauss_flows and gaussx compute entropy, KL divergence and mutual information, and pipekit-evaluate has a `Lens` for what kind of failure a score can see, but no scorer measures learning as a change in uncertainty. **Proposed:** Scorers for the KL divergence from prior to posterior, ensemble entropy and expected information gain; the last is also the value of information that [scientific-ML note 5](#lens-scientific-ml) finds missing.
- **[3]** **No priors over physics-constrained functions.** Random functions exist (GPs in pyrox-gp, kernels in kernellib), and so do monotone interpolants (functax `Pchip`, `Steffen`) and monotone couplings (gauss_flows), but nothing draws functions that are bounded, monotone and stochastic together. **Proposed:** A shape-constrained random-function prior in pyrox-gp, on kernellib's kernels.
- **[4]** **Nothing compares structures.** Evidence exists model by model (`argminax.diagnose` `evidence`, pyrox's marginal likelihoods), but no tool runs candidates side by side and places them on the plane. **Proposed:** Candidate structures as an axis of pipekit-evaluate's Benchmark, with lineage in pipekit-experiment.

(lens-mathematical-modelling-loop)=
## The four-layer loop on the same ladder

The physics courses teach every law through a [four-layer loop](#fig-course-physics-loop): the exact law, the limit that reduces it, the margin, the build, and back to whichever limit broke. Read against the ladder, the loop is the same structure seen from the engineering side. Its layer 2 is not one rung but three: a dimensionless switch picks which equations hold (Ro ≪ 1 gives QG, optical depth decides whether scattering stays), which structure the model takes (Bi ≪ 1 lumps a body into one temperature, a steady wind gives one plume instead of a train of puffs), and which closures stand in for what was dropped. The return arrow is the outer loop.

:::{table} The four-layer loop of the physics courses, read as rungs of the hypothesis ladder.
:label: tbl-lens-mathematical-modelling-loop
| Loop layer | Rung it fixes | What it decides | Taught in |
| --- | --- | --- | --- |
| 1 · Law | conservation laws $H_\text{CL}$ | the exact balance law: mass, momentum, energy, radiance | [physics, Part I](#course-physics-part-1) |
| 2 · Limit | conservation laws $H_\text{CL}$, architecture $H_\text{SA}$, process forms $H_\text{PP}$ | the reduced equations a switch allows; the structure (lumped or distributed, steady or transient, how many layers); the closures | every L2 chapter of [physics](#course-physics) |
| 3 · Margin | uncertainty $H_\text{UN}$ | the error budget, which is the likelihood the inner loop uses | [physical systems engineering, chapter 23](#course-physical-engineering-ch23) |
| 4 · Build | solution and parameters, $\gvect{\theta}$ and $\vect{x}$ | the solve, then the fit: size it, estimate it, verify it | every build step of [physical systems engineering](#course-physical-engineering) |
| Back to where layer 2 broke | the outer loop | a misfit the margin cannot explain revises the lowest rung that can | [physical systems engineering, chapter 27](#course-physical-engineering-ch27); [diagnose](#lens-mathematical-modelling-diagnose) |
:::

Two things follow. A reduced model is a choice on the ladder, not a different project: moving from QG to shallow water, or from absorption only to scattering, is one outer-loop step on the conservation-law rung, and the rows of [each rung in three of the applications](#lens-mathematical-modelling-each-rung-in-three-of-the-applications) already list where each application makes it. And "check where layer 2 broke" is the [diagnose step](#lens-mathematical-modelling-diagnose) under another name: both send a systematic misfit up the ladder one rung at a time, never straight to the biggest model.

:::{admonition} Sources
:class: dropdown
The kinds of learning, the four inferences and the maximum-entropy route follow H. V. Gupta, *Towards a General Theory of Learning with Models & Data*, the 2017 Robert E. Horton Lecture [@gupta2017horton]; the minimally restrictive process laws are {cite:t}`gharari2021`.
:::
