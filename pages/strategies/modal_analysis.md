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
K φ = ω² M φ,  ω = √λ in rad s⁻¹ (f = ω / 2π in Hz)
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
\mat{K} \gvect{\phi} = \omega^2 \mat{M} \gvect{\phi}
```

```numpy
squared, shapes = scipy.linalg.eigh(stiffness, mass)
frequencies = np.sqrt(squared)
```

## Sources

- Clough and Penzien (1993), Dynamics of Structures, 2nd ed., McGraw-Hill
