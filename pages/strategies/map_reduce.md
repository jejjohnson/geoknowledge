# map_reduce

Also called: fold, streaming aggregation.

Taught in: orchestration (chapter 9), orchestration (chapter 3), algorithms (chapter 24).

Lives: in memory, distributed.

Verb: `aggregate`, a kind of `accumulation`.
Rung: algorithm.
Layer: general.

Apply one function to every piece of a dataset, then combine the results two at a time; with one worker it is a single pass that keeps a running summary.

## What the name hides

That the combining step must give the same answer in any grouping and any order: sums and maxima do, means and medians do not unless they are carried as their parts.
And that one oversized key sends most of the work to one worker.
In one pass, only summaries that can be updated piece by piece qualify; a median or a quantile needs a sketch, and then gives an estimate.

## In maths

```text
y = ⊕_p f(x_p), with ⊕ associative and commutative and e its identity, f applied to every piece and the results combined two at a time
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `pieces` | ({piece}, {element}) | `{value}` |
| output | `combined` | scalar | `{value}` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `same_in_any_order` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `n*F` | illustrative |
| memory | `B` | illustrative |
| accuracy | `0.0` | illustrative |

## Where it is used

A step of [`distributed_mean`](distributed_mean.md).

- `average_basin_column_over_a_decade`, clause `average_decade_xch4`: wrong answer (asked for mean_of_a_sample; it gives same_in_any_order).
- `clean_a_basin_flood_mask`, clause `stitch_mask_patches`: wrong answer (asked for weighted_blend; it gives same_in_any_order).
- `count_scenes_across_missions`, clause `count_distinct_scenes`: wrong answer (asked for approximate_count; it gives same_in_any_order).
- `count_sources_seen`, clause `count_distinct_sources`: wrong answer (asked for approximate_count; it gives same_in_any_order).
- `count_summer_maxima_by_bin`, clause `histogram_of_summer_maxima`: wrong answer (asked for exact_count; it gives same_in_any_order).
- `despeckle_a_basin_mosaic`, clause `stitch_despeckled_patches`: wrong answer (asked for weighted_blend; it gives same_in_any_order).
- `estimate_heat_return_period`, clause `take_annual_maximum`: wrong answer (asked for extreme_of_a_sample; it gives same_in_any_order).
- `estimate_sea_level_trend`, clause `average_sea_level_by_month`: wrong answer (asked for one_value_per_group; it gives same_in_any_order).
- `find_dominant_tides`, clause `combine_harmonic_pairs`: wrong answer (asked for one_value_per_group; it gives same_in_any_order).
- `find_heatwave_events`, clause `summarise_heatwave`: wrong answer (asked for records_with_attributes; it gives same_in_any_order).
- `group_detections_into_sources`, clause `locate_sources`: wrong answer (asked for mean_of_a_sample; it gives same_in_any_order).
- `mean_of_a_forty_year_sst_archive`, clause `mean_of_the_sst_archive`: wrong answer (asked for mean_of_a_sample; it gives same_in_any_order).
- `rank_facilities_by_unreported_methane`, clause `average_detected_rate`: wrong answer (asked for mean_of_a_sample; it gives same_in_any_order).
- `rolling_maximum_temperature`, clause `rolling_seven_day_max`: wrong answer (asked for one_value_per_row; it gives same_in_any_order).
- `smooth_buoy_temperature`, clause `running_mean_31_days`: wrong answer (asked for one_value_per_row; it gives same_in_any_order).
- `track_ocean_eddies`, clause `summarise_eddy`: wrong answer (asked for records_with_attributes; it gives same_in_any_order).

## In GeoStack

**jejjohnson/pipekit** (Core), read.
- [`Fold`](https://github.com/jejjohnson/pipekit/blob/b2f3043b25388484aac58bde956f8eb982ccdf2d/packages/pipekit-ops/src/pipekit_ops/execution/_map.py#L692) in `packages/pipekit-ops/src/pipekit_ops/execution/_map.py`
- [`Map`](https://github.com/jejjohnson/pipekit/blob/b2f3043b25388484aac58bde956f8eb982ccdf2d/packages/pipekit-ops/src/pipekit_ops/execution/_map.py#L254) in `packages/pipekit-ops/src/pipekit_ops/execution/_map.py`
- [`Reduce`](https://github.com/jejjohnson/pipekit/blob/b2f3043b25388484aac58bde956f8eb982ccdf2d/packages/pipekit-ops/src/pipekit_ops/operators/_seq.py#L163) in `packages/pipekit-ops/src/pipekit_ops/operators/_seq.py`

## Other notations

```tex
\rOut{y} = \rPar{e} \rPar{\oplus} \rPar{f}(\rIn{\vect{x}_1}) \rPar{\oplus} \ldots \rPar{\oplus} \rPar{f}(\rIn{\vect{x}_B}), \text{ in any grouping and any order}
```

```python
combined = functools.reduce(combine, map(apply, pieces))
```

```jax
def map_reduce(
    pieces: Float[Array, "piece element"],
    *,
    apply: Callable[[Float[Array, "element"]], Float[Array, ""]],
    combine: Callable[[Float[Array, ""], Float[Array, ""]], Float[Array, ""]],
    identity: float,
) -> Float[Array, ""]:
    # f(x_p) for every piece
    mapped = jax.vmap(apply)(pieces)
    # y = e ⊕ f(x_1) ⊕ … ⊕ f(x_B), combined two at a time
    combined = jax.lax.reduce(mapped, jnp.asarray(identity, mapped.dtype), combine, (0,))
    return combined
```

```rust
fn map_reduce(
    pieces: ArrayView2<f64>,
    apply: impl Fn(ArrayView1<f64>) -> f64,
    combine: impl Fn(f64, f64) -> f64,
    identity: f64,
) -> f64 {
    // y = e ⊕ f(x_1) ⊕ … ⊕ f(x_B): f on every piece, combined two at a time
    pieces.rows().into_iter().map(apply).fold(identity, combine)
}
```

## Sources

- Dean and Ghemawat (2008), Commun. ACM 51, 107–113, [doi:10.1145/1327452.1327492](https://doi.org/10.1145/1327452.1327492)
