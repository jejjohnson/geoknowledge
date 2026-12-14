# michaelis_menten_fit

Also called: Monod fit, saturating uptake.

Taught in: chemistry biology (chapter 17).

A seed: a course teaches it, and no sentence uses it yet.

Lives: in memory.

Verb: `regress`, a kind of `estimation`.
Rung: algorithm.
Layer: general.

Fit the maximum rate and the half-saturation concentration of an uptake that rises with the substrate and saturates, by nonlinear least squares on the rates measured at several concentrations.

## What the name hides

That the form comes from a quasi-steady state of one enzyme and one substrate: a community of microbes, or a second limiting substrate, can look saturating for other reasons.
That the two parameters trade off when no concentration reaches saturation.
That linearised fits (Lineweaver–Burk) weight the smallest rates most.

## In maths

```text
v(S) = V_max S / (K_m + S)
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `concentration` | (sample) | `{concentration}` |
| input | `rate` | (sample) | `{rate}` |
| output | `maximum_rate` | scalar | `{rate}` |
| output | `half_saturation` | scalar | `{concentration}` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `saturating_rate_parameters` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `20*n` | illustrative |
| memory | `n` | illustrative |
| accuracy | `data_dependent` | data dependent |

## In GeoStack

Searched for and not found.
Searched: every GeoStack library at the pins of geostack f0bd6e7, for "michaelis", "monod" and "half_saturation".
No library fits saturating uptake.

## Other notations

```tex
v(S) = \frac{V_\text{max} S}{K_m + S}
```

```numpy
(maximum_rate, half_saturation), _ = scipy.optimize.curve_fit(lambda s, v, k: v * s / (k + s), concentration, rate)
```

## Sources

- Michaelis and Menten (1913), Biochem. Z. 49, 333–369
