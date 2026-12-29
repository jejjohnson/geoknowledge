# distance_anti_join

Also called: anti-join within a radius.

Verb: `select`, a kind of `filtering`.
Rung: primitive.
Layer: general.

Keep the points of one set that have no point of a second set within a radius.

## What the name hides

The radius, which has to cover how far apart two records of the same thing can be placed, and so the coarsest placing error of the instruments; too small and a known source looks new, too large and a new source near a known one is missed.

## In maths

```text
keep i when min_j ‖x_i − y_j‖ > ρ, every left point against every right one; with no right points every left point is kept
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `left` | ({left}, coord) | `{length}` |
| input | `right` | ({right}, coord) | `{length}` |
| output | `kept` | ({left}) | `1` |

Settings: `radius_m` = `500.0`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `element_set` | `none_within_radius` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `20*n + 20*m` | illustrative |
| memory | `n + m` | illustrative |
| accuracy | `0.0` | illustrative |
| latency | `1` | illustrative |

## Where it is used

- `audit_sample_of_scenes`, clause `sample_scenes_for_audit`: wrong answer (asked for uniform_sample; it gives none_within_radius).
- `chance_of_a_hot_year`, clause `keep_cluster_peaks`: wrong answer (asked for one_per_cluster; it gives none_within_radius).
- `choose_scenes_to_label`, clause `pick_scenes_to_label`: wrong answer (asked for most_informative_within_budget; it gives none_within_radius).
- `choose_the_next_boxes_to_visit`, clause `choose_the_next_boxes`: wrong answer (asked for most_error_removed_by_the_visits; it gives none_within_radius).
- `clean_a_basin_flood_mask`, clause `open_each_mask_patch`: wrong answer (asked for pieces_that_hold_the_shape; it gives none_within_radius).
- `deduplicate_delivered_detections`, clause `keep_latest_version`: wrong answer (asked for one_row_per_key; it gives none_within_radius).
- `estimate_heat_return_period`, clause `keep_cluster_peaks`: wrong answer (asked for one_per_cluster; it gives none_within_radius).
- `find_heatwave_events`, clause `keep_persistent_heat`: wrong answer (asked for all_that_pass; it gives none_within_radius).
- `find_new_offered_scenes`, clause `check_offers_against_archive`: wrong answer (asked for no_false_negatives; it gives none_within_radius).
- `find_scenes_over_site`, clause `keep_scenes_in_month`: wrong answer (asked for key_in_range; it gives none_within_radius).
- `group_detections_into_sources`, clause `flag_new_sources`: admitted. It is in the plan selection chose.
- `invert_basin_emissions`, clause `select_valid_soundings`: wrong answer (asked for all_that_pass; it gives none_within_radius).
- `latest_granule_of_each_scene`, clause `keep_latest_granule`: wrong answer (asked for one_row_per_key; it gives none_within_radius).
- `map_methane_column`, clause `select_valid_soundings`: wrong answer (asked for all_that_pass; it gives none_within_radius).
- `map_sea_surface_height`, clause `select_valid_tracks`: wrong answer (asked for all_that_pass; it gives none_within_radius).
- `map_sea_surface_height`, clause `select_valid_tracks`: wrong answer (asked for all_that_pass; it gives none_within_radius).
- `mixed_layer_under_a_float`, clause `find_mixed_layer_depth`: wrong answer (asked for depth_of_mixed_layer; it gives none_within_radius).
- `scenes_far_from_labelled_sites`, clause `keep_scenes_away_from_labels`: admitted. It is in the plan selection chose.
- `where_does_unemployment_stand_now`, clause `take_the_readings_that_were_out`: wrong answer (asked for one_value_per_row; it gives none_within_radius).

## In GeoStack

Searched for and not found.
Searched: The source of the libraries under references/, for "sjoin", "anti", "within_distance" and "radius".
The attribution code pairs plumes with their nearest facility; nothing keeps the points with no partner within a radius.

## Other notations

```tex
\rOut{k_i} = [\min_j \Vert \rIn{\vect{x}_i} - \rIn{\vect{y}_j} \Vert > \rPar{\rho}]
```

```scipy
distance, _ = cKDTree(right).query(left)
kept = distance > radius
```

```jax
def distance_anti_join(left: Float[Array, "left coord"], right: Float[Array, "right coord"], *, radius: float) -> Bool[Array, "left"]:
    # with no right points every left point is kept
    if right.shape[0] == 0:
        return jnp.ones(left.shape[0], dtype=bool)
    # min_j ‖x_i − y_j‖², every pair
    offsets = einx.subtract("i coord, j coord -> i j coord", left, right)
    nearest = jnp.min(einx.sum("i j [coord]", offsets**2), axis=1)
    # k_i = [min_j ‖x_i − y_j‖ > ρ]
    kept = nearest > radius**2
    return kept
```

```rust
fn distance_anti_join(left: ArrayView2<f64>, right: ArrayView2<f64>, radius: f64) -> Array1<bool> {
    Array1::from_shape_fn(left.nrows(), |i| {
        // min_j ‖x_i − y_j‖², every pair; with no right points it is ∞
        let nearest = right
            .rows()
            .into_iter()
            .map(|y| (&left.row(i) - &y).mapv(|d| d * d).sum())
            .fold(f64::INFINITY, f64::min);
        // k_i = [min_j ‖x_i − y_j‖ > ρ]
        nearest > radius * radius
    })
}
```

## Principles it rests on

- `localisation_error`: Each instrument places a signal with its own error, so detections of one source by different instruments scatter by the coarsest of those errors.

## Sources

No published source: it is a definition, the points a radius search finds nothing for; the search itself has its sources under ball_tree_radius_query.
