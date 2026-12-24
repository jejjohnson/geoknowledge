# split_based_mixture

Also called: split-based thresholding, tile-based mixture.

Verb: `mask`, a kind of `classification`.
Rung: algorithm.
Layer: general.

Cut the scene into tiles, keep the tiles whose histogram holds both classes, fit two Gaussians to their values, and give each pixel the posterior probability of the class it most likely belongs to.

## What the name hides

The size of a tile, and the test that a tile holds both classes, which together decide whether a rare class is seen at all.
That the two classes are Gaussian in the value used (decibels, not linear power).
That the same two distributions hold over the whole scene once fitted.

## In maths

```text
D_t = √2 |μ₁ − μ₂| / √(σ₁² + σ₂²) on tile t;  (π, μ, σ²) fitted on the tiles with D_t ≥ D_min;  p(flood | x) = π₁ 𝒩(x; μ₁, σ₁²) / Σ_k π_k 𝒩(x; μ_k, σ_k²)
```

## Contract

The contract `probability_on_cells`, shared with [`global_mixture`](global_mixture.md).

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `field` | (cell) | `{value}` |
| output | `probability` | (cell) | `1` |

Settings: `tile_size` = `512`, `bimodality_test` = `ashman_d`, `minimum_d` = `2.0`.

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `distribution` | `probability` | none |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `40*N` | illustrative |
| memory | `2*N` | illustrative |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `chance_of_a_hot_year`, clause `mark_exceedances`: wrong answer (asked for one_label; it gives probability).
- `estimate_heat_return_period`, clause `mark_exceedances`: wrong answer (asked for one_label; it gives probability).
- `estimate_methane_flux`, clause `mask_plume`: wrong answer (asked for one_label; it gives probability).
- `find_heatwave_events`, clause `mark_hot_days`: wrong answer (asked for one_label; it gives probability).
- `map_flood_extent`, clause `classify_flooded_cells`: admitted. It is in the plan selection chose.
- `mask_a_flood_with_a_threshold`, clause `mask_flooded_cells`: wrong answer (asked for one_label; it gives probability).
- `track_ocean_eddies`, clause `mark_eddy_cells`: wrong answer (asked for one_label; it gives probability).

## In GeoStack

Searched for and not found.
Searched: geotoolz's segment and learn modules, for "split", "tile", "bimodal" and "ashman".
Otsu's threshold and a pixelwise Gaussian mixture work on the whole array (see the link of global_mixture).

## Other notations

```tex
\rEst{D_t} = \frac{\sqrt{2} \vert \rEst{\mu_{t,1}} - \rEst{\mu_{t,2}} \vert}{\sqrt{\rEst{\sigma_{t,1}^2} + \rEst{\sigma_{t,2}^2}}}
\mathcal{T} = \{ t : \rEst{D_t} \ge \rPar{D_\text{min}} \}, \text{ on whose cells } \rEst{\pi_k}, \rEst{\mu_k}, \rEst{\sigma_k^2} \text{ are fitted}
\rOut{p_n} = \frac{\rEst{\pi_1} \mathcal{N}(\rIn{x_n}; \rEst{\mu_1}, \rEst{\sigma_1^2})}{\sum_{k=1}^{2} \rEst{\pi_k} \mathcal{N}(\rIn{x_n}; \rEst{\mu_k}, \rEst{\sigma_k^2})}
```

```sklearn
mixture = GaussianMixture(2).fit(values[mixed_tiles].reshape(-1, 1))
probability = mixture.predict_proba(field.reshape(-1, 1))[:, water]
```

