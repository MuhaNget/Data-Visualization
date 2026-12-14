import pandas as pd

file_path = "data/raw/tourism_monthly_sdmx.csv"

df = pd.read_csv(file_path)

print("TOTAL ROWS:", len(df))

dimensions = [
    "freq",
    "c_resid",
    "nace_r2",
    "month",
    "unit",
]

for column in dimensions:
    print(f"\n{column} values:")
    print(df[column].value_counts().to_string())

print("\nTIME PERIODS:")
print(sorted(df["TIME_PERIOD"].unique()))

print("\nGEO CODE LENGTHS:")
print(df["geo"].astype(str).str.len().value_counts().sort_index())

print("\nFIRST 50 GEO CODES:")
print(df["geo"].drop_duplicates().head(50).to_list())

print("\nNORD-EST SEARCH:")
print(
    df[df["geo"].str.contains("Nord-Est", case=False, na=False)]
    ["geo"].unique()
)
