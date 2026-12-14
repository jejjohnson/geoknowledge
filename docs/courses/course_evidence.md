---
title: "Evidence and attribution: did X cause Y, and how do we know?"
subtitle: "GeoStack · course 17 of 18 · 14 December 2026"
short_title: "17 · Evidence and attribution"
description: "Geoscience asks three kinds of cause question: which source made this plume, whether warming made this heatwave more likely, and whether telling operators about their leaks cut emissions. All three compare what happened with what would have happened otherwise, a world nobody observes, and all three lean on the past for a baseline. This course teaches the logic behind them: potential outcomes and causal graphs, source attribution, historical inference, event attribution, the evaluation of interventions, and the habits that stop us fooling ourselves. Twenty-eight chapters in six parts. The running example asks whether UNEP's methane notifications reduced emissions in the Permian Basin; the event-attribution part follows the 2022 Mediterranean marine heatwave from the physics course."
label: "course-evidence"
date: "2026-12-14"
keywords: ["causal inference", "attribution", "counterfactuals", "event attribution", "difference-in-differences", "historical inference", "sensitivity analysis", "methane"]
numbering:
  figure: true
  table: true
  equation: true
---

+++ {"part": "abstract"}

Geoscience asks three kinds of cause question: which source made this plume, whether warming made this heatwave more likely, and whether telling operators about their leaks cut emissions. All three compare what happened with what would have happened otherwise, a world nobody observes, and all three lean on the past for a baseline. This course teaches the logic behind them: potential outcomes and causal graphs, source attribution, historical inference, event attribution, the evaluation of interventions, and the habits that stop us fooling ourselves. Twenty-eight chapters in six parts. The running example asks whether UNEP's methane notifications reduced emissions in the Permian Basin; the event-attribution part follows the 2022 Mediterranean marine heatwave from the physics course.

+++

(course-evidence-why)=
## Why this course

