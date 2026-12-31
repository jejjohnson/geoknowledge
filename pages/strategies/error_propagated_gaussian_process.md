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
σ²_*,in = σ²_* + ∇μ_*ᵀ Σ_x ∇μ_*, the GP of gaussian_process_regression (squared-exponential kernel), with ∇μ_* = −(1/ℓ²) Σ_n α_n k(x_*, x_n) (x_* − x_n) the gradient of the mean in the query's features; the mean itself unchanged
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
| `distribution` | `calibrated_interval` | `input_noise_covariance_known` = True, `locally_linear_at_noise_scale` = True |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `N**3 + M*N**2 + M*N*D + M*D**2` | derived: the plain regression, then the gradient of the mean at each query (N kernel derivatives in D features) and its quadratic form with the D × D input-noise covariance |
| memory | `N**2 + M*N + D**2` | derived: the plain regression's matrices and the input-noise covariance |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `chance_of_rain_between_the_stations`, clause `map_the_odds_of_rain`: wrong answer (asked for approximate_posterior; it gives calibrated_interval).
- `chance_of_rain_tomorrow`, clause `rain_chance_by_temperature_range`: wrong answer (asked for probability_of_an_outcome; it gives calibrated_interval).
- `did_the_notices_shorten_the_leaks`, clause `plume_share_either_side_of_the_notices`: wrong answer (asked for effect_against_a_comparison_group; it gives calibrated_interval).
- `estimate_detection_probability`, clause `fit_detection_curve`: wrong answer (asked for probability_of_an_outcome; it gives calibrated_interval).
- `estimate_sea_level_trend`, clause `fit_sea_level_trend`: undetermined (needs input_noise_covariance_known, which the sentence does not declare).
- `find_dominant_tides`, clause `fit_tidal_harmonics`: wrong answer (asked for least_squared_misfit; it gives calibrated_interval).
- `fit_a_background_model_by_minibatches`, clause `fit_background_model`: wrong answer (asked for least_squared_misfit; it gives calibrated_interval).
- `forecast_next_day_temperature`, clause `learn_next_day_from_past_week`: wrong answer (asked for best_estimate; it gives calibrated_interval).
- `heatwave_chance_by_soil_moisture`, clause `heatwave_chance_by_deficit`: wrong answer (asked for probability_of_an_outcome; it gives calibrated_interval).
- `how_fast_does_this_person_clear_it`, clause `fit_the_persons_rates`: wrong answer (asked for penalised_least_squares; it gives calibrated_interval).
- `how_many_jobs_did_the_wage_rise_cost`, clause `jobs_either_side_of_the_line`: wrong answer (asked for effect_against_a_comparison_group; it gives calibrated_interval).
- `how_much_el_nino_warms_the_globe`, clause `fit_warming_and_el_nino`: wrong answer (asked for least_squared_misfit; it gives calibrated_interval).
- `is_this_person_getting_stronger`, clause `fit_the_power_trend`: undetermined (needs input_noise_covariance_known, which the sentence does not declare).
- `particle_backscatter_profiles_from_floats`, clause `learn_profile_from_surface`: wrong answer (asked for best_estimate; it gives calibrated_interval).
- `salinity_where_the_float_lost_its_sensor`, clause `learn_salinity_from_temperature`: undetermined (needs input_noise_covariance_known, which the sentence does not declare).
- `sst_from_iasi_with_input_noise`, clause `retrieve_sst_with_input_noise`: admitted. It is in the plan selection chose.
- `will_the_leak_still_be_on`, clause `chance_seen_again_by_wait`: wrong answer (asked for probability_of_an_outcome; it gives calibrated_interval).
- `yearly_rain_where_there_is_no_gauge`, clause `learn_yearly_rain_from_climate`: undetermined (needs input_noise_covariance_known, which the sentence does not declare).

## In GeoStack

