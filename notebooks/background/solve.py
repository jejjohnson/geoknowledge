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
# # Background · the solve: what it cuts short, and how the error is kept in check
#
# Computes the numbers of
# `docs/lenses/mathematical_modelling/model_stack/model_stack_solve.md`:
#
# 1. **Error against work.** The toy atmosphere of `process_law.py` (Lorenz, 1996), run
#    with four time steppers at many steps, against a very fine run of the same equations.
#    The error of its closure, against the two-scale model, is the line below which a
#    better solve buys nothing.
# 2. **A closure that learned its solver.** The closure is fitted twice, once from exact
#    tendencies and once through a coarse Euler step, and each is run with both solvers.
# 3. **Two adjoints.** The gradient of the discrete run against the continuous adjoint
#    integrated on the same steps.
# 4. **An inner solve.** How many Jacobi sweeps a streamfunction needs.
# 5. **Sea-surface height.** A 200 km wave carried for ten days across a 1/4° grid by
#    four advection schemes.
# 6. **A methane plume.** The steady plume on a grid, against its exact solution, for
#    several angles between the wind and the grid.
#
# The data are synthetic. It writes `solve_runs.json` in `docs/images/lens_model_stack/`:
# the numbers the page quotes and the curves `make_svgs.py` draws from them. It needs
# numpy and scipy, and takes about a minute:
#
#     pixi run --manifest-path ../geostack/pixi.toml -e background python notebooks/background/solve.py

# %%
"""Run the solver experiments and the worked examples; write the numbers."""

from __future__ import annotations

import json
import os
from collections.abc import Callable
from pathlib import Path

import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import spsolve
from scipy.special import k0e


ROOT = next(p for p in Path(__file__).resolve().parents if (p / "myst.yml").exists())
OUT = Path(os.environ.get("BACKGROUND_OUT", ROOT / "docs/images/lens_model_stack"))
OUT.mkdir(parents=True, exist_ok=True)

# %% [markdown]
# ## 1. The toy and its closure
#
# The same two-scale model as in `process_law.py` (a notebook runs whole, so its few
# functions are repeated here). The coarse model keeps the slow variables and closes them
# with a cubic of the cell.

# %%
NUM_SLOW, NUM_FAST = 8, 32
SCALE_RATIO = 10.0  # b and c; the coupling h is 1
FORCING = 20.0
FINE_STEP = 0.001
HORIZON = 0.5  # time units, two or three days by Lorenz's scaling
SAVE = 0.05  # time between the saved states of the two-scale runs
BLOW_UP = 1e3

Tendency = Callable[[np.ndarray], np.ndarray]


def resolved(slow: np.ndarray) -> np.ndarray:
    """The tendency of the slow variables without the fast ones."""
    advection = -np.roll(slow, 1, -1) * (np.roll(slow, 2, -1) - np.roll(slow, -1, -1))
    return advection - slow + slow.dtype.type(FORCING)


def fine_tendency(slow: np.ndarray, fast: np.ndarray) -> tuple[np.ndarray, ...]:
    """Tendencies of both scales, and the effect of the fast on the slow."""
    effect = -fast.reshape(*slow.shape, NUM_FAST).sum(-1)
    curl = np.roll(fast, -1, -1) * (np.roll(fast, -2, -1) - np.roll(fast, 1, -1))
    d_fast = -(SCALE_RATIO**2) * curl - SCALE_RATIO * fast
    return resolved(slow) + effect, d_fast + np.repeat(slow, NUM_FAST, -1), effect


