# Crime severity and perceptions in Canada

This project asks how police-reported crime severity has changed across provinces and territories, which offences explain those changes, and why Canadians may feel the country has become more dangerous.

The crime analysis uses the 1998–2024 snapshot from Statistics Canada’s July 22, 2025 release. Statistics Canada's Crime Severity Index (CSI) combines the volume of police-reported incidents with offence weights based on sentencing data. The national index reference is 2006 = 100. Counts, rates per 100,000 residents, self-reported victimization, and perceived safety each answer different questions. [Statistics Canada methodology](https://www.statcan.gc.ca/en/statistical-programs/document/3302_D16_V1)

## Provincial crime severity

Canada's total CSI fell from **81.2 in 2023 to 77.9 in 2024**, about 4%, and was still **16% above its 2014 low**. In 2024, violent CSI was 99.9, above 97.8 in 1998, while non-violent CSI fell from 126.9 to 69.8 over the same period. [National series](https://www150.statcan.gc.ca/n1/daily-quotidien/250722/cg-a001-eng.htm) · [Provincial and territorial release table](https://www150.statcan.gc.ca/n1/daily-quotidien/250722/t003a-eng.htm)

![Total, violent, and non-violent police-reported CSI in Canada from 1998 to 2024. All three reached a low in 2014. Violent CSI then rose from 70.7 to 99.9 in 2024, while non-violent CSI rose from 65.4 to 69.8.](Analysis/plots/06_national_csi_series.png)

[Download the exact national chart data](Analysis/plots/06_national_csi_series.csv)

### Provincial and territorial rankings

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

Total CSI fell in **10 of 13 provinces and territories** between 2000 and 2024. It rose in all 13 between 2014 and 2024. Alberta’s total CSI fell 9% from 2023 to 2024 and was 9% higher than in 2014. Statistics Canada identified non-violent offences, including breaking and entering and motor vehicle theft, among the main contributors to the national decline in 2024. The [provincial and territorial profiles](docs/csi-provincial-profiles.md) document local offence evidence and where the available release supports attribution. [Archived release](https://www150.statcan.gc.ca/n1/daily-quotidien/250722/dq250722a-eng.htm)

## Public perceptions of crime

- **Danger across Canada.** In a January 2026 CSIS survey, **52%** of respondents said Canada was more dangerous than five years earlier. The question asked about overall danger in a survey about national security. In its telephone series, 49% answered this way in 2026, compared with 54% in 2025 and 25% in 2021. [CSIS survey](https://epe.lac-bac.gc.ca/100/200/301/pwgsc-tpsgc/por-ef/canadian_security_intelligence_service/2026/074-25-e/074-25_report.html?nodisclaimer=1)
- **The national crime rate.** In the 2016 National Justice Survey, **45%** said Canada's crime rate had risen in the previous five years, the most common answer. The share was 58% among respondents who reported experiencing violent crime. [National Justice Survey](https://publications.gc.ca/collections/collection_2018/jus/J4-52-2017-eng.pdf#page=27)
- **Crime near home.** In Statistics Canada's 2019 victimization survey, **19.1%** said crime in their own neighbourhood had increased over the previous five years and **73.6%** said it had stayed about the same. [Statistics Canada survey table](https://www150.statcan.gc.ca/n1/pub/85-002-x/2021001/article/00014/tbl/tbl08-eng.htm)

The latest comparable national crime-rate perception estimate identified here is from 2016.

Offences people encounter can follow a different path from the national index. The police-reported rate of shoplifting of $5,000 or under rose 14% in 2024 while Canada's total CSI fell. The [perception research](docs/crime-perception.md) compares that evidence with survey findings and examines personal victimization, visible disorder, and exposure to crime coverage as possible influences. [Archived 2024 release](https://www150.statcan.gc.ca/n1/daily-quotidien/250722/dq250722a-eng.htm)

## Reproduce the analysis

Run these commands from the repository root.

```sh
python scripts/check_csi_snapshot.py
python -m unittest discover -s tests -v
python scripts/build_csi_profiles.py --check
python -m pip install -r requirements-charts.txt
python scripts/plot_national_csi.py
```

The [analysis notebook](Analysis/02_Analysis.ipynb) provides supporting charts. Run it with `Analysis/` as the working directory. The regional trend and change charts use the common 2000–2024 window.

The commands use the [committed cleaned CSV](Clean%20Data/crime_severity_cleaned.csv). A raw rebuild requires the original archived export, which is absent from this checkout. See the [source checks](docs/csi-evidence.md) and [analysis harness](docs/data-analysis-harness.md) for evidence and reproduction details.
