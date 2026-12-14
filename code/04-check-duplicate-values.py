
import pandas as pd
from pathlib import Path

raw_dir = Path(__file__).resolve().parent.parent / "data" / "raw"

files_to_check = [
    "accommodation_capacity.csv",
    "regional_population.csv",
    "tourism_monthly.csv"
]

for filename in files_to_check:
    file_path = raw_dir / filename
    df = pd.read_csv(file_path, low_memory=False)

    key_columns = [
        col for col in df.columns
        if col not in [
            "DATAFLOW",
            "LAST UPDATE",
            "OBS_VALUE",
            "OBS_FLAG",
            "CONF_STATUS"
        ]
    ]

    duplicated = df[
        df.duplicated(subset=key_columns, keep=False)
    ].copy()

    print("\n" + "=" * 70)
    print(f"DATASET: {filename}")
    print("=" * 70)

    if duplicated.empty:
        print("No duplicate groups found.")
        continue

    for key, group in duplicated.groupby(
        key_columns,
        dropna=False,
        sort=False
    ):
        print("\nGeographical area:", group["geo"].iloc[0])
        print("Period:", group["TIME_PERIOD"].iloc[0])

        print("Number of rows:", len(group))
        print("Distinct OBS_VALUE:", group["OBS_VALUE"].nunique())
        print("Distinct OBS_FLAG:", group["OBS_FLAG"].nunique(dropna=False))
        print("Distinct CONF_STATUS:",
              group["CONF_STATUS"].nunique(dropna=False))

        print("\nObservation values:")
        print(group[
            ["OBS_VALUE", "OBS_FLAG", "CONF_STATUS", "LAST UPDATE"]
        ].to_string(index=False))
