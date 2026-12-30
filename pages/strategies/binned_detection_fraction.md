# binned_detection_fraction

Also called: detection rate per bin.

Verb: `regress`, a kind of `estimation`.
Rung: primitive.
Layer: general.

Cut the predictor into bins and give, for each bin, the share of outcomes that were yes.

## What the name hides

The bins, which trade a smooth curve for a noisy one.
That every bin has to hold enough outcomes for its share to mean anything, which a year of overpasses rarely gives at the low and high ends.

## In maths

```text
ℬ_k = [r_min + (k − 1) Δ, r_min + k Δ), Δ = (r_max − r_min) / K, the last bin closed;  β_k = P̂_k = (1 / n_k) Σ_{i : rᵢ ∈ ℬ_k} dᵢ
```

## Contract

The contract `weights_from_outcomes`, shared with [`logistic_regression`](logistic_regression.md), [`two_state_markov_chain`](two_state_markov_chain.md).

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `predictor` | ({sample}) | `{predictor}` |
| input | `outcome` | ({sample}) | `1` |
| output | `weights` | (param) | `one per parameter` |

Settings: `bins` = `10`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `function` | `probability_of_an_outcome` | `well_sampled` = True |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `12*n` | measured, `numpy` notation, in `geobench/costs/second_batch.json`, timed at n from 2000 to 2e+06 |
| memory | `3.02*n` | measured, `numpy` notation, in `geobench/costs/second_batch.json`, timed at n from 2000 to 2e+06 |
| accuracy | `data_dependent` | data dependent |

## Where the bench exercised it

Caveats, not costs: selection ranks plans on the declared numbers above, and each finding holds for the world its scenario built.

| Scenario | Realism | Plan | What the bench found | Evidence |
| --- | --- | --- | --- | --- |
| `detection_curve_from_overpasses_v1` | referee | elementwise_ratio → binned_detection_fraction | largest gap to the true curve 0.29 to 0.50 over 10 years | `evidence/geobench/detection_curve_from_overpasses_v1.json` |
| `madrid_rain_tomorrow_v1` | real truth | binned_detection_fraction | skill 0.04 (binned) | `evidence/geobench/madrid_rain_tomorrow_v1.json` |

## Where it is used

- `chance_of_rain_between_the_stations`, clause `map_the_odds_of_rain`: wrong answer (asked for approximate_posterior; it gives probability_of_an_outcome).
- `chance_of_rain_tomorrow`, clause `rain_chance_by_temperature_range`: admitted. It is in the plan selection chose.
- `did_the_notices_shorten_the_leaks`, clause `plume_share_either_side_of_the_notices`: wrong answer (asked for effect_against_a_comparison_group; it gives probability_of_an_outcome).
- `estimate_detection_probability`, clause `fit_detection_curve`: wrong answer (needs well_sampled = True; declared False).
- `estimate_sea_level_trend`, clause `fit_sea_level_trend`: wrong answer (asked for calibrated_interval; it gives probability_of_an_outcome).
- `find_dominant_tides`, clause `fit_tidal_harmonics`: wrong answer (asked for least_squared_misfit; it gives probability_of_an_outcome).
- `fit_a_background_model_by_minibatches`, clause `fit_background_model`: wrong answer (asked for least_squared_misfit; it gives probability_of_an_outcome).
- `forecast_next_day_temperature`, clause `learn_next_day_from_past_week`: wrong answer (asked for best_estimate; it gives probability_of_an_outcome).
- `heatwave_chance_by_soil_moisture`, clause `heatwave_chance_by_deficit`: admitted. It is in the plan selection chose.
- `how_fast_does_this_person_clear_it`, clause `fit_the_persons_rates`: wrong answer (asked for penalised_least_squares; it gives probability_of_an_outcome).
- `how_many_jobs_did_the_wage_rise_cost`, clause `jobs_either_side_of_the_line`: wrong answer (asked for effect_against_a_comparison_group; it gives probability_of_an_outcome).
- `how_much_el_nino_warms_the_globe`, clause `fit_warming_and_el_nino`: wrong answer (asked for least_squared_misfit; it gives probability_of_an_outcome).
- `is_this_person_getting_stronger`, clause `fit_the_power_trend`: wrong answer (asked for calibrated_interval; it gives probability_of_an_outcome).
- `particle_backscatter_profiles_from_floats`, clause `learn_profile_from_surface`: wrong answer (asked for best_estimate; it gives probability_of_an_outcome).
- `salinity_where_the_float_lost_its_sensor`, clause `learn_salinity_from_temperature`: wrong answer (asked for calibrated_interval; it gives probability_of_an_outcome).
- `sst_from_iasi_with_input_noise`, clause `retrieve_sst_with_input_noise`: wrong answer (asked for calibrated_interval; it gives probability_of_an_outcome).
- `will_the_leak_still_be_on`, clause `chance_seen_again_by_wait`: undetermined (needs well_sampled, which the sentence does not declare).
- `yearly_rain_where_there_is_no_gauge`, clause `learn_yearly_rain_from_climate`: wrong answer (asked for calibrated_interval; it gives probability_of_an_outcome).

