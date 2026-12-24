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
e_s(T) = 6.112 exp(17.67 (T − 273.15) / (T − 29.65)) hPa, over liquid water (Bolton 1980, within 0.1 % from −35 to 35 °C)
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
\rOut{e_{s,i}} = 6.112 \exp\left( \frac{17.67 (\rIn{T_i} - 273.15)}{\rIn{T_i} - 29.65} \right)
```

```numpy
vapour_pressure = 6.112 * np.exp(17.67 * (temperature - 273.15) / (temperature - 29.65))
```

```jax
def saturation_vapour_pressure(temperature: Float[Array, "sample"]) -> Float[Array, "sample"]:
    # e_s = 6.112 exp(17.67 (T − 273.15) / (T − 29.65)), in hPa
    vapour_pressure = 6.112 * jnp.exp(17.67 * (temperature - 273.15) / (temperature - 29.65))
    return vapour_pressure
```

```rust
fn saturation_vapour_pressure(temperature: ArrayView1<f64>) -> Array1<f64> {
    // e_s = 6.112 exp(17.67 (T − 273.15) / (T − 29.65)), in hPa
    temperature.mapv(|t| 6.112 * (17.67 * (t - 273.15) / (t - 29.65)).exp())
}
```

## Sources

- Bolton (1980), Mon. Weather Rev. 108, 1046–1053, [doi:10.1175/1520-0493(1980)108<1046:TCOEPT>2.0.CO;2](https://doi.org/10.1175/1520-0493%281980%29108%3C1046%3ATCOEPT%3E2.0.CO%3B2)
