# tries_until_almost_sure

Also called: number of visits to be confident of detection, at least one success.

Taught in: maths (chapter 3).

A seed: a course teaches it, and no sentence uses it yet.

Lives: in memory.

Verb: `estimation`.
Rung: primitive.
Layer: general.

How many tries it takes before at least one of them succeeds with a wanted confidence, when each succeeds with the same chance: the first count at which a run of nothing but failures is rare enough.

## What the name hides

That the tries know nothing of one another: a leak that stays off for a week makes seven daily looks worth little more than one.
That the chance is known, where three plumes in ten looks fits anything from about 7 to 65 in a hundred, and the count at the low end is ten times that at the high end.
The chance and the confidence are both between zero and one, neither included.

## In maths

```text
1 − (1 − p)^N ≥ c, so N = ⌈ln(1 − c) / ln(1 − p)⌉
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `chance` | scalar | `1` |
| input | `confidence` | scalar | `1` |
| output | `tries` | scalar | `1` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `looks_needed_to_be_almost_sure` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `1` | derived: one evaluation of a closed form |
| memory | `1` | derived: one number |
| accuracy | `0.0` | illustrative |

## In GeoStack

Searched for and not found.
Searched: grep -rniE "number.of.(visits|overpasses|revisits)|at.least.one.detection": no function computes this. plumax's population model takes the number of overpasses as given and fits the chance of a detection.

## Other notations

```tex
1 - (1 - \rIn{p})^{\rOut{N}} \geq \rIn{c}, \text{ so } \rOut{N} = \left\lceil \frac{\ln(1 - \rIn{c})}{\ln(1 - \rIn{p})} \right\rceil
```

```numpy
# N = ⌈ln(1 − c) / ln(1 − p)⌉
tries = np.ceil(np.log1p(-confidence) / np.log1p(-chance))
```

```jax
def tries_until_almost_sure(
    chance: Float[Array, ""],
    confidence: Float[Array, ""],
) -> Float[Array, ""]:
    # N = ⌈ln(1 − c) / ln(1 − p)⌉
    tries = jnp.ceil(jnp.log1p(-confidence) / jnp.log1p(-chance))
    return tries
```

```rust
fn tries_until_almost_sure(chance: f64, confidence: f64) -> f64 {
    // N = ⌈ln(1 − c) / ln(1 − p)⌉
    ((-confidence).ln_1p() / (-chance).ln_1p()).ceil()
}
```

## Sources

- Kéry (2002), Inferring the absence of a species: a case study of snakes, The Journal of Wildlife Management 66, 330-338, [doi:10.2307/3803165](https://doi.org/10.2307/3803165)

Last looked up on 2026-12-30.
