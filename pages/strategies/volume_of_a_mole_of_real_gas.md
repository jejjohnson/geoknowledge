# volume_of_a_mole_of_real_gas

Also called: Van der Waals equation, real gas volume, gas expansion from a reservoir.

Taught in: maths (chapter 2).

A seed: a course teaches it, and no sentence uses it yet.

Lives: in memory.

Verb: `solve`, a kind of `inversion`.
Rung: algorithm.
Layer: general.

The volume a mole of gas takes at a pressure and a temperature when its molecules have a size and pull on one another: the largest root of the Van der Waals cubic, found by Newton's steps from a volume known to be too large.

## What the name hides

That the two constants, here methane's, come from its critical point alone, so at hundreds of atmospheres the answer is a few percent to a tenth out: a measured table or a longer equation is what a reservoir engineer uses.
That below the critical temperature the cubic can have three roots, and this returns the largest, the vapour, whether or not the gas would have condensed.
How much gas fits in a cubic metre of rock also needs the pores' share of it.
Newton's steps only ever come down from the start, so they reach the largest root and no other.

## In maths

```text
p V³ − (p b + R T) V² + a V − a b = 0, by V ← V − f(V)/f'(V) from V = b + R T / p
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `gas_pressure` | scalar | `Pa` |
| input | `gas_temperature` | scalar | `K` |
| output | `molar_volume` | scalar | `m3 mol-1` |

Settings: `attraction` = `0.2303`, `excluded_volume` = `4.306e-05`, `steps` = `30`, `gas_constant` = `8.314462618`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `volume_of_a_mole_under_pressure` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `12*I` | derived: a cubic, its slope and a division at each of the I steps |
| memory | `1` | derived: one number |
| accuracy | `data_dependent` | data dependent |

## In GeoStack

Searched for and not found.
Searched: "van der waals", "real gas", "equation of state of a gas", "compressibility factor": no function computes this.

## Other notations

```tex
\rEst{f}(V) = \rIn{p} V^3 - (\rIn{p} \rPar{b} + \rCon{R} \rIn{T}) V^2 + \rPar{a} V - \rPar{a} \rPar{b}, \text{ } \rEst{f}(\rOut{V}) = 0
V \leftarrow V - \rEst{f}(V) / \rEst{f}^{\prime}(V), \text{ } \rPar{I} \text{ times from } V = \rPar{b} + \rCon{R} \rIn{T} / \rIn{p}
```

```numpy
# V = b + R T / p, too large, so the steps only come down
molar_volume = excluded_volume + gas_constant * gas_temperature / gas_pressure
square = gas_pressure * excluded_volume + gas_constant * gas_temperature
for _ in range(steps):
    # f(V) = p V³ − (p b + R T) V² + a V − a b, and its slope
    cubic = np.polyval([gas_pressure, -square, attraction, -attraction * excluded_volume], molar_volume)
    slope = np.polyval([3.0 * gas_pressure, -2.0 * square, attraction], molar_volume)
    molar_volume = molar_volume - cubic / slope
```

```jax
def volume_of_a_mole_of_real_gas(
    gas_pressure: Float[Array, ""],
    gas_temperature: Float[Array, ""],
    *,
    attraction: float = 0.2303,
    excluded_volume: float = 4.306e-05,
    steps: int = 30,
    gas_constant: float = 8.314462618,
) -> Float[Array, ""]:
    square = gas_pressure * excluded_volume + gas_constant * gas_temperature

    def newton(volume, _):
        # f(V) = p V³ − (p b + R T) V² + a V − a b, and its slope
        cubic = ((gas_pressure * volume - square) * volume + attraction) * volume
        cubic = cubic - attraction * excluded_volume
        slope = (3.0 * gas_pressure * volume - 2.0 * square) * volume + attraction
        return volume - cubic / slope, None

    # V = b + R T / p, too large, so the steps only come down
    start = excluded_volume + gas_constant * gas_temperature / gas_pressure
    molar_volume, _ = jax.lax.scan(newton, start, None, length=steps)
    return molar_volume
```

```rust
fn volume_of_a_mole_of_real_gas(
    gas_pressure: f64,
    gas_temperature: f64,
    attraction: f64,
    excluded_volume: f64,
    steps: usize,
    gas_constant: f64,
) -> f64 {
    let square = gas_pressure * excluded_volume + gas_constant * gas_temperature;
    // V = b + R T / p, too large, so the steps only come down
    let start = excluded_volume + gas_constant * gas_temperature / gas_pressure;
    (0..steps).fold(start, |volume, _| {
        // f(V) = p V³ − (p b + R T) V² + a V − a b, and its slope
        let cubic = ((gas_pressure * volume - square) * volume + attraction) * volume
            - attraction * excluded_volume;
        let slope = (3.0 * gas_pressure * volume - 2.0 * square) * volume + attraction;
        volume - cubic / slope
    })
}
```

## Principles it rests on

- `units_bookkeeping`: Two fields can only be combined when their units agree, and a conversion carries its own assumptions.

## Sources

- Johnston (2014), Advances in Thermodynamics of the van der Waals Fluid, chapter 5, Morgan and Claypool, [doi:10.1088/978-1-627-05532-1ch5](https://doi.org/10.1088/978-1-627-05532-1ch5) (the equation and its constants from the critical point)
- Setzmann and Wagner (1991), A new equation of state and tables of thermodynamic properties for methane, Journal of Physical and Chemical Reference Data 20, 1061-1155, [doi:10.1063/1.555898](https://doi.org/10.1063/1.555898) (methane's critical point, and what to check the answer against)

Last looked up on 2026-12-30.
