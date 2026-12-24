# effective_resolution_from_spectra

Also called: effective resolution, resolved scale, PSD score.

Lives: in memory.

Sits at: evaluation metric (evaluation stack, spec tier), step score by scale.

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
score(k) = 1 − P_e(k) / P_y(k), P the periodograms |FFT|² averaged over the segments (no taper here; geotoolz tapers with a Hann window and removes a linear trend first), at k_m = m / (L Δ), m = 1 … L/2; λ_eff = 1 / k at the first bin where the score falls to ½, k placed between that bin and the one before by linear interpolation in ln k; 1 / k₁ when it is already there at the first bin, and NaN when it never falls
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
- `chance_of_a_hot_year`, clause `set_high_threshold`: wrong answer (asked for quantile_of_a_sample; it gives smallest_resolved_scale).
- `effective_resolution_of_sla_maps`, clause `resolve_map_against_held_out_tracks`: admitted. It is in the plan selection chose.
- `ensemble_covariance_of_a_column`, clause `ensemble_covariance_over_levels`: wrong answer (asked for invertible_covariance; it gives smallest_resolved_scale).
- `error_of_a_map_where_no_station_stands`, clause `score_mean_high_map_on_unseen_blocks`: wrong answer (asked for error_on_unseen_blocks; it gives smallest_resolved_scale).
- `estimate_annual_emissions_from_overpasses`, clause `estimate_mean_emission_rate`: wrong answer (asked for calibrated_interval; it gives smallest_resolved_scale).
- `estimate_heat_return_period`, clause `set_high_threshold`: wrong answer (asked for quantile_of_a_sample; it gives smallest_resolved_scale).
- `fill_cloud_gaps_sst`, clause `estimate_gap_error`: wrong answer (asked for error_where_missing; it gives smallest_resolved_scale).
- `find_dominant_tides`, clause `estimate_sea_level_spectrum`: wrong answer (asked for variance; it gives smallest_resolved_scale).
- `find_emission_change`, clause `estimate_baseline_flux`: wrong answer (asked for usual_level_and_spread; it gives smallest_resolved_scale).
- `find_heatwave_events`, clause `estimate_heat_threshold`: wrong answer (asked for quantile_of_a_sample; it gives smallest_resolved_scale).
- `how_alike_are_nearby_stations`, clause `mean_high_variogram`: wrong answer (asked for spatial_dependence; it gives smallest_resolved_scale).
- `intervals_around_a_learned_map`, clause `conformal_interval_per_cell`: wrong answer (asked for calibrated_interval; it gives smallest_resolved_scale).
- `intervals_around_next_day_temperature`, clause `interval_around_next_day`: wrong answer (asked for calibrated_interval; it gives smallest_resolved_scale).
- `measure_labeller_agreement`, clause `score_labeller_agreement`: wrong answer (asked for agreement_beyond_chance; it gives smallest_resolved_scale).
- `ranks_of_an_ssh_ensemble`, clause `rank_ssh_analysis_among_members`: wrong answer (asked for rank_of_truth_uniform; it gives smallest_resolved_scale).
- `score_heatwave_days_of_a_reconstruction`, clause `score_heatwave_detection`: wrong answer (asked for event_detection_skill; it gives smallest_resolved_scale).
- `shared_information_at_a_mooring`, clause `estimate_shared_information`: wrong answer (asked for information_shared_by_features; it gives smallest_resolved_scale).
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
\rEst{P_e(k)} = \frac{1}{S} \sum_s \vert \mathcal{F}[\rIn{\hat{\vect{y}}_s} - \rIn{\vect{y}_s}](k) \vert^2, \ \rEst{P_y(k)} = \frac{1}{S} \sum_s \vert \mathcal{F}[\rIn{\vect{y}_s}](k) \vert^2, \text{ at } \rEst{k_m} = m / (L \rIn{\Delta})
\rOut{\lambda_{\text{eff}}} = 1 / k, \text{ the first } k \text{ where } 1 - \rEst{P_e(k)} / \rEst{P_y(k)} = \rPar{c}, \text{ interpolated in } \ln k
```

```numpy
score = 1 - (np.abs(np.fft.rfft(estimate - reference)) ** 2).mean(0) / (np.abs(np.fft.rfft(reference)) ** 2).mean(0)
```

```jax
def effective_resolution_from_spectra(
    estimate: Float[Array, "segment along"], reference: Float[Array, "segment along"], spacing: Float[Array, ""], *, level: float = 0.5
) -> Float[Array, ""]:
    length = reference.shape[1]
    # P_e and P_y: the periodograms averaged over the segments, the mean (m = 0) left out
    error_power = einx.mean("[segment] k", jnp.abs(jnp.fft.rfft(estimate - reference)) ** 2)[1:]
    reference_power = einx.mean("[segment] k", jnp.abs(jnp.fft.rfft(reference)) ** 2)[1:]
    score = 1 - error_power / reference_power
    # k_m = m / (L Δ), m = 1 … L/2
    log_k = jnp.log(jnp.arange(1, score.size + 1) / (length * spacing))
    # the first bin at or below the level, and the bin before it
    below = score <= level
    first = jnp.argmax(below)
    before = jnp.maximum(first - 1, 0)
    # ln k interpolated where the score crosses the level
    fraction = (score[before] - level) / (score[before] - score[first])
    log_crossing = jnp.where(first == 0, log_k[0], log_k[before] + fraction * (log_k[first] - log_k[before]))
    # NaN when the score never falls to the level
    wavelength = jnp.where(jnp.any(below), jnp.exp(-log_crossing), jnp.nan)
    return wavelength
