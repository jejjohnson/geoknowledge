# random_holdout

Also called: random cross-validation.

Sits at: evaluation condition (evaluation stack, spec tier), step random split.

Verb: `estimate_statistics`, a kind of `estimation`.
Rung: algorithm.
Layer: general.

Hide observed values picked at random, fill them again, and take the misfit there as the error of the gaps.

## What the name hides

That a value is as likely to be missing as any other, so scattered held-out pixels, each with observed neighbours, stand for whole cloud fields with none.
Where gaps come in large shapes the error it gives is far too small.

## Steps

The name stands for these steps, joined by `for_each`.

|  | Step | Verb | What it does |
| --- | --- | --- | --- |
| 1 | [`eof_reconstruction`](eof_reconstruction.md) | `map` | Fill the gaps of a stack of images with a few patterns in space and time: start the gaps at the mean, take the leading patterns of the whole stack, put back what they give in the gaps, and repeat until the gaps stop changing; the number of patterns is the one that best predicts values held out. |

## In maths

```text
h⁽ʳ⁾_{t,c} = m_{t,c} [u⁽ʳ⁾_{t,c} < s];  X̂⁽ʳ⁾ = g(X, M − H⁽ʳ⁾);  ε² = Σ h (x̂ − x)² / Σ h over R repeats
```

## Contract

The contract `holdout_error_of_a_fill`, shared with [`cloud_shaped_holdout`](cloud_shaped_holdout.md).

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `values` | (time, cell) | `{value}` |
| input | `observed` | (time, cell) | `1` |
| output | `error` | scalar | `{value}` |

Settings: `held_out_share` = `0.03`, `repeats` = `5`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `error_where_missing` | `missing_at_random` = True |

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
| `sst_cloud_gaps_v1` | referee | eof_reconstruction → random_holdout | error ratio 0.79 (baseline), 0.35 (clouds_over_cold_water) | `evidence/geobench/sst_cloud_gaps_v1.json` |

## Where it is used

- `background_covariance_from_few_pixels`, clause `estimate_background_covariance`: wrong answer (asked for invertible_covariance; it gives error_where_missing).
- `chance_of_a_hot_year`, clause `set_high_threshold`: wrong answer (asked for quantile_of_a_sample; it gives error_where_missing).
- `effective_resolution_of_sla_maps`, clause `resolve_map_against_held_out_tracks`: wrong answer (asked for smallest_resolved_scale; it gives error_where_missing).
- `ensemble_covariance_of_a_column`, clause `ensemble_covariance_over_levels`: wrong answer (asked for invertible_covariance; it gives error_where_missing).
- `error_of_a_map_where_no_station_stands`, clause `score_mean_high_map_on_unseen_blocks`: wrong answer (asked for error_on_unseen_blocks; it gives error_where_missing).
- `estimate_annual_emissions_from_overpasses`, clause `estimate_mean_emission_rate`: wrong answer (asked for calibrated_interval; it gives error_where_missing).
- `estimate_heat_return_period`, clause `set_high_threshold`: wrong answer (asked for quantile_of_a_sample; it gives error_where_missing).
- `fill_cloud_gaps_sst`, clause `estimate_gap_error`: wrong answer (needs missing_at_random = True; declared False).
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
Searched: The same search as for the cloud-shaped holdout; nothing holds out values to score a gap fill.

## Other notations

```tex
\rEst{h_{t,c}^{(r)}} = \rIn{m_{t,c}} [\rEst{u_{t,c}^{(r)}} < \rPar{s}]
\rEst{\hat{\mat{X}}^{(r)}} = \rExt{g}(\rIn{\mat{X}}, \rIn{\mat{M}} - \rEst{\mat{H}^{(r)}}), \text{ for } r = 1, \ldots, \rPar{R}
\rOut{\varepsilon}^2 = \frac{\sum_{r,t,c} \rEst{h_{t,c}^{(r)}} (\rEst{\hat{x}_{t,c}^{(r)}} - \rIn{x_{t,c}})^2}{\sum_{r,t,c} \rEst{h_{t,c}^{(r)}}}
```

```numpy
held = observed & (rng.random(observed.shape) < share)
error = np.sqrt(np.mean((refill(values, observed & ~held) - values)[held] ** 2))
```

```jax
def random_holdout(
    values: Float[Array, "time cell"],
    observed: Bool[Array, "time cell"],
    *,
    refill: Callable,
    held_out_share: float = 0.03,
    repeats: int = 5,
    key: PRNGKeyArray,
) -> Float[Array, ""]:
    def repeat(subkey):
        # h⁽ʳ⁾ = m [u⁽ʳ⁾ < s]
        draws = jax.random.uniform(subkey, values.shape)
        held = jnp.logical_and(observed, draws < held_out_share)
        # X̂⁽ʳ⁾ = g(X, M − H⁽ʳ⁾)
        kept = jnp.logical_and(observed, jnp.logical_not(held))
        filled = refill(values, kept)
        # Σ h (x̂ − x)² and Σ h, over the hidden cells only
        misfit = jnp.where(held, filled - values, 0.0)
        return jnp.sum(misfit**2), jnp.sum(held)

    squares, counts = jax.lax.map(repeat, jax.random.split(key, repeats))
    # ε² = Σ_r Σ h (x̂ − x)² / Σ_r Σ h
    error = jnp.sqrt(jnp.sum(squares) / jnp.sum(counts))
    return error
```

```rust
fn random_holdout(
    values: ArrayView2<f64>,
    observed: ArrayView2<bool>,
    refill: impl Fn(ArrayView2<f64>, ArrayView2<bool>) -> Array2<f64>,
    held_out_share: f64,
    repeats: usize,
    seed: u64,
) -> f64 {
    let mut rng = StdRng::seed_from_u64(seed);
    let (mut squares, mut count) = (0.0, 0.0);
    for _ in 0..repeats {
        // h⁽ʳ⁾ = m [u⁽ʳ⁾ < s]
        let held = observed.mapv(|clear| clear && rng.gen_range(0.0..1.0) < held_out_share);
        // X̂⁽ʳ⁾ = g(X, M − H⁽ʳ⁾)
        let kept = Zip::from(&observed)
            .and(&held)
            .map_collect(|&clear, &hidden| clear && !hidden);
        let filled = refill(values, kept.view());
        // Σ h (x̂ − x)² and Σ h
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

## Principles it rests on

- `missing_not_at_random`: When whether a value is missing depends on the value itself or on what causes it, the observed values are not a sample of the missing ones, and errors measured where data exist understate those where they do not.

## Sources

- Beckers and Rixen (2003), EOF Calculations and Data Filling from Incomplete Oceanographic Datasets, Journal of Atmospheric and Oceanic Technology 20, 1839–1856, [doi:10.1175/1520-0426(2003)020<1839:ECADFF>2.0.CO;2](https://doi.org/10.1175/1520-0426%282003%29020%3C1839%3AECADFF%3E2.0.CO%3B2) (values set aside to choose the number of modes)
