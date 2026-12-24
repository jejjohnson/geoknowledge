# critical_success_index

Also called: CSI, threat score.

Lives: in memory.

Sits at: evaluation metric (evaluation stack, spec tier), step error.

Verb: `estimate_statistics`, a kind of `estimation`.
Rung: primitive.
Layer: general.

The share of the events either the forecast or the observation has that both have: hits over hits, misses and false alarms, leaving out the cases where neither has one.

## What the name hides

Chance: a forecast that flags many cells hits many events by luck, and the score rewards it, so it is a fair score only when the events are rare.
That it ignores where a miss falls: an event forecast one cell away counts as a miss and a false alarm.

## In maths

```text
CSI = a / (a + b + c),  a hits, b false alarms, c misses
```

## Contract

The contract `score_of_a_yes_no_forecast`, shared with [`equitable_threat_score`](equitable_threat_score.md).

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `forecast` | ({sample}) | `1` |
| input | `observed` | ({sample}) | `1` |
| output | `score` | scalar | `1` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `event_detection_skill` | `chance_agreement_negligible` = True |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `n` | illustrative |
| memory | `n` | illustrative |
| accuracy | `0.0` | illustrative |

## Where it is used

- `background_covariance_from_few_pixels`, clause `estimate_background_covariance`: wrong answer (asked for invertible_covariance; it gives event_detection_skill).
- `chance_of_a_hot_year`, clause `set_high_threshold`: wrong answer (asked for quantile_of_a_sample; it gives event_detection_skill).
- `effective_resolution_of_sla_maps`, clause `resolve_map_against_held_out_tracks`: wrong answer (asked for smallest_resolved_scale; it gives event_detection_skill).
- `ensemble_covariance_of_a_column`, clause `ensemble_covariance_over_levels`: wrong answer (asked for invertible_covariance; it gives event_detection_skill).
- `error_of_a_map_where_no_station_stands`, clause `score_mean_high_map_on_unseen_blocks`: wrong answer (asked for error_on_unseen_blocks; it gives event_detection_skill).
- `estimate_annual_emissions_from_overpasses`, clause `estimate_mean_emission_rate`: wrong answer (asked for calibrated_interval; it gives event_detection_skill).
- `estimate_heat_return_period`, clause `set_high_threshold`: wrong answer (asked for quantile_of_a_sample; it gives event_detection_skill).
- `fill_cloud_gaps_sst`, clause `estimate_gap_error`: wrong answer (asked for error_where_missing; it gives event_detection_skill).
- `find_dominant_tides`, clause `estimate_sea_level_spectrum`: wrong answer (asked for variance; it gives event_detection_skill).
- `find_emission_change`, clause `estimate_baseline_flux`: wrong answer (asked for usual_level_and_spread; it gives event_detection_skill).
- `find_heatwave_events`, clause `estimate_heat_threshold`: wrong answer (asked for quantile_of_a_sample; it gives event_detection_skill).
- `how_alike_are_nearby_stations`, clause `mean_high_variogram`: wrong answer (asked for spatial_dependence; it gives event_detection_skill).
- `intervals_around_a_learned_map`, clause `conformal_interval_per_cell`: wrong answer (asked for calibrated_interval; it gives event_detection_skill).
- `intervals_around_next_day_temperature`, clause `interval_around_next_day`: wrong answer (asked for calibrated_interval; it gives event_detection_skill).
- `measure_labeller_agreement`, clause `score_labeller_agreement`: wrong answer (asked for agreement_beyond_chance; it gives event_detection_skill).
- `ranks_of_an_ssh_ensemble`, clause `rank_ssh_analysis_among_members`: wrong answer (asked for rank_of_truth_uniform; it gives event_detection_skill).
- `score_heatwave_days_of_a_reconstruction`, clause `score_heatwave_detection`: wrong answer (needs chance_agreement_negligible = True; declared False).
- `shared_information_at_a_mooring`, clause `estimate_shared_information`: wrong answer (asked for information_shared_by_features; it gives event_detection_skill).
- `sla_variogram_along_track`, clause `sla_variogram`: wrong answer (asked for spatial_dependence; it gives event_detection_skill).
- `typical_summer_maximum_despite_glitches`, clause `typical_maximum_despite_glitches`: wrong answer (asked for usual_level_and_spread; it gives event_detection_skill).
- `validate_a_learned_map_on_unseen_regions`, clause `score_mapper_on_unseen_regions`: wrong answer (asked for error_on_unseen_blocks; it gives event_detection_skill).
- `what_the_land_tells_the_heat`, clause `information_between_land_and_heat`: wrong answer (asked for information_between_blocks; it gives event_detection_skill).

## In GeoStack

**jejjohnson/geotoolz** (GeoStack), read.
- [`CriticalSuccessIndex`](https://github.com/jejjohnson/geotoolz/blob/d66f30608ea1e6c9394b67b78811dbf30a3e9fae/packages/xrtoolz-ops/src/xrops/metrics/_src/object.py#L188) in `packages/xrtoolz-ops/src/xrops/metrics/_src/object.py`

How the code differs from this entry:
An operator over two fields, which counts the contingency table of events (cells over a threshold, or matched objects) before taking a / (a + b + c).

## Other notations

```tex
\rEst{a} = \sum_i \rIn{f_i} \rIn{o_i}, \ \rEst{b} = \sum_i \rIn{f_i} (1 - \rIn{o_i}), \ \rEst{c} = \sum_i (1 - \rIn{f_i}) \rIn{o_i}
\rOut{s} = \frac{\rEst{a}}{\rEst{a} + \rEst{b} + \rEst{c}}
```

```numpy
score = (forecast & observed).sum() / (forecast | observed).sum()
```

```jax
def critical_success_index(forecast: Bool[Array, "sample"], observed: Bool[Array, "sample"]) -> Float[Array, ""]:
    # a, the hits, and a + b + c, the cases forecast or observed
    hits = jnp.sum(forecast & observed)
    either = jnp.sum(forecast | observed)
    # CSI = a / (a + b + c)
    score = hits / either
    return score
```

```rust
fn critical_success_index(forecast: ArrayView1<bool>, observed: ArrayView1<bool>) -> f64 {
    // a, the hits, and a + b + c, the cases forecast or observed
    let hits = forecast.iter().zip(observed).filter(|&(&f, &o)| f && o).count();
    let either = forecast.iter().zip(observed).filter(|&(&f, &o)| f || o).count();
    // CSI = a / (a + b + c)
    hits as f64 / either as f64
}
```

## Principles it rests on

- `chance_agreement`: Two raters who label at random still agree often when one label is common, so agreement means something only beyond what chance gives.
- `double_penalty`: A sharp feature placed slightly in the wrong place is penalised twice by a pointwise error, once where it is and once where it should have been, so a pointwise score prefers a smooth answer to a realistic one.

## Sources

- Schaefer (1990), Weather and Forecasting 5, 570–575, [doi:10.1175/1520-0434(1990)005<0570:TCSIAA>2.0.CO;2](https://doi.org/10.1175/1520-0434%281990%29005%3C0570%3ATCSIAA%3E2.0.CO%3B2)
- Alvera-Azcárate et al. (2026), EGUsphere, [doi:10.5194/egusphere-2026-7469](https://doi.org/10.5194/egusphere-2026-7469)
