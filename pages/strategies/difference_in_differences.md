# difference_in_differences

Also called: difference in differences, two-way comparison of before and after.

Lives: in memory.

Verb: `regress`, a kind of `estimation`.
Rung: algorithm.
Layer: general.

What a change did to the group it reached: each unit's change from before to after, then the average of those changes where the change arrived, less the average where it did not, with the standard error taken over units so that one group moving together is not counted as evidence.

## What the name hides

That the comparison group stands in for a world that did not happen, which nothing in the record can show.
That every unit counts the same, whatever its size, so one small county weighs as much as a city.
That a level shift is all it finds: a change whose effect grows over the window is reported as its average over that window.
And that with one unit on a side there is no spread to take, so the answer comes with no error at all.

## In maths

```text
τ̂ = mean_{i in treated} Δ_i − mean_{i in control} Δ_i, with Δ_i = mean_{t ≥ t_0} y_it − mean_{t < t_0} y_it, and the standard error the two-sample one over the Δ_i
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `values` | ({period}, {unit}) | `{value}` |
| input | `reached` | ({unit}) | `1` |
| input | `after` | ({period}) | `1` |
| output | `effect` | scalar | `{value}` |
| output | `spread` | scalar | `{value}` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `distribution` | `effect_against_a_comparison_group` | `comparison_group_available` = True, `units_per_group` = {'min': 2} |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `T*n` | derived: each value is read once into one of the two averages of its own unit, then the units are averaged twice |
| memory | `n` | derived: one change per unit |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `chance_of_rain_between_the_stations`, clause `map_the_odds_of_rain`: wrong answer (asked for approximate_posterior; it gives effect_against_a_comparison_group).
- `chance_of_rain_tomorrow`, clause `rain_chance_by_temperature_range`: wrong answer (asked for probability_of_an_outcome; it gives effect_against_a_comparison_group).
- `did_the_notices_shorten_the_leaks`, clause `plume_share_either_side_of_the_notices`: admitted. It is in the plan selection chose.
- `estimate_detection_probability`, clause `fit_detection_curve`: wrong answer (asked for probability_of_an_outcome; it gives effect_against_a_comparison_group).
- `estimate_sea_level_trend`, clause `fit_sea_level_trend`: wrong answer (asked for calibrated_interval; it gives effect_against_a_comparison_group).
- `find_dominant_tides`, clause `fit_tidal_harmonics`: wrong answer (asked for least_squared_misfit; it gives effect_against_a_comparison_group).
- `fit_a_background_model_by_minibatches`, clause `fit_background_model`: wrong answer (asked for least_squared_misfit; it gives effect_against_a_comparison_group).
- `forecast_next_day_temperature`, clause `learn_next_day_from_past_week`: wrong answer (asked for best_estimate; it gives effect_against_a_comparison_group).
- `heatwave_chance_by_soil_moisture`, clause `heatwave_chance_by_deficit`: wrong answer (asked for probability_of_an_outcome; it gives effect_against_a_comparison_group).
- `how_fast_does_this_person_clear_it`, clause `fit_the_persons_rates`: wrong answer (asked for penalised_least_squares; it gives effect_against_a_comparison_group).
- `how_many_jobs_did_the_wage_rise_cost`, clause `jobs_either_side_of_the_line`: admitted. It is in the plan selection chose.
- `how_much_el_nino_warms_the_globe`, clause `fit_warming_and_el_nino`: wrong answer (asked for least_squared_misfit; it gives effect_against_a_comparison_group).
- `is_this_person_getting_stronger`, clause `fit_the_power_trend`: wrong answer (asked for calibrated_interval; it gives effect_against_a_comparison_group).
- `particle_backscatter_profiles_from_floats`, clause `learn_profile_from_surface`: wrong answer (asked for best_estimate; it gives effect_against_a_comparison_group).
- `salinity_where_the_float_lost_its_sensor`, clause `learn_salinity_from_temperature`: wrong answer (asked for calibrated_interval; it gives effect_against_a_comparison_group).
- `sst_from_iasi_with_input_noise`, clause `retrieve_sst_with_input_noise`: wrong answer (asked for calibrated_interval; it gives effect_against_a_comparison_group).
- `will_the_leak_still_be_on`, clause `chance_seen_again_by_wait`: wrong answer (asked for probability_of_an_outcome; it gives effect_against_a_comparison_group).
- `yearly_rain_where_there_is_no_gauge`, clause `learn_yearly_rain_from_climate`: wrong answer (asked for calibrated_interval; it gives effect_against_a_comparison_group).

## In GeoStack

Searched for and not found.
Searched: geobench's attribution runner (src/geobench/kb/runners/attribution.py at commit bc13225d273f69156b91afb854c78debeb5f97b9, read) is the stack's one piece of attribution code, and it works the other way: it fits an extreme value distribution whose location moves with the global mean temperature and reads the probability ratio between the world now and a cooler one (true_ratio, line 89), so the comparison is with a fitted distribution at another covariate, never with a group the change did not reach.
Nothing in diagnostix, geotoolz, pyrox or gaussx takes a before-and-after record of two groups.

## Other notations

```tex
\rEst{\Delta_i} = \frac{\sum_t \rIn{a_t} \rIn{y_{t i}}}{\sum_t \rIn{a_t}} - \frac{\sum_t (1 - \rIn{a_t}) \rIn{y_{t i}}}{\sum_t (1 - \rIn{a_t})}
\rOut{\hat{\tau}} = \frac{1}{\rEst{n_1}} \sum_i \rIn{d_i} \rEst{\Delta_i} - \frac{1}{\rEst{n_0}} \sum_i (1 - \rIn{d_i}) \rEst{\Delta_i}
\rOut{\hat{\sigma}_\tau} = \sqrt{\frac{s_1^2}{\rEst{n_1}} + \frac{s_0^2}{\rEst{n_0}}}, \text{ with } s_1^2 \text{ and } s_0^2 \text{ the spreads of the } \rEst{\Delta_i} \text{ in each group}
```

```numpy
# each unit's change: its average after, less its average before
change = values[after].mean(axis=0) - values[~after].mean(axis=0)
one, nil = change[reached], change[~reached]
effect = one.mean() - nil.mean()
# the spread over units, so that a group moving together is not evidence
spread = np.sqrt(one.var(ddof=1) / one.size + nil.var(ddof=1) / nil.size)
```

```jax
def difference_in_differences(
    values: Float[Array, "period unit"],
    reached: Bool[Array, "unit"],
    after: Bool[Array, "period"],
) -> tuple[Float[Array, ""], Float[Array, ""]]:
    # each unit's change: its average after, less its average before
    late = jnp.average(values, axis=0, weights=after)
    early = jnp.average(values, axis=0, weights=~after)
    change = late - early

    def moments(mask):
        size = jnp.sum(mask)
        mean = jnp.average(change, weights=mask)
        # the unbiased spread over the units of one group, nan with fewer than two
        spread = jnp.sum(mask * (change - mean) ** 2) / (size - 1)
        return mean, spread / size

    mean_one, var_one = moments(reached)
    mean_nil, var_nil = moments(~reached)
    return mean_one - mean_nil, jnp.sqrt(var_one + var_nil)
