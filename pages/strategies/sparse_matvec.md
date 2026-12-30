# sparse_matvec

Taught in: data structures (chapter 7).

Lives: in memory.

Verb: `observe`, a kind of `transformation`.
Rung: primitive.
Layer: general.

Multiply a mostly-zero matrix by a vector, touching only the entries that are stored.

## What the name hides

The storage format, which decides what is fast: rows are quick in one, columns in another, and changing entries is slow in both.
And that an entry stored twice is added to itself.

## In maths

```text
y_i = Σ_{j ∈ nz(i)} A_ij x_j
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `vector` | ({column}) | `{value}` |
| output | `product` | ({row}) | `{signal}` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `exact_product` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `2*Z` | illustrative |
| memory | `2*Z` | illustrative |
| accuracy | `0.0` | illustrative |

## Where it is used

- `blur_a_simulated_scene`, clause `blur_by_point_spread`: wrong answer (asked for same_weights_everywhere; it gives exact_product).
- `footprints_for_a_week_at_a_tower`, clause `compute_tower_footprints`: wrong answer (asked for linear_response_matrix; it gives exact_product).
- `footprints_for_a_year_at_four_towers`, clause `compute_tower_footprints`: wrong answer (asked for linear_response_matrix; it gives exact_product).
- `how_wide_the_pixels_of_one_sweep_are`, clause `widths_across_the_sweep`: wrong answer (asked for smallest_resolved_scale; it gives exact_product).
- `invert_basin_emissions`, clause `build_transport_jacobian`: wrong answer (asked for linear_response_matrix; it gives exact_product).
- `model_heights_at_the_tracks`, clause `sample_model_at_tracks`: admitted. It is in the plan selection chose.
- `plume_from_unit_sources`, clause `superpose_unit_plumes`: wrong answer (asked for sum_of_unit_responses; it gives exact_product).
- `radiance_at_instrument_resolution`, clause `convolve_with_line_shape`: wrong answer (asked for same_weights_everywhere; it gives exact_product).
- `smooth_an_sst_map`, clause `smooth_sst_map`: wrong answer (asked for same_weights_everywhere; it gives exact_product).

## In GeoStack

Searched for and not found.
Searched: The four capability indexes and the source of the libraries under references/, at their pinned commits, for: sparse, bcoo, csr, spmv.
Sparse arrays are used inline in gridax's multigrid and xrops' regridding, and no function is the product.

## Other notations

```tex
\rOut{y_i} = \sum_{j \in \rEst{nz(i)}} \rPar{\mat{A}}_{ij} \rIn{x_j}
```

```scipy
product = matrix @ vector  # matrix: sparse.csr_array
```

```jax
def sparse_matvec(
    vector: Float[Array, "column"],
    *,
    indptr: Int[Array, "row_and_one"],
    indices: Int[Array, "stored"],
    data: Float[Array, "stored"],
) -> Float[Array, "row"]:
    rows = indptr.size - 1
    # the row of every stored value
    row_of = jnp.repeat(
        jnp.arange(rows), jnp.diff(indptr), total_repeat_length=data.size
    )
    # y_i = Σ_{j ∈ nz(i)} A_ij x_j
    product = jax.ops.segment_sum(data * vector[indices], row_of, num_segments=rows)
    return product
```

```rust
fn sparse_matvec(
    vector: ArrayView1<f64>,
    indptr: &[usize],
    indices: &[usize],
    data: &[f64],
) -> Array1<f64> {
    // y_i = Σ_{j ∈ nz(i)} A_ij x_j, row i's stored values between indptr_i and indptr_{i+1}
    Array1::from_shape_fn(indptr.len() - 1, |i| {
        (indptr[i]..indptr[i + 1])
            .map(|k| data[k] * vector[indices[k]])
            .sum()
    })
}
```

## Sources

- Bell and Garland (2009), Implementing sparse matrix-vector multiplication on throughput-oriented processors, Proceedings of the Conference on High Performance Computing Networking, Storage and Analysis, 1–11, [doi:10.1145/1654059.1654078](https://doi.org/10.1145/1654059.1654078)
