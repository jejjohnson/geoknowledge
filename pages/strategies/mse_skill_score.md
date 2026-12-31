# mse_skill_score

Also called: skill score, mean square error skill score.

Sits at: evaluation metric (evaluation stack, spec tier), step skill score.

Verb: `combine`, a kind of `transformation`.
Rung: primitive.
Layer: general.

Score a set of forecasts by how much smaller their squared error is than that of a reference forecast on the same cases, and say whether it is smaller at all.

## What the name hides

The reference, which decides what skill means: persistence at short leads, climatology at long ones.
That the cases are the same for both and the verifying field the same, which includes its own error.
That squared error rewards blur: a front slightly out of place is punished twice, so the forecast that wins can be the smoother one.
That is fine for the heat in a box, and not enough for where the front is.

## Steps

The name stands for these steps, joined by `for_each`.

|  | Step | Verb | What it does |
| --- | --- | --- | --- |
| 1 | [`persistence_forecast`](persistence_forecast.md) | `forecast` | Forecast that the field at the lead is the field today. |

## In maths

```text
SS = 1 − MSE(forecast) / MSE(reference), the reference persistence: case h issued at step t_h verifies against the record at t_h + τ and is compared with the record at t_h; the forecast beats the reference when SS > 0
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `forecasts` | ({case}, cell) | `{value}` |
| input | `record` | (time, cell) | `{value}` |
| output | `decision` | scalar | `1` |

Settings: `reference` = `persistence`, `lead_days` = `10`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `boolean` | `beats_reference` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `3*H*N` | illustrative |
| memory | `2*N` | illustrative |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `can_this_water_still_build_shells`, clause `how_far_the_water_is_from_dissolving_shells`: wrong answer (asked for saturation_with_a_mineral; it gives beats_reference).
- `drifters_from_their_eddy_centres`, clause `drifter_to_eddy_geodesics`: wrong answer (asked for shortest_path_on_the_ellipsoid; it gives beats_reference).
- `estimate_detection_probability`, clause `scale_rates_by_wind`: wrong answer (asked for ratio; it gives beats_reference).
- `forecast_sea_level_anomaly`, clause `score_against_persistence`: admitted. It is in the plan selection chose.
- `gulf_stream_front_in_its_place`, clause `measure_front_offset`: wrong answer (asked for distance_out_of_place; it gives beats_reference).
- `gulf_stream_front_kept_sharp`, clause `measure_front_sharpness`: wrong answer (asked for share_of_the_true_slope; it gives beats_reference).
- `how_much_carbon_dioxide_is_this_water_taking_up`, clause `how_much_carbon_crosses_the_surface`: wrong answer (asked for carbon_crossing_the_surface; it gives beats_reference).
- `how_much_carbon_is_this_bloom_fixing`, clause `how_much_carbon_the_lit_column_fixes`: wrong answer (asked for carbon_fixed_in_the_column; it gives beats_reference).
- `how_much_methane_do_these_paddies_give_off`, clause `how_much_gas_the_paddies_give_off`: wrong answer (asked for gas_a_flooded_field_gives_off; it gives beats_reference).
- `how_much_methane_does_this_herd_give_off`, clause `how_much_gas_the_herds_give_off`: wrong answer (asked for gas_a_herd_gives_off; it gives beats_reference).
- `how_much_methane_does_this_marsh_give_off`, clause `how_much_gas_the_marsh_gives_off`: wrong answer (asked for gas_flooded_ground_gives_off; it gives beats_reference).
- `how_much_methane_should_this_tip_be_making`, clause `how_much_gas_the_tip_gives_off`: wrong answer (asked for gas_a_buried_stock_gives_off; it gives beats_reference).
- `how_much_more_acid_has_this_water_become`, clause `how_much_more_acid_the_water_is`: wrong answer (asked for ratio; it gives beats_reference).
- `how_much_more_carbon_before_one_and_a_half_degrees`, clause `the_heat_the_carbon_holds_back`: wrong answer (asked for heating_from_a_gas_concentration; it gives beats_reference).
- `how_much_of_this_bloom_sinks_for_good`, clause `how_much_carbon_the_lit_column_fixes`: wrong answer (asked for carbon_fixed_in_the_column; it gives beats_reference).
- `how_much_of_this_bloom_sinks_for_good`, clause `how_much_carbon_leaves_the_light`: wrong answer (asked for carbon_leaving_the_lit_column; it gives beats_reference).
- `how_much_of_this_bloom_sinks_for_good`, clause `how_much_of_it_gets_deep_enough`: wrong answer (asked for carbon_reaching_a_depth; it gives beats_reference).
- `how_much_warming_is_still_in_the_pipeline`, clause `the_heat_the_carbon_holds_back`: wrong answer (asked for heating_from_a_gas_concentration; it gives beats_reference).
- `how_old_is_the_water_from_this_spring`, clause `how_long_the_water_was_on_its_way`: wrong answer (asked for time_water_takes_to_travel; it gives beats_reference).
- `map_flood_extent`, clause `difference_backscatter`: wrong answer (asked for difference; it gives beats_reference).
- `rank_facilities_by_unreported_methane`, clause `compute_excess_over_reported`: wrong answer (asked for difference; it gives beats_reference).
- `score_an_ssh_ensemble_forecast`, clause `score_ssh_ensemble`: wrong answer (asked for proper_score; it gives beats_reference).
- `spread_of_an_ssh_ensemble`, clause `check_ssh_ensemble_spread`: wrong answer (asked for spread_matches_error; it gives beats_reference).
- `sst_patterns_of_a_reconstruction`, clause `compare_sst_patterns`: wrong answer (asked for pattern_similarity; it gives beats_reference).

## In GeoStack

**jejjohnson/geotoolz** (GeoStack), read.
- [`rmse_skill_scores`](https://github.com/jejjohnson/geotoolz/blob/d66f30608ea1e6c9394b67b78811dbf30a3e9fae/packages/xrtoolz-ops/src/xrops/metrics/_src/composite.py#L15) in `packages/xrtoolz-ops/src/xrops/metrics/_src/composite.py`

How the code differs from this entry:
RMSE diagnostics of a prediction against one reference field (the truth); there is no reference forecast, such as persistence, against which the prediction's error is compared.

## Other notations

```tex
\rEst{SS} = 1 - \frac{\sum_h \Vert \rIn{\hat{\vect{x}}_h} - \rIn{\vect{x}_{t_h + \tau}} \Vert^2}{\sum_h \Vert \rIn{\vect{x}_{t_h}} - \rIn{\vect{x}_{t_h + \tau}} \Vert^2}, \text{ the cases issued at } \rPar{t_h} \text{ with lead } \rPar{\tau}
\rOut{b} = [\rEst{SS} > 0]
```

```numpy
skill = 1 - np.mean((forecasts - verifying) ** 2) / np.mean((persisted - verifying) ** 2)
decision = skill > 0
```

```jax
def mse_skill_score(
    forecasts: Float[Array, "case cell"], record: Float[Array, "time cell"], *, issued: Int[Array, "case"], lead: int
) -> Bool[Array, ""]:
    # the verifying fields and the persisted ones, case by case
    verifying = record[issued + lead]
    persisted = record[issued]
    # SS = 1 − MSE_f / MSE_r
    skill = 1 - jnp.mean((forecasts - verifying) ** 2) / jnp.mean((persisted - verifying) ** 2)
    # b = [SS > 0]
    decision = skill > 0
    return decision
