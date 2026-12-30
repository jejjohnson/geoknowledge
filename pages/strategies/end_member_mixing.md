# end_member_mixing

Also called: end-member mixing analysis, hydrograph separation.

Taught in: chemistry biology (chapter 25).

Lives: in memory.

Verb: `quantify_source`, a kind of `inversion`.
Rung: primitive.
Layer: general.

What share of a mixture each of its known sources supplied, from tracers that travel through the mixing unchanged: the shares that reproduce every tracer and add to one.

## What the name hides

That the tracers are conservative and the sources are the right ones, measured where they enter: a tracer that reacts, settles or evaporates on the way, or a source left out, shows up as a share outside nought and one rather than as an error.
That two sources with nearly the same chemistry cannot be told apart, which is the condition number of the table, and that a share is no more certain than the spread within each source, which one sample of each does not measure.

## In maths

```text
minimise || A w - c ||^2 over w with the row of ones appended to A and a one to c, so the shares reproduce each tracer and sum to one; exactly determined when the tracers are one fewer than the sources
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `source_tracers` | ({tracer}, {source}) | `{concentration}` |
| input | `mixture_tracers` | ({tracer}) | `{concentration}` |
| output | `shares` | ({source}) | `1` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `shares_of_the_sources` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `m*k` | illustrative |
| memory | `m*k` | illustrative |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `estimate_methane_flux`, clause `quantify_flux`: wrong answer (asked for calibrated_interval; it gives shares_of_the_sources).
- `how_much_magma_is_under_the_field`, clause `volume_from_the_uplift`: wrong answer (asked for least_squared_misfit; it gives shares_of_the_sources).
- `how_much_of_the_river_came_from_the_volcano`, clause `what_share_each_water_supplied`: admitted. It is in the plan selection chose.
- `invert_basin_emissions`, clause `invert_emissions_analytically`: wrong answer (asked for calibrated_interval; it gives shares_of_the_sources).

## In GeoStack

**jejjohnson/functax** (Core), read.
- [`least_squares`](https://github.com/jejjohnson/functax/blob/32f1674fb12ce68f9419329767faf1895893ac21/src/functax/_src/project/_linear.py#L67) in `src/functax/_src/project/_linear.py`

How the code differs from this entry:
It is the solve this method ends in and not the method: it minimises the misfit of a design matrix against data, by QR with no ridge, which is exactly what the shares are found by.
What it does not do is build the matrix: the row of ones that makes the shares add to one, and the one appended to the sample, are this entry's, and so is reading a share outside nought and one as a source left out rather than as a number.
Its design matrix is a basis evaluated at sites, which is dimensionless; here its columns are concentrations, one source each.

## Other notations

```tex
\rOut{w_s} = \arg\min_{\vect{w}} \left\| \begin{bmatrix} \rIn{A_{ks}} \\ \rPar{\vect{1}}^{\mathsf{T}} \end{bmatrix} \vect{w} - \begin{bmatrix} \rIn{c_k} \\ 1 \end{bmatrix} \right\|^2
```

```numpy
shares = np.linalg.lstsq(
    np.vstack([source_tracers, np.ones(source_tracers.shape[1])]),
    np.append(mixture_tracers, 1.0),
    rcond=None,
)[0]
```

```jax
def end_member_mixing(
    source_tracers: Float[Array, "tracer source"], mixture_tracers: Float[Array, "tracer"]
) -> Float[Array, "source"]:
    # the tracers, then the row that makes the shares add to one
    rows = jnp.vstack([source_tracers, jnp.ones(source_tracers.shape[1])])
    wanted = jnp.append(mixture_tracers, 1.0)
    shares, *_ = jnp.linalg.lstsq(rows, wanted, rcond=None)
    return shares
```

```rust
fn end_member_mixing(source_tracers: ArrayView2<f64>, mixture_tracers: ArrayView1<f64>) -> Array1<f64> {
    // the tracers, then the row that makes the shares add to one
    let sources = source_tracers.ncols();
    let mut rows = Array2::ones((source_tracers.nrows() + 1, sources));
    rows.slice_mut(s![..source_tracers.nrows(), ..]).assign(&source_tracers);
    let mut wanted = Array1::ones(mixture_tracers.len() + 1);
    wanted.slice_mut(s![..mixture_tracers.len()]).assign(&mixture_tracers);
    rows.least_squares(&wanted).unwrap().solution
}
```

## Sources

- Christophersen and Hooper (1992), Multivariate analysis of stream water chemical data: The use of principal components analysis for the end-member mixing problem, Water Resources Research 28, 99-107, [doi:10.1029/91WR02518](https://doi.org/10.1029/91WR02518) (the method, and how many sources the tracers can carry)
- Hooper (2003), Diagnostic tools for mixing models of stream water chemistry, Water Resources Research 39, [doi:10.1029/2002WR001528](https://doi.org/10.1029/2002WR001528) (how to tell whether the sources chosen can explain the samples at all)
