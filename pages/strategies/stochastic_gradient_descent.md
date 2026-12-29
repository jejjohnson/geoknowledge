# stochastic_gradient_descent

Also called: SGD, minibatch training.

Taught in: scientific ml (chapter 9).

Lives: in memory.

Sits at: inference solve (inference stack, execute tier), step gradient descent.

Verb: `regress`, a kind of `estimation`.
Rung: algorithm.
Layer: general.

Fit the parameters of a model to a large dataset by stepping downhill on the loss of a small random batch at a time.

## What the name hides

The step size and its schedule, which decide whether it converges, where, and how well the result generalises.
That each step follows a noisy slope, so the loss never settles.
And the seed and the order of the batches, which change the answer.

## In maths

```text
ℒ(θ; 𝒟⁽ⁱ⁾) = (1/B) Σ_{n ∈ 𝒟⁽ⁱ⁾} (yₙ − xₙᵀ θ)²;  θ⁽ⁱ⁺¹⁾ = θ⁽ⁱ⁾ − η ∇_θ ℒ(θ⁽ⁱ⁾; 𝒟⁽ⁱ⁾), 𝒟⁽ⁱ⁾ a random batch of B;  β̂ = θ⁽ᴷ⁾
```

## Contract

The contract `weights_from_features`, shared with [`ordinary_least_squares`](ordinary_least_squares.md).

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `features` | ({sample}, feature) | `{value}` |
| input | `targets` | ({sample}) | `{signal}` |
| output | `weights` | (feature) | `{signal}` |