## In GeoStack

Searched for and not found.
Searched: plumax's population package at the commit above, for "bin", "histogram" and "fraction" among its detection-probability functions.
Every model there is a smooth curve; none is a share per bin.

## Other notations

```tex
\rEst{n_k} = \vert \{ i : \rIn{r_i} \in \rEst{\mathcal{B}_k} \} \vert, \text{ for } k = 1, \ldots, \rPar{K}
\rOut{\beta_k} = \frac{1}{\rEst{n_k}} \sum_{i : \rIn{r_i} \in \rEst{\mathcal{B}_k}} \rIn{d_i}
```

```numpy
counts = np.histogram(predictor, bins)[0]
hits = np.histogram(predictor[outcome == 1], bins)[0]
weights = hits / counts
```

```jax
def binned_detection_fraction(
    predictor: Float[Array, "sample"], outcome: Bool[Array, "sample"], *, bins: int = 10
) -> Float[Array, "param"]:
    # n_k, K bins of equal width from the smallest predictor to the largest, as NumPy's
    counts, _ = jnp.histogram(predictor, bins)
    # Σ_{i : rᵢ ∈ ℬ_k} dᵢ
    hits, _ = jnp.histogram(predictor, bins, weights=outcome.astype(predictor.dtype))
    # β_k = P̂_k = (1 / n_k) Σ dᵢ, not a number where a bin is empty
    share = hits / counts
    return share
```

```rust
fn binned_detection_fraction(
    predictor: ArrayView1<f64>,
    outcome: ArrayView1<bool>,
    bins: usize,
) -> Array1<f64> {
    let mut lowest = predictor.fold(f64::INFINITY, |m, &v| m.min(v));
    let mut highest = predictor.fold(f64::NEG_INFINITY, |m, &v| m.max(v));
    // a constant predictor spans [r − ½, r + ½], as NumPy's histogram makes it
    if lowest == highest {
        lowest -= 0.5;
        highest += 0.5;
    }
    let width = (highest - lowest) / bins as f64;
    let (mut counts, mut hits) = (Array1::<f64>::zeros(bins), Array1::<f64>::zeros(bins));
    for (&rate, &hit) in predictor.iter().zip(outcome.iter()) {
        // ℬ_k, the last bin closed so that the largest predictor falls in it
        let bin = (((rate - lowest) / width) as usize).min(bins - 1);
        counts[bin] += 1.0;
        if hit {
            hits[bin] += 1.0;
        }
    }
    // β_k = P̂_k = (1 / n_k) Σ dᵢ, not a number where a bin is empty
    hits / counts
}
```

## Principles it rests on

- `sampling_adequacy`: A result computed from the sampled part of a field says nothing about the part that was not sampled.

## Sources

- Sherwin et al. (2021), Single-blind test of airplane-based hyperspectral methane detection via controlled releases, Elementa: Science of the Anthropocene 9, 00063, [doi:10.1525/elementa.2021.00063](https://doi.org/10.1525/elementa.2021.00063) (detection rates read in ranges of emission over wind speed)
