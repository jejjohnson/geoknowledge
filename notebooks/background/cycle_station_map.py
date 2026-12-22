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
# # Background · the modeling cycle on a real network: daytime highs over Spain
#
# Computes the numbers of `docs/background/cycle_station_map.md`. The mean daytime high of
# 2010 to 2019 at 149 Spanish stations (GHCN-Daily) is mapped by optimal interpolation of
# what a trend in height leaves. Each 200 km square is estimated from the stations outside
# it, and the misfit there decides the next lap:
#
# 1. the trend is a constant,
# 2. the trend is a line in height,
# 3. the trend is a curve in height,
# 4. the same curve, with the error of its coefficients carried into the error bar.
#
# The data are real. The record, the squares, the covariance and its fit are geobench's
# (`spain_mean_high_map_v1`), and laps 1 and 2 are checked against the scores committed
# there. It writes `results.json` in `docs/images/background_cycle_station_map/`: the
# numbers the page quotes and the points `make_svgs.py` draws. It needs a checkout of
# geobench with the record fetched, and takes about a minute:
#
#     cd ../geobench && pixi run python scripts/fetch_record.py spanish_network
#     pixi run python ../geoknowledge/notebooks/background/cycle_station_map.py

# %%
"""Run the four laps on the station record, and write their numbers."""

from __future__ import annotations

import json
import os
import time
from pathlib import Path

import numpy as np
import yaml
from geobench.kb.backends.numpy import scattered
from geobench.kb.backends.numpy.mapping import (
    matern32_covariance,
    optimal_interpolation,
)
from geobench.kb.runners.station_maps import square_blocks
from geobench.worlds.observers.station import read_network


ROOT = next(p for p in Path(__file__).resolve().parents if (p / "myst.yml").exists())
OUT = Path(
    os.environ.get("BACKGROUND_OUT", ROOT / "docs/images/background_cycle_station_map")
)
OUT.mkdir(parents=True, exist_ok=True)
GEOBENCH = Path(os.environ.get("GEOBENCH", ROOT.parent / "geobench"))

# %% [markdown]
# ## The record and the squares

# %%
SCENARIO = yaml.safe_load(
    (GEOBENCH / "configs/scenarios/spain_mean_high_map_v1.yaml").read_text()
)
FOLDER = GEOBENCH / "data/raw" / SCENARIO["record"]
network = read_network(
    FOLDER / "stations.csv", FOLDER / "ghcnd-stations.txt", **SCENARIO["network"]
)
places, highs = network.positions, network.highest  # (station, 2) km, (station,) °C
height = network.heights / 1000.0  # (station,) km
east, north = places.T / 1000.0  # (station,) thousand km
COUNT = len(highs)
GRIDS = [
    square_blocks(places + np.array(shift, dtype=float), SCENARIO["block_km"])
    for shift in SCENARIO["grid_shifts_km"]
]
HIGH = height > 2.0  # the stations of the high Pyrenees
Z90 = 1.6449  # half-width of the central 90 % of a normal, in standard deviations


# %% [markdown]
# ## One estimate: a trend in height, and a Matérn field for what it leaves
#
# y = Φβ + η + ε, with η ~ N(0, s²ρ_ℓ) and ε ~ N(0, σ_ε² I). The covariance is read from
# the semivariance of what the trend leaves. `carry_trend` weights the stations by that
# covariance when it fits β, and adds β's own error to the variance (universal kriging).
# In the stack that is `functax.interp.Kriging` with a `drift`; it is written out here
# because geobench's default environment has no functax.
#
# The covariance fit, the hold-out loop, the mean per square and the rival mirror private
# functions of geobench's `station_maps.py`; the committed scores check all four below.