```

```rust
fn effective_resolution_from_spectra(estimate: ArrayView2<f64>, reference: ArrayView2<f64>, spacing: f64, level: f64) -> f64 {
    let (segments, length) = reference.dim();
    let bins = length / 2;
    let fft = FftPlanner::<f64>::new().plan_fft_forward(length);
    // P_e and P_y: the periodograms averaged over the segments
    let mut error_power = vec![0.0; bins + 1];
    let mut reference_power = vec![0.0; bins + 1];
    for s in 0..segments {
        let mut error: Vec<Complex<f64>> = (0..length).map(|i| Complex::new(estimate[[s, i]] - reference[[s, i]], 0.0)).collect();
        let mut signal: Vec<Complex<f64>> = (0..length).map(|i| Complex::new(reference[[s, i]], 0.0)).collect();
        fft.process(&mut error);
        fft.process(&mut signal);
        for m in 0..=bins {
            error_power[m] += error[m].norm_sqr() / segments as f64;
            reference_power[m] += signal[m].norm_sqr() / segments as f64;
        }
    }
    // score(k_m) = 1 − P_e / P_y, and ln k_m, k_m = m / (L Δ), m = 1 … L/2
    let score = |m: usize| 1.0 - error_power[m] / reference_power[m];
    let log_k = |m: usize| (m as f64 / (length as f64 * spacing)).ln();
    match (1..=bins).find(|&m| score(m) <= level) {
        // already at the level at the first bin
        Some(1) => 1.0 / (1.0 / (length as f64 * spacing)),
        // ln k interpolated where the score crosses the level
        Some(m) => {
            let fraction = (score(m - 1) - level) / (score(m - 1) - score(m));
            (-(log_k(m - 1) + fraction * (log_k(m) - log_k(m - 1)))).exp()
        }
        // NaN when the score never falls to the level
        None => f64::NAN,
    }
}
```

## Principles it rests on

- `sampling_adequacy`: A result computed from the sampled part of a field says nothing about the part that was not sampled.

## Sources

- Ballarotta et al. (2019), On the resolutions of ocean altimetry maps, Ocean Science 15, 1091–1109, [doi:10.5194/os-15-1091-2019](https://doi.org/10.5194/os-15-1091-2019)
- Johnson et al. (2023), OceanBench: the sea surface height edition, NeurIPS Datasets and Benchmarks, [arXiv:2309.15599](https://arxiv.org/abs/2309.15599)
