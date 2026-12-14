# Exercise 4 — Quality Assessment and Cleaning of Data

**Project:** Tourism Pressure Across European Regions  
**Course:** Data Visualization  
**Academic year:** 2026/2027

## 1. Cleaning Plan

### 1.1 Research question

How does tourism pressure vary across EU-27 regions, and how have tourism intensity and seasonality evolved between 2014 and 2025?

The project uses four Eurostat datasets:

- Monthly regional tourism nights.
- Annual regional tourism nights.
- Regional population.
- Regional accommodation capacity.

### 1.2 Data quality assessment and cleaning priorities

The following quality aspects were considered during data preparation.

| Potential problem                   | Assessment or cleaning task                                                                                | Priority |
| ----------------------------------- | ---------------------------------------------------------------------------------------------------------- | -------- |
| Irrelevant observations             | Select the required categories, units, years and geographical areas.                                       | High     |
| Inconsistent data types and formats | Check the formats of regional codes, years and numerical values.                                           | High     |
| Missing values                      | Identify missing observations and distinguish missing records from missing values within existing records. | High     |
| Geographical consistency            | Check EU-27 membership and NUTS 2 regional codes across datasets.                                          | High     |
| Time coverage                       | Check the available years and completeness of monthly observations.                                        | High     |
| Duplicate observations              | Check exact duplicates and repeated region-year or region-year-month combinations.                         | Last     |

**Timing note:** This plan documents the quality criteria considered during the preparation process. Some transformations had already been performed before this report was written. Therefore, this is a retrospective documentation of the plan, not a claim that the plan was recorded before all cleaning operations.

## 2. Cleaning Log

The original SDMX files were retained in `data/raw/`. Prepared datasets were saved separately in `data/processed/`.

### 2.1 Monthly tourism

**Original:** `data/raw/tourism_monthly_sdmx.csv`  
**Prepared:** `data/processed/tourism_monthly_clean.csv`

| Filtering criterion          | Observations excluded |
| ---------------------------- | --------------------: |
| Residence category not TOTAL |               391,694 |
| Unit not NR                  |               154,277 |
| Month not M01–M12            |                 3,207 |
| Outside 2020–2025            |                     0 |
| Outside EU-27                |                 3,600 |
| Not a NUTS 2 code            |                17,304 |
| **Total excluded**           |           **570,082** |

- Original observations: 587,590.
- Retained observations: 17,508.
- Exact duplicate rows: 0.
- Duplicate region-year-month combinations: 0.
- Missing tourism values: 0.
- Missing observation flags: 17,508.

Five relevant columns were retained and renamed: regional code, year, month code, tourism nights and observation flag.

**Additional check:** All 1,459 region-year combinations used for seasonality had exactly 12 monthly observations. No incomplete combinations were found.

### 2.2 Annual tourism

**Original:** `data/raw/tourism_annual_sdmx.csv`  
**Prepared:** `data/processed/tourism_annual_clean.csv`

| Filtering criterion          | Observations excluded |
| ---------------------------- | --------------------: |
| Annual frequency             |                     0 |
| Residence category not TOTAL |                 6,820 |
| Unit not NR                  |                     0 |
| Activity not I551-I553       |                     0 |
| Outside 2014–2025            |                     0 |
| Outside EU-27                |                   577 |
| Not a NUTS 2 code            |                     0 |
| **Total excluded**           |             **7,397** |

- Original observations: 10,294.
- Retained observations: 2,897.
- Exact duplicate rows: 0.
- Duplicate region-year combinations: 0.
- Missing tourism values: 0.
- Missing observation flags: 2,779.

Four relevant columns were retained and renamed.

### 2.3 Accommodation capacity

**Original:** `data/raw/accommodation_capacity_sdmx.csv`  
**Prepared:** `data/processed/accommodation_capacity_clean.csv`

| Filtering criterion    | Observations excluded |
| ---------------------- | --------------------: |
| Annual frequency       |                     0 |
| Not bed places (BEDPL) |               152,328 |
| Unit not NR            |                59,185 |
| Activity not I551-I553 |                51,435 |
| Outside 2014–2025      |                 7,267 |
| Outside EU-27          |                   799 |
| Not a NUTS 2 code      |                 2,219 |
| **Total excluded**     |           **273,233** |

- Original observations: 276,052.
- Retained observations: 2,819.
- Exact duplicate rows: 0.
- Duplicate region-year combinations: 0.
- Missing bed-place values: 10.
- Missing observation flags: 2,806.

The 10 missing bed-place values were retained. No values were replaced with zero.

### 2.4 Regional population

**Original:** `data/raw/regional_population_sdmx.csv`  
**Prepared:** `data/processed/regional_population_clean.csv`

