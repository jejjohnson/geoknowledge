# masked_sum

Verb: `integrate`, a kind of `accumulation`.
Rung: primitive.
Layer: general.

Total of a field over the cells of a mask, times the cell area.

## What the name hides

That every cell of the mask counts in full and every cell outside it not at all: a mask that is too tight drops the edges of the field, and one that is too wide adds noise and background.

## In maths

```text
m = A Σ_{n ∈ ℳ} aₙ
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `field` | ({element}) | `{density}` |
| input | `mask` | ({element}) | `1` |
| output | `total` | scalar | `{total}` |

## What it can answer

Nothing on its own: it is a step inside other methods.

## Where it is used

A step of [`ime_flux`](ime_flux.md).

## In GeoStack

**jejjohnson/plumax** (GeoModels), read.
- [`IMEEstimate`](https://github.com/jejjohnson/plumax/blob/2a337fc68a48c6e2b15ed0570c6f9c4aafc48276/src/plumax/geo/_src/plume.py#L802) in `src/plumax/geo/_src/plume.py`

How the code differs from this entry:
The sum is inside IMEEstimate and is returned as ime_kg; it is not a function of its own.

## Other notations

```tex
\rOut{m} = \rCon{A} \sum_{n \in \rIn{\mathcal{M}}} \rIn{a_n}
```

```numpy
field[mask].sum() * cell_area
```

```sql
SELECT SUM(value) * :cell_area FROM field WHERE in_mask
```

```jax
def masked_sum(field: GeoArray["y x"], mask: GeoArray["y x"]) -> Float[Array, ""]:
    a, b, _, d, e, _ = field.transform
    # A = |a e − b d|
    cell_area = abs(a * e - b * d)
    inside = jnp.where(jnp.asarray(mask.data), jnp.asarray(field.data), 0.0)
    # m = A ∑_{n ∈ ℳ} aₙ
    total = cell_area * einx.sum("[y x]", inside)
    return total
```

```rust
fn masked_sum(field: &GeoArray<f64>, mask: &GeoArray<bool>) -> f64 {
    let [a, b, _, d, e, _] = field.transform;
    // A = |a e − b d|
    let cell_area = (a * e - b * d).abs();
    // m = A ∑_{n ∈ ℳ} aₙ
    let inside: f64 =
        Zip::from(&field.data).and(&mask.data).fold(
            0.0,
            |total, &value, &kept| if kept { total + value } else { total },
        );
    cell_area * inside
}
```

## Sources

- Varon et al. (2018), Quantifying methane point sources from fine-scale satellite observations of atmospheric methane plumes, Atmospheric Measurement Techniques 11, 5673–5686, [doi:10.5194/amt-11-5673-2018](https://doi.org/10.5194/amt-11-5673-2018) (the integrated mass enhancement: the plume's mass summed over its mask)
