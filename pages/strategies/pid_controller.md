# pid_controller

Also called: PID control, three-term controller.

Taught in: physical engineering (chapter 20).

A seed: a course teaches it, and no sentence uses it yet.

Lives: in memory.

Verb: `decide`, a kind of `classification`.
Rung: primitive.
Layer: general.

An actuation from the error between what is wanted and what is measured: in proportion to the error, to its sum over time and to its rate of change.

## What the name hides

The three gains, which trade speed against overshoot and stability, and whose margins hold only for the plant they were tuned on.
That the derivative amplifies measurement noise, and that the integral winds up when the actuator saturates.

## In maths

```text
u(t) = K_p e(t) + K_i ∫₀ᵗ e dτ + K_d de/dt, sampled every Δt: the integral as the running sum Δt Σ_{s ≤ t} e_s and the derivative by centred differences (one-sided at the ends, as np.gradient)
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `error` | (time) | `{value}` |
| output | `actuation` | (time) | `{action}` |

Settings: `proportional_gain` = `1.0`, `integral_gain` = `0.1`, `derivative_gain` = `0.0`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `actuation_that_holds_a_setpoint` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `T` | illustrative |
| memory | `T` | illustrative |
| accuracy | `data_dependent` | data dependent |

## In GeoStack

Searched for and not found.
Searched: every GeoStack library at the pins of geostack f0bd6e7, for "pid", "controller", "proportional" and "setpoint".
The controllers found adapt a solver's step size (integrix's imex_stepsize_controller) or an ensemble's schedule (filterax's DataMisfitController); none controls a plant.

## Other notations

```tex
\rOut{u_t} = \rPar{K_p} \rIn{e_t} + \rPar{K_i} \rPar{\Delta t} \sum_{s \leq t} \rIn{e_s} + \rPar{K_d} \frac{\rIn{e_{t+1}} - \rIn{e_{t-1}}}{2 \rPar{\Delta t}}
```

```numpy
actuation = kp * error + ki * np.cumsum(error) * dt + kd * np.gradient(error, dt)
```

```jax
def pid_controller(
    error: Float[Array, "time"],
    *,
    proportional_gain: float = 1.0,
    integral_gain: float = 0.1,
    derivative_gain: float = 0.0,
    step: float = 1.0,
) -> Float[Array, "time"]:
    # ∫ e dτ as the running sum Δt Σ_{s ≤ t} e_s
    integral = jnp.cumsum(error) * step
    # de/dt by centred differences, one-sided at the ends
    derivative = jnp.gradient(error, step)
    # u = K_p e + K_i ∫ e + K_d de/dt
    actuation = proportional_gain * error + integral_gain * integral + derivative_gain * derivative
    return actuation
```

```rust
fn pid_controller(error: ArrayView1<f64>, proportional_gain: f64, integral_gain: f64, derivative_gain: f64, step: f64) -> Array1<f64> {
    let n = error.len();
    let mut running = 0.0;
    Array1::from_shape_fn(n, |t| {
        // ∫ e dτ as the running sum Δt Σ_{s ≤ t} e_s
        running += error[t] * step;
        // de/dt by centred differences, one-sided at the ends
        let derivative = if t == 0 {
            (error[1] - error[0]) / step
        } else if t == n - 1 {
            (error[n - 1] - error[n - 2]) / step
        } else {
            (error[t + 1] - error[t - 1]) / (2.0 * step)
        };
        // u = K_p e + K_i ∫ e + K_d de/dt
        proportional_gain * error[t] + integral_gain * running + derivative_gain * derivative
    })
}
```

## Sources

- Åström and Murray (2008), Feedback Systems, Princeton University Press
