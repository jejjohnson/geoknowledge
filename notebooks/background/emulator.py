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
# # Background · the emulator: what it stands in for, and how it earns our trust
#
# Computes the numbers of
# `docs/lenses/mathematical_modelling/model_stack/model_stack_emulator.md`:
#
# 1. **How much structure, how many runs.** Three emulators of the toy atmosphere's step
#    (Lorenz, 1996), from one that is told nothing to one that keeps the resolved
#    dynamics, against the number of training states, inside and outside the training range.
# 2. **One step or a rollout.** The same small emulator, trained on one step and on ten.
# 3. **Slopes.** The gradient that an inference would get through each emulator.
# 4. **Disagreement.** The spread of twenty emulators against their error.
# 5. **Sea-surface height.** A squared loss, when the map that is read does not settle
#    where the eddies go.
# 6. **A methane plume.** An emulated template (principal components and Gaussian
#    processes), the rate it returns against the wind, and intervals with and without the
#    emulator's own spread.
#
# The data are synthetic. It reads the closure of the toy from `solve_runs.json` (written
# by `solve.py`) and writes `emulator_runs.json`, both in `docs/images/lens_model_stack/`.
# It needs numpy and scipy, and takes less than a minute:
#
#     pixi run --manifest-path ../geostack/pixi.toml -e background python notebooks/background/emulator.py

# %%
"""Run the emulator experiments and the worked examples; write the numbers."""

from __future__ import annotations

import json
import os
from collections.abc import Callable
from pathlib import Path

import numpy as np
from scipy.linalg import cho_factor, cho_solve
from scipy.special import k0e
from scipy.stats import qmc


ROOT = next(p for p in Path(__file__).resolve().parents if (p / "myst.yml").exists())
OUT = Path(os.environ.get("BACKGROUND_OUT", ROOT / "docs/images/lens_model_stack"))
OUT.mkdir(parents=True, exist_ok=True)

# %% [markdown]
# ## 1. The solve that is replaced
#
# The coarse toy of the solve page, eight slow variables with a cubic closure, run with
# RK4. One call of the emulator stands in for four of its steps. The forcing is an input.

# %%
SOLVE = json.loads((ROOT / "docs/images/lens_model_stack/solve_runs.json").read_text())
CLOSURE = np.polyfit(SOLVE["swap"]["closure_at"], SOLVE["swap"]["closure"]["fine RK4"], 3)
CLIMATE = SOLVE["toy"]["climate_std"]
MODEL_ERROR = SOLVE["toy"]["model_error"]
NUM_SLOW = 8
CALL = 0.05  # time units covered by one call
SUBSTEPS = 4
CALLS = 10  # half a time unit, the horizon of the solve page
TRAIN_RANGE = (16.0, 22.0)  # the forcings of the training runs
BOUND = 100.0

Step = Callable[[np.ndarray, np.ndarray], np.ndarray]


def resolved(x: np.ndarray, forcing: np.ndarray) -> np.ndarray:
    """The tendency without the closure."""
    return -np.roll(x, 1, -1) * (np.roll(x, 2, -1) - np.roll(x, -1, -1)) - x + forcing


def closed(x: np.ndarray, forcing: np.ndarray) -> np.ndarray:
    """The tendency with the cubic closure."""
    return resolved(x, forcing) + np.polyval(CLOSURE, x)


def rk4(f: Step, x: np.ndarray, forcing: np.ndarray, h: float) -> np.ndarray:
    """One step of the classical RK4."""
    a = f(x, forcing)
    b = f(x + h / 2 * a, forcing)
    c = f(x + h / 2 * b, forcing)
    return x + h / 6 * (a + 2 * b + 2 * c + f(x + h * c, forcing))


def solve(x: np.ndarray, forcing: np.ndarray) -> np.ndarray:
    """What one call of the emulator stands in for."""
    for _ in range(SUBSTEPS):
        x = rk4(closed, x, forcing, CALL / SUBSTEPS)
    return x