```

```rust
fn difference_in_differences(
    values: ArrayView2<f64>, reached: ArrayView1<bool>, after: ArrayView1<bool>,
) -> (f64, f64) {
    // each unit's change: its average after, less its average before
    let mean_over = |column: ArrayView1<f64>, mask: ArrayView1<bool>| -> f64 {
        let kept: Vec<f64> = column.iter().zip(mask).filter(|(_, m)| **m).map(|(v, _)| *v).collect();
        kept.iter().sum::<f64>() / kept.len() as f64
    };
    let change: Vec<f64> = (0..values.ncols())
        .map(|i| mean_over(values.column(i), after) - mean_over(values.column(i), after.mapv(|a| !a).view()))
        .collect();
    // the mean and the squared standard error of one group's changes
    let moments = |want: bool| -> (f64, f64) {
        let kept: Vec<f64> = change.iter().zip(reached).filter(|(_, d)| **d == want).map(|(c, _)| *c).collect();
        let size = kept.len() as f64;
        let mean = kept.iter().sum::<f64>() / size;
        let spread = kept.iter().map(|c| (c - mean).powi(2)).sum::<f64>() / (size - 1.0);
        (mean, spread / size)
    };
    let ((mean_one, var_one), (mean_nil, var_nil)) = (moments(true), moments(false));
    (mean_one - mean_nil, (var_one + var_nil).sqrt())
}
```

## Principles it rests on

- `counterfactual`: A statement that something became more likely compares the world observed with one never observed, so it rests on a model of how the second differs.
- `parallel_paths_without_the_change`: A group that the change did not reach stands in for what the reached group would have done only if the two would have moved together without it, which no record can show and the years before the change can only fail to contradict.

## Sources

- Card and Krueger (1994), Minimum Wages and Employment: A Case Study of the Fast-Food Industry in New Jersey and Pennsylvania, American Economic Review 84(4), 772–793 (the two differences, over restaurants either side of a state line)
- Bertrand, Duflo and Mullainathan (2004), How Much Should We Trust Differences-in-Differences Estimates?, The Quarterly Journal of Economics 119(1), 249–275, [doi:10.1162/003355304772839588](https://doi.org/10.1162/003355304772839588) (why the standard error is taken over units, and what happens when it is not)

Last looked up on 2026-12-29.
