# Tourism Pressure Across European Regions

**A regional analysis of tourism intensity, seasonality and accommodation capacity in EU regions (2014–2025).**

## 1. Project Overview

Tourism is an important economic activity across Europe, but its effects are not distributed equally across regions or throughout the year. Some regions receive substantially more tourists relative to their resident population, while others experience strong seasonal concentrations of tourism activity.

This project investigates how tourism pressure varies across European Union regions. It examines tourism intensity, seasonal patterns and accommodation capacity using regional statistical data published by Eurostat.

The analysis focuses on EU-27 NUTS 2 regions, using annual data covering 2014–2025 and monthly tourism data covering 2020–2025, depending on indicator availability.

The project is developed as an individual academic project for the Data Visualization course at the University of Milano-Bicocca.

## 2. Research Questions

The main research question is:

**How does tourism pressure vary across EU-27 regions, and how have tourism intensity and seasonality evolved between 2014 and 2025?**

The analysis is guided by the following supporting questions:

1. Which European regions experience the highest tourism intensity relative to their resident population?
2. How does tourism seasonality differ across European regions?
3. How have regional tourism intensity and seasonality changed over time?
4. How does accommodation capacity relate to tourism intensity across regions?

## 3. Project Objectives

The objectives are to:

- Collect and integrate regional tourism, population and accommodation statistics.
- Examine differences in tourism intensity across European regions.
- Measure the concentration of tourism activity during the busiest months.
- Explore the relationship between tourism intensity and accommodation capacity.
- Identify geographical and temporal patterns through maps, charts and comparative visualisations.
- Communicate the results through a coherent visual data story.

## 4. Data Sources

The project uses datasets from **Eurostat**, the statistical office of the European Union.

| Dataset                | Eurostat dataset code        | Purpose                                  |
| ---------------------- | ---------------------------- | ---------------------------------------- |
| Annual tourism nights  | `tour_occ_nin2` / `tgs00111` | Annual regional tourism activity         |
| Monthly tourism nights | `tour_occ_nin2m`             | Monthly tourism activity and seasonality |
| Regional population    | `demo_r_d2jan`               | Regional resident population             |
| Accommodation capacity | `tour_cap_nuts2`             | Number of available bed places           |

Regional geographical boundaries are obtained from Eurostat's GISCO geographical database, using the NUTS 2024 boundaries.

**Geographical scope:** EU-27 countries, with the analysis focused on NUTS 2 regional units.

**Time coverage:**

- Annual tourism, population and accommodation indicators: 2014–2025, subject to availability.
- Monthly tourism observations: 2020–2025.

The original datasets are stored in `data/raw/`, while prepared datasets are stored in `data/processed/`.

Detailed source references, dataset documentation and applicable licences should be consulted in the project documentation.

## 5. Methodology

The project follows a data acquisition, preparation, integration, analysis and visualisation workflow.

### Data preparation

The original Eurostat datasets are filtered to retain the relevant geographical areas, time periods, statistical dimensions and tourism indicators.

The preparation process includes:

- Selecting the relevant EU-27 regional observations.
- Filtering tourism statistics to the required accommodation and residence categories.
- Selecting the appropriate population and accommodation measures.
- Checking missing values, duplicate records and regional coverage.
- Integrating the prepared datasets using regional codes and years.

Original source files are preserved separately from the processed datasets.

### Derived indicators

Three main indicators are used to examine different aspects of tourism pressure.

**1. Tourism intensity**

Measures annual tourist nights relative to the resident population.

\[
\text{Tourism Intensity} =
\frac{\text{Annual Tourist Nights}}{\text{Resident Population}}
\times 1,000
\]

**2. Tourism seasonality**

Measures the share of annual tourist nights concentrated in the two busiest months of each region and year.

\[
\text{Seasonality} =
\frac{\text{Tourist Nights in Two Busiest Months}}
{\text{Annual Tourist Nights}}
\times 100
\]

**3. Accommodation capacity per 1,000 residents**

Measures the number of available accommodation bed places relative to the resident population.

\[
\text{Bed Places per 1,000 Residents} =
\frac{\text{Available Bed Places}}{\text{Resident Population}}
\times 1,000
\]

An additional measure, nights per bed place, is calculated to examine the relationship between annual tourism activity and accommodation capacity. It should not be interpreted as an official accommodation occupancy rate.

## 6. Visualisation and Analysis

Python and Matplotlib are used for data exploration, analysis and visualisation.

The project includes visualisations designed to examine:

- Differences in tourism intensity across regions.
- Changes in tourism intensity over time.
- Regional differences in tourism seasonality.
- Changes in seasonality over time.
- Differences in accommodation capacity.
- The relationship between tourism intensity and accommodation capacity.
- The geographical distribution of tourism intensity across Europe.

The European regional map uses NUTS 2024 geographical boundaries.

Additional visualisation tools will be documented as they are incorporated into the final project.

## 7. Repository Structure

```text
Data-Visualization/
│
├── data/
│   ├── raw/                 # Original downloaded datasets
│   └── processed/           # Prepared and integrated datasets
│
├── code/                    # Python scripts for preparation,
│                            # analysis and visualisation
│
├── visualisations/          # Generated charts and maps
│
├── exercises/               # Course exercises and documentation
│
├── ai-conversations/         # Ai used chat
│
├── requirements.txt         # Python dependencies
│
├── .gitignore
│
└── README.md
```

Some large source datasets are excluded from Git version control because of repository file-size restrictions. Their official Eurostat download sources are documented above.

## 8. Technologies Used

- **Python** – data processing and analysis.
- **Pandas** – data manipulation and integration.
- **NumPy** – numerical calculations.
- **Matplotlib** – charts and visualisations.
- **GeoPandas** – geographical data processing.
- **GISCO / NUTS** – regional geographical boundaries.
- **Git and GitHub** – version control and project documentation.

## 9. Limitations

Tourism pressure is a broad concept and cannot be fully captured by a single indicator.

This project uses tourism intensity, seasonality and accommodation capacity as measurable aspects of tourism pressure. These indicators do not directly measure congestion, environmental impact, resident perceptions or the full number of visitors in a destination.

Other limitations include:

- Eurostat data availability varies across regions and years.
- Missing accommodation capacity observations may affect some regional comparisons.
- Changes in NUTS regional classifications can affect comparisons over time.
- Accommodation statistics do not capture every form of visitor accommodation or day tourism.
- The two-busiest-month indicator measures seasonal concentration but does not describe every aspect of tourism distribution throughout the year.

These limitations are considered when comparing regions and interpreting the results.

## 10. Reproducibility

The project is organised to make the data preparation and analysis workflow reproducible.

To set up the Python environment:

```bash
git clone https://github.com/MuhaNget/Data-Visualization.git
cd Data-Visualization

python -m venv .venv
source .venv/Scripts/activate

pip install -r requirements.txt
```

Run the Python scripts in the `code/` directory in their numbered order, after ensuring that the required source datasets are available in `data/raw/`.

The processed datasets and visualisations are generated through the project scripts.

## 11. Author and Academic Context

**Project:** Tourism Pressure Across European Regions

**Course:** Data Visualization

**Institution:** University of Milano-Bicocca

**Academic year:** 2026/2027

**Repository:** [Data-Visualization](https://github.com/MuhaNget/Data-Visualization)

---

_This project is developed for academic purposes as part of the Data Visualization course at the University of Milano-Bicocca._
