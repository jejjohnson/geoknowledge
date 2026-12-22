# ---
# jupyter:
#   jupytext:
#     text_representation:
#       extension: .py
#       format_name: percent
#       format_version: '1.3'
#       jupytext_version: 1.16.0
#   kernelspec:
#     display_name: Python 3
#     language: python
#     name: python3
# ---

# %% [markdown]
# # Background · system architecture: what coarse cells forget, and what sharing buys
#
# Computes the experiments of
# `docs/lenses/mathematical_modelling/model_stack/model_stack_architecture.md`:
#
# 1. **What a coarse cell forgets.** The tracer ring of the conservation page, Markov on
#    its 128 cells. We keep only the means over wider cells and ask how well the next
#    means follow from the last one, two, ... states. Exact, by Gaussian conditioning.
# 2. **Carving against sharing.** A drag along a section, measured with noise at 60
#    places, carved into 1 to 120 elements and estimated with four ways of sharing.
# 3. **A stability class that switches.** What a jump from class B to class C does to a
#    rate fitted to a plume whose width lies between the two.
#
# All use synthetic data. It writes `architecture_runs.json` in
# `docs/images/lens_model_stack/`: the numbers the page quotes and the curves
# `make_svgs.py` draws from them. Under a minute on a laptop:
#
#     pixi run --manifest-path ../geostack/pixi.toml -e background python notebooks/background/architecture.py

# %%
"""Run the architecture page's experiments and write their numbers and curves."""

from __future__ import annotations

import json
import os
from pathlib import Path

import numpy as np
from scipy.linalg import cho_factor, cho_solve
from scipy.optimize import minimize


ROOT = next(p for p in Path(__file__).resolve().parents if (p / "myst.yml").exists())
OUT = Path(os.environ.get("BACKGROUND_OUT", ROOT / "docs/images/lens_model_stack"))
OUT.mkdir(parents=True, exist_ok=True)

# %% [markdown]
# ## 1. What a coarse cell forgets
#
# The truth is linear, x_{t+1} = A x_t, and the first state is a Gaussian random field,
# so every coarse mean at every time is jointly Gaussian and the best prediction of the
# next means from the last w of them is a conditional mean, with a variance we can write.

# %%
NUM_CELLS = 128
SHIFT = 4.0  # cells between two held states
DIFFUSIVITY = 0.8  # cells² between two held states
PATCH = 2.0  # cells, the length scale of the tracer's patches
NUM_HELD = 6  # states before the one predicted
CELL_WIDTHS = [1, 4, 8, 16]
NUGGET = 1e-8  # of the field's variance: keeps the solves well posed

