---
title: "A scoring step for GeoBench: the proposal"
subtitle: "GeoKnowledge · the method loop"
short_title: "The scoring proposal"
label: "method-loop-scoring-proposal"
description: "The proposal of 23 December 2026 to save what each method predicted, score it in a step of its own, and test whether one deciding score is the right rule, with a note on what has been decided since."
date: "2026-12-23"
keywords: [scoring, benchmarks, diagnostics, double penalty, GeoBench, diagnostix]
---

:::{important} A proposal, kept as it was written
This is the proposal that started [the evaluation track](#method-loop-evaluation), written on 23 December 2026 **before** anything was built. "Today" and "new" on this page mean that morning. It is kept so that the plan can be read beside what came of it, and the table below says what has changed since.
:::

(method-loop-scoring-proposal-since)=
## What has happened since

:::{table} The proposal's open points, and where they stand on 25 December 2026.
:label: tbl-method-loop-proposal-since
| In the proposal | Since then |
| --- | --- |
| The pilot on the Gulf Stream forecast | **Built.** Its code and results came in with [GeoBench pull request 86](https://github.com/jejjohnson/geobench/pull/86), and [the pilot's page](#method-loop-scoring-pilot) shows what it found |
| Four rules to compare | **Six were compared.** A margin was added, alone and with the guard, and "no single verdict" was tried as "any one score" |
| Is one deciding score the right rule? | **Decided: one score, with a margin** larger than its spread between the held-out parts, where a problem has a few comparable parts |
| Whether to change the old verdicts | **Eight wins become fails,** in [pull request 87](https://github.com/jejjohnson/geobench/pull/87), shown on [the page of verdicts](#method-loop-margin-verdicts) |
| A guard against blur | **Decided: no guard.** A map that wins by being blurred is never refused. Where a test scores sharpness too, that is shown beside the win |
| The next scenario, `temperature_carried_three_days_v1` | Not started. The scenario itself is on GeoBench's main branch now |
:::

The proposal follows.

## Summary

GeoBench should save what each method predicted, and compute its diagnostic scores in a separate step, from a list written before the run. The pilot starts with one score that decides pass or fail, and up to three diagnostics that explain why a method won or lost. It also tests whether one deciding score is the right rule.

The work starts with a pilot on one scenario in [geobench](https://github.com/jejjohnson/geobench): `gulf_stream_temperature_forecast_v1`, which forecasts maps of sea surface temperature in the Gulf Stream. The other scenarios keep their scores as they are.

### What was decided first

Three points were settled before the work began. Everything else in the proposal is a suggestion, and whoever builds it may improve on it.

1. **The pilot goes ahead**, on this one scenario.
2. **The scoring code may import `diagnostix`**, and no other GeoStack library, in one new folder: `src/geobench/scores/`. Today `AGENTS.md` in geobench allows these libraries only in `src/geobench/kb/backends/geostack/`, so that rule has to be updated.
3. **The "one score" rule is relaxed, and open to challenge.** `docs/toy/protocol.md` allows one score per test today. The pilot starts with one deciding score plus up to three diagnostics. Whether a single deciding score is right at all is also in question, and the pilot has to answer that from evidence. [The section on that rule](#method-loop-scoring-proposal-rule) says how.

## The problem today

Each runner in `src/geobench/kb/runners/` computes its own scores, and the predictions are thrown away. Most scenarios on real data report squared error against one rival, and a few add coverage, CRPS or the slope a front keeps. Adding a metric means editing the runner and running the method again.

The pilot scenario shows what this hides. It forecasts the temperature map ten days ahead, for 2016 to 2019.

:::{table} The scenario before the pilot.
:label: tbl-method-loop-proposal-today
| Method | Typical error (RMSE) |
| --- | --- |
| Linear inverse model, 30 patterns (the method under test) | 1.28 °C |
| Rival 1: today's departure from the season, kept as it is | 1.36 °C |
| Rival 2: today's departure, fading at each cell's own rate | 1.22 °C |
:::

The method beats rival 1 and loses to rival 2. A fading departure is also a flatter map, and squared error rewards flat maps. A sharp front placed slightly wrong is charged twice: once where it is missing, and once where it appears. This is the double penalty. From these numbers alone, we cannot tell whether rival 2 forecasts the front better or only flattens it.

## The theory to build on

The theory is already written, in two places of GeoKnowledge. This proposal applies it and adds no new theory.

- **[The evaluation stack](#evaluation-stack)** splits an evaluation into five choices: the quantity, the condition, the reference, the metric and the attribution.
- **The GeoBench lens**, section [What a score can see](#lens-geobench-scores), sorts scores into five families: scale, representation, frame, process and phenomena.

This is where each choice sits in the bench:

:::{table} Where each choice of the evaluation stack sits in the bench.
:label: tbl-method-loop-proposal-choices
| Choice | Question | In the bench today | In this proposal |
| --- | --- | --- | --- |
| Quantity | What is scored? | The scenario file and its runner | Unchanged |
| Condition | On which held-out data? | The scenario file | Unchanged |
| Reference | Against what truth, and which rival? | The scenario file | Unchanged |
| Metric | What counts as wrong? | Inside each runner | The deciding score stays; diagnostics move to a scores file and a scoring step |
| Attribution | Which part of the model lost the information? | Not covered | Out of scope |
:::

## The design

Metrics sit in two places: they are chosen in a file before the run, and computed by a stage after it.

::::{figure}
:label: fig-method-loop-scoring-step
:no-subfigures:

```{image} ../images/method_loop/scoring_step-light.svg
:class: gs-only-light
:alt: The bench with a scoring step. The scenario file feeds the run stage, which decides the verdict and also saves the fields. The saved fields and the scores file feed the scoring stage, which writes the diagnostics. The scores file, the saved fields, the scoring stage and the diagnostics are new.
```

```{image} ../images/method_loop/scoring_step-dark.svg
:class: gs-only-dark
:alt: The bench with a scoring step. The scenario file feeds the run stage, which decides the verdict and also saves the fields. The saved fields and the scores file feed the scoring stage, which writes the diagnostics. The scores file, the saved fields, the scoring stage and the diagnostics are new.
```

Scoring becomes a step of its own, fed by saved fields. The purple boxes are new, and the others exist today.
::::


A new diagnostic then needs only the scoring stage, and the method does not run again.

### Starting rules for the scores

- **One score decides.** It stays in the scenario file and is computed as it is today. The pilot puts this rule to the test.
- **Diagnostics are named first.** The scores file, with a prediction for each, is committed before anyone sees a value. A wrong prediction stays on the record, as it does for scenarios.
- **Diagnostics never change `passed`.** They are written to a different file from the verdict. This holds until the evidence supports another rule.
- **The rival gets the same diagnostics.** A value for the method alone says little.

### Three diagnostics for a map with a front

:::{table} Three diagnostics for a map with a front.
:label: tbl-method-loop-proposal-diagnostics
| Diagnostic | What it tells us | Unit | Built from |
| --- | --- | --- | --- |
| Front displacement | How far the front is from its true place | km | `diagnostix.skill.phase_shift_error`, on the size of the temperature gradient |
| Sharpness ratio | Whether the map is as sharp as the truth, wherever its front lies | none; 1 is right | The 90th percentile of the predicted gradient, over that of the true one |
| Error by scale | Which wavelengths hold the error | °C | `diagnostix.skill.band_rmse` |
:::

A trial on made-up maps backs these three. It used 60 maps of 40 × 40 cells with a meandering front, `diagnostix` 0.0.12, and two wrong answers: the truth moved north by 3 cells (83 km), and the truth smoothed.

:::{table} The trial on made-up maps.
:label: tbl-method-loop-proposal-trial
| Score | Front moved 83 km | Front smoothed |
| --- | --- | --- |
| RMSE | 1.99 °C | 1.05 °C |
| Front displacement, from the gradient | 83 km | 0 km |
| Front displacement, from the temperature itself | 0 km (wrong) | 0 km |
| Sharpness ratio | 1.00 | 0.62 |
| Slope kept along the true front (`front_kept` in the bench today) | 0.43 | 0.40 |
:::

RMSE prefers the smoothed map, which is the double penalty. The trial also showed two traps:

- **Measure displacement on the gradient.** On the temperature itself, the function reported no shift at all.
- **`front_kept` cannot replace the sharpness ratio.** It gives almost the same value for a moved front and a smoothed one.

(method-loop-scoring-proposal-rule)=
## Is one deciding score the right rule?

This is open, and the evidence decides it. The candidate rules and the checks below are suggestions.

Both sides have a case. With several scores, every method can win one of them, which is why the protocol allows only one. But the trial above shows that one score can prefer a flattened front to a sharp one in slightly the wrong place.

### Rules to compare

:::{table} The rules the proposal wanted to compare.
:label: tbl-method-loop-proposal-rules
| Rule | A method passes when | Main risk |
| --- | --- | --- |
| One score | it beats the rival on the deciding score | it rewards a failure that score cannot see |
| One score with a guard | it also stays within a limit on a named diagnostic, such as sharpness | the limit is arbitrary |
| Several scores, all required | it beats the rival on each of them | good methods fail by chance |
| No single verdict | there is no pass or fail, only a profile of scores | every method can claim a win |
:::

### Evidence that would settle it

1. **Do the scores disagree?** For each variant and each of the four held-out years, compare who wins on RMSE with who wins on each diagnostic. If they always agree, this scenario gives no reason to change the rule.
2. **Is the disagreement real?** It should point the same way in most years, and be larger than the spread between years.
3. **Which rule gets known cases right?** Make fields whose better answer is clear in advance, such as a front moved by one cell against one that is heavily smoothed. Count how often each rule picks the better one.
4. **How often does each rule find a winner by chance?** Compare two copies of the same method that differ only in random noise. Count how often one copy passes against the other. Beating a rival by any margin on one score happens about half the time, so that is the number to compare the other rules with. This check tests the protocol's worry directly.

The pilot is one scenario with four held-out years, so checks 1 and 2 can show a problem but cannot settle the rule for the whole bench. Checks 3 and 4 use made-up fields, and can be repeated as often as needed.

### How to decide

- Write down the candidate rules, their limits and what would change your mind before looking at any result, as for the diagnostics.
- Keep the starting rules while the evidence is collected, so the committed verdicts do not move during the pilot.
- Report the four checks and the rule they support in the pilot's pull request. "Not enough evidence yet" is a valid answer, if it says what is missing.
- If another rule wins, change the verdicts in a separate pull request. geoknowledge copies the metrics files and checks that every variant behaved as its scenario expects, so that change reaches beyond geobench.

## The pilot, step by step

The pilot is one pull request to geobench. The file and function names below were checked at commit `4dc622f` of `main`; names marked *new* are suggestions.

### 1. Write the scores file before any score is seen

*New* `configs/scores/gulf_stream_temperature_forecast_v1.yaml`. It is separate from the scenario file because the run stage depends on that file, so editing a diagnostic there would run the method again.

```yaml
scenario: gulf_stream_temperature_forecast_v1
# variants of the scenario whose fields are scored
variants: [baseline, against_a_fading_departure, sixty_patterns]
diagnostics:
  - id: front_displacement
    family: representation
    predicted: "..."   # one sentence, written before the run
  - id: sharpness_ratio
    family: representation
    quantile: 0.9
    predicted: "..."
  - id: error_by_scale
    family: scale
    # wavelengths that separate the bands [km]
    edges_km: [400, 150]
    predicted: "..."
```

The band edges are the ones used in the trial, and are a choice.

### 2. Save the fields

- In `src/geobench/kb/runners/sea_temperature.py`, `_hindcast` returns squared errors only. Make it return the predicted, rival and true maps as well, for the variants marked `save_fields: true` in the scenario file.
- `_hindcast` works in departures from the season. Add the season of the target day back before saving, because a front is a feature of the full temperature.
- *New* `write_fields` and `read_fields` in `src/geobench/core/record.py`, using xarray and NetCDF, which the environment already has.
- Write one file per variant, `results/predictions/kb/<scenario>/<variant>.nc`, with `prediction`, `rival` and `reference` in float32. Its coordinates are the start day, the target day, the split, latitude and longitude.
- Expect about 30 MB per variant before compression. The files are DVC outputs, so add the folder to `.gitignore`.

### 3. Write the scores

*New* folder `src/geobench/scores/`, with one function per diagnostic. Each takes arrays and numbers and returns numbers. The core of each one is:

```python
# Shapes: T maps, of Ny × Nx cells; dy, dx in km
import numpy as np
from diagnostix import skill

# g = |∇T|, by the bench's own `steepness`
g_hat = steepness(prediction, latitudes, longitudes)  # (T, Ny, Nx)
g = steepness(reference, latitudes, longitudes)       # (T, Ny, Nx)

# front displacement: d = |s ⊙ (dy, dx)|, with s the best whole-cell shift
s = skill.phase_shift_error(g_hat, g, axes=(-2, -1)).shift  # (T, 2)
displacement = np.median(np.hypot(s[:, 0] * dy, s[:, 1] * dx))

# sharpness ratio: Q₀.₉(|∇T̂|) / Q₀.₉(|∇T|)
sharpness = np.quantile(g_hat, 0.9) / np.quantile(g, 0.9)

# error by scale, in cycles per km
bands = [(0, 1 / 400), (1 / 400, 1 / 150), (1 / 150, np.inf)]
by_map = skill.band_rmse(prediction, reference, (dy, dx), bands)  # (T, 3)
by_scale = np.sqrt(np.mean(by_map**2, axis=0))                    # (3,)
```

`steepness` is in `src/geobench/kb/backends/numpy/fields.py`. Import it; do not copy it.

### 4. Add the scoring stage

- *New* `scripts/score_scenario.py <scenario>` reads the scores file and the saved fields, and writes `results/metrics/diagnostics/<scenario>.json`. Use flat keys: `<variant>.<diagnostic>` for the method and `<variant>.baseline_<diagnostic>` for the rival, with one key per band for the error by scale. Write every value for each held-out year as well, since the checks on the one-score rule need them.
- Keep that file out of `results/metrics/kb/`, because geoknowledge copies everything in that folder. Add the `.gitignore` exceptions that `run_costs/` has, so the JSON is committed.
- In `dvc.yaml`, every scenario shares one template, which cannot declare an extra output for one of them. Move the pilot scenario to a *new* stage group, `kb_scenario_fields`, that also declares the saved fields. Then add the group to `test_every_scenario_has_a_stage` in `tests/kb/test_record.py`.
- *New* stage `kb_scores@<scenario>`. It depends on the script, `src/geobench/scores`, `src/geobench/core/record.py`, `src/geobench/kb/backends/numpy/fields.py`, the scores file, the saved fields and `pixi.lock`.
- Run it with `pixi run -e geostack`. `diagnostix` 0.0.12 is already locked there, brought in by another library. List it under `[tool.pixi.feature.geostack.pypi-dependencies]` in `pyproject.toml`, since the bench would now import it directly. The default environment does not have it, so the tests of the scores skip there, as those in `tests/kb/test_mapping_geostack.py` do.
- The scenario stages depend on all of `src/geobench`, so every edit to a score would rerun every scenario. Replace that dependency with `src/geobench/core`, `src/geobench/worlds` and `src/geobench/kb`. All scenarios then rerun once, for this change.

### 5. Report

- Add a diagnostics table to the scenario's section of `docs/kb/results.md`, written by `scripts/results_tables.py`.
- State which predictions were wrong.
- Update the "one score" rule in `docs/toy/protocol.md`, the import rule in `AGENTS.md` and the module map in `.claude/rules/code.md`. In the protocol, write the starting rule, or the rule the evidence supports.

### Done when

- The files in `results/metrics/kb/` are unchanged after the full rerun.
- The RMSE computed from the saved fields matches the committed RMSE to 5 significant digits, for the method and the rival.
- Changing a diagnostic in the scores file makes only `kb_scores` stale, by `pixi run dvc status`.
- A field moved by a known number of cells returns that displacement, and a sharpness ratio near 1.
- A smoothed field returns no displacement, and a sharpness ratio below 1.
- A perfect prediction returns 0 km, 1 and 0 °C.
- The squares of the band errors add up to the mean squared error.
- A field with a gap raises an error that names the variant.
- The scenario still runs in under a minute, and the pull request gives the time of the scoring stage.
- The pull request reports the four checks on the one-score rule, and says which rule they support.
- `pixi run check`, `pixi run capabilities` and `pixi run docs` pass.

## Limits, order of work and reading list

### What to watch for

- **The reference is itself smooth.** NOAA's daily temperature product is interpolated, so errors at the shortest wavelengths say little about the real sea.
- **Displacement comes in whole cells.** One cell is about 28 km north to south and 22 km east to west, so smaller shifts read as 0 km.
- **One shift per map is crude.** A meander that moves north in one place and south in another can average to nothing.
- **`band_rmse` treats the box as periodic.** The box is not, so its edges add some error to every band.

### Order of work

1. Wait for the Gulf Stream height tests to merge. They are on the branch `claude/project-thread-wh8761`, and they edit `dvc.yaml` and `scripts/run_scenario.py` too.
2. Build the pilot, and show the maintainer the diagnostics table with the evidence on the one-score rule.
3. If it earns its place, extend it to `temperature_carried_three_days_v1`, which is on that same branch. It moves the temperature map with the currents for three days, and its error rises from 0.86 to 1.26 °C. It keeps 99% of the slope along the true front, so smearing is an unlikely cause, and displacement is the next thing to measure.

### Out of scope

- Other scenarios, including the cloud gaps, whose scores cover only the cells under cloud.
- Scores for probabilities, detections and drifters. They fit the same design, but need other saved outputs.
- `pipekit-evaluate`, which can tag each score by the kind of failure it sees. It is not installed in the `geostack` environment, and three diagnostics do not need it.
- The `scorer/` folder planned in `docs/design/structure.md`. It is reserved for MethaneBench and may not import the stack.

### Related issues

- [#43](https://github.com/jejjohnson/geobench/issues/43): a scenario that shows the double penalty, with a shifted front against a smoothed one.
- [#45](https://github.com/jejjohnson/geobench/issues/45): the effective resolution of a map, as a score.
- [#49](https://github.com/jejjohnson/geobench/issues/49): a named baseline beside every plan.

The pilot closes none of them. Say in the pull request how it relates to each.

### Read first

:::{table} What to read before building it.
:label: tbl-method-loop-proposal-reading
| Repository | File | Why |
| --- | --- | --- |
| geobench | `AGENTS.md`, `.claude/rules/code.md`, `.claude/rules/bench.md` | The rules for code, stages and results |
| geobench | `docs/toy/protocol.md` | How a test is agreed on and judged |
| geobench | `src/geobench/kb/runners/sea_temperature.py`, `held_out_years.py` | The pilot's runner, and how a variant is scored |
| geobench | `tests/kb/test_sea_temperature.py` | The tests to extend |
| geoknowledge | `docs/lenses/geobench.md`, "What a score can see" | The five families of scores |
| geoknowledge | `docs/lenses/mathematical_modelling/evaluation_stack/evaluation_stack_metric.md` | The ladder from RMSE to information gained |
| geostack | `docs/reports/14_pipekit_evaluate.md` | Which library owns which score |
:::
