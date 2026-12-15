# planck_brightness_temperature

Also called: brightness temperature, inverse Planck.

Taught in: physics (chapter 19).

A seed: a course teaches it, and no sentence uses it yet.

Lives: in memory.

Verb: `convert_units`, a kind of `transformation`.
Rung: primitive.
Layer: general.

The temperature a black body would need to emit a given radiance at a given wavenumber: the Planck function solved for temperature.

## What the name hides

That the result is a temperature only of a black body: a surface with an emissivity below one, or an atmosphere that absorbs on the way, gives a brightness temperature below the true one.
That it holds at one wavenumber, so a channel of finite width needs its response function or a band correction.

## In maths

```text
T_b = c₂ ν̃ / ln(1 + c₁ ν̃³ / L), the Planck function solved for temperature, with c₁ = 2hc² = 1.1910429724 × 10⁻⁸ W m⁻² sr⁻¹ cm⁴ and c₂ = hc/k = 1.4387768775 cm K (exact from the 2019 SI) for a radiance per wavenumber in cm⁻¹; log1p keeps the digits when c₁ν̃³/L is small
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `radiance` | ({sample}) | `W m-2 sr-1 cm` |
| input | `wavenumber` | scalar | `cm-1` |
| output | `temperature` | ({sample}) | `K` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `temperature_of_a_black_body` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `n` | illustrative |
| memory | `n` | illustrative |
| accuracy | `0.0` | illustrative |

## In GeoStack

**jejjohnson/radiomax** (GeoNumerics), read.
- [`brightness_temperature`](https://github.com/jejjohnson/radiomax/blob/aed318f3d625bdb03238d8febf839eade217d6ec/src/radiomax/_src/thermal/brightness.py#L23) in `src/radiomax/_src/thermal/brightness.py`

## Other notations

```tex
\rOut{T_{b,i}} = \frac{\rCon{c_2} \rIn{\tilde{\nu}}}{\ln(1 + \rCon{c_1} \rIn{\tilde{\nu}}^3 / \rIn{L_i})}
```

```numpy
temperature = c2 * wavenumber / np.log1p(c1 * wavenumber**3 / radiance)
```

```jax
def planck_brightness_temperature(radiance: Float[Array, "sample"], wavenumber: Float[Array, ""]) -> Float[Array, "sample"]:
    # c₁ = 2hc² (W m⁻² sr⁻¹ cm⁴) and c₂ = hc/k (cm K)
    c1, c2 = 1.1910429723971884e-8, 1.4387768775039337
    # T_b = c₂ ν̃ / ln(1 + c₁ ν̃³ / L)
    temperature = c2 * wavenumber / jnp.log1p(c1 * wavenumber**3 / radiance)
    return temperature
```

```rust
fn planck_brightness_temperature(radiance: ArrayView1<f64>, wavenumber: f64) -> Array1<f64> {
    // c₁ = 2hc² (W m⁻² sr⁻¹ cm⁴) and c₂ = hc/k (cm K)
    let (c1, c2) = (1.1910429723971884e-8, 1.4387768775039337);
    // T_b = c₂ ν̃ / ln(1 + c₁ ν̃³ / L)
    radiance.mapv(|l| c2 * wavenumber / (c1 * wavenumber.powi(3) / l).ln_1p())
}
```

## Sources

- Petty (2006), A First Course in Atmospheric Radiation, 2nd ed., Sundog Publishing
