# widest_scan_within_the_pixel_limit

Also called: widest allowed scan half-angle, scan width from the pixel-size requirement.

Lives: in memory.

Verb: `solve`, a kind of `inversion`.
Rung: algorithm.
Layer: domain.

The widest the mirror may sweep either side of straight down while every pixel stays within the width the instrument's requirement allows: halve the range of angles until the growth at the lower end is within the limit and the upper end is over it.

## What the name hides

That the growth across the track rises with the angle and never falls, which is what lets halving find the one crossing; a footprint set by the optics rather than by geometry does not behave this way.
That the answer is the lower end after the halvings, so it is at or inside the limit and never beyond it.
And that it says nothing about how long the wider scan takes to cover the sea, which is the other half of the trade.

## Steps

The name stands for these steps, joined by `then`.

|  | Step | Verb | What it does |
| --- | --- | --- | --- |
| 1 | [`whiskbroom_pixel_growth`](whiskbroom_pixel_growth.md) | `observe` | How many times wider across the track a scanning instrument's footprint is at an angle away from straight down than the footprint straight below it, on a spherical Earth. |

## In maths

```text
find θ* = max {θ ∈ [0, θ_max] : g(θ) ≤ g_limit} with g the across-track growth, which rises with θ; bisect, keeping the lower end within the limit and the upper end over it, and answer with the lower end after I halvings, so the width is never exceeded
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `limit` | scalar | `1` |
| output | `half_angle` | scalar | `rad` |

Settings: `largest_angle_rad` = `1.0471975511965976`, `halvings` = `40`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `residual_below_tolerance` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `9*I` | derived: one growth at the midpoint of each of the I halvings, eight operations each, and the choice of which end to move |
| memory | `3` | derived: the two ends of the range and the midpoint between them |
| accuracy | `1.0 / 2**I` | derived: each halving halves the share of the widest possible sweep that the answer is still known only to lie in |

## Where it is used

- `how_wide_the_mirror_may_sweep`, clause `widest_sweep_still_allowed`: admitted. It is in the plan selection chose.

## In GeoStack

Searched for and not found.
Searched: radiomax, radtrax, geophysix, functax, integrix, argminax, gaussx, gridax, diagnostix, tracerax, sesmax and plumax, for: bisect, and for swath, scan_width, half_angle and scan_angle.
The bisecting itself is optimistix's `Bisection`, which argminax, integrix, radtrax and gauss_flows all list; integrix bisects the worst subinterval of an integral and plumax a zero crossing of the wind.
Of the swath hits, radiomax has the angles of a swath and the growth at each, radtrax reads swath-geometry rasters, and the rest only mention a swath in a docstring.
Nothing solves either way for the widest angle that a limit on the pixel allows.

## Other notations

```tex
\rOut{\theta^\star} = \max \{ \theta \in [0, \rPar{\theta_\text{max}}] : \rExt{g}(\theta) \le \rIn{g_\text{limit}} \}
\text{at each halving, } \theta_\text{mid} = \tfrac{1}{2}(\theta_\text{lo} + \theta_\text{hi}), \text{ and } \theta_\text{lo} \leftarrow \theta_\text{mid} \text{ if } \rExt{g}(\theta_\text{mid}) \le \rIn{g_\text{limit}}, \text{ else } \theta_\text{hi} \leftarrow \theta_\text{mid}, \text{ repeated } \rPar{I} \text{ times}
```

```numpy
low, high = 0.0, largest_angle_rad
for _ in range(halvings):
    middle = 0.5 * (low + high)
    within = whiskbroom_pixel_growth(np.array(middle)) <= limit
    low, high = (middle, high) if within else (low, middle)
half_angle = low
```

```jax
def widest_scan_within_the_pixel_limit(
    limit: Float[Array, ""],
    *,
    largest_angle_rad: float = 1.0471975511965976,
    halvings: int = 40,
) -> Float[Array, ""]:
    def halve(ends, _):
        low, high = ends
        middle = 0.5 * (low + high)
        # the growth rises with the angle, so one crossing, and the lower end keeps it
        within = whiskbroom_pixel_growth(middle) <= limit
        return (jnp.where(within, middle, low), jnp.where(within, high, middle)), None

    start = (jnp.zeros_like(limit), jnp.full_like(limit, largest_angle_rad))
    # θ* is the lower end after the halvings, so the limit is never exceeded
    (half_angle, _), _ = jax.lax.scan(halve, start, None, length=halvings)
    return half_angle
```

```rust
fn widest_scan_within_the_pixel_limit(limit: f64, largest_angle_rad: f64, halvings: usize) -> f64 {
    let (mut low, mut high) = (0.0, largest_angle_rad);
    for _ in 0..halvings {
        let middle = 0.5 * (low + high);
        // the growth rises with the angle, so one crossing, and the lower end keeps it
        if whiskbroom_pixel_growth(middle) <= limit { low = middle } else { high = middle }
    }
    low
}
```

## What would retire it

a footprint whose width away from nadir is set by the optics' blur rather than by the geometry, so that it no longer rises with the angle, or an instrument that steers each pixel rather than sweeping through one range of angles.

## Sources

- Press, Teukolsky, Vetterling and Flannery (1992), Numerical Recipes in C, 2nd ed., Cambridge University Press, section 9.1 (bisection on a function that crosses once, and the range it leaves the answer in)

Last looked up on 2026-12-29.
