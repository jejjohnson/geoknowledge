# fast_fourier_transform

Also called: FFT.

Taught in: numerical methods (chapter 5), maths (chapter 5), operators (chapter 4).

Lives: in memory.

Verb: `decompose`, a kind of `transformation`.
Rung: algorithm.
Layer: general.

Write evenly spaced samples as a sum of waves, and get the amplitude and phase of each.

## What the name hides

That it treats the record as one period of something that repeats: a mismatch between the two ends leaks into every frequency.
That samples are evenly spaced and none is missing.
And the scaling and ordering of the output, which differ between libraries.

## In maths

```text
X_k = Σ_{n=0}^{N−1} x_n e^(−2πi k n / N), k = 0, …, ⌊N/2⌋, in O(N log N)
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `samples` | (time) | `{value}` |
| output | `coefficients` | ({frequency}) | `{value}` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `exact_change_of_basis` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `20*T` | illustrative |
| memory | `2*T` | illustrative |
| accuracy | `0.0` | illustrative |

## Where it is used

A step of [`fft_convolution`](fft_convolution.md).

- `features_of_a_repeated_track`, clause `write_track_covariance_as_features`: wrong answer (asked for covariance_as_a_product_of_features; it gives exact_change_of_basis).
- `how_ill_conditioned_is_the_background`, clause `spectrum_of_background_covariance`: wrong answer (asked for condition_number; it gives exact_change_of_basis).
- `how_ill_posed_are_the_unit_plumes`, clause `spectrum_of_unit_plumes`: wrong answer (asked for condition_number; it gives exact_change_of_basis).
- `oscillating_sst_modes`, clause `find_oscillating_sst_modes`: wrong answer (asked for modes_with_one_frequency_each; it gives exact_change_of_basis).
- `patterns_of_european_summers`, clause `find_summer_patterns`: wrong answer (asked for most_variance_in_fewest_patterns; it gives exact_change_of_basis).
- `patterns_of_simulated_plumes`, clause `find_plume_patterns`: wrong answer (asked for most_variance_in_fewest_patterns; it gives exact_change_of_basis).

## In GeoStack

**jejjohnson/functax** (Core), read.
- [`fft_filter`](https://github.com/jejjohnson/functax/blob/10b76c9164f2381fd867fcf5c58bec3c5ae089b3/src/functax/_src/filter/_fft.py#L71) in `src/functax/_src/filter/_fft.py`

How the code differs from this entry:
Not the transform itself: it filters through the FFT.

**jejjohnson/geotoolz** (GeoStack), read.
- [`power_spectrum`](https://github.com/jejjohnson/geotoolz/blob/d66f30608ea1e6c9394b67b78811dbf30a3e9fae/packages/xrtoolz-ops/src/xrops/transforms/_src/fourier.py#L144) in `packages/xrtoolz-ops/src/xrops/transforms/_src/fourier.py`

How the code differs from this entry:
Not the transform itself: it estimates a spectrum through the FFT.

## Other notations

```tex
\rOut{X_k} = \sum_{n=0}^{N_{\mathcal{T}_x}-1} \rIn{x_n} e^{-2 \pi i k n / N_{\mathcal{T}_x}}, \text{ for } k = 0, \ldots, \lfloor N_{\mathcal{T}_x} / 2 \rfloor
```

```numpy
coefficients = np.fft.rfft(samples)
frequency = np.fft.rfftfreq(samples.size, d=step)
```

```jax
def fast_fourier_transform(
    samples: Float[Array, "time"],
) -> Complex[Array, "frequency"]:
    # X_k = Σₙ xₙ e^(−2πi k n / N) for k = 0, …, ⌊N/2⌋, the rest their conjugates
    coefficients = jnp.fft.rfft(samples)
    return coefficients
```

```rust
fn fast_fourier_transform(samples: ArrayView1<f64>) -> Array1<Complex<f64>> {
    let count = samples.len();
    let mut buffer: Vec<Complex<f64>> = samples.iter().map(|&x| Complex::new(x, 0.0)).collect();
    // X_k = Σₙ xₙ e^(−2πi k n / N), in O(N log N)
    FftPlanner::new()
        .plan_fft_forward(count)
        .process(&mut buffer);
    // k = 0, …, ⌊N/2⌋: the rest are their conjugates
    Array1::from(buffer[..count / 2 + 1].to_vec())
}
```

## Principles it rests on

- `sampling_adequacy`: A result computed from the sampled part of a field says nothing about the part that was not sampled.

## Sources

- Cooley and Tukey (1965), An algorithm for the machine calculation of complex Fourier series, Mathematics of Computation 19, 297–301, [doi:10.1090/S0025-5718-1965-0178586-1](https://doi.org/10.1090/S0025-5718-1965-0178586-1)