def fine_run(num_members: int, seed: int) -> tuple[np.ndarray, np.ndarray]:
    """Slow states and targets, (time, member, k), every `SAVE` after a spin-up."""
    rng = np.random.default_rng(seed)
    slow = FORCING / 4 + rng.normal(size=(num_members, NUM_SLOW))
    fast = 0.1 * rng.normal(size=(num_members, NUM_SLOW * NUM_FAST))
    states, targets = [], []
    for step in range(5001):
        a = fine_tendency(slow, fast)
        if step >= 3000 and step % round(SAVE / FINE_STEP) == 0:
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
    """Least squares of the target on the cubic's columns."""
    return np.linalg.lstsq(powers(slow).reshape(-1, 4), target.ravel(), rcond=None)[0]


def closed(weights: np.ndarray) -> Tendency:
    """The coarse model's tendency with a cubic closure."""
    return lambda x: resolved(x) + powers(x) @ weights.astype(x.real.dtype)


train_states, train_targets = fine_run(60, seed=0)
test_states, _ = fine_run(200, seed=1)
CLIMATE = float(test_states.std())
cubic = fit_cubic(train_states, train_targets)

# %% [markdown]
# ### Four time steppers, scored by error against work
#
# Work is the number of tendency evaluations. The reference is RK4 at a very small step.


# %%
def euler(f: Tendency, x: np.ndarray, h: float) -> np.ndarray:
    """Forward Euler: one evaluation, first order."""
    return x + h * f(x)


def midpoint(f: Tendency, x: np.ndarray, h: float) -> np.ndarray:
    """The midpoint rule: two evaluations, second order."""
    return x + h * f(x + h / 2 * f(x))


def rk3(f: Tendency, x: np.ndarray, h: float) -> np.ndarray:
    """Shu and Osher's strong-stability-preserving RK3: three evaluations."""
    a = x + h * f(x)
    b = 0.75 * x + 0.25 * (a + h * f(a))
    return x / 3 + 2 / 3 * (b + h * f(b))


def rk4(f: Tendency, x: np.ndarray, h: float) -> np.ndarray:
    """The classical RK4: four evaluations, fourth order."""
    a = f(x)
    b = f(x + h / 2 * a)
    c = f(x + h / 2 * b)
    return x + h / 6 * (a + 2 * b + 2 * c + f(x + h * c))


SCHEMES = {"Euler": (euler, 1), "midpoint": (midpoint, 2), "RK3": (rk3, 3), "RK4": (rk4, 4)}


def march(scheme: Callable, f: Tendency, x: np.ndarray, h: float, steps: int) -> np.ndarray:
    """`steps` steps of one scheme; a run that blows up is stopped at the bound."""
    for _ in range(steps):
        x = np.clip(scheme(f, x, h), -BLOW_UP, BLOW_UP)
    return x


def rms(x: np.ndarray) -> float:
    """Root mean square over the climate's spread."""
    return float(np.sqrt(np.mean(np.asarray(x, float) ** 2)) / CLIMATE)


gap = round(HORIZON / SAVE)
starts = test_states[:-gap:10].reshape(-1, NUM_SLOW)
truth = test_states[gap::10].reshape(-1, NUM_SLOW)
model = closed(cubic)
exact = march(rk4, model, starts, HORIZON / 4000, 4000)
MODEL_ERROR = rms(exact - truth)

counts = [4, 5, 6, 8, 10, 13, 16, 20, 25, 32, 40, 50, 64, 80, 100, 160, 250, 400, 640, 1000]
work: dict[str, dict[str, list[float]]] = {}
for name, (scheme, cost) in SCHEMES.items():
    runs = [march(scheme, model, starts, HORIZON / n, n) for n in counts]
    work[name] = {
        "work": [cost * n for n in counts],
        "error": [rms(x - exact) for x in runs],
        "total": [rms(x - truth) for x in runs],
    }
single = starts.astype(np.float32)
work["RK4, single precision"] = {
    "work": [4 * n for n in counts],
    "error": [
        rms(march(rk4, model, single, np.float32(HORIZON / n), n).astype(float) - exact)
        for n in counts
    ],
}