# %%
def fit_covariance(where: np.ndarray, left: np.ndarray) -> scattered.MaternCovariance:
    """The covariance of what the trend left, searched where the scenario says."""
    settings = SCENARIO["variogram"]
    farthest, search = settings["largest_distance_km"], settings["search"]
    units = {
        "variance": np.var(left),
        "length_scale": farthest,
        "noise_variance": np.var(left),
    }
    limits = {
        name: tuple(float(unit * times) for times in search[name])
        for name, unit in units.items()
    }
    lags = scattered.empirical_variogram(where, left, farthest, settings["lags"])
    return scattered.fit_variogram(*lags, **limits)


def estimate(
    trend: np.ndarray,
    known: np.ndarray,
    wanted: np.ndarray,
    carry_trend: bool,
    readings: np.ndarray = highs,
) -> tuple[np.ndarray, np.ndarray]:
    """Mean and variance of a new reading at the wanted stations."""
    phi, phi_new = trend[known], trend[wanted]
    values, where = readings[known], places[known]
    beta = np.linalg.lstsq(phi, values, rcond=None)[0]
    covariance = fit_covariance(where, values - phi @ beta)
    if not carry_trend:
        field, variance = optimal_interpolation(
            values - phi @ beta,
            where,
            places[wanted],
            covariance.length_scale,
            covariance.variance,
            covariance.noise_variance,
        )
        return phi_new @ beta + field, variance + covariance.noise_variance

    # the weights need the covariance and the covariance needs the trend: three rounds
    for round_ in range(3):
        if round_:
            covariance = fit_covariance(where, values - phi @ beta)
        scale, variance = covariance.length_scale, covariance.variance
        noisy = matern32_covariance(where, where, scale, variance)
        noisy += covariance.noise_variance * np.eye(len(values))
        solved = np.linalg.solve(noisy, phi)
        beta_covariance = np.linalg.inv(phi.T @ solved)
        beta = beta_covariance @ (solved.T @ values)
    cross = matern32_covariance(where, places[wanted], scale, variance)
    weights = np.linalg.solve(noisy, cross)
    mean = phi_new @ beta + weights.T @ (values - phi @ beta)
    gap = phi_new - weights.T @ phi
    spread = variance - np.sum(cross * weights, axis=0) + covariance.noise_variance
    return mean, spread + np.sum((gap @ beta_covariance) * gap, axis=1)


# %% [markdown]
# ## Hold out each square, and look at the misfit


# %%
def per_square(
    scores: np.ndarray, keep: np.ndarray | None = None, grids: list = GRIDS
) -> np.ndarray:
    """One mean per held-out square, the four grids in turn, as geobench scores."""
    keep = np.ones(COUNT, dtype=bool) if keep is None else keep
    return np.array(
        [
            np.mean(row[keep & (grid == square)])
            for row, grid in zip(scores, grids, strict=True)
            for square in np.unique(grid[keep])
        ]
    )


def held_out(
    trend: np.ndarray,
    carry_trend: bool,
    readings: np.ndarray = highs,
    grids: list = GRIDS,
) -> tuple[np.ndarray, np.ndarray]:
    """Misfit (reading minus map) and claimed deviation, a row per grid."""
    mean, variance = np.empty((2, len(grids), COUNT))
    for row, grid in enumerate(grids):
        for square in np.unique(grid):
            held = grid == square
            mean[row, held], variance[row, held] = estimate(
                trend, ~held, held, carry_trend, readings
            )
    return readings - mean, np.sqrt(variance)


def by_distance(trend: np.ndarray) -> np.ndarray:
    """The rival's misfit: inverse-distance weights (power 2) after the same trend."""
    misfit = np.empty((len(GRIDS), COUNT))
    for row, grid in enumerate(GRIDS):
        for square in np.unique(grid):
            held = grid == square
            beta = np.linalg.lstsq(trend[~held], highs[~held], rcond=None)[0]
            left = highs - trend @ beta
            misfit[row, held] = left[held] - scattered.inverse_distance_weighting(
                left[~held], places[~held], places[held], 2.0
            )
    return misfit


