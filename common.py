"""Shared helpers for ECO346 Assignment 4 (FA24-BED-055).
Focus district: k = ((55-1) mod 126) + 1 = 55 -> 55th row of pslm2019_district_codes.csv
(dist_code 223, Multan). Everything is read straight from the course repository."""
import warnings
import geopandas as gpd
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import mapclassify as mc
from matplotlib.patches import Patch

warnings.filterwarnings("ignore")

BASE = "https://raw.githubusercontent.com/rafi-amiruddin/DVTE/main/data/"
FOCUS_CODE = 223
SOURCE = "PSLM 2019-20 (household survey), weights = hhweight"
# Albers equal-area conic for Pakistan (stated on every map)
PROJ = "+proj=aea +lat_1=24 +lat_2=36 +lat_0=30 +lon_0=70 +datum=WGS84 +units=m +no_defs"
PROJ_NAME = "Albers equal-area conic (lat1 24, lat2 36, lon0 70)"
PALETTE = plt.get_cmap("YlOrRd")(np.linspace(0.15, 0.9, 5))   # same 5 colours everywhere
GRAY = "lightgray"


def load_map():
    g = gpd.read_file(BASE + "geo/pak_districts_pslm2019.gpkg")
    g["dist_code"] = g["dist_code"].astype("Int64")
    return g


def load_hh():
    return pd.read_csv(BASE + "pslm_hh_subset.csv")


def load_codes():
    return pd.read_csv(BASE + "geo/pslm2019_district_codes.csv")


def prepare_hh(hh):
    """Drop households with missing fies_raw (they are left out of EVERY share) and
    flag food insecurity: fies_raw >= 4."""
    h = hh[hh["fies_raw"].notna()].copy()
    h["fi"] = (h["fies_raw"] >= 4).astype(int)
    return h


def wshare(df, by):
    """Survey-weighted share (%) of food-insecure households by group."""
    num = (df["hhweight"] * df["fi"]).groupby(df[by]).sum()
    den = df["hhweight"].groupby(df[by]).sum()
    return num / den * 100


def district_table(hh):
    h = prepare_hh(hh)
    t = pd.DataFrame({
        "share": wshare(h, "dist_code"),
        "n_valid": h.groupby("dist_code").size(),                 # used in the share
        "n_households": hh.groupby("dist_code").size(),           # all rows in the file
    })
    # Kish effective sample size (for reliability, Q4/Q5)
    w = h.groupby("dist_code")["hhweight"]
    t["n_eff"] = w.sum() ** 2 / (h["hhweight"] ** 2).groupby(h["dist_code"]).sum()
    return t.reset_index()


def classes(values, scheme):
    k = 5
    return mc.Quantiles(values, k=k) if scheme == "quantile" else mc.FisherJenks(values, k=k)


def bin_of(clf, v):
    """0-based class index of value v under classifier clf."""
    return int(np.asarray(clf.find_bin(v)).ravel()[0])


def draw_classified(ax, gdf, col, clf, title, small_col="small"):
    """Five-class choropleth: gray 'not surveyed', hatched 'fewer than 50 households'."""
    gdf = gdf.to_crs(PROJ)
    ok = gdf[col].notna()
    gdf[~ok].plot(ax=ax, color=GRAY, edgecolor="white", linewidth=0.3)
    cls = np.array([bin_of(clf, v) if pd.notna(v) else -1 for v in gdf[col]])
    for c in range(5):
        gdf[cls == c].plot(ax=ax, color=PALETTE[c], edgecolor="white", linewidth=0.3)
    small = gdf[gdf[small_col].fillna(False).astype(bool)]
    small.plot(ax=ax, facecolor="none", edgecolor="black", hatch="////", linewidth=0.2)
    lows = [clf.y.min()] + list(clf.bins[:-1])
    handles = [Patch(facecolor=PALETTE[i], label=f"{lows[i]:.1f} to {clf.bins[i]:.1f}") for i in range(5)]
    handles += [Patch(facecolor=GRAY, label="Not surveyed (no data)"),
                Patch(facecolor="white", edgecolor="black", hatch="////",
                      label="Fewer than 50 households")]
    ax.legend(handles=handles, title="Food insecure households (%)", fontsize=7,
              title_fontsize=8, loc="upper center", bbox_to_anchor=(0.5, 0.02),
              ncol=2, frameon=False)
    ax.set_title(title, fontsize=10)
    ax.set_axis_off()
    ax.text(0.99, 0.01, f"Projection: {PROJ_NAME}", transform=ax.transAxes,
            fontsize=6, ha="right", va="bottom")


def build_district_gdf():
    """Map + district shares (left join on dist_code) + <50 flag."""
    g = load_map()
    t = district_table(load_hh())
    t["dist_code"] = t["dist_code"].astype("Int64")
    m = g.merge(t, how="left", on="dist_code")
    m["small"] = m["n_households"] < 50
    return m, t
