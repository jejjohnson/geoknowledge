---
title: "Linear algebra tutorials: the contents tree"
subtitle: "GeoStack · courses · a reference for planning other tutorial series"
short_title: "Linear algebra"
description: "The contents tree of gaussx's tutorials on Gaussians and their matrices, 48 notebooks in 17 chapters and six parts, kept here as a reference for planning the other GeoStack tutorial series. The full page, with what each chapter teaches, lives in gaussx."
label: "tutorials-linear-algebra"
date: "2026-12-16"
keywords: ["linear algebra", "Gaussians", "tutorials", "contents", "gaussx"]
---

+++ {"part": "abstract"}

gaussx owns the linear algebra tutorials, which sit underneath the [kernel tutorials](tutorials_kernels.md) and the [Gaussian-process tutorials](tutorials_gaussian_processes.md): those two decide which matrix you need, and this series computes with it.
This page keeps only the tree, as context for planning a new series.
[The full page in gaussx](https://jejjohnson.github.io/gaussx/tutorials/) is the source: it says what each chapter is, its objectives, its key equations, and which notebooks exist today.

+++

(tutorials-linear-algebra-order)=
## How it is ordered

The whole series hangs on one idea: a Gaussian is one matrix, and you only ever ask it for a solve, a log-determinant, a square root, the diagonal of its inverse or its eigenvectors.
Each part knows or keeps less of the matrix than the one before: first its exact structure, then only products with it, then a random summary.
Moving a covariance through a function, through time and from samples comes next, and the capstones come last.
lineax, which turns a matrix into something you multiply by, has a chapter of its own near the start, because every later chapter uses it.

(tutorials-linear-algebra-tree)=
## The tree

The tree is a copy of the one on [the page in gaussx](https://jejjohnson.github.io/gaussx/tutorials/); when the two differ, gaussx is right.

```text
Gaussians and their matrices (48)
├── I · One Gaussian, five questions (11): what do you need from a covariance?
│   ├── 1  The matrix inside
│   │   ├── 1.1  One log-density, and where the time goes
│   │   └── 1.2  Five questions, and why none of them is "invert it"
│   ├── 2  A matrix is something you multiply by: lineax
│   │   ├── 2.1  An operator, not an array: diagonals, blocks, Jacobians, functions
│   │   ├── 2.2  Say what you know: tags, and one solve that picks the algorithm
│   │   ├── 2.3  Differentiate the answer, not the algorithm
│   │   └── 2.4  Write your own operator, and what gaussx adds
│   ├── 3  The Gaussian as algebra
│   │   ├── 3.1  Marginalise and condition: the Schur complement
│   │   ├── 3.2  Fuse evidence: natural parameters simply add
│   │   └── 3.3  What did you learn? Entropy, KL, degrees of freedom
│   └── 4  On a real computer
│       ├── 4.1  When Cholesky fails: conditioning and jitter
│       └── 4.2  Half the digits: what float32 breaks, and how to keep it
├── II · Exact (11): what does the matrix know about itself?
│   ├── 5  It is made of small pieces
│   │   ├── 5.1  Products: Kronecker
│   │   ├── 5.2  Sums of products: noise, grid Laplacians, two terms at once
│   │   └── 5.3  Simple plus a few directions: Woodbury
│   ├── 6  It only knows its neighbours
│   │   ├── 6.1  A chain: tridiagonal and block-tridiagonal
│   │   ├── 6.2  Any graph: sparse Cholesky, analyse once and factor often
│   │   ├── 6.3  Variances without the inverse: selected inversion
│   │   ├── 6.4  Singular on purpose: grounding, and counting trees
│   │   └── 6.5  Fix part of the answer: known values and constraints
│   └── 7  It is the same everywhere
│       ├── 7.1  Toeplitz and circulant: solve and draw by FFT
│       ├── 7.2  Diagonalise once, then take any function of it
│       └── 7.3  Almost regular: masks, holes and interpolation
├── III · Products only: the black box (9): what if all you can do is multiply?
│   ├── 8  Solve
│   │   ├── 8.1  Conjugate gradients: how many steps, and many right-hand sides at once
│   │   ├── 8.2  Preconditioners: solve an easier problem first
│   │   ├── 8.3  Not positive, not square: MINRES and LSMR
│   │   ├── 8.4  Coarse to fine: multigrid
│   │   └── 8.5  How wrong is the answer? BayesCG
│   └── 9  The other four questions
│       ├── 9.1  Traces and diagonals from random probes, with error bars
│       ├── 9.2  BBMM: solve, log-determinant and gradient from one run of CG
│       ├── 9.3  Draws without a square root
│       └── 9.4  A few eigenvectors: the directions that matter
├── IV · Sketches (5): what if it is too big to keep?
│   ├── 10 Shrink the problem
│   │   ├── 10.1 A random matrix that keeps lengths
│   │   └── 10.2 Tall least squares: sketch and solve, or sketch and precondition
│   └── 11 Shrink the matrix
│       ├── 11.1 Randomised SVD: the patterns in a long record
│       ├── 11.2 Nyström and pivoted Cholesky: a covariance from a few columns
│       └── 11.3 Keep real columns: which stations tell you the rest?
├── V · Move it (9): where does the covariance go next?
│   ├── 12 Through a function
│   │   ├── 12.1 Forward: linearise, sigma points, quadrature, Monte Carlo
│   │   └── 12.2 Backward: Gauss–Newton, and the posterior it leaves
│   ├── 13 Through time
│   │   ├── 13.1 Push, fuse, repeat: the Kalman filter and smoother
│   │   ├── 13.2 The whole chain as one sparse matrix
│   │   ├── 13.3 Keep it positive: square-root filters
│   │   ├── 13.4 All times at once: the parallel filter
│   │   ├── 13.5 When the gain settles: the steady state, by doubling
│   │   └── 13.6 Between observations: discretise, interpolate, draw paths
│   └── 14 From samples
│       └── 14.1 A covariance from a few members: low rank and shrinkage
└── VI · Put it to work (3)
    ├── 15 Land:       15.1 Filling the gaps in a gridded record
    ├── 16 Atmosphere: 16.1 An analysis with a million unknowns
    └── 17 Ocean:      17.1 Patterns in a record too big for memory
```
