"""Question 5: critique and redesign.
Weaknesses of the quantile map are YOURS to name using the Chapter 7 checklist.
This script draws ONE candidate redesign: a sorted dot plot with 95% intervals, which
shows the sampling uncertainty that a five-colour map hides. If you judge a different
weakness more serious, change the figure -- the choice and its trade-offs must be yours."""
from common import *

m, t = build_district_gdf()
d = m.dropna(subset=["share"]).copy()
p = d["share"] / 100
d["se"] = np.sqrt(p * (1 - p) / d["n_eff"]) * 100          # simple binomial, Kish n_eff
d = d.sort_values("share").reset_index(drop=True)

fig, ax = plt.subplots(figsize=(8, 24))
col = np.where(d["small"], "crimson", "steelblue")
ax.errorbar(d["share"], d.index, xerr=1.96 * d["se"], fmt="none", ecolor="gray", lw=0.8)
ax.scatter(d["share"], d.index, c=col, s=18, zorder=3)
foc = d["dist_code"] == FOCUS_CODE
ax.scatter(d.loc[foc, "share"], d.index[foc], facecolors="none", edgecolors="black", s=90, zorder=4)
ax.set_yticks(d.index)
ax.set_yticklabels(d["district"], fontsize=6)
ax.set_xlabel("Food insecure households (%), with approximate 95% interval")
ax.set_title("Food insecurity by district, PSLM 2019-20\n"
             "(red = fewer than 50 households; ring = focus district)", fontsize=10)
ax.legend(handles=[Patch(color="steelblue", label="50 or more households"),
                   Patch(color="crimson", label="Fewer than 50 households")],
          loc="lower right", fontsize=8)
ax.text(0.99, 0.005, "Intervals: binomial with Kish effective n (ignores clustering).\n"
        "Districts not surveyed are not shown.", transform=ax.transAxes,
        fontsize=6, ha="right", va="bottom")
fig.savefig("../figures/q5_redesign_dotplot.svg", bbox_inches="tight")
print("saved figures/q5_redesign_dotplot.svg")
