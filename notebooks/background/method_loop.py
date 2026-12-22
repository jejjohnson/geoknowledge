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
# # The method loop · which tests catch which mistakes
#
# Computes the convergence figure and table on `docs/method_loop/method_loop.md`: dye carried
# by a current in one dimension, in four versions of the code (right, two with a planted bug,
# and one that uses another formula), on grids of 32 to 256 cells.
#
# Needs: NumPy. Run it by hand from the repository's root, in this repository's own environment:
#
#     pixi run python notebooks/background/method_loop.py
#
# It writes `docs/images/method_loop/results.json`, which `make_svgs.py` beside it draws.
# No randomness; under a second.

# %%
"""Four versions of the transport of dye, tested for conservation and for convergence."""

from __future__ import annotations

import json
import pathlib

import numpy as np


OUT = pathlib.Path(__file__).parents[2] / "docs/images/method_loop"
CELLS = (32, 64, 128, 256)
TAU = 2 * np.pi

# %% [markdown]
# ## The problem
#
# The dye c(x) = 1 + sin(2πx)/2 and the current u(x) = 1 + sin(2πx)/2 are smooth on a ring of
# length 1. The equation ∂c/∂t = −∂(u c)/∂x gives the true rate of change at every point.

# %%
def dye(x):
    return 1 + 0.5 * np.sin(TAU * x)


def current(x):
    return 1 + 0.5 * np.sin(TAU * x)


def slope(x):
    """The derivative of the dye, and of the current: they are the same curve here."""
    return 0.5 * TAU * np.cos(TAU * x)


def true_rate(x):
    return -(current(x) * slope(x) + slope(x) * dye(x))


# %% [markdown]
# ## The four versions
#
# The flux form puts F = u c on the right face of each cell and takes the difference of the two
# faces, so what leaves a cell enters the next one. The advective form writes −u ∂c/∂x − c ∂u/∂x
# in every cell, with the first difference looking upstream, and has no faces.

# %%
def rate(version, n):
    """The rate of change that a version of the code gives in each of n cells, shape (n,)."""
    h = 1 / n
    centre, face = (np.arange(n) + 0.5) * h, (np.arange(n) + 1) * h   # the right face of each cell
    c, u = dye(centre), current(face)
    if version == "advective form":
        upstream = (c - np.roll(c, 1)) / h
        return -current(centre) * upstream - c * (u - np.roll(u, 1)) / h
    if version == "current one face off":
        u = np.roll(u, -1)
    flux = u * (c + np.roll(c, -1)) / 2
    if version == "flux 10 % too small":
        flux = 0.9 * flux
    return -(flux - np.roll(flux, 1)) / h


# %%
results = {}
for version in ("right", "current one face off", "flux 10 % too small", "advective form"):
    errors, leaks = [], []
    for n in CELLS:
        x, r = (np.arange(n) + 0.5) / n, rate(version, n)
        truth = true_rate(x)
        errors.append(round(float(100 * np.abs(r - truth).max() / np.abs(truth).max()), 3))
        # the total is 1 at the start, so this is the share of it that leaks per unit of time
        leaks.append(round(float(100 * abs(r.sum()) / n), 3))
    results[version] = dict(error_percent=errors, leak_percent=leaks)
    print(f"{version:22s} error {errors} %, leak {leaks} %")

OUT.mkdir(parents=True, exist_ok=True)
(OUT / "results.json").write_text(json.dumps(dict(cells=CELLS, versions=results), indent=1) + "\n")
