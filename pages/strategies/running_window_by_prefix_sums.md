# running_window_by_prefix_sums

Also called: running mean by cumulative sums.

Verb: `aggregate`, a kind of `accumulation`.
Rung: algorithm.
Layer: general.

A reduction over a sliding window from one pass: take the running total once, and each window's value is the difference of two totals.

## What the name hides

That the reduction has an inverse: a sum minus a sum is a sum, a maximum minus a maximum is nothing.
With floats, a long running total loses digits, so a window far from the start carries the rounding of everything before it.

## Steps

The name stands for these steps, joined by `then`.

|  | Step | Verb | What it does |
| --- | --- | --- | --- |
| 1 | [`prefix_sum`](prefix_sum.md) | `aggregate` | The running total of a sequence: each output is the sum of everything up to it. |

## In maths

```text
S_i = Σ_{j ≤ i} x_j, S_{−1} = 0;  w_i = (S_{e} − S_{b}) / (e − b), the mean over the frame W(i) = (b, e]: the w rows ending h after row i, cut at both ends, h = ⌊(w − 1)/2⌋ when centred, else 0
```

## Contract

The contract `windowed_reduction`, shared with [`window_aggregate`](window_aggregate.md).

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `values` | ({element}) | `{value}` |
| output | `reduced` | ({element}) | `{value}` |

Settings: `frame` = `31 days`, `reduction` = `mean`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `one_value_per_row` | `invertible_reduction` = True |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `3.36*n` | measured, `numpy` notation, in `geobench/costs/first_batch.json`, timed at n from 10000 to 1e+06 |
| memory | `3*n` | measured, `numpy` notation, in `geobench/costs/first_batch.json`, timed at n from 10000 to 1e+06 |
| accuracy | `data_dependent` | data dependent |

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
- `rolling_maximum_temperature`, clause `rolling_seven_day_max`: wrong answer (needs invertible_reduction = True; declared False).
- `smooth_buoy_temperature`, clause `running_mean_31_days`: admitted. It is in the plan selection chose.
- `track_ocean_eddies`, clause `summarise_eddy`: wrong answer (asked for records_with_attributes; it gives one_value_per_row).

## In GeoStack

Searched for and not found.
Searched: xrtoolz and geotoolz, for "cumsum", "rolling" and "window"; cumulative sums appear only inside Otsu's threshold and a histogram normalisation, and rolling windows are left to xarray.

## Other notations

```tex
\rEst{W(i)} = \{ j : i + \rPar{h} - \rPar{w} < j \leq i + \rPar{h}, \ 0 \leq j < n \}
\rEst{S_i} = \sum_{j \leq i} \rIn{x_j}, \text{ and } \rEst{S_{-1}} = 0
\rOut{w_i} = \frac{\rEst{S_{e}} - \rEst{S_{b}}}{e - b}, \text{ with } \rEst{W(i)} = \{ b + 1, \ldots, e \}
```

```numpy
total = np.concatenate([[0.0], np.cumsum(values)])
i = np.arange(values.size)
end = np.minimum(i + h + 1, values.size)
start = np.maximum(i + h + 1 - w, 0)
reduced = (total[end] - total[start]) / (end - start)
```

```jax
def running_window_by_prefix_sums(
    values: Float[Array, "element"], *, window: int, centred: bool = False
) -> Float[Array, "element"]:
    # h: how far the frame reaches past the row
    reach = (window - 1) // 2 if centred else 0
    # S_i = Σ_{j ≤ i} x_j, with S_{−1} = 0 in front
    total = jnp.concatenate([jnp.zeros(1, dtype=values.dtype), jnp.cumsum(values)])
    # W(i) = (b, e], the w rows ending h after row i, cut at both ends
    row = jnp.arange(values.size)
    end = jnp.minimum(row + reach + 1, values.size)
    start = jnp.maximum(row + reach + 1 - window, 0)
    # w_i = (S_e − S_b) / (e − b): two lookups a row, whatever the frame
    reduced = (total[end] - total[start]) / (end - start)
    return reduced
```

```rust
fn running_window_by_prefix_sums(
    values: ArrayView1<f64>,
    window: usize,
    centred: bool,
) -> Array1<f64> {
    // h: how far the frame reaches past the row
    let reach = if centred { (window - 1) / 2 } else { 0 };
    // S_i = Σ_{j ≤ i} x_j, with S_{−1} = 0 in front
    let mut total = vec![0.0; values.len() + 1];
    for (i, value) in values.iter().enumerate() {
        total[i + 1] = total[i] + value;
    }
    Array1::from_shape_fn(values.len(), |i| {
        // W(i) = (b, e], the w rows ending h after row i, cut at both ends
        let end = (i + reach + 1).min(values.len());
        let start = (i + reach + 1).saturating_sub(window);
        // w_i = (S_e − S_b) / (e − b)
        (total[end] - total[start]) / (end - start) as f64
    })
}
```

## Sources

- Crow (1984), Summed-area tables for texture mapping, Proceedings of the 11th annual conference on Computer graphics and interactive techniques, 207–212, [doi:10.1145/800031.808600](https://doi.org/10.1145/800031.808600)
