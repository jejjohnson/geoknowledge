# doubling_time

Also called: time to double, rule of seventy.

Taught in: maths (chapter 3).

A seed: a course teaches it, and no sentence uses it yet.

Lives: in memory.

Verb: `forecast`, a kind of `simulation`.
Rung: primitive.
Layer: general.

How many steps an amount takes to double when it grows by the same share at each: the log of two over the log of one plus the share, close to seventy over the growth in percent.

## What the name hides

That the share stays the same, which is the whole forecast: for the carbon dioxide above its level before industry it has doubled about every thirty years since industry began and need not go on.
That what grows by a steady share is the excess and not the total, so the level before it began has to be taken off first.
The answer goes as one over the share, so a rate wrong by a tenth moves the date by a tenth of the wait.
A share below zero answers with a time below zero: when it was twice as much.

## In maths

```text
C_{n+1} = (1 + r) C_n, so n = ln 2 / ln(1 + r)
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `growth_share` | scalar | `1` |
| output | `steps_to_double` | scalar | `1` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `steps_until_it_doubles` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `1` | derived: one evaluation of a closed form |
| memory | `1` | derived: one number |
| accuracy | `0.0` | illustrative |

## In GeoStack

Searched for and not found.
Searched: "doubling time": no function computes this.

## Other notations

```tex
(1 + \rIn{r})^{\rOut{n}} = 2, \text{ so } \rOut{n} = \frac{\ln 2}{\ln(1 + \rIn{r})}
```

```numpy
# n = ln 2 / ln(1 + r)
steps_to_double = np.log(2.0) / np.log1p(growth_share)
```

```jax
def doubling_time(
    growth_share: Float[Array, ""],
) -> Float[Array, ""]:
    # n = ln 2 / ln(1 + r)
    steps_to_double = jnp.log(2.0) / jnp.log1p(growth_share)
    return steps_to_double
```

```rust
fn doubling_time(growth_share: f64) -> f64 {
    // n = ln 2 / ln(1 + r)
    std::f64::consts::LN_2 / growth_share.ln_1p()
}
```

## Principles it rests on

- `error_propagation`: The error of a product is dominated by its least certain factor.

## Sources

- Hofmann, Butler and Tans (2009), A new look at atmospheric carbon dioxide, Atmospheric Environment 43, 2084-2086, [doi:10.1016/j.atmosenv.2008.12.028](https://doi.org/10.1016/j.atmosenv.2008.12.028)

Last looked up on 2026-12-30.
