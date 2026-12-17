---
title: "Data assimilation tutorials: the contents tree"
subtitle: "GeoStack · courses · a reference for planning other tutorial series"
short_title: "Data assimilation"
description: "The contents tree of the data assimilation tutorials for vardax and filterax, 63 notebooks in 26 chapters and nine parts, kept here as a reference for planning the other GeoStack tutorial series. The full page, with what each chapter teaches, lives in vardax."
label: "tutorials-data-assimilation"
date: "2026-12-17"
keywords: ["data assimilation", "ensemble Kalman filter", "4DVar", "tutorials", "contents", "vardax", "filterax"]
---

+++ {"part": "abstract"}

vardax and filterax share one tutorial series on data assimilation, which corrects a model's forecast with the data that arrive.
vardax hosts the contents page, and the series teaches its variational methods next to filterax's ensemble filters instead of apart.
This page keeps only the tree, as context for planning a new series.
[The full page in vardax](https://jejjohnson.github.io/vardax/notebooks/tutorials/) is the source: it says what each chapter is, its objectives, its key equations, where it breaks, and what each notebook will be built on.

+++

(tutorials-data-assimilation-order)=
## How it is ordered

The whole series hangs on one idea: weigh the forecast against the data by how wrong each one is.
One moment in time comes first, with one answer reached by three routes.
Data that keep arriving give the filter, and fitting a whole stretch of time at once gives the window.
The fourth part puts those two side by side and mixes them.
Only then come honest error bars, answers that aren't Gaussian, unknowns inside the model and learned parts, and the capstones come last.
The 20 notebooks with a ★ are a core path that can be read alone.

Every example runs on something found in nature, such as El Niño, ocean eddies or plankton, and none on the Lorenz systems.

(tutorials-data-assimilation-tree)=
## The tree

The tree is a copy of the one on [the page in vardax](https://jejjohnson.github.io/vardax/notebooks/tutorials/); when the two differ, vardax is right.
The system that each notebook runs on is in square brackets.

```text
Correct the forecast (63)        ★ = core path, ⚒ = needs new code
├── I · One moment (13): how do you mix a guess with a measurement?
│   ├── 1  The question
│   │   ├── ★ 1.1  A forecast, some data, one best guess  [El Niño]
│   │   ├──   1.2  Small errors grow: chaos, and the simplest fix, nudging  [eddies]
│   │   └── ★ 1.3  A fair test: twin experiments and the inverse crime  [eddies]
│   ├── 2  What the instrument sees
│   │   ├── ★ 2.1  Where it looks: gaps, points, tracks and footprints  [shallow water]
│   │   ├──   2.2  Which colours it adds up: spectral bands, after the physics  [methane spectrum]
│   │   └──   2.3  What someone already did to it: averaging kernels, mixing instruments  [methane column]
│   ├── 3  What you believed before
│   │   ├── ★ 3.1  One observation, spread out: in space, and to what you can't see  [shallow water]
│   │   ├──   3.2  How wrong is each? Both errors from forecast-minus-data  [QG]
│   │   └──   3.3  Errors that come in groups: correlation, scale and thinning  [QG]
│   └── 4  One answer, three routes, and their limit
│       ├── ★ 4.1  Solve for it: optimal interpolation  [QG]
│       ├── ★ 4.2  Minimise for it: 3DVar, and instruments that aren't linear  [QG]
│       ├── ★ 4.3  Carry it in members: the ensemble update  [QG]
│       └──   4.4  When a Gaussian is the wrong shape: two answers, and limits  [boxes, plankton]
├── II · Step by step: the filter (7): what if data keep arriving?
│   ├── 5  The cycle
│   │   └── ★ 5.1  Forecast, correct, repeat, checked against the exact Kalman filter  [El Niño]
│   ├── 6  Move the members
│   │   ├── ★ 6.1  Perturb the data or take a square root: EnKF, ETKF, ESTKF  [eddies]
│   │   └──   6.2  One observation at a time: the serial EnSRF  [eddies]
│   ├── 7  Keep it alive
│   │   ├── ★ 7.1  Too sure of itself: inflation and model error  ⚒  [eddies]
│   │   ├── ★ 7.2  Links that aren't there: localisation, and the balance it breaks  [QG, shallow water]
│   │   └── ★ 7.3  A small problem at every grid point: LETKF  [QG]
│   └── 8  Look back
│       └──   8.1  Yesterday, given today: ensemble smoothers, and how far back to go  [eddies]
├── III · All at once: the window (8): what if you fit the whole trajectory?
│   ├── 9  One trajectory
│   │   ├── ★ 9.1  Fit the start: strong-constraint 4DVar, from many starting points  [eddies]
│   │   ├── ★ 9.2  The gradient through time: adjoints, memory, and how to test one  [eddies, QG]
│   │   └── ★ 9.3  The model is wrong too: weak-constraint 4DVar  [QG]
│   ├── 10 Make it affordable
│   │   ├──   10.1 Easier coordinates: the control-variable transform  [QG]
│   │   ├── ★ 10.2 Linearise, solve, repeat: incremental 4DVar  [QG]
│   │   ├──   10.3 Fewer unknowns: reduced bases  [QG]
│   │   └──   10.4 A field with no grid: neural-field 4DVar  [QG]
│   └── 11 Window after window
│       └──   11.1 Cycle it: forwards for a forecast, backwards for a record  [QG, shallow water]
├── IV · Where they meet (6): which one, or both?
│   ├── 12 Filter or window
│   │   └── ★ 12.1 The same window, two ways: when they agree, and what each costs  [El Niño, eddies]
│   ├── 13 Hybrids: take the best of both
│   │   ├── ★ 13.1 Mix the covariances: the ensemble's and the fixed one  [QG]
│   │   ├──   13.2 A window without an adjoint: 4DEnVar  [QG]
│   │   ├──   13.3 Hybrid 4DVar, and who supplies the ensemble  ⚒  [QG]
│   │   └──   13.4 Gauss–Newton without an adjoint: the iterative ensemble smoother  [eddies]
│   └── 14 Choose
│       └── ★ 14.1 Every method on one problem  [QG]
├── V · Can you trust it? (6): are the error bars honest?
│   ├── 15 How sure are you?
│   │   ├──   15.1 Error bars from a minimum: Laplace, Gauss–Newton, ensembles  [eddies]
│   │   ├──   15.2 When you know the truth: spread, rank histograms, CRPS  [QG]
│   │   ├── ★ 15.3 When you don't: innovations, and how likely the data were  [QG]
│   │   └──   15.4 Which observations helped?  [QG]
│   └── 16 Bad data
│       ├──   16.1 Outliers and quality control  [QG]
│       └──   16.2 An instrument with a bias  ⚒  [QG]
├── VI · Not Gaussian (6): what if there are two likely answers?
│   └── 17 Particles
│       ├──   17.1 Weight, then resample  [boxes]
│       ├──   17.2 Look before you move: guided and auxiliary filters  [boxes]
│       ├──   17.3 Too many dimensions: the local particle filter  [QG]
│       ├──   17.4 Move the particles: transport  ⚒  [boxes]
│       ├──   17.5 Look back: particle smoothers  [boxes]
│       └──   17.6 Fit the model too: particle MCMC  [boxes]
├── VII · The model has unknowns (6): what if the state isn't all you're missing?
│   ├── 18 Parameters
│   │   ├──   18.1 Can the data tell? Joint estimation and identifiability  [plankton]
│   │   ├──   18.2 No gradient: ensemble Kalman inversion, and when to stop  [plankton]
│   │   ├──   18.3 The family, and ES-MDA: which get the error bars right?  [plankton]
│   │   └──   18.4 Sample, don't collapse: EKS and tempered SMC  [plankton]
│   └── 19 Settings
│       ├──   19.1 Learn the weights in the cost: bilevel  [QG]
│       └──   19.2 Train through a filter  [eddies]
├── VIII · Learn the parts (8): which piece should a network replace?
│   ├── 20 The model
│   │   ├──   20.1 Missing physics: neural closures  [QG]
│   │   └──   20.2 A fast stand-in: for the model, or for the instrument  [QG, methane plume]
│   ├── 21 The prior
│   │   ├──   21.1 States that look right: autoencoders and latent assimilation  [QG]
│   │   └──   21.2 A generative prior: diffusion and scores  ⚒  [QG]
│   ├── 22 The solver
│   │   ├──   22.1 Unroll it and train it: 4DVarNet  [QG]
│   │   └──   22.2 Learn only the step: learned descent  [QG]
│   └── 23 All of it
│       ├──   23.1 Skip the solver: amortised posteriors  [plankton]
│       └──   23.2 Test before you trust: gates for anything learned  [QG]
└── IX · Put it to work (3): does it hold up on a real problem?
    ├── 24 Ocean
    │   └──   24.1 Sea-level maps from satellite tracks  [QG, finer grid]
    ├── 25 Atmosphere
    │   └──   25.1 One leak, several satellites: a methane rate over time  [methane plume]
    └── 26 Land
        └──   26.1 Soil moisture between the rains  [soil bucket]
```
