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
ℓᵀ S = 0  ⇒  d(ℓᵀ x)/dt = ℓᵀ S v = 0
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
\gvect{\ell}^\top \mat{S} = 0
```

```numpy
conserved = scipy.linalg.null_space(stoichiometry.T).T
```

## Sources

- Feinberg (2019), Foundations of Chemical Reaction Network Theory, Springer
