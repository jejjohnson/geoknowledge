---
title: "Bayesian neural network tutorials: the contents tree"
subtitle: "GeoStack · courses · a reference for planning other tutorial series"
short_title: "Bayesian neural networks"
description: "The contents tree of the pyrox-nn tutorials on Bayesian neural networks, Know when you're guessing, 46 notebooks in 11 chapters and ten parts, kept here as a reference for planning the other GeoStack tutorial series. The full page, with what each chapter teaches, lives in pyrox."
label: "tutorials-bnn"
date: "2026-12-18"
keywords: ["Bayesian neural networks", "uncertainty", "Laplace approximation", "variational inference", "deep ensembles", "calibration", "neural fields", "tutorials", "contents", "pyrox"]
---

+++ {"part": "abstract"}

pyrox has a tutorial series on uncertainty for neural networks, called *Know when you're guessing*.
It separates noise in the data from doubt in the weights, measures both in the ways people use in practice (priors, heads, Laplace, variational inference, sampling, ensembles and distance-aware heads), and then uses them to calibrate, raise alarms and decide.
This page keeps only the tree, as context for planning a new series.
[The full page in pyrox](https://jejjohnson.github.io/pyrox/neural-network-uncertainty) is the source: it says what each chapter is, its objectives, its symbols and key equations, what runs under the hood, where it breaks, and what each notebook will be built on.

+++

(tutorials-bnn-order)=
## How it is ordered

The whole series hangs on one idea: a trained network is one answer out of many that fit the data, and uncertainty is how much those answers disagree, plus how noisy the data are.
Part I separates the two kinds of doubt and turns weight decay into a prior, and Part II handles the noise with heads that predict their own spread.
Parts III to VI handle the doubt in the weights four ways: a Gaussian at the minimum, a fitted distribution, samples, and many networks.
Part VII asks whether the network knows it is far from the data, Part VIII uses the doubt, Part IX puts it on fields, and Part X on three larger problems.
The 20 notebooks with a ★ are a core path that can be read alone.

Every example runs on something people really predict with a network, such as chlorophyll from ocean colour, a river's flow or a cloud mask over snow.
Bayesian linear regression and the neural tangent kernel stay in the kernel series, and the mechanics of the Laplace approximation and the Bayesian learning rule in the optimisation series.

(tutorials-bnn-tree)=
## The tree

The tree is a copy of the one on [the page in pyrox](https://jejjohnson.github.io/pyrox/neural-network-uncertainty); when the two differ, pyrox is right.
The system that each notebook runs on is in square brackets.

```text
Know when you're guessing (46)        ★ = core path, ⚒ = needs new code
├── I · One network, many answers (7): what doesn't a network know?
│   ├── 1  Two kinds of doubt
│   │   ├── ★ 1.1  Sure and wrong: a chlorophyll network inside and outside the waters it was trained on  [ocean colour]
│   │   ├── ★ 1.2  Noise in the data, doubt in the weights: two spreads from one picture  [ocean colour]
│   │   └──   1.3  How to score a guess with a spread: likelihood, CRPS, coverage, reliability  [ocean colour]
│   └── 2  From a fit to a belief
│       ├── ★ 2.1  Weight decay is a prior: MAP, and what L2 and L1 believe  [river flow]
│       ├── ★ 2.2  Before any data: draw networks from the prior and look at them  [river flow]
│       ├──   2.3  Priors that switch weights off: the horseshoe  [river flow]
│       └──   2.4  A prior on the function, not the weights: noise-contrastive priors  [river flow]
├── II · Noise you can't remove (4): what if the data themselves are noisy?
│   └── 3  Heads that predict their own spread
│       ├── ★ 3.1  A network that predicts its noise, and how it cheats  [wave height]
│       ├──   3.2  Heavy tails and quantiles: Student-t and pinball heads  [wave height]
│       ├──   3.3  More than one answer: mixture-density heads  [wave height in crossing seas]
│       └── ★ 3.4  Labels you can't trust: the heteroscedastic softmax  [cloud mask over snow]
├── III · A Gaussian at the bottom (5): how sharp is the minimum?
│   └── 4  Laplace for a network
│       ├── ★ 4.1  Gauss–Newton, not the Hessian: the curvature of a network  [river flow]
│       ├── ★ 4.2  Only the last layer: last-layer Laplace, its prior chosen by the evidence  [river flow]
│       ├── ★ 4.3  Predict by linearising: the linearised Laplace predictive  [river flow]
│       ├──   4.4  The whole network, cheaply: diagonal and Kronecker-factored curvature  ⚒  [ocean colour]
│       └──   4.5  When the minimum isn't a bowl: what Laplace misses  [river flow]
├── IV · Fit a distribution (6): what if you train the uncertainty too?
│   └── 5  Variational networks
│       ├── ★ 5.1  Bayes by backprop: mean-field weights and the ELBO  [river flow]
│       ├──   5.2  Quieter gradients: Flipout and the local reparameterisation  [river flow]
│       ├──   5.3  No sampling at all: deterministic VI that carries moments  [river flow]
│       ├──   5.4  Weights that learn to drop out: variational dropout  [ocean colour]
│       ├── ★ 5.5  Train once, get a posterior: IVON on a network  [river flow]
│       └──   5.6  Cold posteriors and tempered ELBOs: is the prior wrong?  [river flow]
├── V · Draw samples (4): what does the exact answer look like?
│   └── 6  Sampling the weights
│       ├── ★ 6.1  The gold standard on a small network: NUTS, and what it costs  [river flow]
│       ├──   6.2  Langevin with minibatches: SGLD and SG-HMC  ⚒  [river flow]
│       ├──   6.3  A Gaussian from the training path: SWAG  ⚒  [ocean colour]
│       └──   6.4  Dropout left on: MC dropout, and what it isn't  [cloud mask over snow]
├── VI · Many networks (4): what if you train several?
│   └── 7  Ensembles
│       ├── ★ 7.1  Five seeds, one spread: deep ensembles  [ocean colour]
│       ├──   7.2  Ensembles of posteriors: a VI fit per member  [river flow]
│       ├──   7.3  Cheap members: BatchEnsemble with rank-1 weights  [cloud mask over snow]
│       └── ★ 7.4  One problem, five methods: Laplace, VI, samples, dropout and ensembles  [ocean colour]
├── VII · Far from the data (4): does the network know it has never been here?
│   └── 8  Distance-aware networks
│       ├── ★ 8.1  Why a network forgets distance, and how spectral normalisation keeps it  [cloud mask over snow]
│       ├── ★ 8.2  SNGP: a random-feature GP on top  [cloud mask over snow]
│       ├──   8.3  An inducing-point GP on top: DUE  [cloud mask over snow]
│       └──   8.4  A network that is a GP: random features, deep random features, infinite width  [river flow]
├── VIII · Use the doubt (5): what will you do with it?
│   └── 9  Calibrate, alarm, ask
│       ├── ★ 9.1  Does 90% mean 90%? Reliability and coverage  [cloud mask over snow]
│       ├──   9.2  Fix it afterwards: temperature scaling and conformal intervals  ⚒  [wave height]
│       ├── ★ 9.3  A new region: entropy, mutual information and distance as alarms  [cloud mask, a new mountain range]
│       ├──   9.4  Where to measure next: active learning with BALD  [river gauges]
│       └──   9.5  Say "I don't know": selective prediction  [cloud mask over snow]
├── IX · Fields (4): what if the output is a map?
│   └── 10 Bayesian neural fields
│       ├── ★ 10.1 A field you can call, with error bars: a Bayesian SIREN  [sea surface temperature]
│       ├── ★ 10.2 Features, seasons, and an ensemble of fits: the Bayesian neural field  [air quality stations]
│       ├──   10.3 One network, many days: Bayesian conditioners and hypernetworks  [sea surface temperature]
│       └──   10.4 Seen through an instrument: a field fitted to footprints  ⚒  [satellite columns]
└── X · Put it to work (3): does it hold up on a real problem?
    └── 11 Capstones
        ├──   11.1 A closure that knows when it's guessing: a learned eddy closure in a QG ocean  [QG]
        ├──   11.2 The ocean's CO₂ uptake from ship tracks, with honest error bars  [surface-ocean CO₂]
        └──   11.3 An emulator of radiative transfer, and when to call the real model  [radiative transfer]
```
