# wavelet_power

Also called: continuous wavelet transform, Morlet wavelet, time-frequency power.

Taught in: maths (chapter 9).

A seed: a course teaches it, and no sentence uses it yet.

Lives: in memory.

Verb: `decompose`, a kind of `transformation`.
Rung: algorithm.
Layer: general.

How strong each rhythm in a record is at each moment: the record compared with a short wave packet of every length slid along it, so a rhythm that comes and goes shows when, which one spectrum of the whole record cannot.

## What the name hides

That a moment and a rhythm cannot both be sharp: the packet spans a few cycles, so a slow rhythm is smeared over years and a fast one over neighbouring rhythms.
That the record is taken to repeat end to end, so power within about one and a half packets of either end is made up and has to be shaded out.
That noise with a memory makes strong patches too, and a patch means something only against that.
The mean is taken out here, a trend is not.
A packet of scale s matches a period of about 1.03 s.

## In maths

```text
W(s, t) = 𝔉⁻¹[ 𝔉[x − x̄](ω) √(2π s / δt) π^(−1/4) H(ω) exp(−½ (s ω − ω₀)²) ] and the power is |W|²
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `value` | (time) | `{value}` |
| input | `scale` | ({scale}) | `s` |
| input | `time_step` | scalar | `s` |
| output | `power` | ({scale}, time) | `{value}2` |

Settings: `packet_cycles` = `6.0`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `strength_of_each_rhythm_at_each_time` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `5*J*N*log2(N)` | derived: one transform back for each of the J scales |
| memory | `J*N` | derived: the power at each scale and moment |
| accuracy | `data_dependent` | data dependent |

## In GeoStack

**jejjohnson/diagnostix** (GeoNumerics), read.
- [`wavelet_transform`](https://github.com/jejjohnson/diagnostix/blob/cf1eeeb60994fcd362ad3d53e4cc04866000595b/src/diagnostix/_src/spectra/wavelet.py#L114) in `src/diagnostix/_src/spectra/wavelet.py`

How the code differs from this entry:
The same transform and scaling, with the power as an attribute of what it returns.
It pads the series with zeros so its two ends do not touch, where this entry wraps them, and it offers two other packets and a test against noise.

## Other notations

```tex
\rEst{\hat{\psi}_{jk}} = \sqrt{\frac{2 \pi \rIn{s_j}}{\rIn{\delta t}}} \pi^{-1/4} e^{-(\rIn{s_j} \rEst{\omega_k} - \rPar{\omega_0})^2 / 2} \text{ for } \rEst{\omega_k} > 0, \text{ else } 0
\rOut{P_{jn}} = \left| \frac{1}{N} \sum_k \rEst{\hat{\psi}_{jk}} e^{i \rEst{\omega_k} n \rIn{\delta t}} \sum_m (\rIn{x_m} - \bar{x}) e^{-2 \pi i k m / N} \right|^2
```

```numpy
# ω_k, the angular frequency of each term
frequency = 2.0 * np.pi * np.fft.fftfreq(value.shape[0], time_step)
spectrum = np.fft.fft(value - value.mean())
# ψ̂ = √(2π s / δt) π^(−1/4) exp(−½ (s ω − ω₀)²) above zero, and nothing below
bell = np.exp(-0.5 * (scale[:, None] * frequency - packet_cycles) ** 2)
packet = np.sqrt(2.0 * np.pi * scale[:, None] / time_step) * np.pi**-0.25 * bell
# P = |𝔉⁻¹[x̂ ψ̂]|²
power = np.abs(np.fft.ifft(spectrum * packet * (frequency > 0.0), axis=1)) ** 2
```

```jax
def wavelet_power(
    value: Float[Array, "time"],
    scale: Float[Array, "scale"],
    time_step: Float[Array, ""],
    *,
    packet_cycles: float = 6.0,
) -> Float[Array, "scale time"]:
    # ω_k, the angular frequency of each term
    frequency = 2.0 * jnp.pi * jnp.fft.fftfreq(value.shape[0], time_step)
    spectrum = jnp.fft.fft(value - value.mean())
    # ψ̂ = √(2π s / δt) π^(−1/4) exp(−½ (s ω − ω₀)²) above zero, and nothing below
    bell = jnp.exp(-0.5 * (scale[:, None] * frequency - packet_cycles) ** 2)
    packet = jnp.sqrt(2.0 * jnp.pi * scale[:, None] / time_step) * jnp.pi**-0.25 * bell
    # P = |𝔉⁻¹[x̂ ψ̂]|²
    power = jnp.abs(jnp.fft.ifft(spectrum * packet * (frequency > 0.0), axis=1)) ** 2
    return power
```

```rust
fn wavelet_power(
    value: ArrayView1<f64>,
    scale: ArrayView1<f64>,
    time_step: f64,
    packet_cycles: f64,
) -> Array2<f64> {
    use rustfft::{num_complex::Complex, FftPlanner};
    let count = value.len();
    let pi = std::f64::consts::PI;
    let mean = value.mean().unwrap();
    let mut planner = FftPlanner::new();
    let mut spectrum: Vec<Complex<f64>> = value.iter().map(|x| Complex::new(x - mean, 0.0)).collect();
    planner.plan_fft_forward(count).process(&mut spectrum);
    let back = planner.plan_fft_inverse(count);
    let mut power = Array2::zeros((scale.len(), count));
    for (j, &s) in scale.iter().enumerate() {
        let height = (2.0 * pi * s / time_step).sqrt() * pi.powf(-0.25);
        let mut packet = vec![Complex::new(0.0, 0.0); count];
        // the terms above zero: k from 1 to below N/2, as the packet has none below
        for k in (1..count).take_while(|k| 2 * k < count) {
            let frequency = 2.0 * pi * k as f64 / (count as f64 * time_step);
            // ψ̂ = √(2π s / δt) π^(−1/4) exp(−½ (s ω − ω₀)²)
            packet[k] = spectrum[k] * height * (-0.5 * (s * frequency - packet_cycles).powi(2)).exp();
        }
        // P = |𝔉⁻¹[x̂ ψ̂]|², rustfft leaving the 1/N to the caller
        back.process(&mut packet);
        for n in 0..count {
            power[[j, n]] = (packet[n] / count as f64).norm_sqr();
        }
    }
    power
}
```

## Principles it rests on

- `sampling_adequacy`: A result computed from the sampled part of a field says nothing about the part that was not sampled.
- `information_content`: Observations constrain only some combinations of the unknowns; the rest of the answer is the prior, and the averaging kernel says which is which.

## Sources

- Torrence and Compo (1998), A practical guide to wavelet analysis, Bulletin of the American Meteorological Society 79, 61-78, [doi:10.1175/1520-0477(1998)079<0061:APGTWA>2.0.CO;2](https://doi.org/10.1175/1520-0477%281998%29079%3C0061%3AAPGTWA%3E2.0.CO%3B2)

Last looked up on 2026-12-30.
