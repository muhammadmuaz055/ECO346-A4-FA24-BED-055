"""Shared helpers for ECO346 Assignment 3 (FA24-BED-055, focus country: DOM).
Everything is read straight from the course repository (no local copies)."""
import warnings
import geopandas as gpd
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.colors import TwoSlopeNorm, Normalize

warnings.filterwarnings("ignore")

BASE = "https://raw.githubusercontent.com/rafi-amiruddin/DVTE/main/data/"
FOCUS = "DOM"                      # row 55 of countries.csv
JOIN_KEYS = ["ISO_A3", "ISO_A3_EH", "ADM0_A3"]
SOURCE = "Our World in Data (solar share of electricity)"


def load_world():
    return gpd.read_file(BASE + "geo/world_ne110.gpkg")


def load_solar_raw():
    return pd.read_csv(BASE + "external/owid_energy_solar.csv")


def solar_year(year):
    """Country rows (no aggregates) for one year with a non-missing solar share."""
    s = load_solar_raw()
    s = s[(s["year"] == year) & s["solar_share_elec"].notna()]
    s = s[s["iso_code"].notna() & ~s["iso_code"].astype(str).str.startswith("OWID_")]
    return s.copy()


def join_on(world, data, key, value_col="solar_share_elec"):
    """Left-join data onto the world map using map column `key` = data `iso_code`."""
    d = data[["iso_code", value_col]].drop_duplicates("iso_code")
    return world.merge(d, how="left", left_on=key, right_on="iso_code")


def best_key(world, data):
    counts = {k: join_on(world, data, k)["solar_share_elec"].notna().sum() for k in JOIN_KEYS}
    return max(counts, key=counts.get), counts


def drop_antarctica(world):
    return world[world["CONTINENT"] != "Antarctica"].copy()


def draw_map(gdf, col, ax, title, legend_label, cmap, projection_name, norm=None):
    """Choropleth with gray 'No data' areas, legend with units, stated projection."""
    if norm is None:                       # explicit scale so the legend always matches the data
        norm = Normalize(vmin=gdf[col].min(), vmax=gdf[col].max())
    gdf.plot(column=col, ax=ax, cmap=cmap, norm=norm, legend=True,
             legend_kwds={"label": legend_label, "orientation": "horizontal",
                          "shrink": 0.6, "pad": 0.04},
             missing_kwds={"color": "lightgray", "edgecolor": "white", "linewidth": 0.2},
             edgecolor="white", linewidth=0.2)
    ax.set_title(title, fontsize=10)
    ax.set_axis_off()
    ax.text(0.01, 0.02, f"Projection: {projection_name}\nGray = no data",
            transform=ax.transAxes, fontsize=7, va="bottom")
