# /// script
# requires-python = ">=3.12"
# dependencies = [
#     "coordax==0.2.9",
#     "jax==0.12.1",
#     "numpy",
#     "pandas",
#     "xarray",
# ]
# ///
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
# # Background · carrier arrays: what coordax's `Field` does
#
# Regenerates every claim about coordax on `docs/background/carrier_arrays.md`:
# a `Field` is a pytree that `jit` and `grad` take; `from_xarray` turns each
# coordinate into a `LabeledAxis`, and `to_xarray` gives back the index
# coordinates but not the attrs, the name or a non-index coordinate such as
# `spatial_ref`; `cmap(jnp.nanmean)` on an untagged axis under `jit`; two
# longitudes 1e-7 apart raise; a plain array of the same length joins as a new
# axis (5 × 5, no error); a mean over x of a two-axis grid coordinate leaves y as
# a `SelectedAxis`; station names and hourly times round-trip exactly; and the
# bytes of the GLORYS and GEBCO coordinates as float64 ticks.
#
# coordax is in no pixi environment of the stack, so the script declares its own
# (the header above) and runs with uv. Not a stage of the DVC pipeline; run it by
# hand from the repository root:
#
#     uv run --script notebooks/background/carrier_arrays_coordax.py
#
# It writes `docs/images/background_carrier_arrays/coordax.json`, the file the
# page's coordax claims are read from.

# %%
from __future__ import annotations

import dataclasses
import json
from pathlib import Path

import coordax as cx
import jax
import jax.numpy as jnp
import numpy as np
import pandas as pd
import xarray as xr

OUT = Path("docs/images/background_carrier_arrays/coordax.json")
results: dict[str, object] = {
    "coordax": cx.__version__,
    "jax": jax.__version__,
}

# %% [markdown]
# ## A small GLORYS-like `zos` field, with the attrs and `spatial_ref` xarray keeps

# %%
latitude = np.linspace(-10.0, 10.0, 4)
longitude = np.linspace(0.0, 30.0, 5)
zos = xr.DataArray(
    np.arange(20.0).reshape(4, 5),
    dims=("latitude", "longitude"),
    coords={"latitude": latitude, "longitude": longitude, "spatial_ref": 0},
    name="zos",
    attrs={"units": "m"},
)
eta = cx.from_xarray(zos)
results["from_xarray_axes"] = [type(axis).__name__ for axis in eta.axes.values()]
results["pytree_leaves"] = len(jax.tree_util.tree_leaves(eta))

# %% [markdown]
# ## The round trip through xarray

# %%
back = eta.to_xarray()
results["round_trip"] = {
    "latitude_exact": bool(np.array_equal(back.latitude.values, latitude)),
    "longitude_exact": bool(np.array_equal(back.longitude.values, longitude)),
    "name_kept": back.name == zos.name,
    "attrs_kept": back.attrs == zos.attrs,
    "spatial_ref_kept": "spatial_ref" in back.coords,
}

# %% [markdown]
# ## `jit`, `grad` and `cmap` over a named axis

# %%
# η̄(φ) = mean of η over longitude at latitude φ
zonal_mean = jax.jit(lambda f: cx.cmap(jnp.nanmean)(f.untag("longitude")))(eta)
# ∂(∑ η²)/∂η = 2η
gradient = jax.grad(lambda f: jnp.sum(f.data**2))(eta)
results["cmap_under_jit"] = {
    "dims": list(zonal_mean.dims),
    "shape": list(zonal_mean.shape),
}
results["grad_returns_field"] = isinstance(gradient, cx.Field)

# %% [markdown]
# ## Exact coordinates, and the plain array that becomes an axis

# %%
shifted = cx.from_xarray(zos.assign_coords(longitude=longitude + 1e-7))
try:
    eta + shifted
    results["offset_1e-7_raises"] = False
except ValueError:
    results["offset_1e-7_raises"] = True

one_row = cx.from_xarray(zos.isel(latitude=0))
broadcast = one_row + jnp.ones(5)
results["plain_array_broadcast"] = {
    "shape": list(broadcast.shape),
    "dims": [str(dim) for dim in broadcast.dims],
}

# %% [markdown]
# ## A two-axis grid coordinate, reduced over x


# %%
@jax.tree_util.register_static
@dataclasses.dataclass(frozen=True)
class Grid2D(cx.Coordinate):
    """A (y, x) grid coordinate with no values, like a stagger with its metric."""

    ny: int
    nx: int

    @property
    def dims(self) -> tuple[str, str]:
        """The two axis names."""
        return ("y", "x")

    @property
    def shape(self) -> tuple[int, int]:
        """The grid's size."""
        return (self.ny, self.nx)


on_grid = cx.field(np.ones((3, 4)), Grid2D(3, 4))
mean_over_x = cx.cmap(jnp.mean)(on_grid.untag("x"))
results["grid_mean_over_x"] = [
    type(axis).__name__ for axis in mean_over_x.axes.values()
]

# %% [markdown]
# ## Stations: names and hourly times round-trip exactly

# %%
stations = xr.DataArray(
    np.ones((2, 3)),
    dims=("station", "time"),
    coords={
        "station": ["a", "b"],
        "time": pd.date_range("2026-01-01", periods=3, freq="h"),
    },
)
results["stations_round_trip"] = bool(
    cx.from_xarray(stations).to_xarray().equals(stations)
)

# %% [markdown]
# ## Bytes of the coordinates as float64 ticks

# %%
float64_bytes = np.dtype(np.float64).itemsize
results["tick_bytes"] = {
    "glorys_360_480": (360 + 480) * float64_bytes,
    "gebco_7200_9600": (7200 + 9600) * float64_bytes,
}

# %%
OUT.parent.mkdir(parents=True, exist_ok=True)
OUT.write_text(json.dumps(results, indent=2) + "\n")
print(json.dumps(results, indent=2))
