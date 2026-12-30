# particle_advection

Also called: Lagrangian tracking.

Taught in: numerical methods (chapter 16).

Lives: in memory.

Verb: `forecast`, a kind of `simulation`.
Rung: algorithm.
Layer: general.

Follow parcels through a velocity field by moving each one with the velocity where it is.

## What the name hides

The velocity between grid points and between stored times, which has to be interpolated and decides the paths.
That errors grow along a path and are never corrected.
And what happens to a parcel that reaches land or the edge.

## In maths

```text
x_p^{(t+1)} = x_p^{(t)} + Δt u(x_p^{(t)}), u bilinear on the grid; the path holds T positions from the release
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `position` | (particle, coord) | `m` |
| input | `velocity` | (cell, coord) | `m s-1` |
| output | `path` | (time, particle, coord) | `m` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `path_of_each_parcel` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `40*T*N` | illustrative |
| memory | `T*N` | illustrative |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `advance_a_plume_by_splitting`, clause `advance_plume_an_hour`: wrong answer (asked for state_after_the_steps; it gives path_of_each_parcel).
- `advect_sst_with_long_steps`, clause `advect_sst_ten_days`: wrong answer (asked for state_after_the_steps; it gives path_of_each_parcel).
- `forecast_an_ensemble_with_a_neural_operator`, clause `advance_qg_ensemble_a_day`: wrong answer (asked for state_after_the_steps; it gives path_of_each_parcel).
- `forecast_climate_indices_together`, clause `forecast_climate_indices`: wrong answer (asked for state_at_lead; it gives path_of_each_parcel).
- `forecast_gulf_stream_temperature`, clause `forecast_sst_ten_days`: wrong answer (asked for state_at_lead; it gives path_of_each_parcel).
- `forecast_sea_level_anomaly`, clause `forecast_sla_ten_days`: wrong answer (asked for state_at_lead; it gives path_of_each_parcel).
- `how_deep_did_the_ground_thaw_this_summer`, clause `the_front_through_the_season`: wrong answer (asked for state_at_lead; it gives path_of_each_parcel).
- `how_deep_must_the_piles_go`, clause `how_close_each_depth_comes_to_thawing`: wrong answer (asked for state_at_lead; it gives path_of_each_parcel).
- `how_far_will_the_water_table_fall_if_we_pump_this_much`, clause `where_the_table_would_stand_while_pumping`: wrong answer (asked for height_of_the_table_at_a_distance; it gives path_of_each_parcel).
- `how_many_ill_next_week`, clause `forecast_the_ill_next_week`: wrong answer (asked for state_at_lead; it gives path_of_each_parcel).
- `how_much_is_in_the_blood_at_six_hours`, clause `level_over_the_day`: wrong answer (asked for state_at_lead; it gives path_of_each_parcel).
- `how_much_more_carbon_before_one_and_a_half_degrees`, clause `the_warming_along_the_path`: wrong answer (asked for state_at_lead; it gives path_of_each_parcel).
- `how_much_warming_is_still_in_the_pipeline`, clause `the_warming_along_the_path`: wrong answer (asked for state_at_lead; it gives path_of_each_parcel).
- `how_they_will_do_on_race_day`, clause `power_on_race_day`: wrong answer (asked for sum_of_unit_responses; it gives path_of_each_parcel).
- `mix_a_column_for_a_month`, clause `mix_column_a_month`: wrong answer (asked for state_after_the_steps; it gives path_of_each_parcel).
- `red_noise_records_at_a_buoy`, clause `draw_red_noise_records`: wrong answer (asked for one_draw_of_the_path; it gives path_of_each_parcel).
- `step_qg_model_ten_days`, clause `step_qg_ten_days`: wrong answer (asked for state_after_the_steps; it gives path_of_each_parcel).
- `temperature_carried_for_three_days`, clause `carry_sst_three_days`: wrong answer (asked for state_after_the_steps; it gives path_of_each_parcel).
- `truth_run_of_a_chaotic_model`, clause `step_convection_model`: wrong answer (asked for state_after_the_steps; it gives path_of_each_parcel).
- `virtual_drifters_in_the_gulf_stream`, clause `track_virtual_drifters`: admitted. It is in the plan selection chose.
- `what_is_the_temperature_at_the_centre`, clause `centre_over_the_cook`: wrong answer (asked for state_at_lead; it gives path_of_each_parcel).
- `what_will_unemployment_be_in_six_months`, clause `the_panel_six_months_out`: wrong answer (asked for state_at_lead; it gives path_of_each_parcel).
- `when_will_it_be_done`, clause `centre_over_the_cook`: wrong answer (asked for state_at_lead; it gives path_of_each_parcel).
- `when_will_it_be_ready_to_erupt_again`, clause `refill_from_here`: wrong answer (asked for state_at_lead; it gives path_of_each_parcel).
- `when_will_the_thaw_reach_the_water_main`, clause `the_front_through_the_season`: wrong answer (asked for state_at_lead; it gives path_of_each_parcel).
- `when_will_the_village_wells_feel_the_pump`, clause `when_the_funnel_gets_there`: wrong answer (asked for fall_of_the_table_as_the_funnel_spreads; it gives path_of_each_parcel).

## In GeoStack

**jejjohnson/plumax** (GeoModels), read.
- [`simulate_lagrangian`](https://github.com/jejjohnson/plumax/blob/f7fdc8cefdc8d6a7903275a0136e3199d4e47e35/src/plumax/lagrangian/_src/concentration.py#L39) in `src/plumax/lagrangian/_src/concentration.py`

How the code differs from this entry:
It returns the concentration field the particles make, not their paths.

**jejjohnson/tracerax** (GeoNumerics), read.
- [`ParticleStep`](https://github.com/jejjohnson/tracerax/blob/102c6ded6f72d2dcd3cab9b6313ace710c1743dd/src/tracerax/_src/particles/step.py#L16) in `src/tracerax/_src/particles/step.py`

## Other notations

```tex
\rEst{\vect{u}(\vect{s})} = \text{the bilinear interpolant of } \rExt{\mat{U}} \text{, its nodes } \rPar{h} \text{ apart, at } \vect{s}
\rOut{\vect{x}_p^{(t+1)}} = \rOut{\vect{x}_p^{(t)}} + \rPar{\Delta t} \rEst{\vect{u}(\vect{s})} \vert_{\vect{s} = \rOut{\vect{x}_p^{(t)}}}, \text{ from } \rOut{\vect{x}_p^{(0)}} = \rIn{\vect{x}_p}, \text{ for } t < \rPar{T} - 1
```

```jax
def particle_advection(
    position: Float[Array, "particle coord"],
    velocity: Float[Array, "cell coord"],
    *,
    shape: tuple[int, int],
    spacing: float,
    step: float,
    steps: int,
) -> Float[Array, "time particle coord"]:
    # the velocity as two grids, rows then columns, its components (y, x)
    grids = einx.rearrange(
        "(row column) coord -> coord row column", velocity, row=shape[0]
    )

    def velocity_at(points):
        # u(s): bilinear between the four nearest nodes, held at the edge beyond the grid
        index = einx.rearrange("particle coord -> coord particle", points / spacing)

        def component(grid):
            return jax.scipy.ndimage.map_coordinates(
                grid, list(index), order=1, mode="nearest"
            )

        return einx.rearrange(
            "coord particle -> particle coord", jax.vmap(component)(grids)
        )

    def advance(points, _):
        # x_p^{(t+1)} = x_p^{(t)} + Δt u(x_p^{(t)})
        return points + step * velocity_at(points), points

    _, path = jax.lax.scan(advance, position, None, length=steps)
    return path
