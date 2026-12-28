# periodogram

Also called: Welch spectrum, power spectrum.

Taught in: numerical methods (chapter 19).

Lives: in memory.

Verb: `estimate_statistics`, a kind of `estimation`.
Rung: algorithm.
Layer: general.

Estimate how the variance of a series is spread over frequencies, by averaging the squared Fourier amplitudes of overlapping, tapered segments.

## What the name hides

The segment length, which trades frequency resolution against noise: one long segment has an error as large as the estimate itself.
The taper, which trades leakage against resolution.
And that gaps and uneven sampling need another method.

## In maths

```text
x⁽ᵏ⁾ the K segments of length L, overlapping by a share o;  P(f_m) = c_m / (K Σ_l w_l²) Σ_k |Σ_l w_l (x_l⁽ᵏ⁾ − x̄⁽ᵏ⁾) e^(−2πi m l / L)|², w a Hann window, c_m = 2 but 1 at 0 and at L/2 (Welch, one-sided, per unit of frequency for a unit sampling rate)
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `series` | (time) | `{value}` |
| output | `power` | ({frequency}) | `{value}2` |

Settings: `segment_length` = `256`, `overlap` = `0.5`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `function` | `variance` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `40*T` | illustrative |
| memory | `2*T` | illustrative |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `background_covariance_from_few_pixels`, clause `estimate_background_covariance`: wrong answer (asked for invertible_covariance; it gives variance).
- `chance_of_a_hot_year`, clause `set_high_threshold`: wrong answer (asked for quantile_of_a_sample; it gives variance).
- `effective_resolution_of_sla_maps`, clause `resolve_map_against_held_out_tracks`: wrong answer (asked for smallest_resolved_scale; it gives variance).
- `ensemble_covariance_of_a_column`, clause `ensemble_covariance_over_levels`: wrong answer (asked for invertible_covariance; it gives variance).
- `error_of_a_map_where_no_station_stands`, clause `score_mean_high_map_on_unseen_blocks`: wrong answer (asked for error_on_unseen_blocks; it gives variance).
- `estimate_annual_emissions_from_overpasses`, clause `estimate_mean_emission_rate`: wrong answer (asked for calibrated_interval; it gives variance).
- `estimate_heat_return_period`, clause `set_high_threshold`: wrong answer (asked for quantile_of_a_sample; it gives variance).
- `fill_cloud_gaps_sst`, clause `estimate_gap_error`: wrong answer (asked for error_where_missing; it gives variance).
- `find_dominant_tides`, clause `estimate_sea_level_spectrum`: admitted.
- `find_emission_change`, clause `estimate_baseline_flux`: wrong answer (asked for usual_level_and_spread; it gives variance).
- `find_heatwave_events`, clause `estimate_heat_threshold`: wrong answer (asked for quantile_of_a_sample; it gives variance).
- `how_alike_are_nearby_stations`, clause `mean_high_variogram`: wrong answer (asked for spatial_dependence; it gives variance).
- `intervals_around_a_learned_map`, clause `conformal_interval_per_cell`: wrong answer (asked for calibrated_interval; it gives variance).
- `intervals_around_next_day_temperature`, clause `interval_around_next_day`: wrong answer (asked for calibrated_interval; it gives variance).
- `measure_labeller_agreement`, clause `score_labeller_agreement`: wrong answer (asked for agreement_beyond_chance; it gives variance).
- `ranks_of_an_ssh_ensemble`, clause `rank_ssh_analysis_among_members`: wrong answer (asked for rank_of_truth_uniform; it gives variance).
- `score_heatwave_days_of_a_reconstruction`, clause `score_heatwave_detection`: wrong answer (asked for event_detection_skill; it gives variance).
- `shared_information_at_a_mooring`, clause `estimate_shared_information`: wrong answer (asked for information_shared_by_features; it gives variance).
- `sla_variogram_along_track`, clause `sla_variogram`: wrong answer (asked for spatial_dependence; it gives variance).
- `typical_summer_maximum_despite_glitches`, clause `typical_maximum_despite_glitches`: wrong answer (asked for usual_level_and_spread; it gives variance).
- `validate_a_learned_map_on_unseen_regions`, clause `score_mapper_on_unseen_regions`: wrong answer (asked for error_on_unseen_blocks; it gives variance).
- `what_the_land_tells_the_heat`, clause `information_between_land_and_heat`: wrong answer (asked for information_between_blocks; it gives variance).

## In GeoStack

**jejjohnson/geotoolz** (GeoStack), read.
- [`power_spectrum`](https://github.com/jejjohnson/geotoolz/blob/d66f30608ea1e6c9394b67b78811dbf30a3e9fae/packages/xrtoolz-ops/src/xrops/transforms/_src/fourier.py#L144) in `packages/xrtoolz-ops/src/xrops/transforms/_src/fourier.py`
- [`cross_spectrum`](https://github.com/jejjohnson/geotoolz/blob/d66f30608ea1e6c9394b67b78811dbf30a3e9fae/packages/xrtoolz-ops/src/xrops/transforms/_src/fourier.py#L453) in `packages/xrtoolz-ops/src/xrops/transforms/_src/fourier.py`

How the code differs from this entry:
power_spectrum is one periodogram of the whole record; cross_spectrum averages over overlapping segments, and is written for two series.

## Other notations

```tex
\rOut{P(f_m)} = \frac{\rCon{c_m}}{\rEst{K} \sum_l \rCon{w_l}^2} \sum_{k=1}^{\rEst{K}} \left\vert \sum_{l=0}^{\rPar{L}-1} \rCon{w_l} (\rEst{x_l^{(k)}} - \rEst{\bar{x}^{(k)}}) e^{-2 \pi i m l / \rPar{L}} \right\vert^2
\rEst{x_l^{(k)}} = \rIn{x_n}, \text{ with } n = (k - 1) \lfloor \rPar{L} (1 - o) \rfloor + l
```

```jax
def periodogram(
    series: Float[Array, "time"],
    *,
    segment_length: int = 256,
    overlap: float = 0.5,
) -> Float[Array, "frequency"]:
    # x⁽ᵏ⁾: K segments of length L, overlapping by a share o
    hop = int(segment_length * (1 - overlap))
    count = 1 + (series.size - segment_length) // hop
    starts = hop * jnp.arange(count)
    offsets = einx.add(
        "segment, sample -> segment sample", starts, jnp.arange(segment_length)
    )
    segments = series[offsets]
    # xₗ⁽ᵏ⁾ − x̄⁽ᵏ⁾, tapered by the Hann window wₗ = sin²(π l / L)
    centred = einx.subtract(
        "segment sample, segment -> segment sample",
        segments,
        einx.mean("segment [sample]", segments),
    )
    taper = jnp.sin(jnp.pi * jnp.arange(segment_length) / segment_length) ** 2
    tapered = einx.multiply("segment sample, sample -> segment sample", centred, taper)
    # |Σₗ wₗ (xₗ⁽ᵏ⁾ − x̄⁽ᵏ⁾) e^(−2πi m l / L)|², averaged over the segments
    spectra = jnp.abs(jnp.fft.rfft(tapered)) ** 2
    mean_power = einx.mean("[segment] frequency", spectra)
    # c_m / Σₗ wₗ²: one-sided, so twice the power but at 0 and at L/2
    doubled = jnp.full(mean_power.shape, 2.0).at[0].set(1.0)
    doubled = doubled.at[-1].set(jnp.where(segment_length % 2 == 0, 1.0, 2.0))
    power = doubled * mean_power / jnp.sum(taper**2)
    return power
