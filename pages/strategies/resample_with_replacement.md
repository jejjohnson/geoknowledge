# resample_with_replacement

Taught in: maths (chapter 8).

Verb: `simulation`.
Rung: primitive.
Layer: general.

A new sample of the same size, drawn from the members of the sample with repeats allowed.

## What the name hides

That each member is taken as equally likely and independent of the others, which is wrong for a series that remembers its past.

## In maths

```text
x*_i = x_{J_i},  J_i uniform on 1 … n,  i = 1 … n
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `sample` | ({sample}) | `{value}` |
| output | `sample` | ({sample}) | `{value}` |

## What it can answer

Nothing on its own: it is a step inside other methods.

## Where it is used

A step of [`bootstrap_interval`](bootstrap_interval.md), [`residual_block_bootstrap`](residual_block_bootstrap.md).

## In GeoStack

Searched for and not found.
Searched: The same search as for the bootstrap interval: the capability indexes for "bootstrap" (nothing) and "resampl" (images and grids only).

## Other notations

```tex
\rOut{x^*_i} = \rIn{\vect{x}}_{J_i}, \ \rEst{J_i} \sim \mathcal{U}\{1, \ldots, n\}
```

```numpy
rng.choice(sample, size=sample.size, replace=True)
```

```jax
def resample_with_replacement(sample: Float[Array, "sample"], *, key: PRNGKeyArray) -> Float[Array, "sample"]:
    # J_i uniform on the n members, and x*_i = x_{J_i}
    chosen = jax.random.randint(key, sample.shape, 0, sample.size)
    resampled = sample[chosen]
    return resampled
```

```rust
fn resample_with_replacement(sample: ArrayView1<f64>, rng: &mut impl Rng) -> Array1<f64> {
    // J_i uniform on the n members, and x*_i = x_{J_i}
    Array1::from_shape_fn(sample.len(), |_| sample[rng.gen_range(0..sample.len())])
}
```

## Sources

- Efron (1979), Bootstrap Methods: Another Look at the Jackknife, The Annals of Statistics 7, 1–26, [doi:10.1214/aos/1176344552](https://doi.org/10.1214/aos/1176344552)
