# matched_filter

Taught in: operators (chapter 1).

Verb: `retrieve`, a kind of `inversion`.
Rung: algorithm.
Layer: general.

A name for two steps: estimate the background's mean and covariance from the samples themselves, then fit the amount of a known signature against that background.

## What the name hides

Where the background statistics come from.
Here they come from the same samples that hold the signal, so most samples must be free of it.
Signal left in the mean is subtracted from every estimate.
Signal left in the covariance costs nothing if it is unrelated to the background, and a fixed fraction of every estimate, weak or strong, if the signal sits over one kind of background more than another.

## Steps

The name stands for these steps, joined by `given`.

|  | Step | Verb | What it does |
| --- | --- | --- | --- |
| 1 | [`sample_mean_covariance`](sample_mean_covariance.md) | `estimate_statistics` | Mean and covariance of a set of samples, taken as an estimate of the population they come from. |
| 2 | [`linear_amplitude_fit`](linear_amplitude_fit.md) | `retrieve` | Amount of a known signature in each sample, by least squares weighted with a given background covariance. |

## In maths

```text
μ_y, Σ_y = mean and covariance of the samples;  α̂ₙ = J_hᵀ Σ_y⁻¹ (yₙ − μ_y) / (J_hᵀ Σ_y⁻¹ J_h)
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `samples` | (obs, channel) | `{signal}` |
| input | `target` | (channel) | `{signal} / {amount}` |
| output | `amount` | (obs) | `{amount}` |

Settings: `ridge` = `0.0`, `background_passes` = `3`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `physical_units` | `linear_regime` = True, `background_fraction` = {'min': 0.5} |
| `distribution` | `calibrated_interval` | `linear_regime` = True, `background_fraction` = {'min': 0.5}, `noise` = gaussian |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `0.207*(P*C**2)` | measured, `numpy` notation, in `geobench/costs/third_batch.json`, timed at C from 100 to 285, P from 10000 to 200000 |
| memory | `4.04*(P*C)` | measured, `numpy` notation, in `geobench/costs/third_batch.json`, timed at C from 100 to 285, P from 10000 to 200000 |
| accuracy | `0.10` | illustrative |

## Where it is used

- `detect_methane_plume`, clause `retrieve_column`: admitted. It is in the plan selection chose.
- `estimate_methane_flux`, clause `retrieve_column`: admitted. It is in the plan selection chose.
- `how_far_will_the_water_table_fall_if_we_pump_this_much`, clause `how_easily_the_ground_passes_water_here`: wrong answer (asked for conductivity_of_the_ground; it gives physical_units, calibrated_interval).
- `how_old_is_the_water_from_this_spring`, clause `how_easily_the_ground_passes_water_here`: wrong answer (asked for conductivity_of_the_ground; it gives physical_units, calibrated_interval).
- `when_will_the_village_wells_feel_the_pump`, clause `how_easily_the_ground_passes_water_here`: wrong answer (asked for conductivity_of_the_ground; it gives physical_units, calibrated_interval).

## In GeoStack

**jejjohnson/radtrax** (GeoModels), read.
- [`apply_image`](https://github.com/jejjohnson/radtrax/blob/2b0a2ddfc1499987d383d0c215745d9b9c243268/src/radtrax/retrieval/matched_filter/core.py#L108) in `src/radtrax/retrieval/matched_filter/core.py`
- [`ColumnEnhancement`](https://github.com/jejjohnson/radtrax/blob/2b0a2ddfc1499987d383d0c215745d9b9c243268/src/radtrax/geo/matched_filter.py#L1289) in `src/radtrax/geo/matched_filter.py`
- [`ApplyClusterMF`](https://github.com/jejjohnson/radtrax/blob/2b0a2ddfc1499987d383d0c215745d9b9c243268/src/radtrax/geo/matched_filter.py#L823) in `src/radtrax/geo/matched_filter.py`
- [`ApplyAdaptiveMF`](https://github.com/jejjohnson/radtrax/blob/2b0a2ddfc1499987d383d0c215745d9b9c243268/src/radtrax/geo/matched_filter.py#L911) in `src/radtrax/geo/matched_filter.py`

How the code differs from this entry:
The code already keeps the steps apart: ColumnEnhancement chains a mean estimator, a covariance estimator, a target builder and the filter.
It defaults to a median mean and a Ledoit–Wolf covariance, and it builds the target from a forward model.
Its docstring describes a single background estimate, with no repeated passes.
It also has two other answers to "where does the background come from": one background per cluster of pixels, and one per local window.
The geo operators declare `backends = ("numpy",)`: they take NumPy carriers only and call apply_image, the JAX core.

## Other notations

```numpy
mu = y.mean(axis=0)
Sigma = np.cov(y, rowvar=False)
w = solve(Sigma, t)
alpha = (y - mu) @ w / (t @ w)
```

```tex
\rEst{\gvect{\mu}_y} = \frac{1}{N} \sum_{n=1}^{N} \rIn{\vect{y}_n}
\rEst{\gmat{\Sigma}_y} = \frac{1}{N - 1} \sum_{n=1}^{N} (\rIn{\vect{y}_n} - \rEst{\gvect{\mu}_y}) (\rIn{\vect{y}_n} - \rEst{\gvect{\mu}_y})^\top
\rOut{\hat{\alpha}_n} = \frac{\rExt{\mat{J}_h}^\top \rEst{\gmat{\Sigma}_y}^{-1} (\rIn{\vect{y}_n} - \rEst{\gvect{\mu}_y})}{\rExt{\mat{J}_h}^\top \rEst{\gmat{\Sigma}_y}^{-1} \rExt{\mat{J}_h}}
```

```jax
def matched_filter(
    samples: Float[Array, "obs channel"],
    target: Float[Array, "channel"],
) -> Float[Array, "obs"]:
    num_samples = samples.shape[0]
    # μ_y = (1/N) ∑ₙ yₙ
    background_mean = einx.mean("[obs] channel", samples)
    # yₙ − μ_y
    residual = einx.subtract(
        "obs channel, channel -> obs channel", samples, background_mean
    )
    # ∑ₙ (yₙ − μ_y)(yₙ − μ_y)ᵀ
    scatter = einx.dot("obs row, obs col -> row col", residual, residual)
    # Σ_y = scatter / (N − 1)
    background_covariance = scatter / (num_samples - 1)
    operator = lx.MatrixLinearOperator(
        background_covariance, lx.positive_semidefinite_tag
    )
    # w = Σ_y⁻¹ J_h
    solution = lx.linear_solve(operator, target)
    filter_direction = solution.value
    # J_hᵀ Σ_y⁻¹ J_h
    normalisation = einx.dot("channel, channel ->", target, filter_direction)
    # J_hᵀ Σ_y⁻¹ (yₙ − μ_y)
    projection = einx.dot("obs channel, channel -> obs", residual, filter_direction)
    # α̂ₙ = J_hᵀ Σ_y⁻¹ (yₙ − μ_y) / (J_hᵀ Σ_y⁻¹ J_h)
    amount = projection / normalisation
    return amount
