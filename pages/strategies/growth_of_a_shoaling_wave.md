# growth_of_a_shoaling_wave

Also called: shoaling coefficient, wave shoaling.

Taught in: maths (chapter 5).

A seed: a course teaches it, and no sentence uses it yet.

Lives: in memory.

Verb: `flow`.
Rung: primitive.
Layer: general.

How high a swell stands over water of some depth compared with how high it stood in deep water: its energy goes on arriving at the same rate while it travels ever more slowly, so it piles up.

## What the name hides

That the wavelength is the one at this depth, not offshore: it shortens on the way in, and has to be found from the period with the dispersion relation first.
That the crests come straight in, where a canyon such as Nazaré's bends them and focuses them on one place, which this leaves out.
That nothing is lost to the bottom and the wave has not broken: it breaks when it is about 0.8 of the depth high.
In between it first shrinks a little, by up to 9 %, before it grows.

## In maths

```text
K = 1 / √(tanh(k h) (1 + 2 k h / sinh(2 k h))) with k = 2π / λ
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `local_wavelength` | scalar | `m` |
| input | `water_depth` | scalar | `m` |
| output | `growth` | scalar | `1` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `height_over_its_deep_water_height` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `1` | derived: one evaluation of a closed form |
| memory | `1` | derived: one number |
| accuracy | `0.0` | illustrative |

## In GeoStack

Searched for and not found.
Searched: grep -rniE "shoal|green.s.law|group.(speed|velocity)": no function computes this.

## Other notations

```tex
\rEst{k} = 2 \pi / \rIn{\lambda}
\rOut{K} = \left[ \tanh(\rEst{k} \rIn{h}) \left( 1 + \frac{2 \rEst{k} \rIn{h}}{\sinh(2 \rEst{k} \rIn{h})} \right) \right]^{-1/2}
```

```numpy
# k h, the depth in wavelengths
scaled = 2.0 * np.pi / local_wavelength * water_depth
# 1 + 2 k h / sinh(2 k h), twice the speed of the energy over that of the crest;
# sinh by its falling exponentials, since it overflows in deep water
energy = 1.0 + 4.0 * scaled * np.exp(-2.0 * scaled) / -np.expm1(-4.0 * scaled)
# K = 1 / √(tanh(k h) (…))
growth = 1.0 / np.sqrt(np.tanh(scaled) * energy)
```

```jax
def growth_of_a_shoaling_wave(
    local_wavelength: Float[Array, ""],
    water_depth: Float[Array, ""],
) -> Float[Array, ""]:
    # k h, the depth in wavelengths
    scaled = 2.0 * jnp.pi / local_wavelength * water_depth
    # 1 + 2 k h / sinh(2 k h), twice the speed of the energy over that of the crest;
    # sinh by its falling exponentials, since it overflows in deep water
    energy = 1.0 + 4.0 * scaled * jnp.exp(-2.0 * scaled) / -jnp.expm1(-4.0 * scaled)
    # K = 1 / √(tanh(k h) (…))
    growth = 1.0 / jnp.sqrt(jnp.tanh(scaled) * energy)
    return growth
```

```rust
fn growth_of_a_shoaling_wave(local_wavelength: f64, water_depth: f64) -> f64 {
    // k h, the depth in wavelengths
    let scaled = 2.0 * std::f64::consts::PI / local_wavelength * water_depth;
    // 1 + 2 k h / sinh(2 k h), twice the speed of the energy over that of the crest
    let energy = 1.0 + 4.0 * scaled * (-2.0 * scaled).exp() / -(-4.0 * scaled).exp_m1();
    // K = 1 / √(tanh(k h) (…))
    1.0 / (scaled.tanh() * energy).sqrt()
}
```

## Principles it rests on

- `what_enters_less_what_leaves`: What a store holds changes only by what enters and what leaves, so a count that does not close has missed a flow or measured one badly.
- `dynamical_balance`: A diagnostic relation between fields, such as geostrophy, holds only where the terms it drops are small, and fails where its leading term vanishes.

## Sources

- Holthuijsen (2007), Waves in Oceanic and Coastal Waters, Cambridge University Press, [doi:10.1017/CBO9780511618536](https://doi.org/10.1017/CBO9780511618536) (linear wave theory in coastal waters)

Last looked up on 2026-12-30.
