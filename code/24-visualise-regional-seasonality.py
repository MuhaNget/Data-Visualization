
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Load existing datasets
seasonality = pd.read_csv(
    "data/processed/regional_seasonality.csv"
)

# Select 2025
data = seasonality[
    seasonality["year"] == 2025
].copy()

# Identify highest and lowest 10 regions
highest = data.nlargest(
    10, "seasonality_percentage"
)

lowest = data.nsmallest(
    10, "seasonality_percentage"
)

# Combine both groups
comparison = pd.concat(
    [highest, lowest]
).sort_values("seasonality_percentage")

# Create horizontal bar chart
plt.figure(figsize=(12, 9))

plt.barh(
    comparison["region_code"],
    comparison["seasonality_percentage"]
)

plt.title(
    "Highest and Lowest Tourism Seasonality by Region (2025)",
    fontsize=14
)

plt.xlabel(
    "Tourism nights in two busiest months (%)",
    fontsize=11
)

plt.ylabel("NUTS 2 region", fontsize=11)

plt.grid(
    axis="x",
    linestyle="--",
    alpha=0.5
)

plt.tight_layout()

# Save chart
output_path = Path(
    "visualisations/regional_seasonality_comparison.png"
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

print(f"Chart saved to: {output_path}")
