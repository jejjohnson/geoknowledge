# apparent_resistivity

Also called: four-electrode resistivity survey, geometric factor, Wenner array.

Taught in: maths (chapter 10).

A seed: a course teaches it, and no sentence uses it yet.

Lives: in memory.

Verb: `retrieve`, a kind of `inversion`.
Rung: primitive.
Layer: domain.

The resistivity an even ground would need to give the voltage read between two electrodes while current goes in at a third and out at a fourth: low over something that conducts, such as an ore body.

## What the name hides

That the ground is not even, which is why the survey is done: the number is a blend over a depth of about a fifth of the electrodes' spread and belongs to no single layer.
Finding where the ore is takes many readings at many spreads and a fit of a model, and more than one model fits.
That the surface is flat and the electrodes are points.
The four distances come in the order in to first, in to second, out to first, out to second, and a set that makes the bracket zero reads no voltage at all.

## In maths

```text
ρ_a = 2π (ΔV / I) / (1/r_AM − 1/r_AN − 1/r_BM + 1/r_BN)
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `voltage` | scalar | `V` |
| input | `current` | scalar | `A` |
| input | `separation` | ({pair}) | `m` |
| output | `ground_resistivity` | scalar | `ohm m` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `resistivity_an_even_ground_would_have` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `8` | derived: four divisions, their sum and two products |
| memory | `1` | derived: one number |
| accuracy | `0.0` | illustrative |

## In GeoStack

Searched for and not found.
Searched: "resistiv", "electrode": no function computes this.

## Other notations

```tex
\rOut{\rho_a} = 2 \pi \frac{\rIn{\Delta V}}{\rIn{I}} \left( \frac{1}{\rIn{r_1}} - \frac{1}{\rIn{r_2}} - \frac{1}{\rIn{r_3}} + \frac{1}{\rIn{r_4}} \right)^{-1}
```

```numpy
# 1/r_AM − 1/r_AN − 1/r_BM + 1/r_BN, what the two current electrodes add at each reading one
spread = 1.0 / separation[0] - 1.0 / separation[1] - 1.0 / separation[2] + 1.0 / separation[3]
# ρ_a = 2π (ΔV / I) / (…)
ground_resistivity = 2.0 * np.pi * voltage / (current * spread)
```

```jax
def apparent_resistivity(
    voltage: Float[Array, ""],
    current: Float[Array, ""],
    separation: Float[Array, "pair"],
) -> Float[Array, ""]:
    # 1/r_AM − 1/r_AN − 1/r_BM + 1/r_BN, what the two current electrodes add at each reading one
    spread = 1.0 / separation[0] - 1.0 / separation[1] - 1.0 / separation[2] + 1.0 / separation[3]
    # ρ_a = 2π (ΔV / I) / (…)
    ground_resistivity = 2.0 * jnp.pi * voltage / (current * spread)
    return ground_resistivity
```

```rust
fn apparent_resistivity(voltage: f64, current: f64, separation: ArrayView1<f64>) -> f64 {
    // 1/r_AM − 1/r_AN − 1/r_BM + 1/r_BN, what the two current electrodes add at each reading one
    let spread = 1.0 / separation[0] - 1.0 / separation[1] - 1.0 / separation[2] + 1.0 / separation[3];
    // ρ_a = 2π (ΔV / I) / (…)
    2.0 * std::f64::consts::PI * voltage / (current * spread)
}
```

## Principles it rests on

- `units_bookkeeping`: Two fields can only be combined when their units agree, and a conversion carries its own assumptions.
- `non_uniqueness`: Different causes can produce the same observation, so an inversion needs prior information to choose.

## Sources

- Telford, Geldart and Sheriff (1990), Applied Geophysics, 2nd ed., Cambridge University Press, [doi:10.1017/CBO9781139167932](https://doi.org/10.1017/CBO9781139167932) (resistivity methods)

Last looked up on 2026-12-30.
