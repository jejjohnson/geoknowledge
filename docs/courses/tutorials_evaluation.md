---
title: "Evaluation tutorials: the contents tree"
subtitle: "GeoStack · courses · a reference for planning other tutorial series"
short_title: "Evaluation"
description: "The contents tree of the diagnostix tutorials on evaluation, More than one number, 53 notebooks in 22 chapters and nine parts, kept here as a reference for planning the other GeoStack tutorial series. The full page, with what each chapter teaches, lives in diagnostix."
label: "tutorials-evaluation"
date: "2026-12-19"
keywords: ["evaluation", "verification", "skill scores", "CRPS", "calibration", "power spectra", "effective resolution", "budgets", "Lagrangian diagnostics", "marine heatwaves", "contingency tables", "benchmarks", "tutorials", "contents", "diagnostix"]
---

+++ {"part": "abstract"}

diagnostix has a tutorial series on evaluation, called *More than one number*.
It is about scoring a forecast, a map or an emulator so that its real failures show: blurred or displaced features, a wrong spread, broken balances and budgets, water carried to the wrong place, missed events, and differences that are only luck.
Its plan follows sections 7 and 8 of [Best practices in deep learning for oceanography](https://doi.org/10.5194/egusphere-2026-7469).
This page keeps only the tree, as context for planning a new series.
[The full page in diagnostix](https://jejjohnson.github.io/diagnostix/tutorials/) is the source: it says what each chapter is, its objectives, its symbols and key equations, what runs under the hood, where it breaks, and what each notebook will be built on.

+++

(tutorials-evaluation-order)=
## How it is ordered

The whole series hangs on one idea: a score answers one question about one kind of failure, so a model is judged by a set of scores chosen for the failures that matter, on data it never saw, against a baseline that is hard to beat.
Part I makes the test data really unseen and picks the baselines.
Parts II to VI each take one lens of the paper: point by point, scale by scale, probabilistic, physical, and events.
Part VII asks whether a difference is real and scores against observations, Part VIII turns a set of scores into a benchmark, and Part IX scores a sea-level map and an ocean emulator from start to finish.
The 28 notebooks with a ★ are a core path that can be read alone.

Every example runs on something people really forecast, map or emulate, such as sea-level maps from altimeter tracks, sea surface temperature forecasts and marine heatwaves, eddies in a quasi-geostrophic ocean, Argo profiles and surface drifters.
How the predictions are made stays in the other series: maps in the functax and geonnax series, error bars in the Bayesian neural network series, assimilation in the data assimilation series, and the ocean models in the simulation series.

(tutorials-evaluation-tree)=
## The tree

The tree is a copy of the one on [the page in diagnostix](https://jejjohnson.github.io/diagnostix/tutorials/); when the two differ, diagnostix is right.

```text
More than one number (53)        ★ = core path, ⚒ = needs new code

I · Before the first score                                   paper §3.1, §3.3, §8.2
  1  Test data that is really unseen
     1.1 ★ A random split leaks: neighbouring days land in train and test
     1.2 ★ Blocked splits by year and by region                               ⚒
     1.3   Climatologies and normalisers fitted on training years only
  2  Baselines worth beating                                 paper §7 intro
     2.1 ★ Persistence, climatology and damped persistence
     2.2 ★ Skill scores against a baseline
     2.3   A strong baseline: optimal interpolation

II · Point by point                                          paper §7.2
  3  Point-wise scores done right
     3.1 ★ RMSE, MAE, bias and correlation with area weights and a land mask
     3.2   Normalised scores, R² and what a variance ratio hides
  4  The double penalty
     4.1 ★ A displaced eddy scores worse than no eddy at all
     4.2   Scores that see structure: SSIM, gradient difference, phase shift

III · Scale by scale                                         paper §7.1, §7.2
  5  Spectra
     5.1 ★ Power spectra in 1-D and isotropic 2-D: windows and detrending
     5.2   Welch segments, confidence and the spectral slope
     5.3   Cross-spectra and coherence between forecast and truth
  6  Resolved scale
     6.1 ★ PSD score and the effective resolution of an SSH map
     6.2   Along-track PSD score against altimetry
     6.3   Wavelet PSD score: where in the map the resolution drops
  7  Errors by region, band and lead time
     7.1 ★ Scores by region: open ocean, shelf and boundary current
     7.2   Band-limited RMSE: which scales carry the error
     7.3 ★ Skill by lead time and the predictive horizon

IV · Probabilistic forecasts                                 paper §7.2, §4.2
  8  Proper scores
     8.1 ★ CRPS for ensembles and Gaussians, and why RMSE rewards the blurred mean
     8.2   The energy score for whole fields
     8.3   Threshold-weighted CRPS and Brier scores for the tails
  9  Calibration
     9.1 ★ Rank histograms and rank uniformity
     9.2 ★ Spread against skill, and coverage
     9.3   Reliability diagrams and ROC curves for exceedances
  10 Seeds and ensembles
     10.1 ★ How far a score moves between training seeds
     10.2   A deep ensemble scored as a forecast

V · Physics                                                  paper §7.3, §7.4
  11 Gradients at a controlled resolution
     11.1 ★ Vorticity, divergence and strain of a predicted field
     11.2 ★ Geostrophic imbalance and the QG balance residual
     11.3   Filter first: the same checks after coarse-graining
  12 Density and stratification
     12.1 ★ Density inversions with TEOS-10
     12.2   Buoyancy frequency and mixed-layer depth as checks
  13 Budgets and drift
     13.1 ★ Control-volume budgets of heat and volume, with boundary fluxes
     13.2   Drift of energy and potential vorticity over a long rollout
  14 Lagrangian checks
     14.1 ★ Virtual drifters in predicted currents: separation and trajectory skill
     14.2   Absolute and pair dispersion
     14.3   FTLE ridges and connectivity between regions

VI · Events                                                  paper §7.5
  15 Defining an event
     15.1 ★ Marine heatwaves: a percentile climatology and a minimum duration ⚒
     15.2   Eddies: Okubo–Weiss cores labelled as objects
  16 Detection scores
     16.1 ★ The contingency table: POD, FAR, CSI, ETS and frequency bias
     16.2   Why accuracy lies for rare events, and the scores that don't
  17 Object properties
     17.1 ★ Matching objects by intersection over union
     17.2   Centroid, intensity, duration and onset errors                    ⚒

VII · Is the difference real?                                paper §4.2, §8.3
  18 Significance
     18.1 ★ Effective sample size under autocorrelation
     18.2 ★ Diebold–Mariano and sign tests between two models
     18.3   Many regions, many tests: adjusting p-values
  19 Scoring against observations                            paper §8.4
     19.1 ★ The observation operator: a gridded forecast at along-track and Argo points
     19.2   Triple collocation: the error of each source without a truth

VIII · Benchmarks                                            paper §8
  20 A benchmark is a protocol
     20.1 ★ Task, references and scorers on pipekit-evaluate's ladder
     20.2   Reports with provenance: content hash, diff and rank
     20.3   Metric hacking: optimise one score and watch the others

IX · Capstones
  21 Score an SSH map, OceanBench-style
     21.1 ★ OI against a neural field: point-wise, spectral and physical
  22 Score an emulator
     22.1 ★ A QG emulator over a long rollout: horizon, spectra, budgets and eddies
```
