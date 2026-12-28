# twin_experiment

Also called: observing system simulation experiment, OSSE.

Taught in: modelling (chapter 11).

Lives: in memory.

Sits at: evaluation reference (evaluation stack, spec tier), step identical twin.

Verb: `verify`, a kind of `estimation`.
Rung: algorithm.
Layer: general.

Test a method where the truth is known: make a truth with a model, make observations of it, run the method on those, and compare with the truth.

## What the name hides

That the truth and the method often share the same model, an identical twin, which hides every error of that model and flatters the method.
The noise added is the noise assumed, so its form is not tested either.

## In maths

```text
truth x → y = h(x) + σ ε, ε standard normal → x̂ = method(y); error = x̂ − x
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `truth` | (cell) | `{value}` |
| output | `error` | (cell) | `{value}` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `meta_answer` | `error_against_a_known_truth` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `2*F*N` | illustrative |
| memory | `3*N` | illustrative |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `is_the_twin_error_only_noise`, clause `run_mapping_twin`: admitted. It is in the plan selection chose.
- `twin_experiment_for_mapping`, clause `run_mapping_twin`: admitted. It is in the plan selection chose.
- `verify_qg_order_of_accuracy`, clause `check_qg_order`: wrong answer (asked for observed_order_matches_the_design; it gives error_against_a_known_truth).

## In GeoStack

**jejjohnson/sesmax** (GeoModels), read.
- [`twin`](https://github.com/jejjohnson/sesmax/blob/d3e0920d60b2a1da359005385f554ef3a3fcbc39/packages/sesmax-experiment/src/sesmax_experiment/_src/problem/twin.py#L67) in `packages/sesmax-experiment/src/sesmax_experiment/_src/problem/twin.py`

## Other notations

```tex
\rEst{\vect{y}} = \rPar{h}(\rIn{\vect{x}}) + \rPar{\sigma} \rEst{\gvect{\varepsilon}}, \text{ and } \rEst{\hat{\vect{x}}} = \op{method}(\rEst{\vect{y}})
\rOut{e_i} = (\rEst{\hat{\vect{x}}})_i - \rIn{x_i}
```

```python
error = method(observe(truth) + noise) - truth
```

```jax
def twin_experiment(
    truth: Float[Array, "cell"],
    *,
    observe: Callable[[Float[Array, "cell"]], Float[Array, "obs"]],
    method: Callable[[Float[Array, "obs"]], Float[Array, "cell"]],
    noise: float,
    key: PRNGKeyArray,
) -> Float[Array, "cell"]:
    # y = h(x) + σ ε
    clean = observe(truth)
    observations = clean + noise * jax.random.normal(key, clean.shape)
    # x̂ = method(y), and e = x̂ − x
    error = method(observations) - truth
    return error
```

```rust
fn twin_experiment(
    truth: ArrayView1<f64>,
    observe: impl Fn(ArrayView1<f64>) -> Array1<f64>,
    method: impl Fn(ArrayView1<f64>) -> Array1<f64>,
    noise: f64,
    rng: &mut impl Rng,
) -> Array1<f64> {
    // y = h(x) + σ ε
    let observations = observe(truth).mapv(|value| value + noise * rng.sample::<f64, _>(StandardNormal));
    // x̂ = method(y), and e = x̂ − x
    method(observations.view()) - &truth
}
```

## Principles it rests on

- `sampling_adequacy`: A result computed from the sampled part of a field says nothing about the part that was not sampled.

## Sources

- Arnold and Dey (1986), Observing-Systems Simulation Experiments: Past, Present, and Future, Bulletin of the American Meteorological Society 67, 687–695, [doi:10.1175/1520-0477(1986)067<0687:OSSEPP>2.0.CO;2](https://doi.org/10.1175/1520-0477%281986%29067%3C0687%3AOSSEPP%3E2.0.CO%3B2)
