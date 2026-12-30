# iterative_least_squares

Taught in: numerical methods (chapter 25).

Verb: `retrieve`, a kind of `inversion`.
Rung: algorithm.
Layer: general.

A name for a loop of three steps: compute what the instrument would see of the current state, compute how that changes with the state, and solve the linearised problem for the next state; repeat until the fit stops improving.

## What the name hides

Which forward model, where the first guess comes from, and when to stop.
Without a prior term it also assumes the measurement alone pins the state down, which fails when different states give the same measurement.

## Steps

The name stands for these steps, joined by `until`.

|  | Step | Verb | What it does |
| --- | --- | --- | --- |
| 1 | [`observation_operator`](observation_operator.md) | `observe` | What the instruments would have measured if the state were the model's. |
| 2 | [`forward_jacobian`](forward_jacobian.md) | `transformation` | How much each predicted measurement changes per unit change of each state element. |
| 3 | [`gauss_newton_update`](gauss_newton_update.md) | `inversion` | Solve the linearised least-squares problem for the next state. |

## In maths

```text
x ← x + (Jᵀ Σ_ε⁻¹ J)⁻¹ Jᵀ Σ_ε⁻¹ (y − h(x)),  J = ∂h / ∂x
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `samples` | (obs, channel) | `{signal}` |
| output | `amount` | (obs) | `{amount}` |

Settings: `max_iterations` = `10`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `physical_units` | `forward_model_available` = True |
| `distribution` | `calibrated_interval` | `forward_model_available` = True, `noise` = gaussian |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `P*K*(F + C*S**2)` | illustrative |
| memory | `P*C + C*S` | illustrative |
| accuracy | `0.05` | illustrative |

## Where it is used

- `detect_methane_plume`, clause `retrieve_column`: infeasible (declared time 4810 s is over the budget on its own).
- `estimate_methane_flux`, clause `retrieve_column`: infeasible (declared time 4810 s is over the budget on its own).
- `how_far_will_the_water_table_fall_if_we_pump_this_much`, clause `how_easily_the_ground_passes_water_here`: wrong answer (asked for conductivity_of_the_ground; it gives physical_units, calibrated_interval).
- `how_old_is_the_water_from_this_spring`, clause `how_easily_the_ground_passes_water_here`: wrong answer (asked for conductivity_of_the_ground; it gives physical_units, calibrated_interval).
- `when_will_the_village_wells_feel_the_pump`, clause `how_easily_the_ground_passes_water_here`: wrong answer (asked for conductivity_of_the_ground; it gives physical_units, calibrated_interval).

## In GeoStack

**jejjohnson/radtrax** (GeoModels), read.
- [`run_gauss_newton`](https://github.com/jejjohnson/radtrax/blob/2b0a2ddfc1499987d383d0c215745d9b9c243268/src/radtrax/retrieval/var3d/solve.py#L103) in `src/radtrax/retrieval/var3d/solve.py`
- [`run_lbfgs`](https://github.com/jejjohnson/radtrax/blob/2b0a2ddfc1499987d383d0c215745d9b9c243268/src/radtrax/retrieval/var3d/solve.py#L76) in `src/radtrax/retrieval/var3d/solve.py`
- [`build_cost_x`](https://github.com/jejjohnson/radtrax/blob/2b0a2ddfc1499987d383d0c215745d9b9c243268/src/radtrax/retrieval/var3d/cost.py#L89) in `src/radtrax/retrieval/var3d/cost.py`

How the code differs from this entry:
The code is a 3D-Var: the cost has a background term with a covariance, which the entry's plain least squares does not.
It also offers LBFGS and a dual solve in observation space.

## Other notations

```tex
\rEst{\vect{x}} = \rExt{\vect{x}_0} \text{ at the start}
\rEst{\mat{J}} = \frac{\partial \rExt{h}}{\partial \rEst{\vect{x}}}
\rEst{\vect{x}} \leftarrow \rEst{\vect{x}} + (\rEst{\mat{J}}^\top \rPar{\gmat{\Sigma}_\varepsilon}^{-1} \rEst{\mat{J}})^{-1} \rEst{\mat{J}}^\top \rPar{\gmat{\Sigma}_\varepsilon}^{-1} (\rIn{\vect{y}_n} - \rExt{h}(\rEst{\vect{x}}))
\rOut{\hat{\alpha}_n} = [\rEst{\vect{x}}]_{\rPar{i}}
```

```scipy
result = optimize.least_squares(residual, initial_state, method="lm")
```

```jax
def iterative_least_squares(
    samples: Float[Array, "obs channel"],
    *,
    forward: Callable,
    initial_state: Float[Array, "state"],
    noise_covariance: Float[Array, "channel channel"],
    iterations: int = 10,
    target: int = 0,
) -> Float[Array, "obs"]:
    noise = lx.MatrixLinearOperator(noise_covariance, lx.positive_semidefinite_tag)
    whiten = jax.vmap(lambda column: lx.linear_solve(noise, column).value, 1, 1)

    def retrieve(observation):
        def step(state, _):
            # J = ∂h/∂x at the current state
            jacobian = jax.jacfwd(forward)(state)
            # y − h(x)
            residual = observation - forward(state)
            # Σ_ε⁻¹ J
            whitened = whiten(jacobian)
            # Jᵀ Σ_ε⁻¹ J and Jᵀ Σ_ε⁻¹ (y − h(x))
            normal = einx.dot("channel row, channel col -> row col", jacobian, whitened)
            gradient = einx.dot("channel state, channel -> state", whitened, residual)
            # x ← x + (Jᵀ Σ_ε⁻¹ J)⁻¹ Jᵀ Σ_ε⁻¹ (y − h(x))
            normal_operator = lx.MatrixLinearOperator(
                normal, lx.positive_semidefinite_tag
            )
            increment = lx.linear_solve(normal_operator, gradient).value
            return state + increment, None

        final, _ = jax.lax.scan(step, initial_state, None, length=iterations)
        # α̂ₙ = [x]ᵢ
        return final[target]

    amount = jax.vmap(retrieve)(samples)
    return amount
