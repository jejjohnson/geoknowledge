# thermal_over_escape_speed

Also called: atmospheric escape, Jeans escape parameter, can a planet hold a gas.

Taught in: maths (chapter 1).

A seed: a course teaches it, and no sentence uses it yet.

Lives: in memory.

Verb: `decide`, a kind of `classification`.
Rung: primitive.
Layer: general.

How fast the molecules of a gas move at the top of an atmosphere as a share of the speed that would carry them off for good: a gas above about a sixth leaks away over the ages, one below it stays.

## What the name hides

That a sixth is a rule of thumb for billions of years, not a threshold in nature: escape falls off steeply but smoothly, and what matters is the few molecules in the fast tail.
That heat is the only way out, where sunlight that splits molecules, the solar wind and great impacts have taken more from Mars than heat has.
The temperature is that of the thin top of the atmosphere, about 1,000 K on Earth, not the ground's.

## In maths

```text
s = √(3 R T / m) / √(2 G M / r)
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `planet_mass` | scalar | `kg` |
| input | `planet_radius` | scalar | `m` |
| input | `gas_temperature` | scalar | `K` |
| input | `molar_mass` | scalar | `kg mol-1` |
| output | `speed_share` | scalar | `1` |

Settings: `gas_constant` = `8.314462618`, `gravitational_constant` = `6.6743e-11`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `speed_as_a_share_of_the_escape_speed` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `1` | derived: one evaluation of a closed form |
| memory | `1` | derived: one number |
| accuracy | `0.0` | illustrative |

## In GeoStack

Searched for and not found.
Searched: grep -rniE "escape.(speed|velocity)|thermal.speed": no function computes this.

## Other notations

```tex
\rOut{s} = \frac{\sqrt{3 \rCon{R} \rIn{T} / \rIn{m}}}{\sqrt{2 \rCon{G} \rIn{M} / \rIn{r}}}
```

```numpy
# √(3 R T / m), how fast the molecules typically move
thermal = np.sqrt(3.0 * gas_constant * gas_temperature / molar_mass)
# √(2 G M / r), how fast a thing must go to leave for good
escape = np.sqrt(2.0 * gravitational_constant * planet_mass / planet_radius)
speed_share = thermal / escape
```

```jax
def thermal_over_escape_speed(
    planet_mass: Float[Array, ""],
    planet_radius: Float[Array, ""],
    gas_temperature: Float[Array, ""],
    molar_mass: Float[Array, ""],
    *,
    gas_constant: float = 8.314462618,
    gravitational_constant: float = 6.6743e-11,
) -> Float[Array, ""]:
    # √(3 R T / m), how fast the molecules typically move
    thermal = jnp.sqrt(3.0 * gas_constant * gas_temperature / molar_mass)
    # √(2 G M / r), how fast a thing must go to leave for good
    escape = jnp.sqrt(2.0 * gravitational_constant * planet_mass / planet_radius)
    speed_share = thermal / escape
    return speed_share
```

```rust
fn thermal_over_escape_speed(
    planet_mass: f64,
    planet_radius: f64,
    gas_temperature: f64,
    molar_mass: f64,
    gas_constant: f64,
    gravitational_constant: f64,
) -> f64 {
    // √(3 R T / m), how fast the molecules typically move
    let thermal = (3.0 * gas_constant * gas_temperature / molar_mass).sqrt();
    // √(2 G M / r), how fast a thing must go to leave for good
    let escape = (2.0 * gravitational_constant * planet_mass / planet_radius).sqrt();
    thermal / escape
}
```

## Principles it rests on

- `units_bookkeeping`: Two fields can only be combined when their units agree, and a conversion carries its own assumptions.
- `dimensionless_scaling`: When an outcome depends on several quantities only through their ratio, the ratio is the variable to fit on, and data from different conditions line up along it.

## Sources

- Catling and Kasting (2017), Atmospheric Evolution on Inhabited and Lifeless Worlds, Cambridge University Press, [doi:10.1017/9781139020558](https://doi.org/10.1017/9781139020558)
- Catling and Zahnle (2009), The planetary air leak, Scientific American 300(5), 36-43, [doi:10.1038/scientificamerican0509-36](https://doi.org/10.1038/scientificamerican0509-36)

Last looked up on 2026-12-30.
