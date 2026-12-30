# chance_the_worst_flaw_breaks

Also called: Weibull strength, weakest link, size effect in strength.

Taught in: maths (chapter 15).

A seed: a course teaches it, and no sentence uses it yet.

Lives: in memory.

Verb: `estimation`.
Rung: primitive.
Layer: general.

The chance that a brittle body breaks under a stress when it is as strong as its worst flaw: it grows with the stress to a high power and with the volume, since a bigger body holds more flaws.

## What the name hides

That the flaws are scattered alike through the body and none knows of another.
That the stress is one number for the whole body, where a hanging cone is pulled hardest at its root: for bodies of one shape the numbers still scale together, but the reference has to be one of that shape.
That the power is measured by breaking many samples, and an error of one in it moves a far extrapolation by orders of magnitude.
And that the load is steady: rock under a load for a thousand years breaks at less.

## In maths

```text
P = 1 − exp(−(V / V₀) (σ / σ₀)^m)
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `stress` | scalar | `Pa` |
| input | `volume` | scalar | `m3` |
| output | `chance_of_breaking` | scalar | `1` |

Settings: `modulus` = `5.0`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `chance_a_brittle_body_breaks` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `1` | derived: one evaluation of a closed form |
| memory | `1` | derived: one number |
| accuracy | `0.0` | illustrative |

## In GeoStack

Searched for and not found.
Searched: "weakest link", "fracture", "breaking stress": no function computes this.

## Other notations

```tex
\rOut{P} = 1 - \exp\left( -\frac{\rIn{V}}{\rPar{V_0}} \left( \frac{\rIn{\sigma}}{\rPar{\sigma_0}} \right)^{\rPar{m}} \right)
```

```numpy
# (V / V₀) (σ / σ₀)^m, the flaws expected to give way
flaws = volume / reference_volume * (stress / reference_stress) ** modulus
# P = 1 − exp(−…), kept exact when it is small
chance_of_breaking = -np.expm1(-flaws)
```

```jax
def chance_the_worst_flaw_breaks(
    stress: Float[Array, ""],
    volume: Float[Array, ""],
    *,
    reference_stress: float,
    reference_volume: float,
    modulus: float = 5.0,
) -> Float[Array, ""]:
    # (V / V₀) (σ / σ₀)^m, the flaws expected to give way
    flaws = volume / reference_volume * (stress / reference_stress) ** modulus
    # P = 1 − exp(−…), kept exact when it is small
    chance_of_breaking = -jnp.expm1(-flaws)
    return chance_of_breaking
```

```rust
fn chance_the_worst_flaw_breaks(
    stress: f64,
    volume: f64,
    reference_stress: f64,
    reference_volume: f64,
    modulus: f64,
) -> f64 {
    // (V / V₀) (σ / σ₀)^m, the flaws expected to give way
    let flaws = volume / reference_volume * (stress / reference_stress).powf(modulus);
    // P = 1 − exp(−…), kept exact when it is small
    -(-flaws).exp_m1()
}
```

## Principles it rests on

- `brittle_things_break_at_their_worst_flaw`: Rock and ice break at their worst flaw, not at their average strength, so a bigger piece of the same material, which holds more flaws, fails under a smaller stress.
- `independence_of_extremes`: Extreme values come in runs, so the values above a threshold are not independent until one is kept from each run.

## Sources

- Weibull (1951), A statistical distribution function of wide applicability, Journal of Applied Mechanics 18, 293-297, [doi:10.1115/1.4010337](https://doi.org/10.1115/1.4010337)

Last looked up on 2026-12-30.
