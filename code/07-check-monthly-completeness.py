import pandas as pd

file_path = "data/raw/tourism_monthly_sdmx.csv"

df = pd.read_csv(file_path, low_memory=False)

eu27 = [
    "AT", "BE", "BG", "CY", "CZ", "DE", "DK",
    "EE", "ES", "FI", "FR", "GR", "HR", "HU",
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

# Count available months for each region and year
coverage = (
    filtered.groupby(["geo", "TIME_PERIOD"])["month"]
    .nunique()
    .reset_index(name="months_available")
)

print("MONTHLY COVERAGE SUMMARY")
print(coverage["months_available"].value_counts().sort_index())

print("\nREGIONS WITH INCOMPLETE MONTHLY COVERAGE")
incomplete = coverage[coverage["months_available"] != 12]

print(incomplete.to_string(index=False))

print("\nNUMBER OF REGIONS:")
print(coverage["geo"].nunique())

print("\nNUMBER OF REGION-YEAR COMBINATIONS:")
print(len(coverage))
