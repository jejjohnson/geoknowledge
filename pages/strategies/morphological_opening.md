# morphological_opening

Taught in: algorithms (chapter 6).

Lives: in memory.

Verb: `select`, a kind of `filtering`.
Rung: algorithm.
Layer: general.

Remove from a mask every piece too small to hold a given shape, by eroding it and then dilating what is left.

## What the name hides

The shape and its size, which decide what counts as noise.
And that it also rounds the corners and cuts the thin bridges of what it keeps.

## In maths

```text
A ∘ B = (A ⊖ B) ⊕ B with B the k × k square: erosion keeps a cell when every cell of B round it is in A (nothing beyond the edge is), dilation sets a cell when any cell of B round it is
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `mask` | (cell) | `1` |
| output | `opened` | (cell) | `1` |

Settings: `shape` = `3x3`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `element_set` | `pieces_that_hold_the_shape` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `18*P` | illustrative |
| memory | `2*P` | illustrative |
| accuracy | `0.0` | illustrative |

## Where it is used

- `audit_sample_of_scenes`, clause `sample_scenes_for_audit`: wrong answer (asked for uniform_sample; it gives pieces_that_hold_the_shape).
- `chance_of_a_hot_year`, clause `keep_cluster_peaks`: wrong answer (asked for one_per_cluster; it gives pieces_that_hold_the_shape).
- `choose_scenes_to_label`, clause `pick_scenes_to_label`: wrong answer (asked for most_informative_within_budget; it gives pieces_that_hold_the_shape).
- `choose_the_next_boxes_to_visit`, clause `choose_the_next_boxes`: wrong answer (asked for most_error_removed_by_the_visits; it gives pieces_that_hold_the_shape).
- `clean_a_basin_flood_mask`, clause `open_each_mask_patch`: admitted. It is in the plan selection chose.
- `deduplicate_delivered_detections`, clause `keep_latest_version`: wrong answer (asked for one_row_per_key; it gives pieces_that_hold_the_shape).
- `estimate_heat_return_period`, clause `keep_cluster_peaks`: wrong answer (asked for one_per_cluster; it gives pieces_that_hold_the_shape).
- `find_heatwave_events`, clause `keep_persistent_heat`: wrong answer (asked for all_that_pass; it gives pieces_that_hold_the_shape).
- `find_new_offered_scenes`, clause `check_offers_against_archive`: wrong answer (asked for no_false_negatives; it gives pieces_that_hold_the_shape).
- `find_scenes_over_site`, clause `keep_scenes_in_month`: wrong answer (asked for key_in_range; it gives pieces_that_hold_the_shape).
- `group_detections_into_sources`, clause `flag_new_sources`: wrong answer (asked for none_within_radius; it gives pieces_that_hold_the_shape).
- `invert_basin_emissions`, clause `select_valid_soundings`: wrong answer (asked for all_that_pass; it gives pieces_that_hold_the_shape).
- `latest_granule_of_each_scene`, clause `keep_latest_granule`: wrong answer (asked for one_row_per_key; it gives pieces_that_hold_the_shape).
- `map_methane_column`, clause `select_valid_soundings`: wrong answer (asked for all_that_pass; it gives pieces_that_hold_the_shape).
- `map_sea_surface_height`, clause `select_valid_tracks`: wrong answer (asked for all_that_pass; it gives pieces_that_hold_the_shape).
- `map_sea_surface_height`, clause `select_valid_tracks`: wrong answer (asked for all_that_pass; it gives pieces_that_hold_the_shape).
- `mixed_layer_under_a_float`, clause `find_mixed_layer_depth`: wrong answer (asked for depth_of_mixed_layer; it gives pieces_that_hold_the_shape).
- `scenes_far_from_labelled_sites`, clause `keep_scenes_away_from_labels`: wrong answer (asked for none_within_radius; it gives pieces_that_hold_the_shape).
- `where_does_unemployment_stand_now`, clause `take_the_readings_that_were_out`: wrong answer (asked for one_value_per_row; it gives pieces_that_hold_the_shape).

## In GeoStack

**jejjohnson/geotoolz** (GeoStack), read.
- [`OpenMask`](https://github.com/jejjohnson/geotoolz/blob/d66f30608ea1e6c9394b67b78811dbf30a3e9fae/packages/geotoolz-ops/src/geoops/mask/_src/operators.py#L552) in `packages/geotoolz-ops/src/geoops/mask/_src/operators.py`

How the code differs from this entry:
It is an operator on a GeoArray mask and applies over the trailing spatial axes; the shape is a square of a given size.

## Other notations

```tex
\rEst{A \ominus B} = \{ i : i + b \in \rIn{A} \text{ for every } b \in \rPar{B} \}, \text{ nothing beyond the edge of the } \rPar{H} \times \rPar{W} \text{ grid being in } \rIn{A}
\rOut{A \circ B} = (\rEst{A \ominus B}) \oplus \rPar{B} = \{ i : i - b \in \rEst{A \ominus B} \text{ for some } b \in \rPar{B} \}
```

```scipy
ndimage.binary_opening(mask, structure=np.ones((3, 3)))
```

```jax
def morphological_opening(
    mask: Bool[Array, "cell"], *, shape: tuple[int, int], size: int = 3
) -> Bool[Array, "cell"]:
    grid = einx.rearrange("(row column) -> row column", mask, row=shape[0])
    half = size // 2

    def shifted(cells):
        # the k × k square round every cell, nothing beyond the edge
        padded = jnp.pad(cells, half, constant_values=False)
        return jnp.stack(
            [
                padded[dy : dy + shape[0], dx : dx + shape[1]]
                for dy in range(size)
                for dx in range(size)
            ]
        )

    # A ⊖ B: every cell of the square in the mask
    eroded = jnp.all(shifted(grid), axis=0)
    # (A ⊖ B) ⊕ B: any cell of the square in the erosion
    opened = jnp.any(shifted(eroded), axis=0)
    return einx.rearrange("row column -> (row column)", opened)
```

```rust
fn morphological_opening(
    mask: ArrayView1<bool>,
    shape: (usize, usize),
    size: usize,
) -> Array1<bool> {
    let (rows, columns) = shape;
    let half = (size / 2) as isize;
    // a cell of the square round (r, c), nothing beyond the edge
    let at = |cells: &Array1<bool>, r: isize, c: isize| {
        r >= 0
            && c >= 0
            && (r as usize) < rows
            && (c as usize) < columns
            && cells[r as usize * columns + c as usize]
    };
    let square = move || (-half..=half).flat_map(move |dy| (-half..=half).map(move |dx| (dy, dx)));
    let cell = |i: usize| ((i / columns) as isize, (i % columns) as isize);
    let mask = mask.to_owned();
    // A ⊖ B: every cell of the square in the mask
    let eroded = Array1::from_shape_fn(rows * columns, |i| {
        let (r, c) = cell(i);
        square().all(|(dy, dx)| at(&mask, r + dy, c + dx))
    });
    // (A ⊖ B) ⊕ B: any cell of the square in the erosion
    Array1::from_shape_fn(rows * columns, |i| {
        let (r, c) = cell(i);
        square().any(|(dy, dx)| at(&eroded, r + dy, c + dx))
    })
}
```

## Sources

- Haralick, Sternberg and Zhuang (1987), Image Analysis Using Mathematical Morphology, IEEE Transactions on Pattern Analysis and Machine Intelligence PAMI-9, 532–550, [doi:10.1109/TPAMI.1987.4767941](https://doi.org/10.1109/TPAMI.1987.4767941)
