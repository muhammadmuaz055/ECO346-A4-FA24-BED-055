"""Question 4: focus district = dist_code 223 (55th row of pslm2019_district_codes.csv)."""
from common import *

codes = load_codes()
print("55th row of the codes file:", codes.iloc[54].to_dict())

m, t = build_district_gdf()
vals = m["share"].dropna().values
q, j = classes(vals, "quantile"), classes(vals, "jenks")

row = m[m["dist_code"] == FOCUS_CODE].iloc[0]
print("\nfocus district:", row["district"])
print("4.1 share (%):", round(row["share"], 2))
print("    households in the file:", int(row["n_households"]), "| valid fies_raw:", int(row["n_valid"]))
print("    quantile class (1 = lowest):", bin_of(q, row["share"]) + 1)
print("    Fisher-Jenks class (1 = lowest):", bin_of(j, row["share"]) + 1)

# 4.2 helper -- how precise is the estimate? (simple binomial CI with Kish effective n;
# ignores PSU clustering, so the true uncertainty is, if anything, larger)
p = row["share"] / 100
se = np.sqrt(p * (1 - p) / row["n_eff"]) * 100
print(f"4.2 effective n = {row['n_eff']:.0f}; approx. 95% CI = "
      f"{row['share'] - 1.96*se:.1f} to {row['share'] + 1.96*se:.1f}")
print("    districts with fewer than 50 households, for comparison:", int((m['n_households'] < 50).sum()))
