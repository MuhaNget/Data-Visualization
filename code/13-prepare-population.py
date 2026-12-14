
import pandas as pd
from pathlib import Path

# 1. File paths
input_file = Path("data/raw/regional_population_sdmx.csv")
output_file = Path("data/processed/regional_population_clean.csv")

# 2. EU-27 country codes
eu27 = [
    "AT", "BE", "BG", "CY", "CZ", "DE", "DK",
    "EE", "ES", "FI", "FR", "EL", "HR", "HU",
    "IE", "IT", "LT", "LU", "LV", "MT", "NL",
    "PL", "PT", "RO", "SE", "SI", "SK"
]

# 3. Read source data
df = pd.read_csv(input_file, low_memory=False)

# 4. Filter population observations
population = df[
    (df["freq"] == "A") &
    (df["unit"] == "NR") &
    (df["age"] == "TOTAL") &
    (df["sex"] == "T") &
    (df["TIME_PERIOD"].between(2014, 2025)) &
    (df["geo"].str[:2].isin(eu27)) &
    (df["geo"].str.len() == 4)
].copy()

# 5. Keep relevant columns
population = population[
    ["geo", "TIME_PERIOD", "OBS_VALUE", "OBS_FLAG"]
].copy()

# 6. Rename columns
population = population.rename(columns={
    "geo": "region_code",
    "TIME_PERIOD": "year",
    "OBS_VALUE": "population",
    "OBS_FLAG": "observation_flag"
})

# 7. Save processed dataset
output_file.parent.mkdir(parents=True, exist_ok=True)
population.to_csv(output_file, index=False)

print("Regional population dataset prepared successfully!")
print(f"Rows: {len(population):,}")
print(f"Regions: {population['region_code'].nunique()}")
print(f"Years: {population['year'].min()}–{population['year'].max()}")
print(f"Missing population values: {population['population'].isna().sum()}")
print(f"Saved to: {output_file}")
