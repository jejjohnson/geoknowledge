# analytical_bayesian_inversion

Also called: analytical inversion, optimal estimation.

Verb: `quantify_source`, a kind of `inversion`.
Rung: model.
Layer: general.

Combine a prior estimate of the unknowns with observations through a linear forward model, in closed form: the posterior mean, its error variance, and the averaging kernel that says how much of each unknown the observations set.

## What the name hides

That the forward model is linear and every error Gaussian, so the posterior is too.
The prior and observation error covariances, which set how far the answer leaves the prior; a common fix scales the observation term by a factor chosen by eye.
The trace of the averaging kernel counts the independent pieces of information, and every unknown not among them is the prior again.

## In maths

```text
Ŝ = (Kᵀ S_O⁻¹ K + S_A⁻¹)⁻¹;  x̂ = x_A + Ŝ Kᵀ S_O⁻¹ (y − K x_A), the same as x_A + G (y − K x_A) with G = S_A Kᵀ (K S_A Kᵀ + S_O)⁻¹;  A = I − Ŝ S_A⁻¹;  DOFS = tr A; S_A and S_O diagonal
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `jacobian` | (obs, {unknown}) | `{signal} / ({rate})` |
| input | `observations` | (obs) | `{signal}` |
| input | `prior_mean` | ({unknown}) | `{rate}` |
| input | `prior_variance` | ({unknown}) | `{rate}2` |
| output | `posterior_mean` | ({unknown}) | `{rate}` |
| output | `posterior_variance` | ({unknown}) | `{rate}2` |
| output | `averaging_kernel` | ({unknown}, {unknown}) | `1` |

Settings: `observation_error_ppb` = `15.0`, `regularisation_factor` = `1.0`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `distribution` | `calibrated_interval` | `linear_regime` = True, `prior_covariance_declared` = True |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `M*E**2 + E**3` | illustrative |
| memory | `M*E + E**2` | illustrative |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `estimate_methane_flux`, clause `quantify_flux`: undetermined (needs prior_covariance_declared, which the sentence does not declare).
- `how_much_magma_is_under_the_field`, clause `volume_from_the_uplift`: wrong answer (asked for least_squared_misfit; it gives calibrated_interval).
- `how_much_of_the_river_came_from_the_volcano`, clause `what_share_each_water_supplied`: wrong answer (asked for shares_of_the_sources; it gives calibrated_interval).
- `invert_basin_emissions`, clause `invert_emissions_analytically`: admitted. It is in the plan selection chose.
- `when_were_the_dead_of_1918_infected`, clause `date_the_infections`: wrong answer (asked for best_estimate; it gives calibrated_interval).

## In GeoStack

**jejjohnson/radtrax** (GeoModels), read.
- [`gauss_newton_posterior`](https://github.com/jejjohnson/radtrax/blob/8c49ff1da9b6603a3075e43f51f83ff84dd49b62/src/radtrax/retrieval/var3d/diagnostics.py#L89) in `src/radtrax/retrieval/var3d/diagnostics.py`
- [`averaging_kernel`](https://github.com/jejjohnson/radtrax/blob/8c49ff1da9b6603a3075e43f51f83ff84dd49b62/src/radtrax/retrieval/var3d/diagnostics.py#L170) in `src/radtrax/retrieval/var3d/diagnostics.py`
- [`degrees_of_freedom_for_signal`](https://github.com/jejjohnson/radtrax/blob/8c49ff1da9b6603a3075e43f51f83ff84dd49b62/src/radtrax/retrieval/var3d/diagnostics.py#L250) in `src/radtrax/retrieval/var3d/diagnostics.py`

How the code differs from this entry:
A per-scene 3D-Var retrieval: the posterior is a Laplace approximation at the minimum and the averaging kernel a lazy operator from the Hessian, not a closed-form inversion of a grid of emissions with an explicit Jacobian.
The averaging kernel and its trace are the same quantities.

## Other notations

```tex
\rEst{\mat{S}_A} = \op{diag}(\rIn{\vect{s}_A}), \text{ and } \rEst{\mat{S}_O} = \op{diag}(\rPar{\vect{s}_O})
\rEst{\hat{\mat{S}}} = (\rExt{\mat{K}}^\top \rEst{\mat{S}_O}^{-1} \rExt{\mat{K}} + \rEst{\mat{S}_A}^{-1})^{-1}
\rOut{\hat{\vect{x}}} = \rIn{\vect{x}_A} + \rEst{\hat{\mat{S}}} \rExt{\mat{K}}^\top \rEst{\mat{S}_O}^{-1} (\rIn{\vect{y}} - \rExt{\mat{K}} \rIn{\vect{x}_A})
\rOut{\hat{\vect{s}}} = \op{diag}(\rEst{\hat{\mat{S}}}), \text{ and } \rOut{\mat{A}} = \mat{I} - \rEst{\hat{\mat{S}}} \rEst{\mat{S}_A}^{-1}
```

```numpy
posterior_cov = np.linalg.inv(jac.T @ (jac / obs_var[:, None]) + np.diag(1 / prior_var))
kernel = np.eye(n) - posterior_cov / prior_var
```

```jax
def analytical_bayesian_inversion(
    jacobian: Float[Array, "obs unknown"],
    observations: Float[Array, "obs"],
    prior_mean: Float[Array, "unknown"],
    prior_variance: Float[Array, "unknown"],
    *,
    noise_variance: Float[Array, "obs"],
) -> tuple[
    Float[Array, "unknown"], Float[Array, "unknown"], Float[Array, "unknown unknown"]
]:
    # Kᵀ S_O⁻¹, each observation's row weighted by its precision
    weighted = einx.divide("obs unknown, obs -> obs unknown", jacobian, noise_variance)
    # Ŝ⁻¹ = Kᵀ S_O⁻¹ K + S_A⁻¹
    precision = einx.dot("obs a, obs b -> a b", weighted, jacobian)
    precision = precision + jnp.diag(1 / prior_variance)
    operator = lx.MatrixLinearOperator(precision, lx.positive_semidefinite_tag)
    # Ŝ, one solve per column of the identity
    identity = jnp.eye(prior_mean.size, dtype=prior_mean.dtype)
    covariance = jax.vmap(lambda column: lx.linear_solve(operator, column).value)(
        identity
    )
    # x̂ = x_A + Ŝ Kᵀ S_O⁻¹ (y − K x_A)
    predicted = einx.dot("obs unknown, unknown -> obs", jacobian, prior_mean)
    pulled = einx.dot("obs unknown, obs -> unknown", weighted, observations - predicted)
    posterior_mean = prior_mean + einx.dot("a b, b -> a", covariance, pulled)
    # A = I − Ŝ S_A⁻¹
    averaging_kernel = identity - einx.divide(
        "a b, b -> a b", covariance, prior_variance
    )
    return posterior_mean, jnp.diagonal(covariance), averaging_kernel
