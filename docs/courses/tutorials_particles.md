---
title: "Particle tutorials: the contents tree"
subtitle: "GeoStack · courses · a reference for planning other tutorial series"
short_title: "Particles"
description: "The contents tree of the tracerax tutorials on Lagrangian particles, Go with the flow, 38 notebooks in 16 chapters and five parts, kept here as a reference for planning the other GeoStack tutorial series. The full page, with what each chapter teaches, lives in tracerax."
label: "tutorials-particles"
date: "2026-12-19"
keywords: ["Lagrangian", "particles", "advection", "Langevin", "well-mixed condition", "random displacement", "Maxey–Riley", "concentrations", "residence time", "footprints", "connectivity", "FTLE", "drifters", "tutorials", "contents", "tracerax"]
---

+++ {"part": "abstract"}

tracerax has a tutorial series on Lagrangian particles, called *Go with the flow*.
It carries particles through currents and winds, forward and backward in time, with turbulence, diffusion and inertia, counts them into concentrations and residence times, and asks where the flow takes things: connectivity between regions, transport barriers and the skill of a drifter forecast.
This page keeps only the tree, as context for planning a new series.
[The full page in tracerax](https://jejjohnson.github.io/tracerax/tutorials/) is the source: it says what each chapter is, its objectives, its symbols and key equations, what runs under the hood, where it breaks, and what each notebook will be built on.

+++

(tutorials-particles-order)=
## How it is ordered

The whole series hangs on one idea: a Lagrangian calculation carries a set of positions through a velocity and counts where they go, and everything else (concentrations, connectivity, barriers, skill) is a sum over those positions or over the time they spend somewhere.
Part I seeds particles and reads a velocity at each of them, Part II moves them with each kind of physics, from the well-mixed Langevin step of [@thomson1987] to the inertia of floating objects, and takes gradients through a run.
Part III counts them, Part IV asks where they went, with ridges of the finite-time Lyapunov exponent as transport barriers [@shadden2005lcs], and Part V runs an oil-spill forecast, a reef network and a search for the source of debris.
The 18 notebooks with a ★ are a core path that can be read alone.

Every example runs on something people really track: an oil spill, a gas plume in the boundary layer, sargassum rafts, coral larvae, water in a bay and surface drifters, mostly in the currents of a wind-driven gyre from sesmax.
The velocity fields, the reading of a grid at a point and the time stepping stay in the sesmax, functax and integrix series, and plumes and their footprints are carried further in the methane series.

(tutorials-particles-tree)=
## The tree

The tree is a copy of the one on [the page in tracerax](https://jejjohnson.github.io/tracerax/tutorials/); when the two differ, tracerax is right.

```text
Go with the flow (38)        ★ = core path, ⚒ = needs new code

I · Particles and the flow that moves them                    tracerax.particles, tracerax.velocity
  1  A cloud of particles
     1.1 ★ A spill as particles: at a point, along a line, in a box, over hours
     1.2   Masses, release times and the active flag
  2  The velocity at a particle
     2.1 ★ A current from a grid, each component on its own nodes
     2.2 ★ Leeway: a current plus three per cent of the wind
     2.3   A wind on its own clock                                           ⚒
     2.4   Coasts: a velocity extended onto land, and particles that stop    ⚒

II · Moving them                                              tracerax.advect
  3  Following the current
     3.1 ★ One loop for every step: forward in time, the trajectory, the domain
     3.2 ★ Backward in time: where did this water come from?
     3.3   Releases inside a step, the step size and the order
  4  On the sphere
     4.1 ★ Across the date line and over the pole, on unit vectors
     4.2   Single precision on the sphere: why the steps must be long
  5  Turbulence in the boundary layer
     5.1 ★ A Langevin step and the well-mixed condition
     5.2   Walls: the ground, the lid and any number of crossings
  6  Diffusion at the sea surface
     6.1 ★ A random displacement, and the drift that keeps a cloud uniform
     6.2   A diffusivity read from a grid
  7  Objects with inertia
     7.1 ★ Sargassum rafts: the Maxey–Riley step for buoyant objects
     7.2   The slow manifold: inertia without memory, and where it fails
  8  Gradients through a run
     8.1 ★ How far the landing point moves when the release or the windage moves
     8.2   Find the source: a backward problem solved with gradients

III · Counting them                                           tracerax.bin
  9  From particles to concentrations
     9.1 ★ Cells, deposits and a concentration map
     9.2   How many particles: counting noise and cloud-in-cell
     9.3   Columns: from a cloud in three dimensions to what a satellite sees
  10 Sums without trajectories
     10.1 ★ Residence in each cell, summed during the run
     10.2   A continuous source from one puff
     10.3   Your own accumulator
  11 Footprints
     11.1   A satellite pixel's surface footprint, from a backward run

IV · Where it goes                                            tracerax.analysis, diagnostix
  12 Regions and connectivity
     12.1 ★ Larvae between reefs: the connectivity matrix
     12.2 ★ Retention in a bay: the time spent in each region
     12.3   Ending in a region, or ever visiting it
  13 Transport barriers
     13.1 ★ Ridges of the finite-time Lyapunov exponent: the walls the flow builds
     13.2   Forward and backward: repelling and attracting ridges
     13.3   On the sphere, over long windows
  14 Scoring trajectories
     14.1 ★ A simulated drifter against an observed one: separation and skill
     14.2   Absolute and pair dispersion: from ballistic to diffusive
  15 Trajectories as labelled data
     15.1   Particles and times as an xarray Dataset, seeded and advected as operators  ⚒

V · Capstones
  16 Capstones
     16.1 ★ An oil spill: an ensemble of winds, a concentration and where it beaches  ⚒
     16.2 ★ A reef network: connectivity over ten years of currents
     16.3   Where did the debris come from: backward runs and a gradient search
```
