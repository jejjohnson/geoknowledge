---
title: "Selection"
subtitle: "Knowledge base · design · built · 14 December 2026"
short_title: "Selection"
label: "design-knowledge-base-selection"
description: "Where each constraint lives, the fourteen criteria methods are costed on, a verdict per method per clause, plans for the whole chain, and decomposition."
date: "2026-12-08"
---

+++ {"part": "abstract"}

Selection is the parser: it gives every method that could answer a clause one verdict, then combines the admitted methods into plans for the whole chain and costs each against the sentence's budgets.
It runs on what the entries declare; what the bench found is shown beside a plan, never inside its cost.

+++

## Constraints

A constraint is never a word of its own.
Each one attaches to exactly one place in the grammar, decided by two questions: who states it, and what it limits.

| Kind | Stated by | Limits | Lives on | Keyword | Example |
| --- | --- | --- | --- | --- | --- |
| Fact about the data | the problem | the noun | an adjective | property value | errors are Gaussian; the grid is uniform; concentrations are positive |
| Demand on the answer | the problem | the result | the mood | demanded answer parameters | error below 2 cm; output non-negative; delivered daily |
| Requirement of a method | the method's author | when it may be used | the adverb | strategy preconditions | optimal interpolation needs a declared covariance, and Gaussian noise if its variance is read as an interval |
| System budget | the user or client | time, accuracy and other costs of the answer | the sentence | budgets on criteria | results within an hour; a flux within 25 % |
| Capacity | where it runs | what is available | the platform | platform fields | 16 GB of memory, no GPU, Python only |
| Agreement between steps | the syntax | each join | the connective | compatibility check | same frame, same grid, same units |

**Hard and soft.**
A hard constraint filters: a strategy that breaks one gets a verdict (wrong answer, undetermined, unbound or infeasible) and is out.
A soft constraint ranks: it adds to a strategy's cost but leaves it allowed.
The same physical fact can be either.
Take a methane enhancement $\mathbf{x} \in \mathbb{R}^{N}$ on $N$ pixels, observations $\mathbf{y} \in \mathbb{R}^{M}$, an observation operator $\mathbf{H} \in \mathbb{R}^{M \times N}$, an observation-error covariance $\boldsymbol{\Sigma}_\varepsilon \in \mathbb{R}^{M \times M}$ and the cost $\mathcal{J}(\mathbf{x}) \in \mathbb{R}$.
As a hard demand on the answer, positivity means the strategy must solve

$$
\mathcal{J}(\mathbf{x}) = ( \mathbf{y} - \mathbf{H} \mathbf{x} )^\top \boldsymbol{\Sigma}_\varepsilon^{-1} ( \mathbf{y} - \mathbf{H} \mathbf{x} )
$$

$$
\mathbf{x}^\star = \mathrm{argmin}_{\mathbf{x} \ge \mathbf{0}} \ \mathcal{J}(\mathbf{x})
$$

and an unconstrained least-squares fit is rejected as a wrong answer.
As a soft preference, it becomes a penalty or prior inside a strategy, and the unconstrained fit is only ranked lower.

### System constraints

Memory, speed, accuracy and the like are system constraints.
They work the same way everywhere: every strategy declares its **costs** on a short, closed list of criteria, as functions of the problem's sizes (N grid cells, M observations, T time steps), and the problem declares **budgets** on the same criteria.
Selection compares the two: a cost over a hard budget makes the strategy infeasible, and within budget the costs rank it.

Twelve criteria are declared, in three groups, and two are derived.
The list is closed, like the eleven verbs: a new criterion is a deliberate decision, not something a single problem adds.

