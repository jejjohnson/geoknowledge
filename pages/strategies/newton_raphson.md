# newton_raphson

Also called: Newton's method, root by repeated tangents.

Taught in: maths (chapter 6).

A seed: a course teaches it, and no sentence uses it yet.

Lives: in memory.

Verb: `solve`, a kind of `inversion`.
Rung: algorithm.
Layer: general.

Find where a function crosses zero from a guess and its slope: follow the tangent down to zero, start again from there, and near the root the number of right digits doubles with each step.

## What the name hides

That it needs a guess near enough: from a poor one, or past a place where the curve is flat, the tangent throws it far away, to another root or to none, and nothing here says so.
Checking that the function is near zero at the answer is the caller's job, and halving a range that holds the root is the slower way that cannot fail.
That the slope is known; and that where the curve only touches zero, the digits come one at a time.

## In maths

```text
x ← x − g(x) / g'(x), I times from x₀
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `guess` | scalar | `{value}` |
| output | `root` | scalar | `{value}` |

Settings: `steps` = `20`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `root_near_a_guess` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `2*I*F` | derived: the function and its slope, F operations each, at each of the I steps |
| memory | `1` | derived: one number |
| accuracy | `data_dependent` | data dependent |

## In GeoStack

Searched for and not found.
Searched: "newton raphson", "optx newton", "safeguarded newton": no function computes this.
Three libraries call optimistix's `Newton` for a root of their own (integrix, radtrax, sesmax), and none wraps it: the tangents are optimistix's.

## Other notations

```tex
\rExt{g}(\rOut{x_\star}) = 0, \text{ by } x \leftarrow x - \rExt{g}(x) / \rExt{g^{\prime}}(x), \text{ } \rPar{I} \text{ times from } x = \rIn{x_0}
```

```scipy
root = scipy.optimize.newton(function, guess, fprime=derivative, maxiter=steps)
```

```jax
def newton_raphson(
    guess: Float[Array, ""],
    *,
    function: Callable,
    derivative: Callable,
    steps: int = 20,
) -> Float[Array, ""]:
    def step(value, _):
        # x ← x − g(x) / g'(x)
        return value - function(value) / derivative(value), None

    root, _ = jax.lax.scan(step, guess, None, length=steps)
    return root
```

```rust
fn newton_raphson(
    guess: f64,
    function: impl Fn(f64) -> f64,
    derivative: impl Fn(f64) -> f64,
    steps: usize,
) -> f64 {
    // x ← x − g(x) / g'(x)
    (0..steps).fold(guess, |value, _| value - function(value) / derivative(value))
}
```

## Principles it rests on

- `linearisation`: A linear model of a nonlinear measurement holds only while the signal is small.

## Sources

- Ypma (1995), Historical development of the Newton-Raphson method, SIAM Review 37, 531-551, [doi:10.1137/1037125](https://doi.org/10.1137/1037125)

Last looked up on 2026-12-30.
