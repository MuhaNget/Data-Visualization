# Exercise 7 — Tests with Several Tools and Libraries

**Project:** Tourism Pressure Across European Regions

**Research question:** How does tourism pressure vary across EU-27 regions, and how have tourism intensity and seasonality evolved between 2014 and 2025?

## 1. Initial sketch

Before creating the visualisations, I sketched an initial idea on paper. The first proposed chart was a line chart showing the yearly average tourism intensity across European regions from 2014 to 2025.

The sketch helped define the chart structure:

- X-axis: Year (2014–2025).
- Y-axis: Average tourism intensity (tourist nights per 1,000 residents).
- Chart type: Line chart.

The purpose was to explore how the average regional tourism intensity changed over the selected period.

**Sketch file:** `tests/sketches/01-tourism-intensity-trend-sketch.jpeg`

## 2. Visualisation tests

I tested the project data using two different visualisation tools.

| Tool / library             | Chart tested                                                              | Data and approach                                                                                                                                                  | Result                                                               |
| -------------------------- | ------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------ | -------------------------------------------------------------------- |
| Python — Matplotlib 3.11.2 | Line chart: Tourism Intensity Across European Regions (2014–2025)         | Used `annual_indicators.csv`. Calculated the mean regional tourism intensity for each year and displayed the yearly values as a line chart.                        | `yearly_tourism_intensity_trend.png`                                 |
| Power BI Desktop           | Horizontal bar chart: Top 15 European Regions by Tourism Intensity (2025) | Used `annual_indicators.csv`, filtered the year to 2025, selected the top 15 regions by average tourism intensity, and displayed their values in descending order. | `01-top-15-tourism-intensity-2025.pbix`; PNG screenshot to be saved. |

## 3. Comparison and evaluation

**Matplotlib**

Matplotlib allowed me to control the chart layout, axis labels, title, markers, grid and output resolution through Python code. It was suitable for showing changes in tourism intensity over time. The number of available regional observations also varies between years, so I calculated and retained the regional count for each yearly average.

**Power BI Desktop**

Power BI provided an interactive way to filter and compare regional observations. The horizontal bar chart made it possible to display the 15 regions with the highest average tourism intensity in 2025, including their corresponding values.

The two tests address different aspects of the research question: the Matplotlib chart examines changes over time, while the Power BI chart compares regions for a selected year.

## 4. Test decisions

Both visualisation tests are candidates for inclusion in the project because they communicate different aspects of tourism intensity.

- **Matplotlib:** Retain as a candidate for the temporal trend visualisation.
- **Power BI:** Retain as a candidate for the regional comparison visualisation, subject to checking the ranking, labels and exported screenshot.

The final selection will depend on whether each chart communicates its intended information clearly and accurately.

## 5. Summary

- Paper sketch prepared before chart creation.
- Two visualisation tools tested: Matplotlib and Power BI Desktop.
- Two different chart types tested: line chart and horizontal bar chart.
- Test outputs retained or planned for retention in the project repository.
- The charts will be checked against the underlying data before inclusion in the final report.

## 6. Use of Generative AI

Generative AI was used to help plan the visualisation tests, suggest chart types, explain how to configure charts in Matplotlib and Power BI, and assist with chart labels and layout.

The code, filters, aggregation methods and chart outputs were checked by running the scripts and configuring the visualisations locally. The datasets were not uploaded to the AI tool. The final decision about which visualisations to include remains mine.

A record of the relevant AI interactions will be included in Appendix A — Generative AI Usage.
