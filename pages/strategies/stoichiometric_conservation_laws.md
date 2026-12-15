# stoichiometric_conservation_laws

Also called: conserved moieties, left nullspace of the stoichiometry.

Taught in: chemistry biology (chapter 10).

A seed: a course teaches it, and no sentence uses it yet.

Lives: in memory.

Verb: `decompose`, a kind of `transformation`.
Rung: algorithm.
Layer: general.

The combinations of species a network of reactions never changes, whatever the rates: a basis of the left nullspace of its stoichiometry matrix.

## What the name hides

That the basis is not unique: any combination of conserved quantities is conserved, so the ones with a chemical meaning (atoms, charge) must be picked out.
That an open system, with sources and sinks written as reactions, conserves less.

## In maths

```text
ℓᵀ S = 0 ⇒ d(ℓᵀ x)/dt = ℓᵀ S v = 0: the laws are an orthonormal basis of the null space of Sᵀ, the right singular vectors of Sᵀ whose singular value is at most max(S, R) ε σ_max (scipy.linalg.null_space's cut); C = S − rank laws, returned first, the S − C rows after them NaN so the shape is fixed
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `stoichiometry` | (species, reaction) | `1` |
| output | `conserved` | (law, species) | `1` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `element_set` | `quantities_a_network_conserves` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `S**2*R` | derived: a singular value decomposition of the S × R stoichiometry matrix |
| memory | `S*R + S**2` | derived: the matrix and its left singular vectors |
| accuracy | `0.0` | illustrative |

## In GeoStack

Searched for and not found.
Searched: every GeoStack library at the pins of geostack f0bd6e7, for "stoichiometr", "null_space" and "conserved".
The nullspaces found are of a graph Laplacian (kernellib's graph_null_space) and of a model's linear operator (pyrox-lgm), not of a stoichiometry.

## Other notations

```tex
\rOut{\gvect{\ell}_c}^\top \rIn{\mat{S}} = \vect{0}, \text{ the right singular vectors of } \rIn{\mat{S}}^\top \text{ with } \rEst{\sigma_q} \leq \max(S, R) \epsilon \rEst{\sigma_q}|_{q=1}
```

```numpy
conserved = scipy.linalg.null_space(stoichiometry.T).T
```

```jax
def stoichiometric_conservation_laws(stoichiometry: Float[Array, "species reaction"]) -> Float[Array, "law species"]:
    species, reactions = stoichiometry.shape
    # Sᵀ = U Σ Vᵀ, Vᵀ square (species × species), σ descending
    transposed = einx.rearrange("species reaction -> reaction species", stoichiometry)
    _, singular, right = jnp.linalg.svd(transposed, full_matrices=True)
    # rank: σ above max(S, R) ε σ_max
    tolerance = max(species, reactions) * jnp.finfo(stoichiometry.dtype).eps * singular[0]
    rank = jnp.sum(singular > tolerance)
    # the rows of Vᵀ past the rank span the null space of Sᵀ; reversed, so the laws come first
    flipped = right[::-1]
    is_law = jnp.arange(species) < species - rank
    conserved = einx.where("law, law species, -> law species", is_law, flipped, jnp.nan)
    return conserved
```

```rust
fn stoichiometric_conservation_laws(stoichiometry: ArrayView2<f64>) -> Array2<f64> {
    let (species, reactions) = stoichiometry.dim();
    // Sᵀ padded with S zero rows, so the thin SVD returns every right singular vector
    let mut padded = Array2::zeros((reactions + species, species));
    padded.slice_mut(s![..reactions, ..]).assign(&stoichiometry.t());
    // Sᵀ = U Σ Vᵀ, σ descending
    let (_, singular, right) = padded.svd(false, true).unwrap();
    let right = right.unwrap();
    // rank: σ above max(S, R) ε σ_max
    let tolerance = species.max(reactions) as f64 * f64::EPSILON * singular[0];
    let rank = singular.iter().filter(|&&value| value > tolerance).count();
    // the rows of Vᵀ past the rank span the null space of Sᵀ; reversed, so the laws come first
    Array2::from_shape_fn((species, species), |(c, i)| if c < species - rank { right[[species - 1 - c, i]] } else { f64::NAN })
}
```

## Sources

- Feinberg (2019), Foundations of Chemical Reaction Network Theory, Springer
