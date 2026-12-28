# mixed_layer_depth_temperature_threshold

Also called: isothermal layer depth.

Lives: in memory.

Verb: `select`, a kind of `filtering`.
Rung: primitive.
Layer: general.

The depth of the mixed layer as the first depth below 10 m where temperature falls 0.2 K below its value at 10 m, for profiles with no salinity.

## What the name hides

That temperature alone misses salinity: where fresh water sits on top (a barrier layer), the density layer is shallower than the isothermal one, and this depth is too deep.
That the threshold is a convention, as for density.

## In maths

```text
MLD_T = min{d_l > d_ref : T(d_ref) − T_l ≥ ΔT}, d_ref = 10 m, ΔT = 0.2 K; T(d_ref) read linearly between the levels; the depth of the first level that passes, not placed between levels; a column that never passes gives its deepest level
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `temperature` | (level) | `K` |
| input | `depth` | (level) | `m` |
| output | `mixed_layer_depth` | scalar | `m` |

Settings: `reference_depth` = `10.0`, `threshold` = `0.2`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `depth_of_mixed_layer` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `L` | derived: one comparison with the threshold at each of the L levels below the reference, stopping at the first that passes |
| memory | `L` | derived: the profile itself; nothing beside it but the reference value |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `audit_sample_of_scenes`, clause `sample_scenes_for_audit`: wrong answer (asked for uniform_sample; it gives depth_of_mixed_layer).
- `chance_of_a_hot_year`, clause `keep_cluster_peaks`: wrong answer (asked for one_per_cluster; it gives depth_of_mixed_layer).
- `choose_scenes_to_label`, clause `pick_scenes_to_label`: wrong answer (asked for most_informative_within_budget; it gives depth_of_mixed_layer).
- `choose_the_next_boxes_to_visit`, clause `choose_the_next_boxes`: wrong answer (asked for most_error_removed_by_the_visits; it gives depth_of_mixed_layer).
- `clean_a_basin_flood_mask`, clause `open_each_mask_patch`: wrong answer (asked for pieces_that_hold_the_shape; it gives depth_of_mixed_layer).
- `deduplicate_delivered_detections`, clause `keep_latest_version`: wrong answer (asked for one_row_per_key; it gives depth_of_mixed_layer).
- `estimate_heat_return_period`, clause `keep_cluster_peaks`: wrong answer (asked for one_per_cluster; it gives depth_of_mixed_layer).
- `find_heatwave_events`, clause `keep_persistent_heat`: wrong answer (asked for all_that_pass; it gives depth_of_mixed_layer).
- `find_new_offered_scenes`, clause `check_offers_against_archive`: wrong answer (asked for no_false_negatives; it gives depth_of_mixed_layer).
- `find_scenes_over_site`, clause `keep_scenes_in_month`: wrong answer (asked for key_in_range; it gives depth_of_mixed_layer).
- `group_detections_into_sources`, clause `flag_new_sources`: wrong answer (asked for none_within_radius; it gives depth_of_mixed_layer).
- `invert_basin_emissions`, clause `select_valid_soundings`: wrong answer (asked for all_that_pass; it gives depth_of_mixed_layer).
- `latest_granule_of_each_scene`, clause `keep_latest_granule`: wrong answer (asked for one_row_per_key; it gives depth_of_mixed_layer).
- `map_methane_column`, clause `select_valid_soundings`: wrong answer (asked for all_that_pass; it gives depth_of_mixed_layer).
- `map_sea_surface_height`, clause `select_valid_tracks`: wrong answer (asked for all_that_pass; it gives depth_of_mixed_layer).
- `map_sea_surface_height`, clause `select_valid_tracks`: wrong answer (asked for all_that_pass; it gives depth_of_mixed_layer).
- `mixed_layer_under_a_float`, clause `find_mixed_layer_depth`: admitted. A feasible plan uses it, but a faster one was chosen.
- `scenes_far_from_labelled_sites`, clause `keep_scenes_away_from_labels`: wrong answer (asked for none_within_radius; it gives depth_of_mixed_layer).

## In GeoStack

Searched for and not found.
Searched: geotoolz (d66f306) and geophysix (fd978d0), for "mixed_layer", "isothermal" and temperature thresholds. geotoolz's mixed_layer_depth takes a density variable only.

## Other notations

```tex
\rOut{h_{\text{ML}}} = \min \{ \rIn{d_l} : \rIn{d_l} > \rPar{d_{\text{ref}}}, \ \rEst{T_{\text{ref}}} - \rIn{T_l} \geq \rPar{\Delta T} \}, \text{ with } \rEst{T_{\text{ref}}} \text{ read linearly from } \rIn{\vect{T}} \text{ at } \rPar{d_{\text{ref}}}, \text{ or } \max_l \rIn{d_l}
```

```numpy
reference = np.interp(10.0, depth, temperature)
deeper = depth[(depth > 10) & (reference - temperature >= 0.2)]
mixed_layer_depth = deeper.min() if deeper.size else depth.max()
```

```jax
def mixed_layer_depth_temperature_threshold(
    temperature: Float[Array, "level"], depth: Float[Array, "level"], *, reference_depth: float = 10.0, threshold: float = 0.2
) -> Float[Array, ""]:
    # T_ref = T(d_ref), read linearly
    reference = jnp.interp(reference_depth, depth, temperature)
    # the levels below d_ref that have cooled by ΔT or more
    passed = (depth > reference_depth) & (reference - temperature >= threshold)
    # h_ML, the shallowest of them, or the deepest level
    shallowest = jnp.min(jnp.where(passed, depth, jnp.inf))
    mixed_layer_depth = jnp.where(jnp.any(passed), shallowest, jnp.max(depth))
    return mixed_layer_depth
```

```rust
fn mixed_layer_depth_temperature_threshold(
    temperature: ArrayView1<f64>,
    depth: ArrayView1<f64>,
    reference_depth: f64,
    threshold: f64,
) -> f64 {
    // T_ref = T(d_ref), read linearly (held at the end values outside the profile)
    let n = depth.len();
    let reference = if reference_depth <= depth[0] {
        temperature[0]
    } else if reference_depth >= depth[n - 1] {
        temperature[n - 1]
    } else {
        let k = (1..n).find(|&k| depth[k] >= reference_depth).unwrap();
        let t = (reference_depth - depth[k - 1]) / (depth[k] - depth[k - 1]);
        temperature[k - 1] + t * (temperature[k] - temperature[k - 1])
    };
    // h_ML, the shallowest level below d_ref cooled by ΔT, or the deepest level
    let deepest = depth.fold(f64::NEG_INFINITY, |a, &b| a.max(b));
    (0..n)
        .filter(|&l| depth[l] > reference_depth && reference - temperature[l] >= threshold)
        .map(|l| depth[l])
        .fold(None, |best: Option<f64>, d| Some(best.map_or(d, |b| b.min(d))))
        .unwrap_or(deepest)
}
```

## Sources

- de Boyer Montégut et al. (2004), J. Geophys. Res. 109, C12003, [doi:10.1029/2004JC002378](https://doi.org/10.1029/2004JC002378)
