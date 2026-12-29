# monte_carlo_propagation

Also called: sampling propagation.

Taught in: physical engineering (chapter 23).

Verb: `propagate_uncertainty`, a kind of `estimation`.
Rung: algorithm.
Layer: general.

Carry the uncertainty of inputs to an output by drawing inputs, pushing each draw through the function, and taking the spread of the outputs.

## What the name hides

The number of draws, which sets how well the spread is known: its error falls only as one over the square root of the draws.
Nothing about the function's shape is assumed, so a curved function is handled, at the cost of many evaluations.

## Steps

The name stands for these steps, joined by `for_each`.

|  | Step | Verb | What it does |
| --- | --- | --- | --- |
| 1 | [`monte_carlo_estimate`](monte_carlo_estimate.md) | `propagate_uncertainty` | Estimate an average over a distribution by averaging over random draws from it. |

## In maths

```text
x⁽ᵏ⁾ = μ_x + L z⁽ᵏ⁾, Σ_x = L Lᵀ, z⁽ᵏ⁾ ~ 𝒩(0, I);  y⁽ᵏ⁾ = f(x⁽ᵏ⁾);  Σ_y ≈ (1/(K−1)) Σ_k (y⁽ᵏ⁾ − ȳ)(y⁽ᵏ⁾ − ȳ)ᵀ
```

## Contract

The contract `propagated_covariance`, shared with [`linear_error_propagation`](linear_error_propagation.md).

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `input_covariance` | ({input}, {input}) | `{value}2` |
| output | `output_covariance` | ({output}, {output}) | `{signal}2` |

Settings: `draws` = `10000`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `distribution` | `spread_through_a_function` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `K*F` | illustrative |
| memory | `K*(n + m) + n**2 + m**2` | derived: K draws of the n inputs and of the m outputs, and the n by n and m by m covariances of the two |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `how_noisy_a_pixel_is_over_the_sea`, clause `noise_over_the_sea_it_looks_at`: unbound (no binding from the clause's nouns to its contract).
- `probability_of_a_record_summer`, clause `estimate_record_probability`: wrong answer (asked for probability_of_a_rare_event; it gives spread_through_a_function).
- `propagate_wind_error_to_flux`, clause `propagate_wind_error`: admitted. It is in the plan selection chose.
- `rank_qg_parameter_sensitivity`, clause `rank_qg_parameters`: wrong answer (asked for share_of_output_variance; it gives spread_through_a_function).
- `uncertainty_of_return_levels`, clause `return_level_uncertainty`: admitted. It is in the plan selection chose.

## In GeoStack

**jejjohnson/integrix** (GeoNumerics), read.
- [`monte_carlo`](https://github.com/jejjohnson/integrix/blob/8fe9a486f93dd6e439ed2d5d6af72b279b5304bc/src/integrix/_src/expect/_expectation.py#L67) in `src/integrix/_src/expect/_expectation.py`

How the code differs from this entry:
An expectation from draws already made; drawing the inputs and pushing each through the function are the caller's.

## Other notations

```tex
\rEst{\vect{x}^{(k)}} \sim \mathcal{N}(\rPar{\gvect{\mu}_x}, \rIn{\gmat{\Sigma}_x}), \text{ and } \rEst{\vect{y}^{(k)}} = \rExt{f}(\rEst{\vect{x}^{(k)}}), \text{ for } k = 1, \ldots, \rPar{K}
\rOut{\gmat{\Sigma}_y} \approx \frac{1}{\rPar{K} - 1} \sum_{k} (\rEst{\vect{y}^{(k)}} - \rEst{\bar{\vect{y}}})(\rEst{\vect{y}^{(k)}} - \rEst{\bar{\vect{y}}})^\top
```

```jax
def monte_carlo_propagation(
    input_covariance: Float[Array, "input input"],
    *,
    function: Callable,
    mean: Float[Array, "input"],
    draws: int = 10000,
    key: PRNGKeyArray,
) -> Float[Array, "output output"]:
    # x⁽ᵏ⁾ = μ_x + L z⁽ᵏ⁾ with Σ_x = L Lᵀ and z⁽ᵏ⁾ standard normal
    factor = jnp.linalg.cholesky(input_covariance)
    standard = jax.random.normal(key, (draws, mean.size), dtype=mean.dtype)
    inputs = mean + einx.dot("draw j, i j -> draw i", standard, factor)
    # y⁽ᵏ⁾ = f(x⁽ᵏ⁾)
    outputs = jax.vmap(function)(inputs)
    # Σ_y ≈ (1/(K−1)) Σ_k (y⁽ᵏ⁾ − ȳ)(y⁽ᵏ⁾ − ȳ)ᵀ
    centred = outputs - einx.mean("[draw] output", outputs)
    output_covariance = einx.dot("draw a, draw b -> a b", centred, centred) / (
        draws - 1
    )
    return output_covariance
```

```rust
fn monte_carlo_propagation(
    input_covariance: ArrayView2<f64>,
    function: impl Fn(ArrayView1<f64>) -> Array1<f64>,
    mean: ArrayView1<f64>,
    draws: usize,
    seed: u64,
) -> Array2<f64> {
    let mut rng = StdRng::seed_from_u64(seed);
    // x⁽ᵏ⁾ = μ_x + L z⁽ᵏ⁾ with Σ_x = L Lᵀ, and y⁽ᵏ⁾ = f(x⁽ᵏ⁾)
    let factor = input_covariance.to_owned().cholesky(UPLO::Lower).unwrap();
    let outputs: Vec<Array1<f64>> = (0..draws)
        .map(|_| {
            let standard: Array1<f64> =
                Array1::from_shape_simple_fn(mean.len(), || StandardNormal.sample(&mut rng));
            function((&mean + &factor.dot(&standard)).view())
        })
        .collect();
    // Σ_y ≈ (1/(K−1)) Σ_k (y⁽ᵏ⁾ − ȳ)(y⁽ᵏ⁾ − ȳ)ᵀ
    let size = outputs[0].len();
    let average = outputs
        .iter()
        .fold(Array1::<f64>::zeros(size), |sum, y| sum + y)
        / draws as f64;
    Array2::from_shape_fn((size, size), |(a, b)| {
        outputs
            .iter()
            .map(|y| (y[a] - average[a]) * (y[b] - average[b]))
            .sum::<f64>()
            / (draws - 1) as f64
    })
}
```

## Principles it rests on

- `error_propagation`: The error of a product is dominated by its least certain factor.
- `sampling_adequacy`: A result computed from the sampled part of a field says nothing about the part that was not sampled.

## Sources

- JCGM (2008), Evaluation of measurement data: Supplement 1 to the "Guide to the expression of uncertainty in measurement", propagation of distributions using a Monte Carlo method, JCGM 101:2008, [doi:10.59161/JCGM101-2008](https://doi.org/10.59161/JCGM101-2008)
