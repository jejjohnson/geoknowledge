# variational_assimilation

Also called: 4D-Var.

Taught in: numerical methods (chapter 27).

Sits at: inference approximation (inference stack, spec tier), step point; inference solve (inference stack, execute tier), step gradient descent.

Verb: `assimilate`, a kind of `inversion`.
Rung: algorithm.
Layer: general.

A name for a loop of five steps: run a model forward, compute what the instruments would have seen, score the misfit, carry its gradient back through the model, and update the initial state; repeat until the misfit stops falling.

## What the name hides

Four choices: which dynamical model, which prior covariance Σ_x, how long the time window is, and which minimiser. "4D" counts three space dimensions and time; for a surface field it is two and time.
It also returns one best state and no error estimate.

## Steps

The name stands for these steps, joined by `until`.

|  | Step | Verb | What it does |
| --- | --- | --- | --- |
| 1 | [`model_trajectory`](model_trajectory.md) | `forecast` | The states a dynamical model passes through when started from a given initial state. |
| 2 | [`observation_operator`](observation_operator.md) | `observe` | What the instruments would have measured if the state were the model's. |
| 3 | [`weighted_misfit_cost`](weighted_misfit_cost.md) | `accumulation` | One number for how far a candidate is from the prior and from the observations, each weighted by its error covariance. |
| 4 | [`adjoint_gradient`](adjoint_gradient.md) | `transformation` | The gradient of the misfit with respect to the initial state, carried back through the model. |
| 5 | [`descent_update`](descent_update.md) | `inversion` | Move the candidate downhill along the gradient of the cost, by a quasi-Newton step. |

## In maths

