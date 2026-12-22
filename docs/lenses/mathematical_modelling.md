---
title: "Mathematical modelling"
subtitle: "GeoStack · lens 3 of 6 · 1 December 2026"
short_title: "3 · Mathematical modelling"
description: "The modelling cycle: two tracks meet at compare. A random misfit runs the inner loop, which re-estimates the state and the parameters. A systematic one runs the outer loop, which revises the model's hypotheses one rung at a time, or the observing system. The pages below the hub open each part."
label: "lens-mathematical-modelling"
date: "2026-12-01"
---

+++ {"part": "abstract"}

The modelling cycle: two tracks meet at compare. A random misfit runs the inner loop, which re-estimates the state and the parameters. A systematic one runs the outer loop, which revises the model's hypotheses one rung at a time, or the observing system. This page is the hub: the cycle, the libraries on each step, and a [map](#lens-mathematical-modelling-map) of the pages that open it up, from the four stacks a model is written, fitted, judged and acted on in, to the cost plane that makes the loops cheap and the outer loop that revises the model.

+++

:::{admonition} Taught in the courses
:class: seealso
The [mathematical modelling course](#course-modelling) teaches this lens on the Permian plume: the modelling cycle in [chapters 1](#course-modelling-ch1) and [7–9](#course-modelling-ch7), the [hypothesis ladder](#lens-mathematical-modelling-ladder) in [chapter 9](#course-modelling-ch9), identifiability and sensitivity in [chapter 10](#course-modelling-ch10), twins, the oracle and validation designs in [chapters 11–13](#course-modelling-ch11), the six-step cycle in [chapters 14–17](#course-modelling-ch14) and three worked cycles in [chapters 18–20](#course-modelling-ch18). The physics courses' four-layer loop meets the ladder on the [outer loop](#lens-mathematical-modelling-loop) page, and the [free-energy reading](#lens-mathematical-modelling-free-energy) is [scientific ML chapter 22](#course-scientific-ml-ch22).
:::

<div class="gs-legend" aria-label="Shelves">
<div><span class="gs-chip gs-describe"></span><span class="gs-k gs-describe">describe</span><span class="gs-who">mathax</span></div>
<div><span class="gs-chip gs-fit"></span><span class="gs-k gs-fit">fit</span><span class="gs-who">inferax, pyrox</span></div>
<div><span class="gs-chip gs-physics"></span><span class="gs-k gs-physics">physics</span><span class="gs-who">GeoNumerics</span></div>
<div><span class="gs-chip gs-data"></span><span class="gs-k gs-data">data</span><span class="gs-who">GeoStack (geotoolz)</span></div>
<div><span class="gs-chip gs-assemble"></span><span class="gs-k gs-assemble">assemble</span><span class="gs-who">GeoModels</span></div>
<div><span class="gs-chip gs-orch"></span><span class="gs-k gs-orch">orchestrate</span><span class="gs-who">pipekit</span></div>
<div><span class="gs-chip gs-chip-dash"></span><span class="gs-who">dashed, numbered: off the shelf the lens expects, or no library yet</span></div>
<div><span class="gs-badge gs-badge-d">D</span><span class="gs-who">handed to the data-engineering lens</span></div>
<div><span class="gs-badge gs-badge-p">P</span><span class="gs-who">has a probabilistic-numerics counterpart</span></div>
</div>

::::{figure}
:label: fig-lens-mathematical-modelling-2
:class: gs-figure
:no-subfigures:

:::{grid} 1
<div style="overflow-x:auto">
<div class="gs-flow gs-flow-levels gs-railed gs-mm-cycle">
<div><div class="gs-step gs-step-plain"><span class="gs-name">Real-world system</span></div></div>
<div class="gs-split gs-split-arms"><span class="gs-split-l"></span><span class="gs-split-r"></span><span class="gs-arm-lab gs-arm-lab-l">modelling</span><span class="gs-arm-lab gs-arm-lab-r">observing</span><span class="gs-rail gs-rail-dash" style="right:-22px;top:12px;bottom:0"></span><span class="gs-stub gs-stub-dash gs-stub-hl" style="left:calc(75% + 4px);right:-22px;top:12px"></span></div>
<div class="gs-pair"><div class="gs-step gs-step-physics"><span class="gs-name">Equations</span><span class="gs-q">physical terms</span><span class="gs-libs">geophysix</span></div><div class="gs-step gs-step-data"><span class="gs-name">Measurements</span><span class="gs-tags"><span class="gs-badge gs-badge-d">D</span></span><span class="gs-q">read products</span><span class="gs-libs">geoproducts</span><span class="gs-libs">geocatalog</span></div><span class="gs-rail gs-rail-dash" style="right:-22px;top:0;bottom:0"></span></div>
<div class="gs-pair"><div class="gs-arrow"></div><div class="gs-arrow"></div><span class="gs-rail gs-rail-dash" style="right:-22px;top:0;bottom:0"></span></div>
<div class="gs-pair"><div class="gs-step gs-step-physics"><span class="gs-name">Discretised</span><span class="gs-q">operators</span><span class="gs-libs">gridax</span><span class="gs-libs">spectraldiffx</span></div><div class="gs-step gs-step-physics"><span class="gs-name">Retrievals</span><span class="gs-q">radiometry</span><span class="gs-libs">radiomax</span></div><span class="gs-rail gs-rail-dash" style="right:-22px;top:0;bottom:0"></span></div>
<div class="gs-pair"><div class="gs-arrow"></div><div class="gs-arrow"></div><span class="gs-rail gs-rail-dash" style="right:-22px;top:0;bottom:0"></span></div>
<div class="gs-pair"><div class="gs-step gs-step-assemble"><span class="gs-name">Model</span><span class="gs-q">predictions</span><span class="gs-libs">sesmax · radtrax</span><span class="gs-libs">plumax</span></div><div class="gs-step gs-step-data"><span class="gs-name">Regridded</span><span class="gs-tags"><span class="gs-badge gs-badge-d">D</span></span><span class="gs-q">observations</span><span class="gs-libs">geoops</span></div><span class="gs-rail" style="left:-22px;top:50%;bottom:0"></span><span class="gs-stub gs-stub-hr" style="left:-22px;right:100%;top:50%"></span><span class="gs-rail gs-rail-dash" style="right:-22px;top:0;bottom:0"></span><span class="gs-rail-lab" style="left:calc(100% + 27px)">outer loop: the ladder</span></div>
<div class="gs-join gs-join-arms"><span class="gs-join-head"></span><span class="gs-arm-lab gs-arm-lab-l">predictions</span><span class="gs-arm-lab gs-arm-lab-r">observations</span><span class="gs-rail" style="left:-22px;top:0;bottom:0"></span><span class="gs-rail gs-rail-dash" style="right:-22px;top:0;bottom:0"></span></div>
<div><div class="gs-step gs-step-orch"><span class="gs-name">Compare</span><span class="gs-tags"><span class="gs-badge gs-badge-d">D</span><span class="gs-badge gs-mm-flag">1</span></span><span class="gs-q">matchup, misfit, scores</span><span class="gs-libs">geocatalog.matchup</span><span class="gs-libs">pipekit-evaluate · diagnostix</span></div><span class="gs-rail" style="left:-22px;top:0;bottom:0"></span><span class="gs-rail gs-rail-dash" style="right:-22px;top:0;bottom:0"></span><span class="gs-rail-lab gs-rail-lab-up" style="right:calc(100% + 27px)">pipekit-cycle</span></div>
<div class="gs-split gs-split-arms"><span class="gs-split-l"></span><span class="gs-split-r"></span><span class="gs-arm-lab gs-arm-lab-l">random</span><span class="gs-arm-lab gs-arm-lab-r">systematic</span><span class="gs-rail" style="left:-22px;top:0;bottom:0"></span><span class="gs-rail gs-rail-dash" style="right:-22px;top:0;bottom:0"></span></div>
<div class="gs-pair"><div class="gs-step gs-step-fit"><span class="gs-name">Inner loop</span><span class="gs-q">state, parameters</span><span class="gs-libs">filterax · vardax</span><span class="gs-libs">pyrox-ssm</span><span class="gs-libs">argminax · pyrox</span></div><div class="gs-step gs-step-plain"><span class="gs-name">Outer loop</span><span class="gs-q">climb the ladder</span><span class="gs-libs">noise, closures,</span><span class="gs-libs">architecture, laws</span></div><span class="gs-rail" style="left:-22px;top:0;height:50%"></span><span class="gs-stub" style="left:-22px;right:100%;top:50%"></span><span class="gs-rail gs-rail-dash" style="right:-22px;top:0;height:50%"></span><span class="gs-stub gs-stub-dash" style="left:100%;right:-22px;top:50%"></span></div>
</div>
</div>
:::

Data assimilation spans three repos (the model in pyrox-ssm, the algorithms in filterax and vardax, the loop in pipekit-cycle) because each piece sits on its own rung.
::::

| Step | Libraries | Shelf |
|---|---|---|
| Equations | `geophysix` for the physical terms | physics |
| Discretised | `gridax`, `spectraldiffx` | physics |
| Model → predictions | `sesmax`, `radtrax`, `plumax` | assemble |
| Measurements | `geoproducts` reads them, `geocatalog` indexes them | data |
| Retrievals | `radiomax`: radiometry, spectral response, empirical retrievals | physics |
| Regridded → observations | `geoops` (reproject, resample) | data |
| Compare | `geocatalog.matchup` pairs predictions with observations in space and time; `pipekit-evaluate`, `diagnostix` score them | orchestrate ① |
| Inner loop | state: `filterax`, `vardax`, `pyrox-ssm`; parameters: `argminax`, `pyrox`; run by `pipekit-cycle` | fit |
| Outer loop | you climb the [hypothesis ladder](#lens-mathematical-modelling-ladder): the uncertainty, the process forms, the architecture or the conservation laws, or the observing system; no library compares structures yet ([outer loop](#lens-mathematical-modelling-where-it-doesnt-fit) note 4) | people |

(lens-mathematical-modelling-modelling)=
### Where it doesn't fit

- **[1]** **Evaluation is split.** Compare uses both pipekit-evaluate and diagnostix; see [note 3 on the scientific-ML page](#lens-scientific-ml).
- **[?]** **One placement is my reading.** geoops as the regridding step on the observing track. The matchup under compare is confirmed: it is `geocatalog.matchup`, in the [data-engineering lens](#lens-data-engineering).

(lens-mathematical-modelling-map)=
## Map of the lens

**Three questions, one page each.** The cycle above says which loop to run next. The [hypothesis ladder](#lens-mathematical-modelling-ladder) says what the outer loop revises. The [cost plane](#cost-plane) says how cheaply each loop can be run. Around them, four stacks say what a model, an inference, an evaluation and a decision are made of, so that every component has one home.

| Page | The question it answers |
|---|---|
| [Overview: four stacks, two routes, Gupta's ladder](#three-stacks) | What is a model, an inference, an evaluation and a decision made of? Four stacks in three tiers (Spec, Execute, Replace); Gupta's ladder from the physics down and jejjohnson's game of dependencies from the data up; the ladder with the stack's libraries and the applications' choices on each rung |
| [The cost plane](#cost-plane) | How does a trusted, slow method become a fast one? The six-step cycle as a plane of models against inference, its two walls, and the moves that cut the cost |
| [The execute loop](#execute-loop) | Why is wall ② a product of nested solves, and which tier of which stack does each way out change? |
| [The outer loop](#outer-loop) | What does a systematic misfit say, and how is a level of the model inferred from data? The misfit table, Gupta's four inferences, the maximum-entropy route, and the physics courses' four-layer loop |
| [Membership tests](#membership-tests) | Where does a component belong: which stack, which tier, which level? |
| [The model stack](#model-stack) | The levels of a model, one page each: conservation, architecture, process law, uncertainty, then the solve and the emulator |
| [The inference stack](#inference-stack) | The levels of an inference: target, score, approximation, then the solve and the amortized posterior |
| [The evaluation stack](#evaluation-stack) | The levels of an evaluation: quantity, condition, reference, metric, attribution, then the solve and the proxy score |
| [The decision stack](#decision-stack) | What is done with the belief, as in a digital twin: utility, action, planning approximation, then the planning solve and the learned policy |
| Background | The [modeling cycle](#bg-modeling-cycle) worked on one methane plume, with three worked cycles and one [on real station data](#bg-cycle-station-map); [Navier–Stokes, nine ways](#bg-navier-stokes); and [the cycle as free-energy minimisation](#lens-mathematical-modelling-free-energy) |

:::{admonition} Sources and status
:class: dropdown
Shelves as on the [Layer Map](https://jejjohnson.github.io/geostack/stack-layer-map) (geostack PR #331). "Inherited" marks libraries the stack uses but does not contribute to. The six-step cycle is from geostack's `six-step-cycle` skill. The hypothesis ladder, the kinds of learning and the maximum-entropy route follow H. V. Gupta, *Towards a General Theory of Learning with Models & Data*, the 2017 Robert E. Horton Lecture (Annual Meeting of the American Meteorological Society, Seattle).
:::
