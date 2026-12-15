# sine_activated_neural_field

Also called: SIREN, neural field, implicit neural representation.

Lives: in memory.

Verb: `map`, a kind of `estimation`.
Rung: model.
Layer: general.

Fit a network with sine activations that maps coordinates (space and time) to the field, on the observations alone, then evaluate it anywhere; its derivatives are smooth and exact, so gradients of the map are usable.

## What the name hides

The frequency of the first layer, which sets the finest scale it can fit: too high and it fits the noise between the tracks, too low and it smooths the eddies.
That nothing holds it near a prior away from the data, so it can oscillate in the gaps.
That two fits from different seeds differ, and that the fit is an optimisation with its own stopping rule.

## In maths

```text
x̂(s, t) = g_θ(s, t),  θ = argmin Σ_n (g_θ(s_n, t_n) − y_n)²,  g of sine layers
```

## Contract

The contract `gridded_mean_from_observations`, shared with [`inverse_distance_weighting`](inverse_distance_weighting.md), [`variational_assimilation`](variational_assimilation.md).

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `obs_values` | (obs) | `{value}` |
| input | `obs_locations` | (obs, coord) | `{length}` |
| input | `grid_locations` | (cell, coord) | `{length}` |
| output | `mean` | (cell) | `{value}` |

Settings: `layers` = `5`, `width` = `256`, `first_frequency` = `30.0`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `field_with_smooth_derivatives` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `K*B*P + M*P` | illustrative |
| memory | `N + P` | illustrative |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `argo_profile_at_every_metre`, clause `interpolate_profile_smoothly`: wrong answer (asked for smooth_through_every_value; it gives field_with_smooth_derivatives).
- `fill_cloud_gaps_sst`, clause `reconstruct_under_clouds`: wrong answer (asked for best_estimate_per_cell; it gives field_with_smooth_derivatives).
- `find_dominant_tides`, clause `fill_gauge_gaps`: wrong answer (asked for between_neighbours; it gives field_with_smooth_derivatives).
- `heat_content_of_a_profile`, clause `interpolate_profile_smoothly`: wrong answer (asked for smooth_through_every_value; it gives field_with_smooth_derivatives).
- `map_methane_column`, clause `map_xch4`: wrong answer (asked for calibrated_interval_per_cell; it gives field_with_smooth_derivatives).
- `map_sea_surface_height`, clause `map_sla`: wrong answer (asked for calibrated_interval_per_cell; it gives field_with_smooth_derivatives).
- `neural_field_of_gulf_stream_sla`, clause `fit_neural_field_to_sla`: admitted. It is in the plan selection chose.

## In GeoStack

**jejjohnson/geonnax** (GeoML), read.
- [`SIREN`](https://github.com/jejjohnson/geonnax/blob/463beeb13050edadc16cbccded61a3c94a6cf6c6/src/geonnax/_src/fields/_siren.py#L338) in `src/geonnax/_src/fields/_siren.py`

How the code differs from this entry:
The network alone, with the initialisation of each layer; fitting it to the observations is the caller's training loop.

## Other notations

```tex
\hat{x}(\vect{s}, t) = g_{\gvect{\theta}}(\vect{s}, t)
\vect{z}_1 = \sin(\omega_0 (\mat{W}_0 \vect{s} + \vect{b}_0))
```

```numpy
z = np.sin(omega0 * (coords @ weights[0] + biases[0]))
```

## Principles it rests on

- `sampling_adequacy`: A result computed from the sampled part of a field says nothing about the part that was not sampled.
- `training_variability`: Training the same network twice from different random seeds gives different models, so a change of setting is an improvement only when its gain exceeds that spread.

## Sources

- Sitzmann et al. (2020), Implicit neural representations with periodic activation functions, NeurIPS 33
- Johnson et al. (2022), Neural fields for fast and scalable interpolation of geophysical ocean variables, NeurIPS ML4PS workshop, arXiv:2211.10444
