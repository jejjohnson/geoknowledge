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
T_b = c₂ ν̃ / ln(1 + c₁ ν̃³ / L)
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
T_b = \frac{c_2 \tilde{\nu}}{\ln(1 + c_1 \tilde{\nu}^3 / L)}
```

```numpy
temperature = c2 * wavenumber / np.log1p(c1 * wavenumber**3 / radiance)
```

## Sources

- Petty (2006), A First Course in Atmospheric Radiation, 2nd ed., Sundog Publishing