```

```rust
fn particle_advection(
    position: ArrayView2<f64>,
    velocity: ArrayView2<f64>,
    shape: (usize, usize),
    spacing: f64,
    step: f64,
    steps: usize,
) -> Array3<f64> {
    let (rows, columns) = shape;
    // u(s): bilinear between the four nearest nodes, held at the edge beyond the grid
    let velocity_at = |y: f64, x: f64, coord: usize| {
        let r = (y / spacing).clamp(0.0, (rows - 1) as f64);
        let c = (x / spacing).clamp(0.0, (columns - 1) as f64);
        let (r0, c0) = (
            (r.floor() as usize).min(rows - 2),
            (c.floor() as usize).min(columns - 2),
        );
        let (fr, fc) = (r - r0 as f64, c - c0 as f64);
        let node = |i: usize, j: usize| velocity[[i * columns + j, coord]];
        (1.0 - fr) * ((1.0 - fc) * node(r0, c0) + fc * node(r0, c0 + 1))
            + fr * ((1.0 - fc) * node(r0 + 1, c0) + fc * node(r0 + 1, c0 + 1))
    };
    let mut path = Array3::<f64>::zeros((steps, position.nrows(), 2));
    let mut points = position.to_owned();
    for t in 0..steps {
        path.index_axis_mut(Axis(0), t).assign(&points);
        // x_p^{(t+1)} = x_p^{(t)} + Δt u(x_p^{(t)})
        let moved = Array2::from_shape_fn(points.dim(), |(p, coord)| {
            points[[p, coord]] + step * velocity_at(points[[p, 0]], points[[p, 1]], coord)
        });
        points = moved;
    }
    path
}
```

## Sources

- van Sebille et al. (2018), Lagrangian ocean analysis: Fundamentals and practices, Ocean Modelling 121, 49–75, [doi:10.1016/j.ocemod.2017.11.008](https://doi.org/10.1016/j.ocemod.2017.11.008)
