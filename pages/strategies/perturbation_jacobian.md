# perturbation_jacobian

Also called: Jacobian by finite perturbation, emission sensitivity matrix.

Verb: `observe`, a kind of `transformation`.
Rung: algorithm.
Layer: general.

Build the matrix of how each observation responds to each unknown by running the forward model once with each unknown raised by a unit, and once without.

## What the name hides

One forward run per unknown, which sets the cost and so the number of unknowns.
That the response is linear, so one perturbation per unknown is the whole Jacobian; for methane over weeks it is.
The forward model's own transport error, which stays in every column.

## In maths

```text
K_ij ≈ (F(x + δ e_j)_i − F(x)_i) / δ, F the forward model at the receptors R: one forward run per unknown, and one at x
```

## Contract

The contract `jacobian_at_observation_locations`, shared with [`backward_footprint`](backward_footprint.md), [`footprint_emulator`](footprint_emulator.md).

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `locations` | (obs, coord) | `{length}` |
| output | `jacobian` | (obs, {unknown}) | `{signal} / ({rate})` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `linear_response_matrix` | `forward_model_available` = True |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `E*R` | derived: one forward run of R operations for each of the E perturbed state elements; the run at the prior is left out |
| memory | `M*E` | derived: the M by E Jacobian |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `blur_a_simulated_scene`, clause `blur_by_point_spread`: wrong answer (asked for same_weights_everywhere; it gives linear_response_matrix).
- `footprints_for_a_week_at_a_tower`, clause `compute_tower_footprints`: infeasible (declared time 100000 s is over the budget on its own).
- `footprints_for_a_year_at_four_towers`, clause `compute_tower_footprints`: infeasible (declared time 100000 s is over the budget on its own).
- `how_wide_the_pixels_of_one_sweep_are`, clause `widths_across_the_sweep`: wrong answer (asked for smallest_resolved_scale; it gives linear_response_matrix).
- `invert_basin_emissions`, clause `build_transport_jacobian`: admitted. It is in the plan selection chose.
- `model_heights_at_the_tracks`, clause `sample_model_at_tracks`: wrong answer (asked for exact_product; it gives linear_response_matrix).
- `plume_from_unit_sources`, clause `superpose_unit_plumes`: wrong answer (asked for sum_of_unit_responses; it gives linear_response_matrix).
- `radiance_at_instrument_resolution`, clause `convolve_with_line_shape`: wrong answer (asked for same_weights_everywhere; it gives linear_response_matrix).
- `smooth_an_sst_map`, clause `smooth_sst_map`: wrong answer (asked for same_weights_everywhere; it gives linear_response_matrix).

## In GeoStack

Searched for and not found.
Searched: plumax and radtrax, for "jacobian". plumax's coupled fit takes the Jacobian of its stacked prediction by forward-mode differentiation (a private helper of fit_diagnostics), and radtrax's instruments have Jacobian methods; no transport model is run once per unknown.

## Other notations

```tex
\rOut{\mat{K}}_{ij} \approx \frac{\rExt{F}(\rPar{\vect{x}} + \rPar{\delta} \vect{e}_j; \rIn{\mat{R}})_i - \rExt{F}(\rPar{\vect{x}}; \rIn{\mat{R}})_i}{\rPar{\delta}}
```

```numpy
jacobian = np.stack([(forward(prior + delta * unit[j]) - forward(prior)) / delta for j in range(n_state)], axis=1)
```

```jax
def perturbation_jacobian(
    locations: Float[Array, "obs coord"],
    *,
    forward: Callable,
    state: Float[Array, "unknown"],
    delta: float,
) -> Float[Array, "obs unknown"]:
    # F(x) at the receptors, once
    base = forward(state, locations)

    def column(unit):
        # K_{·j} ≈ (F(x + δ e_j) − F(x)) / δ
        return (forward(state + delta * unit, locations) - base) / delta

    identity = jnp.eye(state.size, dtype=state.dtype)
    columns = jax.vmap(column)(identity)
    jacobian = einx.rearrange("unknown obs -> obs unknown", columns)
    return jacobian
```

```rust
fn perturbation_jacobian(
    locations: ArrayView2<f64>,
    forward: impl Fn(ArrayView1<f64>, ArrayView2<f64>) -> Array1<f64>,
    state: ArrayView1<f64>,
    delta: f64,
) -> Array2<f64> {
    // F(x) at the receptors, once
    let base = forward(state, locations);
    let mut jacobian = Array2::<f64>::zeros((base.len(), state.len()));
    for j in 0..state.len() {
        // K_{·j} ≈ (F(x + δ e_j) − F(x)) / δ
        let mut moved = state.to_owned();
        moved[j] += delta;
        jacobian
            .column_mut(j)
            .assign(&((forward(moved.view(), locations) - &base) / delta));
    }
    jacobian
}
```

## Principles it rests on

- `linearisation`: A linear model of a nonlinear measurement holds only while the signal is small.

## Sources

- Varon et al. (2022), Geosci. Model Dev. 15, 5787–5805, [doi:10.5194/gmd-15-5787-2022](https://doi.org/10.5194/gmd-15-5787-2022)
