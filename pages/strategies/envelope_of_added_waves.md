# envelope_of_added_waves

Also called: wave groups, beats, sum of phasors.

Taught in: maths (chapter 5).

A seed: a course teaches it, and no sentence uses it yet.

Lives: in memory.

Verb: `aggregate`, a kind of `accumulation`.
Rung: primitive.
Layer: general.

The slowly changing height that the sum of several wave trains reaches at each moment: each train is an arrow turning at its own rate, and the height is the length of the arrows laid end to end.

## What the name hides

That the trains are steady and their heights add, as low waves do offshore, where waves near a beach steepen and change one another.
That it is the most the water could reach at that moment, which a crest has to come by to show.
That a few trains repeat exactly after a while and a real sea of many never does, so the lull before a set tells nothing about how long the next will be.
The slope of the height is undefined where the arrows cancel.

## In maths

```text
E(t) = |Σ_m a_m exp(i (2π f_m t + φ_m))|
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `amplitude` | ({wave}) | `{value}` |
| input | `frequency` | ({wave}) | `Hz` |
| input | `phase` | ({wave}) | `rad` |
| input | `time` | (time) | `s` |
| output | `envelope` | (time) | `{value}` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `height_of_a_group_of_waves` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `6*M*T` | derived: an angle, its cosine and sine and two sums for each wave at each moment |
| memory | `M*T` | derived: one angle for each wave at each moment |
| accuracy | `0.0` | illustrative |

## In GeoStack

Searched for and not found.
Searched: "wave group", "phasor", "hilbert transform": no function computes this.

## Other notations

```tex
\rEst{\theta_{km}} = 2 \pi \rIn{f_m} \rIn{t_k} + \rIn{\varphi_m}
\rOut{E_k} = \left| \sum_m \rIn{a_m} e^{i \rEst{\theta_{km}}} \right|
```

```numpy
# θ = 2π f t + φ, how far each arrow has turned
angle = 2.0 * np.pi * np.outer(time, frequency) + phase
# E = |Σ a e^{iθ}|, the length of the arrows laid end to end
envelope = np.abs(np.exp(1j * angle) @ amplitude)
```

```jax
def envelope_of_added_waves(
    amplitude: Float[Array, "wave"],
    frequency: Float[Array, "wave"],
    phase: Float[Array, "wave"],
    time: Float[Array, "time"],
) -> Float[Array, "time"]:
    # θ = 2π f t + φ, how far each arrow has turned
    angle = 2.0 * jnp.pi * time[:, None] * frequency + phase
    # E = |Σ a e^{iθ}|, the length of the arrows laid end to end
    along = einx.dot("time wave, wave -> time", jnp.cos(angle), amplitude)
    across = einx.dot("time wave, wave -> time", jnp.sin(angle), amplitude)
    envelope = jnp.hypot(along, across)
    return envelope
```

```rust
fn envelope_of_added_waves(
    amplitude: ArrayView1<f64>,
    frequency: ArrayView1<f64>,
    phase: ArrayView1<f64>,
    time: ArrayView1<f64>,
) -> Array1<f64> {
    time.mapv(|t| {
        let (mut along, mut across) = (0.0, 0.0);
        for m in 0..amplitude.len() {
            // θ = 2π f t + φ, how far each arrow has turned
            let angle = 2.0 * std::f64::consts::PI * frequency[m] * t + phase[m];
            along += amplitude[m] * angle.cos();
            across += amplitude[m] * angle.sin();
        }
        // E = |Σ a e^{iθ}|, the length of the arrows laid end to end
        f64::hypot(along, across)
    })
}
```

## Sources

- Longuet-Higgins (1984), Statistical properties of wave groups in a random sea state, Philosophical Transactions of the Royal Society of London A 312, 219-250, [doi:10.1098/rsta.1984.0061](https://doi.org/10.1098/rsta.1984.0061)

Last looked up on 2026-12-30.
