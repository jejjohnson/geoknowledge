# bisection

Also called: interval halving, binary search for a root.

Taught in: maths (chapter 2).

A seed: a course teaches it, and no sentence uses it yet.

Lives: in memory.

Verb: `solve`, a kind of `inversion`.
Rung: algorithm.
Layer: general.

Find where a function crosses zero between two ends of opposite sign, by halving the range and keeping the half where the sign still changes.

## What the name hides

That the two ends have opposite signs, which has to be checked, and that the function is continuous between them: a jump through zero is reported as a root.
That it finds one root when there are several, and none where the curve only touches zero.
That each halving adds one binary digit however smooth the function is, so a method that uses the values as well as their signs needs fewer evaluations.
And that the gradient through the halvings is not the gradient of the root.

## In maths

```text
g(x*) = 0 with g(a) g(b) < 0: m = (a + b)/2 replaces the end whose sign it shares, I times over; x* is the middle of the last range
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `low` | scalar | `{value}` |
| input | `high` | scalar | `{value}` |
| output | `root` | scalar | `{value}` |

Settings: `halvings` = `50`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `root_within_a_range` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `I*F` | derived: one evaluation of the function, F operations, at the middle of each of the I ranges |
| memory | `4` | derived: the two ends of the range, its middle and the sign at the low end |
| accuracy | `1.0 / 2**(I + 1)` | derived: I halvings leave a range 1 / 2**I of the first one, and the root is at most half of that from its middle; a share of the first range |

## In GeoStack

**jejjohnson/gauss_flows** (Core), read.
- [`bisection_inverse`](https://github.com/jejjohnson/gauss_flows/blob/b8adab203da6a3d801409558bc086a8d66f8e3cc/packages/gauss-flows-maps/src/gauss_flows_maps/_src/utils.py#L9) in `packages/gauss-flows-maps/src/gauss_flows_maps/_src/utils.py`

How the code differs from this entry:
It solves f(x) = y for a function that rises, where the entry takes a sign change either way.
It widens a range that misses the root, and ends with one Newton step from the root so that the gradient is right.

## Other notations

```tex
\rExt{g}(\rOut{x_\star}) = 0, \text{ with } \rIn{a} \leq \rOut{x_\star} \leq \rIn{b} \text{ and } \rExt{g}(\rIn{a}) \rExt{g}(\rIn{b}) < 0
\text{at each of } \rPar{I} \text{ halvings, } m = \tfrac{1}{2}(a + b), \text{ and } a \leftarrow m \text{ if } \rExt{g}(m) \text{ has the sign of } \rExt{g}(a), \text{ else } b \leftarrow m
```

```scipy
root = scipy.optimize.bisect(function, low, high)
```

```jax
def bisection(
    low: Float[Array, ""],
    high: Float[Array, ""],
    *,
    function: Callable,
    halvings: int = 50,
) -> Float[Array, ""]:
    # the sign at the low end, which that end keeps throughout
    sign = jnp.sign(function(low))

    def halve(ends, _):
        low, high = ends
        middle = 0.5 * (low + high)
        same = jnp.sign(function(middle)) == sign
        return (jnp.where(same, middle, low), jnp.where(same, high, middle)), None

    (low, high), _ = jax.lax.scan(halve, (low, high), None, length=halvings)
    root = 0.5 * (low + high)
    return root
```

```rust
fn bisection(low: f64, high: f64, function: impl Fn(f64) -> f64, halvings: usize) -> f64 {
    let (mut low, mut high) = (low, high);
    // the sign at the low end, which that end keeps throughout
    let below = function(low) < 0.0;
    assert!(below != (function(high) < 0.0), "the two ends have the same sign");
    for _ in 0..halvings {
        let middle = 0.5 * (low + high);
        if (function(middle) < 0.0) == below { low = middle } else { high = middle }
    }
    0.5 * (low + high)
}
```

## Sources

- Press, Teukolsky, Vetterling and Flannery (1992), Numerical Recipes in C, 2nd ed., Cambridge University Press, section 9.1
- Brent (1971), An algorithm with guaranteed convergence for finding a zero of a function, The Computer Journal 14, 422–425, [doi:10.1093/comjnl/14.4.422](https://doi.org/10.1093/comjnl/14.4.422) (the usual faster choice, which falls back on halving)
