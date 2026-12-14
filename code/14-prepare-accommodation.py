
import pandas as pd
from pathlib import Path

# 1. File paths
input_file = Path("data/raw/accommodation_capacity_sdmx.csv")
output_file = Path("data/processed/accommodation_capacity_clean.csv")

# 2. EU-27 country codes
eu27 = [
    "AT", "BE", "BG", "CY", "CZ", "DE", "DK",
    "EE", "ES", "FI", "FR", "EL", "HR", "HU",
    "IE", "IT", "LT", "LU", "LV", "MT", "NL",
    "PL", "PT", "RO", "SE", "SI", "SK"
]

# 3. Read source data
df = pd.read_csv(input_file, low_memory=False)

# 4. Filter accommodation capacity observations
capacity = df[
    (df["freq"] == "A") &
    (df["accomunit"] == "BEDPL") &
    (df["unit"] == "NR") &
    (df["nace_r2"] == "I551-I553") &
    (df["TIME_PERIOD"].between(2014, 2025)) &
    (df["geo"].str[:2].isin(eu27)) &
    (df["geo"].str.len() == 4)
].copy()

# 5. Keep relevant columns
capacity = capacity[
    ["geo", "TIME_PERIOD", "OBS_VALUE", "OBS_FLAG"]
].copy()

# 6. Rename columns
capacity = capacity.rename(columns={
    "geo": "region_code",
    "TIME_PERIOD": "year",
    "OBS_VALUE": "bed_places",
    "OBS_FLAG": "observation_flag"
})

# 7. Save processed dataset
output_file.parent.mkdir(parents=True, exist_ok=True)
capacity.to_csv(output_file, index=False)

print("Accommodation capacity dataset prepared successfully!")
print(f"Rows: {len(capacity):,}")
print(f"Regions: {capacity['region_code'].nunique()}")
print(f"Years: {capacity['year'].min()}–{capacity['year'].max()}")
print(f"Missing bed-place values: {capacity['bed_places'].isna().sum()}")
print(f"Saved to: {output_file}")
