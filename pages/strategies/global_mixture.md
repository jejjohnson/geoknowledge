# global_mixture

Also called: scene-wide mixture, Otsu-like threshold.

Verb: `mask`, a kind of `classification`.
Rung: primitive.
Layer: general.

Fit two Gaussians to the values of the whole scene, and give each pixel the posterior probability of the class it most likely belongs to.

## What the name hides

That both classes are common enough in the whole scene to make two peaks.
A flood that covers a few per cent of a large scene leaves no peak of its own, and the two Gaussians split the land instead.

## In maths

```text
p(flood | x) = π₁ 𝒩(x; μ₁, σ₁²) / Σ_k π_k 𝒩(x; μ_k, σ_k²),  (π, μ, σ²) fitted on every cell; class 1 is the one with the larger mean
```

## Contract

The contract `probability_on_cells`, shared with [`split_based_mixture`](split_based_mixture.md).

|  | Name | Shape | Units |
| --- | --- | --- | --- |
| input | `field` | (cell) | `{value}` |
| output | `probability` | (cell) | `1` |

## What it can answer

| Question | Requirement | Needs the sentence to declare |
| --- | --- | --- |
| `distribution` | `probability` | `bimodal_histogram` = True |

## Costs

| Criterion | Declared | Basis |
| --- | --- | --- |
| time | `20*N` | illustrative |
| memory | `2*N` | illustrative |
| accuracy | `data_dependent` | data dependent |

## Where it is used

- `chance_of_a_hot_year`, clause `mark_exceedances`: wrong answer (asked for one_label; it gives probability).
- `estimate_heat_return_period`, clause `mark_exceedances`: wrong answer (asked for one_label; it gives probability).
- `estimate_methane_flux`, clause `mask_plume`: wrong answer (asked for one_label; it gives probability).
- `find_heatwave_events`, clause `mark_hot_days`: wrong answer (asked for one_label; it gives probability).
- `map_flood_extent`, clause `classify_flooded_cells`: wrong answer (needs bimodal_histogram = True; declared False).
- `mask_a_flood_with_a_threshold`, clause `mask_flooded_cells`: wrong answer (asked for one_label; it gives probability).
- `track_ocean_eddies`, clause `mark_eddy_cells`: wrong answer (asked for one_label; it gives probability).

## In GeoStack

**jejjohnson/geotoolz** (GeoStack), read.
- [`otsu_threshold`](https://github.com/jejjohnson/geotoolz/blob/d66f30608ea1e6c9394b67b78811dbf30a3e9fae/packages/geotoolz-ops/src/geoops/segment/_src/array.py#L61) in `packages/geotoolz-ops/src/geoops/segment/_src/array.py`
- [`PixelwiseGMM`](https://github.com/jejjohnson/geotoolz/blob/d66f30608ea1e6c9394b67b78811dbf30a3e9fae/packages/geotoolz-ops/src/geoops/learn/_src/operators.py#L395) in `packages/geotoolz-ops/src/geoops/learn/_src/operators.py`

How the code differs from this entry:
Otsu's threshold over the whole array gives one cut and no probability; the pixelwise Gaussian mixture gives probabilities, fitted on every pixel.
Neither cuts the scene into tiles that hold both classes.

## Other notations

```tex
\rOut{p_n} = \frac{\rEst{\pi_1} \mathcal{N}(\rIn{x_n}; \rEst{\mu_1}, \rEst{\sigma_1^2})}{\sum_{k=1}^{2} \rEst{\pi_k} \mathcal{N}(\rIn{x_n}; \rEst{\mu_k}, \rEst{\sigma_k^2})}
```

```sklearn
probability = GaussianMixture(2).fit(field.reshape(-1, 1)).predict_proba(field.reshape(-1, 1))[:, water]
```

```jax
def global_mixture(field: GeoArray["y x"], *, iterations: int = 100) -> GeoArray["y x"]:
    values = einx.rearrange("y x -> (y x)", jnp.asarray(field.data))
    # π_k, μ_k, σ_k², fitted on every cell
    means, variances, shares = fit_mixture(values, jnp.ones_like(values), iterations)
    # pₙ = π₁ 𝒩(xₙ; μ₁, σ₁²) / ∑_k π_k 𝒩(xₙ; μ_k, σ_k²), class 1 the larger mean
    responsibility = posterior(values, means, variances, shares)
    flood = jax.nn.one_hot(jnp.argmax(means), 2)
    probability = einx.dot("cell class, class -> cell", responsibility, flood)
    height, width = field.data.shape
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
fn global_mixture(field: &GeoArray<f64>, iterations: usize) -> GeoArray<f64> {
    let values: Vec<f64> = field.data.iter().copied().collect();
    // π_k, μ_k, σ_k², fitted on every cell
    let (means, variances, shares) = fit_mixture(&values, &vec![1.0; values.len()], iterations);
    // pₙ = π₁ 𝒩(xₙ; μ₁, σ₁²) / ∑_k π_k 𝒩(xₙ; μ_k, σ_k²), class 1 the larger mean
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

- Dempster, Laird and Rubin (1977), Maximum Likelihood from Incomplete Data Via the EM Algorithm, Journal of the Royal Statistical Society B 39, 1–22, [doi:10.1111/j.2517-6161.1977.tb01600.x](https://doi.org/10.1111/j.2517-6161.1977.tb01600.x)
- Bruzzone and Prieto (2000), Automatic analysis of the difference image for unsupervised change detection, IEEE Transactions on Geoscience and Remote Sensing 38, 1171–1182, [doi:10.1109/36.843009](https://doi.org/10.1109/36.843009)
