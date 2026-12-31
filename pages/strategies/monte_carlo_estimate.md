# monte_carlo_estimate

Also called: the mean and its standard error.

Taught in: algorithms (chapter 22), numerical methods (chapter 6), maths (chapter 8).

Lives: in memory.

Verb: `propagate_uncertainty`, a kind of `estimation`.
Rung: algorithm.
Layer: general.

Estimate an average over a distribution by averaging over random draws from it.

## What the name hides

That the error falls only as one over the square root of the number of draws: a hundred times the work for one more digit.
That the draws must be independent, or the stated error is too small.
That rare events that matter are rarely drawn.
And that repeated measurements of one thing are draws as well, each counted the same.

## In maths

```text
Î = (1 / n) Σ_i f(x_i), with x_i drawn from p;  se = s / √n
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `draws` | (draw) | `{value}` |
| output | `estimate` | scalar | `{value}` |
| output | `standard_error` | scalar | `{value}` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `distribution` | `mean_with_standard_error` | none |
| `point_value` | `probability_of_a_rare_event` | `draws_per_event` = {'min': 10} |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `n*F` | illustrative |
| memory | `n` | illustrative |
| accuracy | `data_dependent` | data dependent |

## Where it is used

A step of [`monte_carlo_propagation`](monte_carlo_propagation.md).

- `how_noisy_a_pixel_is_over_the_sea`, clause `noise_over_the_sea_it_looks_at`: wrong answer (asked for spread_through_a_function; it gives mean_with_standard_error, probability_of_a_rare_event).
- `probability_of_a_record_summer`, clause `estimate_record_probability`: wrong answer (needs draws_per_event = {'min': 10}; declared 1).
- `propagate_wind_error_to_flux`, clause `propagate_wind_error`: wrong answer (asked for spread_through_a_function; it gives mean_with_standard_error, probability_of_a_rare_event).
- `rank_qg_parameter_sensitivity`, clause `rank_qg_parameters`: wrong answer (asked for share_of_output_variance; it gives mean_with_standard_error, probability_of_a_rare_event).
- `uncertainty_of_return_levels`, clause `return_level_uncertainty`: wrong answer (asked for spread_through_a_function; it gives mean_with_standard_error, probability_of_a_rare_event).

## In GeoStack

**jejjohnson/integrix** (Core), read.
- [`monte_carlo`](https://github.com/jejjohnson/integrix/blob/8fe9a486f93dd6e439ed2d5d6af72b279b5304bc/src/integrix/_src/expect/_expectation.py#L67) in `src/integrix/_src/expect/_expectation.py`

## Other notations

```tex
\rOut{\hat{I}} = \frac{1}{n} \sum_i \rIn{f(\vect{x}_i)}, \text{ the } \vect{x}_i \text{ drawn from } p
\rEst{s}^2 = \frac{1}{n - 1} \sum_i (\rIn{f(\vect{x}_i)} - \rOut{\hat{I}})^2, \text{ and } \rOut{\op{se}} = \rEst{s} / \sqrt{n}
```

```numpy
estimate = draws.mean()
standard_error = draws.std(ddof=1) / np.sqrt(draws.size)
```

```jax
def monte_carlo_estimate(
    draws: Float[Array, "draw"],
) -> tuple[Float[Array, ""], Float[Array, ""]]:
    # Î = (1/n) Σ_i f(x_i)
    estimate = jnp.mean(draws)
    # se = s / √n, s with n − 1
    standard_error = jnp.std(draws, ddof=1) / jnp.sqrt(draws.size)
    return estimate, standard_error
```

```rust
fn monte_carlo_estimate(draws: ArrayView1<f64>) -> (f64, f64) {
    // Î = (1/n) Σ_i f(x_i)
    let estimate = draws.mean().unwrap();
    // se = s / √n, s with n − 1
    let standard_error = draws.std(1.0) / (draws.len() as f64).sqrt();
    (estimate, standard_error)
}
```

## Principles it rests on

- `sampling_adequacy`: A result computed from the sampled part of a field says nothing about the part that was not sampled.
- `error_propagation`: The error of a product is dominated by its least certain factor.

## Sources

- Metropolis and Ulam (1949), The Monte Carlo Method, Journal of the American Statistical Association 44, 335–341, [doi:10.1080/01621459.1949.10483310](https://doi.org/10.1080/01621459.1949.10483310)
