# cloud_shaped_holdout

Also called: cross-validation on real gap shapes.

Verb: `estimate_statistics`, a kind of `estimation`.
Rung: algorithm.
Layer: general.

Hide observed values in the shapes real gaps take (the cloud mask of another day laid over a clear one), fill them again, and take the misfit there as the error of the gaps.

## What the name hides

That gaps laid on clear days are like gaps on cloudy days in where they fall, but not in what lies under them: weather under a cloud differs from weather under a clear sky, so even this error is a lower bound.

## Steps

The name stands for these steps, joined by `for_each`.

|  | Step | Verb | What it does |
| --- | --- | --- | --- |
| 1 | [`eof_reconstruction`](eof_reconstruction.md) | `map` | Fill the gaps of a stack of images with a few patterns in space and time: start the gaps at the mean, take the leading patterns of the whole stack, put back what they give in the gaps, and repeat until the gaps stop changing; the number of patterns is the one that best predicts values held out. |

## In maths

```text
a_{t,c} = m_{t,c} (1 − m_{t+δ,c});  h⁽ʳ⁾_{t,c} = a_{t,c} [n⁽ʳ⁾_t < s n_obs];  X̂⁽ʳ⁾ = g(X, M − H⁽ʳ⁾);  ε² = Σ h (x̂ − x)² / Σ h over R repeats
```

## Contract

The contract `holdout_error_of_a_fill`, shared with [`random_holdout`](random_holdout.md).

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `values` | (time, cell) | `{value}` |
| input | `observed` | (time, cell) | `1` |
| output | `error` | scalar | `{value}` |

Settings: `held_out_share` = `0.03`, `repeats` = `5`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `error_where_missing` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `R*I*r*T*N` | illustrative |
| memory | `3*T*N` | illustrative |
| accuracy | `data_dependent` | data dependent |

## Where the bench exercised it

Caveats, not costs: selection ranks plans on the declared numbers above, and each finding holds for the world its scenario built.

| Scenario | Realism | Plan | What the bench found | Evidence |
| --- | --- | --- | --- | --- |
| `sst_cloud_gaps_v1` | referee | eof_reconstruction → cloud_shaped_holdout | error ratio 1.48 (baseline), 0.54 (clouds_over_cold_water) | `evidence/geobench/sst_cloud_gaps_v1.json` |

## Where it is used

