# two_state_markov_chain

Also called: on-off process, random telegraph process, two-state continuous-time Markov model.

Verb: `regress`, a kind of `estimation`.
Rung: algorithm.
Layer: general.

Fit how the chance of seeing a thing again falls with the time since it was last seen, for a thing that switches on and off at random: from the chance of seeing it while it is on, down to that chance times the share of the time it is on.

## What the name hides

That every member of the sample shares one pair of switching rates.
Where some are nearly always on and others rarely, the curve falls and levels off for that reason too, and the memory it gives is not that of any one of them.
That the switching has no clock: neither how long it has been on nor the hour of the day matters.
That only the last look counts, though the looks before it say more.
And that a look that saw nothing is either a miss or a thing that is off, which only looks much closer together than the memory can tell apart.

## In maths

```text
Pᵢ = p [π + (1 − π) exp(−rᵢ / T)], T = 1 / (a + b), π = a / (a + b), a and b the rates of switching on and off;  β = (p, π, T) = argmax Σᵢ [dᵢ log Pᵢ + (1 − dᵢ) log(1 − Pᵢ)], by Fisher scoring on (logit p, logit π, log T)
```

## Contract

The contract `weights_from_outcomes`, shared with [`binned_detection_fraction`](binned_detection_fraction.md), [`logistic_regression`](logistic_regression.md).

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `predictor` | ({sample}) | `{predictor}` |
| input | `outcome` | ({sample}) | `1` |
| output | `weights` | (param) | `one per parameter` |

Settings: `misses` = `fitted`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `function` | `probability_of_an_outcome` | `waits_from_a_yes` = True |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `I*n*(10 + 6*p + 2*p**2)` | derived: each of the I scoring steps evaluates n probabilities with one exponential, about ten operations, their p derivatives, about six each, and the p by p information, a product and a sum for each of its entries |
| memory | `n*(p + 3)` | derived: the n by p derivatives, beside the waits, the outcomes and the probabilities |
| accuracy | `data_dependent` | data dependent |

## Where the bench exercised it

Caveats, not costs: selection ranks plans on the declared numbers above, and each finding holds for the world its scenario built.

| Scenario | Realism | Plan | What the bench found | Evidence |
| --- | --- | --- | --- | --- |
| `leak_seen_again_v1` | real truth | two_state_markov_chain | skill 0.03 (baseline), 0.00 (against_the_s_shaped_curve), -0.03 (against_its_own_record), 0.01 (never_missed), -0.14 (fitted_within_six_hours), 0.03 (grouped_within_500_m), 0.03 (from_south_to_north), 0.03 (half_an_hour_apart) | `evidence/geobench/leak_seen_again_v1.json` |

## Where it is used

- `chance_of_rain_between_the_stations`, clause `map_the_odds_of_rain`: wrong answer (asked for approximate_posterior; it gives probability_of_an_outcome).
- `chance_of_rain_tomorrow`, clause `rain_chance_by_temperature_range`: undetermined (needs waits_from_a_yes, which the sentence does not declare).
- `did_the_notices_shorten_the_leaks`, clause `plume_share_either_side_of_the_notices`: wrong answer (asked for effect_against_a_comparison_group; it gives probability_of_an_outcome).
- `estimate_detection_probability`, clause `fit_detection_curve`: undetermined (needs waits_from_a_yes, which the sentence does not declare).
- `estimate_sea_level_trend`, clause `fit_sea_level_trend`: wrong answer (asked for calibrated_interval; it gives probability_of_an_outcome).
- `find_dominant_tides`, clause `fit_tidal_harmonics`: wrong answer (asked for least_squared_misfit; it gives probability_of_an_outcome).
- `fit_a_background_model_by_minibatches`, clause `fit_background_model`: wrong answer (asked for least_squared_misfit; it gives probability_of_an_outcome).
- `forecast_next_day_temperature`, clause `learn_next_day_from_past_week`: wrong answer (asked for best_estimate; it gives probability_of_an_outcome).
- `heatwave_chance_by_soil_moisture`, clause `heatwave_chance_by_deficit`: undetermined (needs waits_from_a_yes, which the sentence does not declare).
- `how_fast_does_this_person_clear_it`, clause `fit_the_persons_rates`: wrong answer (asked for penalised_least_squares; it gives probability_of_an_outcome).
- `how_many_jobs_did_the_wage_rise_cost`, clause `jobs_either_side_of_the_line`: wrong answer (asked for effect_against_a_comparison_group; it gives probability_of_an_outcome).
- `how_much_el_nino_warms_the_globe`, clause `fit_warming_and_el_nino`: wrong answer (asked for least_squared_misfit; it gives probability_of_an_outcome).
- `is_this_person_getting_stronger`, clause `fit_the_power_trend`: wrong answer (asked for calibrated_interval; it gives probability_of_an_outcome).
- `particle_backscatter_profiles_from_floats`, clause `learn_profile_from_surface`: wrong answer (asked for best_estimate; it gives probability_of_an_outcome).
- `salinity_where_the_float_lost_its_sensor`, clause `learn_salinity_from_temperature`: wrong answer (asked for calibrated_interval; it gives probability_of_an_outcome).
- `sst_from_iasi_with_input_noise`, clause `retrieve_sst_with_input_noise`: wrong answer (asked for calibrated_interval; it gives probability_of_an_outcome).
- `will_the_leak_still_be_on`, clause `chance_seen_again_by_wait`: admitted. A feasible plan uses it, but a faster one was chosen.
- `yearly_rain_where_there_is_no_gauge`, clause `learn_yearly_rain_from_climate`: wrong answer (asked for calibrated_interval; it gives probability_of_an_outcome).

