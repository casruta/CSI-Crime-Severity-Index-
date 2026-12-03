# Plan: Common crime, direct exposure, and the Crime Severity Index

**Question:** When the Crime Severity Index (CSI) falls, what happens to offences people are more likely to experience or encounter? How do those offences compare with less frequent offences that carry more weight?

**Audience:** A GitHub reader looking for a plain-language explanation of the gap between national indicators and daily experience. The analysis is descriptive, not evidence that any offence caused a change in public sentiment.

## Review the evidence in four parts

1. **Direct experience:** Use Statistics Canada's victimization survey to identify the types of incidents people or their households reported experiencing. Separate rates per person from rates per household, preserve survey year and uncertainty, and flag what the survey cannot tell us about witnessing an incident. Deliverable: `docs/exposure-victimization.md`.
2. **National offence frequency:** Use the July 2026 Uniform Crime Reporting release for both 2025 and its revised 2024 comparison. Compare selected frequent and rare offences using reported incidents per 100,000 residents, with offence names, rates, and published changes. These rates measure police-recorded incidents, not individual exposure or the share of residents affected. Deliverable: `docs/exposure-offence-rates.md`.
3. **CSI weights and drivers:** Separate the weight a violation receives, its contribution to the index level, and its effect on annual index change. Use published weights only at a matching offence definition and rely on Statistics Canada's published assessment of annual drivers. Do not infer the largest driver from rarity, weight, or percentage change alone. Deliverable: `docs/exposure-csi-drivers.md`.
4. **Edmonton check:** Compare the same national indicators with Edmonton's census metropolitan area for the same year. Make the policing-boundary adjustment explicit and do not substitute city-only data or infer local causes from national offence trends. Deliverable: `docs/exposure-edmonton.md`.

## Verification and presentation

- Follow the [government-data harness](data-analysis-harness.md). Record the official release, table and row, geography, units, denominator, period, and revision status. Compare like with like. Do not use the revised 2024 values to overwrite the repository's earlier snapshot.
- Keep survey victimization, police-recorded frequency, and public perception as separate measures. Repeated incidents do not imply distinct victims. The examples are selected comparisons, not a definitive ranking of what Canadians witness.
- Before publication, check that rates and changes match the official figures at their published precision. Do not recompute the source's percent change from rounded display rates when unrounded inputs are not available. Label illustrative ratios based on rounded inputs as approximate.
- Keep the evidence notes in separate PRs that target the same work branch and do not touch the existing data or plots. Once those notes are reviewed, compare a compact rate table (best for exact numbers), two aligned dark-theme panels (best for seeing the scale gap and exceptions, but more complex), or a short prose summary (best for a general reader). **Recommendation:** start with the rate table and keep survey and CSI weights in separate notes. Wait for the user's presentation choice before building a table or chart.
