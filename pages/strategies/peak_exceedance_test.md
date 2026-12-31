# peak_exceedance_test

Also called: maximum test, Šidák-corrected threshold.

Verb: `detect`, a kind of `classification`.
Rung: algorithm.
Layer: general.

Say yes when the largest value of the field, in background standard deviations, is above a threshold set so that noise alone crosses it in a share α of fields.

## What the name hides

That the threshold is for the whole field, not for one cell: with N cells it sits near 4.7 standard deviations for α = 0.01 and N = 10 000, far above the 2 or 3 one would use for a single cell.
And that it treats the cells as independent, which a retrieved field is only roughly.

## In maths

```text
σ = 1.4826 · median(|a − median(a)|);  z = Φ⁻¹((1 − α)^(1/N));  d = [(maxₙ aₙ − median(a)) / σ > z]
```

## Contract

The contract `decision_on_a_field`, shared with [`connected_excess_test`](connected_excess_test.md), [`learned_scene_classifier`](learned_scene_classifier.md).

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `field` | ({element}) | `{amount}` |
| output | `decision` | scalar | `1` |

Settings: `false_alarm_rate` = `None`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `boolean` | `false_alarm_rate_at_most` | `noise` = gaussian |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `19.4*P` | measured, `numpy` notation, in `geobench/costs/second_batch.json`, timed at P from 100000 to 6.4e+06 |
| memory | `3*P` | measured, `numpy` notation, in `geobench/costs/second_batch.json`, timed at P from 100000 to 6.4e+06 |
| accuracy | `data_dependent` | data dependent |
| sensitivity | `60` | read from `geobench/empty_and_leaking_scenes_v1.json` (smallest_detected 0.9) |

## Where the bench exercised it

Caveats, not costs: selection ranks plans on the declared numbers above, and each finding holds for the world its scenario built.

| Scenario | Realism | Plan | What the bench found | Evidence |
| --- | --- | --- | --- | --- |
| `empty_and_leaking_scenes_v1` | referee | matched_filter → peak_exceedance_test | sees 90% of sources from 60 kg h⁻¹ | `evidence/geobench/empty_and_leaking_scenes_v1.json` |

| Source rate (kg h⁻¹) | 25 | 30 | 40 | 50 | 60 |
| --- | --- | --- | --- | --- | --- |
| Scenes detected | 1% | 9% | 46% | 89% | 100% |

On `empty_and_leaking_scenes_v1`, 100 scenes per rate; false alarms in 0 of 200 empty scenes.

## Where it is used

- `compare_two_detectors`, clause `compare_detectors_on_same_scenes`: wrong answer (asked for difference_at_significance; it gives false_alarm_rate_at_most).
- `detect_methane_plume`, clause `detect_plume`: admitted. It is in the plan selection chose.
- `find_emission_change`, clause `detect_flux_change`: wrong answer (asked for first_crossing; it gives false_alarm_rate_at_most).
- `how_deep_must_the_piles_go`, clause `depth_the_thawing_stops_at`: wrong answer (asked for first_crossing; it gives false_alarm_rate_at_most).
- `how_much_more_carbon_before_one_and_a_half_degrees`, clause `the_carbon_it_passes_the_level_at`: wrong answer (asked for first_crossing; it gives false_alarm_rate_at_most).
- `is_the_twin_error_only_noise`, clause `test_twin_error_structure`: wrong answer (asked for residuals_are_not_noise; it gives false_alarm_rate_at_most).
- `is_this_win_real`, clause `hold_the_gain_against_its_spread`: wrong answer (asked for gain_beyond_its_spread; it gives false_alarm_rate_at_most).
- `test_the_red_noise_generator`, clause `check_generator_variance`: wrong answer (asked for within_sampling_error; it gives false_alarm_rate_at_most).
- `when_the_river_began_to_rise`, clause `flag_the_rise`: wrong answer (asked for first_crossing; it gives false_alarm_rate_at_most).
- `when_will_it_be_done`, clause `first_minute_it_is_safe`: wrong answer (asked for first_crossing; it gives false_alarm_rate_at_most).
- `when_will_it_be_ready_to_erupt_again`, clause `day_it_reaches_the_eruption_level`: wrong answer (asked for first_crossing; it gives false_alarm_rate_at_most).
- `when_will_the_thaw_reach_the_water_main`, clause `day_the_front_reaches_the_main`: wrong answer (asked for first_crossing; it gives false_alarm_rate_at_most).

## In GeoStack

