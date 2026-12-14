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
    (df["geo"].str.len() == 3)
].copy()

# Check Netherlands, Portugal and Cyprus
countries = ["NL", "PT", "CY"]

for country in countries:
    country_data = filtered[
        filtered["geo"].str.startswith(country)
    ]

    print(f"\nCOUNTRY: {country}")

    print(
        country_data.groupby("TIME_PERIOD")["geo"]
        .nunique()
    )

    print("\nAvailable NUTS 1 codes:")
    print(
        country_data.groupby("TIME_PERIOD")["geo"]
        .unique()
        .to_string()
    )
