# adjoint_gradient

Taught in: numerical methods (chapter 26).

Verb: `transformation`.
Rung: primitive.
Layer: general.

The gradient of the misfit with respect to the initial state, carried back through the model.

## What the name hides

That it needs the adjoint of every step of the model, which is as much code as the model itself, or a model written in a framework that can differentiate it.
And that the whole trajectory is held for the backward pass, or recomputed in pieces from saved states.

## In maths

```text
w = Σ_ε⁻¹ r;  λ_{T−1} = J_{h,T−1}ᵀ w_{T−1};  λ_t = J_{f,t+1}ᵀ λ_{t+1} + J_{h,t}ᵀ w_t;  ∇𝒥 = Σ_x⁻¹ (x₀ − μ_x) − λ₀
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `trajectory` | (time, cell) | `{value}` |
| input | `residual` | (obs) | `{signal}` |
| output | `gradient` | (cell) | `1 / {value}` |

## What it can answer

Nothing on its own: it is a step inside other methods.

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `T*F*N` | illustrative |
| memory | `T*N` | illustrative |

## Where it is used

A step of [`backward_footprint`](backward_footprint.md), [`variational_assimilation`](variational_assimilation.md).

## In GeoStack

**jejjohnson/vardax** (GeoML), read.
- [`rollout`](https://github.com/jejjohnson/vardax/blob/1b3e9be72a32fc7aa85dbe2fe88d3546abe651dd/src/vardax/_src/models/_rollout.py#L101) in `src/vardax/_src/models/_rollout.py`

How the code differs from this entry:
There is no hand-written adjoint model.
The gradient comes from reverse-mode automatic differentiation through the rollout, with jax.checkpoint to bound its memory.

## Other notations

```tex
\rEst{\vect{w}} = \rPar{\gmat{\Sigma}_\varepsilon}^{-1} \rIn{\vect{r}}
\rEst{\gvect{\lambda}_{T-1}} = \rEst{\mat{J}_{h,T-1}}^\top \rEst{\vect{w}_{T-1}}
\rEst{\gvect{\lambda}_t} = \rEst{\mat{J}_{f,t+1}}^\top \rEst{\gvect{\lambda}_{t+1}} + \rEst{\mat{J}_{h,t}}^\top \rEst{\vect{w}_t}, \text{ for } t = \rPar{T} - 2, \ldots, 0
\rOut{\nabla \mathcal{J}} = \rPar{\gmat{\Sigma}_x}^{-1} (\rIn{\vect{x}_0} - \rCon{\gvect{\mu}_x}) - \rEst{\gvect{\lambda}_0}
```

```jax
def adjoint_gradient(
    trajectory: Float[Array, "time cell"],
    residual: Float[Array, "obs"],
    *,
    step: Callable,
    observe: Callable,
    prior_mean: Float[Array, "cell"],
    prior_covariance: Float[Array, "cell cell"],
    noise_covariance: Float[Array, "obs obs"],
) -> Float[Array, "cell"]:
    noise = lx.MatrixLinearOperator(noise_covariance, lx.positive_semidefinite_tag)
    # w = Σ_ε⁻¹ r, then wₜ: the part of each time
    weighted = lx.linear_solve(noise, residual).value
    num_times = trajectory.shape[0]
    pieces = einx.rearrange("(time site) -> time site", weighted, time=num_times)

    def backward(later, inputs):
        state, piece = inputs
        # J_{f,t+1}ᵀ λ_{t+1}: the model step from xₜ, run backwards
        _, step_back = jax.vjp(step, state)
        carried = step_back(later)[0]
        # J_{h,t}ᵀ wₜ
        _, observe_back = jax.vjp(observe, state)
        forcing = observe_back(piece)[0]
        # λₜ = J_{f,t+1}ᵀ λ_{t+1} + J_{h,t}ᵀ wₜ
        adjoint = carried + forcing
        return adjoint, None

    # λ_{T−1} = J_{h,T−1}ᵀ w_{T−1}: no model step leaves the last state, so none is
    # differentiated there
    _, observe_last = jax.vjp(observe, trajectory[-1])
    last = observe_last(pieces[-1])[0]
    earlier = (trajectory[:-1], pieces[:-1])
    first, _ = jax.lax.scan(backward, last, earlier, reverse=True)
    # ∇𝒥 = Σ_x⁻¹ (x₀ − μ_x) − λ₀
    prior = lx.MatrixLinearOperator(prior_covariance, lx.positive_semidefinite_tag)
    departure = trajectory[0] - prior_mean
    background = lx.linear_solve(prior, departure).value
    gradient = background - first
    return gradient
```

```rust
fn adjoint_gradient(
    trajectory: ArrayView2<f64>,
    residual: ArrayView1<f64>,
    step_transpose: impl Fn(ArrayView1<f64>, ArrayView1<f64>) -> Array1<f64>,
    observe_transpose: impl Fn(ArrayView1<f64>, ArrayView1<f64>) -> Array1<f64>,
    prior_mean: ArrayView1<f64>,
    prior_covariance: ArrayView2<f64>,
    noise_covariance: ArrayView2<f64>,
) -> Array1<f64> {
    // w = Σ_ε⁻¹ r
    let weighted = noise_covariance
        .to_owned()
        .solve(&residual.to_owned())
        .unwrap();
    let num_times = trajectory.nrows();
    let per_time = residual.len() / num_times;
    // λₜ = J_{f,t+1}ᵀ λ_{t+1} + J_{h,t}ᵀ wₜ, from the last time back to the first;
    // step_transpose(x, v) is J_f(x)ᵀ v and observe_transpose(x, v) is J_h(x)ᵀ v
    let mut adjoint = Array1::<f64>::zeros(trajectory.ncols());
    for t in (0..num_times).rev() {
        let state = trajectory.row(t);
        let piece = weighted.slice(s![t * per_time..(t + 1) * per_time]);
        let carried = if t + 1 < num_times {
            step_transpose(state, adjoint.view())
        } else {
            Array1::zeros(adjoint.len())
        };
        adjoint = carried + observe_transpose(state, piece);
    }
    // ∇𝒥 = Σ_x⁻¹ (x₀ − μ_x) − λ₀
    let departure = &trajectory.row(0) - &prior_mean;
    prior_covariance.to_owned().solve(&departure).unwrap() - adjoint
}
```

## Sources

- Le Dimet and Talagrand (1986), Variational algorithms for analysis and assimilation of meteorological observations: theoretical aspects, Tellus A 38, 97–110, [doi:10.3402/tellusa.v38i2.11706](https://doi.org/10.3402/tellusa.v38i2.11706)
- Giering and Kaminski (1998), Recipes for adjoint code construction, ACM Transactions on Mathematical Software 24, 437–474, [doi:10.1145/293686.293695](https://doi.org/10.1145/293686.293695)
- Griewank and Walther (2000), Algorithm 799: revolve, ACM Transactions on Mathematical Software 26, 19–45, [doi:10.1145/347837.347846](https://doi.org/10.1145/347837.347846) (recomputing the trajectory from saved states)
