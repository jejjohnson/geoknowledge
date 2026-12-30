# upwind_weighted_match

Verb: `matching`.
Rung: algorithm.
Layer: general.

Pair each element with the candidate that best explains it, scoring every nearby candidate by how far it is and how well it lines up with a given direction of travel.

## What the name hides

The score: how fast it falls with distance and with the angle off the direction, and that a direction with a large error makes the score flat and the match a guess.

## Steps

The name stands for these steps, joined by `for_each`.

|  | Step | Verb | What it does |
| --- | --- | --- | --- |
| 1 | [`nearest_observations`](nearest_observations.md) | `select` | The few points of a set that lie closest to a given location. |

## In maths

```text
j(i) = argmax_j w(‖a_i − b_j‖) v(θ_ij) over the K nearest b_j within d_max, with w(d) = 1 − d / d_max and v(θ) = (1 + cos θ) / 2, θ_ij the angle between a_i − b_j (from the candidate to the element) and the direction of travel u_i; −1 when none is within d_max
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `left` | ({left}, coord) | `{length}` |
| input | `right` | ({right}, coord) | `{length}` |
| input | `direction` | ({left}) | `degree` |
| output | `partner` | ({left}) | `1` |

Settings: `max_distance` = `2000.0`, `candidates` = `10`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `assignment` | `one_partner_or_none` | `wind_direction_known` = True |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `100*nl*nr` | illustrative |
| memory | `2*nr` | illustrative |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `align_2022_with_2003`, clause `align_two_heatwaves`: wrong answer (asked for least_total_difference; it gives one_partner_or_none).
- `argo_floats_near_crossovers`, clause `floats_within_radius_of_crossovers`: wrong answer (asked for within_radius; it gives one_partner_or_none).
- `attach_wind_to_detections`, clause `attach_wind_steps`: wrong answer (asked for latest_at_or_before; it gives one_partner_or_none).
- `drought_at_each_heatwave_onset`, clause `drought_in_force_at_onset`: wrong answer (asked for latest_at_or_before; it gives one_partner_or_none).
- `find_facilities_near_soundings`, clause `find_facilities_within_radius`: wrong answer (asked for within_radius; it gives one_partner_or_none).
- `find_maintenance_at_detection`, clause `find_maintenance_covering_detections`: wrong answer (asked for overlaps_the_query; it gives one_partner_or_none).
- `find_scenes_over_site`, clause `keep_scenes_over_site`: wrong answer (asked for overlaps_the_query; it gives one_partner_or_none).
- `follow_flooded_areas`, clause `link_flooded_areas`: wrong answer (asked for same_label_for_the_same_feature; it gives one_partner_or_none).
- `gauge_hours_for_altimeter_passes`, clause `gauge_hour_at_each_pass`: wrong answer (asked for latest_at_or_before; it gives one_partner_or_none).
- `rank_facilities_by_unreported_methane`, clause `attribute_plumes`: admitted. It is in the plan selection chose.
- `reuse_pipeline_results`, clause `reuse_stored_results`: wrong answer (asked for same_inputs_same_result; it gives one_partner_or_none).
- `track_ocean_eddies`, clause `link_eddies_in_time`: wrong answer (asked for same_label_for_the_same_feature; it gives one_partner_or_none).
- `where_does_unemployment_stand_now`, clause `which_reading_was_out_on_the_day`: wrong answer (asked for latest_at_or_before; it gives one_partner_or_none).

## In GeoStack

Searched for and not found.
Searched: The four capability indexes of the stack (docs/api/capabilities*.md) for "attribut", "match", "join", "contains" and "within".
Nothing pairs a plume with a source.
The words appear only for histograms, raster windows and quality checks.

## Other notations

```tex
\rEst{\vect{u}_i} = (\sin \rIn{\phi_i}, \cos \rIn{\phi_i}), \text{ and } \cos \rEst{\theta_{ij}} = \frac{(\rIn{\vect{a}_i} - \rIn{\vect{b}_j}) \cdot \rEst{\vect{u}_i}}{\Vert \rIn{\vect{a}_i} - \rIn{\vect{b}_j} \Vert}
\rOut{j(i)} = \mathrm{argmax}_j \left( 1 - \frac{\Vert \rIn{\vect{a}_i} - \rIn{\vect{b}_j} \Vert}{\rPar{d_{\max}}} \right) \frac{1 + \cos \rEst{\theta_{ij}}}{2}, \text{ over the } \rPar{K} \text{ nearest within } \rPar{d_{\max}}; -1 \text{ if none}
```

```numpy
partner = candidates[np.argmax(distance_weight * alignment_weight, axis=1)]
```

```jax
def upwind_weighted_match(
    left: Float[Array, "left coord"],
    right: Float[Array, "right coord"],
    direction: Float[Array, "left"],
    *,
    max_distance: float,
    candidates: int,
) -> Int[Array, "left"]:
    # no candidates: nothing has a partner
    if right.shape[0] == 0:
        return jnp.full(left.shape[0], -1)
    # u_i = (sin φ_i, cos φ_i), φ_i clockwise from north
    angle = jnp.deg2rad(direction)
    travel = jnp.stack([jnp.sin(angle), jnp.cos(angle)], axis=-1)
    # a_i − b_j, from each candidate to the element
    offset = left[:, None] - right[None]
    distance = jnp.sqrt(einx.sum("i j [coord]", offset**2))
    # cos θ_ij, taken as 1 where the two points coincide
    along = einx.dot("i j coord, i coord -> i j", offset, travel)
    cosine = jnp.where(
        distance > 0, along / jnp.where(distance > 0, distance, 1.0), 1.0
    )
    # w(d) v(θ) = (1 − d / d_max)(1 + cos θ)/2
    score = (1 - distance / max_distance) * (1 + cosine) / 2
    # only the K nearest within d_max are scored
    kept = min(candidates, right.shape[0])
    _, nearest = jax.lax.top_k(-distance, kept)
    near_score = jnp.take_along_axis(score, nearest, axis=-1)
    near_distance = jnp.take_along_axis(distance, nearest, axis=-1)
    near_score = jnp.where(near_distance <= max_distance, near_score, -jnp.inf)
    best = jnp.argmax(near_score, axis=-1)
    chosen = jnp.take_along_axis(nearest, best[:, None], axis=-1)[:, 0]
    partner = jnp.where(jnp.isfinite(jnp.max(near_score, axis=-1)), chosen, -1)
    return partner
