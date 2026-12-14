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
MLD = min{z > z_ref : ρ(z) − ρ(z_ref) ≥ Δρ},  z_ref = 10 m, Δρ = 0.03 kg m⁻³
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
- `choose_scenes_to_label`, clause `pick_scenes_to_label`: wrong answer (asked for most_informative_within_budget; it gives depth_of_mixed_layer).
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
\op{MLD} = \min \{ z > z_\text{ref} : \rho(z) - \rho(z_\text{ref}) \geq \Delta \rho \}
```

```numpy
reference = np.interp(10.0, depth, density)
levels = np.concatenate([[10.0], depth[depth > 10]])
values = np.concatenate([[reference], density[depth > 10]])
crossed = values >= reference + 0.03
k = np.argmax(crossed)
mixed_layer_depth = np.interp(reference + 0.03, values[k - 1:k + 1], levels[k - 1:k + 1]) if crossed.any() else levels[-1]
```

## Principles it rests on

- `differencing_amplifies_noise`: A derivative multiplies each scale by its wavenumber, so differentiating a field amplifies its smallest scales, where noise and the artefacts of a learned field live.

## Sources

- de Boyer Montégut et al. (2004), J. Geophys. Res. 109, C12003
