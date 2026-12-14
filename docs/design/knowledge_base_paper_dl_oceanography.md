---
title: "Deep learning for oceanography"
subtitle: "Knowledge base · paper read · 13 December 2026"
short_title: "DL for oceanography"
label: "design-knowledge-base-paper-dl-oceanography"
description: "What the review of deep-learning best practices for oceanography becomes as entries, and ten ideas the knowledge base cannot yet say."
date: "2026-12-13"
---

The review [@alveraazcarate2026bestpractices] was read against geoknowledge at `a972803`; what parses was entered in the pull requests that followed this page.


## Verdict

Most of the paper parses, and what does not points at one missing idea: the knowledge base knows what a value is but not where it came from. Read section by section against geoknowledge at a972803:

- **Parses into `kb/`.** About 58 new strategies (34 for data, training and gap handling, 24 for scores and diagnostics), 11 principles, 9 properties, 4 requirements and 9 sentences, over about 55 entries it reuses or extends. Its Table 2 (deterministic, distributional or generative) is the knowledge base's own selection by mood, and its double penalty is the principle that makes the choice.
- **Belongs elsewhere.** Section 8 (benchmark design) is geobench's design, which already meets most of it and lacks blind seeds, emulation, coastal, subsurface and biogeochemical worlds, and the `real_truth` rung. The L0 to L4 data levels are the `data-levels` skill's, and disagree with it above L2.
- **Cannot be parsed yet.** Ten ideas (G1 to G10). The first two carry the paper's central warning: statistics fitted on the test split, and evaluation on data a reanalysis already assimilated (G1, lineage), and the trained model as a thing with a training history (G2, the open question "how is a model stored?").

The rest of the doc goes through the paper in order, then the gaps, the plan and six decisions. Every "exists" was checked against the entries; every "new" is a proposed id.

## How a review paper parses

A method paper gives one intake case: a request, its reading and its near misses. A review gives many requests and, around them, advice, and advice is not something the knowledge base stores as such. Each piece of advice is taken apart into the entries that make the check give that advice by itself.

::::{div}
:class: gs-figure

<div class="gs-flow gs-kb" aria-label="Where a recommendation of a review paper goes" style="max-width: 640px"><div class="gs-step gs-step-fit"><span class="gs-name">A recommendation</span><span class="gs-q">from Tables 3 and 4 of the review</span></div>
<div class="gs-arrow"><span class="gs-arrow-label">filed in one of seven places</span></div>
<div class="gs-kb-grid"><div class="gs-step gs-step-fit"><span class="gs-name">A sentence</span><span class="gs-q">a problem someone asks: fill a month of cloudy SST, with the error where clouds were</span></div><div class="gs-step gs-step-data"><span class="gs-name">A strategy</span><span class="gs-q">a method with its moods and costs: partial convolution; the critical success index</span></div><div class="gs-step gs-step-describe"><span class="gs-name">A property</span><span class="gs-q">what a precondition reads: autocorrelated samples rule out a random split</span></div><div class="gs-step gs-step-physics"><span class="gs-name">A principle</span><span class="gs-q">why a method works or fails: the double penalty; regression to the mean</span></div><div class="gs-step gs-step-fit gs-step-dashed"><span class="gs-name">A near miss</span><span class="gs-q">a reading the check must refuse: persistence as the only baseline</span></div><div class="gs-step gs-step-none gs-step-dashed"><span class="gs-name">Outside kb/</span><span class="gs-q">geobench, or a stack skill: blind test sets; the L0 to L4 data levels</span></div><div class="gs-step gs-step-none gs-step-dashed gs-wide"><span class="gs-name">A gap</span><span class="gs-q">what the framework cannot say yet: fit the statistics on the training split only (G1)</span></div></div></div>

:::{div}
:class: gs-figcap
A method paper gives one intake case; a review gives many requests and, around them, advice, which the knowledge base files in seven places.
:::
::::