| Group | Criterion | A strategy declares | A budget says | Over "then" | Over "for each" |
| --- | --- | --- | --- | --- | --- |
| Resources | Time | run time as a function of size, e.g. O(N³) for a dense solve | results within an hour | adds | multiplies by the count, divides by workers |
| Resources | Memory | peak memory, e.g. O(N²) for a dense covariance | 16 GB per machine | the larger peak, if steps run one at a time | multiplies by workers |
| Resources | Storage | bytes kept at rest, intermediates included | under 2 TB for the archive | adds what is kept | multiplies by the count |
| Resources | I/O | requests to the store, each taking the platform's seconds per request | at most 10 000 requests | adds | multiplies by the count |
| Resources | Latency | the whole wait before the answer is ready, if it waits | within a day of the overpass | adds | multiplies by the count |
| Resources | Human effort | hours a person spends, labelling or reviewing | eight hours of labelling | adds | multiplies by the count |
| Quality | Accuracy | error bound or approximation order | SSH error below 2 cm | propagates; needs an error model | unchanged |
| Quality | Stability | sensitivity to conditioning and precision | stable in float32 | the weakest step | unchanged |
| Quality | Robustness | behaviour with gaps, outliers and missing values | tolerates 30% cloud cover | the weakest step | unchanged |
| Quality | Sensitivity | the smallest signal a detection test finds in nine scenes of ten, at its own false-alarm rate | finds 55 kg/h sources | the weakest step | unchanged |
| Guarantees | Approximation | 1 when a method stays biased however much compute it is given, 0 when it is exact in the limit | exact in the limit of draws | any biased step makes the chain biased | unchanged |
| Guarantees | Reproducibility | deterministic or not | bit-for-bit reruns | every step must be | every run must be |
| Guarantees | Differentiability | gradients available or not | gradients for training | every step must be | every run must be |
| Guarantees | Splittability | the dimensions it can be split along, such as tiles, time or ensemble members, or whether it streams | runs larger than memory | the intersection of the steps' splits | sets how "for each" can run in parallel |
| Derived | Money | — | under €200 a month | computed from time, storage and I/O at the platform's prices | computed |
| Derived | Energy | — | a carbon budget | computed from time on the platform's hardware | computed |

