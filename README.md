# Crime severity and perceptions in Canada

Canada’s police-reported Crime Severity Index (CSI) was **5.9% lower in 2025 than in 2019**, the last full calendar year before COVID-19. The two components moved in different directions. Violent CSI rose **7.7%** and non-violent CSI fell **11.8%**. Total CSI rose in seven provinces and territories and fell in six. The latest annual reference year available for the comparison is 2025. [Statistics Canada, 2025 release](https://www150.statcan.gc.ca/n1/daily-quotidien/260722/dq260722a-eng.htm) · [Comparison data](Analysis/data/csi-2019-2025-comparison.csv)

## Research questions

1. How did police-reported crime severity change in Canada and each province or territory from before COVID-19 to the latest year? How do those changes compare with the longer historical record, and which offences can explain the movement?
2. How do Canadians’ perceptions of crime and safety compare with the recorded trends, and what might explain differences?

[Provincial crime severity](#provincial-crime-severity) · [Public perceptions of crime](#public-perceptions-of-crime) · [Data and methods](#data-and-methods) · [Reproduction](#reproduce-the-analysis)

## Data and methods

- **Pre-COVID and latest-year comparison.** The 2019 and 2025 endpoints come from the same July 22, 2026 release of Statistics Canada’s Uniform Crime Reporting Survey, table 35-10-0026-01. The extract contains 84 observations across Canada, ten provinces, three territories, and the total, violent, and non-violent indices. [Published table](https://www150.statcan.gc.ca/t1/tbl1/en/tv.action?pid=3510002601) · [Source extract](Analysis/data/statcan-csi-2019-2025.csv)
- **Historical context.** Figures 2–7 use the project’s frozen July 22, 2025 release, covering 1998–2024 nationally. The regional trend and long-run change use 2000–2024, a common window after Nunavut separated from the Northwest Territories. The 2026 release revised some overlapping observations. For example, the two releases report Canada’s 2024 total CSI as 77.9 and 78.8, respectively. Each calculation uses observations from one release. [Historical source checks](docs/csi-evidence.md) · [Territorial definitions](https://www150.statcan.gc.ca/n1/pub/85-002-x/2016001/article/14642-eng.htm) · [Revised national series](https://www150.statcan.gc.ca/n1/daily-quotidien/260722/cg-a001-eng.htm)
- **Measurement.** The CSI sums police-reported incidents weighted by offence seriousness, divides by the population, and expresses the result relative to the Canadian reference of **2006 = 100**. Statistics Canada derives offence weights from sentencing data and uses July 1 population estimates. An index-point change is the later observation minus the earlier one. A percentage change divides that difference by the earlier observation and multiplies it by 100. The report rounds after calculating from the source values. [CSI methodology](https://www.statcan.gc.ca/en/statistical-programs/document/3302_D16_V1)
- **Interpretation.** The pre- and post-COVID years define a descriptive comparison. Offending, population, reporting, enforcement, and recording practices can all change over that interval. Survey estimates measure beliefs or experiences within their sampled populations, time windows, and question wording. [Survey evidence and design](docs/crime-perception.md)

## Provincial crime severity

### Pre-COVID baseline and latest year

Canada’s total CSI went from **79.7 in 2019 to 75.0 in 2025**. Violent CSI rose from **90.2 to 97.2**, while non-violent CSI fell from **75.8 to 66.8**. The national series also shows a 2020 decline and a rebound through 2023, so the endpoints conceal important changes in between. [National series, July 2026 release](https://www150.statcan.gc.ca/n1/daily-quotidien/260722/cg-a001-eng.htm) · [Exact observations and changes](Analysis/data/csi-2019-2025-comparison.csv)

![Horizontal bars showing percent change in total CSI from 2019 to 2025. Nunavut rose 24.8%, Alberta fell 24.7%, and Canada fell 5.9%.](Analysis/plots/07_change_2019_2025.png)

**Figure 1.** Percentage change in total CSI between 2019 and 2025. Nunavut, Newfoundland and Labrador, and the Northwest Territories recorded the largest increases. Alberta recorded the largest decline. The hatched bar represents Canada. The table gives the same-release totals and component changes. [Figure and table data](Analysis/data/csi-2019-2025-comparison.csv) · [2025 release, Table 3](https://www150.statcan.gc.ca/n1/daily-quotidien/260722/t003a-eng.htm)

| Geography | 2019 total CSI | 2025 total CSI | Total change | Violent change | Non-violent change |
| --- | ---: | ---: | ---: | ---: | ---: |
| Canada | 79.7 | 75.0 | −5.9% | +7.7% | −11.8% |
| Northwest Territories | 394.5 | 485.9 | +23.2% | +13.2% | +28.8% |
| Nunavut | 369.5 | 461.2 | +24.8% | +12.9% | +32.9% |
| Yukon | 213.6 | 195.4 | −8.5% | +1.3% | −12.3% |
| Saskatchewan | 150.7 | 146.6 | −2.7% | +11.1% | −9.0% |
| Manitoba | 139.6 | 130.0 | −6.9% | +2.5% | −13.1% |
| British Columbia | 104.0 | 92.4 | −11.1% | +7.2% | −16.0% |
| Alberta | 120.3 | 90.6 | −24.7% | −5.8% | −30.2% |
| New Brunswick | 80.2 | 90.4 | +12.6% | +24.4% | +8.2% |
| Newfoundland and Labrador | 71.3 | 88.7 | +24.4% | +26.6% | +24.2% |
| Nova Scotia | 66.0 | 73.0 | +10.5% | +9.2% | +11.3% |
| Prince Edward Island | 64.9 | 68.4 | +5.3% | +9.6% | +4.7% |
| Quebec | 55.9 | 61.6 | +10.1% | +30.2% | −2.7% |
| Ontario | 60.9 | 57.2 | −6.1% | −0.5% | −9.0% |

The component results show why the headline can obscure local changes. British Columbia’s total CSI fell **11.1%** while its violent CSI rose **7.2%**. In Quebec, violent CSI rose **30.2%** while non-violent CSI fell **2.7%**. These are changes within each series against its own 2019 value. [Comparison data](Analysis/data/csi-2019-2025-comparison.csv)

### National historical trajectory

![Total CSI in Canada from 1998 to 2024. The series fell from 118.8 to a low of 66.9 in 2014, rebounded, and ended at 77.9.](Analysis/plots/01_national_trend.png)

**Figure 2.** National total CSI, 1998–2024, in index points. In the archived July 2025 release, the 2024 value was **34.5% below 1998**, **16.4% above 2014**, and **4.1% below 2023**. Each statement answers a different question because its starting year differs. [Plotted national data](Analysis/plots/06_national_csi_series.csv) · [Archived Chart 1](https://www150.statcan.gc.ca/n1/daily-quotidien/250722/cg-a001-eng.htm)

![Three national series for total, violent, and non-violent CSI. All reach their historical minimum in 2014 within the displayed period. Violent CSI rises more sharply afterward.](Analysis/plots/06_national_csi_series.png)

**Figure 3.** Joint view of the three national series, 1998–2024. The total closely follows non-violent CSI over much of the period. After 2014, violent CSI rose from **70.7 to 99.9** and non-violent CSI rose from **65.4 to 69.8**. Comparing the component paths explains how the national total can moderate while violent CSI remains elevated relative to its earlier low. [Exact plotted data](Analysis/plots/06_national_csi_series.csv) · [Archived source](https://www150.statcan.gc.ca/n1/daily-quotidien/250722/cg-a001-eng.htm)

![Component-only comparison of violent and non-violent CSI in Canada. Violent CSI ended at 99.9 in 2024 and non-violent CSI ended at 69.8.](Analysis/plots/05_violent_nonviolent.png)

**Figure 4.** Violent and non-violent CSI, each against its Canadian 2006 reference of 100. The component-only view shows the long decline in non-violent CSI from **126.9 in 1998** and the much smaller net change in violent CSI from **97.8** over the same window. Read the lines as separate indices. Estimating offence contributions requires the underlying weighted observations. [Plotted component data](Analysis/plots/06_national_csi_series.csv) · [Archived source](https://www150.statcan.gc.ca/n1/daily-quotidien/250722/cg-a001-eng.htm)

### Historical provincial and territorial comparisons

![Thirteen panels show annual total CSI from 2000 to 2024 with a dashed Canada reference. Each panel uses its own vertical scale.](Analysis/plots/02_provincial_trends.png)

**Figure 5.** Total CSI for every province and territory, 2000–2024, with the same dashed Canadian series in each panel. The separate vertical scales help show each jurisdiction’s trajectory. Compare absolute differences using the index values or Figure 6. Alberta’s CSI was **20.5% below its 2019 level** in the 2024 archive, while Newfoundland and Labrador’s was **25.1% higher**. [Exact panel data](Analysis/data/csi-regional-trends.csv) · [Full-size figure](Analysis/plots/02_provincial_trends.png) · [Historical profiles and checks](docs/csi-provincial-profiles.md)

![The 2024 jurisdiction ranking ranges from 526.9 in the Northwest Territories to 60.7 in Ontario. The dashed Canada reference is 77.9.](Analysis/plots/03_2024_rankings.png)

**Figure 6.** Ranking by the archived **2024 index level**. This is a cross-section. The latest 2025 levels appear in the first results table. The annual change column below comes from the archived release and keeps Statistics Canada’s published whole-percent rounding. [Ranking data](Analysis/data/csi-provincial-changes.csv) · [Archived Table 3](https://www150.statcan.gc.ca/n1/daily-quotidien/250722/t003a-eng.htm)

| Province or territory | 2024 total CSI | Change from 2023 |
| --- | ---: | ---: |
| Northwest Territories | 526.9 | +9% |
| Nunavut | 415.2 | −4% |
| Yukon | 209.2 | −4% |
| Saskatchewan | 153.9 | −5% |
| Manitoba | 141.2 | −4% |
| Alberta | 95.6 | −9% |
| British Columbia | 93.0 | −11% |
| Newfoundland and Labrador | 89.3 | +2% |
| New Brunswick | 84.5 | −4% |
| Nova Scotia | 75.5 | +1% |
| Prince Edward Island | 72.6 | −2% |
| Quebec | 63.0 | +1% |
| Ontario | 60.7 | −1% |

![Diverging bars show 2000–2024 changes in total CSI points. Ten jurisdictions fell, while Newfoundland and Labrador, the Northwest Territories, and Nunavut rose.](Analysis/plots/04_change_2000_2024.png)

**Figure 7.** Change in total CSI by jurisdiction, 2000–2024. Bar length is the change in index points. The label also reports percentage change from the 2000 value. Ten of 13 jurisdictions fell across this window. All 13 rose when 2014 is used as the starting point instead. Alberta moved from **111.29 to 95.63**, a **15.66-point** decline or **14.1%**. [Exact inputs and calculations](Analysis/data/csi-provincial-changes.csv) · [Archived 2014–2024 comparison](https://www150.statcan.gc.ca/n1/daily-quotidien/250722/t003a-eng.htm)

### Offences behind the change

The national evidence identifies factors behind the **2024–2025 change** as well as offences that moved differently from the total. The decline in breaking and entering was the largest contributor to the 2025 CSI decline. Its police-reported rate fell in all provinces and territories. Shoplifting of $5,000 or under increased and partly offset the national decline. The 2019 and 2025 rates below come from the same release and use incidents per 100,000 people. [Latest annual analysis](https://www150.statcan.gc.ca/n1/daily-quotidien/260722/dq260722a-eng.htm) · [Source table and downloadable data](https://www150.statcan.gc.ca/n1/daily-quotidien/260722/cg-a004-eng.htm)

| Selected police-reported offence | 2019 rate | 2025 rate |
| --- | ---: | ---: |
| Breaking and entering | 429 | 264 |
| Motor vehicle theft | 231 | 201 |
| Robbery | 62 | 55 |
| Shoplifting of $5,000 or under | 373 | 502 |
| Other theft of $5,000 or under | 1,129 | 805 |

These rates give offence-specific context for the endpoint comparison. The published 2025 contributions describe the latest annual change. A full 2019–2025 contribution by offence and jurisdiction requires matched offence counts, weights, denominators, and the index calibration. The [offence evidence notes](docs/csi-offence-evidence.md) give the older release’s geographic details and document the available limits.

## Public perceptions of crime

The survey evidence depends on whether respondents were asked about national danger, the national crime rate, or crime near home.

| Survey and measure | Result | Scope and uncertainty |
| --- | --- | --- |
| CSIS, overall danger in Canada over five years | **26%** said more dangerous in the 2018 telephone sample and **49%** in the 2026 telephone sample, a difference of 23 percentage points. The combined 2026 sample reported **52%**. | CSIS asked about broad danger in a security survey. The 2026 wave had 2,051 respondents across telephone and online collection. Compare the telephone samples across 2018 and 2026. [Chart 1 and Table 3](https://epe.lac-bac.gc.ca/100/200/301/pwgsc-tpsgc/por-ef/canadian_security_intelligence_service/2026/074-25-e/074-25_report.html?nodisclaimer=1) |
| 2016 National Justice Survey, national crime rate over five years | **45%** said the rate had increased. That rose to **58%** among people who reported experiencing violent crime. | The national survey had 4,200 respondents. The victimization comparison is an association. This is the latest directly comparable national crime-rate perception item identified in the project sources. [Question Q1A](https://publications.gc.ca/collections/collection_2018/jus/J4-52-2017-eng.pdf#page=27) |
| 2019 General Social Survey, crime in one’s neighbourhood over five years | **19.1%** said it had increased (95% CI 18.3–20.0%). **73.6%** said it had stayed the same (95% CI 72.6–74.6%). | The item concerns the respondent’s neighbourhood and uses survey weights and question-level exclusions. [Statistics Canada, Table 8](https://www150.statcan.gc.ca/n1/pub/85-002-x/2021001/article/00014/tbl/tbl08-eng.htm) |

The stronger sense of danger in the 2026 telephone survey coexists with lower total CSI in 2025 relative to 2019. There is also evidence consistent with some concerns. Violent CSI and the national shoplifting rate were higher than in 2019, and seven jurisdictions had higher total CSI. Personal experiences, visible disorder, and prominent crime coverage could also shape these answers. The available evidence describes associations and reported explanations. How much each factor changed national perceptions remains unresolved. [Survey analysis and other comparisons](docs/crime-perception.md) · [Survey observations and source locations](docs/crime-perception-data.csv) · [Justice Canada research review](https://justice.canada.ca/eng/rp-pr/jr/dcppcc-fcppecc/a4/p1.html)

## Reproduce the analysis

Run these commands from the repository root.

```sh
python -m pip install -r requirements-charts.txt
python scripts/check_csi_snapshot.py
python scripts/build_csi_profiles.py --check
python scripts/build_csi_covid_comparison.py --check
python -m unittest discover -s tests -v
python scripts/plot_national_csi.py
python scripts/build_csi_covid_comparison.py
```

The [analysis notebook](Analysis/02_Analysis.ipynb) generates the other historical figures and the exact regional panel export. Run it with `Analysis/` as the working directory and with pandas and seaborn installed. Its inputs are the [committed historical CSV](Clean%20Data/crime_severity_cleaned.csv) and [derived provincial comparisons](Analysis/data/csi-provincial-changes.csv). Rebuilding the historical CSV from raw requires the original archived export. The [source notes](docs/csi-evidence.md) document verification coverage for each release and how to reproduce the pre-COVID extract.
