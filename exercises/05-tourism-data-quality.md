# Exercise 5 · How the publishers of my data judge its quality

**Project:** Tourism Pressure Across European Regions

**My question:** How does tourism pressure vary across EU-27 regions, and how have tourism intensity and seasonality evolved between 2014 and 2025?

**My data:** (1) Annual and monthly tourist nights and accommodation capacity at regional level; (2) regional population figures used to calculate tourism intensity and accommodation capacity per 1,000 residents.

## 1. The sets I found

**Set A.** _Occupancy of tourist accommodation establishments (tour_occ)_, published by Eurostat.

Where: https://ec.europa.eu/eurostat/cache/metadata/en/tour_occ_esms.htm

For which data: Annual and monthly tourist nights and accommodation capacity, including bed places, used in this project.

**Set B.** _Population (national level) (demo_pop)_, published by the European Commission (including Eurostat).

Where: https://ec.europa.eu/eurostat/cache/metadata/en/demo_pop_esms.htm

For which data: Population statistics, including regional population at NUTS 2 level, used as the denominator in my tourism intensity calculations.

## 2. The comparison

|                                                        | Set A: Tourism statistics                                                                                                                                                                                                                         | Set B: Population statistics                                                                                                                                                                                                                      |
| ------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **What it checks**                                     | Completeness, accuracy, timeliness, consistency and geographical and temporal comparability of tourism statistics.                                                                                                                                | Completeness, population definitions, geographical and temporal comparability, and revisions to population figures.                                                                                                                               |
| **How**                                                | National statistical authorities collect data using surveys or registers. Eurostat validates submitted data, checks completeness and internal consistency, examines revisions and unusual changes, and compares annual with monthly observations. | National statistical institutes transmit population figures based on census-adjusted estimates or population registers. Eurostat documents the population definitions used by countries, monitors revisions and identifies breaks in time series. |
| **What it says it does not check or cannot guarantee** | Smaller accommodation establishments may be missing from national registers. National collection thresholds can affect geographical comparability. The statistics do not represent all tourism activity.                                          | Overall accuracy is listed as not available. Completeness depends on information supplied by national statistical institutes. Countries may use usually resident, legal resident or registered resident population, affecting comparability.      |

## 3. My choice

Set A is the most directly relevant to my main research question because tourism nights are the main measure used to calculate tourism intensity and seasonality. Its quality assessment explains how the tourism observations are collected and validated, while identifying undercoverage and geographical comparability as important limitations. Set B is also essential because population is the denominator used in my regional indicators.

**What it tells me about the limits of my data, compared with Exercise 4.**

In Exercise 4, I checked missing values, duplicate records, regional coverage and consistency across the datasets. I found 92 missing accommodation-capacity values in the merged annual dataset and differences in the number of available regions across years. Eurostat's tourism metadata adds that some smaller accommodation establishments may not be included in national registers. Therefore, the recorded tourist nights and accommodation capacity may not represent the full accommodation sector.

The population metadata adds another limitation: countries do not all use exactly the same population definition, and population figures may be revised following censuses or methodological changes. This matters because differences in the population denominator can affect regional tourism-intensity comparisons.

Lastly, geographical and temporal comparability difficulties are highlighted in both metadata records. These highlight the necessity of carefully handling modifications to NUTS boundaries and regional coverage when doing trend analysis.

**Conclusion:** While the publishers' evaluations clarify constraints in the collection, definition, and comparison of the underlying statistics, my own checks determine the structural quality of the downloaded and processed files. To determine whether the data is appropriate for my study issue, both viewpoints are required.