def cheapest(name: str, bound: float) -> dict[str, float]:
    """The least work after which a scheme stays below an error."""
    errors = np.array(work[name]["error"])
    first = int(np.max(np.nonzero(errors > bound)[0], initial=-1)) + 1
    return {"steps": counts[first], "work": work[name]["work"][first], "error": errors[first]}


toy = {
    "climate_std": CLIMATE,
    "num_starts": len(starts),
    "model_error": MODEL_ERROR,
    "order": {
        n: float(np.log2(work[n]["error"][11] / work[n]["error"][14])) for n in SCHEMES
    },  # from 50 to 100 steps
    "a_tenth_of_model_error": {n: cheapest(n, MODEL_ERROR / 10) for n in SCHEMES},
    "single_floor": min(work["RK4, single precision"]["error"]),
    "rk4_100_steps": {
        "error": work["RK4"]["error"][14],
        "total": work["RK4"]["total"][14],
    },
}
print(json.dumps(toy, indent=1))
for n in SCHEMES:
    print(n, [f"{e:.1e}" for e in work[n]["error"]], [f"{e:.3f}" for e in work[n]["total"]])

# %% [markdown]
# ## 2. A closure that learned its solver
#
# The closure is fitted twice to the same states. From tendencies: the target is the true
# effect of the fast variables. Through the solver: the target is what a step of Euler
# needs to land on the next state of the fine run. Each is run with both solvers.

# %%
COARSE_STEP = 0.0125


def fit_through(scheme: Callable, h: float, sweeps: int = 12) -> np.ndarray:
    """Gauss-Newton on the one-step error of the coarse model against the fine run."""
    here, there = train_states[:-1], train_states[1:]
    weights = cubic.copy()
    steps = round(SAVE / h)
    for _ in range(sweeps):
        base = march(scheme, closed(weights), here, h, steps)
        columns = []
        for j in range(4):
            nudged = weights + 1e-5 * np.eye(4)[j]
            columns.append((march(scheme, closed(nudged), here, h, steps) - base) / 1e-5)
        slope = np.stack(columns, -1).reshape(-1, 4)
        weights += np.linalg.lstsq(slope, (there - base).ravel(), rcond=None)[0]
    return weights


through = {
    "coarse Euler": fit_through(euler, COARSE_STEP),
    "fine RK4": fit_through(rk4, COARSE_STEP / 5),
}
solvers = {"coarse Euler": (euler, COARSE_STEP), "fine RK4": (rk4, COARSE_STEP / 5)}
swap = {
    f"fitted with {fit}, run with {run}": rms(
        march(scheme, closed(weights), starts, h, round(HORIZON / h)) - truth
    )
    for fit, weights in through.items()
    for run, (scheme, h) in solvers.items()
}
at = np.array([-5.0, 0.0, 5.0, 10.0, 15.0])
swap["closure_at"] = at.tolist()
swap["closure"] = {k: (powers(at) @ w).tolist() for k, w in through.items()}
print(json.dumps(swap, indent=1))

# %% [markdown]
# ## 3. Two adjoints
#
# The gradient of J = ½‖x(T) − truth‖² with respect to the start. The complex-step
# derivative gives the exact gradient of what the scheme computed. The continuous adjoint
# dλ/dt = −Fᵀλ is integrated backwards on the same steps, along the saved run.

# %%
SLOPES = np.arange(1, 4) / 5.0


def transposed(x: np.ndarray, lam: np.ndarray) -> np.ndarray:
    """Fᵀλ, with F the Jacobian of the coarse tendency at x."""
    z = powers(x)
    local = (z[..., :3] * SLOPES) @ cubic[1:] - 1
    spread = np.roll(x, 1, -1) * lam
    carried = (np.roll(x, 2, -1) - np.roll(x, -1, -1)) * lam
    return local * lam - np.roll(spread, -2, -1) + np.roll(spread, 1, -1) - np.roll(carried, -1, -1)


