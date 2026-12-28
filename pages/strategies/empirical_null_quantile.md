# empirical_null_quantile

Verb: `estimate_statistics`, a kind of `estimation`.
Rung: primitive.
Layer: general.

The value a statistic exceeds with probability α when there is no signal, from simulated draws without one.

## What the name hides

That the draws without a signal must have the noise of the real fields, its correlation in space included, and that a quantile far in the tail needs many draws: the 0.999 quantile rests on one draw in a thousand.

## In maths

```text
q = the (1 − α) quantile of tₑ = T(ε⁽ᵉ⁾) over N_draw draws of the noise alone
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `statistics` | (draw) | `{statistic}` |
| output | `quantile` | scalar | `{statistic}` |

## What it can answer

Nothing on its own: it is a step inside other methods.

## Where it is used

A step of [`connected_excess_test`](connected_excess_test.md).

## In GeoStack

**jejjohnson/plumax** (GeoModels), read.
- [`null_pvalue`](https://github.com/jejjohnson/plumax/blob/2a337fc68a48c6e2b15ed0570c6f9c4aafc48276/src/plumax/vetting/_src/null.py#L147) in `src/plumax/vetting/_src/null.py`
- [`null_masks`](https://github.com/jejjohnson/plumax/blob/2a337fc68a48c6e2b15ed0570c6f9c4aafc48276/src/plumax/vetting/_src/null.py#L32) in `src/plumax/vetting/_src/null.py`

How the code differs from this entry:
The code returns the share of null draws that score at least as well as the candidate, a p-value, where the entry returns the quantile to compare with.
They decide the same way.
The null draws are rotated and shifted copies of the candidate's mask inside the same scene, not simulated noise, so the null keeps the scene's real clutter.

## Other notations

```tex
\rOut{q} = Q_{1 - \rPar{\alpha}} \{ \rIn{t_e} \}_{e=1}^{N_\text{draw}}
```

```numpy
np.quantile(null_statistics, 1 - alpha)
```

```jax
def empirical_null_quantile(
    statistics: Float[Array, "draw"], *, false_alarm_rate: float
) -> Float[Array, ""]:
    # q = Q_{1−α}{tₑ}, interpolated between order statistics
    quantile = jnp.quantile(statistics, 1 - false_alarm_rate)
    return quantile
```

```rust
fn empirical_null_quantile(statistics: ArrayView1<f64>, false_alarm_rate: f64) -> f64 {
    let mut sorted = statistics.to_vec();
    sorted.sort_by(|a, b| a.partial_cmp(b).unwrap());
    // q = Q_{1−α}{tₑ}, interpolated between order statistics as NumPy's default
    let position = (1.0 - false_alarm_rate) * (sorted.len() - 1) as f64;
    let (below, fraction) = (position.floor() as usize, position.fract());
    let above = (below + 1).min(sorted.len() - 1);
    sorted[below] + fraction * (sorted[above] - sorted[below])
}
```

## Sources

- Theiler et al. (1992), Testing for nonlinearity in time series: the method of surrogate data, Physica D 58, 77–94, [doi:10.1016/0167-2789(92)90102-S](https://doi.org/10.1016/0167-2789%2892%2990102-S) (draws without the signal that keep the noise of the record)
- Phipson and Smyth (2010), Permutation P-values Should Never Be Zero, Statistical Applications in Genetics and Molecular Biology 9, [doi:10.2202/1544-6115.1585](https://doi.org/10.2202/1544-6115.1585) (what a finite number of draws can say about a tail)