The sections below go through the paper in order and file each idea in one of these seven places. Two of the GeoStack's own axes also meet the paper: the a priori and a posteriori closures of Section 2.4 are the inner and outer loops of the `modeling-cycle` skill, and the five emulator challenges of Section 2.3 are what step 3 of the `six-step-cycle` skill must check before an emulator replaces its simulator.

## Section 2: the problems, as sentences

The paper names five problem families, which read as six requests. Five of them already have ocean entries that say part of them; what each adds is a learned method in a clause that today has only classical ones, or a reading the knowledge base has not written.

| Paper | Request it implies | Today in `kb/` | What the paper adds |
| --- | --- | --- | --- |
| 2.1 Reconstruction of missing data (clouds over 72 % of the ocean; along-track altimetry; SWOT) | fill the cloud gaps in a month of SST and say the error where clouds were | `fill_cloud_gaps_sst`, `map_sea_surface_height`, `twin_experiment_for_mapping`; strategies `eof_reconstruction` (DINEOF), `learned_interpolator` (4DVarNet), `optimal_interpolation` | learned rivals for the reconstruct clause: a masked convolutional autoencoder with error channels (DINCAE), a diffusion model giving an ensemble of fills, a Fourier neural operator; partial convolution as a way to read gappy inputs |
| 2.1 Subsurface from the surface | temperature and salinity profiles under the surface from satellite fields and Argo | `particle_backscatter_profiles_from_floats` (a profile learned from the surface and floats) | a second use of the same clause shape, for T and S: second use promotes it to the general layer |
| 2.2 Derived quantities (currents from SSH and SST, the AMOC from Argo, chlorophyll from radiances in complex waters) | estimate surface currents from SSH and SST together | `derive_geostrophic_currents` (geostrophy from SSH alone) | a learned regression with two inputs; an empirical retrieval (band ratio) and its learned rival in turbid water |
| 2.3 Prediction and emulation | forecast the ocean ten days ahead with an emulator, and say whether it beats persistence and stays stable | `forecast_sea_level_anomaly`, `forecast_an_ensemble_with_a_neural_operator`, `step_qg_model_ten_days`; `fourier_neural_operator`, `persistence_forecast` | the five emulator challenges as residue and near misses: drift under rollout, out-of-distribution forcing, conservation, multiscale, sparse data |
| 2.4 Closure and parameterisation | learn the subgrid forcing of a coarse model from a fine one, and keep the coupled run stable | none | a new sentence family: coarse-grain, then fit a priori, or fit through the solver a posteriori; the a priori best can be the a posteriori worst |
| 2.5 Data assimilation | replace a piece of an analysis (observation operator, background error, the model step) with a learned one | `assimilate_sla`, `variational_assimilation`, `observation_operator`, `footprint_emulator` | learned rivals inside the existing clause; end-to-end observation-to-forecast as a rejected reading for multivariate ocean forecasts, kept with the paper's reason (too few observations) |

All six read as sentences, so they go through `paper-to-case` as six requests in loose words, with the readings above.

## Section 3: data, splits, normalisation and extremes

This section is mostly about choosing how to split and condition the data before any fit. Most of it lands as preconditions and principles on strategies that already exist; two methods are new, and one practice ("fit the statistics on the training split only") cannot be said yet (see What cannot be parsed).