```jax
def split_based_mixture(
    field: GeoArray["y x"],
    *,
    tile_size: int = 512,
    minimum_d: float = 2.0,
    iterations: int = 100,
) -> GeoArray["y x"]:
    values = jnp.asarray(field.data)
    height, width = values.shape
    rows, cols = height // tile_size, width // tile_size
    whole = values[: rows * tile_size, : cols * tile_size]
    # the whole tiles, each a vector of its cells; a field smaller than one tile is one
    if rows == 0 or cols == 0:
        tiles = einx.rearrange("y x -> 1 (y x)", values)
    else:
        tiles = einx.rearrange(
            "(r h) (c w) -> (r c) (h w)", whole, h=tile_size, w=tile_size
        )
    # μ_{t,k}, σ²_{t,k}: two classes fitted on each tile alone
    fit_tile = lambda tile: fit_mixture(tile, jnp.ones_like(tile), iterations)
    tile_means, tile_variances, _ = jax.vmap(fit_tile)(tiles)
    # D_t = √2 |μ_{t,1} − μ_{t,2}| / √(σ²_{t,1} + σ²_{t,2})
    gap = jnp.abs(tile_means[:, 0] - tile_means[:, 1])
    separation = (
        jnp.sqrt(2.0) * gap / jnp.sqrt(einx.sum("tile [class]", tile_variances))
    )
    # 𝒯 = {t : D_t ≥ D_min}; with no such tile, every tile, as the global mixture does
    kept = separation >= minimum_d
    kept = jnp.where(jnp.any(kept), kept, True)
    weights = einx.multiply("tile, tile cell -> tile cell", kept, jnp.ones_like(tiles))
    # π_k, μ_k, σ_k², fitted on the cells of the tiles in 𝒯
    flat_tiles = einx.rearrange("tile cell -> (tile cell)", tiles)
    flat_weights = einx.rearrange("tile cell -> (tile cell)", weights)
    means, variances, shares = fit_mixture(flat_tiles, flat_weights, iterations)
    # pₙ for every cell of the field, class 1 the larger mean
    flat_values = einx.rearrange("y x -> (y x)", values)
    responsibility = posterior(flat_values, means, variances, shares)
    flood = jax.nn.one_hot(jnp.argmax(means), 2)
    probability = einx.dot("cell class, class -> cell", responsibility, flood)
    grid = einx.rearrange("(y x) -> y x", probability, y=height)
    return geoops.carrier.wrap_like(field, grid)


def fit_mixture(values, weights, iterations, floor=1e-6):
    """π_k, μ_k, σ_k² of two normal classes, by expectation maximisation on
    weighted cells.

    The variances get a floor, as scikit-learn's reg_covar, so that a class of equal
    values does not collapse to a variance of zero.
    """
    # start from the retained cells alone: their quartiles and their variance
    retained = jnp.where(weights > 0, values, jnp.nan)
    low, high = jnp.nanquantile(retained, jnp.array([0.25, 0.75]))
    # equal quartiles would start the two classes alike, and EM keeps them alike:
    # start them at the smallest and the largest value instead
    tied = low == high
    low = jnp.where(tied, jnp.nanmin(retained), low)
    high = jnp.where(tied, jnp.nanmax(retained), high)
    spread = jnp.nanvar(retained) + floor
    start = (jnp.stack([low, high]), jnp.full(2, spread), jnp.full(2, 0.5))

    def step(_, state):
        responsibility = posterior(values, *state)
        # π_k, μ_k, σ_k² from the responsibilities
        weighted = einx.multiply(
            "cell, cell class -> cell class", weights, responsibility
        )
        totals = einx.sum("[cell] class", weighted)
        means = einx.dot("cell, cell class -> class", values, weighted) / totals
        deviation = einx.subtract("cell, class -> cell class", values, means)
        scatter = einx.dot("cell class, cell class -> class", weighted, deviation**2)
        variances = scatter / totals + floor
        shares = totals / jnp.sum(totals)
        return means, variances, shares

    return jax.lax.fori_loop(0, iterations, step, start)


def posterior(values, means, variances, shares):
    """p(c = k | x) for each cell and class."""
    deviation = einx.subtract("cell, class -> cell class", values, means)
    # log π_k 𝒩(x; μ_k, σ_k²)
    log_joint = (
        jnp.log(shares)
        - 0.5 * jnp.log(2 * jnp.pi * variances)
        - 0.5 * deviation**2 / variances
    )
    return einx.softmax("cell [class]", log_joint)
```

