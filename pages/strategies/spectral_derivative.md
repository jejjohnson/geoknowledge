# spectral_derivative

Taught in: numerical methods (chapter 14).

Lives: in memory.

Verb: `differentiate`, a kind of `transformation`.
Rung: algorithm.
Layer: general.

Differentiate a periodic field by multiplying each of its waves by its wavenumber.

## What the name hides

That the field is periodic and smooth; a jump, or a domain that does not wrap, rings across the whole grid.
For such fields the error falls faster than any power of the spacing, which no stencil does.

## In maths

```text
g = 𝔉⁻¹[i k_m 𝔉[f]], k_m = 2π m / (N h), the field taken as periodic; the Nyquist mode, which has no sign, set to zero
```

## Contract

The contract `derivative_of_a_field`, shared with [`finite_difference_derivative`](finite_difference_derivative.md).

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `field` | (cell) | `{value}` |
| output | `derivative` | (cell) | `{value} / {length}` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `exact_for_resolved_waves` | none |
| `point_value` | `derivative` | `periodic_domain` = True |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `40*P` | illustrative |
| memory | `4.5*P` | measured, `numpy` notation, in `geobench/costs/first_batch.json`, timed at P from 16384 to 262144 |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `conservative_plume_tendency`, clause `conservative_advection_tendency`: wrong answer (asked for conserves_the_total; it gives exact_for_resolved_waves, derivative).
- `derive_geostrophic_currents`, clause `derive_currents_from_sla`: wrong answer (asked for calibrated_interval; it gives exact_for_resolved_waves, derivative).
- `stratification_under_a_float`, clause `stratification_of_a_column`: wrong answer (asked for stratification; it gives exact_for_resolved_waves, derivative).
- `stretching_across_the_gulf_stream`, clause `stretching_of_surface_currents`: wrong answer (asked for stretching; it gives exact_for_resolved_waves, derivative).
- `tracer_gradient_spectrally`, clause `tracer_gradient_on_periodic_channel`: admitted. It is in the plan selection chose.
- `tune_an_analysis_by_its_hypergradient`, clause `hypergradient_of_the_analysis`: wrong answer (asked for gradient_through_a_minimiser; it gives exact_for_resolved_waves, derivative).

## In GeoStack

**jejjohnson/spectraldiffx** (GeoNumerics), read.
- [`SpectralDerivative1D`](https://github.com/jejjohnson/spectraldiffx/blob/ffb48487b1b2409da3f0427bd4593901f3030da8/spectraldiffx/_src/fourier/operators.py#L39) in `spectraldiffx/_src/fourier/operators.py`

## Other notations

```tex
\rCon{k_m} = \frac{2 \pi m}{N_{\Omega_x} \rPar{h}}, \text{ for } m = 0, \ldots, \lfloor N_{\Omega_x} / 2 \rfloor, \text{ and } 0 \text{ at the Nyquist mode}
\rOut{\vect{g}} = \mathfrak{F}^{-1} \left[ i \rCon{k_m} \mathfrak{F}[\rIn{\vect{f}}]_m \right]
```

```numpy
derivative = np.fft.irfft(1j * wavenumber * np.fft.rfft(field), n=field.size)
```

```jax
def spectral_derivative(
    field: Float[Array, "cell"], *, spacing: float
) -> Float[Array, "cell"]:
    count = field.size
    # k_m = 2π m / (N h), the field taken as periodic
    wavenumber = 2 * jnp.pi * jnp.fft.rfftfreq(count, d=spacing)
    # the Nyquist mode of an even count has no sign: its derivative is set to zero
    if count % 2 == 0:
        wavenumber = wavenumber.at[-1].set(0.0)
    # g = 𝔉⁻¹[i k 𝔉[f]]
    derivative = jnp.fft.irfft(1j * wavenumber * jnp.fft.rfft(field), n=count)
    return derivative
```

```rust
fn spectral_derivative(field: ArrayView1<f64>, spacing: f64) -> Array1<f64> {
    let count = field.len();
    let mut planner = FftPlanner::new();
    let mut buffer: Vec<Complex<f64>> = field.iter().map(|&f| Complex::new(f, 0.0)).collect();
    planner.plan_fft_forward(count).process(&mut buffer);
    for (m, value) in buffer.iter_mut().enumerate() {
        // k_m = 2π m / (N h) on the full spectrum, the negative modes above N/2
        let mode = if m <= count / 2 {
            m as f64
        } else {
            m as f64 - count as f64
        };
        let nyquist = count % 2 == 0 && m == count / 2;
        let wavenumber = if nyquist {
            0.0
        } else {
            2.0 * std::f64::consts::PI * mode / (count as f64 * spacing)
        };
        // i k_m 𝔉[f]_m
        *value = Complex::new(0.0, wavenumber) * *value;
    }
    // g = 𝔉⁻¹[…], rustfft leaving the 1/N to the caller
    planner.plan_fft_inverse(count).process(&mut buffer);
    Array1::from_shape_fn(count, |i| buffer[i].re / count as f64)
}
```

## Sources

- Trefethen (2000), Spectral Methods in MATLAB, SIAM, [doi:10.1137/1.9780898719598](https://doi.org/10.1137/1.9780898719598)
