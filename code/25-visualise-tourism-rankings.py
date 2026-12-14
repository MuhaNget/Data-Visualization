
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Load annual indicators
df = pd.read_csv(
    "data/processed/annual_indicators.csv"
)

# Select 2025
data = df[df["year"] == 2025].copy()

# Select highest and lowest 10 regions
highest = data.nlargest(10, "tourism_intensity")
lowest = data.nsmallest(10, "tourism_intensity")

# Combine and sort for plotting
comparison = pd.concat(
    [highest, lowest]
).sort_values("tourism_intensity")

# Create horizontal bar chart
plt.figure(figsize=(12, 9))

plt.barh(
    comparison["region_code"],
    comparison["tourism_intensity"]
)

plt.title(
    "Highest and Lowest Tourism Intensity by Region (2025)",
    fontsize=15
)

plt.xlabel(
    "Tourist nights per 1,000 residents",
    fontsize=12
)

plt.ylabel("NUTS 2 region", fontsize=12)

plt.grid(
    axis="x",
    linestyle="--",
    alpha=0.5
)

plt.tight_layout()

# Save chart
output_path = Path(
    "visualisations/tourism_intensity_rankings.png"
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

print("Chart saved to:", output_path)
