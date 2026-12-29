# range_pruning

Also called: chunked read, partition pruning, predicate pushdown.

Taught in: data structures (chapter 19), databases (chapter 16), geo apps (chapter 2).

Lives: at rest.

Verb: `select`, a kind of `filtering`.
Rung: primitive.
Layer: general.

Read only the pieces of a stored dataset (chunks, files or partitions) whose recorded extent can hold what was asked for.

## What the name hides

That the unit of work is the piece and not the value: one value costs a whole piece, fetched and decompressed.
That the pieces were laid out when the data was written, for some other reader's pattern.
And that a filter on anything but the layout's own columns, or on a function of them, reads everything with no warning.

## In maths

```text
read_p = [extent(p) ∩ R ≠ ∅] = [min_p ≤ R_max and max_p ≥ R_min]: a piece is read only when the range its statistics record meets the range asked for
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `piece_min` | ({piece}) | `{value}` |
| input | `piece_max` | ({piece}) | `{value}` |
| output | `read` | ({piece}) | `1` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `element_set` | `may_hold_a_match` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `C*B` | illustrative |
| memory | `C*B` | illustrative |
| accuracy | `0.0` | illustrative |

## Where it is used

A step of [`pruned_scan`](pruned_scan.md).

- `audit_sample_of_scenes`, clause `sample_scenes_for_audit`: wrong answer (asked for uniform_sample; it gives may_hold_a_match).
- `chance_of_a_hot_year`, clause `keep_cluster_peaks`: wrong answer (asked for one_per_cluster; it gives may_hold_a_match).
- `choose_scenes_to_label`, clause `pick_scenes_to_label`: wrong answer (asked for most_informative_within_budget; it gives may_hold_a_match).
- `choose_the_next_boxes_to_visit`, clause `choose_the_next_boxes`: wrong answer (asked for most_error_removed_by_the_visits; it gives may_hold_a_match).
- `clean_a_basin_flood_mask`, clause `open_each_mask_patch`: wrong answer (asked for pieces_that_hold_the_shape; it gives may_hold_a_match).
- `deduplicate_delivered_detections`, clause `keep_latest_version`: wrong answer (asked for one_row_per_key; it gives may_hold_a_match).
- `estimate_heat_return_period`, clause `keep_cluster_peaks`: wrong answer (asked for one_per_cluster; it gives may_hold_a_match).
- `find_heatwave_events`, clause `keep_persistent_heat`: wrong answer (asked for all_that_pass; it gives may_hold_a_match).
- `find_new_offered_scenes`, clause `check_offers_against_archive`: wrong answer (asked for no_false_negatives; it gives may_hold_a_match).
- `find_scenes_over_site`, clause `keep_scenes_in_month`: wrong answer (asked for key_in_range; it gives may_hold_a_match).
- `group_detections_into_sources`, clause `flag_new_sources`: wrong answer (asked for none_within_radius; it gives may_hold_a_match).
- `invert_basin_emissions`, clause `select_valid_soundings`: wrong answer (asked for all_that_pass; it gives may_hold_a_match).
- `latest_granule_of_each_scene`, clause `keep_latest_granule`: wrong answer (asked for one_row_per_key; it gives may_hold_a_match).
- `map_methane_column`, clause `select_valid_soundings`: wrong answer (asked for all_that_pass; it gives may_hold_a_match).
- `map_sea_surface_height`, clause `select_valid_tracks`: wrong answer (asked for all_that_pass; it gives may_hold_a_match).
- `map_sea_surface_height`, clause `select_valid_tracks`: wrong answer (asked for all_that_pass; it gives may_hold_a_match).
- `mixed_layer_under_a_float`, clause `find_mixed_layer_depth`: wrong answer (asked for depth_of_mixed_layer; it gives may_hold_a_match).
- `scenes_far_from_labelled_sites`, clause `keep_scenes_away_from_labels`: wrong answer (asked for none_within_radius; it gives may_hold_a_match).
- `where_does_unemployment_stand_now`, clause `take_the_readings_that_were_out`: wrong answer (asked for one_value_per_row; it gives may_hold_a_match).

## In GeoStack

**spaceml-org/georeader** (GeoStack), read.
- [`read_from_bounds`](https://github.com/spaceml-org/georeader/blob/6065dd4311f63cefce7a7a712cca0b3f0f65e89b/georeader/read.py#L667) in `georeader/read.py`

How the code differs from this entry:
It reads the window of a raster that a bounding box covers. georeader is spaceml-org's library, which GeoStack pins and does not own.

## Other notations

```tex
\rOut{d_p} = [\rIn{l_p} \leq \rPar{R_{\max}} \text{ and } \rIn{u_p} \geq \rPar{R_{\min}}]
```

```xarray
region = xr.open_zarr(store)[name].sel(time=slice(start, stop)).load()
```

```sql
SELECT * FROM read_parquet('obs/*/*.parquet', hive_partitioning = true) WHERE year = 2024
```

```jax
def range_pruning(
    piece_min: Float[Array, "piece"],
    piece_max: Float[Array, "piece"],
    *,
    low: float,
    high: float,
) -> Bool[Array, "piece"]:
    # d_p = [l_p ≤ R_max and u_p ≥ R_min]: the pieces whose recorded range meets the one asked for
    read = (piece_min <= high) & (piece_max >= low)
    return read
```

```rust
fn range_pruning(
    piece_min: ArrayView1<f64>,
    piece_max: ArrayView1<f64>,
    low: f64,
    high: f64,
) -> Array1<bool> {
    // d_p = [l_p ≤ R_max and u_p ≥ R_min]: the pieces whose recorded range meets the one asked for
    Array1::from_shape_fn(piece_min.len(), |p| {
        piece_min[p] <= high && piece_max[p] >= low
    })
}
```

## Sources

- Moerkotte (1998), Small materialized aggregates: a light weight index structure for data warehousing, Proc. VLDB, 476–487, https://www.vldb.org/conf/1998/p476.pdf (a smallest and a largest value kept for each piece)
