# simpson_integration

Also called: Simpson's rule, composite Simpson rule.

Taught in: maths (chapter 7).

A seed: a course teaches it, and no sentence uses it yet.

Lives: in memory.

Verb: `integrate`, a kind of `accumulation`.
Rung: primitive.
Layer: general.

Integrate sampled values by laying a parabola through each three neighbours and adding the areas under them.

## What the name hides

That the curve is smooth between samples: on evenly spaced samples of a smooth curve the error falls with the fourth power of the spacing, but a kink or noise takes that gain away.
That the samples come in pairs of intervals, so there must be an odd number of them.
And that where two neighbouring intervals differ more than twofold in width, a sample gets a negative weight.

## In maths

```text
I = Σⱼ (h₀ + h₁)/6 · [(2 − h₁/h₀) f₀ + (h₀ + h₁)²/(h₀ h₁) f₁ + (2 − h₀/h₁) f₂], over pairs j of neighbouring intervals of widths h₀ and h₁ with the values f₀, f₁, f₂ at their ends
```

## Contract

The contract `integral_of_samples`, shared with [`trapezoid_integration`](trapezoid_integration.md).

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `positions` | ({element}) | `{length}` |
| input | `values` | ({element}) | `{density}` |
| output | `integral` | scalar | `{total}` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `area_under_parabolas` | none |
| `point_value` | `integral_of_a_profile` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `10*n` | derived: for each of the n / 2 pairs of intervals, two widths, three weights and the weighted sum, about twenty operations |
| memory | `3*n` | derived: the positions, the values and the widths of the intervals |
| accuracy | `data_dependent` | data dependent |

## In GeoStack

**jejjohnson/functax** (Core), read.
- [`simpson`](https://github.com/jejjohnson/functax/blob/57a96d23a50f371e9c5b03bd5ea72615378a64fc/src/functax/_src/quad/_rules.py#L264) in `src/functax/_src/quad/_rules.py`

How the code differs from this entry:
It returns the nodes and weights as a rule, to be summed against the values.
It also takes an even number of samples, with a correction for the last interval, and two samples as a trapezoid.

## Other notations

```tex
\rEst{h_i} = \rIn{x_{i+1}} - \rIn{x_i}
\rOut{I} = \sum_{i = 1, 3, \ldots}^{N-2} \frac{\rEst{h_i} + \rEst{h_{i+1}}}{6} \left[ \left(2 - \frac{\rEst{h_{i+1}}}{\rEst{h_i}}\right) \rIn{f_i} + \frac{(\rEst{h_i} + \rEst{h_{i+1}})^2}{\rEst{h_i} \rEst{h_{i+1}}} \rIn{f_{i+1}} + \left(2 - \frac{\rEst{h_i}}{\rEst{h_{i+1}}}\right) \rIn{f_{i+2}} \right]
```

```scipy
integral = scipy.integrate.simpson(values, x=positions)
```

```jax
def simpson_integration(
    positions: Float[Array, "element"], values: Float[Array, "element"]
) -> Float[Array, ""]:
    # an odd number of samples: the intervals go in pairs of widths h₀, h₁
    widths = jnp.diff(positions)
    left, right = widths[0::2], widths[1::2]
    both = left + right
    # the parabola through three samples, integrated over the pair
    areas = (both / 6.0) * (
        (2.0 - right / left) * values[0:-2:2]
        + both**2 / (left * right) * values[1:-1:2]
        + (2.0 - left / right) * values[2::2]
    )
    integral = jnp.sum(areas)
    return integral
```

```rust
fn simpson_integration(positions: ArrayView1<f64>, values: ArrayView1<f64>) -> f64 {
    assert!(positions.len() % 2 == 1, "Simpson's rule needs an odd number of samples");
    // the parabola through three samples, integrated over the pair of intervals
    (0..positions.len() - 1)
        .step_by(2)
        .map(|i| {
            let left = positions[i + 1] - positions[i];
            let right = positions[i + 2] - positions[i + 1];
            let both = left + right;
            both / 6.0
                * ((2.0 - right / left) * values[i]
                    + both * both / (left * right) * values[i + 1]
                    + (2.0 - left / right) * values[i + 2])
        })
        .sum()
}
```

## Principles it rests on

- `sampling_adequacy`: A result computed from the sampled part of a field says nothing about the part that was not sampled.
- `units_bookkeeping`: Two fields can only be combined when their units agree, and a conversion carries its own assumptions.

## Sources

- Quarteroni, Sacco and Saleri (2007), Numerical Mathematics, 2nd ed., Springer, ch. 9, [doi:10.1007/978-0-387-22750-4_9](https://doi.org/10.1007/978-0-387-22750-4_9)
