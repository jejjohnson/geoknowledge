---
title: "Optimisation tutorials: the contents tree"
subtitle: "GeoStack · courses · a reference for planning other tutorial series"
short_title: "Optimisation"
description: "The contents tree of the optimisation tutorials for argminax, 47 notebooks in 18 chapters and nine parts, kept here as a reference for planning the other GeoStack tutorial series. The full page, with what each chapter teaches, lives in argminax."
label: "tutorials-optimisation"
date: "2026-12-17"
keywords: ["optimisation", "automatic differentiation", "Laplace approximation", "bilevel optimisation", "optax", "tutorials", "contents", "argminax"]
---

+++ {"part": "abstract"}

argminax has a tutorial series on optimisation, which treats a cost as a valley: how to get to the bottom, how steep the sides are, and how the bottom moves when the problem changes.
It teaches optimistix and optax along the way, because argminax is built on them.
This page keeps only the tree, as context for planning a new series.
[The full page in argminax](https://jejjohnson.github.io/argminax/tutorials/) is the source: it says what each chapter is, its objectives, its key equations, what runs under the hood, where it breaks, and what each notebook will be built on.

+++

(tutorials-optimisation-order)=
## How it is ordered

The whole series hangs on one picture: the bottom of the valley is the answer, and the shape of the ground around it says how sure the answer is.
The cost comes first, and then the machinery, which is how a computer gets the slope and the curvature.
Finding the bottom, reading the error bars there and differentiating through it follow in that order.
Training, where the bottom is never reached, comes after solving, and costs without a slope come after that.
The capstones come last.
The 27 notebooks with a ★ are a core path that can be read alone.

Every example runs on something found in nature, such as an earthquake, a column of methane or a glacier.

(tutorials-optimisation-tree)=
## The tree

The tree is a copy of the one on [the page in argminax](https://jejjohnson.github.io/argminax/tutorials/); when the two differ, argminax is right.
The system that each notebook runs on is in square brackets.

```text
The bottom of the valley (47)        ★ = core path, ⚒ = needs new code
├── I · One valley (3): what are you minimising, and why?
│   └── 1  The cost
│       ├── ★ 1.1  Where was the earthquake? Four unknowns, one cost, one lowest point  [earthquake]
│       ├── ★ 1.2  Where the cost comes from: what you measured, what you believed  [methane column]
│       └── ★ 1.3  Four problems, one family: minimise, least squares, root, fixed point  [glacier bed]
├── II · The machinery (7): how does a computer feel the slope?
│   ├── 2  First derivatives
│   │   ├── ★ 2.1  Gradient, Jacobian, Hessian: what each one is, its shape, and how to check it  [earthquake]
│   │   ├── ★ 2.2  Push forward, pull back: JVP, VJP, and what JAX does with your code  [methane column]
│   │   ├── ★ 2.3  The adjoint: the transpose you never write down, and the test that proves it  [emission map]
│   │   ├── ★ 2.4  Write the push yourself: custom_jvp  [earthquake]
│   │   └──   2.5  Write the pull yourself: custom_vjp  [glacier bed]
│   └── 3  Second derivatives
│       ├── ★ 3.1  Curvature without a matrix: the Hessian times a vector  [glacier bed]
│       └── ★ 3.2  Five cheap Hessians: Gauss–Newton, Fisher, secant, low-rank, diagonal  [methane column]
├── III · Where is the bottom? (12): how do you get there, and what gets in the way?
│   ├── 4  Every solver answers three questions: which way, how far, and what do you remember?
│   │   ├── ★ 4.1  Follow the slope: step size, line search, and long thin valleys  [earthquake]
│   │   ├──   4.2  Feel the curve: Newton, BFGS, L-BFGS, and mixing your own  [earthquake]
│   │   ├── ★ 4.3  Use the sum of squares: Gauss–Newton, Levenberg–Marquardt, trust regions  [methane column]
│   │   └── ★ 4.4  Inside the loop: step it yourself, watch it, stop it, pick it up again  [earthquake]
│   ├── 5  Make it work
│   │   ├── ★ 5.1  One push, one pull, repeat: conjugate gradients inside Gauss–Newton  [glacier bed]
│   │   ├──   5.2  Few data, many unknowns: solve on the small side  [emission map]
│   │   ├──   5.3  Loops that settle: Picard, and learning from past steps (Anderson)  ⚒  [glacier bed]
│   │   └── ★ 5.4  Did it work? Which solver, when to stop, and what to try when it fails  [methane column]
│   └── 6  Awkward valleys
│       ├── ★ 6.1  Stay inside the walls: change the variable, or step and project back  [glacier bed, emission map]
│       ├──   6.2  Rules that tie unknowns together: multipliers and quadratic programs  ⚒  [emission map]
│       ├──   6.3  Corners in the cost: outliers, mostly-zero answers, proximal steps  ⚒  [earthquake, emission map]
│       └──   6.4  More than one valley: many starts  ⚒  [earthquake]
├── IV · How sharp is it? (4): how sure can you be?
│   ├── 7  A Gaussian at the bottom
│   │   ├── ★ 7.1  Curvature is certainty: the Laplace approximation  [methane column]
│   │   ├──   7.2  Too big to invert: variances, leading directions, draws  [glacier bed]
│   │   └── ★ 7.3  When the valley isn't a bowl: what Laplace gets wrong  [earthquake]
│   └── 8  Counts, not measurements
│       └──   8.1  A smooth field under counts: Newton to the mode, and Gaussian sites  [lightning]
├── V · What did the data tell you? (2): and what did you already believe?
│   └── 9  Data or prior?
│       ├── ★ 9.1  Averaging kernels and degrees of freedom  [methane column]
│       └──   9.2  Information, evidence, and how strong the prior should be  [methane column]
├── VI · How does the bottom move? (5): what if the problem changes a little?
│   ├── 10 Differentiate the answer
│   │   ├── ★ 10.1 One more solve: the implicit function theorem, for any solver with an optimality condition  [methane column]
│   │   └── ★ 10.2 Four ways back through a loop: unroll, checkpoint, last few steps, implicit  [glacier bed]
│   └── 11 A valley inside a valley: bilevel optimisation
│       ├── ★ 11.1 Two costs, two sets of unknowns: let held-out data set the prior  [glacier bed]
│       ├──   11.2 When the inner solve isn't finished: warm starts, cheap gradients, and samplers  [glacier bed]
│       └──   11.3 Many inner problems, one outer: learn a prior shared by every pixel  [methane column]
├── VII · Never reaching the bottom (9): what if you train instead of solve?
│   ├── 12 Noisy slopes
│   │   └── ★ 12.1 A handful of data at a time: why the slope is noisy, and what that changes  [ocean mixing]
│   ├── 13 Optax: small parts that snap together
│   │   ├── ★ 13.1 Two functions and a memory: init, update, and what is in the state  [ocean mixing]
│   │   ├── ★ 13.2 Build Adam from parts: chains, and why the order matters  [ocean mixing]
│   │   ├──   13.3 Settings that move: schedules, warm-up, and changing them mid-run  [ocean mixing]
│   │   ├──   13.4 Different rules for different parameters: groups, masks, freezing  [ocean mixing]
│   │   ├──   13.5 Guard rails: clipping, bad steps, adding up small batches, averaged weights  [ocean mixing]
│   │   └── ★ 13.6 Write your own part: preconditioning and natural gradients as a transform  [ocean mixing]
│   └── 14 A Gaussian in the memory
│       ├── ★ 14.1 The Bayesian learning rule: full, low-rank, diagonal, and IVON for a network  [ocean mixing]
│       └──   14.2 Solved or trained? One problem, both ways  [ocean mixing]
├── VIII · No slope (2): what if you can only run the model and look?
│   └── 15 Ask, then choose
│       ├──   15.1 Search without gradients, or smooth the steps with noise  [earthquake]
│       └── ★ 15.2 Twelve runs and no more: Bayesian optimisation  [ocean mixing]
└── IX · Put it to work (3): does it hold up on a real problem?
    ├── 16 Atmosphere
    │   └──   16.1 Methane over a whole swath, with error bars you can check  [methane column]
    ├── 17 Ice
    │   └──   17.1 The bed under a glacier, from its surface  [glacier bed]
    └── 18 Ocean
        └──   18.1 Tuning a mixing scheme: three ways to spend the same budget  [ocean mixing]
```