```text
x_t = f(x_{t−1});  cᵢ the nearest cell of observation i;  𝒥(x₀) = ½ (x₀ − μ_x)ᵀ Σ_x⁻¹ (x₀ − μ_x) + (1 / 2σ_ε²) Σᵢ (yᵢ − [x_{tᵢ}]_{cᵢ})²;  x̂ = argmin 𝒥(x₀), by L-BFGS
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `obs_values` | (obs) | `{value}` |
| input | `obs_steps` | (obs) | `1` |
| input | `obs_locations` | (obs, coord) | `{length}` |
| input | `grid_locations` | (cell, coord) | `{length}` |
| input | `background` | (cell) | `{value}` |
| output | `mean` | (cell) | `{value}` |

Settings: `max_iterations` = `50`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `best_estimate` | `forward_model_available` = True, `prior_covariance_declared` = True |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `2*K*T*F*N` | illustrative |
| memory | `T*N` | illustrative |
| accuracy | `data_dependent` |  |

## Where it is used

A step of [`variational_assimilation_laplace`](variational_assimilation_laplace.md).

- `map_sea_surface_height`, clause `assimilate_sla`: wrong answer (asked for calibrated_interval; it gives best_estimate).
- `update_todays_sea_level_map`, clause `update_sla_with_todays_tracks`: wrong answer (asked for calibrated_interval; it gives best_estimate).
- `where_does_unemployment_stand_now`, clause `fold_the_late_figures_in`: wrong answer (asked for minimum_variance_linear_estimate; it gives best_estimate).

## In GeoStack

**jejjohnson/vardax** (GeoML), read.
- [`StrongFourDVar`](https://github.com/jejjohnson/vardax/blob/1b3e9be72a32fc7aa85dbe2fe88d3546abe651dd/src/vardax/_src/models/strong_fourdvar.py#L45) in `src/vardax/_src/models/strong_fourdvar.py`
- [`IncrementalFourDVar`](https://github.com/jejjohnson/vardax/blob/1b3e9be72a32fc7aa85dbe2fe88d3546abe651dd/src/vardax/_src/models/incremental_fourdvar.py#L176) in `src/vardax/_src/models/incremental_fourdvar.py`

How the code differs from this entry:
StrongFourDVar is the entry.
IncrementalFourDVar is a different loop (Gauss–Newton outside, conjugate gradients inside) and deserves its own entry.
There are also weak-constraint and reduced-basis forms.

## Other notations

```tex
\rEst{\vect{x}_t} = \rExt{f}(\rEst{\vect{x}_{t-1}}), \text{ and } \rEst{\mat{X}} = (\rEst{\vect{x}_0}, \rEst{\vect{x}_1}, \ldots)
\rEst{c_i} = \op{argmin}_{c} \Vert \rIn{\vect{s}_{y,i}} - \rIn{\vect{s}_{x,c}} \Vert
\rEst{\mathcal{J}}(\rEst{\vect{x}_0}) = \frac{1}{2} (\rEst{\vect{x}_0} - \rIn{\gvect{\mu}_x})^\top \rPar{\gmat{\Sigma}_x}^{-1} (\rEst{\vect{x}_0} - \rIn{\gvect{\mu}_x}) + \frac{1}{2 \rPar{\sigma_\varepsilon^2}} \sum_i (\rIn{y_i} - [\rEst{\mat{X}}]_{\rIn{t_i}, \rEst{c_i}})^2
\rOut{\hat{\vect{x}}} = \op{argmin}_{\rEst{\vect{x}_0}} \rEst{\mathcal{J}}(\rEst{\vect{x}_0})
```

```jax
def variational_assimilation(
    obs_values: Float[Array, "obs"],
    obs_steps: Int[Array, "obs"],
    obs_locations: Float[Array, "obs coord"],
    grid_locations: Float[Array, "cell coord"],
    background: Float[Array, "cell"],
    *,
    model_step: Callable,
    prior_precision: Callable,
    noise_variance: float,
    max_iterations: int = 50,
    tolerance: float = 1e-6,
) -> Float[Array, "cell"]:
    # cᵢ, the nearest cell of each observation, one at a time so no observation-by-cell
    # array is held; the window's length depends on the data, so this runs outside jit
    window = int(jnp.max(obs_steps)) + 1

    def nearest_cell(location):
        offset = einx.subtract(
            "cell coord, coord -> cell coord", grid_locations, location
        )
        return jnp.argmin(einx.sum("cell [coord]", offset**2))

    cells = jax.lax.map(nearest_cell, obs_locations)

    def predicted(initial):
        # x_t = f(x_{t−1}), and [X]_{tᵢ, cᵢ}: what the observations would have read
        def advance(state, _):
            return model_step(state), state

        _, trajectory = jax.lax.scan(advance, initial, None, length=window)
        return trajectory[obs_steps, cells]

    def objective(initial):
        # 𝒥 = ½ (x₀ − μ_x)ᵀ Σ_x⁻¹ (x₀ − μ_x) + (1 / 2σ_ε²) Σᵢ (yᵢ − [X]_{tᵢ, cᵢ})², with
        # Σ_x⁻¹ applied to a vector by the caller's operator, so no dense matrix is held
        departure = initial - background
        prior_term = 0.5 * einx.dot(
            "cell, cell ->", departure, prior_precision(departure)
        )
        misfit = obs_values - predicted(initial)
        return prior_term + 0.5 * jnp.sum(misfit**2) / noise_variance

    # x̂ = argmin 𝒥, by L-BFGS on the gradient autodiff takes through the
    # model, which is the adjoint's; it keeps a few pairs of vectors, not a
    # dense Hessian, and stops when the gradient has fallen by the tolerance
    optimiser = optax.lbfgs()
    value_and_gradient = optax.value_and_grad_from_state(objective)
    first_norm = jnp.linalg.norm(jax.grad(objective)(background))

    def keep_going(carry):
        _, _, norm, taken = carry
        return jnp.logical_and(norm > tolerance * first_norm, taken < max_iterations)

    def iterate(carry):
        state, opt_state, _, taken = carry
        value, gradient = value_and_gradient(state, state=opt_state)
        updates, opt_state = optimiser.update(
            gradient, opt_state, state, value=value, grad=gradient, value_fn=objective
        )
        state = optax.apply_updates(state, updates)
        # the line search left 𝒥 and ∇𝒥 at the new state in opt_state: no extra pass
        _, gradient = value_and_gradient(state, state=opt_state)
        return state, opt_state, jnp.linalg.norm(gradient), taken + 1

    start = (background, optimiser.init(background), first_norm, 0)
    analysis, _, norm, _ = jax.lax.while_loop(keep_going, iterate, start)
    # an unconverged analysis is not returned as if it were one
    analysis = eqx.error_if(
        analysis, norm > tolerance * first_norm, "the minimiser did not converge"
    )
    return analysis
```

## Principles it rests on

- `non_uniqueness`: Different causes can produce the same observation, so an inversion needs prior information to choose.
- `linearisation`: A linear model of a nonlinear measurement holds only while the signal is small.

## Sources

- Le Dimet and Talagrand (1986), Tellus A 38, 97–110, [doi:10.3402/tellusa.v38i2.11706](https://doi.org/10.3402/tellusa.v38i2.11706)
