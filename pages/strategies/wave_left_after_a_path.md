# wave_left_after_a_path

Also called: seismic attenuation, quality factor Q, anelastic damping.

Taught in: maths (chapter 5).

A seed: a course teaches it, and no sentence uses it yet.

Lives: in memory.

Verb: `observe`, a kind of `transformation`.
Rung: primitive.
Layer: general.

The share of a wave's height left at each frequency after a path through a medium that absorbs it: each cycle loses the same share, so a high note, with more cycles on the way, dies first.

## What the name hides

That only absorption is counted: a wave from a small source also thins as it spreads, which takes the same share from every frequency, and rock that scatters it looks like rock that absorbs it.
That the quality factor is the same at every frequency, near enough in the crust below a few hertz and not above.
That one path has one factor, where the first few hundred metres under a station can take more than the hundred kilometres before them.

## In maths

```text
A(f) / A₀(f) = exp(−π f x / (Q v)), the imaginary part of the wavenumber being π f / (Q v)
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `frequency` | ({frequency}) | `Hz` |
| input | `distance` | scalar | `m` |
| input | `wave_speed` | scalar | `m s-1` |
| input | `quality_factor` | scalar | `1` |
| output | `height_left` | ({frequency}) | `1` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `share_of_a_wave_that_survives` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `n` | derived: one exponential for each frequency |
| memory | `n` | derived: one share for each frequency |
| accuracy | `0.0` | illustrative |

## In GeoStack

Searched for and not found.
Searched: "quality factor", "seismic", "anelastic": no function computes this.

## Other notations

```tex
\rOut{a_i} = \exp\left( -\frac{\pi \rIn{f_i} \rIn{x}}{\rIn{Q} \rIn{v}} \right)
```

```numpy
# π / (Q v) for each hertz and metre, the wavenumber's imaginary part
loss = np.pi * frequency / (quality_factor * wave_speed)
# a = exp(−π f x / (Q v))
height_left = np.exp(-loss * distance)
```

```jax
def wave_left_after_a_path(
    frequency: Float[Array, "frequency"],
    distance: Float[Array, ""],
    wave_speed: Float[Array, ""],
    quality_factor: Float[Array, ""],
) -> Float[Array, "frequency"]:
    # π / (Q v) for each hertz and metre, the wavenumber's imaginary part
    loss = jnp.pi * frequency / (quality_factor * wave_speed)
    # a = exp(−π f x / (Q v))
    height_left = jnp.exp(-loss * distance)
    return height_left
```

```rust
fn wave_left_after_a_path(
    frequency: ArrayView1<f64>,
    distance: f64,
    wave_speed: f64,
    quality_factor: f64,
) -> Array1<f64> {
    // a = exp(−π f x / (Q v)), the wavenumber's imaginary part being π f / (Q v)
    let loss = std::f64::consts::PI / (quality_factor * wave_speed);
    frequency.mapv(|f| (-loss * f * distance).exp())
}
```

## Principles it rests on

- `units_bookkeeping`: Two fields can only be combined when their units agree, and a conversion carries its own assumptions.

## Sources

- Knopoff (1964), Q, Reviews of Geophysics 2, 625-660, [doi:10.1029/RG002i004p00625](https://doi.org/10.1029/RG002i004p00625)

Last looked up on 2026-12-30.
