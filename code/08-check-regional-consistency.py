import pandas as pd

file_path = "data/raw/tourism_monthly_sdmx.csv"

df = pd.read_csv(file_path, low_memory=False)

eu27 = [
    "AT", "BE", "BG", "CY", "CZ", "DE", "DK",
    "EE", "ES", "FI", "FR", "EL", "HR", "HU",
    "IE", "IT", "LT", "LU", "LV", "MT", "NL",
    "PL", "PT", "RO", "SE", "SI", "SK"
]

filtered = df[
    (df["c_resid"] == "TOTAL") &
    (df["unit"] == "NR") &
    (df["month"].str.startswith("M")) &
    (df["TIME_PERIOD"].between(2020, 2025)) &
    (df["geo"].str[:2].isin(eu27)) &
    (df["geo"].str.len() == 4)
].copy()

# Count distinct regions in each year
regions_per_year = (
    filtered.groupby("TIME_PERIOD")["geo"]
    .nunique()
)

print("NUMBER OF REGIONS PER YEAR:")
print(regions_per_year)

# Compare the geographical codes across years
regions_by_year = {
    year: set(group["geo"].unique())
    for year, group in filtered.groupby("TIME_PERIOD")
}

common_regions = set.intersection(*regions_by_year.values())

print("\nREGIONS PRESENT IN ALL SIX YEARS:")
print(len(common_regions))

print("\nREGIONS NOT PRESENT IN ALL SIX YEARS:")

all_regions = set.union(*regions_by_year.values())

for year, regions in regions_by_year.items():
    missing = all_regions - regions
    print(f"{year}: {len(missing)} missing codes")
    if missing:
        print(sorted(missing))
