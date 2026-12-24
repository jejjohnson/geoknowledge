# threshold_above_background

Verb: `mask`, a kind of `classification`.
Rung: primitive.
Layer: general.

Mark the cells that stand more than k background standard deviations above the median.

## What the name hides

The k, which trades false cells against missed ones, and that the background is one median and one spread for the whole field, which is wrong where the background changes across it.

## In maths

```text
bₙ = [aₙ > median(a) + k σ],  σ = 1.4826 · median(|a − median(a)|)
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `field` | ({element}) | `{amount}` |
| output | `above` | ({element}) | `1` |

## What it can answer

Nothing on its own: it is a step inside other methods.

## Where it is used

A step of [`connected_excess_test`](connected_excess_test.md), [`threshold_mask`](threshold_mask.md).

## In GeoStack

**jejjohnson/geotoolz** (GeoStack), read.
- [`threshold_mask`](https://github.com/jejjohnson/geotoolz/blob/d66f30608ea1e6c9394b67b78811dbf30a3e9fae/packages/geotoolz-ops/src/geoops/segment/_src/array.py#L153) in `packages/geotoolz-ops/src/geoops/segment/_src/array.py`
- [`resolve_threshold`](https://github.com/jejjohnson/geotoolz/blob/d66f30608ea1e6c9394b67b78811dbf30a3e9fae/packages/geotoolz-ops/src/geoops/segment/_src/array.py#L114) in `packages/geotoolz-ops/src/geoops/segment/_src/array.py`

How the code differs from this entry:
The threshold is absolute, Otsu's or a percentile; there is no k-sigma rule.

## Other notations

```tex
\rEst{\sigma} = 1.4826 \op{median}(\vert \rIn{\vect{a}} - \op{median}(\rIn{\vect{a}}) \vert)
\rOut{b_n} = [\rIn{a_n} > \op{median}(\rIn{\vect{a}}) + \rPar{k} \rEst{\sigma}]
```

```numpy
centre = np.median(field)
spread = 1.4826 * np.median(np.abs(field - centre))
above = field > centre + k * spread
```

```jax
def threshold_above_background(
    field: Float[Array, "element"], *, k: float = 2.0
) -> Bool[Array, "element"]:
    centre = jnp.median(field)
    # σ = 1.4826 median(|a − median(a)|)
    spread = 1.4826 * jnp.median(jnp.abs(field - centre))
    # bₙ = [aₙ > median(a) + k σ]
    above = field > centre + k * spread
    return above
```

```rust
fn threshold_above_background(field: ArrayView1<f64>, k: f64) -> Array1<bool> {
    let centre = median(field.to_vec());
    // σ = 1.4826 median(|a − median(a)|)
    let spread = 1.4826 * median(field.iter().map(|v| (v - centre).abs()).collect());
    // bₙ = [aₙ > median(a) + k σ]
    field.mapv(|value| value > centre + k * spread)
}

fn median(mut values: Vec<f64>) -> f64 {
    values.sort_by(|a, b| a.partial_cmp(b).unwrap());
    let middle = values.len() / 2;
    if values.len() % 2 == 0 {
        (values[middle - 1] + values[middle]) / 2.0
    } else {
        values[middle]
    }
}
```

## Sources

- Rousseeuw and Croux (1993), Alternatives to the Median Absolute Deviation, Journal of the American Statistical Association 88, 1273–1283, [doi:10.1080/01621459.1993.10476408](https://doi.org/10.1080/01621459.1993.10476408) (the spread as 1.4826 times the median absolute deviation)
- Leys et al. (2013), Detecting outliers: Do not use standard deviation around the mean, use absolute deviation around the median, Journal of Experimental Social Psychology 49, 764–766, [doi:10.1016/j.jesp.2013.03.013](https://doi.org/10.1016/j.jesp.2013.03.013)
