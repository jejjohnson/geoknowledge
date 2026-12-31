# shaking_amplified_by_resonance

Also called: resonance curve, dynamic magnification, driven damped oscillator.

Taught in: maths (chapter 11).

A seed: a course teaches it, and no sentence uses it yet.

Lives: in memory.

Verb: `simulation`.
Rung: primitive.
Layer: general.

How far a thing that sways at its own rhythm moves when it is shaken at another, over how far a steady push of the same size would move it: near one when shaken slowly, many times that when the two rhythms meet, and near nothing when shaken fast.

## What the name hides

That the thing has one rhythm, where a tall building has several, whose own rhythms come from its masses and springs.
That the shaking is one steady note that has gone on long enough to build the motion up, about one over the damping in cycles: the 1985 lake bed shook Mexico City that long, and most earthquakes do not.
That it stays springy, where a building that cracks grows slacker and its rhythm slows, towards the shaking or away from it.

## In maths

```text
M = 1 / √((1 − r²)² + (2 ζ r)²) with r = f / f₀
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `shaking_frequency` | ({frequency}) | `Hz` |
| input | `natural_frequency` | scalar | `Hz` |
| input | `damping_ratio` | scalar | `1` |
| output | `magnification` | ({frequency}) | `1` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `how_much_a_rhythm_is_magnified` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `8*n` | derived: one ratio, its powers and a root for each frequency |
| memory | `n` | derived: one number for each frequency |
| accuracy | `0.0` | illustrative |

## In GeoStack

Searched for and not found.
Searched: "resonan", "damping ratio": no function computes this.

## Other notations

```tex
\rEst{r_i} = \rIn{f_i} / \rIn{f_0}
\rOut{M_i} = \frac{1}{\sqrt{(1 - \rEst{r_i}^2)^2 + (2 \rIn{\zeta} \rEst{r_i})^2}}
```

```numpy
# r = f / f₀
ratio = shaking_frequency / natural_frequency
# M = 1 / √((1 − r²)² + (2 ζ r)²)
magnification = 1.0 / np.sqrt((1.0 - ratio**2) ** 2 + (2.0 * damping_ratio * ratio) ** 2)
```

```jax
def shaking_amplified_by_resonance(
    shaking_frequency: Float[Array, "frequency"],
    natural_frequency: Float[Array, ""],
    damping_ratio: Float[Array, ""],
) -> Float[Array, "frequency"]:
    # r = f / f₀
    ratio = shaking_frequency / natural_frequency
    # M = 1 / √((1 − r²)² + (2 ζ r)²)
    magnification = 1.0 / jnp.sqrt((1.0 - ratio**2) ** 2 + (2.0 * damping_ratio * ratio) ** 2)
    return magnification
```

```rust
fn shaking_amplified_by_resonance(
    shaking_frequency: ArrayView1<f64>,
    natural_frequency: f64,
    damping_ratio: f64,
) -> Array1<f64> {
    shaking_frequency.mapv(|f| {
        // r = f / f₀
        let ratio = f / natural_frequency;
        // M = 1 / √((1 − r²)² + (2 ζ r)²)
        1.0 / ((1.0 - ratio * ratio).powi(2) + (2.0 * damping_ratio * ratio).powi(2)).sqrt()
    })
}
```

## Principles it rests on

- `dynamical_balance`: A diagnostic relation between fields, such as geostrophy, holds only where the terms it drops are small, and fails where its leading term vanishes.
- `dimensionless_scaling`: When an outcome depends on several quantities only through their ratio, the ratio is the variable to fit on, and data from different conditions line up along it.

## Sources

- Flores, Novaro and Seligman (1987), Possible resonance effect in the distribution of earthquake damage in Mexico City, Nature 326, 783-785, [doi:10.1038/326783a0](https://doi.org/10.1038/326783a0)
- Seed, Romo, Sun and Jaime (1988), The Mexico Earthquake of September 19, 1985: relationships between soil conditions and earthquake ground motions, Earthquake Spectra 4, 687-729, [doi:10.1193/1.1585498](https://doi.org/10.1193/1.1585498)

Last looked up on 2026-12-30.
