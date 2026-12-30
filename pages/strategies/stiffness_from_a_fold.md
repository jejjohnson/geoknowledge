# stiffness_from_a_fold

Also called: buckle folding, Biot-Ramberg wavelength, viscosity contrast of a fold.

Taught in: maths (chapter 3).

A seed: a course teaches it, and no sentence uses it yet.

Lives: in memory.

Verb: `retrieve`, a kind of `inversion`.
Rung: primitive.
Layer: domain.

How many times stiffer a folded bed was than the rock round it, from the length of its folds and its thickness: the fold that grew fastest is the one still seen, and its length goes as the cube root of the contrast.

## What the name hides

That the length enters cubed, so one misread by a tenth moves the answer by a third.
That both rocks flowed like thick syrup, at a rate in step with the stress, where rock flows faster than that and folds shorter.
That the bed is as thick now as when it folded, though it thickens first when the contrast is small: below about fifty the length says little.
And that the fold is one bed alone in a wide mass of soft rock, not one of a stack.

## In maths

```text
λ = 2π h (η₁ / 6η₂)^(1/3), so η₁/η₂ = 6 (λ / 2π h)³
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `fold_wavelength` | scalar | `m` |
| input | `bed_thickness` | scalar | `m` |
| output | `stiffness_ratio` | scalar | `1` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `how_much_stiffer_a_bed_was` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `1` | derived: one evaluation of a closed form |
| memory | `1` | derived: one number |
| accuracy | `0.0` | illustrative |

## In GeoStack

Searched for and not found.
Searched: grep -rniE "buckl|folding|viscosity.(ratio|contrast)": no function computes this.

## Other notations

```tex
\rIn{\lambda} = 2 \pi \rIn{h} \left( \frac{\rOut{r}}{6} \right)^{1/3}, \text{ so } \rOut{r} = 6 \left( \frac{\rIn{\lambda}}{2 \pi \rIn{h}} \right)^3
```

```numpy
# r = 6 (λ / 2π h)³
stiffness_ratio = 6.0 * (fold_wavelength / (2.0 * np.pi * bed_thickness)) ** 3
```

```jax
def stiffness_from_a_fold(
    fold_wavelength: Float[Array, ""],
    bed_thickness: Float[Array, ""],
) -> Float[Array, ""]:
    # r = 6 (λ / 2π h)³
    stiffness_ratio = 6.0 * (fold_wavelength / (2.0 * jnp.pi * bed_thickness)) ** 3
    return stiffness_ratio
```

```rust
fn stiffness_from_a_fold(fold_wavelength: f64, bed_thickness: f64) -> f64 {
    // r = 6 (λ / 2π h)³
    6.0 * (fold_wavelength / (2.0 * std::f64::consts::PI * bed_thickness)).powi(3)
}
```

## Principles it rests on

- `hot_rock_flows_when_given_time`: Hot rock under a steady load creeps like a very thick liquid, so the same rock that breaks in an earthquake flows over thousands of years.
- `error_propagation`: The error of a product is dominated by its least certain factor.

## Sources

- Biot (1961), Theory of folding of stratified viscoelastic media and its implications in tectonics and orogenesis, Geological Society of America Bulletin 72, 1595-1620, [doi:10.1130/0016-7606(1961)72[1595:TOFOSV]2.0.CO;2](https://doi.org/10.1130/0016-7606%281961%2972%5B1595%3ATOFOSV%5D2.0.CO%3B2)

Last looked up on 2026-12-30.
