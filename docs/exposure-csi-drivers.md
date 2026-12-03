# How common and rare offences affect the CSI

The Crime Severity Index (CSI) weights police-recorded offences using sentencing data. The amount an offence adds depends on its weight **and** how often it is recorded. The conventional crime rate counts offences without weighting them and excludes traffic violations; the CSI also includes Criminal Code traffic and other federal statute violations. Neither measures what people witness or how safe they feel. [Statistics Canada: CSI methodology](https://www.statcan.gc.ca/en/statistical-programs/document/3302_D16_V1) and [2025 release](https://www150.statcan.gc.ca/n1/daily-quotidien/260722/dq260722a-eng.htm).

## Weight of one offence versus share of the index

Statistics Canada illustrates the weights applicable to 2021–2026 with one murder carrying about **280 times** the weight of one property theft. That is an illustration, not the weight ratio for the broader homicide and shoplifting categories. [CSI infosheet, footnote 2](https://www.statcan.gc.ca/en/statistical-programs/document/3302_D17_V1).

Using the July 22, 2026 release of [Table 35-10-0177-01](https://doi.org/10.25318/3510017701-eng), the following are Canada's published shares of the **overall** CSI in revised 2024 and 2025:

- Breaking and entering: **13.40% to 12.59%** (vector `v1545644871`, coordinate `1.65.17.0.0.0.0.0.0.0`).
- Shoplifting of $5,000 or less: **2.92% to 3.41%** (vector `v1545644884`, coordinate `1.79.17.0.0.0.0.0.0.0`).
- Homicide: **3.18% to 2.76%** (vector `v1545644854`, coordinate `1.5.17.0.0.0.0.0.0.0`).

Shoplifting accounted for a larger share of the 2025 CSI than homicide, despite the much greater weight of a single murder in the illustration. A share is not a percentage-point contribution to the annual change. To reproduce the series, use the listed coordinates with product ID `35100177` and `latestN: 2` at Statistics Canada's [web data service](https://www.statcan.gc.ca/en/developers/wds/user-guide), or select 2024 and 2025 explicitly in the table.

## What moved the index in 2025?

The national CSI fell about 5% to 75.0. Statistics Canada identifies breaking and entering (rate down 11% to 264 per 100,000 residents) as the **largest downward driver**, and shoplifting (up 11% to 502 per 100,000) as the **largest offset**. Homicide also fell (down 16% to 1.61 per 100,000), but its per-offence weight and percentage decline alone do not establish its effect on the annual change. [2025 release analysis](https://www150.statcan.gc.ca/n1/daily-quotidien/260722/dq260722a-eng.htm) and [offence rates, Table 5](https://www150.statcan.gc.ca/n1/daily-quotidien/260722/t005a-eng.htm).

The national comparison uses the same release for 2025 and revised 2024. It does not overwrite the repository's retained data or claim to explain local trends or public sentiment.
