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
# # Scientific ML · chapter 3 · a map of sea level by optimal interpolation
#
# Computes the numbers and the live figures of
# `docs/courses/course_scientific_ml_ch3.md`.
#
# The ocean is real: 31 daily maps of sea-level anomaly over the Gulf Stream from NOAA
# CoastWatch, downloaded once into `data/external/`. The satellites are not: we fly two
# circular orbits with the inclination and repeat of Jason-3 and Sentinel-3A over those
# maps, read them every 25 km or so, and add 3 cm of noise. So the ocean between the
# tracks is known, and the map can be held against it.
#
# It writes `runs.json` (the numbers the page quotes), `figures.mjs` and `figures.css`
# (its live figures) into `docs/images/course_scientific_ml_ch3/`. It needs numpy, scipy
# and einx, and takes about a minute, from the root of this repository:
#
#     PYTHONPATH=docs/templates/method-pages:docs/templates/myst-tutorial \
#         python notebooks/courses/scientific_ml_ch03_optimal_interpolation.py

# %%
import json
import tempfile
import time
import urllib.request
from pathlib import Path

import einx
import numpy as np
from figures import DIVERGE, SPREAD, put, scale
from new_page import assemble
from pack_figures import pack
from scipy.interpolate import RegularGridInterpolator
from scipy.io import netcdf_file
from scipy.linalg import cho_factor, cho_solve
from scipy.optimize import minimize


OUT = Path("docs/images/course_scientific_ml_ch3")
RAW = Path("data/external/gulf_stream_sla_2019-03-02.nc")
URL = (
    "https://coastwatch.pfeg.noaa.gov/erddap/griddap/nesdisSSH1day.nc?sla"
    "%5B(2019-02-15T00:00:00Z):1:(2019-03-17T00:00:00Z)%5D"
    "%5B(31.625):1:(44.375)%5D%5B(-66.875):1:(-53.125)%5D"
)
WEST, EAST, SOUTH, NORTH = -65.0, -55.0, 33.0, 43.0
KM_PER_DEGREE = 111.2
NOISE = 0.03

# %% [markdown]
# ## The ocean, and two satellites over it

# %%
if not RAW.exists():
    urllib.request.urlretrieve(URL, RAW)
with netcdf_file(RAW, mmap=False) as file:
    ocean = file.variables["sla"][:].astype(float)
    lat = file.variables["latitude"][:].astype(float)
    lon = file.variables["longitude"][:].astype(float)
days = np.arange(ocean.shape[0]) - 15.0
in_lat = (lat > SOUTH) & (lat < NORTH)
in_lon = (lon > WEST) & (lon < EAST)
truth = ocean[15][in_lat][:, in_lon]
assert np.isfinite(ocean[:, in_lat][:, :, in_lon]).all()


def ground_track(
    orbits: int, repeat_days: int, inclination: float, period: float
) -> np.ndarray:
    """Day, latitude and longitude of the readings a satellite makes over the box."""
    # One reading every 4 s, about 25 km along the track.
    seconds = np.arange(-10 * 86400, 10 * 86400, 4.0)
    angle = 2 * np.pi * seconds / period
    tilt = np.radians(inclination)
    # φ = arcsin(sin i sin u)
    track_lat = np.degrees(np.arcsin(np.sin(tilt) * np.sin(angle)))
    # λ = atan2(cos i sin u, cos u) - 360° (repeat / orbits) (t / period)
    turned = np.degrees(np.arctan2(np.cos(tilt) * np.sin(angle), np.cos(angle)))
    turned = turned - 360 * repeat_days / orbits * seconds / period
    track_lon = (turned + 180) % 360 - 180
    inside = (track_lon > WEST) & (track_lon < EAST)
    inside &= (track_lat > SOUTH) & (track_lat < NORTH)
    return np.stack([seconds / 86400, track_lat, track_lon], axis=1)[inside]


tracks = [
    ground_track(127, 10, 66.04, 6745.72),
    ground_track(385, 27, 98.65, 6059.0),
]
places = np.concatenate(tracks)
satellite = np.repeat([0, 1], [len(track) for track in tracks])
sample = RegularGridInterpolator((days, lat, lon), np.nan_to_num(ocean))
rng = np.random.default_rng(0)
readings = sample(places) + NOISE * rng.normal(size=len(places))

grid_lat, grid_lon = np.meshgrid(lat[in_lat], lon[in_lon], indexing="ij")
grid = np.stack([0 * grid_lat.ravel(), grid_lat.ravel(), grid_lon.ravel()], axis=1)


def to_km(points: np.ndarray) -> np.ndarray:
    """Days, and kilometres north and east of the middle of the box."""
    east = KM_PER_DEGREE * np.cos(np.radians(38)) * (points[:, 2] + 60)
    return np.stack([points[:, 0], KM_PER_DEGREE * (points[:, 1] - 38), east], axis=1)


