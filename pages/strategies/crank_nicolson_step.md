# crank_nicolson_step

Also called: Crank–Nicolson scheme, trapezoidal rule in time.

Taught in: maths (chapter 14).

A seed: a course teaches it, and no sentence uses it yet.

Lives: in memory.

Sits at: model solve (model stack, execute tier), step implicit.

Verb: `forecast`, a kind of `simulation`.
Rung: algorithm.
Layer: general.

Advance a state by one step using the average of its rates of change at the start and at the end of the step, which means solving a system at every step.

## What the name hides

That it is stable at any step for diffusion, and that stable is not smooth: past a long step the fastest motions hardly fade and change sign at every step, so a sharp front rings where backward Euler would blur it.
The solve is the cost, as for backward Euler, and buys an error that falls with the square of the step.

## Steps

The name stands for these steps, joined by `then`.

|  | Step | Verb | What it does |
| --- | --- | --- | --- |
| 1 | [`explicit_euler_step`](explicit_euler_step.md) | `forecast` | Advance a state by one step using its rate of change now. |
| 2 | [`implicit_euler_step`](implicit_euler_step.md) | `forecast` | Advance a state by one step using its rate of change at the end of the step, which means solving a system at every step. |

## In maths

```text
(I − ½ Δt L) x_{t+1} = (I + ½ Δt L) x_t for a linear tendency f = L: half a step of forward Euler, then half a step of backward Euler
```

## Contract

The contract `one_step_of_a_state`, shared with [`explicit_euler_step`](explicit_euler_step.md), [`fourier_neural_operator`](fourier_neural_operator.md), [`implicit_euler_step`](implicit_euler_step.md), [`parallel_newton_integration`](parallel_newton_integration.md), [`runge_kutta_step`](runge_kutta_step.md).

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `state` | ({element}) | `{value}` |
| output | `next_state` | ({element}) | `{value}` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `stable_at_any_step` | none |
| `point_value` | `second_order_in_the_step` | none |
| `point_value` | `state_after_the_steps` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `30*K*T*N` | illustrative |
| memory | `5*N` | derived: the half-step state, and the solution, residual, search direction and operator product of the iterative solve, N numbers each |
| accuracy | `h**2` | cited: Hairer and Wanner (1996), Solving Ordinary Differential Equations II, 2nd ed.: the trapezoidal rule has order 2, so the error after a fixed time falls like h² |

## In GeoStack

Searched for and not found.
Searched: The source of every stack library cloned here, by grep for crank, nicolson, semi-implicit, trapezoidal, and implicit beside midpoint.
The trapezoidal hits are integrals of samples, not steps in time.
The nearest is integrix's `IMEX_SSP2` (src/integrix/_src/march/_imex.py, line 36), read here: a second-order step whose implicit part is solved in two stages, with other weights than the average of the two ends.

## Other notations

```tex
\rEst{\vect{x}_{t+1/2}} = (\mat{I} + \tfrac{1}{2} \rPar{\Delta t} \rExt{\mat{L}}) \rIn{\vect{x}_t}
(\mat{I} - \tfrac{1}{2} \rPar{\Delta t} \rExt{\mat{L}}) \rOut{\vect{x}_{t+1}} = \rEst{\vect{x}_{t+1/2}}
```

```jax
def crank_nicolson_step(
    state: Float[Array, "element"], *, operator: Callable, step: float
) -> Float[Array, "element"]:
    # x_{t+1/2} = (I + ½ Δt L) x_t, by the rate at the start
    halfway = explicit_euler_step(state, tendency=operator, step=0.5 * step)
    # (I − ½ Δt L) x_{t+1} = x_{t+1/2}, by the rate at the end
    next_state = implicit_euler_step(halfway, operator=operator, step=0.5 * step)
    return next_state
```

```rust
fn crank_nicolson_step(
    state: ArrayView1<f64>,
    operator: impl Fn(ArrayView1<f64>) -> Array1<f64>,
    step: f64,
    rtol: f64,
    max_steps: usize,
) -> Array1<f64> {
    // x_{t+1/2} = (I + ½ Δt L) x_t, by the rate at the start
    let halfway = explicit_euler_step(state, &operator, 0.5 * step);
    // (I − ½ Δt L) x_{t+1} = x_{t+1/2}, by the rate at the end
    implicit_euler_step(halfway.view(), &operator, 0.5 * step, rtol, max_steps)
}
```

## Sources

- Crank and Nicolson (1947), A practical method for numerical evaluation of solutions of partial differential equations of the heat-conduction type, Mathematical Proceedings of the Cambridge Philosophical Society 43, 50–67, [doi:10.1017/S0305004100023197](https://doi.org/10.1017/S0305004100023197)
- Østerby (2003), Five Ways of Reducing the Crank–Nicolson Oscillations, BIT Numerical Mathematics 43, 811–822, [doi:10.1023/B:BITN.0000009942.00540.94](https://doi.org/10.1023/B%3ABITN.0000009942.00540.94)
