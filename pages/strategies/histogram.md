# histogram

Taught in: visualisation (chapter 7), maths (chapter 8).

Lives: in memory, at rest, distributed.

Verb: `aggregate`, a kind of `accumulation`.
Rung: primitive.
Layer: general.

Count how many values fall in each of a set of bins.

## What the name hides

The bins: their width and where they start change the shape, and can make or hide a second peak.
A tail of rare values disappears on a linear count axis.
And counts in bins of unequal width must be divided by the width to be compared.

## In maths

```text
c_b = |{ i : e_b ≤ x_i < e_{b+1} }|, the last bin closed on the right; B equal bins from min x to max x, or from min x − ½ to max x + ½ when every value is the same (as np.histogram)
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `values` | ({element}) | `{value}` |
| output | `counts` | ({bin}) | `1` |

Settings: `bins` = `50`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `cardinality` | `exact_count` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `20*n` | illustrative |
| memory | `n` | illustrative |
| accuracy | `0.0` | illustrative |

## Where it is used

- `average_basin_column_over_a_decade`, clause `average_decade_xch4`: wrong answer (asked for mean_of_a_sample; it gives exact_count).
- `clean_a_basin_flood_mask`, clause `stitch_mask_patches`: wrong answer (asked for weighted_blend; it gives exact_count).
- `count_scenes_across_missions`, clause `count_distinct_scenes`: wrong answer (asked for approximate_count; it gives exact_count).
- `count_sources_seen`, clause `count_distinct_sources`: wrong answer (asked for approximate_count; it gives exact_count).
- `count_summer_maxima_by_bin`, clause `histogram_of_summer_maxima`: admitted. It is in the plan selection chose.
- `despeckle_a_basin_mosaic`, clause `stitch_despeckled_patches`: wrong answer (asked for weighted_blend; it gives exact_count).
- `estimate_heat_return_period`, clause `take_annual_maximum`: wrong answer (asked for extreme_of_a_sample; it gives exact_count).
- `estimate_sea_level_trend`, clause `average_sea_level_by_month`: wrong answer (asked for one_value_per_group; it gives exact_count).
- `find_dominant_tides`, clause `combine_harmonic_pairs`: wrong answer (asked for one_value_per_group; it gives exact_count).
- `find_heatwave_events`, clause `summarise_heatwave`: wrong answer (asked for records_with_attributes; it gives exact_count).
- `group_detections_into_sources`, clause `locate_sources`: wrong answer (asked for mean_of_a_sample; it gives exact_count).
- `mean_of_a_forty_year_sst_archive`, clause `mean_of_the_sst_archive`: wrong answer (asked for mean_of_a_sample; it gives exact_count).
- `rank_facilities_by_unreported_methane`, clause `average_detected_rate`: wrong answer (asked for mean_of_a_sample; it gives exact_count).
- `rolling_maximum_temperature`, clause `rolling_seven_day_max`: wrong answer (asked for one_value_per_row; it gives exact_count).
- `smooth_buoy_temperature`, clause `running_mean_31_days`: wrong answer (asked for one_value_per_row; it gives exact_count).
- `track_ocean_eddies`, clause `summarise_eddy`: wrong answer (asked for records_with_attributes; it gives exact_count).

## In GeoStack

**jejjohnson/geotoolz** (GeoStack), read.
- [`StreamingHistogram`](https://github.com/jejjohnson/geotoolz/blob/d66f30608ea1e6c9394b67b78811dbf30a3e9fae/packages/geotoolz-patcher/src/geopatcher/_src/spatial/aggregation.py#L1631) in `packages/geotoolz-patcher/src/geopatcher/_src/spatial/aggregation.py`
- [`rank_histogram`](https://github.com/jejjohnson/geotoolz/blob/d66f30608ea1e6c9394b67b78811dbf30a3e9fae/packages/xrtoolz-ops/src/xrops/metrics/_src/probabilistic.py#L114) in `packages/xrtoolz-ops/src/xrops/metrics/_src/probabilistic.py`

How the code differs from this entry:
Two special histograms: one built while aggregating patches, and the rank histogram of an ensemble.

**jejjohnson/pipekit** (Core), read.
- [`Histogram`](https://github.com/jejjohnson/pipekit/blob/b2f3043b25388484aac58bde956f8eb982ccdf2d/packages/pipekit-ops/src/pipekit_ops/observe/_observers.py#L445) in `packages/pipekit-ops/src/pipekit_ops/observe/_observers.py`

How the code differs from this entry:
An observer that captures histograms of what flows through a pipeline.

## Other notations

```tex
\rEst{e_b} = \min_i \rIn{x_i} + \frac{b}{B} (\max_i \rIn{x_i} - \min_i \rIn{x_i}), \ b = 0, \ldots, B
\rOut{c_b} = \vert \{ i : \rEst{e_b} \leq \rIn{x_i} < \rEst{e_{b+1}} \} \vert, \text{ the last bin closed}
```

```numpy
counts, edges = np.histogram(values, bins=50)
```

```sql
SELECT width_bucket(value, 0, 100, 50) AS bin, count(*) FROM t GROUP BY bin
```

```jax
def histogram(values: Float[Array, "element"], *, bins: int = 50) -> Int[Array, "bin"]:
    # e_b: B + 1 equal edges over the range, widened by ½ when it is a point
    low, high = jnp.min(values), jnp.max(values)
    flat = low == high
    edges = jnp.linspace(jnp.where(flat, low - 0.5, low), jnp.where(flat, high + 0.5, high), bins + 1)
    # the bin with e_b ≤ x < e_{b+1}, the last one closed
    index = jnp.clip(jnp.searchsorted(edges, values, side="right") - 1, 0, bins - 1)
    # c_b
    counts = jnp.bincount(index, length=bins)
    return counts
```

```rust
fn histogram(values: ArrayView1<f64>, bins: usize) -> Array1<usize> {
    // e_b: B + 1 equal edges over the range, widened by ½ when it is a point
    let mut low = values.fold(f64::INFINITY, |m, &v| m.min(v));
    let mut high = values.fold(f64::NEG_INFINITY, |m, &v| m.max(v));
    if low == high {
        (low, high) = (low - 0.5, high + 0.5);
    }
    let step = (high - low) / bins as f64;
    let edges: Vec<f64> = (0..=bins).map(|b| if b == bins { high } else { low + b as f64 * step }).collect();
    // c_b: the bin with e_b ≤ x < e_{b+1}, the last one closed
    let mut counts = Array1::zeros(bins);
    for &x in values {
        let index = edges.partition_point(|&e| e <= x).saturating_sub(1).min(bins - 1);
        counts[index] += 1;
    }
    counts
}
```

## Sources

- Scott (1979), On optimal and data-based histograms, Biometrika 66, 605–610, [doi:10.1093/biomet/66.3.605](https://doi.org/10.1093/biomet/66.3.605) (how to choose the width of the bins)
