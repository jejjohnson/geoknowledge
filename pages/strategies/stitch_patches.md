# stitch_patches

Taught in: orchestration (chapter 6).

Lives: in memory, distributed.

Verb: `aggregate`, a kind of `accumulation`.
Rung: algorithm.
Layer: general.

Put processed patches back into one array, blending them where they overlap.

## What the name hides

The weights in the overlap: a hard cut gives seams, a plain average gives stripes at the edge of each margin, and a taper needs margins wide enough to fade in.
The blend means something only if both patches gave nearly the same answer there.

## In maths

```text
y_i = Σ_p w_p(i) y_p(i) / Σ_p w_p(i), the patches laid out as split_into_patches cuts them, every patch weighted by the same map w over its (n + 2h)² cells: by default 1 on the core and 0 on the margins, so each cell takes its own core's value; a taper that fades over the margins blends neighbours; cells of weight 0 are left out even where they hold NaN
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `patches` | (patch, {patch_cell}) | `{value}` |
| output | `field` | (cell) | `{value}` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `weighted_blend` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `4*P` | illustrative |
| memory | `2*P` | illustrative |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `average_basin_column_over_a_decade`, clause `average_decade_xch4`: wrong answer (asked for mean_of_a_sample; it gives weighted_blend).
- `clean_a_basin_flood_mask`, clause `stitch_mask_patches`: admitted. It is in the plan selection chose.
- `count_scenes_across_missions`, clause `count_distinct_scenes`: wrong answer (asked for approximate_count; it gives weighted_blend).
- `count_sources_seen`, clause `count_distinct_sources`: wrong answer (asked for approximate_count; it gives weighted_blend).
- `count_summer_maxima_by_bin`, clause `histogram_of_summer_maxima`: wrong answer (asked for exact_count; it gives weighted_blend).
- `despeckle_a_basin_mosaic`, clause `stitch_despeckled_patches`: admitted. It is in the plan selection chose.
- `estimate_heat_return_period`, clause `take_annual_maximum`: wrong answer (asked for extreme_of_a_sample; it gives weighted_blend).
- `estimate_sea_level_trend`, clause `average_sea_level_by_month`: wrong answer (asked for one_value_per_group; it gives weighted_blend).
- `find_dominant_tides`, clause `combine_harmonic_pairs`: wrong answer (asked for one_value_per_group; it gives weighted_blend).
- `find_heatwave_events`, clause `summarise_heatwave`: wrong answer (asked for records_with_attributes; it gives weighted_blend).
- `group_detections_into_sources`, clause `locate_sources`: wrong answer (asked for mean_of_a_sample; it gives weighted_blend).
- `mean_of_a_forty_year_sst_archive`, clause `mean_of_the_sst_archive`: wrong answer (asked for mean_of_a_sample; it gives weighted_blend).
- `rank_facilities_by_unreported_methane`, clause `average_detected_rate`: wrong answer (asked for mean_of_a_sample; it gives weighted_blend).
- `rolling_maximum_temperature`, clause `rolling_seven_day_max`: wrong answer (asked for one_value_per_row; it gives weighted_blend).
- `smooth_buoy_temperature`, clause `running_mean_31_days`: wrong answer (asked for one_value_per_row; it gives weighted_blend).
- `track_ocean_eddies`, clause `summarise_eddy`: wrong answer (asked for records_with_attributes; it gives weighted_blend).

## In GeoStack

**jejjohnson/geotoolz** (GeoStack), read.
- [`Stitch`](https://github.com/jejjohnson/geotoolz/blob/d66f30608ea1e6c9394b67b78811dbf30a3e9fae/packages/geotoolz-ops/src/geoops/geom/_src/operators.py#L1244) in `packages/geotoolz-ops/src/geoops/geom/_src/operators.py`

## Other notations

```tex
\rOut{y_i} = \frac{\sum_p \rPar{w_p(i)} \rIn{\vect{y}^{(p)}}(i)}{\sum_p \rPar{w_p(i)}}, \text{ each patch placed at } \rEst{i_p} - \rPar{h} \text{ with cores of side } \rPar{n}
```

```numpy
total[window] += weight * patch
norm[window] += weight
```

```jax
def stitch_patches(
    patches: Float[Array, "patch patch_cell"],
    *,
    shape: tuple[int, int],
    size: int,
    margin: int,
    weight: Float[Array, "patch_cell"] | None = None,
) -> Float[Array, "cell"]:
    rows, columns = shape
    side = size + 2 * margin
    # the cores tile the field: ⌈H/n⌉ by ⌈W/n⌉ patches starting at i_p = 0, n, 2n, …
    across = (-(-rows // size), -(-columns // size))
    padded_shape = (across[0] * size + 2 * margin, across[1] * size + 2 * margin)
    # the rows and columns of each patch, in the field padded by h on every side
    patch_rows = einx.add("pr, a -> pr a", jnp.arange(across[0]) * size, jnp.arange(side))
    patch_columns = einx.add("pc, b -> pc b", jnp.arange(across[1]) * size, jnp.arange(side))
    index = (patch_rows[:, None, :, None], patch_columns[None, :, None, :])
    # w: 1 on each patch's core and 0 on its margins, unless the caller gives a taper
    if weight is None:
        core = (jnp.arange(side) >= margin) & (jnp.arange(side) < margin + size)
        weight = einx.logical_and("a, b -> (a b)", core, core).astype(patches.dtype)
    tiles = einx.rearrange("(pr pc) (a b) -> pr pc a b", patches, pr=across[0], a=side)
    weights = jnp.broadcast_to(einx.rearrange("(a b) -> a b", weight, a=side), tiles.shape)
    # Σ_p w_p(i) y_p(i) and Σ_p w_p(i), a cell of weight 0 left out even where it is NaN
    weighted = jnp.where(weights > 0, weights * tiles, 0.0)
    total = jnp.zeros(padded_shape, patches.dtype).at[index].add(weighted)
    norm = jnp.zeros(padded_shape, patches.dtype).at[index].add(weights)
    # y_i, cropped back to the field
    blended = total / norm
    field = einx.rearrange("row column -> (row column)", blended[margin : margin + rows, margin : margin + columns])
    return field
```

```rust
fn stitch_patches(
    patches: ArrayView2<f64>,
    shape: (usize, usize),
    size: usize,
    margin: usize,
    weight: Option<ArrayView1<f64>>,
) -> Array1<f64> {
    let (rows, columns) = shape;
    let side = size + 2 * margin;
    let across = (rows.div_ceil(size), columns.div_ceil(size));
    // w: 1 on each patch's core and 0 on its margins, unless the caller gives a taper
    let in_core = |k: usize| k >= margin && k < margin + size;
    let weight_at = |a: usize, b: usize| match weight {
        Some(w) => w[a * side + b],
        None => (in_core(a) && in_core(b)) as u8 as f64,
    };
    let mut total = Array1::<f64>::zeros(rows * columns);
    let mut norm = Array1::<f64>::zeros(rows * columns);
    for pr in 0..across.0 {
        for pc in 0..across.1 {
            for a in 0..side {
                for b in 0..side {
                    let (i, j) = ((pr * size + a) as i64 - margin as i64, (pc * size + b) as i64 - margin as i64);
                    let w = weight_at(a, b);
                    // Σ_p w_p(i) y_p(i) and Σ_p w_p(i), a cell of weight 0 left out
                    if w > 0.0 && i >= 0 && j >= 0 && (i as usize) < rows && (j as usize) < columns {
                        let cell = i as usize * columns + j as usize;
                        total[cell] += w * patches[[pr * across.1 + pc, a * side + b]];
                        norm[cell] += w;
                    }
                }
            }
        }
    }
    // y_i
    total / norm
}
```

## Sources

- Huang et al. (2018), Tiling and Stitching Segmentation Output for Remote Sensing: Basic Challenges and Recommendations, [arXiv:1805.12219](https://arxiv.org/abs/1805.12219)
