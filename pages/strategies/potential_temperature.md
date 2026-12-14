# potential_temperature

Also called: theta.

Taught in: physics (chapter 12).

A seed: a course teaches it, and no sentence uses it yet.

Lives: in memory.

Verb: `combine`, a kind of `transformation`.
Rung: primitive.
Layer: general.

The temperature a parcel of dry air would have if brought adiabatically to a reference pressure, so that parcels at different heights can be compared.

## What the name hides

That the air is dry: moisture changes the exponent and, once it condenses, the heat released makes the equivalent potential temperature the conserved one.
That the reference pressure is a convention, 1000 hPa as a rule.

## In maths

```text
θ = T (p₀ / p)^(R_d / c_p)
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `temperature` | ({sample}) | `K` |
| input | `pressure` | ({sample}) | `Pa` |
| output | `potential_temperature` | ({sample}) | `K` |

Settings: `reference_pressure` = `100000.0`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `temperature_brought_to_a_reference_pressure` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `n` | illustrative |
| memory | `n` | illustrative |
| accuracy | `0.0` | illustrative |

## In GeoStack

**jejjohnson/geophysix** (GeoNumerics), read.
- [`potential_temperature`](https://github.com/jejjohnson/geophysix/blob/fd978d0b1c163fe0af0cac6cad4f3ae6cb8cbeda/src/geophysix/_src/thermo/gas.py#L157) in `src/geophysix/_src/thermo/gas.py`

## Other notations

```tex
\theta = T \left(\frac{p_0}{p}\right)^{R_d / c_p}
```

```numpy
potential_temperature = temperature * (100000.0 / pressure) ** 0.2857
```

## Sources

- Wallace and Hobbs (2006), Atmospheric Science: An Introductory Survey, 2nd ed., Academic Press
