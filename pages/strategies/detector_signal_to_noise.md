# detector_signal_to_noise

Also called: SNR equation, CCD equation.

Taught in: physical engineering (chapter 15).

A seed: a course teaches it, and no sentence uses it yet.

Lives: in memory.

Verb: `combine`, a kind of `transformation`.
Rung: primitive.
Layer: general.

The signal of a pixel over its noise, with the shot noise of the signal and of the dark current added in quadrature to the read noise.

## What the name hides

That the noises are taken as independent and the signal as steady over the integration: stray light, nonlinearity and fixed-pattern noise are outside it.
That the signal is counted in electrons, so the gain from counts must be known.

## In maths

```text
SNR = S / √(S + D t + σ_r²)
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `signal` | ({sample}) | `1` |
| input | `dark_current` | scalar | `s-1` |
| input | `integration_time` | scalar | `s` |
| input | `read_noise` | scalar | `1` |
| output | `ratio` | ({sample}) | `1` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `signal_over_noise` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `n` | illustrative |
| memory | `n` | illustrative |
| accuracy | `data_dependent` | data dependent |

## In GeoStack

Searched for and not found.
Searched: radtrax (8c49ff1) and radiomax (aed318f), for "snr", "signal_to_noise", "shot", "dark" and "read_noise". radtrax's SNRNoise (instrument/noise.py) takes a given signal-to-noise ratio per band and a floor; nothing builds the ratio from the shot, dark and read noise of a detector.

## Other notations

```tex
\rOut{R_i} = \frac{\rIn{S_i}}{\sqrt{\rIn{S_i} + \rIn{D} \rIn{t} + \rIn{\sigma_r}^2}}
```

```numpy
ratio = signal / np.sqrt(signal + dark_current * integration_time + read_noise**2)
```

```jax
def detector_signal_to_noise(
    signal: Float[Array, "sample"], dark_current: Float[Array, ""], integration_time: Float[Array, ""], read_noise: Float[Array, ""]
) -> Float[Array, "sample"]:
    # SNR = S / √(S + D t + σ_r²), the three noises independent
    ratio = signal / jnp.sqrt(signal + dark_current * integration_time + read_noise**2)
    return ratio
```

```rust
fn detector_signal_to_noise(signal: ArrayView1<f64>, dark_current: f64, integration_time: f64, read_noise: f64) -> Array1<f64> {
    // SNR = S / √(S + D t + σ_r²), the three noises independent
    signal.mapv(|s| s / (s + dark_current * integration_time + read_noise * read_noise).sqrt())
}
```

## Sources

- Janesick (2007), Photon Transfer, SPIE Press, [doi:10.1117/3.725073](https://doi.org/10.1117/3.725073)