```

```rust
fn mse_skill_score(forecasts: ArrayView2<f64>, record: ArrayView2<f64>, issued: &[usize], lead: usize) -> bool {
    let (mut forecast_error, mut reference_error) = (0.0, 0.0);
    for (h, &t) in issued.iter().enumerate() {
        // the verifying field and the persisted one
        let verifying = record.row(t + lead);
        forecast_error += (&forecasts.row(h) - &verifying).mapv(|d| d * d).sum();
        reference_error += (&record.row(t) - &verifying).mapv(|d| d * d).sum();
    }
    // SS = 1 − MSE_f / MSE_r, and b = [SS > 0]
    1.0 - forecast_error / reference_error > 0.0
}
```

## Principles it rests on

- `reference_forecast`: A forecast is skilful only by comparison with a forecast that costs nothing, such as persistence or climatology, scored on the same cases.
- `double_penalty`: A sharp feature placed slightly in the wrong place is penalised twice by a pointwise error, once where it is and once where it should have been, so a pointwise score prefers a smooth answer to a realistic one.

## Sources

- Murphy (1988), Mon. Weather Rev. 116(12), 2417–2424, [doi:10.1175/1520-0493(1988)116<2417:SSBOTM>2.0.CO;2](https://doi.org/10.1175/1520-0493%281988%29116%3C2417%3ASSBOTM%3E2.0.CO%3B2)