| Practice | Becomes | Entry | Exists? |
| --- | --- | --- | --- |
| Split by whole regions or years, never at random, when samples are correlated (3.1) | precondition on the random split; the blocked split as its rival | `blocked_cross_validation` (mood `error_on_unseen_blocks`), `random_holdout` | both exist; new property `autocorrelated` that rules the random split out of that mood |
| Make the test set look like the use: the last year for a forecast, a whole region for a new place (3.1) | requirement of the split clause | requirement `error_on_unseen_blocks`; new `error_on_the_next_period` | half |
| Every phase of ENSO and the seasons in every split (3.1) | principle | `sampling_adequacy` | exists; the paper is a citation for it |
| Hide pixels in the shapes clouds take (3.1, 2.1) | strategy | `cloud_shaped_holdout` | exists |
| A pretrained model's test set may not be independent of its training (3.1) | property of a trained model | new `independent_of_training_data` | new |
| Detrend only when the trend is not the signal (3.1) | precondition | new property `trend_is_signal`; strategy `linear_detrend` | new |
| MSE regresses to the mean and misses extremes (3.2) | principle | new `regression_to_the_mean` (beside `extreme_value_limit`) | new |
| Batches that mix ordinary and extreme samples; an EVT term in the loss (3.2) | strategies of the training clause | new `extreme_weighted_sampling`, `evt_weighted_loss` | new |
| A random split can leave no extreme in the test set, or split one event across sets (3.2) | near miss of the split clause | on the extremes sentences | new |
| Normalise by a seasonally varying mean and spread (3.3) | strategy | new `seasonal_anomaly` (climatology per calendar day, grouped like `estimate_heat_threshold`) | new |
| Fit means and spreads on the training split only (3.3, 8.2) | a constraint between clauses | none | cannot be said yet |
| Reanalyses already hold the satellite data they assimilated (3.4, 3.4.5) | principle and property | new principle `assimilated_data_not_independent`; property `independent_of_training_data` | new |
| Train on what will exist at inference: a reanalysis to train, an analysis to run (3.0) | principle | new `train_inference_shift` | new |
| Atmospheric forcing consistent with the ocean data (3.0) | precondition | new property `forcing_consistent` | new |
| In situ: small instrument error, large representativeness error; satellite: correlated errors (3.4.6) | principles | `localisation_error`, `background_statistics`; new `representativeness_error` | half |
| Ensembles are under-dispersive (3.4.6) | principle | new `under_dispersion` | new |

## Sections 4 and 5: learning frameworks, deterministic or generative, seeds, hyperparameters

The paper's Table 2 is the knowledge base's selection logic in another form: the question asked picks deterministic, distributional or generative learning, exactly as a mood picks a strategy. That table parses cleanly. The training machinery around it (paradigms, regularisers, seeds, searches) parses as strategies only in part, because a training step answers no question on its own.

**Table 2 as moods.**

| Paper's objective | Question kind and requirement | Strategies |
| --- | --- | --- |
| Accurate field estimation | `point_value`, `best_estimate_per_cell` | a network trained on squared error (the conditional mean); on absolute error, a new requirement `conditional_median` |
| Probability of exceeding a threshold | `distribution`, new `exceedance_probability` | distributional regression: a network with a Gaussian output trained by `negative_log_likelihood`; new `quantile_regression` |
| Uncertainty that depends on the input | `distribution`, `calibrated_interval_per_cell` | the same two; rivals `learned_interpolator`, `split_conformal_interval` |
| Realistic ensemble members | `distribution`, new `realistic_samples` | new `diffusion_model`, `generative_adversarial_network`, `flow_matching`, `variational_autoencoder` |

The double penalty (Fig. 4) is the principle behind the table: a sharp field put slightly in the wrong place is penalised twice, so pointwise error always prefers the smooth answer. New principle `double_penalty`; with it, a generative strategy is a wrong answer for `best_estimate_per_cell` and a deterministic one is a wrong answer for `realistic_samples`.

**Paradigms (Fig. 3, Eqs. 2 to 11).**

| Paradigm | Entries |
| --- | --- |
| Supervised, empirical risk | `multilayer_perceptron_regression`, `stochastic_gradient_descent` (exist); cross-entropy classification under `learned_scene_classifier` (exists) |
| Unsupervised | new `autoencoder`; `k_means` and `principal_components` exist; deep clustering as a rival of `density_clustering` |
| Self-supervised | new `masked_modelling` (the training twin of `cloud_shaped_holdout`); new `contrastive_pretraining`, with new principle `representation_collapse` |
| Semi-supervised | new `pseudo_labelling`, with property `labelled_fraction` |
| Reinforcement | new `policy_gradient`, a rival in `send_gliders_to_eddies` (exists) |
| Pretrain, then fine-tune; transfer to sparse regions | new `fine_tuning`; principle `train_inference_shift` from Section 3 |

