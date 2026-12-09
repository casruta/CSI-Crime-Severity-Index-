# Working in this repository

Follow the [government-data analysis harness](docs/data-analysis-harness.md) and its [tool-selection workflow](docs/TOOL_SELECTION.md). The local bundle is pinned to [upstream revision `ba187da`](https://github.com/casruta/data-analysis-harness/commit/ba187da044bf4be574a4cd55d7044eaefc8ec5a7). Use only original Government of Canada or Government of Alberta sources. Record the publisher, table or series, release, geography, reference period, units, and revision status. Flag unresolved differences before publishing.

## Research goals

- [Provincial crime severity](README.md#provincial-crime-severity) tracks total, violent, and non-violent CSI by province and territory and explains which offences contributed to changes where the evidence permits. Keep counts, rates, CSI, and youth measures distinct. The shared long-run comparison begins in 2000. Statistics Canada's index reference is 2006 = 100. Check geographic definitions, coverage, changes in reporting and enforcement, and comparability across releases.
- [Public perceptions of crime](README.md#public-perceptions-of-crime) investigates the prevalence and possible drivers of beliefs that crime is increasing or Canada is less safe. Record survey question wording, target population, geography, field dates, sample, and uncertainty. Treat national beliefs, neighbourhood crime, personal safety, and victimization as distinct measures. Label observational associations, proposed explanations, and evidence gaps.

## Verification and publication

- Start with [CSI sources and verification](docs/csi-evidence.md). Use the retained 1998–2024 snapshot. Get approval before mixing releases, refreshing the data, or changing the methodology.
- Before creating or materially redesigning a presentation, recommend formats for the audience and wait for the user's choice unless already specified. For GitHub charts, follow the harness's dark-theme, legibility, and accessibility checks.
- Run `python scripts/check_csi_snapshot.py` and `python -m unittest discover -s tests -v` from the repository root. For changes to analysis or plots, run the documented build and inspect the affected outputs. Run an affected notebook when editing it. Report reproduction from the committed cleaned snapshot and state whether a raw rebuild was verified.
- Make only requested changes. Allow at most two evidence-backed, in-scope fix-and-test attempts. Preserve checks and record changes to inputs. Report verification coverage and unresolved gaps. Have a human confirm source or method changes against the original publication.
