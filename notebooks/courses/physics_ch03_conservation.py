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
# # Physics · chapter 3 · the heat budget of a marine heatwave
#
# Computes the numbers and the live figures of `docs/courses/course_physics_ch3.md`.
#
# Everything here is observed or reanalysed, for a box of the western Mediterranean
# from 1 May to 31 July 2022: the sea surface temperature is NOAA's OISST, the four heat
# fluxes through the surface are ERA5's, and the currents are geostrophic ones from
# altimetry (NOAA CoastWatch). Nobody measured the depth of the warm layer for us: it
# is the one number we fit.
#
# The first run downloads the data into `data/external/`. ERA5 comes one hour of the
# whole globe at a time, so for a few megabytes of box it reads about 8 GB, which took
# just over a minute on a cloud machine. After that the run takes a few seconds.
#
# It writes `runs.json` (the numbers the page quotes), `figures.mjs` and `figures.css`
# (its live figures) into `docs/images/course_physics_ch3/`, and the daily numbers into
# `tries.mjs` there. It needs numpy, scipy, einx
# and numcodecs, and is run from the root of this repository:
#
#     PYTHONPATH=docs/templates/method-pages:docs/templates/myst-tutorial \
#         python notebooks/courses/physics_ch03_conservation.py

# %%
import json
import re
import tempfile
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import einx
import numpy as np
from figures import DIVERGE, HEAT, WET, put, scale
from new_page import assemble
from numcodecs import Blosc
from pack_figures import pack
from scipy.io import netcdf_file
from scipy.optimize import minimize_scalar


OUT = Path("docs/images/course_physics_ch3")
RAW = Path("data/external")
ERDDAP = "https://coastwatch.pfeg.noaa.gov/erddap/griddap"
ERA5 = (
    "https://storage.googleapis.com/gcp-public-data-arco-era5/ar/"
    "full_37-1h-0p25deg-chunk-1.zarr-v3"
)
FLUXES = {
    "sun": "mean_surface_net_short_wave_radiation_flux",
    "glow": "mean_surface_net_long_wave_radiation_flux",
    "evaporation": "mean_surface_latent_heat_flux",
    "contact": "mean_surface_sensible_heat_flux",
}
WEST, EAST, SOUTH, NORTH = 5.0, 8.0, 39.0, 42.0
FIRST, LAST = np.datetime64("2022-05-01"), np.datetime64("2022-07-31")
DAY = 86400.0
# The course's constants: seawater density [kg m⁻³] and specific heat [J kg⁻¹ K⁻¹].
RHO_0, C_P = 1025.0, 3990.0
METRES_PER_DEGREE = 111.2e3
# Assumed: how strongly the eddies we do not resolve mix heat sideways [m² s⁻¹].
MIXING = 100.0

# %% [markdown]
# ## The data


