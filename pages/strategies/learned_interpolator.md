# learned_interpolator

Taught in: scientific ml (chapter 4).

Sits at: inference amortized (inference stack, replace tier), step regression.

Verb: `map`, a kind of `estimation`.
Rung: model.
Layer: general.

A fitted network that maps sparse observations to a field and its uncertainty, such as 4DVarNet.

## What the name hides

The data it was trained on: a field unlike those, or observations laid out another way, gives an answer with no warning, and its uncertainty is calibrated only on fields like the ones it was trained on.

## In maths

```text
(x̂, v) = g_θ(y, S_y, S_x), θ fitted beforehand on fields with a known truth
```

## Contract

The contract `gridded_mean_and_variance_from_observations`, shared with [`local_optimal_interpolation`](local_optimal_interpolation.md), [`optimal_interpolation`](optimal_interpolation.md), [`sparse_precision_mapping`](sparse_precision_mapping.md).

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `obs_values` | (obs) | `{value}` |
| input | `obs_locations` | (obs, coord) | `{length}` |
| input | `grid_locations` | (cell, coord) | `{length}` |
| output | `mean` | (cell) | `{value}` |
| output | `variance` | (cell) | `{value}2` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `distribution` | `calibrated_interval` | `trained_model_available` = True |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `1e5*N` | illustrative |
| memory | `1e3*N` | illustrative |
| accuracy | `data_dependent` |  |

## Where it is used

- `argo_profile_at_every_metre`, clause `interpolate_profile_smoothly`: wrong answer (asked for smooth_through_every_value; it gives calibrated_interval).
- `fill_a_cloudy_season_in_the_gulf_stream`, clause `reconstruct_under_clouds`: wrong answer (asked for best_estimate; it gives calibrated_interval).
- `fill_cloud_gaps_sst`, clause `reconstruct_under_clouds`: wrong answer (asked for best_estimate; it gives calibrated_interval).
- `fill_florida_current_gaps`, clause `fill_transport_gaps`: undetermined (needs trained_model_available, which the sentence does not declare).
- `fill_the_clouds_of_one_pass`, clause `fill_one_pass_under_clouds`: undetermined (needs trained_model_available, which the sentence does not declare).
- `find_dominant_tides`, clause `fill_gauge_gaps`: wrong answer (asked for between_neighbours; it gives calibrated_interval).
- `heat_content_of_a_profile`, clause `interpolate_profile_smoothly`: wrong answer (asked for smooth_through_every_value; it gives calibrated_interval).
- `height_with_the_help_of_temperature`, clause `fill_height_from_shared_patterns`: wrong answer (asked for best_estimate; it gives calibrated_interval).
- `map_methane_column`, clause `map_xch4`: undetermined (needs trained_model_available, which the sentence does not declare).
- `map_sea_surface_height`, clause `map_sla`: undetermined (needs trained_model_available, which the sentence does not declare).
- `map_the_mean_daytime_high`, clause `map_mean_high`: wrong answer (asked for best_linear_estimate; it gives calibrated_interval).
- `neural_field_of_gulf_stream_sla`, clause `fit_neural_field_to_sla`: wrong answer (asked for field_with_smooth_derivatives; it gives calibrated_interval).
- `smooth_a_fast_thermistor`, clause `estimate_thermistor_temperature`: undetermined (needs trained_model_available, which the sentence does not declare).

## In GeoStack

**jejjohnson/vardax** (GeoML), read.
- [`learned_descent`](https://github.com/jejjohnson/vardax/blob/1b3e9be72a32fc7aa85dbe2fe88d3546abe651dd/src/vardax/_src/descent.py#L114) in `src/vardax/_src/descent.py`
- [`solve_4dvarnet_1d_fixedpoint`](https://github.com/jejjohnson/vardax/blob/1b3e9be72a32fc7aa85dbe2fe88d3546abe651dd/src/vardax/_src/solver.py#L72) in `src/vardax/_src/solver.py`

How the code differs from this entry:
These are the solver loops of 4DVarNet.
Whether they return an uncertainty was not checked.

## Other notations

```tex
(\rOut{\hat{\vect{x}}}, \rOut{\vect{v}}) = g_{\rPar{\gvect{\theta}}}(\rIn{\vect{y}}, \rIn{\mat{S}_y}, \rIn{\mat{S}_x})
```

```jax
def learned_interpolator(
    obs_values: Float[Array, "obs"],
    obs_locations: Float[Array, "obs coord"],
    grid_locations: Float[Array, "cell coord"],
    *,
    network: Callable,
) -> tuple[Float[Array, "cell"], Float[Array, "cell"]]:
    # (x̂, v) = g_θ(y, S_y, S_x), the weights θ inside the trained network
    mean, variance = network(obs_values, obs_locations, grid_locations)
    return mean, variance
```

## Principles it rests on

- `sampling_adequacy`: A result computed from the sampled part of a field says nothing about the part that was not sampled.
- `regression_to_the_mean`: A model fitted by its average squared error gives little weight to rare extremes, so it predicts them closer to the mean than they were.
- `training_variability`: Training the same network twice from different random seeds gives different models, so a change of setting is an improvement only when its gain exceeds that spread.
- `coupled_hyperparameters`: Some settings of training act together, as the batch size and the learning rate do, so tuning one while the other is held fixed misjudges both.

## Sources

- Fablet et al. (2021), J. Adv. Model. Earth Syst. 13, e2021MS002572, [doi:10.1029/2021MS002572](https://doi.org/10.1029/2021MS002572)
