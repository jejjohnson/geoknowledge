---
title: "Methane tutorials: the contents tree"
subtitle: "GeoStack · courses · a reference for planning other tutorial series"
short_title: "Methane"
description: "The contents tree of the methane tutorials for plumax, radtrax, radiomax and tracerax, 176 notebooks in 35 chapters and thirteen parts, kept here as a reference for planning the other GeoStack tutorial series. The full page, with what each chapter teaches, lives in plumax."
label: "tutorials-methane"
date: "2026-12-17"
keywords: ["methane", "plumes", "matched filter", "radiative transfer", "segmentation", "plume vetting", "persistency", "inversion", "tutorials", "contents", "plumax"]
---

+++ {"part": "abstract"}

plumax has a tutorial series on methane, "Follow the methane", which teaches radtrax, radiomax and tracerax along the way.
It follows the gas from one leaking valve to a satellite pixel and back to kilograms an hour, and then on to who leaks, how often, what we miss, a basin and the whole planet.
This page keeps only the tree, as context for planning a new series.
[The full page in plumax](https://jejjohnson.github.io/plumax/tutorials) is the source: it says what each chapter is, its objectives, its symbols and key equations, what runs under the hood, where it breaks, and what each notebook will be built on.

+++

(tutorials-methane-order)=
## How it is ordered

The series runs the whole chain once, quickly, and then goes forwards: the gas in the wind, from the Gaussian plume to large eddies, and the light through the gas, from Beer–Lambert to a full radiative-transfer model.
Then it goes backwards for one scene: find the gas, draw the plume and test whether it is gas, measure it, look at what stands on the ground, and say who did it.
After that it turns to time and to what was missed: probability of detection, persistency and populations.
The last parts add it all up, from a basin to the planet, linking point-source imagers, area mappers and global mappers, and the capstones come last.
The 91 notebooks with a ★ are a core path that can be read alone.

Every example runs on a named system, such as a compressor station, a coal-mine vent, a gas field or the Permian basin.

(tutorials-methane-tree)=
## The tree

The tree is a copy of the one on [the page in plumax](https://jejjohnson.github.io/plumax/tutorials); when the two differ, plumax is right.
The system that each notebook runs on is in square brackets.

```text
Follow the methane (176)   ★ core path (91)   ⚒ needs new code (33)

I · The whole chain (2)
└── 1 One leak, once through
    ├── ★ 1.1 From a valve to kilograms an hour, in one pass  [compressor station]
    └── ★ 1.2 ppb, ppm·m, kg/m², kg/h: the units and the sizes  [compressor station]

II · The gas in the wind (19)
├── 2 The weather near the ground
│   ├── ★ 2.1 Wind profile, friction velocity, heat: Monin–Obukhov  [open plain]
│   ├──   2.2 Stability classes and the mixing height  [open plain]
│   └── ★ 2.3 Which wind? ERA5, WRF, and how wrong they are  [compressor station]
├── 3 The Gaussian plume
│   ├── ★ 3.1 From advection–diffusion to the plume formula  [compressor station]
│   ├── ★ 3.2 Ground, lid and dispersion curves  [compressor station]
│   ├──   3.3 Plume rise: hot gas, stacks and effective height  [flare]
│   ├──   3.4 A meandering centreline  [pipeline blowout]
│   └──   3.5 Several sources, lines and areas  ⚒  [landfill]
├── 4 The Gaussian puff
│   ├── ★ 4.1 One puff, then many: when puffs become a plume  [compressor station]
│   ├── ★ 4.2 Wind and leak that change with time  [gas well]
│   └──   4.3 Random puff paths: why one image isn't the mean  [pipeline blowout]
├── 5 Turbulence and particles
│   ├── ★ 5.1 Random walk or Langevin: the memory of an eddy  [compressor station]
│   ├──   5.2 Turbulence that changes with height (Hanna)  [open plain]
│   └──   5.3 How many particles? Noise, kernels and cost  [compressor station]
└── 6 Finite volumes and large eddies
    ├── ★ 6.1 The plume on a grid: advection, diffusion, walls  [compressor station]
    ├──   6.2 Closures: K-theory, Monin–Obukhov, Smagorinsky  [open plain]
    ├── ★ 6.3 Large-eddy simulation: what it resolves  ⚒  [pipeline blowout]
    ├──   6.4 One leak through all five transport models  ⚒  [compressor station]
    └──   6.5 Learn the transport: an emulator and its adjoint  ⚒  [compressor station]

III · The light through the gas (14)
├── 7 Spectroscopy
│   ├── ★ 7.1 Lines from HITRAN: strength, width, pressure  [column of air]
│   ├── ★ 7.2 Voigt profiles and cross-section tables  [column of air]
│   └──   7.3 Line by line and the continuum, differentiable  ⚒  [column of air]
├── 8 Beer–Lambert
│   ├── ★ 8.1 One slab of gas: transmittance and optical depth  [column of air]
│   ├── ★ 8.2 Linear, Taylor or exact: where the line bends  [compressor station]
│   └── ★ 8.3 The light path: Sun, ground, sensor, air mass  [desert scene]
├── 9 The full radiative-transfer model
│   ├── ★ 9.1 An atmosphere in layers: pressure, heat, opacity  [column of air]
│   ├── ★ 9.2 Sun, surface, layers, sensor: radiance end to end  [desert scene]
│   ├──   9.3 Layers against the slab: the error you accept  [desert scene]
│   ├──   9.4 Scattering: Rayleigh, aerosol, two-stream  ⚒  [city scene]
│   └──   9.5 Jacobians, and an emulator of the whole model  ⚒  [desert scene]
└── 10 The instrument
    ├── ★ 10.1 Spectral response: from a spectrum to bands  [desert scene]
    ├──   10.2 Blur, pixels and noise  [desert scene]
    └── ★ 10.3 Who sees what: point, area and global mappers  [world]

IV · Find the gas (27)
├── 11 Band ratios
│   ├── ★ 11.1 One pass, two bands: MBSP, SBMP and MBMP  [desert scene]
│   └──   11.2 Reference day, scale factor, and what fools them  [farmland scene]
├── 12 The matched filter
│   ├── ★ 12.1 Derive it: whitening, target, best linear score  [desert scene]
│   ├── ★ 12.2 The target: unit absorption, linear or finite plume  [desert scene]
│   ├── ★ 12.3 The covariance: shrinkage and low rank  [desert scene]
│   └── ★ 12.4 Noise, threshold, and the smallest plume you can see  [desert scene]
├── 13 Advanced matched filters
│   ├── ★ 13.1 Clusters: a Gaussian mixture of backgrounds  [city scene]
│   ├── ★ 13.2 How many clusters? Size, shrinkage, soft or hard  [city scene]
│   ├──   13.3 Local windows, and one filter per detector column  ⚒  [farmland scene]
│   ├──   13.4 The plume in its own background: two passes  ⚒  [compressor station]
│   ├──   13.5 Sparse, positive and albedo-corrected  ⚒  [desert scene]
│   ├──   13.6 Heavy tails: log-normal, Student-t, ACE  ⚒  [city scene]
│   ├──   13.7 Several gases at once  ⚒  [flare]
│   └──   13.8 One background from many scenes, streamed  [desert scene]
├── 14 The background
│   ├── ★ 14.1 What would we see without the plume? Four answers  [farmland scene]
│   ├── ★ 14.2 Predict it from the other bands: PCA, kernels, GP  ⚒  [farmland scene]
│   ├── ★ 14.3 Simulate it: surfaces through the full light model  [city scene]
│   ├── ★ 14.4 Learn it: an autoencoder and a flow  [farmland scene]
│   ├──   14.5 Simulate, then learn: pretrain and fine-tune  [city scene]
│   └──   14.6 Carry the background's error into the gas  [farmland scene]
├── 15 The full retrieval
│   ├── ★ 15.1 Optimal estimation: prior, Jacobian, posterior  [column of air]
│   ├──   15.2 The matched filter as its flat-prior limit  [desert scene]
│   └──   15.3 Methane, water and surface, fitted together  ⚒  [farmland scene]
└── 16 Learned detectors
    ├── ★ 16.1 Implant a plume, and see if you find it  [desert scene]
    ├── ★ 16.2 Train a U-Net on simulated plumes in real scenes  [desert scene]
    ├──   16.3 Simulated or real labels: mixing and domain shift  [city scene]
    └──   16.4 Matched filter or network? Score them fairly  [city scene]

V · Draw the plume, then doubt it (24)
├── 17 Plume segmentation
│   ├── ★ 17.1 Smooth first: Gaussian, median and total variation  [desert scene]
│   ├── ★ 17.2 One threshold: fixed, percentile, Otsu  [desert scene]
│   ├──   17.3 Two thresholds: hysteresis and growing regions  [compressor station]
│   ├── ★ 17.4 Connected components: area, merging and suppression  [compressor station]
│   ├──   17.5 Morphology: open, close, fill holes, skeleton  [pipeline blowout]
│   ├──   17.6 Watershed: plumes that touch  [gas field]
│   ├──   17.7 Level sets and active contours  [compressor station]
│   ├──   17.8 A wind cone and a source as priors  [compressor station]
│   ├── ★ 17.9 From a U-Net's probabilities to masks  [desert scene]
│   ├──   17.10 One mask for each plume: instance segmentation  ⚒  [gas field]
│   ├──   17.11 Score masks: overlap, matching and size  [city scene]
│   ├──   17.12 Markov random fields: graph cut and Gibbs sampling  ⚒  [compressor station]
│   ├── ★ 17.13 Ensembles: a probability for each pixel  [desert scene]
│   └──   17.14 A latent Gaussian field and its excursion set  ⚒  [compressor station]
└── 18 Plume vetting
    ├── ★ 18.1 What fools a filter: carbonates, roofs, water, shadows, flares  [city scene]
    ├── ★ 18.2 From a candidate to seeds and a background pool  [coal-mine vent]
    ├── ★ 18.3 The absorption-shape test: pairs, a ratio and its misfit  [coal-mine vent]
    ├── ★ 18.4 The scene null: copies of the shape, and an honest p-value  [coal-mine vent]
    ├──   18.5 Is it shaped like a plume? Length, width and skeleton  [gas field]
    ├──   18.6 Does it follow the wind? A cone and an origin  [compressor station]
    ├──   18.7 The connected-area score  ⚒  [desert scene]
    ├──   18.8 A false-plume classifier: features and a random forest  [city scene]
    ├──   18.9 The decision: a cut, a p-value or a likelihood ratio  ⚒  [coal-mine vent]
    └── ★ 18.10 Vet a whole scene with one operator  [desert scene]

VI · How much? (14)
├── 19 Mass balance
│   ├── ★ 19.1 What the mask costs: thresholds and lost mass  [compressor station]
│   ├── ★ 19.2 Integrated mass enhancement (IME)  [compressor station]
│   ├── ★ 19.3 Cross-sectional flux  [compressor station]
│   ├── ★ 19.4 Effective wind, and the full error budget  [compressor station]
│   └──   19.5 Plumes cut by the image, in pieces, overlapping  ⚒  [pipeline blowout]
├── 20 Fit the image
│   ├── ★ 20.1 A plume or puff that predicts the picture  [compressor station]
│   ├── ★ 20.2 Rate and wind trade off: what can't be told apart  [compressor station]
│   ├──   20.3 Sample it: rate, source, wind and error model  [pipeline blowout]
│   ├──   20.4 Two leaks in one plume  [gas field]
│   └──   20.5 Amortised: a posterior in milliseconds  ⚒  [compressor station]
└── 21 From radiance to rate, in one model
    ├── ★ 21.1 The plume inside the light model  [desert scene]
    ├──   21.2 A leak that changes: 4D-Var on the grid model  [gas well]
    ├──   21.3 Two satellites, one rate  [compressor station]
    └──   21.4 No gradient? Ensemble inversion  ⚒  [compressor station]

VII · What is on the ground? (10)
├── 22 Find the infrastructure
│   ├── ★ 22.1 Wells, tanks, flares, mines, landfills, farms from above  [gas field]
│   ├── ★ 22.2 Labels from open maps: shifted, missing, out of date  [gas field]
│   ├── ★ 22.3 What is in this tile? A classifier  [gas field]
│   ├── ★ 22.4 Where exactly? Centres and boxes  ⚒  [gas field]
│   ├──   22.5 Outlines: segment the pad, count the tanks  [gas field]
│   ├──   22.6 Beyond colour: radar, heat and night lights  [flare]
│   └──   22.7 A new country: transfer, and an honest split by region  [gas field]
└── 23 From detections to a map
    ├── ★ 23.1 One site seen many times: merge, match, deduplicate  [gas field]
    ├── ★ 23.2 How complete is it? Missed sites, calibrated scores  [gas field]
    └──   23.3 New since last year: changes on the ground  [gas field]

VIII · Who did it? (7)
└── 24 Attribution
    ├── ★ 24.1 Run the air backwards: footprints  [gas field]
    ├── ★ 24.2 Which site? Linear inversion, or none of them  [gas field]
    ├── ★ 24.3 The site map as a prior: footprint × infrastructure  [gas field]
    ├──   24.4 A plume with no site: send the detector back  [gas field]
    ├──   24.5 Rates can't be negative: log-normal inversion  [gas field]
    ├──   24.6 The wrong wind: an ensemble of footprints  [gas field]
    └──   24.7 A footprint emulator  [gas field]

IX · What can we see? (4)
└── 25 Probability of detection
    ├── ★ 25.1 Detection curves: logistic, log-logistic, probit  [controlled release]
    ├── ★ 25.2 Wind, surface, Sun and clouds as covariates  [controlled release]
    ├──   25.3 Fit it from releases and implanted plumes  [controlled release]
    └──   25.4 Several satellites: seen by at least one  [compressor station]

X · How often? (18)
├── 26 Persistency
│   ├── ★ 26.1 Seen k times out of n: the detection fraction  [gas well]
│   ├── ★ 26.2 Clear looks, misses and false alarms  [gas well]
│   ├── ★ 26.3 From a fraction to a rate: binomial to Poisson  [gas well]
│   ├── ★ 26.4 Wait time, occurrence, survival and hazard  [gas well]
│   └──   26.5 False alarms that come back: a rate for each site  ⚒  [gas field]
├── 27 Advanced persistency
│   ├── ★ 27.1 Day and season: satellites that pass at one hour  [landfill]
│   ├── ★ 27.2 Leaks with memory: Weibull renewal  [gas well]
│   ├──   27.3 On and off: episodes that last hours to days  [gas well]
│   ├──   27.4 Leaks that trigger leaks: Hawkes  [gas field]
│   ├──   27.5 A rate that drifts: log-Gaussian Cox  ⚒  [coal-mine vent]
│   ├──   27.6 The emission between overpasses: an OU process  ⚒  [compressor station]
│   ├── ★ 27.7 Found because it leaked: discovery bias  [gas well]
│   └──   27.8 Many sites: share what you know, keep them apart  [gas field]
└── 28 Populations
    ├── ★ 28.1 When, how big, seen or not: the thinned process  [gas field]
    ├── ★ 28.2 Heavy tails: a few leaks make most of the gas  [gas field]
    ├── ★ 28.3 The missing-mass paradox  [gas field]
    ├──   28.4 The next blowout: extremes  [gas field]
    └──   28.5 Can you trust it? Simulation-based calibration  [gas field]

XI · From one leak to a basin (11)
├── 29 The total
│   ├── ★ 29.1 Seen, missed and diffuse: one account  [Permian basin]
│   ├── ★ 29.2 Annual totals from snapshots  [Permian basin]
│   ├──   29.3 Wide pixels: a basin from TROPOMI  [Permian basin]
│   └──   29.4 Bottom-up and top-down don't agree  [Permian basin]
└── 30 Across the scales
    ├── ★ 30.1 One emission field, three kinds of satellite  [Permian basin]
    ├── ★ 30.2 Going up: add leaks into wide pixels, lose no mass  [Permian basin]
    ├── ★ 30.3 Going down: share a wide pixel among its sites  [Permian basin]
    ├── ★ 30.4 All at once: one joint estimate, no double counting  [Permian basin]
    ├──   30.5 A plume inside a grid cell: nested transport  ⚒  [Permian basin]
    ├──   30.6 A snapshot, a day, a year: the same link in time  [gas well]
    └── ★ 30.7 From surveyed basins to the world, site by site  [world]

XII · The whole globe (21)
├── 31 The planet as a few boxes
│   ├── ★ 31.1 One box: sources, sinks and a nine-year lifetime  [world]
│   ├── ★ 31.2 Two boxes: north, south, and the OH between them  [world]
│   ├── ★ 31.3 Isotopes: microbes, fossil gas or fire?  [world]
│   ├── ★ 31.4 More leaks or less OH? Why the growth is ambiguous  [world]
│   └──   31.5 What a cut buys: forcing, GWP and the delay  [world]
├── 32 Methane around the planet
│   ├── ★ 32.1 Carry a gas on a sphere: poles, mass, real winds  ⚒  [world]
│   ├──   32.2 Up and over: mixing, convection, stratosphere  ⚒  [world]
│   ├── ★ 32.3 Burn it: OH, soils and the seasons  ⚒  [world]
│   ├──   32.4 Emission maps: farms, fossil, waste, wetlands, fire  [world]
│   └──   32.5 What the model should see: stations, satellite columns  [world]
├── 33 Invert the planet
│   ├── ★ 33.1 Regions and responses: the analytical inversion  [world]
│   ├── ★ 33.2 Global 4D-Var: a flux for every cell  ⚒  [world]
│   ├── ★ 33.3 The ensemble way: a localised filter (LETKF)  [world]
│   ├──   33.4 Sources and OH together: what data can't separate  [world]
│   ├──   33.5 Bright deserts, stripes: bias that looks like gas  [world]
│   └──   33.6 Wetlands: water, heat, and a season that peaks late  [wetland]
└── 34 The planet's plumes
    ├── ★ 34.1 Scan the world: find every plume in TROPOMI  [world]
    ├── ★ 34.2 Real plume or artefact? The second model  [world]
    ├──   34.3 Faint but steady: stack the days, turn with the wind  [world]
    ├──   34.4 Wide eyes call sharp eyes: tip and cue  [world]
    └── ★ 34.5 Global statistics: giants, small leaks, diffuse gas  [world]

XIII · Put it to work (5)
└── 35 Capstones
    ├──   35.1 One scene, from photons to kilograms an hour  [compressor station]
    ├──   35.2 One facility, one year, four satellites  [gas well]
    ├──   35.3 One basin, 40 km wide, with its total  [Permian basin]
    ├──   35.4 One planet, one year, and its budget by region  ⚒  [world]
    └──   35.5 Leaks with a meter on them: blind test  ⚒  [controlled release]
```
