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
ŷ = W_L σ(⋯ σ(W_1 x + b_1) ⋯) + b_L;  θ̂ = argmin_θ Σ_i ‖y_i − ŷ(x_i; θ)‖²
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

## Where it is used

- `estimate_detection_probability`, clause `fit_detection_curve`: wrong answer (asked for probability_of_an_outcome; it gives best_estimate).
- `estimate_sea_level_trend`, clause `fit_sea_level_trend`: wrong answer (asked for calibrated_interval; it gives best_estimate).
- `find_dominant_tides`, clause `fit_tidal_harmonics`: wrong answer (asked for least_squared_misfit; it gives best_estimate).
- `fit_a_background_model_by_minibatches`, clause `fit_background_model`: wrong answer (asked for least_squared_misfit; it gives best_estimate).
- `heatwave_chance_by_soil_moisture`, clause `heatwave_chance_by_deficit`: wrong answer (asked for probability_of_an_outcome; it gives best_estimate).
- `particle_backscatter_profiles_from_floats`, clause `learn_profile_from_surface`: admitted. It is in the plan selection chose.
- `sst_from_iasi_with_input_noise`, clause `retrieve_sst_with_input_noise`: wrong answer (asked for calibrated_interval_per_query; it gives best_estimate).

## In GeoStack

Searched for and not found.
Searched: geonnax (463beeb) and pyrox (ef0ce2b), for "MLP", "Perceptron" and dense regression networks among public classes. geonnax's NeuralFieldMLP maps coordinates to a field, not features to targets; pyrox has an MLP only in a design-doc example (design_docs/pyrox/examples/nn/regression_masterclass_eqx.py).
No library fits a dense network from inputs to outputs.

## Other notations

```tex
\hat{\vect{y}} = \mat{W}_{L} \sigma( \mat{W}_{1} \vect{x} + \vect{b}_{1} ) + \vect{b}_{L}
\hat{\gvect{\theta}} = \op{argmin}_{\gvect{\theta}} \sum_{i} \Vert \vect{y}_{i} - \hat{\vect{y}}(\vect{x}_{i}; \gvect{\theta}) \Vert^{2}
```

```sklearn
predictions = MLPRegressor(hidden_layer_sizes=(64, 64)).fit(train_inputs, train_targets).predict(inputs)
```

## Principles it rests on

- `sampling_adequacy`: A result computed from the sampled part of a field says nothing about the part that was not sampled.

## Sources

- Sauzède et al. (2016), J. Geophys. Res. Oceans 121(4), 2552–2571, doi:10.1002/2015JC011408
- Sauzède et al. (2020), ISPRS Annals V-2-2020, 949–956, doi:10.5194/isprs-annals-V-2-2020-949-2020
