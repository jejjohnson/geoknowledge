# dynamic_mode_decomposition

Also called: DMD.

Taught in: operators (chapter 11).

Lives: in memory.

Verb: `decompose`, a kind of `transformation`.
Rung: algorithm.
Layer: general.

Find the patterns of a record that each oscillate at one frequency and grow or decay at one rate, from the best linear map that carries each snapshot to the next.

## What the name hides

That the record is close to linear dynamics, so a front that moves or a regime that switches is smeared over many modes.
That snapshots are evenly spaced in time.
And the rank of the truncation before the fit, which decides which modes appear and how noisy their frequencies are.

## Steps

The name stands for these steps, joined by `then`.

|  | Step | Verb | What it does |
| --- | --- | --- | --- |
| 1 | [`singular_value_decomposition`](singular_value_decomposition.md) | `decompose` | Write a matrix as a rotation, a stretch along perpendicular directions, and another rotation. |

## In maths

```text
X₂ ≈ A X₁, the snapshots before and after one step as columns;  X₁ ≈ U_r S_r V_rᵀ;  Ã = U_rᵀ X₂ V_r S_r⁻¹,  Ã W = W Λ;  modes Φ = X₂ V_r S_r⁻¹ W;  ω = log λ / Δt, growth Re ω and frequency Im ω / 2π
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `snapshots` | (time, {feature}) | `{value}` |
| output | `modes` | ({mode}, {feature}) | `1` |
| output | `frequencies` | ({mode}) | `{frequency}` |
| output | `growth_rates` | ({mode}) | `{frequency}` |

Settings: `rank` = `20`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `modes_with_one_frequency_each` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `10*N*T**2` | illustrative |
| memory | `3*N*T` | illustrative |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `features_of_a_repeated_track`, clause `write_track_covariance_as_features`: wrong answer (asked for covariance_as_a_product_of_features; it gives modes_with_one_frequency_each).
- `how_ill_conditioned_is_the_background`, clause `spectrum_of_background_covariance`: wrong answer (asked for condition_number; it gives modes_with_one_frequency_each).
- `how_ill_posed_are_the_unit_plumes`, clause `spectrum_of_unit_plumes`: wrong answer (asked for condition_number; it gives modes_with_one_frequency_each).
- `oscillating_sst_modes`, clause `find_oscillating_sst_modes`: admitted. It is in the plan selection chose.
- `patterns_of_european_summers`, clause `find_summer_patterns`: wrong answer (asked for most_variance_in_fewest_patterns; it gives modes_with_one_frequency_each).
- `patterns_of_simulated_plumes`, clause `find_plume_patterns`: wrong answer (asked for most_variance_in_fewest_patterns; it gives modes_with_one_frequency_each).

## In GeoStack

Searched for and not found.
Searched: The source of the libraries under references/, for "dmd", "dynamic_mode" and "koopman"; the reduced-order code is principal components (geotoolz's eof, vardax's eof_basis), and nothing fits a linear map between snapshots.

## Other notations

```tex
\rEst{\mat{X}_1}, \rEst{\mat{X}_2} = \text{the snapshots } \rIn{\mat{X}} \text{ before and after one step, as columns}
\rEst{\mat{X}_1} \approx \rEst{\mat{U}_r} \rEst{\mat{S}_r} \rEst{\mat{V}_r}^\top, \text{ truncated to } \rPar{r}
\rEst{\tilde{\mat{A}}} = \rEst{\mat{U}_r}^\top \rEst{\mat{X}_2} \rEst{\mat{V}_r} \rEst{\mat{S}_r}^{-1}, \text{ and } \rEst{\tilde{\mat{A}}} \rEst{\mat{W}} = \rEst{\mat{W}} \rEst{\gmat{\Lambda}}
\rOut{\gmat{\Phi}} = (\rEst{\mat{X}_2} \rEst{\mat{V}_r} \rEst{\mat{S}_r}^{-1} \rEst{\mat{W}})^\top
\rEst{\gvect{\omega}} = \log \op{diag}(\rEst{\gmat{\Lambda}}) / \rPar{\Delta t}, \ \rOut{\vect{f}} = \op{Im} \rEst{\gvect{\omega}} / 2 \pi, \ \rOut{\vect{g}} = \op{Re} \rEst{\gvect{\omega}}
```

```numpy
u, s, vt = np.linalg.svd(x1, full_matrices=False)
a_tilde = u[:, :r].T @ x2 @ vt[:r].T / s[:r]
rates, w = np.linalg.eig(a_tilde)
```

```jax
def dynamic_mode_decomposition(
    snapshots: Float[Array, "time feature"], *, rank: int, step: float
) -> tuple[Complex[Array, "mode feature"], Float[Array, "mode"], Float[Array, "mode"]]:
    # X₁, X₂: the snapshots before and after one step, as columns
    before = einx.rearrange("time feature -> feature time", snapshots[:-1])
    after = einx.rearrange("time feature -> feature time", snapshots[1:])
    # X₁ ≈ U_r S_r V_rᵀ
    left, stretch, right = jnp.linalg.svd(before, full_matrices=False)
    left, stretch, right = left[:, :rank], stretch[:rank], right[:rank]
    # V_r S_r⁻¹
    scaled = einx.divide("mode time, mode -> time mode", right, stretch)
    # Ã = U_rᵀ X₂ V_r S_r⁻¹, and Ã W = W Λ
    basis = einx.dot("feature time, time mode -> feature mode", after, scaled)
    projected = einx.dot("feature a, feature b -> a b", left, basis)
    eigenvalues, vectors = jnp.linalg.eig(projected)
    # Φ = X₂ V_r S_r⁻¹ W, one mode per row
    modes = einx.dot(
        "feature a, a mode -> mode feature", basis.astype(vectors.dtype), vectors
    )
    # ω = log λ / Δt: growth Re ω, frequency Im ω / 2π
    rates = jnp.log(eigenvalues) / step
    return modes, jnp.imag(rates) / (2 * jnp.pi), jnp.real(rates)
