# variational_assimilation

Also called: 4D-Var.

Taught in: numerical methods (chapter 27).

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
x_t = f(x_{t−1});  𝒥(x₀) = ½ x₀ᵀ Σ_x⁻¹ x₀ + (1 / 2σ_ε²) Σᵢ (yᵢ − [x_{tᵢ}]_{cᵢ})², tᵢ the step and cᵢ the nearest cell of observation i;  x̂ = argmin 𝒥(x₀)
```

## Contract

The contract `gridded_mean_from_observations`, shared with [`inverse_distance_weighting`](inverse_distance_weighting.md), [`sine_activated_neural_field`](sine_activated_neural_field.md).

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `obs_values` | (obs) | `{value}` |
| input | `obs_locations` | (obs, coord) | `{length}` |
| input | `grid_locations` | (cell, coord) | `{length}` |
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
\rEst{\vect{x}_t} = \rExt{f}(\rEst{\vect{x}_{t-1}})
\rEst{\mathcal{J}}(\rEst{\vect{x}_0}) = \frac{1}{2} \rEst{\vect{x}_0}^\top \rPar{\gmat{\Sigma}_x}^{-1} \rEst{\vect{x}_0} + \frac{1}{2 \rPar{\sigma_\varepsilon^2}} \sum_i (\rIn{y_i} - [\rEst{\vect{x}_{t_i}}]_{c_i})^2, \text{ with } t_i, c_i \text{ from } \rIn{\vect{s}_{y,i}} \text{ and } \rIn{\mat{S}_x}
\rOut{\hat{\vect{x}}} = \op{argmin}_{\rEst{\vect{x}_0}} \rEst{\mathcal{J}}(\rEst{\vect{x}_0})
```

```jax
def variational_assimilation(
    obs_values: Float[Array, "obs"],
    obs_locations: Float[Array, "obs coord"],
    grid_locations: Float[Array, "cell coord"],
    *,
    model_step: Callable,
    length_scale: float,
    prior_variance: float,
    noise_variance: float,
    max_iterations: int = 50,
) -> Float[Array, "cell"]:
    # tᵢ, the model step of each observation (its first coordinate), and cᵢ, the
    # nearest cell by the others; the window's length depends on the data, so this
    # runs outside jit
    times = obs_locations[:, 0].astype(int)
    window = int(jnp.max(times)) + 1
    offset = einx.subtract("obs coord, cell coord -> obs cell coord", obs_locations[:, 1:], grid_locations[:, 1:])
    nearest = einx.argmin("obs [cell]", einx.sum("obs cell [coord]", offset**2))
    cells = einx.rearrange("obs 1 -> obs", nearest)
    # Σ_x: Matérn of smoothness 3/2 over the grid, about a mean of zero
    gap = einx.subtract("a coord, b coord -> a b coord", grid_locations[:, 1:], grid_locations[:, 1:])
    squared = einx.sum("a b [coord]", gap**2)
    # r, with a safe square root at r = 0 so the gradient stays finite there
    apart = squared > 0
    distance = jnp.where(apart, jnp.sqrt(jnp.where(apart, squared, 1.0)), 0.0)
    scaled = jnp.sqrt(3.0) * distance / length_scale
    prior = lx.MatrixLinearOperator(prior_variance * (1 + scaled) * jnp.exp(-scaled), lx.positive_semidefinite_tag)

    def cost(initial, _):
        # x_t = f(x_{t−1}), the window's states from the first
        _, trajectory = jax.lax.scan(lambda state, _: (model_step(state), state), initial, None, length=window)
        # 𝒥 = ½ x₀ᵀ Σ_x⁻¹ x₀ + (1 / 2σ_ε²) Σᵢ (yᵢ − [x_{tᵢ}]_{cᵢ})²
        background = 0.5 * einx.dot("cell, cell ->", initial, lx.linear_solve(prior, initial).value)
        misfit = obs_values - trajectory[times, cells]
        return background + 0.5 * jnp.sum(misfit**2) / noise_variance

    # x₀⋆ = argmin 𝒥, by BFGS on the gradient autodiff takes through the model, which is
    # the adjoint's; tight tolerances, so max_iterations decides when it stops
    start = jnp.zeros(grid_locations.shape[0], dtype=obs_values.dtype)
    solver = optx.BFGS(rtol=1e-10, atol=1e-10)
    found = optx.minimise(cost, solver, start, max_steps=max_iterations, throw=False)
    analysis = found.value
    return analysis
```

## Principles it rests on

- `non_uniqueness`: Different causes can produce the same observation, so an inversion needs prior information to choose.
- `linearisation`: A linear model of a nonlinear measurement holds only while the signal is small.

## Sources

- Le Dimet and Talagrand (1986), Tellus A 38, 97–110
