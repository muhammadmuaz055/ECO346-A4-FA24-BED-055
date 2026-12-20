"""Question 2: two classifications (quantile vs Fisher-Jenks), same 5-colour palette."""
from common import *

m, t = build_district_gdf()
vals = m["share"].dropna().values

q = classes(vals, "quantile")
j = classes(vals, "jenks")
for name, clf in [("Quantile", q), ("Fisher-Jenks", j)]:
    print(f"{name}: min = {clf.y.min():.2f}; upper bounds of the 5 classes = {np.round(clf.bins, 2)}")
    print("   districts per class:", np.bincount([bin_of(clf, v) for v in vals], minlength=5))

fig, axes = plt.subplots(1, 2, figsize=(15, 7))
draw_classified(axes[0], m, "share", q,
                "Food insecure households (%), quantile breaks. PSLM 2019-20")
draw_classified(axes[1], m, "share", j,
                "Food insecure households (%), Fisher-Jenks breaks. PSLM 2019-20")
fig.savefig("../figures/q2_quantile_vs_jenks.svg", bbox_inches="tight")
print("saved figures/q2_quantile_vs_jenks.svg")

# the quantile map alone (used in Question 5)
fig, ax = plt.subplots(figsize=(8, 7))
draw_classified(ax, m, "share", q, "Food insecure households (%), quantile breaks. PSLM 2019-20")
fig.savefig("../figures/q2_quantile_map.svg", bbox_inches="tight")
