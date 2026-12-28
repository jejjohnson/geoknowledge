# negative_log_likelihood

Taught in: scientific ml (chapter 8).

Verb: `accumulation`.
Rung: primitive.
Layer: general.

One number for how badly a set of parameters explains a sample, under a chosen distribution family.

## What the name hides

The family of distributions, which is chosen before the cost is computed, and that summing over the sample treats each member as independent of the rest.

## In maths

```text
𝒥(θ) = − Σ_i log p(x_i; θ), the family's log density given as a function of one value and the parameters
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `sample` | ({sample}) | `{value}` |
| input | `parameters` | ({unknown}) | `{parameter}` |
| output | `cost` | scalar | `1` |

## What it can answer

Nothing on its own: it is a step inside other methods.

## Where it is used

A step of [`maximum_likelihood`](maximum_likelihood.md), [`posterior_sampling`](posterior_sampling.md).

## In GeoStack

**jejjohnson/pyrox** (GeoML), read.
- [`gev_log_prob`](https://github.com/jejjohnson/pyrox/blob/ef0ce2bf19f53bf4556421b607f30fcc9c36859a/packages/pyrox-xtreme/src/pyrox_xtreme/primitives/gev.py#L73) in `packages/pyrox-xtreme/src/pyrox_xtreme/primitives/gev.py`
- [`gpd_log_prob`](https://github.com/jejjohnson/pyrox/blob/ef0ce2bf19f53bf4556421b607f30fcc9c36859a/packages/pyrox-xtreme/src/pyrox_xtreme/primitives/gpd.py#L60) in `packages/pyrox-xtreme/src/pyrox_xtreme/primitives/gpd.py`
- [`ipp_log_prob`](https://github.com/jejjohnson/pyrox/blob/ef0ce2bf19f53bf4556421b607f30fcc9c36859a/packages/pyrox-xtreme/src/pyrox_xtreme/point_processes/primitives/ipp.py#L34) in `packages/pyrox-xtreme/src/pyrox_xtreme/point_processes/primitives/ipp.py`

How the code differs from this entry:
Each gives the log-probability of one family, per value; the sum over the sample and the sign are left to the caller.

## Other notations

```tex
\rOut{\mathcal{J}} = -\sum_i \log \rPar{p(x; \gvect{\theta})}|_{x = \rIn{x_i}, \gvect{\theta} = \rIn{\gvect{\theta}}}
```

```numpy
-family.logpdf(sample, *parameters).sum()
```

```jax
def negative_log_likelihood(
    sample: Float[Array, "sample"],
    parameters: Float[Array, "unknown"],
    *,
    log_density: Callable[[Float[Array, ""], Float[Array, "unknown"]], Float[Array, ""]],
) -> Float[Array, ""]:
    # 𝒥(θ) = − Σ_i log p(x_i; θ)
    cost = -jnp.sum(jax.vmap(log_density, in_axes=(0, None))(sample, parameters))
    return cost
```

```rust
fn negative_log_likelihood(sample: ArrayView1<f64>, parameters: ArrayView1<f64>, log_density: impl Fn(f64, ArrayView1<f64>) -> f64) -> f64 {
    // 𝒥(θ) = − Σ_i log p(x_i; θ)
    -sample.iter().map(|&x| log_density(x, parameters)).sum::<f64>()
}
```

## Sources

- Fisher (1922), On the mathematical foundations of theoretical statistics, Philosophical Transactions of the Royal Society A 222, 309–368, [doi:10.1098/rsta.1922.0009](https://doi.org/10.1098/rsta.1922.0009)
