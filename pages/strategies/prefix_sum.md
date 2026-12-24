# prefix_sum

Also called: cumulative sum, running total.

Taught in: algorithms (chapter 12).

Lives: in memory, at rest.

Verb: `aggregate`, a kind of `accumulation`.
Rung: primitive.
Layer: general.

The running total of a sequence: each output is the sum of everything up to it.

## What the name hides

That any window total is then one subtraction, which is the reason to build it.
And that the totals grow, so small values added late are lost to rounding in floats.

## In maths

```text
S_i = Σ_{j ≤ i} x_j
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `values` | ({element}) | `{value}` |
| output | `running_total` | ({element}) | `{value}` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `total_so_far` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `n` | illustrative |
| memory | `n` | illustrative |
| accuracy | `0.0` | illustrative |

## Where it is used

A step of [`running_window_by_prefix_sums`](running_window_by_prefix_sums.md).

- `average_basin_column_over_a_decade`, clause `average_decade_xch4`: wrong answer (asked for mean_of_a_sample; it gives total_so_far).
- `clean_a_basin_flood_mask`, clause `stitch_mask_patches`: wrong answer (asked for weighted_blend; it gives total_so_far).
- `count_scenes_across_missions`, clause `count_distinct_scenes`: wrong answer (asked for approximate_count; it gives total_so_far).
- `count_sources_seen`, clause `count_distinct_sources`: wrong answer (asked for approximate_count; it gives total_so_far).
- `count_summer_maxima_by_bin`, clause `histogram_of_summer_maxima`: wrong answer (asked for exact_count; it gives total_so_far).
- `despeckle_a_basin_mosaic`, clause `stitch_despeckled_patches`: wrong answer (asked for weighted_blend; it gives total_so_far).
- `estimate_heat_return_period`, clause `take_annual_maximum`: wrong answer (asked for extreme_of_a_sample; it gives total_so_far).
- `estimate_sea_level_trend`, clause `average_sea_level_by_month`: wrong answer (asked for one_value_per_group; it gives total_so_far).
- `find_dominant_tides`, clause `combine_harmonic_pairs`: wrong answer (asked for one_value_per_group; it gives total_so_far).
- `find_heatwave_events`, clause `summarise_heatwave`: wrong answer (asked for records_with_attributes; it gives total_so_far).
- `group_detections_into_sources`, clause `locate_sources`: wrong answer (asked for mean_of_a_sample; it gives total_so_far).
- `mean_of_a_forty_year_sst_archive`, clause `mean_of_the_sst_archive`: wrong answer (asked for mean_of_a_sample; it gives total_so_far).
- `rank_facilities_by_unreported_methane`, clause `average_detected_rate`: wrong answer (asked for mean_of_a_sample; it gives total_so_far).
- `rolling_maximum_temperature`, clause `rolling_seven_day_max`: wrong answer (asked for one_value_per_row; it gives total_so_far).
- `smooth_buoy_temperature`, clause `running_mean_31_days`: wrong answer (asked for one_value_per_row; it gives total_so_far).
- `track_ocean_eddies`, clause `summarise_eddy`: wrong answer (asked for records_with_attributes; it gives total_so_far).

## In GeoStack

**jejjohnson/integrix** (Core), read.
- [`cumulative`](https://github.com/jejjohnson/integrix/blob/8fe9a486f93dd6e439ed2d5d6af72b279b5304bc/src/integrix/_src/scan/_cumulative.py#L27) in `src/integrix/_src/scan/_cumulative.py`

How the code differs from this entry:
It is the running trapezoid integral, not the plain sum.

**jejjohnson/pipekit** (Core), read.
- [`cumreduce`](https://github.com/jejjohnson/pipekit/blob/b2f3043b25388484aac58bde956f8eb982ccdf2d/packages/pipekit-array/src/pipekit_array/named/_reduce.py#L140) in `packages/pipekit-array/src/pipekit_array/named/_reduce.py`

How the code differs from this entry:
It takes any cumulative function by name, along a named dim.

## Other notations

```tex
\rOut{S_i} = \sum_{j \leq i} \rIn{x_j}, \text{ by the parallel scan: sums of pairs, then of pairs of pairs, in } \lceil \log_2 n \rceil \text{ rounds}
```

```numpy
np.cumsum(values)
```

```sql
SELECT sum(value) OVER (ORDER BY t) FROM series
```

```jax
def prefix_sum(values: Float[Array, "element"]) -> Float[Array, "element"]:
    # S_i = Σ_{j ≤ i} x_j, as a parallel scan of additions
    running_total = jax.lax.associative_scan(jnp.add, values)
    return running_total
```

```rust
fn prefix_sum(values: ArrayView1<f64>) -> Array1<f64> {
    // S_i = S_{i−1} + x_i
    let mut total = 0.0;
    values.mapv(|value| {
        total += value;
        total
    })
}
```

## Sources

- Ladner and Fischer (1980), Parallel Prefix Computation, Journal of the ACM 27, 831–838, [doi:10.1145/322217.322232](https://doi.org/10.1145/322217.322232)
