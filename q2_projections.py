"""Question 2: projections change what a map says."""
import matplotlib.pyplot as plt
import pandas as pd
from common import *

world = load_world()
data = solar_year(2023)
key, _ = best_key(world, data)
w = drop_antarctica(join_on(world, data, key))

# 2.1 -- continent area shares in each projection
shares = {}
for name, crs in [("Web Mercator", "EPSG:3857"), ("Equal Earth", "EPSG:8857")]:
    area = w.to_crs(crs).geometry.area
    shares[name] = (area.groupby(w["CONTINENT"]).sum() / area.sum() * 100).round(1)
table = pd.DataFrame(shares)
table["Difference (pp)"] = (table["Web Mercator"] - table["Equal Earth"]).round(1)
print(table.to_string())
table.to_csv("../figures/q2_continent_area_shares.csv")

# 2.2 -- same map in both projections, same colour scale
from matplotlib.colors import Normalize
norm = Normalize(0, w["solar_share_elec"].max())   # same scale in both maps
fig, axes = plt.subplots(1, 2, figsize=(16, 5.5))
for ax, (crs, pname) in zip(axes, [("EPSG:3857", "Web Mercator (EPSG:3857)"),
                                   ("EPSG:8857", "Equal Earth (EPSG:8857)")]):
    draw_map(w.to_crs(crs), "solar_share_elec", ax,
             "Solar share of electricity, 2023. Source: Our World in Data",
             "Solar share of electricity (%)", "YlOrRd", pname, norm=norm)
fig.savefig("../figures/q2_mercator_vs_equal_earth.svg", bbox_inches="tight")
print("saved figures/q2_mercator_vs_equal_earth.svg")
