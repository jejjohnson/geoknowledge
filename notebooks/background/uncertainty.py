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
# # Background · the uncertainty: where the spread goes, and what shape it has
#
# Computes the numbers of
# `docs/lenses/mathematical_modelling/model_stack/model_stack_uncertainty.md`:
#
# 1. **A spread for a toy atmosphere.** The two-scale model of Lorenz (1996), as in
#    `process_law.py`, closed by the cubic that reads one cell. What the cubic misses is
#    the model error. Ensembles that put it in different places, with different shapes,
#    are scored on whether their spread matches their error. We also follow how the model
#    itself stretches and damps an error at the start.
# 2. **The same choices in a filter.** An ensemble Kalman filter cycles the toy with a
#    synthetic instrument, and we ask which account it charges for a misfit.
# 3. **One misfit, shared.** How one miss is split between the terms of a model, for
#    Gaussian errors and for errors with a heavy tail and the same variance.
# 4. **Sea-surface height.** The variance of a misfit against the days since the last
#    pass, and its covariance along the track.
# 5. **A methane plume.** The error of an emission rate against the number of pixels, for
#    errors that are independent, that go together, and that the whole scene shares.
#
# The data are synthetic. It writes `uncertainty_runs.json` in
# `docs/images/lens_model_stack/`: the numbers the page quotes and the curves
# `make_svgs.py` draws from them. It needs numpy only, and takes about two minutes:
#
#     pixi run --manifest-path ../geostack/pixi.toml -e background python notebooks/background/uncertainty.py

# %%
"""Run the ensemble and filter experiments and the worked examples; write the numbers."""

from __future__ import annotations

import json
import os
from pathlib import Path

import numpy as np


ROOT = next(p for p in Path(__file__).resolve().parents if (p / "myst.yml").exists())
OUT = Path(os.environ.get("BACKGROUND_OUT", ROOT / "docs/images/lens_model_stack"))
OUT.mkdir(parents=True, exist_ok=True)

# %% [markdown]
# ## 1. The toy, its closure and what the closure misses
#
# The same fine model, forcing and step as `process_law.py` (a notebook runs whole, so
# its few functions are repeated here rather than imported).

# %%
NUM_SLOW, NUM_FAST = 8, 32
SCALE_RATIO = 10.0  # b and c; the coupling h is 1
FORCING = 20.0
FINE_STEP, HELD_STEP = 0.001, 0.005
NUM_PAIRS, NUM_PAIRS_FEW = 8000, 30


def resolved(slow: np.ndarray) -> np.ndarray:
    """The tendency of the slow variables without the fast ones."""
    advection = -np.roll(slow, 1, -1) * (np.roll(slow, 2, -1) - np.roll(slow, -1, -1))
    return advection - slow + FORCING


def fine_tendency(slow: np.ndarray, fast: np.ndarray) -> tuple[np.ndarray, ...]:
    """Tendencies of both scales, and the effect of the fast on the slow."""
    effect = -fast.reshape(*slow.shape, NUM_FAST).sum(-1)
    curl = np.roll(fast, -1, -1) * (np.roll(fast, -2, -1) - np.roll(fast, 1, -1))
    d_fast = -(SCALE_RATIO**2) * curl - SCALE_RATIO * fast
    return resolved(slow) + effect, d_fast + np.repeat(slow, NUM_FAST, -1), effect


def fine_run(num_members: int, seed: int) -> tuple[np.ndarray, np.ndarray]:
    """Slow states and targets, (time, member, k): five units after three of spin-up."""
    rng = np.random.default_rng(seed)
    slow = FORCING / 4 + rng.normal(size=(num_members, NUM_SLOW))
    fast = 0.1 * rng.normal(size=(num_members, NUM_SLOW * NUM_FAST))
    states, targets = [], []
    for step in range(8000):
        a = fine_tendency(slow, fast)
        if step >= 3000 and step % 5 == 0:
            states.append(slow)
            targets.append(a[2])
        half = FINE_STEP / 2
        b = fine_tendency(slow + half * a[0], fast + half * a[1])
        c = fine_tendency(slow + half * b[0], fast + half * b[1])
        d = fine_tendency(slow + FINE_STEP * c[0], fast + FINE_STEP * c[1])
        slow = slow + FINE_STEP / 6 * (a[0] + 2 * b[0] + 2 * c[0] + d[0])
        fast = fast + FINE_STEP / 6 * (a[1] + 2 * b[1] + 2 * c[1] + d[1])
    return np.stack(states), np.stack(targets)


