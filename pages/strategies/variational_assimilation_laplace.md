# variational_assimilation_laplace

Also called: 4D-Var with a Laplace posterior.

Taught in: numerical methods (chapter 27).

Verb: `assimilate`, a kind of `inversion`.
Rung: algorithm.
Layer: general.

A name for two steps: find the best initial state by variational assimilation, then read its error from the curvature of the misfit at that state.

## What the name hides

That the error is a Gaussian approximation around one best state: it is wrong when several different states fit the data, or when the errors are not Gaussian.
An ensemble of assimilations is the alternative there.
Getting a variance in every cell needs many solves with the curvature, which is what makes it costly.

## Steps

The name stands for these steps, joined by `then`.

|  | Step | Verb | What it does |
| --- | --- | --- | --- |
| 1 | [`variational_assimilation`](variational_assimilation.md) | `assimilate` | A name for a loop of five steps: run a model forward, compute what the instruments would have seen, score the misfit, carry its gradient back through the model, and update the initial state; repeat until the misfit stops falling. |
| 2 | [`laplace_covariance`](laplace_covariance.md) | `estimation` | Error covariance of an estimate, from the curvature of the cost at its minimum. |

## In maths

```text
x̂ = argmin 𝒥(x₀), as variational_assimilation;  vᵢ ≈ [(∇²𝒥(x̂))⁻¹]ᵢᵢ ≈ Σ_p z_p ⊙ (∇²𝒥)⁻¹ z_p / Σ_p z_p ⊙ z_p, z_p random signs, each solve by conjugate gradients on Hessian–vector products
```

## Contract

The contract `gridded_mean_and_variance_from_observations`, shared with [`learned_interpolator`](learned_interpolator.md), [`local_optimal_interpolation`](local_optimal_interpolation.md), [`optimal_interpolation`](optimal_interpolation.md).

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `obs_values` | (obs) | `{value}` |
| input | `obs_locations` | (obs, coord) | `{length}` |
| input | `grid_locations` | (cell, coord) | `{length}` |
| output | `mean` | (cell) | `{value}` |
| output | `variance` | (cell) | `{value}2` |

Settings: `max_iterations` = `50`, `probes` = `30`, `solver_iterations` = `200`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `distribution` | `calibrated_interval` | `forward_model_available` = True, `prior_covariance_declared` = True, `noise` = gaussian |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `2*K*T*F*N + Kp*Kc*2*T*F*N` | illustrative |
| memory | `T*N` | derived: the trajectory of T states of N numbers, held for the adjoint |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `map_sea_surface_height`, clause `assimilate_sla`: infeasible (declared time 116160 s is over the budget on its own).
- `update_todays_sea_level_map`, clause `update_sla_with_todays_tracks`: admitted. A feasible plan uses it, but a faster one was chosen.

## In GeoStack

