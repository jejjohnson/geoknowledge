# uplift_still_to_come

Also called: post-glacial rebound, glacial isostatic adjustment, relaxation of the mantle.

Taught in: maths (chapter 13).

A seed: a course teaches it, and no sentence uses it yet.

Lives: in memory.

Verb: `forecast`, a kind of `simulation`.
Rung: primitive.
Layer: domain.

How much the land has still to rise after its ice has gone, from how fast it rises now: the rate falls away with a fixed time, so what is left is the rate times that time, and it shrinks by the same share in every one of them.

## What the name hides

That one time stands for the whole rebound, where wide loads and narrow ones relax at different rates and the early rise was faster than one time allows.
That the time is known, about 4,000 to 5,000 years for Scandinavia, from old beaches with ages on them: the amount left goes straight with it.
That it never quite stops: the question of when needs a rate too small to care about.
The rate has to be the land's own, with the sea's rise added back when it was read off a tide gauge.

## In maths

```text
dw/dt = −w/τ, so w(t) = v₀ τ exp(−t / τ)
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `uplift_rate` | scalar | `{length}/{time}` |
| input | `relaxation_time` | scalar | `{time}` |
| input | `wait` | (time) | `{time}` |
| output | `uplift_left` | (time) | `{length}` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `rise_left_after_a_wait` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `T` | derived: one exponential for each wait |
| memory | `T` | derived: one height for each wait |
| accuracy | `0.0` | illustrative |

## In GeoStack

Searched for and not found.
Searched: "rebound", "glacial", "isosta": no function computes this.

## Other notations

```tex
\rOut{w_k} = \rIn{v_0} \rIn{\tau} e^{-\rIn{t_k} / \rIn{\tau}}
```

```numpy
# v₀ τ is what is left now, and it fades as exp(−t / τ)
uplift_left = uplift_rate * relaxation_time * np.exp(-wait / relaxation_time)
```

```jax
def uplift_still_to_come(
    uplift_rate: Float[Array, ""],
    relaxation_time: Float[Array, ""],
    wait: Float[Array, "time"],
) -> Float[Array, "time"]:
    # v₀ τ is what is left now, and it fades as exp(−t / τ)
    uplift_left = uplift_rate * relaxation_time * jnp.exp(-wait / relaxation_time)
    return uplift_left
```

```rust
fn uplift_still_to_come(
    uplift_rate: f64,
    relaxation_time: f64,
    wait: ArrayView1<f64>,
) -> Array1<f64> {
    // v₀ τ is what is left now, and it fades as exp(−t / τ)
    wait.mapv(|t| uplift_rate * relaxation_time * (-t / relaxation_time).exp())
}
```

## Principles it rests on

- `hot_rock_flows_when_given_time`: Hot rock under a steady load creeps like a very thick liquid, so the same rock that breaks in an earthquake flows over thousands of years.
- `a_floating_load_sinks_until_it_is_balanced`: A load floating on something denser sinks until it has pushed aside its own weight, so a high mountain needs a deep root, unless the plate under it is stiff enough to carry it.

## Sources

- Haskell (1935), The motion of a viscous fluid under a surface load, Physics 6, 265-269, [doi:10.1063/1.1745329](https://doi.org/10.1063/1.1745329)
- Mitrovica (1996), Haskell [1935] revisited, Journal of Geophysical Research 101, 555-569, [doi:10.1029/95JB03208](https://doi.org/10.1029/95JB03208)

Last looked up on 2026-12-30.
