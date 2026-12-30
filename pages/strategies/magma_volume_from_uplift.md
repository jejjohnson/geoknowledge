# magma_volume_from_uplift

Also called: Mogi point source, point pressure source in a half space.

Lives: in memory.

Verb: `quantify_source`, a kind of `inversion`.
Rung: primitive.
Layer: domain.

The volume added to a body of magma at a known depth, from how far the stations above it have risen: each station's rise per cubic metre is a point source in an elastic half space, and the volume is the one number those rises fit best.

## What the name hides

That the source is a point and the crust is one uniform elastic half space with a flat top, so a body that is a wide sill, a crust whose stiffness changes with depth and a volcano's own topography all read as the wrong volume, by a factor of order one.
That the depth is given rather than fitted: the rise over the body goes as the volume over the depth squared, so a larger deeper source and a smaller shallower one lift the ground almost alike, which is why a fit that frees both is ill conditioned, and why the published fits fix the depth.
And that only the vertical part is used here, where the horizontal motion carries much of what tells a point source from a sill.
And that the fit is a least squares of one unknown with no weights on it: a station on soft ground, or one whose antenna moved, counts as much as the rest, and the spread of the answer is not returned with it.

## In maths

```text
s_i = Σ_a x_ia² and k_i = (1 − ν) d / (π (s_i + d²)^(3/2)), and ΔV = Σ_i k_i u_i / Σ_i k_i², the least-squares fit of one unknown to the risen stations
```

## Contract

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `offsets` | ({station}, coord) | `{length}` |
| input | `depth` | scalar | `{length}` |
| input | `uplift` | ({station}) | `{length}` |
| output | `volume` | scalar | `{length}3` |

Settings: `poisson_ratio` = `0.25`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `point_value` | `least_squared_misfit` | `forward_model_available` = True |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `4*n` | derived: each station takes one distance, one power and one division for its rise per cubic metre, then one product and one square for the fit |
| memory | `n` | derived: one number per station |
| accuracy | `0.0` | illustrative |

## Where it is used

- `how_much_magma_is_under_the_field`, clause `volume_from_the_uplift`: admitted. It is in the plan selection chose.

## In GeoStack

Searched for and not found.
Searched: Every stack library cloned here, by grep over their Python for mogi, okada, uplift, halfspace, half_space, poisson_ratio, deformation, inflation, magma, volcan, dike and dyke.
Mogi, Okada, uplift, halfspace, poisson_ratio, dike and dyke match nothing at all.
Every magma is the matplotlib colour map of that name; the one half_space is the spatial dimension of a Gneiting kernel in kernellib's tests; the deformations are the deformation of a field by a flow in diagnostix and geonnax, which is advection and not elasticity; the inflations are a filter's covariance inflation in filterax; and the one volcano is a decaying forcing pulse in an energy balance model (pyrox-xtreme's simulations/temporal.py, line 169).
The nearest thing in shape is a kernel evaluated from distances: kernellib's `distance_kernel` (src/kernellib/functional/_nonstationary.py, line 132, at a0914a062c8db7ccf34541209cf79adde93b4b2c), read here.
It takes points and answers a matrix of a function of the distances between them, which is the kernel half of this entry written once and well, but the function is chosen to be positive definite rather than to solve an elastic half space, there is no depth in it, and the matrix it answers is between two sets of points and not one column from a source to the surface.

## Other notations

```tex
\rEst{s_i} = \sum_a \rIn{x_{ia}}^2
\rEst{k_i} = \frac{\left(1 - \rPar{\nu}\right) \rIn{d}}{\pi \left(\rEst{s_i} + \rIn{d}^2\right)^{3/2}}
\rOut{\Delta V} = \frac{\sum_i \rEst{k_i} \rIn{u_i}}{\sum_i \rEst{k_i}^2}
```

```numpy
# s_i, the squared distance of each station from the centre of the uplift
squared_distance = (offsets**2).sum(axis=1)
# k_i = (1 − ν) d / (π (s + d²)^(3/2)), the rise per cubic metre
kernel = (1.0 - poisson_ratio) * depth / (
    np.pi * (squared_distance + depth**2) ** 1.5
)
# ΔV = Σ k u / Σ k², the least squares of one unknown
volume = (kernel * uplift).sum() / (kernel**2).sum()
```

```jax
def magma_volume_from_uplift(offsets: Float[Array, "station coord"], depth: Float[Array, ""], uplift: Float[Array, "station"], *, poisson_ratio: float = 0.25) -> Float[Array, ""]:
    # s_i, the squared distance of each station: no square root, which would
    # answer NaN for the gradient at a station standing right over the body
    squared_distance = einx.sum("station [coord]", offsets**2)
    # k_i = (1 − ν) d / (π (s + d²)^(3/2)), the rise per cubic metre
    kernel = (1.0 - poisson_ratio) * depth / (
        jnp.pi * (squared_distance + depth**2) ** 1.5
    )
    # ΔV = Σ k u / Σ k², the least squares of one unknown
    volume = einx.dot("station, station ->", kernel, uplift) / einx.dot(
        "station, station ->", kernel, kernel
    )
    return volume
```

```rust
fn magma_volume_from_uplift(offsets: ArrayView2<f64>, depth: f64, uplift: ArrayView1<f64>, poisson_ratio: f64) -> f64 {
    let kernel: Array1<f64> = offsets
        .rows()
        .into_iter()
        .map(|row| {
            // r_i, the distance of each station from the centre of the uplift
            let distance_squared: f64 = row.iter().map(|x| x * x).sum();
            // k_i = (1 − ν) d / (π (r² + d²)^(3/2))
            (1.0 - poisson_ratio) * depth
                / (std::f64::consts::PI * (distance_squared + depth * depth).powf(1.5))
        })
        .collect();
    // ΔV = Σ k u / Σ k²
    kernel.dot(&uplift) / kernel.dot(&kernel)
}
```

## Principles it rests on

- `cold_rock_springs_back_when_the_push_stops`: Cold rock moves in proportion to the push on it and springs back to its shape when the push stops, so a volume forced in at depth lifts the ground above it by an amount in proportion to that volume.
- `units_bookkeeping`: Two fields can only be combined when their units agree, and a conversion carries its own assumptions.

## What would retire it

a set of displacements from one filling on which a fit that gives the body a shape, a sill or a prolate body, is closer to the horizontal motion than this one, which would mean the point is costing more than the depth it saves.

## Sources

- Mogi (1958), Relations between the eruptions of various volcanoes and the deformations of the ground surfaces around them, Bulletin of the Earthquake Research Institute, University of Tokyo 36, 99–134
- Segall (2010), Earthquake and Volcano Deformation, Princeton University Press, chapter 7, [doi:10.1515/9781400833856](https://doi.org/10.1515/9781400833856)
- Parks et al. (2025), 2023–2024 inflation-deflation cycles at Svartsengi and repeated dike injections and eruptions at the Sundhnúkur crater row, Reykjanes Peninsula, Iceland, Earth and Planetary Science Letters 658, 119324, [doi:10.1016/j.epsl.2025.119324](https://doi.org/10.1016/j.epsl.2025.119324) (a point source fixed at 4 km depth)

Last looked up on 2026-12-30.
