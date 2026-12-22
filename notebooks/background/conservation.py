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
# # Background · conservation laws: what a law kept, or not kept, does to a long run
#
# Computes the two experiments of
# `docs/lenses/mathematical_modelling/model_stack/model_stack_conservation.md`:
#
# 1. **A learned tracer step, its budget kept in four ways.** A five-point stencil is
#    fitted to noisy pairs of a tracer advected and diffused round a ring, with its
#    budget left out, penalised, projected and built in, then run for 300 steps.
# 2. **Two Jacobians.** Decaying quasi-geostrophic turbulence with no closure and no
#    forcing, stepped with the centred Jacobian and with `gridax.arakawa_jacobian`;
#    the energy and the enstrophy should not move.
#
# Both use synthetic data. It writes `conservation_runs.json` in
# `docs/images/lens_model_stack/`: the numbers the page quotes and the curves
# `make_svgs.py` draws from them. A few seconds on a laptop:
#
#     pixi run --manifest-path ../geostack/pixi.toml -e background python notebooks/background/conservation.py

# %%
"""Run the two conservation experiments and write their numbers and curves."""

from __future__ import annotations

import json
import os
from pathlib import Path

import gridax
import jax
import jax.numpy as jnp
import numpy as np


jax.config.update("jax_enable_x64", True)

ROOT = next(p for p in Path(__file__).resolve().parents if (p / "myst.yml").exists())
OUT = Path(
    os.environ.get("BACKGROUND_OUT", ROOT / "docs/images/lens_model_stack")
)
OUT.mkdir(parents=True, exist_ok=True)

# %% [markdown]
# ## 1. A learned tracer step
#
# The truth moves half a cell per step and diffuses. For a linear stencil the total
# after a step is Σ_k w_k times the total before it, so mass is conserved exactly when
# the weights sum to one.

# %%
SEED = 0
NUM_CELLS = 128
SHIFT = 0.5  # cells per step
DIFFUSIVITY = 0.1  # cells² per step
NOISE = 0.01  # of the puffs' unit peak
NUM_PAIRS = 40
NUM_STEPS = 300
PENALTY_WEIGHT = 300.0
OFFSETS = np.arange(-2, 3)

rng = np.random.default_rng(SEED)
cells = np.arange(NUM_CELLS)
wavenumbers = 2 * np.pi * np.fft.rfftfreq(NUM_CELLS)
symbol = np.exp(-1j * wavenumbers * SHIFT - DIFFUSIVITY * wavenumbers**2)


def true_step(c: np.ndarray) -> np.ndarray:
    """One exact step of advection and diffusion on the ring."""
    return np.fft.irfft(np.fft.rfft(c) * symbol, n=NUM_CELLS)


def puff(centre: float, width: float) -> np.ndarray:
    """A puff of unit peak on the ring."""
    distance = (cells - centre + NUM_CELLS / 2) % NUM_CELLS - NUM_CELLS / 2
    return np.exp(-0.5 * (distance / width) ** 2)


def neighbours(c: np.ndarray) -> np.ndarray:
    """The five cells of the stencil around each cell, (cell, offset)."""
    return np.stack([np.roll(c, -k) for k in OFFSETS], axis=1)


before = [
    puff(rng.uniform(0, NUM_CELLS), rng.uniform(3, 8)) for _ in range(NUM_PAIRS)
]
after = [true_step(c) for c in before]
inputs = np.concatenate(
    [neighbours(c + NOISE * rng.standard_normal(NUM_CELLS)) for c in before]
)
targets = np.concatenate(
    [c + NOISE * rng.standard_normal(NUM_CELLS) for c in after]
)

# left out: least squares, nothing said about the total
weights_free = np.linalg.lstsq(inputs, targets, rcond=None)[0]

# penalty: ‖A w − b‖² + β (Σ w − 1)²
row = np.sqrt(PENALTY_WEIGHT) * np.ones((1, len(OFFSETS)))
weights_penalty = np.linalg.lstsq(
    np.vstack([inputs, row]), np.append(targets, np.sqrt(PENALTY_WEIGHT)), rcond=None
)[0]

