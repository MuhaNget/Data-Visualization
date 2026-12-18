
import pandas as pd

tourism = pd.read_csv("data/processed/tourism_annual_clean.csv")
population = pd.read_csv("data/processed/regional_population_clean.csv")
capacity = pd.read_csv("data/processed/accommodation_capacity_clean.csv")

keys = ["region_code", "year"]

# Recreate the first merge
base = tourism.merge(
    population,
    on=keys,
    how="inner"
)

# Add capacity with a left join
result = base.merge(
    capacity,
    on=keys,
    how="left",
    indicator=True
)

print("TOTAL ROWS:", len(result))
print("\nMERGE STATUS:")
print(result["_merge"].value_counts())

print("\nBED PLACES MISSING:")
print(result["bed_places"].isna().sum())

print("\nMISSING BED PLACES BY MERGE STATUS:")
print(
    result.groupby("_merge")["bed_places"]
    .apply(lambda x: x.isna().sum())
)

print("\nMISSING BED PLACES BY YEAR:")
print(
    result[result["bed_places"].isna()]
    .groupby("year")
    .size()
)

print("\nMISSING BED PLACES BY COUNTRY:")
missing = result[result["bed_places"].isna()].copy()
missing["country"] = missing["region_code"].str[:2]

print(missing.groupby("country").size())
