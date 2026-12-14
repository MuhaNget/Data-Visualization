
import pandas as pd

# Load existing datasets
seasonality = pd.read_csv(
    "data/processed/regional_seasonality.csv"
)

monthly = pd.read_csv(
    "data/processed/tourism_monthly_clean.csv"
)

# Select 2025 observations
seasonality_2025 = seasonality[
    seasonality["year"] == 2025
].copy()

monthly_2025 = monthly[
    monthly["year"] == 2025
].copy()

# Convert month codes into readable names
month_names = {
    "M01": "January",
    "M02": "February",
    "M03": "March",
    "M04": "April",
    "M05": "May",
    "M06": "June",
    "M07": "July",
    "M08": "August",
    "M09": "September",
    "M10": "October",
    "M11": "November",
    "M12": "December"
}

monthly_2025["month_name"] = (
    monthly_2025["month_code"].map(month_names)
)

# Identify the two busiest months per region
top_months = (
    monthly_2025
    .sort_values(
        ["region_code", "tourism_nights"],
        ascending=[True, False]
    )
    .groupby("region_code")
    .head(2)
    .groupby("region_code")["month_name"]
    .agg(lambda months: ", ".join(months))
    .reset_index(name="two_busiest_months")
)

# Combine seasonality percentages and busiest months
comparison = seasonality_2025.merge(
    top_months,
    on="region_code",
    how="inner"
)

# Display 10 regions with highest seasonality
print("\n========== TOP 10 REGIONS: HIGHEST SEASONALITY (2025) ==========")

highest = comparison.sort_values(
    "seasonality_percentage",
    ascending=False
).head(10)

print(
    highest[
        ["region_code", "seasonality_percentage", "two_busiest_months"]
    ].to_string(index=False)
)

# Display 10 regions with lowest seasonality
print("\n========== TOP 10 REGIONS: LOWEST SEASONALITY (2025) ==========")

lowest = comparison.sort_values(
    "seasonality_percentage",
    ascending=True
).head(10)

print(
    lowest[
        ["region_code", "seasonality_percentage", "two_busiest_months"]
    ].to_string(index=False)
)

print(f"\nRegions compared: {comparison['region_code'].nunique()}")
