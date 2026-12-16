---
title: "Kernel tutorials: the contents tree"
subtitle: "GeoStack · courses · a reference for planning other tutorial series"
short_title: "Kernels"
description: "The contents tree of kernellib's kernel tutorials, 71 notebooks in 22 chapters and six parts, kept here as a reference for planning the other GeoStack tutorial series. The full page, with what each chapter teaches, lives in kernellib."
label: "tutorials-kernels"
date: "2026-12-16"
keywords: ["kernels", "tutorials", "contents", "kernellib"]
---

+++ {"part": "abstract"}

kernellib owns the kernel tutorials, which come before the [Gaussian-process tutorials](tutorials_gaussian_processes.md): this series builds and uses a kernel, and that one puts a Gaussian and priors on top.
This page keeps only the tree, as context for planning a new series.
[The full page in kernellib](https://jejjohnson.github.io/kernellib/tutorials/) is the source: it says what each chapter is, its objectives, its key equations, and which notebooks exist today.

+++

(tutorials-kernels-order)=
## How it is ordered

Each part answers one question, and the whole series hangs on one idea: a kernel method is one matrix of similarities and one of four things done to it, which are to average it, solve with it, decompose it or differentiate it.
The kernel comes first, then the models it unlocks, then the questions it answers without a model, then kernels for data on the Earth, then what to give up when there is too much data.
Applications come last, as capstones, so a subject such as fairness is taught as a use of dependence and not as a method of its own.

(tutorials-kernels-tree)=
## The tree

⚒ marks a notebook that needs something built in a library first.
The tree is a copy of the one on [the page in kernellib](https://jejjohnson.github.io/kernellib/tutorials/); when the two differ, kernellib is right.

```text
Kernels (71)
├── I · What is a kernel? (11)
│   ├── 1  One kernel, four readings
│   │   ├── 1.1  One kernel, read four ways: similarity, features, covariance, penalty
│   │   └── 1.2  One matrix, four verbs: average, solve, decompose, differentiate
│   ├── 2  Build one
│   │   ├── 2.1  Base kernels: smoothness, length, variance
│   │   ├── 2.2  Work on the function: add, multiply, scale, mix
│   │   ├── 2.3  Work on the input: scale, ARD, tilt, coordinates, warp
│   │   ├── 2.4  Work on the basis: any features, and the full kernel they equal
│   │   ├── 2.5  Work on the spectrum: pick the frequencies, get the kernel
│   │   └── 2.6  Work on the output: many outputs, one kernel
│   └── 3  Before you use it
│       ├── 3.1  Is it valid? Rules, traps, and writing your own
│       ├── 3.2  How much does it hold? Eigenvalues and effective rank
│       └── 3.3  How far does it reach? Choosing a lengthscale without a likelihood
├── II · Kernelise a model (22): what if a straight line isn't enough?
│   ├── 4  The recipe
│   │   ├── 4.1  Two spaces, one answer: a weight per feature, or a weight per sample
│   │   └── 4.2  Two ways to kernelise anything: swap the inputs, or the dot product
│   ├── 5  Predict
│   │   ├── 5.1  Linear regression → kernel ridge
│   │   ├── 5.2  Bayesian linear regression → Gaussian process
│   │   ├── 5.3  Linear classifier → kernel classifier  ⚒
│   │   ├── 5.4  Local average → kernel smoothing
│   │   ├── 5.5  Kernel smoothing → attention
│   │   └── 5.6  One output → many: when does sharing help?
│   ├── 6  Find the structure
│   │   ├── 6.1  PCA → kernel PCA, and the way back
│   │   ├── 6.2  CCA → kernel CCA: what do two fields share?  ⚒
│   │   └── 6.3  Manifold learning: kernel PCA with a kernel built from neighbours
│   ├── 7  Groups and anomalies
│   │   ├── 7.1  k-means → kernel k-means and spectral clustering  ⚒
│   │   ├── 7.2  A boundary → anomaly detection: what looks unusual?  ⚒
│   │   └── 7.3  A difference → anomalous change detection: which change is unusual?
│   ├── 8  Dependence: measure it, remove it, seek it
│   │   ├── 8.1  Correlation → HSIC: are two variables related?
│   │   ├── 8.2  Remove it from a regression: one more term in the solve
│   │   ├── 8.3  Remove it from a representation, or seek it: steered kernel PCA
│   │   └── 8.4  Remove it from any model: the penalty inside a training loop
│   └── 9  Don't know the kernel? Learn it
│       ├── 9.1  Don't know the lengths? Learn them: gradients through a fit
│       ├── 9.2  Don't know the frequencies? Learn them: spectral mixtures
│       ├── 9.3  Don't know the inputs? Learn them: a network inside the kernel
│       └── 9.4  Is a network already a kernel? Arc-cosine and the NTK  ⚒
├── III · Compare and explain (8): what does the data say?
│   ├── 10 Average
│   │   ├── 10.1 Where is the data? Density and bandwidth
│   │   ├── 10.2 Are two samples the same? MMD and energy distance
│   │   ├── 10.3 When each data point is a whole distribution  ⚒
│   │   ├── 10.4 Can you trust the p-value? Permutations, power, sample size
│   │   └── 10.5 How alike are two models? CKA and Taylor diagrams
│   └── 11 Differentiate
│       ├── 11.1 The kernel: learning from values and slopes
│       ├── 11.2 The fit: gradients, curvature, which input matters
│       └── 11.3 The statistic: which points drive it, and moving them
├── IV · Kernels for the Earth (13): where does your data live?
│   ├── 12 Space and time
│   │   ├── 12.1 Variograms: how fast do neighbours stop agreeing?
│   │   ├── 12.2 When the scale changes from place to place: ℓ(x)
│   │   ├── 12.3 Space and time together: non-separable, moving fields
│   │   ├── 12.4 Thin plates: kernels that need a trend  ⚒
│   │   └── 12.5 Too few samples: tapering away agreement by chance
│   ├── 13 On the sphere
│   │   ├── 13.1 Distance on a globe, and the trap in it
│   │   └── 13.2 Kernels by their spectrum: harmonics, heat, Matérn, regions
│   ├── 14 Networks and surfaces
│   │   ├── 14.1 Who is my neighbour? Building the graph
│   │   ├── 14.2 One Laplacian, many kernels: heat, Matérn, random walk
│   │   ├── 14.3 A few labels, a whole map: spreading labels over a graph
│   │   ├── 14.4 Coastlines and surfaces: kernels on a mesh
│   │   └── 14.5 Rivers: upstream, downstream
│   └── 15 Currents and winds
│       └── 15.1 Curl-free, divergence-free, and splitting a flow in two  ⚒
├── V · Too much data (13): what do you give up when the matrix won't fit?
│   ├── 16 Nothing: same kernel, never stored
│   │   ├── 16.1 Products in batches, at two precisions
│   │   └── 16.2 Far away, in bulk: fast multipole  ⚒
│   ├── 17 The kernel: a simpler one
│   │   ├── 17.1 Put in zeros: tapers and compact support
│   │   ├── 17.2 Cut it into patches: split, solve, blend
│   │   ├── 17.3 Few features: random, orthogonal, fixed
│   │   ├── 17.4 Features beyond flat space: spheres, graphs, meshes, flows
│   │   ├── 17.5 Few points: Nyström and choosing landmarks
│   │   └── 17.6 What did it miss? Low rank plus neighbours
│   └── 18 The exact solution: one solve, or many steps
│       ├── 18.1 One solve: Cholesky, and every ridge from one decomposition
│       ├── 18.2 A few clever steps: conjugate gradients, preconditioners, Falkon
│       ├── 18.3 Many simple steps: gradient descent, where stopping early is a ridge
│       ├── 18.4 Small batches: SGD, EigenPro and dual descent  ⚒
│       └── 18.5 The other verbs at scale: averages and eigenvectors
└── VI · Put it to work (4)
    ├── 19 Climate:    19.1 Which models agree with the record, and did it shift?
    ├── 20 Land:       20.1 A land-cover map from a handful of labels
    ├── 21 Atmosphere: 21.1 A global map from 100,000 satellite soundings
    └── 22 Society:    22.1 Who gets the loan? A fair model on census data
```
