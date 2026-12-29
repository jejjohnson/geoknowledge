# green_function_superposition

Taught in: operators (chapter 7).

Lives: in memory.

Verb: `observe`, a kind of `transformation`.
Rung: algorithm.
Layer: general.

Get the response to many sources by adding up the response to each, when the response to one unit source is known.

## What the name hides

That the system is linear in the sources, and the unit response the same wherever the source sits only if the medium is uniform.
The matrix of responses is dense: every source reaches every receptor.

## In maths

```text
y(x_i) = Σ_j G(x_i, s_j) q_j
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `sources` | ({source}) | `{rate}` |
| output | `response` | (obs) | `{signal}` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `sum_of_unit_responses` | `linear_regime` = True |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `N*M` | illustrative |
| memory | `N*M` | illustrative |
| accuracy | `0.0` | illustrative |

## Where it is used

- `blur_a_simulated_scene`, clause `blur_by_point_spread`: wrong answer (asked for same_weights_everywhere; it gives sum_of_unit_responses).
- `footprints_for_a_week_at_a_tower`, clause `compute_tower_footprints`: wrong answer (asked for linear_response_matrix; it gives sum_of_unit_responses).
- `footprints_for_a_year_at_four_towers`, clause `compute_tower_footprints`: wrong answer (asked for linear_response_matrix; it gives sum_of_unit_responses).
- `how_wide_the_pixels_of_one_sweep_are`, clause `widths_across_the_sweep`: wrong answer (asked for smallest_resolved_scale; it gives sum_of_unit_responses).
- `invert_basin_emissions`, clause `build_transport_jacobian`: wrong answer (asked for linear_response_matrix; it gives sum_of_unit_responses).
- `model_heights_at_the_tracks`, clause `sample_model_at_tracks`: wrong answer (asked for exact_product; it gives sum_of_unit_responses).
- `plume_from_unit_sources`, clause `superpose_unit_plumes`: admitted. It is in the plan selection chose.
- `radiance_at_instrument_resolution`, clause `convolve_with_line_shape`: wrong answer (asked for same_weights_everywhere; it gives sum_of_unit_responses).
- `smooth_an_sst_map`, clause `smooth_sst_map`: wrong answer (asked for same_weights_everywhere; it gives sum_of_unit_responses).

## In GeoStack

**jejjohnson/integrix** (Core), read.
- [`green_operator`](https://github.com/jejjohnson/integrix/blob/8fe9a486f93dd6e439ed2d5d6af72b279b5304bc/src/integrix/_src/green/_kernels.py#L424) in `src/integrix/_src/green/_kernels.py`

How the code differs from this entry:
Run in the operators course, chapter 0, at integrix 0.0.17 and plumax 0.7.1, earlier revisions than this one.

**jejjohnson/plumax** (GeoModels), read.
- [`ColumnPlumeKernel`](https://github.com/jejjohnson/plumax/blob/f7fdc8cefdc8d6a7903275a0136e3199d4e47e35/src/plumax/gauss_plume/_src/column.py#L502) in `src/plumax/gauss_plume/_src/column.py`

How the code differs from this entry:
Run in the operators course, chapter 0, at integrix 0.0.17 and plumax 0.7.1, earlier revisions than this one.

## Other notations

```tex
\rOut{y_i} = \sum_j \rExt{G}(\rPar{\vect{x}_i}, \rPar{\vect{s}_j}) \rIn{q_j}
```

```integrix
response = green_operator(kernel, rule, receptors)(rates)
```

```jax
def green_function_superposition(
    sources: Float[Array, "source"],
    *,
    green: Callable,
    receptors: Float[Array, "obs coord"],
    source_locations: Float[Array, "source coord"],
) -> Float[Array, "obs"]:
    def row(receptor):
        # G(x_i, s_j) for every source j
        return jax.vmap(lambda source: green(receptor, source))(source_locations)

    kernel = jax.vmap(row)(receptors)
    # y(x_i) = Σ_j G(x_i, s_j) q_j
    response = einx.dot("obs source, source -> obs", kernel, sources)
    return response
```

```rust
fn green_function_superposition(
    sources: ArrayView1<f64>,
    green: impl Fn(ArrayView1<f64>, ArrayView1<f64>) -> f64,
    receptors: ArrayView2<f64>,
    source_locations: ArrayView2<f64>,
) -> Array1<f64> {
    Array1::from_shape_fn(receptors.nrows(), |i| {
        // y(x_i) = Σ_j G(x_i, s_j) q_j
        source_locations
            .rows()
            .into_iter()
            .zip(sources.iter())
            .map(|(location, rate)| green(receptors.row(i), location) * rate)
            .sum()
    })
}
```

## Principles it rests on

- `linearisation`: A linear model of a nonlinear measurement holds only while the signal is small.

## Sources

- Stockie (2011), The Mathematics of Atmospheric Dispersion Modeling, SIAM Review 53, 349–372, [doi:10.1137/10080991X](https://doi.org/10.1137/10080991X)
- Enting (2002), Inverse Problems in Atmospheric Constituent Transport, Cambridge University Press, [doi:10.1017/CBO9780511535741](https://doi.org/10.1017/CBO9780511535741)
