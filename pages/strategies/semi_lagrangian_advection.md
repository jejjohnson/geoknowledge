# semi_lagrangian_advection

Taught in: numerical methods (chapter 21).

Lives: in memory.

Verb: `forecast`, a kind of `simulation`.
Rung: algorithm.
Layer: general.

Advect a field by asking, for each grid point, where the air there came from, and interpolating the old field at that place.

## What the name hides

That it has no step limit from the wind, which is why it is used.
That it does not conserve the total: each interpolation loses or adds a little.
And the interpolation, which smooths at each step, so many small steps blur more than a few large ones.

## In maths

```text
sᵢ* = sᵢ − Δt u(sᵢ), held inside the grid;  c(sᵢ, t + Δt) = Σ_{a,b} β₃(r* − r_a) β₃(q* − q_b) c_{ab}, the cubic B-spline whose coefficients c_{ab} interpolate the field, mirrored at the edges
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `field` | (cell) | `{value}` |
| input | `velocity` | (cell, coord) | `m s-1` |
| output | `next_field` | (cell) | `{value}` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `stable_at_any_step` | none |
| `point_value` | `state_after_the_steps` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `73.8*(T*P)` | measured, `scipy` notation, in `geobench/costs/second_batch.json`, timed at P from 100000 to 1e+06, T from 2 to 5 |
| memory | `7.14*P` | measured, `scipy` notation, in `geobench/costs/second_batch.json`, timed at P from 100000 to 1e+06 |
| accuracy | `data_dependent` | data dependent |

## Where the bench exercised it

Caveats, not costs: selection ranks plans on the declared numbers above, and each finding holds for the world its scenario built.

| Scenario | Realism | Plan | What the bench found | Evidence |
| --- | --- | --- | --- | --- |
| `temperature_carried_three_days_v1` | real truth | semi_lagrangian_advection | skill -1.15 (baseline), -1.49 (along_the_front), -1.46 (against_a_fading_departure), -1.06 (only_the_departure_moved), -3.87 (one_long_step), -1.27 (hourly_steps), -0.63 (the_mean_current_alone), -1.56 (ten_days_ahead), -1.08 (the_height_of_each_day), -1.30 (currents_reversed), 0.06 (a_share_of_the_move), 0.03 (a_share_of_the_reversed_move), -0.25 (satellite_readings) | `evidence/geobench/temperature_carried_three_days_v1.json` |

## Where it is used

- `advance_a_plume_by_splitting`, clause `advance_plume_an_hour`: unbound (no binding from the clause's nouns to its contract).
- `advect_sst_with_long_steps`, clause `advect_sst_ten_days`: admitted. It is in the plan selection chose.
- `forecast_an_ensemble_with_a_neural_operator`, clause `advance_qg_ensemble_a_day`: unbound (no binding from the clause's nouns to its contract).
- `forecast_climate_indices_together`, clause `forecast_climate_indices`: wrong answer (asked for state_at_lead; it gives stable_at_any_step, state_after_the_steps).
- `forecast_gulf_stream_temperature`, clause `forecast_sst_ten_days`: wrong answer (asked for state_at_lead; it gives stable_at_any_step, state_after_the_steps).
- `forecast_sea_level_anomaly`, clause `forecast_sla_ten_days`: wrong answer (asked for state_at_lead; it gives stable_at_any_step, state_after_the_steps).
- `how_deep_did_the_ground_thaw_this_summer`, clause `the_front_through_the_season`: wrong answer (asked for state_at_lead; it gives stable_at_any_step, state_after_the_steps).
- `how_deep_must_the_piles_go`, clause `how_close_each_depth_comes_to_thawing`: wrong answer (asked for state_at_lead; it gives stable_at_any_step, state_after_the_steps).
- `how_far_will_the_water_table_fall_if_we_pump_this_much`, clause `where_the_table_would_stand_while_pumping`: wrong answer (asked for height_of_the_table_at_a_distance; it gives stable_at_any_step, state_after_the_steps).
- `how_many_ill_next_week`, clause `forecast_the_ill_next_week`: wrong answer (asked for state_at_lead; it gives stable_at_any_step, state_after_the_steps).
- `how_much_is_in_the_blood_at_six_hours`, clause `level_over_the_day`: wrong answer (asked for state_at_lead; it gives stable_at_any_step, state_after_the_steps).
- `how_much_more_carbon_before_one_and_a_half_degrees`, clause `the_warming_along_the_path`: wrong answer (asked for state_at_lead; it gives stable_at_any_step, state_after_the_steps).
- `how_much_warming_is_still_in_the_pipeline`, clause `the_warming_along_the_path`: wrong answer (asked for state_at_lead; it gives stable_at_any_step, state_after_the_steps).
- `how_they_will_do_on_race_day`, clause `power_on_race_day`: wrong answer (asked for sum_of_unit_responses; it gives stable_at_any_step, state_after_the_steps).
- `mix_a_column_for_a_month`, clause `mix_column_a_month`: unbound (no binding from the clause's nouns to its contract).
- `red_noise_records_at_a_buoy`, clause `draw_red_noise_records`: wrong answer (asked for one_draw_of_the_path; it gives stable_at_any_step, state_after_the_steps).
- `step_qg_model_ten_days`, clause `step_qg_ten_days`: unbound (no binding from the clause's nouns to its contract).
- `temperature_carried_for_three_days`, clause `carry_sst_three_days`: admitted. It is in the plan selection chose.
- `truth_run_of_a_chaotic_model`, clause `step_convection_model`: unbound (no binding from the clause's nouns to its contract).
- `virtual_drifters_in_the_gulf_stream`, clause `track_virtual_drifters`: wrong answer (asked for path_of_each_parcel; it gives stable_at_any_step, state_after_the_steps).
- `what_is_the_temperature_at_the_centre`, clause `centre_over_the_cook`: wrong answer (asked for state_at_lead; it gives stable_at_any_step, state_after_the_steps).
- `what_will_unemployment_be_in_six_months`, clause `the_panel_six_months_out`: wrong answer (asked for state_at_lead; it gives stable_at_any_step, state_after_the_steps).
- `when_will_it_be_done`, clause `centre_over_the_cook`: wrong answer (asked for state_at_lead; it gives stable_at_any_step, state_after_the_steps).
- `when_will_it_be_ready_to_erupt_again`, clause `refill_from_here`: wrong answer (asked for state_at_lead; it gives stable_at_any_step, state_after_the_steps).
- `when_will_the_thaw_reach_the_water_main`, clause `the_front_through_the_season`: wrong answer (asked for state_at_lead; it gives stable_at_any_step, state_after_the_steps).
- `when_will_the_village_wells_feel_the_pump`, clause `when_the_funnel_gets_there`: wrong answer (asked for fall_of_the_table_as_the_funnel_spreads; it gives stable_at_any_step, state_after_the_steps).

## In GeoStack

**jejjohnson/integrix** (Core), read.
- [`semi_lagrangian_step`](https://github.com/jejjohnson/integrix/blob/8fe9a486f93dd6e439ed2d5d6af72b279b5304bc/src/integrix/_src/march/_semi_lagrangian.py#L132) in `src/integrix/_src/march/_semi_lagrangian.py`
- [`SemiLagrangianSolver`](https://github.com/jejjohnson/integrix/blob/8fe9a486f93dd6e439ed2d5d6af72b279b5304bc/src/integrix/_src/march/_semi_lagrangian.py#L234) in `src/integrix/_src/march/_semi_lagrangian.py`

## Other notations

```tex
\rEst{\vect{s}_i^{*}} = \rCon{\vect{s}_i} - \rPar{\Delta t} \rExt{\vect{u}_i}, \text{ held inside the grid}
\rOut{c_i^{+}} = \rEst{S}(\rEst{\vect{s}_i^{*}}), \text{ with } \rEst{S}(\rCon{\vect{s}_i}) = \rIn{c_i} \text{ at every centre}
```

```scipy
next_field = ndimage.map_coordinates(field, departure_points, order=3, mode='nearest')
```

```jax
def semi_lagrangian_advection(
    field: Float[Array, "cell"],
    velocity: Float[Array, "cell coord"],
    *,
    shape: tuple[int, int],
    spacing: float,
    step: float,
) -> Float[Array, "cell"]:
    pole = jnp.sqrt(3.0) - 2

    def prefilter(line):
        # the cubic B-spline's coefficients by its recursive filter, mirrored ends:
        # c⁺ₖ = sₖ + z c⁺ₖ₋₁ forwards, then c⁻ₖ = z (c⁻ₖ₊₁ − c⁺ₖ) backwards
        # c⁺₀ = (s₀ + z^{N−1} s_{N−1} + Σ_{0<k<N−1} (zᵏ + z^{2N−2−k}) sₖ) / (1 − z^{2N−2}),
        # the causal sum over the line mirrored about both ends
        size = line.size
        k = jnp.arange(size)
        inner = (k > 0) & (k < size - 1)
        weights = pole**k + jnp.where(inner, pole ** (2 * size - 2 - k), 0.0)
        start = jnp.sum(weights * line) / (1 - pole ** (2 * size - 2))
        _, forward = jax.lax.scan(
            lambda p, s: (s + pole * p, s + pole * p), start, line[1:]
        )
        forward = jnp.concatenate([start[None], forward])
        end = pole / (pole**2 - 1) * (forward[-1] + pole * forward[-2])
        _, backward = jax.lax.scan(
            lambda n, c: (pole * (n - c), pole * (n - c)),
            end,
            forward[:-1],
            reverse=True,
        )
        return 6 * jnp.concatenate([backward, end[None]])

    def basis(t):
        # β₃ at the four nodes around a point, t its offset from the second
        return (
            jnp.stack(
                [
                    (1 - t) ** 3,
                    3 * t**3 - 6 * t**2 + 4,
                    -3 * t**3 + 3 * t**2 + 3 * t + 1,
                    t**3,
                ],
                axis=-1,
            )
            / 6
        )

    rows, columns = shape
    grid = einx.rearrange("(row column) -> row column", field, row=rows)
    coefficients = jax.vmap(prefilter, 1, 1)(jax.vmap(prefilter)(grid))
    # sᵢ* = sᵢ − Δt uᵢ, in grid units and held inside the grid
    centres = jnp.stack(jnp.unravel_index(jnp.arange(field.size), shape), axis=-1)
    departure = centres - step * velocity / spacing
    r = jnp.clip(departure[:, 0], 0, rows - 1)
    q = jnp.clip(departure[:, 1], 0, columns - 1)
    r0, q0 = jnp.floor(r).astype(int), jnp.floor(q).astype(int)
    weights_r, weights_q = basis(r - r0), basis(q - q0)

    def mirror(index, size):
        index = jnp.abs(index)
        return jnp.where(index > size - 1, 2 * (size - 1) - index, index)

    # c⁺ᵢ = Σ_{a,b} β₃ β₃ c_{ab} over the 4 × 4 nodes around sᵢ*
    next_field = jnp.zeros_like(field)
    for a in range(4):
        for b in range(4):
            node = coefficients[mirror(r0 - 1 + a, rows), mirror(q0 - 1 + b, columns)]
            next_field = next_field + weights_r[:, a] * weights_q[:, b] * node
    return next_field
