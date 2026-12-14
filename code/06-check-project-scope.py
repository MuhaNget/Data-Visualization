import pandas as pd

file_path = "data/raw/tourism_monthly_sdmx.csv"

df = pd.read_csv(file_path, low_memory=False)

# EU-27 country codes
eu27 = [
    "AT", "BE", "BG", "CY", "CZ", "DE", "DK",
    "EE", "ES", "FI", "FR", "GR", "HR", "HU",
    "IE", "IT", "LT", "LU", "LV", "MT", "NL",
    "PL", "PT", "RO", "SE", "SI", "SK"
]

# Select the intended tourism measure and categories
filtered = df[
    (df["c_resid"] == "TOTAL") &
    (df["unit"] == "NR") &
    (df["month"].isin([
        "M01", "M02", "M03", "M04",
        "M05", "M06", "M07", "M08",
        "M09", "M10", "M11", "M12"
    ])) &
    (df["TIME_PERIOD"].between(2020, 2025)) &
    (df["geo"].str[:2].isin(eu27)) &
    (df["geo"].str.len() == 4)
]

print("TOTAL MATCHING ROWS:", len(filtered))

print("\nNUMBER OF DISTINCT GEO CODES:")
print(filtered["geo"].nunique())

print("\nGEO CODES:")
print(sorted(filtered["geo"].unique()))

print("\nOBSERVATIONS PER YEAR:")
print(filtered["TIME_PERIOD"].value_counts().sort_index())

print("\nOBSERVATIONS PER MONTH:")
print(filtered["month"].value_counts().sort_index())
