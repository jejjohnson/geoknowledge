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
u(t) = K_p e(t) + K_i ∫₀ᵗ e dτ + K_d de/dt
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
u(t) = K_p e(t) + K_i \int_0^t e(\tau) \mathrm{d}\tau + K_d \frac{\mathrm{d}e}{\mathrm{d}t}
```

```numpy
actuation = kp * error + ki * np.cumsum(error) * dt + kd * np.gradient(error, dt)
```

## Sources

- Åström and Murray (2008), Feedback Systems, Princeton University Press
