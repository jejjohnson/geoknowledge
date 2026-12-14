# keeling_plot

Also called: two-end-member mixing line.

Taught in: chemistry biology (chapter 25).

A seed: a course teaches it, and no sentence uses it yet.

Lives: in memory.

Verb: `regress`, a kind of `estimation`.
Rung: algorithm.
Layer: general.

The isotopic signature of the source that adds to a background: the intercept of the measured δ against the reciprocal of the concentration.

## What the name hides

That there is one source and one steady background: two sources mixing give the signature of their blend, and a background that drifts over the samples bends the line.
That the intercept is an extrapolation, uncertain when the concentrations span little, and that ordinary least squares biases it when the concentration has errors.

## In maths

```text
δ = δ_s + C_b (δ_b − δ_s) / C
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `concentration` | (sample) | `{concentration}` |
| input | `delta` | (sample) | `permil` |
| output | `source_signature` | scalar | `permil` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `isotopic_signature_of_a_source` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `n` | illustrative |
| memory | `n` | illustrative |
| accuracy | `data_dependent` | data dependent |

## In GeoStack

Searched for and not found.
Searched: every GeoStack library at the pins of geostack f0bd6e7, for "keeling", "isotope", "delta13" and "mixing_line".
No library handles isotopic ratios.

## Other notations

```tex
\delta = \delta_s + \frac{C_b (\delta_b - \delta_s)}{C}
```

```numpy
source_signature = np.polyfit(1.0 / concentration, delta, 1)[1]
```

## Sources

- Keeling (1958), Geochim. Cosmochim. Acta 13, 322–334
- Pataki et al. (2003), Global Biogeochem. Cycles 17, 1022
