# voigt_line_shape

Also called: Voigt profile, Faddeeva function.

Taught in: physics (chapter 23).

A seed: a course teaches it, and no sentence uses it yet.

Lives: in memory.

Verb: `observe`, a kind of `transformation`.
Rung: primitive.
Layer: general.

The shape of an absorption line broadened both by the motion of the molecules (Doppler, Gaussian) and by their collisions (pressure, Lorentzian): the convolution of the two, computed through the Faddeeva function.

## What the name hides

That the line's width and centre depend on pressure and temperature, from line parameters (such as HITRAN's) that carry errors of their own.
That far wings and line mixing, which matter for methane's dense bands, are outside it.

## In maths

```text
V(ν; σ, γ) = Re w((ν − ν₀ + iγ) / (σ√2)) / (σ√(2π))
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `wavenumber` | ({wavelength}) | `cm-1` |
| input | `centre` | scalar | `cm-1` |
| input | `doppler_width` | scalar | `cm-1` |
| input | `lorentz_width` | scalar | `cm-1` |
| output | `profile` | ({wavelength}) | `cm` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `function` | `line_shape_per_wavenumber` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `40*W` | illustrative |
| memory | `W` | illustrative |
| accuracy | `1e-6` | illustrative |

## In GeoStack

Searched for and not found.
Searched: radtrax (8c49ff1), radiomax (aed318f) and geophysix (fd978d0), for "voigt", "faddeeva", "humlicek" and "line_shape". radtrax's synthetic spectroscopy sums Lorentzian lines in a private helper (radtrax/spectroscopy/synthetic.py, _lorentz_sum); no public function gives a Voigt profile.

## Other notations

```tex
V(\nu; \sigma, \gamma) = \frac{\op{Re} w(z)}{\sigma \sqrt{2 \pi}}
z = \frac{\nu - \nu_0 + i \gamma}{\sigma \sqrt{2}}
```

```numpy
profile = scipy.special.voigt_profile(wavenumber - centre, doppler_width, lorentz_width)
```

## Sources

- Armstrong (1967), J. Quant. Spectrosc. Radiat. Transfer 7, 61–88