```

```rust
fn upwind_weighted_match(
    left: ArrayView2<f64>,
    right: ArrayView2<f64>,
    direction: ArrayView1<f64>,
    max_distance: f64,
    candidates: usize,
) -> Array1<isize> {
    Array1::from_shape_fn(left.nrows(), |i| {
        // u_i = (sin φ_i, cos φ_i), φ_i clockwise from north
        let angle = direction[i].to_radians();
        let travel = [angle.sin(), angle.cos()];
        let gap = |j: usize| (&left.row(i) - &right.row(j)).mapv(|d| d * d).sum().sqrt();
        // only the K nearest within d_max are scored
        let mut near: Vec<usize> = (0..right.nrows()).collect();
        near.sort_by(|&a, &b| gap(a).partial_cmp(&gap(b)).unwrap().then(a.cmp(&b)));
        near.truncate(candidates);
        near.retain(|&j| gap(j) <= max_distance);
        // w(d) v(θ) = (1 − d / d_max)(1 + cos θ)/2, cos θ = 1 where the points coincide
        let score = |j: usize| {
            let d = gap(j);
            let along = (left[[i, 0]] - right[[j, 0]]) * travel[0]
                + (left[[i, 1]] - right[[j, 1]]) * travel[1];
            let cosine = if d > 0.0 { along / d } else { 1.0 };
            (1.0 - d / max_distance) * (1.0 + cosine) / 2.0
        };
        // the best score, the first of equal ones
        near.iter()
            .copied()
            .fold(None, |best: Option<usize>, j| match best {
                Some(b) if score(b) >= score(j) => Some(b),
                _ => Some(j),
            })
            .map_or(-1, |j| j as isize)
    })
}
```

## Principles it rests on

- `non_uniqueness`: Different causes can produce the same observation, so an inversion needs prior information to choose.
- `error_propagation`: The error of a product is dominated by its least certain factor.

## Sources

No published source: the score, which weighs distance against the angle off the wind, is this project's own and has not been compared with a published one.
