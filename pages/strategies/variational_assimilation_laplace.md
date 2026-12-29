# variational_assimilation_laplace

Also called: 4D-Var with a Laplace posterior.

Taught in: numerical methods (chapter 27).

Sits at: inference approximation (inference stack, spec tier), step laplace; inference solve (inference stack, execute tier), step gradient descent.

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
x̂ = argmin 𝒥(x₀), as variational_assimilation;  H = Σ_x⁻¹ + J_hᵀ J_h / σ_ε² at x̂;  ξ_p = Σ_x⁻¹ u_p + J_hᵀ b_p / σ_ε ~ 𝒩(0, H), u_p ~ 𝒩(0, Σ_x), b_p ~ 𝒩(0, I);  v = (1/P) Σ_p (H⁻¹ ξ_p)², each solve by conjugate gradients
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
- `where_does_unemployment_stand_now`, clause `fold_the_late_figures_in`: wrong answer (asked for minimum_variance_linear_estimate; it gives calibrated_interval).

## In GeoStack

**jejjohnson/vardax** (GeoML), read.
- [`StrongFourDVar`](https://github.com/jejjohnson/vardax/blob/1b3e9be72a32fc7aa85dbe2fe88d3546abe651dd/src/vardax/_src/models/strong_fourdvar.py#L45) in `src/vardax/_src/models/strong_fourdvar.py`
- [`LaplaceCovariance`](https://github.com/jejjohnson/vardax/blob/1b3e9be72a32fc7aa85dbe2fe88d3546abe651dd/src/vardax/_src/posterior/laplace.py#L27) in `src/vardax/_src/posterior/laplace.py`

How the code differs from this entry:
LaplaceCovariance is the default posterior of StrongFourDVar, so the pairing is already the library's own.

## Other notations

```tex
\rEst{\vect{x}_t} = \rExt{f}(\rEst{\vect{x}_{t-1}}), \text{ and } \rEst{\mat{X}} = (\rEst{\vect{x}_0}, \rEst{\vect{x}_1}, \ldots)
\rEst{c_i} = \op{argmin}_{c} \Vert \rIn{\vect{s}_{y,i}} - \rIn{\vect{s}_{x,c}} \Vert
\rEst{\mathcal{J}}(\rEst{\vect{x}_0}) = \frac{1}{2} (\rEst{\vect{x}_0} - \rIn{\gvect{\mu}_x})^\top \rPar{\gmat{\Sigma}_x}^{-1} (\rEst{\vect{x}_0} - \rIn{\gvect{\mu}_x}) + \frac{1}{2 \rPar{\sigma_\varepsilon^2}} \sum_i (\rIn{y_i} - [\rEst{\mat{X}}]_{\rIn{t_i}, \rEst{c_i}})^2
\rOut{\hat{\vect{x}}} = \op{argmin}_{\rEst{\vect{x}_0}} \rEst{\mathcal{J}}(\rEst{\vect{x}_0})
\rEst{\mat{H}} = \rPar{\gmat{\Sigma}_x}^{-1} + \rEst{\mat{J}_h}^\top \rEst{\mat{J}_h} / \rPar{\sigma_\varepsilon^2}, \text{ at } \rOut{\hat{\vect{x}}}
\rEst{\gvect{\xi}_p} = \rPar{\gmat{\Sigma}_x}^{-1} \rEst{\vect{u}_p} + \rEst{\mat{J}_h}^\top \rEst{\vect{b}_p} / \sqrt{\rPar{\sigma_\varepsilon^2}}, \text{ with } \rEst{\vect{u}_p} \sim \mathcal{N}(\vect{0}, \rPar{\gmat{\Sigma}_x}) \text{ and } \rEst{\vect{b}_p} \sim \mathcal{N}(\vect{0}, \mat{I})
\rOut{\vect{v}} = \frac{1}{\rPar{P}} \sum_{p=1}^{\rPar{P}} (\rEst{\mat{H}}^{-1} \rEst{\gvect{\xi}_p})^{\odot 2}
```

```jax
def variational_assimilation_laplace(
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
    prior_sample: Callable,
    probes: int = 30,
    solver_iterations: int = 200,
    key: PRNGKeyArray,
) -> tuple[Float[Array, "cell"], Float[Array, "cell"]]:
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

    # H = Σ_x⁻¹ + J_hᵀ J_h / σ_ε², applied to vectors through the linearised model
    _, linearised = jax.linearize(predicted, analysis)
    transposed = jax.linear_transpose(linearised, analysis)

    def gauss_newton(vector):
        return (
            prior_precision(vector) + transposed(linearised(vector))[0] / noise_variance
        )

    structure = jax.ShapeDtypeStruct(analysis.shape, analysis.dtype)
    hessian = lx.FunctionLinearOperator(
        gauss_newton, structure, lx.positive_semidefinite_tag
    )
    conjugate = lx.CG(rtol=1e-8, atol=1e-8, max_steps=solver_iterations)

    def probe(subkey):
        prior_key, noise_key = jax.random.split(subkey)
        # ξ = Σ_x⁻¹ u + J_hᵀ b / σ_ε, a draw with covariance H
        draw = prior_sample(prior_key)
        noise = jax.random.normal(noise_key, obs_values.shape, dtype=obs_values.dtype)
        mixed = prior_precision(draw) + transposed(noise)[0] / jnp.sqrt(noise_variance)
        # H⁻¹ ξ, a draw with covariance H⁻¹; a solve that does not converge raises
        return lx.linear_solve(hessian, mixed, conjugate).value

    draws = jax.lax.map(probe, jax.random.split(key, probes))
    # v = (1/P) Σ_p (H⁻¹ ξ_p)², the mean square of the draws, never negative
    variance = einx.mean("[probe] cell", draws**2)
    return analysis, variance
```

## Principles it rests on

- `non_uniqueness`: Different causes can produce the same observation, so an inversion needs prior information to choose.
- `linearisation`: A linear model of a nonlinear measurement holds only while the signal is small.
- `error_propagation`: The error of a product is dominated by its least certain factor.

## Sources

- Thacker (1989), The role of the Hessian matrix in fitting models to measurements, Journal of Geophysical Research: Oceans 94, 6177–6196, [doi:10.1029/JC094iC05p06177](https://doi.org/10.1029/JC094iC05p06177)
- Le Dimet and Talagrand (1986), Variational algorithms for analysis and assimilation of meteorological observations: theoretical aspects, Tellus A 38, 97–110, [doi:10.3402/tellusa.v38i2.11706](https://doi.org/10.3402/tellusa.v38i2.11706)
