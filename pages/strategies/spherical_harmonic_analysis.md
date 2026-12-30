# spherical_harmonic_analysis

Also called: spherical harmonic transform, degree and order coefficients, Fourier on a sphere.

Taught in: maths (chapter 9).

A seed: a course teaches it, and no sentence uses it yet.

Lives: in memory.

Verb: `decompose`, a kind of `transformation`.
Rung: algorithm.
Layer: general.

Write a field on a globe as a sum of patterns from broad to fine: along each circle of latitude by waves in longitude, and from pole to pole by weighing each latitude against a Legendre function.

## What the name hides

That the field is on the latitudes of a Gauss grid, north first, whose places and weights are chosen so the sums are exact, and on evenly spaced longitudes from zero: another grid has to be brought to this one first.
That it is exact only up to a degree below the number of latitudes and below half the number of longitudes, and finer detail is folded onto the coarse terms.
That the patterns are scaled as geodesy scales them, to a mean square of one: other fields scale them differently, and a table of coefficients means nothing until one knows which.
Gravity at a height also needs each degree damped, which is another step.

## In maths

```text
C_lm = (1/2) Σ_j w_j P̄_lm(sin φ_j) (1/N) Σ_k f_jk cos(m λ_k), and S_lm the same with the sine
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `field` | ({latitude}, {longitude}) | `{value}` |
| output | `cosine_terms` | ({degree}, {order}) | `{value}` |
| output | `sine_terms` | ({degree}, {order}) | `{value}` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `share_of_each_pattern_on_a_sphere` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `3*J*L**2` | derived: one Legendre function and two sums for each pattern at each latitude, after the waves in longitude |
| memory | `J*L` | derived: the waves of each latitude |
| accuracy | `0.0` | illustrative |

## In GeoStack

**jejjohnson/functax** (Core), read.
- [`SphericalHarmonicTransform`](https://github.com/jejjohnson/functax/blob/57a96d23a50f371e9c5b03bd5ea72615378a64fc/src/functax/_src/transform/_sht.py#L70) in `src/functax/_src/transform/_sht.py`

How the code differs from this entry:
The same analysis on the same grid with the matrices built once, and with its inverse.
Its patterns are orthonormal, so its coefficients are larger by the root of four pi, and they come as one list rather than two triangles.

## Other notations

```tex
\rOut{C_{lm}} = \frac{1}{2} \sum_j \rEst{w_j} \rEst{\bar{P}_{lm}}(\sin \phi_j) \frac{1}{N} \sum_k \rIn{f_{jk}} \cos \frac{2 \pi m k}{N}, \text{ } m \leq l \leq \rPar{L}
\rOut{S_{lm}} = \frac{1}{2} \sum_j \rEst{w_j} \rEst{\bar{P}_{lm}}(\sin \phi_j) \frac{1}{N} \sum_k \rIn{f_{jk}} \sin \frac{2 \pi m k}{N}
```

```numpy
rows, columns = field.shape
# the Gauss latitudes, north first, and their weights
sine, weight = np.polynomial.legendre.leggauss(rows)
sine, weight = sine[::-1], weight[::-1]
# (1/N) Σ_k f e^{−imλ}, whose parts are the cosine sum and less the sine sum
waves = np.fft.rfft(field, axis=1)[:, : max_degree + 1] / columns
terms = np.zeros((max_degree + 1, max_degree + 1), dtype=complex)
sectoral = np.ones(rows)
for m in range(max_degree + 1):
    if m > 0:
        # P̄_mm from the order before it, in steps of cos φ
        sectoral = sectoral * np.sqrt((1.0 - sine**2) * (2 * m + 1) / (2 * m if m > 1 else 1))
    before, legendre = np.zeros(rows), sectoral
    for degree in range(m, max_degree + 1):
        terms[degree, m] = 0.5 * (weight * legendre * waves[:, m]).sum()
        # P̄ of the next degree from the last two
        l = degree + 1
        up = np.sqrt((2 * l - 1) * (2 * l + 1) / ((l - m) * (l + m)))
        down = np.sqrt((2 * l + 1) * (l + m - 1) * (l - m - 1) / ((l - m) * (l + m) * (2 * l - 3))) if l > m + 1 else 0.0
        before, legendre = legendre, up * sine * legendre - down * before
cosine_terms, sine_terms = terms.real, -terms.imag
```

```jax
def spherical_harmonic_analysis(
    field: Float[Array, "latitude longitude"],
    *,
    max_degree: int,
) -> tuple[Float[Array, "degree order"], Float[Array, "degree order"]]:
    rows, columns = field.shape
    # the Gauss latitudes, north first, and their weights, fixed by the shape
    sine, weight = (jnp.asarray(nodes[::-1]) for nodes in np.polynomial.legendre.leggauss(rows))
    # (1/N) Σ_k f e^{−imλ}, whose parts are the cosine sum and less the sine sum
    waves = jnp.fft.rfft(field, axis=1)[:, : max_degree + 1] / columns
    terms = jnp.zeros((max_degree + 1, max_degree + 1), dtype=waves.dtype)
    sectoral = jnp.ones(rows)
    for m in range(max_degree + 1):
        if m > 0:
            # P̄_mm from the order before it, in steps of cos φ
            ratio = (2 * m + 1) / (2 * m if m > 1 else 1)
            sectoral = sectoral * jnp.sqrt((1.0 - sine**2) * ratio)
        before, legendre = jnp.zeros(rows), sectoral
        for degree in range(m, max_degree + 1):
            terms = terms.at[degree, m].set(0.5 * (weight * legendre * waves[:, m]).sum())
            # P̄ of the next degree from the last two
            l = degree + 1
            share = (l - m) * (l + m)
            up = ((2 * l - 1) * (2 * l + 1) / share) ** 0.5
            down = ((2 * l + 1) * (l + m - 1) * (l - m - 1) / (share * (2 * l - 3))) ** 0.5 if l > m + 1 else 0.0
            before, legendre = legendre, up * sine * legendre - down * before
    cosine_terms, sine_terms = terms.real, -terms.imag
    return cosine_terms, sine_terms
```

## Principles it rests on

- `sampling_adequacy`: A result computed from the sampled part of a field says nothing about the part that was not sampled.

## Sources

- Wieczorek and Meschede (2018), SHTools: tools for working with spherical harmonics, Geochemistry, Geophysics, Geosystems 19, 2574-2592, [doi:10.1029/2018GC007529](https://doi.org/10.1029/2018GC007529)
- Driscoll and Healy (1994), Computing Fourier transforms and convolutions on the 2-sphere, Advances in Applied Mathematics 15, 202-250, [doi:10.1006/aama.1994.1008](https://doi.org/10.1006/aama.1994.1008)

Last looked up on 2026-12-30.
