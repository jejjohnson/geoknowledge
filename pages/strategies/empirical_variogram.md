# empirical_variogram

Taught in: numerical methods (chapter 7), maths (chapter 15).

Lives: in memory.

Verb: `estimate_statistics`, a kind of `estimation`.
Rung: algorithm.
Layer: general.

Measure how unlike two values of a field are as a function of how far apart they were taken.

## What the name hides

That the field's statistics are the same everywhere: a trend left in the data shows up as unlikeness that never levels off.
The bins of distance, and the few pairs in the far ones.
And that it is half the mean squared difference, a factor of two that goes missing.

## In maths

```text
𝒩_k = {(i, j) : i < j, ‖sᵢ − s_j‖ ∈ [kΔ, (k + 1)Δ)}, Δ = h_max / K;  γ_k = (1 / 2|𝒩_k|) Σ_{(i,j) ∈ 𝒩_k} (zᵢ − z_j)², not a number for a lag with no pair
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `positions` | ({element}, coord) | `{length}` |
| input | `values` | ({element}) | `{value}` |
| output | `semivariance` | ({lag}) | `{value}2` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `function` | `spatial_dependence` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `2*n**2` | illustrative |
| memory | `n**2` | illustrative |
| accuracy | `data_dependent` | data dependent |

## Where the bench exercised it

Caveats, not costs: selection ranks plans on the declared numbers above, and each finding holds for the world its scenario built.

| Scenario | Realism | Plan | What the bench found | Evidence |
| --- | --- | --- | --- | --- |
| `spain_mean_high_map_v1` | real truth | empirical_variogram | skill 0.01 (against_likelihood) | `evidence/geobench/spain_mean_high_map_v1.json` |

## Where it is used

- `background_covariance_from_few_pixels`, clause `estimate_background_covariance`: wrong answer (asked for invertible_covariance; it gives spatial_dependence).
- `chance_of_a_hot_year`, clause `set_high_threshold`: wrong answer (asked for quantile_of_a_sample; it gives spatial_dependence).
- `effective_resolution_of_sla_maps`, clause `resolve_map_against_held_out_tracks`: wrong answer (asked for smallest_resolved_scale; it gives spatial_dependence).
- `ensemble_covariance_of_a_column`, clause `ensemble_covariance_over_levels`: wrong answer (asked for invertible_covariance; it gives spatial_dependence).
- `error_of_a_map_where_no_station_stands`, clause `score_mean_high_map_on_unseen_blocks`: wrong answer (asked for error_on_unseen_blocks; it gives spatial_dependence).
- `estimate_annual_emissions_from_overpasses`, clause `estimate_mean_emission_rate`: wrong answer (asked for calibrated_interval; it gives spatial_dependence).
- `estimate_heat_return_period`, clause `set_high_threshold`: wrong answer (asked for quantile_of_a_sample; it gives spatial_dependence).
- `fill_cloud_gaps_sst`, clause `estimate_gap_error`: wrong answer (asked for error_where_missing; it gives spatial_dependence).
- `find_dominant_tides`, clause `estimate_sea_level_spectrum`: wrong answer (asked for variance; it gives spatial_dependence).
- `find_emission_change`, clause `estimate_baseline_flux`: wrong answer (asked for usual_level_and_spread; it gives spatial_dependence).
- `find_heatwave_events`, clause `estimate_heat_threshold`: wrong answer (asked for quantile_of_a_sample; it gives spatial_dependence).
- `how_alike_are_nearby_stations`, clause `mean_high_variogram`: admitted. It is in the plan selection chose.
- `intervals_around_a_learned_map`, clause `conformal_interval_per_cell`: wrong answer (asked for calibrated_interval; it gives spatial_dependence).
- `intervals_around_next_day_temperature`, clause `interval_around_next_day`: wrong answer (asked for calibrated_interval; it gives spatial_dependence).
- `measure_labeller_agreement`, clause `score_labeller_agreement`: wrong answer (asked for agreement_beyond_chance; it gives spatial_dependence).
- `ranks_of_an_ssh_ensemble`, clause `rank_ssh_analysis_among_members`: wrong answer (asked for rank_of_truth_uniform; it gives spatial_dependence).
- `score_heatwave_days_of_a_reconstruction`, clause `score_heatwave_detection`: wrong answer (asked for event_detection_skill; it gives spatial_dependence).
- `shared_information_at_a_mooring`, clause `estimate_shared_information`: wrong answer (asked for information_shared_by_features; it gives spatial_dependence).
- `sla_variogram_along_track`, clause `sla_variogram`: admitted. It is in the plan selection chose.
- `typical_summer_maximum_despite_glitches`, clause `typical_maximum_despite_glitches`: wrong answer (asked for usual_level_and_spread; it gives spatial_dependence).
- `validate_a_learned_map_on_unseen_regions`, clause `score_mapper_on_unseen_regions`: wrong answer (asked for error_on_unseen_blocks; it gives spatial_dependence).
- `what_the_land_tells_the_heat`, clause `information_between_land_and_heat`: wrong answer (asked for information_between_blocks; it gives spatial_dependence).

## In GeoStack

**jejjohnson/kernellib** (GeoML), read.
- [`empirical_variogram`](https://github.com/jejjohnson/kernellib/blob/85f1b946087606a6d2e0dafd5dffb2d8d623ccc9/src/kernellib/_geo/_variogram.py#L88) in `src/kernellib/_geo/_variogram.py`
- [`fit_variogram`](https://github.com/jejjohnson/kernellib/blob/85f1b946087606a6d2e0dafd5dffb2d8d623ccc9/src/kernellib/_geo/_variogram.py#L286) in `src/kernellib/_geo/_variogram.py`

## Other notations

```tex
\rEst{\Delta} = \rPar{h_\text{max}} / \rPar{K}, \text{ and } \rEst{\mathcal{N}_k} = \{ (i, j) : i < j, \Vert \rIn{\vect{s}_i} - \rIn{\vect{s}_j} \Vert \in [k \rEst{\Delta}, (k + 1) \rEst{\Delta}) \}
\rOut{\gamma_k} = \frac{1}{2 \vert \rEst{\mathcal{N}_k} \vert} \sum_{(i, j) \in \rEst{\mathcal{N}_k}} (\rIn{z_i} - \rIn{z_j})^2
```

```jax
def empirical_variogram(
    positions: Float[Array, "element coord"],
    values: Float[Array, "element"],
    *,
    max_lag: float,
    bins: int = 15,
) -> Float[Array, "lag"]:
    # every pair i < j once: N(N − 1)/2 of them are held
    first, second = jnp.triu_indices(values.size, k=1)
    offset = positions[first] - positions[second]
    distance = jnp.sqrt(einx.sum("pair [coord]", offset**2))
    # 𝒩_k: the pairs in [kΔ, (k + 1)Δ), Δ = h_max / K, the rest left out
    lag = jnp.floor(distance / (max_lag / bins)).astype(int)
    kept = lag < bins
    squared = (values[first] - values[second]) ** 2
    # γ_k = Σ (zᵢ − z_j)² / 2|𝒩_k|
    sums = jnp.bincount(lag, weights=jnp.where(kept, squared, 0.0), length=bins + 1)[
        :bins
    ]
    counts = jnp.bincount(lag, weights=kept.astype(values.dtype), length=bins + 1)[
        :bins
    ]
    semivariance = sums / (2 * counts)
    return semivariance
