
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Load seasonality dataset
df = pd.read_csv(
    "data/processed/regional_seasonality.csv"
)

# Calculate average seasonality per year
yearly_seasonality = (
    df.groupby("year")["seasonality_percentage"]
    .mean()
    .reset_index()
)

# Create line chart
plt.figure(figsize=(11, 6))

plt.plot(
    yearly_seasonality["year"],
    yearly_seasonality["seasonality_percentage"],
    marker="o",
    linewidth=2,
    markersize=7
)

plt.title(
    "Average Tourism Seasonality Across European Regions (2020–2025)",
    fontsize=14
)

plt.xlabel("Year", fontsize=12)

plt.ylabel(
    "Tourism nights in two busiest months (%)",
    fontsize=12
)

plt.xticks(
    yearly_seasonality["year"],
    rotation=45
)

plt.grid(
    True,
    linestyle="--",
    alpha=0.5
)

plt.tight_layout()

# Save chart
output_path = Path(
    "visualisations/yearly_seasonality_trend.png"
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

print("\nAverage seasonality by year:")
print(yearly_seasonality.to_string(index=False))

print(f"\nChart saved to: {output_path}")
