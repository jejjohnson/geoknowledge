# content_addressed_cache

Also called: memoisation.

Taught in: orchestration (chapter 13).

Lives: at rest.

Verb: `matching`.
Rung: primitive.
Layer: general.

Skip a computation when its result for the same inputs is already stored, by looking it up under a hash of those inputs.

## What the name hides

What goes into the hash.
Leave out the code version, a setting or a random seed, and a stale result comes back as if fresh, with no error.
Put a timestamp in, and nothing is ever reused.

## In maths

```text
result = store[h(inputs, code, settings)] when present; otherwise compute it and store it, h SHA-256 over the input's bytes, the code's version and the settings, each length-prefixed so that no two triples run together
```

## Contract

The contract `result_for_a_request`, shared with [`recompute_on_request`](recompute_on_request.md).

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
| time | `100*m` | illustrative |
| memory | `m` | illustrative |
| accuracy | `0.0` | derived: a hit returns the bytes the same inputs, code and settings produced before; only a SHA-256 collision could return another result |
| storage | `b*m` | derived: the m results are kept, b bytes each |
| io | `m` | derived: one read of the store for each of the m requests |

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
- `reuse_pipeline_results`, clause `reuse_stored_results`: admitted. It is in the plan selection chose. On `cluster_32_nodes` it is not in the plan selection chose.
- `track_ocean_eddies`, clause `link_eddies_in_time`: wrong answer (asked for same_label_for_the_same_feature; it gives same_inputs_same_result).
- `where_does_unemployment_stand_now`, clause `which_reading_was_out_on_the_day`: wrong answer (asked for latest_at_or_before; it gives same_inputs_same_result).

## In GeoStack

**jejjohnson/pipekit** (Core), read.
- [`Cache`](https://github.com/jejjohnson/pipekit/blob/b2f3043b25388484aac58bde956f8eb982ccdf2d/packages/pipekit-ops/src/pipekit_ops/operators/_cache.py#L47) in `packages/pipekit-ops/src/pipekit_ops/operators/_cache.py`
- [`pipeline_hash`](https://github.com/jejjohnson/pipekit/blob/b2f3043b25388484aac58bde956f8eb982ccdf2d/packages/pipekit-ops/src/pipekit_ops/saving/_hashing.py#L95) in `packages/pipekit-ops/src/pipekit_ops/saving/_hashing.py`

## Other notations

```tex
\rEst{k_j} = \op{SHA256}(\rIn{q_j}, \text{code}, \text{settings})
\rOut{r_j} = \rSta{\op{store}}[\rEst{k_j}] \text{ if } \rEst{k_j} \in \rSta{\op{store}}, \text{ else } \rSta{\op{store}}[\rEst{k_j}] \leftarrow \rPar{\op{step}}(\rIn{q_j})
```

```python
key = hashlib.sha256(repr((inputs, code_version, settings)).encode()).hexdigest()
```

```rust
fn content_addressed_cache(
    request: ArrayView1<f64>,
    code: &str,
    settings: &str,
    store: &mut HashMap<[u8; 32], f64>,
    step: impl Fn(f64) -> f64,
) -> Array1<f64> {
    let results: Vec<f64> = request
        .iter()
        .map(|&input| {
            // k = SHA-256 of the input, the code's version and the settings, each length-prefixed
            let mut hasher = Sha256::new();
            hasher.update(input.to_le_bytes());
            for part in [code, settings] {
                hasher.update((part.len() as u64).to_le_bytes());
                hasher.update(part.as_bytes());
            }
            let key: [u8; 32] = hasher.finalize().into();
            // r = store[k] when present; otherwise compute it and store it
            *store.entry(key).or_insert_with(|| step(input))
        })
        .collect();
    Array1::from(results)
}
```

## Sources

- Michie (1968), “Memo” Functions and Machine Learning, Nature 218, 19–22, [doi:10.1038/218019a0](https://doi.org/10.1038/218019a0)
- Mokhov, Mitchell and Peyton Jones (2018), Build systems à la carte, Proceedings of the ACM on Programming Languages 2, 1–29, [doi:10.1145/3236774](https://doi.org/10.1145/3236774)
