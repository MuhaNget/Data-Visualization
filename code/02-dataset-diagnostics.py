
import pandas as pd
from pathlib import Path

raw_dir = Path(__file__).resolve().parent.parent / "data" / "raw"

for file in sorted(raw_dir.glob("*.csv")):
    df = pd.read_csv(file, low_memory=False)

    print("\n" + "=" * 65)
    print(f"DATASET: {file.name}")
    print("=" * 65)

    # Eurostat dataset identifier
    print("\nDATAFLOW:")
    print(df["DATAFLOW"].value_counts(dropna=False).to_string())

    # Time coverage
    print("\nTIME COVERAGE:")
    print("Minimum:", df["TIME_PERIOD"].min())
    print("Maximum:", df["TIME_PERIOD"].max())
    print("Distinct periods:", sorted(df["TIME_PERIOD"].unique()))

    # Geographical coverage
    print("\nGEOGRAPHICAL COVERAGE:")
    print("Number of geographical areas:", df["geo"].nunique())

    # Observation values
    print("\nOBS_VALUE:")
    print("Missing:", df["OBS_VALUE"].isna().sum())
    print("Available:", df["OBS_VALUE"].notna().sum())

    # Potential duplicate observations
    dimension_columns = [
        col for col in df.columns
        if col not in [
            "DATAFLOW", "LAST UPDATE", "OBS_VALUE",
            "OBS_FLAG", "CONF_STATUS"
        ]
    ]

    duplicates = df.duplicated(
        subset=dimension_columns,
        keep=False
    ).sum()

    print("\nPOTENTIAL DUPLICATES:")
    print(duplicates)

    # Detailed dimension counts
    print("\nDIMENSION COUNTS:")

    for col in dimension_columns:
        print(f"\n{col}:")
        print(df[col].value_counts(dropna=False).head(20).to_string())
