
import pandas as pd
import geopandas as gpd
import matplotlib.pyplot as plt
from matplotlib.colors import LogNorm
from pathlib import Path

# EU-27 country codes
eu27 = [
    "AT", "BE", "BG", "CY", "CZ", "DE", "DK",
    "EE", "ES", "FI", "FR", "EL", "HR", "HU",
    "IE", "IT", "LT", "LU", "LV", "MT", "NL",
    "PL", "PT", "RO", "SE", "SI", "SK"
]

# Official Eurostat GISCO NUTS 2024 boundaries
geojson_url = (
    "https://gisco-services.ec.europa.eu/distribution/v2/"
    "nuts/geojson/NUTS_RG_03M_2024_4326_LEVL_2.geojson"
)

# Load tourism data
df = pd.read_csv(
    "data/processed/annual_indicators.csv"
)

# Select 2025
data = df[df["year"] == 2025].copy()

data = data[
    data["tourism_intensity"].notna()
].copy()

# Load geographical boundaries
regions = gpd.read_file(geojson_url)

# Keep EU-27 NUTS 2 regions
regions = regions[
    (regions["LEVL_CODE"] == 2) &
    (regions["CNTR_CODE"].isin(eu27))
].copy()

# Match regions with tourism data
europe = regions.merge(
    data[["region_code", "tourism_intensity"]],
    left_on="NUTS_ID",
    right_on="region_code",
    how="left"
)

# Check matching
matched = europe["tourism_intensity"].notna().sum()

print("\n========== MAP DATA VALIDATION ==========")
print(f"Boundary regions: {len(regions)}")
print(f"Matched regions: {matched}")
print(
    "Unmatched regions:",
    europe["tourism_intensity"].isna().sum()
)

# Focus on geographical Europe
# Overseas territories are excluded from this map view
europe_view = europe.cx[-25:35, 34:72].copy()

# Reproject to European Lambert projection
europe_view = europe_view.to_crs("EPSG:3035")

# Get valid values for logarithmic scale
values = europe_view["tourism_intensity"].dropna()

if values.empty or (values <= 0).any():
    raise ValueError(
        "Tourism intensity must contain positive values "
        "for the logarithmic colour scale."
    )

# Create map
fig, ax = plt.subplots(figsize=(16, 13))

europe_view.plot(
    column="tourism_intensity",
    cmap="YlOrRd",
    norm=LogNorm(
        vmin=values.min(),
        vmax=values.max()
    ),
    linewidth=0.45,
    edgecolor="#555555",
    legend=True,
    legend_kwds={
        "label": "Tourist nights per 1,000 residents (log scale)",
        "shrink": 0.65,
        "format": "%.0f"
    },
    missing_kwds={
        "color": "lightgrey",
        "edgecolor": "white",
        "label": "No data"
    },
    ax=ax
)

ax.set_axis_off()

# Add a separate heading above the map
fig.suptitle(
    "Tourism Intensity Across European Regions (2025)",
    fontsize=19,
    fontweight="bold",
    y=0.97
)

# Reserve space for the heading
fig.subplots_adjust(
    top=0.91,
    bottom=0.04,
    left=0.04,
    right=0.90
)

# Save map
output_path = Path(
    "visualisations/european_tourism_intensity_map.png"
)

output_path.parent.mkdir(
    parents=True,
    exist_ok=True
)

plt.savefig(
    output_path,
    dpi=300,
    bbox_inches="tight",
    facecolor="white"
)

plt.show()

print(f"\nMap saved to: {output_path}")
print(f"Regions displayed in map extent: {len(europe_view)}")
