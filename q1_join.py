"""Question 1: joining data to a world map."""
import matplotlib.pyplot as plt
from common import *

world = load_world()
data = solar_year(2023)

# 1.1 -- number of countries left after the filters
print("1.1 countries with a 2023 solar share:", data["iso_code"].nunique())

# 1.2 -- three joins, one per key
key, counts = best_key(world, data)
print("1.2 map units receiving a value, by key:", counts)
print("    best key:", key)

# 1.3 -- anti-joins using the best key
joined = join_on(world, data, key)
no_value = joined[joined["solar_share_elec"].isna() & (joined["CONTINENT"] != "Antarctica")]
print("1.3a map units with no value (excl. Antarctica):", len(no_value))
print(no_value[["ADMIN", "ISO_A3", "ISO_A3_EH", "ADM0_A3", "CONTINENT"]].to_string(index=False))

orphans = data[~data["iso_code"].isin(world[key])]
print("1.3b data rows with no map unit:", len(orphans))
print(orphans[["country", "iso_code", "solar_share_elec"]].to_string(index=False))

# Which large countries does plain ISO_A3 miss? (needed for the 80-word explanation)
j_iso = join_on(world, data, "ISO_A3")
print("\nUnits that ISO_A3 misses but the best key catches:")
missed = world[j_iso["solar_share_elec"].isna().values & joined["solar_share_elec"].notna().values]
print(missed[["ADMIN", "ISO_A3", "ISO_A3_EH", "ADM0_A3"]].to_string(index=False))

# 1.4 -- focus country
row = data[data["iso_code"] == FOCUS]
print(f"\n1.4 focus {FOCUS}: 2023 value =", row["solar_share_elec"].iloc[0] if len(row) else "no value")
print("    has a map unit after the join:", (world[key] == FOCUS).any())

# 1.5 -- map in Equal Earth, no Antarctica, sequential palette
m = drop_antarctica(joined).to_crs("EPSG:8857")
fig, ax = plt.subplots(figsize=(11, 6))
draw_map(m, "solar_share_elec", ax,
         "Solar share of electricity generation, 2023. Source: Our World in Data",
         "Solar share of electricity (%)", "YlOrRd", "Equal Earth (EPSG:8857)")
fig.savefig("../figures/q1_solar_share_2023_equal_earth.svg", bbox_inches="tight")
print("saved figures/q1_solar_share_2023_equal_earth.svg")