obs_at, grid_at = to_km(places), to_km(grid)


# %% [markdown]
# ## The method


# %%
def matern32(scaled: np.ndarray) -> np.ndarray:
    """Correlation (1 + √3 r) exp(-√3 r) at the scaled distance r."""
    return (1 + np.sqrt(3) * scaled) * np.exp(-np.sqrt(3) * scaled)


def matern52(scaled: np.ndarray) -> np.ndarray:
    """Correlation (1 + √5 r + 5 r² / 3) exp(-√5 r), a smoother curve."""
    rise = 1 + np.sqrt(5) * scaled + 5 * scaled**2 / 3
    return rise * np.exp(-np.sqrt(5) * scaled)


def covariance(
    a: np.ndarray, b: np.ndarray, settings: np.ndarray, in_space=matern32
) -> np.ndarray:
    """Covariance of sea level between two sets of places and days [m²]."""
    swing, length, memory, _ = settings
    apart = np.hypot(a[:, None, 1] - b[None, :, 1], a[:, None, 2] - b[None, :, 2])
    lag = np.abs(a[:, None, 0] - b[None, :, 0])
    return swing**2 * in_space(apart / length) * matern32(lag / memory)


def interpolate(
    obs_at: np.ndarray, readings: np.ndarray, grid_at: np.ndarray, settings: np.ndarray
) -> tuple[np.ndarray, np.ndarray]:
    """The map and its standard deviation [m]."""
    # μ_x
    mean = readings.mean()
    # Σ_y = K_SS + σ_ε² I
    noise_cov = settings[3] ** 2 * np.eye(len(readings))
    data_cov = covariance(obs_at, obs_at, settings) + noise_cov
    # K_S*
    cross_cov = covariance(obs_at, grid_at, settings)
    # Σ_y = L Lᵀ
    factor = cho_factor(data_cov, lower=True)
    # a = Σ_y⁻¹ (y - μ_x)
    weights = cho_solve(factor, readings - mean)
    # x̂ = μ_x + K_*S a
    estimate = mean + einx.dot("obs cell, obs -> cell", cross_cov, weights)
    # G = K_*S Σ_y⁻¹
    gain = cho_solve(factor, cross_cov)
    # σ̂² = σ_k² - diag(G K_S*)
    removed = einx.dot("obs cell, obs cell -> cell", cross_cov, gain)
    return estimate, np.sqrt(settings[0] ** 2 - removed)


def misfit(log_settings: np.ndarray, in_space=matern32) -> float:
    """Minus the log evidence of the readings, -log p(y; θ)."""
    settings = np.exp(log_settings)
    noise_cov = settings[3] ** 2 * np.eye(len(readings))
    data_cov = covariance(obs_at, obs_at, settings, in_space) + noise_cov
    chol, lower = cho_factor(data_cov, lower=True)
    away = readings - readings.mean()
    fit = away @ cho_solve((chol, lower), away) / 2
    size = len(readings) / 2 * np.log(2 * np.pi)
    return fit + np.log(np.diag(chol)).sum() + size


# %% [markdown]
# ## The settings, and how well the readings pin them down

# %%
start = np.log([0.25, 100.0, 10.0, 0.03])
found = minimize(misfit, start, method="L-BFGS-B")
settings = np.exp(found.x)
# Curvature of the misfit at the optimum, by central differences in log θ.
nudge = 0.02 * np.eye(4)
curve = np.zeros((4, 4))
for i in range(4):
    for j in range(i, 4):
        corners = [
            misfit(found.x + a * nudge[i] + b * nudge[j]) * a * b
            for a in (1, -1)
            for b in (1, -1)
        ]
        curve[i, j] = curve[j, i] = sum(corners) / (4 * 0.02**2)
# The same fit with a smoother curve in space.
smoother = minimize(misfit, start, args=(matern52,), method="L-BFGS-B")
spread = 1.96 * np.sqrt(np.diag(np.linalg.inv(curve)))
ranges = np.exp(found.x + spread * np.array([[-1], [1]]))


# %% [markdown]
# ## The map, and what each choice does to it

# %%
estimate, deviation = interpolate(obs_at, readings, grid_at, settings)
error = estimate - truth.ravel()


def rms(values: np.ndarray) -> float:
    """Root of the mean square."""
    return float(np.sqrt(np.mean(values**2)))


def changed(**new: float) -> dict[str, float]:
    """The error and mean spread of the map with some settings replaced."""
    names = ["swing", "length", "memory", "noise"]
    other = np.array([new.get(n, s) for n, s in zip(names, settings, strict=True)])
    again, unsure = interpolate(obs_at, readings, grid_at, other)
    off = again - truth.ravel()
    inside = float(np.mean(np.abs(off) < 2 * unsure))
    return {"map": again, "rms": rms(off), "sd": rms(unsure), "in_2sd": inside}


