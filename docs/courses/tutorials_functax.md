---
title: "Fields, grids and bases tutorials: the contents tree"
subtitle: "GeoStack · courses · a reference for planning other tutorial series"
short_title: "Fields, grids and bases"
description: "The contents tree of the functax tutorials, Between the samples, 36 notebooks in 14 chapters and nine parts, kept here as a reference for planning the other GeoStack tutorial series. The full page, with what each chapter teaches, lives in functax."
label: "tutorials-functax"
date: "2026-12-18"
keywords: ["interpolation", "regridding", "basis functions", "spherical harmonics", "quadrature", "adjoints", "tutorials", "contents", "functax"]
---

+++ {"part": "abstract"}

functax has a tutorial series on fields stored as numbers, called *Between the samples*.
It is about the values nobody measured: how to read a field anywhere, fit it with a few functions, move it to another grid, smooth it and add it up, without losing what the numbers stood for.
This page keeps only the tree, as context for planning a new series.
[The full page in functax](https://jejjohnson.github.io/functax/tutorials/) is the source: it says what each chapter is, its objectives, its symbols and key equations, what runs under the hood, where it breaks, and what each notebook will be built on.

+++

(tutorials-functax-order)=
## How it is ordered

The whole series hangs on one idea: a field is a function, and the samples and the coefficients are two ways to hold it.
Every operation between them is a linear map with an exact adjoint, built once and applied many times.
Part I says what the numbers in a field stand for and where they sit.
Parts II to VII each add one operation: read the field anywhere, fit its coefficients, change to coefficients and back, smooth it, move it to another grid, and add it up.
Part VIII takes all of them to the sphere, and Part IX puts them together on three larger problems.
The 18 notebooks with a ★ are a core path that can be read alone, from one field stored two ways to an emission rate from a satellite scene.

Every example runs on something found in nature, such as sea surface temperature, an altimeter's tracks or a methane plume.
A Bayesian neural network series is planned separately, so this one stays with bases, grids and their adjoints.

(tutorials-functax-tree)=
## The tree

The tree is a copy of the one on [the page in functax](https://jejjohnson.github.io/functax/tutorials/); when the two differ, functax is right.
The system that each notebook runs on is in square brackets.

```text
Between the samples (36)        ★ = core path, ⚒ = needs new code
├── I · A field is a function (4): what do the numbers stand for?
│   └── 1  Samples and coefficients
│       ├── ★ 1.1  The ocean has a temperature everywhere, the satellite saw 10,000 pixels: samples, the function behind them, and two ways to store it  [sea surface temperature]
│       ├── ★ 1.2  Where do the pixels sit? Axes, rasters, and a weather model's curved grid, with no CRS  [WRF winds]
│       ├──   1.3  Floats that drift, stations that don't: point sets, distances, padding and triangle meshes  [Argo floats]
│       └──   1.4  A current has a direction: east-north-up frames and tangent vectors on a round planet  [ocean drifters]
├── II · Read it anywhere (9): what is the field between the samples?
│   ├── 2  Plans
│   │   ├── ★ 2.1  Read once, apply a thousand times: a plan, its adjoint, and the dot-product test  [sea-surface height beside a coast]
│   │   ├── ★ 2.2  Off the edge and over the gap: policies, splines, and cubics that overshoot  [humidity profile]
│   │   ├──   2.3  Targets that move: an interpolant inside the time loop, composed and windowed plans, and your own scheme  [ocean drifters]
│   │   ├──   2.4  Read it backwards: which water level gives this discharge?  ⚒  [river rating curve]
│   │   └──   2.5  Over the pole, and no new highs: reads that cross the pole and a limiter  ⚒  [Arctic sea ice]
│   ├── 3  Scattered data
│   │   ├── ★ 3.1  Particles to a map: triangles, inverse distance, and binning as the adjoint of sampling  [particles to a concentration]
│   │   └── ★ 3.2  A map with error bars: radial bases, kriging, and a plan read as a Gaussian  [rain gauges]
│   └── 4  Slopes
│       ├──   4.1  The slope of the sea surface is the current: derivative plans and their adjoints  [sea-surface height]
│       └── ★ 4.2  Gradient, divergence and curl of a field you can call, and an exact Laplacian against a stencil  [winds]
├── III · Fit it (6): what are the coefficients?
│   ├── 5  Bases
│   │   ├── ★ 5.1  How many basis functions? Least squares, Galerkin projection and ringing  [CO₂ seasonal cycle]
│   │   ├──   5.2  Bases for a round planet and from the data: harmonics, needlets, Slepian, EOFs, graph and mesh modes  [sea surface temperature]
│   │   ├──   5.3  A current that cannot pile up water: divergence-free and curl-free bases  [ocean currents]
│   │   └──   5.4  Bases with knobs: random Fourier, seasonal, radial and Gabor features  [wind forcing an ocean model]
│   └── 6  A fit is an operator
│       ├── ★ 6.1  Tracks to a map: a plan, a roughness penalty, and a solve that never builds a matrix  [along-track sea level]
│       └──   6.2  How smooth? Choosing the weight by its gradient, and filling the gaps a cloud left, round the globe  [sea surface temperature]
├── IV · Change the coordinates (4): what does the field look like as coefficients?
│   └── 7  Transforms
│       ├── ★ 7.1  Analysis and synthesis: Chebyshev and Fourier transforms, and a series read as a plan  [temperature profile]
│       ├── ★ 7.2  A spectrum of the whole planet: spherical harmonics, band limits, and operators that turn diagonal  [surface temperature]
│       ├──   7.3  A tide gauge with gaps: the Fourier transform of scattered samples  [tide gauge]
│       └──   7.4  When does El Niño ring? Wavelets in time and on a field  [Niño 3.4]
├── V · Smooth it (3): how do you blur without bleeding onto land?
│   └── 8  Filters
│       ├── ★ 8.1  Smoothing up to a coast: Gaussian and box filters as normalised convolution  [sea surface temperature]
│       ├── ★ 8.2  The instrument blurs the scene: a filter plan, its adjoint, and a gradient through both  [methane point-spread function]
│       └──   8.3  Wide, banded, zero-phase or robust: Fourier, time and nonlinear filters  [sea level]
├── VI · Move it (2): how do you change grids without losing water?
│   └── 9  Transfer
│       ├── ★ 9.1  Emissions live in cells, not at points: conservative remapping, up to a coast and off a swath  [methane emission inventory]
│       └──   9.2  Coarse and fine together: prolongation, restriction, and a two-grid solve  [streamfunction from vorticity]
├── VII · Add it up (2): how much is in there?
│   └── 10 Weights as data
│       ├──   10.1 functax builds the weights, others sum them: rules on an interval and a sensor's band  [a sensor's spectral band]
│       └── ★ 10.2 Cells, transects and boundaries: areas no one should work out by hand, and the flux through a strait  [ocean strait]
├── VIII · On a round planet (2): what changes on the sphere?
│   └── 11 The sphere
│       ├── ★ 11.1 Which points, which weights? Point sets on the sphere, and kernels by chord distance  [Argo floats]
│       └──   11.2 A region, not the globe: polygons, masks, areas and Slepian bases  [Greenland ice]
└── IX · Put it to work (4): does it hold up on a real problem?
    ├── 12 Atmosphere
    │   ├── ★ 12.1 Map the methane from one overpass: plan, adjoint, variational fit and integral  [methane plume]
    │   └── ★ 12.2 An emission rate from transects at any angle to the grid  [methane plume]
    ├── 13 Ocean
    │   └──   13.1 From altimeter tracks to a map of sea level, and on to the currents  [along-track sea level]
    └── 14 Land
        └──   14.1 From rain gauges to a catchment's total: kriging, a model grid, and a basin mask  [rain gauges]
```
