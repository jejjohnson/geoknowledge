# modal_analysis

Also called: normal modes, generalized eigenproblem.

Taught in: physical engineering (chapter 5).

A seed: a course teaches it, and no sentence uses it yet.

Lives: in memory.

Verb: `decompose`, a kind of `transformation`.
Rung: algorithm.
Layer: general.

The natural angular frequencies and mode shapes of a structure: the square roots of the generalized eigenvalues of its stiffness against its mass, and their eigenvectors.

## What the name hides

That the structure is linear and undamped, so the frequencies shift once damping or joints that slip matter.
That the stiffness and mass come from a model, often a finite element mesh, whose resolution sets which modes can be trusted.

## In maths

```text
K φ = ω² M φ, solved as the symmetric problem A v = λ v with M = L Lᵀ, A = L⁻¹ K L⁻ᵀ and φ = L⁻ᵀ v, so φᵀ M φ = I; ω = √λ in rad s⁻¹ (f = ω / 2π in Hz), λ ascending and rounded up to 0 for a rigid-body mode
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `stiffness` | (dof, dof) | `N m-1` |
| input | `mass` | (dof, dof) | `kg` |
| output | `frequencies` | (mode) | `s-1` |
| output | `shapes` | (dof, mode) | `1` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `function` | `natural_frequencies_and_shapes` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `10*n**3` | derived: a dense symmetric generalized eigenproblem of size n, a Cholesky of the mass then a symmetric eigensolve, both of order n³ |
| memory | `3*n**2` | derived: the two matrices and the eigenvectors |
| accuracy | `data_dependent` | data dependent |

## In GeoStack

Searched for and not found.
Searched: every GeoStack library at the pins of geostack f0bd6e7, for "modal", "normal_modes" and generalised eigenproblems of a stiffness and a mass. sesmax's ModalTransform (sesmax-core, gfd/modal.py) diagonalises the vertical coupling of a layered quasi-geostrophic ocean, which is the same algebra on another operator, not the modes of a structure.

## Other notations

```tex
\rIn{\mat{K}} \rOut{\gvect{\phi}_m} = \rOut{\omega_m}^2 \rIn{\mat{M}} \rOut{\gvect{\phi}_m}, \text{ with } \rOut{\gvect{\phi}_m}^\top \rIn{\mat{M}} \rOut{\gvect{\phi}_m} = 1
```

```numpy
squared, shapes = scipy.linalg.eigh(stiffness, mass)
frequencies = np.sqrt(squared)
```

```jax
def modal_analysis(
    stiffness: Float[Array, "dof dof"], mass: Float[Array, "dof dof"]
) -> tuple[Float[Array, "mode"], Float[Array, "dof mode"]]:
    # M = L Lᵀ
    lower = jnp.linalg.cholesky(mass)
    # L⁻¹ K
    half = jax.scipy.linalg.solve_triangular(lower, stiffness, lower=True)
    # A = L⁻¹ (L⁻¹ K)ᵀ = L⁻¹ K L⁻ᵀ, since K is symmetric
    half_transposed = einx.rearrange("row col -> col row", half)
    reduced = jax.scipy.linalg.solve_triangular(lower, half_transposed, lower=True)
    # A v = λ v, λ ascending
    squared, vectors = jnp.linalg.eigh(reduced)
    # φ = L⁻ᵀ v, so φᵀ M φ = I
    shapes = jax.scipy.linalg.solve_triangular(lower, vectors, lower=True, trans="T")
    # ω = √λ; a rigid-body mode can round just below zero
    frequencies = jnp.sqrt(jnp.maximum(squared, 0.0))
    return frequencies, shapes
```

```rust
fn modal_analysis(stiffness: ArrayView2<f64>, mass: ArrayView2<f64>) -> (Array1<f64>, Array2<f64>) {
    // M = L Lᵀ
    let lower = mass.to_owned().cholesky(UPLO::Lower).unwrap();
    // L⁻¹ K, then A = L⁻¹ (L⁻¹ K)ᵀ = L⁻¹ K L⁻ᵀ, made exactly symmetric
    let half = forward_substitute(&lower, &stiffness.to_owned());
    let reduced = forward_substitute(&lower, &half.t().to_owned());
    let reduced = (&reduced + &reduced.t()) / 2.0;
    // A v = λ v, λ ascending
    let (squared, vectors) = reduced.eigh(UPLO::Lower).unwrap();
    // φ = L⁻ᵀ v, so φᵀ M φ = I
    let shapes = backward_substitute_transposed(&lower, &vectors);
    // ω = √λ; a rigid-body mode can round just below zero
    (squared.mapv(|value| value.max(0.0).sqrt()), shapes)
}

fn forward_substitute(lower: &Array2<f64>, rhs: &Array2<f64>) -> Array2<f64> {
    // L X = B, row by row from the top
    let mut solution = rhs.clone();
    for i in 0..lower.nrows() {
        for k in 0..i {
            let row = solution.row(k).to_owned();
            solution.row_mut(i).scaled_add(-lower[[i, k]], &row);
        }
        solution.row_mut(i).mapv_inplace(|value| value / lower[[i, i]]);
    }
    solution
}

fn backward_substitute_transposed(lower: &Array2<f64>, rhs: &Array2<f64>) -> Array2<f64> {
    // Lᵀ X = B, row by row from the bottom
    let mut solution = rhs.clone();
    for i in (0..lower.nrows()).rev() {
        for k in i + 1..lower.nrows() {
            let row = solution.row(k).to_owned();
            solution.row_mut(i).scaled_add(-lower[[k, i]], &row);
        }
        solution.row_mut(i).mapv_inplace(|value| value / lower[[i, i]]);
    }
    solution
}
```

## Sources

- Clough and Penzien (1993), Dynamics of Structures, 2nd ed., McGraw-Hill
