# exceeds_reference

Verb: `mask`, a kind of `classification`.
Rung: primitive.
Layer: general.

Mark the elements whose value is above a reference value.

## What the name hides

Where the reference comes from.
A threshold from the scene's own statistics is another method (threshold_above_background); here it is handed in.

## In maths

```text
b_i = [a_i > r]
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `field` | ({element}) | `{value}` |
| input | `reference` | scalar | `{value}` |
| output | `above` | ({element}) | `1` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `assignment` | `one_label_per_cell` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `n` | illustrative |
| memory | `n` | illustrative |
| accuracy | `0.0` | illustrative |

## Where it is used

- `estimate_heat_return_period`, clause `mark_exceedances`: admitted. A feasible plan uses it, but a faster one was chosen.
- `estimate_methane_flux`, clause `mask_plume`: unbound (no binding from the clause's nouns to its contract).
- `find_heatwave_events`, clause `mark_hot_days`: admitted. It is in the plan selection chose.
- `map_flood_extent`, clause `classify_flooded_cells`: wrong answer (asked for probability_per_cell; it gives one_label_per_cell).
- `mask_a_flood_with_a_threshold`, clause `mask_flooded_cells`: admitted. It is in the plan selection chose.
- `track_ocean_eddies`, clause `mark_eddy_cells`: admitted. It is in the plan selection chose.

## In GeoStack

**jejjohnson/geotoolz** (GeoStack), read.
- [`threshold_mask`](https://github.com/jejjohnson/geotoolz/blob/d66f30608ea1e6c9394b67b78811dbf30a3e9fae/packages/geotoolz-ops/src/geoops/segment/_src/array.py#L153) in `packages/geotoolz-ops/src/geoops/segment/_src/array.py`

How the code differs from this entry:
The reference may also be Otsu's threshold or a percentile of the field, resolved from the data (another method, threshold_above_background's kind); a number is used as given.
A cell with no value is never marked. pyrox-xtreme only counts and summarises exceedances within blocks of time and returns no marked field.

## Other notations

```tex
b_i = [a_i > r]
```

```numpy
field > reference
```
