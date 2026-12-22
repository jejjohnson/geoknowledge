---
title: "The evaluation stack"
subtitle: "GeoStack · lens 3 · the evaluation stack"
short_title: "The evaluation stack"
description: "How the result is judged: the quantity, the condition, the reference, the metric and the attribution as Spec, the evaluation solve as Execute, the proxy score as Replace, with a zoom at every level."
label: "evaluation-stack"
date: "2026-12-20"
---

+++ {"part": "abstract"}

The evaluation stack is the third of the [four stacks](#three-stacks): how what comes out of the [model stack](#model-stack) and the [inference stack](#inference-stack) is judged. Its **Spec** tier has five levels, the quantity (what is scored), the condition (where), the reference (against what), the metric (what counts as wrong) and the attribution (which level lost the information). Its **Execute** tier is the evaluation solve, the average over test cases, and its **Replace** tier is the proxy score. Skill comes in four kinds, in-distribution, out-of-distribution, emergent and emergent under shift, with calibration and cost beside them; the [GeoBench lens](#lens-geobench-scores) already holds much of how it is measured, and this stack links to it rather than repeating it.

+++

(evaluation-stack-a-zoom-at-every-level)=
## A zoom at every level

Each level opens up the same way as in the other two stacks. It has a **ladder** from the weakest test to the strongest. It has a **learnable version**. It has a **front**, here how well the score tells design points apart against what it costs to run. And it fails in Gupta's two ways, read for a test: over-generous gives a score that passes what it should fail (a random split on autocorrelated fields, a metric blind to scale), over-strict gives one that cannot pass anything we could build.

:::{figure}
:label: fig-model-stack-evaluation-zoom
:no-subfigures:

```{image} ../../../images/lens_model_stack/evaluation_zoom-light.svg
:class: gs-only-light
:alt: The evaluation stack with a zoom at every level. Quantity: the targeted field, then derived variables, statistics, extremes and behaviour, everything after the first being emergent. Condition: a random split, blocked in time, a held-out region, a new regime, a new instrument or climate. Reference: an identical twin, a fraternal twin, a hybrid, an observed intervention, independent data. Metric: RMSE, a scale-aware score, a proper scoring rule, calibration, information gained. Attribution: the total loss of information, split between data and model, then by level, then by process. Evaluation solve: one held-out set, rollouts, ensembles, simulation-based calibration. Replace: an offline score, short rollouts, a learned critic, a predicted shift score.
```

```{image} ../../../images/lens_model_stack/evaluation_zoom-dark.svg
:class: gs-only-dark
:alt: The evaluation stack with a zoom at every level. Quantity: the targeted field, then derived variables, statistics, extremes and behaviour, everything after the first being emergent. Condition: a random split, blocked in time, a held-out region, a new regime, a new instrument or climate. Reference: an identical twin, a fraternal twin, a hybrid, an observed intervention, independent data. Metric: RMSE, a scale-aware score, a proper scoring rule, calibration, information gained. Attribution: the total loss of information, split between data and model, then by level, then by process. Evaluation solve: one held-out set, rollouts, ensembles, simulation-based calibration. Replace: an offline score, short rollouts, a learned critic, a predicted shift score.
```

The evaluation stack with a zoom at every level, drawn generically. Each ladder runs from the weakest test to the strongest; each level has a learnable version, and the last tier replaces the evaluation solve with something cheaper. Each level is chosen given the ones above it, and each zoom has its own front of discrimination against cost.
:::

The order runs from what to how, as in the other stacks. The quantity is the most global choice, because it decides what the test is about; the proxy is the most local, because it only decides how cheaply we learn the answer the levels above have already defined.

(evaluation-stack-what-this-stack-adds)=
## What this stack adds

(evaluation-stack-a-design-point-and-an-environment)=
### A design point and an environment

:::{figure}
:label: fig-model-stack-design-map
:no-subfigures:

```{image} ../../../images/lens_model_stack/design_map-light.svg
:class: gs-only-light
:alt: A design point, one choice at every level of both stacks, and an environment, the amount of data, the noise floor, the shift and the true mechanism, go into the performance map. Out come five things: in-distribution skill, out-of-distribution skill, emergent skill, calibration and cost. Interpretability is drawn as an audit channel beside the map, not as an input.
```

```{image} ../../../images/lens_model_stack/design_map-dark.svg
:class: gs-only-dark
:alt: A design point, one choice at every level of both stacks, and an environment, the amount of data, the noise floor, the shift and the true mechanism, go into the performance map. Out come five things: in-distribution skill, out-of-distribution skill, emergent skill, calibration and cost. Interpretability is drawn as an audit channel beside the map, not as an input.
```

A design point across both stacks and an environment go into one map, and a vector comes out, drawn generically. No single corner wins, because changing $\gvect{\xi}$ reshapes every output at once.
:::

**The design point is one choice at every level.** On the model side: what is conserved, how the state is laid out, which closure, what is left uncertain, and whether the solve is run or emulated. On the inference side: what is inferred, how it is scored, what shape of posterior is kept, and whether the inference solve is run or amortized. The [membership tests](#membership-tests) say which level each choice belongs to.

**The environment is what we do not choose.** How much data there is, how noisy it is, how far the conditions at use differ from those we trained or fitted on, and what the true mechanism is. The last is never known, but it decides whether a structural choice helps or hurts.

**The output is a vector, so no corner of the design space wins everywhere.** Change the environment and the whole surface moves: more data favours expressive models in-distribution, a larger shift favours structure, a wrong structure punishes everything built on it. Interpretability is not an input or an output here. It works as an audit channel: two models that tie on every score can still differ in whether we can see that one learned a shortcut, which is how a failure under shift gets caught before it happens.

(evaluation-stack-four-kinds-of-skill-and-two-more-numbers)=
### Four kinds of skill, and two more numbers

:::{figure}
:label: fig-model-stack-skill-quadrants
:no-subfigures:

```{image} ../../../images/lens_model_stack/skill_quadrants-light.svg
:class: gs-only-light
:alt: Skill on two axes. Across: what is scored, the quantity we targeted or one we never targeted. Down: where, on the training distribution or under shift. The four cells: in-distribution skill, out-of-distribution skill, emergent skill, and emergent skill under shift, the hardest and the one structure buys most.
```

```{image} ../../../images/lens_model_stack/skill_quadrants-dark.svg
:class: gs-only-dark
:alt: Skill on two axes. Across: what is scored, the quantity we targeted or one we never targeted. Down: where, on the training distribution or under shift. The four cells: in-distribution skill, out-of-distribution skill, emergent skill, and emergent skill under shift, the hardest and the one structure buys most.
```

Skill on two axes, drawn generically: what is scored against where it is scored. Emergent skill is the right-hand column: right on things we never asked for. A model is tested in all four cells; most benchmarks fill only the top left.
:::

**In-distribution skill is what we targeted, as trained.** The quantity we fitted, scored on held-out data from the same distribution. It is interpolation, and it is what most benchmarks report.

**Out-of-distribution skill is what we targeted, under shift.** The same quantity, in a new basin, a new season, a new stability regime, or from a new instrument. It is extrapolation of the target.

**Emergent skill is what we never targeted.** A variable we did not fit, a statistic we did not score, a regime we did not train on, and yet the model gets it right. A map of sea-surface height whose derivatives give the right geostrophic currents; a plume model that gets the concentration right where no pixel was observed. Emergent skill is inherited rather than trained: an untargeted quantity is right only if what it depends on is right, or if the structure forces it to be. That is why it is the clearest test of whether a Spec choice matches the true mechanism.

**Emergent skill under shift is the hardest cell.** Right about something we never asked for, in conditions we never saw. It is where a law in the Spec pays most, and where a free model has nothing to fall back on.

**Calibration and cost sit beside the four.** Calibration asks whether the spread is right, which belongs to the inference stack and applies in every cell. Cost is per estimate (the execute loop) and once (training a Replace). Both enter the same vector, because a model that is right but overconfident, or right but unaffordable, has not bought what it claims.

(evaluation-stack-where-the-skill-comes-from-a-heuristic)=
### Where the skill comes from: a heuristic

*This split is a heuristic, a way to read where error comes from, not a theorem. It follows the familiar bias–variance argument [@geman1992], extended to shift and to untargeted quantities.*

**In-distribution risk has four parts.** An approximation bias that falls as the model gets more expressive; a structural bias that is zero when the structure matches the true mechanism and a floor when it does not; a variance that grows with the effective degrees of freedom and falls with the amount of data; and the noise floor no model beats. The equation is on the condition page.

**Out-of-distribution risk adds a shift penalty.** The penalty is small when the structure that carries the prediction holds in the new conditions too, and large when the model learned a feature of the training distribution instead.

**Emergent risk is inherited.** An untargeted quantity is a functional of the answer, so its error is the error on the parts of the answer it reads, magnified by how sharply it reads them, plus any structural bias the structure leaves on it. Geostrophic velocity reads the gradient of sea-surface height, so it is sensitive to small scales the SSH score barely weighs, and a map that wins on SSH error can lose on currents. When the structure itself enforces the functional (geostrophy built into QG), the structural part vanishes. The equation is on the quantity page.

**Gupta's two failures are two of these terms.** Over-constrained is the structural bias: a floor that no amount of data lowers. Under-constrained is the variance: a spread too wide for the data we have. So the stacks and the evaluation speak one language, and a measured risk that does not fall with $N$ points at a Spec level to revise.

:::{figure}
:label: fig-model-stack-skill-surfaces
:no-subfigures:

```{image} ../../../images/lens_model_stack/skill_surfaces-light.svg
:class: gs-only-light
:alt: Three response surfaces over the design plane of expressivity and structure, for a structure that matches the true mechanism and moderate data. In-distribution skill is high across the right side, down to the free, expressive corner. Out-of-distribution skill keeps only the structured part of the right side. Emergent skill is highest along the top, where the structure is a law, almost regardless of expressivity.
```

```{image} ../../../images/lens_model_stack/skill_surfaces-dark.svg
:class: gs-only-dark
:alt: Three response surfaces over the design plane of expressivity and structure, for a structure that matches the true mechanism and moderate data. In-distribution skill is high across the right side, down to the free, expressive corner. Out-of-distribution skill keeps only the structured part of the right side. Emergent skill is highest along the top, where the structure is a law, almost regardless of expressivity.
```

Three response surfaces over the design plane of the process-law page, drawn qualitatively for a structure that matches the true mechanism and moderate data. With a wrong structure the top rows of the middle and right panels fall away too. Structure runs up each panel from free weights to a law, and a stronger colour is more skill.
:::

**The three surfaces peak in different places.** Over the design plane of the process-law page, with a structure that matches the true mechanism and moderate data, in-distribution skill reaches down into the free, expressive corner, because a flexible model can memorise the training manifold. Out-of-distribution skill keeps only the structured part of that corner, at a moderate expressivity. Emergent skill lives along the top, where the structure is a law, almost whatever the expressivity. With a wrong structure the top rows of the last two panels collapse as well, and the best point moves back to soft structure: a prior rather than a hard constraint.

(evaluation-stack-what-we-learned-information-after-gupta)=
### What we learned: information, after Gupta

**Learning is a change in uncertainty, not only a reduction.** For Gupta, an estimate that moves us from a prior to a posterior can do three things. It can **reduce** the uncertainty, which is the usual sense of skill. It can **increase** it, when the data say we were overconfident. Or it can **shift** it, keeping the width and moving the centre, when the data correct a bias. The size of the update is the distance from prior to posterior, and it splits into a part from moving and a part from narrowing or widening; whether the update helped is a score against the truth, the log-score gain. A model whose estimates only ever narrow is suspect: it cannot tell us when it was wrong. That makes information a metric family of its own, beside error and calibration.

**Information is about a value, a relationship or a constraint.** Gupta's framing sorts what a score can be about, and it lines up with the quantity level. A value is SSH at a withheld track. A relationship is SSH and the geostrophic currents it implies, which is where emergent skill lives. A constraint is whether potential vorticity is conserved. A score that only ever looks at values misses the other two.

**Which level lost it is the question the outer loop needs.** {cite:t}`nearing2015` bound how much information the inputs hold about the outputs with a flexible, data-driven benchmark, then measure how much of it a model delivers; the gap is information the model lost. Splitting that gap by level, by relaxing one hypothesis at a time as {cite:t}`gharari2021` do for hydrological models, says whether the conservation laws, the architecture, the process law or the noise model lost the most, and so which level to revise. That is the attribution level. The maximum-entropy rule itself stays in the model stack, on the uncertainty page: it is a rule for building a level, and evaluation is what tells us whether it was kept.

(evaluation-stack-metrics-by-reach)=
### Metrics by reach

**Metrics differ in how much of the system they see.** A level can be scored on its own, offline; the whole system only after Execute, online; and each of those again under shift and on untargeted quantities. {cite:t}`beucler2025pareto` make the same point with their offline and online references: a closure that scores well on its own can drift or blow up once it is coupled and run.

| Reach | What it scores | Examples | In the stack |
|---|---|---|---|
| level | one component, offline | a closure's $R^2$ on the subgrid residual; an emulator's one-step error | `diagnostix` `nrmse_score` |
| system | the coupled model after Execute, online | rollout skill, stability, drift of a conserved quantity | `diagnostix` `pv_drift` |
| shift | either of the above under $\Delta P$ | skill in a held-out basin, regime or instrument | the same metrics, on a split by region or regime |
| emergent | quantities never targeted | spectra, derived variables, extremes, budgets | `diagnostix` `psd_score`, `SpectralFlux`, `Coherence` |
| information | what an estimate taught us, and where it was lost | information gain, split into shift and narrowing; information lost per level against a flexible benchmark | gap: no information scores yet |
| inference | the posterior, in every cell | CRPS, coverage, rank histograms, simulation-based calibration | `diagnostix` `crps`, `energy_score`, `coverage`, `rank_histogram`, `calibration_ranks` |

(evaluation-stack-choosing-a-design-point)=
### Choosing a design point

**Model selection becomes navigation on the map.** Choose the design point with the best out-of-distribution and emergent skill, among those whose in-distribution skill clears a bar and whose cost fits a budget. Every benchmark run samples one point of the map, and Beucler's Pareto front is one slice of it: in-distribution error against cost, along one level.

**Gupta's outer loop reads the map.** A risk that falls with $N$ is variance: wait for data or shrink the design. A floor that does not fall is structural bias: revise a Spec level. An emergent failure points at the level whose structure should have forced the quantity: wrong currents point at $H_\text{CL}$ or $H_\text{SA}$, a wrong spread at $H_\text{UN}$ and the score.

(evaluation-stack-the-running-examples-level-by-level)=
## The running examples, level by level

The same two applications on every page. The rows are this stack's levels; the columns are what is scored today and a richer choice; the last column is the question the level's page asks.

(evaluation-stack-example-sea-surface-height)=
### Example: sea-surface height

*A map of SSH from altimetry tracks*

| Level | Today | Richer | Zoom question |
|---|---|---|---|
| quantity | SSH at withheld tracks | emergent: geostrophic currents against drifters; the wavenumber spectrum and the effective resolution of the map [@ballarotta2019] | which derived quantity does the user of the map need? |
| condition | one satellite withheld, same region and period | another basin or season; swath data rather than nadir tracks | does the split leak, when tracks a day apart see the same eddy? |
| reference | the withheld satellite's along-track SSH, treated as exact | its error model, instrument noise plus the representativeness error of a point against a map cell, and the noise floor it sets; climatology as the floor and DUACS as the bar | how much of the RMSE is the track's own error? |
| metric | RMSE and `nrmse_score` | by scale, `psd_score`; for an ensemble, `crps` and `coverage` | does the score reward a smooth map? |
| attribution | none: methods are ranked, not diagnosed | the information in the tracks bounded by a flexible neural map; the loss split between QG and the primitive equations ($H_\text{CL}$), the grid ($H_\text{SA}$), the eddy closure ($H_\text{PP}$) and the noise model ($H_\text{UN}$) | which level loses the most of what the tracks know? |
| solve | one map per day over the period | an ensemble per day; forecasts as rollouts; simulation-based calibration on a twin | how many days before the score stops moving? |
| replace | the withheld-satellite score, standing in for currents | a learned critic of map realism | does it rank OI, QG and a neural map as drifters would? |

**The emergent row is where OI and QG part.** Optimal interpolation can match QG on SSH at withheld tracks, yet smooth away the small eddies whose gradients carry the currents, so it loses on drifters and on the spectrum. QG keeps geostrophy in its Spec, so the currents come with the SSH. A free neural map can win on SSH and still get the spectrum wrong, because nothing in its Spec ties the two.

(evaluation-stack-example-a-methane-plume)=
### Example: a methane plume

*The emission rate from a scene*

| Level | Today | Richer | Zoom question |
|---|---|---|---|
| quantity | the emission rate $Q$ | emergent: the concentration where no pixel was observed; the plume's extent and mass budget; $Q(t)$ on a second overpass | which quantity would a regulator check? |
| condition | simulated plumes like those the method was built on | controlled releases; new winds, stability classes, surfaces or instruments | how far from the simulations is the field? |
| reference | plumes simulated by the same Gaussian plume model the method assumes (an identical twin) | large-eddy plumes in real scenes (a fraternal twin, then a hybrid); controlled releases with the metered $Q$ and its uncertainty; the prior as the floor and IME as the bar | how much of the score was the inverse crime? |
| metric | relative error in $Q$ | coverage of the intervals and CRPS on $Q$; the largest emitters scored on their own | is a 50% error on a small source as bad as on a large one? |
| attribution | none | the information in a scene about $Q$ bounded by an image-to-$Q$ network; the loss split between a steady plume and puffs ($H_\text{SA}$), the dispersion widths ($H_\text{PP}$) and the retrieval noise ($H_\text{UN}$) | is it the wind, the widths or the noise that costs us $Q$? |
| solve | one inversion per test plume | a posterior per plume, and simulation-based calibration over thousands of simulated plumes | can we afford a posterior per test case? |
| replace | the simulated-plume score, standing in for controlled releases | a critic trained on the releases we have | does the gap from simulation to field keep the ranking? |

**The emergent row is where a plume model and an image-to-$Q$ network part.** Both can score well on $Q$. The plume model also predicts the field it was fitted to explain, so its concentration away from the observed pixels can be checked; the network predicts only $Q$, so it has no emergent quantity to be scored on, and a shift shows up only once $Q$ is wrong. And the solve row shows the second payoff of amortizing: simulation-based calibration needs thousands of posteriors, which only an amortized posterior makes affordable.

(evaluation-stack-spec-the-levels)=
## Spec: the levels

*Each level page carries the equations for its own level; this page stays in words.*

(evaluation-stack-equantity-what-is-scored)=
### $E_\text{quantity}$: what is scored

**Question.** Which quantity does the verdict rest on, and did the inference target it?

**Its piece.** A functional of the answer: targeted when it reads only what the inference stack's target asked the data for, emergent otherwise. After Gupta, it is a value, a relationship or a constraint.

**Ladder.** The targeted field, a derived variable, a statistic, extremes, then behaviour (stability, budgets, invariants).

**Level page.** [The quantity](#evaluation-stack-quantity) opens this level, with geostrophic velocity as an emergent quantity and the emergent risk as a heuristic.

(evaluation-stack-econdition-where-it-is-scored)=
### $E_\text{condition}$: where it is scored

**Question.** How far from the training conditions is the test?

**Its piece.** The test distribution against the training one, and the score it defines.

**Ladder.** A random split, a split blocked in time, a held-out region, a new regime, a new instrument or climate.

**Level page.** [The condition](#evaluation-stack-condition) opens this level, with the bias–variance split and the shift penalty.

(evaluation-stack-eref-what-it-is-scored-against)=
### $E_\text{ref}$: what it is scored against

**Question.** What is the answer held against, and how wrong is that?

**Its piece.** A reference with its error model, the noise floor it sets, and the baselines that make a score a skill.

**Ladder.** The identical twin, the fraternal twin, the hybrid, an observed intervention, independent data: GeoBench's [twin ladder](#lens-geobench-the-inverse-crime-and-the-twin-ladder).

**Level page.** [The reference](#evaluation-stack-reference) opens this level, with a noisy reference and triple collocation as worked examples.

(evaluation-stack-emetric-what-counts-as-wrong)=
### $E_\text{metric}$: what counts as wrong

**Question.** Which errors does the score punish, and which does it forgive?

**Its piece.** The per-case score: an error, a skill against a baseline, a proper scoring rule, calibration, or the information an estimate gained; beside it, the knowledge base's fourteen criteria.

**Ladder.** RMSE, a skill score, a score by scale, a proper scoring rule, calibration, information gained.

**Level page.** [The metric](#evaluation-stack-metric) opens this level, with the size of a Gaussian update split into its shift and its change of width, and the log-score gain that says whether it helped.

(evaluation-stack-eattrib-which-level-lost-the-information)=
### $E_\text{attrib}$: which level lost the information

**Question.** Of what the data could tell us, how much did the model deliver, and which level lost the rest?

**Its piece.** A bound on what the inputs know about the outputs, from a flexible benchmark, against what the model delivers, split by relaxing one level of the model stack at a time.

**Ladder.** The total loss, the loss split between data and model, the loss per level, the loss per process.

**Level page.** [The attribution](#evaluation-stack-attribution) opens this level; what it feeds is Gupta's outer loop.

(evaluation-stack-execute-the-evaluation-solve)=
## Execute: the evaluation solve

(evaluation-stack-the-evaluation-solve)=
### The evaluation solve

**Question.** How is the score estimated, and how sure are we of it?

**Its piece.** The average over test cases with its interval, a paired contrast between design points, and the rules by which costs compose along a pipeline.

**Level page.** [The evaluation solve](#evaluation-stack-solve) opens this level, with a paired contrast and its interval as the worked example.

(evaluation-stack-replace-the-proxy-score)=
## Replace: the proxy score

(evaluation-stack-the-proxy-score)=
### The proxy score

**Question.** Can a cheap score stand in for an expensive one?

**Its piece.** A score that ranks design points as the expensive one would, judged by rank agreement. An offline score is chosen, not trained, so this is the one tier where the Replace test strains; a learned critic meets it in full.

**Level page.** [The proxy score](#evaluation-stack-proxy) opens this level, with rank agreement as the worked example and the knowledge base's basis ladder.
