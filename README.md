# Crime Severity Canada

Analysis of the **Statistics Canada Crime Severity Index (CSI)** from 1998 to 2024,
covering all provinces, territories, and major census metropolitan areas (CMAs).

First, given widespread concern about elevated crime levels, it may seem counterintuitive that some indicators suggest Canada is becoming “safer.” 
This apparent mismatch often reflects differences in what is being measured (for example, severity, reporting, or the specific categories included) and how those measures are trending over time.

Second, even when it is non-violent, crime can still have a marginal effect on inflation through business operating costs. 
Losses from theft, added spending on security, and additional labour (for example, staffing to deter theft or restricting access by placing goods behind glass) raise costs, some of which are ultimately passed on to consumers through higher prices.

Readers familiar with the broader literature may also note that the total social cost of violent crime exceeds that of non-violent crime. 
That is generally true, particularly at the administrative level, where policing, courts, and corrections generate substantial public-sector expenditures. 
However, those costs do not always translate neatly into higher taxpayer burdens in the short run because they sit within public budgets and are influenced by revenue conditions, fiscal capacity, and reallocation decisions. 
In other words, while violent crime is often more costly in aggregate, non-violent crime can be more directly visible in day-to-day pricing pressures because it feeds into business costs that are easier to pass through.

---

## Key Findings

### National

- Canada's CSI **fell 34.5%** from 118.8 in 1998 to 77.9 in 2024, with a historic low
  of 66.9 in **2014**.
