# beer_lambert_transmittance

Also called: Beer–Lambert law, extinction along a path.

Taught in: physics (chapter 20).

A seed: a course teaches it, and no sentence uses it yet.

Lives: in memory.

Verb: `observe`, a kind of `transformation`.
Rung: primitive.
Layer: general.

The fraction of light that crosses a medium without being absorbed: the exponential of minus the optical depth summed along the path.

## What the name hides

That nothing is emitted or scattered into the beam: it holds for the shortwave of a clear sky, not for the thermal infrared or a cloud.
That the optical depth is monochromatic, so a channel that averages over lines of different strengths is not the exponential of its mean optical depth.

## In maths

```text
T = exp(−Σ_l m_l τ_l)
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `optical_depth` | (layer, {wavelength}) | `1` |
| input | `air_mass` | (layer) | `1` |
| output | `transmittance` | ({wavelength}) | `1` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `function` | `transmittance` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `L*W` | illustrative |
| memory | `L*W` | illustrative |
| accuracy | `0.0` | illustrative |

## In GeoStack

**jejjohnson/radtrax** (GeoModels), read.
- [`BeerLambert`](https://github.com/jejjohnson/radtrax/blob/8c49ff1da9b6603a3075e43f51f83ff84dd49b62/src/radtrax/solvers/beer_lambert.py#L66) in `src/radtrax/solvers/beer_lambert.py`

How the code differs from this entry:
A solver that gives the radiance at the sensor along the two-way solar path, with the surface reflectance and the solar irradiance, not the transmittance alone; its air mass is plane-parallel or, with spherical=True, each layer's spherical shell.

## Other notations

```tex
\rOut{t(\lambda)} = \exp\left( -\sum_l \rIn{m_l} \rIn{\tau_l(\lambda)} \right)
```

```numpy
transmittance = np.exp(-(air_mass[:, None] * optical_depth).sum(0))
```

```jax
def beer_lambert_transmittance(optical_depth: Float[Array, "layer wavelength"], air_mass: Float[Array, "layer"]) -> Float[Array, "wavelength"]:
    # Σ_l m_l τ_l(λ), the slant optical depth
    slant = einx.dot("layer wavelength, layer -> wavelength", optical_depth, air_mass)
    # t = exp(−Σ_l m_l τ_l)
    transmittance = jnp.exp(-slant)
    return transmittance
```

```rust
fn beer_lambert_transmittance(optical_depth: ArrayView2<f64>, air_mass: ArrayView1<f64>) -> Array1<f64> {
    // t = exp(−Σ_l m_l τ_l), the slant optical depth summed over the layers
    air_mass.dot(&optical_depth).mapv(|slant| (-slant).exp())
}
```

## Sources

- Petty (2006), A First Course in Atmospheric Radiation, 2nd ed., Sundog Publishing
