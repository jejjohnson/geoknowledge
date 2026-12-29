# flag_predicate

Verb: `select`, a kind of `filtering`.
Rung: primitive.
Layer: general.

Keep the elements whose quality flag passes.

## What the name hides

That a flag means what the product's documentation says, which changes between versions, and that keeping only the good values biases what is left when bad values are more frequent in some conditions, over water or at high angles.

## In maths

```text
𝒮 = {i : fᵢ = g};  y_𝒮 = (yᵢ)_{i ∈ 𝒮}
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `values` | (obs) | `{value}` |
| input | `flags` | (obs) | `1` |
| output | `values` | (obs) | `{value}` |

Settings: `good` = `0`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `element_set` | `all_that_pass` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `M` | illustrative |
| memory | `M` | illustrative |
| accuracy | `0.0` | illustrative |

## Where it is used

- `audit_sample_of_scenes`, clause `sample_scenes_for_audit`: wrong answer (asked for uniform_sample; it gives all_that_pass).
- `chance_of_a_hot_year`, clause `keep_cluster_peaks`: wrong answer (asked for one_per_cluster; it gives all_that_pass).
- `choose_scenes_to_label`, clause `pick_scenes_to_label`: wrong answer (asked for most_informative_within_budget; it gives all_that_pass).
- `choose_the_next_boxes_to_visit`, clause `choose_the_next_boxes`: wrong answer (asked for most_error_removed_by_the_visits; it gives all_that_pass).
- `clean_a_basin_flood_mask`, clause `open_each_mask_patch`: wrong answer (asked for pieces_that_hold_the_shape; it gives all_that_pass).
- `deduplicate_delivered_detections`, clause `keep_latest_version`: wrong answer (asked for one_row_per_key; it gives all_that_pass).
- `estimate_heat_return_period`, clause `keep_cluster_peaks`: wrong answer (asked for one_per_cluster; it gives all_that_pass).
- `find_heatwave_events`, clause `keep_persistent_heat`: unbound (no binding from the clause's nouns to its contract).
- `find_new_offered_scenes`, clause `check_offers_against_archive`: wrong answer (asked for no_false_negatives; it gives all_that_pass).
- `find_scenes_over_site`, clause `keep_scenes_in_month`: wrong answer (asked for key_in_range; it gives all_that_pass).
- `group_detections_into_sources`, clause `flag_new_sources`: wrong answer (asked for none_within_radius; it gives all_that_pass).
- `invert_basin_emissions`, clause `select_valid_soundings`: admitted. It is in the plan selection chose.
- `latest_granule_of_each_scene`, clause `keep_latest_granule`: wrong answer (asked for one_row_per_key; it gives all_that_pass).
- `map_methane_column`, clause `select_valid_soundings`: admitted. It is in the plan selection chose.
- `map_sea_surface_height`, clause `select_valid_tracks`: admitted. It is in the plan selection chose.
- `map_sea_surface_height`, clause `select_valid_tracks`: admitted. It is in the plan selection chose.
- `mixed_layer_under_a_float`, clause `find_mixed_layer_depth`: wrong answer (asked for depth_of_mixed_layer; it gives all_that_pass).
- `scenes_far_from_labelled_sites`, clause `keep_scenes_away_from_labels`: wrong answer (asked for none_within_radius; it gives all_that_pass).
- `where_does_unemployment_stand_now`, clause `take_the_readings_that_were_out`: wrong answer (asked for one_value_per_row; it gives all_that_pass).

## In GeoStack

Searched for and not found.
Searched: geotoolz at the commit above. geoops.qa decodes quality bands of images (clouds, shadow, saturation) and geoops marks invalid pixels; neither filters along-track points by a flag.

## Other notations

```tex
\rEst{\mathcal{S}} = \{ i : \rIn{f_i} = \rPar{g} \}
\rOut{\vect{y}_\mathcal{S}} = (\rIn{y_i})_{i \in \rEst{\mathcal{S}}}
```

```numpy
values[flags == 0]
```

```sql
SELECT value FROM track WHERE flag = 0
```

```jax
def flag_predicate(
    values: Float[Array, "obs"], flags: Int[Array, "obs"], *, good: int = 0
) -> Float[Array, "obs"]:
    # 𝒮 = {i : fᵢ = g}
    kept = flags == good
    # y_𝒮: as many elements as pass, so the size depends on the data and this runs
    # outside jit
    selected = values[kept]
    return selected
```

```rust
fn flag_predicate(values: ArrayView1<f64>, flags: ArrayView1<i64>, good: i64) -> Array1<f64> {
    // y_𝒮 = (yᵢ) for i ∈ 𝒮 = {i : fᵢ = g}
    Zip::from(&values)
        .and(&flags)
        .fold(Vec::new(), |mut kept, &value, &flag| {
            if flag == good {
                kept.push(value);
            }
            kept
        })
        .into()
}
```

## Sources

No published source: keeping what a flag passes is a filter; what a flag means is in the documentation of the product it came with.
