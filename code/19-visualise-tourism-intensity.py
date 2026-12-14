
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Load annual indicators
df = pd.read_csv(
    "data/processed/annual_indicators.csv"
)

# Select tourism intensity
data = df["tourism_intensity"].dropna()

# Create box plot
plt.figure(figsize=(10, 6))

plt.boxplot(
    data,
    vert=False,
    patch_artist=True,
    showmeans=True
)

plt.title(
    "Distribution of Tourism Intensity Across European Regions",
    fontsize=13
)

plt.xlabel(
    "Tourist nights per 1,000 residents"
)

plt.yticks([1], ["EU-27 NUTS 2 region-year observations"])

plt.grid(axis="x", linestyle="--", alpha=0.5)

plt.tight_layout()

# Save chart
output_path = Path(
    "visualisations/tourism_intensity_boxplot.png"
)

output_path.parent.mkdir(
    parents=True,
    exist_ok=True
)

plt.savefig(output_path, dpi=300, bbox_inches="tight")

plt.show()

print(f"Chart saved to: {output_path}")
