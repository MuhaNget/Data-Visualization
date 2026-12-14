
import pandas as pd
from pathlib import Path

# 1. File paths
input_file = Path("data/raw/tourism_annual_sdmx.csv")
output_file = Path("data/processed/tourism_annual_clean.csv")

# 2. EU-27 country codes
eu27 = [
    "AT", "BE", "BG", "CY", "CZ", "DE", "DK",
    "EE", "ES", "FI", "FR", "EL", "HR", "HU",
    "IE", "IT", "LT", "LU", "LV", "MT", "NL",
    "PL", "PT", "RO", "SE", "SI", "SK"
]

# 3. Read source data
df = pd.read_csv(input_file, low_memory=False)

# 4. Filter annual tourism observations
annual = df[
    (df["freq"] == "A") &
    (df["c_resid"] == "TOTAL") &
    (df["unit"] == "NR") &
    (df["nace_r2"] == "I551-I553") &
    (df["TIME_PERIOD"].between(2014, 2025)) &
    (df["geo"].str[:2].isin(eu27)) &
    (df["geo"].str.len() == 4)
].copy()

# 5. Keep relevant columns
annual = annual[
    ["geo", "TIME_PERIOD", "OBS_VALUE", "OBS_FLAG"]
].copy()

# 6. Rename columns
annual = annual.rename(columns={
    "geo": "region_code",
    "TIME_PERIOD": "year",
    "OBS_VALUE": "tourism_nights",
    "OBS_FLAG": "observation_flag"
})

# 7. Save processed dataset
output_file.parent.mkdir(parents=True, exist_ok=True)
annual.to_csv(output_file, index=False)

print("Annual tourism dataset prepared successfully!")
print(f"Rows: {len(annual):,}")
print(f"Regions: {annual['region_code'].nunique()}")
print(f"Years: {annual['year'].min()}–{annual['year'].max()}")
print(f"Saved to: {output_file}")