def powers(slow: np.ndarray) -> np.ndarray:
    """The columns of the cubic, (..., 4)."""
    z = (slow - 2.5) / 5.0
    return np.stack([np.ones_like(z), z, z**2, z**3], -1)


def fit_cubic(slow: np.ndarray, target: np.ndarray) -> np.ndarray:
    """Ridge regression of the target on the cubic's columns."""
    columns = powers(slow)
    gram = columns.T @ columns + 1e-3 * np.eye(4)
    return np.linalg.solve(gram, columns.T @ target)


train_states, train_targets = fine_run(40, seed=0)
test_states, _ = fine_run(100, seed=1)
CLIMATE = test_states.std()

pick = np.random.default_rng(3).permutation(train_states[::20].size)
pair_states = train_states[::20].ravel()[pick]
pair_targets = train_targets[::20].ravel()[pick]
cubic = fit_cubic(pair_states[:NUM_PAIRS], pair_targets[:NUM_PAIRS])
missed = train_targets - powers(train_states) @ cubic
SIZE = missed.std()
correlation = np.array(
    [np.mean(missed[: len(missed) - lag] * missed[lag:]) / SIZE**2 for lag in range(100)]
)
MEMORY = HELD_STEP * int(np.argmax(correlation < np.exp(-1)))

# the size of the miss against the state: flat below zero, then a line
hinge = np.stack([np.ones(train_states.size), np.maximum(train_states.ravel(), 0)], -1)
spread_line = np.linalg.lstsq(
    hinge[::50], np.abs(missed.ravel()[::50]) * np.sqrt(np.pi / 2), rcond=None
)[0]
miss = {
    "climate_std": float(CLIMATE),
    "size": float(SIZE),
    "memory": float(MEMORY),
    "size_at_state_0": float(spread_line[0]),
    "size_at_state_15": float(spread_line[0] + 15 * spread_line[1]),
    "kurtosis": float(np.mean((missed / SIZE) ** 4)),
    "correlation_with_neighbour": float(np.mean(missed * np.roll(missed, 1, -1)) / SIZE**2),
}
print(json.dumps(miss, indent=1))

# %% [markdown]
# ### Where the spread goes, and its shape
#
# Every ensemble starts from the same uncertain state. `step` is what the transition adds:
# nothing, noise of the right size drawn afresh at each step, noise of the right size and
# memory, or noise whose size also follows the state.

# %%
NUM_MEMBERS = 40
BLOW_UP = 100.0
KEEP = np.exp(-HELD_STEP / MEMORY)  # what is left of the noise after one step


def next_noise(step: str, noise: np.ndarray, rng: np.random.Generator) -> np.ndarray:
    """One step of the unit noise: white, or an Ornstein-Uhlenbeck process."""
    if step == "exact":
        return noise
    fresh = rng.normal(size=noise.shape)
    return fresh if step == "no memory" else KEEP * noise + np.sqrt(1 - KEEP**2) * fresh


def coarse_step(
    slow: np.ndarray, noise: np.ndarray, step: str, weights: np.ndarray
) -> np.ndarray:
    """One RK4 step of the coarse model, with the noise held over the step."""
    size = SIZE
    if step == "follows the state":
        size = spread_line[0] + spread_line[1] * np.maximum(slow, 0)
    kick = 0.0 if step == "exact" else size * noise

    def tendency(x: np.ndarray) -> np.ndarray:
        return resolved(x) + (powers(x) * weights).sum(-1) + kick

    a = tendency(slow)
    b = tendency(slow + HELD_STEP / 2 * a)
    c = tendency(slow + HELD_STEP / 2 * b)
    d = tendency(slow + HELD_STEP * c)
    slow = slow + HELD_STEP / 6 * (a + 2 * b + 2 * c + d)
    return np.clip(slow, -BLOW_UP, BLOW_UP)