def two_gradients(steps: int) -> tuple[np.ndarray, np.ndarray]:
    """The gradient of the midpoint scheme, and the continuous adjoint on its steps."""
    h = HORIZON / steps
    x0, goal = starts[:200], truth[:200]
    path = [x0]
    for _ in range(steps):
        path.append(midpoint(model, path[-1], h))
    discrete = np.empty_like(x0)
    for j in range(NUM_SLOW):
        x = x0 + 1e-20j * np.eye(NUM_SLOW)[j]
        for _ in range(steps):
            x = midpoint(model, x, h)
        discrete[:, j] = ((x.real - goal) * x.imag).sum(-1) / 1e-20
    lam = path[-1] - goal
    for n in range(steps, 0, -1):
        middle = (path[n] + path[n - 1]) / 2
        half = lam + h / 2 * transposed(path[n], lam)
        lam = lam + h * transposed(middle, half)
    return discrete, lam


adjoint = {}
for steps in (20, 40, 80, 160):
    discrete, continuous = two_gradients(steps)
    off = np.linalg.norm(continuous - discrete, axis=-1) / np.linalg.norm(discrete, axis=-1)
    adjoint[str(steps)] = {"step": HORIZON / steps, "median": float(np.median(off)), "p90": float(np.quantile(off, 0.9))}
# the dot-product test on Fᵀ, against a complex-step F
rng = np.random.default_rng(2)
x, dx, lam = (rng.normal(size=NUM_SLOW) for _ in range(3))
forward = model(x + 1e-20j * dx).imag / 1e-20
adjoint["dot_product_gap"] = float(abs(forward @ lam - dx @ transposed(x, lam)) / abs(forward @ lam))
print(json.dumps(adjoint, indent=1))

# %% [markdown]
# ## 4. An inner solve: sweeps for a streamfunction
#
# Jacobi sweeps on ∇²ψ − ψ/L² = q shrink the largest error by the same factor each time,
# known in closed form on an n by n grid.

# %%
GRID_KM = 25.0


def sweeps_to(gain: float, n: int, radius_km: float) -> int:
    """Jacobi sweeps that shrink the slowest error by `gain`."""
    factor = 4 * np.cos(np.pi / n) / (4 + (GRID_KM / radius_km) ** 2)
    return int(np.ceil(np.log(gain) / np.log(factor)))


inner = {
    f"n={n}, L={radius}": sweeps_to(0.01, n, radius)
    for n in (120, 360)
    for radius in (np.inf, 40.0)
}
print(json.dumps(inner, indent=1))

# %% [markdown]
# ## 5. Sea-surface height: a wave carried across the grid
#
# A current of 20 cm/s carries a wave for the ten days between two passes, on cells of
# 25 km, with an RK4 step small enough that only the derivative in space is wrong.

# %%
CURRENT, DAYS = 0.2, 10.0  # m s⁻¹
STENCILS = {
    "first-order upwind": {0: 1.0, -1: -1.0},
    "centred": {1: 0.5, -1: -0.5},
    "third-order upwind": {1: 1 / 3, 0: 1 / 2, -1: -1.0, -2: 1 / 6},
    "fifth-order upwind": {2: -1 / 20, 1: 1 / 2, 0: 1 / 3, -1: -1.0, -2: 1 / 4, -3: -1 / 30},
}


def after_ten_days(stencil: dict[int, float], wavelength_km: np.ndarray, cell_km: float) -> np.ndarray:
    """Complex amplitude left of a unit wave, relative to the wave carried exactly."""
    phase = 2 * np.pi * cell_km / wavelength_km
    symbol = sum(w * np.exp(1j * phase * offset) for offset, w in stencil.items())
    travelled = CURRENT * DAYS * 86400 / (cell_km * 1000)  # cells
    return np.exp(-travelled * (symbol - 1j * phase))


