# pruned_scan

Also called: zone map scan, min-max pruning, row-group skipping.

Lives: at rest.

Verb: `select`, a kind of `filtering`.
Rung: algorithm.
Layer: general.

A name for two steps on a table kept in pieces with no index: skip every piece whose stored smallest and largest key lie outside the range, then test each row of the pieces that are left.

## What the name hides

That it is only as good as the order the table was written in.
If the rows were written in order of the key, a narrow range meets a few pieces; if not, every piece spans the whole range of keys and all of them are read, with no warning.

## Steps

The name stands for these steps, joined by `then`.

|  | Step | Verb | What it does |
| --- | --- | --- | --- |
| 1 | [`range_pruning`](range_pruning.md) | `select` | Read only the pieces of a stored dataset (chunks, files or partitions) whose recorded extent can hold what was asked for. |

## In maths

```text
P = {p : [min_p, max_p] ∩ [a, b] ≠ ∅};  S = {i ∈ rows(P) : a ≤ key_i ≤ b}: only the pieces whose recorded range meets [a, b] are read, and their rows tested; the answer as a flag per row
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `key` | ({element}) | `{value}` |
| input | `piece_min` | ({piece}) | `{value}` |
| input | `piece_max` | ({piece}) | `{value}` |
| output | `rows` | ({element}) | `1` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `element_set` | `key_in_range` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `2*P + 2*K` | illustrative |
| memory | `K` | illustrative |
| accuracy | `0.0` | illustrative |

## Where it is used

- `audit_sample_of_scenes`, clause `sample_scenes_for_audit`: wrong answer (asked for uniform_sample; it gives key_in_range).
- `chance_of_a_hot_year`, clause `keep_cluster_peaks`: wrong answer (asked for one_per_cluster; it gives key_in_range).
- `choose_scenes_to_label`, clause `pick_scenes_to_label`: wrong answer (asked for most_informative_within_budget; it gives key_in_range).
- `choose_the_next_boxes_to_visit`, clause `choose_the_next_boxes`: wrong answer (asked for most_error_removed_by_the_visits; it gives key_in_range).
- `clean_a_basin_flood_mask`, clause `open_each_mask_patch`: wrong answer (asked for pieces_that_hold_the_shape; it gives key_in_range).
- `deduplicate_delivered_detections`, clause `keep_latest_version`: wrong answer (asked for one_row_per_key; it gives key_in_range).
- `estimate_heat_return_period`, clause `keep_cluster_peaks`: wrong answer (asked for one_per_cluster; it gives key_in_range).
- `find_heatwave_events`, clause `keep_persistent_heat`: wrong answer (asked for all_that_pass; it gives key_in_range).
- `find_new_offered_scenes`, clause `check_offers_against_archive`: wrong answer (asked for no_false_negatives; it gives key_in_range).
- `find_scenes_over_site`, clause `keep_scenes_in_month`: admitted. It is in the plan selection chose.
- `group_detections_into_sources`, clause `flag_new_sources`: wrong answer (asked for none_within_radius; it gives key_in_range).
- `invert_basin_emissions`, clause `select_valid_soundings`: wrong answer (asked for all_that_pass; it gives key_in_range).
- `latest_granule_of_each_scene`, clause `keep_latest_granule`: wrong answer (asked for one_row_per_key; it gives key_in_range).
- `map_methane_column`, clause `select_valid_soundings`: wrong answer (asked for all_that_pass; it gives key_in_range).
- `map_sea_surface_height`, clause `select_valid_tracks`: wrong answer (asked for all_that_pass; it gives key_in_range).
- `map_sea_surface_height`, clause `select_valid_tracks`: wrong answer (asked for all_that_pass; it gives key_in_range).
- `mixed_layer_under_a_float`, clause `find_mixed_layer_depth`: wrong answer (asked for depth_of_mixed_layer; it gives key_in_range).
- `scenes_far_from_labelled_sites`, clause `keep_scenes_away_from_labels`: wrong answer (asked for none_within_radius; it gives key_in_range).
- `where_does_unemployment_stand_now`, clause `take_the_readings_that_were_out`: wrong answer (asked for one_value_per_row; it gives key_in_range).

## In GeoStack

Searched for and not found.
Searched: The four capability indexes and the source of the libraries under references/, at their pinned commits, for "prun", "row_group", "filters=", "pushdown" and "partition". geocatalog writes a catalogue in Hive partitions by year, month and day so that a reader can prune, and passes filters to its sources; nothing in the stack reads a table by its pieces' bounds.

## Other notations

```tex
\rEst{P_{\text{read}}} = \{ p : \rIn{l_p} \leq \rPar{b} \text{ and } \rIn{u_p} \geq \rPar{a} \}
\rOut{f_i} = [\rPar{p(i)} \in \rEst{P_{\text{read}}} \text{ and } \rPar{a} \leq \rIn{k_i} \leq \rPar{b}]
```

```python
rows = pq.read_table(path, filters=[("time", ">=", first), ("time", "<=", last)])
```

```sql
SELECT * FROM read_parquet('scenes/*.parquet') WHERE time BETWEEN $first AND $last
```

```jax
def pruned_scan(
    key: Float[Array, "element"],
    piece_min: Float[Array, "piece"],
    piece_max: Float[Array, "piece"],
    *,
    piece_of: Int[Array, "element"],
    low: float,
    high: float,
) -> Bool[Array, "element"]:
    # P_read: the pieces whose recorded range meets [a, b]
    read = (piece_min <= high) & (piece_max >= low)
    # f_i: a row of a piece read, with a ≤ k_i ≤ b
    rows = read[piece_of] & (key >= low) & (key <= high)
    return rows
```

```rust
fn pruned_scan(
    key: ArrayView1<f64>,
    piece_min: ArrayView1<f64>,
    piece_max: ArrayView1<f64>,
    piece_of: &[usize],
    low: f64,
    high: f64,
) -> Array1<bool> {
    // P_read: the pieces whose recorded range meets [a, b]; the rest are never opened
    let read: Vec<bool> = (0..piece_min.len())
        .map(|p| piece_min[p] <= high && piece_max[p] >= low)
        .collect();
    // f_i: a row of a piece read, with a ≤ k_i ≤ b
    Array1::from_shape_fn(key.len(), |i| {
        read[piece_of[i]] && key[i] >= low && key[i] <= high
    })
}
```

## Sources

- Moerkotte (1998), Small materialized aggregates: a light weight index structure for data warehousing, Proc. VLDB, 476–487, https://www.vldb.org/conf/1998/p476.pdf (pieces skipped by their smallest and largest values, which works on data written in order)