def climate(forcing: np.ndarray, seed: int) -> tuple[np.ndarray, np.ndarray]:
    """States on the attractor, one per forcing."""
    rng = np.random.default_rng(seed)
    forcing = np.asarray(forcing, float)[:, None]
    x = forcing / 4 + rng.normal(size=(len(forcing), NUM_SLOW))
    for _ in range(200):
        x = solve(x, forcing)
    return x, forcing


def march(step: Step, x: np.ndarray, forcing: np.ndarray, calls: int = CALLS) -> np.ndarray:
    """Call a step in a loop; a run that leaves is stopped at the bound."""
    for _ in range(calls):
        y = step(x, forcing)
        x = np.clip(y.real, -BOUND, BOUND) + (1j * y.imag if np.iscomplexobj(y) else 0)
    return x


def rms(error: np.ndarray) -> float:
    """Root mean square over the climate's spread."""
    return float(np.sqrt(np.mean(error**2)) / CLIMATE)


rng = np.random.default_rng(0)
train_x, train_f = climate(rng.uniform(*TRAIN_RANGE, 10000), seed=1)
train_y = solve(train_x, train_f)
FORCINGS = (17, 18, 19, 20, 21, 22, 23, 24)
tests = {f: climate(np.full(500, float(f)), seed=2) for f in FORCINGS}
inside = climate(np.random.default_rng(9).uniform(*TRAIN_RANGE, 1000), seed=3)

# %% [markdown]
# ### Three emulators
#
# All three are the same kind of network: one hidden layer whose inner weights are drawn
# at random and kept, so that training is a linear least-squares problem. They differ in
# what they are told. *Told nothing*: all eight values in, all eight out. *Local and
# shared*: each cell from its neighbours, the same map in every cell. *Keeps the
# dynamics*: one long RK4 step of the resolved tendency, plus a local, shared correction.

# %%
OFFSETS = (-3, -2, -1, 0, 1, 2)


def neighbours(x: np.ndarray, forcing: np.ndarray) -> np.ndarray:
    """Each cell's stencil and the forcing, scaled, (..., k, 7)."""
    cells = np.stack([np.roll(x, -o, -1) for o in OFFSETS], -1)
    level = np.broadcast_to(np.asarray(forcing)[..., None], (*x.shape, 1))
    return np.concatenate([(cells - 2.5) / 5, (level - 19) / 3], -1)


class Emulator:
    """A network with one random hidden layer, fitted by ridge regression."""

    def __init__(self, kind: str, hidden: int, seed: int, ridge: float) -> None:
        self.kind, self.hidden, self.ridge = kind, hidden, ridge
        self.rng = np.random.default_rng(seed)

    def inputs(self, x: np.ndarray, forcing: np.ndarray) -> np.ndarray:
        if self.kind == "told nothing":
            return np.concatenate([(x - 2.5) / 5, (forcing - 19) / 3], -1)
        return neighbours(x, forcing)

    def kept(self, x: np.ndarray, forcing: np.ndarray) -> np.ndarray:
        """The part that is not learned."""
        return rk4(resolved, x, forcing, CALL) if self.kind == "keeps the dynamics" else x

    def features(self, z: np.ndarray) -> np.ndarray:
        one = np.ones((*z.shape[:-1], 1))
        return np.concatenate([one, z, np.tanh(z @ self.inner + self.shift)], -1)

    def fit(self, x: np.ndarray, forcing: np.ndarray, y: np.ndarray) -> Emulator:
        z = self.inputs(x, forcing)
        self.inner = 0.15 * self.rng.normal(size=(z.shape[-1], self.hidden))
        self.shift = self.rng.uniform(-1.5, 1.5, self.hidden)
        p, target = self.features(z), y - self.kept(x, forcing)
        if self.kind != "told nothing":
            p, target = p.reshape(-1, p.shape[-1]), target.reshape(-1, 1)
        gram = p.T @ p + self.ridge * len(p) * np.eye(p.shape[1])
        self.outer = np.linalg.solve(gram, p.T @ target)
        return self

    def __call__(self, x: np.ndarray, forcing: np.ndarray) -> np.ndarray:
        out = self.features(self.inputs(x, forcing)) @ self.outer
        return self.kept(x, forcing) + (out if self.kind == "told nothing" else out[..., 0])


