# Offences behind changes in crime severity

The archived Statistics Canada release reports that Canada’s total CSI fell about 4% between 2023 and 2024. Declines in breaking and entering, child pornography, motor vehicle theft, theft of $5,000 or under, and mischief accounted for about three-quarters of that national decline. An increase in shoplifting of $5,000 or under offset part of the decline. Statistics Canada links part of the change in recorded child pornography to how specialized policing units processed cases. [Statistics Canada, July 22, 2025 release](https://www150.statcan.gc.ca/n1/daily-quotidien/250722/dq250722a-eng.htm)

## Provincial and territorial offence rates

The 2024 release identifies changes in a few offence rates by jurisdiction. The direction or percentage in each cell describes the police-reported rate per 100,000 people from 2023 to 2024. See the [provincial and territorial profiles](csi-provincial-profiles.md) for changes in the local total, violent, and non-violent CSI.

| Geography | Breaking and entering rate | Motor vehicle theft rate |
| --- | --- | --- |
| Canada | Down 11% | Down 17% |
| Newfoundland and Labrador | Down | |
| Prince Edward Island | Down | |
| Nova Scotia | Down | |
| New Brunswick | Down | |
| Quebec | Down | Down 27% |
| Ontario | Down | Down 18% |
| Manitoba | Down | Down 8% |
| Saskatchewan | Down | Down 17% |
| Alberta | Down | Down 9% |
| British Columbia | Down | Down 12% |
| Yukon | Down | |
| Northwest Territories | Up 17% | |
| Nunavut | Up 1% | |

Blank cells indicate that the July 2025 release narrative leaves that rate change unspecified. The archived release identifies the motor vehicle theft declines in Ontario, Quebec, Alberta, and British Columbia as important to the decline in the **national motor vehicle theft rate**. [Statistics Canada, archived 2024 release, key trends](https://www150.statcan.gc.ca/n1/daily-quotidien/250722/dq250722a-eng.htm)

Two territory comparisons show why offence rates and CSI can give different answers. In the Northwest Territories, breaking and entering rose 17%, total CSI rose about 9%, and the conventional police-reported crime rate fell about 2%. Nunavut’s total CSI fell about 4% in the same year while its breaking-and-entering rate rose 1%. The territory profiles retain these observed changes. [Archived CSI and crime rates by geography](https://www150.statcan.gc.ca/n1/daily-quotidien/250722/t003a-eng.htm) · [Archived offence rates in the release narrative](https://www150.statcan.gc.ca/n1/daily-quotidien/250722/dq250722a-eng.htm)

## Geographic attribution

The retained dataset contains the three CSI series by geography and year, alongside related index and clearance measures. Calculating how many index points an offence contributed requires the archived-vintage offence counts for both years, non-overlapping offence codes, the relevant severity weights, the July 1 population denominators, and the published index calibration. Keep the arithmetic contribution distinct from explanations involving changes in offending, reporting, enforcement, or classification. [Statistics Canada CSI methodology](https://www.statcan.gc.ca/en/statistical-programs/document/3302_D16_V1)

The 2024 release publishes selected regional rate changes and a national offence breakdown. Table 5 covers Canada. The live detailed table can revise past values, and its current release differs from the 2024 snapshot retained here. Provincial and territorial offence contributions for 2023–2024 remain unquantified in these profiles. A future decomposition should first reproduce the archived local indices and reconcile its offence contributions to the published change. [Archived Table 5](https://www150.statcan.gc.ca/n1/daily-quotidien/250722/t005a-eng.htm) · [Detailed violation table 35-10-0177-01](https://doi.org/10.25318/3510017701-eng) · [Snapshot verification](csi-evidence.md)

## Reproduction

From the repository root, run `python scripts/build_csi_profiles.py` to regenerate the profile page and its linked CSV. Run `python scripts/build_csi_profiles.py --check` to verify both files. The [2024 profile test fixture](../tests/fixtures/csi-profile-indicators-2024.csv) records the values and annual changes displayed in the archived release’s jurisdiction tabs for all three indices. The tests compare each of the 42 index values and 42 annual changes at the release’s one-decimal precision. [Statistics Canada, July 22, 2025 release](https://www150.statcan.gc.ca/n1/daily-quotidien/250722/dq250722a-eng.htm)

### Published historical example

Statistics Canada’s 2021 release documents province-level drivers for 2020–2021. In Alberta, decreases in breaking and entering and low-value non-vehicle theft contributed to the drop in overall CSI, while an increase in level 1 sexual assault offset part of the decline. In Manitoba, increases in level 2 assault and violent firearm offences contributed in the other direction. The appendices cover every province and territory and describe changes in the total, violent, and non-violent indices for that release. [Statistics Canada, 2021 crime report, Appendices A–C](https://www150.statcan.gc.ca/n1/pub/85-002-x/2022001/article/00013-eng.htm)
