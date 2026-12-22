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
# # Background · the process law: what a closure reads, and how free its form is
#
# Computes the numbers of
# `docs/lenses/mathematical_modelling/model_stack/model_stack_process_law.md`:
#
# 1. **A closure for a toy atmosphere.** The two-scale model of Lorenz (1996): eight
#    slow variables, each driven by 32 fast ones. The coarse model keeps the slow
#    variables, so what the fast ones do to them is the closure's target, known
#    exactly. Closures that read more or less, with a form more or less free, are
#    fitted to it, then scored on a new run, under a stronger forcing, and inside the
#    coarse model.
# 2. **Two dissipations.** How long a wave lasts under a Laplacian and a biharmonic
#    diffusion of the potential vorticity, both set to remove the grid's shortest wave
#    in a day.
# 3. **Two widths.** The crosswind width of a plume from a constant diffusivity and from
#    Taylor's (1921) formula, and the emission rate the wrong width returns.
#
# The data are synthetic. It writes `process_law_runs.json` in
# `docs/images/lens_model_stack/`: the numbers the page quotes and the curves
# `make_svgs.py` draws from them. It needs numpy and scipy only, and takes about
# two minutes:
#
#     pixi run --manifest-path ../geostack/pixi.toml -e background python notebooks/background/process_law.py

# %%
"""Run the closure experiment and the two worked examples, and write their numbers."""

from __future__ import annotations

import json
import os
from pathlib import Path

import numpy as np
from scipy.optimize import nnls


ROOT = next(p for p in Path(__file__).resolve().parents if (p / "myst.yml").exists())
OUT = Path(os.environ.get("BACKGROUND_OUT", ROOT / "docs/images/lens_model_stack"))
OUT.mkdir(parents=True, exist_ok=True)

# %% [markdown]
# ## 1. The two-scale model and its closure
#
# dX_k/dt = −X_{k−1}(X_{k−2} − X_{k+1}) − X_k + F + U_k, with U_k = −(hc/b) Σ_j Y_{j,k}
# the effect of the fast variables, which is the closure's target.

# %%
NUM_SLOW = 8
NUM_FAST = 32
COUPLING, SPACE_RATIO, TIME_RATIO = 1.0, 10.0, 10.0  # h, b, c
FORCING, FORCING_STRONG = 20.0, 28.0
FINE_STEP = 0.001
HELD_STEP = 0.005  # the coarse model's step, and how often the fine run is kept
LAG = 10  # held steps between the past states a closure reads: 0.05 time units
SAMPLE_EVERY = 20
NUM_PAIRS = 8000
NUM_PAIRS_FEW = 30
NUM_DRAWS = 25


def resolved(slow: np.ndarray, forcing: float) -> np.ndarray:
    """The tendency of the slow variables without the fast ones."""
    advection = -np.roll(slow, 1, -1) * (np.roll(slow, 2, -1) - np.roll(slow, -1, -1))
    return advection - slow + forcing


