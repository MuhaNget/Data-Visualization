
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Load annual indicators
df = pd.read_csv(
    "data/processed/annual_indicators.csv"
)

# Prepare data for each year
years = sorted(df["year"].dropna().unique())

yearly_data = [
    df.loc[
        df["year"] == year,
        "tourism_intensity"
    ].dropna()
    for year in years
]

# Create the figure
plt.figure(figsize=(14, 7))

plt.boxplot(
    yearly_data,
    tick_labels=years,
    showmeans=True,
    showfliers=True
)

plt.yscale("log")

plt.title(
    "Distribution of Tourism Intensity Across European Regions (2014–2025)",
    fontsize=14
)

plt.xlabel("Year", fontsize=12)

plt.ylabel(
    "Tourist nights per 1,000 residents",
    fontsize=12
)

plt.xticks(rotation=45)

plt.grid(
    axis="y",
    linestyle="--",
    alpha=0.5
)

plt.tight_layout()

# Save the chart
output_path = Path(
    "visualisations/yearly_tourism_intensity_boxplot.png"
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
