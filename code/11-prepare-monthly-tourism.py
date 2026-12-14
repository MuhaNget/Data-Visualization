
import pandas as pd
from pathlib import Path

# --------------------------------------------------
# 1. File paths
# --------------------------------------------------

input_file = Path("data/raw/tourism_monthly_sdmx.csv")
output_file = Path("data/processed/tourism_monthly_clean.csv")

# --------------------------------------------------
# 2. EU-27 country codes (Eurostat)
# --------------------------------------------------

eu27 = [
    "AT", "BE", "BG", "CY", "CZ", "DE", "DK",
    "EE", "ES", "FI", "FR", "EL", "HR", "HU",
    "IE", "IT", "LT", "LU", "LV", "MT", "NL",
    "PL", "PT", "RO", "SE", "SI", "SK"
]

# --------------------------------------------------
# 3. Read source data
# --------------------------------------------------

df = pd.read_csv(input_file, low_memory=False)

# --------------------------------------------------
# 4. Filter monthly tourism observations
# --------------------------------------------------

monthly = df[
    (df["c_resid"] == "TOTAL") &
    (df["unit"] == "NR") &
    (df["month"].isin([
        "M01", "M02", "M03", "M04",
        "M05", "M06", "M07", "M08",
        "M09", "M10", "M11", "M12"
    ])) &
    (df["TIME_PERIOD"].between(2020, 2025)) &
    (df["geo"].str[:2].isin(eu27)) &
    (df["geo"].str.len() == 4)
].copy()

# --------------------------------------------------
# 5. Keep relevant columns
# --------------------------------------------------

monthly = monthly[
    [
        "geo",
        "TIME_PERIOD",
        "month",
        "OBS_VALUE",
        "OBS_FLAG"
    ]
].copy()

# --------------------------------------------------
# 6. Rename columns
# --------------------------------------------------

monthly = monthly.rename(columns={
    "geo": "region_code",
    "TIME_PERIOD": "year",
    "month": "month_code",
    "OBS_VALUE": "tourism_nights",
    "OBS_FLAG": "observation_flag"
})

# --------------------------------------------------
# 7. Save processed dataset
# --------------------------------------------------

output_file.parent.mkdir(parents=True, exist_ok=True)

monthly.to_csv(output_file, index=False)

print("Monthly tourism dataset prepared successfully!")
print(f"Rows: {len(monthly):,}")
print(f"Regions: {monthly['region_code'].nunique()}")
print(f"Years: {monthly['year'].min()}–{monthly['year'].max()}")
print(f"Saved to: {output_file}")