```

```rust
fn periodogram(series: ArrayView1<f64>, segment_length: usize, overlap: f64) -> Array1<f64> {
    // x⁽ᵏ⁾: K segments of length L, overlapping by a share o
    let hop = (segment_length as f64 * (1.0 - overlap)) as usize;
    let count = 1 + (series.len() - segment_length) / hop;
    // the Hann window wₗ = sin²(π l / L)
    let taper: Vec<f64> = (0..segment_length)
        .map(|l| {
            (std::f64::consts::PI * l as f64 / segment_length as f64)
                .sin()
                .powi(2)
        })
        .collect();
    let fft = FftPlanner::new().plan_fft_forward(segment_length);
    let bins = segment_length / 2 + 1;
    let mut power = Array1::<f64>::zeros(bins);
    for k in 0..count {
        let segment = series.slice(s![k * hop..k * hop + segment_length]);
        let mean = segment.mean().unwrap();
        // wₗ (xₗ⁽ᵏ⁾ − x̄⁽ᵏ⁾), transformed, and its squared magnitude added
        let mut buffer: Vec<Complex<f64>> = segment
            .iter()
            .zip(&taper)
            .map(|(&x, &w)| Complex::new(w * (x - mean), 0.0))
            .collect();
        fft.process(&mut buffer);
        for m in 0..bins {
            power[m] += buffer[m].norm_sqr() / count as f64;
        }
    }
    // c_m / Σₗ wₗ²: one-sided, so twice the power but at 0 and at L/2
    let squares: f64 = taper.iter().map(|w| w * w).sum();
    Array1::from_shape_fn(bins, |m| {
        let edge = m == 0 || (segment_length % 2 == 0 && m == bins - 1);
        power[m] * if edge { 1.0 } else { 2.0 } / squares
    })
}
```

## Principles it rests on

- `sampling_adequacy`: A result computed from the sampled part of a field says nothing about the part that was not sampled.

## Sources

- Welch (1967), IEEE Trans. Audio Electroacoust. 15, 70–73, [doi:10.1109/tau.1967.1161901](https://doi.org/10.1109/tau.1967.1161901)
