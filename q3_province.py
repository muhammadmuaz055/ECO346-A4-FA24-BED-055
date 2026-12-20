"""Question 3: province against district (Islamabad grouped with Punjab via pslm_prov)."""
from common import *
from matplotlib.colors import Normalize
from matplotlib.cm import ScalarMappable

g = load_map()
hh = prepare_hh(load_hh())
m, t = build_district_gdf()

# map dist_code -> pslm_prov (1 KP, 2 Punjab incl. Islamabad, 3 Sindh, 4 Balochistan)
prov_of = g.dropna(subset=["pslm_prov"]).set_index("dist_code")["pslm_prov"].astype(int)
hh["prov"] = hh["dist_code"].map(prov_of)
names = {1: "Khyber Pakhtunkhwa", 2: "Punjab (incl. Islamabad)", 3: "Sindh", 4: "Balochistan"}

# 3.1 -- weighted provincial shares from the HOUSEHOLD file
ps = wshare(hh, "prov").round(1)
print("3.1 provincial shares (%):")
print(ps.rename(index=names).to_string())
print("households with no province:", hh["prov"].isna().sum())

# 3.2 -- province map beside district map, ONE common continuous colour scale
surveyed = g[g["in_pslm"] == 1].copy()
prov_geo = surveyed.dissolve(by="pslm_prov").reset_index()
prov_geo["share"] = prov_geo["pslm_prov"].astype(int).map(wshare(hh, "prov"))
lo = min(m["share"].min(), prov_geo["share"].min())
hi = max(m["share"].max(), prov_geo["share"].max())
norm, cmap = Normalize(lo, hi), plt.get_cmap("YlOrRd")

fig, axes = plt.subplots(1, 2, figsize=(15, 7))
for ax, gdf, ttl in [(axes[0], prov_geo, "Province level"), (axes[1], m, "District level")]:
    d = gdf.to_crs(PROJ)
    unsurveyed = g[g["in_pslm"] == 0].to_crs(PROJ)
    unsurveyed.plot(ax=ax, color=GRAY, edgecolor="white", linewidth=0.3)
    d.plot(column="share", ax=ax, cmap=cmap, norm=norm, edgecolor="white", linewidth=0.3,
           missing_kwds={"color": GRAY})
    ax.set_title(f"Food insecure households (%), {ttl}. PSLM 2019-20", fontsize=10)
    ax.set_axis_off()
    ax.text(0.99, 0.01, f"Projection: {PROJ_NAME}\nGray = not surveyed (no data)",
            transform=ax.transAxes, fontsize=6, ha="right", va="bottom")
fig.colorbar(ScalarMappable(norm=norm, cmap=cmap), ax=axes, orientation="horizontal",
             shrink=0.4, pad=0.02, label="Food insecure households (%), common scale")
fig.savefig("../figures/q3_province_vs_district.svg", bbox_inches="tight")
print("saved figures/q3_province_vs_district.svg")

# 3.3 helper -- within-province spread (to find a district the average misrepresents)
t2 = t.merge(g[["dist_code", "district", "pslm_prov"]].assign(dist_code=lambda d: d["dist_code"].astype("Int64")),
             on="dist_code")
t2["prov_share"] = t2["pslm_prov"].astype(int).map(wshare(hh, "prov"))
t2["gap_pp"] = (t2["share"] - t2["prov_share"]).round(1)
print("\nBiggest gaps between a district and its province average (pp):")
print(t2.reindex(t2["gap_pp"].abs().sort_values(ascending=False).index).head(8)
        [["district", "pslm_prov", "share", "prov_share", "gap_pp", "n_households"]].to_string(index=False))
