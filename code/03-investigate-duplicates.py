
import pandas as pd
from pathlib import Path

raw_dir = Path(__file__).resolve().parent.parent / "data" / "raw"

files = sorted(raw_dir.glob("*.csv"))

for file in files:
    df = pd.read_csv(file, low_memory=False)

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

    duplicate_groups = (
        df.groupby(key_columns, dropna=False)
        .size()
        .reset_index(name="row_count")
    )

    duplicate_groups = duplicate_groups[
        duplicate_groups["row_count"] > 1
    ]

    print("\n" + "=" * 65)
    print(f"DATASET: {file.name}")
    print("=" * 65)

    print("Number of duplicate groups:", len(duplicate_groups))
    print(
        "Total rows involved:",
        duplicate_groups["row_count"].sum()
    )

    if not duplicate_groups.empty:
        print("\nFirst 10 duplicate groups:")
        print(duplicate_groups.head(10).to_string(index=False))