def ensemble_scores(
    step: str, start: float, few_pairs: bool = False, num_steps: int = 200
) -> dict[str, list[float]]:
    """Error, spread over error, CRPS and coverage of the ensemble, every tenth step."""
    rng = np.random.default_rng(5)
    truth = np.concatenate([test_states[o : o + num_steps + 1] for o in (0, 300, 600)], 1)
    centre = truth[0] + start * rng.normal(size=truth[0].shape)
    members = centre[:, None] + start * rng.normal(
        size=(len(centre), NUM_MEMBERS, NUM_SLOW)
    )
    weights = cubic
    if few_pairs:  # each member keeps a closure of its own, fitted on 30 pairs
        draws = [rng.permutation(NUM_PAIRS)[:NUM_PAIRS_FEW] for _ in range(NUM_MEMBERS)]
        fits = [fit_cubic(pair_states[i], pair_targets[i]) for i in draws]
        weights = np.stack(fits)[None, :, None]
    noise = rng.normal(size=members.shape)
    out: dict[str, list[float]] = {k: [] for k in ("time", "error", "ratio", "crps", "inside")}
    rank = np.arange(1, NUM_MEMBERS + 1)[None, :, None]
    for n in range(1, num_steps + 1):
        noise = next_noise(step, noise, rng)
        members = coarse_step(members, noise, step, weights)
        if n % 10:
            continue
        error = np.sqrt(np.mean((members.mean(1) - truth[n]) ** 2))
        spread = np.sqrt(members.var(1, ddof=1).mean() * (NUM_MEMBERS + 1) / NUM_MEMBERS)
        order = np.sort(members, 1)
        pairs = ((2 * rank - NUM_MEMBERS - 1) * order).sum(1)
        crps = np.abs(members - truth[n][:, None]).mean(1) - pairs / (
            NUM_MEMBERS * (NUM_MEMBERS - 1)
        )
        inside = (truth[n] > order[:, 1]) & (truth[n] < order[:, -2])
        out["time"].append(n * HELD_STEP)
        out["error"].append(float(error / CLIMATE))
        out["ratio"].append(float(spread / error))
        out["crps"].append(float(crps.mean() / CLIMATE))
        out["inside"].append(float(inside.mean()))
    return out


START = 0.1  # the error of the start, about 2% of the climate's spread
ensembles = {
    "start only": ensemble_scores("exact", START),
    "parameters": ensemble_scores("exact", START, few_pairs=True),
    "no memory": ensemble_scores("no memory", START),
    "memory": ensemble_scores("memory", START),
    "follows the state": ensemble_scores("follows the state", START),
    "start only, poor start": ensemble_scores("exact", 5 * START),
}
forecast = {
    name: {
        f"{key}_{label}": run[key][at]
        for label, at in (("half", 9), ("one", 19))
        for key in ("error", "ratio", "crps", "inside")
    }
    for name, run in ensembles.items()
}
print(json.dumps(forecast, indent=1))

# %% [markdown]
# ### How the coarse model carries an error
#
# The Jacobian F of the run from 0 to t, by finite differences, from 300 starts. Its
# singular values are the factors by which errors in eight directions have grown. A
# covariance is carried as F Σ Fᵀ, which we compare with an ensemble of the full model.

# %%
NUDGE = 1e-5
origins = test_states[[0, 300, 600]].reshape(-1, NUM_SLOW)
bundle = np.concatenate([origins[:, None], origins[:, None] + NUDGE * np.eye(NUM_SLOW)], 1)
still = np.zeros_like(bundle)
stretch = [np.ones((len(origins), NUM_SLOW))]
for n in range(1, 201):
    bundle = coarse_step(bundle, still, "exact", cubic)
    if n % 10 == 0:
        jacobian = (bundle[:, 1:] - bundle[:, :1]) / NUDGE
        stretch.append(np.linalg.svd(jacobian, compute_uv=False))
