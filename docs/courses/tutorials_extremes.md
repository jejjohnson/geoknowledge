---
title: "Extremes and events tutorials: the contents tree"
subtitle: "GeoStack · courses · a reference for planning other tutorial series"
short_title: "Extremes and events"
description: "The contents tree of the pyrox-xtreme tutorial series, Extremes and events, 103 notebooks in 24 chapters and eleven parts, kept here as a reference for planning the other GeoStack tutorial series. The full page, with what each chapter teaches, lives in pyrox."
label: "tutorials-extremes"
date: "2026-12-18"
keywords: ["extreme values", "GEV", "GPD", "return levels", "covariates", "attribution", "state-space models", "spatial extremes", "point processes", "Hawkes processes", "thinning", "persistence", "ETAS", "tutorials", "contents", "pyrox", "pyrox-xtreme"]
---

+++ {"part": "abstract"}

pyrox has a tutorial series on rare things, "Extremes and events".
It asks how big an extreme can get, with the limit laws of extreme values, and how often events happen, with point processes, and lets both move with covariates, with a state that evolves in time, and smoothly in space.
This page keeps only the tree, as context for planning a new series.
[The full page in pyrox](https://jejjohnson.github.io/pyrox/extremes-and-events) is the source: it says what each chapter is, its objectives, its symbols and key equations, what runs under the hood, where it breaks, and what each notebook will be built on.

+++

(tutorials-extremes-order)=
## How it is ordered

The series starts where [the second geotoolz series](#tutorials-geotoolz-answer) stops: that series finds heatwaves and heavy-rain days in gridded fields, and this one asks how rare they are and how their odds change.
It runs one extreme from start to finish, then learns to get maxima and exceedances out of a record and to fit the limit laws, the GEV and the GPD.
Then it lets the parameters move: with covariates such as global mean temperature or the NAO, with priors on the trend, through a state-space model or an ODE, and across many stations with spatial Gaussian processes.
The second half turns to how often: Poisson, renewal and Hawkes processes, intensities driven by a hidden state, checks of the fit, then marks, thinning and how long a source stays on, and point patterns and aftershocks in space and time.
It ends with extremes on large cubes and capstones.
The 32 notebooks with a ★ are a core path that can be read alone.

Every example runs on a named system, such as Seville, Valencia, the Alps, North Atlantic storms, Old Faithful, Central Italy in 2016 or the Permian basin.

(tutorials-extremes-tree)=
## The tree

The tree is a copy of the one on [the page in pyrox](https://jejjohnson.github.io/pyrox/extremes-and-events); when the two differ, pyrox is right.
The system that each notebook runs on is in square brackets.

```text
Extremes and events (103)   ★ core path (32)   ⚒ needs new code (7)

I · The whole path (2)
└── 1 One extreme, start to finish
    ├── ★ 1.1 Seville's hottest day: maxima, GEV, return level  [Seville]
    └── ★ 1.2 Why the mean and the normal fail in the tail  [Valencia]

II · Getting the extremes out (7)
├── 2 Block maxima
│   ├── ★ 2.1 Annual, seasonal and r-largest maxima  [Seville]
│   ├──   2.2 Maxima in space: spatial and sliding blocks  [Iberia]
│   └──   2.3 Minima: cold nights and low river flows  [Ebro]
└── 3 Thresholds and clusters
    ├── ★ 3.1 Thresholds: constant, quantile, seasonal, rolling  [Valencia]
    ├── ★ 3.2 Declustering by runs and by separation  [Valencia]
    ├──   3.3 The extremal index: how much extremes clump  [Valencia]
    └──   3.4 Quantile-regression thresholds  [Iberia]

III · The limit laws (13)
├── 4 Maxima and the GEV
│   ├── ★ 4.1 The GEV: location, scale, shape, three types  [Seville]
│   ├──   4.2 Gumbel: the light tail (ξ = 0)  [Seville]
│   ├──   4.3 Fréchet: heavy tails, missing moments (ξ > 0)  [Valencia]
│   ├──   4.4 Weibull: a tail with an end point (ξ < 0)  [Seville]
│   └── ★ 4.5 Return levels and periods, with error bars  [Seville]
├── 5 Exceedances and the GPD
│   ├── ★ 5.1 The GPD on peaks over a threshold  [Valencia]
│   ├── ★ 5.2 Picking the threshold: mean residual life  [Valencia]
│   ├──   5.3 Return levels from a rate and a tail  [Valencia]
│   └──   5.4 One model for both: the Poisson–GEV  ⚒  [Valencia]
└── 6 Fitting and checking
    ├── ★ 6.1 Maximum likelihood with JAX  [Seville]
    ├── ★ 6.2 A Bayesian GEV in NumPyro: priors on ξ  [Seville]
    ├──   6.3 QQ, PP and return-level plots  [Seville]
    └──   6.4 L-moments for short records  ⚒  [Seville]

IV · Covariates and trends (13)
├── 7 Covariates
│   ├── ★ 7.1 Global warming (GMST) as a covariate  [Iberia]
│   ├── ★ 7.2 Circulation: the NAO and winter rain  [Iberia]
│   ├──   7.3 ENSO and the AMO: far-away drivers  [Iberia]
│   ├──   7.4 Seasons as harmonics in the parameters  [Valencia]
│   └──   7.5 Which covariates? LOO, WAIC and leakage  [Iberia]
├── 8 Priors on the trend
│   ├── ★ 8.1 A linear trend in the location  [Seville]
│   ├──   8.2 P-splines  [Seville]
│   ├── ★ 8.3 A GP in time on the location  [Seville]
│   ├──   8.4 Location, scale and shape all moving  [Iberia]
│   └──   8.5 Return levels that change year by year  [Iberia]
└── 9 Attribution and records
    ├── ★ 9.1 How much more likely? The probability ratio  [Iberia]
    ├──   9.2 How much more intense? Return-level change  [Iberia]
    └──   9.3 Records: how often a record should fall  [Seville]

V · Dynamical extremes (7)
├── 10 State-space extremes
│   ├── ★ 10.1 A random walk in the GEV location  [Seville]
│   ├──   10.2 A Markov GP with a GEV likelihood  ⚒  [Seville]
│   ├──   10.3 Filtering return levels as years arrive  [Seville]
│   └──   10.4 A regional signal plus local departures  [Iberia]
└── 11 ODE-driven extremes
    ├──   11.1 A trend from a neural ODE  [Iberia]
    ├──   11.2 An energy-balance ODE drives the location  [Iberia]
    └──   11.3 One latent ODE shared by many stations  [Iberia]

VI · Extremes in space (14)
├── 12 Many stations
│   ├── ★ 12.1 One station at a time, and the noise  [Iberia]
│   └── ★ 12.2 Pooling: a hierarchical GEV  [Iberia]
├── 13 Spatial GPs on the parameters
│   ├── ★ 13.1 A GP on the location  [Iberia]
│   ├──   13.2 GPs on location, scale and shape  [Iberia]
│   ├──   13.3 Covariates in space: height, coast, land  [Alps]
│   ├──   13.4 Return-level maps with uncertainty  [Iberia]
│   ├──   13.5 Space and time: a spatial GP with a trend  [Iberia]
│   └──   13.6 Many stations: random features, sparse GPs  [Iberia]
└── 14 Extremes that happen together
    ├──   14.1 Tail dependence: χ and χ̄  ⚒  [Iberia]
    ├──   14.2 A Gaussian copula, and where it fails  [Iberia]
    ├──   14.3 Max-stable processes  ⚒  [Iberia]
    ├──   14.4 Compound events: hot and dry at once  [Iberia]
    ├──   14.5 A normalising flow for joint maxima  [Iberia]
    └──   14.6 Flows with heavy-tailed bases  [Valencia]

VII · Events in time (18)
├── 15 Poisson processes
│   ├── ★ 15.1 Homogeneous Poisson: counts and gaps  [Atlantic hurricanes]
│   ├── ★ 15.2 Inhomogeneous Poisson: a seasonal rate  [Valencia]
│   ├──   15.3 A rate with covariates: NAO and storms  [North Atlantic storms]
│   ├──   15.4 Sampling by inversion and by thinning  [Valencia]
│   └──   15.5 Renewal: gaps that are not exponential  [Old Faithful]
├── 16 Self-exciting events (Hawkes)
│   ├── ★ 16.1 Hawkes: events that trigger events  [Central Italy 2016]
│   ├──   16.2 Kernels: exponential, power law, general  [Central Italy 2016]
│   ├──   16.3 A Bayesian Hawkes and its branching ratio  [Central Italy 2016]
│   └──   16.4 A background that moves with covariates  [Valencia]
├── 17 Latent intensities
│   ├── ★ 17.1 A GP intensity in time (a Cox process)  [Valencia]
│   ├──   17.2 A Markov GP intensity: Kalman for counts  [Valencia]
│   ├──   17.3 Regimes: a Markov-modulated Poisson  [Valencia]
│   ├──   17.4 A latent ODE intensity  [Valencia]
│   └──   17.5 An intensity read from the history  ⚒  [Central Italy 2016]
└── 18 Is the model right?
    ├── ★ 18.1 Time rescaling: compensators, KS, QQ  [Central Italy 2016]
    ├──   18.2 The next event and the count to come  [Atlantic hurricanes]
    ├──   18.3 Mean residual life of a varying rate  ⚒  [Valencia]
    └──   18.4 Event-level skill: hits, misses, false alarms  [Valencia]

VIII · Marks, thinning and persistence (8)
├── 19 Marks
│   ├── ★ 19.1 Marked events: sizes that come with times  [Permian basin]
│   ├──   19.2 Marks that change with time  [Permian basin]
│   └──   19.3 A normalising flow for the marks  [Permian basin]
└── 20 Seen and unseen: thinned sources
    ├── ★ 20.1 Detection as thinning: small events vanish  [Permian basin]
    ├── ★ 20.2 An on–off source: persistence as a CT-HMM  [Permian basin]
    ├──   20.3 Revisits: overpass schedules as retention  [Permian basin]
    ├──   20.4 Many sources: a panel filter  [Permian basin]
    └──   20.5 Persistence from the history of detections  [Permian basin]

IX · Events in space and space-time (10)
├── 21 Point patterns
│   ├── ★ 21.1 Randomness: Ripley's K, L and g  [Portugal fires]
│   ├──   21.2 An intensity driven by covariates  [Portugal fires]
│   ├──   21.3 A spatial GP intensity (LGCP, pyrox-lgm)  [Portugal fires]
│   └──   21.4 Marked patterns: burned area  [Portugal fires]
└── 22 Space-time events
    ├── ★ 22.1 A rate that moves in space and time  [Portugal fires]
    ├──   22.2 Marked space-time events  [Portugal fires]
    ├── ★ 22.3 ETAS: space-time Hawkes for aftershocks  [Central Italy 2016]
    ├──   22.4 Residuals in space and time  [Central Italy 2016]
    ├──   22.5 A latent ODE intensity in space and time  [Portugal fires]
    └──   22.6 A space-time GP intensity  [Portugal fires]

X · At scale (4)
└── 23 Extremes on cubes
    ├── ★ 23.1 Maxima and thresholds on an ERA5 cube  [Iberia]
    ├──   23.2 A GEV at every cell with vmap  [Iberia]
    ├──   23.3 Return-level maps from a reanalysis  [Iberia]
    └──   23.4 Station or cell? Representativeness  [Valencia]

XI · Put it to work (7)
└── 24 Capstones
    ├──   24.1 Iberia, July 2022: how rare, how much likelier  [Iberia]
    ├──   24.2 Valencia, October 2024: the rain's return level  [Valencia]
    ├──   24.3 Mediterranean marine heatwaves under warming  [Mediterranean]
    ├──   24.4 Winter storms and the NAO  [North Atlantic storms]
    ├──   24.5 An aftershock forecast with ETAS  [Central Italy 2016]
    ├──   24.6 A methane source: on, off, and seen or not  [Permian basin]
    └──   24.7 Portugal's fire season: ignitions in space  [Portugal fires]
```
