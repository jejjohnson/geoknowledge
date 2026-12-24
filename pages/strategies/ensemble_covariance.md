# ensemble_covariance

Taught in: numerical methods (chapter 28).

Verb: `estimation`.
Rung: primitive.
Layer: general.

Error covariance of an analysis, from the spread of an ensemble of analyses.

## What the name hides

That E members give a covariance of rank E − 1 at most, so cells far apart seem correlated by chance, and that the spread is too small when the members share an error that none of them samples.

## In maths

```text
vᵢ = (1 / (N_𝓔 − 1)) Σ_e (xᵢ⁽ᵉ⁾ − x̄ᵢ)²: the diagonal of the ensemble covariance
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `analyses` | (member, cell) | `{value}` |
| output | `variance` | (cell) | `{value}2` |

## What it can answer

Nothing on its own: it is a step inside other methods.

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `E*N` | illustrative |
| memory | `E*N` | illustrative |

## In GeoStack

**jejjohnson/vardax** (GeoML), read.
- [`EnsembleCovariance`](https://github.com/jejjohnson/vardax/blob/1b3e9be72a32fc7aa85dbe2fe88d3546abe651dd/src/vardax/_src/posterior/ensemble.py#L18) in `src/vardax/_src/posterior/ensemble.py`

## Other notations

```tex
\rEst{\bar{x}_i} = \frac{1}{N_\mathcal{E}} \sum_{e=1}^{N_\mathcal{E}} \rIn{x^{(e)}_i}
\rOut{v_i} = \frac{1}{N_\mathcal{E} - 1} \sum_{e=1}^{N_\mathcal{E}} (\rIn{x^{(e)}_i} - \rEst{\bar{x}_i})^2
```

```numpy
variance = analyses.var(axis=0, ddof=1)
```

```jax
def ensemble_covariance(analyses: Float[Array, "member cell"]) -> Float[Array, "cell"]:
    num_members = analyses.shape[0]
    # x̄ᵢ = (1/N_𝓔) ∑_e xᵢ⁽ᵉ⁾
    mean = einx.mean("[member] cell", analyses)
    # xᵢ⁽ᵉ⁾ − x̄ᵢ
    anomaly = einx.subtract("member cell, cell -> member cell", analyses, mean)
    # vᵢ = (1/(N_𝓔 − 1)) ∑_e (xᵢ⁽ᵉ⁾ − x̄ᵢ)²
    variance = einx.sum("[member] cell", anomaly**2) / (num_members - 1)
    return variance
```

```rust
fn ensemble_covariance(analyses: ArrayView2<f64>) -> Array1<f64> {
    // vᵢ = (1/(N_𝓔 − 1)) ∑_e (xᵢ⁽ᵉ⁾ − x̄ᵢ)²
    analyses.var_axis(Axis(0), 1.0)
}
```

## Sources

- Evensen (1994), Sequential data assimilation with a nonlinear quasi-geostrophic model using Monte Carlo methods to forecast error statistics, Journal of Geophysical Research: Oceans 99, 10143–10162, [doi:10.1029/94JC00572](https://doi.org/10.1029/94JC00572)
- Houtekamer and Mitchell (1998), Data Assimilation Using an Ensemble Kalman Filter Technique, Monthly Weather Review 126, 796–811, [doi:10.1175/1520-0493(1998)126<0796:DAUAEK>2.0.CO;2](https://doi.org/10.1175/1520-0493%281998%29126%3C0796%3ADAUAEK%3E2.0.CO%3B2) (a small ensemble estimates distant correlations badly)