```

```rust
fn iterative_least_squares(
    samples: ArrayView2<f64>,
    forward: impl Fn(ArrayView1<f64>) -> Array1<f64>,
    jacobian: impl Fn(ArrayView1<f64>) -> Array2<f64>,
    initial_state: ArrayView1<f64>,
    noise_covariance: ArrayView2<f64>,
    iterations: usize,
    target: usize,
) -> Array1<f64> {
    let noise = noise_covariance.to_owned();
    let retrieve = |observation: ArrayView1<f64>| {
        let mut state = initial_state.to_owned();
        for _ in 0..iterations {
            // J = ∂h/∂x at the current state
            let jac = jacobian(state.view());
            // Σ_ε⁻¹ J, one column at a time
            let mut whitened = Array2::<f64>::zeros(jac.raw_dim());
            for (j, column) in jac.columns().into_iter().enumerate() {
                whitened
                    .column_mut(j)
                    .assign(&noise.solve(&column.to_owned()).unwrap());
            }
            // y − h(x)
            let residual = &observation - &forward(state.view());
            // x ← x + (Jᵀ Σ_ε⁻¹ J)⁻¹ Jᵀ Σ_ε⁻¹ (y − h(x))
            let normal = jac.t().dot(&whitened);
            let gradient = whitened.t().dot(&residual);
            state = &state + &normal.solve(&gradient).unwrap();
        }
        // α̂ₙ = [x]ᵢ
        state[target]
    };
    samples.rows().into_iter().map(retrieve).collect()
}
```

## Principles it rests on

- `linearisation`: A linear model of a nonlinear measurement holds only while the signal is small.
- `non_uniqueness`: Different causes can produce the same observation, so an inversion needs prior information to choose.

## Sources

- Dennis and Schnabel (1996), Numerical Methods for Unconstrained Optimization and Nonlinear Equations, SIAM, [doi:10.1137/1.9781611971200](https://doi.org/10.1137/1.9781611971200)
- Rodgers (2000), Inverse Methods for Atmospheric Sounding, World Scientific, [doi:10.1142/3171](https://doi.org/10.1142/3171)
