---
title: "Integration and time-stepping tutorials: the contents tree"
subtitle: "GeoStack · courses · a reference for planning other tutorial series"
short_title: "Integrals and time stepping"
description: "The contents tree of the integration tutorials for integrix, 50 notebooks in 19 chapters and nine parts, kept here as a reference for planning the other GeoStack tutorial series. The full page, with what each chapter teaches, lives in integrix."
label: "tutorials-integration"
date: "2026-12-17"
keywords: ["quadrature", "time stepping", "differential equations", "adjoints", "diffrax", "tutorials", "contents", "integrix"]
---

+++ {"part": "abstract"}

integrix has a tutorial series on integrals and time stepping, which treats both as one idea: a weighted sum.
It teaches diffrax along the way, because integrix's time steppers are built on it.
This page keeps only the tree, as context for planning a new series.
[The full page in integrix](https://jejjohnson.github.io/integrix/tutorials/) is the source: it says what each chapter is, its objectives, its symbols and key equations, what runs under the hood, where it breaks, and what each notebook will be built on.

+++

(tutorials-integration-order)=
## How it is ordered

The whole series hangs on one idea: an integral is a weighted sum, and a time step is a small integral whose samples have to be guessed.
One total comes first, then a running total, then the question of where to put the samples, and then an integral at every point of a map.
Time stepping starts in Part V, which stands on its own.
Systems with a fast and a slow side follow, then gradients through a run, and then random forcing and solvers with error bars.
The capstones come last.
The 24 notebooks with a ★ are a core path that can be read alone.

Every example runs on something found in nature, such as a column of air, a plankton bloom or a lake.

(tutorials-integration-tree)=
## The tree

The tree is a copy of the one on [the page in integrix](https://jejjohnson.github.io/integrix/tutorials/); when the two differ, integrix is right.
The system that each notebook runs on is in square brackets.

```text
Add it up (50)        ★ = core path, ⚒ = needs new code
├── I · One sum (7): what is an integral, to a computer?
│   ├── 1  A weighted sum
│   │   ├── ★ 1.1  A column, a band, a plume, a map: five integrals, one form  [column of air]
│   │   ├── ★ 1.2  Where the weights come from, and why a negative one hurts  [column of air]
│   │   ├── ★ 1.3  Smooth, round or kinked: how fast does the error fall?  [ice edge]
│   │   └──   1.4  What if you have coefficients, not samples? Hats, waves, and moving weights between grids  [global map]
│   └── 2  Sums over the Earth
│       ├── ★ 2.1  The mean temperature of a round planet: several axes, missing data  [global map]
│       ├── ★ 2.2  Every slice of a plume carries the same gas: line integrals, strips, and fluxes that cancel  [methane plume]
│       └──   2.3  A budget that won't close: single precision and cancellation  [global map]
├── II · A running total (3): how much so far?
│   └── 3  Scans
│       ├── ★ 3.1  How much light is left? Running integrals from either end  [column of air]
│       ├──   3.2  How far has the puff gone? Drift, distance, and small errors that pile up  [methane puff]
│       └── ★ 3.3  Yesterday's rain is still in the river: integrals with a memory  [river]
├── III · How many points? (6): and where do they go?
│   ├── 4  Let the error decide
│   │   ├── ★ 4.1  Two rules, one error estimate: a narrow line, under jit  [methane line]
│   │   ├──   4.2  When is the next plume? An integral that never ends  [methane plumes]
│   │   └──   4.3  What the satellite missed: heavy tails, added up in logs  [methane plumes]
│   ├── 5  Too many dimensions for a grid
│   │   ├── ★ 5.1  Random points, better-spread points, and an honest error bar  [methane plume]
│   │   └──   5.2  Draw from the wrong place, then correct: importance weights and when they lie  [river floods]
│   └── 6  A belief about the sum
│       └──   6.1  Each point is expensive: Bayesian quadrature, and when its error bar lies  [band of light]
├── IV · An integral at every point (3): what if the answer is a field?
│   └── 7  Integral operators
│       ├── ★ 7.1  Blur: an operator you never write down, and its FFT  [satellite image]
│       ├──   7.2  One well, then many: Green's functions, and the same trick for plumes  [groundwater]
│       └──   7.3  The unknown is inside the integral: light between snow and cloud  [snow and cloud]
├── V · One step at a time (9): what if the slope depends on the answer?
│   ├── 8  One step
│   │   ├── ★ 8.1  An ODE is an integral you can't see all of yet: Euler to RK4  [plankton]
│   │   ├── ★ 8.2  Halve the step, then what? Order, and any scheme from its table  [plankton]
│   │   └──   8.3  Look back instead of ahead: Adams–Bashforth, leapfrog, and their first steps  [lake waves]
│   ├── 9  How big a step?
│   │   ├── ★ 9.1  The step that blows up: stability, wiggles and the CFL limit  [ocean column]
│   │   └── ★ 9.2  Let the error choose the step: tolerances, controllers, and units that fool them  [plankton]
│   └── 10 Diffrax: small parts that snap together
│       ├── ★ 10.1 One solve, five parts: term, solver, controller, saving, adjoint  [plankton]
│       ├── ★ 10.2 What the solver remembers: its state, and the loop written by hand  [lake waves]
│       ├──   10.3 Daily weather into an ODE: samples that cost you an order, and stopping when the snow is gone  [snowmelt]
│       └──   10.4 Write your own solver, and test it  [plankton]
├── VI · Fast and slow (11): what if one part is in a hurry?
│   ├── 11 Stiff problems
│   │   ├── ★ 11.1 A thousand tiny steps for nothing: what stiff means, and implicit steps  [carbon pools]
│   │   ├── ★ 11.2 Explicit where you can, implicit where you must: IMEX, matrix-free  [ocean column]
│   │   ├──   11.3 Solve the linear part exactly: a closed form inside the step  ⚒  [lake waves]
│   │   └──   11.4 Fast waves, slow currents: small steps inside a big one  [lake waves]
│   ├── 12 Go with the flow
│   │   ├── ★ 12.1 Ask where the air came from: semi-Lagrangian steps  [ash cloud]
│   │   ├──   12.2 Follow the buoys, even over the pole: steps on a curved surface  [drifting buoys]
│   │   └──   12.3 Round the pole, with waves and forcing  ⚒  [ash cloud]
│   └── 13 Keep what nature keeps
│       ├── ★ 13.1 No new highs, no new lows: steps that keep a sharp edge clean  [ash cloud]
│       ├──   13.2 Never below zero, never lose a gram: positive, conservative steps  ⚒  [carbon pools]
│       ├──   13.3 A million years without drifting off: energy and symplectic steps  [comet]
│       └──   13.4 A quiet start: filter out the waves you didn't ask for  ⚒  [lake waves]
├── VII · Run it backwards (5): what made the answer change?
│   └── 14 Gradients through time
│       ├── ★ 14.1 The gradient of a sum is its weights, and of a running sum a sum from the other end  [column of air]
│       ├── ★ 14.2 The backward march: differentiate the steps, or step the derivative?  [plankton]
│       ├── ★ 14.3 Ten thousand steps won't fit in memory: checkpoints, truncation, reversible steps  [lake waves]
│       ├──   14.4 Through an implicit step, without the matrix  ⚒  [ocean column]
│       └──   14.5 Learn the term you left out: a small network inside the ODE  [plankton]
├── VIII · Not quite sure (3): what if the push is random, or the solver is wrong?
│   ├── 15 Random pushes
│   │   ├── ★ 15.1 Weather shakes the sea: Brownian motion, SDEs, and two kinds of right  [sea temperature]
│   │   └──   15.2 One particle or the whole cloud: from paths to a density, and the drift you forgot  [ash cloud]
│   └── 16 A belief about the solution
│       └──   16.1 An ODE solver with error bars, and what a filter does with them  [plankton]
└── IX · Put it to work (3): does it hold up on a real problem?
    ├── 17 Atmosphere
    │   └──   17.1 From a spectrum to an emission rate, and how sure we are  [methane plume]
    ├── 18 Ocean
    │   └──   18.1 A year in the upper ocean, and which forcing mattered  [ocean column]
    └── 19 Land
        └──   19.1 From rain and snow to a river, tuned on its gauge  [river]
```
