# fft_convolution

Also called: convolution theorem, fast convolution.

Taught in: operators (chapter 3), operators (chapter 4).

Lives: in memory.

Verb: `observe`, a kind of `transformation`.
Rung: algorithm.
Layer: general.

Convolve by going to Fourier space: transform the field and the kernel, multiply them wave by wave, and transform back.

## What the name hides

That the transform treats the record as periodic, so without padding the two ends wrap onto each other.
That its cost does not depend on the width of the kernel: it wins for wide kernels and loses for a few taps.
And that the samples are evenly spaced.

## Steps

The name stands for these steps, joined by `then`.

|  | Step | Verb | What it does |
| --- | --- | --- | --- |
| 1 | [`fast_fourier_transform`](fast_fourier_transform.md) | `decompose` | Write evenly spaced samples as a sum of waves, and get the amplitude and phase of each. |

## In maths

```text
k ⋆ x = 𝔉⁻¹(𝔉k · 𝔉x), both padded to N + w − 1 so nothing wraps round; the middle N, from c = ⌊(w − 1)/2⌋, as the direct sum's 'same'
```

## Contract

The contract `smoothing_by_a_kernel`, shared with [`convolution`](convolution.md).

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
| time | `1.39*(P*log2(P))` | measured, `numpy` notation, in `geobench/costs/first_batch.json`, timed at P from 4096 to 4e+06 |
| memory | `3.03*P` | measured, `numpy` notation, in `geobench/costs/first_batch.json`, timed at P from 4096 to 4e+06 |
| accuracy | `0.0` | derived: no error of method: padded so nothing wraps, the transforms give the direct convolution exactly in exact arithmetic; rounding grows like u log₂ P relative to the result's norm (Higham (2002), Accuracy and Stability of Numerical Algorithms, 2nd ed.), which the claim leaves out |

## Where it is used

- `blur_a_simulated_scene`, clause `blur_by_point_spread`: admitted. A feasible plan uses it, but a faster one was chosen.
- `footprints_for_a_week_at_a_tower`, clause `compute_tower_footprints`: wrong answer (asked for linear_response_matrix; it gives same_weights_everywhere).
- `footprints_for_a_year_at_four_towers`, clause `compute_tower_footprints`: wrong answer (asked for linear_response_matrix; it gives same_weights_everywhere).
- `how_wide_the_pixels_of_one_sweep_are`, clause `widths_across_the_sweep`: wrong answer (asked for smallest_resolved_scale; it gives same_weights_everywhere).
- `invert_basin_emissions`, clause `build_transport_jacobian`: wrong answer (asked for linear_response_matrix; it gives same_weights_everywhere).
- `model_heights_at_the_tracks`, clause `sample_model_at_tracks`: wrong answer (asked for exact_product; it gives same_weights_everywhere).
- `plume_from_unit_sources`, clause `superpose_unit_plumes`: wrong answer (asked for sum_of_unit_responses; it gives same_weights_everywhere).
- `radiance_at_instrument_resolution`, clause `convolve_with_line_shape`: admitted. It is in the plan selection chose.
- `smooth_an_sst_map`, clause `smooth_sst_map`: admitted. It is in the plan selection chose.

## In GeoStack

**jejjohnson/functax** (GeoNumerics), read.
- [`fft_filter`](https://github.com/jejjohnson/functax/blob/10b76c9164f2381fd867fcf5c58bec3c5ae089b3/src/functax/_src/filter/_fft.py#L71) in `src/functax/_src/filter/_fft.py`

How the code differs from this entry:
A correlation, with the kernel not flipped (a convolution flips it first), padded so the circular product never wraps; its docstring says it pays only once the kernel is wide, which is what selection finds here.

**jejjohnson/integrix** (GeoNumerics), read.
- [`convolution`](https://github.com/jejjohnson/integrix/blob/8fe9a486f93dd6e439ed2d5d6af72b279b5304bc/src/integrix/_src/operator/_integral.py#L460) in `src/integrix/_src/operator/_integral.py`

How the code differs from this entry:
An integral operator built from a kernel function on a grid; it goes through the FFT only when the kernel is translation-invariant, and takes the taps from the kernel, not from a list.

## Other notations

```numpy
length = scipy.fft.next_fast_len(field.size + kernel.size - 1, real=True)
full = np.fft.irfft(np.fft.rfft(field, length) * np.fft.rfft(kernel, length), length)
smoothed = full[(kernel.size - 1) // 2:][:field.size]
```

```tex
\rEst{\vect{f}} = \mathfrak{F}^{-1}(\mathfrak{F} \rExt{\vect{k}} \cdot \mathfrak{F} \rIn{\vect{x}}), \text{ both padded to } N + w - 1
\rOut{y_i} = \rEst{f_m}, \text{ with } m = i + c, \ c = \lfloor (w - 1) / 2 \rfloor
```

```scipy
smoothed = signal.fftconvolve(field, kernel, mode='same')
```

```jax
def fft_convolution(
    field: Float[Array, "element"], kernel: Float[Array, "tap"]
) -> Float[Array, "element"]:
    # padded to N + w − 1 so nothing wraps round
    length = field.size + kernel.size - 1
    # f = 𝔉⁻¹(𝔉k · 𝔉x)
    spectrum = jnp.fft.rfft(field, length) * jnp.fft.rfft(kernel, length)
    full = jnp.fft.irfft(spectrum, length)
    # y_i = f_{i+c}, the middle N
    start = (kernel.size - 1) // 2
    smoothed = full[start : start + field.size]
    return smoothed
```

```rust
fn fft_convolution(field: ArrayView1<f64>, kernel: ArrayView1<f64>) -> Array1<f64> {
    // padded to N + w − 1 so nothing wraps round
    let length = field.len() + kernel.len() - 1;
    let mut planner = FftPlanner::<f64>::new();
    let (forward, inverse) = (
        planner.plan_fft_forward(length),
        planner.plan_fft_inverse(length),
    );
    let padded = |values: ArrayView1<f64>| {
        let mut buffer = vec![Complex::new(0.0, 0.0); length];
        for (slot, value) in buffer.iter_mut().zip(values.iter()) {
            *slot = Complex::new(*value, 0.0);
        }
        forward.process(&mut buffer);
        buffer
    };
    // f = 𝔉⁻¹(𝔉k · 𝔉x)
    let mut full: Vec<Complex<f64>> = padded(field)
        .iter()
        .zip(padded(kernel))
        .map(|(a, b)| a * b)
        .collect();
    inverse.process(&mut full);
    // y_i = f_{i+c}, the middle N, with the inverse transform's 1/(N + w − 1)
    let start = (kernel.len() - 1) / 2;
    Array1::from_shape_fn(field.len(), |i| full[start + i].re / length as f64)
}
```

## Principles it rests on

- `sampling_adequacy`: A result computed from the sampled part of a field says nothing about the part that was not sampled.

## Sources

- Cooley and Tukey (1965), Math. Comp. 19(90), 297–301, [doi:10.1090/s0025-5718-1965-0178586-1](https://doi.org/10.1090/s0025-5718-1965-0178586-1)
