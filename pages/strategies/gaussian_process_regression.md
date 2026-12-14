# gaussian_process_regression

Also called: GP regression, kriging in feature space.

Lives: in memory.

Verb: `regress`, a kind of `estimation`.
Rung: algorithm.
Layer: general.

Predict a target from features as the mean of a Gaussian process conditioned on the training pairs, with a predictive variance at every query.

## What the name hides

The kernel and its hyperparameters, which set how smooth the function may be.
That the features are taken as exact: the variance counts the noise of the targets and the distance from the training data, not errors in the features themselves.
That exact training is cubic in the number of samples.

## In maths

```text
μ_* = K_*X (K_XX + σ² I)⁻¹ y,  σ²_* = k_** − K_*X (K_XX + σ² I)⁻¹ K_X*
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `features` | (sample, feature) | `1` |
| input | `targets` | (sample) | `{value}` |
| input | `queries` | (query, feature) | `1` |
| output | `mean` | (query) | `{value}` |
| output | `variance` | (query) | `{value}2` |

Settings: `kernel` = `squared_exponential`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `distribution` | `calibrated_interval_per_query` | `input_noise_negligible` = True |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `N**3 + M*N**2` | derived: one factorisation of the N × N kernel matrix, then one triangular solve of N² per query for its variance |
| memory | `N**2 + M*N` | derived: the kernel matrix and its factor, and the cross-kernel between the queries and the training samples |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `estimate_detection_probability`, clause `fit_detection_curve`: wrong answer (asked for probability_of_an_outcome; it gives calibrated_interval_per_query).
- `estimate_sea_level_trend`, clause `fit_sea_level_trend`: wrong answer (asked for calibrated_interval; it gives calibrated_interval_per_query).
- `find_dominant_tides`, clause `fit_tidal_harmonics`: wrong answer (asked for least_squared_misfit; it gives calibrated_interval_per_query).
- `fit_a_background_model_by_minibatches`, clause `fit_background_model`: wrong answer (asked for least_squared_misfit; it gives calibrated_interval_per_query).
- `heatwave_chance_by_soil_moisture`, clause `heatwave_chance_by_deficit`: wrong answer (asked for probability_of_an_outcome; it gives calibrated_interval_per_query).
- `particle_backscatter_profiles_from_floats`, clause `learn_profile_from_surface`: wrong answer (asked for best_estimate; it gives calibrated_interval_per_query).
- `sst_from_iasi_with_input_noise`, clause `retrieve_sst_with_input_noise`: wrong answer (needs input_noise_negligible = True; declared False).

## In GeoStack

**jejjohnson/pyrox** (GeoML), read.
- [`GPPrior`](https://github.com/jejjohnson/pyrox/blob/ef0ce2bf19f53bf4556421b607f30fcc9c36859a/packages/pyrox-gp/src/pyrox_gp/_models.py#L81) in `packages/pyrox-gp/src/pyrox_gp/_models.py`
- [`ConditionedGP`](https://github.com/jejjohnson/pyrox/blob/ef0ce2bf19f53bf4556421b607f30fcc9c36859a/packages/pyrox-gp/src/pyrox_gp/_models.py#L623) in `packages/pyrox-gp/src/pyrox_gp/_models.py`

How the code differs from this entry:
The prior holds the kernel, the training inputs and the solver; conditioning on the targets (GPPrior.condition) gives the ConditionedGP that predicts.

## Other notations

```tex
\mu_* = \mat{K}_{*X} (\mat{K}_{XX} + \sigma^2 \mat{I})^{-1} \vect{y}
\sigma^2_* = k_{**} - \mat{K}_{*X} (\mat{K}_{XX} + \sigma^2 \mat{I})^{-1} \mat{K}_{X*}
```

```numpy
mean = cross @ np.linalg.solve(gram + noise * np.eye(len(targets)), targets)
```

## Principles it rests on

- `sampling_adequacy`: A result computed from the sampled part of a field says nothing about the part that was not sampled.

## Sources

- Rasmussen and Williams (2006), Gaussian Processes for Machine Learning, MIT Press
