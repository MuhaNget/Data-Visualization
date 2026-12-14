
import pandas as pd
from pathlib import Path

raw_dir = Path(__file__).resolve().parent.parent / "data" / "raw"

csv_files = sorted(raw_dir.glob("*.csv"))

if not csv_files:
    raise FileNotFoundError(f"No CSV files found in {raw_dir}")

for csv_file in csv_files:
    print("\n" + "=" * 70)
    print(f"DATASET: {csv_file.name}")
    print("=" * 70)

    df = pd.read_csv(csv_file, low_memory=False)

    print(f"\nNumber of rows: {len(df):,}")
    print(f"Number of columns: {len(df.columns)}")

    print("\nColumn data types:")
    print(df.dtypes.to_string())

    # Inspect the available dimension values
    dimensions = [
        col for col in df.columns
        if col not in [
            "DATAFLOW",
            "LAST UPDATE",
            "OBS_VALUE",
            "OBS_FLAG",
            "CONF_STATUS"
        ]
    ]

    print("\nAVAILABLE DIMENSION VALUES")

    for col in dimensions:
        values = df[col].dropna().unique()

        print(f"\n{col}")
        print(f"Number of distinct values: {len(values)}")

        # Display all values for smaller dimensions.
        # For larger dimensions, display only the first 20.
        if len(values) <= 30:
            print(sorted(map(str, values)))
        else:
            print(sorted(map(str, values))[:20])
            print("... more values not displayed")

    print("\nOBSERVATION QUALITY")
    for col in ["OBS_FLAG", "CONF_STATUS"]:
        if col in df.columns:
            print(f"\n{col}:")
            print(df[col].value_counts(dropna=False).head(15).to_string())
