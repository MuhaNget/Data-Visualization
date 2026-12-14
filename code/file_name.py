import csv
from pathlib import Path


raw_dir = Path(__file__).resolve().parent.parent / "data" / "raw"
csv_files = sorted(raw_dir.glob("*.csv"))

if not csv_files:
    raise FileNotFoundError(f"No CSV files found in {raw_dir}")

for csv_file in csv_files:
    with csv_file.open(newline="", encoding="utf-8-sig") as file:
        column_names = next(csv.reader(file), [])

    print(f"{csv_file.name}: {', '.join(column_names)}")
