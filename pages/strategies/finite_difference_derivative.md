# finite_difference_derivative

Taught in: numerical methods (chapter 12), maths (chapter 6), operators (chapter 2).

Lives: in memory.

Verb: `differentiate`, a kind of `transformation`.
Rung: primitive.
Layer: general.

Estimate a derivative on a grid from the difference between neighbouring values.

## What the name hides

The order: one-sided differences err in proportion to the spacing and add a diffusion of their own; centred ones err with its square and ripple at sharp edges.
What is done at the boundary.
And that noise is amplified by one over the spacing.

## In maths

```text
gᵢ = (f_{i+1} − f_{i−1}) / 2h inside;  g₁ = (−3f₁ + 4f₂ − f₃) / 2h and g_N = (3f_N − 4f_{N−1} + f_{N−2}) / 2h at the ends, second order everywhere
```

## Contract

The contract `derivative_of_a_field`, shared with [`spectral_derivative`](spectral_derivative.md).

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `field` | (cell) | `{value}` |
| output | `derivative` | (cell) | `{value} / {length}` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `second_order_in_the_spacing` | none |
| `point_value` | `derivative` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `1.21*P` | measured, `numpy` notation, in `geobench/costs/first_batch.json`, timed at P from 16384 to 262144 |
| memory | `3*P` | measured, `numpy` notation, in `geobench/costs/first_batch.json`, timed at P from 16384 to 262144 |
| accuracy | `data_dependent` | data dependent |

## Where it is used

A step of [`blended_beta_plane_geostrophy`](blended_beta_plane_geostrophy.md), [`f_plane_geostrophy`](f_plane_geostrophy.md).

- `conservative_plume_tendency`, clause `conservative_advection_tendency`: wrong answer (asked for conserves_the_total; it gives second_order_in_the_spacing, derivative).
- `derive_geostrophic_currents`, clause `derive_currents_from_sla`: wrong answer (asked for calibrated_interval; it gives second_order_in_the_spacing, derivative).
- `stratification_under_a_float`, clause `stratification_of_a_column`: wrong answer (asked for stratification; it gives second_order_in_the_spacing, derivative).
- `stretching_across_the_gulf_stream`, clause `stretching_of_surface_currents`: wrong answer (asked for stretching; it gives second_order_in_the_spacing, derivative).
- `tracer_gradient_spectrally`, clause `tracer_gradient_on_periodic_channel`: admitted. No plan with it is feasible: error 0.11 over 0.05.
- `tune_an_analysis_by_its_hypergradient`, clause `hypergradient_of_the_analysis`: wrong answer (asked for gradient_through_a_minimiser; it gives second_order_in_the_spacing, derivative).

## In GeoStack

**jejjohnson/gridax** (GeoNumerics), read.
- [`gradient`](https://github.com/jejjohnson/gridax/blob/2cf8a41614a919467a82dcadf4097eed6cdce7ea/packages/gridax/src/gridax/_src/operators/calculus.py#L163) in `packages/gridax/src/gridax/_src/operators/calculus.py`
- [`difference`](https://github.com/jejjohnson/gridax/blob/2cf8a41614a919467a82dcadf4097eed6cdce7ea/packages/gridax/src/gridax/_src/operators/moves.py#L77) in `packages/gridax/src/gridax/_src/operators/moves.py`

How the code differs from this entry:
On a staggered grid the difference lands on the faces, so it is second order with a stencil of two cells and no centred stencil is needed.

## Other notations

```tex
\rOut{g_i} = \frac{\rIn{f_{i+1}} - \rIn{f_{i-1}}}{2 \rPar{h}}, \text{ for } 1 < i < N_{\Omega_x}
\rOut{g_1} = \frac{-3 \rIn{f_1} + 4 \rIn{f_2} - \rIn{f_3}}{2 \rPar{h}}, \text{ and } \rOut{g_N} = \frac{3 \rIn{f_N} - 4 \rIn{f_{N-1}} + \rIn{f_{N-2}}}{2 \rPar{h}}, \text{ with } N = N_{\Omega_x}
```

```numpy
derivative = np.gradient(field, spacing, edge_order=2)
```

```jax
def finite_difference_derivative(
    field: Float[Array, "cell"], *, spacing: float
) -> Float[Array, "cell"]:
    # gᵢ = (f_{i+1} − f_{i−1}) / 2h inside
    inside = (field[2:] - field[:-2]) / (2 * spacing)
    # one-sided, second order at the two ends
    first = (-3 * field[0] + 4 * field[1] - field[2]) / (2 * spacing)
    last = (3 * field[-1] - 4 * field[-2] + field[-3]) / (2 * spacing)
    derivative = jnp.concatenate([first[None], inside, last[None]])
    return derivative
```

```rust
fn finite_difference_derivative(field: ArrayView1<f64>, spacing: f64) -> Array1<f64> {
    let n = field.len();
    Array1::from_shape_fn(n, |i| match i {
        // one-sided, second order at the two ends
        0 => (-3.0 * field[0] + 4.0 * field[1] - field[2]) / (2.0 * spacing),
        _ if i == n - 1 => {
            (3.0 * field[n - 1] - 4.0 * field[n - 2] + field[n - 3]) / (2.0 * spacing)
        }
        // gᵢ = (f_{i+1} − f_{i−1}) / 2h inside
        _ => (field[i + 1] - field[i - 1]) / (2.0 * spacing),
    })
}
```

## Sources

- Lagerloef et al. (1999), J. Geophys. Res. 104(C10), 23313–23326, [doi:10.1029/1999jc900197](https://doi.org/10.1029/1999jc900197) (centred differences of altimetric sea level for surface currents)