Settings: `learning_rate` = `0.001`, `batch_size` = `64`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `low_loss_on_held_out_data` | none |
| `point_value` | `least_squared_misfit` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `115*K + 0.227*(K*B*p)` | measured, `optax` notation, in `geobench/costs/fourth_batch.json`, timed at B from 64 to 1024, K from 2000 to 8000, p from 8 to 64 |
| memory | `B*p + p` | derived: a batch of B samples of p features, and the p parameters |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `chance_of_rain_between_the_stations`, clause `map_the_odds_of_rain`: wrong answer (asked for approximate_posterior; it gives low_loss_on_held_out_data, least_squared_misfit).
- `chance_of_rain_tomorrow`, clause `rain_chance_by_temperature_range`: wrong answer (asked for probability_of_an_outcome; it gives low_loss_on_held_out_data, least_squared_misfit).
- `did_the_notices_shorten_the_leaks`, clause `plume_share_either_side_of_the_notices`: wrong answer (asked for effect_against_a_comparison_group; it gives low_loss_on_held_out_data, least_squared_misfit).
- `estimate_detection_probability`, clause `fit_detection_curve`: wrong answer (asked for probability_of_an_outcome; it gives low_loss_on_held_out_data, least_squared_misfit).
- `estimate_sea_level_trend`, clause `fit_sea_level_trend`: wrong answer (asked for calibrated_interval; it gives low_loss_on_held_out_data, least_squared_misfit).
- `find_dominant_tides`, clause `fit_tidal_harmonics`: unbound (no binding from the clause's nouns to its contract).
- `fit_a_background_model_by_minibatches`, clause `fit_background_model`: admitted. It is in the plan selection chose.
- `forecast_next_day_temperature`, clause `learn_next_day_from_past_week`: wrong answer (asked for best_estimate; it gives low_loss_on_held_out_data, least_squared_misfit).
- `heatwave_chance_by_soil_moisture`, clause `heatwave_chance_by_deficit`: wrong answer (asked for probability_of_an_outcome; it gives low_loss_on_held_out_data, least_squared_misfit).
- `how_fast_does_this_person_clear_it`, clause `fit_the_persons_rates`: wrong answer (asked for penalised_least_squares; it gives low_loss_on_held_out_data, least_squared_misfit).
- `how_many_jobs_did_the_wage_rise_cost`, clause `jobs_either_side_of_the_line`: wrong answer (asked for effect_against_a_comparison_group; it gives low_loss_on_held_out_data, least_squared_misfit).
- `how_much_el_nino_warms_the_globe`, clause `fit_warming_and_el_nino`: unbound (no binding from the clause's nouns to its contract).
- `is_this_person_getting_stronger`, clause `fit_the_power_trend`: wrong answer (asked for calibrated_interval; it gives low_loss_on_held_out_data, least_squared_misfit).
- `particle_backscatter_profiles_from_floats`, clause `learn_profile_from_surface`: wrong answer (asked for best_estimate; it gives low_loss_on_held_out_data, least_squared_misfit).
- `salinity_where_the_float_lost_its_sensor`, clause `learn_salinity_from_temperature`: wrong answer (asked for calibrated_interval; it gives low_loss_on_held_out_data, least_squared_misfit).
- `sst_from_iasi_with_input_noise`, clause `retrieve_sst_with_input_noise`: wrong answer (asked for calibrated_interval; it gives low_loss_on_held_out_data, least_squared_misfit).
- `will_the_leak_still_be_on`, clause `chance_seen_again_by_wait`: wrong answer (asked for probability_of_an_outcome; it gives low_loss_on_held_out_data, least_squared_misfit).
- `yearly_rain_where_there_is_no_gauge`, clause `learn_yearly_rain_from_climate`: wrong answer (asked for calibrated_interval; it gives low_loss_on_held_out_data, least_squared_misfit).

## In GeoStack

**jejjohnson/vardax** (GeoML), read.
- [`train_step`](https://github.com/jejjohnson/vardax/blob/03554876a7e98a05007057a85b16ab96bc26ac81/src/vardax/_src/training.py#L120) in `src/vardax/_src/training.py`

How the code differs from this entry:
It is the training step of one model, the 4D-Var network, with any optax optimiser; drawing the batches is the caller's.

## Other notations

```tex
\rEst{\mathcal{L}}(\gvect{\theta}; \rEst{\mathcal{D}^{(i)}}) = \frac{1}{\rPar{B}} \sum_{n \in \rEst{\mathcal{D}^{(i)}}} (\rIn{y_n} - \rIn{\vect{x}_n}^\top \gvect{\theta})^2
\rEst{\gvect{\theta}^{(i+1)}} = \rEst{\gvect{\theta}^{(i)}} - \rPar{\eta} \nabla_{\gvect{\theta}} \rEst{\mathcal{L}}(\rEst{\gvect{\theta}^{(i)}}; \rEst{\mathcal{D}^{(i)}})
\rOut{\hat{\gvect{\beta}}} = \rEst{\gvect{\theta}^{(K)}}, \text{ after } \rPar{K} \text{ steps}
```

```optax
for each of K steps: grads = jax.grad(loss)(params, X[batch], y[batch])
updates, opt_state = optimiser.update(grads, opt_state)
params = optax.apply_updates(params, updates)
```

```jax
def stochastic_gradient_descent(
    features: Float[Array, "sample feature"],
    targets: Float[Array, "sample"],
    *,
    learning_rate: float = 0.001,
    batch_size: int = 64,
    steps: int,
    key: PRNGKeyArray,
) -> Float[Array, "feature"]:
    def loss(weights, chosen):
        # ℒ = (1/B) Σ_{n ∈ 𝒟} (yₙ − xₙᵀ θ)²
        fitted = einx.dot("batch feature, feature -> batch", features[chosen], weights)
        return jnp.mean((targets[chosen] - fitted) ** 2)

    def step(weights, subkey):
        # 𝒟⁽ⁱ⁾: B samples drawn at random, and θ⁽ⁱ⁺¹⁾ = θ⁽ⁱ⁾ − η ∇ℒ
        chosen = jax.random.randint(subkey, (batch_size,), 0, features.shape[0])
        return weights - learning_rate * jax.grad(loss)(weights, chosen), None

    start = jnp.zeros(features.shape[1], dtype=features.dtype)
    # β̂ = θ⁽ᴷ⁾
    weights, _ = jax.lax.scan(step, start, jax.random.split(key, steps))
    return weights
```

```rust
fn stochastic_gradient_descent(
    features: ArrayView2<f64>,
    targets: ArrayView1<f64>,
    learning_rate: f64,
    batch_size: usize,
    steps: usize,
    seed: u64,
) -> Array1<f64> {
    let mut rng = StdRng::seed_from_u64(seed);
    let mut weights = Array1::<f64>::zeros(features.ncols());
    for _ in 0..steps {
        // ∇ℒ = −(2/B) Σ_{n ∈ 𝒟} (yₙ − xₙᵀ θ) xₙ over B samples drawn at random
        let mut gradient = Array1::<f64>::zeros(features.ncols());
        for _ in 0..batch_size {
            let n = rng.gen_range(0..features.nrows());
            let misfit = targets[n] - features.row(n).dot(&weights);
            gradient = gradient - (2.0 * misfit / batch_size as f64) * &features.row(n);
        }
        // θ⁽ⁱ⁺¹⁾ = θ⁽ⁱ⁾ − η ∇ℒ
        weights = weights - learning_rate * &gradient;
    }
    weights
}
```

## Principles it rests on

- `sampling_adequacy`: A result computed from the sampled part of a field says nothing about the part that was not sampled.

## Sources

- Robbins and Monro (1951), A Stochastic Approximation Method, The Annals of Mathematical Statistics 22, 400–407, [doi:10.1214/aoms/1177729586](https://doi.org/10.1214/aoms/1177729586)
- Bottou, Curtis and Nocedal (2018), Optimization Methods for Large-Scale Machine Learning, SIAM Review 60, 223–311, [doi:10.1137/16M1080173](https://doi.org/10.1137/16M1080173)
