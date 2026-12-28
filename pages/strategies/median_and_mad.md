# median_and_mad

Also called: robust location and scale, median absolute deviation.

Lives: in memory.

Verb: `estimate_statistics`, a kind of `estimation`.
Rung: primitive.
Layer: general.

The middle value of a sample, and a spread taken from the middle of the distances to it, which a few extreme members cannot move.

## What the name hides

The factor 1.4826, which makes the spread equal the standard deviation only for a Gaussian sample.
That half of the sample has to be ordinary: more extreme members than that and the middle is one of them.
And that it needs the whole sample at once, where a mean can be kept up to date one member at a time.

## In maths

```text
m = median(x);  s = 1.4826 · median|x − m|;  variance = s²
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `values` | ({element}) | `{value}` |
| output | `centre` | scalar | `{value}` |
| output | `variance` | scalar | `{value}2` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `usual_level_and_spread` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `40*n` | illustrative |
| memory | `2*n` | illustrative |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `background_covariance_from_few_pixels`, clause `estimate_background_covariance`: wrong answer (asked for invertible_covariance; it gives usual_level_and_spread).
- `chance_of_a_hot_year`, clause `set_high_threshold`: wrong answer (asked for quantile_of_a_sample; it gives usual_level_and_spread).
- `effective_resolution_of_sla_maps`, clause `resolve_map_against_held_out_tracks`: wrong answer (asked for smallest_resolved_scale; it gives usual_level_and_spread).
- `ensemble_covariance_of_a_column`, clause `ensemble_covariance_over_levels`: wrong answer (asked for invertible_covariance; it gives usual_level_and_spread).
- `error_of_a_map_where_no_station_stands`, clause `score_mean_high_map_on_unseen_blocks`: wrong answer (asked for error_on_unseen_blocks; it gives usual_level_and_spread).
- `estimate_annual_emissions_from_overpasses`, clause `estimate_mean_emission_rate`: wrong answer (asked for calibrated_interval; it gives usual_level_and_spread).
- `estimate_heat_return_period`, clause `set_high_threshold`: wrong answer (asked for quantile_of_a_sample; it gives usual_level_and_spread).
- `fill_cloud_gaps_sst`, clause `estimate_gap_error`: wrong answer (asked for error_where_missing; it gives usual_level_and_spread).
- `find_dominant_tides`, clause `estimate_sea_level_spectrum`: wrong answer (asked for variance; it gives usual_level_and_spread).
- `find_emission_change`, clause `estimate_baseline_flux`: admitted. It is in the plan selection chose.
- `find_heatwave_events`, clause `estimate_heat_threshold`: wrong answer (asked for quantile_of_a_sample; it gives usual_level_and_spread).
- `how_alike_are_nearby_stations`, clause `mean_high_variogram`: wrong answer (asked for spatial_dependence; it gives usual_level_and_spread).
- `intervals_around_a_learned_map`, clause `conformal_interval_per_cell`: wrong answer (asked for calibrated_interval; it gives usual_level_and_spread).
- `intervals_around_next_day_temperature`, clause `interval_around_next_day`: wrong answer (asked for calibrated_interval; it gives usual_level_and_spread).
- `measure_labeller_agreement`, clause `score_labeller_agreement`: wrong answer (asked for agreement_beyond_chance; it gives usual_level_and_spread).
- `ranks_of_an_ssh_ensemble`, clause `rank_ssh_analysis_among_members`: wrong answer (asked for rank_of_truth_uniform; it gives usual_level_and_spread).
- `score_heatwave_days_of_a_reconstruction`, clause `score_heatwave_detection`: wrong answer (asked for event_detection_skill; it gives usual_level_and_spread).
- `shared_information_at_a_mooring`, clause `estimate_shared_information`: wrong answer (asked for information_shared_by_features; it gives usual_level_and_spread).
- `sla_variogram_along_track`, clause `sla_variogram`: wrong answer (asked for spatial_dependence; it gives usual_level_and_spread).
- `typical_summer_maximum_despite_glitches`, clause `typical_maximum_despite_glitches`: admitted. It is in the plan selection chose.
- `validate_a_learned_map_on_unseen_regions`, clause `score_mapper_on_unseen_regions`: wrong answer (asked for error_on_unseen_blocks; it gives usual_level_and_spread).
- `what_the_land_tells_the_heat`, clause `information_between_land_and_heat`: wrong answer (asked for information_between_blocks; it gives usual_level_and_spread).

## In GeoStack

**jejjohnson/radtrax** (GeoModels), read.
- [`estimate_mean`](https://github.com/jejjohnson/radtrax/blob/8c49ff1da9b6603a3075e43f51f83ff84dd49b62/src/radtrax/retrieval/matched_filter/background.py#L62) in `src/radtrax/retrieval/matched_filter/background.py`
- [`_huber_mean`](https://github.com/jejjohnson/radtrax/blob/8c49ff1da9b6603a3075e43f51f83ff84dd49b62/src/radtrax/retrieval/matched_filter/background.py#L110) in `src/radtrax/retrieval/matched_filter/background.py`

How the code differs from this entry:
It works per band of a cube.
The median is one of four choices of background mean, and the scaled median deviation only starts a Huber mean: no variance is returned.

## Other notations

```tex
\rOut{m} = \op{median}_i \rIn{x_i}
\rEst{s} = 1.4826 \op{median}_i \vert \rIn{x_i} - \rOut{m} \vert, \text{ and } \rOut{s^2} = \rEst{s}^2
```

```numpy
centre = np.median(values)
variance = (1.4826 * np.median(np.abs(values - centre))) ** 2
```

```scipy
stats.median_abs_deviation(values, scale='normal')
```

```jax
def median_and_mad(
    values: Float[Array, "element"],
) -> tuple[Float[Array, ""], Float[Array, ""]]:
    # m = median(x)
    centre = jnp.median(values)
    # s = 1.4826 median|x − m|, 1/Φ⁻¹(3/4) making it σ for normal data
    spread = 1.4826 * jnp.median(jnp.abs(values - centre))
    return centre, spread**2
```

```rust
fn median_and_mad(values: ArrayView1<f64>) -> (f64, f64) {
    let median = |mut sample: Vec<f64>| {
        sample.sort_by(|a, b| a.partial_cmp(b).unwrap());
        let middle = sample.len() / 2;
        if sample.len() % 2 == 0 {
            (sample[middle - 1] + sample[middle]) / 2.0
        } else {
            sample[middle]
        }
    };
    // m = median(x)
    let centre = median(values.to_vec());
    // s = 1.4826 median|x − m|, 1/Φ⁻¹(3/4) making it σ for normal data
    let spread = 1.4826 * median(values.iter().map(|v| (v - centre).abs()).collect());
    (centre, spread * spread)
}
```

## Principles it rests on

- `sampling_adequacy`: A result computed from the sampled part of a field says nothing about the part that was not sampled.

## Sources

- Hampel (1974), J. Am. Stat. Assoc. 69, 383–393, [doi:10.1080/01621459.1974.10482962](https://doi.org/10.1080/01621459.1974.10482962)
