---
title: "Neural field and neural operator tutorials: the contents tree"
subtitle: "GeoStack · courses · a reference for planning other tutorial series"
short_title: "Neural fields and operators"
description: "The contents tree of the geonnax tutorials on neural fields and neural operators, Functions in, functions out, 50 notebooks in 16 chapters and nine parts, kept here as a reference for planning the other GeoStack tutorial series. The full page, with what each chapter teaches, lives in geonnax."
label: "tutorials-neural-fields"
date: "2026-12-18"
keywords: ["neural fields", "implicit neural representations", "SIREN", "Fourier features", "neural operators", "Fourier neural operator", "spherical FNO", "emulators", "tutorials", "contents", "geonnax"]
---

+++ {"part": "abstract"}

geonnax has a tutorial series on neural fields and neural operators, called *Functions in, functions out*.
A neural field is a network that is the field, read at any place and time; a neural operator is a network that maps one field to another.
The series builds both from small parts, puts them on the sphere and round coastlines, steps them forward in time, and tests them against the methods in use today.
This page keeps only the tree, as context for planning a new series.
[The full page in geonnax](https://jejjohnson.github.io/geonnax/tutorials/) is the source: it says what each chapter is, its objectives, its symbols and key equations, what runs under the hood, where it breaks, and what each notebook will be built on.

+++

(tutorials-neural-fields-order)=
## How it is ordered

The whole series hangs on one idea: a field is a function and so is the map between two fields, and a network can stand for either as long as its features and architecture can represent the scales you care about and no finer.
Parts I and II fit a network to coordinates, find out why it blurs, and build networks made for fields: encoders, sine networks, multiplicative filters and separable networks.
Part III moves them onto the sphere, Part IV takes their derivatives and adds physics, and Part V lets one network hold many fields.
Part VI turns to operators (Fourier, wavelet, local, spherical and irregular), Part VII steps them forward in time, Part VIII asks where to trust them, and Part IX tests both kinds against optimal interpolation and a numerical model.
The 21 notebooks with a ★ are a core path that can be read alone.

Every example runs on something people really map or forecast with a network, such as sea surface temperature with clouds, sea level from altimeter tracks or eddies in a quasi-geostrophic ocean.
Bases, transforms and derivatives stay in the functax series, error bars in the Bayesian neural network series, neural-field 4D-Var in the data assimilation series, and neural ODEs in the integration series.

(tutorials-neural-fields-tree)=
## The tree

The tree is a copy of the one on [the page in geonnax](https://jejjohnson.github.io/geonnax/tutorials/); when the two differ, geonnax is right.
The system that each notebook runs on is in square brackets.

```text
Functions in, functions out (50)        ★ = core path, ⚒ = needs new code, ✎ = reworks a page these docs already have
├── I · A network you can call anywhere (8): can a network be the field itself?
│   ├── 1  A field as a network
│   │   ├── ★ 1.1  Feed it coordinates, get a temperature back: a plain network fitted to cloudy pixels, and the blur it leaves  [sea surface temperature]
│   │   ├── ★ 1.2  Why the fronts go soft: spectral bias, measured as the spectrum the fit misses  [sea surface temperature]
│   │   └──   1.3  Grid, basis or network? The same gap filled three ways, with memory and error  [sea surface temperature]
│   └── 2  Encode the coordinates
│       ├── ★ 2.1  Sines of the coordinates: Gaussian Fourier features and the one knob that sets the finest scale  [sea surface temperature]
│       ├── ★ 2.2  Too sharp is noise: choosing the bandwidth on held-out pixels  [sea surface temperature]
│       ├──   2.3  Seasons and days come round: cyclic time encoders and standardised coordinates  [air temperature at stations]
│       ├──   2.4  Features that talk to each other: interaction features and the BayesNF core  [air quality stations]
│       └──   2.5  Fourier features are random features: the kernel a network starts from  [sea surface temperature]
├── II · Networks built for fields (8): which architecture draws a sharp front?
│   ├── 3  Sine networks
│   │   ├── ★ 3.1  SIREN: sine activations, the initialisation that keeps them alive, and what ω₀ does  [sea surface height]
│   │   ├── ★ 3.2  Fine and coarse in one network: MultiScaleSIREN and log-spaced frequencies  [sea surface height]
│   │   └──   3.3  When SIREN fits the noise: frequency too high, data too sparse  [sea surface height]
│   ├── 4  Multiply, don't stack
│   │   ├──   4.1  Multiplicative filter networks: FourierNet and GaborNet, and why they are sums of sines  [sea surface height]
│   │   └──   4.2  Local wiggles: Gabor filters for a field with a sharp, small feature  [methane plume]
│   └── 5  Space and time at scale
│       ├── ★ 5.1  One network per axis: SeparableINR and a year of daily maps at the cost of one  [sea surface temperature]
│       ├──   5.2  Minibatches of points: fitting millions of observations with pipekit-train  [along-track sea level]
│       └──   5.3  Read the field anywhere: decode a coarse map at any resolution with a local implicit decoder  ⚒  [sea surface temperature]
├── III · Fields on a round planet (5): what changes on the sphere?
│   └── 6  Encoders for the sphere
│       ├── ★ 6.1  Longitude wraps, the pole is a point: why raw lon/lat fails, and 3D Cartesian features  [surface air temperature]
│       ├── ★ 6.2  Spherical-harmonic features: a band limit as a resolution  [global methane]
│       ├──   6.3  A region on the globe: Slepian and hybrid encoders for a basin  [Mediterranean sea level]
│       ├──   6.4  Equal-area pixels as features: a HEALPix feature grid  ⚒  [global methane]
│       └──   6.5  Context as input: elevation, land fraction and a GeoContextEncoder  [surface air temperature]
├── IV · Slopes and physics (5): can the field obey the equations?
│   └── 7  Differentiate the network
│       ├── ★ 7.1  The slope of the sea is the current: geostrophic velocities from a fitted SIREN  [sea surface height]
│       ├── ★ 7.2  Gradients on the sphere: surface gradient and Laplace–Beltrami of a global field  [global methane]
│       ├──   7.3  Fit the slope, not the value: supervising a field through its derivatives  [wind and pressure]
│       ├── ★ 7.4  Physics as a penalty: an advection–diffusion residual at collocation points, and where it fails  [tracer in a river]
│       └──   7.5  Water that cannot pile up: divergence-free fields by construction  [ocean currents]
├── V · Many fields, one network (5): what if every day is a new field?
│   └── 8  Conditioning
│       ├── ★ 8.1  A code per day: FiLM conditioning with ConditionedINR  [sea surface temperature]
│       ├──   8.2  A network that writes networks: HyperSIREN and GeneratedSiren  [sea surface temperature]
│       ├──   8.3  No encoder at all: an auto-decoder with a latent table and shift modulation  ⚒  [sea surface temperature]
│       ├──   8.4  Learn to fit fast: a meta-learned starting point for each new field  [sea surface temperature]
│       └──   8.5  Filters under a code: FourierNet and GaborNet inside ConditionedINR  ⚒  [sea surface height]
├── VI · Learn the map between fields (12): can a network learn the physics, not one solution?
│   ├── 9  From a field to an operator
│   │   ├── ★ 9.1  Vorticity now, vorticity tomorrow: what an operator learns, and a U-Net baseline  [ocean eddies]
│   │   └── ★ 9.2  Train at one resolution, run at another: what discretisation-invariant means, tested  [ocean eddies]
│   ├── 10 Fourier neural operators
│   │   ├── ★ 10.1 A convolution done in Fourier space: SpectralConv, kept modes, and the FNO  [ocean eddies]
│   │   ├──   10.2 Walls are not periodic: domain padding for a closed basin  [wind-driven gyre]
│   │   ├──   10.3 Fewer weights, same skill: CP, Tucker and tensor-train factorised kernels  [ocean eddies]
│   │   └──   10.4 Aliasing in the activation: CNO, anti-aliased activations and band-limited resizing  [ocean eddies]
│   ├── 11 Local and multiscale operators
│   │   ├──   11.1 Fronts are local: wavelet neural operators and the multiscale wavelet transformer  [sea surface temperature fronts]
│   │   └──   11.2 A stencil plus a spectrum: the local neural operator  [ocean eddies]
│   ├── 12 Operators on the sphere
│   │   ├── ★ 12.1 The globe has no corners: the spherical FNO on a rotating shallow-water planet  [global shallow water]
│   │   └──   12.2 Local on the sphere: spherical wavelet convolutions  [global shallow water]
│   └── 13 Coasts, islands and swaths
│       ├── ★ 13.1 Three routes round a coast: a regridded FNO, a Slepian ManifoldNO and a GeoFNO  ✎  [Mediterranean sea level]
│       └──   13.2 A curved swath without regridding: an FNO on index space with coordinates as channels  ✎  [satellite swath]
├── VII · Step forward in time (4): what happens when the output is the next input?
│   └── 14 Rollouts
│       ├── ★ 14.1 One step is easy, a hundred are not: autoregressive rollouts and how the error grows  [ocean eddies]
│       ├──   14.2 Train on the rollout: multi-step losses, unrolled through time  [ocean eddies]
│       ├──   14.3 Memory in the network: ConvLSTM and ConvGRU cells scanned over a sequence  [rain radar nowcasting]
│       └──   14.4 Attention over the field: windowed, linear and wavelet attention in a U-Net  [rain radar nowcasting]
├── VIII · Know when the field is a guess (1): where should you not trust it?
│   └── 15 Uncertainty heads
│       └──   15.1 Distance-aware heads on an operator: spectral normalisation and a random-feature GP output  [ocean eddies]
└── IX · Put it to work (2): does it beat the method people use today?
    └── 16 Capstones
        ├── ★ 16.1 Sea level from tracks: a neural field against the operators and optimal interpolation  [along-track sea level]
        └──   16.2 An eddy emulator for one season: operator, rollout and the energy it loses  [ocean eddies]
```