```rust
fn split_based_mixture(
    field: &GeoArray<f64>,
    tile_size: usize,
    minimum_d: f64,
    iterations: usize,
) -> GeoArray<f64> {
    let (height, width) = field.data.dim();
    // the whole tiles, each a vector of its cells
    let mut tiles: Vec<Vec<f64>> = Vec::new();
    for row in 0..height / tile_size {
        for col in 0..width / tile_size {
            let block = field.data.slice(s![
                row * tile_size..(row + 1) * tile_size,
                col * tile_size..(col + 1) * tile_size
            ]);
            tiles.push(block.iter().copied().collect());
        }
    }
    // a field smaller than one tile is one
    if tiles.is_empty() {
        tiles.push(field.data.iter().copied().collect());
    }
    // 𝒯 = {t : D_t ≥ D_min}, D_t = √2 |μ_{t,1} − μ_{t,2}| / √(σ²_{t,1} + σ²_{t,2})
    let mut kept: Vec<bool> = tiles
        .iter()
        .map(|tile| {
            let (means, variances, _) = fit_mixture(tile, &vec![1.0; tile.len()], iterations);
            2f64.sqrt() * (means[0] - means[1]).abs() / (variances[0] + variances[1]).sqrt()
                >= minimum_d
        })
        .collect();
    // with no such tile, every tile, as the global mixture does
    if !kept.iter().any(|&k| k) {
        kept = vec![true; tiles.len()];
    }
    // π_k, μ_k, σ_k², fitted on the cells of the tiles in 𝒯
    let values: Vec<f64> = tiles.concat();
    let weights: Vec<f64> = tiles
        .iter()
        .zip(&kept)
        .flat_map(|(tile, &k)| vec![if k { 1.0 } else { 0.0 }; tile.len()])
        .collect();
    let (means, variances, shares) = fit_mixture(&values, &weights, iterations);
    // pₙ for every cell of the field, class 1 the larger mean
    let flood = if means[1] > means[0] { 1 } else { 0 };
    let probability = field
        .data
        .mapv(|value| posterior(value, means, variances, shares)[flood]);
    GeoArray {
        data: probability,
        transform: field.transform,
    }
}

fn fit_mixture(
    values: &[f64],
    weights: &[f64],
    iterations: usize,
) -> ([f64; 2], [f64; 2], [f64; 2]) {
    // a floor on the variances, as scikit-learn's reg_covar, so that a class of equal
    // values does not collapse to a variance of zero
    let floor = 1e-6;
    // start from the retained cells alone: their quartiles and their variance
    let mut sorted: Vec<f64> = values
        .iter()
        .zip(weights)
        .filter(|&(_, &w)| w > 0.0)
        .map(|(&v, _)| v)
        .collect();
    sorted.sort_by(|a, b| a.partial_cmp(b).unwrap());
    let quartile = |q: f64| {
        let position = (sorted.len() - 1) as f64 * q;
        let (below, fraction) = (position.floor() as usize, position.fract());
        sorted[below] + fraction * (sorted[(below + 1).min(sorted.len() - 1)] - sorted[below])
    };
    let mean = sorted.iter().sum::<f64>() / sorted.len() as f64;
    let variance =
        sorted.iter().map(|v| (v - mean).powi(2)).sum::<f64>() / sorted.len() as f64 + floor;
    // equal quartiles would start the two classes alike, and EM keeps them alike:
    // start them at the smallest and the largest value instead
    let (mut low, mut high) = (quartile(0.25), quartile(0.75));
    if low == high {
        (low, high) = (sorted[0], sorted[sorted.len() - 1]);
    }
    let (mut means, mut variances, mut shares) = ([low, high], [variance; 2], [0.5; 2]);
    for _ in 0..iterations {
        // the E step: every cell's responsibilities, from this iteration's parameters
        let responsibilities: Vec<[f64; 2]> = values
            .iter()
            .map(|&value| posterior(value, means, variances, shares))
            .collect();
        // the M step: π_k, μ_k, σ_k², all from those same responsibilities
        let (mut totals, mut sums, mut squares) = ([0.0; 2], [0.0; 2], [0.0; 2]);
        for ((&value, &weight), responsibility) in values.iter().zip(weights).zip(&responsibilities)
        {
            for class in 0..2 {
                totals[class] += weight * responsibility[class];
                sums[class] += weight * responsibility[class] * value;
            }
        }
        for class in 0..2 {
            means[class] = sums[class] / totals[class];
        }
        for ((&value, &weight), responsibility) in values.iter().zip(weights).zip(&responsibilities)
        {
            for class in 0..2 {
                squares[class] += weight * responsibility[class] * (value - means[class]).powi(2);
            }
        }
        for class in 0..2 {
            variances[class] = squares[class] / totals[class] + floor;
            shares[class] = totals[class] / (totals[0] + totals[1]);
        }
    }
    (means, variances, shares)
}

fn posterior(value: f64, means: [f64; 2], variances: [f64; 2], shares: [f64; 2]) -> [f64; 2] {
    // log π_k 𝒩(x; μ_k, σ_k²), normalised over the classes by log-sum-exp, so that a
    // value far from both means does not underflow both to zero
    let log_joint = |k: usize| {
        shares[k].ln()
            - 0.5 * (2.0 * std::f64::consts::PI * variances[k]).ln()
            - (value - means[k]).powi(2) / (2.0 * variances[k])
    };
    let (first, second) = (log_joint(0), log_joint(1));
    let largest = first.max(second);
    let total = largest + ((first - largest).exp() + (second - largest).exp()).ln();
    [(first - total).exp(), (second - total).exp()]
}
```

## Principles it rests on

- `bimodality`: A single threshold separates two classes only where the values of both are present and well separated; where one class is rare its peak is lost in the other.

## Sources

- Martinis, Twele and Voigt (2009), Nat. Hazards Earth Syst. Sci. 9, 303–314, [doi:10.5194/nhess-9-303-2009](https://doi.org/10.5194/nhess-9-303-2009)
