---
title: "Ocean and atmosphere simulation tutorials: the contents tree"
subtitle: "GeoStack · courses · a reference for planning other tutorial series"
short_title: "PDEs and simulation"
description: "The contents tree of the simulation tutorials for sesmax, gridax and spectraldiffx, 61 notebooks in 22 chapters and eleven parts, kept here as a reference for planning the other GeoStack tutorial series. The full page, with what each chapter teaches, lives in sesmax."
label: "tutorials-simulation"
date: "2026-12-17"
keywords: ["partial differential equations", "finite volumes", "spectral methods", "ocean models", "parameterization", "tutorials", "contents", "sesmax"]
---

+++ {"part": "abstract"}

sesmax has a tutorial series on simulating the ocean and the atmosphere, which teaches gridax and spectraldiffx along the way.
It treats every model as the same five pieces: a state, a slope, a start, an edge and a step.
This page keeps only the tree, as context for planning a new series.
[The full page in sesmax](https://jejjohnson.github.io/sesmax/tutorials/) is the source: it says what each chapter is, its objectives, its symbols and key equations, what runs under the hood, where it breaks, and what each notebook will be built on.

+++

(tutorials-simulation-order)=
## How it is ordered

The series opens with the anatomy of one PDE, and cuts its slope in three ways: by physics, by what we know, and by speed.
The tools come next: a grid of boxes, fluxes between them, solves that cover the whole domain, and waves in place of boxes.
Then the sea is written down, from one layer of water to several on a round planet.
After that the series turns to models as objects: how to change one piece, how to test a run, and what to put in place of the things a model leaves out.
Air and ice follow, and the capstones come last.
The 39 notebooks with a ★ are a core path that can be read alone.

Every example runs on something found in nature, such as a warm eddy, a tsunami or the North Atlantic gyre.

(tutorials-simulation-tree)=
## The tree

The tree is a copy of the one on [the page in sesmax](https://jejjohnson.github.io/sesmax/tutorials/); when the two differ, sesmax is right.
The system that each notebook runs on is in square brackets.

```text
A planet in boxes (61)        ★ = core path, ⚒ = needs new code
├── I · The anatomy of a PDE (8): what is every simulation made of?
│   ├── 1  The slope
│   │   ├── ★ 1.1  The whole animal: a state, a slope, a start, an edge, a step  [warm eddy]
│   │   ├── ★ 1.2  Cut it by physics: run each term alone, and see how far each one reaches  [warm eddy]
│   │   ├── ★ 1.3  Cut it by what we know: resolved, approximated, given, missing  [North Atlantic gyre]
│   │   └── ★ 1.4  Which term wins? A few numbers that say what a run is  [North Atlantic gyre]
│   ├── 2  The start and the edge
│   │   ├── ★ 2.1  Where does it begin? Balanced, random and spun-up starts, and how long a model remembers  [ocean jet]
│   │   └── ★ 2.2  What happens at the edge? How many conditions each term wants, and letting waves leave  [ocean swell]
│   └── 3  The step
│       ├── ★ 3.1  From a slope to a step: what a scheme does, and which term sets its limit  [warm eddy]
│       └── ★ 3.2  Cut it by speed: fast terms, slow terms, and a scheme for each  [lake waves]
├── II · A grid of boxes (6): where does each number live?
│   ├── 4  Boxes and walls
│   │   ├── ★ 4.1  What comes in, minus what goes out: the budget of one box  [river plume]
│   │   ├── ★ 4.2  Why the current sits on the walls: staggering, and the pattern a plain grid can't see  [lake]
│   │   ├── ★ 4.3  Land, sea and the line between: one mask and a ring of ghost boxes  [island sea]
│   │   └──   4.4  Round planets, uneven boxes: spheres, stretched levels, layers  [globe]
│   └── 5  Reading the neighbours
│       ├── ★ 5.1  A slope from a few boxes: weights, order, and waves that run slow on a grid  [ocean swell]
│       └── ★ 5.2  Spin and squeeze: vorticity, divergence, and sums that cancel to the last digit  [ocean eddies]
├── III · Move it, mix it (4): what carries a thing from box to box?
│   └── 6  Fluxes
│       ├── ★ 6.1  Smear or wiggle: the choice every transport scheme makes  [ash cloud]
│       ├── ★ 6.2  Sharp edges that stay sharp: limiters and WENO, in two dimensions  [ash cloud]
│       ├──   6.3  Up against the coast, and up through the water: narrower stencils, vertical fluxes  [river plume]
│       └── ★ 6.4  Smooth only what the grid can't hold: diffusion, fourth-order diffusion, stress  [temperature front]
├── IV · The answer everyone must agree on (5): what if one box depends on all of them?
│   └── 7  Elliptic solves
│       ├── ★ 7.1  One eddy is felt everywhere: from spin to flow, and how far the pull reaches  [ocean eddies]
│       ├── ★ 7.2  Turn a solve into a division: sines, cosines, and the wall each one fits  [closed basin]
│       ├── ★ 7.3  A coastline breaks the trick, and a small matrix mends it: capacitance  [island sea]
│       ├──   7.4  Or guess and improve: conjugate gradients and multigrid, with the easy solve as a helper  [island sea]
│       └──   7.5  Water you can't squeeze: the pressure that keeps it so, and flow through a strait  [strait]
├── V · Waves instead of boxes (4): what if every number covers the whole domain?
│   └── 8  Spectral methods
│       ├── ★ 8.1  A slope is a multiplication: Fourier, and the false waves a product makes  [solitons inside the sea]
│       ├── ★ 8.2  Small eddies merge, thin threads tear: turbulence, with waves and then with boxes  [ocean eddies]
│       ├──   8.3  Crowd the points at the wall: Chebyshev  [wind on the sea surface]
│       └──   8.4  All the way round, poles included: spherical harmonics  ⚒  [planetary waves]
├── VI · Water on a turning planet (11): which motions do you keep?
│   ├── 9  Shallow water
│   │   ├── ★ 9.1  A wave crosses an ocean: gravity waves, a seabed, and the step they force  [tsunami]
│   │   ├── ★ 9.2  Drop a bump of water and spin it: adjustment, and the radius that decides who wins  [warm eddy]
│   │   ├── ★ 9.3  Steep and swirling: potential vorticity, and what each scheme keeps  [ocean jet]
│   │   ├──   9.4  How El Niño travels: waves trapped at the equator  [equatorial Pacific]
│   │   └──   9.5  The Moon pulls on a bay: tides  ⚒  [tidal bay]
│   ├── 10 Quasi-geostrophy
│   │   ├── ★ 10.1 Leave the fast waves out: one equation, one solve, longer steps  [ocean eddies]
│   │   └── ★ 10.2 Why the Gulf Stream hugs the west  [North Atlantic gyre]
│   ├── 11 Layers
│   │   ├── ★ 11.1 Stack the layers: vertical modes, one radius each  [North Atlantic gyre]
│   │   ├── ★ 11.2 Where eddies get their energy: an unstable jet, and a budget for every scale  [ocean jet]
│   │   └──   11.3 Layers that move freely: the fast surface wave, what balance threw away, and layers that vanish  ⚒  [ocean jet]
│   └── 12 The sphere
│       └──   12.1 A jet around the planet: shallow water on a band of latitudes  [mid-latitude jet]
├── VII · A model you can take apart (2): how do you change one thing and nothing else?
│   └── 13 Small parts that add up
│       ├── ★ 13.1 Write your own model: every part of the anatomy as an object, then swap one  [lake]
│       └── ★ 13.2 Wind, seasons and everything that comes from outside  [North Atlantic gyre]
├── VIII · Can you trust it? (6): is the code right, is the run right, will it last?
│   ├── 14 Checks
│   │   ├── ★ 14.1 Catch the bug before the run: budgets, symmetry, walls, order, adjoints  [lake]
│   │   └── ★ 14.2 Looks right, is wrong: a current too thin for the grid, and an energy that won't add up  [North Atlantic gyre]
│   └── 15 Long runs
│       ├── ★ 15.1 Ten years in chunks: watch it, stop it, pick it up again  [North Atlantic gyre]
│       ├──   15.2 A run from a file, and a basin with a real coast and seabed  ⚒  [Mediterranean]
│       ├──   15.3 Sixty-four oceans at once: random starts that know the coast, who survives, what the average hides  [ocean eddies]
│       └──   15.4 Why is it slow? Stencils, their gradients, and cutting the sea into pieces  ⚒  [ocean eddies]
├── IX · What the model leaves out (9): what stands in for the rest?
│   ├── 16 Many scales
│   │   ├── ★ 16.1 Keep, drop, stand in: the exact term a coarse sea is missing  [ocean eddies]
│   │   ├── ★ 16.2 Two clocks: drop the fast part, average it, or let it shake the slow one  [weather over the sea]
│   │   └──   16.3 A few patterns instead of a million boxes: reduced models, and what they lose  [ocean eddies]
│   ├── 17 Stand-ins
│   │   ├── ★ 17.1 Too small for the grid: friction laws, and what they must never create  [ocean eddies]
│   │   ├── ★ 17.2 Not in the equations at all: missing physics, and how to tell it from a coarse grid  [North Atlantic gyre]
│   │   └──   17.3 Eddies slide along the layers, and spend energy doing it  ⚒  [ocean jet]
│   └── 18 Learn it
│       ├── ★ 18.1 Which drag made this flow? Gradients through a model, and how far back they hold  [ocean eddies]
│       ├── ★ 18.2 Learn the missing term, let it run, and race it against the fine model  [ocean eddies]
│       └──   18.3 Match the climate, not the weather  ⚒  [ocean eddies]
├── X · The rest of the planet (3): what else is a sum of terms?
│   └── 19 Air, ice and sea
│       ├──   19.1 A planet's temperature in one equation, and how it freezes over  [energy balance]
│       ├──   19.2 Storms on a jet: a two-layer atmosphere  ⚒  [mid-latitude jet]
│       └──   19.3 A slab of sea, a skin of ice, the air above: coupling that loses nothing  ⚒  [polar sea]
└── XI · Put it to work (3): does it hold up on a real problem?
    ├── 20 Ocean
    │   └──   20.1 A Gulf Stream from scratch: from an empty grid to a run you would defend  [North Atlantic gyre]
    ├── 21 Atmosphere
    │   └──   21.1 Ash over a continent: where a jet takes an eruption  [ash cloud, mid-latitude jet]
    └── 22 Coast
        └──   22.1 How high at the harbour? A tsunami, and the gradient that finds its source  [tsunami]
```