- `background_covariance_from_few_pixels`, clause `estimate_background_covariance`: wrong answer (asked for invertible_covariance; it gives error_where_missing).
- `chance_of_a_hot_year`, clause `set_high_threshold`: wrong answer (asked for quantile_of_a_sample; it gives error_where_missing).
- `effective_resolution_of_sla_maps`, clause `resolve_map_against_held_out_tracks`: wrong answer (asked for smallest_resolved_scale; it gives error_where_missing).
- `ensemble_covariance_of_a_column`, clause `ensemble_covariance_over_levels`: wrong answer (asked for invertible_covariance; it gives error_where_missing).
- `error_of_a_map_where_no_station_stands`, clause `score_mean_high_map_on_unseen_blocks`: wrong answer (asked for error_on_unseen_blocks; it gives error_where_missing).
- `estimate_annual_emissions_from_overpasses`, clause `estimate_mean_emission_rate`: wrong answer (asked for calibrated_interval; it gives error_where_missing).
- `estimate_heat_return_period`, clause `set_high_threshold`: wrong answer (asked for quantile_of_a_sample; it gives error_where_missing).
- `fill_cloud_gaps_sst`, clause `estimate_gap_error`: admitted. It is in the plan selection chose.
- `find_dominant_tides`, clause `estimate_sea_level_spectrum`: wrong answer (asked for variance; it gives error_where_missing).
- `find_emission_change`, clause `estimate_baseline_flux`: wrong answer (asked for usual_level_and_spread; it gives error_where_missing).
- `find_heatwave_events`, clause `estimate_heat_threshold`: wrong answer (asked for quantile_of_a_sample; it gives error_where_missing).
- `how_alike_are_nearby_stations`, clause `mean_high_variogram`: wrong answer (asked for spatial_dependence; it gives error_where_missing).
- `intervals_around_a_learned_map`, clause `conformal_interval_per_cell`: wrong answer (asked for calibrated_interval; it gives error_where_missing).
- `intervals_around_next_day_temperature`, clause `interval_around_next_day`: wrong answer (asked for calibrated_interval; it gives error_where_missing).
- `measure_labeller_agreement`, clause `score_labeller_agreement`: wrong answer (asked for agreement_beyond_chance; it gives error_where_missing).
- `ranks_of_an_ssh_ensemble`, clause `rank_ssh_analysis_among_members`: wrong answer (asked for rank_of_truth_uniform; it gives error_where_missing).
- `score_heatwave_days_of_a_reconstruction`, clause `score_heatwave_detection`: wrong answer (asked for event_detection_skill; it gives error_where_missing).
- `shared_information_at_a_mooring`, clause `estimate_shared_information`: wrong answer (asked for information_shared_by_features; it gives error_where_missing).
- `sla_variogram_along_track`, clause `sla_variogram`: wrong answer (asked for spatial_dependence; it gives error_where_missing).
- `typical_summer_maximum_despite_glitches`, clause `typical_maximum_despite_glitches`: wrong answer (asked for usual_level_and_spread; it gives error_where_missing).
- `validate_a_learned_map_on_unseen_regions`, clause `score_mapper_on_unseen_regions`: wrong answer (asked for error_on_unseen_blocks; it gives error_where_missing).
- `what_the_land_tells_the_heat`, clause `information_between_land_and_heat`: wrong answer (asked for information_between_blocks; it gives error_where_missing).

## In GeoStack

Searched for and not found.
Searched: geotoolz's restore and transforms modules and vardax, for "cross_valid", "holdout" and "held_out".
The gap fillers (nearest, inverse distance, Laplacian, biharmonic) return no error.

## Other notations

```tex
\rEst{a_{t,c}} = \rIn{m_{t,c}} (1 - \rIn{m_{t + \delta, c}})
\rEst{n_\text{obs}} = \sum_{t,c} \rIn{m_{t,c}}
\rEst{h_{t,c}^{(r)}} = \rEst{a_{t,c}} [\rEst{n_t^{(r)}} < \rPar{s} \rEst{n_\text{obs}}]
\rEst{\hat{\mat{X}}^{(r)}} = \rExt{g}(\rIn{\mat{X}}, \rIn{\mat{M}} - \rEst{\mat{H}^{(r)}}), \text{ for } r = 1, \ldots, \rPar{R}
\rOut{\varepsilon}^2 = \frac{\sum_{r,t,c} \rEst{h_{t,c}^{(r)}} (\rEst{\hat{x}_{t,c}^{(r)}} - \rIn{x_{t,c}})^2}{\sum_{r,t,c} \rEst{h_{t,c}^{(r)}}}
```

```jax
def cloud_shaped_holdout(
    values: Float[Array, "time cell"],
    observed: Bool[Array, "time cell"],
    *,
    refill: Callable,
    shift: int,
    held_out_share: float = 0.03,
    repeats: int = 5,
    key: PRNGKeyArray,
) -> Float[Array, ""]:
    # a_{t,c} = m_{t,c} (1 − m_{t+δ,c}): clear today, cloudy δ days later
    later = jnp.roll(observed, -shift, axis=0)
    clouds = jnp.logical_and(observed, jnp.logical_not(later))
    # n_obs = Σ m
    clear = jnp.sum(observed)
    per_day = einx.sum("time [cell]", clouds)

    def repeat(subkey):
        # the days in a random order, and n⁽ʳ⁾_t: the cloud cells of the days before
        order = jax.random.permutation(subkey, values.shape[0])
        before = jnp.cumsum(per_day[order]) - per_day[order]
        # h⁽ʳ⁾ = a [n⁽ʳ⁾_t < s n_obs], back in the days' own order
        chosen = (
            jnp.zeros(values.shape[0], dtype=bool)
            .at[order]
            .set(before < held_out_share * clear)
        )
        held = jnp.logical_and(clouds, einx.rearrange("time -> time 1", chosen))
        # X̂⁽ʳ⁾ = g(X, M − H⁽ʳ⁾)
        kept = jnp.logical_and(observed, jnp.logical_not(held))
        filled = refill(values, kept)
        misfit = jnp.where(held, filled - values, 0.0)
        return jnp.sum(misfit**2), jnp.sum(held)

    squares, counts = jax.lax.map(repeat, jax.random.split(key, repeats))
    # ε² = Σ_r Σ h (x̂ − x)² / Σ_r Σ h
    error = jnp.sqrt(jnp.sum(squares) / jnp.sum(counts))
    return error
```

