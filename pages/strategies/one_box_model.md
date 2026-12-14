# one_box_model

Also called: box model, residence time.

Taught in: chemistry biology (chapter 24).

A seed: a course teaches it, and no sentence uses it yet.

Lives: in memory.

Verb: `forecast`, a kind of `simulation`.
Rung: model.
Layer: general.

Carry the burden of a well-mixed reservoir forward in time: what enters, minus the burden over its lifetime.

## What the name hides

That the reservoir is well mixed and the lifetime constant: methane's lifetime grows as methane uses up OH, so a pulse decays more slowly than the steady lifetime says.
That a hemisphere or a layer that mixes slowly needs a second box.

## In maths

```text
dM/dt = E − M / τ
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `emissions` | (time) | `{mass} s-1` |
| input | `initial_burden` | scalar | `{mass}` |
| output | `burden` | (time) | `{mass}` |

Settings: `lifetime_years` = `9.1`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `function` | `burden_over_time` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `T` | illustrative |
| memory | `T` | illustrative |
| accuracy | `data_dependent` | data dependent |

## In GeoStack

Searched for and not found.
Searched: every GeoStack library at the pins of geostack f0bd6e7, for "box_model", "one_box", "lifetime" and "burden". plumax's inversions estimate sources from columns, not a global burden; no library steps a well-mixed reservoir.

## Other notations

```tex
\frac{\mathrm{d}M}{\mathrm{d}t} = E - \frac{M}{\tau}
```

```numpy
burden = scipy.integrate.solve_ivp(lambda t, m: np.interp(t, times, emissions) - m / lifetime, (times[0], times[-1]), [initial_burden], t_eval=times).y[0]
```

## Sources

- Jacob (1999), Introduction to Atmospheric Chemistry, Princeton University Press
