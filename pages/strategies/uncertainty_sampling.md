# uncertainty_sampling

Also called: active learning, least confident first.

Verb: `select`, a kind of `filtering`.
Rung: primitive.
Layer: general.

Pick for labelling the samples the current model is least sure about, as many as the labelling budget allows.

## What the name hides

That the model's scores are honest probabilities, so that a score near one half means unsure.
That the samples it picks are the hard ones, so the labelled set no longer says how often anything happens: rates measured on it are wrong.
And that many picks at once may all be near-copies of one hard case.

## In maths

```text
chosen_i = [|s_i − 1/2| is among the k smallest]: the k samples the classifier is least sure of, or all of them when there are fewer
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `scores` | ({element}) | `1` |
| output | `chosen` | ({element}) | `1` |

Settings: `budget` = `200`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `element_set` | `most_informative_within_budget` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `20*n` | illustrative |
| memory | `n` | illustrative |
| accuracy | `data_dependent` | data dependent |
| human_effort | `k/25` | illustrative |

## Where it is used

- `audit_sample_of_scenes`, clause `sample_scenes_for_audit`: wrong answer (asked for uniform_sample; it gives most_informative_within_budget).
- `chance_of_a_hot_year`, clause `keep_cluster_peaks`: wrong answer (asked for one_per_cluster; it gives most_informative_within_budget).
- `choose_scenes_to_label`, clause `pick_scenes_to_label`: admitted. It is in the plan selection chose.
- `choose_the_next_boxes_to_visit`, clause `choose_the_next_boxes`: wrong answer (asked for most_error_removed_by_the_visits; it gives most_informative_within_budget).
- `clean_a_basin_flood_mask`, clause `open_each_mask_patch`: wrong answer (asked for pieces_that_hold_the_shape; it gives most_informative_within_budget).
- `deduplicate_delivered_detections`, clause `keep_latest_version`: wrong answer (asked for one_row_per_key; it gives most_informative_within_budget).
- `estimate_heat_return_period`, clause `keep_cluster_peaks`: wrong answer (asked for one_per_cluster; it gives most_informative_within_budget).
- `find_heatwave_events`, clause `keep_persistent_heat`: wrong answer (asked for all_that_pass; it gives most_informative_within_budget).
- `find_new_offered_scenes`, clause `check_offers_against_archive`: wrong answer (asked for no_false_negatives; it gives most_informative_within_budget).
- `find_scenes_over_site`, clause `keep_scenes_in_month`: wrong answer (asked for key_in_range; it gives most_informative_within_budget).
- `group_detections_into_sources`, clause `flag_new_sources`: wrong answer (asked for none_within_radius; it gives most_informative_within_budget).
- `invert_basin_emissions`, clause `select_valid_soundings`: wrong answer (asked for all_that_pass; it gives most_informative_within_budget).
- `latest_granule_of_each_scene`, clause `keep_latest_granule`: wrong answer (asked for one_row_per_key; it gives most_informative_within_budget).
- `map_methane_column`, clause `select_valid_soundings`: wrong answer (asked for all_that_pass; it gives most_informative_within_budget).
- `map_sea_surface_height`, clause `select_valid_tracks`: wrong answer (asked for all_that_pass; it gives most_informative_within_budget).
- `map_sea_surface_height`, clause `select_valid_tracks`: wrong answer (asked for all_that_pass; it gives most_informative_within_budget).
- `mixed_layer_under_a_float`, clause `find_mixed_layer_depth`: wrong answer (asked for depth_of_mixed_layer; it gives most_informative_within_budget).
- `scenes_far_from_labelled_sites`, clause `keep_scenes_away_from_labels`: wrong answer (asked for none_within_radius; it gives most_informative_within_budget).
- `where_does_unemployment_stand_now`, clause `take_the_readings_that_were_out`: wrong answer (asked for one_value_per_row; it gives most_informative_within_budget).

## In GeoStack

Searched for and not found.
Searched: The source of the libraries under references/, for "active", "acquisition", "uncertainty_sampling" and "query"; nothing chooses what to label.

## Other notations

```tex
\rEst{d_i} = \vert \rIn{s_i} - 1/2 \vert
\rOut{c_i} = [\rEst{d_i} \text{ is among the } \rPar{k} \text{ smallest}]
```

```numpy
chosen = np.zeros(scores.size, bool)
chosen[np.argsort(np.abs(scores - 0.5))[:budget]] = True
```

```jax
def uncertainty_sampling(
    scores: Float[Array, "element"], *, budget: int
) -> Bool[Array, "element"]:
    # d_i = |s_i − 1/2|
    distance = jnp.abs(scores - 0.5)
    # the k smallest distances, as the k largest of their negatives
    # a pool smaller than the budget is labelled whole
    _, picked = jax.lax.top_k(-distance, min(budget, scores.size))
    chosen = jnp.zeros(scores.shape, dtype=bool).at[picked].set(True)
    return chosen
```

```rust
fn uncertainty_sampling(scores: ArrayView1<f64>, budget: usize) -> Array1<bool> {
    // d_i = |s_i − 1/2|, then the k smallest
    let mut order: Vec<usize> = (0..scores.len()).collect();
    let distance = |i: usize| (scores[i] - 0.5).abs();
    order.sort_by(|&a, &b| distance(a).partial_cmp(&distance(b)).unwrap());
    let mut chosen = Array1::from_elem(scores.len(), false);
    // a pool smaller than the budget is labelled whole
    for &i in &order[..budget.min(scores.len())] {
        chosen[i] = true;
    }
    chosen
}
```

## Principles it rests on

- `sampling_bias`: A sample chosen for being informative is not a sample of the population, so rates and errors measured on it do not hold for the population.

## Sources

- Settles (2009), Computer Sciences Technical Report 1648, University of Wisconsin–Madison
