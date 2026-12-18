---
title: "Field tutorials: the contents tree"
subtitle: "GeoStack · courses · a reference for planning other tutorial series"
short_title: "Fields"
description: "The contents tree of the second geotoolz tutorial series, From the map to the answer, 87 notebooks in 25 chapters and thirteen parts, kept here as a reference for planning the other GeoStack tutorial series. The full page, with what each chapter teaches, lives in geotoolz."
label: "tutorials-geotoolz-answer"
date: "2026-12-18"
keywords: ["gridded fields", "xarray", "xrtoolz", "regridding", "climatology", "anomalies", "geostrophy", "atmosphere", "sea ice", "spectra", "EOFs", "matchups", "scores", "Zarr", "tutorials", "contents", "geotoolz"]
---

+++ {"part": "abstract"}

geotoolz has a second tutorial series, on gridded fields, "From the map to the answer".
It goes from L3 fields to answers on the xarray carrier, with xrtoolz: archives by name, conventions and regions, onto one grid, time, calculus and the ocean, the atmosphere, land and ice, scales and modes, cubes in pieces, scores, and storage.
This page keeps only the tree, as context for planning a new series.
[The full page in geotoolz](https://jejjohnson.github.io/geotoolz/map-to-answer) is the source: it says what each chapter is, its objectives, its symbols and key equations, what runs under the hood, where it breaks, and what each notebook will be built on.

+++

(tutorials-geotoolz-answer-order)=
## How it is ordered

The series starts where [the first geotoolz series](#tutorials-geotoolz-archive) stops, where the carrier changes from a `GeoArray` to xarray, and its notebook 1.2 is the first series' 21.4.
It runs the whole path once, from sea level to a score, then learns where fields come from and how to make them agree: archives, conventions, regions and one grid.
Then it works on the fields: time and anomalies, derivatives on a sphere and the ocean, the atmosphere, and land and ice.
After that it splits fields by scale and pattern, scales up on large cubes, checks the answers against observations, and stores them; the capstones come last.
The 30 notebooks with a ★ are a core path that can be read alone.

Every example runs on a named system, such as the Gulf Stream, the Mediterranean, the Valencia flood, Iberia, the Alps, the Arctic or Greenland.

(tutorials-geotoolz-answer-tree)=
## The tree

The tree is a copy of the one on [the page in geotoolz](https://jejjohnson.github.io/geotoolz/map-to-answer); when the two differ, geotoolz is right.
The system that each notebook runs on is in square brackets.

```text
From the map to the answer (87)   ★ core path (30)   ⚒ needs new code (3)

I · The whole path (2)
└── 1 One field, start to finish
    ├── ★ 1.1 Gulf Stream: sea level, currents, eddies, a score  [Gulf Stream]
    └── ★ 1.2 The carrier changes: from GeoArray to Dataset  [Lake Tahoe]

II · Where fields come from (7)
├── 2 Archives by name
│   ├── ★ 2.1 ERA5 and CMEMS: a request is a region and a time  [Gulf Stream]
│   ├──   2.2 Rain gauges: station networks as points  [Valencia]
│   ├──   2.3 Satellite L2 as a field: TROPOMI methane  [Permian basin]
│   └──   2.4 Model output (WRF) as a cube  [WRF valley run]
└── 3 Not every field is a grid
    ├── ★ 3.1 Points and profiles: stations and casts  [Mediterranean]
    ├── ★ 3.2 Tracks: along-track altimetry  [Gulf Stream]
    └──   3.3 Cubes: time, depth and variables in one Dataset  [Gulf Stream]

III · Conventions and regions (4)
├── 4 Conventions
│   ├── ★ 4.1 CF conventions: names, units and time  [Gulf Stream]
│   └──   4.2 Bad coordinates: longitude, latitude, time  [Mediterranean]
└── 5 Regions and masks
    ├── ★ 5.1 Regions: boxes, polygons and named seas  [Mediterranean]
    └──   5.2 Land, ocean and country masks on a cube  [Mediterranean]

IV · Onto one grid (L2 to L3) (10)
├── 6 Regrid
│   ├── ★ 6.1 Conservative regridding: area and flux  [Valencia]
│   ├──   6.2 Coarsen and refine  [Gulf Stream]
│   └──   6.3 Vertical: pressure, sigma, isopycnal levels  [Gulf Stream]
├── 7 From points and tracks to a grid
│   ├── ★ 7.1 Binning, IDW and kernel density on a grid  [Gulf Stream]
│   ├──   7.2 Scattered data: griddata and RBF  [Valencia]
│   └──   7.3 Back to points: sample a field along a track  [Gulf Stream]
└── 8 Gaps and smoothing
    ├── ★ 8.1 Fill a field: climatology, Laplacian, biharmonic  [Mediterranean]
    ├──   8.2 Fill in time, fill in space  [Mediterranean]
    ├── ★ 8.3 Smoothing with holes: a masked Gaussian  [Mediterranean]
    └──   8.4 Low-pass and moving-average filters  [Gulf Stream]

V · Time (4)
└── 9 Climatology and anomalies
    ├── ★ 9.1 A climatology: mean, seasons, smoothed  [Mediterranean]
    ├── ★ 9.2 Anomalies: remove the cycle, add it back  [Mediterranean]
    ├──   9.3 Resample time: daily to monthly, and back  [Valencia]
    └──   9.4 Time as a feature: cyclical encodings  [Mediterranean]

VI · Calculus and the ocean (8)
├── 10 Calculus on a sphere
│   ├── ★ 10.1 Gradients with masks and metric terms  [Gulf Stream]
│   └──   10.2 Divergence, curl and Laplacian  [Gulf Stream]
├── 11 The ocean
│   ├── ★ 11.1 Geostrophy: currents from sea level  [Gulf Stream]
│   ├── ★ 11.2 Vorticity, strain, Okubo–Weiss: finding eddies  [Gulf Stream]
│   ├──   11.3 Kinetic energy and eddy kinetic energy  [Gulf Stream]
│   └──   11.4 Stratification: N² and the mixed layer  [Gulf Stream]
└── 12 Budgets
    ├──   12.1 A control volume and the flux through its walls  [Gulf Stream]
    └──   12.2 Heat, salt and volume residuals  [Gulf Stream]

VII · The atmosphere (10)
├── 13 State and columns
│   ├── ★ 13.1 Wind speed and direction from components  [Valencia]
│   ├── ★ 13.2 Pressure levels to heights: the hypsometric equation  [Iberia]
│   ├──   13.3 Potential and virtual temperature: is it stable?  [Iberia]
│   ├──   13.4 Boundary-layer height: bulk Richardson  [Iberia]
│   ├── ★ 13.5 Column integrals: precipitable water and XCH₄  [Permian basin]
│   └──   13.6 WRF output: destagger, height above ground, winds  [WRF valley run]
└── 14 Weather from fields
    ├──   14.1 Atmospheric rivers: integrated vapour transport  [California coast]
    ├──   14.2 Rain: accumulations, intensity and wet days  [Valencia]
    ├── ★ 14.3 Heatwaves: seasonal percentile thresholds and spells  [Iberia]
    └──   14.4 Downscaling ERA5 into a valley with terrain  [Alps]

VIII · Land and ice (9)
├── 15 Land
│   ├── ★ 15.1 ERA5-Land: soil moisture, snow depth, skin temperature  [Iberia]
│   ├──   15.2 Land stations: the surface in-situ network  [Alps]
│   ├──   15.3 Vegetation through time: an NDVI climatology on a cube  [Iberia]
│   ├──   15.4 Snow cover: from NDSI scenes to a monthly fraction  [Alps]
│   └──   15.5 Drought: SPI and SPEI from rain and evaporation  ⚒  [Iberia]
└── 16 Ice
    ├──   16.1 Sea-ice concentration from OSTIA, onto a polar grid  [Arctic]
    ├──   16.2 Sea-ice extent and area: thresholds and cell areas  [Arctic]
    ├──   16.3 Sea-ice drift: optical flow between two days  [Arctic]
    └──   16.4 Ice-sheet elevation change from altimetry tracks  ⚒  [Greenland]

IX · Scales and modes (8)
├── 17 Spectra
│   ├── ★ 17.1 Power spectra: windows, detrending, slopes  [Gulf Stream]
│   ├──   17.2 Isotropic spectra of a 2-D field  [Gulf Stream]
│   ├──   17.3 Rotary spectra and coherence  [Gulf Stream]
│   └──   17.4 Spectral fluxes of energy and enstrophy  [Gulf Stream]
└── 18 Wavelets and modes
    ├── ★ 18.1 Wavelets: scalogram, cone of influence  [Mediterranean]
    ├──   18.2 Band-pass by wavelength  [Gulf Stream]
    ├── ★ 18.3 EOFs: the modes of a field  [Tropical Pacific]
    └──   18.4 ICA and NMF  [Tropical Pacific]

X · Scale it up on cubes (7)
├── 19 Cubes in pieces
│   ├── ★ 19.1 Patches of a cube: any dims, any carrier  [Gulf Stream]
│   ├──   19.2 Temporal patches and stencils  [Mediterranean]
│   ├──   19.3 Chunked cubes with Dask  [Mediterranean]
│   └──   19.4 Raster operators lifted onto a cube  [Iberia]
└── 20 Models on a cube
    ├── ★ 20.1 An estimator on a cube: fit once, apply anywhere  [Gulf Stream]
    ├──   20.2 A JAX or sklearn model as an operator  [Gulf Stream]
    └──   20.3 Fourier features of space and time  [Mediterranean]

XI · Is it right? (10)
├── 21 Matchups
│   ├── ★ 21.1 Satellite against station, in space and time  [Valencia]
│   ├──   21.2 Model states against observations  [Gulf Stream]
│   └──   21.3 Exact grid alignment  [Gulf Stream]
├── 22 Scores
│   ├── ★ 22.1 Bias, RMSE and correlation by region  [Gulf Stream]
│   ├── ★ 22.2 Effective resolution: the PSD score  [Gulf Stream]
│   ├──   22.3 Probabilistic: CRPS, rank histogram, reliability  [Gulf Stream]
│   ├──   22.4 Structure: SSIM and gradient differences  [Gulf Stream]
│   └──   22.5 Is one better? The Diebold–Mariano test  [Gulf Stream]
└── 23 Panels
    ├──   23.1 Maps, Hovmöller diagrams and time series  [Gulf Stream]
    └──   23.2 Skill by lead time and by scale  [Gulf Stream]

XII · Store it (3)
└── 24 Write it
    ├── ★ 24.1 Zarr: chunks for reading by time or by space  [Mediterranean]
    ├──   24.2 Icechunk: versions and transactions  ⚒  [Mediterranean]
    └──   24.3 NetCDF that others can read  [Mediterranean]

XIII · Put it to work (5)
└── 25 Capstones
    ├──   25.1 Gulf Stream eddies from altimetry  [Gulf Stream]
    ├──   25.2 A marine heatwave in the Mediterranean  [Mediterranean]
    ├──   25.3 The Arctic sea-ice minimum, year by year  [Arctic]
    ├──   25.4 Valencia: ERA5 rain against the gauges  [Valencia]
    └──   25.5 Methane over a basin from TROPOMI  [Permian basin]
```
