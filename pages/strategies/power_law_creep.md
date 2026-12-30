# power_law_creep

Also called: Glen's flow law, Nye-Glen law, creep of ice.

Taught in: maths (chapter 1).

A seed: a course teaches it, and no sentence uses it yet.

Lives: in memory.

Verb: `flow`.
Rung: primitive.
Layer: general.

How fast a solid that creeps deforms under a stress: the rate goes as the stress to a power, about three for ice, so twice the stress deforms it eight times as fast.

## What the name hides

That the power and the rate factor are measured, not derived: the factor grows about tenfold between ice at −10 °C and ice at its melting point, changes with the grain, the water and the dust in it, and is given here for ice at 0 °C.
That the creep is steady, past the first hours when ice hardens.
That the power is three over the stresses of most glaciers and nearer two or four outside them.
It is the law at one point: the speed of a whole glacier is this added up over its depth, which raises the power on the thickness to four.

## In maths

```text
ε̇ = A |τ|ⁿ sign(τ)
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `stress` | scalar | `Pa` |
| output | `strain_rate` | scalar | `s-1` |

Settings: `rate_factor` = `2.4e-24`, `exponent` = `3.0`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `rate_of_flow_under_a_stress` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `1` | derived: one evaluation of a closed form |
| memory | `1` | derived: one number |
| accuracy | `0.0` | illustrative |

## In GeoStack

Searched for and not found.
Searched: "glen", "creep", "power law fluid": no function computes this.

## Other notations

```tex
\rOut{\dot{\varepsilon}} = \rPar{A} |\rIn{\tau}|^{\rPar{n}} \text{sign}(\rIn{\tau})
```

```numpy
# ε̇ = A |τ|ⁿ sign(τ)
strain_rate = rate_factor * np.abs(stress) ** exponent * np.sign(stress)
```

```jax
def power_law_creep(
    stress: Float[Array, ""],
    *,
    rate_factor: float = 2.4e-24,
    exponent: float = 3.0,
) -> Float[Array, ""]:
    # ε̇ = A |τ|ⁿ sign(τ)
    strain_rate = rate_factor * jnp.abs(stress) ** exponent * jnp.sign(stress)
    return strain_rate
```

```rust
fn power_law_creep(stress: f64, rate_factor: f64, exponent: f64) -> f64 {
    // ε̇ = A |τ|ⁿ sign(τ)
    rate_factor * stress.abs().powf(exponent) * stress.signum()
}
```

## Principles it rests on

- `hot_rock_flows_when_given_time`: Hot rock under a steady load creeps like a very thick liquid, so the same rock that breaks in an earthquake flows over thousands of years.
- `units_bookkeeping`: Two fields can only be combined when their units agree, and a conversion carries its own assumptions.

## Sources

- Glen (1955), The creep of polycrystalline ice, Proceedings of the Royal Society of London A 228, 519-538, [doi:10.1098/rspa.1955.0066](https://doi.org/10.1098/rspa.1955.0066)
- Cuffey and Paterson (2010), The Physics of Glaciers, 4th ed., Butterworth-Heinemann (the rate factor for ice at 0 °C)

Last looked up on 2026-12-30.
