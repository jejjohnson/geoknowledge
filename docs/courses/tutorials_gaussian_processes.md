---
title: "Gaussian-process tutorials: the contents tree"
subtitle: "GeoStack · courses · a reference for planning other tutorial series"
short_title: "Gaussian processes"
description: "The contents tree of pyrox's Gaussian-process tutorials, 70 notebooks in 21 chapters and five parts, kept here as the reference for planning the other GeoStack tutorial series, with four worked pages on fully Bayesian GPs: moment, precision, spectral and state space. The full page, with what each chapter teaches, lives in pyrox."
label: "tutorials-gaussian-processes"
date: "2026-12-16"
keywords: ["Gaussian processes", "tutorials", "contents", "pyrox"]
---

+++ {"part": "abstract"}

pyrox owns the Gaussian-process tutorials, and their contents are the model for the other tutorial series of the stack.
This page keeps the tree, as context for planning a new series, and four worked pages that take one method through the four forms of a Gaussian.
[The full page in pyrox](https://jejjohnson.github.io/pyrox/tutorials/) is the source: it says what each chapter is, its objectives, its key equations, and which notebooks exist today.

+++

(tutorials-gaussian-processes-worked)=
## Worked pages

These four pages take one method, fully Bayesian GP regression (averaging the forecast over the plausible kernels instead of trusting the single best one), from the model to the numbers.
Each page stores the same GP in a different form, so what changes from one to the next is the price of a score and how much structure we have to assume.
All of them have the derivation, tested pyrox code, real data, and figures you can point at, and Mauna Loa's CO₂ record comes back as the shared example on the last three.

::::{grid} 1 1 2 2

:::{card} 1 · Moment form
:link: https://jejjohnson.github.io/geoknowledge/tutorials/gp/moment.html
The dense covariance, on 149 weather stations in Spain. It goes through every inference scheme in pyrox-gp: ML-II, MAP, ensembles, NUTS and VI for the kernel, then Laplace, posterior linearization and expectation propagation for rain and other non-Gaussian readings, and sparse GPs. Start here.
:::

:::{card} 2 · Precision form
:link: https://jejjohnson.github.io/geoknowledge/tutorials/gp/precision.html
The sparse precision of a Gaussian Markov random field, with SPDE lattices and INLA in pyrox-lgm. The data are one satellite pass of sea surface temperature over the Gulf Stream and thousands of US weather stations.
:::

:::{card} 3 · Spectral form
:link: https://jejjohnson.github.io/geoknowledge/tutorials/gp/spectral.html
A sum of waves weighted by the spectral density, which turns the GP into a Bayesian linear model. The data are the sea level of the tropical Pacific from Jason-2, during the El Niño of 2015.
:::

:::{card} 4 · State-space form
:link: https://jejjohnson.github.io/geoknowledge/tutorials/gp/state-space.html
A short state carried through time by a Kalman filter, so the cost grows in proportion to the length of the record. The data are forty years of daily transport in the Florida Current, with two daily weather records.
:::

::::

The moment form is also here as [five short MyST pages](#gp-moment), a trial of a plainer layout: point at a step, an equation or a word to read it where you are.

(tutorials-gaussian-processes-order)=
## How it is ordered

Each part answers one question, and the order comes from the subject, not from the libraries that implement it.
Exact methods come before approximate ones, each approximation is introduced by what it changes, and the capstones come last.
On the full page, every chapter runs in the same order: an ELI5 on a real problem, what it is, its essence, objectives, key equations, and one table row per notebook.

(tutorials-gaussian-processes-tree)=
## The tree

★ marks material that no earlier version of the curriculum had, and ⚒ marks a notebook that needs something built in a library first.
The tree is a copy of the one on [the page in pyrox](https://jejjohnson.github.io/pyrox/tutorials/); when the two differ, pyrox is right.
Building a kernel is taught in [the kernel tutorials](tutorials_kernels.md), and this series starts where a kernel becomes a prior.

```text
Gaussian processes (70)
├── I · One Gaussian, four forms (19): which form is cheap?
│   ├── START HERE
│   │   ├── 1  One process, four forms
│   │   │   ├── 1.1  One Matérn process, written four ways
│   │   │   └── 1.2  What each form makes cheap
│   │   └── 2  From a kernel to a prior  (building kernels: the kernellib series)
│   │       └── 2.1  Draws, hyperparameters as random variables, and checking the prior
│   ├── THE FOUR FORMS, EXACTLY
│   │   ├── 3  Moment
│   │   │   ├── 3.1  The dense solve: posterior and evidence
│   │   │   ├── 3.2  Linear observations: derivatives, boundaries, footprints
│   │   │   ├── 3.3  Composed: Kronecker on a full grid
│   │   │   └── 3.4  Composed: sums, trend + season + space
│   │   ├── 4  Precision
│   │   │   ├── 4.1  Conditioning by adding: a Markov chain
│   │   │   ├── 4.2  Areal GMRFs: CAR, ICAR, BYM2
│   │   │   └── 4.3  Composed: space ⊗ time, stacked fields  ★
│   │   ├── 5  Spectral
│   │   │   ├── 5.1  The periodic grid: solve by FFT
│   │   │   ├── 5.2  Spectral mixtures, fitted to data
│   │   │   └── 5.3  Composed: 2-D grids, products, sums  ★
│   │   └── 6  State space
│   │       ├── 6.1  Matérn as an SDE: Kalman filter and streaming
│   │       ├── 6.2  Training through the filter
│   │       ├── 6.3  Composed: space–time, changepoints  ⚒
│   │       └── 6.4  Composed: many sites, shared and local
│   └── ACROSS THE FORMS
│       └── 7  What the forms share
│           ├── 7.1  One graph, two ways: sparse precision and eigenvectors
│           └── 7.2  Matheron's rule: condition a sample, not a covariance
├── II · One posterior, three approximations (26): what do you give up when no form is cheap?
│   ├── APPROXIMATE THE SOLVER
│   │   └── 8  Products instead of factors
│   │       ├── 8.1  Preconditioned CG: mean and evidence
│   │       ├── 8.2  Pathwise samples: one solve per draw
│   │       ├── 8.3  Predicting: caches and stochastic variances
│   │       ├── 8.4  A grid with holes: latent Kronecker  ★ ⚒
│   │       ├── 8.5  Beyond CG: stochastic dual descent  ★ ⚒
│   │       └── 8.6  Stopping early: the solver's error as uncertainty  ★ ⚒
│   ├── APPROXIMATE THE MODEL
│   │   └── 9  A simpler prior
│   │       ├── 9.1  Moment: low rank, from Woodbury to KISS-GP
│   │       ├── 9.2  Precision: SPDE on a mesh
│   │       ├── 9.3  Precision: Vecchia, few neighbours  ★ ⚒
│   │       ├── 9.4  Spectral: random features, Hilbert space
│   │       ├── 9.5  State space: truncated harmonics, RBF  ★ ⚒
│   │       ├── 9.6  Any form: local GPs, neighbourhoods and experts  ★ ⚒
│   │       └── 9.7  Two at once: low rank plus neighbours  ★ ⚒
│   └── APPROXIMATE THE POSTERIOR
│       ├── 10 Because there is too much data
│       │   ├── 10.1 Same inducing points, two meanings: FITC and VFE
│       │   ├── 10.2 SVGP and mini-batches
│       │   ├── 10.3 Guide families and inter-domain features
│       │   ├── 10.4 SVGP as linear algebra
│       │   ├── 10.5 Variational Fourier and spherical harmonics
│       │   ├── 10.6 Sparse Markov GPs
│       │   └── 10.7 Decoupled samples: Matheron with inducing points
│       └── 11 Because the likelihood isn't Gaussian
│           ├── 11.1 The zoo: classes, counts, limits, monotone, positive
│           ├── 11.2 Gaussian sites, and expectations under a Gaussian
│           ├── 11.3 From Newton to Laplace, and its relatives
│           ├── 11.4 Expectation propagation
│           ├── 11.5 Variational inference
│           └── 11.6 Sites in the fast forms: INLA and Markov GPs
├── III · One model, every unknown (11): what else don't you know?
│   ├── 12 The prior: m and k
│   │   ├── 12.1 Mean: trends, and physics plus a GP  ★ ⚒
│   │   └── 12.2 Kernel: let a network find the inputs
│   ├── 13 The hyperparameters: θ
│   │   ├── 13.1 Moment form: marginal, centred, non-centred
│   │   ├── 13.2 Priors in the other three forms
│   │   ├── 13.3 MAP and NUTS, and what the data can't identify
│   │   ├── 13.4 Ensembles of fits
│   │   └── 13.5 Groups: hierarchical GPs
│   └── 14 The data: x and y
│       ├── 14.1 Predicting at uncertain inputs
│       ├── 14.2 GP-LVM: when no input is known
│       ├── 14.3 Uneven noise: a heteroscedastic GP
│       └── 14.4 Gaps and limits: missing, censored, missing for a reason  ★
├── IV · Many functions, one covariance (5): what if there is more than one function?
│   ├── 15 Vectors of GPs
│   │   ├── 15.1 Side by side: many GPs at once
│   │   ├── 15.2 Mixed: ICM, LMC, coarse and fine simulators  ⚒
│   │   └── 15.3 Tied by physics: curl-free, divergence-free  ★ ⚒
│   └── 16 Stacked
│       ├── 16.1 The layers: inducing points or random features  ★ ⚒
│       └── 16.2 Between layers: random samples or sigma points  ★ ⚒
└── V · Put it to work (9): can you trust it, and what will you do with it?
    ├── 17 Check
    │   ├── 17.1 Evidence, leave-one-out, and why they disagree
    │   └── 17.2 Scores: CRPS, coverage, rank histograms
    ├── 18 Decide
    │   ├── 18.1 Bayesian optimisation and emulators
    │   └── 18.2 Sensor placement: where to measure next
    └── CAPSTONES: the same four decisions, different answers
        ├── 19 Ocean:    19.1 A sea-surface-height map from satellite tracks  ★
        ├── 20 Extremes: 20.1 Return levels in space and time  (pyrox-xtreme)  ★
        └── 21 Methane: one chain, three questions  (plumax)
            ├── 21.1 Retrieval: how much gas is in each pixel?  ★
            ├── 21.2 Emission: how fast is the source leaking?  ★
            └── 21.3 Persistency: is it on, and when will it be on again?  ★ ⚒
```
