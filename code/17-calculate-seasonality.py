
import pandas as pd
from pathlib import Path

input_file = Path("data/processed/tourism_monthly_clean.csv")
output_file = Path("data/processed/regional_seasonality.csv")

# Load monthly tourism data
df = pd.read_csv(input_file)

# Convert tourism nights to numeric
df["tourism_nights"] = pd.to_numeric(
    df["tourism_nights"],
    errors="coerce"
)

# Calculate annual tourism nights for each region
annual = (
    df.groupby(["region_code", "year"], as_index=False)
    ["tourism_nights"]
    .sum(min_count=12)
    .rename(columns={"tourism_nights": "annual_nights"})
)

# Find the two busiest months for each region and year
monthly = df.sort_values(
    ["region_code", "year", "tourism_nights"],
    ascending=[True, True, False]
)

top_two = (
    monthly.groupby(["region_code", "year"])
    .head(2)
    .groupby(["region_code", "year"], as_index=False)
    ["tourism_nights"]
    .sum()
    .rename(columns={"tourism_nights": "top_two_months_nights"})
)

# Combine annual totals and busiest-month totals
seasonality = annual.merge(
    top_two,
    on=["region_code", "year"],
    how="inner"
)

# Calculate seasonality percentage
seasonality["seasonality_percentage"] = (
    seasonality["top_two_months_nights"]
    / seasonality["annual_nights"]
) * 100

seasonality["seasonality_percentage"] = (
    seasonality["seasonality_percentage"].round(2)
)

# Save results
seasonality = seasonality.sort_values(
    ["region_code", "year"]
).reset_index(drop=True)

output_file.parent.mkdir(parents=True, exist_ok=True)
seasonality.to_csv(output_file, index=False)

print("Seasonality indicator calculated successfully!")
print(f"Rows: {len(seasonality):,}")
print(f"Regions: {seasonality['region_code'].nunique()}")
print(f"Years: {seasonality['year'].min()}–{seasonality['year'].max()}")
print(
    "Missing seasonality values:",
    seasonality["seasonality_percentage"].isna().sum()
)
print(f"Saved to: {output_file}")
