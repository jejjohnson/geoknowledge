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
θ = argmin_θ Σᵢ (g_θ(s_{y,i}) − yᵢ)², by Adam on batches of B observations;  g_θ(s) = W_L z_L + b_L, z₀ = s, z_{l+1} = sin(ω₀ (W_l z_l + b_l));  x̂_c = g_θ(s_{x,c})
```

## Contract

The contract `gridded_mean_from_observations`, shared with [`inverse_distance_weighting`](inverse_distance_weighting.md).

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
- `fill_a_cloudy_season_in_the_gulf_stream`, clause `reconstruct_under_clouds`: wrong answer (asked for best_estimate; it gives field_with_smooth_derivatives).
- `fill_cloud_gaps_sst`, clause `reconstruct_under_clouds`: wrong answer (asked for best_estimate; it gives field_with_smooth_derivatives).
- `fill_florida_current_gaps`, clause `fill_transport_gaps`: wrong answer (asked for calibrated_interval; it gives field_with_smooth_derivatives).
- `fill_the_clouds_of_one_pass`, clause `fill_one_pass_under_clouds`: wrong answer (asked for calibrated_interval; it gives field_with_smooth_derivatives).
- `find_dominant_tides`, clause `fill_gauge_gaps`: wrong answer (asked for between_neighbours; it gives field_with_smooth_derivatives).
- `heat_content_of_a_profile`, clause `interpolate_profile_smoothly`: wrong answer (asked for smooth_through_every_value; it gives field_with_smooth_derivatives).
- `height_with_the_help_of_temperature`, clause `fill_height_from_shared_patterns`: wrong answer (asked for best_estimate; it gives field_with_smooth_derivatives).
- `map_methane_column`, clause `map_xch4`: wrong answer (asked for calibrated_interval; it gives field_with_smooth_derivatives).
- `map_sea_surface_height`, clause `map_sla`: wrong answer (asked for calibrated_interval; it gives field_with_smooth_derivatives).
- `map_the_mean_daytime_high`, clause `map_mean_high`: wrong answer (asked for best_linear_estimate; it gives field_with_smooth_derivatives).
- `neural_field_of_gulf_stream_sla`, clause `fit_neural_field_to_sla`: admitted. It is in the plan selection chose.
- `smooth_a_fast_thermistor`, clause `estimate_thermistor_temperature`: wrong answer (asked for calibrated_interval; it gives field_with_smooth_derivatives).

## In GeoStack

**jejjohnson/geonnax** (GeoML), read.
- [`SIREN`](https://github.com/jejjohnson/geonnax/blob/463beeb13050edadc16cbccded61a3c94a6cf6c6/src/geonnax/_src/fields/_siren.py#L338) in `src/geonnax/_src/fields/_siren.py`

How the code differs from this entry:
The network alone, with the initialisation of each layer; fitting it to the observations is the caller's training loop.

## Other notations

```tex
\rEst{\gvect{\theta}} = \op{argmin}_{\gvect{\theta}} \sum_{i} (g_{\gvect{\theta}}(\rIn{\vect{s}_{y,i}}) - \rIn{y_i})^2
g_{\gvect{\theta}}(\vect{s}) = \mat{W}_L \vect{z}_L + \vect{b}_L, \text{ with } \vect{z}_0 = \vect{s} \text{ and } \vect{z}_{l+1} = \sin(\rPar{\omega_0} (\mat{W}_l \vect{z}_l + \vect{b}_l))
\rOut{\hat{x}_c} = g_{\rEst{\gvect{\theta}}}(\rIn{\vect{s}_{x,c}})
```

```jax
def sine_activated_neural_field(
    obs_values: Float[Array, "obs"],
    obs_locations: Float[Array, "obs coord"],
    grid_locations: Float[Array, "cell coord"],
    *,
    layers: int = 5,
    width: int = 256,
    first_frequency: float = 30.0,
    steps: int,
    batch_size: int = 4096,
    learning_rate: float = 1e-4,
    key: PRNGKeyArray,
) -> Float[Array, "cell"]:
    # SIREN's start: U(−1/n, 1/n) for the first layer, U(±√(6/n) / ω₀) for the others
    sizes = [obs_locations.shape[1]] + [width] * layers + [1]
    params = []
    for index, (fan_in, fan_out) in enumerate(zip(sizes[:-1], sizes[1:])):
        key, weight_key, bias_key = jax.random.split(key, 3)
        bound = 1 / fan_in if index == 0 else jnp.sqrt(6 / fan_in) / first_frequency
        weight = jax.random.uniform(
            weight_key, (fan_in, fan_out), minval=-bound, maxval=bound
        )
        bias = jax.random.uniform(bias_key, (fan_out,), minval=-bound, maxval=bound)
        params.append((weight, bias))

    def field(params, locations):
        # z_{l+1} = sin(ω₀ (W_l z_l + b_l)) from z₀ = s, ω₀ in every sine layer as the
        # start above assumes; g = W_L z_L + b_L
        hidden = locations
        for weight, bias in params[:-1]:
            hidden = jnp.sin(
                first_frequency * (einx.dot("n a, a b -> n b", hidden, weight) + bias)
            )
        weight, bias = params[-1]
        return (einx.dot("n a, a b -> n b", hidden, weight) + bias)[:, 0]

    def loss(params, chosen):
        # Σᵢ (g_θ(s_{y,i}) − yᵢ)², as a mean over a batch of the observations
        return jnp.mean(
            (field(params, obs_locations[chosen]) - obs_values[chosen]) ** 2
        )

    # θ = argmin, by Adam
    optimiser = optax.adam(learning_rate)

    batch = min(batch_size, obs_values.shape[0])

    def update(carry, subkey):
        params, state = carry
        # B of the N observations, drawn afresh at every step (with replacement, so a
        # step costs B and not a shuffle of all N)
        chosen = jax.random.randint(subkey, (batch,), 0, obs_values.shape[0])
        gradient = jax.grad(loss)(params, chosen)
        changes, state = optimiser.update(gradient, state)
        return (optax.apply_updates(params, changes), state), None

    keys = jax.random.split(key, steps)
    (params, _), _ = jax.lax.scan(update, (params, optimiser.init(params)), keys)
    # x̂_c = g_θ(s_{x,c})
    mean = field(params, grid_locations)
    return mean
```

## Principles it rests on

- `sampling_adequacy`: A result computed from the sampled part of a field says nothing about the part that was not sampled.
- `training_variability`: Training the same network twice from different random seeds gives different models, so a change of setting is an improvement only when its gain exceeds that spread.

## Sources

- Sitzmann et al. (2020), Implicit neural representations with periodic activation functions, NeurIPS 33
- Johnson et al. (2022), Neural fields for fast and scalable interpolation of geophysical ocean variables, NeurIPS ML4PS workshop, [arXiv:2211.10444](https://arxiv.org/abs/2211.10444)