lengths = {name: changed(length=km) for name, km in [("40", 40.0), ("400", 400.0)]}
memories = {name: changed(memory=day) for name, day in [("1", 1.0), ("60", 60.0)]}


def with_only(keep: np.ndarray) -> dict[str, float]:
    """The map from some of the readings, with the settings kept."""
    again, unsure = interpolate(obs_at[keep], readings[keep], grid_at, settings)
    return {
        "readings": int(keep.sum()),
        "rms": rms(again - truth.ravel()),
        "left": float(np.mean(unsure**2) / settings[0] ** 2),
    }


age = np.abs(places[:, 0])
subsets = {f"within {d} days": with_only(age <= d) for d in (0.5, 1, 2, 3, 5, 10)}
subsets["Jason-3 only"] = with_only(satellite == 0)
subsets["Sentinel-3A only"] = with_only(satellite == 1)

# %% [markdown]
# ## Two ways to do the solve, and the budget


# %%
def nearby(count: int) -> np.ndarray:
    """The map when each cell uses only the readings most correlated with it."""
    cross_cov = covariance(obs_at, grid_at, settings)
    best = np.argsort(-cross_cov, axis=0)[:count]
    cells = []
    for cell, rows in enumerate(best.T):
        cell_at = grid_at[cell : cell + 1]
        local_cov = covariance(obs_at[rows], obs_at[rows], settings)
        local_cov += settings[3] ** 2 * np.eye(count)
        weights = np.linalg.solve(local_cov, readings[rows] - readings.mean())
        pull = covariance(obs_at[rows], cell_at, settings)[:, 0]
        cells.append(readings.mean() + pull @ weights)
    return np.array(cells)


local = {}
for count in (20, 50, 100):
    began = time.perf_counter()
    close = nearby(count)
    local[count] = {
        "seconds": time.perf_counter() - began,
        "rms_from_full": rms(close - estimate),
        "rms": rms(close - truth.ravel()),
    }

timings = {}
for size in (1000, 2000, 4000, 8000, 12000):
    at = np.stack([rng.uniform(-10, 10, size), *rng.uniform(-550, 550, (2, size))], 1)
    data_cov = covariance(at, at, settings) + settings[3] ** 2 * np.eye(size)
    began = time.perf_counter()
    factor = cho_factor(data_cov, lower=True, overwrite_a=True, check_finite=False)
    cho_solve(factor, np.ones(size), check_finite=False)
    timings[size] = time.perf_counter() - began
began = time.perf_counter()
interpolate(obs_at, readings, grid_at, settings)
whole = time.perf_counter() - began

nearest = np.hypot(
    obs_at[:, None, 1] - grid_at[None, :, 1], obs_at[:, None, 2] - grid_at[None, :, 2]
)
recent = nearest[age <= 1].min(axis=0)
summary = {
    "readings": len(readings),
    "by_satellite": [len(track) for track in tracks],
    "noise_put_in": NOISE,
    "mean": readings.mean(),
    "readings_sd": readings.std(),
    "readings_range": [readings.min(), readings.max()],
    "truth_sd": truth.std(),
    "grid": list(truth.shape),
    "within_1_day": int((age <= 1).sum()),
    "km_to_reading_any_day": np.quantile(nearest.min(axis=0), [0.5, 1]).tolist(),
    "km_to_reading_1_day": np.quantile(recent, [0.5, 1]).tolist(),
    "settings": dict(
        zip(["swing", "length", "memory", "noise"], settings.tolist(), strict=True)
    ),
    "ranges": ranges.T.tolist(),
    "rms_error": rms(error),
    "explained": 1 - rms(error) ** 2 / truth.var(),
    "spread_range": [deviation.min(), deviation.max()],
    "spread_rms": rms(deviation),
    "worst": float(np.abs(error).max()),
    "in_1sd": float(np.mean(np.abs(error) < deviation)),
    "in_2sd": float(np.mean(np.abs(error) < 2 * deviation)),
    "misfit": found.fun,
    "misfit_calls": found.nfev,
    "smoother_settings": np.exp(smoother.x).tolist(),
    "smoother_misfit": smoother.fun,
    "lengths": {k: {n: v[n] for n in v if n != "map"} for k, v in lengths.items()},
    "memories": {k: {n: v[n] for n in v if n != "map"} for k, v in memories.items()},
    "subsets": subsets,
    "local": local,
    "solve_seconds": timings,
    "whole_seconds": whole,
}
OUT.mkdir(parents=True, exist_ok=True)
(OUT / "runs.json").write_text(json.dumps(summary, indent=1) + "\n")

# %% [markdown]
# ## The live figures