KINDS = ("told nothing", "local and shared", "keeps the dynamics")
SIZES = [30, 60, 100, 200, 300, 600, 1000, 2000, 3000, 6000, 10000]
RIDGES = (1e-8, 1e-6, 1e-4)


def scores(step: Step, x: np.ndarray, forcing: np.ndarray) -> dict[str, float]:
    """Error of one call and of a forecast, against the solve."""
    return {
        "one_call": rms(step(x, forcing) - solve(x, forcing)),
        "forecast": rms(march(step, x, forcing) - march(solve, x, forcing)),
    }


def tuned(kind: str, n: int) -> Emulator:
    """The ridge that forecasts best on 200 states nobody trains or tests on."""
    x, forcing = climate(np.random.default_rng(4).uniform(*TRAIN_RANGE, 200), seed=5)
    fits = [Emulator(kind, 300, 5, r).fit(train_x[:n], train_f[:n], train_y[:n]) for r in RIDGES]
    return min(fits, key=lambda e: scores(e, x, forcing)["forecast"])


structure: dict[str, dict] = {}
largest: dict[str, Emulator] = {}
for kind in KINDS:
    fits = [tuned(kind, n) for n in SIZES]
    largest[kind] = fits[-1]
    curve = [scores(e, *inside) for e in fits]
    structure[kind] = {
        "one_call": [s["one_call"] for s in curve],
        "forecast": [s["forecast"] for s in curve],
        "by_forcing": [scores(fits[-1], *tests[f])["forecast"] for f in FORCINGS],
    }
    print(kind, [f"{s:.3f}" for s in structure[kind]["forecast"]])
    print("  by forcing", [f"{s:.3f}" for s in structure[kind]["by_forcing"]])


def without_learning(x: np.ndarray, forcing: np.ndarray) -> np.ndarray:
    """The part the third emulator keeps, on its own."""
    return rk4(resolved, x, forcing, CALL)


# is the floor of the curves the runs or the network? the same states, a wider layer
structure["wider"] = {
    kind: scores(Emulator(kind, 1000, 5, 1e-8).fit(train_x[:n], train_f[:n], train_y[:n]), *inside)["forecast"]
    for kind, n in (("told nothing", 10000), ("local and shared", 3000))
}
print("with 1000 hidden units", structure["wider"])
structure["kept part alone"] = scores(without_learning, *inside)
print("kept part alone", structure["kept part alone"])

# %% [markdown]
# ## 2. One step or a rollout
#
# A small emulator on purpose (36 weights, a quadratic of the stencil), so that it cannot
# fit everything and the loss decides what it gets right.

# %%


def quadratic(x: np.ndarray, forcing: np.ndarray) -> np.ndarray:
    """Every product of the stencil's values up to degree two, (..., k, 36)."""
    z = neighbours(x, forcing)
    n = z.shape[-1]
    pairs = [z[..., i] * z[..., j] for i in range(n) for j in range(i, n)]
    return np.stack([np.ones(z.shape[:-1]), *np.moveaxis(z, -1, 0), *pairs], -1)


def small(weights: np.ndarray) -> Step:
    """The small emulator with given weights."""
    return lambda x, forcing: x + quadratic(x, forcing) @ weights


def train_small(num_states: int, calls: int, sweeps: int = 8) -> np.ndarray:
    """Least squares on one call, then Gauss-Newton on a rollout of `calls`."""
    x, forcing = train_x[:num_states], train_f[:num_states]
    path = [x]
    for _ in range(calls):
        path.append(solve(path[-1], forcing))
    p = quadratic(x, forcing)
    weights = np.linalg.lstsq(p.reshape(-1, p.shape[-1]), (path[1] - x).ravel(), rcond=None)[0]
    if calls == 1:
        return weights

    def rollout(w: np.ndarray) -> np.ndarray:
        y, out = x, []
        for _ in range(calls):
            y = np.clip(small(w)(y, forcing), -BOUND, BOUND)
            out.append(y)
        return np.stack(out).ravel()

    goal = np.stack(path[1:]).ravel()
    for _ in range(sweeps):
        base = rollout(weights)
        nudges = 1e-5 * np.eye(len(weights))
        slope = np.stack([(rollout(weights + d) - base) / 1e-5 for d in nudges], -1)
        weights = weights + np.linalg.lstsq(slope, goal - base, rcond=1e-10)[0]
    return weights