**Seeds (4.2).** Training the same network under several seeds gives a spread that is part of the epistemic uncertainty (new `deep_ensemble`), and a change of hyperparameter counts only if its gain exceeds that spread (new principle `training_variability`, tested like `paired_comparison`). A seed is a dim a training is lifted over, the same move as lifting over `draw`.

**Explaining and constraining (4.4).** PCA exists; attention maps, sparse autoencoders on a layer, and concept bottlenecks are new strategies, and a physics-informed loss is a new strategy whose `hides` says a soft constraint can be met by unphysical means (the existing principle `non_uniqueness`). What an explanation answers is the open part (What cannot be parsed).

**Overfitting (Table 1).** Dropout, augmentation, a smaller model, inductive priors, weight decay (`tikhonov_regularisation` exists), early stopping and feature selection are settings or steps of a training strategy, not strategies of their own: none answers a question.

**Hyperparameters (Section 5).** Grid search, random search, Bayesian optimisation and population-based training are rivals in the clause of `tune_an_analysis_by_its_hypergradient` (exists, with the hypergradient). Their costs are derivable claims: a grid of k values over d hyperparameters costs k to the d trainings, which is the paper's reason to leave grids for few hyperparameters. Searching the learning rate on a log scale, on a subset or for fewer epochs, are settings; that batch size and learning rate move together is a new principle `coupled_hyperparameters`.

## Sections 3.4 and 6: data levels, preprocessing, missing data

Preprocessing and gap handling parse well, mostly onto transformation and matching strategies that exist. The data levels do not: a noun has a kind, dims, frame, grid and units, and no level.

**Data levels and layers (3.4.1, Fig. 2, Fig. 5).** The paper's L0 to L4 on three axes (space, time, variable), the in-situ stream entering at L2 with depth added, and the three layers a field passes through (scientific data, machine-learning ready, embedding) are the GeoStack's `data-levels` skill. The two disagree on the upper levels: the paper's L3 is gridded and still gappy and its L4 is any analysed or fused field, reanalyses included; the skill's L3 is the gap-filled analysis, its L4 is reanalysis and forecast, and it adds L5 for derived products. They should agree before either is cited. In the knowledge base the level would be a property of a noun that bites ("an L4 product inherits the smoothing of its analysis"), which needs a change (What cannot be parsed).

**Preprocessing (6.1, 6.2).**

| Practice | Entry | Exists? |
| --- | --- | --- |
| Regridding and temporal binning cannot be undone; scaling, log and patching can | property `invertible_reduction` on the strategies: `reproject_resample`, `window_aggregate` (not invertible); new `standardise`, `log_transform`; `split_into_patches`, `stitch_patches` (invertible) | property and four strategies exist |
| Match each in situ value to the satellite pixel within a tolerance (±3 h, ±25 km) | `nearest_neighbour_match`, `as_of_join`, with the tolerance as a setting and the footprint averaging in `hides`; nouns `bgc_argo_matchups` | exist |
| A point is not an area, even matched (6.1) | principle `representativeness_error` (new, from Section 3) | new |
| SST at the skin is not SST at depth (6.1) | a vertical frame on the SST nouns, so the join check refuses skin against bulk | the check exists; the frames do not |
| More processed is not better for learning (6.1) | principle: an L4 field carries its analysis's smoothing | new, needs the level |
| Heavy, global steps offline; light, local ones in the training loop (6.2) | orchestration | cannot be said yet |
| Three checks: stackable, conditioned, interpretable in physical units (6.1) | the join check does units, frame and grid already; "conditioned" is property `standardised` | half |

**Missing data (6.3).**

