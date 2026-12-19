
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Load annual indicators
df = pd.read_csv(
    "data/processed/annual_indicators.csv"
)

# Calculate average tourism intensity per year
yearly_average = (
    df.groupby("year")["tourism_intensity"]
    .agg(
        average_tourism_intensity="mean",
        number_of_regions="count"
    )
    .reset_index()
)
# Create line chart
plt.figure(figsize=(12, 6))

plt.plot(
    yearly_average["year"],
    yearly_average["average_tourism_intensity"],
    marker="o",
    linewidth=2,
    markersize=7
)

plt.title(
    "Average Tourism Intensity Across European Regions (2014–2025)",
    fontsize=14
)

plt.xlabel("Year", fontsize=12)

plt.ylabel(
    "Tourist nights per 1,000 residents",
    fontsize=12
)

plt.xticks(
    yearly_average["year"],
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
    "visualisations/yearly_tourism_intensity_trend.png"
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

print("\nYearly average tourism intensity:")
print(yearly_average.to_string(index=False))

print(f"\nChart saved to: {output_path}")
