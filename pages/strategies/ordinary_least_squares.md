# ordinary_least_squares

Also called: linear regression.

Taught in: numerical methods (chapter 2), maths (chapter 8), scientific ml (chapter 2).

Lives: in memory.

Verb: `regress`, a kind of `estimation`.
Rung: algorithm.
Layer: general.

Fit the weights of a linear model by making the sum of squared misfits as small as it can be.

## What the name hides

That every observation is trusted equally and the errors are independent; one outlier, or errors that grow with the signal, pull the fit.
That the inputs are taken as exact.
And that the quoted error of the weights is right only if the model is.

## In maths

```text
β̂ = argmin_β ‖y − X β‖², from X = Q R and R β̂ = Qᵀ y, never forming XᵀX
```

## Contract

The contract `weights_from_features`, shared with [`stochastic_gradient_descent`](stochastic_gradient_descent.md).

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `features` | ({sample}, feature) | `{value}` |
| input | `targets` | ({sample}) | `{signal}` |
| output | `weights` | (feature) | `{signal}` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `least_squared_misfit` | none |
| `distribution` | `calibrated_interval` | `independent_errors` = True |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `2*n*p**2` | illustrative |
| memory | `2.05*(n*p)` | measured, `numpy` notation, in `geobench/costs/second_batch.json`, timed at n from 8000 to 2e+06, p from 16 to 40 |
| accuracy | `data_dependent` | data dependent |

## Where the bench exercised it

Caveats, not costs: selection ranks plans on the declared numbers above, and each finding holds for the world its scenario built.

| Scenario | Realism | Plan | What the bench found | Evidence |
| --- | --- | --- | --- | --- |
| `el_nino_and_global_temperature_v1` | real truth | ordinary_least_squares | skill 0.17 (baseline), 0.09 (no_delay), 0.00 (a_year_late), 0.17 (textbook_interval), 0.17 (textbook_interval_in_every_period); the 90% interval held 86% | `evidence/geobench/el_nino_and_global_temperature_v1.json` |

## Where it is used

A step of [`residual_block_bootstrap`](residual_block_bootstrap.md).

- `chance_of_rain_between_the_stations`, clause `map_the_odds_of_rain`: wrong answer (asked for approximate_posterior; it gives least_squared_misfit, calibrated_interval).
- `chance_of_rain_tomorrow`, clause `rain_chance_by_temperature_range`: wrong answer (asked for probability_of_an_outcome; it gives least_squared_misfit, calibrated_interval).
- `did_the_notices_shorten_the_leaks`, clause `plume_share_either_side_of_the_notices`: wrong answer (asked for effect_against_a_comparison_group; it gives least_squared_misfit, calibrated_interval).
- `estimate_detection_probability`, clause `fit_detection_curve`: wrong answer (asked for probability_of_an_outcome; it gives least_squared_misfit, calibrated_interval).
- `estimate_sea_level_trend`, clause `fit_sea_level_trend`: wrong answer (needs independent_errors = True; declared False).
- `find_dominant_tides`, clause `fit_tidal_harmonics`: admitted. It is in the plan selection chose.
- `fit_a_background_model_by_minibatches`, clause `fit_background_model`: infeasible (declared time 6400 s is over the budget on its own).
- `forecast_next_day_temperature`, clause `learn_next_day_from_past_week`: wrong answer (asked for best_estimate; it gives least_squared_misfit, calibrated_interval).
- `heatwave_chance_by_soil_moisture`, clause `heatwave_chance_by_deficit`: wrong answer (asked for probability_of_an_outcome; it gives least_squared_misfit, calibrated_interval).
- `how_fast_does_this_person_clear_it`, clause `fit_the_persons_rates`: wrong answer (asked for penalised_least_squares; it gives least_squared_misfit, calibrated_interval).
- `how_many_jobs_did_the_wage_rise_cost`, clause `jobs_either_side_of_the_line`: wrong answer (asked for effect_against_a_comparison_group; it gives least_squared_misfit, calibrated_interval).
- `how_much_el_nino_warms_the_globe`, clause `fit_warming_and_el_nino`: admitted. It is in the plan selection chose.
- `is_this_person_getting_stronger`, clause `fit_the_power_trend`: undetermined (needs independent_errors, which the sentence does not declare).
- `particle_backscatter_profiles_from_floats`, clause `learn_profile_from_surface`: wrong answer (asked for best_estimate; it gives least_squared_misfit, calibrated_interval).
- `salinity_where_the_float_lost_its_sensor`, clause `learn_salinity_from_temperature`: undetermined (needs independent_errors, which the sentence does not declare).
- `sst_from_iasi_with_input_noise`, clause `retrieve_sst_with_input_noise`: undetermined (needs independent_errors, which the sentence does not declare).
- `will_the_leak_still_be_on`, clause `chance_seen_again_by_wait`: wrong answer (asked for probability_of_an_outcome; it gives least_squared_misfit, calibrated_interval).
- `yearly_rain_where_there_is_no_gauge`, clause `learn_yearly_rain_from_climate`: undetermined (needs independent_errors, which the sentence does not declare).

## In GeoStack

**jejjohnson/functax** (Core), read.
- [`least_squares`](https://github.com/jejjohnson/functax/blob/10b76c9164f2381fd867fcf5c58bec3c5ae089b3/src/functax/_src/project/_linear.py#L67) in `src/functax/_src/project/_linear.py`

How the code differs from this entry:
It has a ridge term β, zero by default, so one function is this entry and tikhonov_regularisation.

## Other notations

```tex
\rOut{\hat{\gvect{\beta}}} = \op{argmin}_{\gvect{\beta}} \Vert \rIn{\vect{y}} - \rIn{\mat{X}} \gvect{\beta} \Vert_2^2
\rIn{\mat{X}} = \rEst{\mat{Q}} \rEst{\mat{R}}, \text{ and } \rEst{\mat{R}} \rOut{\hat{\gvect{\beta}}} = \rEst{\mat{Q}}^\top \rIn{\vect{y}}
```

```numpy
weights, residual, rank, singular_values = np.linalg.lstsq(features, targets, rcond=None)
```

```jax
def ordinary_least_squares(
    features: Float[Array, "sample feature"], targets: Float[Array, "sample"]
) -> Float[Array, "feature"]:
    # β̂ = argmin ‖y − X β‖², by QR so XᵀX is never formed
    design = lx.MatrixLinearOperator(features)
    weights = lx.linear_solve(design, targets, lx.QR()).value
    return weights
```

```rust
fn ordinary_least_squares(features: ArrayView2<f64>, targets: ArrayView1<f64>) -> Array1<f64> {
    // β̂ = argmin ‖y − X β‖², by LAPACK's least squares on X itself
    let fit = features
        .to_owned()
        .least_squares(&targets.to_owned())
        .unwrap();
    fit.solution
}
```

## Principles it rests on

- `sampling_adequacy`: A result computed from the sampled part of a field says nothing about the part that was not sampled.

## Sources

- Golub (1965), Numerical methods for solving linear least squares problems, Numerische Mathematik 7, 206–216, [doi:10.1007/BF01436075](https://doi.org/10.1007/BF01436075)
