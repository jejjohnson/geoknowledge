# gauss_quadrature

Taught in: numerical methods (chapter 4).

Lives: in memory.

Verb: `integrate`, a kind of `accumulation`.
Rung: algorithm.
Layer: general.

Integrate a smooth function from its values at a few chosen points, placed so that polynomials of high degree come out exact.

## What the name hides

That the function can be evaluated where the rule asks, which sampled data cannot.
And that it is smooth: a kink or a jump inside the interval brings the accuracy down to that of the simplest rule.

## In maths

```text
I = Σᵢ wᵢ f(ξᵢ) on [−1, 1], ξᵢ the roots of the Legendre polynomial P_n and wᵢ = 2 / ((1 − ξᵢ²) P_n′(ξᵢ)²), exact for polynomials of degree up to 2n − 1
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `values_at_nodes` | ({node}) | `{density}` |
| output | `integral` | scalar | `{total}` |

Settings: `nodes` = `8`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `exact_for_polynomials` | none |
| `point_value` | `integral_of_a_profile` | `evaluable_anywhere` = True |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `n*F` | illustrative |
| memory | `n` | illustrative |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `close_a_gulf_stream_heat_budget`, clause `close_the_box_budget`: wrong answer (asked for what_the_terms_do_not_explain; it gives exact_for_polynomials, integral_of_a_profile).
- `column_from_a_profile`, clause `integrate_profile_to_column`: wrong answer (needs evaluable_anywhere = True; declared False).
- `heat_content_of_a_profile`, clause `integrate_temperature_over_depth`: wrong answer (needs evaluable_anywhere = True; declared False).

## In GeoStack

**jejjohnson/functax** (Core), read.
- [`sphere_gauss_legendre`](https://github.com/jejjohnson/functax/blob/10b76c9164f2381fd867fcf5c58bec3c5ae089b3/src/functax/_src/quad/_sphere.py#L99) in `src/functax/_src/quad/_sphere.py`

How the code differs from this entry:
The Legendre rule is built for latitude on the sphere; there is no plain rule on an interval.

**jejjohnson/gaussx** (Core), read.
- [`gauss_hermite_points`](https://github.com/jejjohnson/gaussx/blob/977609774a544abd8c4cc4455e99b09e9b1587ac/packages/gaussx-infer/src/gaussx_infer/_quadrature/_quadrature.py#L22) in `packages/gaussx-infer/src/gaussx_infer/_quadrature/_quadrature.py`

How the code differs from this entry:
A Hermite rule, for expectations under a Gaussian.

## Other notations

```tex
P_n(\rCon{\xi_i}) = 0, \text{ and } \rCon{w_i} = \frac{2}{(1 - \rCon{\xi_i}^2) P_n^\prime(\rCon{\xi_i})^2}
\rOut{I} = \sum_{i=1}^{n} \rCon{w_i} \rIn{f(\xi_i)} \approx \int_{-1}^{1} f(x) \mathrm{d}x
```

```numpy
nodes, weights = np.polynomial.legendre.leggauss(8)
integral = weights @ f(nodes)
```

```jax
def gauss_quadrature(values_at_nodes: Float[Array, "node"]) -> Float[Array, ""]:
    # ξᵢ and wᵢ of the n-point Gauss–Legendre rule, constants of the rule
    _, weights = numpy.polynomial.legendre.leggauss(values_at_nodes.size)
    # I = Σᵢ wᵢ f(ξᵢ)
    integral = einx.dot("node, node ->", jnp.asarray(weights), values_at_nodes)
    return integral
```

```rust
fn gauss_quadrature(values_at_nodes: ArrayView1<f64>) -> f64 {
    let n = values_at_nodes.len();
    (0..n)
        .map(|i| {
            // ξᵢ, a root of P_n by Newton's method from Chebyshev's guess, nodes descending
            let mut node = (std::f64::consts::PI * (i as f64 + 0.75) / (n as f64 + 0.5)).cos();
            let mut slope = 0.0;
            for _ in 0..100 {
                // P_n(ξ) and P_n′(ξ) by the three-term recurrence
                let (mut previous, mut current) = (1.0, node);
                for degree in 2..=n {
                    let k = degree as f64;
                    let next = ((2.0 * k - 1.0) * node * current - (k - 1.0) * previous) / k;
                    previous = current;
                    current = next;
                }
                slope = n as f64 * (node * current - previous) / (node * node - 1.0);
                let shift = current / slope;
                node -= shift;
                if shift.abs() < 1e-15 {
                    break;
                }
            }
            // wᵢ = 2 / ((1 − ξᵢ²) P_n′(ξᵢ)²), with the nodes ascending as the values are
            let weight = 2.0 / ((1.0 - node * node) * slope * slope);
            weight * values_at_nodes[n - 1 - i]
        })
        .sum()
}
```

## Sources

- Golub and Welsch (1969), Calculation of Gauss quadrature rules, Mathematics of Computation 23, 221–230, [doi:10.1090/S0025-5718-69-99647-1](https://doi.org/10.1090/S0025-5718-69-99647-1)