# by construction: c′ᵢ − cᵢ = −(Fᵢ₊½ − Fᵢ₋½), Fᵢ₊½ = Σ_j a_j cᵢ₊ⱼ for j = −1 … 2
flux_columns = inputs[:, 1:] - inputs[:, :-1]
flux_weights = np.linalg.lstsq(-flux_columns, targets - inputs[:, 2], rcond=None)[0]
weights_flux = np.array([0.0, 0.0, 1.0, 0.0, 0.0])
weights_flux[1:] -= flux_weights
weights_flux[:-1] += flux_weights


def run(weights: np.ndarray, start: np.ndarray, project: str = "") -> np.ndarray:
    """Roll a stencil forward; `project` puts the total back, "evenly" or "scaled"."""
    states = [start]
    for _ in range(NUM_STEPS):
        c = neighbours(states[-1]) @ weights
        # Π(c) = c − Σ Aᵀ (A Σ Aᵀ)⁻¹ (A c − b), A a row of ones and b the total
        if project == "evenly":
            # Σ = I: every cell pays the same
            c = c - (c.sum() - start.sum()) / NUM_CELLS
        elif project == "scaled":
            # Σ = diag(c): each cell pays in proportion to what it holds
            c = c * start.sum() / c.sum()
        states.append(c)
    return np.stack(states)


start = puff(20.0, 4.0)
truth = [start]
for _ in range(NUM_STEPS):
    truth.append(true_step(truth[-1]))
truth = np.stack(truth)

runs = {
    "left_out": run(weights_free, start),
    "penalty": run(weights_penalty, start),
    "projection": run(weights_free, start, project="evenly"),
    "projection_scaled": run(weights_free, start, project="scaled"),
    "construction": run(weights_flux, start),
}
weights_used = {
    "left_out": weights_free,
    "penalty": weights_penalty,
    "projection": weights_free,
    "projection_scaled": weights_free,
    "construction": weights_flux,
}
far = truth[-1] < 1e-3 * truth[-1].max()
tracer = {}
for name, states in runs.items():
    total = states.sum(axis=1) / start.sum()
    tracer[name] = {
        "sum_of_weights": float(weights_used[name].sum()),
        "one_step_rmse": float(np.sqrt(np.mean((states[1] - truth[1]) ** 2))),
        "last_step_rmse": float(np.sqrt(np.mean((states[-1] - truth[-1]) ** 2))),
        "total_after_50": float(total[50]),
        "total_at_end": float(total[-1]),
        "mean_far_from_puff": float(states[-1][far].mean()),
        "peak_at_end": float(states[-1].max()),
        "lowest_at_end": float(states[-1].min()),
    }
print(json.dumps(tracer, indent=1))

# %% [markdown]
# ## 2. Two Jacobians
#
# ∂ₜq = −J(ψ, q), q = ∇²ψ − ψ/L_d², doubly periodic, no closure and no forcing. The
# inversion uses the five-point Laplacian's own eigenvalues, so the discrete energy
# belongs to the discrete equation, and RK4 with a short step keeps time error small.
# Velocity has unit rms and the eddies wavenumber 5, so an eddy is crossed in 2π/5.

# %%
NUM_GRID = 64
BOX = 2 * np.pi
DEFORMATION_RADIUS = BOX / 8
STEP = 0.005
NUM_QG_STEPS = 6000
EVERY = 20

grid = gridax.CartesianCGrid2D.from_interior(NUM_GRID, NUM_GRID, BOX, BOX)
spacing = BOX / NUM_GRID
k_x = 2 * np.pi * np.fft.fftfreq(NUM_GRID)
eigen = (2 * np.cos(k_x)[:, None] + 2 * np.cos(k_x)[None, :] - 4) / spacing**2
inverse = jnp.asarray(1.0 / (eigen - 1.0 / DEFORMATION_RADIUS**2))


def invert(q: jax.Array) -> jax.Array:
    """ψ from q = ∇²ψ − ψ/L_d² on the doubly periodic grid."""
    return jnp.fft.ifft2(jnp.fft.fft2(q) * inverse).real


def arakawa(psi: jax.Array, q: jax.Array) -> jax.Array:
    """gridax's Arakawa Jacobian, with periodic ghost rings."""
    wrapped = [jnp.pad(a, 1, mode="wrap") for a in (psi, q)]
    return gridax.arakawa_jacobian(*wrapped, grid)[1:-1, 1:-1]