growth = np.stack(stretch)  # (time, start, direction)
linear = np.sqrt(np.mean(growth**2, axis=(1, 2)))


def ensemble_growth(start: float) -> float:
    """Spread after one time unit over the spread at the start, with the full model."""
    rng = np.random.default_rng(0)
    members = origins[:, None] + start * rng.normal(size=(len(origins), 200, NUM_SLOW))
    none = np.zeros_like(members)
    for _ in range(200):
        members = coarse_step(members, none, "exact", cubic)
    return float(np.sqrt(members.var(1, ddof=1).mean()) / start)


propagation = {
    "directions_half": np.median(growth[10], 0).tolist(),
    "directions_one": np.median(growth[20], 0).tolist(),
    "linear_one": float(linear[20]),
    "ensemble_one": {f"{s:g}": ensemble_growth(s) for s in (0.01, 0.1, 0.5)},
}
print(json.dumps(propagation, indent=1))

# %% [markdown]
# ## 2. The same choices in a filter
#
# A stochastic ensemble Kalman filter observes all eight slow variables every 0.1 time
# units with an instrument of known error. With a step that remembers, the noise is part
# of the state the filter updates. The filter is told the truth about the instrument
# (`inflation` 1) or is made to believe it is worse. An innovation is the observation
# minus the forecast mean; `ratio` is its size over the size the filter promised.

# %%
INSTRUMENT = 0.5  # about 10% of the climate's spread
CYCLE = 20  # held steps between observations
BURN = 10  # cycles left out of the scores


def filter_scores(step: str, inflation: float) -> dict[str, float]:
    """Innovation ratio and memory, and analysis error and spread over the instrument's."""
    rng = np.random.default_rng(9)
    truth = test_states
    believed = INSTRUMENT**2 * inflation
    centre = truth[0] + INSTRUMENT * rng.normal(size=truth[0].shape)
    members = centre[:, None] + INSTRUMENT * rng.normal(size=(truth.shape[1], 60, NUM_SLOW))
    noise = rng.normal(size=members.shape)
    innovations, promised, errors, spreads = [], [], [], []
    for n in range(1, len(truth)):
        noise = next_noise(step, noise, rng)
        members = coarse_step(members, noise, step, cubic)
        if n % CYCLE:
            continue
        observed = truth[n] + INSTRUMENT * rng.normal(size=truth[n].shape)
        innovations.append(observed - members.mean(1))
        joint = np.concatenate([members, noise], -1) if step == "memory" else members
        anomaly = joint - joint.mean(1, keepdims=True)
        seen = anomaly[..., :NUM_SLOW]
        cross = np.einsum("nmi,nmj->nij", anomaly, seen) / 59
        total = np.einsum("nmi,nmj->nij", seen, seen) / 59 + believed * np.eye(NUM_SLOW)
        gain = np.linalg.solve(total, cross.transpose(0, 2, 1)).transpose(0, 2, 1)
        drawn = observed[:, None] + np.sqrt(believed) * rng.normal(size=members.shape)
        joint = joint + np.einsum("nij,nmj->nmi", gain, drawn - members)
        members = joint[..., :NUM_SLOW]
        noise = joint[..., NUM_SLOW:] if step == "memory" else noise
        promised.append(np.einsum("nii->ni", total))
        errors.append((members.mean(1) - truth[n]) ** 2)
        spreads.append(members.var(1, ddof=1))
    d = np.stack(innovations)[BURN:]
    return {
        "ratio": float(np.sqrt(np.mean(d**2) / np.mean(promised[BURN:]))),
        "innovation_memory": float(np.mean(d[1:] * d[:-1]) / np.mean(d**2)),
        "analysis_error": float(np.sqrt(np.mean(errors[BURN:])) / INSTRUMENT),
        "analysis_spread": float(np.sqrt(np.mean(spreads[BURN:])) / INSTRUMENT),
    }


