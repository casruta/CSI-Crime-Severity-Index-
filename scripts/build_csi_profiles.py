"""Build provincial and territorial CSI profiles from the retained release."""

import argparse
import csv
import io
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SNAPSHOT = ROOT / "Clean Data" / "crime_severity_cleaned.csv"
PROFILES = ROOT / "docs" / "csi-provincial-profiles.md"
CHANGES = ROOT / "Analysis" / "data" / "csi-provincial-changes.csv"
GEOGRAPHIES = (
    "Canada",
    "Newfoundland and Labrador",
    "Prince Edward Island",
    "Nova Scotia",
    "New Brunswick",
    "Quebec",
    "Ontario",
    "Manitoba",
    "Saskatchewan",
    "Alberta",
    "British Columbia",
    "Yukon",
    "Northwest Territories",
    "Nunavut",
)
MEASURES = {
    "Crime severity index": "Total",
    "Violent crime severity index": "Violent",
    "Non-violent crime severity index": "Non-violent",
}
START_YEARS = (2000, 2014, 2019, 2023)
END_YEAR = 2024


def read_snapshot(path):
    observations = {}
    vectors = {}
    with path.open(encoding="utf-8-sig", newline="") as source:
        for row in csv.DictReader(source):
            geography = row["geography"]
            measure = MEASURES.get(row["metric"])
            if geography not in GEOGRAPHIES or measure is None:
                continue
            year = int(row["year"])
            if year not in (*START_YEARS, END_YEAR):
                continue

            series = (geography, measure)
            key = (*series, year)
            if key in observations:
                raise ValueError(f"Duplicate CSI observation for {key}")
            vector = row["vector"]
            expected_vector = vectors.setdefault(series, vector)
            if row["unit"] != "Index" or not vector or vector != expected_vector:
                raise ValueError(f"Unexpected CSI unit or series vector for {key}")
            value = Decimal(row["value"])
            if not value.is_finite() or value <= 0:
                raise ValueError(f"Expected a finite positive CSI value for {key}")
            observations[key] = value

    return observations, vectors


def change(start, end):
    points = end - start
    return points, 100 * points / start


def precision(value, decimals):
    return value.quantize(Decimal(1).scaleb(-decimals), rounding=ROUND_HALF_UP)


def index_value(value):
    return f"{precision(value, 1):.1f}"


def signed_percent(value):
    rounded = precision(value, 1)
    if rounded == 0:
        return "0.0%"
    return f"{rounded:+.1f}%"


def render_outputs(path=SNAPSHOT):
    observations, vectors = read_snapshot(path)
    csv_buffer = io.StringIO(newline="")
    writer = csv.writer(csv_buffer, lineterminator="\n")
    writer.writerow(
        (
            "geography", "measure", "vector", "baseline_year", "end_year",
            "baseline_csi", "end_csi", "change_points", "change_percent",
        )
    )

    headings = " | ".join(f"{year}–{END_YEAR}" for year in START_YEARS)
    table_header = [
        f"| Measure | {END_YEAR} CSI | {headings} |",
        "| --- | ---: | ---: | ---: | ---: | ---: |",
    ]
    profiles = [
        "# Crime severity by province and territory",
        "",
        "The Crime Severity Index (CSI) combines the volume and relative seriousness of police-reported crime. "
        "Canada’s 2006 value is the index reference of 100. Each row shows the 2024 index and the percentage change "
        "from four comparison years. The 2000 comparison starts after the 1999 territorial split. Statistics "
        "Canada counted Nunavut as part of the Northwest Territories in 1998 and published separate values starting "
        "in 1999. [CSI methodology](https://www.statcan.gc.ca/en/statistical-programs/document/3302_D16_V1) · "
        "[Historical territorial boundaries](https://www150.statcan.gc.ca/n1/pub/85-002-x/2016001/article/14642-eng.htm)",
        "",
        "These are endpoint comparisons. A positive change can include intervening declines. Use the annual "
        "series to see when the change occurred. The source is the repository's 1998–2024 snapshot. "
        "The 2024 release confirms the three end values and latest annual changes for Canada, the provinces, "
        "and the territories. See the evidence notes for the longer verification coverage. "
        "[Archived 2024 release](https://www150.statcan.gc.ca/n1/daily-quotidien/250722/dq250722a-eng.htm) · "
        "[Source and verification](csi-evidence.md) · "
        "[Source data](../Clean%20Data/crime_severity_cleaned.csv)",
        "",
        "[Download the comparison data](../Analysis/data/csi-provincial-changes.csv) for the exact stored "
        "start and end values, change in index points, percentage change to two decimals, and source vector. "
        "[Offence evidence and attribution limits](csi-offence-evidence.md)",
        "",
    ]
    for geography in GEOGRAPHIES:
        profiles.extend([f"## {geography}", "", *table_header])
        for measure in MEASURES.values():
            series = (geography, measure)
            end = observations[(*series, END_YEAR)]
            percent_cells = []
            for year in START_YEARS:
                start = observations[(*series, year)]
                points, percent = change(start, end)
                percent_cells.append(signed_percent(percent))
                writer.writerow(
                    (
                        geography, measure, vectors[series], year, END_YEAR,
                        start, end, precision(points, 2), precision(percent, 2),
                    )
                )
            change_cells = " | ".join(percent_cells)
            profiles.append(f"| {measure} | {index_value(end)} | {change_cells} |")
        profiles.append("")

    return {PROFILES: "\n".join(profiles), CHANGES: csv_buffer.getvalue()}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="verify that both committed outputs are current")
    args = parser.parse_args()
    try:
        for path, content in render_outputs().items():
            if args.check:
                if path.read_bytes() != content.encode("utf-8"):
                    parser.exit(1, f"CSI output is stale: {path.relative_to(ROOT)}\n")
            else:
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_bytes(content.encode("utf-8"))
    except (OSError, KeyError, ValueError, InvalidOperation) as error:
        parser.exit(1, f"Unable to build CSI profiles: {error}\n")
    print("Verified CSI profiles and comparison data." if args.check else "Built CSI profiles and comparison data.")


if __name__ == "__main__":
    main()