# %%
box = [WEST, EAST, SOUTH, NORTH]
frame = {"kind": "maps", "axes": "lonlat", "box": box}
frame |= {"aspect": 1 / np.cos(np.radians(38))}
edges = {"x": [grid_lon.min(), grid_lon.max()], "y": [grid_lat.min(), grid_lat.max()]}
level = scale(DIVERGE, -80, 80, "cm")


def field(values: np.ndarray, name: str) -> dict:
    """One map layer, in centimetres."""
    shaped = 100 * np.reshape(values, truth.shape)
    return {"kind": "field", "values": shaped, "name": name} | edges


def panel(title: str, alt: str, colours: dict, *layers: dict) -> dict:
    """One map."""
    return {"title": title, "alt": alt, "scale": colours, "layers": list(layers)}


dots = {"kind": "dots", "x": places[:, 2], "y": places[:, 1], "size": 2.6}
seen = dots | {"values": 100 * readings, "name": "reading"}
when = dots | {"values": places[:, 0], "name": "day of the reading"}
off = np.linspace(0, 500, 126)
lag = np.linspace(0, 20, 101)


def alike(x: np.ndarray, setting: int, title: str, alt: str) -> dict:
    """How the correlation falls along one axis, with the range of its setting."""
    low, high = ranges[:, setting]
    middle = matern32(x / settings[setting])
    band = {"kind": "band", "x": x, "name": "95 % range", "colour": "f4"}
    band |= {"low": matern32(x / low), "high": matern32(x / high)}
    line = {"kind": "line", "x": x, "y": middle, "name": "fitted"}
    line |= {"pen": ["f4", 2, []]}
    shown = {"title": title, "alt": alt, "unit": "correlation", "digits": 2}
    return shown | {"layers": [band, line]}


series = {"kind": "series", "columns": 1, "height": 230}
fitted_km = f"{settings[1]:.0f}"
pictures = {
    "data": frame
    | {
        "columns": 2,
        "panels": [
            panel(
                "What the satellites read",
                "Sea-level anomaly along two satellites' tracks over the Gulf Stream",
                level,
                seen,
            ),
            panel(
                "When they read it",
                "The day of each reading, from ten days before to ten days after",
                scale(DIVERGE, -10, 10, "days from 2 March", "neither"),
                when,
            ),
        ],
    },
    "space": series
    | {
        "say": "% km apart",
        "decimals": 0,
        "panels": [
            alike(
                off,
                1,
                "Two places on the same day",
                "Correlation falls from one to a half at about 130 km",
            )
        ],
    },
    "time": series
    | {
        "say": "% days apart",
        "decimals": 1,
        "panels": [
            alike(
                lag,
                2,
                "The same place on two days",
                "Correlation falls from one to a half at about five days",
            )
        ],
    },
    "result": frame
    | {
        "columns": 2,
        "panels": [
            panel(
                "The map",
                "The mapped sea-level anomaly on 2 March, with eddies",
                level,
                field(estimate, "map"),
            ),
            panel(
                "The ocean it came from",
                "The sea-level anomaly the tracks were sampled from",
                level,
                field(truth, "ocean"),
            ),
            panel(
                "How unsure the map is",
                "The standard deviation of the map, smallest along recent tracks",
                scale(SPREAD, 0, 20, "cm", "max"),
                field(deviation, "one standard deviation"),
            ),
            panel(
                "How wrong it was",
                "The map minus the ocean",
                scale(DIVERGE, -40, 40, "cm"),
                field(error, "map minus ocean"),
            ),
        ],
    },
    "length": frame
    | {
        "columns": 3,
        "panels": [
            panel(
                "40 km, too short",
                "A map with ridges along the tracks and nothing between them",
                level,
                field(lengths["40"]["map"], "map"),
            ),
            panel(
                f"{fitted_km} km, fitted",
                "A map with whole eddies",
                level,
                field(estimate, "map"),
            ),
            panel(
                "400 km, too long",
                "A map with wiggles between the tracks",
                level,
                field(lengths["400"]["map"], "map"),
            ),
        ],
    },
}
with tempfile.TemporaryDirectory() as folder:
    page = Path(folder) / "page.html"
    # A blank page only carries the viewer: give it our figures in place of its own.
    blank = assemble("overview")
    body = "".join(f'<div class="gb" data-gb="{name}"></div>' for name in pictures)
    head, rest = blank[: blank.index("<main>")], blank[blank.index("</main>") :]
    page.write_text(f"{head}<main>{body}{rest}", encoding="utf-8")
    put(page, pictures)
    module, styles = pack(page.read_text(encoding="utf-8"))
(OUT / "figures.mjs").write_text(module, encoding="utf-8")
(OUT / "figures.css").write_text(styles, encoding="utf-8")
