# deduplicate_by_key

Taught in: databases (chapter 19).

Lives: in memory, at rest.

Verb: `select`, a kind of `filtering`.
Rung: primitive.
Layer: general.

Keep one row for each key and drop the repeats.

## What the name hides

Which one is kept, the first, the last or the best by some column.
Rows equal on the key can differ elsewhere, so dropping is a decision about which to believe.
Keys that differ by rounding or spelling are not repeats to it.

## In maths

```text
for each key g, keep argmax_{i : k_i = g} t_i, the last of equal times; the rows sorted by key, then time, then position, and the last of each key's run kept; the kept rows in order of key
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `key` | ({element}) | `1` |
| input | `updated` | ({element}) | `{time}` |
| output | `kept` | ({group}) | `1` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `element_set` | `one_row_per_key` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `20*n` | illustrative |
| memory | `2*n` | illustrative |
| accuracy | `0.0` | illustrative |

## Where it is used

- `audit_sample_of_scenes`, clause `sample_scenes_for_audit`: wrong answer (asked for uniform_sample; it gives one_row_per_key).
- `chance_of_a_hot_year`, clause `keep_cluster_peaks`: wrong answer (asked for one_per_cluster; it gives one_row_per_key).
- `choose_scenes_to_label`, clause `pick_scenes_to_label`: wrong answer (asked for most_informative_within_budget; it gives one_row_per_key).
- `choose_the_next_boxes_to_visit`, clause `choose_the_next_boxes`: wrong answer (asked for most_error_removed_by_the_visits; it gives one_row_per_key).
- `clean_a_basin_flood_mask`, clause `open_each_mask_patch`: wrong answer (asked for pieces_that_hold_the_shape; it gives one_row_per_key).
- `deduplicate_delivered_detections`, clause `keep_latest_version`: admitted. It is in the plan selection chose.
- `estimate_heat_return_period`, clause `keep_cluster_peaks`: wrong answer (asked for one_per_cluster; it gives one_row_per_key).
- `find_heatwave_events`, clause `keep_persistent_heat`: wrong answer (asked for all_that_pass; it gives one_row_per_key).
- `find_new_offered_scenes`, clause `check_offers_against_archive`: wrong answer (asked for no_false_negatives; it gives one_row_per_key).
- `find_scenes_over_site`, clause `keep_scenes_in_month`: wrong answer (asked for key_in_range; it gives one_row_per_key).
- `group_detections_into_sources`, clause `flag_new_sources`: wrong answer (asked for none_within_radius; it gives one_row_per_key).
- `invert_basin_emissions`, clause `select_valid_soundings`: wrong answer (asked for all_that_pass; it gives one_row_per_key).
- `latest_granule_of_each_scene`, clause `keep_latest_granule`: admitted. It is in the plan selection chose.
- `map_methane_column`, clause `select_valid_soundings`: wrong answer (asked for all_that_pass; it gives one_row_per_key).
- `map_sea_surface_height`, clause `select_valid_tracks`: wrong answer (asked for all_that_pass; it gives one_row_per_key).
- `map_sea_surface_height`, clause `select_valid_tracks`: wrong answer (asked for all_that_pass; it gives one_row_per_key).
- `mixed_layer_under_a_float`, clause `find_mixed_layer_depth`: wrong answer (asked for depth_of_mixed_layer; it gives one_row_per_key).
- `scenes_far_from_labelled_sites`, clause `keep_scenes_away_from_labels`: wrong answer (asked for none_within_radius; it gives one_row_per_key).
- `where_does_unemployment_stand_now`, clause `take_the_readings_that_were_out`: wrong answer (asked for one_value_per_row; it gives one_row_per_key).

## In GeoStack

**jejjohnson/pipekit** (Core), read.
- [`Unique`](https://github.com/jejjohnson/pipekit/blob/b2f3043b25388484aac58bde956f8eb982ccdf2d/packages/pipekit-ops/src/pipekit_ops/operators/_seq.py#L357) in `packages/pipekit-ops/src/pipekit_ops/operators/_seq.py`

How the code differs from this entry:
It keeps the first occurrence of each key, in the order given; choosing the latest means sorting first.

## Other notations

```tex
\rOut{r_g} = \mathrm{argmax}_{i : \rIn{k_i} = g} \rIn{t_i}, \text{ the last row of equal times, for each key } g \text{ in order}
```

```sql
SELECT DISTINCT ON (key) * FROM t ORDER BY key, updated DESC
```

```pandas
t.sort_values('updated').drop_duplicates('key', keep='last')
```

```jax
def deduplicate_by_key(
    key: Int[Array, "element"], updated: Float[Array, "element"], *, groups: int
) -> Int[Array, "group"]:
    # no rows, no keys
    if key.size == 0:
        return jnp.zeros(0, dtype=int)
    # the rows sorted by key, then time, then position
    order = jnp.lexsort((jnp.arange(key.size), updated, key))
    sorted_keys = key[order]
    # the last row of each key's run
    last = jnp.concatenate(
        [sorted_keys[1:] != sorted_keys[:-1], jnp.ones(1, dtype=bool)]
    )
    # G keys, as the caller says; under jit the count must be known
    last = eqx.error_if(
        last, jnp.sum(last) != groups, "the number of distinct keys is not groups"
    )
    kept = order[jnp.nonzero(last, size=groups)[0]]
    return kept
```

```rust
fn deduplicate_by_key(key: ArrayView1<i64>, updated: ArrayView1<f64>) -> Vec<usize> {
    // for each key, the row of the latest time, the last of equal times
    let mut latest: BTreeMap<i64, usize> = BTreeMap::new();
    for i in 0..key.len() {
        let best = latest.entry(key[i]).or_insert(i);
        if updated[i] >= updated[*best] {
            *best = i;
        }
    }
    // the kept rows in order of key
    latest.into_values().collect()
}
```

## Sources

- Bitton and DeWitt (1983), Duplicate record elimination in large data files, ACM Transactions on Database Systems 8, 255–265, [doi:10.1145/319983.319987](https://doi.org/10.1145/319983.319987)
