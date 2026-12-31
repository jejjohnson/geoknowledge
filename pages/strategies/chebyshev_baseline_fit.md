# chebyshev_baseline_fit

Also called: Chebyshev polynomial fit, spectral baseline, polynomial background.

Taught in: maths (chapter 2).

A seed: a course teaches it, and no sentence uses it yet.

Lives: in memory.

Verb: `regress`, a kind of `estimation`.
Rung: algorithm.
Layer: general.

Fit the smooth background of a record with a sum of Chebyshev polynomials: between minus one and one each of them swings between the same two values, so none of them runs away at the ends as plain powers do.

## What the name hides

That everything smooth is background: a broad absorption that a polynomial of this degree can follow is fitted away with it, and too high a degree takes the narrow ones too.
That a gas line inside the range pulls the background towards itself unless it is masked first, since every sample counts alike.
The range is stretched to between minus one and one by the first and last position, so a fit is not to be read outside it.
The gain over plain powers is in the arithmetic: the same degree fits the same curve in exact numbers.

## In maths

```text
ŷ = Σ_k c_k T_k(u) with u = (2 x − a − b) / (b − a), c the least-squares fit to y
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `position` | (sample) | `{position}` |
| input | `value` | (sample) | `{value}` |
| output | `baseline` | (sample) | `{value}` |

Settings: `degree` = `3`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `smooth_background_steady_at_the_ends` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `2*N*K**2` | derived: the fit of K + 1 columns to N samples |
| memory | `N*K` | derived: the table of polynomials |
| accuracy | `data_dependent` | data dependent |

## In GeoStack

**jejjohnson/functax** (Core), read.
- [`ChebyshevFit`](https://github.com/jejjohnson/functax/blob/57a96d23a50f371e9c5b03bd5ea72615378a64fc/src/functax/_src/interp/_spectral.py#L554) in `src/functax/_src/interp/_spectral.py`

How the code differs from this entry:
It fits samples that already lie on Chebyshev's own nodes, by a transform.
A spectrum on a sensor's channels is not on them, and would need a least-squares fit.

## Other notations

```tex
\rEst{u_n} = \frac{2 \rIn{x_n} - \min_m \rIn{x_m} - \max_m \rIn{x_m}}{\max_m \rIn{x_m} - \min_m \rIn{x_m}}, \text{ } T_0 = 1, \text{ } T_1(u) = u, \text{ } T_{k+1}(u) = 2 u T_k(u) - T_{k-1}(u)
\rOut{\hat{y}_n} = \sum_{k=0}^{\rPar{K}} \rEst{c_k} T_k(\rEst{u_n}), \text{ with } \rEst{c_k} \text{ minimising } \sum_n (\rIn{y_n} - \rOut{\hat{y}_n})^2
```

```numpy
# numpy stretches the positions to between −1 and 1 itself
baseline = np.polynomial.Chebyshev.fit(position, value, degree)(position)
```

```jax
def chebyshev_baseline_fit(
    position: Float[Array, "sample"],
    value: Float[Array, "sample"],
    *,
    degree: int = 3,
) -> Float[Array, "sample"]:
    # u = (2 x − a − b) / (b − a), between −1 and 1
    low, high = position.min(), position.max()
    stretched = (2.0 * position - low - high) / (high - low)
    # T₀ = 1, T₁ = u, T_{k+1} = 2 u T_k − T_{k−1}
    columns = [jnp.ones_like(stretched), stretched]
    for _ in range(2, degree + 1):
        columns.append(2.0 * stretched * columns[-1] - columns[-2])
    table = einx.rearrange("(term sample) -> sample term", jnp.concatenate(columns[: degree + 1]), term=degree + 1)
    weights = jnp.linalg.lstsq(table, value)[0]
    baseline = einx.dot("sample term, term -> sample", table, weights)
    return baseline
```

```rust
fn chebyshev_baseline_fit(
    position: ArrayView1<f64>,
    value: ArrayView1<f64>,
    degree: usize,
) -> Array1<f64> {
    let low = position.fold(f64::INFINITY, |a, &b| a.min(b));
    let high = position.fold(f64::NEG_INFINITY, |a, &b| a.max(b));
    // u = (2 x − a − b) / (b − a), between −1 and 1
    let stretched = position.mapv(|x| (2.0 * x - low - high) / (high - low));
    let mut columns = vec![Array1::ones(position.len()), stretched.clone()];
    for k in 2..=degree {
        // T_{k+1} = 2 u T_k − T_{k−1}
        let next = 2.0 * &stretched * &columns[k - 1] - &columns[k - 2];
        columns.push(next);
    }
    // least squares by making each column upright to those before it and adding its share
    let mut upright: Vec<Array1<f64>> = Vec::new();
    let mut baseline = Array1::zeros(position.len());
    for column in columns.into_iter().take(degree + 1) {
        let mut rest = column;
        for done in &upright {
            let shared = done.dot(&rest);
            rest = rest - shared * done;
        }
        let length = rest.dot(&rest).sqrt();
        rest /= length;
        baseline = baseline + rest.dot(&value) * &rest;
        upright.push(rest);
    }
    baseline
}
```

## Principles it rests on

- `sampling_adequacy`: A result computed from the sampled part of a field says nothing about the part that was not sampled.

## Sources

- Trefethen (2019), Approximation Theory and Approximation Practice, extended ed., SIAM, [doi:10.1137/1.9781611975949](https://doi.org/10.1137/1.9781611975949)

Last looked up on 2026-12-30.
