# mixed_layer_depth_density_threshold

Also called: MLD, de Boyer Montégut criterion.

Lives: in memory.

Verb: `select`, a kind of `filtering`.
Rung: primitive.
Layer: general.

The depth of the mixed layer as the first depth below 10 m where density exceeds its value at 10 m by 0.03 kg m⁻³, read linearly between the levels.

## What the name hides

The threshold and the reference depth, which are conventions: a smaller threshold gives a shallower layer.
That it needs salinity as well as temperature, and that a column mixed to its bottom has no answer but its deepest level.

## In maths

```text
MLD = min{d > d_ref : ρ(d) − ρ(d_ref) ≥ Δρ}, d_ref = 10 m, Δρ = 0.03 kg m⁻³; ρ(d_ref) read linearly between the levels, and the crossing placed linearly between the level that passes and the one above it (or d_ref); a column that never passes gives its deepest level
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `density` | (level) | `kg m-3` |
| input | `depth` | (level) | `m` |
| output | `mixed_layer_depth` | scalar | `m` |

Settings: `reference_depth` = `10.0`, `threshold` = `0.03`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `depth_of_mixed_layer` | `salinity_measured` = True |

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
- `mixed_layer_under_a_float`, clause `find_mixed_layer_depth`: admitted. It is in the plan selection chose.
- `scenes_far_from_labelled_sites`, clause `keep_scenes_away_from_labels`: wrong answer (asked for none_within_radius; it gives depth_of_mixed_layer).

## In GeoStack

**jejjohnson/geotoolz** (GeoStack), read.
- [`mixed_layer_depth`](https://github.com/jejjohnson/geotoolz/blob/d66f30608ea1e6c9394b67b78811dbf30a3e9fae/packages/xrtoolz-ops/src/xrops/ocn/_src/kinematics.py#L931) in `packages/xrtoolz-ops/src/xrops/ocn/_src/kinematics.py`

## Other notations

```tex
\rEst{l^{*}} = \min \{ l : \rIn{d_l} > \rPar{d_{\text{ref}}}, \ \rIn{\rho_l} \geq \rEst{\rho_{\text{ref}}} + \rPar{\Delta\rho} \}, \text{ with } \rEst{\rho_{\text{ref}}} \text{ read linearly from } \rIn{\gvect{\rho}} \text{ at } \rPar{d_{\text{ref}}}
\rOut{h_{\text{ML}}} = \text{the depth between level } \rEst{l^{*}} \text{ and the point above it where the density is } \rEst{\rho_{\text{ref}}} + \rPar{\Delta\rho}, \text{ read linearly}
```

```numpy
reference = np.interp(10.0, depth, density)
levels = np.concatenate([[10.0], depth[depth > 10]])
values = np.concatenate([[reference], density[depth > 10]])
crossed = values >= reference + 0.03
k = np.argmax(crossed)
mixed_layer_depth = np.interp(reference + 0.03, values[k - 1:k + 1], levels[k - 1:k + 1]) if crossed.any() else levels[-1]
```

```jax
def mixed_layer_depth_density_threshold(
    density: Float[Array, "level"], depth: Float[Array, "level"], *, reference_depth: float = 10.0, threshold: float = 0.03
) -> Float[Array, ""]:
    # ρ_ref = ρ(d_ref), read linearly; the target ρ_ref + Δρ
    reference = jnp.interp(reference_depth, depth, density)
    target = reference + threshold
    below = depth > reference_depth
    # the point above each level: the level before, or d_ref for the first one below
    above_below = jnp.concatenate([jnp.zeros(1, dtype=bool), below[:-1]])
    upper_depth = jnp.where(above_below, jnp.roll(depth, 1), reference_depth)
    upper_density = jnp.where(above_below, jnp.roll(density, 1), reference)
    # l*, the first level below d_ref that passes
    crossed = below & (density >= target)
    first = jnp.argmax(crossed)
    # h_ML, placed linearly between level l* and the point above it
    fraction = (target - upper_density[first]) / (density[first] - upper_density[first])
    crossing = upper_depth[first] + fraction * (depth[first] - upper_depth[first])
    # a column that never passes: its deepest level
    deepest = jnp.max(jnp.where(below, depth, reference_depth))
    mixed_layer_depth = jnp.where(jnp.any(crossed), crossing, deepest)
    return mixed_layer_depth
```

```rust
fn mixed_layer_depth_density_threshold(
    density: ArrayView1<f64>,
    depth: ArrayView1<f64>,
    reference_depth: f64,
    threshold: f64,
) -> f64 {
    // ρ_ref = ρ(d_ref), read linearly (held at the end values outside the profile)
    let n = depth.len();
    let reference = if reference_depth <= depth[0] {
        density[0]
    } else if reference_depth >= depth[n - 1] {
        density[n - 1]
    } else {
        let k = (1..n).find(|&k| depth[k] >= reference_depth).unwrap();
        let t = (reference_depth - depth[k - 1]) / (depth[k] - depth[k - 1]);
        density[k - 1] + t * (density[k] - density[k - 1])
    };
    let target = reference + threshold;
    // walk down from d_ref, the point above starting at the reference
    let (mut upper_depth, mut upper_density) = (reference_depth, reference);
    for l in (0..n).filter(|&l| depth[l] > reference_depth) {
        if density[l] >= target {
            // h_ML, placed linearly between level l* and the point above it
            let fraction = (target - upper_density) / (density[l] - upper_density);
            return upper_depth + fraction * (depth[l] - upper_depth);
        }
        (upper_depth, upper_density) = (depth[l], density[l]);
    }
    // a column that never passes: its deepest level
    upper_depth
}
```

## Principles it rests on

- `differencing_amplifies_noise`: A derivative multiplies each scale by its wavenumber, so differentiating a field amplifies its smallest scales, where noise and the artefacts of a learned field live.

## Sources

- de Boyer Montégut et al. (2004), J. Geophys. Res. 109, C12003, [doi:10.1029/2004JC002378](https://doi.org/10.1029/2004JC002378)
