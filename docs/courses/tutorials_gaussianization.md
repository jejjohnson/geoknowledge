---
title: "Gaussianization tutorials: the contents tree"
subtitle: "GeoStack · courses · a reference for planning other tutorial series"
short_title: "Gaussianization"
description: "The contents tree of gauss_flows' tutorials on Gaussianization, rotation-based iterative Gaussianization and normalising flows, 80 notebooks in 23 chapters and eight parts, kept here as a reference for planning the other GeoStack tutorial series. The full page, with what each chapter teaches, lives in gauss_flows."
label: "tutorials-gaussianization"
date: "2026-12-16"
keywords: ["Gaussianization", "normalising flows", "RBIG", "tutorials", "contents", "gauss_flows"]
---

+++ {"part": "abstract"}

gauss_flows owns the Gaussianization tutorials, for data that are not Gaussian: they find a map that makes them so, and then do the easy thing there.
The [linear algebra tutorials](tutorials_linear_algebra.md) teach what that easy thing is, and a [sister series](tutorials_maps.md) uses the same maps without a flow.
This page keeps only the tree, as context for planning a new series.
[The full page in gauss_flows](https://jejjohnson.github.io/gauss_flows/tutorials/) is the source: it says what each chapter is, its objectives, its key equations, and which notebooks exist today.

+++

(tutorials-gaussianization-order)=
## How it is ordered

The whole series hangs on one idea: change the variable until the data are Gaussian, and keep count of how much the map stretched the space.
One variable and one mixing step come first, because every later map repeats those two.
Stacking them without training gives rotation-based iterative Gaussianization (RBIG), and training the stack gives a normalising flow.
The next two parts change the map itself: infinitely many layers, and then maps that cannot be undone.
Only then do awkward data (circles, time series, events, images, missing values) and the uses of a Gaussian space arrive, and the capstones come last.

(tutorials-gaussianization-tree)=
## The tree

The tree is a copy of the one on [the page in gauss_flows](https://jejjohnson.github.io/gauss_flows/tutorials/); when the two differ, gauss_flows is right.

```text
Make it Gaussian (80)
├── I · One idea: change the variable (15): how do you make one thing Gaussian?
│   ├── 1  Change of variables
│   │   ├── 1.1  Stretch the line, keep the probability
│   │   ├── 1.2  Which way is cheap? Density against samples
│   │   ├── 1.3  Why a Gaussian at the end? Destroying a density
│   │   └── 1.4  Is it Gaussian yet?
│   ├── 2  One variable: the CDF
│   │   ├── 2.1  Ranks to normal scores: ECDF and histograms
│   │   ├── 2.2  Smooth it: KDE and mixtures
│   │   ├── 2.3  Bend it: monotone splines
│   │   ├── 2.4  Learn it: a trainable mixture CDF
│   │   ├── 2.5  Going back: inverting a CDF
│   │   └── 2.6  Edges, tails, counts and floating point
│   └── 3  Many variables: the mixing
│       ├── 3.1  One pass only: the Gaussian copula, and what it misses
│       ├── 3.2  The rotation zoo: PCA, ICA, random
│       ├── 3.3  Rotations you can train, and where to start them
│       ├── 3.4  Almost rotations: 1×1 convolution, LU, ActNorm
│       └── 3.5  No rotation: radial Gaussianization and divisive normalisation
├── II · Fit it layer by layer: RBIG (4): how far can you get without training?
│   └── 4  The loop
│       ├── 4.1  Marginal, rotate, repeat
│       ├── 4.2  When to stop
│       ├── 4.3  Which rotation?
│       └── 4.4  Look for the worst direction: sliced Gaussianization
├── III · Train it end to end (12): what does training buy?
│   ├── 5  Parametric flows
│   │   ├── 5.1  Maximum likelihood for a stack of layers
│   │   ├── 5.2  RBIG as the warm start
│   │   └── 5.3  Open it up: what each layer did
│   ├── 6  Let one variable steer another
│   │   ├── 6.1  One at a time: triangular maps and autoregressive flows
│   │   ├── 6.2  Half at a time: coupling
│   │   ├── 6.3  The transformer menu: affine, spline, mixture, sigmoid
│   │   ├── 6.4  Conditioners and masks
│   │   ├── 6.5  Diagonal or coupling? When they are the same flow
│   │   └── 6.6  Depth, gradients and residual maps
│   └── 7  Conditional flows
│       ├── 7.1  Three ways to condition
│       ├── 7.2  Conditional densities
│       └── 7.3  One flow for every observation: amortised posteriors
├── IV · Make it continuous (7): what if there were infinitely many layers?
│   ├── 8  Follow an ODE
│   │   ├── 8.1  Infinitely many layers: FFJORD
│   │   ├── 8.2  Guess the trace: Hutchinson's estimator
│   │   ├── 8.3  The linear case: the matrix exponential
│   │   ├── 8.4  Skip the solver: neural flows
│   │   └── 8.5  Latent ODEs
│   └── 9  Add noise until it is Gaussian
│       ├── 9.1  Diffusion, and the flow hidden inside it
│       └── 9.2  Flow matching: learn the path without simulating it
├── V · Drop the invertibility (12): what if the map can't be undone?
│   ├── 10 Fewer dimensions
│   │   ├── 10.1 One rule for every layer: the SurVAE family
│   │   ├── 10.2 Drop coordinates, keep an exact density: slicing
│   │   ├── 10.3 Data on a thin surface: the rectangular change of variables
│   │   ├── 10.4 Injective flows: learn the surface and the density
│   │   └── 10.5 Lossy RBIG: drop what is already Gaussian
│   ├── 11 More dimensions
│   │   ├── 11.1 Give a coordinate a partner: augment and dequantise
│   │   ├── 11.2 Random both ways: the VAE as a layer
│   │   └── 11.3 Many maps at once: indexed and stochastic flows
│   └── 12 Learn the inverse
│       ├── 12.1 Invertible, but with no formula: residual flows
│       ├── 12.2 Any network: free-form flows
│       ├── 12.3 Can you trust it? Round trips and true likelihoods
│       └── 12.4 A narrow middle: free-form flows with fewer dimensions
├── VI · Data as they come (13): what if it isn't a clean table?
│   ├── 13 Circles and spheres
│   │   ├── 13.1 Angles: the circle and the torus
│   │   ├── 13.2 The globe: flows on the sphere
│   │   └── 13.3 Any surface you can project onto: free-form again
│   ├── 14 Time series
│   │   ├── 14.1 What must be Gaussian? Each value, or the whole window
│   │   └── 14.2 Forecast in the Gaussian space
│   ├── 15 Events in time
│   │   ├── 15.1 Make it Poisson: the time to the next event
│   │   └── 15.2 Between events: a state that flows and jumps, and where the next one lands
│   ├── 16 Images and fields
│   │   ├── 16.1 Rotations for images: DCT, wavelets, channels
│   │   ├── 16.2 Patches: a prior from a handful of images
│   │   ├── 16.3 Coarse to fine: a multiscale flow
│   │   └── 16.4 Space-time cubes
│   └── 17 Data with holes
│       ├── 17.1 Learn from incomplete rows
│       └── 17.2 Fill the holes, many ways
├── VII · Now use it (13): what can you do once it is Gaussian?
│   ├── 18 Measure information
│   │   ├── 18.1 Entropy and total correlation: add up what each layer removed
│   │   ├── 18.2 Mutual information, where correlation sees nothing
│   │   ├── 18.3 How different are two datasets? KL and JSD
│   │   ├── 18.4 More than two: conditional information, synergy, redundancy
│   │   ├── 18.5 How wrong is the estimate? Bias, variance, sample size
│   │   └── 18.6 Dependence as a loss: a frozen flow as the penalty
│   ├── 19 Use the density
│   │   ├── 19.1 Anomaly detection
│   │   ├── 19.2 When likelihood lies: out-of-distribution and typicality
│   │   └── 19.3 Everyday jobs with a fitted RBIG: classify, cluster, select, reduce
│   ├── 20 Work in the Gaussian space
│   │   ├── 20.1 A Kalman filter for non-Gaussian data
│   │   └── 20.2 A flow as the prior of a Bayesian model
│   └── 21 Simulation-based inference
│       ├── 21.1 From a simulator to a posterior: learn the posterior or the likelihood
│       └── 21.2 Can you trust it? Calibration, and a simulator that is wrong
└── VIII · Put it to work (4)
    ├── 22 Earth
    │   ├── 22.1 Bias correction: from quantile mapping to a joint map
    │   ├── 22.2 Information in Earth data cubes
    │   └── 22.3 Rain: zeros, skew and extremes
    └── 23 Society
        └── 23.1 Fair predictions on census data
```
