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
MLD_T = min{z > z_ref : T(z_ref) − T(z) ≥ ΔT},  z_ref = 10 m, ΔT = 0.2 K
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
- `mixed_layer_under_a_float`, clause `find_mixed_layer_depth`: admitted. A feasible plan uses it, but a faster one was chosen.
- `scenes_far_from_labelled_sites`, clause `keep_scenes_away_from_labels`: wrong answer (asked for none_within_radius; it gives depth_of_mixed_layer).

## In GeoStack

Searched for and not found.
Searched: geotoolz (d66f306) and geophysix (fd978d0), for "mixed_layer", "isothermal" and temperature thresholds. geotoolz's mixed_layer_depth takes a density variable only.

## Other notations

```tex
\op{MLD}_T = \min \{ z > z_\text{ref} : T(z_\text{ref}) - T(z) \geq \Delta T \}
```

```numpy
reference = np.interp(10.0, depth, temperature)
deeper = depth[(depth > 10) & (reference - temperature >= 0.2)]
mixed_layer_depth = deeper.min() if deeper.size else depth.max()
```

## Sources

- de Boyer Montégut et al. (2004), J. Geophys. Res. 109, C12003
