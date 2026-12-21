---
title: "One question, all the way through"
subtitle: "A methane question, from the words someone typed to a tested plan"
short_title: "One question, all the way through"
label: "lexicon-example"
description: "One methane question followed through the three projects: GeoKnowledge picks the methods, GeoStack has the code, and GeoBench checks the result, with the stored question, the code links, the test setup and the scores."
date: "2026-12-22"
keywords: ["lexicon", "example", "methane", "GeoKnowledge", "GeoStack", "GeoBench"]
---

We follow one methane question from the words someone typed to a tested plan. On the way it goes through three projects: GeoKnowledge picks the methods, GeoStack has the code, and GeoBench checks the result. If you have not met them yet, start with [what the Lexicon is](#what-is-the-lexicon).

We use methane because it is one of the questions that has been through all three. The question is one we wrote as a test. The search results, the checks and the scores are what the programs returned.

> “There's a plume on this hyperspectral scene over a well pad. How much methane is coming out of it, in kg per hour, and how sure are we? We have a wind estimate.”

::::::{figure}
:label: fig-lexicon-example-route
:class: gs-figure
:no-subfigures:

:::::{grid} 1
::::{div}
:class: gs-flow gs-kb gs-lx-route

<div class="gs-step gs-step-describe"><span class="gs-name">GeoKnowledge</span><span class="gs-ahead">steps 1 to 4</span><span class="gs-q">finds the closest stored question, fills in the form, splits it into steps, looks up the methods</span></div>
<div class="gs-arrow"><span class="gs-arrow-label">a plan: one method per step</span></div>
<div class="gs-step gs-step-physics"><span class="gs-name">GeoStack</span><span class="gs-ahead">step 5</span><span class="gs-q">has the code for each method</span></div>
<div class="gs-arrow"><span class="gs-arrow-label">an emission rate</span></div>
<div class="gs-step gs-step-fit"><span class="gs-name">GeoBench</span><span class="gs-ahead">step 6</span><span class="gs-q">tries it on a plume whose rate we know</span></div>
<div class="gs-arrow"><span class="gs-arrow-label">the scores</span></div>
<div class="gs-step gs-step-describe"><span class="gs-name">GeoKnowledge</span><span class="gs-ahead">step 7</span><span class="gs-q">keeps the scores for the next person</span></div>
::::
:::::

The route of the question, with the steps as they are numbered on this page.
::::::

## 1. Find the closest stored question

*In GeoKnowledge.* The search gives points for shared words, and more for rare ones. These are the three best questions:

::::::{figure}
:label: fig-lexicon-example-search
:class: gs-figure
:no-subfigures:

:::::{grid} 1
::::{div}
:class: gs-lx-bars gs-lx-hits

<div class="gs-lx-bar"><span class="gs-lx-lab">Estimate the methane flux of a point source</span><span class="gs-lx-track"><span class="gs-lx-fill" style="width: 100%"></span></span><b>23.6</b></div>
<div class="gs-lx-bar"><span class="gs-lx-lab">Detect a methane plume</span><span class="gs-lx-track"><span class="gs-lx-fill" style="width: 86%"></span></span><b>20.3</b></div>
<div class="gs-lx-bar"><span class="gs-lx-lab">Estimate the sea level trend</span><span class="gs-lx-track"><span class="gs-lx-fill" style="width: 57%"></span></span><b>13.5</b></div>
::::
:::::

The three stored questions that share the most with the request, by their short names, with their points.
::::::

The search also reads the full text of each question, and the third one says: “From 30 years of hourly sea level at a tide gauge, say how fast the sea has been rising there, in metres **per** year, and how **sure** that is.” Our question also says “kg **per** hour” and “how **sure** are we”, and both use the word “estimate”. So it scores points without having anything to do with methane, which is why someone still has to look at the list.

## 2. Fill in the form

*In GeoKnowledge.* The form has four parts:

| | |
|---|---|
| **What you want** | An emission rate, with a range you can trust |
| **What you have** | One scene, a wind estimate good to 10 %, and how methane absorbs light |
| **What is true of it** | The noise is Gaussian, and 95 % of the scene is background with no plume |
| **Your limits** | One hour on a 16 GB computer, and at most 25 % error |

The request gives no limits and no noise, so those come from the stored question, and you should confirm them.

:::{note} Leave out the wind, and the program asks for it
“Do you have a wind estimate (the wind that carries the plume, as a speed and a direction)?”
:::

## 3. Split it into steps

*In GeoKnowledge.* The question becomes four steps, and each one has to give what the next one takes:

::::::{figure}
:label: fig-lexicon-example-steps
:class: gs-figure
:no-subfigures:

:::::{grid} 1
::::{div}
:class: gs-flow gs-kb gs-lx-route

<div class="gs-step gs-step-describe"><span class="gs-name">Retrieve</span><span class="gs-q">the methane in each pixel, from the scene</span></div>
<div class="gs-arrow"><span class="gs-arrow-label">methane in ppm m</span></div>
<div class="gs-step gs-step-describe"><span class="gs-name">Convert</span><span class="gs-q">it to a mass</span></div>
<div class="gs-arrow"><span class="gs-arrow-label">mass in kg per m²</span></div>
<div class="gs-step gs-step-describe"><span class="gs-name">Mask</span><span class="gs-q">the plume</span></div>
<div class="gs-arrow"><span class="gs-arrow-label">the plume's pixels</span></div>
<div class="gs-step gs-step-describe"><span class="gs-name">Quantify</span><span class="gs-q">the source, using the wind: a rate</span></div>
::::
:::::

The four steps, with what each one hands to the next.
::::::

The first version we wrote skipped the second step. The program refused it, because masking needs a mass and retrieving gives ppm m, and it suggested the missing conversion.

### How the parsed question is stored

The form and the steps are saved together, in one YAML file per question. This is the one for ours:

```yaml
id: estimate_methane_flux
text: Estimate the methane flux of a point source from
  one hyperspectral scene, given the wind.

# what you want
question:
  kind: distribution
  requirement: calibrated_interval
# what you have
given:
  unit_absorption_spectrum: {}
  wind_estimate: {relative_uncertainty: 0.10}
# what is true of it
declares:
  noise: gaussian
  background_fraction: 0.95
# your limits
budgets:
  time_seconds: 3600
  relative_tolerance: 0.25
platform: workstation_16gb

# the steps
parses:
  - id: retrieve_convert_mask_quantify
    status: accepted
    clauses: [retrieve_column, convert_column_units,
              mask_plume, quantify_flux]
  # our first version
  - id: retrieve_mask_quantify
    status: rejected
    clauses: [retrieve_column, mask_plume, quantify_flux]
```

The rejected version stays in the file with its reason, so nobody has to make the same mistake again. Each step is an entry of its own, so other questions can use it too:

```yaml
id: retrieve_column
# finds the methods
verb: retrieve
input: hyperspectral_scene
given: [unit_absorption_spectrum]
# the next step must take this
output: column_enhancement_field
```

Both are shortened. See the full [question](https://github.com/jejjohnson/geoknowledge/blob/0c1cd248fe98f4dbfe9a0b71984ffb5b9af21ca2/kb/domain/geoscience/methane/sentences/estimate_methane_flux.yaml) and [step](https://github.com/jejjohnson/geoknowledge/blob/0c1cd248fe98f4dbfe9a0b71984ffb5b9af21ca2/kb/domain/geoscience/methane/clauses.yaml#L10).

A new question starts as a draft in the same form. The draft is not kept by itself: someone has to add it to the repository, as a new question or as a test case. The words at the top of this page are [a test case](https://github.com/jejjohnson/geoknowledge/blob/0c1cd248fe98f4dbfe9a0b71984ffb5b9af21ca2/tests/intake/varon_plume_flux.yaml) that points to this stored question.

## 4. Look up the methods, and check each one

*In GeoKnowledge.* The four verbs have 17 methods between them. Five pass all four checks. Here is the one chosen for each step, and one that was not.

| Step | Chosen | Turned down, and why |
|---|---|---|
| **Retrieve** | Matched filter | Iterative least squares: would take 80 minutes, over the hour |
| **Convert** | Multiply by a constant | Nondimensionalising: gives a number without units |
| **Mask** | Threshold | Learned segmentation: needs a trained model, and nobody said there is one |
| **Quantify** | Cross-sectional flux | Integrated mass enhancement: passes the four checks, but the whole plan would have an error of 52 %, over the 25 % allowed |

## 5. Run the code

*In GeoStack.* Each method's entry links to the code that does it. The four chosen methods live in two libraries. [radtrax](https://github.com/jejjohnson/radtrax) is a library for how light travels through the atmosphere, and what it says about the gases in it. [plumax](https://github.com/jejjohnson/plumax) is a library for how plumes spread, and how to work back to their source.

| Method | Library | Code |
|---|---|---|
| Matched filter | radtrax | [`ColumnEnhancement`](https://github.com/jejjohnson/radtrax/blob/2b0a2ddfc1499987d383d0c215745d9b9c243268/src/radtrax/geo/matched_filter.py#L1289) |
| Multiply by a constant | plumax | [`ColumnToMass`](https://github.com/jejjohnson/plumax/blob/f7fdc8cefdc8d6a7903275a0136e3199d4e47e35/src/plumax/geo/_src/plume.py#L1105) |
| Threshold | plumax | [`PlumeMask`](https://github.com/jejjohnson/plumax/blob/f7fdc8cefdc8d6a7903275a0136e3199d4e47e35/src/plumax/geo/_src/plume.py#L376) |
| Cross-sectional flux | plumax | [`CrossSectionalFlux`](https://github.com/jejjohnson/plumax/blob/f7fdc8cefdc8d6a7903275a0136e3199d4e47e35/src/plumax/geo/_src/plume.py#L926) |

## 6. Try it where the answer is known

*In GeoBench.* We can't grade the method on the well pad, because nobody knows the true rate there. So GeoBench makes a plume where we do know it, hides the answer, and asks the method to find it.

### The setup

| | |
|---|---|
| **The made-up plume** | A steady leak of 500 kg per hour in a 3 m/s wind, on a 6 km square map with 30 m pixels |
| **The made-up instrument** | A spectrometer with 50 colour channels, with noise, looking at ground that is brighter in some places than others |
| **What the method gets** | The scene, how methane absorbs light, and a wind estimate |
| **What it must give back** | One emission rate, and how uncertain it is |
| **What it never sees** | The true rate, and the true map of the methane |

The plume is made by GeoBench's own code and not by plumax, so the method is not graded against itself.

### The test, in short

```text
# the truth, hidden
Q = 500 kg/h

for each of 8 noise draws:
    scene = instrument(plume(Q), noise)
    # the four steps
    Q̂ = method(scene, absorption, wind)
    error = (Q̂ − Q) / Q

# your 25 % limit
pass if |error| ≤ 0.25
```

The error is the score. It says how far the answer is from the truth, as a share of the truth, and its sign says if the method came out too high or too low. It looks like a loss function, but it is only a grade: the method never sees it while it runs.

### The result

::::::{figure}
:label: fig-lexicon-example-result
:class: gs-figure
:no-subfigures:

:::::{grid} 1
::::{div}
:class: gs-lx-scale

<div class="gs-lx-true-lab">true rate: 500</div>
<div class="gs-lx-axis"><span class="gs-lx-ok" style="left: 18.75%; width: 62.5%"></span><span class="gs-lx-got" style="left: 22.5%; width: 16.75%"></span><span class="gs-lx-true" style="left: 50%"></span></div>
<div class="gs-lx-key"><span><span class="gs-lx-sw gs-lx-got"></span>eight runs: 390 to 457</span><span><span class="gs-lx-sw gs-lx-ok"></span>allowed: 375 to 625</span></div>
::::
:::::

Emission rate in kg per hour, on a scale from 300 to 700. Scenario `permian_point_source_v1`, run with the GeoStack code.
::::::

All eight runs are inside the limit, but all of them are too low. The mask cuts off the faint edges of the plume, so some of the methane is never counted.

### Then we break it on purpose

GeoBench spoils one thing at a time, and says beforehand whether the method should still pass.

| What we spoil | Error | Result |
|---|---|---|
| Nothing (the plain run) | −12 % | passes |
| Wind estimate 10 % too high | −3 % | passes |
| Wind estimate 30 % too high | +15 % | passes |
| Wind estimate 30 % too low | −38 % | **fails** |
| Air 15 °C colder than assumed | −17 % | passes |
| Cloud over the downwind half of the map | −6 % | passes |
| Cloud over one side of the map | −64 % | **fails** |

All seven came out as we expected, including the two failures. The wind that is 30 % too high passes by luck: it pushes the rate up while the mask pulls it down, and the two errors partly cancel. (There is one noise draw per row, the same draw in every row.)

## 7. Keep what we learned

*Back in GeoKnowledge.* The scores are copied back as evidence. There is no database: everything is a plain text file in the repository, so every change has a date and an author. The parsed question is already there, from the step where we split it. The scores involve two more files, and one points at the other.

The first is the entry, which says where the method was tested:

```yaml
id: plumax.cross_sectional_flux
# the method
strategy: cross_sectional_flux
# the code
repo: jejjohnson/plumax
status: run
# the test
exercised_in:
  - scenario: permian_point_source_v1
    evidence: geobench/geostack/permian_point_source_v1.json
```

The second is the evidence file, which holds the scores and the exact version of GeoBench that ran:

```json
"source": {
  "repo": "jejjohnson/geobench",
  "commit": "74b102b…"
},
"metrics": {
  "measure.cross_sectional_flux.relative_error.min": -0.219,
  "measure.cross_sectional_flux.relative_error.max": -0.086,
  "measure.cross_sectional_flux.relative_error.count": 8
}
```

Both are shortened, and the numbers are rounded. See the full [entry](https://github.com/jejjohnson/geoknowledge/blob/0c1cd248fe98f4dbfe9a0b71984ffb5b9af21ca2/kb/implementation/geostack.yaml#L195) and [evidence file](https://github.com/jejjohnson/geoknowledge/blob/0c1cd248fe98f4dbfe9a0b71984ffb5b9af21ca2/evidence/geobench/geostack/permian_point_source_v1.json).

The entry never repeats a score, it only points to the file. So nobody can mistype one, and you can always trace a number back to the run it came from.

The next person who asks gets the four methods, the code, and a warning that on a made-up plume this plan came out too low: by 9 to 22 % with the GeoStack code, and by 6 to 18 % with a simpler reference version.

What this does not give you yet is the rate for the well pad in the question. The plan has been tested on a simulated plume, and not on a real release where someone metered the gas.

## Where to go next

- [What the Lexicon is](#what-is-the-lexicon): the idea, and how the three projects fit together.
- [Open the Lexicon](https://jejjohnson.github.io/geoknowledge/lexicon.html): start from a question of your own.
- [The sentences](#design-knowledge-base-sentences): the other worked questions, each with its steps drawn.