```

```rust
fn matched_filter(samples: ArrayView2<f64>, target: ArrayView1<f64>) -> Array1<f64> {
    let num_samples = samples.nrows() as f64;
    // μ_y = (1/N) ∑ₙ yₙ
    let background_mean = samples.mean_axis(Axis(0)).unwrap();
    // yₙ − μ_y
    let residual = &samples - &background_mean;
    // Σ_y = (1/(N − 1)) ∑ₙ (yₙ − μ_y)(yₙ − μ_y)ᵀ
    let background_covariance = residual.t().dot(&residual) / (num_samples - 1.0);
    // w = Σ_y⁻¹ J_h
    let filter_direction = background_covariance.solve(&target.to_owned()).unwrap();
    // J_hᵀ Σ_y⁻¹ J_h
    let normalisation = target.dot(&filter_direction);
    // α̂ₙ = J_hᵀ Σ_y⁻¹ (yₙ − μ_y) / (J_hᵀ Σ_y⁻¹ J_h)
    residual.dot(&filter_direction) / normalisation
}
```

## Principles it rests on

- `background_statistics`: A mean and covariance estimated from the data are only valid if most of the data carries no signal.
- `linearisation`: A linear model of a nonlinear measurement holds only while the signal is small.

## Sources

- Thompson et al. (2015), Atmos. Meas. Tech. 8, 4383–4397, [doi:10.5194/amt-8-4383-2015](https://doi.org/10.5194/amt-8-4383-2015)