:::{note} Built 15 Dec 2026 ([#41](https://github.com/jejjohnson/geoknowledge/issues/41))
Two criteria joined the list, declared on strategies and budgeted by sentences:

- **`sensitivity`** (budget key `smallest_detectable`), which separates the connected-excess test (50 kg/h) from the peak-exceedance test (60 kg/h). Its values have the basis `read`: a rule (`smallest_detected: 0.9`, the smallest source rate found in nine scenes of ten) applied to geobench's detection curve in `evidence/geobench/empty_and_leaking_scenes_v1.json`. `geokb evidence` recomputes them from the file and reports a typed number that disagrees.
- **`approximation`** (budget key `approximation`), cited: posterior sampling 0 (exact in the limit of draws), variational inference 1 (the closest member of its family, biased however long it runs).

Neither grows with repeats: a quality of one step is not multiplied by the count of a "for each". Tikhonov regularisation against the truncated SVD is separated instead by `spectral_gap`, a property the truncated SVD needs and a sentence declares: whether the singular values fall off where truncation can cut. No stored sentence budgets either criterion or declares the gap yet, so the stored plans changed only where the truncated SVD now waits for that declaration.
:::

Money and energy are never declared by a strategy, because they depend on where it runs.
They are computed from the resource criteria and the platform's prices and hardware.

Left out on purpose: maintainability and code quality (engineering rules, not selection), and data freshness ("within three hours of the overpass" is a time budget on the whole pipeline, measured from the data's arrival).

**Costs compose through the syntax.**
Because each connective has a rule for each criterion, a whole pipeline's time, memory and accuracy can be computed from its steps and checked against the budget.
A pipeline can then fail its budget even when every step passes its own, which is exactly the kind of finding a step-by-step check misses.

**Correctness has two halves.**
Whether the answer is the right *kind* of answer is the mood's requirement, and breaking it is a wrong answer, never a cost.
*How* accurate it is sits on the accuracy criterion, as a budget.

**Capacities live in the platform.**
A budget says what the answer may cost; the platform says what is available: memory per machine, accelerators, languages, how many workers.
"Fits in memory" is a relation between the data's size and the machine, not a property of the data.
So the platform is an entry of its own, named by the sentence, and "fits in memory" is a check of a strategy's memory cost against it.
A platform's memory and rate are per worker. A strategy has all its workers only if it spreads over them: if its guarantees name a dim it splits over, or a clause runs it once per element of a lifted dim; otherwise it has one. A sentence may name other platforms under `also_on`, and selection runs it on each, so that a plan ruled out by one machine's memory is shown as the chosen one on another.
The choice of notation falls out of the platform too.

In grammar terms: adjectives describe nouns, mood parameters qualify the question, preconditions belong to adverbs, budgets and the platform are the setting of the sentence, and the compatibility check is agreement between its parts.

## Selection

Selection has two stages, because a chain can break a budget that every step meets on its own.

**Stage one: a verdict per strategy per clause.**
Before it, the residue check rejects a parse whose answer needs a fact the parse dropped.
Then every strategy whose verb matches the clause's gets exactly one verdict, checked in this order.

| Verdict | Meaning |
| --- | --- |
| wrong answer | it has no mood with the clause's question kind and requirement, or a precondition of that mood is violated |
| undetermined | a precondition reads a property the sentence left unknown |
| unbound | it could answer, and the clause has no binding from its nouns to the strategy's contract |
| infeasible | its declared time or memory is over the budget or the platform on its own |
| admitted | none of the above |

A step that cannot answer a question by itself is not a candidate: a strategy with no moods, such as a masked sum, is never offered for a clause.

What a strategy needs depends on the question, so preconditions are listed per mood.
Optimal interpolation as a best linear estimate needs a covariance; only reading its variance as a calibrated interval needs Gaussian noise.

Verdicts for the last clause of the methane sentence:

| Strategy | Verdict | Reason |
| --- | --- | --- |
| mass enhancement | admitted | wind direction and wind uncertainty are declared |
| cross-sectional flux | admitted | the same |
| steady mass balance | unbound | it is a step inside the two above, with no binding of its own |

The rejected rows are kept: they become the edge-case lessons in a course and the trade-off record in a design review.
The verdict says which kind of "no" it is.
For a sea level map with calibrated errors, plain 4D-Var is a wrong answer, and 4D-Var with a Laplace posterior answers the question and is infeasible in the time given: "not possible" and "possible, and too costly here" are different things to tell someone.

**Stage two: plans for the whole chain.**
The admitted strategies are combined, one per clause, and each combination is costed through a rule per criterion.

$$
t = \sum_i n_i t_i
$$

$$
m = \max_i m_i
$$

$$
\varepsilon = \sqrt{ \sum_i \varepsilon_i^2 + \sum_g \varepsilon_g^2 }
$$

Here $t_i$, $m_i$ and $\varepsilon_i$ are the time, memory and relative error of clause $i$, $n_i$ is how many times it repeats inside a "for each", and $\varepsilon_g$ is the relative uncertainty of a given noun $g$, such as the wind.
These are defaults.
Adding errors in quadrature assumes they are independent, so a sentence can name another rule, and a new rule is one line of code:

```yaml
# in a sentence whose errors are not independent
compose: {accuracy: add}
```

Storage, requests, latency and human effort add over the chain, $r = \sum_i r_i$, and are checked only against the budgets a sentence states (`storage_bytes`, `requests`, `latency_seconds`, `human_effort_hours`).
Sensitivity and approximation take the largest step, $r = \max_i r_i$, and are checked against `smallest_detectable` and `approximation`.
A step that declares no cost on one of them counts zero, except for latency, where it counts its own run time: a step that does not wait is ready when it has run.
A request also takes time, the platform's `seconds_per_request` shared by the workers, so the same lookups are cheap on a local disk and dear on object storage.
A step whose cost depends on the data cannot be checked, and never rules a plan out.

Plans of all accepted parses are ranked together, feasible ones first and fastest first.
Two readings of one sentence can use different verbs, and a strategy has one verb, so "which method is best" is answered across parses, not inside a clause.

**Bench results are caveats, not costs.**
A plan is costed with what the entries declare and nothing else.
When the bench has run exactly that chain on a scenario of the same sentence, what it found is attached to the plan as a caveat, labelled with the scenario and its rung of realism, and read from the bench's file ([Evidence](#design-knowledge-base-evidence)).
A run belongs to a whole plan, not to a step: the bench compares the end of the chain with the truth.
A caveat never changes a rank or a verdict; [rule 3](#kb-bench-rules) says why.

| Plan for the methane flux ends in | Declared error | Bench caveat (`permian_point_source_v1`, referee) | Selection |
| --- | --- | --- | --- |
| cross-sectional flux | 0.25 | relative error −0.18 to −0.06 over 8 seeds | chosen |
| mass enhancement | 0.52, over the 0.25 tolerance | relative error −0.21 to −0.13 over 8 seeds | rejected |

The mass enhancement's 0.52 is plumax's code default of ±50 %.

:::{note} Decided 14 Dec 2026, not built yet
Both flux methods' accuracies become cited, 0.12 each, from @varon2018, so the mass enhancement stops being rejected by a code default and the two plans are ranked on time.
A plan through the matched filter has no known total error once its accuracy is `data_dependent`, so the sentence's 25 % tolerance is not checked on it ([#14](https://github.com/jejjohnson/geoknowledge/issues/14); [Entries](#design-knowledge-base-entries)).
:::
The bench's smaller error holds in a world built the way the matched filter assumes, so it does not rescue the plan; a researcher who believes it holds more widely writes a new declared claim, with its basis.

**What selection still cannot do.**
When an accuracy cannot be written as one relative error, selection has nothing to compare with a budget.
The two detection tests are both feasible and ranked by time alone; the bench reports that one sees fainter sources, and only a sentence that asks for a sensitivity could use that.
The criterion `sensitivity` (above, decided) is that ask.

**The type check between clauses.**
Every connective joins the output noun of one clause to the input noun of the next, and the validator requires them to be the same noun, with the same frame, grid and units.
A clause whose verb is `regrid` is the one exception to the grid: putting a field on another grid is what it does, so it keeps the frame only.
This is what rejected the first parse of the methane sentence: the retrieval gives ppm m and the mask takes kg m⁻².
A stored parse marked rejected must keep failing, and a test checks that it does.

## Decomposition

A problem parses top-down in three moves:

1. **Sentence to clauses.** The intake step splits the problem into clauses joined by connectives, and lists the facts it dropped (the residue).
2. **Clause to strategy.** Each clause is one input noun, a verb and a mood, and selection picks its strategy. Joins are type-checked.
3. **Strategy to leaves.** The chosen strategy unfolds through its `steps` to primitives; each lists the principles it requires.

If a clause has no allowed strategy, there are three causes, checked in order: it was parsed wrong, it can't be answered with the data given, or the library has a gap.

::::{div}
:class: gs-figure

<div class="gs-flow gs-kb" aria-label="The methane flux sentence, decomposed" style="max-width: 560px"><div class="gs-step gs-step-fit"><span class="gs-name">Estimate the methane flux of a point source</span><span class="gs-q">from one hyperspectral scene, given the wind</span></div>
<div class="gs-arrow"><span class="gs-arrow-label">four clauses, joined by then</span></div>
<div class="gs-step gs-step-describe"><span class="gs-name">1 · retrieve column</span><span class="gs-q">retrieve: scene → ppm m</span><span class="gs-libs">matched filter: sample mean and covariance, linear amplitude fit</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-describe"><span class="gs-name">2 · convert units</span><span class="gs-q">convert: ppm m → kg m⁻², the step the join check requires</span><span class="gs-libs">scale by a constant</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-describe"><span class="gs-name">3 · mask plume</span><span class="gs-q">mask: field → plume</span><span class="gs-libs">threshold mask</span></div>
<div class="gs-arrow"></div>
<div class="gs-step gs-step-describe"><span class="gs-name">4 · quantify flux</span><span class="gs-q">quantify a source: plume → kg s⁻¹</span><span class="gs-libs">mass enhancement: masked sum, extent along the wind, steady mass balance</span></div></div>

:::{div}
:class: gs-figcap
The sentence reads as three steps, and the type check between clauses requires a fourth: converting units, with its own assumption about the air. Each clause unfolds through its chosen method's steps (the mono line) down to primitives.
:::
::::

The sentence reads as three steps, and the join check requires the fourth: converting units is a step of its own, with its own assumption about the air's temperature and pressure.

**A sentence keeps every parse that was tried.**
An accepted parse is one reading; a rejected one is kept with its reason.
For detecting a plume, the reading "there is a plume if the flux is above zero" is stored as rejected: it is given a wind the sentence does not supply, and its answer is a rate, not a yes or no.

Swapping one strategy for another changes one line of a plan; the parse keeps its shape.