LONG_CALLS = 2000  # a hundred time units
long_start = climate(np.full(1000, 19.0), seed=7)
rollout_runs: dict[str, dict] = {}
for calls in (1, CALLS):
    step = small(train_small(300, calls))
    far = march(step, *long_start, LONG_CALLS)
    rollout_runs[f"trained on {calls}"] = {
        **scores(step, *inside),
        "left_of_1000": int((abs(far).max(-1) >= 30).sum()),
    }
rollout_runs["solve"] = {
    "left_of_1000": int((abs(march(solve, *long_start, LONG_CALLS)).max(-1) >= 30).sum())
}
print(json.dumps(rollout_runs, indent=1))

# %% [markdown]
# ## 3. The gradient through an emulator
#
# The gradient of ½‖x(T) − goal‖² with respect to the start, by complex steps, through
# the solve and through each emulator. The goal is a run from a start that is a little off.

# %%


def gradient(step: Step, x: np.ndarray, forcing: np.ndarray, goal: np.ndarray) -> np.ndarray:
    """One gradient per member, (member, k)."""
    out = np.empty_like(x)
    for j in range(NUM_SLOW):
        end = march(step, x + 1e-20j * np.eye(NUM_SLOW)[j], forcing)
        out[:, j] = ((end.real - goal) * end.imag).sum(-1) / 1e-20
    return out


x0, f0 = inside[0][:300], inside[1][:300]
off = x0 + 0.1 * CLIMATE * np.random.default_rng(6).normal(size=x0.shape)
goal = march(solve, off, f0)
reference = gradient(solve, x0, f0, goal)
slopes = {}
for kind, emulator in largest.items():
    g = gradient(emulator, x0, f0, goal)
    size = np.linalg.norm(reference, axis=-1)
    cosine = (g * reference).sum(-1) / np.linalg.norm(g, axis=-1) / size
    slopes[kind] = {
        "median_relative_error": float(np.median(np.linalg.norm(g - reference, axis=-1) / size)),
        "median_angle_deg": float(np.degrees(np.median(np.arccos(np.clip(cosine, -1, 1))))),
    }
print(json.dumps(slopes, indent=1))

# %% [markdown]
# ## 4. Do twenty emulators disagree where they are wrong?
#
# Each has its own random layer and its own resample of 300 training states.

# %%
disagreement: dict[str, dict] = {}
for kind in KINDS[1:]:
    members = []
    for seed in range(20):
        pick = np.random.default_rng(seed).integers(0, 300, 300)
        fit = Emulator(kind, 60, seed, 1e-6).fit(train_x[pick], train_f[pick], train_y[pick])
        members.append(fit)
    rows = {"error": [], "spread": []}
    for f in FORCINGS:
        x, forcing = tests[f][0][:300], tests[f][1][:300]
        runs = np.stack([march(e, x, forcing) for e in members])
        rows["error"].append(rms(runs.mean(0) - march(solve, x, forcing)))
        rows["spread"].append(float(np.sqrt(runs.var(0, ddof=1).mean()) / CLIMATE))
    disagreement[kind] = rows
print(json.dumps(disagreement))

# %% [markdown]
# ## 5. Sea-surface height: the loss decides what the eddies look like
#
# Maps along a line of 64 cells of 25 km. A current carries the eddies for ten days: 5 cm/s
# that every run shares, and a part with a spread of 3 cm/s that belongs to the deep layer
# and that the surface map does not show. For this problem the best squared-loss emulator
# is linear in the map, one complex number per wavelength, so we fit exactly that.