Every GeoStack campaign has an attribute phase, and no other course teaches its logic. With [decisions and incentives](#course-decisions) it makes up the judgement layer of the set, the last two phases of every campaign: is the claim true, and what should be done about it. The [judgement lens](#lens-judgement) reads both against the stack. The theory courses say what a model is made of, how it is solved, which one to build and how to fit it; this one asks what a fitted model lets you claim about causes, and what it does not.

Geoscience asks three kinds of cause question, and the course is built on them.

:::{table} The three attribution questions, what each compares, and where the course teaches it.
:label: tbl-course-evidence-questions
| Question | Kind | Compares | Main tool | Part |
| --- | --- | --- | --- | --- |
| Which facility made this plume? | source attribution | the observed scene against the scene each candidate source would make | a forward model as a causal model; a posterior over sources | [II](#course-evidence-part-2) |
| Did warming make this heatwave more likely? | event attribution | the world we have against a world without the forcing | factual and counterfactual ensembles; the probability ratio | [IV](#course-evidence-part-4) |
| Did notifying operators cut emissions? | intervention evaluation | notified sites against the same sites un-notified | difference-in-differences, synthetic controls | [V](#course-evidence-part-5) |
:::

All three compare what happened with what would have happened otherwise: a counterfactual, which nobody observes. Each needs a fair stand-in for it, and each leans on the past: a baseline to measure against, a record to trust, and a history that explains why the system is where it is ([Part III](#course-evidence-part-3)).

(course-evidence-how)=
## How the course works

One language for causes
: [Part I](#course-evidence-part-1) gives the two languages the rest of the course speaks: potential outcomes (what each unit would do under each treatment) and causal graphs (which variable listens to which). Pearl's ladder (seeing, doing, imagining) sorts every later question by the rung it needs.

Two routes
: The **Permian route** follows the notification question from a detection to a claim. The **heatwave route** follows the [physics course](#course-physics)'s 2022 Mediterranean marine heatwave through event attribution. Each card names its route: `permian`, `heatwave` or `both`.

One through-line
: Every causal or historical claim depends on choices: the baseline, the homogenisation, the proxy calibration, the reanalysis, the event definition, the model. Each chapter that makes such a choice hands it on as a knob, and [chapter 25](#course-evidence-ch25) turns them all at once to show which ones the claim hangs on.

How it is assessed
: Each part ends in a one-page memo stating a claim, its counterfactual and what would refute it. The capstone is a pre-registered evaluation of the notifications, with a multiverse sensitivity analysis.

(course-evidence-ladder)=
## Pearl's ladder

Each rung asks a question the rung above it cannot answer from its own data.

:::{table} The three rungs of the ladder of causation, with a question from each route.
:label: tbl-course-evidence-ladder
| Rung | Activity | Typical question | Permian route | Heatwave route | Chapters |
| --- | --- | --- | --- | --- | --- |
| 1 · Association | seeing | what does $X$ tell me about $Y$? | do notified sites emit less? | are hot summers warmer seas? | [1](#course-evidence-ch1) |
| 2 · Intervention | doing | what happens to $Y$ if I set $X$? | what if we notified every site? | what if we removed the forcing? | [3](#course-evidence-ch3), [4](#course-evidence-ch4), [14](#course-evidence-ch14), [18](#course-evidence-ch18)–[22](#course-evidence-ch22) |
| 3 · Counterfactual | imagining | would $Y$ have happened had $X$ been different, given what did happen? | would this site have repaired without the notice? | would this heatwave have happened without warming? | [2](#course-evidence-ch2), [17](#course-evidence-ch17) |
:::

Here $X$ is a cause (a notification, a forcing) and $Y$ an outcome (an emission rate, a sea-surface temperature).

(course-evidence-running-example)=
## The running example: did the notifications work?

Since 2023, UNEP's Methane Alert and Response System has told governments and operators when a satellite sees a large methane plume at one of their facilities. In the Permian Basin, some sites were notified and some, emitting just as visibly, were not yet. A year later, the notified sites look quieter. Did the notification cause that, or was it the weather, the price of gas, a regulation that arrived at the same time, or the fact that only the biggest and most visible plumes were notified in the first place?

Answering takes all three kinds of attribution. Source attribution says which facility, and which operator, each plume belongs to. Historical inference gives the baseline against which "quieter" is measured, from a record of overpasses whose sensors and processing changed along the way. Intervention evaluation compares notified sites with comparable sites that were not notified, and the last part of the course asks whether the answer survives every defensible way of setting the comparison up.

The heatwave route asks the event-attribution question of the [physics course](#course-physics)'s running example: did warming make the 2022 Mediterranean marine heatwave more likely, or more intense?

:::{figure} ../images/course_evidence/scene.svg
:label: fig-course-evidence-scene
:alt: The notification question as a scene: a satellite detects plumes over Permian facilities, a plume is traced to its facility and operator, a notification is sent to some sites, and two emission records (notified and comparison sites) are compared before and after the notification against a baseline
:width: 100%

The running example, from a detection to a claim.
The numbered markers are the six {term}`stages <stage>` of the running example, listed below.
:::

:::{table} The stages of the running example, and the chapters that serve each.
:label: tbl-course-evidence-stages
| Stage | What has to be right | Chapters |
| --- | --- | --- |
| 1 · Detect | A plume above the detection limit, on one overpass | [5](#course-evidence-ch5), [7](#course-evidence-ch7), [12](#course-evidence-ch12), [21](#course-evidence-ch21), [26](#course-evidence-ch26) |
| 2 · Attribute | Which facility made it, and who operates it | [5](#course-evidence-ch5), [6](#course-evidence-ch6), [7](#course-evidence-ch7), [8](#course-evidence-ch8) |
| 3 · Notify | The operator is told: the treatment | [2](#course-evidence-ch2), [8](#course-evidence-ch8), [18](#course-evidence-ch18), [21](#course-evidence-ch21) |
| 4 · Baseline | What emissions were before, from a record with seams | [9](#course-evidence-ch9), [10](#course-evidence-ch10), [11](#course-evidence-ch11), [12](#course-evidence-ch12), [13](#course-evidence-ch13), [14](#course-evidence-ch14) |
| 5 · Compare | Notified sites against similar sites that were not | [1](#course-evidence-ch1), [2](#course-evidence-ch2), [3](#course-evidence-ch3), [4](#course-evidence-ch4), [18](#course-evidence-ch18), [19](#course-evidence-ch19), [20](#course-evidence-ch20), [21](#course-evidence-ch21), [22](#course-evidence-ch22) |
| 6 · Claim | An effect with an interval that survives every defensible choice | [0](#course-evidence-ch0), [14](#course-evidence-ch14), [15](#course-evidence-ch15), [16](#course-evidence-ch16), [17](#course-evidence-ch17), [19](#course-evidence-ch19), [22](#course-evidence-ch22), [23](#course-evidence-ch23), [24](#course-evidence-ch24), [25](#course-evidence-ch25), [26](#course-evidence-ch26), [27](#course-evidence-ch27), [capstone](#course-evidence-capstone) |
:::

Running-example data: [UNEP Eye on Methane (MARS)](https://methanedata.unep.org) plumes, notifications and persistence; the [Carbon Mapper data portal](https://data.carbonmapper.org/); [NASA EMIT](https://earth.jpl.nasa.gov/emit/) and Sentinel-2 on [Copernicus](https://sentinels.copernicus.eu/); for the heatwave route, [Copernicus Marine](https://marine.copernicus.eu/) sea-surface temperature and the [CMIP6](https://pcmdi.llnl.gov/CMIP6/) historical and hist-nat ensembles.

(course-evidence-contents)=
## Twenty-eight chapters and a capstone

Read top to bottom: each chapter builds on the ones above it; choose a row to go to its chapter.

(fig-course-evidence-contents)=
::::{div}
:class: gs-figure

<div class="gs-co-strata" aria-label="Chapters in order">
<a class="gs-co-layer gs-co-pro" href="#course-evidence-ch0"><span class="gs-co-n">0</span><span class="gs-co-lt"><span class="gs-co-lname">Question first</span><span class="gs-co-lshort">the three attribution questions, and the decision each one feeds</span></span><span class="gs-co-lneeds">start here</span></a>
<a class="gs-co-layer gs-co-pro" href="#course-evidence-ch1"><span class="gs-co-n">1</span><span class="gs-co-lt"><span class="gs-co-lname">Correlation, confounding and Simpson's paradox</span><span class="gs-co-lshort">why the pooled trend can point the wrong way</span></span><span class="gs-co-lneeds">builds on 0</span></a>
<a class="gs-co-layer gs-co-pro" href="#course-evidence-ch2"><span class="gs-co-n">2</span><span class="gs-co-lt"><span class="gs-co-lname">Potential outcomes</span><span class="gs-co-lshort">counterfactuals, treatment effects, the fundamental problem</span></span><span class="gs-co-lneeds">builds on 0</span></a>
<a class="gs-co-layer gs-co-pro" href="#course-evidence-ch3"><span class="gs-co-n">3</span><span class="gs-co-lt"><span class="gs-co-lname">Causal graphs and the do-operator</span><span class="gs-co-lshort">which variable listens to which; intervening against conditioning</span></span><span class="gs-co-lneeds">builds on 1, 2</span></a>
<a class="gs-co-layer gs-co-pro" href="#course-evidence-ch4"><span class="gs-co-n">4</span><span class="gs-co-lt"><span class="gs-co-lname">Identification</span><span class="gs-co-lshort">back-door, front-door, instruments: when the data can answer at all</span></span><span class="gs-co-lneeds">builds on 3</span></a>
<a class="gs-co-layer gs-co-dif" href="#course-evidence-ch5"><span class="gs-co-n">5</span><span class="gs-co-lt"><span class="gs-co-lname">Forward models as causal models</span><span class="gs-co-lshort">the plume as a structural equation: source → wind → column → radiance</span></span><span class="gs-co-lneeds">builds on 3</span></a>
<a class="gs-co-layer gs-co-dif" href="#course-evidence-ch6"><span class="gs-co-n">6</span><span class="gs-co-lt"><span class="gs-co-lname">Which source, and how sure</span><span class="gs-co-lshort">a posterior over candidate sources</span></span><span class="gs-co-lneeds">builds on 5</span></a>
<a class="gs-co-layer gs-co-dif" href="#course-evidence-ch7"><span class="gs-co-n">7</span><span class="gs-co-lt"><span class="gs-co-lname">Confusers</span><span class="gs-co-lshort">neighbours, wind error and surface artefacts that mimic a plume</span></span><span class="gs-co-lneeds">builds on 6</span></a>
<a class="gs-co-layer gs-co-dif" href="#course-evidence-ch8"><span class="gs-co-n">8</span><span class="gs-co-lt"><span class="gs-co-lname">From facility to accountable party (elective)</span><span class="gs-co-lshort">linking assets to operators and owners</span></span><span class="gs-co-lneeds">builds on 6</span></a>
<a class="gs-co-layer gs-co-cov" href="#course-evidence-ch9"><span class="gs-co-n">9</span><span class="gs-co-lt"><span class="gs-co-lname">Baselines and reference periods</span><span class="gs-co-lshort">climatologies and anomalies, and how the period changes the answer</span></span><span class="gs-co-lneeds">builds on 0</span></a>
<a class="gs-co-layer gs-co-cov" href="#course-evidence-ch10"><span class="gs-co-n">10</span><span class="gs-co-lt"><span class="gs-co-lname">Records and their seams</span><span class="gs-co-lshort">homogenising across sensor changes, moves and reprocessing</span></span><span class="gs-co-lneeds">builds on 9</span></a>
<a class="gs-co-layer gs-co-cov" href="#course-evidence-ch11"><span class="gs-co-n">11</span><span class="gs-co-lt"><span class="gs-co-lname">Proxies and dating</span><span class="gs-co-lshort">ice cores, sediments, tree rings; radiometric dating; the methane and δ¹³C record</span></span><span class="gs-co-lneeds">builds on 9</span></a>
<a class="gs-co-layer gs-co-cov" href="#course-evidence-ch12"><span class="gs-co-n">12</span><span class="gs-co-lt"><span class="gs-co-lname">Reanalysis (elective)</span><span class="gs-co-lshort">the past reconstructed with a model and every observation it can use</span></span><span class="gs-co-lneeds">builds on 9, 10</span></a>
<a class="gs-co-layer gs-co-cov" href="#course-evidence-ch13"><span class="gs-co-n">13</span><span class="gs-co-lt"><span class="gs-co-lname">Path dependence and hysteresis</span><span class="gs-co-lshort">deep-time reservoirs, a century of wells, ecosystems that do not recover the way they fell</span></span><span class="gs-co-lneeds">builds on 9</span></a>
<a class="gs-co-layer gs-co-lin" href="#course-evidence-ch14"><span class="gs-co-n">14</span><span class="gs-co-lt"><span class="gs-co-lname">Factual and counterfactual worlds</span><span class="gs-co-lshort">ensembles with and without a forcing, and what each must hold fixed</span></span><span class="gs-co-lneeds">builds on 2, 9</span></a>
<a class="gs-co-layer gs-co-lin" href="#course-evidence-ch15"><span class="gs-co-n">15</span><span class="gs-co-lt"><span class="gs-co-lname">Probability ratio and attributable risk</span><span class="gs-co-lshort">PR = p₁/p₀ and FAR = 1 − p₀/p₁, with intervals</span></span><span class="gs-co-lneeds">builds on 14</span></a>
<a class="gs-co-layer gs-co-lin" href="#course-evidence-ch16"><span class="gs-co-n">16</span><span class="gs-co-lt"><span class="gs-co-lname">Extremes for attribution</span><span class="gs-co-lshort">GEV fits, return periods and the event-definition problem</span></span><span class="gs-co-lneeds">builds on 15</span></a>
<a class="gs-co-layer gs-co-lin" href="#course-evidence-ch17"><span class="gs-co-n">17</span><span class="gs-co-lt"><span class="gs-co-lname">Conditional attribution: holding the event fixed</span><span class="gs-co-lshort">the observed circulation held fixed; the dynamic and thermodynamic split</span></span><span class="gs-co-lneeds">builds on 14</span></a>
<a class="gs-co-layer gs-co-int" href="#course-evidence-ch18"><span class="gs-co-n">18</span><span class="gs-co-lt"><span class="gs-co-lname">Experiments, and why we rarely have them</span><span class="gs-co-lshort">randomisation, its ethics and cost; what a notification trial would need</span></span><span class="gs-co-lneeds">builds on 2</span></a>
<a class="gs-co-layer gs-co-int" href="#course-evidence-ch19"><span class="gs-co-n">19</span><span class="gs-co-lt"><span class="gs-co-lname">Difference-in-differences</span><span class="gs-co-lshort">parallel trends, event studies and staggered rollout</span></span><span class="gs-co-lneeds">builds on 4, 18</span></a>
<a class="gs-co-layer gs-co-int" href="#course-evidence-ch20"><span class="gs-co-n">20</span><span class="gs-co-lt"><span class="gs-co-lname">Synthetic controls</span><span class="gs-co-lshort">a weighted control site built from untreated ones</span></span><span class="gs-co-lneeds">builds on 19</span></a>
<a class="gs-co-layer gs-co-int" href="#course-evidence-ch21"><span class="gs-co-n">21</span><span class="gs-co-lt"><span class="gs-co-lname">Natural experiments (elective)</span><span class="gs-co-lshort">a regression discontinuity at the detection threshold; instruments from overpass timing</span></span><span class="gs-co-lneeds">builds on 4</span></a>
<a class="gs-co-layer gs-co-int" href="#course-evidence-ch22"><span class="gs-co-n">22</span><span class="gs-co-lt"><span class="gs-co-lname">Intermittent sources</span><span class="gs-co-lshort">interrupted time series when the outcome flickers; persistence as the outcome</span></span><span class="gs-co-lneeds">builds on 19</span></a>
<a class="gs-co-layer gs-co-par" href="#course-evidence-ch23"><span class="gs-co-n">23</span><span class="gs-co-lt"><span class="gs-co-lname">Falsifiability and pre-registration</span><span class="gs-co-lshort">stating what would refute the claim before looking</span></span><span class="gs-co-lneeds">builds on 0</span></a>
<a class="gs-co-layer gs-co-par" href="#course-evidence-ch24"><span class="gs-co-n">24</span><span class="gs-co-lt"><span class="gs-co-lname">Forking paths and multiple comparisons</span><span class="gs-co-lshort">many basins, many thresholds, one lucky result</span></span><span class="gs-co-lneeds">builds on 23</span></a>
<a class="gs-co-layer gs-co-par" href="#course-evidence-ch25"><span class="gs-co-n">25</span><span class="gs-co-lt"><span class="gs-co-lname">Sensitivity analysis and model critique</span><span class="gs-co-lshort">local and global sensitivity, posterior checks, E-values and the multiverse</span></span><span class="gs-co-lneeds">builds on 4, 9, 10, 16, 24</span></a>
<a class="gs-co-layer gs-co-par" href="#course-evidence-ch26"><span class="gs-co-n">26</span><span class="gs-co-lt"><span class="gs-co-lname">Selection by detection (elective)</span><span class="gs-co-lshort">you only see plumes above the detection limit</span></span><span class="gs-co-lneeds">builds on 2</span></a>
<a class="gs-co-layer gs-co-par" href="#course-evidence-ch27"><span class="gs-co-n">27</span><span class="gs-co-lt"><span class="gs-co-lname">Provenance and reproducibility (elective)</span><span class="gs-co-lshort">the attribution as a rerunnable pipeline</span></span><span class="gs-co-lneeds">builds on 23</span></a>
<a class="gs-co-layer gs-co-cap" href="#course-evidence-capstone"><span class="gs-co-n">C</span><span class="gs-co-lt"><span class="gs-co-lname">Did the notifications reduce Permian emissions?</span><span class="gs-co-lshort">a pre-registered evaluation, with a multiverse</span></span><span class="gs-co-lneeds">builds on every part</span></a>
</div>

<div class="gs-legend" aria-label="Parts">
<div><span class="gs-chip gs-co-pro"></span><span class="gs-who">Part I · What a cause is</span></div>
<div><span class="gs-chip gs-co-dif"></span><span class="gs-who">Part II · Source attribution</span></div>
<div><span class="gs-chip gs-co-cov"></span><span class="gs-who">Part III · Historical inference</span></div>
<div><span class="gs-chip gs-co-lin"></span><span class="gs-who">Part IV · Event attribution</span></div>
<div><span class="gs-chip gs-co-int"></span><span class="gs-who">Part V · Intervention evaluation</span></div>
<div><span class="gs-chip gs-co-par"></span><span class="gs-who">Part VI · Not fooling ourselves</span></div>
<div><span class="gs-chip gs-co-cap"></span><span class="gs-who">Capstone</span></div>
</div>

:::{div}
:class: gs-figcap
The chapters and the capstone in reading order, coloured by part; the right-hand column names the chapters each one builds on.
:::
::::

(course-evidence-chain)=
## The chain

The course goes from what a cause is, through the three kinds of attribution and the past they lean on, to the checks that keep a causal claim honest; each box is one part, with the chapters that teach it.

(fig-course-evidence-chain)=
:::::{div}
:class: gs-figure

::::{div}
:class: gs-flow gs-co-chain

:::{div}
:class: gs-step gs-co-step gs-co-pro
{span .gs-name}`What a cause is` {span .gs-lvl}`ch. 0–4` {span .gs-q}`seeing, doing, imagining, and when the data can answer`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-dif
{span .gs-name}`Source attribution` {span .gs-lvl}`ch. 5–8` {span .gs-q}`which facility made this plume, and how sure`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-cov
{span .gs-name}`Historical inference` {span .gs-lvl}`ch. 9–13` {span .gs-q}`the baseline, the record and the past that explains the present`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-lin
{span .gs-name}`Event attribution` {span .gs-lvl}`ch. 14–17` {span .gs-q}`did warming make this event likelier, or worse?`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-int
{span .gs-name}`Intervention evaluation` {span .gs-lvl}`ch. 18–22` {span .gs-q}`did the notifications work?`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-par
{span .gs-name}`Not fooling ourselves` {span .gs-lvl}`ch. 23–27` {span .gs-q}`claims stated before looking, checked against every choice`
:::

<div class="gs-arrow"></div>
<div class="gs-co-handover">and then someone has to act on the claim</div>
<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-comp gs-step-dashed
{span .gs-name}`Then decisions and benchmarks` {span .gs-lvl}`decisions and incentives · GeoBench` {span .gs-q}`what a claim is worth to the people who act on it; validation designs for attribution`
:::
::::

:::{div}
:class: gs-figcap
Each box is one part of the course, coloured as in the contents and labelled with its chapters.
The dashed box is where this course hands over.
:::
:::::

(course-evidence-how-to-read)=
## How to read a chapter

Every chapter below has the same parts: a heading line (core or *elective*, its gist and the {term}`stages <stage>` it serves), its route, a lead, a plain-words box, the chapters it builds on, its concepts, trade-offs, geoscience and ML uses, a folded box with the toolbox, where it stands in GeoStack, the maths modules and the other courses it touches, a pitfall, and a {term}`build step` with its {term}`sketch` folded underneath.

(course-evidence-knobs)=
## The knobs handed to chapter 25

The choices the course makes on the way, each of which a claim can hang on.

:::{table} The choices behind a causal or historical claim, where each is made, and its alternatives.
:label: tbl-course-evidence-knobs
| Knob | Set in | Alternatives a referee could ask for |
| --- | --- | --- |
| Reference period | [9](#course-evidence-ch9) | 1991–2020 against 1981–2010; a pre-notification year against two |
| Homogenisation | [10](#course-evidence-ch10) | no adjustment; neighbour-difference; a full pairwise method |
| Proxy calibration | [11](#course-evidence-ch11) | the source signatures of the δ¹³C mixing model; the age model |
| Reanalysis | [12](#course-evidence-ch12) | ERA5 against MERRA-2 winds |
| Event definition | [16](#course-evidence-ch16) | the threshold, the region and the duration that define "the event" |
| Model and estimator | [19](#course-evidence-ch19)–[22](#course-evidence-ch22) | difference-in-differences, synthetic control, a persistence model |
| Sample | [24](#course-evidence-ch24), [26](#course-evidence-ch26) | which basins, which detection threshold |
:::

(course-evidence-toolbox)=
## The reference toolbox

:::{table} The reference toolbox.
:label: tbl-course-evidence-toolbox
| Tool | Role | Use |
| --- | --- | --- |
| **pandas and NumPy** | Panels of sites by months | Every estimator in Parts V and VI. |
| **statsmodels and linearmodels** | Regressions with fixed effects | Difference-in-differences and event studies. |
| **DoWhy** | Graphs, identification and refutation | Parts I and VI. |
| **NumPyro** | Bayesian source attribution and persistence | Parts II and V. |
| **SciPy and pyextremes** | Extreme-value fits | Part IV. |
| **SALib** | Global sensitivity | Chapter 25. |
| **GeoStack** | The stack's own libraries | plumax (forward models and inversions), diagnostix and pipekit-evaluate (scoring), GeoBench (cards): named in each card. |
:::

(course-evidence-steps)=
## Where GeoStack meets this course

:::{table} Where GeoStack meets this course.
:label: tbl-course-evidence-steps
| Part of the stack | Where | Chapters | What this course adds |
| --- | --- | --- | --- |
| forward models | **plumax, radtrax** | [5](#course-evidence-ch5), [6](#course-evidence-ch6), [7](#course-evidence-ch7) | The forward model read as a causal model, and a posterior over sources. |
| the attribute phase | **the methane, ocean-surface and land-extremes campaigns** | [0](#course-evidence-ch0), [14](#course-evidence-ch14)–[22](#course-evidence-ch22) | The logic of the phase, which the campaigns name but do not teach. |
| scoring | **diagnostix, pipekit-evaluate, GeoBench** | [23](#course-evidence-ch23)–[25](#course-evidence-ch25) | Validation designs for causal claims. |
| No home yet | **causal estimators, event attribution, multiverse runs** | [19](#course-evidence-ch19)–[22](#course-evidence-ch22), [15](#course-evidence-ch15), [25](#course-evidence-ch25) | Tools the attribute phase needs and the stack does not carry. |
:::

(course-evidence-trad)=
## From a traditional course to our chapters

:::{table} From a traditional course to our chapters.
:label: tbl-course-evidence-trad
| Traditional topic | Here | Free resource |
| --- | --- | --- |
| Potential outcomes and experiments | [2](#course-evidence-ch2), [18](#course-evidence-ch18) | [Hernán and Robins, Causal Inference: What If](https://miguelhernan.org/whatifbook) |
| Graphs, the do-operator, identification | [3](#course-evidence-ch3), [4](#course-evidence-ch4) | [Pearl, Glymour and Jewell, Causal Inference in Statistics: A Primer](https://bayes.cs.ucla.edu/PRIMER/) |
| Difference-in-differences, synthetic controls, regression discontinuity | [19](#course-evidence-ch19)–[21](#course-evidence-ch21) | [Cunningham, Causal Inference: The Mixtape](https://mixtape.scunning.com/) |
| Homogenisation and reference periods | [9](#course-evidence-ch9), [10](#course-evidence-ch10) | [Venema et al., Benchmarking homogenization algorithms (Climate of the Past, 2012)](https://doi.org/10.5194/cp-8-89-2012) |
| Palaeoclimate proxies and dating | [11](#course-evidence-ch11) | [IPCC AR6 WG1, chapter 2](https://www.ipcc.ch/report/ar6/wg1/chapter/chapter-2/) |
| Event attribution | [14](#course-evidence-ch14)–[17](#course-evidence-ch17) | [Philip et al., A protocol for probabilistic extreme event attribution (2020)](https://doi.org/10.5194/ascmo-6-177-2020) |
| Conditional attribution | [17](#course-evidence-ch17) | [Shepherd et al., Storylines (Climatic Change, 2018)](https://doi.org/10.1007/s10584-018-2317-9) |
| Multiple comparisons and forking paths | [24](#course-evidence-ch24) | [Gelman and Loken, The garden of forking paths (2013)](http://www.stat.columbia.edu/~gelman/research/unpublished/p_hacking.pdf) |
| Sensitivity analysis | [25](#course-evidence-ch25) | [Saltelli et al., Global Sensitivity Analysis: The Primer](https://onlinelibrary.wiley.com/doi/book/10.1002/9780470725184) |
:::

(course-evidence-code-conventions)=
## Code conventions

Each card's sketch is its build step on the running example: a paragraph defining every symbol, a shapes header, then above each line the equation it computes in Unicode with its units in brackets and the shape it produces. The panel `panel` has one row per site and month, with columns `site`, `month`, `notified` (0 or 1), `post` (0 or 1), `rate` in kg h⁻¹ and `detected` (0 or 1). Helpers the sketches name (`load_panel`, `load_panel_from`, `gaussian_plume`, `estimate_effect`, `log_marginal_over_rate`, `log_marginal_artefact`) are left for the student to write, and arrays named for the data they hold (`sst_max` and `gmst`, annual values for 1982–2022; `retrieved_enhancement`; `git_commit`) are assumed loaded. Every value is illustrative. Nothing has been run. `[–]` marks a dimensionless quantity.

```{code-block} python
:caption: The imports every sketch assumes.
import hashlib
import itertools
import json
from pathlib import Path

import numpy as np
import numpyro
import numpyro.distributions as dist
import pandas as pd
import statsmodels.api as sm
import statsmodels.formula.api as smf
import xarray as xr
from scipy import optimize, stats
```

(course-evidence-part-1)=
## Part I · What a cause is

Two languages for causes (potential outcomes and graphs), the trap they exist to avoid, and the test of whether a question can be answered from the data at all.

**TL;DR.** A correlation can point the wrong way, so a causal claim needs a counterfactual: what each site would have done untreated. Potential outcomes name it, a causal graph says which variables must be held fixed to estimate it, and identification says whether the data can estimate it at all.

**ELI5.** Umbrellas and wet streets go together, but umbrellas do not make it rain. To find what causes what, you have to imagine changing one thing and keeping everything else the same.

(course-evidence-ch0)=
### 0 · Question first

**Core** · the three attribution questions, and the decision each one feeds · stages 6 · Claim

{span .gs-co-meta}`route both`

Before choosing a method, say which cause question you are asking and who will act on the answer. Source attribution feeds a notification, event attribution feeds adaptation and loss-and-damage debates, and intervention evaluation feeds the decision to keep, scale or stop a programme. Each has its own estimand: the quantity that would answer it if you could observe everything.

:::{tip} In plain words
Write down exactly what you want to know before you start looking. "Did it work?" is not exact enough; "how much did persistence fall at notified sites, compared with what it would have been?" is.
:::

Builds on
: nothing: start here

Concepts
: the estimand, the estimator and the estimate; the unit, the treatment, the outcome and the population; source, event and intervention attribution; the decision each feeds; the question written before the data are opened.

Trade-offs
: A narrow estimand (the effect at notified sites) is answerable and says little about un-notified ones; a broad one (the effect of notifying every site) is what policy wants and needs stronger assumptions.

Geoscience
: The notification question's estimand is the average effect on the treated: the fall in persistence at notified sites relative to what those same sites would have done un-notified, over the year after notification.

ML
: A learned model's test score answers a predictive question, never a causal one; writing the estimand first stops a good fit from being read as an effect.

:::{dropdown} Toolbox, GeoStack, maths, the other courses and scales
Toolbox
: Pen and paper; a one-page estimand specification.

In GeoStack
: The campaigns' attribute phase names the questions; this chapter writes them as estimands.

Maths for Earth Scientists
: [8 · Measurement and Error](#course-maths-m8)

Mathematical modelling
: [0 · Question first](#course-modelling-ch0)

Scientific ML
: [20 · Decisions](#course-scientific-ml-ch20)

Across scales
: A plume (which source), an event (one summer), a programme (a basin over years).
:::

:::{caution} Pitfall
"Did it work?" with no unit, no outcome, no comparison and no time window: every later answer can then be made to fit.
:::

::::{exercise} Build
:label: course-evidence-build-0
:nonumber:
Write the three running-example questions as estimands: unit, treatment, outcome, comparison, window, and the decision each one feeds.
::::

::::{solution} course-evidence-build-0
:class: dropdown
Each row is one cause question. The estimand is written in potential-outcome notation: Y(1) and Y(0) are a unit's outcomes with and without the treatment, p₁ and p₀ an event's probability with and without the forcing.

```python
# Shapes: three questions; one estimand each

estimands = pd.DataFrame(
    {
        "question": ["which source?", "did warming make it likelier?", "did notification cut emissions?"],
        "unit": ["one plume", "one summer, one region", "one site"],
        # the quantity that would answer it with every world observed
        "estimand": ["P(source = k | scene)", "PR = p₁ / p₀", "ATT = 𝔼[Y(1) − Y(0) | notified]"],
        "outcome": ["the scene", "SST above the 2022 peak", "persistence p [–]"],
        "window": ["one overpass", "summers 1982–2022", "12 months after notice"],
        "decision": ["notify an operator", "adaptation, loss and damage", "keep or scale the programme"],
    }
)
# → (3, 6) table
```
::::

(course-evidence-ch1)=
### 1 · Correlation, confounding and Simpson's paradox

**Core** · why the pooled trend can point the wrong way · stages 5 · Compare

{span .gs-co-meta}`route permian`

Notified sites may look quieter simply because notifications went to large operators, who also had the money to fix leaks anyway. A variable that drives both treatment and outcome is a confounder; pooling over it can reverse the sign of an effect (Simpson's paradox). Conditioning on the wrong variable, a mediator or a collider, does as much harm as missing a confounder.

:::{tip} In plain words
If big companies both get more notices and fix more leaks, notices will look effective even if they do nothing. You have to compare like with like.
:::

Builds on
: [0 · Question first](#course-evidence-ch0)

Concepts
: association against causation; confounders, mediators and colliders; Simpson's paradox; stratification; why adding every available variable is not safe.

Trade-offs
: Stratifying on more variables removes more confounding and leaves fewer comparable sites in each stratum.

Geoscience
: Operator size confounds the notification effect; wind speed is a mediator of detection, not of emissions; "detected at least once" is a collider when both emissions and overpass count cause it.

ML
: A classifier trained on confounded data learns the confounder: a detector that keys on large well pads, not on plumes.

:::{dropdown} Toolbox, GeoStack, maths, the other courses and scales
Toolbox
: pandas groupby; a 2 × 2 table per stratum.

In GeoStack
: No home yet: the stack's tables carry the columns, not the causal roles of them.

Maths for Earth Scientists
: [8 · Measurement and Error](#course-maths-m8); [15 · Randomness, Hazard and Space](#course-maths-m15)

Scientific ML
: [16 · Data, labels and validation without leakage](#course-scientific-ml-ch16)

Across scales
: Sites within an operator, operators within a basin, basins within a country: confounding can change sign at each.
:::

:::{caution} Pitfall
Controlling for whether a site was ever detected: it is caused by both emissions and the treatment, so it opens a path that was closed.
:::

::::{exercise} Build
:label: course-evidence-build-1
:nonumber:
Simulate sites where large operators are both more often notified and more likely to repair, with no effect of notification at all; show the pooled difference is negative and the within-size differences are zero.
::::

::::{solution} course-evidence-build-1
:class: dropdown
S sites; size is 1 for a large operator; notified is 1 if the site was notified; Δr is the change in emission rate after the notification window. Notification has no effect in this simulation.

```python
# Shapes: S = 2000 sites

rng = np.random.default_rng(0)
size = rng.binomial(1, 0.4, 2000)
# → (S,)

# P(notified | size) is higher for large operators   [–]
notified = rng.binomial(1, np.where(size == 1, 0.7, 0.2))
# → (S,)

# Δr = −30 size + ε, with no notification term   [kg h⁻¹]
change = -30.0 * size + rng.normal(0.0, 20.0, 2000)
# → (S,)

sites = pd.DataFrame({"size": size, "notified": notified, "change": change})

# pooled: 𝔼[Δr | notified] − 𝔼[Δr | not]   [kg h⁻¹]
pooled = sites.groupby("notified")["change"].mean().diff().iloc[-1]
# → (), about −15: notification looks effective

# within each size: the same difference, stratified   [kg h⁻¹]
within = sites.groupby(["size", "notified"])["change"].mean().unstack().diff(axis=1).iloc[:, -1]
# → (2,), about 0 in each stratum
```
::::

(course-evidence-ch2)=
### 2 · Potential outcomes

**Core** · counterfactuals, treatment effects, the fundamental problem · stages 3 · Notify, 5 · Compare

{span .gs-co-meta}`route both`

Each site has two potential outcomes: its emissions if notified, $Y_i(1)$, and if not, $Y_i(0)$. The effect is their difference, and only one is ever observed: the fundamental problem of causal inference. Averages of effects can still be estimated, but only by assuming something about the outcome nobody saw.

:::{tip} In plain words
Every site has two futures, one where it was told about its leak and one where it was not. We only ever see one. Causal inference is the art of guessing the other one fairly.
:::

Builds on
: [0 · Question first](#course-evidence-ch0)

Concepts
: potential outcomes $Y_i(1)$, $Y_i(0)$; the individual effect; the average effect (ATE) and the average effect on the treated (ATT); consistency, no interference (SUTVA); the naive difference as ATT plus selection bias.

Trade-offs
: The ATT needs a model only of the untreated outcome of treated units; the ATE needs both, and so stronger assumptions.

Geoscience
: Interference is real in the Permian: notifying one operator can change what a neighbouring operator does, which breaks SUTVA and changes what the control sites measure.

ML
: Counterfactual prediction is out-of-distribution prediction: the model must predict a treated site's untreated outcome, which it has never seen.

:::{dropdown} Toolbox, GeoStack, maths, the other courses and scales
Toolbox
: pandas; the potential-outcome table written out.

In GeoStack
: No home yet.

Maths for Earth Scientists
: [8 · Measurement and Error](#course-maths-m8)

Scientific ML
: [1 · Probability as a modelling language](#course-scientific-ml-ch1)

Mathematical modelling
: [11 · Twins](#course-modelling-ch11)

Across scales
: A site, an operator, a basin: the unit decides what interference means.
:::

:::{caution} Pitfall
Reading the naive difference in means as the effect: it is the effect plus the difference the two groups would have had anyway.
:::

::::{exercise} Build
:label: course-evidence-build-2
:nonumber:
Write the potential-outcome table for a simulated panel where both outcomes are known, and show that the naive difference equals the ATT plus the selection bias.
::::

::::{solution} course-evidence-build-2
:class: dropdown
In a simulation both potential outcomes exist: y0 and y1 are each site's persistence without and with notification; d is the treatment actually received.

```python
# Shapes: S = 2000 sites

rng = np.random.default_rng(1)
# Y(0): persistence without notification   [–]
y0 = rng.beta(2.0, 5.0, 2000)
# Y(1) = Y(0) − 0.08: a true effect of −0.08   [–]
y1 = np.clip(y0 - 0.08, 0.0, 1.0)
# notices go to the most persistent sites
d = (y0 + rng.normal(0.0, 0.1, 2000) > 0.4).astype(int)
# → (S,) each

# Yᵢ = dᵢ Yᵢ(1) + (1 − dᵢ) Yᵢ(0): the one outcome observed   [–]
y = np.where(d == 1, y1, y0)

# naive = 𝔼[Y | d = 1] − 𝔼[Y | d = 0]   [–]
naive = y[d == 1].mean() - y[d == 0].mean()
# ATT = 𝔼[Y(1) − Y(0) | d = 1]   [–]
att = (y1 - y0)[d == 1].mean()
# bias = 𝔼[Y(0) | d = 1] − 𝔼[Y(0) | d = 0]   [–]
selection = y0[d == 1].mean() - y0[d == 0].mean()
# naive = ATT + bias, to rounding
# → (), (), ()
```
::::

(course-evidence-ch3)=
### 3 · Causal graphs and the do-operator

**Core** · which variable listens to which; intervening against conditioning · stages 5 · Compare

{span .gs-co-meta}`route both`

A causal graph draws an arrow from each variable to those that listen to it. Intervening, $\mathrm{do}(X = x)$, cuts every arrow into $X$; conditioning on $X = x$ does not. The difference between $P(Y \mid X = x)$ and $P(Y \mid \mathrm{do}(X = x))$ is confounding, and the graph says which paths carry it.

:::{tip} In plain words
Draw who influences whom. Then "what if we notified this site?" means rubbing out everything that decided whether it would be notified, and seeing what changes downstream.
:::

Builds on
: [1 · Correlation, confounding and Simpson's paradox](#course-evidence-ch1); [2 · Potential outcomes](#course-evidence-ch2)

Concepts
: directed acyclic graphs; structural causal models; paths, forks, chains and colliders; d-separation; $\mathrm{do}(\cdot)$ against conditioning; Pearl's three rungs.

Trade-offs
: A graph makes every assumption visible and checkable; it also has to be drawn, and an arrow left out is an assumption as strong as one put in.

Geoscience
: For the notifications: operator size → notification, operator size → repair, wind → detection, detection → notification, notification → repair → persistence. Wind confounds nothing about emissions but decides who is seen.

ML
: A structural causal model is a generative model whose mechanisms can be swapped one at a time; a learned simulator becomes causal only if its parts are.

:::{dropdown} Toolbox, GeoStack, maths, the other courses and scales
Toolbox
: DoWhy or a hand-written simulator; graphviz for the graph.

In GeoStack
: plumax's forward model is a structural equation already ([chapter 5](#course-evidence-ch5)); nothing in the stack writes the graph.

Maths for Earth Scientists
: [12 · Networks, Grids and Meshes](#course-maths-m12)

Mathematical modelling
: [1 · The modelling cycle](#course-modelling-ch1)

Scientific ML
: [1 · Probability as a modelling language](#course-scientific-ml-ch1)

Across scales
: The same graph holds per site; aggregation over sites can hide arrows.
:::

:::{caution} Pitfall
Drawing the graph after estimating the effect, adding arrows until the estimate looks right.
:::

::::{exercise} Build
:label: course-evidence-build-3
:nonumber:
Write the notification graph as a simulator, then compare 𝔼[persistence | notified] with 𝔼[persistence | do(notified)] by running the simulator with the notification arrow cut.
::::

::::{solution} course-evidence-build-3
:class: dropdown
A structural causal model: each line is one mechanism. size is the operator's size, n the notification, r the repair and p the persistence; do(n = v) replaces the notification mechanism with a constant.

```python
# Shapes: S = 5000 sites per run

def scm(rng, do_notified=None):
    size = rng.binomial(1, 0.4, 5000)
    # n := f(size, ε) unless intervened on
    if do_notified is None:
        notified = rng.binomial(1, np.where(size == 1, 0.7, 0.2))
    else:
        notified = np.full(5000, do_notified)
    # r := f(size, n, ε): P(repair) = 0.2 + 0.3 size + 0.1 n   [–]
    repair = rng.binomial(1, 0.2 + 0.3 * size + 0.1 * notified)
    # p := f(r, ε): persistence falls by 0.15 after a repair   [–]
    persistence = np.clip(0.35 - 0.15 * repair + rng.normal(0, 0.05, 5000), 0, 1)
    return notified, persistence

rng = np.random.default_rng(2)
n_obs, p_obs = scm(rng)

# seeing: 𝔼[p | n = 1] − 𝔼[p | n = 0]   [–]
seeing = p_obs[n_obs == 1].mean() - p_obs[n_obs == 0].mean()

# doing: 𝔼[p | do(n = 1)] − 𝔼[p | do(n = 0)]   [–]
doing = scm(rng, 1)[1].mean() - scm(rng, 0)[1].mean()
# → (), (): seeing ≈ −0.03, doing ≈ −0.015
```
::::

(course-evidence-ch4)=
### 4 · Identification

**Core** · back-door, front-door, instruments: when the data can answer at all · stages 5 · Compare

{span .gs-co-meta}`route permian`

A causal effect is identified when it can be written as a function of the observed distribution. The back-door criterion says which set of variables to adjust for; the front-door criterion works through a mediator when the confounder is unseen; an instrument moves the treatment without touching the outcome by any other path. If none applies, no amount of data answers the question.

:::{tip} In plain words
Some questions can be answered from the data you have, if you adjust for the right things. Some cannot, however much data you collect. Identification tells you which before you start.
:::

Builds on
: [3 · Causal graphs and the do-operator](#course-evidence-ch3)

Concepts
: the adjustment formula $P(y \mid \mathrm{do}(x)) = \sum_z P(y \mid x, z) P(z)$; back-door and front-door criteria; instrumental variables and their assumptions; positivity; identification before estimation.

Trade-offs
: Adjusting for a sufficient set is efficient when the set is measured; an instrument survives unmeasured confounding and pays for it in variance.

Geoscience
: Operator size satisfies the back-door criterion for the notification graph; overpass timing, which decides whether a plume is seen in a given month, is a candidate instrument for the notification itself.

ML
: Positivity fails whenever a feature combination never receives the treatment; a model will still predict there, by extrapolation nobody checked.

:::{dropdown} Toolbox, GeoStack, maths, the other courses and scales
Toolbox
: DoWhy's identification step; pandas for the adjustment formula.

In GeoStack
: No home yet.

Maths for Earth Scientists
: [12 · Networks, Grids and Meshes](#course-maths-m12); [15 · Randomness, Hazard and Space](#course-maths-m15)

Mathematical modelling
: [10 · Identifiability and sensitivity](#course-modelling-ch10)

Scientific ML
: [16 · Data, labels and validation without leakage](#course-scientific-ml-ch16)

Across scales
: An adjustment set that works for sites may not for basins, where new confounders (state regulation) appear.
:::

:::{caution} Pitfall
Positivity violations: no small operator was notified in the first year, so their effect is not identified, only extrapolated.
:::

::::{exercise} Build
:label: course-evidence-build-4
:nonumber:
Adjust for operator size by the back-door formula in the chapter 3 simulator and recover the interventional effect from observational data alone.
::::

::::{solution} course-evidence-build-4
:class: dropdown
z is the adjustment variable (operator size); the back-door formula averages the within-z contrasts over P(z).

```python
# Shapes: S = 5000 sites; Z = 2 strata

rng = np.random.default_rng(3)
size = rng.binomial(1, 0.4, 5000)
notified = rng.binomial(1, np.where(size == 1, 0.7, 0.2))
repair = rng.binomial(1, 0.2 + 0.3 * size + 0.1 * notified)
persistence = 0.35 - 0.15 * repair + rng.normal(0, 0.05, 5000)
obs = pd.DataFrame({"z": size, "x": notified, "y": persistence})

# 𝔼[y | x, z]   [–]
cell = obs.groupby(["z", "x"])["y"].mean().unstack()
# → (Z, 2)

# P(z)   [–]
p_z = obs["z"].value_counts(normalize=True).sort_index()
# → (Z,)

# 𝔼[y | do(x)] = ∑_z 𝔼[y | x, z] P(z)   [–]
do_y = cell.mul(p_z, axis=0).sum()
effect = do_y[1] - do_y[0]
# → (), about −0.015, the interventional effect
```
::::

(course-evidence-part-2)=
## Part II · Source attribution

The forward model read as a causal model: a source causes a plume, the wind carries it, the sensor sees it. Attribution inverts that chain over a set of candidate sources, and has to rule out the things that only look like plumes.

**TL;DR.** A plume model is a causal model: source rate, wind and terrain cause the column the satellite sees. Attributing a plume means comparing the scene with what each candidate facility would have produced, as a posterior over sources, and keeping a place in that posterior for confusers: neighbours, wind error and surface artefacts.

**ELI5.** If you smell smoke, you look at every chimney and ask which one, with today's wind, would put smoke where you are standing. Sometimes the answer is "none of them: it's a barbecue."

(course-evidence-ch5)=
### 5 · Forward models as causal models

**Core** · the plume as a structural equation: source → wind → column → radiance · stages 1 · Detect, 2 · Attribute

{span .gs-co-meta}`route permian`

A Gaussian plume or a large-eddy simulation is a structural causal model: each equation says how one quantity responds to its causes, and each can be intervened on. Setting the source rate to zero is $\mathrm{do}(Q = 0)$; changing the wind is another intervention. This is what makes source attribution a causal question rather than a pattern match.

:::{tip} In plain words
The plume model already says what causes what: the leak makes the gas, the wind moves it, the sun and the sensor see it. Switching a leak off in the model is exactly the "what if" we need.
:::

Builds on
: [3 · Causal graphs and the do-operator](#course-evidence-ch3)

Concepts
: forward models as structural equations; interventions on parameters; the observation operator as the last mechanism; modularity (changing one mechanism leaves the others alone); where models fail to be causal (tuned closures).

Trade-offs
: A Gaussian plume is cheap and causal in only a few variables; an LES resolves turbulence and is too slow to run once per candidate source.

Geoscience
: A Permian scene with three facilities within 2 km; each candidate's plume is the forward model with only that source switched on.

ML
: An emulator is causal only for the interventions it was trained on: one trained at fixed wind cannot answer a question about the wind.

:::{dropdown} Toolbox, GeoStack, maths, the other courses and scales
Toolbox
: plumax for the plume, radtrax for the radiance; JAX for intervening on any input.

In GeoStack
: plumax's Gaussian and LES plumes and radtrax's radiance model are the mechanisms.

Maths for Earth Scientists
: [7 · Accumulation and Subsurface](#course-maths-m7); [14 · Heat and Diffusion](#course-maths-m14)

Physics for Earth scientists
: [3 · The conservation template](#course-physics-ch3)

Operators
: [7 · Solution operators and propagators](#course-operators-ch7)

Mathematical modelling
: [4 · Start simple](#course-modelling-ch4)

Across scales
: A plume is causal at the facility scale; at the basin scale the sources overlap and the mechanisms add.
:::

:::{caution} Pitfall
Intervening on a variable the model only fitted, such as a stability class chosen to match the scene: it was never a mechanism.
:::

::::{exercise} Build
:label: course-evidence-build-5
:nonumber:
Write the scene as a function of the candidate sources' rates and the wind, and produce the counterfactual scenes with each source switched off in turn.
::::

::::{solution} course-evidence-build-5
:class: dropdown
K candidate sources at positions xₖ with rates Qₖ; u is the wind; gaussian_plume returns the column enhancement ΔX on the scene grid. Switching source k off is do(Qₖ = 0).

```python
# Shapes: K = 3 sources; H × W = 128 × 128 pixels

positions = np.array([[400.0, 300.0], [900.0, 1500.0], [1600.0, 800.0]])
rates = np.array([150.0, 0.0, 60.0])
wind = np.array([4.0, 1.5])
# → (K, 2) [m], (K,) [kg h⁻¹], (2,) [m s⁻¹]

def scene(rates, wind):
    # ΔX = ∑ₖ plume(xₖ, Qₖ, u)   [ppb]
    return sum(gaussian_plume(x, q, wind) for x, q in zip(positions, rates))
# → (H, W)

factual = scene(rates, wind)
# do(Qₖ = 0), one source at a time   [ppb]
counterfactual = np.stack([scene(np.where(np.arange(3) == k, 0.0, rates), wind) for k in range(3)])
# → (K, H, W)

# the part of the scene each source causes   [ppb]
contribution = factual[None] - counterfactual
# → (K, H, W)
```
::::

(course-evidence-ch6)=
### 6 · Which source, and how sure

**Core** · a posterior over candidate sources · stages 2 · Attribute

{span .gs-co-meta}`route permian`

With several facilities nearby, attribution is model selection: one hypothesis per candidate source, each with its own unknown rate. The marginal likelihood of each, integrated over the rate, gives a posterior over sources; the plume belongs to a facility with a probability, not by fiat.

:::{tip} In plain words
Try each chimney in turn, let the model find the best smoke rate for it, and ask how well it explains what you see. The answer is a set of odds, not a single name.
:::

Builds on
: [5 · Forward models as causal models](#course-evidence-ch5)

Concepts
: hypotheses as candidate sources; the marginal likelihood $p(\vect{y} \mid k) = \int p(\vect{y} \mid Q, k) p(Q) dQ$; the posterior $P(k \mid \vect{y})$; Occam's razor in the evidence; a "none of these" hypothesis.

Trade-offs
: A grid over the rate is exact in one dimension and grows badly with more; Laplace or nested sampling scale and approximate.

Geoscience
: A plume midway between a compressor station and a well pad gets a posterior of 0.6 and 0.4: a notification should say so, and go to both.

ML
: A classifier that names the nearest facility is a posterior with a flat likelihood; calibrating it means checking that 0.6 is right 60 % of the time.

:::{dropdown} Toolbox, GeoStack, maths, the other courses and scales
Toolbox
: NumPyro or a grid in NumPy; plumax's inversion for each candidate.

In GeoStack
: plumax inverts one source at a time; the posterior over candidates is left to the user.

Maths for Earth Scientists
: [8 · Measurement and Error](#course-maths-m8); [15 · Randomness, Hazard and Space](#course-maths-m15)

Scientific ML
: [11 · Inference: exact and approximate](#course-scientific-ml-ch11)

Mathematical modelling
: [9 · The outer loop and the hypothesis ladder](#course-modelling-ch9)

Across scales
: Two candidates by hand; a basin's thousands of facilities need a spatial prior to keep the candidates few.
:::

:::{caution} Pitfall
Leaving out the hypothesis that the true source is not in the list: the posterior then has to pick one of the wrong ones.
:::

::::{exercise} Build
:label: course-evidence-build-6
:nonumber:
For three candidate facilities, compute the marginal likelihood of the scene for each by integrating over the rate on a grid, and normalise to a posterior over sources.
::::

::::{solution} course-evidence-build-6
:class: dropdown
y is the observed enhancement; σ the retrieval noise; each candidate k has a unit-rate plume template gₖ, so the scene is Q gₖ. The prior on Q is log-uniform over the grid.

```python
# Shapes: K = 3 candidates; N pixels; G = 400 rates on the grid

observed = retrieved_enhancement.ravel()
templates = np.stack([gaussian_plume(x, 1.0, wind).ravel() for x in positions])
# → (N,) [ppb], (K, N) [ppb per kg h⁻¹]

rate_grid = np.geomspace(10.0, 5000.0, 400)
log_prior = -np.log(rate_grid) - np.log(np.log(5000.0 / 10.0))
# → (G,) [kg h⁻¹], (G,)

# log p(y | Q, k) = −‖y − Q gₖ‖² / 2σ²   [–]
residual = observed[None, None] - rate_grid[None, :, None] * templates[:, None]
log_lik = -0.5 * (residual**2).sum(-1) / 15.0**2
# → (K, G)

# log p(y | k) = log ∫ p(y | Q, k) p(Q) dQ   [–]
log_evidence = np.log(np.trapezoid(np.exp(log_lik + log_prior - log_lik.max()), rate_grid, axis=1))
# P(k | y) ∝ p(y | k) P(k), with equal P(k)   [–]
posterior = np.exp(log_evidence - log_evidence.max())
posterior /= posterior.sum()
# → (K,)
```
::::

(course-evidence-ch7)=
### 7 · Confusers

**Core** · neighbours, wind error and surface artefacts that mimic a plume · stages 1 · Detect, 2 · Attribute

{span .gs-co-meta}`route permian`

A bright roof, a shadow, a dark field after rain or a second plume upwind can all produce an enhancement shaped like a plume. Wind error moves a real plume off its source. Each confuser is an alternative causal explanation, and belongs in the posterior as a hypothesis with its own forward model.

:::{tip} In plain words
Lots of things look like a methane plume from space and are not. Each of them is a suspect that has to be ruled out, not ignored.
:::

Builds on
: [6 · Which source, and how sure](#course-evidence-ch6)

Concepts
: alternative explanations as hypotheses; surface-albedo artefacts; neighbouring and upwind sources; wind-direction error as a nuisance; the false-alarm hypothesis; calibrated posteriors.

Trade-offs
: Every confuser added makes the attribution more honest and the posterior less peaked; leaving them out gives confident wrong answers.

Geoscience
: A wind forecast 12° off the truth points the plume axis at the wrong well pad 1 km downwind; marginalising over the wind direction spreads the posterior over both.

ML
: A detector trained without hard negatives (roofs, shadows, water) learns that every bright linear feature is a plume.

:::{dropdown} Toolbox, GeoStack, maths, the other courses and scales
Toolbox
: NumPyro with the wind direction as a nuisance parameter; a library of artefact templates.

In GeoStack
: The methane campaign's labelling phase collects the confusers; plumax supplies the plume.

Maths for Earth Scientists
: [8 · Measurement and Error](#course-maths-m8)

Physical systems engineering
: [25 · Calibration](#course-physical-engineering-ch25)

Mathematical modelling
: [7 · Compare: random or systematic?](#course-modelling-ch7)

Geo-apps and serving
: [12 · Labelling and validation](#course-geo-apps-ch12)

Across scales
: Per scene; across a basin the confusers' base rates set how much a single detection is worth.
:::

:::{caution} Pitfall
Attributing on the forecast wind with no wind error: the posterior is sharp and points at the wrong facility.
:::

::::{exercise} Build
:label: course-evidence-build-7
:nonumber:
Add an artefact hypothesis and a wind-direction nuisance to the chapter 6 posterior, and show how the posterior over sources changes when the wind is uncertain by ±15°.
::::

::::{solution} course-evidence-build-7
:class: dropdown
θ is the wind direction, marginalised on a grid with a prior centred on the forecast; the artefact hypothesis has a template a fitted to the scene's surface reflectance with its own amplitude.

```python
# Shapes: K = 3 sources + 1 artefact; A = 31 wind directions; G = 400 rates

wind_dirs = np.deg2rad(forecast_deg + np.linspace(-15.0, 15.0, 31))
log_p_dir = stats.norm(np.deg2rad(forecast_deg), np.deg2rad(8.0)).logpdf(wind_dirs)
# → (A,) [rad]

def log_evidence_source(k):
    # log p(y | k) = log ∑_θ p(θ) ∫ p(y | Q, θ, k) p(Q) dQ   [–]
    per_dir = np.array([log_marginal_over_rate(k, theta) for theta in wind_dirs])
    return np.logaddexp.reduce(per_dir + log_p_dir - np.logaddexp.reduce(log_p_dir))
# → ()

# the artefact: y = c a + ε with a the surface-reflectance template   [–]
log_ev = np.array([log_evidence_source(k) for k in range(3)] + [log_marginal_artefact(observed)])
posterior = np.exp(log_ev - log_ev.max())
posterior /= posterior.sum()
# → (K + 1,)
```
::::

(course-evidence-ch8)=
### 8 · From facility to accountable party

*Elective* · linking assets to operators and owners · stages 2 · Attribute, 3 · Notify

{span .gs-co-meta}`route permian`

A notification goes to an operator, not to a pixel. Facility registers, permits and ownership records link assets to operators, and they are incomplete, out of date and sometimes wrong. The posterior over facilities becomes a posterior over operators only through an uncertain join.

:::{tip} In plain words
Knowing which well pad leaked is not the same as knowing whose it is. Ownership records are messy, and that uncertainty has to travel with the answer.
:::

Builds on
: [6 · Which source, and how sure](#course-evidence-ch6)

Concepts
: asset registers; operator and owner; record linkage with uncertainty; propagating a posterior through a join; changes of ownership over time.

Trade-offs
: A deterministic join is simple and confidently wrong about sold or orphaned assets; a probabilistic one is honest and harder to act on.

Geoscience
: Permian well pads change hands; an asset sold in March belongs to a different operator for an April detection.

ML
: Entity resolution between registers is a learned matching problem with its own error rates.

:::{dropdown} Toolbox, GeoStack, maths, the other courses and scales
Toolbox
: pandas merges with match probabilities; a valid-time ownership table.

In GeoStack
: The geoapps methane schema holds facilities and operators; ownership history is not yet in it.

Maths for Earth Scientists
: [8 · Measurement and Error](#course-maths-m8)

Databases
: [10 · Networks: rivers, pipelines and ownership](#course-databases-ch10); [18 · Versioning, time travel and lineage](#course-databases-ch18)

Geo-apps and serving
: [14 · Attribution](#course-geo-apps-ch14)

Across scales
: Facility, operator, parent company, country: each level of accountability is another join.
:::

:::{caution} Pitfall
Joining on the current owner for a past detection.
:::

::::{exercise} Build
:label: course-evidence-build-8
:nonumber:
Propagate the chapter 6 posterior over facilities through an ownership table with match probabilities and valid-time ranges to a posterior over operators.
::::

::::{solution} course-evidence-build-8
:class: dropdown
P(k | y) is the posterior over facilities; ownership gives P(operator | facility, t) from records valid at the detection time t. Where a facility has no valid record, or its match probabilities sum to less than one, the missing probability stays on an explicit unknown operator rather than being spread over the known ones.

```python
# Shapes: K facilities; O operators; M ownership rows

facility_post = pd.Series(posterior[:3], index=["pad_a", "pad_b", "station_c"])
ownership = pd.read_parquet("ownership.parquet")
# → (K,) [–]; (M, facility, operator, valid_from, valid_to, match_prob)

# the records valid at the detection time
valid = ownership[(ownership.valid_from <= t) & (t < ownership.valid_to)]
# → (≤ M, ...)

# P(o | y) = ∑ₖ P(o | k) P(k | y)   [–]
joint = valid.assign(p=valid.facility.map(facility_post) * valid.match_prob)
operator_post = joint.groupby("operator")["p"].sum()
# P(unknown | y) = 1 − ∑ₒ P(o | y): no valid record, or an unmatched share   [–]
operator_post["unknown"] = 1.0 - operator_post.sum()
# → (O + 1,): sums to one with the unknown kept
```
::::

(course-evidence-part-3)=
## Part III · Historical inference

Geoscience is a historical science: every anomaly needs a baseline and every attribution a past world to compare with. This part is about getting the past right, and about which choices made on the way the answer depends on.

**TL;DR.** To say something changed you need to know what it was before, from records that were never made for the purpose. Reference periods, seams in instrumental records, proxies and their clocks, and reanalyses each give a past with its own choices built in; each choice is handed to chapter 25. And some systems remember: the present depends on the path, not only on today's conditions.

**ELI5.** To say it is hotter today, you need to know how hot it used to be. But the old thermometer was moved, the new one reads differently, and before thermometers you only have tree rings. Each of those has to be read carefully.

(course-evidence-ch9)=
### 9 · Baselines and reference periods

**Core** · climatologies and anomalies, and how the period changes the answer · stages 4 · Baseline

{span .gs-co-meta}`route both`

An anomaly is a difference from a baseline, and the baseline is a choice: which years, which season, which smoothing. Shift the reference period and the same summer becomes more or less extreme, the same site more or less changed. The period is a knob handed to chapter 25.

:::{tip} In plain words
"Hotter than normal" depends on which years you call normal. Pick them before you look at the answer, and say what happens if you pick others.
:::

Builds on
: [0 · Question first](#course-evidence-ch0)

Concepts
: climatology; anomaly; reference periods (1981–2010, 1991–2020); seasonal cycles; trends inside the baseline; pre-treatment windows as baselines; a choice made before the outcome is seen.

Trade-offs
: A long baseline averages noise and includes trend; a short recent one is closer to today and noisier.

Geoscience
: Against 1991–2020, the 2022 Mediterranean peak is a few tenths of a degree less anomalous than against 1981–2010, because the later period is already warmer. For the Permian, a site's baseline persistence from one pre-notice year is noisier than from two.

ML
: Normalising inputs by a climatology computed on the test years leaks the future into the features.

:::{dropdown} Toolbox, GeoStack, maths, the other courses and scales
Toolbox
: xarray groupby on day of year; pandas for site baselines.

In GeoStack
: xrtoolz computes climatologies and anomalies.

Maths for Earth Scientists
: [9 · Cyclicity and Climate](#course-maths-m9)

Algorithms
: [10 · Irregular time: sampling, windows, joins and calendars](#course-algorithms-ch10)

Visualisation and communication
: [6 · Uncertainty on series and budgets](#course-visualisation-ch6)

Across scales
: A pixel's climatology, a basin's, the globe's: the baseline must be at the scale of the claim.
:::

:::{caution} Pitfall
Choosing the reference period after seeing which one makes the event look most extreme.
:::

::::{exercise} Build
:label: course-evidence-build-9
:nonumber:
Compute the 2022 Mediterranean SST anomaly against two reference periods, and a Permian site's pre-notice persistence from one and two years of overpasses.
::::

::::{solution} course-evidence-build-9
:class: dropdown
sst is daily sea-surface temperature on a time axis; the climatology is its mean by day of year over the reference years; the anomaly is the 2022 value minus it.

```python
# Shapes: T days 1982–2022; D = 366 days of year

sst = xr.open_dataset("med_sst.nc")["sst"].mean(("lat", "lon"))
# → (T,) [°C]

def anomaly(reference):
    ref = sst.sel(time=slice(*reference))
    # c(d) = mean of SST on day d over the reference years   [°C]
    climatology = ref.groupby("time.dayofyear").mean()
    # → (D,)
    # a(t) = SST(t) − c(d(t))   [°C]
    return (sst.groupby("time.dayofyear") - climatology).sel(time="2022")
# → (365,)

peak = {ref: float(anomaly(ref).max()) for ref in [("1981", "2010"), ("1991", "2020")]}
# → two numbers, one per knob setting
```
::::

(course-evidence-ch10)=
### 10 · Records and their seams

**Core** · homogenising across sensor changes, moves and reprocessing · stages 4 · Baseline

{span .gs-co-meta}`route both`

Long records are stitched from instruments that changed: a buoy replaced by a satellite, a sensor reprocessed with a new algorithm, a station moved. Each seam can make a step that looks like a change in the world. Homogenisation detects the steps against a reference that did not change and removes them; the method is a knob handed to chapter 25.

:::{tip} In plain words
If you swap your bathroom scale, your weight seems to jump. Before you believe a jump in a long record, check whether the instrument changed that day.
:::

Builds on
: [9 · Baselines and reference periods](#course-evidence-ch9)

Concepts
: inhomogeneities: steps and drifts; metadata and undocumented breaks; difference series against a neighbour; change-point detection; adjustment; why homogenisation can create trends as well as remove them.

Trade-offs
: Adjusting every detected break removes artefacts and some real change; adjusting none keeps every artefact.

Geoscience
: The satellite methane record crosses sensors and processing versions (GHGSat, Sentinel-2, EMIT; TROPOMI's reprocessing): a step in detections that coincides with a new sensor is not a change in emissions.

ML
: A model trained across a seam learns the seam; versioned inputs and a version feature make it visible.

:::{dropdown} Toolbox, GeoStack, maths, the other courses and scales
Toolbox
: ruptures for change points; NumPy for difference series.

In GeoStack
: No home yet for homogenisation; the algorithms course's change-point chapter is the method.

Maths for Earth Scientists
: [8 · Measurement and Error](#course-maths-m8); [15 · Randomness, Hazard and Space](#course-maths-m15)

Algorithms
: [11 · Sequences: alignment, change points and compression](#course-algorithms-ch11)

Databases
: [18 · Versioning, time travel and lineage](#course-databases-ch18)

Across scales
: One station against its neighbours; a whole product against an independent one.
:::

:::{caution} Pitfall
Homogenising against a neighbour that shares the same seam.
:::

::::{exercise} Build
:label: course-evidence-build-10
:nonumber:
Detect the step in a site's detection-rate series at a known sensor change by a change-point test on the difference from a reference series, and remove it.
::::

::::{solution} course-evidence-build-10
:class: dropdown
x is the candidate series (monthly detection rate at a site), r a reference series that did not change sensor; the difference d = x − r has a step at the seam if the sensor changed.

```python
# Shapes: T = 72 months

difference = candidate - reference
# → (T,) [–]

# the step that best splits d into two means: argmin_τ SSE(d[:τ]) + SSE(d[τ:])   [–]
def sse(segment):
    return ((segment - segment.mean()) ** 2).sum()

costs = np.array([sse(difference[:tau]) + sse(difference[tau:]) for tau in range(6, 66)])
tau = 6 + int(np.argmin(costs))
step = difference[tau:].mean() - difference[:tau].mean()
# → (), ()

# adjusted series: subtract the step after the break   [–]
adjusted = candidate - np.where(np.arange(72) >= tau, step, 0.0)
# → (T,)
```
::::

(course-evidence-ch11)=
### 11 · Proxies and dating

**Core** · ice cores, sediments, tree rings; radiometric dating; the methane and δ¹³C record · stages 4 · Baseline

{span .gs-co-meta}`route both`

Before instruments, the past is read from proxies: air trapped in ice, layers in sediment, rings in trees. Each needs two models, a clock (an age–depth model from layer counting or radioactive decay) and a calibration (how the proxy maps to the quantity). Ice cores give methane itself; its δ¹³C, read through a mixing model, says which sources changed. The calibration is a knob handed to chapter 25.

:::{tip} In plain words
Ice keeps tiny bubbles of old air. Count the yearly layers or use radioactive clocks to date them, measure the methane inside, and the isotopes tell you whether it came from swamps or from fossil gas.
:::

Builds on
: [9 · Baselines and reference periods](#course-evidence-ch9)

Concepts
: proxies and archives; age–depth models; layer counting and radiometric dating; gas-age against ice-age; calibration and its uncertainty; two-source isotope mixing; uncertainty in both time and value.

Trade-offs
: A tight age model with a loose calibration and the reverse give the same total uncertainty and answer different questions.

Geoscience
: Pre-industrial methane was about 700 ppb, today's about 1920 ppb; the δ¹³C of atmospheric methane has fallen since about 2008, which points to more microbial sources, depending on the source signatures assumed.

ML
: A model that reconstructs the past from proxies is trained on the instrumental era, the warmest and most disturbed part of the record.

:::{dropdown} Toolbox, GeoStack, maths, the other courses and scales
Toolbox
: NumPy for Monte Carlo age models; the chemistry course's isotope algebra.

In GeoStack
: No home yet.

Maths for Earth Scientists
: [8 · Measurement and Error](#course-maths-m8); [15 · Randomness, Hazard and Space](#course-maths-m15)

Physics for Earth scientists
: [27 · The nucleus](#course-physics-ch27)

Earth system chemistry and biology
: [25 · Isotopes](#course-chemistry-biology-ch25)

Across scales
: Annual layers, centuries per metre at depth, glacial cycles in a whole core.
:::

:::{caution} Pitfall
Treating the age of each sample as known: a few decades of age error smear a fast change into a slow one.
:::

::::{exercise} Build
:label: course-evidence-build-11
:nonumber:
Propagate an age-model uncertainty and a source-signature uncertainty through a two-source δ¹³C mixing model, and report the fossil fraction with its interval.
::::

::::{solution} course-evidence-build-11
:class: dropdown
δₐ is the atmospheric δ¹³C; δ_f and δ_m are the fossil and microbial source signatures, uncertain; f is the fossil fraction, f = (δₐ − δ_m)/(δ_f − δ_m). Ages are drawn from the age model.

```python
# Shapes: M = 10 000 Monte Carlo draws; L = 40 samples in the core

rng = np.random.default_rng(4)
# ages: counted layers with a 2 % counting error   [yr]
ages = counted_age[None] * (1.0 + rng.normal(0.0, 0.02, (10_000, 1)))
# → (M, L)

# source signatures, uncertain   [‰]
delta_fossil = rng.normal(-44.0, 2.0, (10_000, 1))
delta_microbial = rng.normal(-62.0, 3.0, (10_000, 1))
# → (M, 1) each

# f = (δₐ − δ_m) / (δ_f − δ_m)   [–]
fossil_fraction = (delta_atm[None] - delta_microbial) / (delta_fossil - delta_microbial)
# → (M, L)

summary = np.percentile(fossil_fraction, [5, 50, 95], axis=0)
# → (3, L), plotted against np.median(ages, 0)
```
::::

(course-evidence-ch12)=
### 12 · Reanalysis

*Elective* · the past reconstructed with a model and every observation it can use · stages 1 · Detect, 4 · Baseline

{span .gs-co-meta}`route both`

A reanalysis runs one fixed model and assimilation system over decades of observations, giving a gap-free past. It inherits the model's biases where observations are sparse, and the observing system changes under it. Winds, temperatures and soil moisture from a reanalysis feed every later chapter; the product is a knob handed to chapter 25.

:::{tip} In plain words
A reanalysis is the weather forecast run backwards over the past, corrected by every measurement available. Where there were few measurements, it is mostly the model talking.
:::

Builds on
: [9 · Baselines and reference periods](#course-evidence-ch9); [10 · Records and their seams](#course-evidence-ch10)

Concepts
: reanalysis as fixed-system assimilation; ERA5, MERRA-2; what it constrains and what it invents; changes in the observing system; ensembles of reanalyses as a spread.

Trade-offs
: One reanalysis is consistent and over-confident; several give a spread that is a floor, not a full uncertainty.

Geoscience
: Plume quantification uses reanalysis 10 m wind; ERA5 and MERRA-2 can differ by about 1 m s⁻¹ at a Permian site, which moves every emission rate by tens of per cent.

ML
: Training on a reanalysis teaches the model the reanalysis, model biases included.

:::{dropdown} Toolbox, GeoStack, maths, the other courses and scales
Toolbox
: xarray; ERA5 from the Copernicus Climate Data Store.

In GeoStack
: vardax for the assimilation itself; the ocean-surface campaign's reference phase uses reanalyses as targets.

Maths for Earth Scientists
: [13 · Dynamic Processes](#course-maths-m13)

Numerical methods
: [27 · Variational data assimilation](#course-numerical-methods-ch27); [28 · Sequential data assimilation](#course-numerical-methods-ch28)

Operators
: [14 · Inverse operators and regularisation](#course-operators-ch14)

Across scales
: A reanalysis cell is tens of kilometres; a plume is hundreds of metres, so its wind is an interpolation.
:::

:::{caution} Pitfall
Treating a reanalysis field as an observation in a validation.
:::

::::{exercise} Build
:label: course-evidence-build-12
:nonumber:
Quantify the same plumes with ERA5 and MERRA-2 winds and report the spread in rate that the choice of reanalysis alone produces.
::::

::::{solution} course-evidence-build-12
:class: dropdown
The integrated mass enhancement method gives Q = U_eff · IME / L, so the rate is linear in the effective wind U_eff; IME is the integrated mass enhancement and L the plume length. The calibration U_eff = a U₁₀ + b is illustrative; each instrument fits its own.

```python
# Shapes: P plumes; R = 2 reanalyses

winds = pd.DataFrame({"era5": era5_u10_at_plumes, "merra2": merra2_u10_at_plumes})
# → (P, R) [m s⁻¹]

# U_eff = 0.34 U₁₀ + 0.44   [m s⁻¹]
u_eff = 0.34 * winds + 0.44

# Q = U_eff · IME / L, converted to kg h⁻¹   [kg h⁻¹]
rates = u_eff.mul(ime / length, axis=0) * 3600.0
# → (P, R)

# the spread the reanalysis knob alone produces   [–]
relative_spread = (rates["era5"] - rates["merra2"]).abs() / rates.mean(axis=1)
# → (P,)
```
::::

(course-evidence-ch13)=
### 13 · Path dependence and hysteresis

**Core** · deep-time reservoirs, a century of wells, ecosystems that do not recover the way they fell · stages 4 · Baseline

{span .gs-co-meta}`route both`

Some systems remember. Today's Permian emissions depend on a century of drilling: abandoned and orphaned wells that still leak, infrastructure built for one era running in another. A seagrass meadow killed by heat does not regrow when the water cools. When the present depends on the path, a cross-sectional comparison of today's conditions misses the cause.

:::{tip} In plain words
Two neighbourhoods with the same houses today can have very different pipes under them, because they were built at different times. The past leaves things behind that still matter.
:::

Builds on
: [9 · Baselines and reference periods](#course-evidence-ch9)

Concepts
: path dependence; legacy and stock against flow; hysteresis and bistability; contingency; why history is a cause and not noise; historical explanation against law-like explanation.

Trade-offs
: A model with memory explains more and needs a record long enough to estimate it.

Geoscience
: Two Permian counties with equal production today can differ several-fold in emissions because of the age and number of wells drilled since the 1920s; the Mediterranean's seagrass loss after 2022 persists after the heat ends.

ML
: A model with only current features cannot represent a legacy; the history has to be a feature or a state.

:::{dropdown} Toolbox, GeoStack, maths, the other courses and scales
Toolbox
: pandas for well vintages; the chemistry course's bistable models.

In GeoStack
: No home yet.

Maths for Earth Scientists
: [13 · Dynamic Processes](#course-maths-m13)

Earth system chemistry and biology
: [20 · Population dynamics](#course-chemistry-biology-ch20)

Mathematical modelling
: [3 · Budgets and conservation](#course-modelling-ch3)

Across scales
: Wells (decades), reservoirs (millions of years), ecosystems (years to centuries).
:::

:::{caution} Pitfall
Explaining today's emissions by today's production and calling the residual noise.
:::

::::{exercise} Build
:label: course-evidence-build-13
:nonumber:
Compare two counties with equal current production but different well-vintage histories, and show that a legacy term from abandoned wells explains the gap a production-only model cannot.
::::

::::{solution} course-evidence-build-13
:class: dropdown
wells holds each well's spud and plug years; active wells emit in proportion to production, plugged ones at a small legacy rate that grows with age (illustrative values).

```python
# Shapes: W wells per county; C = 2 counties

def county_emissions(wells, production):
    # active: E = 0.015 × production   [t yr⁻¹]
    active = 0.015 * production
    plugged = wells[wells.plug_year.notna()]
    # legacy: E = ∑ 0.01 (2026 − plug_year)^0.5 per plugged well   [t yr⁻¹]
    legacy = (0.01 * np.sqrt(2026 - plugged.plug_year)).sum()
    return active, legacy
# → (), ()

old = county_emissions(wells_old_county, production=8.0e4)
young = county_emissions(wells_young_county, production=8.0e4)
# same production, different paths
# → (2,), (2,)
```
::::

(course-evidence-part-4)=
## Part IV · Event attribution

The heatwave route. Event attribution compares the world we have with a world without the forcing: as probabilities (how much likelier) or, holding the event's circulation fixed, as intensities (how much worse).

**TL;DR.** Two ways to ask whether warming caused an extreme. The probabilistic way compares how often the event happens in a world with the forcing and one without, through the probability ratio and an extreme-value fit. The conditional way holds the observed weather pattern fixed and asks how much hotter it made the event, splitting the change into dynamics and thermodynamics.

**ELI5.** A loaded die still sometimes rolls a one. You cannot say one roll was caused by the loading, but you can say how much more often sixes come up. Or you can take this exact roll and ask how much higher it would have been without the weights.

(course-evidence-ch14)=
### 14 · Factual and counterfactual worlds

**Core** · ensembles with and without a forcing, and what each must hold fixed · stages 4 · Baseline, 6 · Claim

{span .gs-co-meta}`route heatwave`

The counterfactual world for event attribution is a climate without anthropogenic forcing. It can be simulated (CMIP's hist-nat runs against historical runs), or built statistically by removing the forced trend with a covariate such as smoothed global mean temperature. Either way, the two worlds must hold fixed everything except the forcing, and the model must be good enough at the event to be trusted.

:::{tip} In plain words
Build two planets in a computer: one like ours, one where we never burned fossil fuels. Count how often each gets a heatwave like 2022.
:::

Builds on
: [2 · Potential outcomes](#course-evidence-ch2); [9 · Baselines and reference periods](#course-evidence-ch9)

Concepts
: factual and counterfactual climates; historical and hist-nat ensembles; statistical counterfactuals with a global-temperature covariate; model evaluation for the event; what is held fixed.

Trade-offs
: Model ensembles give a physical counterfactual with model bias; statistical ones use the observed record and assume the shape of the change.

Geoscience
: The Mediterranean SST maximum in the factual and counterfactual worlds: the counterfactual is the observed record shifted by the forced warming, with a smoothed global mean temperature as the covariate.

ML
: A model trained only on the factual world has never seen the counterfactual; using it there is extrapolation.

:::{dropdown} Toolbox, GeoStack, maths, the other courses and scales
Toolbox
: xarray for CMIP6 ensembles; NumPy for the statistical counterfactual.

In GeoStack
: The ocean-surface campaign's attribute phase; no event-attribution tool yet.

Maths for Earth Scientists
: [9 · Cyclicity and Climate](#course-maths-m9); [15 · Randomness, Hazard and Space](#course-maths-m15)

Physics for Earth scientists
: [28 · Earth's energy balance](#course-physics-ch28); [29 · Air–sea coupling](#course-physics-ch29)

Numerical methods
: [29 · Forward UQ and sensitivity](#course-numerical-methods-ch29)

Across scales
: A basin's summer, a region's decade; the smaller the region, the noisier both worlds.
:::

:::{caution} Pitfall
Using a model that cannot produce the event's mechanism (a marine heatwave from a stalled anticyclone) to say how likely the event is.
:::

::::{exercise} Build
:label: course-evidence-build-14
:nonumber:
Build a statistical counterfactual for the Mediterranean annual SST maximum by removing a linear dependence on smoothed global mean temperature, scaled to the pre-industrial level.
::::

::::{solution} course-evidence-build-14
:class: dropdown
x_t is the annual SST maximum, g_t the 4-year smoothed global mean temperature anomaly; the fit x_t = a + b g_t + ε gives the forced part b g_t. The counterfactual subtracts b (g_t − g_pi), with g_pi = −1.2 °C relative to today (illustrative).

```python
# Shapes: T = 41 years, 1982–2022

frame = pd.DataFrame({"sst_max": sst_max, "gmst": gmst_smoothed}, index=years)
# → (T, 2) [°C]

# x_t = a + b g_t + ε   [°C]
fit = smf.ols("sst_max ~ gmst", frame).fit()
slope = fit.params["gmst"]
# → () [°C per °C]

# counterfactual: x_t − b (g_t − g_pi)   [°C]
gmst_preindustrial = frame["gmst"].iloc[-1] - 1.2
counterfactual = frame["sst_max"] - slope * (frame["gmst"] - gmst_preindustrial)
# factual: the same record moved to 2022's warming   [°C]
factual = frame["sst_max"] + slope * (frame["gmst"].iloc[-1] - frame["gmst"])
# → (T,), (T,)
```
::::

(course-evidence-ch15)=
### 15 · Probability ratio and attributable risk

**Core** · PR = p₁/p₀ and FAR = 1 − p₀/p₁, with intervals · stages 6 · Claim

{span .gs-co-meta}`route heatwave`

The probability ratio compares how often an event at least as extreme as the observed one happens in the two worlds; the fraction of attributable risk is the share of its probability due to the forcing. Both are ratios of small probabilities, so their intervals are wide and asymmetric, and an infinite PR (an event impossible without the forcing) is a legitimate answer.

:::{tip} In plain words
If a heatwave like this happened once in a thousand years without warming and once in fifty with it, warming made it twenty times likelier.
:::

Builds on
: [14 · Factual and counterfactual worlds](#course-evidence-ch14)

Concepts
: $PR = p_1 / p_0$; $FAR = 1 - p_0 / p_1$; exceedance probabilities; bootstrap intervals; infinite PR; why the lower bound is the headline.

Trade-offs
: Empirical exceedance counts need no distribution and fail beyond the record; a fitted distribution reaches the tail and imports its shape.

Geoscience
: For the Mediterranean maximum: p₁ from the factual record, p₀ from the counterfactual, each the fraction of years exceeding the 2022 value; with 41 years, p₀ may be zero and the PR unbounded.

ML
: A classifier's odds ratio is the same object; a calibrated probability is what makes it meaningful.

:::{dropdown} Toolbox, GeoStack, maths, the other courses and scales
Toolbox
: NumPy bootstrap; SciPy.

In GeoStack
: No home yet.

Maths for Earth Scientists
: [15 · Randomness, Hazard and Space](#course-maths-m15)

Scientific ML
: [18 · Calibration](#course-scientific-ml-ch18); [19 · Scores and benchmarks](#course-scientific-ml-ch19)

Across scales
: PR depends on the event's definition and on the region's size; it is never a property of "climate".
:::

:::{caution} Pitfall
Reporting the central PR without its interval; the interval's lower bound is what the evidence supports.
:::

::::{exercise} Build
:label: course-evidence-build-15
:nonumber:
From the chapter 14 factual and counterfactual records, estimate p₁, p₀, PR and FAR for the 2022 maximum with a bootstrap interval.
::::

::::{solution} course-evidence-build-15
:class: dropdown
e is the 2022 value; p₁ and p₀ are the exceedance fractions in the factual and counterfactual records; B bootstrap resamples of the years give the interval.

```python
# Shapes: T = 41 years; B = 5000 resamples

event = sst_max[-1]
rng = np.random.default_rng(5)
idx = rng.integers(0, 41, (5000, 41))
# → (B, T)

# p = (1/T) ∑ 𝟙[x_t ≥ e], with a half-count so p₀ is never exactly 0   [–]
p1 = ((factual.to_numpy()[idx] >= event).sum(1) + 0.5) / 42.0
p0 = ((counterfactual.to_numpy()[idx] >= event).sum(1) + 0.5) / 42.0
# → (B,), (B,)

# PR = p₁ / p₀; FAR = 1 − p₀ / p₁   [–]
pr = p1 / p0
far = 1.0 - p0 / p1
interval = np.percentile(pr, [5, 50, 95])
# → (3,)
```
::::

(course-evidence-ch16)=
### 16 · Extremes for attribution

**Core** · GEV fits, return periods and the event-definition problem · stages 6 · Claim

{span .gs-co-meta}`route heatwave`

The event is rarer than anything in a short record, so attribution fits a generalised extreme-value distribution whose location moves with global temperature, and reads both worlds' return periods off one fit. The event definition (variable, region, duration, threshold) is a choice made after the event, and the answer depends on it; it is a knob handed to chapter 25.

:::{tip} In plain words
Fit a curve to the hottest day of each year, let the curve slide as the world warms, and read off how rare 2022 is now and how rare it would have been.
:::

Builds on
: [15 · Probability ratio and attributable risk](#course-evidence-ch15)

Concepts
: block maxima and the GEV; a location parameter that shifts with a covariate; return periods; the shape parameter and its bound; the event definition and selection bias.

Trade-offs
: A large region and long duration give a cleaner signal and a less relevant event; a small, short one is relevant and noisy.

Geoscience
: Annual maxima of the Mediterranean SST with μ = μ₀ + α g: the 2022 return period in today's climate and in a 1.2 °C cooler one.

ML
: Extreme-value fits are the tails a learned model never sees enough of; the scientific ML course's beyond-the-Gaussian chapter has the distributions.

:::{dropdown} Toolbox, GeoStack, maths, the other courses and scales
Toolbox
: SciPy genextreme; pyextremes; NumPyro for a Bayesian GEV.

In GeoStack
: The land-extremes campaign's analyse phase fits GEVs; no shift-fit tool yet.

Maths for Earth Scientists
: [15 · Randomness, Hazard and Space](#course-maths-m15)

Scientific ML
: [6 · Beyond the Gaussian](#course-scientific-ml-ch6)

Visualisation and communication
: [7 · Extremes on display](#course-visualisation-ch7)

Across scales
: Daily, seasonal and annual maxima; a grid cell, a sea basin.
:::

:::{caution} Pitfall
Defining the event by the region and duration that make it most extreme: the definition then selects for a high PR.
:::

::::{exercise} Build
:label: course-evidence-build-16
:nonumber:
Fit a GEV with location shifting linearly in smoothed global temperature to the annual SST maxima, and compute the 2022 return period in the factual and counterfactual climates.
::::

::::{solution} course-evidence-build-16
:class: dropdown
The GEV has location μ = μ₀ + α g, scale σ and shape ξ (SciPy's c = −ξ); g is the smoothed global temperature anomaly. The return period is 1 / P(X ≥ e).

```python
# Shapes: T = 41 years; 4 parameters

def negative_log_lik(params):
    mu0, alpha, log_sigma, xi = params
    # μ_t = μ₀ + α g_t   [°C]
    location = mu0 + alpha * gmst
    return -stats.genextreme.logpdf(sst_max, c=-xi, loc=location, scale=np.exp(log_sigma)).sum()

start = np.array([sst_max.mean(), 1.0, np.log(sst_max.std()), -0.1])
fit = optimize.minimize(negative_log_lik, start, method="Nelder-Mead")
mu0, alpha, log_sigma, xi = fit.x
# → (4,)

def return_period(g):
    # τ = 1 / P(X ≥ e | g)   [yr]
    tail = stats.genextreme.sf(event, c=-xi, loc=mu0 + alpha * g, scale=np.exp(log_sigma))
    return 1.0 / tail

tau_now = return_period(gmst[-1])
tau_pre = return_period(gmst[-1] - 1.2)
# PR = τ_pre / τ_now   [–]
pr = tau_pre / tau_now
# → (), (), ()
```
::::

(course-evidence-ch17)=
### 17 · Conditional attribution: holding the event fixed

**Core** · the observed circulation held fixed; the dynamic and thermodynamic split · stages 6 · Claim

{span .gs-co-meta}`route heatwave`

Instead of asking how likely the event was, hold its weather pattern fixed and ask how much the warming that has already happened changed it. Pseudo-global-warming runs take the observed event, remove the forced warming from the background state, and rerun it: "this heatwave in a cooler world", or a warmer one. The change splits into a dynamic part (a different circulation) and a thermodynamic part (the same circulation acting on warmer water). The approach is known as storylines in climate science and as pseudo-global-warming experiments in regional modelling.

:::{tip} In plain words
Replay the exact 2022 weather on a sea that had not warmed, and see how much cooler it would have been. That number is the part of the heatwave warming added.
:::

Builds on
: [14 · Factual and counterfactual worlds](#course-evidence-ch14)

Concepts
: conditioning on the circulation; pseudo-global-warming deltas; the dynamic and thermodynamic decomposition; when conditioning answers a different question from the probabilistic one; plausibility rather than probability.

Trade-offs
: Conditioning removes the noisy dynamics and so gives a sharp answer, about intensity only; it says nothing about whether the circulation itself became likelier.

Geoscience
: Rerun a mixed-layer heat budget for summer 2022 with the observed air–sea fluxes and winds, starting from an initial temperature with the forced warming removed; the difference in peak SST is the thermodynamic contribution.

ML
: A learned emulator conditioned on the circulation is the cheap version, and inherits the emulator's error at the counterfactual state.

:::{dropdown} Toolbox, GeoStack, maths, the other courses and scales
Toolbox
: A slab mixed-layer model in NumPy; for full PGW runs, a regional ocean model.

In GeoStack
: somax for the ocean model; no PGW driver yet.

Maths for Earth Scientists
: [13 · Dynamic Processes](#course-maths-m13); [14 · Heat and Diffusion](#course-maths-m14)

Physics for Earth scientists
: [9 · Shallow water → QG](#course-physics-ch9); [11 · Turbulence and closures](#course-physics-ch11); [29 · Air–sea coupling](#course-physics-ch29)

Numerical methods
: [29 · Forward UQ and sensitivity](#course-numerical-methods-ch29)

Across scales
: One event, one region; the method scales with the model used to rerun it.
:::

:::{caution} Pitfall
Reporting the conditional answer as if it were the probabilistic one: holding the circulation fixed is a choice, and changes the question.
:::

::::{exercise} Build
:label: course-evidence-build-17
:nonumber:
Rerun a slab mixed-layer heat budget for summer 2022 with the observed fluxes, starting from the observed temperature and from it minus the forced warming, and report the peak difference.
::::

::::{solution} course-evidence-build-17
:class: dropdown
T is the mixed-layer temperature, h the observed mixed-layer depth, Q the observed net surface heat flux (positive into the ocean), ρ₀ and c_p the density and heat capacity of seawater. The forced warming is Δ_o in the ocean and Δ_a in the air above it; removing both changes the bulk flux by λ (Δ_a − Δ_o), with λ the flux's sensitivity to the air–sea temperature difference. All three values are illustrative.

```python
# Shapes: D = 120 days, May–August 2022

rho0, cp = 1025.0, 3990.0
dt = 86_400.0
# → () [kg m⁻³], () [J kg⁻¹ K⁻¹], () [s]

def rerun(t_start, flux):
    temps = [t_start]
    for q, h in zip(flux, mixed_layer_depth):
        # dT/dt = Q / (ρ₀ c_p h)   [K s⁻¹]
        temps.append(temps[-1] + dt * q / (rho0 * cp * h))
    return np.array(temps)
# → (D + 1,)

factual = rerun(t_may_2022, net_flux_2022)

# forced warming of the sea and of the air, and the flux sensitivity   [°C], [°C], [W m⁻² K⁻¹]
delta_ocean, delta_air, flux_sensitivity = 1.0, 1.3, 20.0

# PGW: Q' = Q − λ (Δ_a − Δ_o), started from T − Δ_o   [W m⁻²]
counterfactual_flux = net_flux_2022 - flux_sensitivity * (delta_air - delta_ocean)
counterfactual = rerun(t_may_2022 - delta_ocean, counterfactual_flux)

# thermodynamic contribution to the peak   [°C]
thermodynamic = factual.max() - counterfactual.max()
# → ()
```
::::

(course-evidence-part-5)=
## Part V · Intervention evaluation

The Permian route's central question. Randomised experiments are the gold standard and rarely possible; difference-in-differences, synthetic controls and natural experiments build the counterfactual from sites that were not treated.

**TL;DR.** To know whether notifications cut emissions, compare notified sites with what they would have done un-notified. A randomised trial gives that directly and is rarely possible. Difference-in-differences uses untreated sites' change over the same period; synthetic controls weight untreated sites to match; natural experiments exploit an accident of who got notified. For intermittent sources the outcome is persistence, not a single rate.

**ELI5.** To test a new fertiliser, you would treat half the fields at random. If you cannot, compare how much the treated fields changed with how much similar untreated fields changed over the same summer.

(course-evidence-ch18)=
### 18 · Experiments, and why we rarely have them

**Core** · randomisation, its ethics and cost; what a notification trial would need · stages 3 · Notify, 5 · Compare

{span .gs-co-meta}`route permian`

Randomising who is notified makes the two groups alike in everything but the notification, so the difference in outcomes is the effect. But withholding a notice about a known leak has an ethical cost, operators talk to each other, and the trial needs enough sites to see a plausible effect through noisy persistence. A power calculation says how many before anyone is asked.

:::{tip} In plain words
The cleanest test is to flip a coin for each site. But you would be choosing not to tell someone their pipe leaks, so it had better be worth it, and big enough to give an answer.
:::

Builds on
: [2 · Potential outcomes](#course-evidence-ch2)

Concepts
: randomisation; stratified and cluster randomisation; power and minimum detectable effect; stepped-wedge designs (everyone treated, in random order); spillovers; the ethics of withholding.

Trade-offs
: A stepped wedge notifies everyone in the end and needs a longer trial; a parallel trial is faster and withholds.

Geoscience
: A stepped-wedge rollout across Permian operators, randomising only the order of notification, is a trial that withholds nothing for long.

ML
: A/B tests are randomised experiments; the same power calculation sizes them.

:::{dropdown} Toolbox, GeoStack, maths, the other courses and scales
Toolbox
: NumPy for a simulated power curve; statsmodels.stats.power.

In GeoStack
: No home yet.

Maths for Earth Scientists
: [15 · Randomness, Hazard and Space](#course-maths-m15)

Mathematical modelling
: [13 · Validation designs](#course-modelling-ch13)

Across scales
: Sites, operators (clusters), counties: randomising at a coarser level costs power and limits spillover.
:::

:::{caution} Pitfall
Randomising sites when operators decide: the effective sample is the number of operators.
:::

::::{exercise} Build
:label: course-evidence-build-18
:nonumber:
Simulate the power of a notification trial to detect a 0.05 fall in persistence, randomising by operator, for 20 to 200 operators.
::::

::::{solution} course-evidence-build-18
:class: dropdown
Each operator has a random baseline persistence; sites within an operator share it (the intra-cluster correlation). The effect is −0.05; the test is a t-test on operator means.

```python
# Shapes: R = 1000 simulated trials per size; O operators; 10 sites each

def power(n_operators, rng, effect=-0.05):
    hits = 0
    for _ in range(1000):
        # operator baseline persistence   [–]
        base = rng.beta(3.0, 7.0, n_operators)
        arm = rng.permutation(np.repeat([0, 1], n_operators // 2))
        # site persistence: base + effect·arm + ε   [–]
        sites = base[:, None] + effect * arm[:, None] + rng.normal(0, 0.1, (n_operators, 10))
        means = sites.mean(1)
        hits += stats.ttest_ind(means[arm == 1], means[arm == 0]).pvalue < 0.05
    return hits / 1000
# → ()

rng = np.random.default_rng(6)
curve = {n: power(n, rng) for n in [20, 50, 100, 200]}
# → four powers
```
::::

(course-evidence-ch19)=
### 19 · Difference-in-differences

**Core** · parallel trends, event studies and staggered rollout · stages 5 · Compare, 6 · Claim

{span .gs-co-meta}`route permian`

Without randomisation, compare the change at notified sites with the change at un-notified sites over the same period. The common shocks (gas prices, weather, a new rule) cancel, and what remains is the effect, if the two groups would have moved in parallel without the treatment. An event study checks that assumption before the treatment; staggered rollout needs estimators that do not compare late-treated sites with early-treated ones.

:::{tip} In plain words
Measure how much the notified sites changed, subtract how much the others changed over the same months, and what is left is the notification's effect, if the two groups were on the same path before.
:::

Builds on
: [4 · Identification](#course-evidence-ch4); [18 · Experiments, and why we rarely have them](#course-evidence-ch18)

Concepts
: the 2 × 2 DiD; two-way fixed effects; parallel trends and pre-trends; event-study coefficients; staggered adoption and why pooled two-way fixed effects then compare late-notified sites with already-notified ones; cohort-by-cohort and interaction-weighted estimators [@sun2021]; clustered standard errors.

Trade-offs
: Two-way fixed effects are simple and biased under staggered rollout with changing effects; the newer estimators are unbiased and need more care.

Geoscience
: A panel of Permian sites by month, with notification dates staggered over two years: a regression of persistence on site and month fixed effects plus event-time dummies.

ML
: Double machine learning plugs flexible models into the same identifying assumption; it does not relax it.

:::{dropdown} Toolbox, GeoStack, maths, the other courses and scales
Toolbox
: statsmodels or linearmodels; the `did` or `csdid` estimators for staggered rollout.

In GeoStack
: No home yet.

Maths for Earth Scientists
: [11 · Systems and Vibrations](#course-maths-m11); [15 · Randomness, Hazard and Space](#course-maths-m15)

Mathematical modelling
: [13 · Validation designs](#course-modelling-ch13)

Databases
: [4 · Fixed sites, changing values: time series](#course-databases-ch4)

Across scales
: Sites by months; basins by years. Clustering the errors at the level of treatment is the rule.
:::

:::{caution} Pitfall
Ignoring pre-trends: if notified sites were already falling, DiD credits the notification with the fall.
:::

::::{exercise} Build
:label: course-evidence-build-19
:nonumber:
Estimate an event study of persistence around each site's notification month, with site and calendar-month fixed effects, and plot the pre- and post-notice coefficients.
::::

::::{solution} course-evidence-build-19
:class: dropdown
panel has one row per site and month, with months as integers; k is the month relative to a site's notification g, and k = −1 is the reference. Each notification cohort is estimated against never-notified sites only, so no already-notified site is ever a control, and the cohort coefficients β_gk are averaged with weights by cohort size: an interaction-weighted estimator after Sun and Abraham.

```python
# Shapes: G cohorts; S sites × T months rows; K = 12 event-time dummies

panel = load_panel("2022-01/2025-12")
never = panel[panel["notice_month"].isna()]
cohorts = panel["notice_month"].dropna().unique()
names = [f"e{k + 6}" for k in range(-6, 7) if k != -1]
# → (G,)

estimates, sizes = [], []
for g in cohorts:
    # one cohort against the never-notified only
    stack = pd.concat([panel[panel["notice_month"] == g], never])
    # k = month − g for the cohort, binned to −6 … +6; none for the never-notified   [months]
    k = (stack["month"] - g).clip(-6, 6).where(stack["notice_month"] == g)
    for j in range(-6, 7):
        if j != -1:
            stack[f"e{j + 6}"] = (k == j).astype(int)
    # pᵢₜ = αᵢ + γₜ + ∑_{k ≠ −1} β_gk 𝟙[kᵢₜ = k] + εᵢₜ   [–]
    fit = smf.ols(f"persistence ~ {' + '.join(names)} + C(site) + C(month)", stack).fit(
        cov_type="cluster", cov_kwds={"groups": stack["operator"]}
    )
    estimates.append(fit.params[names])
    sizes.append(stack.loc[stack["notice_month"] == g, "site"].nunique())
# → G series of (K,)

# β_k = ∑_g w_g β_gk, with w_g the cohort's share of notified sites   [–]
weights = np.array(sizes) / sum(sizes)
beta = pd.concat(estimates, axis=1) @ weights
# → (K,): flat before 0 if trends were parallel
```
::::

(course-evidence-ch20)=
### 20 · Synthetic controls

**Core** · a weighted control site built from untreated ones · stages 5 · Compare

{span .gs-co-meta}`route permian`

When few units are treated, build one control that matches the treated unit's pre-treatment path: a weighted average of untreated units, with non-negative weights summing to one. The gap after treatment is the effect. Placebo runs on each untreated unit give the distribution the real gap is compared with.

:::{tip} In plain words
No single other county looks like the notified one, but a mix of three of them does, before the notices. After the notices, compare the real county with the mix.
:::

Builds on
: [19 · Difference-in-differences](#course-evidence-ch19)

Concepts
: the donor pool; simplex weights; pre-treatment fit; placebo (permutation) inference; interpolation biases; synthetic DiD.

Trade-offs
: A good pre-fit with many donors can overfit noise; few donors fit worse and generalise better.

Geoscience
: A heavily notified Permian county against a donor pool of counties in the Delaware and Midland sub-basins that were not notified.

ML
: The weights are a constrained regression; regularising them is the same choice as in any small-sample fit.

:::{dropdown} Toolbox, GeoStack, maths, the other courses and scales
Toolbox
: SciPy optimize with simplex constraints; pysyncon.

In GeoStack
: No home yet.

Maths for Earth Scientists
: [11 · Systems and Vibrations](#course-maths-m11)

Algorithms
: [20 · Optimisation algorithms](#course-algorithms-ch20)

Scientific ML
: [9 · Learning: parameters over a dataset](#course-scientific-ml-ch9)

Across scales
: Counties or basins as units; too few pre-treatment periods make any weights look good.
:::

:::{caution} Pitfall
Choosing the donor pool after seeing which donors give the biggest effect.
:::

::::{exercise} Build
:label: course-evidence-build-20
:nonumber:
Fit simplex weights over donor counties to match the treated county's monthly persistence before notification, and compare the post-notice gap with the placebo gaps.
::::

::::{solution} course-evidence-build-20
:class: dropdown
y₁ is the treated county's pre-notice series, Y₀ the donors' pre-notice series; w minimises ‖y₁ − Y₀ w‖² with w ≥ 0 and ∑w = 1.

```python
# Shapes: T₀ = 24 pre-notice months; J donors; T₁ = 12 post months

treated_pre = treated[:24]
donors_pre = donors[:24]
# → (T₀,), (T₀, J) [–]

# w = argmin ‖y₁ − Y₀ w‖² s.t. w ≥ 0, ∑ w = 1
n_donors = donors.shape[1]
fit = optimize.minimize(
    lambda w: ((treated_pre - donors_pre @ w) ** 2).sum(),
    np.full(n_donors, 1.0 / n_donors),
    bounds=[(0.0, 1.0)] * n_donors,
    constraints={"type": "eq", "fun": lambda w: w.sum() - 1.0},
)
weights = fit.x
# → (J,)

# the effect path: y₁ − Y₀ w after the notice   [–]
gap = treated[24:] - donors[24:] @ weights
# → (T₁,)
```
::::

(course-evidence-ch21)=
### 21 · Natural experiments

*Elective* · a regression discontinuity at the detection threshold; instruments from overpass timing · stages 1 · Detect, 3 · Notify, 5 · Compare

{span .gs-co-meta}`route permian`

Sometimes an accident assigns the treatment. Plumes just above the detection limit were notified and plumes just below were not, though the sites are otherwise alike: a regression discontinuity. Whether a satellite happened to pass on a cloud-free day decides when a site is first seen: an instrument for the notification's timing.

:::{tip} In plain words
If a rule says "notify everything above 100 kg h⁻¹", sites at 101 and at 99 are almost the same, but only one was told. Comparing them is nearly as good as a coin flip.
:::

Builds on
: [4 · Identification](#course-evidence-ch4)

Concepts
: sharp and fuzzy regression discontinuity; local linear fits and bandwidth; manipulation of the running variable; instruments: relevance and exclusion; the local effect each design identifies.

Trade-offs
: A narrow bandwidth is credible and noisy; a wide one is precise and relies on the fit's shape.

Geoscience
: The running variable is the first detection's estimated rate, with a cutoff at the detection limit; the estimated rate is itself noisy, which blurs the cutoff (a fuzzy design).

ML
: Thresholded model scores create discontinuities everywhere they are used to act; each is a natural experiment on the action.

:::{dropdown} Toolbox, GeoStack, maths, the other courses and scales
Toolbox
: rdrobust; statsmodels for local linear fits.

In GeoStack
: No home yet.

Maths for Earth Scientists
: [8 · Measurement and Error](#course-maths-m8); [15 · Randomness, Hazard and Space](#course-maths-m15)

Physical systems engineering
: [0 · Requirements first](#course-physical-engineering-ch0)

Algorithms
: [16 · Choosing what to observe: scheduling and placement](#course-algorithms-ch16)

Across scales
: Only near the cutoff: the effect it identifies is for sites emitting at the detection limit.
:::

:::{caution} Pitfall
Extrapolating the effect at the cutoff to the large emitters far above it.
:::

::::{exercise} Build
:label: course-evidence-build-21
:nonumber:
Fit local linear regressions of the next year's persistence on the first estimated rate on each side of the 100 kg h⁻¹ cutoff, and read the jump.
::::

::::{solution} course-evidence-build-21
:class: dropdown
r is each site's first estimated rate, c the cutoff, h the bandwidth; the jump in the fitted persistence at r = c is the local effect of notification.

```python
# Shapes: S sites near the cutoff

cutoff, bandwidth = 100.0, 40.0
near = sites[(sites.first_rate - cutoff).abs() < bandwidth].copy()
near["x"] = near.first_rate - cutoff
near["above"] = (near.x >= 0).astype(int)
# → (S, …) [kg h⁻¹]

# p = a + τ 𝟙[x ≥ 0] + b x + c x 𝟙[x ≥ 0] + ε   [–]
model = smf.ols("persistence_next_year ~ above * x", near).fit(cov_type="HC1")
jump = model.params["above"]
# → (): the local effect at the detection limit
```
::::

(course-evidence-ch22)=
### 22 · Intermittent sources

**Core** · interrupted time series when the outcome flickers; persistence as the outcome · stages 5 · Compare, 6 · Claim

{span .gs-co-meta}`route permian`

Many sources leak on and off, so a single overpass's rate says little. The outcome that matters is persistence: the fraction of clear-sky overpasses on which the site is seen emitting. It is a binomial quantity with a known number of trials per month, and an interrupted time series or a DiD on it has to respect that.

:::{tip} In plain words
A tap that drips sometimes is still a leaky tap. Instead of asking how much it leaked on one day, ask how often it was leaking when you looked.
:::

Builds on
: [19 · Difference-in-differences](#course-evidence-ch19)

Concepts
: persistence as a rate of detections per overpass; binomial outcomes and their variance; interrupted time series; level and slope changes; varying numbers of trials; detection probability below one.

Trade-offs
: Persistence is robust to the rate's noise and throws away the rate; a joint model of both uses everything and is harder to check.

Geoscience
: Each Permian site has 2 to 10 clear overpasses a month across sensors; a logistic model for detections with site, month and post-notice terms.

ML
: A detector's recall enters every persistence estimate; a change in detector is a seam in persistence ([chapter 10](#course-evidence-ch10)).

:::{dropdown} Toolbox, GeoStack, maths, the other courses and scales
Toolbox
: statsmodels GLM with a binomial family; NumPyro for a hierarchical version.

In GeoStack
: The modelling course's persistency cycle; the persistency point process in the knowledge base.

Maths for Earth Scientists
: [15 · Randomness, Hazard and Space](#course-maths-m15)

Mathematical modelling
: [20 · Worked cycle 3: persistency](#course-modelling-ch20)

Databases
: [8 · Events and detections: marked events and lineage](#course-databases-ch8)

Across scales
: Monthly per site; yearly per operator.
:::

:::{caution} Pitfall
Averaging monthly persistence fractions with equal weight when a month has one overpass and another ten.
:::

::::{exercise} Build
:label: course-evidence-build-22
:nonumber:
Fit a binomial GLM of monthly detections out of clear overpasses on site and month effects and a post-notice indicator, and convert the coefficient to a change in persistence.
::::

::::{solution} course-evidence-build-22
:class: dropdown
dᵢₜ detections out of nᵢₜ clear overpasses; logit P(detect) = αᵢ + γₜ + δ postᵢₜ; δ is the notice effect on the log-odds. As in chapter 19, the fit uses one notification cohort g and the never-notified sites, so no already-notified site is a control.

```python
# Shapes: S × T site-months

panel = panel[(panel["notice_month"] == g) | panel["notice_month"].isna()].copy()
panel["detections"] = panel["n_detected"]
panel["misses"] = panel["n_clear"] - panel["n_detected"]
# → (S·T,) each, for one cohort and the never-notified

# dᵢₜ ~ Binomial(nᵢₜ, σ(αᵢ + γₜ + δ postᵢₜ))
model = smf.glm(
    "detections + misses ~ treated_post + C(site) + C(month)",
    panel,
    family=sm.families.Binomial(),
).fit(cov_type="cluster", cov_kwds={"groups": panel["operator"]})
delta = model.params["treated_post"]
# → () [log-odds]

# Δp at the treated sites' mean persistence p̄: Δp ≈ δ p̄ (1 − p̄)   [–]
p_bar = panel.loc[panel.treated_post == 1, "detections"].sum() / panel.loc[panel.treated_post == 1, "n_clear"].sum()
change = delta * p_bar * (1.0 - p_bar)
# → ()
```
::::

(course-evidence-part-6)=
## Part VI · Not fooling ourselves

The habits that make a causal claim worth believing: say what would refute it before looking, count how many comparisons were made, turn every knob the claim depends on, correct for what the sensor could not see, and leave a pipeline someone else can rerun.

**TL;DR.** A causal claim is only as good as the choices behind it. State in advance what would prove you wrong. Count how many tests you ran. Rerun the analysis under every defensible choice and report how far the answer moves. Correct for only seeing the plumes big enough to detect. Then leave the whole thing runnable by someone else.

**ELI5.** If you flip enough coins, one will land heads ten times in a row. Before believing something, ask how many coins you flipped, and whether the answer changes if you had counted a little differently.

(course-evidence-ch23)=
### 23 · Falsifiability and pre-registration

**Core** · stating what would refute the claim before looking · stages 6 · Claim

{span .gs-co-meta}`route both`

A claim that no result could refute is not evidence. Pre-registration writes down the estimand, the outcome, the comparison, the analysis and the result that would count against the claim before the outcome is seen, and freezes it with a timestamp. It does not forbid exploring; it separates what was planned from what was found.

:::{tip} In plain words
Write your prediction in a sealed envelope before the experiment. Then nobody, including you, can move the goalposts.
:::

Builds on
: [0 · Question first](#course-evidence-ch0)

Concepts
: falsifiability; confirmatory against exploratory analysis; pre-registration and registered reports; a refutation criterion; deviations reported, not hidden.

Trade-offs
: A strict plan protects the claim and may be wrong about the data; a loose one adapts and invites forking paths.

Geoscience
: The notification evaluation's plan: ATT on persistence over 12 months, DiD with operator-clustered errors, refuted if the 90 % interval includes zero or the pre-trends are significant.

ML
: A held-out test set used once is a pre-registration; used many times, it is a training set.

:::{dropdown} Toolbox, GeoStack, maths, the other courses and scales
Toolbox
: JSON or YAML plan; a hash and a timestamp; OSF registries.

In GeoStack
: The modelling course's outer loop states what would make a rung fail; GeoBench cards fix the test before the method.

Maths for Earth Scientists
: [8 · Measurement and Error](#course-maths-m8)

Mathematical modelling
: [9 · The outer loop and the hypothesis ladder](#course-modelling-ch9)

Scientific ML
: [16 · Data, labels and validation without leakage](#course-scientific-ml-ch16)

Across scales
: One analysis; a programme of analyses registered together.
:::

:::{caution} Pitfall
Registering after a peek at the outcome.
:::

::::{exercise} Build
:label: course-evidence-build-23
:nonumber:
Write the notification evaluation's pre-registration as a frozen plan and record its hash.
::::

::::{solution} course-evidence-build-23
:class: dropdown
The plan holds everything chapter 0 asked for plus the analysis and the refutation criterion; its SHA-256 hash, recorded before the outcome is opened, is the seal.

```python
# Shapes: one plan

plan = {
    "estimand": "ATT on monthly persistence, 12 months after notice",
    "population": "Permian sites detected at least once before 2024-06",
    "comparison": "never-notified sites; staggered DiD",
    "errors": "clustered by operator",
    # every knob fixed, so the primary analysis is exactly one setting of the grid
    "primary": "baseline == 'pre-year' and homogenisation == 'neighbour' and wind == 'era5' and estimator == 'did' and threshold == 100.0",
    "refuted_if": ["90 % interval includes 0", "any pre-trend |t| > 2"],
    "knobs": ["baseline", "homogenisation", "wind", "estimator", "threshold"],
    "window": "2022-01/2025-12",
}
blob = json.dumps(plan, sort_keys=True).encode()
seal = hashlib.sha256(blob).hexdigest()
# → a 64-character hash, recorded with the date
```
::::

(course-evidence-ch24)=
### 24 · Forking paths and multiple comparisons

**Core** · many basins, many thresholds, one lucky result · stages 6 · Claim

{span .gs-co-meta}`route both`

Test thirty basins at five thresholds and some will look significant by chance. Each choice made after seeing the data is a fork, and only the path taken is reported. Correcting for multiple comparisons (family-wise or false-discovery-rate) and reporting every path taken keeps the lucky result in its place.

:::{tip} In plain words
If you look in enough places, you will find something odd by chance. Say how many places you looked.
:::

Builds on
: [23 · Falsifiability and pre-registration](#course-evidence-ch23)

Concepts
: the garden of forking paths; family-wise error and Bonferroni; the false discovery rate and Benjamini–Hochberg; hierarchical partial pooling as an alternative.

Trade-offs
: Bonferroni controls every false positive and loses power; the FDR allows a few and keeps it.

Geoscience
: A notification effect tested in 30 basins at 5 detection thresholds is 150 tests; at α = 0.05, about 7 are significant under no effect at all.

ML
: Model selection on the test set is a forking path; so is reporting the best of many seeds.

:::{dropdown} Toolbox, GeoStack, maths, the other courses and scales
Toolbox
: statsmodels.stats.multitest; NumPyro for partial pooling.

In GeoStack
: GeoBench reports every configuration run, not only the best.

Maths for Earth Scientists
: [15 · Randomness, Hazard and Space](#course-maths-m15)

Scientific ML
: [19 · Scores and benchmarks](#course-scientific-ml-ch19)

Across scales
: The number of tests grows with every new basin, sensor and threshold.
:::

:::{caution} Pitfall
Reporting the one basin where the effect is significant as "the effect is real in places".
:::

::::{exercise} Build
:label: course-evidence-build-24
:nonumber:
Simulate 150 null tests (30 basins × 5 thresholds), count the false positives, and apply Benjamini–Hochberg.
::::

::::{solution} course-evidence-build-24
:class: dropdown
Under the null every p-value is uniform; Benjamini–Hochberg sorts them and rejects the largest k with p₍ₖ₎ ≤ k q / m.

```python
# Shapes: m = 150 tests

rng = np.random.default_rng(7)
p_values = rng.uniform(0.0, 1.0, 150)
# → (m,)

naive_hits = (p_values < 0.05).sum()
# → (), about 7

# BH: largest k with p₍ₖ₎ ≤ k q / m, q = 0.1
order = np.sort(p_values)
below = order <= np.arange(1, 151) * 0.1 / 150
k = below.nonzero()[0].max() + 1 if below.any() else 0
# → (), almost always 0
```
::::

(course-evidence-ch25)=
### 25 · Sensitivity analysis and model critique

**Core** · local and global sensitivity, posterior checks, E-values and the multiverse · stages 6 · Claim

{span .gs-co-meta}`route both`

Every chapter so far handed on a knob: the reference period, the homogenisation, the proxy calibration, the reanalysis, the event definition, the estimator. This chapter turns them together. Local sensitivity (derivatives and adjoints) says how the answer moves near the chosen setting; global sensitivity (Sobol, Morris) apportions its variance across the knobs; posterior predictive checks ask whether the model could have produced the data; E-values say how strong an unmeasured confounder would have to be to explain the effect away; and a multiverse analysis reruns the claim under every defensible combination and reports the spread.

:::{tip} In plain words
Wiggle every choice you made and see whether the answer survives. If it flips when you change one reasonable choice, say so; that choice is what the claim really rests on.
:::

Builds on
: [4 · Identification](#course-evidence-ch4); [9 · Baselines and reference periods](#course-evidence-ch9); [10 · Records and their seams](#course-evidence-ch10); [16 · Extremes for attribution](#course-evidence-ch16); [24 · Forking paths and multiple comparisons](#course-evidence-ch24)

Concepts
: local sensitivity by derivatives and adjoints; global sensitivity: Sobol indices, Morris screening; posterior predictive checks; E-values; the multiverse and specification curves; which knob a claim hangs on.

Trade-offs
: A full multiverse is exhaustive and costs one analysis per combination; Morris screening finds the knobs that matter for a fraction of it.

Geoscience
: The notification effect under 2 baselines × 2 homogenisations × 2 reanalyses × 2 estimators × 2 thresholds: 32 analyses, reported as a specification curve with the pre-registered one marked.

ML
: Seeds, splits and hyperparameters are knobs too; a result that holds for one seed is a forking path.

:::{dropdown} Toolbox, GeoStack, maths, the other courses and scales
Toolbox
: SALib for Sobol and Morris; itertools for the multiverse; ArviZ for posterior checks.

In GeoStack
: No home yet for multiverse runs; the numerical methods course's forward-UQ chapter has the sensitivity methods.

Maths for Earth Scientists
: [6 · Rates of Change](#course-maths-m6); [15 · Randomness, Hazard and Space](#course-maths-m15)

Numerical methods
: [26 · Adjoints and calculus of variations](#course-numerical-methods-ch26); [29 · Forward UQ and sensitivity](#course-numerical-methods-ch29)

Mathematical modelling
: [10 · Identifiability and sensitivity](#course-modelling-ch10); [13 · Validation designs](#course-modelling-ch13)

Orchestration
: [18 · Evaluation runs: sweeps and benchmark cards](#course-orchestration-ch18)

Across scales
: Each analysis is cheap; the multiverse multiplies the cost by the number of combinations, which an orchestrated sweep handles.
:::

:::{caution} Pitfall
Running the multiverse and reporting only the setting that agrees with the headline.
:::

::::{exercise} Build
:label: course-evidence-build-25
:nonumber:
Run the notification evaluation over every combination of the knobs, report the spread and the share of settings whose interval excludes zero, and compute the E-value of the headline estimate.
::::

::::{solution} course-evidence-build-25
:class: dropdown
choices is the grid of knob settings; estimate_effect returns the effect and its interval for one setting. For the E-value, the effect is a risk ratio RR of detection; E = RR + √(RR (RR − 1)) for RR ≥ 1, so a ratio below one is inverted first and one above is used as it is.

```python
# Shapes: K settings

grid = {
    "baseline": ["1991-2020", "pre-year"],
    "homogenisation": ["none", "neighbour"],
    "wind": ["era5", "merra2"],
    "estimator": ["did", "synthetic"],
    "threshold": [50.0, 100.0],
}
choices = [dict(zip(grid, c)) for c in itertools.product(*grid.values())]
runs = pd.DataFrame([{**c, **estimate_effect(panel, c)} for c in choices])
# → (K = 32, 5 knobs + effect, low, high)

spread = runs["effect"].describe()[["min", "50%", "max"]]
robust_share = (runs["high"] < 0).mean()
# the knob that moves the effect most: variance of the mean effect per setting   [–]
moved_by = {k: runs.groupby(k)["effect"].mean().var() for k in grid}

# E = RR + √(RR (RR − 1)), with RR taken as ≥ 1 (inverted only if below one)   [–]
rr = max(headline_risk_ratio, 1.0 / headline_risk_ratio)
e_value = rr + np.sqrt(rr * (rr - 1.0))
# → (3,), (), dict of 5, ()
```
::::

(course-evidence-ch26)=
### 26 · Selection by detection

*Elective* · you only see plumes above the detection limit · stages 1 · Detect, 6 · Claim

{span .gs-co-meta}`route permian`

A satellite sees a plume only if it is large enough, the sky is clear and the surface cooperates. The plumes in the record are a censored sample, biased towards large rates; averages, persistence and treatment effects computed on them inherit the bias. The probability of detection, as a function of rate and scene, is the correction.

:::{tip} In plain words
If you only count the fish big enough to be caught in your net, you will think all the fish are big. You have to know what the net lets through.
:::

Builds on
: [2 · Potential outcomes](#course-evidence-ch2)

Concepts
: selection on the outcome; truncation and censoring; the probability of detection; inverse-probability weighting; how selection interacts with a treatment that shrinks plumes below the limit.

Trade-offs
: A detection model corrects the bias and adds its own error; ignoring it is cheaper and biased in a known direction.

Geoscience
: A notification that halves a site's rate can push its plumes below the detection limit, so the site looks fixed when it is only smaller: selection exaggerates the effect.

ML
: A detector's recall curve is the probability of detection; training only on detected plumes teaches it the bias.

:::{dropdown} Toolbox, GeoStack, maths, the other courses and scales
Toolbox
: NumPy; a probability-of-detection curve from controlled releases.

In GeoStack
: The physical engineering course's detection limit; the methane campaign's controlled releases.

Maths for Earth Scientists
: [15 · Randomness, Hazard and Space](#course-maths-m15)

Physical systems engineering
: [0 · Requirements first](#course-physical-engineering-ch0); [23 · Error budgets](#course-physical-engineering-ch23)

Scientific ML
: [16 · Data, labels and validation without leakage](#course-scientific-ml-ch16)

Across scales
: Per sensor: each has its own detection curve, so a multi-sensor record mixes selections.
:::

:::{caution} Pitfall
Treating "no plume detected" as "no emission".
:::

::::{exercise} Build
:label: course-evidence-build-26
:nonumber:
Simulate lognormal emission rates, detect them with a logistic probability of detection around 100 kg h⁻¹, and compare the naive mean of detected rates with the inverse-probability-weighted mean.
::::

::::{solution} course-evidence-build-26
:class: dropdown
Q is the true rate; POD(Q) = σ((Q − Q₅₀)/s) the probability of detection with Q₅₀ = 100 kg h⁻¹; weighting each detection by 1/POD recovers the population mean (where POD is not near 0).

```python
# Shapes: N = 100 000 emission events

rng = np.random.default_rng(8)
rates = rng.lognormal(np.log(60.0), 1.0, 100_000)
# → (N,) [kg h⁻¹]

# POD(Q) = σ((Q − 100) / 25)   [–]
pod = 1.0 / (1.0 + np.exp(-(rates - 100.0) / 25.0))
seen = rng.uniform(size=100_000) < pod
# → (N,), (N,)

naive = rates[seen].mean()
# 𝔼[Q] ≈ ∑ Qᵢ / POD(Qᵢ) / ∑ 1 / POD(Qᵢ) over detections, among Q where POD > 0.05   [kg h⁻¹]
usable = seen & (pod > 0.05)
weighted = np.average(rates[usable], weights=1.0 / pod[usable])
true_mean = rates[pod > 0.05].mean()
# → (), (), ()
```
::::

(course-evidence-ch27)=
### 27 · Provenance and reproducibility

*Elective* · the attribution as a rerunnable pipeline · stages 6 · Claim

{span .gs-co-meta}`route both`

An attribution claim is a pipeline: data versions, code versions, a configuration and a random seed. If any is lost, the claim cannot be checked, rerun under a new knob, or updated when the data are reprocessed. A run record that hashes every input makes the claim reproducible and the multiverse cheap.

:::{tip} In plain words
Keep the recipe, the exact ingredients and the oven setting, so someone else can bake the same cake, or the same cake with less sugar.
:::

Builds on
: [23 · Falsifiability and pre-registration](#course-evidence-ch23)

Concepts
: provenance; run records; content hashes; versioned data and code; reruns under a changed knob; reproducibility against replicability.

Trade-offs
: Recording everything costs storage and discipline; recording nothing costs the claim.

Geoscience
: The notification evaluation's run record: plume catalogue version, wind product, code commit, plan hash, seed.

ML
: An experiment tracker is a run record; a model card is its summary.

:::{dropdown} Toolbox, GeoStack, maths, the other courses and scales
Toolbox
: git; DVC or a content-addressed store; a JSON run record.

In GeoStack
: pipekit's run records; the orchestration course's provenance chapter.

Maths for Earth Scientists
: [0 · Your Computational Lab](#course-maths-m0)

Orchestration
: [16 · Reproducibility and provenance](#course-orchestration-ch16)

Engineering
: [1 · Version control](#course-engineering-ch1); [11 · Errors, logging and configuration](#course-engineering-ch11)

Across scales
: One run; a sweep of 32 runs; a programme rerun every quarter.
:::

:::{caution} Pitfall
A result produced in a notebook whose cells were run out of order.
:::

::::{exercise} Build
:label: course-evidence-build-27
:nonumber:
Write a run record for one setting of the evaluation that hashes the inputs, the code commit and the plan, and check that a rerun reproduces the effect to the last digit.
::::

::::{solution} course-evidence-build-27
:class: dropdown
Each input is identified by the SHA-256 of all its bytes: for a Zarr store, every chunk as well as the metadata, since corrected values can leave the metadata unchanged. The record is the set of hashes plus the configuration and the output.

```python
# Shapes: one run

def digest(path):
    # every byte of the input: a file, or every chunk and metadata file of a store, in sorted order
    root = Path(path)
    files = sorted(f for f in root.rglob("*") if f.is_file()) if root.is_dir() else [root]
    hasher = hashlib.sha256()
    for f in files:
        hasher.update(str(f.relative_to(root) if root.is_dir() else f.name).encode())
        hasher.update(f.read_bytes())
    return hasher.hexdigest()

record = {
    "inputs": {p: digest(p) for p in ["plumes_v3.parquet", "era5_u10.zarr", "ownership.parquet"]},
    "code": git_commit,
    "plan": seal,
    "setting": choices[0],
    "seed": 0,
}
record["effect"] = estimate_effect(panel, choices[0])["effect"]
json.dump(record, open("run_record.json", "w"), indent=2)

# a rerun from the record must give the same number
assert estimate_effect(load_panel_from(record), record["setting"])["effect"] == record["effect"]
```
::::

(course-evidence-capstone)=
## Capstone · Did the notifications reduce Permian emissions?

Did UNEP's notifications reduce methane emissions from notified Permian sites? Pre-register the estimand (the effect on persistence at notified sites), the comparison and what would refute the claim ([23](#course-evidence-ch23)). Attribute each plume to a facility and an operator with a posterior ([6](#course-evidence-ch6)), set the baseline from a record you have homogenised ([9](#course-evidence-ch9), [10](#course-evidence-ch10)), estimate the effect by difference-in-differences on persistence ([19](#course-evidence-ch19), [22](#course-evidence-ch22)) with a synthetic control as a check ([20](#course-evidence-ch20)), and correct for selection by detection ([26](#course-evidence-ch26)). Then run the multiverse ([25](#course-evidence-ch25)) and report how far the effect moves and which choice moves it most. A claim that changes sign under a defensible choice is reported as such.

::::{exercise} Capstone
:label: course-evidence-build-capstone
:nonumber:
Did UNEP's notifications reduce methane emissions from notified Permian sites? Pre-register the estimand (the effect on persistence at notified sites), the comparison and what would refute the claim ([23](#course-evidence-ch23)).
::::

::::{solution} course-evidence-build-capstone
:class: dropdown
The capstone strings the chapters together. `choices` is the grid of defensible settings from the knobs table; `estimate_effect` runs the pre-registered pipeline for one setting and returns the effect on persistence and its interval.

```python
# Shapes: S sites, T months, K settings of the knobs

# the pre-registration, frozen before the outcome is looked at
plan = json.load(open("preregistration.json"))
plan_hash = hashlib.sha256(json.dumps(plan, sort_keys=True).encode()).hexdigest()

# the panel, with each plume attributed to a facility
panel = load_panel(plan["window"])
# → (S·T, columns)

# every defensible setting of the knobs
choices = list(itertools.product(
    ["1991-2020", "pre-year"],            # baseline
    ["none", "neighbour"],                # homogenisation
    ["era5", "merra2"],                   # wind
    ["did", "synthetic"],                 # estimator
    [50.0, 100.0],                        # detection threshold [kg h⁻¹]
))
# → K = 32 settings

# Δp̂ₖ: the effect on persistence under each setting   [–]
effects = pd.DataFrame(
    [dict(zip(plan["knobs"], c), **estimate_effect(panel, c)) for c in choices]
)
# → (K, knobs + effect, low, high)

# the headline is the pre-registered setting; the multiverse is its context
headline = effects.query(plan["primary"])
spread = effects["effect"].agg(["min", "median", "max"])
share_negative = (effects["high"] < 0).mean()
# → (), (3,), ()
```
::::

(course-evidence-hands-on)=
## Whom this course hands on to

:::{table} What this course hands on, and to whom.
:label: tbl-course-evidence-hands-on
| To | What |
| --- | --- |
| [Decisions and incentives](#course-decisions) | what a claim is worth: the effect of notifications, with its interval, is the input to every policy chapter |
| [GeoBench](#lens-geobench) | validation designs for attribution: held-out sites, placebo tests, a multiverse as a benchmark card |
| [Geo-apps and serving](#course-geo-apps) | the attribution app: a plume's posterior over sources and operators, shown with its uncertainty |
| the [methane campaign](#campaign-methane) | its attribute phase, written as a causal question |
:::

:::{admonition} Sources and status
:class: dropdown
From the design doc "Design: evidence, decisions and the gaps in the GeoStack courses" of 14 December 2026, written out to the card format of the other courses on the same day.
Chapter numbers are those of the outline, so the knowledge base's seed strategies that point at them still resolve.
No chapter is built yet: every sketch is a sketch, with illustrative values and nothing run.
:::
