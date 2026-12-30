# pressure_in_still_air

Also called: barometric formula, isothermal atmosphere, scale height.

Taught in: maths (chapter 13).

A seed: a course teaches it, and no sentence uses it yet.

Lives: in memory.

Verb: `integrate`, a kind of `accumulation`.
Rung: primitive.
Layer: general.

The pressure at each height in still air of one temperature: every layer holds up the air above it, so the pressure falls by the same share for every scale height climbed.

## What the name hides

That the air has one temperature all the way up, where the real one cools by about 6.5 degrees a kilometre near the ground: over the first ten kilometres the answer is good to a few percent when the temperature is the mean of the layer, and worse when it is the ground's.
That the air is dry, still and mixed, with gravity the same at every height, which fails above about a hundred kilometres where the gases part.

## In maths

```text
p(z) = p₀ exp(−z / H) with H = R T / (M g)
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `height` | ({point}) | `m` |
| input | `air_temperature` | scalar | `K` |
| output | `air_pressure` | ({point}) | `Pa` |

Settings: `ground_pressure` = `101325.0`, `molar_mass` = `0.0289647`, `gas_constant` = `8.314462618`, `gravity` = `9.80665`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `pressure_at_a_height` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `n` | derived: one exponential for each height |
| memory | `n` | derived: one pressure for each height |
| accuracy | `0.0` | illustrative |

## In GeoStack

**jejjohnson/geophysix** (GeoNumerics), read.
- [`hypsometric_height`](https://github.com/jejjohnson/geophysix/blob/a95e9a5f0169a03421a8f37d7acdd8077acc0b80/src/geophysix/_src/thermo/gas.py#L335) in `src/geophysix/_src/thermo/gas.py`

How the code differs from this entry:
The same law read the other way: heights from pressures, for a column whose temperature changes from level to level.
At one temperature it is this entry's formula solved for the height.

## Other notations

```tex
\rEst{H} = \frac{\rCon{R} \rIn{T}}{\rPar{M} \rCon{g}}
\rOut{p_i} = \rPar{p_0} \exp(-\rIn{z_i} / \rEst{H})
```

```numpy
# H = R T / (M g), the scale height
scale_height = gas_constant * air_temperature / (molar_mass * gravity)
# p = p₀ exp(−z / H)
air_pressure = ground_pressure * np.exp(-height / scale_height)
```

```jax
def pressure_in_still_air(
    height: Float[Array, "point"],
    air_temperature: Float[Array, ""],
    *,
    ground_pressure: float = 101325.0,
    molar_mass: float = 0.0289647,
    gas_constant: float = 8.314462618,
    gravity: float = 9.80665,
) -> Float[Array, "point"]:
    # H = R T / (M g), the scale height
    scale_height = gas_constant * air_temperature / (molar_mass * gravity)
    # p = p₀ exp(−z / H)
    air_pressure = ground_pressure * jnp.exp(-height / scale_height)
    return air_pressure
```

```rust
fn pressure_in_still_air(
    height: ArrayView1<f64>,
    air_temperature: f64,
    ground_pressure: f64,
    molar_mass: f64,
    gas_constant: f64,
    gravity: f64,
) -> Array1<f64> {
    // H = R T / (M g), the scale height
    let scale_height = gas_constant * air_temperature / (molar_mass * gravity);
    // p = p₀ exp(−z / H)
    height.mapv(|z| ground_pressure * (-z / scale_height).exp())
}
```

## Principles it rests on

- `dynamical_balance`: A diagnostic relation between fields, such as geostrophy, holds only where the terms it drops are small, and fails where its leading term vanishes.
- `units_bookkeeping`: Two fields can only be combined when their units agree, and a conversion carries its own assumptions.

## Sources

- Berberan-Santos, Bodunov and Pogliani (1997), On the barometric formula, American Journal of Physics 65, 404-412, [doi:10.1119/1.18555](https://doi.org/10.1119/1.18555)

Last looked up on 2026-12-30.
