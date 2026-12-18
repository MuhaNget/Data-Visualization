
import pandas as pd

# Load the three prepared datasets
tourism = pd.read_csv("data/processed/tourism_annual_clean.csv")
population = pd.read_csv("data/processed/regional_population_clean.csv")
capacity = pd.read_csv("data/processed/accommodation_capacity_clean.csv")

KEYS = ["region_code", "year"]


def check_merge(left, right, left_name, right_name):
    print("\n" + "=" * 65)
    print(f"{left_name} vs {right_name}")
    print("=" * 65)

    # Count distinct matching keys
    left_keys = set(map(tuple, left[KEYS].drop_duplicates().values))
    right_keys = set(map(tuple, right[KEYS].drop_duplicates().values))

    matched = left_keys & right_keys
    left_unmatched = left_keys - right_keys
    right_unmatched = right_keys - left_keys

    print(f"{left_name} rows: {len(left)}")
    print(f"{right_name} rows: {len(right)}")
    print(f"Matching keys: {len(matched)}")
    print(f"{left_name} keys without a match: {len(left_unmatched)}")
    print(f"{right_name} keys without a match: {len(right_unmatched)}")

    print(f"\n{left_name} unmatched keys:")
    for key in sorted(left_unmatched):
        print(key)

    print(f"\n{right_name} unmatched keys:")
    for key in sorted(right_unmatched):
        print(key)


# Check the first merge
check_merge(
    tourism,
    population,
    "Annual tourism",
    "Regional population"
)

# Check the second merge
check_merge(
    tourism.merge(population, on=KEYS, how="inner"),
    capacity,
    "Tourism + population",
    "Accommodation capacity"
)


def summarise_unmatched(left, right, left_name, right_name):
    left_keys = set(map(tuple, left[KEYS].drop_duplicates().values))
    right_keys = set(map(tuple, right[KEYS].drop_duplicates().values))

    unmatched = left_keys - right_keys

    df = pd.DataFrame(
        list(unmatched),
        columns=KEYS
    )

    if df.empty:
        print(f"\nNo unmatched keys: {left_name}")
        return

    df["country"] = df["region_code"].str[:2]

    print(f"\nUnmatched {left_name} keys by country:")
    print(df.groupby("country").size().to_string())

    print(f"\nUnmatched {left_name} keys by year:")
    print(df.groupby("year").size().to_string())


summarise_unmatched(
    tourism,
    population,
    "Annual tourism",
    "Regional population"
)

summarise_unmatched(
    population,
    tourism,
    "Regional population",
    "Annual tourism"
)

summarise_unmatched(
    tourism.merge(population, on=KEYS, how="inner"),
    capacity,
    "Tourism + population",
    "Accommodation capacity"
)
