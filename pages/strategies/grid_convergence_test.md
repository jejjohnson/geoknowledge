# grid_convergence_test

Also called: convergence study, order of accuracy test.

Taught in: numerical methods (chapter 24), engineering (chapter 5).

Lives: in memory.

Verb: `verify`, a kind of `estimation`.
Rung: algorithm.
Layer: general.

Measure the order of a numerical scheme by running it on finer and finer grids against a known answer, and reading the slope of the error.

## What the name hides

That the exact answer is known, which it is only for made-up problems; the test checks the code, not the model.
That the grids are fine enough for the leading error to dominate, and coarse enough for rounding not to.

## In maths

```text
p = the slope of log e_g against log h_g by least squares, which for two grids h and h/2 is log₂(e(h) / e(h/2))
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `errors` | ({grid}) | `{value}` |
| input | `spacings` | ({grid}) | `{length}` |
| output | `order` | scalar | `1` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `certificate` | `observed_order_matches_the_design` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `4*F*P` | illustrative |
| memory | `P` | illustrative |
| accuracy | `0.0` | illustrative |

## Where it is used

- `is_the_twin_error_only_noise`, clause `run_mapping_twin`: wrong answer (asked for error_against_a_known_truth; it gives observed_order_matches_the_design).
- `twin_experiment_for_mapping`, clause `run_mapping_twin`: wrong answer (asked for error_against_a_known_truth; it gives observed_order_matches_the_design).
- `verify_qg_order_of_accuracy`, clause `check_qg_order`: admitted. It is in the plan selection chose.

## In GeoStack

**jejjohnson/pipekit** (Core), read.
- [`observed_order`](https://github.com/jejjohnson/pipekit/blob/b2f3043b25388484aac58bde956f8eb982ccdf2d/packages/pipekit-array/src/pipekit_array/testing/_oracles.py#L396) in `packages/pipekit-array/src/pipekit_array/testing/_oracles.py`
- [`assert_order`](https://github.com/jejjohnson/pipekit/blob/b2f3043b25388484aac58bde956f8eb982ccdf2d/packages/pipekit-array/src/pipekit_array/testing/_oracles.py#L350) in `packages/pipekit-array/src/pipekit_array/testing/_oracles.py`

**jejjohnson/sesmax** (GeoModels), read.
- [`convergence`](https://github.com/jejjohnson/sesmax/blob/d3e0920d60b2a1da359005385f554ef3a3fcbc39/packages/sesmax-testing/src/sesmax_testing/_src/checks/convergence.py#L25) in `packages/sesmax-testing/src/sesmax_testing/_src/checks/convergence.py`

## Other notations

```tex
\rEst{\bar{\ell}_h} = \frac{1}{G} \sum_g \log \rIn{h_g}, \text{ and } \rEst{\bar{\ell}_e} = \frac{1}{G} \sum_g \log \rIn{e_g}
\rOut{p} = \frac{\sum_g (\log \rIn{h_g} - \rEst{\bar{\ell}_h}) (\log \rIn{e_g} - \rEst{\bar{\ell}_e})}{\sum_g (\log \rIn{h_g} - \rEst{\bar{\ell}_h})^2}
```

```jax
def grid_convergence_test(
    errors: Float[Array, "grid"], spacings: Float[Array, "grid"]
) -> Float[Array, ""]:
    # log e_g and log h_g about their means
    log_spacing = jnp.log(spacings) - jnp.mean(jnp.log(spacings))
    log_error = jnp.log(errors) - jnp.mean(jnp.log(errors))
    # p, the least-squares slope of log e against log h
    order = jnp.sum(log_spacing * log_error) / jnp.sum(log_spacing**2)
    return order
```

```rust
fn grid_convergence_test(errors: ArrayView1<f64>, spacings: ArrayView1<f64>) -> f64 {
    // log e_g and log h_g about their means
    let log_spacing = spacings.mapv(f64::ln);
    let log_error = errors.mapv(f64::ln);
    let centred_spacing = &log_spacing - log_spacing.mean().unwrap();
    let centred_error = &log_error - log_error.mean().unwrap();
    // p, the least-squares slope of log e against log h
    centred_spacing.dot(&centred_error) / centred_spacing.dot(&centred_spacing)
}
```

## Sources

- Roache (1994), Perspective: A Method for Uniform Reporting of Grid Refinement Studies, Journal of Fluids Engineering 116, 405–413, [doi:10.1115/1.2910291](https://doi.org/10.1115/1.2910291)
