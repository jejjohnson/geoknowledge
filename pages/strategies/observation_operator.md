# observation_operator

Taught in: modelling (chapter 5).

Verb: `observe`, a kind of `transformation`.
Rung: primitive.
Layer: general.

What the instruments would have measured if the state were the model's.

## What the name hides

Everything the instrument does that the operator leaves out: its footprint, its averaging kernel, its bias.
A misfit then counts those as errors of the state.

## In maths

```text
ŷ = h(x)
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `state` | (cell) | `{value}` |
| output | `predicted` | (obs) | `{signal}` |

## What it can answer

Nothing on its own: it is a step inside other methods.

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `M` | illustrative |
| memory | `M` | illustrative |

## Where it is used

A step of [`iterative_least_squares`](iterative_least_squares.md), [`variational_assimilation`](variational_assimilation.md).

## In GeoStack

**jejjohnson/vardax** (GeoML), read.
- [`GridPointObs`](https://github.com/jejjohnson/vardax/blob/1b3e9be72a32fc7aa85dbe2fe88d3546abe651dd/src/vardax/_src/obs_operators/point.py#L171) in `src/vardax/_src/obs_operators/point.py`
- [`InterpObs`](https://github.com/jejjohnson/vardax/blob/1b3e9be72a32fc7aa85dbe2fe88d3546abe651dd/src/vardax/_src/obs_operators/interp_obs.py#L18) in `src/vardax/_src/obs_operators/interp_obs.py`

## Other notations

```tex
\rOut{\hat{\vect{y}}} = \rExt{h}(\rIn{\vect{x}})
```

```numpy
predicted = obs_operator @ state
```

```jax
def observation_operator(
    state: Float[Array, "cell"], *, observe: Callable
) -> Float[Array, "obs"]:
    # ŷ = h(x)
    predicted = observe(state)
    return predicted
```

```rust
fn observation_operator(
    state: ArrayView1<f64>,
    observe: impl Fn(ArrayView1<f64>) -> Array1<f64>,
) -> Array1<f64> {
    // ŷ = h(x)
    observe(state)
}
```

## Sources

- Ide et al. (1997), Unified Notation for Data Assimilation: Operational, Sequential and Variational, Journal of the Meteorological Society of Japan 75, 181–189, [doi:10.2151/jmsj1965.75.1B_181](https://doi.org/10.2151/jmsj1965.75.1B_181)
- Rodgers and Connor (2003), Intercomparison of remote sounding instruments, Journal of Geophysical Research: Atmospheres 108, [doi:10.1029/2002JD002299](https://doi.org/10.1029/2002JD002299) (why the averaging kernel belongs in the comparison)
