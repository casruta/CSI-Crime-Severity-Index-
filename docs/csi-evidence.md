# Crime Severity Index sources and verification

## Evidence for the national pilot

- **Publisher and dataset:** Statistics Canada, Uniform Crime Reporting Survey, [table 35-10-0026-01](https://doi.org/10.25318/3510002601-eng).
- **Comparison release:** Statistics Canada's [July 22, 2025 release, table 1](https://www150.statcan.gc.ca/n1/daily-quotidien/250722/t001a-eng.htm), reference years 2014–2024, as displayed on the archived release page. The release marks 2023 as revised. The live dataset is updated and is not a substitute for this release when testing the retained snapshot.
- **Series:** Canada, total Crime Severity Index, vector `v44312461` in the committed [cleaned CSV](../Clean%20Data/crime_severity_cleaned.csv). Annual index points, national 2006 = 100; the underlying rates use Statistics Canada's July 1 population estimates. The index reflects the volume and relative seriousness of police-reported crime. It does not measure all crime or establish why it changed.

## Reproduce the check

From the repository root:

```sh
python scripts/check_csi_snapshot.py
python -m unittest discover -s tests -v
```

The standard-library checker requires exactly one Canada total-CSI row per year from 1998 through 2024, with the expected series and units. It compares the 11 overlapping observations at the archived table's one-decimal precision and reproduces the 2023–2024 direction and year-over-year percent change: `100 × (2024 / 2023 − 1)`, using unrounded retained values and rounding to the nearest whole percent for comparison. It does not independently source-check 1998–2013, other series or geographies, or rebuild any charts. The README claim is reviewed separately against the validation output and the original release.

The original raw extract named by the cleaning notebook is not tracked on the baseline branch. Do not replace it with the current download to rebuild this vintage; verify the historical extract first or scope a separately approved refresh.
