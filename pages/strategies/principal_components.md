# principal_components

Also called: PCA, EOF analysis, proper orthogonal decomposition.

Taught in: operators (chapter 11), scientific ml (chapter 2).

Lives: in memory.

Verb: `decompose`, a kind of `transformation`.
Rung: algorithm.
Layer: general.

Find the few patterns that hold most of the variance of a dataset, and describe each sample by how much of each pattern it has.

## What the name hides

That the patterns are perpendicular by construction, not by physics, so only the first is safe to interpret.
That they hold variance, which need not be what matters.
And that neighbouring patterns with similar variance mix freely from one sample of data to the next.

## In maths

```text
X − x̄ = U S Vᵀ;  the patterns are the first r rows of Vᵀ and the amplitudes the first r columns of U S, each pattern signed so its largest loading is positive
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `samples` | ({sample}, {feature}) | `{value}` |
| output | `patterns` | ({mode}, {feature}) | `1` |
| output | `amplitudes` | ({sample}, {mode}) | `{value}` |

Settings: `modes` = `10`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `most_variance_in_fewest_patterns` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `10*n*p**2` | illustrative |
| memory | `2*n*p` | illustrative |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `features_of_a_repeated_track`, clause `write_track_covariance_as_features`: wrong answer (asked for covariance_as_a_product_of_features; it gives most_variance_in_fewest_patterns).
- `how_ill_conditioned_is_the_background`, clause `spectrum_of_background_covariance`: wrong answer (asked for condition_number; it gives most_variance_in_fewest_patterns).
- `how_ill_posed_are_the_unit_plumes`, clause `spectrum_of_unit_plumes`: wrong answer (asked for condition_number; it gives most_variance_in_fewest_patterns).
- `oscillating_sst_modes`, clause `find_oscillating_sst_modes`: wrong answer (asked for modes_with_one_frequency_each; it gives most_variance_in_fewest_patterns).
- `patterns_of_european_summers`, clause `find_summer_patterns`: admitted. It is in the plan selection chose.
- `patterns_of_simulated_plumes`, clause `find_plume_patterns`: admitted. It is in the plan selection chose.

## In GeoStack

**jejjohnson/geotoolz** (GeoStack), read.
- [`fit_pca`](https://github.com/jejjohnson/geotoolz/blob/d66f30608ea1e6c9394b67b78811dbf30a3e9fae/packages/geotoolz-ops/src/geoops/restore/_src/array.py#L516) in `packages/geotoolz-ops/src/geoops/restore/_src/array.py`
- [`eof`](https://github.com/jejjohnson/geotoolz/blob/d66f30608ea1e6c9394b67b78811dbf30a3e9fae/packages/xrtoolz-ops/src/xrops/transforms/_src/eof.py#L10) in `packages/xrtoolz-ops/src/xrops/transforms/_src/eof.py`

**jejjohnson/vardax** (GeoML), read.
- [`eof_basis`](https://github.com/jejjohnson/vardax/blob/03554876a7e98a05007057a85b16ab96bc26ac81/src/vardax/_src/basis/constructors.py#L333) in `src/vardax/_src/basis/constructors.py`

## Other notations

```tex
\rIn{\mat{X}} - \rEst{\bar{\vect{x}}} = \rEst{\mat{U}} \rEst{\mat{S}} \rEst{\mat{V}}^\top
\rOut{\mat{E}} = \text{the first } \rPar{r} \text{ rows of } \rEst{\mat{V}}^\top, \text{ and } \rOut{\mat{A}} = \text{the first } \rPar{r} \text{ columns of } \rEst{\mat{U}} \rEst{\mat{S}}, \text{ each pair signed so the pattern's largest loading is positive}
```

```numpy
left, stretch, patterns = np.linalg.svd(samples - samples.mean(axis=0), full_matrices=False)
```

```jax
def principal_components(
    samples: Float[Array, "sample feature"], *, components: int
) -> tuple[Float[Array, "mode feature"], Float[Array, "sample mode"]]:
    # X − x̄
    centred = samples - einx.mean("[sample] feature", samples)
    # X − x̄ = U S Vᵀ
    left, stretch, right = jnp.linalg.svd(centred, full_matrices=False)
    right = right[:components]
    # a sign per pattern, so its largest loading is positive
    signs = jax.vmap(lambda row: jnp.sign(row[jnp.argmax(jnp.abs(row))]))(right)
    patterns = einx.multiply("mode feature, mode -> mode feature", right, signs)
    # the amplitudes, the first r columns of U S with the same signs
    scale = stretch[:components] * signs
    amplitudes = einx.multiply(
        "sample mode, mode -> sample mode", left[:, :components], scale
    )
    return patterns, amplitudes
```

```rust
fn principal_components(samples: ArrayView2<f64>, components: usize) -> (Array2<f64>, Array2<f64>) {
    // X − x̄
    let centred = &samples - &samples.mean_axis(Axis(0)).unwrap();
    // X − x̄ = U S Vᵀ
    let (left, stretch, right) = centred.svd(true, true).unwrap();
    let (left, right) = (left.unwrap(), right.unwrap());
    // a sign per pattern, so its largest loading is positive
    let signs: Vec<f64> = (0..components)
        .map(|m| {
            let row = right.row(m);
            let largest =
                row.iter().copied().fold(
                    0.0,
                    |best: f64, v| if v.abs() > best.abs() { v } else { best },
                );
            largest.signum()
        })
        .collect();
    let patterns = Array2::from_shape_fn((components, samples.ncols()), |(m, f)| {
        right[[m, f]] * signs[m]
    });
    // the amplitudes, the first r columns of U S with the same signs
    let amplitudes = Array2::from_shape_fn((samples.nrows(), components), |(n, m)| {
        left[[n, m]] * stretch[m] * signs[m]
    });
    (patterns, amplitudes)
}
```

## Principles it rests on

- `sampling_adequacy`: A result computed from the sampled part of a field says nothing about the part that was not sampled.

## Sources

- Pearson (1901), On lines and planes of closest fit to systems of points in space, Philosophical Magazine 2, 559–572, [doi:10.1080/14786440109462720](https://doi.org/10.1080/14786440109462720)
- Hannachi, Jolliffe and Stephenson (2007), Empirical orthogonal functions and related techniques in atmospheric science: A review, International Journal of Climatology 27, 1119–1152, [doi:10.1002/joc.1499](https://doi.org/10.1002/joc.1499)
