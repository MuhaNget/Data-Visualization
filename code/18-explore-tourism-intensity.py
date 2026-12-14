
import pandas as pd
from pathlib import Path

# Load the annual indicators dataset
file_path = Path("data/processed/annual_indicators.csv")
df = pd.read_csv(file_path)

# Ensure numeric values
df["tourism_intensity"] = pd.to_numeric(
    df["tourism_intensity"],
    errors="coerce"
)

# General descriptive statistics
print("\n========== TOURISM INTENSITY: ALL YEARS ==========")

print(
    df["tourism_intensity"].describe().round(2)
)

# Average tourism intensity by year
print("\n========== YEARLY AVERAGE ==========")

yearly_average = (
    df.groupby("year")["tourism_intensity"]
    .mean()
    .round(2)
)

print(yearly_average.to_string())

# Highest tourism intensity in 2025
print("\n========== TOP 10 REGIONS IN 2025 ==========")

latest_year = df[df["year"] == 2025]

top_regions = (
    latest_year
    .sort_values("tourism_intensity", ascending=False)
    [["region_code", "tourism_intensity"]]
    .head(10)
)

print(top_regions.to_string(index=False))

# Lowest tourism intensity in 2025
print("\n========== BOTTOM 10 REGIONS IN 2025 ==========")

bottom_regions = (
    latest_year
    .sort_values("tourism_intensity", ascending=True)
    [["region_code", "tourism_intensity"]]
    .head(10)
)

print(bottom_regions.to_string(index=False))
