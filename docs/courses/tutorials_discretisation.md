---
title: "Discretisation tutorials: the contents tree"
subtitle: "GeoStack · courses · a reference for planning other tutorial series"
short_title: "Boxes, triangles, waves"
description: "The contents tree of the discretisation tutorials for gridax, meshax and spectraldiffx, Boxes, triangles and waves, 39 notebooks in 12 chapters and seven parts, kept here as a reference for planning the other GeoStack tutorial series. The full page, with what each chapter teaches, lives in gridax."
label: "tutorials-discretisation"
date: "2026-12-22"
keywords: ["partial differential equations", "finite volumes", "triangle meshes", "unstructured grids", "spectral methods", "elliptic solvers", "limiters", "tutorials", "contents", "gridax", "meshax", "spectraldiffx"]
---

+++ {"part": "abstract"}

gridax, meshax and spectraldiffx share a tutorial series on putting a sea in a computer, called *Boxes, triangles and waves*.
It solves the same few problems (carry it, mix it, find the flow from its spin) on finite-volume boxes, on triangle meshes and with spectral methods, and ends with how to choose.
This page keeps only the tree, as context for planning a new series.
[The full page in gridax](https://jejjohnson.github.io/gridax/tutorials/) is the source: it says what each chapter is, its objectives, its symbols and key equations, what runs under the hood, where it breaks, and what each notebook will be built on.

+++

(tutorials-discretisation-order)=
## How it is ordered

The series is the twin of [the simulation series](tutorials_simulation.md): that one asks which sea to simulate, and this one asks how to put it in a computer.
Part I writes one sea down three times, and sets up the ruler that measures every error after it.
Parts II, III and IV take boxes, triangles and waves one at a time.
Parts V and VI are the two jobs that every model has, carrying and solving, each done on boxes and then on triangles.
Part VII puts the answers side by side, by error against cost, and ends on a real coast.
The 24 notebooks with a ★ are a core path that can be read alone.

Eighteen of the notebooks came out of the simulation series when the two were split in December 2026.

(tutorials-discretisation-tree)=
## The tree

The tree is a copy of the one on [the page in gridax](https://jejjohnson.github.io/gridax/tutorials/); when the two differ, gridax is right.
The scenario and the method of each notebook are in square brackets, and a 📍 marks a real place.

```text
Boxes, triangles and waves (39)        ★ = core path, ⚒ = needs new code
├── I · One equation, three ways to write it down (3): what does a computer keep of a smooth sea?
│   └── 1  The same sea three times
│       ├── ★ 1.1  A sea becomes a list of numbers: box averages, corner values, wave heights  [island sea · all three]
│       ├── ★ 1.2  One warm patch, carried three ways  [warm eddy · all three]
│       └── ★ 1.3  How wrong is it, and how fast does it get better? Error, order, and a made-up answer to check against  [warm eddy · all three]
├── II · Boxes (6): where does each number live?
│   ├── 2  Boxes and walls
│   │   ├── ★ 2.1  What comes in, minus what goes out: the budget of one box  [river plume · boxes]
│   │   ├── ★ 2.2  Why the current sits on the walls: staggering, and the pattern a plain grid can't see  [lake · boxes]
│   │   ├── ★ 2.3  Land, sea and the line between: one mask and a ring of ghost boxes  [island sea · boxes]
│   │   └──   2.4  Round planets, uneven boxes: spheres, stretched levels, layers  [globe · stretched boxes]
│   └── 3  Reading the neighbours
│       ├── ★ 3.1  A slope from a few boxes: weights, order, and waves that run slow on a grid  [ocean swell · boxes]
│       └── ★ 3.2  Spin and squeeze: vorticity, divergence, and sums that cancel to the last digit  [ocean eddies · boxes]
├── III · Triangles (7): what if the boxes followed the coast?
│   ├── 4  From a coast to a mesh
│   │   ├── ★ 4.1  A coast is not a staircase: points that crowd at the shore, and the triangles between them  [island sea · triangles]
│   │   ├── ★ 4.2  Cut out the land: puddles, pinched corners, and a name for every open edge  [river plume · triangles]
│   │   └── ★ 4.3  Is this mesh any good? Thin triangles, small ones, and the step they force  [island sea · triangles]
│   └── 5  What touches what
│       ├── ★ 5.1  Who shares this edge, and which way does it point? The budget of one triangle  [river plume · triangles]
│       ├── ★ 5.2  Corner or middle? Two homes for a field, and the cell each one owns  [island sea · triangles]
│       ├──   5.3  A slope with no rows or columns: two recipes, and where each goes wrong  [temperature front · triangles]
│       └──   5.4  No poles, no seams: a globe made of triangles  [globe · triangles]
├── IV · Waves (3): what if every number covers the whole domain?
│   └── 6  Spectral methods
│       ├── ★ 6.1  A slope is a multiplication: Fourier, and the false waves a product makes  [solitons inside the sea · waves]
│       ├──   6.2  Crowd the points at the wall: Chebyshev  [wind on the sea surface · waves]
│       └──   6.3  All the way round, poles included: spherical harmonics  ⚒  [planetary waves · waves]
├── V · Move it, mix it (6): what carries a thing from cell to cell?
│   ├── 7  Through the walls of a box
│   │   ├── ★ 7.1  Smear or wiggle: the choice every transport scheme makes  [ash cloud · boxes]
│   │   ├── ★ 7.2  Sharp edges that stay sharp: limiters and WENO, in two dimensions  [ash cloud · boxes]
│   │   ├──   7.3  Up against the coast, and up through the water: narrower stencils, vertical fluxes  [river plume · boxes]
│   │   └── ★ 7.4  Smooth only what the grid can't hold: diffusion, fourth-order diffusion, stress  [temperature front · boxes]
│   └── 8  Through the edges of a triangle
│       ├── ★ 8.1  Upwind when there is no row: MUSCL, and limiters that look all the way round  [island sea · triangles]
│       └──   8.2  Mixing across crooked edges: when two neighbours are enough, and when they lie  [temperature front · triangles]
├── VI · The answer everyone must agree on (7): what if one cell depends on all of them?
│   ├── 9  Elliptic solves on boxes
│   │   ├── ★ 9.1  One eddy is felt everywhere: from spin to flow, and how far the pull reaches  [ocean eddies · boxes]
│   │   ├── ★ 9.2  Turn a solve into a division: sines, cosines, and the wall each one fits  [double gyre · boxes]
│   │   ├── ★ 9.3  A coastline breaks the trick, and a small matrix mends it: capacitance  [island sea · boxes]
│   │   ├──   9.4  Or guess and improve: conjugate gradients and multigrid, with the easy solve as a helper  [island sea · boxes]
│   │   └──   9.5  Water you can't squeeze: the pressure that keeps it so, and flow through a strait  [strait · boxes]
│   └── 10 Elliptic solves on triangles
│       ├── ★ 10.1 The coast comes for free: the cotangent Laplacian, and the finite elements hiding in it  [island sea · triangles]
│       └──   10.2 Factor once or guess every time: two solvers, and a gradient for the price of one more solve  [island sea · triangles]
└── VII · Which one? (7): how do you choose, and how do you defend it?
    ├── 11 Side by side
    │   ├── ★ 11.1 An eddy meets an island, three times: staircase, triangles, mended waves, and error against cost  [island sea · all three]
    │   ├──   11.2 Fine here, coarse there: what the smallest cell costs everybody else  [strait · stretched boxes, triangles]
    │   ├── ★ 11.3 A field or a cloud of particles? The same release, carried both ways  [ash cloud · boxes, particles]
    │   ├──   11.4 Does the gradient survive? Limiters, solves and masks under a backward run  [ash cloud · boxes, triangles]
    │   └──   11.5 From boxes to triangles and back, without losing a gram  ⚒  [river plume · boxes, triangles]
    └── 12 On a real coast
        ├──   12.1 Your own coast: from a shoreline to a choice you would defend  [Mediterranean 📍 · boxes, triangles]
        └──   12.2 A tsunami on triangles: one mesh from the open ocean to the harbour  ⚒  [tsunami · triangles]
```
