# Crime Severity Index sources and verification

## Retained snapshot

The committed CSV covers 1998–2024. The reference is Statistics Canada's July 22, 2025 release of 2024 police-reported crime statistics from the Uniform Crime Reporting Survey, table `35-10-0026-01`. The release includes revised 2023 data. The CSI is measured in index points, with Canada 2006 = 100. Statistics Canada uses July 1 population estimates. Later releases can revise earlier observations, so comparisons use the archived release. [Committed CSV](../Clean%20Data/crime_severity_cleaned.csv) · [Statistics Canada release](https://www150.statcan.gc.ca/n1/daily-quotidien/250722/dq250722a-eng.htm) · [Table 35-10-0026-01](https://doi.org/10.25318/3510002601-eng)

The retained cleaned CSV has SHA-256 `10c11489be2b56ca42abd26cf913b55c92cfbc29799b90f145fe13733bc793e4`. The original export named by the cleaning notebook is absent. Reproduce the published analysis from the committed CSV. A raw rebuild requires a verified copy of the original export for that release.

## Archived chart fixtures

The chart CSVs were retrieved from Statistics Canada on December 9, 2026. The copies in the repository normalize line endings to LF and remove the UTF-8 byte order mark. The chart values and metadata text are retained.

| Archive | Coverage | CSV in the repository | SHA-256 of the downloaded bytes |
| --- | --- | --- | --- |
| [Chart 1](https://www150.statcan.gc.ca/n1/daily-quotidien/250722/cg-a001-eng.htm) | Canada total, violent, and non-violent CSI, 1998–2024 | [Fixture](../tests/fixtures/statcan-2024-csi-chart1.csv) · [Original CSV](https://www150.statcan.gc.ca/n1/daily-quotidien/250722/cg250722a001-eng.csv) | `684464212aca2d4bf187a33cbc2afd21b672468c2aa1a50e5596b09e93026232` |
| [Chart 3](https://www150.statcan.gc.ca/n1/daily-quotidien/250722/cg-a003-eng.htm) | Canada and all provinces and territories, total CSI, 2019–2024 | [Fixture](../tests/fixtures/statcan-2024-csi-chart3.csv) · [Original CSV](https://www150.statcan.gc.ca/n1/daily-quotidien/250722/cg250722a003-eng.csv) | `63db0bbf5842ea6e749664284d6cf79212d99cb5d182a4a6cc71c95f5c84be73` |

The [checker](../scripts/check_csi_snapshot.py) identifies the series by geography, metric and vector. The three national vectors are `v44312461` for total, `v44312463` for violent and `v44312465` for non-violent CSI. Earlier regional total CSI, regional violent and non-violent CSI, youth CSI, CMAs and other series in the retained CSV fall outside the archived value comparisons in this check. Analysis using those observations should identify the retained CSV as its source and document any additional independent verification.

## Offline checks

Run these commands from the repository root with Python 3.

```sh
python scripts/check_csi_snapshot.py
python -m unittest discover -s tests -v
```

The checker requires all 159 distinct archived observations and agreement between the six Canada total CSI values shared by both charts. It compares the retained values at the charts' one-decimal precision and checks the published rounded 2023–2024 national total change. The exact retained values are 81.20 in 2023 and 77.89 in 2024. The percent change is `100 × (77.89 / 81.20 − 1) = −4.08%`, or −4% at the precision in the archived table. [Archived Table 1](https://www150.statcan.gc.ca/n1/daily-quotidien/250722/t001a-eng.htm)
