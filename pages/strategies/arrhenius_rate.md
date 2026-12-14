# arrhenius_rate

Also called: Arrhenius equation.

Taught in: chemistry biology (chapter 8).

A seed: a course teaches it, and no sentence uses it yet.

Lives: in memory.

Verb: `combine`, a kind of `transformation`.
Rung: primitive.
Layer: general.

The rate constant of a reaction at a temperature, from the height of its energy barrier: a prefactor times the fraction of collisions energetic enough to cross it.

## What the name hides

That the prefactor and the activation energy are fitted over a range of temperatures and may themselves depend on temperature.
That reactions with a pressure-dependent third body, as many in the atmosphere, need the Troe form instead.

## In maths

```text
k(T) = A exp(−E_a / (R T))
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `temperature` | ({sample}) | `K` |
| output | `rate_constant` | ({sample}) | `{rate}` |

Settings: `prefactor` = `1.0`, `activation_energy` = `50000.0`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `rate_constant_at_a_temperature` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `n` | illustrative |
| memory | `n` | illustrative |
| accuracy | `data_dependent` | data dependent |

## In GeoStack

Searched for and not found.
Searched: every GeoStack library at the pins of geostack f0bd6e7, for "arrhenius", "activation_energy" and "rate_constant".
No library has chemical kinetics.

## Other notations

```tex
k(T) = A \exp\left(-\frac{E_a}{R T}\right)
```

```numpy
rate_constant = prefactor * np.exp(-activation_energy / (8.314 * temperature))
```

## Sources

- Atkins and de Paula (2010), Physical Chemistry, 9th ed., Oxford University Press
