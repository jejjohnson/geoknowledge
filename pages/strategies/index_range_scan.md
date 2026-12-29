# index_range_scan

Also called: B-tree scan.

Taught in: databases (chapter 15).

Lives: at rest.

Verb: `select`, a kind of `filtering`.
Rung: algorithm.
Layer: general.

Fetch the rows whose key lies in a range by walking an ordered index, without reading the rest of the table.

## What the name hides

That it helps only when few rows match; past a few percent of the table, reading everything is faster and the planner will do that.
An index on two columns serves the first alone, not the second.
And every index is paid for at every write.

## In maths

```text
{ r : lo ≤ r.k ≤ hi }: the keys sorted once (the index), the first and last places of the range found by binary search, and the rows between them read; the answer as a flag per row
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `key` | ({element}) | `{value}` |
| output | `rows` | ({element}) | `1` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `element_set` | `key_in_range` | `indexed_on_key` = True |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `20 + 2*H` | illustrative |
| memory | `H` | illustrative |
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
- `find_scenes_over_site`, clause `keep_scenes_in_month`: wrong answer (needs indexed_on_key = True; declared False).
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
Searched: The four capability indexes and the source of the libraries under references/, at their pinned commits, for: range scan, b-tree.

## Other notations

```tex
\rOut{f_i} = [\rPar{lo} \leq \rIn{k_i} \leq \rPar{hi}], \text{ found as the run between two binary searches of the sorted keys}
```

```sql
SELECT * FROM obs WHERE t BETWEEN :start AND :stop
```

```jax
def index_range_scan(
    key: Float[Array, "element"], *, low: float, high: float
) -> Bool[Array, "element"]:
    # the index: the keys sorted once, and each row's place in it
    order = jnp.argsort(key)
    place = jnp.zeros_like(order).at[order].set(jnp.arange(key.size))
    # the run of places with lo ≤ k ≤ hi, by two binary searches
    first = jnp.searchsorted(key[order], low, side="left")
    last = jnp.searchsorted(key[order], high, side="right")
    # f_i: the rows in the run
    rows = (place >= first) & (place < last)
    return rows
```

```rust
fn index_range_scan(key: ArrayView1<f64>, low: f64, high: f64) -> Array1<bool> {
    // the index: the keys sorted once
    let mut order: Vec<usize> = (0..key.len()).collect();
    order.sort_by(|&a, &b| key[a].partial_cmp(&key[b]).unwrap());
    // the run with lo ≤ k ≤ hi, by two binary searches, and only its rows read
    let first = order.partition_point(|&i| key[i] < low);
    // an empty run when lo > hi
    let last = order.partition_point(|&i| key[i] <= high).max(first);
    let mut rows = Array1::from_elem(key.len(), false);
    for &i in &order[first..last] {
        rows[i] = true;
    }
    rows
}
```

## Sources

- Bayer and McCreight (1972), Organization and maintenance of large ordered indexes, Acta Informatica 1, 173–189, [doi:10.1007/BF00288683](https://doi.org/10.1007/BF00288683)
- Comer (1979), Ubiquitous B-Tree, ACM Computing Surveys 11, 121–137, [doi:10.1145/356770.356776](https://doi.org/10.1145/356770.356776)
