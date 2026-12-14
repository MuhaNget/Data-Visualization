
import pandas as pd
from pathlib import Path

# Input and output files
input_file = Path("data/processed/annual_regional_dataset.csv")
output_file = Path("data/processed/annual_indicators.csv")

# Load the merged dataset
df = pd.read_csv(input_file)

# Convert numeric columns
numeric_columns = [
    "tourism_nights",
    "population",
    "bed_places"
]

for column in numeric_columns:
    df[column] = pd.to_numeric(df[column], errors="coerce")

# 1. Tourism intensity:
# Tourist nights per 1,000 residents
df["tourism_intensity"] = (
    df["tourism_nights"] / df["population"]
) * 1000

# 2. Accommodation capacity:
# Available bed places per 1,000 residents
df["bed_places_per_1000"] = (
    df["bed_places"] / df["population"]
) * 1000

# 3. Tourism nights per available bed place
df["nights_per_bed_place"] = (
    df["tourism_nights"] / df["bed_places"]
)

# Round calculated indicators for readability
indicator_columns = [
    "tourism_intensity",
    "bed_places_per_1000",
    "nights_per_bed_place"
]

df[indicator_columns] = df[indicator_columns].round(2)

# Sort by region and year
df = df.sort_values(
    by=["region_code", "year"]
).reset_index(drop=True)

# Save the result
output_file.parent.mkdir(parents=True, exist_ok=True)
df.to_csv(output_file, index=False)

print("Annual indicators calculated successfully!")
print(f"Rows: {len(df):,}")
print(f"Regions: {df['region_code'].nunique()}")
print(f"Years: {df['year'].min()}–{df['year'].max()}")

print("\nMissing indicator values:")
for column in indicator_columns:
    print(f"{column}: {df[column].isna().sum()}")

print(f"\nSaved to: {output_file}")
