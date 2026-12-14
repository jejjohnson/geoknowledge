---
title: "Decisions and incentives: what should be done, and what will people do?"
subtitle: "GeoStack · course 18 of 18 · 14 December 2026"
short_title: "18 · Decisions and incentives"
description: "A measurement creates value only when someone acts on it, and the people who act read the rules, respond to incentives and sometimes game the metric. This course starts with one decision-maker and an uncertain world (expected loss, the value of information, tasking), moves to several objectives and whose values choose among them, puts a price on what is at stake (externalities, the social cost of methane, damages, and the risk insurers carry for extremes), then treats strategic agents (games, principal–agent problems, Goodhart's law, mechanism design) and the institutions that coordinate them (markets, MRV, the commons). It ends with alerts: thresholds, false alarms and telling decision-makers how sure we are. Twenty-four chapters in six parts. The running example designs a methane notification policy for the Permian; the valuation part follows the 2022 Mediterranean marine heatwave and Spain's heat extremes."
label: "course-decisions"
date: "2026-12-14"
keywords: ["decision theory", "value of information", "economics", "social cost of methane", "risk and insurance", "game theory", "mechanism design", "MRV", "alerts"]
numbering:
  figure: true
  table: true
  equation: true
---

+++ {"part": "abstract"}

A measurement creates value only when someone acts on it, and the people who act read the rules, respond to incentives and sometimes game the metric. This course starts with one decision-maker and an uncertain world (expected loss, the value of information, tasking), moves to several objectives and whose values choose among them, puts a price on what is at stake (externalities, the social cost of methane, damages, and the risk insurers carry for extremes), then treats strategic agents (games, principal–agent problems, Goodhart's law, mechanism design) and the institutions that coordinate them (markets, MRV, the commons). It ends with alerts: thresholds, false alarms and telling decision-makers how sure we are. Twenty-four chapters in six parts. The running example designs a methane notification policy for the Permian; the valuation part follows the 2022 Mediterranean marine heatwave and Spain's heat extremes.

+++

(course-decisions-why)=
## Why this course

Every campaign ends in an analyse phase, where a result meets the people who act on it. The other courses make the result right; this one asks what it is worth and what happens once it is used. A detection is worth something only if an operator repairs the leak, and whether they do depends on what it costs them, who is watching, and what they are rewarded for. A heat-risk index is worth something only if an insurer, a farmer or a city acts on it.

People are not electrons. A forward model does not change because you measured it; an operator does. That is the line between this course and the rest of the set, and the reason it needs ideas from economics, game theory and institutions that no other course teaches.

(course-decisions-how)=
## How the course works

Builds on the evidence course
: [Evidence and attribution](#course-evidence) says whether a claim is true and how sure we are; this course takes that claim, with its interval, as input. Together they make up the judgement layer of the set, and the [judgement lens](#lens-judgement) reads both against the stack. On the trivium, the evidence course is logic and this one rhetoric.

Two routes
: The **Permian route** designs a methane notification policy, end to end. The **heatwave route** follows the 2022 Mediterranean marine heatwave and Spain's heat extremes through valuation, risk and insurance ([Part III](#course-decisions-part-3)). Each card names its route: `permian`, `heatwave` or `both`.

Values stated, not hidden
: Every decision in the course has a loss function, and every loss function says whose costs count and by how much. The course makes those weights explicit ([chapter 8](#course-decisions-ch8)) and never claims a decision is "objective" because it was optimised.

Part III stands alone
: Valuation and risk ([Part III](#course-decisions-part-3)) needs only [chapters 1](#course-decisions-ch1), [6](#course-decisions-ch6) and [7](#course-decisions-ch7), so it can be read as a short course of its own, and split off into one if the course grows.

How it is assessed
: Each part ends in a one-page policy memo for the Permian or the Mediterranean. The capstone is a full notification policy, scored on emissions avoided (valued at the social cost of methane) against false-alarm cost.

(course-decisions-ladder)=
## From one decision-maker to institutions

:::{table} The course's parts, from one decision-maker to institutions.
:label: tbl-course-decisions-ladder
| Part | Who decides | What is uncertain | Question |
| --- | --- | --- | --- |
| [I](#course-decisions-part-1) | one decision-maker | the world | what is the best action, and is more information worth its cost? |
| [II](#course-decisions-part-2) | one decision-maker, several objectives | which objective matters most | which trade-off, and whose values pick it? |
| [III](#course-decisions-part-3) | society | what the damage is worth | what does a tonne of methane, or a heatwave, cost? |
| [IV](#course-decisions-part-4) | several agents | each other's actions | what will they do, and how do we design rules they follow honestly? |
| [V](#course-decisions-part-5) | institutions | who pays, who checks | which market, which verification, who provides the public good? |
| [VI](#course-decisions-part-6) | an alert system | whether this detection is real | when to raise the alarm, and how to say how sure we are |
:::

(course-decisions-running-example)=
## The running example: a notification policy for the Permian

A satellite sees a methane plume over a Permian well pad. The detection has a probability of being real, an estimated rate with an interval, and an operator attached with some confidence. Should UNEP notify the operator now, wait for a second overpass, or ask a different satellite to look? If it notifies, will the operator repair, deny, or simply stop venting when the satellite passes? And how should a reporting standard reward operators who measure their emissions rather than estimate them from emission factors?

The running example designs that policy: an alert threshold, a follow-up tasking rule, a reporting incentive, each scored on expected emissions avoided against the cost of false alarms. Valuing the emissions avoided needs the social cost of methane; on the heatwave route, valuing the damage from the 2022 Mediterranean marine heatwave and insuring against Spain's heat extremes need the same tools.

:::{figure} ../images/course_decisions/scene.svg
:label: fig-course-decisions-scene
:alt: The notification decision as a loop: a satellite detects a plume with a probability, an analyst decides whether to notify, hold or task another overpass, the operator responds given its costs and the chance of being seen, a follow-up measurement verifies the result, and the emissions avoided are valued against the cost of false alarms
:width: 100%

The running example, from a detection to a valued outcome.
The numbered markers are the six {term}`stages <stage>` of the running example, listed below.
:::

:::{table} The stages of the running example, and the chapters that serve each.
:label: tbl-course-decisions-stages
| Stage | What has to be right | Chapters |
| --- | --- | --- |
| 1 · Detect | A plume, with a probability that it is real | [1](#course-decisions-ch1), [21](#course-decisions-ch21) |
| 2 · Decide | Notify, hold, or look again | [0](#course-decisions-ch0), [1](#course-decisions-ch1), [2](#course-decisions-ch2), [4](#course-decisions-ch4), [8](#course-decisions-ch8), [21](#course-decisions-ch21), [22](#course-decisions-ch22) |
| 3 · Task | What to observe next, and where | [2](#course-decisions-ch2), [3](#course-decisions-ch3) |
| 4 · Respond | The operator's choice, given its costs and who is watching | [13](#course-decisions-ch13), [14](#course-decisions-ch14), [15](#course-decisions-ch15), [16](#course-decisions-ch16), [23](#course-decisions-ch23) |
| 5 · Verify | Measured, not reported: did the emissions stop? | [15](#course-decisions-ch15), [16](#course-decisions-ch16), [18](#course-decisions-ch18), [19](#course-decisions-ch19) |
| 6 · Value | Emissions avoided, in tonnes and in money, against the cost of false alarms | [5](#course-decisions-ch5), [6](#course-decisions-ch6), [7](#course-decisions-ch7), [8](#course-decisions-ch8), [9](#course-decisions-ch9), [10](#course-decisions-ch10), [11](#course-decisions-ch11), [12](#course-decisions-ch12), [17](#course-decisions-ch17), [18](#course-decisions-ch18), [20](#course-decisions-ch20), [22](#course-decisions-ch22), [23](#course-decisions-ch23), [capstone](#course-decisions-capstone) |
:::

Running-example data: [UNEP Eye on Methane (MARS)](https://methanedata.unep.org) notifications and responses; the [OGMP 2.0](https://ogmpartnership.org/) reporting framework; the [IEA Methane Tracker](https://www.iea.org/data-and-statistics/data-tools/methane-tracker) abatement costs; for the heatwave route, [Copernicus Marine](https://marine.copernicus.eu/) sea-surface temperature and [FAO](https://www.fao.org/fishery/en/statistics) fisheries statistics.

(course-decisions-contents)=
## Twenty-four chapters and a capstone

Read top to bottom: each chapter builds on the ones above it; choose a row to go to its chapter.

(fig-course-decisions-contents)=
::::{div}
:class: gs-figure

<div class="gs-co-strata" aria-label="Chapters in order">
<a class="gs-co-layer gs-co-pro" href="#course-decisions-ch0"><span class="gs-co-n">0</span><span class="gs-co-lt"><span class="gs-co-lname">Question first</span><span class="gs-co-lshort">who decides what, by when, with which information</span></span><span class="gs-co-lneeds">start here</span></a>
<a class="gs-co-layer gs-co-pro" href="#course-decisions-ch1"><span class="gs-co-n">1</span><span class="gs-co-lt"><span class="gs-co-lname">Loss and expected utility</span><span class="gs-co-lshort">loss functions, Bayes decisions and the cost of each kind of error</span></span><span class="gs-co-lneeds">builds on 0</span></a>
<a class="gs-co-layer gs-co-pro" href="#course-decisions-ch2"><span class="gs-co-n">2</span><span class="gs-co-lt"><span class="gs-co-lname">Value of information</span><span class="gs-co-lshort">what a new overpass or a ground survey is worth before it is made</span></span><span class="gs-co-lneeds">builds on 1</span></a>
<a class="gs-co-layer gs-co-pro" href="#course-decisions-ch3"><span class="gs-co-n">3</span><span class="gs-co-lt"><span class="gs-co-lname">Sequential decisions and tasking</span><span class="gs-co-lshort">bandits, adaptive sampling and expected free energy</span></span><span class="gs-co-lneeds">builds on 2</span></a>
<a class="gs-co-layer gs-co-pro" href="#course-decisions-ch4"><span class="gs-co-n">4</span><span class="gs-co-lt"><span class="gs-co-lname">Robust decisions (elective)</span><span class="gs-co-lshort">minimax regret when the probabilities themselves are disputed</span></span><span class="gs-co-lneeds">builds on 1</span></a>
<a class="gs-co-layer gs-co-dif" href="#course-decisions-ch5"><span class="gs-co-n">5</span><span class="gs-co-lt"><span class="gs-co-lname">Pareto fronts revisited</span><span class="gs-co-lshort">the engineering trade study, now with objectives people disagree about</span></span><span class="gs-co-lneeds">builds on 1</span></a>
<a class="gs-co-layer gs-co-dif" href="#course-decisions-ch6"><span class="gs-co-n">6</span><span class="gs-co-lt"><span class="gs-co-lname">Cost–benefit and abatement curves</span><span class="gs-co-lshort">opportunity cost, marginal abatement cost, cost per tonne avoided</span></span><span class="gs-co-lneeds">builds on 1</span></a>
<a class="gs-co-layer gs-co-dif" href="#course-decisions-ch7"><span class="gs-co-n">7</span><span class="gs-co-lt"><span class="gs-co-lname">Time and discounting</span><span class="gs-co-lshort">discount rates, and why methane's short lifetime changes the answer</span></span><span class="gs-co-lneeds">builds on 6</span></a>
<a class="gs-co-layer gs-co-dif" href="#course-decisions-ch8"><span class="gs-co-n">8</span><span class="gs-co-lt"><span class="gs-co-lname">Whose objective?</span><span class="gs-co-lshort">efficiency against equity, Arrow's theorem and the ethics of disclosure</span></span><span class="gs-co-lneeds">builds on 5</span></a>
<a class="gs-co-layer gs-co-cov" href="#course-decisions-ch9"><span class="gs-co-n">9</span><span class="gs-co-lt"><span class="gs-co-lname">Externalities and the social cost of methane</span><span class="gs-co-lshort">why a leak is a cost the operator does not pay, and the number that prices it</span></span><span class="gs-co-lneeds">builds on 6, 7</span></a>
<a class="gs-co-layer gs-co-cov" href="#course-decisions-ch10"><span class="gs-co-n">10</span><span class="gs-co-lt"><span class="gs-co-lname">Valuing damages and ecosystem services</span><span class="gs-co-lshort">damage functions, revealed and stated preference</span></span><span class="gs-co-lneeds">builds on 9</span></a>
<a class="gs-co-layer gs-co-cov" href="#course-decisions-ch11"><span class="gs-co-n">11</span><span class="gs-co-lt"><span class="gs-co-lname">Risk, insurance and catastrophe models</span><span class="gs-co-lshort">hazard × exposure × vulnerability; parametric insurance on a satellite index</span></span><span class="gs-co-lneeds">builds on 9</span></a>
<a class="gs-co-layer gs-co-cov" href="#course-decisions-ch12"><span class="gs-co-n">12</span><span class="gs-co-lt"><span class="gs-co-lname">Integrated assessment (elective)</span><span class="gs-co-lshort">how DICE-style models chain the energy balance to damages and policy</span></span><span class="gs-co-lneeds">builds on 7, 9</span></a>
<a class="gs-co-layer gs-co-lin" href="#course-decisions-ch13"><span class="gs-co-n">13</span><span class="gs-co-lt"><span class="gs-co-lname">Games and equilibria</span><span class="gs-co-lshort">Nash equilibria, repeated games and reputation</span></span><span class="gs-co-lneeds">builds on 1</span></a>
<a class="gs-co-layer gs-co-lin" href="#course-decisions-ch14"><span class="gs-co-n">14</span><span class="gs-co-lt"><span class="gs-co-lname">Principal–agent and monitoring</span><span class="gs-co-lshort">hidden action, monitoring cost, and how coverage changes the incentive</span></span><span class="gs-co-lneeds">builds on 13</span></a>
<a class="gs-co-layer gs-co-lin" href="#course-decisions-ch15"><span class="gs-co-n">15</span><span class="gs-co-lt"><span class="gs-co-lname">Goodhart's law</span><span class="gs-co-lshort">when a reported inventory becomes the target</span></span><span class="gs-co-lneeds">builds on 14</span></a>
<a class="gs-co-layer gs-co-lin" href="#course-decisions-ch16"><span class="gs-co-n">16</span><span class="gs-co-lt"><span class="gs-co-lname">Mechanism design</span><span class="gs-co-lshort">incentive-compatible reporting: tiers that reward measurement over emission factors</span></span><span class="gs-co-lneeds">builds on 14, 15</span></a>
<a class="gs-co-layer gs-co-int" href="#course-decisions-ch17"><span class="gs-co-n">17</span><span class="gs-co-lt"><span class="gs-co-lname">Prices as information (elective)</span><span class="gs-co-lshort">how a price aggregates what no single agent knows</span></span><span class="gs-co-lneeds">builds on 6</span></a>
<a class="gs-co-layer gs-co-int" href="#course-decisions-ch18"><span class="gs-co-n">18</span><span class="gs-co-lt"><span class="gs-co-lname">Carbon and methane markets</span><span class="gs-co-lshort">offsets, additionality, integrity and independent measurement</span></span><span class="gs-co-lneeds">builds on 6</span></a>
<a class="gs-co-layer gs-co-int" href="#course-decisions-ch19"><span class="gs-co-n">19</span><span class="gs-co-lt"><span class="gs-co-lname">Measurement, reporting and verification</span><span class="gs-co-lshort">MRV systems as institutions, and where satellites sit in them</span></span><span class="gs-co-lneeds">builds on 16</span></a>
<a class="gs-co-layer gs-co-int" href="#course-decisions-ch20"><span class="gs-co-n">20</span><span class="gs-co-lt"><span class="gs-co-lname">Commons, collective action and public goods (elective)</span><span class="gs-co-lshort">the atmosphere as a commons; why open monitoring is under-provided</span></span><span class="gs-co-lneeds">builds on 13</span></a>
<a class="gs-co-layer gs-co-par" href="#course-decisions-ch21"><span class="gs-co-n">21</span><span class="gs-co-lt"><span class="gs-co-lname">Thresholds and false alarms</span><span class="gs-co-lshort">the ROC curve as a decision: an operating point from the cost of each error</span></span><span class="gs-co-lneeds">builds on 1</span></a>
<a class="gs-co-layer gs-co-par" href="#course-decisions-ch22"><span class="gs-co-n">22</span><span class="gs-co-lt"><span class="gs-co-lname">Uncertainty for decision-makers</span><span class="gs-co-lshort">intervals, probabilities and scenarios a non-specialist acts on correctly</span></span><span class="gs-co-lneeds">builds on 1, 21</span></a>
<a class="gs-co-layer gs-co-par" href="#course-decisions-ch23"><span class="gs-co-n">23</span><span class="gs-co-lt"><span class="gs-co-lname">Transparency and its effects (elective)</span><span class="gs-co-lshort">what publishing detections does to behaviour, for better and worse</span></span><span class="gs-co-lneeds">builds on 15, 21</span></a>
<a class="gs-co-layer gs-co-cap" href="#course-decisions-capstone"><span class="gs-co-n">C</span><span class="gs-co-lt"><span class="gs-co-lname">A notification policy for the Permian</span><span class="gs-co-lshort">threshold, tasking and reporting incentive, valued</span></span><span class="gs-co-lneeds">builds on every part</span></a>
</div>

<div class="gs-legend" aria-label="Parts">
<div><span class="gs-chip gs-co-pro"></span><span class="gs-who">Part I · Deciding under uncertainty</span></div>
<div><span class="gs-chip gs-co-dif"></span><span class="gs-who">Part II · Choosing among objectives</span></div>
<div><span class="gs-chip gs-co-cov"></span><span class="gs-who">Part III · Valuing the environment and its risks</span></div>
<div><span class="gs-chip gs-co-lin"></span><span class="gs-who">Part IV · Strategic agents</span></div>
<div><span class="gs-chip gs-co-int"></span><span class="gs-who">Part V · Markets and institutions</span></div>
<div><span class="gs-chip gs-co-par"></span><span class="gs-who">Part VI · Acting on alerts</span></div>
<div><span class="gs-chip gs-co-cap"></span><span class="gs-who">Capstone</span></div>
</div>

:::{div}
:class: gs-figcap
The chapters and the capstone in reading order, coloured by part; the right-hand column names the chapters each one builds on.
:::
::::

(course-decisions-chain)=
## The chain

The course goes from one decision-maker facing an uncertain world to many agents with their own incentives, and ends where a detection becomes an alert; each box is one part, with the chapters that teach it.

(fig-course-decisions-chain)=
:::::{div}
:class: gs-figure

::::{div}
:class: gs-flow gs-co-chain

:::{div}
:class: gs-step gs-co-step gs-co-pro
{span .gs-name}`Deciding under uncertainty` {span .gs-lvl}`ch. 0–4` {span .gs-q}`one decision-maker: loss, value of information, tasking`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-dif
{span .gs-name}`Choosing among objectives` {span .gs-lvl}`ch. 5–8` {span .gs-q}`several objectives, costs, time, and whose values`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-cov
{span .gs-name}`Valuing the environment and its risks` {span .gs-lvl}`ch. 9–12` {span .gs-q}`what a tonne, a heatwave and a risk are worth`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-lin
{span .gs-name}`Strategic agents` {span .gs-lvl}`ch. 13–16` {span .gs-q}`people who respond to the rules: games, contracts, Goodhart, design`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-int
{span .gs-name}`Markets and institutions` {span .gs-lvl}`ch. 17–20` {span .gs-q}`prices, markets, verification and the commons`
:::

<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-par
{span .gs-name}`Acting on alerts` {span .gs-lvl}`ch. 21–23` {span .gs-q}`thresholds, honest uncertainty, and the effect of publishing`
:::

<div class="gs-arrow"></div>
<div class="gs-co-handover">and then the policy is served and its effect measured</div>
<div class="gs-arrow"></div>

:::{div}
:class: gs-step gs-co-step gs-co-comp gs-step-dashed
{span .gs-name}`Then served, and evaluated` {span .gs-lvl}`geo-apps and serving · evidence and attribution` {span .gs-q}`watchlists and alerts as policy; did the policy work? (the evidence course's Part V)`
:::
::::

:::{div}
:class: gs-figcap
Each box is one part of the course, coloured as in the contents and labelled with its chapters.
The dashed box is where this course hands over.
:::
:::::

(course-decisions-how-to-read)=
## How to read a chapter

Every chapter below has the same parts: a heading line (core or *elective*, its gist and the {term}`stages <stage>` it serves), its route, a lead, a plain-words box, the chapters it builds on, its concepts, trade-offs, geoscience and ML uses, a folded box with the toolbox, where it stands in GeoStack, the maths modules and the other courses it touches, a pitfall, and a {term}`build step` with its {term}`sketch` folded underneath.

(course-decisions-toolbox)=
## The reference toolbox

:::{table} The reference toolbox.
:label: tbl-course-decisions-toolbox
| Tool | Role | Use |
| --- | --- | --- |
| **NumPy and SciPy** | Expected losses, optimisation, linear programs | Every part. |
| **pandas** | Cost curves, scenario tables | Parts II and III. |
| **NumPyro** | Posteriors that feed decisions | Parts I and VI. |
| **nashpy** | Equilibria of two-player games | Part IV. |
| **scikit-learn** | ROC curves and operating points | Part VI. |
| **GeoStack** | The stack's own libraries | the scientific ML course's decisions chapter; geoapps for watchlists and alerts; GeoBench for scoring policies. |
:::

(course-decisions-steps)=
## Where GeoStack meets this course

:::{table} Where GeoStack meets this course.
:label: tbl-course-decisions-steps
| Part of the stack | Where | Chapters | What this course adds |
| --- | --- | --- | --- |
| decisions from posteriors | **the scientific ML course, chapter 20** | [1](#course-decisions-ch1)–[3](#course-decisions-ch3), [21](#course-decisions-ch21) | Losses that say whose costs count; tasking as sequential decisions. |
| alerts | **geoapps watchlists and alerts** | [21](#course-decisions-ch21)–[23](#course-decisions-ch23) | The threshold as a policy, and what publishing does to behaviour. |
| the analyse phase | **the methane and land-extremes campaigns** | [9](#course-decisions-ch9)–[11](#course-decisions-ch11), [19](#course-decisions-ch19) | Valuation, risk and verification. |
| No home yet | **valuation, games, mechanism design** | [9](#course-decisions-ch9)–[16](#course-decisions-ch16) | The economics the analyse phase needs and the stack does not carry. |
:::

(course-decisions-trad)=
## From a traditional course to our chapters

:::{table} From a traditional course to our chapters.
:label: tbl-course-decisions-trad
| Traditional topic | Here | Free resource |
| --- | --- | --- |
| Decision theory and value of information | [1](#course-decisions-ch1)–[4](#course-decisions-ch4) | [Kochenderfer, Wheeler and Wray, Algorithms for Decision Making](https://algorithmsbook.com/) |
| Multi-objective and cost–benefit analysis | [5](#course-decisions-ch5)–[7](#course-decisions-ch7) | [HM Treasury, The Green Book](https://www.gov.uk/government/publications/the-green-book-appraisal-and-evaluation-in-central-government) |
| Social choice and welfare | [8](#course-decisions-ch8) | [Stanford Encyclopedia of Philosophy, Social Choice Theory](https://plato.stanford.edu/entries/social-choice/) |
| Environmental economics and valuation | [9](#course-decisions-ch9), [10](#course-decisions-ch10) | [US EPA, Guidelines for Preparing Economic Analyses](https://www.epa.gov/environmental-economics/guidelines-preparing-economic-analyses) |
| Catastrophe risk and insurance | [11](#course-decisions-ch11) | [IPCC AR6 WG2, chapter 17](https://www.ipcc.ch/report/ar6/wg2/chapter/chapter-17/) |
| Integrated assessment | [12](#course-decisions-ch12) | [Nordhaus, the DICE model](https://williamnordhaus.com/dicerice-models) |
| Game theory | [13](#course-decisions-ch13), [20](#course-decisions-ch20) | [Osborne and Rubinstein, A Course in Game Theory](https://arielrubinstein.tau.ac.il/books.html) |
| Contracts and mechanism design | [14](#course-decisions-ch14)–[16](#course-decisions-ch16) | [Nisan et al., Algorithmic Game Theory](https://www.cs.cmu.edu/~sandholm/cs15-892F13/algorithmic-game-theory.pdf) |
| Markets and institutions | [17](#course-decisions-ch17)–[20](#course-decisions-ch20) | [Ostrom, Governing the Commons](https://doi.org/10.1017/CBO9780511807763) |
| Signal detection and warnings | [21](#course-decisions-ch21), [22](#course-decisions-ch22) | [Fischhoff and Davis, Communicating scientific uncertainty (PNAS, 2014)](https://doi.org/10.1073/pnas.1317504111) |
:::

(course-decisions-code-conventions)=
## Code conventions

Each card's sketch is its build step on the running example: a paragraph defining every symbol, a shapes header, then above each line the equation it computes in Unicode with its units in brackets and the shape it produces. Money is in US dollars; emissions in tonnes of methane (t CH₄) unless the sketch says otherwise. Every cost, price and probability is illustrative, chosen to make the arithmetic clear, and none is an estimate for policy. Helpers the sketches name are left for the student to write. Nothing has been run. `[–]` marks a dimensionless quantity.

```{code-block} python
:caption: The imports every sketch assumes.
import itertools

import nashpy
import numpy as np
import pandas as pd
from scipy import optimize, stats
from sklearn.metrics import roc_curve
```

(course-decisions-part-1)=
## Part I · Deciding under uncertainty

One decision-maker, an uncertain world, and a choice. The expected loss picks the action; the value of information says whether to look again first; sequential decisions say where to look.

**TL;DR.** A decision needs three things: the actions, what is uncertain, and what each mistake costs. Weigh the costs by the probabilities and pick the cheapest action. Before acting, ask what another look would be worth; if more than it costs, look. When there are many places to look, balance learning about new sites against revisiting the ones you know leak.

**ELI5.** Should you take an umbrella? It depends on how likely rain is and how much you hate getting wet compared with carrying it. And if you could check the sky first, how much would that be worth?

(course-decisions-ch0)=
### 0 · Question first

**Core** · who decides what, by when, with which information · stages 2 · Decide

{span .gs-co-meta}`route both`

Before any optimisation, write down the decision: who makes it, which actions are open, by when, with what information, and what each outcome costs. The decision is the specification; it decides what accuracy matters and which errors are expensive.

:::{tip} In plain words
First say who has to choose, between what, and by when. Only then does it make sense to ask how good the data needs to be.
:::

Builds on
: nothing: start here

Concepts
: the decision-maker; the action set; the information set; the deadline; the loss; the decision as the specification of the measurement.

Trade-offs
: A tightly specified decision is answerable and may be the wrong one; a vague one cannot be optimised.

Geoscience
: Three Permian decisions: UNEP notifies or not within a week; a regulator inspects or not within a month; an operator repairs or not, on its own schedule.

ML
: A model's loss function is a decision specification, usually chosen for convenience; this chapter chooses it for the decision.

:::{dropdown} Toolbox, GeoStack, maths, the other courses and scales
Toolbox
: Pen and paper; a decision table.

In GeoStack
: The campaigns' analyse phase; the scientific ML course's decisions chapter.

Maths for Earth Scientists
: [8 · Measurement and Error](#course-maths-m8)

Mathematical modelling
: [0 · Question first](#course-modelling-ch0)

Scientific ML
: [20 · Decisions](#course-scientific-ml-ch20)

Evidence and attribution
: [0 · Question first](#course-evidence-ch0)

Across scales
: A detection (days), a site (months), a basin's policy (years).
:::

:::{caution} Pitfall
Optimising a detector's F1 score when the decision cares only about missed large leaks.
:::

::::{exercise} Build
:label: course-decisions-build-0
:nonumber:
Write the decision table for the three Permian decisions: decision-maker, actions, information, deadline, and the cost of each kind of mistake.
::::

::::{solution} course-decisions-build-0
:class: dropdown
Each row is one decision; the two error costs are the false alarm (acting when nothing is wrong) and the miss (not acting when something is).

```python
# Shapes: three decisions

decisions = pd.DataFrame(
    {
        "who": ["UNEP", "regulator", "operator"],
        "actions": ["notify / hold / task", "inspect / not", "repair / not"],
        "information": ["one detection, P(real)", "notifications, reports", "notice, own sensors"],
        "deadline": ["7 days", "30 days", "own schedule"],
        "false_alarm": ["credibility, analyst time", "an inspection", "a crew visit"],
        "miss": ["a leak continues", "a violation unseen", "gas lost, a fine"],
    }
)
# → (3, 6) table
```
::::

(course-decisions-ch1)=
### 1 · Loss and expected utility

**Core** · loss functions, Bayes decisions and the cost of each kind of error · stages 1 · Detect, 2 · Decide

{span .gs-co-meta}`route permian`

Given a probability $p$ that a detection is real and a loss for each action in each state, the Bayes decision minimises the expected loss. For notify-or-hold, that is a threshold on $p$ set by the ratio of the two error costs. Expected utility says the same thing in gains; risk aversion bends it.

:::{tip} In plain words
If missing a leak costs ten times more than a false alarm, notify even when you are only one-in-ten sure.
:::

Builds on
: [0 · Question first](#course-decisions-ch0)

Concepts
: states, actions and losses; expected loss; the Bayes decision; the threshold $p^\ast = c_{FA} / (c_{FA} + c_{M})$; utility and risk aversion; calibrated probabilities as a precondition.

Trade-offs
: A threshold from costs is optimal only if the probabilities are calibrated; with miscalibrated ones, a lower threshold can be worse than a higher one.

Geoscience
: With a false alarm costing about \$5,000 of analyst and operator time and a missed 200 kg h⁻¹ leak over a month costing about 144 t of methane, the threshold sits at a small probability.

ML
: Classifier thresholds are Bayes decisions with implicit costs; choosing 0.5 assumes the two errors cost the same.

:::{dropdown} Toolbox, GeoStack, maths, the other courses and scales
Toolbox
: NumPy.

In GeoStack
: The scientific ML course's decisions chapter has the Bayes decision.

Maths for Earth Scientists
: [8 · Measurement and Error](#course-maths-m8); [15 · Randomness, Hazard and Space](#course-maths-m15)

Scientific ML
: [18 · Calibration](#course-scientific-ml-ch18); [20 · Decisions](#course-scientific-ml-ch20)

Across scales
: One detection; a season of detections under one threshold.
:::

:::{caution} Pitfall
Thresholding an uncalibrated score: the threshold is right and the probabilities it is applied to are not.
:::

::::{exercise} Build
:label: course-decisions-build-1
:nonumber:
Compute the notify threshold for a Permian detection from the cost of a false alarm and of a missed month of a 200 kg h⁻¹ leak valued at an illustrative social cost of methane.
::::

::::{solution} course-decisions-build-1
:class: dropdown
c_FA is the false-alarm cost, c_M the cost of a miss: the leak's mass over a month times the social cost SC. Notify when p c_M > (1 − p) c_FA.

```python
# Shapes: scalars

rate, hours = 200.0, 720.0
social_cost = 1500.0
false_alarm = 5_000.0
# → [kg h⁻¹], [h], [USD per t], [USD]

# c_M = Q · Δt · SC   [USD]
miss = rate * hours / 1000.0 * social_cost
# → (), 144 t × SC

# p* = c_FA / (c_FA + c_M)   [–]
threshold = false_alarm / (false_alarm + miss)
# → (), about 0.02
```
::::

(course-decisions-ch2)=
### 2 · Value of information

**Core** · what a new overpass or a ground survey is worth before it is made · stages 2 · Decide, 3 · Task

{span .gs-co-meta}`route permian`

Another observation is worth what it changes about the decision. The expected value of perfect information bounds what any observation can be worth; a preposterior analysis gives the value of a real, noisy one: the expected loss deciding now, minus the expected loss after seeing the observation and deciding then. Look again only if that difference beats the observation's cost.

:::{tip} In plain words
A second look is only worth something if it might change what you do. If you would notify whatever it showed, do not bother looking.
:::

Builds on
: [1 · Loss and expected utility](#course-decisions-ch1)

Concepts
: the expected value of perfect information (EVPI); the expected value of sample information (EVSI); preposterior analysis; information that cannot change the decision is worth nothing.

Trade-offs
: Waiting for information has a cost beyond the observation: the leak continues while you wait.

Geoscience
: A detection at p = 0.4: is a follow-up overpass in three days, with a known detection probability and false-alarm rate, worth three more days of a possible leak?

ML
: Active learning picks the label with the highest value of information for the model; here the value is for the decision.

:::{dropdown} Toolbox, GeoStack, maths, the other courses and scales
Toolbox
: NumPy.

In GeoStack
: No home yet; the algorithms course's chapter on choosing what to observe has the scheduling.

Maths for Earth Scientists
: [8 · Measurement and Error](#course-maths-m8); [15 · Randomness, Hazard and Space](#course-maths-m15)

Algorithms
: [16 · Choosing what to observe: scheduling and placement](#course-algorithms-ch16)

Scientific ML
: [20 · Decisions](#course-scientific-ml-ch20)

Across scales
: One follow-up; a season's tasking budget.
:::

:::{caution} Pitfall
Valuing information by how much it reduces uncertainty rather than by how much it improves the decision.
:::

::::{exercise} Build
:label: course-decisions-build-2
:nonumber:
Compute the value of a follow-up overpass with a 0.8 detection probability and a 0.05 false-alarm rate for a detection at p = 0.4, net of three days of possible leak.
::::

::::{solution} course-decisions-build-2
:class: dropdown
p is the prior probability the leak is real; the follow-up says yes with probability P(yes | real) = 0.8 and P(yes | not) = 0.05; after it, p is updated by Bayes' rule and the decision remade.

```python
# Shapes: scalars

prior, pod, far = 0.4, 0.8, 0.05
miss, false_alarm = 216_000.0, 5_000.0
delay = 3 * 24 * 0.2 * 1500.0
# → [–], [–], [–], [USD], [USD], [USD]: 3 days of a 200 kg h⁻¹ leak

def best_loss(p):
    # min(notify: (1 − p) c_FA, hold: p c_M)   [USD]
    return min((1 - p) * false_alarm, p * miss)

now = best_loss(prior)
# P(yes) = p · POD + (1 − p) · FAR   [–]
p_yes = prior * pod + (1 - prior) * far
post_yes = prior * pod / p_yes
post_no = prior * (1 - pod) / (1 - p_yes)
# 𝔼[loss after looking] = P(yes) L(p | yes) + P(no) L(p | no) + delay × p   [USD]
later = p_yes * best_loss(post_yes) + (1 - p_yes) * best_loss(post_no) + prior * delay
value = now - later
# → (): positive means look again
```
::::

(course-decisions-ch3)=
### 3 · Sequential decisions and tasking

**Core** · bandits, adaptive sampling and expected free energy · stages 3 · Task

{span .gs-co-meta}`route permian`

With a budget of overpasses and thousands of sites, every observation is a choice between revisiting a known emitter (pragmatic value: confirming and notifying) and looking at a site rarely seen (epistemic value: learning where leaks are). Bandit algorithms balance the two; expected free energy writes both as one objective, the expected information gain plus the expected preference for outcomes.

:::{tip} In plain words
You have a few looks a day. Keep checking the leakers you know, or look somewhere new that might be worse? A good rule does a bit of both, and gets smarter as it learns.
:::

Builds on
: [2 · Value of information](#course-decisions-ch2)

Concepts
: multi-armed bandits; exploration against exploitation; Thompson sampling and upper confidence bounds; regret; expected free energy as epistemic plus pragmatic value; budgets and revisit constraints.

Trade-offs
: Pure exploitation finds known leakers again; pure exploration learns about everywhere and notifies nothing.

Geoscience
: Tasking a high-resolution satellite over Permian sites with Beta posteriors on persistence: Thompson sampling picks sites by a draw from each posterior.

ML
: Bayesian optimisation and active learning are the same trade-off; expected free energy is the active-inference version.

:::{dropdown} Toolbox, GeoStack, maths, the other courses and scales
Toolbox
: NumPy for Thompson sampling.

In GeoStack
: No home yet; the algorithms course's scheduling chapter places the overpasses.

Maths for Earth Scientists
: [15 · Randomness, Hazard and Space](#course-maths-m15)

Algorithms
: [16 · Choosing what to observe: scheduling and placement](#course-algorithms-ch16)

Scientific ML
: [20 · Decisions](#course-scientific-ml-ch20); [21 · Learning as a change in uncertainty](#course-scientific-ml-ch21); [22 · Free energy and active inference](#course-scientific-ml-ch22)

Across scales
: A day's tasking; a year's revisit plan across sensors.
:::

:::{caution} Pitfall
Revisiting only the sites already flagged, so the leak map is a map of where you looked.
:::

::::{exercise} Build
:label: course-decisions-build-3
:nonumber:
Run Thompson sampling over 500 sites with Beta posteriors on persistence for a 60-day season of 5 looks a day, and compare the leaks found with a fixed rota.
::::

::::{solution} course-decisions-build-3
:class: dropdown
Each site has a persistence p_s; its posterior is Beta(α_s, β_s), updated by each look's detection d. Each day, draw p̃_s from each posterior and look at the five largest draws.

```python
# Shapes: S = 500 sites; D = 60 days; 5 looks a day

rng = np.random.default_rng(1)
true_p = rng.beta(0.5, 4.0, 500)
alpha, beta = np.ones(500), np.ones(500)
found = 0
for day in range(60):
    # p̃_s ~ Beta(α_s, β_s)   [–]
    draws = rng.beta(alpha, beta)
    looks = np.argsort(draws)[-5:]
    # d ~ Bernoulli(p_s)
    seen = rng.uniform(size=5) < true_p[looks]
    # α += d, β += 1 − d
    alpha[looks] += seen
    beta[looks] += 1 - seen
    found += seen.sum()
# → (): detections in the season
```
::::

(course-decisions-ch4)=
### 4 · Robust decisions

*Elective* · minimax regret when the probabilities themselves are disputed · stages 2 · Decide

{span .gs-co-meta}`route both`

When experts disagree about the probabilities, an expected-loss decision depends on whose numbers are used. Robust decision-making asks which action does acceptably across all plausible scenarios: minimax regret picks the action whose worst shortfall from the best choice in each scenario is smallest.

:::{tip} In plain words
If you cannot agree on the odds, pick the option you would regret least, whichever story turns out to be true.
:::

Builds on
: [1 · Loss and expected utility](#course-decisions-ch1)

Concepts
: deep uncertainty; scenarios instead of a prior; regret; minimax regret; robust satisficing; when a prior is worth defending instead.

Trade-offs
: A robust choice is defensible to everyone and optimal for no one.

Geoscience
: Three scenarios for the operator response rate after notification (10 %, 40 %, 70 %) and three notification thresholds.

ML
: Distributionally robust optimisation is the same idea for training under shift.

:::{dropdown} Toolbox, GeoStack, maths, the other courses and scales
Toolbox
: NumPy.

In GeoStack
: No home yet.

Maths for Earth Scientists
: [8 · Measurement and Error](#course-maths-m8)

Scientific ML
: [17 · Shift and generalisation](#course-scientific-ml-ch17)

Across scales
: A policy over a decade, where the scenarios matter most.
:::

:::{caution} Pitfall
Minimax on losses rather than regret: it always picks the most cautious action.
:::

::::{exercise} Build
:label: course-decisions-build-4
:nonumber:
Build the regret table of three thresholds under three response-rate scenarios and pick the minimax-regret threshold.
::::

::::{solution} course-decisions-build-4
:class: dropdown
L[a, s] is the loss of action a in scenario s; regret R[a, s] = L[a, s] − min_a L[a, s].

```python
# Shapes: A = 3 thresholds; S = 3 scenarios

loss = np.array([
    [120.0, 80.0, 60.0],
    [100.0, 90.0, 85.0],
    [150.0, 70.0, 40.0],
])
# → (A, S) [kUSD]

# R = L − min_a L   [kUSD]
regret = loss - loss.min(axis=0, keepdims=True)
# a* = argmin_a max_s R[a, s]
choice = int(np.argmin(regret.max(axis=1)))
# → ()
```
::::

(course-decisions-part-2)=
## Part II · Choosing among objectives

Real decisions have several objectives that cannot all be maximised. This part draws the trade-offs, prices them where it can, discounts them over time, and asks whose values choose among them.

**TL;DR.** More emissions avoided, fewer false alarms, lower cost: you cannot have all three at the best. The Pareto front shows which combinations are on the table. Cost–benefit analysis prices them; discounting says how much the future counts; and someone has to choose the weights, which is a question of values that no optimiser answers.

**ELI5.** You want a car that is fast, cheap and safe. No car is best at all three. Someone has to decide which matters most, and different people will decide differently.

(course-decisions-ch5)=
### 5 · Pareto fronts revisited

**Core** · the engineering trade study, now with objectives people disagree about · stages 6 · Value

{span .gs-co-meta}`route permian`

The physical engineering course draws a Pareto front between detection limit, coverage and cost. A policy has one too: emissions avoided, false alarms and analyst cost. A policy on the front cannot be improved in one objective without losing in another; choosing a point on it is where values enter.

:::{tip} In plain words
Line up every policy and throw away any that is worse on everything than some other. What is left are the real choices.
:::

Builds on
: [1 · Loss and expected utility](#course-decisions-ch1)

Concepts
: objectives and dominance; the Pareto front; scalarisation by weights; the knee; why the front is technical and the choice on it is not.

Trade-offs
: Weighted sums find only the convex part of the front; constraint methods find all of it and need a constraint per objective.

Geoscience
: Policies indexed by threshold and follow-up rule, scored on tonnes avoided and false alarms per season.

ML
: Multi-objective hyperparameter search draws the same front between accuracy, latency and cost.

:::{dropdown} Toolbox, GeoStack, maths, the other courses and scales
Toolbox
: NumPy; pymoo for larger problems.

In GeoStack
: No home yet.

Maths for Earth Scientists
: [11 · Systems and Vibrations](#course-maths-m11)

Physical systems engineering
: [24 · Trade studies](#course-physical-engineering-ch24)

Algorithms
: [20 · Optimisation algorithms](#course-algorithms-ch20)

Across scales
: A handful of policies by hand; thousands with an evolutionary search.
:::

:::{caution} Pitfall
Presenting one point on the front as "the optimum".
:::

::::{exercise} Build
:label: course-decisions-build-5
:nonumber:
Score 12 candidate policies on tonnes avoided and false alarms, and keep the non-dominated ones.
::::

::::{solution} course-decisions-build-5
:class: dropdown
Each policy has (ΔE, N_FA): emissions avoided (maximise) and false alarms (minimise). Policy i dominates j if it is no worse on both and better on one.

```python
# Shapes: P = 12 policies; 2 objectives

scores = summary[["avoided", "false_alarms"]].to_numpy()
# → (P, 2) [t, count]

def dominated(i):
    other = np.delete(scores, i, axis=0)
    no_worse = (other[:, 0] >= scores[i, 0]) & (other[:, 1] <= scores[i, 1])
    better = (other[:, 0] > scores[i, 0]) | (other[:, 1] < scores[i, 1])
    return (no_worse & better).any()

front = summary[[not dominated(i) for i in range(len(scores))]]
# → (≤ P, …)
```
::::

(course-decisions-ch6)=
### 6 · Cost–benefit and abatement curves

**Core** · opportunity cost, marginal abatement cost, cost per tonne avoided · stages 6 · Value

{span .gs-co-meta}`route permian`

Every action has an opportunity cost: what else the money, time or overpass could have bought. A marginal abatement cost curve sorts abatement options by cost per tonne and stacks their volumes; the options below the carbon price, or the social cost of methane, pay for themselves to society. Many methane options, such as fixing leaks and capturing vented gas, cost little or nothing, because the gas saved can be sold.

:::{tip} In plain words
List every way to cut methane, from cheapest per tonne to most expensive. Do the cheap ones first. Some even make money, because the saved gas can be sold.
:::

Builds on
: [1 · Loss and expected utility](#course-decisions-ch1)

Concepts
: opportunity cost and scarcity; cost per tonne avoided; marginal abatement cost curves; net-negative costs; why negative-cost options are not already done.

Trade-offs
: A curve is a snapshot: costs fall as options are used, and volumes are estimates with wide intervals.

Geoscience
: Permian options: leak detection and repair, replacing pneumatic controllers, vapour recovery on tanks, ending routine flaring; with gas at a few dollars per MMBtu, several pay back.

ML
: Ranking interventions by cost-effectiveness is a sorting problem with uncertain keys; the uncertainty decides the order near the margin.

:::{dropdown} Toolbox, GeoStack, maths, the other courses and scales
Toolbox
: pandas; matplotlib step plots.

In GeoStack
: No home yet.

Maths for Earth Scientists
: [6 · Rates of Change](#course-maths-m6)

Earth system chemistry and biology
: [13 · Methane's lifetime](#course-chemistry-biology-ch13)

Across scales
: A facility's options; a basin's; the IEA's global curve.
:::

:::{caution} Pitfall
Reading a negative-cost option as free: someone has to pay up front, and the saving goes to someone else.
:::

::::{exercise} Build
:label: course-decisions-build-6
:nonumber:
Build the marginal abatement cost curve for five illustrative Permian options and find the abatement available below a given price per tonne.
::::

::::{solution} course-decisions-build-6
:class: dropdown
Each option has a cost per tonne c and an annual volume V; the curve is the options sorted by c with V stacked.

```python
# Shapes: N = 5 options

options = pd.DataFrame(
    {
        "option": ["LDAR quarterly", "electric pneumatics", "vapour recovery", "plunger lifts", "end venting"],
        "cost_per_t": [-120.0, 40.0, -60.0, 300.0, 150.0],
        "volume_kt": [90.0, 120.0, 60.0, 30.0, 80.0],
    }
).sort_values("cost_per_t")
# → (N, 3) [USD per t], [kt yr⁻¹]

options["cumulative_kt"] = options["volume_kt"].cumsum()
# abatement with c ≤ price   [kt yr⁻¹]
price = 1500.0
available = options.loc[options.cost_per_t <= price, "volume_kt"].sum()
# → ()
```
::::

(course-decisions-ch7)=
### 7 · Time and discounting

**Core** · discount rates, and why methane's short lifetime changes the answer · stages 6 · Value

{span .gs-co-meta}`route both`

A cost or benefit in the future counts less than one today, by a discount factor $e^{-\rho t}$. The rate $\rho$ is partly an ethical choice (how much later generations count) and partly empirical (growth, returns). Methane's perturbation lifetime is about twelve years [@forster2021ar6], so most of its warming comes soon; the choice of time horizon (GWP20 against GWP100) and of discount rate moves its value against CO₂ by a factor of about three.

:::{tip} In plain words
A dollar next year is worth a bit less than a dollar today. Methane warms hard and fades in about a decade, so how you count the future changes how much cutting it seems worth.
:::

Builds on
: [6 · Cost–benefit and abatement curves](#course-decisions-ch6)

Concepts
: discounting; the Ramsey rule $\rho = \delta + \eta g$; pure time preference against growth; declining rates; global warming potentials over 20 and 100 years; the methane lifetime.

Trade-offs
: A high rate favours today's costs and short-lived gases; a low one favours the far future and long-lived gases.

Geoscience
: With IPCC AR6 values [@forster2021ar6], fossil methane's GWP is about 83 over 20 years and about 30 over 100: the same tonne avoided looks nearly three times as valuable on the shorter horizon.

ML
: The discount factor in reinforcement learning is the same object, chosen for convergence rather than ethics.

:::{dropdown} Toolbox, GeoStack, maths, the other courses and scales
Toolbox
: NumPy.

In GeoStack
: No home yet.

Maths for Earth Scientists
: [6 · Rates of Change](#course-maths-m6); [7 · Accumulation and Subsurface](#course-maths-m7)

Earth system chemistry and biology
: [13 · Methane's lifetime](#course-chemistry-biology-ch13)

Physics for Earth scientists
: [28 · Earth's energy balance](#course-physics-ch28)

Across scales
: A repair's payback in years; a policy's benefit over decades.
:::

:::{caution} Pitfall
Using one discount rate without saying it is a choice.
:::

::::{exercise} Build
:label: course-decisions-build-7
:nonumber:
Compute the present value of a stream of avoided methane damages over 50 years at discount rates of 1.5, 3 and 5 %, with damages that decay with methane's lifetime.
::::

::::{solution} course-decisions-build-7
:class: dropdown
A tonne avoided today removes a burden that decays as e^{−t/τ} with τ = 12 years; the damage it would have caused each year is proportional to the remaining burden; ρ is the discount rate.

```python
# Shapes: T = 50 years; R = 3 rates

years = np.arange(50)
tau = 12.0
annual_damage = 120.0 * np.exp(-years / tau)
# → (T,) [USD per year per tonne]

rates = np.array([0.015, 0.03, 0.05])
# PV = ∑ₜ D(t) e^{−ρ t}   [USD per tonne]
discount = np.exp(-rates[:, None] * years[None])
present_value = (annual_damage[None] * discount).sum(axis=1)
# → (R,)
```
::::

(course-decisions-ch8)=
### 8 · Whose objective?

**Core** · efficiency against equity, Arrow's theorem and the ethics of disclosure · stages 2 · Decide, 6 · Value

{span .gs-co-meta}`route both`

A loss function adds up costs, and adding them up says whose costs count and how much. Efficiency maximises the total; equity cares who bears it. Arrow's impossibility theorem shows that no rule for combining several people's rankings satisfies a few reasonable conditions at once, so every aggregation is a choice. Disclosure has its own ethics: publishing a detection names an operator, and monitoring that covers some places more than others shifts the burden.

:::{tip} In plain words
"The best policy" always means best for someone. Say who, and say how you weighed everyone else.
:::

Builds on
: [5 · Pareto fronts revisited](#course-decisions-ch5)

Concepts
: efficiency and equity; distributional weights; Pareto improvements and compensation; Arrow's theorem and Condorcet cycles; the ethics of disclosure, privacy and who gets monitored.

Trade-offs
: An explicit weight invites argument; an implicit one hides the same choice.

Geoscience
: A policy that monitors large basins well and small operators poorly is efficient per overpass and unequal in who is held to account.

ML
: Fairness constraints in ML are distributional weights; there is no definition of fairness that satisfies them all.

:::{dropdown} Toolbox, GeoStack, maths, the other courses and scales
Toolbox
: NumPy; pen and paper.

In GeoStack
: No home yet.

Maths for Earth Scientists
: [8 · Measurement and Error](#course-maths-m8)

Scientific ML
: [20 · Decisions](#course-scientific-ml-ch20)

Visualisation and communication
: [13 · Three readers](#course-visualisation-ch13)

Across scales
: Operators within a basin; countries within the global programme.
:::

:::{caution} Pitfall
Calling a weighted sum objective because the weights were set to one.
:::

::::{exercise} Build
:label: course-decisions-build-8
:nonumber:
Show a Condorcet cycle among three stakeholders' rankings of three policies, then rank the policies by a weighted sum with equity weights and with equal weights.
::::

::::{solution} course-decisions-build-8
:class: dropdown
Three stakeholders rank three policies; pairwise majority voting cycles. Then each policy's cost to each group is weighted by w_g, larger for the group least able to bear it.

```python
# Shapes: G = 3 groups; P = 3 policies

rankings = {"regulator": ["A", "B", "C"], "operators": ["B", "C", "A"], "communities": ["C", "A", "B"]}

def prefers(x, y):
    # majority prefers x to y
    return sum(r.index(x) < r.index(y) for r in rankings.values()) >= 2

cycle = prefers("A", "B") and prefers("B", "C") and prefers("C", "A")
# → True: A > B > C > A

cost = np.array([[10.0, 30.0, 20.0], [25.0, 10.0, 15.0], [5.0, 20.0, 30.0]])
weights_equal = np.ones(3)
weights_equity = np.array([1.0, 0.7, 2.0])
# W = ∑_g w_g C[g, p]   [kUSD]
ranking_equal = np.argsort(weights_equal @ cost)
ranking_equity = np.argsort(weights_equity @ cost)
# → (P,), (P,)
```
::::

(course-decisions-part-3)=
## Part III · Valuing the environment and its risks

Putting a price on what is at stake: the damage a leak does that the operator does not pay for, what an ecosystem's losses are worth, and the risk that insurers and governments carry for extremes.

**TL;DR.** A leak costs the operator only the gas; the warming it causes is a cost to everyone else, and the social cost of methane puts a number on it. Damages to fisheries and ecosystems are valued by market prices where they exist and by what people reveal or state they would pay where they do not. Risk is hazard times exposure times vulnerability; catastrophe models and parametric insurance turn a satellite index into a payout. Integrated assessment chains all of it together, and its choices are contested.

**ELI5.** If your bonfire's smoke ruins your neighbour's washing, the fire costs more than the wood. Putting a price on the smoke is how you decide whether the fire was worth it.

(course-decisions-ch9)=
### 9 · Externalities and the social cost of methane

**Core** · why a leak is a cost the operator does not pay, and the number that prices it · stages 6 · Value

{span .gs-co-meta}`route permian`

An externality is a cost imposed on others that the decision-maker does not pay. A leaking operator loses gas worth a few hundred dollars a tonne and imposes warming worth far more. A Pigouvian tax or fee equal to the marginal damage makes the operator pay it. The social cost of methane is that marginal damage: the discounted damage from one extra tonne, computed by pushing a pulse through a chain of models from emissions to burden, forcing, temperature and damages.

:::{tip} In plain words
The operator pays for the gas it loses but not for the warming. The social cost of methane is the bill for the warming, per tonne.
:::

Builds on
: [6 · Cost–benefit and abatement curves](#course-decisions-ch6); [7 · Time and discounting](#course-decisions-ch7)

Concepts
: externalities; Pigouvian pricing; marginal damage; the social cost of methane as a pulse response; its dependence on the discount rate and the damage function; fees, standards and import rules (the EU methane regulation of 2024, for one) as instruments.

Trade-offs
: A single number is easy to use and hides a chain of contested choices; a range is honest and harder to act on.

Geoscience
: Published estimates are of the order of a thousand to a few thousand US dollars per tonne; the US EPA's 2023 report gives \$1,600 per tonne (in 2020 dollars) for 2020 emissions at a 2 % discount rate [@epa2023scghg]. The sketch's number is illustrative and smaller, because its chain is simpler.

ML
: An emulator of the pulse response is how integrated models compute it fast; its error is part of the number's.

:::{dropdown} Toolbox, GeoStack, maths, the other courses and scales
Toolbox
: NumPy.

In GeoStack
: No home yet.

Maths for Earth Scientists
: [6 · Rates of Change](#course-maths-m6); [13 · Dynamic Processes](#course-maths-m13)

Earth system chemistry and biology
: [13 · Methane's lifetime](#course-chemistry-biology-ch13)

Physics for Earth scientists
: [28 · Earth's energy balance](#course-physics-ch28)

Mathematical modelling
: [3 · Budgets and conservation](#course-modelling-ch3)

Across scales
: One tonne; a facility's year; a basin's.
:::

:::{caution} Pitfall
Quoting the social cost of methane without its discount rate.
:::

::::{exercise} Build
:label: course-decisions-build-9
:nonumber:
Compute an illustrative social cost of methane: push a one-tonne pulse through an exponential burden decay, a forcing per tonne, a one-box temperature response and a quadratic damage function, and discount.
::::

::::{solution} course-decisions-build-9
:class: dropdown
ΔM(t) = e^{−t/τ} tonnes remain; ΔF = a ΔM with a the forcing per tonne (including indirect effects); the temperature response follows dΔT/dt = (λ ΔF − ΔT)/τ_T; marginal damage is 2 γ T̄ Y ΔT for damages γ T² Y on world output Y; ρ discounts. All values illustrative.

```python
# Shapes: T = 300 years

years = np.arange(300.0)
tau, forcing_per_t = 11.8, 2.0e-10
sensitivity, tau_t = 0.8, 8.0
gamma, temperature, output, rho = 0.0023, 1.3, 1.0e14, 0.02
# → [yr], [W m⁻² t⁻¹], [K (W m⁻²)⁻¹], [yr], [–], [K], [USD yr⁻¹], [yr⁻¹]

# ΔF(t) = a e^{−t/τ}   [W m⁻²]
forcing = forcing_per_t * np.exp(-years / tau)

# ΔT(t+1) = ΔT(t) + (λ ΔF − ΔT) / τ_T   [K]
warming = np.zeros(300)
for t in range(299):
    warming[t + 1] = warming[t] + (sensitivity * forcing[t] - warming[t]) / tau_t

# MD(t) = 2 γ T̄ Y ΔT(t)   [USD yr⁻¹]
damage = 2.0 * gamma * temperature * output * warming
# SC = ∑ₜ MD(t) e^{−ρ t}   [USD per t]
social_cost = (damage * np.exp(-rho * years)).sum()
# → ()
```
::::

(course-decisions-ch10)=
### 10 · Valuing damages and ecosystem services

**Core** · damage functions, revealed and stated preference · stages 6 · Value

{span .gs-co-meta}`route heatwave`

Some damages have a market price: fish not caught, aquaculture stock lost, tourists who stayed away. Others do not: a seagrass meadow's carbon, nursery habitat and coastal protection. Revealed preference infers value from behaviour (travel costs, house prices); stated preference asks (contingent valuation); benefit transfer borrows values from another study. Each has known biases, and the total is a sum of uncertain parts.

:::{tip} In plain words
Some losses come with a price tag, like fish not sold. Others do not, like a dead seagrass meadow. Economists estimate those from what people do, or from what they say they would pay.
:::

Builds on
: [9 · Externalities and the social cost of methane](#course-decisions-ch9)

Concepts
: damage functions; market and non-market values; ecosystem services; revealed preference (travel cost, hedonic pricing); stated preference (contingent valuation, choice experiments); benefit transfer; the uncertainty of a sum.

Trade-offs
: Market values are defensible and incomplete; non-market values complete the picture and are disputed.

Geoscience
: The 2022 Mediterranean marine heatwave: mass mortality of benthic species and of farmed fish, lost catch, and seagrass (Posidonia) stress, whose stored carbon can be valued at a social cost of carbon.

ML
: Benefit transfer is a regression from study features to values, with the usual extrapolation risks.

:::{dropdown} Toolbox, GeoStack, maths, the other courses and scales
Toolbox
: pandas; NumPy for Monte Carlo sums.

In GeoStack
: No home yet.

Maths for Earth Scientists
: [8 · Measurement and Error](#course-maths-m8); [15 · Randomness, Hazard and Space](#course-maths-m15)

Earth system chemistry and biology
: [21 · NPZ models](#course-chemistry-biology-ch21); [22 · Heat and ecosystems](#course-chemistry-biology-ch22)

Evidence and attribution
: [17 · Conditional attribution: holding the event fixed](#course-evidence-ch17)

Across scales
: A bay, a coast, a sea basin.
:::

:::{caution} Pitfall
Adding a lost catch and a lost habitat that supported the same catch: the same damage counted twice.
:::

::::{exercise} Build
:label: course-decisions-build-10
:nonumber:
Sum an illustrative damage estimate for the heatwave from lost catch, aquaculture mortality and seagrass carbon, each with an uncertain quantity and price, by Monte Carlo.
::::

::::{solution} course-decisions-build-10
:class: dropdown
Each component is a quantity times a unit value, both uncertain (lognormal); the total is their sum. All values illustrative.

```python
# Shapes: M = 20 000 draws; C = 3 components

rng = np.random.default_rng(2)
components = {
    # (median quantity, its log-sd, median unit value [USD], its log-sd)
    "catch_t": (4_000.0, 0.5, 3_000.0, 0.2),
    "aquaculture_t": (1_500.0, 0.6, 6_000.0, 0.2),
    "seagrass_tCO2": (200_000.0, 1.0, 190.0, 0.5),
}
draws = {
    name: rng.lognormal(np.log(q), sq, 20_000) * rng.lognormal(np.log(v), sv, 20_000)
    for name, (q, sq, v, sv) in components.items()
}
# D = ∑_c Q_c V_c   [USD]
total = sum(draws.values())
interval = np.percentile(total, [5, 50, 95])
# → (3,)
```
::::

(course-decisions-ch11)=
### 11 · Risk, insurance and catastrophe models

**Core** · hazard × exposure × vulnerability; parametric insurance on a satellite index · stages 6 · Value

{span .gs-co-meta}`route heatwave`

Risk combines a hazard's probability, what is exposed to it, and how badly the exposed things are damaged at each intensity. A catastrophe model draws many synthetic years of hazard, applies them to an exposure database through vulnerability curves, and gives an expected annual loss and a loss-exceedance curve. Parametric insurance pays when an index crosses a threshold (a satellite heat index, a marine-heatwave degree-days count), fast and without loss adjustment, at the price of basis risk: the index and the loss can disagree.

:::{tip} In plain words
Insurance against heat can pay out automatically when a satellite says it got hot enough. It is fast, but sometimes it pays when you lost little, or does not pay when you lost a lot.
:::

Builds on
: [9 · Externalities and the social cost of methane](#course-decisions-ch9)

Concepts
: hazard, exposure, vulnerability; catastrophe models; expected annual loss; the loss-exceedance curve; parametric triggers; basis risk; pricing a layer.

Trade-offs
: An indemnity policy matches the loss and pays slowly; a parametric one pays fast and carries basis risk.

Geoscience
: Spain's heat extremes from the land-extremes campaign and the Mediterranean's marine heatwaves: a parametric cover for an aquaculture farm triggered by marine-heatwave degree-days, using the evidence course's extreme-value fit for the hazard.

ML
: A learned index can cut basis risk; it must also be explainable to a policyholder.

:::{dropdown} Toolbox, GeoStack, maths, the other courses and scales
Toolbox
: NumPy; SciPy for the hazard distribution.

In GeoStack
: The land-extremes campaign's analyse phase.

Maths for Earth Scientists
: [15 · Randomness, Hazard and Space](#course-maths-m15)

Evidence and attribution
: [16 · Extremes for attribution](#course-evidence-ch16)

Scientific ML
: [6 · Beyond the Gaussian](#course-scientific-ml-ch6)

Visualisation and communication
: [7 · Extremes on display](#course-visualisation-ch7)

Across scales
: A farm, a region's portfolio, a national pool.
:::

:::{caution} Pitfall
Pricing from a hazard fitted to the past in a warming climate: the hazard of the next ten years is not the record's.
:::

::::{exercise} Build
:label: course-decisions-build-11
:nonumber:
Simulate 10,000 years of marine-heatwave degree-days from a GEV, apply a vulnerability curve to a farm's stock, and compare the expected annual loss with the payout of a parametric trigger, including its basis risk.
::::

::::{solution} course-decisions-build-11
:class: dropdown
H is the annual marine-heatwave degree-days (GEV, from the evidence course's fit); the share of stock lost is v(H) = 1 − e^{−H/h₀}; the parametric payout is a fixed sum when H exceeds a trigger.

```python
# Shapes: Y = 10 000 simulated years

hazard = stats.genextreme.rvs(c=-0.1, loc=30.0, scale=12.0, size=10_000, random_state=3)
hazard = np.clip(hazard, 0.0, None)
stock_value = 2.0e6
# → (Y,) [°C day], () [USD]

# L = V (1 − e^{−H / h₀})   [USD]
loss = stock_value * (1.0 - np.exp(-hazard / 120.0))
expected_annual_loss = loss.mean()

# parametric: pay P if H > trigger   [USD]
payout = np.where(hazard > 60.0, 400_000.0, 0.0)
# basis risk: years with a large loss and no payout
basis_risk = ((loss > 300_000.0) & (payout == 0.0)).mean()
# → (), ()
```
::::

(course-decisions-ch12)=
### 12 · Integrated assessment

*Elective* · how DICE-style models chain the energy balance to damages and policy · stages 6 · Value

{span .gs-co-meta}`route both`

An integrated assessment model chains an economy that emits, a carbon and methane cycle, an energy balance, a damage function and a policy that abates at a cost, and finds the abatement path that maximises discounted welfare. Each link is simplified, and the answer is dominated by two contested choices: the discount rate and the shape of the damage function.

:::{tip} In plain words
Put the economy, the gases, the warming and the damage in one loop, and ask how fast to cut emissions. The answer depends mostly on how much you care about the future and how bad you think warming gets.
:::

Builds on
: [7 · Time and discounting](#course-decisions-ch7); [9 · Externalities and the social cost of methane](#course-decisions-ch9)

Concepts
: the DICE structure; welfare, consumption and abatement cost; the optimal path; the damage function's tail; why IAMs disagree; their critics.

Trade-offs
: A simple IAM is transparent and wrong in its details; a detailed one is harder to audit.

Geoscience
: The physics course's energy-balance model is the IAM's climate module; methane enters as a short-lived forcing.

ML
: Emulating an IAM's climate module with a learned operator makes policy sweeps cheap.

:::{dropdown} Toolbox, GeoStack, maths, the other courses and scales
Toolbox
: NumPy; SciPy optimize.

In GeoStack
: No home yet.

Maths for Earth Scientists
: [6 · Rates of Change](#course-maths-m6); [13 · Dynamic Processes](#course-maths-m13)

Physics for Earth scientists
: [28 · Earth's energy balance](#course-physics-ch28)

Numerical methods
: [25 · Optimisation](#course-numerical-methods-ch25)

Across scales
: Global, decadal; regional IAMs split the damage.
:::

:::{caution} Pitfall
Reporting an IAM's optimal carbon price as a scientific result rather than a function of its assumptions.
:::

::::{exercise} Build
:label: course-decisions-build-12
:nonumber:
Optimise a constant abatement fraction in a ten-period toy IAM with warming proportional to cumulative emissions, a quadratic damage function and a convex abatement cost, under two discount rates.
::::

::::{solution} course-decisions-build-12
:class: dropdown
μ is the abatement fraction; emissions E = (1 − μ) E₀ with E₀ = 40 Gt CO₂-eq a year; warming grows by κ per unit of cumulative emissions; output net of damage and abatement cost is Y (1 − γ T²) − c μ² Y; welfare is the discounted log of it.

```python
# Shapes: T = 10 decades

def welfare(mu, rho):
    temp, total = 1.2, 0.0
    for t in range(10):
        # ΔT per decade = κ (1 − μ) E₀, warming in proportion to cumulative emissions   [K]
        temp += 0.005 * (1.0 - mu) * 40.0
        # net = Y (1 − γ T² − c μ²)   [USD yr⁻¹]
        net = 1.0e14 * (1.0 - 0.0023 * temp**2 - 0.03 * mu**2)
        total += np.exp(-rho * 10 * t) * np.log(net)
    return total
# → ()

best = {
    rho: optimize.minimize_scalar(lambda m: -welfare(m, rho), bounds=(0.0, 1.0), method="bounded").x
    for rho in [0.015, 0.05]
}
# → two abatement fractions
```
::::

(course-decisions-part-4)=
## Part IV · Strategic agents

Once operators know they are watched, they respond. Game theory predicts how; principal–agent models say what monitoring changes; Goodhart's law says what happens to a metric that becomes a target; mechanism design writes rules under which honesty is the best strategy.

**TL;DR.** An operator is not a leak; it decides. Model the operator and the monitor as players in a game and you can predict what each will do. Monitoring changes an operator's incentive to repair by making a leak likelier to be seen. A reported number that becomes a target stops measuring what it did. The fix is to design the rules so that telling the truth, and measuring rather than guessing, is the operator's best move.

**ELI5.** If the teacher only checks homework on Fridays, homework gets done on Thursdays. If you want it done every day, check at random, and make honesty cheaper than cheating.

(course-decisions-ch13)=
### 13 · Games and equilibria

**Core** · Nash equilibria, repeated games and reputation · stages 4 · Respond

{span .gs-co-meta}`route permian`

An operator choosing whether to repair and a monitor choosing whether to look are playing a game: each's best move depends on the other's. A Nash equilibrium is a pair of strategies from which neither gains by changing alone; in an inspection game it is usually mixed, with each side randomising. Repeated play adds reputation: an operator seen to repair quickly is watched less.

:::{tip} In plain words
If the operator always repairs, the monitor need not look; if the monitor never looks, the operator need not repair. The stable answer is that each does it some of the time, and the odds are set by the costs.
:::

Builds on
: [1 · Loss and expected utility](#course-decisions-ch1)

Concepts
: players, strategies and payoffs; best responses; pure and mixed Nash equilibria; the inspection game; repeated games, reputation and the folk theorem.

Trade-offs
: An equilibrium predicts behaviour if the players are rational and know the payoffs; real operators may be neither, which is why the evidence course measures behaviour.

Geoscience
: The inspection game between an operator (repair or not, at a cost) and a monitor (task an overpass or not, at a cost), with a penalty when a leak is seen.

ML
: Adversarial training is a two-player game; its equilibria are the same objects.

:::{dropdown} Toolbox, GeoStack, maths, the other courses and scales
Toolbox
: nashpy; NumPy.

In GeoStack
: No home yet.

Maths for Earth Scientists
: [11 · Systems and Vibrations](#course-maths-m11)

Scientific ML
: [20 · Decisions](#course-scientific-ml-ch20)

Across scales
: One operator and one monitor; many operators sharing a monitor's budget.
:::

:::{caution} Pitfall
Expecting a bigger fine to raise the repair rate in an inspection game: in the mixed equilibrium it lowers how often the monitor needs to look instead.
:::

::::{exercise} Build
:label: course-decisions-build-13
:nonumber:
Solve the inspection game between an operator and a monitor for its mixed equilibrium, and show that raising the penalty changes how often the monitor looks, not how often the operator repairs.
::::

::::{solution} course-decisions-build-13
:class: dropdown
The operator's payoffs A and the monitor's B are 2 × 2 (rows: repair, leak; columns: look, skip). c_r is the repair cost, F the penalty when a leak is seen, c_l the look cost, g the monitor's gain from catching a leak.

```python
# Shapes: 2 × 2 payoffs

def inspection(repair_cost=20.0, penalty=100.0, look_cost=5.0, catch_gain=30.0):
    # operator: rows repair / leak; columns look / skip   [kUSD]
    operator = np.array([[-repair_cost, -repair_cost], [-penalty, 0.0]])
    # monitor: −c_l to look; +g if it catches a leak   [kUSD]
    monitor = np.array([[-look_cost, 0.0], [catch_gain - look_cost, -catch_gain]])
    game = nashpy.Game(operator, monitor)
    return next(game.support_enumeration())
# → (2,), (2,): mixed strategies

# the operator mixes to keep the monitor indifferent, so its repair rate is set by the monitor's payoffs
repair_prob = {f: inspection(penalty=f)[0][0] for f in [50.0, 100.0, 200.0]}
# the monitor mixes to keep the operator indifferent: P(look) = c_r / F
look_prob = {f: inspection(penalty=f)[1][0] for f in [50.0, 100.0, 200.0]}
# → the same repair rate three times; the look rate falls as F rises
```
::::

(course-decisions-ch14)=
### 14 · Principal–agent and monitoring

**Core** · hidden action, monitoring cost, and how coverage changes the incentive · stages 4 · Respond

{span .gs-co-meta}`route permian`

A regulator (the principal) wants operators (agents) to repair leaks, but cannot see their effort. The operator chooses effort to minimise its own expected cost: the cost of effort plus the chance of being caught times the penalty. Satellite coverage raises that chance, so it raises the effort the operator chooses without any new rule; the regulator's question is how much coverage is worth.

:::{tip} In plain words
You cannot see whether the operator is checking its pipes. But the more often a satellite might spot a leak, the more it pays the operator to check, all by itself.
:::

Builds on
: [13 · Games and equilibria](#course-decisions-ch13)

Concepts
: hidden action and moral hazard; the agent's best response; detection probability as a policy lever; the cost of monitoring; incentive and participation constraints.

Trade-offs
: More coverage raises effort and costs the monitor; a higher penalty raises effort for free and may be politically impossible.

Geoscience
: An operator's leak rate falls with repair effort; the probability that a leak is seen in a month rises with overpass count, detection limit and cloud; Permian coverage from several sensors changes both.

ML
: A model deployed to detect gaming creates a principal–agent problem with the people it watches.

:::{dropdown} Toolbox, GeoStack, maths, the other courses and scales
Toolbox
: NumPy; SciPy optimize.

In GeoStack
: No home yet; the physical engineering course's detection limit sets the probability of being seen.

Maths for Earth Scientists
: [6 · Rates of Change](#course-maths-m6); [15 · Randomness, Hazard and Space](#course-maths-m15)

Physical systems engineering
: [0 · Requirements first](#course-physical-engineering-ch0)

Evidence and attribution
: [26 · Selection by detection](#course-evidence-ch26)

Across scales
: One operator's effort; a basin's average response.
:::

:::{caution} Pitfall
Assuming effort responds to coverage the operator does not know about.
:::

::::{exercise} Build
:label: course-decisions-build-14
:nonumber:
Find the operator's cost-minimising repair effort as a function of monthly detection probability, and the resulting expected emissions.
::::

::::{solution} course-decisions-build-14
:class: dropdown
e is effort (repairs per month, scaled 0 to 1); the leak probability is ℓ(e) = 0.5 e^{−3e}; effort costs c e²; a leak is seen with probability π and fined F. The operator minimises c e² + π ℓ(e) F.

```python
# Shapes: Π = 6 coverage levels

def best_effort(seen_prob, cost=40.0, fine=500.0):
    # min_e c e² + π ℓ(e) F, with ℓ(e) = 0.5 e^{−3e}   [kUSD]
    objective = lambda e: cost * e**2 + seen_prob * 0.5 * np.exp(-3.0 * e) * fine
    return optimize.minimize_scalar(objective, bounds=(0.0, 1.0), method="bounded").x
# → ()

coverage = np.array([0.05, 0.1, 0.2, 0.4, 0.6, 0.8])
effort = np.array([best_effort(p) for p in coverage])
# 𝔼[leak] = ℓ(e*)   [–]
leak_prob = 0.5 * np.exp(-3.0 * effort)
# → (Π,), (Π,)
```
::::

(course-decisions-ch15)=
### 15 · Goodhart's law

**Core** · when a reported inventory becomes the target · stages 4 · Respond, 5 · Verify

{span .gs-co-meta}`route permian`

"When a measure becomes a target, it ceases to be a good measure." Reported inventories built from emission factors can be lowered by changing the factors, the counting or the timing, without the atmosphere noticing. Independent measurement is the defence: when reported and measured emissions diverge, the gap is the gaming. The evidence course's selection-by-detection chapter warns that the measurement can be gamed too, by venting when no satellite passes.

:::{tip} In plain words
If you reward a number, people will move the number, not always the thing it measured. Keep checking the thing itself.
:::

Builds on
: [14 · Principal–agent and monitoring](#course-decisions-ch14)

Concepts
: Goodhart's and Campbell's laws; proxies and targets; emission-factor inventories; measured against reported emissions; gaming the overpass schedule; why random checks help.

Trade-offs
: A cheap reported metric scales and invites gaming; an expensive measured one resists it and covers less.

Geoscience
: Inventories in many basins report a fraction of what aircraft and satellites measure; a rule that rewards the reported number widens the gap.

ML
: Reward hacking and benchmark overfitting are Goodhart's law in ML.

:::{dropdown} Toolbox, GeoStack, maths, the other courses and scales
Toolbox
: pandas.

In GeoStack
: GeoBench guards against its own Goodhart problem with held-out cards.

Maths for Earth Scientists
: [8 · Measurement and Error](#course-maths-m8)

Evidence and attribution
: [10 · Records and their seams](#course-evidence-ch10); [26 · Selection by detection](#course-evidence-ch26)

Scientific ML
: [19 · Scores and benchmarks](#course-scientific-ml-ch19)

Across scales
: A facility's report; a country's inventory under the Paris transparency framework.
:::

:::{caution} Pitfall
Validating a reported inventory against itself.
:::

::::{exercise} Build
:label: course-decisions-build-15
:nonumber:
Simulate operators who, once a reported target is set, lower their reported emissions by changing factors while measured emissions fall less, and track the reported-to-measured gap.
::::

::::{solution} course-decisions-build-15
:class: dropdown
Before the target, reported emissions R follow measured emissions M with noise; after it, operators cut R by a share g of the target gap and M by a smaller share.

```python
# Shapes: N = 200 operators; T = 8 years, target from year 4

rng = np.random.default_rng(4)
measured = np.full((200, 8), 100.0)
reported = measured * 0.6
# → (N, T) [kt yr⁻¹]
for t in range(4, 8):
    # R_t = R_{t−1} (1 − 0.12); M_t = M_{t−1} (1 − 0.03)
    reported[:, t] = reported[:, t - 1] * (1.0 - 0.12) + rng.normal(0, 2, 200)
    measured[:, t] = measured[:, t - 1] * (1.0 - 0.03) + rng.normal(0, 4, 200)

# gap = 1 − R / M   [–]
gap = 1.0 - reported.mean(0) / measured.mean(0)
# → (T,): rises after the target
```
::::

(course-decisions-ch16)=
### 16 · Mechanism design

**Core** · incentive-compatible reporting: tiers that reward measurement over emission factors · stages 4 · Respond, 5 · Verify

{span .gs-co-meta}`route permian`

Mechanism design works backwards: choose the rules so that agents acting in their own interest do what you want. A reporting scheme is incentive-compatible if reporting the truth minimises each operator's expected cost. Tiered schemes such as OGMP 2.0 reward measured, site-level reporting; adding a penalty when an independent measurement exceeds the report makes under-reporting a losing bet.

:::{tip} In plain words
Write the rules so that telling the truth is the cheapest option. If lying might be caught and costs more than honesty, nobody needs to be trusted.
:::

Builds on
: [14 · Principal–agent and monitoring](#course-decisions-ch14); [15 · Goodhart's law](#course-decisions-ch15)

Concepts
: mechanisms; incentive compatibility; the revelation principle; audits as a lottery; tiered reporting; measurement tiers (OGMP 2.0 level 5); the cost of verification.

Trade-offs
: A strong audit penalty ensures honesty and is costly to enforce; a weak one is cheap and leaves room to shade the report.

Geoscience
: An operator reports R knowing that with probability π a satellite measures its true emissions M and charges a penalty k (M − R) when M exceeds R; its cost is a fee per reported tonne plus the expected penalty.

ML
: Proper scoring rules are mechanisms that make an honest forecast the best one; the same idea makes an honest report the best.

:::{dropdown} Toolbox, GeoStack, maths, the other courses and scales
Toolbox
: NumPy.

In GeoStack
: No home yet.

Maths for Earth Scientists
: [8 · Measurement and Error](#course-maths-m8); [15 · Randomness, Hazard and Space](#course-maths-m15)

Evidence and attribution
: [26 · Selection by detection](#course-evidence-ch26)

Physical systems engineering
: [27 · Verification and validation](#course-physical-engineering-ch27)

Across scales
: One operator's report; a scheme across a basin.
:::

:::{caution} Pitfall
Designing a mechanism whose audit probability the satellites cannot deliver.
:::

::::{exercise} Build
:label: course-decisions-build-16
:nonumber:
For an operator whose true emissions are uncertain to it, find the report that minimises its expected cost under a fee and an audit penalty, and the audit probability at which its best report equals its own best estimate.
::::

::::{solution} course-decisions-build-16
:class: dropdown
The operator believes M ~ N(100, 15²); it pays a fee f per reported tonne and, with probability π, a penalty k per tonne of under-report. Setting the derivative of the expected cost to zero gives P(M > R) = f / (π k): the best report is the 1 − f/(π k) quantile of the belief, which is the operator's median estimate when π k = 2f and below it for weaker audits.

```python
# Shapes: G = 201 candidate reports; Π = 4 audit probabilities

belief = stats.norm(100.0, 15.0).rvs(size=50_000, random_state=5)
reports = np.linspace(50.0, 150.0, 201)
fee, penalty = 30.0, 100.0
# → (draws,) [kt], (G,) [kt], [USD per t], [USD per t]

def expected_cost(report, audit):
    # C(R) = f R + π k 𝔼[max(M − R, 0)]   [kUSD]
    under = np.maximum(belief - report, 0.0).mean()
    return fee * report + audit * penalty * under

best_report = {
    audit: reports[np.argmin([expected_cost(r, audit) for r in reports])]
    for audit in [0.1, 0.3, 0.5, 0.9]
}
# → the report sits at the floor for π k ≤ f and rises past the median once π k > 2f
```
::::

(course-decisions-part-5)=
## Part V · Markets and institutions

Beyond one operator and one regulator: the institutions that coordinate many. Prices carry information, carbon and methane markets need independent measurement, MRV systems decide whose numbers count, and the atmosphere is a commons that open data helps govern.

**TL;DR.** A price sums up what many people know. Carbon and methane markets only work if a credit means a real tonne avoided, which takes independent measurement and a believable baseline. MRV is the institution that decides whose number counts. And the atmosphere is a commons: everyone benefits from someone else's monitoring, which is why markets alone under-provide it.

**ELI5.** A village shares one well. If nobody checks how much each family takes, the well runs dry. Someone has to measure, everyone has to trust the measurement, and someone has to pay for it.

(course-decisions-ch17)=
### 17 · Prices as information

*Elective* · how a price aggregates what no single agent knows · stages 6 · Value

{span .gs-co-meta}`route both`

A market price pools many traders' private information into one number that none of them knew. A low gas price makes capturing leaked gas less worth it; a price on methane intensity makes it more. Hayek's insight is why a well-designed price can coordinate abatement better than a regulator who knows less than the operators.

:::{tip} In plain words
Nobody knows everything, but a price lets everyone's bits of knowledge add up. When gas is cheap, fixing leaks pays less, and the price tells every operator that at once.
:::

Builds on
: [6 · Cost–benefit and abatement curves](#course-decisions-ch6)

Concepts
: prices as signals; information aggregation; efficient markets and their limits; prediction markets; the gas price as a driver of leak repair.

Trade-offs
: A price coordinates without central knowledge and moves for reasons unrelated to the environment.

Geoscience
: Permian flaring and venting rise when take-away capacity is short and the local gas price collapses, sometimes below zero at the Waha hub.

ML
: Ensembles and prediction markets aggregate forecasts; both need independent errors to help.

:::{dropdown} Toolbox, GeoStack, maths, the other courses and scales
Toolbox
: NumPy.

In GeoStack
: No home yet.

Maths for Earth Scientists
: [15 · Randomness, Hazard and Space](#course-maths-m15)

Scientific ML
: [18 · Calibration](#course-scientific-ml-ch18)

Across scales
: A hub's daily price; a basin's monthly flaring.
:::

:::{caution} Pitfall
Reading a price as a measurement of value when the market is thin or constrained.
:::

::::{exercise} Build
:label: course-decisions-build-17
:nonumber:
Simulate traders with noisy private signals of a basin's gas value, and show that the market-clearing price is closer to the truth than a typical trader's signal.
::::

::::{solution} course-decisions-build-17
:class: dropdown
Each trader i sees sᵢ = v + εᵢ; with linear demand, the clearing price is the mean of the signals.

```python
# Shapes: N = 500 traders

rng = np.random.default_rng(6)
value = 2.5
signals = value + rng.normal(0.0, 0.8, 500)
# → (N,) [USD per MMBtu]

# p = (1/N) ∑ sᵢ   [USD per MMBtu]
price = signals.mean()
typical_error = np.median(np.abs(signals - value))
price_error = abs(price - value)
# → (), ()
```
::::

(course-decisions-ch18)=
### 18 · Carbon and methane markets

**Core** · offsets, additionality, integrity and independent measurement · stages 5 · Verify, 6 · Value

{span .gs-co-meta}`route permian`

An offset credit claims a tonne avoided relative to what would have happened otherwise: a counterfactual, exactly the evidence course's question. Credits are additional only if the abatement would not have happened anyway; their integrity depends on a believable baseline and on measuring the result. Independent satellite measurement can check methane credits in a way that has rarely been possible for forest carbon.

:::{tip} In plain words
A credit says "this tonne would have leaked, and didn't". Whether that's true depends on a guess about what would have happened. Satellites can check the second half.
:::

Builds on
: [6 · Cost–benefit and abatement curves](#course-decisions-ch6)

Concepts
: compliance and voluntary markets; offsets and allowances; additionality; baselines as counterfactuals; leakage; permanence (short for methane); over-crediting; integrity frameworks.

Trade-offs
: A generous baseline issues many credits and few real tonnes; a strict one is credible and issues few.

Geoscience
: A credit for ending routine venting at a Permian facility: the baseline from the evidence course's pre-period, the result checked by the persistence of plumes after.

ML
: A learned baseline is a counterfactual prediction and carries the evidence course's warnings.

:::{dropdown} Toolbox, GeoStack, maths, the other courses and scales
Toolbox
: pandas.

In GeoStack
: No home yet.

Maths for Earth Scientists
: [8 · Measurement and Error](#course-maths-m8)

Evidence and attribution
: [19 · Difference-in-differences](#course-evidence-ch19); [20 · Synthetic controls](#course-evidence-ch20); [22 · Intermittent sources](#course-evidence-ch22)

Across scales
: A project; a programme; a national registry.
:::

:::{caution} Pitfall
A baseline set from the project's own worst year.
:::

::::{exercise} Build
:label: course-decisions-build-18
:nonumber:
Compare credits issued against a project's chosen baseline with the tonnes avoided against a difference-in-differences counterfactual, and report the over-crediting ratio.
::::

::::{solution} course-decisions-build-18
:class: dropdown
B_claimed is the project's baseline, E_after its measured emissions after the project, and the DiD counterfactual E_cf the evidence course's estimate of what it would have emitted.

```python
# Shapes: N = 40 projects

projects = pd.read_parquet("venting_projects.parquet")
# → (N, …) [t yr⁻¹]

# credits = B_claimed − E_after   [t yr⁻¹]
issued = projects.baseline_claimed - projects.measured_after
# real = E_cf − E_after   [t yr⁻¹]
real = projects.did_counterfactual - projects.measured_after

# over-crediting = ∑ issued / ∑ real   [–]
over_crediting = issued.clip(lower=0).sum() / real.clip(lower=0).sum()
# → ()
```
::::

(course-decisions-ch19)=
### 19 · Measurement, reporting and verification

**Core** · MRV systems as institutions, and where satellites sit in them · stages 5 · Verify

{span .gs-co-meta}`route permian`

MRV is the institution that turns measurements into numbers that count: who measures, who reports, who verifies, and what happens when they disagree. Satellites enter as an independent check at the top of a tiered system, reconciled with site measurements and inventories; their uncertainties and detection limits decide what they can verify.

:::{tip} In plain words
Someone measures, someone reports, someone checks. The rules for who does which, and what happens when the numbers do not match, are what make the numbers believable.
:::

Builds on
: [16 · Mechanism design](#course-decisions-ch16)

Concepts
: measurement, reporting and verification; tiers and levels; reconciliation of bottom-up and top-down; third-party verification; the role of independent data; uncertainty as part of the report.

Trade-offs
: A strict MRV system is credible and expensive; a light one is cheap and invites Goodhart.

Geoscience
: OGMP 2.0's levels from generic factors (level 1) to site-level measurement reconciled with source-level (level 5); the EU methane regulation's import rules lean on them.

ML
: Model cards and benchmark cards are MRV for models: who measured, how, and who checked.

:::{dropdown} Toolbox, GeoStack, maths, the other courses and scales
Toolbox
: pandas.

In GeoStack
: The methane campaign's monitor phase; geoapps' validation.

Maths for Earth Scientists
: [8 · Measurement and Error](#course-maths-m8)

Physical systems engineering
: [23 · Error budgets](#course-physical-engineering-ch23); [27 · Verification and validation](#course-physical-engineering-ch27)

Earth system chemistry and biology
: [26 · Top-down meets bottom-up](#course-chemistry-biology-ch26)

Geo-apps and serving
: [12 · Labelling and validation](#course-geo-apps-ch12)

Across scales
: A site, a company, a country's inventory.
:::

:::{caution} Pitfall
Reconciling by averaging: when measured and reported disagree, the disagreement is the information.
:::

::::{exercise} Build
:label: course-decisions-build-19
:nonumber:
Reconcile a company's reported, site-measured and satellite-measured emissions with their uncertainties by inverse-variance weighting, and flag sites where they disagree by more than their errors allow.
::::

::::{solution} course-decisions-build-19
:class: dropdown
Each site has three estimates x_k with standard errors σ_k; the reconciled value is the inverse-variance mean, and the χ² of the three around it flags disagreement.

```python
# Shapes: S sites; K = 3 sources

values = sites[["reported", "site_measured", "satellite"]].to_numpy()
errors = sites[["reported_se", "site_se", "satellite_se"]].to_numpy()
# → (S, K) [t yr⁻¹]

# x̂ = ∑ x_k/σ_k² / ∑ 1/σ_k²   [t yr⁻¹]
weights = 1.0 / errors**2
reconciled = (weights * values).sum(1) / weights.sum(1)
# χ² = ∑ (x_k − x̂)² / σ_k², with K − 1 degrees of freedom   [–]
chi2 = (((values - reconciled[:, None]) / errors) ** 2).sum(1)
flag = chi2 > stats.chi2.ppf(0.99, df=2)
# → (S,), (S,)
```
::::

(course-decisions-ch20)=
### 20 · Commons, collective action and public goods

*Elective* · the atmosphere as a commons; why open monitoring is under-provided · stages 6 · Value

{span .gs-co-meta}`route both`

The atmosphere is a commons: everyone can emit into it and no one can be excluded from the harm. Monitoring is a public good: once a satellite's data are open, everyone benefits, whoever paid. Both lead to collective-action problems: too much emitted, too little monitored. Ostrom's work shows communities can govern commons without a central authority under certain conditions; public funding and open data are the usual answers for monitoring.

:::{tip} In plain words
Everyone shares the air, so no one pays the full cost of dirtying it. Everyone benefits from someone else's satellite, so no one wants to pay for it alone.
:::

Builds on
: [13 · Games and equilibria](#course-decisions-ch13)

Concepts
: common-pool resources; public goods: non-rival and non-excludable; free riding; the public-goods game; Ostrom's design principles; who pays for open Earth observation.

Trade-offs
: Open data maximises use and leaves funding to governments and philanthropy; licensed data funds itself and limits use.

Geoscience
: Open methane data from Sentinel-2, EMIT and the MARS notifications against commercial constellations whose data are sold.

ML
: Open benchmarks and open models are public goods with the same funding problem.

:::{dropdown} Toolbox, GeoStack, maths, the other courses and scales
Toolbox
: NumPy.

In GeoStack
: The geo-apps course's licences chapter.

Maths for Earth Scientists
: [11 · Systems and Vibrations](#course-maths-m11)

Geo-apps and serving
: [11 · Licences and access tiers](#course-geo-apps-ch11)

Evidence and attribution
: [27 · Provenance and reproducibility](#course-evidence-ch27)

Across scales
: Operators in a basin; countries in a treaty.
:::

:::{caution} Pitfall
Assuming that because everyone benefits, someone will pay.
:::

::::{exercise} Build
:label: course-decisions-build-20
:nonumber:
Simulate a public-goods game in which operators choose whether to fund a shared monitoring satellite, and show contributions fall below the social optimum.
::::

::::{solution} course-decisions-build-20
:class: dropdown
N operators each keep 1 − cᵢ of a unit endowment and put cᵢ into a shared pot; the pot is multiplied by m and split equally, so each gains (m/N) ∑ c. With 1 < m < N, contributing is unprofitable for each operator and best for the group.

```python
# Shapes: N = 10 operators; R = 20 rounds

rng = np.random.default_rng(7)
n, multiplier = 10, 3.0
contrib = rng.uniform(0.3, 0.7, n)
history = []
for _ in range(20):
    # payoff = 1 − cᵢ + (m / N) ∑ c   [–]
    payoff = 1.0 - contrib + multiplier / n * contrib.sum()
    history.append(contrib.mean())
    # each moves towards its private best response, c = 0, with noise
    contrib = np.clip(contrib - 0.05 + rng.normal(0, 0.02, n), 0.0, 1.0)

# the group's gain if everyone contributed fully: N (m − 1)   [–]
social_gain = n * (multiplier - 1.0)
# → contributions decline over the rounds
```
::::

(course-decisions-part-6)=
## Part VI · Acting on alerts

Where a detection becomes an alert: choosing the operating point by the cost of each error, telling decision-makers how sure we are in a form they act on correctly, and what publishing detections does to behaviour.

**TL;DR.** An alert threshold is a decision, not a property of the detector: set it by what each kind of error costs. Then say how sure you are in a way a non-specialist reads correctly. And remember that publishing detections changes what operators do, for better and sometimes for worse.

**ELI5.** A smoke alarm that goes off every time you make toast gets its battery taken out. One that never goes off is useless. Set it by what a fire costs and what an annoying beep costs.

(course-decisions-ch21)=
### 21 · Thresholds and false alarms

**Core** · the ROC curve as a decision: an operating point from the cost of each error · stages 1 · Detect, 2 · Decide

{span .gs-co-meta}`route permian`

A detector gives a score; the alert is the score above a threshold. Each threshold is a point on the ROC curve, trading hits against false alarms. The best point minimises expected cost given the base rate of real plumes and the cost of each error: where the ROC curve's slope equals the cost ratio times the odds against a real plume. False alarms also have a cost the decision table misses: alarms that are ignored.

:::{tip} In plain words
Turn the sensitivity up and you catch more leaks and more false ones. The right setting depends on how rare real leaks are and how much each mistake costs.
:::

Builds on
: [1 · Loss and expected utility](#course-decisions-ch1)

Concepts
: ROC curves; operating points; base rates; the slope condition; precision at low base rates; alarm fatigue; thresholds per region.

Trade-offs
: A low threshold catches more and erodes trust in each alert; a high one is trusted and misses.

Geoscience
: Across the Permian, real plumes are a small fraction of candidate detections; at a low base rate even a good detector's alerts are mostly false unless the threshold is high.

ML
: The same choice for any classifier in deployment; the scientific ML course's scores chapter draws the curves.

:::{dropdown} Toolbox, GeoStack, maths, the other courses and scales
Toolbox
: scikit-learn roc_curve; NumPy.

In GeoStack
: geoapps' watchlists apply a threshold; the methane campaign's monitor phase sets it.

Maths for Earth Scientists
: [15 · Randomness, Hazard and Space](#course-maths-m15)

Scientific ML
: [18 · Calibration](#course-scientific-ml-ch18); [19 · Scores and benchmarks](#course-scientific-ml-ch19)

Geo-apps and serving
: [16 · Watchlists and alerts](#course-geo-apps-ch16)

Across scales
: One scene's candidates; a season's alerts.
:::

:::{caution} Pitfall
Choosing the threshold that maximises accuracy when real plumes are rare: it alerts on nothing.
:::

::::{exercise} Build
:label: course-decisions-build-21
:nonumber:
From labelled candidate detections, compute the ROC curve and choose the threshold that minimises expected cost at the Permian base rate.
::::

::::{solution} course-decisions-build-21
:class: dropdown
y are labels (1 for a real plume), s the detector's scores; π is the base rate; c_FA and c_M the error costs. Expected cost per candidate is c_FA FPR (1 − π) + c_M (1 − TPR) π.

```python
# Shapes: N labelled candidates; K thresholds

fpr, tpr, thresholds = roc_curve(labels, scores)
# → (K,), (K,), (K,)

base_rate, false_alarm, miss = 0.05, 5_000.0, 216_000.0
# 𝔼[cost] = c_FA FPR (1 − π) + c_M (1 − TPR) π   [USD per candidate]
cost = false_alarm * fpr * (1 - base_rate) + miss * (1 - tpr) * base_rate
best = thresholds[np.argmin(cost)]
# precision at that point = TPR π / (TPR π + FPR (1 − π))   [–]
k = np.argmin(cost)
precision = tpr[k] * base_rate / (tpr[k] * base_rate + fpr[k] * (1 - base_rate))
# → (), ()
```
::::

(course-decisions-ch22)=
### 22 · Uncertainty for decision-makers

**Core** · intervals, probabilities and scenarios a non-specialist acts on correctly · stages 2 · Decide, 6 · Value

{span .gs-co-meta}`route both`

A posterior is not a message. Decision-makers read "likely" and "90 % interval" in their own ways, and often wrongly. Calibrated language scales (the IPCC's "likely" for 66–100 %), natural frequencies ("in 9 of 10 cases like this"), and decision-relevant summaries (the probability the rate exceeds the notification threshold) are read better than a mean and a standard deviation.

:::{tip} In plain words
Saying "probably" means different things to different people. Say "9 times out of 10", or say how likely it is to cross the line that matters to them.
:::

Builds on
: [1 · Loss and expected utility](#course-decisions-ch1); [21 · Thresholds and false alarms](#course-decisions-ch21)

Concepts
: calibrated language; natural frequencies; exceedance probabilities; scenarios; the difference between uncertainty in the data and disagreement among models; testing a message on its readers.

Trade-offs
: A single sentence is read and loses nuance; a full distribution keeps it and is not read.

Geoscience
: A notification that says "the rate is 180 kg h⁻¹ (90 % interval 110–290), and there is a 95 % chance it exceeds 100 kg h⁻¹" against one that says "a large leak".

ML
: Calibration makes the numbers right; this chapter makes them understood.

:::{dropdown} Toolbox, GeoStack, maths, the other courses and scales
Toolbox
: NumPy; the visualisation course's uncertainty chapters.

In GeoStack
: geoapps' alert text; the visualisation course.

Maths for Earth Scientists
: [8 · Measurement and Error](#course-maths-m8); [15 · Randomness, Hazard and Space](#course-maths-m15)

Visualisation and communication
: [4 · Two uncertainties](#course-visualisation-ch4); [6 · Uncertainty on series and budgets](#course-visualisation-ch6); [13 · Three readers](#course-visualisation-ch13)

Scientific ML
: [18 · Calibration](#course-scientific-ml-ch18)

Across scales
: One alert; a season's report.
:::

:::{caution} Pitfall
Reporting a 95 % interval to someone who reads it as the range of possible values.
:::

::::{exercise} Build
:label: course-decisions-build-22
:nonumber:
Turn a posterior over a plume's rate into a notification sentence: a calibrated likelihood word for exceeding the threshold, a natural-frequency phrase and an interval.
::::

::::{solution} course-decisions-build-22
:class: dropdown
draws are posterior samples of the rate; the IPCC scale maps an exceedance probability to a word.

```python
# Shapes: M posterior draws

draws = posterior_rate_draws
# → (M,) [kg h⁻¹]

# P(Q > 100) = mean of 𝟙[draws > 100]   [–]
exceed = (draws > 100.0).mean()
scale = [(0.99, "virtually certain"), (0.9, "very likely"), (0.66, "likely"),
         (0.33, "about as likely as not"), (0.1, "unlikely"), (0.0, "very unlikely")]
word = next(w for p, w in scale if exceed >= p)
low, mid, high = np.percentile(draws, [5, 50, 95])
message = (
    f"The leak is {word} to exceed 100 kg h⁻¹ (in about {round(exceed * 10)} of 10 cases like this). "
    f"Best estimate {mid:.0f} kg h⁻¹, 90 % interval {low:.0f}–{high:.0f}."
)
# → one sentence
```
::::

(course-decisions-ch23)=
### 23 · Transparency and its effects

*Elective* · what publishing detections does to behaviour, for better and worse · stages 4 · Respond, 6 · Value

{span .gs-co-meta}`route permian`

Publishing detections names operators, and naming changes behaviour: reputational pressure can speed repairs; it can also push venting to times and places satellites do not see, and make operators less willing to share data. Whether a disclosure programme works is an evidence question (the evidence course's Part V); how to design it is a decision question.

:::{tip} In plain words
Telling everyone who leaks can shame leakers into fixing things. It can also teach them to leak when nobody is looking. Which one happens is something to measure, not assume.
:::

Builds on
: [15 · Goodhart's law](#course-decisions-ch15); [21 · Thresholds and false alarms](#course-decisions-ch21)

Concepts
: disclosure as policy; reputational incentives; displacement and gaming; the value of voluntary data sharing; evaluating disclosure.

Trade-offs
: Full public disclosure maximises pressure and may cost cooperation; private notification keeps cooperation and loses pressure.

Geoscience
: MARS notifies governments and operators, and publishes plumes on Eye on Methane; whether venting moves to overpass gaps is testable with the overpass schedule.

ML
: Publishing a model's weaknesses invites both fixes and attacks; the same trade.

:::{dropdown} Toolbox, GeoStack, maths, the other courses and scales
Toolbox
: NumPy; the evidence course's DiD.

In GeoStack
: geoapps' public views and licences.

Maths for Earth Scientists
: [15 · Randomness, Hazard and Space](#course-maths-m15)

Evidence and attribution
: [19 · Difference-in-differences](#course-evidence-ch19); [22 · Intermittent sources](#course-evidence-ch22)

Geo-apps and serving
: [11 · Licences and access tiers](#course-geo-apps-ch11); [16 · Watchlists and alerts](#course-geo-apps-ch16)

Across scales
: An operator; a basin; a country's willingness to engage.
:::

:::{caution} Pitfall
Counting fewer detected plumes after publication as success, when emissions may have moved to times satellites do not see.
:::

::::{exercise} Build
:label: course-decisions-build-23
:nonumber:
Test for displacement: compare the share of an operator's detections on overpass days before and after publication with the share expected from the overpass schedule.
::::

::::{solution} course-decisions-build-23
:class: dropdown
For each operator-month, d_on and d_off are emissions measured by continuous ground sensors on and off overpass days; displacement shows as a falling on-to-off ratio after publication.

```python
# Shapes: S × T operator-months

panel["ratio"] = panel["rate_on_overpass"] / panel["rate_off_overpass"]
# → (S·T,) [–]

# Δratio = after − before, published against not   [–]
cell = panel.groupby(["published", "post"])["ratio"].mean().unstack()
displacement = (cell.loc[1, 1] - cell.loc[1, 0]) - (cell.loc[0, 1] - cell.loc[0, 0])
# → (): negative means emissions moved off the overpass days
```
::::

(course-decisions-capstone)=
## Capstone · A notification policy for the Permian

Design a methane notification policy for the Permian and score it. Choose the alert threshold from the cost of each kind of error ([1](#course-decisions-ch1), [21](#course-decisions-ch21)); a follow-up tasking rule from the value of information ([2](#course-decisions-ch2), [3](#course-decisions-ch3)); and a reporting tier that makes measuring cheaper than estimating ([16](#course-decisions-ch16)). Model the operators' response given monitoring coverage ([14](#course-decisions-ch14)), value the emissions avoided at the social cost of methane ([9](#course-decisions-ch9)) with the discounting stated ([7](#course-decisions-ch7)), and state whose costs the loss counts ([8](#course-decisions-ch8)). Report the policy's expected emissions avoided and false-alarm cost with their uncertainty, and the effect size from the evidence course it assumes.

::::{exercise} Capstone
:label: course-decisions-build-capstone
:nonumber:
Design a methane notification policy for the Permian and score it.
::::

::::{solution} course-decisions-build-capstone
:class: dropdown
A policy is a threshold τ on the probability a detection is real, a tasking rule and a reporting tier. simulate_season runs a season of detections, decisions and operator responses under a policy and returns emissions avoided and false alarms; SC is the social cost of methane per tonne.

```python
# Shapes: P candidate policies; R = 200 simulated seasons each

social_cost = 1500.0
false_alarm_cost = 5_000.0
# → () [USD per t CH₄], () [USD per false alarm]

policies = [
    dict(threshold=t, tasking=k, tier=r)
    for t, k, r in itertools.product([0.5, 0.7, 0.9], ["none", "voi"], ["factor", "measured"])
]
# → P = 12

def score(policy, rng):
    avoided, false_alarms = simulate_season(policy, rng)
    # U = SC · ΔE − c_FA · N_FA   [USD]
    return social_cost * avoided - false_alarm_cost * false_alarms
# → ()

rng = np.random.default_rng(0)
scores = np.array([[score(p, rng) for _ in range(200)] for p in policies])
# → (P, R)

summary = pd.DataFrame(policies).assign(
    mean=scores.mean(1), low=np.percentile(scores, 5, 1), high=np.percentile(scores, 95, 1)
)
best = summary.sort_values("mean", ascending=False).head(3)
# → (3, …): the leading policies, with their spreads
```
::::

(course-decisions-hands-on)=
## Whom this course hands on to

:::{table} What this course hands on, and to whom.
:label: tbl-course-decisions-hands-on
| To | What |
| --- | --- |
| [Geo-apps and serving](#course-geo-apps) | watchlists and alerts as policy: the threshold, the tasking rule and who is told what |
| [Evidence and attribution](#course-evidence) | the policy as an intervention to evaluate: did it work, against what counterfactual? |
| the [capstone bank](#course-capstone-bank) | the analyse phase of every campaign: what a result is worth and to whom |
| the [land-extremes campaign](#campaign-land-extremes) | its analyse phase, through risk and parametric insurance |
:::

:::{admonition} Sources and status
:class: dropdown
From the design doc "Design: evidence, decisions and the gaps in the GeoStack courses" of 14 December 2026, written out to the card format of the other courses on the same day.
Chapter numbers are those of the outline, so the knowledge base's seed strategies that point at them still resolve.
No chapter is built yet: every sketch is a sketch, with illustrative values and nothing run.
:::
