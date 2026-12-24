# window_aggregate

Taught in: databases (chapter 13).

Lives: in memory, at rest.

Verb: `aggregate`, a kind of `accumulation`.
Rung: primitive.
Layer: general.

For each row, reduce the rows near it in some order, and keep every row.

## What the name hides

The frame: which rows count as near, by number of rows or by distance in the key, and whether the current row is among them.
Where the series has gaps, a frame of seven rows is not seven days.

## In maths

```text
w_i = ⊕_{j ∈ W(i)} x_j, ⊕ a sum, mean, maximum or minimum, over the frame W(i): the w rows ending h after row i, cut at both ends, h = ⌊(w − 1)/2⌋ when centred, else 0; each frame reduced afresh
```

## Contract

The contract `windowed_reduction`, shared with [`running_window_by_prefix_sums`](running_window_by_prefix_sums.md).

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `values` | ({element}) | `{value}` |
| output | `reduced` | ({element}) | `{value}` |

Settings: `frame` = `7 days`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `one_value_per_row` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `13.6*n + 0.126*(n*w)` | measured, `numpy` notation, in `geobench/costs/first_batch.json`, timed at n from 10000 to 100000, w from 7 to 101 |
| memory | `2.01*n` | measured, `numpy` notation, in `geobench/costs/first_batch.json`, timed at n from 10000 to 100000 |
| accuracy | `0.0` | derived: no error of method: each mean is a sum of w values and a division, exact but for rounding of order w u (Higham (2002), Accuracy and Stability of Numerical Algorithms, 2nd ed., ch. 4), which the claim leaves out |

## Where it is used

- `average_basin_column_over_a_decade`, clause `average_decade_xch4`: wrong answer (asked for mean_of_a_sample; it gives one_value_per_row).
- `clean_a_basin_flood_mask`, clause `stitch_mask_patches`: wrong answer (asked for weighted_blend; it gives one_value_per_row).
- `count_scenes_across_missions`, clause `count_distinct_scenes`: wrong answer (asked for approximate_count; it gives one_value_per_row).
- `count_sources_seen`, clause `count_distinct_sources`: wrong answer (asked for approximate_count; it gives one_value_per_row).
- `count_summer_maxima_by_bin`, clause `histogram_of_summer_maxima`: wrong answer (asked for exact_count; it gives one_value_per_row).
- `despeckle_a_basin_mosaic`, clause `stitch_despeckled_patches`: wrong answer (asked for weighted_blend; it gives one_value_per_row).
- `estimate_heat_return_period`, clause `take_annual_maximum`: wrong answer (asked for extreme_of_a_sample; it gives one_value_per_row).
- `estimate_sea_level_trend`, clause `average_sea_level_by_month`: wrong answer (asked for one_value_per_group; it gives one_value_per_row).
- `find_dominant_tides`, clause `combine_harmonic_pairs`: wrong answer (asked for one_value_per_group; it gives one_value_per_row).
- `find_heatwave_events`, clause `summarise_heatwave`: wrong answer (asked for records_with_attributes; it gives one_value_per_row).
- `group_detections_into_sources`, clause `locate_sources`: wrong answer (asked for mean_of_a_sample; it gives one_value_per_row).
- `mean_of_a_forty_year_sst_archive`, clause `mean_of_the_sst_archive`: wrong answer (asked for mean_of_a_sample; it gives one_value_per_row).
- `rank_facilities_by_unreported_methane`, clause `average_detected_rate`: wrong answer (asked for mean_of_a_sample; it gives one_value_per_row).
- `rolling_maximum_temperature`, clause `rolling_seven_day_max`: admitted. It is in the plan selection chose.
- `smooth_buoy_temperature`, clause `running_mean_31_days`: admitted. A feasible plan uses it, but a faster one was chosen.
- `track_ocean_eddies`, clause `summarise_eddy`: wrong answer (asked for records_with_attributes; it gives one_value_per_row).

## In GeoStack

**jejjohnson/pipekit** (Core), read.
- [`window`](https://github.com/jejjohnson/pipekit/blob/b2f3043b25388484aac58bde956f8eb982ccdf2d/packages/pipekit-array/src/pipekit_array/named/_window.py#L34) in `packages/pipekit-array/src/pipekit_array/named/_window.py`

How the code differs from this entry:
It builds the windows as a new last dim; the reduction over that dim is a second step.
Windows are counted in elements, not in key distance.

## Other notations

```numpy
reduced = np.lib.stride_tricks.sliding_window_view(values, width).mean(axis=-1)
```

```tex
\rEst{W(i)} = \{ j : i + \rPar{h} - \rPar{w} < j \leq i + \rPar{h}, \ 0 \leq j < n \}
\rOut{w_i} = \rPar{\bigoplus}_{j \in \rEst{W(i)}} \rIn{x_j}
```

```pandas
series.rolling('7D').mean()
```

```sql
SELECT avg(value) OVER (PARTITION BY site ORDER BY t RANGE BETWEEN INTERVAL '6 days' PRECEDING AND CURRENT ROW) FROM series
```

```jax
def window_aggregate(
    values: Float[Array, "element"],
    *,
    window: int,
    reduction: str,
    centred: bool = False,
) -> Float[Array, "element"]:
    # h: how far the frame reaches past the row
    reach = (window - 1) // 2 if centred else 0
    # ⊕ and the value it starts from, so the rows beyond either end change nothing
    combine, empty = {
        "sum": (jax.lax.add, 0.0),
        "mean": (jax.lax.add, 0.0),
        "max": (jax.lax.max, -jnp.inf),
        "min": (jax.lax.min, jnp.inf),
    }[reduction]
    # W(i), the w rows ending h after row i
    padding = [(window - 1 - reach, reach)]
    # w_i = ⊕_{j ∈ W(i)} x_j, each frame reduced afresh
    reduced = jax.lax.reduce_window(values, empty, combine, (window,), (1,), padding)
    if reduction == "mean":
        # the frame's size, smaller near both ends
        counts = jax.lax.reduce_window(
            jnp.ones_like(values), 0.0, jax.lax.add, (window,), (1,), padding
        )
        reduced = reduced / counts
    return reduced
```

```rust
fn window_aggregate(
    values: ArrayView1<f64>,
    window: usize,
    reduction: &str,
    centred: bool,
) -> Array1<f64> {
    // h: how far the frame reaches past the row
    let reach = if centred { (window - 1) / 2 } else { 0 };
    Array1::from_shape_fn(values.len(), |i| {
        // W(i), the w rows ending h after row i, cut at both ends
        let end = (i + reach + 1).min(values.len());
        let start = (i + reach + 1).saturating_sub(window);
        let frame = values.slice(s![start..end]);
        // w_i = ⊕_{j ∈ W(i)} x_j, each frame reduced afresh
        match reduction {
            "sum" => frame.sum(),
            "mean" => frame.mean().unwrap(),
            "max" => frame.fold(f64::NEG_INFINITY, |a, &b| a.max(b)),
            "min" => frame.fold(f64::INFINITY, |a, &b| a.min(b)),
            other => panic!("no reduction called {other}"),
        }
    })
}
```

## Sources

- Leis et al. (2015), Efficient processing of window functions in analytical SQL queries, Proceedings of the VLDB Endowment 8, 1058–1069, [doi:10.14778/2794367.2794375](https://doi.org/10.14778/2794367.2794375)
