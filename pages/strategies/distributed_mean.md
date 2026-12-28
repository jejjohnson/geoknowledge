# distributed_mean

Also called: mean by map and reduce.

Lives: distributed.

The same method as [`sample_mean`](sample_mean.md), at another scale.

Verb: `aggregate`, a kind of `accumulation`.
Rung: algorithm.
Layer: general.

A mean over more values than fit in memory: each worker reads its files and returns a sum and a count, and the pairs are added in any order.

## What the name hides

That the partial results combine in any order, which a sum and a count do and a median does not.
Floating-point sums in a different order give slightly different answers.

## Steps

The name stands for these steps, joined by `for_each`.

|  | Step | Verb | What it does |
| --- | --- | --- | --- |
| 1 | [`map_reduce`](map_reduce.md) | `aggregate` | Apply one function to every piece of a dataset, then combine the results two at a time; with one worker it is a single pass that keeps a running summary. |

## In maths

```text
x̄ = (Σ_p S_p) / (Σ_p n_p),  S_p, n_p the sum and count of piece p
```

## Contract

The contract `mean_of_samples`, shared with [`sample_mean`](sample_mean.md).

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `values` | ({sample}) | `{value}` |
| output | `mean` | scalar | `{value}` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `mean_of_a_sample` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `6.55*n + 271000*(n/B)` | measured, `dask` notation, in `geobench/costs/fourth_batch.json`, timed at B from 10000 to 1e+06, n from 4e+06 to 4e+07 |
| memory | `B` | derived: one block of B values on each worker |
| accuracy | `0.0` | derived: no error of method: a sum of the blocks' sums and a division, exact but for rounding of order n u at worst (Higham (2002), Accuracy and Stability of Numerical Algorithms, 2nd ed., ch. 4), which the claim leaves out |

## Where it is used

- `average_basin_column_over_a_decade`, clause `average_decade_xch4`: admitted. It is in the plan selection chose.
- `clean_a_basin_flood_mask`, clause `stitch_mask_patches`: wrong answer (asked for weighted_blend; it gives mean_of_a_sample).
- `count_scenes_across_missions`, clause `count_distinct_scenes`: wrong answer (asked for approximate_count; it gives mean_of_a_sample).
- `count_sources_seen`, clause `count_distinct_sources`: wrong answer (asked for approximate_count; it gives mean_of_a_sample).
- `count_summer_maxima_by_bin`, clause `histogram_of_summer_maxima`: wrong answer (asked for exact_count; it gives mean_of_a_sample).
- `despeckle_a_basin_mosaic`, clause `stitch_despeckled_patches`: wrong answer (asked for weighted_blend; it gives mean_of_a_sample).
- `estimate_heat_return_period`, clause `take_annual_maximum`: wrong answer (asked for extreme_of_a_sample; it gives mean_of_a_sample).
- `estimate_sea_level_trend`, clause `average_sea_level_by_month`: wrong answer (asked for one_value_per_group; it gives mean_of_a_sample).
- `find_dominant_tides`, clause `combine_harmonic_pairs`: wrong answer (asked for one_value_per_group; it gives mean_of_a_sample).
- `find_heatwave_events`, clause `summarise_heatwave`: wrong answer (asked for records_with_attributes; it gives mean_of_a_sample).
- `group_detections_into_sources`, clause `locate_sources`: unbound (no binding from the clause's nouns to its contract).
- `mean_of_a_forty_year_sst_archive`, clause `mean_of_the_sst_archive`: admitted. It is in the plan selection chose.
- `rank_facilities_by_unreported_methane`, clause `average_detected_rate`: unbound (no binding from the clause's nouns to its contract).
- `rolling_maximum_temperature`, clause `rolling_seven_day_max`: wrong answer (asked for one_value_per_row; it gives mean_of_a_sample).
- `smooth_buoy_temperature`, clause `running_mean_31_days`: wrong answer (asked for one_value_per_row; it gives mean_of_a_sample).
- `track_ocean_eddies`, clause `summarise_eddy`: wrong answer (asked for records_with_attributes; it gives mean_of_a_sample).

## In GeoStack

**jejjohnson/pipekit** (GeoStack), read.
- [`Map`](https://github.com/jejjohnson/pipekit/blob/b2f3043b25388484aac58bde956f8eb982ccdf2d/packages/pipekit-ops/src/pipekit_ops/execution/_map.py#L254) in `packages/pipekit-ops/src/pipekit_ops/execution/_map.py`
- [`Fold`](https://github.com/jejjohnson/pipekit/blob/b2f3043b25388484aac58bde956f8eb982ccdf2d/packages/pipekit-ops/src/pipekit_ops/execution/_map.py#L692) in `packages/pipekit-ops/src/pipekit_ops/execution/_map.py`

How the code differs from this entry:
A general map over pieces and a fold of their results; the sum and the count that make a mean are the caller's operators.

## Other notations

```tex
\rEst{S_p} = \sum_{i \in \text{piece } p} \rIn{x_i}, \text{ and } \rEst{n_p} = \vert \text{piece } p \vert, \text{ pieces of } \rPar{B}
\rOut{\bar{x}} = \frac{\sum_p \rEst{S_p}}{\sum_p \rEst{n_p}}
```

```dask
mean = da.from_array(values, chunks=B).sum().compute() / values.size
```

```jax
def distributed_mean(values: Float[Array, "sample"], *, piece: int) -> Float[Array, ""]:
    # the pieces, the last padded with zeros that count for nothing
    padding = -values.size % piece
    pieces = einx.rearrange("(p b) -> p b", jnp.pad(values, (0, padding)), b=piece)
    counted = einx.rearrange(
        "(p b) -> p b", jnp.arange(values.size + padding) < values.size, b=piece
    )
    # S_p and n_p, each worked out where its piece lives
    sums = einx.sum("p [b]", pieces)
    counts = einx.sum("p [b]", counted)
    # x̄ = Σ_p S_p / Σ_p n_p
    mean = jnp.sum(sums) / jnp.sum(counts)
    return mean
```

```rust
fn distributed_mean(values: ArrayView1<f64>, piece: usize) -> f64 {
    // S_p and n_p, each worked out where its piece lives
    let parts: Vec<(f64, usize)> = values
        .axis_chunks_iter(Axis(0), piece)
        .map(|chunk| (chunk.sum(), chunk.len()))
        .collect();
    // x̄ = Σ_p S_p / Σ_p n_p
    let (total, count) = parts
        .iter()
        .fold((0.0, 0), |(s, n), &(sp, np)| (s + sp, n + np));
    total / count as f64
}
```

## Sources

- Dean and Ghemawat (2008), MapReduce: simplified data processing on large clusters, Communications of the ACM 51, 107–113, [doi:10.1145/1327452.1327492](https://doi.org/10.1145/1327452.1327492)
- Gray et al. (1997), Data Cube: A Relational Aggregation Operator Generalizing Group-By, Cross-Tab, and Sub-Totals, Data Mining and Knowledge Discovery 1, 29–53, [doi:10.1023/A:1009726021843](https://doi.org/10.1023/A%3A1009726021843) (a mean rebuilt from partial sums and counts)
