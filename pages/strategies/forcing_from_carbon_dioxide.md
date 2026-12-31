# forcing_from_carbon_dioxide

Taught in: physics (chapter 12).

Lives: in memory.

Verb: `combine`, a kind of `transformation`.
Rung: primitive.
Layer: domain.

The heat carbon dioxide holds back, per square metre of the whole planet, as a logarithm of how much of it the air holds against how much it held before industry.

## What the name hides

That the coefficient is a fit, not a law: it comes from line-by-line radiative transfer through one average atmosphere, so it carries that atmosphere's water vapour, clouds and temperature profile inside it.
The logarithm holds between roughly half and four times the pre-industrial amount and no further, and the band overlaps with methane and nitrous oxide are outside it, as is the adjustment the stratosphere makes within a few months.

## In maths

```text
F = alpha ln(C / C_0), with alpha = 5.35 W m-2 for carbon dioxide, which gives 3.71 W m-2 for a doubling
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `concentration` | ({sample}) | `ppm` |
| input | `reference` | scalar | `ppm` |
| output | `forcing` | ({sample}) | `W m-2` |

Settings: `coefficient` = `5.35`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `heating_from_a_gas_concentration` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `n` | illustrative |
| memory | `n` | illustrative |
| accuracy | `0.0` | illustrative |

## Where it is used

- `how_much_more_carbon_before_one_and_a_half_degrees`, clause `the_heat_the_carbon_holds_back`: admitted. It is in the plan selection chose.
- `how_much_warming_is_still_in_the_pipeline`, clause `the_heat_the_carbon_holds_back`: admitted. It is in the plan selection chose.

## In GeoStack

Searched for and not found.
Searched: grep -rinE "radiative.forcing|carbon.dioxide|greenhouse|\bco2\b" over the src/ of radtrax, radiomax, geophysix, diagnostix and tracerax: 16 hits, every one of them a gas named in a table.
They are the HITRAN gas list and its 400 ppm default (radtrax/src/radtrax/spectroscopy/hitran/config.py, lines 39 and 216), the AFGL standard profile's columns (radtrax/src/radtrax/atmosphere/afgl.py, line 28) and geophysix's molar mass, `CO2 = Gas("CO2", 0.0440095)` (src/geophysix/_src/constants/records.py, line 116, at a6c585ba5624c79f80b004ef53433a045ed394e0).
Nothing turns a concentration into a heating. radtrax could compute this forcing from first principles, by running its own radiative transfer twice and differencing, which is where the 5.35 came from; what is missing is the fitted shortcut.

## Other notations

```tex
\rOut{F_t} = \rPar{\alpha} \ln(\rIn{C_t} / \rIn{C_0})
```

```numpy
forcing = 5.35 * np.log(concentration / reference)
```

```jax
def forcing_from_carbon_dioxide(
    concentration: Float[Array, "sample"], reference: Float[Array, ""], *, coefficient: float = 5.35
) -> Float[Array, "sample"]:
    # F = α ln(C / C₀)
    return coefficient * jnp.log(concentration / reference)
```

```rust
fn forcing_from_carbon_dioxide(concentration: ArrayView1<f64>, reference: f64, coefficient: f64) -> Array1<f64> {
    // F = α ln(C / C₀)
    concentration.map(|&c| coefficient * (c / reference).ln())
}
```

## Sources

- Myhre, Highwood, Shine and Stordal (1998), New estimates of radiative forcing due to well mixed greenhouse gases, Geophysical Research Letters 25, 2715-2718, [doi:10.1029/98GL01908](https://doi.org/10.1029/98GL01908) (the fit, and the 5.35 coefficient)
- Etminan, Myhre, Highwood and Shine (2016), Radiative forcing of carbon dioxide, methane, and nitrous oxide: a significant revision of the methane radiative forcing, Geophysical Research Letters 43, 12614-12623, [doi:10.1002/2016GL071930](https://doi.org/10.1002/2016GL071930) (the revision, which adds a term in the carbon and the nitrous oxide)