- Original observations: 3,756.
- Retained observations: 2,995.
- Observations excluded: 761.
- Distinct regions: 252.
- Years: 2014–2025.
- Missing population values: 0.

The detailed sequential filtering counts and duplicate-check results were not included in the verification output available for this report.

### 2.5 Annual merged dataset

**File:** `data/processed/annual_regional_dataset.csv`

The annual tourism, population and accommodation datasets were combined using regional codes and years.

- Total observations: 2,786.
- Distinct regions: 250.
- Years: 2014–2025.
- Missing tourism values: 0.
- Missing population values: 0.
- Missing bed-place values: 92.
- Exact duplicate rows: 0.
- Duplicate region-year combinations: 0.

The 92 missing bed-place values were retained rather than replaced with zero or used to remove otherwise valid observations.

### 2.6 Annual indicators

**File:** `data/processed/annual_indicators.csv`

The following indicators were calculated:

- Tourism intensity.
- Bed places per 1,000 residents.
- Nights per bed place.

Quality checks:

- Total observations: 2,786.
- Missing tourism intensity values: 0.
- Missing bed places per 1,000 residents: 92.
- Missing nights per bed place: 92.
- Exact duplicate rows: 0.
- Duplicate region-year combinations: 0.

The missing accommodation-related indicators correspond to the missing bed-place observations.

### 2.7 Regional seasonality

**File:** `data/processed/regional_seasonality.csv`

Seasonality was calculated from the two busiest months relative to annual tourism nights.

Quality checks:

- Total observations: 1,459.
- Distinct regions: 249.
- Years: 2020–2025.
- Missing values: 0.
- Exact duplicate rows: 0.
- Duplicate region-year combinations: 0.

The monthly completeness check confirmed that all 1,459 region-year combinations contained 12 months.

## 3. Before and After

### 3.1 Dataset size comparison

| Dataset                | Original observations | Prepared observations | Excluded |
| ---------------------- | --------------------: | --------------------: | -------: |
| Monthly tourism        |               587,590 |                17,508 |  570,082 |
| Annual tourism         |                10,294 |                 2,897 |    7,397 |
| Accommodation capacity |               276,052 |                 2,819 |  273,233 |
| Regional population    |                 3,756 |                 2,995 |      761 |

### 3.2 Repository file locations

**Original datasets**

`data/raw/`

- `tourism_monthly_sdmx.csv`
- `tourism_annual_sdmx.csv`
- `regional_population_sdmx.csv`
- `accommodation_capacity_sdmx.csv`

**Prepared datasets**

`data/processed/`

- `tourism_monthly_clean.csv`
- `tourism_annual_clean.csv`
- `regional_population_clean.csv`
- `accommodation_capacity_clean.csv`
- `annual_regional_dataset.csv`
- `annual_indicators.csv`
- `regional_seasonality.csv`

### 3.3 Changes in the prepared data

The filtering operations reduced the original datasets to the observations required by the research questions.

The prepared datasets were then used to construct the annual regional dataset and calculate the tourism indicators.

The 92 missing accommodation observations were retained, resulting in missing values in the two indicators that depend on accommodation capacity.

No duplicate records were removed because the duplicate checks found no exact duplicates or repeated region-year combinations in the checked prepared datasets.

## 4. Limits of the Data

### 4.1 Uneven geographical coverage

The number of regions represented varies across years. The annual merged dataset contains between 200 and 246 observations per year. Consequently, the geographical coverage is not constant throughout the study period.

### 4.2 Missing accommodation data

The annual merged dataset contains 92 missing bed-place observations. Some region-year combinations have no matching accommodation record, while other records contain missing bed-place values.

These missing observations are not interpreted as zero accommodation capacity.

### 4.3 Regional classification changes

NUTS codes and regional boundaries may change over time. Such changes can affect geographical comparability between years and should be considered when interpreting long-term regional trends.

### 4.4 Tourism measurement limitations

The tourism accommodation statistics represent recorded overnight stays in the selected accommodation categories. They do not necessarily capture all tourism activity, including day visitors and all forms of private accommodation.

### 4.5 Observation flags

The monthly tourism dataset has missing observation flags in all 17,508 retained rows. The annual tourism and accommodation datasets also contain missing observation flags. These flags are metadata fields and should not be confused with missing tourism-night or bed-place values.

### 4.6 Indicator limitations

Tourism intensity and accommodation capacity indicators describe selected aspects of tourism pressure. They do not directly measure the full environmental, social or economic impacts of tourism.

### 4.7 Data coverage and time periods

Annual tourism and population cover 2014–2025, while monthly tourism and seasonality cover 2020–2025. Therefore, the seasonality analysis covers a shorter period than the annual tourism analysis.

### 4.8 Versioning and reproducibility

The original raw files were retained separately from the prepared datasets. The preparation scripts are stored in the repository under `code/`.
