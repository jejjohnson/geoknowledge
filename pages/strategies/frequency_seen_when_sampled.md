# frequency_seen_when_sampled

Also called: aliasing, alias frequency, stroboscope effect.

Taught in: maths (chapter 5).

A seed: a course teaches it, and no sentence uses it yet.

Lives: in memory.

Verb: `observe`, a kind of `transformation`.
Rung: primitive.
Layer: general.

The rhythm a repeating signal seems to have when it is looked at only once in a while: its true one less the nearest whole number of cycles per look, which is nothing at all when a look comes round after a whole number of cycles.

## What the name hides

That zero means the signal looks steady, not that it is seen: a tank that vents an hour in six and is looked at every 24 hours is caught every day or never, and which of the two depends on the hour it started.
That the looks are evenly spaced, where a cloud that hides some of them, or an orbit whose hour drifts, breaks the pattern and helps.
A result below zero is a rhythm that seems to run backwards.
A signal that is not one smooth wave has faster ones inside it, each with an alias of its own.

## In maths

```text
f_seen = f − round(f Δt) / Δt
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `true_frequency` | scalar | `Hz` |
| input | `sampling_interval` | scalar | `s` |
| output | `seen_frequency` | scalar | `Hz` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `slow_rhythm_a_sampler_mistakes_it_for` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `1` | derived: one evaluation of a closed form |
| memory | `1` | derived: one number |
| accuracy | `0.0` | illustrative |

## In GeoStack

Searched for and not found.
Searched: "folded frequency", "aliased frequency", "apparent frequency": no function computes this.

## Other notations

```tex
\rOut{f_\text{seen}} = \rIn{f} - \frac{\text{round}(\rIn{f} \rIn{\Delta t})}{\rIn{\Delta t}}
```

```numpy
# the whole cycles nearest to one look, which the looks cannot tell from none
whole = np.round(true_frequency * sampling_interval)
# f_seen = f − round(f Δt) / Δt
seen_frequency = true_frequency - whole / sampling_interval
```

```jax
def frequency_seen_when_sampled(
    true_frequency: Float[Array, ""],
    sampling_interval: Float[Array, ""],
) -> Float[Array, ""]:
    # the whole cycles nearest to one look, which the looks cannot tell from none
    whole = jnp.round(true_frequency * sampling_interval)
    # f_seen = f − round(f Δt) / Δt
    seen_frequency = true_frequency - whole / sampling_interval
    return seen_frequency
```

```rust
fn frequency_seen_when_sampled(true_frequency: f64, sampling_interval: f64) -> f64 {
    // the whole cycles nearest to one look, which the looks cannot tell from none
    let whole = (true_frequency * sampling_interval).round_ties_even();
    // f_seen = f − round(f Δt) / Δt
    true_frequency - whole / sampling_interval
}
```

## Principles it rests on

- `sampling_adequacy`: A result computed from the sampled part of a field says nothing about the part that was not sampled.

## Sources

- Shannon (1949), Communication in the presence of noise, Proceedings of the IRE 37, 10-21, [doi:10.1109/JRPROC.1949.232969](https://doi.org/10.1109/JRPROC.1949.232969)

Last looked up on 2026-12-30.