def fine_tendency(
    slow: np.ndarray, fast: np.ndarray, forcing: float
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Tendencies of both scales, and the effect of the fast on the slow."""
    scale = COUPLING * TIME_RATIO / SPACE_RATIO
    effect = -scale * fast.reshape(*slow.shape, NUM_FAST).sum(-1)
    d_fast = (
        -TIME_RATIO
        * SPACE_RATIO
        * np.roll(fast, -1, -1)
        * (np.roll(fast, -2, -1) - np.roll(fast, 1, -1))
        - TIME_RATIO * fast
        + scale * np.repeat(slow, NUM_FAST, -1)
    )
    return resolved(slow, forcing) + effect, d_fast, effect


def fine_run(
    forcing: float, num_members: int, seed: int, duration: float = 5.0
) -> tuple[np.ndarray, np.ndarray]:
    """Slow states and targets, (time, member, k), after three units of spin-up."""
    rng = np.random.default_rng(seed)
    slow = forcing / 4 + rng.normal(size=(num_members, NUM_SLOW))
    fast = 0.1 * rng.normal(size=(num_members, NUM_SLOW * NUM_FAST))
    states, targets = [], []
    num_spin_up = round(3.0 / FINE_STEP)
    keep = round(HELD_STEP / FINE_STEP)
    for step in range(num_spin_up + round(duration / FINE_STEP)):
        a = fine_tendency(slow, fast, forcing)
        if step >= num_spin_up and (step - num_spin_up) % keep == 0:
            states.append(slow)
            targets.append(a[2])
        half = FINE_STEP / 2
        b = fine_tendency(slow + half * a[0], fast + half * a[1], forcing)
        c = fine_tendency(slow + half * b[0], fast + half * b[1], forcing)
        d = fine_tendency(slow + FINE_STEP * c[0], fast + FINE_STEP * c[1], forcing)
        slow = slow + FINE_STEP / 6 * (a[0] + 2 * b[0] + 2 * c[0] + d[0])
        fast = fast + FINE_STEP / 6 * (a[1] + 2 * b[1] + 2 * c[1] + d[1])
    return np.stack(states), np.stack(targets)


train = fine_run(FORCING, 40, seed=0)
test = fine_run(FORCING, 100, seed=1)
strong = fine_run(FORCING_STRONG, 40, seed=2)

# %% [markdown]
# ### What a closure reads, and the forms it can take

# %%
READS = ("cell", "neighbours", "past", "both")
NUM_FEATURES = 300
CENTRE, SCALE = 2.5, 5.0  # roughly the mean and the spread of the slow variables


def read(now: np.ndarray, lag1: np.ndarray, lag2: np.ndarray, reads: str) -> np.ndarray:
    """What the closure of each cell is given, (cell, input), standardised."""
    columns = [now]
    if reads in ("neighbours", "both"):
        columns += [np.roll(now, shift, -1) for shift in (-2, -1, 1, 2)]
    if reads in ("past", "both"):
        columns += [lag1, lag2]
    if reads == "both":
        columns += [np.roll(lag1, shift, -1) for shift in (-1, 1, 2)]
    return (np.stack(columns, -1).reshape(-1, len(columns)) - CENTRE) / SCALE


def design(z: np.ndarray, form: str) -> np.ndarray:
    """The columns a form combines linearly, (cell, column)."""
    ones = np.ones((len(z), 1))
    if form == "constant":
        return ones
    if form == "line":
        return np.hstack([ones, z])
    if form == "cubic":
        return np.hstack([ones, z, z**2, z**3])
    if form == "monotone":
        # a step up at each knot, and a slope that goes on past the last ones
        knots = np.linspace(-1.5, 2.0, 15)
        ramps = np.clip((z - knots[:-1]) / np.diff(knots), 0, 1)
        ends = np.hstack([np.minimum(z - knots[0], 0), np.maximum(z - knots[-1], 0)])
        return np.hstack([ones, ramps, ends])
    # free: random cosines, a kernel regression with a Gaussian kernel
    rng = np.random.default_rng(1)
    waves = rng.normal(size=(z.shape[1], NUM_FEATURES)) / z.shape[1] ** 0.25
    phases = rng.uniform(0, 2 * np.pi, NUM_FEATURES)
    return np.hstack([ones, z, np.cos(z @ waves + phases)])


def fit(z: np.ndarray, target: np.ndarray, form: str) -> np.ndarray:
    """Ridge regression; the monotone form keeps every slope at zero or below."""
    columns = design(z, form)
    if form == "monotone":
        signed = np.hstack([columns[:, :1], -columns[:, :1], -columns[:, 1:]])
        weights = nnls(signed, target)[0]
        return np.concatenate([[weights[0] - weights[1]], -weights[2:]])
    gram = columns.T @ columns + 1e-3 * np.eye(columns.shape[1])
    return np.linalg.solve(gram, columns.T @ target)


def pairs(run: tuple[np.ndarray, np.ndarray], reads: str) -> tuple[np.ndarray, ...]:
    """Inputs and targets at every sampled time of a fine run."""
    states, targets = run
    now = np.arange(2 * LAG, len(states), SAMPLE_EVERY)
    inputs = read(states[now], states[now - LAG], states[now - 2 * LAG], reads)
    return inputs, targets[now].reshape(-1)


def relative_error(run, weights: np.ndarray, reads: str, form: str) -> float:
    """Root-mean-square error over the standard deviation of the target."""
    z, target = pairs(run, reads)
    return float(np.sqrt(np.mean((design(z, form) @ weights - target) ** 2)) / target.std())


# %% [markdown]
# ### Inside the coarse model

# %%
NUM_STARTS = 100
NUM_FORECAST = 200  # one time unit
BLOW_UP = 100.0


def coarse_run(
    weights: np.ndarray, reads: str, form: str, history: np.ndarray, num_steps: int
) -> np.ndarray:
    """RK4 run of the coarse model with a closure; `history` holds 2 LAG + 1 states."""
    states = list(history)

    def tendency(slow: np.ndarray) -> np.ndarray:
        z = read(slow, states[-1 - LAG], states[-1 - 2 * LAG], reads)
        return resolved(slow, FORCING) + (design(z, form) @ weights).reshape(slow.shape)

    for _ in range(num_steps):
        slow = states[-1]
        a = tendency(slow)
        b = tendency(slow + HELD_STEP / 2 * a)
        c = tendency(slow + HELD_STEP / 2 * b)
        d = tendency(slow + HELD_STEP * c)
        slow = slow + HELD_STEP / 6 * (a + 2 * b + 2 * c + d)
        states.append(np.clip(slow, -BLOW_UP, BLOW_UP))
    return np.stack(states[2 * LAG :])


def forecast_error(weights: np.ndarray, reads: str, form: str) -> np.ndarray:
    """Forecast error over the climate's spread, at every held step."""
    truth = test[0][2 * LAG : 2 * LAG + NUM_FORECAST + 1, :NUM_STARTS]
    history = test[0][: 2 * LAG + 1, :NUM_STARTS]
    forecast = coarse_run(weights, reads, form, history, NUM_FORECAST)
    return np.sqrt(np.mean((forecast - truth) ** 2, axis=(1, 2))) / test[0].std()


rng = np.random.default_rng(3)
closures = [("constant", "cell"), ("monotone", "cell")]
closures += [(form, reads) for form in ("line", "cubic", "free") for reads in READS]
scores, fitted = {}, {}
for form, reads in closures:
    z, target = pairs(train, reads)
    many = rng.permutation(len(target))[:NUM_PAIRS]
    weights = fitted[form, reads] = fit(z[many], target[many], form)
    few = []
    for _ in range(NUM_DRAWS):
        chosen = rng.permutation(len(target))[:NUM_PAIRS_FEW]
        few.append(
            relative_error(test, fit(z[chosen], target[chosen], form), reads, form)
        )
    growth = forecast_error(weights, reads, form)
    scores[f"{form}/{reads}"] = {
        "parameters": len(weights),
        "offline": relative_error(test, weights, reads, form),
        "offline_few_pairs_median": float(np.median(few)),
        "offline_strong_forcing": relative_error(strong, weights, reads, form),
        "forecast_half_unit": float(growth[NUM_FORECAST // 2]),
        "forecast_one_unit": float(growth[-1]),
    }
print(json.dumps(scores, indent=1))

# %% [markdown]
# ## 2. How long a wave lasts under two dissipations
#
# A wave of q with wavenumber κ decays at ν₂ κ² or ν₄ κ⁴. Each coefficient is set so that
# the shortest wave the grid carries, 2Δ long, decays in one day.

# %%
SPACING_KM = 25.0
wavelengths = np.geomspace(2 * SPACING_KM, 800.0, 60)


def lifetime_days(wavelength_km: np.ndarray, power: int) -> np.ndarray:
    """e-folding time of a wave under a diffusion of order `power` in κ."""
    return (np.asarray(wavelength_km) / (2 * SPACING_KM)) ** power


damping = {
    name: {
        "coefficient_si": float((2 * SPACING_KM * 1e3 / (2 * np.pi)) ** power / 86400),
        "lifetime_200km_days": float(lifetime_days(200.0, power)),
        "left_after_ten_days_200km": float(np.exp(-10 / lifetime_days(200.0, power))),
        "left_after_ten_days_400km": float(np.exp(-10 / lifetime_days(400.0, power))),
    }
    for name, power in (("laplacian", 2), ("biharmonic", 4))
}
print(json.dumps(damping, indent=1))

# %% [markdown]
# ## 3. Two widths for one plume
#
# Taylor: σ² = 2 σ_v² τ_L² (t/τ_L − 1 + exp(−t/τ_L)); its late limit is the constant
# diffusivity κ = σ_v² τ_L, σ² = 2 κ t. Travel time is distance over wind.

# %%
WIND = 5.0  # m s⁻¹
VELOCITY_SPREAD = 0.5  # m s⁻¹
MEMORY_TIME = 300.0  # s
DIFFUSIVITY = VELOCITY_SPREAD**2 * MEMORY_TIME
distances = np.geomspace(100.0, 20_000.0, 60)


def taylor_width(distance: np.ndarray) -> np.ndarray:
    """Crosswind width with a velocity that remembers itself for MEMORY_TIME."""
    ages = np.asarray(distance) / WIND / MEMORY_TIME
    square = 2 * (VELOCITY_SPREAD * MEMORY_TIME) ** 2 * (ages - 1 + np.exp(-ages))
    return np.sqrt(square)


def constant_width(distance: np.ndarray, diffusivity: float = DIFFUSIVITY) -> np.ndarray:
    """Crosswind width with a constant diffusivity."""
    return np.sqrt(2 * diffusivity * np.asarray(distance) / WIND)


def rate_ratio(template: np.ndarray, true: np.ndarray) -> np.ndarray:
    """Q̂/Q when a Gaussian section of width `true` is fitted with `template`."""
    return np.sqrt(2) * template / np.sqrt(template**2 + true**2)


fitted_near = float(taylor_width(1000.0) ** 2 * WIND / (2 * 1000.0))
plume = {"diffusivity": DIFFUSIVITY, "diffusivity_fitted_at_1km": fitted_near}
for distance in (500.0, 1000.0, 2000.0, 5000.0, 10_000.0):
    true, wide = taylor_width(distance), constant_width(distance)
    narrow = constant_width(distance, fitted_near)
    plume[f"{distance / 1000:g}km"] = {
        "taylor": float(true),
        "constant": float(wide),
        "constant_fitted_at_1km": float(narrow),
        "rate_ratio": float(rate_ratio(wide, true)),
        "rate_ratio_fitted_at_1km": float(rate_ratio(narrow, true)),
    }
print(json.dumps(plume, indent=1))

# %% [markdown]
# ## Write the numbers and the curves


# %%
def rounded(values: np.ndarray, digits: int = 4) -> list[float]:
    """A curve as JSON."""
    return [round(float(v), digits) for v in np.ravel(values)]


states, targets = test
shown = np.random.default_rng(4).permutation(targets[2 * LAG :].size)[:500]
axis = np.linspace(-9.0, 24.0, 100)
curves = {
    form: rounded(design((axis[:, None] - CENTRE) / SCALE, form) @ fitted[form, "cell"], 3)
    for form in ("line", "cubic", "monotone", "free")
}
extremes = {
    "largest_state_seen": float(train[0].max()),
    "largest_state_strong": float(strong[0].max()),
    "share_strong_beyond_seen": float(np.mean(strong[0] > train[0].max())),
    "target_std": float(targets.std()),
}
print(json.dumps(extremes, indent=1))
results = {
    "closures": scores,
    "extremes": extremes,
    "damping": damping,
    "plume": plume,
    "curves": {
        "dots_state": rounded(states[2 * LAG :].reshape(-1)[shown], 2),
        "dots_target": rounded(targets[2 * LAG :].reshape(-1)[shown], 2),
        "state": rounded(axis, 3),
        "closures": curves,
        "wavelength_km": rounded(wavelengths, 2),
        "left_laplacian": rounded(np.exp(-10 / lifetime_days(wavelengths, 2))),
        "left_biharmonic": rounded(np.exp(-10 / lifetime_days(wavelengths, 4))),
        "distance_km": rounded(distances / 1000),
        "width_taylor": rounded(taylor_width(distances), 2),
        "width_constant": rounded(constant_width(distances), 2),
        "width_fitted_near": rounded(constant_width(distances, fitted_near), 2),
    },
}
(OUT / "process_law_runs.json").write_text(json.dumps(results) + "\n")
