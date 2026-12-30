# speed_of_a_surface_wave

Also called: phase speed of water waves, tsunami speed, dispersion relation.

Taught in: maths (chapter 5).

A seed: a course teaches it, and no sentence uses it yet.

Lives: in memory.

Verb: `flow`.
Rung: primitive.
Layer: general.

How fast the crest of a wave on water travels, from its length and the depth: the root of gravity times depth when the wave is long beside the depth, as a tsunami is, and set by its length alone when it is short.

## What the name hides

That the wave is low beside its length and the depth, so a breaking wave and a tsunami on the beach are outside it.
That the depth is even over a wavelength and no current carries the water.
That it is the speed of a crest, where the energy of a set of short waves travels at half of it: in deep water the swell arrives later than the crests say.
Surface tension, which rules ripples shorter than about two centimetres, is left out.

## In maths

```text
c = √((g λ / 2π) tanh(2π h / λ))
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `wavelength` | scalar | `m` |
| input | `water_depth` | scalar | `m` |
| output | `crest_speed` | scalar | `m s-1` |

Settings: `gravity` = `9.80665`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `speed_of_a_crest` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `1` | derived: one evaluation of a closed form |
| memory | `1` | derived: one number |
| accuracy | `0.0` | illustrative |

## In GeoStack

Searched for and not found.
Searched: "dispersion relation", "deep water", "airy wave": no function computes this.

## Other notations

```tex
\rOut{c} = \sqrt{\frac{\rCon{g} \rIn{\lambda}}{2 \pi} \tanh\left( \frac{2 \pi \rIn{h}}{\rIn{\lambda}} \right)}
```

```numpy
# k = 2π/λ
wavenumber = 2.0 * np.pi / wavelength
# c = √((g / k) tanh(k h))
crest_speed = np.sqrt(gravity / wavenumber * np.tanh(wavenumber * water_depth))
```

```jax
def speed_of_a_surface_wave(
    wavelength: Float[Array, ""],
    water_depth: Float[Array, ""],
    *,
    gravity: float = 9.80665,
) -> Float[Array, ""]:
    # k = 2π/λ
    wavenumber = 2.0 * jnp.pi / wavelength
    # c = √((g / k) tanh(k h))
    crest_speed = jnp.sqrt(gravity / wavenumber * jnp.tanh(wavenumber * water_depth))
    return crest_speed
```

```rust
fn speed_of_a_surface_wave(wavelength: f64, water_depth: f64, gravity: f64) -> f64 {
    // k = 2π/λ
    let wavenumber = 2.0 * std::f64::consts::PI / wavelength;
    // c = √((g / k) tanh(k h))
    (gravity / wavenumber * (wavenumber * water_depth).tanh()).sqrt()
}
```

## Principles it rests on

- `dynamical_balance`: A diagnostic relation between fields, such as geostrophy, holds only where the terms it drops are small, and fails where its leading term vanishes.
- `units_bookkeeping`: Two fields can only be combined when their units agree, and a conversion carries its own assumptions.

## Sources

- Holthuijsen (2007), Waves in Oceanic and Coastal Waters, Cambridge University Press, [doi:10.1017/CBO9780511618536](https://doi.org/10.1017/CBO9780511618536)

Last looked up on 2026-12-30.
