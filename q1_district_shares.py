"""Question 1: district shares and the join."""
from common import *

m, t = build_district_gdf()

# 1.1 -- weighted share and number of households for each of the 126 districts
print("districts in table:", len(t))
print(t.sort_values("share").head(3).to_string(index=False))

# 1.2 -- join on dist_code
print("\nmap units in the map file:", len(m))
print("1.2 map units that receive a value:", m["share"].notna().sum())
print("    districts with fewer than 50 households (n_households):", (t["n_households"] < 50).sum())
print("    ...using n_valid (non-missing fies_raw) instead:", (t["n_valid"] < 50).sum())
print("    (if the two numbers differ, decide which definition the question means and say why)")
print(t[(t["n_households"] < 50) | (t["n_valid"] < 50)].sort_values("n_households").to_string(index=False))
t.to_csv("../figures/district_shares.csv", index=False)
