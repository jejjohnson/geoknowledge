# effective_resolution_from_spectra

Also called: effective resolution, resolved scale, PSD score.

Lives: in memory.

Verb: `estimate_statistics`, a kind of `estimation`.
Rung: algorithm.
Layer: general.

The shortest wavelength a map resolves: where the power spectrum of its error, along independent segments, reaches half that of the reference.

## What the name hides

The level, half by convention.
That the segments must be long enough to hold the wavelengths asked about and be tapered, and that the reference has noise of its own, which sets a floor on the error spectrum at short wavelengths.
That one number hides a resolution that varies from region to region.

## In maths

```text
score(k) = 1 − P_e(k) / P_y(k),  λ_eff = 1 / k where score(k) = ½
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `estimate` | (segment, along) | `{value}` |
| input | `reference` | (segment, along) | `{value}` |
| input | `spacing` | scalar | `{length}` |
| output | `wavelength` | scalar | `{length}` |

Settings: `level` = `0.5`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `smallest_resolved_scale` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `10*S*L*log2(L)` | derived: two fast Fourier transforms of length L on each of S segments, one of the error and one of the reference, at 5 L log₂ L operations each |
| memory | `S*L` | derived: the segments and their spectra |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `background_covariance_from_few_pixels`, clause `estimate_background_covariance`: wrong answer (asked for invertible_covariance; it gives smallest_resolved_scale).
- `effective_resolution_of_sla_maps`, clause `resolve_map_against_held_out_tracks`: admitted. It is in the plan selection chose.
- `ensemble_covariance_of_a_column`, clause `ensemble_covariance_over_levels`: wrong answer (asked for invertible_covariance; it gives smallest_resolved_scale).
- `estimate_annual_emissions_from_overpasses`, clause `estimate_mean_emission_rate`: wrong answer (asked for calibrated_interval; it gives smallest_resolved_scale).
- `estimate_heat_return_period`, clause `set_high_threshold`: wrong answer (asked for quantile_of_a_sample; it gives smallest_resolved_scale).
- `fill_cloud_gaps_sst`, clause `estimate_gap_error`: wrong answer (asked for error_where_missing; it gives smallest_resolved_scale).
- `find_dominant_tides`, clause `estimate_sea_level_spectrum`: wrong answer (asked for variance_per_frequency; it gives smallest_resolved_scale).
- `find_emission_change`, clause `estimate_baseline_flux`: wrong answer (asked for usual_level_and_spread; it gives smallest_resolved_scale).
- `find_heatwave_events`, clause `estimate_heat_threshold`: wrong answer (asked for quantile_of_a_sample; it gives smallest_resolved_scale).
- `intervals_around_a_learned_map`, clause `conformal_interval_per_cell`: wrong answer (asked for calibrated_interval; it gives smallest_resolved_scale).
- `measure_labeller_agreement`, clause `score_labeller_agreement`: wrong answer (asked for agreement_beyond_chance; it gives smallest_resolved_scale).
- `ranks_of_an_ssh_ensemble`, clause `rank_ssh_analysis_among_members`: wrong answer (asked for rank_of_truth_uniform; it gives smallest_resolved_scale).
- `score_heatwave_days_of_a_reconstruction`, clause `score_heatwave_detection`: wrong answer (asked for event_detection_skill; it gives smallest_resolved_scale).
- `shared_information_at_a_mooring`, clause `estimate_shared_information`: wrong answer (asked for shared_information; it gives smallest_resolved_scale).
- `sla_variogram_along_track`, clause `sla_variogram`: wrong answer (asked for spatial_dependence; it gives smallest_resolved_scale).
- `typical_summer_maximum_despite_glitches`, clause `typical_maximum_despite_glitches`: wrong answer (asked for usual_level_and_spread; it gives smallest_resolved_scale).
- `validate_a_learned_map_on_unseen_regions`, clause `score_mapper_on_unseen_regions`: wrong answer (asked for error_on_unseen_blocks; it gives smallest_resolved_scale).
- `what_the_land_tells_the_heat`, clause `information_between_land_and_heat`: wrong answer (asked for information_between_blocks; it gives smallest_resolved_scale).

## In GeoStack

**jejjohnson/geotoolz** (GeoStack), read.
- [`psd_score`](https://github.com/jejjohnson/geotoolz/blob/d66f30608ea1e6c9394b67b78811dbf30a3e9fae/packages/xrtoolz-ops/src/xrops/metrics/_src/spectral.py#L112) in `packages/xrtoolz-ops/src/xrops/metrics/_src/spectral.py`
- [`resolved_scale`](https://github.com/jejjohnson/geotoolz/blob/d66f30608ea1e6c9394b67b78811dbf30a3e9fae/packages/xrtoolz-ops/src/xrops/metrics/_src/spectral.py#L204) in `packages/xrtoolz-ops/src/xrops/metrics/_src/spectral.py`

How the code differs from this entry:
Two steps: psd_score gives the score at every frequency, and resolved_scale the wavelength where it falls to the level, interpolated in its logarithm.

## Other notations

```tex
\op{score}(k) = 1 - \frac{P_e(k)}{P_y(k)}
\lambda_\text{eff} = 1 / k_{1/2}
```

```numpy
score = 1 - (np.abs(np.fft.rfft(estimate - reference)) ** 2).mean(0) / (np.abs(np.fft.rfft(reference)) ** 2).mean(0)
```

## Principles it rests on

- `sampling_adequacy`: A result computed from the sampled part of a field says nothing about the part that was not sampled.

## Sources

- Ballarotta et al. (2019), On the resolutions of ocean altimetry maps, Ocean Science 15, 1091–1109
- Johnson et al. (2023), OceanBench: the sea surface height edition, NeurIPS Datasets and Benchmarks, arXiv:2309.15599