**jejjohnson/pyrox** (GeoML), read.
- [`ConditionedGP.predict_gradient`](https://github.com/jejjohnson/pyrox/blob/ef0ce2bf19f53bf4556421b607f30fcc9c36859a/packages/pyrox-gp/src/pyrox_gp/_models.py#L713) in `packages/pyrox-gp/src/pyrox_gp/_models.py`
- [`uncertain_gp_predict`](https://github.com/jejjohnson/pyrox/blob/ef0ce2bf19f53bf4556421b607f30fcc9c36859a/packages/pyrox-gp/src/pyrox_gp/_uncertain.py#L34) in `packages/pyrox-gp/src/pyrox_gp/_uncertain.py`

How the code differs from this entry:
No function adds the first-order term on its own: predict_gradient gives the gradient of the mean it needs, and uncertain_gp_predict takes the kernel expectations under a Gaussian input with any integrator of gaussx (TaylorIntegrator among them), which also corrects the mean.

## Other notations

```tex
\rEst{\gvect{\alpha}} = (\rEst{\mat{K}_{XX}} + \rPar{\sigma^2} \mat{I})^{-1} \rIn{\vect{y}}, \text{ and } \rOut{\gvect{\mu}_*} = \rEst{\mat{K}_{*X}} \rEst{\gvect{\alpha}}, \text{ with } \rEst{k(\vect{x}, \vect{x}^{\prime})} = \rPar{s^2} \exp(-\Vert \vect{x} - \vect{x}^{\prime} \Vert^2 / (2 \rPar{\ell}^2)) \text{ between } \rIn{\mat{X}} \text{ and } \rIn{\mat{X}_*}
\rEst{\nabla \mu_m} = -\frac{1}{\rPar{\ell}^2} \sum_n (\rEst{\gvect{\alpha}})_n \rEst{k(\vect{x}, \vect{x}^{\prime})}|_{\rIn{\vect{x}_{*m}}, \rIn{\vect{x}_n}} (\rIn{\vect{x}_{*m}} - \rIn{\vect{x}_n})
\rOut{\sigma^2_m} = \rPar{s^2} - (\rEst{\mat{K}_{*X}} (\rEst{\mat{K}_{XX}} + \rPar{\sigma^2} \mat{I})^{-1} \rEst{\mat{K}_{*X}}^\top)_{mm} + \rEst{\nabla \mu_m}^\top \rIn{\gmat{\Sigma}_x} \rEst{\nabla \mu_m}
```

```numpy
variance = variance + np.einsum('md,de,me->m', mean_gradient, input_noise, mean_gradient)
```

```jax
def error_propagated_gaussian_process(
    features: Float[Array, "sample feature"],
    targets: Float[Array, "sample"],
    queries: Float[Array, "query feature"],
    input_noise: Float[Array, "feature feature"],
    *,
    lengthscale: float,
    amplitude: float,
    noise: float,
) -> tuple[Float[Array, "query"], Float[Array, "query"]]:
    # k(x, x′) = s² exp(−‖x − x′‖² / (2ℓ²))
    def kernel(left, right):
        distance = einx.sum("i j [d]", einx.subtract("i d, j d -> i j d", left, right) ** 2)
        return amplitude * jnp.exp(-distance / (2 * lengthscale**2))

    # K_XX + σ² I, factored once
    gram = kernel(features, features) + noise * jnp.eye(targets.size)
    factor = jax.scipy.linalg.cho_factor(gram, lower=True)
    # α = (K_XX + σ² I)⁻¹ y, and μ_* = K_*X α
    cross = kernel(queries, features)
    weights = jax.scipy.linalg.cho_solve(factor, targets)
    mean = cross @ weights
    # σ²_* = s² − diag(K_*X (K_XX + σ² I)⁻¹ K_X*)
    reduction = einx.sum("m [n]", cross * jax.scipy.linalg.cho_solve(factor, cross.T).T)
    variance = amplitude - reduction
    # ∇μ_* = −(1/ℓ²) Σ_n α_n k(x_*, x_n) (x_* − x_n)
    offsets = einx.subtract("m d, n d -> m n d", queries, features)
    weighted = einx.multiply("m n, n -> m n", cross, weights)
    gradient = -einx.dot("m n, m n d -> m d", weighted, offsets) / lengthscale**2
    # σ²_*,in = σ²_* + ∇μ_*ᵀ Σ_x ∇μ_*
    variance = variance + einx.dot("m d, d e, m e -> m", gradient, input_noise, gradient)
    return mean, variance
```

```rust
fn error_propagated_gaussian_process(
    features: ArrayView2<f64>,
    targets: ArrayView1<f64>,
    queries: ArrayView2<f64>,
    input_noise: ArrayView2<f64>,
    lengthscale: f64,
    amplitude: f64,
    noise: f64,
) -> (Array1<f64>, Array1<f64>) {
    // k(x, x′) = s² exp(−‖x − x′‖² / (2ℓ²))
    let kernel = |a: ArrayView1<f64>, b: ArrayView1<f64>| {
        amplitude * (-(&a - &b).mapv(|d| d * d).sum() / (2.0 * lengthscale * lengthscale)).exp()
    };
    let n = targets.len();
    // K_XX + σ² I, factored once
    let gram = Array2::from_shape_fn((n, n), |(i, j)| {
        kernel(features.row(i), features.row(j)) + if i == j { noise } else { 0.0 }
    });
    let factor = gram.factorizec(UPLO::Lower).unwrap();
    // α = (K_XX + σ² I)⁻¹ y
    let weights = factor.solvec(&targets.to_owned()).unwrap();
    let queries_count = queries.nrows();
    let mut mean = Array1::zeros(queries_count);
    let mut variance = Array1::zeros(queries_count);
    for m in 0..queries_count {
        let cross = Array1::from_shape_fn(n, |j| kernel(queries.row(m), features.row(j)));
        // μ_* = K_*X α, and σ²_* = s² − K_*X (K_XX + σ² I)⁻¹ K_X*
        mean[m] = cross.dot(&weights);
        variance[m] = amplitude - cross.dot(&factor.solvec(&cross).unwrap());
        // ∇μ_* = −(1/ℓ²) Σ_n α_n k(x_*, x_n) (x_* − x_n)
        let mut gradient = Array1::<f64>::zeros(features.ncols());
        for j in 0..n {
            let offset = &queries.row(m) - &features.row(j);
            gradient.scaled_add(-weights[j] * cross[j] / (lengthscale * lengthscale), &offset);
        }
        // σ²_*,in = σ²_* + ∇μ_*ᵀ Σ_x ∇μ_*
        variance[m] += gradient.dot(&input_noise.dot(&gradient));
    }
    (mean, variance)
}
```

## Principles it rests on

- `sampling_adequacy`: A result computed from the sampled part of a field says nothing about the part that was not sampled.
- `input_noise_propagates_through_the_slope`: An error in an input moves the output by the slope of the function times the error, so a predictive variance that ignores input noise is too small where the function is steep and right where it is flat.

## Sources

- McHutchon and Rasmussen (2011), Gaussian process training with input noise, NeurIPS 24
- Johnson, Laparra and Camps-Valls (2020), Accounting for input noise in Gaussian process parameter retrieval, IEEE GRSL 17(3), 391–395, [arXiv:2005.09907](https://arxiv.org/abs/2005.09907)