BANDS = [(0.0, 0.2), (0.2, 0.5), (0.5, 1.0), (1.0, 2.0), (2.0, 3.0)]


def summary(misfit: np.ndarray, deviation: np.ndarray) -> dict:
    """The numbers of one lap."""
    inside = (np.abs(misfit) <= Z90 * deviation).astype(float)
    mean = misfit.mean(axis=0)  # over the four grids
    return {
        "mse": float(np.mean(per_square(misfit**2))),
        "rmse": float(np.sqrt(np.mean(per_square(misfit**2)))),
        "claimed": float(np.sqrt(np.mean(per_square(deviation**2)))),
        "correlation_with_height": float(np.corrcoef(height, mean)[0, 1]),
        "correlation_with_north": float(np.corrcoef(north, mean)[0, 1]),
        "correlation_with_east": float(np.corrcoef(east, mean)[0, 1]),
        "inside_90": float(np.mean(per_square(inside))),
        "high_inside_90": float(np.mean(inside[:, HIGH])),
        "high_claimed": float(np.sqrt(np.mean(deviation[:, HIGH] ** 2))),
        "bands": [
            {
                "from_km": low,
                "to_km": top,
                "stations": int(np.sum(band)),
                "mean_misfit": float(mean[band].mean()),
                "rmse": float(np.sqrt(np.mean(misfit[:, band] ** 2))),
            }
            for low, top in BANDS
            for band in [(height >= low) & (height < top)]
        ],
    }


ONE = np.ones(COUNT)
TRENDS = {
    "constant": np.column_stack([ONE]),
    "line": np.column_stack([ONE, height]),
    "curve": np.column_stack([ONE, height, height**2]),
}
LAPS = {
    "constant": ("constant", False),
    "line": ("line", False),
    "curve": ("curve", False),
    "curve_carried": ("curve", True),
}
runs = {name: held_out(TRENDS[trend], carry) for name, (trend, carry) in LAPS.items()}
laps = {name: summary(*run) for name, run in runs.items()}

# laps 1 and 2 are two variants of the committed scenario
committed = json.loads(
    (GEOBENCH / "results/metrics/kb/spain_mean_high_map_v1.json").read_text()
)
for name, variant in {"constant": "height_left_in", "line": "baseline"}.items():
    np.testing.assert_allclose(
        laps[name]["mse"], committed[f"{variant}.error"], rtol=1e-4
    )

# %% [markdown]
# ## What else was tried, and how sure the third lap is

# %%
tried = {
    "line_and_north": np.column_stack([TRENDS["line"], north]),
    "line_north_and_east": np.column_stack([TRENDS["line"], north, east]),
    "curve_and_north": np.column_stack([TRENDS["curve"], north]),
}
others = {name: summary(*held_out(trend, False))["rmse"] for name, trend in tried.items()}
others["line_carried"] = summary(*held_out(TRENDS["line"], True))["rmse"]
rivals = {
    name: float(np.sqrt(np.mean(per_square(by_distance(trend) ** 2))))
    for name, trend in TRENDS.items()
}
np.testing.assert_allclose(
    rivals["line"] ** 2, committed["baseline.baseline_error"], rtol=1e-6
)
line_scores = per_square(runs["line"][0] ** 2)
curve_scores = per_square(runs["curve"][0] ** 2)
low_line = per_square(runs["line"][0] ** 2, ~HIGH)
low_curve = per_square(runs["curve"][0] ** 2, ~HIGH)
curve_against_line = {
    "squares": len(line_scores),
    "won": int(np.sum(curve_scores < line_scores)),
    "rmse_by_grid": {
        name: [
            float(np.sqrt(np.mean(per_square(misfit**2)[start:stop])))
            for start, stop in zip(edges[:-1], edges[1:], strict=True)
        ]
        for edges in [np.cumsum([0] + [len(np.unique(grid)) for grid in GRIDS])]
        for name, misfit in [("line", runs["line"][0]), ("curve", runs["curve"][0])]
    },
    "below_2_km_rmse": [float(np.sqrt(np.mean(s))) for s in (low_line, low_curve)],
    "squares_that_hold_the_high_stations": [
        int(len(np.unique(grid[HIGH]))) for grid in GRIDS
    ],
}

