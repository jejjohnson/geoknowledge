# convolution

Taught in: operators (chapter 3).

Lives: in memory.

Verb: `observe`, a kind of `transformation`.
Rung: primitive.
Layer: general.

Replace each value by a weighted sum of its neighbourhood, with the same weights everywhere.

## What the name hides

That the weights do not change with place: an instrument whose blur varies across the swath is not a convolution.
What happens at the edges, where the neighbourhood runs out.
And whether the kernel is flipped, which separates it from a correlation.

## In maths

```text
y_i = Σ_j k_j x_{i+c−j}, c = ⌊(w − 1)/2⌋, x zero beyond both ends: the middle N of the full sum, as np.convolve's 'same'
```

## Contract

The contract `smoothing_by_a_kernel`, shared with [`fft_convolution`](fft_convolution.md).

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `field` | ({element}) | `{value}` |
| input | `kernel` | ({tap}) | `1` |
| output | `smoothed` | ({element}) | `{value}` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `same_weights_everywhere` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `2*P*w` | illustrative |
| memory | `2*P` | measured, `numpy` notation, in `geobench/costs/first_batch.json`, timed at P from 4096 to 4e+06 |
| accuracy | `0.0` | derived: no error of method: each output is a sum of w products, exact but for rounding of order w u relative to the sum of the products' magnitudes (Higham (2002), Accuracy and Stability of Numerical Algorithms, 2nd ed.), which the claim leaves out |

## Where it is used

- `blur_a_simulated_scene`, clause `blur_by_point_spread`: admitted. It is in the plan selection chose.
- `footprints_for_a_week_at_a_tower`, clause `compute_tower_footprints`: wrong answer (asked for linear_response_matrix; it gives same_weights_everywhere).
- `footprints_for_a_year_at_four_towers`, clause `compute_tower_footprints`: wrong answer (asked for linear_response_matrix; it gives same_weights_everywhere).
- `how_wide_the_pixels_of_one_sweep_are`, clause `widths_across_the_sweep`: wrong answer (asked for smallest_resolved_scale; it gives same_weights_everywhere).
- `invert_basin_emissions`, clause `build_transport_jacobian`: wrong answer (asked for linear_response_matrix; it gives same_weights_everywhere).
- `model_heights_at_the_tracks`, clause `sample_model_at_tracks`: wrong answer (asked for exact_product; it gives same_weights_everywhere).
- `plume_from_unit_sources`, clause `superpose_unit_plumes`: wrong answer (asked for sum_of_unit_responses; it gives same_weights_everywhere).
- `radiance_at_instrument_resolution`, clause `convolve_with_line_shape`: admitted. A feasible plan uses it, but a faster one was chosen.
- `smooth_an_sst_map`, clause `smooth_sst_map`: admitted. A feasible plan uses it, but a faster one was chosen.

## In GeoStack

**jejjohnson/functax** (Core), read.
- [`gaussian_filter`](https://github.com/jejjohnson/functax/blob/10b76c9164f2381fd867fcf5c58bec3c5ae089b3/src/functax/_src/filter/_separable.py#L237) in `src/functax/_src/filter/_separable.py`

**jejjohnson/integrix** (Core), read.
- [`convolution`](https://github.com/jejjohnson/integrix/blob/8fe9a486f93dd6e439ed2d5d6af72b279b5304bc/src/integrix/_src/operator/_integral.py#L460) in `src/integrix/_src/operator/_integral.py`

## Other notations

```numpy
smoothed = np.convolve(field, kernel, mode='same')
```

```tex
\rOut{y_i} = \sum_{j} \rExt{k_j} \rIn{x_{m}}, \text{ with } m = i + c - j, \ c = \lfloor (w - 1) / 2 \rfloor, \text{ and } x \text{ zero beyond both ends}
```

```scipy
smoothed = ndimage.convolve(field, kernel, mode='constant')
```

```jax
def convolution(
    field: Float[Array, "element"], kernel: Float[Array, "tap"]
) -> Float[Array, "element"]:
    # y_i = Σ_j k_j x_{i+c−j}, zero beyond both ends, the middle N of the full sum
    smoothed = jnp.convolve(field, kernel, mode="same")
    return smoothed
```

```rust
fn convolution(field: ArrayView1<f64>, kernel: ArrayView1<f64>) -> Array1<f64> {
    let (size, taps) = (field.len() as isize, kernel.len() as isize);
    // c = ⌊(w − 1)/2⌋, where the output starts in the full sum
    let start = (taps - 1) / 2;
    Array1::from_shape_fn(field.len(), |i| {
        // y_i = Σ_j k_j x_{i+c−j}, zero beyond both ends
        (0..taps)
            .map(|j| {
                let m = i as isize + start - j;
                if m < 0 || m >= size {
                    0.0
                } else {
                    kernel[j as usize] * field[m as usize]
                }
            })
            .sum()
    })
}
```

## Sources

- Savitzky and Golay (1964), Smoothing and Differentiation of Data by Simplified Least Squares Procedures, Analytical Chemistry 36, 1627–1639, [doi:10.1021/ac60214a047](https://doi.org/10.1021/ac60214a047) (a fixed set of weights slid along the data)
