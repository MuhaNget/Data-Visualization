import pandas as pd

df = pd.read_csv(
    "data/raw/regional_population_sdmx.csv",
    low_memory=False
)

eu27 = [
    "AT", "BE", "BG", "CY", "CZ", "DE", "DK",
    "EE", "ES", "FI", "FR", "EL", "HR", "HU",
    "IE", "IT", "LT", "LU", "LV", "MT", "NL",
    "PL", "PT", "RO", "SE", "SI", "SK"
]

print("ORIGINAL DATA")
print(f"Total observations: {len(df):,}")

conditions = {
    "Annual frequency": df["freq"] == "A",
    "Number unit": df["unit"] == "NR",
    "Total age category": df["age"] == "TOTAL",
    "Total sex category": df["sex"] == "T",
    "Years 2014–2025": df["TIME_PERIOD"].between(2014, 2025),
    "EU-27 geographical codes": df["geo"].str[:2].isin(eu27),
    "NUTS 2 regional codes": df["geo"].str.len() == 4
}

remaining = df.copy()

print("\nFILTERING RESULTS")

for name, condition in conditions.items():
    before = len(remaining)
    remaining = remaining[condition.loc[remaining.index]]
    after = len(remaining)

    print(f"\n{name}")
    print(f"Before: {before:,}")
    print(f"After: {after:,}")
    print(f"Excluded at this step: {before - after:,}")

print("\nFINAL RESULTS")
print(f"Original observations: {len(df):,}")
print(f"Retained observations: {len(remaining):,}")
print(f"Total excluded: {len(df) - len(remaining):,}")

print("\nDUPLICATE CHECK")
print("Exact duplicate rows:", remaining.duplicated().sum())
print(
    "Duplicate region-year combinations:",
    remaining.duplicated(
        subset=["geo", "TIME_PERIOD"]
    ).sum()
)

print("\nMISSING VALUES")
print(
    remaining[
        ["geo", "TIME_PERIOD", "OBS_VALUE", "OBS_FLAG"]
    ].isna().sum()
)
