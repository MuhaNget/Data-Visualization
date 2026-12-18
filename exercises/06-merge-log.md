# Exercise 6 · Merge different datasets

**Project:** Tourism Pressure Across European Regions

## 1. The datasets and the key

I merged three prepared Eurostat datasets to create a regional annual dataset containing tourism activity, population and accommodation capacity.

| Dataset                | File in my repository                             |  Rows | Columns |
| ---------------------- | ------------------------------------------------- | ----: | ------- |
| Annual tourism         | `data/processed/tourism_annual_clean.csv`         | 2,897 | 3       |
| Regional population    | `data/processed/regional_population_clean.csv`    | 2,995 | 3       |
| Accommodation capacity | `data/processed/accommodation_capacity_clean.csv` | 2,819 | 3       |

**Key:** `region_code` and `year` (the combination of the regional code and reference year).

**How I merged.** I used Python and Pandas. Initially, I used `region_code` and `year` to conduct an inner join between yearly tourism and regional population. Only region-year combinations that were present in both databases were kept. I then carried out a left join with accommodation capacity, retaining every record from the tourism-population dataset and, if available, adding the matching bed-place data.

The original prepared datasets were not modified. The merged output was saved as `data/processed/annual_regional_dataset.csv`.

## 2. The counts after the merge

| Check                                                        | Result |
| ------------------------------------------------------------ | ------ |
| Annual tourism records                                       | 2,897  |
| Regional population records                                  | 2,995  |
| Matching tourism-population keys                             | 2,786  |
| Tourism keys without population match                        | 111    |
| Population keys without tourism match                        | 209    |
| Tourism-population records retained                          | 2,786  |
| Matching accommodation-capacity keys                         | 2,704  |
| Records without accommodation-capacity match                 | 82     |
| Accommodation-capacity keys without tourism-population match | 115    |
| Final merged records                                         | 2,786  |
| Missing bed-place values in final dataset                    | 92     |

The 92 missing bed-place values consist of 82 records without a matching accommodation-capacity key and 10 records where a matching key exists but the bed-place value is missing.

The unmatched keys were examined by regional code and year. They were not all isolated cases: several were concentrated in particular countries and reference years. For example, unmatched tourism-population records for accommodation capacity were particularly concentrated in 2020 and 2017.

The unmatched regional codes were inspected rather than automatically changed. The complete lists are available in the output of `code/29-check-merge-quality.py`.

## 3. The corrections

| What                         | Where                                        | Reason                                                                                                                                     |
| ---------------------------- | -------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------ |
| No regional-code corrections | No changes made to the prepared source files | No incorrect regional code was confirmed through the checks performed.                                                                     |
| No year corrections          | No changes made                              | No incorrect year value was confirmed.                                                                                                     |
| Missing bed-place values     | `data/processed/annual_regional_dataset.csv` | Missing values were retained rather than replaced with zero or estimated values because no reliable replacement information was available. |

No corrections were applied because the unmatched records could reflect differences in geographical coverage, regional classifications or data availability rather than incorrectly written keys. Changing codes without confirming that they represent the same geographical unit could produce misleading matches.

## 4. The counts again, after the corrections

No corrections were necessary, so the results remained unchanged.

| Check                                                        | Result after corrections |
| ------------------------------------------------------------ | -----------------------: |
| Matching tourism-population keys                             |                    2,786 |
| Tourism keys without population match                        |                      111 |
| Population keys without tourism match                        |                      209 |
| Matching accommodation-capacity keys                         |                    2,704 |
| Records without accommodation-capacity match                 |                       82 |
| Accommodation-capacity keys without tourism-population match |                      115 |
| Final merged records                                         |                    2,786 |
| Missing bed-place values                                     |                       92 |

I also reconstructed the merge independently and compared it with the existing merged file. Both contained 2,786 rows, the same region-year keys and the same row count.

## Why it matters

The merge combines tourism activity with regional population and accommodation capacity, allowing the calculation of tourism intensity and accommodation-related indicators.

The checks showed that not every region-year combination was available in all three datasets. In particular, 82 records in the tourism-population dataset had no matching accommodation-capacity record, while another 10 had missing bed-place values despite a matching key.

These missing values were retained rather than treated as zero. Consequently, indicators that require accommodation capacity are calculated only where the necessary information is available.

The unmatched regional codes and differences in yearly coverage also demonstrate why geographical and temporal comparability must be considered when analysing European regions.

## Files

**Before the merge:**

- `data/processed/tourism_annual_clean.csv`
- `data/processed/regional_population_clean.csv`
- `data/processed/accommodation_capacity_clean.csv`

**After the merge:**

- `data/processed/annual_regional_dataset.csv` — 2,786 rows.

**Diagnostic scripts:**

- `code/29-check-merge-quality.py`
- `code/30-investigate-capacity-missing.py`
- `code/15-merge-annual-datasets.py`

The merged dataset is the integrated dataset used for the subsequent annual indicator calculations and analysis.
