# variance_based_sensitivity

Also called: Sobol indices.

Taught in: numerical methods (chapter 29), modelling (chapter 10).

Lives: in memory.

Verb: `propagate_uncertainty`, a kind of `estimation`.
Rung: algorithm.
Layer: general.

Say what share of an output's variance each uncertain input accounts for, alone and together with the others.

## What the name hides

The ranges and distributions given to the inputs, which the answer depends on entirely.
That the inputs are independent.
And the cost: thousands of model runs per input, which is why it is usually done on an emulator.
From given draws the estimate is biased up, by about the number of groups over the number of draws.

## In maths

```text
Sᵢ = Var(E[y | xᵢ]) / Var(y), from the draws as they are: the draws cut into B = round(√n) groups of equal count by their xᵢ, and Var(E[y | xᵢ]) the spread of the groups' mean outputs
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `outputs` | (draw) | `{value}` |
| input | `input_draws` | (draw, {input}) | `1` |
| output | `index` | ({input}) | `1` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `share_of_output_variance` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `n*p*F` | illustrative |
| memory | `n*p` | illustrative |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `how_noisy_a_pixel_is_over_the_sea`, clause `noise_over_the_sea_it_looks_at`: wrong answer (asked for spread_through_a_function; it gives share_of_output_variance).
- `probability_of_a_record_summer`, clause `estimate_record_probability`: wrong answer (asked for probability_of_a_rare_event; it gives share_of_output_variance).
- `propagate_wind_error_to_flux`, clause `propagate_wind_error`: wrong answer (asked for spread_through_a_function; it gives share_of_output_variance).
- `rank_qg_parameter_sensitivity`, clause `rank_qg_parameters`: admitted. It is in the plan selection chose.
- `uncertainty_of_return_levels`, clause `return_level_uncertainty`: wrong answer (asked for spread_through_a_function; it gives share_of_output_variance).

## In GeoStack

Searched for and not found.
Searched: The four capability indexes and the source of the libraries under references/, at their pinned commits, for: sobol, sensitivity.
Integrix has Sobol' sequences for integration, and kernellib a sensitivity from derivatives.

## Other notations

```tex
\rEst{\mathcal{G}_{i,b}} = \{ k : \rIn{x_i^{(k)}} \text{ ranks in the } b\text{th of } \rEst{B} \text{ equal shares} \}
\rOut{S_i} = \frac{\sum_{b} \frac{\vert \rEst{\mathcal{G}_{i,b}} \vert}{n} (\rEst{\bar{y}_{i,b}} - \rEst{\bar{y}})^2}{\frac{1}{n} \sum_k (\rIn{y^{(k)}} - \rEst{\bar{y}})^2}
```

```salib
index = sobol.analyze(problem, outputs)['S1']
```

```jax
def variance_based_sensitivity(
    outputs: Float[Array, "draw"], input_draws: Float[Array, "draw input"]
) -> Float[Array, "input"]:
    count = outputs.size
    groups = round(count**0.5)
    centred = outputs - jnp.mean(outputs)

    def first_order(column):
        # 𝒢_{i,b}: the draws cut into B groups of equal count by their xᵢ
        rank = jnp.argsort(jnp.argsort(column))
        group = rank * groups // count
        # Σ_b (|𝒢_b| / n)(ȳ_b − ȳ)², the spread of the groups' mean outputs
        sums = jnp.bincount(group, weights=centred, length=groups)
        sizes = jnp.bincount(group, length=groups)
        return jnp.sum(sums**2 / sizes) / count

    # Sᵢ = Var(E[y | xᵢ]) / Var(y)
    index = jax.vmap(first_order, 1)(input_draws) / jnp.mean(centred**2)
    return index
```

```rust
fn variance_based_sensitivity(
    outputs: ArrayView1<f64>,
    input_draws: ArrayView2<f64>,
) -> Array1<f64> {
    let count = outputs.len();
    let groups = (count as f64).sqrt().round() as usize;
    let mean = outputs.mean().unwrap();
    let variance = outputs.mapv(|y| (y - mean).powi(2)).mean().unwrap();
    Array1::from_shape_fn(input_draws.ncols(), |i| {
        // 𝒢_{i,b}: the draws cut into B groups of equal count by their xᵢ
        let mut order: Vec<usize> = (0..count).collect();
        order.sort_by(|&a, &b| {
            input_draws[[a, i]]
                .partial_cmp(&input_draws[[b, i]])
                .unwrap()
        });
        let (mut sums, mut sizes) = (vec![0.0; groups], vec![0.0; groups]);
        for (rank, &k) in order.iter().enumerate() {
            let group = rank * groups / count;
            sums[group] += outputs[k] - mean;
            sizes[group] += 1.0;
        }
        // Sᵢ = Σ_b (|𝒢_b| / n)(ȳ_b − ȳ)² / Var(y)
        let spread: f64 =
            sums.iter().zip(&sizes).map(|(s, n)| s * s / n).sum::<f64>() / count as f64;
        spread / variance
    })
}
```

## Principles it rests on

- `sampling_adequacy`: A result computed from the sampled part of a field says nothing about the part that was not sampled.

## Sources

- Sobol' (2001), Math. Comput. Simul. 55, 271–280, [doi:10.1016/s0378-4754(00)00270-6](https://doi.org/10.1016/s0378-4754%2800%2900270-6)