**jejjohnson/radtrax** (GeoModels), read.
- [`detection_threshold`](https://github.com/jejjohnson/radtrax/blob/2b0a2ddfc1499987d383d0c215745d9b9c243268/src/radtrax/retrieval/matched_filter/core.py#L170) in `src/radtrax/retrieval/matched_filter/core.py`
- [`DetectionThreshold`](https://github.com/jejjohnson/radtrax/blob/2b0a2ddfc1499987d383d0c215745d9b9c243268/src/radtrax/geo/matched_filter.py#L543) in `src/radtrax/geo/matched_filter.py`

How the code differs from this entry:
The code gives the threshold for one pixel at a given false-alarm rate, from the covariance and the target and not from the retrieved field.
It does not correct for the number of pixels and does not take the maximum: the caller passes a small rate (its docstring suggests one in a million) and compares each pixel.
The entry's test is that threshold at the rate 1 − (1 − α)^(1/N), applied to the largest pixel.
The geo operator DetectionThreshold wraps detection_threshold and declares `backends = ("numpy",)`: it takes NumPy carriers only and calls the JAX core.

## Other notations

```tex
\rEst{\sigma} = 1.4826 \op{median}(\vert \rIn{\vect{a}} - \op{median}(\rIn{\vect{a}}) \vert)
\rEst{z} = \Phi^{-1}((1 - \rPar{\alpha})^{1/N})
\rOut{d} = [(\max_n \rIn{a_n} - \op{median}(\rIn{\vect{a}})) / \rEst{\sigma} > \rEst{z}]
```

```numpy
(a.max() - np.median(a)) / sigma > norm.ppf((1 - alpha) ** (1 / a.size))
```

```jax
def peak_exceedance_test(
    field: GeoArray["y x"], *, false_alarm_rate: float
) -> Bool[Array, ""]:
    values = jnp.asarray(field.data)
    centre = jnp.median(values)
    # σ = 1.4826 median(|a − median(a)|)
    spread = 1.4826 * jnp.median(jnp.abs(values - centre))
    # 1 − (1 − α)^(1/N), through log1p and expm1 so that it keeps its digits
    tail = -jnp.expm1(jnp.log1p(-false_alarm_rate) / values.size)
    # z = Φ⁻¹((1 − α)^(1/N)) = −Φ⁻¹(1 − (1 − α)^(1/N))
    threshold = -jax.scipy.special.ndtri(tail)
    # d = [(maxₙ aₙ − median(a)) / σ > z]
    decision = (jnp.max(values) - centre) / spread > threshold
    return decision
```

```rust
fn peak_exceedance_test(field: &GeoArray<f64>, false_alarm_rate: f64) -> bool {
    let values: Vec<f64> = field.data.iter().copied().collect();
    let centre = median(values.clone());
    // σ = 1.4826 median(|a − median(a)|)
    let spread = 1.4826 * median(values.iter().map(|v| (v - centre).abs()).collect());
    // 1 − (1 − α)^(1/N), through ln_1p and exp_m1 so that it keeps its digits
    let tail = -((-false_alarm_rate).ln_1p() / values.len() as f64).exp_m1();
    // z = Φ⁻¹((1 − α)^(1/N)) = −Φ⁻¹(1 − (1 − α)^(1/N))
    let threshold = -Normal::new(0.0, 1.0).unwrap().inverse_cdf(tail);
    // d = [(maxₙ aₙ − median(a)) / σ > z]
    let peak = values.iter().copied().fold(f64::NEG_INFINITY, f64::max);
    (peak - centre) / spread > threshold
}

fn median(mut values: Vec<f64>) -> f64 {
    values.sort_by(|a, b| a.partial_cmp(b).unwrap());
    let middle = values.len() / 2;
    if values.len() % 2 == 0 {
        (values[middle - 1] + values[middle]) / 2.0
    } else {
        values[middle]
    }
}
```

## Principles it rests on

- `multiple_comparisons`: A value that is rare in one cell is common somewhere among many cells, so a threshold must be set for the whole field.
- `detection_limit`: A test with a fixed false-alarm rate misses signals below a size set by the noise, so no detection is not no source.
- `background_statistics`: A mean and covariance estimated from the data are only valid if most of the data carries no signal.

## Sources

- Šidák (1967), Rectangular Confidence Regions for the Means of Multivariate Normal Distributions, Journal of the American Statistical Association 62, 626–633, [doi:10.1080/01621459.1967.10482935](https://doi.org/10.1080/01621459.1967.10482935) (the threshold for many cells at once)
- Rousseeuw and Croux (1993), Alternatives to the Median Absolute Deviation, Journal of the American Statistical Association 88, 1273–1283, [doi:10.1080/01621459.1993.10476408](https://doi.org/10.1080/01621459.1993.10476408) (a robust estimate of the background spread)
