# cellwise_threshold

Verb: `mask`, a kind of `classification`.
Rung: primitive.
Layer: general.

Mark each cell whose value is above a threshold, every cell on its own.

## What the name hides

The threshold itself, which the caller sets; and that a cell is judged alone, so a lone noisy cell is marked as readily as one inside a large region.
A cell with no value is never marked.

## In maths

```text
b_i = [a_i > τ]
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `field` | (cell) | `{amount}` |
| output | `mask` | (cell) | `1` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `assignment` | `one_label_per_cell` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `P` | illustrative |
| memory | `2*P` | illustrative |
| accuracy | `0.0` | illustrative |

## Where it is used

- `estimate_heat_return_period`, clause `mark_exceedances`: unbound (no binding from the clause's nouns to its contract).
- `estimate_methane_flux`, clause `mask_plume`: unbound (no binding from the clause's nouns to its contract).
- `find_heatwave_events`, clause `mark_hot_days`: unbound (no binding from the clause's nouns to its contract).
- `map_flood_extent`, clause `classify_flooded_cells`: wrong answer (asked for probability_per_cell; it gives one_label_per_cell).
- `mask_a_flood_with_a_threshold`, clause `mask_flooded_cells`: admitted. It is in the plan selection chose.
- `track_ocean_eddies`, clause `mark_eddy_cells`: unbound (no binding from the clause's nouns to its contract).

## In GeoStack

**jejjohnson/geotoolz** (GeoStack), read.
- [`threshold_mask`](https://github.com/jejjohnson/geotoolz/blob/d66f30608ea1e6c9394b67b78811dbf30a3e9fae/packages/geotoolz-ops/src/geoops/segment/_src/array.py#L153) in `packages/geotoolz-ops/src/geoops/segment/_src/array.py`

How the code differs from this entry:
The threshold may also be Otsu's or a percentile of the field, resolved from the data; a number is used as given.

## Other notations

```tex
b_i = [a_i > \tau]
```

```numpy
mask = field > threshold
```
