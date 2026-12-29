# minimum_run_length

Also called: persistence filter, spell filter.

Verb: `select`, a kind of `filtering`.
Rung: primitive.
Layer: general.

Keep the marked steps of a sequence that sit in a run of at least L marked steps in a row.

## What the name hides

Whether a short gap ends a run.
Here one unmarked step does; many event definitions join two runs that a gap of a day or two separates.

## In maths

```text
b'_t = b_t ∧ [the run of consecutive marked steps that holds t has length ≥ L]: number the runs by where they start, count each run, and keep the marks of the long ones
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `marked` | ({step}) | `1` |
| output | `marked` | ({step}) | `1` |

Settings: `min_length` = `3`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `element_set` | `all_that_pass` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `3*n` | illustrative |
| memory | `2*n` | illustrative |
| accuracy | `0.0` | illustrative |

## Where it is used

- `audit_sample_of_scenes`, clause `sample_scenes_for_audit`: wrong answer (asked for uniform_sample; it gives all_that_pass).
- `chance_of_a_hot_year`, clause `keep_cluster_peaks`: wrong answer (asked for one_per_cluster; it gives all_that_pass).
- `choose_scenes_to_label`, clause `pick_scenes_to_label`: wrong answer (asked for most_informative_within_budget; it gives all_that_pass).
- `choose_the_next_boxes_to_visit`, clause `choose_the_next_boxes`: wrong answer (asked for most_error_removed_by_the_visits; it gives all_that_pass).
- `clean_a_basin_flood_mask`, clause `open_each_mask_patch`: wrong answer (asked for pieces_that_hold_the_shape; it gives all_that_pass).
- `deduplicate_delivered_detections`, clause `keep_latest_version`: wrong answer (asked for one_row_per_key; it gives all_that_pass).
- `estimate_heat_return_period`, clause `keep_cluster_peaks`: wrong answer (asked for one_per_cluster; it gives all_that_pass).
- `find_heatwave_events`, clause `keep_persistent_heat`: admitted. It is in the plan selection chose.
- `find_new_offered_scenes`, clause `check_offers_against_archive`: wrong answer (asked for no_false_negatives; it gives all_that_pass).
- `find_scenes_over_site`, clause `keep_scenes_in_month`: wrong answer (asked for key_in_range; it gives all_that_pass).
- `group_detections_into_sources`, clause `flag_new_sources`: wrong answer (asked for none_within_radius; it gives all_that_pass).
- `invert_basin_emissions`, clause `select_valid_soundings`: unbound (no binding from the clause's nouns to its contract).
- `latest_granule_of_each_scene`, clause `keep_latest_granule`: wrong answer (asked for one_row_per_key; it gives all_that_pass).
- `map_methane_column`, clause `select_valid_soundings`: unbound (no binding from the clause's nouns to its contract).
- `map_sea_surface_height`, clause `select_valid_tracks`: unbound (no binding from the clause's nouns to its contract).
- `map_sea_surface_height`, clause `select_valid_tracks`: unbound (no binding from the clause's nouns to its contract).
- `mixed_layer_under_a_float`, clause `find_mixed_layer_depth`: wrong answer (asked for depth_of_mixed_layer; it gives all_that_pass).
- `scenes_far_from_labelled_sites`, clause `keep_scenes_away_from_labels`: wrong answer (asked for none_within_radius; it gives all_that_pass).
- `where_does_unemployment_stand_now`, clause `take_the_readings_that_were_out`: wrong answer (asked for one_value_per_row; it gives all_that_pass).

## In GeoStack

**jejjohnson/pyrox** (GeoML), read.
- [`decluster_runs`](https://github.com/jejjohnson/pyrox/blob/ef0ce2bf19f53bf4556421b607f30fcc9c36859a/packages/pyrox-xtreme/src/pyrox_xtreme/extraction/decluster.py#L17) in `packages/pyrox-xtreme/src/pyrox_xtreme/extraction/decluster.py`

How the code differs from this entry:
It finds the runs above a threshold and reduces each to one value at its last step.
It has no minimum length; its setting is the gap that separates two runs, which the entry lists under what the name hides.

## Other notations

```tex
\rOut{b^{\prime}_t} = \rIn{b_t} \wedge [\rEst{n(t)} \geq \rPar{L}]
```

```numpy
runs = np.diff(np.flatnonzero(np.diff(np.r_[0, marked, 0])))[::2]
```

```jax
def minimum_run_length(marked: Bool[Array, "step"], *, min_length: int) -> Bool[Array, "step"]:
    # a run starts at a mark whose step before is unmarked; runs numbered as they start
    starts = marked & ~jnp.concatenate([jnp.zeros(1, dtype=bool), marked[:-1]])
    run = jnp.cumsum(starts) - 1
    # n(t), the length of the run that holds t
    lengths = jax.ops.segment_sum(marked.astype(int), jnp.where(marked, run, marked.size), num_segments=marked.size + 1)
    # b'_t = b_t ∧ [n(t) ≥ L]
    kept = marked & (lengths[jnp.where(marked, run, marked.size)] >= min_length)
    return kept
```

```rust
fn minimum_run_length(marked: ArrayView1<bool>, min_length: usize) -> Array1<bool> {
    let mut kept = Array1::from_elem(marked.len(), false);
    let mut t = 0;
    while t < marked.len() {
        if !marked[t] {
            t += 1;
            continue;
        }
        // n(t), the length of the run that starts here
        let end = (t..marked.len()).find(|&s| !marked[s]).unwrap_or(marked.len());
        // b'_t = b_t ∧ [n(t) ≥ L]
        if end - t >= min_length {
            kept.slice_mut(s![t..end]).fill(true);
        }
        t = end;
    }
    kept
}
```

## Sources

- Hobday et al. (2016), A hierarchical approach to defining marine heatwaves, Progress in Oceanography 141, 227–238, [doi:10.1016/j.pocean.2015.12.014](https://doi.org/10.1016/j.pocean.2015.12.014) (a marine heatwave lasts at least five days)
