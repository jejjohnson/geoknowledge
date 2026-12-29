# linear_error_propagation

Also called: delta method.

Taught in: numerical methods (chapter 29), maths (chapter 8), geospatial (chapter 16), physical engineering (chapter 23).

Lives: in memory.

Verb: `propagate_uncertainty`, a kind of `estimation`.
Rung: primitive.
Layer: general.

Carry the uncertainty of inputs to an output through the slope of the function that joins them.

## What the name hides

That the function is close to a straight line over the spread of the inputs; where it curves, the output's spread and even its mean are wrong.
And that inputs with related errors need the whole covariance, not the variances alone.

## In maths

```text
Σ_y ≈ J Σ_x Jᵀ, with J the Jacobian of the function at the inputs' mean
```

## Contract

The contract `propagated_covariance`, shared with [`monte_carlo_propagation`](monte_carlo_propagation.md).

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `input_covariance` | ({input}, {input}) | `{value}2` |
| output | `output_covariance` | ({output}, {output}) | `{signal}2` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `distribution` | `spread_through_a_function` | `linear_regime` = True |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `n**2 * m` | illustrative |
| memory | `n**2 + n*m + m**2` | derived: the n by n covariance of the inputs, the m by n Jacobian and the m by m covariance of the outputs |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `how_noisy_a_pixel_is_over_the_sea`, clause `noise_over_the_sea_it_looks_at`: admitted. It is in the plan selection chose.
- `probability_of_a_record_summer`, clause `estimate_record_probability`: wrong answer (asked for probability_of_a_rare_event; it gives spread_through_a_function).
- `propagate_wind_error_to_flux`, clause `propagate_wind_error`: wrong answer (needs linear_regime = True; declared False).
- `rank_qg_parameter_sensitivity`, clause `rank_qg_parameters`: wrong answer (asked for share_of_output_variance; it gives spread_through_a_function).
- `uncertainty_of_return_levels`, clause `return_level_uncertainty`: wrong answer (needs linear_regime = True; declared False).

## In GeoStack

**jejjohnson/plumax** (GeoModels), read.
- [`transport_covariance`](https://github.com/jejjohnson/plumax/blob/f7fdc8cefdc8d6a7903275a0136e3199d4e47e35/src/plumax/lagrangian/_src/met_ensemble.py#L142) in `src/plumax/lagrangian/_src/met_ensemble.py`

How the code differs from this entry:
It builds the covariance from an ensemble of footprints applied to one source vector, a sample version of the same idea; no Jacobian is taken.

**jejjohnson/radtrax** (GeoModels), read.
- [`NEdTNoise`](https://github.com/jejjohnson/radtrax/blob/3348a80d90d05f2d683b25647db2222e781ca257/src/radtrax/instrument/noise.py#L172) in `src/radtrax/instrument/noise.py`

How the code differs from this entry:
It carries a quoted noise-equivalent temperature difference through the slope of the band-integrated Planck function, at the reference temperature or at the scene's, which is this method's Jacobian for that one function; it stops at the noise in radiance, where the question wants the noise back in kelvin at the scene, which is that slope used once each way.
It takes one noise per band and returns a diagonal covariance, never a full one.

## Other notations

```tex
\rEst{\mat{J}} = \frac{\partial \rExt{f}}{\partial \vect{x}} (\rPar{\gvect{\mu}_x})
\rOut{\gmat{\Sigma}_y} \approx \rEst{\mat{J}} \rIn{\gmat{\Sigma}_x} \rEst{\mat{J}}^\top
```

```jax
def linear_error_propagation(
    input_covariance: Float[Array, "input input"],
    *,
    function: Callable,
    mean: Float[Array, "input"],
) -> Float[Array, "output output"]:
    # J = ∂f/∂x at the mean of the inputs
    jacobian = jax.jacfwd(function)(mean)
    # Σ_y ≈ J Σ_x Jᵀ
    output_covariance = einx.dot(
        "a i, i j, b j -> a b", jacobian, input_covariance, jacobian
    )
    return output_covariance
```

```rust
fn linear_error_propagation(
    input_covariance: ArrayView2<f64>,
    jacobian: impl Fn(ArrayView1<f64>) -> Array2<f64>,
    mean: ArrayView1<f64>,
) -> Array2<f64> {
    // J = ∂f/∂x at the mean of the inputs, from the caller's derivative of f
    let derivative = jacobian(mean);
    // Σ_y ≈ J Σ_x Jᵀ
    derivative.dot(&input_covariance).dot(&derivative.t())
}
```

## Principles it rests on

- `linearisation`: A linear model of a nonlinear measurement holds only while the signal is small.
- `error_propagation`: The error of a product is dominated by its least certain factor.

## Sources

- Ku (1966), Notes on the use of propagation of error formulas, Journal of Research of the National Bureau of Standards 70C, 263–273, [doi:10.6028/jres.070C.025](https://doi.org/10.6028/jres.070C.025) (the formula and when it holds)