filters = {
    f"{step}, instrument x{inflation:g}": filter_scores(step, inflation)
    for step, inflation in (("exact", 1), ("exact", 7), ("no memory", 1), ("memory", 1))
}
print(json.dumps(filters, indent=1))

# %% [markdown]
# ## 3. One misfit, shared
#
# If the miss is a sum of independent Gaussian errors, the mean of each one given the miss
# is the miss times its share of the variance. SSH, five days after the last pass.

# %%
MISS_CM = 8.0
ACCOUNTS = {  # variances in cm²
    "the step is exact": {"start": 9.0, "observation": 4.0},
    "the step may err": {"start": 9.0, "step": 15.0, "observation": 16.0},
    "a parameter too": {"start": 9.0, "parameters": 8.0, "step": 15.0, "observation": 16.0},
}
shares = {
    name: {k: MISS_CM * v / sum(terms.values()) for k, v in terms.items()}
    for name, terms in ACCOUNTS.items()
}
print(json.dumps(shares, indent=1))

# %% [markdown]
# ### The same variances with another shape
#
# With any two densities, the observation's part of a miss d has the density
# p_obs(δ) p_rest(d − δ), up to a constant. We compare its mean with d when both are
# Gaussian, and when one of them is a Student-t with the same variance.

# %%
NU = 3.0  # degrees of freedom: the variance is finite, the tail is heavy
error = np.linspace(-150.0, 150.0, 30_001)  # cm


def density(variance: float, heavy: bool) -> np.ndarray:
    """A zero-mean density on the grid, up to a constant: Gaussian or Student-t."""
    if not heavy:
        return np.exp(-(error**2) / (2 * variance))
    scale2 = variance * (NU - 2) / NU
    return (1 + error**2 / (NU * scale2)) ** (-(NU + 1) / 2)


def observation_share(missed_by: float, heavy: str) -> float:
    """The part of a miss charged to the observation, 16 cm² against 24 for the rest."""
    own = density(16.0, heavy == "observation")
    rest = np.interp(missed_by - error, error, density(24.0, heavy == "model"))
    return float(np.sum(error * own * rest) / np.sum(own * rest) / missed_by)


misses = np.linspace(1.0, 40.0, 40)
tails = {
    heavy: [observation_share(d, heavy) for d in misses]
    for heavy in ("none", "observation", "model")
}
print({k: (round(v[7], 3), round(v[29], 3)) for k, v in tails.items()})

# %% [markdown]
# ## 4. Sea-surface height: the misfit against time, and along the track

# %%
INSTRUMENT_CM2, GRID_CM2, START_CM2, STEP_CM2_PER_DAY = 4.0, 12.0, 9.0, 3.0
GRID_LENGTH_KM, START_LENGTH_KM = 25.0, 100.0
days = np.arange(0.0, 11.0)
found = INSTRUMENT_CM2 + GRID_CM2 + START_CM2 + STEP_CM2_PER_DAY * days
first_promise = INSTRUMENT_CM2 + START_CM2
inflated = found[1:].mean()
separation = np.linspace(0.0, 250.0, 60)
from_start = START_CM2 * np.exp(-((separation / START_LENGTH_KM) ** 2) / 2)
from_grid = GRID_CM2 * np.exp(-((separation / GRID_LENGTH_KM) ** 2) / 2)
ssh = {
    "first_promise": first_promise,
    "inflated": float(inflated),
    "found_day_1": float(found[1]),
    "found_day_10": float(found[10]),
    "weight_first": START_CM2 / first_promise,
    "weight_inflated": float(START_CM2 / inflated),
    "weight_day_1": float((START_CM2 + STEP_CM2_PER_DAY) / found[1]),
    "weight_day_10": float((START_CM2 + 10 * STEP_CM2_PER_DAY) / found[10]),
}
print(json.dumps(ssh, indent=1))

