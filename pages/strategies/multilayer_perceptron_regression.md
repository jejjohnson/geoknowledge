# multilayer_perceptron_regression

Also called: MLP, feed-forward neural network, neural network regression.

Verb: `regress`, a kind of `estimation`.
Rung: model.
Layer: general.

Fit a network of a few dense layers to pairs of inputs and outputs by gradient descent on their misfit, then run it on new inputs.

## What the name hides

The architecture (layers, widths, activations), the training (its step size, batches and when to stop) and how inputs and outputs are scaled, all of which change the answer.
That it is fitted to the pairs it saw: an input unlike them gives an answer with no warning, so it holds only where the new inputs come from the same distribution as the training ones.

## In maths

```text
ŷ = W_L σ(⋯ σ(W_1 x + b_1) ⋯) + b_L, σ the rectifier; θ̂ = argmin_θ Σ_i ‖y_i − ŷ(x_i; θ)‖², by Adam on batches of the samples drawn afresh at each step, from Glorot-uniform weights and zero biases; the inputs and targets used as given, so scaling them is the caller's
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `train_inputs` | ({sample}, {feature}) | `1` |
| input | `train_targets` | ({sample}, {output}) | `{target}` |
| input | `inputs` | ({query}, {feature}) | `1` |
| output | `predictions` | ({query}, {output}) | `{target}` |

Settings: `hidden_layers` = `2`, `width` = `64`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `best_estimate` | `exchangeable` = True |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `6*E*n*P + 2*Q*P` | derived: E passes over n training pairs, each a forward and a backward pass of about 6 operations per parameter, then one forward pass of about 2 per parameter for each of the Q new inputs; P parameters |
| memory | `P + n*(F + Z)` | derived: the P parameters and the n training pairs of F inputs and Z outputs |
| accuracy | `data_dependent` | data dependent |

## Where the bench exercised it

Caveats, not costs: selection ranks plans on the declared numbers above, and each finding holds for the world its scenario built.

| Scenario | Realism | Plan | What the bench found | Evidence |
| --- | --- | --- | --- | --- |
| `madrid_next_day_network_v1` | real truth | multilayer_perceptron_regression | skill 0.01 (baseline), -0.04 (never_saw_heat) | `evidence/geobench/madrid_next_day_network_v1.json` |

## Where it is used

- `chance_of_rain_between_the_stations`, clause `map_the_odds_of_rain`: wrong answer (asked for approximate_posterior; it gives best_estimate).
- `chance_of_rain_tomorrow`, clause `rain_chance_by_temperature_range`: wrong answer (asked for probability_of_an_outcome; it gives best_estimate).
- `did_the_notices_shorten_the_leaks`, clause `plume_share_either_side_of_the_notices`: wrong answer (asked for effect_against_a_comparison_group; it gives best_estimate).
- `estimate_detection_probability`, clause `fit_detection_curve`: wrong answer (asked for probability_of_an_outcome; it gives best_estimate).
- `estimate_sea_level_trend`, clause `fit_sea_level_trend`: wrong answer (asked for calibrated_interval; it gives best_estimate).
- `find_dominant_tides`, clause `fit_tidal_harmonics`: wrong answer (asked for least_squared_misfit; it gives best_estimate).
- `fit_a_background_model_by_minibatches`, clause `fit_background_model`: wrong answer (asked for least_squared_misfit; it gives best_estimate).
- `forecast_next_day_temperature`, clause `learn_next_day_from_past_week`: admitted. It is in the plan selection chose.
- `heatwave_chance_by_soil_moisture`, clause `heatwave_chance_by_deficit`: wrong answer (asked for probability_of_an_outcome; it gives best_estimate).
- `how_fast_does_this_person_clear_it`, clause `fit_the_persons_rates`: wrong answer (asked for penalised_least_squares; it gives best_estimate).
- `how_many_jobs_did_the_wage_rise_cost`, clause `jobs_either_side_of_the_line`: wrong answer (asked for effect_against_a_comparison_group; it gives best_estimate).
- `how_much_el_nino_warms_the_globe`, clause `fit_warming_and_el_nino`: wrong answer (asked for least_squared_misfit; it gives best_estimate).
- `is_this_person_getting_stronger`, clause `fit_the_power_trend`: wrong answer (asked for calibrated_interval; it gives best_estimate).
- `particle_backscatter_profiles_from_floats`, clause `learn_profile_from_surface`: admitted. It is in the plan selection chose.
- `salinity_where_the_float_lost_its_sensor`, clause `learn_salinity_from_temperature`: wrong answer (asked for calibrated_interval; it gives best_estimate).
- `sst_from_iasi_with_input_noise`, clause `retrieve_sst_with_input_noise`: wrong answer (asked for calibrated_interval; it gives best_estimate).
- `will_the_leak_still_be_on`, clause `chance_seen_again_by_wait`: wrong answer (asked for probability_of_an_outcome; it gives best_estimate).
- `yearly_rain_where_there_is_no_gauge`, clause `learn_yearly_rain_from_climate`: wrong answer (asked for calibrated_interval; it gives best_estimate).

## In GeoStack

Searched for and not found.
Searched: geonnax (463beeb) and pyrox (ef0ce2b), for "MLP", "Perceptron" and dense regression networks among public classes. geonnax's NeuralFieldMLP maps coordinates to a field, not features to targets; pyrox has an MLP only in a design-doc example (design_docs/pyrox/examples/nn/regression_masterclass_eqx.py).
No library fits a dense network from inputs to outputs.

## Other notations

```tex
\rEst{g_{\gvect{\theta}}}(\vect{x}) = \mat{W}_L \sigma(\ldots \sigma(\mat{W}_1 \vect{x} + \vect{b}_1) \ldots) + \vect{b}_L, \ \sigma(t) = \max(t, 0)
\rEst{\gvect{\theta}} = \mathrm{argmin}_{\gvect{\theta}} \sum_i \Vert \rIn{\vect{y}_i} - \rEst{g_{\gvect{\theta}}}(\rIn{\vect{x}_i}) \Vert^2 \text{ by } \rPar{E} \text{ Adam steps, and } \rOut{\hat{\vect{y}}_j} = \rEst{g_{\gvect{\theta}}}(\rIn{\vect{x}_{*j}})
```

```sklearn
predictions = MLPRegressor(hidden_layer_sizes=(64, 64)).fit(train_inputs, train_targets).predict(inputs)
```

```jax
def multilayer_perceptron_regression(
    train_inputs: Float[Array, "sample feature"],
    train_targets: Float[Array, "sample output"],
    inputs: Float[Array, "query feature"],
    *,
    hidden_layers: int = 2,
    width: int = 64,
    steps: int = 2000,
    batch_size: int = 200,
    learning_rate: float = 1e-3,
    key: PRNGKeyArray,
) -> Float[Array, "query output"]:
    # Glorot-uniform weights, zero biases
    sizes = [train_inputs.shape[1]] + [width] * hidden_layers + [train_targets.shape[1]]
    params = []
    for fan_in, fan_out in zip(sizes[:-1], sizes[1:]):
        key, weight_key = jax.random.split(key)
        bound = jnp.sqrt(6 / (fan_in + fan_out))
        weight = jax.random.uniform(weight_key, (fan_in, fan_out), minval=-bound, maxval=bound)
        params.append((weight, jnp.zeros(fan_out)))

    def network(params, x):
        # ŷ = W_L σ(⋯ σ(W_1 x + b_1) ⋯) + b_L, σ the rectifier
        hidden = x
        for weight, bias in params[:-1]:
            hidden = jax.nn.relu(einx.dot("n a, a b -> n b", hidden, weight) + bias)
        weight, bias = params[-1]
        return einx.dot("n a, a b -> n b", hidden, weight) + bias

    def loss(params, chosen):
        # Σ_i ‖y_i − ŷ(x_i)‖², as a mean over a batch
        error = network(params, train_inputs[chosen]) - train_targets[chosen]
        return jnp.mean(einx.sum("n [z]", error**2))

    # θ̂ = argmin, by Adam on batches drawn afresh at each step
    optimiser = optax.adam(learning_rate)
    batch = min(batch_size, train_inputs.shape[0])

    def update(carry, subkey):
        params, state = carry
        chosen = jax.random.randint(subkey, (batch,), 0, train_inputs.shape[0])
        changes, state = optimiser.update(jax.grad(loss)(params, chosen), state)
        return (optax.apply_updates(params, changes), state), None

    (params, _), _ = jax.lax.scan(update, (params, optimiser.init(params)), jax.random.split(key, steps))
    # ŷ_j = g_θ̂(x_*j)
    predictions = network(params, inputs)
    return predictions
```

## Principles it rests on

- `sampling_adequacy`: A result computed from the sampled part of a field says nothing about the part that was not sampled.

## Sources

- Sauzède et al. (2016), J. Geophys. Res. Oceans 121(4), 2552–2571, [doi:10.1002/2015JC011408](https://doi.org/10.1002/2015JC011408)
- Sauzède et al. (2020), ISPRS Annals V-2-2020, 949–956, [doi:10.5194/isprs-annals-V-2-2020-949-2020](https://doi.org/10.5194/isprs-annals-V-2-2020-949-2020)