def centred(psi: jax.Array, q: jax.Array) -> jax.Array:
    """∂ₓψ ∂_y q − ∂_y ψ ∂ₓq with centred differences."""

    def d(a: jax.Array, axis: int) -> jax.Array:
        return (jnp.roll(a, -1, axis) - jnp.roll(a, 1, axis)) / (2 * spacing)

    return d(psi, 1) * d(q, 0) - d(psi, 0) * d(q, 1)


def invariants(q: jax.Array) -> jax.Array:
    """Energy −½∫ψq dA and enstrophy ½∫q² dA."""
    return 0.5 * spacing**2 * jnp.array([-jnp.sum(invert(q) * q), jnp.sum(q**2)])


def integrate(jacobian, q0: jax.Array) -> tuple[np.ndarray, np.ndarray]:
    """RK4 run; the invariants every `EVERY` steps, and the last field."""

    def tendency(q: jax.Array) -> jax.Array:
        return -jacobian(invert(q), q)

    def rk4(q: jax.Array, _: None) -> tuple[jax.Array, None]:
        k1 = tendency(q)
        k2 = tendency(q + 0.5 * STEP * k1)
        k3 = tendency(q + 0.5 * STEP * k2)
        k4 = tendency(q + STEP * k3)
        return q + STEP / 6 * (k1 + 2 * k2 + 2 * k3 + k4), None

    def chunk(q: jax.Array, _: None) -> tuple[jax.Array, jax.Array]:
        q, _ = jax.lax.scan(rk4, q, None, length=EVERY)
        return q, invariants(q)

    q_end, history = jax.lax.scan(chunk, q0, None, length=NUM_QG_STEPS // EVERY)
    return np.vstack([invariants(q0), history]), np.asarray(q_end)


# eddies in a ring of wavenumbers, scaled to a unit rms velocity
rng = np.random.default_rng(SEED)
index = np.fft.fftfreq(NUM_GRID, 1 / NUM_GRID)
radius = np.hypot(index[:, None], index[None, :])
noise = np.fft.fft2(rng.standard_normal((NUM_GRID, NUM_GRID)))
psi0 = np.fft.ifft2(noise * np.exp(-((radius - 5.0) ** 2) / 2)).real
shear = [(np.roll(psi0, -1, a) - np.roll(psi0, 1, a)) / (2 * spacing) for a in (0, 1)]
psi0 = psi0 / np.sqrt(np.mean(shear[0] ** 2 + shear[1] ** 2))
q0 = jnp.asarray(np.fft.ifft2(np.fft.fft2(psi0) / np.asarray(inverse)).real)

histories = {
    name: integrate(jacobian, q0)[0]
    for name, jacobian in (("centred", centred), ("arakawa", arakawa))
}
times = np.arange(NUM_QG_STEPS // EVERY + 1) * EVERY * STEP
qg = {}
for name, history in histories.items():
    relative = history / history[0]
    broken = np.flatnonzero(~np.isfinite(relative).all(axis=1) | (relative[:, 1] > 2))
    qg[name] = {
        "energy_at_end": float(relative[-1, 0]),
        "enstrophy_at_end": float(relative[-1, 1]),
        "enstrophy_doubled_at": float(times[broken[0]]) if len(broken) else None,
        "largest_energy_drift": float(np.nanmax(np.abs(relative[:, 0] - 1))),
        "largest_enstrophy_drift": float(np.nanmax(np.abs(relative[:, 1] - 1))),
    }
print(json.dumps(qg, indent=1))

# %% [markdown]
# ## Write the numbers and the curves


# %%
def rounded(values: np.ndarray, digits: int = 5) -> list[float | None]:
    """A curve as JSON, with None where the run has blown up."""
    return [round(float(v), digits) if np.isfinite(v) else None for v in values]


results = {
    "tracer": tracer | {"truth_peak_at_end": float(truth[-1].max())},
    "jacobians": qg,
    "curves": {
        "tracer_total": {
            name: rounded(states.sum(axis=1)[::10] / start.sum())
            for name, states in runs.items()
        },
        "tracer_last": {name: rounded(states[-1]) for name, states in runs.items()}
        | {"truth": rounded(truth[-1])},
        "jacobian_time": rounded(times),
        "jacobian_energy": {
            name: rounded(h[:, 0] / h[0, 0]) for name, h in histories.items()
        },
        "jacobian_enstrophy": {
            name: rounded(h[:, 1] / h[0, 1]) for name, h in histories.items()
        },
    },
}
(OUT / "conservation_runs.json").write_text(json.dumps(results) + "\n")
