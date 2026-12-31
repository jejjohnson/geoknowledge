# front_displacement

Also called: front position error, displacement error, phase shift error.

Lives: in memory.

Sits at: evaluation metric (evaluation stack, spec tier), step error; evaluation quantity (evaluation stack, spec tier), step derived variable.

Verb: `combine`, a kind of `transformation`.
Rung: primitive.
Layer: general.

How far a predicted front lies from the true one, in kilometres: slide the predicted map of slopes over the true one until they line up best, and read off how far it had to slide.
The middle value over many days is the score, and 0 is right.

## What the name hides

That it says nothing of how sharp the front is: a blurred front in the right place scores 0.
That the whole map slides as one, so two meanders displaced in opposite directions can cancel.
That it moves in whole cells, so an error smaller than half a cell reads as 0.
And that the slopes have to be compared, not the temperatures, whose contrast from one side of the box to the other hides the shift.

## In maths

```text
d = median_t ‖s_t ⊙ Δ‖, s_t = argmax_s Σ_n ĝ_t(n + s) g_t(n), the whole-cell shift that best lines up ĝ = |∇x̂| with g = |∇y|, and Δ = (Δ_y, Δ_x) the size of a cell; the box is taken as periodic
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `predicted` | (time, cell) | `{value}` |
| input | `observed` | (time, cell) | `{value}` |
| output | `displacement` | scalar | `km` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `distance_out_of_place` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `7.5*T*n*log2(n)` | derived: three real Fourier transforms a day, each about 2.5 n log₂ n operations |
| memory | `7*T*n` | derived: the maps, their slopes and the transforms of those, two of each, and the correlation |
| accuracy | `data_dependent` | data dependent |

## Where the bench exercised it

Caveats, not costs: selection ranks plans on the declared numbers above, and each finding holds for the world its scenario built.

| Scenario | Realism | Plan | What the bench found | Evidence |
| --- | --- | --- | --- | --- |
| `gulf_stream_temperature_forecast_v1` | real truth | front_displacement | front off by 22 km, its rival 0 km (baseline); 22 km, its rival 0 km (against_a_fading_departure); 0 km, its rival 0 km (one_day_ahead); 88 km, its rival 0 km (three_months_to_learn_from); 22 km, its rival 0 km (ten_patterns); 22 km, its rival 0 km (sixty_patterns) | `evidence/geobench/diagnostics/gulf_stream_temperature_forecast_v1.json` |

## Where it is used

- `can_this_water_still_build_shells`, clause `how_far_the_water_is_from_dissolving_shells`: wrong answer (asked for saturation_with_a_mineral; it gives distance_out_of_place).
- `drifters_from_their_eddy_centres`, clause `drifter_to_eddy_geodesics`: wrong answer (asked for shortest_path_on_the_ellipsoid; it gives distance_out_of_place).
- `estimate_detection_probability`, clause `scale_rates_by_wind`: wrong answer (asked for ratio; it gives distance_out_of_place).
- `forecast_sea_level_anomaly`, clause `score_against_persistence`: wrong answer (asked for beats_reference; it gives distance_out_of_place).
- `gulf_stream_front_in_its_place`, clause `measure_front_offset`: admitted. It is in the plan selection chose.
- `gulf_stream_front_kept_sharp`, clause `measure_front_sharpness`: wrong answer (asked for share_of_the_true_slope; it gives distance_out_of_place).
- `how_much_carbon_dioxide_is_this_water_taking_up`, clause `how_much_carbon_crosses_the_surface`: wrong answer (asked for carbon_crossing_the_surface; it gives distance_out_of_place).
- `how_much_carbon_is_this_bloom_fixing`, clause `how_much_carbon_the_lit_column_fixes`: wrong answer (asked for carbon_fixed_in_the_column; it gives distance_out_of_place).
- `how_much_methane_do_these_paddies_give_off`, clause `how_much_gas_the_paddies_give_off`: wrong answer (asked for gas_a_flooded_field_gives_off; it gives distance_out_of_place).
- `how_much_methane_does_this_herd_give_off`, clause `how_much_gas_the_herds_give_off`: wrong answer (asked for gas_a_herd_gives_off; it gives distance_out_of_place).
- `how_much_methane_does_this_marsh_give_off`, clause `how_much_gas_the_marsh_gives_off`: wrong answer (asked for gas_flooded_ground_gives_off; it gives distance_out_of_place).
- `how_much_methane_should_this_tip_be_making`, clause `how_much_gas_the_tip_gives_off`: wrong answer (asked for gas_a_buried_stock_gives_off; it gives distance_out_of_place).
- `how_much_more_acid_has_this_water_become`, clause `how_much_more_acid_the_water_is`: wrong answer (asked for ratio; it gives distance_out_of_place).
- `how_much_more_carbon_before_one_and_a_half_degrees`, clause `the_heat_the_carbon_holds_back`: wrong answer (asked for heating_from_a_gas_concentration; it gives distance_out_of_place).
- `how_much_of_this_bloom_sinks_for_good`, clause `how_much_carbon_the_lit_column_fixes`: wrong answer (asked for carbon_fixed_in_the_column; it gives distance_out_of_place).
- `how_much_of_this_bloom_sinks_for_good`, clause `how_much_carbon_leaves_the_light`: wrong answer (asked for carbon_leaving_the_lit_column; it gives distance_out_of_place).
- `how_much_of_this_bloom_sinks_for_good`, clause `how_much_of_it_gets_deep_enough`: wrong answer (asked for carbon_reaching_a_depth; it gives distance_out_of_place).
- `how_much_warming_is_still_in_the_pipeline`, clause `the_heat_the_carbon_holds_back`: wrong answer (asked for heating_from_a_gas_concentration; it gives distance_out_of_place).
- `how_old_is_the_water_from_this_spring`, clause `how_long_the_water_was_on_its_way`: wrong answer (asked for time_water_takes_to_travel; it gives distance_out_of_place).
- `map_flood_extent`, clause `difference_backscatter`: wrong answer (asked for difference; it gives distance_out_of_place).
- `rank_facilities_by_unreported_methane`, clause `compute_excess_over_reported`: wrong answer (asked for difference; it gives distance_out_of_place).
- `score_an_ssh_ensemble_forecast`, clause `score_ssh_ensemble`: wrong answer (asked for proper_score; it gives distance_out_of_place).
- `spread_of_an_ssh_ensemble`, clause `check_ssh_ensemble_spread`: wrong answer (asked for spread_matches_error; it gives distance_out_of_place).
- `sst_patterns_of_a_reconstruction`, clause `compare_sst_patterns`: wrong answer (asked for pattern_similarity; it gives distance_out_of_place).

## In GeoStack

**jejjohnson/diagnostix** (GeoNumerics), read.
- [`phase_shift_error`](https://github.com/jejjohnson/diagnostix/blob/8459cab13aa779c9cd824416cd9204f0941f6ded/src/diagnostix/_src/skill/structural.py#L104) in `src/diagnostix/_src/skill/structural.py`

How the code differs from this entry:
It gives the shift of each map in cells, and the error left once the maps are lined up.
The slopes it should be given, the size of a cell in kilometres and the median over the days are the caller's, as geobench's front_displacement does.
It is written in the array API, so it runs on JAX too.

## Other notations

```tex
\rEst{\vect{g}_t} = \vert \nabla \rIn{\vect{y}_t} \vert, \ \hat{\vect{g}}_t = \vert \nabla \rIn{\vect{x}_t} \vert
\rEst{\vect{s}_t} = \op{argmax}_{\vect{s}} \sum_n \hat{\vect{g}}_t(n + \vect{s}) \rEst{\vect{g}_t}(n)
\rOut{d} = \op{median}_t \Vert \rEst{\vect{s}_t} \odot \rCon{\gvect{\Delta}} \Vert
```

```numpy
displacement = np.median(np.linalg.norm(diagnostix.skill.phase_shift_error(slopes, true_slopes, axes=(-2, -1)).shift * cell_km, axis=-1))
```

```jax
def front_displacement(
    predicted: Float[Array, "time cell"], observed: Float[Array, "time cell"], *, shape: tuple[int, int], cell_km: tuple[float, float]
) -> Float[Array, ""]:
    def slopes(maps):
        # g = |∇y|, by centred differences
        north, east = jnp.gradient(maps.reshape(-1, *shape), *cell_km, axis=(1, 2))
        return jnp.hypot(north, east)

    # ∑ₙ ĝ(n + s) g(n) = F⁻¹(F(ĝ) F(g)*)
    transform = jnp.fft.rfft2(slopes(predicted)) * jnp.conj(jnp.fft.rfft2(slopes(observed)))
    correlation = jnp.fft.irfft2(transform, s=shape)
    best = jnp.argmax(correlation.reshape(len(predicted), -1), axis=1)
    # s_t in cells, each part in (−N/2, N/2]
    shift = [
        jnp.where(part > size // 2, part - size, part)
        for part, size in zip(jnp.unravel_index(best, shape), shape, strict=True)
    ]
    # d = median_t ‖s_t ⊙ Δ‖
    displacement = jnp.median(jnp.hypot(shift[0] * cell_km[0], shift[1] * cell_km[1]))
    return displacement
```

```rust
fn front_displacement(
    predicted: ArrayView2<f64>,
    observed: ArrayView2<f64>,
    shape: (usize, usize),
    cell_km: (f64, f64),
) -> f64 {
    // |∇y| of one map, by centred differences, one-sided at the edges
    let (rows, columns) = shape;
    let slopes = |map: ArrayView1<f64>| -> Vec<f64> {
        let at = |r: usize, c: usize| map[r * columns + c];
        let mut found = Vec::with_capacity(rows * columns);
        for r in 0..rows {
            for c in 0..columns {
                let (south, north) = (r.saturating_sub(1), (r + 1).min(rows - 1));
                let (west, east) = (c.saturating_sub(1), (c + 1).min(columns - 1));
                let along_y = (at(north, c) - at(south, c)) / ((north - south) as f64 * cell_km.0);
                let along_x = (at(r, east) - at(r, west)) / ((east - west) as f64 * cell_km.1);
                found.push(along_y.hypot(along_x));
            }
        }
        found
    };
    let mut planner = FftPlanner::<f64>::new();
    let (along_rows, along_columns) = (planner.plan_fft_forward(columns), planner.plan_fft_forward(rows));
    // F, a transform along the rows and then along the columns; it leaves the map transposed
    let transform = |mut map: Vec<Complex<f64>>| -> Vec<Complex<f64>> {
        along_rows.process(&mut map);
        let mut turned: Vec<_> = (0..rows * columns).map(|n| map[(n % rows) * columns + n / rows]).collect();
        along_columns.process(&mut turned);
        turned
    };
    let spectrum = |map| transform(slopes(map).into_iter().map(|g| Complex::new(g, 0.0)).collect());
    let mut distances: Vec<f64> = predicted
        .rows()
        .into_iter()
        .zip(observed.rows())
        .map(|(x, y)| {
            // ∑ₙ ĝ(n + s) g(n) = F⁻¹(F(ĝ) F(g)*), and F⁻¹(a) = F(a*)* up to a constant
            let product: Vec<_> = spectrum(x).iter().zip(spectrum(y)).map(|(a, b)| a.conj() * b).collect();
            let back: Vec<_> = (0..rows * columns).map(|n| product[(n % columns) * rows + n / columns]).collect();
            let correlation = transform(back);
            let best = (0..rows * columns)
                .max_by(|&a, &b| correlation[a].re.total_cmp(&correlation[b].re))
                .unwrap();
            // s_t in cells, each part in (−N/2, N/2]
            let signed = |part: usize, size: usize| part as f64 - if part > size / 2 { size as f64 } else { 0.0 };
            (signed(best % rows, rows) * cell_km.0).hypot(signed(best / rows, columns) * cell_km.1)
        })
        .collect();
    // d = median_t ‖s_t ⊙ Δ‖
    distances.sort_by(f64::total_cmp);
    let middle = distances.len() / 2;
    (distances[middle] + distances[(distances.len() - 1) / 2]) / 2.0
}
```

## Principles it rests on

- `double_penalty`: A sharp feature placed slightly in the wrong place is penalised twice by a pointwise error, once where it is and once where it should have been, so a pointwise score prefers a smooth answer to a realistic one.

## Sources

- Hoffman et al. (1995), Distortion Representation of Forecast Errors, Monthly Weather Review 123, 2758–2770, [doi:10.1175/1520-0493(1995)123<2758:DROFE>2.0.CO;2](https://doi.org/10.1175/1520-0493%281995%29123%3C2758%3ADROFE%3E2.0.CO%3B2) (forecast error split into a displacement and the rest)
- Ebert and McBride (2000), Verification of precipitation in weather systems: determination of systematic errors, Journal of Hydrology 239, 179–202, [doi:10.1016/S0022-1694(00)00343-7](https://doi.org/10.1016/S0022-1694%2800%2900343-7) (the forecast shifted until it best matches the observations)
- Guizar-Sicairos, Thurman and Fienup (2008), Efficient subpixel image registration algorithms, Optics Letters 33, 156–158, [doi:10.1364/OL.33.000156](https://doi.org/10.1364/OL.33.000156) (the shift read off the peak of a cross-correlation by Fourier transforms)