| Way | Entry | What it hides |
| --- | --- | --- |
| Interpolate first | `optimal_interpolation`, `eof_reconstruction` (exist) | small scales smoothed away |
| A value out of range in the gaps | new `sentinel_fill` | saturated neurons; the sentinel leaks into valid cells |
| Partial convolution | new `partial_convolution` | the rescaling assumes the missing cells are like the present ones |
| Data over its error variance, and the inverse variance, as two channels (DINCAE, Eqs. 13 and 14) | new `inverse_variance_channels`; the combination it rests on is the precision-weighted mean, new `inverse_variance_weighted_mean` | needs each observation's error (new property `errors_per_observation_known`); with equal errors it is a binary mask |
| Sequences, transformers and graphs that skip missing inputs | a setting of those learned strategies | none |
| Loss over valid target cells only, summed or averaged | new `masked_loss`, with the reduction as a setting | averaging weights a mostly empty field heavily and can destabilise training |

The input-side ways are steps of a learned strategy, not strategies that answer a question on their own; they enter as `steps` of the gap-filling networks and are told apart by the property each needs.

## Section 7: evaluation

Section 7 is the richest part for the knowledge base: about thirty scores and diagnostics, most of them new entries, and a structure (scale, representation, frame, process, phenomenon) that is a set of ways to group and lift one comparison. The scores parse; the protocol around them ("report many scores on one forecast, against independent data and the strongest baseline") needs grammar the knowledge base does not have.

| Paper | Entries that exist | New entries |
| --- | --- | --- |
| Independent or dependent data, said plainly (7.0) | principle `sampling_bias` | property `evaluation_data_independent` on an evaluation sentence; principle `assimilated_data_not_independent` (Section 3) |
| The strongest existing baseline, not a weak one (7.0) | principle `reference_forecast`; `persistence_forecast`, `mse_skill_score`; sentence `forecast_sea_level_anomaly` | a near miss: persistence as the only reference where a stronger one exists |
| Report the cost of training, validation and prediction (7.0); energy and carbon (10) | criteria `time`, `memory`; geobench's cost batches | criterion `energy` (the closed list of criteria changes only by review) |
| By region and regime (7.1) | connective `group_by`; `region_summary` | none |
| By time scale and forecast lead (7.1) | `group_by`, `window_aggregate` | none |
| By frequency and wavenumber (7.1, 7.2) | `periodogram`, `fast_fourier_transform` | `wavenumber_spectrum`; `spectral_slope` (a log-log fit against k to the −3 or −5/3) |
| Pointwise (7.2) | `weighted_misfit_cost` | `root_mean_square_error`, `mean_absolute_error`, `structural_similarity`, `willmott_index`, `nash_sutcliffe_efficiency`; their `hides` carry the double penalty |
| Probabilistic (7.2) | `continuous_ranked_probability_score`; sentence `score_an_ssh_ensemble_forecast` | `spread_skill_ratio` |
| Eulerian against Lagrangian (7.3) | `particle_advection`; sentence `virtual_drifters_in_the_gulf_stream` | `pair_dispersion`, `residence_time`, `connectivity_matrix` |
| Gradient-based process checks (7.4) | `f_plane_geostrophy`, `blended_beta_plane_geostrophy`, `finite_difference_derivative`, `spectral_derivative`; principle `dynamical_balance` | principle `differencing_amplifies_noise`, with a coarse-graining step before any derivative |
| Density-based (7.4) | none | `teos10_density`, `static_stability_check` (density inversions), `buoyancy_frequency`, `mixed_layer_depth` |
| Integral budgets, and their drift over a long rollout (7.4) | `budget_residual`; sentence `close_a_gulf_stream_heat_budget` | a sentence: the budget of a forecast after a year of rollout |
| Lagrangian invariants and coherent structures (7.4) | noun `qg_potential_vorticity` | `finite_time_lyapunov_exponent`, `coherent_vortex_from_trajectories`, `filamentation_statistics` |
| Defining an event (7.5) | the heatwave chain of the extremes application (`empirical_quantile` per calendar day, `minimum_run_length`, `connected_components`); `marching_squares_contours`; sentence `track_ocean_eddies` | a sentence: marine heatwaves by the 90th percentile held 5 days (Hobday et al.), the second use that moves the heatwave chain to the general layer |
| Detection skill (7.5) | `binned_detection_fraction`, `cohens_kappa`, `percent_agreement` | `contingency_table`, with `probability_of_detection`, `false_alarm_ratio`, `critical_success_index` |
| Property errors of matched events (7.5) | `nearest_centroid_tracking`, `overlap_tracking` (to match) | `intersection_over_union`, `matched_event_errors` (centroid displacement, duration, intensity) |

