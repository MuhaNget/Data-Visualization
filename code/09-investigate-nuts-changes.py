import pandas as pd

file_path = "data/raw/tourism_monthly_sdmx.csv"

df = pd.read_csv(file_path, low_memory=False)

countries = ["NL", "PT", "CY"]

filtered = df[
    (df["c_resid"] == "TOTAL") &
    (df["unit"] == "NR") &
    (df["month"].str.startswith("M")) &
    (df["TIME_PERIOD"].between(2020, 2025)) &
    (df["geo"].str[:2].isin(countries)) &
    (df["geo"].str.len() == 4)
].copy()

summary = (
    filtered.groupby(["TIME_PERIOD", "geo"])
    ["OBS_VALUE"]
    .count()
    .reset_index(name="monthly_observations")
)

for country in countries:
    print(f"\n{'=' * 50}")
    print(f"COUNTRY: {country}")
    print("=" * 50)

    country_data = summary[
        summary["geo"].str.startswith(country)
    ]

    print(country_data.to_string(index=False))
