# recompute_on_request

Taught in: orchestration (chapter 13).

Lives: in memory.

Verb: `matching`.
Rung: primitive.
Layer: general.

Run the step again for every request, and keep nothing.

## What the name hides

That the same inputs give the same result only if the step is deterministic: a random seed left unset, or a library that changed underneath, and two requests for the same thing get different answers.
A cache hides the same fault the other way round, by returning the first answer for ever.

## In maths

```text
result = step(inputs) for every request
```

## Contract

The contract `result_for_a_request`, shared with [`content_addressed_cache`](content_addressed_cache.md).

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `request` | ({query}) | `1` |
| output | `stored_result` | ({query}) | `1` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `assignment` | `same_inputs_same_result` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `c*m` | derived: the step's own cost c, paid again for each of the m requests |
| memory | `m` | illustrative |
| accuracy | `0.0` | derived: it runs the step again on the same inputs, so it returns what the step returns |

## Where it is used

- `align_2022_with_2003`, clause `align_two_heatwaves`: wrong answer (asked for least_total_difference; it gives same_inputs_same_result).
- `argo_floats_near_crossovers`, clause `floats_within_radius_of_crossovers`: wrong answer (asked for within_radius; it gives same_inputs_same_result).
- `attach_wind_to_detections`, clause `attach_wind_steps`: wrong answer (asked for latest_at_or_before; it gives same_inputs_same_result).
- `drought_at_each_heatwave_onset`, clause `drought_in_force_at_onset`: wrong answer (asked for latest_at_or_before; it gives same_inputs_same_result).
- `find_facilities_near_soundings`, clause `find_facilities_within_radius`: wrong answer (asked for within_radius; it gives same_inputs_same_result).
- `find_maintenance_at_detection`, clause `find_maintenance_covering_detections`: wrong answer (asked for overlaps_the_query; it gives same_inputs_same_result).
- `find_scenes_over_site`, clause `keep_scenes_over_site`: wrong answer (asked for overlaps_the_query; it gives same_inputs_same_result).
- `follow_flooded_areas`, clause `link_flooded_areas`: wrong answer (asked for same_label_for_the_same_feature; it gives same_inputs_same_result).
- `gauge_hours_for_altimeter_passes`, clause `gauge_hour_at_each_pass`: wrong answer (asked for latest_at_or_before; it gives same_inputs_same_result).
- `rank_facilities_by_unreported_methane`, clause `attribute_plumes`: wrong answer (asked for one_partner_or_none; it gives same_inputs_same_result).
- `reuse_pipeline_results`, clause `reuse_stored_results`: admitted. A feasible plan uses it, but a faster one was chosen. On `cluster_32_nodes` it is in the plan selection chose.
- `track_ocean_eddies`, clause `link_eddies_in_time`: wrong answer (asked for same_label_for_the_same_feature; it gives same_inputs_same_result).
- `where_does_unemployment_stand_now`, clause `which_reading_was_out_on_the_day`: wrong answer (asked for latest_at_or_before; it gives same_inputs_same_result).

## In GeoStack

**jejjohnson/pipekit** (Core), read.
- [`Operator`](https://github.com/jejjohnson/pipekit/blob/b2f3043b25388484aac58bde956f8eb982ccdf2d/packages/pipekit-ops/src/pipekit_ops/core/_operator.py#L124) in `packages/pipekit-ops/src/pipekit_ops/core/_operator.py`

How the code differs from this entry:
Running again is calling the step itself, the operator a Cache would wrap; nothing chooses between the two by what a lookup costs.

## Other notations

```tex
\rOut{r_j} = \rPar{\op{step}}(\rIn{q_j}), \text{ for every request } j, \text{ nothing kept}
```

```python
result = step(inputs)
```

```jax
def recompute_on_request(request: Float[Array, "query"], *, step: Callable[[Float[Array, ""]], Float[Array, ""]]) -> Float[Array, "query"]:
    # r_j = step(q_j), for every request
    stored_result = jax.vmap(step)(request)
    return stored_result
```

```rust
fn recompute_on_request(request: ArrayView1<f64>, step: impl Fn(f64) -> f64) -> Array1<f64> {
    // r_j = step(q_j), for every request
    request.mapv(step)
}
```

## Sources

No published source: it is the plain baseline that caches are compared with; the caches have theirs under content_addressed_cache.
