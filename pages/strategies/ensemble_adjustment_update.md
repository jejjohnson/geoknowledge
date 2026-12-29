# ensemble_adjustment_update

Also called: EAKF, ensemble adjustment Kalman filter, serial ensemble square-root filter.

Lives: in memory.

Verb: `assimilate`, a kind of `inversion`.
Rung: algorithm.
Layer: general.

Correct an ensemble of model runs with one new reading: move and squeeze their predictions of it, then move everything else that varies with those predictions.

## What the name hides

That whatever was not measured is corrected only through how it varies with the prediction across the members, so a small ensemble corrects by chance correlations.
That the relation is taken as a straight line, so a corrected member can leave the range that makes sense (a negative number of people).
And that the spread shrinks at every reading: an ensemble that is too sure of itself stops listening, does not move at all once its members agree, and is usually spread out a little by hand first.

## In maths

```text
h̄, σ_h² the mean and variance of the predictions hₑ;  h̄⁺ = (σ_ε² h̄ + σ_h² y) / (σ_h² + σ_ε²);  hₑ⁺ = h̄⁺ + √(σ_ε² / (σ_h² + σ_ε²)) (hₑ − h̄);  xₑ⁺ = xₑ + cov(x, h) (hₑ⁺ − hₑ) / σ_h²
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `members` | (member, state) | `{value}` |
| input | `predicted` | (member) | `{signal}` |
| input | `reading` | scalar | `{signal}` |
| output | `corrected` | (member, state) | `{value}` |

## What it can answer

Nothing on its own: it is a step inside other methods.

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `6*M*D` | derived: the mean, the covariance and the correction of D variables in M members, a product and a sum each |
| memory | `M*D` | derived: the M members of D variables |
| accuracy | `data_dependent` | data dependent |

## Where it is used

A step of [`epidemic_ensemble_forecast`](epidemic_ensemble_forecast.md).

## In GeoStack

**jejjohnson/filterax** (GeoML), read.
- [`EnSRF_Serial`](https://github.com/jejjohnson/filterax/blob/cb26215e1c5cac2e5a97309fdbb2f2c7922ce3fb/src/filterax/_filters/_sequential.py#L743) in `src/filterax/_filters/_sequential.py`

How the code differs from this entry:
Written as a gain and a reduced gain (Whitaker and Hamill 2002), the same numbers for one reading.
It takes several readings in turn and applies the observation operator again before each.

## Other notations

```tex
\rEst{h_e^+} = \frac{\rPar{\sigma_\varepsilon^2} \rEst{\bar{h}} + \rEst{\sigma_h^2} \rIn{y}}{\rEst{\sigma_h^2} + \rPar{\sigma_\varepsilon^2}} + \sqrt{\frac{\rPar{\sigma_\varepsilon^2}}{\rEst{\sigma_h^2} + \rPar{\sigma_\varepsilon^2}}} (\rIn{h_e} - \rEst{\bar{h}})
\rOut{\vect{x}^+_e} = \rIn{\vect{x}_e} + \frac{\rEst{\vect{c}}}{\rEst{\sigma_h^2}} (\rEst{h_e^+} - \rIn{h_e})
```

```numpy
corrected = members + np.outer(moved - predicted, covariance / predicted.var(ddof=1))
```

```jax
def ensemble_adjustment_update(
    members: Float[Array, "member state"],
    predicted: Float[Array, "member"],
    reading: Float[Array, ""],
    *,
    noise_variance: float,
) -> Float[Array, "member state"]:
    # h̄ and σ_h², over the members
    mean = einx.mean("[member]", predicted)
    anomaly = predicted - mean
    variance = einx.sum("[member]", anomaly**2) / (predicted.size - 1)
    total = variance + noise_variance
    # hₑ⁺ = h̄⁺ + √(σ_ε² / (σ_h² + σ_ε²)) (hₑ − h̄)
    moved = (noise_variance * mean + variance * reading) / total + jnp.sqrt(noise_variance / total) * anomaly
    # c = cov(x, h)
    centred = einx.subtract("member state, state -> member state", members, einx.mean("[member] state", members))
    covariance = einx.dot("member state, member -> state", centred, anomaly) / (predicted.size - 1)
    # xₑ⁺ = xₑ + c (hₑ⁺ − hₑ) / σ_h², and xₑ where the members all agree: then c = 0 too
    slope = covariance / jnp.where(variance > 0, variance, 1.0)
    corrected = members + einx.multiply("member, state -> member state", moved - predicted, slope)
    return corrected
```

```rust
fn ensemble_adjustment_update(
    members: ArrayView2<f64>,
    predicted: ArrayView1<f64>,
    reading: f64,
    noise_variance: f64,
) -> Array2<f64> {
    // h̄ and σ_h², over the members
    let mean = predicted.mean().unwrap();
    let variance = predicted.var(1.0);
    let total = variance + noise_variance;
    // hₑ⁺ − hₑ, from hₑ⁺ = h̄⁺ + √(σ_ε² / (σ_h² + σ_ε²)) (hₑ − h̄)
    let centre = (noise_variance * mean + variance * reading) / total;
    let squeeze = (noise_variance / total).sqrt();
    let moves = predicted.mapv(|h| centre + squeeze * (h - mean) - h);
    // c = cov(x, h)
    let centred = &members - &members.mean_axis(Axis(0)).unwrap();
    let anomaly = predicted.mapv(|h| h - mean);
    let covariance = centred.t().dot(&anomaly) / (predicted.len() as f64 - 1.0);
    // xₑ⁺ = xₑ + c (hₑ⁺ − hₑ) / σ_h², and xₑ where the members all agree: then c = 0 too
    let slope = covariance / if variance > 0.0 { variance } else { 1.0 };
    Array2::from_shape_fn(members.dim(), |(e, d)| members[[e, d]] + moves[e] * slope[d])
}
```

## Principles it rests on

- `linearisation`: A linear model of a nonlinear measurement holds only while the signal is small.
- `under_dispersion`: An ensemble that leaves out sources of error spreads less than its error, so intervals read from it are too narrow.

## Sources

- Anderson (2001), An Ensemble Adjustment Kalman Filter for Data Assimilation, Monthly Weather Review 129, 2884–2903, [doi:10.1175/1520-0493(2001)129<2884:AEAKFF>2.0.CO;2](https://doi.org/10.1175/1520-0493%282001%29129%3C2884%3AAEAKFF%3E2.0.CO%3B2)
- Anderson (2003), A Local Least Squares Framework for Ensemble Filtering, Monthly Weather Review 131, 634–642, [doi:10.1175/1520-0493(2003)131<0634:ALLSFF>2.0.CO;2](https://doi.org/10.1175/1520-0493%282003%29131%3C0634%3AALLSFF%3E2.0.CO%3B2) (one reading at a time, the rest of the state by regression on it)
