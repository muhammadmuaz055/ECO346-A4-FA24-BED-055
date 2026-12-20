"""Bonus: Dorling cartogram -- circle area proportional to 2023 population,
colour = 2023 solar share. (R has cartogram_dorling(); here the same idea is
implemented with a simple overlap-removal loop.)"""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from common import *

world = load_world()
data = solar_year(2023)
key, _ = best_key(world, data)
w = drop_antarctica(join_on(world, data, key)).to_crs("EPSG:8857")

pop = pd.read_csv(BASE + "wdi_multi.csv")
pop = pop[pop["year"] == 2023][["iso3", "pop"]].dropna()
w = w.merge(pop, how="left", left_on=key, right_on="iso3")
w = w[w["pop"].notna()].copy()                       # a circle needs a population

# start at the centroids, radius ~ sqrt(population)
xy = np.column_stack([w.geometry.centroid.x, w.geometry.centroid.y])
r = np.sqrt(w["pop"].values)
r = r / r.max() * 1.1e6                              # largest circle ~1,100 km radius
start = xy.copy()
for _ in range(400):                                 # push overlapping circles apart
    for i in range(len(xy)):
        d = xy - xy[i]
        dist = np.hypot(d[:, 0], d[:, 1])
        overlap = (r + r[i]) - dist
        overlap[i] = 0
        for j in np.where(overlap > 0)[0]:
            if dist[j] == 0:
                continue
            push = d[j] / dist[j] * overlap[j] / 2
            xy[j] += push
            xy[i] -= push
    xy += (start - xy) * 0.01                        # gentle pull back to true position

fig, ax = plt.subplots(figsize=(12, 6.5))
cmap = plt.get_cmap("YlOrRd")
vals = w["solar_share_elec"].values
norm = plt.Normalize(0, np.nanmax(vals))
for (x, y), rad, v in zip(xy, r, vals):
    ax.add_patch(plt.Circle((x, y), rad, facecolor="lightgray" if np.isnan(v) else cmap(norm(v)),
                            edgecolor="white", linewidth=0.3))
ax.set_aspect("equal"); ax.autoscale_view(); ax.set_axis_off()
ax.set_xlim(xy[:, 0].min() - 2e6, xy[:, 0].max() + 2e6)
ax.set_ylim(xy[:, 1].min() - 2e6, xy[:, 1].max() + 2e6)
sm = plt.cm.ScalarMappable(norm=norm, cmap=cmap)
fig.colorbar(sm, ax=ax, orientation="horizontal", shrink=0.5, pad=0.02,
             label="Solar share of electricity (%)")
ax.set_title("Dorling cartogram: circle area = population 2023 (WDI); colour = solar share 2023 "
             "(Our World in Data)", fontsize=10)
ax.text(0.01, 0.02, "Positions: Equal Earth (EPSG:8857) centroids, nudged to avoid overlap\n"
        "Gray = no data", transform=ax.transAxes, fontsize=7)
fig.savefig("../figures/bonus_dorling_solar_2023.svg", bbox_inches="tight")
print("saved figures/bonus_dorling_solar_2023.svg")
