---
title: "Ocean and atmosphere simulation tutorials: the contents tree"
subtitle: "GeoStack · courses · a reference for planning other tutorial series"
short_title: "PDEs and simulation"
description: "The contents tree of the simulation tutorials for sesmax, 47 notebooks in 18 chapters and eight parts, kept here as a reference for planning the other GeoStack tutorial series. The full page, with what each chapter teaches, lives in sesmax."
label: "tutorials-simulation"
date: "2026-12-17"
keywords: ["partial differential equations", "scenarios", "ocean models", "parameterization", "tutorials", "contents", "sesmax"]
---

+++ {"part": "abstract"}

sesmax has a tutorial series on simulating the ocean and the atmosphere, called *A planet in boxes*.
It treats every model as the same five pieces: a state, a slope, a start, an edge and a step.
Grids, meshes and spectral methods have a series of their own, [Boxes, triangles and waves](tutorials_discretisation.md).
This page keeps only the tree, as context for planning a new series.
[The full page in sesmax](https://jejjohnson.github.io/sesmax/tutorials/) is the source: it says what each chapter is, its objectives, its symbols and key equations, what runs under the hood, where it breaks, and what each notebook will be built on.

+++

(tutorials-simulation-order)=
## How it is ordered

The series opens with the anatomy of one PDE, and cuts its slope in three ways: by physics, by what we know, and by speed.
One short part then says just enough about grids to read the rest, and points to the discretisation series for the whole story.
Then the sea is written down, from one layer of water to several on a round planet.
After that the series turns to models as objects: how to change one piece, how to test a run, and what to put in place of the things a model leaves out.
Air and ice follow, and the capstones come last.
The 30 notebooks with a ★ are a core path that can be read alone.

Every example runs on something found in nature, such as a warm eddy, a tsunami or a wind-driven double gyre.
The series tags each notebook with a *scenario* (what is simulated, in the sense of sesmax's scenarios) and a *domain* (the shape of the sea and what its edges do), and the domain decides which methods fit.

(tutorials-simulation-tree)=
## The tree

The tree is a copy of the one on [the page in sesmax](https://jejjohnson.github.io/sesmax/tutorials/); when the two differ, sesmax is right.
The scenario and the domain of each notebook are in square brackets, and a 📍 marks a real place.

```text
A planet in boxes (47)        ★ = core path, ⚒ = needs new code
├── I · The anatomy of a PDE (8): what is every simulation made of?
│   ├── 1  The slope
│   │   ├── ★ 1.1  The whole animal: a state, a slope, a start, an edge, a step  [warm eddy · periodic box]
│   │   ├── ★ 1.2  Cut it by physics: run each term alone, and see how far each one reaches  [warm eddy · periodic box]
│   │   ├── ★ 1.3  Cut it by what we know: resolved, approximated, given, missing  [double gyre · closed basin]
│   │   └── ★ 1.4  Which term wins? A few numbers that say what a run is  [double gyre · closed basin]
│   ├── 2  The start and the edge
│   │   ├── ★ 2.1  Where does it begin? Balanced, random and spun-up starts, and how long a model remembers  [ocean jet · channel]
│   │   └── ★ 2.2  What happens at the edge? How many conditions each term wants, and letting waves leave  [ocean swell · open box]
│   └── 3  The step
│       ├── ★ 3.1  From a slope to a step: what a scheme does, and which term sets its limit  [warm eddy · periodic box]
│       └── ★ 3.2  Cut it by speed: fast terms, slow terms, and a scheme for each  [lake waves · closed basin]
├── II · Where the numbers live (3): how much must you know about the grid?
│   └── 4  Just enough grid
│       ├── ★ 4.1  Boxes, triangles or waves? What each is good at, and what this series uses  [island sea · basin with an island]
│       ├── ★ 4.2  The sea in boxes: walls, corners, a coast, and fluxes that cancel  [island sea · basin with an island]
│       └── ★ 4.3  From spin to flow in one line: the solve inside every balanced model  [ocean eddies · periodic box]
├── III · Water on a turning planet (13): which motions do you keep?
│   ├── 5  Shallow water
│   │   ├── ★ 5.1  A wave crosses an ocean: gravity waves, a seabed, and the step they force  [tsunami · open box]
│   │   ├── ★ 5.2  Drop a bump of water and spin it: adjustment, and the radius that decides who wins  [warm eddy · periodic box]
│   │   ├── ★ 5.3  Steep and swirling: potential vorticity, and what each scheme keeps  [ocean jet · channel]
│   │   ├──   5.4  How El Niño travels: waves trapped at the equator  [equatorial ocean · closed basin]
│   │   └──   5.5  The Moon pulls on a bay: tides  ⚒  [tidal bay · open box]
│   ├── 6  Quasi-geostrophy
│   │   ├── ★ 6.1  Small eddies merge, thin threads tear: turbulence, with waves and then with boxes  [ocean eddies · periodic box]
│   │   ├── ★ 6.2  Leave the fast waves out: one equation, one solve, longer steps  [ocean eddies · periodic box]
│   │   └── ★ 6.3  Why the Gulf Stream hugs the west  [double gyre · closed basin]
│   ├── 7  Layers
│   │   ├── ★ 7.1  Stack the layers: vertical modes, one radius each  [double gyre · closed basin]
│   │   ├── ★ 7.2  Where eddies get their energy: an unstable jet, and a budget for every scale  [ocean jet · channel]
│   │   └──   7.3  Layers that move freely: the fast surface wave, what balance threw away, and layers that vanish  ⚒  [ocean jet · channel]
│   └── 8  The sphere
│       ├──   8.1  A jet around the planet: shallow water on a band of latitudes  [mid-latitude jet · band of latitudes]
│       └──   8.2  The whole planet, poles included: the same jet in harmonics  ⚒  [mid-latitude jet · whole globe]
├── IV · A model you can take apart (2): how do you change one thing and nothing else?
│   └── 9  Small parts that add up
│       ├── ★ 9.1  Write your own model: every part of the anatomy as an object, then swap one  [lake · closed basin]
│       └── ★ 9.2  Wind, seasons and everything that comes from outside  [double gyre · closed basin]
├── V · Can you trust it? (6): is the code right, is the run right, will it last?
│   ├── 10 Checks
│   │   ├── ★ 10.1 Catch the bug before the run: budgets, symmetry, walls, order, adjoints  [lake · closed basin]
│   │   └── ★ 10.2 Looks right, is wrong: a current too thin for the grid, and an energy that won't add up  [double gyre · closed basin]
│   └── 11 Long runs
│       ├── ★ 11.1 Ten years in chunks: watch it, stop it, pick it up again  [double gyre · closed basin]
│       ├──   11.2 A run from a file, and a basin with a real coast and seabed  ⚒  [Mediterranean 📍 · real coast]
│       ├──   11.3 Sixty-four oceans at once: random starts that know the coast, who survives, what the average hides  [ocean eddies · closed basin]
│       └──   11.4 Why is it slow? Stencils, their gradients, and cutting the sea into pieces  ⚒  [ocean eddies · periodic box]
├── VI · What the model leaves out (9): what stands in for the rest?
│   ├── 12 Many scales
│   │   ├── ★ 12.1 Keep, drop, stand in: the exact term a coarse sea is missing  [ocean eddies · periodic box]
│   │   ├── ★ 12.2 Two clocks: drop the fast part, average it, or let it shake the slow one  [weather over the sea · one point]
│   │   └──   12.3 A few patterns instead of a million boxes: reduced models, and what they lose  [ocean eddies · periodic box]
│   ├── 13 Stand-ins
│   │   ├── ★ 13.1 Too small for the grid: friction laws, and what they must never create  [ocean eddies · periodic box]
│   │   ├── ★ 13.2 Not in the equations at all: missing physics, and how to tell it from a coarse grid  [double gyre · closed basin]
│   │   └──   13.3 Eddies slide along the layers, and spend energy doing it  ⚒  [ocean jet · channel]
│   └── 14 Learn it
│       ├── ★ 14.1 Which drag made this flow? Gradients through a model, and how far back they hold  [ocean eddies · periodic box]
│       ├── ★ 14.2 Learn the missing term, let it run, and race it against the fine model  [ocean eddies · periodic box]
│       └──   14.3 Match the climate, not the weather  ⚒  [ocean eddies · periodic box]
├── VII · The rest of the planet (3): what else is a sum of terms?
│   └── 15 Air, ice and sea
│       ├──   15.1 A planet's temperature in one equation, and how it freezes over  [energy balance · one point]
│       ├──   15.2 Storms on a jet: a two-layer atmosphere  ⚒  [mid-latitude jet · channel]
│       └──   15.3 A slab of sea, a skin of ice, the air above: coupling that loses nothing  ⚒  [polar sea · one point]
└── VIII · Put it to work (3): does it hold up on a real problem?
    ├── 16 Ocean
    │   └──   16.1 A Gulf Stream from scratch: from an empty grid to a run you would defend  [double gyre · closed basin]
    ├── 17 Atmosphere
    │   └──   17.1 Ash over a continent: where a jet takes an eruption  [ash cloud, mid-latitude jet · band of latitudes]
    └── 18 Coast
        └──   18.1 How high at the harbour? A tsunami, and the gradient that finds its source  [tsunami · open box]
```
