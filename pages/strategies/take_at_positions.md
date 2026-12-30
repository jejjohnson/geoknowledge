# take_at_positions

Also called: gather, fancy indexing.

Lives: in memory, at rest.

Verb: `select`, a kind of `filtering`.
Rung: primitive.
Layer: general.

The values at a list of places: for each place given, the value that sits there, in the order the places were given.

## What the name hides

That a place outside the list is not an error everywhere: some libraries wrap it round to the other end and some clamp it to the last value, so a search that found nothing and returned minus one comes back as the last value rather than as a gap.
And that the values come back in the order of the places asked for, which is not the order they were stored in, so anything that relied on that order has to be reapplied.

## In maths

```text
taken_q = values_{p_q}, for each q
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `values` | ({element}) | `{value}` |
| input | `positions` | ({query}) | `1` |
| output | `taken` | ({query}) | `{value}` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `one_value_per_row` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `m` | derived: one read per place asked for, each straight to its address |
| memory | `m` | derived: the values taken |
| accuracy | `0.0` | derived: it copies values and computes none |

## Where it is used

- `audit_sample_of_scenes`, clause `sample_scenes_for_audit`: wrong answer (asked for uniform_sample; it gives one_value_per_row).
- `chance_of_a_hot_year`, clause `keep_cluster_peaks`: wrong answer (asked for one_per_cluster; it gives one_value_per_row).
- `choose_scenes_to_label`, clause `pick_scenes_to_label`: wrong answer (asked for most_informative_within_budget; it gives one_value_per_row).
- `choose_the_next_boxes_to_visit`, clause `choose_the_next_boxes`: wrong answer (asked for most_error_removed_by_the_visits; it gives one_value_per_row).
- `clean_a_basin_flood_mask`, clause `open_each_mask_patch`: wrong answer (asked for pieces_that_hold_the_shape; it gives one_value_per_row).
- `deduplicate_delivered_detections`, clause `keep_latest_version`: wrong answer (asked for one_row_per_key; it gives one_value_per_row).
- `estimate_heat_return_period`, clause `keep_cluster_peaks`: wrong answer (asked for one_per_cluster; it gives one_value_per_row).
- `find_heatwave_events`, clause `keep_persistent_heat`: wrong answer (asked for all_that_pass; it gives one_value_per_row).
- `find_new_offered_scenes`, clause `check_offers_against_archive`: wrong answer (asked for no_false_negatives; it gives one_value_per_row).
- `find_scenes_over_site`, clause `keep_scenes_in_month`: wrong answer (asked for key_in_range; it gives one_value_per_row).
- `group_detections_into_sources`, clause `flag_new_sources`: wrong answer (asked for none_within_radius; it gives one_value_per_row).
- `invert_basin_emissions`, clause `select_valid_soundings`: wrong answer (asked for all_that_pass; it gives one_value_per_row).
- `latest_granule_of_each_scene`, clause `keep_latest_granule`: wrong answer (asked for one_row_per_key; it gives one_value_per_row).
- `map_methane_column`, clause `select_valid_soundings`: wrong answer (asked for all_that_pass; it gives one_value_per_row).
- `map_sea_surface_height`, clause `select_valid_tracks`: wrong answer (asked for all_that_pass; it gives one_value_per_row).
- `map_sea_surface_height`, clause `select_valid_tracks`: wrong answer (asked for all_that_pass; it gives one_value_per_row).
- `mixed_layer_under_a_float`, clause `find_mixed_layer_depth`: wrong answer (asked for depth_of_mixed_layer; it gives one_value_per_row).
- `scenes_far_from_labelled_sites`, clause `keep_scenes_away_from_labels`: wrong answer (asked for none_within_radius; it gives one_value_per_row).
- `where_does_unemployment_stand_now`, clause `take_the_readings_that_were_out`: admitted. It is in the plan selection chose.

## In GeoStack

**jejjohnson/pipekit** (Core), read.
- [`take_along`](https://github.com/jejjohnson/pipekit/blob/acd908004b834d4491d54acd2029b462075bca63/packages/pipekit-array/src/pipekit_array/named/_select.py#L98) in `packages/pipekit-array/src/pipekit_array/named/_select.py`

How the code differs from this entry:
It gathers one entry of a named dim of a labelled cube, so the places are themselves a cube over the dims that remain and the answer keeps those dims; the entry takes a flat list of places into a flat list of values.
It also refuses to broadcast an index whose size differs, and it raises on a place outside the dim rather than reading the last value or a gap.

## Other notations

```tex
\rOut{\vect{t}} = \rIn{\vect{v}}[\rIn{\vect{p}}], \text{ that is } \rOut{t_q} = v_{p_q}
```

```numpy
taken = values[positions]
```

```jax
def take_at_positions(
    values: Float[Array, "element"], positions: Int[Array, "query"]
) -> Float[Array, "query"]:
    # a place outside the array is a gap, not the last value
    inside = (positions >= 0) & (positions < values.size)
    return jnp.where(inside, jnp.take(values, positions, fill_value=jnp.nan), jnp.nan)
```

```rust
fn take_at_positions(values: ArrayView1<f64>, positions: ArrayView1<i64>) -> Array1<f64> {
    // a place outside the array is a gap, not the last value
    positions
        .iter()
        .map(|p| values.get(usize::try_from(*p).unwrap_or(usize::MAX)).copied().unwrap_or(f64::NAN))
        .collect()
}
```

## Sources

- Python array API standard (2023.12), take, https://data-apis.org/array-api/2023.12/API_specification/generated/array_api.take.html (the values at given places along one axis, and what the standard leaves to the library)

Last looked up on 2026-12-29.
