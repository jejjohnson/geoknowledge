# rank_histogram

Also called: Talagrand diagram, verification rank histogram.

Lives: in memory.

Sits at: evaluation metric (evaluation stack, spec tier), step calibration.

Verb: `estimate_statistics`, a kind of `estimation`.
Rung: primitive.
Layer: general.

How often the observation falls at each rank among the sorted members: flat for an ensemble drawn from the same distribution as the truth, U-shaped for one too narrow, humped for one too wide.

## What the name hides

That a flat histogram is necessary and not sufficient: an ensemble that is too wide in half the cases and too narrow in the other half can be flat.
That neighbouring cells are not independent cases, so the counts look more certain than they are.
That errors in the observation widen it into a U.

## In maths

```text
h_r = #{cases where exactly r members lie below y}, r = 0, …, E: a member equal to the observation is not below it, so a tie ranks the observation under that member
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `members` | ({element}, member) | `{value}` |
| input | `observed` | ({element}) | `{value}` |
| output | `counts` | (rank) | `1` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `distribution` | `rank_of_truth_uniform` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `n*k` | illustrative |
| memory | `n*k` | illustrative |
| accuracy | `0.0` | illustrative |

## Where it is used

- `background_covariance_from_few_pixels`, clause `estimate_background_covariance`: wrong answer (asked for invertible_covariance; it gives rank_of_truth_uniform).
- `chance_of_a_hot_year`, clause `set_high_threshold`: wrong answer (asked for quantile_of_a_sample; it gives rank_of_truth_uniform).
- `effective_resolution_of_sla_maps`, clause `resolve_map_against_held_out_tracks`: wrong answer (asked for smallest_resolved_scale; it gives rank_of_truth_uniform).
- `ensemble_covariance_of_a_column`, clause `ensemble_covariance_over_levels`: wrong answer (asked for invertible_covariance; it gives rank_of_truth_uniform).
- `error_of_a_map_where_no_station_stands`, clause `score_mean_high_map_on_unseen_blocks`: wrong answer (asked for error_on_unseen_blocks; it gives rank_of_truth_uniform).
- `estimate_annual_emissions_from_overpasses`, clause `estimate_mean_emission_rate`: wrong answer (asked for calibrated_interval; it gives rank_of_truth_uniform).
- `estimate_heat_return_period`, clause `set_high_threshold`: wrong answer (asked for quantile_of_a_sample; it gives rank_of_truth_uniform).
- `fill_cloud_gaps_sst`, clause `estimate_gap_error`: wrong answer (asked for error_where_missing; it gives rank_of_truth_uniform).
- `find_dominant_tides`, clause `estimate_sea_level_spectrum`: wrong answer (asked for variance; it gives rank_of_truth_uniform).
- `find_emission_change`, clause `estimate_baseline_flux`: wrong answer (asked for usual_level_and_spread; it gives rank_of_truth_uniform).
- `find_heatwave_events`, clause `estimate_heat_threshold`: wrong answer (asked for quantile_of_a_sample; it gives rank_of_truth_uniform).
- `how_alike_are_nearby_stations`, clause `mean_high_variogram`: wrong answer (asked for spatial_dependence; it gives rank_of_truth_uniform).
- `intervals_around_a_learned_map`, clause `conformal_interval_per_cell`: wrong answer (asked for calibrated_interval; it gives rank_of_truth_uniform).
- `intervals_around_next_day_temperature`, clause `interval_around_next_day`: wrong answer (asked for calibrated_interval; it gives rank_of_truth_uniform).
- `measure_labeller_agreement`, clause `score_labeller_agreement`: wrong answer (asked for agreement_beyond_chance; it gives rank_of_truth_uniform).
- `ranks_of_an_ssh_ensemble`, clause `rank_ssh_analysis_among_members`: admitted. It is in the plan selection chose.
- `score_heatwave_days_of_a_reconstruction`, clause `score_heatwave_detection`: wrong answer (asked for event_detection_skill; it gives rank_of_truth_uniform).
- `shared_information_at_a_mooring`, clause `estimate_shared_information`: wrong answer (asked for information_shared_by_features; it gives rank_of_truth_uniform).
- `sla_variogram_along_track`, clause `sla_variogram`: wrong answer (asked for spatial_dependence; it gives rank_of_truth_uniform).
- `typical_summer_maximum_despite_glitches`, clause `typical_maximum_despite_glitches`: wrong answer (asked for usual_level_and_spread; it gives rank_of_truth_uniform).
- `validate_a_learned_map_on_unseen_regions`, clause `score_mapper_on_unseen_regions`: wrong answer (asked for error_on_unseen_blocks; it gives rank_of_truth_uniform).
- `what_the_land_tells_the_heat`, clause `information_between_land_and_heat`: wrong answer (asked for information_between_blocks; it gives rank_of_truth_uniform).

## In GeoStack

**jejjohnson/filterax** (GeoML), read.
- [`rank_histogram`](https://github.com/jejjohnson/filterax/blob/306fc9279ef9a5e99de9ad739611e611b8d8b3cd/src/filterax/_diagnostics.py#L241) in `src/filterax/_diagnostics.py`

**jejjohnson/geotoolz** (GeoStack), read.
- [`rank_histogram`](https://github.com/jejjohnson/geotoolz/blob/d66f30608ea1e6c9394b67b78811dbf30a3e9fae/packages/xrtoolz-ops/src/xrops/metrics/_src/probabilistic.py#L114) in `packages/xrtoolz-ops/src/xrops/metrics/_src/probabilistic.py`

How the code differs from this entry:
An observation equal to members is shared over the ranks around them, so the counts are floats.

## Other notations

```tex
\rEst{r_i} = \vert \{ e : \rIn{x_i^{(e)}} < \rIn{y_i} \} \vert, \text{ and } \rOut{h_r} = \vert \{ i : \rEst{r_i} = r \} \vert
```

```numpy
counts = np.bincount((members < observed[:, None]).sum(1), minlength=k + 1)
```

```jax
def rank_histogram(members: Float[Array, "element member"], observed: Float[Array, "element"]) -> Int[Array, "rank"]:
    # r_i, the members below the observation
    rank = einx.sum("element [member]", einx.less("element member, element -> element member", members, observed))
    # h_r, the cases of each rank, r = 0 … E
    counts = jnp.bincount(rank, length=members.shape[1] + 1)
    return counts
```

```rust
fn rank_histogram(members: ArrayView2<f64>, observed: ArrayView1<f64>) -> Array1<usize> {
    let mut counts = Array1::zeros(members.ncols() + 1);
    for (row, &y) in members.rows().into_iter().zip(observed) {
        // r_i, the members below the observation
        counts[row.iter().filter(|&&x| x < y).count()] += 1;
    }
    counts
}
```

## Principles it rests on

- `under_dispersion`: An ensemble that leaves out sources of error spreads less than its error, so intervals read from it are too narrow.

## Sources

- Hamill (2001), Mon. Weather Rev. 129, 550–560, [doi:10.1175/1520-0493(2001)129<0550:IORHFV>2.0.CO;2](https://doi.org/10.1175/1520-0493%282001%29129%3C0550%3AIORHFV%3E2.0.CO%3B2)
