"""Check the retained CSI snapshot against archived Statistics Canada charts."""

import csv
import sys
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CSV_PATH = ROOT / "Clean Data" / "crime_severity_cleaned.csv"
FIXTURES = ROOT / "tests" / "fixtures"
YEARS = range(1998, 2025)
REGIONAL_YEARS = range(2019, 2025)
METRIC = "Crime severity index"
VECTOR = "v44312461"
NATIONAL_VECTORS = {
    METRIC: VECTOR,
    "Violent crime severity index": "v44312463",
    "Non-violent crime severity index": "v44312465",
}
REGIONAL_VECTORS = {
    "Newfoundland and Labrador": "v44312467",
    "Prince Edward Island": "v44312479",
    "Nova Scotia": "v44312485",
    "New Brunswick": "v44312497",
    "Quebec": "v44312509",
    "Ontario": "v44312551",
    "Manitoba": "v44312623",
    "Saskatchewan": "v44312635",
    "Alberta": "v44312653",
    "British Columbia": "v44312671",
    "Yukon": "v44312695",
    "Northwest Territories": "v44312701",
    "Nunavut": "v44312707",
}


def read_chart(filename, columns):
    with (FIXTURES / filename).open(encoding="utf-8-sig", newline="") as source:
        rows = csv.reader(source)
        next(rows, None)  # Chart title
        header = next(rows, [])
        if [column.casefold() for column in header] != ["", *columns]:
            raise ValueError(f"Unexpected archived chart columns in {filename}")

        data = []
        for row in rows:
            if not row or row[0].startswith(("Note(s):", "Source(s):")):
                continue
            if len(row) != len(header):
                raise ValueError(f"Incomplete archived chart row in {filename}: {row[0]}")
            data.append((row[0], [Decimal(value) for value in row[1:]]))
    return data


def national_reference():
    chart = read_chart(
        "statcan-2024-csi-chart1.csv", [metric.casefold() for metric in NATIONAL_VECTORS]
    )
    if [int(year) for year, _ in chart] != list(YEARS):
        raise ValueError("Unexpected archived national chart year coverage")
    return {
        ("Canada", metric, int(year)): value
        for year, row in chart
        for metric, value in zip(NATIONAL_VECTORS, row)
    }


def regional_reference():
    chart = read_chart("statcan-2024-csi-chart3.csv", list(map(str, REGIONAL_YEARS)))
    geographies = [geography for geography, _ in chart]
    if len(geographies) != 1 + len(REGIONAL_VECTORS) or set(geographies) != {
        "Canada", *REGIONAL_VECTORS
    }:
        raise ValueError("Unexpected archived regional chart geography coverage")
    return {
        (geography, METRIC, year): value
        for geography, row in chart
        for year, value in zip(REGIONAL_YEARS, row)
    }


def verify_observations(path, reference, vectors):
    values = {}
    known_vectors = set(vectors.values())
    with path.open(encoding="utf-8-sig", newline="") as source:
        reader = csv.DictReader(source)
        required = {"year", "geography", "metric", "unit", "vector", "value"}
        if not required.issubset(reader.fieldnames or ()):
            raise ValueError("Missing required CSI columns")
        for row in reader:
            series = row["geography"], row["metric"]
            vector = row["vector"]
            if series not in vectors and vector not in known_vectors:
                continue
            year = int(row["year"])
            if year not in YEARS:
                raise ValueError(f"Snapshot coverage mismatch: unexpected year {year} for {series}")
            if (row["unit"], vector) != ("Index", vectors.get(series)):
                raise ValueError(f"Unexpected unit or vector for {series}, {year}")
            key = (*series, year)
            if key not in reference:
                continue
            if key in values:
                raise ValueError(f"Duplicate CSI observation for {series}, {year}")
            try:
                value = Decimal(row["value"])
            except (InvalidOperation, TypeError) as exc:
                raise ValueError(f"Invalid CSI value for {series}, {year}") from exc
            if not value.is_finite() or value <= 0:
                raise ValueError(f"Invalid CSI value for {series}, {year}")
            values[key] = value

    missing = reference.keys() - values.keys()
    if missing:
        raise ValueError(f"Snapshot coverage mismatch: missing {sorted(missing)}")
    for (geography, metric, year), expected in reference.items():
        observed = values[(geography, metric, year)].quantize(Decimal("0.1"), rounding=ROUND_HALF_UP)
        if observed != expected:
            series = "total CSI" if (geography, metric) == ("Canada", METRIC) else f"{geography} {metric}"
            raise ValueError(f"{year} archived {series} mismatch: expected {expected}, got {observed}")
    return values


def annual_change(previous, current):
    change = 100 * (current / previous - 1)
    if change.quantize(Decimal("1"), rounding=ROUND_HALF_UP) != Decimal("-4"):
        raise ValueError(f"2024 year-over-year change does not match the release: {change:.2f}%")
    return change


def verify_snapshot(path=CSV_PATH):
    """Return the national total CSI by year and its 2023–2024 percent change."""
    reference = {key: value for key, value in national_reference().items() if key[1] == METRIC}
    observations = verify_observations(path, reference, {("Canada", METRIC): VECTOR})
    values = {year: value for (_, _, year), value in observations.items()}
    return values, annual_change(values[2023], values[2024])


def verify_archived_charts(path=CSV_PATH):
    """Return checked CSI values keyed by geography, metric and year."""
    reference = national_reference()
    for key, value in regional_reference().items():
        if key in reference and reference[key] != value:
            raise ValueError(f"Archived charts disagree for {key}")
        reference[key] = value
    vectors = {("Canada", metric): vector for metric, vector in NATIONAL_VECTORS.items()}
    vectors.update({(geography, METRIC): vector for geography, vector in REGIONAL_VECTORS.items()})
    return verify_observations(path, reference, vectors)


def main():
    try:
        values = verify_archived_charts()
        previous = values[("Canada", METRIC, 2023)]
        current = values[("Canada", METRIC, 2024)]
        change = annual_change(previous, current)
    except (OSError, TypeError, ValueError, InvalidOperation) as exc:
        print(f"CSI snapshot check failed: {exc}", file=sys.stderr)
        return 1

    national = sum(1 for geography, _, _ in values if geography == "Canada")
    print(f"Matched {len(values)} archived CSI observations: {national} national, "
          f"{len(values) - national} provincial and territorial.")
    print(f"Canada total CSI, 2023: {previous:.2f}; 2024: {current:.2f}; change: {change:+.2f}%.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