**jejjohnson/vardax** (GeoML), read.
- [`StrongFourDVar`](https://github.com/jejjohnson/vardax/blob/1b3e9be72a32fc7aa85dbe2fe88d3546abe651dd/src/vardax/_src/models/strong_fourdvar.py#L45) in `src/vardax/_src/models/strong_fourdvar.py`
- [`LaplaceCovariance`](https://github.com/jejjohnson/vardax/blob/1b3e9be72a32fc7aa85dbe2fe88d3546abe651dd/src/vardax/_src/posterior/laplace.py#L27) in `src/vardax/_src/posterior/laplace.py`

How the code differs from this entry:
LaplaceCovariance is the default posterior of StrongFourDVar, so the pairing is already the library's own.

## Other notations

```tex
\rEst{\vect{x}_t} = \rExt{f}(\rEst{\vect{x}_{t-1}})
\rEst{\mathcal{J}}(\rEst{\vect{x}_0}) = \frac{1}{2} \rEst{\vect{x}_0}^\top \rPar{\gmat{\Sigma}_x}^{-1} \rEst{\vect{x}_0} + \frac{1}{2 \rPar{\sigma_\varepsilon^2}} \sum_i (\rIn{y_i} - [\rEst{\vect{x}_{t_i}}]_{c_i})^2, \text{ with } t_i, c_i \text{ from } \rIn{\vect{s}_{y,i}} \text{ and } \rIn{\mat{S}_x}
\rOut{\hat{\vect{x}}} = \op{argmin}_{\rEst{\vect{x}_0}} \rEst{\mathcal{J}}(\rEst{\vect{x}_0}), \text{ and } \rEst{\mat{H}} = \nabla^2 \rEst{\mathcal{J}}(\rOut{\hat{\vect{x}}})
\rOut{\vect{v}} \approx \sum_{p=1}^{\rPar{P}} \rEst{\vect{z}_p} \odot \rEst{\mat{H}}^{-1} \rEst{\vect{z}_p} \oslash \sum_{p=1}^{\rPar{P}} \rEst{\vect{z}_p} \odot \rEst{\vect{z}_p}
```

```jax
def variational_assimilation_laplace(
    obs_values: Float[Array, "obs"],
    obs_locations: Float[Array, "obs coord"],
    grid_locations: Float[Array, "cell coord"],
    *,
    model_step: Callable,
    prior_precision: Callable,
    noise_variance: float,
    max_iterations: int = 50,
    probes: int = 30,
    solver_iterations: int = 200,
    key: PRNGKeyArray,
) -> tuple[Float[Array, "cell"], Float[Array, "cell"]]:
    # tᵢ, the model step of each observation (its first coordinate), and cᵢ, the
    # nearest cell by the others, one observation at a time so no observation-by-cell
    # array is held; the window's length depends on the data, so this runs outside jit
    times = obs_locations[:, 0].astype(int)
    window = int(jnp.max(times)) + 1
    places = grid_locations[:, 1:]

    def nearest_cell(location):
        offset = einx.subtract("cell coord, coord -> cell coord", places, location[1:])
        return jnp.argmin(einx.sum("cell [coord]", offset**2))

    cells = jax.lax.map(nearest_cell, obs_locations)

    def objective(initial):
        # x_t = f(x_{t−1}), the window's states from the first
        def advance(state, _):
            return model_step(state), state

        _, trajectory = jax.lax.scan(advance, initial, None, length=window)
        # 𝒥 = ½ x₀ᵀ Σ_x⁻¹ x₀ + (1 / 2σ_ε²) Σᵢ (yᵢ − [x_{tᵢ}]_{cᵢ})², with Σ_x⁻¹ applied to a
        # vector by the caller's operator, so no dense covariance is held
        background = 0.5 * einx.dot("cell, cell ->", initial, prior_precision(initial))
        misfit = obs_values - trajectory[times, cells]
        return background + 0.5 * jnp.sum(misfit**2) / noise_variance

    # x₀⋆ = argmin 𝒥, by L-BFGS on the gradient autodiff takes through the model, which
    # is the adjoint's; it keeps a few pairs of vectors, not a dense Hessian
    optimiser = optax.lbfgs()
    value_and_gradient = optax.value_and_grad_from_state(objective)

    def iterate(carry, _):
        state, opt_state = carry
        value, gradient = value_and_gradient(state, state=opt_state)
        updates, opt_state = optimiser.update(
            gradient, opt_state, state, value=value, grad=gradient, value_fn=objective
        )
        return (optax.apply_updates(state, updates), opt_state), None

    start = jnp.zeros(grid_locations.shape[0], dtype=obs_values.dtype)
    carry = (start, optimiser.init(start))
    (analysis, _), _ = jax.lax.scan(iterate, carry, None, length=max_iterations)


    # H v = ∇²𝒥(x̂) v, by differentiating the gradient, without forming H
    gradient = jax.grad(objective)

    def hessian_times(vector):
        return jax.jvp(gradient, (analysis,), (vector,))[1]

    structure = jax.ShapeDtypeStruct(analysis.shape, analysis.dtype)
    hessian = lx.FunctionLinearOperator(hessian_times, structure, lx.positive_semidefinite_tag)
    conjugate = lx.CG(rtol=1e-8, atol=1e-8, max_steps=solver_iterations)
    # z_p: random signs; v ≈ Σ z ⊙ H⁻¹ z / Σ z ⊙ z
    signs = jax.random.rademacher(key, (probes, analysis.shape[0]), dtype=analysis.dtype)
    solved = jax.vmap(lambda probe: lx.linear_solve(hessian, probe, conjugate, throw=False).value)(signs)
    variance = einx.sum("[probe] cell", signs * solved) / einx.sum("[probe] cell", signs * signs)
    return analysis, variance
```

## Principles it rests on

- `non_uniqueness`: Different causes can produce the same observation, so an inversion needs prior information to choose.
- `linearisation`: A linear model of a nonlinear measurement holds only while the signal is small.
- `error_propagation`: The error of a product is dominated by its least certain factor.
