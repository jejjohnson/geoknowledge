# inverse_distance_weighting

Taught in: algorithms (chapter 21).

Verb: `map`, a kind of `estimation`.
Rung: primitive.
Layer: general.

Average of the observations, each weighted by a power of its inverse distance to the cell.

## What the name hides

The power, which sets how fast a weight falls with distance and which nothing in the data decides.
That it gives no error.
And that every estimate lies between the smallest and the largest observation, so it cannot show a peak that no observation hit.

## In maths

```text
d_{c,i} = ‖s_{x,c} − s_{y,i}‖;  w_{c,i} = d_{c,i}^(−p);  x̂_c = Σ_i w_{c,i} yᵢ / Σ_i w_{c,i}, or the observation itself at distance zero
```

## Contract

The contract `gridded_mean_from_observations`, shared with [`sine_activated_neural_field`](sine_activated_neural_field.md).

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `obs_values` | (obs) | `{value}` |
| input | `obs_locations` | (obs, coord) | `{length}` |
| input | `grid_locations` | (cell, coord) | `{length}` |
| output | `mean` | (cell) | `{value}` |

Settings: `power` = `2`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `weighted_average` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `N*M` | illustrative |
| memory | `N + M` | illustrative |
| accuracy | `data_dependent` |  |

## Where it is used

- `argo_profile_at_every_metre`, clause `interpolate_profile_smoothly`: wrong answer (asked for smooth_through_every_value; it gives weighted_average).
- `fill_a_cloudy_season_in_the_gulf_stream`, clause `reconstruct_under_clouds`: wrong answer (asked for best_estimate; it gives weighted_average).
- `fill_cloud_gaps_sst`, clause `reconstruct_under_clouds`: wrong answer (asked for best_estimate; it gives weighted_average).
- `fill_florida_current_gaps`, clause `fill_transport_gaps`: wrong answer (asked for calibrated_interval; it gives weighted_average).
- `fill_the_clouds_of_one_pass`, clause `fill_one_pass_under_clouds`: wrong answer (asked for calibrated_interval; it gives weighted_average).
- `find_dominant_tides`, clause `fill_gauge_gaps`: wrong answer (asked for between_neighbours; it gives weighted_average).
- `heat_content_of_a_profile`, clause `interpolate_profile_smoothly`: wrong answer (asked for smooth_through_every_value; it gives weighted_average).
- `height_with_the_help_of_temperature`, clause `fill_height_from_shared_patterns`: wrong answer (asked for best_estimate; it gives weighted_average).
- `map_methane_column`, clause `map_xch4`: wrong answer (asked for calibrated_interval; it gives weighted_average).
- `map_sea_surface_height`, clause `map_sla`: wrong answer (asked for calibrated_interval; it gives weighted_average).
- `map_the_mean_daytime_high`, clause `map_mean_high`: wrong answer (asked for best_linear_estimate; it gives weighted_average).
- `neural_field_of_gulf_stream_sla`, clause `fit_neural_field_to_sla`: wrong answer (asked for field_with_smooth_derivatives; it gives weighted_average).
- `smooth_a_fast_thermistor`, clause `estimate_thermistor_temperature`: wrong answer (asked for calibrated_interval; it gives weighted_average).

## In GeoStack

**jejjohnson/geotoolz** (GeoStack), read.
- [`inverse_distance`](https://github.com/jejjohnson/geotoolz/blob/d66f30608ea1e6c9394b67b78811dbf30a3e9fae/packages/geotoolz-ops/src/geoops/_src/scattered.py#L77) in `packages/geotoolz-ops/src/geoops/_src/scattered.py`

How the code differs from this entry:
It uses the k nearest sources within a radius, and delegates the arithmetic to functax.

## Other notations

```tex
\rEst{d_{c,i}} = \Vert \rIn{\vect{s}_{x,c}} - \rIn{\vect{s}_{y,i}} \Vert, \text{ and } \rEst{w_{c,i}} = \rEst{d_{c,i}}^{-\rPar{p}}
\rOut{\hat{x}_c} = \frac{\sum_i \rEst{w_{c,i}} \rIn{y_i}}{\sum_i \rEst{w_{c,i}}}, \text{ or } \rIn{y_i} \text{ where } \rEst{d_{c,i}} = 0
```

```numpy
distance = np.linalg.norm(grid_locations[:, None] - obs_locations[None], axis=-1)
weights = distance**-power
mean = weights @ obs_values / weights.sum(axis=1)
```

```jax
def inverse_distance_weighting(
    obs_values: Float[Array, "obs"],
    obs_locations: Float[Array, "obs coord"],
    grid_locations: Float[Array, "cell coord"],
    *,
    power: float = 2.0,
) -> Float[Array, "cell"]:
    # d_{c,i} = ‖s_{x,c} − s_{y,i}‖
    offset = einx.subtract(
        "cell coord, obs coord -> cell obs coord", grid_locations, obs_locations
    )
    squared = einx.sum("cell obs [coord]", offset**2)
    # w_{c,i} = d^(−p), with a safe distance where it is zero so no weight or gradient
    # is infinite
    on_top = squared == 0
    safe = jnp.sqrt(jnp.where(on_top, 1.0, squared))
    weights = jnp.where(on_top, 0.0, safe**-power)
    # x̂_c = Σ w y / Σ w, with a safe total where every weight is zero (the cell sits on
    # observations) so the branch not taken gives no NaN gradient
    total = einx.sum("cell [obs]", weights)
    safe_total = jnp.where(total > 0, total, 1.0)
    blended = einx.dot("cell obs, obs -> cell", weights, obs_values) / safe_total
    # a cell on an observation takes its value (the mean, if several sit there)
    hits = einx.sum("cell [obs]", on_top)
    exact = einx.dot("cell obs, obs -> cell", on_top, obs_values) / jnp.maximum(hits, 1)
    mean = jnp.where(hits > 0, exact, blended)
    return mean
```

```rust
fn inverse_distance_weighting(
    obs_values: ArrayView1<f64>,
    obs_locations: ArrayView2<f64>,
    grid_locations: ArrayView2<f64>,
    power: f64,
) -> Array1<f64> {
    Array1::from_shape_fn(grid_locations.nrows(), |c| {
        let (mut weighted, mut total, mut exact, mut hits) = (0.0, 0.0, 0.0, 0.0);
        for (location, &value) in obs_locations.rows().into_iter().zip(obs_values.iter()) {
            // d_{c,i} = ‖s_{x,c} − s_{y,i}‖, and w_{c,i} = d^(−p)
            let distance = (&grid_locations.row(c) - &location)
                .mapv(|v| v * v)
                .sum()
                .sqrt();
            if distance == 0.0 {
                exact += value;
                hits += 1.0;
                continue;
            }
            let weight = distance.powf(-power);
            weighted += weight * value;
            total += weight;
        }
        // x̂_c = Σ w y / Σ w, or the observation itself at distance zero
        if hits > 0.0 {
            exact / hits
        } else {
            weighted / total
        }
    })
}
```

## Principles it rests on

- `sampling_adequacy`: A result computed from the sampled part of a field says nothing about the part that was not sampled.

## Sources

- Shepard (1968), A two-dimensional interpolation function for irregularly-spaced data, Proceedings of the 1968 23rd ACM national conference, 517–524, [doi:10.1145/800186.810616](https://doi.org/10.1145/800186.810616)
