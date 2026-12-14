
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path


# NUTS 2 regional names
region_names = {
    "EL42": "South Aegean, Greece",
    "EL62": "Ionian Islands, Greece",
    "ITH1": "Bolzano, Italy",
    "HR03": "Adriatic Croatia",
    "ES53": "Balearic Islands, Spain",
    "EL43": "Crete, Greece",
    "AT33": "Tyrol, Austria",
    "ES70": "Canary Islands, Spain",
    "AT32": "Salzburg, Austria",
    "ITH2": "Trento, Italy",
    "PL41": "Wielkopolskie, Poland",
    "RO42": "Vest, Romania",
    "HU12": "Pest, Hungary",
    "BG31": "Severozapaden, Bulgaria",
    "BE32": "Hainaut, Belgium",
    "PL52": "Opolskie, Poland",
    "PL92": "Mazowiecki regionalny, Poland",
    "RO21": "Nord-Est, Romania",
    "RO31": "Sud-Muntenia, Romania",
    "FRY5": "Mayotte, France",
    "ITC2": "Valle d'Aosta, Italy",
    "FRM0": "Corse, France",
    "NL34": "Zeeland, Netherlands",
    "PL22": "Śląskie, Poland",
    "FRY3": "Guyane, France",
    "PL71": "Łódzkie, Poland",
    "BE31": "Brabant Wallon, Belgium",
    "ES63": "Ceuta, Spain",
    "FRY4": "La Réunion, France",
}


# 1. Load annual indicators
df = pd.read_csv(
    "data/processed/annual_indicators.csv"
)


# 2. Select 2025 and remove missing accommodation values
data = df[
    (df["year"] == 2025) &
    (df["bed_places_per_1000"].notna())
].copy()


# 3. Identify the 10 highest and lowest regions
highest = data.nlargest(
    10, "bed_places_per_1000"
).copy()

lowest = data.nsmallest(
    10, "bed_places_per_1000"
).copy()


# 4. Combine the two groups
comparison = pd.concat(
    [highest, lowest]
).sort_values("bed_places_per_1000").copy()


# 5. Add readable regional names
comparison["region_name"] = (
    comparison["region_code"]
    .map(region_names)
    .fillna(comparison["region_code"])
)

highest["region_name"] = (
    highest["region_code"]
    .map(region_names)
    .fillna(highest["region_code"])
)

lowest["region_name"] = (
    lowest["region_code"]
    .map(region_names)
    .fillna(lowest["region_code"])
)


# 6. Create horizontal bar chart
plt.figure(figsize=(13, 9))

plt.barh(
    comparison["region_name"],
    comparison["bed_places_per_1000"]
)

plt.title(
    "Highest and Lowest Accommodation Capacity by Region (2025)",
    fontsize=15
)

plt.xlabel(
    "Bed places per 1,000 residents",
    fontsize=12
)

plt.ylabel(
    "NUTS 2 region",
    fontsize=12
)

plt.grid(
    axis="x",
    linestyle="--",
    alpha=0.5
)

plt.tight_layout()


# 7. Save chart
output_path = Path(
    "visualisations/accommodation_capacity_rankings.png"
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


# 8. Display highest accommodation capacity
print("\n========== HIGHEST ACCOMMODATION CAPACITY (2025) ==========")

print(
    highest[
        ["region_code", "region_name", "bed_places_per_1000"]
    ].to_string(index=False)
)


# 9. Display lowest accommodation capacity
print("\n========== LOWEST ACCOMMODATION CAPACITY (2025) ==========")

print(
    lowest[
        ["region_code", "region_name", "bed_places_per_1000"]
    ].to_string(index=False)
)


# 10. Display summary
print("\n========== SUMMARY ==========")

print(f"Regions available: {len(data)}")
print(f"Regions compared: {len(comparison)}")
print(f"Chart saved to: {output_path}")