cells = np.arange(NUM_CELLS)
wavenumbers = 2 * np.pi * np.fft.fftfreq(NUM_CELLS)
symbol = np.exp(-1j * wavenumbers * SHIFT - DIFFUSIVITY * wavenumbers**2)
# the shift at the highest wavenumber has no real counterpart
symbol[NUM_CELLS // 2] = np.abs(symbol[NUM_CELLS // 2])
step = np.fft.ifft(symbol[:, None] * np.fft.fft(np.eye(NUM_CELLS), axis=0), axis=0).real

distance = np.abs(cells[:, None] - cells[None, :])
distance = np.minimum(distance, NUM_CELLS - distance)
field_cov = np.exp(-0.5 * (distance / PATCH) ** 2)
powers = [np.linalg.matrix_power(step, t) for t in range(NUM_HELD + 1)]


def cell_means(width: int) -> np.ndarray:
    """R: the mean over each cell of `width` fine cells."""
    return np.kron(np.eye(NUM_CELLS // width), np.full((1, width), 1.0 / width))


def cell_slopes(width: int) -> np.ndarray:
    """The first moment inside each cell: which side of it the tracer is on."""
    offsets = np.arange(width) - (width - 1) / 2
    return np.kron(np.eye(NUM_CELLS // width), offsets[None, :] / width)


def unexplained(target: np.ndarray, read: np.ndarray) -> float:
    """Rms error of the best prediction of `target` from `read`, over its spread.

    Both are linear maps of the first fine state x_0 ~ N(0, Σ).
    """
    cov_read = read @ field_cov @ read.T
    cov_read += NUGGET * np.trace(cov_read) / len(cov_read) * np.eye(len(cov_read))
    cross = target @ field_cov @ read.T
    prior = np.trace(target @ field_cov @ target.T)
    explained = np.trace(cross @ np.linalg.solve(cov_read, cross.T))
    return float(np.sqrt(max(prior - explained, 0.0) / prior))


memory = {}
for width in CELL_WIDTHS:
    mean, slope = cell_means(width), cell_slopes(width)
    target = mean @ powers[NUM_HELD]
    curve = [
        unexplained(
            target,
            np.vstack([mean @ powers[NUM_HELD - 1 - lag] for lag in range(window)]),
        )
        for window in range(1, NUM_HELD + 1)
    ]
    larger = np.vstack([mean, slope]) @ powers[NUM_HELD - 1]
    memory[str(width)] = {
        "by_window": curve,
        "with_slope": unexplained(target, larger) if width > 1 else None,
    }
print(json.dumps(memory, indent=1))

# %% [markdown]
# The same question at other speeds, for the widest cells: how many states bring the error
# under 1% of the spread, against how many the tracer takes to cross a cell.

# %%
OTHER_SPEEDS = [2.0, 3.0, 5.0]  # cells between two held states
LONGEST = 9  # states

crossing = {}
for speed in OTHER_SPEEDS:
    turn = np.exp(-1j * wavenumbers * speed - DIFFUSIVITY * wavenumbers**2)
    turn[NUM_CELLS // 2] = np.abs(turn[NUM_CELLS // 2])
    move = np.fft.ifft(
        turn[:, None] * np.fft.fft(np.eye(NUM_CELLS), axis=0), axis=0
    ).real
    past = [
        cell_means(16) @ np.linalg.matrix_power(move, t) for t in range(LONGEST + 1)
    ]
    needed = next(
        window
        for window in range(1, LONGEST + 1)
        if unexplained(past[-1], np.vstack(past[-1 - window : -1])) < 0.01
    )
    crossing[f"{speed:g}"] = {"states_needed": needed, "states_to_cross": 16 / speed}
    # the memory is no longer than the crossing, rounded up to whole states
    assert needed <= np.ceil(16 / speed)
print(json.dumps(crossing, indent=1))

# %% [markdown]
# Two fine states with the same coarse means, one step apart: a patch near the left wall
# of its cell, and its mirror image near the right wall. Each patch ends at the wall, so
# all of it is in one cell and the two coarse states are equal, not just close.

# %%
WIDTH = 16
centre = 3 * WIDTH + WIDTH / 2 - 0.5
OFFSET = 4.5
REACH = WIDTH / 2 - OFFSET  # from the middle of a patch to the nearest wall


def patch(middle: float) -> np.ndarray:
    """A patch of unit peak, zero from REACH fine cells away."""
    away = np.abs(cells - middle)
    # cos²(π d / 2r) for d < r
    return np.where(away < REACH, np.cos(0.5 * np.pi * away / REACH) ** 2, 0.0)


twins_now = np.stack([patch(centre - OFFSET), patch(centre + OFFSET)])
twins_next = twins_now @ step.T
twins = {
    "now": twins_now,
    "next": twins_next,
    "means_now": twins_now @ cell_means(WIDTH).T,
    "means_next": twins_next @ cell_means(WIDTH).T,
}
assert np.allclose(*twins["means_now"], rtol=0, atol=1e-12)
print(np.round(twins["means_now"], 3), np.round(twins["means_next"], 3), sep="\n")

# %% [markdown]
# ## 2. Carving against sharing
#
# The log of the drag along a section of unit length is a smooth random curve. We carve
# the section into M equal elements, give each one value, and estimate the values from 60
# noisy measurements, with the hyperparameters fitted by maximum marginal likelihood.

# %%
SEED = 0
NUM_REPEATS = 200
NUM_DATA = 60
NOISE = 0.5  # of the log drag
SPREAD = 0.5  # of the log drag along the section
TRUE_LENGTH = 0.12  # of the section
CARVINGS = [1, 2, 3, 4, 6, 8, 12, 20, 30, 60, 120]
fine = (np.arange(480) + 0.5) / 480


def kernel(a: np.ndarray, b: np.ndarray, length: float) -> np.ndarray:
    """k(s, s') = exp(−(s − s')² / 2ℓ²)."""
    return np.exp(-0.5 * ((a[:, None] - b[None, :]) / length) ** 2)


truth_root = np.linalg.cholesky(
    SPREAD**2 * kernel(fine, fine, TRUE_LENGTH) + 1e-8 * np.eye(len(fine))
)


def fit_shared(
    y: np.ndarray, element: np.ndarray, middles: np.ndarray, spatial: bool
) -> np.ndarray:
    """One value per element, drawn from a population: exchangeable, or alike nearby.

    The population's mean, its spread, the noise and, if `spatial`, the length scale are
    fitted by maximum marginal likelihood; the values are the posterior means.
    """

    def between(log_params: np.ndarray) -> np.ndarray:
        if spatial:
            return kernel(middles, middles, np.exp(log_params[2]))
        return np.eye(len(middles))

    def posterior(log_params: np.ndarray) -> tuple[float, np.ndarray]:
        spread2, noise2 = np.exp(2 * log_params[:2])
        prior = spread2 * between(log_params)
        cov = prior[np.ix_(element, element)] + noise2 * np.eye(len(y))
        factor = cho_factor(cov, lower=True)
        ones = np.ones(len(y))
        # the population's mean, by generalised least squares
        mean = ones @ cho_solve(factor, y) / (ones @ cho_solve(factor, ones))
        weights = cho_solve(factor, y - mean)
        nll = 0.5 * (y - mean) @ weights + np.log(np.diag(factor[0])).sum()
        return nll, mean + prior[:, element] @ weights

    start = np.log([0.4, 0.4, 0.15][: 3 if spatial else 2])
    bounds = [(np.log(0.01), np.log(3)), (np.log(0.1), np.log(3))]
    bounds += [(np.log(0.01), np.log(2))] if spatial else []
    best = minimize(lambda p: posterior(p)[0], start, method="L-BFGS-B", bounds=bounds)
    return posterior(best.x)[1]


WAYS = ["fully pooled", "non-pooled", "one population", "neighbours alike"]
squared = np.zeros((len(WAYS), len(CARVINGS), NUM_REPEATS))
rng = np.random.default_rng(SEED)
for r in range(NUM_REPEATS):
    log_drag = truth_root @ rng.standard_normal(len(fine))
    where = rng.integers(0, len(fine), NUM_DATA)
    y = log_drag[where] + NOISE * rng.standard_normal(NUM_DATA)
    for m, num_elements in enumerate(CARVINGS):
        element_of = (fine * num_elements).astype(int)
        element = element_of[where]
        middles = (np.arange(num_elements) + 0.5) / num_elements
        counts = np.bincount(element, minlength=num_elements)
        sums = np.bincount(element, weights=y, minlength=num_elements)
        # an element nobody measured takes the mean of the section
        alone = np.where(counts > 0, sums / np.maximum(counts, 1), y.mean())
        shared = num_elements > 1
        estimates = [
            np.full(num_elements, y.mean()),
            alone,
            fit_shared(y, element, middles, spatial=False) if shared else alone,
            fit_shared(y, element, middles, spatial=True) if shared else alone,
        ]
        for w, values in enumerate(estimates):
            squared[w, m, r] = np.mean((values[element_of] - log_drag) ** 2)
errors = np.sqrt(squared.mean(axis=2))
# standard error of the rms, by the delta method
error_se = squared.std(axis=2) / np.sqrt(NUM_REPEATS) / (2 * errors)
for name, row, se in zip(WAYS, errors, error_se, strict=True):
    print(f"{name:18s}", np.round(row, 3), "± at most", round(se.max(), 3))

# %% [markdown]
# ## 3. A stability class that switches
#
# A unit-area Gaussian section of width σ₁ fitted by least squares to one of width σ₂
# returns ⟨g₁, g₂⟩ / ⟨g₁, g₁⟩ = √2 σ₁ / √(σ₁² + σ₂²) of the true rate. Widths by Briggs,
# open country, 1 km downwind.

# %%
DOWNWIND = 1000.0  # m
widths = {
    name: slope * DOWNWIND / np.sqrt(1 + 1e-4 * DOWNWIND)
    for name, slope in (("B", 0.16), ("C", 0.11))
}
true_width = (widths["B"] + widths["C"]) / 2
ratio = {
    name: float(np.sqrt(2) * w / np.hypot(w, true_width)) for name, w in widths.items()
}
classes = {"width_m": widths, "true_width_m": true_width, "fitted_over_true": ratio}
print(json.dumps(classes, indent=1))

# %% [markdown]
# ## Write the numbers and the curves


# %%
def rounded(values: np.ndarray, digits: int = 5) -> list:
    """An array as nested lists of rounded numbers."""
    return np.round(np.asarray(values, dtype=float), digits).tolist()


results = {
    "memory": {
        name: {
            "by_window": rounded(m["by_window"]),
            "with_slope": m["with_slope"] and round(m["with_slope"], 5),
        }
        for name, m in memory.items()
    },
    "memory_at_other_speeds": crossing,
    "twins": {name: rounded(values) for name, values in twins.items()},
    "carving": {
        "elements": CARVINGS,
        "rmse": {name: rounded(row) for name, row in zip(WAYS, errors, strict=True)},
        "largest_standard_error": round(float(error_se.max()), 5),
    },
    "stability_classes": classes,
}
(OUT / "architecture_runs.json").write_text(json.dumps(results) + "\n")