```

```rust
fn analytical_bayesian_inversion(
    jacobian: ArrayView2<f64>,
    observations: ArrayView1<f64>,
    prior_mean: ArrayView1<f64>,
    prior_variance: ArrayView1<f64>,
    noise_variance: ArrayView1<f64>,
) -> (Array1<f64>, Array1<f64>, Array2<f64>) {
    let unknowns = prior_mean.len();
    // Kᵀ S_O⁻¹, and Ŝ⁻¹ = Kᵀ S_O⁻¹ K + S_A⁻¹
    let weighted = &jacobian / &noise_variance.insert_axis(Axis(1));
    let precision =
        weighted.t().dot(&jacobian) + Array2::from_diag(&prior_variance.mapv(|v| 1.0 / v));
    let factor = precision.factorizec(UPLO::Lower).unwrap();
    // Ŝ, one solve per column of the identity
    let mut covariance = Array2::<f64>::zeros((unknowns, unknowns));
    for j in 0..unknowns {
        let unit = Array1::from_shape_fn(unknowns, |i| if i == j { 1.0 } else { 0.0 });
        covariance
            .column_mut(j)
            .assign(&factor.solvec(&unit).unwrap());
    }
    // x̂ = x_A + Ŝ Kᵀ S_O⁻¹ (y − K x_A)
    let residual = &observations - &jacobian.dot(&prior_mean);
    let posterior_mean = &prior_mean + &covariance.dot(&weighted.t().dot(&residual));
    // A = I − Ŝ S_A⁻¹
    let averaging_kernel =
        Array2::<f64>::eye(unknowns) - &covariance / &prior_variance.insert_axis(Axis(0));
    (
        posterior_mean,
        covariance.diag().to_owned(),
        averaging_kernel,
    )
}
```

## Principles it rests on

- `information_content`: Observations constrain only some combinations of the unknowns; the rest of the answer is the prior, and the averaging kernel says which is which.
- `non_uniqueness`: Different causes can produce the same observation, so an inversion needs prior information to choose.
- `error_propagation`: The error of a product is dominated by its least certain factor.

## Sources

- Jacob et al. (2016), Atmos. Chem. Phys. 16, 14371–14396, [doi:10.5194/acp-16-14371-2016](https://doi.org/10.5194/acp-16-14371-2016)
- Varon et al. (2022), Geosci. Model Dev. 15, 5787–5805, [doi:10.5194/gmd-15-5787-2022](https://doi.org/10.5194/gmd-15-5787-2022)
