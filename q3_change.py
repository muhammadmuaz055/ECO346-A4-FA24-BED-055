"""Question 3: mapping change in solar share, 2013 -> 2023 (percentage points)."""
import matplotlib.pyplot as plt
from matplotlib.colors import TwoSlopeNorm
from common import *

# ---------------------------------------------------------------------------
# STEP 1: run the script once with PALETTE_CHOICE = None. It prints the counts.
# STEP 2: look at the counts (how many countries fell vs rose), THINK, and then
#         set PALETTE_CHOICE to "diverging" or "sequential". The decision and its
#         defence (Q3.3) must be yours.
# ---------------------------------------------------------------------------
PALETTE_CHOICE = None   # "diverging" or "sequential"

world = load_world()
full23 = solar_year(2023)
d23 = full23[["iso_code", "solar_share_elec"]].rename(columns={"solar_share_elec": "s2023"})
d13 = solar_year(2013)[["iso_code", "solar_share_elec"]].rename(columns={"solar_share_elec": "s2013"})
chg = d23.merge(d13, on="iso_code", how="inner")          # value in BOTH years
chg["change_pp"] = chg["s2023"] - chg["s2013"]

key, _ = best_key(world, full23)   # same key as Question 1
on_map = world.merge(chg, how="left", left_on=key, right_on="iso_code")
has = on_map["change_pp"].notna()

print("countries with a change (in data):", len(chg))
print("countries on the map with a change:", has.sum())
print("falls (change < 0):", (on_map.loc[has, "change_pp"] < 0).sum())
print("zero change:", (on_map.loc[has, "change_pp"] == 0).sum())
top = on_map.loc[on_map["change_pp"].idxmax()]
print("largest increase:", top["ADMIN"], round(top["change_pp"], 2), "pp")
f = chg[chg["iso_code"] == FOCUS]
print(f"{FOCUS} change:", round(f["change_pp"].iloc[0], 2) if len(f) else "no change can be computed")
print(on_map.loc[has, "change_pp"].describe())

if PALETTE_CHOICE is None:
    raise SystemExit("\nNow set PALETTE_CHOICE at the top of this file and run again.")

m = drop_antarctica(on_map).to_crs("EPSG:8857")
if PALETTE_CHOICE == "diverging":
    lim = m["change_pp"].abs().max()
    cmap, norm = "RdBu", TwoSlopeNorm(vmin=-lim, vcenter=0, vmax=lim)
else:
    cmap, norm = "YlOrRd", None
fig, ax = plt.subplots(figsize=(11, 6))
draw_map(m, "change_pp", ax,
         "Change in solar share of electricity, 2013-2023. Source: Our World in Data",
         "Change in solar share (percentage points, 2023 minus 2013)", cmap,
         "Equal Earth (EPSG:8857)", norm=norm)
fig.savefig("../figures/q3_solar_change_2013_2023.svg", bbox_inches="tight")
print("saved figures/q3_solar_change_2013_2023.svg")