- The index was above its 2014 low in 2024, but fell from 81.2 in 2023 to 77.9 in 2024 (about 4%),
  according to the [original Statistics Canada release](https://www150.statcan.gc.ca/n1/daily-quotidien/250722/t001a-eng.htm).
- **Violent crime** has declined more slowly than non-violent crime and is rising again
  post-2014, suggesting the recovery is uneven.

### Why can crime feel worse when the index falls?

**Shoplifting rose, but lower-value crime did not rise across the board.** In the original 2024 release, Canada's conventional police-reported crime rate fell 4% to 5,672 incidents per 100,000 people. But the rate of shoplifting of $5,000 or less rose 14%, from 389 to 442 per 100,000. Other non-motor-vehicle theft of $5,000 or less fell 9%, mischief fell 6%, and break-ins fell 11%. The Crime Severity Index gives more serious offences more weight, so a fall in heavily weighted offences such as break-ins can pull the index down even as shoplifting rises. [Statistics Canada: 2024 crime rate](https://www150.statcan.gc.ca/n1/daily-quotidien/250722/t002a-eng.htm), [offence rates](https://www150.statcan.gc.ca/n1/daily-quotidien/250722/t005a-eng.htm), and [CSI analysis](https://www150.statcan.gc.ca/n1/daily-quotidien/250722/dq250722a-eng.htm).

**The place and period people have in mind matter.** The 2024 drop did not bring Canada back to its 2014 low. And the national average can hide local increases: in 2024, the Edmonton metro area's conventional rate fell 6% but remained above the national rate (7,108 versus 5,672 per 100,000), while Thunder Bay's rose 8%. Even a metro average cannot tell you what changed on a particular street. [Statistics Canada: 2024 metro-area results](https://www150.statcan.gc.ca/n1/daily-quotidien/250722/t004a-eng.htm).

**Feeling unsafe and police-recorded crime are different measures.** Someone who repeatedly sees theft at work or experiences it close to home can reasonably feel worse about local safety even if the national index falls. Police records also miss incidents that never come to their attention: in Statistics Canada's 2019 victimization survey, only 29% of surveyed incidents came to police attention. That is a historical survey result, not an estimate of today's reporting rate. The offence data show how these trends can coexist, but do not tell us how widespread the sentiment is or what caused it. [2019 victimization survey](https://www150.statcan.gc.ca/n1/pub/85-002-x/2021001/article/00014-eng.htm) and [Statistics Canada's neighbourhood safety indicator](https://www.statcan.gc.ca/hub-carrefour/quality-life-qualite-vie/good-governance-saine-gouvernance/perceptions-safety-perceptions-securite-eng.htm).

**Separate 2025 update (not included in this repo's dataset or charts):** Statistics Canada's July 2026 release reports that the national CSI fell about 5% to 75.0 and the conventional crime rate fell about 2%. Shoplifting of $5,000 or less rose another 11%, while other non-motor-vehicle theft of $5,000 or less and mischief each fell 5%. Those changes use the revised 2024 figures from that same release. [Statistics Canada: 2025 release](https://www150.statcan.gc.ca/n1/daily-quotidien/260722/dq260722a-eng.htm) and [offence rates](https://www150.statcan.gc.ca/n1/daily-quotidien/260722/t005a-eng.htm).

**Edmonton metro area, 2025:** In the same release, the conventional police-reported crime rate rose 2% to 7,463 incidents per 100,000 people, while the CSI fell 7% to 95.6. The two measures moved in opposite directions in the same place and year. This does not show which offences changed locally or how residents felt. [Statistics Canada: 2025 metro-area results](https://www150.statcan.gc.ca/n1/daily-quotidien/260722/t004a-eng.htm).

---

### By Province & Territory

| Geography | 2024 CSI | Direction since 1998 | Standout finding |
|-----------|----------|----------------------|-----------------|
| **Northwest Territories** | **527** | ▲ +97 % | Highest in Canada by a wide margin; CSI nearly doubled since 1998 — a persistent and worsening crisis |
| **Nunavut** | **415** | ▲ elevated | Second highest; near its all-time peak, reflecting deep structural challenges |
| **Yukon** | **209** | ▼ declining | Remains very high but has pulled back from its peak of ~268 |
| **Saskatchewan** | **154** | ▲ rising | Highest among the 10 provinces — nearly **double** the national average; has been trending upward since the early 2000s |
| **Manitoba** | **141** | → flat | Persistently elevated; as expected|
| **Alberta** | **96** | ▼ declining | Slightly above national average but meaningful long-run improvement |
| **British Columbia** | **93** | ▼▼ major decline | Largest absolute fall among provinces, dropping from ~167 to 93 (−44 %) |
| **Newfoundland & Labrador** | **89** | ▲ rising recently | Near its all-time high; recent worsening after years of improvement |
| **New Brunswick** | **85** | ▼ gradual | Slightly above national average; slow but steady improvement |
| **Nova Scotia** | **75** | ▼ improving | Below national average; solid long-run decline |
| **Prince Edward Island** | **73** | ▼ improving | Consistently one of the safer provinces |
| **Quebec** | **63** | ▼▼ major decline | Fell nearly 44 % from its peak; among the strongest performers nationally |
| **Ontario** | **61** | ▼▼ major decline | **Lowest CSI among all provinces** — 22 % below the national average |

> CSI is indexed to 2006 = 100. Values above 100 indicate more/more-serious crime than 2006.

---

## Visualisations

### 1 — National Trend (1998–2024)
![National CSI Trend](Analysis/plots/01_national_trend.png)

---

### 2 — Provincial & Territorial Trends
![Provincial Trends](Analysis/plots/02_provincial_trends.png)

Gold lines = territories (NWT, Nunavut, Yukon). Dashed = national average.

---

### 3 — 2024 Rankings
![2024 Rankings](Analysis/plots/03_2024_rankings.png)

---

### 4 — Change from 1998 to 2024
![Change 1998-2024](Analysis/plots/04_change_1998_2024.png)

Gold = increased since baseline. Grey = decreased. Nunavut data begins 2000.

---

### 5 — Violent vs Non-Violent CSI (National)
![Violent vs Non-Violent](Analysis/plots/05_violent_nonviolent.png)

---

## Data Source

See [CSI sources and verification](docs/csi-evidence.md) for the snapshot and offline check.

| Field | Detail |
|-------|--------|
| Publisher | Statistics Canada |
| Table | Police-reported crime statistics, Crime Severity Index |
| Coverage | 1998–2024 |
| Raw shape | 22,908 rows × 15 columns |
| File | `Raw Data/Severe Data.csv` |

---

## Folder Structure

```
Crime Severity Canada/
├── README.md
├── Raw Data/
│   └── Severe Data.csv               ← original Statistics Canada export (unmodified)
├── Clean Data/
│   └── crime_severity_cleaned.csv    ← cleaned, 7-column dataset
├── Analysis/
│   ├── 02_Analysis.ipynb             ← seaborn trend plots
│   └── plots/                        ← exported PNGs (generated by notebook)
└── Notebooks/
    └── 01_Data_Cleaning.ipynb        ← full cleaning pipeline
```

---

## Cleaning Steps

| Step | Issue | Fix |
|------|-------|-----|
| 1 | `VALUE` stores missing entries as empty strings | Replace with `NaN` |
| 2 | `VALUE` stored as `object` dtype | Cast to `float64` |
| 3 | `REF_DATE` stored as string year | Cast to `int64` |
| 4 | `GEO` has trailing codes e.g. `"Alberta [48]"` | Strip `[xx]` with regex |
| 5 | Nearly-empty columns: `STATUS`, `SYMBOL`, `TERMINATED` | Drop |
| 6 | Redundant metadata: `SCALAR_FACTOR`, `SCALAR_ID`, `UOM_ID`, `DGUID`, `COORDINATE` | Drop |
| 7 | Column names verbose / inconsistent | Rename to snake_case |

**Result**: 22,908 rows × 7 columns (`year`, `geography`, `metric`, `unit`, `vector`, `value`, `decimals`).

---

## How to Run

1. **Clean the data** — open `Notebooks/01_Data_Cleaning.ipynb`, Restart & Run All.
   Saves `Clean Data/crime_severity_cleaned.csv`.
2. **Run the analysis** — open `Analysis/02_Analysis.ipynb`, Restart & Run All.
   Saves five PNGs to `Analysis/plots/`.

Requires Python with `pandas`, `numpy`, `matplotlib`, `seaborn`.



