# error_propagated_gaussian_process

Also called: input-noise GP, NIGP, Taylor-propagated GP.

Lives: in memory.

Verb: `regress`, a kind of `estimation`.
Rung: algorithm.
Layer: general.

A Gaussian process regression whose predictive variance adds the known noise of the inputs, carried through the slope of the fitted mean to first order.

## What the name hides

That the expansion is first order: where the function curves within the spread of the input errors, the added variance is wrong, and the mean is not corrected at all.
That the input-noise covariance must be known, from the instrument or its processing, and in the space of the features (after any compression).
That the gradient of the fitted mean is needed at every query.

## In maths

```text
σ²_*,in = σ²_* + ∇μ_*ᵀ Σ_x ∇μ_*
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `features` | (sample, feature) | `1` |
| input | `targets` | (sample) | `{value}` |
| input | `queries` | (query, feature) | `1` |
| input | `input_noise` | (feature, feature) | `1` |
| output | `mean` | (query) | `{value}` |
| output | `variance` | (query) | `{value}2` |

Settings: `kernel` = `squared_exponential`, `order` = `1`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `distribution` | `calibrated_interval_per_query` | `input_noise_covariance_known` = True, `locally_linear_at_noise_scale` = True |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `N**3 + M*N**2 + M*N*D + M*D**2` | derived: the plain regression, then the gradient of the mean at each query (N kernel derivatives in D features) and its quadratic form with the D × D input-noise covariance |
| memory | `N**2 + M*N + D**2` | derived: the plain regression's matrices and the input-noise covariance |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `estimate_detection_probability`, clause `fit_detection_curve`: wrong answer (asked for probability_of_an_outcome; it gives calibrated_interval_per_query).
- `estimate_sea_level_trend`, clause `fit_sea_level_trend`: wrong answer (asked for calibrated_interval; it gives calibrated_interval_per_query).
- `find_dominant_tides`, clause `fit_tidal_harmonics`: wrong answer (asked for least_squared_misfit; it gives calibrated_interval_per_query).
- `fit_a_background_model_by_minibatches`, clause `fit_background_model`: wrong answer (asked for least_squared_misfit; it gives calibrated_interval_per_query).
- `heatwave_chance_by_soil_moisture`, clause `heatwave_chance_by_deficit`: wrong answer (asked for probability_of_an_outcome; it gives calibrated_interval_per_query).
- `particle_backscatter_profiles_from_floats`, clause `learn_profile_from_surface`: wrong answer (asked for best_estimate; it gives calibrated_interval_per_query).
- `sst_from_iasi_with_input_noise`, clause `retrieve_sst_with_input_noise`: admitted. It is in the plan selection chose.

## In GeoStack

**jejjohnson/pyrox** (GeoML), read.
- [`ConditionedGP.predict_gradient`](https://github.com/jejjohnson/pyrox/blob/ef0ce2bf19f53bf4556421b607f30fcc9c36859a/packages/pyrox-gp/src/pyrox_gp/_models.py#L713) in `packages/pyrox-gp/src/pyrox_gp/_models.py`
- [`uncertain_gp_predict`](https://github.com/jejjohnson/pyrox/blob/ef0ce2bf19f53bf4556421b607f30fcc9c36859a/packages/pyrox-gp/src/pyrox_gp/_uncertain.py#L34) in `packages/pyrox-gp/src/pyrox_gp/_uncertain.py`

How the code differs from this entry:
No function adds the first-order term on its own: predict_gradient gives the gradient of the mean it needs, and uncertain_gp_predict takes the kernel expectations under a Gaussian input with any integrator of gaussx (TaylorIntegrator among them), which also corrects the mean.

## Other notations

```tex
\sigma^2_{*,\text{in}} = \sigma^2_* + \nabla \mu_*^\top \gmat{\Sigma}_x \nabla \mu_*
```

```numpy
variance = variance + np.einsum('md,de,me->m', mean_gradient, input_noise, mean_gradient)
```

## Principles it rests on

- `sampling_adequacy`: A result computed from the sampled part of a field says nothing about the part that was not sampled.
- `input_noise_propagates_through_the_slope`: An error in an input moves the output by the slope of the function times the error, so a predictive variance that ignores input noise is too small where the function is steep and right where it is flat.

## Sources

- McHutchon and Rasmussen (2011), Gaussian process training with input noise, NeurIPS 24
- Johnson, Laparra and Camps-Valls (2020), Accounting for input noise in Gaussian process parameter retrieval, IEEE GRSL 17(3), 391–395, arXiv:2005.09907
