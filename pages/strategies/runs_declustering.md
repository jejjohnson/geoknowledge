# runs_declustering

Also called: declustering, runs method.

Taught in: maths (chapter 15).

Verb: `select`, a kind of `filtering`.
Rung: primitive.
Layer: general.

From each run of marked steps, keep the one with the largest value.

## What the name hides

How long a gap has to be before the next marked step starts a new run.
One unmarked step here; a longer gap joins neighbouring runs and leaves fewer, more independent peaks.

## In maths

```text
for each run R of marked steps: keep t* = argmax_{t ∈ R} x_t (the first on a tie), a run ending where at least s unmarked steps come before the next marked one (s = 1: plain runs of consecutive marked steps); peaks and their positions in the order of the runs
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `marked` | ({step}) | `1` |
| input | `values` | ({step}) | `{value}` |
| input | `positions` | ({step}) | `{position}` |
| output | `peaks` | ({kept}) | `{value}` |
| output | `positions` | ({kept}) | `{position}` |

Settings: `separation` = `1`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `element_set` | `one_per_cluster` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `3*n` | illustrative |
| memory | `2*n` | illustrative |
| accuracy | `0.0` | illustrative |

## Where the bench exercised it

Caveats, not costs: selection ranks plans on the declared numbers above, and each finding holds for the world its scenario built.

| Scenario | Realism | Plan | What the bench found | Evidence |
| --- | --- | --- | --- | --- |
| `madrid_hot_years_v1` | real truth | empirical_quantile → exceeds_reference → runs_declustering → maximum_likelihood → gpd_poisson_return_period | skill -0.30 (baseline), -0.72 (five_cooler_days), -2.00 (low_threshold) | `evidence/geobench/madrid_hot_years_v1.json` |

## Where it is used

- `audit_sample_of_scenes`, clause `sample_scenes_for_audit`: wrong answer (asked for uniform_sample; it gives one_per_cluster).
- `chance_of_a_hot_year`, clause `keep_cluster_peaks`: admitted. It is in the plan selection chose.
- `choose_scenes_to_label`, clause `pick_scenes_to_label`: wrong answer (asked for most_informative_within_budget; it gives one_per_cluster).
- `choose_the_next_boxes_to_visit`, clause `choose_the_next_boxes`: wrong answer (asked for most_error_removed_by_the_visits; it gives one_per_cluster).
- `clean_a_basin_flood_mask`, clause `open_each_mask_patch`: wrong answer (asked for pieces_that_hold_the_shape; it gives one_per_cluster).
- `deduplicate_delivered_detections`, clause `keep_latest_version`: wrong answer (asked for one_row_per_key; it gives one_per_cluster).
- `estimate_heat_return_period`, clause `keep_cluster_peaks`: admitted. A feasible plan uses it, but a faster one was chosen.
- `find_heatwave_events`, clause `keep_persistent_heat`: wrong answer (asked for all_that_pass; it gives one_per_cluster).
- `find_new_offered_scenes`, clause `check_offers_against_archive`: wrong answer (asked for no_false_negatives; it gives one_per_cluster).
- `find_scenes_over_site`, clause `keep_scenes_in_month`: wrong answer (asked for key_in_range; it gives one_per_cluster).
- `group_detections_into_sources`, clause `flag_new_sources`: wrong answer (asked for none_within_radius; it gives one_per_cluster).
- `invert_basin_emissions`, clause `select_valid_soundings`: wrong answer (asked for all_that_pass; it gives one_per_cluster).
- `latest_granule_of_each_scene`, clause `keep_latest_granule`: wrong answer (asked for one_row_per_key; it gives one_per_cluster).
- `map_methane_column`, clause `select_valid_soundings`: wrong answer (asked for all_that_pass; it gives one_per_cluster).
- `map_sea_surface_height`, clause `select_valid_tracks`: wrong answer (asked for all_that_pass; it gives one_per_cluster).
- `map_sea_surface_height`, clause `select_valid_tracks`: wrong answer (asked for all_that_pass; it gives one_per_cluster).
- `mixed_layer_under_a_float`, clause `find_mixed_layer_depth`: wrong answer (asked for depth_of_mixed_layer; it gives one_per_cluster).
- `scenes_far_from_labelled_sites`, clause `keep_scenes_away_from_labels`: wrong answer (asked for none_within_radius; it gives one_per_cluster).
- `where_does_unemployment_stand_now`, clause `take_the_readings_that_were_out`: wrong answer (asked for one_value_per_row; it gives one_per_cluster).

## In GeoStack

**jejjohnson/pyrox** (GeoML), read.
- [`decluster_runs`](https://github.com/jejjohnson/pyrox/blob/ef0ce2bf19f53bf4556421b607f30fcc9c36859a/packages/pyrox-xtreme/src/pyrox_xtreme/extraction/decluster.py#L17) in `packages/pyrox-xtreme/src/pyrox_xtreme/extraction/decluster.py`

How the code differs from this entry:
It returns an array as long as the input with the peak of each run at the run's last step and no value elsewhere, not the peaks alone; the peak may be a mean, a sum or a minimum.

## Other notations

```tex
\rEst{R_r} = \text{the marked steps } (\rIn{b_t} = 1) \text{ between gaps of at least } \rPar{s} \text{ unmarked ones}
\rOut{x^*_r} = \max_{t \in \rEst{R_r}} \rIn{x_t}, \text{ and } \rOut{t^*_r} = \rIn{t_t} \text{ at the first } t \in \rEst{R_r} \text{ that reaches it}
```

```numpy
peaks = [values[run].max() for run in runs_of(marked)]
```

```jax
def runs_declustering(
    marked: Bool[Array, "step"], values: Float[Array, "step"], positions: Float[Array, "step"], *, separation: int = 1, capacity: int
) -> tuple[Float[Array, "kept"], Float[Array, "kept"]]:
    steps = jnp.arange(marked.size)
    # the last marked step before each step, and so the gap before each marked one
    last_marked = jax.lax.cummax(jnp.where(marked, steps, -marked.size - separation))
    previous = jnp.concatenate([jnp.array([-marked.size - separation]), last_marked[:-1]])
    # R_r: a marked step starts a run when at least s unmarked steps come before it
    starts = marked & (steps - previous - 1 >= separation)
    run = jnp.where(marked, jnp.cumsum(starts) - 1, capacity)
    # x*_r = max over the run, and t*_r at the first step that reaches it
    peaks = jax.ops.segment_max(jnp.where(marked, values, -jnp.inf), run, num_segments=capacity + 1)[:capacity]
    reaches = marked & (values == peaks[jnp.minimum(run, capacity - 1)])
    first = jax.ops.segment_min(jnp.where(reaches, steps, marked.size), run, num_segments=capacity + 1)[:capacity]
    # runs beyond the count are NaN, up to the capacity
    found = first < marked.size
    peaks = jnp.where(found, peaks, jnp.nan)
    kept_positions = jnp.where(found, positions[jnp.minimum(first, marked.size - 1)], jnp.nan)
    return peaks, kept_positions
