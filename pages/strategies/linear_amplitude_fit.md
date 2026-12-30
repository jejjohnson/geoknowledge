# linear_amplitude_fit

Also called: generalised least squares amplitude.

Taught in: operators (chapter 1).

Verb: `retrieve`, a kind of `inversion`.
Rung: primitive.
Layer: general.

Amount of a known signature in each sample, by least squares weighted with a given background covariance.

## What the name hides

That the signature is one vector for every sample.
Where a sample's signal grows with its own background level, as an absorption does with brightness, the amount comes out scaled by that level over the mean one.

## In maths

```text
Σ_y w = J_h;  α̂ₙ = wᵀ (yₙ − μ_y) / (wᵀ J_h)
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `samples` | (obs, channel) | `{signal}` |
| input | `target` | (channel) | `{signal} / {amount}` |
| input | `mean` | (channel) | `{signal}` |
| input | `covariance` | (channel, channel) | `{signal}2` |
| output | `amount` | (obs) | `{amount}` |

Settings: `ridge` = `0.0`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `physical_units` | `linear_regime` = True |
| `distribution` | `calibrated_interval` | `linear_regime` = True, `noise` = gaussian |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `C**3 + 2*P*C` | illustrative |
| memory | `P*C + C**2` | derived: the P samples of C channels, and the C by C background covariance |
| accuracy | `0.10` | illustrative |

## Where it is used

A step of [`matched_filter`](matched_filter.md).

- `detect_methane_plume`, clause `retrieve_column`: unbound (no binding from the clause's nouns to its contract).
- `estimate_methane_flux`, clause `retrieve_column`: unbound (no binding from the clause's nouns to its contract).
- `how_far_will_the_water_table_fall_if_we_pump_this_much`, clause `how_easily_the_ground_passes_water_here`: wrong answer (asked for conductivity_of_the_ground; it gives physical_units, calibrated_interval).
- `how_old_is_the_water_from_this_spring`, clause `how_easily_the_ground_passes_water_here`: wrong answer (asked for conductivity_of_the_ground; it gives physical_units, calibrated_interval).
- `when_will_the_village_wells_feel_the_pump`, clause `how_easily_the_ground_passes_water_here`: wrong answer (asked for conductivity_of_the_ground; it gives physical_units, calibrated_interval).

## In GeoStack

**jejjohnson/radtrax** (GeoModels), run.
- [`apply_image`](https://github.com/jejjohnson/radtrax/blob/8c49ff1da9b6603a3075e43f51f83ff84dd49b62/src/radtrax/retrieval/matched_filter/core.py#L108) in `src/radtrax/retrieval/matched_filter/core.py`
- [`apply_pixel`](https://github.com/jejjohnson/radtrax/blob/8c49ff1da9b6603a3075e43f51f83ff84dd49b62/src/radtrax/retrieval/matched_filter/core.py#L76) in `src/radtrax/retrieval/matched_filter/core.py`
- [`score_std`](https://github.com/jejjohnson/radtrax/blob/8c49ff1da9b6603a3075e43f51f83ff84dd49b62/src/radtrax/_src/retrieval/score_noise.py#L33) in `src/radtrax/_src/retrieval/score_noise.py`
- [`MatchedFilter`](https://github.com/jejjohnson/radtrax/blob/8c49ff1da9b6603a3075e43f51f83ff84dd49b62/src/radtrax/geo/matched_filter.py#L233) in `src/radtrax/geo/matched_filter.py`

Run by the bench on `permian_point_source_v1` (referee rung), calling apply_image, score_std; what it found is in `evidence/geobench/geostack/permian_point_source_v1.json`.

How the code differs from this entry:
The geo operator MatchedFilter wraps apply_image and declares `backends = ("numpy",)`: it takes NumPy carriers only and calls the JAX core.

## Other notations

```tex
\rIn{\gmat{\Sigma}_y} \rEst{\vect{w}} = \rExt{\mat{J}_h}
\rOut{\hat{\alpha}_n} = \frac{\rEst{\vect{w}}^\top (\rIn{\vect{y}_n} - \rIn{\gvect{\mu}_y})}{\rEst{\vect{w}}^\top \rExt{\mat{J}_h}}
```

```numpy
((y - mu) @ solve(Sigma, t)) / (t @ solve(Sigma, t))
```

```jax
def linear_amplitude_fit(
    samples: Float[Array, "obs channel"],
    target: Float[Array, "channel"],
    mean: Float[Array, "channel"],
    covariance: Float[Array, "channel channel"],
) -> Float[Array, "obs"]:
    operator = lx.MatrixLinearOperator(covariance, lx.positive_semidefinite_tag)
    # Σ_y w = J_h
    solution = lx.linear_solve(operator, target)
    filter_direction = solution.value
    # yₙ − μ_y
    residual = einx.subtract("obs channel, channel -> obs channel", samples, mean)
    # wᵀ (yₙ − μ_y)
    projection = einx.dot("obs channel, channel -> obs", residual, filter_direction)
    # wᵀ J_h
    normalisation = einx.dot("channel, channel ->", filter_direction, target)
    # α̂ₙ = wᵀ (yₙ − μ_y) / (wᵀ J_h)
    amount = projection / normalisation
    return amount
```

```rust
fn linear_amplitude_fit(
    samples: ArrayView2<f64>,
    target: ArrayView1<f64>,
    mean: ArrayView1<f64>,
    covariance: ArrayView2<f64>,
) -> Array1<f64> {
    // Σ_y w = J_h
    let filter_direction = covariance.to_owned().solve(&target.to_owned()).unwrap();
    // yₙ − μ_y
    let residual = &samples - &mean;
    // wᵀ J_h
    let normalisation = filter_direction.dot(&target);
    // α̂ₙ = wᵀ (yₙ − μ_y) / (wᵀ J_h)
    residual.dot(&filter_direction) / normalisation
}
```

## Principles it rests on

- `linearisation`: A linear model of a nonlinear measurement holds only while the signal is small.

## Sources

- Aitken (1936), On Least Squares and Linear Combination of Observations, Proceedings of the Royal Society of Edinburgh 55, 42–48, [doi:10.1017/S0370164600014346](https://doi.org/10.1017/S0370164600014346) (least squares weighted with a covariance)
- Thompson et al. (2015), Real-time remote detection and measurement for airborne imaging spectroscopy: a case study with methane, Atmospheric Measurement Techniques 8, 4383–4397, [doi:10.5194/amt-8-4383-2015](https://doi.org/10.5194/amt-8-4383-2015) (the same fit for methane in imaging spectroscopy)
