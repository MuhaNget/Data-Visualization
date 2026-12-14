
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Load annual indicators
df = pd.read_csv(
    "data/processed/annual_indicators.csv"
)

# Select 2025 observations with both indicators available
data = df[
    (df["year"] == 2025) &
    (df["tourism_intensity"].notna()) &
    (df["bed_places_per_1000"].notna())
].copy()

# Calculate Spearman correlation
correlation = data[
    ["tourism_intensity", "bed_places_per_1000"]
].corr(method="spearman").iloc[0, 1]

# Create scatter plot
plt.figure(figsize=(11, 7))

plt.scatter(
    data["bed_places_per_1000"],
    data["tourism_intensity"],
    alpha=0.7
)

plt.title(
    "Tourism Intensity vs Accommodation Capacity (2025)",
    fontsize=14
)

plt.xlabel(
    "Bed places per 1,000 residents",
    fontsize=12
)

plt.ylabel(
    "Tourist nights per 1,000 residents",
    fontsize=12
)

plt.grid(
    linestyle="--",
    alpha=0.4
)

plt.tight_layout()

# Save chart
output_path = Path(
    "visualisations/tourism_intensity_vs_capacity.png"
)

output_path.parent.mkdir(
    parents=True,
    exist_ok=True
)

plt.savefig(
    output_path,
    dpi=300,
    bbox_inches="tight"
)

plt.show()

# Display statistical result
print("\n========== TOURISM INTENSITY VS CAPACITY ==========")
print(f"Regions analysed: {len(data)}")
print(f"Spearman correlation: {correlation:.3f}")
print(f"Chart saved to: {output_path}")