```

```rust
fn runs_declustering(marked: ArrayView1<bool>, values: ArrayView1<f64>, positions: ArrayView1<f64>, separation: usize) -> (Vec<f64>, Vec<f64>) {
    let (mut peaks, mut kept) = (Vec::new(), Vec::new());
    let mut previous: Option<usize> = None;
    for t in 0..marked.len() {
        if !marked[t] {
            continue;
        }
        // a marked step starts a run when at least s unmarked steps come before it
        let starts = previous.is_none_or(|p| t - p - 1 >= separation);
        if starts {
            peaks.push(values[t]);
            kept.push(positions[t]);
        } else if values[t] > *peaks.last().unwrap() {
            // x*_r = max over the run, t*_r at the first step that reaches it
            *peaks.last_mut().unwrap() = values[t];
            *kept.last_mut().unwrap() = positions[t];
        }
        previous = Some(t);
    }
    (peaks, kept)
}
```

## Principles it rests on

- `independence_of_extremes`: Extreme values come in runs, so the values above a threshold are not independent until one is kept from each run.

## Sources

- Smith and Weissman (1994), Estimating the Extremal Index, Journal of the Royal Statistical Society B 56, 515–528, [doi:10.1111/j.2517-6161.1994.tb01997.x](https://doi.org/10.1111/j.2517-6161.1994.tb01997.x)
- Ferro and Segers (2003), Inference for Clusters of Extreme Values, Journal of the Royal Statistical Society B 65, 545–556, [doi:10.1111/1467-9868.00401](https://doi.org/10.1111/1467-9868.00401)
