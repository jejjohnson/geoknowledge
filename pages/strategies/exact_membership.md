# exact_membership

Also called: hash set membership.

Verb: `filtering`.
Rung: primitive.
Layer: general.

Put every stored key in a hash set, and answer each query exactly.

## What the name hides

Memory for every stored key, which is what a Bloom filter trades for a few false positives.
Spread over workers by a hash of the key, each holds its share and answers the queries that hash to it; sending them there is not costed.

## In maths

```text
p_j = [q_j ∈ K]: the stored keys sorted once, each query found by binary search
```

## Contract

The contract `membership_of_queries`, shared with [`bloom_filter_membership`](bloom_filter_membership.md).

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `queries` | ({query}) | `1` |
| output | `maybe_present` | ({query}) | `1` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `boolean` | `no_false_negatives` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `2*n + 2*m` | illustrative |
| memory | `11*n + 6.15*m` | measured, `python` notation, in `geobench/costs/second_batch.json`, timed at m from 100000 to 1e+06, n from 100000 to 4e+06 |
| accuracy | `0.0` | derived: it looks each value up in a set of the stored values themselves |

## Where it is used

- `audit_sample_of_scenes`, clause `sample_scenes_for_audit`: wrong answer (asked for uniform_sample; it gives no_false_negatives).
- `chance_of_a_hot_year`, clause `keep_cluster_peaks`: wrong answer (asked for one_per_cluster; it gives no_false_negatives).
- `choose_scenes_to_label`, clause `pick_scenes_to_label`: wrong answer (asked for most_informative_within_budget; it gives no_false_negatives).
- `choose_the_next_boxes_to_visit`, clause `choose_the_next_boxes`: wrong answer (asked for most_error_removed_by_the_visits; it gives no_false_negatives).
- `clean_a_basin_flood_mask`, clause `open_each_mask_patch`: wrong answer (asked for pieces_that_hold_the_shape; it gives no_false_negatives).
- `deduplicate_delivered_detections`, clause `keep_latest_version`: wrong answer (asked for one_row_per_key; it gives no_false_negatives).
- `estimate_heat_return_period`, clause `keep_cluster_peaks`: wrong answer (asked for one_per_cluster; it gives no_false_negatives).
- `find_heatwave_events`, clause `keep_persistent_heat`: wrong answer (asked for all_that_pass; it gives no_false_negatives).
- `find_new_offered_scenes`, clause `check_offers_against_archive`: infeasible (declared memory 176.2 GB is over the platform).
- `find_scenes_over_site`, clause `keep_scenes_in_month`: wrong answer (asked for key_in_range; it gives no_false_negatives).
- `group_detections_into_sources`, clause `flag_new_sources`: wrong answer (asked for none_within_radius; it gives no_false_negatives).
- `invert_basin_emissions`, clause `select_valid_soundings`: wrong answer (asked for all_that_pass; it gives no_false_negatives).
- `latest_granule_of_each_scene`, clause `keep_latest_granule`: wrong answer (asked for one_row_per_key; it gives no_false_negatives).
- `map_methane_column`, clause `select_valid_soundings`: wrong answer (asked for all_that_pass; it gives no_false_negatives).
- `map_sea_surface_height`, clause `select_valid_tracks`: wrong answer (asked for all_that_pass; it gives no_false_negatives).
- `map_sea_surface_height`, clause `select_valid_tracks`: wrong answer (asked for all_that_pass; it gives no_false_negatives).
- `mixed_layer_under_a_float`, clause `find_mixed_layer_depth`: wrong answer (asked for depth_of_mixed_layer; it gives no_false_negatives).
- `scenes_far_from_labelled_sites`, clause `keep_scenes_away_from_labels`: wrong answer (asked for none_within_radius; it gives no_false_negatives).
- `where_does_unemployment_stand_now`, clause `take_the_readings_that_were_out`: wrong answer (asked for one_value_per_row; it gives no_false_negatives).

## In GeoStack

Searched for and not found.
Searched: The source of the libraries under references/, for "membership", "in_archive" and "seen"; the catalogue's ingest checks items one by one against its store, and offers no set to query.

## Other notations

```tex
\rOut{p_j} = [\rIn{q_j} \in \rPar{K}]
```

```python
stored = set(keys)
maybe_present = [query in stored for query in queries]
```

```jax
def exact_membership(
    queries: Int[Array, "query"], *, keys: Int[Array, "element"]
) -> Bool[Array, "query"]:
    # no keys stored: nothing is present
    if keys.size == 0:
        return jnp.zeros(queries.shape, dtype=bool)
    # K sorted once, each query found by binary search
    stored = jnp.sort(keys)
    place = jnp.clip(jnp.searchsorted(stored, queries), 0, stored.size - 1)
    # p_j = [q_j ∈ K]
    maybe_present = stored[place] == queries
    return maybe_present
```

```rust
fn exact_membership(queries: ArrayView1<i64>, keys: ArrayView1<i64>) -> Array1<bool> {
    // K in a hash set
    let stored: HashSet<i64> = keys.iter().copied().collect();
    // p_j = [q_j ∈ K]
    queries.mapv(|query| stored.contains(&query))
}
```

## Sources

- Bloom (1970), Space/time trade-offs in hash coding with allowable errors, Communications of the ACM 13, 422–426, [doi:10.1145/362686.362692](https://doi.org/10.1145/362686.362692) (exact hash storage, the baseline of the Bloom filter)
