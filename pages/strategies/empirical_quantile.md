# empirical_quantile

Also called: percentile, sample quantile.

Taught in: maths (chapter 15), visualisation (chapter 6).

Verb: `estimate_statistics`, a kind of `estimation`.
Rung: primitive.
Layer: general.

The value that a fraction q of a sample lies below.

## What the name hides

How the value is read between two sample members (linear interpolation here), and that the tail of a small sample is poorly known: the 90 % quantile of 40 values rests on four.

## In maths

```text
q̂ = x_(k) + (h − k)(x_(k+1) − x_(k)),  h = (n − 1) q,  k = ⌊h⌋, the values sorted x_(0) ≤ … ≤ x_(n−1), counted from 0 (NumPy's default)
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `values` | ({sample}) | `{value}` |
| output | `quantile` | scalar | `{value}` |

Settings: `q` = `0.9`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `quantile_of_a_sample` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `20*n` | illustrative |
| memory | `2*n` | illustrative |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `background_covariance_from_few_pixels`, clause `estimate_background_covariance`: wrong answer (asked for invertible_covariance; it gives quantile_of_a_sample).
- `chance_of_a_hot_year`, clause `set_high_threshold`: admitted. It is in the plan selection chose.
- `effective_resolution_of_sla_maps`, clause `resolve_map_against_held_out_tracks`: wrong answer (asked for smallest_resolved_scale; it gives quantile_of_a_sample).
- `ensemble_covariance_of_a_column`, clause `ensemble_covariance_over_levels`: wrong answer (asked for invertible_covariance; it gives quantile_of_a_sample).
- `error_of_a_map_where_no_station_stands`, clause `score_mean_high_map_on_unseen_blocks`: wrong answer (asked for error_on_unseen_blocks; it gives quantile_of_a_sample).
- `estimate_annual_emissions_from_overpasses`, clause `estimate_mean_emission_rate`: wrong answer (asked for calibrated_interval; it gives quantile_of_a_sample).
- `estimate_heat_return_period`, clause `set_high_threshold`: admitted. A feasible plan uses it, but a faster one was chosen.
- `fill_cloud_gaps_sst`, clause `estimate_gap_error`: wrong answer (asked for error_where_missing; it gives quantile_of_a_sample).
- `find_dominant_tides`, clause `estimate_sea_level_spectrum`: wrong answer (asked for variance; it gives quantile_of_a_sample).
- `find_emission_change`, clause `estimate_baseline_flux`: wrong answer (asked for usual_level_and_spread; it gives quantile_of_a_sample).
- `find_heatwave_events`, clause `estimate_heat_threshold`: admitted. It is in the plan selection chose.
- `how_alike_are_nearby_stations`, clause `mean_high_variogram`: wrong answer (asked for spatial_dependence; it gives quantile_of_a_sample).
- `intervals_around_a_learned_map`, clause `conformal_interval_per_cell`: wrong answer (asked for calibrated_interval; it gives quantile_of_a_sample).
- `intervals_around_next_day_temperature`, clause `interval_around_next_day`: wrong answer (asked for calibrated_interval; it gives quantile_of_a_sample).
- `measure_labeller_agreement`, clause `score_labeller_agreement`: wrong answer (asked for agreement_beyond_chance; it gives quantile_of_a_sample).
- `ranks_of_an_ssh_ensemble`, clause `rank_ssh_analysis_among_members`: wrong answer (asked for rank_of_truth_uniform; it gives quantile_of_a_sample).
- `score_heatwave_days_of_a_reconstruction`, clause `score_heatwave_detection`: wrong answer (asked for event_detection_skill; it gives quantile_of_a_sample).
- `shared_information_at_a_mooring`, clause `estimate_shared_information`: wrong answer (asked for information_shared_by_features; it gives quantile_of_a_sample).
- `sla_variogram_along_track`, clause `sla_variogram`: wrong answer (asked for spatial_dependence; it gives quantile_of_a_sample).
- `typical_summer_maximum_despite_glitches`, clause `typical_maximum_despite_glitches`: wrong answer (asked for usual_level_and_spread; it gives quantile_of_a_sample).
- `validate_a_learned_map_on_unseen_regions`, clause `score_mapper_on_unseen_regions`: wrong answer (asked for error_on_unseen_blocks; it gives quantile_of_a_sample).
- `what_the_land_tells_the_heat`, clause `information_between_land_and_heat`: wrong answer (asked for information_between_blocks; it gives quantile_of_a_sample).

## In GeoStack

**jejjohnson/pyrox** (GeoML), read.
- [`quantile_threshold`](https://github.com/jejjohnson/pyrox/blob/ef0ce2bf19f53bf4556421b607f30fcc9c36859a/packages/pyrox-xtreme/src/pyrox_xtreme/extraction/threshold.py#L43) in `packages/pyrox-xtreme/src/pyrox_xtreme/extraction/threshold.py`

How the code differs from this entry:
It takes the quantile over named dims of the whole array, so over all of time in each cell.
It has no grouping: a threshold for each day of the year needs a group-by first.

## Other notations

```tex
\rEst{h} = (n - 1) \rPar{q}, \ k = \lfloor \rEst{h} \rfloor, \text{ with } \rEst{x_{(0)}} \leq \ldots \leq \rEst{x_{(n-1)}} \text{ the } \rIn{x_i} \text{ sorted}
\rOut{\hat{q}} = \rEst{x_{(k)}} + (\rEst{h} - k)(\rEst{x_{(k+1)}} - \rEst{x_{(k)}})
```

```numpy
np.quantile(values, q)
```

```sql
SELECT percentile_cont(0.9) WITHIN GROUP (ORDER BY value) FROM sample
```

```jax
def empirical_quantile(values: Float[Array, "sample"], *, q: float) -> Float[Array, ""]:
    # x_(0) ≤ … ≤ x_(n−1)
    ordered = jnp.sort(values)
    # h = (n − 1) q, and k = ⌊h⌋, kept inside the sample
    place = (values.size - 1) * q
    below = jnp.minimum(jnp.floor(place).astype(int), values.size - 1)
    above = jnp.minimum(below + 1, values.size - 1)
    # q̂ = x_(k) + (h − k)(x_(k+1) − x_(k))
    quantile = ordered[below] + (place - below) * (ordered[above] - ordered[below])
    return quantile
```

```rust
fn empirical_quantile(values: ArrayView1<f64>, q: f64) -> f64 {
    // x_(0) ≤ … ≤ x_(n−1)
    let mut ordered = values.to_vec();
    ordered.sort_by(|a, b| a.partial_cmp(b).unwrap());
    // h = (n − 1) q, and k = ⌊h⌋, kept inside the sample
    let place = (ordered.len() - 1) as f64 * q;
    let below = (place.floor() as usize).min(ordered.len() - 1);
    let above = (below + 1).min(ordered.len() - 1);
    // q̂ = x_(k) + (h − k)(x_(k+1) − x_(k))
    ordered[below] + (place - below as f64) * (ordered[above] - ordered[below])
}
```

## Principles it rests on

- `sampling_adequacy`: A result computed from the sampled part of a field says nothing about the part that was not sampled.

## Sources

- Hyndman and Fan (1996), Sample Quantiles in Statistical Packages, The American Statistician 50, 361–365, [doi:10.1080/00031305.1996.10473566](https://doi.org/10.1080/00031305.1996.10473566)
