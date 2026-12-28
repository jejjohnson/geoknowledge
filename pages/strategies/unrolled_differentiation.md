# unrolled_differentiation

Also called: backpropagation through the solver, unrolling.

Taught in: operators (chapter 15).

Lives: in memory.

Verb: `differentiate`, a kind of `transformation`.
Rung: algorithm.
Layer: general.

Differentiate the result of an iterative solver with respect to its parameters by carrying the gradient back through every one of its K iterations.

## What the name hides

Memory for every iterate, which is what checkpointing or keeping only the last few iterations trades for time or bias.
That it differentiates what the solver did, not the minimum: exact for a solver stopped early, and noisy where the iterations wandered.

## In maths

```text
z_{k+1} = Φ(z_k; ν) for k < K;  λ_K = ∂_z ℒ(z_K; ν),  λ_k = (∂Φ/∂z_k)ᵀ λ_{k+1};  dℒ/dν = ∂_ν ℒ + Σ_k (∂Φ/∂ν at z_k)ᵀ λ_{k+1}: reverse mode back through every iterate
```

## Contract

The contract `gradient_of_hyperparameters`, shared with [`implicit_differentiation`](implicit_differentiation.md).

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `hyperparameters` | ({param}) | `1` |
| output | `gradient` | ({param}) | `{loss}` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `gradient_through_a_minimiser` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `4*K*F*N` | derived: the K forward iterations of F operations for each of the N cells, and the backward pass through them, together at most 4 K F N (Griewank and Walther (2008), Evaluating Derivatives, 2nd ed.: a function and its gradient (a vector-Jacobian product) together cost at most about four evaluations of the function, the cheap gradient principle) |
| memory | `K*N` | derived: every one of the K iterates is held for the backward pass, N numbers each |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `conservative_plume_tendency`, clause `conservative_advection_tendency`: wrong answer (asked for conserves_the_total; it gives gradient_through_a_minimiser).
- `derive_geostrophic_currents`, clause `derive_currents_from_sla`: wrong answer (asked for calibrated_interval; it gives gradient_through_a_minimiser).
- `stratification_under_a_float`, clause `stratification_of_a_column`: wrong answer (asked for stratification; it gives gradient_through_a_minimiser).
- `stretching_across_the_gulf_stream`, clause `stretching_of_surface_currents`: wrong answer (asked for stretching; it gives gradient_through_a_minimiser).
- `tracer_gradient_spectrally`, clause `tracer_gradient_on_periodic_channel`: wrong answer (asked for derivative; it gives gradient_through_a_minimiser).
- `tune_an_analysis_by_its_hypergradient`, clause `hypergradient_of_the_analysis`: infeasible (declared memory 40.0 GB is over the platform).

## In GeoStack

**jejjohnson/argminax** (GeoNumerics), read.
- [`KStep`](https://github.com/jejjohnson/argminax/blob/69d0db17d16ca8e4b00330dfa9bcacd6e5e081be/src/argminax/_src/adjoint/_kstep.py#L71) in `src/argminax/_src/adjoint/_kstep.py`

How the code differs from this entry:
Differentiates the last k iterate updates only, in O(k) memory; with k the number of updates it is the full unrolled gradient, and optimistix's RecursiveCheckpointAdjoint is the checkpointed one.

## Other notations

```tex
\rEst{\vect{z}_{k+1}} = \rExt{\Phi}(\rEst{\vect{z}_k}; \rIn{\gvect{\nu}}), \text{ from } \rEst{\vect{z}_0} = \rPar{\mathring{\vect{z}}}, \text{ for } k < \rPar{K}
\rEst{\gvect{\lambda}_K} = \partial_{\vect{z}} \rExt{\mathcal{L}}(\rEst{\vect{z}_K}; \rIn{\gvect{\nu}}), \text{ and } \rEst{\gvect{\lambda}_k} = \left( \frac{\partial \rExt{\Phi}}{\partial \vect{z}} \right)^\top \rEst{\gvect{\lambda}_{k+1}} \text{ at } \rEst{\vect{z}_k}
\rOut{\nabla_{\gvect{\nu}} \mathcal{L}} = \partial_{\gvect{\nu}} \rExt{\mathcal{L}} + \sum_{k} \left( \frac{\partial \rExt{\Phi}}{\partial \gvect{\nu}} \right)^\top \rEst{\gvect{\lambda}_{k+1}}
```

```optimistix
solution = optx.minimise(cost, solver, z0, args=nu, adjoint=optx.RecursiveCheckpointAdjoint())
```

```jax
def unrolled_differentiation(
    hyperparameters: Float[Array, "param"],
    *,
    update: Callable,
    outer: Callable,
    initial: Float[Array, "state"],
    iterations: int,
) -> Float[Array, "param"]:
    def final_loss(nu):
        # z_{k+1} = Φ(z_k; ν), K times
        def advance(state, _):
            return update(state, nu), None

        last, _ = jax.lax.scan(advance, initial, None, length=iterations)
        # ℒ(z_K; ν)
        return outer(last, nu)

    # dℒ/dν, reverse mode back through every iterate
    gradient = jax.grad(final_loss)(hyperparameters)
    return gradient
```

```rust
fn unrolled_differentiation(
    hyperparameters: ArrayView1<f64>,
    update: impl Fn(ArrayView1<f64>, ArrayView1<f64>) -> Array1<f64>,
    update_jacobians: impl Fn(ArrayView1<f64>, ArrayView1<f64>) -> (Array2<f64>, Array2<f64>),
    outer_gradients: impl Fn(ArrayView1<f64>, ArrayView1<f64>) -> (Array1<f64>, Array1<f64>),
    initial: ArrayView1<f64>,
    iterations: usize,
) -> Array1<f64> {
    // z_{k+1} = Φ(z_k; ν), every iterate kept for the way back
    let mut states = vec![initial.to_owned()];
    for k in 0..iterations {
        let next = update(states[k].view(), hyperparameters);
        states.push(next);
    }
    // λ_K = ∂_z ℒ(z_K; ν), and ∂_ν ℒ
    let (mut adjoint, mut gradient) = outer_gradients(states[iterations].view(), hyperparameters);
    for k in (0..iterations).rev() {
        // ∂Φ/∂z and ∂Φ/∂ν at z_k
        let (by_state, by_parameter) = update_jacobians(states[k].view(), hyperparameters);
        // dℒ/dν += (∂Φ/∂ν)ᵀ λ_{k+1}, then λ_k = (∂Φ/∂z)ᵀ λ_{k+1}
        gradient = gradient + by_parameter.t().dot(&adjoint);
        adjoint = by_state.t().dot(&adjoint);
    }
    gradient
}
```

## Sources

- Gilbert (1992), Automatic differentiation and iterative processes, Optimization Methods and Software 1, 13–21, [doi:10.1080/10556789208805503](https://doi.org/10.1080/10556789208805503)
- Franceschi et al. (2017), Forward and Reverse Gradient-Based Hyperparameter Optimization, [arXiv:1703.01785](https://arxiv.org/abs/1703.01785)
