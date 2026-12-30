# band_ratio_index

Verb: `retrieve`, a kind of `inversion`.
Rung: primitive.
Layer: general.

Ratio of an absorbing channel to a reference channel, as a unitless indicator of the absorber.

## What the name hides

That every other difference between the two channels is read as the absorber: a surface brighter in one channel than the other, aerosol, and the instrument's own calibration.
A dark or bright surface moves the ratio as much as a plume does.

## In maths

```text
rₙ = y_{n, j_abs} / y_{n, j_ref}
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `samples` | (obs, channel) | `{signal}` |
| output | `index` | (obs) | `1` |

Settings: `absorbing_channel` = `None`, `reference_channel` = `None`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `relative_index` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `P` | illustrative |
| memory | `P` | illustrative |
| accuracy | `0.50` | illustrative |

## Where it is used

- `detect_methane_plume`, clause `retrieve_column`: wrong answer (asked for physical_units; it gives relative_index).
- `estimate_methane_flux`, clause `retrieve_column`: wrong answer (asked for physical_units; it gives relative_index).
- `how_far_will_the_water_table_fall_if_we_pump_this_much`, clause `how_easily_the_ground_passes_water_here`: wrong answer (asked for conductivity_of_the_ground; it gives relative_index).
- `how_old_is_the_water_from_this_spring`, clause `how_easily_the_ground_passes_water_here`: wrong answer (asked for conductivity_of_the_ground; it gives relative_index).
- `when_will_the_village_wells_feel_the_pump`, clause `how_easily_the_ground_passes_water_here`: wrong answer (asked for conductivity_of_the_ground; it gives relative_index).

## In GeoStack

**jejjohnson/radtrax** (GeoModels), read.
- [`swir_contrast`](https://github.com/jejjohnson/radtrax/blob/2b0a2ddfc1499987d383d0c215745d9b9c243268/src/radtrax/retrieval/mbmp.py#L99) in `src/radtrax/retrieval/mbmp.py`
- [`mbsp_signal`](https://github.com/jejjohnson/radtrax/blob/2b0a2ddfc1499987d383d0c215745d9b9c243268/src/radtrax/retrieval/mbmp.py#L172) in `src/radtrax/retrieval/mbmp.py`
- [`mbmp_signal`](https://github.com/jejjohnson/radtrax/blob/2b0a2ddfc1499987d383d0c215745d9b9c243268/src/radtrax/retrieval/mbmp.py#L196) in `src/radtrax/retrieval/mbmp.py`

How the code differs from this entry:
The code works on two named short-wave infrared bands and fits a scale factor between them on a background mask before taking the log ratio.
It also has a multi-pass form that compares with a reference scene of the same place.

## Other notations

```tex
\rOut{r_n} = \frac{\rIn{y}_{n, \rPar{j_\text{abs}}}}{\rIn{y}_{n, \rPar{j_\text{ref}}}}
```

```numpy
y[:, absorbing] / y[:, reference]
```

```jax
def band_ratio_index(
    samples: Float[Array, "obs channel"], *, absorbing: int, reference: int
) -> Float[Array, "obs"]:
    absorbed = samples[:, absorbing]
    referenced = samples[:, reference]
    # rₙ = y_{n, j_abs} / y_{n, j_ref}
    index = absorbed / referenced
    return index
```

```rust
fn band_ratio_index(samples: ArrayView2<f64>, absorbing: usize, reference: usize) -> Array1<f64> {
    // rₙ = y_{n, j_abs} / y_{n, j_ref}
    &samples.column(absorbing) / &samples.column(reference)
}
```

## Sources

- Bradley et al. (2011), Detection of marine methane emissions with AVIRIS band ratios, Geophysical Research Letters 38, L10702, [doi:10.1029/2011GL046729](https://doi.org/10.1029/2011GL046729)