# %% [markdown]
# ## The trend and the covariance from every station, and what one map costs

# %%
everyone = ONE.astype(bool)
beta_line = np.linalg.lstsq(TRENDS["line"], highs, rcond=None)[0]
beta_curve = np.linalg.lstsq(TRENDS["curve"], highs, rcond=None)[0]
covariance = fit_covariance(places, highs - TRENDS["curve"] @ beta_curve)

# step 2 on a known answer: readings drawn from lap 4's own model at the same stations,
# mapped with everything fitted again, as on the real ones
rng = np.random.default_rng(0)
DRAWS = 20
truth = matern32_covariance(
    places, places, covariance.length_scale, covariance.variance
) + covariance.noise_variance * np.eye(COUNT)
root = np.linalg.cholesky(truth)
known_answer = {"mse": [], "inside_90": [], "high_inside_90": []}
for _ in range(DRAWS):
    drawn = TRENDS["curve"] @ beta_curve + root @ rng.standard_normal(COUNT)
    misfit, deviation = held_out(TRENDS["curve"], True, drawn, GRIDS[:1])
    inside = (np.abs(misfit) <= Z90 * deviation).astype(float)
    known_answer["mse"].append(np.mean(per_square(misfit**2, grids=GRIDS[:1])))
    known_answer["inside_90"].append(np.mean(per_square(inside, grids=GRIDS[:1])))
    known_answer["high_inside_90"].append(np.mean(inside[:, HIGH]))

# a 5 km grid of Spain (about 506 000 km²) has some 20 000 cells: the cost does not depend
# on their heights, so the stations are repeated to that many
CELLS = 20_000
repeated = np.resize(np.arange(COUNT), CELLS)
seconds = []
for _ in range(5):
    start = time.perf_counter()
    estimate(TRENDS["curve"], everyone, repeated, True)
    seconds.append(time.perf_counter() - start)

results = {
    "stations": COUNT,
    "high_stations": int(np.sum(HIGH)),
    "highs_degC": [float(highs.min()), float(highs.max()), float(highs.std())],
    "heights_m": [float(network.heights.min()), float(network.heights.max())],
    "correlation_high_height": float(np.corrcoef(height, highs)[0, 1]),
    "laps": laps,
    "others_rmse": others,
    "inverse_distance_rmse": rivals,
    "curve_against_line": curve_against_line,
    "line": beta_line.tolist(),
    "curve": beta_curve.tolist(),
    "covariance": {
        "deviation": covariance.variance**0.5,
        "length_scale_km": covariance.length_scale,
        "noise_deviation": covariance.noise_variance**0.5,
    },
    "known_answer": {
        "draws": DRAWS,
        "rmse": float(np.sqrt(np.mean(known_answer["mse"]))),
        "inside_90": float(np.mean(known_answer["inside_90"])),
        "high_inside_90": float(np.mean(known_answer["high_inside_90"])),
    },
    "seconds_per_map": float(np.median(seconds)),
    "cells": CELLS,
    "points": {
        "east_km": places[:, 0].round(1).tolist(),
        "north_km": places[:, 1].round(1).tolist(),
        "height_m": network.heights.tolist(),
        "high_degC": highs.round(2).tolist(),
        "misfit": {
            name: run[0].mean(axis=0).round(3).tolist() for name, run in runs.items()
        },
    },
}
(OUT / "results.json").write_text(json.dumps(results, indent=1) + "\n")
print(json.dumps({k: v for k, v in results.items() if k != "points"}, indent=1))
