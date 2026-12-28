# model_trajectory

Taught in: operators (chapter 7), numerical methods (chapter 20).

Verb: `forecast`, a kind of `simulation`.
Rung: model.
Layer: general.

The states a dynamical model passes through when started from a given initial state.

## What the name hides

What one step of the model is made of, which decides three things.
The step size has a limit set by the stencil, and past it the trajectory grows without bound.
The scheme has errors of its own that act like physics nobody asked for: first-order upwind advection adds a diffusivity of half the speed times the cell size.
And the boundary decides the budget: a domain that wraps around keeps what should have left.

## In maths

```text
x_t = f(x_{t−1}) for t = 1, …, T − 1;  X = (x₀, x₁, …, x_{T−1})
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `initial_state` | (cell) | `{value}` |
| output | `trajectory` | (time, cell) | `{value}` |

## What it can answer

Nothing on its own: it is a step inside other methods.

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `T*F*N` | illustrative |
| memory | `T*N` | illustrative |

## Where it is used

A step of [`variational_assimilation`](variational_assimilation.md).

## In GeoStack

**jejjohnson/sesmax** (GeoModels), read.
- [`BarotropicQG`](https://github.com/jejjohnson/sesmax/blob/5eb38fdfed023e23216b7b7e1d4254c8ded9eb8e/packages/sesmax-ocean/src/sesmax_ocean/_src/qg/barotropic.py#L183) in `packages/sesmax-ocean/src/sesmax_ocean/_src/qg/barotropic.py`

How the code differs from this entry:
This is one model the trajectory can be run with, the quasi-geostrophic one, not the rollout.

**jejjohnson/vardax** (GeoML), read.
- [`rollout`](https://github.com/jejjohnson/vardax/blob/1b3e9be72a32fc7aa85dbe2fe88d3546abe651dd/src/vardax/_src/models/_rollout.py#L101) in `src/vardax/_src/models/_rollout.py`

How the code differs from this entry:
It steps any model that offers step(state, dt), with optional checkpointing to bound memory.

## Other notations

```tex
\rEst{\vect{x}_t} = \rExt{f}(\rEst{\vect{x}_{t-1}}), \text{ for } t = 1, \ldots, \rPar{T} - 1
\rOut{\mat{X}} = (\rIn{\vect{x}_0}, \rEst{\vect{x}_1}, \ldots, \rEst{\vect{x}_{T-1}})
```

```jax
def model_trajectory(
    initial_state: Float[Array, "cell"], *, step: Callable, steps: int
) -> Float[Array, "time cell"]:
    def advance(state, _):
        # x_t = f(x_{t−1})
        following = step(state)
        return following, state

    # X = (x₀, x₁, …, x_{T−1}): each state before its step
    _, trajectory = jax.lax.scan(advance, initial_state, None, length=steps)
    return trajectory
```

```rust
fn model_trajectory(
    initial_state: ArrayView1<f64>,
    step: impl Fn(ArrayView1<f64>) -> Array1<f64>,
    steps: usize,
) -> Array2<f64> {
    let mut trajectory = Array2::<f64>::zeros((steps, initial_state.len()));
    let mut state = initial_state.to_owned();
    // X = (x₀, x₁, …, x_{T−1}), with x_t = f(x_{t−1})
    for t in 0..steps {
        trajectory.row_mut(t).assign(&state);
        state = step(state.view());
    }
    trajectory
}
```

## Sources

- Courant, Friedrichs and Lewy (1928), Über die partiellen Differenzengleichungen der mathematischen Physik, Mathematische Annalen 100, 32–74, [doi:10.1007/BF01448839](https://doi.org/10.1007/BF01448839) (the limit on the step size)
- Smolarkiewicz (1983), A Simple Positive Definite Advection Scheme with Small Implicit Diffusion, Monthly Weather Review 111, 479–486, [doi:10.1175/1520-0493(1983)111<0479:ASPDAS>2.0.CO;2](https://doi.org/10.1175/1520-0493%281983%29111%3C0479%3AASPDAS%3E2.0.CO%3B2) (the diffusion an advection scheme adds)