## In GeoStack

**jejjohnson/plumax** (GeoModels), read.
- [`fit_persistence`](https://github.com/jejjohnson/plumax/blob/1876f2c4d7ad680208200c34a08e9be4ad38748a/src/plumax/population/_src/persistence_fit.py#L110) in `src/plumax/population/_src/persistence_fit.py`
- [`log_prob_given_discovery`](https://github.com/jejjohnson/plumax/blob/1876f2c4d7ad680208200c34a08e9be4ad38748a/src/plumax/population/_src/selection.py#L85) in `src/plumax/population/_src/selection.py`

How the code differs from this entry:
It samples the two switching rates of each source on its own, with log-normal priors, and conditions on the overpass that found the source.
The entry fits one pair of rates for every source by maximum likelihood, and one chance of a sighting with them.

**jejjohnson/pyrox** (GeoML), read.
- [`OnOffRateSource`](https://github.com/jejjohnson/pyrox/blob/a17ed06f65066d3a95c74384a2f2db6fe24e7da3/packages/pyrox-xtreme/src/pyrox_xtreme/point_processes/operators/onoff.py#L50) in `packages/pyrox-xtreme/src/pyrox_xtreme/point_processes/operators/onoff.py`
- [`OnOffRateSource.transition_matrix`](https://github.com/jejjohnson/pyrox/blob/a17ed06f65066d3a95c74384a2f2db6fe24e7da3/packages/pyrox-xtreme/src/pyrox_xtreme/point_processes/operators/onoff.py#L144) in `packages/pyrox-xtreme/src/pyrox_xtreme/point_processes/operators/onoff.py`
- [`OnOffRateSource.log_prob`](https://github.com/jejjohnson/pyrox/blob/a17ed06f65066d3a95c74384a2f2db6fe24e7da3/packages/pyrox-xtreme/src/pyrox_xtreme/point_processes/operators/onoff.py#L193) in `packages/pyrox-xtreme/src/pyrox_xtreme/point_processes/operators/onoff.py`

How the code differs from this entry:
The same chain, with a rate of emission held while the source is on.
Its likelihood is that of a whole record of looks through a forward filter, not of each look given only the one before, and the chance of a sighting is given to it look by look instead of being fitted.

## Other notations

```tex
\rEst{P_i} = \rOut{\beta_1} \left[ \rOut{\beta_2} + (1 - \rOut{\beta_2}) \exp(-\rIn{r_i} / \rOut{\beta_3}) \right]
\rEst{\gvect{\theta}} \leftarrow \rEst{\gvect{\theta}} + (\rEst{\mat{J}}^\top \rEst{\mat{W}} \rEst{\mat{J}})^{-1} \rEst{\mat{J}}^\top \rEst{\mat{W}} (\rIn{\vect{d}} - \rEst{\vect{P}}), \text{ then } \rOut{\gvect{\beta}} = (\sigma(\rEst{\theta_1}), \sigma(\rEst{\theta_2}), \exp \rEst{\theta_3})
```

```scipy
optimize.curve_fit(lambda r, p, share, memory: p * (share + (1 - share) * np.exp(-r / memory)), predictor, outcome, p0=(0.7, 0.5, np.median(predictor)), bounds=(0, [1, 1, np.inf]))[0]  # least squares, not likelihood
```

```jax
def two_state_markov_chain(
    predictor: Float[Array, "sample"],
    outcome: Bool[Array, "sample"],
    *,
    iterations: int = 50,
) -> Float[Array, "param"]:
    hits = outcome.astype(predictor.dtype)

    def natural(theta):
        # β = (σ(θ₁), σ(θ₂), exp θ₃), so that no step leaves the limits
        return jax.nn.sigmoid(theta[0]), jax.nn.sigmoid(theta[1]), jnp.exp(theta[2])

    def chance(theta):
        # Pᵢ = p [π + (1 − π) exp(−rᵢ / T)]
        seen, share, memory = natural(theta)
        return seen * (share + (1 - share) * jnp.exp(-predictor / memory))

    def scoring(_, theta):
        probability = chance(theta)
        slopes = jax.jacfwd(chance)(theta)
        # W = diag(1 / (Pᵢ (1 − Pᵢ)))
        precision = 1 / (probability * (1 - probability))
        weighted = einx.multiply("sample a, sample -> sample a", slopes, precision)
        # ∇ = Jᵀ W (d − P) and the information Jᵀ W J
        gradient = einx.dot("sample a, sample -> a", weighted, hits - probability)
        information = einx.dot("sample a, sample b -> a b", weighted, slopes)
        operator = lx.MatrixLinearOperator(information, lx.positive_semidefinite_tag)
        # θ ← θ + (Jᵀ W J)⁻¹ ∇
        return theta + lx.linear_solve(operator, gradient).value

    start = jnp.array([1.0, 0.0, 0.0], dtype=predictor.dtype)
    start = start.at[2].set(jnp.log(jnp.median(predictor)))
    theta = jax.lax.fori_loop(0, iterations, scoring, start)
    weights = jnp.stack(natural(theta))
    return weights
```

```rust
fn two_state_markov_chain(
    predictor: ArrayView1<f64>,
    outcome: ArrayView1<bool>,
    iterations: usize,
) -> Array1<f64> {
    let sigmoid = |x: f64| 1.0 / (1.0 + (-x).exp());
    // θ = (logit p, logit π, log T), started at the mean wait
    let mut theta = array![1.0, 0.0, predictor.mean().unwrap().ln()];
    for _ in 0..iterations {
        let (seen, share, memory) = (sigmoid(theta[0]), sigmoid(theta[1]), theta[2].exp());
        let mut gradient = Array1::<f64>::zeros(3);
        let mut information = Array2::<f64>::zeros((3, 3));
        for (&wait, &hit) in predictor.iter().zip(outcome.iter()) {
            let kept = (-wait / memory).exp();
            // Pᵢ = p [π + (1 − π) exp(−rᵢ / T)]
            let probability = seen * (share + (1.0 - share) * kept);
            // the row of J: ∂Pᵢ/∂θ
            let slopes = [
                (1.0 - seen) * probability,
                seen * share * (1.0 - share) * (1.0 - kept),
                seen * (1.0 - share) * kept * wait / memory,
            ];
            let precision = 1.0 / (probability * (1.0 - probability));
            let residual = if hit { 1.0 } else { 0.0 } - probability;
            for a in 0..3 {
                // Jᵀ W (d − P) and Jᵀ W J
                gradient[a] += precision * residual * slopes[a];
                for b in 0..3 {
                    information[[a, b]] += precision * slopes[a] * slopes[b];
                }
            }
        }
        // θ ← θ + (Jᵀ W J)⁻¹ ∇
        theta = &theta + &information.solve(&gradient).unwrap();
    }
    array![sigmoid(theta[0]), sigmoid(theta[1]), theta[2].exp()]
}
```

## Principles it rests on

- `intermittency`: A source that emits only part of the time has a total set by how often it is on as much as by how strongly, so a mean over the times it was seen overstates it.
- `detection_bias`: An observation that saw nothing is not an observation of zero when the instrument misses weak signals, so the detected values are a biased sample of the true ones.
- `sampling_adequacy`: A result computed from the sampled part of a field says nothing about the part that was not sampled.

## Sources

- Kalbfleisch and Lawless (1985), The Analysis of Panel Data under a Markov Assumption, Journal of the American Statistical Association 80(392), 863–871, [doi:10.1080/01621459.1985.10478195](https://doi.org/10.1080/01621459.1985.10478195) (continuous-time Markov models fitted to states seen only at some times)
- Jackson (2011), Multi-State Models for Panel Data: The msm Package for R, Journal of Statistical Software 38(8), [doi:10.18637/jss.v038.i08](https://doi.org/10.18637/jss.v038.i08) (the same models when a state can be misread, as a leak that was missed)
