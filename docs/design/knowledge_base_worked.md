---
title: "Seven sentences, worked"
subtitle: "Knowledge base · literature · built"
short_title: "Seven, worked"
label: "design-knowledge-base-worked"
description: "The first seven sentences told in full, as the design was built on them: each parse, what its named methods stand for, what selection decides and why, the code and the limits."
date: "2026-12-08"
---

The design was built on these seven sentences, and each one is told here as a lesson: its parse, what the named methods in it stand for, what selection decides and why, where the code is, and where the sentence runs out.
The figures and the links to each sentence's current plan are written from the entries; the prose was written when the design was, and says so where a number has moved since.
Every sentence, these seven included, is on [the sentences pages](#design-knowledge-base-sentences), written from the entries.

| Sentence | Clauses | What it exercises |
| --- | --- | --- |
| Estimate a methane flux | 4, in a chain | joins, named methods, declared error, and what the bench found against it, code links that run |
| Map sea level | 2, in two readings | parses that compete, moods that rule a method in or out, calibration |
| Detect a plume | 2, one shared with the first | a yes-or-no question, a mood with a parameter, an accuracy nobody can declare |
| Map a methane column | 2, the shape of the second | reuse: whether another application can use the general methods unchanged |
| Find heatwaves | 5, two of them inside groups | time in the nouns, groups the data defines, an answer that is a table |
| Estimate a return period | 3 or 5, by reading | two readings, four methods for one clause, methods ruled out by what is declared |
| Rank facilities | 5, one inside a group | records in place of fields, matching and ordering |
| Find a change in an emission rate | 2, in a chain | a series with no grid, a method that keeps a running state, the first seeds that a clause binds |
| Find the dominant tides | 3, in two readings | readings that are not evenly spaced, an answer in frequency, two readings that the gaps decide between |
| Estimate a sea level trend | 2, in a chain | a table operation ahead of a fit, an error that the plain fit states wrongly |
| Find the scenes over a site | 3, in a chain | a fourth application, and methods whose cost is what is read |
| Estimate a detection probability | 2, in a chain | a yes-or-no outcome fitted on a ratio, an answer another sentence is given |
| Estimate annual emissions from overpasses | 1 | an overpass with no plume as evidence, a model of a source that is not always on |
| Group detections into sources | 3, one inside a group | clustering, an anti-join, an answer judged on its latency |
| Invert a basin's emissions | 3, the first shared with the column map | a Jacobian of a transport model, an answer that says how much of it is the prior |
| Derive geostrophic currents | 1 | a sentence that starts from another's answer, a balance that fails at the equator |
| Track ocean eddies | 4, the last inside a group | the same feature on two days, the heatwave's steps in another application |
| Fill cloud gaps | 2, in a chain | gaps that are not random, an error measured where the data are missing |
| Forecast sea level | 2, in a chain | the first forecast, a reference forecast that costs nothing |
| Attribute a heatwave to warming | 2, in a chain | a climate never observed, the return period's fit with another covariate |
| Map a flood | 2, in a chain | a new sensor, a rare class that a threshold over the whole scene cannot see |
| Compare two detectors | 1 | evidence that is paired, a test that ignores the pairing |
| Measure labeller agreement | 1 | agreement that chance gives |
| Choose scenes to label | 1 | a cost that is a person's time, a sample that is no longer random |
| Seventeen sentences from the numerical methods and scientific ML courses | 1 each | steppers inside and past their limits, a spectral derivative, a spline, a variogram, particles, verification and twins, a Kalman update, sensitivity, minibatches, variational inference, blocked validation, a proper score, decisions |
| Sixteen sentences from the operators course | 1 each | solves, quadrature, convolutions direct and through the FFT, conservative fluxes, splitting, restriction and prolongation, Green's functions, regularisation, footprints by rows and by emulator, modes of variance and of frequency |
| Fifteen sentences from the courses' tables of contents | 1 or 2 each | joins on time and on intervals, spatial indexes, graph walks, flows, sketches, sliding windows, reductions over more than memory holds |

## 1. Estimating a methane flux

Its current reading, plan and verdicts are on [its application's page](#sentence-estimate-methane-flux).

> Estimate the methane flux of a point source from one hyperspectral scene, given the wind.

### The parse

```{include} sentences/parses/estimate_methane_flux.md
```

The sentence stores a second parse, marked rejected, without the conversion step.
The validator rejects it at the join:

```text
retrieve_column outputs column_enhancement_field (ppm m)
but mask_plume takes column_mass_field (kg m-2)
```

The conversion is a step of its own because it carries an assumption of its own, the temperature and pressure of the air.

The last step needs two things, the column mass and the mask, and "then" hands over one.
The noun `plume` holds both:

```yaml
id: plume
parts: {field: column_mass_field, mask: plume_mask}
main: field
```

### What the named methods stand for

Each name is an entry that lists its steps.

**matched filter**

1. `sample_mean_covariance` (estimate statistics): μ, Σ from the scene itself
2. `linear_amplitude_fit` (retrieve): α̂ = (y − μ)ᵀ Σ⁻¹ t / (tᵀ Σ⁻¹ t)

**threshold mask**

1. `threshold_above_background` (mask): cells above median + k σ
2. `connected_components` (traversal): groups of cells that touch
3. `binary_dilation` (transformation): the largest group, grown by a few cells

**integrated mass enhancement (IME)**

1. `masked_sum` (integrate): m = A Σ_masked Ω; plume mass, kg
2. `extent_along_direction` (integrate): L = downwind extent; plume length, m
3. `steady_mass_balance` (quantify a source): Q = U · m / L; source rate, kg s⁻¹

**cross-sectional flux**

1. `transect_integrals` (integrate): λ_k = ∫ Ω(x_k, y) dy; mass per metre
2. `steady_mass_balance` (quantify a source): Q = U · mean λ_k

Here y is the spectrum of one pixel, μ and Σ the mean and covariance of the scene's spectra, t the target signature, α̂ the retrieved amount, Ω the column mass, A the pixel area, U the wind speed, and λ_k the mass per metre of plume on transect k.

Three things the trees make visible:

- The matched filter takes its background from the same pixels that hold the signal. The requirement "most pixels are free of methane" belongs to its first step, not to the fit.
- The two flux methods share their last step and differ only in how they get the mass per metre of plume.
- That last step is an inversion. It assumes a steady plume and solves for the source, which is why both methods are filed under `quantify_source` and not under `integrate`.

Each entry also says what its name hides.
For the mass enhancement: that the wind should be an effective speed for the whole plume, and how the plume length is defined.

### Selection

| Clause | Strategy | Verdict | Reason |
| --- | --- | --- | --- |
| retrieve_column | matched filter | admitted | |
| | iterative least squares | infeasible | declared time 4810 s is over the hour |
| | band ratio index | wrong answer | gives a relative index, not physical units |
| | linear amplitude fit | unbound | could run with a background from elsewhere; no binding |
| convert_column_units | scale by a constant | admitted | |
| mask_plume | threshold mask | admitted | |
| | learned segmentation | undetermined | no trained model declared |
| quantify_flux | mass enhancement | admitted | |
| | cross-sectional flux | admitted | |
| | steady mass balance | unbound | a step of the two above |

Two plans follow, and the tolerance is 25 %.

| Plan ends in | Declared error of the chain | Feasible | Bench caveat (`permian_point_source_v1`, referee rung) |
| --- | --- | --- | --- |
| cross-sectional flux | √(0.10² + 0.03² + 0² + 0.20² + 0.10²) = 0.25 | yes, chosen | relative error −0.18 to −0.06 over 8 seeds |
| mass enhancement | √(0.10² + 0.03² + 0² + 0.50² + 0.10²) = 0.52 | no | relative error −0.21 to −0.13 over 8 seeds |

The declared terms are the retrieval, the conversion, the mask, the flux method and the wind; the 0.50 for the mass enhancement is plumax's code default.
Selection ranks on the declared column and picks the cross-section.
The bench ran both whole chains with the wind exact, and what it found sits beside each plan as a caveat: the mass enhancement did better there than its declared ±50 %, but in a world built the way the matched filter assumes, so the number does not rescue the plan.

A chain can break a budget that every step meets.
With the wind's uncertainty set to 0.30, every clause still admits a strategy and no plan is feasible.

### In the code

| Strategy | GeoStack | Status |
| --- | --- | --- |
| matched filter, as its two steps | radtrax `estimate_mean`, `estimate_cov_empirical`, `apply_image`, `score_std` | run |
| matched filter, as one operator | radtrax `ColumnEnhancement`, which chains those pieces and a target builder | read |
| scale by a constant | plumax `convert_column_units` | run |
| threshold mask | plumax `plume_mask`, with `dilate` from its vetting module | run |
| mass enhancement | plumax `IMEEstimate`, `plume_length` | run |
| cross-sectional flux | plumax `CrossSectionalFlux` | run |

The bench runs every link marked run, in geobench's `kb_geostack` stage; how the GeoStack chain compares with the NumPy one is on its results page.
radtrax has the pieces of the matched filter and not the loop that re-estimates the background away from the plume, so the bench keeps that loop.

plumax's unit factor for one ppm m is 6.7848e-7, the clause's to 0.01 %.

Where the code and the entries choose differently:

| Step | Entry | Code |
| --- | --- | --- |
| Background of the matched filter | the whole scene | the whole scene, one per cluster of pixels, or one per local window |
| Plume length | extent along the wind | largest distance between plume pixels, or skeleton length |
| Threshold | k background standard deviations | absolute, Otsu or percentile |
| Groups kept | the largest | every group above a minimum area |
| Transects | relative to the mask | at a fixed spacing from a source position |

Each row is a setting the strategy should expose.

The entries say the two flux methods share `steady_mass_balance`.
In plumax the balance is written once inside each operator, and neither the mass sum nor the balance can be called on its own.
plumax issues 484 and 485 propose the split and a common result type.

### Limits

- The spectrometer is linear in the column, so the bench cannot show a matched filter underestimating a strong plume.
- The bench's errors are for one steady plume with a known wind, the easy case.

## 2. Mapping sea level

Its current reading, plan and verdicts are on [its application's page](#sentence-map-sea-surface-height).

> Map the sea level anomaly on a regular grid from the along-track altimetry of several satellites, with a calibrated error in every cell.

### The parses

The sentence has two readings, both stored as accepted.

```{include} sentences/parses/map_sea_surface_height.md
```

Scattered data needs its positions, so the input noun is a compound, and so is the answer, which carries its own uncertainty:

```yaml
id: along_track_sla
parts: {values: sla_values, coordinates: track_coordinates, flags: track_flags}

id: sla_map_estimate
parts: {mean: sla_field, variance: sla_variance_field}
main: mean
```

### What the named methods stand for

**local optimal interpolation: for each grid cell**

1. `nearest_observations` (select): the m closest measurements
2. `optimal_interpolation` (map): x⋆ = G y,; Σ_x|y = Σ_x − G H Σ_x

**4D-Var: repeat until the cost stops falling**

1. `model_trajectory` (forecast): x_t = M(x₀)
2. `observation_operator` (observe): ŷ_t = H_t x_t
3. `weighted_misfit_cost` (accumulation): 𝒥 = background term + data misfit
4. `adjoint_gradient` (transformation): ∇𝒥, carried back through the model
5. `descent_update` (inversion): x₀ ← x₀ − P ∇𝒥

**4D-Var with a Laplace posterior**

1. `variational_assimilation` (assimilate): the best initial state
2. `laplace_covariance` (estimation): Σ_x|y ≈ (Jᵀ Σ_ε⁻¹ J + Σ_x⁻¹)⁻¹

Here y is the measurements, H the operator that samples the grid at their positions, Σ_x the prior covariance, Σ_ε the observation-error covariance, G = Σ_x Hᵀ (H Σ_x Hᵀ + Σ_ε)⁻¹ the gain, x⋆ the estimate and Σ_x|y its covariance; x₀ is the initial state, M the model, 𝒥 the cost, P a preconditioner and J the Jacobian of the observations with respect to x₀.

Of the five steps of 4D-Var only the last inverts.
The name hides four choices (the model, the background covariance, the window and the minimiser) and one fact: on its own it returns a best state and no error.

### Selection

| Clause | Strategy | Verdict | Reason |
| --- | --- | --- | --- |
| select_valid_tracks | flag predicate | admitted | runs once per satellite |
| map_sla | local optimal interpolation | admitted | |
| | optimal interpolation | infeasible | declared time 24 000 s is over the budget |
| | inverse distance weighting | wrong answer | gives no calibrated interval |
| | learned interpolator | undetermined | no trained model declared |
| assimilate_sla | 4D-Var with a Laplace posterior | infeasible | declared time 116 160 s is over the budget |
| | 4D-Var | wrong answer | gives a best estimate, not a calibrated interval |

One plan is feasible: the flag filter, then local optimal interpolation, at 321 s.
The two readings use different verbs, and a strategy has one verb, so the methods compete across parses, in one ranked list.

The question decides what is allowed.
Asked for a best estimate per cell, plain 4D-Var is admitted, at 960 s.
Asked for a calibrated error, it is a wrong answer, and its pairing with a Laplace posterior answers the question and is too costly here.
"Not possible" and "possible, and too costly here" are different things to tell someone.

The same holds inside one method: optimal interpolation needs a declared covariance to give a best linear estimate, and Gaussian noise as well only when its variance is read as an interval.

The plan's error reads "to be measured".
A matched filter can declare about 10 %; a map cannot, because its error depends on where the tracks fall.

### In the code

| Strategy | GeoStack | Status |
| --- | --- | --- |
| optimal interpolation | gaussx `conditional`, with kernellib `Matern` for the covariance | run |
| optimal interpolation, as an operator | vardax `OptimalInterpolation`, gaussx `linear_gaussian_update` | read |
| nearest observations | kernellib `nearest_neighbors`, which finds neighbours within one set | read |
| local optimal interpolation | not found: there is no neighbour-limited form | searched |
| flag predicate for along-track points | not found: geotoolz decodes quality bands of images only | searched |
| 4D-Var | vardax `StrongFourDVar`, `rollout`, `GridPointObs`, and its minimisers | read |
| Laplace posterior | vardax `LaplaceCovariance`, the default posterior of `StrongFourDVar`; also `EnsembleCovariance` | read |

Two things the code says that the names do not.
There is no hand-written adjoint model in vardax: the gradient comes from automatic differentiation through the rollout, with checkpointing to bound memory.
And the minimiser, "quasi-Newton" in the entry, is BFGS by default.

The method this sentence selects, local optimal interpolation, is the one with no GeoStack code.
With `--backend geostack` the bench assembles it from what exists: a SciPy neighbour search, then kernellib's Matérn covariance and gaussx's Gaussian conditional for each cell, mapped over the cells.
How it compares with the NumPy notation is on the bench's results page.

### Limits

- The truth is a random field at one instant, not an ocean model. It tests the statistics of mapping and nothing about dynamics or time.
- The `assimilate` parse has never been run on the bench, so no vardax code is run.
- After "for each satellite" the measurements of all satellites are treated as one set, and nothing in the parse says so.

## 3. Detecting a plume

Its current reading, plan and verdicts are on [its application's page](#sentence-detect-methane-plume).

> Decide whether one hyperspectral scene holds a methane plume from a point source, with at most one false alarm in a hundred empty scenes.

### The parse

```{include} sentences/parses/detect_methane_plume.md
```

The question is the first with a parameter:

```yaml
question: {kind: boolean, requirement: false_alarm_rate_at_most, params: {rate: 0.01}}
```

The sentence stores the tempting reading, "there is a plume if the flux is above zero", as a rejected parse made of the four clauses of the first sentence.
Two checks reject it.
The flux clause is given a wind that this sentence does not supply, and its answer is a rate with an interval, not a yes or no.
The reason behind both: a mask always marks something, so a flux can be computed from an empty scene.

### What it added to the vocabulary

| New | Entry | Why the existing words did not serve |
| --- | --- | --- |
| a verb | `detect`, a kind of classification | `mask` labels every cell; this labels the scene |
| a noun | `decision`, and `plume_detection` | no noun held one yes or no |
| two principles | `multiple_comparisons`, `detection_limit` | what goes wrong here is not an error of size |
| a step | `empirical_null_quantile` | a limit that comes from simulated noise, not from a formula |

The core lists did not change.

### Selection

| Strategy | What it looks at | Verdict |
| --- | --- | --- |
| peak exceedance test | the largest cell, against a threshold set for the whole scene | admitted |
| connected excess test | the largest group of touching cells above 2 σ, against a size limit from simulated noise | admitted |
| learned scene classifier | a fitted network | undetermined: no trained model declared |

**connected excess test**

1. `threshold_above_background` (mask): cells above median + k σ
2. `connected_components` (traversal): groups of cells that touch
3. `empirical_null_quantile` (estimate statistics): the size noise alone reaches in 1 scene of 100

Both plans are feasible, at 130 s and 136 s, and neither can declare an accuracy: the chance of seeing a source depends on its rate.
The sentence asks for no sensitivity, so selection ranks them by time and picks the peak test.

### In the code

| Strategy | GeoStack | Difference |
| --- | --- | --- |
| peak exceedance test | radtrax `detection_threshold` | a per-pixel threshold; the correction for the number of pixels is left to the caller |
| empirical null quantile | plumax `null_pvalue`, `null_masks` | a p-value, from rotated copies of a mask inside the scene, not from simulated noise |
| connected excess test | not found | the steps exist apart; nothing sets a size limit for a whole scene |
| learned scene classifier | not found | |

### Limits

- The scenes have white noise. Real retrieved fields have clutter that looks like plumes, which is what plumax's vetting is for, and which neither test here would survive.
- The reused clause asks for physical units in every cell, so the band ratio index is rejected, though an index would serve detection.
- The tests run in NumPy only.

## 4. Mapping a methane column

Its current reading, plan and verdicts are on [its application's page](#sentence-map-methane-column).

> Map the column-averaged methane over a basin on a regular grid from the soundings of several overpasses, with a calibrated error in every cell.

This sentence was written to test one claim: that the general layer is general.
It asks of methane what the second sentence asks of sea level, so every method it needs should already exist.

### The parse

```{include} sentences/parses/map_methane_column.md
```

### What it reused, and what it had to bring

| | Count | Which |
| --- | --- | --- |
| General strategies reached | 5 | flag predicate, nearest observations, optimal interpolation and its local form, the learned interpolator |
| Of those, already used by the sea level sentence | 5 | all of them |
| Strategies added or edited | 0 | |
| Entries added | 9 | seven nouns and two clauses, all filed under methane |
| Entries moved | 1 | `regional_grid`, from the ocean's nouns to the nouns the field shares |

Selection gives the same answer as for sea level: one feasible plan, the flag filter then local optimal interpolation, at 15 s.
Dense optimal interpolation is infeasible here too, at 222 656 s for 60 000 soundings.

Two things did need changing, and neither was a strategy:

- **The bindings are a copy.** `map_xch4` binds the same three strategies as `map_sla`, with other nouns and `ppb` for `m`. Nothing lets two clauses share a binding.
- **A noun was in the wrong place.** The grid a map is asked on was filed under the ocean, and the rule that one application may not build on another refused it. It is now shared.

### Limits

- The reuse was chosen to succeed: the same verb, the same question, another unit. It shows the mapping methods are general and says nothing about the retrieval, the mask or the detection tests.
- Real soundings have errors that depend on surface brightness and aerosol, which a random field with white noise does not have.
- The bench runs the sea level backend on this scenario unchanged, in its `kb_geostack` stage.

## 5. Finding heatwaves

Its current reading, plan and verdicts are on [its application's page](#sentence-find-heatwave-events).

> From 40 years of daily maximum temperature on a regional grid, find every heatwave: when it started, how long it lasted, how far it reached and how hot it got.

The first sentence with time in it, from a third application, extremes.
It was chosen to break things: its fields run over time, it loops over groups that the data defines, and its answer is a table.

### The parse

```{include} sentences/parses/find_heatwave_events.md
```

### What the name hides

"Heatwave" is a name for five steps, and each carries a choice.

| Step | Method | The choice it hides |
| --- | --- | --- |
| threshold | `empirical_quantile` | the quantile (90 %), the window of days, and whether the baseline is the whole record |
| comparison | `exceeds_reference` | where the reference comes from |
| persistence | `minimum_run_length` | the least number of days (3), and whether a short gap ends a run |
| joining | `connected_components` | what "touch" means: in space only, or from one day to the next as well |
| summary | `region_summary` | which numbers, and their units |

### What it changed in the grammar

| Change | Why the sentence needed it |
| --- | --- |
| A contract's dims may be symbols, filled by the binding | every strategy was written for `[cell]` or `[obs]`; an element here is a cell on a day |
| A binding may lift a strategy over dims its contract does not mention | a run of days is found in each cell alone |
| `group by`, a fifth connective, with `grouped` in the binding | "for each day of the year" and "for each heatwave" loop over groups the data defines, not over a count the sentence gives |
| Three general nouns: a field over time, labels over time, labels along time | no noun had time in it |
| A table as a compound of columns | the answer is one record per heatwave, and its fields have different units |

### What it reused, and what it had to bring

| | Count | Which |
| --- | --- | --- |
| General strategies reached | 5 | the five above |
| Of those, already there | 1 | `connected_components`, a step of the plume mask and of one detection test |
| Edited | 1 | the same: its dims became a symbol, and it gained an answer of its own, having only ever been a step |
| Added, general | 4 strategies, 3 nouns | none knows what a heatwave, a temperature or a calendar is |
| Added, extremes | 11 nouns, 5 clauses, 1 sentence | four of the nouns are the columns of the table |

Two of the new general words are now offered to older clauses and found unbound there: `exceeds_reference` to the plume mask, and `minimum_run_length` wherever something is selected.
No earlier sentence selects a different plan.

### Selection

One plan is feasible, and it is the only one: every clause has one method that fits.

| Clause | Repeats | Time |
| --- | --- | --- |
| estimate the threshold | 366 days of the year, in each of 10 000 cells | 91 s |
| mark the hot days | 366 days of the year, in each of 10 000 cells | under 1 s |
| keep persistent heat | in each of 10 000 cells | under 1 s |
| join into heatwaves | once | 1 s |
| summarise | 500 heatwaves | under 1 s |

The whole plan is 93 s against a budget of an hour, all on illustrative costs.
Its accuracy is left to be measured: how well a 90 % quantile is known from one group's days depends on the data.

### In the code

| Method | GeoStack | Status | How it differs |
| --- | --- | --- | --- |
| quantile | pyrox-xtreme `quantile_threshold` | read | over all of time in each cell; no grouping by day of the year |
| run length | pyrox-xtreme `decluster_runs` | read | finds runs and reduces each to one value; no minimum length, and a gap setting the entry does not have |
| joining | geotoolz `label_components` | read | a two-dimensional mask only, so it cannot join one day to the next |
| summary | geotoolz `RegionProps` | read | a two-dimensional label map; no start and no duration |
| comparison | none | searched, not found | pyrox-xtreme compares inside its block statistics and returns no marked field |

No link is run.

### Limits

- Nothing has computed a heatwave: the sentence is checked for its joins, its dims and its selection only.
- The table's first three columns are counts of steps and cells. Turning them into days and square kilometres is a conversion no clause does yet.
- The two comparisons inside the first group write their answer back to each day; the binding shows that by its dims and nothing names it.

## 6. Estimating a return period

Its current reading, plan and verdicts are on [its application's page](#sentence-estimate-heat-return-period).

> From 40 years of daily maximum temperature averaged over a region, say how often a given temperature is reached, at the start of the record and now, with an interval.

The second sentence from extremes.
The heatwave sentence had one method for each clause; this one was written to give selection something to decide.

### The parses

Two readings are accepted, and they are the two classical ways into extreme values.

```{include} sentences/parses/estimate_heat_return_period.md
```

### Selection

The fitting clause has four methods, and what the sentence declares about its data rules out three.

| Method | Verdict | Why |
| --- | --- | --- |
| posterior sampling | admitted | |
| maximum likelihood | wrong answer | its interval is a large-sample formula, and the sentence declares 40 values for four parameters |
| bootstrap | wrong answer | it draws years at random as if they were interchangeable, and the sentence declares a trend |
| L-moments | wrong answer | it gives a best estimate and no interval |

Change what is declared and the answer changes: with a long record, maximum likelihood is admitted and is faster; without a trend, the bootstrap is admitted.
Each reading is left with one feasible plan, both well under a second on illustrative costs.

**The interval comes from the draws.**
A fit is kept as draws of its parameters, not as a mean and a covariance.
The return period method reads one set of parameters and gives one number; the last clause applies it to every draw, which gives one return period per draw, and that is the interval.
No error formula is assumed, so the large-sample reasoning that ruled out maximum likelihood is not let back in one clause later.
Nothing ranks the two readings but time, which says nothing here: the choice between them rests on how many peaks a threshold leaves and how well each family holds, and neither is a cost the entries state.

### What it reused, and what it had to bring

| | Count | Which |
| --- | --- | --- |
| General strategies reached | 13 | |
| Already there, from another application | 2 | the downhill update and the error from the curvature, both steps of the ocean's assimilation |
| Already there, from the heatwave sentence | 2 | the quantile and the comparison, used here with no grouping |
| Edited | 2 | the two assimilation steps: their dims became a symbol |
| Added, general | 10 strategies, 3 nouns, 2 verbs, 2 principles, 2 properties | none knows what a heatwave is |
| Added, extremes | 16 nouns, 8 clauses, 1 sentence | |

`group by` served a second time, for "each year".
The grouping the heatwave sentence had to invent was not edited.

### In the code

| Method | GeoStack | Status | How it differs |
| --- | --- | --- | --- |
| annual maximum | pyrox-xtreme `temporal_block_maxima` | read | grouping and maximum in one call |
| declustering | pyrox-xtreme `decluster_runs` | read | returns an array as long as its input, with each peak at the end of its run |
| log-likelihood | pyrox-xtreme `gev_log_prob`, `gpd_log_prob`, `ipp_log_prob` | read | one family each, per value; the sum and the sign are the caller's |
| maximum likelihood | pyrox `EnsembleMAP` | read | several optimisations from different starts; whether it returns a covariance was not checked |
| posterior sampling | pyrox-xtreme's two NumPyro distributions | read | the model and the sampler are the caller's |
| return period, block maxima | pyrox-xtreme `nonstationary_return_period` | read | one effective period over a run of years, not one at each time asked |
| return period, peaks | pyrox-xtreme `gpd_return_level`, `hpp_return_period` | read | the two halves exist apart; nothing joins them or moves the rate with time |
| bootstrap, resampling, L-moments | none | searched, not found | |

The return-period functions are pure JAX, so applying them to every draw is a `vmap`.

So the stack has every ingredient of both readings and no recipe for either: nothing fits a distribution with a trend.

### Limits

- Nothing has fitted anything: the sentence is checked for its joins, its dims and its selection only.
- Maximum likelihood also returns draws, taken from the Gaussian its curvature gives. Its large-sample assumption is then inside the draws, and only its precondition says so.
- "A large enough sample" is a yes or no the sentence declares. It is really a number that depends on the family and on how far into the tail the level sits.
- The two readings tie.

## 7. Ranking facilities

Its current reading, plan and verdicts are on [its application's page](#sentence-rank-facilities-by-unreported-methane).

> Rank the facilities of a basin by how far the methane detected over them in a year is above what they reported.

The first sentence with no field in it.
Its nouns are records: detected plumes, and a register of facilities.
It is filed under methane, because its plumes are what the flux sentence produces.

### The parse

```{include} sentences/parses/rank_facilities_by_unreported_methane.md
```

### What it used for the first time

| | |
| --- | --- |
| Two core verbs | matching and ordering had no clause until now; of the eleven, only flow and simulation are still unused |
| A question kind | an ordered list |
| A table as columns | `facility_register` is a compound of `facility_locations` in m and `reported_emissions` in t/yr, sharing the dim `[facility]` |
| A group key that is a column | the average groups the plumes by `attributed_plumes.facility` |

### Selection

The matching clause has three methods, and the basin decides.

| Method | Verdict | Why |
| --- | --- | --- |
| upwind weighted match | admitted | the wind direction is given |
| nearest neighbour | wrong answer | the sentence declares a dense basin, where the closest facility is not the likely one |
| containment join | wrong answer | no facility outlines are given, only points |

Declare the facilities well separated, and the nearest neighbour is admitted and faster.
Take the wind direction away, and nothing can attribute: no plan is feasible.

### What it reused, and what it had to bring

| | Count | Which |
| --- | --- | --- |
| General strategies reached | 7 | |
| Already there | 2 | the unit conversion of the flux sentence, and the neighbour search that is a step of local interpolation |
| Edited | 1 | the unit conversion: its dims became a symbol, so an element can be a facility |
| Added, general | 7 strategies, 1 verb, 2 properties | three ways to match, an average, a difference, a sort and a top-k |
| Added, methane | 13 nouns, 5 clauses, 1 sentence | |

`group by` served a third time with no edit, apart from letting its key be one part of a compound noun.

### In the code

| Method | GeoStack | Status | How it differs |
| --- | --- | --- | --- |
| nearest neighbour | kernellib `nearest_neighbors`, `radius_neighbors` | read | neighbours within one set, to build a graph; no pairing of two sets |
| sort, top-k | pipekit `SortBy`, `Take` | read | on lists of items, returning the items; top-k is a full sort |
| average per group | pipekit `GroupBy`, `Reduce` | read | the grouping and a general fold; the mean is the caller's |
| upwind match, containment join | none | searched, not found | nothing in the stack pairs a plume with a source |

Attribution, pairing what was detected with who emitted it, has no code in the stack.

### Limits

- The ranking is only as fair as the sampling. A facility looked at more often has more plumes, and one that emits below the detection limit has none. Both facts are in the residue, and the average's entry says so only in words.
- "Emits all year at the average rate of the days it was seen" is a setting of the unit conversion, and it is the largest assumption in the chain.
- No uncertainty is carried: the answer is an order with no statement of how sure it is.
- Nothing computes.

## Across the first seven sentences

**What was shared.**
The core lists, the cost criteria and the chain rules served all seven; the fifth added a connective and made dims bindable, and the sixth and seventh used both.
One clause, `retrieve_column`, is used by two sentences.
Three steps are used by more than one named method: `steady_mass_balance` (both flux methods), `observation_operator` (4D-Var and iterative least squares), and `threshold_above_background` with `connected_components` (the threshold mask and the group test).
The fourth sentence reuses whole methods across applications, the mapping ones.
The fifth reuses one step from another application, and adds four general methods of its own.
The sixth takes two steps from the ocean's assimilation and two methods from the fifth.
The seventh reuses the unit conversion and the neighbour search.
Of the 57 general strategies, nine now serve two applications, 24 only methane, 13 only extremes, five only the ocean and six are reached by no plan.

**Where the code is.**
Of 38 strategies, 33 have links to GeoStack code and five have a recorded search that found nothing.
Eight of the links are run by the bench: the whole methane plan, and the mapping step of the sea level plan.
Fourteen general strategies are implemented in radtrax and plumax, not in a Core library: the matched filter's two steps, the unit conversion, the masked sum and the mass balance among them.
Code that any field could use sits where only methane users will find it.

**What the pages showed.**
`python -m geokb render` writes a page per strategy from the entries.
Two steps of the iterative retrieval, `forward_jacobian` and `gauss_newton_update`, have a summary and an equation and no contract, and their pages say so.

**How far the numbers can be trusted.**
Every time and memory cost is a count of operations turned into seconds with one hand-picked rate per machine.
The bench has measured the accuracy of four chains, each on one scenario at the referee rung, the first of the three rungs of realism in [Evidence](#design-knowledge-base-evidence) (a steady Gaussian plume seen through a linear spectrometer with white noise, the world the matched filter assumes); those numbers are claims in the encyclopedia, not costs the entries declare.