# %%
CELLS, CELL_KM = 64, 25.0
WAVENUMBER = 2 * np.pi * np.fft.rfftfreq(CELLS, CELL_KM)
WAVELENGTH = np.divide(2 * np.pi, WAVENUMBER, out=np.full(len(WAVENUMBER), np.inf), where=WAVENUMBER > 0)
SHARED, HIDDEN, DAY_KM = 0.05, 0.03, 86.4  # m/s, m/s, km per day at 1 m/s
AMPLITUDE = np.where(np.isfinite(WAVELENGTH), 1 / (1 + (200 / WAVELENGTH) ** 4), 0.0)


def maps(num: int, seed: int) -> tuple[np.ndarray, np.ndarray]:
    """Fourier coefficients of maps, and each run's current in m/s."""
    rng = np.random.default_rng(seed)
    shape = (num, len(WAVENUMBER))
    waves = AMPLITUDE * (rng.normal(size=shape) + 1j * rng.normal(size=shape))
    return waves, SHARED + HIDDEN * rng.normal(size=(num, 1))


def carried(waves: np.ndarray, current: np.ndarray, days: float) -> np.ndarray:
    """The solve: the maps `days` later."""
    return waves * np.exp(-1j * WAVENUMBER * current * DAY_KM * days)


def fit_squared(num: int, days: float) -> np.ndarray:
    """Least squares, one complex weight per wavelength."""
    waves, current = maps(num, seed=1)
    later = carried(waves, current, days)
    energy = (abs(waves) ** 2).sum(0)
    top = (np.conj(waves) * later).sum(0)
    return np.divide(top, energy, out=np.zeros_like(top), where=energy > 0)


def relative(error: np.ndarray, truth: np.ndarray) -> float:
    """Error over the signal."""
    return float(np.sqrt((abs(error) ** 2).sum() / (abs(truth) ** 2).sum()))


start, current = maps(4000, seed=2)
truth = carried(start, current, 10)
NUM_PAIRS = 4000
one_jump, one_day = fit_squared(NUM_PAIRS, 10), fit_squared(NUM_PAIRS, 1)
other = SHARED + HIDDEN * np.random.default_rng(3).normal(size=current.shape)
# with yesterday's map: the current is the slope of the phase between the two maps
yesterday = carried(start, current, -1)
turn = np.angle(start * np.conj(yesterday))
weight = AMPLITUDE**2 * WAVENUMBER
read_current = -(turn * weight).sum(-1, keepdims=True) / ((weight * WAVENUMBER).sum() * DAY_KM)
emulated = {
    "one jump of ten days": start * one_jump,
    "ten jumps of a day": start * one_day**10,
    "a draw": carried(start, other, 10),
    "reads yesterday's map too": carried(start, read_current, 10),
}
shown = {lam: int(np.argmin(abs(WAVELENGTH - lam))) for lam in (400, 200, 100)}
kept = {k: np.sqrt((abs(v) ** 2).sum(0) / np.maximum((abs(truth) ** 2).sum(0), 1e-30)) for k, v in emulated.items()}
ssh = {
    name: {
        "relative_error": relative(v - truth, truth),
        "height_kept": {str(lam): float(kept[name][i]) for lam, i in shown.items()},
    }
    for name, v in emulated.items()
}
ssh["spread_of_position_km"] = HIDDEN * DAY_KM * 10
ssh["formula"] = {
    str(lam): float(np.exp(-((WAVENUMBER[i] * HIDDEN * DAY_KM * 10) ** 2) / 2))
    for lam, i in shown.items()
}
ssh["height_kept_200_by_pairs"] = {
    str(n): float(abs(fit_squared(n, 10)[shown[200]])) for n in (400, 4000, 40000)
}
print(json.dumps(ssh, indent=1))

# %% [markdown]
# ## 6. A methane plume: an emulated template and the rate it returns
#
# The exact steady plume of the solve page stands in for an expensive run. The wind points
# along the image, the pixels are 60 m, and the inputs are the wind speed and the
# turbulent diffusivity. The emulator is a Gaussian process on each of the leading
# principal components of the template [Higdon et al., 2008].