```rust
fn cloud_shaped_holdout(
    values: ArrayView2<f64>,
    observed: ArrayView2<bool>,
    refill: impl Fn(ArrayView2<f64>, ArrayView2<bool>) -> Array2<f64>,
    shift: usize,
    held_out_share: f64,
    repeats: usize,
    seed: u64,
) -> f64 {
    let (days, cells) = observed.dim();
    // a_{t,c} = m_{t,c} (1 − m_{t+δ,c}), the days wrapping round
    let clouds = Array2::from_shape_fn((days, cells), |(t, c)| {
        observed[[t, c]] && !observed[[(t + shift) % days, c]]
    });
    // n_obs = Σ m
    let clear = observed.iter().filter(|&&on| on).count() as f64;
    let per_day: Vec<f64> = clouds
        .rows()
        .into_iter()
        .map(|row| row.iter().filter(|&&on| on).count() as f64)
        .collect();
    let mut rng = StdRng::seed_from_u64(seed);
    let (mut squares, mut count) = (0.0, 0.0);
    for _ in 0..repeats {
        // the days in a random order; h⁽ʳ⁾ = a [n⁽ʳ⁾_t < s n_obs]
        let mut order: Vec<usize> = (0..days).collect();
        order.shuffle(&mut rng);
        let mut chosen = vec![false; days];
        let mut before = 0.0;
        for &day in &order {
            chosen[day] = before < held_out_share * clear;
            before += per_day[day];
        }
        let held = Array2::from_shape_fn((days, cells), |(t, c)| clouds[[t, c]] && chosen[t]);
        // X̂⁽ʳ⁾ = g(X, M − H⁽ʳ⁾)
        let kept = Zip::from(&observed)
            .and(&held)
            .map_collect(|&clear, &hidden| clear && !hidden);
        let filled = refill(values, kept.view());
        Zip::from(&held)
            .and(&filled)
            .and(&values)
            .for_each(|&hidden, &guess, &truth| {
                if hidden {
                    squares += (guess - truth).powi(2);
                    count += 1.0;
                }
            });
    }
    // ε² = Σ_r Σ h (x̂ − x)² / Σ_r Σ h
    (squares / count).sqrt()
}
```

```numpy
clouds = observed & np.roll(~observed, -shift, axis=0)
order = rng.permutation(len(observed))
per_day = clouds[order].sum(axis=1)
laid = order[np.cumsum(per_day) - per_day < held_out_share * observed.sum()]
held = np.zeros_like(observed)
held[laid] = clouds[laid]
error = np.sqrt(np.mean((refill(values, observed & ~held) - values)[held] ** 2))
```

## Principles it rests on

- `missing_not_at_random`: When whether a value is missing depends on the value itself or on what causes it, the observed values are not a sample of the missing ones, and errors measured where data exist understate those where they do not.

## Sources

- Beckers and Rixen (2003), J. Atmos. Oceanic Technol. 20(12), 1839–1856, [doi:10.1175/1520-0426(2003)020<1839:ECADFF>2.0.CO;2](https://doi.org/10.1175/1520-0426%282003%29020%3C1839%3AECADFF%3E2.0.CO%3B2)