```

```rust
fn dynamic_mode_decomposition(
    snapshots: ArrayView2<f64>,
    rank: usize,
    step: f64,
) -> (Array2<c64>, Array1<f64>, Array1<f64>) {
    let times = snapshots.nrows();
    // X₁, X₂: the snapshots before and after one step, as columns
    let before = snapshots.slice(s![..times - 1, ..]).t().to_owned();
    let after = snapshots.slice(s![1.., ..]).t().to_owned();
    // X₁ ≈ U_r S_r V_rᵀ
    let (left, stretch, right) = before.svd(true, true).unwrap();
    let left = left.unwrap().slice_move(s![.., ..rank]);
    let right = right.unwrap();
    // V_r S_r⁻¹
    let scaled = Array2::from_shape_fn((times - 1, rank), |(t, r)| right[[r, t]] / stretch[r]);
    // Ã = U_rᵀ X₂ V_r S_r⁻¹, and Ã W = W Λ
    let basis = after.dot(&scaled);
    let (eigenvalues, vectors) = left.t().dot(&basis).eig().unwrap();
    // Φ = X₂ V_r S_r⁻¹ W, one mode per row
    let modes = basis
        .mapv(|v| c64::new(v, 0.0))
        .dot(&vectors)
        .reversed_axes();
    // ω = log λ / Δt: growth Re ω, frequency Im ω / 2π
    let rates = eigenvalues.mapv(|lambda| lambda.ln() / step);
    (
        modes,
        rates.mapv(|w| w.im / (2.0 * std::f64::consts::PI)),
        rates.mapv(|w| w.re),
    )
}
```

## Principles it rests on

- `sampling_adequacy`: A result computed from the sampled part of a field says nothing about the part that was not sampled.

## Sources

- Schmid (2010), J. Fluid Mech. 656, 5–28, [doi:10.1017/s0022112010001217](https://doi.org/10.1017/s0022112010001217)
