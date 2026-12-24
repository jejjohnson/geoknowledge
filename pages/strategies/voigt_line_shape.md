# voigt_line_shape

Also called: Voigt profile, Faddeeva function.

Taught in: physics (chapter 23).

A seed: a course teaches it, and no sentence uses it yet.

Lives: in memory.

Verb: `observe`, a kind of `transformation`.
Rung: primitive.
Layer: general.

The shape of an absorption line broadened both by the motion of the molecules (Doppler, Gaussian) and by their collisions (pressure, Lorentzian): the convolution of the two, computed through the Faddeeva function.

## What the name hides

That the line's width and centre depend on pressure and temperature, from line parameters (such as HITRAN's) that carry errors of their own.
That far wings and line mixing, which matter for methane's dense bands, are outside it.

## In maths

```text
V(ν; σ, γ) = Re w((ν − ν₀ + iγ) / (σ√2)) / (σ√(2π)), w the Faddeeva function by Weideman's (1994) rational expansion with N = 32 terms, its coefficients from one FFT; relative error under 3 × 10⁻⁹ against scipy.special.wofz out to 30 widths for γ/σ ≥ 10⁻³
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `wavenumber` | ({wavelength}) | `cm-1` |
| input | `centre` | scalar | `cm-1` |
| input | `doppler_width` | scalar | `cm-1` |
| input | `lorentz_width` | scalar | `cm-1` |
| output | `profile` | ({wavelength}) | `cm` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `function` | `line_shape` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `40*W` | illustrative |
| memory | `W` | illustrative |
| accuracy | `1e-6` | illustrative |

## In GeoStack

Searched for and not found.
Searched: radtrax (8c49ff1), radiomax (aed318f) and geophysix (fd978d0), for "voigt", "faddeeva", "humlicek" and "line_shape". radtrax's synthetic spectroscopy sums Lorentzian lines in a private helper (radtrax/spectroscopy/synthetic.py, _lorentz_sum); no public function gives a Voigt profile.

## Other notations

```tex
\rEst{z_k} = \frac{\rIn{\nu_k} - \rIn{\nu_0} + i \rIn{\gamma}}{\rIn{\sigma} \sqrt{2}}, \text{ and } \rOut{V_k} = \frac{\mathrm{Re} \rEst{w(z)}|_{\rEst{z_k}}}{\rIn{\sigma} \sqrt{2 \pi}}
```

```numpy
profile = scipy.special.voigt_profile(wavenumber - centre, doppler_width, lorentz_width)
```

```jax
def voigt_line_shape(
    wavenumber: Float[Array, "wavelength"], centre: Float[Array, ""], doppler_width: Float[Array, ""], lorentz_width: Float[Array, ""]
) -> Float[Array, "wavelength"]:
    # Weideman's (1994) coefficients for w(z), N = 32, from one FFT
    n_terms = 32
    m = 2 * n_terms
    scale = jnp.sqrt(n_terms / jnp.sqrt(2.0))
    theta = jnp.arange(-m + 1, m) * jnp.pi / m
    t = scale * jnp.tan(theta / 2)
    samples = jnp.concatenate([jnp.zeros(1), jnp.exp(-(t**2)) * (scale**2 + t**2)])
    coefficients = jnp.real(jnp.fft.fft(jnp.fft.fftshift(samples))) / (2 * m)
    coefficients = coefficients[1 : n_terms + 1][::-1]
    # z = (ν − ν₀ + iγ) / (σ√2), and w(z) = 2 p(Z) / (L − iz)² + 1 / (√π (L − iz))
    z = (wavenumber - centre + 1j * lorentz_width) / (doppler_width * jnp.sqrt(2.0))
    big_z = (scale + 1j * z) / (scale - 1j * z)
    polynomial = jnp.polyval(coefficients, big_z)
    faddeeva = 2 * polynomial / (scale - 1j * z) ** 2 + 1 / (jnp.sqrt(jnp.pi) * (scale - 1j * z))
    # V = Re w(z) / (σ√(2π))
    profile = jnp.real(faddeeva) / (doppler_width * jnp.sqrt(2 * jnp.pi))
    return profile
```

```rust
fn voigt_line_shape(wavenumber: ArrayView1<f64>, centre: f64, doppler_width: f64, lorentz_width: f64) -> Array1<f64> {
    // Weideman's (1994) coefficients for w(z), N = 32, from one FFT
    let n_terms = 32;
    let m = 2 * n_terms;
    let scale = (n_terms as f64 / 2f64.sqrt()).sqrt();
    let mut samples: Vec<Complex<f64>> = std::iter::once(Complex::new(0.0, 0.0))
        .chain((-(m as i64) + 1..m as i64).map(|k| {
            let t = scale * (k as f64 * std::f64::consts::PI / m as f64 / 2.0).tan();
            Complex::new((-t * t).exp() * (scale * scale + t * t), 0.0)
        }))
        .collect();
    // fftshift, then the FFT
    samples.rotate_left(m);
    FftPlanner::new().plan_fft_forward(2 * m).process(&mut samples);
    let coefficients: Vec<f64> = (1..=n_terms).rev().map(|j| samples[j].re / (2 * m) as f64).collect();
    let i = Complex::new(0.0, 1.0);
    wavenumber.mapv(|nu| {
        // z = (ν − ν₀ + iγ) / (σ√2), and w(z) = 2 p(Z) / (L − iz)² + 1 / (√π (L − iz))
        let z = (Complex::new(nu - centre, lorentz_width)) / (doppler_width * 2f64.sqrt());
        let big_z = (scale + i * z) / (scale - i * z);
        let polynomial = coefficients.iter().fold(Complex::new(0.0, 0.0), |acc, &c| acc * big_z + c);
        let faddeeva = 2.0 * polynomial / ((scale - i * z) * (scale - i * z)) + 1.0 / (std::f64::consts::PI.sqrt() * (scale - i * z));
        // V = Re w(z) / (σ√(2π))
        faddeeva.re / (doppler_width * (2.0 * std::f64::consts::PI).sqrt())
    })
}
```

## Sources

- Armstrong (1967), J. Quant. Spectrosc. Radiat. Transfer 7, 61–88, [doi:10.1016/0022-4073(67)90057-x](https://doi.org/10.1016/0022-4073%2867%2990057-x)