# %%
EAST, NORTH = np.meshgrid(np.arange(210.0, 3001.0, 60.0), np.arange(-810.0, 811.0, 60.0), indexing="ij")
WINDS, MIXING = (3.0, 9.0), (40.0, 120.0)  # m/s and m²/s covered by the training runs


def template(inputs: np.ndarray) -> np.ndarray:
    """Column mass per unit rate over the pixels, for (wind, diffusivity)."""
    wind, diffusivity = inputs
    r = np.hypot(EAST, NORTH)
    peclet = wind / (2 * diffusivity)
    return (np.exp(peclet * (EAST - r)) * k0e(peclet * r) / (2 * np.pi * diffusivity)).ravel()


def design(num: int) -> np.ndarray:
    """A space-filling design (Sobol) of training inputs, (num, 2)."""
    low, high = np.array([WINDS[0], MIXING[0]]), np.array([WINDS[1], MIXING[1]])
    return low + (high - low) * qmc.Sobol(2, seed=3).random(num)


class TemplateGP:
    """Principal components of the runs, with a Gaussian process for each score."""

    def __init__(self, inputs: np.ndarray, runs: np.ndarray, keep: int = 6) -> None:
        self.low, self.span = inputs.min(0), np.ptp(inputs, 0)
        self.x = (inputs - self.low) / self.span
        self.mean = runs.mean(0)
        u, d, vt = np.linalg.svd(runs - self.mean, full_matrices=False)
        self.basis = vt[:keep]
        z = u[:, :keep] * d[:keep]
        self.centre, self.scale = z.mean(0), z.std(0)
        self.fits = [self._fit((z[:, j] - self.centre[j]) / self.scale[j]) for j in range(keep)]

    @staticmethod
    def _kernel(a: np.ndarray, b: np.ndarray, lengths: tuple[float, float]) -> np.ndarray:
        return np.exp(-0.5 * (((a[:, None] - b[None]) / np.array(lengths)) ** 2).sum(-1))

    def _fit(self, z: np.ndarray) -> tuple:
        """Length scales by maximum likelihood on a grid; the variance in closed form."""
        best = None
        n = len(z)
        for lengths in ((a, b) for a in np.geomspace(0.2, 8, 16) for b in np.geomspace(0.2, 8, 16)):
            factor = cho_factor(self._kernel(self.x, self.x, lengths) + 1e-6 * np.eye(n), lower=True)
            alpha = cho_solve(factor, z)
            variance = z @ alpha / n
            fit = -0.5 * n * np.log(variance) - np.log(np.diag(factor[0])).sum()
            if best is None or fit > best[0]:
                best = (fit, lengths, factor, alpha, variance)
        return best[1:]

    def __call__(self, inputs: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
        """The template, and the variance of each component's score."""
        x = (np.atleast_2d(inputs) - self.low) / self.span
        scores, variances = [], []
        for j, (lengths, factor, alpha, variance) in enumerate(self.fits):
            k = self._kernel(x, self.x, lengths)[0]
            scores.append(self.centre[j] + self.scale[j] * (k @ alpha))
            left = max(1 - k @ cho_solve(factor, k), 1e-12)
            variances.append(variance * left * self.scale[j] ** 2)
        return self.mean + np.array(scores) @ self.basis, np.array(variances)


def rate(g: np.ndarray, image: np.ndarray) -> float:
    """Least squares for the rate."""
    return float(g @ image / (g @ g))


runs_at = design(16)
runs = np.array([template(x) for x in runs_at])
plain = TemplateGP(runs_at, runs)
# the same mass must leave at every wind, so g times the wind changes little with the wind
scaled = TemplateGP(runs_at, runs * runs_at[:, :1])
calm = np.array([[1.0, 50.0], [1.0, 100.0], [2.0, 75.0]])
more_at = np.vstack([runs_at, calm])
more = np.array([template(x) for x in more_at])
extended = TemplateGP(more_at, more)
winds = np.round(np.arange(1.0, 9.01, 0.25), 2)
by_wind = {"16 runs": [], "16 runs, spread": [], "scaled by the wind": [], "3 calm runs added": []}
for wind in winds:
    at = np.array([wind, 75.0])
    image = template(at)
    g, variances = plain(at)
    by_wind["16 runs"].append(rate(g, image))
    by_wind["16 runs, spread"].append(float(np.sqrt((variances * (plain.basis @ g) ** 2).sum()) / (g @ g)))
    by_wind["scaled by the wind"].append(rate(scaled(at)[0] / wind, image))
    by_wind["3 calm runs added"].append(rate(extended(at)[0], image))
quoted = {
    str(w): {k: v[list(winds).index(w)] for k, v in by_wind.items()} for w in (1.0, 1.5, 2.0, 3.0, 5.0)
}
print(json.dumps(quoted, indent=1))

# %% [markdown]
# ### Intervals, with and without the emulator's own spread
#
# Eight training runs, 2000 images at inputs inside the training range, each with pixel
# noise of 5% of the peak of the plume at 5 m/s. The interval covers 90% if the variance
# is right. The emulator's error is left out, taken from the Gaussian process, or measured
# by leaving out one training run at a time.

# %%
rough_at = design(8)
rough = TemplateGP(rough_at, np.array([template(x) for x in rough_at]))
# the error in the rate at each training run, from an emulator that never saw that run
left_out = []
for i in range(len(rough_at)):
    others = np.delete(rough_at, i, axis=0)
    g, _ = TemplateGP(others, np.array([template(x) for x in others]))(rough_at[i])
    left_out.append(rate(g, template(rough_at[i])) - 1)
measured = float(np.sqrt(np.mean(np.square(left_out))))
noise = 0.05 * template(np.array([5.0, 75.0])).max()
rng = np.random.default_rng(8)
low, high = np.array([WINDS[0], MIXING[0]]), np.array([WINDS[1], MIXING[1]])
hits = {"noise only": 0, "and its own spread": 0, "and its left-out error": 0, "with the solve": 0}
half = {k: [] for k in hits}
NUM_IMAGES = 2000
for _ in range(NUM_IMAGES):
    at = low + (high - low) * rng.random(2)
    clean = template(at)
    image = clean + noise * rng.normal(size=clean.shape)
    g, variances = rough(at)
    pixel = noise**2 / (g @ g)
    guess = rate(g, image)
    own = guess**2 * (variances * (rough.basis @ g) ** 2).sum() / (g @ g) ** 2
    for name, centre, variance in (
        ("noise only", guess, pixel),
        ("and its own spread", guess, pixel + own),
        ("and its left-out error", guess, pixel + (guess * measured) ** 2),
        ("with the solve", rate(clean, image), noise**2 / (clean @ clean)),
    ):
        width = 1.645 * np.sqrt(variance)
        hits[name] += abs(centre - 1) < width
        half[name].append(width)
coverage = {
    k: {"covers": float(v / NUM_IMAGES), "median_half_width": float(np.median(half[k]))}
    for k, v in hits.items()
}
coverage["left_out_error"] = measured
print(json.dumps(coverage, indent=1))

# %% [markdown]
# ## Write the numbers and the curves


# %%
def rounded(values: np.ndarray | list[float], digits: int = 4) -> list[float]:
    """A curve as JSON."""
    return [float(f"{float(v):.{digits}g}") for v in np.ravel(values)]


long_enough = (WAVELENGTH >= 60) & np.isfinite(WAVELENGTH)
results = {
    "model_error": MODEL_ERROR,
    "structure": structure,
    "rollout": rollout_runs,
    "slopes": slopes,
    "disagreement": disagreement,
    "ssh": ssh,
    "plume": {"by_wind": quoted, "coverage": coverage},
    "curves": {
        "sizes": SIZES,
        "forcings": list(FORCINGS),
        "wavelength_km": rounded(WAVELENGTH[long_enough]),
        "kept": {k: rounded(v[long_enough]) for k, v in kept.items()},
        "wind": rounded(winds),
        "rate": {k: rounded(v) for k, v in by_wind.items()},
    },
}
(OUT / "emulator_runs.json").write_text(json.dumps(results) + "\n")