# %%
def from_erddap(
    dataset: str, name: str, box: str, label: str = "box"
) -> dict[str, np.ndarray]:
    """One daily variable of an ERDDAP dataset over a box, downloaded once."""
    path = RAW / f"{name}_{dataset}_{label}_2022.nc"
    if not path.exists():
        urllib.request.urlretrieve(f"{ERDDAP}/{dataset}.nc?{name}{box}", path)
    with netcdf_file(path, mmap=False) as file:
        values = file.variables[name][:].astype(float).squeeze()
        axes = {
            key: file.variables[key][:] for key in ("time", "latitude", "longitude")
        }
    # OISST writes -9.99 on land.
    values[(values < -9.9) | (values > 99)] = np.nan
    days = (axes["time"] // DAY).astype(int).astype("datetime64[D]")
    return {"values": values, "days": days} | {
        "lat": axes["latitude"].astype(float),
        "lon": axes["longitude"].astype(float),
    }


def era5_hour(job: tuple[str, int]) -> np.ndarray:
    """The box's part of one hour of one ERA5 flux, positive into the sea [W m⁻²]."""
    name, hour = job
    with urllib.request.urlopen(f"{ERA5}/{name}/{hour}.0.0", timeout=60) as answer:
        globe = np.frombuffer(Blosc().decode(answer.read()), "<f4").reshape(721, 1440)
    # Rows run south from 90° N and columns east from 0°, a quarter of a degree apart.
    rows = slice(int((90 - NORTH) * 4), int((90 - SOUTH) * 4) + 1)
    return globe[rows, int(WEST * 4) : int(EAST * 4) + 1].copy()


number_of_days = int((LAST - FIRST).astype(int)) + 1
path = RAW / "era5_surface_fluxes_box_2022.npy"
if not path.exists():
    # Hourly means, every third hour, each named by the hour it ends.
    start = int((FIRST - np.datetime64("1900-01-01")).astype(int)) * 24
    hours = range(start + 1, start + 24 * number_of_days, 3)
    jobs = [(name, hour) for name in FLUXES.values() for hour in hours]
    with ThreadPoolExecutor(32) as pool:
        np.save(path, np.stack(list(pool.map(era5_hour, jobs))))
hourly = np.load(path).reshape(len(FLUXES), number_of_days, 8, 13, 13).astype(float)

wide = "%5B(38.625):1:(42.375)%5D%5B(4.625):1:(8.375)%5D"
season = "%5B(2022-05-01T{0}Z):1:(2022-07-31T{0}Z)%5D"
noon, midnight = season.format("12:00:00") + "%5B(0.0)%5D", season.format("00:00:00")
sst = from_erddap("ncdcOisst21Agg_LonPM180", "sst", noon + wide)
anomaly = from_erddap("ncdcOisst21Agg_LonPM180", "anom", noon + wide)
eastward = from_erddap("nesdisSSH1day", "ugos", midnight + wide)
northward = from_erddap("nesdisSSH1day", "vgos", midnight + wide)
days = sst["days"]
assert len(days) == number_of_days


def every_day(current: dict[str, np.ndarray]) -> np.ndarray:
    """The currents on every day of the season; a missing day is interpolated."""
    known = current["days"].astype(int)
    fill = [
        np.interp(days.astype(int), known, c)
        for c in current["values"].reshape(len(known), -1).T
    ]
    return np.stack(fill, axis=1).reshape(len(days), *current["values"].shape[1:])


u, v = every_day(eastward), every_day(northward)
in_lat = (sst["lat"] > SOUTH) & (sst["lat"] < NORTH)
in_lon = (sst["lon"] > WEST) & (sst["lon"] < EAST)


def inside(field: np.ndarray) -> np.ndarray:
    """The cells of the box."""
    return field[:, in_lat][:, :, in_lon]


# Cells shrink towards the north: weigh them by the cosine of their latitude.
narrow = np.cos(np.radians(sst["lat"][in_lat]))
cell_share = np.repeat(narrow[:, None], in_lon.sum(), axis=1)
cell_share = cell_share / cell_share.sum()


def box_mean(field: np.ndarray) -> np.ndarray:
    """The mean over the box, one number per day."""
    return einx.dot("day lat lon, lat lon -> day", inside(field), cell_share)


# %% [markdown]
# ## What crosses the walls

# %%
# ERA5's points sit on the edges of the box: a point on an edge counts half.
half = np.ones(13)
half[[0, -1]] = 0.5
rows = half * np.cos(np.radians(np.linspace(NORTH, SOUTH, 13)))
point_share = einx.dot("lat, lon -> lat lon", rows / rows.sum(), half / half.sum())
daily = einx.mean("flux day [hour] lat lon", hourly)
top = einx.dot("flux day lat lon, lat lon -> flux day", daily, point_share)
q_sun, q_net = top[0], top.sum(axis=0)


def sunlight_left(depth: np.ndarray | float) -> np.ndarray:
    """Share of the sunlight still going down at a depth, in the clearest water."""
    # I(d) / I(0) = R exp(-d/ζ₁) + (1 - R) exp(-d/ζ₂)
    return 0.58 * np.exp(-np.asarray(depth) / 0.35) + 0.42 * np.exp(
        -np.asarray(depth) / 23
    )


dy = 0.25 * METRES_PER_DEGREE
dx = dy * np.cos(np.radians(sst["lat"]))[None, :, None]
slope_north = np.gradient(sst["values"], axis=1) / dy
slope_east = np.gradient(sst["values"], axis=2) / dx
# -u·∇T, the warming by the currents   [K s⁻¹]
carried = -(u * slope_east + v * slope_north)
# K ∇²T, the warming by unresolved mixing   [K s⁻¹]
curved = np.gradient(slope_north, axis=1) / dy + np.gradient(slope_east, axis=2) / dx
stirred = MIXING * curved
sides = box_mean(carried)


# %% [markdown]
# ## The books


# %%
def between_days(rate: np.ndarray) -> np.ndarray:
    """A daily rate added up from the first day's mean to each day's mean."""
    steps = (rate[1:] + rate[:-1]) / 2 * DAY
    return np.concatenate([[0.0], np.cumsum(steps)])


def warming(
    depth: float, floor: bool = True, walls: bool = True
) -> dict[str, np.ndarray]:
    """What each wall of a box adds to its temperature since 1 May [K]."""
    # ρ₀ c_p h, the heat that warms one square metre of the box by 1 K   [J m⁻² K⁻¹]
    capacity = RHO_0 * C_P * depth
    return {
        "top": between_days(q_net / capacity),
        "floor": between_days(-floor * sunlight_left(depth) * q_sun / capacity),
        "sides": between_days(walls * sides),
    }


temperature = box_mean(sst["values"])
seen = temperature - temperature[0]
usual = temperature - box_mean(anomaly["values"])


def miss(depth: float, **kept: bool) -> float:
    """Root-mean-square difference between the box and the sea [K]."""
    return float(np.sqrt(np.mean((sum(warming(depth, **kept).values()) - seen) ** 2)))


def best(**kept: bool) -> dict[str, float]:
    """The depth that follows the sea best, and how well it does."""
    found = minimize_scalar(lambda h: miss(h, **kept), bounds=(4, 80), method="bounded")
    end = sum(warming(found.x, **kept).values())[-1]
    return {"depth": float(found.x), "rms": float(found.fun), "end": float(end)}


fits = {
    "top": best(floor=False, walls=False),
    "top, floor": best(walls=False),
    "all": best(),
}
depth = fits["all"]["depth"]
parts = warming(depth)
said = sum(parts.values())
tried = np.arange(5, 60, 0.1)
close = [h for h in tried if miss(h) < 1]
capacity = RHO_0 * C_P * depth


def at(day: str) -> int:
    """The index of a day of 2022, written month-day."""
    return int((np.datetime64(f"2022-{day}") - FIRST).astype(int))


def storm(first: str, last: str) -> dict[str, float]:
    """What the box says and what the sea did between two days."""
    a, b = at(first), at(last)
    return {
        "sea": float(seen[b] - seen[a]),
        "box": float(said[b] - said[a]),
        "evaporation": float(top[2, a : b + 1].min()),
        "net": float(q_net[a : b + 1].min()),
        "missing_w_m2": float(
            capacity * (seen[b] - seen[a] - said[b] + said[a]) / ((b - a) * DAY)
        ),
    }


# %% [markdown]
# ## A wall that two boxes disagree about
#
# Cut the box in two at 6.5° E. The west box reads the current and the temperature in
# its last column, the east box in its first. Each is a fair estimate of what crosses.

# %%
column = einx.dot(
    "day lat lon, lat -> day lon", inside(u) * inside(sst["values"]), narrow
)
column = column / narrow.sum()
# Heat through the wall, spread over one half of the box   [W m⁻²]
width = 1.5 * METRES_PER_DEGREE * narrow.mean()
crossing = RHO_0 * C_P * depth * column / width
west_says, east_says = crossing[:, 5], crossing[:, 6]
gap = west_says - east_says

speed = np.sqrt(box_mean(u**2 + v**2))
steepness = np.hypot(slope_east, slope_north)


def typical(field: np.ndarray) -> float:
    """Root-mean-square over the cells of the box and the days."""
    return float(np.sqrt(np.nanmean(inside(field) ** 2)))


side_map = capacity * inside(carried).mean(axis=0)
months = {"May": slice(0, 31), "June": slice(31, 61), "July": slice(61, 92)}
peak = int(np.argmax(seen))
summary = {
    "days": number_of_days,
    "cells": int(in_lat.sum() * in_lon.sum()),
    "area_km2": float(9 * (METRES_PER_DEGREE / 1e3) ** 2 * narrow.mean()),
    "start": float(temperature[0]),
    "end": float(temperature[-1]),
    "peak": [str(days[peak]), float(temperature[peak])],
    "above_usual_max": float((temperature - usual).max()),
    "above_usual_max_day": str(days[np.argmax(temperature - usual)]),
    "warmed": float(seen[-1]),
    "usual_warming": float(usual[-1] - usual[0]),
    "flux_mean": dict(zip(FLUXES, top.mean(axis=1).tolist(), strict=True)),
    "net_mean": float(q_net.mean()),
    "net_by_month": {k: float(q_net[s].mean()) for k, s in months.items()},
    "net_range": [float(q_net.min()), float(q_net.max())],
    "heat_in_MJ_m2": float(between_days(q_net)[-1] / 1e6),
    "sunlight_left": {
        str(d): float(sunlight_left(d)) for d in (1, 5, 10, 15, 17, 20, 50)
    },
    "fits": fits,
    "within_1_K": [float(min(close)), float(max(close))],
    "thinner_layers": {
        str(thick): float(
            q_sun.mean() * (sunlight_left(5) - sunlight_left(5 + thick)) / thick
        )
        for thick in (10, 1, 0.1, 0.01)
    },
    "light_at": {str(d): float(q_sun.mean() * sunlight_left(d)) for d in (5, 6, 15)},
    "top_only_ends": {
        str(h): float(warming(h)["top"][-1]) for h in (5, 10, 15, 17, 30, 50)
    },
    "top_floor_ends": {
        str(h): float((warming(h)["top"] + warming(h)["floor"])[-1])
        for h in (5, 10, 15, 17, 30, 50)
    },
    "parts": {k: float(p[-1]) for k, p in parts.items()},
    "parts_w_m2": {k: float(p[-1] * capacity / (91 * DAY)) for k, p in parts.items()},
    "sides_k": float(between_days(sides)[-1]),
    "side_map_range": [float(side_map.min()), float(side_map.max())],
    "side_map_spread": float(side_map.std()),
    "speed_rms": float(np.sqrt(np.mean(speed**2))),
    "mixing_w_m2": float(capacity * np.nanmean(inside(stirred))),
    "carried_typical": float(capacity * typical(carried)),
    "stirred_typical": float(capacity * typical(stirred)),
    "carried_if_straight_across": float(capacity * typical(np.hypot(u, v) * steepness)),
    "steepness_scale_km": typical(steepness) / typical(curved) / 1e3,
    "largest_miss": float(np.abs(said - seen).max()),
    "storms": {
        "8 June": storm("06-06", "06-10"),
        "27 July": storm("07-25", "07-29"),
    },
    "wall": {
        "west_mean": float(west_says.mean()),
        "east_mean": float(east_says.mean()),
        "gap_mean": float(gap.mean()),
        "gap_typical": float(np.sqrt(np.mean(gap**2))),
        "gap_kelvin": float(between_days(gap / capacity)[-1]),
    },
}
OUT.mkdir(parents=True, exist_ok=True)
(OUT / "runs.json").write_text(json.dumps(summary, indent=1) + "\n")

# %% [markdown]
# ## The live figures

# %%
coast = "%5B(36.125):1:(44.375)%5D%5B(-0.875):1:(9.875)%5D"
hottest = f"%5B({summary['above_usual_max_day']}T12:00:00Z)%5D%5B(0.0)%5D"
sea, above = (
    from_erddap("ncdcOisst21Agg_LonPM180", name, hottest + coast, "region")
    for name in ("sst", "anom")
)
clock = days.astype(int)
dated = {"kind": "series", "columns": 1, "height": 240, "dates": True}
frame = {"kind": "maps", "axes": "lonlat"}
outline = {"kind": "box", "edges": [WEST, EAST, SOUTH, NORTH]}


def field(values: np.ndarray, lat: np.ndarray, lon: np.ndarray, name: str) -> dict:
    """One map layer."""
    corners = {"x": [lon[0], lon[-1]], "y": [lat[0], lat[-1]]}
    return {"kind": "field", "values": values, "name": name, "cells": True} | corners


def line(y: np.ndarray, name: str, colour: str, dash: tuple = (), x=clock) -> dict:
    """One curve."""
    pen = [colour, 2, list(dash)]
    return {"kind": "line", "x": x, "y": y, "name": name, "pen": pen}


def panel(title: str, alt: str, *layers: dict, **more) -> dict:
    """One panel."""
    return {"title": title, "alt": alt, "layers": list(layers)} | more


depths = np.linspace(0, 60, 121)
late = slice(at("07-22"), at("07-31") + 1)
restart = said[late] - said[late][0] + temperature[late][0]
day_name = "20 July"
assert summary["above_usual_max_day"] == "2022-07-20"
pictures = {
    "data": frame
    | {
        "columns": 2,
        "box": [-1.0, 10.0, 36.0, 44.5],
        "aspect": 1 / np.cos(np.radians(40)),
        "panels": [
            panel(
                f"Sea surface temperature, {day_name}",
                "The western Mediterranean at 24 to 30 degrees, with the box marked",
                field(sea["values"], sea["lat"], sea["lon"], "temperature"),
                outline,
                scale=scale(HEAT, 20, 31, "°C"),
            ),
            panel(
                f"How far above usual, {day_name}",
                "Almost the whole basin is warmer than usual, most of all in the box",
                field(above["values"], above["lat"], above["lon"], "above usual"),
                outline,
                scale=scale(DIVERGE, -6, 6, "°C"),
            ),
        ],
    },
    "season": dated
    | {
        "panels": [
            panel(
                "The mean temperature of the box",
                "The box warms from 17 to 28 degrees, up to 4.7 degrees above usual",
                line(usual, "usual for the date", "muted", (5, 4)),
                line(temperature, "2022", "f1"),
                unit="°C",
                digits=1,
            )
        ]
    },
    "top": dated
    | {
        "panels": [
            panel(
                "Heat through the surface, day by day",
                "Sunlight near 290 in, longwave near 80 out, evaporation with two spikes",
                line(top[0], "sunlight", "f1"),
                line(top[1], "longwave glow", "f2"),
                line(top[2], "evaporation", "f4"),
                line(top[3], "contact with the air", "f3"),
                line(q_net, "all four", "ink"),
                unit="W/m²",
                digits=0,
            )
        ]
    },
    "floor": {
        "kind": "series",
        "columns": 1,
        "height": 230,
        "say": "% m down",
        "decimals": 1,
        "panels": [
            panel(
                "Sunlight that is still going down",
                "Half is gone in the first metre, a fifth is left at 15 metres",
                line(100 * sunlight_left(depths), "still going down", "f1", x=depths),
                unit="% of the sunlight",
                digits=0,
            )
        ],
    },
    "sides": frame
    | {
        "columns": 2,
        "box": [WEST, EAST, SOUTH, NORTH],
        "aspect": 1 / np.cos(np.radians(40.5)),
        "panels": [
            panel(
                "Speed of the currents, mean of the season",
                "Fastest in the west and south-east of the box, over 20 cm/s",
                field(
                    100 * np.hypot(inside(u), inside(v)).mean(axis=0),
                    sst["lat"][in_lat],
                    sst["lon"][in_lon],
                    "speed",
                ),
                scale=scale(WET, 0, 25, "cm/s", "max"),
            ),
            panel(
                "Heat the currents bring, mean of the season",
                "Patches that gain up to 50 beside patches that lose up to 65",
                field(side_map, sst["lat"][in_lat], sst["lon"][in_lon], "heat brought"),
                scale=scale(DIVERGE, -80, 80, "W/m²"),
            ),
        ],
    },
    "books": dated
    | {
        "panels": [
            panel(
                "What each wall has added since 1 May",
                "The surface adds 19 degrees, the floor takes 8 and the sides take 1",
                line(parts["top"], "surface", "f1"),
                line(parts["floor"], "floor", "f2"),
                line(parts["sides"], "sides", "f3"),
                unit="°C",
                digits=1,
            ),
            panel(
                "The box against the sea",
                "The two stay within 1.7 degrees; the box ends 0.8 degrees too warm",
                line(temperature[0] + said, "the box says", "f4"),
                line(temperature, "the sea", "f1"),
                unit="°C",
                digits=1,
            ),
        ]
    },
    "storm": dated
    | {
        "panels": [
            panel(
                "The last days of July, started again on the 22nd",
                "The sea loses more than a degree in three days and the box loses none",
                line(restart, "the box says", "f4", x=clock[late]),
                line(temperature[late], "the sea", "f1", x=clock[late]),
                unit="°C",
                digits=1,
            )
        ]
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

# %% [markdown]
# ## The numbers behind the slider of the page
#
# `tries.mjs` is written by hand, except for one line: the daily numbers it adds up.

# %%
daily_numbers = {
    "sea": temperature.round(3).tolist(),
    "net": q_net.round(1).tolist(),
    "sun": q_sun.round(1).tolist(),
    # In billionths of a degree a second.
    "sides": (sides * 1e9).round(2).tolist(),
}
tries = OUT / "tries.mjs"
numbers = f"const SEA = {json.dumps(daily_numbers, separators=(',', ':'))};"
text, found = re.subn(r"^const SEA = .*;$", numbers, tries.read_text(), flags=re.M)
assert found == 1
tries.write_text(text)
