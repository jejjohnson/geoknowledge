---
title: "Judgement"
subtitle: "GeoStack · lens 6 of 6 · 14 December 2026"
short_title: "6 · Judgement"
description: "What the stack's results are for: whether a claim about a cause holds, and what should be done about it. Both start where the data levels stop, at L5, and both compare two worlds: attribution compares the world that happened with one that did not, and a decision compares the worlds each action would bring about. The ideas are taught in two courses; in code, the stack has almost none of it."
label: "lens-judgement"
date: "2026-12-14"
keywords: ["attribution", "causal inference", "decisions", "value of information", "counterfactuals"]
numbering:
  figure: true
  table: true
  equation: true
---

+++ {"part": "abstract"}

What the stack's results are for: whether a claim about a cause holds, and what should be done about it. Both start where the [data levels](#lens-data-levels) stop, at L5, and both compare two worlds: attribution compares the world that happened with one that did not, and a decision compares the worlds each action would bring about. The ideas are taught in two courses; in code, the stack has almost none of it. On the [trivium](#lens-five-lenses-trivium) this lens is rhetoric, beside [GeoBench](#lens-geobench): GeoBench asks why anyone should believe a method, this lens asks what a result claims and what it is worth.

+++

:::{admonition} Taught in the courses
:class: seealso
[Evidence and attribution](#course-evidence) teaches the attribute step: potential outcomes and causal graphs, source, event and intervention attribution, the past every claim leans on, and the habits that stop us fooling ourselves. [Decisions and incentives](#course-decisions) teaches the decide step: expected loss, the value of information, valuation and risk, incentives, institutions and alerts. [Scientific ML chapters 20](#course-scientific-ml-ch20) and [22](#course-scientific-ml-ch22) and [algorithms chapter 16](#course-algorithms-ch16) teach the decision maths the two courses build on.
:::

<div class="gs-legend" aria-label="Shelves">
<div><span class="gs-chip gs-fit"></span><span class="gs-k gs-fit">fit</span><span class="gs-who">inferax, pyrox</span></div>
<div><span class="gs-chip gs-assemble"></span><span class="gs-k gs-assemble">assemble</span><span class="gs-who">GeoModels</span></div>
<div><span class="gs-chip gs-orch"></span><span class="gs-k gs-orch">orchestrate</span><span class="gs-who">pipekit</span></div>
<div><span class="gs-chip gs-chip-dash"></span><span class="gs-who">dashed, numbered: off the shelf the lens expects, or no library yet</span></div>
</div>

(fig-lens-judgement-chain)=
::::{div}
:class: gs-figure

<div class="gs-flow gs-flow-levels" aria-label="The two steps after the data levels: attribute, then decide, and the loop back to monitoring">
<div class="gs-arrow"><span class="gs-arrow-label"><span class="gs-lvl-code">L5</span>derived products: detections, rates, extremes</span></div>
<div class="gs-flow-title">I · Attribute</div>
<div class="gs-step gs-step-assemble gs-step-dashed"><span class="gs-name">Source</span><span class="gs-tags"><span class="gs-lvl">1</span></span><span class="gs-q">which facility made this plume, and how sure</span><span class="gs-libs">a forward model and a fit per source; no posterior over candidates</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-fit gs-step-dashed"><span class="gs-name">Event</span><span class="gs-tags"><span class="gs-lvl">2</span></span><span class="gs-q">did warming make this heatwave likelier, or worse</span><span class="gs-libs">extreme-value fits; no two-world contrast</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-plain gs-step-dashed"><span class="gs-name">Intervention</span><span class="gs-tags"><span class="gs-lvl">3</span></span><span class="gs-q">did the notifications cut emissions</span><span class="gs-libs">no library</span></div>
<div class="gs-arrow"><span class="gs-arrow-label">claims about causes, each with an interval and the choices it hangs on</span></div>
<div class="gs-flow-title">II · Decide</div>
<div class="gs-step gs-step-plain gs-step-dashed"><span class="gs-name">Value and tasking</span><span class="gs-tags"><span class="gs-lvl">4</span></span><span class="gs-q">what is the best action, and is another look worth it</span><span class="gs-libs">no library</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-plain gs-step-dashed"><span class="gs-name">Incentives</span><span class="gs-tags"><span class="gs-lvl">5</span></span><span class="gs-q">what people do once they know they are watched</span><span class="gs-libs">taught, not coded</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-orch gs-step-dashed"><span class="gs-name">Alert</span><span class="gs-tags"><span class="gs-lvl">6</span></span><span class="gs-q">a threshold, a message, and how sure we say we are</span><span class="gs-libs">geoapps' watchlist app, designed</span></div>
<div class="gs-arrow"><span class="gs-arrow-label">actions, which change what the next overpass sees: back to monitoring</span></div>
</div>

:::{div}
:class: gs-figcap
The two steps after the data levels, read top to bottom, each coloured by the shelf that would compute it and dashed where no library does it yet. The last arrow closes a loop: an alert changes what an operator does, which changes what the next overpass sees.
:::
::::

:::{table} The six stops of the judgement chain, what each asks, where it stands in the stack, and where it is taught.
:label: tbl-lens-judgement-chain
| Stop | Question | In the stack | State | Taught in |
| --- | --- | --- | --- | --- |
| 1 · Source | which facility, and how sure | forward models in GeoModels, a fit per source in the fit shelf | partial: no posterior over candidate sources, no confusers | [evidence, Part II](#course-evidence-part-2) |
| 2 · Event | likelier, or worse, because of a forcing | extreme-value fits | partial: no factual and counterfactual worlds | [evidence, Part IV](#course-evidence-part-4) |
| 3 · Intervention | did an action change an outcome | nothing | gap | [evidence, Part V](#course-evidence-part-5) |
| 4 · Value and tasking | best action; worth of another look | nothing | gap ([scientific-ML note 5](#lens-scientific-ml)) | [decisions, Part I](#course-decisions-part-1) |
| 5 · Incentives | what people do in response | nothing, by design | taught, not coded | [decisions, Parts IV and V](#course-decisions-part-4) |
| 6 · Alert | when to raise it, and how to say it | geoapps' watchlist app | designed | [decisions, Part VI](#course-decisions-part-6) |
:::

(lens-judgement-two-worlds)=
## One idea: two worlds compared

Both steps compare a world we can see with one we cannot. For attribution, $Y(1)$ and $Y(0)$ are a unit's outcomes with and without a treatment $d$ (a site notified or not), and the effect on the treated is

$$
\tau = \mathbb{E}[Y(1) - Y(0) \mid d = 1]
$$ (eq-lens-judgement-att)

For an event $E$ in a world with a forcing (probability $p_1$) and one without ($p_0$), the probability ratio is

$$
\mathrm{PR} = \frac{p_1}{p_0}
$$ (eq-lens-judgement-pr)

For a decision, $a$ is an action from a set $\mathcal{A}$, $s$ the uncertain state of the world, $L(a, s)$ the loss, and $p(s \mid \vect{y})$ the posterior given the data $\vect{y}$; the best action minimises the expected loss,

$$
a^\star = \mathrm{argmin}_{a \in \mathcal{A}} \mathbb{E}_{p(s \mid \vect{y})}[L(a, s)]
$$ (eq-lens-judgement-bayes)

and a new observation $\vect{y}'$ is worth what it lowers that expected loss before it is made: its value of information is the expected loss deciding now minus the expected loss deciding after seeing $\vect{y}'$, averaged over what $\vect{y}'$ might show. Over many steps, with actions that change what is seen or what happens, this rule becomes the [decision stack](#decision-stack) of the modelling lens: the one-step rule is its horizon-one case.

In every case one side is never observed: $Y(0)$ for a notified site, $p_0$ in a world without warming, the loss of the actions not taken. Everything in this lens is a way of standing in for that side fairly, and of saying which choices the stand-in depends on.

(lens-judgement-hand-offs)=
## Where the other lenses hand off

- **[Data levels](#lens-data-levels).** L5 is this lens's input; its chain now ends with the two dashed steps this page covers.
- **[Mathematical modelling](#lens-mathematical-modelling).** A forward model is a causal model, so source attribution is the modelling cycle's inference with one hypothesis per candidate source; the outer loop's sensitivity and model critique are what a causal claim's robustness check runs on.
- **[Scientific ML](#lens-scientific-ml).** Posteriors and their calibration are what a decision is taken on; [Decisions, after Goulet](#lens-scientific-ml-decisions-after-goulet) is this lens's decide step worked through for one decision-maker.
- **[Data engineering](#lens-data-engineering).** A claim is a pipeline; commit and publish (steps 9 and 10) are what make it rerunnable under another choice.
- **[GeoBench](#lens-geobench).** Attribution is one of its four activities, asked of [an intervened world](#lens-geobench-which-world-the-one-that-happened-or-an-interven); a difference-in-differences is a [contrast with its interval](#lens-geobench-a-contrast-with-its-interval) whose second arm is a counterfactual, and a pre-registered card is how an attribution method is scored.

(lens-judgement-where-it-doesnt-fit)=
## Where it doesn't fit

Every note is a gap; the stack computes results and stops at L5.

- **[1]** **No causal estimators.** Nothing computes a difference-in-differences, a synthetic control or an event study, or checks pre-trends. **Proposed:** a design issue on where they live, next to GeoBench's paired contrasts, which already compute a difference with a blocked interval.
- **[2]** **No event attribution.** Extreme-value fits exist; a contrast between a factual and a counterfactual world, as a probability ratio with its interval, does not, and neither does conditional attribution (the same event rerun on a cooler background). **Proposed:** an attribution activity in GeoBench with a factual and a counterfactual cell per card.
- **[3]** **No decision analysis.** No library computes an expected loss, a value of information or a tasking plan; this is [scientific-ML note 5](#lens-scientific-ml), seen from what a result is for.
- **[4]** **No multiverse runs.** A causal claim should be rerun under every defensible choice (baseline, homogenisation, reanalysis, estimator) and reported with its spread. **Proposed:** pipekit sweeps over a grid of such choices, each run recorded, as the orchestration course's evaluation runs already describe.
- **[5]** **Incentives are not code, and should not be.** Games, contracts, Goodhart's law and mechanism design are taught so that an alert system is designed with the people it watches in mind; the lens names them so that no design forgets them.

:::{admonition} Sources and status
:class: dropdown
Written on 14 December 2026, after the [evidence and attribution](#course-evidence) and [decisions and incentives](#course-decisions) courses, from the design doc "Design: evidence, decisions and the gaps in the GeoStack courses" of the same day. The stack's state is read from the other lenses and the application pages, not from a fresh audit of the libraries; a library named here is named as the other lenses name it.
:::
