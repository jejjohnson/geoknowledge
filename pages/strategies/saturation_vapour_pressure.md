# saturation_vapour_pressure

Also called: Clausius–Clapeyron, Magnus formula, Bolton formula.

Taught in: physics (chapter 13).

A seed: a course teaches it, and no sentence uses it yet.

Lives: in memory.

Verb: `combine`, a kind of `transformation`.
Rung: primitive.
Layer: general.

The pressure of water vapour in equilibrium with liquid water at a temperature, from an empirical fit to the Clausius–Clapeyron relation, about 7 % more per kelvin.

## What the name hides

That the fit is over liquid water: below freezing, over ice, it is lower.
That it is a fit over a range of temperatures, outside which it drifts from the integrated Clausius–Clapeyron relation.

## In maths

```text
e_s(T) = 6.112 exp(17.67 (T − 273.15) / (T − 29.65)) hPa
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `temperature` | ({sample}) | `K` |
| output | `vapour_pressure` | ({sample}) | `hPa` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `vapour_pressure_at_saturation` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `n` | illustrative |
| memory | `n` | illustrative |
| accuracy | `data_dependent` | data dependent |

## In GeoStack

Searched for and not found.
Searched: geophysix (fd978d0) and geotoolz (d66f306), for "saturation", "vapour", "vapor", "clausius", "magnus" and "tetens". geophysix's thermodynamics (thermo/gas.py) is of dry air and virtual temperature; no function gives the saturation vapour pressure.

## Other notations

```tex
e_s(T) = 6.112 \exp\left(\frac{17.67 (T - 273.15)}{T - 29.65}\right)
```

```numpy
vapour_pressure = 6.112 * np.exp(17.67 * (temperature - 273.15) / (temperature - 29.65))
```

## Sources

- Bolton (1980), Mon. Weather Rev. 108, 1046–1053
