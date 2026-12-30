# importance_sampling

Taught in: scientific ml (chapter 11), algorithms (chapter 22).

Lives: in memory.

Sits at: inference approximation (inference stack, spec tier), step samples.

Verb: `propagate_uncertainty`, a kind of `estimation`.
Rung: algorithm.
Layer: general.

Estimate an average over one distribution from draws of another, by weighting each draw by how much more likely it is under the first.

## What the name hides

That the proposal covers everywhere the target has weight; where it does not, the estimate is confidently wrong.
A handful of draws can carry nearly all the weight, and the effective number of draws says so.

## In maths

```text
Î = Σ_i w_i f(x_i) / Σ_i w_i, w_i = p(x_i) / q(x_i) given as ln w_i (self-normalised, so p and q need be known only up to constants, and the weights shifted by their largest logarithm before exponentiating); n_eff = (Σ w_i)² / Σ w_i²
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `draws` | (draw) | `{value}` |
| input | `log_weights` | (draw) | `1` |
| output | `estimate` | scalar | `{value}` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `distribution` | `weighted_mean_with_effective_size` | none |
| `point_value` | `probability_of_a_rare_event` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `n*F` | illustrative |
| memory | `n` | illustrative |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `how_noisy_a_pixel_is_over_the_sea`, clause `noise_over_the_sea_it_looks_at`: wrong answer (asked for spread_through_a_function; it gives weighted_mean_with_effective_size, probability_of_a_rare_event).
- `probability_of_a_record_summer`, clause `estimate_record_probability`: admitted. It is in the plan selection chose.
- `propagate_wind_error_to_flux`, clause `propagate_wind_error`: wrong answer (asked for spread_through_a_function; it gives weighted_mean_with_effective_size, probability_of_a_rare_event).
- `rank_qg_parameter_sensitivity`, clause `rank_qg_parameters`: wrong answer (asked for share_of_output_variance; it gives weighted_mean_with_effective_size, probability_of_a_rare_event).
- `uncertainty_of_return_levels`, clause `return_level_uncertainty`: wrong answer (asked for spread_through_a_function; it gives weighted_mean_with_effective_size, probability_of_a_rare_event).

## In GeoStack

**jejjohnson/integrix** (Core), read.
- [`importance`](https://github.com/jejjohnson/integrix/blob/8fe9a486f93dd6e439ed2d5d6af72b279b5304bc/src/integrix/_src/expect/_expectation.py#L231) in `src/integrix/_src/expect/_expectation.py`

**jejjohnson/plumax** (GeoModels), read.
- [`ess_report`](https://github.com/jejjohnson/plumax/blob/f7fdc8cefdc8d6a7903275a0136e3199d4e47e35/src/plumax/population/_src/importance.py#L267) in `src/plumax/population/_src/importance.py`

## Other notations

```tex
\rEst{w_i} = \exp(\rIn{\ell_i} - \max_j \rIn{\ell_j}), \text{ and } \rOut{\hat{I}} = \frac{\sum_i \rEst{w_i} \rIn{f_i}}{\sum_i \rEst{w_i}}
\rEst{n_{\text{eff}}} = \frac{(\sum_i \rEst{w_i})^2}{\sum_i \rEst{w_i}^2}
```

```numpy
weights = np.exp(log_weights - log_weights.max())
estimate = weights @ values / weights.sum()
```

```jax
def importance_sampling(draws: Float[Array, "draw"], log_weights: Float[Array, "draw"]) -> Float[Array, ""]:
    # w_i / Σ_j w_j, the weights shifted by their largest logarithm before exponentiating
    normalised = jax.nn.softmax(log_weights)
    # Î = Σ_i w_i f_i / Σ_i w_i
    estimate = einx.dot("draw, draw ->", normalised, draws)
    return estimate
```

```rust
fn importance_sampling(draws: ArrayView1<f64>, log_weights: ArrayView1<f64>) -> f64 {
    // w_i = exp(ℓ_i − max ℓ), shifted before exponentiating
    let largest = log_weights.fold(f64::NEG_INFINITY, |a, &b| a.max(b));
    let weights = log_weights.mapv(|l| (l - largest).exp());
    // Î = Σ_i w_i f_i / Σ_i w_i
    weights.dot(&draws) / weights.sum()
}
```

## Principles it rests on

- `sampling_adequacy`: A result computed from the sampled part of a field says nothing about the part that was not sampled.

## Sources

- Hesterberg (1995), Weighted Average Importance Sampling and Defensive Mixture Distributions, Technometrics 37, 185–194, [doi:10.1080/00401706.1995.10484303](https://doi.org/10.1080/00401706.1995.10484303)
