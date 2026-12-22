
import pandas as pd
from pathlib import Path


# --------------------------------------------------
# 1. Define project paths
# --------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parent.parent

PROCESSED_DIR = PROJECT_ROOT / "data" / "processed"

TOURISM_FILE = PROCESSED_DIR / "tourism_annual_clean.csv"
POPULATION_FILE = PROCESSED_DIR / "regional_population_clean.csv"
CAPACITY_FILE = PROCESSED_DIR / "accommodation_capacity_clean.csv"

OUTPUT_FILE = PROCESSED_DIR / "annual_regional_dataset.csv"


# --------------------------------------------------
# 2. Load prepared datasets
# --------------------------------------------------

tourism = pd.read_csv(TOURISM_FILE)
population = pd.read_csv(POPULATION_FILE)
capacity = pd.read_csv(CAPACITY_FILE)

print("DATASET SIZES")
print("------------------------------")
print(f"Annual tourism: {len(tourism):,} rows")
print(f"Regional population: {len(population):,} rows")
print(f"Accommodation capacity: {len(capacity):,} rows")


# --------------------------------------------------
# 3. Rename observation flags
# --------------------------------------------------

tourism = tourism.rename(
    columns={"observation_flag": "tourism_observation_flag"}
)

population = population.rename(
    columns={"observation_flag": "population_observation_flag"}
)

capacity = capacity.rename(
    columns={"observation_flag": "capacity_observation_flag"}
)


# --------------------------------------------------
# 4. Define merge keys
# --------------------------------------------------

merge_keys = ["region_code", "year"]


# --------------------------------------------------
# 5. Check for duplicate merge keys
# --------------------------------------------------

for name, dataset in [
    ("Tourism", tourism),
    ("Population", population),
    ("Capacity", capacity),
]:
    duplicates = dataset.duplicated(subset=merge_keys).sum()

    if duplicates > 0:
        raise ValueError(
            f"{name} dataset contains {duplicates} duplicate merge keys."
        )


# --------------------------------------------------
# 6. Merge tourism and population
# --------------------------------------------------

tourism_population = pd.merge(
    tourism,
    population,
    on=merge_keys,
    how="inner",
    validate="one_to_one"
)

print("\nTOURISM + POPULATION MERGE")
print("------------------------------")
print(f"Rows after merge: {len(tourism_population):,}")


# --------------------------------------------------
# 7. Merge accommodation capacity
# --------------------------------------------------

annual_regional = pd.merge(
    tourism_population,
    capacity,
    on=merge_keys,
    how="left",
    validate="one_to_one"
)

print("\nFINAL MERGE")
print("------------------------------")
print(f"Final rows: {len(annual_regional):,}")
print(f"Distinct regions: {annual_regional['region_code'].nunique():,}")
print(
    f"Years covered: "
    f"{annual_regional['year'].min()}–{annual_regional['year'].max()}"
)


# --------------------------------------------------
# 8. Check missing values
# --------------------------------------------------

print("\nMISSING VALUES")
print("------------------------------")
print(annual_regional.isna().sum().to_string())


# --------------------------------------------------
# 9. Save merged dataset
# --------------------------------------------------

annual_regional = annual_regional.sort_values(
    by=["region_code", "year"]
).reset_index(drop=True)

annual_regional.to_csv(OUTPUT_FILE, index=False)

print("\nMERGE COMPLETED")
print("------------------------------")
print(f"Output saved to: {OUTPUT_FILE}")
print("\nFinal columns:")
print(", ".join(annual_regional.columns))
