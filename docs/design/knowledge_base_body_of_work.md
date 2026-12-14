---
label: design-knowledge-base-body-of-work
status: draft
version: 0.1
---

# Knowledge base: parsing a body of work

J. Emmanuel Johnson · 14 Dec 2026 · the author's own papers and thesis read against geoknowledge at a972803; what parses is entered in the pull requests that follow this page

This page goes through the papers, preprints and thesis of one author, J. Emmanuel Johnson, and says for each what the knowledge base can take in as entries and what it cannot yet say.
It is the same exercise as [the oceanography review](#design-knowledge-base-paper-dl-oceanography), done over about twenty-eight works instead of one.
The list was rebuilt from arXiv, the NeurIPS proceedings, Copernicus, the author's own site and co-authors' listings, because the Google Scholar profile could not be fetched; several items were read from their abstracts only, and the table says which.

## Verdict

About two thirds of the works read as sentences with no new parts of speech; the rest fall into four places the framework does not cover.

- **Parses.** Point and field estimation (sea surface height mapping, temperature retrieval, carbon profiles, extremes), detection (methane plumes) and distributional questions (a Gaussian process's predictive variance with noisy inputs, entropy and mutual information by Gaussianization). Roughly sixteen sentences, twenty strategies, ten principles and twelve properties.
- **Does not parse yet.** A trained model treated as a thing that is differentiated, compared or deployed (G2, G8 of the oceanography page); benchmark and pipeline design (G1, G6, G7, G10); information quantities of whole datasets, where which dims are samples changes the answer (G5); and counterfactual simulation for attribution (a new gap, N3).
- **Already in.** East et al. (2026), Sauzède et al. (2020), Laparra et al. (2020), Collazo et al. (2026) and Alvera-Azcárate et al. (2026) were parsed before this page.

G2 recurs most: at least eight works need a trained model as a noun, so it is the framework change to design first.

## Inventory

Role: L lead, C co-author. Access: what could be read (full text, part, abstract only, title only).

### Thesis

| Year | Work | Where | Role | Access |
| --- | --- | --- | --- | --- |
| 2021 | Estimating information in Earth system data with machine learning | PhD thesis, Universitat de València, [RODERIC handle 10550/79861](https://roderic.uv.es/bitstream/10550/79861/1/Final.pdf) | L | abstract and contents fragments |

Three objectives organise it: the sensitivity of kernel methods through their derivatives, uncertain inputs for Gaussian processes, and Gaussianization for density estimation and information measures; its fourth chapter is "Gaussianizing the Earth".
The full PDF could not be read here, so the chapter list beyond those fragments is inferred.

### Information theory and Gaussianization

| Year | Work | Where | Role | Access | Status |
| --- | --- | --- | --- | --- | --- |
| 2020, 2025 | Information theory measures via multidimensional Gaussianization | [arXiv 2010.03807](https://arxiv.org/abs/2010.03807); IEEE TPAMI 47 (2025) | C | abstract | parsed |
| 2021 | Gaussianizing the Earth: multidimensional information measures for Earth data analysis | [arXiv 2010.06476](https://arxiv.org/abs/2010.06476); IEEE Geoscience and Remote Sensing Magazine | L | abstract | new |
| 2020 | Information theory in density destructors | [arXiv 2012.01012](https://arxiv.org/abs/2012.01012) | L | abstract | new |
| 2022 | Orthonormal convolutions for the rotation-based iterative Gaussianization | arXiv 2206.03860 | C | abstract | new |
| 2021 | Spatio-temporal Gaussianization flows for extreme event detection | EGU21-15729 | C | abstract | new |

### Gaussian processes, kernel methods, input uncertainty

| Year | Work | Where | Role | Access | Status |
| --- | --- | --- | --- | --- | --- |
| 2020 | Accounting for input noise in Gaussian process parameter retrieval | IEEE GRSL 17(3) 391–395; [arXiv 2005.09907](https://arxiv.org/abs/2005.09907) | L | part | new |
| 2020 | Disentangling derivatives, uncertainty and error in Gaussian process models | [arXiv 2012.04947](https://arxiv.org/abs/2012.04947) | L | abstract | new, overlaps the letter |
| 2020 | Kernel methods and their derivatives: concept and perspectives for the Earth system sciences | PLOS ONE 15(10) e0235885; [arXiv 2007.14706](https://arxiv.org/abs/2007.14706) | L | abstract | new, mostly G2 and G8 |
| 2021 | Learning relevant features of optical water types | IEEE GRSL | C | abstract | new |
| 2022 | The kernelized Taylor diagram | arXiv 2205.08864 | C | abstract | new, N1 |

### Ocean mapping, benchmarks, neural fields, assimilation

| Year | Work | Where | Role | Access | Status |
| --- | --- | --- | --- | --- | --- |
| 2022 | Neural fields for fast and scalable interpolation of geophysical ocean variables | NeurIPS ML4PS workshop; [arXiv 2211.10444](https://arxiv.org/abs/2211.10444) | L | full | new |
| 2023 | OceanBench: the sea surface height edition | NeurIPS Datasets and Benchmarks; [arXiv 2309.15599](https://arxiv.org/abs/2309.15599) | L | part | new, half N4 |
| 2024 | SPDE priors for uncertainty quantification of end-to-end neural data assimilation | [arXiv 2402.01855](https://arxiv.org/abs/2402.01855) v1 | C (v1 only) | abstract | new |
| 2025 | OceanBench: a benchmark for data-driven global ocean forecasting systems | NeurIPS Datasets and Benchmarks, [doi 10.52202/085713-0303](https://doi.org/10.52202/085713-0303) | C | abstract | new, G6 |
| 2026 | Best practices in deep learning for oceanography | [EGUsphere 2026-7469](https://doi.org/10.5194/egusphere-2026-7469) | C | full | parsed |

### Biogeochemistry, extremes, methane and others

| Year | Work | Where | Role | Access | Status |
| --- | --- | --- | --- | --- | --- |
| 2020 | Estimation of oceanic particulate organic carbon with machine learning | ISPRS Annals V-2-2020 | C | full | parsed |
| 2024, 2025 | AI-driven weather forecasts enable anticipated attribution of extreme events | [arXiv 2408.16433](https://arxiv.org/abs/2408.16433); Earth's Future 13(8) | C | abstract | new, N3 |
| 2025 | A multimethod attribution analysis of Spain's 2024 extreme precipitation event | [BAMS, doi 10.1175/BAMS-D-25-0049.1](https://doi.org/10.1175/bams-d-25-0049.1) | C | abstract | new |
| 2026 | Spatial patterns of temperature and precipitation extremes across Spain | EGUsphere 2026-6347 | C | full | parsed |
| 2025, 2026 | Operational machine learning for remote spectroscopic detection of CH4 point sources | [arXiv 2511.07719](https://arxiv.org/abs/2511.07719) | C | abstract | new, N5 |
| 2026 | Annual mean methane emissions from individual oil-gas point sources worldwide | EarthArXiv | C | full | parsed |
| 2020 | RotNet: fast and scalable estimation of stellar rotation periods | [arXiv 2012.01985](https://arxiv.org/abs/2012.01985) | L | abstract | outside the applications |

Two works sometimes attributed to the author are not his: Mahecha et al. (2020) on Earth system data cubes, and the MARS-S2L methane monitoring paper.
The software (rbig, gauss_flows, uncertain_gps, ml4ssh, oceanbench, the GeoStack libraries) is where several of these methods are implemented; it is linked from the implementation entries, not parsed as literature.

## What parses, by theme

### Information theory

**Requests.** How much do soil moisture, land surface temperature and vegetation tell each other during a drought, and at what lag does it peak? How redundant are these channels? Make realistic synthetic pixels.

**Readings.** Lag mutual information: stack lagged copies as features, Gaussianize the joint vector, take the mutual information in bits between the blocks, then rank the lags. Synthesis: fit a Gaussianization, sample in the Gaussian space and invert.

**Strategies.** `rbig_total_correlation` exists; mutual information between blocks is a new mood of the same method (total correlation of the joint minus that of each block), with the precondition that the blocks share units only through the scale-free quantity. Sampling from a fitted Gaussianization is new.

**Principles.** Information is unchanged by an invertible transform; lag embedding turns dependence in time into dependence between features; `curse_of_dimensionality` exists.

### Gaussian processes with noisy inputs

**Request.** Retrieve surface temperature from IASI radiances, with error bars that reflect the instrument noise already known.

**Reading.** Screen and compress the channels (principal components), regress with a Gaussian process, then propagate the known input-noise covariance through the fitted mean's gradient to the predictive variance. Question: a distribution per pixel, required calibrated.

**Strategies.** `principal_components` exists. New: `error_propagated_gaussian_process` (the first-order term $\nabla f^\top \gmat{\Sigma}_x \nabla f$ added to the predictive variance, with $\nabla f$ the gradient of the fitted mean and $\gmat{\Sigma}_x$ the input-noise covariance), with preconditions `input_noise_covariance_known` and `locally_linear_at_noise_scale`; its rival is the plain Gaussian process variance, which ignores the input noise. Its exact training is cubic in the number of samples.

**Near miss.** Treating the inputs as noise-free gives intervals that are flat where the function is steep.

### Ocean mapping

**Request.** Turn a year of along-track altimetry over the Gulf Stream into daily gap-free maps, as good as the operational product and fast enough for much more data.

**Reading.** Coordinates to Cartesian, map with a coordinate network, score against a held-out satellite (normalised RMSE and the effective resolution from spectra).

**Strategies.** `optimal_interpolation` and `local_optimal_interpolation` exist. New: `sine_activated_neural_field` (SIREN), whose smooth derivatives make geostrophic currents and vorticity usable; `effective_resolution_from_spectra`, the wavelength at which the error spectrum reaches half the signal's. The neural field infers in seconds where local optimal interpolation took an hour on the same region, at similar normalised RMSE.

OceanBench's four challenges are each a mapping sentence of this shape; the benchmark around them is N4.

### Methane detection

**Request.** Go through every new imaging-spectrometer scene and say which really hold a plume, without drowning analysts in false alarms.

**Reading.** Matched-filter retrieval, then detection by an ensemble of segmentation networks, scored on whole granules.

**Strategies.** `matched_filter`, `learned_segmentation` exist. New: `segmentation_ensemble` (averaging members cuts false detections), with the near miss that scoring on small tiles overstates skill.

### Attribution

**Flow-conditioned attribution.** Find analogues of the event's circulation in a past and a present period, then test whether their medians differ: `matching` then `verify`, with the precondition that the analogues within a period are exchangeable. New: `analogue_median_test`.

**Forecast-based attribution** needs a counterfactual initial state (N3) and does not parse yet.

## What cannot be parsed, why, and what the framework lacks

| Idea | Works | Why it does not fit | Missing piece | Gap |
| --- | --- | --- | --- | --- |
| Sensitivity maps of trained kernel models | kernel derivatives, optical water types | the answer is about a fitted model's function, not about the world | a trained model as a noun, with a derivative of it | G2, G8 |
| Error propagation through a trained Gaussian process | the input-noise letter | the clause parses, but the variance needs the gradient of the fitted mean | the same noun exposing its gradient | G2 (parses with the gradient as a step) |
| Information in space against time; lags as features | Gaussianizing the Earth | the answer depends on which dims are samples | sample and feature roles declared on nouns | G5, extended |
| Comparing whole datasets or models by entropy or kernel distances | Taylor diagram, Gaussianization | the thing scored is a population or a model | a population noun and a comparison verb | N1 |
| Information as a training criterion | density destructors | a training objective, not a question | a loss setting | G3, G4 |
| Benchmark design: tasks, splits, registry, versioning | both OceanBench papers | it defines questions for others | the benchmark as an artifact (task, split, score suite) | G1, G6, N4 |
| Pipeline design: configuration, patching with overlap, versioning | OceanBench | engineering of clauses | a pipeline noun with lineage | G1, G7 |
| Spectral scores and effective resolution as a criterion | neural fields, OceanBench | a score in wavenumber space | a spectral or energy criterion | G10 |
| Emulators standing in for a simulator | OceanBench forecasting | a model replaces a model | an emulator as a model noun with its training domain | G2 |
| Counterfactual initial conditions | forecast-based attribution | simulate as if something had not happened | an intervention connective | N3 |
| The daily operational loop | CH4 detection | a standing process, not one question | a trigger ("whenever new data arrive") | N5 |
| Human verification in the loop | CH4 detection | the label comes from a person | provenance of labels | G1 |

## Plan

Intake cases, one request each, in this order: the input-noise letter, the neural-field mapping, Gaussianizing the Earth, the operational CH4 detection, the OceanBench challenges as mapping sentences, then the kernel derivatives and the attribution papers once G2, G8 and N3 exist.
Framework changes in this order: G2, then G6 with G10, then G5 extended to sample roles, then N3 and N5; N1 and N4 wait, each with two or three cases.

## Caveats

- The thesis PDF, and the full texts of most works after 2021, could not be read here; their numbers come from abstracts and are not entered until the full text is read.
- Authorship: the author is on version 1 of the SPDE-priors preprint only, and on the NeurIPS record of OceanBench 2025 though not its HAL record.
- The yields are design estimates, not measurements.

## Sources

- [The author's site and paper list](https://jejjohnson.netlify.app/papers) and [alphaXiv profile](https://www.alphaxiv.org/@j-emmanuel-johnson).
- The DOIs and arXiv records linked in the inventory above.
