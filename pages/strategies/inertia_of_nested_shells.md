# inertia_of_nested_shells

Also called: moment of inertia factor, moment of inertia of a layered planet.

Taught in: maths (chapter 7).

A seed: a course teaches it, and no sentence uses it yet.

Lives: in memory.

Verb: `integrate`, a kind of `accumulation`.
Rung: algorithm.
Layer: general.

The moment of inertia of a ball made of shells of known density, over its mass times its radius squared: 0.4 when it is the same all through, and less the more of its mass lies near the middle.

## What the name hides

That one number cannot say where the heavy part begins: a small dense core and a larger, lighter one give the same answer, so it rules models out and does not settle on one.
That each shell has one density and the ball is round, where the Earth spins and bulges.
The radii are in order from the centre outwards, the first one zero for a solid ball, and there is one more radius than there are densities.

## In maths

```text
I / (M R²) = (2/5) Σ_l ρ_l (r_{l+1}⁵ − r_l⁵) / (R² Σ_l ρ_l (r_{l+1}³ − r_l³))
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `radius` | (level) | `m` |
| input | `shell_density` | (layer) | `kg m-3` |
| output | `inertia_factor` | scalar | `1` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `how_mass_sits_inside_a_ball` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `8*L` | derived: two powers, two differences and two products for each shell |
| memory | `2*L` | derived: two differences for each shell |
| accuracy | `0.0` | illustrative |

## In GeoStack

Searched for and not found.
Searched: "moment of inertia", "spherical shell": no function computes this.

## Other notations

```tex
\rEst{x_l} = \rIn{r_l} / \rEst{R}, \text{ } \rOut{f} = \frac{2}{5} \frac{\sum_l \rIn{\rho_l} (\rEst{x_{l+1}}^5 - \rEst{x_l}^5)}{\sum_l \rIn{\rho_l} (\rEst{x_{l+1}}^3 - \rEst{x_l}^3)}
```

```numpy
# radii as shares of the outer one: a planet's r⁵ overflows single precision
share = radius / radius[-1]
# M = (4π/3) R³ Σ ρ Δ(x³) and I = (8π/15) R⁵ Σ ρ Δ(x⁵), over M R²
mass = (shell_density * np.diff(share**3)).sum()
inertia = 0.4 * (shell_density * np.diff(share**5)).sum()
inertia_factor = inertia / mass
```

```jax
def inertia_of_nested_shells(
    radius: Float[Array, "level"],
    shell_density: Float[Array, "layer"],
) -> Float[Array, ""]:
    # radii as shares of the outer one: a planet's r⁵ overflows single precision
    share = radius / radius[-1]
    # M = (4π/3) R³ Σ ρ Δ(x³) and I = (8π/15) R⁵ Σ ρ Δ(x⁵), over M R²
    mass = einx.dot("layer, layer ->", shell_density, jnp.diff(share**3))
    inertia = 0.4 * einx.dot("layer, layer ->", shell_density, jnp.diff(share**5))
    inertia_factor = inertia / mass
    return inertia_factor
```

```rust
fn inertia_of_nested_shells(radius: ArrayView1<f64>, shell_density: ArrayView1<f64>) -> f64 {
    // radii as shares x of the outer one, so no power of a planet's radius is taken
    let share = &radius / radius[radius.len() - 1];
    // M = (4π/3) R³ Σ ρ Δ(x³) and I = (8π/15) R⁵ Σ ρ Δ(x⁵), over M R²
    let shells = |power: i32| -> f64 {
        (0..shell_density.len())
            .map(|l| shell_density[l] * (share[l + 1].powi(power) - share[l].powi(power)))
            .sum()
    };
    0.4 * shells(5) / shells(3)
}
```

## Principles it rests on

- `units_bookkeeping`: Two fields can only be combined when their units agree, and a conversion carries its own assumptions.
- `non_uniqueness`: Different causes can produce the same observation, so an inversion needs prior information to choose.

## Sources

- Williams (1994), Contributions to the Earth's obliquity rate, precession, and nutation, The Astronomical Journal 108, 711-724, [doi:10.1086/117108](https://doi.org/10.1086/117108) (the Earth's moment of inertia)
- Dziewonski and Anderson (1981), Preliminary reference Earth model, Physics of the Earth and Planetary Interiors 25, 297-356, [doi:10.1016/0031-9201(81)90046-7](https://doi.org/10.1016/0031-9201%2881%2990046-7) (its density with depth)

Last looked up on 2026-12-30.