One thing to settle while filing them: today's scores sit under two verbs, `combine` (CRPS, the MSE skill score) and `verify` (the twin experiment). Thirty new scores need one rule for which verb a score takes (Decisions).

## Section 8: benchmark design, against geobench

Section 8 is about how a bench is run, not about methods, so it goes to geobench, not to `kb/` (the design keeps the bench out of the four books). Read as a checklist, geobench already meets most of it; three items are missing.

| Paper asks for | geobench today | Gap |
| --- | --- | --- |
| Immutable reference data with stable identifiers (8.1, 8.2) | worlds made by referees written apart from the code under test; scenario ids unique across the repository (decision 5); DVC for data | none |
| A deterministic protocol (8.1) | DVC stages; seeds and every setting from the scenario; the card fixed before anything runs (the GeoBench lens) | none |
| Transparent baselines (8.1) | variants in each scenario; baselines on the lens's cards | baselines are not yet named as such in the scenarios |
| Four kinds of task: interpolation, state estimation, forecasting, representation learning and emulation (8.1) | `sst_cloud_gaps_v1`, `gulf_stream_like_field_v1`, `basin_xch4_field_v1` (interpolation and mapping); `geostrophic_currents_from_a_map_v1` (state); `sla_forecast_v1` (forecasting) | emulation and representation learning |
| Run provenance: data, code and configuration versions, seeds, runtime (8.2) | submodule commits in `configs/knowledge_base.yaml`, `pixi.lock`, committed metrics files | none |
| Statistics fitted on training data only (8.2) | the reproducibility reviewer checks it; the research template's contract 4 | none in the bench; the knowledge base cannot yet say it (next section) |
| Diverse metrics with fixed aggregation rules (8.3) | each scenario's `measure` block; `outcome_metrics` per variant | metrics are chosen per scenario, not prescribed per task kind |
| Blind, unpublished test sets (8.3) | none: every truth is generated from a committed seed | missing; a world's seeds could be held back for a final score |
| Reproducibility audit (8.3) | `reproducibility.yml` reruns the pipeline weekly | none for the bench's own plans; geobench runs no submitted methods yet |
| Cost reported beside skill (8.3) | the cost batches, fitted into the knowledge base | none |
| 3D subsurface, coastal and shelf, biogeochemistry, probabilistic evaluation (8.4) | all scenarios are surface fields or columns; no coastal world; annual emissions and detection curves are the only probabilistic outputs | all four |
| Evaluation against independent observations, with the observation operator stated (8.4) | observers are explicit (spectrometer, tracks, soundings); the `real_truth` rung is empty | the rung |

OceanBench's three tracks (model against reanalysis, against analysis, against observations, El Aouni et al. 2025) sit on the lens's twin ladder: reanalysis and analysis as fraternal twins, observations as independent data. That gives geobench's empty rungs a concrete first use.

## What cannot be parsed, and why

Ten of the paper's ideas cannot be written as entries today, and most of them share one cause: the knowledge base knows what a value is (kind, dims, frame, grid, units) but not where it came from. Two more are outside its scope by design.

