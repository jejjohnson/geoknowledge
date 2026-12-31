# impedance_of_a_charging_ground

Also called: Cole-Cole model, induced polarization, complex resistivity.

Taught in: maths (chapter 5).

A seed: a course teaches it, and no sentence uses it yet.

Lives: in memory.

Verb: `observe`, a kind of `transformation`.
Rung: primitive.
Layer: domain.

What a ground that holds a charge for a moment does to a current of each frequency, as one complex number: its length says how much voltage comes back and its angle how late, and the angle peaks at the rhythm the ore grains charge at.

## What the name hides

That four numbers describe the ground, fitted and not derived: the charge sits on the faces of metal grains in wet rock, and larger grains take longer.
That clay and graphite delay the current too, so a delay is not yet ore.
That the cables and the ground couple like a transformer above some tens of hertz and add a delay of their own, which has to be taken out first.
An angle below zero is a voltage that comes after the current.
The frequencies are above zero.

## In maths

```text
Z(ω) = R₀ [1 − m (1 − 1 / (1 + (i ω τ)^c))] with ω = 2π f
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `frequency` | ({frequency}) | `Hz` |
| input | `steady_resistance` | scalar | `ohm` |
| input | `chargeability` | scalar | `1` |
| input | `charging_time` | scalar | `s` |
| output | `impedance` | ({frequency}) | `ohm` |

Settings: `exponent` = `0.25`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `size_and_delay_of_a_response` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `6*n` | derived: a complex power and a division for each frequency |
| memory | `n` | derived: one complex number for each frequency |
| accuracy | `0.0` | illustrative |

## In GeoStack

Searched for and not found.
Searched: "impedance", "cole cole", "induced polari": no function computes this.

## Other notations

```tex
\rOut{Z_i} = \rIn{R_0} \left[ 1 - \rIn{m} \left( 1 - \frac{1}{1 + (2 \pi i \rIn{f_i} \rIn{\tau})^{\rPar{c}}} \right) \right]
```

```numpy
# (i ω τ)^c
charging = (2j * np.pi * frequency * charging_time) ** exponent
# Z = R₀ [1 − m (1 − 1 / (1 + (i ω τ)^c))]
impedance = steady_resistance * (1.0 - chargeability * (1.0 - 1.0 / (1.0 + charging)))
```

```jax
def impedance_of_a_charging_ground(
    frequency: Float[Array, "frequency"],
    steady_resistance: Float[Array, ""],
    chargeability: Float[Array, ""],
    charging_time: Float[Array, ""],
    *,
    exponent: float = 0.25,
) -> Complex[Array, "frequency"]:
    # (i ω τ)^c
    charging = (2j * jnp.pi * frequency * charging_time) ** exponent
    # Z = R₀ [1 − m (1 − 1 / (1 + (i ω τ)^c))]
    impedance = steady_resistance * (1.0 - chargeability * (1.0 - 1.0 / (1.0 + charging)))
    return impedance
```

```rust
fn impedance_of_a_charging_ground(
    frequency: ArrayView1<f64>,
    steady_resistance: f64,
    chargeability: f64,
    charging_time: f64,
    exponent: f64,
) -> Array1<Complex<f64>> {
    use num_complex::Complex;
    frequency.mapv(|f| {
        // (i ω τ)^c
        let turn = 2.0 * std::f64::consts::PI * f * charging_time;
        let charging = Complex::new(0.0, turn).powf(exponent);
        // Z = R₀ [1 − m (1 − 1 / (1 + (i ω τ)^c))]
        let held = Complex::new(1.0, 0.0) - (charging + 1.0).inv();
        (Complex::new(1.0, 0.0) - held * chargeability) * steady_resistance
    })
}
```

## Principles it rests on

- `units_bookkeeping`: Two fields can only be combined when their units agree, and a conversion carries its own assumptions.

## Sources

- Pelton, Ward, Hallof, Sill and Nelson (1978), Mineral discrimination and removal of inductive coupling with multifrequency IP, Geophysics 43, 588-609, [doi:10.1190/1.1440839](https://doi.org/10.1190/1.1440839)
- Cole and Cole (1941), Dispersion and absorption in dielectrics I, The Journal of Chemical Physics 9, 341-351, [doi:10.1063/1.1750906](https://doi.org/10.1063/1.1750906) (the form of the curve)

Last looked up on 2026-12-30.