# %% [markdown]
# ## 5. A methane plume: which errors average out
#
# A Gaussian plume seen from above, with Taylor's width from `process_law.py`. The rate is
# the least-squares amplitude of the template, Q̂ = gᵀy / gᵀg, so its variance is
# gᵀ Σ g / (gᵀg)² whatever the covariance Σ of the errors is.

# %%
RATE = 1000 / 3600  # kg s⁻¹
WIND, WIND_ERROR = 5.0, 1.5  # m s⁻¹
PIXEL_NOISE = 2e-4  # kg m⁻², about 2% of the methane column
SURFACE_NOISE, SURFACE_LENGTH = 5e-5, 300.0  # kg m⁻², m


def width(distance: np.ndarray) -> np.ndarray:
    """Taylor's (1921) crosswind width, with σ_v = 0.5 m s⁻¹ and τ_L = 300 s."""
    ages = distance / WIND / 300.0
    return np.sqrt(2 * (0.5 * 300.0) ** 2 * (ages - 1 + np.exp(-ages)))


def rate_errors(pixel: float) -> dict[str, float]:
    """Relative errors of the rate for square pixels of one side, in metres."""
    down = np.arange(200.0 + pixel / 2, 3200.0, pixel)
    cross = np.arange(-600.0 + pixel / 2, 600.0, pixel)
    spread = width(down)[:, None]
    template = np.exp(-((cross / spread) ** 2) / 2) / (np.sqrt(2 * np.pi) * spread * WIND)
    along, across = (
        np.exp(-(((v[:, None] - v) / SURFACE_LENGTH) ** 2) / 2) for v in (down, cross)
    )
    energy = np.sum(template**2)
    smooth = np.sum(template * (along @ template @ across))
    pixels = PIXEL_NOISE / np.sqrt(energy) / RATE
    surface = SURFACE_NOISE * np.sqrt(smooth) / energy / RATE
    wind = WIND_ERROR / WIND
    return {
        "number": template.size,
        "pixels": float(pixels),
        "surface": float(surface),
        "wind": wind,
        "total": float(np.sqrt(pixels**2 + surface**2 + wind**2)),
    }


sides = [200.0, 150.0, 120.0, 100.0, 75.0, 60.0, 50.0, 40.0, 30.0, 25.0, 20.0]
scene = {f"{side:g}": rate_errors(side) for side in sides}
at_60 = scene["60"]
plume = {
    "at_60m": at_60,
    "at_30m": scene["30"],
    "total_five_passes": at_60["total"] / np.sqrt(5),
}
print(json.dumps(plume, indent=1))

# %% [markdown]
# ## Write the numbers and the curves


# %%
def rounded(values: np.ndarray | list[float], digits: int = 4) -> list[float]:
    """A curve as JSON."""
    return [round(float(v), digits) for v in np.ravel(values)]


results = {
    "miss": miss,
    "forecast": forecast,
    "propagation": propagation,
    "filters": filters,
    "shares": shares,
    "ssh": ssh,
    "plume": plume,
    "curves": {
        "time": rounded(ensembles["memory"]["time"], 3),
        "ratio": {name: rounded(run["ratio"], 3) for name, run in ensembles.items()},
        "growth_time": rounded(np.arange(21) / 20, 3),
        "growth": [rounded(np.median(growth[..., i], 1), 5) for i in range(NUM_SLOW)],
        "miss_cm": rounded(misses),
        "share_observation": {name: rounded(v) for name, v in tails.items()},
        "days": rounded(days),
        "variance_found": rounded(found),
        "separation_km": rounded(separation, 2),
        "covariance_start": rounded(from_start),
        "covariance_both": rounded(from_start + from_grid),
        "num_pixels": [run["number"] for run in scene.values()],
        "error_pixels": rounded([run["pixels"] for run in scene.values()], 5),
        "error_surface": rounded(
            [np.hypot(run["pixels"], run["surface"]) for run in scene.values()], 5
        ),
        "error_total": rounded([run["total"] for run in scene.values()], 5),
    },
}
(OUT / "uncertainty_runs.json").write_text(json.dumps(results) + "\n")