```

```rust
fn empirical_variogram(
    positions: ArrayView2<f64>,
    values: ArrayView1<f64>,
    max_lag: f64,
    bins: usize,
) -> Array1<f64> {
    let width = max_lag / bins as f64;
    let (mut sums, mut counts) = (vec![0.0; bins], vec![0.0; bins]);
    // every pair i < j once, in its lag bin [kΔ, (k + 1)Δ) when within h_max
    for i in 0..values.len() {
        for j in (i + 1)..values.len() {
            let distance = (&positions.row(i) - &positions.row(j))
                .mapv(|d| d * d)
                .sum()
                .sqrt();
            let lag = (distance / width) as usize;
            if lag < bins {
                sums[lag] += (values[i] - values[j]).powi(2);
                counts[lag] += 1.0;
            }
        }
    }
    // γ_k = Σ (zᵢ − z_j)² / 2|𝒩_k|
    Array1::from_shape_fn(bins, |k| sums[k] / (2.0 * counts[k]))
}
```

## Principles it rests on

- `sampling_adequacy`: A result computed from the sampled part of a field says nothing about the part that was not sampled.

## Sources

- Matheron (1963), Economic Geology 58, 1246–1266, [doi:10.2113/gsecongeo.58.8.1246](https://doi.org/10.2113/gsecongeo.58.8.1246)