wave = {}
for name, stencil in STENCILS.items():
    left = after_ten_days(stencil, np.array([200.0]), GRID_KM)[0]
    wave[name] = {
        "height_left": float(abs(left)),
        "behind_km": float(np.angle(left) / (2 * np.pi) * 200.0),
        "rms_error": float(abs(left - 1)),
    }
numerical = CURRENT * GRID_KM * 1000 / 2
wave["numerical_diffusivity"] = numerical
wave["cell_for_upwind_to_match_730"] = 2 * 730 / CURRENT / 1000
wave["height_left_at_12th"] = {
    name: float(abs(after_ten_days(stencil, np.array([200.0]), GRID_KM / 3)[0]))
    for name, stencil in STENCILS.items()
}
wave["third_order_as_biharmonic"] = CURRENT * (GRID_KM * 1000) ** 3 / 12
# an eddy seen in section: a bump on a long periodic line, moved exactly or by a scheme
line = np.arange(0, 1600.0, GRID_KM / 5)
cells = np.arange(0, 1600.0, GRID_KM)
eddy = np.exp(-(((cells - 500.0) / 50.0) ** 2) / 2)
spectrum, frequency = np.fft.fft(eddy), 2 * np.pi * np.fft.fftfreq(len(cells))
travelled = CURRENT * DAYS * 86400 / (GRID_KM * 1000)


def shown(symbol: np.ndarray) -> np.ndarray:
    """The eddy after ten days under a scheme's symbol, on the fine line for drawing."""
    moved = spectrum * np.exp(-travelled * symbol)
    basis = np.exp(1j * np.outer(line / GRID_KM, frequency))
    return (basis @ moved).real / len(cells)


profiles = {"exact": shown(1j * frequency), "start": shown(0 * frequency)}
for name, stencil in STENCILS.items():
    profiles[name] = shown(sum(w * np.exp(1j * frequency * o) for o, w in stencil.items()))
wave["eddy"] = {
    k: {"peak": float(v.max()), "at_km": float(line[v.argmax()]), "lowest": float(v.min())}
    for k, v in profiles.items()
}
print(json.dumps(wave, indent=1))

# %% [markdown]
# ## 6. A methane plume on a grid that is not aligned with the wind
#
# Steady advection and diffusion, U·∇c = ν∇²c + a point source, with ν = 75 m² s⁻¹ and a
# wind of 5 m s⁻¹ as on the process-law page. The exact solution is a Bessel function. The
# grid's plume is the template g, the exact one the image, and the rate is the
# least-squares Q̂ = gᵀy / gᵀg over the pixels between 200 m and 3 km downwind.

# %%
WIND, DIFFUSIVITY = 5.0, 75.0


def exact_plume(east: np.ndarray, north: np.ndarray, angle: float) -> np.ndarray:
    """Column mass of a unit source, integrated in the vertical."""
    down = east * np.cos(angle) + north * np.sin(angle)
    r = np.maximum(np.hypot(east, north), 1.0)
    peclet = WIND / (2 * DIFFUSIVITY)
    return np.exp(peclet * (down - r)) * k0e(peclet * r) / (2 * np.pi * DIFFUSIVITY)


