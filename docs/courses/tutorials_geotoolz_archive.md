---
title: "Satellite-data tutorials: the contents tree"
subtitle: "GeoStack · courses · a reference for planning other tutorial series"
short_title: "Satellite data"
description: "The contents tree of the first geotoolz tutorial series, From the archive to the map, 100 notebooks in 22 chapters and ten parts, kept here as a reference for planning the other GeoStack tutorial series. The full page, with what each chapter teaches, lives in geotoolz."
label: "tutorials-geotoolz-archive"
date: "2026-12-18"
keywords: ["satellite data", "remote sensing", "GeoArray", "STAC", "COG", "radiometry", "reprojection", "cloud masks", "spectral indices", "segmentation", "composites", "patching", "tutorials", "contents", "geotoolz"]
---

+++ {"part": "abstract"}

geotoolz has a tutorial series on satellite data, "From the archive to the map".
It goes from a catalogue search to a calibrated map on a grid, levels L0 to L2, with every step on a `GeoArray`: find and fetch, counts to reflectance, onto a grid, what to trust, light to variables, many dates, scaling up, and writing the result.
This page keeps only the tree, as context for planning a new series.
[The full page in geotoolz](https://jejjohnson.github.io/geotoolz/archive-to-map) is the source: it says what each chapter is, its objectives, its symbols and key equations, what runs under the hood, where it breaks, and what each notebook will be built on.

+++

(tutorials-geotoolz-archive-order)=
## How it is ordered

The series runs the whole path once, from search to COG, and then builds the carrier: the `GeoArray`, swaths and points.
Then it goes forwards along the path: find and fetch, turn counts into a map, decide which pixels to trust, and turn light into variables such as indices, minerals and objects.
After that it combines dates, scales up to large scenes and long runs, learns on pixels, and writes the result; the capstones come last.
The series stops where the carrier changes: its last notebook hands a `GeoArray` to xarray, and [a second series](#tutorials-geotoolz-answer) on fields at L3 and above, with xrtoolz, starts from there.
The 40 notebooks with a ★ are a core path that can be read alone.

Every example runs on a named system, such as Lake Tahoe, the Caldor Fire, the Valencia flood, the Hunga Tonga eruption or Cuprite.

(tutorials-geotoolz-archive-tree)=
## The tree

The tree is a copy of the one on [the page in geotoolz](https://jejjohnson.github.io/geotoolz/archive-to-map); when the two differ, geotoolz is right.
The system that each notebook runs on is in square brackets.

```text
From the archive to the map (100)   ★ core path (40)   ⚒ needs new code (1)

I · The whole path (2)
└── 1 One scene, start to finish
    ├── ★ 1.1 Lake Tahoe: search, read, NDVI, tile, write a COG  [Lake Tahoe]
    └── ★ 1.2 The levels L0 to L2, and where this series stops  [Lake Tahoe]

II · A scene is an array on a grid (6)
├── 2 The carrier
│   ├── ★ 2.1 GeoArray: values, transform, CRS and band names  [Lake Tahoe]
│   ├── ★ 2.2 Pixel and world: windows, bounds, sel and isel  [Lake Tahoe]
│   ├──   2.3 Static or traced: a GeoArray under jit and vmap  [toy sensor]
│   └──   2.4 Crossings: NumPy, JAX and georeader  [toy sensor]
└── 3 Not every scene is a grid
    ├── ★ 3.1 Swaths: EMIT pixels in sensor geometry  [Cuprite]
    └──   3.2 Points: sample a scene at stations  [Valencia flood]

III · Find and fetch (15)
├── 4 Catalogues
│   ├── ★ 4.1 STAC search: collections, items and assets  [Lake Tahoe]
│   ├── ★ 4.2 GeoSlice: place, time, resolution and CRS  [Lake Tahoe]
│   ├──   4.3 Set algebra: union, intersection, coverage  [Caldor Fire]
│   ├──   4.4 Large archives: Parquet rows, H3 cells, schemas  [Caldor Fire]
│   └──   4.5 Provenance: where every pixel came from  [Lake Tahoe]
├── 5 Bytes from the cloud
│   ├── ★ 5.1 Cloud-optimised GeoTIFF: one window by byte range  [Lake Tahoe]
│   ├──   5.2 fsspec, credentials and one client pool  [Lake Tahoe]
│   ├──   5.3 HDF5 at a distance: chunks and caches  [GOES storm]
│   ├──   5.4 Staging, caches and moving files  [Lake Tahoe]
│   └──   5.5 Earth Engine as one more source  [Caldor Fire]
└── 6 Product readers
    ├── ★ 6.1 The reader contract: a product is a raster source  [toy sensor]
    ├── ★ 6.2 Sentinel-2 and Landsat on one grid  [Caldor Fire]
    ├──   6.3 EMIT: an imaging spectrometer, 285 bands  [Cuprite]
    ├──   6.4 GOES and Himawari: a full disc every ten minutes  [GOES storm]
    └──   6.5 Sentinel-1: radar amplitude in ground range (GRD)  [Valencia flood]

IV · From counts to a map (L0 to L1) (17)
├── 7 Radiometry
│   ├── ★ 7.1 Counts to radiance to reflectance  [Lake Tahoe]
│   ├── ★ 7.2 The Sun: zenith angle and Earth–Sun distance  [Lake Tahoe]
│   ├──   7.3 Thermal bands: brightness temperature  [GOES storm]
│   ├──   7.4 Response functions: one spectrum, many sensors  [Cuprite]
│   └──   7.5 Dark objects: the simplest atmospheric correction  [Lake Tahoe]
├── 8 Onto a grid
│   ├── ★ 8.1 CRS and reprojection: nearest, bilinear, cubic  [Lake Tahoe]
│   ├── ★ 8.2 Resampling: aliasing, averaging, conservative  [Caldor Fire]
│   ├──   8.3 Mosaics: seams, overlaps and priorities  [Caldor Fire]
│   ├──   8.4 Crop, pad, tile and rasterise polygons  [Lake Tahoe]
│   └──   8.5 Vectorise: from a mask to polygons  [Valencia flood]
├── 9 Sensor geometry
│   ├──   9.1 The antimeridian: scenes that cross 180°  [Hunga Tonga]
│   ├──   9.2 Bowtie: the overlapping scans of MODIS and VIIRS  [toy sensor]
│   ├──   9.3 Parallax: clouds seen from geostationary orbit  [Hunga Tonga]
│   └── ★ 9.4 SAR terrain correction: from radar geometry to a map  [Valencia flood]
└── 10 Line them up
    ├── ★ 10.1 Co-registration by phase correlation  [Caldor Fire]
    ├──   10.2 Optical flow: TV-L1 and iterative Lucas–Kanade  [Caldor Fire]
    └──   10.3 Stacks on one grid: matched dates and sensors  [Caldor Fire]

V · What to trust (12)
├── 11 Flags and clouds
│   ├── ★ 11.1 Bit fields: Landsat QA_PIXEL and MODIS state  [Caldor Fire]
│   ├── ★ 11.2 Scene classes: the Sentinel-2 SCL  [Lake Tahoe]
│   ├──   11.3 Cloud shadow, snow, water and saturation  [Lake Tahoe]
│   ├──   11.4 Learned cloud masks: s2cloudless, CloudSEN12  ⚒  [Lake Tahoe]
│   ├──   11.5 Land, ocean, country, altitude and slope masks  [Valencia flood]
│   └── ★ 11.6 Mask algebra: polarity, combine, open and close  [Lake Tahoe]
└── 12 Restore
    ├── ★ 12.1 Denoise: Gaussian, median, bilateral, NL-means  [Lake Tahoe]
    ├──   12.2 Noise across many bands: PCA and MNF  [Cuprite]
    ├──   12.3 Stripes: column destriping, moment matching  [Cuprite]
    ├── ★ 12.4 Speckle: Lee, refined Lee and Frost  [Valencia flood]
    ├──   12.5 Outliers: flag and replace  [Cuprite]
    └── ★ 12.6 Fill gaps: nearest, IDW, Laplacian, biharmonic  [Lake Tahoe]

VI · From light to variables (L1 to L2) (17)
├── 13 Spectral indices
│   ├── ★ 13.1 Normalised differences: NDVI, NDWI, MNDWI  [Lake Tahoe]
│   ├──   13.2 Soil and haze: SAVI, EVI, ARVI and kNDVI  [Caldor Fire]
│   ├── ★ 13.3 Burn severity: NBR and dNBR  [Caldor Fire]
│   ├──   13.4 Snow, cities, bare soil: NDSI, NDBI, BSI  [Lake Tahoe]
│   └──   13.5 Band math: write your own index  [Lake Tahoe]
├── 14 Spectra
│   ├──   14.1 Continuum removal: the depth of an absorption  [Cuprite]
│   ├──   14.2 Minerals: clay and iron oxide  [Cuprite]
│   ├──   14.3 Binning and smoothing hundreds of bands  [Cuprite]
│   └──   14.4 From a spectrometer to a multispectral sensor  [Cuprite]
└── 15 Shapes in the image
    ├── ★ 15.1 Edges: Canny, Harris and the structure tensor  [Lake Tahoe]
    ├──   15.2 Blobs and peaks: LoG, DoG, DoH  [Hunga Tonga]
    ├──   15.3 Lines and circles: the Hough transform  [Valencia flood]
    ├──   15.4 Texture: HOG and multiscale features  [Lake Tahoe]
    ├── ★ 15.5 Superpixels: SLIC, Felzenszwalb, Quickshift  [Caldor Fire]
    ├──   15.6 Regions: watershed, Chan–Vese, random walker  [Valencia flood]
    ├── ★ 15.7 Objects: labels, region properties, skeletons  [Valencia flood]
    └──   15.8 Score objects: mask IoU, matching, F1 and AP  [Valencia flood]

VII · Many dates (7)
├── 16 Composites
│   ├── ★ 16.1 Median and mean composites  [Lake Tahoe]
│   ├──   16.2 Max-NDVI and least-cloud composites  [Caldor Fire]
│   ├── ★ 16.3 Best available pixel: cloud, date, angle  [Caldor Fire]
│   └──   16.4 Blending matched scenes  [Caldor Fire]
└── 17 Change
    ├── ★ 17.1 One pixel through time: a stack and its gaps  [Caldor Fire]
    ├── ★ 17.2 Before and after: differences and ratios  [Caldor Fire]
    └──   17.3 Recovery: a burn scar over three years  [Caldor Fire]

VIII · Scale it up (16)
├── 18 Split, apply, combine
│   ├── ★ 18.1 Patches: geometry, sampler, window, aggregation  [Lake Tahoe]
│   ├── ★ 18.2 Overlap-add: Hann windows and invisible seams  [Lake Tahoe]
│   ├── ★ 18.3 Reach: when the patched result differs  [Lake Tahoe]
│   ├──   18.4 Global statistics, one patch at a time  [Lake Tahoe]
│   └──   18.5 Several sources at one anchor  [Caldor Fire]
├── 19 Long runs
│   ├──   19.1 Journal and resume  [Lake Tahoe]
│   ├──   19.2 Errors: skip, retry or stop  [Lake Tahoe]
│   ├──   19.3 Patch caches and asynchronous reads  [Lake Tahoe]
│   └──   19.4 Mixed CRS: one region, several UTM zones  [Caldor Fire]
└── 20 Learning on pixels
    ├── ★ 20.1 Per-pixel models: PCA, k-means, GMM  [Lake Tahoe]
    ├──   20.2 Odd pixels: isolation forest, one-class SVM, LOF  [Cuprite]
    ├──   20.3 Imputation: KNN and iterative imputers  [Lake Tahoe]
    ├── ★ 20.4 Normalisation that is fitted once  [Lake Tahoe]
    ├──   20.5 Augmentation: flips, haze, simulated clouds  [Lake Tahoe]
    ├── ★ 20.6 Patches for training, split by place  [Lake Tahoe]
    └──   20.7 A trained model as an operator  [Lake Tahoe]

IX · Write it and hand it on (4)
└── 21 Write it
    ├── ★ 21.1 A COG: tiling, overviews and compression  [Lake Tahoe]
    ├── ★ 21.2 A pipeline's hash: same settings, same result  [Lake Tahoe]
    ├──   21.3 Show it: colour maps, false colour, hillshade  [Caldor Fire]
    └── ★ 21.4 Hand over: from a GeoArray to an xarray field  [Lake Tahoe]

X · Put it to work (4)
└── 22 Capstones
    ├──   22.1 Caldor Fire: burn, severity and recovery  [Caldor Fire]
    ├──   22.2 Valencia flood: radar and optical together  [Valencia flood]
    ├──   22.3 Hunga Tonga from geostationary orbit  [Hunga Tonga]
    └──   22.4 Cuprite: minerals from an imaging spectrometer  [Cuprite]
```
