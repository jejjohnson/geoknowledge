---
title: "Tutorials on maps beyond flows: the contents tree"
subtitle: "GeoStack · courses · a reference for planning other tutorial series"
short_title: "Maps beyond flows"
description: "The contents tree of gauss_flows' tutorials on using invertible maps without a flow, 13 notebooks in six chapters, kept here as a reference for planning the other GeoStack tutorial series. The full page, with what each chapter teaches, lives in gauss_flows."
label: "tutorials-maps"
date: "2026-12-16"
keywords: ["invertible maps", "reparameterisation", "tutorials", "contents", "gauss_flows"]
---

+++ {"part": "abstract"}

gauss_flows owns this short series, which takes the maps of the [Gaussianization tutorials](tutorials_gaussianization.md) and uses them on their own: for constrained parameters, easier optimisation and sampling, and learned priors.
This page keeps only the tree, as context for planning a new series.
[The full page in gauss_flows](https://jejjohnson.github.io/gauss_flows/maps-tutorials/) is the source: it says what each chapter is, its objectives, its key equations, and what each notebook will be built on.

+++

(tutorials-maps-order)=
## How it is ordered

The whole series hangs on one idea: when a problem is awkward, change its variable and leave the problem alone.
Keeping a parameter inside its limits comes first, as the use everybody meets.
Easier optimisation and sampling come next, then functions with a fixed shape, then one map steered by its setting.
The two capstones, the background of an image and priors for data assimilation, use a learned map as the prior.

(tutorials-maps-tree)=
## The tree

The tree is a copy of the one on [the page in gauss_flows](https://jejjohnson.github.io/gauss_flows/maps-tutorials/); when the two differ, gauss_flows is right.

```text
Change the variable, not the problem (13)
├── 1  Parameters that obey the rules
│   ├── 1.1  Keep it positive, keep it bounded
│   ├── 1.2  Keep the structure: covariances, weights, order, directions, rotations
│   └── 1.3  Do I need the Jacobian? Best fit, prior and posterior
├── 2  The same problem, in easier coordinates
│   ├── 2.1  An easier optimisation
│   ├── 2.2  The map is the posterior: variational inference
│   ├── 2.3  The map helps the sampler: NeuTra
│   └── 2.4  An easier error model: logs, normal scores, and the way back
├── 3  Functions with a shape
│   ├── 3.1  Always increasing: calibration and rating curves
│   └── 3.2  Run it backwards: quantiles, depths and gradients
├── 4  One model, many settings
│   └── 4.1  Conditioning that starts as the identity
├── 5  Capstone: the background of an image
│   └── 5.1  Learn it, simulate it, and retrieve the plume on top of it
└── 6  Capstone: learned priors for reduced-order data assimilation
    ├── 6.1  The variational method: a prior on the state, then on the step
    └── 6.2  The ensemble filter: the same learned step, as the forecast
```