def gridded_plume(cell: float, angle: float, scheme: str) -> tuple[np.ndarray, ...]:
    """East, north and the steady numerical plume, by one sparse solve."""
    lo, hi = -600.0, 3600.0
    n = round((hi - lo) / cell)
    centres = lo + cell * (np.arange(n) + 0.5)
    # put the source on a cell centre
    centres = centres - centres[np.argmin(abs(centres))]
    index = np.arange(n * n).reshape(n, n)
    rows, cols, values = [], [], []

    def add(offset: tuple[int, int], value: float) -> None:
        i, j = np.meshgrid(np.arange(n), np.arange(n), indexing="ij")
        a, b = i + offset[0], j + offset[1]
        ok = (a >= 0) & (a < n) & (b >= 0) & (b < n)  # clean air comes in
        rows.append(index[ok])
        cols.append(index[a[ok], b[ok]])
        values.append(np.full(ok.sum(), value))

    for axis, speed in enumerate((WIND * np.cos(angle), WIND * np.sin(angle))):
        unit = (1, 0) if axis == 0 else (0, 1)
        for offset, w in STENCILS[scheme].items():
            add((offset * unit[0], offset * unit[1]), w * speed / cell)
        for offset, w in ((1, -1.0), (0, 2.0), (-1, -1.0)):
            add((offset * unit[0], offset * unit[1]), w * DIFFUSIVITY / cell**2)
    matrix = coo_matrix(
        (np.concatenate(values), (np.concatenate(rows), np.concatenate(cols))), (n * n, n * n)
    ).tocsc()
    source = np.zeros(n * n)
    origin = int(np.argmin(abs(centres)))
    source[index[origin, origin]] = 1 / cell**2
    east, north = np.meshgrid(centres, centres, indexing="ij")
    return east, north, spsolve(matrix, source).reshape(n, n)


def rate_ratio(cell: float, degrees: float, scheme: str) -> dict[str, float]:
    """The estimated over the true rate, and how negative the template goes."""
    angle = np.deg2rad(degrees)
    east, north, grid = gridded_plume(cell, angle, scheme)
    image = exact_plume(east, north, angle)
    down = east * np.cos(angle) + north * np.sin(angle)
    across = -east * np.sin(angle) + north * np.cos(angle)
    seen = (down > 200) & (down < 3000) & (abs(across) < 800)
    template = grid[seen]
    at_1km = (abs(down - 1000) < cell) & (abs(across) < 1200)
    mass = grid[at_1km].sum()
    return {
        "ratio": float(template @ image[seen] / (template @ template)),
        "lowest_over_highest": float(template.min() / template.max()),
        "width_1km": float(np.sqrt((grid[at_1km] * across[at_1km] ** 2).sum() / mass)),
    }


angles = [0.0, 5.0, 10.0, 15.0, 20.0, 25.0, 30.0, 35.0, 40.0, 45.0]
turned = {
    scheme: [rate_ratio(60.0, a, scheme) for a in angles] for scheme in STENCILS
}
refined = {
    f"{scheme}, {cell:g} m": rate_ratio(cell, 45.0, scheme)
    for scheme in ("first-order upwind", "third-order upwind")
    for cell in (120.0, 60.0, 30.0, 20.0)
}
plume = {
    "exact_width_1km": float(np.sqrt(2 * DIFFUSIVITY * 1000 / WIND)),
    "crosswind_numerical_45": WIND * 60 / 2 * np.sqrt(0.5),
    "aligned": {s: r[0] for s, r in turned.items()},
    "diagonal": {s: r[-1] for s, r in turned.items()},
    "refined_45": refined,
    "mean_over_angles": float(
        np.trapezoid([r["ratio"] for r in turned["first-order upwind"]], angles) / 45.0
    ),
}
print(json.dumps(plume, indent=1))

# %% [markdown]
# ## Write the numbers and the curves


# %%
def rounded(values: np.ndarray | list[float], digits: int = 4) -> list[float]:
    """A curve as JSON."""
    return [float(f"{float(v):.{digits}g}") for v in np.ravel(values)]


results = {
    "toy": toy,
    "swap": swap,
    "adjoint": adjoint,
    "inner": inner,
    "wave": wave,
    "plume": plume,
    "curves": {
        "work": {
            name: {key: rounded(v) for key, v in run.items()} for name, run in work.items()
        },
        "line_km": rounded(line),
        "profiles": {k: rounded(v) for k, v in profiles.items()},
        "angle": angles,
        "rate": {k: rounded([r["ratio"] for r in v]) for k, v in turned.items()},
    },
}
(OUT / "solve_runs.json").write_text(json.dumps(results) + "\n")