|  | The paper says | Why it does not parse | What the framework lacks | Already named in the design? | Proposed change |
| --- | --- | --- | --- | --- | --- |
| G1 | Fit means, spreads and PCA bases on the training split only; never evaluate on data a reanalysis assimilated, or that a pretrained model saw; a model fails on inputs unlike its training data (3.1, 3.3, 3.4, 8.2) | the join check compares nouns, frames, grids and units; two nouns of the same kind from different partitions or products look identical | lineage: which data a value was computed from, and which partition it belongs to | no | a `derived_from` (or partition) attribute on nouns, and a join rule: nothing fitted on the test partition may feed a step scored on it |
| G2 | The whole workflow: split, normalise, fit, tune, test, and the trained model it produces (3, 4, 5) | a trained model enters only as the flag `trained_model_available`; no sentence outputs a model | a model as a noun with fitted state and the lineage of its training data | yes: open question "how is a model stored?"; Gaps "problem and run" | a model noun; training sentences whose output it is; learned strategies take it as a given |
| G3 | Squared error gives the conditional mean, absolute error the median, a likelihood a distribution (4.3) | the loss is a setting, and it changes the question the method answers; settings stop at the clause and cannot change a mood | moods that depend on a setting | no | a mood may name the settings it holds under, or one strategy per loss |
| G4 | Dropout, augmentation, early stopping, weight decay, gap handling at the input, the batch size and learning rate moving together (Table 1, 5, 6.3) | none of these answers a question, and selection only judges strategies that do; their effect is a held-out accuracy that depends on the data | a way to say that two settings of one strategy are variants to compare | partly: rule 4 (settings stop at the clause) | variants of a strategy, compared by the bench, whose results come back as caveats |
| G5 | Train under several seeds; a change counts only if it beats the seed-to-seed spread (4.2) | lifting over a dim named `seed` works only by convention, as with `draw`, and comparing a gain with a spread needs to know which dim holds samples | a dim marked as a sample on its noun | yes: Gaps "the draw dim is a convention" | the same change, which covers both |
| G6 | Score one forecast many ways at once, against independent data and the strongest baseline (7) | "then" is a straight chain, so one noun cannot feed thirty scores; no question kind is a set of scores | a fan-out connective; a question kind for a report | yes: Gaps "branching"; phrases (F9) in the browsing-views design | a connective for fan-out; an evaluation protocol as a phrase |
| G7 | L0 to L4: a field's processing level decides what it is good for, and an L4 field carries its analysis (3.4.1, 6.1) | a noun has no level | a processing level on nouns, as a property that bites | no | `level` on nouns, once the paper and the `data-levels` skill agree |
| G8 | Explain what a model learned: attention maps, sparse autoencoders, concept bottlenecks (4.4) | an explanation answers "which inputs drove this output", which no question kind is, and it is a claim about one model, not the world | a question kind for attribution | no | `attribution` as a question kind, or a narrower `meta_answer` |
| G9 | Match forecast events to reference events, then score their growth, decay, duration and drift (7.5) | detection and labels parse; an event as an object with a lifecycle does not | events in time as entries | yes: open question "where do events in time go?" | answer that question; the heatwave chain is the first case |
| G10 | Report energy and carbon (10) | criteria are a closed list without energy | an `energy` criterion | rule 1 (closed lists change by review) | add it by review, with joules as the unit and the platform's power as the conversion |
| out of scope | Blind test sets, audits, metric hacking, storage tiers (8) | they describe how a bench is run | nothing: the bench is not a fifth book | yes | geobench's design (previous section) |
| out of scope | The recommendations as advice ("should", Tables 3 and 4) | the knowledge base stores facts, verdicts and plans, not advice | nothing: each piece of advice becomes a precondition, a principle or a near miss, and shows in the Usage Guide view | yes: the browsing-views design | none |

G1 is the one with the most reach: it would let the check refuse a leaky plan the way it refuses ppm m feeding kg m⁻², which is the paper's central warning made mechanical.

## Plan

Eight intake cases and five pull requests take in everything that parses; the ten framework gaps become issues, each a design decision of its own. Nothing here is built.

**Intake cases** (`paper-to-case`, one per request the paper implies, each written as someone might ask before knowing the method):

