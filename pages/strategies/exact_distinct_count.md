# exact_distinct_count

Also called: hash set count, count distinct.

Verb: `aggregate`, a kind of `accumulation`.
Rung: primitive.
Layer: general.

Put every value in a hash set and count the set.

## What the name hides

Memory that grows with the number of distinct values, which is what a sketch avoids.
Spread over workers by a hash of the value, each holds and counts its share; the shuffle that sends each value to its worker is not costed.

## In maths

```text
|{ v_i : i = 1, …, n }|: sort, then count the places where a value differs from the one before it, and the first value if there is one
```

## Contract

The contract `distinct_count_of_values`, shared with [`count_distinct_sketch`](count_distinct_sketch.md).

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `values` | ({element}) | `1` |
| output | `distinct` | scalar | `1` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `cardinality` | `approximate_count` | none |
| `cardinality` | `exact_count` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `3*n` | illustrative |
| memory | `2.43*n` | measured, `numpy` notation, in `geobench/costs/second_batch.json`, timed at n from 100000 to 1.6e+07 |
| accuracy | `0.0` | derived: it counts the distinct values themselves |

## Where it is used

- `average_basin_column_over_a_decade`, clause `average_decade_xch4`: wrong answer (asked for mean_of_a_sample; it gives approximate_count, exact_count).
- `clean_a_basin_flood_mask`, clause `stitch_mask_patches`: wrong answer (asked for weighted_blend; it gives approximate_count, exact_count).
- `count_scenes_across_missions`, clause `count_distinct_scenes`: infeasible (declared memory 972.0 GB is over the platform). On `cluster_32_nodes` it is in the plan selection chose.
- `count_sources_seen`, clause `count_distinct_sources`: infeasible (declared memory 388.8 GB is over the platform). On `cluster_32_nodes` it is in the plan selection chose.
- `count_summer_maxima_by_bin`, clause `histogram_of_summer_maxima`: unbound (no binding from the clause's nouns to its contract).
- `despeckle_a_basin_mosaic`, clause `stitch_despeckled_patches`: wrong answer (asked for weighted_blend; it gives approximate_count, exact_count).
- `estimate_heat_return_period`, clause `take_annual_maximum`: wrong answer (asked for extreme_of_a_sample; it gives approximate_count, exact_count).
- `estimate_sea_level_trend`, clause `average_sea_level_by_month`: wrong answer (asked for one_value_per_group; it gives approximate_count, exact_count).
- `find_dominant_tides`, clause `combine_harmonic_pairs`: wrong answer (asked for one_value_per_group; it gives approximate_count, exact_count).
- `find_heatwave_events`, clause `summarise_heatwave`: wrong answer (asked for records_with_attributes; it gives approximate_count, exact_count).
- `group_detections_into_sources`, clause `locate_sources`: wrong answer (asked for mean_of_a_sample; it gives approximate_count, exact_count).
- `mean_of_a_forty_year_sst_archive`, clause `mean_of_the_sst_archive`: wrong answer (asked for mean_of_a_sample; it gives approximate_count, exact_count).
- `rank_facilities_by_unreported_methane`, clause `average_detected_rate`: wrong answer (asked for mean_of_a_sample; it gives approximate_count, exact_count).
- `rolling_maximum_temperature`, clause `rolling_seven_day_max`: wrong answer (asked for one_value_per_row; it gives approximate_count, exact_count).
- `smooth_buoy_temperature`, clause `running_mean_31_days`: wrong answer (asked for one_value_per_row; it gives approximate_count, exact_count).
- `track_ocean_eddies`, clause `summarise_eddy`: wrong answer (asked for records_with_attributes; it gives approximate_count, exact_count).

## In GeoStack

Searched for and not found.
Searched: The source of the libraries under references/, for "distinct", "nunique" and "unique("; the hits count unique time steps of one archive, and nothing counts distinct keys as a method.

## Other notations

```tex
\rOut{n_\text{distinct}} = \vert \{ \rIn{v_i} : i = 1, \ldots, n \} \vert = [n > 0] + \vert \{ i > 1 : \rEst{\vect{u}}_i \neq \rEst{\vect{u}}_{i-1} \} \vert, \text{ with } \rEst{\vect{u}} \text{ the values sorted}
```

```numpy
distinct = len(np.unique(values))
```

```jax
def exact_distinct_count(values: Int[Array, "element"]) -> Int[Array, ""]:
    # u, the values sorted, so that equal values sit together
    ordered = jnp.sort(values)
    # [n > 0] + |{i > 1 : u_i ≠ u_{i−1}}|, zero for no values
    distinct = jnp.sum(ordered[1:] != ordered[:-1]) + (ordered.size > 0)
    return distinct
```

```rust
fn exact_distinct_count(values: ArrayView1<i64>) -> usize {
    // u, the values sorted, so that equal values sit together
    let mut ordered = values.to_vec();
    ordered.sort_unstable();
    // [n > 0] + |{i > 1 : u_i ≠ u_{i−1}}|, zero for no values
    ordered.dedup();
    ordered.len()
}
```

## Sources

- Bitton and DeWitt (1983), Duplicate record elimination in large data files, ACM Transactions on Database Systems 8, 255–265, [doi:10.1145/319983.319987](https://doi.org/10.1145/319983.319987)