```

```rust
fn semi_lagrangian_advection(
    field: ArrayView1<f64>,
    velocity: ArrayView2<f64>,
    shape: (usize, usize),
    spacing: f64,
    step: f64,
) -> Array1<f64> {
    let (rows, columns) = shape;
    let pole = 3f64.sqrt() - 2.0;
    // the cubic B-spline's coefficients by its recursive filter, mirrored ends
    let prefilter = |line: &mut [f64]| {
        let n = line.len();
        let mut forward = vec![0.0; n];
        // c⁺₀: the causal sum over the line mirrored about both ends
        let mirrored = |k: usize| {
            if k > 0 && k < n - 1 {
                pole.powi((2 * n - 2 - k) as i32)
            } else {
                0.0
            }
        };
        forward[0] = line
            .iter()
            .enumerate()
            .map(|(k, s)| (pole.powi(k as i32) + mirrored(k)) * s)
            .sum::<f64>()
            / (1.0 - pole.powi((2 * n - 2) as i32));
        for k in 1..n {
            forward[k] = line[k] + pole * forward[k - 1];
        }
        line[n - 1] = pole / (pole * pole - 1.0) * (forward[n - 1] + pole * forward[n - 2]);
        for k in (0..n - 1).rev() {
            line[k] = pole * (line[k + 1] - forward[k]);
        }
        line.iter_mut().for_each(|c| *c *= 6.0);
    };
    let mut coefficients = Array2::from_shape_fn(shape, |(i, j)| field[i * columns + j]);
    for mut row in coefficients.rows_mut() {
        prefilter(row.as_slice_mut().unwrap());
    }
    for j in 0..columns {
        let mut column: Vec<f64> = coefficients.column(j).to_vec();
        prefilter(&mut column);
        coefficients.column_mut(j).assign(&Array1::from(column));
    }
    // β₃ at the four nodes around a point, t its offset from the second
    let basis = |t: f64| {
        [
            (1.0 - t).powi(3),
            3.0 * t.powi(3) - 6.0 * t * t + 4.0,
            -3.0 * t.powi(3) + 3.0 * t * t + 3.0 * t + 1.0,
            t.powi(3),
        ]
        .map(|w| w / 6.0)
    };
    let mirror = |index: isize, size: usize| {
        let index = index.unsigned_abs();
        if index > size - 1 {
            2 * (size - 1) - index
        } else {
            index
        }
    };
    Array1::from_shape_fn(field.len(), |i| {
        // sᵢ* = sᵢ − Δt uᵢ, in grid units and held inside the grid
        let r = ((i / columns) as f64 - step * velocity[[i, 0]] / spacing)
            .clamp(0.0, (rows - 1) as f64);
        let q = ((i % columns) as f64 - step * velocity[[i, 1]] / spacing)
            .clamp(0.0, (columns - 1) as f64);
        let (r0, q0) = (r.floor() as isize, q.floor() as isize);
        let (wr, wq) = (basis(r - r0 as f64), basis(q - q0 as f64));
        // c⁺ᵢ = Σ_{a,b} β₃ β₃ c_{ab} over the 4 × 4 nodes around sᵢ*
        let mut value = 0.0;
        for a in 0..4 {
            for b in 0..4 {
                let node = coefficients[[
                    mirror(r0 - 1 + a as isize, rows),
                    mirror(q0 - 1 + b as isize, columns),
                ]];
                value += wr[a] * wq[b] * node;
            }
        }
        value
    })
}
```

## Sources

- Staniforth and Côté (1991), Semi-Lagrangian Integration Schemes for Atmospheric Models—A Review, Monthly Weather Review 119, 2206–2223, [doi:10.1175/1520-0493(1991)119<2206:SLISFA>2.0.CO;2](https://doi.org/10.1175/1520-0493%281991%29119%3C2206%3ASLISFA%3E2.0.CO%3B2)