| Case | Reading | Near misses | Expected |
| --- | --- | --- | --- |
| Fill a month of cloudy SST, with the error where clouds were | `fill_cloud_gaps_sst`, with the learned rivals added | no cloud shapes; nobody said whether each observation's error is known | passes |
| Temperature and salinity under the surface, from satellite fields and Argo | new sentence, second use of the profile clause | nobody said whether the profiles to fill are like those trained on | passes |
| A ten-day ocean forecast that beats the best baseline and stays stable for a year | `forecast_sea_level_anomaly`, with a rollout budget added | persistence as the only reference | passes in part: the stability half needs G6 |
| Split twenty years of daily SST to train a forecaster | new sentence ending in `blocked_cross_validation` | random split with correlated samples; normalising before splitting | gap: G1 |
| An ensemble of realistic fills rather than one best map | new sentence with requirement `realistic_samples` | asking for the best map and scoring samples by RMSE (the double penalty) | passes |
| Learn a subgrid closure for a coarse model that stays stable when coupled | new sentence; the a posteriori fit through the solver uses `unrolled_differentiation` | fitting a priori only | gap: G2 |
| Detect marine heatwaves in a forecast and score them against the reanalysis | new sentence on the heatwave chain, ending in `contingency_table` | a fixed threshold in place of the 90th percentile per calendar day | passes in part: matched-event errors need G9 |
| Score one forecast every way the paper lists | new sentence | none | gap: G6 |

**Pull requests** (geoknowledge, stacked, each through `fill-gap`, so every new strategy gets an implementation link or a recorded search):

1. The paper in `references.bib` and the eight intake cases, with their expected gaps.
2. Principles, properties and requirements: about 11, 9 and 4.
3. Strategies of Sections 3 to 6 (splits, normalisation, extremes, training, generative models, gap handling): about 34.
4. Strategies of Section 7 (scores and diagnostics): about 24.
5. Sentences: about 9, so the cases that can pass do.

Rule 2 (second use) and rule 11 (attestation) apply throughout: a strategy no sentence selects stays on a list of candidates rather than counting as coverage, so the 58 strategies above enter only as far as the sentences use them (Decisions, D2).

**Elsewhere.** geobench: issues for held-back seeds, an emulation scenario, a coastal world, a subsurface world, and the `real_truth` rung through OceanBench's observation track. geostack: an issue to reconcile the `data-levels` skill with the paper's L0 to L4.

## Decisions before building

Six choices change the size or the shape of the work; each has a recommendation, and none is settled until you say so.

| Decision | Options | Recommended | Why |
| --- | --- | --- | --- |
| D1. Where this design lives | this doc; a page in geoknowledge's `docs/design/` | this doc for review, then a page in the first PR | the design keeps one page per subject, and a review is easier here |
| D2. Strategies no sentence uses yet | enter as candidates (rules 2 and 11); enter as seeds, as course methods do | candidates, except the few a course already teaches (RMSE in the scientific ML and numerical methods courses), which enter as seeds | the course exception covers only what a course teaches; a sentence from the eight cases attests the rest as it selects them |
| D3. The verb of a score | `verify` for every score (moving CRPS and the MSE skill score); `combine` as today | `verify` | a score compares an answer with a reference, which is what `verify` says; `combine` is arithmetic on aligned collections |
| D4. Data levels | adopt the paper's L0 to L4; adopt the skill's L0 to L5; reconcile first | reconcile first, in geostack, before G7 | the skill is cited across the stack, the paper is about to be cited outside it |
| D5. Which framework gap to design first | G1 lineage; G2 the model noun; G6 fan-out | G1 and G2 together | a model noun needs the lineage of its training data, and lineage is what makes leakage checkable |
| D6. How to treat the paper's ideas about benchmarks | as knowledge-base entries; as geobench design | geobench design | the bench is not a fifth book; its practices are claims about a process, not a method |

## Sources

- @alveraazcarate2026bestpractices, EGUsphere preprint, discussion started 2 Dec 2026 (a CLIVAR GSOP initiative); the PDF as uploaded, all 63 pages read.
- @hobday2016, the marine heatwave definition the paper cites; @chelton2011, eddies by closed SSH contours.
- @elaouni2025oceanbench, the three evaluation tracks.
- geoknowledge at commit a972803: the entries under `kb/`, and `docs/design/knowledge_base.md` (rules against bloat, Gaps, Open questions).
- geostack: the `data-levels`, `modeling-cycle` and `six-step-cycle` skills in `plugins/geostack/skills/`.
- geobench: `docs/design/structure.md` and `configs/scenarios/`.
