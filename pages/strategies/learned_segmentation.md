# learned_segmentation

Taught in: scientific ml (chapter 4).

Verb: `mask`, a kind of `classification`.
Rung: model.
Layer: general.

A fitted network that labels each cell from its neighbourhood.

## What the name hides

The labels it was trained on, which someone drew with their own idea of where a plume ends, and the neighbourhood it sees, which sets the smallest and the largest object it can find.

## In maths

```text
mₙ = [g_θ(a)ₙ > τ]
```

## Contract

The contract `mask_on_a_field`, shared with [`threshold_mask`](threshold_mask.md).

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `field` | ({element}) | `{amount}` |
| output | `mask` | ({element}) | `1` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `assignment` | `one_label` | `trained_model_available` = True |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `1e4*P` | illustrative |
| memory | `100*P` | illustrative |
| accuracy | `0.0` | illustrative |

## Where it is used

- `chance_of_a_hot_year`, clause `mark_exceedances`: wrong answer (needs trained_model_available = True; declared False).
- `estimate_heat_return_period`, clause `mark_exceedances`: wrong answer (needs trained_model_available = True; declared False).
- `estimate_methane_flux`, clause `mask_plume`: undetermined (needs trained_model_available, which the sentence does not declare).
- `find_heatwave_events`, clause `mark_hot_days`: wrong answer (needs trained_model_available = True; declared False).
- `map_flood_extent`, clause `classify_flooded_cells`: wrong answer (asked for probability; it gives one_label).
- `mask_a_flood_with_a_threshold`, clause `mask_flooded_cells`: wrong answer (needs trained_model_available = True; declared False).
- `track_ocean_eddies`, clause `mark_eddy_cells`: undetermined (needs trained_model_available, which the sentence does not declare).

## In GeoStack

Searched for and not found.
Searched: plumax, radtrax and geotoolz at the commits above, for "unet", "segmentation model" and "segformer". geoops.learn wraps scikit-learn estimators and any callable as operators (SklearnOp, ModelOp); there is no fitted plume-segmentation network.

## Other notations

```tex
\rOut{m_n} = [g_{\rPar{\gvect{\theta}}}(\rIn{\vect{a}})_n > \rPar{\tau}]
```

```python
mask = model(field) > 0.5
```

```jax
def learned_segmentation(
    field: GeoArray["y x"], *, network: Callable, threshold: float = 0.5
) -> GeoArray["y x"]:
    values = jnp.asarray(field.data)
    # g_θ(a), a probability for each cell
    probability = network(values)
    # mₙ = [g_θ(a)ₙ > τ]
    mask = probability > threshold
    return geoops.carrier.wrap_like(field, mask)
```

## Principles it rests on

- `sampling_adequacy`: A result computed from the sampled part of a field says nothing about the part that was not sampled.

## Sources

- Ronneberger, Fischer and Brox (2015), U-Net: Convolutional Networks for Biomedical Image Segmentation, Medical Image Computing and Computer-Assisted Intervention – MICCAI 2015, 234–241, [doi:10.1007/978-3-319-24574-4_28](https://doi.org/10.1007/978-3-319-24574-4_28)
- Vaughan et al. (2024), CH4Net: a deep learning model for monitoring methane super-emitters with Sentinel-2 imagery, Atmospheric Measurement Techniques 17, 2583–2593, [doi:10.5194/amt-17-2583-2024](https://doi.org/10.5194/amt-17-2583-2024)
